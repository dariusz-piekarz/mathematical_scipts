"""Numerical checks for the beta-binomial update in RP4-18."""
from pathlib import Path
import shutil
import subprocess
import unittest

FRONTEND = Path(__file__).resolve().parents[1] / "frontend"


@unittest.skipUnless(shutil.which("node"), "Node.js unavailable")
class TestBetaBinomial(unittest.TestCase):
    def test_posterior_density_and_predictive_probability(self):
        script = r"""
const assert = require("node:assert/strict");
const fs = require("node:fs");
const vm = require("node:vm");
const root=process.argv[1];
const context=vm.createContext({});
vm.runInContext(fs.readFileSync(root+"/plots/rp-figures.js","utf8"),context);
const figure=context.atlasRPFigures["rp4_18_beta_binomial.html"]();
const close=(a,b)=>assert(Math.abs(a-b)<2e-11*Math.max(1,Math.abs(b)),a+" vs "+b);
const priors=[[1,1],[2,8],[20,80]];
const choose=(n,k)=>{let r=1;for(let i=1;i<=k;i++)r*= (n-i+1)/i;return r;};
for(let preset=0;preset<3;preset++)
for(const s of [0,1,7,50,100])
for(const f of [0,1,20,93,100]){
    const [a,b]=priors[preset],u=a+s,v=b+f,m=10;
    const {layoutPatch,data}=figure.compute([s,f,preset]);
    const [prior,posterior,prediction]=data;
    assert.equal(layoutPatch.meta.aPost,u);
    assert.equal(layoutPatch.meta.bPost,v);
    close(layoutPatch.meta.mean,u/(u+v));
    close(posterior.y[0],u===1?v:0);
    close(posterior.y.at(-1),v===1?u:0);
    const p=posterior.x[400];
    close(posterior.y[400],(u+v-1)*choose(u+v-2,u-1)*p**(u-1)*(1-p)**(v-1));
    if(s+f===0)assert.deepEqual(prior.y,posterior.y);
    let p0=1;
    for(let i=0;i<m;i++)p0*=(v+i)/(u+v+i);
    let mass=0,mean=0,prob=p0;
    for(let j=0;j<=m;j++){
        close(prediction.y[j],prob);
        mass+=prediction.y[j];
        mean+=j*prediction.y[j];
        if(j<m)prob*=((m-j)*(u+j))/((j+1)*(v+m-j-1));
    }
    close(mass,1);
    close(mean/m,u/(u+v));
}
close(figure.compute([7,93,0]).layoutPatch.meta.mean,8/102);
close(figure.compute([7,93,2]).layoutPatch.meta.mean,27/200);
const src=fs.readFileSync(root+"/preview.js","utf8");
assert.match(src, /"P4-18":\{"rp4_18_beta_binomial\.html":\{"environmentLine":/);
"""
        subprocess.run(["node", "-e", script, str(FRONTEND)], check=True)
