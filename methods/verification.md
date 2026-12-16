# Adversarial checks

Try to falsify the most fragile inference. Use an explicit counterexample
or calculation rather than a self-assigned score.

- Upper too slow? Check a direct moment, conditioning, known variance,
  unbiased correction, sample splitting, rank truncation and the zero
  estimator. Lower too weak? Search for indistinguishable pairs, many
  locations, null directions, unknown support or joint perturbations.
- Can a declared lower bound exceed the risk of a feasible estimator?
  Can an upper bound violate nesting? Check aligned constants, normalization
  and asymptotic ranges before continuing. Label the unresolved side.
- For squared loss RMSE is the square root of MSE. Neither expected absolute
  error nor a probability bound can simply be squared. Example:
  $Z_n=n$ with probability $1/n$ and zero otherwise has $n Z_n\to0$
  in probability but $E Z_n^2=n$. Require a uniform moment estimate,
  tail integration or a bounded-loss argument with failure cost.
- Change one assumption: iid versus fixed grid, integral versus sample
  average, known versus estimated propensity, zero weights, repeated
  columns, bounded versus unbounded signals, iid contamination versus
  a deterministic outlier budget. Re-derive the impacted step.
- Pointwise and integrated risks may have the same exponent with different
  lower constructions. Uniform loss can introduce a log. Check sparse
  versus dense ranges, fixed versus growing dimensions, critical smoothness,
  saturation, ties and adaptation penalties. Never discard a logarithm
  silently or infer a sharp constant from order bounds.
- For tests specify both errors or their sum, the norm and whether the radius
  is squared. For regret specify horizon, information and comparator.
  For classification specify excess loss, margin and marginal support.
  For support recovery specify signals and set loss. For matrices distinguish
  spectral, normalized Frobenius and unnormalized errors.
- Recompute powers at two interior points and a boundary. State where
  smoothness, radius, sample size and noise enter. If a gap remains,
  name the exact unproved inequality and what resolving it would imply.
