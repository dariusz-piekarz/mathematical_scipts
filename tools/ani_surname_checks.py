"""Scoped guard for abbreviated eponyms in Polish ANI source.

The rule is about mathematical objects rather than persons.  The patterns
intentionally preserve bibliographic titles, compound names, and the defined
GL-Fubini function class.  Context-specific editorial review remains needed.
"""
import re

RULES = (
    ("predicate-with-name", re.compile(
        r"\b(?:jest|są|będzie|będą|był|była|były|być)\s+"
        r"(?:(?:mocno|słabo|jednostajnie|lokalnie)\s+)?"
        r"(?:Banacha|Frécheta|Hilberta|Fredholma|Hausdorffa|Baire['’]a|"
        r"Cauchy['’]ego|Galois)\b")),
    ("case-without-concept", re.compile(
        r"\b(?:na Banacha|nad Puiseux|nad Levi-Civity|w Puiseux|"
        r"do Hausdorffa|w Hausdorffa|z Younga|z Höldera|"
        r"przez Tonellego|z Tonellego|przez Taylora)\b")),
    ("instrumental-surname", re.compile(r"\b(?:Banachem|Hilbertem|Fréchetem|Banachami|Frechetami|Hausdorffem|Fredholmem|Banachów|Hilbertów)\b")),
    ("bare-frobenius", re.compile(r"\bFrobenius\b(?!\s+non-splitting)")),
    ("bare-integration-rule", re.compile(
        r"(?<![\w-])(?:Fubini|Tonelli|Plancherel|Young|Hölder|Dirac)(?![\w-])")),
    ("bare-heading", re.compile(
        r"\\(?:chapter\*?|chaptermark|section|subsection|subsubsection)\{\s*"
        r"(?:Banach|Fréchet|Hahn|Puiseux|Frobenius|Berkovich|Tate|Carlitz|Mahler|Amice|"
        r"Haar|Fubini|Tonelli|Plancherel|Young|Hölder|Hilbert|Fredholm|Cauchy)"
        r"(?:\s*\}|\s+(?:i|oraz)\s+)")),
)
def masking_surnames(source: str):
    """Return (rule, line, excerpt) for known defective constructions."""
    findings=[]
    for rule, pattern in RULES:
        for m in pattern.finditer(source):
            findings.append((rule, source.count("\n",0,m.start())+1, m.group()))
    return findings
