import pandas as pd

import simple_eda as eda


def _sample_df():
    return pd.DataFrame(
        {
            "name": ["Ana", "Bo", None],
            "age": [25, None, 31],
        }
    )


def test_summarize():
    df = _sample_df()
    result = eda.summarize(df)
    assert result["rows"] == 3
    assert result["columns"] == 2
    assert result["names"] == ["name", "age"]


def test_missing():
    df = _sample_df()
    counts = eda.missing(df)
    assert counts["name"] == 1
    assert counts["age"] == 1


def test_numeric_columns():
    df = pd.DataFrame({"name": ["A"], "age": [10]})
    cols = eda.numeric_columns(df)
    assert cols == ["age"]


def test_categorical_columns():
    df = pd.DataFrame({"name": ["A"], "age": [10]})
    cols = eda.categorical_columns(df)
    assert cols == ["name"]
