"""Prevent browser smoke tests from depending on historical index counts."""
import ast
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parent

class BrowserSmokeContractTests(unittest.TestCase):
    def test_rp2_plots_match_literal_exports_and_available_assets(self):
        repository = ROOT.parents[1]
        source = (repository / 'application/frontend/preview.js').read_text(encoding='utf-8')
        block = source.split('const ATLAS_AM2_PLOTS=Object.freeze({', 1)[1].split('\n});', 1)[0]
        registrations = re.findall(r"'(P2-\d{2})':'([^']+)'", block)
        self.assertEqual(len(registrations), len(dict(registrations)))
        actual = dict(registrations)
        expected = {}
        assets = (repository / 'application/frontend/plots/rp-figures.js').read_text(encoding='utf-8')
        for chapter in (repository / 'chapters/pl/probability_volume_ii').glob('*.tex'):
            identifiers = re.findall(r'^\s*fig\.write_html\("(rp2_[a-z0-9_]+\.html)"\)\s*$',
                                     chapter.read_text(encoding='utf-8'), re.M)
            if identifiers:
                self.assertEqual(len(identifiers), 1)
                expected['P2-' + chapter.name[:2]] = identifiers[0]
                self.assertIn('"' + identifiers[0] + '":()=>{', assets)
        self.assertTrue(expected)
        self.assertEqual(actual, expected)

    def test_supplemental_plot_anchors_match_canonical_chapter_owners(self):
        repository = ROOT.parents[1]
        source = (repository / 'application/frontend/preview.js').read_text(encoding='utf-8')
        block = source.split('const ATLAS_CHAPTER_PLOT_ANCHORS=Object.freeze({', 1)[1].split('\n});', 1)[0]
        anchors = re.findall(r"'((?:AT|P1)-\d{2})':'([^']+)'", block)
        self.assertEqual(len(anchors), len(dict(anchors)))
        self.assertTrue(anchors)
        for owner, label in anchors:
            book = 'algebraic_topology' if owner.startswith('AT-') else 'probability_volume_i'
            paths = list((repository / 'chapters/pl' / book).glob(owner.split('-')[1] + '-*.tex'))
            with self.subTest(owner=owner):
                self.assertEqual(len(paths), 1)
                header = paths[0].read_text(encoding='utf-8').split(r'\section', 1)[0]
                self.assertIn(r'\chapter{', header)
                self.assertIn(r'\label{' + label + '}', header)

    def test_registered_plots_belong_to_current_canonical_chapters(self):
        # Inspect literal write_html identifiers only; never execute TeX listings.
        repository = ROOT.parents[1]
        source = (repository / 'application/frontend/preview.js').read_text(encoding='utf-8')
        block = source.split('const ATLAS_AM2_PLOTS=Object.freeze({', 1)[1].split('\n});', 1)[0]
        actual = {}
        for owner, single, group in re.findall(
                r"""['"](AM2-\d{2})['"]\s*:\s*(?:['"]([^'"]+)['"]|(?:Object\.freeze\()?\[([^]]+)\]\)?)""",
                block):
            self.assertNotIn(owner, actual)
            actual[owner] = [single] if single else re.findall(r"""['"]([^'"]+)['"]""", group)
        expected = {}
        # Archive figures have no write_html listing. Check their real source
        # anchors and asset files separately, without relaxing exact membership.
        archives = {
            'AM2-12': (
                ('am2_12_bernstein_archive.html', 'ma2:ex:approx-bernstein-surface'),
                ('am2_12_runge_archive.html', 'ma2:ex:approx-runge-table'),
            ),
            'AM2-38': (('am2_38_oriented_form_archive.html', 'ma2:fig:form-oriented-area'),),
            'AM2-39': (('am2_39_two_paths_archive.html', 'ma2:ex:line-two-paths'),),
        }
        local = source.split('const ATLAS_LOCAL_PLOT_ANCHORS=Object.freeze({', 1)[1].split('\n});', 1)[0]
        for chapter in (repository / 'chapters/pl/mathematical_analysis_ii').glob('*.tex'):
            latex = chapter.read_text(encoding='utf-8')
            owner = 'AM2-' + chapter.name[:2]
            identifiers = re.findall(
                r'^\s*fig\.write_html\("([a-z0-9_]+\.html)",\s*include_plotlyjs=True(?:,\s*post_script=script)?\s*\)\s*$',
                latex, re.M)
            for identifier, label in archives.get(owner, ()):
                with self.subTest(owner=owner, identifier=identifier):
                    self.assertEqual(latex.count(r'\label{' + label + '}'), 1)
                    self.assertRegex(
                        local, rf"""['"]{owner}['"]\s*:\s*\{{[^}}]*['"]{re.escape(identifier)}['"]\s*:\s*['"]{re.escape(label)}['"]""")
                    self.assertTrue((repository / 'application/frontend/plots' / identifier).is_file())
                identifiers.append(identifier)
            if identifiers:
                expected[owner] = identifiers
        self.assertTrue(expected)
        # The registry is an allowlist; source order controls display order.
        # Keep exact owners, filenames and multiplicities in this comparison.
        self.assertEqual({key: sorted(value) for key, value in actual.items()},
                         {key: sorted(value) for key, value in expected.items()})

    def test_am2_relocated_plots_follow_their_static_figures(self):
        # A registered plot can still be misplaced within its chapter.
        # These plots must be in separate listings immediately after the
        # corresponding static figure, not in a chapter-end listing.
        chapters = ROOT.parents[1] / 'chapters/pl/mathematical_analysis_ii'
        cases = (
            ('29-calka-lebesguea-w-rn.tex', 'ma2:fig:lebesgue-cube-layer',
             'am2_26_layers.html'),
            ('34-miara-hausdorffa-i-calkowanie.tex', 'ma2:fig:lebesgue-hausdorff-tilted',
             'am2_26_gram.html'),
            ('35-krzywe-dlugosc-i-prostowalnosc.tex', 'ma2:fig:curve-oscillation-threshold',
             'am2_29_oscillations.html'),
            ('35-krzywe-dlugosc-i-prostowalnosc.tex', 'ma2:fig:curve-cantor-approximations',
             'am2_29_cantor.html'),
        )
        for filename, label, identifier in cases:
            with self.subTest(identifier=identifier):
                source = (chapters / filename).read_text(encoding='utf-8')
                figure_end = source.index(r'\end{figure}', source.index(r'\label{' + label + '}'))
                following = source[figure_end + len(r'\end{figure}'):]
                listing = re.search(r'\\begin\{lstlisting\}[^\\]*?(.*?)\\end\{lstlisting\}',
                                    following, re.S)
                self.assertIsNotNone(listing)
                between = following[:listing.start()]
                self.assertNotRegex(between, r'\\(?:section|subsection|begin)\{')
                exports = re.findall(r'fig\.write_html\("([^"]+)"', listing.group(1))
                self.assertEqual(exports, [identifier])

    def test_recovered_alg_figures_use_canonical_reader_anchors(self):
        repository = ROOT.parents[1]
        preview = (repository / 'application/frontend/preview.js').read_text(encoding='utf-8')
        local = preview.split('const ATLAS_LOCAL_PLOT_ANCHORS=Object.freeze({', 1)[1]
        local = local.split('\n});', 1)[0]
        chapters = repository / 'chapters/pl/algebraic_geometry'
        names = {
            'ALG-01': ['ag_01_przeciecia.html'],
            'ALG-02': ['ag_02_domkniecie.html', 'ag_03_bezout.html'],
            'ALG-03': ['ag_01_stozek_styczny.html', 'ag_02_normalizacja.html'],
            'ALG-04': ['ag_surface_degeneration.html'],
            'ALG-05': ['ag_01_rozdmuchanie.html', 'ag_02_wezel.html',
                       'ag_03_ostrze.html', 'ag_03_powierzchnia_osobliwa.html'],
        }
        for owner, figures in names.items():
            chapter = next(chapters.glob(owner[-2:] + '-*.tex')).read_text(encoding='utf-8')
            registrations = next(line for line in local.splitlines() if f'"{owner}":' in line)
            for figure in figures:
                with self.subTest(owner=owner, figure=figure):
                    label = re.search(rf'"{re.escape(figure)}"\s*:\s*"([^"]+)"', registrations)
                    self.assertIsNotNone(label)
                    self.assertEqual(chapter.count(r'\label{' + label[1] + '}'), 1)
        self.assertNotRegex(local, r'"AG-0[1-5]"\s*:')

    def test_module_count_is_dynamic(self):
        source = (ROOT / 'browser_e2e.py').read_text(encoding='utf-8')
        ast.parse(source)
        self.assertIn("re.compile(r'^\\d+ rozdziałów$')", source)
        self.assertNotIn("233 rozdziałów", source)

if __name__ == '__main__':
    unittest.main()
