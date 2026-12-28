# Proof checkpoint

- Known fixed bounded nonnegative weight, squared scalar loss. Zero integral
  implies zero risk for the Lebesgue target under any design.
- For $\int w>0$, iid uniform design and independent iid Gaussian errors
  of fixed known positive variance give MSE order $n^{-1}$ by a debiased
  square and a constant path.
- Equally spaced Cartesian grid $n=N^d$, fixed $d$, $\beta>0$, known
  positive variance and iid Gaussian errors: the unweighted grid average
  has MSE order $n^{-1}$. For $\int w>0$ the continuous integral has order
  $n^{-1}\vee n^{-2\beta/d}$ by interpolation with known weighted cell moments
  and an invisible periodic perturbation.
- Unknown variance: Proposition 9 compares a different class and measure
  ($d=1$, $w=1$, target $E f(X)^2$). Allow Gaussian errors; for
  $0<\beta<1/4$ also allow the Section 5 varying designs and perturbations.
  A fourth-moment cap of one forces fair signs; at $\beta=1/5$ disjoint
  pairs give MSE $O(n^{-1})$. Recheck other designs or varying weights.
- Exports: [TeX](solution.tex), [PDF](solution.pdf).

[Detailed proof](solution.md)
