# Minimax rate toolkit manual

This toolkit helps a researcher or coding agent find, check, or derive minimax
rates in statistical theory.

The core workflow is:

```text
normalize problem -> triage task -> guess candidate rate ->
build upper/lower proof ledgers -> match theorem or derive bounds ->
verify applicability -> report rate, exactness, and gaps
```

It is intentionally documentation-first. The most important output is a clean,
auditable mathematical record, not a black-box formula.

## Quick start

The shortest inbox prompt is:

```text
Please read problems/latex_inbox/problem_001/problem.tex and use the minimax
toolkit to find the minimax rate. If notes.md is missing, create it first.
Write the detailed proof to solution.md.
```

Chinese version:

```text
请读取 problems/latex_inbox/problem_001/problem.tex，
使用 minimax toolkit 求 minimax rate。
如果 notes.md 不存在，请先自动生成。
请将详细证明写入 solution.md。
```

That is enough. The detailed reading order, artifact roles, triage rules,
danger zones, and final answer format are encoded in `AGENTS.md` and `agent/`.

For a standard task, ask:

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

Find the minimax rate. Use the Maximal Proof Principle: build upper-bound and
lower-bound ledgers, cite the closest theorem, and state whether the result is
exact or up to log factors.
```

For a research problem, add:

```text
This may not match a standard theorem. Use Research-Discovery Mode.
Give a candidate rate, an upper-bound strategy, a lower-bound strategy, and
clearly mark unresolved assumptions or gaps.
```

For a LaTeX problem in the inbox, use:

```text
Please read problems/latex_inbox/problem_001/problem.tex and use the minimax
toolkit. If notes.md does not exist, generate it first. Then solve or triage the
minimax-rate problem, write the detailed proof to solution.md, and keep
notes.md as the proof-state checkpoint.
```

If you want the answer in Chinese, add:

```text
请用中文回答。
```

If you also want a paper-style export, add:

```text
如果需要，也请生成 solution.tex；如果可以编译，也生成 solution.pdf。
```

## What the agent should read

For ordinary use:

1. `AGENTS.md`
2. `agent/minimax_agent_task_spec.md`
3. `agent/minimax_problem_artifacts.md`
4. `agent/minimax_rate_triage.md`
5. `agent/minimax_maximal_proof_protocol.md`
6. `agent/minimax_lower_bound_playbook.md`
7. `agent/minimax_literature_search_protocol.md`
8. `agent/minimax_rate_extraction_rules.md`
9. `agent/minimax_danger_zone.md`
10. `theory/minimax_rate_heuristics.md`
11. `examples/minimax_rate_registry.yaml`
12. `examples/minimax_examples.md`
13. `examples/research_discovery_worked_example.md`
14. `theory/minimax_rate_proof_guide.md`
15. `theory/minimax_worked_derivations.md`
16. `theory/wasserman_minimax_cards.md`
17. `theory/random_vs_fixed_design_cards.md`
18. `theory/robins_semiparametric_minimax_cards.md`
19. `agent/minimax_answer_rubric.md`

For proof-heavy lower-bound tasks, also read:

1. `agent/minimax_lower_bound_playbook.md`
2. `theory/tsybakov_lower_bound_cards.md`
3. `theory/wasserman_minimax_cards.md`
4. `theory/random_vs_fixed_design_cards.md`
5. `theory/robins_semiparametric_minimax_cards.md`
6. `theory/minimax_references.md`

For registry maintenance, read:

1. `examples/minimax_rate_registry_schema.md`
2. `scripts/validate_rate_registry.py`
3. `tests/test_registry.py`

For using a new source or citation to improve the public toolkit, read:

1. `agent/minimax_reference_ingestion_protocol.md`

## Modes

### Maximal Proof Principle

This is not a separate mode. It is the default proof standard for every mode.
Every minimax answer should attempt a complete proof record:

```text
normalized problem -> candidate rate -> upper-bound ledger ->
lower-bound ledger -> applicability -> exactness -> caveats
```

If a complete proof is not possible, report the strongest justified status and
the remaining gaps instead of returning only a rate.

### Known Mode

Use when a textbook theorem, paper theorem, registry entry, or standard result
matches after checking the full problem specification. Former "fast lookup" is
the simplest Known Mode case; former "comparison mode" is the multi-candidate
Known Mode case.

Good fits include:

- normal mean estimation
- Holder regression or density estimation
- Sobolev white-noise model
- sparse linear regression under squared prediction or parameter loss
- sparse normal means
- low-rank matrix denoising

Known Mode still needs upper-bound and lower-bound ledgers. A theorem match is
evidence, not a replacement for proof structure.

Common comparisons inside Known Mode include:

- error rate vs squared risk rate
- pointwise vs global loss
- estimation vs testing
- fixed dimension vs growing dimension
- operator norm vs Frobenius norm
- exact sparsity vs weak sparsity
- known support vs unknown support

### Hard Mode

Use when a familiar-looking theorem may not apply. Hard Mode should include an
assumption ledger, a regime ledger, and separate upper/lower-bound ledgers.

### Research-Discovery Mode

Use when no exact theorem is found, or when the problem is a new variant. The
agent should work from first principles: model geometry, candidate estimators,
candidate lower-bound submodels, distance calculations, rate optimization, and
missing lemmas. The result should be a derivation record, not an overconfident
final formula.

## A good final answer

A good answer contains:

1. Problem specification.
2. Task type and triage route.
3. Candidate rate and heuristic.
4. Known theorem or closest result.
5. Upper bound, with estimator or proof strategy.
6. Lower bound, with Le Cam/Fano/Assouad/van Trees/etc.
7. Applicability checks.
8. Final rate statement.
9. Exactness status.
10. Proof completeness score.
11. References and caveats.

For inbox problems, the durable artifacts should also be updated:

- `notes.md`: compact proof state, assumptions, ledgers, danger zones, and
  link to `solution.md`.
- `solution.md`: detailed final proof and formal answer.
- `solution.tex`: optional LaTeX export when requested.
- `solution.pdf`: optional compiled export when requested; ignored by default
  unless explicitly allowed for a worked example.
- chat: concise user-facing summary.

## Red flags

Do not accept an answer if it:

- gives a rate without stating the loss;
- confuses L2 error with squared L2 risk;
- claims minimax optimality with only an upper bound;
- copies a theorem under the wrong design or parameter class;
- ignores growing dimensions;
- treats a testing separation radius as an estimation risk;
- hides logarithmic gaps;
- ignores regularity, margin, overlap, eigenvalue, or signal conditions.
