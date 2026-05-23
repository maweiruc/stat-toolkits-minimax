# Problem notes

## Status

Problem ID:

```text
problem_001
```

Solution file:

```text
solution.md
```

Optional TeX file:

```text
not generated
```

Optional PDF file:

```text
not generated
```

Mode:

```text
Known
```

Proof standard:

```text
Maximal Proof Principle
```

Current status:

```text
known theorem matched
```

Proof completeness score:

```text
5/5 at rate level, up to constants
```

## Normalized problem

Observation model:

```text
Y_i = f(X_i) + epsilon_i, i=1,...,n
epsilon_i iid Gaussian
regular design on [0,1]^d
```

Parameter space:

```text
f in Sigma(beta,L), a Holder ball on [0,1]^d
```

Target:

```text
full regression function f
```

Loss:

```text
integrated squared L2 risk, E_f ||hat f - f||_2^2
```

Asymptotic regime:

```text
n -> infinity, beta and d fixed unless otherwise stated
```

## Symbol table

```text
n: sample size
d: covariate/domain dimension
beta: Holder smoothness
L: Holder radius
sigma: Gaussian noise level
```

## Candidate/final rate

Risk scale:

```text
R_n^* asymp n^{-2 beta/(2 beta+d)}
```

Scale dependence:

```text
R_n^* asymp L^{2d/(2 beta+d)}
             (sigma^2/n)^{2 beta/(2 beta+d)}
```

Error scale:

```text
n^{-beta/(2 beta+d)}
```

## Key assumptions

Locked assumptions:

- regular fixed or random design;
- Gaussian or comparable sub-Gaussian noise;
- Holder smoothness with fixed `beta,d`;
- integrated squared L2 loss.

Assumptions that change the rate:

- sup-norm loss adds a logarithmic factor;
- pointwise loss gives a different rate;
- growing dimension or irregular design needs a separate theorem check.

## Registry / theorem matches

Matched registry entry:

```text
examples/minimax_rate_registry.yaml: holder_regression_global_l2
```

Match quality:

```text
exact standard match up to constants
```

Nearby but rejected entries:

- `holder_regression_sup_norm`: wrong loss.
- quadratic-functional entries: wrong target.

## Upper-bound route

Estimator/procedure:

```text
kernel, local polynomial, projection, or sieve estimator
```

Risk decomposition:

```text
bias^2 <= C L^2 h^{2 beta}
variance <= C sigma^2/(n h^d)
```

Tuning:

```text
h asymp (sigma^2/(n L^2))^{1/(2 beta+d)}
```

Upper-bound status:

```text
complete standard upper bound under the stated design and noise assumptions
```

## Lower-bound route

Method:

```text
Fano or Assouad localized bump construction
```

Construction/prior/packing:

```text
Holder bumps of width h and amplitude L h^beta, indexed by a packing or
hypercube.
```

Separation:

```text
integrated squared L2 separation asymp L^2 h^{2 beta}
```

Distributional closeness:

```text
Gaussian KL controlled by n ||f-g||_2^2 / sigma^2
```

Lower-bound status:

```text
complete standard lower bound matching the upper rate
```

## Danger zones

- Do not confuse L2 error with squared L2 risk.
- Do not use the sup-norm rate.
- Keep design regularity and noise assumptions explicit.

## Proof gaps / TODO

Remaining gaps:

```text
none for the canonical rate-level statement
```

What would upgrade the proof:

```text
cite a precise theorem for the chosen Holder convention and design model
```

## Final statement snapshot

```text
R_n^*(Sigma(beta,L), ||.||_2^2) asymp n^{-2 beta/(2 beta+d)}
```

Exactness:

```text
rate up to constants
```
