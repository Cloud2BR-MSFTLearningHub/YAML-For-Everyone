# Advanced YAML

## Anchors and aliases

An anchor names a node; an alias refers to that previously defined node:

```yaml
defaults: &defaults
  retries: 3
  timeout_seconds: 30
service_a: *defaults
service_b: *defaults
```

Aliases reuse data within a document; they are not environment variables,
file imports, or a mechanism to inject secrets. Anchor names must be defined
before the aliases that use them. Different consumers may impose restrictions
on aliases or expose shared objects differently.

The `<<` merge key is a common YAML 1.1 extension but is **not part of YAML
1.2's core specification**. Support and precedence differ by parser and
application. Do not assume it works in a GitHub Actions workflow; check the
specific consumer. Explicit values are often clearer.

## Multiple documents

`---` starts a document and `...` can mark an explicit end:

```yaml
---
name: first
...
---
name: second
```

This is a YAML stream containing two documents, not one mapping. Many
configuration consumers expect exactly one document and reject or ignore
the rest. A parser that reads only one document may report an error or process
only the first. Use a multi-document loader only when your application expects
a stream. The Kubernetes example in the catalog demonstrates this distinction.

## Tags, directives, and portability

Tags annotate types, for example `!!str 123`; applications are not required
to support arbitrary custom tags. `%YAML 1.2` declares a version, but it does
not force an application to implement that version. Avoid language-specific
object tags and unsafe loaders for untrusted input. Never assume a YAML tag
executes a command safely or that every parser supports the same schema.

## Reuse versus clarity

Anchors reduce repetition but can hide where a value originates. Prefer
simple explicit files when readers or a target tool cannot easily follow
aliases. For reusable GitHub automation, use documented reusable workflows
or composite actions rather than assuming generic YAML reuse is sufficient.
