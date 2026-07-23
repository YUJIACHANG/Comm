"""Core EDA helper functions for pandas DataFrames.

Each function does one small job and returns plain objects
(dicts, lists, pandas Series) so there are no custom classes to learn.
"""

import pandas as pd


def summarize(df):
    """Return the basic shape of a DataFrame.

    Reports the number of rows, the number of columns, the column
    names, and the dtype of each column.

    >>> summarize(pd.DataFrame({"age": [1, 2]}))
    {'rows': 2, 'columns': 1, 'names': ['age'], 'types': {'age': 'int64'}}
    """
    return {
        "rows": len(df),
        "columns": len(df.columns),
        "names": list(df.columns),
        "types": {col: str(dtype) for col, dtype in df.dtypes.items()},
    }


def missing(df):
    """Return the count of missing values per column, largest first.

    The result is a pandas Series indexed by column name.

    >>> missing(pd.DataFrame({"age": [1, None]}))
    age    1
    dtype: int64
    """
    counts = df.isna().sum()
    return counts.sort_values(ascending=False)


def numeric_columns(df):
    """Return the names of the numeric columns as a list."""
    sel = df.select_dtypes(include="number")
    return list(sel.columns)


def categorical_columns(df):
    """Return the names of the object / category columns as a list."""
    sel = df.select_dtypes(include=["object", "category"])
    return list(sel.columns)
