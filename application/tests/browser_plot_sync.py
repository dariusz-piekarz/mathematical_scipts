"""Wait for a visible Plotly frame before independent geometry assertions."""


def wait_for_plot(host):
    iframe = host.locator('iframe')
    iframe.scroll_into_view_if_needed()
    frame = iframe.element_handle().content_frame()
    # Compute only the expected synchronization snapshot. The calling tests
    # independently check formulas, geometry, degeneracies and invariants.
    expected = frame.evaluate('''() => {
        const id = new URLSearchParams(location.search).get('id');
        const factories = {...globalThis.atlasAM1Figures, ...globalThis.atlasAM2Figures, ...globalThis.atlasALGFigures,
            ...globalThis.atlasATFigures, ...globalThis.atlasRPFigures};
        const values = [...document.querySelectorAll('select,input[type="range"]')].map(el => Number(el.value));
        const result = factories[id]().compute(values);
        const keys = ['x','y','z','u','v','w','intensity','surfacecolor'];
        return {title: result.title ?? null,
            coordinates: JSON.stringify(result.data.map(trace => keys.map(key => trace[key] ?? null)))};
    }''')
    frame.wait_for_function('''expected => {
        const plot = document.getElementById('plot');
        const keys = ['x','y','z','u','v','w','intensity','surfacecolor'];
        return (expected.title === null || plot.layout.title.text === expected.title) &&
            JSON.stringify(plot.data.map(trace => keys.map(key => trace[key] ?? null))) === expected.coordinates;
    }''', arg=expected, timeout=15000)
