#!/usr/bin/env python3
"""Same-run OP bundle handoff. No cross-run cache or inherited audit status."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
from ci_pdf_receipt import output_hashes

OUTPUTS=['operator_theory.'+x for x in ('pdf','aux','log','fls')]
WORKFLOW='.github/workflows/ci-op-shared-pdf.yml'
CONTRACT={'outputs':OUTPUTS}

def context(root, kind, sha, run_id, attempt):
    actual=subprocess.check_output(['git','-C',str(root),'rev-parse','HEAD'],text=True).strip()
    if not re.fullmatch(r'[0-9a-f]{40}',sha) or actual!=sha:
        raise ValueError('Not the exact candidate checkout')
    if not run_id.isdecimal() or not attempt.isdecimal() or kind not in {'op','transport_fixture'}:
        raise ValueError('Invalid same-run identity')
    recipe=hashlib.sha256((root/WORKFLOW).read_bytes()+(root/'tools/ci_op_shared_pdf.py').read_bytes()+
                          (root/'tools/ci_pdf_receipt.py').read_bytes()).hexdigest()
    return {'schema':1,'kind':kind,'candidate_sha':sha,'run_id':run_id,
            'attempt':attempt,'recipe_sha256':recipe}

def pack(source, directory, identity):
    # Source is the output directory of the one successful producer job.
    hashes=output_hashes(source,CONTRACT)
    directory.mkdir(parents=True,exist_ok=False)
    for n in OUTPUTS:
        shutil.copyfile(source/n,directory/n)
    manifest={**identity,'outputs':hashes}
    (directory/'manifest.json').write_text(json.dumps(manifest,sort_keys=True)+'\n',encoding='utf-8')
    return manifest

def verify(directory, identity):
    if directory.is_symlink() or set(p.name for p in directory.iterdir())!=set(OUTPUTS+['manifest.json']):
        raise ValueError('Unexpected bundle members')
    m=directory/'manifest.json'
    if m.is_symlink() or not m.is_file():
        raise ValueError('Missing manifest')
    manifest=json.loads(m.read_text(encoding='utf-8'))
    if {k:v for k,v in manifest.items() if k!='outputs'}!=identity:
        raise ValueError('Foreign candidate/run/attempt/recipe')
    if output_hashes(directory,CONTRACT)!=manifest['outputs']:
        raise ValueError('Changed bundle output')
    return {'decision':'VERIFIED_SAME_RUN_HANDOFF','candidate_sha':identity['candidate_sha'],
            'kind':identity['kind'],'audit_status_awarded':False}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('command',choices=['pack','verify'])
    p.add_argument('--kind',choices=['op','transport_fixture'],required=True)
    p.add_argument('--directory',type=Path,required=True)
    p.add_argument('--source',type=Path)
    p.add_argument('--root',type=Path,default=Path.cwd())
    a=p.parse_args()
    ident=context(a.root,a.kind,os.environ['GITHUB_SHA'],os.environ['GITHUB_RUN_ID'],os.environ['GITHUB_RUN_ATTEMPT'])
    if a.command=='pack':
        if a.source is None:
            p.error('pack requires --source')
        result=pack(a.source,a.directory,ident)
    else:
        result=verify(a.directory,ident)
    print(json.dumps(result,sort_keys=True))

if __name__=='__main__':
    main()
