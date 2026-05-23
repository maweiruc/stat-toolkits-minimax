# Problem notes

## Normalized problem

Observation model:

```text
Y_i = f(X_i) + epsilon_i, i = 1,...,n
epsilon_i Gaussian
regular design on [0,1]^d
```

Parameter class:

```text
f in Sigma(beta, L), a Holder ball on [0,1]^d
```

Target:

```text
psi(f) = int_{[0,1]^d} f(x)^2 dx = ||f||_2^2
```

Loss:

```text
E_f {hat psi - psi(f)}^2
```

Minimax risk:

```text
R_n^* = inf_hat_psi sup_{f in Sigma(beta,L)}
        E_f {hat psi - psi(f)}^2
```

## Symbol table

```text
n: sample size
d: domain dimension
beta: Holder smoothness
L: Holder radius
sigma: Gaussian noise level
psi(f): quadratic functional int f^2
```

## Triage

Mode:

```text
Hard
```

Reason:

This is scalar nonlinear functional estimation. It has an elbow phenomenon and
should not be solved by copying the full-function integrated L2 rate.

Research-Discovery support:

The proof uses first-principles rate algebra and functional-specific lower
bound reasoning because there is no dedicated registry entry yet.

Proof standard:

```text
Maximal Proof Principle
```

Toolkit anchors:

```text
agent/minimax_lower_bound_playbook.md: functional estimation, fuzzy hypotheses
agent/minimax_danger_zone.md: functional-estimation elbow warnings
examples/minimax_benchmark_tasks.md: quadratic functional benchmark
```

## Candidate/final rate

Canonical mean-squared-error rate:

```text
R_n^* asymp n^{-1} vee n^{-8 beta/(4 beta+d)}
```

Equivalently:

```text
if beta > d/4:  R_n^* asymp n^{-1}
if beta < d/4:  R_n^* asymp n^{-8 beta/(4 beta+d)}
if beta = d/4:  boundary case; often n^{-1}, with possible
                 formulation/adaptation-specific logarithmic issues
```

The symbol `vee` means the larger/slower risk term.

## Upper-bound ledger

Estimator/procedure:

```text
projection/basis estimator with quadratic bias correction, often implemented
with sample splitting or an equivalent U-statistic construction
```

Sequence-model heuristic:

```text
theta_j = <f, phi_j>
psi(f) = sum_j theta_j^2
```

Estimator:

```text
estimate sum_{j <= K} theta_j^2 by a bias-corrected quadratic estimator,
for example sum_{j <= K} (hat theta_j^2 - noise variance)
```

Risk decomposition:

```text
MSE <= squared truncation bias + parametric linear variance
       + quadratic noise variance
```

Approximation/bias term:

The tail of the quadratic functional satisfies:

```text
|sum_{j>K} theta_j^2| <= C K^{-2 beta/d}
```

so squared bias is:

```text
K^{-4 beta/d}
```

Stochastic terms:

```text
parametric term:       n^{-1}
quadratic noise term:  K/n^2
```

Tuning parameter:

Balance:

```text
K^{-4 beta/d} ~ K/n^2
```

so:

```text
K asymp n^{2d/(4 beta+d)}
```

Optimized rate:

```text
n^{-1} + n^{-8 beta/(4 beta+d)}
```

which is equivalent on the risk scale to:

```text
n^{-1} vee n^{-8 beta/(4 beta+d)}
```

Upper-bound conclusion:

```text
R_n^* <= C (n^{-1} vee n^{-8 beta/(4 beta+d)})
```

under standard regular-design and smoothness assumptions.

## Lower-bound ledger

Two lower-bound components are needed.

### Component 1: parametric lower bound

Method:

```text
local parametric submodel
```

Construction:

Choose a fixed nonzero `f0` in the Holder ball and a smooth direction `g`. Let:

```text
f_t = f0 + t g / sqrt(n)
```

for small `t`, staying inside the Holder ball.

Separation:

Since the derivative of `psi(f)=||f||_2^2` at nonzero `f0` is nonzero in a
suitable direction,

```text
|psi(f_t) - psi(f_0)| asymp n^{-1/2}
```

so squared separation is `n^{-1}`.

Distributional closeness:

The Gaussian regression KL is constant order for `t=O(1)`.

Conclusion:

```text
R_n^* >= c n^{-1}
```

### Component 2: nonparametric/fuzzy lower bound

Method:

```text
fuzzy hypotheses, mixture chi-square, or quadratic-functional modulus argument
```

Construction:

Use high-frequency localized perturbations or basis coefficients inside the
Holder ball. Build two priors/mixtures that are statistically close but have
different quadratic functional values.

Membership:

Coefficient amplitudes or bump heights are chosen so all functions remain in
`Sigma(beta,L)`.

Functional separation:

The construction separates `psi(f)` on the estimation-error scale:

```text
n^{-4 beta/(4 beta+d)}
```

so squared-error loss gives:

```text
n^{-8 beta/(4 beta+d)}
```

Distributional closeness:

Choose the perturbation dimension/resolution so the chi-square or likelihood
second moment remains bounded.

Conclusion:

```text
R_n^* >= c n^{-8 beta/(4 beta+d)}
```

Combined lower bound:

```text
R_n^* >= c (n^{-1} vee n^{-8 beta/(4 beta+d)})
```

## Theorem/registry comparison

Closest theorem:

```text
standard quadratic functional minimax theory for smooth nonparametric models
```

Registry match:

```text
No dedicated registry entry yet. This problem is covered by Hard Mode and
Research-Discovery style functional-estimation benchmark guidance.
```

Match quality:

```text
standard rate-level match, but formal theorem matching depends on the precise
Holder/Sobolev/Besov class, design convention, and boundary regime
```

Mismatches:

```text
The problem states Holder smoothness but not the exact theorem source or
boundary convention. This does not change the canonical rate away from boundary
log issues.
```

## Ledger alignment

```text
Same model: yes, regular Gaussian nonparametric regression
Same parameter class: yes at rate level; exact theorem depends on class details
Same target: yes, psi(f)=int f^2
Same loss: yes, squared scalar error
Same regime: yes, fixed beta and d unless stated otherwise
```

## Proof gaps

- A publication-level proof should cite a precise quadratic-functional theorem
  for the exact smoothness class.
- Boundary behavior at `beta=d/4` may require checking for formulation-specific
  logarithmic factors.
- Adaptive estimation over unknown `beta` is not addressed by the prompt and
  may add complications.

## Danger zones

- Do not use the full-function integrated L2 risk `n^{-2 beta/(2 beta+d)}`.
- This is scalar functional estimation and can be faster than estimating `f`.
- The rate has an elbow at `beta=d/4`.
- The lower bound is functional-specific; ordinary global L2 Fano is not the
  right proof by itself.
- The statement is rate up to constants, not a sharp-constant theorem.

## Final statement

Canonical minimax MSE rate:

```text
R_n^* asymp n^{-1} vee n^{-8 beta/(4 beta+d)}
```

Exactness:

```text
complete standard rate up to constants away from boundary/log refinements
```

Proof completeness score:

```text
4/5
```

Reason for not scoring 5:

The proof ledgers identify the standard estimator and lower-bound mechanisms,
but a formal publication-level proof still needs a precise theorem source for
the exact Holder-class convention and boundary case.
