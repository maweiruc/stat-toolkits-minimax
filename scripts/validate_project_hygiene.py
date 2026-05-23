#!/usr/bin/env python3
"""Validate public-repository hygiene for the minimax toolkit."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]

PUBLIC_DIRS = [
    "agent",
    "examples",
    "theory",
    "problems",
    "minimax_toolkit",
    "scripts",
    "tests",
    ".github",
]

PUBLIC_FILES = [
    ".gitignore",
    "AGENTS.md",
    "CHANGELOG.md",
    "CONTRIBUTING.md",
    "LICENSE",
    "MANUAL.md",
    "README.md",
    "TRIAL_GUIDE.md",
    "VERSION.md",
    "pyproject.toml",
    "references/README.md",
]

BANNED_PUBLIC_STRINGS = [
    "references/robins_paper",
    "references/wasserman_lecture",
    "references/ryantibs_lecture",
    "references/tsybakov_book",
    "references/eif_toolkit_reference",
    "Download.pdf",
    "PyMuPDF",
    "MinerU",
    "OCR",
    "/Users/wma",
]

OLD_MODE_STRINGS = [
    "Fast mode",
    "Comparison mode",
    "Research mode",
    "Maximal proof mode",
    "fast known-result",
    "hard/research mode",
    "comparison/hard mode",
    "research mode",
    "maximal proof mode",
]

REQUIRED_FILES = [
    "agent/minimax_rate_triage.md",
    "agent/minimax_maximal_proof_protocol.md",
    "agent/minimax_final_report_template.md",
    "agent/minimax_research_problem_protocol.md",
    "examples/minimax_rate_registry.yaml",
    "examples/research_discovery_worked_example.md",
    "theory/robins_semiparametric_minimax_cards.md",
    "references/README.md",
]

EXPECTED_PROBLEM_MODES = {
    "problems/latex_inbox/problem_001/notes.md": "Known",
    "problems/latex_inbox/problem_002/notes.md": "Hard",
    "problems/latex_inbox/problem_003/notes.md": "Hard",
}


def public_text_files() -> list[Path]:
    files: list[Path] = []
    for name in PUBLIC_FILES:
        path = ROOT / name
        if path.exists():
            files.append(path)
    for dirname in PUBLIC_DIRS:
        base = ROOT / dirname
        if not base.exists():
            continue
        for path in base.rglob("*"):
            if path.is_file() and path.suffix in {".md", ".py", ".yaml", ".yml", ".tex", ".toml"}:
                files.append(path)
    return sorted(set(files))


def git_ls_files(*args: str) -> list[str]:
    result = subprocess.run(
        ["git", "ls-files", *args],
        cwd=ROOT,
        check=True,
        text=True,
        stdout=subprocess.PIPE,
    )
    return [line for line in result.stdout.splitlines() if line]


def main() -> int:
    errors: list[str] = []

    for relpath in REQUIRED_FILES:
        if not (ROOT / relpath).is_file():
            errors.append(f"missing required public file: {relpath}")

    tracked_references = git_ls_files("references")
    if tracked_references != ["references/README.md"]:
        errors.append(
            "references tracking mismatch: expected only references/README.md, "
            f"got {tracked_references}"
        )

    for path in public_text_files():
        rel = path.relative_to(ROOT).as_posix()
        if rel == "scripts/validate_project_hygiene.py":
            continue
        text = path.read_text(errors="replace")
        for needle in BANNED_PUBLIC_STRINGS:
            if needle in text:
                errors.append(f"{rel}: banned private/tool string `{needle}`")
        for needle in OLD_MODE_STRINGS:
            if needle in text:
                errors.append(f"{rel}: old mode wording `{needle}`")

    for relpath, mode in EXPECTED_PROBLEM_MODES.items():
        path = ROOT / relpath
        if not path.exists():
            errors.append(f"missing worked problem notes: {relpath}")
            continue
        text = path.read_text(errors="replace")
        if f"```text\n{mode}\n```" not in text:
            errors.append(f"{relpath}: expected mode block `{mode}`")
        if "Maximal Proof Principle" not in text:
            errors.append(f"{relpath}: missing Maximal Proof Principle")

    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1

    print("OK: project hygiene checks passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
