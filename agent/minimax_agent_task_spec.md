# Minimax agent task specification

This document defines the standard protocol for a coding or research agent that
finds, checks, or derives minimax rates.

The agent must not start from a memorized formula. It must first normalize the
statistical problem, identify the task type, and verify that any quoted theorem
matches the model, parameter class, loss, and asymptotic regime.

## 1. Required input

For every minimax task, infer or ask for the following information.

### 1.1 Observation model

Specify the data-generating experiment:

```text
Data:
Model:
Sample size:
Noise/distributional assumptions:
Design:
Dependence/sequential structure:
```

Examples:

```text
X_1, ..., X_n iid P_theta
Y_i = f(x_i) + epsilon_i
y = X beta + w
dY(t) = f(t) dt + epsilon dW(t)
```

### 1.2 Parameter space

Specify the set over which the supremum risk is taken:

```text
Theta = ...
```

Examples:

- finite-dimensional Euclidean parameter space;
- Holder or Sobolev ball;
- sparse vector class;
- low-rank matrix class;
- graphon class;
- contamination neighborhood;
- margin/smoothness class in classification.

Record all constraints: boundedness, radius, smoothness, sparsity, eigenvalues,
restricted eigenvalues, incoherence, margin, overlap, signal strength, and
support assumptions.

### 1.3 Target

Specify what is being estimated, tested, or optimized:

- full parameter;
- function;
- derivative;
- functional;
- support;
- prediction rule;
- classifier;
- testing separation radius;
- regret or policy value.

### 1.4 Loss

Specify the risk loss:

- squared L2;
- L2 error;
- pointwise squared error;
- sup norm;
- L1;
- Hellinger;
- total variation;
- KL;
- excess classification risk;
- testing error/separation radius;
- regret.

Do not proceed until the loss is clear. Many minimax rates differ only because
the loss differs.

### 1.5 Asymptotic regime

Specify what tends to infinity or zero:

```text
n -> infinity
p, d, s, r, K grow with n?
epsilon -> 0 in white-noise models?
s log(p/s) <= c n?
fixed dimension or growing dimension?
```

### 1.6 Desired output

Classify the requested deliverable:

- known minimax rate;
- upper bound only;
- lower bound only;
- full proof sketch;
- exact theorem and citation;
- comparison among plausible rates;
- research-mode conjecture.

## 2. Task classification

Assign one of the following labels.

### Type A: Known-result lookup

The problem matches a standard theorem after normalization.

Output should focus on theorem matching, assumptions, and exactness.

### Type B: Derivation or proof

The problem is new or modified, and the agent must derive upper and lower
bounds.

Output should include the estimator, the risk calculation, the lower-bound
construction, and the balancing step.

### Type C: Rate comparison

Several rates are plausible because of ambiguous loss, target, or regime.

Output should list the candidate rates and decide which one applies.

### Type D: Hard/research problem

The problem is nonstandard, adaptive, sharp-constant, irregular, inverse,
dependent, robust, causal, network-based, or functional-estimation-heavy.

Output should be conservative and label unresolved gaps.

## 3. Required answer fields

Every answer should contain:

```text
1. Normalized problem
2. Triage label
3. Candidate rate
4. Upper bound
5. Lower bound
6. Applicability checks
7. Final minimax statement
8. Exactness status
9. References or theorem anchors
10. Caveats
```

If any required input is missing, state a provisional assumption and mark the
answer conditional on it.

