# stat-toolkits-minimax

A documentation-first toolkit for deriving, validating, and auditing
minimax rates in statistical problems. Part of the `stat-toolkits-*` series.

## Quick start

Open the repository in a coding agent and try this prompt:

```text
Read AGENTS.md and examples/problem_001/problem.tex. Derive the minimax
rate without reading the solution first. Give the full proof in chat, then compare
with the worked solution.
```

For your own problem, paste the question in chat or create a private input:

```bash
mkdir -p problems/latex_inbox/problem_004
cp -n problems/latex_inbox/_templates/problem.tex problems/latex_inbox/problem_004/problem.tex
```

Replace the template text in the private copy, then ask:

```text
Read problems/latex_inbox/problem_004/problem.tex and use the minimax
toolkit to derive the minimax rate. Write the detailed proof to solution.md.
```

No mode selection is needed. The [workflow](AGENTS.md) checks what the
estimator observes, constructs upper and lower bounds, and tries to disprove
the proposed answer. When the bounds differ, the solution states the gap.

Solving a problem in the inbox produces a detailed `solution.md`. A short
`notes.md` preserves work in progress or can be requested explicitly.
See [how to review or resume a proof](problems/latex_inbox/README.md).
Reviews are read-only by default. For paper-style output, add
"Also export standalone LaTeX and compile a PDF."

## Worked examples

| Problem | What to check | Proof |
| --- | --- | --- |
| [001. Holder regression](examples/problem_001/problem.tex) | One-bit versus whole-code information | [Derivation](examples/problem_001/solution.md) |
| [002. Sparse regression](examples/problem_002/problem.tex) | Loss, missing design conditions and a rank-one counterexample | [Derivation](examples/problem_002/solution.md) |
| [003. Weighted quadratic functional](examples/problem_003/problem.tex) | How known variance, design and integration measure change the rate | [Derivation](examples/problem_003/solution.md), [TeX](examples/problem_003/solution.tex), [PDF](examples/problem_003/solution.pdf) |

## Research materials

- [Estimators](methods/upper.md), [lower bounds](methods/lower.md),
  [reductions](methods/reduction.md) and [theorem search](methods/literature.md).
- [Joint constructions](methods/construction.md) and
  [gap diagnosis and counterexamples](methods/verification.md).
- [Registry](knowledge/registry.yaml) and [evidence rules](knowledge/schema.md).
  Each result links to its derivation or theorem mapping.
- [Source index](knowledge/sources.md), [semiparametric examples](knowledge/topics/semiparametric.md)
  and [public evaluation tasks](benchmarks/README.md).
- Optional [local references](references/README.md) are not shipped or
  required. Keep personal papers and problems outside the public examples.

## Optional Python checks

Reading, using and extending the mathematical workflow requires no Python.
The Python package validates records and repository consistency. It does
not compute rates or certify proofs. From the repository root, in a
Python 3.10+ environment:

```bash
python3 -m pip install -e .
minimax-validate --strict
python3 scripts/validate_project_hygiene.py
python3 -m unittest discover -s tests
```

In 1.x, `minimax-validate [PATH] [--strict]` defaults to
`knowledge/registry.yaml` relative to the working directory. Outside the
checkout, pass the path explicitly. Exit status is zero on success and
nonzero on error. Diagnostic wording and internal Python APIs may change.
See the [registry contract](knowledge/schema.md#compatibility),
[contributing](CONTRIBUTING.md), [changes](CHANGELOG.md) and [MIT license](LICENSE).
