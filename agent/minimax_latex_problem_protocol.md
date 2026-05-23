# LaTeX problem protocol

Use this protocol when a minimax task arrives as a LaTeX file or a free-form
mathematical problem statement.

## 1. Read and normalize

Extract the mathematical content into:

```text
Observation model:
Parameter space:
Target:
Loss:
Asymptotic regime:
Question asked:
```

Create a symbol table for all variables that affect the rate:

```text
n:
p/d:
s:
r:
beta:
L/Q:
sigma/epsilon:
alpha/margin:
```

## 2. Detect missing information

Common missing items:

- loss function;
- whether the target is estimation or testing;
- whether the risk is normalized;
- fixed or random design;
- known or unknown noise variance;
- fixed or growing dimension;
- exact or weak sparsity;
- boundedness or eigenvalue assumptions;
- whether a rate or a proof is requested.

If the missing item changes the rate, state alternatives instead of pretending
it is known.

## 3. Generate problem artifacts for inbox tasks

For `problems/latex_inbox/problem_*/problem.tex`, follow
`agent/minimax_problem_artifacts.md`.

Read artifacts in this order:

```text
problem.tex
notes.md, if present
solution.md, if present
solution.tex, if present and relevant
```

If `notes.md` does not exist, generate a proof-state checkpoint with:

```text
# Problem notes

## Status

Problem ID:
Solution file: solution.md
Optional TeX file:
Optional PDF file:
Mode:
Proof standard: Maximal Proof Principle
Current status:
Proof completeness score:

## Normalized problem

Observation model:
Parameter space:
Target:
Loss:
Asymptotic regime:

## Symbol table

## Candidate/final rate

Risk scale:
Error/separation/regret scale, if different:
Final or candidate rate:
Regime split:

## Key assumptions

Locked assumptions:
Missing or ambiguous assumptions:
Assumptions that change the rate:

## Registry / theorem matches

Matched registry entry or theorem:
Match quality:
Mismatches:
Nearby but rejected entries:

## Upper-bound route

Estimator/procedure:
Risk decomposition:
Tuning parameter:
Uniformity over the parameter class:
Upper-bound status:

## Lower-bound route

Method:
Alternatives/prior/packing:
Separation:
Distributional closeness:
Testing/Bayes inequality:
Lower-bound status:

## Proof gaps

## Danger zones

## Open questions
```

After solving, write or update `solution.md` with the detailed proof. The
solution should follow the full report shape in
`agent/minimax_final_report_template.md`.

If the user asks for a LaTeX or PDF export, also generate `solution.tex`. If a
TeX engine is available and the user asked for PDF, compile `solution.pdf`.
Do not make PDF generation a default requirement.

Update `notes.md` as a compact checkpoint. Do not silently delete proof detail:
move detailed proof material to `solution.md` before shortening notes.

## 4. Triage after normalization

Only after normalization, assign one of:

```text
Known
Hard
Research-Discovery
```

Then continue with the matching protocol.
