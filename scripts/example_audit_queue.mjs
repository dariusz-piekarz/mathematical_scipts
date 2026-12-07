// Read-only deterministic example audit queue. Node.js, no dependencies.
import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import { fileURLToPath } from 'node:url';

export function planQueue(catalog,registry,config,blobs=null) {
  const validStatuses=new Set(["E0","E1","E2","E3"]);
  const bookMap=new Map(catalog.books.map(b=>[b.id,b]));
  const order=[...new Set([...config.book_order,...catalog.books.map(b=>b.id)])].filter(id=>bookMap.has(id));
  const registered=new Map();
  for(const b of registry.books) for(const c of b.chapters) {
    if(registered.has(c.path)) throw Error("Duplicate registry path: "+c.path);
    if(!validStatuses.has(c.status)) throw Error("Invalid status: "+c.path);
    registered.set(c.path,c);
  }
  const paths=new Map();
  for(const id of order) for(const p of bookMap.get(id).chapters) {
    if(paths.has(p)) throw Error("Duplicate catalog path: "+p);
    paths.set(p,id);
  }
  // A bounded campaign never falls through to other books or the paused backlog.
  const activeBooks=config.active_books==null?null:new Set(config.active_books);
  if(activeBooks&&(!Array.isArray(config.active_books)||activeBooks.size!==config.active_books.length||
    [...activeBooks].some(id=>!bookMap.has(id))))throw Error("Invalid active_books");
  const inScope=p=>!activeBooks||activeBooks.has(paths.get(p));
  const bootstrap=config.bootstrap_enabled===false?[]:config.bootstrap_paths;
  const ordered=[...new Set([...bootstrap,...paths.keys()])].filter(p=>paths.has(p)&&inScope(p));
  const deferred=[...paths].filter(([p])=>!inScope(p)).map(([path,book])=>({path,book,status:registered.get(path)?.status||"E0"}));
  const material=[],technical=[],blocked=[],closed=[];
  const verified=blobs!==null;
  const sameDeps=(a,b)=>JSON.stringify(Object.entries(a).sort())===JSON.stringify(Object.entries(b).sort());
  for(const path of ordered) {
    const c=registered.get(path)||{status:"E0",review_scope:"none"};
    const row={book:paths.get(path),path,status:c.status,source_blob:c.reviewed_blob||null};
    const current=verified?blobs[path]:c.reviewed_blob;
    const stale=verified&&c.reviewed_blob&&current!==c.reviewed_blob;
    const evidence=c.clean_audit_evidence||[];
    const direct=evidence[0]?.phase==="direct_e3_review";
    // Preserve existing 2+1 evidence; new example reviews use 1+1.
    const stabilizationCount=evidence[1]?.phase==="stabilization"?2:1;
    const required=direct?1:stabilizationCount+1;
    let clean=0, baseline=null;
    const ids=new Set(),reports=new Set();
    if(!stale&&c.reviewed_blob) for(const e of evidence.slice(0,required)) {
      if(e.clean!==true||e.blob!==c.reviewed_blob||!e.review_id||!e.report||
         ids.has(e.review_id)||reports.has(e.report)||
         e.phase!==(direct?"direct_e3_review":clean<stabilizationCount?"stabilization":"skeptical_confirmation")||
         !e.dependency_blobs||typeof e.dependency_blobs!=="object"||Array.isArray(e.dependency_blobs)||
         (baseline&&!sameDeps(baseline,e.dependency_blobs))||
         (verified&&Object.entries(e.dependency_blobs).some(([p,h])=>blobs[p]!==h))) break;
      baseline=e.dependency_blobs; ids.add(e.review_id); reports.add(e.report); clean++;
    }
    row.clean_audits=clean;
    const evidenceStale=evidence.length>0&&(clean!==Math.min(evidence.length,required)||
      (direct&&(evidence.length!==1||!c.review_scope||["none","partial"].includes(c.review_scope))));
    row.audit_route=direct?"direct_e3":stabilizationCount===2?"stabilization_2plus1":"stabilization_1plus1";
    if(c.status==="E3"&&!stale&&!evidenceStale&&c.reviewed_blob) {
      closed.push({...row,verified}); continue;
    }
    let action;
    if(stale||evidenceStale||c.status==="E3") action="revalidate_changed_scope";
    else if(clean===required) action="technical_acceptance";
    else if(c.review_scope==="none"||c.review_scope==="partial"||!c.reviewed_blob) action="initial_review";
    else if(!direct&&clean===stabilizationCount) action="skeptical_confirmation";
    else action="clean_audit_"+(clean+1);
    const blocker=c.queue_blocker;
    if(blocker&&typeof blocker.reason==="string"&&blocker.reason.trim()&&blocker.blob===current&&!stale&&!evidenceStale) {
      blocked.push({...row,action,reason:blocker.reason}); continue;
    }
    (action==="technical_acceptance"?technical:material).push({...row,action});
  }
  const batchSize=config.max_technical_batch_per_book;
  if(!Number.isInteger(batchSize)||batchSize<1)throw Error("Invalid batch size");
  const groups=[];
  for(const book of order) {
    const items=technical.filter(x=>x.book===book);
    if(items.length) groups.push({book,items:items.slice(0,batchSize),ready:items.length>=batchSize||!material.some(x=>x.book===book)});
  }
  const materialBatchSize=config.max_material_batch_per_book??1;
  if(!Number.isInteger(materialBatchSize)||materialBatchSize<1||materialBatchSize>3)throw Error("Invalid material batch size");
  const next_material_batch=material.length?material.filter(x=>x.book===material[0].book).slice(0,materialBatchSize):[];
  return {verified_current_blobs:verified,counts:{total:paths.size,active:ordered.length,deferred:deferred.length,material:material.length,technical:technical.length,blocked:blocked.length,closed:closed.length,unregistered:[...paths.keys()].filter(p=>!registered.has(p)).length},next_material:material[0]||null,next_material_batch,next_technical_batch:groups.find(g=>g.ready)||null,material,technical,blocked,closed,deferred,removed_registry_paths:[...registered.keys()].filter(p=>!paths.has(p))};
}

if (process.argv[1] && path.resolve(process.argv[1])===fileURLToPath(import.meta.url)) {
  const root=path.resolve(process.argv[2]||process.cwd());
  const read=p=>JSON.parse(fs.readFileSync(path.join(root,p),'utf8'));
  const cat=read('catalog/books.json'), reg=read('catalog/example_detail_audit.json'), cfg=read('catalog/example_detail_queue.json');
  const blobs={};
  const hash=p=>{try {const data=fs.readFileSync(path.join(root,p));return crypto.createHash('sha1').update('blob '+data.length+'\0').update(data).digest('hex');}catch(e){if(e.code==='ENOENT')return null;throw e;}};
  for(const book of reg.books) for(const c of book.chapters){if(c.reviewed_blob)blobs[c.path]=hash(c.path);for(const e of c.clean_audit_evidence||[])for(const p of Object.keys(e.dependency_blobs||{}))blobs[p]=hash(p);}
  const queue=planQueue(cat,reg,cfg,blobs);
  process.stdout.write(JSON.stringify(queue,null,2)+'\n');
}
