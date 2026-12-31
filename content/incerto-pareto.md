---
title: Pareto Distribution
options:
  concept:
    id: pareto
    type: distribution
    prerequisites: []
    special_case_of: [regular-variation]
    applications: [pareto-moment-existence, hill-estimator]
    tags:
      - fat-tails
      - power-law
---

## Overview

How quickly does the chance of a large observation fall as we raise the
threshold? The Pareto law models a positive quantity above a lower cutoff.
Its tail exponent $\alpha$ controls that rate: smaller exponents give more
probability to very large observations. Doubling any threshold in its support
multiplies the survival probability by $2^{-\alpha}$.

Basic probability and integration are enough for this page. A survival
probability means $\mathbb P(X>x)$. The formulas below define the CDF $F$,
density $f$, and quantile $Q$; the survival table illustrates the exponent.

(pareto-definition)=
## Definition and formula summary

Let $X$ be a positive random variable with lower cutoff $x_m>0$ and tail
exponent $\alpha>0$.  The Pareto Type I distribution is defined by

$$
\bar F(x)=\mathbb P(X>x)=
\begin{cases}
1, & x < x_m,\\
\left(\frac{x_m}{x}\right)^\alpha, & x\ge x_m.
\end{cases}
$$

For $x\ge x_m$, the CDF, density, and quantile function are

$$
F(x)=1-\left(\frac{x_m}{x}\right)^\alpha,
\qquad
f(x)=\alpha x_m^\alpha x^{-(\alpha+1)},
\qquad
Q(q)=x_m(1-q)^{-1/\alpha},\quad 0<q<1.
$$

The exact Pareto tail is [regularly varying](./incerto-regular-variation.md)
with index $-\alpha$.  Its raw moment of order $p>0$ exists exactly when
$p<\alpha$:

$$
\mathbb E[X^p]=\frac{\alpha x_m^p}{\alpha-p},\qquad p<\alpha.
$$

In particular,

$$
\mathbb E[X]=\frac{\alpha x_m}{\alpha-1},\qquad \alpha>1,
$$

and

$$
\operatorname{Var}(X)
=\frac{\alpha x_m^2}{(\alpha-1)^2(\alpha-2)},\qquad \alpha>2.
$$

Thus the mean exists only for $\alpha>1$, and a finite variance exists only
for $\alpha>2$. Here $p$ is the moment order and $q$ is the quantile level.

## Shape and tail intuition

(pareto-survival-scale)=
Above its lower cutoff, the Pareto law has no characteristic upper scale.  Once
both thresholds lie in the Pareto tail, multiplying the threshold by a fixed factor changes the exceedance
probability by a fixed power:

:::{prf:proposition} Exact Pareto survival scaling
:label: prop-pareto-survival-scaling

Let $X$ have a Pareto Type I law with $x_m>0$ and $\alpha>0$, and write
$\bar F(x)=P(X>x)$. For every $t>0$ and $x\ge x_m$ with $tx\ge x_m$,

$$
\frac{\bar F(tx)}{\bar F(x)}=t^{-\alpha},\qquad t>0,\; x\ge x_m,\; tx\ge x_m.
$$
:::

:::{prf:proof}
Substitute $\bar F(tx)=(x_m/(tx))^\alpha$ and
$\bar F(x)=(x_m/x)^\alpha$, and cancel the common positive factor.
:::

Smaller $\alpha$ gives a larger exceedance probability at every $x>x_m$.
The consequences for sums depend on whether the sample size or the exceedance
threshold grows; moment existence also depends on the moment order.

The density also shows how the distribution piles mass near the lower cutoff
while leaving a long right tail. Its values and scaling make this explicit.

(pareto-density-plot)=
At the cutoff, $f(x_m)=\alpha/x_m$. For $x\ge x_m$,

$$
\frac{f(2x)}{f(x)}=2^{-(\alpha+1)}.
$$

This density exponent differs by one from the survival exponent.

Larger $\alpha$ concentrates more mass near $x_m$ and makes
the density decay faster.  Smaller $\alpha$ keeps more visible mass far from the
cutoff.

```{figure} ../assets/figures/incerto/pareto-card.svg
:name: pareto-distribution-card
:alt: Three stacked panels show Pareto densities and CDFs on linear axes and straight survival lines on log-log axes, with the lower cutoff at one marked.

Exact Pareto laws with $x_m=1$ and $\alpha=0.8,1.5,3$.
Dotted vertical lines mark the lower support boundary. Larger exponents
concentrate more density near $1$. For $x\ge1$, the log-log survival slope
is $-\alpha$, while the density exponent is $-(\alpha+1)$; below the
cutoff, survival is one. The last panel uses positive thresholds and a
lower visible probability of $10^{-8}$.
```

The card uses [`pareto_type1`](incerto-api-reference.md#api-pareto-type1).
Regenerate it with `uv run python demos/incerto/distribution_cards.py`.

## Power-law survival

Survival probabilities are usually more revealing than densities for fat-tail
work.  For an exact Pareto law,

$$
\bar F(x)=x_m^\alpha x^{-\alpha},\qquad x\ge x_m,
$$

so a log-log survival plot is a straight line with slope $-\alpha$:

$$
\log \bar F(x)=\alpha\log x_m-\alpha\log x.
$$

(pareto-survival-plot)=
For $x_m=1$, the survival values are powers of the threshold:

| Tail exponent $\alpha$ | $\bar F(1)$ | $\bar F(2)$ | $\bar F(4)$ |
| --- | --- | --- | --- |
| $0.8$ | $1$ | $2^{-0.8}$ | $2^{-1.6}$ |
| $1.5$ | $1$ | $2^{-1.5}$ | $2^{-3}$ |
| $3$ | $1$ | $2^{-3}$ | $2^{-6}$ |

These survival functions trace straight lines on log-log axes because each is
an exact power. The heaviest tail has the shallowest line.

The same scaling appears numerically. For a fixed multiplier $t>0$, the
ratio $\bar F(tx)/\bar F(x)$ depends only on $t$, provided both
$x\ge x_m$ and $tx\ge x_m$, as proved in [](#prop-pareto-survival-scaling).

(pareto-survival-ratio-check)=
For example, with $\alpha=1.16$, doubling any threshold in the support
multiplies survival by $2^{-1.16}\approx0.4475$. This is a direct evaluation
of the scaling identity, not an empirical estimate.

With $x_m=1$, the dot marks the survival probability at $x=2$ on linear
axes. Vary $\alpha$ to see how far the dot falls as the tail gets lighter.

:::{iframe} /math/incerto/assets/explainers/pareto.html
:class: explainer-frame
:title: Pareto survival as the tail exponent changes
:width: 100%
:::

:::{image} ../assets/explainers/pareto.svg
:class: explainer-fallback
:alt: With cutoff 1 and exponent 1.16, Pareto survival falls from 1 at threshold 1 to about 0.4475 at threshold 2 and 0.2003 at threshold 4.
:::

## Moment thresholds

For a positive moment order $p$, the exact Pareto formula is

$$
\mathbb E[X^p]=\frac{\alpha x_m^p}{\alpha-p}\quad (p<\alpha),
$$

and the moment is infinite for $p\ge\alpha$. The
[Pareto moment theorem](./incerto-pareto-moment-existence.md) gives the direct
integration proof and the truncated-moment formulas and table. Truncation
makes each truncated population moment finite: raising the upper cutoff reveals
whether it approaches a limit, grows logarithmically at $p=\alpha$, or grows
as a power for $p>\alpha$.

For a general [regularly varying tail](./incerto-regular-variation.md),
$\bar F(x)=x^{-\alpha}L(x)$, the boundary $p=\alpha$ depends on $L$.
[Karamata's theorem](./incerto-karamata.md) explains this distinction; the
exact Pareto boundary always diverges.

The moment-existence thresholds give a concrete example:

(pareto-stat-check)=
With $x_m=1$ and $\alpha=1.16$, the mean is
$1.16/(1.16-1)=7.25$ and the second raw moment is infinite; the variance
is therefore infinite.

For simulation, inverse transform sampling gives

$$
X=x_m U^{-1/\alpha},\qquad U\sim\operatorname{Uniform}(0,1).
$$

When $x_m$ is known and the observations are independent and identically
distributed exact Pareto draws, the maximum-likelihood estimator is

$$
\widehat\alpha=\frac{n}{\sum_{i=1}^n\log(X_i/x_m)}.
$$

This formula requires a positive denominator, which holds almost surely under
the continuous model. If every observation equals $x_m$, the likelihood has
no finite maximizer; it increases as $\alpha\to\infty$.

This estimator is not a license to fit an exact Pareto from the sample minimum:
empirical tail thresholds are rarely known and must be diagnosed separately.

The [symmetric shifted double Pareto model](./incerto-double-pareto.md)
extends the tail construction to signed observations.

(pareto-threshold-quantities)=
## Exceedance probability and exceedance size

:::{prf:proposition} Exact Pareto excess law and conditional means
:label: prop-pareto-threshold-excess

Let $X$ have a Pareto Type I law with $x_m>0$ and $\alpha>0$.
For every $u\ge x_m$ and $y\ge0$,

$$
P(X-u>y\mid X>u)=\left(1+\frac yu\right)^{-\alpha}.
$$

This is a generalized Pareto survival with shape $\xi=1/\alpha$ and
scale $u/\alpha$. If $\alpha>1$, its conditional means are

$$
e(u)=\mathbb E[X-u\mid X>u]=\frac{u}{\alpha-1},\qquad
\mathbb E[X\mid X>u]=\frac{\alpha u}{\alpha-1},\quad \alpha>1.
$$

Both expectations are infinite for $0<\alpha\le1$.
:::

:::{prf:proof}
Cancellation gives
$P(X-u>y\mid X>u)=\bar F(u+y)/\bar F(u)=(1+y/u)^{-\alpha}$.
Integrating this survival over $y\ge0$ gives $u/(\alpha-1)$ when
$\alpha>1$ and infinity otherwise. Adding $u$ gives the conditional mean.
:::

The [generalized Pareto](incerto-generalized-pareto.md) law here is exact at
every $u\ge x_m$; no limiting approximation is required.
The first expectation is the
[mean excess](incerto-mean-excess-function.md); the second includes the
threshold itself. In particular, their ratio to $u$ is different.

We also prove the distinction between tail probability and tail contribution
to the mean.

:::{prf:proposition} Tail contribution to a nonnegative mean
:label: prop-pareto-tail-contribution

For any nonnegative random variable $X$ and $u\ge0$, with
$\bar F(v)=P(X>v)$,

$$
\mathbb E[X\mathbf1_{\{X>u\}}]
=u\bar F(u)+\int_u^\infty\bar F(v)\,dv.
$$

The equality holds in the extended nonnegative reals, including atoms at
$u$.
:::

:::{prf:proof}
Use the pointwise identity
$X\mathbf1_{\{X>u\}}=u\mathbf1_{\{X>u\}}+(X-u)_+$ and apply
Tonelli's theorem to $(X-u)_+=\int_u^\infty\mathbf1_{\{X>v\}}\,dv$.
:::

For Pareto with $\alpha>1$ and $u\ge x_m$ it becomes
$\bar F(u)\alpha u/(\alpha-1)$. For $\alpha=3/2$, $x_m=1$, and $u=4$,
the probability is $1/8$, the mean excess is $8$, the conditional mean is
$12$, and the tail contribution is $3/2$. Replacing that contribution by
$u\bar F(u)=1/2$ would discard the entire excess integral.

Use [`pareto_tail_quantities`](incerto-api-reference.md#api-pareto-tail-quantities).

:::{dropdown} Code

```python
from xmath.incerto.glossary import pareto_tail_quantities

for alpha in (1, 1.5, 3):
    print(f"alpha={alpha:.4g}")
    for name, value in pareto_tail_quantities(alpha, x_m=1, threshold=4).items():
        print(f"  {name}: {value:.4g}")
```

**Output**

```text
alpha=1
  log_survival: -1.386
  mean_excess: inf
  conditional_mean: inf
  tail_first_moment: inf
alpha=1.5
  log_survival: -2.079
  mean_excess: 8
  conditional_mean: 12
  tail_first_moment: 1.5
alpha=3
  log_survival: -4.159
  mean_excess: 2
  conditional_mean: 6
  tail_first_moment: 0.09375
```
:::



These definitions clarify SCoFT v4 §2.2.4, pp. 10–11, and §§2.2.23–24,
pp. 17–18 [@taleb2025scoftv4]. The exact Pareto calculation here does not
classify arbitrary tails from a finite mean-excess plot. Reproduce it with
`uv run python demos/incerto/glossary_worked_cases.py`; the script also reports
the infinite-mean cases without replacing infinity by a finite cutoff.

(pareto-known-cutoff-likelihood)=
## Why the known-cutoff likelihood formula needs conditions

We prove the estimator stated above with its support and boundary conditions.

:::{prf:proposition} Maximum likelihood with a known Pareto cutoff
:label: prop-pareto-known-cutoff-likelihood

In the iid Pareto Type I model with known $x_m>0$ and parameter
$\alpha\in(0,\infty)$, let $n\ge1$ and let the observed values satisfy
$x_i\ge x_m$. If $\sum_{i=1}^n\log(x_i/x_m)>0$, the unique likelihood
maximizer is
$\widehat\alpha=n/\sum_{i=1}^n\log(x_i/x_m)$.
If the sum is zero, all observations equal $x_m$ and there is no finite
maximizer: the likelihood increases without bound as $\alpha\to\infty$.
:::

:::{prf:proof}
Up to terms independent of $\alpha$, the log likelihood $\ell$ and its
derivatives are

$$
\begin{aligned}
\ell(\alpha)&=n\log\alpha-\alpha\sum_{i=1}^n\log(x_i/x_m)+\text{constant},\\
\ell'(\alpha)&=\frac n\alpha-\sum_{i=1}^n\log(x_i/x_m),\\
\ell''(\alpha)&=-\frac n{\alpha^2}<0.
\end{aligned}
$$

If $\sum_{i=1}^n\log(x_i/x_m)>0$, the unique maximizer is
$n/\sum_{i=1}^n\log(x_i/x_m)$. If the sum is zero, every observation equals
$x_m$ and $\ell$ increases without bound as $\alpha\to\infty$.
:::

Observations below $x_m$ are outside this model's support. A threshold
estimated from the same sample changes the problem; this proof supplies
no guarantee for that fit.

## Sums and moment orders

Let $X_1,X_2,\ldots$ be iid Pareto Type I variables with the same
$\alpha>0$ and $x_m>0$, and put $S_n=\sum_{i=1}^nX_i$ and
$M_n=\max_{1\le i\le n}X_i$. For a growing sample, the
[max-to-sum ratio](./incerto-max-to-sum-ratio.md) has three regimes:

- If $\alpha>1$, then $M_n/S_n\to0$ almost surely. The linked
  finite-mean proof gives $S_n/n\to\mathbb E[X]>0$ and $M_n/n\to0$
  almost surely, so their quotient tends to zero.
- If $0<\alpha<1$, then $M_n/S_n\xrightarrow{d}R_\alpha$, where
  $R_\alpha$ has a nondegenerate distribution on $(0,1)$. In particular,
  the ratio does not tend to zero in probability, nor does it tend to one.
  This limit theorem is cited rather than proved here
  [@darling1952influence, Theorem 5.1].
  [Kevei and Mason (2014), p. 632](https://alea.impa.br/articles/v11/11-30.pdf#page=2)
  restate the iid result and give the corresponding sum/maximum limit law;
  our ratio is its reciprocal.
- If $\alpha=1$, the mean is infinite but $M_n/S_n\to0$ in probability.
  More precisely, $M_n/(x_m n)$ is bounded in probability and
  $S_n/(x_m n\log n)\to1$ in probability. The calculation below proves
  these exact-Pareto assertions; it does not assert almost-sure convergence
  of the ratio.

For every $\alpha>0$, a different limit holds when the integer $n\ge1$
is fixed and the threshold grows:

$$
\mathbb P(S_n>x)\sim\mathbb P(M_n>x)
\sim n\mathbb P(X>x),\qquad x\to\infty.
$$

This is the [subexponential](./incerto-subexponentiality.md) rare-event
statement: a fixed-size sum exceeds a sufficiently high threshold mainly when
one summand exceeds it. It holds even when $\alpha>1$ and the largest share
vanishes along growing samples. For moments, the separate exact criterion is
$\mathbb E[X^p]<\infty$ if and only if $p<\alpha$, for $p>0$, as proved in
[Pareto Moment Existence](./incerto-pareto-moment-existence.md).

### Exact-Pareto boundary calculation

We prove the two normalizations used above for $\alpha=1$.

:::{prf:proposition} Maximum and sum at Pareto exponent one
:label: prop-pareto-exponent-one-boundary

Let $X_1,X_2,\ldots$ be iid Pareto Type I variables with cutoff $x_m>0$
and exponent $\alpha=1$. Set $S_n=\sum_{i=1}^nX_i$ and
$M_n=\max_{1\le i\le n}X_i$. Then, for every $z>0$,

$$
P\!\left(\frac{M_n}{x_m n}\le z\right)\longrightarrow e^{-1/z},
\qquad
\frac{S_n}{x_m n\log n}\xrightarrow{P}1,
\qquad
\frac{M_n}{S_n}\xrightarrow{P}0.
$$
:::

:::{prf:proof}
Without loss of generality, assume $x_m=1$ within this calculation:
divide each observation by the positive cutoff $x_m$, and let
$X_i$, $S_n$, and $M_n$ now denote the rescaled observations, sum, and
maximum. This scaling preserves $M_n/S_n$ and turns the two normalizations
into $M_n/n$ and $S_n/(n\log n)$.
For $z>0$ and sufficiently large $n$, independence gives

$$
\mathbb P\!\left(\frac{M_n}{n}\le z\right)
=\left(1-\frac{1}{nz}\right)^n\longrightarrow e^{-1/z}.
$$

For the sum, truncate at $n\log n$: for $n\ge3$, set
$T_{i,n}=X_i\mathbf1_{\{X_i\le n\log n\}}$. Integration of the density
$x^{-2}$ on $[1,n\log n]$ gives
$\mathbb E[T_{i,n}]=\log(n\log n)$ and
$\mathbb E[T_{i,n}^2]=n\log n-1$. Hence

$$
\operatorname{Var}\!\left(\frac{\sum_{i=1}^nT_{i,n}}{n\log n}\right)
\le\frac{n\log n}{n(\log n)^2}=\frac{1}{\log n}\longrightarrow0.
$$

The normalized expectation $\log(n\log n)/\log n$ tends to $1$.
Chebyshev's inequality gives convergence in probability for the truncated sum.
The union bound $\mathbb P(M_n>n\log n)\le n/(n\log n)=1/\log n$
transfers that convergence to $S_n/(n\log n)$. Dividing the tight
normalized maximum by this normalized sum and by $\log n$ proves
$M_n/S_n\to0$ in probability. Returning to the original units restores
the normalizations $M_n/(x_m n)$ and $S_n/(x_m n\log n)$; from here on,
$X_i$, $S_n$, and $M_n$ again denote the original, unscaled quantities.
:::

### Fixed-size rare-event calculation

We extend the two-summand bound on the subexponentiality page to prove the
displayed fixed-$n$ result.

:::{prf:proposition} A fixed Pareto sum exceeds high thresholds by one large term
:label: prop-pareto-fixed-size-tail

For a fixed integer $n\ge1$, let $X_1,\ldots,X_n$ be iid Pareto Type I
variables with cutoff $x_m>0$ and exponent $\alpha>0$. With
$S_n=\sum_{i=1}^nX_i$, $M_n=\max_{1\le i\le n}X_i$, and
$\bar F(x)=P(X_1>x)$,

$$
P(S_n>x)\sim P(M_n>x)\sim n\bar F(x),\qquad x\to\infty.
$$
:::

:::{prf:proof}
The case $n=1$ is immediate. For fixed $n\ge2$,
choose $h=x_m(x/x_m)^\gamma$ with $1/2<\gamma<1$. If $S_n>x$ but
$M_n\le x$, either one observation lies in $(x-(n-1)h,x]$, or at least two
observations exceed $h$. Otherwise the sum is at most $x$. Thus

$$
\mathbb P(S_n>x,\ M_n\le x)
\le n\bigl[\bar F(x-(n-1)h)-\bar F(x)\bigr]
  +\binom n2\bar F(h)^2.
$$

After division by $\bar F(x)$, the first bracket tends to zero because
$h/x\to0$; the second tail ratio is
$(x/x_m)^{\alpha(1-2\gamma)}\to0$.
Finally, $\mathbb P(M_n>x)=1-(1-\bar F(x))^n\sim n\bar F(x)$.
Nonnegativity makes $\{M_n>x\}$ a subset of $\{S_n>x\}$, and the
negligible residual probability proves the sum-tail equivalence.
:::

(pareto-sums-products)=
## Positive sums and independent products

The sum and product discussions in SCoFT v4 §§5.2.1–5.2.2, pp. 98–100
[@taleb2025scoftv4], require different assumptions. Here we prove a bounded
claim about sums and exact formulas for independent Pareto products.

:::{prf:proposition} Logarithmic tail exponent of a finite positive sum
:label: prop-pareto-positive-sum-exponent

Fix an integer $1\le n<\infty$, positive weights $w_i$, and nonnegative
$X_i$ with
$P(X_i>x)=x^{-\alpha_i}L_i(x)$ eventually, where $\alpha_i>0$
and each $L_i$ is slowly varying.
Dependence is unrestricted. For $S=\sum_{i=1}^n w_iX_i$ and every $x>0$,

$$
\max_i P(X_i>x/w_i)\le P(S>x)
\le\sum_{i=1}^nP(X_i>x/(nw_i)).
$$

Consequently, $\log P(S>x)/\log x\to-\min_i\alpha_i$ as $x\to\infty$.
:::

:::{prf:proof}
The lower bound uses nonnegativity; the upper bound holds because a sum
above $x$ has some term above $x/n$.
The [logarithmic regular-variation consequence](incerto-regular-variation.md#regular-variation-representation)
makes both bounds $x^{-\min_i\alpha_i+o(1)}$, so
$\log P(S>x)/\log x\to-\min_i\alpha_i$.
:::

These bounds establish a logarithmic
exponent, not a limiting survival constant or full regular variation of
every dependent sum. If one allows signed variables, take a symmetric
power-tailed $V$ and $(X_1,X_2)=(V,-V)$: both have right power tails but
their sum is identically zero.

(pareto-independent-products)=
For products, the exact formula requires independence.

:::{prf:proposition} Survival of an independent Pareto product
:label: prop-pareto-independent-products

Let $X_1,X_2$ be **independent** unit-cutoff Pareto variables
with exponents $a,b>0$. The symbols $a,b$ are local exponents in this
two-law calculation. For $z\ge1$,

$$
P(X_1X_2>z)=\begin{cases}
\dfrac{b z^{-a}-a z^{-b}}{b-a},&a\ne b,\\[6pt]
z^{-a}(1+a\log z),&a=b.
\end{cases}
$$
:::

:::{prf:proof}
Conditioning on $X_1$ and using independence gives

$$
P(X_1X_2>z)=z^{-a}+a z^{-b}\int_1^z t^{b-a-1}\,dt.
$$

For $a\ne b$, the integral is $(z^{b-a}-1)/(b-a)$; for $a=b$ it is
$\log z$. Substitution gives the two formulas.
:::

For unequal exponents the smaller one determines the leading power.
Equal exponents introduce a logarithmic factor, which is slowly varying
but never constant. With $a=1$, $b=2$, the survival is $2/z-1/z^2$;
with $a=b=1$, it is $(1+\log z)/z$.
For other Pareto minima, apply the formula to
$X_1X_2/(x_{m,1}x_{m,2})$.

Independence cannot be suppressed: $X_2=X_1$ gives the square, with
exponent $a/2$. Multiplication by a dependent bounded variable can even
remove the tail: $X_2=1/X_1$ gives product one. Claims that multiplication
always preserves the heavier tail therefore need additional hypotheses.
The [power-transformation proof](incerto-regular-variation.md#regular-variation-powers)
handles deterministic powers separately.

Use [`pareto_product_logsf`](incerto-api-reference.md#api-pareto-product-logsf).

```python
import numpy as np
from xmath.incerto.power_laws import pareto_product_logsf

for a, b in ((1, 2), (1, 1)):
    survival = np.exp(pareto_product_logsf(np.log([1, 10, 100]), a, b))
    print(f"a={a:d}, b={b:d}: [" + ", ".join(f"{v:.4g}" for v in survival) + "]")
```

**Output**

```text
a=1, b=2: [1, 0.19, 0.0199]
a=1, b=1: [1, 0.3303, 0.05605]
```

Equal exponents introduce the logarithmic factor derived above.

Figure regeneration: `uv run python demos/incerto/power_laws.py` for these product survivals,
the [moment-integral figure](incerto-pareto-moment-existence.md#pareto-moments-demo),
and exact population checks. This adds no new growing-sample dominance claim;
the earlier three max-to-sum regimes remain unchanged.

## Caveats

- Empirical data rarely follows an exact Pareto law from its minimum value.  A
  tail model needs a threshold choice, diagnostic plots, and sensitivity checks.
- A finite theoretical mean can still be practically hard to estimate when
  $\alpha$ is close to 1.  The issue is pre-asymptotic behavior, not merely the
  formal existence of $\mathbb E[X]$.
- The exact failure mode depends on the moment order. As the upper cutoff
  $b\ge x_m$ tends to infinity, the cutoff moment grows like $\log b$ at
  $p=\alpha$ and like $b^{p-\alpha}$ for $p>\alpha$.
- Do not estimate high moments of heavy-tailed samples without checking whether
  those moments are implied by the fitted tail exponent.

(pareto-regime-mixture)=
## A rare Pareto regime retains its power tail

The regime question in SCoFT v4 appendix A, §A.1, pp. 122–124
[@taleb2025scoftv4], does not by itself specify a Pareto law.
Here is an example that does.

:::{prf:proposition} A Pareto component determines the mixture's moment boundary
:label: prop-pareto-regime-mixture

With probability
$w\in(0,1]$, draw a Pareto variable with cutoff $x_m>0$ and exponent
$\alpha>0$; otherwise draw a uniform variable on $[0,x_m]$.
For the resulting variable $X$ and $u\ge x_m$,

$$
P(X>u)=w(x_m/u)^\alpha.
$$

For every $q>0$, $\mathbb E[X^q]<\infty$ exactly when $q<\alpha$.
:::

:::{prf:proof}
Conditioning on the regime gives the displayed survival, since the uniform
component cannot exceed $u\ge x_m$.
For every positive order $q$, the mixture moment is
$(1-w)x_m^q/(q+1)+w\mathbb E[X_{\rm Pareto}^q]$.
The [existing moment proof](incerto-pareto-moment-existence.md) therefore
implies finiteness exactly when $q<\alpha$.
:::

A small positive mixture
weight changes the survival constant but not the exponent or moment gate.
At $w=0$ the model becomes bounded and all positive moments exist.

With $w=0.02$, $x_m=1$, $\alpha=3/2$, survival at $u=4$ is
$0.0025$, the mean is $0.55$, and the second moment is infinite.
These are population values; they do not predict which tail observations
will occur in a small sample. The [catalog's normal location mixture](incerto-tail-class-catalog.md#tail-catalog-regimes)
has a different tail class even when its regimes are widely separated.
The chapter-6 demo prints this example without sampling or clipping it.

## References

- @taleb2025scoftv4, §§5.1.1 and 5.2, pp. 95–100: scaling, sums,
  products and powers. The new finite-sum bounds and product formulas above
  are proved with explicit support and dependence assumptions.
- Darling, "The Influence of the Maximum Term in the Addition of Independent
  Random Variables," *Transactions of the American Mathematical Society*
  **73** (1952), 95–107, Theorem 5.1
  @darling1952influence.
- Kevei and Mason, "The limit distribution of ratios of jumps and sums of
  jumps of subordinators," *ALEA* **11** (2014), 631–642;
  p. 632, Theorem 1.1 and the discussion of the iid result
  [PDF](https://alea.impa.br/articles/v11/11-30.pdf#page=2).
- Embrechts, Klueppelberg, and Mikosch, *Modelling Extremal Events*
  @embrechts1997modelling.
- Resnick, *Heavy-Tail Phenomena* @resnick2007heavy.

## Backlinks

- Generalizes to: [Regular Variation](./incerto-regular-variation.md); moment consequences are covered by
  [Karamata's theorem](./incerto-karamata.md).
- Used by: [Double Pareto Distribution](./incerto-double-pareto.md),
  [Pareto Moment Existence](./incerto-pareto-moment-existence.md),
  [Pre-Asymptotic LLN Behavior](./incerto-lln-preasymptotic.md),
  [Max-to-Sum Ratio](./incerto-max-to-sum-ratio.md),
  and [Hill Estimator](./incerto-hill-estimator.md).
