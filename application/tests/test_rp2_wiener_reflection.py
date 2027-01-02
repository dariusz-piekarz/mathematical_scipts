"""Numerical checks for the reflection principle illustration in RP2-07."""
from pathlib import Path
import shutil
import subprocess
import unittest

FRONTEND = Path(__file__).resolve().parents[1] / "frontend"


@unittest.skipUnless(shutil.which("node"), "Node.js unavailable")
class TestWienerReflection(unittest.TestCase):
    def test_reflection_fixes_first_hit_and_reverses_later_increments(self):
        script = r"""
const assert = require("node:assert/strict");
const fs = require("node:fs");
const vm = require("node:vm");
const root = process.argv[1];
const context = vm.createContext({});
vm.runInContext(fs.readFileSync(root + "/plots/rp-figures.js", "utf8"), context);
const factories=context.atlasRPFigures;
const figure=factories["rp2_07_wiener_reflection.html"]();
const exitFigure=factories["rp2_12_brownian_exit.html"]();
const raw=figure.compute([2]).data[0];
assert.deepEqual(raw.y,exitFigure.compute([2,2]).data[0].y);
const kinds=new Set();
for (const a of [...Array.from({length:19},(_,i)=>(i+2)/10),raw.y[raw.y.findIndex(x=>x>=1)]]) {
    const [full,barrier,reflected,hit,ends]=figure.compute([a]).data;
    assert.deepEqual(full.y,raw.y);
    assert.deepEqual(full.x,raw.x);
    assert.equal(barrier.y[0],a);
    const k=raw.y.findIndex(x=>x>=a);
    if(k===-1){
        kinds.add("none");
        assert.equal(reflected.x.length,0);
        assert.equal(hit.x.length,0);
        assert.equal(ends.x.length,0);
        continue;
    }
    kinds.add("hit");
    const tau=hit.x[0];
    assert(tau>raw.x[k-1] && tau<=raw.x[k]);
    const q=(tau-raw.x[k-1])/(raw.x[k]-raw.x[k-1]);
    assert(Math.abs((1-q)*raw.y[k-1]+q*raw.y[k]-a)<1e-12);
    assert.equal(hit.y[0],a);
    assert.equal(reflected.x[0],tau);
    assert.equal(reflected.y[0],a);
    assert(reflected.x.slice(1).every((x,i)=>x>reflected.x[i]));
    const i0=tau===raw.x[k]?k+1:k;
    for(let i=i0;i<raw.x.length;i++){
        const j=i-i0+1;
        assert.equal(reflected.x[j],raw.x[i]);
        assert(Math.abs(reflected.y[j]+raw.y[i]-2*a)<1e-12);
        if(i>i0) assert(Math.abs((reflected.y[j]-reflected.y[j-1])+(raw.y[i]-raw.y[i-1]))<1e-12);
    }
    assert.equal(ends.x[0],raw.x.at(-1));
    assert.equal(ends.y[0],raw.y.at(-1));
    assert.equal(ends.y[1],reflected.y.at(-1));
}
assert.deepEqual([...kinds].sort(),["hit","none"]);
const source=fs.readFileSync(root + "/preview.js", "utf8");
assert.match(source, /"P2-07":\{"rp2_07_wiener_reflection\.html":"thm:wiener-reflection"\}/);
assert.match(source, /'P2-07':'rp2_07_wiener\.html'/);
"""
        subprocess.run(["node", "-e", script, str(FRONTEND)], check=True)
