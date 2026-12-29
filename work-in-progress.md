# Work in progress

Work in progress is everything started and not finished. We watch how much of it there is at every level, from [initiatives](linear-initiatives.md) down to [pull requests](github-pull-requests.md).

## Why we watch it

There is a right amount of work in progress, set by the two things we care about:

- Throughput is how much functionality we ship.
- Cycle time is how long a single change takes to ship.

[Little's law](https://en.wikipedia.org/wiki/Little%27s_law) ties the three together: the work in progress a system holds equals its throughput multiplied by its cycle time. At a given throughput, every extra change open at once makes each change take longer to ship. We watch work in progress to keep throughput and cycle time where we want them.

## The levels

The [change lineage](change-lineage.md) has five levels. At every level except commits we want to see and control how much is in progress. What counts is defined on the page for that level:

- Initiatives: in progress while their [status](linear-initiatives.md#status) is `Active`. Their [`Stage`](linear-initiatives.md#stage) weights how much they count.
- Projects: in progress while their [status](linear-projects.md#status) is `Designing` or `Implementing`. [Small batch projects](linear-small-batch-projects.md) never count: they are open-ended and never finish.
- [Issues](linear-issues.md) and [pull requests](github-pull-requests.md): not defined yet.

## Limits

We have no numeric limits yet. The control is visibility: we watch the counts and judge; the project-level count is reviewed in the [Weekly](weekly.md). Setting limits is the next decision, and the likely shape is a limit relative to the size of the Product Engineering team. Beyond that, the goal is metrics that measure work in progress at every level, so that the counts are tracked over time rather than read off a view.

---

[←&ensp;Previous: Change lineage](change-lineage.md)&ensp;|&ensp;[Next: Observable behaviour&ensp;→](observable-behaviour.md)
