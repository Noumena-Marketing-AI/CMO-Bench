#!/usr/bin/env python3
"""Download the CMO-Bench Harbor dataset from HuggingFace."""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

DEFAULT_REPO_ID = "Noumena-AI/CMO-Bench"


def main() -> int:
    parser = argparse.ArgumentParser(description="Download CMO-Bench from HuggingFace.")
    parser.add_argument("--repo-id", default=DEFAULT_REPO_ID, help="HuggingFace dataset repo ID.")
    parser.add_argument("--revision", default="main", help="Dataset revision/branch/commit.")
    parser.add_argument("--output-dir", default="cmo-bench-data", help="Local destination directory.")
    args = parser.parse_args()

    try:
        from huggingface_hub import snapshot_download
    except ImportError:
        print(
            "Error: huggingface_hub is required. Install with: pip install huggingface_hub",
            file=sys.stderr,
        )
        return 1

    out_dir = Path(args.output_dir).resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    path = snapshot_download(
        repo_id=args.repo_id,
        repo_type="dataset",
        revision=args.revision,
        local_dir=str(out_dir),
    )
    print(f"Downloaded {args.repo_id}@{args.revision} to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
