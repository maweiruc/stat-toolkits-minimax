# Minimax rate toolkit version

Current version: **v0.3.0**.

## Scope

This version is a documentation-first toolkit for:

- normalizing minimax-rate problems;
- triaging known-result, proof, comparison, hard, and research tasks;
- proposing candidate rates from structural heuristics;
- checking theorem applicability;
- reporting upper and lower bounds separately;
- using maximal proof mode by default for minimax-rate tasks;
- maintaining upper-bound and lower-bound proof ledgers;
- maintaining a small machine-readable registry of standard rates;
- using registry proof blueprints as proof starting points;
- checking common danger zones before overclaiming minimax optimality;
- validating registry entries against a lightweight schema;
- using worked derivations as proof templates;
- running registry tests through a lightweight Python package;
- using graded benchmark and LaTeX inbox examples.

## Not yet included

- A full Python package API beyond registry validation.
- Automated literature search.
- Automated theorem proving.
- A complete coverage of all minimax-rate literature.

The intended use is human/agent research workflow support, with careful
mathematical review by the user.
