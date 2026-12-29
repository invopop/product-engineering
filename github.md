# GitHub

[GitHub](https://github.com) is the tool where Product Engineering keeps its code and reviews the changes to it. It holds the bottom two levels of the [change lineage](change-lineage.md): [pull requests](github-pull-requests.md) and [commits](github-commits.md).

## What we keep in GitHub

- **[Pull requests](github-pull-requests.md):** a change that implements a [Linear issue](linear-issues.md), in full or in part, and that a teammate reviews.
- **[Commits](github-commits.md):** the groups of related changes a pull request is made of.

## Cohesion principle

We design pull requests and commits to make the work easier for the reviewer, and for a future agent looking at the changes in a branch. So both ideally follow one cohesion principle: each groups changes that belong together. They are not the history of how the work was developed.

---

[←&ensp;Previous: Linear issues](linear-issues.md)&ensp;|&ensp;[Next: Pull requests&ensp;→](github-pull-requests.md)
