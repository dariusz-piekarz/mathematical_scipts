"""Finite-sample binomial coverage in the RP4-11 interactive figure."""
from pathlib import Path
import shutil
import subprocess
import unittest

FRONTEND = Path(__file__).resolve().parents[1] / "frontend"


@unittest.skipUnless(shutil.which("node"), "Node.js unavailable")
class TestBinomialCoverage(unittest.TestCase):
    def test_coverage_by_direct_binomial_events(self):
        script = r"""
const assert = require("node:assert/strict");
const fs = require("node:fs");
const vm = require("node:vm");
const root = process.argv[1];
const context = vm.createContext({});
vm.runInContext(fs.readFileSync(root + "/plots/rp-figures.js", "utf8"), context);
const f=context.atlasRPFigures["rp4_11_binomial_coverage.html"]();
const close=(a,b)=>assert(Math.abs(a-b)<3e-12,a+" vs "+b);
function expected(n,p){
    const pmf=[];
    let c=1;
    for(let k=0;k<=n;k++){
        pmf.push(c*p**k*(1-p)**(n-k));
        c*= (n-k)/(k+1);
    }
    const z=1.959963984540054, res=[0,0,0];
    for(let k=0;k<=n;k++){
        const phat=k/n, delta=p-phat;
        if(Math.abs(delta)<=z*Math.sqrt(phat*(1-phat)/n)+1e-14)res[0]+=pmf[k];
        if(n*delta**2<=z*z*p*(1-p)+1e-14)res[1]+=pmf[k];
        const high=pmf.slice(k).reduce((x,y)=>x+y,0);
        const low=pmf.slice(0,k+1).reduce((x,y)=>x+y,0);
        if(high>=.025-1e-13&&low>=.025-1e-13)res[2]+=pmf[k];
    }
    return res;
}
for(const {value:n} of f.controls[0].options){
    const fixed=f.compute([n,.05]).data;
    for(const p of [0,1e-10,.001,.005,.015,.05,.97,1-1e-10,1,...Array.from({length:199},(_,i)=>(i+1)/200)]){
        const {data}=f.compute([n,p]);
        const exp=expected(n,p);
        for(let j=0;j<3;j++){
            assert.strictEqual(data[j].x,fixed[j].x);
            assert.equal(data[j+4].x[0],p);
            close(data[j+4].y[0],exp[j]);
        }
        assert(data[6].y[0]>=.95-2e-12);
    }
    for(let j=0;j<3;j++){
        const {x,y}=fixed[j];
        assert.equal(fixed[j].connectgaps,false);
        assert.equal(x[0],0);
        assert(x.includes(null)&&x.at(-1)===null&&x.at(-2)===1);
        let start=0;
        for(let i=0;i<x.length;i++){
            if(x[i]!==null) continue;
            const middle=Math.floor((start+i-1)/2);
            assert(x[start]<x[middle]&&x[middle]<x[i-1]);
            assert(y[i]===null);
            close(y[middle],expected(n,x[middle])[j]);
            start=i+1;
        }
    }
}
const atZero=f.compute([10,0]).data;
assert.equal(atZero[4].y[0],1);
assert(atZero[0].y[0]<1e-12);
assert(f.compute([10,.05]).data[4].y[0]<.5);
const source=fs.readFileSync(root + "/preview.js", "utf8");
assert.match(source, /"P4-11":\{"rp4_11_binomial_coverage\.html":"thm:clopper-pearson"\}/);
"""
        subprocess.run(["node", "-e", script, str(FRONTEND)], check=True)
