# Changelog

## v1.0.0 (2026-12-31)

- Separated personal problem solving from repository maintenance. Proof
  revisions now check section and inequality references after edits.
- Defined the 1.x [registry contract](knowledge/schema.md#compatibility)
  and [validator CLI](README.md#optional-python-checks) guarantees.
  Registry rates and schema are unchanged.
- CI now runs installation, validation and tests on Python 3.10 and 3.14.

## v0.7.0 (2026-12-30)

- Shortened the default workflow and clarified when to cite a theorem.
  Added checks for nonlinear interactions, residual bias and covariance
  under the actual observation law.
- Linked proof revisions to the opening claim, rate branches and special
  cases. Regression tests distinguish neighbor and whole-code KL, verify
  overlapping averages and catch an invalid grid-rate simplification.
- The hygiene check now requires Git to track mandatory files and local
  link targets. Registry rates and schema are unchanged.

## v0.6.0 (2026-12-28)

- Strengthened proof review and continuation: rederive decisive steps from
  the observation law, check lemma ranges and distinguish a repaired proof
  from a changed rate.
- Added counterexamples and regression checks for data-dependent priors,
  conditional dependence, likelihood support and nonuniform approximations.
- Corrected the duplicate-column checkpoint and clarified assumptions for
  quadratic functionals, density estimation and fixed-grid Sobolev regression.
  Tests now check branch-specific rates in both the proof and summary across
  Markdown and TeX. Registry rates are unchanged.

## v0.5.0 (2026-12-18)

- Added [joint constructions](methods/construction.md) for linear Gaussian
  targets, finite mixtures and sums across scales, with applicability limits.
- Linked [gap diagnosis](methods/verification.md) to tuning, information
  and counterexamples. Added read-only proof review and a way to resume
  from the existing solution and checkpoint when assumptions change.
- Separated random-design KL from fixed-grid counting in example 001,
  clarified when RMSE transfers between targets, and distinguished
  spike location from maximum value. Added regression checks for these
  constructions and for failed transfers.
- Unified [benchmark scoring](benchmarks/tasks.md#scoring-rubric) and
  identified the v0.4.0 comparison snapshot. Registry rates and the
  schema are unchanged.

## v0.4.0 (2026-12-16)

### Proofs and workflow

- Corrected regression information calculations, risk scales, discrete
  estimation, quadratic functional branches and sparse design assumptions.
  Extended the weighted-functional export to equally spaced Cartesian
  grids and documented the unknown-variance lower submodels. Added
  counterexamples for sign noise and the classification boundary.
- Derived both paired-nuisance upper bounds for unknown density factors
  under the strict smoothness condition, with a projection-chain variance
  lemma and unconditional MSE checks.
- Replaced mandatory protocol reading with one workflow and optional
  method notes. Earlier mode names remain usable as descriptions.

### Migration and validation

- Moved worked examples 001-003 to `examples/`. Back up edited templates
  and formerly tracked problems before upgrading. Create new problems
  from the public templates in the [private inbox](problems/latex_inbox/README.md).
- Migrated the registry to [knowledge/registry.yaml](knowledge/registry.yaml)
  and expanded it from 22 to 31 records. Consumers should read
  the new [schema](knowledge/schema.md): upper and lower evidence are
  separate, `kind` fixes the rate field, `exact` requires a justification,
  and partial results have no final rate. The old undifferentiated
  quadratic entry is split by experiment. Python command names are unchanged.
- Added regression checks for model, target and rate changes. Strict
  validation now checks optional source locators on independent derivations too.

## v0.3.0

Added lightweight Python validation, CI, benchmarks and worked examples.

## v0.2.0

Added reference anchors, registry checks and proof examples.

## v0.1.1

Organized the mathematical guides by topic.

## v0.1.0

Initial standalone toolkit, problem workflow and registry.
