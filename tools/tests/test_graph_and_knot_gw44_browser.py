from pathlib import Path
import os
from playwright.sync_api import sync_playwright
url=Path('application/frontend/plots/gw_44_avl_rotations.html').resolve().as_uri()
count=0
with sync_playwright() as pw:
    browser=pw.chromium.launch(args=['--no-sandbox'],executable_path=os.environ.get('GW_CHROMIUM'))
    for size in ({'width':1200,'height':800},{'width':390,'height':840}):
        page=browser.new_page(viewport=size)
        errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
        page.goto(url);page.wait_for_selector('#plot .main-svg')
        for mode in ('LL','L0','LR','RR','R0','RL'):
            result=page.evaluate("""mode=>{
                const frames=avlFrames(mode);
                const keys=t=>t?[...keys(t.l),t.k,...keys(t.r)]:[];
                const balanced=t=>!t||(Math.abs(avlBalance(t))<=1&&balanced(t.l)&&balanced(t.r));
                return [frames.length,balanced(frames[0].tree),balanced(frames.at(-1).tree),
                keys(frames[0].tree).join(',')===keys(frames.at(-1).tree).join(','),
                avlHeight(frames[0].tree)-avlHeight(frames.at(-1).tree)];
            }""",mode)
            assert result==[3 if mode in ('LR','RL') else 2,False,True,True,0 if mode in ('L0','R0') else 1],(mode,result)
            page.locator('#case').select_option(mode)
            assert 'naruszony' in page.locator('#status').inner_text()
            while not page.locator('#next').is_disabled():page.locator('#next').click()
            assert 'warunek AVL spełniony' in page.locator('#status').inner_text()
            page.locator('#prev').click();page.locator('#reset').click()
            assert 'Krok 1/' in page.locator('#status').inner_text()
            assert page.locator('#plot').bounding_box()['width']<=size['width']
            count+=1
        assert not errors,errors
        page.close()
    browser.close()
print('PASS',count,'AVL rotation cases desktop/mobile, keys, heights and controls')
