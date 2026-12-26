#!/usr/bin/env python3
"""Read-only inventory of workflow triggers. Never run or authorize compilation."""
import argparse
import json
from pathlib import Path
import re
import subprocess

BROAD = ('application/config/ALIASY_PO_SCALENIACH.json',
         'application/config/preambles/**', 'catalog/books.json',
         'application/backend/latex_parser.py', 'application/backend/generator.py',
         'latex/pl/**', 'latex/**', 'shared/pl/**',
         'catalog/iteration_6_chapter_renames.json')
HEAVY = re.compile(r'pdflatex|latexmk|latex-action@|texlive|compile.*pdf', re.I)

def inventory(root):
    result=[]
    for p in sorted((root/'.github/workflows').glob('*.yml')):
        source=p.read_text(encoding='utf-8')
        trigger,sep,jobs=source.partition('\njobs:\n')
        if not sep:
            result.append({'workflow':p.name,'unparsed':True})
            continue
        broad=[x for x in BROAD if x in trigger]
        heavy=[]
        for job in re.split(r'(?=^  [A-Za-z0-9_-]+:\s*$)',jobs,flags=re.M):
            if HEAVY.search(job):
                heavy.append(job.splitlines()[0].strip().rstrip(':'))
        result.append({'workflow':p.name,'broad':broad,'heavy_jobs':heavy,
                       'has_scope_job':bool(re.search(r'^  scope:',jobs,re.M)),
                       'reusable_calls':re.findall(r'^    uses: \./\.github/workflows/(\S+)',jobs,re.M)})
    return result

def git(root,*args):
    return subprocess.check_output(['git','-C',str(root),*args],text=True)

def archive_probe(root, sha, changed):
    # Textual probe, not proof of no dynamic dependencies. Keep unknown until
    # a reviewed ownership/consumer contract is installed.
    candidate=[p for p in changed if p.startswith(('archive/','ap14-migration-preview/'))]
    rows=[]
    for p in candidate:
        parent=str(Path(p).parent)
        cmd=['git','-C',str(root),'grep','-I','-l','-F','-e',parent,'-e',p,sha,'--',
             'books','chapters','latex','shared','application','tools','.github','catalog']
        r=subprocess.run(cmd,capture_output=True,text=True)
        if r.returncode not in (0,1):
            raise RuntimeError(r.stderr)
        rows.append({'path':p,'literal_consumers':r.stdout.splitlines()})
    return rows

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--root',type=Path,default=Path('.'))
    p.add_argument('--report',type=Path,required=True)
    p.add_argument('--base')
    p.add_argument('--candidate')
    a=p.parse_args()
    data={'workflows':inventory(a.root)}
    if a.base and a.candidate:
        changed=git(a.root,'diff','--name-only','--no-renames','-z',a.base,a.candidate).split('\0')
        data['archive_probe']={sha:archive_probe(a.root,sha,changed) for sha in (a.base,a.candidate)}
    a.report.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
    print('Workflows:',len(data['workflows']))
    for row in data['workflows']:
        if row.get('broad') and row.get('heavy_jobs'):
            print(row['workflow'], ','.join(row['broad']), 'jobs='+','.join(row['heavy_jobs']),
                  'scope='+str(row['has_scope_job']))
    for sha, rows in data.get('archive_probe',{}).items():
        print('ARCHIVE',sha, json.dumps(rows,ensure_ascii=False))

if __name__=='__main__':
    main()
