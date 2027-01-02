const fs=require('fs'),vm=require('vm'),assert=require('assert');
const html=fs.readFileSync(__dirname+'/gmk_03_euclidean_triangle_centers.html','utf8');
const ctx={};vm.createContext(ctx);vm.runInContext(html.match(/<script id="math">([\s\S]*?)<\/script>/)[1]+'\nthis.math={triangleData,dot,cross,sub,norm};',ctx);
const {triangleData,dot,cross,sub,norm}=ctx.math;
let seed=123456,n=0,checks=0;
const rnd=()=>{seed=(1664525*seed+1013904223)>>>0;return seed/2**32};
const test=(x,y)=>{checks++;assert(Math.abs(x-y)<1e-8*Math.max(1,Math.abs(x),Math.abs(y)),x+' != '+y)};
const dist=(a,b)=>norm(sub(a,b));
while(n<250) {
 const v=Array.from({length:3},()=>[8*rnd()-4,8*rnd()-4]);if(Math.abs(cross(sub(v[1],v[0]),sub(v[2],v[0])))<.1)continue;n++;
 const d=triangleData(v),{G,O,H,I,L}=d;
 for(let i=0;i<3;i++){
  const p=v[i],q=v[(i+1)%3],r=v[(i+2)%3],{M,D,S,T}=d.feet[i],e=sub(r,q);
  test(dist(q,M),dist(r,M));
  test(cross(sub(G,p),sub(M,p)),0);
  test(dist(q,D)/dist(D,r),dist(p,q)/dist(p,r));
  test(cross(sub(I,p),sub(D,p)),0);
  test(dist(q,S)/dist(S,r),(dist(p,q)/dist(p,r))**2);
  test(cross(sub(L,p),sub(S,p)),0);
  test(dot(sub(T,p),e),0);
  test(dot(sub(H,p),e),0);
 }
 // 24 checks per sample, 6000 total.
}
console.log(n+' triangles, '+checks+' assertions PASS');
