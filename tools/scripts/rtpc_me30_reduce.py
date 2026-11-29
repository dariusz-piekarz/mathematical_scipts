"""First proof-deduplication pass for ME-30 in the isolated cutover.

Keep every statement and its original label. Preserve measure-specific
proofs, examples, RNP and equations inside proofs. Only replace reviewed
duplicate proofs with explicit cross-book proof citations.
"""
from __future__ import annotations

import argparse
from collections import Counter
import json
from pathlib import Path
import re
import subprocess

from rtpc_migration_references import ROOT, LABEL, masked_source
from rtpc_am1_cutover import save

PATH = "chapters/pl/measure_theory/30-miary-wektorowe-calka-bochnera-i-wlasnosc-radona-nikodyma.tex"
BASE_BLOB = "f1c6259b5302a114ee5fc94c12b055a8f3ce29a0"
RTPC = "chapters/pl/extended_differentiation_integration"
SPEC = json.loads((ROOT / "catalog/rtpc_me30_proof_reconciliation.json").read_text(encoding="utf-8"))


def reduce(source):
    if source == ROOT or ROOT not in source.parents:
        raise ValueError("Use the nested isolated checkout")
    blob = subprocess.check_output(["git", "-C", str(source), "rev-parse", "HEAD:" + PATH], text=True).strip()
    if blob != BASE_BLOB:
        raise ValueError(f"Unreconciled ME-30 source revision: {blob}")
    p = source / PATH
    original = p.read_text(encoding="utf-8")
    revised = original
    changes = []
    for item in SPEC:
        label, env = item["label"], item["env"]
        for target in item["refs"]:
            module, target_label = target.split("::", 1)
            number = module.split("-")[1]
            paths = list((source / RTPC).glob(number + "-*.tex"))
            if len(paths) != 1 or LABEL.findall(masked_source(paths[0].read_text(encoding="utf-8"))).count(target_label) != 1:
                raise ValueError(f"Missing proof destination {target}")
        marker = r"\label{" + label + "}"
        if revised.count(marker) != 1:
            raise ValueError(f"Missing or ambiguous source label {label}")
        end = revised.index(r"\end{" + env + "}", revised.index(marker)) + len(r"\end{" + env + "}")
        start = revised.index(r"\begin{proof}", end)
        finish = revised.index(r"\end{proof}", start) + len(r"\end{proof}")
        old = revised[start:finish]
        if revised[end:start].strip() or LABEL.search(masked_source(old)) or old.count(r"\begin{proof}") != 1:
            raise ValueError(f"Cannot safely replace proof of {label}")
        citations = " oraz ".join(r"\atlasref{" + t + "}{" + t.split("::")[0] + "}" for t in item["refs"])
        new = (r"\begin{proof}" + "\nPełny dowód podano w skrypcie RTPC ("
               + citations + ").\n" + item["explanation"] + "\n" + r"\end{proof}")
        revised = revised[:start] + new + revised[finish:]
        changes.append({"label": label, "refs": item["refs"],
                        "removed_proof_lines": len(old.splitlines()),
                        "replacement_lines": len(new.splitlines())})
    example_spec = json.loads((ROOT / "catalog/rtpc_me30_example_reconciliation.json").read_text(encoding="utf-8"))
    example_changes = []
    for item in example_spec:
        module, target_label = item["ref"].split("::", 1)
        paths = list((source / RTPC).glob(module.split("-")[1] + "-*.tex"))
        if len(paths) != 1 or LABEL.findall(masked_source(paths[0].read_text(encoding="utf-8"))).count(target_label) != 1:
            raise ValueError(f"Missing example destination {item['ref']}")
        marker = r"\label{" + item["label"] + "}"
        if revised.count(marker) != 1:
            raise ValueError(f"Missing example {item['label']}")
        start = revised.index(marker) + len(marker)
        end = revised.index(r"\end{przyklad}", start)
        old = revised[start:end]
        if LABEL.search(masked_source(old)) or r"\begin{przyklad}" in old:
            raise ValueError(f"Cannot safely replace example {item['label']}")
        new = "\n" + item["body"] + "\n"
        revised = revised[:start] + new + revised[end:]
        example_changes.append({"label": item["label"], "ref": item["ref"],
                                "old_lines": len(old.splitlines()), "new_lines": len(new.splitlines())})
    if Counter(LABEL.findall(masked_source(original))) != Counter(LABEL.findall(masked_source(revised))):
        raise ValueError("ME-30 label set changed")
    save(p, revised)
    return {"changes": changes, "example_changes": example_changes, "retained_labels": len(LABEL.findall(masked_source(revised))),
            "removed_lines": len(original.splitlines()) - len(revised.splitlines()),
            "status": "isolated_trial_not_integrated"}


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--source-root", required=True, type=Path)
    p.add_argument("--output", required=True, type=Path)
    a = p.parse_args()
    result = reduce(a.source_root.resolve())
    save(a.output, json.dumps(result, indent=2, ensure_ascii=False) + "\n")
    print(json.dumps(result, ensure_ascii=False))
