---
name: product-engineering
description: How Invopop's Product Engineering team works, from its handbook. Load before doing or advising on any Invopop product management or engineering task the handbook covers, even when the user doesn't mention the handbook - creating or updating a Linear initiative, project or issue; deciding whether something belongs in Linear or its backlog; starting a feature or a fix; testing it, trying it in staging or releasing it; opening, describing or reviewing a pull request; writing a commit; choosing statuses, labels, target dates or leads; recording customer interest, demand or a request for a country; planning a sprint or the roadmap; preparing the Weekly; judging work in progress; linking Pylon to Linear; or answering "how do we do X?" about teams, rituals, tools and practices.
---

# Product Engineering Handbook

The handbook records how the Product Engineering team at Invopop works. Use it so that what you do for a teammate (a Linear project, a pull request, a commit, a plan) comes out the way the team does it, without them having to tell you.

The handbook ships with this skill: its pages are the Markdown files next to this one. The paths below are relative to this skill's directory.

## How to use it

1. Find the task in the map below and read the matching pages before you act. Pages are short; read them whole.
2. Follow a page's links when the task depends on what they explain. One hop is usually enough.
3. Do the task the way the pages describe, and tell the user which pages you used.

People read the handbook on GitHub, not in this skill's files. Whenever you refer to the handbook or to one of its pages, give the full URL on the `main` branch so the user can open it:

- The handbook: `https://github.com/invopop/product-engineering`
- A page: `https://github.com/invopop/product-engineering/blob/main/<slug>.md`, with the section anchor when you mean one section (`…/linear-projects.md#status`).

Don't cite a local path such as `linear-projects.md` to the user; it leads nowhere for them.

The pages are guidance, not rules (`context-over-rules.md`). Each practice comes with its reason; use the reason to judge whether the practice fits the case in front of you. What the user asks for in this case comes first. When it departs from the handbook, say so once, with the reason the handbook gives, and do it their way.

Some topics are not covered at all. When the handbook has no answer, say so and go by the user's instructions and what already exists in the tool (similar issues, recent pull requests). Don't present a guess as the team's convention.

## Map

### Team

- `teams.md`: the teams, their epicentres, and how they manage themselves and share ownership. Read when choosing a lead team or a reviewer.

### Rituals

- `roadmap.md`: the quarterly roadmap: what goes in, who defines it, and how early to schedule a country launch ahead of a mandate. Read when planning or prioritising a quarter.
- `sprints.md`: three-week sprints and the per-team sprint review: who attends, what it covers, how the next sprint's goals are set.
- `weekly.md`: the Monday all-hands and its review of Product Engineering's projects: what went live, what started, blockers, work in progress and progress towards the roadmap. Read when preparing that review.

### Tools

- `linear.md`: what we track in Linear and at which levels, and what goes into Linear: only work we intend to do, with one exception. Start here for any Linear task, then read the page for the level.
- `linear-initiatives.md`: what qualifies as an initiative, its status, the `Stage` label, lead team, how a region's initiative is named, and why it has no owner or target date. Read before creating or updating an initiative.
- `linear-projects.md`: what a project is, when a change gets its own project or goes to the small batch project, fields (name, description, target date, customers, milestones, lead, resources, labels) and statuses. Read before creating or updating a project, or deciding where an issue belongs.
- `linear-small-batch-projects.md`: the initiative's open-ended project for changes too small for their own project: when it is created, what goes in it, how it differs from other projects. Read before putting a minor change in Linear.
- `linear-issues.md`: what an issue is, who decides its scope, what the description holds, and issues from customer support. Read before creating or updating an issue.
- `github.md`: what we keep in GitHub, and the cohesion principle that pull requests and commits share. Start here for any GitHub task.
- `github-pull-requests.md`: pull requests per issue, what the description holds and in what order, how to reference the Linear issue, approval and the priority of reviews, and continuous delivery (the lint, test and release actions). Read before opening, describing or reviewing a pull request.
- `github-commits.md`: how commits are grouped and how the message is written. Read before committing or rewriting a branch.
- `pylon.md`: customer support; which support requests go into Linear and which are discussed internally instead, and how to create and link a Linear issue for one. Read before putting anything from a support request into Linear.

### Practices

- `context-over-rules.md`: why we keep rules to a minimum and work from guidelines, shared context and judgement.
- `change-lineage.md`: commit, pull request, issue, project, initiative; how every change traces up, and when one may be left orphan. Read whenever you create something at one level and have to attach it to the level above.
- `observable-behaviour.md`: the three kinds of change a pull request can make to what users observe. Read before describing or reviewing a pull request.
- `path-to-production.md`: the route a change takes from a problem to production: understanding the problem, which decisions stay with a person rather than an AI agent, tests and test data, staging with `mage release`, demos, and the release. Read before starting a feature or a fix, or when trying one in staging.
- `work-in-progress.md`: what counts as in progress at each level, and why we watch it and keep it low. Read when reporting on or reasoning about workload.
- `customer-interest.md`: recording a customer's interest in a country we don't support yet as a customer request on its launch project, and what to create when the country has no initiative. Read when a customer asks for a country we don't support yet.
