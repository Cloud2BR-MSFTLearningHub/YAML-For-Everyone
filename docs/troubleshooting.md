# Troubleshooting

| Symptom | Likely cause | What to check |
| --- | --- | --- |
| Parser says `mapping values are not allowed` | Indentation or an unquoted `: ` in a string | Check the line and preceding lines; quote ambiguous text |
| `did not find expected key` | A misplaced indent or unmatched quote | Align siblings, close quotes, replace indentation tabs with spaces |
| A key disappears or changes unexpectedly | Duplicate keys | Use yamllint; remove duplicates instead of relying on parser precedence |
| `on` becomes `true` | A YAML 1.1 parser treated `on` as a boolean | Use a compatible parser or quote `"on"`; validate against GitHub too |
| `00123` or `1.0` changes type | Implicit scalar typing | Quote the value if it must remain a string |
| A multiline value has unexpected spaces | `>` folded ordinary line breaks | Use `|` to preserve breaks; check chomping suffix and indentation |
| Only the first document is loaded | Consumer expects one document | Check consumer documentation; parse all documents only when supported |
| GitHub workflow does not appear | Wrong path, suffix, default branch, or disabled Actions | Use `.github/workflows/NAME.yml` or `.yaml`; check repository settings |
| Manual run button is missing | `workflow_dispatch` absent or file not on default branch | Add the trigger and merge the workflow to the default branch |
| Workflow does not run on a push or PR | Event, branch, or path filters do not match | Check which event each filter belongs to and the PR target branch |
| Workflow reports invalid syntax | Valid YAML but invalid Actions schema | Run actionlint and inspect the Actions error message |
| Step cannot find a file | Checkout omitted or wrong working directory | Add checkout and verify the runner's paths |
| Authentication or permission denied | Token scope, secret availability, or repository policy | Check job permissions and fork restrictions without printing secrets |
| A site page or link is missing | Build or navigation problem | Run `python -m mkdocs build --strict`; inspect its warnings |

See [validation](validation.md) and [GitHub Actions](github-actions.md) for
step-by-step checks. Do not post logs containing tokens, private data, or
credentials when asking for help.
