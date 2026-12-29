# Pull requests

A pull request in [GitHub](github.md) implements a [Linear issue](linear-issues.md), in full or in part. It is the level of the [change lineage](change-lineage.md) that a teammate reviews and approves.

## Pull requests per issue

An issue is typically implemented by one pull request. It takes several when:

- the change affects several repositories, or
- the change splits into sub-changes that are each cohesive on their own.

Several pull requests for one issue follow the [cohesion principle](github.md#cohesion-principle).

## Description

Keep the description short. It holds, in this order:

1. A very short summary of the Linear issue. The issue has the detail; don't repeat it.
2. A reference to the issue with one of Linear's magic words: a closing one (`Closes PLT-123`) when the pull request closes the issue, a non-closing one (`Part of PLT-123`) when it implements only part of it. An [orphan](change-lineage.md#traceability) change has no issue to reference.
3. The changes implemented and the motivation behind the main decisions.
4. What the pull request does to [observable behaviour](observable-behaviour.md): which of the three kinds of change it is. Highlight a change to existing behaviour, because that is what the reviewer focuses on.

## Approval

A pull request needs the approval of someone other than its author before it merges; GitHub enforces this through branch protection. The approver is typically a member of the author's [team](teams.md). The team owns the change, not only its author, and review promotes learning across the team.

A team member with admin permissions can merge without approval. We avoid it as much as possible and keep it for minor changes.

---

[←&ensp;Previous: GitHub](github.md)&ensp;|&ensp;[Next: Commits&ensp;→](github-commits.md)
