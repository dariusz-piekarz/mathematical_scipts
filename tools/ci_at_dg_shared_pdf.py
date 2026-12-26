#!/usr/bin/env python3
"""Same-run grouped AT/DG builds. Original separate DG warning policies apply."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
from validate_ci_request import validate

WORKFLOW='.github/workflows/ci-at-dg-shared-pdf.yml'
AUDITS={
  "cohomology-homology": {
    "kind": "dg10",
    "test": "test_at_dg_pairwise_03_06_09_10.py"
  },
  "duality-characteristic": {
    "kind": "dgfull",
    "test": "test_at_dg_pairwise_11_17.py"
  },
  "euler-index-boundary": {
    "kind": "dgfull",
    "test": "test_at_dg_pairwise_21_17.py"
  },
  "higher-homotopy-hurewicz": {
    "kind": "dg10",
    "test": "test_at_dg_pairwise_06_09.py"
  },
  "homotopy-homology": {
    "kind": "dg10",
    "test": "test_at_dg_pairwise_04_07_05_08.py"
  },
  "morse-homology": {
    "kind": "dgfull",
    "test": "test_at_dg_pairwise_18_18.py"
  },
  "pontryagin-thom-cobordism": {
    "kind": "dgfull",
    "test": "test_at_dg_pairwise_17_19.py"
  }
}
JOBS={'at':('audit_at_29_30','audit_at_29_30'),
      'dg10':('audit_dg_03_06_09_10','dg_pair'),
      'dgfull':('audit_dg_17_at11','dg_duality')}

def scope(value):
    names=list(AUDITS) if value=='ALL' else value.split(',')
    if not names or any(n not in AUDITS for n in names) or len(names)!=len(set(names)):
        raise ValueError('Expected ALL or distinct named AT/DG comparative audits')
    return [{'audit':n,**AUDITS[n]} for n in sorted(names)]

def pinned(root,sha):
    if not re.fullmatch(r'[0-9a-f]{40}',sha) or subprocess.check_output(
        ['git','-C',str(root),'rev-parse','HEAD'],text=True).strip()!=sha:
        raise ValueError('Wrong candidate')

def select(root,event,sha,before,value):
    pinned(root,sha)
    if event=='push':
        result=validate(root,'ci-at-dg-shared-pdf',before,sha)
        if result['mode']!='explicit_request':
            raise ValueError('Only isolated grouped markers are allowed')
        value=result['scope']
    elif event!='workflow_dispatch':
        raise ValueError('Unsupported event')
    return scope(value)

def check_jobname(root):
    # The historic recipes differ in their TeX jobname. Refuse grouping if
    # tracked sources in the involved books/shared trees use that variable.
    result=subprocess.run(['git','-C',str(root),'grep','-n','-F',r'\jobname','HEAD','--',
                           'books/pl/algebraic_topology.tex',
                           'books/pl/differential_geometry_and_topology.tex',
                           'chapters/pl/algebraic_topology',
                           'chapters/pl/differential_geometry_and_topology',
                           'shared','latex'],capture_output=True,text=True)
    if result.returncode!=1:
        raise ValueError('Unresolved jobname dependence or grep error: '+result.stdout[:1000])

def identity(root,kind,sha,run,attempt):
    pinned(root,sha)
    if kind not in JOBS or not run.isdecimal() or not attempt.isdecimal():
        raise ValueError('Invalid same-run identity')
    recipe=hashlib.sha256()
    for path in (WORKFLOW,'tools/ci_at_dg_shared_pdf.py'):
        recipe.update(hashlib.sha256((root/path).read_bytes()).digest())
    return {'schema':1,'kind':kind,'candidate_sha':sha,'run_id':run,
            'attempt':attempt,'recipe_sha256':recipe.hexdigest()}

def names(kind):
    job,log=JOBS[kind]
    return [job+'.'+ext for ext in ('pdf','aux','log','fls')]+[f'{log}_pass{i}.log' for i in range(1,4)]

def hashes(directory,kind):
    result={}
    for n in names(kind):
        p=directory/n
        if p.is_symlink() or not p.is_file() or p.stat().st_size==0:
            raise ValueError('Missing or invalid output: '+n)
        with p.open('rb') as f:
            if n.endswith('.pdf') and f.read(5)!=b'%PDF-':
                raise ValueError('Bad PDF header')
            f.seek(0)
            result[n]=hashlib.file_digest(f,'sha256').hexdigest()
    return result

def pack(source,directory,ident):
    # Producer has already executed the exact original diagnostic script.
    output=hashes(source,ident['kind'])
    directory.mkdir(parents=True,exist_ok=False)
    for n in output:
        shutil.copyfile(source/n,directory/n)
    (directory/'manifest.json').write_text(json.dumps({**ident,'outputs':output},sort_keys=True)+'\n')
    return output

def verify(directory,ident):
    if directory.is_symlink() or set(p.name for p in directory.iterdir())!=set(names(ident['kind'])+['manifest.json']):
        raise ValueError('Unexpected bundle members')
    m=directory/'manifest.json'
    if m.is_symlink():
        raise ValueError('Linked manifest')
    data=json.loads(m.read_text())
    if data!={**ident,'outputs':hashes(directory,ident['kind'])}:
        raise ValueError('Foreign or changed bundle')
    return {'decision':'VERIFIED_SAME_RUN_HANDOFF','kind':ident['kind'],
            'audit_status_awarded':False}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('command',choices=['request','pack','verify'])
    p.add_argument('--root',type=Path,default=Path.cwd())
    p.add_argument('--kind',choices=JOBS)
    p.add_argument('--directory',type=Path)
    p.add_argument('--output',type=Path)
    a=p.parse_args()
    sha=os.environ['GITHUB_SHA']
    if a.command=='request':
        rows=select(a.root,os.environ['GITHUB_EVENT_NAME'],sha,os.environ.get('CI_BEFORE',''),
                    os.environ.get('REQUEST_SCOPE',''))
        check_jobname(a.root)
        with a.output.open('a') as f:
            f.write('matrix='+json.dumps({'include':rows},separators=(',',':'))+'\n')
            for k in ('dg10','dgfull'):
                f.write(k+'='+str(any(x['kind']==k for x in rows)).lower()+'\n')
        print(json.dumps(rows))
    else:
        ident=identity(a.root,a.kind,sha,os.environ['GITHUB_RUN_ID'],os.environ['GITHUB_RUN_ATTEMPT'])
        print(json.dumps(pack(a.root/'books/pl',a.directory,ident) if a.command=='pack' else verify(a.directory,ident)))

if __name__=='__main__':
    main()
