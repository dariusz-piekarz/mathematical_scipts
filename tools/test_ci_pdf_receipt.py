#!/usr/bin/env python3
import copy
from pathlib import Path
import tempfile
import unittest
import ci_pdf_receipt as r

class ReceiptTests(unittest.TestCase):
    def setUp(self):
        tmp=tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root=Path(tmp.name).resolve()
        b=self.root/'books/pl'
        b.mkdir(parents=True)
        self.master=b/'sample.tex'
        self.master.write_text('master')
        self.aux=b/'external.aux'
        self.aux.write_text('external labels')
        self.rec=b/'sample.fls'
        self.rec.write_text(f'PWD {b}\nINPUT {self.master}\nINPUT {self.aux}\nINPUT sample.aux\n')
        self.directory=self.root/'bundle'
        self.directory.mkdir()
        self.outputs=['sample.pdf','sample.aux','sample.log']
        for n,t in zip(self.outputs,[b'%PDF-1.5\n',b'aux',b'clean']):
            (self.directory/n).write_bytes(t)
        self.contract=r.identity('a'*40,'b'*64,'c'*64,
                                 ['repo:books/pl/sample.tex','repo:books/pl/external.aux'],self.outputs)
        self.origin={'run_id':1,'job_id':2,'artifact_name':'sample-bundle'}
        self.receipt=r.make_receipt(self.root,self.directory,self.contract,[self.rec],self.outputs,self.origin)
        self.meta={'repository':'owner/repo','workflow_id':3,'job_name':'pdf','artifact_digest':'d'*64,
                   'run':{'id':1,'workflow_id':3,'head_sha':'a'*40,'head_branch':r.PRODUCTION_REF.split('/')[-1],
                          'event':'push','status':'completed','conclusion':'success','repository':{'full_name':'owner/repo'}},
                   'job':{'id':2,'run_id':1,'head_sha':'a'*40,'name':'pdf','status':'completed','conclusion':'success'},
                   'artifact':{'name':'sample-bundle','workflow_run':{'id':1},'expired':False,'digest':'sha256:'+'d'*64}}
    def verify(self,receipt=None,contract=None,meta=None):
        return r.verify(self.root,self.directory,receipt or self.receipt,contract or self.contract,**(meta or self.meta))
    def test_exact_reuse_is_not_pass(self):
        result=self.verify()
        self.assertEqual(result['decision'],'REUSE_CANDIDATE')
        self.assertFalse(result['audit_status_awarded'])
    def test_changed_aux_or_extra_recorded_file(self):
        self.aux.write_text('changed')
        with self.assertRaises(ValueError): self.verify()
    def test_changed_pdf_and_bad_log(self):
        p=self.directory/'sample.pdf'
        p.write_bytes(b'%PDF-other')
        with self.assertRaises(ValueError): self.verify()
        (self.directory/'sample.log').write_text('Overfull \\hbox')
        with self.assertRaises(ValueError): self.verify()
    def test_changed_sha_recipe_or_environment(self):
        for args in [('e'*40,'b'*64,'c'*64),('a'*40,'e'*64,'c'*64),('a'*40,'b'*64,'e'*64)]:
            c=r.identity(*args,self.contract['required_inputs'],self.outputs)
            with self.assertRaises(ValueError): self.verify(contract=c)
    def test_untrusted_or_failed_origin(self):
        for key,field,value in [('run','conclusion','failure'),('run','event','pull_request'),
                                ('run','head_branch','other'),('job','run_id',99),
                                ('job','conclusion','failure'),('artifact','expired',True),
                                ('artifact','digest','sha256:'+'e'*64)]:
            m=copy.deepcopy(self.meta)
            m[key][field]=value
            with self.assertRaises(ValueError): self.verify(meta=m)
    def test_no_external_aux_exemption(self):
        with self.assertRaises(ValueError):
            r.make_receipt(self.root,self.directory,self.contract,[self.rec],self.outputs+['external.aux'],self.origin)
    def test_missing_recorder_and_missing_source(self):
        with self.assertRaises(ValueError):
            r.make_receipt(self.root,self.directory,self.contract,[],self.outputs,self.origin)
        self.rec.write_text(f'PWD {self.root}\nINPUT {self.aux}\n')
        with self.assertRaises(ValueError):
            r.make_receipt(self.root,self.directory,self.contract,[self.rec],self.outputs,self.origin)
    def test_missing_required_input_or_output(self):
        receipt=copy.deepcopy(self.receipt)
        del receipt['inputs']['repo:books/pl/external.aux']
        with self.assertRaises(ValueError): self.verify(receipt=receipt)
        (self.directory/'sample.aux').unlink()
        with self.assertRaises(ValueError): self.verify()

if __name__=='__main__':
    unittest.main()
