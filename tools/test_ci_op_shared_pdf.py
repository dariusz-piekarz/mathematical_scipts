#!/usr/bin/env python3
import copy
import json
import subprocess
from pathlib import Path
import tempfile
import unittest
import ci_op_shared_pdf as p

class SameRunTests(unittest.TestCase):
    def setUp(self):
        d=tempfile.TemporaryDirectory()
        self.addCleanup(d.cleanup)
        self.root=Path(d.name)
        self.src=self.root/'producer'
        self.src.mkdir()
        self.bundle=self.root/'bundle'
        self.ident={'schema':1,'kind':'op','candidate_sha':'a'*40,
                    'run_id':'123','attempt':'1','recipe_sha256':'b'*64}
        for name in p.OUTPUTS:
            (self.src/name).write_bytes(b'%PDF-fixture' if name.endswith('.pdf') else b'fixture')
        p.pack(self.src,self.bundle,self.ident)
    def test_exact(self):
        self.assertEqual(p.verify(self.bundle,self.ident)['decision'],'VERIFIED_SAME_RUN_HANDOFF')
    def test_identity_change(self):
        for k,v in [('candidate_sha','c'*40),('run_id','456'),('attempt','2'),
                    ('kind','transport_fixture'),('recipe_sha256','d'*64)]:
            i=copy.deepcopy(self.ident);i[k]=v
            with self.assertRaises(ValueError): p.verify(self.bundle,i)
    def test_tampered_aux(self):
        (self.bundle/'operator_theory.aux').write_text('tamper')
        with self.assertRaises(ValueError): p.verify(self.bundle,self.ident)
    def test_extra_member(self):
        (self.bundle/'unexpected').touch()
        with self.assertRaises(ValueError): p.verify(self.bundle,self.ident)
    def test_selected_audits_only(self):
        self.assertEqual(p.request_scope('ALL'),[29,30,31,32,33])
        self.assertEqual(p.request_scope('AF33,AF29'),[29,33])
        for bad in ('','AF28','AF29,AF29','AF29,','ALL,AF30','AF29-33','AF29, AF30'):
            with self.assertRaises(ValueError):
                p.request_scope(bad)
    def test_exact_grouped_marker_and_ordinary_push_rejection(self):
        root=self.root/'repo'
        root.mkdir()
        def git(*args):
            return subprocess.check_output(['git','-C',str(root),*args],text=True).strip()
        git('init','-q')
        git('config','user.name','CI fixture')
        git('config','user.email','ci@example.invalid')
        (root/'source.tex').write_text('source')
        git('add','-A')
        git('commit','-qm','base')
        base=git('rev-parse','HEAD')
        marker=root/'.github/ci-requests/ci-op-shared-pdf.json'
        marker.parent.mkdir(parents=True)
        marker.write_text(json.dumps({'workflow':'ci-op-shared-pdf','reviewed_sha':base,
                                     'scope':'AF29,AF33','reason':'grouped technical acceptance'}))
        git('add','-A')
        git('commit','-qm','request')
        head=git('rev-parse','HEAD')
        self.assertEqual(p.select_request(root,'push',head,base,'ALL'),[29,33])
        self.assertEqual(p.select_request(root,'workflow_dispatch',head,'','AF30'),[30])
        (root/'source.tex').write_text('changed')
        git('add','-A')
        git('commit','-qm','ordinary')
        later=git('rev-parse','HEAD')
        with self.assertRaises(ValueError):
            p.select_request(root,'push',later,head,'ALL')
        with self.assertRaises(ValueError):
            p.select_request(root,'push',later,base,'ALL')
    def test_workflow_contract(self):
        root=Path(__file__).resolve().parents[1]
        s=(root/p.WORKFLOW).read_text()
        self.assertEqual(s.count('uses: xu-cheng/latex-action@v3'),1)
        self.assertIn('needs: [request, producer]',s)
        self.assertIn('needs: request',s)
        self.assertIn("'.github/ci-requests/ci-op-shared-pdf.json'",s)
        self.assertIn('merge-multiple: true',s)
        transport=(root/'.github/workflows/ci-scope-contract.yml').read_text()
        self.assertIn('merge-multiple: true',transport)
        self.assertIn('artifact-ids: ${{ needs.producer.outputs.artifact_id }}'.replace('\\',''),s)
        self.assertIn('chapter: ${{ fromJSON(needs.request.outputs.chapters) }}',s)
        for n in range(29,34):
            old=(root/f'.github/workflows/functional-analysis-ch{n}.yml').read_text()
            for line in old.splitlines():
                line=line.strip()
                if line.startswith('run: python3') and 'validate_ci_request' not in line:
                    cmd=line.removeprefix('run: ')
                    if f'test_functional_analysis_ch{n}.py' in cmd:
                        self.assertIn('test_functional_analysis_ch"$CHAPTER".py',s)
                    else:
                        self.assertIn(cmd,s)
            self.assertIn('args: -pdf -interaction=nonstopmode -halt-on-error -file-line-error',old)
        self.assertIn('tests.test_latex_parser.ParserTests.test_operator_theory_thirteenth_chapter_references',s)
if __name__=='__main__':
    unittest.main()
