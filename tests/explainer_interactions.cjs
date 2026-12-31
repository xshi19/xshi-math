// Exercise the shipped scripts and KaTeX without a browser or network.
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const test = require("node:test");
const vm = require("node:vm");

const directory = process.argv[2] || path.resolve(__dirname, "../assets/explainers");
const read = (name) => fs.readFileSync(path.join(directory, name), "utf8");
const html = read("pareto.html");
const katex = require(path.join(directory, "katex-0.16.22/katex.min.js"));

function demo({ standalone = false, fail = false } = {}) {
  const panel = { hidden: true, height: 0, getBoundingClientRect: () => ({ height: panel.height }) };
  const elements = {};
  for (const [, id] of html.matchAll(/ id="([^"]+)"/g)) {
    elements[id] = {
      setAttribute(name, value) { this[name] = String(value); },
      addEventListener(type, listener) { this[type] = listener; },
    };
  }
  elements.alpha.value = elements.alpha.defaultValue = html.match(/<input .*value="([^"]+)"/)[1];
  const site = { classList: { contains: (name) => name === "dark" && site.dark } };
  const host = {
    ownerDocument: { documentElement: site },
    classList: new Set(),
    style: { setProperty(key, value) { this[key] = value; } },
  };
  const preference = { matches: true, addEventListener(type, fn) { this[type] = fn; } };
  const window = {
    frameElement: standalone ? null : { closest: (s) => s === ".explainer-frame" && host },
    matchMedia: () => preference,
    addEventListener(type, fn) { this[type] = fn; },
  };
  const document = {
    documentElement: { classList: {
      add(name) { document[name] = true; },
      toggle(name, active) { document[name] = active; },
    } },
    querySelector: (s) => s === "main" && panel,
    getElementById: (id) => elements[id],
  };
  class Observer {
    constructor(fn) { this.fn = fn; }
    observe(target) { target.notify = this.fn; }
  }
  const context = vm.createContext({
    document, window, ResizeObserver: Observer, MutationObserver: Observer,
    katex: { render(tex, target) {
      if (fail) throw new Error("render failed");
      target.innerHTML = katex.renderToString(tex);
    } },
  });
  vm.runInContext(read("explainer.js"), context);
  const start = () => vm.runInContext(read("pareto.js"), context);
  if (fail) assert.throws(start, /render failed/);
  else start();
  return { ...elements, document, site, host, panel, preference };
}

test("the slider and reset update the curve, readout, MathML and description together", () => {
  const { alpha, curve, point, formula, description, reset, value } = demo();
  assert.equal(katex.version, "0.16.22");
  assert.equal(alpha.value, "1.16");
  const initial = curve.d;
  assert.match(formula.innerHTML, /class="katex-mathml"/);
  assert.match(formula.innerHTML, /class="katex-html"/);
  assert.match(formula.innerHTML, /0\.4475/);
  for (const a of [0.5, 1.5, 3]) {
    alpha.value = String(a);
    alpha.input();
    assert.notEqual(curve.d, initial);
    const probability = (2 ** -a).toFixed(4);
    assert.equal(value.textContent, a.toFixed(2));
    assert.equal(Number(point.cy), 166 - 140 * 2 ** -a);
    assert.ok(curve.d.includes("L154," + point.cy));
    assert.ok(formula.innerHTML.includes(`x^{-${a.toFixed(2)}}`));
    assert.ok(formula.innerHTML.includes(probability));
    assert.ok(description.textContent.includes(probability));
  }
  reset.click();
  assert.equal(curve.d, initial);
  assert.equal(alpha.value, "1.16");
  assert.match(formula.innerHTML, /0\.4475/);
});

test("the host waits for a measured panel, can shrink, and supplies the theme", () => {
  const { host, panel, site, document } = demo();
  assert.equal(panel.hidden, false);
  assert.equal(host.classList.has("is-ready"), false);
  for (const height of [421.4, 275, 390.1]) {
    panel.height = height;
    panel.notify();
    assert.equal(host.style["--explainer-height"], Math.ceil(height) + "px");
    assert.ok(host.classList.has("is-ready"));
  }
  for (const dark of [true, false]) {
    site.dark = dark;
    site.notify();
    assert.equal(document.dark, dark);
  }
});

test("standalone follows system theme and a failed render keeps the fallback", () => {
  const { document, preference } = demo({ standalone: true });
  assert.equal(document.dark, true);
  preference.matches = false;
  preference.change();
  assert.equal(document.dark, false);
  const { panel, host } = demo({ fail: true });
  assert.equal(panel.hidden, true);
  assert.equal(host.classList.has("is-ready"), false);
});
