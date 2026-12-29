# Customer interest

We record a customer's interest in a country we don't support yet as a customer request on the country's launch [project](linear-projects.md) in [Linear](linear.md). It is, for now, the one exception to [what goes into Linear](linear.md#what-goes-into-linear): we hold it in a [`Proposed`](linear-initiatives.md#status) initiative and a launch project even though we have not decided to launch the country, because we have nowhere else to record this interest and it will be valuable later.

## Setting up the country

A customer request needs a project, so the country gets a [launch project](linear-projects.md#fields) even though no one is working on it yet. If the country has no [initiative](linear-initiatives.md):

1. Create the initiative [`Region: <Country>`](linear-initiatives.md#other-fields) with status `Proposed`.
2. Create the project `<Country>: Launch` in that initiative, with [status](linear-projects.md#status) `Backlog`.
3. Attach the customer request to the project.

If the initiative and its launch project already exist, attach the request to the launch project.

## Recording a request

Set the customer request's `Source` to where the interest came from, for example a [Pylon](pylon.md) issue. In `Request details`, note when the customer needs it, if they say. If we commit to the customer, that date sets the project's [target date](linear-projects.md#fields).

---

[←&ensp;Previous: Observable behaviour](observable-behaviour.md)
