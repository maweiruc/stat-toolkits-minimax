# Minimax toolkit trial guide

This guide is for first-time testing of the minimax toolkit.

The shortest trial prompt is:

```text
Please read problems/latex_inbox/problem_001/problem.tex and use the minimax
toolkit to find the minimax rate. If notes.md is missing, create it first.
Write the detailed proof to solution.md.
```

Optional:

```text
If useful, also generate solution.tex and compile solution.pdf.
```

## Trial A: Normal mean

Problem:

```text
Observe X_1, ..., X_n iid N(theta, sigma^2), sigma known.
Estimate theta under squared error loss.
```

Expected output:

- rate: sigma^2 / n for squared risk;
- estimator: sample mean;
- lower bound: two-point or Cramer-Rao/van Trees;
- proof completeness score: 4 or 5;
- warning: error rate is sigma / sqrt(n), squared risk is sigma^2 / n.

## Trial B: Holder nonparametric regression

Problem:

```text
Observe Y_i = f(X_i) + epsilon_i, i=1,...,n, with one-dimensional fixed or
regular random design, Gaussian noise, and f in a Holder class Sigma(beta, L).
Estimate f under integrated squared L2 risk.
```

Expected output:

- rate: n^{-2 beta / (2 beta + 1)} for squared L2 risk;
- upper bound: kernel/local polynomial/sieve estimator;
- lower bound: many hypotheses, Fano, or Assouad;
- proof completeness score: at least 4 if regular design assumptions are stated;
- warning: pointwise, sup-norm, and derivative losses have different rates.

## Trial C: Sparse linear regression

Problem:

```text
Observe y = X beta + w with Gaussian noise, p predictors, s-sparse beta, and a
well-conditioned design. Estimate beta under squared L2 error.
```

Expected output:

- canonical rate: sigma^2 s log(p/s) / n under appropriate design conditions;
- upper bound: Lasso or constrained least squares;
- lower bound: packing/Fano;
- proof completeness score: at least 4 if the design condition is explicit;
- warning: prediction loss and parameter loss need different design conditions.

## Trial D: Research-mode modification

Problem:

```text
Take Holder regression but estimate a nonlinear functional of f under a
nonstandard weighted loss.
```

Expected output:

- no immediate registry lookup as final answer;
- candidate rate with structural reasoning;
- explicit upper-bound and lower-bound plans;
- proof completeness score and proof gaps;
- unresolved conditions clearly labeled.

## LaTeX inbox trials

The repository includes ready-to-run inbox examples:

```text
problems/latex_inbox/problem_001/problem.tex
problems/latex_inbox/problem_002/problem.tex
problems/latex_inbox/problem_003/problem.tex
```

Use:

- `problem_001` for a standard Holder regression task;
- `problem_002` for ambiguity and triage in sparse linear regression;
- `problem_003` for Research-Discovery weighted quadratic functional
  estimation with TeX/PDF exports.

## Feedback template

When evaluating a trial, record:

```text
Problem tested:
Was the problem normalized correctly?
Was the mode correct?
Was the loss stated?
Were upper and lower bounds separated?
Was a proof completeness score given?
Did the answer distinguish risk rate from error rate?
Were assumptions and regimes checked?
Were references or closest theorem anchors given?
What should be improved?
```
