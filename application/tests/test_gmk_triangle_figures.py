"""Numerical regression checks for the four interactive triangle geometries."""
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
PLOTS = ROOT / "frontend" / "plots"
FIXTURES = Path(__file__).resolve().parent / "fixtures" / "gmk_triangle"
FILES = (
    "gmk_03_euclidean_triangle_centers.html",
    "gmk_13_spherical_triangle_centers.html",
    "gmk_15_spherical_circumcircle.html",
    "gmk_18_spherical_ceva_menelaus.html",
    "gmk_23_elliptic_triangle_centers.html",
    "gmk_28_elliptic_ceva_menelaus.html",
    "gmk_35_hyperbolic_triangle_centers.html",
    "gmk_37_hyperbolic_ceva_menelaus.html",
)


class GmkTriangleFigures(unittest.TestCase):
    def test_exact_shared_math_and_geometry(self):
        # The two geometry helpers are copies of shared code embedded in the
        # standalone assets. Guard this equality before exercising the helpers.
        for helper, indices in (
            ("elliptic_base.js", (4, 5)),
            ("hyp_math.js", (6, 7)),
        ):
            core = (FIXTURES / helper).read_text(encoding="utf-8").split("module.exports")[0].strip()
            for index in indices:
                self.assertIn(core, (PLOTS / FILES[index]).read_text(encoding="utf-8"))
        self.assertIn(
            (PLOTS / FILES[1]).read_text(encoding="utf-8").split('<script id="math-core">')[1].split("</script>")[0],
            (PLOTS / FILES[2]).read_text(encoding="utf-8"),
        )
        with tempfile.TemporaryDirectory() as directory:
            tmp = Path(directory)
            for path in FIXTURES.iterdir():
                shutil.copyfile(path, tmp / path.name)
            for name in FILES:
                shutil.copyfile(PLOTS / name, tmp / name)
            for name in (
                "test_euclidean_triangle.cjs",
                "test_triangle.cjs",
                "test_ceva.cjs",
                "test_elliptic_math.cjs",
                "test_hyp_math.cjs",
            ):
                with self.subTest(geometry=name):
                    subprocess.run(["node", str(tmp / name)], check=True)
