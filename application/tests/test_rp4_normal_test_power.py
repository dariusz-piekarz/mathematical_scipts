"""Numerical and geometric checks for the exact Gaussian test in RP4-09."""
import json
from pathlib import Path
import math
import shutil
from statistics import NormalDist
import subprocess
import unittest

FRONTEND = Path(__file__).resolve().parents[1] / "frontend"


@unittest.skipUnless(shutil.which("node"), "Node.js unavailable")
class TestNormalTestPower(unittest.TestCase):
    def test_tail_probabilities_and_rejection_regions(self):
        script = r"""
const assert = require("node:assert/strict");
const fs = require("node:fs");
const vm = require("node:vm");
const root = process.argv[1];
const context = vm.createContext({});
vm.runInContext(fs.readFileSync(root + "/plots/rp-figures.js", "utf8"), context);
const f=context.atlasRPFigures["rp4_09_normal_test_power.html"]();
const records=[];
for(const {value:n} of f.controls[1].options)
for(const {value:alpha} of f.controls[2].options)
for(let i=0;i<=20;i++){
    const effect=i/20;
    const {layoutPatch,data}=f.compute([effect,n,alpha]);
    const threshold=layoutPatch.shapes[0].x0;
    assert.equal(layoutPatch.shapes[0].x1,threshold);
    assert.equal(data[0].x[0],threshold);
    assert.equal(data[1].x.at(-1),threshold);
    assert(data[0].x.every(x=>x>=threshold));
    assert(data[1].x.every(x=>x<=threshold));
    assert.equal(data[0].fill,"tozeroy");
    assert.equal(data[1].fill,"tozeroy");
    const q=data[3].x[103];
    assert(Math.abs(data[3].y[103]-Math.exp(-((q-Math.sqrt(n)*effect)**2)/2)/Math.sqrt(2*Math.PI))<1e-14);
    records.push([effect,n,alpha,threshold,layoutPatch.meta]);
}
const source=fs.readFileSync(root + "/preview.js", "utf8");
assert.match(source, /"P4-09":\{"rp4_09_normal_test_power\.html":"thm:normal-power"\}/);
console.log(JSON.stringify(records));
"""
        proc = subprocess.run(
            ["node", "-e", script, str(FRONTEND)], check=True,
            text=True, capture_output=True,
        )
        records = json.loads(proc.stdout)
        self.assertEqual(len(records), 441)
        powers = {}
        for effect, n, alpha, threshold, vals in records:
            with self.subTest(effect=effect, n=n, alpha=alpha):
                self.assertAlmostEqual(threshold, NormalDist().inv_cdf(1-alpha), places=12)
                z = threshold - math.sqrt(n)*effect
                self.assertAlmostEqual(vals["power"], math.erfc(z/math.sqrt(2))/2, places=8)
                self.assertAlmostEqual(vals["miss"], math.erfc(-z/math.sqrt(2))/2, places=8)
                self.assertAlmostEqual(vals["power"]+vals["miss"], 1.0, places=13)
                if effect == 0:
                    self.assertEqual(vals["power"], alpha)
                powers[effect, n, alpha] = vals["power"]
        self.assertLess(powers[.3, 68, .05], .8)
        self.assertGreaterEqual(powers[.3, 69, .05], .8)
