# Robins semiparametric minimax cards

Source anchor: Robins, Tchetgen Tchetgen, Li, and van der Vaart (2009),
"Semiparametric minimax rates", Electronic Journal of Statistics 3,
1305-1321.

These cards distill reusable minimax methods for nonlinear semiparametric
functionals. They are independently written toolkit notes, not a substitute
for checking the paper.

## Card 1: Two-mixture fuzzy hypotheses

Use when:

- the target is a nonlinear functional of two or more nuisance functions;
- a point-vs-mixture lower bound does not capture the hardest alternatives;
- the model has an observed-data or semiparametric structure;
- perturbing one nuisance alone keeps the functional fixed, but perturbing two
  nuisances together moves the functional.

Idea:

Construct two priors over parameter values. The first mixture perturbs a first
nuisance. The second mixture perturbs that nuisance and also perturbs a second
nuisance. Show that the two induced mixtures of product measures have
Hellinger affinity bounded away from zero while the functional values are
separated.

Ledger:

```text
Parameter subset:
Partition of the sample/covariate space:
First nuisance perturbation:
Second nuisance perturbation:
Functional separation:
Mixture affinity or testing distance:
Testing-hull-to-risk reduction:
Optimized resolution:
```

## Card 2: Affinity control by local perturbation sizes

The Robins et al. bound uses a partition `X = union_j X_j` and perturbations
that are local to cells. For each cell, track three quantities:

```text
a: size of first-mixture perturbations around their average
b: size of second-stage perturbations relative to the first mixture
d: size of the averaged second-stage perturbation
```

In symmetric Rademacher bump constructions, `d` is often zero. If the cells
have mass `p_j` and the local perturbation sizes are small enough, the
two-mixture affinity is controlled by a term of the form

```text
n^2 max_j p_j (b^2 + a b) + n d.
```

For equal-mass partitions, `max_j p_j` is of order `1/k`. A lower bound is
obtained by choosing `k` so this expression stays bounded.

Common trap:

Do not replace this calculation by `n KL(P_lambda, Q_lambda)` for one pair of
parameters. The lower bound is about mixtures of product measures, not a
single product experiment.

## Card 3: Nonlinear functional bump recipe

For functionals with a product-like term such as

```text
chi(p) = integral a(z) b(z) w(z) dz,
```

use paired localized bumps:

```text
a_lambda(z) = a_0(z) + k^{-alpha/d} sum_j lambda_j H_j(z)
b_lambda(z) = b_0(z) + k^{-beta/d}  sum_j lambda_j H_j(z)
```

where `H_j` are disjoint localized bumps with mean zero and controlled Holder
norms. Single-nuisance perturbations can be arranged to keep the functional
unchanged, while paired perturbations create separation

```text
k^{-alpha/d - beta/d}.
```

The statistical indistinguishability calculation gives

```text
k asymp n^{2d/(2 alpha + 2 beta + d)}.
```

Substitution yields the root-MSE/error rate

```text
n^{-(2 alpha + 2 beta)/(2 alpha + 2 beta + d)}.
```

The corresponding squared-error risk rate is the square of this expression.

## Card 4: Asymmetric smoothness choice

When the two nuisance functions have smoothness `alpha` and `beta`, perturb the
coarser nuisance in the first mixture and add the smoother or complementary
perturbation in the second mixture. The proof may need separate cases
`alpha <= beta` and `alpha >= beta`.

This is not cosmetic: the affinity bound contains `b^2 + a b`, so the roles of
the two perturbations can matter.

Checklist:

```text
If alpha <= beta:
  first mixture perturbs the alpha nuisance;
  second mixture also perturbs the beta nuisance.

If alpha >= beta:
  swap the roles.
```

## Card 5: Testing convex hulls imply estimation lower bounds

For a scalar functional `chi`, a lower bound can be proved by finding two
convex mixtures of product measures:

```text
P_n in convex hull of {P_p^n: chi(p) <= 0}
Q_n in convex hull of {P_p^n: chi(p) >= epsilon_n}
```

If no tests distinguish `P_n` from `Q_n` with both errors tending to zero, then
the squared-error minimax risk is at least a constant multiple of
`epsilon_n^2`.

Use this bridge whenever the lower-bound construction is fuzzy rather than
pointwise.

## Card 6: Semiparametric rate-scale warning

Some semiparametric papers call the root-MSE scale the "minimax rate". The
toolkit registry distinguishes:

```text
error_rate = root-MSE scale
risk_rate  = squared-error risk scale
```

For the Robins et al. nonlinear functional examples:

```text
error_rate = n^{-(2 alpha + 2 beta)/(2 alpha + 2 beta + d)}
risk_rate  = n^{-2(2 alpha + 2 beta)/(2 alpha + 2 beta + d)}
```

Always state which convention is being used.

## Card 7: Root-n versus nuisance-limited regimes

The nonlinear semiparametric examples have a nuisance-limited regime when

```text
(alpha + beta)/2 < d/4.
```

In smoother regimes, root-n estimation may be possible. The toolkit should not
quote the slow nuisance-limited rate without checking this regime condition.

For upper bounds involving an additional covariate-density nuisance with
smoothness `gamma`, check the paper's smooth-enough density condition before
claiming the upper rate uniformly over the larger model:

```text
gamma/(2 gamma + d)
  > (max(alpha, beta)/d) * ((d - 2 alpha - 2 beta)/(d + 2 alpha + 2 beta)).
```

If this fails, report the matching lower bound but do not claim the same upper
rate without a separate argument.
