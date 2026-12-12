#!/usr/bin/env node
// Compare two pinned chapter extracts; never write registry evidence.
import { execFileSync } from 'node:child_process';
import { createHash } from 'node:crypto';
import { pathToFileURL } from 'node:url';
import { resolve } from 'node:path';
import { extract } from './audit_unit_extract.mjs';

function compareSnapshots(before,after){
  if(before.parser_version!==after.parser_version)throw Error("parser version mismatch");
  const old=before.units,newer=after.units;
  const group=(arr,key)=>{const m=new Map();for(const u of arr)for(const k of key(u)){if(!m.has(k))m.set(k,[]);m.get(k).push(u);}return m;};
  const labelKey=u=>[...new Set(u.labels)];
  const labels=s=>group(s.commands.filter(c=>c.command==="label"),c=>[c.value]);
  const oa=labels(before),na=labels(after),ol=group(old,labelKey),nl=group(newer,labelKey);
  const oldUsed=new Set(),newUsed=new Set(),matches=[],candidates=[],ambiguities=[];
  const id=u=>u.occurrence_id;
  const add=(a,b,basis)=>{
    oldUsed.add(id(a));newUsed.add(id(b));
    const record={before:id(a),after:id(b),basis,
      content_equal:a.content_sha256===b.content_sha256,
      kind_equal:a.kind===b.kind,location_changed:a.path!==b.path||a.range_bytes[0]!==b.range_bytes[0],
      identity_confirmed:false,requires_context_review:true};
    (basis==="unique_label"?matches:candidates).push(record);
  };
  const duplicate=new Set([...new Set([...oa.keys(),...na.keys()])].filter(l=>(oa.get(l)?.length??0)>1||(na.get(l)?.length??0)>1));
  for(const l of [...duplicate].sort())ambiguities.push({reason:"duplicate_label",label:l});
  // Require an identical, nonempty label set; reject split/merged label sets.
  for(const a of old){
    const ls=labelKey(a).sort();
    if(!ls.length||ls.some(l=>duplicate.has(l)))continue;
    const bs=nl.get(ls[0])??[];
    if(bs.length!==1)continue;
    const b=bs[0];
    if(newUsed.has(id(b))||a.kind!==b.kind||
      JSON.stringify(ls)!==JSON.stringify(labelKey(b).sort())||
      ls.some(l=>ol.get(l)?.length!==1||nl.get(l)?.length!==1||
        oa.get(l)?.length!==1||na.get(l)?.length!==1))continue;
    add(a,b,"unique_label");
  }
  // Exact byte content is a candidate, not an identity. Exclude labeled
  // units and compare multiplicities across the entire supplied scope.
  const hashKey=u=>[u.kind+":"+u.content_sha256];
  const oh=group(old.filter(u=>!u.labels.length),hashKey),
        nh=group(newer.filter(u=>!u.labels.length),hashKey);
  for(const [k,as] of oh){
    const bs=nh.get(k)??[];
    if(!bs.length)continue;
    if(as.length===1&&bs.length===1)add(as[0],bs[0],"unique_equal_content");
    else ambiguities.push({reason:"repeated_unlabeled_content",before:as.map(id),after:bs.map(id)});
  }
  // Anchored slots for changed unlabeled units are suggestions only.
  // Never infer ownership of proof from adjacency.
  const anchors=new Map(matches.map(m=>[m.before,m.after]));
  const reverse=new Map(matches.map(m=>[m.after,m.before]));
  function slots(units,anchor,canonical){
    const siblings=group(units,u=>[u.parent_occurrence??"ROOT"]);
    const out=new Map();
    for(const [p,us] of siblings){
      if(p!=="ROOT"&&!anchor.has(p))continue;
      let left=null;
      for(let i=0;i<us.length;i++){
        const u=us[i];
        if(anchor.has(id(u))){left=canonical(id(u));continue;}
        if(u.labels.length)continue;
        const right=us.slice(i+1).find(x=>anchor.has(id(x)));
        if(left===null&&!right)continue;
        const k=JSON.stringify([p==="ROOT"?p:canonical(p),left,right?canonical(id(right)):null,u.kind]);
        if(!out.has(k))out.set(k,[]);
        out.get(k).push(u);
      }
    }
    return out;
  }
  // Cross-path adjacency is not sufficient; only allow same chapter/book.
  if(before.path===after.path&&before.book===after.book){
    const os=slots(old,anchors,x=>x),ns=slots(newer,reverse,x=>reverse.get(x));
    for(const [k,as] of os){
      const bs=ns.get(k)??[];
      if(as.length!==1||bs.length!==1)continue;
      const a=as[0],b=bs[0];
      if(oldUsed.has(id(a))||newUsed.has(id(b)))continue;
      // Do not guess among repeated identical content.
      if(oh.get(hashKey(a)[0])?.length!==1||nh.get(hashKey(b)[0])?.length!==1)continue;
      add(a,b,"anchored_slot_suggestion");
    }
  }
  const contextEqual=before.context_sha256===after.context_sha256;
  const unmatchedBefore=old.filter(u=>!oldUsed.has(id(u))).map(id);
  const unmatchedAfter=newer.filter(u=>!newUsed.has(id(u))).map(id);
  return {parser_version:before.parser_version,before:{revision:before.revision,path:before.path,book:before.book,blob:before.source_blob},after:{revision:after.revision,path:after.path,book:after.book,blob:after.source_blob},
    source_blob_equal:before.source_blob===after.source_blob,
    outside_context_equal:contextEqual,external_context:"unverified",semantic_coverage:"unverified",
    label_uniqueness_scope:"supplied chapter pair only",matches,candidates,ambiguities,
    unmatched_before:unmatchedBefore,unmatched_after:unmatchedAfter,
    diagnostics_before:before.diagnostics,diagnostics_after:after.diagnostics,
    requires_review:true,
    limitations:"Lexical comparisons only. Unmatched occurrences are not confirmed additions/deletions; no proof ownership, migration, dependency or audit acceptance is inferred."};
}

function selfTest(){
 const cases=[];
 const check=(name,x)=>{if(!x)throw Error(name);cases.push(name);};
 const unit=(id,kind,hash,labels=[],offset=0,parent=null,path="p")=>({occurrence_id:id,kind,content_sha256:hash,labels,range_bytes:[offset,offset+1],parent_occurrence:parent,path});
 const snap=(units,context="ctx",path="p",version="lexical-0.2")=>({parser_version:version,path,book:"b",units,commands:units.flatMap(u=>u.labels.map(value=>({command:"label",value}))),context_sha256:context,diagnostics:[]});
 const a=unit("a","lemma","h",["l"]),b=unit("b","lemma","h",["l"],9);
 let r=compareSnapshots(snap([a]),snap([b]));
 check("label relocation",r.matches.length===1&&r.matches[0].content_equal&&r.matches[0].location_changed);
 check("label changed content",!compareSnapshots(snap([a]),snap([{...b,content_sha256:"i"}])).matches[0].content_equal);
 check("context changes separately",!compareSnapshots(snap([a]),snap([b],"new")).outside_context_equal);
 check("same hash not identity",compareSnapshots(snap([unit("x","proof","p")]),snap([unit("y","proof","p")])).candidates[0].identity_confirmed===false);
 r=compareSnapshots(snap([unit("x","proof","p"),unit("z","proof","p")]),snap([unit("y","proof","p")]));
 check("duplicate proof ambiguous",r.ambiguities[0].reason==="repeated_unlabeled_content"&&r.candidates.length===0);
 r=compareSnapshots(snap([a,{...a,occurrence_id:"dup"}]),snap([b]));
 check("duplicate labels unresolved",r.matches.length===0&&r.ambiguities[0].reason==="duplicate_label");
 r=compareSnapshots(snap([{...a,labels:["l","m"]}]),snap([b]));
 check("split labels unresolved",r.matches.length===0);
 r=compareSnapshots(snap([a,unit("x","proof","p")]),snap([b,unit("y","proof","q")]));
 check("changed proof suggestion",r.candidates[0].basis==="anchored_slot_suggestion"&&!r.candidates[0].content_equal&&r.matches[0].content_equal);
 r=compareSnapshots(snap([a,unit("x","proof","p")]),snap([b,unit("y","proof","q")],"ctx","other"));
 check("no cross path slot suggestion",r.candidates.length===0);
 check("unmatched not accepted",r.unmatched_before.length===1&&r.unmatched_after.length===1&&r.requires_review);
 check("kind change unresolved",compareSnapshots(snap([a]),snap([{...b,kind:"definition"}])).matches.length===0);
 let mismatch=false;try{compareSnapshots(snap([a]),snap([b],"ctx","p","different"));}catch{mismatch=true;}
 check("parser mismatch rejected",mismatch);
 check("deterministic",JSON.stringify(compareSnapshots(snap([a]),snap([b])))===JSON.stringify(compareSnapshots(snap([a]),snap([b]))));
 return cases;
}

function snapshot(root,ref,path){
 const s=extract(root,ref,path);
 const raw=execFileSync('git',['-C',root,'show',s.revision+':'+path],{maxBuffer:64*1024*1024});
 const outside=s.segments.filter(x=>x.owner===null).map(x=>createHash('sha256').update(raw.subarray(...x.range_bytes)).digest('hex'));
 return {...s,context_sha256:createHash('sha256').update(JSON.stringify(outside)).digest('hex')};
}
export function compare(root,base,head,oldPath,newPath=oldPath){
 return compareSnapshots(snapshot(root,base,oldPath),snapshot(root,head,newPath));
}
if(process.argv[1]&&pathToFileURL(resolve(process.argv[1])).href===import.meta.url){
 try{
  const args=process.argv.slice(2);
  if(args.length===1&&args[0]==='--self-test'){
   const cases=selfTest();console.log(JSON.stringify({passed:cases.length,cases},null,2));
  }else{
   if(args.length<4||args.length>5)throw Error('usage: node tools/audit_unit_compare.mjs ROOT BASE HEAD OLD_PATH [NEW_PATH] | --self-test');
   console.log(JSON.stringify(compare(...args),null,2));
  }
 }catch(e){console.error('audit_unit_compare: '+e.message);process.exitCode=2;}
}
export { compareSnapshots,selfTest };
