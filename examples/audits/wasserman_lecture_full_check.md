# Wasserman lecture full reproduction check

This file records a complete pass over the numbered items in Wasserman's
minimax lecture notes.

The goal is not to copy the lecture. The goal is to check whether the minimax
toolkit can reproduce the same mathematical output: rates, theorem templates,
or proof primitives.

## Legend

- `rate reproduced`: the toolkit proof pattern recovers the same rate.
- `theorem reproduced`: the toolkit reproduces the theorem/proof template, not
  a numerical rate.
- `method card`: the item is a reusable lemma or proof primitive.
- `caveat`: exact assumptions, constants, or source wording should be checked
  before using the result as a formal citation.

## Numbered-item audit

| No. | Item | Lecture output | Toolkit reproduction | Status |
| --- | --- | --- | --- | --- |
| 1 | Gaussian mean definition example | Squared-error minimax risk for `N(theta,1)` location | Sample mean gives `1/n`; Gaussian Bayes/two-point lower bound gives `1/n` | rate reproduced |
| 2 | Regression function definition example | Integrated squared L2 risk for regression function | Normalizes model/target/loss; no rate asserted without smoothness/design/noise assumptions | theorem reproduced |
| 3 | Estimation-to-testing reduction | Risk lower bounded by target separation times testing error | Nearest-neighbor decoder argument reproduces the reduction | method card |
| 4 | Le Cam two-point theorem | Two-point lower bound via affinity/TV/KL | Combine Item 3 with optimal two-point testing and distance inequalities | theorem reproduced |
| 5 | KL-small Le Cam corollary | If `KL(P0,P1) <= log 2 / n`, risk is bounded below by a constant times separation | Product KL scales by `n`; Item 4 gives the constant-order lower bound | theorem reproduced |
| 6 | Neyman-Pearson lemma | Likelihood-ratio test minimizes two-point total error | Standard likelihood-ratio ordering reproduces the proof | method card |
| 7 | Affinity-KL lemma | Affinity bounded below by a constant times `exp(-KL)` | Cauchy-Schwarz/Jensen proof reproduces the conversion used by Le Cam | method card |
| 8 | Lipschitz regression point evaluation | Error `n^{-1/(d+2)}`; squared risk `n^{-2/(d+2)}` | Local bump lower bound has separation `h` and KL `n h^{d+2}`; local average upper bound balances the same terms | rate reproduced |
| 9 | Generalized Le Cam mixture | Base-vs-mixture lower bound | Compare `P0^n` to a mixture of alternatives; useful for sparse and testing problems | theorem reproduced |
| 10 | One-sparse normal means | Squared risk of order `log d / n` | Mixture lower bound gives `log d/n`; thresholding/Bonferroni gives matching upper bound | rate reproduced |
| 11 | Fano testing lemma | Average testing error lower bound from pairwise KL and `log N` | Information-theoretic Fano proof gives the same inequality | method card |
| 12 | Fano minimax theorem | Risk lower bound `s` times Fano testing error | Combine Item 3 with Item 11; checklist matches toolkit Fano card | theorem reproduced |
| 13 | Fano corollary | If KL is at most a constant fraction of `log N / n`, risk is at least constant times separation | Direct simplification of Item 12 | theorem reproduced |
| 14 | Tsybakov average-KL theorem | Average-KL lower bound using a central distribution | Toolkit reproduces the average-KL structure; separation definition should be checked against the cited source | theorem reproduced, caveat |
| 15 | Varshamov-Gilbert lemma | Pruned hypercube with exponentially many well-separated vertices | Greedy deletion plus binomial-tail bound reproduces the construction | method card |
| 16 | Holder regression global L2 | Integrated squared L2 risk `n^{-2 beta/(2 beta+d)}` | Pruned hypercube/Fano lower bound and kernel/local polynomial upper bound match | rate reproduced |
| 17 | Hajek-Le Cam local asymptotic minimax | MLE is locally asymptotically minimax in regular parametric models | Toolkit records this as LAN/local minimax theory; for squared loss it recovers parametric risk of order dimension over `n` | theorem reproduced |
| 18 | Smooth density estimation | One-dimensional twice-smooth case `n^{-4/5}`; standard d-dimensional smooth rate `n^{-2p/(2p+d)}` | Kernel upper bound and Fano perturbation lower bound reproduce the rate; dimension notation needs source check | rate reproduced, caveat |
| 19 | Normal mean under bowl-shaped loss | Sample mean is minimax for bowl-shaped losses | Toolkit reproduces squared-loss special case directly; full bowl-shaped loss statement is a decision-theoretic theorem anchor | theorem reproduced |
| 20 | Normal means/Pinsker | Unconstrained normal means, ball shrinkage, and Sobolev ellipsoid rate `n^{-2p/(2p+1)}` | Toolkit reproduces the Sobolev ellipsoid rate through Gaussian sequence/Pinsker card; exact constants require the original theorem | rate reproduced |
| 21 | Testing second-moment lemma | If mixture likelihood ratio has bounded second moment, type-II error cannot be small | Cauchy-Schwarz/TV argument reproduces the lower-bound test | method card |
| 22 | Multinomial uniformity testing lower bound | L1 separation radius at least `d^{1/4}/sqrt(n)` | Rademacher mixture plus Item 21 reproduces the lower bound | rate reproduced |
| 23 | Multinomial testing upper bound | Occupancy/singleton-count test succeeds above `d^{1/4}/sqrt(n)` | Upper-bound side matches registry entry `multinomial_uniformity_testing_l1` | rate reproduced |
| 24 | Smooth density uniformity testing | L1 separation radius `n^{-2s/(4s+d)}` | Smooth bump mixture lower bound plus binned chi-square upper bound match | rate reproduced |
| 25 | Distance relationships | TV, L1, Hellinger, KL, chi-square, and affinity inequalities | Toolkit distance-conversion card matches the reusable inequalities | method card |
| 26 | Product-distribution distance relationships | KL scales by `n`; Hellinger/affinity product relations | Toolkit uses these to pass from one-sample closeness to n-sample closeness | method card |
| 27 | Fano entropy lemma | Conditional entropy bound behind Fano | Toolkit reproduces it as proof support for Item 28 | method card |
| 28 | Fano inequality | Average testing error lower bound | Same as Item 11, with appendix proof route through mutual information | method card |
| 29 | Likelihood-ratio event lemma | Bound used inside Tsybakov's average-KL method | Toolkit reproduces the Markov/Jensen proof pattern; exact notation should be checked against the cited source | method card, caveat |
| 30 | Assouad lemma | Hypercube lower bound from one-coordinate testing affinity | Toolkit Assouad card reproduces the coordinatewise lower-bound template | theorem reproduced |
| 31 | Bayes risk representation | Bayes risk equals expected posterior loss | Fubini/posterior decomposition reproduces the representation | method card |
| 32 | Posterior mean example | Posterior mean minimizes squared posterior loss | Differentiate posterior expected squared loss to recover posterior mean | theorem reproduced |
| 33 | Constant-risk Bayes theorem | Bayes estimator with constant risk is minimax | Contradiction proof from Bayes risk versus supremum risk reproduces the theorem | theorem reproduced |
| 34 | Binomial minimax estimator | Beta-prior posterior mean has constant squared risk and is minimax | Algebra with `a=sqrt(n)/2` gives constant risk `n/4/(n+sqrt(n))^2`; Item 33 proves minimaxity | theorem reproduced |
| 35 | Normal mean Bayes proof | In `N_p(theta,I)`, estimator `X` has minimax risk `p` | Gaussian prior lower bound tends to `p`; estimator `X` has risk `p` | rate reproduced |
| 36 | Wong-Shen likelihood-ratio lemma | Likelihood ratio tail bounded by Hellinger distance | Markov inequality plus Hellinger affinity reproduces the bound | method card |
| 37 | Sieve MLE upper bound | Hellinger error `O(epsilon_n)` under entropy assumptions | Covering net plus Item 36 reproduces the upper-bound side of the Le Cam equation | theorem reproduced |
| 38 | Entropy lower bound | Hellinger risk `Omega(epsilon_n)` from local packing and Fano | Local packing plus Fano reproduces the lower-bound side | theorem reproduced |
| 39 | Entropy-to-rate examples | Solve `H(epsilon_n) asymp n epsilon_n^2` for standard classes | Toolkit entropy card reproduces Sobolev/Lipschitz/Besov/monotone rates; finite-dimensional and neural-net rows need risk-scale caveats | rate reproduced, caveat |

## Detailed reproduction notes

### 1. Gaussian and normal mean items

Items 1, 19, and 35 all reduce to the same core check under squared loss.
For `X_i iid N(theta, sigma^2)`, the sample mean has risk `sigma^2/n`.
A Gaussian prior with variance `tau^2` gives Bayes risk

```text
sigma^2 tau^2 / (sigma^2 + n tau^2)
```

which tends to `sigma^2/n` as `tau^2 -> infinity`. Thus the toolkit recovers
the lecture's Gaussian mean answer. In the single-observation multivariate
normal model `X ~ N_p(theta, I)`, the same argument gives minimax risk `p`.

### 2. Pointwise Lipschitz regression

For Lipschitz regression point evaluation, use two functions that differ on a
ball of radius `h` around the target point. The point separation is `h`, while
Gaussian KL over `n` samples is `n h^{d+2}`. Setting this information to a
constant gives:

```text
h asymp n^{-1/(d+2)}.
```

Hence absolute-error rate is `n^{-1/(d+2)}` and squared-risk rate is
`n^{-2/(d+2)}`. A local average has matching bias and standard deviation.

### 3. Sparse normal means

For `Y = theta + n^{-1/2} Z` over one-sparse vectors, the lecture's
base-vs-mixture lower bound gives:

```text
R_n^* asymp log d / n
```

under squared L2 loss. This is the `s=1`, noise variance `1/n` specialization
of the sparse normal means registry rate `sigma^2 s log(e d/s)`.

### 4. Holder regression global L2

A bump construction with bandwidth `h`, amplitude `h^beta`, and about `h^{-d}`
locations gives integrated squared separation of order `h^{2 beta}` after
hypercube aggregation. Gaussian regression information is controlled by
`n h^{2 beta+d}`. Balance gives:

```text
h asymp n^{-1/(2 beta+d)}
R_n^* asymp n^{-2 beta/(2 beta+d)}.
```

The matching upper bound is the standard kernel/local-polynomial bias-variance
calculation.

### 5. Smooth density estimation

For the one-dimensional twice-smooth example, kernel bandwidth `h=n^{-1/5}`
gives bias squared `h^4` and variance `1/(n h)`, hence:

```text
R_n^* asymp n^{-4/5}.
```

For smoothness `beta` in dimension `d`, the toolkit uses the standard form:

```text
R_n^* asymp n^{-2 beta/(2 beta+d)}.
```

For publication-quality use, verify the exact dimension convention against the
cited source or a primary density-estimation reference.

### 6. Testing separation rates

The lecture's testing section is fully reproduced on the correct scale:

```text
multinomial uniformity, L1: epsilon_n asymp d^{1/4}/sqrt(n)
smooth density testing, L1: epsilon_n asymp n^{-2s/(4s+d)}
```

Both are separation radii, not estimation risks. This is now encoded in the
registry through `separation_rate` entries.

### 7. Entropy and Le Cam equation

Items 36-39 use the Hellinger entropy equation:

```text
H(epsilon_n) asymp n epsilon_n^2.
```

If `H(epsilon) asymp epsilon^{-d/alpha}`, then:

```text
epsilon_n asymp n^{-alpha/(2 alpha+d)}.
```

This reproduces the lecture's Sobolev/Lipschitz/Besov-style entries on the
Hellinger-error scale. If the problem uses squared Hellinger risk, square this
quantity.

## Section-level rate checks outside the 1-39 numbering

The lecture also contains unnumbered rate examples in the "Further Examples"
section. These are useful as future benchmarks but should be treated as
source-specific unless the exact assumptions are supplied.

| Topic | Lecture-level output | Toolkit status |
| --- | --- | --- |
| Classification under decision-set entropy | Under entropy exponent `rho`, rates include `n^{-1/2}` and, with margin exponent `alpha`, `n^{-(1+alpha)/(2+alpha+alpha rho)}` | Partial; assumptions differ from the smooth plug-in registry entry |
| Banded/decaying covariance estimation | Operator-norm minimax rate has terms `n^{-2alpha/(2alpha+1)}`, `log d/n`, and `d/n` depending on regime | Future registry candidate; needs exact covariance class |
| Semisupervised regression/classification | Multiple zones where unlabeled data may or may not improve the supervised rate | Research-Discovery example; no single universal rate |
| Graphical model selection | Sample complexity lower bounds depend on degree `r`, signal `lambda`, and dimension `d`; for `lambda` about `1/r`, order `r^2 log(d-r)` appears | Testing/model-selection benchmark candidate |
| Deconvolution with Gaussian error | Density estimation can degrade to logarithmic rates such as powers of `1/log n` | Hard Mode warning; needs noise smoothness class |

## Integration outcome

The full pass confirms that the toolkit can reproduce the lecture's main
answers at the level appropriate for this project:

- exact or rate-level answers for standard estimation benchmarks;
- separation-radius answers for testing benchmarks;
- proof templates for lower-bound lemmas and theorem machinery;
- caveats where exact source assumptions should be checked.

The main project improvements from this pass are:

- keep pointwise error and squared-risk scales separate;
- include concrete testing separation entries in the registry;
- use entropy equations as candidate-rate heuristics, not standalone theorems;
- avoid depending on private working copies or extraction artifacts.
