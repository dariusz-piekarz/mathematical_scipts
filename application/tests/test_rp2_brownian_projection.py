"""RP2-08 displays one trajectory consistently in dimensions 1, 2 and 3."""
import pathlib
import shutil
import subprocess
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]


class TestRP2BrownianProjection(unittest.TestCase):
    @unittest.skipUnless(shutil.which("node"), "Node.js unavailable")
    def test_time_axis_first_coordinate_and_existing_spatial_views(self):
        script = r"""
const assert=require("node:assert/strict");
require(process.argv[1]);
const f=globalThis.atlasRPFigures["rp2_08_brownian.html"]();
assert.deepEqual(f.controls[0].options.map(x=>x.value),[1,2,3]);
for(let j=1;j<=6;j++){
 const full=f.compute([3,10,j]).data[0];
 const whole=f.compute([1,10,j]);
 for(let k=1;k<=100;k++){
  const t=k/10,n=20*k;
  const [a,b,c]=[1,2,3].map(d=>f.compute([d,t,j]));
  const [u,v,w]=[a,b,c].map(r=>r.data[0]);
  assert.equal(u.type,"scatter");assert.equal(v.type,"scatter");assert.equal(w.type,"scatter3d");
  assert.deepEqual(u.x,Array.from({length:n+1},(_,i)=>i/200));
  assert.deepEqual(u.y,v.x);
  assert.deepEqual(v.x,w.x);
  assert.deepEqual(v.y,w.y);
  for(const key of ["x","y","z"])assert.deepEqual(w[key],full[key].slice(0,n+1));
  assert.deepEqual(a.data[1].x,[t]);
  assert.deepEqual(a.data[1].y,[w.x[n]]);
  assert.deepEqual(a.layoutPatch.xaxis.range,[0,10]);
  assert.deepEqual(a.layoutPatch.yaxis.range,whole.layoutPatch.yaxis.range);
  assert.equal(b.layoutPatch.xaxis.scaleanchor,"y");
  assert.equal(c.layoutPatch.xaxis.visible,false);
 }
}
const point=f.compute([3,5,1]).data[1];
assert.ok(Math.abs(point.x[0]-(-1.5507420809058063))<1e-14);
assert.ok(Math.abs(point.y[0]-(-.1372470150912425))<1e-14);
assert.ok(Math.abs(point.z[0]-(-2.3864265201054033))<1e-14);
"""
        subprocess.run(["node", "-e", script, str(ROOT / "application/frontend/plots/rp-figures.js")],
                       check=True, capture_output=True, text=True)
