"""RP4-31 compares fixed and repeated tests on common null trajectories."""
import json
import math
import pathlib
import shutil
import subprocess
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]


class TestRP4ABPeeking(unittest.TestCase):
    @unittest.skipUnless(shutil.which("node"), "Node.js unavailable")
    def test_paired_counts_and_gaussian_transition_reference(self):
        script = r"""
const assert=require("node:assert/strict");
require(process.argv[1]);
const f=globalThis.atlasRPFigures["rp4_31_ab_peeking.html"]();
const options=f.controls[0].options.map(x=>x.value);
assert.deepEqual(options,[1,2,4,8,16]);
const stats=options.map(k=>{
 const r=f.compute([k]),m=r.layoutPatch.meta;
 assert.equal(r.data[0].y[0],r.data[0].y[1]);
 assert.equal(r.data[0].y[0]+r.data[1].y[1],m.peek/m.n);
 assert.equal(r.data[1].y[0],0);
 assert.equal(r.layoutPatch.shapes[0].y0,m.alpha);
 assert.equal(m.batches,16);
 return m;
});
assert.deepEqual(stats.map(m=>m.end),Array(5).fill(1581));
assert.deepEqual(stats.map(m=>m.peek),[1581,2664,4049,5666,7499]);
console.log(JSON.stringify(stats));
"""
        r = subprocess.run(
            ["node", "-e", script, str(ROOT / "application/frontend/plots/rp-figures.js")],
            check=True, capture_output=True, text=True,
        )
        stats = {m["looks"]: m for m in json.loads(r.stdout)}
        # For equally spaced normal looks Z_j | Z_{j-1}=u is
        # N(sqrt((j-1)/j)*u, 1/j). Integrate the surviving density in the strip.
        # This is independent of seed, simulation scheme and sample size.
        c = 1.959963984540054
        intervals = 400
        step = 2*c / intervals
        grid = [-c + i*step for i in range(intervals+1)]
        weights = [step/2] + [step]*(intervals-1) + [step/2]
        norm = 1 / math.sqrt(2*math.pi)
        density = [norm * math.exp(-v*v/2) for v in grid]
        for j in range(1, 17):
            if j > 1:
                rho = math.sqrt((j-1)/j)
                means = [rho*u for u in grid]
                mass = [w*f*norm*math.sqrt(j) for w,f in zip(weights,density)]
                density = [math.fsum(p*math.exp(-j*(v-m)**2/2)
                                     for p,m in zip(mass,means)) for v in grid]
            if j in stats:
                m = stats[j]
                expected = 1 - math.fsum(w*p for w,p in zip(weights,density))
                if j == 1:
                    self.assertAlmostEqual(expected, .05, delta=5e-6)
                    self.assertEqual(m["peek"], m["end"])
                sigma = math.sqrt(expected*(1-expected)/m["n"])
                self.assertAlmostEqual(m["peek"]/m["n"], expected, delta=5*sigma+5e-5)
                self.assertEqual(m["excess"], m["peek"] - m["end"])
