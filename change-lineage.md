# Change lineage

Every change has a lineage: commit, pull request, issue, project, initiative. The bottom two live in [GitHub](github.md), the top three in [Linear](linear.md). The lineage is what lets any commit be traced back to the functional area it serves and lets us count [work in progress](work-in-progress.md) at each level above commits.

## The levels

- [Initiatives](linear-initiatives.md) answer "which area of the platform is this for?". An initiative is a top-level functional area of the Invopop platform, such as a region or an integration.
- [Projects](linear-projects.md) answer "what are we shipping, and when?". A project is a defined scope within an initiative, and the unit we plan and prioritise.
- [Issues](linear-issues.md) answer "what change are we delivering?". An issue is a unit of work that delivers one change to the product.
- [Pull requests](github-pull-requests.md) implement issues: typically one per issue, sometimes several. Each references its issue.
- [Commits](github-commits.md) belong to a pull request.

## Traceability

We aim to trace every change from commit to initiative. The full lineage is what makes the initiatives view in Linear a true high-level picture of everything the team is doing. If a change skips a level, the picture has holes.

A minor change is traced too. It needs no project of its own: it goes in the initiative's [small batch project](linear-small-batch-projects.md), which keeps the lineage from turning into bureaucracy.

The exception is a change that has no initiative to attach to, where creating one would be artificial. It may be left orphan: its lineage stops short of an initiative.

How far an orphan's lineage goes depends on its size. A minor change may be just a pull request; a larger one may get an issue, or a project without an initiative.

---

[←&ensp;Previous: Context over rules](context-over-rules.md)&ensp;|&ensp;[Next: Observable behaviour&ensp;→](observable-behaviour.md)
