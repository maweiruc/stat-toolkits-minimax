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
    "agent/minimax_problem_artifacts.md",
    "agent/minimax_rate_triage.md",
    "agent/minimax_maximal_proof_protocol.md",
    "agent/minimax_final_report_template.md",
    "agent/minimax_research_problem_protocol.md",
    "examples/minimax_rate_registry.yaml",
    "examples/research_discovery_worked_example.md",
    "theory/robins_semiparametric_minimax_cards.md",
    "problems/latex_inbox/_templates/notes.md",
    "problems/latex_inbox/_templates/solution.md",
    "problems/latex_inbox/problem_003/solution.tex",
    "problems/latex_inbox/problem_003/solution.pdf",
    "references/README.md",
]

WORKED_PROBLEMS = {
    "problems/latex_inbox/problem_001": "Known",
    "problems/latex_inbox/problem_002": "Hard",
    "problems/latex_inbox/problem_003": "Research-Discovery",
}

PROBLEM_TEMPLATE_TRACKED_FILES = ["problems/latex_inbox/problem_004/problem.tex"]

ALLOWED_SOLUTION_PDFS = {
    "problems/latex_inbox/problem_003/solution.pdf",
}

NOTES_REQUIRED_STRINGS = [
    "Solution file:",
    "solution.md",
    "Optional TeX file:",
    "Optional PDF file:",
    "Candidate/final rate",
    "Upper-bound route",
    "Lower-bound route",
    "Danger zones",
    "Final statement snapshot",
]

SOLUTION_REQUIRED_STRINGS = [
    "Problem solution",
    "Normalized problem",
    "Minimax risk",
    "Upper-bound",
    "Lower-bound",
    "Theorem",
    "Final statement",
    "Optional exports",
]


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

    tracked_solution_pdfs = [
        path
        for path in git_ls_files("problems/latex_inbox")
        if path.endswith("/solution.pdf")
    ]
    unexpected_pdfs = [
        path for path in tracked_solution_pdfs if path not in ALLOWED_SOLUTION_PDFS
    ]
    if unexpected_pdfs:
        errors.append(
            "solution.pdf files should not be tracked by default: "
            f"{unexpected_pdfs}"
        )
    for relpath in ALLOWED_SOLUTION_PDFS:
        path = ROOT / relpath
        if not path.exists():
            errors.append(f"missing allowed solution PDF: {relpath}")
        elif path.stat().st_size == 0:
            errors.append(f"{relpath}: solution.pdf is empty")

    existing_solution_tex = sorted(
        ROOT.glob("problems/latex_inbox/problem_*/solution.tex")
    )
    for path in existing_solution_tex:
        relpath = path.relative_to(ROOT).as_posix()
        text = path.read_text(errors="replace")
        if not text.strip():
            errors.append(f"{relpath}: solution.tex is empty")
        if "\\begin{document}" not in text:
            errors.append(f"{relpath}: solution.tex should be standalone")

    tracked_solution_tex = [
        path
        for path in git_ls_files("problems/latex_inbox")
        if path.endswith("/solution.tex")
    ]
    for relpath in tracked_solution_tex:
        text = (ROOT / relpath).read_text(errors="replace")
        if not text.strip():
            errors.append(f"{relpath}: tracked solution.tex is empty")
        if "\\begin{document}" not in text:
            errors.append(f"{relpath}: tracked solution.tex should be standalone")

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

    tracked_problem_004 = git_ls_files("problems/latex_inbox/problem_004")
    if tracked_problem_004 != PROBLEM_TEMPLATE_TRACKED_FILES:
        errors.append(
            "problem_004 tracking mismatch: expected only "
            f"{PROBLEM_TEMPLATE_TRACKED_FILES}, got {tracked_problem_004}"
        )

    for problem_dir, mode in WORKED_PROBLEMS.items():
        notes_path = ROOT / problem_dir / "notes.md"
        solution_path = ROOT / problem_dir / "solution.md"
        if not notes_path.exists():
            errors.append(f"missing worked problem notes: {notes_path.relative_to(ROOT)}")
            continue
        if not solution_path.exists():
            errors.append(
                f"missing worked problem solution: {solution_path.relative_to(ROOT)}"
            )
            continue

        text = notes_path.read_text(errors="replace")
        if f"```text\n{mode}\n```" not in text:
            errors.append(
                f"{notes_path.relative_to(ROOT)}: expected mode block `{mode}`"
            )
        if "Maximal Proof Principle" not in text:
            errors.append(
                f"{notes_path.relative_to(ROOT)}: missing Maximal Proof Principle"
            )
        for needle in NOTES_REQUIRED_STRINGS:
            if needle not in text:
                errors.append(f"{notes_path.relative_to(ROOT)}: missing `{needle}`")

        solution_text = solution_path.read_text(errors="replace")
        for needle in SOLUTION_REQUIRED_STRINGS:
            if needle not in solution_text:
                errors.append(
                    f"{solution_path.relative_to(ROOT)}: missing `{needle}`"
                )

    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1

    print("OK: project hygiene checks passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
