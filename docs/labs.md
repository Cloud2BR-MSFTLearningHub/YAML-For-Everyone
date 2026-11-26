# Hands-on labs and solutions

Use a scratch directory or a repository you control. No lab needs paid cloud
resources. The commands below assume Python and the dependencies installed as
described in [getting started](getting-started.md).

## Lab 1: a learning plan

**Goal:** Create `plan.yaml` with a learner name and a list of two topics.

1. Write a mapping with `name` and `topics`.
2. Indent each list item beneath `topics`.
3. Run `python -m yamllint plan.yaml`.
4. Change the filename to `plan.yml` and run the same check with the new name.

**Expected:** Both files use the same syntax and pass the linter. The extension
alone does not change the document.

??? success "One solution"

    ```yaml
    name: learner
    topics:
      - YAML
      - GitHub Actions
    ```

## Lab 2: preserve values

**Goal:** Store version `1.0`, ID `00123`, and a two-line message without
losing their intended representation.

1. Put each value under its own key in `values.yml`.
2. Quote the version and ID; use a literal block for the message.
3. Lint the file and explain why plain numeric-looking values can be risky.

??? success "One solution"

    ```yaml
    version: '1.0'
    id: '00123'
    message: |
      First line
      Second line
    ```

    The quoted values are strings. The literal block retains the line break
    between lines and, by default, one final newline.

## Lab 3: run a GitHub workflow

**Goal:** Observe an Actions run without credentials or deployment.

1. In a repository you control, create `.github/workflows/hello.yaml` using
   the example in [GitHub Actions](github-actions.md).
2. Commit and push a branch. Open **Actions**, select **Hello**, and inspect
   the job log.
3. Open a pull request and inspect the associated check. Merge only if
   appropriate for your repository.
4. Once the workflow is on the default branch, run it manually using
   **Actions > Hello > Run workflow**.
5. To practice the other extension, rename the workflow to `hello.yml` in a
   subsequent commit; do not keep two identical active copies unless you want
   two runs for the same event.

**Expected:** Each triggered run prints `Hello from GitHub Actions`. If there
is no run, check Actions settings, event and branch filters, and whether the
file is in the correct directory. Manual dispatch requires the workflow on
the default branch. Delete the practice workflow when finished.

## Lab 4: test a Python project

**Goal:** Run a test suite locally and in GitHub Actions.

Follow the
[Python app instructions](https://github.com/Cloud2BR-MSFTLearningHub/YAML-For-Everyone/tree/main/examples/projects/python-app).
Run the app and tests, copy the example to a repository you control, and
intentionally break and repair a test on a branch.

**Expected:** The app prints `Topics: 2`, tests pass locally, a broken
expectation fails CI, and restoring it makes CI pass. The workflow path and
working directory must match your copied project.

## Challenge: distinguish parser and consumer

Take a valid YAML mapping such as `hello: world` and save it under
`.github/workflows/not-a-workflow.yml` in a private practice branch. It parses,
but GitHub cannot use it as an Actions workflow because it has no valid
trigger and jobs. Validate with actionlint locally before pushing, then remove
the intentionally invalid file. Do not add failing examples to a protected
production branch.
