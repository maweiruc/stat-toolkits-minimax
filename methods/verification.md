# Adversarial checks

## Review a proof

Reconstruct the claim from the question. Recompute the decisive inequality
on each side in scope: [estimator identities](upper.md#check-the-estimator),
feasibility and uniform risk; alternative membership, target separation
and information cost. Check [cited hypotheses](literature.md).
Compare where a lemma is **stated**, **proved** and **used**. Narrow an
overstatement if the proof covers every use. Otherwise reopen the affected
bound, including endpoints and sequences of varying parameters.

Lead with the most consequential defect. Explain the first unsupported
step and its consequences. A broken proof does not refute a rate.
Counterexamples must satisfy the original assumptions. Report surviving
bounds, the smallest repair or missing lemma, and unchecked steps.
Do not silently replace the proof.

## Resume a proof

Use notes as pointers, not evidence. Rederive the decisive step under
the current law even if notes and draft agree. Test a boundary or adverse
sequence. Never combine bounds across hypothetical branches.

Trace changes to dependent claims. Withdraw unsupported conclusions,
keep valid bounds and attack the first missing inequality. After repair,
[recheck the conclusion](#stress-the-claim). Distinguish proof changes
from rate changes. If stuck, give the best bounds and missing lemma.
Update the checkpoint and flag stale exports.

**Example.** In [002](../examples/problem_002/solution.md) replace sparse
isometry by column normalization alone. The projection argument still
bounds in-sample prediction risk. The parameter upper bound loses its
curvature guarantee. Two identical columns already give infinite parameter
risk; with **all** columns identical, normalized prediction risk is
$\sigma^2/n$. For another design, check both prediction separation and
KL to zero for the support code before reusing its lower bound.

## Locate the gap

| Symptom | Calculation to try |
| --- | --- |
| $L_n>U_n$ | Align constants, experiment, loss and ranges. Evaluate the proposed estimator on the lower submodel. Stop certification until reconciled. |
| Different powers | At $L_n$, [solve the tuning inequalities](upper.md#approximation-and-variance); at $U_n$, [price the required separation](lower.md#invisible-directions-and-two-points). Identify the first failing term, not just the ratio. |
| Extra logarithm | Check the union bound: identical scores cost no log. Distinguish [sup-norm packing](../knowledge/topics/estimation.md#pointwise-and-uniform-regression), [estimating a maximum](lower.md#composite-alternatives) and [sums across scales](construction.md#when-a-single-scale-misses-a-logarithm). |
| Boundary mismatch | Check clipping and feasible cutoffs on both sides. If zero is an allowed estimate of a target in $[-B,B]$, its MSE is at most $B^2$. |
| Different assumptions | Check [transfer direction](reduction.md). Remove oracle information from the estimator or fit the submodel inside the narrower class; otherwise report separate statements. |

## Attack the observation law

For finite-dimensional Gaussian shifts with common covariance $\Sigma$, project the
mean difference $d$ onto the null space **before** using a pseudoinverse.
A nonzero projection gives different deterministic observations, TV one
and infinite KL. Otherwise diagonalizing on the positive eigenspace gives
KL $d^\top\Sigma^+d/2$. For $\Sigma=\mathrm{diag}(1,0)$ and
$d=(0,\epsilon)$, $\epsilon\ne0$, the quadratic form alone gives zero.

For iid mixtures of two **fixed** components, check that both weights
$p_\pm=1/2\pm t$, $t=1/(8\sqrt n)$ are admissible. Reveal the
independent Bernoulli labels. Conditional laws given the labels
are unchanged, so the joint KL is
$2nt\log[(1+2t)/(1-2t)]\le8nt^2/(1-2t)\le1/6$.
Hiding labels cannot increase KL. If the original target gap is at
least $c t$, this gives an MSE lower bound of order $1/n$. The label
average need not be observable; no upper bound transfers automatically.
This route is unavailable for a class restricted to deterministic shifts.

## Stress the claim

Substitute tuning into the **original** risk and information bounds.
Recombine all terms: a corrected term may not dominate. Rebuild the
summary and special cases from the final proof, including thresholds,
logs and scope. After moving or replacing steps, follow each affected
reference to its new target. Prefer "the variance bound" to "the first
inequality" when the order can change.

Before rewriting a rate, prove both inequalities up to uniform constants
on each branch. Test below, at and above transitions. In [003 B](../examples/problem_003/solution.md#b-a-fixed-grid-changes-identifiability)
with $n=N^d$ and $\int w>0$, the integral MSE has order
$n^{-1}\vee N^{-2\beta}=1/(n\wedge N^{2\beta})$. Replacing the minimum
by a sum understates this by a factor $1+N^{|d-2\beta|}$: harmless at
$2\beta=d$, unbounded for fixed $2\beta\ne d$.

- For squared loss RMSE is the square root of MSE. Neither expected absolute
  error nor a probability bound can simply be squared. Example:
  $Z_n=n$ with probability $1/n$ and zero otherwise has $n Z_n\to0$
  in probability but $E Z_n^2=n$. Require a uniform moment estimate,
  tail integration or a bounded-loss argument with failure cost.
- Change one assumption: iid versus fixed grid, integral versus sample
  average, known versus estimated propensity, zero weights, repeated
  columns, bounded versus unbounded signals, iid contamination versus
  a deterministic outlier budget. Recheck both membership and target
  separation. For example, [a fourth-moment cap](../examples/problem_003/solution.md#why-the-fourth-moment-bound-matters)
  can exclude the noise laws needed for the converse.
- Vary any remaining parameters. In [002](../examples/problem_002/solution.md)
  with $X=\sqrt n I_n$ and $p=n$, the order is
  $\sigma^2 s\log(en/s)/n$, not uniformly $\sigma^2 s/n$:
  $s=n$ removes the log cost but $s=1$ does not.
- For tests specify both errors or their sum, the norm and whether the radius
  is squared. For regret specify horizon, information and comparator.
  For classification specify excess loss, margin and marginal support.
  For support recovery specify signals and set loss. For matrices distinguish
  spectral, normalized Frobenius and unnormalized errors.
