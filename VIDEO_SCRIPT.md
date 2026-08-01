# 🎬 2-min Video Script — simple_eda (VIZ Library)

**怎麼用:** 左欄 = 畫面要做的動作(中文提示);右欄 = 你對鏡頭唸的英文。
由上往下照著做。總長抓 ~2:00。

**錄之前先準備好 3 樣東西:**
1. VS Code 開著,終端機在下方
2. `README.md` 開在一個分頁
3. 先跑過一次 `python examples/demo.py`,確認三張圖會跳出來

---

## Part 1 — install + import + README  ⏱ 0:00–0:30

| 畫面動作（做什麼） | 台詞（唸什麼） |
|---|---|
| 對著鏡頭 / 秀 VS Code | "Hi, this is my Python visualization library, **simple-eda-yujiachang**." |
| 點終端機，輸入並執行 `python -m pip install -e .` | "First, let me install it with pip." |
| 等它跑完，指著 `Successfully installed` | "It installs with one dependency for the charts — matplotlib." |
| 輸入 `python`,然後打 `import simple_eda as eda` | "Now I can import it anywhere — `import simple_eda as eda`." |
| 切到 `README.md` 分頁,滑到頂部介紹 + **Project structure** 那段 | "And here's the README. It explains what the library is for, and shows the **project structure** — the code is split into `core.py` for the text analysis and `plots.py` for the charts, all re-exported so you just call `eda.something`." |
| 繼續往下滑到 Install / Use / API 表格 | "It also has the install command, a short usage example, and an API table — so anyone can start in just a few lines." |

---

## Part 2 — two favorite visualizations + aesthetics  ⏱ 0:30–1:20

| 畫面動作（做什麼） | 台詞（唸什麼） |
|---|---|
| 終端機執行 `python examples/demo.py`,等圖跳出來 | "Let me run a quick demo to show my two favorite visualizations." |
| 把 **plot_missing**(長條圖)那個視窗拉到最前面 | "The first one is **plot_missing** — a horizontal bar chart of the missing values in each column." |
| 用滑鼠指著長條和上面的數字 | "I made a few deliberate choices here: I use **horizontal bars** so the column names read left-to-right without tilting them, and I **print the count right on each bar** so you never have to trace back to the axis." |
| 把 **plot_correlation**(熱圖)視窗拉到最前面 | "The second one is **plot_correlation** — a heatmap of how the numeric columns relate to each other." |
| 指著紅色和藍色的格子 | "I chose a **diverging red-and-blue colormap centered at zero**, because correlation goes from minus one to plus one. Red means positive, blue means negative — a two-sided scale fits the data much better than a single-color ramp." |
| 手指掃過兩張圖，比一下整體風格 | "Across the whole library I kept **one muted-teal accent color** and **removed the top and right borders**, so every chart looks consistent and the data stands out instead of the frame." |

---

## Part 3 — two problems + how I solved them  ⏱ 1:20–2:00

| 畫面動作（做什麼） | 台詞（唸什麼） |
|---|---|
| 回到鏡頭 / 秀程式碼都可以 | "I ran into two problems while building this." |
| （可選）秀 `pyproject.toml` 或講就好 | "**First**, when I ran `twine check` on my built package, it failed with an error about an unrecognized `license-file` field. The cause was an **outdated packaging library** that didn't understand the newer metadata format. I fixed it by building inside a **clean virtual environment** with an up-to-date toolchain, and then it passed." |
| （可選）秀 `core.py` 的 `categorical_columns` | "**Second**, on pandas 3.0 my `categorical_columns` function raised a **deprecation warning**. I checked it and confirmed it was only a backward-compatibility notice — the output was still correct — so I **kept the version that stays compatible with pandas 1.5 and up** instead of breaking older users." |
| 對鏡頭收尾微笑 | "That's my library — thanks for watching!" |

---

## ✅ 錄完的收尾清單
- [ ] Zoom 用 **Record to the Cloud** 錄
- [ ] 錄好後開 recording 的 share settings,**關掉 passcode**(allow anyone with the link)
- [ ] 開 **無痕視窗** 貼連結測試:不用登入就能看 = OK
- [ ] 連結貼到作業的 **Website URL** 欄
- [ ] 今天 **7/31 11:59pm PDT** 前交
