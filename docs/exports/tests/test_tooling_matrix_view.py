import importlib.util
import json
import subprocess
import tempfile
import time
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[3]
GENERATOR = ROOT / "docs/exports/build_tooling_matrix_view.py"
OUTPUT = ROOT / "docs/exports/tooling-matrix.html"
TEMPLATE = ROOT / "docs/exports/tooling-matrix.template.html"


def load_generator():
    spec = importlib.util.spec_from_file_location("tooling_matrix_view", GENERATOR)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def generated_data():
    html = OUTPUT.read_text()
    encoded = html.split("const DATA = ", 1)[1].split(";\nconst STATES", 1)[0]
    return json.loads(encoded)


class GeneratorContractTest(unittest.TestCase):
    def test_import_does_not_regenerate_the_html_view(self):
        before = OUTPUT.stat().st_mtime_ns
        time.sleep(0.01)

        load_generator()

        self.assertEqual(before, OUTPUT.stat().st_mtime_ns)

    def test_attention_keeps_assignment_coverage_and_admission_separate(self):
        generator = load_generator()
        cases = [
            (
                {"kind": "Skill", "uses": [{"state": "Candidato"}], "eval": {"status": "approved"}},
                ["decision"],
            ),
            (
                {"kind": "Capacidad no registrada", "uses": [{"state": "Brecha"}]},
                ["coverage"],
            ),
            (
                {"kind": "Skill", "uses": [{"state": "Asignado"}], "eval": None},
                ["unevaluated"],
            ),
        ]

        for item, expected in cases:
            with self.subTest(expected=expected):
                self.assertEqual(expected, generator.derive_static_attention(item))

    def test_resolved_rejection_is_not_reported_as_missing_evaluation(self):
        generator = load_generator()
        item = {"kind": "Skill", "uses": [{"state": "Rechazado"}], "eval": None}

        self.assertEqual([], generator.derive_static_attention(item))

    def test_evidence_links_are_structured_and_cannot_escape_the_repository(self):
        generator = load_generator()
        source = (
            "[informe](../reports/evidence.md) "
            "[fuente](https://example.com/source) "
            "[ejecutar](javascript:location='https://example.com' ) "
            "[contenido](data:text/plain,secret) "
            "[escape](../../../outside.md)"
        )

        self.assertEqual(
            [
                {"label": "informe", "href": "../reports/evidence.md", "external": False},
                {"label": "fuente", "href": "https://example.com/source", "external": True},
            ],
            generator.extract_evidence_links(source, ROOT, ROOT / "docs/architecture", ROOT / "docs/exports"),
        )

    def test_dirty_view_inputs_cannot_claim_a_committed_revision(self):
        generator = load_generator()
        with tempfile.TemporaryDirectory() as directory:
            repo = Path(directory)
            view = repo / "view.py"
            template = repo / "view.html"
            view.write_text("print('clean')\n")
            template.write_text("clean\n")
            subprocess.run(["git", "init", "-q"], cwd=repo, check=True)
            subprocess.run(["git", "config", "user.email", "test@example.com"], cwd=repo, check=True)
            subprocess.run(["git", "config", "user.name", "Test"], cwd=repo, check=True)
            subprocess.run(["git", "add", "view.py", "view.html"], cwd=repo, check=True)
            subprocess.run(["git", "commit", "-qm", "fixture"], cwd=repo, check=True)
            template.write_text("dirty\n")

            with self.assertRaisesRegex(SystemExit, "constructor tiene cambios sin commit"):
                generator.require_clean_revision(repo, [view, template], "El constructor tiene cambios sin commit.")

    def test_image_intake_is_a_candidate_without_inferred_use_or_admission(self):
        item = next(item for item in generated_data()["items"] if item["id"] == "brix-image-intake")

        self.assertEqual({"Candidato"}, {use["state"] for use in item["uses"]})
        self.assertIsNone(item["eval"])
        self.assertIn("unevaluated", item["attention"])
        self.assertNotIn("Observado", {use["state"] for use in item["uses"]})

    def test_snapshot_identifies_source_evaluations_and_view_revisions(self):
        data = generated_data()

        self.assertRegex(data["rev"], r"^[0-9a-f]+ \d{4}-\d{2}-\d{2}$")
        self.assertRegex(data["vcxEvalsRev"], r"^[0-9a-f]+ \d{4}-\d{2}-\d{2}$")
        self.assertRegex(data["viewRev"], r"^[0-9a-f]+ \d{4}-\d{2}-\d{2}$")

    def test_rejected_evaluation_remains_visible_without_vigency(self):
        data = generated_data()
        rejected = next(item for item in data["items"] if item.get("eval") and item["eval"]["status"] == "rejected")
        template = TEMPLATE.read_text()

        self.assertIsNotNone(rejected["eval"])
        self.assertIn("function evaluationHtml(it)", template)
        self.assertIn("it.review ?", template)
        self.assertIn("evaluationHtml(it)", template.split("function open(it)", 1)[1])

    def test_missing_evaluation_is_explicit_in_detail_without_vigency(self):
        data = generated_data()
        unevaluated = next(item for item in data["items"] if item.get("eval") is None)
        template = TEMPLATE.read_text()

        self.assertIsNone(unevaluated["eval"])
        self.assertIn("Sin evaluación registrada", template)
        self.assertIn("function evaluationHtml(it)", template)
        self.assertIn("evaluationHtml(it)", template.split("function open(it)", 1)[1])


if __name__ == "__main__":
    unittest.main()
