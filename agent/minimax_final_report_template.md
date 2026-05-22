# Minimax final report template

Use this template for final answers to minimax-rate tasks.

## Short report

```text
Status:
Normalized problem:
Candidate/final rate:
Upper bound:
Lower bound:
Exactness:
Caveats:
```

## Full report

```text
1. Normalized problem
   Observation model:
   Parameter class:
   Target:
   Loss:
   Asymptotic regime:

2. Triage
   Mode:
   Reason:
   Danger zones:

3. Candidate rate
   Heuristic:
   Rate on risk scale:
   Rate on error/separation/regret scale, if different:

4. Upper bound
   Estimator/procedure:
   Risk decomposition:
   Approximation/bias term:
   Stochastic/variance term:
   Tuning:
   Uniformity over class:
   Result:

5. Lower bound
   Method:
   Construction/prior/packing:
   Membership check:
   Separation:
   Distributional closeness:
   Testing/Bayes inequality:
   Optimized construction parameters:
   Result:

6. Known theorem or reference
   Source:
   Match quality:
   Mismatches:

7. Final statement
   Minimax rate:
   Exactness:
   Proof completeness score:
   Applicability:
   Caveats:
```

## Ambiguous problem response

When required information is missing:

```text
The problem is underspecified. The rate depends on:

- loss:
- parameter class:
- design/noise:
- asymptotic regime:

Common cases:

1. ...
2. ...
3. ...

I would not state a single minimax rate until these are fixed.
```

## Research-mode response

When no exact theorem is available:

```text
Status: candidate rate with proof strategy

Candidate rate:

Upper-bound plan:

Lower-bound plan:

Known nearby results:

Main unresolved gaps:
```

## Maximal proof response

When the user asks for the strongest possible proof attempt:

```text
Status:
Proof completeness score:

Normalized minimax risk:

Candidate rate:

Upper-bound ledger:

Lower-bound ledger:

Ledger alignment:
- same model?
- same parameter class?
- same target/loss?
- same regime?

Known theorem comparison:

Final minimax statement:

Remaining gaps:
```
