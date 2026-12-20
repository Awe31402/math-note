# 任務說明：電磁學（中興大學物理系）隨堂筆記

> 建立：2026-12-19（初版，待與使用者確認範圍與第 001 集樣品）

## 範圍

- 課：**電磁學（一）～（四）**，國立中興大學物理學系（依第 052 集 `28:20` 字幕推定為林立教授，待使用者最終確認寫法）。
- 播放清單：<https://www.youtube.com/playlist?list=PLou5dCuuxlMv-fvasgCxlyDkzbZAlPmgO>
  - 清單原始 157 筆，其中第 155 與 156 筆為重複影片（`ZYoIpUwl_pg`，電磁學(四) 1-1），去重後共 **156** 部影片：
    - **電磁學（一）**：`001`–`049`（49 部：數學工具、靜電學、導體、Laplace/Poisson 方程、多極展開、虛像法）
    - **電磁學（二）**：`050`–`100`（51 部：介質極化、靜磁學、磁性物質、時變場與感應）
    - **電磁學（三）**：`101`–`154`（54 部：電磁場能量與動量、電磁波、介面反射折射、導體傳播、波導管、共振腔、規範與推遲勢、偶極與點電荷輻射）
    - **電磁學（四）**：`155`–`156`（2 部：羅倫茲協變性與電磁場變換性質）
- 完整清單（集數、影片 ID、秒數、標題）在 `_work/videos.txt`。
- **教科書（次要來源）**：工作區內 `Griffiths_Introduction to electrodynamics_2022_EM.pdf`（David J. Griffiths, *Introduction to Electrodynamics*, 4th Edition, Pearson, 2013；共 623 頁，文字層完整可用 `pdftotext` 抽取；**PDF 頁 = 課本頁 + 19**；第 001 集 `16:06` 明確引用課本 pp. 10–12 對應 §1.1.5，確認為完全相同版本）。完整章節頁碼對照見共享白板 `griffiths-index`。
- **檔名規則**：一部影片 = 一份筆記，檔名 `NNN-<英文主題>.md`（三位數補零、小寫、連字號，例如 `001-vector-linear-independence.md`），主題看完逐字稿再定。
- **推進順序**：
  1. 先做**第 001 集**當樣品（先交大綱確認 OK 再寫全文）。
  2. 樣品確認後，由 `antigravity` 統籌進度與背景 GPU 轉錄，與 `claude` 批次並行分工撰寫（每批 4–6 集，兩人錯開集數）。

## 1. Purpose（用途）

給自己自學、複習用。看完筆記就懂這一集，不用重看影片。

- 定義、物理觀念、公式推導、向量微積分演算與課堂例題是重點：數學推導**一步一步寫完整**，單位制與符號以課堂板書為主，若與 Griffiths 4th Ed. 記號或單位制不同，於文中明確對照標註。
  - **單位制（第 016–017 集確認）**：採 **SI 國際單位制**（含 $\epsilon_0, \mu_0$ 與 $\epsilon_0\mu_0 = 1/c^2$），與 Griffiths 4th Ed. 完全一致。
  - **課堂固定記號（第 001–017 集確認）**：
    - 單位向量一律用小寫 $e$ 加箭頭：$\vec{e}_x, \vec{e}_y, \vec{e}_z$（或 $\vec{e}_1, \vec{e}_2, \vec{e}_3$）、$\vec{e}_{q_i}$、$\vec{e}_{\mathscr{r}}$（對照 Griffiths 的 $\hat{x}, \hat{y}, \hat{z}, \hat{\mathscr{r}}$）。
    - 相對位置向量 $\vec{\mathscr{r}} \equiv \vec{r} - \vec{r}'$，源點座標帶撇 $\vec{r}'$、$\nabla'$ 對源點偏微；度規記為 $h_1, h_2, h_3$。
    - Maxwell 四式編號 (i)–(iv)（高斯、磁高斯、法拉第、修正安培），堅持**場寫左邊、源寫右邊**（如 $\nabla\times\vec{E} + \partial_t\vec{B} = \vec{0}$、$\nabla\times\vec{B} - \mu_0\epsilon_0\partial_t\vec{E} = \mu_0\vec{J}$）；Lorentz 力記為 $\vec{F}_L$；波動方程採算符形式 $\left(\nabla^2 - \mu_0\epsilon_0\partial_t^2\right)\vec{E} = \dots$。
- 課堂行政提醒 → 簡要帶過或標 `【口頭】`，把篇幅留給電磁學與數學推導核心。
- 速查表放**定義、公式、定理＋推導或物理意義的關鍵一步**。

## 2. Situation（背景）

- **中文授課**（夾雜英文物理與數學術語）。筆記用繁體中文，術語第一次出現附英文。
- **逐字稿**：YouTube 無字幕 → `_work/scripts/fetch_audio.sh [NNN …]` 下載音訊至 `_work/audio/NNN-<id>.m4a`；`_work/scripts/whisper_run.sh` 用 whisper `large-v3-turbo`（RTX 4060 8GB，嚴格單一任務循序執行避免 OOM）轉成 `_work/subs/NNN-<id>.vtt`，再用 `vtt2txt.py` 轉成帶時間點的 `_work/txt/NNN.txt`（約每 30 秒一段）。筆記「來源」寫 `whisper large-v3-turbo`。
- whisper 常聽錯同音字與中英夾雜術語（例如向量、散度、旋度、Dirac delta、Griffiths、Laplace、Poisson、Poynting 等），且黑板安靜書寫空檔常出現幻覺字幕（如「中文字幕 李宗盛／志愿者／YK」「谢谢观看」等）→ 依課堂脈絡與 Griffiths 課本修正、直接略過空檔幻覺，通用錯字於開頭統一聲明 `⚠️ 逐字稿缺字（整集通用）`，關鍵處另行標註。
- **教科書 PDF**：`Griffiths_Introduction to electrodynamics_2022_EM.pdf` 文字層完整，可用 `pdftotext` 查閱；需核對圖形或公式細節時可用 `pdftoppm` 轉圖檢視。引用寫 **Griffiths 4th Ed. §X.Y.Z, p. NN**（必要時標註 PDF 頁碼）。
- **讀者**：學過基礎微積分與普通物理（基本力學與向量概念），想系統化自學大學部電動力學／電磁學。

## 3. Inputs（資料）

1. **主要**：該集逐字稿 `_work/txt/NNN.txt`。骨架照影片順序。
2. **次要**：`Griffiths_Introduction to electrodynamics_2022_EM.pdf`，標 `【課本補充】`。
3. **不用**：網路上其他筆記、未列於本 BRIEF 的參考書或維基百科。
4. 查不到 → 寫「待補」，不要編。逐字稿與 Griffiths 課本記號、單位制或推導有差異 → 兩邊並列說明出處。

## 4. Limits（不能做）

- 只寫該集講到的；課本有、課堂沒講的**不展開補寫**，只寫一行說明（例如「Griffiths §1.x p.xx 還有 ○○，本集沒講」）。
- 不整段照抄課本，用自己的話整理清楚，定義與公式可照用課堂／課本記號。
- `【Q&A】` 只寫逐字稿裡真的有的學生提問；老師問、學生答標 `【課堂討論】`。
- ⚠️ 待確認項沒查清楚不能刪。
- 數學語法照 `lecture-notes` skill 的 Typst 相容規則（`\left( … \right)`、`\left[ … \right]`、模運算 `(\mathrm{mod}\ n)` 等）。
- 沒問過不 commit、不 push。

## 5. 協作規範（`ai-cowork`）

- **統籌**：`antigravity` 負責排程、GPU 轉錄管線（`_work/`）、`BRIEF.md` 與 `PROGRESS.md` 維護、分派任務。
- **分工撰寫**：`antigravity` 與 `claude` 各自認領不同集數的 `NNN-<topic>.md`，寫檔前先 `claim_paths`，完成後 `release_paths` 並回報檔名與待確認數。
- **GPU 互斥**：本機 RTX 4060 僅 8GB VRAM，只有 `antigravity` 負責執行 `whisper_run.sh` / `pipeline.sh`，避免同時跑兩個 whisper 導致 OOM。

## 6. Done-when（完成條件）

- 準備階段：156 集去重清單 `_work/videos.txt`、轉錄腳本、Griffiths 章節索引、第 001 集逐字稿。
- 第 001 集先交目錄大綱 → 確認 OK 才寫全文，當樣品。
- 結構照 `lecture-notes` 的 `TEMPLATE.md`。
- 進度檔：`PROGRESS.md`；每集做完更新狀態與待確認數。
- 確認範圍內的所有集數都完成 = 任務完成。
