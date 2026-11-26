# Security and responsible automation

## Least privilege

Start with `permissions: {}` or grant only what a job needs. For a workflow
that checks out public or private repository code, `contents: read` is often
enough. GitHub Pages deployment requires additional `pages: write` and
`id-token: write` on its deploy job; do not grant those to every job.

Review the action's source and permissions. A full, reviewed commit SHA is
more resistant to a moved tag than a mutable version tag. Maintain pins and
verify that each SHA belongs to the intended action repository.

## Untrusted contributions

Pull request titles, branch names, issue bodies, and checked-out code can be
attacker-controlled. Avoid injecting expressions containing untrusted text
directly into `run:`. Pass the value as an environment variable, quote shell
expansions, and validate before using it as a filename, option, or command.

`pull_request_target` runs in a privileged context associated with the base
repository. Never combine it with checking out and executing untrusted pull
request code. Prefer `pull_request` for normal build and test jobs. Do not
expose secrets, write tokens, or deployment access to untrusted code.
Forks and organization settings affect token and secret availability.

## Secrets and dependencies

- Do not commit secrets, keys, `.env` files, real customer information, or
  sensitive logs. Rotate a secret if it is exposed; deleting a commit alone
  does not revoke it.
- Masking helps reduce accidental exposure but is not a security boundary.
  Avoid printing secrets or placing them in artifacts, caches, or command lines.
- Prefer short-lived credentials and OIDC with narrowly scoped trust policies
  for cloud deployments. Require environment approval where appropriate.
- Treat dependencies, actions, artifacts, and caches as supply-chain inputs.
  Review updates, provenance, and access controls.
- Use a safe YAML loader and restrict resources when parsing untrusted files;
  syntax validation is not a security audit.

See GitHub's [secure use reference](https://docs.github.com/en/actions/reference/security/secure-use)
and [script injection guidance](https://docs.github.com/en/actions/concepts/security/script-injections).
