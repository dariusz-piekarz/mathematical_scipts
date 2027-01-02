from pathlib import Path
from playwright.sync_api import sync_playwright
url=Path('application/frontend/plots/gw_46_blossom_contraction.html').resolve().as_uri()
count=0
with sync_playwright() as pw:
    browser=pw.chromium.launch(args=['--no-sandbox'])
    for size in ({'width':1200,'height':800},{'width':390,'height':840}):
        page=browser.new_page(viewport=size)
        errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
        page.goto(url);page.wait_for_selector('#plot .main-svg')
        assert page.evaluate("""()=>{
            const f=blossomFrames();
            const check=M=>f.every(g=>new Set(g.M.flatMap(i=>g.edges[i])).size===2*g.M.length);
            const aug=g=>g.path.every((e,i)=>g.M.includes(e)===!!(i%2));
            return check()&&f[0].M.length===2&&f[1].M.length===1&&f[2].path.join(',')==='rp,pb,vt'&&
                f[3].path.join(',')==='rp,pb,bu,uv,vt'&&aug(f[2])&&aug(f[3])&&
                [...f[4].M].sort().join(',')==='bu,rp,vt';
        }""")
        for i in range(5):
            page.eval_on_selector('#step',"(el,v)=>{el.value=v;el.dispatchEvent(new Event('input'))}",i)
            assert f'Etap {i+1}/5' in page.locator('#status').inner_text()
            assert page.locator('#plot').bounding_box()['width']<=size['width']
            count+=1
        assert 'skojarzenie doskonałe' in page.locator('#status').inner_text()
        assert page.locator('#next').is_disabled()
        page.locator('#prev').click();page.locator('#reset').click()
        assert 'Etap 1/5' in page.locator('#status').inner_text()
        assert not errors,errors
        page.close()
    browser.close()
print('PASS',count,'blossom frames desktop/mobile, contraction and lift')
