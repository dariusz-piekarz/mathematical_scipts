'use strict';
const fs = require('fs'), vm = require('vm'), assert = require('assert');
const dir='application/frontend/plots/';
function load(name) {
  const elements=new Map(), stub=(id)=> {
    if(!elements.has(id))elements.set(id,{value:'0',textContent:'',add(){},append(){},on(){}});
    return elements.get(id);
  };
  const ctx=vm.createContext({document:{getElementById:stub,createElement:()=>stub('created')},Option:class{},Plotly:{react(){}},clearInterval(){},setInterval(){return 1;}});
  const html=fs.readFileSync(dir+name,'utf8');
  assert(html.includes('src="plotly-3.3.1.min.js"'));
  vm.runInContext(html.match(/<script>([\s\S]*?)<\/script>/)[1],ctx);
  return {ctx,stub,run:code=>JSON.parse(vm.runInContext('JSON.stringify('+code+')',ctx))};
}
const d=load('gw_dijkstra.html'), E=d.run('E'), n=d.run('N.length');
let dcount=0;
for(let s=0;s<n;s++){
  const ref=Array(n).fill(Infinity);ref[s]=0;
  for(let k=0;k<n-1;k++)for(const [a,b,w] of E){
    ref[b]=Math.min(ref[b],ref[a]+w);ref[a]=Math.min(ref[a],ref[b]+w);
  }
  vm.runInContext('start.value='+s+';build()',d.ctx);
  const frames=d.run('frames');
  assert.deepStrictEqual(frames[frames.length-1].labels,ref);
  for (let k=1;k<frames.length;k++){
    const f=frames[k];assert.strictEqual(f.done.length,k);
    assert.strictEqual(f.labels[f.done[k-1]],ref[f.done[k-1]]);
    for(const v of f.done)assert.strictEqual(f.labels[v],ref[v]);
    dcount++;
  }
}
const a=load('gw_astar.html'), {W,H,S,T}=a.run('({W,H,S,T})');
vm.runInContext('draw=()=>{}',a.ctx);
function bfs(wall){
  const ds=Array(W*H).fill(-1),q=[S];ds[S]=0;
  for(let k=0;k<q.length;k++){
    const v=q[k],x=v%W,y=Math.floor(v/W);
    for(const [dx,dy] of [[1,0],[-1,0],[0,1],[0,-1]]){
      const X=x+dx,Y=y+dy,u=Y*W+X;
      if(X<0||X>=W||Y<0||Y>=H||wall.has(u)||ds[u]>=0)continue;
      ds[u]=ds[v]+1;q.push(u);
    }
  }return ds[T];
}
let seed=246813579;
const rand=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);
let count=0, reachable=0, unreachable=0;
const original=a.run('[...wall]');
for(let j=0;j<122;j++){
  const wall=new Set(j===0?original:j===1?[]:Array.from({length:W*H},(_,i)=>i).filter(i=>i!==S&&i!==T&&rand()<(j%2?0.12:0.46)));
  const expected=bfs(wall);
  for(let mode=0;mode<3;mode++){
    a.stub('mode').value=String(mode);
    vm.runInContext('wall.clear();for(const i of '+JSON.stringify([...wall])+')wall.add(i);reset();for(let i=0;i<2*W*H&&!finished;i++)step();',a.ctx);
    const r=a.run('({finished,g:g[T],path:[...path],wall:[...wall]})');
    assert(r.finished);
    if(expected<0){assert.strictEqual(r.path.length,0);unreachable++;}
    else{
      assert.strictEqual(r.g,expected);assert.strictEqual(r.path.length,expected+1);
      assert.strictEqual(r.path[0],T);assert.strictEqual(r.path.at(-1),S);
      r.path.forEach((v,i)=>{assert(!wall.has(v));if(i)assert.strictEqual(Math.abs(v%W-r.path[i-1]%W)+Math.abs(Math.floor(v/W)-Math.floor(r.path[i-1]/W)),1);});
      reachable++;
    }
    count++;
  }
}
console.log('PASS',dcount,'Dijkstra stage checks;',count,'A* / Dijkstra independent BFS checks;',reachable,'reachable,',unreachable,'unreachable');
function bestPath(edges,start,target){
  let best=Infinity;
  function walk(v,visited,c){if(v===target){best=Math.min(best,c);return;}for(const [u,w,k] of edges){if(u===v&&!visited.has(w)){walk(w,new Set([...visited,w]),c+k);}}}
  walk(start,new Set([start]),0);return best;
}
function astar(edges,h,reopen){
  let g=[0,Infinity,Infinity,Infinity],open=new Set([0]),closed=new Set();
  while(open.size){
    const u=[...open].sort((a,b)=>g[a]+h[a]-g[b]-h[b])[0];open.delete(u);
    if(u===3)return g[u];closed.add(u);
    for(const [a,b,w] of edges)if(a===u&&(reopen||!closed.has(b))&&g[u]+w<g[b]){g[b]=g[u]+w;closed.delete(b);open.add(b);}
  }return Infinity;
}
const negative=[[0,1,2],[0,2,5],[2,1,-4],[1,3,2]];
assert.strictEqual(bestPath(negative,0,3),3);assert.strictEqual(astar(negative,[0,0,0,0],false),4);
const inconsistent=[[0,1,4],[0,2,2],[2,1,1],[1,3,10],[2,3,30]],heuristic=[0,0,10,0];
for(let i=0;i<4;i++)assert(heuristic[i]<=bestPath(inconsistent,i,3));
assert(heuristic[2]>1+heuristic[1]);
assert.strictEqual(bestPath(inconsistent,0,3),13);assert.strictEqual(astar(inconsistent,heuristic,false),14);assert.strictEqual(astar(inconsistent,heuristic,true),13);
console.log('PASS directed negative-weight and inconsistent-heuristic counterexamples');
