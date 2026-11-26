# Validation and schemas

## Four different checks

| Layer | Question | Example tool |
| --- | --- | --- |
| Syntax | Is this a well-formed YAML stream? | YAML parser |
| Style and common mistakes | Are indentation and duplicate keys consistent? | yamllint |
| Consumer schema | Does the application accept the keys and structure? | actionlint for GitHub Actions |
| Runtime | Does it actually work in the target environment? | Run a workflow in a controlled repository |

Passing one layer does not prove the others. A workflow can parse correctly
and still contain a wrong event name, invalid expression, missing permission,
or a command that fails on a runner.

## Lint both filename extensions

Install the project's dependencies and run from the repository root:

```shell
python -m pip install -r requirements.txt
python -m yamllint .
python -m unittest discover -s tests -v
python -m mkdocs build --strict
```

The repo config lints both `.yaml` and `.yml`, detects duplicate keys, and
allows GitHub's unquoted `on` key. The tests use `yaml.BaseLoader` to inspect
structure without PyYAML's YAML 1.1 implicit boolean conversion. This is
appropriate for structural checks, **not** a substitute for validating
application types or interpreting data exactly as GitHub does.

## Validate GitHub workflows

[actionlint](https://github.com/rhysd/actionlint) checks Actions-specific
syntax and many expression errors. Install it following its documentation:

```shell
actionlint .github/workflows/validate.yml examples/github/basic-ci.yaml examples/github/python-ci.yml examples/github/manual-report.yaml examples/projects/python-app/ci.yml
```

The CI job also runs actionlint. Copy examples to `.github/workflows/` in your
own repository only after reviewing them. Check the Actions tab for real
runner results; actionlint cannot prove every shell command, action behavior,
secret, network call, or branch protection rule is correct.

## Schemas and editors

A YAML schema constrains which keys and value types are allowed. An editor's
YAML extension can use schemas for completion and diagnostics. Associate the
correct schema with the correct path, including both suffixes when appropriate;
a schema for Kubernetes will not validate a GitHub Actions workflow. Use the
consumer's documentation as the source of truth.

## Security

Use safe loaders for untrusted YAML, limit input size and alias expansion,
and never deserialize arbitrary language-specific object tags. Avoid pasting
credentials into files or logs. See [security](security.md).
