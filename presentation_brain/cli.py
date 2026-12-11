from __future__ import annotations

import argparse
import os
import subprocess
import sys
from pathlib import Path


REPO = Path(__file__).resolve().parent.parent
PY = sys.executable


def banner() -> None:
    """Show the welcome banner on an interactive terminal; PRESENTATION_BRAIN_QUIET=1 hides it."""
    path = REPO / "references" / "banner.txt"
    if os.environ.get("PRESENTATION_BRAIN_QUIET") == "1" or not sys.stderr.isatty() or not path.is_file():
        return
    print(path.read_text(encoding="utf-8"), file=sys.stderr)


def run_script(script: str, args: list[str]) -> int:
    return subprocess.call([PY, str(REPO / "scripts" / script), *args], cwd=REPO)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="presentation-brain", description="Operate Presentation Brain.")
    sub = parser.add_subparsers(dest="command", required=True)
    p_new = sub.add_parser("new")
    p_new.add_argument("client")
    p_new.add_argument("--client-name", default="")
    p_new.add_argument("--owner", default="Tiran Dagan")
    p_new.add_argument("--out-dir", default="~/presentation-brain-vaults")
    p_ingest = sub.add_parser("ingest")
    p_ingest.add_argument("--vault", required=True)
    p_ingest.add_argument("--file", required=True)
    p_synth = sub.add_parser("synthesize")
    p_synth.add_argument("--vault", required=True)
    p_report = sub.add_parser("report")
    p_report.add_argument("--vault", required=True)
    p_report.add_argument("--out", default="")
    p_report.add_argument("--html-only", action="store_true")
    p_visuals = sub.add_parser("visuals")
    p_visuals.add_argument("--vault", required=True)
    p_lint = sub.add_parser("lint")
    p_lint.add_argument("--vault", required=True)
    p_lint.add_argument("--template", action="store_true")
    p_next = sub.add_parser("next")
    p_next.add_argument("--vault", required=True)
    p_eval = sub.add_parser("eval")
    p_eval.add_argument("--json", action="store_true")
    sub.add_parser("demo")
    p_critique = sub.add_parser("critique", help="import a deck, score it, and render the critique report")
    p_critique.add_argument("--deck", required=True)
    p_critique.add_argument("--brief", required=True)
    p_critique.add_argument("--talk-track", default="")
    p_critique.add_argument("--judgment", default="")
    p_critique.add_argument("--out-dir", default=".", help="where presentation.json, critique.json, and critique.md go")
    p_time = sub.add_parser("time", help="time budget and cut plan")
    p_time.add_argument("--minutes", required=True)
    p_time.add_argument("--presentation", default="")
    p_time.add_argument("--qa-buffer", default="")
    p_time.add_argument("--format", default="")
    p_myths = sub.add_parser("myths", help="scan a presentation or talk track for presentation myths")
    group = p_myths.add_mutually_exclusive_group(required=True)
    group.add_argument("--presentation")
    group.add_argument("--text-file")
    args = parser.parse_args(argv)
    banner()
    if args.command == "new":
        call = ["--client", args.client, "--client-name", args.client_name or args.client, "--owner", args.owner, "--out-dir", args.out_dir]
        return run_script("scaffold_vault.py", call)
    if args.command == "ingest":
        return run_script("ingest_source.py", ["--vault", args.vault, "--file", args.file])
    if args.command == "synthesize":
        return run_script("synthesize_brain.py", ["--vault", args.vault])
    if args.command == "report":
        call = ["--vault", args.vault]
        if args.out:
            call += ["--out", args.out]
        if args.html_only:
            call.append("--html-only")
        return run_script("render_brain_report.py", call)
    if args.command == "visuals":
        return run_script("generate_vault_visuals.py", ["--vault", args.vault])
    if args.command == "lint":
        call = ["--vault", args.vault]
        if args.template:
            call.append("--template")
        return run_script("lint_vault.py", call)
    if args.command == "next":
        return run_script("guide_next_action.py", ["--vault", args.vault])
    if args.command == "eval":
        call = ["--json"] if args.json else []
        return run_script("eval_brain.py", call)
    if args.command == "demo":
        return run_script("build_demo_vault.py", [])
    if args.command == "critique":
        out_dir = Path(args.out_dir).expanduser().resolve()
        out_dir.mkdir(parents=True, exist_ok=True)
        pres, crit, report = (str(out_dir / name) for name in ("presentation.json", "critique.json", "critique.md"))
        deck, brief = (str(Path(v).expanduser().resolve()) for v in (args.deck, args.brief))
        call = ["--deck", deck, "--out", pres]
        if args.talk_track:
            call += ["--talk-track", str(Path(args.talk_track).expanduser().resolve())]
        code = run_script("import_deck.py", call) or run_script(
            "score_critique.py", ["--presentation", pres, "--brief", brief, "--out", crit])
        if code:
            return code
        render = ["--critique", crit, "--out", report]
        if args.judgment:
            render += ["--judgment", str(Path(args.judgment).expanduser().resolve())]
        return run_script("render_critique_report.py", render)
    if args.command == "time":
        call = ["--minutes", args.minutes]
        if args.presentation:
            call += ["--presentation", str(Path(args.presentation).expanduser().resolve())]
        if args.qa_buffer:
            call += ["--qa-buffer", args.qa_buffer]
        if args.format:
            call += ["--format", args.format]
        return run_script("plan_time_budget.py", call)
    if args.command == "myths":
        if args.presentation:
            return run_script("scan_myths.py", ["--presentation", str(Path(args.presentation).expanduser().resolve())])
        return run_script("scan_myths.py", ["--text-file", str(Path(args.text_file).expanduser().resolve())])
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
