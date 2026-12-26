"""Exact commutator and geodesic-ball area checks."""
from pathlib import Path
import subprocess
import unittest


PLOTS = Path(__file__).resolve().parents[1] / 'frontend/plots'


class GeometryMorningDiagramsTest(unittest.TestCase):
    def run_js(self, filename, start, end, checks):
        html = (PLOTS / filename).read_text(encoding='utf-8')
        function = html[html.index(start):html.index(end)]
        subprocess.run(['node', '-e', "const assert=require('node:assert/strict');\n"+
                        function+checks], check=True)

    def test_commutator_order_and_quadratic_gap(self):
        self.run_js('dg_02_flow_commutator.html', 'const pathFor', 'const px', """
for(let i=1;i<=128;i++) for(const reverse of [false,true]) {
  const t=i/128, sign=reverse?-1:1, {p}=pathFor(t,reverse);
  assert.deepEqual(p[4],[0,sign*t*t]);
  assert.equal(pathFor(t/2,reverse).p[4][1],p[4][1]/4);
}
""")

    def test_areas_in_three_curvatures_and_small_radius_limit(self):
        self.run_js('dg_14_geodesic_ball_areas.html', 'const ratio', 'const px', """
const close=(a,b,tol)=>assert(Math.abs(a-b)<tol,[a,b]);
for (let i=1;i<=300;i++) {
  const r=i/100, sphere=ratio(r,1), hyper=ratio(r,-1);
  assert(sphere<0 && hyper>0);
  assert.equal(ratio(r,0),0);
  close(sphere,2*(1-Math.cos(r))/(r*r)-1,1e-10);
  close(hyper,2*(Math.cosh(r)-1)/(r*r)-1,1e-10);
}
for (const k of [1,-1]) close(ratio(.001,k)/1e-6,-k/12,1e-8);
""")
