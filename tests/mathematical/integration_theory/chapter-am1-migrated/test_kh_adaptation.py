from pathlib import Path
from fractions import Fraction as F
import re
import unittest


ROOT = Path(__file__).resolve().parents[4]
SOURCES = tuple(ROOT / path for path in ['chapters/pl/extended_differentiation_integration/04-calka-kurzweila-henstocka.tex', 'chapters/pl/extended_differentiation_integration/05-calka-mcshane-a-i-przestrzenie-bv-ac.tex', 'chapters/pl/extended_differentiation_integration/06-waska-calka-denjoya.tex', 'chapters/pl/extended_differentiation_integration/07-calka-perrona.tex', 'chapters/pl/extended_differentiation_integration/08-szeroka-calka-denjoya.tex', 'chapters/pl/extended_differentiation_integration/09-calka-riemanna-stieltjesa.tex', 'chapters/pl/extended_differentiation_integration/11-calka-kurzweila-stieltjesa.tex', 'chapters/pl/extended_differentiation_integration/12-rachunek-calek-cechowanych.tex'])


def integration_source():
    return "\n".join(path.read_text(encoding="utf8") for path in SOURCES)
MAP = ROOT / "audits/mathematical_analysis_i/ch36_source_map.md"


class Chapter36(unittest.TestCase):
    def test_label_uniqueness_and_local_references(self):
        source=integration_source()
        labels=re.findall(r"\\label\{([^}]+)\}",source)
        self.assertEqual(len(labels),len(set(labels)))
        for ref in re.findall(r"\\(?:ref|eqref)\{([^}]+)\}",source):
            if ref.startswith("ma1:kh:"):
                canonical = "\n".join(p.read_text(encoding="utf8") for p in
                    (ROOT/"chapters/pl/extended_differentiation_integration").glob("*.tex"))
                self.assertIn(ref,re.findall(r"\\label\{([^}]+)\}",canonical))

    def test_external_local_references(self):
        source=integration_source()
        all_sources="\n".join(p.read_text(encoding="utf8") for p in
            (ROOT/"chapters/pl/extended_differentiation_integration").glob("*.tex"))
        labels=set(re.findall(r"\\label\{([^}]+)\}",all_sources))
        master=(ROOT/"books/pl/extended_differentiation_integration.tex").read_text(encoding="utf8")
        imported=set(re.findall(r"\\rtpcimport\{([^}]+)\}",master))
        am1="\n".join(p.read_text(encoding="utf8") for p in
            (ROOT/"chapters/pl/mathematical_analysis_i").glob("*.tex"))
        labels.update(imported & set(re.findall(r"\\label\{([^}]+)\}",am1)))
        for ref in re.findall(r"\\(?:ref|eqref)\{([^}]+)\}",source):
            self.assertIn(ref,labels)

    def test_book_and_catalog_integration(self):
        import json
        book=(ROOT/"books/pl/mathematical_analysis_i.tex").read_text(encoding="utf8")
        catalog=json.loads((ROOT/"catalog/books.json").read_text(encoding="utf8"))
        chapters=next(b["chapters"] for b in catalog["books"]
                      if b["id"]=="mathematical_analysis_i" and b["language"]=="pl")
        rels=[p.relative_to(ROOT).as_posix() for p in SOURCES]
        self.assertEqual(len(chapters),37)
        self.assertFalse(set(chapters) & set(rels))
        self.assertFalse(any(Path(p).name.startswith(tuple(f"{i:02}-" for i in range(38,44))) for p in chapters))
        rtpc=next(b for b in catalog["books"] if b["id"]=="extended_differentiation_integration")
        self.assertEqual(len(rtpc["chapters"]),29)
        self.assertTrue(set(rels) <= set(rtpc["chapters"]))
        lebesgue="chapters/pl/mathematical_analysis_i/36-calka-lebesguea.tex"
        riemann="chapters/pl/mathematical_analysis_i/30-calka-riemanna.tex"
        self.assertEqual(chapters.count(lebesgue),1)
        quadrature="chapters/pl/mathematical_analysis_i/37-kwadratury-numeryczne.tex"
        self.assertEqual(chapters[-2:], [lebesgue, quadrature])
        self.assertLess(chapters.index(riemann), chapters.index(lebesgue))
        self.assertEqual(re.findall(r"\\input\{\.\./\.\./([^}]+)\}",book),chapters)
        book=(ROOT/"books/pl/extended_differentiation_integration.tex").read_text(encoding="utf8")
        chapters=rtpc["chapters"]
        self.assertEqual(re.findall(r"\\input\{\.\./\.\./([^}]+)\}",book),chapters)
        positions=[book.index("\\input{../../"+rel+"}") for rel in rels]
        self.assertEqual(positions,sorted(positions))
        for rel in rels:
            self.assertEqual(book.count("\\input{../../"+rel+"}"),1)
            self.assertEqual(chapters.count(rel),1)

    def test_no_forward_integration_chapter_references(self):
        sources=[p.read_text(encoding="utf8") for p in SOURCES]
        owners={label:i for i,source in enumerate(sources)
                for label in re.findall(r"\\label\{([^}]+)\}",source)}
        for i,source in enumerate(sources):
            for ref in re.findall(r"\\(?:ref|eqref)\{([^}]+)\}",source):
                if ref in owners:
                    # These links explicitly introduce later results in RTPC-08.
                    # The definition in RTPC-09 is announced in the theorem
                    # statement, alongside the previously reviewed RS lemmas.
                    if owners[ref]>i:
                        self.assertEqual(SOURCES[i].name[:2],"08")
                        self.assertIn(ref,{"it:thm:alexiewicz-completion","it:thm:rs-tools","it:thm:rs-locality","it:def:rs-integral"})
                        if ref == "it:def:rs-integral":
                            self.assertIn(r"definicja \ref{it:def:rs-integral} w następnym rozdziale",source)
                            self.assertEqual(SOURCES[owners[ref]].name[:2],"09")

    def test_weighted_regularity_budget(self):
        eps,eta,h=F(1,10),F(1,100),F(1,3)
        for m in (1,5,20):
            weights=[F(1,3*2**abs(k)) for k in range(-m,m+1)]
            self.assertEqual(sum(weights),1-F(2,3*2**m))
            errors=[w*min(eta/2,eps/(6*(1+abs(k*h)+h)))
                    for k,w in zip(range(-m,m+1),weights)]
            self.assertLess(sum(errors),eta/2)
            self.assertLess(sum((abs(k*h)+h)*e for k,e in
                                zip(range(-m,m+1),errors)),eps/6)

    def test_source_label_map(self):
        mapping=re.findall(r"^\| ([^| ]+) \| (ma1:kh:[^| ]+) \|$",MAP.read_text(encoding="utf8"),re.M)
        self.assertGreaterEqual(len(mapping),29)
        source=integration_source()
        # The migration retains the original labels as aliases at the same
        # declaration. Historical provenance is recorded in MAP; the donor
        # script may be redistributed or removed without breaking AM1.
        labels=re.findall(r"\\label\{([^}]+)\}",source)
        groups=[set(re.findall(r"\\label\{([^}]+)\}",match.group()))
                for match in re.finditer(r"(?:\\label\{[^}]+\}\s*)+",source)]
        for old,new in mapping:
            with self.subTest(old=old,new=new):
                self.assertEqual(labels.count(old),1)
                self.assertEqual(labels.count(new),1)
                self.assertTrue(any({old,new} <= group for group in groups),
                                "Aliases must refer to the same declaration")

    def test_no_dependency_on_retired_cal(self):
        import json
        catalog=json.loads((ROOT/"catalog/books.json").read_text(encoding="utf8"))
        book_ids={"ME":"measure_theory",
                  "GMT":"geometric_measure_theory",
                  "GRTOP":"topological_groups",
                  "FA":"functional_analysis",
                  "PDE":"partial_differential_equations",
                  "AM2":"mathematical_analysis_ii",
                  "RTPC":"extended_differentiation_integration",
                  "FSG":"function_space_geometry",
                  "AM1":"mathematical_analysis_i"}
        chapters=[*SOURCES, ROOT/"chapters/pl/mathematical_analysis_i/23-pochodne-wyzsze.tex"]
        for chapter in chapters:
            chapter_source=chapter.read_text(encoding="utf8")
            for code,label in re.findall(r"\\atlasref\{([^}]+)::([^}]+)\}",chapter_source):
                with self.subTest(source=chapter.name,chapter=code,label=label):
                    prefix,number=code.split("-",1)
                    self.assertNotEqual(prefix,"CAL",
                                        "migrated chapter must not depend on CAL")
                    self.assertIn(prefix,book_ids)
                    book=next(b for b in catalog["books"]
                              if b["id"]==book_ids[prefix] and b["language"]=="pl")
                    matches=[p for p in book["chapters"]
                             if Path(p).name.startswith(number+"-")]
                    self.assertEqual(len(matches),1)
                    target=(ROOT/matches[0]).read_text(encoding="utf8")
                    self.assertIn("\\label{"+label+"}",target)

    def test_gauge_diagram_enclosure(self):
        # Coordinates of the three cells in the TikZ example.
        cells=[(F(0),F(2),F(1),F(6,5)),
               (F(2),F(24,5),F(16,5),F(17,10)),
               (F(24,5),F(7),F(6),F(7,5))]
        for u,v,t,d in cells:
            self.assertTrue(t-d<u<=t<=v<t+d)

    def test_repeated_tags_at_shared_endpoint(self):
        t=F(1,2)
        intervals=[(F(3,8),t),(t,F(5,8))]
        d=F(1,5)
        self.assertTrue(all(t-d<u<=t<=v<t+d for u,v in intervals))
        self.assertLess(sum(v-u for u,v in intervals),2*d)

    def test_dyadic_example_partial_cell(self):
        for n in range(1,10):
            a=F((-1)**(n+1),n)
            u,v=F(1,2**n),F(1,2**(n-1))
            for c in (u,(u+v)/2,v):
                self.assertLessEqual(abs(2**n*a*(v-c)),abs(a))
            self.assertEqual(2**n*a*(v-u),a)

    def test_stieltjes_summation_by_parts(self):
        x=[F(0),F(1,4),F(1,2),F(1)]
        fun=lambda t:t*t
        g=lambda t:F(1) if t>=F(1,2) else F(0)
        left=sum(g(u)*(fun(v)-fun(u)) for u,v in zip(x,x[1:]))
        right=sum(fun(v)*(g(v)-g(u)) for u,v in zip(x,x[1:]))
        self.assertEqual(left+right,fun(x[-1])*g(x[-1])-fun(x[0])*g(x[0]))

    def test_decreasing_substitution_sign(self):
        # Simpson is exact for the transformed polynomial - (1-t)^2.
        f=lambda x:x*x
        phi=lambda t:1-t
        q=lambda t:-f(phi(t))
        transformed=(q(F(0))+4*q(F(1,2))+q(F(1)))/6
        original=(f(F(0))+4*f(F(1,2))+f(F(1)))/6
        self.assertEqual(transformed,-original)
        self.assertEqual(original,F(1,3))

    def test_oscillatory_threshold_witnesses(self):
        # On [k*pi,(k+1)*pi], integral t*sin(t) equals
        # (-1)^k (2*k+1)*pi, and the bound is 2*k*pi.
        from math import pi
        for k in range(1,12):
            exact=abs((-1)**k*(2*k+1)*pi)
            self.assertGreaterEqual(exact,2*k*pi)
        # For -1 <= beta < 0, (k+1)^beta >= 1/(k+1).
        for beta in (-1,-0.75,-0.5,-0.25):
            for k in range(1,50):
                self.assertGreaterEqual((k+1)**beta,1/(k+1))

    def test_derivative_remainder_telescope(self):
        endpoints=[F(0),F(1,5),F(1,2),F(1)]
        tags=[F(1,10),F(1,3),F(3,4)]
        errors=[]
        for u,v,t in zip(endpoints,endpoints[1:],tags):
            errors.append(2*t*(v-u)-(v*v-u*u))
            self.assertLessEqual(abs(errors[-1]),(v-u)**2)
        self.assertEqual(sum(errors),sum(2*t*(v-u)
                         for u,v,t in zip(endpoints,endpoints[1:],tags))-1)


if __name__=="__main__":
    unittest.main()
