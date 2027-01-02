#!/usr/bin/env node
// Real Git activation fixture; never edits a production ledger or draft.
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { mkdtempSync, mkdirSync, writeFileSync, rmSync, copyFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { fromGit, transition, selfTest as coordinationTests } from '../tools/audit_coordination.mjs';
import { inspectCommit, inspectLedgerCommit, selfTest as publicationTests } from '../tools/audit_publication.mjs';

const root=mkdtempSync(join(tmpdir(),'atlas-draft-activation-'));
const git=(...args)=>execFileSync('git',['-C',root,...args]).toString().trim();
const save=(p,v)=>writeFileSync(join(root,p),typeof v==='string'?v:JSON.stringify(v));
const draft='sources/pl/aa_candidate/02-x.tex', target='chapters/pl/aa/02-x.tex';
const plan='plan.md', catalog='catalog/books.json', ledger='catalog/work_assignments.json';
const reg='catalog/audit_registry.json';
try{
 git('init','-q');git('config','user.name','Activation fixture');git('config','user.email','fixture@example.invalid');
 for(const d of ['sources/pl/aa_candidate','chapters/pl/aa','catalog'])mkdirSync(join(root,d),{recursive:true});
 save(draft,'Pinned mathematical draft');save(plan,'approved fixture scope');
 save(catalog,{schema_version:1,books:[{id:'aa',chapters:[]}]});
 save(reg,{schema_version:1,books:[{id:'aa',chapters:[]}]});
 save(ledger,{schema_version:1,generation:0,active:[]});
 git('add','.');git('commit','-qm','test genesis');
 const a=fromGit(root,'HEAD');
 const req={action:'acquire',id:'activation',actor:'fixture-owner',book:'aa',
    drafts:[draft],new_chapters:[target],files:[plan,catalog,reg],plan,
    activations:[{draft,target,draft_blob:a.snapshot.blobs[draft]}],
    expected_revision:a.snapshot.revision,expected_generation:0};
 save(ledger,transition(a.state,req,a.snapshot));git('add',ledger);git('commit','-qm','reserve activation');
 const b=fromGit(root,'HEAD');
 assert.equal(inspectLedgerCommit(root,a.snapshot.revision,b.snapshot.revision,req).publication_check,'eligible_for_guarded_publication');
 const request={id:req.id,actor:req.actor,expected_revision:b.snapshot.revision,expected_generation:1,
    changed_paths:[target,catalog,reg],expected_blobs:{[target]:null,[catalog]:b.snapshot.blobs[catalog],[reg]:b.snapshot.blobs[reg]}};
 copyFileSync(join(root,draft),join(root,target));
 save(catalog,{schema_version:1,books:[{id:'aa',chapters:[target]}]});
 save(reg,{schema_version:1,books:[{id:'aa',chapters:[{path:target,status:'unknown'}]}]});
 git('add','.');git('commit','-qm','activate pinned copy');
 const good=inspectCommit(root,b.snapshot.revision,'HEAD',request);
 assert.equal(good.publication_check,'eligible_for_guarded_publication',JSON.stringify(good.issues));
 assert.equal(good.write_authorized,false);
 assert.equal(git('rev-parse','HEAD:'+draft),git('rev-parse','HEAD:'+target));
 // After activation, preserve the chapter and draft reservation while
 // releasing shared files. This is one ledger-only commit.
 const activated=fromGit(root,'HEAD');
 const previous=activated.state.active[0];
 const scope={chapters:[target],new_chapters:[],files:[plan],new_reports:[],drafts:[draft],new_drafts:[],activations:[]};
 const amend={action:'amend',id:req.id,actor:req.actor,reason:'activation integrated; release shared files',
    scope,release_paths:[catalog,reg],expected_revision:activated.snapshot.revision,expected_generation:activated.state.generation,
    expected_blobs:Object.fromEntries(previous.paths.map(p=>[p,activated.snapshot.blobs[p]??null]))};
 const next=transition(activated.state,amend,activated.snapshot);
 assert.equal(next.active[0].acquired_revision,previous.acquired_revision);
 assert.deepEqual(next.active[0].paths,[target,plan,draft].sort());
 save(ledger,next);git('add',ledger);git('commit','-qm','atomically amend assignment');
 const amended=fromGit(root,'HEAD');
 assert.equal(inspectLedgerCommit(root,activated.snapshot.revision,amended.snapshot.revision,amend).publication_check,'eligible_for_guarded_publication');
 assert.throws(()=>transition(amended.state,amend,amended.snapshot),/stale revision or generation/);

 git('checkout','-qb','altered',b.snapshot.revision);
 mkdirSync(join(root,'chapters/pl/aa'),{recursive:true});
 save(target,'changed during activation');save(catalog,{schema_version:1,books:[{id:'aa',chapters:[target]}]});
 save(reg,{schema_version:1,books:[{id:'aa',chapters:[{path:target,status:'unknown'}]}]});
 git('add','.');git('commit','-qm','altered copy');
 assert.equal(inspectCommit(root,b.snapshot.revision,'HEAD',request).publication_check,'blocked');
 git('checkout','-qb','remove-draft',b.snapshot.revision);
 mkdirSync(join(root,'chapters/pl/aa'),{recursive:true});
 copyFileSync(join(root,draft),join(root,target));git('rm','-q',draft);
 save(catalog,{schema_version:1,books:[{id:'aa',chapters:[target]}]});
 save(reg,{schema_version:1,books:[{id:'aa',chapters:[{path:target,status:'unknown'}]}]});
 git('add','.');git('commit','-qm','premature retirement');
 const deleted=inspectCommit(root,b.snapshot.revision,'HEAD',{...request,changed_paths:[...request.changed_paths,draft],expected_blobs:{...request.expected_blobs,[draft]:b.snapshot.blobs[draft]}});
 assert.equal(deleted.publication_check,'blocked');
 console.log('Coordination:',coordinationTests().length,'PASS; publication:',publicationTests().length,'PASS; real draft activation fixture PASS');
}finally{rmSync(root,{recursive:true,force:true});}
