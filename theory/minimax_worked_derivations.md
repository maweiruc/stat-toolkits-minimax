# Minimax worked derivations

This file gives compact worked derivations for standard minimax rates. The goal
is not to replace a full proof, but to show the required structure: model,
class, loss, upper bound, lower bound, and final rate.

## 1. Gaussian mean, known variance

Problem:

```text
X_i iid N(theta, sigma^2), i=1,...,n.
Theta = R.
Target: theta.
Loss: squared error.
```

Minimax risk:

```text
R_n^* = sigma^2 / n.
```

Upper bound:

Use the sample mean:

```text
hat theta = n^{-1} sum_i X_i.
```

Then:

```text
E_theta (hat theta - theta)^2 = Var(hat theta) = sigma^2/n.
```

Lower bound:

The Cramer-Rao bound gives variance at least `sigma^2/n` for unbiased regular
estimators. A minimax lower bound can also be obtained by a two-point testing
argument with `theta_0 = 0` and `theta_1 = c sigma/sqrt(n)`, or by a Gaussian
Bayes prior and taking the prior variance large.

Conclusion:

```text
R_n^* asymp sigma^2/n
```

with exact risk achieved by the sample mean in the Gaussian location model.

## 2. d-dimensional Gaussian mean

Problem:

```text
X_i iid N(theta, sigma^2 I_d), theta in R^d.
Loss: squared Euclidean error.
```

Upper bound:

The coordinatewise sample mean satisfies:

```text
E_theta ||hat theta - theta||_2^2 = sigma^2 d/n.
```

Lower bound:

Use either a Gaussian prior `theta ~ N(0, tau^2 I_d)` and let `tau^2` be large,
or use a packing of a Euclidean ball with Fano. The Bayes risk approaches the
sum of the coordinatewise risks:

```text
sigma^2 d/n.
```

Conclusion:

```text
R_n^* asymp sigma^2 d/n.
```

Danger zone:

If `d` grows with `n`, the rate must include `d`.

## 3. Holder regression under integrated squared L2 risk

Problem:

```text
Y_i = f(X_i) + epsilon_i, i=1,...,n,
epsilon_i sub-Gaussian or Gaussian,
f in a Holder ball Sigma(beta, L) on [0,1]^d.
Loss: integrated squared L2 risk.
```

Candidate rate:

```text
n^{-2 beta/(2 beta+d)}.
```

Upper bound:

Use a local polynomial or kernel estimator with bandwidth `h`.

Bias:

```text
bias^2 ~ h^{2 beta}.
```

Variance:

```text
variance ~ 1/(n h^d).
```

Balance:

```text
h^{2 beta} ~ 1/(n h^d)
h ~ n^{-1/(2 beta+d)}
```

Risk:

```text
h^{2 beta} ~ n^{-2 beta/(2 beta+d)}.
```

Lower bound:

Use a Fano or Assouad bump construction. Choose localized bumps of width `h`
and amplitude `h^beta` so the functions remain in the Holder ball.

Membership:

```text
amplitude <= constant * h^beta.
```

Separation:

```text
L2 squared separation per active bump ~ h^{2 beta+d}.
```

Information:

For Gaussian regression, KL scales like:

```text
n * ||f_j - f_k||_2^2.
```

The number of disjoint bumps is about `h^{-d}`. Balancing information and
packing size yields:

```text
h ~ n^{-1/(2 beta+d)}.
```

Conclusion:

```text
R_n^* asymp n^{-2 beta/(2 beta+d)}.
```

## 4. Holder regression under sup-norm loss

Problem:

```text
Same regression model and Holder class.
Loss: squared sup-norm risk.
```

Candidate rate:

```text
(log n / n)^{2 beta/(2 beta+d)}.
```

Upper bound:

Use a local polynomial, wavelet, or kernel estimator with uniform concentration.

Bias:

```text
h^beta.
```

Uniform stochastic term:

```text
sqrt{log n / (n h^d)}.
```

Balance:

```text
h^beta ~ sqrt{log n / (n h^d)}
h ~ (log n/n)^{1/(2 beta+d)}.
```

Squared sup-norm risk:

```text
(log n/n)^{2 beta/(2 beta+d)}.
```

Lower bound:

Use many localized alternatives over a grid. The maximum over many locations
creates the logarithmic factor. A two-point lower bound misses this log factor.

Conclusion:

```text
R_n^* asymp (log n/n)^{2 beta/(2 beta+d)}
```

for squared sup-norm risk under standard regularity conditions.

## 5. Sparse normal means

Problem:

```text
Y = theta + sigma Z in R^p, Z ~ N(0, I_p).
Theta_s = {theta: ||theta||_0 <= s}.
Loss: squared L2 error.
```

Candidate rate:

```text
sigma^2 s log(ep/s).
```

Upper bound:

Use hard thresholding or model selection. The effective cost is estimating `s`
coordinates plus searching over possible supports:

```text
log binom(p,s) ~ s log(ep/s).
```

Risk:

```text
sigma^2 s log(ep/s)
```

up to constants.

Lower bound:

Use a sparse packing. Pick supports and signs so that vectors are separated in
L2 but have controlled KL.

KL between two mean vectors:

```text
KL(P_theta, P_theta') = ||theta - theta'||_2^2/(2 sigma^2).
```

Choose amplitudes so pairwise KL is a small multiple of the log packing size.
Fano yields:

```text
R^* >= c sigma^2 s log(ep/s).
```

Conclusion:

```text
R^* asymp sigma^2 s log(ep/s).
```

## 6. Sparse linear regression under parameter L2 loss

Problem:

```text
y = X beta + w, w ~ N(0, sigma^2 I_n).
beta is s-sparse in R^p.
Loss: squared L2 parameter error.
```

Canonical rate under suitable design conditions:

```text
sigma^2 s log(ep/s)/n.
```

Upper bound:

Use Lasso, Dantzig selector, or constrained least squares. Under restricted
eigenvalue, compatibility, or similar design assumptions:

```text
||hat beta - beta||_2^2 <= C sigma^2 s log(ep/s)/n
```

with high probability or in expectation.

Lower bound:

Use a Fano packing over sparse vectors. The design must convert prediction
distance to parameter distance. Under normalized well-conditioned designs:

```text
KL(P_beta, P_beta') = ||X(beta-beta')||_2^2/(2 sigma^2)
                   ~ n ||beta-beta'||_2^2/(2 sigma^2).
```

Choose separation:

```text
||beta-beta'||_2^2 ~ sigma^2 s log(ep/s)/n.
```

Fano gives the matching lower bound.

Danger zone:

Prediction loss can be stated without the same parameter identifiability
conditions. Parameter L2 loss needs design assumptions.

## 7. Sobolev white-noise model and Pinsker rate

Problem:

```text
dY(t) = f(t) dt + epsilon dW(t), t in [0,1],
f in a Sobolev ellipsoid of smoothness beta.
Loss: squared L2 risk.
```

Equivalent sequence model:

```text
y_j = theta_j + epsilon xi_j.
```

Candidate rate:

```text
epsilon^{4 beta/(2 beta+1)}.
```

Upper bound:

Use Pinsker shrinkage or a projection estimator. The cutoff/effective dimension
is of order:

```text
epsilon^{-2/(2 beta+1)}.
```

Balancing squared bias and variance yields:

```text
epsilon^{4 beta/(2 beta+1)}.
```

Lower bound:

Pinsker's theorem uses a least favorable Gaussian prior over a finite initial
segment of the sequence. The Bayes risk gives a matching minimax lower bound,
including sharp constants under the exact ellipsoid model.

Conclusion:

```text
R_epsilon^* asymp epsilon^{4 beta/(2 beta+1)}.
```

If `epsilon^2 = 1/n`, this is:

```text
n^{-2 beta/(2 beta+1)}.
```

## 8. Worked derivation checklist

Every worked minimax derivation should expose:

```text
Model:
Parameter class:
Target:
Loss:
Regime:
Candidate rate:
Upper-bound estimator:
Upper-bound calculation:
Lower-bound construction:
Distributional closeness:
Membership check:
Final exactness status:
```

