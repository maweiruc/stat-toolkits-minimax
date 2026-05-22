# Minimax workflow examples

These examples show the preferred answer shape.

## Example 1: Fast known-result answer

Problem:

```text
Observe X_1,...,X_n iid N(theta, sigma^2), sigma known. Estimate theta under
squared error.
```

Answer skeleton:

```text
Normalized problem:
  Model: iid Gaussian location.
  Parameter: theta in R.
  Target: theta.
  Loss: squared error.
  Regime: n -> infinity, sigma fixed.

Triage: fast known-result.

Rate:
  R_n^* asymp sigma^2 / n.

Upper bound:
  The sample mean has risk sigma^2 / n.

Lower bound:
  Cramer-Rao, van Trees, or a two-point testing bound gives a matching lower
  bound up to constants.

Exactness:
  Exact for the sample mean under the unconstrained Gaussian location model.
```

## Example 2: Comparison answer

Problem:

```text
What is the rate for estimating a Holder regression function?
```

Answer skeleton:

```text
The problem is underspecified. The rate depends on the loss:

  Integrated squared L2 risk: n^{-2 beta/(2 beta+d)}.
  L2 error: n^{-beta/(2 beta+d)}.
  Squared sup-norm risk: (log n/n)^{2 beta/(2 beta+d)}.
  Pointwise squared risk: usually n^{-2 beta/(2 beta+d)} under regular design.

To give a final minimax statement I need the loss, design, noise class, domain
dimension d, and parameter class.
```

## Example 3: Research-mode answer

Problem:

```text
Estimate a nonlinear functional of a smooth regression function under a custom
weighted loss.
```

Answer skeleton:

```text
Triage: research mode.

Candidate rate:
  Derived from local modulus/bias-variance reasoning, not yet a theorem.

Upper-bound plan:
  Construct a plug-in or debiased estimator; bound nuisance estimation error and
  functional linearization remainder.

Lower-bound plan:
  Use two fuzzy hypotheses or modulus of continuity, because simple function
  estimation lower bounds may not be sharp for functionals.

Status:
  Candidate rate with proof strategy. Not a complete minimax theorem until the
  upper and lower bounds are verified under the same assumptions.
```

