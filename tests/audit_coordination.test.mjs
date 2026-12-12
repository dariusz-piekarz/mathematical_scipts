#!/usr/bin/env node
// Test coordination against real Git history in a disposable repository.
import assert from 'node:assert/strict';
import { execFileSync, spawnSync } from 'node:child_process';
import { mkdtempSync, mkdirSync, writeFileSync, rmSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { fromGit, transition, preflight, selfTest } from '../tools/audit_coordination.mjs';

const root=mkdtempSync(join(tmpdir(),'atlas-coordination-'));
const git=(...args)=>execFileSync('git',['-C',root,...args]).toString().trim();
const save=(p,v)=>writeFileSync(join(root,p),typeof v==='string'?v:JSON.stringify(v));
const chapter='chapters/pl/aa/01-x.tex', plan='plan.md', ledger='catalog/work_assignments.json';
try{
 git('init','-q');
 git('config','user.name','Coordination test');
 git('config','user.email','coordination@example.invalid');
 mkdirSync(join(root,'chapters/pl/aa'),{recursive:true});
 mkdirSync(join(root,'catalog'));
 save(chapter,'original'); save(plan,'plan');
 save('catalog/books.json',{books:[{id:'aa',chapters:[chapter]}]});
 git('add','.');git('commit','-qm','initial');
 assert.throws(()=>fromGit(root,'HEAD'),/not initialized/);
 save(ledger,{schema_version:1,generation:0,active:[]});
 git('add','.');git('commit','-qm','test genesis');
 const a=fromGit(root,'HEAD');
 const req={action:'acquire',id:'assignment',actor:'chat1',book:'aa',
    chapters:[chapter],files:[plan],plan,
    expected_generation:a.state.generation,expected_revision:a.snapshot.revision};
 const proposal=transition(a.state,req,a.snapshot);
 const competing=transition(a.state,{...req,id:'other',actor:'chat2'},a.snapshot);
 // Both proposals can be computed, but only one can publish from the same head.
 save(ledger,proposal);git('add',ledger);git('commit','-qm','claim one');
 const b=fromGit(root,'HEAD');
 assert.throws(()=>transition(b.state,{...req,id:'other',actor:'chat2',
   expected_revision:b.snapshot.revision,expected_generation:b.state.generation},b.snapshot),/scope conflict/);
 assert.equal(competing.generation,b.state.generation);
 const pre={id:'assignment',actor:'chat1',expected_revision:b.snapshot.revision,
   expected_generation:b.state.generation,changed_paths:[chapter],
   expected_blobs:{[chapter]:b.snapshot.blobs[chapter]}};
 assert.equal(preflight(b.state,pre,b.snapshot).conflict_free,true);
 // Simulate a competing commit based on the old parent.
 git('checkout','-qb','competitor',a.snapshot.revision);
 save(ledger,competing);git('add',ledger);git('commit','-qm','claim two');
 const competingHead=git('rev-parse','HEAD');
 git('checkout','-q','--detach',b.snapshot.revision);
 git('update-ref','refs/heads/publication-test',b.snapshot.revision);
 const raced=spawnSync('git',['-C',root,'update-ref','refs/heads/publication-test',
     competingHead,a.snapshot.revision]);
 assert.notEqual(raced.status,0);
 assert.equal(git('rev-parse','refs/heads/publication-test'),b.snapshot.revision);
 save(chapter,'parallel modification');git('add',chapter);git('commit','-qm','changed source');
 const c=fromGit(root,'HEAD');
 assert.throws(()=>preflight(c.state,pre,c.snapshot),/stale revision/);
 assert.equal(preflight(c.state,{...pre,expected_revision:c.snapshot.revision},c.snapshot).conflict_free,false);
 console.log('Coordination logic:',selfTest().length,'PASS; pinned Git and competing local publication fixture PASS');
}finally{rmSync(root,{recursive:true,force:true});}
