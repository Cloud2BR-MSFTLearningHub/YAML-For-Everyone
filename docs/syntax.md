# Syntax and structure

## Mappings and sequences

A mapping associates unique keys with values. A sequence is an ordered list:

```yaml
service:
  name: inventory
  port: 8080
  tags:
    - internal
    - learning
```

Here `service` contains a mapping; `tags` contains two strings. Indentation
controls nesting, not visual preference. Children must be indented further
than their parent; siblings must align. YAML does not mandate two spaces,
but this repository uses them. Tabs are not allowed for indentation.

Sequence items can themselves be mappings:

```yaml
environments:
  - name: development
    replicas: 1
  - name: staging
    replicas: 2
```

A colon is part of mapping syntax when followed by whitespace or the end of
the line. A comment starts with `#` in the appropriate context; a `#` inside a
quoted string is data.

```yaml
message: "Build #42"  # This is a comment.
url: https://example.com/path
```

Use unique mapping keys. Some parsers reject duplicates; others silently
retain only one value, often the last. Do not rely on that behavior.

## Flow style and empty collections

YAML also supports JSON-like flow collections:

```yaml
tags: [docs, examples]
labels: {team: platform, tier: internal}
empty_list: []
empty_mapping: {}
```

Flow style can be useful for short values; block style is often easier to
review in larger configurations. YAML is not simply JSON with optional
braces: schemas, tags, scalar interpretation, and application support vary.

## Reading a document

1. Find the root: it may be a mapping, sequence, or scalar.
2. Follow indentation and list markers to understand parent-child structure.
3. Identify the types of individual values, not just how they look.
4. Consult the consuming application's schema for allowed keys and meanings.

Try the [basic examples](examples.md) and [lab 1](labs.md). Continue to
[values and multiline strings](scalars.md).
