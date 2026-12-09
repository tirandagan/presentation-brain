#!/usr/bin/env python3
"""Tests for the scaffold-text audit check. Standard library only; offline.

Run: python3 tests/test_scaffold_text.py
"""
from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "scripts"))

import audit_brain  # noqa: E402


def write(root: Path, rel: str, text: str) -> None:
    path = root / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


class ScaffoldTextCheck(unittest.TestCase):
    def test_flags_generator_text(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write(root, "references/claim-ledger.md", "| C001 | RQ01 | The seed question named X is unresolved until the operator records dated evidence. |\n")
            write(root, "assets/template-brain/wiki/reports/Weekly Report.md", "This report is a scaffold until source intake and research refresh are complete.\n")
            write(root, "agents/secretary.md", "- This scaffold does not contain current domain facts yet.\n")
            ok, score, notes, critical = audit_brain.check_scaffold_text(root)
            self.assertFalse(ok)
            self.assertEqual(len(critical), 3)
            self.assertLess(score, 100)
            self.assertTrue(any("claim-ledger.md" in note for note in notes))

    def test_allows_domain_uses_of_scaffold_words(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write(root, "references/claim-ledger.md", "| C009 | RQ02 | Assertion-evidence slides help. | evidence-based | src-014b | SINGLE-SOURCE | none independent |\n")
            write(root, "assets/template-brain/wiki/concepts/Cognitive Load.md", "Calibrate instructional scaffolding to audience prior knowledge. Delete default bullet placeholders.\n")
            write(root, "examples/sample-vault/wiki/flows/Claim Verification Flow.md", "Mark claims as `SINGLE-SOURCE` until a second independent source is recorded.\n")
            ok, score, notes, critical = audit_brain.check_scaffold_text(root)
            self.assertTrue(ok, notes)
            self.assertEqual(score, 100)
            self.assertEqual(critical, [])


if __name__ == "__main__":
    unittest.main()
