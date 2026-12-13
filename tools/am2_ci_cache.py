#!/usr/bin/env python3
"""Exact-input cache for the AM2 native TeX build. Never grants audit status."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys

JOB = "mathematical_analysis_ii"
BOOKDIR = Path("books/pl")
EXTERNAL = BOOKDIR / "extended_differentiation_integration.aux"
OUTPUTS = tuple(JOB + "." + ext for ext in ("pdf", "aux", "log"))
GENERATED = {JOB + "." + ext for ext in ("pdf", "aux", "log", "toc", "out", "fls", "synctex.gz")}
GIT_INPUTS = (
    "books/pl", "chapters/pl/mathematical_analysis_ii", "assets", "sources",
    "latex", "shared", "application/config/preambles", "catalog/books.json",
    "tools/am2_ci_cache.py", ".github/workflows/rtpc-fsg-validation.yml",
)
UNSTABLE = re.compile(
    r"Label\(s\) may have changed|Rerun to get cross-references right|"
    r"Rerun to get outlines right|There were undefined references"
)
BAD_LOG = re.compile(
    r"Undefined control sequence|There were undefined references|"
    r"There were multiply-defined labels|LaTeX Warning: (Reference|Citation).*undefined|"
    r"Overfull \\hbox|Missing character|destination with the same identifier|Missing (AF|RTPC) reference"
)


def digest(path):
    if not path.is_file():
        raise ValueError(f"Missing/nonregular input: {path}")
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def tex_packages(inventory):
    """Keep package versions relevant to TeX and fonts, not cloud agents."""
    prefixes = ("texlive", "tex-common", "tex-gyre", "lmodern", "fonts-",
                "xfonts-", "libkpathsea", "libptexenc", "libsynctex",
                "libtex", "libfont", "libfreetype", "libharfbuzz",
                "poppler", "libpoppler", "ghostscript", "libgs", "dvisvgm")
    rows = [line for line in inventory.decode("utf-8").splitlines()
            if line.split("\t", 1)[0].startswith(prefixes)]
    if not any(line.startswith("texlive-base\t") for line in rows):
        raise ValueError("Native TeX package inventory incomplete")
    return "\n".join(sorted(rows)).encode()


def binary_inputs(name):
    executable = shutil.which(name)
    if not executable:
        raise ValueError(f"Missing native tool: {name}")
    paths = {str(Path(executable).resolve())}
    listing = subprocess.check_output(["ldd", executable], text=True)
    for line in listing.splitlines():
        if "not found" in line:
            raise ValueError(f"Unresolved shared library: {line}")
        match = re.search(r"(?:=>\s+|^\s*)(/\S+)\s+\(", line)
        if match:
            paths.add(str(Path(match.group(1)).resolve()))
    if len(paths) < 2:
        raise ValueError(f"No native library evidence: {name}")
    return {path: digest(Path(path)) for path in sorted(paths)}


def format_identity(root):
    path = subprocess.check_output(
        ["kpsewhich", "-progname=pdflatex", "-engine=pdftex", "-format=fmt", "pdflatex.fmt"],
        text=True, cwd=root / BOOKDIR,
    ).strip()
    if not path:
        raise ValueError("Missing selected pdflatex format")
    selected = Path(path)
    if not selected.is_absolute():
        selected = root / BOOKDIR / selected
    selected = selected.resolve()
    return {str(selected): digest(selected)}


def key(root):
    # The complete external AUX is deliberate. Actual recorded inputs are
    # independently verified on every reuse, including files outside these trees.
    tracked = subprocess.check_output(
        ["git", "-C", str(root), "ls-files", "--stage", "-z", "--", *GIT_INPUTS]
    )
    if not tracked or not (root / EXTERNAL).stat().st_size:
        raise ValueError("Missing source inputs or RTPC AUX")
    inventory = subprocess.check_output(["dpkg-query", "-W", "-f", "\x24{Package}\t\x24{Version}\n"])
    packages = tex_packages(inventory)
    engine = subprocess.check_output(["pdflatex", "--version"])
    env = {k: v for k, v in os.environ.items()
           if k.startswith("TEX") or k in ("ImageOS", "ImageVersion", "RUNNER_OS",
                                            "RUNNER_ARCH", "LANG", "LC_ALL",
                                            "LC_CTYPE", "TZ", "SOURCE_DATE_EPOCH",
                                            "LD_LIBRARY_PATH")}
    config_paths = subprocess.check_output(["kpsewhich", "-all", "texmf.cnf"], text=True).splitlines()
    if not config_paths:
        raise ValueError("Missing native TeX configuration")
    payload = {
        "schema": 3,
        "native_format": format_identity(root),
        "format_epoch": 1767225600,
        "tracked": hashlib.sha256(tracked).hexdigest(),
        "external_aux": digest(root / EXTERNAL),
        "packages": hashlib.sha256(packages).hexdigest(),
        "engine": hashlib.sha256(engine).hexdigest(),
        "binary_inputs": {name: binary_inputs(name) for name in ("pdflatex", "kpsewhich")},
        "texmf_config": {p: digest(Path(p)) for p in config_paths},
        "env": env,
        "memory": ["10000000", "5000000"],
    }
    diagnostics = {k: hashlib.sha256(json.dumps(v, sort_keys=True).encode()).hexdigest()
                   for k, v in payload.items()}
    diagnostics["full_package_inventory"] = hashlib.sha256(inventory).hexdigest()
    print("AM2 key components: " + json.dumps(diagnostics, sort_keys=True), file=sys.stderr)
    return hashlib.sha256(json.dumps(payload, sort_keys=True).encode()).hexdigest()


def path_id(root, path):
    path = Path(os.path.abspath(path))
    if path.is_relative_to(root):
        return "repo:" + path.relative_to(root).as_posix()
    return "abs:" + str(path)


def input_path(root, identifier):
    if identifier.startswith("repo:"):
        relative = Path(identifier[5:])
        if relative.is_absolute() or ".." in relative.parts:
            raise ValueError("Invalid repository input path")
        return root / relative
    if identifier.startswith("abs:") and Path(identifier[4:]).is_absolute():
        return Path(identifier[4:])
    raise ValueError("Invalid input identifier")


def capture_inputs(root, recorder):
    cwd = root / BOOKDIR
    own = {path_id(root, cwd / name) for name in GENERATED}
    inputs = {}
    for line in recorder.read_text(encoding="utf-8").splitlines():
        if line.startswith("PWD "):
            cwd = Path(line[4:])
        elif line.startswith("INPUT "):
            path = cwd / line[6:]
            identifier = path_id(root, path)
            if identifier not in own:
                inputs[identifier] = digest(input_path(root, identifier))
    required = {path_id(root, root / BOOKDIR / (JOB + ".tex")),
                path_id(root, root / EXTERNAL)}
    if not required.issubset(inputs):
        raise ValueError("Recorder did not identify AM2 source and RTPC AUX")
    if not any(p.startswith("repo:chapters/pl/mathematical_analysis_ii/") for p in inputs):
        raise ValueError("Recorder did not identify AM2 chapters")
    return inputs


def checked_outputs(directory):
    hashes = {}
    for name in OUTPUTS:
        path = directory / name
        if path.is_symlink() or not path.is_file() or path.stat().st_size == 0:
            raise ValueError(f"Missing/invalid output: {name}")
        hashes[name] = digest(path)
    log = (directory / (JOB + ".log")).read_text(encoding="utf-8", errors="replace")
    if BAD_LOG.search(log) or UNSTABLE.search(log):
        raise ValueError("AM2 log is not clean and stable")
    if not (directory / (JOB + ".pdf")).open("rb").read(5) == b"%PDF-":
        raise ValueError("Invalid PDF header")
    return hashes


def pack(root, cache, recorder, fingerprint):
    inputs = capture_inputs(root, recorder)
    outputs = checked_outputs(root / BOOKDIR)
    if cache.exists():
        shutil.rmtree(cache)
    cache.mkdir(parents=True)
    for name in OUTPUTS:
        shutil.copyfile(root / BOOKDIR / name, cache / name)
    manifest = {
        "schema": 1, "key": fingerprint,
        "origin_sha": os.environ.get("GITHUB_SHA", ""),
        "origin_run": os.environ.get("GITHUB_RUN_ID", ""),
        "inputs": inputs, "outputs": outputs,
    }
    (cache / "manifest.json").write_text(json.dumps(manifest, sort_keys=True), encoding="utf-8")
    return manifest


def restore(root, cache, fingerprint):
    manifest = json.loads((cache / "manifest.json").read_text(encoding="utf-8"))
    if manifest["schema"] != 1 or manifest["key"] != fingerprint:
        raise ValueError("Cache identity mismatch")
    if not re.fullmatch(r"[0-9a-f]{40}", manifest["origin_sha"]) or not manifest["origin_run"].isdigit():
        raise ValueError("Missing provenance")
    if not manifest["inputs"] or checked_outputs(cache) != manifest["outputs"]:
        raise ValueError("Missing inputs or changed outputs")
    required = {"repo:" + str(BOOKDIR / (JOB + ".tex")), "repo:" + str(EXTERNAL)}
    if not required.issubset(manifest["inputs"]):
        raise ValueError("Incomplete recorder evidence")
    if not any(p.startswith("repo:chapters/pl/mathematical_analysis_ii/") for p in manifest["inputs"]):
        raise ValueError("Missing chapter evidence")
    for identifier, expected in manifest["inputs"].items():
        if digest(input_path(root, identifier)) != expected:
            raise ValueError(f"Changed input: {identifier}")
    # All checks precede any output writes. Failure during copy is a hard
    # failure, rather than continuing with a partly restored document.
    for name in OUTPUTS:
        shutil.copyfile(cache / name, root / BOOKDIR / name)
    print(f"Verified AM2 from run {manifest['origin_run']} at {manifest['origin_sha']}", file=sys.stderr)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=("key", "pack", "restore"))
    parser.add_argument("--root", type=Path, default=Path.cwd())
    parser.add_argument("--cache", type=Path)
    parser.add_argument("--recorder", type=Path)
    parser.add_argument("--key")
    args = parser.parse_args()
    root = args.root.resolve()
    try:
        if args.command == "key":
            print(key(root))
            return
        if not args.cache or not args.key or not re.fullmatch(r"[0-9a-f]{64}", args.key):
            raise ValueError("Cache path and exact fingerprint required")
        if args.command == "pack":
            if args.recorder is None:
                raise ValueError("Missing recorder")
            pack(root, args.cache, args.recorder, args.key)
        else:
            restore(root, args.cache, args.key)
        print("true")
    except (ValueError, KeyError, TypeError, OSError, subprocess.CalledProcessError) as exc:
        # A restore copy failure is not safe to treat as a cache miss if some
        # files have already been written. Remove all AM2 cache outputs first.
        if args.command == "restore":
            for name in OUTPUTS:
                (root / BOOKDIR / name).unlink(missing_ok=True)
        print(f"AM2 cache unavailable: {exc}", file=sys.stderr)
        if args.command == "key":
            sys.exit(1)
        print("false")


if __name__ == "__main__":
    main()
