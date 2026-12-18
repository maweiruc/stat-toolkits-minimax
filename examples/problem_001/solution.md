# 001. Global regression on a regular design

## Claim and scope

Take a fixed dimension $d$, fixed positive $L,\sigma,\beta$, and independent
$N(0,\sigma^2)$ errors independent of the design. We prove the claim for
iid uniform design on the unit cube and separately for the equally spaced
Cartesian grid $\{1/N,\ldots,1\}^d$ with $n=N^d$ points. Use Lebesgue
loss. Let $r=\lceil\beta\rceil-1$;
the isotropic Holder ball bounds derivatives through order $r$ and imposes
a $(\beta-r)$-Holder bound on derivatives of order $r$, including a bound
on $f$ itself. The estimator may use $\beta$.

$$
R_n^*=\inf_{\hat f}\sup_f E_f\int(\hat f-f)^2 dx
\asymp n^{-2\beta/(2\beta+d)}.
$$

Constants may depend on these fixed quantities. At $\beta=d=2$ the
exponent is $2/3$. The word "regular" alone does not specify either experiment.

## Upper bound

Partition into $m=h^{-d}$ cubes with reciprocal integer side
$h\asymp n^{-1/(2\beta+d)}$. Use all polynomials of total degree at most
$r$ separately on each cube, with fixed dimension $D$ per cube. Taylor
approximation on each cell gives sup error at most $CLh^\beta$, including
on boundary cells, so the squared projection bias is at most $CL^2h^{2\beta}$.

For iid uniform design choose a Lebesgue orthonormal basis $\phi_j$ of
this space. Estimate $\langle f,\phi_j\rangle$ by
$n^{-1}\sum_i Y_i\phi_j(X_i)$. It is unbiased and has variance at most
$(L^2+\sigma^2)/n$ by orthonormality. Parseval adds the variances without
requiring independent coefficients. Thus the risk is at most
$C(h^{2\beta}+1/(nh^d))$.

On a grid use cellwise least squares instead. After rescaling each cell to
the unit cube the empirical polynomial Gram matrices converge uniformly
to the positive definite Lebesgue Gram matrix by Riemann summation
($Nh\to\infty$, fixed degree). Each cell contains $\asymp nh^d$ points.
In these local coordinates the deterministic Taylor residual changes each
fitted coefficient by $O(h^\beta)$ by bounded inverse Gram matrices, and
the noise covariance is bounded by $C\sigma^2/(nh^d)$ times the identity.
Integrating and summing with cell volumes gives the same risk. The chosen
$h$ balances the terms.

## Lower bound: one construction, two distinct comparisons

Fix a nonzero smooth bump $B$ compactly supported inside the unit cube.
For cell origins $z_j$ set
$f_v(x)=a h^\beta\sum_{j=1}^m v_j B((x-z_j)/h)$ with binary $v$.
Supports stay a fixed fraction of $h$ apart. Scaling each derivative costs
$h^{-1}$ per order, and the final Holder seminorm costs $h^{-(\beta-r)}$.
Thus small fixed $a$ ensures membership uniformly in $v,h$. One changed
bit contributes exactly $\delta^2=a^2 h^{2\beta+d}\int B^2$ to squared loss.

For iid uniform design, average the conditional Gaussian KL over the
common design law. The joint KL is exactly
$n\|f_v-f_u\|_2^2/(2\sigma^2)=n\delta^2 H(v,u)/(2\sigma^2)$,
where $H$ is Hamming distance. For the fixed grid, KL is
$\sum_i(f_v(x_i)-f_u(x_i))^2/(2\sigma^2)$. Only here do we count at
most $Cnh^d$ points per changed cell, each with squared difference at
most $Ca^2h^{2\beta}$. Both KLs are bounded by $Cna^2h^{2\beta+d}H(v,u)$.

- **Assouad.** For neighbors the KL is at most $Cna^2h^{2\beta+d}$.
  Choose $a$ small so TV is at most $1/2$ by Pinsker. Decode each cell by
  the closer of its two functions. A wrong bit costs at least $\delta^2/4$.
  Pairing neighbors under the uniform prior forces average bit error at
  least $1/4$, hence risk at least $m\delta^2/16$.
- **Fano.** Greedy deletion of Hamming balls of radius $\lfloor m/8\rfloor$
  gives $\log M\gtrsim m$ (binary entropy at $1/8$ is below $\log 2$).
  Squared separation is at least $m\delta^2/8$. Average KL to zero is
  at most $Cna^2h^{2\beta}$, a small fraction of $\log M\asymp h^{-d}$
  for the same bandwidth and sufficiently small $a$. Fano bounds decoding
  error away from zero, so nearest-codeword decoding gives the same order.

## Checks and sources

Both comparisons yield $m\delta^2\asymp h^{2\beta}$, matching the
upper bound without logs. A lone bump would give only $\delta^2$ for
this loss. A pointwise target changes that separation, even when the final
exponent agrees. A Cartesian product alone does not ensure coverage: if all first
coordinates lie in $[0,1/2]$, a fixed nonzero smooth bump in the other
half and zero have identical observation laws but constant separation.
For irregular grids check coverage and Gram stability again. This is
a direct derivation using the [testing inequalities](../../methods/lower.md).
