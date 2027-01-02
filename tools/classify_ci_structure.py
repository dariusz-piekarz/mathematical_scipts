"""Conservative structural-change routing for registered mathematical books."""
import argparse
import json
from pathlib import Path
import re
import subprocess

from validate_ci_request import git, require, SHA, unique_fields

GROUPS = {
    "alg": ("algebraic_geometry", "algebraic_geometry_volume_ii", "algebraic_geometry_volume_iii"),
    "at": ("algebraic_topology",),
    "dt": ("distribution_theory",),
    "fa": ("functional_analysis",),
    "me": ("measure_theory",),
    "pde": ("partial_differential_equations",),
    # RRZ has its own source/manifest push/PR workflow.
    "rrz": ("ordinary_differential_equations",),
    "gmt": ("geometric_measure_theory",),
    "ha": ("harmonic_analysis",),
    "aa": ("abstract_algebra",),
    "ap": ("commutative_algebra",),
    "tg": ("galois_theory",),
    "tr": ("representation_theory",),
    "lie": ("lie_algebras",),
    "glr": ("lie_groups",),
    "gmk": ("model_geometries",),
    # GWY has its dedicated source/manifest push/PR workflow.
    "gwy": ("convex_geometry",),
    "awy": ("convex_analysis",),
    "prmo": ("mathematical_programming",),
    "gmet": ("metric_geometry",),
    "rga": ("real_analytic_geometry",),
    "gom": ("o_minimal_geometry",),
    "tl": ("elementary_number_theory",),
    "tcn": ("nonarchimedean_fields",),
    "ani1": ("nonarchimedean_analysis_i",),
    "ani2": ("nonarchimedean_analysis_ii",),
    "ani3": ("nonarchimedean_analysis_iii",),
    "ani4": ("nonarchimedean_analysis_iv",),
    "asy": ("asymptotic_analysis",),
    "ta": ("approximation_theory",),
    "rc": ("integral_equations",),
    "amm": ("metric_measure_analysis",),
    "grtop": ("topological_groups",),
    "da": ("differential_algebra",),
    "am1": ("mathematical_analysis_i",),
    "am2": ("mathematical_analysis_ii",),
    # AZ I has a dedicated push/PR workflow covering source and catalog edits.
    "az1": ("complex_analysis_i",),
    "al": ("linear_algebra",),
    "ts": ("control_theory",),
    "to": ("general_topology",),
    "lst": ("logic_and_set_theory",),
    "mt": ("model_theory",),
    "mmt": ("metamathematics",),
    "ncl": ("nonclassical_logic",),
    "rtpc": ("extended_differentiation_integration",),
    "frac": ("fractional_calculus",),
    "fsg": ("function_space_geometry",),
    "op": ("operator_theory",),
    "cat": ("category_theory",),
    "rp1": ("probability_volume_i",),
    "rp2": ("probability_volume_ii",),
    "rp3": ("probability_volume_iii",),
    "rp4": ("probability_volume_iv",),
    "gw": ("graph_and_knot_theory",),
    "grf": ("graph_theory",), "agrf": ("graph_algorithms",),
    "tgrf": ("topological_graph_theory",), "dgr": ("discrete_geometry",), "twz": ("knot_theory",),
    "dg": ("differential_geometry_and_topology",),
}
INPUT = re.compile(r"\\input\{\.\./\.\./(chapters/pl/[^{}\r\n]+\.tex)\}")


def catalog(raw):
    obj = json.loads(raw, object_pairs_hook=unique_fields)
    require(isinstance(obj, dict) and isinstance(obj.get("books"), list), "Invalid catalog")
    books = {}
    for book in obj["books"]:
        require(isinstance(book, dict) and isinstance(book.get("id"), str), "Invalid book")
        key = book["id"]
        require(key not in books, f"Duplicate book: {key}")
        require(isinstance(book.get("entrypoint"), str), "Missing entrypoint")
        chapters = book.get("chapters")
        require(isinstance(chapters, list) and all(isinstance(p, str) for p in chapters), "Invalid chapters")
        require(len(chapters) == len(set(chapters)), "Duplicate chapters")
        # Catalog ownership across the full corpus is intentionally not inferred
        # from a partial list of chapters; existing repository gates check it.
        books[key] = book
    return {k: v for k, v in obj.items() if k != "books"}, books


def pure_append(old, new, additions, old_chapters, new_chapters):
    if old is None or new is None:
        return False
    if not additions:
        return old == new
    # Require exact source identity except standalone new input lines.
    # This rejects macro, title, counter, preamble, and other body edits.
    lines = new.splitlines(keepends=True)
    found = []
    remaining = []
    inside = False
    ended = False
    for line in lines:
        match = INPUT.fullmatch(line.rstrip("\r\n"))
        if line.strip() == r"\begin{document}":
            inside = True
        if line.strip() == r"\end{document}":
            inside = False
            ended = True
        if match and match[1] in additions:
            if not inside or ended:
                return False
            found.append(match[1])
        else:
            remaining.append(line)
    return (found == additions and "".join(remaining) == old
            and INPUT.findall(old) == old_chapters
            and INPUT.findall(new) == new_chapters)


def classify(old_raw, new_raw, read_old, read_new, added, removed):
    old_meta, old = catalog(old_raw)
    new_meta, new = catalog(new_raw)
    known = {key for ids in GROUPS.values() for key in ids}
    unknown = (set(old) | set(new)) - known
    require(not unknown, f"Unregistered CI book routing: {sorted(unknown)}")
    result = {}
    for group, ids in GROUPS.items():
        reasons = []
        prefix = "chapters/pl/" + ids[0] + "/"
        if old_meta != new_meta:
            reasons.append("catalog_metadata")
        if [k for k in old if k in ids] != [k for k in new if k in ids]:
            reasons.append("book_order_or_membership")
        old_owners = {key: [p for p in book['chapters'] if p.startswith(prefix)] for key, book in old.items() if key not in ids}
        new_owners = {key: [p for p in book['chapters'] if p.startswith(prefix)] for key, book in new.items() if key not in ids}
        if {k:v for k,v in old_owners.items() if v} != {k:v for k,v in new_owners.items() if v}:
            reasons.append('cross_book_ownership')
        if any(p.startswith(prefix) for p in removed):
            reasons.append("chapter_removed_or_moved")
        for key in ids:
            a, b = old.get(key), new.get(key)
            if a is None or b is None:
                reasons.append(f"{key}:missing_book")
                continue
            if {k:v for k,v in a.items() if k!="chapters"} != {k:v for k,v in b.items() if k!="chapters"}:
                reasons.append(f"{key}:book_metadata")
                continue
            ac, bc = a["chapters"], b["chapters"]
            if bc[:len(ac)] != ac:
                reasons.append(f"{key}:chapter_order_or_removal")
                continue
            extra = bc[len(ac):]
            if any(not p.startswith(prefix) or p not in added for p in extra):
                reasons.append(f"{key}:not_new_append")
                continue
            path = a["entrypoint"]
            if not pure_append(read_old(path), read_new(path), extra, ac, bc):
                reasons.append(f"{key}:driver_or_preamble")
        result[group] = reasons
    return result


def read_at(root, sha, path):
    exists = subprocess.run(["git", "-C", str(root), "cat-file", "-e", f"{sha}:{path}"],
                            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    if exists.returncode:
        return None
    return git(root, "show", f"{sha}:{path}").decode("utf-8")


def inspect(root, before, head):
    for sha in (before, head):
        require(SHA.fullmatch(sha) and sha != "0"*40, "Invalid revision")
    require(git(root, "rev-parse", "HEAD").decode().strip() == head, "Unexpected checkout")
    try:
        git(root, "cat-file", "-e", before+"^{commit}")
    except subprocess.CalledProcessError:
        git(root, "fetch", "--no-tags", "--depth=1", "origin", before)
    diff = git(root, "diff", "--no-renames", "--name-status", "-z", before, head, "--").decode("utf-8").split("\0")
    require(diff[-1] == "" and (len(diff)-1)%2 == 0, "Invalid diff")
    changes = list(zip(diff[0:-1:2], diff[1:-1:2]))
    added = {p for s,p in changes if s=="A"}
    removed = {p for s,p in changes if s in {"D","T"}}
    return classify(read_at(root,before,"catalog/books.json"), read_at(root,head,"catalog/books.json"),
                    lambda p: read_at(root,before,p), lambda p: read_at(root,head,p), added, removed)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--before", required=True)
    parser.add_argument("--head", required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    result = inspect(Path.cwd(), args.before, args.head)
    print(json.dumps(result, ensure_ascii=True))
    with args.output.open("a", encoding="utf-8") as out:
        for group, reasons in result.items():
            out.write(f"{group}={'true' if reasons else 'false'}\n")


if __name__ == "__main__":
    main()
