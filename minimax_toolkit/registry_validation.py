"""Validate the minimax rate registry YAML file.

Default mode checks the fields required for v0.2.0 and later. Strict mode also
requires recommended metadata fields used for mature registry entries.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

import yaml


REQUIRED_FIELDS = {
    "model",
    "parameter_class",
    "target",
    "loss",
    "upper_bound",
    "lower_bound",
    "exactness",
    "warnings",
}

RATE_FIELDS = {"risk_rate", "error_rate", "separation_rate", "regret_rate"}

STRICT_FIELDS = {
    "tags",
    "risk_scale",
    "source_status",
    "theorem_anchor",
    "applicability_checks",
    "references",
    "upper_blueprint",
    "lower_blueprint",
}

LIST_FIELDS = {
    "warnings",
    "references",
    "tags",
    "applicability_checks",
    "upper_blueprint",
    "lower_blueprint",
}

VALID_RISK_SCALES = {"risk", "error", "separation", "regret", "mixed"}
VALID_SOURCE_STATUS = {
    "standard",
    "textbook",
    "paper",
    "survey",
    "heuristic",
    "partial",
}

KEY_RE = re.compile(r"^[a-z][a-z0-9_]*$")


def is_nonempty_string(value: object) -> bool:
    return isinstance(value, str) and bool(value.strip())


def validate_entry(key: str, entry: object, *, strict: bool) -> list[str]:
    errors: list[str] = []

    if not KEY_RE.match(key):
        errors.append(f"{key}: key must be snake_case")

    if not isinstance(entry, dict):
        return [f"{key}: entry must be a mapping"]

    missing = sorted(REQUIRED_FIELDS - entry.keys())
    for field in missing:
        errors.append(f"{key}: missing required field `{field}`")

    if not any(field in entry for field in RATE_FIELDS):
        errors.append(
            f"{key}: must include at least one of "
            + ", ".join(f"`{field}`" for field in sorted(RATE_FIELDS))
        )

    for field, value in entry.items():
        if field in LIST_FIELDS:
            if not isinstance(value, list) or not value:
                errors.append(f"{key}: `{field}` must be a nonempty list")
            elif not all(is_nonempty_string(item) for item in value):
                errors.append(f"{key}: `{field}` must contain nonempty strings")
        elif field in RATE_FIELDS or field in REQUIRED_FIELDS or field in STRICT_FIELDS:
            if field not in LIST_FIELDS and not is_nonempty_string(value):
                errors.append(f"{key}: `{field}` must be a nonempty string")

    if strict:
        for field in sorted(STRICT_FIELDS - entry.keys()):
            errors.append(f"{key}: strict mode missing `{field}`")

        risk_scale = entry.get("risk_scale")
        if risk_scale is not None and risk_scale not in VALID_RISK_SCALES:
            errors.append(
                f"{key}: `risk_scale` must be one of "
                + ", ".join(sorted(VALID_RISK_SCALES))
            )

        source_status = entry.get("source_status")
        if source_status is not None and source_status not in VALID_SOURCE_STATUS:
            errors.append(
                f"{key}: `source_status` must be one of "
                + ", ".join(sorted(VALID_SOURCE_STATUS))
            )

    return errors


def load_registry(path: Path) -> dict[str, object]:
    data = yaml.safe_load(path.read_text())
    if not isinstance(data, dict):
        raise ValueError(f"{path}: registry must be a mapping")
    return data


def validate_registry(path: Path, *, strict: bool) -> list[str]:
    try:
        data = load_registry(path)
    except Exception as exc:  # pragma: no cover - CLI error path
        return [f"{path}: failed to parse YAML: {exc}"]

    errors: list[str] = []
    for key, entry in data.items():
        if str(key).startswith("_"):
            continue
        errors.extend(validate_entry(str(key), entry, strict=strict))
    return errors


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "path",
        nargs="?",
        default="examples/minimax_rate_registry.yaml",
        help="Path to the registry YAML file.",
    )
    parser.add_argument(
        "--strict",
        action="store_true",
        help="Require recommended metadata fields as well as required fields.",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    path = Path(args.path)
    errors = validate_registry(path, strict=args.strict)
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1

    mode = "strict" if args.strict else "default"
    print(f"OK: {path} passed {mode} validation")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
