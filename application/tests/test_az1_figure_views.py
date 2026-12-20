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
