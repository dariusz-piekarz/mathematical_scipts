#!/usr/bin/env python3
"""Route PR technical checks by actual changes, never by the PR title.
Known shared inputs require their declared scope. Unknown inputs block routing
until their ownership/impact is established; they never schedule every book.
Audit-only paths do not establish audit acceptance.
"""
from __future__ import annotations
import argparse
from collections import Counter
import json
import re
from pathlib import Path
import subprocess
from ci_input_fingerprint import read_tree, fingerprint
from check_math_standards import context_scan, apply_approval
from ci_pdf_scope import PDF_WORKFLOW_BOOKS, PDF_AUX_INPUTS, AUX_EXECUTION_BOOKS, AM2_READER_INPUTS, wrapper_only

RTPC_BOOKS = {'mathematical_analysis_i','mathematical_analysis_ii',
              'functional_analysis','measure_theory','extended_differentiation_integration',
              'fractional_calculus','function_space_geometry'}
EVIDENCE_ONLY = {'catalog/math_standards_reviews.json','catalog/audit_registry.json',
                 'catalog/global_detail_audit.json','catalog/example_detail_audit.json',
                 'catalog/global_library_inventory.json','catalog/example_detail_queue.json',
                 'application/data/AUDYT_ROZDZIALOW.csv','AGENTS.md','tools/test_ci_routing.py'}
# These files implement or test reference/lexical routing; the RTPC compile
# job does not import them. A change still requires the reference contract.
REFERENCE_GATE_ONLY = {'tools/check_math_standards.py','tools/scoped_merge_gate.py',
                       'tools/ci_input_fingerprint.py','tools/ci_scope_router.py',
                       'tools/test_scoped_merge_evidence.py','catalog/reference_migration_approvals.json',
                       '.github/workflows/math-standards.yml',
                       '.github/workflows/scoped-merge-evidence-pilot.yml',
                       '.github/workflows/ci-scope-contract.yml',
                       'tools/audit_ci_scope_inventory.py',
                       'catalog/ci_noncompile_inputs.json',
                       'tools/ci_pdf_scope.py','tools/test_ci_pdf_scope.py',
                       'tools/ci_pdf_receipt.py','tools/test_ci_pdf_receipt.py',
                       'tools/ci_op_shared_pdf.py','tools/test_ci_op_shared_pdf.py',
                       '.github/workflows/ci-op-shared-pdf.yml',
                       'tools/ci_me_gmt_shared_pdf.py','tools/test_ci_me_gmt_shared_pdf.py',
                       '.github/workflows/ci-me-gmt-shared-pdf.yml',
                       'tools/ci_at_dg_shared_pdf.py','tools/test_ci_at_dg_shared_pdf.py',
                       '.github/workflows/ci-at-dg-shared-pdf.yml',
                       '.github/workflows/ci-pdf-scope.yml',
                       'tools/generate_measure_manifests.py',
                       'tools/classify_ci_structure.py',
                       'tools/audit_chapter_dependencies.py',
                       'tools/tests/test_audit_chapter_dependencies.py'}
# These are explicitly exercised by ci-scope-contract, not inputs of the
# canonical label parser, terminology validator or reference resolver.
# A simultaneous source or resolver change still selects its usual gate.
PDF_CONTRACT_ONLY = {
    "tools/audit_ci_scope_inventory.py",
    "tools/ci_pdf_scope.py",
    "tools/test_ci_pdf_scope.py",
    "tools/ci_pdf_receipt.py",
    "tools/test_ci_pdf_receipt.py",
    "tools/ci_op_shared_pdf.py",
    "tools/test_ci_op_shared_pdf.py",
    ".github/workflows/ci-op-shared-pdf.yml",
    "tools/ci_me_gmt_shared_pdf.py",
    "tools/test_ci_me_gmt_shared_pdf.py",
    ".github/workflows/ci-me-gmt-shared-pdf.yml",
    "tools/ci_at_dg_shared_pdf.py",
    "tools/test_ci_at_dg_shared_pdf.py",
    ".github/workflows/ci-at-dg-shared-pdf.yml",
    ".github/workflows/ci-pdf-scope.yml",
    ".github/workflows/ci-scope-contract.yml",
    # Individually triggered TS PDF and independent AL/TS manifest checks.
    # Their configuration is tested by the scope contract, not a TeX input.
    ".github/workflows/control-theory-validation.yml",
    ".github/workflows/linear-control-manifests.yml"
}
REFERENCE_GATE_ONLY -= PDF_CONTRACT_ONLY
RTPC_WORKFLOW = '.github/workflows/rtpc-fsg-validation.yml'
ALIAS_FILE = 'application/config/ALIASY_PO_SCALENIACH.json'
# Exact executable inputs of the integrated RTPC validation job. Do not infer
# ownership from a test's name alone; keep this list tied to that job.
RTPC_TEST_INPUTS = {
    'tools/am2_ci_cache.py', 'tools/test_am2_ci_cache.py',
    'tools/tests/test_rtpc_integral_notation.py',
    'tools/tests/test_measure_theory_book_integrity.py',
    'tools/tests/test_measure_theory_global.py',
    'tools/tests/test_measure_theory_ch30.py',
    'tools/tests/test_measure_theory_it_migrated_ch32_daniell_stone.py',
    'application/tests/test_latex_parser.py',
    *{f'tools/tests/test_functional_analysis_ch{n}.py'
      for n in ('14','15','15a','15b','16')},
}
# Explicit shared TeX roots retain conservative validation. Other unregistered
# paths must be resolved, not treated as shared simply because they are unknown.
SHARED_TEX_ROOTS = ('latex/pl/', 'shared/pl/')
# These are test/fixture dependencies, not TeX inputs. Each executable test
# is independently run by the PR gate when its input changes. Do not infer
# ownership from arbitrary test filenames.
MIGRATION_TEST_INPUTS = {
    'application/tests/test_ap_migration.py': {'test_ap_migration'},
    'application/tests/test_algebraic_geometry_graph.py': {'test_algebraic_geometry_graph'},
    'application/tests/canonical_migration_fixture.py': {
        'test_ap_migration','test_algebraic_geometry_graph'},
}
# Exact reports read by the AP regression are executable test inputs,
# not inert audit metadata.
MIGRATION_TEST_INPUTS.update({p: {'test_ap_migration'} for p in ["audits/commutative_algebra/2026-12-12-AP-01-04-alias-proposal-11.json","audits/commutative_algebra/2026-12-12-AP-07-alias-proposal-07.json","audits/commutative_algebra/2026-12-13-AP-08-alias-proposal-06.json","audits/commutative_algebra/2026-12-13-AP-09-alias-proposal-05.json","audits/commutative_algebra/2026-12-13-AP-10-alias-and-source-proposal-07.json"]})
# Exact inputs of the Haar migration workflow, which exercises the book,
# the Reader graph and project export independently of the global index.
HAAR_VALIDATION_BOOKS = {'topological_groups', 'measure_theory'}
HAAR_BOOK_INPUTS = {
    '.github/workflows/measure-theory-ch23.yml',
    'tools/tests/test_measure_theory_ch20.py',
    'tools/tests/test_measure_theory_ch21.py',
    'tools/tests/test_measure_theory_ch23.py',
}
HAAR_READER_TESTS = {
    'application/tests/test_general_topology_cross_volume_links.py':
        {'general_topology', 'topological_groups'},
    'application/tests/test_measure_cross_volume_links.py':
        {'measure_theory', 'geometric_measure_theory', 'harmonic_analysis', 'topological_groups'},
    'application/tests/test_measure_integration_graph.py':
        {'measure_theory', 'extended_differentiation_integration', 'topological_groups',
         'geometric_measure_theory', 'general_topology', 'mathematical_analysis_i'},
}
# GMT cutover inputs are Reader/label tests, not PDF dependencies.
# App CI runs these suites; the migration map is also checked by the
# persistent ME/GMT regression gate.
GMT_READER_TESTS = {
    'application/tests/test_differential_geometry_reference_coverage.py':
        {'geometric_measure_theory', 'differential_geometry_and_topology'},
    'application/tests/test_differential_geometry_graph_granularity.py':
        {'geometric_measure_theory', 'differential_geometry_and_topology'},
    'application/tests/test_reader_plot_assets.py': {'geometric_measure_theory'},
    'application/tests/test_measure_geometry_probability_links.py':
        {'measure_theory','geometric_measure_theory','differential_geometry_and_topology',
         'linear_algebra','extended_differentiation_integration',
         'probability_volume_i','probability_volume_iii'},
    'application/tests/test_remaining_measure_cross_volume_links.py':
        {'measure_theory','geometric_measure_theory','general_topology',
         'mathematical_analysis_i','linear_algebra','functional_analysis',
         'logic_and_set_theory','distribution_theory','partial_differential_equations',
         'differential_geometry_and_topology','probability_volume_i',
         'probability_volume_iii','probability_volume_iv'},
    'catalog/gmt_expansion_migration.json': {'geometric_measure_theory','measure_theory'},
}
GMT_GLOBAL_READER_TESTS = {
    'application/tests/test_api.py',
    'application/tests/test_graph_coverage.py',
}
MIGRATION_REFERENCE_BOOKS = {'commutative_algebra','abstract_algebra',
                             'differential_algebra','galois_theory'}
ALGEBRA_BOOKS = {'abstract_algebra','commutative_algebra','galois_theory','differential_algebra','representation_theory',
                 'lie_algebras','category_theory','linear_algebra'}
# Exact graph/knot split asset ownership, including retained residual.
GRAPH_SPLIT_PLOT_OWNERS = {'application/frontend/plots/gw_43_random_walk.html': 'graph_theory', 'application/frontend/plots/gw_45_tournament_path.html': 'graph_theory', 'application/frontend/plots/gw_10_minor.html': 'graph_theory', 'application/frontend/plots/gw_12_tutte.html': 'graph_theory', 'application/frontend/plots/gw_01_havel.html': 'graph_theory', 'application/frontend/plots/gw_01_graph_products.html': 'graph_theory', 'application/frontend/plots/gw_02_prufer.html': 'graph_theory', 'application/frontend/plots/gw_02_fundamental_cycles_archive.html': 'graph_theory', 'application/frontend/plots/gw_02_trees_forests.html': 'graph_theory', 'application/frontend/plots/gw_02_rooted_tree.html': 'graph_theory', 'application/frontend/plots/gw_02_bridges.html': 'graph_theory', 'application/frontend/plots/gw_03_euler_hamilton.html': 'graph_theory', 'application/frontend/plots/gw_03_hierholzer.html': 'graph_theory', 'application/frontend/plots/gw_05_konig.html': 'graph_theory', 'application/frontend/plots/gw_05_hamilton.html': 'graph_theory', 'application/frontend/plots/gw_05_dirac.html': 'graph_theory', 'application/frontend/plots/gw_matching.html': 'graph_theory', 'application/frontend/plots/gw_05_hall.html': 'graph_theory', 'application/frontend/plots/gw_08_cycle_spectrum.html': 'graph_theory', 'application/frontend/plots/gw_08_kirchhoff.html': 'graph_theory', 'application/frontend/plots/gw_08_hodge.html': 'graph_theory', 'application/frontend/plots/gw_44_avl_rotations.html': 'graph_algorithms', 'application/frontend/plots/gw_46_blossom_contraction.html': 'graph_algorithms', 'application/frontend/plots/gw_37_bfs_dfs_archive.html': 'graph_algorithms', 'application/frontend/plots/gw_topological.html': 'graph_algorithms', 'application/frontend/plots/gw_37_tarjan_low.html': 'graph_algorithms', 'application/frontend/plots/gw_dijkstra.html': 'graph_algorithms', 'application/frontend/plots/gw_astar.html': 'graph_algorithms', 'application/frontend/plots/gw_38_bellman_ford.html': 'graph_algorithms', 'application/frontend/plots/gw_38_floyd_warshall.html': 'graph_algorithms', 'application/frontend/plots/gw_39_prim.html': 'graph_algorithms', 'application/frontend/plots/gw_39_kruskal_archive.html': 'graph_algorithms', 'application/frontend/plots/gw_maxflow.html': 'graph_algorithms', 'application/frontend/plots/gw_40_edmonds_karp.html': 'graph_algorithms', 'application/frontend/plots/gw_40_dinic.html': 'graph_algorithms', 'application/frontend/plots/gw_bst.html': 'graph_algorithms', 'application/frontend/plots/gw_02_red_black.html': 'graph_algorithms', 'application/frontend/plots/gw_21_satellite.html': 'topological_graph_theory', 'application/frontend/plots/gw_21_jsj_graph.html': 'topological_graph_theory', 'application/frontend/plots/gw_21_jsj_loop.html': 'topological_graph_theory', 'application/frontend/plots/d4_e8.html': 'topological_graph_theory', 'application/frontend/plots/gw_25_kirby_basis_archive.html': 'topological_graph_theory', 'application/frontend/plots/gw_coloring.html': 'topological_graph_theory', 'application/frontend/plots/gw_10_kuratowski.html': 'topological_graph_theory', 'application/frontend/plots/gw_11_planar_dual.html': 'topological_graph_theory', 'application/frontend/plots/gw_13_annulus.html': 'topological_graph_theory', 'application/frontend/plots/gw_13_genus2.html': 'topological_graph_theory', 'application/frontend/plots/aa_07_cayley.html': 'topological_graph_theory', 'application/frontend/plots/gw_09_planar_faces_archive.html': 'topological_graph_theory', 'application/frontend/plots/dg_18_reeb_torus.html': 'discrete_geometry', 'application/frontend/plots/gw_15_morse_collapse.html': 'discrete_geometry', 'application/frontend/plots/gw_16_skeleton_homology.html': 'discrete_geometry', 'application/frontend/plots/gw_20_tubular_trefoil.html': 'knot_theory', 'application/frontend/plots/gw_20_dehn_slope.html': 'knot_theory', 'application/frontend/plots/gw_20_figure_eight.html': 'knot_theory', 'application/frontend/plots/gw_22_connected_sum.html': 'knot_theory', 'application/frontend/plots/gw_18_borromean.html': 'knot_theory', 'application/frontend/plots/gw_18_hopf_surface.html': 'knot_theory', 'application/frontend/plots/gw_18_mirror.html': 'knot_theory', 'application/frontend/plots/gw_18_braid_closure.html': 'knot_theory', 'application/frontend/plots/gw_18_fox.html': 'knot_theory', 'application/frontend/plots/gw_18_wirtinger.html': 'knot_theory', 'application/frontend/plots/gw_18_kauffman.html': 'knot_theory', 'application/frontend/plots/gw_02_reidemeister.html': 'knot_theory', 'application/frontend/plots/gw_04_seifert.html': 'knot_theory', 'application/frontend/plots/gw_18_torus_knots_links_archive.html': 'knot_theory', 'application/frontend/plots/gw_19_tait_checkerboard.html': 'knot_theory', 'application/frontend/plots/gw_19_tait_duality_archive.html': 'knot_theory', 'application/frontend/plots/gw_22_hopf_link.html': 'graph_and_knot_theory', 'application/frontend/plots/gw_23_plumbing_chain_archive.html': 'topological_graph_theory'}
# Exact existing per-book reader preambles; unknown names are not silently exempted.
PREAMBLES = {'AA':'abstract_algebra','AP':'commutative_algebra','TR':'representation_theory','LIE':'lie_algebras','DA':'differential_algebra',
             'TG':'galois_theory','TOP':'algebraic_topology','KAT':'category_theory','DG':'differential_geometry_and_topology',
             'DT':'distribution_theory','HA':'harmonic_analysis','FA':'functional_analysis','OP':'operator_theory',
             'GT':'general_topology','GW':'graph_and_knot_theory','GRF':'graph_theory','AGRF':'graph_algorithms',
             'TGRF':'topological_graph_theory','DGR':'discrete_geometry','TWZ':'knot_theory','LA':'linear_algebra','TS':'control_theory',
             'LST':'logic_and_set_theory','MMT':'metamathematics','NCL':'nonclassical_logic','ME':'measure_theory','GRTOP':'topological_groups','GLR':'lie_groups','GMK':'model_geometries',
             'GMT':'geometric_measure_theory','MOD':'model_theory','PDE':'partial_differential_equations',
             'P1':'probability_volume_i','P2':'probability_volume_ii','P3':'probability_volume_iii','P4':'probability_volume_iv',
             'AM1':'mathematical_analysis_i','AM2':'mathematical_analysis_ii','RTPC':'extended_differentiation_integration',
             'GWY':'convex_geometry','AWY':'convex_analysis','PRMO':'mathematical_programming','GMET':'metric_geometry','RGA':'real_analytic_geometry','GOM':'o_minimal_geometry','TL':'elementary_number_theory','TCN':'nonarchimedean_fields','ANI1':'nonarchimedean_analysis_i','ANI2':'nonarchimedean_analysis_ii','ANI3':'nonarchimedean_analysis_iii','ANI4':'nonarchimedean_analysis_iv','ASY':'asymptotic_analysis','TA':'approximation_theory','RC':'integral_equations','AMM':'metric_measure_analysis','RU':'fractional_calculus','RRZ':'ordinary_differential_equations','FSG':'function_space_geometry','AZ1':'complex_analysis_i'}

def catalog(root):
    data=json.loads((root/'catalog/books.json').read_text(encoding='utf-8'))
    books={}
    for b in data['books']:
        if b.get('language')!='pl':
            continue
        if b['id'] in books:
            raise ValueError('Duplicate book id: '+b['id'])
        books[b['id']]=b
    return data,books

def book_paths(b):
    return {b['entrypoint'],*b['chapters'],*b.get('supplements',[])}

def qualified_alias_delta(before, after):
    """Classify a validated change of qualified alias mappings, not arbitrary JSON."""
    if not isinstance(before,dict) or not isinstance(after,dict):
        return None
    if {k:v for k,v in before.items() if k!='qualified_label_aliases'} != {
            k:v for k,v in after.items() if k!='qualified_label_aliases'}:
        return None
    def parse(obj):
        rows=obj.get('qualified_label_aliases')
        if not isinstance(rows,list):
            raise ValueError('Missing qualified alias list')
        result={}
        for row in rows:
            if (not isinstance(row,dict) or set(row)!={'old_document','old_label',
                    'target_document','target_label'} or
                    not all(isinstance(v,str) and v for v in row.values())):
                raise ValueError('Unknown qualified alias schema')
            old=row['old_document']+'::'+row['old_label']
            new=row['target_document']+'::'+row['target_label']
            if (not all(re.fullmatch(r'[A-Z][A-Z0-9]*-[0-9]{2,}[A-Z]?::[^:]+.*', x)
                        for x in (old,new)) or old==new or old in result):
                raise ValueError('Invalid or duplicate qualified alias')
            result[old]=[row['target_document'],row['target_label']]
        return result
    try:
        old,new=parse(before),parse(after)
    except ValueError:
        return None
    return [{'key':k,'before':old.get(k),'after':new.get(k)}
            for k in sorted(old.keys()|new.keys()) if old.get(k)!=new.get(k)]


def alias_reference_scope(base,candidate,delta):
    """Include actual old/new alias endpoints and importers, not every book."""
    ids=set()
    keys={row['key'] for row in delta}
    all_docs=base.docs.keys()|candidate.docs.keys()
    for row in delta:
        ids.add(row['key'].split('::',1)[0])
        for endpoint in (row['before'],row['after']):
            if endpoint:
                ids.add(endpoint[0])
        if row['after'] and candidate.labels[tuple(row['after'])]!=1:
            raise ValueError('Missing or ambiguous changed alias target: '+row['key'])
    for snap in (base,candidate):
        ids.update(src for src,cmd,label,status,dst in snap.refs if label in keys)
    return ids & all_docs


NONCOMPILE_REGISTRY = 'catalog/ci_noncompile_inputs.json'


def reviewed_noncompile_rows(registry):
    if not isinstance(registry,dict) or registry.get('schema_version')!=1:
        raise ValueError('Unknown noncompile registry schema')
    if not isinstance(registry.get('entries'),list):
        raise ValueError('Missing noncompile registry entries')
    rows={}
    allowed_tests=set().union(*MIGRATION_TEST_INPUTS.values())
    for row in registry['entries']:
        if (not isinstance(row,dict) or set(row)!={'path','blob','kind','tests','allowed_consumers'}
                or not isinstance(row['path'],str) or not row['path']
                or Path(row['path']).is_absolute() or '..' in Path(row['path']).parts
                or not isinstance(row['blob'],str) or not re.fullmatch(r'[0-9a-f]{40}',row['blob'])
                or row['kind'] not in ('evidence','test')
                or not isinstance(row['tests'],list)
                or not set(row['tests']) <= allowed_tests
                or (row['kind']=='test') != bool(row['tests'])
                or not isinstance(row['allowed_consumers'],list)
                or not all(isinstance(p,str) and p for p in row['allowed_consumers'])
                or row['path'] in rows):
            raise ValueError('Invalid reviewed noncompile entry')
        rows[row['path']]=row
    return rows


def classify_reviewed_noncompile(rows,changed,before_entries,after_entries,consumers):
    """Exact, centrally reviewed blobs only; any new consumer invalidates."""
    result={}
    for path in changed & rows.keys():
        row=rows[path]
        entries=[tree[path] for tree in (before_entries,after_entries) if path in tree]
        if (not entries or any(mode!='100644' or kind!='blob' or oid!=row['blob']
                               for mode,kind,oid in entries)):
            continue
        if not set(consumers(path)) <= set(row['allowed_consumers']):
            continue
        result[path]=row
    return result


def reviewed_noncompile_inputs(base_root,candidate_root,base_sha,candidate_sha,changed,registry_path):
    if not registry_path.is_file():
        return {}
    rows=reviewed_noncompile_rows(json.loads(registry_path.read_text(encoding='utf-8')))
    if not changed & rows.keys():
        return {}
    _,b=read_tree(base_root,base_sha)
    _,c=read_tree(candidate_root,candidate_sha)
    def consumers(path):
        result=set()
        parent=str(Path(path).parent)
        for root,sha in ((base_root,base_sha),(candidate_root,candidate_sha)):
            cmd=['git','-C',str(root),'grep','-I','-l','-F','-e',parent,'-e',path,
                 sha,'--','books','chapters','latex','shared','application','tools','.github','catalog']
            p=subprocess.run(cmd,capture_output=True,text=True)
            if p.returncode not in (0,1):
                raise RuntimeError(p.stderr)
            result.update(line.split(':',1)[1] for line in p.stdout.splitlines())
        # Registry declarations and the read-only inventory tool are not
        # executable consumers of the registered artifacts.
        return result-{NONCOMPILE_REGISTRY,'tools/audit_ci_scope_inventory.py'}
    return classify_reviewed_noncompile(rows,changed,b,c,consumers)


def route(before,after,changed,*,rtpc_validation_unchanged=False,alias_delta=None,
          reviewed_noncompile=None,pdf_wrapper_only=()):
    bdata,bbooks=before
    cdata,cbooks=after
    paths={}
    for books in (bbooks,cbooks):
        for book,b in books.items():
            for path in book_paths(b):
                paths.setdefault(path,set()).add(book)
    all_books=bbooks.keys()|cbooks.keys()
    for name in all_books:
        paths.setdefault('catalog/'+name+'_manifest.json',set()).add(name)
    for code,name in PREAMBLES.items():
        if name in all_books:
            paths.setdefault('application/config/preambles/'+code+'.tex',set()).add(name)
    alg={b for b in all_books if b.startswith('algebraic_geometry')}
    if alg:
        paths['application/config/preambles/ALG.tex']=alg
    for workflow,names in PDF_WORKFLOW_BOOKS.items():
        owners=all_books & set(AUX_EXECUTION_BOOKS.get(workflow,names))
        if owners:
            paths['.github/workflows/'+workflow+'.yml']=owners
    if 'algebraic_geometry' in all_books:
        paths['sources/pl/geometria_algebraiczna(1).tex']={'algebraic_geometry'}
    if 'distribution_theory' in all_books:
        paths['.github/workflows/distribution-theory-book.yml']={'distribution_theory'}
    if 'convex_geometry' in all_books:
        paths['.github/workflows/convex-geometry-validation.yml']={'convex_geometry'}
    if 'convex_analysis' in all_books:
        paths['.github/workflows/convex-analysis-validation.yml']={'convex_analysis'}
    if 'logic_and_set_theory' in all_books:
        paths['.github/workflows/logic-and-set-theory-book.yml']={'logic_and_set_theory'}
    if 'metamathematics' in all_books:
        paths['.github/workflows/metamathematics-book.yml']={'metamathematics'}
    if 'differential_algebra' in all_books:
        paths['.github/workflows/differential-algebra-book.yml']={'differential_algebra'}
    if 'probability_volume_i' in all_books:
        paths['.github/workflows/probability-volume-i-validation.yml']={'probability_volume_i'}
    if 'probability_volume_ii' in all_books:
        paths['.github/workflows/probability-volume-ii-validation.yml']={'probability_volume_ii'}
    if 'probability_volume_iii' in all_books:
        paths['.github/workflows/probability-volume-iii-validation.yml']={'probability_volume_iii'}
    if 'probability_volume_iv' in all_books:
        paths['.github/workflows/probability-volume-iv-validation.yml']={'probability_volume_iv'}
    if 'o_minimal_geometry' in all_books:
        paths['.github/workflows/o-minimal-geometry-validation.yml']={'o_minimal_geometry'}
    if 'elementary_number_theory' in all_books:
        paths['.github/workflows/elementary-number-theory-validation.yml']={'elementary_number_theory'}
    if 'nonarchimedean_fields' in all_books:
        paths['.github/workflows/nonarchimedean-fields-validation.yml']={'nonarchimedean_fields'}
    if 'nonarchimedean_analysis_i' in all_books:
        paths['.github/workflows/nonarchimedean-analysis-i-validation.yml']={'nonarchimedean_analysis_i'}
    if 'nonarchimedean_analysis_ii' in all_books:
        paths['.github/workflows/nonarchimedean-analysis-ii-validation.yml']={'nonarchimedean_analysis_ii'}
    if 'nonarchimedean_analysis_iii' in all_books:
        paths['.github/workflows/nonarchimedean-analysis-iii-validation.yml']={'nonarchimedean_analysis_iii'}
    if 'nonarchimedean_analysis_iv' in all_books:
        paths['.github/workflows/nonarchimedean-analysis-iv-validation.yml']={'nonarchimedean_analysis_iv'}
    if 'asymptotic_analysis' in all_books:
        paths['.github/workflows/asymptotic-analysis-validation.yml']={'asymptotic_analysis'}
    if 'approximation_theory' in all_books:
        paths['.github/workflows/approximation-theory-validation.yml']={'approximation_theory'}
    if 'integral_equations' in all_books:
        paths['.github/workflows/integral-equations-validation.yml']={'integral_equations'}
    if 'real_analytic_geometry' in all_books:
        paths['.github/workflows/real-analytic-geometry-validation.yml']={'real_analytic_geometry'}
    if 'metric_geometry' in all_books:
        paths['.github/workflows/metric-geometry-validation.yml']={'metric_geometry'}
    if 'metric_measure_analysis' in all_books:
        paths['.github/workflows/metric-measure-analysis-validation.yml']={'metric_measure_analysis'}
    if 'mathematical_programming' in all_books:
        paths['.github/workflows/mathematical-programming-validation.yml']={'mathematical_programming'}
    graph_split_books=all_books & {'graph_and_knot_theory','graph_theory','graph_algorithms','topological_graph_theory','discrete_geometry','knot_theory'}
    if 'model_geometries' in all_books:
        paths['.github/workflows/model-geometries-validation.yml']={'model_geometries'}
        paths['application/tests/test_model_geometries_integration.py']={'model_geometries'}
    if 'lie_groups' in all_books:
        paths['.github/workflows/lie-groups-validation.yml']={'lie_groups'}
    if 'topological_groups' in all_books:
        paths['books/pl/topological_groups_draft.tex']={'topological_groups'}
    for path in HAAR_BOOK_INPUTS:
        if all_books & HAAR_VALIDATION_BOOKS:
            paths[path]=all_books & HAAR_VALIDATION_BOOKS
    if 'general_topology' in all_books:
        for i in range(1,27):
            paths[f'books/pl/general_topology_ch{i:02d}.tex']={'general_topology'}
    for p,names in PDF_AUX_INPUTS.items():
        if all_books & names:
            paths[p]=all_books & names
    algebra=all_books & ALGEBRA_BOOKS
    if algebra:
        paths['.github/workflows/aa-tg-validation.yml']=algebra
    # AZ I owns its standalone validation workflow; RTPC does not execute
    # these chapter-specific regression tests or this workflow.
    az1='complex_analysis_i'
    if az1 in all_books:
        paths['.github/workflows/complex-analysis-i-ch01.yml']={az1}
        # Exact final-scope regression executed by the standalone AZ I job.
        paths['tools/tests/test_complex_analysis_i_final_scope.py']={az1}
        for path in changed:
            if re.fullmatch(r'tools/tests/test_complex_analysis_i_ch[0-9]{2}\.py', path):
                paths[path]={az1}
    selected=set()
    full=False
    rtpc_full=False
    compile_full=False
    unresolved=set()
    independent_tests=set()
    reference_test_books=set()
    reviewed_noncompile=reviewed_noncompile or {}
    reasons={}
    for p in changed:
        if p=='catalog/books.json':
            if {k:v for k,v in bdata.items() if k!='books'} != {k:v for k,v in cdata.items() if k!='books'}:
                full=rtpc_full=compile_full=True
            # Non-Polish entries and ordering can affect the shared catalogue.
            if [x for x in bdata['books'] if x.get('language')!='pl'] != [x for x in cdata['books'] if x.get('language')!='pl']:
                full=rtpc_full=compile_full=True
            selected |= {k for k in bbooks.keys()|cbooks.keys() if bbooks.get(k)!=cbooks.get(k)}
            # Reordering existing book entries is a shared catalogue change.
            common=bbooks.keys()&cbooks.keys()
            if [k for k in bbooks if k in common] != [k for k in cbooks if k in common]:
                full=rtpc_full=compile_full=True
        elif p in pdf_wrapper_only:
            reasons[p]='pdf_routing_wrapper_only'
        elif p in paths:
            selected |= paths[p]
        elif p.startswith('drafts/pl/') and len(p.split('/'))>3 and p.split('/')[2] in all_books:
            selected.add(p.split('/')[2])
        elif p==ALIAS_FILE and alias_delta is not None:
            reasons[p]='qualified_alias_reference_delta'
        elif p in {'tools/ci_listing_preview.py', '.github/workflows/global-code-listings.yml',
                   'tools/tests/fixtures/code_listings_preview.tex'}:
            reasons[p]='independent_listing_preview_input'
        elif p in {'tools/ci_alg_legacy_scope.py', '.github/workflows/algebraic-geometry-global-audit.yml'}:
            reasons[p]='independent_alg_legacy_pdf_contract'
        elif p in {'tools/ci_atlas_scope.py', '.github/workflows/mathematical-library-app.yml'}:
            reasons[p]='independent_atlas_scope_contract'
        elif p in GRAPH_SPLIT_PLOT_OWNERS and GRAPH_SPLIT_PLOT_OWNERS[p] in all_books:
            reference_test_books.add(GRAPH_SPLIT_PLOT_OWNERS[p])
            reasons[p]='registered_graph_split_interactive_input'
        elif p in PDF_CONTRACT_ONLY:
            reasons[p]='independent_pdf_contract_input'
        elif p in REFERENCE_GATE_ONLY:
            full=True
        elif p==RTPC_WORKFLOW:
            if not rtpc_validation_unchanged:
                selected |= all_books & RTPC_BOOKS
                rtpc_full=True
            reasons[p]='rtpc_workflow'
        elif p in reviewed_noncompile:
            independent_tests |= set(reviewed_noncompile[p]['tests'])
            if reviewed_noncompile[p]['tests']:
                reference_test_books |= all_books & MIGRATION_REFERENCE_BOOKS
                reference_test_books |= alg
            reasons[p]='reviewed_noncompile_'+reviewed_noncompile[p]['kind']
        elif p in {'catalog/distribution_harmonic_split_plan.json',
                   'catalog/operator_theory_migration.json',
                   'catalog/operator_theory_af30_preflight.json',
                   'catalog/operator_theory_af31_preflight.json',
                   'catalog/operator_theory_af32_af33_preflight.json'}:
            selected |= all_books & ({'functional_analysis','distribution_theory','harmonic_analysis'}
                if p=='catalog/distribution_harmonic_split_plan.json' else {'functional_analysis'})
            reasons[p]='pdf_toc_validation_input'
        elif (p in {f'tools/tests/test_logic_and_set_theory_ch{n:02d}.py' for n in range(16,23)}
              or p in {'tools/tests/test_metamathematics_ch23_24.py', 'tools/tests/test_metamathematics_ch25.py','tools/tests/test_metamathematics_ch26.py','tools/tests/test_metamathematics_ch27.py','tools/tests/test_metamathematics_ch28_29.py','tools/tests/test_metamathematics_ch30_31.py'}):
            # These legacy filenames 16–22 and current MMT tests exercise
            # active MMT chapters, not the LST book.
            reference_test_books |= all_books & {'metamathematics'}
            reasons[p]='registered_mmt_chapter_regression'
        elif (p in AM2_READER_INPUTS or
              p.startswith(('tests/mathematical/mathematical_analysis_i/',
                            'tests/mathematical/mathematical_analysis_ii/')) or
              p in {'.github/workflows/abstract-algebra-chapter.yml',
                    'tools/tests/test_operator_theory_ch28.py',
                    'tools/audit_distribution_harmonic_split.py',
                    'tools/prepare_distribution_harmonic_split.py',
                    'tools/prepare_functional_analysis_context.py',
                    'tools/tests/distribution_migration_sources.py',
                    'tools/tests/test_distribution_theory_foundations.py',
                    'tools/tests/test_distribution_theory_restructure.py',
                    'tools/tests/test_functional_analysis_ch24.py',
                    'tools/tests/test_measure_theory_it_migrated_source_integrity.py',
                    'tools/tests/test_algebraic_geometry_monolith_sync.py',
                    'catalog/distribution_theory_structure_plan.json',
                    'catalog/distribution_harmonic_split_plan.json',
                    'catalog/distribution_theory_migration.json',
                    'catalog/operator_theory_migration.json',
                    'catalog/operator_theory_af30_preflight.json',
                    'catalog/operator_theory_af31_preflight.json',
                    'catalog/operator_theory_af32_af33_preflight.json',
                    'application/tests/test_operator_theory_migration.py',
                    'application/tests/test_operator_theory_af30_migration.py',
                    'application/tests/test_operator_theory_af31_migration.py',
                    'application/tests/test_operator_theory_af32_af33_migration.py'} or
              re.fullmatch(r'tools/tests/test_functional_analysis_(?:ch29|ch30|ch31|ch32|ch33)\.py',p) or
              p in {'tools/tests/test_measure_theory_ch15_li_gate.py',
                    'tools/tests/test_measure_theory_migrated_ch30.py'} or
              re.fullmatch(r'tools/tests/test_measure_theory_ch(?:24|25|26|27|28|29)\.py',p) or
              p in {'tools/tests/test_nonclassical_logic.py','tools/tests/logic_model_sources.py',
                    'tools/tests/test_metamathematics_integration.py','tools/tests/test_logic_model_split.py',
                    'catalog/logic_model_migration.json'} or
              re.fullmatch(r'tools/tests/test_(?:graph_and_knot|general_topology|logic_and_set_theory)_[^/]+\.py',p) or
              re.fullmatch(r'tools/test_linear_algebra_[^/]+\.py',p) or
              re.fullmatch(r'tools/validate_general_topology_ch[0-9]{2}\.sh',p) or
              p=='tools/sync_code_listings.py' or
              p=='catalog/differential_algebra_renumbering_preflight.json' or
              p=='catalog/algebraic_topology_renumbering_preflight.json' or
              p=='tools/audit_algebraic_topology_global.py' or
              p=='application/scripts/audit_cross_volume_geometry_topology.py' or
              p=='application/tests/test_cross_volume_geometry_topology.py' or
              re.fullmatch(r'application/tests/test_at_dg_pairwise_(?:03_06_09_10|04_07_05_08|06_09|11_17|18_18|17_19|21_17)\.py',p) or
              re.fullmatch(r'application/config/KANDYDACI_SCALEN_AT_DG_ETAP_0[2-8]\.json',p) or
              re.fullmatch(r'application/tests/test_topology[^/]*\.py',p) or
              re.fullmatch(r'tools/tests/test_abstract_algebra[^/]*\.(?:py|js)',p) or
              re.fullmatch(r'tools/tests/test_(?:convex_(?:geometry|analysis)|mathematical_programming|metric_geometry|real_analytic_geometry|o_minimal_geometry|elementary_number_theory|nonarchimedean_fields|nonarchimedean_analysis_i|nonarchimedean_analysis_ii|nonarchimedean_analysis_iii|nonarchimedean_analysis_iv|asymptotic_analysis|approximation_theory|integral_equations|metric_measure_analysis)_ch(?:[0-9]{2}|_global)\.py',p) or
              p in {'application/tests/test_convex_geometry_integration.py','application/tests/test_convex_analysis_integration.py','application/tests/test_mathematical_programming_integration.py','application/tests/test_metric_geometry_integration.py','application/tests/test_real_analytic_geometry_integration.py','application/tests/test_o_minimal_geometry_integration.py','application/tests/test_elementary_number_theory_integration.py','application/tests/test_nonarchimedean_fields_integration.py','application/tests/test_nonarchimedean_analysis_i_integration.py','application/tests/test_nonarchimedean_analysis_ii_integration.py','application/tests/test_nonarchimedean_analysis_iii_integration.py','application/tests/test_nonarchimedean_analysis_iv_integration.py','application/tests/test_asymptotic_analysis_integration.py','application/tests/test_approximation_theory_integration.py','application/tests/test_integral_equations_integration.py','application/tests/test_metric_measure_analysis_integration.py'} or
              re.fullmatch(r'tools/tests/test_category_theory_ch[^/]*\.py',p)):
            # These inputs are executed by their original regression/structural
            # jobs before TeX; changing them is not itself a PDF dependency.
            full=True
            reasons[p]='registered_source_regression_input'
        elif p == 'tools/tests/test_probability_volume_i_global.py':
            reference_test_books |= all_books & {'probability_volume_i'}
            reasons[p]='registered_probability_volume_i_regression'
        elif p == 'tools/tests/test_probability_volume_ii_global.py':
            reference_test_books |= all_books & {'probability_volume_ii'}
            reasons[p]='registered_probability_volume_ii_regression'
        elif p == 'tools/tests/test_probability_volume_iii_global.py':
            reference_test_books |= all_books & {'probability_volume_iii'}
            reasons[p]='registered_probability_volume_iii_regression'
        elif p == 'tools/tests/test_probability_volume_iv_global.py' or re.fullmatch(r'audits/probability_volume_iv/rp4-\d{2}-[^/]+\.py',p):
            reference_test_books |= all_books & {'probability_volume_iv'}
            reasons[p]='registered_probability_volume_iv_regression'
        elif p in {f'tools/tests/test_nonclassical_logic_ch{n:02d}.py' for n in range(1,11)}:
            reference_test_books |= all_books & {'nonclassical_logic'}
            reasons[p]='registered_ncl_chapter_regression'
        elif p in ({f'.github/workflows/functional-analysis-ch{n}.yml'
                    for n in ('01','02','03','04','05','06','07','08','09','10','11','12','13','26','27','28')} |
                   {f'tools/tests/test_functional_analysis_ch{n}.py'
                    for n in ('01','02','03','04','05','06','07','08','09','10','11','12','13','26','27','28')} |
                   {f'tools/tests/test_af_current_ch{n:02d}.py' for n in range(14,23)} |
                   {'catalog/functional_analysis_renumbering_preflight.json', '.github/workflows/functional-analysis-book.yml'}):
            # Active standalone AF chapter workflow and exact regression
            # inputs; these do not modify TeX. Historical migrated AF14–25
            # and AF29–33 remain with their current owner rules below/above.
            reference_test_books |= all_books & {'functional_analysis'}
            reasons[p]='registered_af_chapter_regression'
        elif p in {'application/tests/distribution_graph_migration.py',
                   'application/tests/test_distribution_theory_migration.py',
                   'application/tests/test_operator_cross_volume_links.py',
                   'application/tests/test_remaining_functional_cross_volume_links.py',
                   'application/tests/test_functional_reference_coverage.py',
                   'tools/tests/test_functional_analysis_book_integrity.py'}:
            # Explicit dependencies of the AF renumbering and retained
            # distribution/operator reference regressions, not TeX sources.
            reference_test_books |= all_books & {
                'functional_analysis','distribution_theory','harmonic_analysis',
                'operator_theory','extended_differentiation_integration',
                'measure_theory','general_topology','linear_algebra',
                'partial_differential_equations','category_theory'}
            reasons[p]='registered_af_migration_reference_test'
        elif p in {f'tools/tests/test_measure_theory_ch{n}.py'
                   for n in ('16','17','18','19','22')}:
            # Existing source/finite-model suites executed by the ME global
            # unittest discovery gate (20/21 also belong to the Haar gate).
            reference_test_books |= all_books & {'measure_theory'}
            reasons[p]='registered_me_chapter_regression'
        elif re.fullmatch(r'tools/tests/test_measure_theory_ch(?:0[1-9]|1[0-9]|2[0-2])_audit\.py',p):
            # Executed by the ME global unittest discovery job. A change to
            # one of these per-chapter finite models is not a TeX dependency.
            reference_test_books |= all_books & {'measure_theory'}
            reasons[p]='registered_me_finite_model_regression'
        elif (re.fullmatch(r'tools/test_measure_theory_ch(?:0[5-9]|1[0-5])\.py',p) or
              p in {'tools/test_measure_theory_ch02_finite.py',
                    'tools/test_measure_theory_ch02_finite_models.py',
                    'tools/test_measure_theory_ch03_outer.py',
                    'tools/test_measure_theory_ch03_skeptical.py',
                    'tools/test_measure_theory_ch04_geometry.py',
                    'tools/test_measure_theory_ch04_source.py'}):
            # Standalone ME source/finite-model suites are run by the ME
            # global regression gate, independently of TeX dependencies.
            reference_test_books |= all_books & {'measure_theory'}
            reasons[p]='registered_me_standalone_regression'
        elif re.fullmatch(r'tests/mathematical/partial_differential_equations/chapter-(?:0[1-9]|[12][0-9]|3[0-3])/regression\.md',p) or p in {'tests/mathematical/partial_differential_equations/chapter-05/test_wave.py', 'tests/mathematical/partial_differential_equations/chapter-06/test_fourier.py', 'tests/mathematical/partial_differential_equations/chapter-07/test_distributions.py', 'tests/mathematical/partial_differential_equations/chapter-12/test_spectral.py', 'tests/mathematical/partial_differential_equations/chapter-13/test_boundary.py', 'tests/mathematical/partial_differential_equations/chapter-14/test_maximum.py', 'tests/mathematical/partial_differential_equations/chapter-15/test_regularity.py', 'tests/mathematical/partial_differential_equations/chapter-16/test_regularity_lp.py', 'tests/mathematical/partial_differential_equations/chapter-17/test_regularity_dgn.py', 'tests/mathematical/partial_differential_equations/chapter-18/test_elliptic_spectrum.py', 'tests/mathematical/partial_differential_equations/chapter-19/test_capacity.py', 'tests/mathematical/partial_differential_equations/chapter-20/test_parabolic.py', 'tests/mathematical/partial_differential_equations/chapter-21/test_hyperbolic.py', 'tests/mathematical/partial_differential_equations/chapter-22/test_schrodinger.py', 'tests/mathematical/partial_differential_equations/chapter-23/test_hamilton_jacobi.py', 'tests/mathematical/partial_differential_equations/chapter-24/test_conservation.py', 'tests/mathematical/partial_differential_equations/chapter-25/test_semilinear.py', 'tests/mathematical/partial_differential_equations/chapter-26/test_monotone.py', 'tests/mathematical/partial_differential_equations/chapter-27/test_reaction_diffusion.py', 'tests/mathematical/partial_differential_equations/chapter-28/test_navier_stokes.py', 'tests/mathematical/partial_differential_equations/chapter-29/test_obstacle.py', 'tests/mathematical/partial_differential_equations/chapter-30/test_homogenization.py', 'tests/mathematical/partial_differential_equations/chapter-31/test_microlocal.py', 'tests/mathematical/partial_differential_equations/chapter-32/test_inverse_control.py', 'tests/mathematical/partial_differential_equations/chapter-33/test_experiments.py'}:
            # RRC chapter semantic criteria are checked by the chapter audit jobs.
            # They are not TeX or dependencies of DT (or other PDF workflows).
            reference_test_books |= all_books & {'partial_differential_equations'}
            reasons[p]='registered_rrc_chapter_regression'
        elif p == 'tests/mathematical/integration_theory/chapter-am1-migrated/test_kh_adaptation.py':
            # Executed by the migrated integration regression workflow;
            # its checked book/label targets include the migrated Haar owner.
            reference_test_books |= all_books & {'measure_theory','geometric_measure_theory',
                'functional_analysis','partial_differential_equations',
                'mathematical_analysis_i','mathematical_analysis_ii',
                'extended_differentiation_integration','function_space_geometry','topological_groups'}
            reasons[p]='registered_integration_migration_regression'
        elif p in GMT_READER_TESTS:
            reference_test_books |= all_books & GMT_READER_TESTS[p]
            reasons[p]='registered_gmt_cutover_reader_regression'
        elif p in GMT_GLOBAL_READER_TESTS:
            full=True
            reasons[p]='registered_global_reader_regression'
        elif p in HAAR_READER_TESTS:
            reference_test_books |= all_books & HAAR_READER_TESTS[p]
            reasons[p]='registered_haar_reader_regression'
        elif p in {'.github/workflows/graph-and-knot-gw03.yml',
                   '.github/workflows/graph-and-knot-gw04.yml',
                   '.github/workflows/graph-and-knot-gw05.yml',
                   '.github/workflows/graph-and-knot-gw06.yml',
                   '.github/workflows/graph-and-knot-gw07.yml',
                   '.github/workflows/graph-and-knot-gw08.yml',
                   '.github/workflows/graph-and-knot-gw09.yml',
                   '.github/workflows/graph-and-knot-gw10.yml',
                   '.github/workflows/graph-and-knot-gw11.yml',
                   '.github/workflows/graph-and-knot-gw12.yml',
                   '.github/workflows/graph-and-knot-gw13.yml',
                   '.github/workflows/graph-and-knot-gw14.yml',
                   '.github/workflows/graph-and-knot-gw15.yml',
                   '.github/workflows/graph-and-knot-gw16.yml',
                   '.github/workflows/graph-and-knot-gw17.yml',
                   '.github/workflows/graph-and-knot-gw18.yml',
                   '.github/workflows/graph-and-knot-gw19.yml',
                   '.github/workflows/graph-and-knot-gw20.yml',
                   '.github/workflows/graph-and-knot-gw21.yml',
                   '.github/workflows/graph-and-knot-gw22.yml',
                   '.github/workflows/graph-and-knot-gw23.yml',
                   '.github/workflows/graph-and-knot-gw24.yml',
                   '.github/workflows/graph-and-knot-gw25.yml',
                   '.github/workflows/graph-and-knot-gw37.yml',
                   '.github/workflows/graph-and-knot-gw38.yml',
                   '.github/workflows/graph-and-knot-gw39.yml',
                   '.github/workflows/graph-and-knot-gw40.yml',
                   '.github/workflows/graph-and-knot-gw41.yml',
                   '.github/workflows/graph-and-knot-gw42.yml',
                   '.github/workflows/graph-and-knot-gw43.yml',
                   '.github/workflows/graph-and-knot-gw47.yml',
                   '.github/workflows/graph-and-knot-gw48.yml',
                   '.github/workflows/graph-and-knot-gw49.yml',
                   '.github/workflows/graph-and-knot-gw50.yml',
                   '.github/workflows/graph-and-knot-gw51.yml',
                   '.github/workflows/graph-and-knot-gw52.yml',
                   '.github/workflows/graph-and-knot-gw53.yml',
                   '.github/workflows/graph-and-knot-gw54.yml',
                   '.github/workflows/graph-and-knot-gw55.yml',
                   '.github/workflows/graph-and-knot-gw56.yml',
                   '.github/workflows/graph-and-knot-gw57.yml',
                   '.github/workflows/graph-and-knot-gw58.yml',
                   '.github/workflows/graph-and-knot-gw59.yml',
                   '.github/workflows/graph-and-knot-gw60.yml',
                   '.github/workflows/graph-and-knot-gw61.yml',
                   '.github/workflows/graph-and-knot-gw62.yml',
                   '.github/workflows/graph-and-knot-gw63.yml',
                   '.github/workflows/graph-and-knot-gw26.yml',
                   '.github/workflows/graph-and-knot-gw27.yml',
                   '.github/workflows/graph-and-knot-gw65.yml',
                   '.github/workflows/graph-and-knot-gw66.yml',
                   '.github/workflows/graph-and-knot-gw28.yml',
                   '.github/workflows/graph-and-knot-gw29.yml',
                   '.github/workflows/graph-and-knot-gw30.yml',
                   '.github/workflows/graph-and-knot-gw31.yml',
                   '.github/workflows/graph-and-knot-gw32.yml',
                   '.github/workflows/graph-and-knot-gw33.yml',
                   '.github/workflows/graph-and-knot-gw34.yml',
                   '.github/workflows/graph-and-knot-gw00.yml',
                   '.github/workflows/graph-and-knot-gw64.yml',
                   '.github/workflows/graph-and-knot-gw45.yml',
                   'application/frontend/plots/gw_45_tournament_path.html',
                   '.github/workflows/graph-and-knot-gw46.yml',
                   'application/frontend/plots/gw_46_blossom_contraction.html'} and 'graph_and_knot_theory' in all_books:
            reference_test_books.add('graph_and_knot_theory')
            reasons[p]='registered_gw_chapter_model_input'
        elif p in {'.github/workflows/graph-and-knot-gw44.yml',
                   'application/frontend/plots/gw_44_avl_rotations.html'} and 'graph_algorithms' in all_books:
            reference_test_books.add('graph_algorithms')
            reasons[p]='registered_agrf05_reader_and_model_input'
        elif p in {'.github/workflows/graph-and-knot-gw44.yml',
                   'application/frontend/plots/gw_44_avl_rotations.html'} and 'graph_and_knot_theory' in all_books:
            # GW44's exact standalone model/browser inputs. No TeX dependency.
            reference_test_books.add('graph_and_knot_theory')
            reasons[p]='registered_gw44_reader_and_model_input'
        elif p=='application/tests/browser_reader_preview.py':
            # This shared browser regression validates Reader behavior, not TeX inputs.
            full=True
            reasons[p]='shared_reader_browser_regression'
        elif p=='application/frontend/preview.js':
            # Shared Reader display/illustration anchors: reference checks,
            # never infer a shared TeX dependency from this JavaScript file.
            full=True
            reasons[p]='shared_reader_preview_implementation'
        elif p=='application/backend/api.py':
            # API display/Reader changes require the common reference surface, not PDF compilation.
            full=True
            reasons[p]='shared_reader_api_implementation'
        elif p in {'application/tests/test_figure_preview.py','application/tests/test_portable_preamble_sync.py'}:
            full=True
            reasons[p]='shared_reader_and_preamble_regression'
        elif p=='.github/workflows/graph-knot-split-validation.yml':
            reference_test_books |= graph_split_books
            reasons[p]='registered_graph_split_validation_workflow'
        elif p=='catalog/topic_registry.json':
            reference_test_books |= graph_split_books
            reasons[p]='topic_registry_graph_split_delta'
        elif (p.startswith('sources/pl/gw_split_2026_12_25/') or
              p in {'tools/tests/test_graph_knot_split_integration.py', 'application/tests/browser_graph_knot_split.py',
                    'application/scripts/audit_graph_figure_previews.py'}):
            reference_test_books |= graph_split_books
            reasons[p]='registered_graph_split_evidence_and_regression'
        elif p=='application/backend/latex_parser.py':
            # Parser changes can alter the identity and resolution of every
            # document. Keep both indices and all reference checks; this is
            # not itself a TeX input.
            full=True
            reasons[p]='shared_reference_index_implementation'
        elif p=='application/backend/generator.py' and 'topological_groups' in all_books:
            reference_test_books |= all_books & (HAAR_VALIDATION_BOOKS | {'convex_geometry','convex_analysis','mathematical_programming','metric_geometry','real_analytic_geometry','o_minimal_geometry','elementary_number_theory','nonarchimedean_fields','nonarchimedean_analysis_i','nonarchimedean_analysis_ii','nonarchimedean_analysis_iii','nonarchimedean_analysis_iv','asymptotic_analysis','approximation_theory','integral_equations','metric_measure_analysis'})
            reasons[p]='haar_project_export_and_shared_app_validation'
        elif p == 'sources/pl/algebraic_topology_candidate/35-ekwiwariantna-topologia-algebraiczna.tex' and 'algebraic_topology' in all_books:
            # The equivariant-topology candidate is not an input of the active PDF.
            # Still validate the published AT reference scope for its source changes.
            reference_test_books.add('algebraic_topology')
            reasons[p] = 'registered_at_candidate_source'
        elif p in MIGRATION_TEST_INPUTS:
            independent_tests |= MIGRATION_TEST_INPUTS[p]
            reference_test_books |= all_books & MIGRATION_REFERENCE_BOOKS
            reference_test_books |= alg
            reasons[p]='registered_migration_test_input'
        elif p in RTPC_TEST_INPUTS:
            selected |= all_books & RTPC_BOOKS
            rtpc_full=True
            reasons[p]='rtpc_executable_input'
        elif p.startswith(SHARED_TEX_ROOTS):
            full=rtpc_full=compile_full=True
            reasons[p]='declared_shared_tex_root'
        elif p in EVIDENCE_ONLY or p.startswith(('audits/','docs/','application/docs/')) or p in {'README.md','CHANGELOG.md','manual.md'}:
            continue
        else:
            # Unknown is a separate blocking state, not evidence that every
            # book depends on this path. Never silently accept or auto-expand.
            unresolved.add(p)
            reasons[p]='unresolved_ownership_or_impact'
    compile_books=all_books if compile_full else set(selected)
    rtpc_required=rtpc_full or bool(selected&RTPC_BOOKS)
    selected |= reference_test_books
    if full:
        selected |= all_books
    return {'full':full,'books':sorted(selected),'compile_books':sorted(compile_books),
            'independent_tests':sorted(independent_tests),
            'reference_required':bool(selected or full or (ALIAS_FILE in changed and alias_delta)),
            'alias_delta':alias_delta if ALIAS_FILE in changed else None,
            'rtpc_required':rtpc_required,'changed_paths':sorted(changed),
            'scope_resolved':not unresolved,'unclassified_paths':sorted(unresolved),
            'classification_reasons':reasons}

def git(root,*args):
    return subprocess.check_output(['git','-C',str(root),*args])

def read_findings(root):
    registry=root/'catalog/math_standards_reviews.json'
    if not registry.is_file():
        raise ValueError('Missing terminology registry')
    approvals=json.loads(registry.read_text(encoding='utf-8'))
    findings=[]
    for folder in ('chapters/pl','books/pl'):
        for file in sorted((root/folder).rglob('*.tex')):
            findings.extend(apply_approval(f,approvals) for f in
                            context_scan(file.read_text(encoding='utf-8'),file.relative_to(root).as_posix()))
    return findings

def term_key(f):
    return (f.get('context_id') or f['id'],f['status'])

def terminology(before,after,paths,full=False):
    pending=Counter(term_key(f) for f in before if f['status']!='PASS')
    blocked,unrelated=[],[]
    for f in after:
        if f['status']=='PASS':
            continue
        k=term_key(f)
        old=pending[k]>0
        if old:
            pending[k]-=1
        if full or f['path'] in paths or not old:
            blocked.append(f)
        else:
            unrelated.append(f)
    return {'passed':not blocked,'blocking':blocked,'unrelated_existing':unrelated,
            'global_pending':len(blocked)+len(unrelated),'candidate_findings':len(after)}



def rtpc_execution_body(source):
    """Normalize only the known scope wrapper, preserving all execution inputs.

    This is deliberately not a generic YAML parser. Any unexpected structure
    returns None and therefore forces validation. Scope job is separately tested.
    """
    prefix,sep,jobs=source.partition('\njobs:\n')
    if not sep or jobs.count('\n  validation:\n')>1:
        return None
    if jobs.startswith('  validation:\n'):
        validation=jobs
    elif jobs.startswith('  scope:\n') and '\n  validation:\n' in jobs:
        wrapper,sep,tail=jobs.partition('\n  validation:\n')
        if any(not line.startswith('    ') for line in wrapper.splitlines()[1:] if line.strip()):
            return None
        validation='  validation:\n'+tail
        expected="  validation:\n    needs: scope\n    if: needs.scope.outputs.required == 'true'\n"
        if not validation.startswith(expected):
            return None
        validation='  validation:\n'+validation[len(expected):]
    else:
        return None
    if any(re.match(r'^\S|^  \S',line) for line in validation.splitlines()[1:] if line.strip()):
        return None
    return prefix+'\njobs:\n'+validation

def same_rtpc_execution(base_root,candidate_root):
    # Added or removed workflows cannot reuse prior execution evidence.
    if not (base_root/RTPC_WORKFLOW).is_file() or not (candidate_root/RTPC_WORKFLOW).is_file():
        return False
    old=rtpc_execution_body((base_root/RTPC_WORKFLOW).read_text(encoding='utf-8'))
    new=rtpc_execution_body((candidate_root/RTPC_WORKFLOW).read_text(encoding='utf-8'))
    return old is not None and old==new


def index_identity(root, revision):
    # Resolver reads every canonical TeX source, literal imported TeX anywhere
    # in the tree, alias configuration and its Python implementation. Include
    # symlink entries and the whole backend conservatively. Never reuse based
    # solely on a branch name or an incomplete declared dependency list.
    _,entries=read_tree(root,revision)
    paths=[p for p,v in entries.items() if p.endswith('.tex') or v[0]=='120000']
    paths.append('application/config/ALIASY_PO_SCALENIACH.json')
    return fingerprint(entries,paths,['application/backend'],
                       ['application/backend/latex_parser.py',
                        'application/backend/label_registry.py',
                        'application/backend/included_labels.py'],
                       'canonical-index-v1; python3.13; recursive')['fingerprint']

def catalog_scope(books, names, root):
    chapters,supplements=set(),set()
    for name in names:
        if name not in books:
            continue
        b=books[name]
        chapters.update(b['chapters'])
        supplements.update(b.get('supplements',[]))
    for p in chapters|supplements:
        if not (root/p).is_file():
            raise ValueError('Missing declared source: '+p)
    return chapters,supplements

def require_index_coverage(chapters,indexed):
    missing=chapters-indexed
    if missing:
        raise ValueError('Catalog chapters missing from indices: '+str(sorted(missing)))


def migration_inputs(base_root,candidate_root):
    # Only the already accepted base may authorize semantic migrations.
    # An approval added in the PR itself cannot waive its own findings.
    registry=base_root/'catalog/reference_migration_approvals.json'
    if not registry.is_file():
        return [], []
    data=json.loads(registry.read_text(encoding='utf-8'))
    if data['schema_version'] != 1 or not isinstance(data['approvals'],list):
        raise ValueError('Invalid migration approval registry')
    aliases=json.loads((candidate_root/'application/config/ALIASY_PO_SCALENIACH.json').read_text(encoding='utf-8'))
    return data['approvals'], aliases['qualified_label_aliases']


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--base-root',type=Path,required=True)
    p.add_argument('--candidate-root',type=Path,required=True)
    p.add_argument('--base-sha',required=True)
    p.add_argument('--candidate-sha',required=True)
    p.add_argument('--report',type=Path,required=True)
    p.add_argument('--route-only',action='store_true')
    p.add_argument('--base-db',type=Path)
    p.add_argument('--candidate-db',type=Path)
    p.add_argument('--historical-registry',type=Path,
                   help='Explicit registry for historical route-only reproduction; not acceptance')
    a=p.parse_args()
    if a.historical_registry and not a.route_only:
        p.error('Historical registry is route-only')
    for root,sha in ((a.base_root,a.base_sha),(a.candidate_root,a.candidate_sha)):
        if git(root,'rev-parse','HEAD').decode().strip()!=sha:
            raise ValueError('Checkout identity mismatch')
    changed=set(git(a.candidate_root,'diff','--name-only','--no-renames','-z',a.base_sha,a.candidate_sha).decode().split('\0'))-{''}
    before,after=catalog(a.base_root),catalog(a.candidate_root)
    alias_delta=None
    if ALIAS_FILE in changed:
        try:
            alias_delta=qualified_alias_delta(
                json.loads((a.base_root/ALIAS_FILE).read_text(encoding='utf-8-sig')),
                json.loads((a.candidate_root/ALIAS_FILE).read_text(encoding='utf-8-sig')))
        except (OSError,ValueError):
            pass  # Unknown schema or missing input blocks routing.
    noncompile=reviewed_noncompile_inputs(a.base_root,a.candidate_root,a.base_sha,a.candidate_sha,
                changed,a.historical_registry or a.base_root/NONCOMPILE_REGISTRY)
    pdf_wrappers=set()
    for workflow in PDF_WORKFLOW_BOOKS:
        path='.github/workflows/'+workflow+'.yml'
        if path in changed and (a.base_root/path).is_file() and (a.candidate_root/path).is_file():
            if wrapper_only((a.base_root/path).read_text(encoding='utf-8'),
                            (a.candidate_root/path).read_text(encoding='utf-8'),workflow):
                pdf_wrappers.add(path)
    report=route(before,after,changed,rtpc_validation_unchanged=same_rtpc_execution(a.base_root,a.candidate_root) if RTPC_WORKFLOW in changed else False,
                 alias_delta=alias_delta,reviewed_noncompile=noncompile,pdf_wrapper_only=pdf_wrappers)
    report['reviewed_noncompile_paths']=sorted(noncompile)
    report['historical_registry_only']=bool(a.historical_registry)
    report.update(base_sha=a.base_sha,candidate_sha=a.candidate_sha)
    if not report['scope_resolved']:
        report['passed']=False
        a.report.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
        print('Scoped CI BLOCKED: unresolved input ownership/impact: '
              + ', '.join(report['unclassified_paths']))
        return 2
    if report['reference_required']:
        first=index_identity(a.base_root,a.base_sha)
        second=index_identity(a.candidate_root,a.candidate_sha)
        report['index_inputs']={'base':first,'candidate':second,'identical':first==second}
    if a.route_only:
        a.report.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
        return 0
    scoped_paths=set()
    for books in (before[1],after[1]):
        for name in report['books']:
            if name in books:
                scoped_paths |= book_paths(books[name])
    if report['reference_required']:
        from scoped_merge_gate import load_db,gate
        if a.base_db is None or a.candidate_db is None:
            raise ValueError('Reference indices required by route')
        b,c=load_db(a.base_db),load_db(a.candidate_db)
        def canon(path):
            return path if path.startswith('chapters/') else 'chapters/'+path
        ids={d for s in (b,c) for d,(path,_) in s.docs.items() if canon(path) in scoped_paths}
        # The canonical parser explicitly excludes supplements; validate their
        # physical existence and disclose this scope rather than demanding
        # nonexistent document IDs or silently accepting missing chapters.
        bc,bs=catalog_scope(before[1],report['books'],a.base_root)
        cc,cs=catalog_scope(after[1],report['books'],a.candidate_root)
        require_index_coverage(bc,{canon(path) for path,_ in b.docs.values()})
        require_index_coverage(cc,{canon(path) for path,_ in c.docs.values()})
        report['unindexed_supplements']=sorted(bs|cs)
        if report['full']:
            ids |= b.docs.keys()|c.docs.keys()
        if report['alias_delta']:
            ids |= alias_reference_scope(b,c,report['alias_delta'])
        approvals,aliases=migration_inputs(a.base_root,a.candidate_root)
        refs=gate(b,c,ids,approvals=approvals,aliases=aliases)
        report['references']=refs
        if report['unindexed_supplements']:
            report['limitations_supplements']='Declared supplements require separate compilation/asset evidence; not canonical index documents.'
        for s in (b,c):
            for d in refs['reference_scope']:
                if d in s.docs:
                    scoped_paths.add(canon(s.docs[d][0]))
        # Include the entrypoint of each explicitly reached book.
        for books in (before[1],after[1]):
            for book in books.values():
                if scoped_paths & set(book['chapters']+book.get('supplements',[])):
                    scoped_paths.add(book['entrypoint'])
    else:
        report['references']={'required':False,'reason':'No changed reference inputs under conservative routing'}
    report['terminology']=terminology(read_findings(a.base_root),read_findings(a.candidate_root),scoped_paths,report['full'])
    report['passed']=report['terminology']['passed'] and report['references'].get('passed',True)
    report['limitations']=['Explicit references and lexical standards only; required compilation, implicit dependencies, E3/DG-01 and PDF evidence are separate.']
    a.report.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(f"Scoped PR: {'PASS' if report['passed'] else 'FAIL'}, books={len(report['books'])}, full={report['full']}, "
          f"terminology blockers={len(report['terminology']['blocking'])}, "
          f"unrelated existing terminology={len(report['terminology']['unrelated_existing'])}")
    return int(not report['passed'])

if __name__=='__main__':
    raise SystemExit(main())
