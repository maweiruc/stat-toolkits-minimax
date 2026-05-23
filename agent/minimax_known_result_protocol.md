# Known Mode protocol

Use this protocol when the goal is to find a known minimax rate.

Known Mode still follows the Maximal Proof Principle. A theorem match does not
replace the proof ledger; it supplies or verifies the upper and lower ledgers.

Former fast lookup is a simple Known Mode case. Former comparison mode is the
Known Mode case where several standard rates are plausible and must be
distinguished by assumptions.

## 1. Normalize first

Before consulting the registry or literature, fill:

```text
Observation model:
Parameter class:
Target:
Loss:
Regime:
```

Do not search using only the informal problem name.

## 2. Generate candidate query terms

Search or compare using all key dimensions:

```text
[problem] minimax rate [loss]
[parameter class] [model] minimax lower bound
[target] [loss] optimal rate
[model] Fano Assouad lower bound
[problem] upper lower bound minimax
```

For example:

```text
Holder regression integrated squared L2 minimax rate
sparse linear regression squared l2 minimax lower bound
Sobolev white noise Pinsker minimax risk
classification margin smoothness minimax excess risk
```

## 3. Source priority

Prefer sources in this order:

1. Textbook theorem or monograph.
2. Original paper with theorem statement.
3. Survey or lecture notes with precise theorem.
4. Well-cited paper using the rate as a standard result.
5. Registry or examples in this toolkit.
6. Heuristic analogy.

When using this local folder, prioritize:

- `theory/tsybakov_lower_bound_cards.md`
- `theory/wasserman_minimax_cards.md`
- `theory/random_vs_fixed_design_cards.md`
- `examples/minimax_examples.md`
- `examples/minimax_rate_registry.yaml`

Private files under `references/` may be used as local working copies, but
public reports should cite bibliographic sources and toolkit anchors, not
private paths.

## 4. Theorem extraction checklist

For each candidate theorem, extract:

```text
Theorem/source:
Model:
Parameter class:
Loss:
Regime:
Rate:
Estimator/upper bound:
Lower-bound method:
Constants/log factors:
Assumptions:
```

Then map the theorem into:

```text
Upper-bound ledger:
Lower-bound ledger:
Applicability ledger:
```

## 5. Applicability checklist

The theorem applies only if these match:

- same observation model;
- same target;
- same loss;
- same parameter class;
- same dimension/sparsity/smoothness regime;
- same design/noise assumptions;
- same boundedness/eigenvalue/margin/overlap conditions;
- same notion of risk, not merely the same estimator convergence rate.

## 6. Final Known Mode format

Use:

```text
Mode: Known
Known-result status: matched / partial match / no exact match
Final rate:
Upper-bound ledger:
Lower-bound ledger:
Applicability:
Exactness:
Reference:
Proof completeness score:
Caveats:
```

If there is only a partial match, say which assumptions differ.
