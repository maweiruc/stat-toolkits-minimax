# Minimax rate triage

Use this file to route a problem before attempting a rate statement.

Maximal proof mode is the default route for all minimax-rate tasks. The routes
below describe the mathematical shape of the problem, but each route should
still attempt both an upper-bound ledger and a lower-bound ledger unless the
user explicitly asks for a quick lookup.

## 1. Fast known-result route

Use this route when all of the following are true:

- the observation model is standard;
- the parameter class is standard;
- the loss is one of the canonical losses;
- the asymptotic regime is clear;
- a registry entry or textbook theorem matches exactly.

Examples:

- normal mean under squared error;
- Holder regression under integrated squared L2 risk;
- Sobolev white-noise estimation under L2 risk;
- sparse linear regression under squared prediction loss;
- sparse normal means under squared L2 loss.

Required output:

```text
Matched theorem:
Rate:
Upper bound:
Lower bound:
Applicability:
Exactness:
Proof completeness score:
```

## 2. Comparison route

Use this route when the problem is standard but ambiguous.

Common comparisons:

- L2 error vs squared L2 risk;
- pointwise vs integrated vs sup-norm loss;
- estimation risk vs testing separation;
- parameter loss vs prediction loss;
- fixed p vs growing p;
- exact sparse vs weak sparse;
- operator norm vs Frobenius norm;
- known design vs random design;
- known support vs unknown support.

Required output:

```text
Candidate 1:
Candidate 2:
Which assumptions choose between them:
Selected rate:
Proof ledgers for selected rate:
```

## 3. Proof route

Use this route when the user asks to prove a rate or when no exact known theorem
is found but the problem is mathematically tractable.

Required upper-bound ledger:

```text
Estimator:
Bias term:
Variance/noise term:
Complexity term:
Tuning:
Resulting rate:
```

Required lower-bound ledger:

```text
Lower-bound method:
Hypotheses/prior/packing:
Separation under loss:
Distributional closeness:
Membership in parameter class:
Resulting rate:
```

## 4. Hard route

Use this route when a familiar-looking formula may be wrong.

Triggers:

- nonstandard target or functional;
- adaptive or sharp-constant result;
- irregular pointwise target;
- inverse problem;
- robust contamination;
- dependent/time-series/sequential data;
- causal or missing-data model;
- non-iid sampling;
- constraints such as shape, monotonicity, convexity, or boundary behavior.

Hard-route output must include an assumption ledger and an unresolved-issues
ledger, plus the maximal proof upper/lower ledgers.

## 5. Research route

Use this route when no exact theorem is available.

Allowed status labels:

```text
candidate rate with proof strategy
upper bound only
lower bound only
closest known result only
open gap between upper and lower bounds
nonregular or not well-posed as stated
```

Research route should not end with an unqualified minimax theorem unless the
upper and lower bounds match under the same assumptions.
