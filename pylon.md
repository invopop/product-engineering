# Pylon

[Pylon](https://usepylon.com) is our customer support tracker: the single interface to all our support channels, such as email, Slack and the support widget in the Console. Every support request that reaches us through any of them becomes a Pylon issue.

## Requests that lead to work

Some support requests point to work on the product: a bug, a change in behaviour, a gap in functionality, a country we don't support yet. Linear holds only [work we intend to do](linear.md#what-goes-into-linear), so what happens to the request depends on what it asks for:

- **A change we have decided to make in the short term.** It becomes a [Linear issue](#from-a-support-request-to-a-linear-issue).
- **Interest in a country we don't support yet.** We record it as [customer interest](customer-interest.md) on the country's [launch project](linear-projects.md#fields).
- **Anything else**, such as a gap in functionality or a new feature. It does not go into Linear by default. We discuss it internally and decide what to do with it.

## From a support request to a Linear issue

When a request leads to a change we have decided to make in the short term:

1. Create a [Linear issue](linear-issues.md) for the change.
2. Put it in the [project](linear-projects.md) the change belongs to. Most of these changes are small, so that is usually the initiative's [small batch project](linear-small-batch-projects.md).
3. Link it to the Pylon issue through Pylon's Linear integration.

When the Linear issue is completed, Pylon moves the linked Pylon issue to the `On You` status with a note. That is our reminder to tell the customer who reported or asked for the change.

---

[←&ensp;Previous: Commits](github-commits.md)&ensp;|&ensp;[Next: Context over rules&ensp;→](context-over-rules.md)
