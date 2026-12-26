#!/usr/bin/env node
// Inspect actual commit trees. Never mutate the remote branch.
import { execFileSync } from 'node:child_process';
import { readFileSync } from 'node:fs';
import { fileURLToPath, pathToFileURL } from 'node:url';
import { resolve } from 'node:path';
import { fromGit, preflight, transition } from './audit_coordination.mjs';

function inspectChange(base, candidate, parents, changes, state, snapshot, request, nextCatalog){
 if(base!==snapshot.revision||request.expected_revision!==base)throw Error("stale base");
 if(parents.length!==1||parents[0]!==base)throw Error("candidate must have exactly the expected parent");
 if(!changes.length)throw Error("empty commit");
 const paths=changes.map(c=>c.path);
 if(new Set(paths).size!==paths.length)throw Error("duplicate changed path");
 const declared=request.changed_paths;
 if(!Array.isArray(declared)||JSON.stringify([...declared].sort())!==JSON.stringify([...paths].sort()))throw Error("declared scope differs from actual diff");
 const a=state.active.find(a=>a.id===request.id);
 const scope=preflight(state,{...request,changed_paths:paths},snapshot);
 const issues=[];
 for(const c of changes){
   if(!["000000","100644","100755"].includes(c.old_mode)||!["100644","100755"].includes(c.new_mode))issues.push({path:c.path,reason:"deletion_or_nonregular_file_requires_migration_review"});
   if(c.old_mode!=="000000"&&c.old_mode!==c.new_mode)issues.push({path:c.path,reason:"mode_change_requires_review"});
   if(c.old_blob!==(snapshot.blobs[c.path]??null))issues.push({path:c.path,reason:"base_blob_mismatch"});
 }
 // A draft activation is an exact copy, not a simultaneous edit or deletion.
 // Keep the draft and its historical evidence until a separate retirement.
 for(const x of a?.activations??[]){
   const target=changes.find(c=>c.path===x.target);
   if(!target)continue;
   if(snapshot.blobs[x.draft]!==x.draft_blob||
      Object.hasOwn(snapshot.blobs,x.target)||
      target.old_mode!=="000000"||target.new_mode!=="100644"||
      target.new_blob!==x.draft_blob||paths.includes(x.draft)||
      nextCatalog[x.target]!==a.book||!paths.includes("catalog/books.json"))
      issues.push({path:x.target,reason:"activation_requires_exact_pinned_copy_and_catalog_registration"});
 }
 for(const p of [...(a?.drafts??[]),...(a?.new_drafts??[])])
   if(Object.hasOwn(nextCatalog,p))issues.push({path:p,reason:"draft_cannot_be_active_catalog_path"});
 const all=new Set([...Object.keys(snapshot.chapter_owners),...Object.keys(nextCatalog)]);
 for(const p of all){
   const old=snapshot.chapter_owners[p],now=nextCatalog[p];
   if(old===now)continue;
   if(old===undefined&&now===a?.book&&a?.new_chapters.includes(p)&&paths.includes(p))continue;
   issues.push({path:p,reason:"catalog_owner_or_path_change_requires_migration_review"});
 }
 for(const p of a?.new_chapters??[]){
   if(paths.includes(p)&&nextCatalog[p]!==a.book)issues.push({path:p,reason:"new_chapter_not_registered_to_owner"});
 }
 return {base,candidate,actual_changes:changes,scope,issues,publication_check:scope.conflict_free&&!issues.length?"eligible_for_guarded_publication":"blocked",write_authorized:false};
}

function selfTest(){
 const cases=[],check=(n,b)=>{if(!b)throw Error(n);cases.push(n)},throws=(n,f)=>{let b=false;try{f()}catch{b=true}check(n,b)};
 const p="chapters/pl/aa/01-x.tex",q="chapters/pl/aa/02-y.tex",plan="plan.md";
 const state={schema_version:1,generation:1,active:[{id:"a",owner:"chat",book:"aa",paths:[p,q,plan,"catalog/books.json"].sort(),chapters:[p],new_chapters:[q],files:[plan,"catalog/books.json"],plan}]};
 const snap={revision:"base",ledger_path:"catalog/work_assignments.json",books:["aa","at"],chapter_owners:{[p]:"aa"},blobs:{[p]:"old",[plan]:"plan","catalog/books.json":"cat"}};
 const req={id:"a",actor:"chat",expected_revision:"base",expected_generation:1,changed_paths:[p],expected_blobs:{[p]:"old"}};
 const ch={path:p,old_mode:"100644",new_mode:"100644",old_blob:"old",new_blob:"new"};
 const run=(changes=[ch],request=req,parents=["base"],catalog=snap.chapter_owners)=>inspectChange("base","candidate",parents,changes,state,snap,request,catalog);
 check("ordinary scoped change",run().publication_check==="eligible_for_guarded_publication");
 throws("hidden extra path",()=>run([ch,{...ch,path:"outside"}]));
 throws("merge rejected",()=>run([ch],req,["base","other"]));
 throws("stale parent rejected",()=>run([ch],req,["old"]));
 check("deletion requires migration",run([{...ch,new_mode:"000000",new_blob:null}]).publication_check==="blocked");
 check("symlink rejected",run([{...ch,new_mode:"120000"}]).publication_check==="blocked");
 check("mode change rejected",run([{...ch,new_mode:"100755"}]).publication_check==="blocked");
 check("catalog owner change blocked",run([ch],req,["base"],{[p]:"at"}).publication_check==="blocked");
 check("stale expected blob",run([ch],{...req,expected_blobs:{[p]:"stale"}}).publication_check==="blocked");
 const add={path:q,old_mode:"000000",new_mode:"100644",old_blob:null,new_blob:"new"};
 const cat={path:"catalog/books.json",old_mode:"100644",new_mode:"100644",old_blob:"cat",new_blob:"cat2"};
 const aq={...req,changed_paths:[q,"catalog/books.json"],expected_blobs:{[q]:null,"catalog/books.json":"cat"}};
 check("new reserved chapter registered",run([add,cat],aq,["base"],{[p]:"aa",[q]:"aa"}).publication_check==="eligible_for_guarded_publication");
 check("new chapter wrong owner",run([add,cat],aq,["base"],{[p]:"aa",[q]:"at"}).publication_check==="blocked");
 check("unregistered new chapter blocked",run([add,cat],aq).publication_check==="blocked");
 const d="drafts/pl/aa/draft.tex";
 const ds={...snap,blobs:{...snap.blobs,[d]:"draft"}};
 const assignment={...state.active[0],paths:[...state.active[0].paths,d].sort(),drafts:[d],activations:[{draft:d,target:q,draft_blob:"draft"}]};
 const dstate={...state,active:[assignment]};
 const copy={...add,new_blob:"draft"};
 const activate=(changes,request=aq,catalog={[p]:"aa",[q]:"aa"},snapshot=ds)=>inspectChange("base","candidate",["base"],changes,dstate,snapshot,request,catalog);
 check("activation exact copy",activate([copy,cat]).publication_check==="eligible_for_guarded_publication");
 check("activation changed bytes rejected",activate([add,cat]).publication_check==="blocked");
 check("activation stale draft rejected",activate([copy,cat],aq,{[p]:"aa",[q]:"aa"},{...ds,blobs:{...ds.blobs,[d]:"changed"}}).publication_check==="blocked");
 const edit={path:d,old_mode:"100644",new_mode:"100644",old_blob:"draft",new_blob:"changed"};
 check("activation simultaneous draft edit rejected",activate([copy,cat,edit],{...aq,changed_paths:[...aq.changed_paths,d],expected_blobs:{...aq.expected_blobs,[d]:"draft"}}).publication_check==="blocked");
 check("draft never registered directly",activate([copy,cat],aq,{[p]:"aa",[q]:"aa",[d]:"aa"}).publication_check==="blocked");
 check("no write authorization",run().write_authorized===false);
 return cases;
}

function git(root,...args){return execFileSync('git',['-C',root,...args],{maxBuffer:64*1024*1024});}
function pin(root,ref){return git(root,'rev-parse','--verify','--end-of-options',ref+'^{commit}').toString().trim();}
function actualDiff(root,base,candidate){
 const raw=git(root,'diff-tree','--no-commit-id','-r','--raw','-z','--no-renames','--no-abbrev',base,candidate);
 const decoded=new TextDecoder('utf-8',{fatal:true}).decode(raw);
 const parts=decoded.split('\0');if(parts.pop()!=='')throw Error('unterminated raw diff');
 if(parts.length%2)throw Error('malformed raw diff');
 const changes=[];
 for(let i=0;i<parts.length;i+=2){
  const m=/^:([0-7]{6}) ([0-7]{6}) ([0-9a-f]+) ([0-9a-f]+) ([AMDT])$/.exec(parts[i]);
  if(!m)throw Error('unsupported diff record');
  const [,old_mode,new_mode,old_sha,new_sha,status]=m;
  changes.push({path:parts[i+1],status,old_mode,new_mode,old_blob:/^0+$/.test(old_sha)?null:old_sha,new_blob:/^0+$/.test(new_sha)?null:new_sha});
 }
 return changes;
}
function parentsOf(root,candidate){return git(root,'rev-list','--parents','-n','1',candidate).toString().trim().split(/\s+/).slice(1);}
function catalogOwners(root,ref){
 const c=JSON.parse(git(root,'show',ref+':catalog/books.json').toString('utf8')), owners=Object.create(null),books=new Set();
 for(const b of c.books){
  if(books.has(b.id))throw Error('duplicate catalog book');books.add(b.id);
  for(const p of b.chapters){if(Object.hasOwn(owners,p))throw Error('duplicate catalog chapter');owners[p]=b.id;}
 }
 return owners;
}
export function inspectCommit(root,baseRef,candidateRef,request){
 const {state,snapshot}=fromGit(root,baseRef);
 const base=snapshot.revision,candidate=pin(root,candidateRef);
 const changes=actualDiff(root,base,candidate);
 const result=inspectChange(base,candidate,parentsOf(root,candidate),changes,state,snapshot,request,catalogOwners(root,candidate));
 if(result.publication_check==='blocked')return result;
 const protectedPaths=new Set(['catalog/books.json','catalog/audit_registry.json','catalog/global_detail_audit.json','catalog/example_detail_audit.json','catalog/global_library_inventory.json']);
 const paths=changes.map(c=>c.path).filter(p=>protectedPaths.has(p));
 if(paths.length){
  const guard=fileURLToPath(new URL('./audit_shared_registry_guard.py',import.meta.url));
  const checked=JSON.parse(execFileSync(process.env.ATLAS_PYTHON||(process.platform==='win32'?'python':'python3'),
   [guard,root,base,candidate],{input:JSON.stringify({assignment:state.active.find(a=>a.id===request.id),paths}),maxBuffer:64*1024*1024}).toString('utf8'));
  result.issues.push(...checked.issues);
  if(result.issues.length)result.publication_check='blocked';
 }
 return result;
}
export function inspectLedgerCommit(root,baseRef,candidateRef,request){
 const {state,snapshot}=fromGit(root,baseRef);
 const base=snapshot.revision,candidate=pin(root,candidateRef);
 const parents=parentsOf(root,candidate),changes=actualDiff(root,base,candidate);
 if(parents.length!==1||parents[0]!==base)throw Error('candidate must have exactly the expected parent');
 if(changes.length!==1||changes[0].path!==snapshot.ledger_path||changes[0].old_mode!=='100644'||changes[0].new_mode!=='100644')throw Error('ledger-only commit required');
 const expected=transition(state,request,snapshot);
 const observed=JSON.parse(git(root,'show',candidate+':'+snapshot.ledger_path).toString('utf8'));
 const canonical=x=>Array.isArray(x)?x.map(canonical):x&&typeof x==='object'?Object.fromEntries(Object.keys(x).sort().map(k=>[k,canonical(x[k])])):x;
 if(JSON.stringify(canonical(expected))!==JSON.stringify(canonical(observed)))throw Error('ledger differs from proposed transition');
 return {base,candidate,actual_changes:changes,publication_check:'eligible_for_guarded_publication',write_authorized:false};
}
if(process.argv[1]&&pathToFileURL(resolve(process.argv[1])).href===import.meta.url){
 try{
  const args=process.argv.slice(2);
  if(args.length===1&&args[0]==='--self-test'){const cases=selfTest();console.log(JSON.stringify({passed:cases.length,cases},null,2));}
  else{
   if(args.length!==5||!['content','ledger'].includes(args[0]))throw Error('usage: node tools/audit_publication.mjs content|ledger ROOT BASE CANDIDATE REQUEST_JSON');
   const [mode,root,base,candidate,file]=args;
   const result=(mode==='content'?inspectCommit:inspectLedgerCommit)(root,base,candidate,JSON.parse(readFileSync(file,'utf8')));
   console.log(JSON.stringify(result,null,2));
   if(result.publication_check==='blocked')process.exitCode=2;
  }
 }catch(e){console.error('audit_publication: '+e.message);process.exitCode=2;}
}
export {inspectChange,selfTest};
