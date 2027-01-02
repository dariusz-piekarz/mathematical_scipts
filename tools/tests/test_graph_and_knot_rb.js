/* Independent reference-set and invariant checks on the actual embedded renderer engine. */
const fs=require('fs'),vm=require('vm'),assert=require('assert'),path=require('path');
const root=process.argv[2]||process.cwd();
const src=fs.readFileSync(path.join(root,'application/frontend/plots/gw_02_red_black.html'),'utf8');
const engine=src.split('/* Engine:')[1].split('/* UI */')[0];
const code='/* Engine:'+engine+'\nthis.RBTree=RBTree;';
const ctx=vm.createContext({});vm.runInContext(code,ctx);
let state=20261224,count=0,caseCounts={};
function random(){state=(Math.imul(state,1664525)+1013904223)>>>0;return state/2**32}
function verify(t,model,op){
 const arr=Array.from(t.keys());assert.deepStrictEqual(arr,[...model].sort((a,b)=>a-b));
 const q=t.valid();assert(q.ok,q.errors.join(','));
 assert(q.count===model.size);
 if(q.count)assert(q.h<=2*Math.log2(q.count+1)-1+1e-10);
 for(const frame of t.frames){let key=frame.msg.match(/Przypadek \d(?: \(lustrzany\))?/);if(key)caseCounts[op+":"+key[0]]=(caseCounts[op+":"+key[0]]||0)+1}
 count++;
}
for(let j=0;j<180;j++){
 const t=new ctx.RBTree(),model=new Set();
 for(let i=0;i<30;i++){
  const k=Math.floor(random()*23)-11;
  if(random()<.54){assert(t.insert(k)===!model.has(k));model.add(k);verify(t,model,'insert')}
  else{assert(t.remove(k)===model.has(k));model.delete(k);verify(t,model,'delete')}
 }
}
for(const seq of [[30,10,20],[10,30,20],[20,10,30],[50,30,70,20,40,60,80,65]]){
 const t=new ctx.RBTree(),model=new Set();
 for(const x of seq){t.insert(x);model.add(x);verify(t,model,"insert")}
 for(const x of seq){t.remove(x);model.delete(x);verify(t,model,"delete")}
}
assert(count>=5400);
for(const [op,max] of [['insert',3],['delete',4]])for(let i=1;i<=max;i++)for(const mirror of ['', ' (lustrzany)']){let c=op+':Przypadek '+i+mirror;assert(caseCounts[c]>0,c)}
console.log('PASS',count,'independent set/invariant/height checks');console.log(caseCounts);
