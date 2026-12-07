# GitHub Actions workflows in depth

## Events and filters

```yaml
on:
  push:
    branches: [main]
    paths:
      - '**/*.yaml'
      - '**/*.yml'
  pull_request:
    branches: [main]
  workflow_dispatch:
```

This example runs on pushes to `main` that change matching YAML paths, on pull
requests **targeting** `main`, and on manual dispatch. The path filter shown
applies only to `push`, not to `pull_request` or manual runs. Branch and path
filters have their own matching semantics; path filters are not evaluated for
tag pushes. Skipped required workflows can leave checks pending: design branch
protection with filtering in mind. See the official
[workflow syntax](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax).

Scheduled runs use UTC by default, or an optional IANA `timezone` alongside
the cron expression. They run on the default branch; GitHub may delay
scheduled jobs, and a schedule is not an exact-time guarantee. See the
[schedule event documentation](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule).

```yaml
on:
  schedule:
    - cron: '0 9 * * 1-5'
      timezone: America/New_York
```

## Jobs, dependencies, and matrices

Jobs run in parallel by default on separate runners. Use `needs` when one
depends on another. A matrix expands one job into several combinations:

```yaml
jobs:
  test:
    runs-on: ubuntu-latest
    strategy:
      fail-fast: false
      matrix:
        python: ['3.10', '3.12']
    steps:
      - uses: actions/checkout@v7
      - uses: actions/setup-python@v7
        with:
          python-version: ${{ matrix.python }}
      - run: python -m unittest discover -s tests -v
  report:
    needs: test
    runs-on: ubuntu-latest
    steps:
      - run: echo "All matrix jobs passed"
```

The report job normally runs only when its dependencies succeed. Each matrix
job gets its own runner. Set timeouts and concurrency controls as appropriate
to your project.

## Variables, contexts, and expressions

`env` defines environment variables; `${{ ... }}` is GitHub Actions
expression syntax evaluated in supported workflow fields. Shell variables
such as `$NAME` are expanded by the runner's shell, after the workflow is
processed. Expressions are not YAML syntax.

```yaml
steps:
  - name: Display the event name
    env:
      EVENT_NAME: ${{ github.event_name }}
    run: |
      printf 'Event: %s\n' "$EVENT_NAME"
```

Pass untrusted context values through environment variables rather than
interpolating them directly into shell source. Quote shell expansions. This
avoids a common script-injection pattern, but does not make untrusted values
safe for every downstream use.

## Secrets, outputs, artifacts, and cache

- Add secrets in repository, organization, or environment settings and refer to
  them with `${{ secrets.NAME }}` only where needed. Do not print or commit
  them; masking is not a guarantee against disclosure. Secrets other than
  `GITHUB_TOKEN` are generally unavailable to workflows from forks.
- A step can write `name=value` to `$GITHUB_OUTPUT` and be referenced by a
  later step via `steps.<id>.outputs.<name>`. Use the documented multiline
  syntax when the value contains line breaks.
- Upload artifacts to keep build outputs or reports after a run and download
  them in dependent jobs. Artifacts are not secret stores.
- Cache dependency downloads to reduce repeated work. Do not cache secrets or
  assume a cache is trusted; a cache key and dependency lockfiles matter.

The [manual report example](https://github.com/Cloud2BR-MSFTLearningHub/YAML-For-Everyone/blob/main/examples/github/manual-report.yaml)
combines a typed `workflow_dispatch` input, a step output, a job output, and an
artifact downloaded by a dependent job. It writes a text report; it does not
deploy anything. Put it in `.github/workflows/`, merge it to the default branch,
and choose **Run workflow** to try it. To inspect the artifact, open the run's
summary. Artifacts have a limited retention period and may be downloaded by
people with the appropriate repository access.

## Reusable workflows and environments

A workflow called with `workflow_call` can centralize repeated jobs; callers
must explicitly pass required inputs and secrets and must not grant more token
permissions than intended. Environment protection rules and approvals can
gate deployments. Neither automatically makes untrusted code safe.

For example, a reusable workflow at `.github/workflows/reusable.yml` can declare
`on: workflow_call`; a calling job invokes it with
`uses: ./.github/workflows/reusable.yml`. A reusable workflow is called at the
job level, not inside `steps`, and the local path is relative to the repository
root. Inputs must be declared in the called workflow. For actions invoked inside
steps, use `uses` at the step level instead. Consult GitHub's
[reusable workflows documentation](https://docs.github.com/en/actions/how-tos/reuse-automations/reuse-workflows)
for permissions, secrets, outputs, and nesting rules.

For real examples, see the [catalog](examples.md). Before any deployment,
read [security](security.md) and GitHub's current documentation for your
repository and organization policies.
