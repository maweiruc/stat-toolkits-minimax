# Maximal Proof Principle

Use this protocol as the proof standard for all minimax-rate tasks. It is not a
separate route competing with Known, Hard, or Research-Discovery Mode. Brief
answers may be compact, but they should still contain the proof route.

The goal is to push as far as possible toward a defensible minimax theorem:

```text
upper bound <= candidate rate <= lower bound
```

under the same observation model, parameter class, target, loss, and regime.

## 1. Non-stopping rules

Do not stop at:

- a guessed rate;
- a registry match;
- a familiar theorem name;
- an upper-bound estimator alone;
- the phrase "Fano gives the lower bound";
- an analogy to a neighboring problem.

Every answer should either prove or explicitly fail to prove both sides. This
also applies in Known Mode: a known theorem supplies proof ingredients, but the
answer should still state the upper and lower ledgers.

## 2. Maximal proof ladder

Work through this ladder in order:

1. Normalize the minimax risk.
2. Identify all parameters that can affect the rate.
3. Generate a candidate rate from heuristics or theorem matching.
4. Build an upper-bound ledger.
5. Build a lower-bound ledger.
6. Check that both ledgers use the same assumptions and loss.
7. Compare with known theorems or registry entries.
8. State the strongest justified status.
9. Record remaining gaps instead of hiding them.

## 3. Upper-bound ledger

For any proposed upper bound, fill:

```text
Estimator/procedure:
Why it belongs to the allowed procedure class:
Risk decomposition:
Approximation/bias term:
Stochastic/variance term:
Tuning parameter:
Optimized rate:
Uniformity over the parameter class:
Assumptions used:
Upper-bound conclusion:
```

If the upper bound is imported from a theorem, still state the estimator or
procedure and the theorem's assumptions.

## 4. Lower-bound ledger

For any proposed lower bound, fill:

```text
Method:
Submodel/alternatives/prior/packing:
Membership in the parameter class:
Separation under the stated loss:
Distributional closeness:
Sample-size scaling:
Testing or Bayes inequality:
Optimized construction parameters:
Lower-bound conclusion:
```

If the lower bound is imported from a theorem, still identify the construction
type and the theorem's assumptions.

## 5. Method escalation

If a simple lower bound does not match the upper bound, escalate:

```text
two-point Le Cam
-> local multiple testing or Assouad
-> Fano packing / entropy
-> base-vs-mixture chi-square or ordinary fuzzy hypotheses
-> two-mixture fuzzy hypotheses for nonlinear semiparametric functionals
-> modulus / constrained risk / Bayes least favorable prior
```

Stop escalating only when:

- the bounds match;
- a known theorem exactly resolves the gap;
- the missing information makes the problem under-specified;
- the remaining gap is clearly stated.

Use the two-mixture fuzzy step when the target is a product, covariance, or
interaction of nuisance functions and perturbing one nuisance alone does not
separate the target. In that case the lower-bound ledger should name both
mixtures, the perturbed nuisances, the local perturbation sizes, the
affinity/testing-distance bound, and the conversion from error scale to
squared-risk scale.

## 6. Theorem matching is not proof skipping

When using a known theorem, report:

```text
Theorem/source:
Matched model:
Matched parameter class:
Matched target:
Matched loss:
Matched regime:
Upper-bound side:
Lower-bound side:
Mismatches or extra assumptions:
```

Only call the result "complete minimax rate" if the theorem supplies both
sides under the same conditions.

## 7. Gap labels

Use one of these labels when a full proof is not available:

```text
complete minimax rate
complete up to logarithmic factors
upper and lower bounds match under additional assumptions
candidate rate with upper-bound proof only
candidate rate with lower-bound proof only
closest known theorem but assumption mismatch remains
not enough information to state a unique rate
not well-posed as stated
```

## 8. Final self-check

Before finalizing, answer:

- Did I state the risk scale?
- Did I prove or cite an upper bound?
- Did I prove or cite a lower bound?
- Do both sides use the same loss and parameter class?
- Did I check hidden design, smoothness, margin, sparsity, support, and
  dimension assumptions?
- Did I clearly label unresolved gaps?
