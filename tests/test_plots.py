import matplotlib

matplotlib.use("Agg")  # headless backend so tests need no display

import pandas as pd

import simple_eda as eda


def _sample_df():
    return pd.DataFrame(
        {
            "name": ["Ana", "Bo", None, "Di"],
            "age": [25, None, 31, 40],
            "score": [88, 72, 95, None],
        }
    )


def test_plot_missing_returns_axes():
    ax = eda.plot_missing(_sample_df())
    assert ax is not None
    assert ax.get_xlabel() == "count"


def test_plot_distribution_returns_axes():
    ax = eda.plot_distribution(_sample_df(), "age")
    assert ax.get_xlabel() == "age"


def test_plot_correlation_returns_axes():
    ax = eda.plot_correlation(_sample_df())
    assert ax is not None
