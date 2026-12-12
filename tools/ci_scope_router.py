#!/usr/bin/env python3
"""Route PR technical checks by actual changes, never by the PR title.
Unknown/shared inputs conservatively require the full scope. Audit-only paths
do not establish audit acceptance; the existing audit contracts still apply.
"""
from __future__ import annotations
import argparse
from collections import Counter
import json
from pathlib import Path
import subprocess
from check_math_standards import context_scan, apply_approval

RTPC_BOOKS = {'mathematical_analysis_i','mathematical_analysis_ii',
              'functional_analysis','measure_theory','extended_differentiation_integration',
              'fractional_calculus','function_space_geometry'}
EVIDENCE_ONLY = {'catalog/math_standards_reviews.json','catalog/audit_registry.json',
                 'catalog/global_detail_audit.json','catalog/example_detail_audit.json',
                 'catalog/global_library_inventory.json','catalog/example_detail_queue.json',
                 'application/data/AUDYT_ROZDZIALOW.csv','AGENTS.md'}

def catalog(root):
    data=json.loads((root/'catalog/books.json').read_text(encoding='utf-8'))
    books={}
    for b in data['books']:
        if b.get('language')!='pl':
            continue
        if b['id'] in books:
            raise ValueError('Duplicate book id: '+b['id'])
        books[b['id']]=b
    return data,books

def book_paths(b):
    return {b['entrypoint'],*b['chapters'],*b.get('supplements',[])}

def route(before,after,changed):
    bdata,bbooks=before
    cdata,cbooks=after
    paths={}
    for books in (bbooks,cbooks):
        for book,b in books.items():
            for path in book_paths(b):
                paths.setdefault(path,set()).add(book)
    selected=set()
    full=False
    for p in changed:
        if p=='catalog/books.json':
            if {k:v for k,v in bdata.items() if k!='books'} != {k:v for k,v in cdata.items() if k!='books'}:
                full=True
            # Non-Polish entries and ordering can affect the shared catalogue.
            if [x for x in bdata['books'] if x.get('language')!='pl'] != [x for x in cdata['books'] if x.get('language')!='pl']:
                full=True
            selected |= {k for k in bbooks.keys()|cbooks.keys() if bbooks.get(k)!=cbooks.get(k)}
        elif p in paths:
            selected |= paths[p]
        elif p in EVIDENCE_ONLY or p.startswith(('audits/','docs/')) or p in {'README.md','CHANGELOG.md'}:
            continue
        else:
            # Aliases, macros, workflows, tests, parser and unregistered sources
            # are not safely scoped by path alone.
            full=True
    if full:
        selected |= bbooks.keys()|cbooks.keys()
    return {'full':full,'books':sorted(selected),'reference_required':bool(selected or full),
            'rtpc_required':full or bool(selected&RTPC_BOOKS),'changed_paths':sorted(changed)}

def git(root,*args):
    return subprocess.check_output(['git','-C',str(root),*args])

def read_findings(root):
    registry=root/'catalog/math_standards_reviews.json'
    if not registry.is_file():
        raise ValueError('Missing terminology registry')
    approvals=json.loads(registry.read_text(encoding='utf-8'))
    findings=[]
    for folder in ('chapters/pl','books/pl'):
        for file in sorted((root/folder).rglob('*.tex')):
            findings.extend(apply_approval(f,approvals) for f in
                            context_scan(file.read_text(encoding='utf-8'),file.relative_to(root).as_posix()))
    return findings

def term_key(f):
    return (f.get('context_id') or f['id'],f['status'])

def terminology(before,after,paths,full=False):
    pending=Counter(term_key(f) for f in before if f['status']!='PASS')
    blocked,unrelated=[],[]
    for f in after:
        if f['status']=='PASS':
            continue
        k=term_key(f)
        old=pending[k]>0
        if old:
            pending[k]-=1
        if full or f['path'] in paths or not old:
            blocked.append(f)
        else:
            unrelated.append(f)
    return {'passed':not blocked,'blocking':blocked,'unrelated_existing':unrelated,
            'global_pending':len(blocked)+len(unrelated),'candidate_findings':len(after)}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--base-root',type=Path,required=True)
    p.add_argument('--candidate-root',type=Path,required=True)
    p.add_argument('--base-sha',required=True)
    p.add_argument('--candidate-sha',required=True)
    p.add_argument('--report',type=Path,required=True)
    p.add_argument('--route-only',action='store_true')
    p.add_argument('--base-db',type=Path)
    p.add_argument('--candidate-db',type=Path)
    a=p.parse_args()
    for root,sha in ((a.base_root,a.base_sha),(a.candidate_root,a.candidate_sha)):
        if git(root,'rev-parse','HEAD').decode().strip()!=sha:
            raise ValueError('Checkout identity mismatch')
    changed=set(git(a.candidate_root,'diff','--name-only','--no-renames','-z',a.base_sha,a.candidate_sha).decode().split('\0'))-{''}
    before,after=catalog(a.base_root),catalog(a.candidate_root)
    report=route(before,after,changed)
    report.update(base_sha=a.base_sha,candidate_sha=a.candidate_sha)
    if a.route_only:
        a.report.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
        return 0
    scoped_paths=set()
    for books in (before[1],after[1]):
        for name in report['books']:
            if name in books:
                scoped_paths |= book_paths(books[name])
    if report['reference_required']:
        from scoped_merge_gate import load_db,gate
        if a.base_db is None or a.candidate_db is None:
            raise ValueError('Reference indices required by route')
        b,c=load_db(a.base_db),load_db(a.candidate_db)
        def canon(path):
            return path if path.startswith('chapters/') else 'chapters/'+path
        ids={d for s in (b,c) for d,(path,_) in s.docs.items() if canon(path) in scoped_paths}
        indexed={canon(path) for s in (b,c) for path,_ in s.docs.values()}
        missing={x for x in scoped_paths if x.startswith('chapters/')}-indexed
        if missing:
            raise ValueError('Catalog scope missing from indices: '+str(sorted(missing)))
        if report['full']:
            ids |= b.docs.keys()|c.docs.keys()
        refs=gate(b,c,ids)
        report['references']=refs
        for s in (b,c):
            for d in refs['reference_scope']:
                if d in s.docs:
                    scoped_paths.add(canon(s.docs[d][0]))
        # Include the entrypoint of each explicitly reached book.
        for books in (before[1],after[1]):
            for book in books.values():
                if scoped_paths & set(book['chapters']+book.get('supplements',[])):
                    scoped_paths.add(book['entrypoint'])
    else:
        report['references']={'required':False,'reason':'No changed reference inputs under conservative routing'}
    report['terminology']=terminology(read_findings(a.base_root),read_findings(a.candidate_root),scoped_paths,report['full'])
    report['passed']=report['terminology']['passed'] and report['references'].get('passed',True)
    report['limitations']=['Explicit references and lexical standards only; required compilation, implicit dependencies, E3/DG-01 and PDF evidence are separate.']
    a.report.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(f"Scoped PR: {'PASS' if report['passed'] else 'FAIL'}, books={len(report['books'])}, full={report['full']}, "
          f"terminology blockers={len(report['terminology']['blocking'])}, "
          f"unrelated existing terminology={len(report['terminology']['unrelated_existing'])}")
    return int(not report['passed'])

if __name__=='__main__':
    raise SystemExit(main())
