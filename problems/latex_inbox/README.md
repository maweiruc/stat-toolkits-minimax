# Private problem inbox

Use a new directory per problem, for example `problem_004/`. Copy the
[blank problem](./_templates/problem.tex) there as `problem.tex`. Do
not edit the public template in place. The [quick start](../../README.md#quick-start)
uses a non-overwriting copy. Worked examples 001-003 moved to
[examples](../../README.md#worked-examples).

Ask "Solve problem_004." The solver reads `problem_004/problem.tex` and
writes or updates both the detailed [solution.md](./_templates/solution.md)
and a compact [notes.md](./_templates/notes.md) checkpoint. Ask explicitly
if you need notes before solving or want TeX and PDF exports.
Chat-only requests, reviews and hypotheticals are read-only by default.

For an existing problem:

- **Review:** "Audit the lower bound in problem_004."
- **Continue:** "Resume problem_004 and try to close the gap."
- **Hypothetical:** "What changes in problem_004 if the design is fixed?"

The [review and continuation guide](../../methods/verification.md#review-a-proof)
applies even without notes.

Only this guide and the three templates belong in Git. Personal directories
and generated files are ignored. Ignore rules cannot protect files that
are already tracked. Before upgrading a customized checkout, back up your
work, inspect tracked changes and move personal variants out of any
formerly public example paths. Do not force-add private files.
