from pathlib import Path
from playwright.sync_api import sync_playwright

root = Path("application/frontend/plots").resolve()
count = 0
with sync_playwright() as pw:
    browser = pw.chromium.launch(args=["--no-sandbox"])
    for viewport in ({"width": 1200, "height": 800}, {"width": 390, "height": 840}):
        page = browser.new_page(viewport=viewport)
        errors = []
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.goto((root / "gw_dijkstra.html").as_uri())
        page.wait_for_selector("#plot .main-svg")
        page.locator("#source").select_option("2")
        page.locator("#next").click()
        assert "Ustalono C: 0" == page.locator("#status").inner_text()
        page.locator("#prev").click()
        assert page.locator("#status").inner_text() == "Start"
        assert page.locator("#plot").bounding_box()["width"] <= viewport["width"]
        assert not errors, errors
        count += 1
        page.goto((root / "gw_astar.html").as_uri())
        page.wait_for_selector("#plot .main-svg")
        for mode in ("0", "1", "2"):
            page.locator("#mode").select_option(mode)
            page.locator("#next").click()
            assert "Zbadane: 1" in page.locator("#status").inner_text()
            page.evaluate("wall.clear();reset();(()=>{const oldDraw=draw;draw=()=>{};while(!finished)step();draw=oldDraw;draw();})();")
            assert "Długość: 17" in page.locator("#status").inner_text()
            page.locator("#reset").click()
            assert "Zbadane: 0" in page.locator("#status").inner_text()
            assert not errors, errors
            count += 1
        assert page.locator("#plot").bounding_box()["width"] <= viewport["width"]
        page.close()
    browser.close()
print("PASS", count, "shortest path browser checks")
