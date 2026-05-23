# Problem solution

Detailed proof companion to `notes.md`.

## Normalized problem

Observation model:

```text
Y_i = f(X_i) + epsilon_i, i = 1,...,n
epsilon_i iid N(0, sigma^2)
regular design on [0,1]^d
```

Parameter class:

```text
f in Sigma(beta, L), a Holder ball on [0,1]^d
```

Target:

```text
the full regression function f
```

Loss:

```text
integrated squared L2 loss, ||hat f - f||_2^2
```

Minimax risk:

```text
R_n^* = inf_hat_f sup_{f in Sigma(beta,L)}
        E_f ||hat f - f||_2^2
```

## Symbol table

```text
n: sample size
d: covariate/domain dimension
beta: Holder smoothness
L: Holder radius
sigma: Gaussian noise standard deviation
X_i: regular fixed or random design points on [0,1]^d
```

## Triage

Mode:

```text
Known
```

Reason:

This exactly matches standard Holder nonparametric regression under integrated
squared L2 risk. The answer should still include both upper and lower proof
ledgers.

Proof standard:

```text
Maximal Proof Principle
```

Registry match:

```text
examples/minimax_rate_registry.yaml: holder_regression_global_l2
```

## Candidate/final rate

With `L` and `sigma` treated as constants:

```text
R_n^* asymp n^{-2 beta/(2 beta+d)}
```

With scale dependence displayed:

```text
R_n^* asymp L^{2d/(2 beta+d)}
             (sigma^2/n)^{2 beta/(2 beta+d)}
```

The corresponding L2 error rate is:

```text
n^{-beta/(2 beta+d)}
```

## Upper-bound ledger

Estimator/procedure:

```text
kernel, local polynomial, projection, or sieve estimator
```

Risk decomposition:

```text
risk <= approximation/bias term + stochastic/variance term
```

Approximation/bias term:

```text
bias^2 <= C L^2 h^{2 beta}
```

Stochastic/variance term:

```text
variance <= C sigma^2 / (n h^d)
```

Tuning parameter:

```text
h asymp (sigma^2/(n L^2))^{1/(2 beta+d)}
```

Optimized rate:

```text
L^2 h^{2 beta} + sigma^2/(n h^d)
  asymp L^{2d/(2 beta+d)} (sigma^2/n)^{2 beta/(2 beta+d)}
```

Uniformity over parameter class:

The bias bound is uniform over `Sigma(beta,L)`. The variance bound is uniform
under the stated regular design and Gaussian noise assumptions.

Upper-bound conclusion:

```text
sup_{f in Sigma(beta,L)} E_f ||hat f - f||_2^2
  <= C n^{-2 beta/(2 beta+d)}
```

up to constants depending on `beta`, `d`, `L`, `sigma`, and design regularity.

## Lower-bound ledger

Method:

```text
Fano or Assouad localized bump construction
```

Alternatives/prior/packing:

Partition `[0,1]^d` into cells of side length `h`. Place localized Holder
bumps of width `h` and amplitude proportional to `L h^beta`; index functions
by a hypercube or a pruned Varshamov-Gilbert packing.

Membership in parameter class:

The amplitude `L h^beta` and bump smoothness ensure all constructed functions
belong to `Sigma(beta,L)` after choosing constants small enough.

Separation under the stated loss:

For separated codewords, integrated squared L2 separation is of order:

```text
L^2 h^{2 beta}
```

after hypercube aggregation.

Distributional closeness:

For Gaussian regression,

```text
KL(P_f, P_g) <= C n ||f-g||_2^2 / sigma^2
```

under regular design. Neighboring or average KL terms are controlled by:

```text
n L^2 h^{2 beta+d}/sigma^2
```

Sample-size scaling and optimization:

Choose:

```text
h asymp (sigma^2/(n L^2))^{1/(2 beta+d)}
```

so the information bound is small enough for Fano/Assouad.

Lower-bound conclusion:

```text
R_n^* >= c L^{2d/(2 beta+d)} (sigma^2/n)^{2 beta/(2 beta+d)}
```

## Theorem/registry comparison

Closest theorem or registry entry:

```text
holder_regression_global_l2
```

Match quality:

```text
exact standard match up to constants
```

Mismatches:

```text
None affecting the rate. The problem does not specify fixed versus random
regular design, but both standard regular versions give the same rate up to
constants.
```

## Ledger alignment

```text
Same model: yes
Same parameter class: yes
Same target: yes
Same loss: yes
Same regime: yes, fixed d and regular design
```

## Proof gaps

No rate-level gap. Exact constants and boundary corrections depend on the
precise Holder definition and design convention, but not the minimax exponent.

## Danger zones

- Do not report the L2 error rate when the loss is squared L2 risk.
- Do not add a `log n` factor; that is for sup-norm loss, not integrated L2.
- The exponent must include dimension `d`.
- The rate assumes regular design and fixed dimension.
- This is rate up to constants, not a sharp-constant theorem.

## Final statement

```text
R_n^*(Sigma(beta,L), ||.||_2^2)
  asymp L^{2d/(2 beta+d)} (sigma^2/n)^{2 beta/(2 beta+d)}
```

With `L` and `sigma` fixed:

```text
R_n^* asymp n^{-2 beta/(2 beta+d)}.
```

Exactness:

```text
complete minimax rate up to constants
```

Proof completeness score:

```text
5/5
```

## Optional exports

```text
solution.tex: not generated
solution.pdf: not generated
```
