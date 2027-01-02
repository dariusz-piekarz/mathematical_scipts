"""Fail-closed validation of explicit CI marker commits; no audit status writes."""
import argparse
import json
from pathlib import Path
import re
import subprocess

SHA = re.compile(r"[0-9a-f]{40}")
WORKFLOW = re.compile(r"[a-z][a-z0-9_-]*")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def git(root, *args):
    return subprocess.check_output(["git", "-C", str(root), *args])


def unique_fields(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, f"Duplicate JSON field: {key}")
        result[key] = value
    return result


def changed(root, before, head):
    raw = git(root, "diff", "--no-renames", "--name-only", "-z", before, head, "--")
    return set(raw.decode("utf-8").split("\0")) - {""}


def validate(root, workflow, before, head, fetch_missing=False):
    require(WORKFLOW.fullmatch(workflow), "Invalid workflow name")
    for sha in (before, head):
        require(SHA.fullmatch(sha) and sha != "0" * 40, "Invalid event SHA")
    require(git(root, "rev-parse", "HEAD").decode().strip() == head, "Checkout is not event SHA")
    if fetch_missing:
        try:
            git(root, "cat-file", "-e", before + "^{commit}")
        except subprocess.CalledProcessError:
            git(root, "fetch", "--no-tags", "--depth=1", "origin", before)
    marker = f".github/ci-requests/{workflow}.json"
    paths = changed(root, before, head)
    if marker not in paths:
        return {"mode": "ordinary_push", "head_sha": head}
    require(paths == {marker}, "CI request push must change only its own marker")
    headers = git(root, "cat-file", "-p", head).decode("utf-8").split("\n\n", 1)[0]
    parents = re.findall(r"^parent ([0-9a-f]{40})$", headers, re.M)
    require(parents == [before], "CI request must be a single non-merge commit")
    entry = git(root, "ls-tree", "-z", head, "--", marker)
    require(entry.startswith(b"100644 blob "), "CI marker must be an ordinary non-executable file")
    raw = git(root, "show", f"{head}:{marker}")
    require(len(raw) <= 8192, "CI request exceeds 8192 bytes")
    data = json.loads(raw, object_pairs_hook=unique_fields)
    require(isinstance(data, dict) and set(data) == {"workflow", "reviewed_sha", "scope", "reason"}, "Invalid request fields")
    require(data["workflow"] == workflow, "Request targets another workflow")
    require(data["reviewed_sha"] == before, "Reviewed SHA is not the exact parent")
    for key in ("scope", "reason"):
        require(isinstance(data[key], str) and 0 < len(data[key].strip()) <= 1000, f"Invalid {key}")
    return {"mode": "explicit_request", "head_sha": head, "reviewed_sha": before, "workflow": workflow, "scope": data["scope"]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path.cwd())
    parser.add_argument("--workflow", required=True)
    parser.add_argument("--before", required=True)
    parser.add_argument("--head", required=True)
    parser.add_argument("--fetch-missing", action="store_true")
    args = parser.parse_args()
    try:
        result = validate(args.root, args.workflow, args.before, args.head, args.fetch_missing)
    except (ValueError, UnicodeError, subprocess.CalledProcessError, OSError) as exc:
        parser.exit(1, f"CI request rejected: {exc}\n")
    print(json.dumps(result, ensure_ascii=True))


if __name__ == "__main__":
    main()
