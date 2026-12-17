#!/usr/bin/env python3
"""Run offline Harbor verifier contract self-tests across all CMO-Bench tasks."""
from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify downloaded CMO-Bench Harbor tasks offline.")
    parser.add_argument(
        "tasks_dir",
        nargs="?",
        default="cmo-bench-data/tasks",
        help="Path to the directory containing cmo-* Harbor task folders.",
    )
    args = parser.parse_args()

    tasks_dir = Path(args.tasks_dir).resolve()
    if not tasks_dir.is_dir():
        print(f"Error: tasks directory not found: {tasks_dir}", file=sys.stderr)
        return 1

    task_dirs = sorted(p for p in tasks_dir.iterdir() if p.is_dir() and p.name.startswith("cmo-"))
    if not task_dirs:
        print(f"Error: no cmo-* task directories found under {tasks_dir}", file=sys.stderr)
        return 1

    passed_tests = 0
    failed_tasks = []

    for task_dir in task_dirs:
        test_file = task_dir / "tests" / "test_verifier.py"
        if not test_file.is_file():
            failed_tasks.append((task_dir.name, "missing tests/test_verifier.py"))
            continue

        proc = subprocess.run(
            [sys.executable, "-B", str(test_file)],
            capture_output=True,
            text=True,
        )
        if proc.returncode != 0:
            failed_tasks.append((task_dir.name, proc.stderr.strip() or proc.stdout.strip()))
            print(f"[FAIL] {task_dir.name}")
        else:
            match = re.search(r"Ran (\d+) tests?", proc.stderr)
            count = int(match.group(1)) if match else 0
            passed_tests += count
            print(f"[PASS] {task_dir.name} ({count} tests)")

    print(f"\nSummary: {len(task_dirs) - len(failed_tasks)}/{len(task_dirs)} tasks passed ({passed_tests} unit tests).")
    if failed_tasks:
        for name, detail in failed_tasks:
            print(f"\n--- {name} ---\n{detail}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
