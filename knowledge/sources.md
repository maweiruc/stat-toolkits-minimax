# Sources and proof map

Use the numbered indices for navigation. They identify source material and
proof ideas, not automatic matches. Check the actual assumptions before
quoting a theorem. Public derivations live in [estimation](topics/estimation.md),
[testing](topics/testing.md), [semiparametric models](topics/semiparametric.md)
and the three [worked examples](../README.md#worked-examples).

## Primary anchors

- A. B. Tsybakov, *Introduction to Nonparametric Estimation* (2009).
  Chapter 1: kernel, bandwidth and projection methods. Chapter 2: reductions,
  statistical distances, average KL, Fano, Assouad, van Trees, fuzzy hypotheses
  and quadratic functionals. Chapter 3: linear minimax rules, Pinsker and
  adaptive estimation. See [lower bounds](../methods/lower.md).
- [Shen, Gao, Witten and Han (2020), Optimal estimation of variance in
  nonparametric regression with random design](https://arxiv.org/pdf/1902.10822#page=21).
  Theorems 1 and 2, Section 4.3, Proposition 9. In [003](../examples/problem_003/solution.md)
  take w=1 and integrate against the univariate design law. The Section 2
  bounds must admit the [Section 5 submodels](https://arxiv.org/pdf/1902.10822#page=24),
  including Gaussian errors and the varying designs. A fourth-moment
  cap of one instead forces sign noise.
- [Audibert and Tsybakov (2007), Fast learning rates for plug-in classifiers](https://arxiv.org/pdf/0708.2321#page=10).
  Theorems 3.3 and 3.5 for the strong density class. Check support and
  [class richness](topics/estimation.md#classification) for the Section 6.2
  hypercube, especially at the margin boundary.
- [Robins et al. (2009), Semiparametric minimax rates](https://doi.org/10.1214/09-EJS479).
  The lower theorems concern different products. Upper bounds are separately
  reported under (3.1). See the [direct proof for both unknown factors](topics/semiparametric.md#upper-conditions)
  and the simpler [known-factor proof](topics/semiparametric.md#matching-upper-bound-with-a-fixed-density-factor).
- [Robins et al. (2008), Higher order influence functions and minimax
  estimation of nonlinear functionals](https://arxiv.org/pdf/0805.3040#page=58).
  Theorem 4.6: compare the strict smoothness condition and high-order
  corrections. Do not square an in-probability claim to infer MSE.
- [Robins, Li, Liu, Mukherjee, Tchetgen Tchetgen and van der Vaart, Minimax
  Estimation of a Functional on a Structured High-dimensional Model](https://arxiv.org/pdf/1512.02174v3)
  (corrected PDF). The [arXiv v3 abstract](https://arxiv.org/abs/1512.02174v3)
  uses *Higher Order Estimating Equations for High-dimensional Models*
  and omits Lin Liu. Assumption 3.1, Theorem 9.1 and Corollary 9.1: missing
  response, conditional error control and restricted projection pairs.
  Equation (9.11) corresponds to (3.1) in the 2009 paper. The toolkit's
  block-inverse proof below the fixed-factor case is a separate argument.

## Robins et al. index

| Item | Topic | Rate or proof role | Toolkit use |
| --- | --- | --- | --- |
| Theorem 2.1 | Hellinger affinity lower bound for two mixtures of product measures | Controls affinity through local perturbation sizes `a`, `b`, and `d` | Method card for nonlinear semiparametric functional lower bounds |
| Theorem 3.1 | Mean response under missing at random with Holder nuisances | Error rate at least `n^{-(2 alpha + 2 beta)/(2 alpha + 2 beta + d)}` in the nuisance-limited regime | Lower bound for `missing_at_random_mean_response_holder_nuisance`; [separate upper proof](topics/semiparametric.md#upper-conditions) |
| Theorem 4.1 | Product integral for conditional covariance | Transfer the lower bound via the empirical cross moment | Lower bound for `expected_conditional_covariance_holder_nuisance`; [separate upper proof](topics/semiparametric.md#upper-conditions) |
| Lemma 5.1 | Factorization of mixture affinity over partition cells | Reduces the global affinity to conditional cell affinities and multinomial counts | Proof template for localized mixture lower bounds |
| Lemma 5.2 | Lower bound for affinity between mixtures of product measures | Bounds affinity using perturbation norms relative to a baseline | Technical card supporting Theorem 2.1 |
| Proposition 6.1 | Testing convex hulls imply squared-risk lower bounds | Converts indistinguishable convex mixtures into estimation lower bounds | General fuzzy-hypothesis bridge |

## Ryan Tibshirani, minimax regression lecture

| Section | Page | Topic | Toolkit use |
| --- | ---: | --- | --- |
| Introduction | 1 | Minimax risk for parametric and nonparametric estimation | Normalization of model, functional, and loss |
| KL divergence and notation | 2 | Gaussian KL and rate notation | Information calculations for regression lower bounds |
| Standard reduction | 3 | Estimation-to-testing lower-bound reduction | General lower-bound template with quasi-triangle losses |
| Le Cam's method | 4 | Two-point lower bounds via TV, affinity, and KL | Pointwise and local lower-bound template |
| Lipschitz point estimation, Random-X | 5 | Le Cam lower bound for pointwise regression | Reproduces `n^{-2/(2+d)}` squared risk |
| Fano's method | 6 | Many-hypotheses lower bound | Global L2 lower-bound template |
| Varshamov-Gilbert lemma | 7 | Pruned hypercube construction | Fano packing for localized bumps |
| Lipschitz L2 estimation, Random-X | 7 | Fano lower bound for integrated squared L2 loss | Reproduces `n^{-2/(2+d)}` squared risk |
| Fixed-X minimax theory | 9 | Design-sensitive minimax behavior | Check regression design assumptions |
| Lipschitz point estimation, Fixed-X | 9 | Fixed-grid pointwise regression | Same rate as Random-X under regular grid |
| Lipschitz L2 estimation, Fixed-X | 10 | Fixed-grid global L2 regression | Same rate as Random-X under regular grid |
| Sobolev regression, Random-X | 10 | Random-design Sobolev L2 estimation | Reproduces `n^{-2s/(2s+d)}` |
| Sobolev regression, Fixed-X, `2s>d` | 11 | Fixed-grid smooth Sobolev regime | Same rate as Random-X |
| Sobolev regression, Fixed-X, `2s<=d` | 11 | Fixed-grid low-smoothness failure | No consistent L2 estimator; risk bounded away from zero |

## Named theorem and lemma index

| Item | Page | Topic | Toolkit use |
| --- | ---: | --- | --- |
| Proposition 1 | 4 | Standard reduction for minimax lower bounds | General finite-hypothesis reduction |
| Theorem 1 | 5 | Le Cam lower bound | Two-point lower-bound card |
| Corollary 1 | 5 | KL-small Le Cam lower bound | Fast pointwise lower-bound check |
| Theorem 2 | 6 | Fano lower bound | Packing-based lower-bound card |
| Corollary 2 | 7 | Convenient Fano condition | Separation/KL checklist |
| Lemma 1 | 7 | Varshamov-Gilbert pruning | Hypercube construction card |

The [design calculation](topics/estimation.md#sobolev-design) uses a
specific periodic ball. The distinction between a fixed observation
operator and a random sample is essential, especially at the embedding
boundary. For the Holder ball in [001](../examples/problem_001/solution.md),
iid uniform design and an equally spaced Cartesian grid both admit a
polynomial approximation proof.

## Larry Wasserman, minimax lecture

| No. | Kind | Page | Topic | Toolkit use |
| --- | --- | ---: | --- | --- |
| 1 | Example | 1 | Scalar Gaussian mean under squared error | Parametric benchmark; `normal_mean_known_variance` registry check |
| 2 | Example | 1 | Regression function as infinite-dimensional target | Normalization example for target/loss extraction |
| 3 | Theorem | 3 | Reduction from estimation to finite hypothesis testing | Core lower-bound template |
| 4 | Theorem | 4 | Le Cam two-point lower bound via affinity/TV/KL | Two-point lower-bound card |
| 5 | Corollary | 4 | KL-small two-point lower bound | Quick lower-bound check for local alternatives |
| 6 | Lemma | 5 | Neyman-Pearson test minimizes two-point testing error | Support for Le Cam method |
| 7 | Lemma | 6 | Affinity lower bound in terms of KL | Converts KL control into testing error |
| 8 | Example | 6 | Lipschitz regression, point evaluation | Pointwise nonparametric rate and risk-scale check |
| 9 | Lemma | 8 | Generalized Le Cam method with a mixture alternative | Sparse and mixture lower-bound template |
| 10 | Example | 8 | One-sparse normal means | Sparse normal means benchmark |
| 11 | Lemma | 8 | Fano testing inequality | Many-hypotheses lower-bound primitive |
| 12 | Theorem | 9 | Fano minimax bound | Packing-based lower-bound template |
| 13 | Corollary | 9 | Convenient Fano minimax bound | Checklist for separation and KL conditions |
| 14 | Theorem | 10 | Tsybakov average-KL lower bound | Lower bound using a central distribution |
| 15 | Lemma | 10 | Varshamov-Gilbert pruned hypercube | Packing construction for nonparametric and sparse problems |
| 16 | Example | 11 | Holder regression under integrated squared L2 risk | Main nonparametric regression benchmark |
| 17 | Theorem | 13 | Hajek-Le Cam local asymptotic minimax theorem | Parametric LAN/local minimax anchor |
| 18 | Theorem | 15 | Smooth density estimation | Density estimation benchmark; check dimension convention |
| 19 | Theorem | 19 | Sample mean minimaxity for bowl-shaped loss | Gaussian mean exactness anchor |
| 20 | Theorem | 19 | Normal means and Pinsker theorem | Sobolev ellipsoid/Pinsker benchmark |
| 21 | Lemma | 21 | Second-moment lower bound for testing | Testing-separation lower-bound card |
| 22 | Theorem | 22 | Multinomial uniformity testing under L1 separation | Testing benchmark; separation not estimation risk |
| 23 | Lemma | 24 | Occupancy upper bound for multinomial testing | Upper-bound half of uniformity testing |
| 24 | Theorem | 24 | Smooth density testing separation | Nonparametric testing benchmark |
| 25 | Theorem | 26 | Relations among TV, L1, Hellinger, KL, chi-square, affinity | Distance-conversion card |
| 26 | Theorem | 27 | Product-distribution distance relations | Converts one-sample distance to n-sample distance |
| 27 | Lemma | 27 | Entropy inequality used in Fano | Information-theoretic proof support |
| 28 | Lemma | 28 | Fano inequality proof form | Appendix-level Fano anchor |
| 29 | Lemma | 30 | Likelihood-ratio event bound for Tsybakov method | Proof support for average-KL theorem |
| 30 | Lemma | 32 | Assouad hypercube lower bound | Coordinatewise lower-bound template |
| 31 | Lemma | 32 | Bayes-risk representation by posterior risk | Bayes/minimax connection |
| 32 | Example | 32 | Posterior mean under squared loss | Bayes estimator reminder |
| 33 | Theorem | 33 | Constant-risk Bayes estimator is minimax | Parametric minimax proof tool |
| 34 | Example | 33 | Binomial minimax estimator via Beta prior | Bayes construction example |
| 35 | Example | 33 | Normal mean minimaxity via Gaussian prior | Bayes lower-bound example |
| 36 | Lemma | 35 | Wong-Shen likelihood-ratio bound | Sieve MLE/Hellinger upper-bound tool |
| 37 | Theorem | 36 | Sieve MLE Hellinger upper bound | Le Cam equation upper-bound side |
| 38 | Theorem | 37 | Entropy-based Hellinger lower bound | Le Cam equation lower-bound side |
| 39 | Example | 38 | Entropy-to-rate table | Rate heuristic for Sobolev, Lipschitz, Besov, monotone, finite-dimensional, neural-net classes |

### Source checks

- Items 1, 19, 20 and 35: see [location](topics/estimation.md#gaussian-location)
  and [ellipsoid estimation](topics/estimation.md#ellipsoid-estimation).
  Squared risk alone does not prove arbitrary bowl-shaped loss or sharp constants.
- Item 34: for a binomial count X, the posterior mean under Beta(a,a) is
  (X+a)/(n+2a). Its risk numerator is np(1-p)+a^2(1-2p)^2,
  constant n/4 at a=sqrt(n)/2. The Bayes lower bound then matches.
- Items 8, 16, 18: local bump, global packing and mass-preserving
  perturbations are treated separately in [estimation](topics/estimation.md)
  and [001](../examples/problem_001/solution.md). Item 10 follows from
  [002](../examples/problem_002/solution.md) after the identity-design
  rescaling given in the sparse normal means entry, taking s=1.
- Items 21-24: the [testing proofs](topics/testing.md) give alternative
  pair statistics and explicit mixture calculations. Items 36-39 require
  likelihood and local packing assumptions beyond an entropy exponent.
- Additional leads: decision-set entropy differs from plug-in smoothness;
  banded covariance bounds depend on squaring the operator norm. For
  semisupervised problems specify the unlabeled experiment. For graph
  recovery specify degree and minimum signal. For Gaussian deconvolution
  check exponential attenuation.

## Other search leads

These are author/topic pointers, not theorem citations. For experiment
comparison and local asymptotic bounds see Le Cam, Ibragimov and Hasminskii,
and van der Vaart. For metric entropy see Birge and Yang and Barron.
For regression, wavelets and functionals see Stone, Donoho and Johnstone,
Bickel and Ritov, Laurent, and Cai and Low. For detection see Ingster
and Suslina. For sparse models see Wainwright, Raskutti, Wainwright and Yu,
and Bickel, Ritov and Tsybakov. For covariance and matrix recovery see
Cai and Zhou, Cai, Liu and Luo, and Koltchinskii, Lounici and Tsybakov.
For contamination compare Huber's neighborhood with the precise adversary
and loss in the question.
