"""Cross-check RP4-12 decisions against the adjusted-p formulas."""
from pathlib import Path
import shutil
import subprocess
import unittest

FRONTEND = Path(__file__).resolve().parents[1] / "frontend"


@unittest.skipUnless(shutil.which("node"), "Node.js unavailable")
class TestMultipleTesting(unittest.TestCase):
    def test_decisions_for_all_levels_and_both_examples(self):
        script = r"""
const assert = require("node:assert/strict");
const fs = require("node:fs");
const vm = require("node:vm");
const root=process.argv[1];
const context=vm.createContext({});
vm.runInContext(fs.readFileSync(root+"/plots/rp-figures.js","utf8"),context);
const f=context.atlasRPFigures["rp4_12_multiple_testing.html"]();
const raw=[[.003,.018,.041,.2],[.004,.029,.035,.2]];
const plain=x=>JSON.parse(JSON.stringify(x));
for(let s=0;s<raw.length;s++)for(let k=1;k<=40;k++){
    const p=raw[s],m=p.length,a=k*.005;
    const {layoutPatch,data}=f.compute([a,s]);
    assert.deepEqual(plain(data[0].y),p);
    const exp=[
        p.map(v=>m*v),
        p.map((_,j)=>Math.max(...p.slice(0,j+1).map((v,i)=>(m-i)*v))),
        p.map((_,j)=>Math.min(...p.slice(j).map((v,i)=>m*v/(j+i+1))))
    ].map(row=>row.map(v=>v<=a+1e-14));
    assert.deepEqual(plain(layoutPatch.meta.decisions),exp);
    assert.deepEqual(plain(layoutPatch.meta.counts),exp.map(d=>d.filter(Boolean).length));
    assert.equal(data[4].x.length+data[5].x.length,m*3);
    for(let i=0;i<3;i++)for(let j=0;j<m;j++){
        const d=data[exp[i][j]?4:5];
        assert(d.x.some((x,l)=>x===j+1&&d.y[l]===2-i));
    }
}
const counts=(a,s)=>plain(f.compute([a,s]).layoutPatch.meta.counts);
assert.deepEqual(counts(.05,0),[1,1,2]);
assert.deepEqual(counts(.05,1),[1,1,3]);
assert.deepEqual(counts(.2,0),[3,4,4]);
assert(raw[1][1]>.05*2/4&&raw[1][2]<=.05*3/4);
const src=fs.readFileSync(root+"/preview.js","utf8");
assert.match(src, /"P4-12":\{"rp4_12_multiple_testing\.html":\{"environmentLine":/);
"""
        subprocess.run(["node", "-e", script, str(FRONTEND)], check=True)
