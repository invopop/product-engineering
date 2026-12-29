# GitHub

[GitHub](https://github.com) is the tool where Product Engineering keeps its code and reviews the changes to it. It holds the bottom two levels of the [change lineage](change-lineage.md): [pull requests](github-pull-requests.md) and [commits](github-commits.md).

## Cohesion principle

We design pull requests and commits to make the work easier for the reviewer, and for a future agent looking at the changes in a branch. So both ideally follow one cohesion principle: each groups changes that belong together. They are not the history of how the work was developed.

## Pull requests

A [Linear issue](linear-issues.md) is typically implemented by one [pull request](github-pull-requests.md), sometimes several. The pull request's description summarises the issue briefly, references it, and says what changes and why, highlighting any change to existing [observable behaviour](observable-behaviour.md). A teammate approves it.

## Commits

A pull request holds one or several [commits](github-commits.md). Their messages are capitalised imperatives without prefixes.

---

[←&ensp;Previous: Linear issues](linear-issues.md)&ensp;|&ensp;[Next: Pull requests&ensp;→](github-pull-requests.md)
