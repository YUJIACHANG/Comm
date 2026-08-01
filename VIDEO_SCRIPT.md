# 🎬 2-min Video Script — simple_eda (VIZ Library)

**怎麼用:** 左欄 = 畫面要做的動作(中文提示);右欄 = 你對鏡頭唸的英文。
由上往下照著做,總長抓 ~2:00。

**錄之前先準備好:** VS Code 開著、`README.md` 開一個分頁、先跑一次
`python examples/demo.py` 確認三張圖會跳出來。

---

## Part 1 — what the library is + its functions + install + import + README  ⏱ 0:00–0:50

| 畫面動作（做什麼） | 台詞（唸什麼） |
|---|---|
| 對鏡頭 / 秀 VS Code | "Hi, this is my Python visualization library, **simple-eda-yujiachang**. It's a small toolkit for exploring a pandas DataFrame — it gives you quick text summaries and clean, consistent charts, so the first few minutes with a new dataset are fast." |
| 終端機執行 `python -m pip install -e .` | "First, let me install it with pip." |
| 指著 `Successfully installed` | "It installs with just one dependency for the charts — matplotlib." |
| 輸入 `python`,打 `import simple_eda as eda` | "Then I import it — `import simple_eda as eda`." |
| 打 `eda.__all__` 執行,秀出函式清單 | "Inside there are two groups of functions. **For analysis:** `summarize` gives the rows, columns and types; `missing` counts the nulls in each column; and `numeric_columns` and `categorical_columns` split the columns by type." |
| （清單還在畫面上） | "**For visualization:** `plot_missing`, `plot_distribution`, and `plot_correlation`." |
| 切到 `README.md` 分頁,滑過 structure / API 表格 | "You can see all of this in the README — what the library is for, the project structure, and an API table that lists every function." |

---

## Part 2 — two favorite visualizations + aesthetics  ⏱ 0:50–1:30

| 畫面動作（做什麼） | 台詞（唸什麼） |
|---|---|
| 終端機執行 `python examples/demo.py`,等圖跳出來 | "Now let me show my two favorite visualizations from the demo." |
| 把 **plot_missing**(長條圖)視窗拉到最前面 | "The first is **`plot_missing`** — a horizontal bar chart of the missing values in each column." |
| 滑鼠指著長條和上面的數字 | "I use **horizontal bars** so the column names read straight across without tilting them, and I **print the count right on each bar**, so you never trace back to the axis." |
| 把 **plot_correlation**(熱圖)視窗拉到最前面 | "The second is **`plot_correlation`** — a heatmap of how the numeric columns relate." |
| 指著紅色和藍色的格子 | "I chose a **diverging red-and-blue colormap centered at zero**, because correlation goes from minus one to plus one. Red is positive, blue is negative — a two-sided scale fits the data better than a single-color ramp." |
| 手指掃過兩張圖 | "And across the whole library I kept **one muted-teal accent color** and **removed the top and right borders**, so every chart looks consistent and the data stands out, not the frame." |

---

## Part 3 — two problems + how I solved them  ⏱ 1:30–2:00

| 畫面動作（做什麼） | 台詞（唸什麼） |
|---|---|
| 回到鏡頭 / 秀程式碼都可以 | "I ran into two problems while building this." |
| （可選）秀 `pyproject.toml` | "**First**, `twine check` on my built package failed with an error about an unrecognized `license-file` field — an **outdated packaging library** didn't understand the newer metadata format. I fixed it by building inside a **clean virtual environment** with an up-to-date toolchain, and then it passed." |
| （可選）秀 `core.py` 的 `categorical_columns` | "**Second**, on pandas 3.0 my `categorical_columns` function raised a **deprecation warning**. I confirmed it was only a backward-compatibility notice — the output was still correct — so I **kept the version that stays compatible with pandas 1.5 and up** instead of breaking older users." |
| 對鏡頭收尾 | "That's my library — thanks for watching!" |

---

## ✅ 錄完的收尾清單
- [ ] Zoom 用 **Record to the Cloud** 錄
- [ ] 錄好後開 recording 的 share settings,**關掉 passcode**
- [ ] 開 **無痕視窗** 貼連結測試:不用登入就能看 = OK
- [ ] 連結貼到作業的 **Website URL** 欄,今天 **7/31 11:59pm PDT** 前交
