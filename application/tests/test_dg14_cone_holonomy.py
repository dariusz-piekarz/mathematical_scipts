"""Check the development against the induced connection on the cone."""
from pathlib import Path
import subprocess
import unittest


class ConeHolonomyTest(unittest.TestCase):
    def test_chart_against_tangent_projection(self):
        plot = (Path(__file__).resolve().parents[1] / 'frontend/plots'
                / 'dg_14_cone_cylinder_holonomy.html').read_text(encoding='utf-8')
        function = plot[plot.index('  function loopState'):plot.index('  const point')]
        subprocess.run(['node', '-e', "const assert = require('node:assert/strict');\n" +
                        function + """
const rad = t => t*Math.PI/180;
const near = (a,b,tol=1e-10) => assert(Math.abs(a-b)<tol, [a,b]);
const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0);
for(let beta=90;beta<=330;beta+=5) {
  const lambda=beta/360, height=Math.sqrt(1-lambda*lambda);
  // Embedded cone: orthonormal frame along its unit-slant-height circle.
  // Lift a fixed direction of the developed plane by expressing it in the
  // radial and circular directions at the current developed angle.
  function frame(t) {
    return [[lambda*Math.cos(t),lambda*Math.sin(t),height],[-Math.sin(t),Math.cos(t),0]];
  }
  function vector(t) {
    const [e,f]=frame(t), developed=rad(loopState(beta,t/(2*Math.PI)*100).positionAngle);
    return e.map((x,i)=>Math.cos(developed)*x-Math.sin(developed)*f[i]);
  }
  for(let p=0;p<=100;p++) {
    const t=2*Math.PI*p/100, [e,f]=frame(t), v=vector(t), h=1e-5;
    const derivative=vector(t+h).map((x,i)=>(x-vector(t-h)[i])/(2*h));
    near(dot(v,v),1);
    near(dot(derivative,e),0,1e-8);
    near(dot(derivative,f),0,1e-8);
  }
  const v=vector(2*Math.PI), [e,f]=frame(0), cyclic=loopState(beta,100);
  near(dot(v,e),Math.cos(rad(cyclic.coneRotation)));
  near(dot(v,f),Math.sin(rad(cyclic.coneRotation)));
  assert.equal(cyclic.cylinderRotation,0);
}
assert.equal(loopState(270,100).coneRotation,90);
assert.equal(loopState(270,50).positionAngle,135);
"""], check=True)
