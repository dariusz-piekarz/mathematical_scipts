const fs=require('fs'),vm=require('vm'),assert=require('assert'),path=require('path');
const root=process.argv[2]||process.cwd();
const src=fs.readFileSync(path.join(root,'application/frontend/plots/gw_bst.html'),'utf8');
const code=src.split('<script>let root=null')[1].split('function draw()')[0];
const ctx=vm.createContext({});
vm.runInContext('let root=null'+code+'\nthis.api={insert:(k)=>root=insert(root,k),remove:(k)=>root=del(root,k),find,keys:()=>{let a=[];function go(n){if(n){go(n.l);a.push(n.v);go(n.r)}}go(root);return a}};',ctx);
let st=20261224;function rnd(){st=(Math.imul(st,1664525)+1013904223)>>>0;return st/2**32}
let model=new Set(),a=ctx.api;
for(let i=0;i<150;i++){
 let k=Math.floor(rnd()*31)-15;
 if(rnd()<.55){a.insert(k);model.add(k)}else{a.remove(k);model.delete(k)}
 assert.deepStrictEqual(Array.from(a.keys()),[...model].sort((a,b)=>a-b));
 assert(a.find(k).found===model.has(k));
}
console.log("PASS 150 reference-set checks on existing interactive BST engine")
