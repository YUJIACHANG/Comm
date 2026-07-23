# simple-eda-yujiachang

Tiny EDA helper for pandas.

## Install

```
pip install simple-eda-yujiachang
```

## Use

```python
import pandas as pd
import simple_eda as eda

df = pd.read_csv("data.csv")
print(eda.summarize(df))
print(eda.missing(df))
```

## API

| Function | What it returns |
| --- | --- |
| `summarize(df)` | Dict of `rows`, `columns`, column `names`, and `types` |
| `missing(df)` | pandas Series of null counts per column, largest first |
| `numeric_columns(df)` | List of numeric column names |
| `categorical_columns(df)` | List of object / category column names |

## Develop

Install in editable mode from the project root (the folder with
`pyproject.toml`):

```
python -m pip install -e .
```
