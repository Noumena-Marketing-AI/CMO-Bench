<h1 align="center">CMO-Bench: Measuring Marketing Judgment of AI Agents Across the Digital Campaign Lifecycle</h1>

<p align="center">
  <b>Open-Source Evaluation Suite for Real-World Marketing AI Agents by <a href="https://www.noumena.com.cn/">Noumena AI</a></b>
</p>

<div align="center">

<a href="https://marketinglastexam.ai"><img alt="Website & Leaderboard" src="https://img.shields.io/badge/🌐%20Website%20%26%20Leaderboard-marketinglastexam.ai-1f6feb"></a>
<a href="https://arxiv.org/abs/2612.22656"><img alt="arXiv" src="https://img.shields.io/badge/arXiv-2612.22656-98283C.svg?logo=arxiv"></a>
<a href="https://huggingface.co/datasets/Noumena-AI/CMO-Bench"><img alt="HuggingFace Dataset" src="https://img.shields.io/badge/🤗%20Dataset-Noumena--AI%2FCMO--Bench-FF9D00"></a>
<a href="#-open-source-tasks-15-harbor-v14-packages"><img alt="Harbor Tasks" src="https://img.shields.io/badge/Harbor%20v1.4-15%20Open%20Tasks-2ea44f"></a>

</div>

<h5 align="center">
If you find CMO-Bench useful in your research or agent evaluation, please give us a star ⭐ on GitHub for the latest updates.
</h5>

---

## ✨ News

- **[Dec 2026] 📦 Open-Source Harbor v1.4 Release (15 Tasks)**
  - Released **15 de-identified, self-contained Harbor v1.4 task packages** spanning all 6 marketing domains and 3 campaign lifecycle stages directly in [`cmo-bench/tasks/`](cmo-bench/tasks) and mirrored 1:1 on [HuggingFace (`Noumena-AI/CMO-Bench`)](https://huggingface.co/datasets/Noumena-AI/CMO-Bench).
  - Every released task bundles an offline rollout container, sanitized multi-file workspace, real practitioner reference deliverable (14 PDFs + 1 PPTX), and standalone LLM/VLM verifier passing `Oracle = 1.00` and `NOP = 0.00`.
- **[Dec 2026] 🌐 Official Website & Interactive Leaderboard Live**
  - Explore interactive domain, campaign-stage, and regional-ecosystem breakdowns, the cost–performance Pareto frontier, and failure diagnostics at **[marketinglastexam.ai](https://marketinglastexam.ai)**.
- **[Dec 2026] 📄 Technical Report Released on arXiv**
  - Our technical report, *CMO-Bench: Measuring Marketing Judgment of AI Agents Across the Digital Campaign Lifecycle*, is available on **[arXiv:2612.22656](https://arxiv.org/abs/2612.22656)**.

---

## 📖 Overview

<p align="center">
  <img src="assets/fig1_marketing_judgment.png" alt="Anonymized examples from six expert marketing deliverables across the digital campaign lifecycle" width="96%">
</p>

Frontier AI agents perform strongly on coding and closed-form reasoning benchmarks, yet these gains have not translated into reliable decision-making in economically consequential workflows such as digital marketing. **CMO-Bench** measures **marketing judgment** directly from end-to-end campaign deliverables rather than surface formatting fluency or workspace copying.

Developed with senior marketing practitioners and grounded in the **IAB Digital Media Buying and Planning Certification (DBPC)** blueprint, CMO-Bench evaluates three coupled properties of real-world commercial judgment:

- 🎯 **Explicit Commercial Trade-Offs** — Allocating constrained budgets across channels, influencer tiers, and compliance boundaries where multiple viable plans exist.
- 🗂️ **Multi-File Workspace Reconciliation** — Synthesizing scattered spreadsheets, media decks, creative briefs, and operational logs without structural simplification (**2,106 files across 14 formats** in the full 160-task suite).
- ⏳ **Decision-Time Commitment Under Uncertainty** — Every task is reconstructed backward from a completed practitioner deliverable with post-hoc outcomes sealed out, forcing defensible commitments before market outcomes materialize.

Across **2,080 offline runs** spanning **13 frontier model–harness systems**, CMO-Bench exposes a sharp **execution–judgment chasm**: agents pass file-delivery gates on **99.4%** of attempts, yet mean scores span only **0.1272 to 0.2257** (pooled mean **0.1645**) against a **0.9913** practitioner Oracle mean (≥ 0.90 bar).

This repository (`noumena-evaluation`) hosts Noumena AI's open-source marketing evaluation suite—currently shipping **15 de-identified Harbor v1.4 CMO-Bench task packages**, offline contract self-tests, and dataset utilities.

---

## 🏗️ Benchmark Scope & Construction

### Marketing Work Domains & Judgment Hierarchy

CMO-Bench organizes **160 practitioner-authored tasks** across **six marketing work domains**, **three campaign lifecycle stages** (Pre-Campaign, In-Campaign, Post-Campaign), and **Chinese, international, and cross-platform social ecosystems**, targeting **L2–L4** marketing judgment (convergent reconciliation, divergent trade-offs, and high-level allocation).

<p align="center">
  <img src="assets/fig2_domains_judgment.png" alt="Marketing work domains, 160-task distribution, and five-level judgment hierarchy L0-L4" width="96%">
</p>

| Work Domain | Primary Stage(s) | Full Suite Tasks | Full Suite Criteria | Social Platform | Tasks | Share | Criteria |
| :--- | :---: | :---: | :---: | :--- | :---: | :---: | :---: |
| **Insight & Strategies** | Pre | 38 | 802 | **rednote** | 49 | 30.6% | 1,027 |
| **Media Planning** | Pre | 27 | 571 | **Douyin** | 31 | 19.4% | 654 |
| **Influencer Marketing** | Pre / In / Post | 23 | 481 | **YouTube** | 15 | 9.4% | 308 |
| **Content Creation** | Pre / In | 22 | 458 | **Meta** | 12 | 7.5% | 260 |
| **Media Operations** | In / Post | 18 | 377 | **Other International**<sup>†</sup> | 23 | 14.4% | 472 |
| **Measurement & Review** | Post | 32 | 663 | **Cross-Platform** | 30 | 18.8% | 631 |
| **Total** | **94 / 31 / 35** | **160** | **3,352** | **Total** | **160** | **100%** | **3,352** |

<sup>†</sup> *Other International spans ten platforms led by X, Shopee, TikTok, LinkedIn, and BVOD/CTV.*

### Five-Stage Collaborative Construction Pipeline

<p align="center">
  <img src="assets/fig3_construction.png" alt="Five-stage expert and agent collaborative construction pipeline of CMO-Bench" width="96%">
</p>

1. **Expert Intake** — Senior practitioners author budget-bearing campaign briefs, sanitized workspace files, reference deliverables, and explicit `must` / `optional` / `forbidden` scoring rationales.
2. **Contract Authoring** — Authors and authoring agents seal post-hoc outcome leaks at decision cutoff and compile deontic rules into evidence-anchored criteria that credit valid constraint-respecting alternatives.
3. **Isolated Harbor Sandbox** — Each task is packaged into an offline `no-network` Harbor container with the verifier sealed from the agent, clearing schema checks plus live `Oracle >= 0.90` and `NOP = 0.00` boundary replays.
4. **Human Review Workbench** — Domain reviewers audit briefs, workspace files, rubrics, and blind trial outputs side by side to remove ambiguities, hindsight leaks, and scripting shortcuts.
5. **Psychometric Validation** — Across all 160 tasks, practitioner Oracle deliverables average **0.9913**, Cronbach's α = **0.945**, median item–rest discrimination reaches *r*<sub>*t*,−*t*</sub> = **0.352** (78.1% positive across 11 independent systems), and score–length correlation stays near zero (median *r* = **0.038**).

---

## ⚖️ Evaluation Framework

CMO-Bench decouples **minimal deterministic delivery gates** from **evidence-anchored LLM/VLM rubric verification** inside isolated **Harbor v1.4** containers:

- **Offline Rollout Isolation (`environment/`)** — Agents run under `no-network` isolation in `/workspace` (4 vCPU, 8 GiB RAM), reading sanitized inputs from `/workspace/task_folder/` and writing deliverables (PDF, PPTX, XLSX, DOCX, HTML, Markdown, etc.) to `/workspace/output/`.
- **Delivery-Completeness Gates (`G01`–`G02`)** — Zero-out gates verify only that at least one non-empty deliverable exists (`G01`) and parses cleanly with valid text or visual content (`G02`), isolating file execution from commercial judgment.
- **Evidence-Anchored LLM/VLM Judge (`tests/`)** — Each rubric criterion checks documentary anchors, pass/fail boundaries, and valid alternative credit using `deepseek-v4.1-flash` (`reasoning_effort=max`, `temperature=0`, configurable via environment variables). Every passing verdict requires a verbatim supporting excerpt from the submission, denying credit to generic boilerplate.
- **Verifiable Outputs** — The verifier writes a normalized score in `[0.0, 1.0]` to `/logs/verifier/reward.txt` and per-criterion audit logs to `/logs/verifier/details.json`.

> **Note on Suite Scope:** The full 160-task paper evaluation aggregates unweighted macro-averages over 3,352 equal-weight binary criteria (20–24 per task). The 15 open-source Harbor v1.4 packages in this repository ship standalone `llm_vlm` verifiers with weighted expert rubric trees (10–12 criteria per task, total weight 11–28) calibrated to `Oracle = 1.00` and `NOP = 0.00`.

---

## 📊 Main Results & Key Findings

### Frontier Leaderboard (160 Tasks × 13 Systems = 2,080 Offline Runs)

Full-suite pass@1 results from the [CMO-Bench Technical Report](https://arxiv.org/abs/2612.22656) grouped by agent harness (**bold** = highest in column, <ins>underline</ins> = second highest; practitioner Oracle mean = **0.9913**):

| Harness | Model | Overall | Insight & Strategies *(38)* | Media Planning *(27)* | Influencer Marketing *(23)* | Content Creation *(22)* | Media Operations *(18)* | Measurement & Review *(32)* | Est. API Cost |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Antigravity** | **Gemini-4-Carbon** | **0.2257** | **0.216** | <ins>0.193</ins> | <ins>0.235</ins> | **0.225** | **0.227** | **0.259** | $552 |
| **Antigravity** | Gemini-4-Neon | <ins>0.1959</ins> | 0.174 | 0.167 | **0.240** | <ins>0.175</ins> | 0.180 | 0.238 | $332 |
| **Claude Code** | Claude-Opus-5.5 | 0.1892 | 0.174 | **0.204** | 0.159 | <ins>0.175</ins> | 0.167 | <ins>0.239</ins> | $294 |
| **Claude Code** | Claude-Sonnet-5.5 | 0.1551 | 0.145 | 0.141 | 0.162 | 0.142 | 0.132 | 0.196 | $272 |
| **Pi** | Qwen4-Max | 0.1792 | <ins>0.202</ins> | 0.154 | 0.169 | 0.162 | 0.166 | 0.200 | $69 |
| **Pi** | MiniMax-M4 | 0.1527 | 0.155 | 0.132 | 0.174 | 0.158 | 0.141 | 0.155 | $170 |
| **Pi** | GLM-5.4 | 0.1484 | 0.131 | 0.130 | 0.166 | 0.164 | 0.148 | 0.162 | $161 |
| **Pi** | Kimi-K3.1-pro | 0.1479 | 0.132 | 0.143 | 0.167 | 0.135 | 0.159 | 0.161 | $160 |
| **Pi** | DeepSeek-V4.1-flash | 0.1384 | 0.117 | 0.126 | 0.155 | 0.153 | 0.138 | 0.152 | $155 |
| **Pi** | Grok-4.7 | 0.1272 | 0.120 | 0.114 | 0.151 | 0.122 | 0.114 | 0.141 | $303 |
| **Codex** | GPT-6.1-sol | 0.1651 | 0.159 | 0.148 | 0.203 | 0.124 | 0.193 | 0.172 | $53 |
| **Codex** | GPT-6.2-Astra | 0.1605 | 0.134 | 0.152 | 0.203 | 0.142 | 0.188 | 0.166 | $111 |
| **Codex** | GPT-6.2-sol | 0.1530 | 0.132 | 0.119 | 0.185 | 0.150 | <ins>0.197</ins> | 0.162 | $48 |

### Cost–Performance Frontier & The Execution–Judgment Cliff

<p align="center">
  <img src="assets/fig4_pareto_retention.png" alt="Cost-performance Pareto frontier and execution-to-judgment retention cliff across 13 frontier systems" width="94%">
</p>

- **Execution–Judgment Cliff (−79.8 pt):** Systems produce valid, parseable files on **99.4%** of runs (2,068 / 2,080), yet pass rates plunge immediately to **19.6%** on numeric tie-outs, **16.2%** on workflow detail, **15.1%** on strategic judgment, and **9.4%** on platform rules.
- **Steep Diminishing Returns on Spend:** Full-suite API costs span **$48 to $552**. **Qwen4-Max** ($69, score **0.1792**) forms a sharp Pareto knee—outscoring several models costing ~4× more—while reaching the upper frontier with **Gemini-4-Carbon** ($552, **0.2257**) requires 8× the spend for +4.65 points.

### Regional Ecosystem Gap & Harness-Invariant Bottlenecks

<p align="center">
  <img src="assets/fig5_ecosystem_failures.png" alt="International vs. China platform score gap and harness-invariant failure composition across 36,402 missed criteria" width="94%">
</p>

- **Regional Platform Transfer Gap (−5.2 pt):** Pooled accuracy drops from **0.200** on the 50 international single-platform tasks to **0.148** on both the 80 China tasks (rednote / Douyin) and 30 cross-platform briefs; US proprietary models experience steeper drops (−6.1 pt) than China-origin models (−3.7 pt).
- **Harness-Invariant Failure Structure:** Across **36,402 missed criteria**, commercial judgment deficits account for **90.9%** of misses across every harness (**34.0%** quantitative tie-out errors, **33.3%** operational workflow omissions, **23.7%** strategic positioning gaps), while the remaining **9.1%** expose two-sided governance failures (**6.1%** delivery/compliance defects and **3.0%** over-conservative refusals).

For complete psychometric analyses, task-level heatmaps, and ablation studies, please refer to the [arXiv paper](https://arxiv.org/abs/2612.22656) and the interactive dashboard at [marketinglastexam.ai](https://marketinglastexam.ai).

---

## 📦 Open-Source Tasks (15 Harbor v1.4 Packages)

All **15 de-identified Harbor v1.4 task packages** are hosted directly in [`cmo-bench/tasks/`](cmo-bench/tasks) (mirrored 1:1 with [HuggingFace `Noumena-AI/CMO-Bench`](https://huggingface.co/datasets/Noumena-AI/CMO-Bench)) and pass verifier self-check (`Oracle = 1.00`, `NOP = 0.00`). Machine-readable metadata is indexed in [`cmo-bench/manifest.json`](cmo-bench/manifest.json).

| # | Task ID | Domain | Stage | Channel | Workspace Files | Reference Deliverable | Criteria / Weight |
| :-: | :--- | :--- | :-: | :-: | :-: | :--- | :-: |
| 1 | [`cmo-01-browser-launch`](cmo-bench/tasks/cmo-01-browser-launch) | Insight & Strategies | Pre-Campaign | X | 6 | `helios-launch-web-print.pdf` | 11 / 21 |
| 2 | [`cmo-02-camping-operations`](cmo-bench/tasks/cmo-02-camping-operations) | Insight & Strategies | Pre-Campaign | Douyin | 7 | `outdoor-camping-operation.pdf` | 10 / 17 |
| 3 | [`cmo-04-apparel-media`](cmo-bench/tasks/cmo-04-apparel-media) | Media Planning | Pre-Campaign | Cross-Platform | 9 | `project-apparel-media.pdf` | 12 / 12 |
| 4 | [`cmo-05-skincare-local`](cmo-bench/tasks/cmo-05-skincare-local) | Media Planning | Pre-Campaign | Douyin | 7 | `project-skincare-local.pdf` | 12 / 12 |
| 5 | [`cmo-06-beauty-seeding`](cmo-bench/tasks/cmo-06-beauty-seeding) | Media Planning | Pre-Campaign | rednote | 9 | `project-beauty-seeding.pdf` | 12 / 27 |
| 6 | [`cmo-07-streaming-recap`](cmo-bench/tasks/cmo-07-streaming-recap) | Influencer Marketing | Post-Campaign | Twitch | 6 | `project-streaming-recap.pdf` | 11 / 25 |
| 7 | [`cmo-08-chocolate-partners`](cmo-bench/tasks/cmo-08-chocolate-partners) | Influencer Marketing | Pre-Campaign | Douyin | 17 | `project-chocolate-partners.pdf` | 10 / 22 |
| 8 | [`cmo-09-snack-creators`](cmo-bench/tasks/cmo-09-snack-creators) | Influencer Marketing | Post-Campaign | TikTok | 4 | `cravebites-tiktok-case-study.pdf` | 10 / 21 |
| 9 | [`cmo-10-otc-content`](cmo-bench/tasks/cmo-10-otc-content) | Content Creation | Pre-Campaign | Douyin | 7 | `project-otc-content.pdf` | 10 / 22 |
| 10 | [`cmo-13-chocolate-operations`](cmo-bench/tasks/cmo-13-chocolate-operations) | Media Operations | In-Campaign | Douyin | 8 | `project-chocolate-operations.pdf` | 11 / 25 |
| 11 | [`cmo-14-hotel-operations`](cmo-bench/tasks/cmo-14-hotel-operations) | Media Operations | In-Campaign | Douyin | 8 | `project-hotel-operations.pptx` | 12 / 27 |
| 12 | [`cmo-15-film-relaunch`](cmo-bench/tasks/cmo-15-film-relaunch) | Media Operations | In-Campaign | Meta | 9 | `project-film-relaunch.pdf` | 11 / 11 |
| 13 | [`cmo-16-meta-incrementality`](cmo-bench/tasks/cmo-16-meta-incrementality) | Measurement & Review | Post-Campaign | Meta | 13 | `project-meta-incrementality.pdf` | 12 / 28 |
| 14 | [`cmo-17-film-reach`](cmo-bench/tasks/cmo-17-film-reach) | Measurement & Review | Post-Campaign | X | 7 | `project-film-reach.pdf` | 10 / 22 |
| 15 | [`cmo-18-telecom-b2b`](cmo-bench/tasks/cmo-18-telecom-b2b) | Measurement & Review | Post-Campaign | LinkedIn | 7 | `project-telecom-b2b.pdf` | 10 / 22 |

---

## 🚀 Quickstart

### 1. Clone the repository (or download the HuggingFace mirror)

All 15 Harbor v1.4 task packages are bundled directly under `./cmo-bench/tasks/`:

```bash
git clone https://github.com/Noumena-Marketing-AI/noumena-evaluation.git
cd noumena-evaluation
```

If you prefer fetching only the dataset mirror from HuggingFace:

```bash
python3 scripts/download_dataset.py --output-dir ./cmo-bench-data
# or directly via the HuggingFace CLI:
hf download Noumena-AI/CMO-Bench --repo-type dataset --local-dir ./cmo-bench-data
```

### 2. Run offline verifier contract self-tests (no API key required)

Validate rubric schemas, 1:1 criterion documentation coverage, NOP zeroing, and evidence-grounding contracts across all 15 tasks:

```bash
python3 scripts/verify_contracts.py
```

### 3. Configure the judge and build standalone Harbor containers

```bash
export JUDGE_API_KEY="<your-api-key>"
# Optional overrides (defaults shown):
export JUDGE_API_BASE="https://api.deepseek.com/v1"
export JUDGE_MODEL="deepseek-v4.1-flash"

# Build the offline agent rollout container and separate verifier container
docker build -t cmo-01-env ./cmo-bench/tasks/cmo-01-browser-launch/environment
docker build -t cmo-01-verifier ./cmo-bench/tasks/cmo-01-browser-launch/tests
```

Agents execute offline inside `/workspace`, inspect sanitized campaign materials in `/workspace/task_folder/`, and write deliverables to `/workspace/output/`. The verifier (`tests/test.sh`) writes normalized scores in `[0.0, 1.0]` to `/logs/verifier/reward.txt` and per-criterion evidence logs to `/logs/verifier/details.json`.

> **API Key Safety:** Never commit `JUDGE_API_KEY` or provider credentials to Git or include them inside task containers or output deliverables.

---

## 📁 Repository Structure

```text
noumena-evaluation/
├── README.md
├── assets/                                # High-resolution figures from the CMO-Bench paper
│   ├── fig1_marketing_judgment.png
│   ├── fig2_domains_judgment.png
│   ├── fig3_construction.png
│   ├── fig4_pareto_retention.png
│   └── fig5_ecosystem_failures.png
├── cmo-bench/
│   ├── manifest.json                      # Machine-readable metadata index for all 15 tasks
│   └── tasks/                             # 15 standalone Harbor v1.4 task packages
│       └── cmo-*/
│           ├── task.toml                  # Harbor v1.4 task, resource, and verifier manifest
│           ├── instruction.md             # Decision-time campaign brief
│           ├── environment/               # Offline rollout Dockerfile + sanitized task_folder/
│           ├── solution/                  # Oracle solve.sh + practitioner reference deliverable
│           └── tests/                     # rubric.json + LLM/VLM verifier + offline unit tests
└── scripts/
    ├── download_dataset.py                # Download Noumena-AI/CMO-Bench mirror from HuggingFace
    └── verify_contracts.py                # Run offline verifier contract tests across all tasks
```

---

## 🏆 Leaderboard & Data Sanitization

- **Official Leaderboard:** Visit **[marketinglastexam.ai](https://marketinglastexam.ai)** to browse full 160-task rankings, domain/stage comparisons, Pareto curves, and error diagnostics. To inquire about evaluating a frontier agent on the full private benchmark or collaborating on upcoming releases, please reach out to **[hello@noumena.com.cn](mailto:hello@noumena.com.cn)**.
- **Data Sanitization Statement:** All tasks, workspace files, and practitioner reference deliverables in CMO-Bench are authored by domain experts from realistic marketing workflows and fully de-identified/sanitized for research benchmarking; no confidential client data, business secrets, or NDA-protected assets are included.

---

## 🙏 Acknowledgements

CMO-Bench is developed by **Noumena AI** in collaboration with researchers from **Nanjing University of Aeronautics and Astronautics**, **Shanghai Jiao Tong University**, **Tsinghua University**, and **The Hong Kong University of Science and Technology**, together with the **Noumena Expert Group** and practitioner contributors.

---

## 📝 Citation

If you use CMO-Bench or this evaluation suite in your research, please cite our technical report:

```bibtex
@misc{zou2026cmobenchmeasuringmarketingjudgment,
      title={CMO-Bench: Measuring Marketing Judgment of AI Agents Across the Digital Campaign Lifecycle},
      author={Guanyun Zou and Fei Ye and Tianyi Zhang and Zeming Liu and Jianghao Lin and Quanming Yao and Yangqiu Song and Jiajun Li and Huan Zhao},
      year={2026},
      eprint={2612.22656},
      archivePrefix={arXiv},
      primaryClass={cs.AI},
      url={https://arxiv.org/abs/2612.22656},
}
```

---

## 📬 Contact

For benchmark inquiries, leaderboard evaluation, or research collaboration, please contact **[hello@noumena.com.cn](mailto:hello@noumena.com.cn)**.
