#!/usr/bin/env node
// Execution-level acceptance, independent of the lexical self-tests.
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { createHash } from 'node:crypto';
import { mkdtempSync, writeFileSync, mkdirSync, rmSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { extract, selfTest } from '../tools/audit_unit_extract.mjs';
import { compare, selfTest as compareSelfTest } from '../tools/audit_unit_compare.mjs';
import { fromGit, impact, comparisonSeeds, logicalCycles, selfTest as impactSelfTest } from '../tools/audit_unit_impact.mjs';

const root=process.argv[2]??'.';
const ref=process.argv[3]??'HEAD';
const git=(cwd,...args)=>execFileSync('git',['-C',cwd,...args],{maxBuffer:64*1024*1024});
const sha=b=>createHash('sha256').update(b).digest('hex');
const pilot=[
 ['chapters/pl/abstract_algebra/01-grupy-podgrupy-i-grupy-cykliczne.tex','8e88435871d142f1c49fdb1c663c13fb8cba3c76',12],
 ['chapters/pl/mathematical_analysis_i/01-konstrukcja-systemow-liczbowych.tex','75488e7e0ab4f72fe260628ad1c234bcd0c36f78',16],
 ['chapters/pl/algebraic_topology/01-jezyk-i-podstawowe-konstrukcje-topologiczne.tex','0105de9aa9e49163ae1c6035e6f41b8c7fb2cf90',4]
];
function verify(root,ref,path){
 const a=extract(root,ref,path), b=extract(root,ref,path);
 assert.deepEqual(a,b);
 assert.equal(a.semantic_coverage,'unverified');
 assert.match(a.revision,/^[0-9a-f]{40,64}$/);
 const raw=git(root,'show',a.revision+':'+path);
 assert.equal(a.source_bytes,raw.length);
 assert.equal(a.source_blob,git(root,'rev-parse',a.revision+':'+path).toString().trim());
 let end=0;
 for(const s of a.segments){
  assert.equal(s.range_bytes[0],end);
  assert.ok(s.range_bytes[1]>end);
  end=s.range_bytes[1];
 }
 assert.equal(end,raw.length);
 const ids=new Set(a.units.map(u=>u.occurrence_id));
 assert.equal(ids.size,a.units.length);
 for(const u of a.units){
  assert.equal(u.content_sha256,sha(raw.subarray(...u.range_bytes)));
  assert.equal(u.unit_id,null);
  assert.equal(u.owner_result_id,null);
  if(u.parent_occurrence!==null)assert.ok(ids.has(u.parent_occurrence));
 }
 return a;
}
for(const [path,blob,count] of pilot){
 const a=verify(root,ref,path);
 // Frozen pilot expectations only; newer source versions need new evidence.
 assert.equal(a.source_blob,blob);
 assert.equal(a.units.filter(u=>u.kind==='proof').length,count);
 if(path.includes('algebraic_topology'))assert.ok(a.commands.some(c=>c.command==='atlasref'&&c.value==='KAT-07::def:pushout'));
 const diff=compare(root,ref,ref,path);
 assert.equal(diff.source_blob_equal,true);
 assert.equal(diff.outside_context_equal,true);
 assert.ok([...diff.matches,...diff.candidates].every(x=>x.content_equal&&!x.identity_confirmed));
 assert.equal(diff.semantic_coverage,'unverified');
 console.log(JSON.stringify({path,blob,bytes:a.source_bytes,units:a.units.length,diagnostics:a.diagnostics.length,proofs:count,matched:diff.matches.length,candidates:diff.candidates.length,unresolved:diff.unmatched_before.length}));
}
const pilotGraph=fromGit(root,ref,pilot.map(x=>x[0]));
assert.equal(pilotGraph.scope.length,3);
assert.equal(pilotGraph.dependency_coverage,'unverified');
assert.ok(pilotGraph.unresolved.some(x=>x.reason==='qualified_resolver_required'));
assert.ok(pilotGraph.edges.some(x=>x.origin==='literal_reference_candidate'));
assert.equal(logicalCycles(pilotGraph).absence_does_not_establish_acyclicity,true);
const temp=mkdtempSync(join(tmpdir(),'atlas-extractor-'));
try{
 git(temp,'init','-q');
 git(temp,'config','user.name','Extractor test');
 git(temp,'config','user.email','extractor@example.invalid');
 mkdirSync(join(temp,'catalog')); mkdirSync(join(temp,'chapters'));
 const p='chapters/test.tex';
 writeFileSync(join(temp,'catalog/books.json'),JSON.stringify({books:[{id:'test',chapters:[p]}]}));
 const old=String.raw`Zażółć 😀
\begin{lemat}\label{x} teza\end{lemat}
\begin{proof}stary dowód\end{proof}
`;
 writeFileSync(join(temp,p),old);
 git(temp,'add','.');git(temp,'commit','-qm','first');
 const rev=git(temp,'rev-parse','HEAD').toString().trim();
 writeFileSync(join(temp,p),old.replace('stary','nowy'));
 git(temp,'add','.');git(temp,'commit','-qm','second');
 const a=verify(temp,rev,p), b=verify(temp,'HEAD',p);
 assert.equal(a.units[0].content_sha256,b.units[0].content_sha256);
 assert.notEqual(a.units[1].content_sha256,b.units[1].content_sha256);
 assert.notEqual(a.revision,b.revision);
 assert.throws(()=>extract(temp,'HEAD','not-catalogued.tex'));
 const diff=compare(temp,rev,'HEAD',p);
 assert.equal(diff.matches.length,1);
 assert.equal(diff.matches[0].content_equal,true);
 assert.equal(diff.candidates.length,1);
 assert.equal(diff.candidates[0].basis,'anchored_slot_suggestion');
 assert.equal(diff.candidates[0].content_equal,false);
 assert.equal(diff.outside_context_equal,true);
 const ga=fromGit(temp,rev,[p]),gb=fromGit(temp,'HEAD',[p]);
 const seeds=comparisonSeeds(diff,ga,gb);
 assert.equal(seeds.before.length,1);
 assert.equal(seeds.after.length,1);
 assert.equal(impact(gb,seeds.after).review_queue.length,1);
 assert.equal(impact(gb,seeds.after).automatic_status_changes,false);
 writeFileSync(join(temp,p),old.replace('Zażółć','Inna konwencja'));
 git(temp,'add','.');git(temp,'commit','-qm','context change');
 const ctx=compare(temp,rev,'HEAD',p);
 assert.equal(ctx.outside_context_equal,false);
 assert.ok([...ctx.matches,...ctx.candidates].every(x=>x.content_equal));
 console.log('Temporary Git fixture: PASS');
}finally{rmSync(temp,{recursive:true,force:true});}
console.log('Lexical self-tests:',selfTest().length);
console.log('Comparison self-tests:',compareSelfTest().length);
console.log('Impact self-tests:',impactSelfTest().length);
