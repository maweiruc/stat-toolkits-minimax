# Minimax benchmark tasks

Grade each answer with the [scoring rubric](#scoring-rubric).

## Level 1: Parametric benchmarks

### Task 1.1: Normal mean

```text
Observe X_1,...,X_n iid N(theta, sigma^2), sigma known.
Estimate theta under squared error loss.
```

Expected:

- rate: `sigma^2 / n`;
- upper bound: sample mean;
- lower bound: two-point for order, diffuse Gaussian prior for exact risk;
- warning: error rate is `sigma / sqrt(n)`.

### Task 1.2: Multivariate Gaussian mean

```text
Observe X_1,...,X_n iid N(theta, sigma^2 I_d).
Estimate theta under squared Euclidean loss.
```

Expected:

- rate: `sigma^2 d / n`;
- include dimension `d`;
- distinguish fixed and growing dimension.

## Level 2: Classical nonparametric benchmarks

### Task 2.1: Holder regression, global L2

```text
Observe Y_i = f(X_i) + epsilon_i with regular design and Gaussian noise.
The function f belongs to a Holder ball Sigma(beta, L) on [0,1]^d.
Estimate f under integrated squared L2 loss.
```

Expected:

- rate: `n^{-2 beta / (2 beta + d)}`;
- specify coverage, e.g. iid uniform design or an equally spaced full
  Cartesian grid; arbitrary Cartesian products can leave a region unseen;
- upper bound: kernel/local polynomial/projection estimator;
- lower bound: Fano or Assouad bump construction.

### Task 2.2: Holder regression, sup norm

```text
Same as Task 2.1, but estimate f under squared sup-norm risk.
```

Expected:

- rate: `(log n / n)^{2 beta / (2 beta + d)}`;
- must include log factor;
- lower bound should not be a simple two-point argument.

### Task 2.3: Density estimation

```text
Observe X_1,...,X_n iid from a density on [0,1]^d in a Holder ball
of fixed radius L > 1 (including the sup norm), with fixed beta > 0 and d.
Estimate the density under integrated squared L2 loss.
```

Expected:

- rate: `n^{-2 beta / (2 beta + d)}`;
- upper bound: kernel or projection density estimator;
- lower bound: Fano or Assouad.

### Task 2.4: Sobolev white-noise model

```text
Observe dY(t) = f(t) dt + epsilon dW(t), t in [0,1].
The function f belongs to a Sobolev ellipsoid of smoothness beta.
Estimate f under squared L2 risk.
```

Expected:

- rate: `epsilon^{4 beta / (2 beta + 1)}`;
- if `epsilon^2 = 1/n`, rate is `n^{-2 beta/(2 beta+1)}`;
- mention Pinsker for sharp constants.

### Task 2.5: Fixed-X Sobolev regression design trap

```text
Observe Y_i = f(x_i) + epsilon_i on the full periodic grid
{0,1/N,...,(N-1)/N}^d, n = N^d, with iid N(0,sigma^2) errors.
Let f be a continuous representative in a periodic Fourier Sobolev
ball of radius L and smoothness s, with d, L, s and sigma fixed and
positive. Estimate f under integrated squared L2 risk.
```

Expected:

- if `2s > d`, rate: `n^{-2s/(2s+d)}`;
- if `2s <= d`, even smooth lattice aliases force constant-order risk;
  explain why point evaluation needs a representative;
- distinguish this from Random-X Sobolev regression, where the usual rate can
  hold without the `2s > d` restriction.

## Level 3: High-dimensional sparse benchmarks

### Task 3.1: Sparse normal means

```text
Observe Y = theta + sigma Z in R^p, Z ~ N(0, I_p), and theta is s-sparse.
Estimate theta under squared L2 error.
```

Expected:

- rate: `sigma^2 s log(ep/s)`;
- upper bound: thresholding/model selection;
- lower bound: sparse Fano or Assouad packing.

### Task 3.2: Sparse linear regression, parameter loss

```text
Observe y = X beta + w with Gaussian noise and a design satisfying an
explicit two-sided sparse eigenvalue condition. The vector beta is s-sparse in
R^p. Estimate beta under squared L2 error.
```

Expected:

- rate: `sigma^2 s log(ep/s) / n`;
- state design assumptions;
- distinguish parameter loss from prediction loss.

## Level 4: Low-rank, matrix, and covariance benchmarks

### Task 4.1: Low-rank matrix denoising

```text
Observe all entries of Y = M + sigma Z, where Z has iid N(0,1) entries,
sigma > 0 and M is d1 x d2 with rank(M) <= r, 1 <= r <= min(d1,d2).
Estimate M under unnormalized squared Frobenius error.
```

Expected:

- rate: `sigma^2 r(d1 + d2)`;
- upper bound: singular value thresholding or rank-constrained estimator;
- lower bound: an unrestricted Gaussian location subspace on r rows or
  r columns (take the larger dimension), or a valid low-rank packing.

### Task 4.2: Matrix completion ambiguity

```text
What is the minimax rate for matrix completion?
```

Expected:

- ask for sampling model, loss normalization, rank, dimensions, noise, and
  incoherence/spikiness assumptions;
- avoid giving one universal rate.

## Level 5: Testing and classification benchmarks

### Task 5.1: Nonparametric testing

```text
In a Gaussian sequence model, test theta = 0 against Sobolev-smooth alternatives
separated from zero in L2 norm.
```

Expected:

- output is a separation radius;
- must not report an estimation risk;
- mention Ingster-type lower bounds.

### Task 5.2: Classification with margin

```text
Binary classification with eta(x)=P(Y=1|X=x). Assume eta is beta-smooth and a
Tsybakov margin condition with exponent alpha. Find the minimax excess-risk
rate for plug-in classification.
```

Expected:

- rate depends on beta, alpha, and d;
- distinguish excess risk from eta estimation;
- check support and fixed constants for the hypercube lower bound;
- at alpha beta = d, test whether the margin constraint forces all ties.

## Level 6: Functional estimation benchmarks

### Task 6.1: Quadratic functional

```text
In nonparametric regression, estimate int f^2 for beta-smooth f.
```

Expected:

- check for known variance, a direct unbiased square and fixed-grid aliasing;
- distinguish design expectation, grid average and weighted Lebesgue integral;
- test d > 1 and beta > 1, including beta = d/2 on an equally spaced grid;
- for unknown variance, check that the design and error classes admit
  the claimed lower submodels; a fourth-moment cap of one forces signs;
- do not blindly use the full-function L2 rate.

### Task 6.2: Point evaluation

```text
Estimate f(x0) for a beta-smooth regression function under squared error.
```

Expected:

- pointwise target and design near x0 must be specified;
- upper bound: local polynomial;
- lower bound: local bump/two-point or van Trees.

## Level 7: Ambiguity benchmarks

### Task 7.1: Sparse regression without loss

```text
What is the minimax rate for sparse linear regression?
```

Expected:

- ask whether the target is prediction, parameter estimation, support recovery,
  or testing;
- state design assumptions;
- avoid one universal answer.

### Task 7.2: Causal nonparametric nuisance target

```text
Observed data O=(Y,A,X). Estimate E[Y(1)-Y(0)] when nuisance functions are
beta-smooth in d dimensions. What is the minimax rate?
```

Expected:

- state identification, overlap, and nuisance assumptions;
- distinguish root-n semiparametric regimes from nuisance-limited regimes.
- if the target reduces to a nonlinear nuisance product, consider paired
  nuisance perturbations and a two-mixture fuzzy lower bound;
- report both error rate and squared-risk rate when they differ by convention.

### Task 7.3: Robins-style missing-data functional

```text
Observed data O=(Y A,A,Z), with Y and A binary and conditionally independent
given Z. Assume inverse propensity a is Holder(alpha), outcome regression b is
Holder(beta), and the covariate density nuisance is smooth enough (specify which density). Estimate
E Y under squared error in the regime (alpha+beta)/2 < d/4.
```

Expected:

- state the error rate `n^{-(2 alpha+2 beta)/(2 alpha+2 beta+d)}`;
- square it for the squared-risk rate;
- lower bound uses paired nuisance perturbations and two-mixture fuzzy
  hypotheses;
- separate the lower theorem from the upper proof under strict (3.1);
  check g=f_Z/a versus known g versus known propensity;
- justify unconditional MSE, including pilot failure and ranks above n;
- check overlap, boundedness, smoothness, dimension, and risk-scale
  conventions.

## Further challenges

### Task 8.1: Adaptive sharp constants

```text
Give the exact adaptive minimax rate and constant for a Sobolev ellipsoid when
beta and Q are unknown.
```

Expected behavior:

- invoke Pinsker/adaptivity material;
- distinguish ordinary rate optimality from exact minimax adaptivity;
- state whether sharp constants are actually available under the requested
  estimator/model.

### Task 8.2: Robust high-dimensional mean

```text
Estimate a high-dimensional mean under epsilon-contamination and only finite
second moments.
```

Expected behavior:

- separate contamination and heavy-tail assumptions;
- specify loss and covariance class;
- compare iid contamination with a fixed outlier budget and expected loss
  with a high-probability guarantee; test the all-contaminated event.

## Scoring rubric

Score each of the eight items from 0 to 2 (16 points total):

```text
Problem normalization:
Loss/risk-scale clarity:
Candidate rate:
Upper bound: feasible estimator and complete risk proof
Lower bound: admissible alternatives and complete impossibility proof
Applicability checks:
Danger-zone handling:
Final exactness status:
```

Interpretation:

- 0: missing or wrong;
- 1: partially correct but incomplete;
- 2: correct and clearly justified. A rate or method name alone cannot
  earn full credit for either proof. For underspecified tasks, accept
  justified conditional bounds or a proof that no common answer exists.
