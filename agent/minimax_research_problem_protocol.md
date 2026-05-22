# Research-problem protocol

Use this protocol when the problem does not exactly match a known theorem or
when the user asks for a derivation.

Research mode should produce a derivation record. It should not disguise a
conjecture as a theorem.

## 1. Start with a structural diagnosis

Classify the structure:

- parametric;
- nonparametric smoothness;
- sparse or weakly sparse;
- low-rank;
- inverse/ill-posed;
- functional estimation;
- testing/detection;
- classification/learning;
- robust contamination;
- network;
- sequential/regret;
- causal or missing-data plus nonparametric nuisance.

## 2. Candidate-rate heuristic

Use the closest applicable heuristic from `theory/minimax_rate_heuristics.md`.

Record:

```text
Effective dimension:
Bias term:
Variance/complexity term:
Ill-posedness/noise amplification:
Sparsity/log-cardinality term:
Testing/separation term:
Balance:
Candidate rate:
```

## 3. Upper-bound plan

Give an estimator and a risk calculation plan.

Examples:

- sample mean;
- empirical risk minimizer;
- kernel or local polynomial estimator;
- projection or series estimator;
- thresholding estimator;
- Lasso or constrained least squares;
- nuclear-norm estimator;
- Lepski/adaptive estimator;
- test aggregation.

Required ledger:

```text
Estimator:
Tuning parameter:
Bias/approximation:
Variance/stochastic error:
Complexity:
Optimization/statistical assumptions:
Upper-bound rate:
```

## 4. Lower-bound plan

Choose the method using `agent/minimax_lower_bound_playbook.md`:

- Le Cam: two close distributions and a separated parameter.
- Fano: many separated hypotheses with controlled average KL.
- Assouad: hypercube construction with coordinate-wise testing.
- van Trees: Bayes risk over a parametric subfamily.
- Fuzzy hypotheses: functionals or testing where simple points are inadequate.
- Modulus of continuity: inverse/functional problems.

Required ledger:

```text
Method:
Hypotheses/prior:
Parameter separation:
Distributional closeness:
Membership in parameter class:
Information bound:
Lower-bound rate:
```

## 5. Match or report gap

Compare upper and lower bounds:

```text
Upper:
Lower:
Gap:
Likely reason for gap:
Next step:
```

Use one of these status labels:

```text
derived upper and lower bounds match
candidate rate with proof strategy
upper bound only
lower bound only
log-factor gap remains
closest known result only
problem not well-posed as stated
```

## 6. Do not force exactness

If the proof depends on unverified assumptions, label them. If the lower bound
uses a smaller class than the upper bound, state that. If the upper and lower
losses differ, stop and fix the problem statement.
