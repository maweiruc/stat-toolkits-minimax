# Nonlinear observed-data functionals

Source: [Robins, Tchetgen Tchetgen, Li and van der Vaart (2009),
Semiparametric minimax rates](https://doi.org/10.1214/09-EJS479),
Electronic Journal of Statistics 3, 1305-1321. Distinguish the paper's
root-MSE convention from squared risk. In the two mixture examples the variables except
covariates are binary, observations iid, $Z$ in the unit cube, and
marginal conditional probabilities uniformly interior. Fix radii large enough to contain the
indicated perturbations.

## Known propensity

For $(Z,A,AY)$, $Y\perp A\mid Z$, known $\pi(Z)=P(A=1\mid Z)\ge c>0$
and bounded $Y$, average $AY/\pi(Z)$. Conditioning gives $EY$ and
bounded second moment gives MSE $O(n^{-1})$. In the constant Bernoulli
outcome submodel, compare $1/2$ and $1/2+t/\sqrt n$ at the same design
and propensity. Even complete-data KL is $O(t^2)$, so data processing
and Le Cam give matching MSE. The oracle estimator is unavailable with
unknown propensity.

## Missing response

Section 3 uses $a=1/\pi$, $b=E(Y\mid Z)$, $g=f_Z/a$,
$\int ag=1$, $EY=\int abg$. The smoother density nuisance here is
**not** $f_Z$. Use their larger model with Holder orders
$\alpha,\beta,\gamma$ for $a,b,g$, respectively, $g$ bounded below.
Theorem 3.1 gives a lower bound already with $g=1/2$. For $A=0$
the observed density is $(a-1)g$; for $A=1$, the two cells have
densities $bg,(1-b)g$. They are affine in the separate perturbations.

## Conditional covariance

Section 4 observes $(Z,A,Y)$ jointly. Now $a=E(A\mid Z)$,
$b=E(Y\mid Z)$ and $f=f_Z$ has order $\gamma$ and positive lower
bound. Use the paper's unrestricted conditional association in the larger
model, **not** conditional independence. Theorem 4.1 bounds estimation
of $\chi=\int abf$, with $f=1$ in the lower submodel. The requested
functional is $E(AY)-\chi$. The empirical mean of $AY$ has MSE $O(1/n)$.
Subtract in either direction and apply the triangle inequality in RMSE:
the transfer loses at most $O(n^{-1/2})$, negligible in the slow regime.
A lower submodel can keep $P(A=Y=1\mid Z)=1/4$ fixed and vary $a,b$
near $1/2$. The remaining probabilities are $a-1/4,b-1/4,5/4-a-b$,
positive and affine. The induced association is smooth of order at least
$\min(\alpha,\beta)$ for small smooth perturbations.

## Mixture proof

Theorem 2.1 applies to product priors on cell labels, identical
cell masses $p_j$ under both experiments for every label, and densities
on each cell depending only on its own label. Let $p,q$ be prior averages
of the one-observation densities $p_\lambda,q_\lambda$.
For each difference $D=p_\lambda-p,q_\lambda-p_\lambda,q-p$ take
$\max_j\sup_\lambda p_j^{-1}\int_{C_j}D^2/p_\lambda$ to get $A,B,D_0$
respectively. Require $0<c\le p_\lambda\le C<\infty$ almost everywhere
for **every** label vector, uniformly in the partition size and sample
size, relative to a common dominating measure. Bounds on the mixture
$p$ alone do not suffice. If $\max_j np_j(1\vee A\vee B)$ is bounded,
the affinity of the two mixtures of products is at least

$$
1-C n^2\max_j p_j (B^2+AB)-C n D_0.
$$

Lemmas 5.1 and 5.2 factor over cell counts and bound the local affinities.
Proposition 6.1 connects convex-hull testing to estimation: disjoint target
intervals with gap $\Delta$ and affinity bounded below imply MSE
$\gtrsim\Delta^2$ by TV and nearest-target decoding.

Use $k$ equal cubes, independent fair signs and scaled copies of a smooth
zero-integral bump compactly supported inside the unit cube with unit
squared integral. Perturb the coarser
nuisance around its baseline first, then add the smoother one with the
**same signs**. For missing response the baselines are $2,1/2$;
for covariance both are $1/2$. Heights are small multiples of
$k^{-\alpha/d}, k^{-\beta/d}$. The same small amplitude works for all
signs: rescaling by $k^{1/d}$ preserves the required Holder bounds after
multiplying by these heights. With Lebesgue measure times counting
measure on the possible observed cells, the unperturbed densities are
$(1/2,1/4,1/4)$ and $(1/4,1/4,1/4,1/4)$ respectively. By the affine
formulas, small perturbations keep every $p_\lambda$ between $1/8$ and
$1$ (also true for $q_\lambda$). Zero means preserve masses $p_j=1/k$
and normalization; the cross term gives a deterministic gap
$\asymp k^{-(\alpha+\beta)/d}$. Affinity uses the affine likelihoods
above: $D_0=0$, $A\lesssim k^{-2\min(\alpha,\beta)/d}$ and
$B\lesssim k^{-2\max(\alpha,\beta)/d}$. For
$S=\alpha+\beta<d/2$, take $k\asymp n^{2d/(2S+d)}$ with large constant,
rounded to a grid power. Then $n/k$ is bounded and $n^2 k^{-1-2S/d}$
is small. This proves the lower RMSE $n^{-2S/(2S+d)}$.

## Matching upper bound with a fixed density factor

Here is a direct argument for two narrower experiments, without a density
pilot or a higher-order theorem. Keep the other nuisance functions unknown.
Let $\mu$ and observed multipliers $U,V$ be:

- Missing response: $d\mu=g\,dz$ with known $g=1/2$, $U=1$, $V=AY$.
  The design density $f_Z=ag$ is still unknown. In particular this
  does **not** give the estimator the propensity.
- Conditional covariance: known $d\mu=f\,dz=dz$, $U=A$, $V=Y$.

In either experiment $E[U\phi(Z)]=\int a\phi\,d\mu$ and
$E[V\phi(Z)]=\int b\phi\,d\mu$. In the first case the second identity
uses conditional independence. Use an orthonormal cell polynomial basis
in $L^2(\mu)$ of degree at least $\lceil\max(\alpha,\beta)\rceil$,
rank $m\asymp h^{-d}$ and projection kernel $K_m$. Estimate the product by

$$
T_m=\frac{1}{n(n-1)}\sum_{i\ne j} U_i K_m(Z_i,Z_j)V_j.
$$

Independence across observations gives expectation
$\langle\Pi_m a,\Pi_m b\rangle_\mu$. By orthogonality the omitted term
is $\langle a-\Pi_m a,b-\Pi_m b\rangle_\mu$. Taylor approximation and
Cauchy-Schwarz bound it by $Ch^{\alpha+\beta}$. For the symmetrized
kernel the conditional mean is
$(U\Pi_m b(Z)+V\Pi_m a(Z))/2$. Its second moment is bounded uniformly
because the multipliers and $dP_Z/d\mu$ are bounded and projection
contracts $L^2(\mu)$. The full kernel's second moment is $O(m)$ by
$\iint K_m^2\,d\mu\,d\mu=m$. The [pair decomposition](../../methods/upper.md)
then yields MSE at most $C(m^{-2S/d}+1/n+m/n^2)$.

For $S=\alpha+\beta<d/2$ choose $m\asymp n^{2d/(2S+d)}$ by rounding
the number of cells per axis. Even when $m>n$ the kernel is known;
there is no empirical Gram inversion. This gives $n^{-4S/(2S+d)}$ MSE.
For conditional covariance use the empirical mean of $AY$ minus $T_m$;
the added squared error costs $O(1/n)$ even without independence.
The preceding mixture submodels have exactly these fixed factors,
so the bounds match. With unknown $\mu$ this kernel is unavailable.
The next section replaces it for the larger class.

## Upper conditions

Put $S=\alpha+\beta<d/2$, $\rho=2S/(2S+d)$,
$\lambda=1-2\rho=(d-2S)/(d+2S)$ and $\eta=\gamma/(2\gamma+d)$.
For the larger models assume fixed positive smoothness and fixed class
bounds on the unit cube, including overlap, interior means and a density
factor bounded above and away from zero. Require the strict inequality

$$
\eta>\lambda\max(\alpha,\beta)/d. \tag{3.1}
$$

The 2009 paper reports upper results before Theorems 3.1 and 4.1;
those theorems themselves give lower bounds. Compare the higher-order
construction in [Robins et al. (2008), Theorem 4.6](https://arxiv.org/pdf/0805.3040#page=58)
and the missing-response conditional bias and variance in
[Robins et al., Theorem 9.1 and Corollary 9.1](https://arxiv.org/pdf/1512.02174v3#page=29).
Their (9.11) is the displayed condition; their (9.9) uses rank
$n^{1+\lambda}$. Neither a conditional stochastic order alone nor
the name of an influence function proves an unconditional uniform MSE.
Here is a separate proof using the same idea of restricting pairs of
large ranks. It works for both experiments without identifying their laws.

### Weighted moments and pilot

Write $g=f_Z$ for covariance only. With $\mu(dz)=g(z)\,dz$, use the
following **observed** variables:

| Target product | $W$ | $U$ | $V$ |
| --- | --- | --- | --- |
| Missing response | $A$ | $1$ | $AY$ |
| Conditional covariance product | $1$ | $A$ | $Y$ |

For bounded $v$, $E[(W,U,V)v(Z)]=\int(1,a,b)v\,d\mu$.
Thus we need $\int ab\,d\mu$; the covariance then subtracts this
from $E[AY]$. In both models the design density is uniformly bounded.

On a separate fold estimate $g$ by projecting the empirical measure
weighted by $W$ onto piecewise polynomials of degree $\lceil\gamma\rceil$
on cubes of side $h\asymp(\log n/n)^{1/(2\gamma+d)}$ (round the mesh).
Clip to the known positive lower and upper bounds. Uniformly, except
on an event of probability $O(n^{-3})$,

$$
\delta=\|g/\hat g-1\|_\infty\le C(\log n/n)^\eta .
$$

Indeed Taylor approximation gives sup bias $O(h^\gamma)$ by the local
projection bound below. Each Lebesgue-orthonormal local coefficient is
an average of variables bounded by $Ch^{-d/2}$ with bounded variance.
Bernstein and a union bound over $O(h^{-d})$ coefficients give maximum
error $O(\sqrt{\log n/n})$ since $nh^d\gg\log n$; only a fixed number
contribute at each point, with basis height $O(h^{-d/2})$. Clipping
cannot increase the error. Condition on a good pilot until the last step.

### Two resolutions and a matrix identity

Use nested dyadic cell polynomials of fixed degree at least
$\lceil\max(\alpha,\beta)\rceil$. Choose a low space $L$ of rank
$\asymp n$ and a fine space $F$ of rank $k\asymp n^{1+\lambda}$.
The level spaces are deterministic; use a basis $\phi$ of $F$ orthonormal for
$\hat g\,dz$ adapted to the nesting. Write $F=L\oplus H$ in this metric.
The projection at any complete level of rank $r$, for either weight,
has kernel bounded by $Cr$ on a common cell and zero across cells:
rescale a fixed polynomial basis, whose weighted Gram eigenvalues lie
between fixed positive constants. Hence these projections are bounded
on $L^\infty$ and $L^2$, as are differences of two levels. Their kernel
rows have squared integral at most $Cr$. Taylor approximation gives
sup error $O(r^{-s/d})$ for order $s=\alpha,\beta$.

With expectations conditional on training, let $x=E[U\phi]$,
$y=E[V\phi]$, $G=E[W\phi\phi^T]=I+D$.
Here $D$ represents multiplication by $g/\hat g-1$ followed by projection,
so $\|D\|_{\rm op}\le\delta$. The product of the two true $L^2(\mu)$
projections onto $F$ integrates to $x^T G^{-1}y$; orthogonality makes
the omitted error $O(k^{-S/d})=O(n^{-\rho})$. Define

$$
P=G_{LL}^{-1},\qquad u=x_H-G_{HL}P x_L,\qquad
v=y_H-G_{HL}P y_L .
$$

Block elimination gives

$$
x^TG^{-1}y=x_L^TP y_L+
u^T(G_{HH}-G_{HL}P G_{LH})^{-1}v .
$$

If $a_L$ is the true weighted projection onto $L$, then $u$ consists
of the high coefficients of $(a-a_L)g/\hat g$ in the pilot metric.
Thus $\|u\|\lesssim n^{-\alpha/d}$ and likewise
$\|v\|\lesssim n^{-\beta/d}$. The high inverse is
$I_H-D_{HH}+O_{\rm op}(\delta^2)$ by the geometric series, since the
cross blocks cost $O(\delta)$ each. The resulting product error is
$O(n^{-S/d}\delta^2)=o(n^{-\rho})$ because
$\rho-S/d=\lambda S/d<2\eta$.

### Which high pairs to retain

Split $H$ into differences of successive dyadic levels. Index a band
by $i=d\ell$ for the $\ell$-th level above $L$, so its rank is
comparable to $n2^i$.
The preceding residual representation and orthogonality to $L$ give

$$
\|u_i\|\lesssim n^{-\alpha/d}(2^{-i\alpha/d}+\delta).
$$

Indeed the part without the multiplier error projects $a-a_L$ onto
the band, so $a_L$ drops out and approximation at the preceding level
suffices. The multiplier error costs $\delta\|a-a_L\|_{L^2(\hat g)}$.
Use the analogous bound for $v_j$ with $\beta$.

Choose $0<\tau<\lambda$ so small that
$\eta>[\lambda\max(\alpha,\beta)+\tau\min(\alpha,\beta)]/d$.
Keep $u^Tv$ whole. In $u^TD_{HH}v$ keep just pairs with
$2^{i+j}\le n^{\lambda-\tau}$. There are $O(\log^2 n)$ pairs in all.
For each discarded pair the absolute error is at most

$$
C n^{-S/d}\delta
\left(n^{-(\lambda-\tau)\min(\alpha,\beta)/d}+\delta\right).
$$

Even after summing this is $o(n^{-\rho})$ by the two strict inequalities
above. Finally replace every $P$ by $\sum_{t=0}^J(-D_{LL})^t$ with
fixed $(J+1)\eta>\rho$. Bounded moments $x,y$ in Euclidean norm and
the operator bounds give error $O((1+\log^2 n)\delta^{J+1})$.
This controls the bias without knowing either regression function.

### Feasible estimator and conditional variance

Write $P_J=\sum_{t=0}^J(-D_{LL})^t$ and let $u_J,v_J$ replace $P$
by $P_J$ in the residuals above. The polynomial to estimate is

$$
x_L^T P_J y_L + u_J^T v_J -
\sum_{2^{i+j}\le n^{\lambda-\tau}} (u_J)_i^T D_{ij} (v_J)_j .
$$

Expand it using $G_{HL}=D_{HL}$. Each term is a chain from $x$ to
$y$, with a projection space on each link and a $D$ block at each
interior vertex. Use separate independent folds of size $\asymp n$
for successive vertices, reusing folds across terms. Replace endpoints
by averages of $U\phi,V\phi$ and interior blocks by averages of
$W\phi\phi^T-I$ restricted to their two incident spaces. Products have
exactly the required conditional expectations. The fixed maximum chain
length needs only a fixed number of folds. Neither $G$ nor a sample
Gram inverse at rank $k$ is needed.

### Projection-chain variance lemma

Condition on the pilot. Consider one expanded chain as above with a
fixed number $m\ge2$ of vertices, **a distinct independent fold per
vertex** of size $n_t\asymp n$, and bounded $U,V,W$. Number the links
$1,\ldots,m-1$ from left to right; link $t$ joins vertices $t,t+1$.
Its kernel $K_t$ projects in $L^2(\hat\mu)$, $d\hat\mu=\hat g\,dz$,
has rank $r_t$, uniformly bounded $L^\infty$ operator norm and
$\sup_z\int K_t(z,z')^2\,d\hat\mu(z')\le C r_t$. Assume
$dP_Z/d\hat\mu$ is bounded. These bounds hold here for levels, bands
and the entire high space $H$ by the cell estimates above.

Expand the product of fold averages into means and centered errors.
For $J_0=\{t_1<\cdots<t_p\}$ nonempty, let $T_{J_0}$ use centered errors
at just these vertices and means elsewhere. Then

$$
E[T_{J_0}^2\mid\hat g]\le C_m\,n^{-p}
\prod_{a=1}^{p-1}r_{t_a}.
$$

**Centering.** The kernel $H_{J_0}$ of this product average has conditional
mean zero in each of its $p$ arguments separately. In the second moment,
an index that differs across the two copies in any fold leaves a lone
centered variable. Thus only identical tuples survive and the second
moment is exactly $\|H_{J_0}\|_{L^2(P_O^{\otimes p})}^2/\prod_{t\in J_0}n_t$,
where $P_O$ denotes the observation law. To bound the numerator,
replace centered factors by raw ones: applying $I-E_t$ in each selected
variable recovers $H_{J_0}$ and contracts the norm. At a selected interior
vertex even the deterministic identity block vanishes under centering,
so the raw factor can be just $W\phi\phi^T$ on its incident spaces.

**Contracting paths.** At an unselected interior vertex the mean block
is still $D$, so the adjacent kernels compose through multiplication
by $e=g/\hat g-1$ in the pilot measure. An integrated endpoint starts
with the projection of $a g/\hat g$ or $b g/\hat g$, both bounded. Further
integrations on the outer paths preserve boundedness up to constants.
Between successive selected vertices $s<t$, the contracted kernel is

$$
B_{st}=K_s M_e K_{s+1}\cdots M_e K_{t-1},\qquad M_e v=e v,
$$

with $B_{s,s+1}=K_s$. For fixed first argument the initial row of $K_s$
has squared norm at most $Cr_s$. Each subsequent multiplication is
bounded and each projection contracts $L^2(\hat\mu)$. Consequently
$\sup_z\int B_{st}(z,z')^2\,dP_Z(z')\le C_m r_s$.

**Rank product.** Up to bounded endpoint functions and multipliers,
the raw kernel is the product of those $p-1$ paths. Integrate its square
from the rightmost selected vertex backwards. Each integration uses
the row bound for one path, charging only its first link. These are
distinct link positions even if their spaces coincide. For $p=1$ the
empty product is one. This proves the bound.

### Applying the lemma

All low links have rank $O(n)$. In a term without a retained pair,
$u_J^Tv_J$ uses the whole $H$ as a single high link, so at most one
rank in the product costs an extra $O(n^\lambda)$. For a retained
pair the two high ranks obey $r_i r_j\lesssim n^{2+\lambda-\tau}$
by the cutoff, and each is at most $C n^{1+\lambda-\tau}$.
Whether zero, one or both are charged, the extra factor is at most
$O(n^{\lambda-\tau})$. Thus the base cost $n^{-p}n^{p-1}=n^{-1}$
gives variance $O(n^{-1+\lambda})$ per no-pair term and
$O(n^{-1+\lambda-\tau})$ per retained pair term, since the number of
subsets per chain is fixed. Summing conditional standard deviations
over the bounded number of no-pair terms and $O(\log^2 n)$ pair terms
costs at most

$$
C n^{(-1+\lambda)/2}(1+n^{-\tau/2}\log^2 n)=O(n^{-\rho}).
$$

This allows reuse of folds **across** terms without treating those
terms as independent. Together with the bias bound it gives conditional
MSE $O(n^{-2\rho})$ on the good pilot event.

Clip the product estimate to $[0,1]$. This only reduces squared loss
and limits the bad-pilot contribution to $O(n^{-3})$. For covariance
subtract the product from the empirical cross moment as above.
Together with the fixed-factor lower submodels this proves minimax
MSE of order $n^{-4S/(2S+d)}$ in both larger models. At equality in
(3.1) the truncation argument loses its slack. For smaller $\gamma$
the same lower bound persists but this upper proof does not apply.
For $S\ge d/2$ check parametric feasibility separately.
