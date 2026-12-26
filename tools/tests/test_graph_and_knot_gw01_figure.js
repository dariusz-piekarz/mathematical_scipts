'use strict';
const fs=require('fs'),vm=require('vm'),assert=require('assert');
const els=new Map();
function el(id){
 if(!els.has(id))els.set(id,{value:id==='mode'?'cartesian':'2',textContent:'',addEventListener(){},on(){}});
 return els.get(id);
}
const context=vm.createContext({document:{getElementById:el},Plotly:{react(){return Promise.resolve()}}});
const html=fs.readFileSync('application/frontend/plots/gw_01_graph_products.html','utf8');
assert(html.includes('plotly-3.3.1.min.js'));
vm.runInContext(html.match(/<script>([\s\S]*?)<\/script>/)[1],context);
let checks=0;
for(let n=2;n<=5;n++)for(let m=2;m<=5;m++)for(let mode of ['cartesian','direct','strong']){
 const r=JSON.parse(vm.runInContext('JSON.stringify(pathProduct('+n+','+m+','+JSON.stringify(mode)+'))',context));
 const cart=(n-1)*m+n*(m-1),diag=2*(n-1)*(m-1);
 assert.strictEqual(r.vertices.length,n*m);
 assert.strictEqual(r.edges.length,mode==='cartesian'?cart:mode==='direct'?diag:cart+diag);
 assert.strictEqual(r.components,mode==='direct'?2:1);
 for(let i=0;i<r.vertices.length;i++){
  const v=r.vertices[i],a=(v.i===1||v.i===n)?1:2,b=(v.j===1||v.j===m)?1:2;
  assert.strictEqual(r.neighbors[i].length,mode==='cartesian'?a+b:mode==='direct'?a*b:a+b+a*b);
  for(const j of r.neighbors[i])assert(r.neighbors[j].includes(i));
 }
 checks++;
}
console.log('PASS',checks,'actual Plotly figure model configurations');
