# Problem solution

Detailed proof companion to `notes.md`.

## Normalized problem

Observation model:

```text
Y = X beta + W
W ~ N(0, sigma^2 I_n)
beta in R^p is s-sparse
```

Parameter class:

```text
Theta_s = {beta in R^p : ||beta||_0 <= s}
```

Missing from the problem:

```text
loss
design assumptions
target
normalization of X
support known or unknown
beta-min condition for support recovery
asymptotic relation among n, p, and s
```

## Minimax risk

The minimax risk is not uniquely defined until the target and loss are fixed.
For a chosen loss `L` and target `T(beta)`, the relevant object would be:

```text
R_n^*(Theta_s,L)
  = inf_hat_T sup_{beta in Theta_s}
      E_beta L(hat_T, T(beta)).
```

The solution below therefore reports the standard minimax risks for the main
well-posed subcases rather than pretending there is one universal rate.

## Symbol table

```text
n: sample size
p: ambient dimension
s: sparsity level
sigma: noise standard deviation
X: design matrix
beta: unknown sparse vector
W: Gaussian noise
```

## Triage

Mode:

```text
Hard
```

Reason:

There is no single minimax rate for "sparse linear regression" until the loss,
target, and design assumptions are fixed.

Known Mode subcases apply after the target, loss, and design assumptions are
specified. The overall problem remains Hard Mode because the prompt is
intentionally underspecified.

Proof standard:

```text
Maximal Proof Principle
```

Registry matches:

```text
sparse_linear_regression_prediction
sparse_linear_regression_parameter_l2
```

## Candidate rates by target/loss

### Case A: normalized prediction risk

Loss:

```text
n^{-1} ||X(hat beta - beta)||_2^2
```

Under standard normalized fixed or random designs:

```text
R_n^* asymp sigma^2 s log(ep/s) / n
```

If support is known:

```text
R_n^* asymp sigma^2 s / n
```

### Case B: parameter squared L2 risk

Loss:

```text
||hat beta - beta||_2^2
```

Under restricted eigenvalue, compatibility, or well-conditioned design
assumptions:

```text
R_n^* asymp sigma^2 s log(ep/s) / n
```

Without such identifiability assumptions, a parameter L2 minimax rate may be
undefined or infinite because different beta vectors can have nearly identical
`X beta`.

### Case C: support recovery

Target:

```text
S = supp(beta)
```

Loss may be exact recovery probability, Hamming error, or familywise selection
error. A uniform exact-support statement is impossible without a beta-min
condition because arbitrarily small nonzero coefficients cannot be reliably
distinguished from zero.

Typical signal scale under normalized well-conditioned designs:

```text
beta_min roughly at least sigma sqrt(log p / n)
```

up to design-dependent constants. This is a model-selection threshold, not the
same object as squared estimation risk.

## Upper-bound ledger: prediction and parameter estimation

Estimator/procedure:

```text
Lasso, Dantzig selector, square-root Lasso, or constrained least squares
```

Risk decomposition:

```text
prediction error + sparsity/model-selection complexity
```

Score/noise term:

```text
||X^T W/n||_infty = O_P(sigma sqrt(log p/n))
```

Tuning parameter:

```text
lambda asymp sigma sqrt(log p/n)
```

Prediction result:

```text
n^{-1} ||X(hat beta - beta)||_2^2
  <= C sigma^2 s log(ep/s)/n
```

Parameter L2 result:

If a restricted eigenvalue or comparable design condition holds:

```text
||hat beta - beta||_2^2
  <= C sigma^2 s log(ep/s)/n
```

Assumptions needed:

```text
column normalization
Gaussian/sub-Gaussian noise
restricted eigenvalue or compatibility for parameter loss
s log(ep/s) not too large relative to n for consistency
```

Upper-bound status:

```text
complete under standard design assumptions; not a theorem as stated without
those assumptions
```

## Lower-bound ledger: prediction and parameter estimation

Method:

```text
Fano sparse packing
```

Alternatives/prior/packing:

Construct a packing of `s`-sparse vectors with support Hamming separation and
amplitude `a`.

Membership in parameter class:

Every constructed vector has at most `s` nonzero coordinates.

Separation under the stated loss:

For parameter L2:

```text
||beta^j - beta^k||_2^2 >= c s a^2
```

For prediction:

```text
n^{-1} ||X(beta^j - beta^k)||_2^2
```

is comparable to `||beta^j-beta^k||_2^2` under well-conditioned design.

Distributional closeness:

For fixed Gaussian design:

```text
KL(P_beta, P_beta')
  = ||X(beta-beta')||_2^2/(2 sigma^2)
```

For normalized designs and amplitude:

```text
a^2 asymp sigma^2 log(ep/s)/n
```

the KL is controlled relative to:

```text
log M asymp s log(ep/s)
```

Testing/Bayes inequality:

Apply Fano to the sparse packing.

Lower-bound conclusion:

```text
R_n^* >= c sigma^2 s log(ep/s)/n
```

for prediction risk and for parameter L2 risk under matching design
identifiability.

## Support-recovery ledger

Upper-bound route:

```text
thresholding, Lasso with model selection, or exhaustive search
```

requires a beta-min condition and design incoherence/irrepresentability or
comparable assumptions.

Lower-bound route:

```text
two-point or Fano construction differing in one or many support coordinates
```

shows exact recovery fails when the signal is below the detection threshold.

Status:

```text
not a single minimax risk rate without specifying the support loss and beta-min
regime
```

## Theorem/registry comparison

Closest registry entries:

```text
sparse_linear_regression_prediction
sparse_linear_regression_parameter_l2
```

Match quality:

```text
conditional match only; the problem intentionally omits the assumptions needed
to select one entry as the final answer
```

Mismatches:

```text
loss missing
design missing
support-recovery objective missing
beta-min missing
```

## Ledger alignment

Prediction case:

```text
upper and lower ledgers align under normalized design and Gaussian noise
```

Parameter L2 case:

```text
upper and lower ledgers align only under restricted eigenvalue or comparable
well-conditioning
```

Support recovery:

```text
estimation ledgers do not define support recovery; beta-min and support loss
must be specified
```

## Proof gaps

For the problem exactly as stated, the gap is not mathematical technique but
missing problem specification. Once loss and design are fixed, the standard
prediction and parameter estimation rates have matching upper and lower
proofs.

## Danger zones

- No single minimax rate exists without specifying the loss.
- Prediction loss and parameter L2 loss are not equivalent without design
  identifiability.
- Support recovery needs beta-min assumptions.
- If support is known, the `log(ep/s)` factor disappears.
- Use `log(ep/s)` rather than blindly using `log p`.
- Ill-conditioned designs can destroy parameter identifiability.

## Final statement

As stated:

```text
not enough information to state a unique minimax rate
```

Under standard normalized well-conditioned designs and unknown support:

```text
prediction risk:        sigma^2 s log(ep/s) / n
parameter L2 risk:      sigma^2 s log(ep/s) / n
known-support risk:     sigma^2 s / n
support recovery:       requires beta-min; not determined by estimation risk
```

Proof completeness score:

```text
3/5 for the underspecified problem as stated
4/5 for the conditional prediction and parameter-estimation rates
```

## Optional exports

```text
solution.tex: not generated
solution.pdf: not generated
```
