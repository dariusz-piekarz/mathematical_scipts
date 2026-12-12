"""Materialize the HA02 candidate in a disposable CI checkout only."""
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
    mp = "catalog/ha02_relocation_draft.json"
    manifest = load(mp)
    assert manifest["status"] == "draft"
    draft = Path(manifest["candidate_path"])
    raw = draft.read_bytes()
    assert blob(raw) == manifest["candidate_blob"]
    candidate = raw.decode("utf-8")
    a, b = manifest["relocations"]
    assert [a["source_document"], b["source_document"]] == ["HA-01", "HA-04"]
    assert a["target_path"] == b["target_path"]
    target = Path(a["target_path"])
    assert not target.exists()
    pattern = re.compile(r"\\label\{([^}]+)\}")
    labels = pattern.findall(candidate)
    moved = a["labels"] + b["labels"]
    assert len(labels) == len(set(labels)) == 11
    assert set(labels) == set(moved + manifest["new_labels"])
    replacements = [
        (a, r"\subsection{Jądro Dirichleta}",
         r"\subsection{Współczynniki Fouriera na torusie wielowymiarowym}",
         "Do zapisu sum prostokątnych wystarczy skończony wielomian\n"
         r"$D_N(t)=\sum_{|k|\le N}e^{ikt}$" + ". Jego własności analityczne\n"
         "badamy w HA-02.\n\n"),
        (b, r"\subsection{Lokalizacja i kryterium Diniego}",
         r"\subsection{Zjawisko Gibbsa}",
         "Kryteria lokalnej zbieżności punktowej omówiono w HA-02.\n"
         "W tym rozdziale badamy dalsze własności szeregów Fouriera.\n\n"),
    ]
    for row, start, end, replacement in replacements:
        path = Path(row["source_path"])
        raw = path.read_bytes()
        assert blob(raw) == row["current_source_blob"], path
        original = raw.decode("utf-8")
        updated = splice(original, start, end, replacement)
        assert set(pattern.findall(original)) - set(pattern.findall(updated)) == set(row["labels"])
        path.write_text(updated, encoding="utf-8")
    target.write_text(candidate, encoding="utf-8")
    catp = "catalog/books.json"
    cat = load(catp)
    ha = next(x for x in cat["books"] if x["id"] == "harmonic_analysis")
    chapters = ha["chapters"]
    assert str(target) not in chapters
    chapters.insert(chapters.index(a["source_path"]) + 1, str(target))
    save(catp, cat)
    pp = "catalog/distribution_harmonic_split_plan.json"
    plan = load(pp)
    row = next(x for x in plan["chapters"] if x["new_document"] == "HA-02")
    assert row["target_path"] is None
    row.update(target_path=str(target), status="active_new_pending_regression")
    save(pp, plan)
    master = Path("books/pl/harmonic_analysis.tex")
    s = master.read_text(encoding="utf-8")
    anchor = r"\setcounter{section}{2}"
    assert s.count(anchor) == 1
    s = s.replace(anchor, r"\setcounter{section}{1}" + "\n" +
                  r"\input{../../" + str(target) + "}\n" + anchor)
    master.write_text(s, encoding="utf-8")
    ap = "application/config/ALIASY_PO_SCALENIACH.json"
    cfg = load(ap)
    aliases = cfg["qualified_label_aliases"]
    keys = {(x["old_document"], x["old_label"]): x for x in aliases}
    assert len(keys) == len(aliases)
    for row in (a, b):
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
    print("HA02 temporary relocation: 9 moved labels, 2 new labels, 18 aliases")

if __name__ == "__main__":
    main()
