# Contributing

Maintain one authoritative proof per claim. Link to it from examples,
methods and the [registry](knowledge/registry.yaml). Keep public examples
separate from the private inbox. Run commands from the checkout root.

## New sources

1. Keep personal working materials private. Record bibliographic details,
   precise theorem locations and an independent summary in the
   [source map](knowledge/sources.md). Do not copy long passages or add
   personal filenames, paths or processing instructions.
2. Reconstruct the experiment, available information, class, target, loss,
   regime and quantifiers. Try each important example independently.
   Compare the proof with the source, noting unsupported transfers,
   differences in scale and missing assumptions. For long sources retain
   a compact numbered index with method, theorem or open-question roles.
3. Put reusable calculations under knowledge/topics, general methods under
   methods, and only checked examples under examples. Follow the
   [schema](knowledge/schema.md) for records. Label each side separately.
   A conjecture does not qualify as a final rate.
4. Add a targeted regression check or development task. Prefer an independent
   numeric or algebraic calculation using real data from the registry and
   a negative control that changes one condition or coefficient.
5. Report what was checked, what was changed and what remains open.

## Verification

Use Python 3.10+ in a virtual environment:

```bash
python3 -m pip install -e .
python3 scripts/validate_rate_registry.py --strict
python3 -m minimax_toolkit.registry_validation --strict
minimax-validate --strict
minimax-validate knowledge/registry.yaml --strict
python3 scripts/validate_project_hygiene.py
python3 -m unittest discover -s tests -v
git diff --check
git status --short --ignored
git ls-files references
```

Stage new public link targets before running the hygiene check. Structural
validation checks records and links. Mathematical tests check selected
formulas, scales and assumptions. Review each proof manually.
Measure solver performance separately with [independent evaluation](benchmarks/README.md).
The console script validates a checkout file; the wheel does not bundle
the knowledge directory. Use an explicit path outside the repository.

Preserve the original worked questions. For the public 003 export, update
Markdown and standalone TeX together, compile twice with pdflatex in a
temporary output directory and inspect the resulting pages. Do not add
personal exports. Only the reference guide and the inbox guide and templates
are public in their respective workspaces. Review staged changes before sharing.
