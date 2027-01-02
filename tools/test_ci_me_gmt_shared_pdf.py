#!/usr/bin/env python3
import tempfile
from pathlib import Path
import unittest
from ci_op_shared_pdf import pack
from ci_me_gmt_shared_pdf import scope,restore,CONTRACT,OUTPUTS,WORKFLOW

class GMTTests(unittest.TestCase):
    def test_scope(self):
        self.assertEqual(scope('ALL'),list(range(24,31)))
        self.assertEqual(scope('GMT07,GMT01'),[24,30])
        for bad in ('','GMT00','GMT08','GMT01,GMT01','ALL,GMT01','GMT1'):
            with self.assertRaises(ValueError): scope(bad)
    def test_exact_restore_and_no_overwrite(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d); source=root/'source'; source.mkdir()
            target=root/'target'; target.mkdir()
            ident={'kind':'me_gmt','candidate_sha':'a'*40,'run_id':'1','attempt':'1'}
            for n in OUTPUTS:
                (source/n).write_bytes(b'%PDF-fixture'+b'x'*10000 if n.endswith('.pdf') else b'fixture')
            bundle=root/'bundle'
            pack(source,bundle,ident,CONTRACT)
            self.assertEqual(restore(bundle,target,ident)['decision'],'VERIFIED_SAME_RUN_HANDOFF')
            with self.assertRaises(ValueError): restore(bundle,target,ident)
            for n in OUTPUTS: (target/n).unlink()
            (bundle/'measure_theory.aux').write_text('tampered')
            with self.assertRaises(ValueError): restore(bundle,target,ident)
            self.assertFalse(list(target.iterdir()))
    def test_policy_preserves_original_gate_without_cross_run_exemption(self):
        from ci_pdf_receipt import output_hashes
        with tempfile.TemporaryDirectory() as d:
            root=Path(d)
            for n in OUTPUTS:
                (root/n).write_bytes(b'%PDF-fixture'+b'x'*10000 if n.endswith('.pdf') else b'fixture')
            log=root/'measure_theory.log'
            log.write_text('destination with the same identifier (name{page.i})')
            self.assertEqual(len(output_hashes(root,CONTRACT)),8)
            with self.assertRaises(ValueError):
                output_hashes(root,{'outputs':OUTPUTS})
            for phrase in ('There were undefined references','There were undefined citations','Rerun to get cross-references right'):
                log.write_text(phrase)
                with self.assertRaises(ValueError):
                    output_hashes(root,CONTRACT)
            with self.assertRaises(ValueError):
                output_hashes(root,{'outputs':['sample.log'],'log_policy':'me_gmt_same_run'})
    def test_original_recipes_preserved(self):
        root=Path(__file__).resolve().parents[1]
        s=(root/WORKFLOW).read_text()
        for book in ('measure_theory','geometric_measure_theory'):
            self.assertEqual(s.count('latexmk -recorder -pdf -interaction=nonstopmode -halt-on-error -file-line-error '+book+'.tex'),1)
        self.assertIn('merge-multiple: true',s)
        self.assertIn('needs: [request, producer]',s)
        self.assertNotIn('statuses: write',s)
        for i in range(24,31):
            old=(root/f'.github/workflows/measure-theory-ch{i}.yml').read_text()
            pdf=old.split('\n  pdf:\n')[1].split('\n  report-statuses:')[0]
            start=pdf.index('      - name: Generate isolated GMT')
            end=pdf.index('      - uses: actions/upload-artifact@v4',start)
            body=pdf[start:end]
            # Each original chapter generation, isolated compilation, page
            # limit and preview script remains byte-identical.
            for line in body.splitlines():
                if line.strip():
                    self.assertIn(line,s)
            self.assertIn(f'        if: matrix.chapter == {i}\n',s)
            self.assertIn(f'        if: always() && matrix.chapter == {i}\n',s)
        self.assertIn("test_measure_theory_migrated_ch30.py",s)
        self.assertIn("test_measure_theory_book_integrity.py",s)
if __name__=='__main__':
    unittest.main()
