# LaTeX inbox

Put free-form or LaTeX minimax-rate problems in folders like:

```text
problems/latex_inbox/problem_001/problem.tex
```

When an agent processes a problem, it should first check for:

```text
problems/latex_inbox/problem_001/notes.md
```

If `notes.md` is missing, the agent should create it as a digest before solving.
See `agent/minimax_latex_problem_protocol.md` for the required notes format.

## Short prompt

Use this prompt from the repository root:

```text
Please read problems/latex_inbox/problem_001/problem.tex and use the minimax
toolkit to find the minimax rate. If notes.md is missing, create it first.
```

Chinese version:

```text
请读取 problems/latex_inbox/problem_001/problem.tex，
使用 minimax toolkit 求 minimax rate。
如果 notes.md 不存在，请先自动生成。
```

## Included Examples

The first three folders are worked examples. They include completed `notes.md`
files showing the Maximal Proof Principle under the current three-mode system:

- `problem_001/`: Known Mode; Holder regression under integrated squared L2
  loss.
- `problem_002/`: sparse linear regression with intentionally missing
  loss/design assumptions; Hard Mode with Known Mode subcases.
- `problem_003/`: Hard Mode; quadratic functional estimation with
  Research-Discovery support.

The fourth folder is intentionally blank except for a template:

- `problem_004/`: editable template for a new custom problem.
