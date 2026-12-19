"""Execute the actual AT-21 listing and its ipywidgets callbacks.

Run with numpy, plotly and ipywidgets installed. This is a headless kernel
test, not a browser-rendering or frontend integration test.
"""
from pathlib import Path
import os
import re
import tempfile
from unittest.mock import patch

import numpy as np
import plotly.graph_objects as go
from ipywidgets import IntSlider, FloatSlider

ROOT = Path(__file__).resolve().parents[1]
SOURCE = (ROOT / "chapters/pl/algebraic_topology/"
          "20-zwartosc-i-sklejanie-trajektorii-morse-a-podstawy-analityczne.tex")


def main():
    source = SOURCE.read_text(encoding="utf-8-sig")
    listings = re.findall(
        r"\\begin\{lstlisting\}\[language=Python\]\s*\n(.*?)\\end\{lstlisting\}",
        source, re.S,
    )
    candidates = [s for s in listings if "at_20_morse_flow.html" in s]
    assert len(candidates) == 1, "Expected exactly one AT-21 flow listing"

    namespace = {"__name__": "__main__"}
    previous = Path.cwd()
    with tempfile.TemporaryDirectory() as tmp:
        try:
            os.chdir(tmp)
            # Suppress only opening the Plotly display. Run the real widget
            # decorator, observers, callback and figure construction.
            with patch.object(go.Figure, "show", autospec=True) as display:
                exec(compile(candidates[0], str(SOURCE), "exec"), namespace)
                assert display.call_count >= 1, "Initial callback did not run"
                widget = namespace["show"].widget
                u, v, time = widget.children[:3]
                assert isinstance(u, IntSlider) and isinstance(v, IntSlider)
                assert isinstance(time, FloatSlider)
                assert (u.min, u.max, u.step, u.value) == (0, 360, 5, 45)
                assert (v.min, v.max, v.step, v.value) == (0, 360, 5, 60)
                assert (time.min, time.max, time.step, time.value) == (0, 20, .5, 8)

                def check_figure():
                    fig = display.call_args.args[0]
                    assert len(fig.data) == 7
                    assert [trace.line.color for trace in fig.data[1:6]] == [
                        "green", "green", "orange", "orange", "blue"
                    ]
                    assert fig.data[-1].marker.color == "red"
                    a, b = namespace["trajectory"](u.value, v.value, time.value)
                    energy = np.cos(a) + np.cos(b)
                    assert np.all(np.isfinite(a)) and np.all(np.isfinite(b))
                    assert np.all(np.diff(energy) <= 1e-10)
                    xyz = namespace["point"](a, b)
                    for coord, expected in zip(("x", "y", "z"), xyz):
                        np.testing.assert_allclose(getattr(fig.data[-2], coord), expected)
                        np.testing.assert_allclose(getattr(fig.data[-1], coord), expected[-1:])

                check_figure()
                for slider, value in ((u, 135), (v, 240), (time, 0), (time, 20)):
                    count = display.call_count
                    slider.value = value
                    assert display.call_count > count, "Slider did not call show"
                    check_figure()
                html = Path("at_20_morse_flow.html")
                assert html.is_file() and html.stat().st_size > 1000
                assert "Plotly.newPlot" in html.read_text(encoding="utf-8")
        finally:
            os.chdir(previous)
    print("AT-21 listing: initial callback, four slider changes and HTML export PASS")


if __name__ == "__main__":
    main()
