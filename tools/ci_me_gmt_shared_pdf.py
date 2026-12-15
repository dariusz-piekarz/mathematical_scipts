#!/usr/bin/env python3
"""Share only full ME/GMT outputs within an exact, explicitly selected run."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
from ci_op_shared_pdf import pack, verify
from validate_ci_request import validate

WORKFLOW='.github/workflows/ci-me-gmt-shared-pdf.yml'
OUTPUTS=[f'{book}.{ext}' for book in ('measure_theory','geometric_measure_theory')
         for ext in ('pdf','aux','log','fls')]
CONTRACT={'outputs':OUTPUTS,'log_policy':'me_gmt_same_run'}

def scope(value):
    if value=='ALL':
        return list(range(24,31))
    parts=value.split(',')
    if any(not re.fullmatch(r'GMT0[1-7]',x) for x in parts) or len(parts)!=len(set(parts)):
        raise ValueError('Expected ALL or distinct GMT01..GMT07')
    return sorted(23+int(x[3:]) for x in parts)

def pinned(root,sha):
    if not re.fullmatch(r'[0-9a-f]{40}',sha) or subprocess.check_output(
        ['git','-C',str(root),'rev-parse','HEAD'],text=True).strip()!=sha:
        raise ValueError('Wrong candidate')

def request(root,event,sha,before,value):
    pinned(root,sha)
    if event=='push':
        result=validate(root,'ci-me-gmt-shared-pdf',before,sha)
        if result['mode']!='explicit_request':
            raise ValueError('Only isolated grouped markers are allowed')
        value=result['scope']
    elif event!='workflow_dispatch':
        raise ValueError('Unsupported event')
    return scope(value)

def identity(root,sha,run,attempt):
    pinned(root,sha)
    if not run.isdecimal() or not attempt.isdecimal():
        raise ValueError('Invalid run identity')
    recipe=hashlib.sha256()
    for path in (WORKFLOW,'tools/ci_me_gmt_shared_pdf.py','tools/ci_op_shared_pdf.py','tools/ci_pdf_receipt.py'):
        recipe.update(hashlib.sha256((root/path).read_bytes()).digest())
    return {'schema':1,'kind':'me_gmt','candidate_sha':sha,'run_id':run,
            'attempt':attempt,'recipe_sha256':recipe.hexdigest()}

def restore(directory,target,ident):
    result=verify(directory,ident,CONTRACT)
    # Never overwrite existing files (including tracked source or symlinks).
    if target.is_symlink() or any((target/n).exists() or (target/n).is_symlink() for n in OUTPUTS):
        raise ValueError('Shared output would overwrite existing file')
    for n in OUTPUTS:
        shutil.copyfile(directory/n,target/n)
    return result

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('command',choices=['request','pack','restore'])
    p.add_argument('--root',type=Path,default=Path.cwd())
    p.add_argument('--directory',type=Path)
    p.add_argument('--output',type=Path)
    a=p.parse_args()
    sha=os.environ['GITHUB_SHA']
    if a.command=='request':
        selected=request(a.root,os.environ['GITHUB_EVENT_NAME'],sha,
                         os.environ.get('CI_BEFORE',''),os.environ.get('REQUEST_SCOPE',''))
        with a.output.open('a') as f:
            f.write('chapters='+json.dumps(selected,separators=(',',':'))+'\n')
        print(json.dumps({'selected':selected,'audit_status_awarded':False}))
    else:
        ident=identity(a.root,sha,os.environ['GITHUB_RUN_ID'],os.environ['GITHUB_RUN_ATTEMPT'])
        target=a.root/'books/pl'
        result=pack(target,a.directory,ident,CONTRACT) if a.command=='pack' else restore(a.directory,target,ident)
        print(json.dumps(result,sort_keys=True))

if __name__=='__main__':
    main()
