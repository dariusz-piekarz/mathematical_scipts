"""Regression tests for three targeted Reader illustration fixes."""
from pathlib import Path
import shutil
import subprocess
import unittest

PLOTS = Path(__file__).resolve().parents[1] / "frontend" / "plots"


@unittest.skipUnless(shutil.which("node"), "Node.js unavailable")
class TestReaderPlotQuality(unittest.TestCase):
    def test_control_relevance_and_signed_period_contributions(self):
        script = r"""
const assert=require("node:assert/strict");
const fs=require("node:fs");
const vm=require("node:vm");
const ctx=vm.createContext({});
const dir=process.argv[1];
for(const file of ["rp","alg","at"]) vm.runInContext(fs.readFileSync(dir+"/"+file+"-figures.js","utf8"),ctx);
const conv=ctx.atlasRPFigures["rp1_07_convergence.html"]();
assert(conv.controls[1].enabledWhen([0,5]));
assert(conv.controls[1].enabledWhen([1,5]));
assert(!conv.controls[1].enabledWhen([2,5]));
assert.equal(conv.compute([0,5]).data[0].x[1],1/5);
assert.equal(conv.compute([1,25]).data[0].y[0],5);
const svd=ctx.atlasALGFigures["alg_15_svd.html"]();
const close=(x,y)=>assert(Math.abs(x-y)<1e-12,x+" vs "+y);
for(let s=0;s<4;s++){
    const v=[35,25,1,s],out=svd.compute(v);
    assert.equal(svd.controls[0].enabledWhen(v),s===3);
    assert.equal(svd.controls[2].enabledWhen(v),s>=2);
    assert.equal(out.data[4].visible,s>=1);
}
const e=svd.compute([35,90,1,3]).data;
close(e[4].x[1],0);close(e[4].y[1],1);
close(Math.hypot(e[2].x[1],e[2].y[1]),2);
close(Math.hypot(e[3].x[1],e[3].y[1]),1);
const torus=ctx.atlasATFigures["at_09_periods.html"]();
for(const a of [-2,-1,0,1,2])for(const b of [-2,-1,0,1,2])
for(const m of [-3,0,2])for(const n of [-2,0,3]){
    const {data,title}=torus.compute([a,b,m,n]);
    const bars=data[4].y;
    close(bars[0],2*Math.PI*a*m);
    close(bars[1],2*Math.PI*b*n);
    close(bars[2],bars[0]+bars[1]);
    assert(title.endsWith(bars[2].toFixed(2)));
    assert.equal(data[3].type,"scatter3d");
}
"""
        subprocess.run(["node", "-e", script, str(PLOTS)], check=True)

    def test_model_geometries_interactive_formulas(self):
        script = r"""
const fs=require('fs'),vm=require('vm'),assert=require('assert/strict');
const root=process.argv[1];
function load(name,defaults){
 let ids=new Map(Object.entries(defaults).map(([k,v])=>[k,{value:String(v),clientHeight:320,addEventListener(){}}]));
 const ctx=vm.createContext({document:{getElementById(id){if(!ids.has(id))ids.set(id,{clientHeight:320,addEventListener(){}});return ids.get(id)},querySelectorAll(){return[]}},Plotly:{react(){}}});
 let code=fs.readFileSync(root+'/'+name,'utf8').match(/<script>([\s\S]*?)<\/script>/)[1];vm.runInContext(code,ctx);return expr=>vm.runInContext(expr,ctx);
}
let n=0,max=0;function close(a,b,t=1e-10){n++;let e=Math.abs(a-b)/Math.max(1,Math.abs(a),Math.abs(b));max=Math.max(e,max);assert(e<t,[a,b,e].join(','))}
let run=load('gmk_21_antipodal_quotient.html',{theta:48});for(let t=0;t<=360;t++){const s=run('state('+t+')');close(Math.hypot(...s.p),1);close(Math.hypot(...s.q),1);assert(s.rep[2]>=-1e-10);const q=run('state('+(t+180)+')');close(s.d,q.d,1e-8);if(t===90||t===270)assert(s.edge)}
run=load('gmk_33_horocycle_limit.html',{r:.8});for(let i=4;i<=100;i++){let r=i/20,s=run('circleState('+r+')');close(s.cy-s.R,1);close(2*Math.atanh(s.p),r);close(2*Math.atanh(2*s.c),2*r);assert(2*s.c<1)}
run=load('gmk_51_conic_charts.html',{a:.7});for(let i=0;i<=180;i++)for(let j=0;j<10;j++){let a=i/100,[x,y,d]=run('projected('+a+','+(j*.6283185307179586)+')');if(Math.abs(d)<1e-4)continue;close(x*x+y*y,(1+a*x)**2,1e-9)}
run=load('gmk_44_cone_sections.html',{k:.65});for(let i=0;i<=36;i++)for(let e of [-1,1]){let k=i/20,s=run('section('+k+','+e+')');for(let j=0;j<=1200;j+=120){if(s.x[j]===null)continue;let x=s.x[j],y=s.y[j],z=s.z[j];close(x*x+y*y,z*z);close(z,1+k*x);assert(Math.hypot(x,y)<=3+1e-12)}}
assert(n<=6000);console.log('PASS',n,'scalar checks, maximum relative residual',max)
"""
        subprocess.run(["node", "-e", script, str(PLOTS)], check=True)

    def test_model_geometries_extra_figures(self):
        script = r"""
const fs=require('fs'),vm=require('vm'),assert=require('assert/strict'),root=process.argv[1];
function load(name,defaults={}){
 const els=new Map(Object.entries(defaults).map(([k,v])=>['#'+k,{value:String(v)}]));
 let data=[];const document={querySelector(q){if(!els.has(q))els.set(q,{value:'0'});return els.get(q)},querySelectorAll(q){return [...els.values()]}};
 const ctx=vm.createContext({document,Plotly:{react(id,v){data=v}}});
 vm.runInContext(fs.readFileSync(root+'/'+name,'utf8').match(/<script>([\s\S]*?)<\/script>/)[1],ctx);
 return {eval:s=>vm.runInContext(s,ctx),data:()=>data,set:(k,v)=>{const e=document.querySelector('#'+k);e.value=String(v);(e.oninput||e.onchange)()}};
}
let n=0,max=0;function close(a,b,t=1e-8){n++;const e=Math.abs(a-b)/Math.max(1,Math.abs(a),Math.abs(b));max=Math.max(e,max);assert(e<t,[a,b,e].join(','))}
function surf(d,f){for(let i=0;i<d.x.length;i+=7)for(let j=0;j<d.x[i].length;j+=9){let x=d.x[i][j],y=d.y[i][j],z=d.z[i][j];close(f(x,y,z),0)}}
for(const [file,eq] of [
 ['gmk_44_quadrics_central.html',[(x,y,z)=>x*x/2.56+y*y/1.1025+z*z/.64-1,(x,y,z)=>x*x+y*y-z*z-1,(x,y,z)=>z*z-x*x-y*y-1]],
 ['gmk_44_quadrics_parabolic.html',[(x,y,z)=>z*z-x*x-y*y,(x,y,z)=>z-.6*(x*x+y*y),(x,y,z)=>z-.8*(x*x-y*y)]],
 ['gmk_44_quadrics_cylinders.html',[(x,y,z)=>x*x/1.96+y*y/.64-1,(x,y,z)=>x*x-y*y-1,(x,y,z)=>y-.65*x*x]]]){
 let a=load(file,{type:0});for(let k=0;k<3;k++){a.set('type',k);for(const d of a.data())surf(d,eq[k])}}
let a=load('gmk_51_quadric_rulings.html');for(let s of [-1,1])for(let i=0;i<18;i++)for(let j=-5;j<=5;j++){let [x,y,z]=a.eval('ruling('+i*.23+','+j*.3+','+s+')');close(x*x+y*y-z*z,1)}
a=load('gmk_48_desargues_space.html');let W=a.eval('W'),X=a.eval('X'),V=a.eval('V');for(let i=0;i<3;i++){close(W[i][2]-.55*W[i][0],.45);close(X[i][0],-.45/.55);close(X[i][2],0);close(a.eval('norm(cross(add(W['+i+'],mul(X['+i+'],-1)),add(W['+((i+1)%3)+'],mul(X['+i+'],-1))))'),0)}
for(const [file,defs] of [['gmk_11_sphere_arc_chord.html',{angle:100}],['gmk_13_spherical_triangle.html',{}],['gmk_15_spherical_incircle.html',{}],['gmk_16_spherical_polar.html',{}],['gmk_19_sphere_regular_tiles.html',{type:0}]]){
 a=load(file,defs);surf(a.data()[0],(x,y,z)=>x*x+y*y+z*z-1);for(const d of a.data().filter(d=>d.type==='scatter3d'&&d.x.length===81))for(let i=0;i<81;i+=8)close(d.x[i]**2+d.y[i]**2+d.z[i]**2,1)}
a=load('gmk_15_spherical_incircle.html');for(let t of a.eval('T'))close(t.reduce((sum,v)=>sum+v/Math.sqrt(3),0),Math.sqrt(2/3))
a=load('gmk_34_hyperboloid_geodesic.html');surf(a.data()[0],(x,y,z)=>z*z-x*x-y*y-1);let ge=a.data()[2];for(let i=0;i<ge.x.length;i+=5)close(ge.z[i]**2-ge.x[i]**2-ge.y[i]**2,1)
a=load('gmk_34_hyperboloid_projections.html',{r:1});for(let i=5;i<=27;i++){let r=i/20;a.set('r',r);let p=a.data().at(-1);close(Math.hypot(p.x[1],p.y[1]),Math.tanh(r));close(Math.hypot(p.x[2],p.y[2]),Math.tanh(r/2))}
a=load('gmk_08_euler_ninepoints.html',{x:.6,y:2});for(let x=-1.8;x<=1.81;x+=.3)for(let y of [1.2,2,2.7,3]){a.set('x',x);a.set('y',y);let p=a.data().at(-1),circ=a.data()[1];let cx=(Math.min(...circ.x)+Math.max(...circ.x))/2,cy=(Math.min(...circ.y)+Math.max(...circ.y))/2,r=(Math.max(...circ.x)-Math.min(...circ.x))/2;for(let i=0;i<p.x.length;i++)close(Math.hypot(p.x[i]-cx,p.y[i]-cy),r)}
a=load('gmk_08_ceva_concurrence.html',{a:.35,b:.45});for(let x of [.05,.2,.4,.6,.85])for(let y of [.05,.25,.5,.75,.95]){a.set('a',x);a.set('b',y);let p=a.data().at(-1),D=i=>[p.x[i],p.y[i]],dist=(i,j)=>Math.hypot(...D(i).map((u,k)=>u-D(j)[k]));close(dist(3,1)/dist(3,2)*dist(4,2)/dist(4,0)*dist(5,0)/dist(5,1),1)}
a=load('gmk_41_inversion_point.html',{r:1.6,t:35});for(let r=.35;r<2.86;r+=.1){a.set('r',r);let p=a.data().at(-1);close(Math.hypot(p.x[1],p.y[1])*Math.hypot(p.x[2],p.y[2]),1)}
a=load('gmk_32_hyperbolic_parallel.html',{angle:125});for(let t=0;t<=360;t+=5){a.set('angle',t);const d=a.data()[2];for(let i=0;i<2;i++)close(d.x[i]**2+d.y[i]**2,1)}
a=load('gmk_42_affine_shear.html',{k:.6});for(let k=-2;k<=2;k+=.2){a.set('k',k);const d=a.data()[1];let u=[d.x[1]-d.x[0],d.y[1]-d.y[0]],v=[d.x[3]-d.x[0],d.y[3]-d.y[0]];close(u[0]*v[1]-u[1]*v[0],2.56)}
a=load('gmk_51_pascal_dynamic.html',{t:5.84});for(let t=4;t<=6.1;t+=.04){let q=a.eval('[.12,.8,1.7,2.7,3.6,'+t+'].map(x=>[Math.cos(x),Math.sin(x)])');let j=a.eval('[0,1,2].map(i=>inter2('+JSON.stringify(q)+'[i],'+JSON.stringify(q)+'[i+1],'+JSON.stringify(q)+'[i+3],'+JSON.stringify(q)+'[(i+4)%6]))');if(j.some(p=>!p.every(Number.isFinite)||Math.hypot(...p)>100))continue;let u=j[1].map((x,i)=>x-j[0][i]),v=j[2].map((x,i)=>x-j[0][i]);close((u[0]*v[1]-u[1]*v[0])/Math.max(1,Math.hypot(...u)*Math.hypot(...v)),0)}
assert(n<=6000);console.log('PASS',n,'scalar checks, maximum relative residual',max)
"""
        subprocess.run(["node", "-e", script, str(PLOTS)], check=True)
