// Read-only deterministic example audit queue. Node.js, no dependencies.
import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import { fileURLToPath } from 'node:url';

function acceptedRevalidation(c,current,verified) {
  const present=v=>typeof v==="string"&&v.trim().length>0;
  const sha=v=>typeof v==="string"&&/^[0-9a-f]{40}$/.test(v);
  if(!verified||c.status!=="E3"||c.stage!=="accepted"||!sha(current)||!sha(c.reviewed_blob)||
    !present(c.formal_acceptance_report)||!present(c.technical_report)||!present(c.ci)||!present(c.pdf))return false;
  if(current===c.reviewed_blob)return true;
  const v=c.consolidation_revalidation;
  if(!v||c.candidate_blob!==current||v.source_blob!==current||v.material_status!=="accepted"||
    v.technical_status!=="candidate_global_ci_pdf_resolver_pass"||!present(v.scope)||
    !present(v.evidence)||v.technical_evidence!==c.technical_report||!sha(v.previous_blob))return false;
  if(v.previous_blob===c.reviewed_blob)return true;
  // A multi-step source transition must explicitly link the historical blob to
  // the immediate predecessor, with accepted material evidence at every edge.
  const transitions=Array.isArray(c.source_revalidations)?c.source_revalidations:[];
  let at=c.reviewed_blob;const seen=new Set();
  while(at!==v.previous_blob){
    if(seen.has(at))return false;seen.add(at);
    const edges=transitions.filter(e=>e&&e.previous_blob===at&&sha(e.current_blob)&&
      e.material_status==="accepted"&&present(e.report));
    if(edges.length!==1)return false;
    at=edges[0].current_blob;
  }
  return true;
}

const present=v=>typeof v==="string"&&v.trim().length>0;
const sha=v=>typeof v==="string"&&/^[0-9a-f]{40}$/.test(v);

function revalidatedDependencies(c,revalidated) {
  const map=c.revalidated_dependency_blobs;
  return !!(revalidated&&map&&typeof map==="object"&&!Array.isArray(map)&&present(c.dependency_revalidation_report));
}

function documentedDependencyTransition(c,p,h,blobs,current,revalidated) {
  const map=c.revalidated_dependency_blobs;
  return !!(revalidatedDependencies(c,revalidated)&&sha(h)&&sha(blobs[p])&&
    Object.hasOwn(map,p)&&map[p]===blobs[p]&&Array.isArray(c.dependency_revalidations)&&
    c.dependency_revalidations.some(e=>e&&e.path===p&&e.previous_blob===h&&
      e.current_blob===blobs[p]&&e.dependent_blob===current&&present(e.report)&&present(e.method)));
}

function documentedDependencyMigration(c,p,h,blobs,revalidated,activePaths) {
  // A retired path is not a wildcard: the original blob and exactly one
  // explicit replacement in the active catalog are required.
  if(!revalidatedDependencies(c,revalidated)||!sha(h)||blobs[p]!=null||activePaths.has(p)||
    !Array.isArray(c.dependency_migrations))return false;
  const matches=c.dependency_migrations.filter(e=>e&&e.previous_path===p);
  if(matches.length!==1)return false;
  const e=matches[0],target=e.current_path,map=c.revalidated_dependency_blobs;
  return e.previous_blob===h&&present(target)&&target!==p&&activePaths.has(target)&&
    sha(e.current_blob)&&blobs[target]===e.current_blob&&Object.hasOwn(map,target)&&
    map[target]===e.current_blob&&present(e.report)&&present(e.scope);
}

function dependenciesMatch(c,dependencies,blobs,current,revalidated,activePaths) {
  if(!dependencies||typeof dependencies!=="object"||Array.isArray(dependencies))return false;
  return Object.entries(dependencies).every(([p,h])=>{
    if(typeof blobs[p]!=="string")return documentedDependencyMigration(c,p,h,blobs,revalidated,activePaths);
    if(blobs[p]===h)return true;
    return documentedDependencyTransition(c,p,h,blobs,current,revalidated);
  });
}

// A skeptical historical review may verify an additional dependency discovered
// after stabilization, but never drop or change a prior recorded dependency.
// Only an already accepted, current revalidation with an explicit transition
// for every addition is eligible. The original evidence is not rewritten.
function skepticalDependencyExtension(c,baseline,dependencies,blobs,current,revalidated) {
  if(!revalidatedDependencies(c,revalidated))return false;
  if(!Object.entries(baseline).every(([p,h])=>Object.hasOwn(dependencies,p)&&dependencies[p]===h))return false;
  const added=Object.entries(dependencies).filter(([p])=>!Object.hasOwn(baseline,p));
  return added.length>0&&added.every(([p,h])=>documentedDependencyTransition(c,p,h,blobs,current,revalidated));
}

function revalidatedMapMatches(c,blobs,current,revalidated){
  const map=c.revalidated_dependency_blobs;
  if(map==null)return true;
  return !!(revalidated&&typeof map==="object"&&!Array.isArray(map)&&
    typeof c.dependency_revalidation_report==="string"&&c.dependency_revalidation_report.trim()&&
    Object.entries(map).every(([p,h])=>typeof blobs[p]==="string"&&blobs[p]===h));
}

function partitionedEvidence(c, evidence, blobs, current, verified, revalidated, sameDeps, activePaths){
  const partitions=c.example_review_partitions, n=c.examples_total;
  if(!Array.isArray(partitions)||!Number.isInteger(n)||n<1||c.status!=="E3"||
    c.stage!=="accepted"||!c.formal_acceptance_report)return false;
  const seen=new Set(),used=new Set();
  for(const p of partitions){
    if(!Array.isArray(p?.units)||!p.units.length||!Number.isInteger(p.stabilization_index)||
      !Number.isInteger(p.skeptical_index)||p.stabilization_index<0||p.skeptical_index<=p.stabilization_index||
      used.has(p.stabilization_index)||used.has(p.skeptical_index))return false;
    const a=evidence[p.stabilization_index],b=evidence[p.skeptical_index];
    if(!a||!b||a.phase!=="stabilization"||b.phase!=="skeptical_confirmation"||
      !a.review_id||!b.review_id||a.review_id===b.review_id||!a.report||!b.report||a.report===b.report)return false;
    for(const e of [a,b]){
      if(e.clean!==true||e.blob!==c.reviewed_blob||!e.dependency_blobs||
        typeof e.dependency_blobs!=="object"||Array.isArray(e.dependency_blobs)||
        (verified&&!dependenciesMatch(c,e.dependency_blobs,blobs,current,revalidated,activePaths)))return false;
    }
    if(!sameDeps(a.dependency_blobs,b.dependency_blobs))return false;
    for(const u of p.units){if(!Number.isInteger(u)||u<1||u>n||seen.has(u))return false;seen.add(u)}
    used.add(p.stabilization_index);used.add(p.skeptical_index);
  }
  return seen.size===n&&used.size===evidence.length;
}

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
    const revalidated=acceptedRevalidation(c,current,verified);
    const stale=verified&&c.reviewed_blob&&current!==c.reviewed_blob&&!revalidated;
    const currentDependenciesValid=!verified||c.status!=="E3"||(
      (!c.dependency_blobs||dependenciesMatch(c,c.dependency_blobs,blobs,current,revalidated,paths))&&
      revalidatedMapMatches(c,blobs,current,revalidated));
    if(revalidated&&current!==c.reviewed_blob){row.historical_source_blob=c.reviewed_blob;row.source_blob=current;}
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
         (baseline&&!sameDeps(baseline,e.dependency_blobs)&&
          !(verified&&e.phase==="skeptical_confirmation"&&
            skepticalDependencyExtension(c,baseline,e.dependency_blobs,blobs,current,revalidated)))||
         (verified&&!dependenciesMatch(c,e.dependency_blobs,blobs,current,revalidated,paths))) break;
      baseline=e.dependency_blobs; ids.add(e.review_id); reports.add(e.report); clean++;
    }
    const partitioned=c.example_review_partitions!=null;
    const partitionValid=partitioned&&!stale&&partitionedEvidence(c,evidence,blobs,current,verified,revalidated,sameDeps,paths);
    if(partitionValid)clean=2;
    row.clean_audits=clean;
    const evidenceStale=partitioned?!partitionValid:evidence.length>0&&(clean!==Math.min(evidence.length,required)||
      (direct&&(evidence.length!==1||!c.review_scope||["none","partial"].includes(c.review_scope))));
    row.audit_route=partitioned?"partitioned_1plus1":direct?"direct_e3":stabilizationCount===2?"stabilization_2plus1":"stabilization_1plus1";
    if(c.status==="E3"&&!stale&&!evidenceStale&&currentDependenciesValid&&c.reviewed_blob) {
      closed.push({...row,verified}); continue;
    }
    let action;
    if(stale||evidenceStale||!currentDependenciesValid||c.status==="E3") action="revalidate_changed_scope";
    else if(clean===required) action="technical_acceptance";
    else if(c.review_scope==="none"||c.review_scope==="partial"||!c.reviewed_blob) action="initial_review";
    else if(!direct&&clean===stabilizationCount) action="skeptical_confirmation";
    else action="clean_audit_"+(clean+1);
    const blocker=c.queue_blocker;
    if(blocker&&typeof blocker.reason==="string"&&blocker.reason.trim()&&blocker.blob===current&&!stale&&!evidenceStale&&currentDependenciesValid) {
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
  for(const book of reg.books) for(const c of book.chapters){
    if(c.reviewed_blob)blobs[c.path]=hash(c.path);
    for(const deps of [c.dependency_blobs,c.revalidated_dependency_blobs,...(c.clean_audit_evidence||[]).map(e=>e.dependency_blobs)])
      for(const p of Object.keys(deps||{}))blobs[p]=hash(p);
  }
  const queue=planQueue(cat,reg,cfg,blobs);
  process.stdout.write(JSON.stringify(queue,null,2)+'\n');
}
