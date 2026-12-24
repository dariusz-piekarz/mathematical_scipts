from playwright.sync_api import sync_playwright
from pathlib import Path
root=Path(__file__).resolve().parents[2]
p=root/'application/frontend/plots'
cases={
 'rrz_02_logistic.html': [('y','-1.5'),('y','0'),('y','6')],
 'rrz_28_hopf.html':[('mu','-0.8'),('mu','0'),('mu','0.9')],
 'rrz_33_stiff.html':[('lam','1000'),('h','0.02'),('lam','1')],
 'rrz_33_oscillator.html':[('h','2'),('h','2.2'),('h','0.1')],
 'rrz_34_bvp.html':[('n','3'),('n','30'),('n','8')]
}
# Verify each registered anchor occurs exactly once in its owner source.
anchors={
 "rrz_02_logistic.html":("02","\\label{rrz:ex:logistic}"),
 "rrz_28_hopf.html":("28","\\label{rrz:thm:hopf}"),
 "rrz_33_stiff.html":("33","\\begin{przyklad}[Oscylacje w sztywnym równaniu]"),
 "rrz_33_oscillator.html":("33","\\begin{przyklad}[Oscylator harmoniczny]"),
 "rrz_34_bvp.html":("34","\\label{rrz:thm:fd-error}")
}
preview=(root/"application/frontend/preview.js").read_text(encoding="utf-8")
for name,(chapter,anchor) in anchors.items():
 source=next((root/"chapters/pl/ordinary_differential_equations").glob(chapter+"-*.tex")).read_text(encoding="utf-8")
 assert source.count(anchor)==1, (name,anchor)
 assert name in preview, name
with sync_playwright() as pw:
 b=pw.chromium.launch(headless=True,args=['--no-sandbox','--disable-dev-shm-usage'])
 for name, changes in cases.items():
  for width in [1024,390]:
   page=b.new_page(viewport={'width':width,'height':750});err=[];page.on('pageerror',lambda e:err.append(str(e)))
   page.goto((p/name).as_uri());page.wait_for_function("document.querySelector('#plot')._fullData?.length>0",timeout=20000)
   def check():
    assert not err,err
    assert page.evaluate("document.querySelector('#plot')._fullData.every(t=>t.x?.length>0 && t.y?.length>0)")
    assert page.evaluate("document.querySelector('#info').textContent.length>10")
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth+2")
   check()
   for id,v in changes:
    page.locator('#'+id).evaluate('(el,v)=>{el.value=v;el.dispatchEvent(new Event("input",{bubbles:true}))}',v)
    page.wait_for_timeout(200);check()
   page.close()
   print(name,width,'PASS')
 b.close()
