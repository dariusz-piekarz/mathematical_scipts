"""Exercise chapter-bound Atlas illustrations without compiling manuscript TikZ."""
import os
from pathlib import Path
import re

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
URL = os.environ.get('MATLIB_TEST_URL', 'http://127.0.0.1:8765')
CASES = {
    22: ['at_21_annulus_field.html'],
    23: ['at_22_compact_support.html', 'at_22_borel_moore.html'],
    25: ['at_24_cone_perversity.html'],
    26: ['at_25_vanishing_cycle.html', 'at_25_root_monodromy.html'],
    27: ['at_26_legendre_periods.html', 'at_26_legendre_monodromy.html'],
    28: ['at_27_punctured_disk.html', 'at_27_compact_support.html'],
    29: ['at_28_blowup_directions.html', 'at_28_blowup_intersection.html'],
    30: ['at_29_inverse_limit.html', 'at_29_suspension.html'],
    31: ['at_30_tubular_neighborhood.html', 'at_30_transversality.html'],
}


def chapter(number, book='algebraic_topology'):
    return next((ROOT.parent / 'chapters/pl' / book).glob(f'{number:02d}-*.tex')).read_text(encoding='utf-8')


def heading(source):
    # Keep the actual canonical title and label, without unrelated figure loads.
    return source.split(r'\section', 1)[0]


with sync_playwright() as pw:
    browser = pw.chromium.launch(headless=True)
    page = browser.new_page(viewport={'width': 1520, 'height': 900})
    errors = []
    page.on('pageerror', lambda error: errors.append(str(error)))
    page.goto(URL, wait_until='networkidle')
    page.evaluate("() => openModule('AA-01')")
    page.locator('#simplified .preview-statement').first.wait_for()
    box = page.locator('#simplified')

    def render(source, module):
        page.evaluate('([source, module]) => renderSimplified(source, module)', [source, module])

    def inspect(identifier, origin):
        host = box.locator(f'[data-plot-id="{identifier}"]')
        assert host.count() == 1, identifier
        assert host.get_attribute('data-plot-origin') == origin
        assert host.locator('.atlas-plot-toggle').get_attribute('aria-expanded') == 'false'
        if origin == 'atlas':
            assert ' — ' in host.locator('.atlas-plot-toggle').inner_text(), identifier
        host.locator('.atlas-plot-toggle').click()
        assert host.locator('.atlas-plot-toggle').get_attribute('aria-expanded') == 'true'
        iframe = host.locator('iframe')
        assert iframe.get_attribute('sandbox') == 'allow-scripts'
        assert iframe.get_attribute('src').endswith(identifier)
        plot = host.frame_locator('iframe').locator('#plot[data-ready=true]')
        plot.wait_for(timeout=60000)
        assert plot.evaluate('el => el.data.length > 0 && !!el._fullLayout'), identifier
        if identifier == 'rp2_08_brownian.html':
            # Toggle the larger view on the same live frame, not a second viewer.
            frame = host.frame_locator('iframe')
            mode = frame.locator('select').first
            mode.select_option('1')
            frame.locator('.gtitle').filter(has_text='widok 1D').wait_for()
            plot.evaluate("el => el.dataset.samePlot = 'yes'")
            stage = host.locator('.atlas-plot-stage')
            size = host.locator('.atlas-plot-size')
            size.click()
            assert size.inner_text() == 'Wróć do tekstu'
            assert stage.evaluate('el => el.matches(":popover-open")')
            assert stage.bounding_box()['width'] >= page.viewport_size['width'] - 2
            assert mode.input_value() == '1'
            page.keyboard.press('Escape')
            assert size.inner_text() == 'Powiększ wykres'
            assert plot.get_attribute('data-same-plot') == 'yes'
        host.locator('.atlas-plot-toggle').click()
        assert iframe.count() == 0
        assert host.locator('.atlas-plot-toggle').get_attribute('aria-expanded') == 'false'

    for number, identifiers in CASES.items():
        render(heading(chapter(number)), f'TOP-{number:02d}')
        assert box.locator('section[aria-label="Interaktywne ilustracje Atlasu"]').count() == 1
        actual = box.locator('.atlas-plot-host').evaluate_all('els => els.map(el => el.dataset.plotId)')
        assert actual == identifiers, (number, actual)
        for identifier in identifiers:
            inspect(identifier, 'atlas')

    source = chapter(6, 'probability_volume_i')
    # The default API response used to stop at 32000 characters, causing
    # later distribution figures to be appended to the truncated preview.
    partial = source[:32000]
    render(partial, 'P1-06')
    partial_expected = [identifier.replace(r'\_', '_') for identifier in
                        re.findall(r'\\texttt\{(rp1\\_06\\_[^{}]+\.html)\}', partial)]
    assert 0 < len(partial_expected) < 19
    assert box.locator('.atlas-plot-host').evaluate_all(
        'els => els.map(el => el.dataset.plotId)') == partial_expected
    assert box.locator('section[aria-label="Interaktywne ilustracje Atlasu"]').count() == 0

    # Exercise the actual chapter navigation, not just direct rendering.
    page.evaluate("() => openModule('P1-06')")
    page.wait_for_function("() => document.querySelectorAll('#simplified .atlas-plot-host').length === 19")
    assert page.locator('#showFull').is_hidden()
    assert box.locator('section[aria-label="Interaktywne ilustracje Atlasu"]').count() == 0
    assert box.locator('.atlas-plot-host').evaluate_all("""hosts => hosts.every(host => {
        let previous = host.previousElementSibling;
        while (previous && previous.tagName === 'P' && !previous.textContent.trim())
            previous = previous.previousElementSibling;
        return previous && previous.dataset.environmentKind === 'definition';
    })""")
    render(source, 'P1-06')
    expected = [identifier.replace(r'\_', '_') for identifier in
                re.findall(r'\\texttt\{(rp1\\_06\\_[^{}]+\.html)\}', source)]
    actual = box.locator('.atlas-plot-host').evaluate_all('els => els.map(el => el.dataset.plotId)')
    assert len(expected) == len(set(expected)) == 19
    assert actual == expected, (actual, expected)
    assert box.locator('section[aria-label="Interaktywne ilustracje Atlasu"]').count() == 0
    for name in ('normal', 'lognormal', 'fisher', 'weibull', 'laplace', 'pareto'):
        inspect(f'rp1_06_{name}.html', 'atlas')

    # RP II exports omit optional write_html arguments. Exercise the real
    # listings, their chapter ownership and every discrete control option.
    for number, name in ((4, 'poisson'), (5, 'markov'), (6, 'gaussian'),
                         (7, 'wiener'), (8, 'brownian'), (10, 'branching'),
                         (13, 'covariation'), (14, 'compensation')):
        identifier = f'rp2_{number:02d}_{name}.html'
        source = chapter(number, 'probability_volume_ii')
        listing = next(block for block in re.findall(r'\\begin\{lstlisting\}.*?\\end\{lstlisting\}', source, re.S)
                       if identifier in block)
        render(listing, f'P2-{number:02d}')
        inspect(identifier, 'listing')
        host = box.locator(f'[data-plot-id="{identifier}"]')
        assert ' — ' in host.locator('.atlas-plot-toggle').inner_text()
        assert 'wykres 3D' not in host.locator('.atlas-plot-toggle').inner_text()
        host.locator('.atlas-plot-toggle').click()
        frame = host.frame_locator('iframe')
        plot = frame.locator('#plot[data-ready=true]')
        plot.wait_for(timeout=60000)
        baseline = plot.evaluate('el => JSON.stringify(el.data)')
        controls = frame.locator('select, input[type="range"]')
        for control in controls.all():
            if control.evaluate('el => el.tagName') == 'SELECT':
                values = control.locator('option').evaluate_all('els => els.map(el => el.value)')
            else:
                values = [control.get_attribute('min'), control.get_attribute('max')]
            for value in values:
                if control.evaluate('el => el.tagName') == 'SELECT':
                    control.select_option(value)
                else:
                    control.fill(value)
                    control.dispatch_event('input')
                # Rendering runs on requestAnimationFrame; wait until the
                # selected control values have actually reached Plotly.
                actual_frame = host.locator('iframe').element_handle().content_frame()
                actual_frame.wait_for_function('''() => {
                    const id = new URLSearchParams(location.search).get('id');
                    const values = [...document.querySelectorAll('select,input[type="range"]')].map(el => Number(el.value));
                    const expected = globalThis.atlasRPFigures[id]().compute(values);
                    const plot = document.getElementById('plot');
                    return plot.layout.title.text === expected.title &&
                        expected.data.every((trace, i) => ['x','y','z'].every(key =>
                            JSON.stringify(trace[key]) === JSON.stringify(plot.data[i][key])));
                }''')
                assert plot.evaluate('''el => el.data.every(trace =>
                    ['x','y','z'].every(key => !trace[key] || trace[key].every(Number.isFinite)))'''), identifier
                assert frame.locator('#status').is_hidden(), (identifier, value)
        assert plot.evaluate('el => JSON.stringify(el.data)') != baseline, identifier
        host.locator('.atlas-plot-toggle').click()
        render(listing, 'P2-03')
        assert box.locator('.atlas-plot-host').count() == 0
        for invalid in (f'fig.write_html(filename)', f'# fig.write_html("{identifier}")',
                        f'fig.write_html("../{identifier}")'):
            render('\\begin{lstlisting}\n' + invalid + '\n\\end{lstlisting}', f'P2-{number:02d}')
            assert box.locator('.atlas-plot-host').count() == 0

    source = chapter(4, 'probability_volume_iii')
    render(source, 'P3-04')
    identifier = 'rp3_ito_stratonovich.html'
    inspect(identifier, 'atlas')
    assert box.locator('section[aria-label="Interaktywne ilustracje Atlasu"]').count() == 0
    assert box.evaluate("""el => {
        const host = el.querySelector('[data-plot-id="rp3_ito_stratonovich.html"]');
        const next = [...el.querySelectorAll('h2,h3')].find(x => x.textContent.includes('Kowariacja i zbieżność'));
        return next && !!(host.compareDocumentPosition(next) & Node.DOCUMENT_POSITION_FOLLOWING);
    }""")
    render(source, 'P3-05')
    assert box.locator('[data-plot-id="rp3_ito_stratonovich.html"]').count() == 0

    source = chapter(5, 'probability_volume_iii')
    render(source, 'P3-05')
    inspect('rp3_05_geometric_brownian.html', 'atlas')
    render(source, 'P3-06')
    assert box.locator('[data-plot-id="rp3_05_geometric_brownian.html"]').count() == 0

    source = chapter(6, 'probability_volume_iii')
    render(source, 'P3-06')
    inspect('rp3_euler_maruyama.html', 'atlas')
    render(source, 'P3-05')
    assert box.locator('[data-plot-id="rp3_euler_maruyama.html"]').count() == 0

    source = chapter(7, 'probability_volume_iii')
    render(source, 'P3-07')
    inspect('rp3_07_feynman_kac.html', 'atlas')
    render(source, 'P3-06')
    assert box.locator('[data-plot-id="rp3_07_feynman_kac.html"]').count() == 0

    source = chapter(8, 'probability_volume_iii')
    render(source, 'P3-08')
    identifier = 'rp3_08_girsanov.html'
    inspect(identifier, 'atlas')
    assert box.locator('section[aria-label="Interaktywne ilustracje Atlasu"]').count() == 0
    assert box.evaluate("""el => {
        const host = el.querySelector('[data-plot-id="rp3_08_girsanov.html"]');
        const next = [...el.querySelectorAll('h2,h3')].find(x => x.textContent.includes('Jak zmienia się równanie stochastyczne'));
        return next && !!(host.compareDocumentPosition(next) & Node.DOCUMENT_POSITION_FOLLOWING);
    }""")
    render(source, 'P3-07')
    assert box.locator('[data-plot-id="rp3_08_girsanov.html"]').count() == 0

    source = chapter(9, 'probability_volume_iii')
    render(source, 'P3-09')
    inspect('rp3_09_cameron_martin.html', 'atlas')
    assert box.locator('section[aria-label="Interaktywne ilustracje Atlasu"]').count() == 0
    assert box.evaluate("""el => {
        const host = el.querySelector('[data-plot-id="rp3_09_cameron_martin.html"]');
        const next = [...el.querySelectorAll('h2,h3,h4,strong')].find(x => x.textContent.includes('Maksimum ruchu Browna z dryfem'));
        return next && !!(host.compareDocumentPosition(next) & Node.DOCUMENT_POSITION_FOLLOWING);
    }""")
    render(source, 'P3-08')
    assert box.locator('[data-plot-id="rp3_09_cameron_martin.html"]').count() == 0

    source = chapter(10, 'probability_volume_iii')
    render(source, 'P3-10')
    inspect('rp3_10_levy.html', 'atlas')
    assert box.locator('section[aria-label="Interaktywne ilustracje Atlasu"]').count() == 0
    render(source, 'P3-09')
    assert box.locator('[data-plot-id="rp3_10_levy.html"]').count() == 0

    source = chapter(11, 'probability_volume_iii')
    render(source, 'P3-11')
    inspect('rp3_11_poisson_measure.html', 'atlas')
    assert box.locator('section[aria-label="Interaktywne ilustracje Atlasu"]').count() == 0
    assert box.evaluate("""el => {
        const host = el.querySelector('[data-plot-id="rp3_11_poisson_measure.html"]');
        const next = [...el.querySelectorAll('h2,h3')].find(x => x.textContent.includes('Skoki całki, wariacja kwadratowa'));
        return next && !!(host.compareDocumentPosition(next) & Node.DOCUMENT_POSITION_FOLLOWING);
    }""")
    render(source, 'P3-10')
    assert box.locator('[data-plot-id="rp3_11_poisson_measure.html"]').count() == 0

    source = chapter(12, 'probability_volume_iii')
    render(source, 'P3-12')
    inspect('rp3_12_jump_ito.html', 'atlas')
    assert box.locator('section[aria-label="Interaktywne ilustracje Atlasu"]').count() == 0
    assert box.evaluate("""el => {
        const host = el.querySelector('[data-plot-id="rp3_12_jump_ito.html"]');
        const next = [...el.querySelectorAll('h2,h3')].find(x => x.textContent.includes('Wzór Itô dla kompensowanych małych skoków'));
        return next && !!(host.compareDocumentPosition(next) & Node.DOCUMENT_POSITION_FOLLOWING);
    }""")
    render(source, 'P3-11')
    assert box.locator('[data-plot-id="rp3_12_jump_ito.html"]').count() == 0

    source = chapter(13, 'probability_volume_iii')
    render(source, 'P3-13')
    inspect('rp3_13_jump_ou.html', 'atlas')
    assert box.locator('section[aria-label="Interaktywne ilustracje Atlasu"]').count() == 0
    assert box.evaluate("""el => {
        const host = el.querySelector('[data-plot-id="rp3_13_jump_ou.html"]');
        const next = [...el.querySelectorAll('h2,h3,h4,strong')].find(x => x.textContent.includes('Intensywność zależna od stanu przez rozrzedzanie'));
        return next && !!(host.compareDocumentPosition(next) & Node.DOCUMENT_POSITION_FOLLOWING);
    }""")
    render(source, 'P3-12')
    assert box.locator('[data-plot-id="rp3_13_jump_ou.html"]').count() == 0

    source = chapter(15, 'probability_volume_iii')
    render(source, 'P3-15')
    inspect('rp3_15_wiener_functionals.html', 'atlas')
    assert box.locator('section[aria-label="Interaktywne ilustracje Atlasu"]').count() == 0
    assert box.evaluate("""el => {
        const host = el.querySelector('[data-plot-id="rp3_15_wiener_functionals.html"]');
        const next = [...el.querySelectorAll('h2,h3')].find(x => x.textContent.includes('Przejście do mechaniki kwantowej'));
        return next && !!(host.compareDocumentPosition(next) & Node.DOCUMENT_POSITION_FOLLOWING);
    }""")
    render(source, 'P3-13')
    assert box.locator('[data-plot-id="rp3_15_wiener_functionals.html"]').count() == 0

    source = chapter(16, 'probability_volume_iii')
    render(source, 'P3-16')
    inspect('rp3_16_wick_rotation.html', 'atlas')
    assert box.locator('section[aria-label="Interaktywne ilustracje Atlasu"]').count() == 0
    assert box.evaluate("""el => {
        const host = el.querySelector('[data-plot-id="rp3_16_wick_rotation.html"]');
        const next = [...el.querySelectorAll('h2,h3')].find(x => x.textContent.includes('Cząstka swobodna: obliczenie propagatora'));
        return next && !!(host.compareDocumentPosition(next) & Node.DOCUMENT_POSITION_FOLLOWING);
    }""")
    render(source, 'P3-15')
    assert box.locator('[data-plot-id="rp3_16_wick_rotation.html"]').count() == 0

    # AM1-19: the canonical static Euler diagram is the inline anchor.
    source = chapter(19, 'mathematical_analysis_i')
    identifier = 'am1_19_complex_exp.html'
    anchor = next(block for block in re.findall(r'\\begin\{center\}.*?\\end\{center\}', source, re.S)
                  if 'node[above right] {$e^{u+it}$};' in block)
    render(anchor, 'AM1-19')
    inspect(identifier, 'atlas')
    host = box.locator(f'[data-plot-id="{identifier}"]')
    assert host.evaluate("""el => el.previousElementSibling?.querySelector('.atlas-tikz-preview') !== null &&
        el.previousElementSibling?.textContent.includes('Rysunek:')""")
    host.locator('.atlas-plot-toggle').click()
    frame = host.frame_locator('iframe')
    plot = frame.locator('#plot[data-ready=true]')
    plot.wait_for(timeout=60000)
    controls = frame.locator('input[type="range"]')
    assert controls.count() == 2
    for u,q in ((-1,-1),(0,0),(1,.5),(1,1)):
        controls.nth(0).fill(str(u))
        controls.nth(1).fill(str(q))
        plot.evaluate("""(el,[u,q]) => new Promise((resolve,reject) => {
            const target = [Math.exp(u)*Math.cos(Math.PI*q), Math.exp(u)*Math.sin(Math.PI*q)];
            let count=0;
            const check=()=>{
                const trace=el.data[4];
                if(Math.abs(trace.x[0]-target[0])<1e-9&&Math.abs(trace.y[0]-target[1])<1e-9)resolve(true);
                else if(++count>300)reject(new Error('complex exponential controls did not update'));
                else setTimeout(check,50);
            };
            check();
        })""", [u,q])
    host.locator('.atlas-plot-toggle').click()
    render(anchor, 'AM1-18')
    assert box.locator(f'[data-plot-id="{identifier}"]').count() == 0
    render(source[:32000], 'AM1-19')
    assert box.locator(f'[data-plot-id="{identifier}"]').count() == 0
    # Real navigation must load past the default truncation limit.
    page.evaluate("() => openModule('AM1-19')")
    box.locator(f'[data-plot-id="{identifier}"]').wait_for(timeout=60000)
    assert box.locator(f'[data-plot-id="{identifier}"]').count() == 1
    assert box.locator('section[aria-label="Interaktywne ilustracje Atlasu"]').count() == 0
    assert page.locator('#showFull').is_hidden()

    morse_source = chapter(21)
    listing = next(block for block in re.findall(r'\\begin\{lstlisting\}.*?\\end\{lstlisting\}', morse_source, re.S)
                   if 'at_20_morse_flow.html' in block)
    render(listing, 'TOP-21')
    inspect('at_20_morse_flow.html', 'listing')
    # A registered ID is insufficient: require its exact literal export call.
    for invalid in (
        'figure().write_html(filename)',
        'other().write_html("at_20_morse_flow.html")',
        'figure().write_html("../at_20_morse_flow.html")',
        'figure().write_html("unregistered.html")',
        '# figure().write_html("at_20_morse_flow.html")',
    ):
        render('\\begin{lstlisting}\n' + invalid + '\n\\end{lstlisting}', 'TOP-21')
        assert box.locator('.atlas-plot-host').count() == 0, invalid

    hopf_heading = heading(chapter(22))
    for source, module in (
        (hopf_heading, 'TOP-21'),
        (hopf_heading.replace('ch:poincare-hopf-v11', 'ch:unknown'), 'TOP-22'),
        (r'\label{ch:poincare-hopf-v11}', 'TOP-22'),
        (r'\chapter{Fragment bez etykiety}', 'TOP-22'),
    ):
        render(source, module)
        assert box.locator('.atlas-plot-host').count() == 0, (source, module)
    render(hopf_heading + '\n\\begin{lstlisting}\nfig.write_html("at_21_annulus_field.html", include_plotlyjs=True)\n\\end{lstlisting}', 'TOP-22')
    assert box.locator('.atlas-plot-host').count() == 1
    assert box.locator('[data-plot-origin="atlas"]').count() == 0

    # A local anchor takes precedence over a later code listing without
    # duplicating the plot. A preview containing only the listing still works.
    eigenvectors = 'alg_14_eigenvectors.html'
    anchor = '\\begin{definicja}\n\\label{def:lin14-wlasne}\nPojęcia własne.\n\\end{definicja}\n'
    listing = '\\begin{lstlisting}\nfig.write_html("alg_14_eigenvectors.html", include_plotlyjs=True)\n\\end{lstlisting}'
    for source, expected_line in ((anchor + listing, '1'), (listing, None)):
        render(source, 'LA-14')
        host = box.locator(f'[data-plot-id="{eigenvectors}"]')
        assert host.count() == 1
        assert host.get_attribute('data-plot-origin') == 'listing'
        assert box.locator('.preview-code-details').count() == 1
        assert host.evaluate('el => el.parentElement.previousElementSibling?.dataset.sourceLine ?? null') == expected_line

    assert not errors, errors
    browser.close()
    print('Chapter plot bindings: Atlas illustrations, RP II controls, factory listing, provenance, isolation and duplicate prevention: OK', flush=True)
