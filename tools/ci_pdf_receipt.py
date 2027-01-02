#!/usr/bin/env python3
"""Pilot contract for reuse of exact PDF/AUX bundles, not audit acceptance.

No workflow is authorized to skip a build on this module alone. The origin
metadata must be fetched by the consumer from authenticated GitHub Actions
endpoints, not taken from an artifact. First version permits identical
candidate SHA only; cross-SHA reuse requires reviewed input-closure evidence.
"""
from __future__ import annotations
import hashlib
import json
from pathlib import Path
import re
from am2_ci_cache import digest, path_id, input_path

SHA = re.compile(r'[0-9a-f]{40}')
HASH = re.compile(r'[0-9a-f]{64}')
NAME = re.compile(r'[A-Za-z0-9_][A-Za-z0-9_.-]*')
PRODUCTION_REF = 'refs/heads/biblioteka-matematyczna-iteracja-6'
BAD_LOG = re.compile(
    r'Undefined control sequence|There were undefined references|'
    r'There were multiply-defined labels|LaTeX Warning: (Reference|Citation).*undefined|'
    r'Overfull \\[hv]box|Missing character|destination with the same identifier|'
    r'Label\(s\) may have changed|Rerun to get cross-references right|(?m:^! )'
)

def identity(candidate_sha, recipe, environment, required_inputs, outputs):
    """Recipe includes commands/driver/validation hashes, environment is a
    digest of the *actual* selected toolchain (not an image tag)."""
    if not SHA.fullmatch(candidate_sha) or not HASH.fullmatch(recipe) or not HASH.fullmatch(environment):
        raise ValueError('Unpinned candidate, recipe or runtime')
    required=sorted(set(required_inputs))
    names=sorted(set(outputs))
    if not required or not names or any(not NAME.fullmatch(x) for x in names):
        raise ValueError('Missing input or invalid output contract')
    for p in required:
        if not p.startswith('repo:') or Path(p[5:]).is_absolute() or '..' in Path(p[5:]).parts:
            raise ValueError('Invalid required input')
    stems={x[:-4] for x in names if x.endswith('.pdf')}
    if not stems or any(not {s+'.pdf',s+'.log',s+'.aux'}.issubset(names) for s in stems):
        raise ValueError('Each PDF requires final log and AUX')
    payload={'candidate_sha':candidate_sha,'recipe':recipe,'environment':environment,
             'required_inputs':required,'outputs':names}
    return {**payload,'key':hashlib.sha256(json.dumps(payload,sort_keys=True,separators=(',',':')).encode()).hexdigest()}

def actual_inputs(root, recorders, contract, generated):
    """Union of all pass recorders; exclude only outputs of this bundle.
    Generated auxiliary inputs from other jobs remain mandatory."""
    root=root.resolve()
    if not recorders:
        raise ValueError('Missing recorder files')
    excluded={path_id(root,root/'books/pl'/name) for name in generated}
    if any(not NAME.fullmatch(x) for x in generated):
        raise ValueError('Invalid generated filename')
    result={}
    for recorder in recorders:
        cwd=None
        count=0
        for line in recorder.read_text(encoding='utf-8').splitlines():
            if line.startswith('PWD '):
                cwd=Path(line[4:])
                if not cwd.is_absolute():
                    raise ValueError('Recorder PWD must be absolute')
            elif line.startswith('INPUT '):
                if cwd is None:
                    raise ValueError('Recorder INPUT before PWD')
                ident=path_id(root,cwd/line[6:])
                if ident not in excluded:
                    result[ident]=digest(input_path(root,ident))
                    count+=1
        if not count:
            raise ValueError('Empty recorder')
    if not set(contract['required_inputs']).issubset(result):
        raise ValueError('Required recorder inputs missing')
    return result

def output_hashes(directory, contract):
    # The general cross-run receipt remains strict. The explicitly identified
    # same-run ME/GMT transport preserves its original full-book diagnostics.
    policy=contract.get('log_policy','strict')
    if policy not in {'strict','me_gmt_same_run'}:
        raise ValueError('Unknown log policy')
    if policy=='me_gmt_same_run' and set(contract['outputs'])!={f'{b}.{e}' for b in ('measure_theory','geometric_measure_theory') for e in ('pdf','aux','log','fls')}:
        raise ValueError('ME/GMT policy only for its exact full-book bundle')
    hashes={}
    for name in contract['outputs']:
        p=directory/name
        if p.is_symlink() or not p.is_file() or not p.stat().st_size:
            raise ValueError('Missing, linked or empty output: '+name)
        if name.endswith('.pdf'):
            with p.open('rb') as f:
                if f.read(5)!=b'%PDF-':
                    raise ValueError('Bad PDF header')
        if name.endswith('.log'):
            content=p.read_text(encoding='utf-8',errors='replace')
            if policy=='strict':
                match=BAD_LOG.search(content)
                if match:
                    raise ValueError('Unstable or defective log '+name+': '+match.group(0))
            else:
                for phrase in ('There were undefined references','There were undefined citations','Rerun to get cross-references right'):
                    if phrase in content:
                        raise ValueError('Original ME/GMT log gate failed '+name+': '+phrase)
        if policy=='me_gmt_same_run' and name.endswith('.pdf') and p.stat().st_size<=10000:
            raise ValueError('Original ME/GMT full-book PDF size gate failed: '+name)
        hashes[name]=digest(p)
    return hashes

def make_receipt(root, directory, contract, recorders, generated, origin):
    """Called after the original build and all its checks have succeeded.
    The receipt by itself is not proof of successful origin."""
    if set(generated)&set(contract['required_inputs']):
        raise ValueError('Required source cannot be excluded')
    if not set(contract['outputs']).issubset(generated):
        raise ValueError('Outputs must be identified as generated')
    # Only conventional output suffixes can be excluded from input checks.
    if any(Path(x).suffix not in {'.pdf','.aux','.log','.toc','.out','.fls','.lof','.lot'} for x in generated):
        raise ValueError('Unexpected generated input exemption')
    allowed_stems={Path(x).stem for x in contract['outputs'] if x.endswith('.pdf')}
    if any(Path(x).stem not in allowed_stems for x in generated):
        raise ValueError('Cannot exempt other job AUX')
    return {'schema':1,'identity':contract,'origin':origin,
            'inputs':actual_inputs(root,recorders,contract,generated),
            'outputs':output_hashes(directory,contract)}

def verify_origin(origin, contract, run, job, artifact, *, repository, workflow_id, job_name, artifact_digest):
    """Use independent, authenticated API metadata and computed archive hash.
    Reject artifacts from failed runs, PRs or alternate branches/workflows."""
    if run.get('repository',{}).get('full_name')!=repository or run.get('event')!='push':
        raise ValueError('Untrusted origin repository/event')
    if run.get('head_branch')!=PRODUCTION_REF.removeprefix('refs/heads/') or run.get('conclusion')!='success' or run.get('status')!='completed':
        raise ValueError('Origin not successful production push')
    if run.get('head_sha')!=contract['candidate_sha'] or run.get('workflow_id')!=workflow_id:
        raise ValueError('Origin SHA/workflow mismatch')
    if job.get('run_id')!=run.get('id') or job.get('head_sha')!=run.get('head_sha') or job.get('name')!=job_name or job.get('conclusion')!='success' or job.get('status')!='completed':
        raise ValueError('Origin job mismatch')
    if artifact.get('workflow_run',{}).get('id')!=run.get('id') or artifact.get('expired') is not False:
        raise ValueError('Artifact origin or expiry mismatch')
    if not HASH.fullmatch(artifact_digest) or artifact.get('digest')!='sha256:'+artifact_digest:
        raise ValueError('Artifact archive digest mismatch')
    expected={'run_id':run['id'],'job_id':job['id'],'artifact_name':artifact['name']}
    if origin!=expected:
        raise ValueError('Receipt origin mismatch')

def verify(root, directory, receipt, contract, *, run, job, artifact, repository,
           workflow_id, job_name, artifact_digest):
    """Verify all bytes before returning an explicit reuse plan.
    Caller must independently enforce exact build environment/recipe identity,
    safely extract the authenticated artifact and run consumer-specific checks.
    This function never copies files and never records a PASS."""
    if receipt.get('schema')!=1 or receipt.get('identity')!=contract:
        raise ValueError('Receipt identity mismatch')
    verify_origin(receipt['origin'],contract,run,job,artifact,repository=repository,
                  workflow_id=workflow_id,job_name=job_name,artifact_digest=artifact_digest)
    inputs=receipt['inputs']
    if not set(contract['required_inputs']).issubset(inputs) or not inputs:
        raise ValueError('Incomplete required inputs')
    for identifier,expected in inputs.items():
        if not HASH.fullmatch(expected) or digest(input_path(root,identifier))!=expected:
            raise ValueError('Recorded input changed: '+identifier)
    if output_hashes(directory,contract)!=receipt['outputs']:
        raise ValueError('Output digest mismatch')
    return {'decision':'REUSE_CANDIDATE','key':contract['key'],'origin':receipt['origin'],
            'outputs':receipt['outputs'],'audit_status_awarded':False}
