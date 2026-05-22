# Ryan Tibshirani lecture full reproduction check

This file records a complete pass over the main rates, theorem templates, and
design caveats in Ryan Tibshirani's minimax regression lecture notes.

The goal is to check whether the toolkit can reproduce the lecture's rates,
proof templates, and design caveats.

## Reproduction audit

| Item | Lecture output | Toolkit reproduction | Status |
| --- | --- | --- | --- |
| Gaussian mean example | Parametric squared-risk minimax scale is `1/n` for `N(theta,1)` | Sample mean upper bound and Gaussian Bayes/two-point lower bound reproduce `1/n` | rate reproduced |
| Random-X pointwise regression setup | Minimax risk for `f(0)` under squared loss | Normalizes design, target, and pointwise squared loss; no rate until smoothness is specified | theorem setup reproduced |
| Fixed-X pointwise regression setup | Same target but independent non-iid observations at fixed design points | Toolkit records that Le Cam/Fano use products of non-identical marginals | theorem setup reproduced |
| Random-X L2 regression setup | Population L2 loss under design distribution `Q` | Toolkit distinguishes population L2 from empirical L2 and pointwise loss | theorem setup reproduced |
| KL and notation | Gaussian KL and rate notation | Toolkit uses Gaussian KL to compute bump information | method card |
| Standard reduction / Proposition 1 | Estimation risk lower bounded by separation times testing error | Quasi-triangle nearest-hypothesis reduction reproduces the statement | theorem reproduced |
| Le Cam / Theorem 1 | Two-point lower bound using TV, affinity, and KL | Toolkit reproduces the bound and its KL corollary | theorem reproduced |
| Corollary 1 | If `KL(P0,P1) <= log(2)/n`, risk is at least a constant times separation | Product-information scaling gives the same condition | theorem reproduced |
| Lipschitz point, Random-X | Pointwise squared risk `L^{2d/(2+d)} n^{-2/(2+d)}` | Local bump has separation `L^2 h^2` and KL `L^2 h^{2+d}`; set `h asymp (L^2 n)^{-1/(2+d)}` | rate reproduced |
| Fano / Theorem 2 | Many-hypotheses lower bound with separation `s` and max KL `beta` | Toolkit reproduces Fano packing lower-bound template | theorem reproduced |
| Corollary 2 | If `beta <= log(N)/(4n)`, risk is at least a constant times `s` | Direct consequence of Fano; used in global L2 bump packing | theorem reproduced |
| Varshamov-Gilbert / Lemma 1 | Pruned hypercube with exponentially many separated vertices | Toolkit uses it to prevent minimum pairwise separation from collapsing | method card |
| Lipschitz L2, Random-X | Integrated squared L2 risk `L^{2d/(2+d)} n^{-2/(2+d)}` | Localized disjoint bumps plus Fano lower bound; kNN/kernel upper bound matches | rate reproduced |
| Fixed-X warning section | Fixed-X minimax can equal or differ from Random-X depending on class | Toolkit adds design-sensitive danger-zone and theory cards | project knowledge reproduced |
| Lipschitz point, Fixed-X | Fixed-grid pointwise squared risk still `n^{-2/(2+d)}` | Replace `n KL` by `sum_i KL(P0i,P1i)`; regular grid gives the same information scaling | rate reproduced |
| Lipschitz L2, Fixed-X | Fixed-grid integrated L2 risk still `n^{-2/(2+d)}` | Fixed-grid Fano construction matches Random-X rate under regular design | rate reproduced |
| Sobolev L2, Random-X | `W^{s,2}` integrated squared L2 risk `n^{-2s/(2s+d)}` with no `2s>d` restriction | Lower bound via Holder subclass; upper bound via spectral/discretized series or graph-Laplacian methods | rate reproduced |
| Sobolev L2, Fixed-X, `2s>d` | Fixed-grid risk `n^{-2s/(2s+d)}` | Smooth regime has continuous point evaluation and known fixed-grid upper/lower bounds | rate reproduced |
| Sobolev L2, Fixed-X, `2s<=d` | No consistent estimator; risk bounded away from zero | Two functions can agree on all design points while separated in L2; Le Cam gives constant lower bound | rate reproduced |

## Detailed rate checks

### Lipschitz pointwise regression

Use a local bump `f1(x)=L h K(x/h)` and `f0=0`. Under Random-X uniform design
or Fixed-X regular grid design:

```text
target separation under squared loss: L^2 h^2
information scale: n L^2 h^{2+d}
```

Setting the information scale to a constant gives:

```text
h asymp (L^2 n)^{-1/(2+d)}
R_n^* asymp L^{2d/(2+d)} n^{-2/(2+d)}.
```

### Lipschitz integrated L2 regression

Use `m` disjoint bumps on a grid and a Varshamov-Gilbert pruned hypercube.
With `r` grid points per axis and `m=r^d`, the L2 separation and KL are both
controlled by `L^2 r^{-2}` up to constants. The Fano condition gives:

```text
r asymp (L^2 n)^{1/(2+d)}
R_n^* asymp L^{2d/(2+d)} n^{-2/(2+d)}.
```

### Fixed-X non-iid adjustment

For fixed design, observations are independent but not identically distributed.
The product-information term is:

```text
sum_i KL(P0i, P1i)
```

instead of `n KL(P0,P1)`. Under regular grid or fill-distance assumptions, this
has the same order as the Random-X integrated information term for Lipschitz
classes.

### Sobolev Random-X versus Fixed-X

For random design:

```text
R_n^*(W^{s,2}, L2^2) asymp n^{-2s/(2s+d)}.
```

For fixed regular grid design:

```text
if 2s > d:  R_n^* asymp n^{-2s/(2s+d)}
if 2s <= d: R_n^* is bounded below by a positive constant
```

The failure when `2s<=d` is a structural issue: point evaluation is not a
continuous functional on the Sobolev space, so finite fixed evaluations do not
control the function over the rest of the domain.

## Project updates from this source

- Added `theory/random_vs_fixed_design_cards.md`.
- Added registry entries for random-design and fixed-design Sobolev regression.
- Strengthened regression design warnings in `agent/minimax_danger_zone.md`.
- Added a benchmark task for fixed-X Sobolev low-smoothness failure.
- Added citation anchors in `theory/minimax_references.md`.
