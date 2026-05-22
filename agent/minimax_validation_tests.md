# Minimax validation tests

Use these tests to sanity-check a minimax-rate answer.

## 1. Dimensional sanity

Ask:

- Does the rate decrease as n increases?
- Does the rate increase as dimension, sparsity, rank, or complexity increases?
- Is the rate bounded by trivial risk where appropriate?
- Does it reduce to the parametric rate in finite-dimensional special cases?

## 2. Loss sanity

For squared loss, compare:

```text
error rate = sqrt(risk rate)
risk rate = (error rate)^2
```

For testing, ensure the output is a separation radius, not an estimation risk.

## 3. Special-case reductions

Check reductions:

- sparse linear model with s = p should resemble dense high-dimensional risk;
- nonparametric smoothness beta -> infinity should approach parametric behavior
  only when model complexity effectively becomes finite;
- low-rank matrix with rank equal to full dimension should reduce to dense matrix
  estimation;
- Holder pointwise risk should differ from integrated risk and sup-norm risk.

## 4. Upper/lower consistency

The upper and lower bounds must use:

- same loss;
- same class;
- same model;
- same scaling of n and dimensions;
- same risk normalization.

If not, report a gap rather than a minimax theorem.

## 5. Proof-ledger completeness

Check that the answer contains:

- an estimator or procedure for the upper bound;
- a risk decomposition or theorem supplying the risk bound;
- a construction, prior, packing, or submodel for the lower bound;
- a loss-separation calculation;
- a distributional-closeness calculation;
- an explicit final exactness label.

If any item is missing, reduce the proof completeness score and state the gap.

## 6. Registry consistency

If a registry entry is used, verify:

```text
registry.model == problem.model
registry.parameter_class == problem.parameter_class
registry.target == problem.target
registry.loss == problem.loss
registry.regime compatible with problem.regime
```

Also use the entry's `upper_blueprint` and `lower_blueprint` as proof prompts,
not as a substitute for checking assumptions.

## 7. Citation sanity

A citation should support the exact theorem being used. If a source only gives a
related result, label it as a closest known result.
