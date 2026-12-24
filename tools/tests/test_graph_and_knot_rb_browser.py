from playwright.sync_api import sync_playwright
from pathlib import Path
import sys
root=Path(sys.argv[1] if len(sys.argv)>1 else '.').resolve()
url=(root/'application/frontend/plots/gw_02_red_black.html').as_uri()
count=0
with sync_playwright() as pw:
    browser=pw.chromium.launch(args=['--no-sandbox'])
    for size in ({'width':1200,'height':800},{'width':390,'height':840}):
        page=browser.new_page(viewport=size)
        errors=[];page.on('pageerror',lambda error:errors.append(str(error)))
        page.goto(url);page.wait_for_function("document.querySelector('#plot .main-svg') !== null")
        def verify(n):
            global count
            assert 'Warunki spełnione' in page.locator('#invariants').inner_text()
            assert f'Wierzchołki: {n} |' in page.locator('#invariants').inner_text()
            assert not errors,errors
            count+=1
        def end():
            page.eval_on_selector('#step',"(el)=>{el.value=el.max;el.dispatchEvent(new Event('input'))}")
        def op(k,which):
            page.locator('#key').fill(str(k));page.locator(which).click();end()
        verify(8)
        op(35,'#insert');verify(9)
        op(50,'#remove');verify(8)
        op(20,'#remove');verify(7)
        op(123,'#remove');verify(7)
        page.locator('#reset').click();verify(0)
        for i,k in enumerate([30,10,20],1):op(k,'#insert');verify(i)
        page.locator('#prev').click();assert not errors;end();verify(3)
        page.locator('#key').fill('20');page.locator('#search').click();assert 'Znaleziono' in page.locator('#status').inner_text()
        assert page.locator('#plot').bounding_box()['width']<=size['width'];count+=1
        page.close()
    browser.close()
print('PASS',count,'desktop/mobile browser checks')
