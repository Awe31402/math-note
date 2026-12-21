# 任務說明：數值分析（臺大機械系 黃美嬌）隨堂筆記

> 建立：2026-12-21

## 範圍

- 課：**數值分析**（Numerical Analysis），臺大開放式課程 110S101，臺大機械工程學系 **黃美嬌** 教授。
- 課程頁面：<https://ocw.aca.ntu.edu.tw/courses/110S101/resources>，共 **11** 部影片（每部約 38 分鐘至 3 小時 16 分鐘，總長約 19.5 小時）。
- 完整影片與講義連結在 `videos.md`，管線用清單（集數、影片 ID、長度、標題）在 `_work/videos.txt`。
- 講義已下載至 `講義/`（11 份 PDF，文字層完整可用 `pdftotext` 抽取；遇圖表、演算法流程或數學式排版細節，再以 `pdftoppm` 轉圖檢視）。
- **11 部全做**。一部影片 = 一份筆記，檔名 `NN-<英文主題>.md`（兩位數、小寫、連字號），原則上依章節英文主題命名（看完逐字稿後定案）。
- 順序：先做**第 01 集（CH1 Rounding Error，38 分鐘）**當樣品 → 先交大綱給使用者確認 OK 才寫全文 → 樣品確認後由 `antigravity` 與 `claude` 平行製作其餘 10 集（同時由 `antigravity` 單 GPU 背景轉錄剩餘 10 部逐字稿）。

### 講義章節總覽（`講義/*.pdf`）

| 集數 | 講義檔 | 頁數 | 影片長度 | 主題 | 預定負責人 |
|---|---|---|---|---|---|
| 01 | `1_講義_CH1 Rounding Error.pdf` | 6 | 38:00 | CH1 Rounding Error（樣品） | `antigravity` |
| 02 | `2_講義_CH2 Root Searching.pdf` | 23 | 1:50:25 | CH2 Root Searching | `claude` |
| 03 | `3_講義_CH3 Interpolation.pdf` | 19 | 1:45:02 | CH3 Interpolation | `antigravity` |
| 04 | `4_講義_CH4 Matrix Equation.pdf` | 31 | 3:16:15 | CH4 Matrix Equation | `claude` |
| 05 | `5_講義_CH6 Differentiation & Integration.pdf` | 21 | 2:14:59 | CH6 Differentiation & Integration | `antigravity` |
| 06 | `6_講義_CH7 Ordinary Differential Equation (I).pdf` | 16 | 1:40:18 | CH7 Ordinary Differential Equation (I) | `claude` |
| 07 | `7_講義_CH7 Ordinary Differential Equation (II).pdf` | 11 | 1:18:31 | CH7 Ordinary Differential Equation (II) | `claude` |
| 08 | `8_講義_CH8 Partial Differential Equation (I).pdf` | 12 | 1:51:59 | CH8 Partial Differential Equation (I) | `antigravity` |
| 09 | `9_講義_CH8 Partial Differential Equation (II).pdf` | 11 | 1:17:25 | CH8 Partial Differential Equation (II) | `antigravity` |
| 10 | `10_講義_CH9 Approximation Theory (I).pdf` | 11 | 1:12:04 | CH9 Approximation Theory (I) | `claude` |
| 11 | `11_講義_CH9 Approximation Theory (II).pdf` | 20 | 2:03:40 | CH9 Approximation Theory (II) | `claude` |

> 註：課程官網目錄未收錄 CH5，因此第 05 集直接對應 CH6 Differentiation & Integration。

## 1. Purpose（用途）

給自己自學、複習用。看完筆記就懂這一集，不用重看影片。

- 數值方法的**數學推導、誤差分析（truncation error / rounding error / 收斂階數 $O\left(h^p\right)$）、穩定性條件、演算法步驟與數值算例**是重點：推導**一步一步寫完整**，變數符號與講義保持一致。
- 課堂上的程式實作概念、數值陷阱（例如有效位數相消 cancellation、矩陣病態 ill-conditioning、步長過大導致發散）要如實收錄並說明直覺與物理／工程意義。
- 課堂行政提醒 → 簡要帶過或標 `【口頭】`，把篇幅留給數值分析核心。
- 速查表放**定義、演算法公式、收斂速度／誤差階數＋關鍵推導一步**。

## 2. Situation（背景）

- **中文授課**（台灣口音，夾雜大量英文數值分析與線性代數術語）。筆記用繁體中文，術語第一次出現附英文。
- **逐字稿**：YouTube 無字幕 → `_work/scripts/fetch_audio.sh [NN …]` 下載音訊到 `_work/audio/NN-<id>.m4a`；`_work/scripts/whisper_run.sh` 用 whisper `large-v3-turbo`（RTX 4060 8GB VRAM，單執行緒依序跑避免 OOM）轉成 `_work/subs/NN-<id>.vtt`，再用 `vtt2txt.py` 轉成帶時間點的純文字 `_work/txt/NN.txt`（每 30 秒一段）。筆記「來源」寫 `whisper large-v3-turbo`。
- whisper 常聽錯同音字與中英夾雜術語（例如 rounding error、truncation error、Newton-Raphson、Lagrange、Runge-Kutta、Crank-Nicolson、Chebyshev 等）→ 依講義修正，通用錯字於開頭統一聲明 `⚠️ 逐字稿缺字（整集通用）`，關鍵段落另行標註。
- **學生課堂提問／回答**：若離麥克風遠造成收音模糊，老師複述的部分照錄，聽不清處標 `⚠️ 待確認`。
- **講義 PDF**：文字層完整，可直接 `pdftotext`；若需核對公式、圖表或表格排版，再以 `pdftoppm` 轉圖查看。引用寫**講義檔名＋頁碼**（例如 `1_講義_CH1 Rounding Error.pdf` p. 3）。
- **讀者**：學過微積分、線性代數、基礎常微分方程與基本程式概念，**沒學過數值分析**。

## 3. Inputs（資料）

1. **主要**：該集逐字稿 `_work/txt/NN.txt`。骨架照影片順序。
2. **次要**：對應章節講義 `講義/<N>_講義_CH*.pdf`，未在課堂細講但講義有列出的補充標 `【講義補充】`。
3. **不用**：網路上其他筆記、未列於本 BRIEF 的參考書或維基百科。
4. 查不到 → 寫「待補」，不要編。逐字稿與講義若有差異 → 兩邊並列說明出處。

## 4. Limits（不能做）

- 只寫該集講到的；講義有、課堂沒講的**不展開補寫**，只寫一行說明（例如「講義 p.xx 還有 ○○，本集沒講」）。
- 不整段照抄講義，用自己的話整理清楚，定義與公式可照用講義記號。
- `【Q&A】` 只寫逐字稿裡真的有的學生提問；老師問、學生答標 `【課堂討論】`。
- ⚠️ 待確認項沒查清楚不能刪。
- 數學語法照 `.claude/skills/lecture-notes/SKILL.md` 的 Typst 相容規則（`\left( … \right)`、`\left[ … \right]`、模運算 `(\mathrm{mod}\ n)` 等）。
- 沒問過不改 `.gitignore`、不 commit、不 push。

## 5. Done-when（完成條件）

- 準備階段（2026-12-21）：11 集清單、講義盤點、`_work/` 轉錄腳本、第 01 集逐字稿完成。
- 第 01 集先交目錄大綱 → 確認 OK 才寫全文，當樣品（由 `@claude` 與 `@human` 共同確認格式）。
- 結構照 `.claude/skills/lecture-notes/TEMPLATE.md` 並對齊 `../wavelet/` 風格。
- 進度檔：`PROGRESS.md`；每集做完更新狀態與待確認數。
- 11 部都完成並經雙向互審 = 任務完成。
