from pathlib import Path
from playwright.sync_api import sync_playwright
url=Path('application/frontend/plots/gw_45_tournament_path.html').resolve().as_uri()
count=0
with sync_playwright() as pw:
    browser=pw.chromium.launch(args=['--no-sandbox'])
    for size in ({'width':1200,'height':800},{'width':390,'height':840}):
        page=browser.new_page(viewport=size)
        errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
        page.goto(url);page.wait_for_selector('#plot .main-svg')
        for n in (3,5,7):
            for seed in (1,4,32):
                assert page.evaluate("""([n,seed])=>{
                    const {arc,frames}=tournamentModel(n,seed);
                    for(let i=0;i<n;i++)for(let j=0;j<n;j++){
                        if(i===j&&arc[i][j])return false;
                        if(i<j&&arc[i][j]===arc[j][i])return false;
                    }
                    return frames.every((f,k)=>f.path.length===k+1&&
                       [...f.path].sort((a,b)=>a-b).every((v,i)=>v===i)&&
                       f.path.every((v,i)=>i===0||arc[f.path[i-1]][v]));
                }""",[n,seed])
                page.eval_on_selector('#n',"(el,v)=>{el.value=v;el.dispatchEvent(new Event('input'))}",n)
                page.eval_on_selector('#seed',"(el,v)=>{el.value=v;el.dispatchEvent(new Event('input'))}",seed)
                assert 'Krok 1/' in page.locator('#status').inner_text()
                while not page.locator('#next').is_disabled():page.locator('#next').click()
                assert 'droga Hamiltona gotowa' in page.locator('#status').inner_text()
                page.locator('#prev').click();page.locator('#reset').click()
                assert 'Krok 1/' in page.locator('#status').inner_text()
                assert page.locator('#plot').bounding_box()['width']<=size['width']
                count+=1
        assert not errors,errors
        page.close()
    browser.close()
print('PASS',count,'tournament insertion desktop/mobile cases')
