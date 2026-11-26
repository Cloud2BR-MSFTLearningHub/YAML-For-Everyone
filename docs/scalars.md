# Values, quoting, and multiline strings

## Scalar values

A scalar is a single value such as a string, number, boolean, or null.

```yaml
name: sample
replicas: 2
ratio: 0.5
enabled: true
optional: null
version: "1.0"
account_id: "00123"
```

Quote values that must stay strings, such as versions, leading-zero identifiers,
and text that resembles a boolean, null, date, or number. YAML schemas and
versions differ: YAML 1.1 tools may interpret `on`, `off`, `yes`, and `no` as
booleans, while YAML 1.2's core schema treats those words as strings. Test with
the same parser and schema as your target application.

Plain scalars are convenient, but quote text containing ambiguous syntax such as
`: ` or ` #`, strings beginning with special characters, and values with
significant whitespace:

```yaml
message: "Status: ready"
literal_hash: 'value # not a comment'
single_quote: 'It''s YAML'
double_quote: "Line 1\\nLine 2"
```

Single quotes escape a literal quote by doubling it. Double quotes support
escape sequences; use `\\n` only when you want a backslash followed by `n`
and `\\` itself is escaped in the YAML. For an actual newline escape use
`"Line 1\nLine 2"`. Plain and single-quoted strings do not interpret `\n`
as a newline.

## Block scalars

```yaml
literal: |
  first line
  second line
folded: >
  first line
  second line
strip_final_newline: |-
  no final newline
keep_final_newlines: |+
  retain trailing line breaks
```

`|` preserves line breaks; `>` folds ordinary line breaks into spaces.
Blank lines and indentation affect folding. Without a suffix, the final
line break is normally kept once; `-` strips it and `+` keeps trailing line
breaks. These are string values; the consuming application decides whether
to display them, run them as shell commands, or do something else.

## Type safety in practice

Do not assume an application converts strings to numbers or vice versa.
For example, `"2"` and `2` are different values under typical schemas.
JSON-compatible data is often a useful portable subset. See
[validation](validation.md) and [troubleshooting](troubleshooting.md).
