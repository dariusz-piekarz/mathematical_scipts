import pathlib
import shutil
import subprocess
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
FRONTEND = ROOT / "application" / "frontend"
FIGURES = {
    25: ("vanishing_cycle", "root_monodromy"),
    26: ("legendre_periods", "legendre_monodromy"),
    27: ("punctured_disk", "compact_support"),
    28: ("blowup_directions", "blowup_intersection"),
    29: ("inverse_limit", "suspension"),
    30: ("tubular_neighborhood", "transversality"),
}

class TestATInteractiveFigures(unittest.TestCase):
    def test_registration(self):
        registry = (FRONTEND / "preview.js").read_text(encoding="utf-8")
        plots = (FRONTEND / "plots" / "at-figures.js").read_text(encoding="utf-8")
        for chapter, suffixes in FIGURES.items():
            for suffix in suffixes:
                name = f"at_{chapter}_{suffix}.html"
                with self.subTest(name=name):
                    self.assertIn(name, registry)
                    self.assertIn(f'"{name}":', plots)

    @unittest.skipUnless(shutil.which("node"), "Node.js unavailable")
    def test_compute_at_control_extremes(self):
        script = r"""
const assert = require('node:assert/strict');
require(process.argv[1]);
const figures = globalThis.atlasATFigures;
function check(value) {
  if (typeof value === 'number') assert(Number.isFinite(value));
  else if (value && typeof value === 'object')
    Object.values(value).forEach(check);
}
for (const name of Object.keys(figures).filter(n => /^at_(25|26|27|28|29|30)_/.test(n))) {
  const fig = figures[name]();
  const controls = fig.controls;
  const defaults = controls.map(c => c.value);
  const cases = [defaults, controls.map(c => c.min), controls.map(c => c.max)];
  controls.forEach((c,i) => {
    for (const v of [c.min,c.max]) {
      const args = defaults.slice(); args[i] = v; cases.push(args);
    }
  });
  for (const args of cases) {
    const result = fig.compute(args);
    assert(Array.isArray(result.data) && result.data.length, name);
    check(result.data);
  }
}
"""
        subprocess.run(["node", "-e", script, str(FRONTEND / "plots" / "at-figures.js")],
                       check=True, capture_output=True, text=True)

if __name__ == "__main__":
    unittest.main()
