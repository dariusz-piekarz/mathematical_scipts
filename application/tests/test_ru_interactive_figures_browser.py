"""Browser smoke test for the eight fractional-calculus illustrations."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PLOTS = ROOT / "application/frontend/plots"
CHAPTERS = ROOT / "chapters/pl/fractional_calculus"
CASES = {
    "ru_01_rl_kernel.html": ("01", "rtpc:def:fractional-left", [("a", ".15"), ("a", "1.5")]),
    "ru_02_rl_caputo.html": ("02", "rtpc:ex:rl-caputo-affine", [("a", ".05"), ("a", ".95")]),
    "ru_03_gl_weights.html": ("03", "rtpc:lem:gl-weights", [("a", ".95"), ("n", "80")]),
    "ru_04_fractional_laplacian.html": ("04", "rtpc:ex:fractional-laplacian-gaussian", [("s", ".1"), ("s", "1")]),
    "ru_05_fractional_oscillator.html": ("05", "rtpc:thm:mittag-linear-caputo", [("a", "1.05"), ("w", "1.5"), ("a", "2")]),
    "ru_07_mittag_leffler.html": ("07", "rtpc:thm:mittag-asymptotic", [("a", "1"), ("a", "2")]),
    "ru_11_subdiffusion.html": ("11", "rtpc:thm:time-subordination", [("a", ".1"), ("k", "2"), ("a", "1")]),
    "ru_12_gl_convergence.html": ("12", "rtpc:thm:CQ-convergence", [("a", ".95"), ("n", "8"), ("n", "128")]),
}


def main():
    from playwright.sync_api import sync_playwright

    preview = (ROOT / "application/frontend/preview.js").read_text(encoding="utf-8")
    for name, (chapter, label, _) in CASES.items():
        source = next(CHAPTERS.glob(chapter + "-*.tex")).read_text(encoding="utf-8")
        assert source.count("\\label{" + label + "}") == 1, (name, label)
        assert f'"RU-{chapter}":{{"{name}":"{label}"}}' in preview

    with sync_playwright() as pw:
        browser = pw.chromium.launch(headless=True)
        for name, (_, _, changes) in CASES.items():
            for width in (1024, 390):
                page = browser.new_page(viewport={"width": width, "height": 780})
                errors = []
                page.on("pageerror", lambda exc: errors.append(str(exc)))
                page.goto((PLOTS / name).as_uri())
                page.locator("#plot[data-ready=true]").wait_for(timeout=30000)
                def check():
                    assert not errors, (name, errors)
                    assert page.evaluate("""() => document.querySelector('#plot').data.every(
                        t => t.x?.length>1 && t.x.length===t.y.length && t.y.every(Number.isFinite))"""), name
                    assert page.evaluate("document.querySelector('#info').textContent.length>10")
                    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth+2"), (name, width)
                check()
                for control, value in changes:
                    old = page.evaluate("JSON.stringify(document.querySelector('#plot').data)")
                    page.locator("#" + control).evaluate(
                        """(el,v)=>{el.value=v;el.dispatchEvent(new Event('input',{bubbles:true}))}""", value)
                    page.wait_for_function(
                        "old=>JSON.stringify(document.querySelector('#plot').data)!==old", arg=old,
                        timeout=20000)
                    check()
                print(f"{name} {width}px PASS", flush=True)
                page.close()
        browser.close()


if __name__ == "__main__":
    main()
