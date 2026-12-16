# 002. Sparse regression depends on the design and loss

## Claim and scope

Assume fixed observed $X$, independent $W\sim N(0,\sigma^2 I_n)$ with
$\sigma>0$ and $\Theta=\{b\in\mathbb R^p:\|b\|_0\le s\}$, $1\le s\le p$.
The problem does not select a loss or design. Write
$R^*(L)=\inf_{\hat b}\sup_{b\in\Theta} E_b L(\hat b,b)$.
For the following conditional answer suppose that for all $2s$-sparse $v$,

$$
c\|v\|_2^2\le\|Xv\|_2^2/n\le C\|v\|_2^2
$$

with fixed $0<c\le C$. This strong, sufficient design condition restricts
feasible $n,p,s$. Both normalized in-sample prediction loss
$\|X(\hat b-b)\|_2^2/n$ and parameter loss $\|\hat b-b\|_2^2$ have risk
of order $\sigma^2 s\log(ep/s)/n$. The estimator may use $s$.
There is no common unconditional conclusion.

## Upper bound in expectation

Take a least-squares minimizer over supports of size at most $s$, breaking
ties deterministically. This statistical upper bound allows exhaustive
search. For $u=X(\hat b-b)$, optimality gives
$\|u\|^2\le2\langle W,u\rangle$. The vector $u$ belongs to the span of the
columns on the union of the two supports. Extending the union to
$k=\min(2s,p)$ columns yields

$$
\|u\|^2\le4\max_{|S|=k}\|\Pi_S W\|^2,
$$

where $\Pi_S$ is orthogonal projection. Each projected squared noise
divided by $\sigma^2$ is chi-squared of rank at most $k$. Its exponential
moment at $1/4$ is at most $2^{k/2}$. Bounding the exponential of a maximum
by the sum and applying Jensen gives

$$
E\max_S\|\Pi_S W\|^2\le
4\sigma^2\{\log {p\choose k}+(k/2)\log 2\}
\lesssim \sigma^2 s\log(ep/s).
$$

Divide by $n$ for prediction. The lower sparse eigenvalue transfers the
bound to parameter loss. No high-probability-to-expectation step or
replacement of $\log p$ by $\log(ep/s)$ is implicit.

## Lower bound and the missing logarithm

Restricting to a known support of size $s$ gives a Gaussian location
experiment in an $s$-dimensional subspace. Its normalized prediction
risk is exactly $\sigma^2s/n$ by projection and a diffuse normal prior.
Parameter risk is of the same order by the singular value bounds
(or Bayes risk tending to $\sigma^2\operatorname{tr}(X_S^TX_S)^{-1}$).
This suffices when $p/s$ is bounded. It misses the cost of unknown support.

For $p/s\ge16$, split the first $s q$ coordinates into $s$ blocks of
$q=\lfloor p/s\rfloor$ coordinates. Put one signal of height $a$ per block.
Greedy deletion of words within Hamming distance $\lfloor s/4\rfloor$
removes at most $2^s q^{s/4}$ of $q^s$ words per step. Thus
$\log M\gtrsim s\log q$, and any pair of retained vectors has parameter
squared distance at least $s a^2/2$. Prediction squared distance is at
least $c s a^2/2$ by the design assumption. KL to zero is at most
$C n s a^2/(2\sigma^2)$. Taking $a^2=\eta\sigma^2\log q/n$ for small
fixed $\eta$ makes this a small fraction of $\log M$. Fano and nearest
decoding in **each** metric give the claimed lower bounds.
The finite small-code case can also use the fixed-support bound.

## Counterexample and other targets

Let every column equal the same vector $x$ with $\|x\|^2=n$ and $p\ge2$.
Prediction reduces to estimating $t=\sum b_j$ from
$x^T Y/n\sim N(t,\sigma^2/n)$ with independent ancillary noise.
Projection and a diffuse prior give exact risk $\sigma^2/n$.
But $A e_1$ and $A e_2$ have identical laws for every $A$, while their
squared parameter distance is $2A^2$. The larger risk is at least
$A^2/2$ by the midpoint identity, hence the parameter minimax risk is infinite.
Column normalization alone cannot support the general prediction lower bound.

For exact support recovery use probability of a wrong set, not squared loss.
Comparing zero and $a e_1$ as $a\to0$ gives TV tending to zero and worst
error at least $1/2$ in the limit. A trivial upper bound is one. Thus uniform
recovery fails without signal restrictions. With beta-min constraints one
must additionally check design separation, the error criterion and growth
regime. New-design prediction needs its own distributional analysis.

## Sources and checks

Direct derivation using [Gaussian location](../../knowledge/topics/estimation.md)
and [Fano](../../methods/lower.md). Matches the two sparse regression entries
only under the stated sparse isometry. Constants are not claimed sharp for
unknown support.
