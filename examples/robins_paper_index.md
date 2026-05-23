# Robins semiparametric minimax paper index

Source anchor: Robins, Tchetgen Tchetgen, Li, and van der Vaart (2009),
"Semiparametric minimax rates".

This index is a public navigation aid for toolkit use. It paraphrases the
source and records how each result should be used in minimax derivations.

| Item | Topic | Rate or proof role | Toolkit use |
| --- | --- | --- | --- |
| Theorem 2.1 | Hellinger affinity lower bound for two mixtures of product measures | Controls affinity through local perturbation sizes `a`, `b`, and `d` | Method card for nonlinear semiparametric functional lower bounds |
| Theorem 3.1 | Mean response under missing at random with Holder nuisances | Error rate at least `n^{-(2 alpha + 2 beta)/(2 alpha + 2 beta + d)}` in the nuisance-limited regime | Registry candidate and worked case study |
| Theorem 4.1 | Expected conditional covariance with Holder nuisances | Same lower error rate as Theorem 3.1 | Registry candidate and causal/semiparametric benchmark |
| Lemma 5.1 | Factorization of mixture affinity over partition cells | Reduces the global affinity to conditional cell affinities and multinomial counts | Proof template for localized mixture lower bounds |
| Lemma 5.2 | Lower bound for affinity between mixtures of product measures | Bounds affinity using perturbation norms relative to a baseline | Technical card supporting Theorem 2.1 |
| Proposition 6.1 | Testing convex hulls imply squared-risk lower bounds | Converts indistinguishable convex mixtures into estimation lower bounds | General fuzzy-hypothesis bridge |

## Toolkit themes

- Two-mixture fuzzy hypotheses extend ordinary base-vs-mixture lower bounds.
- Semiparametric nonlinear functionals may need paired perturbations of
  nuisance functions.
- The paper's displayed rates are on the root-MSE/error scale; squared-risk
  registry entries must square them.
- Missing-data and causal observed-data models require explicit
  identification, overlap, boundedness, and nuisance smoothness checks.

