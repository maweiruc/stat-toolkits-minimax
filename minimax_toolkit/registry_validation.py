"""Structural checks only. Mathematical regression and proof review are separate."""

from __future__ import annotations

import argparse
from pathlib import Path
import re
import sys

import yaml


DEFAULT_REGISTRY = Path("knowledge/registry.yaml")
REQUIRED = {"model", "parameter_class", "target", "loss", "regime", "status"}
RATE_FOR = {"estimation": "risk_rate", "testing": "separation_rate"}
RATE_FIELDS = set(RATE_FOR.values())
COMPLETE = {"exact", "order"}
PARTIAL = {"gap", "reported", "upper_only", "lower_only"}
STATUSES = COMPLETE | PARTIAL | {"infinite"}
SIDES = {"upper", "lower"}


class RegistryLoader(yaml.SafeLoader):
    """Prevent a later record or nested key from silently replacing evidence."""

    def construct_mapping(self, node, deep=False):
        keys = set()
        for key_node, _ in node.value:
            key = self.construct_object(key_node)
            if not isinstance(key, str) or key in keys:
                raise ValueError(f"invalid or duplicate key {key!r} at line {key_node.start_mark.line + 1}")
            keys.add(key)
        return super().construct_mapping(node, deep=deep)


def load_registry(path: Path) -> dict:
    data = yaml.load(path.read_text(encoding="utf-8"), Loader=RegistryLoader)
    if not isinstance(data, dict) or not data:
        raise ValueError("expected a nonempty mapping of records")
    return data


def _text(value: object) -> bool:
    return isinstance(value, str) and bool(value.strip())


def proof_exists(directory: Path, link: str) -> bool:
    name, marker, anchor = link.partition("#")
    base = directory.resolve()
    if re.fullmatch(r"topics/[a-z0-9_-]+\.md", name) and marker:
        path = base / name
    elif re.fullmatch(r"\.\./examples/problem_[0-9]{3}/solution\.md", name):
        path = base.parent / name[3:]
    else:
        return False
    # A symlink in any component would change the public proof location.
    if path.resolve() != path or not path.is_file():
        return False
    if not marker:
        return True
    headings = re.findall(r"^#+ +(.+)$", path.read_text(encoding="utf-8"), re.M)
    return bool(anchor) and any(
        re.sub(r"[^\w -]", "", title.lower()).replace(" ", "-") == anchor
        for title in headings
    )


def validate_entry(key: str, entry: object, *, strict: bool,
                   directory: Path = DEFAULT_REGISTRY.parent) -> list[str]:
    if not isinstance(key, str) or not re.fullmatch(r"[a-z][a-z0-9_]*", key):
        return [f"{key}: invalid ID"]
    if not isinstance(entry, dict):
        return [f"{key}: expected a mapping"]
    errors = []
    for field in sorted(REQUIRED):
        if not _text(entry.get(field)):
            errors.append(f"missing or blank {field}")
    status = entry.get("status")
    if not isinstance(status, str) or status not in STATUSES:
        return [f"{key}: invalid status"]
    known = entry.get("known")
    if not isinstance(known, list) or not all(map(_text, known)):
        errors.append("known must list available information (possibly empty)")
    kind = entry.get("kind")
    if not isinstance(kind, str) or kind not in RATE_FOR:
        return [f"{key}: invalid kind"]
    field = RATE_FOR[kind]
    rates = RATE_FIELDS.intersection(entry)
    if status == "exact":
        if not _text(entry.get("exactness")):
            errors.append("exact status needs a constant-matching justification")
    elif "exactness" in entry:
        errors.append("exactness belongs only to exact results")
    if status in COMPLETE:
        if rates != {field} or not _text(entry.get(field)):
            errors.append(f"{kind} requires only {field} as a nonempty rate")
        elif entry[field].strip().lower() == "infinite":
            errors.append("infinite risk requires infinite status")
    elif status == "infinite":
        if kind != "estimation" or rates != {"risk_rate"} or entry["risk_rate"] != "infinite":
            errors.append("infinite status requires infinite risk")
    elif rates or not _text(entry.get("gap")):
        errors.append("unresolved records need a gap and no final rate")
    if status not in PARTIAL and "gap" in entry:
        errors.append("resolved status conflicts with gap")

    required = {"upper_only": {"upper"}, "lower_only": {"lower"},
                "infinite": {"lower"}}.get(status, SIDES)
    if SIDES.intersection(entry) != required:
        errors.append(f"expected evidence for {sorted(required)}")
    reported = False
    for side in sorted(required):
        item = entry.get(side)
        if not isinstance(item, dict) or not _text(item.get("method")):
            errors.append(f"missing {side} method")
            continue
        evidence = item.get("evidence")
        if evidence not in ("derived", "cited", "reported"):
            errors.append(f"invalid {side} evidence")
        if evidence == "reported":
            reported = True
        if evidence in ("cited", "reported") or "source" in item:
            source = item.get("source")
            if not _text(source) or re.search(r"\b(todo|tbd|unknown)\b", source, re.I):
                errors.append(f"missing {side} source")
            elif strict and not re.search(r"\b(?:theorem|proposition|lemma|corollary|page|p\.)\s*\d", source, re.I):
                errors.append(f"missing {side} theorem or page locator")
        if status in PARTIAL and not _text(item.get("bound")):
            errors.append(f"missing {side} bound")
        if status not in PARTIAL and "bound" in item:
            errors.append(f"avoid duplicating the final rate under {side}")
        proof = item.get("proof")
        if not _text(proof) or (strict and not proof_exists(directory, proof)):
            errors.append(f"missing or invalid {side} proof")
        if strict and item.keys() - {"method", "proof", "evidence", "source", "bound"}:
            errors.append(f"unexpected {side} fields")
    if reported != (status == "reported"):
        errors.append("reported evidence requires reported status and vice versa")
    if strict and entry.keys() - REQUIRED - RATE_FIELDS - SIDES - {"kind", "known", "gap", "exactness"}:
        errors.append("unexpected record fields")
    return [f"{key}: {error}" for error in errors]


def validate_registry(path: Path, *, strict: bool) -> list[str]:
    try:
        data = load_registry(path)
        return [
            message for key, entry in data.items()
            for message in validate_entry(key, entry, strict=strict, directory=path.parent)
        ]
    except (OSError, ValueError, RuntimeError, yaml.YAMLError) as exc:
        return [f"{path}: {exc}"]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", nargs="?", type=Path, default=DEFAULT_REGISTRY)
    parser.add_argument("--strict", action="store_true", help="check fields and proof paths")
    args = parser.parse_args(argv)
    errors = validate_registry(args.path, strict=args.strict)
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1
    print(f"OK: {args.path} passed structural validation")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
