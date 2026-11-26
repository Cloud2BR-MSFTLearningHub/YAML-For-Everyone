# Example catalog

All examples are in the
[source repository](https://github.com/Cloud2BR-MSFTLearningHub/YAML-For-Everyone/tree/main/examples).
They deliberately use both `.yaml` and `.yml`.

| Example | What it teaches | File |
| --- | --- | --- |
| Service configuration | Nesting, sequences, booleans | [service.yaml](https://github.com/Cloud2BR-MSFTLearningHub/YAML-For-Everyone/blob/main/examples/basics/service.yaml) |
| Values | Quoted scalars and block strings | [scalars.yml](https://github.com/Cloud2BR-MSFTLearningHub/YAML-For-Everyone/blob/main/examples/basics/scalars.yml) |
| Kubernetes-style stream | Multiple YAML documents | [multi-document.yaml](https://github.com/Cloud2BR-MSFTLearningHub/YAML-For-Everyone/blob/main/examples/basics/multi-document.yaml) |
| Basic CI | Events, permissions, a job and step | [basic-ci.yaml](https://github.com/Cloud2BR-MSFTLearningHub/YAML-For-Everyone/blob/main/examples/github/basic-ci.yaml) |
| Python CI | Checkout, setup, matrix and tests | [python-ci.yml](https://github.com/Cloud2BR-MSFTLearningHub/YAML-For-Everyone/blob/main/examples/github/python-ci.yml) |
| Manual report | Inputs, job outputs, and artifacts | [manual-report.yaml](https://github.com/Cloud2BR-MSFTLearningHub/YAML-For-Everyone/blob/main/examples/github/manual-report.yaml) |
| Issue form | Required GitHub issue input | [bug-report.yml](https://github.com/Cloud2BR-MSFTLearningHub/YAML-For-Everyone/blob/main/examples/github/bug-report.yml) |
| Dependabot | Python and Actions update schedules | [dependabot.yml](https://github.com/Cloud2BR-MSFTLearningHub/YAML-For-Everyone/blob/main/examples/github/dependabot.yml) |
| Python project | Local tests and a GitHub workflow | [project README](https://github.com/Cloud2BR-MSFTLearningHub/YAML-For-Everyone/tree/main/examples/projects/python-app) |

These are inert examples until copied to the consuming application's expected
location. The Kubernetes-style file is for reading and parsing; no cluster
or deployment is required. GitHub workflow examples need to be reviewed and
placed in `.github/workflows/` before GitHub will run them. See
[GitHub configuration](github-configuration.md) for other exact paths.
