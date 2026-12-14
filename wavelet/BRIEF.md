# 任務說明：時頻分析與小波轉換（臺大電機系 丁建均）隨堂筆記

> 建立：2026-12-14

## 範圍

- 課：**時頻分析與小波轉換**（Time-Frequency Analysis and Wavelet Transform），臺大電機系 **丁建均** 教授。
- 播放清單：<https://www.youtube.com/playlist?list=PLg9losre3CKkiCHf7Wj5CPqK7cVUMg97l>，共 **32** 部影片（10 個上課日：9/20、9/27、10/4、10/11、10/18、10/25、11/1、11/8、11/29、12/13，每部約 15–63 分鐘）。
- 完整清單（集數、影片 ID、長度、標題）在 `_work/videos.txt`。
- 講義來源：<https://djj.ee.ntu.edu.tw/TFW.htm>，已下載至 `講義/`：
  - 主講義：`TFW1.pdf`～`TFW15.pdf`（全套連續頁碼 pp. 1–549，文字層完整可用 `pdftotext` 抽取）。
  - 筆跡檔：`TFW_Write1.pdf`～`TFW_Write8.pdf`（對應 pp. 1–471，供核對板書與推導）。
  - 程式範例：`demo1.m`、`demo2.m`。
- **32 部全做**。一部影片 = 一份筆記，檔名 `NN-<英文主題>.md`（兩位數、小寫、連字號），主題看完逐字稿再定。
- 順序：先做**第 01 集**當樣品 → 確認 OK 後再批次做（並背景批次轉錄剩餘 31 部逐字稿），每批 3–4 集，每集仍先交大綱。

### 講義章節總覽（`TFW1.pdf`–`TFW15.pdf`）

> 註：錄影年份較早，課堂口頭報的頁碼會比現行新版講義少幾頁（例如第 01 集報的 p. 16、22、26 對應新版 `TFW1.pdf` p. 19、25、29；附錄二對應新版 `TFW2.pdf` 附錄三 pp. 79–80）。各集對應講義頁碼隨製作進度補齊。

| 講義檔 | 投影片頁碼 | 主題 | 對應集數（製作時填入） |
|---|---|---|---|
| `TFW1.pdf` | 1–61 | I. Introduction（含音訊處理附錄） | 01–03（Week 1 未收錄於清單，01 從 Week 2 9/20-1 開始） |
| `TFW2.pdf` | 62–82 | II. Short-Time Fourier Transform（含 MATLAB/Python 繪圖附錄 pp. 79–82） | 01（附錄三）、03–05 |
| `TFW3.pdf` | 83–114 | III. Gabor Transform | 06–07 |
| `TFW4.pdf` | 115–139 | IV. Implementation | 08–10 |
| `TFW5.pdf` | 140–176 | V. Wigner Distribution Function | 11–15 |
| `TFW6.pdf` | 177–208 | VI. Other Time-Frequency Distributions (Cohen's Class) | 16–18 |
| `TFW7.pdf` | 209–236 | VII. Other Time-Frequency Distributions (II)（S Transform 等） | 19–20 |
| `TFW8.pdf` | 237–273 | VIII. Motions on the Time-Frequency Distribution（FRFT 等） | 21–24 |
| `TFW9.pdf` | 274–308 | IX. Applications of Time-Frequency Analysis for Filter Design | 25 |
| `TFW10.pdf` | 309–338 | X. Other Applications of Time-Frequency Analysis | 26 |
| `TFW11.pdf` | 339–370 | XI. Hilbert-Huang Transform (HHT) | 27–29 |
| `TFW12.pdf` | 371–406 | XII. Wavelet Transform（Haar → Wavelet） | 30–32（只到 p. 394 前；pp. 394 起未錄） |
| `TFW13.pdf` | 407–460 | XIII. Continuous WT with Discrete Coefficients | 無（播放清單未涵蓋） |
| `TFW14.pdf` | 461–521 | XIV. Discrete Wavelet Transform (DWT) | 無（播放清單未涵蓋） |
| `TFW15.pdf` | 522–549 | XV. Applications of Wavelet Transforms | 無（播放清單未涵蓋） |

## 1. Purpose（用途）

給自己自學、複習用。看完筆記就懂這一集，不用重看影片。

- 定義、公式推導、物理意義、複雜度分析與實作細節是重點：數學推導**一步一步寫完整**，變數符號與講義保持一致（例如 $t, \tau, f, \omega, \Delta t, B, \sigma$）。
- 課堂上的 MATLAB / Python 指令與實作技巧（例如灰階時頻圖顯示、`tic`/`toc`、快速演算法步驟）要如實收錄並解釋參數意義。
- 課堂行政提醒、加分問答流程 → 簡要帶過或標 `【口頭】`，把篇幅留給數學與訊號處理核心。
- 速查表放**定義、公式、定理＋推導或物理意義的關鍵一步**。

## 2. Situation（背景）

- **中文授課**（台灣口音，大量夾雜英文訊號處理術語）。筆記用繁體中文，術語第一次出現附英文。
- **逐字稿**：YouTube 沒有字幕 → `_work/scripts/fetch_audio.sh [NN …]` 下載音訊到 `_work/audio/NN-<id>.m4a`；`_work/scripts/whisper_run.sh` 用 whisper `large-v3-turbo`（RTX 4060；完整 `large-v3` 在 8GB VRAM 會 OOM）轉成 `_work/subs/NN-<id>.vtt`，再用 `vtt2txt.py` 轉成帶時間點的純文字 `_work/txt/NN.txt`（每 30 秒一段）。一集約 2–3 分鐘。筆記「來源」寫 `whisper large-v3-turbo`。
- whisper 常聽錯同音字與中英夾雜術語（例：「時頻分析」→ 視頻／時評／食品分析、「傅立葉轉換」→ 複裂／副業轉換、「取樣」→ 取暗、「Δt」→ data t／βT、「cutoff frequency」→ 顆頭幅／咳頭腐）→ 依講義修正，通用錯字於開頭統一聲明 `⚠️ 逐字稿缺字（整集通用）`，關鍵段落另行標註。
- **學生課堂回答**：因離麥克風遠常收音模糊或觸發 whisper 幻覺（例如第 01 集 `00:00–00:50`）；老師複述的部分照錄，聽不清的學生回答標 `⚠️ 待確認` 或略過亂碼。
- **講義 PDF**：文字層正常，可直接 `pdftotext`；若需看圖表或公式細節，再以 `pdftoppm` 轉圖檢視。筆跡檔 `TFW_Write*.pdf` 為掃描／手寫註記，需要核對板書推導時轉圖查看。引用寫**講義檔名＋投影片頁碼**（若課堂口頭報的舊版頁碼不同，括號註明）。
- **讀者**：學過微積分、線性代數與基本信號與系統（知道 Fourier Transform、卷積、基本取樣定理），**沒學過時頻分析與小波轉換**。

## 3. Inputs（資料）

1. **主要**：該集逐字稿 `_work/txt/NN.txt`。骨架照影片順序。
2. **次要**：對應章節主講義 `講義/TFW*.pdf` 與筆跡檔 `講義/TFW_Write*.pdf`，標 `【講義補充】`。
3. **不用**：網路上其他筆記、未列於本 BRIEF 的參考書或維基百科。
4. 查不到 → 寫「待補」，不要編。逐字稿與新版講義頁碼或細節有差異 → 兩邊並列說明出處。

## 4. Limits（不能做）

- 只寫該集講到的；講義有、課堂沒講的**不展開補寫**，只寫一行說明（例如「講義 `TFW1.pdf` p.xx 還有 ○○，本集沒講」）。
- 不整段照抄講義，用自己的話整理清楚，定義與公式可照用講義記號。
- 作業（`TFW_HW*.pdf`）不做解答（除非課堂上實際講解）。
- `【Q&A】` 只寫逐字稿裡真的有的學生提問；老師問、學生答標 `【課堂討論】`。
- ⚠️ 待確認項沒查清楚不能刪。
- 數學語法照 `lecture-notes` skill 的 Typst 相容規則（`\left( … \right)`、模運算 `(\mathrm{mod}\ n)` 等）。
- 沒問過不 commit、不 push。

## 5. Done-when（完成條件）

- 準備階段（2026-12-14）：32 集清單、全套講義 `TFW1~15.pdf` 與筆跡檔 `TFW_Write1~8.pdf`、第 01 集逐字稿已完成。其餘 31 集逐字稿於樣品確認後（或使用者同意時）背景跑。
- 第 01 集先交目錄大綱 → 確認 OK 才寫全文，當樣品。
- 結構照 `lecture-notes` 的 `TEMPLATE.md`。
- 進度檔：`PROGRESS.md`；每集做完更新狀態與待確認數。
- 32 部都完成 = 任務完成。
