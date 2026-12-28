# Minimax proof workflow

This is the only default instruction file for solving a problem. Start from
the user's question and relevant local artifacts. Load a method or topic only
when needed. Known, Hard and Research-Discovery are optional descriptions
for older prompts, not separate workflows. The **Maximal Proof Principle**
applies throughout: attempt both bounds and give a checkable proof, including
when an existing result seems to match.

## Fix the experiment

Write the observation law, dependence, information available to the estimator,
parameter and nuisance classes, target and measure, loss with normalization,
and asymptotic regime. Mark known, unknown, fixed and growing quantities.
For estimation specify the allowed procedures and write

$$
R_n^* = \inf_{\widehat T}\sup_{\theta\in\Theta}
 E_\theta\ell(\widehat T,T(\theta)).
$$

For testing define null, alternatives, norm, radius and error thresholds;
for regret give feedback and comparator. Split only when missing information
affects identification, proof validity or the answer. Give useful conditional
branches without waiting for clarification when possible.

## Build independent evidence

- [Upper](methods/upper.md): try a direct moment, conditioning or a simple
  unbiased estimator first. Derive bias, variance or tail bounds, tuning
  and uniformity. Check feasibility under the original observations.
- [Lower](methods/lower.md): try an indistinguishable pair and a parametric
  submodel. Seek the missing difficulty via packing, coordinates, mixtures,
  a modulus or a prior. Prove membership, separation under the actual loss,
  distance control, testing reduction and optimization.
- [Literature](methods/literature.md): compare a relevant record in the
  [registry](knowledge/registry.yaml) only after specifying the problem.
  Verify original hypotheses, source location and both sides separately.
  Keep a valid one-sided result and search for the missing side. A reported
  result or analogy is not verified evidence.

When no theorem matches, decompose the target and derive both bounds
from scratch. Try [reductions](methods/reduction.md) or, if stuck,
[joint constructions](methods/construction.md). Do not prime independent
attempts with a guessed exponent. No parallel tooling is required.

## Challenge the result

Maintain proved $L_n\le R_n^*\le U_n$. List a conjectured rate separately.
Attack the lower bound with a simpler estimator and the upper bound with
an adverse submodel. [Check](methods/verification.md) degenerate inputs,
changed information, critical cases, units, logs, and uniform moment bounds.
State lemmas only on justified ranges. A conflict stops certification.
Use the [gap](methods/verification.md#locate-the-gap) to improve the weaker
bound. If stuck, keep the best bounds and name the missing inequality.

## Deliver the proof

Report the following in the user's language:

1. Conclusion and applicability, including the normalized problem.
2. Upper proof with the actual estimator and calculations.
3. Lower proof with the actual construction and calculations.
4. Checks, exactness, unresolved assumptions and specific gaps.
5. Sources with theorem locations and condition mapping, or direct derivation.

Claim minimax order only for matching bounds on the same problem. Check
the summary and each special case against the proved bounds by substitution.
Distinguish sharp constants, order, log gaps, one-sided bounds, conjectures
and ill-posedness. Even a short answer needs both justifications. For a
theorem, state what it proves and why its assumptions apply.

## Existing work and files

- Answer chat and hypothetical questions without editing files unless asked.
  [Reviews](methods/verification.md#review-a-proof) are read-only by default.
  Lead with findings.
- In the inbox, read the problem, existing notes and solution. Preserve user work.
  On [continuation](methods/verification.md#resume-a-proof), rederive the
  decisive step from the current observation law before reusing a bound.
- For inbox solutions and revisions write a detailed, self-contained
  `solution.md` beside the problem. Do not shorten it to fit a template.
  Maintain a compact [checkpoint](problems/latex_inbox/_templates/notes.md)
  for multi-turn work, unresolved proofs, existing notes or explicit requests.
  Create `notes.md` before solving when asked.
- Export standalone TeX or compile PDF only on request. Keep requested
  exports synchronized and report compilation failures. Never publish
  private inputs or outputs. See [inbox](problems/latex_inbox/README.md).

## On demand

[Estimation](knowledge/topics/estimation.md) |
[Testing](knowledge/topics/testing.md) |
[Paired nuisances](knowledge/topics/semiparametric.md) |
[Other models](knowledge/topics/extensions.md) |
[Sources](knowledge/sources.md).
Do not load benchmarks as solver context. For repository changes use
[contribution and validation rules](CONTRIBUTING.md).
