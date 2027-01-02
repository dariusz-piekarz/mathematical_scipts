"""Numerical checks for the DG-10 and DG-13 Reader diagrams."""
from pathlib import Path
import subprocess
import unittest


PLOTS = Path(__file__).resolve().parents[1] / 'frontend' / 'plots'


class GeometryDiagramsTest(unittest.TestCase):
    def run_js(self, filename, start, end, checks):
        source = (PLOTS / filename).read_text(encoding='utf-8')
        functions = source[source.index(start):source.index(end)]
        subprocess.run(['node', '-e', "const assert = require('node:assert/strict');\n" +
                        functions + checks], check=True)

    def test_partition_has_subordinate_support_and_sums_to_one(self):
        self.run_js('dg_10_partition_of_unity.html', 'const bump', 'const X', """
const close = (x,y) => Math.abs(x-y) < 1e-14;
for (let i=0;i<7200;i++) {
  const d=i/20, cos=Math.cos(d*Math.PI/180);
  const [a,b,p,q]=weights(d);
  assert(a+b >= Math.exp(-2));
  assert(p >= 0 && q >= 0 && close(p+q,1));
  assert(close(p*(a+b),a) && close(q*(a+b),b));
  if (cos<=-.75) assert.equal(a+p,0);
  if (cos>=.75) assert.equal(b+q,0);
  if (cos<-.5) assert.equal(a,0);
  if (cos>.5) assert.equal(b,0);
}
assert.deepEqual(weights(0),weights(360));
assert(close(weights(90)[2],.5) && close(weights(270)[3],.5));
""")

    def test_geodesic_is_same_in_all_models(self):
        self.run_js('dg_13_hyperbolic_models.html', 'const stereo', 'const scatter', """
const pi=Math.PI,sin=Math.sin,cos=Math.cos;
const seq=(a,b,n)=>Array.from({length:n},(_,i)=>a+(b-a)*i/(n-1));
const close=(a,b)=>Math.abs(a-b)<1e-10;
const form=(a,b)=>a[2]*b[2]-a[0]*b[0]-a[1]*b[1];
assert.deepEqual(diskPoints(.4,.6,0),[[.4,0],[.6,0]]);
assert.deepEqual(diskPoints(.4,.6,180),[[.4,0],[-.6,0]]);
const reference = degrees => geodesic(...diskPoints(.4,.6,degrees)).distance;
assert(reference(0)<reference(90) && reference(90)<reference(180));
const rotated = (p,a)=>[p[0]*cos(a)-p[1]*sin(a),p[0]*sin(a)+p[1]*cos(a)];
const endpoints=diskPoints(.4,.6,110);
assert(close(reference(110),geodesic(...endpoints.map(p=>rotated(p,1))).distance));
const points=[[0,0],[.85,0],[-.85,0],[0,.85],[0,-.85],[.31,.41],[.310001,.409999]];
for(const u of points) for(const v of points) {
  const {p,q,path,distance}=geodesic(u,v);
  const [U,V]=[upper(p),upper(q)];
  const halfDistance=2*Math.asinh(Math.hypot(U[0]-V[0],U[1]-V[1])/(2*Math.sqrt(U[1]*V[1])));
  assert(close(distance,halfDistance));
  assert(stereo(path[0]).every((x,i)=>close(x,u[i])));
  assert(stereo(path.at(-1)).every((x,i)=>close(x,v[i])));
  const [k,l]=[klein(p),klein(q)];
  for(let i=0;i<path.length;i++){
    const h=path[i], w=klein(h);
    assert(close(form(h,h),1));
    assert(close(form(p,h),Math.cosh(distance*i/(path.length-1))));
    assert(close((w[0]-k[0])*(l[1]-k[1]),(w[1]-k[1])*(l[0]-k[0])));
  }
}
""")


if __name__ == '__main__':
    unittest.main()
