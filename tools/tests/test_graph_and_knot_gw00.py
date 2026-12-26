#!/usr/bin/env python3
"""GW00: exact order/coverage/title checks for the final 65-unit syllabus."""
from pathlib import Path
import re,json
def run():
    root=Path(__file__).resolve().parents[2]/"sources/pl/gw_split_2026_12_25/legacy"
    want="00 01 02 44 03 45 04 05 46 37 38 39 47 40 48 49 41 42 43 06 07 50 08 51 09 10 52 53 11 12 13 54 14 15 56 16 55 17 57 18 58 19 60 61 20 64 59 21 22 62 23 24 25 63 26 27 65 66 28 29 30 31 32 33 34".split()
    bk=(root/'books/pl/graph_and_knot_theory.tex').read_text()
    order=re.findall(r'\\input\{\.\./\.\./(chapters/pl/graph_and_knot_theory/[^}]+)\}',bk)
    assert len(order)==len(want)==65 and len(set(order))==65
    assert [Path(p).name[:2] for p in order]==want and all((root/p).is_file() for p in order)
    cat=next(b for b in json.loads((root/'catalog/books.json').read_text())['books'] if b['id']=='graph_and_knot_theory')
    assert cat.get('chapter_files',cat.get('chapters'))==order
    first=(root/order[0]).read_text();last=(root/order[-1]).read_text()
    assert "\\chapter*{Jak czytać wspólny skrypt}" in first and "64 numerowane rozdziały" in first
    assert all(f"rozdziały {a}--{b}" in first for a,b in [(1,18),(19,38),(39,49),(50,64)])
    assert all(x in first for x in ["Dijkstry","A*","ilustracje interaktywne","immersji","sec:gw34-map"])
    assert "grudzień 2026" in bk and "42 plików" not in bk and "listopad 2026" not in bk
    # Summary refers to all newly integrated chapters via their exact chapter label.
    for p in order:
        if int(Path(p).name[:2])>=44:
            c=(root/p).read_text()
            label=re.search(r'\\chapter[^\n]*\n\\label\{([^}]+)\}',c)
            assert label and f'\\ref{{{label.group(1)}}}' in last, p
    print('GW00: 65/65 inputs, 64 numbered chapters, 23/23 new chapters in final map PASS')
if __name__=="__main__":run()
