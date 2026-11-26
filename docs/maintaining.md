# Maintaining this hub

The website is built from `docs/` using MkDocs Material. The examples remain
in the repository so that readers can download or copy real files. When
changing an example, update its catalog entry, related instructions, and
tests as needed. Keep both `.yaml` and `.yml` coverage.

From the root:

```shell
python -m pip install -r requirements.txt
python -m yamllint .
python -m unittest discover -s tests -v
python -m mkdocs build --strict
```

GitHub Actions runs these checks and actionlint on the actual workflow and
the four workflow examples. Once validation succeeds, a push to `main` or
a manual run from `main` uploads and deploys the website with GitHub Pages.
Pull requests validate but do not deploy. The repository's Pages source must
be set to **GitHub Actions** and its `github-pages` environment must permit
the deployment. Deployments can also be restricted by organization policy.

Pin dependencies and review updates. For stronger action integrity, replace
version tags with reviewed full commit SHAs and maintain those pins. Site
builds, lint, and tests are useful checks, not guarantees that the examples
are correct in every target environment. Do not commit generated `site/` or
credentials.
