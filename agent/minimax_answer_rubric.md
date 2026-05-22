# Minimax answer rubric

Use this rubric to accept, reject, or revise a minimax-rate answer.

## 1. Minimum acceptable answer

An acceptable answer must include:

- observation model;
- parameter space;
- target;
- loss;
- asymptotic regime;
- candidate or final rate;
- upper bound;
- lower bound;
- exactness status;
- references or theorem anchors;
- caveats.

If any of these are absent, the answer is incomplete.

## 2. Rate correctness checks

Check:

- Is the rate a risk rate or an estimator error rate?
- Does the loss match the rate?
- Does the target match the theorem?
- Are all growing dimensions included?
- Are log factors stated correctly?
- Does the rate change across regimes?
- Are constants or sharp constants being claimed?

## 3. Upper-bound checks

The answer should state:

- estimator or procedure;
- tuning parameter if relevant;
- bias/variance or approximation/stochastic terms;
- assumptions needed for the bound;
- resulting rate.

Reject if the upper bound is only asserted without identifying a procedure or
theorem.

## 4. Lower-bound checks

The answer should state:

- lower-bound method;
- construction, packing, prior, or subfamily;
- separation under the specified loss;
- distributional closeness measure;
- membership in the parameter class;
- resulting rate.

Reject if the answer says "Fano gives the lower bound" without explaining what
is packed and how KL or another distance is controlled.

## 5. Applicability checks

The answer should explicitly check:

- same model;
- same loss;
- same class;
- same regime;
- same design/noise assumptions;
- same risk normalization;
- same fixed/growing dimension setting.

## 6. Status labels

Use one:

```text
complete minimax rate
complete up to logarithmic factors
known upper bound only
known lower bound only
candidate rate with proof strategy
closest known result only
ambiguous problem statement
not well-posed
```

## 7. Proof completeness score

Use this score to decide whether the answer used the toolkit's full proof
capacity:

```text
0: rate guess only
1: known theorem or registry entry cited, but no proof structure
2: upper and lower methods named
3: upper and lower proof ledgers both populated
4: assumptions, loss, regime, and risk scale matched across both ledgers
5: independently reproducible proof sketch or exact theorem match
```

For normal minimax-rate tasks, aim for score 4 or 5. If the score is lower,
state why: missing problem information, missing theorem, log gap, assumption
mismatch, or unresolved proof construction.

## 8. Red flags

Major red flags:

- no loss specified;
- no lower bound;
- wrong norm;
- risk/error confusion;
- hidden fixed-dimension assumption;
- hidden design assumption;
- testing/estimation confusion;
- unqualified exact minimax claim with a log gap.
