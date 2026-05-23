# Ryan Tibshirani minimax regression lecture index

This file is a high-level, paraphrased index of Ryan Tibshirani's lecture notes
on minimax theory for nonparametric regression.

Use this index as a map from the lecture to the public toolkit. It paraphrases
the source at a high level and avoids copying the lecture notes.

## Source anchors

- Method cards: `theory/random_vs_fixed_design_cards.md`
- Full reproduction check: `examples/audits/ryantibs_lecture_full_check.md`

## Section index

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
| Fixed-X minimax theory | 9 | Design-sensitive minimax behavior | Hard Mode trigger for regression design assumptions |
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

## Main rates and conclusions

| Problem | Design | Class | Loss | Rate or conclusion |
| --- | --- | --- | --- | --- |
| Lipschitz point estimation | Random-X | `C^1(L)` | pointwise squared error | `L^{2d/(2+d)} n^{-2/(2+d)}` |
| Lipschitz global estimation | Random-X | `C^1(L)` | integrated squared L2 | `L^{2d/(2+d)} n^{-2/(2+d)}` |
| Lipschitz point estimation | Fixed grid | `C^1(L)` | pointwise squared error | `n^{-2/(2+d)}` up to radius/noise constants |
| Lipschitz global estimation | Fixed grid | `C^1(L)` | integrated squared L2 | `n^{-2/(2+d)}` |
| Sobolev global estimation | Random-X | `W^{s,2}` | integrated squared L2 | `n^{-2s/(2s+d)}` |
| Sobolev global estimation | Fixed grid, `2s>d` | `W^{s,2}` | integrated squared L2 | `n^{-2s/(2s+d)}` |
| Sobolev global estimation | Fixed grid, `2s<=d` | `W^{s,2}` | integrated squared L2 | no consistency; risk bounded away from zero |

## Toolkit lessons

- Regression design is part of the minimax problem statement.
- Random-X and Fixed-X can agree for Lipschitz/Holder classes under regular
  design, but diverge sharply for low-smoothness Sobolev classes.
- Fixed-X Sobolev problems require checking whether point evaluation is
  continuous; the threshold is `2s>d`.
- Lower-bound templates need small modifications for independent non-iid
  fixed-design observations.
