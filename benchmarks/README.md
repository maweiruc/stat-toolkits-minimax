# Evaluation

[Public development tasks](tasks.md) include expected answers. The first
six legacy hard prompts overlap tasks 7.1, 6.1, 2.2, 5.1, 7.2 and 4.2
respectively. The two distinct challenges are now 8.1 and 8.2.
Use these for development only. Never load them by default while solving.

## Historical comparison

Before v0.4.0, commit `95fdd7a` had 22 registry records and 8 unit tests. Both
strict commands and project hygiene passed. A change from d to 19d in
the old quadratic denominator still passed. Default context was the entry
file (1,117 whitespace-delimited words) plus 22 required files (19,566).
Count with the same whitespace split, excluding problem-specific inputs.
Since v0.4.0 the default reads only the root instruction file. Measure additional
on-demand material separately from the initial context.

| Probe | Baseline artifact | Regression criterion |
| --- | --- | --- |
| 001 | Neighbors and codewords shared a KL scale | Distinct KL comparisons and fixed-grid sum |
| 002 | Column normalization treated as sufficient for prediction | Repeated columns and a two-sided sparse condition |
| 003 | Common nondegenerate weight formula | At beta=1/8 the four MSE exponents are 1, 1/4, 1, 2/3 |
| Multinomial | Dimension factor in squared Euclidean loss | Empirical total variance bounded by 1/n |
| MAR | Unknown propensity result only | Check inverse weighting against available information |

These are comparisons of repository artifacts, not agent performance scores.

## Independent evaluation protocol

Before tuning, have an independent curator freeze unseen questions,
reference proofs and scoring keys outside the solver checkout. Run a small
paired pilot first. Include single-condition changes that change the rate
and changes that preserve the exponent but require another proof.
Do not reuse public prompts, simple renamings or this file's examples.
For a larger study target 10 classical, 10 assumption-sensitive, 10 advanced,
10 novel variations, 5 underspecified and 5 false-conjecture tasks.

Run isolated sessions with the same model, reasoning settings, tools,
network limits and total budget. Compare direct questions, generic math
instructions, the fixed `v0.4.0` snapshot (`4dff6ac`) and the candidate
workflow. Record the exact candidate commit. Optionally compare
independent literature, upper and lower attempts sharing only the problem,
then audit the weakest step. Count all calls. The solver receives no key
or other run's output. Compare the mathematical correction and workflow
changes separately where possible.

Keep one record per question and arm: environment, budget, conclusion,
upper and lower correctness, applicability, unsupported claims, ambiguity
handling, abstention, time, tokens and cost if available. Blind the grader
to the arm and adjudicate disagreements. Report denominators, solved
fraction among answerable questions and difficult-subset costs. Do not
infer improvement from fewer claims alone or from passing repository tests.
