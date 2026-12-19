"""Stage the two new HA chapters in a disposable CI checkout."""
import hashlib
import json
import re
from pathlib import Path

def load(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))

def save(path, data):
    Path(path).write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

def main():
    catp = "catalog/books.json"
    planp = "catalog/distribution_harmonic_split_plan.json"
    cat, plan = load(catp), load(planp)
    chapters = next(b["chapters"] for b in cat["books"] if b["id"] == "harmonic_analysis")
    master = Path("books/pl/harmonic_analysis.tex")
    text = master.read_text(encoding="utf-8")
    anchor = r"\setcounter{part}{2}"
    assert text.count(anchor) == 1
    active = [r for r in plan["chapters"] if r["new_document"] in ("HA-07", "HA-08") and r["target_path"]]
    if active:
        assert len(active) == 2
        for row, name, digest in zip(active, ("ha07-discrete-fourier.tex", "ha08-fast-fourier.tex"), ("6233ccd528e8ab65b0217487cddaf629f0c8f539", "e88eec5f7e161e4981d27dfbfcde524c1be50fa3")):
            source = Path("audits/harmonic_analysis/candidates") / name
            raw = source.read_bytes()
            assert hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest() == digest
            assert row["target_path"] in chapters
            assert Path(row["target_path"]).read_bytes() == raw
            if row["new_document"] == "HA-08":
                snippets = re.findall(r"\\begin\{lstlisting\}[^\n]*\n(.*?)\\end\{lstlisting\}", raw.decode("utf-8"), re.S)
                assert len(snippets) == 1
                exec(compile(snippets[0], str(source), "exec"), {})
        print("HA07/HA08 already active: reviewed blobs and FFT listing PASS")
        return
    additions = []
    labels = set()
    for number, name, suffix, digest in (
        (7, "ha07-discrete-fourier.tex", "dyskretna-transformacja-fouriera", "6233ccd528e8ab65b0217487cddaf629f0c8f539"),
        (8, "ha08-fast-fourier.tex", "algorytmy-szybkiej-transformacji-fouriera", "e88eec5f7e161e4981d27dfbfcde524c1be50fa3"),
    ):
        source = Path("audits/harmonic_analysis/candidates") / name
        raw = source.read_bytes()
        assert hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest() == digest
        content = raw.decode("utf-8")
        current = re.findall(r"\\label\{([^}]+)\}", content)
        assert len(current) == len(set(current)) == 12
        assert not labels.intersection(current)
        labels.update(current)
        target = Path(f"chapters/pl/harmonic_analysis/{number:02d}-{suffix}.tex")
        assert not target.exists()
        index = next(i for i, p in enumerate(chapters) if f"/{number-1:02d}-" in p)
        chapters.insert(index + 1, str(target))
        target.write_bytes(raw)
        row = next(r for r in plan["chapters"] if r["new_document"] == f"HA-{number:02d}")
        assert row["target_path"] is None
        row.update(target_path=str(target), status="active_new_pending_regression")
        additions.extend([rf"\setcounter{{section}}{{{number-1}}}", r"\input{../../" + str(target) + "}"])
        if number == 8:
            snippets = re.findall(r"\\begin\{lstlisting\}[^\n]*\n(.*?)\\end\{lstlisting\}", content, re.S)
            assert len(snippets) == 1
            exec(compile(snippets[0], str(source), "exec"), {})
            print("FFT listing numerical checks PASS")
    additions.insert(0, r"\part{Dyskretna analiza Fouriera}")
    master.write_text(text.replace(anchor, "\n".join(additions) + "\n" + anchor), encoding="utf-8")
    save(catp, cat)
    save(planp, plan)
    print("HA07/HA08 candidate stage: 25 active chapters, 24 new labels")

if __name__ == "__main__":
    main()
