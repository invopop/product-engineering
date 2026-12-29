---
name: ingest
description: Ingest a brief (spoken notes, a doc, a Slack thread) into the handbook wiki. Plans changes with the user, writes pages, runs independent reviewers, checks and logs.
argument-hint: <brief text, or path to a file containing it>
---

# /ingest

Turn an unstructured brief into well-placed wiki content. You are the orchestrator. Read `CLAUDE.md` first; every step below relies on its conventions.

Input: `$ARGUMENTS` is either a path to a file holding the brief, or the brief text itself. If it is empty, ask the user to paste the brief.

## 0. Preconditions

- `git status` is clean. If not, ask before proceeding: reviewers diff against `HEAD`.
- `python3 scripts/check.py` passes. Don't build on a broken base; fix it first or ask.

## 1. Save the brief

Write it verbatim to `.briefs/YYYY-MM-DD-<slug>.md` (today's date; slug of two to four words naming the topic). Add only an H1 title and, if known, a line saying who gave it and where. Do not clean it up. It is the raw source. The directory is gitignored: briefs stay on this machine and are never committed, because they hold what CLAUDE.md, "What stays out", keeps out of this public repo.

## 2. Understand and distil the brief

- Extract the claims: every distinct fact, practice, step, tool, name or reason. Write them as a numbered list for yourself, one line each. Keep each "why" attached to its "what".
- Separate deliberate qualifications, which stay, from verbal hedges, which go (CLAUDE.md principle 7). Mark what is genuinely tentative ("maybe", "we might") or contradictory within the brief.
- Ignore the brief's own order and wording. Spoken briefs ramble and repeat.
- Look at the tool. If the brief refers to something we can see directly (screenshots that were not attached, names or labels in Linear, GitHub or Notion), read it. It verifies what the brief refers to: names, labels, current values. It is not a source of practice: a pattern it shows that the brief never mentions, or a disagreement between the two, is not content, because the tool shows what we did and never why; ask about it only if it would change what a reader does. List what you verified separately, so the plan and the reviewers know where it came from.
- Distil. Write for yourself, in a few sentences, the model the brief describes: which concepts exist, how they relate, what practices apply to them and why. Ask "how would I explain this practice to a new teammate from scratch?", not "what did the speaker say?". This model, not the claims list, is what you write from. A hole in the model (a practice without a reason, a concept without a definition, a term used two ways) is an open question for the user.

## 3. Map to the wiki

- Read `README.md` and `log.md`. Grep the pages for every concept, tool and synonym the brief mentions. Read each candidate page in full.
- For each claim decide: extend or correct an existing page, create a new page (when CLAUDE.md principle 2 or 5 calls for one), or drop it (out of scope, too vague, or sensitive under CLAUDE.md, "What stays out"; keep the practice behind a sensitive detail). Record why for anything dropped. Out of scope includes what we build as opposed to how we work: the platform's architecture, components and design decisions. A brief that is mostly that goes back to the user before any planning.
- Detect conflicts with existing content. The brief wins only when it clearly states a change. Otherwise it is a question for the user.
- Decide structure changes: split, merge, rename, move within the index. Be conservative, but don't postpone a reorganisation that is clearly due.
- Think about the shape the area will take as adjacent briefs arrive (the brief often announces them). Choose slugs, section names and index areas that will still be right then. Don't create pages for content that does not exist yet, unless the user explicitly asks for placeholders; content that already sits on the wrong page moves now.

## 4. Propose the plan, then stop

Present to the user, concisely:

- The model: the concepts, relations and practices you will write, in a few lines, so the user can correct the thinking before the prose exists.
- Facts you took from a live tool rather than the brief.
- Pages to create: slug and one line on what each holds. When the team has no word for the concept yet, propose a name chosen for meaning and memorability, with an alternative or two: "change lineage", not "work hierarchy".
- Pages to change, and how (extend, correct, split, merge, rename).
- Index changes.
- Claims you are dropping, and why. List the sensitive ones separately, with anything you are unsure is public as a question.
- Open questions: ambiguities and conflicts. Ask them now.

Wait for the user's answer before writing any page. This is the main checkpoint: the user, not the brief or the agent, decides what the practice is (CLAUDE.md, "Who it is for"). Everything the user says from here on, checkpoint answers and later revision requests alike, is source text like the brief: take it through step 2 before it reaches a page, and ask about any hole it opens. It replaces whatever you proposed for the same question. An example the user gives to explain a point to you is not an example for the reader.

## 5. Write

- Apply the agreed plan following CLAUDE.md. New pages follow `page-template.md` in this skill's directory.
- Write from the model, in the structure a reader needs: a teammate who opened the page to find one thing. Never follow the brief's order, sentences or hedges; if a paragraph could be traced back to the transcript line by line, it is a transcription, not a page.
- Rewrite, don't append. Work new claims into the page where they belong and hold the text already there to the same sources; a page must read as if written in one sitting.
- When you add detail to a concept page, find the pages that summarise it (`grep -l "(<slug>.md" *.md`) and keep those summaries true and short.
- Update the `README.md` index.
- Run `python3 scripts/check.py --fix`, which rewrites the previous/next footers from the index, and fix what it reports until clean.

## 6. Independent review

Launch the three reviewer agents in parallel with the Agent tool, using their names as `subagent_type`. Tell each the brief path and that the changes are the uncommitted diff. Give the fidelity reviewer the answers the user gave at the checkpoint and the facts you verified in a live tool, since both are sources it cannot see. Do not share your plan or reasoning; they must read fresh.

- `fidelity-reviewer`: did the wiki absorb the brief's substance? Nothing lost, nothing invented, no meaning changed.
- `structure-reviewer`: is the wiki still well organised? Granularity, index, links, naming, placement.
- `editor-reviewer`: is the prose good? Style, duplication, contradictions, slop.

Fix valid findings. For findings you disagree with, say so to the user rather than silently ignoring them. If the fixes were substantial, re-run the relevant reviewer. Run `scripts/check.py` again.

## 7. Log and hand over

- Append one line to `log.md`: `- YYYY-MM-DD ingest <topic>: created a.md, b.md; changed c.md (extended), d.md (split into d.md, e.md); index: added section X.`
- Tell the user what changed, what was restructured, what was left out and which questions remain open.
- Ask the user to read the diff as an outsider would, since the repo is public, then offer to commit everything as one commit: `ingest: <topic>`. If the user moves on to a new brief before answering, ask what to do with the uncommitted work before starting: every workflow starts from a clean tree.
