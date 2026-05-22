# Tsybakov lower-bound and minimax theorem cards

This file summarizes reusable lower-bound and minimax theorem cards associated
with Tsybakov's nonparametric estimation text. Use these cards as quick theorem
anchors and proof-method reminders. They are not a replacement for checking the
exact hypotheses in the cited book when precision is needed.

## Card 1: General reduction to testing

Source: chapter 2, Sections 2.1-2.2.

Use when:

- proving any minimax lower bound;
- reducing estimation risk to testing error over a finite subset.

Recipe:

1. Choose hypotheses `theta_0, ..., theta_M` inside `Theta`.
2. Ensure they are separated under the loss metric.
3. Bound the minimax or average probability of testing error.
4. Convert testing difficulty into risk lower bound.

Checks:

- The hypotheses must belong to the parameter class.
- Separation must be under the same loss used in the risk.
- Distributional closeness must account for sample size.

## Card 2: Le Cam two-point method

Source: chapter 2, Sections 2.3-2.4.

Use when:

- two carefully chosen parameters already give the correct rate;
- the target is scalar or local;
- the lower bound follows from balancing parameter separation and distributional
  closeness.

Ledger:

```text
theta_0, theta_1 in Theta
d(theta_0, theta_1) >= separation
TV/Hellinger/KL(P_0^n, P_1^n) bounded away from full separation
Risk >= constant * separation^loss_power
```

Common trap:

- KL for iid samples is multiplied by `n`.

## Card 3: Distance inequalities

Source: chapter 2, Section 2.4.

Main objects:

- total variation;
- Hellinger distance;
- Kullback-Leibler divergence;
- Pinsker-type inequalities.

Use when:

- converting KL or Hellinger control into testing lower bounds;
- checking that two hypotheses are statistically hard to distinguish.

Common trap:

- A large parameter separation is useless if the corresponding distributions are
  also easy to distinguish.

## Card 4: Many-hypotheses lower bounds

Source: chapter 2, Section 2.6.

Use when:

- the minimax rate depends on metric entropy or effective dimension;
- two points are too weak;
- nonparametric or high-dimensional packing is needed.

Recipe:

1. Build a finite packing in the parameter class.
2. Lower bound pairwise loss separation.
3. Upper bound average KL or another divergence.
4. Apply a many-hypothesis testing inequality.

Examples:

- Holder/Sobolev function classes;
- sparse vectors;
- low-rank matrices.

## Card 5: Fano's lemma

Source: chapter 2, Section 2.7.1.

Use when:

- you can construct many separated hypotheses;
- average KL is small relative to log packing size.

Ledger:

```text
Packing size: M + 1
Separation: delta
Average KL: <= alpha log(M)
Conclusion: risk >= c delta^loss_power
```

Good for:

- global nonparametric estimation;
- sparse high-dimensional estimation;
- low-rank matrix estimation;
- testing lower bounds.

Common trap:

- The packing must live inside the parameter class after scaling.

## Card 6: Assouad's lemma

Source: chapter 2, Section 2.7.2.

Use when:

- the construction has a hypercube structure `{0,1}^m`;
- the loss decomposes over coordinates or local bumps;
- coordinate-wise testing yields the correct rate.

Ledger:

```text
omega in {0,1}^m
theta_omega in Theta
loss separates by Hamming distance
neighboring distributions are close
Risk >= m * per-coordinate separation * testing difficulty
```

Good for:

- nonparametric bump constructions;
- sparse normal means;
- product-structured lower bounds.

Limitation:

- Less natural for losses that do not decompose or for sup-norm indicator-style
  testing without extra work.

## Card 7: van Trees inequality

Source: chapter 2, Section 2.7.3.

Use when:

- a continuous parametric subfamily is easier than a finite packing;
- squared loss is used;
- Fisher information can be computed;
- sharp or clean constants may matter.

Recipe:

1. Embed a one-dimensional parametric family `theta_t` inside `Theta`.
2. Put a prior density on `t`.
3. Apply van Trees to the Bayes risk.
4. Convert Bayes lower bound to minimax lower bound.

Common trap:

- The parametric path must stay inside the original parameter class.

## Card 8: Two fuzzy hypotheses

Source: chapter 2, Section 2.7.4.

Use when:

- estimating functionals;
- nonparametric testing;
- point hypotheses are too simple to capture the hard alternatives.

Idea:

Use two priors over subsets of the parameter class rather than two fixed
parameters. Show that the induced mixture distributions are close while the
target functional is separated.

Good for:

- quadratic functionals;
- detection problems;
- irregular functionals.

## Card 9: Quadratic functional lower bounds

Source: chapter 2, Section 2.7.5.

Use when:

- the target is nonlinear, such as `int f^2`;
- full-function estimation rates may not be sharp for the functional.

Method:

- often requires fuzzy hypotheses or chi-square control between mixture
  distributions.

Warning:

- Functional estimation can have elbow phenomena. Do not copy the global L2
  function-estimation rate without checking.

## Card 10: Pinsker theorem

Source: chapter 3, Sections 3.1 and 3.3.

Use when:

- Gaussian white-noise or Gaussian sequence model;
- Sobolev ellipsoid;
- squared L2 risk;
- sharp asymptotic minimax constant matters.

Canonical rate:

```text
epsilon^{4 beta / (2 beta + 1)}
```

when the noise level is `epsilon`, or

```text
n^{-2 beta / (2 beta + 1)}
```

when `epsilon^2 = 1/n`.

Upper bound:

- Pinsker shrinkage estimator or simplified Pinsker estimator.

Lower bound:

- Bayes prior over a finite-dimensional least favorable sequence.

Warning:

- The sharp Pinsker constant is tied to the exact sequence/ellipsoid model.

## Card 11: Linear minimax lemma

Source: chapter 3, Section 3.2.

Use when:

- minimizing risk among linear estimators in a Gaussian sequence model;
- deriving Pinsker weights over ellipsoids.

Key idea:

The minimax linear estimator has shrinkage weights balancing squared bias and
variance over the ellipsoid.

Warning:

- Linear minimax optimality is not automatically full minimax optimality unless
  a theorem such as Pinsker's bridges the gap.

## Card 12: Minimax adaptivity

Source: chapter 3, Section 3.7.

Use when:

- smoothness or ellipsoid radius is unknown;
- the question asks whether a single estimator adapts over a family of classes;
- exact minimax adaptivity is requested.

Distinctions:

- ordinary minimax adaptivity: achieves the rate over each class;
- exact minimax adaptivity: achieves the sharp asymptotic constant over each
  class.

Warning:

- Adaptation may or may not cost log factors depending on model, loss, and class
  family. Do not assume free adaptation outside the theorem's setting.
