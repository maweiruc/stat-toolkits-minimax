#!/usr/bin/env python3
"""Check the prospective public tree without reading ignored personal files."""

from os.path import abspath
from pathlib import Path
from urllib.parse import unquote
import re
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[1]
INBOX = "problems/latex_inbox/"
PUBLIC_INPUTS = {
    "references/README.md",
    INBOX + "README.md",
    *(INBOX + "_templates/" + name for name in ("problem.tex", "notes.md", "solution.md")),
}
EXPORT = "examples/problem_003/solution.pdf"
REQUIRED = PUBLIC_INPUTS | {
    "README.md", "AGENTS.md", "CONTRIBUTING.md", "knowledge/registry.yaml",
    "knowledge/schema.md", "knowledge/sources.md", "benchmarks/tasks.md",
    EXPORT, "examples/problem_003/solution.tex",
    *(f"examples/problem_{i:03d}/{name}" for i in range(1, 4)
      for name in ("problem.tex", "notes.md", "solution.md")),
}
PRIVATE = re.compile(
    r"(?:/(?:Users|home)/[^/\s]+/|[A-Za-z]:\\Users\\[^\\\s]+\\|"
    r"references/(?!README\.md\b)[a-zA-Z0-9_.-]+|"
    r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----|"
    r"\b(?:gh[pousr]_|sk-)[A-Za-z0-9_-]{20,})"
)
LINK = re.compile(r"\]\(([^)\n]+)\)")


def git_files(*args: str) -> set[str]:
    result = subprocess.run(["git", *args], cwd=ROOT, check=True, capture_output=True)
    return set(result.stdout.decode().rstrip("\0").split("\0")) - {""}


def allowed(name: str) -> bool:
    if name.startswith(("references/", "problems/")):
        return name in PUBLIC_INPUTS
    return not name.lower().endswith(".pdf") or name == EXPORT


def valid_link(path: Path, link: str, tracked: set[str]) -> bool:
    if link.startswith(("https://", "http://", "mailto:")):
        return True
    name, marker, anchor = unquote(link).partition("#")
    # Normalize '..' without following an untracked symlink to a public file.
    target = Path(abspath(path.parent / name)) if name else path
    if Path(name).is_absolute() or not target.is_relative_to(ROOT):
        return False
    relative = target.relative_to(ROOT).as_posix()
    if relative not in tracked or not allowed(relative):
        return False
    if target.resolve() != target or not target.is_file():
        return False
    if not marker:
        return True
    if target.suffix != ".md":
        return False
    headings = re.findall(r"^#+ +(.+)$", target.read_text(encoding="utf-8"), re.M)
    return bool(anchor) and any(
        re.sub(r"[^\w -]", "", title.lower()).replace(" ", "-") == anchor
        for title in headings
    )


def main() -> int:
    errors = []
    tracked = git_files("ls-files", "-z", "--cached") - git_files("ls-files", "-z", "--deleted")
    files = tracked | git_files("ls-files", "-z", "--others", "--exclude-standard")
    for name in sorted(REQUIRED - tracked):
        errors.append(f"missing or untracked public file: {name}")
    for name in sorted(files):
        path = ROOT / name
        if not allowed(name) or path.is_symlink():
            errors.append("unexpected personal workspace file, PDF or symlink in public tree")
            continue
        if name == EXPORT:
            data = path.read_bytes()
            if not data.startswith(b"%PDF-") or b"%%EOF" not in data[-1024:]:
                errors.append(f"{name}: invalid PDF export")
            continue
        if path.suffix not in {".md", ".py", ".yaml", ".yml", ".tex", ".toml"} and path.name != ".gitignore":
            continue
        text = path.read_text(encoding="utf-8")
        if PRIVATE.search(text):
            errors.append(f"{name}: possible private path or credential")
        if path.suffix == ".md":
            for link in LINK.findall(text):
                if not valid_link(path, link, tracked):
                    errors.append(f"{name}: broken, untracked or private document link")
        if name.endswith("/solution.tex"):
            for token in (r"\documentclass", r"\begin{document}", r"\end{document}"):
                if token not in text:
                    errors.append(f"{name}: expected standalone LaTeX")
                    break
        if name.startswith("examples/") and name.endswith("/solution.md"):
            for keyword in ("upper bound", "lower bound", "sources"):
                if keyword not in text.lower():
                    errors.append(f"{name}: missing {keyword}")
        if name.startswith("examples/") and name.endswith("/notes.md") and "(solution.md)" not in text:
            errors.append(f"{name}: missing solution link")

    probes = {str(Path("references") / "local" / "sample.pdf"), INBOX + "problem_004/problem.tex",
              INBOX + "problem_099/solution.md", INBOX + "problem_099/notes.md"}
    result = subprocess.run(["git", "check-ignore", "--no-index", "-z", "--stdin"],
                            cwd=ROOT, input="\0".join(sorted(probes)) + "\0",
                            text=True, capture_output=True)
    if result.returncode or set(result.stdout.rstrip("\0").split("\0")) != probes:
        errors.append("personal problem or reference paths not ignored")
    for error in errors:
        print(f"ERROR: {error}", file=sys.stderr)
    if errors:
        return 1
    print("OK: public files, local links, example exports and ignore rules")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
