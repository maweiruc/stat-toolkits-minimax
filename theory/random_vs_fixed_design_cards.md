# Random-X versus Fixed-X regression cards

These cards summarize design-sensitive minimax lessons associated with Ryan
Tibshirani's nonparametric regression lecture notes.

## Card 1: Always normalize the design

For nonparametric regression, the observation model must say whether the inputs
are random or fixed:

```text
Random-X: X_i iid from a design distribution Q, Y_i = f(X_i) + epsilon_i.
Fixed-X:  x_i fixed, often a regular grid, Y_i = f(x_i) + epsilon_i.
```

This choice can change the minimax rate. It is not just a proof detail.

## Card 2: Fixed-X data are independent but not iid

Le Cam and Fano arguments still work, but product distributions become
non-identical products. In a two-point Le Cam argument, replace:

```text
n KL(P0, P1)
```

with:

```text
sum_i KL(P0i, P1i).
```

Use this whenever the regression design points are fixed.

## Card 3: Lipschitz regression is design-stable under regular designs

For Lipschitz regression on `[0,1]^d` with regular random design or fixed grid
design:

```text
Pointwise squared risk:       n^{-2/(2+d)}
Integrated squared L2 risk:   n^{-2/(2+d)}
```

The pointwise lower bound uses a local bump and Le Cam. The global L2 lower
bound uses localized bumps, a pruned hypercube, and Fano. Kernel smoothing or
kNN gives matching upper bounds under regular design.

Danger zone:

- This design stability does not automatically extend to all smoothness
  classes.

## Card 4: Random-X Sobolev regression has the usual L2 rate

For random-design regression over a Sobolev ball `W^{s,2}` under regular design
conditions:

```text
Integrated squared L2 risk: n^{-2s/(2s+d)}.
```

The lower bound can be inherited from a Holder subclass. Upper bounds can be
obtained by spectral series estimators or graph-Laplacian/discretized series
methods under suitable conditions.

Important point:

- In Random-X regression, this rate can remain valid even when `2s <= d`.

## Card 5: Fixed-X Sobolev regression has a low-smoothness failure

For fixed-grid regression over `W^{s,2}`:

```text
If 2s > d:  integrated squared L2 risk is n^{-2s/(2s+d)}.
If 2s <= d: no consistent estimator in L2; risk is bounded away from zero.
```

The obstruction is discontinuity of point evaluation on Sobolev spaces when
`2s <= d`. Fixed observations reveal only the values at the design points, and
functions can agree at all observed points while staying separated in L2.

Use when:

- a problem says "fixed design" and the class is Sobolev rather than Holder;
- an answer tries to quote the random-design Sobolev rate without checking
  `2s > d`.

## Card 6: Design checklist for regression rates

Before applying a nonparametric regression rate, check:

```text
Design: random or fixed?
If random: design density/distribution regular?
If fixed: regular grid or fill-distance condition?
Class: Holder or Sobolev?
Loss: pointwise, empirical L2, population L2, or sup norm?
Smoothness regime: especially whether 2s > d for Sobolev fixed design.
Noise: Gaussian/sub-Gaussian and variance scaling?
```

If any item is missing, report the rate conditionally rather than as a single
universal minimax theorem.
