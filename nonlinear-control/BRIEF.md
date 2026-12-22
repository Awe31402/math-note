# 任務說明：非線性控制系統（陽明交大機械系 程登湖）隨堂筆記

> 建立：2026-12-22

## 範圍

- 課：**非線性控制系統**（Nonlinear Control Systems），國立陽明交通大學（原交通大學 106 學年度）機械工程學系 **程登湖** 教授（NYCU OCW）。
- 播放清單：<https://www.youtube.com/playlist?list=PLj6E8qlqmkFvvcdMnd3s5IpmipuXtIO_T>，共 **27** 部影片（第 1–16 週，每部約 7–59 分鐘，總計約 14.5 小時）。
- 課程頁面：<https://ocw.nycu.edu.tw/?post_type=course_page&p=60663>（含每週主題綱要，無附投影片 PDF）。
- 完整清單（集數、影片 ID、秒數、標題）在 `_work/videos.txt`。
- 課本（本資料夾現有）：
  - `Nonlinear Systems (3rd Edition) (Hassan K. Khalil) (z-library.sk, 1lib.sk, z-lib.sk).pdf`（共 766 頁，掃描版無文字層，可用 `pdftoppm -png -r 120 -f <p> -l <p>` 轉圖檢視；頁碼換算：**`PDF 頁 = 書頁 + 16`**，即 PDF p. 17 = Book p. 1）。
  - 註：OCW 另列參考書 *Applied Nonlinear Control* (Slotine & Li, 1991) 及第 15 週 Survey Paper，目前資料夾內僅有 Khalil 3rd ed.，故課本核對以 Khalil 為主（除非使用者另補檔案）。
- **27 部全做**。一部影片 = 一份筆記，檔名 `NN-<英文主題>.md`（兩位數、小寫、連字號），主題看完逐字稿再定。
- 順序：先做 **Lec01**（課程介紹，6:46）與 **Lec02**（第一週 1/2，13:27，第一堂正課）當樣品 → 先交目錄大綱確認 OK 再寫全文 → 樣品確認 OK 後再批次做剩餘集數（並背景批次轉錄逐字稿），每批 3–4 集，由 `antigravity` 與 `claude` 分工撰寫並交叉校對。

### NYCU OCW 課程週次與集數對應總覽

| 集數 | 週次 | 影片標題 | 長度 | OCW 課程主題 |
|---|---|---|---|---|
| 01 | Week 1 | Lec01 課程介紹 | 6:46 | 課程介紹、課程架構與用書 |
| 02 | Week 1 | Lec02 第一週(1/2) | 13:27 | Brief review of Linear Systems, Phase Portraits, Why Nonlinear Control Systems?, Autonomous & Non-Autonomous Systems |
| 03 | Week 1 | Lec03 Week 1 (2/2) | 42:54 | （接續 Week 1 主題） |
| 04 | Week 2 | Lec04 第二週(1/2) | 25:01 | Review, Controllability (linear & nonlinear systems) |
| 05 | Week 2 | Lec05 第二週(2/2) | 58:36 | （接續 Week 2 主題） |
| 06 | Week 3 | Lec06 第三週 | 28:53 | Controllability (Linearized Systems), Stability definitions, PD/PSD/ND/NSD, Lyapunov Theorem |
| 07 | Week 3 | Lec07 Week 3 | 57:43 | （接續 Week 3 主題） |
| 08 | Week 4 | Lec08 第四週 | 28:23 | Directional Derivatives, Lyapunov Theorem, Global/Semi-Global/Local Stability, LaSalle's Theorem |
| 09 | Week 5 | Lec09 第五週 | 49:00 | Invariant Set, LaSalle's Theorem, Radially unbounded functions, Nonautonomous systems |
| 10 | Week 6 | Lec10 第六週(1/2) | 27:37 | Radially unbounded functions, Nonautonomous systems, UUB (Uniformly Ultimately Bounded) |
| 11 | Week 6 | Lec11 第六週(2/2) | 43:34 | （接續 Week 6 主題） |
| 12 | Week 7 | Lec12 第七週 | 32:11 | Feedback Linearization, High gain controller |
| 13 | Week 8 | Lec13 第八週 | 47:37 | High gain controllers, High frequency controllers, Adaptive control, Summarization |
| 14 | Week 9 | Lec14 第九週 | 34:46 | Euler-Lagrange systems, Controller design for tracking with Exact Model Knowledge (EMK) |
| 15 | Week 9 | Lec15 Week 9 (1/3) | 46:53 | Euler-Lagrange Systems, Robust Control, Adaptive Control |
| 16 | Week 9 | Lec16 Week 9 (2/3) | 30:41 | （接續 Week 9 主題） |
| 17 | Week 9 | Lec17 第九週(3/3) | 20:02 | （接續 Week 9 主題） |
| 18 | Week 10 | Lec18 Week 10 | 30:09 | Backstepping (1/3) |
| 19 | Week 10 | Lec19 Week 10 | 24:54 | Backstepping (2/3) |
| 20 | Week 11 | Lec20 第十一週 | 39:23 | Backstepping (3/3), Mechatronic Systems (Without / With Backstepping) |
| 21 | Week 12 | Lec21 Week 12 | 22:22 | Backstepping – Systems with Disturbance |
| 22 | Week 13 | Lec22 第十三週 | 10:46 | Adaptive Backstepping |
| 23 | Week 14 | Lec23 第十四週 | 23:08 | DCAL (Desired/Design Compensation Adaptive Law) (1/2) |
| 24 | Week 14 | Lec24 第十四週 | 57:06 | DCAL (2/2) |
| 25 | Week 15 | Lec25 第十五週 | 31:25 | Survey Paper（非線性控制綜述） |
| 26 | Week 16 | Lec26 第十六週 | 25:10 | Robust Integral of Sign of Error (RISE) Control, RISE with Multilayer Neural Network (MNN) |
| 27 | Week 16 | Lec27 第十六週 | 29:42 | Hybrid Systems, Switched Systems, Common Lyapunov Function, Multiple Lyapunov-Like Functions |

## 1. Purpose（用途）

給自己自學、複習用。看完筆記就懂這一集，不用重看影片。

- 定義、定理條件（例如正定／半正定、徑向無界、一致最終有界 UUB、不變集）、Lyapunov 函數建構、微分與不等式推導、控制器設計步驟是重點：數學推導**一步一步寫完整**，符號盡量與課堂板書／投影片一致（若與 Khalil 課本記號不同，明確標註）。
- 課堂行政提醒、作業／考試叮嚀 → 簡要帶過或標 `【口頭】`，把篇幅留給控制理論與數學推導核心。
- 速查表放**定義、定理條件、核心公式＋證明或設計的關鍵一步**。

## 2. Situation（背景）

- **授課語言**：中英雙語混用（例如 Lec01–02 為中文夾雜英文術語，Lec03 以英文為主、36:50 後穿插中文）。筆記一律用**繁體中文**，專業術語第一次出現附英文。
- **逐字稿**：YouTube 無內建字幕 → `_work/scripts/fetch_audio.sh [NN …]` 下載音訊到 `_work/audio/NN-<id>.m4a`；`_work/scripts/whisper_run.sh [NN …]` 透過 `flock` 確保單程序執行 `transcribe.py`（RTX 4060 8GB VRAM，whisper `large-v3-turbo` 每 10 秒自動偵測中／英語段、切 chunk 分段轉錄，避免 OOM 與 `clip_timestamps` bug），產出 `_work/subs/NN-<id>.vtt` 與每 30 秒一段的 `_work/txt/NN.txt`。筆記「來源」寫 `whisper large-v3-turbo`。
- **板書／投影片核對**：本課程無附講義 PDF，影片為 1080p 投影片＋黑板手寫；遇複雜公式、矩陣、相平面圖或逐字稿辨識不清處，以 `_work/scripts/grab_frames.sh NN 秒 [秒 …]` 擷取影格存入 `_work/img/NN/` 核對，不憑空猜測公式。
- **課本 PDF**：`Nonlinear Systems (3rd Edition) (Hassan K. Khalil)` 為掃描版無文字層（`PDF 頁 = 書頁 + 16`），需要核對定理敘述或補充嚴格定義時用 `pdftoppm` 轉圖查看，標 `【課本補充】`並附章節與書頁（例如 `Khalil §4.1, p. 112`）。
- **讀者**：學過微積分、線性代數、常微分方程與基本線性控制系統（狀態空間、特徵值、極點配置、基本穩定性），**沒學過非線性控制系統**。

## 3. Inputs（資料）

1. **主要**：該集逐字稿 `_work/txt/NN.txt`（必要時搭配影片關鍵時間點截圖核對板書／投影片公式）。骨架照影片順序。
2. **次要**：課本 `Nonlinear Systems (3rd Edition) (Hassan K. Khalil)`，標 `【課本補充】`；NYCU OCW 課程綱要（用於確認專有名詞與週次主題）。
3. **不用**：網路上其他人的筆記、未列於本 BRIEF 的參考書或維基百科。
4. 查不到或畫面／音訊皆看不清 → 寫「待補」並列入 `⚠️ 待確認清單`，不要編。逐字稿與課本符號或細節有差異 → 兩邊並列說明出處。

## 4. Limits（不能做）

- 只寫該集講到的；課本有、課堂沒講的**不展開補寫**，只寫一行說明（例如「`Khalil §4.2` 還有 ○○，本集沒講」）。
- 不整段照抄課本，用自己的話整理清楚，定義與公式可照用課堂／課本記號。
- `【Q&A】` 只寫逐字稿裡真的有的學生提問；老師問、學生答標 `【課堂討論】`。
- `⚠️ 待確認` 項沒查清楚不能刪；解決後同步更新 `PROGRESS.md` 的待確認數。
- 數學語法照 `lecture-notes` skill 的 Typst 相容規則（`\left( … \right)`、`\left[ … \right]`、模運算 `(\mathrm{mod}\ n)` 等）。
- 沒問過不 commit、不 push。

## 5. Done-when（完成條件）

- 準備階段（2026-12-22）：`BRIEF.md`、`PROGRESS.md`、`_work/` 下載與轉錄腳本、以及 Lec01–02（與 Lec03）逐字稿完成。
- 樣品階段：先交 **Lec01 + Lec02** 目錄大綱 → 使用者確認 OK 才寫全文當樣品 → 樣品確認 OK 後啟動剩餘集數轉錄與批次協作。
- 結構照 `.claude/skills/lecture-notes/TEMPLATE.md` 與 `../wavelet` 既有筆記格式。
- 進度檔：`PROGRESS.md`；每集做完更新狀態與待確認數。
- 27 部都完成 = 任務完成。
