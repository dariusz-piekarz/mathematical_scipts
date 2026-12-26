"""Numerical checks for the RP3-02 Reader figure."""
from pathlib import Path
import shutil
import subprocess
import unittest

FRONTEND = Path(__file__).resolve().parents[1] / "frontend"


@unittest.skipUnless(shutil.which("node"), "Node.js unavailable")
class TestItoLeftSums(unittest.TestCase):
    def test_left_endpoint_weights_and_numerical_reference(self):
        script = r"""
const assert = require("node:assert/strict");
const fs = require("node:fs");
const vm = require("node:vm");
const root = process.argv[1];
const context = vm.createContext({});
vm.runInContext(fs.readFileSync(root + "/plots/rp-figures.js", "utf8"), context);
const factories = context.atlasRPFigures;
const figure = factories["rp3_02_ito_left_sums.html"]();
const referenceInput = factories["rp3_03_ito_quadratic_variation.html"]().compute([0,1,16]).data[0];
const w = referenceInput.y, N = w.length - 1;
const ref = w.map((x,j)=>[x,j]).reduce((acc,[x,j])=>{
    if(j) acc.integral += (w[j-1]/2) + x/2;
    acc.y.push(x**3/3-acc.integral/N);
    return acc;
},{integral:0,y:[]}).y;
const preview = fs.readFileSync(root + "/preview.js", "utf8");
assert.match(preview, /"P3-02":\{"rp3_02_ito_left_sums\.html":"lem:step-approx-ito"\}/);
const close = (x,y)=>assert(Math.abs(x-y)<1e-10,x+" vs "+y);
assert.deepEqual(Array.from(figure.controls[0].options, x=>x.value),Array.from({length:11},(_,i)=>2**(i+2)));
for(const {value:n} of figure.controls[0].options){
    const [integrand,step,integral,reference]=figure.compute([n]).data;
    assert.equal(step.line.shape,"hv");
    assert.equal(step.x.length,n+1);
    const stride=N/n;
    let c=0;
    for(let k=0;k<=n;k++){
        close(step.x[k],k/n);
        close(step.y[k],w[Math.min(k,n-1)*stride]**2);
    }
    for(let i=0;i<=N;i++){
        close(integrand.y[i],w[i]**2);
        close(reference.y[i],ref[i]);
        if(i) c+=w[Math.floor((i-1)/stride)*stride]**2*(w[i]-w[i-1]);
        close(integral.y[i],c);
    }
}
"""
        subprocess.run(["node", "-e", script, str(FRONTEND)], check=True)
