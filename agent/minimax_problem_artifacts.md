# Minimax problem artifacts

Use this file for problem folders under `problems/latex_inbox/problem_*`.
It defines the durable files that surround a minimax-rate task.

## Artifact roles

### `problem.tex`

User-provided problem statement. It may be LaTeX or free-form mathematical
text.

Rules:

- read it first;
- treat it as the source of truth;
- do not rewrite it unless the user explicitly asks.

### `notes.md`

Proof state, context index, and agent checkpoint.

`notes.md` is not meant to be the complete formal proof. It should be concise,
but it must preserve every decision that can change the rate or proof status:

- normalized model, class, target, loss, and regime;
- mode and proof standard;
- candidate or final rate;
- risk/error/separation scale;
- registry or theorem matches and mismatches;
- upper-bound route;
- lower-bound route;
- danger zones;
- proof gaps;
- pointer to `solution.md` when it exists.

The goal is that a later agent can read `problem.tex` and `notes.md`, then
recover the state of the proof without searching the chat transcript.

### `solution.md`

Detailed final proof and formal answer.

`solution.md` should be as complete as the current toolkit can make it. It
should contain:

- normalized minimax risk;
- final or candidate rate;
- detailed upper-bound proof;
- detailed lower-bound proof;
- theorem, registry, or first-principles comparison;
- ledger alignment;
- exactness and proof completeness;
- caveats and references.

If a theorem is not fully proved, `solution.md` should still contain the
strongest proof attempt and clearly label the missing lemmas or assumptions.

### Optional `solution.tex`

LaTeX export of the detailed solution.

Generate this only when the user asks for a LaTeX version, a paper-style
writeup, or a PDF. It should be derived from `solution.md` and should not
replace it. Use it for polished mathematical formatting, display equations,
and bibliography-ready source.

### Optional `solution.pdf`

Compiled PDF export of `solution.tex`.

Generate this only when the user asks for a PDF or explicitly requests TeX
compilation. PDF files are presentation/build artifacts and are ignored by
default. Keep `solution.md` as the canonical durable answer and `solution.tex`
as the optional source artifact.

### Chat output

The chat response is the user-facing summary. It should report the result,
the proof status, and the files updated. It is not the only durable answer.

## Lifecycle

When processing a problem folder:

1. Read `problem.tex`.
2. If `notes.md` exists, read it as current proof state.
3. If `solution.md` exists, read it before revising or summarizing the answer.
4. If `notes.md` is missing, create it before solving.
5. Solve under the Maximal Proof Principle.
6. Write or update `solution.md` with the detailed proof.
7. Update `notes.md` as a concise checkpoint that points to `solution.md`.
8. If requested, export `solution.tex`; if requested, compile `solution.pdf`.
9. In chat, give the concise final summary.

Do not silently delete useful proof detail. When shortening `notes.md`, move
the detailed proof into `solution.md` first.

## Minimum `notes.md` contract

Every worked problem notes file should contain:

```text
Solution file: solution.md
Optional TeX file:
Optional PDF file:
Mode: Known / Hard / Research-Discovery
Proof standard: Maximal Proof Principle
Candidate/final rate:
Upper-bound route:
Lower-bound route:
Registry/theorem match:
Danger zones:
Proof gaps:
Final statement snapshot:
```

## Minimum `solution.md` contract

Every worked problem solution file should contain:

```text
Normalized problem
Minimax risk
Final rate
Upper-bound proof
Lower-bound proof
Theorem/registry comparison or first-principles derivation
Ledger alignment
Exactness and proof completeness
Caveats
References or source anchors
```

## Optional export contract

When optional exports are requested:

```text
solution.tex
- should compile independently when practical;
- should mirror the final statement and proof in solution.md;
- may be tracked if the user wants the LaTeX source in the repository.

solution.pdf
- should be generated from solution.tex;
- is ignored by default because it is a compiled artifact;
- should not be required by CI or project hygiene checks.
```
