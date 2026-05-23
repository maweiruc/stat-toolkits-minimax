# Minimax rate triage

Use this file to route a problem before attempting a rate statement.

The Maximal Proof Principle applies to every route. Regardless of mode, the
answer should attempt:

```text
normalized problem
candidate/final rate
upper-bound ledger
lower-bound ledger
applicability checks
exactness and proof completeness
caveats or proof gaps
```

The only allowed mode labels are:

```text
Known
Hard
Research-Discovery
```

## 1. Known route

Use Known Mode when a standard theorem, registry entry, or source result
matches after checking the full specification.

This route includes:

- former fast lookup: one theorem matches cleanly;
- former comparison mode: several standard rates are plausible and must be
  compared before selecting one.

Known-route triggers:

- standard observation model;
- standard parameter class;
- canonical loss;
- clear asymptotic regime;
- known theorem or registry entry matches the model, class, target, loss, and
  regime.

Required output:

```text
Mode: Known
Matched theorem or registry entry:
Normalized problem:
Candidate/final rate:
Upper-bound ledger:
Lower-bound ledger:
Applicability checks:
Exactness:
Proof completeness score:
Caveats:
```

If several rates are plausible, include:

```text
Candidate rates:
Which assumptions choose between them:
Selected rate:
Proof ledgers for the selected rate:
```

## 2. Hard route

Use Hard Mode when a familiar-looking formula may be wrong.

Triggers:

- nonstandard target or functional;
- adaptive or sharp-constant result;
- irregular pointwise target;
- inverse problem;
- robust contamination;
- dependent/time-series/sequential data;
- causal or missing-data model;
- nonlinear semiparametric functional with multiple nuisance functions;
- testing or detection separation rather than estimation risk;
- non-iid sampling;
- constraints such as shape, monotonicity, convexity, or boundary behavior.

Hard-route output must include an assumption ledger and a regime ledger in
addition to the upper/lower ledgers.

For nonlinear semiparametric functionals, also check:

```text
root-n regime versus nuisance-limited regime
ordinary one-mixture versus two-mixture lower bound
which nuisance functions must be perturbed together
error rate versus squared-risk rate
overlap, boundedness, and identification assumptions
```

Required output:

```text
Mode: Hard
Assumption ledger:
Rate-regime ledger:
Candidate/final rate:
Upper-bound ledger:
Lower-bound ledger:
Ledger alignment:
Exactness:
Proof completeness score:
Caveats or gaps:
```

## 3. Research-Discovery route

Use Research-Discovery Mode when no exact theorem is available, the problem is
a new variant, or existing methods do not immediately produce matching bounds.

The route should actively generate proof attempts from the model structure
rather than stopping at "no theorem found".

Required first-principles ledger:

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

Allowed status labels:

```text
derived upper and lower bounds match
candidate rate with proof strategy
upper bound only
lower bound only
open gap between upper and lower bounds
closest known result only
nonregular or not well-posed as stated
```

Research-Discovery route should not end with an unqualified minimax theorem
unless the upper and lower bounds match under the same assumptions.
