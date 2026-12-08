#!/usr/bin/env node
// Coordination proposals only; no remote lock, no mutation.
import { execFileSync } from 'node:child_process';
import { readFileSync } from 'node:fs';
import { pathToFileURL } from 'node:url';
import { resolve } from 'node:path';
const LEDGER='catalog/work_assignments.json';

// Only explicit book-owned draft namespaces, not archives or other sources.
function draftPath(p,book){
 return typeof p==="string"&&p.endsWith(".tex")&&
  (p.startsWith("drafts/pl/"+book+"/")||p.startsWith("sources/pl/"+book+"_candidate/"))&&
  p.split("/").length===4;
}
function draftLike(p){return /^(drafts|sources)\/pl\/.*\.tex$/.test(p);}
function validActivation(a,snapshot){
 const pairs=a.activations??[];
 if(!Array.isArray(pairs))throw Error("invalid activations");
 const sources=new Set(),targets=new Set();
 for(const x of pairs){
  if(!x||!a.drafts?.includes(x.draft)||!a.new_chapters.includes(x.target)||
     !x.target.startsWith("chapters/pl/"+a.book+"/")||
     !a.files.includes("catalog/books.json")||
     typeof x.draft_blob!=="string"||!x.draft_blob||
     sources.has(x.draft)||targets.has(x.target))throw Error("invalid activation pair");
  sources.add(x.draft);targets.add(x.target);
 }
}
function validateState(state,snapshot){
 if(state.schema_version!==1||!Array.isArray(state.active)||!Number.isSafeInteger(state.generation)||state.generation<0)throw Error("invalid state");
 const ids=new Set(),paths=new Set();
 for(const a of state.active){
  if(typeof a.id!=="string"||!a.id.trim()||typeof a.owner!=="string"||!a.owner.trim()||
     typeof a.book!=="string"||!a.book.trim()||ids.has(a.id)||!Array.isArray(a.paths)||!a.paths.length)throw Error("invalid active assignment");
  ids.add(a.id);
  if(![a.chapters,a.new_chapters,a.files].every(Array.isArray)||
     JSON.stringify([...a.paths].sort())!==JSON.stringify([...a.chapters,...a.new_chapters,...a.files,...(a.new_reports??[]),...(a.drafts??[]),...(a.new_drafts??[])].sort())||
     !a.files.includes(a.plan))throw Error("invalid active scope classification");
  for(const p of a.paths){
   if(typeof p!=="string"||!p||p.startsWith("/")||p.includes("\\")||p.split("/").some(s=>!s||s==="."||s==="..")||p.startsWith(".git/")||p===snapshot.ledger_path||paths.has(p))throw Error("overlapping or invalid active scope");
   paths.add(p);
  }
  if(a.book!=="infrastructure"&&!snapshot.books.includes(a.book))throw Error("unknown active book");
  if(a.book==="infrastructure"&&(a.chapters.length||a.new_chapters.length))throw Error("invalid infrastructure scope");
  if(!Array.isArray(a.new_reports??[])||(a.new_reports??[]).some(p=>!p.startsWith("audits/"+a.book+"/")||!p.endsWith(".md")))throw Error("invalid report scope");
  if(![a.drafts??[],a.new_drafts??[]].every(Array.isArray)||
    [...(a.drafts??[]),...(a.new_drafts??[])].some(p=>a.book==="infrastructure"||!draftPath(p,a.book)))throw Error("invalid draft scope");
  if(a.files.some(p=>p.startsWith("chapters/pl/")||draftLike(p)))throw Error("chapter or draft disguised as extra file");
  validActivation(a,snapshot);
 }
}
function transition(state, request, snapshot){
 validateState(state,snapshot);
 const fail=m=>{throw Error(m)};
 const str=(v,n)=>{if(typeof v!=="string"||!v.trim())fail("invalid "+n);return v};
 const path=p=>{str(p,"path");if(p.startsWith("/")||p.includes("\\")||p.split("/").some(s=>!s||s==="."||s==="..")||p.startsWith(".git/"))fail("invalid path "+p);return p};
 const list=(a,n)=>{if(!Array.isArray(a)||new Set(a).size!==a.length)fail("invalid "+n);return a.map(path).sort()};
 if(state.schema_version!==1||!Array.isArray(state.active)||!Number.isSafeInteger(state.generation)||state.generation<0)fail("invalid state");
 if(request.expected_revision!==snapshot.revision||request.expected_generation!==state.generation)fail("stale revision or generation");
 const reserved=snapshot.ledger_path;
 const active=state.active.map(a=>({...a,paths:[...a.paths]}));
 const ids=new Set(),occupied=new Map();
 for(const a of active){
  str(a.id,"id");str(a.owner,"owner");str(a.book,"book");
  if(ids.has(a.id))fail("duplicate assignment");ids.add(a.id);
  for(const p of list(a.paths,"active paths")){
   if(p===reserved||occupied.has(p))fail("overlapping or invalid active assignment "+p);
   occupied.set(p,a.id);
  }
 }
 const id=str(request.id,"id"), actor=str(request.actor,"actor");
 const existing=active.find(a=>a.id===id);
 if(request.action==="acquire"){
  if(existing)fail("assignment already exists");
  const book=str(request.book,"book");
  const chapters=list(request.chapters??[],"chapters");
  const newPaths=list(request.new_chapters??[],"new chapters");
  const extra=list(request.files??[],"files");
  const reports=list(request.new_reports??[],"new reports");
  const drafts=list(request.drafts??[],"drafts");
  const newDrafts=list(request.new_drafts??[],"new drafts");
  const all=[...chapters,...newPaths,...extra,...reports,...drafts,...newDrafts].sort();
  if(!all.length||new Set(all).size!==all.length)fail("empty or duplicate scope");
  if(book!=="infrastructure"&&!snapshot.books.includes(book))fail("unknown book");
  if(book==="infrastructure"&&(chapters.length||newPaths.length))fail("infrastructure cannot own chapter content");
  for(const p of chapters)if(snapshot.chapter_owners[p]!==book)fail("wrong chapter owner "+p);
  for(const p of newPaths)if(!/^chapters\/pl\/[^/]+\/[^/]+\.tex$/.test(p)||Object.hasOwn(snapshot.blobs,p)||Object.hasOwn(snapshot.chapter_owners,p))fail("new chapter already exists or invalid "+p);
  for(const p of reports)if(!p.startsWith("audits/"+book+"/")||!p.endsWith(".md")||Object.hasOwn(snapshot.blobs,p))fail("invalid new report "+p);
  for(const p of drafts)if(book==="infrastructure"||!draftPath(p,book)||!Object.hasOwn(snapshot.blobs,p)||Object.hasOwn(snapshot.chapter_owners,p))fail("invalid existing draft "+p);
  for(const p of newDrafts)if(book==="infrastructure"||!draftPath(p,book)||Object.hasOwn(snapshot.blobs,p)||Object.hasOwn(snapshot.chapter_owners,p))fail("invalid new draft "+p);
  for(const p of extra)if(p.startsWith("chapters/pl/")||draftLike(p)||p===reserved||!Object.hasOwn(snapshot.blobs,p))fail("invalid existing extra file "+p);
  for(const p of all)if(occupied.has(p))fail("scope conflict "+p);
  const assignment={id,owner:actor,book,paths:all,chapters,new_chapters:newPaths,files:extra,new_reports:reports,drafts,new_drafts:newDrafts,activations:request.activations??[],plan:str(request.plan,"plan"),acquired_revision:snapshot.revision};
  validActivation(assignment,snapshot);
  for(const x of assignment.activations)if(snapshot.blobs[x.draft]!==x.draft_blob)fail("stale activation source "+x.draft);
  active.push(assignment);
  if(!Object.hasOwn(snapshot.blobs,request.plan)||!all.includes(request.plan))fail("plan must exist and be reserved");
 }else if(request.action==="amend"){
  if(!existing||existing.owner!==actor)fail("assignment owner mismatch");
  const reason=str(request.reason,"reason");
  // Full desired scope, not an implicit release/acquire sequence.
  // Reuse acquisition validation on an in-memory state excluding this
  // assignment only. Other assignments remain reserved throughout.
  const scope=request.scope;
  const fields=["chapters","new_chapters","files","new_reports","drafts","new_drafts","activations"];
  if(!scope||typeof scope!=="object"||Array.isArray(scope)||
     Object.keys(scope).some(k=>!fields.includes(k))||
     !fields.every(k=>Array.isArray(scope[k])))fail("explicit complete scope required");
  const otherState={...state,active:state.active.filter(a=>a.id!==id)};
  const proposed=transition(otherState,{...scope,action:"acquire",id,actor,book:existing.book,
     plan:existing.plan,expected_revision:snapshot.revision,expected_generation:state.generation},snapshot);
  const next=proposed.active.find(a=>a.id===id);
  const removed=existing.paths.filter(p=>!next.paths.includes(p)).sort();
  const added=next.paths.filter(p=>!existing.paths.includes(p)).sort();
  if(JSON.stringify(removed)!==JSON.stringify(list(request.release_paths,"explicit release paths")))fail("release scope mismatch");
  const all=[...new Set([...existing.paths,...next.paths])].sort();
  const expected=request.expected_blobs;
  if(!expected||typeof expected!=="object"||Array.isArray(expected)||
     JSON.stringify(Object.keys(expected).sort())!==JSON.stringify(all)||
     all.some(p=>expected[p]!== (snapshot.blobs[p]??null)))fail("amend stale or incomplete blob scope");
  // Only a completed exact activation may be discharged here. Cancellation,
  // renumbering and changed-byte migration remain separate procedures.
  for(const x of existing.activations??[]){
   if(next.activations.some(y=>y.draft===x.draft&&y.target===x.target&&y.draft_blob===x.draft_blob))continue;
   if(snapshot.chapter_owners[x.target]!==existing.book||snapshot.blobs[x.target]!==x.draft_blob||
      snapshot.blobs[x.draft]!==x.draft_blob||!next.chapters.includes(x.target)||
      !next.drafts.includes(x.draft))fail("unfinished activation cannot be discarded");
  }
  next.acquired_revision=existing.acquired_revision;
  active[active.indexOf(existing)]=next;
  const result={schema_version:1,generation:state.generation+1,active:active.sort((a,b)=>a.id.localeCompare(b.id)),
     last_transition:{action:"amend",id,actor,base_revision:snapshot.revision,reason,added,removed},publication:"proposal_only"};
  validateState(result,snapshot);
  return result;
 }else if(request.action==="transfer"||request.action==="release"){
  if(!existing||existing.owner!==actor)fail("assignment owner mismatch");
  str(request.reason,"reason");
  if(request.action==="transfer")existing.owner=str(request.new_owner,"new owner");
  else active.splice(active.indexOf(existing),1);
 }else fail("unsupported action");
 return {schema_version:1,generation:state.generation+1,active:active.sort((a,b)=>a.id.localeCompare(b.id)),last_transition:{action:request.action,id,actor,base_revision:snapshot.revision},publication:"proposal_only"};
}

function preflight(state, request, snapshot){
 validateState(state,snapshot);
 if(request.expected_revision!==snapshot.revision||request.expected_generation!==state.generation)throw Error("stale revision or generation");
 const a=state.active.find(a=>a.id===request.id);
 if(!a||a.owner!==request.actor)throw Error("assignment owner mismatch");
 const paths=request.changed_paths;
 if(!Array.isArray(paths)||!paths.length||new Set(paths).size!==paths.length)throw Error("invalid changed paths");
 const outside=paths.filter(p=>!a.paths.includes(p)||p===snapshot.ledger_path);
 const ownerConflicts=[...a.chapters,...a.new_chapters].filter(p=>{
  const owner=snapshot.chapter_owners[p];
  if(a.chapters.includes(p))return owner!==a.book;
  return owner!==undefined&&owner!==a.book;
 });
 for(const p of [...(a.drafts??[]),...(a.new_drafts??[])])if(Object.hasOwn(snapshot.chapter_owners,p)||(a.drafts??[]).includes(p)&&!Object.hasOwn(snapshot.blobs,p))ownerConflicts.push(p);
 const stale=paths.filter(p=>!Object.hasOwn(request.expected_blobs,p)||request.expected_blobs[p] !== (snapshot.blobs[p]??null));
 return {revision:snapshot.revision,generation:state.generation,assignment:a.id,outside_scope:outside,stale_paths:stale,owner_conflicts:ownerConflicts,conflict_free:outside.length===0&&stale.length===0&&ownerConflicts.length===0,write_authorized:false,publication:"requires_current_head_and_non_forced_fast_forward",limitations:"Only declared exact paths; shared registry writes need a separate exclusive assignment. No remote lock or identity authentication."};
}

function selfTest(){
 const cases=[],check=(n,b)=>{if(!b)throw Error(n);cases.push(n)},throws=(n,f)=>{let b=false;try{f()}catch{b=true}check(n,b)};
 const ledger="catalog/work_assignments.json",p="chapters/pl/aa/01-x.tex",q="chapters/pl/aa/02-y.tex",plan="plan.md";
 const s={revision:"r",ledger_path:ledger,books:["aa","at"],chapter_owners:{[p]:"aa"},blobs:{[p]:"a",[plan]:"b","registry.json":"c"}};
 const empty={schema_version:1,generation:0,active:[]};
 const req={action:"acquire",id:"a",actor:"chat1",book:"aa",chapters:[p],new_chapters:[q],files:[plan],plan,expected_generation:0,expected_revision:"r"};
 const a=transition(empty,req,s);
 check("reserve existing and new chapter",a.active[0].paths.length===3&&a.generation===1);
 throws("same scope conflict",()=>transition(a,{...req,id:"b",actor:"chat2",expected_generation:1},s));
 throws("stale generation",()=>transition(a,{...req,id:"b"},s));
 throws("stale head",()=>transition(empty,{...req,expected_revision:"old"},s));
 throws("wrong catalog owner",()=>transition(empty,{...req,book:"at"},s));
 throws("infrastructure no chapter editing",()=>transition(empty,{...req,book:"infrastructure"},s));
 throws("new chapter exists",()=>transition(empty,{...req,new_chapters:[p]},s));
 const hand={action:"transfer",id:"a",actor:"chat1",new_owner:"chat2",reason:"handoff",expected_generation:1,expected_revision:"r"};
 const b=transition(a,hand,s);check("explicit transfer",b.active[0].owner==="chat2"&&a.active[0].owner==="chat1");
 throws("old owner cannot release",()=>transition(b,{...hand,action:"release",expected_generation:2},s));
 check("explicit release",transition(b,{...hand,action:"release",actor:"chat2",expected_generation:2},s).active.length===0);
 const pre={id:"a",actor:"chat1",expected_generation:1,expected_revision:"r",changed_paths:[p,q],expected_blobs:{[p]:"a",[q]:null}};
 check("preflight scope and new path",preflight(a,pre,s).conflict_free&&!preflight(a,pre,s).write_authorized);
 check("stale source blob",!preflight(a,{...pre,expected_blobs:{[p]:"old",[q]:null}},s).conflict_free);
 check("outside scope",!preflight(a,{...pre,changed_paths:["registry.json"],expected_blobs:{"registry.json":"c"}},s).conflict_free);
 check("ledger cannot be written through content",!preflight(a,{...pre,changed_paths:[ledger],expected_blobs:{[ledger]:null}},s).conflict_free);
 throws("duplicate active state",()=>transition({...a,active:[...a.active,...a.active]},hand,s));
 throws("preflight rejects invalid ledger",()=>preflight({...a,active:[...a.active,...a.active]},pre,s));
 check("catalog migration blocks editing",!preflight(a,pre,{...s,chapter_owners:{[p]:"at"}}).conflict_free);
 const report="audits/aa/test.md";
 check("reserve new report",transition(empty,{...req,new_reports:[report]},s).active[0].paths.includes(report));
 throws("foreign report rejected",()=>transition(empty,{...req,new_reports:["audits/at/test.md"]},s));
 throws("existing report rejected",()=>transition(empty,{...req,new_reports:[report]},{...s,blobs:{...s.blobs,[report]:"exists"}}));
 const draft="drafts/pl/aa/draft.tex",newDraft="sources/pl/aa_candidate/next.tex";
 const ds={...s,blobs:{...s.blobs,[draft]:"draftblob","catalog/books.json":"catalog"}};
 const dr={...req,drafts:[draft],new_drafts:[newDraft]};
 const da=transition(empty,dr,ds);
 check("existing and new drafts reserved",da.active[0].paths.includes(draft)&&da.active[0].paths.includes(newDraft));
 throws("draft cannot be disguised",()=>transition(empty,{...req,files:[plan,draft]},ds));
 throws("foreign draft rejected",()=>transition(empty,{...req,book:"at",chapters:[],new_chapters:[],drafts:[draft]},ds));
 throws("archive namespace rejected",()=>transition(empty,{...req,new_drafts:["sources/pl/aa_migration_archive/x.tex"]},ds));
 throws("existing draft as new rejected",()=>transition(empty,{...req,new_drafts:[draft]},ds));
 const ar={...dr,files:[plan,"catalog/books.json"],activations:[{draft,target:q,draft_blob:"draftblob"}]};
 check("activation pair reserved",transition(empty,ar,ds).active[0].activations.length===1);
 throws("activation source mismatch",()=>transition(empty,{...ar,activations:[{draft,target:q,draft_blob:"old"}]},ds));
 throws("activation requires catalog scope",()=>transition(empty,{...ar,files:[plan]},ds));
 throws("duplicate draft scope",()=>transition(empty,{...dr,new_drafts:[draft]},ds));
 const scope={chapters:[p],new_chapters:[q],files:[plan,"registry.json"],new_reports:[],drafts:[],new_drafts:[],activations:[]};
 const amend={action:"amend",id:"a",actor:"chat1",reason:"short registry reservation",scope,release_paths:[],expected_revision:"r",expected_generation:1,expected_blobs:{[p]:"a",[q]:null,[plan]:"b","registry.json":"c"}};
 const amended=transition(a,amend,s);
 check("atomic extension preserves chapter and acquisition",amended.active[0].paths.includes(p)&&amended.active[0].paths.includes("registry.json")&&amended.active[0].acquired_revision===a.active[0].acquired_revision&&amended.generation===2);
 check("old state unchanged",!a.active[0].paths.includes("registry.json"));
 const shrink={...amend,expected_generation:2,scope:{...scope,files:[plan]},release_paths:["registry.json"]};
 check("atomic shrink preserves chapter",transition(amended,shrink,s).active[0].paths.includes(p)&&!transition(amended,shrink,s).active[0].paths.includes("registry.json"));
 throws("implicit release rejected",()=>transition(amended,{...shrink,release_paths:[]},s));
 throws("stale amend blob",()=>transition(a,{...amend,expected_blobs:{...amend.expected_blobs,[p]:"changed"}},s));
 throws("incomplete amend scope",()=>transition(a,{...amend,scope:{files:[plan]}},s));
 throws("wrong amend actor",()=>transition(a,{...amend,actor:"foreign"},s));
 throws("plan removal rejected",()=>transition(a,{...amend,scope:{...scope,files:["registry.json"]},release_paths:[plan]},s));
 const secondPlan="other-plan.md";
 const ss={...s,blobs:{...s.blobs,[secondPlan]:"z"}};
 const second=transition(a,{action:"acquire",id:"b",actor:"chat2",book:"at",files:[secondPlan,"registry.json"],plan:secondPlan,expected_revision:"r",expected_generation:1},ss);
 throws("amend cannot take competing reservation",()=>transition(second,{...amend,expected_generation:2},ss));
 const activated=transition(empty,ar,ds);
 const pendingScope={chapters:[p],new_chapters:[q],files:[plan,"catalog/books.json"],drafts:[draft],new_drafts:[newDraft],new_reports:[],activations:[]};
 const pending={action:"amend",id:"a",actor:"chat1",reason:"discharge",scope:pendingScope,release_paths:[],expected_revision:"r",expected_generation:1,expected_blobs:{[p]:"a",[q]:null,[plan]:"b","catalog/books.json":"catalog",[draft]:"draftblob",[newDraft]:null}};
 throws("unfinished activation cannot be dropped",()=>transition(activated,pending,ds));
 const done={...ds,blobs:{...ds.blobs,[q]:"draftblob"},chapter_owners:{...ds.chapter_owners,[q]:"aa"}};
 const discharged=transition(activated,{...pending,scope:{...pendingScope,chapters:[p,q],new_chapters:[]},expected_blobs:{...pending.expected_blobs,[q]:"draftblob"}},done);
 check("completed activation converted to chapter",discharged.active[0].chapters.includes(q)&&discharged.active[0].activations.length===0&&discharged.active[0].drafts.includes(draft));
 check("deterministic",JSON.stringify(transition(empty,req,s))===JSON.stringify(a));
 return cases;
}

function git(root,...args){return execFileSync('git',['-C',root,...args],{maxBuffer:64*1024*1024});}
export function fromGit(root,ref){
 const revision=git(root,'rev-parse','--verify','--end-of-options',ref+'^{commit}').toString().trim();
 const blobs=Object.create(null);
 for(const entry of git(root,'ls-tree','-r','-z',revision).toString('utf8').split('\0')){
  if(!entry)continue;
  const i=entry.indexOf('\t'),[mode,type,sha]=entry.slice(0,i).split(' ');
  if(type==='blob')blobs[entry.slice(i+1)]=sha;
 }
 const catalog=JSON.parse(git(root,'show',revision+':catalog/books.json').toString('utf8'));
 const chapter_owners=Object.create(null);
 for(const b of catalog.books)for(const p of b.chapters){
  if(Object.hasOwn(chapter_owners,p))throw Error('duplicate catalog chapter');
  chapter_owners[p]=b.id;
 }
 if(!Object.hasOwn(blobs,LEDGER))throw Error('coordination ledger not initialized; no active assignments inferred');
 const state=JSON.parse(git(root,'show',revision+':'+LEDGER).toString('utf8'));
 return {state,snapshot:{revision,ledger_path:LEDGER,books:catalog.books.map(b=>b.id),chapter_owners,blobs}};
}
if(process.argv[1]&&pathToFileURL(resolve(process.argv[1])).href===import.meta.url){
 try{
  const args=process.argv.slice(2);
  if(args.length===1&&args[0]==='--self-test'){
   const cases=selfTest();console.log(JSON.stringify({passed:cases.length,cases},null,2));
  }else{
   if(args.length!==4||!['propose','preflight'].includes(args[0]))throw Error('usage: node tools/audit_coordination.mjs propose|preflight ROOT REF REQUEST_JSON');
   const [mode,root,ref,file]=args;
   const {state,snapshot}=fromGit(root,ref);
   const request=JSON.parse(readFileSync(file,'utf8'));
   console.log(JSON.stringify(mode==='propose'?transition(state,request,snapshot):preflight(state,request,snapshot),null,2));
  }
 }catch(e){console.error('audit_coordination: '+e.message);process.exitCode=2;}
}
export {transition,preflight,selfTest};
