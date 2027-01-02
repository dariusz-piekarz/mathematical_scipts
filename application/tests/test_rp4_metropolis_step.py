"""Reproduce the numerical trajectory and empirical ACF in RP4-24."""
from pathlib import Path
import shutil
import subprocess
import unittest

FRONTEND = Path(__file__).resolve().parents[1] / "frontend"


@unittest.skipUnless(shutil.which("node"), "Node.js unavailable")
class TestMetropolisStep(unittest.TestCase):
    def test_symmetric_random_walk_and_acf(self):
        script = r"""
const assert = require("node:assert/strict");
const fs = require("node:fs");
const vm = require("node:vm");
const root=process.argv[1];
const context=vm.createContext({});
vm.runInContext(fs.readFileSync(root+"/plots/rp-figures.js","utf8"),context);
const figure=context.atlasRPFigures["rp4_24_metropolis_step.html"]();
const close=(a,b)=>assert(Math.abs(a-b)<5e-12,a+" vs "+b);
let seed=246813579n;
const U=()=>{seed=(1664525n*seed+1013904223n)%(2n**32n);return (Number(seed)+.5)/2**32;};
const Z=()=>Math.sqrt(-2*Math.log(U()))*Math.cos(2*Math.PI*U());
const start=Z(), N=2048;
const stats=[];
const samples=Array.from({length:N},()=>[Z(),U()]);
assert.equal(figure.controls.length,1);
for(const [i,s] of [.05,.1,.25,.5,1,1.5,2.4,4,8,12].entries()){
    const out=figure.compute([i]), [path,acf]=out.data,meta=out.layoutPatch.meta;
    assert.equal(meta.scale,s);
    assert.equal(meta.N,N);
    assert.equal(path.y.length,N+1);
    let count=0,x=start;
    close(path.y[0],x);
    samples.forEach(([z,u],j)=>{
        const proposed=x+s*z;
        const probability=Math.min(1,Math.exp(-(proposed**2-x**2)/2));
        if(u<=probability){count++;x=proposed;}
        close(path.y[j+1],x);
    });
    assert.equal(meta.count,count);
    assert.equal(meta.acceptance,count/N);
    const mean=path.y.reduce((a,b)=>a+b,0)/path.y.length;
    const c=path.y.map(v=>v-mean);
    const den=c.reduce((a,b)=>a+b**2,0);
    for(const [h,rho] of acf.y.entries())close(rho,c.slice(h).reduce((a,b,j)=>a+b*c[j],0)/den);
    close(acf.y[0],1);
    stats.push([meta.acceptance,acf.y[1]]);
}
assert(stats[0][0]>.95&&stats[0][1]>.95);
assert(stats[6][1]<stats[0][1]);
assert(stats[9][0]<stats[6][0]);
const src=fs.readFileSync(root+"/preview.js","utf8");
assert.match(src, /"P4-24":\{"rp4_24_metropolis_step\.html":\{"environmentLine":/);
"""
        subprocess.run(["node", "-e", script, str(FRONTEND)], check=True)
