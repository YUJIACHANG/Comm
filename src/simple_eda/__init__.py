"""simple_eda — a tiny exploratory-data-analysis + visualization helper for pandas.

Import it and call the functions directly::

    import simple_eda as eda

    eda.summarize(df)          # quick numeric overview
    eda.plot_missing(df)       # visualize gaps in the data
    eda.plot_correlation(df)   # visualize relationships
"""

from simple_eda.core import (
    summarize,
    missing,
    numeric_columns,
    categorical_columns,
)
from simple_eda.plots import (
    plot_missing,
    plot_distribution,
    plot_correlation,
)

__version__ = "0.2.0"

__all__ = [
    # analysis
    "summarize",
    "missing",
    "numeric_columns",
    "categorical_columns",
    # visualization
    "plot_missing",
    "plot_distribution",
    "plot_correlation",
]
