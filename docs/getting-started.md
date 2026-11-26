# Getting started

## Prerequisites

You need a text editor, a terminal, Python 3.11 or later, and Git to follow the
repository examples. For GitHub labs, use a GitHub account and a repository
where you can create branches and enable Actions. No cloud account is required.

Clone and enter the learning repository:

```shell
git clone https://github.com/Cloud2BR-MSFTLearningHub/YAML-For-Everyone.git
cd YAML-For-Everyone
python -m pip install -r requirements.txt
```

In PowerShell, the same commands work; `py` can be used instead of `python` if
that is how Python is installed. A virtual environment is recommended:

```shell
python -m venv .venv
```

Activate it using your platform's
[Python instructions](https://docs.python.org/3/library/venv.html#how-venvs-work)
before installing dependencies.

## Write your first file

Create `hello.yaml` (or `hello.yml`) in a scratch directory:

```yaml
name: YAML learner
enabled: true
topics:
  - YAML syntax
  - GitHub Actions
```

`name` and `enabled` are mapping keys; `topics` holds a sequence. Indentation
shows the relationship. Use spaces rather than tabs for indentation.

Run `python -m yamllint hello.yaml` (replace the filename if you used `.yml`).
Exit code 0 means there are no lint errors; the default configuration may
still warn that the optional `---` document marker is missing. Linting does
not verify that a particular application accepts these keys. Open the file in
your editor and change the name or add another topic.

## Validate this repository

From its root:

```shell
python -m yamllint .
python -m unittest discover -s tests -v
python -m mkdocs build --strict
python -m mkdocs serve
```

The final command runs a local preview until interrupted with Ctrl+C. Build
output is written to ignored `site/`. See [validation](validation.md) for
workflow-specific checks and [labs](labs.md) for exercises.

## Next steps

Continue with [syntax](syntax.md), then [scalar values](scalars.md). If you
already know YAML, jump to [GitHub Actions](github-actions.md).
