# Problem notes

## Status

Problem ID:

```text
problem_003
```

Solution file:

```text
solution.md
```

Optional TeX file:

```text
solution.tex
```

Optional PDF file:

```text
solution.pdf
```

Mode:

```text
Research-Discovery
```

Proof standard:

```text
Maximal Proof Principle
```

Current status:

```text
candidate rate with proof strategy; complete theorem only under additional
regularity/nondegeneracy assumptions on w
```

Proof completeness score:

```text
3/5 as stated; 4/5 under full-dimensional nondegenerate w
```

## Normalized problem

Observation model:

```text
Y_i = f(X_i) + epsilon_i, i=1,...,n
regular design on [0,1]^d
Gaussian noise
```

Parameter space:

```text
f in Sigma(beta,L), a Holder ball on [0,1]^d
```

Target:

```text
psi_w(f) = int w(x) f(x)^2 dx
```

Loss:

```text
E_f {hat psi - psi_w(f)}^2
```

Asymptotic regime:

```text
n -> infinity, beta and d fixed unless otherwise stated
```

## Symbol table

```text
n: sample size
d: ambient domain dimension
beta: Holder smoothness
L: Holder radius
sigma: Gaussian noise scale
w: known bounded nonnegative weight
S_w: effective region where w gives signal
```

## Candidate/final rate

Risk scale under full-dimensional nondegenerate `w`:

```text
R_n^* candidate/asymp n^{-1} vee n^{-8 beta/(4 beta+d)}
```

Error scale:

```text
n^{-1/2} vee n^{-4 beta/(4 beta+d)}
```

Conditional regimes:

```text
if w is bounded away from zero on a full-dimensional open set:
  ordinary quadratic-functional rate is expected and can be proved by
  localizing the standard construction to that set

if w is degenerate, highly localized, or has lower-dimensional support:
  the nonlinear term may depend on effective support geometry; no single
  minimax theorem follows from the stated assumptions alone
```

## Key assumptions

Locked assumptions:

- Gaussian nonparametric regression;
- regular design on `[0,1]^d`;
- Holder ball for `f`;
- known bounded nonnegative weight `w`;
- squared scalar error.

Missing or ambiguous assumptions:

- whether `w >= c_w > 0` on a full-dimensional open set;
- smoothness or regularity of `w`;
- geometry and dimension of the support or nonzero region of `w`;
- whether multiplication by `w` preserves the approximation bounds used in the
  upper proof;
- whether the lower-bound bumps can be placed where `w` gives enough signal.

Assumptions that change the rate:

- full-dimensional nondegenerate support gives the ordinary quadratic
  functional rate;
- lower-dimensional or singular support may replace `d` by an effective
  dimension only after a trace/localization theorem is proved;
- severe degeneracy of `w` can weaken the lower bound or make the functional
  easier.

## Registry / theorem matches

Matched registry entry:

```text
none exactly
```

Nearby entry:

```text
quadratic_functional_holder_regression
```

Match quality:

```text
conditional nearby result only; exact match requires assumptions on w
```

Mismatches:

- existing registry entry corresponds to `w=1` or full-dimensional
  nondegenerate weighting;
- current prompt permits zero sets, localization, and possible degeneracy;
- theorem applicability depends on weighted approximation and lower-bound
  localization lemmas.

## Upper-bound route

Estimator/procedure:

```text
weighted projection/U-statistic or bias-corrected quadratic estimator
```

Risk decomposition:

```text
weighted squared truncation bias
+ parametric linear variance
+ degenerate quadratic noise
```

Tuning:

```text
full-dimensional regular w: choose K asymp n^{2d/(4 beta+d)}
```

Uniformity:

```text
requires a weighted approximation bound for psi_w over Sigma(beta,L)
```

Upper-bound status:

```text
standard proof route under regular full-dimensional w; conditional or partial
for irregular/degenerate w
```

## Lower-bound route

Method:

```text
local parametric submodel plus localized fuzzy alternatives
```

Construction/prior/packing:

```text
place high-frequency Holder perturbations inside a region where w is bounded
away from zero; if no such region is specified, derive only conditional lower
bounds based on the effective support geometry
```

Separation:

```text
full-dimensional nondegenerate w: weighted functional separation on error
scale n^{-4 beta/(4 beta+d)}
```

Distributional closeness:

```text
Gaussian KL for local paths; chi-square or Hellinger control for fuzzy mixtures
```

Testing/Bayes step:

```text
apply a two-point, Fano, Assouad, or fuzzy-hypotheses lower bound after
verifying weighted separation and distributional closeness
```

Lower-bound status:

```text
complete at rate level only after nondegeneracy/localization assumptions on w
are added
```

## Danger zones

- Do not blindly copy the unweighted quadratic-functional theorem.
- Do not replace `d` by an effective dimension without a trace/localization
  lemma.
- Track risk scale versus error scale.
- A vanishing or singular `w` can change separation and lower-bound geometry.
- As stated, this is a Research-Discovery problem, not a complete known theorem.

## Proof gaps / TODO

Remaining gaps:

```text
weighted approximation lemma for the upper bound;
localized lower-bound lemma placing bumps in the nondegenerate part of w;
effective-support geometry theorem for degenerate or lower-dimensional w
```

What would upgrade the proof:

```text
assume w is bounded above and below on a full-dimensional open region with
regular boundary, or specify the effective support geometry and approximation
space
```

## Final statement snapshot

```text
Under full-dimensional nondegenerate w:
  R_n^* asymp n^{-1} vee n^{-8 beta/(4 beta+d)}.

As stated with only bounded nonnegative w:
  candidate rate with proof strategy; no unconditional single minimax rate.
```

Exactness:

```text
conditional rate-level statement; proof gaps remain for degenerate w
```
