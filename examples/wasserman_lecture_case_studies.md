# Wasserman lecture case studies

These case studies use the minimax toolkit answer shape on representative
examples from Wasserman's minimax lecture notes.

## 1. Gaussian mean

Lecture anchors: Example 1, Theorem 19, Example 35.

Normalized problem:

```text
Model: X_1,...,X_n iid N(theta, sigma^2), sigma known.
Class: theta in R.
Target: theta.
Loss: squared error.
Regime: n -> infinity, sigma fixed.
```

Rate:

```text
R_n^* asymp sigma^2 / n.
```

Upper bound:

The sample mean has risk `sigma^2/n`.

Lower bound:

Use a Gaussian Bayes prior and let the prior variance diverge, or use a local
two-point testing argument with separation of order `sigma/sqrt(n)`. The Bayes
argument also explains why the sample mean is minimax for the normal location
model.

Lecture comparison:

The lecture presents the scalar Gaussian example first as a definition check,
then returns to normal means through bowl-shaped loss and a Bayes-prior proof.
The toolkit registry already stores the same squared-risk rate.

Toolkit improvement:

When answering Gaussian mean problems, mention whether the user wants exact
risk, rate up to constants, or a Bayes/minimax proof. These are different
levels of precision even though the rate is the same.

## 2. Lipschitz regression, point evaluation

Lecture anchor: Example 8.

Normalized problem:

```text
Model: X_i uniform on [0,1]^d, Y_i = m(X_i) + epsilon_i,
       epsilon_i iid N(0,1).
Class: Lipschitz functions with constant L.
Target: m(x0), typically x0 in the domain interior or handled explicitly.
Loss: absolute error or squared error, depending on the risk scale.
```

Rates:

```text
Absolute-error scale: n^{-1/(d+2)}.
Squared-error risk:  n^{-2/(d+2)}.
```

Upper bound:

A local average, regressogram, or local polynomial estimator with bandwidth
`h` has bias of order `h` and standard deviation of order `(n h^d)^{-1/2}`.
Balancing gives `h asymp n^{-1/(d+2)}`.

Lower bound:

Use Le Cam with two regression functions that differ only in a local bump near
`x0`. The point separation is of order `h`, while Gaussian KL is of order
`n h^{d+2}`. Setting the KL to a constant gives `h asymp n^{-1/(d+2)}`.

Lecture comparison:

The lecture works this out in one dimension and then states the d-dimensional
extension. It is a clean example of why the answer must name the risk scale.

Toolkit improvement:

For pointwise Holder regression, always report both the error scale and the
squared-risk scale. The current registry entry is squared-risk oriented, so an
agent should not silently reuse it when the lecture or user uses absolute
error.

## 3. Holder regression, global integrated L2

Lecture anchor: Example 16.

Normalized problem:

```text
Model: Y_i = f(X_i) + epsilon_i, regular design, Gaussian noise.
Class: Holder ball of smoothness beta on [0,1]^d.
Target: f.
Loss: integrated squared L2 risk.
```

Rate:

```text
R_n^* asymp n^{-2 beta/(2 beta+d)}.
```

Upper bound:

Kernel, local polynomial, projection, or wavelet estimators attain the rate
after choosing bandwidth/resolution `h asymp n^{-1/(2 beta+d)}`.

Lower bound:

Use a Varshamov-Gilbert pruned hypercube of localized smooth bumps. The
separation is controlled by the L2 norm and the KL is controlled by Gaussian
regression information. Fano then gives the matching lower bound.

Lecture comparison:

The lecture gives the one-dimensional construction and then states the
d-dimensional rate. This matches the `holder_regression_global_l2` registry
entry.

Toolkit improvement:

The proof guide should keep the phrase "pruned hypercube plus Fano" available
for global L2 problems; a two-point argument is usually too weak for integrated
losses.

## 4. Smooth density estimation

Lecture anchors: Section 9.2 and Theorem 18.

Normalized problem:

```text
Model: X_1,...,X_n iid from density f on [0,1]^d.
Class: smooth bounded density class, e.g. beta derivatives in L2 or Holder.
Target: f.
Loss: integrated squared L2 risk; Hellinger is comparable under boundedness.
```

Rate:

```text
R_n^* asymp n^{-2 beta/(2 beta+d)}.
```

For a twice differentiable one-dimensional density, this gives `n^{-4/5}`.

Upper bound:

A kernel density estimator with bandwidth `h asymp n^{-1/(2 beta+d)}` balances
squared bias `h^{2 beta}` and variance `1/(n h^d)`.

Lower bound:

Use a Fano packing of local perturbations around a base density. Boundedness
lets Hellinger and L2 comparisons transfer the separation and information
bounds.

Lecture comparison:

The lecture gives a one-dimensional worked density example and a higher-level
smooth-density theorem. For formal citation, verify the exact dimension
convention against the cited source or a primary density-estimation reference.

Toolkit improvement:

When a compact lecture statement omits assumptions, the public toolkit should
store the stable theorem statement together with explicit caveats.

## 5. Testing separation rates

Lecture anchors: Lemma 21, Theorem 22, Lemma 23, Theorem 24.

Normalized problem A:

```text
Model: Y_i iid categorical on {1,...,d}.
Null: uniform distribution.
Alternative: L1 distance from uniform exceeds epsilon.
Output: separation radius epsilon_n at fixed type-I/type-II levels.
```

Rate A:

```text
epsilon_n asymp d^{1/4} / sqrt(n).
```

Normalized problem B:

```text
Model: Y_i iid on [0,1]^d.
Null: uniform density.
Alternative: Holder-smooth densities separated in L1.
Output: separation radius epsilon_n.
```

Rate B:

```text
epsilon_n asymp n^{-2s/(4s+d)}.
```

Upper and lower bounds:

The lower bounds use mixture alternatives and a second-moment bound on the
likelihood ratio. The upper bounds use tests matched to the construction:
occupancy counts for multinomials and binned chi-square tests for smooth
density testing.

Lecture comparison:

These results are important because they are testing rates, not estimation
risks. They show that testing can be easier than estimation and should be
reported on a separation-radius scale.

Toolkit improvement:

Add concrete testing entries to the registry so agents have examples that force
the `separation_rate` field and avoid reporting an estimation risk.

## 6. Entropy and the Le Cam equation

Lecture anchors: Lemma 36, Theorems 37-38, Example 39.

Normalized problem:

```text
Model: iid density estimation over a nonparametric class P.
Target: density p.
Loss: Hellinger error.
Complexity: H(epsilon) = log covering number in Hellinger metric.
```

Candidate rate:

```text
Find epsilon_n from H(epsilon_n) asymp n epsilon_n^2.
```

Examples:

```text
If H(epsilon) asymp epsilon^{-d/alpha},
then epsilon_n asymp n^{-alpha/(2 alpha+d)}.
```

Upper bound:

Use a sieve maximum likelihood estimator over an `epsilon_n`-net and a
likelihood-ratio concentration bound.

Lower bound:

Use a local packing and Fano. The same entropy scale that controls the upper
bound controls the lower bound.

Lecture comparison:

The lecture uses this to explain why Sobolev, Lipschitz, Besov, monotone, and
finite-dimensional classes produce their familiar rates.

Toolkit improvement:

The heuristic guide should treat entropy equations as a candidate-rate engine,
but final answers must still verify the metric, entropy convention, estimator,
and lower-bound assumptions.
