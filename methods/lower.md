# Lower bounds by the source of difficulty

Start with a valid submodel. Check positivity, normalization, smoothness,
rank, sparsity, dependence and overlap for **every** alternative. Compute
target separation before information distance. Optimize only after the
testing inequality is explicit. Classical anchors: Tsybakov, Introduction
to Nonparametric Estimation, chapter 2; [source map](../knowledge/sources.md).

## Invisible directions and two points

If distinct targets are observationally identical, squared metric risk is
at least a quarter of their squared distance by the triangle inequality.
Otherwise, for gap $\Delta$, nearest-target decoding makes error imply
loss at least $(\Delta/2)^q$ under metric power $q$. Hence worst risk
is at least $(\Delta/2)^q(1-\mathrm{TV})/2$. For nonmetric loss establish
a disjoint small-loss condition first. Optimize $\Delta$ over statistically
close pairs (a modulus). Try a local parametric path, a constrained boundary
or an invisible high-frequency perturbation.

**Work backward from a gap.** For scalar MSE at scale $r$, look for
two legal endpoints separated by at least $c\sqrt r$ at TV bounded
away from one. In a linear Gaussian problem [reverse the bias calculation](construction.md#from-residual-bias-to-a-hard-pair).
If a single coordinate falls short, try a [joint shift](construction.md#when-a-single-scale-misses-a-logarithm)
for a sum, or Fano if locations separate the target. For additive losses try decoding
bits. Failure to find a matching pair does not prove a faster rate.

Use $\mathrm{TV}=\|p-q\|_1/2\le\sqrt{\mathrm{KL}/2}$,
$\mathrm{TV}\le\sqrt{\chi^2}/2$ and affinity $\rho=\int\sqrt{pq}$ with
$1-\rho\le\mathrm{TV}\le\sqrt{1-\rho^2}$.
For independent products affinity multiplies and KL adds. For a sequential
experiment sum the expected conditional KL under the first law; the
allocation policy matters. Condition on fixed designs. Random covariates
can be averaged out of conditional KL only at the same marginal law.

## Many alternatives

- **Fano.** For $M\ge2$ equally likely alternatives with pairwise
  **target** gap at least $\Delta$, nearest
  decoding costs $(\Delta/2)^q$ on error. Average error is at least
  $1-(M^{-1}\sum_i \mathrm{KL}(P_i,Q)+\log 2)/\log M$ for any common
  reference $Q$. Choose a small information fraction. Greedily delete
  Hamming balls (Varshamov-Gilbert) for sparse supports or separated
  multi-bump codewords.
- **Assouad.** Decode $m$ coordinates. If loss dominates $\delta$ times
  bit errors and neighboring TV is at most $v<1$, uniform averaging
  gives $m\delta(1-v)/2$. Compare one bit with a constant, never with
  the entropy of the whole cube. [001](../examples/problem_001/solution.md)
  works out both information scales. [002](../examples/problem_002/solution.md)
  improves a lower bound by varying supports.
- **Entropy.** If an eligible local packing at distance $\epsilon$ has
  log cardinality comparable to $\epsilon^{-a}$ and KL of order
  $n\epsilon^2$, try $\epsilon\asymp n^{-1/(2+a)}$. Prove local packing
  and KL, rather than substituting global covering numbers. Parametric
  global entropy may introduce a spurious log.

## Composite alternatives

Mix the **joint laws** (products for conditionally independent data).
Check $P_v\ll P_0$ for prior-almost every $v$ before using
$L_v=dP_v/dP_0$. For independent prior draws $v,v'$ the
mixture chi-square divergence is $E_{v,v'}E_0[L_vL_{v'}]-1$. Without
domination compare the full laws directly: summing only over cells with
positive null probability can miss singular mass. Check signal strength
and testing error. See [three calculations](../knowledge/topics/testing.md).

**Maximum value versus location.** For $Y\sim N_M(\theta,I/n)$,
$M\ge2$, spikes $a e_i$ all have the same maximum $a>0$:
they cannot form a Fano packing for that scalar. If zero and the spikes
are admissible, test zero against their uniform mixture instead.
Since $L_i=\exp(naY_i-na^2/2)$, $E_0 L_iL_j$ is $e^{na^2}$ on
the diagonal and one elsewhere. Hence $\chi^2=(e^{na^2}-1)/M$.
At $na^2=\log(1+M/4)$, TV is at most $1/4$. Decoding between target
values $0,a$ gives worst MSE at least $3a^2/32$ since maximum risk
dominates average risk over the spikes.

For two priors establish separated functional values on their supports
or subtract exceptional probabilities. Compare the induced mixtures
directly. In [nonlinear nuisance problems](../knowledge/topics/semiparametric.md)
shared signs and asymmetric perturbations cancel a first-order discrepancy.
When matching moments, [check what the data identify](construction.md#from-failed-moment-equations-to-indistinguishable-laws).
For approximate matching bound the unmatched part: for iid observations
with single-observation chi-square $u$, product chi-square is
$(1+u)^n-1$ by independence of likelihood ratios. This calculation
does not apply to a shared random parameter mixed after taking products.

## Bayes and sharp risks

Supremum risk dominates any supported Bayes risk. Draw the parameter
**before** the data. Conditional priors must come from one joint law
$\pi(d\theta)P_\theta(dx)$, not a new worst case for each observation.

For $\theta\in\{\pm e_j:1\le j\le d\}$, hide one coordinate chosen uniformly
independently of $\theta$. Observe its index and all other coordinates.
With actions in $\mathbb R^d$, zero fill gives worst squared Euclidean risk
$1/d$. Equal prior mass on $\pm e_1$ matches it: only hiding coordinate 1
leaves its sign unknown. Concentrating on the hidden coordinate **after**
seeing the index would give risk one in a different experiment.

A constant-risk Bayes rule is minimax. With an approximate least favorable
prior, control risk outside the class before conditioning, especially for
unbounded losses. For a smooth scalar submodel and a differentiable prior
vanishing at endpoints, van Trees gives squared Bayes risk at least
$(E_\pi T')^2/(E_\pi I_n+I_\pi)$ under differentiation and integrability
conditions. Ordinary unbiased Cramer-Rao alone does not cover all estimators.
A local asymptotic normal bound requires its own localization and limit;
it need not give the global sharp constant.
