# Contributing

Thanks for improving the minimax rate toolkit. The project is
documentation-first: the main contribution is a clearer, more auditable path
from a statistical problem to an upper bound, a lower bound, and an exactness
label.

## Contribution Types

Useful contributions include:

- new or corrected registry entries in `examples/minimax_rate_registry.yaml`;
- proof blueprints for existing registry entries;
- benchmark tasks in `examples/`;
- theorem or method cards in `theory/`;
- agent protocols, rubrics, or danger-zone checks in `agent/`;
- worked inbox examples under `problems/latex_inbox/`.

## Registry Entries

When adding or editing a registry entry:

1. Match the model, parameter class, target, loss, and regime exactly.
2. Include at least one rate field: `risk_rate`, `error_rate`,
   `separation_rate`, or `regret_rate`.
3. Include both `upper_blueprint` and `lower_blueprint`.
4. Add applicability checks and warnings.
5. Use `source_status: partial` or `source_status: heuristic` when a theorem is
   not a complete minimax result.

Run:

```bash
python3 scripts/validate_rate_registry.py --strict
python3 -m minimax_toolkit.registry_validation --strict
python3 -m unittest discover -s tests
```

## Proof Standard

A minimax-rate contribution should not stop at a formula. It should say:

```text
Observation model:
Parameter class:
Target:
Loss:
Rate:
Upper-bound method:
Lower-bound method:
Applicability checks:
Exactness:
Proof completeness score:
```

Use `agent/minimax_maximal_proof_protocol.md` and
`agent/minimax_lower_bound_playbook.md` for the expected proof ledger format.

## Sources and References

Public project files should cite papers, books, and lecture notes
bibliographically. Do not depend on private working files, generated parsing
outputs, or tool-specific local processing steps.

If you use a new source to improve the toolkit:

1. Add independently written summaries, derivations, examples, or cards.
2. Cite the source in `theory/minimax_references.md` when useful.
3. Do not copy long passages.
4. Do not add private source files to the repository.

The `references/` folder is a private local workspace. Only
`references/README.md` should be tracked.

## Privacy and Hygiene

Before opening a pull request or pushing publicly, check:

```bash
git status --short --ignored
git ls-files references
```

Expected behavior:

- only `references/README.md` is tracked under `references/`;
- local PDFs, notes, converted files, and historical projects stay ignored;
- no secrets, tokens, private paths, or personal data are committed.

## CI

GitHub Actions runs the registry validator and unit tests on pushes and pull
requests. A contribution should keep CI green.
