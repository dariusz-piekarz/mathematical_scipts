"""Numerical spot and grid checks for the two RP3-06 schemes."""
from pathlib import Path
import shutil
import subprocess
import unittest

FRONTEND = Path(__file__).resolve().parents[1] / "frontend"


@unittest.skipUnless(shutil.which("node"), "Node.js unavailable")
class TestMilsteinComparison(unittest.TestCase):
    def test_same_sample_exact_solution_and_both_recurrences(self):
        script = r"""
const assert = require("node:assert/strict");
const fs = require("node:fs");
const vm = require("node:vm");
const root = process.argv[1];
const context = vm.createContext({});
vm.runInContext(fs.readFileSync(root + "/plots/rp-figures.js", "utf8"), context);
const factories=context.atlasRPFigures;
const figure=factories["rp3_euler_maruyama.html"]();
const W=factories["rp3_03_ito_quadratic_variation.html"]().compute([0,1,16]).data[0].y;
const close=(a,b)=>assert(Math.abs(a-b)<1e-10*Math.max(1,Math.abs(b)),a+" vs "+b);
assert.equal(figure.controls[2].options.length,11);
assert.equal(figure.layout.yaxis2.range,undefined);
for(const mu of [-1,0,.5,1])
for(const sigma of [0,.5,.8,1.5])
for(const {value:level} of figure.controls[2].options){
    const [ref,em,errEM,mi,errMI]=figure.compute([mu,sigma,level]).data;
    const n=2**level,h=1/n,stride=4096/n;
    assert.equal(em.x.length,n+1);
    assert.deepEqual(em.x,mi.x);
    assert.deepEqual(ref.y,figure.compute([mu,sigma,2]).data[0].y);
    let u=1,v=1;
    for(let i=0;i<=n;i++){
        const calc=Math.exp((mu-sigma*sigma/2)*i*h+sigma*W[i*stride]);
        if(i>0){
            const dW=W[i*stride]-W[(i-1)*stride];
            u+=u*mu*h+u*sigma*dW;
            v+=v*mu*h+v*sigma*dW+v*sigma**2*(dW*dW-h)/2;
        }
        close(ref.y[i*stride],calc);
        close(em.y[i],u);
        close(mi.y[i],v);
        close(errEM.y[i],Math.abs(calc-u));
        close(errMI.y[i],Math.abs(calc-v));
    }
    if(sigma===0){assert.deepEqual(em.y,mi.y);assert.deepEqual(errEM.y,errMI.y);}
}
"""
        subprocess.run(["node", "-e", script, str(FRONTEND)], check=True)
