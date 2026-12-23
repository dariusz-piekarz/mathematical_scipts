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

    def test_model_geometries_interactive_formulas(self):
        script = r"""
const fs=require('fs'),vm=require('vm'),assert=require('assert/strict');
const root=process.argv[1];
function load(name,defaults){
 let ids=new Map(Object.entries(defaults).map(([k,v])=>[k,{value:String(v),clientHeight:320,addEventListener(){}}]));
 const ctx=vm.createContext({document:{getElementById(id){if(!ids.has(id))ids.set(id,{clientHeight:320,addEventListener(){}});return ids.get(id)},querySelectorAll(){return[]}},Plotly:{react(){}}});
 let code=fs.readFileSync(root+'/'+name,'utf8').match(/<script>([\s\S]*?)<\/script>/)[1];vm.runInContext(code,ctx);return expr=>vm.runInContext(expr,ctx);
}
let n=0,max=0;function close(a,b,t=1e-10){n++;let e=Math.abs(a-b)/Math.max(1,Math.abs(a),Math.abs(b));max=Math.max(e,max);assert(e<t,[a,b,e].join(','))}
let run=load('gmk_21_antipodal_quotient.html',{theta:48});for(let t=0;t<=360;t++){const s=run('state('+t+')');close(Math.hypot(...s.p),1);close(Math.hypot(...s.q),1);assert(s.rep[2]>=-1e-10);const q=run('state('+(t+180)+')');close(s.d,q.d,1e-8);if(t===90||t===270)assert(s.edge)}
run=load('gmk_33_horocycle_limit.html',{r:.8});for(let i=4;i<=100;i++){let r=i/20,s=run('circleState('+r+')');close(s.cy-s.R,1);close(2*Math.atanh(s.p),r);close(2*Math.atanh(2*s.c),2*r);assert(2*s.c<1)}
run=load('gmk_51_conic_charts.html',{a:.7});for(let i=0;i<=180;i++)for(let j=0;j<10;j++){let a=i/100,[x,y,d]=run('projected('+a+','+(j*.6283185307179586)+')');if(Math.abs(d)<1e-4)continue;close(x*x+y*y,(1+a*x)**2,1e-9)}
run=load('gmk_44_cone_sections.html',{k:.65});for(let i=0;i<=36;i++)for(let e of [-1,1]){let k=i/20,s=run('section('+k+','+e+')');for(let j=0;j<=1200;j+=120){if(s.x[j]===null)continue;let x=s.x[j],y=s.y[j],z=s.z[j];close(x*x+y*y,z*z);close(z,1+k*x);assert(Math.hypot(x,y)<=3+1e-12)}}
assert(n<=6000);console.log('PASS',n,'scalar checks, maximum relative residual',max)
"""
        subprocess.run(["node", "-e", script, str(PLOTS)], check=True)
