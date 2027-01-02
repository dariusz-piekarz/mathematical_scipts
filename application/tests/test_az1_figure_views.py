"""AZ I uses the same samples for phase and modulus, with no viewport sliders."""
import pathlib
import shutil
import subprocess
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]

class TestAZ1FigureViews(unittest.TestCase):
    @unittest.skipUnless(shutil.which("node"), "Node.js unavailable")
    def test_figures_and_elementary_values(self):
        script = r"""
const assert = require("node:assert/strict");
require(process.argv[1]);
const figs=globalThis.atlasAZ1Figures;
assert.equal(Object.keys(figs).length,35);
const near=(x,y)=>assert(Math.abs(x-y)<1e-10, x+" != "+y);
function height(trace,x,y) {
  const idx=(k,coords)=>coords.findIndex(v=>Math.abs(k-v)<1e-9);
  return trace.z[idx(y,trace.y)][idx(x,trace.x)];
}
for(const [id,factory] of Object.entries(figs)){
  const {controls,compute}=factory(),values=controls.map(c=>c.value);
  assert(controls.every(c=>Array.isArray(c.options)),id);
  if(!id.includes("_domain")&&!id.includes("az1_03"))assert(!controls.some(c=>c.label==="Funkcja"),id);
  values[0]=0;
  const phase=compute(values).data[0];
  values[0]=1;
  const surface=compute(values).data[0];
  assert.equal(phase.type,"image");
  assert.equal(surface.type,"surface");
  assert.equal(surface.connectgaps,false);
  assert(surface.z.flat().some(Number.isFinite),id);
  assert(surface.z.flat().every(v=>v===null||(Number.isFinite(v)&&v>=0)),id);
  assert.equal(phase.x0,surface.x[0]);
  assert.equal(phase.y0,surface.y.at(-1));
}
const get=id=>figs[id]().compute([1]).data[0];
const ef=get("az1_03_exp_modulus.html");
near(height(ef,1,2),Math.E);
near(height(ef,-1,0),1/Math.E);
const log=get("az1_03_log_modulus.html");
assert.equal(height(log,-1,0),null);
near(height(log,0,1),Math.PI/2);
const power=figs["az1_03_power_modulus.html"]();
near(height(power.compute([1,10]).data[0],1,2),5);
assert.equal(height(power.compute([1,11]).data[0],-1,0),null);
assert.equal(height(power.compute([1,12]).data[0],0,0),null);
near(height(power.compute([1,12]).data[0],1,2),1/Math.sqrt(5));
const t=figs["az1_03_trig_modulus.html"]();
near(height(t.compute([1,1]).data[0],0,1),Math.sinh(1));
near(height(t.compute([1,2]).data[0],0,1),Math.cosh(1));
"""
        subprocess.run(["node", "-e", script, str(ROOT / "application/frontend/plots/az1-figures.js")],
                       check=True, capture_output=True, text=True)

    @unittest.skipUnless(shutil.which("node"), "Node.js unavailable")
    def test_lambert_principal_branch_and_gauss_near_boundary(self):
        script = r"""
const assert = require("node:assert/strict");
require(process.argv[1]);
const figs=globalThis.atlasAZ1Figures;
const run=(id,...state)=>figs[id+".html"]().compute(state).data[0];
function sample(trace,x,y) {
  const i=Math.round((x-trace.x0)/trace.dx), j=Math.round((y-trace.y0)/trace.dy);
  const cell=trace.customdata[j][i];
  return cell.includes(", ")?cell.split(", ").map(Number):null;
}
const rel=(x,y,tol)=>assert(Math.abs(x-y)<=tol*Math.max(1,Math.abs(y)),x+" != "+y);
const w=run("az1_50_lambert0",0);
for(const [x,expected] of [
  [-1/3,-0.619061286735945],
  [0,0],[13/15,0.516867629465638],[14/15,0.542526139616493],
  [1,0.567143290409784],[16/15,0.590806034833580]
]){
  const actual=sample(w,x,0);
  assert(actual,"W0 unexpectedly masked on the real axis");
  rel(actual[0],expected,6e-6);
  assert.equal(actual[1],0);
}
assert.equal(sample(w,-.4,0),null);
const h=run("az1_50_lambert0",1);
rel(h.z[75][90],0.567143290409784,1e-13);
assert.equal(h.z[75][69],null);
for(let j=0;j<w.customdata.length;j++)for(let i=0;i<w.customdata[j].length;i++){
  const x=w.x0+i*w.dx,y=w.y0+j*w.dy;
  const actual=sample(w,x,y);
  if(Math.abs(y)<1e-12&&x<=-1/Math.E){assert.equal(actual,null);continue;}
  assert(actual,"W0 unexpectedly masked at "+x+","+y);
  const [u,v]=actual;
  // Independently check the inverse relation and branch using the display precision.
  assert(Math.abs(v)<Math.PI);
  const branchFloor=Math.abs(v)<1e-12?-1:-v/Math.tan(v);
  assert(u>branchFloor-3e-4);
  rel(Math.exp(u)*(u*Math.cos(v)-v*Math.sin(v)),x,.001);
  rel(Math.exp(u)*(u*Math.sin(v)+v*Math.cos(v)),y,.001);
}
const g=figs["az1_50_gauss.html"]();
const parameter=g.controls[1].options.map(x=>x.value);
assert.deepEqual(parameter,[1,2,3,4,5]);
const edge=74/75;
for(const a of parameter){
  const p=g.compute([0,a]).data[0];
  assert.deepEqual(sample(p,0,0),[1,0]);
  assert.equal(sample(p,1,0),null);
  for(const z of [-edge,-.2,0.2,edge]){
    const ref=a===1?-Math.log1p(-z)/z:((1-z)**(1-a)-1)/((a-1)*z);
    const actual=sample(p,z,0);
    rel(actual[0],ref,5e-5);
    assert.equal(actual[1],0);
  }
  const i=.2;
  for(const [x,y] of [[i,i],[-i,i],[i,-i]]){
    // Power series converges rapidly away from the boundary; compare both parts.
    let u=1,v=0,re=1,im=0;
    for(let n=1;n<80;n++){
      [u,v]=[(u*x-v*y)*(a+n-1)/(n+1),(u*y+v*x)*(a+n-1)/(n+1)];
      re+=u;im+=v;
    }
    const actual=sample(p,x,y);
    rel(actual[0],re,6e-5);
    rel(actual[1],im,6e-5);
  }
}
"""
        subprocess.run(["node", "-e", script, str(ROOT / "application/frontend/plots/az1-figures.js")],
                       check=True, capture_output=True, text=True)
