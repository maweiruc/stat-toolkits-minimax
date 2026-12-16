# Proof checkpoint

- Known fixed bounded nonnegative weight, squared scalar loss. Zero integral
  implies zero risk for the Lebesgue target under any design.
- Positive integral and known variance: uniform random design has MSE
  order $n^{-1}$ by a debiased square and a constant path.
- Equally spaced Cartesian grid $n=N^d$, fixed $d$, $\beta>0$: continuous weighted
  integral has order $n^{-1}\vee n^{-2\beta/d}$ by local interpolation
  and an invisible periodic perturbation. Use cell integrals of the weight.
  The unweighted grid average still has order $n^{-1}$.
- Unknown variance: Proposition 9 concerns a different supremum and measure.
  For $w=1$ require the Section 5 lower submodels, including standard
  Gaussian errors and the varying designs. A fourth-moment cap of one
  forces fair signs; at $\beta=1/5$ disjoint pairs give MSE $O(n^{-1})$.
  Other designs or weights changing with sample size require new bounds.
- Exports: [TeX](solution.tex), [PDF](solution.pdf).

[Detailed proof](solution.md)
