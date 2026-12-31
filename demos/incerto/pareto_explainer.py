"""Regenerate the static default for the Pareto survival explainer."""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

from xmath.incerto.figures import COLORS, savefig, set_theme


def main():
    set_theme(scale=1.1)
    alpha = 1.16
    x = np.linspace(1, 4, 301)
    survival = 2 ** -alpha
    fig, ax = plt.subplots(figsize=(5, 3))
    ax.plot(x, x ** -alpha)
    ax.vlines(2, 0, survival, colors=COLORS["muted"], linestyles="dotted", linewidth=1)
    ax.plot(2, survival, "o", color=COLORS["accent"], markersize=6)
    ax.set(xlim=(1, 4), ylim=(0, 1), xticks=[1, 2, 3, 4], yticks=[0, .25, .5, .75, 1],
           xlabel="Threshold $x$", ylabel="Survival",
           title=rf"$\bar F(x)=x^{{-{alpha}}},\quad \bar F(2)\approx {survival:.4f}$")
    savefig(fig, Path(__file__).resolve().parents[2] / "assets/explainers/pareto.svg")
    plt.close(fig)


if __name__ == "__main__":
    main()
