"""pink_style.py — the Her Tech Era chart style 🎀

Use it in a notebook with:
    from pink_style import *

That one line turns every matplotlib chart pink and cream, with text big
enough to read on a phone. It also gives you a few helpers:

    pink_barh(labels, values)          # horizontal pink bar chart
    save_and_show(fig, "outputs/x.png")  # save the chart AND show it inline

Note: emojis don't render in matplotlib's default font (they show as empty
boxes), so keep emojis in markdown and print(), not in chart titles.
"""

import matplotlib.pyplot as plt
import pandas as pd

# ---- palette ---------------------------------------------------------------
CREAM = "#FFF5F9"       # background
PINK = "#FF6FAE"        # main pink
DARK_PINK = "#E75480"   # highlights
BROWN = "#6B4A3A"       # soft brown text
LIGHT_PINK = "#FFC2DC"  # secondary bars / fills
MATCHA = "#8DB580"      # the one green exception (Project 4)

PASTELS = ["#FF6FAE", "#FFA8CF", "#F7B7A3", "#C9A7EB",
           "#A7D7C5", "#FFD6A5", "#B5D8FF", "#E75480"]

# ---- global matplotlib style ----------------------------------------------
plt.rcParams.update({
    "figure.facecolor": CREAM,
    "axes.facecolor": CREAM,
    "savefig.facecolor": CREAM,
    "figure.figsize": (9, 6),
    "figure.dpi": 110,
    "savefig.dpi": 200,
    "savefig.bbox": "tight",
    "font.size": 12,
    "axes.titlesize": 17,
    "axes.titleweight": "bold",
    "axes.titlepad": 14,
    "axes.labelsize": 13,
    "xtick.labelsize": 11,
    "ytick.labelsize": 11,
    "legend.fontsize": 11,
    "text.color": BROWN,
    "axes.labelcolor": BROWN,
    "axes.titlecolor": DARK_PINK,
    "axes.edgecolor": LIGHT_PINK,
    "xtick.color": BROWN,
    "ytick.color": BROWN,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.grid": True,
    "grid.color": "#FFE0EE",
    "grid.linewidth": 0.8,
    "axes.axisbelow": True,
    "axes.prop_cycle": plt.cycler(color=PASTELS),
})

pd.set_option("display.max_colwidth", 60)


# ---- helpers ---------------------------------------------------------------
def pink_barh(labels, values, title="", xlabel="", annotations=None,
              color=PINK):
    """Horizontal bar chart, biggest value on top.

    annotations: optional list of strings written at the end of each bar
    (e.g. "4.6 | $38").
    """
    labels, values = list(labels), list(values)
    fig, ax = plt.subplots(figsize=(9, 0.6 * len(labels) + 1.8))
    if isinstance(color, (list, tuple)):
        color = list(color)[::-1]  # first colour goes on the top bar
    ax.barh(labels[::-1], values[::-1], color=color, edgecolor=DARK_PINK)
    ax.set_title(title)
    ax.set_xlabel(xlabel)
    ax.grid(axis="y", visible=False)
    if annotations is not None:
        for y, (v, text) in enumerate(zip(values[::-1], list(annotations)[::-1])):
            ax.text(v, y, "  " + str(text), va="center", fontsize=11,
                    color=BROWN)
    return fig, ax


def save_and_show(fig, path):
    """Save the chart to `path` and also show it inline in the notebook."""
    fig.savefig(path)
    plt.show()
    print(f"saved -> {path}")


__all__ = ["plt", "pd", "CREAM", "PINK", "DARK_PINK", "BROWN", "LIGHT_PINK",
           "MATCHA", "PASTELS", "pink_barh", "save_and_show"]
