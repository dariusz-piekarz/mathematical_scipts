"""Check the partial-pooling calculation and conditional Reader controls."""
from pathlib import Path
import subprocess
import unittest


PLOTS = Path(__file__).resolve().parents[1] / 'frontend/plots'


class RPReaderRefinementsTest(unittest.TestCase):
    def test_partial_pooling_against_precision_weighting(self):
        path = PLOTS / 'rp4_21_partial_pooling.html'
        html = path.read_text(encoding='utf-8')
        function = html[html.index('  const normalQuantile'):html.index('  const X')]
        subprocess.run(['node', '-e', "const assert=require('node:assert/strict');\n"+function+"""
const close=(a,b)=>assert(Math.abs(a-b)<1e-12,[a,b]);
for(let n=1;n<=128;n++) {
  const post=groupPosterior(n), precision0=.25, precision=n/16;
  const total=precision+precision0;
  close(post.mean,(10*precision0+14*precision)/total);
  close(post.variance,1/total);
  close(post.high-post.mean,(post.mean-post.low));
  if(n>1) assert(post.variance<groupPosterior(n-1).variance && post.mean>groupPosterior(n-1).mean);
}
close(groupPosterior(4).mean,12);
close(groupPosterior(64).mean,234/17);
"""], check=True)

    def test_suppressed_controls_change_no_trace(self):
        subprocess.run(['node', '-e', """
const assert=require('node:assert/strict');
require(process.argv[1]);
const f=globalThis.atlasRPFigures;
const w=f['rp2_07_wiener.html'](), m=f['rp3_07_feynman_kac.html']();
assert.equal(w.controls[1].enabledWhen([0,0,1]),false);
assert.deepEqual(w.compute([0,0,1]),w.compute([0,1,1]));
assert.equal(w.controls[1].enabledWhen([2,0,1]),true);
assert.notDeepEqual(w.compute([2,0,1]),w.compute([2,1,1]));
assert.equal(m.controls[1].enabledWhen([0,16]),false);
assert.deepEqual(m.compute([0,16]),m.compute([0,4096]));
assert.equal(m.controls[1].enabledWhen([1,16]),true);
assert.notDeepEqual(m.compute([1,16]),m.compute([1,4096]));
""", str(PLOTS / 'rp-figures.js')], check=True)
