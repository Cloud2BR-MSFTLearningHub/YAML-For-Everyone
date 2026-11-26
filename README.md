# YAML for Everyone

Practical, open-source lessons and examples for reading, writing, validating,
and safely using YAML in GitHub and everyday development.

[![Validation](https://github.com/Cloud2BR-MSFTLearningHub/YAML-For-Everyone/actions/workflows/validate.yml/badge.svg)](https://github.com/Cloud2BR-MSFTLearningHub/YAML-For-Everyone/actions/workflows/validate.yml)

[Read the learning site](https://cloud2br-msftlearninghub.github.io/YAML-For-Everyone/) |
[Start learning](docs/getting-started.md) |
[GitHub Actions guide](docs/github-actions.md) |
[Examples](examples/README.md) |
[Contribute](CONTRIBUTING.md)

## Your learning path

1. [Get started](docs/getting-started.md): create and check your first file.
2. [Learn the syntax](docs/syntax.md): mappings, sequences, indentation, and comments.
3. [Understand values](docs/scalars.md): quoting, types, and multiline text.
4. [Compose documents](docs/advanced.md): anchors, aliases, and multiple documents.
5. [Validate and troubleshoot](docs/validation.md): distinguish syntax from application rules.
6. [Use YAML with GitHub](docs/github-actions.md): workflows, jobs, events, expressions, and permissions.
7. [Build the hands-on labs](docs/labs.md): practice from a small file to a CI workflow.

Both `.yaml` and `.yml` are YAML filename extensions; neither changes YAML
syntax. The application consuming a file determines its name, location,
schema, and supported features. GitHub Actions accepts both extensions in
`.github/workflows/`. See [GitHub configuration](docs/github-configuration.md)
for other GitHub features and their specific paths.

## What's inside

| Area | Contents |
| --- | --- |
| `docs/` | Guided lessons, GitHub reference, labs, solutions, and troubleshooting |
| `examples/basics/` | Small, parseable `.yaml` and `.yml` examples |
| `examples/github/` | Copyable Actions workflows and GitHub configuration templates |
| `examples/projects/` | A small Python application and validation workflow lab |
| `.github/workflows/` | Checks and GitHub Pages deployment for this repository |
| `tests/` | Automated checks for examples and the sample application |

The examples are learning material, not production-ready configurations.
Review permissions, action versions, dependencies, and deployment settings
for your own environment. No example requires cloud credentials or deploys
infrastructure.

## Validate locally

Requirements: Python 3.11 or later and Git. From the repository root:

```shell
python -m pip install -r requirements.txt
python -m yamllint .
python -m unittest discover -s tests -v
python -m mkdocs build --strict
```

GitHub Actions additionally checks the workflow files with actionlint. To
preview the website locally, run `python -m mkdocs serve` and open the URL
printed in the terminal. See [validation](docs/validation.md) for what each
check does and does not prove.

## Community

Read [CONTRIBUTING.md](CONTRIBUTING.md) and [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).
The repository retains its existing [GPL-3.0 license](LICENSE). Links to
external documentation are references, not official endorsements.
