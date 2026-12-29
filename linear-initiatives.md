# Linear initiatives

An initiative in [Linear](linear.md) is a top-level functional area of the Invopop platform.

It is the top level of the [change lineage](change-lineage.md), and holds all the work on its area, organised in [projects](linear-projects.md).

## What qualifies as an initiative

Work is one initiative when it forms one cohesive area, independent of other initiatives. As a rule of thumb, that is one [app](https://docs.invopop.com/apps/index) or service of the Invopop platform, but the match is not exact in either direction:

- **One initiative can span several apps or services.** For example, [Ask](https://linear.app/invopop/initiative/ask-cd57f6876597) covers all customer-facing AI functionality, wherever it appears on the platform; internal AI tooling is not part of it. A region may need several apps or services, and they all belong to the region's initiative.
- **One service can hold several initiatives.** For instance, [Admin](https://linear.app/invopop/initiative/admin-56d4092677ad) and [Billing](https://linear.app/invopop/initiative/billing-b3079b0cfd81) are separate initiatives, though both are implemented in the Access service, because each is cohesive on its own.

## Status

We use Linear's initiative statuses as Linear defines them. Most initiatives are `Active` and stay there, because an area is never finished: there is always more that could be built. `Completed` is rare.

Status is also what makes an initiative count as [work in progress](work-in-progress.md): an `Active` initiative is in progress, and any other is not.

## Stage

Status says whether we are working on an area, not how mature the area is. For that we use the `Stage` label, a single-select initiative label group with three values an initiative moves through in turn:

1. **Gestation.** No version of the area has shipped to production yet. The work is product discovery or a first implementation.
2. **Maturation.** A first version is live in production, and we have a list of changes and improvements we intend to make.
3. **Maintenance.** In principle nothing is left to add, or what is left we have deliberately decided not to build. The work is fixing bugs, improving performance and routine technical upkeep.

Every `Active` initiative carries a `Stage` label, set the moment it becomes `Active` and moved forward as the area matures. `Planned` and `Proposed` initiatives carry none: before work starts there is nothing to stage.

`Stage` says how much an initiative weighs in the [work in progress](work-in-progress.md) count. The stage describes how much of the area is still to be built, and so how much work the area will generate: an initiative in `Gestation` weighs more than one in `Maturation`, and one in `Maintenance` weighs little.

## Projects

An initiative holds its work as [projects](linear-projects.md). Once `Active`, it generally gets a [small batch project](linear-small-batch-projects.md) for the changes too small to earn a project of their own. A `Proposed` initiative has no projects, except a country's launch project, which holds [customer interest](customer-interest.md) in that country.

## Other fields

A region's initiative is named `Region: <Country>`.

Every `Active` initiative has a lead team, one of our [teams](teams.md). A `Proposed` initiative may carry a tentative one; the lead team only needs to be set when the initiative becomes `Active`. We leave the `Owner` field empty: the lead team is responsible for the initiative, not one person.

We do not set target dates on initiatives. An initiative is open-ended by nature, while [projects](linear-projects.md) and [issues](linear-issues.md) are close-ended, so only they carry target dates.

---

[←&ensp;Previous: Linear](linear.md)&ensp;|&ensp;[Next: Linear projects&ensp;→](linear-projects.md)
