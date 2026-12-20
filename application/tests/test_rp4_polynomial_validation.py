"""RP4-15 must reproduce the lab split and its cross-validation results."""
import pathlib
import shutil
import subprocess
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]


class TestRP4PolynomialValidation(unittest.TestCase):
    @unittest.skipUnless(shutil.which("node"), "Node.js unavailable")
    def test_ridge_predictions_and_scores_against_sklearn(self):
        script = r"""
const assert=require("node:assert/strict");
require(process.argv[1]);
const f=globalThis.atlasRPFigures["rp4_15_polynomial_validation.html"]();
const near=(x,y)=>assert(Math.abs(x-y)<2e-12,[x,y]);
const ref=[
 [0.9789312267047178,1.0201159959067385,[-0.835967963363184,-0.07720975140898889,0.6815484605452063,1.4403066724994016,2.1990648844535965]],
 [0.3088237458227442,0.31908935947949557,[-2.9991305137560884,0.07326912427087251,1.6432661314315644,1.7108605077259877,0.2760522531541421]],
 [0.3010405317228154,0.31922150209243816,[-3.223847517493457,0.15156948000335735,1.6385539503319915,1.6219110219634407,0.48644582336870057]],
 [0.2993019519499421,0.3264339940973232,[-3.3463184880606707,0.18253145175349472,1.6035421116943724,1.653360089100204,0.36738525437075575]],
 [0.2949349526258032,0.3217983970578383,[-3.1963387998462336,0.17445148332526295,1.6013014674576012,1.6614292890855795,0.21105450417073818]],
 [0.29485894452059636,0.32333751290431023,[-3.166375093511046,0.1760111883192106,1.6004013741164385,1.6630420064923415,0.2436374442137056]],
 [0.2917849500327748,0.3211476127005596,[-3.0214288160560083,0.18772909818045735,1.5987135274693702,1.6508322996130822,0.0814525390052645]],
 [0.2917693938841076,0.3209933826106397,[-2.975610082310138,0.1941080128567274,1.594630437034873,1.6571960274319402,0.13252442831447642]]
];
// The reference was independently evaluated using the existing scikit-learn program.
const init=f.compute([2]);
assert.deepEqual(f.controls[0].options.map(x=>x.value),[1,2,3,4,5,6,7,8]);
const boot=init.data.slice(1,3);
assert.equal(boot[0].x.length,88);
assert.equal(boot[1].x.length,22);
assert.equal(new Set([...boot[0].x,...boot[1].x]).size,110);
for(let d=1;d<=8;d++){
 const out=f.compute([d]),m=out.layoutPatch.meta;
 near(m.train,ref[d-1][0]);
 near(m.validation,ref[d-1][1]);
 assert.equal(m.best,2);
 assert.deepEqual(m.counts,Array.from({length:5},()=>[88,22]));
 assert.deepEqual(out.data.slice(1,3),boot);
 assert.deepEqual(out.data.slice(3),init.data.slice(3));
 assert.equal(out.layoutPatch.shapes[0].x0,d);
 for(const [j,k] of [0,50,100,150,200].entries()){
   near(out.data[0].x[k],j-2);
   near(out.data[0].y[k],ref[d-1][2][j]);
 }
}
assert(init.layoutPatch.meta.train>f.compute([4]).layoutPatch.meta.train);
assert(init.layoutPatch.meta.validation<f.compute([4]).layoutPatch.meta.validation);
"""
        subprocess.run(["node", "-e", script, str(ROOT / "application/frontend/plots/rp-figures.js")],
                       check=True, capture_output=True, text=True)
