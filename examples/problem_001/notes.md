# Proof checkpoint

- Fixed Holder radius and smoothness, independent Gaussian errors.
- Loss: mean integrated squared error, not empirical or sup loss.
- Designs checked: iid uniform and equally spaced Cartesian grid
  $\{1/N,\ldots,1\}^d$.
- Upper: cell polynomials, squared bias h^(2 beta), variance 1/(n h^d).
- Lower: one-bit KL vs a constant, whole-code KL vs log cardinality.
- Match: holder_regression_global_l2, up to constants.
- Reopen for unknown smoothness or an irregular design.

[Detailed proof](solution.md)
