"""Verify that the educational examples parse and illustrate their claims."""

from pathlib import Path
import re
import subprocess
import sys
import textwrap
import unittest

import yaml


ROOT = Path(__file__).resolve().parents[1]
EXAMPLES = ROOT / "examples"


def load_documents(path, loader=yaml.SafeLoader):
    with path.open(encoding="utf-8") as stream:
        return list(yaml.load_all(stream, Loader=loader))


class ExampleTests(unittest.TestCase):
    def test_documented_yaml_blocks_parse(self):
        pattern = re.compile(r"(?m)^([ ]*)```yaml[ \t]*\r?\n(.*?)^\1```[ \t]*$", re.DOTALL)
        checked = 0
        for path in sorted((ROOT / "docs").glob("*.md")):
            for match in pattern.finditer(path.read_text(encoding="utf-8")):
                with self.subTest(path=path.relative_to(ROOT), block=checked + 1):
                    list(yaml.load_all(textwrap.dedent(match.group(2)), Loader=yaml.BaseLoader))
                checked += 1
        self.assertGreater(checked, 0)

    def test_all_yaml_examples_parse_and_cover_both_extensions(self):
        paths = sorted(
            path
            for path in EXAMPLES.rglob("*")
            if path.suffix in {".yaml", ".yml"}
        )
        self.assertEqual({path.suffix for path in paths}, {".yaml", ".yml"})
        for path in paths:
            with self.subTest(path=path.relative_to(ROOT)):
                self.assertTrue(load_documents(path, yaml.BaseLoader))

    def test_basic_service_structure(self):
        service = load_documents(EXAMPLES / "basics" / "service.yaml")[0]["service"]
        self.assertTrue(service["enabled"])
        self.assertEqual(service["port"], 8080)
        self.assertEqual(service["tags"], ["internal", "learning"])
        self.assertEqual(service["metadata"]["version"], "1.0")

    def test_scalar_values_and_line_breaks(self):
        values = load_documents(EXAMPLES / "basics" / "scalars.yml")[0]
        self.assertEqual(values["quoted_version"], "1.0")
        self.assertEqual(values["quoted_identifier"], "00123")
        self.assertEqual(values["literal"], "first line\nsecond line\n")
        self.assertEqual(values["folded"], "first line second line\n")
        self.assertIsNone(values["optional"])

    def test_multi_document_stream(self):
        documents = load_documents(EXAMPLES / "basics" / "multi-document.yaml")
        self.assertEqual(len(documents), 2)
        self.assertEqual([document["kind"] for document in documents], ["ConfigMap", "ConfigMap"])
        self.assertNotEqual(documents[0]["metadata"]["name"], documents[1]["metadata"]["name"])

    def test_workflow_examples_have_events_and_jobs(self):
        paths = [
            EXAMPLES / "github" / "basic-ci.yaml",
            EXAMPLES / "github" / "python-ci.yml",
            EXAMPLES / "projects" / "python-app" / "ci.yml",
        ]
        for path in paths:
            with self.subTest(path=path.relative_to(ROOT)):
                workflow = load_documents(path, yaml.BaseLoader)[0]
                self.assertIn("on", workflow)
                self.assertIn("push", workflow["on"])
                self.assertIn("jobs", workflow)

    def test_manual_report_workflow_has_input_and_dependent_job(self):
        workflow = load_documents(EXAMPLES / "github" / "manual-report.yaml", yaml.BaseLoader)[0]
        self.assertIn("target", workflow["on"]["workflow_dispatch"]["inputs"])
        self.assertEqual(workflow["jobs"]["read"]["needs"], "create")
        self.assertIn("target", workflow["jobs"]["create"]["outputs"])

    def test_python_lab(self):
        project = EXAMPLES / "projects" / "python-app"
        app = subprocess.run(
            [sys.executable, "app.py"], cwd=project, check=True, capture_output=True, text=True
        )
        self.assertEqual(app.stdout.strip(), "Topics: 2")
        subprocess.run(
            [sys.executable, "-m", "unittest", "discover", "-p", "test_*.py", "-v"],
            cwd=project,
            check=True,
        )


if __name__ == "__main__":
    unittest.main()
