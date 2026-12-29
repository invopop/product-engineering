# Commits

A commit in [GitHub](github.md) is the smallest unit of change to the code.

It is the bottom level of the [change lineage](change-lineage.md), and belongs to a [pull request](github-pull-requests.md).

## Cohesion

When a pull request has several commits, ideally they follow the [cohesion principle](github.md#cohesion-principle). To get there, rewrite the earlier commit instead of adding one that undoes it: a fixup commit and a rebase, or any other way of rewriting the branch.

## Message

- Write the subject in the imperative mood, first word capitalised. It should read well after "This commit will…".
- Don't prefix the subject: no labels, no package prefixes.
- We typically don't write a body. The code the commit changes and the pull request give any additional context.

---

[←&ensp;Previous: Pull requests](github-pull-requests.md)&ensp;|&ensp;[Next: Pylon&ensp;→](pylon.md)
