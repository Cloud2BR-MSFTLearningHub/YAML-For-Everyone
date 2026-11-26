# GitHub configuration files

Different GitHub features consume YAML in different locations. The extension
alone does not activate a feature.

| Feature | Location and naming | Purpose |
| --- | --- | --- |
| Actions workflows | `.github/workflows/*.yml` or `*.yaml` | Define events and jobs |
| Composite or other action metadata | `action.yml` or `action.yaml` in the action directory | Define an action's inputs and implementation |
| Issue forms | `.github/ISSUE_TEMPLATE/<name>.yml` | Define form fields for new issues |
| Issue template configuration | `.github/ISSUE_TEMPLATE/config.yml` | Configure blank issues and contact links |
| Dependabot | `.github/dependabot.yml` | Configure dependency update checks |
| Funding | `.github/FUNDING.yml` | Configure supported sponsor links |

Use the exact prescribed filename when a feature specifies one. Consult the
current documentation for the specific feature instead of assuming every
GitHub configuration file accepts both extensions. `CODEOWNERS`, for example,
is **not** YAML.

## Issue form

In a repository with issues enabled, create
`.github/ISSUE_TEMPLATE/bug-report.yml`:

```yaml
name: Bug report
description: Report a reproducible problem
title: '[Bug]: '
body:
  - type: textarea
    id: steps
    attributes:
      label: Steps to reproduce
      description: Explain what happened and what you expected.
    validations:
      required: true
```

Commit the form on the default branch, open **Issues > New issue**, and select
it. GitHub applies its own issue-form schema. Forms require public repositories
or appropriate private-repository feature availability; check current GitHub
documentation and your organization's settings.

## Dependabot

For a Python project with a requirements file at the repository root:

```yaml
version: 2
updates:
  - package-ecosystem: pip
    directory: /
    schedule:
      interval: weekly
  - package-ecosystem: github-actions
    directory: /
    schedule:
      interval: weekly
```

Save as `.github/dependabot.yml` on the default branch. Dependabot opens
update pull requests when supported manifests and settings permit. Review
each update and run tests; updates are not guaranteed safe. The
[example catalog](examples.md) contains ready-to-adapt templates.

Do not enable these features merely by copying the examples folder: GitHub
only recognizes files at the documented locations.
