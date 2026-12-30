# Constructing upper bounds

Use only observed data and permitted tuning information. Bound expected
loss uniformly over the target and nuisance classes.

## Simple competitors

- For conditional moments take expectations **before** smoothing. Subtract
  known noise terms, check weight integrability and the needed moments.
  Compare the target measure with the sampling law. See [003](../examples/problem_003/solution.md).
- For missing data try inverse weighting with known probabilities.
  For unknown nuisances try a split-sample pilot and influence-function
  correction. Given training, bound variance by the score's second moment
  divided by validation size for iid validation data. Derive the drift:
  orthogonality may leave a **product** of nuisance errors. Average the
  MSE bound over training. Check positivity, clipping bias and
  [higher-order corrections](../knowledge/topics/semiparametric.md).
  For rank above sample size with an unknown weight, try a [low/high
  block inverse](../knowledge/topics/semiparametric.md#upper-conditions)
  and the [projection-chain variance lemma](../knowledge/topics/semiparametric.md#projection-chain-variance-lemma).
  Use independent folds within each chain and count only the first link
  between each pair of successive centered vertices.
- Compare a constant predictor, known-support oracle and full-dimensional
  estimate. Only feasible competitors give upper bounds, even at boundaries.
- For linear targets, fit the target by the expectation of a statistic.
  A large inverse can inflate variance: allow residual bias. In finite
  [mixture models](construction.md#from-failed-moment-equations-to-indistinguishable-laws)
  control the score range; in a [Gaussian shift](construction.md#from-residual-bias-to-a-hard-pair)
  a hard direction can determine the estimator itself.

## Check the estimator

Before bounding a remainder, check the terms the rule must reproduce or
cancel. A basis check proves $\sum_i w_i E_p Y_i=T(p)$ on the span
when both sides are linear in $p$. Fixed weights alone do not ensure
this. Include nuisance directions. For nonlinear dependence check the
full bias, including interactions:
if $E_\theta Y=\theta_1+\theta_2+\theta_1\theta_2$, using $Y$ for
$\theta_1+\theta_2$ passes both axis checks but fails at $(1,1)$.
For random weights take expectations of products; for nonlinear rules
use $E[g(Y)]$, not $g(EY)$. Bound residual bias or repair the rule
and recompute variance.

**Overlapping averages.** At $x=\pm h,\pm 2h$ ($h>0$) observe independent
readings with means $f(x)$ and variance $\sigma^2$. Estimate $f(0)$ by
$aA+bB$, averaging the inner pair in $A$ and **all four** in $B$.
On $1,x,x^2$ their expectations are $(1,0,h^2)$ and $(1,0,5h^2/2)$.
Mistaking $B$ for the outer average gives $(4/3,-1/3)$, leaving bias
$h^2/2$ on $x^2$. Solving $a+b=1$, $a+5b/2=0$ gives $(5/3,-2/3)$.
Each inner reading gets weight $2/3$, each outer $-1/6$, so variance
is $17\sigma^2/18$. Treating the averages as independent misses covariance.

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

**Work backward from a gap.** Suppose the MSE bound is
$C(k^{-p}+k^q/N+v)$ with fixed $C,p,q>0$ and $N>0,v\ge0$ independent of $k$.
To certify order at most $r>0$ this expression needs $v\lesssim r$ and
an allowed integer $r^{-1/p}\lesssim k\lesssim (Nr)^{1/q}$.
For a pair statistic with $q=1,N=n^2$, a rank cap $k\le n$ blocks
this proof at $r=o(n^{-p})$. Is the cap intrinsic, or needed only to
invert an empirical Gram matrix? A known projection kernel can avoid
that inversion. An empty interval refutes the tuning argument, not
the rate. Check the first-order variance even after removing the cap.

For $n\ge2$ iid observations, average a square-integrable symmetric kernel
$K$ equally over all unordered pairs. With $X,Y$ independent copies, let
$\theta=EK(X,Y)$,
$g(x)=E[K(x,Y)]-\theta$ and $D=K-\theta-g(x)-g(y)$.
Conditioning kills cross terms. The variance of the pair average is
$4E g^2/n+2E D^2/[n(n-1)]$. For a projected product balance approximation
under the actual weight against the rank-dependent degenerate term.
A noisy square is not two independent replicates. See [testing examples](../knowledge/topics/testing.md).

For dependence, unequal weights or nonidentical laws rederive the covariance
sum. Condition only on information that preserves the needed cancellations.
Even independent fair signs $X,Y$ remain marginally fair given $XY=1$,
but $E[(X+Y)^2\mid XY=1]=4$, not 2. With adaptive data, try conditioning
on the past rather than on future summaries.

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
