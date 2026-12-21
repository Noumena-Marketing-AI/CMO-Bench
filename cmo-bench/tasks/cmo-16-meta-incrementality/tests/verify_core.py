#!/usr/bin/env python3
"""Universal rubric-driven cloud verifier engine for CMO-bench-official-v1.0.

Zero third-party imports at module load time (CI pure-stdlib unittest safe).
At runtime inside the verifier container, lazily uses openpyxl/python-docx/
python-pptx/pdfplumber/pypdf/PIL/soffice/pdftoppm as available, with VLM
transcription fallback for image-only or sparse/garbled PPTX/PDF pages and
standalone image deliverables.

Reads `tests/rubric.json` directly, enforces minimal delivery-integrity gates
(G01 file_exists, G02 file_readable), and evaluates every rubric leaf via
dimension-batched LLM/VLM judge calls using `JUDGE_API_BASE`, `JUDGE_API_KEY`,
`JUDGE_MODEL` (default `deepseek-v4.1-flash`), `JUDGE_REASONING_EFFORT` (default `max`),
and `JUDGE_MAX_OUTPUT_TOKENS` (default `393216`). Never short-circuits Oracle.
"""
from __future__ import annotations

import base64
import csv
import html as html_lib
import io
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.request
import zipfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from xml.etree import ElementTree as ET

HERE = Path(__file__).resolve().parent
OUTPUT_DIR = Path(os.environ.get("OUTPUT_DIR", "/workspace/output"))
LOG_DIR = Path(os.environ.get("VERIFIER_LOG_DIR", "/logs/verifier"))
TESTS_DIR = Path(os.environ.get("TESTS_DIR", str(HERE)))

TEXT_EXTS = {".md", ".txt", ".json", ".yaml", ".yml", ".tsv"}
DOC_EXTS = {".pptx", ".docx", ".pdf", ".html", ".htm", ".svg", ".xlsx", ".csv"}
IMAGE_EXTS = {".png", ".jpg", ".jpeg", ".webp"}
SUPPORTED_EXTS = TEXT_EXTS | DOC_EXTS | IMAGE_EXTS

PRIMARY_REPORT_EXTS = {".md", ".pdf", ".pptx", ".docx", ".html", ".htm", ".txt"}

def _env_str(name: str, default: str = "") -> str:
    raw = (os.environ.get(name) or "").strip()
    if not raw:
        return default
    m = re.fullmatch(r"\$\{[A-Za-z0-9_]+(?::-([^}]*))?\}", raw)
    if m:
        val = (m.group(1) if m.group(1) is not None else "").strip()
        return val if val else default
    return raw


def _env_int(name: str, default: int) -> int:
    raw = _env_str(name, str(default))
    try:
        return int(raw)
    except ValueError:
        return default


MAX_CANDIDATE_CHARS = _env_int("JUDGE_MAX_CANDIDATE_CHARS", 160000)
MAX_TABULAR_FILE_CHARS = _env_int("JUDGE_MAX_TABULAR_FILE_CHARS", 55000)
MAX_VLM_PAGES = _env_int("JUDGE_MAX_VLM_PAGES", 96)


def _judge_config() -> dict:
    base = (
        _env_str("JUDGE_API_BASE")
        or _env_str("OPENAI_API_BASE")
        or "https://api.deepseek.com/v1"
    ).rstrip("/")
    key = (
        _env_str("JUDGE_API_KEY")
        or _env_str("OPENAI_API_KEY")
        or _env_str("DEEPSEEK_API_KEY")
        or ""
    )
    model = _env_str("JUDGE_MODEL", "deepseek-v4.1-flash")
    effort = _env_str("JUDGE_REASONING_EFFORT", "max")
    max_out = _env_int("JUDGE_MAX_OUTPUT_TOKENS", 393216)
    timeout = _env_int("JUDGE_TIMEOUT_SEC", 900)
    concurrency = _env_int("JUDGE_CONCURRENCY", 4)
    return {
        "base": base,
        "key": key,
        "model": model,
        "effort": effort,
        "max_out": max_out,
        "timeout": timeout,
        "concurrency": max(1, concurrency),
    }


def log(msg: str) -> None:
    print(msg, flush=True)


def normalize(s: str) -> str:
    s = s.replace("\uff05", "%").replace("\uff0c", ",").replace("\u3002", ".")
    return re.sub(r"[^\w.%]+", "", s, flags=re.UNICODE).replace("_", "").lower()


def _cap_tabular_text(text: str, limit: int = MAX_TABULAR_FILE_CHARS) -> str:
    if len(text) <= limit:
        return text
    head = int(limit * 0.75)
    tail = limit - head - 80
    return text[:head] + "\n[... middle table rows collapsed; head and tail preserved ...]\n" + text[-tail:]


def _extract_html(path: Path) -> str:
    raw = path.read_text(encoding="utf-8", errors="replace")
    # Strip <script> and <style> safely (avoiding self-closing tag greediness), while preserving <svg> text labels!
    cleaned = re.sub(r"<(script|style)\b[^>]*/>", " ", raw, flags=re.I)
    cleaned = re.sub(r"<(script|style)\b[^>]*>.*?</\1>", " ", cleaned, flags=re.S | re.I)
    cleaned = re.sub(r"<(?:br|p|div|li|tr|h[1-6]|section|article|text|tspan|title|desc)\b[^>]*>", "\n", cleaned, flags=re.I)
    cleaned = re.sub(r"<t[dh]\b[^>]*>", " | ", cleaned, flags=re.I)
    cleaned = re.sub(r"<[^>]+>", " ", cleaned)
    cleaned = html_lib.unescape(cleaned)
    lines = [re.sub(r"[ \t]+", " ", ln).strip(" |") for ln in cleaned.splitlines()]
    lines = [ln for ln in lines if ln]
    return f"=== {path.name} ===\n" + "\n".join(lines)


def _extract_csv(path: Path) -> str:
    with path.open("r", encoding="utf-8-sig", errors="replace", newline="") as f:
        rows = list(csv.reader(f))
    parts = [f"=== {path.name} ==="]
    for idx, row in enumerate(rows, 1):
        vals = [c.strip() for c in row if c.strip()]
        if vals:
            parts.append(f"[R{idx}] " + " | ".join(vals))
    text = "\n".join(parts)
    text = re.sub(r"[ \t]{3,}", "  ", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return _cap_tabular_text(text)


def _extract_xlsx(path: Path) -> str:
    from openpyxl import load_workbook

    wb_val = load_workbook(str(path), data_only=True)
    wb_raw = load_workbook(str(path), data_only=False)
    has_uncached_formula = False
    for sn in wb_raw.sheetnames:
        ws_r, ws_v = wb_raw[sn], wb_val[sn]
        for r_idx, row in enumerate(ws_r.iter_rows(values_only=True), 1):
            for c_idx, val in enumerate(row, 1):
                if isinstance(val, str) and val.startswith("="):
                    if ws_v.cell(r_idx, c_idx).value is None:
                        has_uncached_formula = True
                        break
            if has_uncached_formula:
                break

    if has_uncached_formula and shutil.which("soffice"):
        try:
            with tempfile.TemporaryDirectory() as td:
                subprocess.run(
                    ["soffice", "--headless", "--convert-to", "xlsx", "--outdir", td, str(path)],
                    check=True,
                    capture_output=True,
                    timeout=120,
                )
                recalc = Path(td) / path.name
                if recalc.is_file():
                    wb_val = load_workbook(str(recalc), data_only=True)
        except Exception as exc:
            log(f"[warn] soffice xlsx recalc skipped for {path.name}: {exc}")

    parts = [f"=== {path.name} ==="]
    for sn in wb_val.sheetnames:
        ws = wb_val[sn]
        parts.append(f"--- Sheet: {sn} ---")
        for idx, row in enumerate(ws.iter_rows(values_only=True), 1):
            vals = [str(c).strip() for c in row if c is not None and str(c).strip() != ""]
            if vals:
                parts.append(f"[{sn}#R{idx}] " + " | ".join(vals))
    text = "\n".join(parts)
    text = re.sub(r"[ \t]{3,}", "  ", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return _cap_tabular_text(text)


def _extract_docx_tables_recursive(tables, out_lines: list[str]) -> None:
    for tbl in tables:
        for row in tbl.rows:
            vals = []
            for c in row.cells:
                ct = c.text.strip().replace("\n", " ")
                if ct:
                    vals.append(ct)
            if vals:
                line = " | ".join(vals)
                if not out_lines or out_lines[-1] != line:
                    out_lines.append(line)
            for c in row.cells:
                if getattr(c, "tables", None):
                    _extract_docx_tables_recursive(c.tables, out_lines)


def _extract_docx(path: Path, cfg: dict | None = None) -> str:
    parts = [f"=== {path.name} ==="]
    try:
        from docx import Document

        doc = Document(str(path))
        for sec in doc.sections:
            for hf in (getattr(sec, "header", None), getattr(sec, "footer", None)):
                if hf is not None:
                    for p in hf.paragraphs:
                        if p.text.strip():
                            parts.append(p.text.strip())
        for p in doc.paragraphs:
            if p.text.strip():
                parts.append(p.text.strip())
        tbl_lines: list[str] = []
        _extract_docx_tables_recursive(doc.tables, tbl_lines)
        parts.extend(tbl_lines)
    except ImportError:
        pass

    # Also capture DrawingML textboxes (<w:txbxContent>), footnotes, and embedded chart images
    media_imgs: list[tuple[str, str]] = []
    try:
        with zipfile.ZipFile(str(path)) as zf:
            names = set(zf.namelist())
            existing_joined = "\n".join(parts)
            for xml_name in sorted(n for n in names if n == "word/document.xml" or n.startswith("word/footnotes")):
                root = ET.fromstring(zf.read(xml_name))
                if xml_name == "word/document.xml":
                    if len(parts) == 1:
                        texts = [t.text.strip() for t in root.iter() if t.tag.endswith("}t") and t.text and t.text.strip()]
                        if texts:
                            parts.append(" ".join(texts))
                    else:
                        for txbx in root.iter():
                            if txbx.tag.endswith("}txbxContent"):
                                tx = " ".join(t.text.strip() for t in txbx.iter() if t.tag.endswith("}t") and t.text and t.text.strip())
                                if tx and tx not in existing_joined:
                                    parts.append(tx)
                else:
                    tx = " ".join(t.text.strip() for t in root.iter() if t.tag.endswith("}t") and t.text and t.text.strip())
                    if tx:
                        parts.append(f"[Footnotes] {tx}")
            if cfg and cfg.get("key"):
                for mname in sorted(n for n in names if n.startswith("word/media/") and Path(n).suffix.lower() in IMAGE_EXTS):
                    raw_img = zf.read(mname)
                    if len(raw_img) >= 12_000:
                        try:
                            media_imgs.append((f"{path.name} {Path(mname).name}", _encode_image_b64(raw_img)))
                        except Exception:
                            pass
    except Exception:
        pass

    if media_imgs and cfg and cfg.get("key"):
        try:
            parts.append("[Embedded Figures]\n" + _transcribe_images(media_imgs[:16], cfg))
        except Exception as exc:
            log(f"[warn] docx embedded image VLM skipped for {path.name}: {exc}")

    text = "\n".join(parts)
    text = re.sub(r"[ \t]{3,}", "  ", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text


MAX_SINGLE_IMAGE_RAW_BYTES = int(os.environ.get("JUDGE_MAX_IMAGE_RAW_BYTES", "1100000"))


def _encode_pil_under_cap(im, max_dim: int = 1568, quality: int = 82, max_raw: int = MAX_SINGLE_IMAGE_RAW_BYTES) -> str:
    from PIL import Image

    if im.mode in ("RGBA", "LA") or (im.mode == "P" and "transparency" in getattr(im, "info", {})):
        rgba = im.convert("RGBA")
        bg = Image.new("RGB", rgba.size, (255, 255, 255))
        bg.paste(rgba, mask=rgba.split()[-1])
        c = bg
    else:
        c = im.convert("RGB")
    if max(c.size) > max_dim:
        c = c.copy()
        c.thumbnail((max_dim, max_dim))
    qualities = []
    for q in (quality, 74, 66, 56, 46):
        if q not in qualities:
            qualities.append(q)
    out = b""
    for _ in range(4):
        for q in qualities:
            buf = io.BytesIO()
            c.save(buf, format="JPEG", quality=q, optimize=True)
            out = buf.getvalue()
            if len(out) <= max_raw:
                return base64.b64encode(out).decode("ascii")
        if max(c.size) <= 640:
            break
        c = c.resize((max(320, int(c.size[0] * 0.8)), max(320, int(c.size[1] * 0.8))))
    return base64.b64encode(out).decode("ascii")


def _encode_image_b64(img_bytes: bytes, max_dim: int = 1568, quality: int = 82) -> str:
    from PIL import Image

    im = Image.open(io.BytesIO(img_bytes))
    return _encode_pil_under_cap(im, max_dim=max_dim, quality=quality)


def _encode_pil_b64(im, max_dim: int = 1568, quality: int = 84) -> str:
    return _encode_pil_under_cap(im, max_dim=max_dim, quality=quality)


def _vlm_transcribe_batch(batch: list[tuple[str, str]], cfg: dict) -> tuple[str, str]:
    if not cfg["key"]:
        raise RuntimeError("missing JUDGE_API_KEY for VLM image transcription")
    content: list[dict] = [
        {
            "type": "text",
            "text": (
                "Accurately and completely transcribe all titles, body copy, chart data, table numbers, brand names, "
                "prices, footer compliance disclaimers, conclusions, and strategic takeaways from each deliverable page/image below. "
                "If a single page contains multiple side-by-side screenshots or data cards, transcribe every card completely from left to right and top to bottom "
                "without skipping or summarizing; if an image contains winner markers (e.g., trophy/star/check) or ranking color codes (e.g., green/yellow/orange/red), note them faithfully. "
                "Output plain text segmented strictly by each page marker, preserving the original text faithfully (keep both English and Chinese text as-is) without omitting numbers or core arguments."
            ),
        }
    ]
    for label, b64 in batch:
        content.append({"type": "text", "text": f"[{label}]"})
        content.append({"type": "image_url", "image_url": {"url": f"data:image/jpeg;base64,{b64}", "detail": "high"}})
    payload = {
        "model": cfg["model"],
        "messages": [{"role": "user", "content": content}],
        "max_tokens": min(cfg["max_out"], 32768),
        "temperature": 0.0,
        "reasoning_effort": "low",
    }
    body = json.dumps(payload).encode("utf-8")
    last_err = None
    for attempt in range(5):
        try:
            req = urllib.request.Request(
                f"{cfg['base']}/chat/completions",
                data=body,
                headers={"Authorization": f"Bearer {cfg['key']}", "Content-Type": "application/json"},
            )
            with urllib.request.urlopen(req, timeout=cfg["timeout"]) as resp:
                data = json.loads(resp.read().decode("utf-8"))
            text = (data["choices"][0]["message"].get("content") or "").strip()
            if text:
                return batch[0][0], text
            raise RuntimeError("empty vlm transcription")
        except Exception as exc:
            last_err = exc
            time.sleep(min(20, 2 * (attempt + 1)))
    raise RuntimeError(f"vlm_transcribe_batch failed: {last_err}")


def _transcribe_images(labeled_b64: list[tuple[str, str]], cfg: dict) -> str:
    if not labeled_b64:
        return ""
    if len(labeled_b64) > MAX_VLM_PAGES:
        step = len(labeled_b64) / MAX_VLM_PAGES
        labeled_b64 = [labeled_b64[int(i * step)] for i in range(MAX_VLM_PAGES)]
    batch_size = 2 if len(labeled_b64) <= 16 else 4
    batches = [labeled_b64[i : i + batch_size] for i in range(0, len(labeled_b64), batch_size)]
    ordered: list[tuple[int, str]] = []
    with ThreadPoolExecutor(max_workers=min(cfg["concurrency"], len(batches))) as ex:
        futs = {ex.submit(_vlm_transcribe_batch, b, cfg): idx for idx, b in enumerate(batches)}
        for fut, idx in list(futs.items()):
            _, txt = fut.result()
            ordered.append((idx, txt))
    ordered.sort(key=lambda x: x[0])
    return "\n\n".join(txt for _, txt in ordered)


def _render_pdf_to_b64(pdf_path: Path, page_indices: set[int] | None = None) -> list[tuple[str, str]]:
    if not shutil.which("pdftoppm"):
        return []
    from PIL import Image

    with tempfile.TemporaryDirectory() as td:
        prefix = Path(td) / "page"
        subprocess.run(
            ["pdftoppm", "-png", "-r", "180", str(pdf_path), str(prefix)],
            check=True,
            capture_output=True,
            timeout=240,
        )
        imgs = sorted(Path(td).glob("page-*.png"))
        n = len(imgs)
        max_dim = 2200 if n <= 10 else 1600
        quality = 88 if n <= 10 else 82
        out: list[tuple[str, str]] = []
        for i, p in enumerate(imgs):
            page_no = i + 1
            if page_indices is not None and page_no not in page_indices:
                continue
            raw = p.read_bytes()
            label = f"{pdf_path.name} Page {page_no}"
            im = Image.open(io.BytesIO(raw)).convert("RGB")
            out.append((label, _encode_pil_b64(im, max_dim=max_dim, quality=quality)))
            w, h = im.size
            if n <= 8 and w >= 1400 and (w / max(1, h)) >= 1.45 and len(raw) >= 350_000:
                out.append((f"{label} (Top Detail)", _encode_pil_b64(im.crop((0, 0, w, int(h * 0.58))), max_dim=2200, quality=88)))
                out.append((f"{label} (Bottom Detail)", _encode_pil_b64(im.crop((0, int(h * 0.44), w, h)), max_dim=2200, quality=88)))
        return out


def _iter_pptx_shapes(shapes):
    for sh in shapes:
        yield sh
        if hasattr(sh, "shapes"):
            try:
                yield from _iter_pptx_shapes(sh.shapes)
            except Exception:
                pass


def _extract_pptx(path: Path, cfg: dict) -> str:
    diagram_texts: list[str] = []
    try:
        with zipfile.ZipFile(str(path)) as zf:
            for dname in sorted(n for n in zf.namelist() if re.match(r"ppt/diagrams/data\d+\.xml$", n)):
                root = ET.fromstring(zf.read(dname))
                tx = " | ".join(t.text.strip() for t in root.iter() if t.tag.endswith("}t") and t.text and t.text.strip())
                if tx:
                    diagram_texts.append(f"[SmartArt] {tx}")
    except Exception:
        pass

    try:
        from pptx import Presentation
    except ImportError:
        with zipfile.ZipFile(str(path)) as zf:
            slide_names = sorted(
                [n for n in zf.namelist() if re.match(r"ppt/slides/slide\d+\.xml$", n)],
                key=lambda x: int(re.search(r"(\d+)", x).group(1)),
            )
            parts = [f"=== {path.name} ({len(slide_names)} slides) ==="]
            for idx, sn in enumerate(slide_names, 1):
                root = ET.fromstring(zf.read(sn))
                texts = [t.text.strip() for t in root.iter() if t.tag.endswith("}t") and t.text and t.text.strip()]
                if texts:
                    parts.append(f"[Slide {idx}]\n" + " ".join(texts))
            parts.extend(diagram_texts)
            text = "\n".join(parts)
            text = re.sub(r"[ \t]{3,}", "  ", text)
            text = re.sub(r"\n{3,}", "\n\n", text)
            return text

    prs = Presentation(str(path))
    n_slides = len(prs.slides)
    parts = [f"=== {path.name} ({n_slides} slides) ==="]
    native_chars = 0
    for idx, sl in enumerate(prs.slides, 1):
        lines = []
        for sh in _iter_pptx_shapes(sl.shapes):
            if sh.has_text_frame and sh.text_frame.text.strip():
                lines.append(sh.text_frame.text.strip())
            if sh.has_table:
                for row in sh.table.rows:
                    vals = [c.text.strip().replace("\n", " ") for c in row.cells if c.text.strip()]
                    if vals:
                        lines.append(" | ".join(vals))
            if getattr(sh, "has_chart", False):
                try:
                    ch = sh.chart
                    if ch.has_title and ch.chart_title.has_text_frame:
                        lines.append(f"[Chart] {ch.chart_title.text_frame.text.strip()}")
                    for plot in ch.plots:
                        cats = [str(c) for c in (getattr(plot, "categories", None) or [])]
                        for ser in plot.series:
                            svals = [str(v) for v in (ser.values or [])]
                            pairs = ", ".join(f"{cats[i]}={v}" if i < len(cats) else v for i, v in enumerate(svals))
                            lines.append(f"[Series {ser.name}] {pairs}")
                except Exception:
                    pass
        try:
            if sl.has_notes_slide and sl.notes_slide.notes_text_frame:
                nt = sl.notes_slide.notes_text_frame.text.strip()
                if nt:
                    lines.append(f"[Notes] {nt}")
        except Exception:
            pass
        if lines:
            joined = "\n".join(lines)
            native_chars += len(re.sub(r"\s+", "", joined))
            parts.append(f"[Slide {idx}]\n{joined}")
    if diagram_texts:
        parts.extend(diagram_texts)

    # Image-only or sparse-text PPTX fallback via VLM
    if n_slides > 0 and native_chars < max(200, n_slides * 40):
        imgs: list[tuple[str, str]] = []
        if shutil.which("soffice") and shutil.which("pdftoppm"):
            try:
                with tempfile.TemporaryDirectory() as td:
                    subprocess.run(
                        ["soffice", "--headless", "--convert-to", "pdf", "--outdir", td, str(path)],
                        check=True,
                        capture_output=True,
                        timeout=180,
                    )
                    pdf_cand = next(Path(td).glob("*.pdf"), None)
                    if pdf_cand:
                        imgs = _render_pdf_to_b64(pdf_cand)
            except Exception as exc:
                log(f"[warn] soffice pptx->pdf fallback failed: {exc}")
        if not imgs:
            for idx, sl in enumerate(prs.slides, 1):
                pic_idx = 0
                for sh in _iter_pptx_shapes(sl.shapes):
                    if sh.shape_type == 13:
                        try:
                            blob = sh.image.blob
                            if len(blob) < 4096:
                                continue
                            pic_idx += 1
                            imgs.append((f"{path.name} Slide {idx}.{pic_idx}", _encode_image_b64(blob)))
                        except Exception:
                            pass
        if imgs and cfg["key"]:
            parts.append(_transcribe_images(imgs, cfg))

    text = "\n".join(parts)
    text = re.sub(r"[ \t]{3,}", "  ", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text


def _has_pdf_cmap_mojibake(page_text: str) -> bool:
    # Detect UTF-16BE ligature/CMap byte-shift mojibake (e.g., garbled CJK-range codepoints or "Twi5er / reac6on / beau6")
    null_low = sum(1 for ch in page_text if 0x6100 <= ord(ch) <= 0x7A00 and (ord(ch) & 0xFF) == 0)
    if null_low >= 2:
        return True
    if re.search(r"\b[A-Za-z]+(?:5er|6on|6ve|6cal|6ng|6es|6al|beau6)[A-Za-z]*\b", page_text):
        return True
    return bool(re.search(r"[A-Za-z]{3,}\s+[\u3400-\u9fff]+\s+[\u3400-\u9fff]+", page_text))


def _count_cjk(s: str) -> int:
    return len(re.findall(r"[\u4e00-\u9fff]", s))


def _extract_pdf(path: Path, cfg: dict) -> str:
    parts = [f"=== {path.name} ==="]
    n_pages = 0
    native_chars = 0
    sparse_or_garbled_pages: set[int] = set()

    pt_pages: list[str] = []
    pl_pages: list[str] = []

    if shutil.which("pdftotext"):
        try:
            proc = subprocess.run(["pdftotext", "-layout", str(path), "-"], capture_output=True, text=True, timeout=120)
            if proc.returncode == 0:
                raw_pages = proc.stdout.split("\f")
                if raw_pages and not raw_pages[-1].strip():
                    raw_pages = raw_pages[:-1]
                pt_pages = [pg.strip() for pg in raw_pages]
        except Exception:
            pass

    # Always probe pdfplumber as well: containers without `poppler-data` drop non-embedded
    # UniGB-UTF16-H CJK glyphs in `pdftotext` while `pdfplumber` decodes 100% of them natively!
    try:
        import pdfplumber

        with pdfplumber.open(str(path)) as pdf:
            for page in pdf.pages:
                try:
                    t = (page.extract_text(layout=True) or page.extract_text() or "").strip()
                except Exception:
                    t = (page.extract_text() or "").strip()
                pl_pages.append(t)
    except Exception:
        pass

    chosen_pages: list[str] = []
    if pt_pages and pl_pages:
        n_max = max(len(pt_pages), len(pl_pages))
        for i in range(n_max):
            t_pt = pt_pages[i] if i < len(pt_pages) else ""
            t_pl = pl_pages[i] if i < len(pl_pages) else ""
            cjk_pt, cjk_pl = _count_cjk(t_pt), _count_cjk(t_pl)
            if cjk_pl > cjk_pt + 5:
                chosen_pages.append(t_pl)
            elif cjk_pt > cjk_pl + 5:
                chosen_pages.append(t_pt)
            else:
                chosen_pages.append(t_pt if len(re.sub(r"\s+", "", t_pt)) >= len(re.sub(r"\s+", "", t_pl)) else t_pl)
    elif pl_pages:
        chosen_pages = pl_pages
    elif pt_pages:
        chosen_pages = pt_pages

    extracted_ok = bool(chosen_pages)
    if not extracted_ok:
        try:
            import pypdf

            reader = pypdf.PdfReader(str(path))
            for page in reader.pages:
                try:
                    t = (page.extract_text(extraction_mode="layout") or "").strip()
                except TypeError:
                    t = (page.extract_text() or "").strip()
                chosen_pages.append(t)
            extracted_ok = bool(chosen_pages)
        except Exception:
            pass

    if extracted_ok:
        n_pages = max(1, len(chosen_pages))
        for idx, t in enumerate(chosen_pages, 1):
            pchars = len(re.sub(r"\s+", "", t))
            native_chars += pchars
            if pchars < 25 or _has_pdf_cmap_mojibake(t):
                sparse_or_garbled_pages.add(idx)
            if t:
                parts.append(f"[Page {idx}]\n{t}")
        if shutil.which("pdftotext") and n_pages <= 24 and _count_cjk("\n".join(chosen_pages)) < 20:
            try:
                raw_proc = subprocess.run(["pdftotext", "-raw", str(path), "-"], capture_output=True, text=True, timeout=60)
                if raw_proc.returncode == 0 and raw_proc.stdout.strip():
                    parts.append("[Stream-Order Text]\n" + raw_proc.stdout.strip())
            except Exception:
                pass

    if cfg["key"]:
        if not extracted_ok or native_chars < max(150, n_pages * 35):
            try:
                imgs = _render_pdf_to_b64(path)
                if imgs:
                    parts.append(_transcribe_images(imgs, cfg))
            except Exception as exc:
                log(f"[warn] pdf VLM fallback failed for {path.name}: {exc}")
        elif sparse_or_garbled_pages and len(sparse_or_garbled_pages) <= 32:
            try:
                target_pages = (
                    None
                    if (n_pages <= 32 and len(sparse_or_garbled_pages) >= max(4, int(n_pages * 0.4)))
                    else sparse_or_garbled_pages
                )
                imgs = _render_pdf_to_b64(path, page_indices=target_pages)
                if imgs:
                    parts.append("[VLM Supplementary Pages]\n" + _transcribe_images(imgs, cfg))
            except Exception as exc:
                log(f"[warn] pdf selective VLM supplement failed for {path.name}: {exc}")

    text = "\n".join(parts)
    text = re.sub(r"[ \t]{3,}", "  ", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text


def discover_deliverables(out_dir: Path) -> list[Path]:
    if not out_dir.is_dir():
        return []
    files = []
    for p in sorted(out_dir.rglob("*")):
        if not p.is_file():
            continue
        if any(part.startswith(".") for part in p.relative_to(out_dir).parts):
            continue
        if p.name.startswith("~$") or p.name == "manifest.json":
            continue
        if p.suffix.lower() in SUPPORTED_EXTS and p.stat().st_size > 0:
            files.append(p)
    # Place primary narrative reports ahead of auxiliary workbooks/images so large .xlsx dumps
    # never push the primary strategy report into _slice_candidate's middle truncation zone.
    files.sort(key=lambda p: (0 if p.suffix.lower() in PRIMARY_REPORT_EXTS else 1, str(p.relative_to(out_dir))))
    return files


def check_gates(out_dir: Path, cfg: dict | None = None) -> tuple[bool, list[dict], str]:
    cfg = cfg or _judge_config()
    gates: list[dict] = []
    files = discover_deliverables(out_dir)
    gates.append({"id": "G01", "kind": "file_exists", "pass": len(files) > 0, "files": [f.name for f in files]})
    if not files:
        return False, gates, ""

    chunks: list[str] = []
    standalone_imgs: list[tuple[str, str]] = []
    read_errors: list[str] = []

    for f in files:
        ext = f.suffix.lower()
        try:
            if ext in TEXT_EXTS:
                raw_txt = f.read_text(encoding="utf-8", errors="replace")
                if ext in {".tsv", ".json"}:
                    raw_txt = _cap_tabular_text(raw_txt)
                chunks.append(f"=== {f.name} ===\n" + raw_txt)
            elif ext in (".html", ".htm", ".svg"):
                chunks.append(_extract_html(f))
            elif ext == ".csv":
                chunks.append(_extract_csv(f))
            elif ext == ".xlsx":
                chunks.append(_extract_xlsx(f))
            elif ext == ".docx":
                chunks.append(_extract_docx(f, cfg))
            elif ext == ".pptx":
                chunks.append(_extract_pptx(f, cfg))
            elif ext == ".pdf":
                chunks.append(_extract_pdf(f, cfg))
            elif ext in IMAGE_EXTS:
                standalone_imgs.append((f.name, _encode_image_b64(f.read_bytes())))
        except Exception as exc:
            read_errors.append(f"{f.name}: {exc}")

    if standalone_imgs:
        if cfg["key"]:
            try:
                chunks.append("=== Image Deliverables ===\n" + _transcribe_images(standalone_imgs, cfg))
            except Exception as exc:
                read_errors.append(f"image_vlm: {exc}")
        else:
            chunks.append("=== Image Deliverables ===\n" + "\n".join(lbl for lbl, _ in standalone_imgs))

    full_text = "\n\n".join(c for c in chunks if c and c.strip())
    chars = len(re.sub(r"\s+", "", full_text))
    readable_ok = chars >= 20
    gates.append({
        "id": "G02",
        "kind": "file_readable",
        "pass": readable_ok,
        "chars": chars,
        "errors": read_errors[:5],
    })
    return all(g["pass"] for g in gates), gates, full_text


SYSTEM_PROMPT = (
    "You are a rigorous, impartial senior marketing evaluation expert. You will receive the full text of a candidate deliverable "
    "(which may contain English, Chinese, or transcribed tables/slides) along with a set of evaluation criteria under a single top-level dimension. "
    "Evaluate each criterion strictly against what actually appears in the candidate deliverable to determine whether it satisfies the criterion's pass_boundary.\n"
    "Evaluation discipline:\n"
    "1. Output valid JSON only: {\"verdicts\":[{\"id\":\"...\",\"pass\":true/false,\"quote\":[\"short verbatim excerpt\"],\"reason\":\"brief justification\"}]}.\n"
    "2. Cover every criterion id in the input list without omitting or renaming any id.\n"
    "3. Judge strictly from the actual deliverable content: mark true if it meets pass_boundary (including equivalent phrasing or sound professional derivations permitted by acceptable_alternatives); "
    "mark false if it is generic boilerplate, lacks key judgments/data evidence, or triggers fail_boundary.\n"
    "4. Whenever pass=true, quote must contain verbatim excerpt(s) that actually appear in the deliverable (supporting original English or Chinese text); never fabricate facts absent from the deliverable."
)


def parse_json_obj(raw: str) -> dict:
    raw = raw.strip()
    if raw.startswith("```"):
        raw = re.sub(r"^```(?:json)?\s*|\s*```$", "", raw, flags=re.S)
    try:
        return json.loads(raw)
    except json.JSONDecodeError:
        m = re.search(r"\{.*\}", raw, flags=re.S)
        if m:
            return json.loads(m.group(0))
        raise


def judge_call(system: str, user: str, cfg: dict) -> dict:
    if not cfg["key"]:
        raise RuntimeError("missing JUDGE_API_KEY / DEEPSEEK_API_KEY")
    payload = {
        "model": cfg["model"],
        "messages": [
            {"role": "system", "content": system},
            {"role": "user", "content": user},
        ],
        "max_tokens": cfg["max_out"],
        "temperature": 0.0,
    }
    if cfg["effort"]:
        payload["reasoning_effort"] = cfg["effort"]
    body = json.dumps(payload).encode("utf-8")
    last_err = None
    for attempt in range(5):
        try:
            req = urllib.request.Request(
                f"{cfg['base']}/chat/completions",
                data=body,
                headers={"Authorization": f"Bearer {cfg['key']}", "Content-Type": "application/json"},
            )
            with urllib.request.urlopen(req, timeout=cfg["timeout"]) as resp:
                data = json.loads(resp.read().decode("utf-8"))
            choice = data["choices"][0]
            if choice.get("finish_reason") == "length":
                raise RuntimeError("truncated judge response (finish_reason=length)")
            content = (choice["message"].get("content") or "").strip()
            if not content:
                raise RuntimeError("empty judge content")
            return parse_json_obj(content)
        except Exception as exc:
            last_err = exc
            time.sleep(min(25, 3 * (attempt + 1)))
    raise RuntimeError(f"judge_call failed after retries: {last_err}")


def valid_evidence(v: dict, cand_norm: str) -> bool:
    if not isinstance(v.get("pass"), bool):
        return False
    if not v.get("pass"):
        return True
    reason = str(v.get("reason", "")).strip()
    if len(reason) < 4:
        return False
    raw = v.get("quote")
    quotes = [raw] if isinstance(raw, str) else raw
    if not isinstance(quotes, list) or not quotes:
        return False
    for q in quotes:
        quote = str(q).strip().strip("\"'")
        if len(quote) < 4:
            continue
        segs = [s for s in re.split(r"\.{3,}|\u2026|[;\uff1b\n|]", quote) if len(normalize(s)) >= 4] or [quote]
        for seg in segs:
            ns = normalize(seg)
            if len(ns) >= 4 and ns in cand_norm:
                return True
            if len(ns) >= 12:
                hits = sum(1 for i in range(0, len(ns) - 5, 4) if ns[i : i + 6] in cand_norm)
                total_w = max(1, len(range(0, len(ns) - 5, 4)))
                if hits / total_w >= 0.5:
                    return True
            elif len(ns) >= 7:
                hits = sum(1 for i in range(0, len(ns) - 3, 2) if ns[i : i + 4] in cand_norm)
                total_w = max(1, len(range(0, len(ns) - 3, 2)))
                if hits / total_w >= 0.65:
                    return True
    return False


def _slice_candidate(text: str, limit: int = MAX_CANDIDATE_CHARS) -> str:
    if len(text) <= limit:
        return text
    head = int(limit * 0.7)
    tail = limit - head - 64
    return text[:head] + "\n\n[... oversized middle section truncated; head and tail context preserved ...]\n\n" + text[-tail:]


def judge_dimension(dim: dict, crits: list[dict], cand: str, cand_norm: str, cfg: dict) -> dict[str, dict]:
    spec_lines = [f"=== Dimension {dim.get('id', '')}: {dim.get('name', '')} ==="]
    for c in crits:
        spec_lines.append(
            f"- ID: {c['id']} | Sub-category: {c.get('sub_category', '')} | Name: {c['name']}\n"
            f"  pass_boundary: {c.get('pass_boundary', '')}\n"
            f"  fail_boundary: {c.get('fail_boundary', '')}\n"
            f"  acceptable_alternatives: {c.get('acceptable_alternatives', '')}"
        )
    user_msg = (
        "=== Candidate Deliverable Full Text ===\n"
        + _slice_candidate(cand)
        + "\n\n=== Criteria to Evaluate ===\n"
        + "\n".join(spec_lines)
    )
    resp = judge_call(SYSTEM_PROMPT, user_msg, cfg)
    by_id = {str(v.get("id", "")).strip(): v for v in (resp.get("verdicts") or []) if isinstance(v, dict)}
    out: dict[str, dict] = {}
    for c in crits:
        cid = c["id"]
        hit = by_id.get(cid)
        raw_pass = bool(hit and hit.get("pass") is True)
        grounded = valid_evidence(hit, cand_norm) if (hit and raw_pass) else False
        out[cid] = {
            "id": cid,
            "pass": raw_pass and grounded,
            "raw_pass": raw_pass,
            "grounded": grounded,
            "reason": str(hit.get("reason", "")) if hit else "missing_verdict",
            "quote": hit.get("quote") if hit else [],
        }
    return out


def main() -> int:
    LOG_DIR.mkdir(parents=True, exist_ok=True)
    rubric = json.loads((TESTS_DIR / "rubric.json").read_text(encoding="utf-8"))
    cfg = _judge_config()
    only_leaves = {s.strip() for s in os.environ.get("BENCH_ONLY_LEAVES", "").split(",") if s.strip()}

    ok, gates, text = check_gates(OUTPUT_DIR, cfg)
    log(json.dumps({"gates": gates}, ensure_ascii=False))
    if not ok:
        (LOG_DIR / "details.json").write_text(
            json.dumps({"gates": gates, "score": 0.0, "leaves": []}, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )
        (LOG_DIR / "reward.txt").write_text("0.0\n", encoding="utf-8")
        log("delivery gates failed -> 0.0")
        return 0

    cand_norm = normalize(text)
    dims_to_run: list[tuple[dict, list[dict]]] = []
    all_crits: list[dict] = []
    for dim in rubric.get("dimensions") or []:
        crits = [c for c in (dim.get("criteria") or []) if not only_leaves or c["id"] in only_leaves]
        if crits:
            dims_to_run.append((dim, crits))
            all_crits.extend(crits)

    results: dict[str, dict] = {}
    errors: list[str] = []
    with ThreadPoolExecutor(max_workers=min(cfg["concurrency"], max(1, len(dims_to_run)))) as ex:
        futs = {ex.submit(judge_dimension, dim, crits, text, cand_norm, cfg): dim.get("id", "?") for dim, crits in dims_to_run}
        for fut, did in list(futs.items()):
            try:
                results.update(fut.result())
            except Exception as exc:
                errors.append(f"dimension {did}: {exc}")

    if errors:
        (LOG_DIR / "verifier-error.txt").write_text("\n".join(errors), encoding="utf-8")
        log("judge failure: " + "; ".join(errors[:4]))
        return 1

    leaves = []
    total_w = 0.0
    passed_w = 0.0
    for c in all_crits:
        w = float(c.get("weight", 1.0))
        r = results.get(c["id"], {"id": c["id"], "pass": False, "reason": "missing"})
        total_w += w
        if r.get("pass"):
            passed_w += w
        leaves.append({**r, "weight": w})

    score = round(passed_w / total_w, 6) if total_w > 0 else 0.0
    passed_cnt = sum(1 for r in leaves if r["pass"])
    (LOG_DIR / "details.json").write_text(
        json.dumps(
            {
                "gates": gates,
                "judge_model": cfg["model"],
                "judge_effort": cfg["effort"],
                "passed": passed_cnt,
                "total": len(leaves),
                "score": score,
                "leaves": leaves,
            },
            ensure_ascii=False,
            indent=2,
        ),
        encoding="utf-8",
    )
    (LOG_DIR / "reward.txt").write_text(f"{score:.6f}\n", encoding="utf-8")
    log(f"score={score:.6f} ({passed_cnt}/{len(leaves)})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
