# YAML and GitHub cheat sheet

| Need | Pattern |
| --- | --- |
| Mapping | `name: learner` |
| Nested mapping | `service:` then an indented `port: 8080` |
| Sequence | `topics:` then indented `- YAML` |
| String that looks like a number | `version: '1.0'` |
| Boolean / null | `enabled: true` / `optional: null` |
| Preserve line breaks | `message: \|` followed by indented lines |
| Fold ordinary line breaks | `message: >` followed by indented lines |
| Anchor / alias | `defaults: &defaults` then `copy: *defaults` |
| Start another document | `---` on its own line |
| Workflow location | `.github/workflows/name.yml` or `.yaml` |
| GitHub expression | `${{ github.event_name }}` in a supported field |
| Shell environment variable | `"$EVENT_NAME"` in a Linux shell step |

## Common traps

- Indent with spaces, not tabs; align siblings.
- Quote ambiguous scalar values, especially versions and identifiers.
- Treat duplicate mapping keys as errors.
- Don't confuse `on:` with a boolean when using YAML 1.1 tools.
- GitHub consumes specific schemas and locations, not arbitrary YAML files.
- A YAML linter is not an Actions schema validator or security review.
- An action's tag is mutable; use reviewed commit SHAs for stronger assurance.

See [syntax](syntax.md), [values](scalars.md), and
[troubleshooting](troubleshooting.md) for details.
