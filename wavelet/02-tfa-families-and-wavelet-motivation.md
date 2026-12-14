---
course: 時頻分析與小波轉換（臺大電機系，丁建均）
episode: 2
lecture: 9/20-2（第二週第二節）
date: 9/20
video: https://youtu.be/lKnKFhLDtNg
notes: 講義 `TFW1.pdf`（I. Introduction）pp. 28, 31, 33–37, 40–41（筆跡檔 `TFW_Write1.pdf` pp. 31, 33–34, 36–37, 40）
---

# 第 2 集 · 9/20-2：時頻分析五大家族、高維度瓶頸與小波轉換架構 [▶ 影片](https://youtu.be/lKnKFhLDtNg)

← 上一集：[01](01-time-frequency-visualization-and-applications.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[03](03-wavelet-overview-and-stft-intro.md) →

> **課程**：時頻分析與小波轉換（Time-Frequency Analysis and Wavelet Transform），臺大電機系 — 第 2 集
> **講者**：丁建均教授
> **來源**：YouTube 錄影逐字稿（54:09，whisper large-v3-turbo）＋ 講義 `TFW1.pdf` pp. 28, 31, 33–37, 40–41、`TFW_Write1.pdf` pp. 31, 33–34, 36–37, 40
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【課堂討論】` 講者提問、學生回答
> - `【講義補充】` 講義或筆跡檔有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「時頻分析」常聽成「視頻分析／時評分析／實體分析／持平分析」，「傅立葉轉換」聽成「負力轉換／複裂轉換／負面轉換／腹力轉換」，「1-D / 2-D / 3-D」聽成「1dmg／2dmg／土台美群／11代美群／One-Dight-Mission」，「Short-Time Fourier Transform (STFT)」聽成「修泰伏列傳訊／Shorty-Fullier存負／修太浮力二純貨」，「Gabor Transform」聽成「第一本純貨」，「Wigner Distribution Function (WDF)」聽成「韋格納分布／維格納分布／瑋格大分布／偽靈感分佈」，「spectrogram」聽成「冰譜同時被強規」，「S transform」聽成「X傳封／X蝴蝴」，「Cohen's Class」聽成「Opain class」，「Gabor-Wigner Transform」聽成「Gap Week的存縫」，「generalized spectrogram」聽成「奶子是Petron Grey／Jennance Spatial Great」，「Time-Variant Basis Expansion」聽成「TIVEILEANT BASIS IMPATION／台北聯特十遍的悲喜師」，「Matching Pursuit」聽成「Maging Perseus／Mainchimp數」，「Compressive Sensing」聽成「坎虧申請／Company Sensing」，「Hilbert-Huang Transform (HHT)」聽成「Herman換純縫／Kilber換純縫／QB1純縫／Gibber換純縫／Hillabon Phon」，「黃鍔院士」聽成「華爾環院士／環兒環院士／繁栄次」，「zero crossing」聽成「Litro口型／離洞口型／Lito口徑／little頭型／利漏口型／VLOG／Lilo Coaching」，「local maximum / minimum」聽成「LocoMeshmer／Loco Mase 和 Loco Mini」，「Empirical Mode Decomposition (EMD)」聽成「EPILIC MODE DECOMO CIF」，「mother wavelet function」聽成「馬勒維維特番群／Mann-Way-Way的番組」，「convolution」聽成「Cavolution／CAMPLUSH／卡姆魯曲／膽固菌」，「downsampling」聽成「單身屏／單身比／單身體」，「orthogonal」聽成「Oso-Gono」，「JPEG 2000」聽成「JPAY2000」。以下正文一律依講義還原為正確術語，不再逐處標註。

> 這一集先回答「既然時頻分析能全面升級傅立葉轉換的頻譜應用，為何傅立葉轉換至今仍更普及」，從運算量與摩爾定律說明一維時頻分析瓶頸已被現代電腦化解；接著鳥瞰**時頻分析五大家族**（STFT、WDF、小波轉換、Time-Variant Basis Expansion、以及唯一完全不用傅立葉轉換的 Hilbert-Huang Transform 過零點原理）；最後指出傳統時頻分析在影像（4-D）與視訊（6-D）上的**維度倍增困境**，藉此引出**連續小波轉換（CWT，墨西哥帽母小波）**與為實務而大幅簡化的**1-D／2-D 離散小波轉換（DWT）濾波＋降取樣架構**，證明其輸出資料量幾乎與原訊號相同。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 為何傅立葉轉換至今仍比時頻分析普及？](#1-為何傅立葉轉換至今仍比時頻分析普及)
- [2. 時頻分析五大家族總覽](#2-時頻分析五大家族總覽)
  - [2.1 短時傅立葉轉換（STFT）家族（1946）](#21-短時傅立葉轉換stft家族1946)
  - [2.2 韋格納分布（WDF）家族（1932）](#22-韋格納分布wdf家族1932)
  - [2.3 小波轉換（1981）與時變基底展開（Time-Variant Basis Expansion）](#23-小波轉換1981與時變基底展開time-variant-basis-expansion)
  - [2.4 希爾伯特–黃轉換（HHT，1998）：唯一跳脫傅立葉轉換的架構](#24-希爾伯特黃轉換hht1998唯一跳脫傅立葉轉換的架構)
- [3. 高維度訊號的瓶頸——為什麼需要小波轉換？](#3-高維度訊號的瓶頸為什麼需要小波轉換)
- [4. 連續小波轉換（CWT）與母小波](#4-連續小波轉換cwt與母小波)
  - [4.1 CWT 定義公式與參數（位置 $a$、尺度 $b$）](#41-cwt-定義公式與參數位置-a尺度-b)
  - [4.2 母小波範例：墨西哥帽小波（Mexican Hat Wavelet）](#42-母小波範例墨西哥帽小波mexican-hat-wavelet)
  - [4.3 位置 $a$、尺度 $b$ 與頻率 $f$ 的對應關係](#43-位置-a尺度-b-與頻率-f-的對應關係)
- [5. 離散小波轉換（DWT）：一維架構與資料量分析](#5-離散小波轉換dwt一維架構與資料量分析)
  - [5.1 從精細頻譜簡化為「低頻／高頻」二分](#51-從精細頻譜簡化為低頻高頻二分)
  - [5.2 1-D DWT 濾波器組與降取樣（Downsampling）架構](#52-1-d-dwt-濾波器組與降取樣downsampling架構)
  - [5.3 輸出資料量推導：$N + L - 1 \approx N$](#53-輸出資料量推導n--l---1-approx-n)
- [6. 二維離散小波轉換（2-D DWT）與影像範例](#6-二維離散小波轉換2-d-dwt與影像範例)
- [7. 一頁速查表](#7-一頁速查表)
- [8. 與後續集數的連結](#8-與後續集數的連結)

---

## 0. 這堂課要做什麼

> 註：錄影年份的講義頁碼與現行新版 `TFW1.pdf` 有位移——課堂口頭報的 p. 28 對應新版 `TFW1.pdf` p. 31（差 3 頁），而新版講義於 pp. 32–33 補入了 WDF、Time-Variant Basis Expansion 與 HHT 過零點示意圖，因此課堂報的 p. 29、31、32、36 對應新版 `TFW1.pdf` p. 34、36、37、41（差 5 頁）。下表一律以現行講義頁碼標示。

| 主題 | 影片 | 講義 |
|---|---|---|
| 為何傅立葉轉換仍較普及？運算量與摩爾定律 | [▶ 00:00](https://youtu.be/lKnKFhLDtNg?t=0) | `TFW1.pdf` p. 28（回顧延伸） |
| 時頻分析五大家族（STFT、WDF、WT、TVBE、HHT） | [▶ 08:49](https://youtu.be/lKnKFhLDtNg?t=529) | `TFW1.pdf` p. 31；`TFW_Write1.pdf` p. 31 |
| HHT 核心直覺：不用 FT 的過零點頻率算法與 EMD | [▶ 17:51](https://youtu.be/lKnKFhLDtNg?t=1071) | `TFW1.pdf` p. 33；`TFW_Write1.pdf` p. 33 |
| 影像（4-D）與視訊（6-D）的維度倍增問題 | [▶ 25:39](https://youtu.be/lKnKFhLDtNg?t=1539) | 口頭動機銜接 |
| 連續小波轉換（CWT）與墨西哥帽母小波 | [▶ 29:24](https://youtu.be/lKnKFhLDtNg?t=1764) | `TFW1.pdf` pp. 34–36；`TFW_Write1.pdf` pp. 34, 36 |
| 1-D 離散小波轉換（DWT）架構與輸出點數分析 | [▶ 38:43](https://youtu.be/lKnKFhLDtNg?t=2323) | `TFW1.pdf` p. 37；`TFW_Write1.pdf` p. 37 |
| 2-D 離散小波轉換架構與 `peppers.bmp` 範例 | [▶ 51:26](https://youtu.be/lKnKFhLDtNg?t=3086) | `TFW1.pdf` pp. 40–41；`TFW_Write1.pdf` p. 40 |

---

## 1. 為何傅立葉轉換至今仍比時頻分析普及？

[▶ 00:00](https://youtu.be/lKnKFhLDtNg?t=0)

承接上一節課（`TFW1.pdf` p. 28）：只要傅立葉轉換（Fourier transform, FT）的應用與訊號頻寬或頻譜有關——包含取樣定理、調變與解調、濾波器設計、音樂訊號分析與特徵擷取、雷達系統分析、資料壓縮等——幾乎都可以用時頻分析（time-frequency analysis, TFA）取代，以獲得更精準的分析結果。

【課堂討論】[▶ 00:45](https://youtu.be/lKnKFhLDtNg?t=45) 老師拋出一個核心問題：**既然時頻分析在這麼多領域都能取代傅立葉轉換，為何時至今日仍是傅立葉轉換比較普及？** 同學答對：**計算量很大**（老師記下學號加分）。

- **根本原因**：傳統傅立葉轉換的輸出是**一維（1-D）**函數 $X\left(f\right)$，而時頻分析的輸出是**二維（2-D）**函數 $X\left(t, f\right)$。要計算二維分布，所需的運算量先天就遠高於一維轉換。

### 摩爾定律如何化解一維訊號的運算瓶頸

【口頭】[▶ 02:09](https://youtu.be/lKnKFhLDtNg?t=129) 雖然運算量在早期確實是致命傷，但近年已逐漸不再是顯著障礙。老師以自己 20 多年前念研究所時的親身經歷做對比：

| 時期 | 訊號規模 | 傅立葉轉換（1-D） | 時頻分析（2-D） | 體感差異 |
|---|---|---|---|---|
| 20 多年前 | 90 多萬點醫學訊號 | 約 $1$ 分鐘 | **十幾個小時**（下午 5 點開跑，隔天早上還沒算完） | 懸殊、難以實用 |
| 今日（依摩爾定律每兩年運算時間減半） | 一般訊號 | 約 $10^{-4}\text{ s}$ | 約為 FT 的 $1000$ 倍 $\implies 10^{-1}\text{ s} = 0.1\text{ s}$ | 舉一下手都要 $0.3\text{–}0.5\text{ s}$，多花 $0.1\text{ s}$ 換精準度非常划算 |
| 今日（程式寫法適當） | 90 萬～100 多萬點訊號 | 極快 | **1 秒以內**即可畫出時頻圖 | 可直接投入實務應用 |

> ⚠️ 逐字稿缺字：[▶ 05:09](https://youtu.be/lKnKFhLDtNg?t=309) 原字幕誤記「$10$ 的負四次方的一千倍是多少？$10$ 的負四次方，$0.1$ 秒」，應為「$10$ 的負一次方（$10^{-1}\text{ s} = 0.1\text{ s}$）」（緊接著 [▶ 05:41](https://youtu.be/lKnKFhLDtNg?t=341) 老師即明確對比 $10^{-4}$ 與 $10^{-1}$）。

[▶ 06:45](https://youtu.be/lKnKFhLDtNg?t=405) 事實上，時頻分析的理論早在 **1932 年**（80 多年前）就已提出；早期因軟硬體算力不足而多停留在學術論文，但隨著電腦進步，只要程式撰寫得當，一維訊號的時頻分析已可在 $1\text{ s}$ 內完成，其實務應用價值正持續攀升。

---

## 2. 時頻分析五大家族總覽

[▶ 08:49](https://youtu.be/lKnKFhLDtNg?t=529)

對應講義 `TFW1.pdf` p. 31（課堂報舊版 p. 28）與筆跡檔 `TFW_Write1.pdf` p. 31。老師先安撫大家：頁面上有大量陌生名詞，但上到第 7、8 週時，這些方法幾乎都能一看就懂。

### 2.1 短時傅立葉轉換（STFT）家族（1946）

[▶ 09:23](https://youtu.be/lKnKFhLDtNg?t=563)

- **提出年代**：約 **1946 年**。
- **核心概念**：時頻分析最基本、最直覺的形態——將輸入訊號乘上一個適當的**窗函數（window function）**（例如矩形窗 rectangular window，或高斯窗 Gaussian window），再對結果做傅立葉轉換。
- **重要特例與衍伸方法**：
  - **Gabor 轉換（Gabor transform）**：即是選用**高斯函數**作為窗函數的 STFT。
  - **頻譜圖（spectrogram）**：對 STFT 取平方（能量分布）。
  - **S 轉換（S transform）**：於 **1996 年**提出。
  - **廣義頻譜圖（generalized spectrogram）**：近年從 spectrogram 衍伸出的改良方法。
- **課程對應**：本課程 Ch. II 與 Ch. III 專門講解 STFT 與 Gabor 轉換。

### 2.2 韋格納分布（WDF）家族（1932）

[▶ 10:55](https://youtu.be/lKnKFhLDtNg?t=655)

- **提出年代**：**1932 年**。雖然 WDF 的數學形式比 STFT 複雜，但提出年代反而更早，因此 **1932 年**可視為整個時頻分析理論發明的起點。
- **目標**：希望更精準、清晰地刻畫訊號的瞬時頻率。
- **重要衍伸與結合方法**（[▶ 11:56](https://youtu.be/lKnKFhLDtNg?t=716)）：
  - **Cohen's Class Distribution**（**1966 年**）
  - **多項式韋格納分布（Polynomial Wigner Distribution）**（**1994 年**）
  - **Gabor-Wigner Transform**（**2007 年**，結合 STFT 與 WDF）
  - **Generalized Spectrogram**（課堂 [▶ 12:20](https://youtu.be/lKnKFhLDtNg?t=740) 口頭舉例為 **2009 年**之近期方法，與 `TFW7.pdf` p. 214 所引 Boggiatto et al. 2009 論文一致；但筆跡檔 `TFW_Write1.pdf` p. 31 在 generalized spectrogram 下方／Asymmetric STFT 旁標註了 **1991**）。
    > ⚠️ 待確認：[▶ 12:20](https://youtu.be/lKnKFhLDtNg?t=740) 筆跡檔 `TFW_Write1.pdf` p. 31 標註的 `1991` 究係對應 `Asymmetric STFT` 抑或另一篇 `generalized spectrogram` 文獻，待對照後續 Ch. VII 課程影片確認。
- **課程對應**：Ch. V 講解 WDF；Ch. VI、Ch. VII 介紹其他由 STFT 或 WDF 衍伸出的著名時頻分布。

> 【講義補充】`TFW1.pdf` p. 31 亦列出 STFT 衍伸之 Asymmetric STFT，以及 WDF 衍伸之 windowed WDF、Pseudo L-Wigner Distribution 與 Cohen's Class 細項（Choi-Williams、Cone-Shape、Page、Levin、Kirkwood、Born-Jordan 等）；p. 32 列出 WDF 與 Time-Variant Basis Expansion 的定義式，本集課堂未展開。

### 2.3 小波轉換（1981）與時變基底展開（Time-Variant Basis Expansion）

（註：講義 `TFW1.pdf` p. 31 編號順序為 (3) Time-Variant Basis Expansion、(4) Wavelet Transform；課堂講解時先介紹小波轉換，再介紹 Time-Variant Basis Expansion。）

1. **小波轉換（Wavelet Transform）**[▶ 13:45](https://youtu.be/lKnKFhLDtNg?t=825)：
   - **提出年代**：**1981 年**（相對較晚）。
   - **定位爭議**：部分課本與文獻會將小波轉換歸為時頻分析的一種，但其數學與實作形態與一般時頻分析有許多差異，學者間對是否應歸入時頻分析仍有爭論。
   - **課程對應**：本學期最後約三分之一（約 4 週）將深入探討小波轉換。
2. **時變基底展開（Time-Variant Basis Expansion）**[▶ 14:48](https://youtu.be/lKnKFhLDtNg?t=888)：
   - 雖然這個總稱較少見（筆跡檔 `TFW_Write1.pdf` p. 31 註記為 `generalization of Fourier series`），但底下的代表方法非常知名：
     - **Matching Pursuit**（**1993 年**）
     - **壓縮感知（Compressive Sensing）**（**2006 年**）
   - **核心想法**：打破傳統傅立葉分析固定頻率的基底架構，改以瞬時頻率會隨時間改變的基底函數進行展開。近年在音訊／語音處理、影像處理與機器學習中皆被廣泛運用。
   - 【講義補充】`TFW1.pdf` p. 31 亦列出 Prolate Spheroidal Wave Function（筆跡檔標註 1961 年），本集未講。

### 2.4 希爾伯特–黃轉換（HHT，1998）：唯一跳脫傅立葉轉換的架構

[▶ 16:15](https://youtu.be/lKnKFhLDtNg?t=975)

- **提出者**：我國中央研究院**黃鍔（Norden E. Huang）**院士（筆跡檔 `TFW_Write1.pdf` p. 31 標註 **1998 年**）。
  - 【口頭】黃鍔院士曾任中央大學數據中心主任，是訊號處理領域**第一位**獲選中研院院士的學者（第二位為臺大電機系李琳山教授），HHT 也是少數由國人提出、至今在國際間仍廣為使用的數學分析工具。
- **真正偉大之處（非只因國產）**：[▶ 17:51](https://youtu.be/lKnKFhLDtNg?t=1071) HHT 是上述五大家族中，**唯一一個從頭到尾完全不需要用到傅立葉轉換**就能做頻譜／時頻分析的方法！（STFT、WDF、小波轉換等最終都離不開傅立葉轉換的架構。）

#### 不用傅立葉轉換，如何算出訊號頻率？——過零點（Zero Crossing）原理

[▶ 18:54](https://youtu.be/lKnKFhLDtNg?t=1134) 對應新版講義 `TFW1.pdf` p. 33（詳細內容將於第 10–11 週 Ch. XI 介紹）。

在高中物理學過傅立葉轉換之前，我們早就知道如何由波形求頻率：**週期（period）$T$** 是訊號變回原樣所需的時間，而**頻率（frequency）**就是週期的倒數 $f = \dfrac{1}{T}$。

**課堂板書例題**（[▶ 19:30](https://youtu.be/lKnKFhLDtNg?t=1170)）：假設有一段時間長度為 $2\text{ s}$ 的振盪波形：

1. **人工數週期**：
   - 依序數出這 $2\text{ s}$ 內完整經歷了 $4$ 個週期再加上半個週期，共 **$4.5$ 個週期**。
   - 平均每個週期長度為：
     $$T = \frac{2}{4.5}\text{ s}$$
   - 故頻率為週期的倒數：
     $$f = \frac{1}{T} = \frac{4.5}{2} = 2.25\text{ Hz}$$
   > ⚠️ 逐字稿缺字：[▶ 20:30](https://youtu.be/lKnKFhLDtNg?t=1230) 原字幕誤記「每個週期是不是就是 $2.5$」，實為口誤或漏字，下一句老師即明確寫出 $T = 2 \div 4.5$。

2. **電腦自動化算法——過零點（Zero Crossing）計數**（[▶ 21:33](https://youtu.be/lKnKFhLDtNg?t=1293)）：
   - 電腦不方便用肉眼辨識「哪裡算變回原樣」，因此黃鍔院士採用極為直觀的指標：**過零點（zero crossing）**——訊號從正變負或從負變正、穿越 $0$ 軸的點。
   - **關鍵關係**：觀察一個完整週期的餘弦函數 $\cos\theta$（$\theta \in \left[0^\circ, 360^\circ\right]$），它恰在 $90^\circ$ 與 $270^\circ$ 兩處等於 $0$。因此：
     $$\mathbf{2\text{ 個過零點} = 1\text{ 個週期}}$$
   - 由此得過零點頻率公式（`TFW1.pdf` p. 33）：
     $$f = \frac{\text{number of zero crossings}}{2 \times \left(\text{time duration}\right)}$$
   - **驗證課堂 $2\text{ s}$ 例題**：區間內部共有 $8$ 個過零點，左右兩個端點邊界各計為半個（$0.5$ 個）過零點，合計：
     $$\text{zero crossings} = 8 + 2 \times 0.5 = 9$$
     週期數為 $9 / 2 = 4.5$，故：
     $$f = \frac{9}{2 \times 2} = 2.25\text{ Hz}$$
     完全不需要任何傅立葉轉換或複雜積分！

   > 註：現行新版講義 `TFW1.pdf` / `TFW_Write1.pdf` p. 33 所繪之三角波範例在 $t \in \left[0, 2\right]$ 內恰有 $4$ 個完整週期、$8$ 個過零點，故算得 $T = \dfrac{2}{4} = 0.5\text{ s}$、$f = \dfrac{8}{2 \times 2} = 2\text{ Hz}$，與課堂板書例題（$4.5$ 週期、$9$ 過零點、$2.25\text{ Hz}$）數字不同，但原理完全一致。

#### 過零點法的盲點與經驗模態分解（EMD）

[▶ 24:06](https://youtu.be/lKnKFhLDtNg?t=1446)

- **盲點**：過零點計數法要求訊號的**局部極大值（local maximum）必須大於 $0$**、**局部極小值（local minimum）必須小於 $0$**。如果整個訊號向上平移（例如疊加了一個緩慢變動的直流或低頻趨勢），導致所有局部極大值與極小值都大於 $0$，訊號就會**完全沒有過零點**，無法計算頻率！
- **解法**：HHT 的核心前置步驟就是將原始訊號拆解，把緩慢變化的趨勢分離出去，使拆解出的每個振盪分量都滿足「局部極大值 $> 0$、局部極小值 $< 0$」。這個拆解過程就是黃鍔院士提出的**經驗模態分解（Empirical Mode Decomposition, EMD）**（`TFW_Write1.pdf` p. 33 示意圖；細節將於 Ch. XI 詳解）。

---

## 3. 高維度訊號的瓶頸——為什麼需要小波轉換？

[▶ 25:39](https://youtu.be/lKnKFhLDtNg?t=1539)

【口頭】在尚未修過這門課的同學中，聽過 STFT 的可能不到 $10\%$，但聽過**小波轉換（wavelet transform）**的至少有 $20\text{–}30\%$，因為小波轉換在**影像處理（image processing）**與**視訊處理（video processing）**中佔據關鍵地位。

為什麼不能直接拿 STFT 或 WDF 等傳統時頻分析去處理影像與視訊？關鍵在於**維度倍增（dimension doubling）**問題（[▶ 26:43](https://youtu.be/lKnKFhLDtNg?t=1603)）：

| 訊號類型 | 輸入維度 | 傳統時頻分析輸出維度 | 運算可行性 |
|---|---|---|---|
| 一維訊號（如聲音、語音） | 1-D（$t$） | **2-D**（$t, f$） | 現代電腦已可輕鬆應付（$< 1\text{ s}$） |
| 影像（Image） | 2-D（$x, y$） | **4-D**（$x, y, f_x, f_y$） | 電腦運算與儲存極為麻煩 |
| 視訊（Video） | 3-D（$x, y, t$） | **6-D**（$x, y, t, f_x, f_y, f_t$） | 直接 **out of memory**，根本無法計算 |
| 一般 $n$ 維訊號 | $n$-D | **$2n$-D** | 維度爆炸 |

然而，影像與視訊的頻率成分同樣常隨空間位置或時間劇烈變化，我們依然需要類似時頻分析的工具。為了解決高維度的運算與資料量瓶頸，就需要引入**小波轉換**——從實務角度來看，常用的離散小波轉換可視為時頻分析的**大幅簡化版本**。

---

## 4. 連續小波轉換（CWT）與母小波

[▶ 29:24](https://youtu.be/lKnKFhLDtNg?t=1764)

小波轉換分為兩大類：**連續小波轉換（Continuous Wavelet Transform, CWT）**與**離散小波轉換（Discrete Wavelet Transform, DWT）**。在進入實務上最常用的 DWT 之前，先看最原始的連續版本。

### 4.1 CWT 定義公式與參數（位置 $a$、尺度 $b$）

[▶ 29:58](https://youtu.be/lKnKFhLDtNg?t=1798) 對應講義 `TFW1.pdf` p. 34（課堂報舊版 p. 29 上方）與 `TFW_Write1.pdf` p. 34。

給定一維連續輸入訊號 $x\left(t\right)$，其正向**連續小波轉換（forward CWT）**定義為：

$$
X\left(a, b\right) = \frac{1}{\sqrt{b}} \int_{-\infty}^{\infty} x\left(t\right)\,\psi\!\left(\frac{t - a}{b}\right) dt
$$

- **符號讀法**：希臘字母 $\psi$（psi）唸作 `/saɪ/`（類似「賽」，【口頭】老師打趣說就像江南大叔 PSY）。日後課程中唸到 $\psi\left(t\right)$，並非指三角函數 $\sin\left(t\right)$，而是指**母小波函數（mother wavelet function）**。
- **母小波特性**：$\psi\left(t\right)$ 通常是一個**高頻（振盪）**的局部化函數，且種類繁多（如 Mexican hat、Haar、Daubechies、triangular wavelet 等）。
- **輸出參數比較**（`TFW1.pdf` p. 34）：與傳統時頻分析一樣，1-D 輸入經 CWT 後產生 2-D 輸出 $X\left(a, b\right)$，差別在於第二個參數不是頻率 $f$，而是**尺度（scaling）$b$**：

| 轉換 | 輸出函數 | 參數物理意義 |
|---|---|---|
| 傅立葉轉換（FT） | $X\left(f\right)$ | $f$：頻率（frequency） |
| 時頻分析（TFA） | $X\left(t, f\right)$ | $t$：時間（time），$f$：頻率（frequency） |
| 連續小波轉換（CWT） | $X\left(a, b\right)$ | $a$：時間／位置（location），$b$：尺度／寬度（scaling） |

> 【講義補充】`TFW1.pdf` pp. 34–35 另列出反轉換公式 $x\left(t\right) = \sum_a \sum_b X\left(a, b\right)\varphi_{a,b}\left(t\right)$、$\varphi_{a,b}\left(t\right)$ 與 $\psi\left(t\right)$ 之雙正交（dual orthogonal）積分條件，以及 $\psi\left(t\right)$ 具限時支撐（finite time interval）的限制，本集課堂未展開。

### 4.2 母小波範例：墨西哥帽小波（Mexican Hat Wavelet）

[▶ 31:33](https://youtu.be/lKnKFhLDtNg?t=1893) 對應講義 `TFW1.pdf` p. 36（課堂報舊版 p. 31）與 `TFW_Write1.pdf` p. 36。

一種常見的母小波稱為**墨西哥帽小波（Mexican hat wavelet）**，又稱 **Laplacian of Gaussian（LoG）**，構造方式是取高斯函數 $e^{-\pi t^2}$ 做**二次微分**再乘上正規化常數：

1. **一階微分**：
   $$
   \frac{d}{dt} e^{-\pi t^2} = -2\pi t\,e^{-\pi t^2}
   $$
2. **二階微分**（利用乘法微分律，`TFW_Write1.pdf` p. 36）：
   $$
   \frac{d^2}{dt^2} e^{-\pi t^2} = -2\pi\,e^{-\pi t^2} + \left(-2\pi t\right)^2 e^{-\pi t^2} = \left(-2\pi + 4\pi^2 t^2\right) e^{-\pi t^2} = -2\pi\left(1 - 2\pi t^2\right) e^{-\pi t^2}
   $$
3. **乘上負正規化常數**，得到標準墨西哥帽母小波公式（`TFW1.pdf` p. 36）：
   $$
   \psi\left(t\right) = \frac{2^{5/4}}{\sqrt{3}}\left(1 - 2\pi t^2\right) e^{-\pi t^2}
   $$

**波形幾何直覺**（[▶ 32:38](https://youtu.be/lKnKFhLDtNg?t=1958)）：
- 原本的高斯函數 $e^{-\pi t^2}$ 呈鐘形（中間高、兩側平滑遞減至 $0$）。
- 前方乘上二次多項式 $\left(1 - 2\pi t^2\right)$ 後：當 $\left|t\right|$ 較小時函數值為正（形成中央尖峰）；當 $\left|t\right|$ 增大超過 $\dfrac{1}{\sqrt{2\pi}}$ 後轉為負值（兩側下凹）。
- 雖然二次多項式本身會隨 $\left|t\right| \to \infty$ 發散，但後方乘上快速衰減的 $e^{-\pi t^2}$ 後，兩側隨即被壓回並趨近於 $0$。
- 整體形狀宛如電影中「中間尖起、兩旁帽緣下垂」的墨西哥帽，因而得名。

### 4.3 位置 $a$、尺度 $b$ 與頻率 $f$ 的對應關係

[▶ 34:12](https://youtu.be/lKnKFhLDtNg?t=2052) 觀察 `TFW1.pdf` p. 36 中繪製的 $\dfrac{1}{\sqrt{b}}\,\psi\!\left(\dfrac{t - a}{b}\right)$ 六張圖形：

1. **位置參數 $a$ 控制中心點**（第一排：固定 $b = 1$，取 $a = 2, 6, 10$）：
   - $a = 2$ 時波形峰頂落在 $t = 2$；$a = 6$ 時落在 $t = 6$；$a = 10$ 時落在 $t = 10$。因此 $a$ 純粹用來平移母小波的**時間位置**。
2. **尺度參數 $b$ 控制寬度與平緩程度**（第二排：固定 $a = 6$，取 $b = 0.5, 2, 3$）：
   - 【課堂討論】[▶ 34:44](https://youtu.be/lKnKFhLDtNg?t=2084) 老師提問：因為 $b$ 放在分母 $\psi\!\left(\dfrac{t - a}{b}\right)$，究竟是 $b$ 越大還是越小，會讓母小波變動越平緩？同學答對（記學號加分）：**$b$ 越大越平緩**。
   - **理由**：$t - a$ 除以較大的 $b$ 時，引數變化變慢，波形被橫向拉寬；反之 $b$ 越小時，波形在極短時間內完成劇烈起伏。
3. **尺度 $b$ 與頻率 $f$ 的反向關係**（[▶ 37:32](https://youtu.be/lKnKFhLDtNg?t=2252)，`TFW_Write1.pdf` p. 34）：
   - **$b$ 較大（$b \uparrow$）**：波形較寬、變化平緩 $\implies$ 對應訊號的**低頻成分（$f \downarrow$）**。
   - **$b$ 較小（$b \downarrow$）**：波形較窄、變化劇烈 $\implies$ 對應訊號的**高頻成分（$f \uparrow$）**。

雖然「尺度（scaling）」與「頻率（frequency）」概念並不完全等同，但兩者存在明確的反向關聯，這正是許多文獻將小波轉換視為時頻分析一員的原因。

---

## 5. 離散小波轉換（DWT）：一維架構與資料量分析

[▶ 38:43](https://youtu.be/lKnKFhLDtNg?t=2323)

### 5.1 從精細頻譜簡化為「低頻／高頻」二分

讀者可能會立刻發現一個矛盾：**剛剛說 CWT 把 1-D 輸入 $x\left(t\right)$ 變成 2-D 輸出 $X\left(a, b\right)$，那對 $n$-D 訊號不也一樣變成 $2n$-D 嗎？這樣要怎麼處理影像與視訊？**

關鍵在於：最原始的連續小波轉換確實仍有維度倍增問題；但後來數學家以**實務應用為導向**，將小波轉換做了大幅簡化，發展出**離散小波轉換（Discrete Wavelet Transform, DWT）**（由 CWT 過渡到 DWT 的完整數學推導較複雜，將於第 12–14 週介紹）。

簡化的核心思想（[▶ 40:15](https://youtu.be/lKnKFhLDtNg?t=2415)）：
- 傳統時頻分析會在每個時刻把所有頻率（例如 $-400\text{ Hz}$ 到 $+400\text{ Hz}$）的能量都精細算出來。
- 但許多工程應用根本不需要這麼細的頻率解析：
  - **邊緣偵測（edge detection）**：只需要把訊號分成「低頻（非邊緣）」與「高頻（邊緣）」即可，通常不需要知道邊緣精確是幾赫茲。
  - **去雜訊（denoising）**：通常只要區分「低頻（主要訊號）」與「高頻（雜訊）」。
- 因此，**DWT 刻意犧牲頻率分析的精細度，只將頻率一分為二——低頻成分與高頻成分**。

> ⚠️ 逐字稿缺字：[▶ 41:49](https://youtu.be/lKnKFhLDtNg?t=2509) 原字幕誤記「第一種是批評，第二種是批評」，應為「第一種是低頻，第二種是高頻」。

### 5.2 1-D DWT 濾波器組與降取樣（Downsampling）架構

[▶ 42:52](https://youtu.be/lKnKFhLDtNg?t=2572) 對應講義 `TFW1.pdf` p. 37（課堂報舊版 p. 32）與 `TFW_Write1.pdf` p. 37。

對於長度為 $N$ 點的離散輸入訊號 $x\left[n\right]$，1-D DWT 的系統流程如下：

```text
                       L points                             (N+L-1)/2 points
                 ┌──────────────────┐   x_L[n]    ┌─────┐
              ┌─►│ lowpass filter   ├────────────►│ ↓ 2 ├──► x_{1,L}[n]（低頻成分）
   x[n]       │  │      g[n]        │  N+L-1 pts  └─────┘
 (N points) ──┤  └──────────────────┘
              │  ┌──────────────────┐   x_H[n]    ┌─────┐
              └─►│ highpass filter  ├────────────►│ ↓ 2 ├──► x_{1,H}[n]（高頻成分）
                 │      h[n]        │  N+L-1 pts  └─────┘
                 └──────────────────┘                       (N+L-1)/2 points
```

兩個核心步驟：

1. **濾波（卷積 Convolution）**：
   將 $x\left[n\right]$ 分別與長度皆為 $L$ 點的**低通濾波器（low-pass filter）$g\left[n\right]$** 與**高通濾波器（high-pass filter）$h\left[n\right]$** 做離散卷積：
   $$
   x_L\left[n\right] = \sum_k x\left[n - k\right] g\left[k\right], \qquad
   x_H\left[n\right] = \sum_k x\left[n - k\right] h\left[k\right]
   $$
   - 其中高通濾波器 $h\left[n\right]$ 與前述 CWT 的母小波 $\psi\left(t\right)$ 有密切對應關係；
   - 低通濾波器 $g\left[n\right]$ 則與 $h\left[n\right]$ 之間滿足**正交（orthogonal）**關係。

2. **降取樣（Downsampling，$\downarrow 2$）**（[▶ 44:25](https://youtu.be/lKnKFhLDtNg?t=2665)）：
   - 一般降取樣器 $\downarrow Q$ 的定義為：輸入 $y\left[n\right]$，輸出 $y\left[Qn\right]$（每 $Q$ 點取一點）。
   - 此處取 $Q = 2$（圖中向下箭頭旁寫 $2$），即**每兩點取一點**：只保留偶數索引點 $n = 0, 2, 4, 6, 8, \dots$，捨棄奇數索引點 $1, 3, 5, 7, 9, \dots$。
   - 合併卷積與降取樣，得到 1-D DWT 的兩個最終輸出：
     $$
     x_{1,L}\left[n\right] = x_L\left[2n\right] = \sum_k x\left[2n - k\right] g\left[k\right] \quad\text{（}x\left[n\right]\text{ 的低頻成分）}
     $$
     $$
     x_{1,H}\left[n\right] = x_H\left[2n\right] = \sum_k x\left[2n - k\right] h\left[k\right] \quad\text{（}x\left[n\right]\text{ 的高頻成分）}
     $$

### 5.3 輸出資料量推導：$N + L - 1 \approx N$

[▶ 46:03](https://youtu.be/lKnKFhLDtNg?t=2763)

DWT 犧牲頻率精細度換來的最大回報，是**輸出總資料量幾乎與輸入一模一樣**。我們一步一步驗證（`TFW_Write1.pdf` p. 37）：

1. **卷積後的點數**：
   - 【課堂討論】[▶ 46:33](https://youtu.be/lKnKFhLDtNg?t=2793) 老師提問：$N$ 點訊號與 $L$ 點濾波器做卷積後，輸出共有多少點？同學答對（記學號加分）：**$N + L - 1$ 點**（老師強調這是必須牢記的卷積長度公式；例：$100$ 點與 $10$ 點卷積得 $100 + 10 - 1 = 109$ 點）。
   - 故 $x_L\left[n\right]$ 與 $x_H\left[n\right]$ 的長度皆為 $N + L - 1$ 點。
2. **降取樣 $\downarrow 2$ 後的點數**：
   - 每兩點取一點，兩條支路各自的長度減半：
     $$
     \text{len}\!\left(x_{1,L}\right) \approx \frac{N + L - 1}{2}, \qquad
     \text{len}\!\left(x_{1,H}\right) \approx \frac{N + L - 1}{2}
     $$
   > ⚠️ 逐字稿缺字：[▶ 47:04](https://youtu.be/lKnKFhLDtNg?t=2824) 原字幕漏掉「二分之一」而寫成「做完 downsampling 之後長度會變成 $N + L - 1$ 點」，緊接著 [▶ 47:39](https://youtu.be/lKnKFhLDtNg?t=2859) 老師即明確說明 $x_{1,L}$ 與 $x_{1,H}$ 各自點數為 $\dfrac{N + L - 1}{2}$。
3. **兩者合計的總輸出點數**：
   $$
   \text{總輸出點數} = \frac{N + L - 1}{2} + \frac{N + L - 1}{2} = N + L - 1
   $$
4. **實務尺度比較（為何 $L \ll N$）**（[▶ 48:13](https://youtu.be/lKnKFhLDtNg?t=2893)）：
   - **濾波器長度 $L$ 非常短**：實務上影像處理常用 $L = 8$ 點（學期末範例亦用 $8$ 點）就有很好效果；壓縮標準 JPEG 2000 也只使用極短點數的小波濾波器（約 $5\text{–}9$ 點級別）；即使追求更高精度，$10\text{–}12$ 點也已足夠。
     > ⚠️ 逐字稿缺字／⚠️ 待確認：[▶ 48:46](https://youtu.be/lKnKFhLDtNg?t=2926) 課堂口頭提及 JPEG 2000 所用濾波器點數時，whisper 轉錄為「7.5，它那個 9 點」（推測原話可能為「7 點、5 點或 9 點」等），但本段講義未列出具體點數，待直接回聽原影片確認。
   - **輸入長度 $N$ 通常很大**：以數位影像單一列（row）或單一行（column）為例，600 萬畫素約為 $2000 \times 3000$，3000 萬畫素約為 $5000 \times 6000$，隨便一條列或行都有 $N \ge 1000$ 點以上。
   - **結論**：因為 $L \ll N$，多出的 $L - 1$ 點微不足道，因此：
     $$
     N + L - 1 \approx N
     $$

也就是說，1-D 訊號經 DWT 後分裂成兩個約為原長度一半的子訊號（低頻、高頻），總資料量與原訊號幾乎相等，運算量也大幅縮減。

> 【講義補充】`TFW1.pdf` pp. 38–39 另以 2-point Haar wavelet（$g\left[n\right]$ 取兩點平均、$h\left[n\right]$ 取兩點之差）並對照 2-point DFT 舉例說明 DWT 運作方式，本集課堂跳過未講。

---

## 6. 二維離散小波轉換（2-D DWT）與影像範例

[▶ 51:26](https://youtu.be/lKnKFhLDtNg?t=3086)

對應講義 `TFW1.pdf` pp. 40–41（課堂報舊版 p. 36）與筆跡檔 `TFW_Write1.pdf` p. 40。

對於大小為 $M \times N$ 的二維影像訊號 $x\left[m, n\right]$，令 **$m$ 為縱軸（列）**、**$n$ 為橫軸（行）**：

> ⚠️ 逐字稿缺字：[▶ 51:26](https://youtu.be/lKnKFhLDtNg?t=3086) 原字幕將「$m$ 當成縱軸、$n$ 當成橫軸」兩者都聽成大寫 `N`，依講義 `TFW1.pdf` p. 40 圖示修正為 $m$（縱軸）、$n$（橫軸）。

### 兩階段可分離架構（Separable 2-D DWT）

1. **第一階段（沿橫軸 $n$ 做 1-D DWT）**：
   - 分別沿 $n$ 方向通過低通濾波器 $g\left[n\right]$ 與高通濾波器 $h\left[n\right]$，再沿 $n$ 方向降取樣 $\downarrow 2$，得到橫軸低頻 $v_{1,L}\left[m, n\right]$ 與橫軸高頻 $v_{1,H}\left[m, n\right]$。
   - 每個中間結果的尺寸約為 $M \times \dfrac{N + L - 1}{2} \approx M \times \dfrac{N}{2}$（寬度減半）。
2. **第二階段（沿縱軸 $m$ 做 1-D DWT）**：
   - 再將 $v_{1,L}\left[m, n\right]$ 與 $v_{1,H}\left[m, n\right]$ 各自沿縱軸 $m$ 通過 $g\left[m\right]$、$h\left[m\right]$ 並降取樣 $\downarrow 2$，最終產出 **4 張子圖（subbands）**：

| 輸出子圖 | 橫軸（$n$）成分 | 縱軸（$m$）成分 | 單張尺寸估算 |
|---|---|---|---|
| $x_{1,L}\left[m, n\right]$ | 低頻 | 低頻 | $\dfrac{M + L - 1}{2} \times \dfrac{N + L - 1}{2} \approx \dfrac{MN}{4}$ |
| $x_{1,H1}\left[m, n\right]$ | 低頻 | 高頻 | $\dfrac{M + L - 1}{2} \times \dfrac{N + L - 1}{2} \approx \dfrac{MN}{4}$ |
| $x_{1,H2}\left[m, n\right]$ | 高頻 | 低頻 | $\dfrac{M + L - 1}{2} \times \dfrac{N + L - 1}{2} \approx \dfrac{MN}{4}$ |
| $x_{1,H3}\left[m, n\right]$ | 高頻 | 高頻 | $\dfrac{M + L - 1}{2} \times \dfrac{N + L - 1}{2} \approx \dfrac{MN}{4}$ |

### 影像範例（`peppers.bmp`，`TFW1.pdf` p. 41）與總資料量

[▶ 52:34](https://youtu.be/lKnKFhLDtNg?t=3154)

將標準測試影像 `peppers.bmp`（約 $512 \times 512$）做一次 2-D DWT 後，影像被拆成四個象限的子圖：左上為 $x_{1,L}$，左下為 $x_{1,H1}$，右上為 $x_{1,H2}$，右下為 $x_{1,H3}$。
- 因為橫軸與縱軸各做了一次 $\downarrow 2$ 降取樣，每一張子圖的面積都只有原圖的約 **$\dfrac{1}{4}$**；
- 四張子圖加起來的總資料量為：
  $$
  4 \times \frac{M + L - 1}{2} \times \frac{N + L - 1}{2} = \left(M + L - 1\right)\left(N + L - 1\right) \approx MN
  $$
  與原影像幾乎一模一樣！代價僅是犧牲了頻率分析的精細度（只分辨各方向的高低頻，而非細算每個頻率的能量）。

> 【講義補充】筆跡檔 `TFW_Write1.pdf` p. 40 進一步標註四個子圖在影像處理上的物理意義：$x_{1,L}$ 為 $1/4$ 縮圖、$x_{1,H1}$ 對應水平邊緣（horizontal edges）、$x_{1,H2}$ 對應垂直邊緣（vertical edges）、$x_{1,H3}$ 對應角點與雜訊（corners / noise）；`TFW1.pdf` pp. 42–43 另有 3 次 2-D DWT 與應用清單，本集未講（留待下集）。

（[▶ 53:50](https://youtu.be/lKnKFhLDtNg?t=3230) 老師宣布下課休息 10 分鐘，接著進行第三節課，本集結束。）

---

## 7. 一頁速查表

### 時頻分析五大家族（`TFW1.pdf` p. 31）

| 家族 | 代表年份 | 核心機制／重要延伸 | 課程章節 |
|---|---|---|---|
| (1) STFT | 1946 | 訊號乘窗函數後做 FT；含 Gabor（高斯窗）、spectrogram、S transform (1996)、generalized spectrogram | Ch. II–III, VII |
| (2) WDF | 1932 | 理論最早起點；延伸 Cohen's Class (1966)、Polynomial WDF (1994)、Gabor-Wigner (2007) | Ch. V–VII |
| (3) Time-Variant Basis Expansion | 1993 / 2006 | 以時變頻率基底展開（傅立葉級數推廣）；含 Matching Pursuit (1993)、Compressive Sensing (2006) | —（概論） |
| (4) Wavelet Transform | 1981 | 以尺度 $b$ 取代頻率 $f$；DWT 大幅簡化為濾波＋降取樣，適合 2-D/3-D 訊號 | Ch. XII–XV |
| (5) Hilbert-Huang Transform (HHT) | 1998 | 黃鍔院士提出；**唯一完全不用 FT**，以 EMD＋過零點求瞬時頻率 | Ch. XI |

### 核心公式與推導關鍵一步

| 概念 | 公式 | 關鍵一步／物理意義 |
|---|---|---|
| HHT 過零點頻率（`TFW1.pdf` p. 33） | $f = \dfrac{\text{number of zero crossings}}{2 \times \left(\text{time duration}\right)}$ | 1 個週期有 2 個過零點；前提是局部極大 $>0$、局部極小 $<0$，不滿足時須先做 **EMD** |
| 連續小波轉換 CWT（`TFW1.pdf` p. 34） | $X\left(a, b\right) = \dfrac{1}{\sqrt{b}} \displaystyle\int_{-\infty}^{\infty} x\left(t\right)\,\psi\!\left(\dfrac{t - a}{b}\right) dt$ | $a$ 調位置、$b$ 調寬度（分母越寬越平緩）：$b \uparrow \iff f \downarrow$，$b \downarrow \iff f \uparrow$ |
| 墨西哥帽母小波（`TFW1.pdf` p. 36） | $\psi\left(t\right) = \dfrac{2^{5/4}}{\sqrt{3}}\left(1 - 2\pi t^2\right) e^{-\pi t^2}$ | 由 $\dfrac{d^2}{dt^2} e^{-\pi t^2} = -2\pi\left(1 - 2\pi t^2\right)e^{-\pi t^2}$ 乘負常數而來；中間正峰、兩側下凹並由指數壓回 $0$ |
| 1-D DWT（`TFW1.pdf` p. 37） | $x_{1,L}\left[n\right] = \displaystyle\sum_k x\left[2n - k\right] g\left[k\right]$，$x_{1,H}\left[n\right] = \displaystyle\sum_k x\left[2n - k\right] h\left[k\right]$ | $N$ 點與 $L$ 點卷積得 $N+L-1$ 點；兩路各經 $\downarrow 2$ 減半後相加仍為 $N+L-1 \approx N$（$L \ll N$） |
| 2-D DWT（`TFW1.pdf` p. 40） | 先沿橫軸 $n$、再沿縱軸 $m$ 做 $g, h$ 濾波與 $\downarrow 2$ | 產出 $x_{1,L}, x_{1,H1}, x_{1,H2}, x_{1,H3}$ 四張子圖，每張約 $\dfrac{MN}{4}$，總資料量仍約 $MN$ |

### 傳統時頻分析 vs. 離散小波轉換

| 比較面向 | 傳統時頻分析（STFT、WDF 等） | 離散小波轉換（DWT） |
|---|---|---|
| 輸出維度（$n$-D 輸入） | **$2n$-D**（影像變 4-D、視訊變 6-D） | **維持 $n$-D**，總點數幾乎不變（$\approx N$ 或 $MN$） |
| 頻率解析度 | 精細分析每個頻率的能量分布 | 粗略二分（各軸只分低頻與高頻） |
| 運算與記憶體開銷 | 一維訊號可行，高維訊號極易 out of memory | 極低（濾波器 $L$ 僅約 $8\text{–}12$ 點），適合影像與視訊 |

---

## 8. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 2-D DWT 四個子圖的幾何意義與多次分解 | 第 03 集（`TFW1.pdf` pp. 40–43）接續講解邊緣／角點意義、多層小波與應用，並正式進入 Ch. II STFT |
| STFT 與 Gabor 轉換（矩形窗 vs. 高斯窗） | Ch. II–III（`TFW2–3.pdf`）完整定義、解析度分析與實作 |
| WDF、Cohen's Class、Gabor-Wigner、S Transform、Generalized Spectrogram | Ch. V–VII（`TFW5–7.pdf`）逐一推導數學性質、交叉項問題與改良方法 |
| HHT、過零點與 EMD | Ch. XI（`TFW11.pdf`）完整介紹 Hilbert Transform、IMF 條件與 EMD 演算法 |
| CWT 與 DWT 的數學推導、正交濾波器設計與 JPEG 2000 | Ch. XII–XV（`TFW12–15.pdf`）從 Haar 到 Daubechies 小波、多重解析度分析與影像壓縮應用 |

---

## 附：本集一句話總結

> **現代算力雖已化解一維時頻分析（以 STFT、WDF 為主，輔以唯一不用傅立葉轉換的 HHT）的運算瓶頸，但面對影像（4-D）與視訊（6-D）的維度倍增問題時，必須改採以「犧牲頻率精細度、只分高低頻並降取樣」換取輸出資料量守恆的離散小波轉換（DWT）。**

---

## ⚠️ 待確認清單

1. [▶ 12:20](https://youtu.be/lKnKFhLDtNg?t=740) 課堂口頭提及 2009 年的 generalized spectrogram（與 `TFW7.pdf` p. 214 所引 Boggiatto et al. 2009 年論文一致），但筆跡檔 `TFW_Write1.pdf` p. 31 在 generalized spectrogram 下方／Asymmetric STFT 旁標註了 `1991`；待查證 `1991` 究係指 Asymmetric STFT 抑或另篇 generalized spectrogram 文獻。
2. [▶ 48:46](https://youtu.be/lKnKFhLDtNg?t=2926) 課堂口頭說明 JPEG 2000 使用的小波濾波器點數時，whisper 轉錄為「7.5，它那個 9 點」（推測為「7 點、5 點或 9 點」），講義本段未載明具體點數，待直接回聽原影片確認原話。

---

*筆記依據丁建均教授「時頻分析與小波轉換」9/20-2 錄影逐字稿（whisper large-v3-turbo，54:09）與講義 `TFW1.pdf`、`TFW_Write1.pdf` 整理。*
