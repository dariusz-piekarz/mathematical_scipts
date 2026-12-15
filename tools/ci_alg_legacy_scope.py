"""Independent PDF decisions for the legacy ALG monolith and canonical ALG I."""
import argparse
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile

from ci_pdf_scope import literal_tex_inputs
from ci_scope_router import catalog
from validate_ci_request import validate

WORKFLOW = "algebraic-geometry-global-audit"
CANONICAL = "algebraic_geometry"
LEGACY = "legacy_alg_monolith"
MONOLITH = "sources/pl/geometria_algebraiczna(1).tex"
DRIVERS = (CANONICAL, LEGACY)
RECIPE_INPUTS = {
    ".github/workflows/" + WORKFLOW + ".yml",
    "tools/ci_alg_legacy_scope.py", "tools/ci_pdf_scope.py",
    "tools/ci_scope_router.py", "tools/validate_ci_request.py",
    "application/backend/latex_parser.py",
}
OTHER_FILE_READ = re.compile(r"\\(?:includegraphics|lstinputlisting|bibliography|addbibresource|graphicspath|usepackage\s*\{[^}]*[/\\])\b")


def closures(root, mask):
    _, books = catalog(root)
    books[LEGACY] = {"entrypoint": MONOLITH, "chapters": []}
    result = {}
    for driver in DRIVERS:
        evidence = literal_tex_inputs(root, driver, books, mask)
        # Both drivers compile from books/pl; the legacy driver is copied
        # there before TeX, so the existing literal scanner's base is correct.
        for path in evidence["paths"]:
            p = root / path
            if p.suffix == ".tex" and p.is_file() and OTHER_FILE_READ.search(mask(p.read_text(encoding="utf-8-sig"))):
                evidence["uncertainty"].append(path + ":additional_file_read")
        result[driver] = evidence
    return result


def decide(changed, before, after, explicit=False):
    changed = set(changed)
    if explicit or changed & RECIPE_INPUTS:
        return {driver: True for driver in DRIVERS}
    result = {}
    for driver in DRIVERS:
        old, new = before[driver], after[driver]
        if old["uncertainty"] or new["uncertainty"]:
            raise ValueError("Unresolved ALG closure for " + driver + ": " + str(old["uncertainty"] + new["uncertainty"]))
        result[driver] = bool(changed & (set(old["paths"]) | set(new["paths"])) or
                              set(old["paths"]) != set(new["paths"]))
    return result


def git(root, *args):
    return subprocess.check_output(["git", "-C", str(root), *args])


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--event", required=True)
    p.add_argument("--before", default="")
    p.add_argument("--head", required=True)
    p.add_argument("--output", type=Path, required=True)
    a = p.parse_args()
    root = Path.cwd()
    if not re.fullmatch(r"[0-9a-f]{40}", a.head) or git(root, "rev-parse", "HEAD").decode().strip() != a.head:
        raise ValueError("Wrong candidate checkout")
    if a.event == "workflow_dispatch":
        result = decide(set(), {}, {}, explicit=True)
    elif a.event == "push":
        if not re.fullmatch(r"[0-9a-f]{40}", a.before) or a.before == "0" * 40:
            raise ValueError("Missing push base")
        git(root, "merge-base", "--is-ancestor", a.before, a.head)
        request = validate(root, WORKFLOW, a.before, a.head)
        if request["mode"] == "explicit_request":
            result = decide(set(), {}, {}, explicit=True)
        else:
            changed = set(git(root, "diff", "--no-renames", "--name-only", "-z", a.before, a.head).decode().split("\0")) - {""}
            sys.path.insert(0, str(root / "application"))
            from backend.latex_parser import masked_source
            with tempfile.TemporaryDirectory() as td:
                old = Path(td) / "base"
                git(root, "worktree", "add", "--detach", str(old), a.before)
                try:
                    result = decide(changed, closures(old, masked_source), closures(root, masked_source))
                finally:
                    git(root, "worktree", "remove", "--force", str(old))
    else:
        raise ValueError("Unsupported event " + a.event)
    with a.output.open("a", encoding="utf-8") as out:
        for key, driver in (("canonical", CANONICAL), ("legacy", LEGACY)):
            out.write(key + "=" + str(result[driver]).lower() + "\n")
    print("ALG_LEGACY_SCOPE", json.dumps(result, sort_keys=True))


if __name__ == "__main__":
    main()
