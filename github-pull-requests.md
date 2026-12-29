# Pull requests

A pull request in [GitHub](github.md) is a change to the code that a teammate reviews and approves.

In the [change lineage](change-lineage.md), a pull request implements a [Linear issue](linear-issues.md), in full or in part, and is made of one or several [commits](github-commits.md).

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

We give reviews priority. A pull request waiting for a review is blocked, and a blocked change is an easy excuse to start something else, which increases the [work in progress](work-in-progress.md). This is about priority, not about rushing the review.

## Continuous delivery

We practise continuous delivery: merging a pull request typically releases the change to production, with no manual step. Our repositories usually have [three GitHub Actions](https://github.com/invopop/popapp/tree/main/.github/workflows) for it:

- **Lint.** Runs on every pull request, to catch problems before the review.
- **Test.** Runs on every pull request, for the same reason.
- **Release.** Runs when a pull request is merged to `main`, and releases the change. It also builds the [releases to staging](path-to-production.md#check-it-in-staging).

---

[←&ensp;Previous: GitHub](github.md)&ensp;|&ensp;[Next: Commits&ensp;→](github-commits.md)
