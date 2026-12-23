const assert=require('node:assert/strict'),m=require('./hyp_math');
const {geom,valid,H,K,P,KP,presets,ld,d,add,mul,sub,plane,cross,dot,norm,unit,qclass,project,sidepoint}=m;
let seed=918273,random=()=>((seed=Math.imul(seed,1664525)+1013904223>>>0)/2**32);
let count=0,finite=0,ideal=0,outside=0,menFinite=0,menOutside=0;
function near(a,b,t=2e-7){assert(Math.abs(a-b)<t*Math.max(1,Math.abs(a),Math.abs(b)),a+' != '+b)}
function inPlane(x,p){near(dot(x,p)/(norm(x)*norm(p)),0,1e-8)}
function check(v){let {A,L,s,N,m,b,l,h,o,hp,I,G,M,O,HH}=geom(v);
for(let i=0;i<3;i++){let j=(i+1)%3,k=(i+2)%3;
for(let x of [m[i],b[i],l[i],h[i],I,G,M])near(ld(x,x),-1);
near(d(m[i],A[j]),d(m[i],A[k]));near(ld(h[i],N[i]),0);
inPlane(G,plane(A[i],m[i]));inPlane(I,plane(A[i],b[i]));inPlane(M,plane(A[i],l[i]));inPlane(O,o[i]);inPlane(HH,hp[i]);
near(Math.sinh(d(A[j],b[i]))/Math.sinh(d(b[i],A[k])),s[k]/s[j]);near(Math.sinh(d(A[j],l[i]))/Math.sinh(d(l[i],A[k])),(s[k]/s[j])**2);
near(ld(I,N[0]),ld(I,N[i]));
}
const hclass=qclass(HH);if(hclass==='finite')finite++;else if(hclass==='ideal')ideal++;else outside++;
let p=Math.exp(6*(random()-.5)),q=Math.exp(6*(random()-.5)),r=1/(p*q),[a,bv,c]=A,D=sidepoint(bv,c,p),E=sidepoint(c,a,q),F=sidepoint(a,bv,r),W=add(a,add(mul(bv,r),mul(c,p*r)));
inPlane(W,plane(a,D));inPlane(W,plane(bv,E));inPlane(W,plane(c,F));near(Math.sinh(d(bv,unit(D)))/Math.sinh(d(unit(D),c)),p);
let f=sidepoint(a,bv,-r);inPlane(f,plane(D,E));if(qclass(f)==='finite'){menFinite++;let ff=unit(f[0]<0?mul(f,-1):f),distAB=d(a,bv),x=d(a,ff),y=d(bv,ff),s1=Math.abs(x+y-distAB)<1e-7?1:-1;near(s1*Math.sinh(x)/Math.sinh(y),-r)}else menOutside++;
count++;
}
for(let v of Object.values(presets))check(v);
assert.equal(qclass(geom(presets.idealH).HH),'ideal');assert.equal(qclass(geom(presets.ultraH).HH),'outside');
while(count<6000){let v=Array.from({length:3},()=>[1.65*(random()-.5),1.65*(random()-.5)]);if(v.every(p=>norm(p)<.88)&&valid(v))check(v)}
console.log({count,finite,ideal,outside,menFinite,menOutside});
