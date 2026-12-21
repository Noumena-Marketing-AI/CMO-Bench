#!/usr/bin/env python3
"""Pure-stdlib deterministic unit tests for Harbor rubric & verifier contract."""
from __future__ import annotations

import ast
import importlib.util
import json
import os
import tempfile
import unittest
from pathlib import Path

TESTS_DIR = Path(__file__).resolve().parent


def _load_verify_core():
    spec = importlib.util.spec_from_file_location("verify_core_mod", TESTS_DIR / "verify_core.py")
    mod = importlib.util.module_from_spec(spec)
    assert spec and spec.loader
    spec.loader.exec_module(mod)
    return mod


class TestHarborVerifierContract(unittest.TestCase):
    def test_python_files_parse_cleanly(self):
        for name in ("verify.py", "verify_core.py", "test_verifier.py"):
            p = TESTS_DIR / name
            self.assertTrue(p.is_file(), f"missing {name}")
            ast.parse(p.read_text(encoding="utf-8"), filename=name)

    def test_rubric_three_level_tree_and_gates(self):
        rubric = json.loads((TESTS_DIR / "rubric.json").read_text(encoding="utf-8"))
        for key in ("schema_version", "task", "version", "scoring_mode", "score_meaning", "dimensions"):
            self.assertTrue(rubric.get(key), f"missing top-level key {key}")
        gates = rubric.get("gates") or []
        self.assertGreaterEqual(len(gates), 2)
        seen_ids = set()
        for dim in rubric["dimensions"]:
            did = str(dim.get("id", "")).strip()
            self.assertTrue(did)
            for crit in dim.get("criteria") or []:
                cid = str(crit.get("id", "")).strip()
                self.assertTrue(cid)
                self.assertNotIn(cid, seen_ids)
                seen_ids.add(cid)
                for req in (
                    "sub_category", "name", "judge_type", "weight",
                    "reference_anchors", "business_impact", "pass_boundary",
                    "fail_boundary", "acceptable_alternatives", "independent_increment", "implementation",
                ):
                    self.assertTrue(crit.get(req) not in (None, ""), f"{cid} missing {req}")
        self.assertGreaterEqual(len(seen_ids), 10)

    def test_readme_covers_all_rubric_ids(self):
        rubric = json.loads((TESTS_DIR / "rubric.json").read_text(encoding="utf-8"))
        readme = (TESTS_DIR / "README.md").read_text(encoding="utf-8")
        for g in rubric.get("gates") or []:
            self.assertIn(g["id"], readme)
        for dim in rubric["dimensions"]:
            for crit in dim.get("criteria") or []:
                self.assertIn(crit["id"], readme)

    def test_nop_empty_output_writes_zero_reward(self):
        vc = _load_verify_core()
        with tempfile.TemporaryDirectory() as td:
            out_dir = Path(td) / "output"
            log_dir = Path(td) / "logs"
            out_dir.mkdir()
            vc.OUTPUT_DIR = out_dir
            vc.LOG_DIR = log_dir
            vc.TESTS_DIR = TESTS_DIR
            rc = vc.main()
            self.assertEqual(rc, 0)
            self.assertEqual((log_dir / "reward.txt").read_text(encoding="utf-8").strip(), "0.0")

    def test_evidence_grounding_checks(self):
        vc = _load_verify_core()
        cand_norm = vc.normalize("The brand should focus on Xiaohongshu KFS seeding and cap CPC within 2.5 RMB")
        self.assertTrue(vc.valid_evidence({"pass": True, "quote": ["focus on Xiaohongshu KFS seeding"], "reason": "verbatim match"}, cand_norm))
        self.assertFalse(vc.valid_evidence({"pass": True, "quote": ["completely fabricated nonexistent sentence"], "reason": "fabricated"}, cand_norm))
        self.assertTrue(vc.valid_evidence({"pass": False, "quote": [], "reason": "not satisfied"}, cand_norm))


if __name__ == "__main__":
    unittest.main()
