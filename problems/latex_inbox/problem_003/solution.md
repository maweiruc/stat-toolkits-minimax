# Problem solution

Detailed proof companion to `notes.md`.

## Normalized problem

Observation model:

```text
Y_i = f(X_i) + epsilon_i, i=1,...,n,
```

with regular design on `[0,1]^d` and Gaussian noise.

Parameter class:

```text
f in Sigma(beta,L), a Holder ball on [0,1]^d.
```

Target:

```text
psi_w(f) = int_{[0,1]^d} w(x) f(x)^2 dx,
```

where `w` is known, bounded, and nonnegative.

Loss:

```text
E_f {hat psi - psi_w(f)}^2.
```

Asymptotic regime:

```text
n -> infinity, with beta and d fixed unless otherwise stated.
```

## Minimax risk

For a specified class of weights `W`, the minimax risk is

```text
R_n^*(Sigma(beta,L),W)
  = inf_hat_psi sup_{f in Sigma(beta,L)}
      E_f {hat psi - psi_w(f)}^2,
```

with `w` treated as known. The prompt gives only boundedness and
nonnegativity of `w`, so the exact rate is not determined without additional
geometry or nondegeneracy assumptions on `w`.

## Triage

Mode:

```text
Research-Discovery
```

Reason:

The ordinary quadratic-functional registry entry covers the unweighted or
full-dimensional nondegenerate case. The present problem allows `w` to vanish
on nontrivial subsets and does not specify the geometry of the nonzero region.
The toolkit should therefore generate a first-principles proof strategy and
label the missing lemmas, rather than claiming an unconditional known theorem.

Proof standard:

```text
Maximal Proof Principle
```

## Candidate/final rate

If `w` is bounded away from zero on a full-dimensional open region and is
regular enough for the usual weighted approximation bounds, the candidate
minimax mean-squared-error rate is

```text
R_n^* asymp n^{-1} vee n^{-8 beta/(4 beta+d)}.
```

Equivalently, on error scale,

```text
n^{-1/2} vee n^{-4 beta/(4 beta+d)}.
```

This is the same exponent as the ordinary quadratic-functional problem because
one can localize both the estimator and the lower-bound construction to a
region where the weight gives full-dimensional signal.

As stated with only bounded nonnegative `w`, there is no single unconditional
rate. Degenerate, lower-dimensional, or highly localized weights can change
the effective approximation and lower-bound geometry.

## Upper-bound proof strategy

Estimator/procedure:

Use a projection or basis estimator for `f` and estimate the finite-dimensional
weighted quadratic form

```text
sum_{j,k <= K} A_{jk} theta_j theta_k,
where A_{jk} = int w(x) phi_j(x) phi_k(x) dx
```

by a bias-corrected quadratic estimator, a sample-splitting estimator, or an
equivalent U-statistic construction.

Risk decomposition:

```text
MSE <= weighted squared truncation bias
       + parametric linear variance
       + degenerate quadratic noise.
```

Full-dimensional regular-weight case:

If multiplication by `w` preserves the standard approximation bounds over the
Holder ball, then the weighted tail behaves like the ordinary quadratic tail:

```text
weighted bias^2 <= C K^{-4 beta/d}.
```

The stochastic terms are the usual terms for quadratic-functional estimation:

```text
parametric linear variance: n^{-1},
quadratic noise:            K/n^2.
```

Balancing the weighted squared bias and quadratic noise gives

```text
K^{-4 beta/d} = K/n^2,
K asymp n^{2d/(4 beta+d)}.
```

Thus the upper-bound route yields

```text
R_n^* <= C { n^{-1} + n^{-8 beta/(4 beta+d)} }
      <= C' { n^{-1} vee n^{-8 beta/(4 beta+d)} }.
```

Status:

This upper bound is complete only after proving the weighted approximation
lemma for the specific class of allowed weights. If `w` is bounded and regular,
or if `w` is bounded above and below on a regular full-dimensional region, the
usual proof route is expected to go through. If `w` is singular or supported
on a lower-dimensional set, the approximation term may have a different
effective dimension.

## Lower-bound proof strategy

The lower bound has two components.

### Parametric component

Choose a baseline `f0` and a direction `g` such that

```text
int w(x) f0(x) g(x) dx != 0.
```

Along the local path

```text
f_t = f0 + t g / sqrt(n),
```

the Gaussian regression KL remains constant order, while

```text
|psi_w(f_t) - psi_w(f0)| asymp n^{-1/2}.
```

Therefore any uniform squared-error risk must be at least

```text
c n^{-1}
```

whenever the weighted functional is nontrivial in a regular direction.

### Nonlinear/fuzzy component

For the nonlinear term, place high-frequency Holder perturbations where `w`
is bounded away from zero. If there is an open set `U` and a constant
`c_w > 0` such that

```text
w(x) >= c_w for x in U,
```

then the standard fuzzy-hypotheses construction can be localized to `U`.
The alternatives remain in the Holder ball, the weighted functional
separation is the same order as in the ordinary quadratic-functional lower
bound, and the Gaussian mixture distance can be controlled by the usual
chi-square, Hellinger, or likelihood second-moment calculation.

The resulting error-scale separation is

```text
n^{-4 beta/(4 beta+d)},
```

which gives squared-risk lower bound

```text
c n^{-8 beta/(4 beta+d)}.
```

Combining the parametric and nonlinear components gives the conditional lower
bound

```text
R_n^* >= c { n^{-1} vee n^{-8 beta/(4 beta+d)} }.
```

Status:

This is a complete rate-level lower route for full-dimensional nondegenerate
weights. Without an assumption that allows bump placement in a region where
`w` is bounded away from zero, the separation calculation is not fixed by the
prompt.

## First-principles derivation for degenerate weights

The problem statement allows weights with zero sets or lower-dimensional
effective support. In that case the ordinary rate is only a nearby benchmark.
A Research-Discovery analysis should introduce an effective support geometry.

Candidate principle:

```text
If the weighted approximation theory behaves as though the signal lives on an
m-dimensional regular region, the nonlinear term may look like
n^{-8 beta/(4 beta+m)}.
```

This is not a theorem from the stated assumptions. It requires:

- a trace or localization lemma for Holder functions under the weighted
  quadratic functional;
- an upper-bound approximation bound with effective dimension `m`;
- a lower-bound construction that places alternatives in the same effective
  geometry;
- distributional closeness calculations using the ambient regression
  experiment.

If `w` is extremely small near its support, the lower-bound separation may be
weaker. If `w` is identically zero, the functional is identically zero and the
risk is zero. These examples show why boundedness and nonnegativity alone do
not determine a unique minimax rate.

## Theorem/registry comparison

Nearby registry entry:

```text
quadratic_functional_holder_regression
```

Match quality:

```text
conditional nearby match only
```

Mismatches:

- the registry entry corresponds to the ordinary full-dimensional quadratic
  functional;
- the current target has a weight that may vanish or be geometrically
  degenerate;
- the prompt does not state the assumptions needed for weighted approximation
  or lower-bound localization.

## Ledger alignment

```text
Same model: yes, Gaussian nonparametric regression.
Same parameter class: yes, Holder ball for f.
Same target: no exact registry match; weighted functional.
Same loss: yes, squared scalar error.
Same regime: conditional on fixed beta,d and specified weight geometry.
```

For full-dimensional nondegenerate `w`, the upper and lower ledgers align and
recover the ordinary quadratic-functional rate. For degenerate `w`, the
ledgers intentionally remain conditional.

## Final statement

Conditional rate:

```text
If w is bounded away from zero on a full-dimensional open set and has enough
regularity for weighted approximation, then

R_n^* asymp n^{-1} vee n^{-8 beta/(4 beta+d)}.
```

As stated:

```text
With only bounded nonnegative w, the problem does not have a single
unconditional minimax rate. The answer is a candidate rate with proof strategy,
plus explicit assumptions needed to turn it into a theorem.
```

Exactness:

```text
conditional rate up to constants in the full-dimensional nondegenerate case;
Research-Discovery status under the stated assumptions
```

Proof completeness score:

```text
3/5 as stated
4/5 under full-dimensional nondegenerate w
```

## Caveats

- Do not blindly apply the unweighted quadratic-functional theorem.
- Do not replace `d` by an effective dimension without proving the weighted
  approximation and localized lower-bound lemmas.
- Keep risk scale and error scale separate.
- The case `w=0` shows that no nonzero lower bound is possible under bounded
  nonnegativity alone.
- A publication-level theorem must specify the admissible class of weights.

## References or source anchors

- `examples/minimax_rate_registry.yaml: quadratic_functional_holder_regression`
- `examples/research_discovery_worked_example.md`
- `agent/minimax_research_problem_protocol.md`
- `agent/minimax_lower_bound_playbook.md`
- `theory/minimax_references.md`, quadratic and nonlinear functional anchors

## Optional exports

```text
solution.tex: generated
solution.pdf: generated
```
