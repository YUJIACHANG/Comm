"""Small, good-looking visualizations for pandas DataFrames.

Every plot in this module shares one visual language so charts made with
``simple_eda`` look like they belong together:

* **One calm accent color** (a muted teal) instead of matplotlib's default
  blue — it reads as deliberate and stays easy on the eyes.
* **No top or right spines** — stripping the box frame lets the *data*, not
  the chrome, draw the reader's eye.
* **Labels on the marks** — values are written next to bars and inside
  heatmap cells so the reader never has to trace back to an axis.

Each function draws onto a matplotlib ``Axes`` and returns it, so callers can
keep styling, save, or drop it into a larger figure.
"""

import matplotlib.pyplot as plt

from simple_eda.core import missing, numeric_columns

# --- shared palette ---------------------------------------------------------
# A single accent keeps every chart in the library visually consistent.
ACCENT = "#2a9d8f"  # muted teal — the library's signature color
INK = "#264653"     # dark slate for text and labels


def _clean(ax):
    """Apply the shared 'less chrome' style to an Axes."""
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.tick_params(length=0)
    ax.title.set_color(INK)
    return ax


def plot_missing(df, ax=None):
    """Horizontal bar chart of missing values per column.

    Only columns that actually have gaps are drawn. Horizontal bars are used
    on purpose: column names read left-to-right without rotating the labels.
    """
    counts = missing(df)
    counts = counts[counts > 0].sort_values()  # only columns with gaps

    if ax is None:
        height = 0.5 * max(len(counts), 1) + 1
        _, ax = plt.subplots(figsize=(7, height))

    ax.barh(counts.index.astype(str), counts.values, color=ACCENT)
    for i, v in enumerate(counts.values):
        ax.text(v, i, f" {int(v)}", va="center", color=INK)

    ax.set_title("Missing values per column")
    ax.set_xlabel("count")
    return _clean(ax)


def plot_distribution(df, column, bins=20, ax=None):
    """Histogram of a single numeric column.

    Bars get thin white edges so neighbouring bins stay visually distinct
    without adding a heavy outline.
    """
    if ax is None:
        _, ax = plt.subplots(figsize=(7, 4))

    ax.hist(df[column].dropna(), bins=bins, color=ACCENT, edgecolor="white")
    ax.set_title(f"Distribution of {column}")
    ax.set_xlabel(str(column))
    ax.set_ylabel("frequency")
    return _clean(ax)


def plot_correlation(df, ax=None):
    """Heatmap of correlations between the numeric columns.

    Uses a *diverging* red–blue colormap centered at zero: correlation runs
    from -1 to +1, so a two-sided palette (red = positive, blue = negative,
    pale = near zero) matches the data far better than a one-sided ramp.
    """
    corr = df[numeric_columns(df)].corr()

    if ax is None:
        _, ax = plt.subplots(figsize=(6, 5))

    im = ax.imshow(corr, cmap="RdBu_r", vmin=-1, vmax=1)
    labels = [str(c) for c in corr.columns]
    ax.set_xticks(range(len(labels)))
    ax.set_xticklabels(labels, rotation=45, ha="right")
    ax.set_yticks(range(len(labels)))
    ax.set_yticklabels(labels)

    for i in range(len(corr)):
        for j in range(len(corr)):
            value = corr.iloc[i, j]
            ax.text(
                j, i, f"{value:.2f}",
                ha="center", va="center", fontsize=8,
                color="white" if abs(value) > 0.5 else INK,
            )

    ax.set_title("Correlation between numeric columns")
    ax.get_figure().colorbar(im, ax=ax, fraction=0.046, pad=0.04)
    # a heatmap reads better without the spine box
    for spine in ax.spines.values():
        spine.set_visible(False)
    ax.tick_params(length=0)
    ax.title.set_color(INK)
    return ax
