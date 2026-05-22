# Hard-problem protocol

Use hard mode for minimax-rate problems where a familiar formula can easily be
misapplied.

Hard mode is a specialization of maximal proof mode: it must still attempt
both upper and lower proof ledgers, but it also keeps explicit assumption and
regime ledgers.

## 1. Hard-mode triggers

Enter hard mode if any item applies:

- The loss is not one of the standard losses.
- The target is a functional, support, threshold, argmax, or classifier.
- The rate may be elbow-shaped or regime-dependent.
- The theorem may require margin, beta-min, restricted eigenvalue, overlap, or
  boundedness conditions.
- The result is adaptive or sharp-constant.
- The model is inverse, deconvolution, network, robust, sequential, causal,
  missing-data, dependent, or non-iid.
- The problem asks for testing separation rather than estimation risk.
- The statement includes "up to log factors", "adaptive", "local minimax", or
  "exact constant".

## 2. Assumption ledger

Create:

```text
Observation assumptions:
Parameter-class assumptions:
Loss assumptions:
Regime assumptions:
Design/noise assumptions:
Identifiability assumptions:
Regularity/support assumptions:
```

Mark each as explicit, inferred, missing, or questionable.

## 3. Rate-regime ledger

For hard problems, rates can change across regimes. Record:

```text
Regime condition:
Candidate rate:
Reason:
Known theorem:
```

Examples:

- sparse vs dense;
- low vs high smoothness for functionals;
- ordinary vs supersmooth inverse problems;
- beta-min above or below detection boundary;
- margin parameter small or large.

## 4. Upper/lower method ledger

Hard-mode answers must separate:

```text
Upper-bound method:
Estimator/procedure:
Risk decomposition:
Tuning:
Upper-bound conclusion:

Lower-bound method:
Construction/prior/packing:
Membership check:
Separation:
Distributional closeness:
Lower-bound conclusion:

Do they use the same assumptions?
Do they match the same loss?
Do they cover the same regime?
```

## 5. Common hard failures

- Reporting an estimator rate instead of risk.
- Dropping a logarithmic factor in sup-norm loss.
- Using a global L2 theorem for pointwise estimation.
- Using an estimation theorem for a testing problem.
- Using a fixed-dimensional theorem when p grows.
- Claiming adaptivity without accounting for possible adaptation cost.
- Using a full-data theorem for missing-data or causal observed-data models.

## 6. Conservative final status

Use a conservative status:

```text
exact match under stated assumptions
partial match; assumption gap remains
candidate rate; proof outline only
upper/lower log gap
not enough information to state a minimax rate
```
