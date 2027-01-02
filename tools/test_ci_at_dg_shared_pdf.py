#!/usr/bin/env python3
import tempfile
from pathlib import Path
import re
import unittest
import ci_at_dg_shared_pdf as p

class PairTests(unittest.TestCase):
    def test_scope_and_groups(self):
        rows=p.scope('ALL')
        self.assertEqual(len(rows),7)
        self.assertEqual(sum(r['kind']=='dg10' for r in rows),3)
        self.assertEqual(sum(r['kind']=='dgfull' for r in rows),4)
        self.assertEqual(p.scope('homotopy-homology')[0]['kind'],'dg10')
        for bad in ('','unknown','ALL,homotopy-homology','homotopy-homology,homotopy-homology'):
            with self.assertRaises(ValueError): p.scope(bad)
    def test_distinct_bundles(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d); source=root/'source'; source.mkdir()
            ident={'kind':'dg10','candidate_sha':'a'*40,'run_id':'1','attempt':'1'}
            for n in p.names('dg10'):
                (source/n).write_bytes(b'%PDF-fixture' if n.endswith('.pdf') else b'fixture')
            bundle=root/'bundle'
            p.pack(source,bundle,ident)
            self.assertEqual(p.verify(bundle,ident)['decision'],'VERIFIED_SAME_RUN_HANDOFF')
            with self.assertRaises(ValueError): p.verify(bundle,{**ident,'kind':'dgfull'})
            (bundle/p.names('dg10')[1]).write_text('tampered')
            with self.assertRaises(ValueError): p.verify(bundle,ident)
    def test_original_recipes_identical_and_preserved(self):
        root=Path(__file__).resolve().parents[1]
        grouped=(root/p.WORKFLOW).read_text()
        self.assertEqual(grouped.count('pdflatex -recorder -interaction'),9)
        self.assertIn('if: needs.request.outputs.dg10',grouped)
        self.assertIn('if: needs.request.outputs.dgfull',grouped)
        self.assertNotIn('statuses: write',grouped)
        def steps(s): return re.split(r'(?=^      - (?:name:|uses:))',s,flags=re.M)[1:]
        def clean(s):
            return re.sub(r"^        if: contains\(fromJSON\(needs.scope.outputs.books\), 'algebraic_topology'\)\n",'',s,flags=re.M).replace('pdflatex -recorder ','pdflatex ')
        builds={}
        for name,row in p.AUDITS.items():
            s=(root/f'.github/workflows/paired-at-dg-{name}-audit.yml').read_text()
            at,dg=re.split(r'\n  compile-DG-[^\n]+:\n',s.split('\n  compile-reviewed-pair-with-prerequisite-chapters:\n')[1])
            A,D=steps(at),steps(dg)
            self.assertIn(row['test'],at)
            an=re.search(r'cp algebraic_topology\.tex (\S+)\.tex',A[4])[1]
            dn=re.search(r'-jobname=(audit_dg_\w+)',dg) or re.search(r'(?:sed .* > |cat >> )(audit_dg_\w+)\.tex',dg)
            log=re.search(r'> (dg_\w+)_pass1\.log',dg)[1]
            for k,body in [('at',clean(A[5]).replace(an,p.JOBS['at'][0])),
                           (row['kind'],D[-2].replace(dn[1],p.JOBS[row['kind']][0]).replace(log,p.JOBS[row['kind']][1]))]:
                if k in builds: self.assertEqual(body,builds[k],name)
                builds[k]=body
                self.assertIn(body.replace('pdflatex -interaction','pdflatex -recorder -interaction').strip(),grouped)
            if row['kind']=='dg10':
                body=D[3].replace(dn[1],p.JOBS['dg10'][0])
                self.assertIn(body.strip(),grouped)
if __name__=='__main__':
    unittest.main()
