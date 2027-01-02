"""Verify every migrated plot in the real Reader, with its exact module and anchor."""
import collections,json,os
from pathlib import Path
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[2]
stage=ROOT/"sources/pl/gw_split_2026_12_25"
mapping=json.loads((stage/"full-migration-map.json").read_text())
route=json.loads((stage/"activation-routing.json").read_text())
grouped=collections.defaultdict(list)
for row in mapping["html"]:grouped[row["target_document"]].append(row)
url=os.environ.get("MATLIB_TEST_URL","http://127.0.0.1:8765")
report={"found":0,"loaded":0,"failures":[]}
with sync_playwright() as pw:
    chromium=os.environ.get("MATLIB_CHROMIUM")
    opts={"headless":True}
    if chromium:opts["executable_path"]=chromium
    browser=pw.chromium.launch(**opts)
    page=browser.new_page(viewport={"width":1440,"height":1000})
    page.goto(url,wait_until="domcontentloaded")
    page.wait_for_function("() => typeof openModule === 'function'",timeout=60000)
    for doc,rows in grouped.items():
        try:
            page.evaluate("d => openModule(d,true)",doc)
            source=(ROOT/(route["canonical_chapters"][doc]["path"] if doc in route["canonical_chapters"] else route["residual"][doc]["path"])).read_text()
            expected={r["file"] for r in rows}
            reader=page.locator("#simplified")
            reader.locator("h2").first.wait_for(timeout=15000)
            raw=page.locator("#latexSource").text_content()
            # Exact source is used; ensure every explicit anchor really exists
            # in the displayed source and every interactive host is present once.
            for row in rows:
                a=row["anchor"]
                token=a["environmentLine"] if isinstance(a,dict) else "\\label{"+a+"}"
                assert raw.count(token)==1,(doc,row["file"],token)
            hosts=reader.locator(".atlas-plot-host")
            actual=hosts.evaluate_all("xs => xs.map(x=>x.dataset.plotId)")
            assert len(actual)==len(set(actual)) and set(actual)==expected,(doc,actual,expected)
            report["found"]+=len(actual)
            for row in rows:
                name=row["file"]
                host=reader.locator(f'.atlas-plot-host[data-plot-id="{name}"]')
                try:
                    host.locator(".atlas-plot-toggle").click(timeout=15000)
                    iframe=host.locator("iframe")
                    iframe.wait_for(timeout=15000)
                    iframe.scroll_into_view_if_needed()
                    frame=iframe.element_handle().content_frame()
                    frame.wait_for_function("""() => {
                      if(document.readyState!=='complete')return false;
                      if([...document.querySelectorAll('.js-plotly-plot')].some(p=>p.data&&p.data.length))return true;
                      if([...document.querySelectorAll('svg')].some(s=>s.querySelector('path,circle,line,rect,polyline,polygon,ellipse')))return true;
                      if([...document.querySelectorAll('canvas')].some(c=>{try{
                        const g=c.getContext('2d');if(!g)return false;
                        const p=g.getImageData(0,0,c.width,c.height).data;
                        for(let i=3;i<p.length;i+=Math.max(4,4*Math.floor(p.length/8000)))if(p[i]!==0)return true;
                        return false;
                      }catch{return false}}))return true;
                      return false;
                    }""",timeout=12000)
                    report["loaded"]+=1
                except Exception as exc:
                    report["failures"].append({"module":doc,"file":name,"error":str(exc)[:700]})
                    print("FAIL",doc,name,str(exc)[:180],flush=True)
                finally:
                    try:
                        if host.locator("iframe").count():host.locator(".atlas-plot-toggle").click(timeout=3000)
                    except Exception:pass
            print(doc, len(rows), "hosts;",report["loaded"], "frames loaded",flush=True)
        except Exception as exc:
            report["failures"].append({"module":doc,"error":str(exc)[:1000]})
    browser.close()
out=Path(os.environ.get("MATLIB_GRAPH_SPLIT_REPORT","/tmp/gw-plot-browser-report.json"))
out.write_text(json.dumps(report,indent=2,ensure_ascii=False)+"\n")
print(report)
assert report["found"]==report["loaded"]==70 and not report["failures"]
