# 003. Weighted quadratic regression

## Claim and scope

Observe $Y_i=f(X_i)+\varepsilon_i$ on the unit cube. Take a fixed bounded
Holder ball of smoothness $\beta>0$ and radius $L>0$, including all small
constants, and a fixed known measurable $0\le w\le W$. Write
$R_n^*=\inf_T\sup_f E_f(T-\psi_w)^2$, where $\psi_w=\int w f^2\,dx$.
Specify any additional nuisance parameters in the supremum. The words
"regular design" and "Gaussian noise" leave the experiment incomplete.
An open region of positive weight does not determine a universal rate.

## A. Uniform random design, known variance

Let $X_i$ be iid uniform, with independent iid $N(0,\sigma^2)$ errors
independent of design and fixed known $\sigma^2>0$. Suppose $\int w>0$.

### Upper bound

A smoothed plug-in estimate can waste information. Conditioning on $X_i$
gives $E(Y_i^2-\sigma^2\mid X_i)=f(X_i)^2$. Therefore

$$
T=\frac1n\sum_i w(X_i)(Y_i^2-\sigma^2),\qquad E_f T=\psi_w.
$$

The conditional variance of the centered square is
$2\sigma^4+4\sigma^2 f(X_i)^2$. Total variance bounds the MSE by
$W^2(2\sigma^4+4\sigma^2 L^2+L^4)/n$. No smoothness of the weight or
lower bound on it over an open set is used.

### Lower bound

Take constants $f_0=c$ and $f_1=c+t/\sqrt n$ with $c,t>0$ sufficiently
small to stay in the ball. KL equals $t^2/(2\sigma^2)$, so TV is at most
$1/2$ for small $t$. The functional gap is
$\Delta=(2ct/\sqrt n+t^2/n)\int w$. Nearest-target testing gives risk at
least $\Delta^2(1-\mathrm{TV})/8$. Thus $R_n^*\asymp n^{-1}$ in every
fixed dimension for every fixed $\beta>0$.

If $\int w=0$, nonnegativity implies $w=0$ almost everywhere. The target
is identically zero and the zero estimator is exact. A weight supported on
a Lebesgue null set does not create a lower-dimensional integral. Surface
measure or weights varying with $n$ define different problems.

## B. A fixed grid changes identifiability

Keep the same known variance and iid errors. For fixed $d$ take
$G=\{1/N,\ldots,1\}^d$, $n=N^d$, $h=1/N$ and $I=\int w>0$.
The whole weight is known, so integrals against known polynomials on
cells are available; grid values of $w$ alone would not suffice.
Set $r=\lceil\beta\rceil-1$. Use bounded derivatives through order $r$
with order-$r$ derivatives $(\beta-r)$-Holder, including Lipschitz
continuity at integer smoothness.

### Upper bound

By the product rule $g=f^2$ has the same smoothness with bounded norm.
On each mesh cube interpolate $g$ by tensor Lagrange polynomials using
$r+1$ consecutive nodes per axis within $(r+1)h$ of the cube, one-sided
at the boundary. This is possible for $N\ge r+1$. Write the piecewise
interpolant as $P g=\sum_{x_i\in G}g(x_i)\ell_i$. Rescaling by $h$ leaves
finitely many stencils on a unit cube, so the cardinal functions are
uniformly bounded and each node affects only a bounded number of cells.
Since each stencil reproduces polynomials of total degree at most $r$,
subtracting a local Taylor polynomial bounds $\|P g-g\|_\infty$ by
$C h^\beta$ (the remainder has this bound on the entire stencil). Take

$$
a_i=\int w\ell_i\,dx,\qquad T_G=\sum_i a_i(Y_i^2-\sigma^2).
$$

Thus $|a_i|\le CW/n$, $E_f T_G=\int w P g$ and the absolute bias is
at most $CIh^\beta$. Independence bounds the variance by
$(2\sigma^4+4\sigma^2 L^2)\sum_i a_i^2=O(1/n)$.

### Lower bound

The constant path in A still costs order $1/n$. For a second pair choose
a smooth $0\le B\le1$ supported inside the unit cube, equal to one
except in a boundary strip of volume less than $I/(2W)$. Extend it
periodically. The exceptional volume is unchanged under $x\mapsto Nx$
modulo one, so $\int w(x) B(Nx)\,dx\ge I/2$. Set

$$
f_0=c,\qquad f_1(x)=c+a h^\beta B(Nx).
$$

Derivatives of the perturbation of order $j\le r$ cost $O(a h^{\beta-j})$;
the last Holder seminorm costs $O(a h^{\beta-r}N^{\beta-r})=O(a)$
by smooth periodicity. Small fixed $c,a>0$ ensure membership. All grid
values agree, yet the cross term gives a gap at least $caIh^\beta$.
Under identical laws the larger MSE is at least a quarter of the squared
gap. Hence $R_n^*\asymp n^{-1}\vee n^{-2\beta/d}$, with no log loss at
$\beta=d/2$.

For the unweighted grid target $n^{-1}\sum_i f(x_i)^2$, average the
debiased squares directly. Bias is zero, variance is $O(1/n)$ and the
constant path proves order $n^{-1}$. The invisible pair has zero gap.

## C. A related result with unknown variance

Shen, Gao, Witten and Han (2020), Section 4.3, Proposition 9, use the
design law as the integration measure. Take $d=1$, $w=1$, $X\in[0,1]$,
$Y=f(X)+\sigma\xi$ and $Q=\int f^2\,dP_X$. The pairs are iid;
$\xi$ is independent of $X$, centered with variance one. Use their
Section 2 class with unknown design, unknown bounded variance and
$E\xi^4\le C_\xi$. The design density is bounded above; at every small
scale $t>0$ the density of $X_1-X_2$ at $tu$ is bounded below on a
subset of $[-1,1]$ of uniformly positive length.

Require fixed class bounds admitting the lower submodels of Section 5.
In particular $C_\xi\ge3$ admits standard Gaussian errors. For
$0<\beta<1/4$ the class must also allow their moment-matching functions,
the two nearby variances and the designs uniform on the union of the
middle two thirds of $N$ equal cells, with $N\asymp n^{2/(4\beta+1)}$.
These densities are $3/2$ on that union. For this experiment the MSE is
of order $n^{-1}\vee n^{-8\beta/(4\beta+1)}$.

Indeed $Q=E Y^2-\sigma^2$. Subtract the variance estimator of Theorem 1
from the sample second moment, whose MSE is $O(1/n)$ by the moment
bounds. Conversely, subtracting any estimate of $Q$ from that moment
estimates the variance. The two minimax root risks therefore differ by
at most $O(n^{-1/2})$. Below the elbow, Theorem 2 gives the slower
variance lower bound. At and above it, use the constant path in A with
fixed admissible design and Gaussian variance; the same KL and gap
calculation applies because $P_X$ has mass one.

## Checks and limitations

At $d=1$, $\beta=1/8$, $w=1$, the MSE orders are:

- A, continuous integral: $n^{-1}$.
- B, continuous integral: $n^{-1/4}$.
- B, grid average: $n^{-1}$.
- C, expectation under the design: $n^{-2/3}$.

At $d=5$, $\beta=3/2$, B gives $n^{-3/5}$ for the integral and $n^{-1}$
for the grid average. The positive-weight results in A and B apply even
if the support has empty interior; constants can depend on $w$.

Case C is a comparison, not a solution for every unknown-variance Gaussian
submodel. Narrowing the distribution class can invalidate its lower bound.
One cannot infer the effect of changing variance knowledge alone from
these cases. For a different fixed design and irregular weight, bound
weighted quadrature error and construct undetectable perturbations for
that design before asserting a rate.

## Why the fourth-moment bound matters

This check changes the noise class in C, not the Gaussian model in A
or B. If $C_\xi=1$, then $E(\xi^2-1)^2=0$. Centering forces independent
fair signs for the errors. At $\beta=1/5$ the formula in C would give
$n^{-8/9}$, but the following estimator has uniform MSE $O(n^{-1})$.

### Enough disjoint pairs

Divide the unit interval into $m=\lceil n^{5/4}\rceil$ equal bins of
width $h=1/m$. Within each bin pair successive observations in index
order, ignoring a leftover observation. Let $M$ be the total number
of pairs and $p_j$ the bin masses. The density bound gives
$\max_j np_j=O(nh)=o(1)$. Just counting bins occupied twice yields

$$
E M\ge \binom{n}{2}\sum_j p_j^2(1-p_j)^{n-2}
\gtrsim n^2/m\asymp n^{3/4},
$$

since $\sum_j p_j^2\ge1/m$. Changing one design point changes $M$ by
at most one. The bounded differences inequality gives
$P(M<E M/2)\le\exp(-c n^{1/2})$ uniformly.

### Recovering the noise scale

Put $t=L h^{1/5}$, so each paired signal difference is at most $t$
in absolute value. Average $|Y_i-Y_j|/2$ over the pairs with
$|Y_i-Y_j|>2t$, using zero if none qualify. Denote this estimate by
$\hat\sigma$. For $\sigma\le3t/2$ it lies in $[0,2t]$, so the squared
error for $\hat\sigma^2$ is $O(t^4)=O(n^{-1})$.

For $\sigma>3t/2$ precisely the pairs with opposite signs qualify.
Conditional on the designs, their number $K$ is binomial with parameters
$M,1/2$. Except with probability $O(\exp(-c' n^{1/2}))$, we have
$M\ge E M/2$ and $K\ge M/4$ by the binomial tail bound.
Given the designs and the qualifying set, the orientations of the
opposite signs remain independent and fair. Thus each retained half-gap
is $\sigma$ plus an independent centered error of magnitude at most $t/2$.
The conditional MSE for $\hat\sigma$ is at most $t^2/(4K)$ on this event.
Both scales are uniformly bounded, so squaring is Lipschitz there and
the exceptional contribution is exponentially small. This gives MSE
$O(n^{-5/4})$ for $\hat\sigma^2$ in the large-scale case.

Subtract $\hat\sigma^2$ from the empirical second moment as in C. The
two MSE bounds suffice without independence. This upper bound alone
rules out transferring the slower lower bound to this noise class.

## Sources

A, B and the sign-noise check are direct derivations. C uses
[Shen et al., Sections 2, 4.3 and 5](https://arxiv.org/pdf/1902.10822#page=21).
