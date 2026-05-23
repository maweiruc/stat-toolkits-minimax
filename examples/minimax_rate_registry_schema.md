# Minimax rate registry schema

This file describes the YAML schema for `examples/minimax_rate_registry.yaml`.
The registry is a theorem-matching aid. It should not be used as a substitute
for checking the original theorem or proof.

## Entry shape

Each top-level key is a stable snake-case identifier:

```yaml
holder_regression_global_l2:
  model: "..."
  parameter_class: "..."
  target: "..."
  loss: "..."
  risk_rate: "..."
  error_rate: "..."
  upper_bound: "..."
  lower_bound: "..."
  exactness: "..."
  references:
    - "..."
  upper_blueprint:
    - "..."
  lower_blueprint:
    - "..."
  warnings:
    - "..."
```

## Required fields

The validator requires:

- `model`
- `parameter_class`
- `target`
- `loss`
- at least one of `risk_rate`, `error_rate`, `separation_rate`, or
  `regret_rate`
- `upper_bound`
- `lower_bound`
- `exactness`
- `warnings`

## Recommended fields

For mature entries, add:

- `tags`: short labels such as `nonparametric`, `sparse`, `testing`,
  `functional`, `robust`, `matrix`.
- `risk_scale`: one of `risk`, `error`, `separation`, `regret`, or `mixed`.
- `source_status`: one of `standard`, `textbook`, `paper`, `survey`,
  `heuristic`, or `partial`.
- `theorem_anchor`: a short source pointer, for example
  `Tsybakov Ch.2 lower-bound construction`.
- `applicability_checks`: a list of assumptions that must be checked before
  applying the rate.
- `references`: source anchors or citations.
- `upper_blueprint`: proof steps for attaining the rate.
- `lower_blueprint`: proof steps for proving the lower bound.

Use `python3 scripts/validate_rate_registry.py --strict` to require these
recommended fields.

## Field meanings

`model`:
The observation model or statistical experiment.

`parameter_class`:
The class over which the supremum risk is taken.

`target`:
The object being estimated, tested, classified, or optimized.

`loss`:
The loss defining the minimax risk.

`risk_rate`:
The rate of the minimax risk under the stated loss.

`error_rate`:
The rate on an error scale, when different from risk scale.

`separation_rate`:
The minimax separation radius for testing problems.

`regret_rate`:
The minimax regret rate for sequential decision or bandit problems.

`upper_bound`:
Estimator, procedure, or theorem that attains the rate.

`lower_bound`:
Le Cam, Fano, Assouad, van Trees, fuzzy hypotheses, modulus, or another lower
bound strategy.

`exactness`:
Whether the result is exact, up to constants, up to logs, sharp constant, or
only heuristic/partial.

`warnings`:
The most important traps: wrong norm, log factors, hidden design assumptions,
regime changes, risk/error confusion, or nonstandard target.

`upper_blueprint`:
A concise proof recipe for the upper-bound side. This should name the estimator,
the risk decomposition, the tuning parameter, and the uniformity check.

`lower_blueprint`:
A concise proof recipe for the lower-bound side. This should name the
construction, membership check, loss separation, distance calculation, and
testing or Bayes inequality.

## Style rules

- Prefer strings for mathematical rates.
- Use lists for `references`, `warnings`, `tags`, `applicability_checks`,
  `upper_blueprint`, and `lower_blueprint`.
- Do not put prose-only vague entries in the registry; use
  `examples/minimax_examples.md` for broader discussion.
- If the entry is not a complete minimax theorem, set `source_status: partial`
  or `source_status: heuristic` in strict-mode entries.
- If upper and lower bounds differ by log factors, say so in `exactness`.
- If `risk_scale: mixed`, include both `risk_rate` and `error_rate`.
- If `risk_scale: separation`, use `separation_rate` and do not add risk or
  error rates.
- Lower-bound blueprints should explicitly name the construction, the
  separation, and the testing/Bayes/distance control.
- Functional entries should warn about risk scale, error scale, elbow/regime
  behavior, or nonlinear structure.

## Minimal valid entry

```yaml
normal_mean_known_variance:
  model: "X_i iid N(theta, sigma^2), sigma known"
  parameter_class: "theta in R"
  target: "theta"
  loss: "squared error"
  risk_rate: "sigma^2 / n"
  error_rate: "sigma / sqrt(n)"
  upper_bound: "sample mean"
  lower_bound: "two-point, Cramer-Rao, or van Trees"
  exactness: "exact risk for sample mean under Gaussian model"
  warnings:
    - "Do not confuse squared risk with error rate."
```
