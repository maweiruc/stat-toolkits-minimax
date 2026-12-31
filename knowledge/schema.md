# Registry contract

[registry.yaml](registry.yaml) maps stable snake_case identifiers to records.
Treat it as a comparison aid after specifying the problem. Only records with
status `exact` (constant included) or `order` (up to constants) can provide
a finite final rate. Even then, verify both sides against the actual question.

- Required: kind, model, known (list of information the estimator may use),
  parameter_class, target, loss, regime and status. Unknown nuisance parameters
  belong in the model or class. Split cases that change the answer.
- For finite results `kind: estimation` requires only `risk_rate`, and
  `kind: testing` requires only `separation_rate`, expressed as a string.
  For `exact` only, add `exactness` explaining why the constants match.
  Use squared risk when specified; derive RMSE by square root. For a testing
  radius state norm and errors. A divergent worst-case risk uses status
  `infinite`, kind `estimation`, risk_rate "infinite" and a lower proof only.
- Upper and lower mappings each have method, evidence and proof. A proof
  links from this directory to `topics/<name>.md#heading`, or to
  `../examples/problem_NNN/solution.md` (optional heading). Use canonical
  paths to public files, never symlinks or personal inputs.
  For verified sides use `derived` or `cited`. A `source` is optional only
  for `derived`. Every supplied source must name a theorem, proposition,
  lemma, corollary or page number, even when the proof is independent.
  Include the exact hypotheses and reasoning at the linked location.
- Incomplete records use status `upper_only`, `lower_only`, `gap` (both sides)
  or `reported` (both sides, at least one reported result). Put bound
  inside each available side and explain gap. Reported evidence requires a
  source. Never fill a missing side by analogy, or include a final rate.
  Keep unsupported guesses outside the registry.

Strict validation rejects unknown fields, duplicate keys, broken proof links
and conflicts between kind, status and the declared rate field. It does
not validate algebra or decide applicability.

## Compatibility

In 1.x, the registry path (`knowledge/registry.yaml`), existing record IDs,
required fields, field types and meanings stay stable. New records may
be added. Corrections can change a rate or downgrade its status; check
`status` before using a result. See the [changelog](../CHANGELOG.md) for
corrections and pin a release tag to reproduce a specific snapshot.
