# Minimax proof workflow

This is the only default solver file. Start from the question and relevant
local work. Load methods and topics only as needed, never benchmarks.
Known, Hard and Research-Discovery are legacy labels, not separate workflows.
**Maximal Proof Principle**: for every solve, attempt both bounds
independently without assuming a rate. Give a checkable proof even for
familiar results. If no theorem fits, derive from the model, using
methods beyond this toolkit as needed.

## Fix the experiment

Specify the observation law, dependence, available information, allowed
procedures, parameter and nuisance classes, target and measure, normalized
loss and regime. Identify known, unknown, fixed and growing quantities.
For estimation write

$$
R_n^* = \inf_{\widehat T}\sup_{\theta\in\Theta}
 E_\theta\ell(\widehat T,T(\theta)).
$$

For testing give hypotheses, norm, radius and error thresholds; for regret,
feedback and comparator. Give conditional answers when missing assumptions
affect identification, the proof or the result.

## Build independent evidence

- [Upper](methods/upper.md): try simple unbiased estimators, moments or
  conditioning. Check feasibility and [test claimed cancellations](methods/upper.md#check-the-estimator)
  under the actual law. Derive uniform bias, variance or tail bounds
  and feasible tuning.
- [Lower](methods/lower.md): try indistinguishable pairs and parametric
  paths, then packing, coordinates, mixtures, a modulus or a prior.
  Prove membership, loss separation, distance control, testing reduction
  and optimization.
- [Literature](methods/literature.md): after specifying the problem, use
  the [registry](knowledge/registry.yaml) for leads. For each bound relying
  on a theorem, cite its location and show how its hypotheses apply.

Try decomposition, [reductions](methods/reduction.md) or
[joint constructions](methods/construction.md).

## Challenge the result

Challenge the lower bound with a better estimator and the upper bound
with an adverse submodel. Recompute decisive steps under the actual law.
[Check](methods/verification.md) changed information, lemma ranges,
degeneracy, boundaries, units, logs and uniform moments.

Keep proved $L_n\le R_n^*\le U_n$ separate from conjectures. Resolve
conflicts before certification. If a bound is missing or orders differ,
[isolate the obstruction](methods/verification.md#locate-the-gap) and
try a different construction. Recalculate risk or the separation and
information cost. If stuck, retain valid bounds and state the missing
lemma, its assumptions and what it would prove.

## Deliver the proof

In the user's language give the normalized problem, conclusion and scope,
both constructions and calculations, checks, remaining gaps and sources
or direct derivation. Even short answers need both justifications.

Claim minimax order only for matching bounds on the same problem.
Distinguish sharp constants, order, log gaps, one-sided results and
ill-posedness. Substitute the tuning back into the original bounds.
[Recheck](methods/verification.md#stress-the-claim) equivalent formulas
and special cases on every branch. After corrections, update the summary
and recheck references to sections and inequalities.

## Existing work and files

- A bare `problem_NNN` names `problems/latex_inbox/problem_NNN/problem.tex`,
  never a public example. If missing or blank, ask for the problem.
- In the [inbox](problems/latex_inbox/README.md), read the problem and
  existing notes and solution. Preserve user work. When [resuming](methods/verification.md#resume-a-proof),
  rederive the decisive step under the current law before reusing a bound.
- Chat-only requests, hypotheticals and [reviews](methods/verification.md#review-a-proof)
  are read-only by default, even in the inbox. Lead reviews with findings.
- Otherwise, for inbox solves and revisions, write a detailed, self-contained
  `solution.md` and maintain a compact [notes.md](problems/latex_inbox/_templates/notes.md)
  beside the problem. Create notes before solving if requested.
  Do not shorten proofs to fit a template.
- Export standalone TeX or PDF only on request. Synchronize requested
  exports and report compilation failures. Never publish private work.

## On demand

[Estimation](knowledge/topics/estimation.md) |
[Testing](knowledge/topics/testing.md) |
[Paired nuisances](knowledge/topics/semiparametric.md) |
[Other models](knowledge/topics/extensions.md) |
[Sources](knowledge/sources.md).

Follow [CONTRIBUTING](CONTRIBUTING.md) only for toolkit maintenance.
For personal problems, skip contribution instructions and Git checks
unless explicitly requested.
