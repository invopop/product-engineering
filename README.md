# Product Engineering Handbook

This handbook describes how the Product Engineering team at Invopop works: our practices, rituals and tools.

Each page covers one concept and links to related pages. The table of contents below lists the entry point of each area; from there, follow the links for detail. To read the handbook front to back instead, follow the link to the next page at the foot of each one, starting with this one.

**This is not a rulebook**. Its pages describe shared patterns and recommended practices that guide our decisions and help us work together; see [Context over rules](context-over-rules.md).

## Table of contents

<!-- Index: one ### section per area under this heading, entries as "- [Title](slug.md)", no description. See CLAUDE.md, "Index conventions". Sections are created as content arrives. -->

### Team

- [Teams](teams.md)

### Rituals

- [Roadmap](roadmap.md)
- [Sprints](sprints.md)
- [Weekly](weekly.md)

### Tools

- [Linear](linear.md)
  - [Initiatives](linear-initiatives.md)
  - [Projects](linear-projects.md)
  - [Small batch projects](linear-small-batch-projects.md)
  - [Issues](linear-issues.md)
- [GitHub](github.md)
  - [Pull requests](github-pull-requests.md)
  - [Commits](github-commits.md)
- [Pylon](pylon.md)

### Practices

- [Context over rules](context-over-rules.md)
- [Change lineage](change-lineage.md)
- [Work in progress](work-in-progress.md)
- [Observable behaviour](observable-behaviour.md)
- [Customer interest](customer-interest.md)

## How this handbook works

### Written for people

The handbook is written for teammates who need to know how we do something, and people curate it: a person decides what goes in, answers the questions it raises and reviews every change before it is committed. Claude does the writing and the upkeep, following `CLAUDE.md`.

### Also a skill for agents

The handbook also ships as the `product-engineering` skill, installed by default for everyone at Invopop who uses Claude. Agents load it when a task calls for it, so they should follow our practices without being asked. For example, an agent asked to open a pull request or to create a Linear project should do it the way the handbook describes. `SKILL.md` is the skill's entry point: it tells the agent how to use the handbook and maps its pages.

### Working on the handbook

Open this repo in Claude Code and use its commands, or ask Claude for any of these in your own words:

- **`/ingest`** adds knowledge. Give it a brief: spoken notes, a document, a Slack thread. It plans the changes with you, asks about anything unclear, writes the pages, has them reviewed and leaves the diff for you to accept.
- **`/lint`** is the periodic health check of the whole wiki: structure, prose, consistency, links. Run it after a few ingests.
- **`/retro`** improves the system itself. It reviews recent sessions for places where someone had to correct the agent, and changes `CLAUDE.md`, the commands or the reviewers so the correction isn't needed again.
- **Small fixes**, such as a typo or a broken link, can be made directly, by hand or by asking Claude. Then run `python3 scripts/check.py`, or ask Claude to run the checks. This repo is public: the checks catch credentials, email addresses and links into private tools, but not the name of a customer or a colleague, so read your diff for what `CLAUDE.md` lists under "What stays out".
- **Publishing the skill.** Ask Claude to package it, or run `python3 scripts/package.py`, then upload the resulting `dist/product-engineering.zip` in Claude's skill settings, so agents get the current version of the handbook.

---

[Next: Teams&ensp;→](teams.md)
