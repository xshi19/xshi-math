from pathlib import Path
import subprocess
import sys

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from build_sites import stage_explainer_assets


@pytest.mark.parametrize("staged", [False, True], ids=["source", "staged"])
def test_pareto_interactions(tmp_path, staged):
    site = ROOT
    if staged:
        site = tmp_path / "math/incerto"
        stage_explainer_assets(site)
    result = subprocess.run(
        ["node", str(Path(__file__).with_name("explainer_interactions.cjs")),
         str(site / "assets/explainers")],
        capture_output=True, text=True, timeout=30,
    )
    assert result.returncode == 0, result.stdout + result.stderr


def test_explainer_styling_and_fallback(tmp_path):
    stage_explainer_assets(tmp_path)
    shared = (tmp_path / "assets/styles/math.css").read_text()
    assert shared == (ROOT / "assets/styles/math.css").read_text()
    assert "height: var(--explainer-height)" in shared
    assert ".explainer-frame.is-ready + .explainer-fallback" in shared
    directory = tmp_path / "assets/explainers"
    css = (directory / "explainer.css").read_text()
    assert "touch-action: pan-y pinch-zoom" in css
    assert "touch-action: manipulation" in css
    assert "var(--incerto-accent)" in css and "--incerto-accent:" not in css
    html = (directory / "pareto.html").read_text()
    assert html.index("</figure>") < html.index('<label for="alpha">') < html.index('type="range"')
    assert 'class="incerto-widget" hidden' in html
    assert (directory / "pareto.svg").read_bytes() == (ROOT / "assets/explainers/pareto.svg").read_bytes()
