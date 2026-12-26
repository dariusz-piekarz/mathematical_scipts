"""Prevent source-book preambles from drifting away from portable templates."""
from pathlib import Path
import json
import unittest
from backend.generator import MODULE_ID, PROJECT_TEMPLATE_KEYS
from backend.latex_parser import PREFIX_DOMAINS, module_id

ROOT = Path(__file__).resolve().parents[2]


class PortablePreambleSyncTests(unittest.TestCase):
    def test_every_catalog_chapter_has_a_supported_id_domain_and_export_template(self):
        catalog = json.loads((ROOT / "catalog/books.json").read_text(encoding="utf-8"))
        for book in catalog["books"]:
            for path in book["chapters"]:
                with self.subTest(path=path):
                    identifier = module_id(Path(path))
                    self.assertRegex(identifier, MODULE_ID)
                    prefix = identifier.split("-", 1)[0]
                    self.assertIn(prefix, PREFIX_DOMAINS)
                    self.assertIn(prefix, PROJECT_TEMPLATE_KEYS)
                    self.assertTrue((ROOT / "application/config/preambles" /
                                     (PROJECT_TEMPLATE_KEYS[prefix] + ".tex")).is_file())

    def test_selected_canonical_preambles_remain_in_sync(self):
        # Probability templates intentionally have project-specific xr imports.
        # These volumes are exact mirrors; all definitions, styles and packages
        # must follow the canonical book, not a stale hand-maintained subset.
        pairs = {
            "AM1": "mathematical_analysis_i",
            "AM2": "mathematical_analysis_ii",
            "AZ1": "complex_analysis_i",
            "RU": "fractional_calculus",
            "RRZ": "ordinary_differential_equations",
            "RTPC": "extended_differentiation_integration",
            "FSG": "function_space_geometry",
            "GT": "general_topology",
            "GW": "graph_and_knot_theory",
            "GRF": "graph_theory", "AGRF": "graph_algorithms",
            "TGRF": "topological_graph_theory", "DGR": "discrete_geometry", "TWZ": "knot_theory",
            "KAT": "category_theory",
            "LA": "linear_algebra",
            "LST": "logic_and_set_theory",
            "MOD": "model_theory",
            "GMT": "geometric_measure_theory",
            "ME": "measure_theory",
            "TG": "galois_theory", "DA": "differential_algebra",
            "LIE": "lie_algebras", "TR": "representation_theory", "TS": "control_theory",
            "OP": "operator_theory",
        }
        for key, book in pairs.items():
            with self.subTest(template=key):
                canonical = (ROOT / "books/pl" / f"{book}.tex").read_text(encoding="utf-8-sig")
                template = (ROOT / "application/config/preambles" / f"{key}.tex").read_text(encoding="utf-8-sig")
                self.assertIn(r"\begin{document}", canonical)
                self.assertEqual(template.strip(), canonical.split(r"\begin{document}", 1)[0].strip())


if __name__ == "__main__":
    unittest.main()
