---
course: 時頻分析與小波轉換（臺大電機系，丁建均）
episode: 23
lecture: 11/8-1（第九週第一節）
date: 11/8
video: https://youtu.be/U-xp0VNBG5Y
notes: 講義 `TFW8.pdf`（VIII. Motions on the Time-Frequency Distribution）pp. 237, 244, 248–249, 255, 257, 260, 262, 264, 268（筆跡檔 `TFW_Write4.pdf` pp. 237, 255, 262, 264, 268）
---

# 第 23 集 · 11/8-1：旋轉與 FRFT 回顧、線性完整轉換（LCT）定義與特例 [▶ 影片](https://youtu.be/U-xp0VNBG5Y)

← 上一集：[22](22-rotation-and-fractional-fourier-transform.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[24](24-linear-canonical-transform-twisting-and-special-cases.md) →

> **課程**：時頻分析與小波轉換（Time-Frequency Analysis and Wavelet Transform），臺大電機系 — 第 23 集
> **講者**：丁建均教授
> **來源**：YouTube 錄影逐字稿（15:22，whisper large-v3-turbo）＋ 講義 `TFW8.pdf` pp. 237, 244, 248–249, 255, 257, 260, 262, 264, 268、`TFW_Write4.pdf` pp. 237, 255, 262, 264, 268
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【課堂討論】` 講者提問、學生回答
> - `【講義補充】` 講義或筆跡檔有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「時頻分析／時頻分布」常聽成「視頻在C／視頻飛機／4P分布」，「傅立葉轉換」聽成「伏力轉換／負列轉參／副業轉換／複裂轉換／忽略轉換」，「分數傅立葉轉換」聽成「分數負業轉換／分數複裂轉換／分數P的轉換」，「線性完整轉換（Linear Canonical Transform, LCT）」聽成「線性緩整轉換／NNL卡通驢格成功／LCD」，「twisting」聽成「GT」，「rotation」聽成「location」，「generalized shearing」聽成「乃至其理」，「chirp 函數」聽成「chip 函數／球／切笨板形」，「time reversal」聽成「開0s／太平了」，「$\phi$」聽成「Bi／信塔」，「$\csc$」聽成「Posec」，「$\cot$」聽成「可登頂／C0」，「$\sin / \cos$」聽成「賽／可塞／火賽」，「rectangular / $\mathrm{sinc}$ function」聽成「遠天膠翻詢／Sync翻詢」，「Wigner 分布」聽成「伴天納分部」，「Gabor 轉換」聽成「GAPER存放」，「inverse」聽成「IVERS」，「平行四邊形」聽成「平脾式練習」。以下正文一律依講義還原為正確術語，不再逐處標註。

> 本集為第九週 11/8 第一節（長度約 15 分鐘），承接上週 Ch. VIII 的時頻平面運動，先快速回顧**旋轉（FT 對應順時針 $90^\circ$、FRFT 對應任意角度 $\phi$ 與非整數次 FT）**，接著為了實現第 7 種運動**扭曲（twisting）**，正式引入比 FRFT 更一般化的**線性完整轉換（Linear Canonical Transform, LCT）**。課堂透過「從特例讀懂複雜公式」的思路，逐步驗證 LCT 如何退化為 **FT、IFT 與 FRFT**，並比較三者的參數**自由度（$0 \to 1 \to 3$）**。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 回顧：時頻平面的旋轉與傅立葉轉換（90° 順時針）](#1-回顧時頻平面的旋轉與傅立葉轉換90-順時針)
  - [1.1 承接上週：從廣義錯切到旋轉](#11-承接上週從廣義錯切到旋轉)
  - [1.2 從「順時針轉 90°」直觀理解四次傅立葉轉換回到自己](#12-從順時針轉-90直觀理解四次傅立葉轉換回到自己)
- [2. 回顧：分數傅立葉轉換（FRFT）的物理意義與實例](#2-回顧分數傅立葉轉換frft的物理意義與實例)
  - [2.1 非整數次傅立葉轉換與旋轉角度換算](#21-非整數次傅立葉轉換與旋轉角度換算)
  - [2.2 圖例回顧：矩形／sinc 函數與餘弦函數的 FRFT-Gabor 時頻圖](#22-圖例回顧矩形sinc-函數與餘弦函數的-frft-gabor-時頻圖)
  - [2.3 FRFT 的雙重意義：分數域與任意角度旋轉](#23-frft-的雙重意義分數域與任意角度旋轉)
- [3. 扭曲（Twisting）與線性完整轉換（LCT）的定義](#3-扭曲twisting與線性完整轉換lct的定義)
  - [3.1 為什麼 FRFT 還不夠？——第 (7) 種運動 Twisting](#31-為什麼-frft-還不夠第-7-種運動-twisting)
  - [3.2 LCT 的定義式、結構口訣與限制條件](#32-lct-的定義式結構口訣與限制條件)
  - [3.3 讀學術論文的心法：從特例理解複雜公式](#33-讀學術論文的心法從特例理解複雜公式)
- [4. LCT 特例驗證（一）：傅立葉轉換與反傅立葉轉換](#4-lct-特例驗證一傅立葉轉換與反傅立葉轉換)
  - [4.1 傅立葉轉換（FT）：(a, b, c, d) = (0, 1, -1, 0)](#41-傅立葉轉換fta-b-c-d--0-1--1-0)
  - [4.2 反傅立葉轉換（IFT）：(a, b, c, d) = (0, -1, 1, 0)](#42-反傅立葉轉換ifta-b-c-d--0--1-1-0)
- [5. LCT 特例驗證（二）：分數傅立葉轉換（FRFT）](#5-lct-特例驗證二分數傅立葉轉換frft)
  - [5.1 逐項比對 LCT 與 FRFT 定義式](#51-逐項比對-lct-與-frft-定義式)
  - [5.2 逐步求解參數矩陣與前置相位因子核對](#52-逐步求解參數矩陣與前置相位因子核對)
- [6. 自由度比較：FT → FRFT → LCT 的一般化層級](#6-自由度比較ft--frft--lct-的一般化層級)
- [7. 一頁速查表](#7-一頁速查表)
- [8. 與後續集數的連結](#8-與後續集數的連結)

---

## 0. 這堂課要做什麼

> 註：錄影年份的講義頁碼比現行新版 `TFW8.pdf` 少約 34 頁（課堂報的舊版 p. 230 對應現行 `TFW8.pdf` p. 264；舊版 p. 228 左右的餘弦 FRFT 六張圖對應現行 p. 262）。下表一律以現行講義頁碼標示。

| 主題 | 影片 | 講義 |
|---|---|---|
| 回顧時頻平面運動與旋轉（FT = 順時針 $90^\circ$） | [▶ 00:00](https://youtu.be/U-xp0VNBG5Y?t=0) | `TFW8.pdf` pp. 237, 244, 248, 257；`TFW_Write4.pdf` p. 237 |
| 回顧 FRFT 物理意義（非整數次 FT）與旋轉圖例 | [▶ 02:02](https://youtu.be/U-xp0VNBG5Y?t=122) | `TFW8.pdf` pp. 249, 255, 257, 260, 262；`TFW_Write4.pdf` pp. 255, 262 |
| 第 (7) 種運動 Twisting 與 LCT 定義、讀論文心法 | [▶ 05:43](https://youtu.be/U-xp0VNBG5Y?t=343) | `TFW8.pdf` pp. 237, 264；`TFW_Write4.pdf` p. 264 |
| LCT 特例驗證（一）：FT 與 IFT 的參數推導 | [▶ 07:22](https://youtu.be/U-xp0VNBG5Y?t=442) | `TFW8.pdf` pp. 264, 268；`TFW_Write4.pdf` p. 268 |
| LCT 特例驗證（二）：FRFT 的參數矩陣推導 | [▶ 10:06](https://youtu.be/U-xp0VNBG5Y?t=606) | `TFW8.pdf` pp. 255, 264, 268 |
| 參數自由度比較（FT vs. FRFT vs. LCT）與下節預告 | [▶ 14:19](https://youtu.be/U-xp0VNBG5Y?t=859) | `TFW8.pdf` pp. 264, 268 |

---

## 1. 回顧：時頻平面的旋轉與傅立葉轉換（90° 順時針）

### 1.1 承接上週：從廣義錯切到旋轉

[▶ 00:00](https://youtu.be/U-xp0VNBG5Y?t=0)

影片開頭承接上週（Ch. VIII，`TFW8.pdf` pp. 237, 242；`TFW_Write4.pdf` p. 237）對時頻平面七種二維運動／變形的複習尾聲：把一個矩形區域變成「彎曲的多項式型態」，即第 (5) 種運動——**廣義錯切（generalized shearing）**。

[▶ 00:20](https://youtu.be/U-xp0VNBG5Y?t=20) 【課堂討論】老師提問：在二維時頻平面上要做第 (6) 種運動**旋轉（rotation）**，可以藉由什麼運算來達成？同學回答**傅立葉轉換（Fourier transform, FT）**，老師確認並登記學號加分：

- 對訊號 $x\left(t\right)$ 做傅立葉轉換得到 $X\left(f\right) = \mathrm{FT}\!\left[x\left(t\right)\right]$，在時頻平面上相當於將原本的時頻分布（如 Wigner 分布或 Gabor 轉換振幅）沿**順時針方向（clockwise）旋轉 $90^\circ$**（`TFW8.pdf` p. 244）：
  $$
  W_X\left(t, f\right) = W_x\left(-f, t\right), \qquad \left|G_X\left(t, f\right)\right| = \left|G_x\left(-f, t\right)\right|
  $$

### 1.2 從「順時針轉 90°」直觀理解四次傅立葉轉換回到自己

[▶ 00:59](https://youtu.be/U-xp0VNBG5Y?t=59)

在大學《信號與系統》中曾學過反覆做傅立葉轉換的性質（`TFW8.pdf` pp. 248, 257）：

- 做 **1 次** FT：$\mathrm{FT}\!\left[x\left(t\right)\right] = X\left(f\right)$ $\iff$ 順時針旋轉 **$90^\circ$**；
- 做 **2 次** FT：$\mathrm{FT}\!\left\{\mathrm{FT}\!\left[x\left(t\right)\right]\right\} = x\left(-t\right)$（時間反轉 time reversal，正變負）$\iff$ 順時針旋轉 **$180^\circ$**；
- 做 **4 次** FT：$\mathrm{FT}^4\!\left[x\left(t\right)\right] = x\left(t\right)$（回到原本的訊號自己）$\iff$ 順時針旋轉 **$360^\circ$**（轉滿一圈回到原點）。

> 【講義補充】`TFW8.pdf` p. 257 同時列出做 **3 次** FT 的結果：$\mathrm{FT}^3\!\left[x\left(t\right)\right] = X\left(-f\right) = \mathrm{IFT}\!\left[x\left(t\right)\right]$（順時針轉 $270^\circ$，等效於逆時針轉 $90^\circ$），本集課堂口頭僅舉 1 次、2 次與 4 次為例。

[▶ 01:29](https://youtu.be/U-xp0VNBG5Y?t=89) 過去在《信號與系統》裡常把「做四次傅立葉轉換回到自己」當成純代數性質背誦，但從時頻分析「每做一次 FT 就順時針轉 $90^\circ$」的幾何觀點來看，這個性質就變得非常直觀。

---

## 2. 回顧：分數傅立葉轉換（FRFT）的物理意義與實例

### 2.1 非整數次傅立葉轉換與旋轉角度換算

[▶ 02:02](https://youtu.be/U-xp0VNBG5Y?t=122)

【課堂討論】老師追問：如果今天想在時頻平面上旋轉的角度**不是 $90^\circ$ 的整數倍**（例如旋轉 $45^\circ$ 或 $30^\circ$），應該使用什麼運算？同學回答**分數傅立葉轉換（fractional Fourier transform, FRFT）**，老師確認並登記加分（`02:52–03:22` 為記錄學號與板書切換停頓）。

[▶ 02:20](https://youtu.be/U-xp0VNBG5Y?t=140) 對應講義 `TFW8.pdf` p. 255 與筆跡檔 `TFW_Write4.pdf` p. 255，FRFT 的物理意義就是對訊號執行**非整數次（$a$ 次）的傅立葉轉換**。其角度參數 $\phi$ 與傅立葉轉換次數 $a$ 的換算關係為：

$$
\phi = 0.5\, a \pi \qquad \Longleftrightarrow \qquad a = \frac{\phi}{0.5\pi}
$$

- 當 $a = 1$（做 $1$ 次 FT）：$\phi = 0.5\pi = 90^\circ$，FRFT 退化為一般傅立葉轉換；
- [▶ 02:32](https://youtu.be/U-xp0VNBG5Y?t=152) 當 $a = 0.5$（做 $0.5$ 次 FT）：$\phi = 0.25\pi = 45^\circ$，時頻分布順時針旋轉 $45^\circ$。

### 2.2 圖例回顧：矩形／sinc 函數與餘弦函數的 FRFT-Gabor 時頻圖

[▶ 03:38](https://youtu.be/U-xp0VNBG5Y?t=218)

老師用上週看過的兩組圖例複習旋轉效果：

1. **整數次旋轉（$90^\circ$）——矩形函數與 $\mathrm{sinc}$ 函數**（`TFW8.pdf` p. 249）：
   - 矩形函數 $\Pi\left(t\right)$ 的傅立葉轉換是 $\mathrm{sinc}\left(f\right)$，因此 $\Pi\left(t\right)$ 的 Wigner 分布（WDF）與 $\mathrm{sinc}\left(t\right)$ 的 Wigner 分布之間，剛好相差順時針 $90^\circ$ 的旋轉。
2. **非整數次旋轉——餘弦函數先做 FRFT 再做 Gabor 轉換**（[▶ 04:02](https://youtu.be/U-xp0VNBG5Y?t=242)，`TFW8.pdf` p. 262；`TFW_Write4.pdf` p. 262）：
   - 投影片中的六張圖分別對應角度 $\phi = 0,\; \dfrac{\pi}{6},\; \dfrac{2\pi}{6},\; \dfrac{3\pi}{6},\; \dfrac{4\pi}{6},\; \dfrac{5\pi}{6}$。
   - [▶ 04:43](https://youtu.be/U-xp0VNBG5Y?t=283) 因為 $\phi = 0.5\pi = \dfrac{3\pi}{6}$ 才是完整 $1$ 次 FT，所以其餘非零角度依 $a = \dfrac{\phi}{0.5\pi}$ 換算，分別對應不同分數次的傅立葉轉換：

| 圖號（`TFW8.pdf` p. 262） | 參數角度 $\phi$ | 對應 FT 次數 $a = \dfrac{\phi}{0.5\pi}$ | 時頻分布旋轉效果 |
|---|---|---|---|
| (a) | $0$ | $0$ 次（原訊號） | $0^\circ$（兩條水平亮帶） |
| (b) | $\dfrac{\pi}{6}$ | $\dfrac{1}{3}$ 次 FT | 順時針旋轉 $30^\circ$ |
| (c) | $\dfrac{2\pi}{6}$ | $\dfrac{2}{3}$ 次 FT | 順時針旋轉 $60^\circ$ |
| (d) | $\dfrac{3\pi}{6} = 0.5\pi$ | $\dfrac{3}{3} = 1$ 次 FT | 順時針旋轉 $90^\circ$（兩條垂直亮帶） |
| (e) | $\dfrac{4\pi}{6}$ | $\dfrac{4}{3}$ 次 FT | 順時針旋轉 $120^\circ$ |
| (f) | $\dfrac{5\pi}{6}$ | $\dfrac{5}{3}$ 次 FT | 順時針旋轉 $150^\circ$ |

> ⚠️ 逐字稿缺字：[▶ 04:32](https://youtu.be/U-xp0VNBG5Y?t=272) 原字幕將「$\frac{1}{3}, \frac{2}{3}, \frac{3}{3}, \frac{4}{3}, \frac{5}{3}$ 次傅立葉轉換」末項誤聽為「3分之1」，[▶ 05:00](https://youtu.be/U-xp0VNBG5Y?t=300) 將「$\frac{\pi}{6}$ 等於做 $\frac{1}{3}$ 次的傅立葉轉換」誤聽為「三分之四」；均依 `TFW8.pdf` p. 262 與 `TFW_Write4.pdf` p. 262 紅字註記（$\frac{1}{3}\,\mathrm{FT}$、$\frac{2}{3}\,\mathrm{FT}$）修正。

### 2.3 FRFT 的雙重意義：分數域與任意角度旋轉

[▶ 05:19](https://youtu.be/U-xp0VNBG5Y?t=319)

總結 FRFT 的兩個核心意義（`TFW8.pdf` pp. 257, 260）：

1. **訊號處理的「域（domain）」觀點**：將訊號從時域（time domain）轉換到介於時域與頻域之間的**分數域（fractional domain）**（部分像時間、部分像頻率）。
2. **時頻分析的幾何觀點**：將訊號的時頻分布沿順時針方向旋轉任意角度 $\phi$。

---

## 3. 扭曲（Twisting）與線性完整轉換（LCT）的定義

### 3.1 為什麼 FRFT 還不夠？——第 (7) 種運動 Twisting

[▶ 05:43](https://youtu.be/U-xp0VNBG5Y?t=343)

分數傅立葉轉換雖然已經是傅立葉轉換的一般化（generalization），能處理七種運動裡的第 (6) 種——**旋轉（rotation）**，但還不夠一般化。

[▶ 05:57](https://youtu.be/U-xp0VNBG5Y?t=357) 我們要處理最後一種、第 (7) 種運動：**扭曲（twisting）**（`TFW8.pdf` pp. 237, 264, 267）。

- **幾何意義**：把時頻平面上的一個矩形區域，自由變形成**任意一個面積完全相同的平行四邊形**。
- **實現工具**：必須靠**線性完整轉換（Linear Canonical Transform, LCT）**來實現。（`TFW_Write4.pdf` p. 264 在標題 Canonical 上方手寫註記「完整」，故老師口頭稱「線性完整轉換」。）

### 3.2 LCT 的定義式、結構口訣與限制條件

[▶ 06:30](https://youtu.be/U-xp0VNBG5Y?t=390)

對應講義 `TFW8.pdf` p. 264（課堂報舊版 p. 230）與筆跡檔 `TFW_Write4.pdf` p. 264，**線性完整轉換（LCT）**包含四個實數參數 $a, b, c, d$，定義如下：

- **當 $b \neq 0$ 時**：
  $$
  X_{\left(a,b,c,d\right)}\left(u\right) = \sqrt{\frac{1}{jb}}\, e^{j\pi \frac{d}{b} u^2} \int_{-\infty}^{\infty} e^{-j 2\pi \frac{1}{b} ut} e^{j\pi \frac{a}{b} t^2} x\left(t\right) dt
  $$
- **當 $b = 0$ 時**（【講義補充】`TFW8.pdf` p. 264 併列於定義中，本集重點先討論 $b \neq 0$ 的積分形式，$b = 0$ 的特例將於下集展開）：
  $$
  X_{\left(a,0,c,d\right)}\left(u\right) = \sqrt{d}\, e^{j\pi cd u^2} x\left(du\right)
  $$
- **限制條件（constraint）**：四個參數必須滿足（對應 $2 \times 2$ 矩陣行列式為 $1$，亦即確保面積守恆）：
  $$
  ad - bc = 1
  $$

[▶ 06:44](https://youtu.be/U-xp0VNBG5Y?t=404) **運算結構口訣**（`TFW_Write4.pdf` p. 264 紅字 `chirp mul. + scaled FT + chirp mul.`）：看 $b \neq 0$ 的積分式，從右往左讀其實非常規律，只需三步：

1. 輸入訊號 $x\left(t\right)$ **先乘上一個 chirp 函數** $e^{j\pi \frac{a}{b} t^2}$；
2. 再做一次**（縮放後的）傅立葉轉換**（乘上 $e^{-j 2\pi \frac{1}{b} ut}$ 並對 $t$ 積分）；
3. 最後**再乘上一個 chirp 函數** $e^{j\pi \frac{d}{b} u^2}$（以及常數係數 $\sqrt{\frac{1}{jb}}$）。

### 3.3 讀學術論文的心法：從特例理解複雜公式

[▶ 06:55](https://youtu.be/U-xp0VNBG5Y?t=415)

【口頭】老師提醒大家：第一次看到 LCT 這種帶有四個參數、一堆指數和根號的公式，不要被它嚇住就放棄不看。未來閱讀學術論文時應養成一個好習慣——**遇到再複雜的數學式，都先代幾個自己熟悉的「特例（special cases）」來測試**，把它和已知的觀念連結起來，整條公式的意義很快就會豁然開朗。

接下來課堂便依這個心法，逐一檢驗 LCT 的三個核心特例：FT、IFT 與 FRFT。

---

## 4. LCT 特例驗證（一）：傅立葉轉換與反傅立葉轉換

### 4.1 傅立葉轉換（FT）：(a, b, c, d) = (0, 1, -1, 0)

[▶ 07:22](https://youtu.be/U-xp0VNBG5Y?t=442)

【課堂討論】老師提問：在限制條件 $ad - bc = 1$ 下，參數 $\left(a, b, c, d\right)$ 取什麼值時，LCT 會退化成一般的**傅立葉轉換（FT）**？同學答對（學號末三碼 `040`，老師登記加分）：

$$
a = 0, \quad b = 1, \quad c = -1, \quad d = 0 \qquad \Longleftrightarrow \qquad \begin{bmatrix} a & b \\ c & d \end{bmatrix} = \begin{bmatrix} 0 & 1 \\ -1 & 0 \end{bmatrix}
$$

> ⚠️ 逐字稿缺字：[▶ 08:03](https://youtu.be/U-xp0VNBG5Y?t=483) 原字幕誤記「A和A都等於0，然後B等於1，然後7等於1」，[▶ 09:12](https://youtu.be/U-xp0VNBG5Y?t=552) 誤記「A和B都等0，B等一那C是不是要等一」；由限制條件 $ad - bc = 1$ 及筆跡檔 `TFW_Write4.pdf` p. 268 紅字 $\begin{bmatrix} a & b \\ c & d \end{bmatrix} = \begin{bmatrix} 0 & 1 \\ -1 & 0 \end{bmatrix}$ 確認應為 $a = d = 0,\; b = 1,\; c = -1$。

[▶ 08:30](https://youtu.be/U-xp0VNBG5Y?t=510) **逐步推導**：

1. **消去前後兩個 chirp 項**：標準傅立葉轉換
   $$
   X\left(f\right) = \int_{-\infty}^{\infty} e^{-j 2\pi ft} x\left(t\right) dt
   $$
   頭尾並沒有兩個 chirp 函數（$e^{j\pi \frac{a}{b} t^2}$ 與 $e^{j\pi \frac{d}{b} u^2}$）。因此令 $a = 0$ 且 $d = 0$，使前後兩項都變成 $e^0 = 1$ 而消失。
2. **比對中間的積分核**：此時積分內剩下 $e^{-j 2\pi \frac{1}{b} ut}$。令 $b = 1$，指數核變為 $e^{-j 2\pi ut}$；把輸出變數 $u$ 視為頻率 $f$，即與傅立葉轉換的積分核完全一致。
3. **由限制條件反推 $c$**：將 $a = 0, d = 0, b = 1$ 代入 $ad - bc = 1$：
   $$
   0 \cdot 0 - 1 \cdot c = 1 \implies c = -1
   $$

將 $\left(0, 1, -1, 0\right)$ 代回 LCT 定義式：

$$
X_{\left(0,1,-1,0\right)}\left(u\right) = \sqrt{\frac{1}{j}} \int_{-\infty}^{\infty} e^{-j 2\pi ut} x\left(t\right) dt = e^{-j\pi/4}\, \mathrm{FT}\!\left[x\left(t\right)\right]\Big|_{f=u}
$$

（以下為依定義式核對的補充說明，非逐字稿口頭展開內容：代回後在最前方會多出一個大小為 $1$ 的常數相位因子 $\sqrt{\frac{1}{j}} = e^{-j\pi/4}$，不改變振幅與時頻分布，因此講義 `TFW8.pdf` p. 268 與課堂上直接將此參數組對應為傅立葉轉換。）

### 4.2 反傅立葉轉換（IFT）：(a, b, c, d) = (0, -1, 1, 0)

[▶ 09:33](https://youtu.be/U-xp0VNBG5Y?t=573)

相對地，如果把 $b$ 與 $c$ 的正負號對調，取：

$$
a = 0, \quad b = -1, \quad c = 1, \quad d = 0 \qquad \Longleftrightarrow \qquad \begin{bmatrix} a & b \\ c & d \end{bmatrix} = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}
$$

**逐步驗證**：

1. $a = d = 0$：頭尾兩個 chirp 函數一樣消失；
2. $b = -1$：中間積分核變成
   $$
   e^{-j 2\pi \frac{1}{-1} ut} = e^{+j 2\pi ut}
   $$
   與**反傅立葉轉換（inverse Fourier transform, IFT）**的定義核 $e^{j 2\pi ft}$ 完全一致；
3. 檢驗限制條件：$ad - bc = 0 \cdot 0 - \left(-1\right)\left(1\right) = 1$，滿足要求。

代回 LCT 定義式得（同樣僅差一個單位大小的常數相位 $\sqrt{\frac{1}{-j}} = \sqrt{j} = e^{j\pi/4}$）：

$$
X_{\left(0,-1,1,0\right)}\left(u\right) = \sqrt{j} \int_{-\infty}^{\infty} e^{j 2\pi ut} x\left(t\right) dt = e^{j\pi/4}\, \mathrm{IFT}\!\left[x\left(t\right)\right]\Big|_{t \to u}
$$

---

## 5. LCT 特例驗證（二）：分數傅立葉轉換（FRFT）

### 5.1 逐項比對 LCT 與 FRFT 定義式

[▶ 10:06](https://youtu.be/U-xp0VNBG5Y?t=606)

將 LCT（`TFW8.pdf` p. 264，$b \neq 0$）與 FRFT（`TFW8.pdf` p. 255，角度參數 $\phi$）並列對照：

$$
\text{LCT}: \quad X_{\left(a,b,c,d\right)}\left(u\right) = \sqrt{\frac{1}{jb}}\, e^{j\pi \frac{d}{b} u^2} \int_{-\infty}^{\infty} e^{-j 2\pi \frac{1}{b} ut}\, e^{j\pi \frac{a}{b} t^2} x\left(t\right) dt
$$

$$
\text{FRFT}: \quad X_\phi\left(u\right) = \sqrt{1 - j\cot\phi}\, e^{j\pi \cot\phi \cdot u^2} \int_{-\infty}^{\infty} e^{-j 2\pi \csc\phi \cdot ut}\, e^{j\pi \cot\phi \cdot t^2} x\left(t\right) dt
$$

可以看出兩者的結構完全相同——都是「chirp 乘積 $\to$ 縮放 FT $\to$ chirp 乘積」，差別只在於：

- LCT 的三個指數係數分別是 $\dfrac{d}{b}$、$\dfrac{1}{b}$、$\dfrac{a}{b}$（其中頭尾兩項可各自不同）；
- FRFT 的三個指數係數分別是 $\cot\phi$、$\csc\phi$、$\cot\phi$（頭尾兩項必定相同）。

> ⚠️ 待確認：[▶ 11:00](https://youtu.be/U-xp0VNBG5Y?t=660) 在 `10:50–11:19` 老師比對 FRFT 與 LCT 公式並書寫板書期間，逐字稿僅錄得「對分數傅立葉轉換而言，那我們這一下是以後面就直接拍」並跳過約 16 秒停頓，無法確認老師在此空檔是否曾口頭提及前置係數 $\sqrt{1 - j\cot\phi}$ 與 $\sqrt{\frac{1}{jb}}$ 之間的常數相位差。

### 5.2 逐步求解參數矩陣與前置相位因子核對

[▶ 11:19](https://youtu.be/U-xp0VNBG5Y?t=679)

【課堂討論】老師提示先從中間項 $\dfrac{1}{b}$ 找線索，請同學求出讓 LCT 退化為 FRFT 的參數 $\left(a, b, c, d\right)$。同學正確答出後，老師在 [▶ 12:46](https://youtu.be/U-xp0VNBG5Y?t=766) 完整走過推導步驟：

我們需要同時滿足四個條件：

$$
\frac{1}{b} = \csc\phi, \qquad \frac{a}{b} = \cot\phi, \qquad \frac{d}{b} = \cot\phi, \qquad ad - bc = 1
$$

1. **先求 $b$**：
   由餘割函數定義 $\csc\phi = \dfrac{1}{\sin\phi}$，要讓 $\dfrac{1}{b} = \csc\phi$，立即得：
   $$
   b = \sin\phi
   $$
2. **再求 $a$ 與 $d$**：
   [▶ 13:04](https://youtu.be/U-xp0VNBG5Y?t=784) 由餘切函數定義 $\cot\phi = \dfrac{\cos\phi}{\sin\phi}$（老師課堂一度口誤說成 $\sin/\cos$ 隨即馬上自正為 $\cos/\sin$），既然已知 $b = \sin\phi$，要使 $\dfrac{a}{b} = \cot\phi$ 與 $\dfrac{d}{b} = \cot\phi$，則必須取：
   $$
   a = \cos\phi, \qquad d = \cos\phi
   $$
3. **最後由限制條件求 $c$**：
   [▶ 13:26](https://youtu.be/U-xp0VNBG5Y?t=806) 將 $a = d = \cos\phi$ 與 $b = \sin\phi$ 代入 $ad - bc = 1$：
   $$
   \cos^2\phi - c\sin\phi = 1
   $$
   對照三角恆等式 $\cos^2\phi + \sin^2\phi = 1$，可得 $-c\sin\phi = \sin^2\phi$，故：
   $$
   c = -\sin\phi
   $$

將結果寫成參數矩陣（`TFW8.pdf` p. 268）：

$$
\begin{bmatrix} a & b \\ c & d \end{bmatrix} = \begin{bmatrix} \cos\phi & \sin\phi \\ -\sin\phi & \cos\phi \end{bmatrix}
$$

這個參數矩陣剛好就是二維空間的**旋轉矩陣**！而且把特殊角度代入立刻與前面第 4 節完全吻合（`TFW8.pdf` p. 268）：

- $\phi = \dfrac{\pi}{2}$：$\begin{bmatrix} 0 & 1 \\ -1 & 0 \end{bmatrix} \implies$ 傅立葉轉換（FT）；
- $\phi = -\dfrac{\pi}{2}$：$\begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix} \implies$ 反傅立葉轉換（IFT）；
- $\phi = 0$：$\begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix} \implies$ 恆等運算（identity operation）。

> **前置係數核對**（以下**不是逐字稿內容**，是依 `TFW8.pdf` pp. 255, 264 定義式推論核對）：將 $b = \sin\phi$ 代入 LCT 前置係數得 $\sqrt{\frac{1}{j\sin\phi}}$，與 FRFT 前置係數 $\sqrt{1 - j\cot\phi}$ 看似不同，但改寫後：
> $$
> 1 - j\cot\phi = \frac{\sin\phi - j\cos\phi}{\sin\phi} = \frac{-j\left(\cos\phi + j\sin\phi\right)}{\sin\phi} = \frac{e^{j\phi}}{j\sin\phi}
> $$
> 取平方根即得 $\sqrt{1 - j\cot\phi} = e^{j\phi/2}\sqrt{\frac{1}{j\sin\phi}}$。換言之，FRFT 與取 $\left(a,b,c,d\right) = \left(\cos\phi,\sin\phi,-\sin\phi,\cos\phi\right)$ 的 LCT **只差一個與變數 $u, t$ 無關、大小為 $1$ 的常數相位因子 $e^{j\phi/2}$**（在 $\phi = \pi/2$ 時為 $e^{j\pi/4}$，剛好消去 $\sqrt{1/j} = e^{-j\pi/4}$ 使標準 FT 前方係數為 $1$），對時頻分布毫無影響。

[▶ 13:57](https://youtu.be/U-xp0VNBG5Y?t=837) 老師再次勉勵大家：透過特例對照，就能發現看似嚇人的 LCT 其實自然地把 FT、IFT、FRFT 全部囊括其中，學術論文的數學公式並沒有想像中可怕。

---

## 6. 自由度比較：FT → FRFT → LCT 的一般化層級

[▶ 14:19](https://youtu.be/U-xp0VNBG5Y?t=859)

比較這三個轉換的參數個數與**自由度（degrees of freedom）**，可以清楚看出它們層層包含的一般化關係：

| 轉換 | 參數與限制 | 自由度 | 定位 |
|---|---|---|---|
| **傅立葉轉換（FT）** | 固定轉換（相當於 LCT 中 $\left(0, 1, -1, 0\right)$） | $0$ | 基本特例（固定轉 $90^\circ$） |
| **分數傅立葉轉換（FRFT）** | $1$ 個參數（角度 $\phi$，或次數 $a$），無額外限制 | $1$ | FT 的一般化（任意角度旋轉） |
| **線性完整轉換（LCT）** | $4$ 個參數 $\left(a, b, c, d\right)$，扣掉 $1$ 個限制條件 $ad - bc = 1$ | $4 - 1 = 3$ | **比 FRFT 更一般化**（涵蓋扭曲與多種線性時頻變換） |

> 【講義補充】`TFW8.pdf` p. 268 亦列出 LCT 的其餘三類重要特例——Fresnel transform（與 chirp 做卷積）、chirp multiplication 與 scaling——以及 LCT 的可加性（p. 265）與對 WDF 的 twisting 定理（pp. 266–267），本集尚未展開。

[▶ 15:00](https://youtu.be/U-xp0VNBG5Y?t=900) 老師宣布：LCT 與時頻分析的詳細關係（包括 twisting 幾何對應與各種特例）留到**下節課（第 24 集）**繼續說明，先下課休息十分鐘。本集結束。

---

## 7. 一頁速查表

### 核心定義與公式

| 概念 | 公式／條件 | 關鍵一步／物理意義 |
|---|---|---|
| 傅立葉轉換旋轉（`TFW8.pdf` pp. 244, 257） | $W_X\left(t, f\right) = W_x\left(-f, t\right)$；$\mathrm{FT}^2\left[x\right]=x\left(-t\right)$，$\mathrm{FT}^4\left[x\right]=x\left(t\right)$ | 1 次 FT $=$ 順時針轉 $90^\circ$ $\implies$ 2 次轉 $180^\circ$（時間反轉）、4 次轉 $360^\circ$（回原點） |
| FRFT 定義與次數換算（`TFW8.pdf` p. 255） | $X_\phi\left(u\right) = \sqrt{1 - j\cot\phi}\, e^{j\pi\cot\phi\cdot u^2}\!\int_{-\infty}^{\infty}\! e^{-j2\pi\csc\phi\cdot ut} e^{j\pi\cot\phi\cdot t^2} x\left(t\right)dt$，$\phi = 0.5 a\pi$ | 做 $a$ 次（非整數次）FT；時頻分布順時針轉 $\phi$；訊號進到介於時頻之間的分數域 |
| LCT 定義（`TFW8.pdf` p. 264） | $b \neq 0$：$X_{\left(a,b,c,d\right)}\left(u\right) = \sqrt{\dfrac{1}{jb}}\, e^{j\pi\frac{d}{b} u^2}\!\int_{-\infty}^{\infty}\! e^{-j2\pi\frac{1}{b} ut} e^{j\pi\frac{a}{b} t^2} x\left(t\right)dt$<br>$b = 0$：$X_{\left(a,0,c,d\right)}\left(u\right) = \sqrt{d}\, e^{j\pi cd u^2} x\left(du\right)$，條件 $ad - bc = 1$ | 結構口訣：**先乘 chirp $\to$ 縮放 FT $\to$ 再乘 chirp**；幾何上對應時頻平面的 **twisting**（矩形 $\to$ 同面積平行四邊形） |
| LCT 自由度 | 4 參數 $\left(a,b,c,d\right)$ 扣 1 限制 $ad - bc = 1$ $\implies$ **自由度 $= 3$** | 自由度層級：FT（$0$）$\subset$ FRFT（$1$）$\subset$ LCT（$3$） |

### 本集驗證的 LCT 特例參數對照（`TFW8.pdf` p. 268）

| 特例轉換 | 參數矩陣 $\begin{bmatrix} a & b \\ c & d \end{bmatrix}$ | 推導關鍵一步（驗證 $ad - bc = 1$） |
|---|---|---|
| **傅立葉轉換（FT）** | $\begin{bmatrix} 0 & 1 \\ -1 & 0 \end{bmatrix}$ | 消去前後 chirp $\implies a = d = 0$；核 $e^{-j2\pi ut} \implies b = 1$；由 $ad-bc=1$ 得 $c = -1$ |
| **反傅立葉轉換（IFT）** | $\begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}$ | 消去前後 chirp $\implies a = d = 0$；核 $e^{+j2\pi ut} \implies b = -1$；由 $ad-bc=1$ 得 $c = 1$ |
| **分數傅立葉轉換（FRFT）** | $\begin{bmatrix} \cos\phi & \sin\phi \\ -\sin\phi & \cos\phi \end{bmatrix}$ | $\dfrac{1}{b}=\csc\phi \implies b=\sin\phi$；$\dfrac{a}{b}=\dfrac{d}{b}=\cot\phi \implies a=d=\cos\phi$；$\cos^2\phi - c\sin\phi = 1 \implies c = -\sin\phi$ |

---

## 8. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| LCT 定義式、$2\times 2$ 參數矩陣與限制 $ad - bc = 1$ | 第 24 集（`TFW8.pdf` pp. 265–273）：LCT 的可加性（矩陣相乘）、WDF 的 twisting 幾何變換、其他特例（Fresnel transform、chirp multiplication、scaling）與近軸光學系統分析 |
| FRFT 與 LCT 的時頻旋轉／扭曲能力 | Ch. IX（`TFW9.pdf`）：將傾斜或扭曲的時頻訊號透過 FRFT / LCT 轉正，進行濾波器設計與訊號分離 |
| LCT 將矩形映為同面積平行四邊形（$ad - bc = 1$） | Ch. X（`TFW10.pdf`）：搭配時頻面積取樣定理進行非平行於座標軸之訊號的高效取樣與壓縮 |

---

## 附：本集一句話總結

> **為了突破 FRFT 只能「旋轉」時頻分布的限制並實現「扭曲（twisting）」，我們引入以 $ad - bc = 1$ 約束、具備 3 個自由度的線性完整轉換（LCT）；它本質上是「先乘 chirp、做縮放 FT、再乘 chirp」，只需代入特定參數矩陣就能自然涵蓋 FT、IFT 與 FRFT。**

---

## ⚠️ 待確認清單

1. [▶ 11:00](https://youtu.be/U-xp0VNBG5Y?t=660) 在 `10:50–11:19` 老師比對 FRFT 與 LCT 定義式並寫板書期間，逐字稿出現錯字且跳過約 16 秒停頓，待確認老師是否曾口頭說明前置係數 $\sqrt{1 - j\cot\phi}$ 與 $\sqrt{\frac{1}{jb}}$ 的常數相位因子差異。

---

*筆記依據丁建均教授「時頻分析與小波轉換」11/8-1 錄影逐字稿（whisper large-v3-turbo，15:22）與講義 `TFW8.pdf`、`TFW_Write4.pdf` 整理。*
