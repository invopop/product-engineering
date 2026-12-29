# Product Engineering Handbook

This repo is a wiki documenting the practices, rituals and tools of the Product Engineering team at Invopop. It is Markdown, maintained by Claude, and read and curated by humans.

The handbook is not a rulebook. It records shared patterns and recommended practices that guide our decisions and help us work together; it is not policy to follow strictly. `context-over-rules.md` is the practice behind this, and it governs how every page is written and how every answer drawn from the wiki is given.

## Who it is for

The reader is a person: a teammate who needs to know how we do something. Agents read the wiki too, to help people with product engineering and product management work the way the wiki says we do it, but they are not the audience, and nothing is shaped for them at the reader's expense. Every convention below (one page per concept, progressive disclosure, a lede that stands alone, no filler) exists so that a person can find the one thing they need, read it quickly and trust it. The failure to avoid is the knowledge base that is complete and unread: long pages, repeated content, text that sounds right and says nothing. Judge every change by what it does to the reader's experience of the wiki.

The content is decided by people. A person gives the brief, a person answers the questions `/ingest` raises, and a person reviews and accepts every change before it is committed. A question put to them asks for one decision and quotes the words it is about, so it can be answered without rereading the brief or the page. Claude works out what the brief is saying and writes it well; it does not decide what the team's practice is. Mechanical upkeep (the checks, `/lint`) is the only work that may run without a person in the loop.

## What stays out

This repo is public, and what is pushed stays public: deleting it later leaves it in the git history and in other people's copies. This covers everything committed, not only the pages: `log.md`, the skills, the scripts and commit messages too. The handbook says how we work, which rarely needs any of these, so leave them out:

- **Customers, prospects and partners.** Their names, and anything that identifies them: what they asked for, what we promised them, their support issues.
- **People.** Names, contact details, and anything said about or by an identifiable person. Name the role instead.
- **Business figures and plans.** Revenue, prices, contracts, headcount, and what we plan to launch or when, unless already announced.
- **Security.** Credentials, internal hosts, vulnerabilities, incidents, and how to get around a control.
- **Internal material.** Quotes from meetings, Slack, email or internal documents, and links into private tools, whose URLs often carry a title.

Keep the practice and drop the detail: "a commitment to a customer", not which one. Make up examples rather than disguising real ones. When you can't tell whether something is public, ask, and leave it out until answered. When you leave something out, say so to the user in the conversation, never in a committed file.

## Layout

- `README.md` — the index and single entry point. A curated, hierarchical map of the wiki, not a list of every page.
- `<slug>.md` — the pages, one per concept, flat in the root. Every Markdown file in the root is a page except `README.md`, `CLAUDE.md`, `SKILL.md` and `log.md`.
- `log.md` — append-only record of every ingest and lint pass.
- `scripts/check.py` — deterministic checks: links, orphans, reachability, page shape, previous/next footers, hard wraps, and the sensitive content a pattern can catch (credentials, email addresses, links into private tools, committed briefs). It cannot recognise a customer or a person by name, so a pass does not mean the content is safe to publish. Run with `python3 scripts/check.py`; `--fix` rewrites the footers.
- `scripts/sessions.py` — lists and renders the Claude Code sessions of this repo, for `/retro`.
- `SKILL.md` — the `product-engineering` skill, which ships the wiki to agents. Its map summarises each index page; keep it true.
- `scripts/package.py` — zips `SKILL.md` and the pages into `dist/product-engineering.zip`, the file to upload as a skill.
- `.github/workflows/release.yml` — on a push to `main` that changes what the skill ships, runs the checks and the packaging and attaches the zip to a new GitHub release. Uploading it to Claude is manual.
- `.claude/skills/` — the `/ingest`, `/lint` and `/retro` workflows.
- `.claude/agents/` — reviewer subagents used by those workflows.

Every Markdown file in the repo is soft-wrapped: a paragraph or list item is one line, however long, and the editor wraps it. Hard wraps make every edit reflow neighbouring lines, so diffs show changes that were not made.

## How content gets in

New knowledge enters through `/ingest`, never by editing pages ad hoc from a brief. `/ingest` plans the changes with the user, writes, runs independent reviewers, runs the checks, logs, and leaves the diff for the user to accept. Small mechanical fixes (a typo, a broken link) can be made directly; still run `scripts/check.py`.

`/lint` is the periodic whole-wiki health check.

`/retro` is how the system itself improves: it reviews the sessions since the last retro for places where the user corrected the agent, and amends `CLAUDE.md`, the skills and the agents so the correction is not needed again. Any change to these files, by `/retro` or by hand, rewrites an instruction rather than adding one and states it once, where it is applied: the system stays small so that it keeps being read.

A brief is raw material, not draft text. It is usually a spoken brainstorm: rambling, hedged, in the order it came out. The job of `/ingest` is to work out the practice the brief is describing and write that, the way a reader needs it. See principle 7.

To answer a question about how the team works: start at `README.md`, follow links, and cite the pages you used. Give the practice and its reason as guidance for the person's decision, not as a verdict on whether they complied.

One commit per ingest or lint pass. Reviewers diff against `HEAD`, so start each workflow from a clean working tree.

## Wiki principles

1. **Quality over quantity.** A small wiki that is accurate, current and easy to navigate beats a large one. Every page, and every detail on a page, is one more thing the reader has to pass to reach what they need. Add it because a teammate would act differently knowing it, not because it is true.
2. **One page per concept.** A page is about one thing: a tool, a process, a pattern, a role, an artifact. If a page needs "and" in its title, it is two pages. A concept that cuts across several others belongs to none of their pages; it gets its own, however short.
3. **Progressive disclosure.** Overview pages explain an area and summarise each concept in one to three sentences, then link to the concept's page. The reader decides from the summary whether to go deeper, so they never read the detail only to learn it does not apply to them. Detail lives in exactly one place. Summaries elsewhere must stay true and short.
4. **Everything reachable, nothing orphaned.** Every page is linked from the index or from a page that is. Define or link a concept on its first mention in each page. No page exists that nothing links to.
5. **Start simple, but plan the shape.** Create a page only when there is enough to say (more than a few paragraphs, or it is referenced from two or more places). Choose slugs, sections and index areas with the pages that are clearly coming in mind, so later briefs slot in instead of forcing a reshuffle. Split a page when a section can stand on its own. Merge pages that are too thin to stand alone. One brief rarely justifies a reorganisation, but don't postpone one that is clearly due.
6. **Current state only.** The wiki describes how we work now. No history, no "previously we…", no changelogs inside pages (git and `log.md` hold that). When something changes, replace the old text; don't append.
7. **Distil, don't transcribe; don't invent.** The wiki states the practice a brief points at: it names the concept, defines it, structures it and gives each practice its reason, even when the brief only circled around it. Reordering, naming a concept the brief gestures at, stating firmly what the speaker said hesitantly, and dropping verbal hedges ("I think", "kind of", "you know") are distillation. Adding a fact, reason, example or practice that neither the brief nor a verified source supports is invention. A deliberate qualification ("only when Active", "in principle", "not necessarily") is substance: it sets how far the claim reaches, so it stays. Real gaps are asked about and stay out of the page until answered, not filled with plausible guesses.

## Page conventions

- File: `<slug>.md`, in the root. Slug is the concept name in lowercase kebab-case: `linear-projects.md`, not `how-we-use-linear-projects.md`. Sibling concepts share a prefix: `linear.md`, `linear-projects.md`, `linear-initiatives.md`.
- Line 1: `# Title`. Then a blank line, then a lede that defines the concept and says why it matters, in one paragraph. Its first sentence must stand alone. On the page of a level of the change lineage, a second paragraph says how it relates to the other levels.
- Body in `##` sections. Avoid going deeper than `###`.
- Links are relative: `[Projects](linear-projects.md)`. Link text is the concept name, not "here" or "this page".
- End with `## Related` only for relevant pages not already linked in the body.
- A page listed in the index closes with a rule and a footer linking the previous and next pages in index order, so the handbook can also be read front to back. The sequence starts at `README.md`, which carries the same footer. `python3 scripts/check.py --fix` writes the footer; don't write it by hand. A page outside the index has no place in the sequence and gets no footer. The footer is navigation, not body: a concept it links still needs its link on first mention.
- No frontmatter, no dates, no authors, no "last updated".
- Length: overview pages 300–600 words. Concept pages as long as they need to be; past ~1000 words, look for a split.
- A new page follows `.claude/skills/ingest/page-template.md`.

## Index conventions (`README.md`)

- The index sits under a `## Table of contents` heading, with one `###` section per area. Under each, `- [Title](slug.md)`: the title and link only, no description. Sub-bullets for closely related pages, one level deep at most; a sub-bullet drops the words its parent entry supplies (`Initiatives` under `Linear`).
- Only entry-point pages are listed. A sub-concept page linked from its parent page doesn't need an index entry.
- The order of the entries is the reading order: each page's footer links the entries before and after it. Place an entry where a person reading straight through should meet it.
- Areas emerge from content; don't pre-create them. Don't open a section for a single page. A section passing ~10 entries is a signal to add structure.

## Writing style

- Plain, direct English. Present tense. "We" for the team, "you" for instructions to the reader.
- Say what we do and why. Be concrete: name the tool, the field, the label, the command.
- Short sentences. Lists for steps and options, prose for reasoning.
- No filler ("In this article…", "It's important to note…"), no hedging where the practice is settled, no marketing tone, no generic advice that could sit in any company's handbook. If a sentence can go without the reader losing anything, it goes.
- Pages describe what we do and why; they don't lay down the law. Write "we do X because Y", and keep mandate wording ("must", "never", "not allowed", "required") for constraints that really are fixed: the law, or what a tool enforces. Plain statement is not mandate: a settled practice is still stated without hedging.
- Practices come with their reason, and the reason is the mechanism, not an authority: say what happens, not that a methodology says so. The reason is what lets the reader judge whether the practice fits their case; a practice without one can only be obeyed or ignored. Define a term by what it means for us, not by its textbook definition.
- The wiki says how we use a tool, not what the tool is. When a page refers to a third-party tool's built-in concept (a Linear status, a GitHub feature), name it and don't re-explain it.
- Text that appears literally in a tool goes in `code`: a status, a label, a field, a button, a view, or something you type. The tool's concepts (initiative, project, customer request) and the names of teams and initiatives stay in plain text. A list that defines values or fields has each name in bold as its lead-in instead.
- Links go to other pages of the wiki by default. The one link to a tool's website is on the tool's own page, where its first mention links to the landing page (`linear.md` to Linear's). Don't link a tool's documentation.

## Language

Briefs may arrive in Spanish or English, often as rough speech-to-text transcripts. The wiki is written in English.
