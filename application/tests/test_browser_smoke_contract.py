"""Prevent browser smoke tests from depending on historical index counts."""
import ast
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parent

class BrowserSmokeContractTests(unittest.TestCase):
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
                r"'(AM2-\d{2})':(?:'([^']+)'|Object\.freeze\(\[([^]]+)\]\))", block):
            self.assertNotIn(owner, actual)
            actual[owner] = [single] if single else re.findall(r"'([^']+)'", group)
        expected = {}
        for chapter in (repository / 'chapters/pl/mathematical_analysis_ii').glob('*.tex'):
            identifiers = re.findall(
                r'^\s*fig\.write_html\("([a-z0-9_]+\.html)",\s*include_plotlyjs=True(?:,\s*post_script=script)?\s*\)\s*$',
                chapter.read_text(encoding='utf-8'), re.M)
            if identifiers:
                expected['AM2-' + chapter.name[:2]] = identifiers
        self.assertTrue(expected)
        # The registry is an allowlist; source order controls display order.
        # Keep exact owners, filenames and multiplicities in this comparison.
        self.assertEqual({key: sorted(value) for key, value in actual.items()},
                         {key: sorted(value) for key, value in expected.items()})

    def test_module_count_is_dynamic(self):
        source = (ROOT / 'browser_e2e.py').read_text(encoding='utf-8')
        ast.parse(source)
        self.assertIn("re.compile(r'^\\d+ rozdziałów$')", source)
        self.assertNotIn("233 rozdziałów", source)

if __name__ == '__main__':
    unittest.main()
