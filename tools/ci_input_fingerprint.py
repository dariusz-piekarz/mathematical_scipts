#!/usr/bin/env python3
"""Fingerprint declared Git inputs; this is identity evidence, never a PASS.

Exact paths and directory prefixes must be supplied by a reviewed scope
manifest. A caller must separately prove that the declared inputs are complete
and bind actual CI run/artifact evidence to this fingerprint.
"""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess

def git(root,*args):
    return subprocess.check_output(['git','-C',str(root),*args])

def read_tree(root,revision):
    sha=git(root,'rev-parse','--verify',revision+'^{commit}').decode().strip()
    entries={}
    for raw in git(root,'ls-tree','-r','-z',sha).split(b'\0'):
        if not raw:
            continue
        meta,path=raw.split(b'\t',1)
        mode,kind,oid=meta.decode('ascii').split()
        entries[path.decode('utf-8')]=(mode,kind,oid)
    return sha,entries

def fingerprint(entries,inputs,prefixes,validators,environment):
    if not validators or not environment.strip() or not (inputs or prefixes):
        raise ValueError('Require source inputs, validator paths and toolchain identity')
    selected=set(inputs)|set(validators)
    for prefix in prefixes:
        matches={p for p in entries if p.startswith(prefix.rstrip('/')+'/')}
        if not matches:
            raise ValueError(f'Empty input prefix: {prefix}')
        selected |= matches
    missing=selected-entries.keys()
    if missing:
        raise ValueError(f'Missing inputs: {sorted(missing)}')
    if any(entries[p][1]!='blob' for p in selected):
        raise ValueError('Non-blob input requires explicit handling')
    payload={'schema':1,'environment':environment,
             'validators':sorted(set(validators)),
             'inputs':{p:list(entries[p]) for p in sorted(selected)}}
    digest=hashlib.sha256(json.dumps(payload,sort_keys=True,separators=(',',':'),
                                     ensure_ascii=False).encode()).hexdigest()
    return {**payload,'fingerprint':digest,'coverage':'declared inputs only'}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--root',type=Path,default=Path('.'))
    p.add_argument('--revision',required=True)
    p.add_argument('--input',action='append',default=[])
    p.add_argument('--prefix',action='append',default=[])
    p.add_argument('--validator',action='append',default=[])
    p.add_argument('--environment',required=True)
    a=p.parse_args()
    sha,entries=read_tree(a.root,a.revision)
    report=fingerprint(entries,a.input,a.prefix,a.validator,a.environment)
    print(json.dumps({'revision':sha,**report},ensure_ascii=False,indent=2))

if __name__=='__main__':
    main()
