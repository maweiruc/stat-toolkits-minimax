# LaTeX inbox

Put free-form or LaTeX minimax-rate problems in folders like:

```text
problems/latex_inbox/problem_001/problem.tex
```

When an agent processes a problem, it should first check for:

```text
problems/latex_inbox/problem_001/notes.md
problems/latex_inbox/problem_001/solution.md
```

If `notes.md` is missing, the agent should create it as a proof-state
checkpoint before solving. The detailed proof should be written to
`solution.md`. See `agent/minimax_problem_artifacts.md` and
`agent/minimax_latex_problem_protocol.md` for the required formats.

Artifact roles:

```text
problem.tex   original problem statement
notes.md      compact proof state and context checkpoint
solution.md   detailed final proof and formal answer
solution.tex  optional LaTeX export, generated on request
solution.pdf  optional compiled export, ignored by default unless explicitly allowed
```

## Short prompt

Use this prompt from the repository root:

```text
Please read problems/latex_inbox/problem_001/problem.tex and use the minimax
toolkit to find the minimax rate. If notes.md is missing, create it first.
Write the detailed proof to solution.md.
```

Chinese version:

```text
请读取 problems/latex_inbox/problem_001/problem.tex，
使用 minimax toolkit 求 minimax rate。
如果 notes.md 不存在，请先自动生成。
请将详细证明写入 solution.md。
```

Optional export prompt:

```text
如果需要，也请生成 solution.tex；如果可以编译，也生成 solution.pdf。
```

## Included Examples

The first three folders are worked examples. They include compact `notes.md`
files and detailed `solution.md` proofs showing the Maximal Proof Principle
under the current three-mode system:

- `problem_001/`: Known Mode; Holder regression under integrated squared L2
  loss.
- `problem_002/`: sparse linear regression with intentionally missing
  loss/design assumptions; Hard Mode with Known Mode subcases.
- `problem_003/`: Research-Discovery Mode; weighted quadratic functional with
  conditional candidate rate and tracked `solution.tex` / `solution.pdf`
  exports.

The fourth folder is intentionally blank except for a template:

- `problem_004/`: editable template for a new custom problem.
