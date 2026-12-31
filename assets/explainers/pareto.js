(() => {
  const byId = (id) => document.getElementById(id);
  const slider = byId("alpha");

  function render() {
    const alpha = Number(slider.value);
    const exponent = alpha.toFixed(2);
    const survival = (2 ** -alpha).toFixed(4);
    // Linear axes map [1, 4] × [0, 1] to the fixed plot rectangle.
    const y = (x) => 166 - 140 * x ** -alpha;
    const points = Array.from({ length: 301 }, (_, i) => {
      const x = 1 + i / 100;
      return [44 + 110 * (x - 1), y(x)];
    });
    byId("curve").setAttribute("d", "M" + points.join(" L"));
    byId("point").setAttribute("cy", y(2));
    byId("guide").setAttribute("y2", y(2));
    byId("description").textContent =
      `Pareto survival with cutoff 1 and tail exponent ${exponent} falls from 1 at x = 1 ` +
      `to about ${survival} at x = 2 and ${(4 ** -alpha).toFixed(4)} at x = 4.`;
    byId("value").textContent = exponent;
    katex.render(String.raw`\bar F(x)=x^{-${exponent}},\quad \bar F(2)\approx ${survival}`, byId("formula"));
  }

  slider.addEventListener("input", render);
  byId("reset").addEventListener("click", () => {
    slider.value = slider.defaultValue;
    render();
  });
  render();
  showExplainer();
})();
