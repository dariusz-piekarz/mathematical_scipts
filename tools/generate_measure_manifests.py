"""Generate current ME/GMT manifests from the active book catalog."""
import argparse
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    books = json.loads((ROOT / "catalog/books.json").read_text(encoding="utf-8"))["books"]
    failed = False
    def record(path):
        data = (ROOT / path).read_bytes()
        return {"path": path, "sha256": hashlib.sha256(data).hexdigest(), "size_bytes": len(data)}
    for book in books:
        if book["id"] not in ("measure_theory", "geometric_measure_theory"):
            continue
        manifest = {"version": 1, "language": book["language"], "book": book["entrypoint"],
                    "chapters": [record(p) for p in book["chapters"]],
                    "supplements": [record(p) for p in book["supplements"]]}
        target = ROOT / "catalog" / (book["id"] + "_manifest.json")
        output = json.dumps(manifest, ensure_ascii=False, indent=2) + "\n"
        if args.check:
            if not target.exists() or target.read_text(encoding="utf-8") != output:
                print(f"Stale manifest: {target.name}")
                failed = True
        else:
            target.write_text(output, encoding="utf-8")
            print(target.name)
    return int(failed)

if __name__ == "__main__":
    raise SystemExit(main())
