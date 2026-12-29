---
name: lint
description: Whole-wiki health check for the handbook. Structure, prose, consistency, dead links, orphans, stale index. Run periodically or after several ingests.
---

# /lint

Keep the wiki tidy as it grows. Read `CLAUDE.md` first. Start from a clean `git status`.

1. Run `python3 scripts/check.py`. Fix mechanical problems yourself (broken links, orphans, missing ledes).
2. Launch `structure-reviewer` and `editor-reviewer` in parallel with the Agent tool, both with scope "whole wiki".
3. While they run, read `README.md` and skim every page with these questions:
   - Does the index still match the content? Are the areas still the right ones? Is any section too big or too small?
   - Is a concept mentioned on two or more pages without a page of its own?
   - Is the same detail explained in two places?
   - Does anything look stale or contradict another page?
   - Does the wiki still match the tool where it copies a list from one? Compare the teams in `teams.md` with the teams in Linear. A difference is a question for the user, not a fix.
4. Merge all findings into one proposal, grouped: structural (splits, merges, renames, index), editorial, and questions for the user (things that look wrong but you cannot verify from the wiki). Present it and wait.
5. Apply the agreed changes following CLAUDE.md. Re-run `scripts/check.py`, with `--fix` if the index changed. If the changes were substantial, re-run the relevant reviewer.
6. Append to `log.md`: `- YYYY-MM-DD lint: <summary>`. Offer to commit as `lint: <summary>`.
