# Python app and CI lab

This small, dependency-free app counts topics in a learning plan. It demonstrates
how an application and its tests relate to a GitHub Actions workflow.

## Run locally

From the repository root:

```shell
python examples/projects/python-app/app.py
python -m unittest discover -s examples/projects/python-app -p "test_*.py" -v
```

The app prints `Topics: 2`; the tests should pass. There are no credentials,
cloud resources, or deployment steps.

## Run on GitHub

1. Copy `examples/projects/python-app/` into a repository you control, keeping
   the same directory path, and copy `ci.yml` to `.github/workflows/python-lab.yml`.
2. Commit and push a branch. Open **Actions** and inspect the Python lab run.
3. Change a test expectation, push to your branch, and observe a failed run.
   Restore the expectation and verify that the run succeeds.

The workflow's `working-directory` assumes the exact path above. If you move
the application, update it accordingly. Workflow examples are inactive until
placed in `.github/workflows/`; GitHub accepts either extension there.
