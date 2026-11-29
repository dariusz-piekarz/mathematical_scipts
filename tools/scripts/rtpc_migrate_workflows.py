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


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--source-root", required=True, type=Path)
    migrate(p.parse_args().source_root)
