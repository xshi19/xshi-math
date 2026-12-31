# Imported material notices

## KaTeX for native explainers

[KaTeX 0.16.22](https://github.com/KaTeX/KaTeX/releases/tag/v0.16.22)
provides the minified JavaScript and CSS in
[`assets/explainers/katex-0.16.22/`](assets/explainers/katex-0.16.22/).
The files came from [Verso's copy of the distribution](https://github.com/leanprover/verso/tree/304b8561790c50222551c937ce02928df0d5b445/vendored-js/katex).
The original JavaScript and CSS match the [upstream integrity hashes](https://github.com/KaTeX/KaTeX/blob/v0.16.22/docs/browser.md).
Copyright (c) 2013-2020 Khan Academy and other contributors.
The [MIT license](assets/explainers/katex-0.16.22/LICENSE) accompanies the
renderer. The stylesheet retains only the two font faces used by the demo.

The unmodified KaTeX_Main Regular and KaTeX_Math Italic WOFF2 fonts carry
the [SIL Open Font License 1.1](assets/explainers/katex-0.16.22/fonts/OFL.txt).
Copyright (c) 2009-2010 Design Science, Inc. and (c) 2014-2018 Khan Academy.
The build ships both licenses with the files.

## Incerto Batch 1

The following owner-controlled notes were adapted from `xshi19/incerto-wiki`
at revision `9717c9cf83aee18b47f423a14bce2f0d14bb8bcb`. The source files were read as
an approved Markdown export; no private Git history was imported. The owner
selected MIT for this material. The historical site-level CC-BY declaration
was not copied into `myst.yml`.

| Original path | Adapted file |
| --- | --- |
| `content/concepts/distributions/pareto.md` | [incerto-pareto.md](content/incerto-pareto.md) |
| `content/concepts/theorems/regular-variation.md` | [incerto-regular-variation.md](content/incerto-regular-variation.md) |
| `content/concepts/theorems/karamata.md` | [incerto-karamata.md](content/incerto-karamata.md) |
| `content/concepts/theorems/pareto-moment-existence.md` | [incerto-pareto-moment-existence.md](content/incerto-pareto-moment-existence.md) |
| `content/concepts/theorems/mean-excess-function.md` | [incerto-mean-excess-function.md](content/incerto-mean-excess-function.md) |
| `content/concepts/methods/hill-estimator.md` | [incerto-hill-estimator.md](content/incerto-hill-estimator.md) |
| `content/concepts/methods/extreme-value-index.md` | [incerto-extreme-value-index.md](content/incerto-extreme-value-index.md) |
| `content/concepts/distributions/generalized-pareto.md` | [incerto-generalized-pareto.md](content/incerto-generalized-pareto.md) |
| `content/concepts/methods/plug-in-tail-estimation.md` | [incerto-plug-in-tail-estimation.md](content/incerto-plug-in-tail-estimation.md) |

Adaptation changed navigation, made notation self-contained, replaced executable
cells with static calculations, retained scholarly references as ordinary links,
and removed claims of local Lean or simulation verification. Each adapted page
also carries the complete notice below in its rendered HTML and source download.
No external figures, datasets, substantial quotations, package implementation,
or SCoFT reading guides were included. Bibliographic links identify scholarly
sources; they do not transfer those works into this repository.

The original notice is retained verbatim:

MIT License

Copyright (c) 2023 xshi19

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

## Normix Theory Batch 1

Eight owner-controlled notes were adapted or rewritten from `xshi19/normix`
at revision `763bb3608920661a012cf089888d349fbf680aad`. The selected Markdown and the
root MIT license were read from the sibling checkout at that pin; no source
repository writes or Git-history import were made.

| Original path | Adapted file |
| --- | --- |
| `docs/theory/gig.md` | [normix-generalized-inverse-gaussian.md](content/normix-generalized-inverse-gaussian.md) |
| `docs/theory/gh.md` | [normix-generalized-hyperbolic.md](content/normix-generalized-hyperbolic.md) |
| `docs/theory/em_algorithm.md` | [normix-em-algorithm.md](content/normix-em-algorithm.md) |
| `docs/design/exponential_family.md` | [normix-exponential-family-core.md](content/normix-exponential-family-core.md) |
| `docs/design/mixtures.md` | [normix-mixture-architecture.md](content/normix-mixture-architecture.md) |
| `docs/design/why_not_gradient_descent.md` | [normix-why-not-gradient-descent.md](content/normix-why-not-gradient-descent.md) |
| `docs/tutorials/core/02_gh_family_tour.md` | [normix-gh-family-tour.md](content/normix-gh-family-tour.md) |
| `docs/tutorials/distributions/04_normal_mixtures.md` | [normix-normal-mixtures.md](content/normix-normal-mixtures.md) |

The adaptation preserves theory, aligns the mixing-variable conventions and
sufficient-statistic order, corrects the GIG scale/MGF and EM scaling formulas,
and qualifies existence, convergence, boundary, and numerical-performance claims.
Design and tutorial pages were rewritten as mathematical notes without class
layouts, constructor/fitter recipes, or executable Normix/JAX cells. Scholarly
references remain attributed citations or external links. No external figures,
notebook images, datasets, substantial scholarly quotations, PDFs, finance theory,
research gauges, or package implementation were included.

Each adapted page carries the complete notice below in its source and rendered
permission dropdown. Bibliographic links identify works that were not copied
into this repository. The original notice is retained verbatim:

MIT License

Copyright (c) 2020 xshi19

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

## Incerto Batch 2

The following owner-controlled notes were adapted from `xshi19/incerto-wiki`
at revision `9717c9cf83aee18b47f423a14bce2f0d14bb8bcb`. The source files were read as
an approved Markdown export; no private Git history was imported. The owner
selected MIT for this material. The historical site-level CC-BY declaration
was not copied into `myst.yml`.

| Original path | Adapted file |
| --- | --- |
| `content/concepts/theorems/pickands-balkema-de-haan.md` | [incerto-pickands-balkema-de-haan.md](content/incerto-pickands-balkema-de-haan.md) |
| `content/concepts/distributions/generalized-extreme-value.md` | [incerto-generalized-extreme-value.md](content/incerto-generalized-extreme-value.md) |
| `content/concepts/distributions/frechet.md` | [incerto-frechet.md](content/incerto-frechet.md) |
| `content/concepts/theorems/subexponentiality.md` | [incerto-subexponentiality.md](content/incerto-subexponentiality.md) |
| `content/concepts/methods/survival-tail-ratio.md` | [incerto-survival-tail-ratio.md](content/incerto-survival-tail-ratio.md) |
| `content/concepts/methods/max-to-sum-ratio.md` | [incerto-max-to-sum-ratio.md](content/incerto-max-to-sum-ratio.md) |
| `content/concepts/distributions/double-pareto.md` | [incerto-double-pareto.md](content/incerto-double-pareto.md) |
| `content/concepts/methods/tail-threshold-selection.md` | [incerto-tail-threshold-selection.md](content/incerto-tail-threshold-selection.md) |
| `content/concepts/methods/body-shoulder-tail.md` | [incerto-body-shoulder-tail.md](content/incerto-body-shoulder-tail.md) |

Adaptation changed navigation, made notation self-contained, replaced executable
cells with static calculations, retained scholarly references as ordinary links,
qualified endpoint, moment, and local-mixture assumptions, and removed claims
of local Lean or simulation verification. Each adapted page
also carries the complete notice below in its rendered HTML and source download.
No external figures, datasets, substantial quotations, package implementation,
or SCoFT reading guides were included. Bibliographic links identify scholarly
sources; they do not transfer those works into this repository.

The original notice is retained verbatim:

MIT License

Copyright (c) 2023 xshi19

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

## Incerto Batch 3

The following owner-controlled notes and concept indexes were adapted or rewritten
from `xshi19/incerto-wiki` at revision
`9717c9cf83aee18b47f423a14bce2f0d14bb8bcb`. Each approved source file was read from
its pinned Git blob and matched to the checkout. No private Git history was
imported. The owner selected MIT for this material; the historical site-level
CC-BY declaration was not copied into `myst.yml`.

| Original path | Adapted / rewritten file |
| --- | --- |
| `content/concepts/theorems/cramer-condition.md` | [incerto-cramer-condition.md](content/incerto-cramer-condition.md) |
| `content/concepts/theorems/generalized-central-limit-theorem.md` | [incerto-generalized-central-limit-theorem.md](content/incerto-generalized-central-limit-theorem.md) |
| `content/concepts/theorems/lln-failure.md` | [incerto-lln-failure.md](content/incerto-lln-failure.md) |
| `content/concepts/methods/iso-density-tail-geometry.md` | [incerto-iso-density-tail-geometry.md](content/incerto-iso-density-tail-geometry.md) |
| `content/concepts/distributions/tail-class-catalog.md` | [incerto-tail-class-catalog.md](content/incerto-tail-class-catalog.md) |
| `content/concepts/theorem-concepts.md` | [incerto-theorem-concepts.md](content/incerto-theorem-concepts.md) |
| `content/concepts/method-concepts.md` | [incerto-method-concepts.md](content/incerto-method-concepts.md) |
| `content/concepts/distribution-concepts.md` | [incerto-distribution-concepts.md](content/incerto-distribution-concepts.md) |

Adaptation made notation self-contained, rewrote links to flat stems, and replaced
seven executable cells with static arguments, formulas, and tables while retaining
their labels. The three concept indexes link to the imported notes and existing
Normix mixture/GH theory. The infinite-mean, stable-centering, and density-versus-
probability qualifications remain explicit. Each page carries the complete notice
below in its rendered dropdown and source download.
No external figures, datasets, substantial quotations, package implementation,
mixture/VG wiki bodies, or SCoFT reading guides were included. Bibliographic links
identify scholarly sources; those works were not copied into this repository.

The original notice is retained verbatim:

MIT License

Copyright (c) 2023 xshi19

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

## Normix Theory Batch 2

Five owner-controlled notes were adapted or rewritten from `xshi19/normix`
at revision `763bb3608920661a012cf089888d349fbf680aad`. The selected Markdown and root
MIT license were read from the sibling checkout and verified against the pinned
Git blobs. No source repository writes or Git-history import were made.

| Original path | Adapted file |
| --- | --- |
| `docs/theory/online_em.md` | [normix-online-em.md](content/normix-online-em.md) |
| `docs/theory/factor_analysis.md` | [normix-factor-analysis.md](content/normix-factor-analysis.md) |
| `docs/theory/shrinkage.md` | [normix-shrinkage.md](content/normix-shrinkage.md) |
| `docs/theory/varentropy.md` | [normix-varentropy.md](content/normix-varentropy.md) |
| `docs/design/em_framework.md` | [normix-em-framework.md](content/normix-em-framework.md) |

The four theory adaptations retain sequential updates, factor-analysis
derivations, penalized EM, and information-quantity formulas. The fifth note
rewrites the EM design as sufficient-statistic aggregation and Bregman-shrinkage
mathematics; it was not folded into the other pages. The adaptation aligns
Batch 1 notation and qualifies convergence, feasibility, and joint-versus-marginal
claims. Scholarly references remain attributed links; no substantial scholarly
quotations, figures, datasets, PDFs, finance theory, tutorials, API bodies,
research notes, or package implementation were included.

Each adapted page carries the complete notice below in its source and rendered
permission dropdown. The original notice is retained verbatim:

MIT License

Copyright (c) 2020 xshi19

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

## Incerto final migration

The [complete manifest](docs/plan/migration-manifest.csv) and
[final record](docs/records/incerto-wiki-final-migration.md) identify the remaining
owner-controlled material adapted from `xshi19/incerto-wiki` at revision
`9717c9cf83aee18b47f423a14bce2f0d14bb8bcb`: reading guides, empirical examples,
graph UI/generator, Python helpers/tests/demos, historical records, and the
contained Lean prototype. Copyright (c) 2023 xshi19. The full MIT permission
notice under Incerto Batch 1 above applies to these imports. Each new public
note also carries that notice. Scholarly citations identify sources without
transferring any book text or figures. The archive contains no source book.

The two snapshots have separate rights: Amazon CC0 and NYC Open Data reuse
terms. See [data/incerto/README.md](data/incerto/README.md) for attribution,
source ids, source access dates, and the offline review limit. S&P/legacy
restricted or undocumented datasets and output-heavy notebooks are excluded.
