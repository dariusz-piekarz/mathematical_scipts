"""Check the rectangular cut locus against independent lattice minimization."""
from pathlib import Path
import subprocess
import unittest


PLOT = (Path(__file__).resolve().parents[1] / 'frontend' / 'plots'
        / 'dg_13_flat_torus_cut_locus.html')


class FlatTorusTest(unittest.TestCase):
    def test_all_grid_points_and_identified_edge_representatives(self):
        html = PLOT.read_text(encoding='utf-8')
        function = html.split('  function closestLifts', 1)[1].split('  function draw', 1)[0]
        subprocess.run(['node', '-e', 'function closestLifts' + function + """
const assert = require('node:assert/strict');
const key = (a, b) => [a, b].join(',');
const lifts = (u, v) => closestLifts(u / 20, v / 20).map(
  ([a, b]) => key(Math.round(a * 20), Math.round(b * 20))
).sort();
// Work in integer units of 1/20. Beyond these translates, at least one
// coordinate has larger absolute value than in the centered rectangle.
for (let u = -40; u <= 40; u++) {
  for (let v = -30; v <= 30; v++) {
    let squaredDistance = Infinity, expected = [];
    for (let m = -2; m <= 2; m++) {
      for (let n = -2; n <= 2; n++) {
        const a = u + 80 * m, b = v + 60 * n, d = a * a + b * b;
        if (d < squaredDistance) { squaredDistance = d; expected = []; }
        if (d === squaredDistance) expected.push(key(a, b));
      }
    }
    assert.deepEqual(lifts(u, v), expected.sort(), key(u, v));
    if (u === 40) assert.deepEqual(lifts(u, v), lifts(-u, v));
    if (v === 30) assert.deepEqual(lifts(u, v), lifts(u, -v));
  }
}
"""], check=True)


if __name__ == '__main__':
    unittest.main()
