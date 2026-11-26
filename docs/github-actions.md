# GitHub Actions: a practical introduction

GitHub Actions reads workflow definitions from `.github/workflows/` in your
repository. Each workflow is a YAML file ending in `.yml` **or** `.yaml`.
Workflows outside that directory are examples, not active workflows.

## Your first workflow

In a repository you control, create `.github/workflows/hello.yaml`:

```yaml
name: Hello
on:
  push:
  pull_request:
  workflow_dispatch:
permissions:
  contents: read
jobs:
  hello:
    runs-on: ubuntu-latest
    steps:
      - name: Say hello
        run: echo "Hello from GitHub Actions"
```

Commit and push the file to a branch. A `push` event can trigger the workflow
on that branch. Open your repository's **Actions** tab, choose **Hello**, and
open a run to see its job and step logs. A pull request targeting the default
branch can trigger a separate run. `workflow_dispatch` adds a manual trigger
when the workflow exists on the default branch; use **Run workflow** in the
Actions tab to choose a branch.

This minimal job does not need source files or secrets and executes on a
GitHub-hosted Linux runner. Runner availability and billing depend on the
repository and account; see the GitHub documentation. Actions can be disabled
by organizational policy.

## Read the structure

| Key | Purpose |
| --- | --- |
| `name` | Human-readable workflow name |
| `on` | Events that start a workflow |
| `permissions` | Scope the automatic `GITHUB_TOKEN` |
| `jobs` | Independent units of work, optionally connected with `needs` |
| `runs-on` | Select a runner |
| `steps` | Ordered operations within a job |
| `run` / `uses` | Execute a shell command / invoke an action |

`on` is a GitHub workflow key, not a YAML programming keyword. Some YAML 1.1
parsers convert it to boolean `true`; that does not mean you should rename it
in the GitHub file. Use a parser compatible with the consumer or quote `"on"`
if your tooling requires it.

## Add a checkout and test

Most jobs need to fetch repository contents explicitly:

```yaml
name: Python tests
on:
  push:
  pull_request:
permissions:
  contents: read
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7
      - uses: actions/setup-python@v7
        with:
          python-version: '3.12'
      - run: python -m unittest discover -s tests -v
```

This expects Python `unittest` tests in `tests/`; adapt it for your project.
`uses` refers to an action, `with` supplies inputs, and `run` runs a shell
command. Jobs start in a fresh runner, and steps in the same job share its
workspace. The version tags above keep the example readable; for stronger
supply-chain protection, pin third-party and GitHub actions to reviewed full
commit SHAs and maintain those pins.

These action versions use Node 24. GitHub-hosted runners are maintained by
GitHub; if you use self-hosted runners, check each action's README for its
minimum runner version and platform support before upgrading.

## Where to go next

Learn [workflow events, inputs, matrices, caching, and artifacts](github-workflows.md),
then read [security](security.md). Use the copyable files in the
[example catalog](examples.md) and complete [lab 3](labs.md).
