"""Retarget the first three historical AF regression suites to canonical RTPC.

Preserve mathematical assertions; revise only source ownership and exact
structural inventories to match the expanded audited chapters.
"""
import argparse
from pathlib import Path
import json


def replace_once(s, old, new):
    if s.count(old) != 1:
        raise ValueError(f"Unexpected test source: {old}")
    return s.replace(old, new, 1)


def migrate_vector_integrals(root, targets):
    path = root / "tools/tests/test_functional_analysis_ch15b.py"
    s = path.read_text(encoding="utf-8")
    old_source = 'SOURCE = Path(__file__).resolve().parents[2] / "chapters/pl/functional_analysis/15B-calki-bochnera-pettisa-dunforda-i-gelfanda-oraz-miary-wektorowe.tex"'
    header = '''ROOT = Path(__file__).resolve().parents[2]
RTPC_PATHS = ''' + repr({k: targets[k] for k in ("RTPC-17", "RTPC-18", "RTPC-21", *(f"RTPC-{i}" for i in range(22, 29)))}) + '''

def read_module(module):
    return (ROOT / RTPC_PATHS[module]).read_text(encoding="utf-8")

def read_vector_integrals():
    return "\\n".join(read_module(f"RTPC-{i}") for i in range(22, 29))
'''
    s = replace_once(s, old_source, header)
    s = s.replace('SOURCE.read_text(encoding="utf-8")', 'read_vector_integrals()')
    s = replace_once(s, 'source = (SOURCE.parent / name).read_text(encoding="utf-8")',
                     'source = read_vector_integrals() if name == "RTPC-22–28" else read_module(name)')
    for old, module in (
        ("14-pochodne-gateaux-i-frecheta-w-przestrzeniach-banacha-i-hilberta.tex", "RTPC-17"),
        ("15-pochodne-wyzszych-rzedow-i-lokalne-twierdzenia-analizy-nieliniowej.tex", "RTPC-18"),
        ("15A-calkowanie-funkcji-w-przestrzeniach-lokalnie-wypuklych.tex", "RTPC-21"),
        ("15B-calki-bochnera-pettisa-dunforda-i-gelfanda-oraz-miary-wektorowe.tex", "RTPC-22–28"),
    ):
        s = s.replace('("' + old + '", (', '("' + module + '", (')
    s = replace_once(s, 'source = (SOURCE.parent / "14-pochodne-gateaux-i-frecheta-w-przestrzeniach-banacha-i-hilberta.tex").read_text(encoding="utf-8")',
                     'source = read_module("RTPC-17")')
    s = replace_once(s, 'measure_source = (SOURCE.parent.parent / "measure_theory" /',
                     'measure_source = (ROOT / "chapters/pl/measure_theory" /')
    s = replace_once(s, r'\atlasref{FA-15B::sec:birkhoff15b}', r'\atlasref{RTPC-23::sec:birkhoff15b}')
    # The former subsection titles became chapter-level divisions.
    # Check order and independence by real definition ownership, not titles.
    start = s.index("        headings = [", s.index("def test_vector_integral_order_and_independent_birkhoff_construction"))
    end = s.index("        for label in (", start)
    s = s[:start] + '''        ordered_definitions = (
            "def:measurability15b", "def:bochner15b", "def:birkhoff15b",
            "def:dunford15b", "def:pettis15b", "def:weakstar-measurable15b",
        )
        positions = [source.index(r"\\label{" + label + "}") for label in ordered_definitions]
        self.assertEqual(positions, sorted(positions))
        for module, label in zip(("RTPC-22", "RTPC-22", "RTPC-23", "RTPC-24", "RTPC-25", "RTPC-26"),
                                 ordered_definitions):
            self.assertIn(r"\\label{" + label + "}", read_module(module))
        core = read_module("RTPC-23")
''' + s[end:]
    if "SOURCE" in s:
        raise ValueError("Unmigrated AF15B source access")
    compile(s, str(path), "exec")
    path.write_text(s, encoding="utf-8")
    print(f"{path.name} -> RTPC-22–28")


def migrate_surviving_contexts(root, targets):
    """Check only the known RTPC imports, not arbitrary cross-book labels."""
    tests = root / "tools/tests"
    for old in ("16", "29", "30", "31"):
        path = tests / f"test_functional_analysis_ch{old}.py"
        s = path.read_text(encoding="utf-8")
        var = "context" if old == "16" else "ctx"
        selected = ("RTPC-17", "RTPC-18") if old == "16" else ("RTPC-18",)
        labels = ("thm:chain14", "ex:positive-hessian15") if old == "16" else ("lem:neumann15",)
        files = [targets[m] for m in selected]
        marker = "        for a,b in refs:" if old == "16" else (
            '        for ref in re.findall' if old in ("29", "30") else '        for label in re.findall')
        position = s.index(marker)
        snippet = (
            '        rtpc_paths = ' + repr(files) + '\n'
            '        rtpc_labels = ' + repr(labels) + '\n'
            '        rtpc_root = Path(__file__).resolve().parents[2]\n'
            '        rtpc_text = "\\n".join((rtpc_root / p).read_text(encoding="utf-8") for p in rtpc_paths)\n'
            '        for imported in rtpc_labels:\n'
            '            definition = r"\\label{" + imported + "}"\n'
            '            self.assertEqual(rtpc_text.count(definition), 1)\n'
            '            ' + var + ' += "\\n" + definition\n'
        )
        s = s[:position] + snippet + s[position:]
        compile(s, str(path), "exec")
        path.write_text(s, encoding="utf-8")
        print(f"{path.name}: validated selective RTPC references")

    path = tests / "test_measure_theory_ch17.py"
    s = path.read_text(encoding="utf-8")
    for old, module in (("37", "RTPC-05"), ("40", "RTPC-09"), ("42", "RTPC-11")):
        s = replace_once(s, f'"AM1-{old}": "mathematical_analysis_i/{old}-*.tex",',
                         f'"{module}": "extended_differentiation_integration/{module[-2:]}-*.tex",')
    compile(s, str(path), "exec")
    path.write_text(s, encoding="utf-8")

    path = tests / "test_functional_analysis_book_integrity.py"
    s = path.read_text(encoding="utf-8")
    marker = '        self.assertEqual([p.name.split("-")[0] for p in paths], expected)'
    s = replace_once(s, marker, '''        if any(b["id"] == "extended_differentiation_integration" for b in catalog()["books"]):
            expected = [i for i in expected if i not in {"14", "15", "15A", "15B"}]
''' + marker)
    marker = '        self.assertFalse([(p,r) for p,r in refs if r not in labels and r not in external])'
    s = replace_once(s, marker, '''        rtpc = set(re.findall(r"\\\\afimportRTPC\\{([^}]+)\\}", book))
        if any(b["id"] == "extended_differentiation_integration" for b in catalog()["books"]):
            _, _, rtpc_texts = sources(ROOT / "books/pl/extended_differentiation_integration.tex")
            rtpc_labels = Counter(label for t in rtpc_texts for label in
                                  re.findall(r"\\\\label\\{([^}]+)\\}", without_comments_and_code(t)))
            possible = {"thm:chain14", "ex:positive-hessian15", "lem:neumann15"}
            self.assertEqual(rtpc, {r for _, r in refs} & possible)
            for label in rtpc:
                self.assertEqual(rtpc_labels[label], 1)
            self.assertFalse(rtpc.intersection(labels))
        else:
            self.assertFalse(rtpc)
        external.update(rtpc)
''' + marker)
    compile(s, str(path), "exec")
    path.write_text(s, encoding="utf-8")


def reconcile_vector_proof_contracts(root, targets):
    """Match strengthened proofs and explicitly follow the ME30 proof links."""
    tests = root / "tools/tests"
    path = tests / "test_functional_analysis_ch15b.py"
    s = path.read_text(encoding="utf-8")
    s = replace_once(s, '"Borela--Cantellego daje"', '"Z lematu Borela--Cantellego"')
    s = replace_once(s, r'q_f(A)\\le4p(A)', r'q_f(E)\\le C_\\K d_f(E)')
    s = replace_once(s, r'\\int_T k\\,\\mathrm d\\lambda=\\infty',
                     r'\\int_T k\\,\\mathrm d\\lambda(t)=\\infty')
    marker = '    def test_extended_vector_integral_properties(self):'
    s = replace_once(s, marker, '''    def test_scalar_set_norm_constants(self):
        source = read_module("RTPC-27")
        self.assertIn(r"$C_\\R=2$ i $C_\\C=4$", source)
        self.assertIn(r"\\le 2d_f(E)", source)
        self.assertIn(r"przez $4d_f(E)$", source)

''' + marker)
    compile(s, str(path), "exec")
    path.write_text(s, encoding="utf-8")

    path = tests / "test_measure_theory_ch30.py"
    s = path.read_text(encoding="utf-8")
    helper = '''ROOT = Path(__file__).resolve().parents[2]

def rtpc_block(path, label):
    text = (ROOT / path).read_text(encoding="utf-8")
    marker = r"\\label{" + label + "}"
    if text.count(marker) != 1:
        raise AssertionError(f"Nonunique canonical target: {label}")
    start = text.index(marker)
    # Result plus its immediately following proof, or a single example.
    rest = text[start:]
    end = rest.index(r"\\end{proof}") + len(r"\\end{proof}") if r"\\begin{proof}" in rest and (r"\\end{przyklad}" not in rest or rest.index(r"\\begin{proof}") < rest.index(r"\\end{przyklad}")) else rest.index(r"\\end{przyklad}") + len(r"\\end{przyklad}")
    return " ".join(rest[:end].split())

'''
    s = replace_once(s, "class Chapter30(unittest.TestCase):", helper + "class Chapter30(unittest.TestCase):")
    a = s.index('        for step in ("mierzalnego przedstawiciela"')
    b = s.index("\n    def test_mt30_002", a)
    s = s[:a] + '''        for step in ("mierzalnego przedstawiciela", "Zbiór zbieżności jest mierzalny"):
            self.assertIn(step, s)
        self.assertIn(r"\\atlasref{RTPC-22::rtpc:thm:bochner-arbitrary-measure}", s)
        proof = rtpc_block(''' + repr(targets["RTPC-22"]) + ''', "rtpc:thm:bochner-arbitrary-measure")
        for step in ("będzie ciągiem Cauchy'ego", "szereg norm różnic jest skończony prawie wszędzie",
                     "Stąd $f\\in L^1$ i zbieżność całego ciągu"):
            self.assertIn(step, proof)
''' + s[b:]
    s = replace_once(s, 'for step in ("ogona zbieżnego szeregu miar", "sumę wszystkich otrzymanych zbiorów zerowych",',
                     'for step in (')
    marker = '        self.assertIn(r"2\\delta+M\\omega_\\phi(m_n)",s)'
    s = replace_once(s, marker, marker + '''
        self.assertIn(r"\\atlasref{RTPC-22::rtpc:cor:bochner-arbitrary-variation}", s)
        proof = rtpc_block(''' + repr(targets["RTPC-22"]) + ''', "rtpc:cor:bochner-arbitrary-variation")
        self.assertIn(r"\\le\\int_{R_N}\\|f(s)\\|\\,\\mathrm d\\mu(s)", proof)
        self.assertIn("prawa strona dąży do zera", proof)
        self.assertIn(r"\\atlasref{RTPC-28::thm:bochner-lebesgue-differentiation15b}", s)
        diff = rtpc_block(''' + repr(targets["RTPC-28"]) + ''', "thm:bochner-lebesgue-differentiation15b")
        self.assertIn("Jest to przeliczalna rodzina funkcji całkowalnych", diff)
        self.assertIn("Usuwamy sumę ich zbiorów wyjątkowych", diff)
        self.assertIn(r"niż $2\\|f(t)-f_n(t)\\|$ dla każdego $n$", diff)''')
    s = replace_once(s, '"Wszystkie odejmowane wariacje są skończone", "Równość dla funkcji prostych przechodzi"',
                     '')
    marker = '            self.assertIn(step,s)\n\n\n\n    def test_mt30_012'
    s = replace_once(s, marker, '''            self.assertIn(step,s)
        self.assertIn(r"\\atlasref{RTPC-22::rtpc:cor:bochner-arbitrary-variation}", s)
        proof = rtpc_block(''' + repr(targets["RTPC-22"]) + ''', "rtpc:cor:bochner-arbitrary-variation")
        self.assertIn(r"|\\nu_f|(A)=\\int_A\\|f\\|\\,\\mathrm d\\mu", proof)
        self.assertIn(r"\\|f-s\\|_1<\\varepsilon", proof)
        self.assertIn(r"\\int_A\\|f\\|\\,\\mathrm d\\mu-2\\varepsilon", proof)
        self.assertIn(r"Dowolność $\\varepsilon$ daje tezę", proof)


    def test_mt30_012''')
    s = replace_once(s, r'        self.assertIn(r"\lambda_1(J)=0", s)' + "\n" + r'        self.assertIn(r"F\subseteq I\setminus H", s)',
                     '''        self.assertIn(r"\\atlasref{RTPC-27::ex:birkhoff-not-strong15b}", s)
        proof = rtpc_block(''' + repr(targets["RTPC-27"]) + ''', "ex:birkhoff-not-strong15b")
        self.assertIn("wektory $e_{t_j}$ są parami ortogonalne", proof)
        self.assertIn(r"\\sum_j\\mu(A_j)^2\\le\\delta", proof)
        self.assertIn(r"\\delta<\\varepsilon^2", proof)
        self.assertIn("mimo braku silnej mierzalności", proof)''')
    compile(s, str(path), "exec")
    path.write_text(s, encoding="utf-8")



def migrate_am1_chapter_suite(root, targets):
    """Preserve historical AM1 chapter regressions with canonical ownership."""
    path = root / "tests/mathematical/mathematical_analysis_i/chapter-36/test_kh_adaptation.py"
    s = path.read_text(encoding="utf-8")
    a = s.index("SOURCES = tuple(")
    b = s.index("\n\n\ndef integration_source()", a)
    selected = [targets[f"RTPC-{i:02}"] for i in (4, 5, 6, 7, 8, 9, 11, 12)]
    s = s[:a] + "SOURCES = tuple(ROOT / path for path in " + repr(selected) + ")" + s[b:]
    s = replace_once(s, 'if ref.startswith("ma1:kh:"):\n                self.assertIn(ref,labels)',
                     '''if ref.startswith("ma1:kh:"):
                canonical = "\\n".join(p.read_text(encoding="utf8") for p in
                    (ROOT/"chapters/pl/extended_differentiation_integration").glob("*.tex"))
                self.assertIn(ref,re.findall(r"\\\\label\\{([^}]+)\\}",canonical))''')
    s = replace_once(s, '''        all_sources="\\n".join(p.read_text(encoding="utf8") for p in
            (ROOT/"chapters/pl/mathematical_analysis_i").glob("*.tex"))
        labels=set(re.findall(r"\\\\label\\{([^}]+)\\}",all_sources))''',
                     '''        all_sources="\\n".join(p.read_text(encoding="utf8") for p in
            (ROOT/"chapters/pl/extended_differentiation_integration").glob("*.tex"))
        labels=set(re.findall(r"\\\\label\\{([^}]+)\\}",all_sources))
        master=(ROOT/"books/pl/extended_differentiation_integration.tex").read_text(encoding="utf8")
        imported=set(re.findall(r"\\\\rtpcimport\\{([^}]+)\\}",master))
        am1="\\n".join(p.read_text(encoding="utf8") for p in
            (ROOT/"chapters/pl/mathematical_analysis_i").glob("*.tex"))
        labels.update(imported & set(re.findall(r"\\\\label\\{([^}]+)\\}",am1)))''')
    s = replace_once(s, '''        self.assertEqual(chapters[-len(rels):],rels)
        self.assertEqual(len(chapters),44)''', '''        self.assertEqual(len(chapters),36)
        self.assertFalse(set(chapters) & set(rels))
        self.assertFalse(any(Path(p).name.startswith(tuple(f"{i:02}-" for i in range(36,44))) for p in chapters))
        rtpc=next(b for b in catalog["books"] if b["id"]=="extended_differentiation_integration")
        self.assertEqual(len(rtpc["chapters"]),34)
        self.assertTrue(set(rels) <= set(rtpc["chapters"]))''')
    s = replace_once(s, '''        positions=[book.index("\\\\input{../../"+rel+"}") for rel in rels]''',
                     '''        book=(ROOT/"books/pl/extended_differentiation_integration.tex").read_text(encoding="utf8")
        chapters=rtpc["chapters"]
        self.assertEqual(re.findall(r"\\\\input\\{\\.\\./\\.\\./([^}]+)\\}",book),chapters)
        positions=[book.index("\\\\input{../../"+rel+"}") for rel in rels]''')
    s = replace_once(s, '                    self.assertLessEqual(owners[ref],i,ref)',
                     '''                    # These three links explicitly introduce later results;
                    # keep their exact reviewed destinations rather than forbid
                    # the newly established pedagogical ordering.
                    if owners[ref]>i:
                        self.assertEqual(SOURCES[i].name[:2],"08")
                        self.assertIn(ref,{"it:thm:alexiewicz-completion","it:thm:rs-tools","it:thm:rs-locality"})''')
    s = replace_once(s, '                  "AM2":"mathematical_analysis_ii"}',
                     '                  "AM2":"mathematical_analysis_ii",\\n                  "RTPC":"extended_differentiation_integration",\\n                  "FSG":"function_space_geometry",\\n                  "AM1":"mathematical_analysis_i"}'.replace("\\n","\n"))
    compile(s, str(path), "exec")
    path.write_text(s, encoding="utf-8")

def migrate(root):
    root = root.resolve()
    structure = json.loads((Path(__file__).resolve().parents[2] /
                            "catalog/extended_differentiation_integration_structure.json").read_text())
    targets = {row["module"]: row["path"] for row in structure["chapters"]}
    tests = root / "tools/tests"
    for old, module in (("14", "RTPC-17"), ("15", "RTPC-18"), ("15a", "RTPC-21")):
        path = tests / f"test_functional_analysis_ch{old}.py"
        s = path.read_text(encoding="utf-8")
        target = targets[module]
        if not (root / target).is_file():
            raise ValueError(f"Missing canonical target {target}")
        if old == "14":
            s = replace_once(s, 'CHAPTERS = ROOT / "chapters/pl/functional_analysis"',
                             'CHAPTERS = ROOT / "chapters/pl/extended_differentiation_integration"')
            s = replace_once(s, 'SOURCE = CHAPTERS / "14-pochodne-gateaux-i-frecheta-w-przestrzeniach-banacha-i-hilberta.tex"',
                             'SOURCE = ROOT / "' + target + '"')
            s = replace_once(s, '"proof": 15, "twierdzenie": 8, "stwierdzenie": 6,',
                             '"proof": 18, "twierdzenie": 9, "stwierdzenie": 8,')
            s = replace_once(s, '"lemat": 1, "definicja": 8, "przyklad": 10, "uwaga": 4,',
                             '"lemat": 1, "definicja": 8, "przyklad": 11, "uwaga": 4,')
            old_context = '''        texts = [
            next(CHAPTERS.glob(f"{i:02d}-*.tex")).read_text(encoding="utf-8")
            for i in range(1, 15)
        ]
        texts.append((CHAPTERS / "15B-calki-bochnera-pettisa-dunforda-i-gelfanda-oraz-miary-wektorowe.tex").read_text(encoding="utf-8"))'''
            s = replace_once(s, old_context, '''        paths = sorted(CHAPTERS.glob("*.tex"))
        self.assertEqual(len(paths), 34)
        texts = [p.read_text(encoding="utf-8") for p in paths]''')
            s = replace_once(s, 'self.source)), 36)', 'self.source)), 40)')
            s = replace_once(s, 'self.assertEqual(len(refs), 5)', 'self.assertEqual(len(refs), 7)')
        else:
            import re
            pattern = r'chapters/pl/functional_analysis/(?:15-|15A-)[^"]+\.tex'
            matches = re.findall(pattern, s)
            if len(matches) != 1:
                raise ValueError(f"Unexpected source paths in {path}")
            s = replace_once(s, matches[0], target)
        compile(s, str(path), "exec")
        path.write_text(s, encoding="utf-8")
        print(f"{path.name} -> {module}")

    migrate_vector_integrals(root, targets)
    migrate_surviving_contexts(root, targets)
    reconcile_vector_proof_contracts(root, targets)
    migrate_am1_chapter_suite(root, targets)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--source-root", required=True, type=Path)
    migrate(p.parse_args().source_root)
