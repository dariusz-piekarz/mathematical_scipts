"""Generate current measure and algebra manifests from the active book catalog."""
import argparse
import hashlib
import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--book", choices=("P1", "P2", "P3", "P4", "ME", "GMT", "GRTOP", "GLR", "GMK", "AA", "AP", "TG", "TR", "RU", "RRZ", "LIE", "DA", "AL", "TS", "ALG", "ALG-II", "ALG-III", "AZ1", "GWY", "AWY", "PRMO", "GMET", "RGA", "GOM", "TL", "TCN", "ANI1", "ANI2", "ANI3", "ANI4", "ASY", "TA", "RC", "AMM", "GW", "GRF", "AGRF", "TGRF", "DGR", "TWZ"))
    parser.add_argument("--batch-size", type=int, default=5)
    args = parser.parse_args()
    if args.batch_size < 1:
        parser.error("--batch-size must be positive")
    selected = {"P1": "probability_volume_i", "P2": "probability_volume_ii", "P3": "probability_volume_iii", "P4": "probability_volume_iv", "GRTOP": "topological_groups", "GLR": "lie_groups", "GMK": "model_geometries", "ME": "measure_theory", "GMT": "geometric_measure_theory", "AA": "abstract_algebra", "AP": "commutative_algebra", "TG": "galois_theory", "TR": "representation_theory", "RU": "fractional_calculus", "RRZ": "ordinary_differential_equations", "LIE": "lie_algebras", "DA": "differential_algebra", "AL": "linear_algebra", "TS": "control_theory", "ALG": "algebraic_geometry", "ALG-II": "algebraic_geometry_volume_ii", "ALG-III": "algebraic_geometry_volume_iii", "AZ1": "complex_analysis_i", "GWY": "convex_geometry", "AWY": "convex_analysis", "PRMO": "mathematical_programming", "GMET": "metric_geometry", "RGA": "real_analytic_geometry", "GOM": "o_minimal_geometry", "TL": "elementary_number_theory", "TCN": "nonarchimedean_fields", "ANI1": "nonarchimedean_analysis_i", "ANI2": "nonarchimedean_analysis_ii", "ANI3": "nonarchimedean_analysis_iii", "ANI4": "nonarchimedean_analysis_iv", "ASY": "asymptotic_analysis", "TA": "approximation_theory", "RC": "integral_equations", "AMM": "metric_measure_analysis", "GW": "graph_and_knot_theory",
                "GRF": "graph_theory", "AGRF": "graph_algorithms", "TGRF": "topological_graph_theory",
                "DGR": "discrete_geometry", "TWZ": "knot_theory"}
    books = json.loads((ROOT / "catalog/books.json").read_text(encoding="utf-8"))["books"]
    failed = False
    def record(path):
        data = subprocess.check_output(["git", "show", f"HEAD:{path}"], cwd=ROOT)
        return {"path": path, "sha256": hashlib.sha256(data).hexdigest(), "size_bytes": len(data)}
    def records(paths):
        result = []
        for start in range(0, len(paths), args.batch_size):
            result.extend(record(p) for p in paths[start:start + args.batch_size])
        return result
    for book in books:
        if book["id"] not in (selected.values() if args.book else ("measure_theory", "geometric_measure_theory")):
            continue
        if args.book and book["id"] != selected[args.book]:
            continue
        manifest = {"version": 1, "language": book["language"], "book": book["entrypoint"],
                    "chapters": records(book["chapters"]),
                    "supplements": records(book.get("supplements", []))}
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
