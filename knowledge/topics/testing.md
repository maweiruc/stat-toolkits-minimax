# Testing proofs

Use fixed type I and worst-case type II errors at most $1/4$ each.
A radius is measured in the stated norm. Below, choose a sufficiently large
constant for achievability and a small one for impossibility. If the
alternative mixture has chi-square divergence smaller than one, TV is
less than $1/2$ and no test can meet both targets.

## Sobolev sequence

In independent $Y_j=\theta_j+n^{-1/2}Z_j$, $j\in\mathbb N^d$, test zero
over a radius-$L$ weighted ellipsoid with weights $\|j\|^{2\beta}$.
Sum $Y_j^2-1/n$ over the first box of side $J$. For $m=J^d$ retained
coordinates and retained energy $S$, expectation is $S$ and variance
$2m/n^2+4S/n$. The omitted energy is at most $L^2J^{-2\beta}$.
Threshold at a large multiple of $\sqrt m/n$. Chebyshev controls both
errors if squared signal exceeds a larger multiple of
$J^{-2\beta}+\sqrt m/n$. Choose $J\asymp n^{2/(4\beta+d)}$.
Conversely put independent signs of size $a=cJ^{-\beta}/\sqrt m$ in
the box. Small $c$ ensures membership, norm $cJ^{-\beta}$, and mixture
likelihood second moment $\cosh(na^2)^m\le\exp(mn^2a^4/2)$ close to one.
Take the square root of the energy threshold to report the radius.

## Discrete uniformity

For $d\ge2$ categories, average the kernel
$K(x,y)=d\,1\{x=y\}-1$ over distinct pairs. Its mean is
$D=d\sum(p_j-1/d)^2\ge\|p-u\|_1^2$.
The conditional expectation is $dp_x-1$, with second moment at most
$D(1+\sqrt{dD})$ since $d\max p_j\le1+\sqrt{dD}$.
The kernel second moment is at most $C d(1+D)$. Counting pairs with
one or two shared indices gives variance bounded by
$C[D(1+\sqrt{dD})/n+d(1+D)/n^2]$.
For $\sqrt d/n=o(1)$, threshold at a large multiple of $\sqrt d/n$.
Chebyshev works at zero and at all $D$ above a sufficiently larger
multiple, by dividing the variance by $D^2$.

For the converse, pair categories and change each pair by
$\pm a/d,\mp a/d$ with independent fair signs, leaving the last cell
unchanged if odd. The L1 gap is $2\lfloor d/2\rfloor a/d$.
For two independent sign vectors the product likelihood cross moment
under the null is $(1+(2a^2/d)\sum_j v_j v'_j)^n$.
Use $1+x\le e^x$ and $\cosh t\le e^{t^2/2}$ to bound the mixture
second moment by $\exp(Cn^2a^4/d)$. Take $a=c d^{1/4}/\sqrt n$.
This radius corresponds to sample size of order $\sqrt d/a^2$.

## Continuous uniformity

On the unit cube take a Holder density ball of fixed radius strictly
above the uniform norm. Let $K$ be the projection kernel for the cell
polynomial space of [001](../../examples/problem_001/solution.md) minus
the constant projection. Its rank is $m\asymp h^{-d}$. The pair average
has mean $S=\|\Pi(p-1)\|_2^2$, variance at most $C(S/n+m/n^2)$:
the conditional mean has second moment bounded by $\|p\|_\infty S$
and the kernel second moment by $\|p\|_\infty^2 m$. Projection bias
squared is $O(h^{2s})$. Since $\|p-1\|_2\ge\|p-1\|_1$, the preceding
threshold argument works at radius $C h^s$ when
$h^{2s}\asymp h^{-d/2}/n$. Ordinary bins alone may waste higher smoothness.

For the lower bound perturb one by signed disjoint scaled copies of a
smooth, nonzero zero-integral bump $B$ of height $c h^s$ and width $h$
in every cell. Small $c$ ensures positivity, unit mass and smoothness,
with L1 gap $ch^s\int |B|$. The same product likelihood calculation as
above replaces $2a^2/d$ by $c^2 h^{2s+d}\int B^2$ over $h^{-d}$
signs. The second moment is at most $\exp(Cc^4 n^2h^{4s+d})$,
close to one at $h\asymp n^{-2/(4s+d)}$ for small $c$.
