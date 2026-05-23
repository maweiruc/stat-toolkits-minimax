# Minimax references

This file gives citation anchors for the minimax toolkit. Use these references
to replace vague registry anchors with precise theorem sources when writing a
paper, proof, or detailed report.

## 1. General minimax theory and lower bounds

### Le Cam

Use for two-point testing reductions, total variation/Hellinger methods, and
local asymptotic minimax theory.

Recommended anchors:

- Le Cam's two-point method.
- Le Cam deficiency and asymptotic experiments.
- Local asymptotic normality for parametric benchmarks.

### Ibragimov and Hasminskii

Use for nonparametric minimax rates, many-hypotheses lower bounds, and early
applications of Fano-type methods in nonparametric estimation.

Recommended anchors:

- Nonparametric estimation lower bounds.
- Fano-style reductions in smooth function classes.

### Birge

Use for testing-based lower bounds, metric entropy, and nonparametric minimax
arguments.

Recommended anchors:

- Testing reductions for estimation.
- Metric and entropy methods.

### Yang and Barron

Use for information-theoretic minimax lower bounds, metric entropy, and
universal coding connections.

Recommended anchors:

- Fano and entropy-based minimax risk lower bounds.

## 2. Textbooks and monographs

### Tsybakov

Use for:

- kernel and projection estimator upper bounds;
- Le Cam, Fano, Assouad, van Trees, and fuzzy hypotheses;
- Holder/Sobolev lower bounds;
- Pinsker theorem and exact asymptotic minimaxity.

Toolkit anchor:

- `theory/tsybakov_lower_bound_cards.md`

### Wasserman minimax lecture notes

Use for:

- compact examples of Le Cam, Fano, Tsybakov, Assouad, and Bayes lower-bound
  methods;
- distance relationships among TV, L1, Hellinger, KL, chi-square, and affinity;
- testing-separation examples, including multinomial and smooth density
  testing;
- entropy and Le Cam equation heuristics for Hellinger density estimation.

Toolkit anchors:

- `theory/wasserman_minimax_cards.md`
- `examples/wasserman_lecture_index.md`
- `examples/wasserman_lecture_case_studies.md`

### Ryan Tibshirani minimax regression lecture notes

Use for:

- Random-X versus Fixed-X nonparametric regression comparisons;
- Lipschitz pointwise and integrated L2 minimax rates;
- Sobolev regression design sensitivity;
- fixed-design lower bounds for independent but non-identically distributed
  product experiments;
- the warning that Sobolev Fixed-X L2 estimation can fail when `2s <= d`,
  even though Random-X Sobolev regression has the usual rate.

Toolkit anchors:

- `theory/random_vs_fixed_design_cards.md`
- `examples/ryantibs_lecture_index.md`

### Wainwright

Use for:

- high-dimensional minimax lower bounds;
- Fano, packing, and metric entropy;
- sparse linear regression and sparse normal means;
- information-theoretic proof templates.

### van der Vaart

Use for:

- asymptotic statistics;
- local asymptotic minimax theory;
- LAN and parametric benchmarks.

## 3. Nonparametric estimation

### Stone

Use for classical nonparametric regression rates under smoothness assumptions.

Typical anchors:

- optimal rates for nonparametric regression;
- smoothness/dimension tradeoff.

### Donoho and Johnstone

Use for wavelet shrinkage, Besov/Sobolev classes, sparse sequence models, and
adaptation.

Typical anchors:

- wavelet thresholding;
- minimax rates over Besov bodies;
- normal means and sparsity analogies.

### Pinsker

Use for exact asymptotic minimax constants in Gaussian sequence or white-noise
models over ellipsoids.

Typical anchors:

- Pinsker estimator;
- Pinsker constant;
- exact minimax asymptotics.

### Quadratic and nonlinear functionals

Use for scalar nonlinear functional estimation where the minimax rate may have
an elbow and may be faster than full-function estimation.

Typical anchors:

- Bickel and Ritov for quadratic functional estimation ideas;
- Laurent for projection/model-selection estimators for quadratic functionals;
- Cai and Low for minimax estimation of linear and nonlinear functionals;
- fuzzy hypotheses or modulus lower bounds for elbow phenomena.

Toolkit anchor:

- `examples/minimax_rate_registry.yaml: quadratic_functional_holder_regression`

### Robins, Tchetgen Tchetgen, Li, and van der Vaart

Use for nonlinear semiparametric functional minimax rates and lower bounds
based on two convex mixtures of product measures.

Typical anchors:

- semiparametric minimax rates for missing-at-random mean response;
- expected conditional covariance and causal nuisance-product functionals;
- two-mixture Hellinger affinity lower bounds;
- testing convex hulls for fuzzy functional lower bounds.

Toolkit anchors:

- `theory/robins_semiparametric_minimax_cards.md`
- `examples/robins_paper_index.md`
- `examples/robins_paper_case_studies.md`

## 4. Testing and detection

### Ingster and Suslina

Use for minimax testing, signal detection, and separation radii.

Typical anchors:

- nonparametric testing separation rates;
- Gaussian sequence detection;
- chi-square mixture lower bounds.

## 5. High-dimensional sparse estimation

### Raskutti, Wainwright, and Yu

Use for sparse linear regression minimax rates under high-dimensional design
assumptions.

Typical anchors:

- sparse regression prediction and parameter risk;
- restricted eigenvalue/design conditions;
- Fano lower bounds for sparse vectors.

### Bickel, Ritov, and Tsybakov

Use for Lasso/Dantzig-style upper bounds, oracle inequalities, and high
dimensional sparse regression assumptions.

Typical anchors:

- compatibility/restricted eigenvalue assumptions;
- oracle inequalities.

## 6. Covariance, precision, and matrix estimation

### Cai and Zhou

Use for sparse covariance matrix minimax rates and norm-specific lower bounds.

Typical anchors:

- sparse covariance under operator norm;
- covariance matrix minimax theory.

### Cai, Liu, and Luo

Use for precision matrix estimation and graphical-model minimax rates.

Typical anchors:

- sparse precision matrix estimation.

### Koltchinskii, Lounici, and Tsybakov

Use for low-rank matrix recovery, nuclear-norm estimators, and matrix
estimation oracle inequalities.

Typical anchors:

- low-rank matrix estimation;
- matrix completion under sampling/noise assumptions.

## 7. Classification and learning

### Tsybakov margin/noise condition

Use for classification rates under margin/noise and smoothness assumptions.

Typical anchors:

- excess risk under margin conditions;
- plug-in classifier rates;
- lower bounds with margin constraints.

### Audibert and Tsybakov

Use for fast classification rates and plug-in classifiers under margin and
smoothness conditions.

## 8. Robust estimation

### Huber

Use for contamination neighborhoods and robust minimax thinking.

Typical anchors:

- epsilon-contamination models;
- robust location estimation.

### Modern robust mean literature

Use for high-dimensional robust mean rates under contamination and moment
conditions.

Typical anchors:

- sub-Gaussian vs finite-moment assumptions;
- dimension dependence;
- contamination terms.

## 9. How to use references in the registry

Registry entries should use:

```yaml
theorem_anchor: "Tsybakov Ch.3 Pinsker theorem"
references:
  - "Tsybakov, Introduction to Nonparametric Estimation, Ch.3"
```

When a rate is only a heuristic or depends on unstated assumptions, use:

```yaml
source_status: "partial"
```

or:

```yaml
source_status: "heuristic"
```

Do not mark an entry as `textbook` or `paper` unless the theorem source matches
the model, parameter class, loss, and regime.
