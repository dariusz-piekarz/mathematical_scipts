"""Materialize the HA06 candidate in a disposable CI checkout only."""
import hashlib
import json
import re
from pathlib import Path

def load(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))

def save(path, data):
    Path(path).write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

def blob(data):
    return hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()

def splice(s, start, end, replacement):
    assert s.count(start) == s.count(end) == 1, (start, end)
    a, b = s.index(start), s.index(end)
    assert a < b
    return s[:a] + replacement + s[b:]

def main():
    mp = "catalog/ha06_relocation_draft.json"
    manifest = load(mp)
    assert manifest["status"] == "draft"
    draft = Path(manifest["candidate_path"])
    raw = draft.read_bytes()
    assert blob(raw) == manifest["candidate_blob"]
    candidate = raw.decode("utf-8")
    a, b, c = manifest["relocations"]
    assert [a["source_document"], b["source_document"], c["source_document"]] == ["HA-01", "HA-03", "HA-04"]
    assert a["target_path"] == b["target_path"] == c["target_path"]
    target = Path(a["target_path"])
    assert not target.exists()
    pattern = re.compile(r"\\label\{([^}]+)\}")
    labels = pattern.findall(candidate)
    moved = [label for row in (a, b, c) for label in row["labels"] + row["post_split_labels"]]
    assert len(labels) == len(set(labels)) == 34
    assert set(labels) == set(moved + manifest["new_labels"])
    for row in (a, b, c):
        path = Path(row["source_path"])
        raw = path.read_bytes()
        assert blob(raw) == row["current_source_blob"], path
        original = raw.decode("utf-8")
        if row is a:
            anchor = "Do zapisu sum prostokątnych wystarczy skończony wielomian"
            assert original.count(anchor) == 1
            updated = original[:original.index(anchor)] + "Wielowymiarowe szeregi Fouriera omawiamy w HA-06.\n"
        elif row is b:
            anchor = r"\subsection{Iloczynowe aproksymacje jedności na torusie}"
            zeta = r"\begin{przyklad}[Sumy odwrotności kwadratów i czwartych potęg]"
            assert original.count(anchor) == original.count(zeta) == 1
            start = original.index(zeta)
            end = original.index(r"\end{przyklad}", start) + len(r"\end{przyklad}")
            assert original.index(anchor) < start < end
            updated = original[:original.index(anchor)] + original[start:end] + "\n"
            updated = updated.replace("półgrupową, którą udowodnimy niżej dla dowolnych\nfunkcji całkowalnych.", "półgrupową, którą udowodnimy w HA-06 dla dowolnych\nfunkcji całkowalnych.")
            updated += "\nWielowymiarowe aproksymacje jedności i półgrupę Poissona omawiamy w HA-06.\n"
        else:
            anchor = r"\subsection{Gładkie funkcje na torusie i szybko malejące ciągi}"
            bridge = "Dalsze wyniki o zbieżności prawie wszędzie omawiamy w HA-05."
            assert original.count(anchor) == original.count(bridge) == 1
            updated = original[:original.index(anchor)] + "Gładkie funkcje i dystrybucje na torusie omawiamy w HA-06.\n\n" + original[original.index(bridge):]
        assert set(pattern.findall(original)) - set(pattern.findall(updated)) == set(row["labels"] + row["post_split_labels"])
        path.write_text(updated, encoding="utf-8")
    target.write_text(candidate, encoding="utf-8")
    catp = "catalog/books.json"
    cat = load(catp)
    ha = next(x for x in cat["books"] if x["id"] == "harmonic_analysis")
    chapters = ha["chapters"]
    assert str(target) not in chapters
    chapters.insert(next(i for i, p in enumerate(chapters) if "/05-sumowalnosc-" in p) + 1, str(target))
    save(catp, cat)
    pp = "catalog/distribution_harmonic_split_plan.json"
    plan = load(pp)
    row = next(x for x in plan["chapters"] if x["new_document"] == "HA-06")
    assert row["target_path"] is None
    row.update(target_path=str(target), status="active_new_pending_regression")
    save(pp, plan)
    master = Path("books/pl/harmonic_analysis.tex")
    s = master.read_text(encoding="utf-8")
    anchor = r"\setcounter{part}{2}"
    assert s.count(anchor) == 1
    s = s.replace(anchor, r"\setcounter{section}{5}" + "\n" +
                  r"\input{../../" + str(target) + "}\n" + anchor)
    master.write_text(s, encoding="utf-8")
    ap = "application/config/ALIASY_PO_SCALENIACH.json"
    cfg = load(ap)
    aliases = cfg["qualified_label_aliases"]
    keys = {(x["old_document"], x["old_label"]): x for x in aliases}
    assert len(keys) == len(aliases)
    for row in (a, b, c):
        for entry in row["retarget_existing_aliases"]:
            key = (entry["old_document"], entry["old_label"])
            assert keys[key]["target_document"] == row["source_document"]
            keys[key].update(entry)
        for entry in row["additional_aliases"]:
            key = (entry["old_document"], entry["old_label"])
            assert key not in keys
            aliases.append(entry)
            keys[key] = entry
        row["status"] = "active"
    save(ap, cfg)
    manifest["status"] = "active"
    save(mp, manifest)
    print("HA06 temporary relocation: 32 moved labels, 2 new labels, 61 aliases")

if __name__ == "__main__":
    main()
