# Linear projects

A project in [Linear](linear.md) is a defined scope of work, and the unit we plan and prioritise.

In the [change lineage](change-lineage.md), a project sits between its [initiative](linear-initiatives.md), which exists to keep projects organised, and the [issues](linear-issues.md) it is delivered in.

## What qualifies as a project

A project does not have to be an epic, or even large. Most projects hold several issues, but one is enough. What makes something a project is that we plan, prioritise and track it as a unit.

Projects are not open-ended. If the scope cannot be stated, it is not a project. The one exception is the initiative's [small batch project](linear-small-batch-projects.md).

## When a change gets its own project

Ideally every change belongs to a project, and every project to an initiative. The choice is between a project of its own and the initiative's [small batch project](linear-small-batch-projects.md). A change gets its own project for any of three reasons:

1. **It is on the [roadmap](roadmap.md) or promised to a customer.** Everything in the roadmap is a project, however small, because we plan at project level.
2. **It deserves visibility.** The company reviews work in progress at project level in the [Weekly](weekly.md). A change everyone should know about gets a project so that it appears there, even if it fits in one issue. We keep most small changes out of the Weekly; they would be noise.
3. **It needs several issues.** The scope is larger than one issue: it cuts across areas, or it ships in phases. Several issues working towards the same goal are a project even if neither of the first two reasons applies. This is the case closest to what other tools call an epic.

Anything else goes to the small batch project. A change that relates to no initiative is the exception: it is left [orphan](change-lineage.md#traceability).

## Fields

- **Name.** A country's launch project is named `<Country>: Launch`. When the country has more than one launch, add its scope: `Croatia: Launch B2B`. The small batch project has its own [name](linear-small-batch-projects.md#how-it-differs-from-other-projects).
- **Description.** It may follow the [POP format](https://app.notion.com/p/0ad1d845c0024f12ba3bfcc37c05e94a), though not every project justifies it.
- **Target date.** When we deliver. A roadmap project carries the quarter it is due in; a project that is a commitment to a customer carries the date we committed to. A project that comes up unplanned during the quarter will have none.
- **Customers.** A country's launch project holds [customer interest](customer-interest.md) in that country, as customer requests.
- **Milestones.** We add milestones only to complex projects, where one target date is not enough.
- **Lead team.** Ideally a single [team](teams.md) owns the project, so that knowledge and ownership stay within clear boundaries.
- **Lead.** Unlike an initiative, a project has a lead: the person responsible for it.
- **Resources.** Optionally, a link to a document in the POP format, when it lives outside the description. For a region project, its page in the [regulations knowledge base](https://github.com/invopop/regulations-kb).
- **Labels.** `Small batch` is the only label with an [agreed meaning](linear-small-batch-projects.md#how-it-differs-from-other-projects).

## Status

We use these project statuses:

- **Backlog.** We have not decided whether to do it. We use it as little as possible, because Linear holds only [work we intend to do](linear.md#what-goes-into-linear). A country's launch project that holds [customer interest](customer-interest.md) is in `Backlog`.
- **Roadmap.** We have decided to do it in a given quarter. A project moves here when it gets its target date, so every `Roadmap` project has one.
- **Planned.** Chosen for the next [sprint](sprints.md) at the [sprint review](sprints.md#sprint-review). What we are not doing next sprint stays in `Roadmap`.
- **Designing** and **Implementing.** We are working on it. Pick whichever matches the work: design or implementation.
- **Live.** All of the functionality is live.
- **Canceled.** We decided not to do it.

A project in `Designing` or `Implementing` is in progress and counts as [work in progress](work-in-progress.md), unless it is a small batch project.

---

[←&ensp;Previous: Linear initiatives](linear-initiatives.md)&ensp;|&ensp;[Next: Small batch projects&ensp;→](linear-small-batch-projects.md)
