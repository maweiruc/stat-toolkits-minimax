# Minimax rate heuristics

This document provides quick heuristics for guessing minimax rates before searching or proving them.

The goal is not to replace rigorous proof. The goal is to help a coding agent form a plausible candidate rate and then verify it using literature or proof.

---

## 1. Basic principle

A minimax rate usually reflects one or more of the following complexity sources:

1. effective dimension;
2. smoothness;
3. ambient dimension;
4. sparsity;
5. model selection complexity;
6. rank or degrees of freedom;
7. ill-posedness;
8. margin or noise condition;
9. contamination;
10. sequential decision complexity.

A useful first question is:

> What is the effective number of degrees of freedom, and how much information does each sample provide?

---

## 2. Parametric models

For a regular \(k\)-dimensional parametric model,

\[
R_n^*
\asymp
\frac{k}{n}
\]

under squared parameter loss.

Examples:

| Problem | Heuristic rate |
|---|---|
| one-dimensional mean | \(1/n\) |
| \(k\)-dimensional parameter | \(k/n\) |
| linear regression with known \(p\)-dimensional model | \(p/n\) |
| scalar regular functional | \(1/n\) |

Rule:

\[
\text{squared risk}
\approx
\frac{\text{effective parametric dimension}}{n}.
\]

---

## 3. Nonparametric smooth functions

For a \(d\)-dimensional \(\alpha\)-smooth function under squared \(L_2\) loss,

\[
R_n^*
\asymp
n^{-2\alpha/(2\alpha+d)}.
\]

Bias-variance heuristic:

\[
\text{bias}^2\asymp h^{2\alpha},
\qquad
\text{variance}\asymp \frac{1}{nh^d}.
\]

Balance:

\[
h^{2\alpha}\asymp \frac{1}{nh^d}.
\]

Thus

\[
h\asymp n^{-1/(2\alpha+d)}
\]

and

\[
R_n^*\asymp n^{-2\alpha/(2\alpha+d)}.
\]

Examples:

| Smoothness/dimension | Squared \(L_2\) rate |
|---|---|
| \(\alpha=1,d=1\) | \(n^{-2/3}\) |
| \(\alpha=2,d=1\) | \(n^{-4/5}\) |
| \(\alpha=2,d=2\) | \(n^{-1/2}\) |
| general \(\alpha,d\) | \(n^{-2\alpha/(2\alpha+d)}\) |

---

## 4. Nonparametric error vs squared risk

If the squared \(L_2\) risk is

\[
n^{-2\alpha/(2\alpha+d)},
\]

then the \(L_2\) error rate is

\[
n^{-\alpha/(2\alpha+d)}.
\]

Always check whether the requested rate is for:

1. \(\mathbb E\|\hat f-f\|_2^2\);
2. \(\mathbb E\|\hat f-f\|_2\);
3. \(\|\hat f-f\|_2=O_p(\cdot)\).

---

## 5. Sup-norm nonparametric estimation

For \(\alpha\)-smooth functions under sup-norm loss,

\[
\|\hat f-f\|_\infty
\]

often has rate

\[
\left(\frac{n}{\log n}\right)^{-\alpha/(2\alpha+d)}.
\]

Heuristic:

- same bias term \(h^\alpha\);
- stochastic term has an extra \(\sqrt{\log n}\) due to uniform concentration.

---

## 6. Derivative estimation

For estimating a derivative of order \(m<\alpha\),

\[
D^m f,
\]

under squared \(L_2\) loss, the heuristic rate is

\[
n^{-2(\alpha-m)/(2\alpha+d)}.
\]

Reason:

- estimating a derivative reduces effective smoothness from \(\alpha\) to \(\alpha-m\).

---

## 7. Sparse high-dimensional models

For \(s\)-sparse parameter in \(p\) dimensions,

\[
R_n^*
\asymp
\frac{s\log(p/s)}{n}
\]

under squared \(\ell_2\) loss in many standard models.

Heuristic:

\[
\text{effective dimension}
=
s
\]

plus support search complexity

\[
\log {p\choose s}
\asymp
s\log(p/s).
\]

Thus:

\[
\text{sparse risk}
\approx
\frac{s\log(p/s)}{n}.
\]

Examples:

| Problem | Squared risk heuristic |
|---|---|
| sparse normal means, noise \(1/n\) | \(s\log(p/s)/n\) |
| sparse linear regression | \(s\log(p/s)/n\) |
| sparse logistic regression | \(s\log p/n\) |
| support known sparse regression | \(s/n\) |
| support unknown sparse regression | \(s\log(p/s)/n\) |

---

## 8. Weak sparsity

For \(\ell_q\)-ball weak sparsity, \(0<q\le 1\),

\[
\beta\in B_q(R_q),
\]

a common heuristic rate is

\[
R_q\left(\frac{\log p}{n}\right)^{1-q/2}.
\]

Interpretation:

- \(q=0\) corresponds to exact sparsity;
- larger \(q\) means less sparse, hence slower rates.

---

## 9. Additive models

For additive models,

\[
f(x)=\sum_{j=1}^d f_j(x_j),
\]

each component is one-dimensional. If all \(d\) components are active,

\[
R_n^*
\asymp
d\,n^{-2\alpha/(2\alpha+1)}.
\]

For sparse additive models with \(s\) active components among \(d\),

\[
R_n^*
\asymp
\frac{s\log(d/s)}{n}
+
s n^{-2\alpha/(2\alpha+1)}.
\]

Interpretation:

1. \(\frac{s\log(d/s)}{n}\): variable selection cost;
2. \(s n^{-2\alpha/(2\alpha+1)}\): one-dimensional nonparametric estimation cost.

---

## 10. Low-rank matrix estimation

For an \(m_1\times m_2\) matrix of rank \(r\),

\[
\text{degrees of freedom}
\approx
r(m_1+m_2-r)
\approx
r(m_1+m_2).
\]

Thus a typical normalized Frobenius risk is

\[
R_n^*
\asymp
\frac{r(m_1+m_2)}{n}.
\]

For matrix completion, often add logarithmic factors:

\[
R_n^*
\approx
\frac{r(m_1+m_2)\log m}{n},
\qquad
m=\max(m_1,m_2).
\]

---

## 11. Covariance and precision matrix

For dense covariance under operator norm error, a common scale is

\[
\|\hat\Sigma-\Sigma\|_{\mathrm{op}}
\asymp
\sqrt{\frac{p}{n}}+\frac{p}{n}.
\]

For sparse covariance or precision matrices with row sparsity \(s_0\),

\[
\|\hat\Sigma-\Sigma\|_{\mathrm{op}}
\approx
s_0\sqrt{\frac{\log p}{n}}
\]

in the exact sparse case.

For weak row sparsity \(q\),

\[
s_0(p)\left(\frac{\log p}{n}\right)^{(1-q)/2}.
\]

Always specify:

1. operator norm;
2. Frobenius norm;
3. entrywise max norm;
4. squared or unsquared loss.

---

## 12. Inverse problems

For mildly ill-posed inverse problems with smoothness \(\alpha\) and ill-posedness \(\beta\),

\[
R_n^*
\asymp
n^{-2\alpha/(2\alpha+2\beta+d)}.
\]

Compare this with ordinary nonparametric estimation:

\[
n^{-2\alpha/(2\alpha+d)}.
\]

The extra \(2\beta\) in the denominator represents information loss from the inverse operator.

For severely ill-posed inverse problems, rates are often logarithmic:

\[
R_n^*
\asymp
(\log n)^{-c}.
\]

---

## 13. Testing and detection

Testing rates are usually separation radii. They are not estimation risk rates.

For nonparametric signal detection over an \(\alpha\)-smooth class,

\[
\rho_n
\asymp
n^{-2\alpha/(4\alpha+d)}.
\]

Compare:

\[
\text{estimation risk}
\asymp
n^{-2\alpha/(2\alpha+d)}.
\]

Testing and estimation have different denominators:

\[
4\alpha+d
\quad \text{vs.} \quad
2\alpha+d.
\]

For sparse testing, the rate often depends on sparsity regime. For example, in one common sparse linear regression setting,

\[
\rho_n^2
\asymp
\frac{s}{n}\log\left(1+\frac{\sqrt p}{s}\right).
\]

---

## 14. Classification

Classification typically uses excess risk:

\[
\mathcal E(\hat g)
=
R(\hat g)-R(g^*).
\]

If the regression function \(\eta(x)=P(Y=1\mid X=x)\) is \(\beta\)-smooth and a margin condition with exponent \(\gamma\) holds, then a common plug-in classification rate is

\[
n^{-\beta(1+\gamma)/(2\beta+d)}.
\]

Without margin, \(\gamma=0\), giving

\[
n^{-\beta/(2\beta+d)}.
\]

Margin conditions make classification easier.

---

## 15. Functional estimation

Functionals can be easier to estimate than the full function.

### Regular linear functionals

For

\[
T(f)=\int f(x)w(x)\,dx,
\]

a parametric rate is often possible:

\[
R_n^*
\asymp
n^{-1}.
\]

### Point evaluation

For

\[
T(f)=f(x_0),
\]

the rate is usually the same as pointwise nonparametric estimation:

\[
n^{-2\alpha/(2\alpha+d)}.
\]

### Quadratic functionals

For

\[
T(f)=\int f^2,
\]

there is often an elbow phenomenon:

\[
R_n^*
\asymp
n^{-1}
\vee
n^{-8\alpha/(4\alpha+d)}.
\]

Here \(a\vee b=\max(a,b)\). The slower term dominates.

---

## 16. Robust contamination

Under Huber \(\epsilon\)-contamination, many rates take the form

\[
\text{ordinary rate}
+
\text{contamination penalty}.
\]

Examples:

| Problem | Squared risk heuristic |
|---|---|
| robust Gaussian mean | \(p/n+\epsilon^2\) |
| robust sparse mean | \(s\log(p/s)/n+\epsilon^2\) |
| robust linear regression | usual regression rate + contamination penalty |
| robust covariance | usual covariance rate + contamination penalty |

---

## 17. Bandits and sequential decision

Bandit rates are regret rates, not estimation risk rates.

| Problem | Minimax regret |
|---|---|
| \(K\)-armed stochastic bandit | \(\sqrt{Kn}\) |
| adversarial \(K\)-armed bandit | \(\sqrt{Kn}\) |
| linear bandit, dimension \(d\) | \(d\sqrt n\), up to logs |
| contextual bandit, finite policy class \(\Pi\) | \(\sqrt{n\log|\Pi|}\) |
| nonparametric bandit | \(n^{(\alpha+d)/(2\alpha+d)}\), up to logs |

---

## 18. Network models

Graphon estimation and community detection have their own minimax structures.

### Graphon estimation

For \(k\)-block graphons,

\[
R_n^*
\asymp
\frac{\log k}{n}+\frac{k^2}{n^2}.
\]

For Hölder graphons:

\[
R_n^*
\asymp
n^{-2\alpha/(\alpha+1)}
\quad
\text{for } 0<\alpha<1,
\]

and

\[
R_n^*
\asymp
\frac{\log n}{n}
\quad
\text{for } \alpha\ge 1.
\]

### Community detection

Community detection rates are often exponential in signal-to-noise ratio rather than polynomial.

For two-block exact recovery with

\[
p=a\log n/n,\qquad q=b\log n/n,
\]

a classical threshold is

\[
(\sqrt a-\sqrt b)^2>2.
\]

---

## 19. Causal inference

For randomized-trial ATE estimation,

\[
R_n^*
\asymp
n^{-1}
\]

under standard finite-variance conditions.

For observational ATE, parametric MSE \(n^{-1}\) may still be achievable if:

1. overlap holds;
2. nuisance functions are estimated sufficiently well;
3. an orthogonal or doubly robust estimator is used.

For CATE as a function,

\[
\tau(x)\in\mathcal H^\alpha([0,1]^d)
\]

usually gives the nonparametric function estimation rate

\[
n^{-2\alpha/(2\alpha+d)}.
\]

---

## 20. Quick diagnosis table

| Observed structure | Candidate rate |
|---|---|
| \(k\)-dimensional regular parameter | \(k/n\) |
| scalar regular functional | \(1/n\) |
| \(d\)-dimensional \(\alpha\)-smooth function | \(n^{-2\alpha/(2\alpha+d)}\) |
| \(L_2\) error instead of squared \(L_2\) risk | \(n^{-\alpha/(2\alpha+d)}\) |
| sup-norm smooth function estimation | \((n/\log n)^{-\alpha/(2\alpha+d)}\) |
| derivative order \(m\) | \(n^{-2(\alpha-m)/(2\alpha+d)}\) |
| sparse \(s\)-dimensional parameter among \(p\) variables | \(s\log(p/s)/n\) |
| support known sparse model | \(s/n\) |
| weak \(\ell_q\)-sparsity | \(R_q(\log p/n)^{1-q/2}\) |
| sparse additive model | \(s\log d/n+s n^{-2\alpha/(2\alpha+1)}\) |
| rank-\(r\) matrix | \(r(m_1+m_2)/n\) |
| matrix completion | \(r(m_1+m_2)\log m/n\) |
| mildly ill-posed inverse problem | \(n^{-2\alpha/(2\alpha+2\beta+d)}\) |
| severely ill-posed inverse problem | logarithmic rate |
| nonparametric testing | \(n^{-2\alpha/(4\alpha+d)}\) separation |
| robust contamination | ordinary rate \(+\epsilon^2\) |
| classification with margin | \(n^{-\beta(1+\gamma)/(2\beta+d)}\) excess risk |
| \(K\)-armed bandit | \(\sqrt{Kn}\) regret |

---

## 21. How to use these heuristics

For a new problem:

1. Identify the closest known structure.
2. Write the candidate rate.
3. Check whether the loss is squared or unsquared.
4. Check whether the problem is estimation, testing, classification, or regret.
5. Add complexity terms if multiple structures coexist.
6. Search for the exact theorem.
7. If no theorem exists, use the candidate rate to guide upper and lower bound proof attempts.

Examples of combining structures:

### Sparse additive model

Sparse selection + one-dimensional smooth estimation:

\[
\frac{s\log(d/s)}{n}
+
s n^{-2\alpha/(2\alpha+1)}.
\]

### Robust sparse mean

Sparse estimation + contamination:

\[
\frac{s\log(p/s)}{n}
+
\epsilon^2.
\]

### Low-rank matrix completion

Low-rank degrees of freedom + missing observations + log factor:

\[
\frac{r(m_1+m_2)\log m}{n}.
\]

### Inverse nonparametric problem

Smoothness + dimension + ill-posedness:

\[
n^{-2\alpha/(2\alpha+2\beta+d)}.
\]

---

## 22. Final warning

A heuristic rate is not a theorem. Before reporting a result as minimax, verify:

1. matching upper and lower bounds;
2. same loss;
3. same parameter class;
4. same asymptotic regime;
5. hidden assumptions;
6. exact vs up-to-log factors;
7. risk vs error vs separation vs regret.
