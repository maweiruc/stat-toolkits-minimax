# Constructing upper bounds

Start with an estimator measurable from the actual observations. Specify
whether tuning can use class parameters. Control expected loss uniformly
over all nuisance parameters as well as the target.

## Simple competitors

- For conditional moments take expectations **before** smoothing. Subtract
  known noise terms, check weight integrability and the needed moments.
  Compare the target measure with the sampling law. See [003](../examples/problem_003/solution.md).
- For missing observations use inverse probabilities only when available.
  For unknown nuisances consider a sample-split pilot plus an empirical
  influence-function correction. Conditional on training, bound the centered
  term by its second moment over validation size and bound the remaining
  drift. For an orthogonal score this may be a **product** of nuisance
  errors. Prove that identity and integrate the product bound over training.
  Check positivity, clipping bias and whether a higher-order correction
  changes the leading remainder. See [paired nuisances](../knowledge/topics/semiparametric.md).
  For rank above sample size with an unknown weight, try a [low/high
  block inverse](../knowledge/topics/semiparametric.md#upper-conditions)
  and the [projection-chain variance lemma](../knowledge/topics/semiparametric.md#projection-chain-variance-lemma).
  Use independent folds within each chain and count only the first link
  between each pair of successive centered vertices.
- Compare a constant predictor, known-support oracle and full-dimensional
  estimate. Only feasible competitors give upper bounds, even at boundaries.

## Approximation and variance

Local polynomial or projection estimators for smooth regression need
boundary control, stable Gram matrices and a distinction between empirical
and population loss. For derivative order $r<\beta$, differentiation can
cost $h^{-r}$ in both bias and standard deviation. Derive the balance
$h^{2(\beta-r)}$ versus $1/(nh^{d+2r})$ in the actual model.
For inverse sequences with singular values $\lambda_j$, truncated inversion
with independent noise of variance $1/n$ per coordinate has total variance
$n^{-1}\sum_{j\le m}\lambda_j^{-2}$.
Compare polynomial and exponential decay before optimizing the cutoff.

For $n\ge2$ iid observations, average a square-integrable symmetric kernel
$K$ equally over all unordered pairs. With $X,Y$ independent copies, let
$\theta=EK(X,Y)$,
$g(x)=E[K(x,Y)]-\theta$ and $D=K-\theta-g(x)-g(y)$.
Conditioning kills cross terms. The variance of the pair average is
$4E g^2/n+2E D^2/[n(n-1)]$. For dependence, unequal
weights or nonidentical laws rederive the covariance sum. A projected
product may trade approximation bias against a rank-dependent degenerate
term. Verify the approximation
for the actual weight. Do not treat an observed noisy square as two
independent replicates. [Testing examples](../knowledge/topics/testing.md)
use centered kernels and control both types of error.

## Structured and adaptive problems

- For sparse models, compare thresholding, constrained least squares and
  penalized estimators. Control the maximum over supports in expectation,
  or derive the basic inequality, score event, cone and curvature and
  integrate tails. A $\log p$ bound need not give $\log(ep/s)$ uniformly.
  For weak sparsity, also account for the discarded tail.
- For low rank, use spectral concentration and a rank bound or a nuclear
  norm cone. With missing entries show curvature on the relevant class.
  Track normalization and the probability of unobserved directions.
- For adaptive selection compare a grid of feasible bandwidths or penalties
  with a simultaneous oracle inequality. Track selection cost and prove
  it necessary separately. An oracle choice proves only a nonadaptive bound.
- For likelihood sieves bound metric approximation and testing error
  uniformly over the sieve. A formal entropy balance alone cannot control
  KL approximation or likelihood tails.
