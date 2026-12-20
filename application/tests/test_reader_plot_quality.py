"""Regression tests for three targeted Reader illustration fixes."""
from pathlib import Path
import shutil
import subprocess
import unittest

PLOTS = Path(__file__).resolve().parents[1] / "frontend" / "plots"


@unittest.skipUnless(shutil.which("node"), "Node.js unavailable")
class TestReaderPlotQuality(unittest.TestCase):
    def test_control_relevance_and_signed_period_contributions(self):
        script = r"""
const assert=require("node:assert/strict");
const fs=require("node:fs");
const vm=require("node:vm");
const ctx=vm.createContext({});
const dir=process.argv[1];
for(const file of ["rp","alg","at"]) vm.runInContext(fs.readFileSync(dir+"/"+file+"-figures.js","utf8"),ctx);
const conv=ctx.atlasRPFigures["rp1_07_convergence.html"]();
assert(conv.controls[1].enabledWhen([0,5]));
assert(conv.controls[1].enabledWhen([1,5]));
assert(!conv.controls[1].enabledWhen([2,5]));
assert.equal(conv.compute([0,5]).data[0].x[1],1/5);
assert.equal(conv.compute([1,25]).data[0].y[0],5);
const svd=ctx.atlasALGFigures["alg_15_svd.html"]();
const close=(x,y)=>assert(Math.abs(x-y)<1e-12,x+" vs "+y);
for(let s=0;s<4;s++){
    const v=[35,25,1,s],out=svd.compute(v);
    assert.equal(svd.controls[0].enabledWhen(v),s===3);
    assert.equal(svd.controls[2].enabledWhen(v),s>=2);
    assert.equal(out.data[4].visible,s>=1);
}
const e=svd.compute([35,90,1,3]).data;
close(e[4].x[1],0);close(e[4].y[1],1);
close(Math.hypot(e[2].x[1],e[2].y[1]),2);
close(Math.hypot(e[3].x[1],e[3].y[1]),1);
const torus=ctx.atlasATFigures["at_09_periods.html"]();
for(const a of [-2,-1,0,1,2])for(const b of [-2,-1,0,1,2])
for(const m of [-3,0,2])for(const n of [-2,0,3]){
    const {data,title}=torus.compute([a,b,m,n]);
    const bars=data[4].y;
    close(bars[0],2*Math.PI*a*m);
    close(bars[1],2*Math.PI*b*n);
    close(bars[2],bars[0]+bars[1]);
    assert(title.endsWith(bars[2].toFixed(2)));
    assert.equal(data[3].type,"scatter3d");
}
"""
        subprocess.run(["node", "-e", script, str(PLOTS)], check=True)
