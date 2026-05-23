# Problem notes

## Status

Problem ID:

```text
problem_002
```

Solution file:

```text
solution.md
```

Optional TeX file:

```text
not generated
```

Optional PDF file:

```text
not generated
```

Mode:

```text
Hard
```

Proof standard:

```text
Maximal Proof Principle
```

Current status:

```text
underspecified problem; Known subcases identified
```

Proof completeness score:

```text
4/5 for standard subcases, not a single theorem as stated
```

## Normalized problem

Observation model:

```text
Y = X beta + W, W ~ N(0, sigma^2 I_n)
beta in R^p is s-sparse
```

Parameter space:

```text
Theta_s = {beta in R^p : ||beta||_0 <= s}
```

Target and loss:

```text
not fully specified in the prompt
```

Asymptotic regime:

```text
relations among n, p, and s are not fully specified
```

## Symbol table

```text
n: sample size
p: ambient dimension
s: sparsity level
sigma: noise standard deviation
X: design matrix
beta: unknown sparse vector
```

## Candidate/final rates

No single minimax rate is well-defined until target, loss, and design
conditions are fixed.

Common subcases:

```text
normalized prediction risk:
  sigma^2 s log(ep/s) / n

parameter squared L2 risk under restricted eigenvalue/design identifiability:
  sigma^2 s log(ep/s) / n

known support:
  sigma^2 s / n

support recovery:
  requires beta-min, typically sigma sqrt(log p / n) scale
```

## Key assumptions

Missing or ambiguous assumptions:

- target: prediction, parameter estimation, or support recovery;
- loss normalization;
- fixed design versus random design;
- column normalization;
- restricted eigenvalue or compatibility condition;
- beta-min condition for support recovery;
- growth of `s log(ep/s)` relative to `n`.

Assumptions that change the rate:

- known support removes the `log(ep/s)` model-selection cost;
- lack of identifiability can make parameter L2 risk undefined or infinite;
- support recovery requires signal strength, not only sparsity.

## Registry / theorem matches

Matched registry entries:

```text
sparse_linear_regression_prediction
sparse_linear_regression_parameter_l2
```

Match quality:

```text
conditional matches after loss and design assumptions are supplied
```

Mismatches:

```text
the original prompt does not specify enough information for one final rate
```

## Upper-bound route

Estimator/procedure:

```text
Lasso, Dantzig selector, square-root Lasso, or constrained least squares
```

Risk decomposition:

```text
score/noise control plus sparsity complexity
||X^T W/n||_infty = O_P(sigma sqrt(log p/n))
```

Tuning:

```text
lambda asymp sigma sqrt(log p/n)
```

Upper-bound status:

```text
complete for standard prediction and parameter-risk subcases under standard
design assumptions
```

## Lower-bound route

Method:

```text
Fano sparse packing
```

Construction/prior/packing:

```text
packing of s-sparse vectors with support Hamming separation and amplitude a
```

Separation:

```text
parameter L2 separation >= c s a^2
prediction separation comparable under well-conditioned design
```

Distributional closeness:

```text
KL(P_beta,P_beta') = ||X(beta-beta')||_2^2/(2 sigma^2)
```

Testing/Bayes step:

```text
choose a^2 asymp sigma^2 log(ep/s)/n and apply Fano
```

Lower-bound status:

```text
matches the standard upper rates once the same design/loss assumptions are
fixed
```

## Danger zones

- Do not state one rate without loss and target.
- Parameter L2 needs design identifiability.
- Support recovery needs beta-min.
- Prediction risk and parameter risk are not automatically identical.

## Proof gaps / TODO

Remaining gaps:

```text
the user must specify target, loss, design assumptions, and regime to obtain a
single final minimax theorem
```

What would upgrade the proof:

```text
lock one subcase, then cite or prove the matching sparse-regression theorem
```

## Final statement snapshot

```text
As stated, no unique minimax rate exists. Under normalized well-conditioned
design and squared prediction or parameter risk, the standard rate is
sigma^2 s log(ep/s)/n; with known support it is sigma^2 s/n.
```

Exactness:

```text
conditional on the specified subcase
```
