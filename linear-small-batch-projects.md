# Small batch projects

A small batch project is the one [project](linear-projects.md) in a [Linear](linear.md) [initiative](linear-initiatives.md) that holds the changes too small to earn a project of their own: bug fixes, performance improvements, minor changes in behaviour.

It exists for traceability: we want a minor change to trace back to an initiative like any other ([change lineage](change-lineage.md)), and without the small batch project it would be orphaned.

## When we create it

We generally create it when the initiative becomes [`Active`](linear-initiatives.md#status). Before that, no one is working on the area, so there are no small changes for it to hold.

## What goes in it

Every change in the initiative that does not [get its own project](linear-projects.md#when-a-change-gets-its-own-project), each as one [issue](linear-issues.md).

## How it differs from other projects

- It is named `<Initiative> small batch` and carries the `Small batch` project label. The label is what lets a view filter small batch projects out.
- It is open-ended and never finishes. Its [status](linear-projects.md#status) is `Implementing`.
- Because it never finishes, it never counts as [work in progress](work-in-progress.md).

---

[←&ensp;Previous: Linear projects](linear-projects.md)&ensp;|&ensp;[Next: Linear issues&ensp;→](linear-issues.md)
