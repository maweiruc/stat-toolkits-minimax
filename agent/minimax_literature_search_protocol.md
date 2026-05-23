# Minimax literature search protocol

Use this protocol when a task asks for a known minimax rate or when registry
entries are insufficient.

## 1. Search only after normalization

Before searching, fill:

```text
Observation model:
Parameter class:
Target:
Loss:
Asymptotic regime:
```

The informal problem name is not enough. For example, "sparse regression" can
mean prediction, parameter estimation, support recovery, or testing.

## 2. Query templates

Generic templates:

```text
"[problem name] minimax rate [loss]"
"[parameter class] [model] minimax lower bound"
"[target] [loss] optimal rate"
"[model] Fano Assouad lower bound"
"[problem] upper lower bound minimax"
```

Nonparametric estimation:

```text
"Holder regression integrated squared L2 minimax rate"
"density estimation Holder class minimax L2 risk"
"Sobolev white noise Pinsker minimax risk"
"local polynomial estimator pointwise minimax lower bound"
```

High-dimensional estimation:

```text
"sparse linear regression minimax l2 loss"
"sparse normal means minimax rate"
"low rank matrix estimation minimax Frobenius"
"sparse covariance matrix minimax operator norm"
```

Testing and classification:

```text
"nonparametric testing Sobolev minimax separation rate"
"Ingster Suslina Gaussian sequence detection"
"classification margin smoothness minimax excess risk"
```

## 3. Source priority

Use sources in this order:

1. Exact theorem in textbook or monograph.
2. Original paper with theorem statement.
3. Survey or lecture note with precise theorem and assumptions.
4. Registry entry in this toolkit.
5. Heuristic analogy from a neighboring problem.

Local sources:

- `examples/minimax_rate_registry.yaml`
- `examples/minimax_examples.md`
- `theory/minimax_references.md`
- `theory/tsybakov_lower_bound_cards.md`
- `theory/wasserman_minimax_cards.md`
- `theory/random_vs_fixed_design_cards.md`

Private files under `references/` may be useful working copies, but do not cite
private paths in public reports. Use bibliographic references and toolkit
anchors instead.

## 4. Search log

For difficult tasks, keep a compact search log:

```text
Query:
Candidate source:
Theorem matched?
Mismatch:
Useful rate:
```

## 5. Stop conditions

Stop searching and switch to Hard or Research-Discovery Mode when:

- no theorem matches the loss;
- the theorem uses a different parameter class;
- the theorem assumes fixed dimension but the problem has growing dimension;
- only upper or lower bounds are found;
- upper and lower bounds differ by logarithmic factors;
- the target is functional, adaptive, irregular, or testing-related.
