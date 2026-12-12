"""Isolated AM2 reader interaction acceptance; no manuscript/PDF re-audit."""
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import traceback
import time
from urllib.request import urlopen

from playwright.sync_api import sync_playwright
from websockets.sync.client import connect
from browser_plot_sync import wait_for_plot

ROOT = Path(__file__).resolve().parents[1]
REPO = ROOT.parent
OUT = ROOT / 'data/am2-interactive-acceptance.json'
EXPECTED = {
    1: ['am2_01_norm_balls.html'],
    8: ['am2_08_peaks.html'],
    9: ['am2_09_sums.html'],
    11: ['am2_36_geometric.html'],
    13: ['am2_11_paths.html'],
    14: ['am2_12_direction.html'],
    15: ['am2_13_frechet.html', 'am2_15_tangent_plane.html'],
    16: ['am2_14_remainder.html'],
    17: ['am2_15_mixed.html'],
    18: ['am2_16_taylor.html'],
    20: ['am2_20_hessian.html', 'am2_17_saddle.html'],
    21: ['am2_18_inverse.html'],
    22: ['am2_22_local_implicit.html', 'am2_19_implicit.html'],
    23: ['am2_20_rank.html'],
    25: ['am2_21_tangent.html'],
    26: ['am2_26_lagrange.html', 'am2_22_constrained.html'],
    27: ['am2_23_gradient.html'],
    28: ['am2_28_darboux.html', 'am2_28_riemann.html'],
    29: ['am2_29_lebesgue.html', 'am2_26_layers.html'],
    30: ['am2_30_sections.html', 'am2_30_jacobian.html', 'am2_30_curvilinear_cells.html'],
    31: ['am2_27_tubes.html'],
    34: ['am2_26_gram.html'],
    35: ['am2_29_arclength.html', 'am2_29_oscillations.html', 'am2_29_cantor.html'],
    36: ['am2_36_curtain.html'],
    37: ['am2_37_surface_projection.html', 'am2_37_density.html', 'am2_33_spherical_cap.html', 'am2_33_torus.html'],
    39: ['am2_39_flux.html', 'am2_39_circulation.html'],
    40: ['am2_40_stokes.html', 'am2_40_gauss.html', 'am2_40_green.html', 'am2_40_divcurl.html'],
}
# Seven SVG figures passed the complete first attempt (artifact 16645085470).
# No production input changes: the second run is restricted to the 37 3D figures.
PRIOR_PASS = {'am2_26_lagrange.html', 'am2_30_jacobian.html', 'am2_29_oscillations.html',
              'am2_29_cantor.html', 'am2_39_circulation.html', 'am2_40_green.html', 'am2_40_divcurl.html'}
GL_TRACES = ['scatter3d', 'surface', 'mesh3d', 'cone', 'streamtube',
             'volume', 'isosurface', 'scattergl', 'splom', 'parcoords', 'heatmapgl']
GL_PROBE = """() => {
    const contexts = new Map(), original = HTMLCanvasElement.prototype.getContext;
    HTMLCanvasElement.prototype.getContext = function(kind, ...args) {
        const gl = original.call(this, kind, ...args);
        if (gl && ['webgl','webgl2','experimental-webgl'].includes(kind) && !contexts.has(gl))
            contexts.set(gl, {kind, draws: 0});
        return gl;
    };
    for (const C of [globalThis.WebGLRenderingContext, globalThis.WebGL2RenderingContext]) {
        if (!C) continue;
        for (const name of ['drawArrays','drawElements','drawArraysInstanced','drawElementsInstanced','drawRangeElements']) {
            const fn = C.prototype[name];
            if (typeof fn !== 'function') continue;
            C.prototype[name] = function(...args) {
                const result = fn.apply(this, args);
                if (contexts.has(this)) contexts.get(this).draws++;
                return result;
            };
        }
    }
    window.am2GlEvidence = () => [...contexts].map(([gl, record]) => ({
        ...record, lost: gl.isContextLost(), width: gl.drawingBufferWidth,
        height: gl.drawingBufferHeight, connected: gl.canvas.isConnected
    }));
}"""
# Playwright init scripts are evaluated in every new frame, including sandboxed plots.

def snapshot(plot):
    return plot.evaluate('el => JSON.stringify([el.data, el.layout])')


def inspect(page, host, identifier, record):
    assert host.count() == 1, identifier
    assert host.locator('iframe').count() == 0, identifier
    host.locator('button').click()
    iframe = host.locator('iframe')
    try:
        assert iframe.get_attribute('sandbox') == 'allow-scripts'
        assert iframe.get_attribute('src').endswith(identifier)
        iframe.scroll_into_view_if_needed()
        inner = iframe.element_handle().content_frame()
        assert inner is not None
        frame = host.frame_locator('iframe')
        plot = frame.locator('#plot[data-ready=true]')
        plot.wait_for(timeout=60000)
        assert plot.is_visible() and plot.evaluate('el => el.data.length > 0 && !!el._fullLayout')
        types = plot.evaluate('el => el.data.map(t => t.type)')
        record['types'] = types
        required_gl = bool(set(types) & set(GL_TRACES))
        record['webgl_required'] = required_gl
        if required_gl:
            inner.wait_for_function("""() => window.am2GlEvidence().some(
                r => !r.lost && r.draws > 0 && r.width > 0 && r.height > 0 && r.connected)""", timeout=20000)
        controls = frame.locator('select,input[type="range"]')
        record['controls'] = []
        for i, control in enumerate(controls.all()):
            control.scroll_into_view_if_needed()
            initial = control.input_value()
            baseline = snapshot(plot)
            control.evaluate("""el => {
                el.am2Events = [];
                for(const name of ['input','change']) el.addEventListener(name,
                    e=>el.am2Events.push({type:e.type,trusted:e.isTrusted,value:el.value}));
            }""")
            tag = control.evaluate('el => el.tagName')
            keys = ['Home', 'End'] if tag == 'INPUT' else (
                ['Home'] + ['ArrowDown'] * max(0, control.locator('option').count() - 1))
            sampled = [initial]
            changed_plot = False
            for key in keys:
                previous = control.input_value()
                control.press(key)
                current = control.input_value()
                if current != previous:
                    # Synchronization checks the current factory output; prior math
                    # audit and independent geometry assertions remain separate.
                    wait_for_plot(host)
                    sampled.append(current)
                    changed_plot |= snapshot(plot) != baseline
            events = control.evaluate('el => el.am2Events')
            assert len(set(sampled)) > 1, (identifier, i, sampled)
            assert any(event['trusted'] for event in events), (identifier, i, events)
            assert changed_plot, (identifier, i, 'no change in rendered plot state')
            record['controls'].append({'index': i, 'kind': tag, 'values': sampled, 'trusted_events': events})
        if required_gl:
            evidence = inner.evaluate('() => window.am2GlEvidence()')
            assert any(r['draws'] > 0 and not r['lost'] and r['connected'] for r in evidence), evidence
            record['webgl'] = evidence
        else:
            record['webgl'] = 'not required by trace types'
        if any(t in ('scatter3d','surface','mesh3d','cone','streamtube','volume','isosurface') for t in types):
            plot.evaluate("""el => {
                el.am2CameraEvents = [];
                el.on('plotly_relayout', event => {
                    if (Object.keys(event).some(k => k.includes('camera'))) el.am2CameraEvents.push(event);
                });
            }""")
            # The .gl-container wrapper can have zero CSS height; use the
            # actual displayed WebGL canvas and its visible intersection.
            # Scroll the iframe and the plot before measuring coordinates.
            plot.scroll_into_view_if_needed()
            inner.wait_for_function("""() => [...document.querySelectorAll('#plot .gl-container canvas')]
                .some(c => {const r=c.getBoundingClientRect();return r.width>30 && r.height>30;})""")
            canvas = frame.locator('#plot .gl-container canvas:visible').first
            canvas.scroll_into_view_if_needed()
            bounds = canvas.bounding_box()
            outer = iframe.bounding_box()
            assert bounds and outer, (identifier, 'canvas/iframe bounds', bounds, outer)
            viewport = page.viewport_size
            left = max(bounds['x'], outer['x'], 0)
            top = max(bounds['y'], outer['y'], 0)
            right = min(bounds['x'] + bounds['width'], outer['x'] + outer['width'], viewport['width'])
            bottom = min(bounds['y'] + bounds['height'], outer['y'] + outer['height'], viewport['height'])
            record['camera_bounds'] = [left, top, right, bottom]
            assert right-left > 80 and bottom-top > 80, (identifier, 'visible canvas', record['camera_bounds'])
            x, y = (left+right)/2, (top+bottom)/2
            # Verify the hit target in the iframe, not a menu or an overlay
            # outside the plot. A trusted mouse drag must trigger camera relayout.
            hit = inner.evaluate("([x,y]) => {const el=document.elementFromPoint(x,y);return !!el?.closest('#plot');}",
                                 [x-outer['x'], y-outer['y']])
            assert hit, (identifier, 'mouse target outside plot', record['camera_bounds'])
            page.mouse.move(x, y)
            page.mouse.down()
            try:
                page.mouse.move(x + 35, y + 22, steps=10)
            finally:
                page.mouse.up()
            inner.wait_for_function("() => document.getElementById('plot').am2CameraEvents.length > 0", timeout=10000)
            record['camera_drag'] = True
        status = frame.locator('#status')
        if status.count():
            assert status.is_hidden(), (identifier, status.inner_text())
    finally:
        if iframe.count():
            host.locator('button').click()
    assert iframe.count() == 0
    assert host.locator('button').get_attribute('aria-expanded') == 'false'


def run_browser(url, report):
    with sync_playwright() as pw:
        browser = pw.chromium.launch(headless=True, args=[
            '--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'])
        page = browser.new_page(viewport={'width': 1520, 'height': 900})
        page.add_init_script('(' + GL_PROBE + ')()')
        errors = []
        page.on('pageerror', lambda error: errors.append(str(error)))
        page.goto(url, wait_until='networkidle')
        page.evaluate("() => openModule('AA-01')")
        page.locator('#simplified .preview-statement').first.wait_for(timeout=60000)
        box = page.locator('#simplified')
        for number, identifiers in EXPECTED.items():
            module = f'AM2-{number:02d}'
            path = next((REPO / 'chapters/pl/mathematical_analysis_ii').glob(f'{number:02d}-*.tex'))
            source = path.read_text(encoding='utf-8')
            blob = subprocess.check_output(['git', 'hash-object', str(path)], cwd=REPO, text=True).strip()
            row = {'chapter': module, 'source': str(path.relative_to(REPO)), 'blob': blob, 'figures': []}
            report['chapters'].append(row)
            try:
                # The exact real listings, not synthetic figures. Omit surrounding
                # text/TikZ to avoid recompiling already accepted static figures.
                listings = re.findall(r'\\begin\{lstlisting\}.*?\\end\{lstlisting\}', source, re.S)
                selected = [s for s in listings if any(identifier in s for identifier in identifiers)]
                text = '\n\n'.join(selected)
                assert sorted(re.findall(r'write_html\s*\(\s*["\'](am2_[^"\']+\.html)["\']', text)) == sorted(identifiers)
                page.evaluate('([latex, code]) => renderSimplified(latex, code)', [text, module])
                actual = box.locator('.atlas-plot-host').evaluate_all('els => els.map(el => el.dataset.plotId)')
                assert sorted(actual) == sorted(identifiers), (module, actual, identifiers)
                for identifier in identifiers:
                    if identifier in PRIOR_PASS:
                        continue
                    fig = {'id': identifier}
                    row['figures'].append(fig)
                    before = len(errors)
                    try:
                        inspect(page, box.locator(f'[data-plot-id="{identifier}"]'), identifier, fig)
                        assert len(errors) == before, errors[before:]
                        fig['status'] = 'PASS'
                    except Exception as exc:
                        fig.update(status='FAIL', error=repr(exc), traceback=traceback.format_exc())
                    print(module, identifier, fig['status'], fig.get('traceback', ''), flush=True)
                row['status'] = 'PASS' if all(f['status'] == 'PASS' for f in row['figures']) else 'FAIL'
            except Exception as exc:
                row.update(status='FAIL', error=repr(exc))
                print(module, row['error'], flush=True)
            OUT.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding='utf-8')
        report['page_errors'] = errors
        browser.close()


def main():
    assert len(EXPECTED) == 27 and sum(map(len, EXPECTED.values())) == 44 and len(PRIOR_PASS) == 7
    report = {'commit': subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=REPO, text=True).strip(),
              'scope': 'real AM2 listing reader renderer; software WebGL Chromium; trusted keyboard and mouse',
              'prior_pass_artifact': 16645085470, 'prior_pass_ids': sorted(PRIOR_PASS), 'chapters': []}
    OUT.parent.mkdir(parents=True, exist_ok=True)
    port = 18773
    url = f'http://127.0.0.1:{port}'
    try:
        with tempfile.TemporaryDirectory(prefix='am2-interaction-') as tmp:
            env = {**os.environ, 'MATLIB_TEST_URL': url, 'MATLIB_DRAFTS_ROOT': str(Path(tmp) / 'drafts'),
                   'MATLIB_SAVED_ROOT': str(Path(tmp) / 'saved'), 'TEMP': tempfile.gettempdir()}
            with (Path(tmp) / 'server.log').open('wb') as log:
                process = subprocess.Popen([sys.executable, '-m', 'backend.desktop', '--no-browser',
                                            '--port', str(port), '--close-delay', '.5'], cwd=ROOT, env=env,
                                           stdout=log, stderr=log)
                try:
                    deadline = time.monotonic() + 30
                    while True:
                        if process.poll() is not None:
                            raise RuntimeError('Atlas server stopped')
                        try:
                            with urlopen(url + '/api/health', timeout=.5):
                                break
                        except OSError:
                            if time.monotonic() > deadline:
                                raise TimeoutError('Atlas startup')
                            time.sleep(.1)
                    with connect(f'ws://127.0.0.1:{port}/api/lifecycle/socket', origin=url) as keeper:
                        keeper.recv()
                        run_browser(url, report)
                finally:
                    if process.poll() is None:
                        process.terminate()
                        try:
                            process.wait(timeout=5)
                        except subprocess.TimeoutExpired:
                            process.kill()
                            process.wait(timeout=5)
                    print((Path(tmp) / 'server.log').read_text(errors='replace')[-6000:], flush=True)
    except Exception as exc:
        report['fatal'] = repr(exc)
    finally:
        OUT.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding='utf-8')
    good = (len(report['chapters']) == 27 and sum(len(r['figures']) for r in report['chapters']) == 37
            and all(r['status'] == 'PASS' for r in report['chapters'])
            and not report.get('page_errors') and not report.get('fatal'))
    print('AM2 isolated interaction acceptance:', 'PASS' if good else 'FAIL', flush=True)
    return 0 if good else 1


if __name__ == '__main__':
    sys.exit(main())
