#!/bin/bash
set -euo pipefail
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
OUT_DIR="${OUTPUT_DIR:-/workspace/output}"
mkdir -p "$OUT_DIR"
cp -a "$SCRIPT_DIR/artifacts/." "$OUT_DIR/"
