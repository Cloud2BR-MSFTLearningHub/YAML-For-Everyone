# Example catalog

These are educational examples, not active GitHub configuration files.
Review each file before adapting it. Both `.yaml` and `.yml` appear intentionally.

| File | Purpose | How to try it |
| --- | --- | --- |
| [basics/service.yaml](basics/service.yaml) | Mappings, lists, and values | Parse or lint locally |
| [basics/scalars.yml](basics/scalars.yml) | Quoting and block strings | Parse and compare values |
| [basics/multi-document.yaml](basics/multi-document.yaml) | Kubernetes-style multi-document stream | Parse all documents; no cluster required |
| [github/basic-ci.yaml](github/basic-ci.yaml) | Minimal GitHub Actions workflow | Copy to `.github/workflows/` in your own repository |
| [github/python-ci.yml](github/python-ci.yml) | Python test matrix | Copy to `.github/workflows/` in a Python project with `tests/` |
| [github/manual-report.yaml](github/manual-report.yaml) | Manual inputs, job outputs, and artifacts | Copy to `.github/workflows/`, merge to the default branch, and run manually |
| [github/bug-report.yml](github/bug-report.yml) | GitHub issue form | Copy to `.github/ISSUE_TEMPLATE/` on the default branch |
| [github/dependabot.yml](github/dependabot.yml) | Dependabot pip and Actions updates | Copy to `.github/dependabot.yml` and review ecosystems |
| [projects/python-app/](projects/python-app/) | Small Python app and CI lab | Follow its README; run tests locally |

Run `python -m yamllint .` and `python -m unittest discover -s tests -v`
from the repository root. See [validation](../docs/validation.md) for what
these checks cover. The Kubernetes example is a syntax illustration only;
applying it requires a cluster and review of its schema and permissions.
