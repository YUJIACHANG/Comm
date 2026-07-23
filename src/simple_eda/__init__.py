"""simple_eda — a tiny exploratory-data-analysis helper for pandas.

Import it and call the functions directly::

    import simple_eda as eda

    eda.summarize(df)
    eda.missing(df)
"""

from simple_eda.core import (
    summarize,
    missing,
    numeric_columns,
    categorical_columns,
)

__version__ = "0.1.0"

__all__ = [
    "summarize",
    "missing",
    "numeric_columns",
    "categorical_columns",
]
