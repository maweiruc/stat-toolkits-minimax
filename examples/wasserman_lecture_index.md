# Wasserman minimax lecture index

This file is a high-level, paraphrased index of the numbered examples,
theorems, corollaries, and lemmas in Wasserman's minimax lecture notes.

Use this index as a map from the lecture to the public toolkit. It paraphrases
the source at a high level and avoids copying the lecture notes.

## Source anchors

- Method cards: `theory/wasserman_minimax_cards.md`
- Full reproduction check: `examples/audits/wasserman_lecture_full_check.md`

## Complete numbered index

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

## High-value entries for toolkit tests

- Known Mode examples: 1, 19, 35.
- Pointwise lower-bound mode: 8.
- Fano/global nonparametric mode: 11-16.
- Testing mode: 21-24.
- Distance-conversion mode: 25-26.
- Bayes/minimax mode: 31-35.
- Entropy/Le Cam equation examples: 36-39.

## Citation and scale caveats

- Verify exact theorem numbering, constants, and dimension conventions against
  the cited source before using this index in a formal proof.
- The toolkit uses the standard `n^{-2 beta/(2 beta+d)}` integrated squared L2
  density-estimation rate.
- Testing entries report separation radii, not estimation risks.
