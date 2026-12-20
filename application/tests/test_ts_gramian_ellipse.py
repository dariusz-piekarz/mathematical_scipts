"""The TS-03 real Gramian example renders the unit-energy ellipsoid."""
import pathlib
import shutil
import subprocess
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]


class TestTSGramianEllipse(unittest.TestCase):
    @unittest.skipUnless(shutil.which("node"), "Node.js unavailable")
    def test_boundary_and_area_against_gramian_quadratic_form(self):
        script = r"""
const assert=require("node:assert/strict");
require(process.argv[1]);
const f=globalThis.atlasTSFigures["ts_03_gramian_ellipse.html"]();
const [c]=f.controls;
assert.equal(f.controls.length,1);
assert.equal(f.layout.yaxis.scaleanchor,"x");
const near=(x,y,tol)=>assert(Math.abs(x-y)<=tol*Math.max(1,Math.abs(y)),[x,y]);
for(let i=0;i<31;i++){
  const T=Number((c.min+i*c.step).toFixed(2)), r=f.compute([T]);
  const a=T**3/3,b=T*T/2,d=T, det=a*d-b*b;
  const energy=(x,y)=>(d*x*x-2*b*x*y+a*y*y)/det;
  const [boundary,state]=r.data, m=r.layoutPatch.meta;
  const {x,y}=boundary;
  assert.equal(boundary.fill,"toself");
  near(x[0],x.at(-1),1e-14);
  near(y[0],y.at(-1),1e-14);
  for(let j=0;j<x.length;j++) near(energy(x[j],y[j]),1,3e-14);
  let twiceArea=0;
  for(let j=1;j<x.length;j++)twiceArea+=x[j-1]*y[j]-x[j]*y[j-1];
  near(twiceArea/2,Math.PI*Math.sqrt(det),6e-5);
  near(m.area,Math.PI*Math.sqrt(det),1e-14);
  near(m.energy,energy(state.x[0],state.y[0]),2e-14);
  assert.equal(m.reachable,m.energy<=1);
  assert.ok(Math.max(...x)<=f.layout.xaxis.range[1]);
  assert.ok(Math.max(...y)<=f.layout.yaxis.range[1]);
}
const bound=Math.cbrt(3);
const run=t=>f.compute([t]).layoutPatch.meta;
near(run(bound).energy,1,1e-14);
assert(run(bound).reachable);
assert(!run(bound-.001).reachable && run(bound+.001).reachable);
near(run(1).energy,3,1e-14);
near(run(2).energy,3/8,1e-14);
near(run(2).area/run(1).area,4,1e-14);
"""
        subprocess.run(["node", "-e", script, str(ROOT / "application/frontend/plots/ts-figures.js")],
                       check=True, capture_output=True, text=True)
