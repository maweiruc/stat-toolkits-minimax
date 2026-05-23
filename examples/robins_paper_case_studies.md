# Robins semiparametric minimax case studies

Source anchor: Robins, Tchetgen Tchetgen, Li, and van der Vaart (2009),
"Semiparametric minimax rates".

These case studies use the toolkit answer format on the paper's two main
examples.

## 1. Missing-at-random mean response

Normalized problem:

```text
Model: observe X = (Y A, A, Z), with Y and A binary and conditionally
       independent given Z.
Nuisances: a(z)^{-1} = P(A=1|Z=z), b(z)=P(Y=1|Z=z), and g related to the
          observed covariate density among complete cases.
Class: a in Holder(alpha), b in Holder(beta), bounded away from degeneracy;
       lower-bound submodel fixes g.
Target: chi(p) = integral a(z)b(z)g(z) dz = E Y.
Loss: squared error.
Regime: (alpha + beta)/2 < d/4, with smooth-enough covariate-density nuisance
        gamma/(2 gamma+d) > (max(alpha,beta)/d) *
        ((d-2 alpha-2 beta)/(d+2 alpha+2 beta)) for the matching upper bound
        on the larger model.
```

Rate:

```text
error_rate = n^{-(2 alpha + 2 beta)/(2 alpha + 2 beta + d)}
risk_rate  = n^{-2(2 alpha + 2 beta)/(2 alpha + 2 beta + d)}
```

Upper-bound ledger:

- Use a higher-order influence-function estimator for the nonlinear functional.
- Control the bias from nuisance estimation through smoothness of `a`, `b`, and
  the covariate-density nuisance.
- Under the paper's smooth-enough density condition, the squared risk matches
  the displayed `risk_rate`.

Lower-bound ledger:

- Work in the lower-bound submodel with fixed covariate-density nuisance.
- Build disjoint localized Rademacher bumps for `a` and `b` with amplitudes
  `k^{-alpha/d}` and `k^{-beta/d}`.
- Single-nuisance perturbations keep the functional fixed; paired
  perturbations separate it by `k^{-alpha/d-beta/d}`.
- Use the two-mixture affinity theorem to keep the testing problem hard for
  `k asymp n^{2d/(2 alpha + 2 beta + d)}`.
- Apply the testing-convex-hull reduction to obtain a squared-risk lower bound.

Paper comparison:

The paper states the lower bound on the root-MSE/error scale. The toolkit
registry stores both the error scale and its squared-risk counterpart.

Toolkit caveat:

Do not use an ordinary regression rate for this target. The target is a
nonlinear observed-data functional, and the lower bound uses paired nuisance
perturbations.

## 2. Expected conditional covariance

Normalized problem:

```text
Model: observe X = (Y, A, Z), with Y and A binary and no conditional
       independence assumption.
Nuisances: a(z)=P(A=1|Z=z), b(z)=P(Y=1|Z=z), c(z) describing conditional
          dependence, and f the density of Z.
Class: a in Holder(alpha), b in Holder(beta), bounded away from degeneracy;
       lower-bound submodel fixes f and controls c.
Target: chi(p) = integral a(z)b(z)f(z) dz, the hard part of
        E cov(Y,A|Z).
Loss: squared error.
Regime: (alpha + beta)/2 < d/4, with smooth-enough density nuisance for the
        matching upper bound on the larger model:
        gamma/(2 gamma+d) > (max(alpha,beta)/d) *
        ((d-2 alpha-2 beta)/(d+2 alpha+2 beta)).
```

Rate:

```text
error_rate = n^{-(2 alpha + 2 beta)/(2 alpha + 2 beta + d)}
risk_rate  = n^{-2(2 alpha + 2 beta)/(2 alpha + 2 beta + d)}
```

Upper-bound ledger:

- Estimate the easy empirical component at parametric rate.
- Use a higher-order influence-function construction for the nonlinear
  nuisance product.
- Under the same smooth-enough density condition, the nonlinear component
  attains the stated squared-risk rate.

Lower-bound ledger:

- Restrict to a submodel with fixed covariate density.
- Construct paired localized perturbations of `a` and `b`, with an auxiliary
  `c` chosen so the observed-data likelihood has the desired mixture form.
- Separate the functional by `k^{-alpha/d-beta/d}`.
- Use the two-mixture affinity bound and optimize at
  `k asymp n^{2d/(2 alpha + 2 beta + d)}`.
- Convert indistinguishable convex mixtures into a squared-risk lower bound.

Paper comparison:

The rate matches the missing-at-random example. The proof differs because the
observed-data likelihood is parameterized differently and the cases
`alpha < beta` and `alpha >= beta` must be handled separately.

Toolkit caveat:

For causal or covariance-type observed-data functionals, first isolate the
nonlinear nuisance-product part. Parametric components do not determine the
overall minimax rate when the nonlinear component is slower.
