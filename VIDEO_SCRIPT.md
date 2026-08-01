# 2-min Video Script — simple_eda (VIZ Library)

> 英文是你對鏡頭講的話;`[中括號]` 是動作提示。目標 ~2:00。
> 錄之前先把終端機、README、`python examples/demo.py` 的圖都準備好。

---

## Part 1 — pip install + import + README  ⏱ ~0:00–0:30

> [畫面:VS Code 終端機]

"Hi, this is my Python visualization library, **simple-eda-yujiachang**.
Let me install it first."

> [在終端機執行,讓畫面看到安裝過程]
> `python -m pip install -e .`

"It installs with one dependency for the charts, matplotlib."

> [切到一個 python / notebook,執行 import]

"Now I can import it anywhere — `import simple_eda as eda`."

> [打開 README.md,往下滑一下]

"And here's the README — it shows the install command and a quick usage
example, so anyone can get started in a few lines."

---

## Part 2 — two favorite visualizations + aesthetics  ⏱ ~0:30–1:20

> [執行 `python examples/demo.py`,圖跳出來]

"These are my two favorite visualizations."

> [指 plot_missing 那張圖]

"The first is **plot_missing** — a horizontal bar chart of missing values
per column. I made a few deliberate aesthetic choices. I use **horizontal
bars** so the column names read left-to-right without tilting the labels,
and I **print the count right on each bar** so you don't trace back to the
axis."

> [指 plot_correlation 那張圖]

"The second is **plot_correlation** — a heatmap of how the numeric columns
relate. Here I chose a **diverging red–blue colormap centered at zero**,
because correlation runs from minus one to plus one — a two-sided scale — so
red for positive and blue for negative fits the data better than a single
color ramp."

"Across the whole library I kept **one muted-teal accent color** and
**removed the top and right borders**, so every chart looks consistent and
the data stands out instead of the frame."

---

## Part 3 — two problems + how I solved them  ⏱ ~1:20–2:00

"I ran into two problems while building this."

"**First**, when I ran `twine check` on my built package, it failed with an
error about an unrecognized `license-file` metadata field. The cause was an
**outdated packaging library** that didn't understand the newer metadata
format. I fixed it by building and checking inside a **clean virtual
environment** with an up-to-date toolchain, and then it passed."

"**Second**, on pandas 3.0 my `categorical_columns` function raised a
**deprecation warning** about selecting object versus string dtypes. I
checked it and confirmed it was only a backward-compatibility notice — the
output was still correct — so I **kept the version that stays compatible
with pandas 1.5 and up** instead of breaking older users."

"That's my library — thanks for watching!"

---

## 錄完的收尾清單
- [ ] Zoom 用 **Record to the Cloud** 錄
- [ ] 錄好後開 share settings,**關掉 passcode**
- [ ] **無痕視窗**貼連結測試:不用登入就能看 = OK
- [ ] 連結貼到作業的 **Website URL** 欄,今天 7/31 11:59pm 前交
