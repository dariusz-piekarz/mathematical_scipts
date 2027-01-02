"""Exact input routing for the standalone code-listings preview (not books)."""
import argparse
from pathlib import Path
import re
import subprocess

WORKFLOW = ".github/workflows/global-code-listings.yml"
FIXTURE = "tools/tests/fixtures/code_listings_preview.tex"
STYLE = "latex/pl/code-listings.tex"
RECIPE = "tools/ci_listing_preview.py"
INPUTS = {WORKFLOW, FIXTURE, STYLE, RECIPE}
READ = re.compile(r"\\(?:input|include|externaldocument|openin|read|scantokens|directlua|write18|InputIfFileExists|IfFileExists|includegraphics|lstinputlisting)\b")


def required(changed, event):
    if event == "workflow_dispatch":
        return True
    if event != "push":
        raise ValueError("Unsupported listings event")
    return bool(set(changed) & INPUTS)


def check_closure(root):
    # Do not silently skip a preview with a newly introduced file read.
    fixture = (root / FIXTURE).read_text(encoding="utf-8")
    style = (root / STYLE).read_text(encoding="utf-8")
    literal = r"\input{latex/pl/code-listings.tex}"
    if fixture.count(literal) != 1 or READ.search(fixture.replace(literal, "")) or READ.search(style):
        raise ValueError("Unreviewed listing preview input; update its dependency contract")


def git(*args):
    return subprocess.check_output(["git", *args])


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--event", required=True)
    p.add_argument("--before", default="")
    p.add_argument("--head", required=True)
    p.add_argument("--output", type=Path, required=True)
    a = p.parse_args()
    if not re.fullmatch(r"[0-9a-f]{40}", a.head) or git("rev-parse", "HEAD").decode().strip() != a.head:
        raise ValueError("Wrong checkout")
    check_closure(Path.cwd())
    changed = set()
    if a.event == "push":
        if not re.fullmatch(r"[0-9a-f]{40}", a.before) or a.before == "0" * 40:
            raise ValueError("Missing push base")
        git("merge-base", "--is-ancestor", a.before, a.head)
        changed = set(git("diff", "--no-renames", "--name-only", "-z", a.before, a.head).decode().split("\0")) - {""}
    decision = required(changed, a.event)
    with a.output.open("a", encoding="utf-8") as out:
        out.write("required=" + str(decision).lower() + "\n")
    print("LISTINGS_PREVIEW", "REQUIRED" if decision else "NOT_REQUIRED")


if __name__ == "__main__":
    main()
