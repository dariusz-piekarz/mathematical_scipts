import unittest
import os
import subprocess
from collections import Counter
from check_math_standards import context_scan, apply_approval, export_context_approvals
from scoped_merge_gate import Snapshot, gate
from ci_input_fingerprint import fingerprint
from ci_scope_router import route, terminology, catalog_scope, require_index_coverage, rtpc_execution_body, migration_inputs, qualified_alias_delta, alias_reference_scope, reviewed_noncompile_rows, classify_reviewed_noncompile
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

class PinnedMergeParentTests(unittest.TestCase):
    def setUp(self):
        self.temp=TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root=Path(self.temp.name)
        def git(*args):
            return subprocess.check_output(['git','-C',str(self.root),*args],stderr=subprocess.DEVNULL,text=True).strip()
        self.git=git
        git('init','-b','base')
        git('config','user.email','ci@example.invalid')
        git('config','user.name','CI')
        git('commit','--allow-empty','-m','event base')
        self.event=git('rev-parse','HEAD')
        git('switch','-c','pr')
        git('commit','--allow-empty','-m','PR head')
        self.head=git('rev-parse','HEAD')
        git('switch','base')
        git('commit','--allow-empty','-m','advanced base')
        self.base=git('rev-parse','HEAD')
        git('update-ref','refs/remotes/origin/base',self.base)
        git('merge','--no-ff','pr','-m','synthetic merge')
        self.merge=git('rev-parse','HEAD')
        workflow=(Path(__file__).resolve().parents[1]/'.github/workflows/math-standards.yml').read_text(encoding='utf-8')
        block=workflow.split('      - name: Route actual PR merge tree\n',1)[1]
        run=block.split('        run: |\n',1)[1].split('          git worktree add',1)[0]
        self.script='\n'.join(line[10:] for line in run.splitlines())
    def execute(self,**overrides):
        env={**os.environ,'GITHUB_SHA':self.merge,'EVENT_BASE':self.event,
             'BASE_REF':'base','PR_HEAD':self.head,'GITHUB_ENV':str(self.root/'env'),
             **overrides}
        return subprocess.run(['bash','-c',self.script],cwd=self.root,env=env,capture_output=True,text=True)
    def test_advanced_base_is_pinned(self):
        self.assertEqual(self.execute().returncode,0)
        self.assertEqual((self.root/'env').read_text(),f'BASE={self.base}\n')
    def test_wrong_pr_head_rejected(self):
        self.assertNotEqual(self.execute(PR_HEAD=self.event).returncode,0)
    def test_unrelated_event_base_rejected(self):
        self.assertNotEqual(self.execute(EVENT_BASE=self.head).returncode,0)
    def test_wrong_merge_sha_rejected(self):
        self.assertNotEqual(self.execute(GITHUB_SHA=self.base).returncode,0)

class ApprovedMigrationTests(unittest.TestCase):
    def setUp(self):
        self.raw='AT-01::x'
        self.old=('DA-01','atlasref',self.raw,'external_resolved','AT-01')
        self.new=('DA-01','atlasref',self.raw,'alias_resolved','TR-01')
        self.b=snap([self.old], [('AT-01','x')])
        self.c=snap([self.new], [('TR-01','y')])
        self.b.blobs={'AT-01':'before'}
        self.c.blobs={'TR-01':'after'}
        self.b.resolved_labels=Counter([(*self.old,'x')])
        self.c.resolved_labels=Counter([(*self.new,'y')])
        self.alias=dict(old_document='AT-01',old_label='x',target_document='TR-01',target_label='y')
        self.approval={**self.alias,'old_blob':'before','target_blob':'after',
                       'importers':{'DA-01':1},'evidence':'reviewed'}
    def check(self, approvals=None, aliases=None):
        return gate(self.b,self.c,{'AT-01'},
                    approvals=[self.approval] if approvals is None else approvals,
                    aliases=[self.alias] if aliases is None else aliases)
    def test_exact_migration_passes(self):
        report=self.check()
        self.assertTrue(report['passed'])
        self.assertEqual(len(report['approved_migrations']),1)
    def test_alias_without_approval_blocks(self):
        self.assertFalse(self.check(approvals=[])['passed'])
    def test_approval_without_alias_blocks(self):
        self.assertFalse(self.check(aliases=[])['passed'])
    def test_wrong_alias_label_blocks(self):
        self.assertFalse(self.check(aliases=[{**self.alias,'target_label':'other'}])['passed'])
    def test_wrong_physical_target_blocks(self):
        self.c.resolved_labels=Counter([(*self.new,'other')])
        self.assertFalse(self.check()['passed'])
    def test_changed_old_blob_blocks(self):
        self.b.blobs['AT-01']='changed'
        self.assertFalse(self.check()['passed'])
    def test_changed_new_blob_blocks(self):
        self.c.blobs['TR-01']='changed'
        self.assertFalse(self.check()['passed'])
    def test_new_occurrence_blocks(self):
        self.c.refs[self.new]=2
        self.c.resolved_labels[(*self.new,'y')]=2
        self.assertFalse(self.check()['passed'])
    def test_unreviewed_importer_blocks(self):
        self.approval['importers']={}
        self.assertFalse(self.check()['passed'])
    def test_duplicate_approval_blocks(self):
        self.assertFalse(self.check(approvals=[self.approval,self.approval])['passed'])
    def test_old_label_still_present_blocks(self):
        self.c.labels[('AT-01','x')]=1
        self.assertFalse(self.check()['passed'])
    def test_duplicate_target_blocks(self):
        self.c.labels[('TR-01','y')]=2
        self.assertFalse(self.check()['passed'])
    def test_unrelated_new_missing_still_blocks(self):
        self.c.refs[ref('AT-02','missing',status='missing')]=1
        self.assertFalse(self.check()['passed'])
    def test_candidate_cannot_authorize_own_migration(self):
        with TemporaryDirectory() as b, TemporaryDirectory() as c:
            root=Path(c)
            (root/'catalog').mkdir()
            (root/'catalog/reference_migration_approvals.json').write_text('{}')
            self.assertEqual(migration_inputs(Path(b),root),([],[]))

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
    def test_declared_shared_tex_is_full(self):
        r=route(self.cat(),self.cat(),{'latex/pl/shared.sty'})
        self.assertTrue(r['scope_resolved'])
        self.assertTrue(r['full'])
        self.assertTrue(r['rtpc_required'])
    def test_unknown_blocks_without_scheduling_every_book(self):
        for p in ('application/config/ALIASY_PO_SCALENIACH.json',
                  'chapters/pl/unknown.tex','tools/tests/test_unknown.py',
                  'archive/pl/unknown.tex'):
            r=route(self.cat(),self.cat(),{p})
            self.assertFalse(r['scope_resolved'])
            self.assertEqual(r['unclassified_paths'],[p])
            self.assertEqual(r['compile_books'],[])
            self.assertFalse(r['full'])
            self.assertFalse(r['rtpc_required'])
    def test_qualified_alias_delta_is_reference_only(self):
        old={'qualified_label_aliases':[],'label_aliases':[]}
        new={**old,'qualified_label_aliases':[{'old_document':'LIE-01','old_label':'a',
             'target_document':'LIE-02','target_label':'b'}]}
        delta=qualified_alias_delta(old,new)
        self.assertEqual(len(delta),1)
        r=route(self.cat(),self.cat(),{'application/config/ALIASY_PO_SCALENIACH.json'},
                alias_delta=delta)
        self.assertTrue(r['scope_resolved'])
        self.assertTrue(r['reference_required'])
        self.assertFalse(r['rtpc_required'])
        self.assertFalse(r['full'])
        self.assertEqual(r['compile_books'],[])
        self.assertEqual(qualified_alias_delta(new,new),[])
        self.assertIsNone(qualified_alias_delta(old,{**new,'label_aliases':[{}]}))
        self.assertIsNone(qualified_alias_delta(old,{**new,'qualified_label_aliases':
                          new['qualified_label_aliases']*2}))
    def test_noncompile_registry_is_blob_and_consumer_bound(self):
        path='archive/pl/example/old.tex'
        sha='a'*40
        row={'path':path,'blob':sha,'kind':'test','tests':['test_ap_migration'],
             'allowed_consumers':['application/tests/test_ap_migration.py']}
        rows=reviewed_noncompile_rows({'schema_version':1,'entries':[row]})
        tree={path:('100644','blob',sha)}
        scope=classify_reviewed_noncompile(rows,{path},{},tree,lambda p:row['allowed_consumers'])
        self.assertEqual(scope,{path:row})
        r=route(self.cat(),self.cat(),{path},reviewed_noncompile=scope)
        self.assertTrue(r['scope_resolved'])
        self.assertFalse(r['rtpc_required'])
        self.assertEqual(r['compile_books'],[])
        self.assertEqual(r['independent_tests'],['test_ap_migration'])
        for bad in ({path:('100644','blob','b'*40)},{path:('120000','blob',sha)}):
            self.assertEqual(classify_reviewed_noncompile(rows,{path},{},bad,lambda p:[]),{})
        self.assertEqual(classify_reviewed_noncompile(rows,{path},{},tree,
                         lambda p:['books/pl/functional_analysis.tex']),{})
        self.assertFalse(route(self.cat(),self.cat(),{path})['scope_resolved'])
        with self.assertRaises(ValueError):
            reviewed_noncompile_rows({'schema_version':1,'entries':[row,row]})
    def test_me_finite_model_is_not_a_pdf_input(self):
        c=self.cat()
        book={'id':'measure_theory','language':'pl',
              'entrypoint':'books/pl/measure_theory.tex',
              'chapters':['chapters/pl/measure_theory/01-a.tex']}
        c[0]['books'].append(book)
        c[1]['measure_theory']=book
        for path in ('tools/tests/test_measure_theory_ch01_audit.py',
                     'tools/tests/test_measure_theory_ch02_audit.py',
                     'tools/test_measure_theory_ch06.py',
                     'tools/test_measure_theory_ch03_skeptical.py',
                     'tests/mathematical/integration_theory/chapter-am1-migrated/test_kh_adaptation.py'):
            r=route(c,c,{path})
            self.assertTrue(r['scope_resolved'])
            self.assertFalse(r['rtpc_required'])
            self.assertEqual(r['compile_books'],[])
            self.assertIn('measure_theory',r['books'])
        self.assertFalse(route(c,c,{'tools/tests/test_measure_theory_ch99_audit.py'})['scope_resolved'])
    def test_migration_fixture_is_independent_test_input(self):
        c=self.cat()
        p='application/tests/canonical_migration_fixture.py'
        r=route(c,c,{p})
        self.assertTrue(r['scope_resolved'])
        self.assertFalse(r['rtpc_required'])
        self.assertEqual(r['compile_books'],[])
        self.assertEqual(r['independent_tests'],
                         ['test_algebraic_geometry_graph','test_ap_migration'])
        for p,name in [('application/tests/test_ap_migration.py','test_ap_migration'),
                       ('application/tests/test_algebraic_geometry_graph.py','test_algebraic_geometry_graph')]:
            r=route(c,c,{p})
            self.assertTrue(r['scope_resolved'])
            self.assertEqual(r['independent_tests'],[name])
            self.assertFalse(r['rtpc_required'])
        self.assertFalse(route(c,c,{'application/tests/test_ap_unknown.py'})['scope_resolved'])
    def test_unknown_does_not_expand_a_known_book(self):
        p='tools/tests/test_unknown.py'
        r=route(self.cat(),self.cat(),{'chapters/pl/lie/a.tex',p})
        self.assertFalse(r['scope_resolved'])
        self.assertEqual(r['compile_books'],['lie_algebras'])
        self.assertFalse(r['rtpc_required'])
    def test_alias_scope_includes_actual_importers_and_checks_target(self):
        from scoped_merge_gate import Snapshot
        from collections import Counter
        docs={d:(d,'hash') for d in ('LIE-01','LIE-02','AP-01','FA-01')}
        base=Snapshot(docs,Counter({('AP-01','atlasref','LIE-01::a','resolved','LIE-01'):1}),
                      Counter({('LIE-01','a'):1}))
        candidate=Snapshot(docs,Counter({('AP-01','atlasref','LIE-01::a','alias_resolved','LIE-02'):1}),
                           Counter({('LIE-02','b'):1}))
        delta=[{'key':'LIE-01::a','before':None,'after':['LIE-02','b']}]
        self.assertEqual(alias_reference_scope(base,candidate,delta),
                         {'LIE-01','LIE-02','AP-01'})
        candidate.labels.clear()
        with self.assertRaises(ValueError):
            alias_reference_scope(base,candidate,delta)
    def test_unknown_cannot_erase_real_rtpc_dependency(self):
        r=route(self.cat(),self.cat(),{'chapters/pl/fa/a.tex','unknown'})
        self.assertFalse(r['scope_resolved'])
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
    def test_gmt_migration_reader_inputs_are_not_pdf_dependencies(self):
        c=self.cat()
        changed={'application/tests/test_api.py',
                 'application/tests/test_differential_geometry_reference_coverage.py',
                 'application/tests/test_graph_coverage.py',
                 'application/tests/test_reader_plot_assets.py',
                 'application/tests/test_remaining_measure_cross_volume_links.py',
                 'catalog/gmt_expansion_migration.json'}
        r=route(c,c,changed)
        self.assertTrue(r['scope_resolved'])
        self.assertEqual(r['unclassified_paths'],[])
        self.assertEqual(r['compile_books'],[])
        self.assertTrue(r['reference_required'])
        self.assertFalse(r['rtpc_required'])

    def test_gmt_probability_geometry_reader_split_scope(self):
        names=('measure_theory','geometric_measure_theory','differential_geometry_and_topology',
               'linear_algebra','extended_differentiation_integration',
               'probability_volume_i','probability_volume_iii','algebraic_geometry')
        books={n:{'id':n,'language':'pl','entrypoint':f'books/pl/{n}.tex',
                  'chapters':[f'chapters/pl/{n}/01.tex']} for n in names}
        c={'schema_version':1,'books':list(books.values())},books
        p='application/tests/test_measure_geometry_probability_links.py'
        r=route(c,c,{p})
        self.assertTrue(r['scope_resolved'])
        self.assertEqual(r['unclassified_paths'],[])
        self.assertEqual(r['compile_books'],[])
        self.assertTrue(r['reference_required'])
        self.assertNotIn('algebraic_geometry',r['books'])
        self.assertEqual(set(r['books']),set(names)-{'algebraic_geometry'})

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
        self.assertFalse(r['full'])
    def test_az1_activation_routes_its_own_workflow_and_tests(self):
        old=self.cat()
        names=old[1].copy()
        name='complex_analysis_i'
        names[name]={'id':name,'language':'pl','entrypoint':f'books/pl/{name}.tex',
                     'chapters':[f'chapters/pl/{name}/29.tex']}
        old={'schema_version':1,'books':list(names.values())},names
        updated={**names, name:{**names[name],
                 'chapters':names[name]['chapters']+[f'chapters/pl/{name}/30.tex']}}
        new={'schema_version':1,'books':list(updated.values())},updated
        paths={'catalog/books.json','catalog/complex_analysis_i_manifest.json',
               'catalog/audit_registry.json','catalog/global_library_inventory.json',
               'catalog/global_detail_audit.json','catalog/example_detail_audit.json',
               'books/pl/complex_analysis_i.tex','chapters/pl/complex_analysis_i/29.tex',
               'chapters/pl/complex_analysis_i/30.tex','application/config/preambles/AZ1.tex',
               '.github/workflows/complex-analysis-i-ch01.yml',
               'tools/tests/test_complex_analysis_i_ch30.py',
               'tools/tests/test_complex_analysis_i_final_scope.py','audits/complex_analysis_i/report.md',
               'docs/pl/plan_analizy_zespolonej_i.md'}
        r=route(old,new,paths)
        self.assertEqual(r['books'],[name])
        self.assertFalse(r['full'])
        self.assertTrue(r['reference_required'])
        self.assertFalse(r['rtpc_required'])
        final_test='tools/tests/test_complex_analysis_i_final_scope.py'
        isolated=route(old,old,{final_test})
        self.assertTrue(isolated['scope_resolved'])
        self.assertEqual(isolated['compile_books'],[name])
        self.assertFalse(isolated['full'])
        self.assertFalse(isolated['rtpc_required'])
        for p in ('tools/tests/test_functional_analysis_ch15b.py','latex/pl/shared.tex',
                  'chapters/pl/functional_analysis/01.tex'):
            r=route(old,new,paths|{p})
            self.assertTrue(r['scope_resolved'],p)
            self.assertTrue(r['rtpc_required'],p)
        for c,p in ((old,'tools/tests/test_complex_analysis_i_shared.py'),
                    (self.cat(),'tools/tests/test_complex_analysis_i_ch30.py'),
                    (self.cat(),final_test)):
            r=route(c,c,{p})
            self.assertFalse(r['scope_resolved'])
            self.assertFalse(r['rtpc_required'])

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
    def test_haar_workflow_and_reader_paths_have_explicit_scope(self):
        names=('topological_groups','measure_theory','general_topology','lie_algebras')
        books={n:{'id':n,'language':'pl','entrypoint':f'books/pl/{n}.tex',
                  'chapters':[f'chapters/pl/{n}/01.tex']} for n in names}
        c={'schema_version':1,'books':list(books.values())},books
        for p in ('.github/workflows/measure-theory-ch23.yml',
                  'tools/tests/test_measure_theory_ch20.py',
                  'tools/tests/test_measure_theory_ch21.py',
                  'tools/tests/test_measure_theory_ch23.py'):
            r=route(c,c,{p})
            self.assertTrue(r['scope_resolved'],p)
            self.assertEqual(r['compile_books'],['measure_theory','topological_groups'],p)
        self.assertEqual(route(c,c,{'books/pl/topological_groups_draft.tex'})['compile_books'],
                         ['topological_groups'])
        for p in ('application/backend/generator.py',
                  'application/tests/test_general_topology_cross_volume_links.py',
                  'application/tests/test_measure_cross_volume_links.py',
                  'application/tests/test_measure_integration_graph.py'):
            r=route(c,c,{p})
            self.assertTrue(r['scope_resolved'],p)
            self.assertTrue(r['reference_required'],p)
            self.assertEqual(r['compile_books'],[],p)
            self.assertNotIn('lie_algebras',r['books'],p)
        parser=route(c,c,{'application/backend/latex_parser.py'})
        self.assertTrue(parser['scope_resolved'])
        self.assertTrue(parser['full'])
        self.assertEqual(parser['compile_books'],[])
        self.assertFalse(route(c,c,{'application/backend/unknown.py'})['scope_resolved'])

    def test_reference_infrastructure_does_not_repeat_unrelated_compile(self):
        c=self.cat()
        r=route(c,c,{'tools/ci_scope_router.py','tools/check_math_standards.py'})
        self.assertTrue(r['full'])
        self.assertEqual(r['compile_books'],[])
        self.assertFalse(r['rtpc_required'])
    def test_pdf_contract_changes_do_not_rebuild_index(self):
        from ci_scope_router import PDF_CONTRACT_ONLY
        c=self.cat()
        for p in PDF_CONTRACT_ONLY:
            r=route(c,c,{p})
            self.assertTrue(r['scope_resolved'],p)
            self.assertFalse(r['reference_required'],p)
            self.assertFalse(r['rtpc_required'],p)
            self.assertEqual(r['compile_books'],[],p)
        r=route(c,c,{'tools/ci_op_shared_pdf.py','chapters/pl/lie_algebras/01.tex'})
        self.assertTrue(r['reference_required'])
        self.assertEqual(r['compile_books'],['lie_algebras'])
    def test_atlas_scope_contract_is_not_book_input(self):
        c=self.cat()
        for p in ('tools/ci_atlas_scope.py', '.github/workflows/mathematical-library-app.yml'):
            r=route(c,c,{p})
            self.assertTrue(r['scope_resolved'],p)
            self.assertFalse(r['reference_required'],p)
            self.assertFalse(r['rtpc_required'],p)
            self.assertEqual(r['compile_books'],[],p)
    def test_alg_legacy_contract_inputs_are_not_book_inputs(self):
        c=self.cat()
        for p in ('tools/ci_alg_legacy_scope.py', '.github/workflows/algebraic-geometry-global-audit.yml'):
            r=route(c,c,{p})
            self.assertTrue(r['scope_resolved'],p)
            self.assertFalse(r['reference_required'],p)
            self.assertFalse(r['rtpc_required'],p)
            self.assertEqual(r['compile_books'],[],p)
    def test_listing_preview_inputs_are_not_book_inputs(self):
        c=self.cat()
        for p in ('tools/ci_listing_preview.py', '.github/workflows/global-code-listings.yml',
                  'tools/tests/fixtures/code_listings_preview.tex'):
            r=route(c,c,{p})
            self.assertTrue(r['scope_resolved'],p)
            self.assertFalse(r['reference_required'],p)
            self.assertFalse(r['rtpc_required'],p)
            self.assertEqual(r['compile_books'],[],p)
    def test_ap_proposal_is_executable_test_input(self):
        c=self.cat()
        p='audits/commutative_algebra/2026-12-12-AP-01-04-alias-proposal-11.json'
        r=route(c,c,{p})
        self.assertTrue(r['scope_resolved'])
        self.assertEqual(r['independent_tests'],['test_ap_migration'])
        self.assertFalse(r['rtpc_required'])
        self.assertFalse(r['compile_books'])
    def test_reference_full_does_not_expand_known_compile_scope(self):
        c=self.cat()
        r=route(c,c,{'tools/ci_scope_router.py','tools/test_am2_ci_cache.py'})
        self.assertTrue(r['scope_resolved'])
        self.assertTrue(r['full'])
        self.assertEqual(r['compile_books'],['functional_analysis'])
        self.assertTrue(r['rtpc_required'])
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
