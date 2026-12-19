"""Narrow standalone Atlas push checks; never a full application acceptance."""
import argparse
import ast
import json
from pathlib import Path
import re
import subprocess
import sys
import unittest

from validate_ci_request import validate

MODULES = {f"application/tests/test_at_dg_pairwise_{n}.py": f"tests.test_at_dg_pairwise_{n}"
           for n in ("03_06_09_10", "04_07_05_08", "06_09", "11_17", "18_18", "17_19", "21_17")}


def select(changed, event, pinned=False, explicit=False):
    changed = set(changed)
    if pinned or explicit or event != "push" or not changed or changed - MODULES.keys():
        return {"mode": "full", "modules": []}
    return {"mode": "scoped", "modules": sorted(MODULES[p] for p in changed)}


def reviewed_independence(root, modules):
    names = {m.rsplit(".", 1)[-1] for m in modules}
    for path in (root / "application").rglob("*.py"):
        if not path.is_file() or path.is_symlink():
            return False
        source = path.read_text(encoding="utf-8-sig")
        if path.stem not in names and any(n in source for n in names):
            return False
    for module in modules:
        path = root / "application" / (module.replace(".", "/") + ".py")
        if not path.is_file() or path.is_symlink():
            return False
        for node in ast.walk(ast.parse(path.read_text(encoding="utf-8-sig"))):
            if isinstance(node, ast.Import):
                if any(a.name.split(".")[0] not in sys.stdlib_module_names for a in node.names):
                    return False
            elif isinstance(node, ast.ImportFrom):
                if node.level or (node.module or "").split(".")[0] not in sys.stdlib_module_names:
                    return False
    return True


def git(*args):
    return subprocess.check_output(["git", *args])


def require_checkout(sha):
    if not re.fullmatch(r"[0-9a-f]{40}", sha) or git("rev-parse", "HEAD").decode().strip() != sha:
        raise ValueError("Wrong Atlas candidate checkout")


def route(a):
    require_checkout(a.head)
    decision = select(set(), a.event, bool(a.pinned))
    if not a.pinned and a.event == "push":
        if not re.fullmatch(r"[0-9a-f]{40}", a.before) or a.before == "0" * 40:
            raise ValueError("Missing Atlas push base")
        git("merge-base", "--is-ancestor", a.before, a.head)
        request = validate(Path.cwd(), "mathematical-library-app", a.before, a.head)
        changed = set(git("diff", "--no-renames", "--name-only", "-z", a.before, a.head).decode().split("\0")) - {""}
        decision = select(changed, a.event, explicit=request["mode"] == "explicit_request")
        if decision["mode"] == "scoped" and not reviewed_independence(Path.cwd(), decision["modules"]):
            decision = select(set(), a.event)
    with a.output.open("a", encoding="utf-8") as out:
        out.write("mode=" + decision["mode"] + "\n")
        out.write("modules=" + json.dumps(decision["modules"], separators=(",", ":")) + "\n")
    print("ATLAS_SCOPE", json.dumps(decision))


def run(a):
    require_checkout(a.head)
    modules = json.loads(a.modules)
    if not isinstance(modules, list) or not modules or len(modules) != len(set(modules)) or not set(modules) <= set(MODULES.values()):
        raise ValueError("Invalid selected Atlas modules")
    if not reviewed_independence(Path.cwd(), modules):
        raise ValueError("Unreviewed module independence")
    sys.path.insert(0, str(Path.cwd() / "application"))
    from scripts.atlas_ci_report import NamedResult, report
    suite = unittest.defaultTestLoader.loadTestsFromNames(modules)
    result = unittest.TextTestRunner(verbosity=2, resultclass=NamedResult).run(suite)
    data = report(result, a.head, pass_id="scoped-standalone")
    data.update({"scope": "selected_source_regressions", "modules": modules,
                 "full_application_acceptance": False})
    data["success"] = bool(data["success"] and result.testsRun and not result.skipped
                           and len(result.outcomes) == result.testsRun
                           and all(x["status"] == "passed" for x in result.outcomes))
    a.output.parent.mkdir(parents=True, exist_ok=True)
    a.output.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("ATLAS_SCOPED", json.dumps({k: data[k] for k in ("modules", "executed", "success", "full_application_acceptance")}))
    return 0 if data["success"] else 1


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("command", choices=["route", "run"])
    p.add_argument("--event", default="")
    p.add_argument("--before", default="")
    p.add_argument("--pinned", default="")
    p.add_argument("--head", required=True)
    p.add_argument("--modules", default="[]")
    p.add_argument("--output", type=Path, required=True)
    a = p.parse_args()
    return route(a) if a.command == "route" else run(a)


if __name__ == "__main__":
    raise SystemExit(main())
