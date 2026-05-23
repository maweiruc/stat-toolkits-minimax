# Research-Discovery protocol

Use this protocol when the problem does not exactly match a known theorem or
when the user asks for a derivation.

Research-Discovery Mode should produce a derivation record. It should not
disguise a conjecture as a theorem, and it should not stop at "no theorem
found". It should try to generate proof routes from the model structure.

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

## 3. First-principles proof generation

When no theorem matches, build a scratch proof plan:

```text
Model geometry:
Target sensitivity:
Candidate estimator families:
Candidate lower-bound submodels:
Distance or information calculations:
Rate algebra and tuning equations:
Possible regime splits:
Needed lemmas:
```

The goal is to find at least one plausible upper route and one plausible lower
route, even if a complete theorem remains out of reach.

## 4. Upper-bound plan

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

## 5. Lower-bound plan

Choose the method using `agent/minimax_lower_bound_playbook.md`:

- Le Cam: two close distributions and a separated parameter.
- Fano: many separated hypotheses with controlled average KL.
- Assouad: hypercube construction with coordinate-wise testing.
- van Trees: Bayes risk over a parametric subfamily.
- Fuzzy hypotheses: functionals or testing where simple points are inadequate.
- Two-mixture fuzzy hypotheses: nonlinear semiparametric functionals with
  paired nuisance perturbations.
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

## 6. Match or report gap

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

## 7. Missing lemma extraction

If the proof cannot be completed, name the missing mathematical component:

```text
Needed lemma:
Likely theorem family:
Quantity to bound:
Possible proof route:
Search terms or source targets:
```

This turns an incomplete proof into reusable project knowledge.

## 8. Do not force exactness

If the proof depends on unverified assumptions, label them. If the lower bound
uses a smaller class than the upper bound, state that. If the upper and lower
losses differ, stop and fix the problem statement.
