"""Check actual 3D geometry in the DG-14 normal-section plot helper."""
from pathlib import Path
import shutil
import subprocess
import unittest


@unittest.skipUnless(shutil.which("node"), "Node.js is required")
class DG14NormalSectionsTest(unittest.TestCase):
    def test_normal_plane_and_highlighted_surface_intersection(self):
        helper = Path(__file__).resolve().parents[1] / "frontend/plots/dg-normal-sections.js"
        script = r"""
const assert = require("node:assert/strict");
require(process.argv[1]);
const {general,quadratic} = globalThis.atlasDGNormalSections;
const dot=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0);
const vect=(a,b)=>a.map((v,i)=>v-b[i]);
const cross=([x,y,z],[a,b,c])=>[y*c-z*b,z*a-x*c,x*b-y*a];
const at=(t,j)=>[t.x[j],t.y[j],t.z[j]];
const sins = t=>[Math.cos(t),Math.sin(t)];
for (const a of [0,.5,1.8]) {
  const [c,s]=sins(a);
  for (const b of [0,.35,1.7]) {
    const [C,S]=sins(b), R=2, r=.75;
    const px=.4*c,py=.65*S,norm=Math.hypot(px,py,1),tnorm=Math.hypot(1,px);
    const cases=[
      {p:[S*c,S*s,C],n:[-S*c,-S*s,-C],d:[-s,c,0],field:([x,y,z])=>x*x+y*y+z*z-1},
      {p:[c,s,1.4],n:[-c,-s,0],d:[-s,c,0],field:([x,y])=>x*x+y*y-1},
      {p:[(R+r*C)*c,(R+r*C)*s,r*S],n:[-C*c,-C*s,-S],d:[-s,c,0],
       field:([x,y,z])=>(Math.hypot(x,y)-R)**2+z*z-r*r},
      {p:[px,py,(px*px-py*py)/2],n:[-px/norm,py/norm,1/norm],d:[1/tnorm,0,px/tnorm],
       field:([x,y,z])=>z-(x*x-y*y)/2},
    ];
    cases.forEach(({p,n,d,field}, kind)=>{
      for(const deg of [0,35,90,155,180]){
        const [plane,curve]=general(kind,p,n,d,deg,R,r);
        assert.ok(plane.opacity>0&&plane.opacity<.6);
        const q=[plane.x[0][0],plane.y[0][0],plane.z[0][0]];
        const qh=[plane.x[1][0],plane.y[1][0],plane.z[1][0]];
        const qt=[plane.x[0][1],plane.y[0][1],plane.z[0][1]];
        const normal=cross(vect(qh,q),vect(qt,q));
        assert.ok(Math.abs(dot(normal,n))<1e-12);
        assert.ok(Math.abs(dot(normal,vect(p,q)))<1e-12);
        assert.ok(curve.x.filter(x=>x!==null).length>4);
        for(let j=0;j<curve.x.length;j++){
          if(curve.x[j]===null)continue;
          const v=at(curve,j);
          assert.ok(Math.abs(dot(normal,vect(v,p)))<3e-12);
          assert.ok(Math.abs(field(v))<8e-4,[kind,deg,v,field(v)].join(" "));
          if(kind===1)assert.ok(Math.abs(v[2])<=1.5+1e-12);
          if(kind===3)assert.ok(Math.abs(v[0])<=1.5+1e-12&&Math.abs(v[1])<=1.5+1e-12);
        }
      }
    });
  }
}
for(const [a,b] of [[1,-1],[0,2],[2,2]]){
  for(const deg of [0,35,45,90,180]){
    const [plane,curve]=quadratic(a,b,deg),theta=deg*Math.PI/180;
    assert.ok(plane.opacity>0&&plane.opacity<.6);
    for(let i=0;i<curve.x.length;i++){
      const [x,y,z]=at(curve,i);
      assert.ok(Math.abs(x*Math.sin(theta)-y*Math.cos(theta))<1e-12);
      assert.ok(Math.abs(z-(a*x*x+b*y*y)/2)<1e-12);
    }
    assert.ok(Math.abs(curve.z[60])<1e-12);
    if(a===1&&b===-1&&deg===45)assert.ok(curve.z.every(z=>Math.abs(z)<1e-12));
  }
}
"""
        subprocess.run(["node", "-e", script, str(helper)], check=True)
