import pathlib
import shutil
import subprocess
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]

class TestRP1DistributionFigures(unittest.TestCase):
    script = r"""
const assert = require('node:assert/strict');
require(process.argv[1]);
const entries = Object.entries(globalThis.atlasRPFigures).filter(([id]) =>
  id.startsWith('rp1_06_') && id !== 'rp1_06_distributions.html');
assert.equal(entries.length,19);
for (const [id,factory] of entries) {
  const fig=factory();
  const bounds=fig.controls.map(c=>c.options ? [c.options[0].value,c.options.at(-1).value] : [c.min,c.max]);
  const cases=bounds.reduce((acc,b)=>acc.flatMap(a=>b.map(v=>[...a,v])),[[]]);
  cases.push(fig.controls.map(c=>c.value));
  for (const args of cases) {
    const [density,cdf]=fig.compute(args).data;
    const context=id+' '+JSON.stringify(args);
    for(const trace of [density,cdf]){
      assert.equal(trace.x.length,trace.y.length,context);
      assert(trace.x.every((v,i,a)=>Number.isFinite(v)&&(!i||v>=a[i-1])),context);
    }
    assert(density.y.every(v=>v===null||(Number.isFinite(v)&&v>=0)),context);
    assert(cdf.y.every((v,i,a)=>Number.isFinite(v)&&v>=0&&v<=1&&(!i||v>=a[i-1]-1e-10)),context);
    if(density.type==='bar'){
      const sum=density.y.reduce((a,b)=>a+b,0);
      assert(sum>=.999-1e-10&&sum<=1+1e-10,context);
    } else {
      // Compare local trapezoidal mass with CDF increments away from
      // singular endpoints and intervals too coarse for quadrature.
      let checked=0;
      for(let i=1;i<density.x.length;i++){
        const dx=density.x[i]-density.x[i-1];
        const a=density.y[i-1],b=density.y[i];
        if(dx<=0||a===null||b===null||Math.min(a,b)<=0)continue;
        // Laplace at the minimum scale has adjacent density ratio
        // exp(.025/.25) = exp(.1) > 1.1 everywhere away from its cusp.
        // Admit ratios up to 1.2; retain the actual 2.5% error bound below.
        // For an exponential segment this permits trapezoidal relative
        // error at most log(1.2)/2*coth(log(1.2)/2)-1 < 0.00277.
        if(Math.max(a,b)>1.2*Math.min(a,b))continue;
        const mass=dx*(a+b)/2, exact=cdf.y[i]-cdf.y[i-1];
        if(mass<1e-7)continue;
        assert(Math.abs(mass-exact)<=.025*mass+3e-7,context+' interval '+i);
        checked++;
      }
      assert(checked>0,context+' no regular intervals checked');
    }
  }
}
"""
    def run_script(self, injection=""):
        script = self.script.replace("require(process.argv[1]);",
                                     "require(process.argv[1]);\n" + injection)
        return subprocess.run(
            ["node", "-e", script, str(ROOT / "application/frontend/plots/rp-figures.js")],
            capture_output=True, text=True, timeout=30, encoding="utf-8")

    @unittest.skipUnless(shutil.which("node"), "Node.js unavailable")
    def test_control_extremes(self):
        result = self.run_script()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    @unittest.skipUnless(shutil.which("node"), "Node.js unavailable")
    def test_quadrature_rejects_incorrect_laplace_density(self):
        result = self.run_script(r"""
const original = globalThis.atlasRPFigures['rp1_06_laplace.html'];
globalThis.atlasRPFigures['rp1_06_laplace.html'] = () => {
  const fig = original(), compute = fig.compute;
  fig.compute = args => {
    const result = compute(args);
    result.data[0].y = result.data[0].y.map(v => v === null ? null : 1.1*v);
    return result;
  };
  return fig;
};
""")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("rp1_06_laplace.html [-3,0.25] interval", result.stderr)

if __name__ == "__main__":
    unittest.main()
