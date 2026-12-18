# Private problem inbox

Use a new directory per problem, for example `problem_004/`. Copy the
[blank problem](./_templates/problem.tex) there as `problem.tex`. Do
not edit the public template in place. The [quick start](../../README.md#quick-start)
uses a non-overwriting copy. Worked examples 001-003 moved to
[examples](../../README.md#worked-examples).

The problem is your input. A file-based solve writes a detailed
[solution](./_templates/solution.md). A [checkpoint](./_templates/notes.md)
is useful for unfinished proofs and follow-ups. Ask for it explicitly to
create it before solving. Request TeX and PDF for optional exports.
Chat questions and review-only requests do not change files.

For an existing problem, name its directory and ask, for example:

- **Review:** "Audit the lower bound in solution.md. Which step fails first,
  if any, and what remains proved?"
- **Continue:** "Resume from notes.md, check the missing lemma against
  solution.md and update both files with the strongest justified bounds."
- **Change an assumption:** "What survives if the design is fixed instead
  of random? Keep the original case separate."

The [review and continuation guide](../../methods/verification.md#review-a-proof)
applies even without notes. The detailed proof belongs in `solution.md`.

Only this guide and the three templates belong in Git. Personal directories
and generated files are ignored. Ignore rules cannot protect files that
are already tracked. Before upgrading a customized checkout, back up your
work, inspect tracked changes and move personal variants out of any
formerly public example paths. Do not force-add private files.
