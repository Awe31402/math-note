---
course: 時頻分析與小波轉換（臺大電機系，丁建均）
episode: 8
lecture: 10/4-2（第四週第二節）
date: 10/4
video: https://youtu.be/7XB8RcwQpFo
notes: 講義 `TFW4.pdf`（IV. Implementation）pp. 115–122（課堂報舊版 pp. 97–98, 101）；筆跡檔 `TFW_Write2.pdf` pp. 115–122
---

# 第 8 集 · 10/4-2：STFT 離散化、直接實作法、取樣混疊限制與 FFT 快速演算法推導 [▶ 影片](https://youtu.be/7XB8RcwQpFo)

← 上一集：[07](07-gabor-properties-and-implementation-intro.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[09](09-stft-fast-algorithms.md) →

> **課程**：時頻分析與小波轉換（Time-Frequency Analysis and Wavelet Transform），臺大電機系 — 第 8 集
> **講者**：丁建均教授
> **來源**：YouTube 錄影逐字稿（50:03，whisper large-v3-turbo）＋ 講義 `TFW4.pdf` pp. 115–122、`TFW_Write2.pdf` pp. 115–122
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【課堂討論】` 講者提問、學生回答
> - `【講義補充】` 講義或筆跡檔有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「時頻分析」常聽成「視頻分析／實品分析／實力分析」，「傅立葉轉換」聽成「負列／複裂／伏列／復列轉換」，「STFT（Short-Time Fourier Transform）」聽成「修泰伏列純縫／修改浮煙傳統／修炭弗烈存縫」，「Gabor Transform」聽成「Gabin寸封／Gabin存共／gb存貨」，「取樣」聽成「取暗／取壓」，「頻寬（bandwidth）」聽成「平方／頻繁／平寬」，「$\Delta_t$／$\Delta_f$」聽成「data t／dinta t／DETA T／data f」，「aliasing effect」聽成「Alice Effect／Edition effect／ADC／edity」，「convolution」聽成「康固訊／Campruchin／坎路循／卡姆學」，「summation」聽成「散面群／閃眉群／閃門型」，「direct implementation」聽成「delete／the rate implementation」，「complexity」聽成「conversity／conquisition／坎回舍题」，「butterfly」聽成「八顆之外／Botrify／8分塊」，「DFT」聽成「DMT／DLT／DNP／DN5P／DAFT」，「補零（zero-padding）」聽成「貼零／天零／天移」，「相位（phase）」聽成「face」，「訊號 $x\left(\tau\right)$、$x_1\left(q\right)$、$\Omega_x$」因發音常被聽成「$S$（Stau、S1Q、$\Omega_s$）」，「CEIBA」聽成「SEFA／SEBA」。以下正文一律依講義 `TFW4.pdf` 與筆跡檔 `TFW_Write2.pdf` 還原為正確術語與記號，關鍵錯字再另行標註。

> 這一集正式進入**第四章「實作（Implementation）」**：先以傅立葉轉換與深度學習的發展史說明「快速演算法」決定了時頻分析能否真正普及，接著以連續 STFT 為例，示範如何進行**時頻取樣離散化**與**有限區間截斷**，並依序剖析前兩種實作方法——**方法一：直接實作法（Direct Implementation）**的 $\mathcal{O}\left(TFQ\right)$ 龐大運算量與唯一的**防混疊取樣限制 $\Delta_t < \dfrac{1}{2\left(\Omega_x + \Omega_w\right)}$**，以及**方法二：基於 FFT 的快速演算法（FFT-Based Method）**如何透過變數變換與補零將截斷 STFT 化為標準 $N$ 點 DFT，在新增兩條取樣條件下把複雜度大幅降至 $\mathcal{O}\left(T N \log N\right)$。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 課堂行政宣布與快速演算法的重要性](#1-課堂行政宣布與快速演算法的重要性)
  - [1.1 課程網站備援與錄影連結](#11-課程網站備援與錄影連結)
  - [1.2 從傅立葉轉換與深度學習看快速演算法的關鍵地位](#12-從傅立葉轉換與深度學習看快速演算法的關鍵地位)
- [2. 連續 STFT 的離散化與有限區間截斷](#2-連續-stft-的離散化與有限區間截斷)
  - [2.1 時頻取樣離散化與不可省略的取樣間隔因子](#21-時頻取樣離散化與不可省略的取樣間隔因子)
  - [2.2 利用窗函數局部性進行有限區間截斷](#22-利用窗函數局部性進行有限區間截斷)
  - [2.3 例題：Gabor Transform 與 Scaled Gabor Transform 的截斷參數 Q](#23-例題gabor-transform-與-scaled-gabor-transform-的截斷參數-q)
- [3. 方法一：直接實作法（Direct Implementation）與複雜度分析](#3-方法一直接實作法direct-implementation與複雜度分析)
  - [3.1 四種 STFT 實作方法總覽與直接實作法定義](#31-四種-stft-實作方法總覽與直接實作法定義)
  - [3.2 複雜度推導：O(TFQ)](#32-複雜度推導otfq)
  - [3.3 實例估算：1.5 秒音樂訊號高達 6,000 億次運算](#33-實例估算15-秒音樂訊號高達-6000-億次運算)
- [4. 直接實作法的優缺點與唯一限制：避免混疊效應](#4-直接實作法的優缺點與唯一限制避免混疊效應)
  - [4.1 傳統取樣定理與頻譜週期重複回顧](#41-傳統取樣定理與頻譜週期重複回顧)
  - [4.2 關鍵推導：加窗乘積訊號的總頻寬為兩者頻寬之和](#42-關鍵推導加窗乘積訊號的總頻寬為兩者頻寬之和)
  - [4.3 直接實作法的優缺點與頻率取樣自由度](#43-直接實作法的優缺點與頻率取樣自由度)
- [5. 方法二：基於 FFT 的快速演算法（FFT-Based Method）](#5-方法二基於-fft-的快速演算法fft-based-method)
  - [5.1 核心動機：FFT 蝴蝶架構如何帶來 4,000 倍加速](#51-核心動機fft-蝴蝶架構如何帶來-4000-倍加速)
  - [5.2 完整推導：將截斷 STFT 化為標準 N 點 DFT（三步驟與三條限制條件）](#52-完整推導將截斷-stft-化為標準-n-點-dft三步驟與三條限制條件)
  - [5.3 物理意義與逐點計算流程](#53-物理意義與逐點計算流程)
  - [5.4 複雜度分析：O(TN log N) 且與頻率點數 F 無關](#54-複雜度分析otn-log-n-且與頻率點數-f-無關)
- [6. 一頁速查表](#6-一頁速查表)
- [7. 與後續集數的連結](#7-與後續集數的連結)

---

## 0. 這堂課要做什麼

> 註：錄影年份的舊版講義頁碼比現行新版 `TFW4.pdf` 少 18 頁（課堂報的 p. 97、98、101 分別對應新版 `TFW4.pdf` p. 115、116、119）。下表一律以現行講義頁碼標示。

| 主題 | 影片 | 講義 |
|---|---|---|
| 行政公告與快速演算法的重要性（FT／Deep Learning 歷史對照） | [▶ 00:00](https://youtu.be/7XB8RcwQpFo?t=0) | 口頭開場 |
| 連續 STFT 離散化、$\Delta_t$ 因子與有限區間截斷 | [▶ 05:16](https://youtu.be/7XB8RcwQpFo?t=316) | `TFW4.pdf` p. 115；`TFW_Write2.pdf` p. 115 |
| Scaled Gabor Transform 截斷點數 $Q$ 計算 | [▶ 10:30](https://youtu.be/7XB8RcwQpFo?t=630) | `TFW4.pdf` p. 115 Problem；`TFW_Write2.pdf` p. 115 |
| 方法一：直接實作法複雜度 $\mathcal{O}\left(TFQ\right)$ 與 1.5 秒音樂實例 | [▶ 15:26](https://youtu.be/7XB8RcwQpFo?t=926) | `TFW4.pdf` pp. 115, 117–118；`TFW_Write2.pdf` pp. 117–118 |
| 唯一限制條件：避免混疊效應與加窗訊號頻寬 $\Omega_x + \Omega_w$ | [▶ 22:53](https://youtu.be/7XB8RcwQpFo?t=1373) | `TFW4.pdf` p. 116；`TFW_Write2.pdf` p. 116 |
| 方法二：FFT-Based Method 動機、蝴蝶架構與三步推導 | [▶ 31:00](https://youtu.be/7XB8RcwQpFo?t=1860) | `TFW4.pdf` pp. 119–120；`TFW_Write2.pdf` pp. 119–120 |
| FFT-Based Method 物理意義與複雜度 $\mathcal{O}\left(T N \log N\right)$ | [▶ 43:39](https://youtu.be/7XB8RcwQpFo?t=2619) | `TFW4.pdf` pp. 120–122；`TFW_Write2.pdf` pp. 120–122 |

---

## 1. 課堂行政宣布與快速演算法的重要性

### 1.1 課程網站備援與錄影連結

【口頭】[▶ 00:00](https://youtu.be/7XB8RcwQpFo?t=0) 老師在開課前宣布兩件行政事項：

1. **課程網頁備援**：本課程的授課網頁架設在實驗室網站上，因明達館（電機系新館）偶爾會有停電或突發狀況，萬一連不上授課網頁，同學可以改從臺大 CEIBA 系統下載課程資料。
2. **課程錄影**：前幾週的上課內容皆有錄影，之後會把 YouTube 影片連結整理並公布在授課網頁上，供請假或參加研討會的同學補課參考。

### 1.2 從傅立葉轉換與深度學習看快速演算法的關鍵地位

【口頭】[▶ 02:11](https://youtu.be/7XB8RcwQpFo?t=131) 老師指出，一個數學工具要從論文與理論走向各領域的實際應用、甚至進入民生產品，**快速演算法（fast algorithm）與軟硬體算力**是決定性的關鍵：

- **傅立葉轉換（Fourier Transform, FT）的歷史** [▶ 02:43](https://youtu.be/7XB8RcwQpFo?t=163)：傅立葉早在西元 1812 年就已提出該理論，但因為涉及大量複數運算，早期難以實用；直到 VLSI 技術起飛，加上快速傅立葉轉換演算法提出（課堂口頭提及 1966 年），1970 年代起大量專用晶片問世，傅立葉轉換才在 150 多年後真正被廣泛應用，如今只需 $0.001\text{ s}$ 即可完成計算。
- **深度學習（Deep Learning）的歷史** [▶ 03:43](https://youtu.be/7XB8RcwQpFo?t=223)：二十多年前老師仍在當學生時，類神經網路（neural network）與深度學習的概念就已出現在論文與課堂中，但當年缺乏足夠的軟硬體算力，始終無法普及；直到近年硬體加速到位、人們第一次把龐大架構真正實作出來，才展現出驚人威力。

時頻分析過去最大的障礙正是龐大的運算量。隨著軟硬體進步與本章要介紹的快速演算法，運算時間已大幅縮短，未來極有機會廣泛走入民生產品。老師特別提醒 [▶ 05:16](https://youtu.be/7XB8RcwQpFo?t=316)：**第二次作業與第三次作業的程式題**都將要求實作時頻分析的快速演算法，請務必仔細聽懂。

---

## 2. 連續 STFT 的離散化與有限區間截斷

[▶ 05:16](https://youtu.be/7XB8RcwQpFo?t=316) 對應講義 `TFW4.pdf` p. 115（課堂報舊版 p. 97）與筆跡檔 `TFW_Write2.pdf` p. 115。

我們以最經典的**短時傅立葉轉換（Short-Time Fourier Transform, STFT）**為例，討論如何把它搬到電腦上實作。連續 STFT 的定義是將輸入訊號 $x\left(\tau\right)$ 乘上平移後的窗函數（window function）$w\left(t - \tau\right)$，再對 $\tau$ 做傅立葉轉換：

$$
X\left(t, f\right) = \int_{-\infty}^{\infty} w\left(t - \tau\right) x\left(\tau\right) e^{-j 2\pi f \tau}\, d\tau
$$

### 2.1 時頻取樣離散化與不可省略的取樣間隔因子

[▶ 05:51](https://youtu.be/7XB8RcwQpFo?t=351) 要在數位電腦上計算連續積分，第一步是對時間軸與頻率軸進行**取樣（sampling）／數位化**：

- 令時域取樣間隔為 $\Delta_t$，頻域取樣間隔為 $\Delta_f$。
- **音訊取樣實例** [▶ 06:21](https://youtu.be/7XB8RcwQpFo?t=381)：人耳能聽見的最高頻率約為 $20\text{ kHz}$，依取樣定理取樣頻率必須大於最高頻率的兩倍（$> 40\text{ kHz}$），因此多數標準音訊檔的取樣頻率為 $44{,}100\text{ Hz}$，即 $\Delta_t = \dfrac{1}{44100}\text{ s}$。
  > ⚠️ 逐字稿缺字：[▶ 06:21](https://youtu.be/7XB8RcwQpFo?t=381) 原字幕誤記「data t 就得 4 萬 10 千 1 百分之，就是每秒有 4000、10700 個取暗點」，正確應為 $\Delta_t = \dfrac{1}{44100}\text{ s}$（每秒 $44{,}100$ 個取樣點；後續 [▶ 16:31](https://youtu.be/7XB8RcwQpFo?t=991) 字幕已正確轉錄為 $44{,}100$）。

[▶ 06:53](https://youtu.be/7XB8RcwQpFo?t=413) **為何 $\tau$ 和 $t$ 共用同一個取樣間隔 $\Delta_t$？**
$\tau$ 是積分式內的時間變數，$t$ 是積分式外的輸出時間變數，雖然符號不同，但本質上都在同一條**時間軸**上，因此它們的取樣間隔都是 $\Delta_t$，僅以不同的整數索引 $n$ 與 $p$ 區分：

$$
t = n\Delta_t, \qquad f = m\Delta_f, \qquad \tau = p\Delta_t
$$

將上述三式代入連續 STFT 積分，把積分符號 $\int_{-\infty}^{\infty} \cdots \,d\tau$ 改寫為離散加總 $\sum_{p=-\infty}^{\infty} \cdots \,\Delta_t$，即得離散形式的 STFT：

$$
X\left(n\Delta_t, m\Delta_f\right) = \sum_{p=-\infty}^{\infty} w\left(\left(n - p\right)\Delta_t\right) x\left(p\Delta_t\right) e^{-j 2\pi p m \Delta_t \Delta_f}\, \Delta_t
$$

> **實作重點（不可省略的 $\Delta_t$）**[▶ 08:25](https://youtu.be/7XB8RcwQpFo?t=505)：連續積分中的微分元 $d\tau$ 在離散化後對應 $\tau$ 的取樣間隔 $\Delta_t$（`TFW_Write2.pdf` p. 115 以紅筆特別圈出 $d\tau \to \Delta_t$）。老師強調這是同學寫程式時最常遺漏的一項——若漏乘 $\Delta_t$，算出來的數值尺度會與連續 STFT 不符，無法得到完全正確的結果。

### 2.2 利用窗函數局部性進行有限區間截斷

[▶ 09:25](https://youtu.be/7XB8RcwQpFo?t=565) 上式的求和範圍仍是 $p = -\infty$ 到 $+\infty$。人類推導數學可以套用公式算無窮級數，但電腦再快也無法執行無窮多項的加法。因此第二步是利用 STFT 窗函數的**局部支撐（localization）**特性把求和截斷成有限項：

1. 假設窗函數在時間偏移大於門檻 $B$ 時已衰減至可忽略的程度：
   $$
   w\left(t\right) \approx 0 \qquad \text{for } \left|t\right| > B
   $$
2. 在連續積分 $\int w\left(t - \tau\right) x\left(\tau\right) e^{-j 2\pi f \tau}\, d\tau$ 中，只有滿足 $\left|t - \tau\right| \le B$（即 $\tau \in \left[t - B,\, t + B\right]$）的區間才有非零貢獻。
3. 對應到離散變數 $t = n\Delta_t$、$\tau = p\Delta_t$，定義無因次的半窗取樣點數 $Q$：
   $$
   Q = \frac{B}{\Delta_t} \quad \Longleftrightarrow \quad B = Q\Delta_t
   $$
   當 $\left|n - p\right| > Q$ 時，$\left|n - p\right|\Delta_t > Q\Delta_t = B$，故 $w\left(\left(n - p\right)\Delta_t\right) \approx 0$，這些項都可以忽略！
4. 因此，求和範圍自然縮減為以 $n$ 為中心、左右各延伸 $Q$ 點的有限區間 $p \in \left[n - Q,\, n + Q\right]$：

$$
X\left(n\Delta_t, m\Delta_f\right) = \sum_{p=n-Q}^{n+Q} w\left(\left(n - p\right)\Delta_t\right) x\left(p\Delta_t\right) e^{-j 2\pi p m \Delta_t \Delta_f}\, \Delta_t
$$

[▶ 14:19](https://youtu.be/7XB8RcwQpFo?t=859) **若 $B / \Delta_t$ 不是整數怎麼辦？** 實務上直接**無條件捨去**取整數即可，即 $Q = \left\lfloor \dfrac{B}{\Delta_t} \right\rfloor$。

### 2.3 例題：Gabor Transform 與 Scaled Gabor Transform 的截斷參數 Q

[▶ 10:30](https://youtu.be/7XB8RcwQpFo?t=630) & [▶ 13:49](https://youtu.be/7XB8RcwQpFo?t=829) 對應 `TFW4.pdf` p. 115 Problem 與 `TFW_Write2.pdf` p. 115：

1. **標準 Gabor Transform**：由前一節課推導可知，當高斯窗 $w\left(t\right) = e^{-\pi t^2}$ 在 $\left|t\right| > 1.9143$ 時衰減至 $10^{-5}$ 以下，故取 $B = 1.9143$。
   - **數值例**：若取樣間隔 $\Delta_t = 0.01$，則：
     $$
     Q = \left\lfloor \frac{1.9143}{0.01} \right\rfloor = \left\lfloor 191.43 \right\rfloor = 191
     $$
     此時求和範圍為 $p = n - 191$ 到 $n + 191$。
   > ⚠️ 逐字稿缺字：[▶ 13:49](https://youtu.be/7XB8RcwQpFo?t=829) 原字幕誤記「B 等於 1.9113」，應為 $1.9143$（[▶ 10:30](https://youtu.be/7XB8RcwQpFo?t=630) 與 [▶ 14:19](https://youtu.be/7XB8RcwQpFo?t=859) 均正確為 $1.9143$）。

2. **Scaled Gabor Transform（講義 Problem）**：若高斯窗經過尺度參數 $\sigma$ 縮放（$w\left(t\right) = \sigma^{1/4} e^{-\pi \sigma t^2}$），截斷半寬變為 $B = \dfrac{1.9143}{\sqrt{\sigma}}$，因此半窗點數 $Q$ 為：
   $$
   Q = \left\lfloor \frac{1.9143}{\sqrt{\sigma}\,\Delta_t} \right\rfloor
   $$
   > ⚠️ 逐字稿缺字：[▶ 10:30](https://youtu.be/7XB8RcwQpFo?t=630) 與 [▶ 11:03](https://youtu.be/7XB8RcwQpFo?t=663) 原字幕將「根號 $\sigma$」聽成「sg」，但於 [▶ 14:19](https://youtu.be/7XB8RcwQpFo?t=859) 正確轉出「1.9143 除以根號 sigma」，且與 `TFW_Write2.pdf` p. 115 紅筆板書 $\dfrac{1.9143}{\sqrt{\sigma}\,\Delta_t}$ 完全一致。

---

## 3. 方法一：直接實作法（Direct Implementation）與複雜度分析

### 3.1 四種 STFT 實作方法總覽與直接實作法定義

[▶ 15:26](https://youtu.be/7XB8RcwQpFo?t=926) 本章（`TFW4.pdf` pp. 117–118）預計介紹四種實作離散 STFT 的方法：
1. **方法一：直接實作法（Direct Implementation）**——本節介紹；
2. **方法二：基於 FFT 的快速演算法（FFT-Based Method）**——本集第 5 節介紹；
3. **方法三：結合遞迴公式的 FFT 方法（FFT-Based Method with Recursive Formula）**；
4. **方法四：Chirp-Z 轉換法（Chirp-Z Transform Method）**。

> 【講義補充】`TFW4.pdf` pp. 117–118 另有方法三（$\mathcal{O}\left(TF\right)$，僅適用矩形窗且有累積誤差）與方法四（$\mathcal{O}\left(TN\log N\right)$，限制與方法一相同但比方法二、三略慢）之完整比較表，本集尚未展開講解，將於後續集數詳述。

**直接實作法**的做法非常直觀：拿到輸入訊號的取樣點 $x\left(p\Delta_t\right)$ 後，不進行任何演算法化簡，直接套用第 2.2 節的截斷求和公式，對二維輸出時頻平面上的**每一個點** $\left(n\Delta_t, m\Delta_f\right)$ 逐一計算加總。

### 3.2 複雜度推導：O(TFQ)

[▶ 15:59](https://youtu.be/7XB8RcwQpFo?t=959) 假設最終要算出的二維時頻圖尺寸為：
- 時間軸 $t$ 共有 $T$ 個取樣點；
- 頻率軸 $f$ 共有 $F$ 個取樣點；
- 故輸出平面上總計有 $T \cdot F$ 個輸出點。

【課堂討論】[▶ 18:06](https://youtu.be/7XB8RcwQpFo?t=1086) 老師提問：若不做任何簡化，直接套用截斷求和公式計算，總運算複雜度（complexity）是多少？

1. **單一輸出點的項數**：對於固定的 $\left(n, m\right)$，指標 $p$ 從 $n - Q$ 累加到 $n + Q$，總共包含：
   $$
   \left(n + Q\right) - \left(n - Q\right) + 1 = 2Q + 1 \text{ 項}
   $$
2. **全部輸出點的總運算量**：共有 $T F$ 個輸出點，每點需做 $2Q + 1$ 項運算，故總運算量為：
   $$
   T F \left(2Q + 1\right)
   $$
3. **以 Big-O 記號化簡**[▶ 21:20](https://youtu.be/7XB8RcwQpFo?t=1280)：
   - 當 $Q$ 很大時（例如下例的 $Q \approx 6000$），常數項 $+1$ 相對於 $2Q$ 微不足道，可省略為 $2 T F Q$；
   - 複雜度分析通常忽略常數係數 $2$，因此直接實作法的運算複雜度記為：

$$
T F \left(2Q + 1\right) \approx 2 T F Q \implies \mathcal{O}\left(T F Q\right)
$$

這是一個三個大數直接相乘的立方級別運算量，非常龐大。

### 3.3 實例估算：1.5 秒音樂訊號高達 6,000 億次運算

[▶ 16:31](https://youtu.be/7XB8RcwQpFo?t=991) & [▶ 19:46](https://youtu.be/7XB8RcwQpFo?t=1186) 老師以前幾週的 $1.5\text{ s}$ 音樂訊號為例，實際估算直接實作法有多耗時：

| 參數 | 條件與計算 | 估算值 |
|---|---|---|
| 時間軸點數 $T$ | 標準音訊取樣率 $44{,}100\text{ Hz}$，長度 $1.5\text{ s}$：$44100 \times 1.5 = 66{,}150$ | 約 $66{,}000$ 點 |
| 頻率軸點數 $F$ | 分析 $-400\text{ Hz}$ 至 $+400\text{ Hz}$，間隔 $\Delta_f = 1\text{ Hz}$（含端點為 $801$ 點） | 約 $800$ 點 |
| 總輸出點數 $TF$ | $66{,}000 \times 800 = 5.28 \times 10^7$ | 約 $5{,}000$ 萬點 |
| 半窗點數 $Q$ | Scaled Gabor（$\sigma = 200$）：$B = \dfrac{1.9143}{\sqrt{200}} \approx \dfrac{1.9143}{14.14} \approx 0.1354$；$Q = \left\lfloor B / \Delta_t \right\rfloor \approx 44100 \times 0.1354 \approx 5{,}970$（課堂估 $B \approx 0.14\text{–}0.15$） | 約 $6{,}000$ 點 |
| 單點項數 $2Q+1$ | $2 \times 6000 + 1$ | 約 $12{,}000$ 項 |
| **總運算量** | $5 \times 10^7 \times 1.2 \times 10^4$ | **約 $6 \times 10^{11}$（6,000 億次）** |

[▶ 20:49](https://youtu.be/7XB8RcwQpFo?t=1249) 僅僅分析短短 $1.5$ 秒的聲音，直接實作法就需要 **6,000 億次**運算！這也解釋了為何早期沒有快速演算法時，做一次時頻分析動輒得算好幾個小時；即使換成現代電腦，直接硬算仍會花上相當可觀的時間。

---

## 4. 直接實作法的優缺點與唯一限制：避免混疊效應

[▶ 22:53](https://youtu.be/7XB8RcwQpFo?t=1373) 對應講義 `TFW4.pdf` p. 116（課堂報舊版 p. 98）與筆跡檔 `TFW_Write2.pdf` p. 116。

直接實作法雖然慢，但有一個顯著優點：**幾乎沒有任何限制條件**，唯一要遵守的是所有數位時頻實作都共同面對的基本條件——避免**混疊效應（aliasing effect）**。

### 4.1 傳統取樣定理與頻譜週期重複回顧

[▶ 23:55](https://youtu.be/7XB8RcwQpFo?t=1435) 回顧《信號與系統》中混疊效應的成因：

1. 假設一個連續訊號的單邊最大頻率（頻寬，bandwidth）為 $\Omega$，即其頻譜集中在 $\left[-\Omega,\, \Omega\right]$。
2. 以取樣頻率 $f_s = \dfrac{1}{\Delta_t}$ 對它取樣後，頻譜會以 $f_s$ 為週期重複出現（分別以 $0, \pm f_s, \pm 2f_s, \dots$ 為中心）。
3. 原基頻頻譜的右邊緣位於 $+\Omega$，向右平移一個週期的複本其左邊緣位於 $f_s - \Omega$。為了避免相鄰頻譜彼此重疊（overlap）而產生混疊效應，必須滿足：
   $$
   f_s - \Omega > \Omega \iff f_s > 2\Omega \iff \Delta_t < \frac{1}{2\Omega}
   $$

### 4.2 關鍵推導：加窗乘積訊號的總頻寬為兩者頻寬之和

[▶ 25:31](https://youtu.be/7XB8RcwQpFo?t=1531) 這裡有一個極容易踩到的陷阱：在 STFT 中，我們**並不是**直接對原始輸入訊號 $x\left(\tau\right)$ 做傅立葉轉換，而是對**乘積訊號**

$$
w\left(t - \tau\right) x\left(\tau\right)
$$

做傅立葉轉換！因此取樣條件 $\Delta_t < \dfrac{1}{2\Omega}$ 中的 $\Omega$，必須是**乘積訊號 $w\left(t - \tau\right) x\left(\tau\right)$ 的頻寬**，而不是原始訊號 $x\left(\tau\right)$ 的頻寬。

【課堂討論】[▶ 26:38](https://youtu.be/7XB8RcwQpFo?t=1598) 假設原始訊號 $x\left(\tau\right)$ 的頻寬為 $\Omega_x$，窗函數 $w\left(\tau\right)$ 的頻寬為 $\Omega_w$（平移與反轉變成 $w\left(t - \tau\right)$ 只改變相位、不改變頻譜振幅寬度，故頻寬仍為 $\Omega_w$，`TFW_Write2.pdf` p. 116）。那麼兩者相乘後的總頻寬 $\Omega$ 是多少？

> ⚠️ 待確認：[▶ 26:38](https://youtu.be/7XB8RcwQpFo?t=1598) 此處有學生舉手回答，但收音模糊未被逐字稿錄下；老師回應「很接近啦，正確答案應該是直接相加」，未能確認學生原先猜測的表達式。

**推導步驟**[▶ 27:16](https://youtu.be/7XB8RcwQpFo?t=1636)：

1. **時域相乘 $=$ 頻域卷積**：對 $\tau$ 取傅立葉轉換時，時域中兩訊號相乘 $w\left(t - \tau\right) x\left(\tau\right)$，在頻域中對應兩者頻譜的**卷積（convolution）**。
2. **卷積後支撐寬度相加**：
   - 類比離散序列卷積：長度為 $M$ 與長度為 $N$ 的兩個序列做卷積，結果長度為 $M + N - 1$；
   - 在連續函數域中：支撐區間分別為 $\left[-\Omega_x, \Omega_x\right]$ 與 $\left[-\Omega_w, \Omega_w\right]$ 的兩個頻譜做卷積，結果的支撐區間變為 $\left[-\left(\Omega_x + \Omega_w\right),\, \Omega_x + \Omega_w\right]$。
   - **數值直覺**[▶ 27:46](https://youtu.be/7XB8RcwQpFo?t=1666)：一個最高頻率為 $100\text{ Hz}$ 的訊號與一個最高頻率為 $50\text{ Hz}$ 的訊號相乘，頻域卷積後的最高頻率就是 $100 + 50 = 150\text{ Hz}$。
3. 因此乘積訊號的總頻寬為：
   $$
   \Omega = \Omega_x + \Omega_w
   $$
4. 代入防混疊條件，得到**限制條件 (i)（Constraint for $\Delta_t$）**：

$$
\Delta_t < \frac{1}{2\left(\Omega_x + \Omega_w\right)}
$$

換句話說，因為乘上了窗函數，實際要求的頻寬會比原訊號本身稍微寬一點（多出 $\Omega_w$），所以取樣間隔 $\Delta_t$ 也必須比傳統只看原訊號的 $\dfrac{1}{2\Omega_x}$ 稍微更小一點。

### 4.3 直接實作法的優缺點與頻率取樣自由度

[▶ 29:26](https://youtu.be/7XB8RcwQpFo?t=1766) 總結直接實作法（`TFW4.pdf` pp. 116, 118）：

- **優點**：程式寫法簡單（simple）、高度靈活（flexible）——只要滿足 $\Delta_t < \dfrac{1}{2\left(\Omega_x + \Omega_w\right)}$ 就不會發生混疊，且對**頻率取樣間隔 $\Delta_f$ 完全沒有限制**（想取任意解析度的頻率點都可以）。
- **缺點**：運算複雜度太高，$\mathcal{O}\left(TFQ\right)$，實務上難以承受。

---

## 5. 方法二：基於 FFT 的快速演算法（FFT-Based Method）

[▶ 31:00](https://youtu.be/7XB8RcwQpFo?t=1860) 對應講義 `TFW4.pdf` pp. 119–122（課堂報舊版 p. 101）與筆跡檔 `TFW_Write2.pdf` pp. 119–122。

為了把 6,000 億次的龐大計算降下來，老師介紹特別重要的方法二：**基於快速傅立葉轉換（FFT-Based Method）**。

### 5.1 核心動機：FFT 蝴蝶架構如何帶來 4,000 倍加速

[▶ 31:00](https://youtu.be/7XB8RcwQpFo?t=1860) 回顧標準 $N$ 點**離散傅立葉轉換（Discrete Fourier Transform, DFT）**：

$$
Y\left[m\right] = \sum_{n=0}^{N-1} y\left[n\right] e^{-j \frac{2\pi m n}{N}}
$$

- **直接計算 DFT**：輸入有 $N$ 點、輸出也有 $N$ 點，每個輸出點都要做 $N$ 項加總，複雜度為 $\mathcal{O}\left(N^2\right)$。
- **使用 FFT（Fast Fourier Transform）**：【課堂討論】[▶ 32:02](https://youtu.be/7XB8RcwQpFo?t=1922) 在《數位信號處理》中利用大量交叉連線的**蝴蝶架構（butterfly structure）**，複雜度可大幅降至：
  $$
  \mathcal{O}\left(N \log N\right)
  $$
- **加速威力實感**[▶ 33:15](https://youtu.be/7XB8RcwQpFo?t=1995)：別小看從 $N^2$ 降到 $N \log_2 N$！以剛才 $1.5$ 秒音樂訊號約 $6$ 萬多點為例，取 $N = 2^{16} = 65{,}536$：
  - $N$ 本身是 $65{,}536$，但取以 $2$ 為底的對數後 $\log_2 N = 16$；
  - 兩者相差 $\dfrac{65536}{16} = 4096$（約 **4,000 倍**）！

因此核心構想非常明確：**想辦法把截斷 STFT 的數學式改寫成與標準 $N$ 點 DFT 完全一致的形態，就能直接借用 FFT 的蝴蝶架構來加速！**

### 5.2 完整推導：將截斷 STFT 化為標準 N 點 DFT（三步驟與三條限制條件）

[▶ 34:51](https://youtu.be/7XB8RcwQpFo?t=2091) 我們從第 2.2 節的截斷 STFT 出發：

$$
X\left(n\Delta_t, m\Delta_f\right) = \sum_{p=n-Q}^{n+Q} w\left(\left(n - p\right)\Delta_t\right) x\left(p\Delta_t\right) e^{-j 2\pi p m \Delta_t \Delta_f}\, \Delta_t
$$

為了讓它完全對齊標準 DFT $\sum_{q=0}^{N-1} x_1\left(q\right) e^{-j \frac{2\pi q m}{N}}$，我們逐步消除三個差異：

#### Step 1：對齊指數核的分母 $\implies$ 新增限制條件 (ii)

[▶ 34:51](https://youtu.be/7XB8RcwQpFo?t=2091) 比較兩邊的複指數核（kernel）：
- 截斷 STFT：$e^{-j 2\pi p m \Delta_t \Delta_f}$
- 標準 $N$ 點 DFT：$e^{-j \frac{2\pi m n}{N}}$（分母必須是正整數 $N$）

因此強制要求取樣間隔的乘積為某個正整數 $N$ 的倒數：

$$
\text{限制條件 (ii)：}\qquad \Delta_t \Delta_f = \frac{1}{N} \qquad \left(N \in \mathbb{Z}^+\right)
$$

代入上式後，指數核立即變成標準 DFT 的分母形態：

$$
X\left(n\Delta_t, m\Delta_f\right) = \sum_{p=n-Q}^{n+Q} w\left(\left(n - p\right)\Delta_t\right) x\left(p\Delta_t\right) e^{-j \frac{2\pi p m}{N}}\, \Delta_t
$$

#### Step 2：變數變換將求和下界歸零

[▶ 37:02](https://youtu.be/7XB8RcwQpFo?t=2222) 此時還差一步：標準 DFT 的求和下界是 $0$，但上式的 $p$ 是從 $n - Q$ 開始到 $n + Q$。為此引入新變數 $q$：

$$
q = p - \left(n - Q\right) \quad \Longleftrightarrow \quad p = \left(n - Q\right) + q
$$

將式子中所有含 $p$ 的部分逐一以 $q$ 代換（[▶ 41:02](https://youtu.be/7XB8RcwQpFo?t=2462)）：

1. **求和上下界**：
   - 當 $p = n - Q$ 時，$q = 0$；
   - 當 $p = n + Q$ 時，$q = \left(n + Q\right) - \left(n - Q\right) = 2Q$。
2. **窗函數引數**：
   $$
   n - p = n - \left(n - Q + q\right) = Q - q \implies w\left(\left(n - p\right)\Delta_t\right) = w\left(\left(Q - q\right)\Delta_t\right)
   $$
3. **訊號引數**：
   $$
   x\left(p\Delta_t\right) = x\left(\left(n - Q + q\right)\Delta_t\right)
   $$
4. **指數核拆解**[▶ 42:08](https://youtu.be/7XB8RcwQpFo?t=2528)：
   $$
   e^{-j \frac{2\pi p m}{N}} = e^{-j \frac{2\pi \left(n - Q + q\right) m}{N}} = e^{-j \frac{2\pi \left(n - Q\right) m}{N}} \cdot e^{-j \frac{2\pi q m}{N}} = e^{j \frac{2\pi \left(Q - n\right) m}{N}} \cdot e^{-j \frac{2\pi q m}{N}}
   $$
   注意第一項 $e^{j \frac{2\pi \left(Q - n\right) m}{N}}$ 與求和指標 $q$ **完全無關**！因此可連同常數 $\Delta_t$ 一起提到求和符號外面（[▶ 43:09](https://youtu.be/7XB8RcwQpFo?t=2589)——這就是最終公式外部相位修正項的由來）。

整理後得到：

$$
X\left(n\Delta_t, m\Delta_f\right) = \Delta_t\, e^{j \frac{2\pi \left(Q - n\right) m}{N}} \sum_{q=0}^{2Q} w\left(\left(Q - q\right)\Delta_t\right) x\left(\left(n - Q + q\right)\Delta_t\right) e^{-j \frac{2\pi q m}{N}}
$$

#### Step 3：補零（Zero-Padding）對齊上界 $N - 1$ $\implies$ 新增限制條件 (iii)

[▶ 38:53](https://youtu.be/7XB8RcwQpFo?t=2333) 現在求和下界已對齊 $0$，但上界是 $2Q$（共 $2Q + 1$ 點），不一定等於標準 $N$ 點 DFT 的上界 $N - 1$（共 $N$ 點）。其中 $Q$ 由窗寬與 $\Delta_t$ 決定，而 $N = \dfrac{1}{\Delta_t \Delta_f}$ 由取樣間隔決定。

- 若 $2Q > N - 1$，點數會超出 $N$ 點，無法塞進一個 $N$ 點 DFT 中，因此**不允許**。
- 因此必須加上第三條限制條件：

$$
\text{限制條件 (iii)：}\qquad 2Q \le N - 1 \quad \Longleftrightarrow \quad N = \frac{1}{\Delta_t \Delta_f} \ge 2Q + 1
$$

在此條件滿足時，只要對多出來的位置 $2Q < q < N$ 進行**補零（zero-padding）**，定義長度恰好為 $N$ 的序列 $x_1\left(q\right)$：

$$
x_1\left(q\right) = \begin{cases}
w\left(\left(Q - q\right)\Delta_t\right) x\left(\left(n - Q + q\right)\Delta_t\right), & 0 \le q \le 2Q, \\[4pt]
0, & 2Q < q < N.
\end{cases}
$$

於是上式就完美轉化為標準 $N$ 點 DFT（亦即可用 MATLAB / Python 的 `fft` 指令計算）：

$$
X\left(n\Delta_t, m\Delta_f\right) = \Delta_t\, e^{j \frac{2\pi \left(Q - n\right) m}{N}} \sum_{q=0}^{N-1} x_1\left(q\right) e^{-j \frac{2\pi q m}{N}} = \Delta_t\, e^{j \frac{2\pi \left(Q - n\right) m}{N}}\, \mathrm{DFT}\!\left\{x_1\left(q\right)\right\}
$$

#### 彙整：FFT-Based Method 的全部三條限制條件

對應 `TFW4.pdf` p. 119 與 `TFW_Write2.pdf` p. 119 紅筆註記：

1. **(i) 防混疊條件**（同直接實作法）：$\Delta_t < \dfrac{1}{2\left(\Omega_x + \Omega_w\right)}$；
2. **(ii) 整數倒數條件**：$\Delta_t \Delta_f = \dfrac{1}{N}$（$N$ 為正整數）；
3. **(iii) 容納完整窗長條件**：$N = \dfrac{1}{\Delta_t \Delta_f} \ge 2Q + 1$。

### 5.3 物理意義與逐點計算流程

[▶ 43:39](https://youtu.be/7XB8RcwQpFo?t=2619) 對應講義 `TFW4.pdf` pp. 120–121。這組數學式子背後有非常直觀的物理意義：

- 當 $q$ 從 $0$ 走到 $2Q$ 時：
  - 訊號索引 $n - Q + q$ 從 $n - Q$ 走到 $n + Q$，恰好是以輸出時刻 $n\Delta_t$ 為中心，擷取長度為 $2Q + 1$ 的一小段訊號；
  - 窗函數索引 $Q - q$ 從 $+Q$ 走到 $-Q$，恰好覆蓋整個窗函數非零的區間 $\left[-Q, Q\right]$。
- **因此對每一個固定的輸出時間點 $n$，實際執行流程就是四步**：
  1. **擷取訊號片段**：以 $n\Delta_t$ 為中心，取出 $x\left(\left(n-Q\right)\Delta_t\right)$ 到 $x\left(\left(n+Q\right)\Delta_t\right)$ 共 $2Q + 1$ 點；
  2. **乘上窗函數**：與對應的窗函數取樣值相乘；
  3. **補零湊足 $N$ 點**：在尾端補上 $N - 2Q - 1$ 個 $0$，組成 $N$ 點序列 $x_1\left(q\right)$；
  4. **做 $N$ 點 FFT 並修正相位**：對 $x_1\left(q\right)$ 執行一次 $N$ 點 `fft`，得到 $X_1\left(m\right)$，最後再乘上外部因子 $\Delta_t\, e^{j \frac{2\pi\left(Q - n\right)m}{N}}$，就一口氣算出該時刻 $n$ 上所有頻率點的 STFT 結果。

> 【講義補充】`TFW4.pdf` pp. 120–121 進一步指出：若窗函數為偶對稱 $w\left(t\right) = w\left(-t\right)$（例如矩形窗或高斯窗），令 $k = q - Q \in \left[-Q, Q\right]$，則 $x_1\left(q\right) = w\left(-k\Delta_t\right) x\left(\left(n+k\right)\Delta_t\right) = w\left(k\Delta_t\right) x\left(\left(n+k\right)\Delta_t\right)$，寫程式時索引更對稱直覺。

### 5.4 複雜度分析：O(TN log N) 且與頻率點數 F 無關

[▶ 47:20](https://youtu.be/7XB8RcwQpFo?t=2840) 對應講義 `TFW4.pdf` pp. 117, 122 與筆跡檔 `TFW_Write2.pdf` p. 122。同樣假設時間軸有 $T$ 個點、頻率軸有 $F$ 個點。

【課堂討論】[▶ 47:53](https://youtu.be/7XB8RcwQpFo?t=2873) 老師提問：改用上述公式並搭配 FFT 快速演算法後，總運算複雜度是多少？

1. **對每個固定的時間點 $n$**：我們執行一次 $N$ 點 FFT，複雜度為 $\mathcal{O}\left(N \log N\right)$。
2. **為何與 $F$ 無關（independent of $F$）？**[▶ 48:25](https://youtu.be/7XB8RcwQpFo?t=2905)
   - 一次 $N$ 點 FFT 會將所有頻率索引 $m$ 對應的結果**一次性全部算出**；
   - 只要所需的頻率點數滿足 $F \le N$，無論 $F$ 是多少，每個時刻 $n$ 都只需跑一次 $N$ 點 FFT！
   - 【講義補充】`TFW_Write2.pdf` p. 122 紅筆補充：事後乘上外部因子 $\Delta_t e^{j \frac{2\pi\left(Q-n\right)m}{N}}$ 對每個 $n$ 需額外做 $F$ 次乘法，由於一般情況 $N \ge F$，故 $T\left(N \log_2 N + F\right) \approx T N \log_2 N = \dfrac{T N \log N}{\log 2}$，寫成漸近複雜度時低階項 $F$ 與常數 $\log 2$ 皆可省略。
3. **跨全部 $T$ 個時間點**：時間軸共有 $T$ 個不同的 $n$，每個 $n$ 各做一次 $N$ 點 FFT，因此總運算複雜度為：

$$
\mathcal{O}\left(T N \log N\right)
$$

相較於直接實作法的 $\mathcal{O}\left(T F Q\right)$，不再有 $F$ 與 $Q$ 相乘的爆炸性成長，運算速度獲得數量級的大幅提升。

（[▶ 49:29](https://youtu.be/7XB8RcwQpFo?t=2969) 老師記下同學加分學號後宣布下課休息 10 分鐘，本集結束。）

---

## 6. 一頁速查表

### 核心公式與推導關鍵一步

| 概念 | 公式／條件 | 關鍵一步／物理意義 |
|---|---|---|
| 離散截斷 STFT（`TFW4.pdf` p. 115） | $X\left(n\Delta_t, m\Delta_f\right) = \displaystyle\sum_{p=n-Q}^{n+Q} w\left(\left(n - p\right)\Delta_t\right) x\left(p\Delta_t\right) e^{-j 2\pi p m \Delta_t \Delta_f}\Delta_t$ | 令 $t=n\Delta_t, f=m\Delta_f, \tau=p\Delta_t$；$d\tau \to \Delta_t$ **不可漏乘**；利用 $\left|t\right|>B \Rightarrow w\left(t\right)\approx 0$ 與 $Q=\left\lfloor B/\Delta_t\right\rfloor$ 截斷 |
| Scaled Gabor 截斷點數（`TFW4.pdf` p. 115） | $B = \dfrac{1.9143}{\sqrt{\sigma}} \implies Q = \left\lfloor \dfrac{1.9143}{\sqrt{\sigma}\,\Delta_t} \right\rfloor$ | 標準 Gabor 取 $\sigma=1$（$B=1.9143$）；非整數時無條件捨去 |
| 防混疊取樣限制 (i)（`TFW4.pdf` p. 116） | $\Delta_t < \dfrac{1}{2\left(\Omega_x + \Omega_w\right)}$ | STFT 轉換對象是乘積 $w\left(t-\tau\right)x\left(\tau\right)$；時域相乘 $=$ 頻域卷積 $\implies$ 總頻寬 $\Omega = \Omega_x + \Omega_w$ |
| FFT-Based STFT（`TFW4.pdf` pp. 119–120） | $X\left(n\Delta_t, m\Delta_f\right) = \Delta_t\, e^{j \frac{2\pi\left(Q - n\right)m}{N}} \displaystyle\sum_{q=0}^{N-1} x_1\left(q\right) e^{-j \frac{2\pi q m}{N}}$ | 變數變換 $q = p - \left(n - Q\right)$ 將下界歸零、抽出與 $q$ 無關之相位 $e^{j \frac{2\pi\left(Q-n\right)m}{N}}$、對 $2Q < q < N$ 補零湊足 $N$ 點 |
| $N$ 點輸入序列 $x_1\left(q\right)$ | $x_1\left(q\right) = \begin{cases} w\left(\left(Q-q\right)\Delta_t\right) x\left(\left(n-Q+q\right)\Delta_t\right), & 0 \le q \le 2Q \\ 0, & 2Q < q < N \end{cases}$ | 以 $n\Delta_t$ 為中心取 $2Q+1$ 點乘窗，尾端補 $N - 2Q - 1$ 個零；偶對稱窗可簡寫為 $w\left(k\Delta_t\right)x\left(\left(n+k\right)\Delta_t\right)$，$k=q-Q$ |

### 方法一 vs. 方法二總比較

| 比較項目 | 方法一：直接實作法（Direct） | 方法二：FFT-Based Method |
|---|---|---|
| 複雜度 | $\mathcal{O}\left(T F Q\right)$（精確項數 $TF\left(2Q+1\right)$） | $\mathcal{O}\left(T N \log N\right)$（與 $F$ 無關，通常 $F \le N$） |
| 限制條件 | 僅 (i) $\Delta_t < \dfrac{1}{2\left(\Omega_x + \Omega_w\right)}$；對 $\Delta_f$ 無限制 | (i) $\Delta_t < \dfrac{1}{2\left(\Omega_x + \Omega_w\right)}$；(ii) $\Delta_t \Delta_f = \dfrac{1}{N}$；(iii) $N \ge 2Q + 1$ |
| 優點 | 簡單、高度靈活 | 運算量大幅降低（借力 FFT 蝴蝶架構） |
| 缺點 | 運算量極為龐大（如 1.5 s 音訊約 6,000 億次） | 取樣間隔 $\Delta_t, \Delta_f$ 受限 |

---

## 7. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| FFT-Based Method 公式 $X\left(n\Delta_t, m\Delta_f\right) = \Delta_t e^{j \frac{2\pi\left(Q-n\right)m}{N}} X_1\left(m\right)$ | 第 9 集（`TFW4.pdf` p. 123）處理負頻率指標 $m < 0$ 的週期映射 $m_1 \equiv m\ (\mathrm{mod}\ N)$ 與完整六步程式演算法 |
| 四種實作方法框架與複雜度／限制權衡 | 第 9 集（`TFW4.pdf` pp. 124–138）方法三 Recursive Method（$\mathcal{O}\left(TF\right)$）、方法四 Chirp-Z Transform、非等距時間輸出（Unbalanced Form 與 Non-Uniform $\Delta_t$） |
| STFT 快速演算法實作流程 | 第二次與第三次課程程式作業（撰寫快速 STFT / Gabor Transform 程式並比較執行時間） |

---

## 附：本集一句話總結

> **將連續 STFT 離散截斷後，直接計算雖僅受限於加窗訊號的防混疊條件 $\Delta_t < \dfrac{1}{2\left(\Omega_x + \Omega_w\right)}$，但複雜度高達 $\mathcal{O}\left(TFQ\right)$；只要加上 $\Delta_t\Delta_f = \dfrac{1}{N}$ 與 $N \ge 2Q + 1$ 兩條限制，並透過變數變換與補零對齊標準 $N$ 點 DFT，即可用每個時刻一次 FFT 將複雜度大幅降至與 $F$ 無關的 $\mathcal{O}\left(T N \log N\right)$。**

---

## ⚠️ 待確認清單

1. [▶ 26:38](https://youtu.be/7XB8RcwQpFo?t=1598) 老師詢問乘積訊號 $w\left(t - \tau\right) x\left(\tau\right)$ 的頻寬時，學生離麥克風較遠導致回答未被逐字稿收錄（僅聽見老師回應「很接近啦，正確答案應該是直接相加」），若需還原學生原回答內容，須回聽原影片片段確認。

---

*筆記依據丁建均教授「時頻分析與小波轉換」10/4-2 錄影逐字稿（whisper large-v3-turbo，50:03）與講義 `TFW4.pdf`、`TFW_Write2.pdf` 整理。*
