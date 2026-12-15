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
from validate_ci_request import validate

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

def pack(source, directory, identity, contract=CONTRACT):
    # Source is the output directory of the one successful producer job.
    hashes=output_hashes(source,contract)
    directory.mkdir(parents=True,exist_ok=False)
    for n in contract['outputs']:
        shutil.copyfile(source/n,directory/n)
    manifest={**identity,'outputs':hashes}
    (directory/'manifest.json').write_text(json.dumps(manifest,sort_keys=True)+'\n',encoding='utf-8')
    return manifest

def verify(directory, identity, contract=CONTRACT):
    if directory.is_symlink() or set(p.name for p in directory.iterdir())!=set(contract['outputs']+['manifest.json']):
        raise ValueError('Unexpected bundle members')
    m=directory/'manifest.json'
    if m.is_symlink() or not m.is_file():
        raise ValueError('Missing manifest')
    manifest=json.loads(m.read_text(encoding='utf-8'))
    if {k:v for k,v in manifest.items() if k!='outputs'}!=identity:
        raise ValueError('Foreign candidate/run/attempt/recipe')
    if output_hashes(directory,contract)!=manifest['outputs']:
        raise ValueError('Changed bundle output')
    return {'decision':'VERIFIED_SAME_RUN_HANDOFF','candidate_sha':identity['candidate_sha'],
            'kind':identity['kind'],'audit_status_awarded':False}

def request_scope(scope):
    """The grouped marker selects only named historical regressions."""
    if scope=='ALL':
        return list(range(29,34))
    parts=scope.split(',')
    if not parts or any(not re.fullmatch(r'AF(?:29|30|31|32|33)',p) for p in parts):
        raise ValueError('Expected ALL or comma-separated AF29..AF33')
    if len(set(parts))!=len(parts):
        raise ValueError('Duplicate AF audit')
    return sorted(int(p[2:]) for p in parts)

def select_request(root,event,sha,before,scope):
    actual=subprocess.check_output(['git','-C',str(root),'rev-parse','HEAD'],text=True).strip()
    if not re.fullmatch(r'[0-9a-f]{40}',sha) or actual!=sha:
        raise ValueError('Not the exact candidate checkout')
    if event=='push':
        result=validate(root,'ci-op-shared-pdf',before,sha)
        if result['mode']!='explicit_request':
            raise ValueError('Grouped push requires isolated request marker')
        scope=result['scope']
    elif event!='workflow_dispatch':
        raise ValueError('Unsupported grouped request event: '+event)
    return request_scope(scope)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('command',choices=['pack','verify','request'])
    p.add_argument('--kind',choices=['op','transport_fixture'])
    p.add_argument('--directory',type=Path)
    p.add_argument('--output',type=Path)
    p.add_argument('--source',type=Path)
    p.add_argument('--root',type=Path,default=Path.cwd())
    a=p.parse_args()
    if a.command=='request':
        if a.output is None:
            p.error('request requires --output')
        chapters=select_request(a.root,os.environ['GITHUB_EVENT_NAME'],os.environ['GITHUB_SHA'],
                                os.environ.get('CI_BEFORE',''),os.environ.get('REQUEST_SCOPE',''))
        with a.output.open('a') as f:
            f.write('chapters='+json.dumps(chapters,separators=(',',':'))+'\n')
        print(json.dumps({'selected_audits':chapters,'audit_status_awarded':False}))
        return
    if a.kind is None or a.directory is None:
        p.error('pack/verify require --kind and --directory')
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
