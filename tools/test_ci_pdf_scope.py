import tempfile
from pathlib import Path
import unittest
from ci_pdf_scope import decision,literal_tex_inputs,PDF_WORKFLOW_BOOKS,AUX_EXECUTION_BOOKS,PAIR_DG_PARTIAL,scope_block,wrapper_only

class PdfScopeTests(unittest.TestCase):
    def report(self,books=(),changed=(),resolved=True):
        return {'compile_books':list(books),'changed_paths':list(changed),'scope_resolved':resolved,
                'unclassified_paths':[] if resolved else ['unknown']}
    def evidence(self,workflow,paths=(),unknown=()):
        return {b:{'paths':list(paths),'uncertainty':list(unknown),'aux_producers':[]}
                for b in PDF_WORKFLOW_BOOKS[workflow]}
    def test_active_af_chapter_workflow_and_regression_ownership(self):
        from ci_scope_router import catalog, route
        root = Path(__file__).resolve().parents[1]
        books = catalog(root)
        for suffix in ('09', '11', '26', '28'):
            for path in (f'.github/workflows/functional-analysis-ch{suffix}.yml',
                         f'tools/tests/test_functional_analysis_ch{suffix}.py'):
                result = route(books, books, [path])
                self.assertTrue(result['scope_resolved'])
                self.assertEqual(result['books'], ['functional_analysis'])
                self.assertEqual(result['compile_books'], [])
                self.assertEqual(result['classification_reasons'][path],
                                 'registered_af_chapter_regression')
        self.assertFalse(route(books, books, ['.github/workflows/functional-analysis-ch99.yml'])['scope_resolved'])
        self.assertFalse(route(books, books, ['tools/tests/test_functional_analysis_ch99.py'])['scope_resolved'])

    def test_ncl_dedicated_workflow_and_regression_ownership(self):
        from ci_scope_router import catalog, route
        root = Path(__file__).resolve().parents[1]
        books = catalog(root)
        result = route(books, books, ['.github/workflows/nonclassical-logic-book.yml'])
        self.assertTrue(result['scope_resolved'])
        self.assertEqual(result['books'], ['nonclassical_logic'])
        self.assertEqual(result['compile_books'], ['nonclassical_logic'])
        self.assertNotIn('nonclassical_logic', PDF_WORKFLOW_BOOKS['logic-and-set-theory-chapter'])
        for n in range(1, 11):
            path = f'tools/tests/test_nonclassical_logic_ch{n:02d}.py'
            result = route(books, books, [path])
            self.assertTrue(result['scope_resolved'])
            self.assertEqual(result['books'], ['nonclassical_logic'])
            self.assertEqual(result['compile_books'], [])
            self.assertEqual(result['classification_reasons'][path],
                             'registered_ncl_chapter_regression')
        self.assertFalse(route(books, books, ['tools/tests/test_nonclassical_logic_ch99.py'])['scope_resolved'])

    def test_mmt_standalone_workflow_and_regression_ownership(self):
        from ci_scope_router import catalog, route
        root = Path(__file__).resolve().parents[1]
        books = catalog(root)
        path = '.github/workflows/metamathematics-book.yml'
        result = route(books, books, [path])
        self.assertTrue(result['scope_resolved'])
        self.assertEqual(result['books'], ['metamathematics'])
        self.assertEqual(result['compile_books'], ['metamathematics'])
        self.assertNotIn('metamathematics', PDF_WORKFLOW_BOOKS['logic-and-set-theory-chapter'])
        for path in [f'tools/tests/test_logic_and_set_theory_ch{n:02d}.py' for n in range(16,23)] + ['tools/tests/test_metamathematics_ch23_24.py','tools/tests/test_metamathematics_ch25.py','tools/tests/test_metamathematics_ch26.py','tools/tests/test_metamathematics_ch27.py','tools/tests/test_metamathematics_ch28_29.py','tools/tests/test_metamathematics_ch30_31.py']:
            result = route(books, books, [path])
            self.assertTrue(result['scope_resolved'])
            self.assertEqual(result['books'], ['metamathematics'])
            self.assertEqual(result['compile_books'], [])
            self.assertEqual(result['classification_reasons'][path], 'registered_mmt_chapter_regression')
        r=decision(self.report(['metamathematics']), 'logic-and-set-theory-chapter',
                   self.evidence('logic-and-set-theory-chapter'))
        self.assertFalse(r['required'])

    def test_da_standalone_workflow_owner(self):
        from ci_scope_router import catalog, route
        root = Path(__file__).resolve().parents[1]
        books = catalog(root)
        result = route(books, books, ['.github/workflows/differential-algebra-book.yml'])
        self.assertTrue(result['scope_resolved'])
        self.assertEqual(result['books'], ['differential_algebra'])
        self.assertEqual(result['compile_books'], ['differential_algebra'])

    def test_lst_standalone_workflow_owner(self):
        from ci_scope_router import catalog, route
        root = Path(__file__).resolve().parents[1]
        books = catalog(root)
        path = '.github/workflows/logic-and-set-theory-book.yml'
        result = route(books, books, [path])
        self.assertTrue(result['scope_resolved'])
        self.assertEqual(result['books'], ['logic_and_set_theory'])
        self.assertEqual(result['compile_books'], ['logic_and_set_theory'])

    def test_rrc_chapter_regression_input_ownership(self):
        from ci_scope_router import catalog, route
        root = Path(__file__).resolve().parents[1]
        books = catalog(root)
        for n in (1, 2, 3, 4, 11, 33):
            path = f'tests/mathematical/partial_differential_equations/chapter-{n:02d}/regression.md'
            result = route(books, books, [path])
            self.assertTrue(result['scope_resolved'])
            self.assertEqual(result['books'], ['partial_differential_equations'])
            self.assertEqual(result['compile_books'], [])
            self.assertEqual(result['classification_reasons'][path],
                             'registered_rrc_chapter_regression')
        for path in ('tests/mathematical/partial_differential_equations/chapter-05/test_wave.py',
                     'tests/mathematical/partial_differential_equations/chapter-06/test_fourier.py',
                     'tests/mathematical/partial_differential_equations/chapter-07/test_distributions.py',
                     'tests/mathematical/partial_differential_equations/chapter-12/test_spectral.py',
                     'tests/mathematical/partial_differential_equations/chapter-13/test_boundary.py',
                     'tests/mathematical/partial_differential_equations/chapter-14/test_maximum.py',
                     'tests/mathematical/partial_differential_equations/chapter-15/test_regularity.py',
                     'tests/mathematical/partial_differential_equations/chapter-16/test_regularity_lp.py',
                     'tests/mathematical/partial_differential_equations/chapter-17/test_regularity_dgn.py',
                     'tests/mathematical/partial_differential_equations/chapter-18/test_elliptic_spectrum.py',
                     'tests/mathematical/partial_differential_equations/chapter-19/test_capacity.py',
                     'tests/mathematical/partial_differential_equations/chapter-20/test_parabolic.py',
                     'tests/mathematical/partial_differential_equations/chapter-21/test_hyperbolic.py',
                     'tests/mathematical/partial_differential_equations/chapter-22/test_schrodinger.py',
                     'tests/mathematical/partial_differential_equations/chapter-23/test_hamilton_jacobi.py',
                     'tests/mathematical/partial_differential_equations/chapter-24/test_conservation.py',
                     'tests/mathematical/partial_differential_equations/chapter-25/test_semilinear.py',
                     'tests/mathematical/partial_differential_equations/chapter-26/test_monotone.py',
                     'tests/mathematical/partial_differential_equations/chapter-27/test_reaction_diffusion.py', 'tests/mathematical/partial_differential_equations/chapter-28/test_navier_stokes.py', 'tests/mathematical/partial_differential_equations/chapter-29/test_obstacle.py', 'tests/mathematical/partial_differential_equations/chapter-30/test_homogenization.py', 'tests/mathematical/partial_differential_equations/chapter-31/test_microlocal.py', 'tests/mathematical/partial_differential_equations/chapter-32/test_inverse_control.py', 'tests/mathematical/partial_differential_equations/chapter-33/test_experiments.py'):
            result = route(books, books, [path])
            self.assertTrue(result['scope_resolved'])
            self.assertEqual(result['books'], ['partial_differential_equations'])
            self.assertEqual(result['compile_books'], [])
            self.assertEqual(result['classification_reasons'][path], 'registered_rrc_chapter_regression')
        for path in ('tests/mathematical/partial_differential_equations/chapter-00/regression.md',
                     'tests/mathematical/partial_differential_equations/chapter-34/regression.md',
                     'tests/mathematical/partial_differential_equations/chapter-03/unknown.md'):
            self.assertFalse(route(books, books, [path])['scope_resolved'])

    def test_measure_chapter_regression_input_ownership(self):
        from ci_scope_router import catalog, route
        root = Path(__file__).resolve().parents[1]
        books = catalog(root)
        for n in ('16', '17', '18', '19', '22'):
            path = f'tools/tests/test_measure_theory_ch{n}.py'
            result = route(books, books, [path])
            self.assertTrue(result['scope_resolved'])
            self.assertEqual(result['books'], ['measure_theory'])
            self.assertEqual(result['compile_books'], [])
            self.assertEqual(result['classification_reasons'][path],
                             'registered_me_chapter_regression')
        unknown = route(books, books, ['tools/tests/test_measure_theory_ch99.py'])
        self.assertFalse(unknown['scope_resolved'])

    def test_gmt_dg_graph_reader_input_does_not_require_pdf(self):
        from ci_scope_router import catalog, route
        root = Path(__file__).resolve().parents[1]
        books = catalog(root)
        path = 'application/tests/test_differential_geometry_graph_granularity.py'
        result = route(books, books, [path])
        self.assertTrue(result['scope_resolved'])
        self.assertEqual(result['compile_books'], [])
        self.assertEqual(set(result['books']),
                         {'geometric_measure_theory', 'differential_geometry_and_topology'})
        self.assertEqual(result['classification_reasons'][path],
                         'registered_gmt_cutover_reader_regression')

    def test_only_affected_alg_volume(self):
        w='algebraic-geometry-final-acceptance'
        r=decision(self.report(['algebraic_geometry_volume_ii']),w,self.evidence(w))
        self.assertEqual(r['books'],['algebraic_geometry_volume_ii'])
    def test_unrelated_alias_does_not_compile_any_pilot(self):
        for w in PDF_WORKFLOW_BOOKS:
            r=decision(self.report(changed=['application/config/ALIASY_PO_SCALENIACH.json']),
                       w,self.evidence(w))
            self.assertFalse(r['required'],w)
    def test_algebra_aux_only_is_not_a_validation_target(self):
        w='aa-tg-validation'
        evidence=self.evidence(w)
        evidence['commutative_algebra']['candidate_aux_producers']=['category_theory']
        r=decision(self.report(['commutative_algebra']),w,evidence)
        self.assertEqual(r['targets'],['commutative_algebra'])
        self.assertEqual(r['books'],['category_theory','commutative_algebra'])
        self.assertEqual(r['aux_only'],['category_theory'])
        evidence['commutative_algebra']['candidate_aux_producers']=['unknown']
        with self.assertRaises(ValueError):
            decision(self.report(['commutative_algebra']),w,evidence)
    def test_da_requires_da_not_just_any_algebra_book(self):
        w='differential-algebra-validation'
        evidence=self.evidence(w)
        self.assertFalse(decision(self.report(['lie_algebras']),w,evidence)['required'])
        evidence['differential_algebra']['candidate_aux_producers']=['commutative_algebra']
        r=decision(self.report(['differential_algebra']),w,evidence)
        self.assertEqual(r['targets'],['differential_algebra'])
        self.assertEqual(r['books'],['commutative_algebra','differential_algebra'])
    def test_dg_partial_does_not_follow_unrelated_late_chapter(self):
        w='paired-at-dg-cohomology-homology-audit'
        dg='differential_geometry_and_topology'
        early='chapters/pl/differential_geometry_and_topology/06-test.tex'
        late='chapters/pl/differential_geometry_and_topology/18-test.tex'
        master='books/pl/differential_geometry_and_topology.tex'
        evidence=self.evidence(w)
        evidence[dg].update(paths=[early,master],partial_preamble_identical=True,partial_inputs_identical=True)
        for p in (late,master):
            self.assertFalse(decision(self.report([dg],[p]),w,evidence)['required'],p)
        self.assertEqual(decision(self.report([dg],[early]),w,evidence)['books'],[dg])
        evidence[dg]['partial_preamble_identical']=False
        self.assertEqual(decision(self.report([dg],[master]),w,evidence)['books'],[dg])
        self.assertEqual(decision(self.report(['algebraic_topology'],[]),w,evidence)['books'],['algebraic_topology'])
    def test_am2_renderer_is_not_pdf_input(self):
        w='mathematical_analysis_ii'
        r=decision(self.report(changed=['application/backend/figure_preview.py']),w,self.evidence(w))
        self.assertFalse(r['required'])
        self.assertTrue(r['reader_required'])
        r=decision(self.report(['mathematical_analysis_ii']),w,self.evidence(w))
        self.assertTrue(r['required'])
        self.assertTrue(r['reader_required'])
    def test_am2_rtpc_dependency_requires_pdf(self):
        w='mathematical_analysis_ii'
        p='chapters/pl/extended_differentiation_integration/example.tex'
        r=decision(self.report(['extended_differentiation_integration'],[p]),w,self.evidence(w,[p]))
        self.assertTrue(r['required'])
    def test_gmt_keeps_complete_book_dependency(self):
        w='measure-theory-ch24'
        ev=self.evidence(w)
        self.assertFalse(decision(self.report(['commutative_algebra']),w,ev)['required'])
        self.assertTrue(decision(self.report(['measure_theory']),w,ev)['required'])
        self.assertTrue(decision(self.report(['geometric_measure_theory']),w,ev)['required'])
    def test_measure_skipped_pdf_not_published_as_success(self):
        from ci_pdf_scope import ME_GMT_WORKFLOWS, ME_GMT_SKIP_STATUS
        for w in ME_GMT_WORKFLOWS:
            source=(Path(__file__).resolve().parents[1]/'.github/workflows'/f'{w}.yml').read_text()
            self.assertIn(ME_GMT_SKIP_STATUS,source)
            self.assertIn("os.environ['SCOPE_OUTCOME'] == 'success'",source)
            self.assertIn("os.environ['PDF_REQUIRED'] == 'false'",source)
    def test_dt_projection_respects_later_chapters(self):
        w='distribution-theory-ch10-audit'
        dt='distribution_theory'
        early='chapters/pl/distribution_theory/03-test.tex'
        late='chapters/pl/distribution_theory/24-test.tex'
        evidence=self.evidence(w,[early])
        evidence[dt].update(partial_preamble_identical=True,partial_inputs_identical=True)
        self.assertFalse(decision(self.report([dt],[late]),w,evidence)['required'])
        self.assertTrue(decision(self.report([dt],[early]),w,evidence)['required'])
        w='distribution-theory-ch25-draft'
        self.assertTrue(decision(self.report([dt],[late]),w,self.evidence(w))['required'])
    def test_probability_uses_real_aux_dependency(self):
        w='probability-xr-hyper'
        ev=self.evidence(w)
        p='chapters/pl/probability_volume_i/a.tex'
        for b in ev:
            ev[b]['paths']=[p]
        self.assertEqual(decision(self.report(['probability_volume_i'],[p]),w,ev)['books'],
                         list(PDF_WORKFLOW_BOOKS[w]))
        self.assertFalse(decision(self.report(['commutative_algebra']),w,ev)['required'])
    def test_graph_reader_change_does_not_require_book(self):
        w='graph-and-knot-global-audit'
        r=decision(self.report(changed=['application/backend/figure_preview.py']),w,self.evidence(w))
        self.assertFalse(r['required'])
        self.assertTrue(r['reader_required'])
    def test_missing_or_unresolved_scope_blocks(self):
        w='measure-theory-global'
        for report,imports in ((self.report(resolved=False),self.evidence(w)),(self.report(),{})):
            with self.assertRaises(ValueError):
                decision(report,w,imports)
    def test_actual_import_overrides_disjoint_catalog(self):
        w='measure-theory-global'
        p='chapters/pl/other/a.tex'
        r=decision(self.report(['other'],[p]),w,self.evidence(w,[p]))
        self.assertTrue(r['required'])
    def test_dynamic_input_blocks_narrowing_but_not_known_rebuild(self):
        w='measure-theory-global'
        p='chapters/pl/other/a.tex'
        imports=self.evidence(w,unknown=['dynamic'])
        with self.assertRaises(ValueError):
            decision(self.report(['other'],[p]),w,imports)
        self.assertTrue(decision(self.report(['measure_theory'],[p]),w,imports)['required'])
    def test_literal_input_and_aux_producer_closure(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d)
            sources={'books/pl/a.tex':r'\input{../../chapters/pl/a/x.tex}'+'\n'+r'\externaldocument[ext-]{b}',
                     'chapters/pl/a/x.tex':r'\input{../../shared/pl/m.tex}',
                     'shared/pl/m.tex':'text','books/pl/b.tex':'text','chapters/pl/b/y.tex':'text'}
            for p,s in sources.items():
                f=root/p; f.parent.mkdir(parents=True,exist_ok=True); f.write_text(s)
            books={n:{'entrypoint':f'books/pl/{n}.tex','chapters':[f'chapters/pl/{n}/{c}.tex']}
                   for n,c in [('a','x'),('b','y')]}
            r=literal_tex_inputs(root,'a',books,lambda s:s)
            self.assertEqual(set(r['paths']),set(sources))
            self.assertEqual(r['aux_producers'],['b'])
            self.assertEqual(r['uncertainty'],[])
    def test_production_wrappers_use_shared_gate(self):
        from ci_pdf_scope import execution_body
        root=Path(__file__).resolve().parents[1]
        for w in PDF_WORKFLOW_BOOKS:
            source=(root/'.github/workflows'/f'{w}.yml').read_text(encoding='utf-8')
            self.assertIn(scope_block(w),source,w)
            normalized=execution_body(source,w)
            self.assertIsNotNone(normalized,w)
            self.assertNotIn('needs.scope.outputs.required',normalized,w)
            self.assertNotIn('needs.scope.outputs.books',normalized,w)
            self.assertTrue(wrapper_only(normalized,source,w),w)
        shared=(root/'.github/workflows/ci-pdf-scope.yml').read_text(encoding='utf-8')
        self.assertIn('fetch-depth: 0',shared)
        self.assertIn('tools/ci_pdf_scope.py --workflow',shared)
        self.assertNotIn('continue-on-error:',shared)
    def test_literal_aux_probe_is_declared_producer_not_dynamic_escape(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d)
            (root/'books/pl').mkdir(parents=True)
            a=root/'books/pl/a.tex'
            b=root/'books/pl/b.tex'
            b.write_text('source b')
            books={n:{'entrypoint':f'books/pl/{n}.tex','chapters':[]} for n in ('a','b')}
            a.write_text(r'\IfFileExists{b.aux}{\externaldocument{b}}{}')
            r=literal_tex_inputs(root,'a',books,lambda s:s)
            self.assertEqual(r['aux_producers'],['b'])
            self.assertFalse(r['uncertainty'])
            for text in (r'\IfFileExists{\name.aux}{}{}',
                         r'\IfFileExists{unknown.aux}{}{}',
                         r'\IfFileExists{../b.aux}{}{}',
                         r'\InputIfFileExists{b.aux}{}{}',
                         r'\IfFileExists{b.aux}{\input{\name}}{}'):
                a.write_text(text)
                self.assertTrue(literal_tex_inputs(root,'a',books,lambda s:s)['uncertainty'],text)
    def test_exact_pde_wrapper_does_not_excuse_execution_edit(self):
        w='partial-differential-equations-global'
        old='name: test\njobs:\n  full-book:\n    runs-on: ubuntu-latest\n'
        new=old.replace('jobs:\n  full-book:\n','jobs:\n'+scope_block(w)+'  full-book:\n    needs: scope\n    if: needs.scope.outputs.required == \'true\'\n')
        self.assertTrue(wrapper_only(old,new,w))
        self.assertFalse(wrapper_only(old,new.replace('ubuntu-latest','ubuntu-24.04'),w))
        self.assertFalse(wrapper_only(old,new.replace('workflow: '+w,'workflow: measure-theory-global'),w))

class AlgLegacyScopeTests(unittest.TestCase):
    def test_independent_legacy_and_canonical_inputs(self):
        from ci_alg_legacy_scope import decide, CANONICAL, LEGACY, MONOLITH, RECIPE_INPUTS
        shared = 'shared/pl/rozdmuchanie_punktu_normalna.tex'
        chapter = 'chapters/pl/algebraic_geometry/06-test.tex'
        ev = {CANONICAL: {'paths': [chapter, shared], 'uncertainty': []},
              LEGACY: {'paths': [MONOLITH, shared], 'uncertainty': []}}
        self.assertEqual(decide({chapter}, ev, ev), {CANONICAL: True, LEGACY: False})
        self.assertEqual(decide({MONOLITH}, ev, ev), {CANONICAL: False, LEGACY: True})
        self.assertEqual(decide({shared}, ev, ev), {CANONICAL: True, LEGACY: True})
        self.assertEqual(decide({'tools/tests/test_algebraic_geometry_ch06.py'}, ev, ev),
                         {CANONICAL: False, LEGACY: False})
        self.assertEqual(decide(set(), {}, {}, explicit=True), {CANONICAL: True, LEGACY: True})
        for path in RECIPE_INPUTS:
            self.assertEqual(decide({path}, ev, ev), {CANONICAL: True, LEGACY: True})
        newer = {**ev, LEGACY: {'paths': [MONOLITH, shared, 'new.tex'], 'uncertainty': []}}
        self.assertTrue(decide(set(), ev, newer)[LEGACY])
        newer[LEGACY]['uncertainty'] = ['unreviewed']
        with self.assertRaises(ValueError):
            decide(set(), ev, newer)

    def test_actual_legacy_closure_and_workflow_guards(self):
        from ci_alg_legacy_scope import closures, CANONICAL, LEGACY, MONOLITH
        import sys
        root = Path(__file__).resolve().parents[1]
        sys.path.insert(0, str(root / 'application'))
        from backend.latex_parser import masked_source
        ev = closures(root, masked_source)
        self.assertIn(MONOLITH, ev[LEGACY]['paths'])
        self.assertNotIn(MONOLITH, ev[CANONICAL]['paths'])
        self.assertEqual(ev[LEGACY]['uncertainty'], [])
        self.assertEqual(ev[CANONICAL]['uncertainty'], [])
        for name in ('rozdmuchanie_punktu_normalna', 'rozdmuchanie_punktu_kohomologia', 'slabe_twierdzenie_lefschetza'):
            self.assertIn('shared/pl/' + name + '.tex', ev[LEGACY]['paths'])
        wf = (root / '.github/workflows/algebraic-geometry-global-audit.yml').read_text(encoding='utf-8')
        self.assertIn("run: python3 -m unittest discover -s tools/tests -p 'test_algebraic_geometry_*.py' -v", wf)
        self.assertIn("if: steps.pdf_scope.outputs.canonical == 'true'", wf)
        self.assertIn("if: steps.pdf_scope.outputs.legacy == 'true'", wf)

if __name__=='__main__':
    unittest.main()
