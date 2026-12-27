"""Reader regression check against a running local Atlas (MATLIB_TEST_URL)."""
import os
from pathlib import Path
from playwright.sync_api import sync_playwright
from browser_plot_sync import wait_for_plot

ROOT = Path(__file__).resolve().parents[1]
URL = os.environ.get('MATLIB_TEST_URL', 'http://127.0.0.1:8765')

with sync_playwright() as pw:
    browser = pw.chromium.launch(headless=True)
    page = browser.new_page(viewport={'width': 1520, 'height': 900}, color_scheme='light')
    errors = []
    page.on('pageerror', lambda error: errors.append(str(error)))
    page.goto(URL, wait_until='networkidle')
    # TeX accents must render in metadata as well as in the actual chapter body.
    page.evaluate("() => openModule('TOP-10')")
    page.locator('#docTitle').filter(has_text='Čecha').wait_for(timeout=60000)
    page.locator('#simplified h2').filter(has_text='Čecha').wait_for(timeout=60000)
    assert page.evaluate(r"() => displayTitle('\\v{C}echa')") == 'Čecha'
    assert page.evaluate(r"() => displayTitle('\\vec{C} \\varphi')") == r'\vec{C} \varphi'
    assert page.evaluate(r"() => displayTitle('\\v{c} \\v S')") == 'č Š'
    print('TOP-10: caron in metadata and reader heading OK', flush=True)
    # Historical equation aliases must never expose TeX bookkeeping as prose.
    for module, title, labels in (
        ('DA-03', 'Postać Liouville', ('eq:liouville',)),
        ('DA-04', 'Kryteria', ('eq:hyperexp', 'eq:elliptic-liouville')),
    ):
        # Long chapters may truncate the default preview before a historical label.
        # Exercise the actual full-source reader route rather than relaxing the check.
        page.evaluate("code => openModule(code, true)", module)
        reader = page.locator('#simplified')
        reader.locator('h2').filter(has_text='Liouville' if module == 'DA-03' else title).wait_for(timeout=60000)
        raw = page.locator('#latexSource').text_content()
        for label in labels:
            assert r'\label{' + label + '}' in raw, (module, label)
        visible = reader.inner_text()
        for command in ('makeatletter', 'makeatother', '@currentlabel', '@currentHref', 'theHequation', 'protected@edef'):
            assert command not in visible, (module, command)
        assert reader.locator('.katex').count() > 0, module
    print('DA-03/04: historical equation aliases hidden in reader; original source retained', flush=True)
    # AM2-28 must work through the actual indexed reader route, before other figure tests.
    page.evaluate("() => openModule('AM2-28')")
    am28 = page.locator('#simplified')
    am28.locator('h2').filter(has_text='Całka Riemanna').wait_for(timeout=60000)
    print('AM2-28 reader headings:', am28.locator('h2,h3').all_text_contents(), flush=True)
    print('AM2-28 figure counts:', am28.locator('.atlas-tikz-preview').count(), am28.locator('.atlas-plot-host').count(), flush=True)
    assert am28.locator('.atlas-tikz-preview').count() == 2, 'AM2-28 static placeholders'
    assert am28.locator('.atlas-plot-host').count() == 2, 'AM2-28 interactive hosts'
    page.wait_for_function("""() => {
        const images = [...document.querySelectorAll('#simplified .atlas-tikz-preview img')];
        return images.length === 2 && images.every(img => img.complete && img.naturalWidth > 0);
    }""", timeout=180000)
    for host in am28.locator('.atlas-plot-host').all():
        host.locator('.atlas-plot-toggle').click()
        host.frame_locator('iframe').locator('#plot[data-ready=true]').wait_for(timeout=60000)
        host.locator('.atlas-plot-toggle').click()
    print('AM2-28 indexed reader: both static and interactive figures OK', flush=True)
    # AM2-29 has a second figure near the end of its full source.
    # Request the full indexed route directly, as for DA-03/04 above,
    # instead of racing the asynchronous visibility of the preview button.
    page.evaluate("() => openModule('AM2-29', true)")
    am29 = page.locator('#simplified')
    am29.locator('h2').filter(has_text="Całka Lebesgue").wait_for(timeout=60000)
    page.wait_for_function("""() => {
        const reader = document.querySelector('#simplified');
        return reader.querySelectorAll('.atlas-tikz-preview').length === 2
            && reader.querySelectorAll('.atlas-plot-host').length === 2;
    }""", timeout=60000)
    assert am29.locator('.atlas-tikz-preview').count() == 2, 'AM2-29 static figures'
    page.wait_for_function("""() => {
        const images = [...document.querySelectorAll('#simplified .atlas-tikz-preview img')];
        return images.length === 2 && images.every(img => img.complete && img.naturalWidth > 0);
    }""", timeout=180000)
    hosts29 = am29.locator('.atlas-plot-host')
    assert sorted(hosts29.evaluate_all("els => els.map(el => el.dataset.plotId)")) == [
        'am2_26_layers.html', 'am2_29_lebesgue.html'
    ], 'AM2-29 interactive hosts'
    host29 = am29.locator('[data-plot-id="am2_29_lebesgue.html"]')
    host29.locator('.atlas-plot-toggle').click()
    plot29 = host29.frame_locator('iframe').locator('#plot[data-ready=true]')
    plot29.wait_for(timeout=60000)
    check29 = plot29.evaluate("""el => {
        const meshes=el.data.filter(t=>t.type==='mesh3d');
        const area=t=>{const n=t.x.length/2;let a=0;
            for(let i=0;i<n;i++){const j=(i+1)%n;a+=t.x[i]*t.y[j]-t.y[i]*t.x[j];}
            return Math.abs(a)/2;};
        return {count:meshes.length,area:meshes.reduce((s,t)=>s+area(t),0),
                integral:meshes.reduce((s,t)=>s+area(t)*Math.max(...t.z),0)};
    }""")
    assert check29['count'] == 4 and abs(check29['area']-1)<1e-12, check29
    assert abs(check29['integral']-7/12)<1e-12, check29
    host29.locator('.atlas-plot-toggle').click()
    print('AM2-29 indexed reader: Lebesgue prisms OK', flush=True)
    page.evaluate("() => openModule('ME-07')")
    me07 = page.locator('#simplified')
    me07.locator('h2').filter(has_text="Konstrukcja całki Lebesgue").wait_for(timeout=60000)
    me07.locator('.atlas-tikz-preview').first.wait_for(timeout=60000)
    assert me07.locator('.atlas-tikz-preview').count() == 1, 'ME-07 moved static figure'
    page.wait_for_function("""() => {
        const images = [...document.querySelectorAll('#simplified .atlas-tikz-preview img')];
        return images.length === 1 && images.every(img => img.complete && img.naturalWidth > 0);
    }""", timeout=180000)
    # Test the normal chapter route with the server's actual indexed LaTeX,
    # not a synthetic renderer fixture or a manual renderSimplified call.
    page.evaluate("() => openModule('AA-01')")
    box = page.locator('#simplified')
    frames = box.locator('.preview-statement')
    definition = frames.filter(has=page.locator('.preview-block-title').filter(has_text='Definicja — Grupa')).first
    definition.wait_for(state='visible')
    for kind in ('definition', 'result', 'example'):
        # Match the frame itself, not just nested descendants.
        first = box.locator(f'.preview-statement[data-environment-kind="{kind}"]').first
        assert first.is_visible(), kind
        style = first.evaluate("""el => {
            const s=getComputedStyle(el);
            return {top:parseFloat(s.borderTopWidth), left:parseFloat(s.borderInlineStartWidth),
                    radius:parseFloat(s.borderTopLeftRadius), borderStyle:s.borderTopStyle,
                    color:s.borderTopColor, title:getComputedStyle(el.firstElementChild).color};
        }""")
        assert style['top'] >= 2 and style['left'] >= 4 and style['radius'] >= 12, style
        assert style['borderStyle'] == 'solid' and style['color'] == style['title'], style
    assert box.locator('[data-environment-kind="proof"].preview-statement').count() == 0
    count = frames.count()
    assert page.locator('#readerFrameStatus').inner_text() == f'Ramki: {count}'
    page.locator('#themeToggle').click()
    assert page.locator('html').get_attribute('data-theme') == 'dark'
    for frame in frames.all():
        assert frame.evaluate("el => getComputedStyle(el).borderTopStyle === 'solid' && parseFloat(getComputedStyle(el).borderTopWidth) >= 2")
    # Simulate a stylesheet mismatch and require a visible diagnostic.
    page.add_style_tag(content='.preview-statement {border:0!important}')
    page.evaluate("() => updateReaderFrameStatus()")
    assert page.locator('#readerFrameStatus').inner_text() == 'Ramki: błąd stylów'
    page.locator('style').last.evaluate('el => el.remove()')
    page.evaluate("() => updateReaderFrameStatus()")
    assert page.locator('#readerFrameStatus').inner_text() == f'Ramki: {count}'
    page.locator('#themeToggle').click()
    page.locator('#togglePreview').click()
    assert box.is_hidden() and page.locator('#latexSource').is_visible()
    page.locator('#togglePreview').click()
    assert box.is_visible() and frames.count() == count
    definition.scroll_into_view_if_needed()
    page.screenshot(path=str(Path(os.environ.get('TEMP', '/tmp')) / 'atlas-real-chapter-frames.png'))
    # Needspace reserves print layout only, including starred/capitalized spelling.
    space_source = (r"Tekst przed.\Needspace{19\baselineskip} "
                    r"Tekst po.\needspace{2\baselineskip}\Needspace*{3em} Koniec.")
    page.evaluate("latex => renderSimplified(latex, 'GMK-04')", space_source)
    assert all(text in box.inner_text() for text in ('Tekst przed.', 'Tekst po.', 'Koniec.'))
    assert not any(token in box.inner_text() for token in ('Needspace', 'needspace', 'baselineskip', '3em'))
    page.evaluate("() => openModule('ALG-08')")
    page.locator('#docTitle').filter(has_text='Geometria biwymierna').wait_for()
    chapter = (ROOT.parent / 'chapters/pl/algebraic_geometry/08-geometria-biwymierna-i-modele-minimalne-powierzchni.tex').read_text(encoding='utf-8')
    page.evaluate("latex => renderSimplified(latex, 'ALG-08')", chapter)
    box = page.locator('#simplified')
    page.wait_for_function("document.querySelectorAll('#simplified .preview-figure').length === 4 && [...document.querySelectorAll('#simplified .preview-figure')].every(box => box.querySelector('button') || (box.querySelector('img')?.complete && box.querySelector('img').naturalWidth > 0))", timeout=90000)
    assert box.locator('.preview-figure').count() == 4
    assert box.locator('.preview-figure button').count() == 0, box.locator('.preview-figure').all_inner_texts()
    page.wait_for_function("tikzActive.size === 0 && tikzQueue.length === 0")
    # Exercise queue lifecycle with real DOM/AbortController and controlled
    # responses, independently of the speed of the TeX compiler.
    queue_cases = page.evaluate("""async () => {
        const originalFetch=window.fetch, originalCreate=URL.createObjectURL,
              originalRevoke=URL.revokeObjectURL;
        const host=document.createElement('div');document.body.append(host);
        const requests=[],created=[],revoked=[];
        const wait=async condition=>{
            for(let i=0;i<500;i++){
                if(condition())return;
                await new Promise(resolve=>setTimeout(resolve,10));
            }
            throw Error('TikZ lifecycle timeout');
        };
        const good=()=>new Response(new Blob([
            '<svg xmlns="http://www.w3.org/2000/svg" width="10" height="10"><rect width="10" height="10"/></svg>'
        ],{type:'image/svg+xml'}));
        let count=0;
        try{
            window.fetch=(url,options)=>{
                if(!url.includes('/ATLAS-TIKZ-QUEUE/'))return originalFetch(url,options);
                return new Promise((resolve,reject)=>{
                    const signal=options.signal;
                    requests.push({url,resolve,signal});
                    signal.addEventListener('abort',()=>reject(new Error('aborted')),{once:true});
                });
            };
            URL.createObjectURL=blob=>{const url=originalCreate.call(URL,blob);created.push(url);return url;};
            URL.revokeObjectURL=url=>{revoked.push(url);originalRevoke.call(URL,url);};
            const figures=Array.from({length:6},()=>{
                const figure=document.createElement('figure');host.append(figure);return figure;
            });
            const hashes=await Promise.all(figures.map(async (_,i)=>{
                const digest=await crypto.subtle.digest('SHA-256',new TextEncoder().encode('fixture'+i));
                return Array.from(new Uint8Array(digest),b=>b.toString(16).padStart(2,'0')).join('');
            }));
            const request=i=>requests.find(r=>r.url.endsWith('/'+hashes[i]+'.png'));
            const jobs=figures.map((figure,i)=>loadTikzFigure(figure,'fixture'+i,'ATLAS-TIKZ-QUEUE',true));
            figures[5].remove();
            await wait(()=>requests.length===3);
            if(tikzActive.size!==3)throw Error('concurrency cap');
            count++;
            figures[0].remove();
            await wait(()=>requests.length===4);
            if(!request(0).signal.aborted)throw Error('detached fetch not aborted');
            count++;
            request(1).resolve(good());await wait(()=>requests.length===5);
            if(!figures[1].querySelector('img')?.naturalWidth||revoked.length!==1)
                throw Error('image did not release slot and Blob URL');
            count++;
            request(2).resolve(new Response(JSON.stringify({detail:'fixture failure'}),{status:500}));
            request(3).resolve(new Response(new Blob(['invalid image'],{type:'image/png'})));
            request(4).resolve(good());
            await Promise.all(jobs);
            if(requests.length!==5||tikzActive.size||tikzQueue.length)
                throw Error('queue retained detached work');
            count++;
            if(!figures[2].querySelector('button')||!figures[3].querySelector('button')||
               !figures[2].textContent.includes('fixture failure'))
                throw Error('retry UI missing');
            count++;
            if(created.length!==3||revoked.length!==3||
                created.some(url=>revoked.filter(v=>v===url).length!==1))
                throw Error('Blob release mismatch');
            count++;
            figures[2].querySelector('button').click();
            await wait(()=>requests.length===6);
            requests[5].resolve(good());
            await wait(()=>tikzActive.size===0&&tikzQueue.length===0);
            if(!figures[2].querySelector('img')?.naturalWidth||revoked.length!==4)
                throw Error('retry did not complete');
            count++;
            const controller=new AbortController(),figure=document.createElement('figure');
            host.append(figure);
            const loading=displayTikzBlob(figure,new Blob(['pending']), 'fixture',controller.signal);
            controller.abort();await loading;
            if(created.length!==5||revoked.length!==5)throw Error('abort leaked Blob URL');
            return count+1;
        }finally{
            host.remove();
            for(const active of tikzActive)
                if(!active.figure.isConnected)active.controller.abort();
            await wait(()=>!tikzActive.size&&!tikzQueue.length);
            window.fetch=originalFetch;URL.createObjectURL=originalCreate;URL.revokeObjectURL=originalRevoke;
        }
    }""")
    assert queue_cases == 8
    text = box.inner_text()
    assert r'\providecommand' not in text and r'\noindent' not in text and r'\atlasref' not in text
    assert 'Dlaczego izomorfizm' in box.locator('h3').first.inner_text()
    assert box.locator('.ref-link').filter(has_text='AA-21:').count() == 1
    assert box.locator('.katex').count() > 20
    assert page.locator('#mathPreviewStatus').is_hidden(), page.locator('#mathPreviewStatus').inner_text()
    assert box.locator('.preview-block-title').filter(has_text='Definicja').count() > 0
    layout = box.locator('p').filter(has_text='Przy badaniu').evaluate('el => ({whiteSpace:getComputedStyle(el).whiteSpace,width:el.clientWidth,parent:el.parentElement.clientWidth})')
    assert layout['whiteSpace'] == 'normal' and layout['width'] > layout['parent'] * .9, layout
    # Balanced arguments, comments, math preservation and HTML safety.
    page.evaluate(r'''() => renderSimplified('Tekst pierwszej linii\nciąg dalszy.\n\n\\textbf{Ważne \\emph{zagnieżdżenie}} % komentarz\n $x<y$ <img src=x onerror=alert(1)> \\[a+b\\]', 'ALG-08')''')
    assert box.locator('strong em').inner_text() == 'zagnieżdżenie'
    assert box.locator('img').count() == 0
    assert 'komentarz' not in box.inner_text()
    assert box.locator('.katex').count() == 2
    # A starred heading is visible once; its ToC metadata is not prose.
    toc_source = (r"\chapter*{Wstęp do grafów}\phantomsection"
                  r"\addcontentsline {toc}{chapter}{Wstęp \textbf{do grafów}}"
                  r"\addtocontents{toc}{\protect\smallskip}"
                  "\n\nDalszy tekst.")
    page.evaluate("latex => renderSimplified(latex, 'GRF-01')", toc_source)
    assert box.locator('h2').count() == 1
    assert box.locator('h2').inner_text() == 'Wstęp do grafów'
    assert box.inner_text().count('Wstęp') == 1
    assert 'Dalszy tekst.' in box.inner_text()
    assert not any(token in box.inner_text() for token in ('addcontentsline', 'addtocontents', 'phantomsection', 'tocchapter'))
    page.locator('#themeToggle').click()
    assert page.locator('html').get_attribute('data-theme') == 'dark'
    dark = box.evaluate('el => ({background:getComputedStyle(el).backgroundColor,color:getComputedStyle(el).color})')
    assert dark['background'] != 'rgb(255, 255, 255)', dark
    page.reload(wait_until='networkidle')
    assert page.locator('html').get_attribute('data-theme') == 'dark'
    page.evaluate("() => openModule('ALG-08')")
    page.locator('#docTitle').filter(has_text='Geometria biwymierna').wait_for()
    page.evaluate("latex => renderSimplified(latex, 'ALG-08')", chapter)
    page.wait_for_function("[...document.querySelectorAll('#simplified .preview-figure img')].filter(img => img.complete && img.naturalWidth > 0).length === 4", timeout=90000)
    box.locator('.preview-figure').first.scroll_into_view_if_needed()
    page.screenshot(path=os.environ.get('MATLIB_SCREENSHOT', str(Path(os.environ['TEMP']) / 'atlas-reader-dark.png')))
    page.set_viewport_size({'width': 390, 'height': 844})
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.locator('#themeToggle').click()
    assert page.locator('html').get_attribute('data-theme') == 'light'
    # Repository-backed Plotly figures are lazy, sandboxed and scoped to their chapter.
    inverse_chapter = (ROOT.parent / 'chapters/pl/mathematical_analysis_ii/21-twierdzenie-o-funkcji-odwrotnej.tex').read_text(encoding='utf-8')
    page.set_viewport_size({'width': 1520, 'height': 900})
    page.evaluate("latex => renderSimplified(latex, 'AM2-21')", inverse_chapter)
    host = box.locator('.atlas-plot-host')
    assert host.count() == 1
    assert host.locator('iframe').count() == 0
    host.locator('.atlas-plot-toggle').click()
    iframe = host.locator('iframe')
    assert iframe.get_attribute('sandbox') == 'allow-scripts'
    frame = host.frame_locator('iframe')
    frame.locator('#plot[data-ready=true]').wait_for(timeout=60000)
    assert frame.locator('#plot .gl-container').count() > 0
    host.locator('.atlas-plot-toggle').click()
    assert iframe.count() == 0
    page.evaluate("latex => renderSimplified(latex, 'AM2-17')", inverse_chapter)
    assert box.locator('.atlas-plot-host').count() == 0
    # AM II 01: exact polyhedral faces, 12 true edges each, no diagonals.
    source = (ROOT.parent / 'chapters/pl/mathematical_analysis_ii/01-przestrzenie-unormowane-i-banacha.tex').read_text(encoding='utf-8')
    page.evaluate("latex => renderSimplified(latex, 'AM2-01')", source)
    page.wait_for_function(
        """() => {
            const images = [...document.querySelectorAll('#simplified .atlas-tikz-preview img')];
            return images.length === 2 && images.every(img => img.complete && img.naturalWidth > 0);
        }""", timeout=180000)
    host = box.locator('.atlas-plot-host')
    assert host.count() == 1
    host.locator('.atlas-plot-toggle').click()
    frame = host.frame_locator('iframe')
    plot = frame.locator('#plot[data-ready=true]')
    plot.wait_for(timeout=60000)
    geometry = plot.evaluate("""el => {
        const d=el.data;
        return {types:d.map(t=>t.type), edges:[d[1],d[4]].map(t=>t.x.filter(x=>x===null).length),
                triangles:[d[0].i.length,d[3].i.length]};
    }""")
    assert geometry == {'types': ['mesh3d', 'scatter3d', 'surface', 'mesh3d', 'scatter3d'],
                        'edges': [12, 12], 'triangles': [8, 12]}, geometry
    host.locator('.atlas-plot-toggle').click()
    assert host.locator('iframe').count() == 0
    # Static TikZ and interactive Plotly coexist in chapters 19–24.
    for module, filename in [
        ('AM2-22', '22-twierdzenie-o-funkcji-uwiklanej.tex'),
        ('AM2-23', '23-twierdzenia-o-rzedzie.tex'),
        ('AM2-25', '25-podrozmaitosci-przestrzeni-euklidesowej.tex'),
        ('AM2-26', '26-ekstrema-zwiazane.tex'),
        ('AM2-27', '27-rachunek-rozniczkowy-na-podrozmaitosciach.tex'),
        ('AM2-28', '28-calka-riemanna.tex'),
    ]:
        source = (ROOT.parent / 'chapters/pl/mathematical_analysis_ii' / filename).read_text(encoding='utf-8')
        page.evaluate("([latex, code]) => renderSimplified(latex, code)", [source, module])
        # Dynamic TikZ first inserts a placeholder and loads the image asynchronously.
        # Wait for the actual decoded image, not just for an immediate DOM snapshot.
        expected = 2 if module == 'AM2-28' else 1
        assert box.locator('.atlas-tikz-preview').count() == expected, module
        page.wait_for_function(
            """expected => {
                const images = [...document.querySelectorAll('#simplified .atlas-tikz-preview img')];
                return images.length === expected && images.every(img => img.complete && img.naturalWidth > 0);
            }""", arg=expected, timeout=180000
        )
        assert box.locator('.atlas-tikz-preview img').count() == expected, module
        hosts = box.locator('.atlas-plot-host')
        interactive_ids = {
            'AM2-22': ['am2_19_implicit.html', 'am2_22_local_implicit.html'],
            'AM2-23': ['am2_20_rank.html'],
            'AM2-25': ['am2_21_tangent.html'],
            'AM2-26': ['am2_22_constrained.html', 'am2_26_lagrange.html'],
            'AM2-27': ['am2_23_gradient.html'],
            'AM2-28': ['am2_28_darboux.html', 'am2_28_riemann.html'],
        }[module]
        actual_ids = hosts.evaluate_all("els => els.map(el => el.dataset.plotId)")
        assert sorted(actual_ids) == sorted(interactive_ids), (module, actual_ids)
        if module == 'AM2-28':
            for i, identifier in enumerate(('am2_28_darboux.html', 'am2_28_riemann.html')):
                host = hosts.nth(i)
                assert host.locator('iframe').count() == 0
                host.locator('.atlas-plot-toggle').click()
                iframe = host.locator('iframe')
                assert iframe.get_attribute('sandbox') == 'allow-scripts'
                assert iframe.get_attribute('src').endswith(identifier)
                plot = host.frame_locator('iframe').locator('#plot[data-ready=true]')
                plot.wait_for(timeout=60000)
                check = plot.evaluate("""el => {
                    const d=el.data, m=d.filter(t=>t.type==='mesh3d');
                    const lines=d.filter(t=>t.type==='scatter3d'&&t.mode==='lines');
                    const upper=lines.filter(t=>t.line.color==='#d97706');
                    const marks=d.find(t=>t.mode==='markers');
                    const surf=d.find(t=>t.type==='surface');
                    return {meshes:m.length, edges:lines.length,
                        volume:m.reduce((a,t)=>a+Math.max(...t.z)/4,0),
                        upper:upper.reduce((a,t)=>a+Math.max(...t.z.filter(z=>z!==null))/4,0),
                        surface:!!surf, marks:marks?marks.z:[]};
                }""")
                assert check['meshes'] == 4 and check['surface'], check
                assert check['edges'] == (8 if i == 0 else 4), check
                assert abs(check['volume']-(.5 if i == 0 else 2/3)) < 1e-12, check
                if i == 0:
                    assert abs(check['upper']-5/6) < 1e-12, check
                else:
                    assert len(check['marks']) == 4, check
                    assert abs(sum(check['marks'])/4-2/3) < 1e-12, check
                host.locator('.atlas-plot-toggle').click()
                assert iframe.count() == 0
            continue
        host = box.locator(f'[data-plot-id="{interactive_ids[0]}"]')
        assert host.locator('iframe').count() == 0
        host.locator('.atlas-plot-toggle').click()
        assert host.locator('iframe').get_attribute('sandbox') == 'allow-scripts'
        frame = host.frame_locator('iframe')
        frame.locator('#plot[data-ready=true]').wait_for(timeout=60000)
        assert frame.locator('#plot .gl-container').count() > 0
        if module == 'AM2-27':
            check = frame.locator('#plot').evaluate("""el => {
                const d=el.data, vec=t=>['x','y','z'].map(k=>t[k][1]-t[k][0]);
                const [g,w,e]=d.slice(2).map(vec), p=[d[1].x[0],d[1].y[0],d[1].z[0]];
                const dot=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0);
                let error=0;
                for(let i=0;i<d[0].z.length;i++)for(let j=0;j<d[0].z[i].length;j++)
                    error=Math.max(error,Math.abs(d[0].x[i][j]**2+d[0].y[i][j]**2+d[0].z[i][j]**2-1));
                return {types:d.map(t=>t.type), error, dot:Math.max(Math.abs(dot(g,w)),Math.abs(dot(g,e)),Math.abs(dot(w,e))),
                    sum:Math.max(...[g,w,e].map(v=>Math.abs(Math.hypot(...v)-1)),...w.map((v,i)=>Math.abs(v-p[i])))};
            }""")
            assert check['types'] == ['surface', 'scatter3d', 'scatter3d', 'scatter3d', 'scatter3d']
            assert max(check['error'], abs(check['dot']), check['sum']) < 1e-12
        host.locator('.atlas-plot-toggle').click()
        assert host.locator('iframe').count() == 0
        # New local-sphere and Lagrange figures coexist with the original
        # examples; static figure counts do not determine interactive counts.
        for identifier in interactive_ids[1:]:
            extra = box.locator(f'[data-plot-id="{identifier}"]')
            assert extra.locator('iframe').count() == 0
            extra.locator('.atlas-plot-toggle').click()
            iframe = extra.locator('iframe')
            assert iframe.get_attribute('sandbox') == 'allow-scripts'
            assert iframe.get_attribute('src').endswith(identifier)
            plot = extra.frame_locator('iframe').locator('#plot[data-ready=true]')
            plot.wait_for(timeout=60000)
            assert plot.evaluate('el => el.data.length > 0 && !!el._fullLayout')
            extra.locator('.atlas-plot-toggle').click()
            assert iframe.count() == 0
    # AM II 29/34: horizontal sections now belong to Lebesgue integration;
    # the Gram area multiplier remains in Hausdorff integration.
    for i, (module, filename, identifier, expected_ids) in enumerate((
        ('AM2-29', '29-calka-lebesguea-w-rn.tex', 'am2_26_layers.html',
         ['am2_26_layers.html', 'am2_29_lebesgue.html']),
        ('AM2-34', '34-miara-hausdorffa-i-calkowanie.tex', 'am2_26_gram.html',
         ['am2_26_gram.html']),
    )):
        source = (ROOT.parent / 'chapters/pl/mathematical_analysis_ii' / filename).read_text(encoding='utf-8')
        page.evaluate("([latex, code]) => renderSimplified(latex, code)", [source, module])
        hosts = box.locator('.atlas-plot-host')
        assert sorted(hosts.evaluate_all("els => els.map(el => el.dataset.plotId)")) == expected_ids, module
        host = box.locator(f'[data-plot-id="{identifier}"]')
        assert host.locator('iframe').count() == 0
        host.locator('.atlas-plot-toggle').click()
        iframe = host.locator('iframe')
        assert iframe.get_attribute('sandbox') == 'allow-scripts'
        assert iframe.get_attribute('src').endswith(identifier)
        plot = host.frame_locator('iframe').locator('#plot[data-ready=true]')
        plot.wait_for(timeout=60000)
        if i == 0:
            check = plot.evaluate("""el => {
                const cuts=el.data.slice(2), slider=el.layout.sliders[0];
                return {count:cuts.length, steps:slider.steps.length,
                    visible:cuts.filter(t=>t.visible===true).length,
                    error:Math.max(...cuts.map(t=>Math.abs(Math.max(...t.x)-(1-t.z[0])))),
                    activeHeight:cuts[slider.active].z[0],
                    activeArea:Math.max(...cuts[slider.active].x)**2,
                    stepVisibility:slider.steps.every((s,i)=>s.args[0].visible.slice(2).every((v,j)=>v===(i===j)))};
            }""")
            assert check['count'] == check['steps'] == 20 and check['visible'] == 1, check
            assert check['error'] < 1e-12 and check['stepVisibility'], check
            assert abs(check['activeHeight']-.4) < 1e-12 and abs(check['activeArea']-.36) < 1e-12, check
        else:
            check = plot.evaluate("""el => {
                const s=el.data[2], a=[s.x[1]-s.x[0],0,s.z[0][1]-s.z[0][0]],
                    b=[0,s.y[1]-s.y[0],s.z[1][0]-s.z[0][0]];
                const cross=[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];
                return {area:Math.hypot(...cross), projected:a[0]*b[1]};
            }""")
            assert abs(check['area']-3**.5/16) < 1e-12, check
            assert abs(check['projected']-1/16) < 1e-12, check
        host.locator('.atlas-plot-toggle').click()
        assert iframe.count() == 0
    # AM II 31: transverse tube volumes for all slider positions.
    source = (ROOT.parent / 'chapters/pl/mathematical_analysis_ii/31-calki-na-zbiorach-nieograniczonych-i-z-osobliwosciami.tex').read_text(encoding='utf-8')
    page.evaluate("latex => renderSimplified(latex, 'AM2-31')", source)
    host = box.locator('.atlas-plot-host')
    assert host.count() == 1
    host.locator('.atlas-plot-toggle').click()
    iframe = host.locator('iframe')
    assert iframe.get_attribute('sandbox') == 'allow-scripts'
    assert iframe.get_attribute('src').endswith('am2_27_tubes.html')
    plot = host.frame_locator('iframe').locator('#plot[data-ready=true]')
    plot.wait_for(timeout=60000)
    check = plot.evaluate("""el => {
        const s=el.layout.sliders[0], d=el.data;
        let error=0;
        const radii=[.025,.05,.1,.2,.3,.4,.5,.6,.7,.8];
        for(let h=0;h<radii.length;h++){
            const r=radii[h];
            for(let k=0;k<3;k++){
                const m=d[3+6*h+2*k];
                const volume=['x','y','z'].reduce((v,a)=>v*(Math.max(...m[a])-Math.min(...m[a])),1);
                error=Math.max(error,Math.abs(volume-8*r**(3-k)));
            }
        }
        return {error, steps:s.steps.length, active:s.active,
            visible:d.slice(3).filter(t=>t.visible===true).length};
    }""")
    assert check['error'] < 1e-12 and check['steps'] == 10, check
    assert check['active'] == 5 and check['visible'] == 6, check
    host.locator('.atlas-plot-toggle').click()
    assert iframe.count() == 0
    # AM II 35: two parametrizations of the same helix.
    source = (ROOT.parent / 'chapters/pl/mathematical_analysis_ii/35-krzywe-dlugosc-i-prostowalnosc.tex').read_text(encoding='utf-8')
    page.evaluate("latex => renderSimplified(latex, 'AM2-35')", source)
    hosts = box.locator('.atlas-plot-host')
    assert hosts.count() == 3
    host = hosts.nth(0)
    host.locator('.atlas-plot-toggle').click()
    iframe = host.locator('iframe')
    assert iframe.get_attribute('sandbox') == 'allow-scripts'
    assert iframe.get_attribute('src').endswith('am2_29_arclength.html')
    plot = host.frame_locator('iframe').locator('#plot[data-ready=true]')
    plot.wait_for(timeout=60000)
    check = plot.evaluate("""el => {
        let error=0;
        const d=el.data,s=el.layout.sliders[0];
        for(let i=0;i<21;i++){
            const t=i/20;
            for(let k=0;k<2;k++){
                const q=k?t*t:t, m=d[3+4*i+2*k];
                error=Math.max(error,Math.abs(m.x[0]-Math.cos(2*Math.PI*q)),
                    Math.abs(m.y[0]-Math.sin(2*Math.PI*q)),Math.abs(m.z[0]-2*q));
            }
        }
        return {error,steps:s.steps.length,active:s.active};
    }""")
    assert check['error'] < 1e-12 and check['steps'] == 21 and check['active'] == 10, check
    host.locator('.atlas-plot-toggle').click()
    assert iframe.count() == 0
    for i, identifier in enumerate(('am2_29_oscillations.html', 'am2_29_cantor.html'),1):
        host = hosts.nth(i)
        host.locator('.atlas-plot-toggle').click()
        iframe = host.locator('iframe')
        assert iframe.get_attribute('sandbox') == 'allow-scripts'
        assert iframe.get_attribute('src').endswith(identifier)
        plot = host.frame_locator('iframe').locator('#plot[data-ready=true]')
        plot.wait_for(timeout=60000)
        if i == 1:
            check = plot.evaluate("""el => {
                let error=0;
                for(let j=0;j<12;j++){
                    const d=el.data[3*j], a=(j+1)/4;
                    d.x.forEach((x,k)=>error=Math.max(error,Math.abs(d.y[k]-x**a*Math.sin(1/x))));
                }
                return {error,steps:el.layout.sliders[0].steps.length};
            }""")
            assert check['error'] < 1e-12 and check['steps'] == 12, check
        else:
            check = plot.evaluate("""el => {
                let error=0;
                for(let n=0;n<9;n++){
                    const d=el.data[2*n+1];
                    let mass=0,support=0;
                    for(let k=0;k<d.x.length;k+=3){
                        const w=d.x[k+1]-d.x[k];
                        mass+=w*d.y[k];
                        if(d.y[k]>0)support+=w;
                    }
                    error=Math.max(error,Math.abs(mass-1),Math.abs(support-(2/3)**n));
                }
                return {error,steps:el.layout.sliders[0].steps.length};
            }""")
            assert check['error'] < 1e-12 and check['steps'] == 9, check
        host.locator('.atlas-plot-toggle').click()
        assert iframe.count() == 0
    # AM II 30: exact section areas and local nonlinear area ratios.
    source = (ROOT.parent / 'chapters/pl/mathematical_analysis_ii/30-calki-wielokrotne-i-zamiana-zmiennych.tex').read_text(encoding='utf-8')
    page.evaluate("latex => renderSimplified(latex, 'AM2-30')", source)
    hosts = box.locator('.atlas-plot-host')
    assert hosts.count() == 3
    for i, identifier in enumerate(('am2_30_sections.html', 'am2_30_jacobian.html')):
        host = hosts.nth(i)
        host.locator('.atlas-plot-toggle').click()
        iframe = host.locator('iframe')
        assert iframe.get_attribute('sandbox') == 'allow-scripts'
        assert iframe.get_attribute('src').endswith(identifier)
        plot = host.frame_locator('iframe').locator('#plot[data-ready=true]')
        plot.wait_for(timeout=60000)
        if i == 0:
            check = plot.evaluate("""el => {
                let error=0;
                for(let j=0;j<42;j++){
                    const d=el.data[j+2],t=(j%21)/20;
                    const area=(d.z[2]+d.z[3])/2;
                    error=Math.max(error,Math.abs(area-(j<21?1+t:.5+2*t)));
                }
                return {error,steps:el.layout.sliders[0].steps.length};
            }""")
            assert check['error'] < 1e-12 and check['steps'] == 42, check
        else:
            check = plot.evaluate("""el => {
                let error=0;
                const area=d=>Math.abs(d.x.slice(0,-1).reduce((s,x,k)=>s+x*d.y[k+1]-d.x[k+1]*d.y[k],0))/2;
                const a=el.data[38],b=el.data[39];
                const u=(a.x[0]+a.x[1])/2;
                error=Math.abs(area(b)/area(a)-u);
                return {error,count:el.data.length,u};
            }""")
            assert check['error'] < 1e-10 and check['count'] == 40, check
            assert abs(check['u']-1.5)<1e-12, check
        host.locator('.atlas-plot-toggle').click()
        assert iframe.count() == 0
    host = hosts.nth(2)
    host.locator('.atlas-plot-toggle').click()
    iframe = host.locator('iframe')
    assert iframe.get_attribute('sandbox') == 'allow-scripts'
    assert iframe.get_attribute('src').endswith('am2_30_curvilinear_cells.html')
    plot = host.frame_locator('iframe').locator('#plot[data-ready=true]')
    plot.wait_for(timeout=60000)
    check = plot.evaluate("""el => {
        const ds=[.05,.075,.1,.15,.2,.3,.4],r=1.2,p=.65;
        let error=0,edges=true;
        for(let j=0;j<ds.length;j++){
            const d=ds[j];
            for(let k=0;k<2;k++){
                const m=el.data[4*j+2*k],e=el.data[4*j+2*k+1];
                const exact=k?((r+d)**3-r**3)/3*(Math.cos(p)-Math.cos(p+d))*d:
                    d*d*(r*d+d*d/2);
                let vol=0;
                for(let l=0;l<m.i.length;l++){
                    const a=m.i[l],b=m.j[l],c=m.k[l];
                    vol+=(m.x[a]*(m.y[b]*m.z[c]-m.z[b]*m.y[c])
                        +m.y[a]*(m.z[b]*m.x[c]-m.x[b]*m.z[c])
                        +m.z[a]*(m.x[b]*m.y[c]-m.y[b]*m.x[c]))/6;
                }
                error=Math.max(error,Math.abs(vol/exact-1));
                edges=edges&&e.x.filter(x=>x===null).length===12&&m.i.length===3072;
            }
        }
        return {error,edges,steps:el.layout.sliders[0].steps.length};
    }""")
    assert check['error'] < .003 and check['edges'] and check['steps'] == 7, check
    host.locator('.atlas-plot-toggle').click()
    assert iframe.count() == 0
    # AM II 37: projection control, canonical spherical cap and torus figures.
    # AM II 36: area of the vertical curtain.
    source36 = (ROOT.parent / 'chapters/pl/mathematical_analysis_ii/36-calki-krzywoliniowe.tex').read_text(encoding='utf-8')
    page.evaluate("latex => renderSimplified(latex, 'AM2-36')", source36)
    host36 = box.locator('.atlas-plot-host')
    assert host36.count() == 1
    host36.locator('.atlas-plot-toggle').click()
    frame36 = host36.frame_locator('iframe')
    plot36 = frame36.locator('#plot[data-ready=true]')
    plot36.wait_for(timeout=60000)
    control36 = frame36.locator('select, input[type=range]')
    assert control36.count() == 1
    import math
    errors36 = []
    for n in (2,6,20,40):
        control36.evaluate("""(el,n)=>{el.value=String(n);el.dispatchEvent(new Event(el.tagName==='SELECT'?'change':'input',{bubbles:true}));}""",n)
        expected = 2*math.sin(math.pi/(2*n))*sum(1+.4*math.sin((i+.5)*math.pi/n) for i in range(n))
        frame36.locator('#plot .gtitle').filter(has_text=f'Sₙ = {expected:.5f}').wait_for(timeout=15000)
        check36 = plot36.evaluate("""el=>{
            const m=el.data[1];let area=0,error=0;
            for(let k=0;k<m.x.length;k+=4){
                area+=Math.hypot(m.x[k+1]-m.x[k],m.y[k+1]-m.y[k])*m.z[k+2];
                for(let j=k;j<k+4;j++)error=Math.max(error,Math.abs(m.x[j]**2+m.y[j]**2-1));
            }
            return {area,error,count:m.x.length,faces:m.i.length};
        }""")
        assert check36['count']==4*n and check36['faces']==2*n, check36
        assert check36['error']<1e-12 and abs(check36['area']-expected)<1e-12, check36
        errors36.append(abs(expected-math.pi-.8))
    assert all(a>b for a,b in zip(errors36,errors36[1:])), errors36
    host36.locator('.atlas-plot-toggle').click()
    source = (ROOT.parent / 'chapters/pl/mathematical_analysis_ii/37-calki-powierzchniowe-i-miara-hausdorffa.tex').read_text(encoding='utf-8')
    page.evaluate("latex => renderSimplified(latex, 'AM2-37')", source)
    hosts = box.locator('.atlas-plot-host')
    assert hosts.count() == 4
    host = box.locator('[data-plot-id="am2_37_surface_projection.html"]')
    host.locator('.atlas-plot-toggle').click()
    iframe = host.locator('iframe')
    assert iframe.get_attribute('sandbox') == 'allow-scripts'
    assert iframe.get_attribute('src').endswith('am2_37_surface_projection.html')
    frame = host.frame_locator('iframe')
    plot = frame.locator('#plot[data-ready=true]')
    plot.wait_for(timeout=60000)
    control = frame.locator('select, input[type=range]')
    assert control.count() == 1
    for n in (2,4,8,20):
        slope=1
        control.evaluate("""(el,value)=>{
            el.value=String(value);
            el.dispatchEvent(new Event(el.tagName==='SELECT'?'change':'input',{bubbles:true}));
        }""",n)
        expected=sum((1+4*slope**2*((i+.5)**2+(j+.5)**2)/n**2)**.5
                     for i in range(n) for j in range(n))/n**2
        frame.locator('#plot .gtitle').filter(has_text=f'Sₙ = {expected:.5f}').wait_for(timeout=15000)
        check=plot.evaluate("""(el,params)=>{
            const [a,n]=params,m=el.data[2];
            let error=0,area=0;
            for(let k=0;k<m.x.length;k+=4){
                const u=(m.x[k]+m.x[k+2])/2,v=(m.y[k]+m.y[k+2])/2;
                for(let l=k;l<k+4;l++)
                    error=Math.max(error,Math.abs(m.z[l]-a*(u*u+v*v)-2*a*(u*(m.x[l]-u)+v*(m.y[l]-v))));
                const p=[m.x[k+1]-m.x[k],m.y[k+1]-m.y[k],m.z[k+1]-m.z[k]];
                const q=[m.x[k+3]-m.x[k],m.y[k+3]-m.y[k],m.z[k+3]-m.z[k]];
                area+=Math.hypot(p[1]*q[2]-p[2]*q[1],p[2]*q[0]-p[0]*q[2],p[0]*q[1]-p[1]*q[0]);
            }
            return {error,area,count:m.x.length,faces:m.i.length};
        }""",[slope,n])
        assert check['count']==4*n*n and check['faces']==2*n*n, check
        assert check['error']<1e-12 and abs(check['area']-expected)<1e-12, check
    host.locator('.atlas-plot-toggle').click()
    assert iframe.count() == 0
    for i, identifier in enumerate(('am2_33_spherical_cap.html', 'am2_33_torus.html')):
        host = box.locator(f'[data-plot-id="{identifier}"]')
        host.locator('.atlas-plot-toggle').click()
        iframe = host.locator('iframe')
        assert iframe.get_attribute('sandbox') == 'allow-scripts'
        assert iframe.get_attribute('src').endswith(identifier)
        plot = host.frame_locator('iframe').locator('#plot[data-ready=true]')
        plot.wait_for(timeout=60000)
        check = plot.evaluate("""(el, i) => {
            const d=el.data[0];
            let error=0, minZ=Infinity, maxZ=-Infinity;
            for(let a=0;a<d.x.length;a++)for(let b=0;b<d.x[a].length;b++){
                const x=d.x[a][b], y=d.y[a][b], z=d.z[a][b];
                const residual=i===0?x*x+y*y+z*z-1:x*x+(Math.hypot(y,z)-2)**2-.36;
                error=Math.max(error,Math.abs(residual));
                minZ=Math.min(minZ,z);maxZ=Math.max(maxZ,z);
            }
            return {error,minZ,maxZ,type:d.type};
        }""", i)
        assert check['type'] == 'surface' and check['error'] < 1e-12, check
        if i == 0:
            assert abs(check['minZ']-.5) < 1e-12 and abs(check['maxZ']-1) < 1e-12, check
        host.locator('.atlas-plot-toggle').click()
        assert iframe.count() == 0
    # Weighted surface: verify the actual mesh and midpoint densities.
    host = box.locator('[data-plot-id="am2_37_density.html"]')
    host.locator('.atlas-plot-toggle').click()
    frame = host.frame_locator('iframe')
    plot = frame.locator('#plot[data-ready=true]')
    plot.wait_for(timeout=60000)
    for n in (2,4,20):
        frame.locator('select, input[type=range]').evaluate("""(el,n)=>{el.value=String(n);el.dispatchEvent(new Event(el.tagName==='SELECT'?'change':'input',{bubbles:true}));}""",n)
        expected = sum((1+((i+.5)/n)**2+((j+.5)/n)**2)*math.hypot(1,2*(i+.5)/n,2*(j+.5)/n)/n**2 for i in range(n) for j in range(n))
        frame.locator('#plot .gtitle').filter(has_text=f'Masa ≈ {expected:.5f}').wait_for(timeout=15000)
        check = plot.evaluate("""el=>{
            const m=el.data[1];let error=0,mass=0;
            for(let k=0;k<m.x.length;k+=4){
                const u=(m.x[k]+m.x[k+2])/2,v=(m.y[k]+m.y[k+2])/2,h=1+u*u+v*v;
                for(let j=k;j<k+4;j++)error=Math.max(error,Math.abs(m.intensity[j]-h));
                const p=[m.x[k+1]-m.x[k],m.y[k+1]-m.y[k],m.z[k+1]-m.z[k]];
                const q=[m.x[k+3]-m.x[k],m.y[k+3]-m.y[k],m.z[k+3]-m.z[k]];
                mass+=h*Math.hypot(p[1]*q[2]-p[2]*q[1],p[2]*q[0]-p[0]*q[2],p[0]*q[1]-p[1]*q[0]);
            }
            return {mass,error,count:m.x.length};
        }""")
        assert check['count']==4*n*n and check['error']<1e-12 and abs(check['mass']-expected)<1e-12, check
    host.locator('.atlas-plot-toggle').click()
    # AM II 39: orientation reverses scalar circulation and flux.
    source = (ROOT.parent / 'chapters/pl/mathematical_analysis_ii/39-calki-skierowane-i-zorientowane.tex').read_text(encoding='utf-8')
    page.evaluate("latex => renderSimplified(latex, 'AM2-39')", source)
    hosts39 = box.locator('.atlas-plot-host')
    assert sorted(hosts39.evaluate_all("els => els.map(el => el.dataset.plotId)")) == [
        'am2_39_circulation.html', 'am2_39_flux.html', 'am2_39_two_paths_archive.html',
    ]
    archived = box.locator('[data-plot-id="am2_39_two_paths_archive.html"]')
    label39 = r'\label{ma2:ex:line-two-paths}'
    anchor_line39 = source[:source.rfind(r'\begin{przyklad}', 0, source.index(label39))].count('\n') + 1
    assert archived.evaluate("el => Number(el.parentElement.previousElementSibling.dataset.sourceLine)") == anchor_line39
    archived.locator('.atlas-plot-toggle').click()
    archived.frame_locator('iframe').locator('.js-plotly-plot .main-svg').first.wait_for(timeout=60000)
    archived.locator('.atlas-plot-toggle').click()
    assert archived.locator('iframe').count() == 0
    host = box.locator('[data-plot-id="am2_39_circulation.html"]')
    host.locator('.atlas-plot-toggle').click()
    frame = host.frame_locator('iframe')
    plot = frame.locator('#plot[data-ready=true]')
    plot.wait_for(timeout=60000)
    for orientation in (0,1,0):
        sign = 1-2*orientation
        frame.locator('select, input[type=range]').evaluate("""(el,v)=>{el.value=String(v);el.dispatchEvent(new Event(el.tagName==='SELECT'?'change':'input',{bubbles:true}));}""",orientation)
        wait_for_plot(host)
        assert f'całka = {sign*2*math.pi:.5f}' in plot.evaluate("el => el.layout.title.text")
        frame.locator('#plot .gtitle').wait_for(timeout=15000)
        check = plot.evaluate("""(el,sign)=>{
            const d=el.data[2],p=el.data[3];let error=0;
            for(let k=0;k<d.x.length;k+=7){
                const x=d.x[k],y=d.y[k];
                error=Math.max(error,Math.abs(d.x[k+1]-x+sign*.32*y),Math.abs(d.y[k+1]-y-sign*.32*x),
                    Math.abs(p.x[k+1]-p.x[k]+.23*y),Math.abs(p.y[k+1]-p.y[k]-.23*x));
            }
            return error;
        }""",sign)
        assert check<1e-12, check
    host.locator('.atlas-plot-toggle').click()
    host = box.locator('[data-plot-id="am2_39_flux.html"]')
    host.locator('.atlas-plot-toggle').click()
    frame = host.frame_locator('iframe')
    plot = frame.locator('#plot[data-ready=true]')
    plot.wait_for(timeout=60000)
    controls = frame.locator('select, input[type=range]')
    assert controls.count()==2
    for angle,orientation in ((0,0),(45,0),(90,0),(90,1),(180,1)):
        sign=1-2*orientation
        for k,value in enumerate((angle,orientation)):
            controls.nth(k).evaluate("""(el,v)=>{el.value=String(v);el.dispatchEvent(new Event(el.tagName==='SELECT'?'change':'input',{bubbles:true}));}""",value)
        a=math.radians(angle)
        expected=sign*(math.cos(a)-math.sin(a))
        if abs(expected)<1e-12: expected=0
        wait_for_plot(host)
        assert f'Strumień = {expected:.5f}' in plot.evaluate("el => el.layout.title.text")
        frame.locator('#plot .gtitle').wait_for(timeout=15000)
        check=plot.evaluate("""(el,params)=>{
            const [angle,sign]=params,a=angle*Math.PI/180,d=el.data[0],n=el.data[2];let error=0;
            for(let i=0;i<d.z.length;i++)for(let j=0;j<d.z[i].length;j++){
                const x=Array.isArray(d.x[i])?d.x[i][j]:d.x[j],y=Array.isArray(d.y[i])?d.y[i][j]:d.y[i];
                error=Math.max(error,Math.abs(d.surfacecolor[i][j]-sign*(Math.cos(a)-2*x*Math.sin(a))/Math.hypot(1,2*x,2*y)));
            }
            for(let i=0;i<n.u.length;i++)error=Math.max(error,Math.abs(Math.hypot(n.u[i],n.v[i],n.w[i])-1),Math.max(0,-sign*n.w[i]));
            return error;
        }""",[angle,sign])
        assert check<1e-12, check
    host.locator('.atlas-plot-toggle').click()
    # ALG 13: orthogonal decomposition and endpoint degeneracies.
    source = (ROOT.parent / 'chapters/pl/linear_algebra/13-ortogonalnosc-i-rzuty.tex').read_text(encoding='utf-8')
    page.evaluate("latex => renderSimplified(latex, 'LA-13')", source)
    host = box.locator('[data-plot-id="alg_13_projection.html"]')
    assert host.count()==1
    host.locator('.atlas-plot-toggle').click()
    frame = host.frame_locator('iframe')
    plot = frame.locator('#plot[data-ready=true]')
    plot.wait_for(timeout=60000)
    controls = frame.locator('select, input[type=range]')
    assert controls.count()==2
    for azimuth,elevation in ((35,40),(0,0),(90,90),(180,-90),(270,-45)):
        for k,value in enumerate((azimuth,elevation)):
            controls.nth(k).evaluate("(el,v)=>{el.value=String(v);el.dispatchEvent(new Event(el.tagName==='SELECT'?'change':'input',{bubbles:true}));}",value)
        a,b=math.radians(azimuth),math.radians(elevation)
        frame.locator('#plot .gtitle').filter(has_text=f'‖P_W v‖ = {abs(math.cos(b)):.3f} | ‖v − P_W v‖ = {abs(math.sin(b)):.3f}').wait_for(timeout=15000)
        expected=[math.cos(b)*math.cos(a),math.cos(b)*math.sin(a),math.sin(b)]
        wait_for_plot(host)
        check=plot.evaluate("""(el,v)=>{
            const d=el.data, end=t=>[t.x[1],t.y[1],t.z[1]],p=end(d[3]),w=end(d[1]),r=end(d[5]);
            return Math.max(...w.map((x,i)=>Math.abs(x-v[i])),Math.abs(p[2]),Math.abs(p[0]-w[0]),Math.abs(p[1]-w[1]),...r.map((x,i)=>Math.abs(x-w[i])),Math.abs(Math.hypot(...w)-1),Math.abs(Math.hypot(...p)**2+w[2]**2-1),Number(d[4].visible!==(Math.hypot(v[0],v[1])>1e-12)),Number(d[6].visible!==(Math.abs(v[2])>1e-12)));
        }""",expected)
        assert check<1e-10,(azimuth,elevation,check)
    host.locator('.atlas-plot-toggle').click()
    # ALG 13: Gram-Schmidt, including both dependent input directions.
    host = box.locator('[data-plot-id="alg_13_gram_schmidt.html"]')
    assert host.count()==1
    host.locator('.atlas-plot-toggle').click()
    frame = host.frame_locator('iframe')
    plot = frame.locator('#plot[data-ready=true]')
    plot.wait_for(timeout=60000)
    controls = frame.locator('select, input[type=range]')
    assert controls.count()==2
    for azimuth,elevation in ((45,30),(0,0),(180,0),(90,0),(270,-45)):
        for k,value in enumerate((azimuth,elevation)):
            controls.nth(k).evaluate("(el,v)=>{el.value=String(v);el.dispatchEvent(new Event(el.tagName==='SELECT'?'change':'input',{bubbles:true}));}",value)
        a,b=math.radians(azimuth),math.radians(elevation)
        expected=[math.cos(b)*math.cos(a),math.cos(b)*math.sin(a),math.sin(b)]
        n=math.hypot(expected[1],expected[2])
        title='zależność liniowa' if n<1e-12 else f'‖u₂‖ = {n:.3f}'
        frame.locator('#plot .gtitle').filter(has_text=title).wait_for(timeout=15000)
        wait_for_plot(host)
        error=plot.evaluate("""(el,v)=>{
            const d=el.data,end=t=>[t.x[1],t.y[1],t.z[1]],w=end(d[2]),p=end(d[4]),u=end(d[8]),e=end(d[10]),n=Math.hypot(v[1],v[2]),active=n>1e-12;
            return Math.max(...w.map((x,i)=>Math.abs(x-v[i])),...w.map((x,i)=>Math.abs(x-p[i]-u[i])),Math.abs(u[0]),Math.abs(Math.hypot(...u)-n),Math.abs(Math.hypot(...e)-(active?1:0)),...u.map((x,i)=>Math.abs(x-n*e[i])),Number(d[10].visible!==active),Number(d[11].visible!==active));
        }""",expected)
        assert error<1e-10,(azimuth,elevation,error)
    host.locator('.atlas-plot-toggle').click()

    # ALG 14: eigenvectors and matrix action.
    source = (ROOT.parent / 'chapters/pl/linear_algebra/14-wartosci-wlasne-diagonalizacja-i-twierdzenie-spektralne.tex').read_text(encoding='utf-8')
    page.evaluate("latex => renderSimplified(latex, 'LA-14')", source)
    host = box.locator('[data-plot-id="alg_14_eigenvectors.html"]')
    assert host.count()==1
    host.locator('.atlas-plot-toggle').click()
    frame = host.frame_locator('iframe')
    plot = frame.locator('#plot[data-ready=true]')
    plot.wait_for(timeout=60000)
    controls = frame.locator('select, input[type=range]')
    assert controls.count()==2
    for t,angle in ((0,0),(0,90),(1,35),(-2,135),(2,270)):
        for k,value in enumerate((t,angle)):
            controls.nth(k).evaluate("(el,v)=>{el.value=String(v);el.dispatchEvent(new Event(el.tagName==='SELECT'?'change':'input',{bubbles:true}));}",value)
        a=math.radians(angle)
        frame.locator('#plot .gtitle').filter(has_text=f'λ₁ = {1.5+math.hypot(.5,t):.3f}').wait_for(timeout=15000)
        wait_for_plot(host)
        error=plot.evaluate("""(el,p)=>{
            const [t,x,y]=p,d=el.data;
            const trace=name=>{const tr=d.find(tr=>tr.name===name);if(!tr)throw new Error('Missing eigenvector trace: '+name);return tr;};
            const end=tr=>[tr.x[1],tr.y[1]];
            const v=end(trace('v')),w=end(trace('Av')),e=end(trace('Kierunek własny 1')).map(z=>z/4),f=end(trace('Kierunek własny 2')).map(z=>z/4);
            const circle=trace('Okrąg jednostkowy'),image=trace('Obraz okręgu przez A');
            if(circle.x.length!==image.x.length||circle.y.length!==image.y.length||circle.x.length<3)throw new Error('Missing sampled image of unit circle');
            const imageError=Math.max(...circle.x.map((cx,i)=>Math.hypot(image.x[i]-2*cx-t*circle.y[i],image.y[i]-t*cx-circle.y[i])));
            const residual=(v,l)=>Math.hypot(2*v[0]+t*v[1]-l*v[0],t*v[0]+v[1]-l*v[1]);
            return Math.max(Math.hypot(v[0]-x,v[1]-y),Math.hypot(w[0]-2*x-t*y,w[1]-t*x-y),Math.abs(e[0]*f[0]+e[1]*f[1]),Math.abs(Math.hypot(...e)-1),Math.abs(Math.hypot(...f)-1),residual(e,1.5+Math.hypot(.5,t)),residual(f,1.5-Math.hypot(.5,t)),imageError);
        }""",[t,math.cos(a),math.sin(a)])
        assert error<1e-10,(t,angle,error)
    host.locator('.atlas-plot-toggle').click()

    # ALG 15: staged SVD and QR, including rank-one cases.
    source = (ROOT.parent / 'chapters/pl/linear_algebra/15-rozklady-macierzy.tex').read_text(encoding='utf-8')
    page.evaluate("latex => renderSimplified(latex, 'LA-15')", source)
    for identifier,cases in (
        ('svd',[(35,25,1,0),(35,25,1,1),(35,25,0,2),(35,25,2,3),(-45,60,.5,3)]),
        ('qr',[(30,1,1),(0,-2,0),(90,0,2),(-45,-1,.5)]),
    ):
        host = box.locator(f'[data-plot-id="alg_15_{identifier}.html"]')
        assert host.count()==1
        host.locator('.atlas-plot-toggle').click()
        frame = host.frame_locator('iframe')
        plot = frame.locator('#plot[data-ready=true]')
        plot.wait_for(timeout=60000)
        controls = frame.locator('select, input[type=range]')
        assert controls.count()==len(cases[0])
        for values in cases:
            for k,value in enumerate(values):
                controls.nth(k).evaluate("(el,v)=>{el.value=String(v);el.dispatchEvent(new Event(el.tagName==='SELECT'?'change':'input',{bubbles:true}));}",value)
            wait_for_plot(host)
            error=plot.evaluate("""(el,p)=>{
                const [id,...v]=p,d=el.data,end=t=>[t.x[1],t.y[1]],norm=Math.hypot;
                if(id==='svd'){
                    const [a,b,s,k]=v,rot=(x,y,t)=>[x*Math.cos(t)-y*Math.sin(t),x*Math.sin(t)+y*Math.cos(t)];
                    const transform=(x,y)=>{if(k>=1)[x,y]=rot(x,y,-b*Math.PI/180);if(k>=2){x*=2;y*=s;}if(k>=3)[x,y]=rot(x,y,a*Math.PI/180);return [x,y];};
                    return Math.max(...d[0].x.map((x,i)=>{const w=transform(x,d[0].y[i]);return norm(w[0]-d[1].x[i],w[1]-d[1].y[i]);}),Math.abs(norm(...end(d[2]))-(k>=2?2:1)),Math.abs(norm(...end(d[3]))-(k>=2?s:1)));
                }
                const [a,b,c]=v,q=end(d[2]),w=end(d[3]),x=end(d[0]),y=end(d[1]),angle=a*Math.PI/180;
                return Math.max(norm(q[0]-Math.cos(angle),q[1]-Math.sin(angle)),Math.abs(q[0]*w[0]+q[1]*w[1]),Math.abs(norm(...q)-1),Math.abs(norm(...w)-1),norm(x[0]-1.5*q[0],x[1]-1.5*q[1]),norm(y[0]-b*q[0]-c*w[0],y[1]-b*q[1]-c*w[1]),Number(d[5].visible!==(c>0)));
            }""",[identifier,*values])
            assert error<1e-10,(identifier,values,error)
        host.locator('.atlas-plot-toggle').click()

    # ALG 17: Jordan shear, powers and eigenspace dimension.
    source = (ROOT.parent / 'chapters/pl/linear_algebra/20-postac-jordana.tex').read_text(encoding='utf-8')
    # The historical figure filename is not a chapter ID. Reject the old
    # chapter and geometry namespace before checking the actual LA owner.
    for wrong_owner in ('LA-17', 'ALG-17', 'ALG-20'):
        page.evaluate("([latex, owner]) => renderSimplified(latex, owner)", [source, wrong_owner])
        assert box.locator('[data-plot-id="alg_17_jordan.html"]').count() == 0
    page.evaluate("latex => renderSimplified(latex, 'LA-20')", source)
    host = box.locator('[data-plot-id="alg_17_jordan.html"]')
    assert host.count()==1
    host.locator('.atlas-plot-toggle').click()
    frame = host.frame_locator('iframe')
    plot = frame.locator('#plot[data-ready=true]')
    plot.wait_for(timeout=60000)
    controls = frame.locator('select, input[type=range]')
    assert controls.count()==2
    for t,n in ((1,2),(0,5),(1,0),(-1,5),(.5,3)):
        for k,value in enumerate((t,n)):
            controls.nth(k).evaluate("(el,v)=>{el.value=String(v);el.dispatchEvent(new Event(el.tagName==='SELECT'?'change':'input',{bubbles:true}));}",value)
        frame.locator('#plot .gtitle').filter(has_text=f'dim ker(A − I) = {2 if t==0 else 1}').wait_for(timeout=15000)
        wait_for_plot(host)
        error=plot.evaluate("""(el,p)=>{
            const [t,n]=p,d=el.data,k=t*n;
            return Math.max(...d[0].x.map((x,i)=>Math.abs(d[1].x[i]-x-k*d[0].y[i])),...d[0].y.map((y,i)=>Math.abs(d[1].y[i]-y)),Math.abs(d[4].x[1]-k),Math.abs(d[4].y[1]-1),Number(d[2].visible!==(t!==0)));
        }""",[t,n])
        assert error<1e-10,(t,n,error)
    host.locator('.atlas-plot-toggle').click()

    # ALG 22: orthonormal frames and antipodal normals.
    source = (ROOT.parent / 'chapters/pl/linear_algebra/25-grassmanniany.tex').read_text(encoding='utf-8')
    for wrong_owner in ('LA-22', 'ALG-22', 'ALG-25'):
        page.evaluate("([latex, owner]) => renderSimplified(latex, owner)", [source, wrong_owner])
        assert box.locator('[data-plot-id="alg_22_grassmann.html"]').count() == 0
    page.evaluate("latex => renderSimplified(latex, 'LA-25')", source)
    host = box.locator('[data-plot-id="alg_22_grassmann.html"]')
    assert host.count()==1
    host.locator('.atlas-plot-toggle').click()
    frame = host.frame_locator('iframe')
    plot = frame.locator('#plot[data-ready=true]')
    plot.wait_for(timeout=60000)
    # Opaque sandbox frames outside the viewport may have animation frames
    # throttled. Exercise the visible controls as a reader would.
    host.locator('iframe').scroll_into_view_if_needed()
    controls = frame.locator('select, input[type=range]')
    assert controls.count()==3
    for azimuth,polar,basis in ((35,45,0),(35,45,90),(215,135,0),(0,0,45),(90,180,180)):
        for k,value in enumerate((azimuth,polar,basis)):
            controls.nth(k).evaluate("(el,v)=>{el.value=String(v);el.dispatchEvent(new Event(el.tagName==='SELECT'?'change':'input',{bubbles:true}));}",value)
        wait_for_plot(host)
        error=plot.evaluate("""(el,angles)=>{
            const [a,b,g]=angles.map(x=>x*Math.PI/180),d=el.data,end=t=>[t.x[1],t.y[1],t.z[1]],u=end(d[1]),v=end(d[3]),n=end(d[5]),m=end(d[7]),dot=(x,y)=>x.reduce((s,z,i)=>s+z*y[i],0);
            const expected=[Math.sin(b)*Math.cos(a),Math.sin(b)*Math.sin(a),Math.cos(b)],p=[Math.cos(b)*Math.cos(a),Math.cos(b)*Math.sin(a),-Math.sin(b)],q=[-Math.sin(a),Math.cos(a),0];
            const errors=[...n.map((x,i)=>Math.abs(x-expected[i])),...m.map((x,i)=>Math.abs(x+n[i])),...u.map((x,i)=>Math.abs(x-p[i]*Math.cos(g)-q[i]*Math.sin(g))),Math.abs(dot(u,v)),Math.abs(dot(u,n)),Math.abs(dot(v,n)),...([u,v,n].map(x=>Math.abs(dot(x,x)-1)))];
            for(let i=0;i<2;i++)for(let j=0;j<2;j++){const w=[d[0].x[i][j],d[0].y[i][j],d[0].z[i][j]];errors.push(Math.abs(dot(w,n)),...w.map((x,k)=>Math.abs(x-(2*j-1)*p[k]-(2*i-1)*q[k])));}
            return Math.max(...errors);
        }""",[azimuth,polar,basis])
        assert error<1e-10,(azimuth,polar,basis,error)
    host.locator('.atlas-plot-toggle').click()

    # AT 04: homotopy relative to endpoints and circle covering.
    source = (ROOT.parent / 'chapters/pl/algebraic_topology/04-homotopia-nakrycia-i-komorkowe-modele-przestrzeni.tex').read_text(encoding='utf-8')
    page.evaluate("latex => renderSimplified(latex, 'TOP-04')", source)
    for identifier,cases in (
        ('homotopy',[(0,.5),(.5,.3),(1,.5),(.25,0),(.75,1)]),
        ('covering',[(0,),(.25,),(-.5,),(1,),(2,),(-2,)]),
    ):
        host = box.locator(f'[data-plot-id="at_04_{identifier}.html"]')
        assert host.count()==1
        host.locator('.atlas-plot-toggle').click()
        frame = host.frame_locator('iframe')
        plot = frame.locator('#plot[data-ready=true]')
        plot.wait_for(timeout=60000)
        controls = frame.locator('select, input[type=range]')
        assert controls.count()==len(cases[0])
        for values in cases:
            for k,value in enumerate(values):
                controls.nth(k).evaluate("(el,v)=>{el.value=String(v);el.dispatchEvent(new Event(el.tagName==='SELECT'?'change':'input',{bubbles:true}));}",value)
            wait_for_plot(host)
            error=plot.evaluate("""(el,p)=>{
                const [id,s,t]=p,d=el.data;
                if(id==='homotopy'){
                    return Math.max(...d[2].x.map((x,i)=>Math.abs(d[2].y[i]-(1-2*s)*Math.sin(Math.PI*x))),Math.abs(d[2].y[0]),Math.abs(d[2].y.at(-1)),Math.abs(d[4].x[1]-t),Math.abs(d[4].y[1]-(1-2*s)*Math.sin(Math.PI*t)));
                }
                return Math.max(Math.abs(d[3].x[0]-s),Math.abs(d[4].x[0]-Math.cos(2*Math.PI*s)),Math.abs(d[4].y[0]-1.5-Math.sin(2*Math.PI*s)));
            }""",[identifier,*values])
            assert error<1e-10,(identifier,values,error)
        host.locator('.atlas-plot-toggle').click()

    # AT 05: adding an edge creates a cycle; filling kills its class.
    source = (ROOT.parent / 'chapters/pl/algebraic_topology/05-homologia-przestrzeni.tex').read_text(encoding='utf-8')
    page.evaluate("latex => renderSimplified(latex, 'TOP-05')", source)
    host = box.locator('[data-plot-id="at_05_homology.html"]')
    assert host.count()==1
    host.locator('.atlas-plot-toggle').click()
    frame = host.frame_locator('iframe')
    plot = frame.locator('#plot[data-ready=true]')
    plot.wait_for(timeout=60000)
    controls = frame.locator('select, input[type=range]')
    assert controls.count()==1
    for stage in (0,1,2,1,0):
        # Synchronize with the visible iframe, as for the other AT figures.
        # The path and filled complex have identical Betti numbers, so wait
        # for the complete stage title, then retain the independent trace check.
        controls.first.scroll_into_view_if_needed()
        controls.first.evaluate("(el,v)=>{el.value=String(v);el.dispatchEvent(new Event(el.tagName==='SELECT'?'change':'input',{bubbles:true}));}",stage)
        wait_for_plot(host)
        frame.locator('#plot .gtitle').filter(has_text=f'β₀=1, β₁={int(stage==1)}, β₂=0').wait_for(timeout=15000)
        assert plot.evaluate("""(el,k)=>{
            const d=el.data;
            return d[0].visible===(k===2)&&d[3].visible===(k>=1)&&d[1].visible!==false&&d[2].visible!==false;
        }""",stage)
    host.locator('.atlas-plot-toggle').click()

    # AT 06: sphere map degree, orientation and poles.
    source = (ROOT.parent / 'chapters/pl/algebraic_topology/06-wyzsze-grupy-homotopii-i-zwiazek-z-homologia.tex').read_text(encoding='utf-8')
    page.evaluate("latex => renderSimplified(latex, 'TOP-06')", source)
    host = box.locator('[data-plot-id="at_06_degree.html"]')
    assert host.count()==1
    host.locator('.atlas-plot-toggle').click()
    frame = host.frame_locator('iframe')
    plot = frame.locator('#plot[data-ready=true]')
    plot.wait_for(timeout=60000)
    controls = frame.locator('select, input[type=range]')
    assert controls.count()==3
    for values in ((2,60,90),(-3,45,120),(0,90,180),(1,0,45),(-1,180,360)):
        for i,value in enumerate(values):
            controls.nth(i).evaluate("(el,v)=>{el.value=String(v);el.dispatchEvent(new Event(el.tagName==='SELECT'?'change':'input',{bubbles:true}));}",value)
        wait_for_plot(host)
        error=plot.evaluate("""(el,p)=>{
            const [k,theta,phi]=p,d=el.data,t=theta*Math.PI/180,a=phi*Math.PI/180;
            const expected=(b,c)=>[c+Math.sin(t)*Math.cos(b),Math.sin(t)*Math.sin(b),Math.cos(t)];
            const errors=[];
            for(const [j,b,c] of [[6,a,-1.35],[7,k*a,1.35]]){
                const w=expected(b,c);
                for(const [i,key] of ['x','y','z'].entries())errors.push(Math.abs(d[j][key][0]-w[i]));
            }
            return Math.max(...errors);
        }""",list(values))
        assert error<1e-10,(values,error)
        frame.locator('#plot .gtitle').filter(has_text=f'stopień fₖ = {values[0]}').wait_for(timeout=15000)
    host.locator('.atlas-plot-toggle').click()

    # AT 07: stereographic Hopf fibers and inverse projection.
    source = (ROOT.parent / 'chapters/pl/algebraic_topology/07-fibracje-i-dlugi-ciag-homotopii.tex').read_text(encoding='utf-8')
    page.evaluate("latex => renderSimplified(latex, 'TOP-07')", source)
    host = box.locator('[data-plot-id="at_07_hopf.html"]')
    assert host.count()==1
    host.locator('.atlas-plot-toggle').click()
    frame = host.frame_locator('iframe')
    plot = frame.locator('#plot[data-ready=true]')
    plot.wait_for(timeout=60000)
    controls = frame.locator('select, input[type=range]')
    assert controls.count()==3
    for values in ((0,5,0),(-60,2,7),(60,8,3),(30,4,2)):
        for i,value in enumerate(values):
            controls.nth(i).evaluate("(el,v)=>{el.value=String(v);el.dispatchEvent(new Event(el.tagName==='SELECT'?'change':'input',{bubbles:true}));}",value)
        wait_for_plot(host)
        assert plot.evaluate("""(el,p)=>{
            const [lat,n,index]=p,d=el.data,theta=(90-lat)*Math.PI/180;
            if(d.length!==n+1)return false;
            for(let j=0;j<n;j++){
                const f=d[j+1],phi=2*Math.PI*j/n;
                if(f.line.width!==(j===index%n?9:4))return false;
                for(const key of ['x','y','z']){
                    if(!f[key].every(Number.isFinite)||Math.abs(f[key][0]-f[key].at(-1))>1e-10)return false;
                }
                for(let i=0;i<f.x.length;i++){
                    const x=f.x[i],y=f.y[i],z=f.z[i],r=x*x+y*y+z*z;
                    const a=2*x/(1+r),b=2*y/(1+r),c=2*z/(1+r),e=(r-1)/(1+r);
                    if(Math.abs(2*(a*c+b*e)-Math.sin(theta)*Math.cos(phi))>1e-10||
                       Math.abs(2*(b*c-a*e)-Math.sin(theta)*Math.sin(phi))>1e-10||
                       Math.abs(a*a+b*b-c*c-e*e-Math.cos(theta))>1e-10)return false;
                }
            }
            return true;
        }""",list(values)),values
    host.locator('.atlas-plot-toggle').click()

    # AT 08: ordered simplex values and fundamental chain evaluation.
    source = (ROOT.parent / 'chapters/pl/algebraic_topology/08-kohomologia-singularna-i-iloczyn-kubkowy.tex').read_text(encoding='utf-8')
    page.evaluate("latex => renderSimplified(latex, 'TOP-08')", source)
    host = box.locator('[data-plot-id="at_08_cup.html"]')
    assert host.count()==1
    host.locator('.atlas-plot-toggle').click()
    frame = host.frame_locator('iframe')
    plot = frame.locator('#plot[data-ready=true]')
    plot.wait_for(timeout=60000)
    controls = frame.locator('select, input[type=range]')
    assert controls.count()==1
    for stage,u,v in ((0,1,0),(1,0,1),(2,0,0),(3,0,0),(0,1,0)):
        controls.first.evaluate("(el,v)=>{el.value=String(v);el.dispatchEvent(new Event(el.tagName==='SELECT'?'change':'input',{bubbles:true}));}",stage)
        name = ('α ∪ β','β ∪ α','α ∪ α','β ∪ β')[stage]
        frame.locator('#plot .gtitle').filter(has_text=f'{name} | wartość na klasie fundamentalnej: {u-v}').wait_for(timeout=15000)
        assert plot.evaluate("(el,p)=>el.data[5].text.map(Number).every((v,i)=>v===p[i])",[u,v])
    host.locator('.atlas-plot-toggle').click()

    # AT 09: periods and winding numbers on the torus.
    source = (ROOT.parent / 'chapters/pl/algebraic_topology/09-formy-rozniczkowe-orientacja-i-kohomologia-de-rhama.tex').read_text(encoding='utf-8')
    page.evaluate("latex => renderSimplified(latex, 'TOP-09')", source)
    host = box.locator('[data-plot-id="at_09_periods.html"]')
    assert host.count()==1
    host.locator('.atlas-plot-toggle').click()
    frame = host.frame_locator('iframe')
    plot = frame.locator('#plot[data-ready=true]')
    plot.wait_for(timeout=60000)
    controls = frame.locator('select, input[type=range]')
    assert controls.count()==4
    for values in ((1,1,2,1),(-2,.5,-3,2),(1,-1,2,2),(0,0,1,-1),(2,2,0,0)):
        for i,value in enumerate(values):
            controls.nth(i).evaluate("(el,v)=>{el.value=String(v);el.dispatchEvent(new Event(el.tagName==='SELECT'?'change':'input',{bubbles:true}));}",value)
        wait_for_plot(host)
        assert plot.evaluate("""(el,p)=>{
            const [a,b,m,n]=p,f=el.data[3];
            if(!el.layout.title.text.endsWith((2*Math.PI*(a*m+b*n)).toFixed(2)))return false;
            return f.x.every((x,i)=>{
                const t=2*Math.PI*i/(f.x.length-1),r=2+.7*Math.cos(n*t);
                return Math.max(Math.abs(x-r*Math.cos(m*t)),Math.abs(f.y[i]-r*Math.sin(m*t)),Math.abs(f.z[i]-.7*Math.sin(n*t)))<1e-10;
            });
        }""",list(values)),values
    host.locator('.atlas-plot-toggle').click()

    # AT 11: signed intersections, including repeated traversals.
    source = (ROOT.parent / 'chapters/pl/algebraic_topology/11-przeciecia-dualnosc-i-klasy-charakterystyczne.tex').read_text(encoding='utf-8')
    page.evaluate("latex => renderSimplified(latex, 'TOP-11')", source)
    host = box.locator('[data-plot-id="at_11_intersection.html"]')
    assert host.count()==1
    host.locator('.atlas-plot-toggle').click()
    frame = host.frame_locator('iframe')
    plot = frame.locator('#plot[data-ready=true]')
    plot.wait_for(timeout=60000)
    controls = frame.locator('select, input[type=range]')
    assert controls.count()==2
    for p,q in ((1,2),(-2,-3),(0,3),(3,0),(0,0),(2,2),(1,-1)):
        for i,value in enumerate((p,q)):
            controls.nth(i).evaluate("(el,v)=>{el.value=String(v);el.dispatchEvent(new Event(el.tagName==='SELECT'?'change':'input',{bubbles:true}));}",value)
        wait_for_plot(host)
        assert plot.evaluate("""(el,params)=>{
            const [p,q]=params,d=el.data,f=d[4];
            if(f.x.length!==Math.abs(q)||!f.y.every(y=>y===.5))return false;
            if(!f.text.every(s=>s===(q>0?'+1':'−1')))return false;
            const expected=[];
            if(q)for(let k=-4;k<=4;k++){
                const t=(k+.5-.23)/q;
                if(t>=0&&t<1){const x=.17+p*t;expected.push(x-Math.floor(x));}
            }
            return f.x.every((x,i)=>Math.abs(x-expected[i])<1e-10)&&el.layout.title.text.endsWith('= '+q);
        }""",[p,q]),(p,q)
    host.locator('.atlas-plot-toggle').click()

    # AT 13: Mobius section gluing and unavoidable zero.
    source = (ROOT.parent / 'chapters/pl/algebraic_topology/13-przestrzenie-klasyfikujace-i-teoria-przeszkod.tex').read_text(encoding='utf-8')
    page.evaluate("latex => renderSimplified(latex, 'TOP-13')", source)
    host = box.locator('[data-plot-id="at_13_mobius.html"]')
    assert host.count()==1
    host.locator('.atlas-plot-toggle').click()
    frame = host.frame_locator('iframe')
    plot = frame.locator('#plot[data-ready=true]')
    plot.wait_for(timeout=60000)
    controls = frame.locator('select, input[type=range]')
    assert controls.count()==2
    for phase,amplitude in ((0,.6),(45,.8),(90,.4),(135,.2),(180,.6),(60,0)):
        for i,value in enumerate((phase,amplitude)):
            controls.nth(i).evaluate("(el,v)=>{el.value=String(v);el.dispatchEvent(new Event(el.tagName==='SELECT'?'change':'input',{bubbles:true}));}",value)
        wait_for_plot(host)
        assert plot.evaluate("""(el,p)=>{
            const [phase,A]=p,a=phase*Math.PI/180,f=el.data[2],z=el.data[3];
            const close=(x,y)=>Math.abs(x-y)<1e-9;
            if(!f.x.every((x,i)=>{
                const t=2*Math.PI*i/(f.x.length-1),v=A*Math.cos(t/2-a),r=2+v*Math.cos(t/2);
                return close(x,r*Math.cos(t))&&close(f.y[i],r*Math.sin(t))&&close(f.z[i],v*Math.sin(t/2));
            }))return false;
            const n=f.x.length-1;
            if(!close(f.x[0],f.x[n])||!close(f.y[0],f.y[n])||!close(f.z[0],f.z[n]))return false;
            if(A===0)return z.x.length===0&&el.layout.title.text.includes('identycznie');
            const t=((2*a+Math.PI)%(2*Math.PI)+2*Math.PI)%(2*Math.PI);
            return z.x.length===1&&close(z.x[0],2*Math.cos(t))&&close(z.y[0],2*Math.sin(t))&&close(z.z[0],0)&&close(Math.cos(t/2-a),0);
        }""",[phase,amplitude]),(phase,amplitude)
    host.locator('.atlas-plot-toggle').click()

    # AT 18: collapse map on a framed normal disk.
    source = (ROOT.parent / 'chapters/pl/algebraic_topology/18-konstrukcja-pontriagina-thoma-i-podstawy-teorii-kobordyzmow.tex').read_text(encoding='utf-8')
    page.evaluate("latex => renderSimplified(latex, 'TOP-18')", source)
    host = box.locator('[data-plot-id="at_17_pontryagin_thom.html"]')
    assert host.count()==1
    host.locator('.atlas-plot-toggle').click()
    frame = host.frame_locator('iframe')
    plot = frame.locator('#plot[data-ready=true]')
    plot.wait_for(timeout=60000)
    controls = frame.locator('select, input[type=range]')
    assert controls.count()==4
    for values in ((.6,45,.5,30),(.2,0,0,90),(.9,180,1,270),(.5,270,1.5,180),(.7,360,.25,360)):
        for i,value in enumerate(values):
            controls.nth(i).evaluate("(el,v)=>{el.value=String(v);el.dispatchEvent(new Event(el.tagName==='SELECT'?'change':'input',{bubbles:true}));}",value)
        wait_for_plot(host)
        assert plot.evaluate("""(el,p)=>{
            const [rho,theta,r,phi]=p,t=theta*Math.PI/180,b=phi*Math.PI/180,a=Math.PI*Math.min(r,1);
            const d=el.data,x=d[3],y=d[6],u=2+rho*r*Math.cos(b);
            const near=(v,w)=>Math.abs(v-w)<1e-9;
            return near(x.x[0],u*Math.cos(t))&&near(x.y[0],u*Math.sin(t))&&near(x.z[0],rho*r*Math.sin(b))
                &&near(y.x[0],Math.sin(a)*Math.cos(b))&&near(y.y[0],Math.sin(a)*Math.sin(b))&&near(y.z[0],Math.cos(a))
                &&near(y.x[0]**2+y.y[0]**2+y.z[0]**2,1);
        }""",list(values)),values
    host.locator('.atlas-plot-toggle').click()

    # AT 19: Morse sublevels and critical heights.
    source = (ROOT.parent / 'chapters/pl/algebraic_topology/19-homologia-morse-a-od-punktow-krytycznych-do-homologii-singular.tex').read_text(encoding='utf-8')
    page.evaluate("latex => renderSimplified(latex, 'TOP-19')", source)
    host = box.locator('[data-plot-id="at_18_morse.html"]')
    assert host.count()==1
    host.locator('.atlas-plot-toggle').click()
    frame = host.frame_locator('iframe')
    plot = frame.locator('#plot[data-ready=true]')
    plot.wait_for(timeout=60000)
    controls = frame.locator('select, input[type=range]')
    assert controls.count()==1
    for h in (-3,-2.7,-2,-1.3,0,1.3,2,2.7,3):
        controls.nth(0).evaluate("(el,v)=>{el.value=String(v);el.dispatchEvent(new Event(el.tagName==='SELECT'?'change':'input',{bubbles:true}));}",h)
        wait_for_plot(host)
        assert plot.evaluate("""(el,h)=>{
            const [g,s,c,d,k]=el.data;
            if(!g.x.every((row,i)=>row.every((x,j)=>x<=h?s.x[i][j]===x:s.x[i][j]===null)))return false;
            for(const f of [c,d])for(let i=0;i<f.x.length;i++){
                if(f.x[i]===null)continue;
                if(Math.abs(f.x[i]-h)>1e-8)return false;
                if(Math.abs((Math.hypot(f.x[i],f.y[i])-2)**2+f.z[i]**2-.49)>1e-8)return false;
            }
            return k.x.length===4&&el.layout.title.text.includes(h.toFixed(1));
        }""",h),h
    host.locator('.atlas-plot-toggle').click()

    # AT 20: normalized displacement and signed winding.
    source = (ROOT.parent / 'chapters/pl/algebraic_topology/20-stopien-indeks-punktu-stalego-i-twierdzenie-lefschetza.tex').read_text(encoding='utf-8')
    page.evaluate("latex => renderSimplified(latex, 'TOP-20')", source)
    host = box.locator('[data-plot-id="at_19_fixed_index.html"]')
    assert host.count()==1
    host.locator('.atlas-plot-toggle').click()
    frame = host.frame_locator('iframe')
    plot = frame.locator('#plot[data-ready=true]')
    plot.wait_for(timeout=60000)
    controls = frame.locator('select, input[type=range]')
    assert controls.count()==2
    for k,phase in ((-3,45),(-1,180),(0,90),(1,0),(2,270),(3,360)):
        for i,value in enumerate((k,phase)):
            controls.nth(i).evaluate("(el,v)=>{el.value=String(v);el.dispatchEvent(new Event(el.tagName==='SELECT'?'change':'input',{bubbles:true}));}",value)
        wait_for_plot(host)
        assert plot.evaluate("""(el,p)=>{
            const [k,phase]=p,f=el.data[4],a=phase*Math.PI/180;
            let winding=0;
            for(let i=0;i<f.x.length;i++){
                const t=2*Math.PI*i/(f.x.length-1);
                if(Math.hypot(f.x[i]-Math.cos(k*t+a),f.y[i]-Math.sin(k*t+a))>1e-9)return false;
                if(i)winding+=Math.atan2(f.x[i-1]*f.y[i]-f.y[i-1]*f.x[i],f.x[i-1]*f.x[i]+f.y[i-1]*f.y[i]);
            }
            return Math.abs(winding/(2*Math.PI)-k)<1e-9&&el.layout.title.text.endsWith('= '+k);
        }""",[k,phase]),(k,phase)
    host.locator('.atlas-plot-toggle').click()

    # AT 21: negative gradient flow on the embedded torus.
    source = (ROOT.parent / 'chapters/pl/algebraic_topology/21-zwartosc-i-sklejanie-trajektorii-morse-a-podstawy-analityczne.tex').read_text(encoding='utf-8')
    page.evaluate("latex => renderSimplified(latex, 'TOP-21')", source)
    host = box.locator('[data-plot-id="at_20_morse_flow.html"]')
    assert host.count()==1
    host.locator('.atlas-plot-toggle').click()
    frame = host.frame_locator('iframe')
    plot = frame.locator('#plot[data-ready=true]')
    plot.wait_for(timeout=60000)
    controls = frame.locator('select, input[type=range]')
    assert controls.count()==3
    for u,v,t in ((45,60,0),(45,60,8),(180,0,20),(270,300,12)):
        for i,value in enumerate((u,v,t)):
            controls.nth(i).evaluate("(el,v)=>{el.value=String(v);el.dispatchEvent(new Event(el.tagName==='SELECT'?'change':'input',{bubbles:true}));}",value)
        wait_for_plot(host)
        assert plot.evaluate("""(el,p)=>{
            const [u,v,t]=p, tr=el.data[6], end=el.data[7];
            const n=tr.x.length;
            if(n!==Math.ceil(t/.025)+1)return false;
            const a=u*Math.PI/180,b=v*Math.PI/180,r=2+.7*Math.cos(b);
            if(Math.hypot(tr.x[0]-r*Math.cos(a),tr.y[0]-r*Math.sin(a),tr.z[0]-.7*Math.sin(b))>1e-8)return false;
            let prev=Infinity;
            for(let i=0;i<n;i++){
                const x=tr.x[i],y=tr.y[i],z=tr.z[i],rho=Math.hypot(x,y);
                if(!Number.isFinite(rho+z)||Math.abs((rho-2)**2+z*z-.49)>1e-8)return false;
                const f=x/rho+(rho-2)/.7;
                if(f>prev+1e-9)return false;
                prev=f;
            }
            return Math.hypot(end.x[0]-tr.x[n-1],end.y[0]-tr.y[n-1],end.z[0]-tr.z[n-1])<1e-9;
        }""",[u,v,t]),(u,v,t)
    host.locator('.atlas-plot-toggle').click()

    # AT 22: annulus field, outward normals and nonisolated zeros.
    source = (ROOT.parent / 'chapters/pl/algebraic_topology/22-indeks-pol-wektorowych-i-twierdzenie-poincarego-hopfa-z-brzegi.tex').read_text(encoding='utf-8')
    page.evaluate("latex => renderSimplified(latex, 'TOP-22')", source)
    host = box.locator('[data-plot-id="at_21_annulus_field.html"]')
    assert host.count()==1
    host.locator('.atlas-plot-toggle').click()
    frame = host.frame_locator('iframe')
    plot = frame.locator('#plot[data-ready=true]')
    plot.wait_for(timeout=60000)
    controls = frame.locator('select, input[type=range]')
    assert controls.count()==1
    for lam in (-1.5,0,1.5):
        controls.nth(0).evaluate("(el,v)=>{el.value=String(v);el.dispatchEvent(new Event(el.tagName==='SELECT'?'change':'input',{bubbles:true}));}",lam)
        title = 'nieizolowane zera' if lam==0 else f'λ = {lam:.2f}: brak zer'
        frame.locator('#plot .gtitle').filter(has_text=title).wait_for(timeout=15000)
        assert plot.evaluate("""(el,lam)=>{
            const d=el.data,f=d[2],n=d[3],z=d[4];
            if(f.x.length!==7*(lam===0?96:120)||n.x.length!==7*16)return false;
            for(let i=0;i<f.x.length;i+=7){
                const x=f.x[i],y=f.y[i],r=Math.hypot(x,y);
                const u=(f.x[i+1]-x)/.22,v=(f.y[i+1]-y)/.22;
                if(Math.abs(u-((r-1.5)*x-lam*y)/r)>1e-8 ||
                   Math.abs(v-((r-1.5)*y+lam*x)/r)>1e-8)return false;
            }
            for(let i=0;i<n.x.length;i+=7){
                const x=n.x[i],y=n.y[i],r=Math.hypot(x,y),s=r<1.5?-1:1;
                if(Math.hypot(n.x[i+1]-x-.25*s*x/r,n.y[i+1]-y-.25*s*y/r)>1e-8)return false;
            }
            return lam===0?z.x.length===241&&z.x.every((x,i)=>Math.abs(Math.hypot(x,z.y[i])-1.5)<1e-8):z.x.length===0;
        }""",lam),lam
    host.locator('.atlas-plot-toggle').click()

    # AT 23: compact support and locally finite boundary.
    source = (ROOT.parent / 'chapters/pl/algebraic_topology/23-kohomologia-z-nosnikami-zwartymi-i-homologia-borel-moore-a.tex').read_text(encoding='utf-8')
    page.evaluate("latex => renderSimplified(latex, 'TOP-23')", source)
    for identifier,values in (('compact_support',[0,.35,1,2]),('borel_moore',[1,3,8])):
        host=box.locator(f'[data-plot-id="at_22_{identifier}.html"]')
        assert host.count()==1
        host.locator('.atlas-plot-toggle').click()
        frame=host.frame_locator('iframe')
        plot=frame.locator('#plot[data-ready=true]')
        plot.wait_for(timeout=60000)
        controls=frame.locator('select, input[type=range]')
        assert controls.count()==1
        for value in values:
            controls.nth(0).evaluate("(el,v)=>{el.value=String(v);el.dispatchEvent(new Event(el.tagName==='SELECT'?'change':'input',{bubbles:true}));}",value)
            title=f'Całka = {1-value:.2f}' if identifier=='compact_support' else f'N = {value};'
            frame.locator('#plot .gtitle').filter(has_text=title).wait_for(timeout=15000)
            assert plot.evaluate("""(el,args)=>{
                const [id,v]=args,d=el.data;
                if(id==='compact_support'){
                    const f=d[0],F=d[1],n=f.x.length;
                    if(n!==601||F.y.length!==n||Math.abs(F.y[0])>1e-10||Math.abs(F.y[n-1]-(1-v))>1e-8)return false;
                    for(let i=1;i<n;i++)if(Math.abs(F.y[i]-F.y[i-1]-.005*(f.y[i]+f.y[i-1]))>1e-10)return false;
                    return d[2].y.every(y=>Math.abs(y-(1-v))<1e-10);
                }
                const [inside,outer,bottom]=d;
                if(inside.x.length!==3*(6*v*v-3*v)||outer.x.length!==7*4*v||bottom.x.length!==7*2*v)return false;
                for(let i=0;i<bottom.x.length;i+=7)
                    if(bottom.y[i]!==0||bottom.y[i+1]!==0||bottom.x[i+1]-bottom.x[i]!==1)return false;
                for(let i=0;i<outer.x.length;i+=7){
                    const x=outer.x[i],y=outer.y[i],u=outer.x[i+1]-x,w=outer.y[i+1]-y;
                    if(!((x===v&&u===0&&w===1)||(x===-v&&u===0&&w===-1)||(y===v&&u===-1&&w===0)))return false;
                }
                return true;
            }""",[identifier,value]),(identifier,value)
        host.locator('.atlas-plot-toggle').click()

    # AT 25: projected cone geometry and perversity.
    source = (ROOT.parent / 'chapters/pl/algebraic_topology/25-homologia-przeciec-snopy-perwersyjne-i-twierdzenie-o-rozkladzi.tex').read_text(encoding='utf-8')
    page.evaluate("latex => renderSimplified(latex, 'TOP-25')", source)
    host=box.locator('[data-plot-id="at_24_cone_perversity.html"]')
    assert host.count()==1
    host.locator('.atlas-plot-toggle').click()
    frame=host.frame_locator('iframe')
    plot=frame.locator('#plot[data-ready=true]')
    plot.wait_for(timeout=60000)
    controls=frame.locator('select, input[type=range]')
    assert controls.count()==1
    geometry=None
    for p in (0,1,0):
        controls.nth(0).evaluate("(el,v)=>{el.value=String(v);el.dispatchEvent(new Event(el.tagName==='SELECT'?'change':'input',{bubbles:true}));}",p)
        frame.locator('#plot .gtitle').filter(has_text=f'p(3) = {p}:').wait_for(timeout=15000)
        assert plot.evaluate("""(el,p)=>{
            const [base,cycle,disk,vertex]=el.data;
            if(disk.colorscale[0][1] !== (p?'#059669':'#dc2626'))return false;
            if(vertex.x[0]!==0||vertex.y[0]!==0||vertex.z[0]!==1)return false;
            return ['x','y','z'].every(k=>disk[k].length===21&&
                disk[k][0].length===81&&cycle[k].length===81&&
                disk[k][0].every(a=>Math.abs(a-(k==='z'?1:0))<1e-10)&&
                disk[k][20].every((a,i)=>Math.abs(a-cycle[k][i])<1e-10));
        }""",p),p
        current=plot.evaluate("el=>el.data.map(d=>[d.x,d.y,d.z])")
        if geometry is None:
            geometry=current
        else:
            assert current==geometry
    host.locator('.atlas-plot-toggle').click()

    # AM II 40: verify the three integral theorems under parameter changes.
    source = (ROOT.parent / 'chapters/pl/mathematical_analysis_ii/40-twierdzenie-stokesa-i-twierdzenia-calkowe.tex').read_text(encoding='utf-8')
    page.evaluate("latex => renderSimplified(latex, 'AM2-40')", source)
    assert box.locator('.atlas-plot-host').count()==4
    listings=box.locator('details.preview-code-details')
    assert listings.count()>=3
    assert listings.locator('pre:visible').count()==0
    first= listings.nth(0)
    second= listings.nth(1)
    first.locator('summary').click()
    assert first.locator('pre').is_visible()
    assert not second.locator('pre').is_visible()
    first.locator('summary').filter(has_text='Zwiń kod').click()
    assert not first.locator('pre').is_visible()
    assert box.locator('.atlas-plot-host').count()==4
    for identifier,cases in (
        ('stokes',[(0,),(45,),(180,),(315,)]),
        ('gauss',[(0,),(.5,),(1,),(1.4,)]),
        ('green',[(0,),(90,),(180,),(270,)]),
    ):
        host=box.locator(f'[data-plot-id="am2_40_{identifier}.html"]')
        host.locator('.atlas-plot-toggle').click()
        frame=host.frame_locator('iframe')
        plot=frame.locator('#plot[data-ready=true]')
        plot.wait_for(timeout=60000)
        controls=frame.locator('select, input[type=range]')
        assert controls.count()==len(cases[0])
        for values in cases:
            for k,value in enumerate(values):
                controls.nth(k).evaluate("""(el,v)=>{el.value=String(v);el.dispatchEvent(new Event(el.tagName==='SELECT'?'change':'input',{bubbles:true}));}""",value)
            expected = math.pi/2*(.5*math.sin(math.radians(values[0]))+math.sqrt(3)/2*math.cos(math.radians(values[0]))) if identifier=='stokes' else (4*math.pi if identifier=='gauss' else 1.5*math.pi*math.cos(math.radians(values[0])))
            if abs(expected)<1e-12: expected=0
            frame.locator('#plot .gtitle').filter(has_text=f'= {expected:.5f}').wait_for(timeout=15000)
            wait_for_plot(host)
            check=plot.evaluate("""(el,args)=>{
                const [id,v]=args,d=el.data;let error=0;
                if(id==='stokes'){
                    const a=v[0]*Math.PI/180,m=d[0],b=d[1],n=d[3],f=d[4];
                    for(let i=0;i<m.z.length;i++)for(let j=0;j<m.z[i].length;j++)
                        error=Math.max(error,Math.abs(Math.hypot(m.x[i][j],m.y[i][j],m.z[i][j])-1));
                    for(let i=0;i<b.x.length;i++)error=Math.max(error,Math.abs(.5*b.x[i]+Math.sqrt(3)/2*b.z[i]-Math.SQRT1_2),Math.abs(Math.hypot(b.x[i],b.y[i],b.z[i])-1));
                    for(let i=0;i<n.x.length;i++)error=Math.max(error,Math.abs(n.u[i]-n.x[i]),Math.abs(n.v[i]-n.y[i]),Math.abs(n.w[i]-n.z[i]),Math.abs(f.u[i]-Math.sin(a)),Math.abs(f.v[i]),Math.abs(f.w[i]-Math.cos(a)));
                }else if(id==='gauss'){
                    const shift=v[0],m=d[0],b=d[1];
                    for(let i=0;i<m.z.length;i++)for(let j=0;j<m.z[i].length;j++)
                        error=Math.max(error,Math.abs(Math.hypot(m.x[i][j],m.y[i][j],m.z[i][j])-1));
                    for(let i=0;i<b.x.length;i++)error=Math.max(error,Math.abs(b.x[i]-shift*b.u[i]),Math.abs(b.y[i]-shift*b.v[i]),Math.abs(b.z[i]-shift*b.w[i]),Math.abs(Math.hypot(b.u[i],b.v[i],b.w[i])-1));
                }else{
                    const a=1.5,b=1,h=v[0]*Math.PI/180,C=Math.cos(h),S=Math.sin(h),m=d[0],t=d[2],f=d[1];
                    for(let i=0;i<f.x.length;i+=7){const x=f.x[i],y=f.y[i];error=Math.max(error,Math.abs(f.x[i+1]-x-.15*(-C*y-S*x)),Math.abs(f.y[i+1]-y-.15*(-S*y+C*x)));}
                    for(let i=0;i<m.x.length;i++)error=Math.max(error,Math.abs((m.x[i]/a)**2+(m.y[i]/b)**2-1));
                    for(let i=0;i<t.x.length;i+=7){
                        const x=t.x[i],y=t.y[i],u=t.x[i+1]-x,w=t.y[i+1]-y;
                        error=Math.max(error,Math.abs(x*u/a**2+y*w/b**2),Math.max(0,-(x*w-y*u)));
                    }
                }
                return error;
            }""",[identifier,list(values)])
            assert check<1e-7,(identifier,values,check)
        host.locator('.atlas-plot-toggle').click()
    # Real graph chapters: every figure must decode, not merely insert a placeholder.
    for module, filename, expected in (
        ('GRF-01', '01-podstawy-teorii-grafow.tex', 10),
        ('GRF-02', '02-drzewa-lasy-mosty-i-cykle-fundamentalne.tex', 6),
        ('AGRF-03', '03-binarne-drzewa-poszukiwan.tex', 2),
        ('AGRF-04', '04-drzewa-czerwono-czarne.tex', 2),
    ):
        source = (ROOT.parent / 'chapters/pl' / ('graph_theory' if module.startswith('GRF-') else 'graph_algorithms') / filename).read_text(encoding='utf-8')
        page.evaluate("([latex, code]) => renderSimplified(latex, code)", [source, module])
        assert box.locator('.atlas-tikz-preview').count() == expected, module
        page.wait_for_function(
            """() => {
                const figures = [...document.querySelectorAll('#simplified .atlas-tikz-preview')];
                return figures.length > 0 && figures.every(f => f.querySelector('button') ||
                    (f.querySelector('img')?.complete && f.querySelector('img').naturalWidth > 0));
            }""", timeout=180000)
        assert box.locator('.atlas-tikz-preview button').count() == 0, (module, box.locator('.atlas-tikz-preview').all_inner_texts())
    # Real GMK atlas comparison tables: preserve mathematical cells while hiding print layout.
    import re
    atlas_source = (ROOT.parent / 'chapters/pl/model_geometries/63-atlas-powiazan-miedzy-geometriami.tex').read_text(encoding='utf-8')
    table_blocks = [block for block in re.findall(r'\\begin\{center\}.*?\\end\{center\}', atlas_source, re.S)
                    if r'\begin{tabular}' in block]
    assert len(table_blocks) == 8
    page.evaluate("latex => renderSimplified(latex, 'GMK-63')", '\n'.join(table_blocks))
    tables = box.locator('.preview-table')
    assert tables.count() == 8
    assert [table.locator('tr').count() for table in tables.all()] == [8, 6, 5, 9, 6, 4, 7, 8]
    assert not any(token in box.inner_text() for token in ('raggedright', 'tabcolsep', 'setlength', 'arraystretch'))
    assert tables.filter(has_text='Finslera').count() == 1
    assert tables.filter(has_text='Kontaktowa').count() == 1
    assert tables.locator('.katex').count() >= 15
    assert tables.locator('.katex-error').count() == 0
    assert not errors, errors
    browser.close()
    print('Reader prose, math, references, safe content, responsive layout and persistent themes, rendered TikZ and interactive Plotly figures: OK')
