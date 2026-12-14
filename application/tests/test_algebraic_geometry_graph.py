"""Canonical algebraic geometry reading link regression."""
import json
from pathlib import Path
import sqlite3
from contextlib import closing
import tempfile
import unittest
from tests.canonical_migration_fixture import ALIASES, canonical_owner, reference_status, reading_literal, expected_owner, expected_label

from backend.graph_coverage import graph_coverage
from backend.latex_parser import build_database, module_id


class AlgebraicGeometryGraphTest(unittest.TestCase):
    def test_exact_reading_edges(self):
        repository = Path(__file__).resolve().parents[2]
        canonical = repository / "chapters" / "pl"
        if not canonical.is_dir():
            self.skipTest("canonical repository chapters not available")
        expected = (
            ("ALG-04", "AP-15", "lem:param-local"),
            ("ALG-04", "AP-15", "ap:def:discrete-valuation"),
            ("ALG-04", "AP-15", "tw:dvr"),
            ("ALG-15", "AP-15", "ap:lem:normal-localization"),
            ("ALG-15", "AP-15", "ap:def:discrete-valuation"),
            ("ALG-15", "AP-15", "ga:thm:normal-local-dvr"),
            ("ALG-15", "AP-15", "tw:dvr"),
            ("ALG-17", "AP-15", "tw:dvr"),
            ("ALG-17", "AP-15", "ga:thm:normal-local-dvr"),
            ("AP-15", "AP-02", "aa:def:localization"),
            ("AP-15", "AP-07", "aa:def:integral-element"),
            ("AP-15", "AP-09", "aa:def:krull-dimension"),
            ("AP-15", "AP-04", "aa:tw:nakayama-minimal-generators"),
            ("AP-15", "AP-09", "ga:def:local-embedding-dimension"),
            ("AP-15", "AP-09", "ga:st:local-maximal-generators"),
            ("AP-15", "AP-01", "aa:tw:radical-intersection-primes"),
            ("AP-15", "AP-02", "aa:tw:prime-local-correspondence"),
            ("AP-15", "AP-03", "aa:tw:noether-localizations"),
            ("AP-15", "AP-02", "aa:tw:localization-at-prime"),
            ("AP-15", "AP-02", "aa:def:ideal-extension-local"),
            ("AP-14", "AP-13", "ap:ch:graded-algebras-hilbert"),
            ("AP-14", "AP-09", "ga:st:local-maximal-generators"),
            ("AP-14", "AP-06", "tw:lokalizacja-plaska"),
            ("AP-14", "AP-03", "aa:tw:hilbert-basis"),
            ("AP-14", "AP-09", "ga:def:local-embedding-dimension"),
            ("AP-14", "AP-03", "aa:tw:noether-submodules-fg"),
            ("AP-14", "AP-04", "aa:def:jacobson-radical"),
            ("AP-14", "AP-04", "aa:tw:nakayama-jacobson-general"),
            ("AP-14", "AP-06", "ga:thm:family-pid-flat"),
            ("AP-14", "AP-03", "aa:tw:noether-quotients"),
            ("ALG-17", "AP-14", "ga:def:local-associated-graded"),
            ("ALG-17", "AP-14", "ga:thm:local-graded-surjection"),
            ("ALG-17", "AP-14", "ga:lem:local-graded-localization"),
            ("ALG-17", "AP-14", "ga:ex:local-node-and-dual-numbers"),
            ("ALG-17", "AP-14", "ga:def:local-rees"),
            ("ALG-17", "AP-14", "ga:lem:local-rees-finite"),
            ("ALG-17", "AP-14", "ga:thm:local-artin-rees"),
            ("ALG-17", "AP-14", "ga:cor:local-adic-submodule"),
            ("ALG-17", "AP-14", "ga:ex:local-artin-rees-shift"),
            ("ALG-17", "AP-14", "ga:thm:local-krull-intersection"),
            ("ALG-17", "AP-14", "ga:cor:local-finite-order"),
            ("ALG-17", "AP-14", "ga:cor:local-graded-domain"),
            ("ALG-17", "AP-14", "ga:ex:local-krull-jacobson"),
            ("ALG-18", "AP-14", "ga:def:local-rees"),
            ("ALG-18", "AP-14", "ga:def:local-associated-graded"),
            ("ALG-18", "AP-14", "ga:def:family-extended-rees"),
            ("ALG-18", "AP-14", "ga:thm:family-extended-rees-fibers"),
            ("ALG-18", "AP-14", "ga:lem:family-extended-rees-localization"),
            ("ALG-16", "AP-13", "ga:def:proj-veronese"),
            ("ALG-16", "AP-13", "ga:lem:proj-veronese-generation"),
            ("ALG-16", "AP-13", "ga:def:proj-saturated-ideal"),
            ("ALG-16", "AP-13", "ga:def:proj-hilbert-function"),
            ("ALG-16", "AP-13", "ga:thm:proj-hilbert-series"),
            ("ALG-16", "AP-13", "ga:thm:proj-hilbert-polynomial"),
            ("ALG-16", "AP-13", "ga:cor:proj-hilbert-additivity"),
            ("ALG-16", "AP-13", "ga:ex:proj-hilbert-hypersurface"),
            ("ALG-16", "AP-13", "ga:lem:proj-graded-prime-filtration"),
            ("ALG-16", "AP-13", "ga:lem:proj-graded-noether-normalization"),
            ("AP-13", "ALG-16", "ga:ex:proj-veronese-conic"),
            ("ALG-00", "AA-09", "aa:ch:pierscienie"),
            ("ALG-00", "AA-11", "aa:ch:wielomiany"),
            ("ALG-01", "AA-12", "aa:tw:radical-intersection-primes"),
            ("ALG-01", "AA-13", "aa:tw:hilbert-basis"),
            ("ALG-01", "TG-02", "aa:def:algebraic-closure"),
            ("ALG-03", "AA-12", "aa:def:localization"),
            ("ALG-03", "AA-14", "aa:tw:nakayama-minimal-generators"),
            ("ALG-03", "AA-40", "aa:prz:integral-cusp-normalization"),
            ("ALG-13", "AA-18", "aa:ch:module-tensor-product"),
            ("ALG-13", "AA-18", "aa:def:flat-module"),
            ("ALG-13", "ALG-11", "ga:thm:scheme-gluing"),
            ("ALG-13", "ALG-12", "ga:st:affine-separated"),
            ("ALG-14", "ALG-04", "def:stalk"),
            ("ALG-14", "ALG-05", "st:ga5-proj-charts"),
            ("ALG-14", "ALG-12", "ga:def:smooth-standard"),
            ("ALG-14", "ALG-13", "ga:thm:qc-projection"),
            ("ALG-14", "AA-13", "aa:tw:hilbert-basis"),
            ("ALG-14", "CAT-23", "cat:def:resolutions"),
            ("ALG-14", "CAT-24", "cat:def:derived-functors"),
            ("ALG-14", "TOP-24", "def:sheaf-cohom-v12"),
            ("ALG-15", "ALG-14", "ga:thm:projective-twist-cohomology"),
            ("ALG-15", "ALG-13", "ga:st:locally-free-operations"),
            ("ALG-15", "ALG-13", "ga:thm:affine-qcoh-equivalence"),
            ("ALG-15", "ALG-13", "ga:lem:qc-affine-finite"),
            ("ALG-16", "ALG-05", "sec:ga5-proj"),
            ("ALG-16", "ALG-11", "ga:thm:scheme-gluing"),
            ("ALG-16", "ALG-13", "ga:lem:qc-sections-localization"),
            ("ALG-16", "ALG-13", "ga:thm:qc-exact"),
            ("ALG-16", "ALG-14", "ga:thm:serre-generation"),
            ("ALG-16", "ALG-14", "ga:thm:serre-projective"),
            ("ALG-16", "ALG-14", "ga:cor:serre-projective-scheme"),
            ("ALG-16", "ALG-14", "ga:thm:projective-twist-cohomology"),
            ("ALG-16", "ALG-04", "wn:dim-integral"),
            ("ALG-16", "ALG-01", "tw:zariski-lemma"),
            ("ALG-16", "ALG-14", "ga:thm:affine-cohomology-vanishing"),
            ("ALG-16", "ALG-12", "ga:thm:projective-proper"),
            ("ALG-17", "ALG-03", "def:local-ring-point"),
            ("ALG-17", "AA-39", "aa:def:krull-dimension"),
            ("ALG-17", "AA-14", "aa:tw:nakayama-minimal-generators"),
            ("ALG-17", "AA-39", "aa:tw:krull-localization-primes"),
            ("ALG-17", "ALG-16", "ga:thm:proj-hilbert-polynomial"),
            ("ALG-17", "AA-12", "aa:tw:radical-intersection-primes"),
            ("ALG-17", "AA-12", "aa:def:ideal-radical"),
            ("ALG-17", "AA-39", "aa:cor:krull-height-local"),
            # The quotient-primes proof dependency moved into AP-09 before AP-13.
            ("ALG-17", "AP-09", "ga:def:local-embedding-dimension"),
            ("ALG-17", "CAT-24", "cat:thm:ext-balanced"),
            ("ALG-17", "CAT-24", "cat:thm:derived-les"),
            ("ALG-17", "ALG-16", "ga:lem:proj-zero-regular-generation"),
            ("ALG-17", "CAT-24", "cat:thm:abelian-homology-les"),
            ("ALG-17", "CAT-24", "cat:def:ext-tor"),
            ("ALG-17", "ALG-15", "ga:def:normal-scheme"),
            ("ALG-17", "ALG-15", "ga:lem:normal-affine-local"),
            ("ALG-17", "ALG-15", "ga:ex:normal-cusp-comparison"),
            ("ALG-17", "CAT-24", "cat:prop:ext-tor-basic"),
            ("ALG-17", "CAT-23", "cat:thm:baer"),
            ("ALG-17", "CAT-24", "cat:thm:tor-balanced"),
            ("ALG-18", "ALG-12", "ga:ex:flat-nodal-family"),
            ("ALG-18", "ALG-12", "ga:thm:flat-stability"),
            ("AP-06", "AA-18", "aa:tw:tensor-right-exact"),
            ("ALG-18", "ALG-12", "ga:lem:affine-flat"),
            ("ALG-18", "ALG-16", "ga:thm:proj-hilbert-euler"),
            ("ALG-18", "ALG-16", "ga:cor:proj-scheme-hilbert-euler"),
            ("AP-06", "KAT-24", "cat:thm:derived-les"),
            ("AP-06", "KAT-24", "cat:thm:tor-balanced"),
            ("AP-06", "KAT-24", "cat:cor:tor-flat"),
            ("ALG-18", "ALG-14", "ga:thm:serre-projective"),
            ("ALG-18", "ALG-14", "ga:thm:finite-acyclic-cech"),
            ("ALG-18", "ALG-14", "ga:thm:affine-cohomology-vanishing"),
            ("ALG-18", "AA-14", "aa:tw:nakayama-minimal-generators"),
            ("ALG-18", "ALG-16", "ga:lem:proj-coherent-graded-presentation"),
            ("ALG-18", "ALG-16", "ga:thm:proj-hilbert-polynomial"),
            ("ALG-18", "ALG-12", "ga:thm:smooth-flat-geometric"),
            ("ALG-18", "ALG-17", "ga:thm:local-regular-graded"),
            ("ALG-18", "ALG-17", "ga:def:local-regular-sequence"),
            ("ALG-18", "ALG-17", "ga:cor:local-regular-permutation"),
            ("ALG-18", "ALG-12", "ga:st:jacobian-lifting"),
            ("ALG-19", "ALG-04", "tw:elliptic-group"),
            ("ALG-19", "ALG-15", "ga:def:picard-group"),
            ("ALG-19", "ALG-17", "ga:cor:local-regular-cm"),
            ("ALG-19", "ALG-16", "ga:def:proj-ample"),
            ("ALG-19", "ALG-16", "ga:def:proj-very-ample"),
            ("ALG-19", "ALG-16", "ga:thm:proj-hilbert-euler"),
            ("ALG-19", "ALG-16", "ga:thm:proj-hilbert-dimension"),
            ("ALG-19", "ALG-14", "ga:cor:serre-projective-scheme"),
            ("ALG-19", "ALG-16", "ga:lem:proj-coherent-graded-presentation"),
            ("ALG-19", "ALG-16", "ga:lem:proj-graded-prime-filtration"),
            ("ALG-19", "ALG-15", "ga:thm:picard-cocycles"),
            ("ALG-19", "ALG-04", "tw:Pic-div"),
            ("ALG-19", "ALG-04", "tw:serre-curve"),
            ("ALG-20", "AA-03", "aa:def:orbita-stabilizator"),
            ("ALG-20", "ALG-19", "ga:def:abelian-variety"),
            ("ALG-20", "ALG-19", "ga:st:abelian-fibres"),
            ("ALG-20", "ALG-19", "ga:ex:abelian-affine-obstruction"),
            ("ALG-20", "ALG-17", "ga:thm:local-regular-graded"),
            ("ALG-20", "LIE-02", "aa:def:lie-algebra"),
            ("ALG-20", "AA-17", "aa:wn:abelian-fg-structure"),
            ("ALG-20", "ALG-16", "ga:lem:proj-segre-embedding"),
            ("ALG-20", "LIE-01", "aa:def:root-system"),
            ("ALG-20", "LIE-01", "aa:def:root-base"),
            ("ALG-20", "ALG-12", "ga:thm:projective-proper"),
            ("ALG-20", "ALG-12", "ga:thm:finite-proper"),
            ("ALG-20", "ALG-12", "ga:thm:valuative-criterion"),
            ("ALG-21", "ALG-20", "ga:def:alg-group-torus"),
            ("ALG-21", "ALG-15", "ga:def:normal-scheme"),
            ("ALG-21", "ALG-20", "ga:def:alg-group-action"),
            ("ALG-21", "ALG-12", "ga:def:separated-morphism"),
            ("ALG-21", "ALG-12", "ga:def:finite-type"),
            ("ALG-21", "ALG-20", "ga:def:alg-group-character"),
            ("ALG-21", "ALG-20", "ga:st:alg-group-torus-pairing"),
            ("ALG-21", "ALG-20", "ga:def:alg-group-diagonalizable"),
            ("ALG-21", "ALG-20", "ga:thm:alg-group-diagonalizable-characters"),
            ("ALG-21", "ALG-12", "ga:thm:general-fibre-product"),
            ("ALG-21", "ALG-12", "ga:st:affine-separated"),
            ("ALG-21", "AA-17", "aa:tw:pid-submodule-free"),
            ("ALG-21", "AA-11", "aa:tw:ufd-polynomial"),
            ("ALG-21", "ALG-15", "ga:lem:normal-affine-local"),
            ("ALG-21", "ALG-03", "tw:normalize-cusp"),
            ("ALG-21", "ALG-15", "ga:lem:divisor-function-field"),
            ("ALG-21", "ALG-11", "ga:thm:scheme-gluing"),
            ("ALG-21", "ALG-11", "ga:thm:integral-scheme"),
            ("ALG-21", "ALG-11", "ga:ex:glue-p1"),
            ("ALG-21", "ALG-16", "ga:thm:proj-chart-transitions"),
            ("ALG-21", "ALG-20", "ga:thm:alg-group-orbit-locally-closed"),
            ("ALG-21", "AA-17", "aa:wn:abelian-fg-structure"),
            ("ALG-21", "ALG-01", "tw:weak-NS"),
            ("ALG-21", "ALG-12", "ga:lem:factor-open"),
            ("ALG-21", "ALG-20", "ga:def:alg-group-stabilizer"),
            ("ALG-21", "ALG-20", "ga:st:alg-group-orbit-fibers"),
            ("ALG-21", "ALG-20", "ga:st:alg-group-orbit-dimension"),
            ("ALG-21", "ALG-12", "ga:def:proper-morphism"),
            ("ALG-21", "ALG-12", "ga:thm:valuative-criterion"),
            ("ALG-21", "ALG-12", "ga:def:smooth-standard"),
            ("ALG-21", "ALG-03", "def:tangent-zariski"),
            ("ALG-21", "ALG-17", "ga:def:local-embedding-dimension"),
            ("ALG-21", "ALG-12", "ga:thm:smooth-flat-geometric"),
            ("ALG-21", "ALG-15", "ga:def:prime-divisor"),
            ("ALG-21", "ALG-15", "ga:def:weil-divisor"),
            ("ALG-21", "ALG-15", "ga:cor:divisor-order"),
            ("ALG-21", "ALG-15", "ga:thm:principal-weil-divisor"),
            ("ALG-21", "ALG-15", "ga:def:divisor-class-group"),
            ("ALG-21", "ALG-01", "tw:hilbert-basis"),
            ("ALG-21", "ALG-15", "ga:ex:cartier-weil-standard-spaces"),
            ("ALG-21", "ALG-15", "ga:thm:ufd-trivial-class-group"),
            ("ALG-21", "ALG-15", "ga:thm:normal-intersection-height-one"),
            ("ALG-21", "ALG-15", "ga:thm:class-group-localization"),
            ("ALG-21", "ALG-15", "ga:def:cartier-divisor"),
            ("ALG-21", "ALG-15", "ga:thm:cartier-weil-comparison"),
            ("ALG-21", "ALG-15", "ga:def:weil-divisor-sheaf"),
            ("ALG-21", "ALG-15", "ga:thm:weil-divisor-sheaf"),
            ("ALG-21", "ALG-13", "ga:thm:affine-qcoh-equivalence"),
            ("ALG-21", "ALG-15", "ga:thm:cartier-line-bundle"),
            ("ALG-21", "ALG-15", "ga:thm:cartier-picard"),
            ("ALG-21", "ALG-06", "st:ga6-hirzebruch"),
            ("ALG-21", "ALG-16", "ga:def:proj-twist"),
            ("ALG-21", "ALG-16", "ga:thm:proj-morphism-by-sections"),
            ("ALG-21", "ALG-16", "ga:def:proj-very-ample"),
            ("ALG-21", "ALG-16", "ga:def:proj-ample"),
            ("ALG-21", "ALG-12", "ga:thm:projective-proper"),
            ("ALG-21", "ALG-12", "ga:st:proper-base-change"),
            ("ALG-22", "ALG-18", "ga:thm:family-abstract-tangent"),
            ("ALG-22", "ALG-18", "ga:def:family-higher-deformation"),
            ("ALG-22", "KAT-09", "cat:ex:kahler-rep"),
            ("ALG-22", "ALG-04", "st:kahler"),
            ("ALG-22", "KAT-25", "cat:def:complex-category"),
            ("ALG-22", "KAT-25", "cat:def:derived-category"),
            ("ALG-22", "KAT-25", "cat:def:complex-shift"),
            ("ALG-22", "KAT-25", "cat:thm:derived-ext"),
            ("ALG-22", "KAT-25", "cat:thm:derived-resolution-models"),
            ("ALG-22", "KAT-33", "cat:prop:simplicial-identities"),
            ("ALG-22", "KAT-25", "cat:thm:bounded-complex-resolution"),
            ("ALG-22", "KAT-25", "cat:def:total-derived-functor"),
            ("ALG-22", "KAT-24", "cat:thm:tor-balanced"),
            ("ALG-22", "ALG-12", "ga:def:smooth-standard"),
            ("ALG-22", "ALG-18", "ga:thm:family-regular-ideal-graded"),
            ("ALG-22", "ALG-18", "ga:ex:family-abstract-double-point-char"),
            ("ALG-22", "ALG-18", "ga:st:family-small-extension-kernel"),
            ("ALG-22", "ALG-14", "ga:thm:affine-cohomology-vanishing"),
            ("ALG-22", "ALG-04", "lem:nakayama"),
            ("ALG-23", "ALG-16", "ga:def:proj-very-ample"),
            ("ALG-23", "ALG-12", "ga:thm:projective-proper"),
            ("ALG-23", "ALG-13", "ga:def:coherent"),
            ("ALG-23", "ALG-13", "ga:def:quasi-coherent"),
            ("ALG-23", "ALG-13", "ga:def:module-pullback"),
            ("ALG-23", "ALG-13", "ga:thm:qc-pullback"),
            ("ALG-23", "ALG-18", "ga:lem:family-flat-affine-sections"),
            ("ALG-23", "ALG-13", "ga:thm:affine-qcoh-equivalence"),
            ("ALG-23", "KAT-24", "cat:cor:tor-flat"),
            ("ALG-23", "ALG-16", "ga:thm:proj-hilbert-euler"),
            ("ALG-23", "ALG-14", "ga:thm:affine-cohomology-vanishing"),
            ("ALG-23", "ALG-18", "ga:thm:family-hilbert-constant"),
            ("ALG-23", "KAT-09", "def:representable"),
            ("ALG-23", "KAT-09", "cat:thm:representing-unique"),
            ("ALG-23", "ALG-16", "ga:thm:proj-ample-criteria"),
            ("ALG-23", "ALG-16", "ga:thm:proj-cohomological-ampleness"),
            ("ALG-23", "ALG-18", "ga:thm:family-regular-normal-bundle"),
            ("ALG-23", "ALG-18", "ga:cor:family-embedded-global"),
            ("ALG-24", "ALG-20", "ga:def:alg-group-hopf"),
            ("ALG-24", "ALG-20", "ga:def:alg-group-action"),
            ("ALG-24", "ALG-20", "ga:thm:alg-group-rep-comodule"),
            ("ALG-24", "ALG-20", "ga:cor:alg-group-diagonalizable-semisimple"),
            ("ALG-24", "AA-13", "aa:tw:hilbert-basis"),
            ("ALG-24", "ALG-20", "ga:lem:alg-group-closed-orbit"),
            ("ALG-24", "ALG-20", "ga:def:alg-group-reductive-semisimple"),
            ("ALG-24", "ALG-16", "ga:thm:proj-ample-section-ring"),
            ("ALG-24", "ALG-16", "ga:thm:proj-veronese-invariance"),
            ("ALG-24", "ALG-16", "ga:lem:proj-veronese-generation"),
            ("ALG-24", "ALG-16", "ga:thm:proj-chart-transitions"),
            ("ALG-24", "ALG-20", "ga:thm:alg-group-orbit-locally-closed"),
            ("ALG-24", "ALG-20", "ga:st:alg-group-orbit-dimension"),
            ("ALG-24", "ALG-23", "ga:def:hilb-quot-schemes"),
            ("ALG-24", "ALG-23", "ga:thm:quot-grothendieck"),
            ("TOP-29", "ALG-05", "tw:ga5-smooth-center-model"),
            ("TOP-29", "ALG-09", "tw:ga9-hard-lefschetz"),
            ("TOP-29", "ALG-10", "tw:ga10-index"),
            ('ALG-04', 'AP-06', 'tw:lokalizacja-plaska'),
            ('ALG-12', 'AP-06', 'ap:thm:flat-local-ring-map'),
            ('ALG-18', 'AP-06', 'ga:thm:family-pid-flat'),
            ('ALG-18', 'AP-06', 'ga:lem:family-flat-complex'),
            ('ALG-18', 'AP-06', 'ga:thm:family-dual-flat'),
            ('ALG-18', 'AP-06', 'ga:thm:family-higher-flat'),
            ('ALG-23', 'AP-06', 'ga:thm:family-dual-flat'),
        )
        needed = {canonical_owner(source) for source, _, _ in expected} | {expected_owner(source, target, label) for source, target, label in expected}
        needed.update("ALG-%02d" % n for n in range(25))
        catalog = json.loads((repository / "catalog" / "books.json").read_text(encoding="utf-8"))
        sources = {}
        for book in catalog["books"]:
            for relative in book["chapters"]:
                source_path = repository / relative
                chapter = module_id(source_path)
                if chapter in needed:
                    if chapter in sources:
                        self.assertEqual(sources[chapter], source_path)
                    sources[chapter] = source_path
        self.assertEqual(set(sources), needed)
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "pl"
            for source_path in sources.values():
                dest = root / source_path.relative_to(canonical)
                dest.parent.mkdir(parents=True, exist_ok=True)
                dest.write_bytes(source_path.read_bytes())
            db = Path(tmp) / "index.db"
            build_database(root, db, recursive=True, alias_file=ALIASES)
            with closing(sqlite3.connect(db)) as con, con:
                edges = {(e["source"], e["target"]): e for e in graph_coverage(con)["edges"]}
                for original_source, original_target, label in expected:
                    source, target = canonical_owner(original_source), expected_owner(original_source, original_target, label)
                    literal = reading_literal(original_source, original_target, label)
                    with self.subTest(source=source, target=target, label=label):
                        rows = con.execute(
                            "SELECT status,target_document,target_entity "
                            "FROM references_tex WHERE source_document=? "
                            "AND command='atlasref' AND target_label=?",
                            (source, literal),
                        ).fetchall()
                        expected_counts = {
                            ("ALG-04", "AP-15", "lem:param-local"): 3,
                            ("ALG-04", "AP-15", "tw:dvr"): 6,
                            ("ALG-15", "AP-15", "ga:thm:normal-local-dvr"): 3,
                            ("ALG-17", "AP-15", "ga:thm:normal-local-dvr"): 2,
                            ("AP-15", "AP-02", "aa:def:localization"): 2,
                            ("AP-15", "AP-07", "aa:def:integral-element"): 2,
                            ("AP-15", "AP-02", "aa:tw:localization-at-prime"): 2,
                            ("AP-14", "AP-13", "ap:ch:graded-algebras-hilbert"): 2,
                            ("AP-14", "AP-06", "tw:lokalizacja-plaska"): 2,
                            ("AP-14", "AP-03", "aa:tw:hilbert-basis"): 3,
                            ("AP-14", "AP-03", "aa:tw:noether-submodules-fg"): 2,
                            ("ALG-17", "AP-14", "ga:thm:local-graded-surjection"): 3,
                            ("ALG-17", "AP-14", "ga:lem:local-graded-localization"): 2,
                            ("ALG-17", "AP-14", "ga:ex:local-node-and-dual-numbers"): 3,
                            ("ALG-17", "AP-14", "ga:lem:local-rees-finite"): 2,
                            ("ALG-17", "AP-14", "ga:cor:local-finite-order"): 2,
                            ("ALG-17", "AP-14", "ga:cor:local-graded-domain"): 2,
                            ("ALG-18", "AP-14", "ga:thm:family-extended-rees-fibers"): 2,
                            ("ALG-18", "AP-14", "ga:lem:family-extended-rees-localization"): 2,
                            ("ALG-16", "AP-13", "ga:lem:proj-veronese-generation"): 2,
                            ("ALG-16", "AP-13", "ga:ex:proj-hilbert-hypersurface"): 2,
                            ("ALG-16", "AP-13", "ga:lem:proj-graded-prime-filtration"): 3,
                            ("ALG-16", "AP-13", "ga:lem:proj-graded-noether-normalization"): 2,
                            ('AP-06', 'AA-18', 'aa:tw:tensor-right-exact'): 2,
                            ('AP-06', 'KAT-24', 'cat:thm:derived-les'): 3,
                            ('AP-06', 'KAT-24', 'cat:thm:tor-balanced'): 3,
                            ('AP-06', 'KAT-24', 'cat:cor:tor-flat'): 3,
                            ('ALG-18', 'AP-06', 'ga:thm:family-pid-flat'): 3,
                            ('ALG-18', 'AP-06', 'ga:lem:family-flat-complex'): 4,
                            ('ALG-18', 'AP-06', 'ga:thm:family-dual-flat'): 3,
                            ('ALG-18', 'AP-06', 'ga:thm:family-higher-flat'): 3,
                            ("ALG-01", "AA-13", "aa:tw:hilbert-basis"): 3,
                            ("ALG-24", "ALG-20", "ga:def:alg-group-action"): 2,
                            ("ALG-22", "ALG-18", "ga:def:family-higher-deformation"): 2,
                            ("ALG-22", "KAT-09", "cat:ex:kahler-rep"): 2,
                            ("ALG-22", "KAT-25", "cat:def:complex-category"): 2,
                            ("ALG-22", "KAT-24", "cat:thm:tor-balanced"): 2,
                            ("ALG-22", "ALG-18", "ga:st:family-small-extension-kernel"): 2,
                            ("ALG-21", "ALG-20", "ga:def:alg-group-torus"): 2,
                            ("ALG-21", "ALG-15", "ga:def:normal-scheme"): 2,
                            ("ALG-21", "ALG-12", "ga:def:separated-morphism"): 2,
                            ("ALG-21", "ALG-12", "ga:def:finite-type"): 2,
                            ("ALG-21", "ALG-20", "ga:thm:alg-group-diagonalizable-characters"): 2,
                            ("ALG-21", "ALG-12", "ga:thm:general-fibre-product"): 4,
                            ("ALG-21", "AA-17", "aa:tw:pid-submodule-free"): 2,
                            ("ALG-21", "AA-11", "aa:tw:ufd-polynomial"): 2,
                            ("ALG-21", "ALG-15", "ga:lem:normal-affine-local"): 3,
                            ("ALG-21", "ALG-15", "ga:lem:divisor-function-field"): 2,
                            ("ALG-21", "ALG-11", "ga:thm:scheme-gluing"): 3,
                            ("ALG-21", "ALG-11", "ga:ex:glue-p1"): 2,
                            ("ALG-21", "ALG-20", "ga:thm:alg-group-orbit-locally-closed"): 2,
                            ("ALG-21", "AA-17", "aa:wn:abelian-fg-structure"): 2,
                            ("ALG-21", "ALG-01", "tw:weak-NS"): 3,
                            ("ALG-21", "ALG-12", "ga:lem:factor-open"): 2,
                            ("ALG-21", "ALG-20", "ga:def:alg-group-stabilizer"): 2,
                            ("ALG-21", "ALG-20", "ga:st:alg-group-orbit-fibers"): 2,
                            ("ALG-21", "ALG-12", "ga:def:smooth-standard"): 2,
                            ("ALG-21", "ALG-17", "ga:def:local-embedding-dimension"): 2,
                            ("ALG-21", "ALG-15", "ga:thm:normal-intersection-height-one"): 2,
                            ("ALG-21", "ALG-15", "ga:thm:cartier-weil-comparison"): 2,
                            ("ALG-21", "ALG-15", "ga:def:weil-divisor-sheaf"): 2,
                            ("ALG-21", "ALG-15", "ga:thm:weil-divisor-sheaf"): 2,
                            ("ALG-21", "ALG-15", "ga:thm:cartier-line-bundle"): 2,
                            ("ALG-21", "ALG-06", "st:ga6-hirzebruch"): 2,
                            ("ALG-21", "ALG-16", "ga:def:proj-twist"): 2,
                            ("ALG-21", "ALG-16", "ga:thm:proj-morphism-by-sections"): 3,
                            ("ALG-21", "ALG-12", "ga:thm:projective-proper"): 2,
                            ("ALG-16", "ALG-14", "ga:thm:projective-twist-cohomology"): 3,
                            ("ALG-16", "ALG-14", "ga:thm:affine-cohomology-vanishing"): 2,
                            ("ALG-16", "ALG-14", "ga:cor:serre-projective-scheme"): 5,
                            ("ALG-16", "ALG-01", "tw:zariski-lemma"): 2,
                            ("ALG-16", "ALG-12", "ga:thm:projective-proper"): 2,
                            ("ALG-17", "CAT-24", "cat:thm:ext-balanced"): 2,
                            ("ALG-18", "ALG-12", "ga:ex:flat-nodal-family"): 3,
                            ("ALG-18", "ALG-12", "ga:thm:flat-stability"): 2,
                            ("ALG-18", "ALG-12", "ga:lem:affine-flat"): 2,
                            ("ALG-18", "ALG-12", "ga:thm:smooth-flat-geometric"): 2,
                            ("ALG-18", "ALG-17", "ga:thm:local-regular-graded"): 2,
                            ("ALG-19", "ALG-04", "tw:elliptic-group"): 3,
                            ("ALG-19", "ALG-16", "ga:thm:proj-hilbert-dimension"): 2,
                            ("ALG-20", "ALG-12", "ga:thm:projective-proper"): 2,
                            ("ALG-20", "ALG-12", "ga:thm:valuative-criterion"): 3,
                        }
                        self.assertEqual(len(rows), expected_counts.get(
                            (original_source, original_target, label), 1))
                        self.assertTrue(all(row == rows[0] for row in rows))
                        status, owner, entity = rows[0]
                        self.assertEqual(status, reference_status(literal, target))
                        self.assertEqual(owner, target)
                        self.assertIsNotNone(entity)
                        self.assertEqual(con.execute(
                            "SELECT entity_id FROM label_occurrences "
                            "WHERE document_id=? AND name=?", (target, expected_label(literal))
                        ).fetchall(), [(entity,)])
                        self.assertGreaterEqual(edges[(source, target)]["reading"], 1)
                for source, target in (("TOP-29", "ALG-05"),
                                       ("TOP-29", "ALG-09"),
                                       ("TOP-29", "ALG-10")):
                    self.assertGreaterEqual(edges[(source, target)]["reading"], 1)
                # AP-14: the archived algebraic blocks no longer emit these ALG-17 links.
                for source, historical_target, label in (
                    ("ALG-17", "AP-06", "tw:lokalizacja-plaska"),
                    ("ALG-17", "ALG-16", "ga:sec:proj-hilbert-polynomial"),
                    ("ALG-17", "AA-13", "aa:tw:hilbert-basis"),
                    ("ALG-17", "AA-13", "aa:tw:noether-submodules-fg"),
                    ("ALG-17", "AA-14", "aa:tw:nakayama-jacobson-general"),
                ):
                    literal = reading_literal(source, historical_target, label)
                    self.assertEqual(con.execute(
                        "SELECT target_label FROM references_tex WHERE source_document=? "
                        "AND command='atlasref' AND target_label=?",
                        (source, literal),
                    ).fetchall(), [])
                # Preserve the migrated proof dependency, not an obsolete ALG-17 edge.
                quotient = con.execute(
                    "SELECT entity_id FROM label_occurrences "
                    "WHERE document_id='AP-09' AND name='aa:tw:krull-quotient-primes'"
                ).fetchall()
                self.assertEqual(len(quotient), 1)
                self.assertIsNotNone(quotient[0][0])
                local_uses = con.execute(
                    "SELECT target_document,target_entity FROM references_tex "
                    "WHERE source_document='AP-09' AND command='ref' "
                    "AND target_label='aa:tw:krull-quotient-primes'"
                ).fetchall()
                self.assertEqual(local_uses, [("AP-09", quotient[0][0])] * 2)
                self.assertEqual(con.execute(
                    "SELECT target_label FROM references_tex WHERE source_document='ALG-17' "
                    "AND command='atlasref' AND target_label LIKE '%::aa:tw:krull-quotient-primes'"
                ).fetchall(), [])
                legacy = con.execute(
                    "SELECT source_document,target_label FROM references_tex "
                    "WHERE command='atlasref' AND source_document LIKE 'ALG-%' "
                    "AND instr(target_label,'::')=0"
                ).fetchall()
                self.assertEqual(legacy, [])
