"""Tests of read-only project generation, provenance, references and output archive."""
import io
import json
import sqlite3
import unittest
import zipfile
from fastapi.testclient import TestClient
from backend.api import app, ROOT
from backend.generator import GenerationError, project_files, zip_project, deduplicate_fragments, Fragment


class GeneratorTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.con=sqlite3.connect(ROOT/'data'/'biblioteka.db');cls.con.row_factory=sqlite3.Row
        cls._client_context=TestClient(app)
        cls.client=cls._client_context.__enter__()

    @classmethod
    def tearDownClass(cls):
        cls.con.close()
        cls._client_context.__exit__(None,None,None)

    def test_module_keeps_exact_source(self):
        files,report=project_files(self.con,['ALG-09'],[],'Analiza zesp.')
        self.assertEqual(report['references_external'],5)
        self.assertEqual(len(report['external_targets']),4)
        self.assertIn('ext-ALG-05-ch:ga5-rozdmuchania',files['rozdzialy/ALG-09.tex'].decode())
        self.assertIn('\\externaldocument[ext-ALG-05-]{aux/ALG-05}',files['main.tex'].decode())
        self.assertNotIn('\\externaldocument[ext-ALG-09-]',files['main.tex'].decode())
        self.assertTrue(files['aux/ALG-05.tex'].startswith(b'%'))
        self.assertEqual(report['source_sha256']['ALG-09'],self.con.execute('SELECT sha256 FROM documents WHERE id=?',('ALG-09',)).fetchone()[0])

    def test_da_aa_prefixed_reference_generation(self):
        files,report=project_files(self.con,['DA-02'],[],'DA')
        self.assertIn(r'\ref{ext-AA-09-aa:def:pierscien}',files['rozdzialy/DA-02.tex'].decode())
        self.assertIn(r'\externaldocument[ext-AA-09-]{aux/AA-09}',files['main.tex'].decode())
        self.assertIn(r'\label{aa:def:pierscien}',files['aux/AA-09.tex'].decode())
        self.assertIn(r'\ref{ext-AP-01-aa:def:ideal-radical}',files['rozdzialy/DA-02.tex'].decode())
        self.assertIn(r'\externaldocument[ext-AP-01-]{aux/AP-01}',files['main.tex'].decode())
        self.assertIn(r'\label{aa:def:ideal-radical}',files['aux/AP-01.tex'].decode())
        self.assertIn(r'\ref{ext-AP-02-aa:def:localization}',files['rozdzialy/DA-02.tex'].decode())
        self.assertNotIn(r'\ref{ext-AA-09-AA-aa:def:pierscien}',files['rozdzialy/DA-02.tex'].decode())
        files,_=project_files(self.con,['DA-02','AA-09'],[],'DA i AA')
        self.assertIn(r'\ref{aa:def:pierscien}',files['rozdzialy/DA-02.tex'].decode())

    def test_fragment_not_entire_chapter(self):
        eid='ALG-09/proof/0004'
        files,report=project_files(self.con,[],[eid],'Proba')
        self.assertEqual(report['fragments']['ALG-09'],[eid])
        self.assertEqual(report['references_external'],1)
        self.assertEqual(report['external_targets'],{'ALG-09':['tw:ga9-gaga']})
        content=files['rozdzialy/ALG-09.tex'].decode()
        self.assertIn('\\ref{ext-ALG-09-tw:ga9-gaga}',content)
        self.assertNotIn('\\chapter{Geometria algebraiczna',content)
        self.assertIn('\\externaldocument[ext-ALG-09-]{aux/ALG-09}',files['main.tex'].decode())

    def test_section_includes_its_nested_objects(self):
        eid='label:sec:ga9-analityczne'
        files,report=project_files(self.con,[],[eid],'Proba')
        self.assertIn('\\section{Zbiory analityczne',files['rozdzialy/ALG-09.tex'].decode())
        self.assertEqual(report['references_external'],3)

    def test_overlap_within_parent_suppressed(self):
        x=deduplicate_fragments([Fragment(0,200,'parent'),Fragment(30,100,'child')]);self.assertEqual(len(x),1)
        with self.assertRaises(GenerationError):deduplicate_fragments([Fragment(0,100,'a'),Fragment(90,200,'b')])

    def test_duplicate_module_entity_module_wins(self):
        files,r=project_files(self.con,['ALG-09'],['ALG-09/proof/0004'],'Test')
        self.assertFalse(r['fragments'])
        self.assertEqual(len(r['whole_modules']),1)

    def test_selection_closure(self):
        # A first-hop closure can expose additional references from the newly
        # included chapters; its total external count need not decrease.
        # Check the precise boundary of the selected modules instead.
        initial = 'ALG-09'
        original_targets = {row[0] for row in self.con.execute(
            "SELECT DISTINCT target_document FROM references_tex "
            "WHERE source_document=? AND target_document IS NOT NULL AND command!='atlasref'",
            (initial,))}
        expected_modules = {initial} | original_targets
        files,report=project_files(self.con,[initial],[],'Próba',closure_depth=1)
        self.assertIn('ALG-05',report['modules'])
        self.assertEqual(set(report['modules']),expected_modules)
        expected_external = {}
        expected_count = 0
        for module in expected_modules:
            for row in self.con.execute(
                "SELECT target_document,target_label FROM references_tex "
                "WHERE source_document=? AND target_document IS NOT NULL AND command!='atlasref'",
                (module,)):
                target, label = row
                if target not in expected_modules:
                    expected_external.setdefault(target,set()).add(label)
                    expected_count += 1
        self.assertEqual(report['external_targets'],
                         {m:sorted(labels) for m,labels in expected_external.items()})
        self.assertEqual(report['references_external'],expected_count)
        for target in expected_external:
            self.assertIn(f'aux/{target}.tex',files)
        for target in expected_modules:
            self.assertNotIn(f'aux/{target}.tex',files)

    def test_unknown_module_or_entity_rejected(self):
        with self.assertRaises(GenerationError):project_files(self.con,['../main'],[],'Bad')
        with self.assertRaises(GenerationError):project_files(self.con,[],['non-existent'],'Bad')
        with self.assertRaises(GenerationError):project_files(self.con,[],[],'Bad')

    def test_retired_volume_references_in_full_index(self):
        # All original BT labels are frozen independently of the AA source.
        bt = (
            "tw:banach-tarski",
            "def:grupa-wolna",
            "lem:stos",
            "tw:redukcja",
            "wn:redukcja-iloczyn",
            "st:grupa-slow",
            "tw:uniwersalnosc",
            "st:przeliczalnosc-f2",
            "def:rownorozklad",
            "lem:skladanie",
            "eq:3-1",
            "def:paradoksalny",
            "wn:przenoszenie",
            "lem:lancuch",
            "eq:4-1",
            "lem:pierwsza-litera",
            "eq:4-2",
            "tw:cztery-kawalki",
            "eq:4-3",
            "eq:4-4",
            "subsec:so3",
            "lem:os-obrotu",
            "eq:5-1",
            "eq:5-2",
            "eq:5-3",
            "eq:5-4",
            "eq:5-5",
            "eq:5-6",
            "lem:liczniki",
            "eq:5-7",
            "tw:wolne-obroty",
            "eq:6-1",
            "lem:wyjatkowy",
            "lem:wspolrzedne-orbitowe",
            "eq:6-2",
            "tw:paradoksalnosc-x",
            "lem:nieprzeliczalnosc",
            "lem:obrot-rozdzielajacy",
            "eq:7-1",
            "tw:pelna-sfera",
            "eq:7-2",
            "eq:7-3",
            "lem:stozki",
            "wn:kula-bez-srodka",
            "eq:8-1",
            "lem:wchloniecie-srodka",
            "eq:8-2",
            "eq:8-3",
            "wn:dowolna-kula",
            "st:niemierzalnosc",
        )
        expected = dict.fromkeys(bt, 'AA-07')
        expected.update({
            "eq:trace-norm": "DA-01",
            "eq:liouville": "DA-03",
            "eq:hyperexp": "DA-04",
            "eq:elliptic-liouville": "DA-04",
            "eq:airy-riccati": "DA-05",
        })
        self.assertEqual(len(expected), 55)
        self.assertFalse(self.con.execute(
            "SELECT id FROM documents WHERE id GLOB 'BT-*' OR id GLOB 'GA-*'"
        ).fetchall())
        stale = self.con.execute(
            "SELECT source_document,line,target_label FROM references_tex "
            "WHERE target_label GLOB 'BT-[0-9][0-9]::*' "
            "OR target_label GLOB 'GA-[0-9][0-9]::*' "
            "OR target_document GLOB 'BT-*' OR target_document GLOB 'GA-*'"
        ).fetchall()
        self.assertEqual([tuple(row) for row in stale], [])
        good = {'resolved', 'external_resolved', 'alias_resolved', 'included_resolved'}
        for label, owner in expected.items():
            with self.subTest(label=label, owner=owner):
                rows = self.con.execute(
                    "SELECT document_id FROM label_occurrences "
                    "WHERE name=? AND document_id=?", (label, owner)
                ).fetchall()
                self.assertEqual([row[0] for row in rows], [owner])
                # A bare generic label can also belong to a different book.
                # Require the canonical owner for qualified and AA-local links;
                # for globally unique names also check all external bare links.
                owners = self.con.execute(
                    "SELECT document_id FROM label_occurrences WHERE name=? "
                    "UNION SELECT document_id FROM included_label_origins WHERE name=?",
                    (label, label)
                ).fetchall()
                unique = {row[0] for row in owners} == {owner}
                refs = self.con.execute(
                    "SELECT source_document,line,target_label,target_document,status "
                    "FROM references_tex WHERE target_label=? OR target_label=?",
                    (label, owner + '::' + label)
                ).fetchall()
                for source, line, target, resolved, status in refs:
                    if unique or source == owner or target == owner + '::' + label:
                        self.assertIn(status, good, (source, line, target))
                        self.assertEqual(resolved, owner, (source, line, target))

    def test_retired_volume_preambles_are_not_available(self):
        from backend.generator import PROJECT_TEMPLATE_KEYS
        for key in ('BT', 'GA'):
            with self.subTest(key=key):
                self.assertNotIn(key, PROJECT_TEMPLATE_KEYS)
                self.assertNotIn(key, PROJECT_TEMPLATE_KEYS.values())
                self.assertFalse((ROOT / 'config' / 'preambles' / (key + '.tex')).exists())

    def test_retired_banach_tarski_labels_resolve_in_abstract_algebra(self):
        for label in ('tw:banach-tarski', 'subsec:so3'):
            with self.subTest(label=label):
                response = self.client.get('/api/labels/'+label, params={'source_document':'AA-07'})
                self.assertEqual(response.status_code, 200, response.text)
                self.assertEqual(response.json()['document_id'], 'AA-07')
        self.assertEqual(self.client.post('/api/generate/manifest', json={'modules':['BT-00']}).status_code,422)

    def test_historical_galois_labels_resolve_in_differential_algebra(self):
        targets = {
            'eq:trace-norm':'DA-01',
            'eq:liouville':'DA-03',
            'eq:hyperexp':'DA-04',
            'eq:elliptic-liouville':'DA-04',
            'eq:airy-riccati':'DA-05',
        }
        for label, module in targets.items():
            with self.subTest(label=label):
                response = self.client.get('/api/labels/'+label, params={'source_document':module})
                self.assertEqual(response.status_code, 200, response.text)
                self.assertEqual(response.json()['document_id'], module)
        for module in ('GA-00', 'GA-09'):
            with self.subTest(module=module):
                response = self.client.post('/api/generate/manifest', json={'modules':[module]})
                self.assertEqual(response.status_code, 422, response.text)

    def test_title_escaped(self):
        files,report=project_files(self.con,['AA-01'],[],r'Błąd $x_1$ & TeX')
        self.assertIn(r'Błąd \$x\_1\$ \& TeX',files['main.tex'].decode())

    def test_zip_paths_safe(self):
        data=zip_project({'main.tex':b'hello','rozdzialy/a.tex':b'chapter'})
        with zipfile.ZipFile(io.BytesIO(data)) as z:
            self.assertTrue(z.testzip() is None)
            self.assertEqual(z.read('main.tex'),b'hello')
        with self.assertRaises(GenerationError):zip_project({'../bad.tex':b'123'})
        for bad in ('..\\bad.tex', 'rozdzialy\\..\\bad.tex',
                    'C:/evil.tex', '/absolute.tex', 'a//b.tex',
                    'a/./b.tex', 'a/../b.tex', 'a\x00b.tex'):
            with self.subTest(path=bad), self.assertRaises(GenerationError):
                zip_project({bad:b'bad'})
        with self.assertRaises(GenerationError):
            zip_project({'valid.tex':'not bytes'})

    def test_zip_resource_budgets(self):
        from backend.generator import MAX_ARCHIVE_FILES, MAX_ARCHIVE_UNCOMPRESSED_BYTES
        with self.assertRaisesRegex(GenerationError, 'Zbyt wiele plików'):
            zip_project({f'f{i}.tex': b'x' for i in range(MAX_ARCHIVE_FILES + 1)})
        with self.assertRaisesRegex(GenerationError, 'rozmiaru archiwum'):
            zip_project({'large.tex': b'x' * (MAX_ARCHIVE_UNCOMPRESSED_BYTES + 1)})
        # At the exact limit, the payload is accepted.
        data = zip_project({'ok.tex': b'x' * MAX_ARCHIVE_UNCOMPRESSED_BYTES})
        with zipfile.ZipFile(io.BytesIO(data)) as archive:
            self.assertEqual(archive.getinfo('ok.tex').file_size, MAX_ARCHIVE_UNCOMPRESSED_BYTES)

    def test_http_zip_and_manifest(self):
        request={'title':'Test','modules':['ALG-09'],'entities':[],'closure_depth':0}
        r=self.client.post('/api/generate/manifest',json=request)
        self.assertEqual(r.status_code,200)
        self.assertIn('ch:ga5-rozdmuchania',r.json()['external_targets']['ALG-05'])
        r=self.client.post('/api/generate',json=request)
        self.assertEqual(r.status_code,200)
        self.assertEqual(r.headers['content-type'],'application/zip')
        with zipfile.ZipFile(io.BytesIO(r.content)) as z:
            self.assertIsNone(z.testzip())
            self.assertIn('main.tex',z.namelist())
            self.assertIn('aux/ALG-05.tex',z.namelist())
            self.assertIn('rozdzialy/ALG-09.tex',z.namelist())
        self.assertEqual(self.client.post('/api/generate',json={'title':'Test','modules':['UNKNOWN']}).status_code,422)


if __name__=='__main__':unittest.main()

class CrossPreambleAuditTests(unittest.TestCase):
    def test_synthetic_package_and_command_conflicts(self):
        from backend.generator import preamble_compatibility
        templates={'ALG-01':r'\usepackage[unicode]{hyperref}\newcommand{\foo}{x}',
                   'TOP-01':r'\usepackage[colorlinks]{hyperref}\newcommand{\foo}{y}'}
        report=preamble_compatibility(templates,['ALG-01','TOP-01'])
        self.assertEqual(report['status'],'requires_review')
        self.assertEqual({x['type'] for x in report['conflicts']},{'package_options','command_definition'})

    def test_real_cross_domain_report_in_archive(self):
        con=sqlite3.connect(ROOT/'data'/'biblioteka.db');con.row_factory=sqlite3.Row
        try:
            files,manifest=project_files(con,['ALG-09','TOP-01'],[],'Łączony')
        finally:con.close()
        self.assertEqual(manifest['preamble_compatibility']['status'],'requires_review')
        self.assertIn('preamble_audit.json',files)
        self.assertTrue(manifest['preamble_compatibility']['not_merged'])
        self.assertEqual(json.loads(files['preamble_audit.json'])['groups'],['ALG','TOP'])

class MacroUsageAuditTests(unittest.TestCase):
    def test_cross_template_macro_use_detected(self):
        from backend.generator import macro_usage_audit
        t={'ALG-01':r'\newcommand{\alphahelper}{A}', 'TOP-01':r'\newcommand{\tophelper}{T}'}
        r=macro_usage_audit(t,['ALG-01','TOP-01'],{'ALG-01':r'\tophelper', 'TOP-01':r'\tophelper'})
        self.assertEqual(r['candidate_count'],2)
        self.assertEqual(r['candidates'][0]['macro'],r'\tophelper')
        self.assertEqual(r['candidates'][0]['providers'],['TOP-01'])

    def test_real_archive_has_macro_audit(self):
        con=sqlite3.connect(ROOT/'data'/'biblioteka.db');con.row_factory=sqlite3.Row
        try: files,manifest=project_files(con,['ALG-09','TOP-01'],[],'Łączony')
        finally: con.close()
        self.assertIn('macro_usage_audit.json',files)
        self.assertEqual(json.loads(files['macro_usage_audit.json']),manifest['macro_usage_audit'])

class LexicalMacroAuditTests(unittest.TestCase):
    def test_comments_and_escaped_percent(self):
        from backend.generator import scan_tex_code
        s='\\foo % \\ghost\n\\% \\real\n'
        out=scan_tex_code(s)
        self.assertIn('\\foo',out)
        self.assertNotIn('\\ghost',out)
        self.assertIn('\\real',out)

    def test_verbatim_and_inline_verb(self):
        from backend.generator import scan_tex_code
        s=r'\verb|\ghost| \begin{verbatim}\ghost\end{verbatim} \real'
        out=scan_tex_code(s)
        self.assertNotIn('\\ghost',out)
        self.assertIn('\\real',out)

    def test_local_macro_definition_suppresses_false_positive(self):
        from backend.generator import macro_usage_audit
        templates={'ALG-01':r'\newcommand{\first}{a}', 'TOP-01':r'\newcommand{\tophelper}{b}'}
        contents={'ALG-01':r'\newcommand{\tophelper}{locally} \tophelper', 'TOP-01':r'\tophelper'}
        r=macro_usage_audit(templates,['ALG-01','TOP-01'],contents)
        self.assertEqual(r['candidate_count'],1)
        self.assertEqual(r['candidates'][0]['module'],'TOP-01')

    def test_comment_and_literal_not_counted(self):
        from backend.generator import macro_usage_audit
        templates={'ALG-01':'','TOP-01':r'\newcommand{\tophelper}{b}'}
        contents={'ALG-01':r'% \tophelper'+'\n'+r'\verb|\tophelper|', 'TOP-01':''}
        self.assertEqual(macro_usage_audit(templates,['ALG-01','TOP-01'],contents)['candidate_count'],0)