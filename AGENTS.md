# Agent instructions for the minimax rate toolkit

This repository is a documentation-first toolkit for finding, checking, and
deriving minimax rates in statistical problems. It is not primarily a Python
package yet. Treat the files in `agent/`, `theory/`, `examples/`, and the root
entry documents as the working system.

The goal is not merely to guess a rate. The goal is a defensible statement of
the form

```text
R_n^*(Theta, L) = inf_estimator sup_{theta in Theta} E_theta L(estimator, theta)
                asymp r_n
```

with a clear model, parameter class, loss, asymptotic regime, upper bound,
lower bound, references, and caveats.

## First files to read

For any minimax-rate task, read these files first:

1. `agent/minimax_agent_task_spec.md`
2. `agent/minimax_problem_artifacts.md`
3. `agent/minimax_rate_triage.md`
4. `agent/minimax_maximal_proof_protocol.md`
5. `agent/minimax_lower_bound_playbook.md`
6. `agent/minimax_known_result_protocol.md`
7. `agent/minimax_literature_search_protocol.md`
8. `agent/minimax_rate_extraction_rules.md`
9. `agent/minimax_reference_ingestion_protocol.md`
10. `agent/minimax_research_problem_protocol.md`
11. `agent/minimax_hard_problem_protocol.md`
12. `agent/minimax_danger_zone.md`
13. `agent/minimax_answer_rubric.md`
14. `theory/minimax_rate_heuristics.md`
15. `examples/minimax_examples.md`
16. `examples/research_discovery_worked_example.md`
17. `theory/minimax_rate_proof_guide.md`
18. `theory/minimax_worked_derivations.md`
19. `theory/tsybakov_lower_bound_cards.md`
20. `theory/wasserman_minimax_cards.md`
21. `theory/random_vs_fixed_design_cards.md`
22. `theory/robins_semiparametric_minimax_cards.md`

Use `examples/minimax_rate_registry.yaml` only after checking that the
observation model, parameter space, target, loss, and asymptotic regime match.
The registry is a comparison aid and proof-blueprint source, not a substitute
for theorem extraction or proof.

When adding or editing registry entries, follow
`examples/minimax_rate_registry_schema.md` and run:

```text
python3 scripts/validate_rate_registry.py
```

If the package is installed, the same check is available as:

```text
minimax-validate --strict
```

For default self-testing, use:

1. `examples/minimax_benchmark_tasks.md`
2. `examples/minimax_hard_benchmark_tasks.md`
3. `examples/wasserman_lecture_case_studies.md`
4. `examples/robins_paper_case_studies.md`

For deeper source-specific audits, optional evaluation artifacts include:

- `examples/audits/wasserman_lecture_full_check.md`
- `examples/audits/ryantibs_lecture_full_check.md`
- `examples/audits/robins_paper_full_check.md`

For repository validation, run:

```text
python3 scripts/validate_rate_registry.py --strict
python3 -m minimax_toolkit.registry_validation --strict
python3 scripts/validate_project_hygiene.py
python3 -m unittest discover -s tests
```

## Default workflow

Users may give a very short prompt such as:

```text
Please read problems/latex_inbox/problem_001/problem.tex and use the minimax
toolkit to find the minimax rate. If notes.md is missing, create it first.
Write the detailed proof to solution.md.
```

Treat that as sufficient instruction to follow the full workflow in this file
and the relevant protocol files. Do not ask the user to paste the long reading
list.

Use the Maximal Proof Principle by default. That means every minimax-rate task
should attempt both an upper-bound ledger and a lower-bound ledger, even when a
known rate or registry entry appears to match. If the user asks for a brief
answer, compress the proof record, but still name the upper/lower
justification.

When the user gives a statistical problem:

1. Normalize the problem statement.
2. State the observation model and sample size.
3. Define the parameter space exactly enough to support a rate statement.
4. State the target and the loss.
5. State the asymptotic regime and all growing dimensions.
6. Triage the task as Known, Hard, or Research-Discovery.
7. Propose a candidate rate using `theory/minimax_rate_heuristics.md`.
8. Check danger zones before using a familiar rate.
9. Build the upper-bound ledger from
   `agent/minimax_maximal_proof_protocol.md`.
10. Build the lower-bound ledger using
   `agent/minimax_lower_bound_playbook.md`.
11. Search or compare against known theorems and registry entries.
12. Check applicability: model, loss, class, regime, constants/log factors.
13. Verify that upper and lower bounds use the same assumptions and loss.
14. State whether the result is exact, up to constants, or up to log factors.
15. Use `agent/minimax_final_report_template.md` for the final report shape.
16. List references, caveats, and proof gaps.

## LaTeX inbox behavior

When the user asks to process a LaTeX problem under
`problems/latex_inbox/problem_*/problem.tex`, check whether `notes.md` exists in
the same folder, and also check for `solution.md`.

Use the artifact contract in `agent/minimax_problem_artifacts.md`:

- `problem.tex` is the user problem and should not be rewritten unless asked.
- `notes.md` is a concise proof-state checkpoint.
- `solution.md` is the detailed final proof.
- `solution.tex` and `solution.pdf` are optional exports generated only when
  requested.
- the chat response is a user-facing summary, not the only durable answer.

If `notes.md` does not exist, create it before solving. If `solution.md`
exists, read it before revising or summarizing. After solving, update
`notes.md` as a compact proof-state checkpoint and write the detailed proof to
`solution.md`.

The generated or updated notes should include:

1. observation model
2. parameter space
3. target
4. loss
5. asymptotic regime
6. task triage route
7. candidate rate
8. upper-bound ledger
9. lower-bound ledger
10. registry/theorem match
11. proof gaps
12. danger zones and unresolved assumptions
13. `Solution file: solution.md`
14. optional artifact status for `solution.tex` and `solution.pdf`

If `notes.md` already exists, read it and treat it as user/context guidance.
Do not delete useful proof detail; move detailed proof material to
`solution.md` before shortening `notes.md`.

## Proof principle and core modes

### Maximal Proof Principle

This is not a separate mode. It is the proof standard for all modes:

```text
normalized problem -> candidate rate -> upper-bound ledger ->
lower-bound ledger -> theorem or derivation comparison ->
exactness, proof completeness, and caveats
```

Do not answer with only a formula. If the user asks for a short reply, provide
a compact proof report with the rate, upper-bound reason, lower-bound reason,
and caveats.

### Known Mode

Use Known Mode when the problem matches a standard theorem, source, or registry
entry after full specification matching. Former fast lookup is the simplest
Known Mode case; former comparison mode is the multi-candidate Known Mode case.

- parametric mean estimation
- Holder/Sobolev nonparametric regression
- density estimation under common losses
- sparse linear regression
- sparse normal means
- low-rank matrix denoising
- standard nonparametric testing or classification settings

Known Mode can use the registry as a comparison source after matching the full
problem specification, but must still report upper/lower proof ledgers.

### Hard Mode

Use Hard Mode when formula lookup is unsafe:

- the loss is nonstandard or ambiguous
- the target is a functional rather than the full object
- the rate may change across regimes
- there are hidden design, margin, eigenvalue, overlap, or signal assumptions
- the result is adaptive, sharp-constant, local minimax, or testing-related
- the model is inverse, dependent, robust, causal, sequential, or network-based
- the target is a nonlinear semiparametric functional with observed-data,
  missing-data, or causal nuisance functions

Hard Mode requires an assumption ledger and separate upper/lower-bound ledgers.

### Research-Discovery Mode

Use Research-Discovery Mode when no exact known theorem is available or the
problem is a modified/new one. Build a first-principles derivation record
instead of forcing a final theorem.

Research-Discovery answers must label status as one of:

```text
derived upper and lower bounds match
candidate rate with proof strategy
upper bound only
lower bound only
closest known result only
nonregular or not currently identifiable as stated
```

## Do not overclaim

Do not call a rate minimax unless both upper and lower bounds are established
under the same model, class, loss, and regime. If bounds differ by logarithmic
factors, say so explicitly. If the result is only a heuristic or analogy, label
it that way.
