"""Reader plot registrations must resolve to a local asset or viewer factory."""
import base64
import gzip
import json
from pathlib import Path
import re
import shutil
import subprocess
import unittest

FRONTEND = Path(__file__).resolve().parents[1] / "frontend"


class TestReaderPlotAssets(unittest.TestCase):
    def test_archived_alg_data_chunks_are_present_and_decodable(self):
        plots = FRONTEND / "plots"
        for slug, count, traces in (
            ("alg_04_whitney_umbrella", 1, 19),
            ("alg_06_cayley_cubic", 8, 10),
        ):
            with self.subTest(plot=slug):
                html = (plots / f"{slug}.html").read_text(encoding="utf-8")
                filenames = re.findall(rf'<script src="({slug}_data_[0-9]+\.js)"></script>', html)
                self.assertEqual(filenames, [f"{slug}_data_{i}.js" for i in range(1, count + 1)])
                encoded = []
                for filename in filenames:
                    wrapper = (plots / filename).read_text(encoding="ascii")
                    match = re.fullmatch(r'window\.atlasArchivedPlotParts\.push\("([A-Za-z0-9+/=]+)"\);\n', wrapper)
                    self.assertIsNotNone(match, filename)
                    encoded.append(match[1])
                pool = json.loads(gzip.decompress(base64.b64decode("".join(encoded), validate=True)))
                self.assertEqual(len(pool), traces)

    def test_archived_fractal_payloads_have_all_plot_states(self):
        plots = FRONTEND / "plots"
        for slug, traces in (
            ("am1_20_takagi", 1),
            ("gmt_03_koch", 7),
            ("gmt_03_sierpinski", 7),
        ):
            with self.subTest(plot=slug):
                html = (plots / f"{slug}.html").read_text(encoding="utf-8")
                self.assertIn(f'<script src="{slug}_data.js"></script>', html)
                wrapper = (plots / f"{slug}_data.js").read_text(encoding="ascii")
                match = re.fullmatch(r'window\.atlasFractalPlot = "([A-Za-z0-9+/=]+)";\n', wrapper)
                self.assertIsNotNone(match)
                element, data, layout, config = json.loads(
                    gzip.decompress(base64.b64decode(match[1], validate=True))
                )
                self.assertIn(f'id="{element}"', html)
                self.assertTrue(config["responsive"])
                self.assertEqual(len(data), traces)
                if traces > 1:
                    steps = layout["updatemenus"][0]["buttons"]
                    self.assertEqual([step["label"] for step in steps], list("0123456"))
                    for idx, step in enumerate(steps):
                        self.assertEqual(
                            step["args"][0]["visible"], [i == idx for i in range(traces)]
                        )

    @unittest.skipUnless(shutil.which("node"), "Node.js unavailable")
    def test_registered_plots_are_resolvable(self):
        script = r"""
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const vm = require("node:vm");
const root = process.argv[1];
const plots = path.join(root,"plots");
const source = fs.readFileSync(path.join(root,"preview.js"),"utf8");

function literal(pattern) {
    const match = source.match(pattern);
    assert(match, "Reader registration syntax no longer matches "+pattern);
    return vm.runInNewContext("("+match[1]+")",{}, {timeout:300});
}
const chapter = literal(/const ATLAS_AM2_PLOTS=(Object\.freeze\(\{[\s\S]*?\n\}\));/);
const local = literal(/const ATLAS_LOCAL_PLOT_ANCHORS=(Object\.freeze\(\{[\s\S]*?\n\}\));/);
const standalone = literal(/const standalone=(\[[^\n]+?\])\.includes\(id\)/);
const parts = literal(/const recoveredParts=(\{[^}]+\})\[id\]/);
assert.equal(local["AM1-20"]["am1_20_takagi.html"], "prz:am1-20-takagi");
assert.equal(local["GMT-06"]["gmt_03_cantor_iterations_archive.html"], "thm:cantor-dimension-26");
for (const id of ["gmt_03_koch.html", "gmt_03_sierpinski.html"])
    assert.equal(local["GMT-06"][id], "prz:gmt-03-koch-sierpinski");
const gmk = {
  "GMK-21": ["gmk_21_antipodal_quotient.html", "gmk:fig:klein-eliptyczna-iloraz"],
  "GMK-31": ["dg_13_hyperbolic_models.html", "gmk:fig:hip-modele"],
  "GMK-33": ["gmk_33_horocycle_limit.html", "gmk:fig:hip-granica"],
  "GMK-40": ["dg_14_geodesic_triangles.html", "gmk:fig:porownanie-right"],
  "GMK-44": ["gmk_44_cone_sections.html", "gmk:fig:afin-quadric-cone-sections"],
  "GMK-51": ["gmk_51_conic_charts.html", "gmk:fig:rzutowa-trzy-mapy-stozkowej"],
  "GMK-55": ["al_27_two_reflections.html", "gmk:fig:klein-dwa-odbicia"]
};
const gmkSources = path.join(root,"..","..","chapters","pl","model_geometries");
const gmkAdditional = [["GMK-44",["gmk_44_quadrics_central.html","gmk:fig:afin-quadric-quadrics-central"]],["GMK-44",["gmk_44_quadrics_parabolic.html","gmk:fig:afin-quadric-quadrics-parabolic"]],["GMK-44",["gmk_44_quadrics_cylinders.html","gmk:fig:afin-quadric-quadrics-cylinders"]],["GMK-51",["gmk_51_quadric_rulings.html","gmk:fig:rzutowa-kwadryka-rodziny"]],["GMK-45",["gmk_45_simplex_barycenter.html","gmk:fig:afin-figury-simplex"]],["GMK-48",["gmk_48_desargues_space.html","gmk:fig:rzutowa-desargues-przestrzenny"]],["GMK-11",["gmk_11_sphere_arc_chord.html","gmk:fig:sfera-cieciwa-luk"]],["GMK-13",["gmk_13_spherical_triangle.html","gmk:fig:trojkat-sferyczny"]],["GMK-15",["gmk_15_spherical_incircle.html","gmk:fig:sfera-centra-incircle"]],["GMK-16",["gmk_16_spherical_polar.html","gmk:fig:sfera-trig-polar"]],["GMK-19",["gmk_19_sphere_regular_tiles.html","gmk:fig:sfera-wielokaty-podzial"]],["GMK-34",["gmk_34_hyperboloid_geodesic.html","gmk:fig:hip-lorentz-geodesic"]],["GMK-34",["gmk_34_hyperboloid_projections.html","gmk:fig:hip-lorentz-projections"]],["GMK-08",["gmk_08_euler_ninepoints.html","gmk:fig:dziewiec-punktow"]],["GMK-08",["gmk_08_ceva_concurrence.html","gmk:fig:ceva"]],["GMK-41",["gmk_41_inversion_point.html","gmk:fig:inv-konstrukcja"]],["GMK-32",["gmk_32_hyperbolic_parallel.html","gmk:fig:hip-rownoleglosc"]],["GMK-42",["gmk_42_affine_shear.html","gmk:fig:afiniczna-shear"]],["GMK-51",["gmk_51_pascal_dynamic.html","gmk:fig:rzutowa-pascal"]],["GMK-03",["gmk_03_euclidean_triangle_centers.html","gmk:fig:cztery-obiekty"]],["GMK-13",["gmk_13_spherical_triangle_centers.html","gmk:fig:sfera-srodkowa-dwusieczna-symediana"]],["GMK-25",["gmk_23_elliptic_triangle_centers.html","gmk:fig:el-srodkowe-znak"]],["GMK-37",["gmk_35_hyperbolic_triangle_centers.html","gmk:fig:hip-centers-altitudes"]],["GMK-18",["gmk_18_spherical_ceva_menelaus.html","gmk:fig:sfera-ceva-menelaos"]],["GMK-28",["gmk_28_elliptic_ceva_menelaus.html","gmk:fig:el-ceva-menelaos"]],["GMK-37",["gmk_37_hyperbolic_ceva_menelaus.html","gmk:fig:hip-centers-menelaus"]],["GMK-15",["gmk_15_spherical_circumcircle.html","gmk:fig:sfera-centra-circum"]]];
for (const [module,[id,label]] of [...Object.entries(gmk),...gmkAdditional]) {
    assert.equal(local[module][id],label);
    assert(standalone.includes(id),"GMK standalone missing: "+id);
    const files=fs.readdirSync(gmkSources).filter(f=>f.startsWith(module.slice(4)+"-"));
    assert.equal(files.length,1,module);
    const tex=fs.readFileSync(path.join(gmkSources,files[0]),"utf8");
    assert.equal(tex.split("\\label{"+label+"}").length-1,1,module+" anchor");
}
const ids = new Map();
function add(id,owner) {
    assert.match(id,/^[a-z0-9_]+\.html$/);
    if (!ids.has(id)) ids.set(id,new Set());
    ids.get(id).add(owner);
}
for (const [owner,value] of Object.entries(chapter))
    for (const id of [].concat(value)) add(id,owner);
for (const [owner,value] of Object.entries(local))
    for (const id of Object.keys(value)) add(id,owner);
assert(ids.size>0);

const html = fs.readFileSync(path.join(plots,"viewer.html"),"utf8");
const viewer = fs.readFileSync(path.join(plots,"viewer.js"),"utf8");
const context = vm.createContext({});
const scripts = [...html.matchAll(/src="\/assets\/plots\/([a-z0-9-]+-figures\.js)"/g)];
assert(scripts.length>0);
for (const [,file] of scripts) {
    vm.runInContext(fs.readFileSync(path.join(plots,file),"utf8"),context,{
        timeout:1000,filename:file
    });
}
const viewerGlobals = [...viewer.matchAll(/\.\.\.globalThis\.(atlas\w+Figures)/g)].map(m=>m[1]);
assert(viewerGlobals.length>0);
const factories = Object.assign({}, ...viewerGlobals.map(key=>context[key]));

function requireFile(file,location) {
    const full = path.join(plots,file);
    assert(fs.existsSync(full) && fs.statSync(full).isFile() && fs.statSync(full).size>0,
        location+": brak pliku "+file);
}
for (const [id,owners] of ids) {
    const location = [...owners].join(", ")+" ("+id+")";
    if (Object.hasOwn(parts,id)) {
        const count = parts[id];
        assert(Number.isInteger(count) && count>0,location+": zły licznik części");
        for (let i=0;i<count;i++) requireFile(id.replace(/\.html$/,".part"+i+".txt"),location);
    } else if (standalone.includes(id)) {
        requireFile(id,location);
    } else {
        assert(Object.hasOwn(factories,id) && typeof factories[id]==="function",
            location+": brak fabryki w viewer.js");
    }
}
"""
        subprocess.run(["node", "-e", script, str(FRONTEND)], check=True)
