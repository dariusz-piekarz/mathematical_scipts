#!/usr/bin/env python3
"""Scoped technical reference gate. Does not confer mathematical/PDF acceptance.
Compare two independently built canonical SQLite indices from pinned revisions.
Existing defects outside the impact scope remain visible; newly caused defects
anywhere block. The caller must separately validate implicit/compilation inputs.
"""
from __future__ import annotations
import argparse
from collections import Counter, defaultdict
from contextlib import closing
from dataclasses import dataclass
import json
from pathlib import Path
import sqlite3

OK = {'resolved', 'external_resolved', 'alias_resolved', 'included_resolved'}

@dataclass
class Snapshot:
    docs: dict  # document -> (canonical path, content hash)
    refs: Counter  # (source, command, label, status, target document) -> count
    labels: Counter  # (document, label) -> count

def load_db(path):
    if not path.is_file():
        raise FileNotFoundError(path)
    with closing(sqlite3.connect(path.resolve().as_uri()+'?mode=ro', uri=True)) as db:
        if db.execute('PRAGMA quick_check').fetchall() != [('ok',)]:
            raise ValueError(f'Corrupt index: {path}')
        docs = {d:(p,h) for d,p,h in db.execute('SELECT id,path,sha256 FROM documents')}
        refs = Counter(db.execute('SELECT source_document,command,target_label,status,target_document FROM references_tex'))
        labels = Counter(db.execute('SELECT document_id,name FROM label_occurrences'))
    if not docs:
        raise ValueError('Empty index')
    return Snapshot(docs, refs, labels)

def defects(s):
    out = Counter()
    for (doc, cmd, label, status, target), n in s.refs.items():
        if status not in OK or not target or target not in s.docs:
            out[('reference', doc, cmd, label, status, target or '')] += n
    by_family = defaultdict(Counter)
    for (doc, label), n in s.labels.items():
        by_family[(doc.split('-',1)[0], label)][doc] += n
    for (family,label), owners in by_family.items():
        if sum(owners.values()) > 1:
            # One namespace, including repeated occurrences within a document.
            out[('collision',family,label,tuple(sorted(owners.items())))] = 1
    return out

def affected_docs(key):
    if key[0]=='reference':
        return {key[1],key[5]} - {''}
    return {doc for doc,_ in key[3]}

def gate(base, candidate, requested):
    if not requested:
        raise ValueError('No explicitly requested documents')
    unknown = set(requested) - (base.docs.keys() | candidate.docs.keys())
    if unknown:
        raise ValueError(f'Unknown requested documents: {sorted(unknown)}')
    # Never trust a caller to omit changed sources.
    changed = {d for d in base.docs.keys() | candidate.docs.keys()
               if base.docs.get(d) != candidate.docs.get(d)}
    scope = set(requested) | changed
    edges = defaultdict(set)
    for s in (base,candidate):
        for (src,cmd,label,status,dst),n in s.refs.items():
            if status in OK and dst:
                edges[src].add(dst)
    # Conservative closure over actual resolved references, in both revisions.
    # Typed thematic-vs-proof distinction may narrow it only with evidence.
    todo = list(scope)
    while todo:
        for dep in edges[todo.pop()] - scope:
            scope.add(dep)
            todo.append(dep)
    before, after = defects(base), defects(candidate)
    blocking, unrelated = [], []
    for key,n in sorted(after.items(), key=lambda p:repr(p[0])):
        delta = max(0,n-before[key])
        row = {'finding':key,'count':n,'new_count':delta}
        if affected_docs(key) & scope or delta:
            blocking.append(row)
        else:
            unrelated.append(row)
    # Detect retargeting even when both refs are reported resolved, including
    # incoming references from an unchanged unrelated source.
    old, new = defaultdict(Counter), defaultdict(Counter)
    for s, dest in ((base,old),(candidate,new)):
        for (src,cmd,label,status,dst),n in s.refs.items():
            if status in OK and dst:
                dest[(src,cmd,label)][dst] += n
    for key in old.keys() & new.keys():
        # A previously unique target that disappears, or an introduced second
        # destination for the same key, requires explicit review.
        if set(old[key]) != set(new[key]):
            blocking.append({'finding':('retargeted',*key),
                             'before':dict(old[key]),'after':dict(new[key])})
    return {'passed':not blocking,'requested':sorted(requested),
            'changed_documents':sorted(changed),'reference_scope':sorted(scope),
            'blocking':blocking,'unrelated_existing':unrelated,
            'limitations':['Only explicit indexed references and same-script label namespaces.',
                           'Compilation, implicit dependencies, target-content validity and PDF require separate evidence.']}

def book_documents(root, book, snapshots):
    data=json.loads((root/'catalog/books.json').read_text(encoding='utf-8'))
    entries=[b for b in data['books'] if b['id']==book and b.get('language')=='pl']
    if len(entries)!=1:
        raise ValueError(f'Unknown or ambiguous book: {book}')
    paths=set(entries[0]['chapters']+entries[0].get('supplements',[]))
    path_to_doc={}
    for s in snapshots:
        for doc,(path,_) in s.docs.items():
            full=path if path.startswith('chapters/') else 'chapters/'+path
            if full in paths:
                if full in path_to_doc and path_to_doc[full]!=doc:
                    raise ValueError(f'Inconsistent document identity: {full}')
                path_to_doc[full]=doc
    if paths-path_to_doc.keys():
        raise ValueError(f'Missing catalog documents: {sorted(paths-path_to_doc.keys())}')
    return set(path_to_doc.values())

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--base-db',type=Path,required=True)
    p.add_argument('--candidate-db',type=Path,required=True)
    p.add_argument('--root',type=Path,default=Path('.'))
    p.add_argument('--book',action='append',default=[])
    p.add_argument('--dependency',action='append',default=[])
    p.add_argument('--report',type=Path,required=True)
    a=p.parse_args()
    base,candidate=load_db(a.base_db),load_db(a.candidate_db)
    requested=set(a.dependency)
    for book in a.book:
        requested |= book_documents(a.root,book,[base,candidate])
    report=gate(base,candidate,requested)
    a.report.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(f"Scoped reference gate: {'PASS' if report['passed'] else 'FAIL'}, "
          f"{len(report['blocking'])} blocking, {len(report['unrelated_existing'])} unrelated existing")
    return int(not report['passed'])

if __name__=='__main__':
    raise SystemExit(main())
