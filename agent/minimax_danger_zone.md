# Minimax danger zone

This document lists cases where coding agents often produce incorrect minimax
rate statements by copying a familiar formula under the wrong loss, model,
regime, or target.

Central warning:

```text
Do not call a rate minimax unless the upper and lower bounds match under the
same observation model, parameter class, target, loss, and asymptotic regime.
```

## 1. Risk rate vs error rate

For squared loss, the minimax risk is the square of the estimation-error rate.

Bad behavior:

```text
Reports sqrt{s log p / n} as the squared L2 minimax risk.
```

Safer behavior:

```text
L2 error rate: sqrt{s log(p/s) / n}
Squared L2 risk rate: s log(p/s) / n
```

Always state which scale is being reported.

## 2. Estimation vs testing separation

Testing problems usually ask for a separation radius, not an estimation risk.

Bad behavior:

```text
Uses the nonparametric estimation risk n^{-2 beta/(2 beta+d)} as the testing
separation radius.
```

Safer behavior:

```text
State the testing error criterion and report a separation radius. For Sobolev
L2 testing, the classical radius has a different exponent from estimation.
```

## 3. Pointwise, global L2, and sup-norm losses

Smooth nonparametric problems can have different rates under different losses.

Common rates for beta-smooth regression in dimension d:

```text
Integrated squared L2 risk: n^{-2 beta/(2 beta+d)}
L2 error: n^{-beta/(2 beta+d)}
Squared sup-norm risk: (log n/n)^{2 beta/(2 beta+d)}
```

Bad behavior:

```text
Reports the global L2 rate for a sup-norm problem and drops the log factor.
```

## 4. Fixed dimension vs growing dimension

Parametric asymptotics often assume fixed dimension. High-dimensional rates must
include p, d, sparsity, rank, or model complexity.

Bad behavior:

```text
Reports 1/n for a d-dimensional mean under squared Euclidean loss.
```

Safer behavior:

```text
Squared Euclidean risk for N(theta, sigma^2 I_d): sigma^2 d/n.
```

## 5. Log-factor traps

Log factors can be essential or can represent a proof gap.

Examples:

- Sup-norm nonparametric estimation often has an essential `log n`.
- Sparse estimation often has `log(p/s)` rather than simply `log p`.
- Matrix completion may have sampling and incoherence-dependent log factors.
- Adaptive procedures may or may not pay a logarithmic price.

Bad behavior:

```text
Says "minimax up to constants" when upper and lower bounds differ by log n.
```

## 6. Functional estimation elbows

Nonlinear functionals can have regime changes. The full-function estimation
rate is often not the functional-estimation rate.

Examples:

- quadratic functional `int f^2`;
- entropy or support-size functionals;
- point evaluation under low smoothness;
- density at a point.

Safer behavior:

```text
Enter Hard or Research-Discovery Mode. Check whether the functional is regular, whether a
parametric n^{-1} risk regime appears, and whether an elbow occurs.
```

## 7. Adaptive-rate and sharp-constant traps

Rate adaptivity, exact minimax adaptivity, and sharp constants are different
claims.

Bad behavior:

```text
Claims Pinsker sharp constants for an adaptive estimator outside the Gaussian
sequence/Sobolev ellipsoid setting.
```

Safer behavior:

```text
State whether the result is rate-optimal, exact-constant optimal, adaptive in
rate, or adaptive in exact minimax constant.
```

## 8. Matrix norm ambiguity

Matrix and covariance problems are norm-sensitive.

Different losses:

- Frobenius norm;
- normalized Frobenius norm;
- operator norm;
- entrywise max norm;
- prediction/sampling norm.

Bad behavior:

```text
Quotes a Frobenius-rate theorem for an operator-norm question.
```

## 9. Sparse support recovery vs estimation

Support recovery is a model-selection or testing task, not ordinary estimation.

Bad behavior:

```text
Uses the sparse L2 estimation rate as the condition for exact support recovery.
```

Safer behavior:

```text
State beta-min or signal-strength conditions and the probability criterion for
support recovery.
```

## 10. Design assumptions in regression

Sparse and nonparametric regression rates often require design assumptions.

Examples:

- fixed regular design;
- random design with density bounded away from zero/infinity;
- restricted eigenvalue or compatibility conditions;
- sub-Gaussian covariates;
- known vs unknown design distribution.

Bad behavior:

```text
Quotes a parameter L2 sparse-regression rate without a restricted eigenvalue or
similar condition.
```

Extra nonparametric warning:

```text
Quotes the Random-X Sobolev regression rate n^{-2s/(2s+d)} for a Fixed-X
Sobolev problem without checking whether 2s > d.
```

Safer behavior:

```text
For Holder/Lipschitz classes under regular random or fixed design, the usual
L2 rates often agree. For Sobolev W^{s,2} classes under fixed grid design,
check the smoothness regime: if 2s <= d, L2 estimation can be inconsistent.
```

## 11. Causal or missing-data nuisances

Observed-data causal problems can be semiparametric root-n, nuisance-limited, or
nonregular depending on target, overlap, smoothness, and dimension.

Bad behavior:

```text
Applies ordinary regression minimax rates directly to ATE estimation without
checking identification, overlap, or orthogonalization.
```

Safer behavior:

```text
Enter hard mode. State identification assumptions, nuisance classes, overlap,
and whether the target is root-n regular or nonparametric-rate limited.
```

## 12. Heavy tails and contamination

Robust minimax rates depend sharply on the distribution class.

Do not mix:

- sub-Gaussian;
- finite variance;
- finite fourth moment;
- Huber contamination;
- adversarial outliers;
- coordinatewise vs total variation contamination.

Bad behavior:

```text
Quotes a sub-Gaussian mean rate under only finite second moments without robust
estimation assumptions.
```

## 13. Lower-bound method mismatch

Different lower-bound tools fit different structures.

Use:

- Le Cam for two-point scalar/local lower bounds;
- Fano for many separated hypotheses;
- Assouad for hypercube/decomposable losses;
- van Trees for squared-loss parametric subfamilies;
- fuzzy hypotheses for functionals and testing;
- modulus of continuity for inverse or ill-posed functionals.

Bad behavior:

```text
Says "by Fano" without defining a packing, separation, KL bound, and membership
check.
```

## 14. What to do when uncertain

If any danger-zone item is active:

1. Stop formula lookup.
2. Normalize the problem.
3. State the ambiguity.
4. Give candidate rates by scenario.
5. Label the final status as partial, conditional, or Research-Discovery.
