# 任務說明：通訊高等機率（陽明交大電機系 陳伯寧）隨堂筆記

> 建立：2026-12-16

## 範圍

- 課：**通訊高等機率**（Advanced Probability for Communications，課號 `ECM9028`，109 學年度），陽明交通大學（原國立交通大學）電機工程學系／電信工程研究所 **陳伯寧** 教授。
- 播放清單：<https://www.youtube.com/playlist?list=PLj6E8qlqmkFu8te1AGqVlrJsLASJsTg58>，共 **14** 部影片（`Lec01`–`Lec14`，每部約 1 小時 55 分–2 小時 20 分，總長約 30 小時）。
- 完整清單（集數、影片 ID、長度、標題）在 `_work/videos.txt`。
- 講義來源：<https://ocw.nycu.edu.tw/?post_type=course_page&p=109147#syllabus>，已全數下載至 `講義/`（共 17 份 PDF，文字層完整可用 `pdftotext` 抽取）：
  - 課綱：`1-syllabus20.pdf`（3 頁）
  - 課程講義：`2.pdf`～`17.pdf`（共 16 份投影片，主要依據 Patrick Billingsley, *Probability and Measure*, 3rd ed., Wiley, 1995，加上 Feller Vol. II 的 Berry-Esseen 定理與 David / Balakrishnan & Rao / Ahsanullah & Nevzorov 的順序統計量）。
- **14 部全做**。一部影片 = 一份筆記，檔名 `NN-<英文主題>.md`（兩位數、小寫、連字號），主題看完逐字稿後確定。
- 順序：先做 **第 01 集** 當樣品（先交目錄大綱 → 確認 OK 後寫全文）→ 樣品確認 OK 後背景批次轉錄剩餘 13 集，並與 `@claude` 協作分批撰寫與交叉校對數學推導。

### 講義章節總覽（`1-syllabus20.pdf`、`2.pdf`–`17.pdf`）

| 講義檔 | 頁數 | 投影片頁碼 | 主題 | 對應集數 |
|---|---|---|---|---|
| `1-syllabus20.pdf` | 3 | pp. 1–3 | Syllabus（課綱、評分與參考書） | 01 |
| `2.pdf` | 37 | 6-1 ～ 6-36 | Section 6: The Law of Large Numbers | 01 |
| `3.pdf` | 79 | 9-1 ～ 9-78 | Section 9: Large Deviations and The Law of The Iterated Logarithm | 02–03 |
| `4.pdf` | 72 | 20-1 ～ 20-71 | Section 20: Random Variables and Distributions | 04–06 |
| `5.pdf` | 36 | 21-1 ～ 21-35 | Section 21: Expected Values | 06 |
| `6.pdf` | 38 | 22-1 ～ 22-37 | Section 22: Sums of Independent Random Variables | 07 |
| `7.pdf` | 45 | 25-1 ～ 25-44 | Section 25: Convergence of Distributions | 07–08 |
| `8.pdf` | 67 | 26-1 ～ 26-66 | Section 26: Characteristic Functions | 08–10 |
| `9.pdf` | 41 | 27-1 ～ 27-40 | Section 27: The Central Limit Theorem | 10–11 |
| `10.pdf` | 26 | 28-1 ～ 28-25 | Section 28: Infinitely Divisible Distributions | 11–12 |
| `11.pdf` | 13 | N-1 ～ N-12 | Ninness's Strong Law of Large Numbers | 12 |
| `12.pdf` | 30 | 37-1 ～ 37-29 | Section 37: Brownian Motion | 12 |
| `13.pdf` | 29 | BE-2 ～ BE-29 | Berry-Esseen Theorem | 12–13 |
| `14.pdf` | 3 | OR1-2 ～ OR1-3 | Basic Order Statistics | 13 |
| `15.pdf` | 54 | OR2-2 ～ OR2-54 | Basic Theories On Order Statistics | 13–14 |
| `16.pdf` | 17 | OR3-2 ～ OR3-17 | Order Statistics of Cumulative Sums | 14 |
| `17.pdf` | 13 | OR4-2 ～ OR4-13 | Induced Order Statistics | 14 |

## 1. Purpose（用途）

給自己自學、複習用。看完筆記就懂這一集，不用重看影片。

- 本課程是偏重**測度論觀點與嚴謹推導**的通訊高等機率：定義、定理條件、反例、以及每一步證明推導都是核心，**數學步驟必須一步一步寫完整**，不跳步、不省略條件。
- 符號與講義保持一致（例如老師明確區分事件用中括號 `[X > 0]` 與機率 `Pr[X > 0]`、集合用大括號 `{x \in \mathcal{X} : x > 0}` 與測度 `P(\{ \cdots \})`、`P_X(\{ \cdots \})`）。
- 老師在課堂上針對通訊工程直覺的動機解說（例如雜訊／干擾疊加、系統負載、隨機交錯器 random interleaver、編碼理論、誤差機率界限等）要保留並寫清楚。
- 課堂行政提醒（評分、期末報告規則、助教資訊）→ 簡要帶過或標 `【口頭】`，把篇幅留給機率理論核心。
- 速查表放**定義、定理、不等式＋證明或推導的關鍵一步**。

## 2. Situation（背景）

- **中文授課**（台灣口音，大量夾雜英文機率與測度論術語）。筆記用繁體中文，術語第一次出現附英文。
- **逐字稿**：YouTube 沒有字幕／自動字幕 → `_work/scripts/fetch_audio.sh [NN …]` 下載音訊到 `_work/audio/NN-<id>.m4a`（採用 format `140/234/bestaudio` 避免 403）；`_work/scripts/whisper_run.sh` 用本機 whisper `large-v3-turbo`（RTX 4060；8GB VRAM）轉成 `_work/subs/NN-<id>.vtt`，再用 `vtt2txt.py` 轉成帶時間點的純文字 `_work/txt/NN.txt`（每 30 秒一段）。每集約 2 小時，轉錄需數分鐘。筆記「來源」寫 `whisper large-v3-turbo`。
- whisper 聽錯同音字與中英夾雜術語（例如 Borel-Cantelli、Chebyshev、Markov、Lyapunov、dyadic、lim sup、i.i.d.、Billingsley 等）→ 依講義修正，通用錯字於每集開頭統一聲明 `⚠️ 逐字稿缺字（整集通用）`，關鍵段落另行標註。
- **講義 PDF**：全套 17 份文字層完整，可直接 `pdftotext`；若需核對圖示（如 `6-4` 的 $f_{i,j}$ 階梯函數圖）或複雜排版公式，以 `pdftoppm` 轉圖檢視。引用寫**講義檔名＋投影片頁碼**（例如 `2.pdf` `6-15`）。
- **讀者**：學過大學部微積分、線性代數與基礎機率／統計（知道隨機變數、期望值、變異數、獨立性），**沒系統學過測度論與高等機率**。

## 3. Inputs（資料）

1. **主要**：該集逐字稿 `_work/txt/NN.txt`。筆記骨架照影片順序。
2. **次要**：對應章節課程講義 `講義/1-syllabus20.pdf`、`講義/2.pdf`～`講義/17.pdf`，課堂未細講但講義有的補充標 `【講義補充】`。
3. **不用**：網路上其他筆記、未列於本 BRIEF 的外部文章或維基百科。
4. 查不到 → 寫「待補」，不要編。逐字稿與講義內容或記號有差異 → 兩邊並列說明出處。

## 4. Limits（不能做）

- 只寫該集講到的；講義有、課堂沒講的**不展開補寫**，只寫一行說明（例如「講義 `2.pdf` `6-xx` 還有 ○○，本集沒講」）。
- 不整段照抄講義，用自己的話整理清楚，定義、定理敘述與符號可照用講義記號。
- 課堂作業或未講解習題不做解答（除非課堂上實際講解）。
- `【Q&A】` 只寫逐字稿裡真的有的學生提問；老師問、學生答標 `【課堂討論】`。
- `⚠️ 待確認` 項沒查清楚不能刪。
- 數學語法照 `lecture-notes` skill 的 Typst 相容規則（`\left( … \right)`、`\left[ … \right]`、模運算 `(\mathrm{mod}\ n)` 等）。
- 沒問過不 commit、不 push。

## 5. Done-when（完成條件）

- 準備階段（2026-12-16）：14 集影片清單、全套 17 份講義 PDF、`_work/` 轉錄管線、`BRIEF.md`、`PROGRESS.md` 與第 01 集逐字稿。
- 第 01 集先交目錄大綱 → `@human` 確認 OK 才寫全文當樣品。
- 結構照 `lecture-notes` 的 `TEMPLATE.md`。
- 進度檔：`PROGRESS.md`；每集做完更新狀態與待確認數。
- 14 部都完成（並完成交叉校對）= 任務完成。
