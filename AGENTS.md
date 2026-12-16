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

When no theorem matches, decompose the target, derive candidate estimators
and build hard alternatives from scratch. Consider [experiment and class
reductions](methods/reduction.md). Avoid giving independent attempts a
guessed exponent in advance. No parallel tooling is required.

## Challenge the result

Maintain proved $L_n\le R_n^*\le U_n$. List a conjectured rate separately.
Attack the lower bound with a simpler estimator and the upper bound with
an adverse submodel. [Check](methods/verification.md) degenerate inputs,
changed information, critical cases, units, logs, and uniform moment bounds.
A conflict stops certification: reconcile constants, ranges, loss and model.
Improve the weaker side, stating the missing inequality. If no new evidence
emerges, preserve the best bounds and explain the obstacle and next step.

## Deliver the proof

Report the following in the user's language:

1. Conclusion and applicability, including the normalized problem.
2. Upper proof with the actual estimator and calculations.
3. Lower proof with the actual construction and calculations.
4. Checks, exactness, unresolved assumptions and specific gaps.
5. Sources with theorem locations and condition mapping, or direct derivation.

Only claim minimax order when both sides match for the same question.
Distinguish sharp constants, order, a log gap, one-sided results, conjectures
and an ill-posed problem. Even a short reply should identify both justifications.
An exact theorem match can discharge a step; spell out what it proves,
its assumptions and why the transfer works.

## Files

- For chat, answer in chat unless asked to write files.
- For an inbox task, read the original problem and existing notes and
  solution first. Preserve the user's question, guidance and work. By
  default write a detailed, self-contained `solution.md` beside the problem.
  Do not shorten the proof to fit a template.
- Maintain `notes.md` for work spanning turns, unresolved proofs, existing
  checkpoints or explicit requests. When requested first, create it before
  solving. Keep it concise: assumptions, best bounds, excluded routes, gaps,
  next lemma and solution link. Preserve unique user detail.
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
