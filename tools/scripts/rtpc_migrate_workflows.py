"""Retarget persistent AF chapter CI after RTPC/FSG activation.

Run in the isolated integration checkout, so no stale wrapper can be
published with the final migration patch.
"""
import argparse
from pathlib import Path
import json


def migrate(root):
    root = root.resolve()
    cat = json.loads((root / "catalog/books.json").read_text(encoding="utf-8"))
    active = {b["id"] for b in cat["books"]}
    if not {"extended_differentiation_integration", "function_space_geometry"} <= active:
        raise ValueError("Both successor books must be active")
    workflows = root / ".github/workflows"
    for old in ("14", "15", "15a", "15b", "16"):
        path = workflows / f"functional-analysis-ch{old}.yml"
        previous = path.read_text(encoding="utf-8")
        if f"test_functional_analysis_ch{old}.py" not in previous:
            raise ValueError(f"Unexpected historical workflow: {path}")
        target = "function_space_geometry" if old == "16" else "extended_differentiation_integration"
        # The full successor compilation is a shared gate; each historical
        # workflow retains its own original regression suite and trigger.
        body = f"""name: Functional analysis - chapter {old.upper()} audit (migrated)
on:
  push:
    branches:
      - biblioteka-matematyczna-iteracja-6
    paths:
      - 'chapters/pl/{target}/**'
      - 'books/pl/{target}.tex'
      - 'tools/tests/test_functional_analysis_ch{old}.py'
      - '.github/workflows/functional-analysis-ch{old}.yml'
  workflow_dispatch:
permissions:
  contents: read
jobs:
  audit-ch{old}:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: '3.12'
      - name: Run historical mathematical regressions on canonical successor
        run: python3 tools/tests/test_functional_analysis_ch{old}.py
"""
        path.write_text(body, encoding="utf-8")
    path = workflows / "functional-analysis-book.yml"
    body = path.read_text(encoding="utf-8")
    anchor = "          print('TOC sections:', ids)"
    if body.count(anchor) != 1:
        raise ValueError("Unexpected AF TOC gate")
    body = body.replace(anchor, """          if any(b['id'] == 'extended_differentiation_integration' for b in catalog['books']):
              expected = [i for i in expected if i not in {'14','15','15A','15B'}]
          if any(b['id'] == 'function_space_geometry' for b in catalog['books']):
              expected.remove('16')
""" + anchor, 1)
    path.write_text(body, encoding="utf-8")


    # AM1/AM2 have their own PDF artifacts; build the auxiliary context
    # rather than disable their existing independent validation.
    for book in ("mathematical_analysis_i", "mathematical_analysis_ii"):
        path = workflows / (book + ".yml")
        body = path.read_text(encoding="utf-8")
        marker = "      - name: Compile book\n"
        if body.count(marker) != 1:
            raise ValueError(f"Unexpected compilation step in {path}")
        bootstrap = """      - name: Bootstrap RTPC auxiliary reference context
        uses: xu-cheng/latex-action@v3
        with:
          root_file: |
            functional_analysis.tex
            measure_theory.tex
            mathematical_analysis_i.tex
          working_directory: books/pl
          args: -pdf -interaction=nonstopmode -halt-on-error -file-line-error
      - name: Generate RTPC external labels
        uses: xu-cheng/latex-action@v3
        with:
          root_file: extended_differentiation_integration.tex
          working_directory: books/pl
          args: -g -pdf -interaction=nonstopmode -halt-on-error -file-line-error
"""
        body = body.replace(marker, bootstrap + marker, 1)
        # Revalidate the source books if their RTPC targets change.
        anchor = f"      - 'books/pl/{book}.tex'"
        body = body.replace(anchor, anchor + "\n      - 'books/pl/extended_differentiation_integration.tex'\n      - 'chapters/pl/extended_differentiation_integration/**'")
        path.write_text(body, encoding="utf-8")

    gate = workflows / "rtpc-fsg-validation.yml"
    if gate.exists():
        raise ValueError("Successor gate already exists")
    gate.write_text(r"""name: RTPC and FSG - integrated validation
on:
  push:
    branches:
      - biblioteka-matematyczna-iteracja-6
    paths:
      - 'books/pl/extended_differentiation_integration.tex'
      - 'books/pl/function_space_geometry.tex'
      - 'chapters/pl/extended_differentiation_integration/**'
      - 'chapters/pl/function_space_geometry/**'
      - 'chapters/pl/functional_analysis/**'
      - 'chapters/pl/mathematical_analysis_i/**'
      - 'chapters/pl/mathematical_analysis_ii/**'
      - 'chapters/pl/measure_theory/**'
      - 'catalog/books.json'
      - 'tools/tests/test_functional_analysis_ch1*.py'
      - '.github/workflows/rtpc-fsg-validation.yml'
  workflow_dispatch:
permissions:
  contents: read
jobs:
  validation:
    runs-on: ubuntu-latest
    timeout-minutes: 60
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: '3.12'
      - name: Run migrated AF regressions
        run: |
          set -e
          for n in 14 15 15a 15b 16; do
            python3 "tools/tests/test_functional_analysis_ch$n.py"
          done
      - name: Bootstrap dependencies
        uses: xu-cheng/latex-action@v3
        with:
          root_file: |
            functional_analysis.tex
            measure_theory.tex
            mathematical_analysis_i.tex
          working_directory: books/pl
          args: -pdf -interaction=nonstopmode -halt-on-error -file-line-error
      - name: Compile RTPC
        uses: xu-cheng/latex-action@v3
        with:
          root_file: extended_differentiation_integration.tex
          working_directory: books/pl
          args: -g -pdf -interaction=nonstopmode -halt-on-error -file-line-error
      - name: Compile affected books
        uses: xu-cheng/latex-action@v3
        with:
          root_file: |
            mathematical_analysis_i.tex
            mathematical_analysis_ii.tex
            functional_analysis.tex
            measure_theory.tex
            function_space_geometry.tex
          working_directory: books/pl
          args: -g -pdf -interaction=nonstopmode -halt-on-error -file-line-error
      - name: Refresh RTPC
        uses: xu-cheng/latex-action@v3
        with:
          root_file: extended_differentiation_integration.tex
          working_directory: books/pl
          args: -g -pdf -interaction=nonstopmode -halt-on-error -file-line-error
      - name: Check final six PDFs
        run: |
          cd books/pl
          for book in mathematical_analysis_i mathematical_analysis_ii functional_analysis measure_theory extended_differentiation_integration function_space_geometry; do
            test -s "$book.pdf"
            test -s "$book.log"
            if grep -E 'Undefined control sequence|There were undefined references|There were multiply-defined labels|LaTeX Warning: (Reference|Citation).*undefined|Overfull \\hbox|Missing character|destination with the same identifier|Missing (AF|RTPC) reference' "$book.log"; then
              exit 1
            fi
          done
      - uses: actions/upload-artifact@v4
        if: always()
        with:
          name: rtpc-fsg-integrated-pdfs
          path: |
            books/pl/mathematical_analysis_i.pdf
            books/pl/mathematical_analysis_ii.pdf
            books/pl/functional_analysis.pdf
            books/pl/measure_theory.pdf
            books/pl/extended_differentiation_integration.pdf
            books/pl/function_space_geometry.pdf
            books/pl/*.log
            books/pl/*.aux
          if-no-files-found: warn
""", encoding="utf-8")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--source-root", required=True, type=Path)
    migrate(p.parse_args().source_root)
