# Research-Discovery worked example

This example shows how to work when no registry entry or exact theorem matches.
It is a proof-generation worksheet, not a finished theorem.

## Problem

```text
Model: Y_i = f(X_i) + epsilon_i, regular design on [0,1]^d,
       epsilon_i iid N(0,sigma^2).
Class: f in Holder(beta,L).
Target: psi_w(f) = integral w(x) f(x)^2 dx, where w is known, bounded,
        and may vanish on part of the domain.
Loss: squared error for psi_w(f).
Regime: n -> infinity, beta and d fixed.
```

The ordinary quadratic-functional registry entry covers the special case where
`w` is well behaved and supported on a full-dimensional region. If `w` is
irregular, localized, or degenerate, theorem matching is incomplete.

## Mode

```text
Research-Discovery
```

Proof standard:

```text
Maximal Proof Principle
```

## First-principles ledger

Model geometry:

- The experiment is Gaussian regression, so local information is controlled by
  squared L2 distances between functions.
- The target is scalar and nonlinear, so full-function L2 estimation rates may
  be too slow.
- The effective geometry may be full-dimensional if `w` is bounded away from
  zero on an open set, or lower-dimensional/local if `w` concentrates.

Target sensitivity:

- At nonzero `f0`, the first derivative is
  `2 integral w f0 h`, which can create a root-n component.
- Near `f0=0`, the first derivative vanishes and the quadratic component
  drives the hard nonparametric term.

Candidate estimator families:

- projection estimator for `f`, followed by a bias-corrected quadratic plug-in;
- sample-splitting or U-statistic version to remove first-order noise bias;
- adaptive model-selection version if `beta` or effective support of `w` is
  unknown.

Candidate lower-bound submodels:

- local parametric path around nonzero `f0` to force the `n^{-1}` risk term;
- fuzzy high-frequency alternatives supported where `w` is non-negligible to
  force the nonlinear term;
- if `w` is localized, repeat the bump construction using the effective
  dimension of the support geometry.

Distance calculations:

- Gaussian KL between two regression functions is proportional to
  `n ||f-g||_2^2/sigma^2`.
- Mixture lower bounds should control chi-square, Hellinger, or likelihood
  second moments.
- The lower-bound construction must keep all alternatives in the Holder ball.

Rate algebra:

For full-dimensional bounded `w`, the standard quadratic-functional algebra is

```text
squared truncation bias: K^{-4 beta/d}
quadratic noise:         K/n^2
parametric term:         n^{-1}
balance:                K^{-4 beta/d} = K/n^2
K:                      n^{2d/(4 beta+d)}
risk candidate:          n^{-1} vee n^{-8 beta/(4 beta+d)}
```

If `w` effectively lives on an `m`-dimensional region and the approximation
theory supports that reduction, replace `d` by `m` in the nonlinear term as a
candidate, but mark this as a theorem gap until the trace/localization lemma is
proved.

## Upper-bound plan

```text
Estimator:
  Bias-corrected projection estimator of sum_j,k <w phi_j phi_k> theta_j theta_k.

Bias:
  Bound the contribution of coefficients outside the projection space using
  Holder smoothness and regularity of w.

Variance:
  Separate the linear/root-n term from the quadratic degenerate term.

Tuning:
  Choose projection dimension K by balancing squared bias and quadratic noise.

Upper status:
  Complete only if approximation bounds for multiplication by w are available.
```

## Lower-bound plan

```text
Parametric component:
  Use a local path f_t=f0+t g/sqrt(n) with integral w f0 g nonzero.

Nonlinear component:
  Use fuzzy high-frequency alternatives where w is bounded away from zero.

Separation:
  Match the standard quadratic-functional error scale on the supported region.

Distance:
  Control Gaussian mixture chi-square or Hellinger affinity.

Lower status:
  Complete only if the bump support lies in a region where w gives enough
  signal and the mixture distance is bounded.
```

## Missing lemmas

```text
Needed lemma:
  Weighted quadratic approximation bound for psi_w over Holder(beta,L).

Likely theorem family:
  Quadratic functional estimation, weighted Sobolev/Holder approximation,
  or localized minimax lower bounds.

Quantity to bound:
  Supremum over f in Holder(beta,L) of the weighted quadratic tail.

Search terms:
  weighted quadratic functional minimax Holder regression;
  localized quadratic functional lower bound;
  quadratic functional U-statistic projection estimator.
```

## Final status

```text
candidate rate with proof strategy
```

For full-dimensional well-behaved `w`, the candidate matches the standard
quadratic-functional rate. For irregular or lower-dimensional `w`, report the
rate conditionally and state the missing approximation/lower-bound lemmas.
