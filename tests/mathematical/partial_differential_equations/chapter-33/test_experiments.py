"""Execute every canonical Python/Plotly listing independently.
Numerical assertions are finite regressions, not mathematical proofs.
Requires numpy>=2, scipy and plotly. No generated HTML is committed.
"""
import ast
import base64
import numpy as np
import concurrent.futures
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[4]
SOURCE = ROOT / "chapters/pl/partial_differential_equations/33-eksperymenty-numeryczne-do-rozdzialow-2-32.tex"
EXPECTED = [4,1,3,3,4,3,3,3,3,3,3,2,4,4,3,3,3,3,3,3,3,3,3,4,4,3,4,3,5]

def check_payload(html, label, name):
    marker = "Plotly.newPlot("
    tail = html[html.rfind(marker)+len(marker):].lstrip()
    decoder = json.JSONDecoder()
    div, end = decoder.raw_decode(tail)
    assert isinstance(div, str) and div in html, (label, name, "invalid target")
    tail = tail[end:].lstrip()
    assert tail.startswith(",")
    traces, end = decoder.raw_decode(tail[1:].lstrip())
    assert isinstance(traces,list) and traces, (label,name,"no traces")
    def arr(value):
        if isinstance(value, dict) and "bdata" in value:
            a = np.frombuffer(base64.b64decode(value["bdata"]), dtype=value["dtype"])
            shape = value.get("shape")
            if shape:
                a = a.reshape(tuple(int(v) for v in shape.split(",")))
            return a
        if isinstance(value,list):
            try:
                return np.asarray(value,dtype=float)
            except (TypeError,ValueError):
                return np.asarray(value,dtype=object)
        return None
    for t in traces:
        assert isinstance(t,dict)
        arrays = {axis:arr(t.get(axis)) for axis in ("x","y","z")}
        for axis,a in arrays.items():
            if a is not None and np.issubdtype(a.dtype,np.number):
                assert a.size > 0 and not np.isinf(a).any(), (label,name,axis,"invalid data")
        x,y,z = (arrays[k] for k in ("x","y","z"))
        if t.get("type","scatter") in ("scatter","scattergl") and x is not None and y is not None:
            assert x.size==y.size, (label,name,"unmatched scatter coordinates")
        if t.get("type") in ("heatmap","surface") and z is not None and z.ndim==2:
            if x is not None and x.ndim==1: assert x.size==z.shape[1], (label,name,"x/z shape")
            if y is not None and y.ndim==1: assert y.size==z.shape[0], (label,name,"y/z shape")
    return len(traces)

def run_one(entry, out):
    i, label, code = entry
    ast.parse(code, filename=label)
    work = out / f"{i:02}"
    work.mkdir()
    script = work / "experiment.py"
    script.write_text(code, encoding="utf-8")
    env = dict(os.environ, OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1",
               MKL_NUM_THREADS="1", PYTHONUTF8="1", PYTHONWARNINGS="default")
    proc = subprocess.run([sys.executable, "-B", str(script)], cwd=work, env=env,
                          text=True, capture_output=True, timeout=240)
    (work / "stdout.txt").write_text(proc.stdout, encoding="utf-8")
    (work / "stderr.txt").write_text(proc.stderr, encoding="utf-8")
    if proc.returncode:
        raise AssertionError(f"{label}: exit {proc.returncode}\n{proc.stdout}\n{proc.stderr}")
    html = sorted(work.glob("*.html"))
    assert len(html) == EXPECTED[i-1], (label, len(html), EXPECTED[i-1])
    trace_count=0
    for f in html:
        s = f.read_text(encoding="utf-8")
        assert "Plotly.newPlot(" in s, (label, f.name, "missing plot")
        assert "plotly.js v" in s, (label, f.name, "missing local JS")
        assert not re.search(r'<script[^>]+src\s*=\s*["\']https?://', s, re.I), (label, f.name, "external JS")
        trace_count+=check_payload(s,label,f.name)
    assert not re.search(r'RuntimeWarning|Traceback|FloatingPointError', proc.stderr), (label, proc.stderr)
    return dict(index=i, label=label, html=[f.name for f in html], size=sum(f.stat().st_size for f in html),
                stdout=proc.stdout, stderr=proc.stderr, traces=trace_count)

def main(out):
    source = SOURCE.read_text(encoding="utf-8")
    entries = []
    for i, (head, code) in enumerate(re.findall(r"\\begin\{lstlisting\}\[(.*?)\]\n(.*?)\\end\{lstlisting\}", source, re.S), 1):
        label = re.search(r"label=\{([^}]+)\}", head).group(1)
        entries.append((i,label,code))
    assert len(entries) == len(EXPECTED), len(entries)
    reports=[]
    failures=[]
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as executor:
        tasks={executor.submit(run_one, e, out):e for e in entries}
        for task in concurrent.futures.as_completed(tasks):
            e=tasks[task]
            try:
                r=task.result()
                reports.append(r)
                print(f"{r['index']:02} {r['label']}: PASS, {len(r['html'])} HTML", flush=True)
            except Exception as exc:
                failures.append(str(exc))
                print(f"{e[0]:02} {e[1]}: FAIL {exc}", flush=True)
    (out/"report.json").write_text(json.dumps(sorted(reports,key=lambda r:r["index"]),ensure_ascii=False,indent=2),encoding="utf-8")
    assert not failures, "\n".join(failures)
    print(f"{len(reports)}/{len(entries)} listings PASS; {sum(len(r['html']) for r in reports)} offline HTML files, {sum(r['traces'] for r in reports)} traces.")

if __name__=="__main__":
    if len(sys.argv)>1:
        out=Path(sys.argv[1]).resolve();out.mkdir(parents=True,exist_ok=True);main(out)
    else:
        with tempfile.TemporaryDirectory(prefix="rrc33-") as work:
            main(Path(work))
