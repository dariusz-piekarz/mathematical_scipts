"""The RP4-13 illustration separates residual, leverage and influence."""
import pathlib
import shutil
import subprocess
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]


class TestRP4RegressionInfluence(unittest.TestCase):
    @unittest.skipUnless(shutil.which("node"), "Node.js unavailable")
    def test_refits_and_hat_diagonal_against_normal_equations(self):
        script = r"""
const assert=require("node:assert/strict");
require(process.argv[1]);
const f=globalThis.atlasRPFigures["rp4_13_regression_influence.html"]();
const x=[1,2,3,4,5,6,7,8], y=[4.8,5.1,6.0,6.1,7.2,7.4,8.1,8.9];
const sum=a=>a.reduce((s,v)=>s+v,0);
const fromNormalEquations=(xs,ys)=>{
  const n=xs.length,s=sum(xs),q=sum(xs.map(v=>v*v)),r=sum(ys),p=sum(xs.map((v,i)=>v*ys[i]));
  const det=n*q-s*s;
  return {a:(q*r-s*p)/det,b:(n*p-s*r)/det,leverage:v=>(q-2*s*v+n*v*v)/det};
};
const old=fromNormalEquations(x,y);
const near=(a,b)=>assert.ok(Math.abs(a-b)<2e-13,`${a} != ${b}`);
const meta=(...v)=>f.compute(v).layoutPatch.meta;
assert.equal(f.controls.length,2);
for(let t=0;t<=16;t+=.5)for(let e=-4;e<=4;e+=.25){
  const out=f.compute([t,e]), m=out.layoutPatch.meta;
  const y0=old.a+old.b*t+e, expected=fromNormalEquations([...x,t],[...y,y0]);
  near(m.y0,y0);
  near(m.e0,e);
  near(m.e1,y0-(expected.a+expected.b*t));
  near(m.slopeAfter,expected.b);
  near(m.delta,expected.b-old.b);
  near(m.h,expected.leverage(t));
  near(m.e1,(1-m.h)*e);
  near(m.moveAtMean,expected.a+expected.b*4.5-(old.a+old.b*4.5));
  assert.ok(m.h>=1/9-1e-14 && m.h<1);
  assert.deepEqual(out.data[2].x,x);
  assert.deepEqual(out.data[2].y,y);
  assert.deepEqual(out.data[4].x,[t]);
  near(out.data[4].y[0],y0);
  assert.ok(y0>f.layout.yaxis.range[0]&&y0<f.layout.yaxis.range[1]);
  for(let i=0;i<2;i++){
    const [a,b]=i===0?[old.a,old.b]:[expected.a,expected.b];
    out.data[i].x.forEach((v,j)=>near(out.data[i].y[j],a+b*v));
  }
}
const inside=meta(4.5,4), far=meta(14,4), on=meta(14,0), below=meta(14,-4);
near(inside.h,1/9);
near(inside.delta,0);
near(inside.moveAtMean,4/9);
assert.ok(far.h>.69&&far.delta>.27&&far.e1<inside.e1);
near(on.h,far.h);
near(on.e1,0);
near(on.delta,0);
near(on.moveAtMean,0);
near(far.delta,-below.delta);
"""
        subprocess.run(["node", "-e", script, str(ROOT / "application/frontend/plots/rp-figures.js")],
                       check=True, capture_output=True, text=True)
