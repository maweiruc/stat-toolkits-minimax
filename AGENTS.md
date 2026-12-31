# Minimax proof workflow

This is the only default solver file. Start from the question and relevant
local work. Load methods and topics only as needed, never benchmarks.
Known, Hard and Research-Discovery are legacy labels, not separate workflows.
**Maximal Proof Principle**: attempt both bounds and give a checkable
proof even for a familiar rate.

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

Keep valid bounds and derive missing ones from the model. Try decomposition,
[reductions](methods/reduction.md) or [joint constructions](methods/construction.md).
Do not prime independent attempts with a guessed exponent.

## Challenge the result

Keep proved $L_n\le R_n^*\le U_n$ separate from conjectures. Challenge
the lower bound with a simpler estimator and the upper with an adverse
submodel. [Check](methods/verification.md) degeneracy, changed information,
lemma ranges, units, logs and uniform moments.
Resolve conflicts before certification. Use the [gap](methods/verification.md#locate-the-gap)
to improve the weaker bound or name the missing inequality.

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

- Chat, hypotheticals and [reviews](methods/verification.md#review-a-proof)
  are read-only unless asked. Lead reviews with findings.
- In the [inbox](problems/latex_inbox/README.md), read the problem and
  existing notes and solution. Preserve user work. When [resuming](methods/verification.md#resume-a-proof),
  rederive the decisive step under the current law before reusing a bound.
- Write detailed, self-contained inbox solutions and revisions in
  `solution.md` beside the problem. Do not shorten proofs to fit a template.
  Maintain compact [notes](problems/latex_inbox/_templates/notes.md) for
  multi-turn or unresolved work, existing notes or explicit requests.
  Create `notes.md` before solving when asked.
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
