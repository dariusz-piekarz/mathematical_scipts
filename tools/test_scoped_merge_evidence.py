import unittest
from collections import Counter
from check_math_standards import context_scan, apply_approval, export_context_approvals
from scoped_merge_gate import Snapshot, gate
from ci_input_fingerprint import fingerprint
from ci_scope_router import route, terminology, catalog_scope, require_index_coverage, rtpc_execution_body
from pathlib import Path
from tempfile import TemporaryDirectory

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

class FingerprintTests(unittest.TestCase):
    def setUp(self):
        self.tree={'chapters/lie/a.tex':('100644','blob','a'),
                   'chapters/at/b.tex':('100644','blob','b'),
                   'tools/check.py':('100644','blob','c')}
    def fp(self,tree,env='python3.13'):
        return fingerprint(tree,[],['chapters/lie'],['tools/check.py'],env)['fingerprint']
    def test_unrelated_tree_change_keeps_evidence(self):
        self.assertEqual(self.fp(self.tree),self.fp({**self.tree,'chapters/at/b.tex':('100644','blob','new')}))
    def test_source_change_invalidates(self):
        self.assertNotEqual(self.fp(self.tree),self.fp({**self.tree,'chapters/lie/a.tex':('100644','blob','new')}))
    def test_validator_change_invalidates(self):
        self.assertNotEqual(self.fp(self.tree),self.fp({**self.tree,'tools/check.py':('100644','blob','new')}))
    def test_environment_change_invalidates(self):
        self.assertNotEqual(self.fp(self.tree),self.fp(self.tree,'python3.14'))
    def test_missing_dependency_fails_closed(self):
        with self.assertRaises(ValueError):
            fingerprint(self.tree,['missing.tex'],[],['tools/check.py'],'python3.13')
    def test_added_file_in_scope_invalidates(self):
        self.assertNotEqual(self.fp(self.tree),self.fp({**self.tree,'chapters/lie/new.tex':('100644','blob','new')}))

class RoutingTests(unittest.TestCase):
    def cat(self,extra=False):
        books={'lie_algebras':{'id':'lie_algebras','language':'pl','entrypoint':'books/pl/lie.tex','chapters':['chapters/pl/lie/a.tex']},
               'functional_analysis':{'id':'functional_analysis','language':'pl','entrypoint':'books/pl/fa.tex','chapters':['chapters/pl/fa/a.tex']}}
        if extra:
            books['lie_algebras']['chapters'].append('chapters/pl/lie/b.tex')
        return {'schema_version':1,'books':list(books.values())},books
    def test_unrelated_catalog_change_does_not_run_rtpc(self):
        r=route(self.cat(),self.cat(True),{'catalog/books.json'})
        self.assertEqual(r['books'],['lie_algebras'])
        self.assertFalse(r['rtpc_required'])
    def test_rtpc_source_runs_rtpc(self):
        self.assertTrue(route(self.cat(),self.cat(),{'chapters/pl/fa/a.tex'})['rtpc_required'])
    def test_shared_or_unknown_is_full(self):
        for p in ('application/config/ALIASY_PO_SCALENIACH.json','latex/pl/shared.sty','chapters/pl/unknown.tex'):
            r=route(self.cat(),self.cat(),{p})
            self.assertTrue(r['full'])
            self.assertTrue(r['rtpc_required'])
    def test_report_only_does_not_reindex(self):
        self.assertFalse(route(self.cat(),self.cat(),{'audits/lie/report.md','catalog/audit_registry.json'})['reference_required'])
    def test_old_unrelated_terminology_is_not_blocking(self):
        f={'id':'a','context_id':'ctx','status':'REVIEW','path':'AT.tex'}
        r=terminology([f],[f],{'LIE.tex'})
        self.assertTrue(r['passed'])
        self.assertEqual(len(r['unrelated_existing']),1)
    def test_new_unrelated_terminology_blocks(self):
        f={'id':'a','context_id':'ctx','status':'REVIEW','path':'AT.tex'}
        self.assertFalse(terminology([], [f],{'LIE.tex'})['passed'])
    def test_old_local_terminology_blocks(self):
        f={'id':'a','context_id':'ctx','status':'REVIEW','path':'LIE.tex'}
        self.assertFalse(terminology([f],[f],{'LIE.tex'})['passed'])
    def test_approval_regression_blocks(self):
        f={'id':'a','context_id':'ctx','status':'PASS','path':'AT.tex'}
        self.assertFalse(terminology([f],[{**f,'status':'REVIEW'}],{'LIE.tex'})['passed'])
    def test_shared_change_does_not_exempt_old_findings(self):
        f={'id':'a','context_id':'ctx','status':'REVIEW','path':'AT.tex'}
        self.assertFalse(terminology([f],[f],set(),True)['passed'])

class ActualScopeTests(unittest.TestCase):
    def cat(self):
        names=('lie_algebras','functional_analysis','linear_algebra','category_theory',
               'abstract_algebra','commutative_algebra','representation_theory','galois_theory','differential_algebra')
        books={n:{'id':n,'language':'pl','entrypoint':f'books/pl/{n}.tex',
                  'chapters':[f'chapters/pl/{n}/01.tex']} for n in names}
        return {'schema_version':1,'books':list(books.values())},books
    def test_lie_manifest_draft_and_preamble_are_not_rtpc(self):
        c=self.cat()
        paths={'catalog/lie_algebras_manifest.json','drafts/pl/lie_algebras/24.tex',
               'application/config/preambles/LIE.tex','tools/test_ci_routing.py'}
        r=route(c,c,paths)
        self.assertEqual(r['books'],['lie_algebras'])
        self.assertFalse(r['rtpc_required'])
    def test_algebra_workflow_routes_actual_books(self):
        c=self.cat()
        r=route(c,c,{'.github/workflows/aa-tg-validation.yml'})
        self.assertIn('lie_algebras',r['books'])
        self.assertIn('linear_algebra',r['books'])
        self.assertIn('commutative_algebra',r['books'])
        self.assertFalse(r['rtpc_required'])
    def test_ap_preamble_routes_ap_only(self):
        c=self.cat()
        r=route(c,c,{'application/config/preambles/AP.tex'})
        self.assertEqual(r['books'],['commutative_algebra'])
        self.assertFalse(r['rtpc_required'])
        self.assertFalse(r['full'])
    def test_rtpc_preamble_is_not_exempt(self):
        c=self.cat()
        self.assertTrue(route(c,c,{'application/config/preambles/FA.tex'})['rtpc_required'])
    def test_catalog_reorder_is_shared(self):
        c=self.cat()
        books=dict(reversed(list(c[1].items())))
        d={'schema_version':1,'books':list(books.values())},books
        self.assertTrue(route(c,d,{'catalog/books.json'})['full'])
    def test_supplements_are_not_required_index_documents(self):
        with TemporaryDirectory() as d:
            root=Path(d)
            ch='chapters/pl/me/01.tex'
            sup='chapters/pl/me/supplements/index.tex'
            for path in (ch,sup):
                p=root/path
                p.parent.mkdir(parents=True,exist_ok=True)
                p.write_text('fixture')
            books={'me':{'chapters':[ch],'supplements':[sup]}}
            chapters,supplements=catalog_scope(books,{'me'},root)
            require_index_coverage(chapters,{ch})
            self.assertEqual(supplements,{sup})
            with self.assertRaises(ValueError):
                require_index_coverage(chapters,set())
            (root/sup).unlink()
            with self.assertRaises(ValueError):
                catalog_scope(books,{'me'},root)

class IndependentCompileScopeTests(unittest.TestCase):
    def cat(self):
        names=('lie_algebras','functional_analysis')
        books={n:{'id':n,'language':'pl','entrypoint':f'books/pl/{n}.tex',
                  'chapters':[f'chapters/pl/{n}/01.tex']} for n in names}
        return {'schema_version':1,'books':list(books.values())},books
    def test_reference_infrastructure_does_not_repeat_unrelated_compile(self):
        c=self.cat()
        r=route(c,c,{'tools/ci_scope_router.py','tools/check_math_standards.py'})
        self.assertTrue(r['full'])
        self.assertFalse(r['rtpc_required'])
    def test_shared_compile_input_still_runs(self):
        c=self.cat()
        r=route(c,c,{'tools/ci_scope_router.py','shared/pl/macros.tex'})
        self.assertTrue(r['rtpc_required'])
    def test_exact_scope_wrapper_can_be_removed(self):
        base="name: test\njobs:\n  validation:\n    runs-on: ubuntu-latest\n    steps:\n      - run: make pdf\n"
        scoped=base.replace("jobs:\n  validation:\n",
                            "jobs:\n  scope:\n    runs-on: ubuntu-latest\n  validation:\n    needs: scope\n    if: needs.scope.outputs.required == 'true'\n")
        self.assertEqual(rtpc_execution_body(base),rtpc_execution_body(scoped))
        self.assertNotEqual(rtpc_execution_body(base),rtpc_execution_body(scoped.replace('make pdf','make changed')))
        self.assertIsNone(rtpc_execution_body(scoped.replace('needs: scope','needs: other')))
    def test_workflow_routing_only_change(self):
        c=self.cat()
        p='.github/workflows/rtpc-fsg-validation.yml'
        self.assertFalse(route(c,c,{p},rtpc_validation_unchanged=True)['rtpc_required'])
        self.assertTrue(route(c,c,{p},rtpc_validation_unchanged=False)['rtpc_required'])

if __name__=='__main__':
    unittest.main()
