# Path to production

The path to production is the route a feature or a fix takes from a problem to a release in production.

## Understand the problem

Before working on a solution, we work out which problem needs solving and write it down. For a simple problem, talking to a colleague or asking in the right Slack channel may be enough. A large one that needs discussion and design may deserve a document using the [POP format](https://app.notion.com/p/0ad1d845c0024f12ba3bfcc37c05e94a). Once we intend to do the work, it [goes into Linear](linear.md#what-goes-into-linear).

## Decide the behaviour

Nowadays AI agents write most of our code. The developer's main job is to make sure the [observable behaviour](observable-behaviour.md) is well designed, and that depends on the decisions behind it: what inputs the system takes, what outputs it gives and how people use it.

Those decisions are ours to make, even when agents help us with them. A person reviews how they turned out and is happy with the result before the change goes out. Most of the review and the [check in staging](#check-it-in-staging) is about this.

## Test locally

We cover the code with unit or functional tests, and add integration tests where practical.

Our code does a lot of data processing, so we want test data that looks realistic. Realistic doesn't mean real: we make the data up, and keep real-world data out of our tests.

## Open a pull request

The change goes into a [pull request](github-pull-requests.md), where linting and tests run and a teammate [approves it](github-pull-requests.md#approval).

## Check it in staging

Staging is where we use the change before it merges and see whether its behaviour is well designed. It is most worth it for a complex change, or one that needs a visual check.

Staging is also a good place to demo the change to teammates or other stakeholders within the company.

To release to staging, commit your changes and run `mage release` on your branch, a command most of our app repositories have. It tags the last commit with the branch name and a timestamp and pushes the tag. [GitHub Actions](github-pull-requests.md#continuous-delivery) then builds the change, and staging picks it up.

- Staging runs the most recent release, whichever branch it comes from, so yours replaces the one that was there.
- Avoid a `/` in the branch name. In most repositories a tag with a `/` doesn't start the build, and nothing reports an error.

## Release to production

Merging the pull request typically releases the change to production, through our [continuous delivery](github-pull-requests.md#continuous-delivery).

---

[←&ensp;Previous: Observable behaviour](observable-behaviour.md)&ensp;|&ensp;[Next: Work in progress&ensp;→](work-in-progress.md)
