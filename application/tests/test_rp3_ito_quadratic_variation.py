"""Numerical identities for the RP3-03 Reader figure."""
from pathlib import Path
import shutil
import subprocess
import unittest

FRONTEND = Path(__file__).resolve().parents[1] / "frontend"


@unittest.skipUnless(shutil.which("node"), "Node.js unavailable")
class TestItoQuadraticVariation(unittest.TestCase):
    def test_exact_finite_partition_formulas_and_fixed_brownian_sample(self):
        script = r"""
const assert = require("node:assert/strict");
const fs = require("node:fs");
const vm = require("node:vm");
const root = process.argv[1];
const context = vm.createContext({});
vm.runInContext(fs.readFileSync(root + "/plots/rp-figures.js", "utf8"), context);
const name = "rp3_03_ito_quadratic_variation.html";
const figure = context.atlasRPFigures[name]();
const preview = fs.readFileSync(root + "/preview.js", "utf8");
assert.match(preview, /"P3-03":\{"rp3_03_ito_quadratic_variation\.html":"lem:ito-qv"\}/);
const brownian = figure.compute([0, 1, 16]).data[0].y;
const close = (x, y) => assert(Math.abs(x - y) < 1e-10, x + " vs " + y);
assert.deepEqual(Array.from(figure.controls[2].options, x => x.value),
                 Array.from({length: 11}, (_, i) => 2 ** (i + 2)));
for (const {value: n} of figure.controls[2].options)
for (const mu of [-2, 0, 1.25, 2])
for (const sigma of [0, 0.75, 1, 2]) {
    const [path, qv, centered, limit] = figure.compute([mu, sigma, n]).data;
    assert.equal(path.x.length, 4097);
    assert.equal(qv.x.length, n + 1);
    assert.equal(qv.line.shape, "hv");
    assert.equal(centered.visible, mu !== 0);
    close(limit.y[1], sigma * sigma);
    const stride = 4096 / n;
    let direct = 0, directCentered = 0;
    for (let j = 0; j <= n; j++) {
        const k = j * stride, t = j / n;
        close(path.y[k], mu * t + sigma * brownian[k]);
        close(qv.x[j], t);
        if (j) {
            direct += (path.y[k] - path.y[k-stride]) ** 2;
            directCentered += (sigma * (brownian[k] - brownian[k-stride])) ** 2;
        }
        close(qv.y[j], direct);
        close(centered.y[j], directCentered);
        close(qv.y[j] - centered.y[j],
              (mu * mu * t + 2 * mu * sigma * brownian[k]) / n);
    }
}
"""
        subprocess.run(["node", "-e", script, str(FRONTEND)], check=True)
