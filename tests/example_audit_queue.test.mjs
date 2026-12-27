import test from 'node:test';
import assert from 'node:assert/strict';
import { planQueue } from '../scripts/example_audit_queue.mjs';
const a='a'.repeat(40),b='b'.repeat(40),c='c'.repeat(40),d='d'.repeat(40),e='e'.repeat(40);
const path='chapter.tex', dep='dependency.tex';
const catalog={books:[{id:'test',chapters:[path]}]};
const config={book_order:['test'],bootstrap_paths:[],max_technical_batch_per_book:1};
const entry=()=>({path,status:'E3',stage:'accepted',review_scope:'full',reviewed_blob:a,candidate_blob:b,
 formal_acceptance_report:'formal.md',technical_report:'technical.md',ci:'PASS',pdf:'PASS',
 consolidation_revalidation:{source_blob:b,previous_blob:a,material_status:'accepted',technical_status:'candidate_global_ci_pdf_resolver_pass',scope:'local equivalent repair',evidence:'source.md',technical_evidence:'technical.md'},
 clean_audit_evidence:[{phase:'stabilization',clean:true,blob:a,dependency_blobs:{[dep]:c},review_id:'1',report:'1.md'},{phase:'skeptical_confirmation',clean:true,blob:a,dependency_blobs:{[dep]:c},review_id:'2',report:'2.md'}],
 dependency_blobs:{[dep]:c},revalidated_dependency_blobs:{[dep]:d},dependency_revalidation_report:'deps.md',
 dependency_revalidations:[{path:dep,previous_blob:c,current_blob:d,dependent_blob:b,report:'delta.md',method:'local check'}]});
const run=(record,blobs={[path]:b,[dep]:d})=>planQueue(catalog,{books:[{chapters:[record]}]},config,blobs);
const closed=(record,blobs)=>assert.equal(run(record,blobs).counts.closed,1);
const stale=(record,blobs)=>assert.equal(run(record,blobs).material[0]?.action,'revalidate_changed_scope');
test('preserves accepted E3 after documented source and dependency change',()=>closed(entry()));
test('rejects unrecorded source change',()=>stale(entry(),{[path]:e,[dep]:d}));
test('rejects missing technical proof',()=>{const x=entry();delete x.technical_report;stale(x)});
test('rejects unconnected source predecessor',()=>{const x=entry();x.consolidation_revalidation.previous_blob=e;stale(x)});
test('accepts explicit source transition chain',()=>{const x=entry();x.consolidation_revalidation.previous_blob=e;x.source_revalidations=[{previous_blob:a,current_blob:e,material_status:'accepted',report:'prior.md'}];closed(x)});
test('rejects mismatched dependent blob',()=>{const x=entry();x.dependency_revalidations[0].dependent_blob=a;stale(x)});
test('rejects missing dependency transition',()=>{const x=entry();x.dependency_revalidations=[];stale(x)});
test('rejects drift in additional dependencies',()=>{const x=entry();x.revalidated_dependency_blobs.extra=e;stale(x)});
test('rejects stale historical dependency with no clean audit evidence',()=>{const x=entry();delete x.clean_audit_evidence;x.dependency_revalidations=[];stale(x)});
test('keeps ordinary historical E3 on matching source and dependencies',()=>{const x=entry();delete x.candidate_blob;delete x.consolidation_revalidation;delete x.revalidated_dependency_blobs;closed(x,{[path]:a,[dep]:c})});
test('does not promote E2 via consolidation evidence',()=>{const x=entry();x.status='E2';assert.equal(run(x).counts.closed,0)});

const partitioned=()=>{
 const x=entry(),[s,k]=x.clean_audit_evidence;
 x.examples_total=3;
 x.clean_audit_evidence=[s,{...s,review_id:'2',report:'2.md'},{...k,review_id:'2',report:'2.md'},{...k,review_id:'3',report:'3.md'}];
 x.example_review_partitions=[{units:[1,3],stabilization_index:0,skeptical_index:2},{units:[2],stabilization_index:1,skeptical_index:3}];
 return x;
};
test('partitioned 1+1 preserves complete unit coverage across shared reports',()=>closed(partitioned()));
test('partitioned coverage rejects missing unit',()=>{const x=partitioned();x.example_review_partitions[0].units=[1];stale(x)});
test('partitioned coverage rejects duplicate unit',()=>{const x=partitioned();x.example_review_partitions[1].units=[3];stale(x)});
test('partitioned coverage rejects same review within a unit pair',()=>{const x=partitioned();x.example_review_partitions[0].skeptical_index=1;stale(x)});
test('partitioned coverage rejects stale dependency in any unit',()=>{const x=partitioned();x.clean_audit_evidence[3].dependency_blobs={[dep]:e};stale(x)});

const extra='extra.tex',target='moved.tex';
const extension=()=>{
  const x=entry(),[s,k]=x.clean_audit_evidence;
  x.clean_audit_evidence=[s,{...s,review_id:'3',report:'3.md'},
    {...k,dependency_blobs:{...k.dependency_blobs,[extra]:c}}];
  x.revalidated_dependency_blobs[extra]=e;
  x.dependency_revalidations.push({path:extra,previous_blob:c,current_blob:e,dependent_blob:b,report:'extra.md',method:'skeptical scope extension revalidated'});
  return x;
};
const extensionBlobs={[path]:b,[dep]:d,[extra]:e};
test('accepted 2+1 skeptical review may add an explicitly revalidated dependency',()=>closed(extension(),extensionBlobs));
test('skeptical extension cannot drop a stabilization dependency',()=>{const x=extension();delete x.clean_audit_evidence[2].dependency_blobs[dep];stale(x,extensionBlobs)});
test('skeptical extension cannot change the recorded hash of a baseline dependency',()=>{const x=extension();x.clean_audit_evidence[2].dependency_blobs[dep]=d;stale(x,extensionBlobs)});
test('skeptical extension requires an explicit transition for each addition',()=>{const x=extension();x.dependency_revalidations.pop();stale(x,extensionBlobs)});
test('skeptical extension requires current pinned dependency',()=>{const x=extension();delete x.revalidated_dependency_blobs[extra];stale(x,extensionBlobs)});
test('skeptical extension does not rescue stale destination hash',()=>stale(extension(),{...extensionBlobs,[extra]:c}));
test('stabilization cannot silently extend the previous stabilization map',()=>{const x=extension();x.clean_audit_evidence[1].dependency_blobs={...x.clean_audit_evidence[2].dependency_blobs};stale(x,extensionBlobs)});
test('skeptical extension cannot promote E2',()=>{const x=extension();x.status='E2';assert.equal(run(x,extensionBlobs).counts.closed,0)});
test('skeptical extension must not be granted with unverified source blobs',()=>assert.equal(run(extension(),null).counts.closed,0));

const migration=()=>{
  const x=entry();
  x.revalidated_dependency_blobs={[target]:d};
  x.dependency_revalidations=[];
  x.dependency_migrations=[{previous_path:dep,previous_blob:c,current_path:target,current_blob:d,report:'migration.md',scope:'equivalent moved result and affected checks'}];
  return x;
};
const migratedCatalog={books:[...catalog.books,{id:'destination',chapters:[target]}]};
const migratedConfig={...config,active_books:['test']};
const migratedBlobs={[path]:b,[dep]:null,[target]:d};
const migratedRun=(x,blobs=migratedBlobs,cat=migratedCatalog)=>planQueue(cat,{books:[{chapters:[x]}]},migratedConfig,blobs);
const migratedStale=(x,blobs,cat)=>assert.equal(migratedRun(x,blobs,cat).material[0]?.action,'revalidate_changed_scope');
test('accepts a unique documented migrated dependency with retired old path and exact current target',()=>assert.equal(migratedRun(migration()).counts.closed,1));
test('migration accepts absent retired path as well as a null hash',()=>assert.equal(migratedRun(migration(),{[path]:b,[target]:d}).counts.closed,1));
test('migration rejects unknown old historical hash',()=>{const x=migration();x.dependency_migrations[0].previous_blob=e;migratedStale(x)});
test('migration rejects old path still present with different blob',()=>migratedStale(migration(),{...migratedBlobs,[dep]:a}));
test('migration rejects old path still active in catalog',()=>migratedStale(migration(),migratedBlobs,{books:[...migratedCatalog.books,{id:'old',chapters:[dep]}]}));
test('migration rejects target absent from active catalog',()=>migratedStale(migration(),migratedBlobs,catalog));
test('migration rejects stale target hash',()=>migratedStale(migration(),{...migratedBlobs,[target]:e}));
test('migration rejects missing exact target pin',()=>{const x=migration();delete x.revalidated_dependency_blobs[target];migratedStale(x)});
test('migration rejects missing scope evidence',()=>{const x=migration();delete x.dependency_migrations[0].scope;migratedStale(x)});
test('migration rejects missing report',()=>{const x=migration();delete x.dependency_migrations[0].report;migratedStale(x)});
test('migration rejects ambiguous duplicate mappings',()=>{const x=migration();x.dependency_migrations.push({...x.dependency_migrations[0]});migratedStale(x)});
test('migration rejects missing technical acceptance',()=>{const x=migration();delete x.technical_report;migratedStale(x)});
test('migration cannot promote E2',()=>{const x=migration();x.status='E2';assert.equal(migratedRun(x).counts.closed,0)});
