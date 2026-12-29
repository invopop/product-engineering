# Observable behaviour

Observable behaviour is anything our system does that its users can observe, whether or not we ever promised it. We flag any change to it in the pull request description, because a customer may already depend on it.

## Why it is part of the contract

With enough users of an API, somebody depends on every behaviour they can observe ([Hyrum's law](https://www.hyrumslaw.com/)). So an observable behaviour is part of the contract even when the contract does not mention it.

## Three kinds of change

- **Changes existing behaviour.** Something users can already observe behaves differently. This is the kind that can break a customer, so it is what the reviewer focuses on.
- **Only adds new behaviour.** Nothing that existed behaves differently.
- **Changes no behaviour.** A refactoring.

The [description](github-pull-requests.md#description) of a pull request states which kind of change it makes.

---

[←&ensp;Previous: Work in progress](work-in-progress.md)&ensp;|&ensp;[Next: Customer interest&ensp;→](customer-interest.md)
