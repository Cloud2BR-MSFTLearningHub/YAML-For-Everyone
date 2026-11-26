# Contributing

Thank you for helping people learn YAML. Open an issue to discuss substantial
changes, then submit a pull request with a focused description and validation
results. Be respectful and follow the [code of conduct](CODE_OF_CONDUCT.md).

## Local setup

1. Clone the repository and create a branch.
2. Install Python 3.11+ and run `python -m pip install -r requirements.txt`.
3. Edit the relevant lesson and, where useful, a runnable example or test.
4. From the repository root, run:

   ```shell
   python -m yamllint .
   python -m unittest discover -s tests -v
   python -m mkdocs build --strict
   ```

5. Check any changed workflows with [actionlint](https://github.com/rhysd/actionlint).
   CI checks both `.yaml` and `.yml` workflow examples.
6. Submit a pull request; do not commit generated `site/`, credentials, tokens,
   private keys, or sensitive customer data.

Use clear language, explain prerequisites and expected output, and link to
primary sources. New examples should be small, safe to copy, and tested.
Distinguish generic YAML validity from application-specific behavior; don't
claim that a linter proves runtime correctness. Keep the existing license and
avoid copying material for which you do not have redistribution rights.
