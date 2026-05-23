# Robins semiparametric minimax paper full check

Source anchor: Robins, Tchetgen Tchetgen, Li, and van der Vaart (2009),
"Semiparametric minimax rates".

This audit records which items the toolkit can reproduce as rates, method
cards, or cautionary examples.

| Item | Source role | Toolkit reproduction | Status |
| --- | --- | --- | --- |
| Theorem 2.1 | General affinity lower bound for two convex mixtures | Reproduced as a method card: partition, local perturbation sizes, and affinity control by `n^2 max p_j (b^2 + a b) + n d` | method card |
| Theorem 3.1 | Lower bound for missing-at-random mean response | Reproduced as a case study and registry entry after converting root-MSE rate to squared risk | rate reproduced |
| Theorem 4.1 | Lower bound for expected conditional covariance | Reproduced as a case study and registry entry after the same rate-scale conversion | rate reproduced |
| Lemma 5.1 | Affinity factorization over cells | Reproduced as a proof-template step inside the two-mixture method | proof template |
| Lemma 5.2 | General mixture affinity bound | Reproduced as a technical support card, not a standalone rate | proof template |
| Proposition 6.1 | Testing convex hulls to risk lower bound | Reproduced as a general fuzzy-hypothesis bridge | method card |

## Reproduction notes

The two rate examples share the same optimization:

```text
functional separation: k^{-alpha/d - beta/d}
affinity control:      n^2 k^{-1}(k^{-4 max(alpha,beta)/d}
                       + k^{-2 alpha/d - 2 beta/d})
resolution:            k asymp n^{2d/(2 alpha + 2 beta + d)}
error rate:            n^{-(2 alpha + 2 beta)/(2 alpha + 2 beta + d)}
```

The registry stores the squared-error risk rate as the square of the error
rate. Answers should explicitly label the scale.

## Gaps and caveats

- The lower bounds are over restricted submodels with simple covariate density.
- Matching upper bounds use higher-order influence-function estimators and
  require smooth-enough additional nuisance assumptions.
- In smoother regimes, root-n estimation can replace the nuisance-limited rate.
- For a new causal or missing-data target, this paper supplies a lower-bound
  template, not an automatic theorem match.

