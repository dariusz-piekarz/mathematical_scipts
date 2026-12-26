"""Exact conditional bootstrap and binomial interval inversion in RP4-25."""
from pathlib import Path
import shutil
import subprocess
import unittest

FRONTEND = Path(__file__).resolve().parents[1] / "frontend"


@unittest.skipUnless(shutil.which("node"), "Node.js unavailable")
class TestBootstrapZero(unittest.TestCase):
    def test_exact_discrete_quantiles_and_interval_boundaries(self):
        script = r"""
const assert = require("node:assert/strict");
const fs = require("node:fs");
const vm = require("node:vm");
const root=process.argv[1];
const context=vm.createContext({});
vm.runInContext(fs.readFileSync(root+"/plots/rp-figures.js","utf8"),context);
const f=context.atlasRPFigures["rp4_25_bootstrap_zero.html"]();
const close=(a,b)=>assert(Math.abs(a-b)<2e-12,a+" vs "+b);
function coeff(n,k){
    let c=1n;
    for(let i=1;i<=k;i++)c=c*BigInt(n-i+1)/BigInt(i);
    return c;
}
function direct(n,p,k){return Number(coeff(n,k))*p**k*(1-p)**(n-k);}
for(const n of [20,40,80,120])for(let s=0;s<=10;s++){
    const {data,layoutPatch}=f.compute([n,s]), m=layoutPatch.meta;
    const den=BigInt(n)**BigInt(n);
    let sum=0n,q1,q2;
    for(let k=0;k<=n;k++){
        const w=coeff(n,k)*BigInt(s)**BigInt(k)*BigInt(n-s)**BigInt(n-k);
        close(data[0].y[k],Number(w)/Number(den));
        close(data[0].x[k],k/n);
        sum+=w;
        if(q1===undefined&&sum*40n>=den)q1=k/n;
        if(q2===undefined&&sum*40n>=39n*den)q2=k/n;
    }
    assert.equal(sum,den);
    close(m.percent[0],q1);close(m.percent[1],q2);
    close(m.basic[0],2*s/n-q2);close(m.basic[1],2*s/n-q1);
    let tailU=0,tailL=0;
    for(let i=0;i<=s;i++)tailU+=direct(n,m.exact[1],i);
    for(let i=s;i<=n;i++)tailL+=direct(n,m.exact[0],i);
    close(tailU,.025);
    if(s===0){
        close(m.exact[0],0);
        close(m.exact[1],1-.025**(1/n));
        assert.equal(data[0].y[0],1);
        assert.equal(data[1].x.length,1);
        assert.equal(data[2].x.length,1);
        assert.equal(data[1].x[0],0);
        assert.equal(data[2].x[0],0);
    }else close(tailL,.025);
    assert.deepEqual(JSON.parse(JSON.stringify(layoutPatch.xaxis.range)),JSON.parse(JSON.stringify(layoutPatch.xaxis2.range)));
}
const src=fs.readFileSync(root+"/preview.js","utf8");
assert.match(src, /"P4-25":\{"rp4_25_bootstrap_zero\.html":"ex:bootstrap-zero"\}/);
"""
        subprocess.run(["node", "-e", script, str(FRONTEND)], check=True)
