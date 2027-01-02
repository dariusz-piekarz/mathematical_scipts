"""Numerical checks for the stopped-path figure in RP2-12."""
from pathlib import Path
import shutil
import subprocess
import unittest

FRONTEND = Path(__file__).resolve().parents[1] / "frontend"


@unittest.skipUnless(shutil.which("node"), "Node.js unavailable")
class TestBrownianExit(unittest.TestCase):
    def test_first_exit_interpolates_then_freezes_and_preserves_input_path(self):
        script = r"""
const assert = require("node:assert/strict");
const fs = require("node:fs");
const vm = require("node:vm");
const root = process.argv[1];
const context = vm.createContext({});
vm.runInContext(fs.readFileSync(root + "/plots/rp-figures.js", "utf8"), context);
const figure = context.atlasRPFigures["rp2_12_brownian_exit.html"]();
const raw = figure.compute([2,2]).data[0];
assert.equal(raw.x[0],0);
assert.equal(raw.x.at(-1),2);
assert.equal(raw.y[0],0);
const outcomes=new Set();
for(let ai=2;ai<=20;ai++)for(let bi=2;bi<=20;bi++){
    const a=ai/10,b=bi/10;
    const [full,lower,upper,stopped,hit]=figure.compute([a,b]).data;
    assert.deepEqual(full.y,raw.y);
    assert.deepEqual(full.x,raw.x);
    assert.equal(lower.y[0],-a);
    assert.equal(upper.y[0],b);
    const k=raw.y.findIndex(x=>x<=-a||x>=b);
    if(k===-1){
        outcomes.add("none");
        assert.equal(hit.x.length,0);
        assert.deepEqual(stopped.y,raw.y);
        assert.deepEqual(stopped.x,raw.x);
        continue;
    }
    const level=raw.y[k]>=b?b:-a, tau=hit.x[0];
    outcomes.add(level===b?"upper":"lower");
    assert.equal(hit.y[0],level);
    assert(tau>raw.x[k-1] && tau<=raw.x[k]);
    const q=(tau-raw.x[k-1])/(raw.x[k]-raw.x[k-1]);
    assert(Math.abs((1-q)*raw.y[k-1]+q*raw.y[k]-level)<1e-12);
    assert.deepEqual(stopped.y.slice(0,k),raw.y.slice(0,k));
    assert.deepEqual(stopped.x.slice(0,k),raw.x.slice(0,k));
    assert(stopped.y.slice(k).every(y=>y===level));
    assert.equal(stopped.x[k],tau);
    assert.equal(stopped.x.at(-1),2);
}
assert.deepEqual([...outcomes].sort(),["lower","none","upper"]);
const source=fs.readFileSync(root + "/preview.js", "utf8");
assert.match(source, /"P2-12":\{"rp2_12_brownian_exit\.html":\{"environmentLine":/);
"""
        subprocess.run(["node", "-e", script, str(FRONTEND)], check=True)
