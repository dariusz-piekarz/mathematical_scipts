#!/usr/bin/env node
// Read-only impact graph; no audit acceptance is derived.
import { execFileSync } from 'node:child_process';
import { readFileSync } from 'node:fs';
import { pathToFileURL } from 'node:url';
import { resolve } from 'node:path';
import { extract } from './audit_unit_extract.mjs';

function buildGraph(snapshots, confirmed=[], bridge=null){
 const nodes=[], edges=[], unresolved=[], diagnostics=[], labels=new Map(), byId=new Map(), contexts=new Map();
 if(!snapshots.length)throw Error("empty snapshot scope");
 const revision=snapshots[0].revision, version=snapshots[0].parser_version;
 if(!revision||!version)throw Error("missing snapshot identity");
 function node(n){if(byId.has(n.id))throw Error("duplicate node "+n.id);nodes.push(n);byId.set(n.id,n);}
 for(const s of snapshots){
  if(s.revision!==revision||s.parser_version!==version)throw Error("mixed revisions or parser versions");
  if(contexts.has(s.path))throw Error("duplicate chapter "+s.path);
  const c="context:"+s.path;contexts.set(s.path,c);
  node({id:c,path:s.path,kind:"context",source_blob:s.source_blob});
  for(const u of s.units)node({id:u.occurrence_id,path:s.path,kind:u.kind,source_blob:s.source_blob});
  for(const d of s.diagnostics??[])diagnostics.push({path:s.path,...d});
  for(const u of s.units){
   // A parent includes the bytes of its children, and each unit may depend on local conventions.
   edges.push({from:u.occurrence_id,to:c,type:"unknown",origin:"local_context_candidate"});
   if(u.parent_occurrence!==null){
    if(!byId.has(u.parent_occurrence)||byId.get(u.parent_occurrence).path!==s.path)throw Error("invalid parent");
    edges.push({from:u.parent_occurrence,to:u.occurrence_id,type:"unknown",origin:"lexical_containment"});
   }
  }
  for(const cmd of s.commands.filter(c=>c.command==="label")){
   const owner=cmd.owner??c;
   if(!byId.has(owner)||byId.get(owner).path!==s.path)throw Error("invalid label owner");
   if(!labels.has(cmd.value))labels.set(cmd.value,[]);
   labels.get(cmd.value).push(owner);
  }
 }
 const canonical=new Map();
 if(bridge!==null){
  if(bridge.revision!==revision||bridge.parser_version!==version||
     JSON.stringify([...bridge.scope].sort())!==JSON.stringify([...contexts.keys()].sort()))
    throw Error("resolver bridge snapshot mismatch");
  for(const d of bridge.decisions){
    const c=byId.get(contexts.get(d.path));
    if(!c||c.source_blob!==d.source_blob)throw Error("resolver source mismatch");
    const k=JSON.stringify([d.path,d.offset_bytes,d.command,d.target]);
    if(canonical.has(k))throw Error("duplicate resolver decision");
    if(d.to!==null&&(!byId.has(d.to)||d.reason!=="canonical_reference_candidate"))
      throw Error("invalid resolver target");
    canonical.set(k,d);
  }
 }
 for(const s of snapshots)for(const cmd of s.commands.filter(c=>c.command!=="label")){
  const from=cmd.owner??contexts.get(s.path);
  if(!byId.has(from)||byId.get(from).path!==s.path)throw Error("invalid reference owner");
  if(bridge!==null){
   const k=JSON.stringify([s.path,cmd.range_bytes[0],cmd.command,cmd.value]);
   const d=canonical.get(k);
   if(d?.to)edges.push({from,to:d.to,type:"unknown",origin:"canonical_reference_candidate",target:cmd.value,canonical_status:d.canonical_status});
   else unresolved.push({from,target:cmd.value,command:cmd.command,reason:d?.reason??"missing_canonical_decision"});
   continue;
  }
  const targets=labels.get(cmd.value)??[];
  // Qualified targets require the Atlas resolver, not suffix matching.
  if(cmd.command==="atlasref"||targets.length!==1){
   unresolved.push({from,target:cmd.value,command:cmd.command,reason:cmd.command==="atlasref"?"qualified_resolver_required":targets.length?"ambiguous_label":"target_outside_scope_or_missing"});
  }else{
   edges.push({from,to:targets[0],type:"unknown",origin:"literal_reference_candidate",target:cmd.value});
  }
 }
 const types=new Set(["proof","definition","notation","compilation","thematic"]);
 for(const e of confirmed){
  if(!byId.has(e.from)||!byId.has(e.to)||!types.has(e.type)||typeof e.evidence!=="string"||!e.evidence.trim())throw Error("invalid typed edge");
  if(e.revision!==revision)throw Error("typed edge revision mismatch");
  edges.push({from:e.from,to:e.to,type:e.type,origin:"supplied_typed_evidence",evidence:e.evidence});
 }
 // A reviewed typed edge does not silently erase separately found candidate edges.
 return {revision,parser_version:version,nodes,edges,unresolved,diagnostics,scope:[...contexts.keys()],resolver_mode:bridge===null?"literal_candidates":"canonical_bridge",registry_evidence:bridge?.registry_evidence??null,dependency_coverage:"unverified",limitations:"Supplied chapters only. Literal references and containment are candidates. Typed evidence is supplied, not independently verified. Qualified aliases and implicit dependencies require resolution."};
}

function impact(graph,seeds){
 const byId=new Map(graph.nodes.map(n=>[n.id,n]));
 const incoming=new Map();
 for(const e of graph.edges){if(!incoming.has(e.to))incoming.set(e.to,[]);incoming.get(e.to).push(e);}
 const queue=[],seen=new Set(),results=new Map();
 const valid=new Set(["mathematical","technical","uncertain"]);
 function push(id,mode,seed,path){
  const k=JSON.stringify([id,mode,seed]);
  if(seen.has(k))return;
  seen.add(k);queue.push({id,mode,seed,path});
  if(!results.has(id))results.set(id,{id,path:byId.get(id).path,kind:byId.get(id).kind,modes:new Set(),reasons:[]});
  const r=results.get(id);r.modes.add(mode);r.reasons.push({seed,mode,chain:path});
 }
 for(const s of seeds){
  if(!byId.has(s.id)||!valid.has(s.mode))throw Error("invalid seed");
  push(s.id,s.mode,s.id,[]);
 }
 for(let i=0;i<queue.length;i++){
  const q=queue[i];
  for(const e of incoming.get(q.id)??[]){
   if(e.type==="thematic")continue;
   let mode;
   if(e.type==="compilation")mode="technical";
   else if(e.type==="unknown")mode="uncertain";
   else if(q.mode==="technical")continue;
   else mode=q.mode;
   push(e.from,mode,q.seed,[...q.path,{from:e.from,to:e.to,type:e.type,origin:e.origin}]);
  }
 }
 return {revision:graph.revision,review_queue:[...results.values()].map(r=>({...r,modes:[...r.modes].sort()})),unresolved_references:graph.unresolved,diagnostics:graph.diagnostics,dependency_coverage:"unverified",outside_queue:"not assessed",automatic_status_changes:false};
}

function logicalCycles(graph){
 const adj=new Map(graph.nodes.map(n=>[n.id,[]]));
 for(const e of graph.edges)if(e.type==="proof"||e.type==="definition")adj.get(e.from).push(e.to);
 // Kosaraju with iterative traversal to avoid recursion depth.
 const visited=new Set(),order=[];
 for(const start of adj.keys()){
  if(visited.has(start))continue;
  visited.add(start);const stack=[[start,0]];
  while(stack.length){
   const f=stack.at(-1),ns=adj.get(f[0]);
   if(f[1]<ns.length){const n=ns[f[1]++];if(!visited.has(n)){visited.add(n);stack.push([n,0]);}}
   else{order.push(f[0]);stack.pop();}
  }
 }
 const rev=new Map(graph.nodes.map(n=>[n.id,[]]));
 for(const [a,bs] of adj)for(const b of bs)rev.get(b).push(a);
 const done=new Set(),cycles=[];
 for(const start of order.reverse()){
  if(done.has(start))continue;
  const stack=[start],component=[];done.add(start);
  while(stack.length){const a=stack.pop();component.push(a);for(const b of rev.get(a))if(!done.has(b)){done.add(b);stack.push(b);}}
  if(component.length>1||adj.get(start).includes(start))cycles.push(component.sort());
 }
 return {components:cycles,coverage:"supplied_typed_proof_and_definition_edges_only",absence_does_not_establish_acyclicity:true};
}

function comparisonSeeds(diff,before,after){
 if(diff.before.revision!==before.revision||diff.after.revision!==after.revision||
    diff.parser_version!==before.parser_version||diff.parser_version!==after.parser_version)throw Error("comparison/graph snapshot mismatch");
 const old=new Map(before.nodes.map(n=>[n.id,n])),next=new Map(after.nodes.map(n=>[n.id,n]));
 for(const [side,nodes] of [[diff.before,old],[diff.after,next]]){
   const ctx=nodes.get("context:"+side.path);
   if(!ctx||ctx.source_blob!==side.blob)throw Error("comparison/graph source mismatch");
 }
 const a=new Map(),b=new Map();
 function add(map,nodes,id,reason){
  if(!nodes.has(id))throw Error("comparison occurrence missing in graph");
  if(!map.has(id))map.set(id,{id,mode:"uncertain",reasons:[]});
  if(!map.get(id).reasons.includes(reason))map.get(id).reasons.push(reason);
 }
 for(const m of [...diff.matches,...diff.candidates]){
   if(!m.content_equal||m.location_changed||!m.kind_equal){
     const reason=!m.content_equal?"changed_bytes":!m.kind_equal?"changed_kind":"changed_location";
     add(a,old,m.before,reason);add(b,next,m.after,reason);
   }
 }
 for(const id of diff.unmatched_before)add(a,old,id,"unmatched_old_occurrence");
 for(const id of diff.unmatched_after)add(b,next,id,"unmatched_new_occurrence");
 if(!diff.outside_context_equal||diff.before.path!==diff.after.path||diff.before.book!==diff.after.book){
   add(a,old,"context:"+diff.before.path,"changed_or_moved_local_context");
   add(b,next,"context:"+diff.after.path,"changed_or_moved_local_context");
 }
 return {before:[...a.values()],after:[...b.values()],cross_revision_identity:"unverified",external_context:"unverified"};
}

function selfTest(){
 const cases=[],check=(name,value)=>{if(!value)throw Error(name);cases.push(name);};
 const u=(id,kind="proof",parent=null)=>({occurrence_id:id,kind,parent_occurrence:parent});
 const l=(value,owner)=>({command:"label",value,owner});
 const r=(value,owner,command="ref")=>({command,value,owner});
 const s=(path,units,commands=[],revision="r")=>({path,revision,parser_version:"p",source_blob:"b",units,commands,diagnostics:[]});
 const e=(from,to,type)=>({from,to,type,revision:"r",evidence:"fixture"});
 const a=s("a",[u("A","definition"),u("B"),u("C"),u("D"),u("E"),u("F")],[l("x","A"),r("x","F"),r("missing","F"),r("KAT::x","F","atlasref")]);
 const g=buildGraph([a],[e("B","A","proof"),e("C","B","definition"),e("D","C","compilation"),e("E","C","thematic")]);
 const out=impact(g,[{id:"A",mode:"mathematical"}]);
 const modes=id=>out.review_queue.find(q=>q.id===id)?.modes??[];
 check("transitive logical propagation",modes("C").includes("mathematical"));
 check("compilation separates technical",modes("D").includes("technical")&&!modes("D").includes("mathematical"));
 check("thematic not propagated",modes("E").length===0);
 check("literal reference uncertain",modes("F").includes("uncertain"));
 check("unresolved explicit",g.unresolved.length===2);
 check("outside queue not safe",out.outside_queue==="not assessed"&&out.dependency_coverage==="unverified");
 check("context seeds propagate",impact(g,[{id:"context:a",mode:"uncertain"}]).review_queue.length===7);
 check("technical seed not logical",!impact(g,[{id:"A",mode:"technical"}]).review_queue.some(q=>q.id==="B"));
 check("explanation chain",out.review_queue.find(q=>q.id==="C").reasons[0].chain.length===2);
 check("no status updates",out.automatic_status_changes===false);
 const cyc=buildGraph([a],[e("B","A","proof"),e("A","B","definition"),e("C","C","thematic")]);
 check("logical cycle detected",JSON.stringify(logicalCycles(cyc).components)==='[["A","B"]]');
 check("cycle propagation terminates",impact(cyc,[{id:"A",mode:"mathematical"}]).review_queue.length<=cyc.nodes.length);
 check("self dependency detected",logicalCycles(buildGraph([a],[e("A","A","proof")])).components.length===1);
 const duplicate=buildGraph([a,s("b",[u("G")],[l("x","G")])]);
 check("duplicate labels unresolved",duplicate.unresolved.some(x=>x.reason==="ambiguous_label"));
 check("qualified not guessed",duplicate.unresolved.some(x=>x.reason==="qualified_resolver_required"));
 let rejected=false;try{buildGraph([a,s("b",[u("G")],[],"different")]);}catch{rejected=true;}
 check("mixed commit rejected",rejected);
 rejected=false;try{buildGraph([a],[{...e("A","B","proof"),revision:"old"}]);}catch{rejected=true;}
 check("stale edge rejected",rejected);
 const oldGraph=buildGraph([s("a",[u("A"),u("deleted")])]);
 const newGraph=buildGraph([s("a",[u("Z")],[],"r2")]);
 const diff={parser_version:"p",before:{revision:"r",path:"a",book:"b",blob:"b"},after:{revision:"r2",path:"a",book:"b",blob:"b"},matches:[{before:"A",after:"Z",content_equal:false,kind_equal:true,location_changed:false}],candidates:[],unmatched_before:["deleted"],unmatched_after:[],outside_context_equal:false};
 const seedPair=comparisonSeeds(diff,oldGraph,newGraph);
 check("removed old occurrence remains a seed",seedPair.before.some(x=>x.id==="deleted"));
 check("changed unit seeded in both revisions",seedPair.before.some(x=>x.id==="A")&&seedPair.after.some(x=>x.id==="Z"));
 check("changed context seeded in both revisions",seedPair.before.some(x=>x.id==="context:a")&&seedPair.after.some(x=>x.id==="context:a"));
 rejected=false;try{comparisonSeeds({...diff,after:{...diff.after,blob:"bad"}},oldGraph,newGraph);}catch{rejected=true;}
 check("comparison source mismatch rejected",rejected);
 const canonicalSource=s("a",[u("A"),u("B")],[{...r("OLD-01::x","B","atlasref"),range_bytes:[10,20]}]);
 const bridge={revision:"r",parser_version:"p",scope:["a"],decisions:[{path:"a",source_blob:"b",offset_bytes:10,command:"atlasref",target:"OLD-01::x",to:"A",reason:"canonical_reference_candidate",canonical_status:"alias_resolved"}]};
 const bridged=buildGraph([canonicalSource],[],bridge);
 check("canonical alias is candidate not proof",bridged.edges.some(e=>e.from==="B"&&e.to==="A"&&e.type==="unknown"&&e.origin==="canonical_reference_candidate"));
 check("missing bridge decision unresolved",buildGraph([canonicalSource],[],{...bridge,decisions:[]}).unresolved[0].reason==="missing_canonical_decision");
 rejected=false;try{buildGraph([canonicalSource],[],{...bridge,revision:"old"});}catch{rejected=true;}
 check("stale resolver snapshot rejected",rejected);
 rejected=false;try{buildGraph([canonicalSource],[],{...bridge,decisions:[{...bridge.decisions[0],source_blob:"bad"}]});}catch{rejected=true;}
 check("resolver blob mismatch rejected",rejected);
 check("determinism",JSON.stringify(impact(g,[{id:"A",mode:"mathematical"}]))===JSON.stringify(out));
 return cases;
}

export function fromGit(root,ref,paths,confirmed=[],bridge=null){
 const revision=execFileSync('git',['-C',root,'rev-parse','--verify','--end-of-options',ref+'^{commit}']).toString().trim();
 return buildGraph(paths.map(path=>extract(root,revision,path)),confirmed,bridge);
}
if(process.argv[1]&&pathToFileURL(resolve(process.argv[1])).href===import.meta.url){
 try{
  const args=process.argv.slice(2);
  if(args.length===1&&args[0]==='--self-test'){
   const cases=selfTest();console.log(JSON.stringify({passed:cases.length,cases},null,2));
  }else{
   if(args.length<3||args.length>5)throw Error('usage: node tools/audit_unit_impact.mjs ROOT REF REQUEST_JSON [EDGES_JSON|-] [BRIDGE_JSON] | --self-test');
   const [root,ref,requestFile,edgesFile,bridgeFile]=args;
   const request=JSON.parse(readFileSync(requestFile,'utf8'));
   const graph=fromGit(root,ref,request.paths,edgesFile&&edgesFile!=='-'?JSON.parse(readFileSync(edgesFile,'utf8')):[],bridgeFile?JSON.parse(readFileSync(bridgeFile,'utf8')):null);
   console.log(JSON.stringify({graph,impact:impact(graph,request.seeds??[]),logical_cycles:logicalCycles(graph)},null,2));
  }
 }catch(e){console.error('audit_unit_impact: '+e.message);process.exitCode=2;}
}
export { buildGraph, impact, logicalCycles, comparisonSeeds, selfTest };
