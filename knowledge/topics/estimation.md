# Estimation proofs

The [registry](../registry.yaml) gives the domains. Here are derivations and
counterexamples. All implicit constants are independent of growing dimensions
unless stated otherwise.

## Gaussian location

For $n$ iid $N_d(\theta,\sigma^2I)$ vectors the sample mean has constant
squared Euclidean risk $d\sigma^2/n$. Under a $N_d(0,t^2I)$ prior the
posterior variance per coordinate is $(t^{-2}+n/\sigma^2)^{-1}$. Every
maximum risk is at least the Bayes risk, so letting $t$ tend to infinity
gives the exact value, including $d=1$. A bounded mean class may not
contain this diffuse prior.

## Multinomial estimation

For $K\ge2$, the empirical proportions have expected squared Euclidean
loss $\sum_j p_j(1-p_j)/n=(1-\|p\|^2)/n\le1/n$. Restrict to two cells
with first probability $1/2\pm c/\sqrt n$. KL is at most a constant
times $c^2$ by the chi-square bound and squared separation is $8c^2/n$.
Thus the minimax order is $1/n$, uniformly in $K$. For $K=1$ it is zero.
For absolute sum loss Cauchy-Schwarz gives an upper bound
$\min(2,\sqrt{K/n})$ instead. Do not import a testing radius.

## Pointwise and uniform regression

Use the uniform-design basis of [001](../../examples/problem_001/solution.md).
Each local orthonormal polynomial has sup norm at most $C h^{-d/2}$,
and only a fixed number are active at any point. The cell projection
operator is uniformly bounded on sup norm by integrating its kernel, so
Taylor approximation bounds the pointwise and sup biases by $Ch^\beta$.
Variance at one point is $O(1/(nh^d))$. A single bump centered at an interior
point has value gap $a h^\beta$ and KL $O(na^2h^{2\beta+d})$. Balancing
this with a small constant proves the same squared exponent as global loss,
using different alternatives.

For the supremum, each centered coefficient summand satisfies Bernstein
moment bounds with variance proxy $C$ and scale $Ch^{-d/2}$ by bounded
$f$, Gaussian noise moments and $\int\phi_j^2=1$. Union over $O(h^{-d})$
coefficients and integrate the exponential tail. After local evaluation
the expected squared stochastic term is at most
$C\{\log n/(nh^d)+(\log n/(nh^d))^2\}$ for polynomial bandwidths.
Use $h\asymp(\log n/n)^{1/(2\beta+d)}$. For the lower bound place **one**
bump at each of $m\asymp h^{-d}$ possible locations in turn. Their sup
separation is of order $h^\beta$ and KL to zero is at most
$C a^2nh^{2\beta+d}\le c\log m$ for small amplitude. Apply Fano.
These choices assume known smoothness, not adaptation.

## Density estimation

For iid samples on the unit cube, restrict to bounded Holder densities
with the uniform density strictly inside the smoothness and positivity
constraints. Estimate cell basis coefficients by empirical averages of
$\phi_j(X)$; variances are at most $\|p\|_\infty/n$ and Taylor bias is
as in 001. Projection onto the closed convex set of densities in $L^2$
cannot increase the loss. Add signed disjoint **zero-integral** bumps
of height $a h^\beta$ to one. Small $a$ keeps densities above $1/2$.
For neighboring densities KL is bounded by
$n\int(p-q)^2/q\lesssim n a^2h^{2\beta+d}$.
Assouad sums $h^{-d}$ squared gaps of order $h^{2\beta+d}$. This proves
the global rate at $h\asymp n^{-1/(2\beta+d)}$.

## Ellipsoid estimation

For $Y_j=\theta_j+\epsilon Z_j$ with independent standard normal $Z_j$
and $\sum_{j\ge1}j^{2\beta}\theta_j^2\le L^2$, cutoff at $m$ has risk
at most $m\epsilon^2+L^2m^{-2\beta}$. Take
$m\asymp\epsilon^{-2/(2\beta+1)}$ for fixed $L>0$. Signs of size
$c\epsilon$ on the first $m$ coordinates fit the ellipsoid for small
$c$, with neighboring KL $2c^2$. Assouad gives order $m\epsilon^2$.
This proves a rate only. Pinsker shrinkage, least favorable priors and
adaptivity are separate questions (Tsybakov, Introduction to Nonparametric
Estimation, chapter 3). Linear minimax optimality alone is insufficient.

## Sobolev design

Use periodic real-valued functions on the torus with Fourier coefficients
$\theta_k$, $\sum_{k\in\mathbb Z^d}(1+\|k\|^2)^s|\theta_k|^2\le L^2$.
For iid uniform design, empirical Fourier coefficients have variance
at most $(L^2+\sigma^2)/n$ by unit modulus. A rectangular frequency cutoff
$J\asymp n^{1/(2s+d)}$ gives risk $O(J^d/n+J^{-2s})$ for **all** $s>0$.
For a full lattice $n=N^d$ and $2s>d$, absolute convergence permits the
discrete Fourier transform. The extra bias per retained frequency is
$\sum_{\ell\ne0}\theta_{k+N\ell}$. Cauchy-Schwarz bounds its square by
$C N^{-2s}$ times the Sobolev energy in that residue class because
$\sum_{\ell\ne0}\|\ell\|^{-2s}<\infty$ and $J=o(N)$. Residue classes are
disjoint, so total extra squared bias is $O(N^{-2s})$.
For both designs take $m\asymp J^d$ real orthonormal trigonometric modes
below cutoff with coefficients $\pm c/\sqrt n$. Their energy is bounded
by $C c^2 m J^{2s}/n$, and neighboring KL is $O(c^2)$ by orthogonality
(also discrete below Nyquist). Assouad yields $m/n$.

At $2s\le d$ point evaluation on an equivalence class needs a convention.
Even restricting to smooth representatives, take a real polynomial
$g(x)=\sum_{0<\|\ell\|\le M} b_\ell e^{2\pi i N\ell\cdot x}$
with symmetric coefficients proportional to
$(1+\|N\ell\|^2)^{-s}$ summing to one. Its squared Sobolev norm equals
the reciprocal of the sum of these weights, arbitrarily small for each
$N$ as $M$ grows, including the critical case. Then $c(1-g)$ and zero
agree on the lattice but differ in $L^2$ by at least $c$. This gives
constant risk, matched by the zero estimator. The periodic proof does
not silently cover every nonperiodic Sobolev convention.

## Low rank

With iid Gaussian noise on every entry, let $\hat M$ be the rank-$r$
truncation. The operator norm of its residual is at most $\sigma\|Z\|_{op}$
by best approximation. Thus $\hat M-M$ has rank at most $2r$ and operator
norm at most $2\sigma\|Z\|_{op}$. A $1/4$-net on each unit sphere has at
most $9^{d_i}$ points by volume comparison. Bilinear approximation costs
a factor two, and integrating the union bound for standard normal tails
gives $E\|Z\|_{op}^2\lesssim d_1+d_2$. Conversely allow arbitrary entries
in $r$ rows or $r$ columns. Gaussian location gives lower risk
$\sigma^2r\max(d_1,d_2)$. These are **unnormalized** squared Frobenius risks.

## Completion

For $m$ independent uniform entry draws with replacement and $D=d_1d_2>1$,
a rank-one spike of height $B$ and zero give identical conditional laws
when its cell is unseen. By the midpoint identity the worst expected
normalized squared error is at least $B^2(1-1/D)^m/(4D)$. Keep the
exact miss probability: for $D\ge2$ the log series gives
$m/(2D^2)\le -m\log(1-1/D)-m/D\le m/D^2$.
Thus replacing it by $e^{-m/D}$ costs a bounded factor for $m=O(D^2)$,
but overstates this lower bound by an unbounded factor for $m=D^3$.
The zero estimator gives upper bound $B^2$ under entrywise boundedness.
These bounds leave a gap. Unrestricted amplitudes give infinite risk
for every finite $m$. Incoherence and other sampling schemes change the class.

## Contamination

For iid draws from $(1-\epsilon)P+\epsilon Q$, assume only bounded clean
covariance $\preceq \sigma^2 I$ and unrestricted mean and contaminant.
For $0<\epsilon<1$ the event that every observation comes from a fixed
point-mass contaminant has probability $\epsilon^n$. Clean point masses
at $\pm A e_1$ have that same conditional experiment, giving squared
risk at least $\epsilon^n A^2$. Let $A$ diverge. Finite high-probability
guarantees need not imply finite worst-case MSE. Bounded location, restricted
contaminants or a deterministic cap on replacements require a new analysis.

## Classification

[Audibert and Tsybakov (2007)](https://arxiv.org/pdf/0708.2321#page=10),
Theorems 3.3 and 3.5, concern their full class $\mathcal P_\Sigma$:
regular compact support with marginal density bounded above and away from
zero there, Holder regression and $P(0<|\eta(X)-1/2|\le t)\le C_0t^\alpha$.
The margin inequality is for every $t>0$ and excludes ties. Local
polynomial regression at scale $q^{-1}$, $q\asymp n^{1/(2\beta+d)}$,
gives exponential pointwise tails at error scale $\delta=q^{-\beta}$.
For $0<|\eta-1/2|\le\delta$, excess risk is at most
$2C_0\delta^{1+\alpha}$. On successive doubled bands the analogous
bound gains a factor $C\exp(-c4^j)$ from the error needed to flip a
label. Summation gives $O(n^{-\beta(1+\alpha)/(2\beta+d)})$.

**Check richness for the converse.** Require $\alpha\beta\le d$ and
fixed class constants admitting the following hypercube for all large
integer $q$ (compare Section 6.2). The marginal may change with $q$,
not with the signs. There are $m\asymp q^{d-\alpha\beta}$ disjoint active
cores of mass $p\asymp q^{-d}$ each, regression $1/2\pm a\delta$ on
each core, ties elsewhere on the support, smooth transitions off support.
Check the Holder radius, uniform support regularity, density bounds,
$m\ge1$ and $mp\le C_0(a\delta)^\alpha$ with fixed $a>0$. Neighboring
samples have KL at most $Cnp a^2\delta^2$, small by increasing the
constant in $q$. Averaging the two signs at each core, pointwise
testing bounds the mean error probability below by a constant. Integrate
with weight $2a\delta$ and sum: excess risk is at least $c m p a\delta$,
matching the upper order. Do not transfer this construction to a fixed
uniform marginal without checking membership.

**A degenerate boundary class.** Take $d=\alpha=\beta=1$, Lipschitz
constant one, density between $1/2$ and $2$ on a compact support occupying
at least half of each radius-$r$ ball centered there for $r\le1/2$,
and $C_0=1/10$. If $M=\max_{\rm support}|\eta-1/2|>0$, the ball of
radius $M/2$ at a maximizer has mass at least $M/4$ and only positive
gaps at most $M$. This contradicts the margin bound $M/10$.
Thus only ties are possible, and minimax excess risk is zero. Uniform
design on the unit interval with $\eta=1/2$ shows nonemptiness.
