# Minimax reference update protocol

Use this protocol when a paper, book, lecture note, or prior project should
inform the public minimax toolkit.

The public repository should stay self-contained and independently written.
Private working files, notes, parsing output, and tool-specific
processing details may live locally, but they must not be required by the
toolkit and must not appear as dependencies in public documentation.

## 1. Keep working materials private

The `references/` folder is an ignored local workspace. It can contain private
materials that the user is allowed to use, but only `references/README.md`
should be tracked by git.

Do not change the default policy:

```text
references/*
!references/README.md
```

Public files should not name private file paths, generated parsing outputs,
API tokens, or tool-specific processing commands. Cite the source
bibliographically instead.

## 2. Record only mathematical facts

Before adding project knowledge, write down the mathematical content in your
own words:

```text
Source:
Problem/model:
Parameter class:
Target:
Loss:
Regime:
Rate statement:
Upper-bound method:
Lower-bound method:
Assumptions and caveats:
Primary citation to verify:
```

Do not copy long passages. Do not treat a local working copy as an authority
inside the public project; use it only to understand and verify the result.

## 3. Create public navigation when useful

If the source has many reusable items, create a public, paraphrased topic map:

```text
examples/<source_name>_index.md
```

The index should be a navigation aid, not a replacement for the source. Avoid
tooling details and private paths.

## 4. Reproduce and compare

For every high-value rate statement, run the minimax toolkit workflow
independently:

```text
Normalize model/class/target/loss/regime.
Derive the candidate rate.
Give upper-bound method.
Give lower-bound method.
Compare with the cited source.
Record exactness and caveats.
```

For a source with many numbered items, create a full audit:

```text
examples/<source_name>_full_check.md
```

Each row should say whether the toolkit reproduced:

- a numerical rate;
- a theorem/proof template;
- a method card;
- only a citation or future benchmark candidate.

## 5. Add reusable toolkit knowledge

Move reusable knowledge into the appropriate project area:

- `theory/`: method cards, proof principles, theorem summaries.
- `examples/`: case studies, benchmark tasks, full checks, workflow examples.
- `agent/`: protocols, rubrics, triage rules, danger zones.
- `examples/minimax_rate_registry.yaml`: only complete, schema-compatible rate
  entries with clear assumptions.

Do not add a registry entry for a vague, partial, or source-specific claim. Put
those in examples or theory with caveats.

## 6. Update citation anchors

Always update:

```text
theory/minimax_references.md
```

Add:

- toolkit-contained anchors;
- assumption caveats when the source is only a closest theorem.

Do not add private `references/...` paths to public citation files.

If the source is important for navigation, also update:

- `README.md`
- `MANUAL.md`
- `AGENTS.md`

## 7. Validate

Run the standard checks:

```bash
python3 scripts/validate_rate_registry.py --strict
python3 -m minimax_toolkit.registry_validation --strict
python3 -m unittest discover -s tests
git diff --check
```

Check reference hygiene:

```bash
git status --short --ignored
git ls-files references
```

Expected behavior:

- private working folders appear only as ignored paths;
- no private PDFs, images, generated parsing files, or private notes are
  tracked;
- public docs contain independent summaries, derivations, and normal citations.

## 8. Final report template

When finished, report:

```text
Source consulted:
Public files added/updated:
Rates/theorems reproduced:
Registry entries added:
Validation commands:
Reference hygiene status:
Remaining caveats:
```
