"""Complex exponential: geometry, control coverage, and registered ownership."""
import pathlib
import shutil
import subprocess
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
FRONTEND = ROOT / "application" / "frontend"
PLOT_ID = "am1_19_complex_exp.html"

class TestAM1ComplexExp(unittest.TestCase):
    def test_registration(self):
        reader = (FRONTEND / "preview.js").read_text(encoding="utf-8")
        viewer = (FRONTEND / "plots" / "viewer.js").read_text(encoding="utf-8")
        html = (FRONTEND / "plots" / "viewer.html").read_text(encoding="utf-8")
        source = (ROOT / "chapters/pl/mathematical_analysis_i/19-funkcje-elementarne.tex").read_text(encoding="utf-8")
        self.assertIn("'AM1-19':'" + PLOT_ID + "'", reader)
        self.assertIn("atlasPlotModuleId(moduleId)==='AM1-19'", reader)
        self.assertIn("atlasAM1Figures", viewer)
        self.assertIn("/assets/plots/am1-figures.js", html)
        self.assertEqual(source.count("node[above left] {$e^{it}$};"), 1)
        self.assertEqual(source.count("node[above right] {$e^{u+it}$};"), 1)

    @unittest.skipUnless(shutil.which("node"), "Node.js unavailable")
    def test_full_control_grid(self):
        script = r"""
const assert = require("node:assert/strict");
require(process.argv[1]);
const f=globalThis.atlasAM1Figures["am1_19_complex_exp.html"]();
const near=(x,y)=>assert(Math.abs(x-y)<1e-11, x+" != "+y);
assert.equal(f.controls.length,2);
assert.equal(f.layout.yaxis.scaleanchor,"x");
assert.equal(f.layout.yaxis.scaleratio,1);
for(let i=0;i<=40;i++)for(let j=0;j<=40;j++){
  const u=-1+i*.05,q=-1+j*.05,t=q*Math.PI,r=Math.exp(u);
  const {data}=f.compute([u,q]);
  assert.equal(data.length,5);
  near(data[3].x[0],Math.cos(t));
  near(data[3].y[0],Math.sin(t));
  near(data[4].x[0],r*Math.cos(t));
  near(data[4].y[0],r*Math.sin(t));
  near(Math.hypot(data[4].x[0],data[4].y[0]),r);
  for(const [k,R] of [[0,1],[1,r]]){
    const tr=data[k];
    assert.equal(tr.x.length,121);
    assert.equal(tr.x[0],tr.x.at(-1));assert.equal(tr.y[0],tr.y.at(-1));
    tr.x.forEach((v,n)=>near(Math.hypot(v,tr.y[n]),R));
  }
}
const a=f.compute([0,-1]).data[4],b=f.compute([0,1]).data[4];
near(a.x[0],b.x[0]);near(a.y[0],b.y[0]);
"""
        subprocess.run(["node", "-e", script, str(FRONTEND / "plots/am1-figures.js")],
                       check=True, capture_output=True, text=True)

if __name__ == "__main__":
    unittest.main()
