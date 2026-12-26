#!/usr/bin/env node
import assert from 'node:assert/strict';
import { execFileSync, spawnSync } from 'node:child_process';
import { mkdtempSync, mkdirSync, writeFileSync, rmSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { fromGit, transition } from '../tools/audit_coordination.mjs';
import { inspectCommit, inspectLedgerCommit, selfTest } from '../tools/audit_publication.mjs';

const tmp=mkdtempSync(join(tmpdir(),'atlas-publication-'));
const root=join(tmp,'local'),remote=join(tmp,'remote.git');
mkdirSync(root);
const git=(...args)=>execFileSync('git',['-C',root,...args]).toString().trim();
const save=(p,v)=>writeFileSync(join(root,p),typeof v==='string'?v:JSON.stringify(v));
const chapter='chapters/pl/aa/01-x.tex', plan='plan.md', ledger='catalog/work_assignments.json';
try{
 git('init','-q');git('config','user.name','Publication test');git('config','user.email','publication@example.invalid');
 mkdirSync(join(root,'chapters/pl/aa'),{recursive:true});mkdirSync(join(root,'catalog'));
 save(chapter,'original');save(plan,'plan');save('other.txt','other');
 save('catalog/books.json',{schema_version:1,books:[{id:'aa',chapters:[chapter]}]});
 save('catalog/audit_registry.json',{schema_version:1,books:[{id:'aa',chapters:[{path:chapter,status:'unknown'},{path:'unassigned.tex',status:'verified'}]}]});
 save(ledger,{schema_version:1,generation:0,active:[]});
 git('add','.');git('commit','-qm','initial');
 const a=fromGit(root,'HEAD');
 const req={action:'acquire',id:'assignment',actor:'chat1',book:'aa',chapters:[chapter],files:[plan,'catalog/audit_registry.json'],plan,
   expected_generation:a.state.generation,expected_revision:a.snapshot.revision};
 save(ledger,transition(a.state,req,a.snapshot));git('add',ledger);git('commit','-qm','claim');
 const b=fromGit(root,'HEAD');
 assert.equal(inspectLedgerCommit(root,a.snapshot.revision,b.snapshot.revision,req).publication_check,'eligible_for_guarded_publication');
 const pre={id:'assignment',actor:'chat1',expected_revision:b.snapshot.revision,
   expected_generation:b.state.generation,changed_paths:[chapter],expected_blobs:{[chapter]:b.snapshot.blobs[chapter]}};
 save(chapter,'new proof');git('add',chapter);git('commit','-qm','content');
 const accepted=git('rev-parse','HEAD');
 const ok=inspectCommit(root,b.snapshot.revision,accepted,pre);
 assert.equal(ok.publication_check,'eligible_for_guarded_publication');
 assert.equal(ok.actual_changes[0].path,chapter);
 assert.equal(ok.write_authorized,false);
 git('checkout','-qb','hidden',b.snapshot.revision);
 save(chapter,'alternate proof');save('other.txt','hidden');
 git('add','.');git('commit','-qm','out of scope');
 assert.throws(()=>inspectCommit(root,b.snapshot.revision,'HEAD',pre),/declared scope differs/);
 const outside=inspectCommit(root,b.snapshot.revision,'HEAD',{...pre,changed_paths:[chapter,'other.txt'],expected_blobs:{...pre.expected_blobs,'other.txt':b.snapshot.blobs['other.txt']}});
 assert.equal(outside.publication_check,'blocked');
 git('checkout','-qb','competitor',b.snapshot.revision);
 save(chapter,'parallel proof');git('add',chapter);git('commit','-qm','competing content');
 const other=git('rev-parse','HEAD');
 assert.equal(inspectCommit(root,b.snapshot.revision,other,pre).publication_check,'eligible_for_guarded_publication');
 execFileSync('git',['init','--bare','-q',remote]);
 git('push',remote,b.snapshot.revision+':refs/heads/work');
 git('push',remote,accepted+':refs/heads/work');
 const rejected=spawnSync('git',['-C',root,'push',remote,other+':refs/heads/work']);
 assert.notEqual(rejected.status,0);
 const current=execFileSync('git',['--git-dir',remote,'rev-parse','refs/heads/work']).toString().trim();
 assert.equal(current,accepted);
 assert.throws(()=>inspectCommit(root,accepted,other,{...pre,expected_revision:accepted}),/expected parent/);
 git('checkout','-qb','registry-case',b.snapshot.revision);
 const reg='catalog/audit_registry.json';
 const regReq={...pre,changed_paths:[reg],expected_blobs:{[reg]:b.snapshot.blobs[reg]}};
 save(reg,{schema_version:1,books:[{id:'aa',chapters:[{path:chapter,status:'in_progress'},{path:'unassigned.tex',status:'verified'}]}]});
 git('add',reg);git('commit','-qm','scoped registry change');
 assert.equal(inspectCommit(root,b.snapshot.revision,'HEAD',regReq).publication_check,'eligible_for_guarded_publication');
 git('checkout','-qb','registry-conflict',b.snapshot.revision);
 save(reg,{schema_version:1,books:[{id:'aa',chapters:[{path:chapter,status:'in_progress'},{path:'unassigned.tex',status:'unknown'}]}]});
 git('add',reg);git('commit','-qm','foreign registry change');
 const blocked=inspectCommit(root,b.snapshot.revision,'HEAD',regReq);
 assert.equal(blocked.publication_check,'blocked');
 assert.ok(blocked.issues.some(x=>x.reason==='unassigned_chapter_entry_changed'));
 console.log('Publication logic:',selfTest().length,'PASS; real diff, ledger transition and non-forced push race PASS');
}finally{rmSync(tmp,{recursive:true,force:true});}
