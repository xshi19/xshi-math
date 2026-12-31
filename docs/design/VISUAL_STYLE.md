# Incerto Wiki Visual Style

Maintainer: Xiang Shi
Last updated: 2026-12-31

This document turns the theme sentence in `DESIGN.md` into concrete visual
rules for Phase 4:

> Clean mathematical notes on good paper: readable, calm, print-aware, and
> visually restrained.

The site should feel like a careful set of mathematical lecture notes, not a
dashboard, magazine, or product landing page. Figures, tables, widgets, and
navigation are evidence and orientation. They should not compete with the
mathematics.

## 1. Global Principles

1. **Reading first.** The default page should be comfortable for long-form
   proof and explanation. Visual elements should clarify the page, not decorate
   it.
2. **Warm paper, dark ink.** Avoid pure white backgrounds and cool gray UI.
   Use warm neutrals, quiet borders, and high-contrast text.
3. **One accent, sparingly.** Ink blue is the primary accent for links,
   active navigation, and key reference marks. It should stay rare enough to
   remain meaningful.
4. **Mathematical honesty.** Plots must show scale, uncertainty, truncation,
   sample size, and model assumptions when those details affect the claim.
5. **Static first, interactive second.** Give each interactive plot a
   Matplotlib image of its default state.
6. **Print is a first-class output.** A printed page should preserve the
   argument, figures, tables, code, citations, and captions without navigation
   clutter.

## 2. Design Tokens

These tokens are the source of truth for CSS, Matplotlib themes, tables, and
widgets.

| Token | Value | Use |
| ----- | ----- | --- |
| `paper` | `#F5F4ED` | Page background |
| `surface` | `#FAF9F5` | Figure panels, code blocks, compact widgets |
| `sand` | `#E8E6DC` | Subtle fills and plot grid lines |
| `rule` | `#D8D4C8` | Borders, dividers, table rules |
| `ink` | `#141413` | Primary text and dark plot strokes |
| `muted` | `#6B6A64` | Secondary text, ticks, inactive navigation |
| `accent` | `#1B365D` | Links, active navigation, primary plot series |
| `accent_light` | `#2D5A8A` | Hover states and secondary link emphasis |
| `green` | `#28724F` | Empirical tail quantities, positive stable signals |
| `umber` | `#8F5A2A` | Alternative model series, warnings with low severity |
| `brick` | `#9B3A34` | Caveats, high-risk thresholds, failed assumptions |
| `violet` | `#6D597A` | Additional categorical series |
| `teal` | `#2F6F73` | Additional categorical series |
| `gold` | `#A98324` | Highlight bands or finite-sample caution |

Use color as a secondary channel. Important distinctions should also use text,
line style, marker shape, facet, or ordering.

## 3. Typography

### Website

- Body font: Charter, Georgia, Palatino, serif, with CJK serif fallbacks.
- Code font: JetBrains Mono, Fira Code, SF Mono, Consolas, Monaco, monospace.
- Body size target: 17px to 18px on desktop, with line height around 1.58.
- Reading measure: roughly 68 to 78 characters for prose.
- Heading weight: medium, not heavy. Avoid synthetic bold.
- Letter spacing: normal. Do not use negative letter spacing.
- Math should inherit the calm text scale; avoid oversized display equations
  unless the equation is the page's central object.

### Figures

Matplotlib should use a serif family close to the site:

```python
font.family: serif
font.serif: Charter, Georgia, Palatino Linotype, Palatino, DejaVu Serif
mathtext.fontset: dejavuserif
```

Recommended sizes:

| Element | Size |
| ------- | ---- |
| Figure title | 12.5 pt |
| Axis label | 10.5 pt |
| Tick label | 9 pt |
| Legend text | 9 pt |
| Annotation | 9 pt |

Prefer captions and surrounding prose for interpretation. Figure titles should
name the object being shown, not try to carry the whole conclusion.

## 4. Python Figures

### Library Choice

Matplotlib remains the static plotting layer for the site, including print
and the default images for interactive plots. The no-libraries default in
[section 6](#6-interactive-widgets) applies only to interactive components.

Seaborn may be used later for statistical plots if it buys real clarity, but it
should not become a required dependency only for styling. If Seaborn is added,
it must inherit the Incerto tokens through `rc` settings rather than imposing a
separate visual system.

### Theme API

Use the [shared figure helpers](../../src/math/incerto/figures.py) for
static plots and fallback images.

```python
from xmath.incerto.figures import set_theme, style_axes, savefig

set_theme()
```

`set_theme()` sets Matplotlib `rcParams`. Use `style_axes(ax)` on existing axes
and `savefig(fig, path)` for consistent DPI, face color and bounding box settings.

### Figure Geometry

| Use case | Size |
| -------- | ---- |
| Single concept plot | `(6.4, 3.8)` |
| Two-panel comparison | `(8.0, 3.8)` |
| Three-panel empirical diagnostic | `(10.5, 3.6)` |
| Tall explanatory plot | `(6.4, 4.6)` |

Use compact figures. A figure should fit inside the reading flow without
feeling like a slide.

Save defaults:

- `dpi=144` for notebook display.
- `dpi=200` or `300` for static exported PNGs when raster output is needed.
- SVG is preferred for simple line plots.
- PNG is acceptable for dense scatter, image-like output, or backend limits.
- Figure and axes face color: `surface`.
- Do not export with a pure white background unless required by a journal or
  external format.

### Color Cycle

Default cycle:

1. `accent` - `#1B365D`
2. `green` - `#28724F`
3. `umber` - `#8F5A2A`
4. `violet` - `#6D597A`
5. `teal` - `#2F6F73`
6. `brick` - `#9B3A34`
7. `gold` - `#A98324`
8. `muted` - `#6B6A64`

For more than six series, prefer facets, small multiples, direct labels, or
line styles over adding more colors.

### Lines, Markers, and Bands

| Element | Default |
| ------- | ------- |
| Primary line | 2.0 pt |
| Secondary line | 1.4 pt |
| Reference/asymptotic line | 1.0 pt, dashed |
| Highlight threshold | 1.2 pt, dotted or dashed |
| Marker size | 4.0 pt |
| Marker edge width | 0.7 pt |
| Confidence/uncertainty band | same hue, alpha 0.14 to 0.20 |
| Scatter alpha | 0.65 to 0.85 |

Use line style for semantics:

- Solid: observed or primary quantity.
- Dashed: model approximation or asymptotic reference.
- Dotted: threshold, cutoff, or diagnostic guide.
- Thin gray: neutral reference line.

### Axes and Grids

- Hide top and right spines by default.
- Use warm muted left and bottom spines.
- Prefer y-axis major grids only.
- Use x-axis grids only when they help read log-scale or threshold plots.
- Grid color: `sand`; grid line width: 0.8 pt.
- Tick color: `muted`; tick labels remain readable, not pale.
- Do not box every plot unless the bounded rectangle carries meaning.
- Use log scales for survival, rank-size, and tail diagnostics when appropriate.
  Label the scale clearly.
- Prefer direct labels over legends for one to three series. Use compact,
  borderless legends when direct labels would clutter the plot.

### Heavy-Tail Plot Semantics

The same visual roles should mean the same thing across pages:

- Survival or tail probability: `accent`.
- Empirical tail or sample path: `green`.
- Asymptotic reference: dashed `muted` or dashed `accent`.
- Finite-sample caution region: translucent `gold`.
- Failure zone, divergent moment, or invalid assumption: `brick`.
- Threshold parameter such as `u` or `k`: dotted `umber` or `muted`.

Whenever a figure depends on simulation, the page should state the sample size,
seed when relevant, and distribution parameters near the figure or in the code
cell.

### Captions and Annotations

Each figure should answer three questions:

1. What is being plotted?
2. Which scale and parameters are being used?
3. What should the reader notice?

Use annotations sparingly. A single well-placed label is better than a legend
plus a long caption plus repeated prose.

## 5. Tables and DataFrames

### When to Use Tables

Use tables for exact values, definitions, parameter comparisons, and compact
diagnostics. Use figures for shape, slope, instability, and trend.

### Markdown Tables

Hand-authored Markdown tables are preferred for stable conceptual material:
notation, assumptions, theorem comparisons, and reading guide maps.

Rules:

- Keep tables narrow: usually 2 to 4 columns, rarely more than 6.
- Left-align text columns.
- Right-align numeric columns when Markdown allows it.
- Do not put full paragraphs in cells. Move prose below the table when needed.
- Avoid repeated links in every row if a short page note would suffice.
- Use a table caption or lead-in sentence for anything referenced later.

### Code-Generated Tables

For generated numerical output:

- Round deliberately. Use 3 to 4 significant digits unless more precision is
  essential.
- Prefer scientific notation for tail probabilities and very large values.
- Include units, distribution parameters, and sample size in column names or
  nearby prose.
- Do not show raw DataFrame indexes unless the index is meaningful.
- Keep rows short enough for mobile. Show a compact summary and link to data or
  code for longer outputs.
- Avoid color gradients as the primary meaning. If a styled DataFrame uses
  color, the same information must be visible in numbers or labels.

If pandas becomes part of a page, prefer explicit formatting:

```python
display(
    df.style.format({
        "probability": "{:.3e}",
        "estimate": "{:.3f}",
    })
)
```

Do not rely on pandas' default HTML styling for final pages.

### Table Styling

- Background: transparent or `surface`.
- Header: `surface`, medium weight, bottom border with `rule`.
- Cell borders: horizontal rules only by default.
- Zebra striping: off by default; use very subtle `sand` striping only for
  wide scan-heavy tables.
- Numeric cells: tabular figures where CSS support allows.
- Mobile: allow horizontal scrolling rather than shrinking text into
  unreadability.
- Print: keep header rows visible and avoid breaking small tables across pages
  when possible.

## 6. Interactive Widgets

Use interaction when changing a parameter helps the reader see its effect.
Use static small multiples when readers need to compare several states at once.
Build interactive components with native HTML, CSS, JavaScript and SVG by
default, without libraries, including chart libraries. Use the local, pinned
KaTeX renderer for mathematics. Keep assets local and avoid hidden requests.

### Embedding and fallback

Use the [Pareto example](../../content/incerto-pareto.md) as the template.
Copy its [standalone page](../../assets/explainers/pareto.html) and
[plot script](../../assets/explainers/pareto.js). Keep the shared stylesheet,
frame script and relative asset links. Add local font faces and their
licenses if a new formula needs more than the two bundled faces.
The [site build](../../scripts/build_sites.py) stages the explainer directory
and `math.css` in Incerto. For a different subsite, call
`stage_explainer_assets` with that subsite's output directory.

- In MyST, give the iframe a descriptive title, the class `explainer-frame`
  and 100% width. Use the subsite's public base in the frame URL so links
  work with or without a trailing slash. Follow the iframe immediately with
  an `explainer-fallback` image and meaningful alt text.
- Generate the default image with Matplotlib, as in the
  [Pareto script](../../demos/incerto/pareto_explainer.py). Show it in print,
  without JavaScript and whenever the frame fails to load. Hide controls in print.
- In the frame, call `showExplainer()` after the first successful render.
  The shared script sizes MyST's wrapper from the panel's measured height
  and tracks the parent page's `html.dark` class. Never fix the frame height.
  Use the colors and font stacks in [math.css](../../assets/styles/math.css)
  in both documents.

### Controls

| Control | Use |
| ------- | --- |
| Slider | Numeric parameters such as alpha, threshold, sample size |
| Stepper or numeric input | Exact values that readers may want to reproduce |
| Toggle or checkbox | Binary options such as log scale or show reference line |
| Segmented control | Mutually exclusive modes with 2 to 4 choices |
| Select menu | Longer option sets such as distribution family |
| Button with icon or short label | Reset, rerun, pause, export |

Put controls **below the figure** at every width, never above it or beside it.
This keeps a reader's hand clear of the plot on a phone. Choose meaningful
ranges and match defaults to the example in the prose. Include a reset
control for any widget with multiple stateful controls.

- Reserve figure space with CSS `aspect-ratio`. Keep axes, labels and controls
  stable while the reader changes a value.
- Preserve page scrolling and pinch zoom. Limit `touch-action` to the gestures
  each control needs, such as `pan-y pinch-zoom` for a horizontal slider.
  Use `button { touch-action: manipulation; }` to suppress double-tap zoom.
- For custom drags, call `element.setPointerCapture(event.pointerId)` on
  `pointerdown` and handle cancellation and loss of capture.
- Label native controls, preserve visible keyboard focus and provide a
  keyboard equivalent for each gesture. Make targets at least 32px, preferably
  36px to 40px. Give the figure a text description and expose changing values
  to screen readers.

### Motion and rendering

- Never autoplay. Let a button or slider start the explanation and provide
  a pause control for animations. Respect reduced motion. Use
  `IntersectionObserver` to pause offscreen and resume only if the reader had
  left the animation playing.
- Prefer CSS or the Web Animations API over a per-frame
  `requestAnimationFrame` loop. Move expensive computations to Web Workers.
- Prefer HTML and SVG. If canvas is necessary, set its pixel dimensions to
  its CSS dimensions times `window.devicePixelRatio`. Redraw immediately
  after each resize. Watch the current resolution with `window.matchMedia`,
  renew the query when the ratio changes, and resize and redraw again.
  Use `OffscreenCanvas` for heavy drawing in a worker.

Check keyboard navigation, the accessibility tree and screen-reader output.
Test narrow screens, both themes, reduced contrast, color vision deficiencies
and blurred vision. Check paint flashing for unnecessary repaints. Profile
motion at 4× CPU slowdown with a 60 fps target. The developer tools' live
frame counter can distort the result.

### Visual Style

- Background: `surface`.
- Use one panel and avoid nested cards.
- Border: 1px solid `rule`.
- Border radius: 6px to 8px.
- Shadow: none.
- Active control: `accent`.
- Warning state: `umber` or `brick`, with text explanation.
- Labels: short, mathematical, and close to the control.

## 7. Website Chrome

### Page Layout

- Main content should be visually dominant.
- Left navigation is persistent on desktop and collapsible on mobile.
- Right table of contents is secondary and should never compete with prose.
- The content column should keep a readable measure even on wide screens.
- Page sections should feel like one document, not a stack of cards.

### Left Menu

- Organize around the durable information architecture:
  Reference, Concepts, Reading Guides, and Project Design.
- Keep section labels short.
- Use a thin accent mark or subtle background for the active page.
- Avoid icons unless they carry real navigational value.
- Do not use heavy boxes around every navigation item.
- Collapsed groups should retain enough context to show where the reader is.

### Right Table of Contents

- Show h2 and h3 headings by default.
- Avoid deep h4 nesting in the chrome.
- Use muted text for inactive entries and `accent` for the active entry.
- Keep it sticky on desktop.
- Hide it on narrow screens.

### Search

- Search should be present but visually quiet.
- Place it in the top chrome where the theme expects it.
- Use a simple label or placeholder, such as "Search".
- Results should emphasize page title, section path, and a short excerpt.
- Do not make search look like the primary action on a mathematical page.

### Links and Cross-References

- Use `accent` for links.
- Use underline or a subtle bottom border for body links when contrast alone is
  not enough.
- Keep visited links close to the same hue to avoid visual noise.
- Cross-reference badges, if added later, should be small and textual.

### Admonitions, Proofs, and Code

- Proofs and definitions should use quiet rules and typography, not bright
  colored boxes.
- Warnings and caveats may use `umber` or `brick`, but with restrained fills.
- Code blocks should use `surface`, a thin `rule` border, and the code font.
- Output blocks should be visually distinct from input code but not flashy.
- Copy buttons should be small and low-contrast until hovered or focused.

## 8. Print Rules

The print stylesheet should:

- Hide navigation, search, widget controls, and nonessential chrome.
- Preserve title, headings, equations, captions, code, tables, and references.
- Avoid page breaks inside small figures, tables, proof boxes, and code blocks.
- Use white or near-white backgrounds for ink economy.
- Preserve link URLs only when useful, such as references and external links.
- Keep figures legible in grayscale.
- Ensure color-coded claims also have labels, line styles, or captions.

Representative print checks should include:

- A distribution concept page with a plot.
- A theorem page with proof and equations.
- An empirical example with a multi-panel figure and numerical output.
- A reading guide with multiple tables.

## 9. Implementation Targets

Phase 4 should implement this document through small, reviewable pieces:

1. Use `assets/styles/math.css` for site chrome, tables, code blocks,
   admonitions, widgets, and print.
2. Keep Matplotlib styling in `src/math/incerto/figures.py`.
3. Update existing content figures to call the shared helper.
4. Add table and DataFrame CSS for MyST-rendered outputs.
5. Supply Matplotlib fallbacks for interactive plots and a static reading
   path for interactive navigation.
6. Verify representative pages in browser and print/PDF output.

Keep Seaborn and pandas optional for static figures and tables. Follow
[section 6](#6-interactive-widgets) for interactive components.
