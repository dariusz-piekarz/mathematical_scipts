"""Static routing contract for scoped CI, not a GitHub Actions emulator."""
from pathlib import Path
import re
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
WORKFLOWS = ROOT / ".github/workflows"
ALG_NAMES = [
    f"algebraic-geometry-ch{i:02d}{'-draft' if 11 <= i <= 14 else ''}"
    for i in range(25)
] + ["algebraic-geometry-global-audit", "algebraic-geometry-final-acceptance"]
AT_NAMES = [
    f"algebraic-topology-audit-ch{i:02d}-{i+1:02d}"
    for i in range(1, 31, 2)
] + ["algebraic-topology-global-audit"]
DT_NAMES = [f"distribution-theory-ch{i:02d}-{'audit' if i <= 21 else 'draft'}" for i in range(1, 27)] + ["distribution-theory-book"]
FA_NAMES = [f"functional-analysis-ch{i:02d}" for i in list(range(1, 14)) + [26, 27, 28]] + ["functional-analysis-book"]
ME_NAMES = [f"measure-theory-ch{i:02d}" for i in range(1, 24)] + ["measure-theory-global"]
PDE_NAMES = [f"partial-differential-equations-ch{i:02d}" for i in range(1, 34)] + ["partial-differential-equations-global"]
GMT_NAMES = [f"measure-theory-ch{i:02d}" for i in range(24, 31)]
HA_NAMES = ["harmonic-analysis-book", "harmonic-analysis-ha07-ha08-draft"]
ALGEBRA_NAMES = ["abstract-algebra-chapter", "aa-tg-validation", "differential-algebra-validation"]
MAIN_NAMES = ["mathematical_analysis_i", "mathematical_analysis_ii", "linear-algebra-chapter",
              "general-topology-chapter", "logic-and-set-theory-chapter", "nonclassical-logic-book"]
ADDITIONAL_NAMES = ["rtpc-fsg-validation", "operator-theory-book", "category-theory-ch00",
                    "probability-xr-hyper", "graph-and-knot-algorithms", "graph-and-knot-global-audit"]
HISTORICAL_NAMES = ["paired-at-dg-cohomology-homology-audit","paired-at-dg-duality-characteristic-audit","paired-at-dg-euler-index-boundary-audit","paired-at-dg-higher-homotopy-hurewicz-audit","paired-at-dg-homotopy-homology-audit","paired-at-dg-morse-homology-audit","paired-at-dg-pontryagin-thom-cobordism-audit","functional-analysis-ch29","functional-analysis-ch30","functional-analysis-ch31","functional-analysis-ch32","functional-analysis-ch33","measure-theory-ch15-lii-gate","global-geometry-topology-audit"]
NAMES = ALG_NAMES + AT_NAMES + DT_NAMES + FA_NAMES + ME_NAMES + PDE_NAMES + GMT_NAMES + HA_NAMES + ALGEBRA_NAMES + MAIN_NAMES + ADDITIONAL_NAMES + HISTORICAL_NAMES


def paths_for(source, name=None):
    # Only the explicitly known AT staging ref is allowed in addition to ITER6.
    branches = "      - biblioteka-matematyczna-iteracja-6\n"
    if name == "algebraic-topology-global-audit":
        branches += "      - at-34-integration-staging\n"
    block = re.search(
        r"^  push:\n    branches:\n" + re.escape(branches)
        + r"    paths:\n((?:      - '[^'\n]+'\n)+)", source, re.M
    )
    if not block:
        raise ValueError(f"Unexpected trigger structure for {name}; review contract")
    return re.findall(r"^      - '([^']+)'$", block[1], re.M)


def matches(pattern, path):
    # The pilot uses literal paths, * and ** only; fail on unsupported syntax.
    if any(c in pattern for c in "!?[]+{}\\"):
        raise ValueError(f"Unsupported pattern: {pattern}")
    regex = "".join(".*" if p == "**" else "[^/]*" if p == "*" else re.escape(p)
                    for p in re.split(r"(\*\*|\*)", pattern))
    return re.fullmatch(regex, path) is not None


class RoutingTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.sources = {name: (WORKFLOWS / f"{name}.yml").read_text(encoding="utf-8") for name in NAMES}
        cls.paths = {name: paths_for(source, name) for name, source in cls.sources.items()}

    def routes(self, path):
        return {name for name, patterns in self.paths.items() if any(matches(p, path) for p in patterns)}

    def test_analysis_long_lived_draft_skips_scope_and_validation_together(self):
        shared = (WORKFLOWS / "ci-pdf-scope.yml").read_text(encoding="utf-8")
        scope = shared.split("  scope:\n", 1)[1]
        scope_guard = re.search(r"^    if: (.+)$", scope, re.M).group(1)
        prefix = "(inputs.workflow == 'mathematical_analysis_i' || inputs.workflow == 'mathematical_analysis_ii') && "
        self.assertIn(prefix, scope_guard)
        for name in ("mathematical_analysis_i", "mathematical_analysis_ii"):
            with self.subTest(workflow=name):
                source = self.sources[name]
                validate = source.split("  validate:\n", 1)[1]
                validate_guard = re.search(r"^    if: (.+)$", validate, re.M).group(1)
                self.assertEqual(scope_guard.replace(prefix, "", 1), validate_guard)
                self.assertIn("ready_for_review", source)

    def test_explicit_at_staging_ref_contract(self):
        name = "algebraic-topology-global-audit"
        source = self.sources[name]
        self.assertIn(".github/ci-requests/algebraic-topology-global-audit.json", paths_for(source, name))
        with self.assertRaises(ValueError):
            paths_for(source, "aa-tg-validation")
        with self.assertRaises(ValueError):
            paths_for(source.replace("at-34-integration-staging", "unexpected-ref"), name)

    def test_full_dt_workflow_has_narrow_owner(self):
        from ci_scope_router import catalog, route
        current = catalog(ROOT)
        result = route(current, current, {".github/workflows/distribution-theory-book.yml"})
        self.assertTrue(result["scope_resolved"])
        self.assertEqual(result["books"], ["distribution_theory"])
        self.assertEqual(result["compile_books"], ["distribution_theory"])
        self.assertFalse(result["full"])

    def test_unique_marker(self):
        for name in NAMES:
            with self.subTest(name=name):
                self.assertEqual(self.routes(f".github/ci-requests/{name}.json"), {name})

    def test_no_routine_source_or_report_trigger(self):
        for path in ["chapters/pl/algebraic_geometry/24-example.tex",
                     "books/pl/algebraic_geometry_volume_iii.tex",
                     "chapters/pl/algebraic_topology/30-example.tex",
                     "books/pl/algebraic_topology.tex",
                     "chapters/pl/distribution_theory/26-example.tex",
                     "books/pl/distribution_theory.tex",
                     "catalog/global_detail_audit.json",
                     "audits/global/example.md"]:
            with self.subTest(path=path):
                self.assertEqual(self.routes(path), set())

    def test_shared_changes_still_trigger_global(self):
        final = "algebraic-geometry-final-acceptance"
        for path in ["latex/pl/example.tex", "shared/pl/example.tex",
                     "application/config/ALIASY_PO_SCALENIACH.json",
                     "application/backend/latex_parser.py",
                     "catalog/iteration_6_chapter_renames.json"]:
            with self.subTest(path=path):
                self.assertIn(final, self.routes(path))
                self.assertIn("algebraic-topology-global-audit", self.routes(path))

    def test_at_cross_book_dependencies(self):
        for path in ["chapters/pl/differential_geometry_and_topology/01-example.tex",
                     "chapters/pl/differential_geometry_and_topology/03-example.tex",
                     "chapters/pl/differential_geometry_and_topology/15-example.tex",
                     "chapters/pl/differential_geometry_and_topology/16-example.tex"]:
            with self.subTest(path=path):
                self.assertIn("algebraic-topology-audit-ch29-30", self.routes(path))
        self.assertIn("algebraic-topology-audit-ch19-20", self.routes("tools/check_at20_morse_listing.py"))
        self.assertIn("algebraic-topology-global-audit", self.routes("catalog/algebraic_topology_renumbering_preflight.json"))
        for i in range(3, 31, 2):
            with self.subTest(chapter=i):
                self.assertIn(f"algebraic-topology-audit-ch{i:02d}-{i+1:02d}",
                              self.routes(f"application/tests/test_topology_chapters_{i:02d}_{i+1:02d}.py"))

    def test_fa_scope_and_preserved_cross_book_dependencies(self):
        for path in ["chapters/pl/functional_analysis/01-example.tex", "books/pl/functional_analysis.tex"]:
            with self.subTest(path=path):
                self.assertEqual(self.routes(path).intersection(FA_NAMES), {"functional-analysis-book"})
                self.assertIn("distribution-theory-ch21-audit", self.routes(path))
        self.assertIn("distribution-theory-ch22-draft",
                      self.routes("chapters/pl/differential_geometry_and_topology/01-example.tex"))
        self.assertIn("functional-analysis-book", self.routes("catalog/operator_theory_migration.json"))
        for i in list(range(1, 14)) + [26, 27, 28]:
            self.assertIn(f"functional-analysis-ch{i:02d}",
                          self.routes(f"tools/tests/test_functional_analysis_ch{i:02d}.py"))

        for i in range(14,23):
            self.assertIn("functional-analysis-book", self.routes(f"tools/tests/test_af_current_ch{i:02d}.py"))

    def test_me_pde_scope_and_preserved_dependencies(self):
        for names, paths in [
            (ME_NAMES, ["chapters/pl/measure_theory/16-example.tex", "books/pl/measure_theory.tex"]),
            (PDE_NAMES, ["chapters/pl/partial_differential_equations/03-example.tex",
                         "books/pl/partial_differential_equations.tex",
                         "catalog/partial_differential_equations_manifest.json"]),
        ]:
            for path in paths:
                with self.subTest(path=path):
                    self.assertFalse(self.routes(path).intersection(names))
        self.assertIn("measure-theory-ch15", self.routes("tools/test_measure_theory_ch15.py"))
        self.assertIn("measure-theory-global", self.routes("tools/measure_theory_pdf_preflight.py"))
        self.assertIn("distribution-theory-ch21-audit", self.routes("chapters/pl/measure_theory/16-example.tex"))
        self.assertIn("distribution-theory-ch21-audit", self.routes("chapters/pl/partial_differential_equations/03-example.tex"))
        self.assertIn("partial-differential-equations-ch12", self.routes("chapters/pl/functional_analysis/13-example.tex"))
        self.assertIn("partial-differential-equations-ch13", self.routes("application/backend/figure_preview.py"))
        self.assertIn("partial-differential-equations-ch01", self.routes("tests/mathematical/partial_differential_equations/chapter-01/test_example.py"))
        for path in ["latex/pl/example.tex", "shared/pl/example.tex",
                     "application/config/ALIASY_PO_SCALENIACH.json", "catalog/iteration_6_chapter_renames.json"]:
            self.assertTrue({"measure-theory-global", "partial-differential-equations-global"}.issubset(self.routes(path)))

    def test_at_renumbering_scope(self):
        for first in range(17, 30, 2):
            name = f"algebraic-topology-audit-ch{first:02d}-{first+1:02d}"
            self.assertIn(f"name: Algebraic topology chapters {first+1}-{first+2} TeX audit",
                          self.sources[name])
        self.assertIn("TOP-00..TOP-31", self.sources["algebraic-topology-global-audit"])
        staging = (WORKFLOWS / "algebraic-topology-global-staging.yml").read_text(encoding="utf-8")
        self.assertIn("      - at-17-renumbering-staging", staging)
        self.assertNotIn("      - biblioteka-matematyczna-iteracja-6", staging)
        self.assertIn("uses: ./.github/workflows/algebraic-topology-global-audit.yml", staging)
        for name in ("algebraic-topology-staging-check", "algebraic-topology-resolver", "at-integrated-final-gates"):
            self.assertTrue((WORKFLOWS / f"{name}.yml").is_file())

    def test_gmt_ha_scope_and_preserved_dependencies(self):
        for path in ["chapters/pl/geometric_measure_theory/03-example.tex",
                     "books/pl/geometric_measure_theory.tex"]:
            self.assertFalse(self.routes(path).intersection(GMT_NAMES))
        for path in ["chapters/pl/harmonic_analysis/08-example.tex",
                     "books/pl/harmonic_analysis.tex",
                     "audits/harmonic_analysis/candidates/ha07-discrete-fourier.tex"]:
            self.assertFalse(self.routes(path).intersection(HA_NAMES + ["functional-analysis-book"]))
        for i in range(24, 31):
            self.assertIn(f"measure-theory-ch{i:02d}", self.routes(f"tools/tests/test_measure_theory_ch{i:02d}.py"))
        self.assertTrue(set(GMT_NAMES).issubset(self.routes("chapters/pl/measure_theory/16-example.tex")))
        self.assertIn("harmonic-analysis-ha07-ha08-draft", self.routes("tools/stage_ha07_ha08_candidates.py"))
        self.assertIn("harmonic-analysis-book", self.routes("tools/audit_distribution_harmonic_split.py"))
        self.assertIn("distribution-theory-ch21-audit", self.routes("chapters/pl/geometric_measure_theory/03-example.tex"))

    def test_algebra_scope_and_preserved_dependencies(self):
        for book in ("abstract_algebra", "commutative_algebra", "galois_theory", "representation_theory",
                     "lie_algebras", "differential_algebra"):
            for path in (f"chapters/pl/{book}/01-example.tex", f"books/pl/{book}.tex",
                         f"catalog/{book}_manifest.json"):
                with self.subTest(path=path):
                    self.assertFalse(self.routes(path).intersection(ALGEBRA_NAMES))
        for path in ("catalog/global_detail_audit.json",
                     "audits/abstract_algebra/ch61_iteration_01.md"):
            self.assertFalse(self.routes(path).intersection(ALGEBRA_NAMES))
        self.assertTrue(set(ALGEBRA_NAMES).issubset(self.routes("application/config/ALIASY_PO_SCALENIACH.json")))
        self.assertTrue({"aa-tg-validation", "abstract-algebra-chapter"}.issubset(
            self.routes("tools/tests/test_abstract_algebra_ch01.py")))
        manifests = (WORKFLOWS / "algebra-books-manifests.yml").read_text(encoding="utf-8")
        for book in ("abstract_algebra", "commutative_algebra", "galois_theory", "representation_theory",
                     "lie_algebras", "differential_algebra"):
            self.assertIn(f"'chapters/pl/{book}/**'", manifests)
            self.assertIn(f"'catalog/{book}_manifest.json'", manifests)
        self.assertIn("for book in AA AP TG TR LIE DA", manifests)
        algebra_validation = (WORKFLOWS / "aa-tg-validation.yml").read_text(encoding="utf-8")
        self.assertIn("for book in AA AP TG TR LIE DA AL", algebra_validation)
        from ci_pdf_scope import execution_body, AUX_EXECUTION_BOOKS
        self.assertEqual(algebra_validation.count("for book in $SCOPE_BOOKS; do"),3)
        normalized=execution_body(algebra_validation,"aa-tg-validation")
        self.assertIsNotNone(normalized)
        self.assertEqual(normalized.count("for book in category_theory linear_algebra abstract_algebra"),3)
        self.assertIn("books/pl/category_theory.pdf", algebra_validation)
        self.assertIn("books/pl/category_theory.log", algebra_validation)
        self.assertIn("kpsewhich stmaryrd.sty", algebra_validation)
        self.assertIn("kpsewhich mathrsfs.sty", algebra_validation)
        self.assertIn("books/pl/linear_algebra.pdf", algebra_validation)
        self.assertIn("books/pl/linear_algebra.log", algebra_validation)

        for name in ("aa-tg-validation", "differential-algebra-validation"):
            source = self.sources[name]
            self.assertIn("commutative_algebra", source)
            self.assertIn("books/pl/commutative_algebra.pdf", source)
            self.assertIn("books/pl/commutative_algebra.aux", source)
            self.assertIn("books/pl/commutative_algebra.toc", source)
            self.assertIn("commutative_algebra",AUX_EXECUTION_BOOKS[name])
            normalized=execution_body(source,name)
            self.assertIsNotNone(normalized)
            loops = re.findall(r"for book in ([^;\n]+); do", normalized)
            self.assertGreaterEqual(sum("commutative_algebra" in loop.split() for loop in loops), 2)
            self.assertEqual(source.count("for book in $SCOPE_BOOKS; do"),3 if name=="aa-tg-validation" else 2)
        router = (WORKFLOWS / "ci-structure-router-books.yml").read_text(encoding="utf-8")
        for job in ("algebra-regressions", "algebra-books", "differential-algebra"):
            block = re.search(r"^  " + job + r":\n((?:    [^\n]*\n)+)", router, re.M)[1]
            self.assertIn("needs.classify.outputs.ap == 'true'", block)

    def test_main_books_scope_and_dependencies(self):
        owners = {
            "mathematical_analysis_i": ["mathematical_analysis_i"],
            "mathematical_analysis_ii": ["mathematical_analysis_ii"],
            "linear-algebra-chapter": ["linear_algebra", "control_theory"],
            "general-topology-chapter": ["general_topology"],
            "logic-and-set-theory-chapter": ["logic_and_set_theory", "model_theory", "metamathematics", "nonclassical_logic"],
            "nonclassical-logic-book": ["nonclassical_logic"],
        }
        for workflow, books in owners.items():
            for book in books:
                for path in (f"chapters/pl/{book}/01-example.tex", f"books/pl/{book}.tex"):
                    with self.subTest(workflow=workflow, path=path):
                        self.assertNotIn(workflow, self.routes(path))
        self.assertTrue({"mathematical_analysis_i", "mathematical_analysis_ii"}.issubset(
            self.routes("chapters/pl/extended_differentiation_integration/01-example.tex")))
        self.assertIn("mathematical_analysis_ii", self.routes("application/backend/figure_preview.py"))
        self.assertIn("general-topology-chapter", self.routes("books/pl/general_topology_ch01.tex"))
        self.assertIn("linear-algebra-chapter", self.routes("tools/test_linear_algebra_ch05.py"))
        self.assertIn("logic-and-set-theory-chapter", self.routes("catalog/logic_model_migration.json"))
        for name in ("mathematical_analysis_i", "mathematical_analysis_ii"):
            self.assertIn("  pull_request:", self.sources[name])
            wrapper = (WORKFLOWS / f"{name}-other-refs.yml").read_text(encoding="utf-8")
            self.assertIn("    branches-ignore:\n      - biblioteka-matematyczna-iteracja-6", wrapper)
            self.assertIn(f"uses: ./.github/workflows/{name}.yml", wrapper)
        for path in ("audits/general_topology/example.md", "audits/linear_algebra/example.md",
                     "audits/logic_and_set_theory_ch07_audit_01.md"):
            self.assertFalse(self.routes(path).intersection(MAIN_NAMES))
        manifests = (WORKFLOWS / "linear-control-manifests.yml").read_text(encoding="utf-8")
        self.assertIn("--book AL --check", manifests)
        self.assertIn("--book TS --check", manifests)

    def test_additional_books_scope_and_dependencies(self):
        owners = {
            "rtpc-fsg-validation": ["extended_differentiation_integration", "fractional_calculus", "function_space_geometry"],
            "operator-theory-book": ["operator_theory"],
            "category-theory-ch00": ["category_theory"],
            "probability-xr-hyper": ["probability_volume_i", "probability_volume_ii", "probability_volume_iii", "probability_volume_iv"],
            "graph-and-knot-algorithms": ["graph_and_knot_theory"],
            "graph-and-knot-global-audit": ["graph_and_knot_theory"],
        }
        for workflow, books in owners.items():
            for book in books:
                for path in (f"chapters/pl/{book}/01-example.tex", f"books/pl/{book}.tex"):
                    with self.subTest(workflow=workflow, path=path):
                        self.assertNotIn(workflow, self.routes(path))
        self.assertIn("rtpc-fsg-validation", self.routes("chapters/pl/mathematical_analysis_i/01-example.tex"))
        self.assertIn("rtpc-fsg-validation", self.routes("chapters/pl/functional_analysis/01-example.tex"))
        self.assertIn("operator-theory-book", self.routes("tools/tests/test_operator_theory_ch28.py"))
        self.assertIn("category-theory-ch00", self.routes("tools/tests/test_category_theory_ch01.py"))
        self.assertIn("probability-xr-hyper", self.routes("application/scripts/verify_probability_aux.py"))
        self.assertIn("graph-and-knot-algorithms", self.routes("audits/graph_and_knot_theory/test_gkt_cut_bfs_control.js"))
        self.assertNotIn("graph-and-knot-algorithms", self.routes("audits/graph_and_knot_theory/example.md"))
        self.assertIn("graph-and-knot-global-audit", self.routes("application/backend/figure_preview.py"))
        self.assertIn("  pull_request:", self.sources["rtpc-fsg-validation"])

    def test_application_content_split(self):
        full = (WORKFLOWS / "mathematical-library-app.yml").read_text(encoding="utf-8")
        content = (WORKFLOWS / "atlas-content-validation.yml").read_text(encoding="utf-8")
        full_push = full.split("  workflow_dispatch:", 1)[0]
        self.assertNotIn('"chapters/pl/**"', full_push)
        self.assertIn('".github/ci-requests/mathematical-library-app.json"', full_push)
        for path in ('"application/**"', '"catalog/books.json"', '"books/pl/mathematical_analysis_ii.tex"',
                     '"!application/docs/ATLAS_DEVELOPMENT_PROGRESS.md"'):
            self.assertIn(path, full_push)
        self.assertIn("'chapters/pl/**'", content)
        self.assertIn("Content-only audit (not full application acceptance)", content)
        self.assertIn("reference-provenance-audit-content-only", content)
        self.assertIn("library-index-report-content-only", content)
        self.assertIn("candidate_sha:", full)
        self.assertIn("validation_pass:", full)
        self.assertIn("if: github.event_name == 'push' && !inputs.candidate_sha", full)
        consumers = re.findall(r"^  ([a-z-]+):\n    needs: request-identity\n    if: needs\.request-identity\.outputs\.mode == '([a-z]+)'$", full, re.M)
        self.assertCountEqual(consumers, [
            ("windows-tests", "full"), ("reader-ui", "full"),
            ("index-and-test", "full"), ("scoped-source-regressions", "scoped"),
        ])
        self.assertEqual(full.count("    needs: request-identity"), 4)
        self.assertIn("--workflow mathematical-library-app", full)
        retained_steps = [
            "Require exact pinned checkout identity", "Install dependencies",
            "Audit reader macro coverage across canonical chapters",
            "Build SQLite index from canonical chapters",
            "Audit all unresolved references and label provenance",
            "List unresolved references for mathematical review",
            "Track complete 36-chapter geometry import coverage",
            "Audit repository-wide chapter and graph coverage",
            "Report coordinate chart terminology in all TeX sources",
            "Reject newly broken references outside the reviewed pending baseline",
            "Require successful chapter and graph coverage",
        ]
        def step(source, name):
            return source.split("      - name: " + name + "\n", 1)[1].split("\n      - ", 1)[0]
        for name in retained_steps:
            self.assertIn("      - name: " + name + "\n", content)
            expected = step(full, name).replace("inputs.candidate_sha || github.sha", "github.sha").replace(
                "application and browser results when manuscript links are broken.",
                "remaining content diagnostics when manuscript links are broken.").replace(
                "application test results are reported separately.",
                "This run does not certify full application tests.")
            actual = step(content, name)
            if name == "Report coordinate chart terminology in all TeX sources":
                actual = actual.replace("        id: chart-terminology\n        continue-on-error: true\n", "")
            self.assertEqual(expected.strip(), actual.strip(), name)
        self.assertIn("steps.chart-terminology.outcome == 'failure'", content)
        self.assertIn("Require successful chart terminology", content)
        for name in ("Run full native Windows suite and classify every skip",
                     "Run application regression tests and classify every skip",
                     "Verify real reading controls, fullscreen, references and TikZ images",
                     "Test real browser Explorer, reader and graph"):
            self.assertIn(name, full)
            self.assertNotIn(name, content)

    def test_historical_gates(self):
        pairs = [name for name in HISTORICAL_NAMES if name.startswith("paired-at-dg-")]
        for name in pairs:
            self.assertIn("run: cp algebraic_topology.tex ", self.sources[name])
            self.assertNotIn("Assemble thirty-chapter", self.sources[name])
            self.assertFalse(any(path.startswith("chapters/pl/algebraic_topology/") for path in self.paths[name]))
            self.assertTrue(any(path.startswith("chapters/pl/differential_geometry_and_topology/") for path in self.paths[name]))
        for old, current, suffix in [(17,18,"17_19"), (18,19,"18_18"), (21,22,"21_17")]:
            p = ROOT / f"application/tests/test_at_dg_pairwise_{suffix}.py"
            source = p.read_text(encoding="utf-8")
            self.assertNotIn(f"chapters/pl/algebraic_topology/{old}-", source)
            match = re.search(r'"(chapters/pl/algebraic_topology/[^"]+\.tex)"', source)
            self.assertIsNotNone(match)
            self.assertTrue(match[1].startswith(f"chapters/pl/algebraic_topology/{current}-"))
            self.assertTrue((ROOT / match[1]).is_file())
        for i in range(29,34):
            name = f"functional-analysis-ch{i}"
            self.assertNotIn(name, self.routes("chapters/pl/operator_theory/04-example.tex"))
            self.assertIn(name, self.routes(f"tools/tests/test_functional_analysis_ch{i}.py"))
        self.assertNotIn("measure-theory-ch15-lii-gate", self.routes(
            "chapters/pl/measure_theory/15-dualnosc-wypuklosc-i-slaba-zbieznosc-w-przestrzeniach-lp.tex"))
        self.assertIn("measure-theory-ch15-lii-gate", self.routes("tools/tests/test_measure_theory_ch15_li_gate.py"))
        self.assertIn("statuses: write", self.sources["measure-theory-ch15-lii-gate"])
        light = (WORKFLOWS / "global-geometry-topology-structure.yml").read_text(encoding="utf-8")
        self.assertIn("Compute deterministic three-book dependency and collision manifest", light)
        self.assertNotIn("pdflatex", light)
        self.assertIn("Compile AG-00–10", self.sources["global-geometry-topology-audit"])

    def test_structural_router_targets_and_catalog_coverage(self):
        from classify_ci_structure import GROUPS
        routers = [(WORKFLOWS / name).read_text(encoding="utf-8") for name in ["ci-structure-router.yml","ci-structure-router-books.yml","ci-structure-router-historical.yml"]]
        router = "\n".join(routers)
        for shard in routers:
            self.assertLessEqual(len(re.findall(r"^    uses: ", shard, re.M)), 14)
        targets = re.findall(r"^    uses: \./\.github/workflows/([^\n]+\.yml)$", router, re.M)
        self.assertEqual(len(targets), len(set(targets)))
        self.assertTrue(targets)
        for target in targets:
            source = (WORKFLOWS / target).read_text(encoding="utf-8")
            self.assertIn("  workflow_call:", source, target)
            if "statuses: write" in source:
                callers = [job for shard in routers for job in re.split(r"(?=^  [a-z][a-z0-9-]*:\\n)", shard, flags=re.M)
                           if f"    uses: ./.github/workflows/{target}" in job]
                self.assertEqual(len(callers), 1)
                self.assertIn("      statuses: write", callers[0], target)
        for group, ids in GROUPS.items():
            if group in {"glr", "grtop", "gmk"}:
                book, workflow = {
                    "glr": ("lie_groups", "lie-groups-validation.yml"),
                    "grtop": ("topological_groups", "measure-theory-ch23.yml"),
                    "gmk": ("model_geometries", "model-geometries-validation.yml"),
                }[group]
                self.assertEqual(ids, (book,))
                source = (WORKFLOWS / workflow).read_text(encoding="utf-8")
                block = re.search(r"^  pull_request:\n((?:    [^\n]*\n)+)", source, re.M)
                self.assertIsNotNone(block, workflow)
                for path in (f"'chapters/pl/{book}/**'", f"'catalog/{book}_manifest.json'"):
                    self.assertIn(path, block[1], workflow)
                self.assertIn("biblioteka-matematyczna-iteracja-6", block[1])
                self.assertIn("latexmk -pdf", source)
                self.assertIn(f"{book}.tex", source)
                self.assertNotIn(f"./.github/workflows/{workflow}", router)
                continue
            if group == "rrz":
                # RRZ has its own full push/PR validation, including a real
                # browser suite. Routing it a second time would duplicate PDF CI.
                self.assertEqual(ids, ("ordinary_differential_equations",))
                workflow = "ordinary-differential-equations-validation.yml"
                source = (WORKFLOWS / workflow).read_text(encoding="utf-8")
                for event in ("push", "pull_request"):
                    block = re.search(r"^  " + event + r":\n((?:    [^\n]*\n)+)", source, re.M)
                    self.assertIsNotNone(block, event)
                    self.assertIn("biblioteka-matematyczna-iteracja-6", block[1])
                    for path in ("books/pl/ordinary_differential_equations.tex",
                                 "chapters/pl/ordinary_differential_equations/**",
                                 "catalog/ordinary_differential_equations_manifest.json",
                                 "application/frontend/plots/rrz_*.html",
                                 "application/tests/test_rrz_interactive_figures_browser.py"):
                        self.assertIn(f"      - '{path}'", block[1], (event, path))
                self.assertIn("latexmk -pdf", source)
                self.assertIn("ordinary_differential_equations.tex", source)
                self.assertIn("test_rrz_interactive_figures_browser.py", source)
                self.assertNotIn(f"./.github/workflows/{workflow}", router)
                continue
            if group in {"grf", "agrf", "tgrf", "dgr", "twz"}:
                # The five canonical graph/knot books share one dedicated
                # source/manifest, model, PDF and Reader workflow. Do not
                # duplicate that validation via the historical routers.
                book = {"grf": "graph_theory", "agrf": "graph_algorithms",
                        "tgrf": "topological_graph_theory", "dgr": "discrete_geometry",
                        "twz": "knot_theory"}[group]
                self.assertEqual(ids, (book,))
                workflow = "graph-knot-split-validation.yml"
                source = (WORKFLOWS / workflow).read_text(encoding="utf-8")
                for event in ("push", "pull_request"):
                    block = re.search(r"^  " + event + r":\n((?:    [^\n]*\n)+)", source, re.M)
                    self.assertIsNotNone(block, event)
                    self.assertIn("biblioteka-matematyczna-iteracja-6", block[1])
                    for path in (f"books/pl/{book}.tex", f"chapters/pl/{book}/**",
                                 f"catalog/{book}_manifest.json",
                                 f"application/config/preambles/{group.upper()}.tex",
                                 "sources/pl/gw_split_2026_12_25/**"):
                        self.assertIn(f"      - '{path}'", block[1], (event, path))
                self.assertRegex(source, rf"family: \[.*\b{group}\b.*\]")
                self.assertRegex(source, rf"book: \[.*\b{book}\b.*\]")
                self.assertIn("latexmk -pdf", source)
                self.assertIn('generate_measure_manifests.py --book "$prefix" --check', source)
                self.assertIn("browser_graph_knot_split.py", source)
                self.assertIn('git","diff","--name-only",base,"HEAD"', source)
                self.assertNotIn(f"./.github/workflows/{workflow}", router)
                continue
            if group in {"gwy", "awy", "prmo", "gmet", "rga", "gom", "tl", "tcn", "ani1", "ani2", "ani3", "ani4", "asy", "ta", "rc", "amm"}:
                # The three books have dedicated source/manifest workflows.
                book = {"gwy": "convex_geometry", "awy": "convex_analysis", "prmo": "mathematical_programming", "gmet": "metric_geometry", "rga": "real_analytic_geometry", "gom": "o_minimal_geometry", "tl": "elementary_number_theory", "tcn": "nonarchimedean_fields", "ani1": "nonarchimedean_analysis_i", "ani2": "nonarchimedean_analysis_ii", "ani3": "nonarchimedean_analysis_iii", "ani4": "nonarchimedean_analysis_iv", "asy": "asymptotic_analysis", "ta": "approximation_theory", "rc": "integral_equations", "amm": "metric_measure_analysis"}[group]
                workflow = book.replace("_", "-") + "-validation.yml"
                code = group.upper()
                self.assertEqual(ids, (book,))
                source = (WORKFLOWS / workflow).read_text(encoding="utf-8")
                for event in ("push", "pull_request"):
                    block = re.search(r"^  " + event + r":\n((?:    [^\n]*\n)+)", source, re.M)
                    self.assertIsNotNone(block, event)
                    self.assertIn("biblioteka-matematyczna-iteracja-6", block[1])
                    for path in (f"books/pl/{book}.tex", f"chapters/pl/{book}/**",
                                 f"catalog/{book}_manifest.json", f"application/config/preambles/{code}.tex",
                                 f"tools/tests/test_{book}_ch*.py"):
                        self.assertIn(f"      - '{path}'", block[1], (event, path))
                self.assertIn("latexmk -pdf", source)
                self.assertIn(f"generate_measure_manifests.py --book {code} --check", source)
                self.assertNotIn(f"./.github/workflows/{workflow}", router)
                continue
            if group == "az1":
                # AZ I retains its dedicated full validation on ordinary and
                # structural changes; a reusable router call would duplicate it.
                self.assertEqual(ids, ("complex_analysis_i",))
                source = (WORKFLOWS / "complex-analysis-i-ch01.yml").read_text(encoding="utf-8")
                for event in ("push", "pull_request"):
                    block = re.search(r"^  " + event + r":\n((?:    [^\n]*\n)+)", source, re.M)
                    self.assertIsNotNone(block, event)
                    self.assertIn("biblioteka-matematyczna-iteracja-6", block[1])
                    for path in ("books/pl/complex_analysis_i.tex", "chapters/pl/complex_analysis_i/**",
                                 "catalog/books.json", "application/config/preambles/AZ1.tex"):
                        self.assertIn(f"      - '{path}'", block[1], (event, path))
                self.assertIn("pdflatex -halt-on-error", source)
                self.assertIn("complex_analysis_i.tex", source)
                self.assertNotIn("./.github/workflows/complex-analysis-i-ch01.yml", router)
                continue
            self.assertIn(f"{group}: "+ "${{ steps.structure.outputs." + group + " }}", router)
            self.assertIn(f"needs.classify.outputs.{group} == 'true'", router)
            self.assertIn(f"'chapters/pl/{ids[0]}/**'", router)
            for book in ids:
                self.assertTrue(f"'books/pl/{book}.tex'" in router or
                                (book.startswith("algebraic_geometry") and
                                 "'books/pl/algebraic_geometry*.tex'" in router), book)

    def test_gate_in_every_checkout(self):
        for name, source in self.sources.items():
            with self.subTest(name=name):
                self.assertIn("  workflow_dispatch:", source)
                if name == "rtpc-fsg-validation":
                    # The scope job is a read-only PR/push classifier, not a
                    # compilation job. Only explicit dispatch/marker bypasses scope.
                    scope, sep, validation = source.partition("\n  validation:\n")
                    self.assertTrue(sep)
                    self.assertEqual(scope.count("      - uses: actions/checkout@v4\n"), 1)
                    self.assertIn("fetch-depth: 0", scope)
                    self.assertIn('if [ "$GITHUB_EVENT_NAME" = workflow_dispatch ]; then', scope)
                    self.assertIn('elif [ "$GITHUB_EVENT_NAME" = pull_request ]; then', scope)
                    self.assertIn('elif [ "$GITHUB_EVENT_NAME" = push ]; then', scope)
                    self.assertIn('BASE="$CI_BEFORE"', scope)
                    self.assertIn('git merge-base --is-ancestor "$BASE" "$GITHUB_SHA"', scope)
                    self.assertIn("= '.github/ci-requests/rtpc-fsg-validation.json' ]; then", scope)
                    self.assertNotIn('if [ "$GITHUB_EVENT_NAME" != pull_request ]; then', scope)
                    self.assertIn('test "$(git rev-parse HEAD)" = "$GITHUB_SHA"', scope)
                    self.assertIn('test "$(git rev-parse HEAD^2)" = "$PR_HEAD"', scope)
                    self.assertIn('git merge-base --is-ancestor "$EVENT_BASE" "$BASE"', scope)
                    self.assertIn('git merge-base --is-ancestor "$BASE" "refs/remotes/origin/$BASE_REF"', scope)
                    self.assertIn('--base-sha "$BASE" --candidate-sha "$GITHUB_SHA" --route-only', scope)
                    self.assertIn("required: ${{ steps.route.outputs.required }}", scope)
                    self.assertNotIn("continue-on-error:", scope)
                    self.assertNotIn("latex-action@", scope)
                    self.assertIn("    needs: scope", validation)
                    self.assertIn("    if: needs.scope.outputs.required == 'true'", validation)
                    source = validation
                checkouts = source.count("      - uses: actions/checkout@v4\n")
                self.assertGreater(checkouts, 0)
                self.assertEqual(source.count(f"run: python3 tools/validate_ci_request.py --workflow {name} "), checkouts)
                self.assertEqual(source.count("      - name: Validate explicit CI request and exact checkout\n"), checkouts)



class ListingPreviewRoutingTests(unittest.TestCase):
    def test_exact_inputs_and_manual(self):
        from ci_listing_preview import required, INPUTS, check_closure
        check_closure(ROOT)
        for path in INPUTS:
            self.assertTrue(required({path}, "push"), path)
        for path in ("books/pl/complex_analysis_i.tex", "application/config/preambles/AP.tex",
                     "tools/sync_code_listings.py", "chapters/pl/commutative_algebra/22-test.tex"):
            self.assertFalse(required({path}, "push"), path)
        self.assertTrue(required(set(), "workflow_dispatch"))
        with self.assertRaises(ValueError):
            required(set(), "pull_request")
        source = (WORKFLOWS / "global-code-listings.yml").read_text(encoding="utf-8")
        self.assertIn("run: python3 tools/sync_code_listings.py --check", source)
        self.assertEqual(source.count("if: steps.preview.outputs.required == 'true'"), 3)
        self.assertIn("fetch-depth: 0", source)

    def test_unreviewed_preview_input_blocks(self):
        from ci_listing_preview import check_closure, FIXTURE, STYLE
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            for path in (FIXTURE, STYLE):
                (root / path).parent.mkdir(parents=True, exist_ok=True)
                (root / path).write_text((ROOT / path).read_text(encoding="utf-8"), encoding="utf-8")
            check_closure(root)
            with (root / STYLE).open("a", encoding="utf-8") as f:
                f.write(r"\input{unreviewed.tex}")
            with self.assertRaises(ValueError):
                check_closure(root)



class AtlasStandaloneScopeTests(unittest.TestCase):
    def test_exact_pure_modules_only(self):
        from ci_atlas_scope import select, MODULES
        all_paths = set(MODULES)
        self.assertEqual(len(all_paths), 7)
        for path, module in MODULES.items():
            self.assertEqual(select({path}, "push"), {"mode": "scoped", "modules": [module]})
        self.assertEqual(select(all_paths, "push")["modules"], sorted(MODULES.values()))
        for extra in ("application/backend/latex_parser.py", "application/config/ALIASY_PO_SCALENIACH.json",
                      "application/tests/test_ap_migration.py", "catalog/books.json", "docs/pl/example.md"):
            self.assertEqual(select(all_paths | {extra}, "push")["mode"], "full")
        self.assertEqual(select(set(), "push")["mode"], "full")
        self.assertEqual(select(all_paths, "push", pinned=True)["mode"], "full")
        self.assertEqual(select(all_paths, "push", explicit=True)["mode"], "full")
        self.assertEqual(select(all_paths, "workflow_dispatch")["mode"], "full")
        self.assertEqual(select(all_paths, "workflow_call")["mode"], "full")

    def test_unreviewed_module_relationship_falls_back(self):
        from ci_atlas_scope import reviewed_independence, MODULES
        path, module = next(iter(MODULES.items()))
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            p = root / path
            p.parent.mkdir(parents=True)
            p.write_text("import unittest", encoding="utf-8")
            self.assertTrue(reviewed_independence(root, [module]))
            p.write_text("import numpy", encoding="utf-8")
            self.assertFalse(reviewed_independence(root, [module]))
            p.write_text("import unittest", encoding="utf-8")
            (p.parent / "test_other.py").write_text("import " + module, encoding="utf-8")
            self.assertFalse(reviewed_independence(root, [module]))

    def test_full_atlas_jobs_and_pinned_identity_preserved(self):
        wf = (WORKFLOWS / "mathematical-library-app.yml").read_text(encoding="utf-8")
        self.assertEqual(wf.count("if: needs.request-identity.outputs.mode == 'full'"), 3)
        self.assertIn("if: needs.request-identity.outputs.mode == 'scoped'", wf)
        self.assertIn("matrix:\n        os: [ubuntu-latest, windows-latest]", wf)
        self.assertIn("PINNED_SHA: ${{ inputs.candidate_sha }}", wf)
        self.assertIn('if [ -n "$PINNED_SHA" ] || [ "$GITHUB_EVENT_NAME" = workflow_dispatch ]; then', wf)
        self.assertIn("printf 'mode=full\\nmodules=[]\\n'", wf)
        self.assertIn("ATLAS_VALIDATION_PASS: ${{ inputs.validation_pass || 'standalone' }}", wf)
        self.assertIn("Run full native Windows suite and classify every skip", wf)
        self.assertIn("Test real browser Explorer, reader and graph", wf)

if __name__ == "__main__":
    unittest.main()
