# Minimax final report template

Use this template for final answers to minimax-rate tasks.

For inbox problems, place the full report in `solution.md`. Keep `notes.md` as
the shorter proof-state checkpoint described in
`agent/minimax_problem_artifacts.md`.

## Compact proof report

```text
Status:
Mode: Known / Hard / Research-Discovery
Normalized problem:
Candidate/final rate:
Upper-bound ledger:
Lower-bound ledger:
Theorem comparison or first-principles derivation:
Exactness and proof completeness:
Caveats or gaps:
```

Even the compact report should show the proof route. Do not return only a rate.

## Full report

```text
1. Normalized problem
   Observation model:
   Parameter class:
   Target:
   Loss:
   Asymptotic regime:

2. Triage
   Mode: Known / Hard / Research-Discovery
   Reason:
   Danger zones:

3. Candidate rate
   Heuristic:
   Rate on risk scale:
   Rate on error/separation/regret scale, if different:

4. Upper bound
   Estimator/procedure:
   Risk decomposition:
   Approximation/bias term:
   Stochastic/variance term:
   Tuning:
   Uniformity over class:
   Result:

5. Lower bound
   Method:
   Construction/prior/packing:
   Mixture 1, if using a fuzzy lower bound:
   Mixture 2, if using a two-mixture fuzzy lower bound:
   Perturbed nuisances, if applicable:
   Perturbation sizes, if applicable:
   Membership check:
   Separation:
   Distributional closeness:
   Affinity/testing-distance bound:
   Testing/Bayes inequality:
   Optimized construction parameters:
   Risk-scale conversion:
   Result:

6. Theorem comparison or first-principles derivation
   Source:
   Match quality:
   Mismatches:
   If no theorem matches:
   - model geometry:
   - candidate estimators:
   - candidate lower-bound submodels:
   - distance calculations:
   - rate optimization:
   - missing lemmas:

7. Final statement
   Minimax rate:
   Exactness:
   Proof completeness score:
   Applicability:
   Caveats:
```

This full report is the preferred `solution.md` structure for
`problems/latex_inbox/problem_*`.

## Ambiguous problem response

When required information is missing:

```text
The problem is underspecified. The rate depends on:

- loss:
- parameter class:
- design/noise:
- asymptotic regime:

Common cases:

1. ...
2. ...
3. ...

I would not state a single minimax rate until these are fixed.
```

## Research-Discovery response

When no exact theorem is available:

```text
Status: candidate rate with proof strategy
Mode: Research-Discovery

Candidate rate:

Upper-bound plan:

Lower-bound plan:

Known nearby results:

First-principles derivation:

Main unresolved gaps:
```

## Maximal proof response

When the user asks for the strongest possible proof attempt:

```text
Status:
Proof completeness score:

Normalized minimax risk:

Candidate rate:

Upper-bound ledger:

Lower-bound ledger:
Two-mixture/fuzzy details, if applicable:

Ledger alignment:
- same model?
- same parameter class?
- same target/loss?
- same regime?

Known theorem comparison:

Final minimax statement:

Remaining gaps:
```
