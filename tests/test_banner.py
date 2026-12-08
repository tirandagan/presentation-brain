#!/usr/bin/env python3
"""Tests for the welcome banner shown when the brain is loaded or first used.

`references/banner.txt` is the single source; the skill, the vault's Start Here
note, the installer, and the CLI must show exactly that text.

Run: python3 tests/test_banner.py
"""
from __future__ import annotations

import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
BANNER = (REPO / "references" / "banner.txt").read_text(encoding="utf-8")
CREDIT = "by Tiran Dagan (tdagan@stevens.edu)"


class BannerTests(unittest.TestCase):
    def test_banner_is_plain_ascii_with_credit(self) -> None:
        self.assertTrue(BANNER.isascii())
        self.assertIn("Presentation Brain", BANNER)
        self.assertIn(CREDIT, BANNER)
        self.assertLessEqual(max(len(line) for line in BANNER.splitlines()), 60)

    def test_skill_and_start_here_show_the_same_banner(self) -> None:
        fenced = "```\n" + BANNER + "```\n"
        for rel in ("SKILL.md", "assets/template-brain/wiki/meta/Start Here.md"):
            with self.subTest(rel=rel):
                self.assertIn(fenced, (REPO / rel).read_text(encoding="utf-8"))
        self.assertIn("Print this once, at the start of your first reply", (REPO / "SKILL.md").read_text(encoding="utf-8"))

    def test_installer_shows_banner_unless_quiet(self) -> None:
        with tempfile.TemporaryDirectory(prefix="presentation-brain-banner-") as tmp:
            env = {**os.environ, "PRESENTATION_BRAIN_INSTALL_HOME": tmp}
            shown = subprocess.run(["bash", "install.sh"], cwd=REPO, env=env, text=True, capture_output=True, check=True)
            self.assertIn(BANNER, shown.stdout)
            self.assertTrue((Path(tmp) / ".claude" / "skills" / "presentation-brain" / "references" / "banner.txt").is_file())
            quiet = subprocess.run(["bash", "install.sh"], cwd=REPO, env={**env, "PRESENTATION_BRAIN_QUIET": "1"}, text=True, capture_output=True, check=True)
            self.assertNotIn(CREDIT, quiet.stdout)
            subprocess.run(["bash", "uninstall.sh"], cwd=REPO, env=env, text=True, capture_output=True, check=True)

    def test_cli_keeps_piped_output_clean(self) -> None:
        proc = subprocess.run([sys.executable, "-m", "presentation_brain.cli", "eval", "--json"], cwd=REPO, text=True, capture_output=True, check=False)
        self.assertNotIn(CREDIT, proc.stdout + proc.stderr)


if __name__ == "__main__":
    unittest.main(verbosity=1)
