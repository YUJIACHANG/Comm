# simple-eda-yujiachang

Tiny EDA **+ visualization** helper for pandas. A few small functions that
summarize a DataFrame and draw clean, consistent charts of it.

The idea is to make the *first five minutes* with a new dataset fast: instead
of retyping the same `df.isna().sum()` and one-off matplotlib calls every
time, you `import simple_eda as eda` and get a handful of well-named helpers
that answer "what's in this data, and where are the gaps?" — with a
consistent look, so every chart you make already matches.

The library is split into two small modules:

- **`core.py`** — text analysis. Returns plain objects (dicts, lists, pandas
  Series), so there are no custom classes to learn.
- **`plots.py`** — visualization. Each function draws a chart and returns its
  matplotlib `Axes`, so you can save it or keep styling it.

Everything is re-exported from the top level, so you only ever call
`eda.something(df)`.

## Project structure

```
simple-eda-project/
├─ src/
│  └─ simple_eda/
│     ├─ __init__.py   # the public API — re-exports every function + __all__
│     ├─ core.py       # analysis: summarize, missing, numeric/categorical_columns
│     └─ plots.py      # visualization: plot_missing, plot_distribution, plot_correlation
├─ examples/
│  └─ demo.py          # runnable walkthrough on a sample dataset
├─ tests/              # smoke tests for every function
├─ README.md
├─ pyproject.toml      # package name, version, dependencies
└─ LICENSE             # MIT
```

Two names, one package: you **install** it as `simple-eda-yujiachang`
(hyphens, used by pip/PyPI) but **import** it as `simple_eda` (underscores,
required by Python).

## Install

```
pip install simple-eda-yujiachang
```

## Use

```python
import pandas as pd
import simple_eda as eda

df = pd.read_csv("data.csv")

# quick text summary
print(eda.summarize(df))
print(eda.missing(df))

# visualizations
eda.plot_missing(df)              # where are the gaps?
eda.plot_distribution(df, "age")  # shape of one column
eda.plot_correlation(df)          # how do numeric columns relate?
```

## API

**Analysis** (returns plain objects — dicts, lists, pandas Series):

| Function | What it returns |
| --- | --- |
| `summarize(df)` | Dict of `rows`, `columns`, column `names`, and `types` |
| `missing(df)` | pandas Series of null counts per column, largest first |
| `numeric_columns(df)` | List of numeric column names |
| `categorical_columns(df)` | List of object / category column names |

**Visualization** (draws on a matplotlib `Axes` and returns it):

| Function | What it draws |
| --- | --- |
| `plot_missing(df)` | Horizontal bar chart of missing values per column |
| `plot_distribution(df, column)` | Histogram of one numeric column |
| `plot_correlation(df)` | Diverging heatmap of numeric-column correlations |

### Design

All charts share one visual language: a single muted-teal accent color, no
top/right spines (less frame, more data), and value labels drawn on the marks
so you never trace back to an axis. The correlation heatmap uses a diverging
red–blue colormap centered at zero because correlation is a two-sided quantity.

## Develop

Install in editable mode from the project root (the folder with
`pyproject.toml`):

```
python -m pip install -e .
```
