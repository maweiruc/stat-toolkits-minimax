# Minimax lower-bound playbook

Use this playbook to choose and audit lower-bound methods. The lower bound is
not complete until the constructed hypotheses are inside the parameter class,
separated under the stated loss, and statistically hard to distinguish.

## 1. Decision tree

| Problem shape | First method | Escalation |
| --- | --- | --- |
| Scalar parametric target | Le Cam, Cramer-Rao, van Trees | Bayes least favorable prior |
| Local or pointwise functional | Le Cam local bump, modulus | constrained risk inequality |
| Global L2 function estimation | Fano or Assouad localized bumps | entropy lower bound |
| Sup-norm loss | many localized bumps | multiple testing lower bound |
| Sparse vectors or model selection | Fano sparse packing | Assouad hypercube, mixture prior |
| Low-rank matrices | Fano packing on factors/subspaces | Grassmannian packing |
| Testing separation | chi-square mixture, second moment | Ingster-type prior |
| Density estimation | Fano/Assouad perturbations | Hellinger/TV/KL conversions |
| Functional estimation | fuzzy hypotheses, modulus | constrained risk, Bayes prior |
| Nonlinear semiparametric functional with two nuisances | two-mixture fuzzy hypotheses | testing convex hulls, modulus |
| Sharp constants | Bayes least favorable prior | Pinsker or LAN theory |
| Fixed non-iid design | Le Cam/Fano with sum of KL terms | design-specific packing |
| Inverse/deconvolution | sequence reduction | ordinary/supersmooth split |

## 2. Universal ledger

Every lower bound should include:

```text
Parameter subset:
Construction parameters:
Membership proof:
Loss separation:
Distribution distance:
Testing/Bayes inequality:
Optimization:
Resulting lower rate:
```

## 3. Le Cam two-point

Use when two alternatives can already force the target rate.

Checklist:

```text
theta_0, theta_1 in Theta
loss(theta_0, theta_1) >= Delta
KL(P_0^n, P_1^n) or TV(P_0^n, P_1^n) controlled
minimax risk >= constant * Delta
```

Common use:

- normal mean;
- point evaluation;
- simple testing reductions;
- nonregular functionals.

Failure mode:

- for global L2 or sup-norm losses, two points may miss entropy or log factors.

## 4. Fano packing

Use when the parameter class has many separated alternatives.

Checklist:

```text
theta_0, ..., theta_M in Theta
pairwise loss separation >= Delta
average or maximum KL <= alpha log M
apply Fano
minimax risk >= constant * Delta
```

Common use:

- Holder/Sobolev global estimation;
- sparse regression;
- low-rank matrices;
- density estimation.

## 5. Assouad hypercube

Use when risk decomposes across coordinates or localized components.

Checklist:

```text
theta_omega indexed by omega in {0,1}^m
loss lower bounded by Hamming distance
neighboring experiments are close
apply Assouad coordinatewise
```

Common use:

- nonparametric bump constructions;
- sparse normal means;
- product sequence models.

## 6. Mixture and chi-square lower bounds

Use for testing, sparse alternatives, and composite alternatives.

Checklist:

```text
null P_0
mixture alternative Q = average P_theta
chi-square(Q, P_0) or second moment bounded
target separation holds under the mixture support
testing risk stays bounded away from zero
```

Common use:

- uniformity testing;
- sparse detection;
- nonparametric testing separation;
- fuzzy lower bounds.

## 7. Two-mixture fuzzy hypotheses

Use when a nonlinear semiparametric functional depends on two or more nuisance
functions and a base-vs-mixture lower bound is too weak.

Checklist:

```text
construct two priors over parameter values
first mixture perturbs one nuisance
second mixture perturbs that nuisance and another nuisance
functional values separated by Delta
two mixture distributions have Hellinger affinity bounded away from zero
apply testing-convex-hull lower-bound reduction
```

Common use:

- missing-at-random mean response functionals;
- expected conditional covariance or causal nuisance-product functionals;
- nonlinear functionals where paired perturbations create the separation.

Key warning:

- Track error rate versus squared-risk rate. Semiparametric papers may state
  the root-MSE rate, while the registry usually records squared risk.

## 8. Bayes and least favorable priors

Use when a prior gives a sharp or clean minimax lower bound.

Checklist:

```text
choose prior supported in Theta or asymptotically inside Theta
compute or lower bound Bayes risk
use minimax risk >= Bayes risk
compare with an estimator
```

Common use:

- Gaussian mean;
- Pinsker theorem;
- local asymptotic minimax theory;
- sharp constants.

## 9. Modulus and constrained risk

Use for functionals or nonregular targets where packing the full object is not
the right geometry.

Checklist:

```text
define modulus over statistically close parameters
maximize target separation under distance constraint
translate modulus into lower bound
match with bias-corrected or regularized estimator if possible
```

Common use:

- point evaluation;
- quadratic or nonlinear functionals;
- irregular semiparametric targets;
- boundary problems.

## 10. Fixed-design adjustment

For fixed design observations, do not write `n KL(P_0, P_1)` blindly. Use:

```text
sum_i KL(P_{0,i}, P_{1,i})
```

Then check whether the design geometry lets this sum match the random-design
integral. Sobolev fixed-grid problems can change regime when point evaluation
is not continuous.
