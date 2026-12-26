const fs=require("fs"),assert=require("assert");
const src=fs.readFileSync(__dirname+"/gmk_18_spherical_ceva_menelaus.html","utf8").match(/<script id="math-core">([\s\S]*?)<\/script>/)[1],m={exports:{}};new Function("module",src)(m);
const {calculate,initial,spherePt,arc,circle,dot,cross,sub,add,mul,norm,unit,dist,tangent,onArc}=m.exports;
const close=(a,b,tol=1e-7)=>assert.ok(Math.abs(a-b)<tol,`${a} vs ${b}`);
let state=735111;function rand(){state=(1664525*state+1013904223)>>>0;return state/2**32}
function verify(g,mode){
 const {V,q,P,Q,target,holds,lengths,normals,candidate,plane,t}=g;
 for(let i=0;i<3;i++){close(norm(P[i]),1);close(dot(unit(cross(V[(i+1)%3],V[(i+2)%3])),P[i]),0);close(Math.sin(t[i])/Math.sin(lengths[i]-t[i]),q[i],1e-5);close(Math.sin(t[i]+Math.PI)/Math.sin(lengths[i]-t[i]-Math.PI),q[i],1e-5);assert.strictEqual(onArc(P[i],V[(i+1)%3],V[(i+2)%3]),q[i]>0);assert.ok(Math.min(dist(P[i],V[(i+1)%3]),dist(P[i],V[(i+2)%3]),dist(P[i],mul(V[(i+1)%3],-1)),dist(P[i],mul(V[(i+2)%3],-1)))>1e-8)}
 if(mode==="ceva"){close(dot(normals[0],candidate),0);close(dot(normals[1],candidate),0);if(holds){close(dot(normals[2],candidate),0);if(q.every(x=>x>0))for(let i=0;i<3;i++)assert.ok(onArc(candidate,V[i],P[i]));}else assert.ok(Math.abs(dot(normals[2],candidate))>1e-10)}
 else{close(dot(plane,P[0]),0);close(dot(plane,P[1]),0);if(holds)close(dot(plane,P[2]),0);else assert.ok(Math.abs(dot(plane,P[2]))>1e-10)}
}
let counts={ceva:0,menelaus:0,rejected:0,locked:0,unlocked:0};
for(let k=0;k<2000;k++){
 const V=Array.from({length:3},()=>spherePt(Math.asin(2*rand()-1)*180/Math.PI,360*rand()-180)),q0=(rand()<.5?-1:1)*10**(2*rand()-1),q1=(rand()<.5?-1:1)*10**(2*rand()-1);
 const mode=k%2?"ceva":"menelaus",target=mode==="ceva"?1:-1,locked=k%4<2,q2=target/(q0*q1)*(locked?1:1.5);
 const g=calculate(V,[q0,q1,q2],mode);if(!g){counts.rejected++;continue}assert.strictEqual(g.holds,locked);verify(g,mode);counts[mode]++;counts[locked?"locked":"unlocked"]++;
}
let V=initial.map(p=>spherePt(...p));for(const [q,mode] of [[[1,1,1],"ceva"],[[-1,-1,1],"ceva"],[[1,1,-1],"menelaus"],[[-1,-1,-1],"menelaus"]])verify(calculate(V,q,mode),mode);
assert.strictEqual(calculate(V,[0,1,1],"ceva"),null);
console.log(counts,"+ four prescribed sign patterns");
