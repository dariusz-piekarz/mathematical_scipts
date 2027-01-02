"""Standalone browser smoke test for RRZ interactive illustrations."""
from pathlib import Path
root=Path(__file__).resolve().parents[2]
p=root/'application/frontend/plots'
cases={
 'rrz_14_resonance.html': [('v', '1.6'), ('w', '1.6')],
 'rrz_17_floquet.html': [('b', '2'), ('a', '0.5')],
 'rrz_18_green.html': [('r', '0.1'), ('r', '0.8')],
 'rrz_19_sturm_modes.html': [('bc', '1'), ('j', '1'), ('bc', '2'), ('l', '3')],
 'rrz_20_bratu.html': [('d', '0'), ('d', '0.5'), ('d', '-1.6')],
 'rrz_22_imaginary_spectrum.html': [('c', '1'), ('c', '2'), ('r', '0.85')],
 'rrz_23_damped_pendulum.html': [('a', '2.4'), ('d', '1.5')],
 'rrz_25_center_manifold.html': [('v', '-0.8'), ('x', '-0.95')],
 'rrz_29_pendulum_separatrix.html': [('e', '2'), ('e', '3')],
 'rrz_31_adaptive_step.html': [('m', '1'), ('l', '-2')],
 'rrz_32_multistep_modes.html': [('e', '0.1'), ('n', '60')],
 'rrz_02_logistic.html': [('y','-1.5'),('y','0'),('y','6')],
 'rrz_28_hopf.html':[('mu','-0.8'),('mu','0'),('mu','0.9')],
 'rrz_33_stiff.html':[('lam','1000'),('h','0.02'),('lam','1')],
 'rrz_33_oscillator.html':[('h','2'),('h','2.2'),('h','0.1')],
 'rrz_34_bvp.html':[('n','3'),('n','30'),('n','8')]
}
# Verify each registered anchor occurs exactly once in its owner source.
anchors={
 'rrz_14_resonance.html': ('14', '\\label{rrz:ex:resonant-oscillator}'),
 'rrz_17_floquet.html': ('17', '\\begin{przyklad}[Skalarny układ z częścią okresową]'),
 'rrz_18_green.html': ('18', '\\label{rrz:ex:green-dirichlet}'),
 'rrz_19_sturm_modes.html': ('19', '\\label{rrz:ex:sturm-standard-bcs}'),
 'rrz_20_bratu.html': ('20', '\\begin{przyklad}[Dwa rozwiązania z metodą strzelania]'),
 'rrz_22_imaginary_spectrum.html': ('22', '\\begin{przyklad}[Czysto urojone widmo i trzy portrety]'),
 'rrz_23_damped_pendulum.html': ('23', '\\label{rrz:thm:damped-pendulum}'),
 'rrz_25_center_manifold.html': ('25', '\\begin{przyklad}[Dokładna rozmaitość centralna]'),
 'rrz_29_pendulum_separatrix.html': ('29', '\\begin{przyklad}[Wahadło zachowawcze i separatrysa]'),
 'rrz_31_adaptive_step.html': ('31', '\\begin{przyklad}[Odrzucenie i ponowne wykonanie kroku]'),
 'rrz_32_multistep_modes.html': ('32', '\\begin{przyklad}[Tłumienie dodatkowego modu]'),
 "rrz_02_logistic.html":("02","\\label{rrz:ex:logistic}"),
 "rrz_28_hopf.html":("28","\\label{rrz:thm:hopf}"),
 "rrz_33_stiff.html":("33","\\begin{przyklad}[Oscylacje w sztywnym równaniu]"),
 "rrz_33_oscillator.html":("33","\\begin{przyklad}[Oscylator harmoniczny]"),
 "rrz_34_bvp.html":("34","\\label{rrz:thm:fd-error}")
}


def main():
    from playwright.sync_api import sync_playwright

    preview=(root/"application/frontend/preview.js").read_text(encoding="utf-8")
    for name,(chapter,anchor) in anchors.items():
     source=next((root/"chapters/pl/ordinary_differential_equations").glob(chapter+"-*.tex")).read_text(encoding="utf-8")
     assert source.count(anchor)==1, (name,anchor)
     assert name in preview, name
    with sync_playwright() as pw:
     b=pw.chromium.launch(headless=True,args=['--no-sandbox','--disable-dev-shm-usage'])
     for name, changes in cases.items():
      new = name in ['rrz_14_resonance.html', 'rrz_17_floquet.html', 'rrz_18_green.html', 'rrz_19_sturm_modes.html', 'rrz_20_bratu.html', 'rrz_22_imaginary_spectrum.html', 'rrz_23_damped_pendulum.html', 'rrz_25_center_manifold.html', 'rrz_29_pendulum_separatrix.html', 'rrz_31_adaptive_step.html', 'rrz_32_multistep_modes.html']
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
        old = page.evaluate("JSON.stringify(document.querySelector('#plot').data)") if new else None
        page.locator('#'+id).evaluate('(el,v)=>{el.value=v;el.dispatchEvent(new Event("input",{bubbles:true}))}',v)
        if new:
         page.wait_for_function("old=>JSON.stringify(document.querySelector('#plot').data)!==old", arg=old, timeout=20000)
        page.wait_for_timeout(200);check()
       page.close()
       print(name,width,'PASS')
     b.close()


if __name__ == "__main__":
    main()
