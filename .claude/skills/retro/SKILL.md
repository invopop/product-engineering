---
name: retro
description: Review the Claude Code sessions in this repo since the last retro, find where the user corrected the agent, and amend CLAUDE.md, the skills and the agents so the correction is not needed again. Run periodically or after a few working sessions. Also use when the user asks to learn from recent sessions, tune the skills, or make the system stop repeating a mistake.
argument-hint: [--apply] [--since <ISO timestamp>]
---

# /retro

Improve the system from the sessions it ran. You are the orchestrator. The system is `CLAUDE.md`, `.claude/skills/*` (this skill included), `.claude/agents/*` and `scripts/`. The wiki content is not in scope; content problems go to `/ingest` or `/lint`.

The aim is a system that stays small and effective. It will grow, but it must not grow by accretion. Every session where the user had to correct the agent is evidence that an instruction led the agent there, was ignored, or is missing. The outcome of a retro is usually a changed instruction, not a new one: a longer instruction set is read less carefully, and content that caused the behaviour keeps causing it however many notes sit next to it. Adding is the last resort and needs a reason.

`$ARGUMENTS` may contain `--apply` (skip the checkpoint, apply and commit on a branch; for unattended runs) and `--since <ISO timestamp>` (override the watermark).

## 0. Preconditions

- `git status` is clean. If not, ask before proceeding.
- `python3 scripts/check.py` passes.
- Read `CLAUDE.md`, every `SKILL.md` and every agent in full. You are about to tune them; know them before you read the corrections.

## 1. Find the sessions

Run `python3 scripts/sessions.py list` (add `--since` if given). It lists every session of this repo with activity after the last retro watermark, and prints `now:`, the timestamp that becomes this run's watermark. Write it down; you need it exactly in step 6.

If there are no sessions, say so and stop. Nothing to log.

## 2. Render

For each session, `python3 scripts/sessions.py render <id>` into a file in the scratchpad directory. The rendering keeps the user's words, the assistant's visible text, one line per tool call, errors, interruptions and every edit to an instruction file, and marks where the previous retro stopped. Do not read the raw JSONL; it is huge and mostly noise.

## 3. Review each session

Launch one `session-reviewer` per session with the Agent tool, in parallel, no more than four at a time. Give each the path of its rendered transcript and the repo path. Give them nothing else: they must read the session fresh, without your hypotheses.

## 4. Consolidate

Merge the reports into one list of findings. The same cause in two sessions is one finding with two occurrences; recurrence is the strongest signal.

For each finding:

- Check whether it is already addressed. Run `git log --since=<first session start> -p -- CLAUDE.md .claude scripts` and read the diffs. The user often fixes the system mid-session. If a fix is in, confirm it reads as part of its file rather than as a bolt-on; a rule appended under pressure is a candidate for rewriting, not for leaving alone. Otherwise drop the finding and say so.
- Find what led the agent there. Before deciding any change, search the instructions for the content that produced the behaviour: a rule that says the opposite, a rule or example that nudges towards it, a reason read more broadly than meant, or a rule that was there but buried, ambiguous, contradicted, or far from the step where it mattered. Something usually did. Name it, with the file and the words.
- Then decide the change, in this order, so that it covers the reason behind the correction, not the case that triggered it:
  1. **Something led there**: rewrite it first, so the old wording goes; a clause, example or parenthetical placed beside it is an addition. Move an ignored rule to the step where it is needed, state it more sharply, give its reason, or remove what contradicts it. Then ask whether a reader would still get it wrong. Only if so, add the shortest clarification that closes the gap, in the place it will be read.
  2. **Nothing led there**: look for an existing rule that, stated more generally, covers it, and rewrite that. Only if none does, add one, with its reason, in the place it will be read, and look for something in the same file that can go.
  3. **One-off, personal preference, or wiki content**: no system change. Say where it belongs instead (nothing, memory, `/lint`).
- Count words per changed file before and after. The total should not grow unless you can say why in one sentence.

Treat this skill and `session-reviewer` as in scope. If the reviewers' reports were noisy or missed something you saw, that is a finding too.

## 5. Checkpoint

Present, concisely:

- Sessions reviewed: count and titles.
- Findings: label, what led there (file and words, or nothing), occurrences, decision. One line each.
- Proposed edits, per file: the new text and the text it replaces for short changes, a description for long ones, and the word delta.
- Findings already addressed, and findings dropped, each with the reason.

Wait for the user's answer. They made the corrections; they know whether the generalisation is right. With `--apply`, skip the wait and put this summary in the report.

## 6. Apply, log, commit

- Make the edits. Re-read each changed file in full afterwards: it must read as written in one sitting, and every rule must still carry its reason. Grep the rest of the system for each rule you changed and remove the other copies.
- Run `python3 scripts/check.py`.
- Append to `log.md`, with the exact `now:` value from step 1: `- YYYY-MM-DD retro through <now>: reviewed N sessions; changed CLAUDE.md (…), .claude/skills/ingest/SKILL.md (…); dropped …` The `through` timestamp is the watermark the next run starts from, so write this line even when nothing changed.
- Tell the user what changed and why, what was dropped, and the word delta, and leave the diff for them to review. Commit as one commit, `retro:
  <summary>`, when they accept it; with `--apply`, commit on a branch `retro/YYYY-MM-DD`.
