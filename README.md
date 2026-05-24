# stat-toolkits-minimax

Current version: **v0.3.0**. See `VERSION.md` and `CHANGELOG.md`.

A documentation-first toolkit for finding, checking, and deriving minimax rates
in statistical theory.

This repository is part of the `stat-toolkits-*` series: documentation-first
toolkits for statistical research workflows.

The toolkit is designed for auditable mathematical work, not black-box formula
lookup. By default it uses the Maximal Proof Principle: every rate should be
supported by an upper-bound ledger, a lower-bound ledger, applicability checks,
and an exactness label.

Core workflow:

```text
normalize problem -> triage -> candidate rate ->
upper/lower proof ledgers -> theorem comparison ->
final rate, exactness, caveats
```

## Quick Start

For an inbox problem:

```text
Please read problems/latex_inbox/problem_001/problem.tex and use the minimax
toolkit to find the minimax rate. If notes.md is missing, create it first.
Write the detailed proof to solution.md.
```

For a problem written in chat:

```text
Please use the minimax toolkit in this folder.

Observation model:
...
Parameter space:
...
Target:
...
Loss:
...
Asymptotic regime:
...

Find the minimax rate. Use the Maximal Proof Principle: give upper-bound and
lower-bound ledgers, theorem comparison, exactness, and caveats.
```

## Main Files

Human entry points:

- `MANUAL.md`: usage manual.
- `TRIAL_GUIDE.md`: first tests and expected behavior.
- `theory/minimax_rate_intro.md`: conceptual introduction.

Agent entry points:

- `AGENTS.md`: operating instructions and reading order.
- `agent/minimax_problem_artifacts.md`: `problem.tex`, `notes.md`, and
  `solution.md` artifact contract.
- `agent/minimax_maximal_proof_protocol.md`: default full-proof workflow.
- `agent/minimax_lower_bound_playbook.md`: lower-bound method decision tree.
- `agent/minimax_answer_rubric.md`: acceptance rubric and proof score.

Knowledge and examples:

- `examples/minimax_rate_registry.yaml`: standard rates with upper/lower proof
  blueprints.
- `examples/minimax_benchmark_tasks.md`: graded benchmark tasks.
- `examples/minimax_examples.md`: broad rate examples.
- `examples/research_discovery_worked_example.md`: first-principles proof
  worksheet for nonstandard problems.
- `theory/minimax_rate_heuristics.md`: candidate-rate heuristics.
- `theory/minimax_rate_proof_guide.md`: proof guide.
- `theory/minimax_worked_derivations.md`: compact worked derivations.
- `theory/minimax_references.md`: citation anchors.

Source-specific public artifacts:

- `theory/wasserman_minimax_cards.md`
- `theory/random_vs_fixed_design_cards.md`
- `theory/tsybakov_lower_bound_cards.md`
- `theory/robins_semiparametric_minimax_cards.md`
- `examples/wasserman_lecture_index.md`
- `examples/wasserman_lecture_case_studies.md`
- `examples/ryantibs_lecture_index.md`
- `examples/robins_paper_index.md`
- `examples/robins_paper_case_studies.md`
- `examples/audits/`: optional full reproduction audits.

## Problem Inbox

Use `problems/latex_inbox/` for LaTeX or free-form minimax problems.

- `problem_001` through `problem_003` are worked examples with compact
  `notes.md` proof checkpoints and detailed `solution.md` files.
- `problem_003` is the Research-Discovery worked example and includes tracked
  `solution.tex` and `solution.pdf` exports.
- `problem_004` is a blank template folder for a new user problem.

Generated artifacts should follow `agent/minimax_problem_artifacts.md` and
`agent/minimax_latex_problem_protocol.md`: keep `notes.md` as a compact proof
state and put the detailed final proof in `solution.md`.

Optional exports:

- `solution.tex`: generated only on request for LaTeX/paper-style output.
- `solution.pdf`: generated only on request and ignored by default as a
  compiled artifact, except explicitly tracked worked-example exports.

## Engineering Checks

A small Python validator is included for checking the rate registry. Run:

```bash
python3 scripts/validate_rate_registry.py --strict
python3 -m minimax_toolkit.registry_validation --strict
python3 scripts/validate_project_hygiene.py
python3 -m unittest discover -s tests
```

If installed as a package:

```bash
minimax-validate --strict
```

The Python distribution is `stat-toolkits-minimax`, and the import package is
`minimax_toolkit`. This Python layer is only for validation utilities; it is
not a minimax-rate computation API, theorem prover, or replacement for the
proof workflow.

GitHub Actions runs the same checks on pushes and pull requests.

## Contributing

See `CONTRIBUTING.md`.

When adding registry entries, include:

- exact model, class, target, loss, and regime;
- upper and lower proof blueprints;
- applicability checks and warnings;
- references or theorem anchors;
- an exactness status.

## Private References

`references/` is a private local workspace. Only `references/README.md` should
be tracked. Local PDFs, notes, converted files, and historical projects stay
ignored by git.

Public files should cite sources bibliographically and should not depend on
private paths, generated parsing outputs, or local processing tools.

## License

MIT License. See `LICENSE`.
