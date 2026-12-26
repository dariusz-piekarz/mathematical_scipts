from pathlib import Path
from playwright.sync_api import sync_playwright
url=Path('application/frontend/plots/gw_01_graph_products.html').resolve().as_uri()
count=0
with sync_playwright() as pw:
    browser=pw.chromium.launch(args=['--no-sandbox'])
    for size in ({'width':1200,'height':800},{'width':390,'height':840}):
        page=browser.new_page(viewport=size)
        errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
        page.goto(url);page.wait_for_selector('#plot .main-svg')
        for mode,edges,components in [('cartesian',4,1),('direct',2,2),('strong',6,1)]:
            page.locator('#mode').select_option(mode)
            assert f'Krawędzie: {edges} | Składowe spójne: {components}' in page.locator('#status').inner_text()
            count+=1
        page.eval_on_selector('#n',"el=>{el.value=4;el.dispatchEvent(new Event('input'))}")
        page.eval_on_selector('#m',"el=>{el.value=3;el.dispatchEvent(new Event('input'))}")
        assert 'Wierzchołki: 12 | Krawędzie: 29' in page.locator('#status').inner_text()
        # 4*2+3*3=17 Cartesian, 2*3*2=12 diagonal, together 29.
        page.evaluate("document.getElementById('plot').emit('plotly_click',{points:[{customdata:4}]})")
        assert 'Stopień (2,2): 8' in page.locator('#status').inner_text()
        assert page.locator('#plot').bounding_box()['width']<=size['width']
        assert not errors,errors
        count+=1
        page.close()
    browser.close()
print('PASS',count,'desktop/mobile controls and highlighting')
