import unittest
from collections import Counter
from check_math_standards import context_scan, apply_approval, export_context_approvals
from scoped_merge_gate import Snapshot, gate

def snap(refs=(),labels=(),changes=()):
    docs={d:('pl/'+d+'.tex', 'new' if d in changes else 'old')
          for d in ('LIE-01','TR-01','AT-01','AT-02','DA-01')}
    return Snapshot(docs,Counter(refs),Counter(labels))

def ref(src,label,dst=None,status='resolved'):
    return (src,'ref',label,status,dst)

class ScopedGateTests(unittest.TestCase):
    def test_unrelated_old_error_does_not_block(self):
        s=snap([ref('AT-01','x',status='missing')])
        r=gate(s,s,{'LIE-01'})
        self.assertTrue(r['passed'])
        self.assertEqual(len(r['unrelated_existing']),1)
    def test_dependency_old_error_blocks(self):
        s=snap([ref('LIE-01','x','TR-01'),ref('TR-01','y',status='missing')])
        self.assertFalse(gate(s,s,{'LIE-01'})['passed'])
    def test_new_reverse_regression_blocks(self):
        b=snap([ref('DA-01','x','LIE-01')])
        c=snap([ref('DA-01','x',status='missing')],changes=['LIE-01'])
        self.assertFalse(gate(b,c,{'LIE-01'})['passed'])
    def test_retarget_blocks(self):
        b=snap([ref('DA-01','x','LIE-01')])
        c=snap([ref('DA-01','x','TR-01')])
        self.assertFalse(gate(b,c,{'LIE-01'})['passed'])
    def test_unrelated_shared_label_is_not_collision(self):
        s=snap(labels=[('LIE-01','x'),('AT-01','x')])
        self.assertTrue(gate(s,s,{'LIE-01'})['passed'])
    def test_same_script_collision_blocks(self):
        s=snap(labels=[('AT-01','x'),('AT-02','x')])
        self.assertTrue(gate(s,s,{'LIE-01'})['passed'])
        self.assertFalse(gate(s,s,{'AT-01'})['passed'])
    def test_new_collision_outside_requested_blocks(self):
        b=snap(labels=[('AT-01','x')])
        c=snap(labels=[('AT-01','x'),('AT-02','x')])
        self.assertFalse(gate(b,c,{'LIE-01'})['passed'])
    def test_changed_source_is_in_scope(self):
        b=snap([ref('AT-01','x',status='missing')])
        c=snap([ref('AT-01','x',status='missing')],changes=['AT-01'])
        self.assertFalse(gate(b,c,{'LIE-01'})['passed'])
    def test_unknown_scope_fails_closed(self):
        s=snap()
        with self.assertRaises(ValueError): gate(s,s,{'MISSING'})
    def test_local_duplicate_occurrence(self):
        s=snap(labels=[('LIE-01','x'),('LIE-01','x')])
        self.assertFalse(gate(s,s,{'LIE-01'})['passed'])

class ContextEvidenceTests(unittest.TestCase):
    source='Header\n\nFirst.\n\nSecond.\n\nNaturalne włączenie zbioru.\n\nNext.\n\nLast.\n'
    def finding(self,s):
        return context_scan(s,'chapters/pl/test.tex')[0]
    def test_distant_edit_keeps_approval(self):
        b=self.finding(self.source)
        a={b['id']:{'decision':'PASS','reason':'Naturalna inkluzja'}}
        migrated=export_context_approvals([apply_approval(b,a)],a)
        c=self.finding(self.source.replace('First.','Different text.'))
        self.assertNotEqual(b['id'],c['id'])
        self.assertEqual(b['context_id'],c['context_id'])
        self.assertEqual(apply_approval(c,migrated)['status'],'PASS')
        self.assertIn(b['id'],migrated)
    def test_changed_context_loses_approval(self):
        b=self.finding(self.source)
        a={b['context_id']:{'decision':'PASS','reason':'context'}}
        c=self.finding(self.source.replace('Naturalne','Sobolewowskie'))
        self.assertEqual(apply_approval(c,a)['status'],'REVIEW')
    def test_changed_adjacent_paragraph_loses_approval(self):
        b=self.finding(self.source)
        c=self.finding(self.source.replace('Second.','New context.'))
        self.assertNotEqual(b['context_id'],c['context_id'])
    def test_duplicate_context_is_not_reusable(self):
        s='before\n\nwłączenie\n\nafter\n\nbefore\n\nwłączenie\n\nafter\n\n'
        f=context_scan(s,'chapters/pl/test.tex')
        self.assertEqual([x['context_id'] for x in f],[None,None])
    def test_error_has_precedence(self):
        f=self.finding(self.source)
        a={f['id']:{'decision':'ERROR'},f['context_id']:{'decision':'PASS','reason':'old'}}
        self.assertEqual(apply_approval(f,a)['status'],'ERROR')
    def test_no_fabricated_migration(self):
        f=self.finding(self.source)
        self.assertEqual(export_context_approvals([f],{}),{})

if __name__=='__main__':
    unittest.main()
