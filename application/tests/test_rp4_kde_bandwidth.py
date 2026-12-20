"""RP4-26 KDE keeps the same sample while varying only the bandwidth."""
import json
import math
import pathlib
import shutil
import subprocess
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]


class TestRP4KDEBandwidth(unittest.TestCase):
    @unittest.skipUnless(shutil.which("node"), "Node.js unavailable")
    def test_gaussian_reference_traces_and_fixed_sample(self):
        script = r"""
require(process.argv[1]);
const f=globalThis.atlasRPFigures["rp4_26_kde_bandwidth.html"]();
const [c]=f.controls, {x,y:truth}=f.compute([c.value]).data[0];
const cases=Array.from({length:Math.round((c.max-c.min)/c.step)+1},(_,i)=>{
 const h=Number((c.min+i*c.step).toFixed(2)), r=f.compute([h]);
 return {h, y:r.data[1].y, sample:r.data[2].x, truth:r.data[0].y, n:r.layoutPatch.meta.n};
});
console.log(JSON.stringify({x, truth, cases, ymax:f.layout.yaxis.range[1]}));
"""
        r = subprocess.run(
            ["node", "-e", script, str(ROOT / "application/frontend/plots/rp-figures.js")],
            check=True, capture_output=True, text=True,
        )
        result = json.loads(r.stdout)
        grid, truth, cases = (result[k] for k in ("x", "truth", "cases"))
        self.assertEqual(len(cases), 49)
        seed = 2026

        def uniform():
            nonlocal seed
            seed = (1664525 * seed + 1013904223) % 2**32
            return (seed + .5) / 2**32

        sample = sorted(
            (-1.6 if uniform() < .5 else 1.6)
            + .52 * math.sqrt(-2 * math.log(uniform())) * math.cos(2 * math.pi * uniform())
            for _ in range(64)
        )
        root = math.sqrt(2 * math.pi)
        self.assertEqual((len(grid), grid[0], grid[-1]), (661, -6.6, 6.6))
        for t, f in zip(grid, truth):
            ref = (math.exp(-((t - 1.6) / .52)**2 / 2)
                   + math.exp(-((t + 1.6) / .52)**2 / 2)) / (2 * .52 * root)
            self.assertAlmostEqual(ref, f, delta=3e-15)
        for case in cases:
            h, values = case["h"], case["y"]
            self.assertEqual(case["sample"], cases[0]["sample"])
            self.assertEqual(case["truth"], truth)
            self.assertEqual(case["n"], len(sample))
            self.assertLess(max(values), result["ymax"])
            for a, b in zip(case["sample"], sample):
                self.assertAlmostEqual(a, b, delta=3e-15)
            for x, estimate in zip(grid, values):
                check = math.fsum(math.exp(-((x - v) / h)**2 / 2) for v in sample)
                self.assertAlmostEqual(estimate, check / (len(sample) * h * root), delta=6e-15)
                self.assertGreaterEqual(estimate, 0)
            visible_mass = math.fsum(
                (math.erf((grid[-1] - v) / (h * math.sqrt(2)))
                 - math.erf((grid[0] - v) / (h * math.sqrt(2)))) / 2 for v in sample
            ) / len(sample)
            trapezoid = (math.fsum(values[1:-1]) + (values[0] + values[-1]) / 2) * .02
            self.assertAlmostEqual(visible_mass, trapezoid, delta=2e-6)

        def peaks(y):
            return sum(a < b > c for a, b, c in zip(y, y[1:], y[2:]))

        self.assertEqual(peaks(truth), 2)
        self.assertEqual([peaks(cases[j]["y"]) for j in (0, 7, 48)], [8, 2, 1])
