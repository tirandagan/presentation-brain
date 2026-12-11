#!/usr/bin/env python3
"""Tests for the Presentation Brain domain adapter (importer, time planner, myth
scanner, critique scorer, report renderer). Standard library only; offline.

Run: python3 tests/test_adapter.py
"""
from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
SCRIPTS = REPO / "scripts"
FIXTURES = REPO / "tests" / "fixtures"
sys.path.insert(0, str(SCRIPTS))

import import_deck  # noqa: E402
import plan_time_budget  # noqa: E402
import presentation_adapter as pa  # noqa: E402
import render_critique_report  # noqa: E402
import scan_myths  # noqa: E402
import score_critique  # noqa: E402

PPTX = FIXTURES / "sample-deck.pptx"
MD_DECK = FIXTURES / "sample-deck.md"
TALK = FIXTURES / "sample-talk-track.md"
BRIEF = FIXTURES / "sample-brief.json"
LOCAL_PATH_MARKERS = ("/Users/", "/home/", "C:\\Users\\")


def fixture_presentation() -> dict:
    return import_deck.build_presentation(str(PPTX), str(TALK))


def brief(**overrides) -> dict:
    data = json.loads(BRIEF.read_text(encoding="utf-8"))
    data.update(overrides)
    return data


class ImporterTests(unittest.TestCase):
    def test_pptx_slides_titles_notes_and_media(self):
        pres = import_deck.build_presentation(str(PPTX))
        deck = pres["deck"]
        self.assertEqual(deck["format"], "pptx")
        self.assertEqual(deck["slide_count"], 8)
        self.assertEqual(deck["slides"][0]["title"], "Why New Users Leave in Week One")
        self.assertEqual(deck["slides"][-1]["title"], "Questions?")
        agenda = deck["slides"][1]
        self.assertEqual(agenda["max_bullet_group"], 6)
        self.assertIn("93% of communication is nonverbal", deck["slides"][2]["notes"])
        self.assertEqual(deck["slides"][3]["charts"], 1)
        self.assertEqual(deck["slides"][5]["images"][0]["alt"], "Mock-up of the starter template picker")
        self.assertEqual(deck["source"]["name"], "sample-deck.pptx")
        self.assertEqual(pres["talk_track"]["source"]["kind"], "speaker-notes")
        self.assertTrue(all(s["tag"] in pa.MODULE_TAGS for s in pres["talk_track"]["sections"]))

    def test_markdown_deck_notes_images_and_front_matter(self):
        deck = import_deck.build_presentation(str(MD_DECK))["deck"]
        self.assertEqual(deck["format"], "markdown")
        self.assertEqual([s["title"] for s in deck["slides"]], ["Search Latency Review", "Latency", "Caching", "Thank you"])
        self.assertIn("by the end you will know", deck["slides"][0]["notes"])
        self.assertIn("840 ms to 410 ms", deck["slides"][1]["notes"])
        self.assertEqual(deck["slides"][1]["images"], [{"alt": ""}])
        self.assertEqual(deck["slides"][2]["max_bullet_group"], 4)
        self.assertNotIn("marp", json.dumps(deck["slides"]))

    def test_markdown_deck_split_on_headings_without_separators(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "deck.md"
            path.write_text("# One\n\n- a\n- b\n\n## Two\n\nBody text\n\n## Three\n", encoding="utf-8")
            deck = import_deck.build_presentation(str(path))["deck"]
        self.assertEqual([s["title"] for s in deck["slides"]], ["One", "Two", "Three"])

    def test_talk_track_modules_and_tags(self):
        talk = fixture_presentation()["talk_track"]
        self.assertEqual(talk["source"]["kind"], "talk-track")
        titles = [s["title"] for s in talk["sections"]]
        self.assertEqual(titles[0], "Opening")
        self.assertEqual(titles[-1], "Close")
        tags = {s["title"]: s["tag"] for s in talk["sections"]}
        self.assertEqual(tags["What we tried that failed"], "optional")
        self.assertEqual(tags["A customer story"], "support")
        self.assertTrue(all(s["tag_source"] == "explicit" for s in talk["sections"]))
        self.assertEqual(talk["total_words"], sum(s["words"] for s in talk["sections"]))

    def test_output_matches_schema(self):
        errors = pa.check_schema(fixture_presentation(), pa.load_schema("presentation.schema.json"))
        self.assertEqual(errors, [])


class MalformedInputTests(unittest.TestCase):
    def assert_error(self, fn, *args, contains: str):
        with self.assertRaises(pa.AdapterError) as ctx:
            fn(*args)
        self.assertIn(contains, str(ctx.exception))

    def test_malformed_pptx(self):
        self.assert_error(import_deck.build_presentation, str(FIXTURES / "malformed-deck.pptx"), contains="not a valid .pptx")

    def test_zip_without_presentation_part(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "fake.pptx"
            with zipfile.ZipFile(path, "w") as zf:
                zf.writestr("hello.txt", "not a deck")
            self.assert_error(import_deck.build_presentation, str(path), contains="missing ppt/presentation.xml")

    def test_unsupported_extension_and_empty_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            key = Path(tmp) / "talk.key"
            key.write_text("keynote", encoding="utf-8")
            self.assert_error(import_deck.build_presentation, str(key), contains="unsupported deck format")
            empty = Path(tmp) / "empty.md"
            empty.write_text("", encoding="utf-8")
            self.assert_error(import_deck.build_presentation, str(empty), contains="empty")

    def test_remote_url_refused(self):
        self.assert_error(import_deck.build_presentation, "https://docs.example.org/deck.pptx", contains="offline")

    def test_invalid_brief(self):
        with self.assertRaises(pa.AdapterError) as ctx:
            pa.load_brief(str(FIXTURES / "invalid-brief.json"))
        message = str(ctx.exception)
        self.assertIn("time_minutes", message)
        self.assertIn("town-hall", message)

    def test_cli_exit_code_two_on_malformed_input(self):
        proc = subprocess.run([sys.executable, str(SCRIPTS / "import_deck.py"), "--deck", str(FIXTURES / "malformed-deck.pptx")],
                              capture_output=True, text=True, check=False)
        self.assertEqual(proc.returncode, 2)
        self.assertIn("ERROR:", proc.stderr)


class NoCredentialsTests(unittest.TestCase):
    def test_pipeline_runs_without_credentials_or_home(self):
        env = {"PATH": os.environ.get("PATH", "/usr/bin:/bin")}
        with tempfile.TemporaryDirectory() as tmp:
            pres, crit, report = Path(tmp) / "p.json", Path(tmp) / "c.json", Path(tmp) / "r.md"
            steps = [
                ["import_deck.py", "--deck", str(PPTX), "--talk-track", str(TALK), "--out", str(pres)],
                ["score_critique.py", "--presentation", str(pres), "--brief", str(BRIEF), "--out", str(crit)],
                ["render_critique_report.py", "--critique", str(crit), "--out", str(report)],
            ]
            for step in steps:
                proc = subprocess.run([sys.executable, str(SCRIPTS / step[0]), *step[1:]], env=env,
                                      capture_output=True, text=True, check=False)
                self.assertEqual(proc.returncode, 0, proc.stderr)
            for path in (pres, crit, report):
                text = path.read_text(encoding="utf-8")
                for marker in (*LOCAL_PATH_MARKERS, tmp):
                    self.assertNotIn(marker, text, f"local path leaked into {path.name}")


class TimePlanTests(unittest.TestCase):
    def test_word_budget_and_section_targets(self):
        result = plan_time_budget.plan(10)
        self.assertEqual(result["word_budget"], {"plan": 1300, "min": 1200, "max": 1500})
        self.assertEqual(result["section_targets"]["close"], [0.05, 0.10])

    def test_qa_buffer_and_formats(self):
        self.assertEqual(plan_time_budget.plan(10, qa_buffer=2)["talk_slot_minutes"], 8)
        self.assertEqual(plan_time_budget.plan(10, fmt="3mt")["talk_slot_minutes"], 3.0)
        check = plan_time_budget.plan(5, fixture_presentation(), fmt="ignite")["format_check"]
        self.assertTrue(any("exactly 20 slide" in issue for issue in check["issues"]))
        with self.assertRaises(pa.AdapterError):
            plan_time_budget.plan(5, qa_buffer=5)
        with self.assertRaises(pa.AdapterError):
            plan_time_budget.plan(0)

    def test_cut_plan_protects_opening_close_and_core(self):
        pres = fixture_presentation()
        result = plan_time_budget.plan(5, pres, qa_buffer=1)
        sections = pres["talk_track"]["sections"]
        core = {s["n"] for s in sections if s["tag"] == "core"} | {1, len(sections)}
        self.assertGreater(result["talk_track"]["overrun_pct"], 10)
        for level in result["cut_plan"]:
            kept = {m["n"] for m in level["kept"]}
            self.assertTrue(core <= kept, level["level"])
            if level["fits"]:
                self.assertLessEqual(level["words"], level["budget_words"])
            else:
                self.assertIn("never speak faster", level["note"])
        full = result["cut_plan"][0]
        self.assertTrue(full["fits"])
        self.assertIn("A customer story", [m["title"] for m in full["move_to_appendix_or_qa"]])

    def test_section_split_flags_short_close(self):
        split = plan_time_budget.plan(5, fixture_presentation())["talk_track"]["section_split"]
        self.assertEqual(split["parts"]["close"]["status"], "under")
        self.assertEqual(split["parts"]["intro"]["status"], "ok")


class MythScannerTests(unittest.TestCase):
    def setUp(self):
        self.myths = scan_myths.load_registry()

    def test_registry_matches_schema_and_ledger(self):
        registry = pa.load_json(pa.MYTH_REGISTRY_PATH)
        self.assertEqual(pa.check_schema(registry, pa.load_schema("myth-registry.schema.json")), [])
        ledger = pa.load_ledger()
        for myth in registry["myths"]:
            for sid in myth["sources"]:
                self.assertIn(sid, ledger, f"{myth['id']} cites unknown source {sid}")

    def test_fixture_myths_detected(self):
        hits = scan_myths.scan_presentation(fixture_presentation(), self.myths)
        found = {(h["myth_id"], h["location"].split(" (")[0]) for h in hits}
        self.assertIn(("M01", "slide 3 notes"), found)
        self.assertIn(("M02", "talk track section 3"), found)
        md_hits = scan_myths.scan_presentation(import_deck.build_presentation(str(MD_DECK)), self.myths)
        self.assertIn("M09", {h["myth_id"] for h in md_hits})

    def test_each_myth_has_a_positive_example(self):
        examples = {
            "M01": "Remember that 93% of communication is nonverbal.",
            "M02": "Your audience has the attention span of a goldfish, about 8 seconds.",
            "M03": "Power posing boosts testosterone before you go on stage.",
            "M04": "A good story releases oxytocin in the audience.",
            "M05": "Neuroscience proves 18 minutes is the limit of attention.",
            "M06": "If they cut your time, just talk faster.",
            "M07": "Most people speak at 150 words per minute in natural conversation.",
            "M08": "Always maintain eye contact to persuade the room.",
            "M09": "Never use text on your slides.",
            "M10": "Decoration on charts always hurts comprehension.",
        }
        for myth_id, sentence in examples.items():
            hits = scan_myths.scan_text("test", sentence, self.myths)
            self.assertIn(myth_id, {h["myth_id"] for h in hits}, sentence)

    def test_clean_sentences_not_flagged(self):
        clean = [
            "We took a 10-minute break after the demo.",
            "Our attention to detail shows in the release notes.",
            "Strike a power pose for the team photo.",
            "The talk runs 18 minutes including the demo.",
            "Speed up the build by caching dependencies.",
            "Eye contact helps you read the room.",
        ]
        for sentence in clean:
            self.assertEqual(scan_myths.scan_text("test", sentence, self.myths), [], sentence)


class ScorerTests(unittest.TestCase):
    def setUp(self):
        self.ledger = pa.load_ledger()
        self.critique = score_critique.score(fixture_presentation(), brief(), self.ledger)

    def test_verdict_and_expected_findings(self):
        c = self.critique
        self.assertEqual(c["verdict"], "blocked")
        checks = {(f["severity"], f["check"]) for f in c["findings"]}
        for expected in [("P0", "time-fit"), ("P1", "section-split"), ("P1", "myth"), ("P1", "density"),
                         ("P2", "chunking"), ("P2", "alt-text"), ("P2", "closing")]:
            self.assertIn(expected, checks)

    def test_findings_are_numbered_sorted_and_sourced(self):
        findings = self.critique["findings"]
        self.assertEqual([f["id"] for f in findings], [f"F{i}" for i in range(1, len(findings) + 1)])
        order = [pa.SEVERITIES.index(f["severity"]) for f in findings]
        self.assertEqual(order, sorted(order))
        for f in findings:
            self.assertTrue(f["sources"], f["id"])
            for sid in f["sources"]:
                self.assertIn(sid, self.ledger)
        self.assertEqual(pa.check_schema(self.critique, pa.load_schema("critique.schema.json")), [])

    def test_judgment_items_are_not_invented(self):
        self.assertTrue(all(d["score"] is None for d in self.critique["story"]["dimensions"]))
        self.assertTrue(all(h["score"] is None and h["status"] == "judgment-required" for h in self.critique["heuristics"]))
        self.assertEqual(len(self.critique["heuristics"]), 10)

    def test_deterministic(self):
        again = score_critique.score(fixture_presentation(), brief(), self.ledger)
        self.assertEqual(pa.dump_json(self.critique), pa.dump_json(again))

    def test_forum_changes_the_rules(self):
        decision = score_critique.score(fixture_presentation(), brief(forum="decision", goal="decide"), self.ledger)
        self.assertIn("headline", {f["check"] for f in decision["findings"]})
        self.assertNotIn("density", {f["check"] for f in decision["findings"]})
        pre_read = score_critique.score(fixture_presentation(), brief(forum="pre-read"), self.ledger)
        self.assertIsNone(pre_read["density"]["threshold_words_per_slide"])
        self.assertNotIn("density", {f["check"] for f in pre_read["findings"]})
        ignite = score_critique.score(fixture_presentation(), brief(format="ignite", time_minutes=5, qa_buffer_minutes=0), self.ledger)
        self.assertIn(("P0", "format"), {(f["severity"], f["check"]) for f in ignite["findings"]})


class RendererTests(unittest.TestCase):
    def setUp(self):
        self.ledger = pa.load_ledger()
        self.critique = score_critique.score(fixture_presentation(), brief(), self.ledger)
        self.report = render_critique_report.render(self.critique, self.ledger)

    def test_report_order_and_content(self):
        headings = [line for line in self.report.splitlines() if line.startswith("## ")]
        self.assertEqual(headings, ["## Scores", "## Fit check", "## Strengths", "## Priority findings (P0-P1)",
                                    "## Persona red flags", "## Minor notes (P2-P3)", "## Story and readiness review",
                                    "## Slide heuristics", "## Cut plan", "## Manual checks", "## Sources"])
        self.assertIn("**Verdict:** Blocked", self.report)
        self.assertIn("| F1 | P0 |", self.report)
        self.assertIn("Fix first: F1", self.report)
        self.assertIn("never speak faster", self.report)
        self.assertNotIn("[[", self.report)
        self.assertNotIn("___", self.report)

    def test_every_cited_source_resolves_to_a_url(self):
        for sid in self.critique["sources_cited"]:
            self.assertIn(f"- {sid}: ", self.report)
            self.assertIn(self.ledger[sid]["url"], self.report)
        for marker in LOCAL_PATH_MARKERS:
            self.assertNotIn(marker, self.report)

    def test_unknown_source_is_an_error(self):
        bad = dict(self.critique, sources_cited=[*self.critique["sources_cited"], "src-999"])
        with self.assertRaises(pa.AdapterError):
            render_critique_report.render(bad, self.ledger)

    def test_clean_talk_renders_without_findings(self):
        with tempfile.TemporaryDirectory() as tmp:
            deck = Path(tmp) / "clean.md"
            deck.write_text("# Ship the cache\n\nNote: We cut p95 latency in half; here is how and what it costs.\n\n---\n\n"
                            "## The cache halved p95 latency in six weeks\n\nNote: Week six is the inflection point. Before the cache, "
                            "every query hit the ranker, and p95 latency sat above eight hundred milliseconds. After we put a result "
                            "cache in front of the ranker, p95 fell to about four hundred milliseconds within a week, and it stayed "
                            "there through the holiday peak. Write-through invalidation kept results fresh, and the cache hit rate "
                            "settled near seventy percent across all three regions without extra hardware.\n\n---\n\n"
                            "## Approve the rollout to all regions\n\nNote: Decide today and we ship Monday.\n", encoding="utf-8")
            pres = import_deck.build_presentation(str(deck))
        # One minute: the notes cover most of the slot, so notes-only timing is credible.
        critique = score_critique.score(pres, brief(forum="keynote", time_minutes=1, qa_buffer_minutes=0), self.ledger)
        self.assertEqual(critique["findings"], [])
        self.assertEqual(critique["verdict"], "ready-for-judgment-review")
        self.assertIn("## Priority findings (P0-P1)\n\nNone.", render_critique_report.render(critique, self.ledger))


class CoverageTests(unittest.TestCase):
    """Notes-only timing, role tags, format slots, new forums and delivery modes, readiness, and judgment."""

    def setUp(self):
        self.ledger = pa.load_ledger()

    def test_notes_only_timing_is_advisory_and_skips_the_split(self):
        pres = import_deck.build_presentation(str(PPTX))
        critique = score_critique.score(pres, brief(), self.ledger)
        notes = [f for f in critique["findings"] if f["check"] == "time-fit"]
        self.assertEqual([(f["severity"], f["location"]) for f in notes], [("P2", "speaker notes")])
        self.assertNotIn("section-split", {f["check"] for f in critique["findings"]})
        self.assertEqual(critique["time"]["talk_track"]["section_split"]["status"], "not-assessed")
        self.assertEqual(critique["time"]["talk_track"]["basis"], "speaker-notes")

    def test_tags_in_speaker_notes_are_honored(self):
        with tempfile.TemporaryDirectory() as tmp:
            deck = Path(tmp) / "deck.md"
            deck.write_text("# Hook\n\nNote: [intro] Why this matters today.\n\n---\n\n## Detour\n\nNote: [optional] A side story.\n\n"
                            "---\n\n## Point\n\nNote: [core] The main argument.\n\n---\n\n## Ask\n\nNote: [close] Approve it.\n", encoding="utf-8")
            sections = import_deck.build_presentation(str(deck))["talk_track"]["sections"]
        self.assertEqual([s["tag"] for s in sections], ["core", "optional", "core", "core"])
        self.assertEqual([s["tag_source"] for s in sections], ["default", "explicit", "explicit", "default"])
        self.assertEqual([s.get("role") for s in sections], ["intro", None, None, "close"])
        self.assertNotIn("[optional]", sections[1]["text"])

    def test_role_tags_set_the_split(self):
        sections = [{"n": 1, "title": "Cold open", "words": 30, "role": "intro"}, {"n": 2, "title": "Why now", "words": 30, "role": "intro"},
                    {"n": 3, "title": "Body", "words": 300}, {"n": 4, "title": "Ask", "words": 30, "role": "close"}]
        split = plan_time_budget.section_split(sections)
        self.assertAlmostEqual(split["parts"]["intro"]["share"], 60 / 390, places=3)
        self.assertAlmostEqual(split["parts"]["body"]["share"], 300 / 390, places=3)

    def test_oversized_format_slot_is_flagged_not_silently_clamped(self):
        result = plan_time_budget.plan(25, fmt="ted", qa_buffer=5)
        self.assertEqual(result["talk_slot_minutes"], 18.0)
        self.assertTrue(result["format_check"]["slot_notes"])
        critique = score_critique.score(fixture_presentation(), brief(format="ted", time_minutes=25, qa_buffer_minutes=5), self.ledger)
        self.assertIn(("P1", "format"), {(f["severity"], f["check"]) for f in critique["findings"]})

    def test_markdown_tables_and_charts_are_counted(self):
        with tempfile.TemporaryDirectory() as tmp:
            deck = Path(tmp) / "deck.md"
            deck.write_text("# Results\n\n| Region | p95 |\n|---|---|\n| EU | 410 |\n\n![Bar chart of p95 by region](p95.png)\n", encoding="utf-8")
            slide = import_deck.build_presentation(str(deck))["deck"]["slides"][0]
        self.assertEqual((slide["tables"], slide["charts"]), (1, 1))

    def test_new_forums_and_story_dimensions(self):
        for forum in ("sales", "workshop", "panel"):
            critique = score_critique.score(fixture_presentation(), brief(forum=forum), self.ledger)
            self.assertEqual(critique["density"]["forum"], forum)
            self.assertEqual(pa.check_schema(critique, pa.load_schema("critique.schema.json")), [])
        names = [d["name"] for d in score_critique.score(fixture_presentation(), brief(), self.ledger)["story"]["dimensions"]]
        self.assertIn("Attention arc", names)
        self.assertIn("Memorability", names)

    def test_readiness_adapts_to_panel_and_remote(self):
        base = score_critique.score(fixture_presentation(), brief(), self.ledger)
        self.assertEqual([d["name"] for d in base["readiness"]["dimensions"]], ["Delivery plan", "Nerves plan", "Rehearsal", "Q&A readiness"])
        self.assertTrue(all(d["score"] is None for d in base["readiness"]["dimensions"]))
        remote = score_critique.score(fixture_presentation(), brief(forum="panel", delivery_mode="hybrid"), self.ledger)
        names = [d["name"] for d in remote["readiness"]["dimensions"]]
        self.assertIn("Remote setup", names)
        self.assertIn("Panel plan", names)
        self.assertIn("Panel audience", [p["name"] for p in remote["personas"]])
        self.assertTrue(remote["personas"][3]["auto_flags"][0].startswith("delivery mode is hybrid"))
        self.assertIn("setup", [m["location"] for m in remote["manual_checks"]])

    def test_workshop_segment_check(self):
        with tempfile.TemporaryDirectory() as tmp:
            talk = Path(tmp) / "talk.md"
            talk.write_text("# Welcome [core]\n\nHello.\n\n# Lecture [core]\n\n" + "word " * 3000 + "\n\n# Wrap [core]\n\nThanks for working.\n", encoding="utf-8")
            pres = import_deck.build_presentation(str(PPTX), str(talk))
        critique = score_critique.score(pres, brief(forum="workshop", time_minutes=40), self.ledger)
        self.assertIn(("P2", "segment"), {(f["severity"], f["check"]) for f in critique["findings"]})

    def test_judgment_fills_scores_and_strengths(self):
        critique = score_critique.score(fixture_presentation(), brief(), self.ledger)
        judgment = {"story": {"Big idea": {"score": 3, "note": "Clear one-line idea."}, "Memorability": 2},
                    "readiness": {"Rehearsal": 1}, "heuristics": {"1": 4, "7": "n/a"},
                    "strengths": ["Strong customer story.", "Honest data."], "summary": "Fix the overrun first."}
        report = render_critique_report.render(critique, self.ledger, judgment)
        self.assertIn("| Big idea | ", report)
        self.assertIn("3 / 4", report)
        self.assertIn("- Strong customer story.", report)
        self.assertIn("Fix the overrun first.", report)
        self.assertIn("5 / 28 (2 of 7 scored)", report)
        with self.assertRaises(pa.AdapterError):
            render_critique_report.render(critique, self.ledger, {"heuristics": {"3": "n/a"}})
        with self.assertRaises(pa.AdapterError):
            render_critique_report.render(critique, self.ledger, {"story": {"Vibes": 4}})


if __name__ == "__main__":
    unittest.main(verbosity=1)
