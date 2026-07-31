"""Demo of the simple_eda library — run with:  python examples/demo.py

Builds a small sample DataFrame, prints the text summaries, and shows the
two favourite charts. Good for a quick walkthrough or a screen recording.
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

import simple_eda as eda

# --- make a small, realistic sample dataset --------------------------------
rng = np.random.default_rng(0)
n = 120
df = pd.DataFrame(
    {
        "age": rng.normal(35, 9, n).round(),
        "income": rng.normal(60000, 15000, n).round(),
        "score": rng.normal(75, 12, n).round(),
        "city": rng.choice(["SF", "LA", "NY"], n),
    }
)
# let income depend a bit on age so the correlation chart has something to show
df["income"] = df["income"] + df["age"] * 400
# punch some holes so plot_missing has something to draw
for col, k in [("income", 14), ("score", 7), ("age", 3)]:
    holes = rng.choice(n, k, replace=False)
    df.loc[holes, col] = np.nan

# --- text analysis ----------------------------------------------------------
print("summarize:", eda.summarize(df))
print("\nmissing:")
print(eda.missing(df))
print("\nnumeric columns:", eda.numeric_columns(df))
print("categorical columns:", eda.categorical_columns(df))

# --- the two favourite visualizations --------------------------------------
eda.plot_missing(df)
plt.tight_layout()

eda.plot_correlation(df)
plt.tight_layout()

# a third, for good measure
eda.plot_distribution(df, "age")
plt.tight_layout()

plt.show()  # opens the chart windows
