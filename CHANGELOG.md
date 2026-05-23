# Changelog

All notable changes to the minimax rate toolkit are recorded here.

## Unreleased

Added:

- Quadratic functional Holder-regression registry entry.
- Project hygiene validator for public-doc privacy, mode terminology, and
  worked-example consistency.
- Research-Discovery worked example for first-principles proof generation.
- `agent/minimax_problem_artifacts.md` defining `problem.tex`, `notes.md`, and
  `solution.md` roles.
- Inbox templates for proof-state notes and detailed solutions.
- Optional `solution.tex` exports and PDF export policy for inbox problems,
  including a tracked Research-Discovery PDF example.

Changed:

- Registry validation now checks risk-scale semantics and lower-bound blueprint
  proof ingredients.
- CI now runs project hygiene validation in addition to registry and unit tests.
- Worked inbox examples now keep compact `notes.md` checkpoints and detailed
  `solution.md` proofs.
- Project hygiene validation now prevents tracked `solution.pdf` build
- artifacts except explicit allowlisted examples, and checks optional tracked
  `solution.tex` files.
- `problem_003` is now a Research-Discovery weighted quadratic functional
  example with `solution.md`, `solution.tex`, and `solution.pdf`.

## v0.3.0 - Engineering and evaluation pass

Added:

- `pyproject.toml` and a lightweight `minimax_toolkit` Python package.
- Console-script entry point `minimax-validate`.
- `tests/test_registry.py` for strict registry validation and registry-specific
  invariants.
- `agent/minimax_maximal_proof_protocol.md` for default full proof attempts.
- `agent/minimax_lower_bound_playbook.md` for lower-bound method selection.
- GitHub Actions CI for registry and test validation.
- `CONTRIBUTING.md` for public contribution workflow.
- `theory/minimax_references.md` with citation anchors by topic.
- A level-based benchmark suite in `examples/minimax_benchmark_tasks.md`.
- Example LaTeX inbox tasks under `problems/latex_inbox/problem_001` through
  `problem_003`.
- Modular workflow files:
  - `agent/minimax_literature_search_protocol.md`
  - `agent/minimax_rate_extraction_rules.md`
  - `agent/minimax_final_report_template.md`

Changed:

- `scripts/validate_rate_registry.py` is now a wrapper around the importable
  package module.
- Registry entries now include upper and lower proof blueprints.
- LaTeX inbox notes now use proof ledgers rather than only route sketches.
- Source-specific full-check files live under `examples/audits/`.

## v0.2.0 - Maturity pass

Added:

- `agent/minimax_danger_zone.md` with common minimax-rate failure modes.
- `theory/minimax_worked_derivations.md` with worked upper/lower-bound examples.
- `examples/minimax_rate_registry_schema.md` documenting registry fields and
  validation rules.
- `scripts/validate_rate_registry.py` for checking the YAML registry.

Changed:

- Updated `README.md`, `AGENTS.md`, and `MANUAL.md` to include the new maturity
  files.
- Clarified that the registry is a theorem-matching aid, not a source of truth.

## v0.1.1 - Directory cleanup

Changed:

- Moved early guides into topic folders under `examples/` and `theory/`.
- Updated internal links and reading paths.

## v0.1.0 - Initial standalone toolkit

Added:

- Documentation-first minimax toolkit structure.
- Agent protocols for task specification, triage, known-result lookup, hard
  problems, research problems, LaTeX intake, validation, and answer review.
- Machine-readable rate registry with standard minimax examples.
- Standard and hard benchmark task files.
- Tsybakov lower-bound and Pinsker theorem cards.
- Git repository initialization.
