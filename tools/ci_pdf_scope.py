#!/usr/bin/env python3
"""Shared, read-only PDF routing. Scope is not proof of a successful build."""
from __future__ import annotations
import argparse
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile

PDF_WORKFLOW_BOOKS = {
    'complex-analysis-i-ch01': ('complex_analysis_i',),
    'algebraic-geometry-final-acceptance': (
        'algebraic_geometry','algebraic_geometry_volume_ii','algebraic_geometry_volume_iii'),
    'measure-theory-global': ('measure_theory',),
    'partial-differential-equations-global': ('partial_differential_equations',),
    'aa-tg-validation': tuple('category_theory linear_algebra abstract_algebra commutative_algebra galois_theory differential_algebra representation_theory lie_algebras'.split()),
    'differential-algebra-validation': ('differential_algebra',),
    'algebraic-topology-global-audit': ('algebraic_topology',),
    'global-geometry-topology-audit': ('algebraic_geometry',),
    'category-theory-ch00': ('category_theory',),
}
# Each comparative workflow compiles the full AT master, and either the
# explicit DG-01..10 projection or the current full DG master.
PAIR_DG_PARTIAL = {'paired-at-dg-cohomology-homology-audit': True,
                   'paired-at-dg-duality-characteristic-audit': False,
                   'paired-at-dg-euler-index-boundary-audit': False,
                   'paired-at-dg-higher-homotopy-hurewicz-audit': True,
                   'paired-at-dg-homotopy-homology-audit': True,
                   'paired-at-dg-morse-homology-audit': False,
                   'paired-at-dg-pontryagin-thom-cobordism-audit': False}
PDF_WORKFLOW_BOOKS.update({w: ('algebraic_topology','differential_geometry_and_topology')
                           for w in PAIR_DG_PARTIAL})
# Analytical workflows retain their audited build order (including the
# bootstrap of cyclic external AUX). Only the PDF block is conditional;
# source regression and migration steps are retained.
PDF_WORKFLOW_BOOKS.update({
    'mathematical_analysis_i': ('mathematical_analysis_i',),
    'mathematical_analysis_ii': ('mathematical_analysis_ii',),
    'functional-analysis-book': ('functional_analysis','distribution_theory','harmonic_analysis',),
    'operator-theory-book': ('operator_theory',),
    'harmonic-analysis-book': ('harmonic_analysis',),
    'functional-analysis-ch29': ('operator_theory',),
    'functional-analysis-ch30': ('operator_theory',),
    'functional-analysis-ch31': ('operator_theory',),
    'functional-analysis-ch32': ('operator_theory',),
    'functional-analysis-ch33': ('operator_theory',),
})
ANALYSIS_WRAPPERS = {
    'mathematical_analysis_i': {"job":"validate","steps":["Install LaTeX","Bootstrap RTPC auxiliary reference context","Generate RTPC external labels","Restore runner ownership of generated TeX files","Compile book"],"unnamed":"normal","always":["Preserve final compilation diagnostics"]},
    'mathematical_analysis_ii': {"job":"validate","steps":["Bootstrap RTPC auxiliary reference context","Generate RTPC external labels","Compile book"],"reader":True,"unnamed":"always_both"},
    'functional-analysis-book': {"job":"full-book","steps":[],"always":["Compile actual master with title and table of contents","Compile distribution theory with AF reference context","Recompile AF after DT reference generation","Compile independent harmonic analysis book","Verify PDF and final diagnostics"],"keepArtifact":True},
    'operator-theory-book': {"job":"compile","steps":["Install TeX","Compile OP","Check final log"],"unnamed":"normal"},
    'harmonic-analysis-book': {"job":"book","steps":["Compile AF reference context","Compile DT reference context","Compile active HA","Verify PDF, dynamic TOC and final log"],"always":["Archive PDF and diagnostics"]},
    'functional-analysis-ch29': {"job":"audit-ch29","steps":["Compile actual OP master","Verify OP diagnostics"],"unnamed":"normal"},
    'functional-analysis-ch30': {"job":"audit-ch30","steps":["Compile actual OP master","Verify OP diagnostics"],"unnamed":"normal"},
    'functional-analysis-ch31': {"job":"audit-ch31","steps":["Compile actual OP master","Check OP diagnostics"],"unnamed":"normal"},
    'functional-analysis-ch32': {"job":"audit-ch32","steps":["Compile actual OP master","Check OP diagnostics"],"unnamed":"normal"},
    'functional-analysis-ch33': {"job":"audit-ch33","steps":["Compile actual OP master","Check OP diagnostics"],"unnamed":"normal"},
}
AM2_READER_INPUTS = {
    'application/backend/figure_preview.py',
    'application/scripts/audit_graph_figure_previews.py',
    'application/scripts/test_audit_figure_png.py',
}
READER_IF = "        if: needs.scope.outputs.reader_required == 'true'\n"
PDF_OR_READER_IF = "        if: needs.scope.outputs.required == 'true' || needs.scope.outputs.reader_required == 'true'\n"
PDF_OR_READER_ARTIFACT_IF = "        if: always() && (needs.scope.outputs.required == 'true' || needs.scope.outputs.reader_required == 'true')\n"
# Existing ME/GMT isolated chapter jobs also validate their complete book(s).
# Their full-master inputs must stay in the scope until evidence reuse is enabled.
ME_GMT_WORKFLOWS = {'measure-theory-ch15-lii-gate', *{f'measure-theory-ch{i}' for i in range(24,31)}}
PDF_WORKFLOW_BOOKS.update({w: ('measure_theory',) if w=='measure-theory-ch15-lii-gate'
                           else ('measure_theory','geometric_measure_theory')
                           for w in ME_GMT_WORKFLOWS})
ME_GMT_STATUS_ENV = "          SCOPE_OUTCOME: ${{ needs.scope.result }}\n          PDF_REQUIRED: ${{ needs.scope.outputs.required }}\n"
ME_GMT_SKIP_STATUS = "              if (context.endswith('-pdf') and outcome == 'skipped'\n                      and os.environ['SCOPE_OUTCOME'] == 'success'\n                      and os.environ['PDF_REQUIRED'] == 'false'):\n                  print(f'{context}: NOT_REQUIRED; no new PDF status published')\n                  continue\n"

# DT10..24 use an explicit prefix projection; DT25 also checks the
# full master. Keep the existing source/label regression separate.
DT_WORKFLOWS = {f'distribution-theory-ch{i:02d}-'+('audit' if i<=21 else 'draft'):i
                for i in range(10,26)}
PDF_WORKFLOW_BOOKS.update({w: ('distribution_theory',) for w in DT_WORKFLOWS})
def projection_count(workflow,book):
    if book=='differential_geometry_and_topology' and PAIR_DG_PARTIAL.get(workflow):
        return 10
    if book=='distribution_theory' and workflow in DT_WORKFLOWS and DT_WORKFLOWS[workflow]<25:
        return DT_WORKFLOWS[workflow]
    return None

# Final group: keep existing integrated output contracts where the job
# checks all generated books. The application acceptance workflow is not a
# canonical-book PDF job and remains an independent global consumer.
FINAL_WRAPPERS = {
    "algebraic-topology-staging-check": {
        "owners": [
            "algebraic_topology"
        ],
        "jobs": [
            [
                "structure",
                "plain"
            ],
            [
                "pdf",
                "pdf"
            ]
        ]
    },
    "graph-and-knot-algorithms": {
        "owners": [
            "graph_and_knot_theory"
        ],
        "jobs": [
            [
                "finite-models",
                "plain"
            ],
            [
                "chapter-pdf",
                "pdf"
            ]
        ]
    },
    "graph-and-knot-global-audit": {
        "owners": [
            "graph_and_knot_theory"
        ],
        "jobs": [
            [
                "structural-audit",
                "plain"
            ],
            [
                "full-book-pdf",
                "reader"
            ]
        ],
        "steps": [
            "Compile the complete book (42 source files) three times"
        ],
        "readerStep": "Render every graph and knot figure through the Atlas standalone renderer"
    },
    "general-topology-chapter": {
        "owners": [
            "general_topology"
        ],
        "jobs": [
            [
                "validate",
                "plain"
            ]
        ],
        "steps": [
            "Build complete book PDF",
            "Build standalone Chapter 01 PDF",
            "Build standalone Chapter 02 PDF",
            "Build standalone Chapter 03 PDF",
            "Build standalone Chapter 04 PDF",
            "Build standalone Chapter 05 PDF",
            "Build standalone Chapter 06 PDF",
            "Build standalone Chapter 07 PDF",
            "Build standalone Chapter 08 PDF",
            "Build standalone Chapter 09 PDF",
            "Build standalone Chapter 10 PDF",
            "Build standalone Chapter 11 PDF",
            "Build standalone Chapter 12 PDF",
            "Build standalone Chapter 13 PDF",
            "Build standalone Chapter 14 PDF",
            "Build standalone Chapter 15 PDF",
            "Build standalone Chapter 16 PDF",
            "Build standalone Chapter 17 PDF",
            "Build standalone Chapter 18 PDF",
            "Build standalone Chapter 19 PDF",
            "Build standalone Chapter 20 PDF",
            "Build standalone Chapter 21 PDF",
            "Build standalone Chapter 22 PDF",
            "Build standalone Chapter 23 PDF",
            "Build standalone Chapter 24 PDF",
            "Build standalone Chapter 25 PDF",
            "Build standalone Chapter 26 PDF",
            "Check PDF and LaTeX log"
        ],
        "always": [
            "Upload compiled chapter PDF"
        ]
    },
    "linear-algebra-chapter": {
        "owners": [
            "linear_algebra",
            "control_theory"
        ],
        "jobs": [
            [
                "compile-and-validate",
                "plain"
            ]
        ],
        "steps": [
            "Install TeX",
            "Compile AL then TS until auxiliary files stabilize",
            "Verify compilation artifact and unresolved references",
            "Verify control theory compilation",
            "Export latest audited chapter as a standalone PDF",
            "Upload standalone current chapter PDF",
            "Export latest control theory chapter",
            "Upload standalone control theory chapter"
        ],
        "conditional": [
            "Export revised chapter 14 PDF",
            "Upload revised chapter 14 PDF"
        ]
    },
    "logic-and-set-theory-chapter": {
        "owners": [
            "logic_and_set_theory",
            "model_theory",
            "metamathematics",
            "nonclassical_logic"
        ],
        "jobs": [
            [
                "validate-chapters",
                "plain"
            ]
        ],
        "steps": [
            "Compile logic and set theory PDF (first pass)",
            "Compile model theory PDF",
            "Compile metamathematics PDF",
            "Recompile logic and set theory with model theory references",
            "Recompile model theory with cross-book references",
            "Recompile metamathematics with cross-book references",
            "Compile general_topology AUX for nonclassical logic",
            "Compile measure_theory AUX for nonclassical logic",
            "Compile nonclassical logic with external references",
            "Check all four compiled PDFs and logs"
        ],
        "always": [
            "Archive logic and set theory PDF and log"
        ]
    },
    "nonclassical-logic-book": {
        "owners": [
            "nonclassical_logic"
        ],
        "jobs": [
            [
                "validate-ncl",
                "plain"
            ]
        ],
        "steps": [
            "Prepare logic and set theory references",
            "Prepare model theory references",
            "Prepare general topology references",
            "Prepare measure theory references",
            "Compile nonclassical logic PDF",
            "Validate final NCL PDF and log"
        ],
        "always": [
            "Archive NCL PDF and log"
        ]
    },
    "probability-xr-hyper": {
        "owners": [
            "probability_volume_i",
            "probability_volume_ii",
            "probability_volume_iii",
            "probability_volume_iv"
        ],
        "jobs": [
            [
                "latex-xr-hyper",
                "pdf"
            ]
        ]
    }
}
PDF_WORKFLOW_BOOKS.update({w: tuple(spec['owners']) for w,spec in FINAL_WRAPPERS.items()})
GLOBAL_APP_WORKFLOW = '.github/workflows/mathematical-library-app.yml'
# Execution order is the existing fixed-point order. The selected targets
# and their actual candidate AUX producers are distinct in the report.
AUX_EXECUTION_BOOKS = {
    'aa-tg-validation': PDF_WORKFLOW_BOOKS['aa-tg-validation'],
    'differential-algebra-validation': tuple('category_theory abstract_algebra commutative_algebra galois_theory differential_algebra representation_theory'.split()),
}
# Actual PDF-job inputs outside the canonical TeX/corpus sources. Regression
# and resolver inputs are handled independently; they do not justify PDF.
PDF_AUX_INPUTS = {
    'tools/measure_theory_pdf_preflight.py': {'measure_theory'},
    'application/scripts/verify_probability_aux.py': {'probability_volume_i','probability_volume_ii','probability_volume_iii','probability_volume_iv'},
    'tools/export_linear_algebra_chapter_pdf.py': {'linear_algebra','control_theory'},
    'tools/tests/test_graph_and_knot_global.py': {'graph_and_knot_theory'},
}
# Exact scope wrappers. A change to the original execution body or trigger
# is never excused as a wrapper-only migration.
SCOPE_JOB = '''  scope:
    uses: ./.github/workflows/ci-pdf-scope.yml
    with:
      workflow: WORKFLOW
'''
NEEDS = '    needs: scope\n'
JOB_IF = "    if: needs.scope.outputs.required == 'true'\n"
STEP_IF = "        if: needs.scope.outputs.required == 'true'\n"
ARTIFACT_IF = "        if: always() && needs.scope.outputs.required == 'true'\n"
MATRIX = '      matrix:\n        book: ${{ fromJSON(needs.scope.outputs.books) }}\n'

PAIR_AT_IF = "        if: contains(fromJSON(needs.scope.outputs.books), 'algebraic_topology')\n"
PAIR_AT_ARTIFACT_IF = "        if: always() && contains(fromJSON(needs.scope.outputs.books), 'algebraic_topology')\n"
PAIR_DG_IF = "    if: contains(fromJSON(needs.scope.outputs.books), 'differential_geometry_and_topology')\n"

def scope_block(workflow):
    if workflow not in PDF_WORKFLOW_BOOKS:
        raise ValueError('Unregistered PDF workflow: '+workflow)
    return SCOPE_JOB.replace('WORKFLOW',workflow)

def execution_body(source, workflow):
    """Undo only the exact, tested wrapper shape, not arbitrary job edits."""
    prefix,sep,body=source.partition('\njobs:\n')
    if not sep:
        return None
    if not body.startswith('  scope:\n'):
        return source if '\n  scope:\n' not in body else None
    block=scope_block(workflow)
    if not body.startswith(block):
        return None
    body=body[len(block):]
    def once(old,new):
        nonlocal body
        if body.count(old)!=1:
            raise ValueError('Unexpected workflow wrapper')
        body=body.replace(old,new,1)
    try:
        if workflow=='complex-analysis-i-ch01':
            once('  az1-ch01:\n'+NEEDS,'  az1-ch01:\n')
            for name in ('Install TeX','Compile current AZ I volume to stable auxiliary files'):
                once('      - name: '+name+'\n'+STEP_IF,'      - name: '+name+'\n')
            once('      - name: Upload current PDF and evidence\n'+ARTIFACT_IF,
                 '      - name: Upload current PDF and evidence\n        if: always()\n')
        elif workflow=='algebraic-geometry-final-acceptance':
            once('  resolver:\n'+NEEDS,'  resolver:\n')
            once('  compile:\n'+NEEDS+JOB_IF,'  compile:\n')
            once(MATRIX,'      matrix:\n        book: ['+', '.join(PDF_WORKFLOW_BOOKS[workflow])+']\n')
        elif workflow=='measure-theory-global':
            once('  regressions:\n'+NEEDS,'  regressions:\n')
            once('  pdf:\n'+NEEDS+JOB_IF,'  pdf:\n')
        elif workflow=='partial-differential-equations-global':
            once('  full-book:\n'+NEEDS+JOB_IF,'  full-book:\n')
        elif workflow in AUX_EXECUTION_BOOKS:
            job,step=('validate','Compile until auxiliary files stabilize') if workflow=='aa-tg-validation' else ('da','Compile DA and its auxiliary-file dependency closure')
            once('  '+job+':\n'+NEEDS,'  '+job+':\n')
            once('      - name: Install TeX\n'+STEP_IF,'      - name: Install TeX\n')
            once('      - name: '+step+'\n'+STEP_IF+"        env:\n          SCOPE_BOOKS: ${{ join(fromJSON(needs.scope.outputs.books), ' ') }}\n",'      - name: '+step+'\n')
            old='for book in '+' '.join(AUX_EXECUTION_BOOKS[workflow])+'; do'
            expected=3 if workflow=='aa-tg-validation' else 2
            if body.count('for book in $SCOPE_BOOKS; do')!=expected:
                return None
            body=body.replace('for book in $SCOPE_BOOKS; do',old)
        elif workflow=='algebraic-topology-global-audit':
            once('  validate-complete-book:\n'+NEEDS,'  validate-complete-book:\n')
            for name in ('Install TeX and PDF inspection utilities','Triple-compile the ACTUAL full book with TOP-00'):
                once('      - name: '+name+'\n'+STEP_IF,'      - name: '+name+'\n')
        elif workflow=='global-geometry-topology-audit':
            once('  audit-unmerged-volumes:\n'+NEEDS,'  audit-unmerged-volumes:\n')
            once('  compile-AG-book-with-canonical-shared-proofs:\n'+NEEDS+JOB_IF,
                 '  compile-AG-book-with-canonical-shared-proofs:\n')
        elif workflow=='category-theory-ch00':
            once('  validate:\n'+NEEDS,'  validate:\n')
            for name in ('Compile full book','Verify references and PDF'):
                once('      - name: '+name+'\n'+STEP_IF,'      - name: '+name+'\n')
            once('      - uses: actions/upload-artifact@v4\n'+ARTIFACT_IF,
                 '      - uses: actions/upload-artifact@v4\n        if: always()\n')
        elif workflow in ME_GMT_WORKFLOWS:
            once('  tests:\n'+NEEDS,'  tests:\n')
            once('  pdf:\n'+NEEDS+JOB_IF,'  pdf:\n')
            once('    needs: [tests, pdf, scope]\n','    needs: [tests, pdf]\n')
            once(ME_GMT_STATUS_ENV,'')
            once(ME_GMT_SKIP_STATUS,'')
        elif workflow in DT_WORKFLOWS:
            n=DT_WORKFLOWS[workflow]
            job=f'audit-dt{n:02d}'
            once('  '+job+':\n'+NEEDS,'  '+job+':\n')
            steps=['Compile AF reference context',f'Compile DT-{n:02d} with DT preamble',
                   'Validate PDF and final LaTeX log']
            artifacts=[f'Archive DT-{n:02d} PDF and diagnostics']
            if n==25:
                steps+=['Compile full DT book','Validate full DT diagnostics']
                artifacts+=['Archive full DT PDF and diagnostics']
            for name in steps:
                once('      - name: '+name+'\n'+STEP_IF,'      - name: '+name+'\n')
            for name in artifacts:
                once('      - name: '+name+'\n'+ARTIFACT_IF,
                     '      - name: '+name+'\n        if: always()\n')
        elif workflow in FINAL_WRAPPERS:
            spec=FINAL_WRAPPERS[workflow]
            for job,kind in spec['jobs']:
                guard={'plain':'','pdf':JOB_IF,'reader':"    if: needs.scope.outputs.required == 'true' || needs.scope.outputs.reader_required == 'true'\n"}[kind]
                once('  '+job+':\n'+NEEDS+guard,'  '+job+':\n')
            for name in spec.get('steps',[]):
                once('      - name: '+name+'\n'+STEP_IF,'      - name: '+name+'\n')
            for name in spec.get('always',[]):
                once('      - name: '+name+'\n'+ARTIFACT_IF,
                     '      - name: '+name+'\n        if: always()\n')
            for name in spec.get('conditional',[]):
                old="        if: contains(github.event.head_commit.message, 'LA-14')\n"
                new="        if: needs.scope.outputs.required == 'true' && contains(github.event.head_commit.message, 'LA-14')\n"
                once('      - name: '+name+'\n'+new,'      - name: '+name+'\n'+old)
            if 'readerStep' in spec:
                name=spec['readerStep']
                once('      - name: '+name+'\n'+READER_IF,'      - name: '+name+'\n')
        elif workflow in ANALYSIS_WRAPPERS:
            spec=ANALYSIS_WRAPPERS[workflow]
            job=spec['job']
            once('  '+job+':\n'+NEEDS,'  '+job+':\n')
            for name in spec.get('steps',[]):
                once('      - name: '+name+'\n'+STEP_IF,'      - name: '+name+'\n')
            for name in spec.get('always',[]):
                once('      - name: '+name+'\n'+ARTIFACT_IF,
                     '      - name: '+name+'\n        if: always()\n')
            if spec.get('reader'):
                once('      - name: Install LaTeX\n'+PDF_OR_READER_IF,'      - name: Install LaTeX\n')
                once('      - name: Compile every AM2 TikZ figure with the Atlas reader renderer\n'+READER_IF,
                     '      - name: Compile every AM2 TikZ figure with the Atlas reader renderer\n')
            if spec.get('unnamed')=='normal':
                once('      - uses: actions/upload-artifact@v4\n'+STEP_IF,
                     '      - uses: actions/upload-artifact@v4\n')
            elif spec.get('unnamed')=='always_both':
                once('      - uses: actions/upload-artifact@v4\n'+PDF_OR_READER_ARTIFACT_IF,
                     '      - uses: actions/upload-artifact@v4\n        if: always()\n')
        elif workflow in PAIR_DG_PARTIAL:
            once('  compile-reviewed-pair-with-prerequisite-chapters:\n'+NEEDS,
                 '  compile-reviewed-pair-with-prerequisite-chapters:\n')
            for name in ('Install LaTeX and PDF inspection utilities',
                         'Copy canonical AT master with current chapter order',
                         'Triple-compile LaTeX and require stable, resolved references'):
                once('      - name: '+name+'\n'+PAIR_AT_IF,'      - name: '+name+'\n')
            once('      - name: Upload PDF and compilation logs\n'+PAIR_AT_ARTIFACT_IF,
                 '      - name: Upload PDF and compilation logs\n        if: always()\n')
            dg='compile-DG-01-10-prerequisites' if PAIR_DG_PARTIAL[workflow] else 'compile-DG-01-20-source-book'
            once('  '+dg+':\n'+NEEDS+PAIR_DG_IF,'  '+dg+':\n')
        else:
            return None
    except ValueError:
        return None
    return prefix+sep+body

def wrapper_only(before,after,workflow):
    a,b=execution_body(before,workflow),execution_body(after,workflow)
    return a is not None and b is not None and a==b

# Literal source closure supplements the canonical catalog. It deliberately
# does not equate every mathematical atlasref with a TeX build dependency.
TEX_COMMAND = re.compile(r'\\(input|include|externaldocument)\b')
TEX_ARG = re.compile(r'\s*(?:\[[^\]\r\n]*\]\s*)?\{([^{}]+)\}')
DYNAMIC_READ = re.compile(r'\\(?:openin|read|scantokens|directlua|write18|InputIfFileExists|IfFileExists)\b')

def literal_tex_inputs(root, book, books, mask, partial_chapters=None):
    """Static direct/imported TeX sources, including external AUX producers.

    The repository compiles from books/pl. Unknown dynamic input is surfaced;
    no claim is made that static scanning replaces recorder evidence.
    """
    root=root.resolve()
    todo=[]
    dependencies=set()
    uncertainty=[]
    seen_books=set()
    drivers={Path(b['entrypoint']).stem: name for name,b in books.items()}
    def add_book(name):
        if name in seen_books:
            return
        seen_books.add(name)
        b=books[name]
        if name==book and partial_chapters is not None:
            todo.extend([b['entrypoint'],*partial_chapters])
        else:
            todo.extend([b['entrypoint'],*b['chapters'],*b.get('supplements',[])])
    add_book(book)
    while todo:
        path=todo.pop()
        if path in dependencies:
            continue
        dependencies.add(path)
        source=root/path
        if not source.is_file() or source.is_symlink():
            uncertainty.append(f'{path}:missing_or_symlink')
            continue
        if source.suffix!='.tex':
            continue
        body=mask(source.read_text(encoding='utf-8-sig'))
        if partial_chapters is not None and path==books[book]['entrypoint']:
            pieces=re.split(r'(?m)^\\begin\{document\}',body,maxsplit=1)
            if len(pieces)!=2:
                uncertainty.append(f'{path}:missing_document_boundary')
            body=pieces[0]
        for m in TEX_COMMAND.finditer(body):
            arg=TEX_ARG.match(body,m.end())
            if not arg:
                uncertainty.append(f'{path}:{m.group(1)}:nonliteral')
                continue
            raw=arg[1].strip()
            if any(c in raw for c in ('\\','#','{','}')):
                uncertainty.append(f'{path}:{m.group(1)}:dynamic')
                continue
            if m.group(1)=='externaldocument':
                name=drivers.get(Path(raw).stem)
                if name is None:
                    uncertainty.append(f'{path}:externaldocument:{raw}')
                else:
                    add_book(name)
                continue
            p=(root/'books/pl'/raw).resolve()
            if not p.suffix:
                p=p.with_suffix('.tex')
            if not p.is_relative_to(root) or not p.is_file():
                uncertainty.append(f'{path}:{m.group(1)}:{raw}')
                continue
            todo.append(p.relative_to(root).as_posix())
        for m in DYNAMIC_READ.finditer(body):
            # A literal existence probe for a known book's AUX has a
            # declared producer, not an unknown filesystem dependency.
            # Both branches are still scanned by TEX_COMMAND above.
            if m.group(0)==r'\IfFileExists':
                arg=TEX_ARG.match(body,m.end())
                if arg and re.fullmatch(r'[A-Za-z0-9_]+\.aux',arg[1]):
                    name=drivers.get(Path(arg[1]).stem)
                    if name is not None:
                        add_book(name)
                        continue
            uncertainty.append(f'{path}:dynamic_file_read')
    return {'paths':sorted(dependencies),'uncertainty':sorted(set(uncertainty)),
            'aux_producers':sorted(seen_books-{book})}

def decision(report,workflow,imports=None):
    if workflow not in PDF_WORKFLOW_BOOKS:
        raise ValueError('Unregistered PDF workflow')
    if not report.get('scope_resolved'):
        raise ValueError('Unresolved central scope: '+', '.join(report.get('unclassified_paths',[])))
    changed=set(report['changed_paths'])
    selected=set(report['compile_books'])
    imports=imports or {}
    reasons={}
    for book in PDF_WORKFLOW_BOOKS[workflow]:
        partial=projection_count(workflow,book) is not None
        if book in selected and not partial:
            reasons[book]=['central_compile_scope']
            continue
        evidence=imports.get(book)
        if evidence is None:
            raise ValueError('Missing source closure for '+book)
        hit=changed & set(evidence['paths'])
        if partial:
            # The generated DG01..10 driver reads only the original preamble
            # and the ten literal sources. A change to the master after its
            # document boundary does not by itself invalidate this PDF.
            if evidence.get('partial_preamble_identical') is True:
                hit.discard('books/pl/'+book+'.tex')
            own='.github/workflows/'+workflow+'.yml'
            if own in changed and report.get('classification_reasons',{}).get(own)!='pdf_routing_wrapper_only':
                hit.add(own)
            hit.update(p for p in changed if p.startswith(('latex/pl/','shared/pl/')))
            if book in selected and 'catalog/books.json' in changed and not evidence.get('partial_inputs_identical',False):
                hit.add('catalog/books.json')
        if hit:
            reasons[book]=sorted(hit)
            continue
        # Unknown TeX inputs cannot justify skipping an affected source.
        # Reviewed noncompile archive inputs are not active TeX sources.
        tex_changes={p for p in changed if p.endswith(('.tex','.sty','.cls','.bib'))}
        tex_changes-=set(report.get('reviewed_noncompile_paths',[]))
        if tex_changes and evidence['uncertainty']:
            raise ValueError('Unresolved TeX input closure for '+book+': '+str(evidence['uncertainty'][:8]))
    targets=[b for b in PDF_WORKFLOW_BOOKS[workflow] if b in reasons]
    required=set(targets)
    if workflow in AUX_EXECUTION_BOOKS:
        for book in targets:
            evidence=imports.get(book)
            if evidence is None:
                raise ValueError('Missing AUX closure for '+book)
            if evidence['uncertainty']:
                raise ValueError('Unresolved AUX build closure for '+book+': '+str(evidence['uncertainty'][:8]))
            required.update(evidence.get('candidate_aux_producers',evidence['aux_producers']))
        allowed=AUX_EXECUTION_BOOKS[workflow]
        if required-set(allowed):
            raise ValueError('AUX producers outside reviewed execution group: '+str(sorted(required-set(allowed))))
        books=[b for b in allowed if b in required]
    else:
        books=targets
    return {'workflow':workflow,'required':bool(books),'books':books,'targets':targets,
            'aux_only':sorted(set(books)-set(targets)),'reasons':reasons,
            'reader_required':workflow in {'mathematical_analysis_ii','graph-and-knot-global-audit'} and
                (bool(books) or bool(changed & AM2_READER_INPUTS)),
            'source_closure':imports,
            'limitations':['Static source closure; dynamic and toolchain dependencies require separate evidence.',
                           'Routing only; no PDF or audit status is awarded.']}

def collect_imports(base_root,candidate_root,workflow):
    from ci_scope_router import catalog
    # Parser is stdlib-only; its version is itself an input to central routing.
    sys.path.insert(0,str(candidate_root/'application'))
    from backend.latex_parser import masked_source
    merged={}
    projections={}
    for root in (base_root,candidate_root):
        _,books=catalog(root)
        for book in PDF_WORKFLOW_BOOKS[workflow]:
            if book not in books:
                raise ValueError('Missing catalog book: '+book)
            partial=None
            count=projection_count(workflow,book)
            if count is not None:
                source=(root/'.github/workflows'/f'{workflow}.yml').read_text(encoding='utf-8')
                partial=re.findall(r'(?m)^\s*\\input\{\.\./\.\./(chapters/pl/'+re.escape(book)+r'/[^{}]+\.tex)\}',source)
                if len(partial)!=count or len(set(partial))!=count or [Path(p).name[:2] for p in partial]!=[f'{i:02}' for i in range(1,count+1)]:
                    raise ValueError('Unexpected chapter projection in '+workflow)
                driver=(root/books[book]['entrypoint']).read_text(encoding='utf-8-sig')
                pieces=re.split(r'(?m)^\\begin\{document\}',driver,maxsplit=1)
                if len(pieces)!=2:
                    raise ValueError('Missing preamble boundary')
                projections.setdefault(book,[]).append((partial,pieces[0]))
            x=literal_tex_inputs(root,book,books,masked_source,partial_chapters=partial)
            old=merged.get(book,{'paths':[],'uncertainty':[],'aux_producers':[]})
            merged[book]={k:sorted(set(old.get(k,[]))|set(x[k])) for k in x}
            if root==candidate_root:
                merged[book]['candidate_aux_producers']=x['aux_producers']
    for book,pair in projections.items():
        if len(pair)!=2:
            raise ValueError('Missing pinned chapter projection')
        merged[book]['partial_inputs_identical']=pair[0][0]==pair[1][0]
        merged[book]['partial_preamble_identical']=pair[0][1]==pair[1][1]
    return merged

def git(root,*args):
    return subprocess.check_output(['git','-C',str(root),*args],text=True).strip()

def event_base(root,workflow,event,head,before,event_base,base_ref,pr_head):
    from validate_ci_request import validate
    if git(root,'rev-parse','HEAD')!=head:
        raise ValueError('Checkout is not event SHA')
    if event=='workflow_dispatch':
        return None
    if event=='push':
        if not re.fullmatch(r'[0-9a-f]{40}',before) or before=='0'*40:
            raise ValueError('Missing push base SHA')
        git(root,'merge-base','--is-ancestor',before,head)
        if validate(root,workflow,before,head)['mode']=='explicit_request':
            return None
        return before
    if event=='pull_request':
        parents=git(root,'rev-list','--parents','-n','1',head).split()
        if len(parents)!=3 or parents[2]!=pr_head:
            raise ValueError('Unexpected PR merge tree')
        base=parents[1]
        git(root,'merge-base','--is-ancestor',event_base,base)
        git(root,'merge-base','--is-ancestor',base,'refs/remotes/origin/'+base_ref)
        return base
    raise ValueError('Unsupported event '+event)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--workflow',choices=PDF_WORKFLOW_BOOKS,required=True)
    p.add_argument('--report',type=Path,required=True)
    p.add_argument('--route-report',type=Path,required=True)
    p.add_argument('--output',type=Path)
    p.add_argument('--base-root',type=Path)
    p.add_argument('--candidate-root',type=Path,default=Path('.'))
    a=p.parse_args()
    root=a.candidate_root.resolve()
    try:
        if a.base_root:
            # Offline replay consumes an already recorded historical route.
            if a.output:
                raise ValueError('Historical replay cannot emit production outputs')
            report=json.loads(a.route_report.read_text())
            if git(a.base_root,'rev-parse','HEAD')!=report['base_sha'] or git(root,'rev-parse','HEAD')!=report['candidate_sha']:
                raise ValueError('Historical route SHA mismatch')
            result=decision(report,a.workflow,collect_imports(a.base_root,root,a.workflow))
        else:
            head=os.environ['GITHUB_SHA']
            base=event_base(root,a.workflow,os.environ['GITHUB_EVENT_NAME'],head,
                            os.environ.get('CI_BEFORE',''),os.environ.get('EVENT_BASE',''),
                            os.environ.get('BASE_REF',''),os.environ.get('PR_HEAD',''))
            if base is None:
                result={'workflow':a.workflow,'required':True,'books':list(AUX_EXECUTION_BOOKS.get(a.workflow,PDF_WORKFLOW_BOOKS[a.workflow])),
                        'reasons':{'explicit':'validated manual or marker request'},
                        'reader_required':a.workflow in {'mathematical_analysis_ii','graph-and-knot-global-audit'}}
            else:
                with tempfile.TemporaryDirectory() as tmp:
                    old=Path(tmp)/'base'
                    git(root,'worktree','add','--detach',str(old),base)
                    try:
                        subprocess.run([sys.executable,str(Path(__file__).with_name('ci_scope_router.py')),
                            '--base-root',str(old),'--candidate-root',str(root),'--base-sha',base,
                            '--candidate-sha',head,'--route-only','--report',str(a.route_report.resolve())],check=True)
                        report=json.loads(a.route_report.read_text())
                        result=decision(report,a.workflow,collect_imports(old,root,a.workflow))
                    finally:
                        git(root,'worktree','remove','--force',str(old))
        a.report.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
        print(json.dumps({k:v for k,v in result.items() if k!='source_closure'},ensure_ascii=False))
        if a.output:
            with a.output.open('a') as f:
                f.write('required='+str(result['required']).lower()+'\n')
                f.write('books='+json.dumps(result['books'],separators=(',',':'))+'\n')
                f.write('reader_required='+str(result.get('reader_required',False)).lower()+'\n')
    except (ValueError,OSError,subprocess.CalledProcessError) as e:
        a.report.write_text(json.dumps({'workflow':a.workflow,'scope_resolved':False,'error':str(e)},indent=2)+'\n')
        raise
if __name__=='__main__':
    main()
