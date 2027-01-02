/* Verify the finite modulo-16 model in the approved interactive wavelet figure.
 * This is a data/event test, not a browser-rendering claim. */
const assert=require("node:assert/strict"), fs=require("node:fs"), vm=require("node:vm"), path=require("node:path");
const figure=path.resolve(__dirname,"../../application/frontend/plots/ani2_haar_wavelets.html");
const html=fs.readFileSync(figure,"utf8");
const elems={j:{value:"1"},plot:{},info:{}};
let latest;
const context={document:{querySelector:s=>elems[s.slice(1)]},
  Plotly:{react(...args){latest=args;}}};
vm.createContext(context);
for(const script of html.matchAll(/<script(?: [^>]*)?>([\s\S]*?)<\/script>/g)){
  if(script[1].trim())vm.runInContext(script[1],context);
}
let checks=0;
function check(value){assert(value);checks++;}
for(let n=0;n<=3;n++){
  elems.j.value=String(n);
  elems.j.oninput();
  const [,data,layout]=latest;
  const {x,y}=data[0];
  check(x.length===16&&y.length===16&&new Set(x).size===16);
  check(x.every((v,i)=>Number(v)===parseInt(i.toString(2).padStart(4,"0").split("").reverse().join(""),2)));
  const a=2**(n/2);
  for(let i=0;i<16;i++){
    const r=Number(x[i])%(2**(n+1));
    check(y[i]===(r===0?a:r===2**n?-a:0));
  }
  check(y.filter(v=>v>0).length===2**(3-n));
  check(y.filter(v=>v<0).length===2**(3-n));
  check(Math.abs(y.reduce((s,v)=>s+v,0)/16)<1e-12);
  check(Math.abs(y.reduce((s,v)=>s+v*v,0)/16-1)<1e-12);
  check(layout.yaxis.range[0]<=-a&&layout.yaxis.range[1]>=a);
}
console.log(checks+" wavelet model/data checks PASS");
