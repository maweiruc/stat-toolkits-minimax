# Wasserman minimax method cards

These cards summarize reusable lower-bound, testing, entropy, and
Bayes/minimax ideas associated with Wasserman's minimax lecture notes.

## Card 1: Normalize the minimax object

Before using a theorem, write:

```text
Model:
Parameter class:
Target:
Loss:
Risk scale:
Regime:
```

The same statistical experiment can produce different rates under squared
risk, error, excess risk, or testing separation. The lecture repeatedly uses
simple examples to separate scalar targets, function targets, and testing
targets.

## Card 2: Estimation-to-testing reduction

Given a finite subset of distributions, define the minimum target separation
and convert estimator error into probability of misclassification. This is the
common first step behind Le Cam, Fano, Tsybakov, and Assouad lower bounds.

Use when:

- proving any lower bound from a finite construction;
- checking whether a proposed lower bound uses the same target and loss as the
  upper bound;
- explaining why packing separation matters.

## Card 3: Le Cam two-point method

Choose two distributions `P0` and `P1` in the model class. Make the target
separation large while keeping the product experiments statistically close.
For iid data, KL scales by `n`.

Use when:

- the target is scalar or local, such as point evaluation;
- two alternatives can already force the right rate;
- a quick constant-probability testing lower bound is enough.

Danger zone:

- Integrated or global function losses often need many alternatives; a
  two-point construction may lose dimension or log factors.

## Card 4: Generalized Le Cam with a mixture

Compare a base distribution against a mixture of alternatives. This can be
more effective than a single two-point comparison for sparse or composite
alternatives.

Use when:

- sparse normal means has many possible active coordinates;
- testing lower bounds use a prior over alternatives;
- a second-moment or chi-square calculation is easier for a mixture than for
  all pairwise alternatives.

## Card 5: Fano packing method

Build a finite packing with large pairwise target separation and small
pairwise KL. If `log N` is large relative to the information, the testing error
stays bounded away from zero.

Use when:

- the loss is global L2 or another metric requiring many separated functions;
- a hypercube or packing construction is natural;
- the desired lower bound depends on metric entropy.

Checklist:

```text
1. Construct alternatives inside the parameter class.
2. Lower-bound pairwise target separation.
3. Upper-bound pairwise KL or average information.
4. Ensure information <= constant * log packing size.
5. Translate separation into risk or error scale.
```

## Card 6: Tsybakov average-KL bound

Use a central distribution `P0` and many alternatives `P1,...,PN`. Instead of
controlling every pairwise KL, control the average KL to `P0`.

Use when:

- alternatives are naturally built as perturbations of one baseline;
- pairwise KL is awkward but baseline KL is simple;
- a pruned hypercube gives many alternatives with good separation.

## Card 7: Varshamov-Gilbert and pruned hypercubes

A full binary hypercube can contain alternatives that are too close. Prune it
so that Hamming distances are bounded below while retaining exponentially many
points.

Use when:

- constructing Holder/Sobolev bump alternatives;
- constructing sparse vector packings;
- applying Fano or Tsybakov bounds to global loss.

## Card 8: Assouad hypercube method

Assouad turns coordinatewise testing errors into a risk lower bound over a
hypercube. It is useful when the loss decomposes over coordinates or bumps.

Use when:

- the target has many local components;
- the lower bound is naturally a sum over coordinate mistakes;
- Fano's minimum pairwise separation is less convenient.

## Card 9: Distance conversion

Minimax lower bounds often move among TV, L1, Hellinger, KL, chi-square, and
affinity. Keep the direction of inequalities straight:

```text
TV <= sqrt(KL/2)
Hellinger <= sqrt(KL)
KL(P^n,Q^n) = n KL(P,Q)
```

Use when:

- converting KL control into indistinguishability;
- checking product-experiment scaling;
- comparing Hellinger and L2 losses under bounded density assumptions.

Danger zone:

- KL is not symmetric.
- Hellinger, L1, and L2 losses are not automatically interchangeable without
  boundedness or other structure.

## Card 10: Testing separation is not estimation risk

For testing, the output is a separation radius `epsilon_n`, not an estimator
risk. A representative smooth-density testing rate is:

```text
epsilon_n asymp n^{-2s/(4s+d)}
```

For multinomial uniformity testing under L1 separation:

```text
epsilon_n asymp d^{1/4} / sqrt(n)
```

Use when:

- the problem asks for hypothesis testing, detection, or distinguishability;
- the target is a null-vs-alternative decision rather than an estimator.

## Card 11: Bayes and minimax

A Bayes estimator with constant risk is minimax. More generally, Bayes risk
under a carefully chosen prior gives minimax lower bounds.

Use when:

- proving exact parametric minimaxity, such as Gaussian mean;
- constructing least favorable priors;
- explaining why an estimator is minimax beyond rate statements.

## Card 12: Entropy and the Le Cam equation

For some Hellinger density-estimation problems, the candidate rate solves:

```text
H(epsilon_n) asymp n epsilon_n^2
```

where `H(epsilon)` is log covering number. If
`H(epsilon) asymp epsilon^{-d/alpha}`, then:

```text
epsilon_n asymp n^{-alpha/(2 alpha+d)}
```

Use when:

- deriving candidate rates from metric entropy;
- checking Sobolev, Lipschitz, Besov, monotone, or finite-dimensional examples;
- connecting sieve MLE upper bounds with Fano lower bounds.

Danger zone:

- The entropy metric must match the loss or be linked to it.
- The equation gives a candidate rate, not a theorem, until upper and lower
  assumptions are verified.

## Card 13: Pinsker and normal means

Gaussian sequence models connect nonparametric estimation to normal means.
Over Sobolev ellipsoids, Pinsker shrinkage attains the sharp asymptotic
minimax risk, with rate:

```text
n^{-2p/(2p+1)}
```

Use when:

- the problem is a Gaussian sequence or white-noise model;
- the class is an ellipsoid, not just a generic smoothness ball;
- sharp constants or shrinkage structure matter.

## Card 14: Adaptation caveat

Minimax-optimal estimators often depend on the unknown smoothness or parameter
class. Adaptive estimators may exist, but adaptation can add logarithmic
factors or require extra assumptions.

Use when:

- the prompt asks for a rate without specifying smoothness;
- the estimator is required to be data-adaptive;
- comparing oracle minimax rates with adaptive procedures.
