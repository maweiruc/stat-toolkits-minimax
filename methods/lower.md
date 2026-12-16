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

Use $\mathrm{TV}=\|p-q\|_1/2\le\sqrt{\mathrm{KL}/2}$,
$\mathrm{TV}\le\sqrt{\chi^2}/2$ and affinity $\rho=\int\sqrt{pq}$ with
$1-\rho\le\mathrm{TV}\le\sqrt{1-\rho^2}$.
For independent products affinity multiplies and KL adds. For a sequential
experiment sum the expected conditional KL under the first law; the
allocation policy matters. Condition on fixed designs. Random covariates
can be averaged out of conditional KL only at the same marginal law.

## Many alternatives

- **Fano.** For $M$ equally likely alternatives with gap $\Delta$, nearest
  decoding costs $(\Delta/2)^q$ on error. Average error is at least
  $1-(M^{-1}\sum_i \mathrm{KL}(P_i,Q)+\log 2)/\log M$ for any common
  reference $Q$. Choose a small information fraction. Greedily delete
  Hamming balls (Varshamov-Gilbert) for sparse supports or separated
  multi-bump codewords. For maxima try moving one spike among many sites.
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

For one prior mix the **product laws**. With likelihood ratios $L_v$
against a null, use $E_{v,v'}E_0[L_vL_{v'}]-1$ for chi-square divergence
of the mixture. Ensure the prior has the required signal strength and
choose constants to force the desired testing error. See [three calculations](../knowledge/topics/testing.md).
For two priors establish separated functional values on their supports
or subtract exceptional probabilities. Compare the induced mixtures
directly. In [nonlinear nuisance problems](../knowledge/topics/semiparametric.md)
shared signs and asymmetric perturbations cancel a first-order discrepancy.

## Bayes and sharp risks

Supremum risk dominates any supported Bayes risk. A constant-risk Bayes
rule is minimax. With an approximate least favorable prior, control risk
outside the class before conditioning, especially for unbounded losses.
For a smooth scalar submodel and a differentiable prior vanishing at
endpoints, van Trees gives squared Bayes risk at least
$(E_\pi T')^2/(E_\pi I_n+I_\pi)$ under differentiation and integrability
conditions. Ordinary unbiased Cramer-Rao alone does not cover all estimators.
A local asymptotic normal bound requires its own localization and limit;
it need not give the global sharp constant.
