# Minimax rate extraction rules

Use these rules after locating a theorem, registry entry, or proof sketch.

## 1. Extract the theorem fields

Record:

```text
Source:
Model:
Parameter class:
Target:
Loss:
Regime:
Rate:
Upper-bound method:
Lower-bound method:
Exactness:
Assumptions:
```

If any field is missing, do not claim an exact minimax match.

## 2. Risk scale rules

For squared losses:

```text
risk rate = (error rate)^2
error rate = sqrt(risk rate)
```

For testing:

```text
output = separation radius
not an estimation risk
```

For regret:

```text
output = cumulative regret or average regret
state the normalization
```

## 3. Norm and loss rules

Do not transfer rates across:

- squared L2 vs L2;
- integrated vs pointwise vs sup-norm;
- Frobenius vs operator norm;
- prediction vs parameter loss;
- excess risk vs classification error;
- testing separation vs estimation risk.

## 4. Regime rules

Extract every growing quantity:

```text
n, p, d, s, r, K, beta, alpha, epsilon, m
```

Check whether the theorem assumes:

- fixed dimension;
- sparse regime;
- dense regime;
- low-rank regime;
- signal strength or beta-min;
- margin exponent;
- bounded design density;
- restricted eigenvalue or incoherence.

## 5. Exactness labels

Use one:

```text
exact nonasymptotic
sharp asymptotic constant
rate up to constants
rate up to logarithmic factors
upper bound only
lower bound only
candidate rate
closest known result
```

## 6. Applicability statement

Every extracted rate should end with:

```text
Applies if:
Does not cover:
Remaining caveats:
```

