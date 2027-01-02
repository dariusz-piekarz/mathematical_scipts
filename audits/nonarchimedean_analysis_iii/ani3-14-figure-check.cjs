/* Exact values and control events of the approved orthogonality plot.
 * No browser-render claim: the DOM and Plotly interface are mocked. */
const assert=require("node:assert/strict"),fs=require("node:fs"),vm=require("node:vm"),path=require("node:path");
const p=path.resolve(__dirname,"../../application/frontend/plots/ani3_orthogonality.html");
const html=fs.readFileSync(p,"utf8");
const elems={a:{value:"2"},b:{value:"1"},plot:{},info:{}};
let frame;
const context={document:{getElementById:id=>elems[id]},Plotly:{react(...args){frame=args}}};
vm.createContext(context);
for(const s of html.matchAll(/<script(?: [^>]*)?>([\s\S]*?)<\/script>/g))if(s[1].trim())vm.runInContext(s[1],context);
let checks=0;
function check(v){assert(v);checks++}
for(let a=-2;a<=4;a++)for(let b=-2;b<=4;b++){
  elems.a.value=String(a);elems.b.value=String(b);
  elems.a.oninput();
  const [id,data,layout]=frame,y=Array.from(data[0].y);
  check(id==="plot");
  check(y[0]===2**(-a));check(y[1]===2**(-b));
  check(y[2]===Math.max(y[0],y[1]));
  check(y.every(v=>Math.log10(v)>=layout.yaxis.range[0]&&Math.log10(v)<=layout.yaxis.range[1]));
  check(elems.info.textContent.includes("norma = "+y[2]));
  elems.b.oninput();check(Array.from(frame[1][0].y).every((v,i)=>v===y[i]));
}
console.log(checks+" exact plot values, axis bounds and slider events PASS");
