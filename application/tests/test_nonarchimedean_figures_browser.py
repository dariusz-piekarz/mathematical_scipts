"""Real, offline-local-Plotly browser smoke test on registered TCN/ANI1/ANI2/ANI3 illustrations.

Run with Python Playwright, Chromium and Plotly installed. The fixture server
serves only known illustrations and the exact installed JS file used by
/api/plotly/bundle.js; no third-party CDN or unrelated application page.
"""
from pathlib import Path
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import threading
import re
import os

ROOT = Path(__file__).resolve().parents[2]
PLOTS = ROOT / "application/frontend/plots"
# book, chapter, anchor, controls (selector, changed value)
CASES = {
    "ani3_spherical_completeness.html": ("ANI3","08","ani3:def:spherical-complete",[]),
    "ani3_orthogonality.html": ("ANI3","14","ani3:prop:orthogonal-coordinates",[("#a","-2"),("#b","4")]),
    "ani2_haar_partition.html": ("ANI2","02","ani2:thm:normalized-additive-haar",[("#m","0"),("#m","4")]),
    "ani2_fourier_ball.html": ("ANI2","13","ani2:prop:fourier-arbitrary-balls",[("#m","-2"),("#m","3")]),
    "ani2_haar_wavelets.html": ("ANI2","17","ani2:ex:kozyrev-binary-ternary",[("#j","0"),("#j","3")]),
    "tcn_padic_tree.html": ("TCN","05","tcn:thm:zp-inverse-limit",[("#p","2"),("#n","13"),("#d","2")]),
    "tcn_ultrametric_balls.html": ("TCN","05","tcn:cor:zp-topological",[("#a","1"),("#b","3"),("#k","1")]),
    "tcn_newton_polygon.html": ("TCN","15","tcn:thm:newton-root-values",[("#controls input:nth-of-type(1)","1")]),
    "ani1_contraction.html": ("ANI1","02","ani1:thm:ultrametric-contraction",[("#k","4"),("#p","5")]),
    "ani1_locally_constant.html": ("ANI1","02","ani1:cor:locally-constant-approx",[("#m","3")]),
    "ani1_pointwise_vs_uniform.html": ("ANI1","03","ani1:ex:pointwise-discontinuous",[("#p","3"),("#n","2")]),
    "ani1_c0_truncation.html": ("ANI1","05","ani1:ex:c0-noncompact-support",[("#n","5"),("#p","5")]),
    "ani1_anisotropic_ball.html": ("ANI1","10","ani1:ex:anisotropic-inverse",[("#p","5"),("#s","2")]),
    "ani1_amice_coefficients.html": ("ANI1","12","ani1:ex:amice-even-indicator",[("#h","1"),("#n","64"),("#h","0")]),
    "ani1_entire_newton.html": ("ANI1","14","ani1:ex:power-newton-entire",[("#u","8"),("#p","5"),("#u","14")]),
    "ani1_power_radius.html": ("ANI1","13","ani1:thm:power-radius",[("#a","-2"),("#b","-1")]),
    "tcn_hahn_levi_civita.html": ("TCN","31","tcn:def:levi-civita",[]),
    "ani1_lc_convergence.html": ("ANI1","27","ani1:ex:lc-two-convergences",[]),
    "ani1_derivative_counterexamples.html": ("ANI1","07","ani1:ex:strict-zero-derivative-injective",[]),
}
DIRS = {"TCN":"nonarchimedean_fields","ANI1":"nonarchimedean_analysis_i","ANI2":"nonarchimedean_analysis_ii","ANI3":"nonarchimedean_analysis_iii"}


def validate_registry():
    preview=(PLOTS.parent/"preview.js").read_text(encoding="utf-8")
    for filename,(book,ch,anchor,_) in CASES.items():
        chapter=next((ROOT/"chapters/pl"/DIRS[book]).glob(ch+"-*.tex"))
        assert chapter.read_text(encoding="utf-8").count(r"\label{"+anchor+"}")==1,filename
        assert re.search(r'"'+book+"-"+ch+r'"\s*:\s*\{[^}]*"'+re.escape(filename)+r'"\s*:\s*"'+re.escape(anchor)+'"',preview), filename
        standalone=next(line for line in preview.splitlines() if "const standalone=" in line)
        assert '"'+filename+'"' in standalone, filename
        assert (PLOTS/filename).is_file(), filename


def main():
    validate_registry()
    import plotly
    from playwright.sync_api import sync_playwright
    bundle=Path(plotly.__file__).resolve().parent/"package_data/plotly.min.js"
    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            if self.path=="/api/plotly/bundle.js":
                path,content_type=bundle,"application/javascript"
            elif self.path.startswith("/assets/plots/") and self.path.split("/")[-1] in CASES:
                path,content_type=PLOTS/self.path.split("/")[-1],"text/html; charset=utf-8"
            else:
                self.send_error(404)
                return
            data=path.read_bytes()
            self.send_response(200)
            self.send_header("Content-Type",content_type)
            self.send_header("Content-Length",str(len(data)))
            self.end_headers()
            self.wfile.write(data)
        def log_message(self,*_args):
            pass
    server=ThreadingHTTPServer(("127.0.0.1",0),Handler)
    threading.Thread(target=server.serve_forever,daemon=True).start()
    url=f"http://127.0.0.1:{server.server_port}"
    screenshots=Path(os.environ["FIGURE_SCREENSHOTS"]) if "FIGURE_SCREENSHOTS" in os.environ else None
    if screenshots:screenshots.mkdir(parents=True,exist_ok=True)
    try:
        with sync_playwright() as pw:
            browser=pw.chromium.launch(headless=True)
            for name,(_,_,_,controls) in CASES.items():
                for width in (1024,390):
                    page=browser.new_page(viewport={"width":width,"height":780})
                    errors=[]; foreign=[]
                    page.on("pageerror",lambda e:errors.append(str(e)))
                    page.on("request",lambda req:foreign.append(req.url) if not req.url.startswith(url+"/") and not req.url.startswith("data:") else None)
                    response=page.goto(url+"/assets/plots/"+name)
                    assert response.status==200, name
                    if controls:
                        page.wait_for_function("document.querySelector('#plot')._fullData?.length>0")
                        def snapshot():
                            return page.evaluate("JSON.stringify([document.querySelector('#plot').data,document.querySelector('#plot').layout.shapes,document.querySelector('#info,#roots')?.textContent])")
                        for selector,value in controls:
                            control=page.locator(selector).first
                            if control.input_value()==value:continue
                            old=snapshot()
                            control.evaluate("(el,v)=>{el.value=v;el.dispatchEvent(new Event('input',{bubbles:true}));el.dispatchEvent(new Event('change',{bubbles:true}))}",value)
                            page.wait_for_function("old=>JSON.stringify([document.querySelector('#plot').data,document.querySelector('#plot').layout.shapes,document.querySelector('#info,#roots')?.textContent])!==old",arg=old)
                        if name=="ani1_contraction.html":
                            page.locator("#play").click()
                            page.wait_for_function("document.querySelector('#k').value==='8'",timeout=12000)
                        assert page.locator("#plot .main-svg").first.is_visible(),name
                        assert page.locator("#info,#roots").first.inner_text().strip(),name
                    else:
                        assert page.locator("svg").first.is_visible(),name
                    if name=="ani3_spherical_completeness.html":
                        panels=page.locator(".panels svg")
                        assert panels.count()==2 and panels.nth(1).is_visible(),name
                        one=panels.nth(0).bounding_box();two=panels.nth(1).bounding_box()
                        if width==390:assert two["y"]>one["y"]+one["height"]-1,(name,width,one,two)
                        else:assert two["x"]>one["x"]+one["width"]-1,(name,width,one,two)
                    assert not errors,(name,width,errors)
                    assert not foreign,(name,width,foreign)
                    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth+2"),(name,width)
                    if screenshots:page.screenshot(path=str(screenshots/(name.removesuffix(".html")+"-"+str(width)+".png")),full_page=True)
                    print(name,width,"PASS",flush=True)
                    page.close()
            browser.close()
    finally:
        server.shutdown()
        server.server_close()


if __name__=="__main__":
    main()
