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

## 3. Generate notes.md for inbox tasks

For `problems/latex_inbox/problem_*/problem.tex`, if `notes.md` does not exist,
generate a digest with:

```text
# Problem notes

## Normalized problem

## Symbol table

## Parameter class

## Target and loss

## Asymptotic regime

## Triage

## Candidate rate

## Upper-bound ledger

Estimator/procedure:

Risk decomposition:

Approximation/bias term:

Stochastic/variance term:

Tuning parameter:

Uniformity over the parameter class:

Assumptions needed:

Upper-bound status:

## Lower-bound ledger

Method:

Alternatives/prior/packing:

Membership in the parameter class:

Separation under the stated loss:

Distributional closeness:

Sample-size scaling:

Testing/Bayes inequality:

Optimized construction parameters:

Lower-bound status:

## Theorem/registry comparison

Closest theorem or registry entry:

Match quality:

Mismatches:

## Proof gaps

## Danger zones

## Open questions
```

Do not overwrite existing `notes.md` unless the user explicitly asks.

## 4. Triage after normalization

Only after normalization, assign one of:

```text
fast known-result
comparison
proof
hard
research
```

Then continue with the matching protocol.
