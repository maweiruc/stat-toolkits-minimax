# Building both bounds from the same obstruction

Use the relevant calculation when a proof stalls. These are direct
derivations for the stated experiments, not extra steps for every problem.

## From residual bias to a hard pair

Observe $Y=A\theta+\sigma Z$ in finite dimensions, $Z\sim N(0,I)$,
with known matrix $A$ of any rank and known $\sigma>0$. Estimate $c^\top\theta$
under squared loss on a known nonempty compact convex set $K$.
Use **half-differences** $H=(K-K)/2$, not perturbations about zero.
For $h\in H$ put

$$
s(h)=\sigma^2+\|Ah\|^2,\qquad
V(h)=\frac{\sigma^2(c^\top h)^2}{s(h)}.
$$

**Lower.** Write $h=(x-y)/2$ with $x,y\in K$, $m=(x+y)/2$.
Both $m\pm t h$ belong to $K$ for $t=\sigma/(2\sqrt{s(h)})$.
Their KL is $2t^2\|Ah\|^2/\sigma^2\le 1/2$ and their squared target
gap is $V(h)$. Thus [two points](lower.md#invisible-directions-and-two-points)
give $R^*\ge V(h)/16$ for **any** such direction.

**Upper.** Maximize $V(h)$ over $H$, taking $c^\top h\ge0$ by symmetry.
If the maximum is zero the target is constant. Otherwise set

$$
b=\frac{(c^\top h)Ah}{s(h)},\qquad r=c-A^\top b.
$$

The estimator $b^\top Y$ plus the midpoint of the range of $r^\top\theta$
on $K$ has worst absolute bias $\max_{u\in H}r^\top u$. This is $r^\top h$:
the derivative of $V$ at $h$ toward any $u\in H$ is
$2\sigma^2(c^\top h)r^\top(u-h)/s(h)\le0$ by convexity of the domain.
Hence its worst MSE is
$(r^\top h)^2+\sigma^2\|b\|^2=V(h)$. This brackets $R^*$ between
$\max_H V/16$ and $\max_H V$, not necessarily at the affine risk.

Starting instead with a proposed $b$, search its worst-bias face for an
$h$ satisfying the displayed equation for $b$. That equality and the
face condition suffice for the same match. A residual maximizer alone
need not work: for $A=(4,0)$, $c=(3,1)^\top$, $\sigma=1$ and
$K=[1,3]\times[2,4]$, $b=3/4$ exposes the entire face $h_2=1$.
Solving for $h_1$ gives $h_1=3/16$, $t=2/5$ and $V(h)=25/16$.
The unscaled corner $h=(1,1)^\top$ costs KL $32$; even after scaling
it gives only $V(h)=16/17$.
For $K=\{-1,1\}$ even the shrunken endpoints need not exist. Do not
replace a nonconvex class by its hull for the lower bound.

## From failed moment equations to indistinguishable laws

Let $P$ be a known finite column-stochastic matrix. Each of $n$ iid draws
samples a fresh latent label $j$ from an unknown probability vector $\pi$,
then a category from $P_{\cdot j}$. Only the category is observed. For target
$t^\top\pi$, averaging category scores $b$ has worst MSE at most

$$
\|t-P^\top b\|_\infty^2 + (\max b-\min b)^2/(4n)
$$

by conditioning and the bounded range. Try solving $P^\top b=t$.
If impossible, the orthogonal complement of the row space gives
$Pv=0$ with $t^\top v\ne0$. Columns sum to one, so the positive and
negative parts of $v$ have equal mass $a>0$. On the full simplex,
$v_+/a,v_-/a$ give identical product laws and target gap $|t^\top v|/a$.
The worst MSE is at least a quarter of the squared gap. With constraints
find two admissible distributions along this direction or drop the bound.

For instance, draw $p$ on $\{0,1/2,1\}$ and target $E p^2$. For one
Bernoulli trial per draw, $v=(1,-2,1)^\top$ annihilates both outcome
rows. The point mass at $1/2$ and equal mass at $0,1$ have target gap
$\Delta=1/4$. With **two** conditionally independent trials per draw,
the indicator of two successes is unbiased. Matching selected moments
is not matching the full observation law. With one latent draw shared
across the sample, compare [mixtures of products](lower.md#composite-alternatives)
instead.

## When a single scale misses a logarithm

For independent $Y_j\sim N(\theta_j,\sigma_j^2)$, $1\le j\le J$,
estimate $\sum_j a_j\theta_j$ with known weights and known positive variances.
The plug-in variance is $v=\sum_j a_j^2\sigma_j^2>0$. Spend information
across coordinates in proportion to their variance contributions:
take $h_j=a_j\sigma_j^2/(2\sqrt v)$. If **both** $\pm h$ are admissible,
KL is $2\sum_j h_j^2/\sigma_j^2=1/2$ and the squared gap is $v$.
This proves MSE order $v$, not merely the largest summand.

For $J=\lfloor\log_2 n\rfloor\ge1$, $a_j=1$, $\sigma_j^2=1/n$ and
$|\theta_j|\le1$, this gives $J/n$. Change only the class to
$\|\theta\|_1\le1/\sqrt n$: the proposed shift costs $\sqrt{J/n}/2$
in that norm and fails for $J>4$. Zero now costs at most $1/n$, matched
in order by $\pm e_1/(2\sqrt n)$ (KL $1/2$, squared gap $1/n$).
Separate feasible shifts cannot always be added.
