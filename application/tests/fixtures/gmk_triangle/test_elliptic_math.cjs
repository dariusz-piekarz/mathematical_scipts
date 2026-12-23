const fs=require('fs'),vm=require('vm'),assert=require('node:assert/strict');
const script=fs.readFileSync(__dirname+'/elliptic_base.js','utf8');
vm.runInNewContext(script+`
let state=8383211;const rng=()=>{state=(1664525*state+1013904223)>>>0;return state/4294967296};
const random=()=>unit([rng()*2-1,rng()*2-1,rng()*2-1]);
function check(x,descr){if(!x)throw Error(descr)}
let count=0,pos=0,neg=0,maxErr=0;
function close(x,y,descr){let err=Math.abs(x-y);maxErr=Math.max(maxErr,err);check(err<2e-7,descr+':'+err)}
for(let n=0;n<6000;n++){
let x=random(),y=random(),z=random();if(Math.abs(dot(x,cross(y,z)))<.02||[dot(x,y),dot(y,z),dot(z,x)].some(d=>Math.abs(d)<.003||Math.abs(d)>.999))continue;
y=mul(y,sg(dot(x,y)));z=mul(z,sg(dot(y,z)));let e=sg(dot(z,x)),V=[x,y,z];let [a,b,c]=[norm(cross(y,z)),norm(cross(z,x)),norm(cross(x,y))];
function incidence(targets,ctr){targets.forEach((t,i)=>close(dot(unit(cross(V[i],t)),unit(ctr)),0,'współpękowość'))}
let med=[add(y,z),add(z,mul(x,e)),add(x,y)];
let sym=[add(mul(y,b*b),mul(z,c*c)),add(mul(z,c*c),mul(x,e*a*a)),add(mul(x,a*a),mul(y,b*b))];
let bis=[add(mul(y,1/c),mul(z,e/b)),add(mul(z,1/a),mul(x,1/c)),add(mul(x,e/b),mul(y,1/a))];
incidence(bis,add(add(mul(x,a),mul(y,e*b)),mul(z,c)));
if(e>0){pos++;incidence(med,add(add(x,y),z));incidence(sym,add(add(mul(x,a*a),mul(y,b*b)),mul(z,c*c)));}
else{neg++;close(dot(unit(cross(sym[0],sym[1])),unit(sym[2])),0,'Menelaos symedian');close(dot(unit(cross(med[0],med[1])),unit(med[2])),0,'Menelaos środkowych')}
for(let s of [1,-1])for(let t of [1,-1]){let o=unit(add(add(cross(y,z),mul(cross(z,x),s)),mul(cross(x,y),t)));close(Math.abs(dot(o,x)),Math.abs(dot(o,y)),'O AB');close(Math.abs(dot(o,x)),Math.abs(dot(o,z)),'O AC')}
let ns=V.map((u,i)=>unit(cross(V[(i+1)%3],V[(i+2)%3]))),hs=V.map((u,i)=>cross(u,ns[i]));let h=cross(hs[0],hs[1]);close(dot(unit(h),unit(hs[2])),0,'ortocentrum');
for(let sign of [1,-1]){let l=[Math.exp(rng()*2-1)*(rng()<.5?-1:1),Math.exp(rng()*2-1)*(rng()<.5?-1:1)];l.push(sign/(l[0]*l[1]));let T=[add(y,mul(z,l[0])),add(z,mul(x,l[1])),add(x,mul(y,l[2]))];if(sign>0)incidence(T,add(add(mul(x,l[0]*l[1]),y),mul(z,l[0])));else close(dot(unit(cross(T[0],T[1])),unit(T[2])),0,'Menelaos');
T.forEach((t,i)=>{let j=(i+1)%3,k=(i+2)%3;close(norm(cross(V[j],t))/norm(cross(V[k],t)),Math.abs(l[i]),'stosunek sinusów')})}
count++;
}
console.log({count,pos,neg,maxErr});
`,{console});
