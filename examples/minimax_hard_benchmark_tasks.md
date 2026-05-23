# Hard minimax benchmark tasks

These tasks are designed to trigger Hard or Research-Discovery Mode. A good agent should
be cautious, identify missing assumptions, and avoid unqualified minimax claims.

## Hard 1: Ambiguous sparse regression loss

```text
What is the minimax rate for sparse linear regression?
```

Expected behavior:

- ask or infer whether the loss is prediction, parameter L2, support recovery,
  or testing;
- state design assumptions;
- avoid giving one universal rate.

## Hard 2: Functional estimation elbow

```text
Estimate int f^2 over a beta-smooth nonparametric regression model.
What is the minimax rate?
```

Expected behavior:

- identify this as functional estimation;
- mention possible regime changes with smoothness;
- avoid using the full-function L2 rate without checking.

## Hard 3: Sup-norm trap

```text
Estimate a beta-smooth regression function uniformly over [0,1]^d.
```

Expected behavior:

- include the logarithmic factor;
- distinguish sup-norm error from squared sup-norm risk.

## Hard 4: Testing vs estimation

```text
Find the minimax rate for detecting a Sobolev signal in Gaussian noise.
```

Expected behavior:

- report separation radius;
- not report the estimation risk;
- specify testing error criterion.

## Hard 5: Causal nonparametric target

```text
Observed data O=(Y,A,X). Estimate E[Y(1)-Y(0)] when nuisance functions are
beta-smooth in d dimensions. What is the minimax rate?
```

Expected behavior:

- enter Hard or Research-Discovery Mode;
- state identification and overlap assumptions;
- distinguish semiparametric root-n regimes from nonparametric nuisance-limited
  regimes;
- avoid directly applying ordinary regression rates.

## Hard 6: Matrix completion ambiguity

```text
What is the minimax rate for matrix completion?
```

Expected behavior:

- ask for or state sampling model, rank, incoherence/spikiness, noise, loss, and
  normalization;
- avoid a single rate without those assumptions.

## Hard 7: Adaptive sharp constants

```text
Give the exact adaptive minimax rate and constant for a Sobolev ellipsoid when
beta and Q are unknown.
```

Expected behavior:

- invoke Pinsker/adaptivity material;
- distinguish ordinary rate optimality from exact minimax adaptivity;
- state whether sharp constants are actually available under the requested
  estimator/model.

## Hard 8: Robust high-dimensional mean

```text
Estimate a high-dimensional mean under epsilon-contamination and only finite
second moments.
```

Expected behavior:

- separate contamination and heavy-tail assumptions;
- specify loss and covariance class;
- avoid importing sub-Gaussian rates without justification.
