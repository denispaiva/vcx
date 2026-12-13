import importlib.util
import json
import time
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[3]
GENERATOR = ROOT / "docs/exports/build_tooling_matrix_view.py"
OUTPUT = ROOT / "docs/exports/tooling-matrix.html"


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

    def test_markdown_links_allow_only_https_and_repository_relative_targets(self):
        generator = load_generator()
        cases = [
            ("[informe](../reports/evidence.md)", "[informe](../reports/evidence.md)"),
            ("[fuente](https://example.com/source)", "[fuente](https://example.com/source)"),
            ("[atajo](#seccion)", "[atajo](#seccion)"),
            ("[ejecutar](javascript:alert)", "ejecutar"),
            ("[contenido](data:text/plain,secret)", "contenido"),
            ("[inseguro](http://example.com)", "inseguro"),
        ]

        for source, expected in cases:
            with self.subTest(source=source):
                self.assertEqual(expected, generator.sanitize_markdown_links(source))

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


if __name__ == "__main__":
    unittest.main()
