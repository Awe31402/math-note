---
course: 時頻分析與小波轉換（臺大電機系，丁建均）
episode: 9
lecture: 10/4-3（第四週第三節）
date: 10/4
video: https://youtu.be/ll4H0tHxvCU
notes: 講義 `TFW4.pdf`（IV. Implementation）pp. 115–126（筆跡檔 `TFW_Write2.pdf` pp. 115–126）
---

# 第 9 集 · 10/4-3：STFT 快速演算法——FFT 法、遞迴法與 Chirp-Z 轉換 [▶ 影片](https://youtu.be/ll4H0tHxvCU)

← 上一集：[08](08-stft-direct-implementation-and-sampling.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[10](10-gabor-fast-algorithms-and-unbalanced-sampling.md) →

> **課程**：時頻分析與小波轉換（Time-Frequency Analysis and Wavelet Transform），臺大電機系 — 第 9 集
> **講者**：丁建均教授
> **來源**：YouTube 錄影逐字稿（49:07，whisper large-v3-turbo）＋ 講義 `TFW4.pdf` pp. 115–126、`TFW_Write2.pdf` pp. 115–126
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【課堂討論】` 講者提問、學生回答
> - `【講義補充】` 講義或筆跡檔有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「short-time Fourier transform（STFT）」常聽成「修戴附電純風／修泰弗利恩傳控／秋泰伏列存分」，「DFT / FFT」聽成「DMT / DLT / DOT / FAT / FET / F1T」，「recursive（遞迴）」聽成「與科興／理科系統／鋁科型／旅客行為」，「Chirp-Z transform」聽成「切伯利存控／切本一層／純盒的滴純封／秋本離存貨／協格理准准」，「chirp」聽成「純盒／chip」，「convolution（卷積）」聽成「反母學／康姆讀詢／扛呼吸／CANNUSH／卡古訊／坎卜訊／卡模型」，「rectangular window」聽成「レッティングアウィンドウ／Lentangia / retail bunch / N-H」，「aliasing effect」聽成「EDIX的廢合／ADGeneffect」，「$\Delta_t, \Delta_f$」聽成「data t / data f / βT / θp / ZetaF」，「貼零（zero-padding）」聽成「Teen Nous」，「summation」聽成「閃微群／散面群／sarnation」，「vector」聽成「BET / VET」，「MATLAB」聽成「minlab / MainLab / Malev / MateLab」，「取樣」聽成「取暗」，「$m$」與「$X_1\left(m\right)$」常聽成「小 $N$」與「$S_1 N$」，「文獻」聽成「微信」。以下正文一律依講義還原為正確術語與變數記號，不再逐處標註。

> 這一集接續第 8 集的直接實作法（Direct Implementation），系統性地推導並比較短時傅立葉轉換（STFT）的三種**快速演算法**：先完成**方法二（FFT-Based Method）**的完整六步驟實作流程，特別解決離散傅立葉轉換（DFT）輸出索引非負但時頻分析包含**負頻率**的關鍵難題；接著推導僅適用於矩形窗（Rec-STFT）、卻能將複雜度壓到最低 $O\left(TF\right)$ 的**方法三（Recursive Method）**；最後介紹不需受限於 $\Delta_t \Delta_f = 1/N$、將轉換拆解為「乘 Chirp → 卷積 Chirp → 乘 Chirp」的**方法四（Chirp-Z Transform）**，並對四種方法完成運算速度與限制條件的總排序。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 回顧與方法二：FFT-Based 快速演算法推導](#1-回顧與方法二fft-based-快速演算法推導)
  - [1.1 從直接實作到 DFT 標準形式：變數變換與補零](#11-從直接實作到-dft-標準形式變數變換與補零)
  - [1.2 MATLAB 自動補零技巧與複雜度分析](#12-matlab-自動補零技巧與複雜度分析)
- [2. 方法二完整實作流程與負頻率索引處理](#2-方法二完整實作流程與負頻率索引處理)
  - [2.1 六步驟演算法架構](#21-六步驟演算法架構)
  - [2.2 負頻率索引問題：DFT 週期性證明與餘數映射](#22-負頻率索引問題dft-週期性證明與餘數映射)
  - [2.3 MATLAB 實作細節與執行時間](#23-matlab-實作細節與執行時間)
- [3. 方法三：遞迴演算法（Recursive Method）](#3-方法三遞迴演算法recursive-method)
  - [3.1 四項限制條件：僅適用於矩形窗](#31-四項限制條件僅適用於矩形窗)
  - [3.2 遞迴關係推導與兩步驟演算法](#32-遞迴關係推導與兩步驟演算法)
  - [3.3 複雜度分析：從 O(TN log N) 降至 O(TF)](#33-複雜度分析從-otn-log-n-降至-otf)
  - [3.4 為何非矩形窗無法使用遞迴法](#34-為何非矩形窗無法使用遞迴法)
- [4. 方法四：Chirp-Z 轉換法（Chirp-Z Transform）](#4-方法四chirp-z-轉換法chirp-z-transform)
  - [4.1 動機：擺脫 ΔtΔf = 1/N 的取樣限制](#41-動機擺脫-δtδf--1n-的取樣限制)
  - [4.2 二次相位拆解與三步驟架構](#42-二次相位拆解與三步驟架構)
  - [4.3 以 FFT 實現卷積與複雜度比較：為何慢約 3 倍](#43-以-fft-實現卷積與複雜度比較為何慢約-3-倍)
- [5. 四種 STFT 實作方法總比較](#5-四種-stft-實作方法總比較)
- [6. 一頁速查表](#6-一頁速查表)
- [7. 與後續集數的連結](#7-與後續集數的連結)

---

## 0. 這堂課要做什麼

> 註：錄影年份的舊版講義頁碼比現行新版 `TFW4.pdf` 少 18–20 頁（課堂口頭報的 p. 97、p. 101、p. 104 分別對應新版 `TFW4.pdf` p. 115、p. 119、p. 124；新版在 FFT-Based Method 中間增加了 2 頁細節投影片）。下表一律以現行講義頁碼標示。

| 主題 | 影片 | 講義 |
|---|---|---|
| 回顧直接實作與方法二（FFT-Based）變數變換 | [▶ 00:00](https://youtu.be/ll4H0tHxvCU?t=0) | `TFW4.pdf` pp. 115, 117, 119–121 |
| MATLAB `fft` 自動補零與 $O\left(TN\log N\right)$ 複雜度 | [▶ 03:10](https://youtu.be/ll4H0tHxvCU?t=190) | `TFW4.pdf` p. 122；`TFW_Write2.pdf` p. 122 |
| 方法二六步驟流程與參數 $N, Q$ 決定方式 | [▶ 05:47](https://youtu.be/ll4H0tHxvCU?t=347) | `TFW4.pdf` p. 123；`TFW_Write2.pdf` p. 123 |
| 負頻率索引：DFT 週期性證明、模運算與 MATLAB `+ 1` | [▶ 13:09](https://youtu.be/ll4H0tHxvCU?t=789) | `TFW4.pdf` p. 123；`TFW_Write2.pdf` p. 123 |
| 方法三（Recursive Method）限制、推導與 $O\left(TF\right)$ 複雜度 | [▶ 23:58](https://youtu.be/ll4H0tHxvCU?t=1438) | `TFW4.pdf` pp. 118, 124；`TFW_Write2.pdf` pp. 118, 124 |
| 方法四（Chirp-Z Transform）拆解、三步驟與 3 倍複雜度討論 | [▶ 38:19](https://youtu.be/ll4H0tHxvCU?t=2299) | `TFW4.pdf` pp. 125–126；`TFW_Write2.pdf` pp. 125–126 |
| 四種方法運算速度與限制條件總比較 | [▶ 47:49](https://youtu.be/ll4H0tHxvCU?t=2869) | `TFW4.pdf` pp. 117–118；`TFW_Write2.pdf` pp. 117–118 |

---

## 1. 回顧與方法二：FFT-Based 快速演算法推導

### 1.1 從直接實作到 DFT 標準形式：變數變換與補零

[▶ 00:00](https://youtu.be/ll4H0tHxvCU?t=0)

承接上一集（`TFW4.pdf` pp. 115–117），實作短時傅立葉轉換（Short-Time Fourier Transform, STFT）共有四種方法。第一種**直接實作法（Direct Implementation）**只是把連續定義

$$
X\left(t, f\right) = \int_{-\infty}^{\infty} w\left(t - \tau\right) x\left(\tau\right) e^{-j 2\pi f \tau}\, d\tau
$$

直接對時間軸與頻率軸取樣（令 $t = n\Delta_t$、$f = m\Delta_f$、$\tau = p\Delta_t$），並假設窗函數在 $\left|t\right| > B$ 時近似為 $0$、取 $Q = B / \Delta_t$，得到離散形式（`TFW4.pdf` p. 115，課堂報舊版 p. 97）：

$$
X\left(n\Delta_t, m\Delta_f\right) = \sum_{p = n - Q}^{n + Q} w\!\left(\left(n - p\right)\Delta_t\right) x\left(p\Delta_t\right) e^{-j 2\pi p m \Delta_t \Delta_f}\, \Delta_t
$$

設時間軸有 $T$ 個取樣點、頻率軸有 $F$ 個取樣點，每個 $\left(n, m\right)$ 都要加總 $2Q + 1$ 項，故直接實作法的運算複雜度為 $TF\left(2Q + 1\right) \approx 2TFQ = O\left(TFQ\right)$（三個大常數相乘，運算量非常可觀）。

[▶ 00:30](https://youtu.be/ll4H0tHxvCU?t=30) 為了借助快速傅立葉轉換（Fast Fourier Transform, FFT）加速，**方法二（FFT-Based Method，`TFW4.pdf` p. 119）**加入取樣間隔條件：

$$
\Delta_t \Delta_f = \frac{1}{N}, \qquad N \in \mathbb{Z}^+
$$

也就是要求 $\Delta_t \Delta_f$ 必須是某個正整數 $N$ 的倒數。代入上式後，核心指數項變成：

$$
X\left(n\Delta_t, m\Delta_f\right) = \sum_{p = n - Q}^{n + Q} w\!\left(\left(n - p\right)\Delta_t\right) x\left(p\Delta_t\right) e^{-j \frac{2\pi p m}{N}}\, \Delta_t
$$

[▶ 01:03](https://youtu.be/ll4H0tHxvCU?t=63) 比較標準 $N$ 點離散傅立葉轉換（Discrete Fourier Transform, DFT）的定義：

$$
Y\left[m\right] = \sum_{n = 0}^{N - 1} y\left[n\right] e^{-j \frac{2\pi m n}{N}}
$$

雖然指數項分母已經同樣出現 $N$，但求和範圍仍是 $p \in \left[n - Q, n + Q\right]$，並非從 $0$ 到 $N - 1$。因此做變數變換（[▶ 01:34](https://youtu.be/ll4H0tHxvCU?t=94)，`TFW4.pdf` pp. 119–120）：

$$
q = p - \left(n - Q\right) \quad \Longleftrightarrow \quad p = \left(n - Q\right) + q
$$

逐項檢查變換結果：
1. 求和上下限：$p = n - Q \implies q = 0$；$p = n + Q \implies q = 2Q$。
2. 窗函數自變數：$n - p = n - \left(n - Q + q\right) = Q - q$。
3. 指數項拆開：
   $$
   e^{-j \frac{2\pi p m}{N}} = e^{-j \frac{2\pi \left(n - Q + q\right) m}{N}} = e^{j \frac{2\pi \left(Q - n\right) m}{N}} e^{-j \frac{2\pi q m}{N}}
   $$

將與 $q$ 無關的項提出求和符號外，得到：

$$
X\left(n\Delta_t, m\Delta_f\right) = \Delta_t\, e^{j \frac{2\pi \left(Q - n\right) m}{N}} \sum_{q = 0}^{2Q} w\!\left(\left(Q - q\right)\Delta_t\right) x\!\left(\left(n - Q + q\right)\Delta_t\right) e^{-j \frac{2\pi q m}{N}}
$$

[▶ 02:35](https://youtu.be/ll4H0tHxvCU?t=155) 接著要求 $N \ge 2Q + 1$，把長度為 $2Q + 1$ 的加窗訊號片段在尾端**補零（zero-padding）**（補上 $N - 2Q - 1$ 個零）使其湊足 $N$ 點，定義：

$$
x_1\left(q\right) = \begin{cases}
w\!\left(\left(Q - q\right)\Delta_t\right) x\!\left(\left(n - Q + q\right)\Delta_t\right), & 0 \le q \le 2Q, \\
0, & 2Q < q < N.
\end{cases}
$$

（若窗函數為偶對稱 $w\left(t\right) = w\left(-t\right)$，可再令 $k = q - Q$，$-Q \le k \le Q$，使 $w\left(\left(Q - q\right)\Delta_t\right) = w\left(-k\Delta_t\right) = w\left(k\Delta_t\right)$，寫成 $x_1\left(q\right) = w\left(k\Delta_t\right) x\!\left(\left(n + k\right)\Delta_t\right)$，`TFW4.pdf` pp. 120–121。）

補零後求和上限便可擴展至 $N - 1$，完全化為標準 $N$ 點 DFT：

$$
X\left(n\Delta_t, m\Delta_f\right) = \Delta_t\, e^{j \frac{2\pi \left(Q - n\right) m}{N}} \sum_{q = 0}^{N - 1} x_1\left(q\right) e^{-j \frac{2\pi q m}{N}} = \Delta_t\, e^{j \frac{2\pi \left(Q - n\right) m}{N}}\, \mathrm{DFT}\!\left\{x_1\left(q\right)\right\}
$$

[▶ 02:05](https://youtu.be/ll4H0tHxvCU?t=125) 因為 $x_1\left(q\right)$ 截取的是訊號以 $n\Delta_t$ 為中心的區段 $\left[\left(n - Q\right)\Delta_t, \left(n + Q\right)\Delta_t\right]$，會隨 $n$ 改變，所以**對每一個固定的時間索引 $n$**，都要產生對應的 $x_1\left(q\right)$、做一次 $N$ 點 DFT，最後再乘上外層的相位與縮放因子 $\Delta_t e^{j \frac{2\pi \left(Q - n\right) m}{N}}$。

---

### 1.2 MATLAB 自動補零技巧與複雜度分析

[▶ 03:10](https://youtu.be/ll4H0tHxvCU?t=190) 【口頭】在 MATLAB 中，如果想同時完成「補零至 $N$ 點」與「計算 $N$ 點 DFT」，不需要手動建立零向量拼接，直接使用雙引數的 `fft` 指令即可：

```matlab
X1 = fft(x1, N);   % 若 length(x1) < N，MATLAB 會自動在尾端補零至 N 點再做 FFT
```

（註：`TFW_Write2.pdf` p. 122 筆跡檔僅簡記 `X1(m) = fft(x1(q))`，假設 `x1` 已補好零；課堂口頭與板書則特別補充利用 MATLAB 的 `fft(x1, N)` 自動補零技巧。）

[▶ 04:14](https://youtu.be/ll4H0tHxvCU?t=254) 令

$$
X_1\left(m\right) = \sum_{q = 0}^{N - 1} x_1\left(q\right) e^{-j \frac{2\pi q m}{N}}, \qquad 0 \le m \le N - 1
$$

**關鍵觀察**：只要對固定 $n$ 做**一次** $N$ 點 FFT，就可以把 $m = 0, 1, \dots, N - 1$ 全部的 $X_1\left(m\right)$ **一次全部算出來**！這也是為什麼分析方法二的運算複雜度時，頻率點數 $F$ 不會出現在主導項中。

[▶ 05:17](https://youtu.be/ll4H0tHxvCU?t=317) **複雜度分析**（`TFW4.pdf` p. 122、`TFW_Write2.pdf` p. 122）：
- 時間軸共有 $T$ 個取樣點，對每個 $n$ 都要做一次 $N$ 點 FFT（耗時 $N\log_2 N$），並乘上外層相位因子（共 $F$ 個頻率點）。
- 通常 $N \ge F$，故總運算量為：
  $$
  T\left(N\log_2 N + F\right) \approx T N \log_2 N = O\left(T N \log N\right)
  $$

相比直接實作法的 $O\left(TFQ\right)$（三個大常數相乘），方法二降至「兩個常數乘上其中一個常數的對數」，大幅加速。

---

## 2. 方法二完整實作流程與負頻率索引處理

### 2.1 六步驟演算法架構

[▶ 05:47](https://youtu.be/ll4H0tHxvCU?t=347) 講義 `TFW4.pdf` p. 123 整理出方法二的完整實作流程。首先設定時間軸與頻率軸的取樣點：

- **時間軸（共 $T$ 點，間隔 $\Delta_t$）**：
  $$
  t = n_0 \Delta_t,\ \left(n_0 + 1\right)\Delta_t,\ \left(n_0 + 2\right)\Delta_t,\ \dots,\ \left(n_0 + T - 1\right)\Delta_t
  $$
- **頻率軸（共 $F$ 點，間隔 $\Delta_f$）**：
  $$
  f = m_0 \Delta_f,\ \left(m_0 + 1\right)\Delta_f,\ \left(m_0 + 2\right)\Delta_f,\ \dots,\ \left(m_0 + F - 1\right)\Delta_f
  $$

完整的六個步驟如下：

1. **Step 1：計算初始參數 $n_0, m_0, T, F, N, Q$**（[▶ 06:50](https://youtu.be/ll4H0tHxvCU?t=410)）
   - 取樣完成後，起始索引 $n_0, m_0$ 與總點數 $T, F$ 皆已確定。
   - **$N$ 不是隨便選的**：由條件 $\Delta_t \Delta_f = 1/N$，必須取
     $$
     N = \frac{1}{\Delta_t \Delta_f}
     $$
   - **$Q$ 也不是隨便選的**：若窗函數支撐區間為 $\left[-B, B\right]$，則正半邊有 $Q = \dfrac{B}{\Delta_t}$ 點、負半邊有 $Q$ 點，加上中心 $0$ 共 **$2Q + 1$ 點**。
   - [▶ 09:24](https://youtu.be/ll4H0tHxvCU?t=564) **檢查限制條件**：必須確認 $N \ge 2Q + 1$（課堂口頭說「大於」，講義 p. 119 寫 $N \ge 2Q + 1$）。原因很直觀：窗函數內共有 $2Q + 1$ 個點，若 $N < 2Q + 1$，就無法把整個窗內的點全部放進 $N$ 點 DFT 中。若不滿足，必須重新挑選 $\Delta_t$ 與 $\Delta_f$。

2. **Step 2：初始化迴圈變數 $n = n_0$**（[▶ 10:26](https://youtu.be/ll4H0tHxvCU?t=626)）
   - 【口頭】雖然 MATLAB 並不擅長處理迴圈（loop），但因為每個固定 $n$ 都必須獨立執行一次 $N$ 點 FFT，因此這裡不得不對 $n = n_0, n_0 + 1, \dots, n_0 + T - 1$ 寫一層執行 $T$ 次的迴圈。

3. **Step 3：產生長度為 $N$ 的 $x_1\left(q\right)$**（[▶ 11:33](https://youtu.be/ll4H0tHxvCU?t=693)）
   - 依 `TFW4.pdf` pp. 120–121（課堂口頭報舊版 p. 101）的方法，取出訊號在索引範圍 $\left[n - Q, n + Q\right]$ 的 $2Q + 1$ 個點、乘上窗函數，並補上 $N - 2Q - 1$ 個零湊足 $N$ 點。

4. **Step 4：計算 $N$ 點 FFT**（[▶ 12:55](https://youtu.be/ll4H0tHxvCU?t=775)）
   - $X_1\left(m\right) = \mathrm{FFT}\left[x_1\left(q\right)\right]$。

5. **Step 5：將 $X_1\left(m\right)$ 轉換為 $X\left(n\Delta_t, m\Delta_f\right)$**（[▶ 13:09](https://youtu.be/ll4H0tHxvCU?t=789)）
   - 處理負頻率索引（見下節 2.2）並乘上外層相位因子 $\Delta_t e^{j \frac{2\pi \left(Q - n\right) m}{N}}$。

6. **Step 6：更新 $n \leftarrow n + 1$**（[▶ 22:55](https://youtu.be/ll4H0tHxvCU?t=1375)）
   - 重複 Step 3 至 Step 5，直到 $n = n_0 + T - 1$ 結束。

---

### 2.2 負頻率索引問題：DFT 週期性證明與餘數映射

[▶ 13:09](https://youtu.be/ll4H0tHxvCU?t=789)

執行完 Step 4 後，有一個初學者極易出錯的陷阱：**$X_1\left(m\right)$ 並不是我們最終要的順序，甚至無法直接用負的 $m$ 去查表！**

- **問題所在**：標準 $N$ 點 DFT 的輸出索引永遠是非負整數 $0 \le m \le N - 1$。但在時頻分析中，頻率 $f = m\Delta_f$ 可以是**負頻率**，因此 $m = f / \Delta_f \in \left[m_0, m_0 + F - 1\right]$ 經常會出現負值（不在 $\left[0, N - 1\right]$ 範圍內）。
- **解決關鍵：DFT 的週期性（Periodicity）**（[▶ 15:12](https://youtu.be/ll4H0tHxvCU?t=912)，`TFW_Write2.pdf` p. 123）

**定理**：對任意整數 $m$，$N$ 點 DFT 滿足以 $N$ 為週期的週期性：

$$
X_1\left[m + N\right] = X_1\left[m\right]
$$

**證明**：直接將 $m + N$ 代入 DFT 定義：

$$
\begin{aligned}
X_1\left[m + N\right] &= \sum_{q = 0}^{N - 1} x_1\left(q\right) e^{-j \frac{2\pi q \left(m + N\right)}{N}} \\
&= \sum_{q = 0}^{N - 1} x_1\left(q\right) e^{-j \frac{2\pi q m}{N}} e^{-j \frac{2\pi q N}{N}} \\
&= \sum_{q = 0}^{N - 1} x_1\left(q\right) e^{-j \frac{2\pi q m}{N}} \underbrace{e^{-j 2\pi q}}_{=\,1} \\
&= X_1\left[m\right]
\end{aligned}
$$

其中最後一步成立是因為 $q \in \mathbb{Z}$，故 $e^{-j 2\pi q} = \cos\left(2\pi q\right) - j\sin\left(2\pi q\right) = 1$。$\blacksquare$

[▶ 17:18](https://youtu.be/ll4H0tHxvCU?t=1038) 由於 $X_1\left[m\right] = X_1\left[m + N\right]$，當 $m$ 為負數時，只要對 $m$ 取除以 $N$ 的**餘數**（將其加上 $N$ 的倍數拉回 $\left[0, N - 1\right]$），就能查到對應的 DFT 結果。課堂上以雙括號記號 $\left(\left(m\right)\right)_N$（講義記為 $m_1 = \mathrm{mod}\left(m, N\right)$）表示 $m$ 除以 $N$ 的非負餘數（[▶ 17:59](https://youtu.be/ll4H0tHxvCU?t=1079)）：

$$
m_1 = \left(\left(m\right)\right)_N = m\ (\mathrm{mod}\ N) \in \left\{0, 1, \dots, N - 1\right\}
$$

特別地，若 $-N + 1 \le m \le -1$，則 $m_1 = m + N$。

**數值範例**（[▶ 18:29](https://youtu.be/ll4H0tHxvCU?t=1109)）：設 $N = 1000$，DFT 輸出索引為 $0 \sim 999$：
- 若由 $m = f / \Delta_f$ 算出 $m = -100$，因為 $-100 = -1000 + 900$，故 $\mathrm{mod}\left(-100, 1000\right) = 900$，用 $X_1\left[900\right]$ 取代 $X_1\left[-100\right]$。
- 同理：$m = -1 \mapsto 999$、$m = -2 \mapsto 998$、$m = -3 \mapsto 997$，依此類推。

---

### 2.3 MATLAB 實作細節與執行時間

[▶ 20:05](https://youtu.be/ll4H0tHxvCU?t=1205) 【口頭】在 MATLAB 中撰寫 Step 5 時，有兩個極重要細節：

1. **MATLAB 的陣列索引從 `1` 開始（1-based indexing）**：
   - `mod(m, N)` 的結果落在 $0 \sim N - 1$（例如 `mod(-100, 1000) = 900`）。
   - 由於數學推導習慣索引從 $0$ 開始，但 MATLAB 陣列索引從 `1` 開始，取值時必須再**加 1**：
     ```matlab
     X1(mod(m, N) + 1)
     ```
   > ⚠️ 逐字稿缺字：[▶ 20:35](https://youtu.be/ll4H0tHxvCU?t=1235) 原字幕將「大 $N$ 等於 $1000$」誤記為「大 M 的 1500」，且將「數學上習慣從 $0$ 開始」誤記為「數學上面習慣從一開始」，依前後文（結果為 $900$、以及後面強調 MATLAB 從 1 開始故須加 1）修正。

2. **別忘了乘上外層相位與縮放因子**（[▶ 21:49](https://youtu.be/ll4H0tHxvCU?t=1309)）：
   $$
   X\left(n\Delta_t, m\Delta_f\right) = \Delta_t\, e^{j \frac{2\pi \left(Q - n\right) m}{N}}\, X_1\left(m_1\right), \qquad m_1 = \mathrm{mod}\left(m, N\right)
   $$
   [▶ 22:20](https://youtu.be/ll4H0tHxvCU?t=1340) 注意外層指數 $e^{j \frac{2\pi \left(Q - n\right) m}{N}}$ 中的 $m$ 直接代入原本的 $m = f / \Delta_f$（**可以是負數**），不必特意替換成 $m_1$（雖然在數學上因 $Q - n \in \mathbb{Z}$，兩者結果相等）。

3. **作業實測效能基準**（[▶ 23:10](https://youtu.be/ll4H0tHxvCU?t=1390)）：【口頭】第二次作業的程式題會要求同學實作 STFT。若以方法二（FFT-Based）正確寫出程式，**不含畫圖時間**的運算時間通常會在 **1 秒以內**（畫圖有時反而會花比較久）。

---

## 3. 方法三：遞迴演算法（Recursive Method）

### 3.1 四項限制條件：僅適用於矩形窗

[▶ 23:58](https://youtu.be/ll4H0tHxvCU?t=1438)

方法二雖已大幅加速，但還不是最快的。真正運算量最少的是**方法三：遞迴法（Recursive Method，`TFW4.pdf` p. 124）**，代價是它在所有方法中**限制條件最多**。

先整理前兩者與方法三的限制條件對比（`TFW4.pdf` pp. 116, 118–119, 124）：
- **方法一（Direct）**：僅有 **1 個**限制——防混疊條件 $\Delta_t < \dfrac{1}{2\left(\Omega_x + \Omega_w\right)}$。
- **方法二（FFT-Based）**：有 **3 個**限制：
  1. $\Delta_t < \dfrac{1}{2\left(\Omega_x + \Omega_w\right)}$（防混疊）
  2. $\Delta_t \Delta_f = \dfrac{1}{N}$，$N \in \mathbb{Z}^+$（為了使用 $N$ 點 DFT）
  3. $N = \dfrac{1}{\Delta_t \Delta_f} \ge 2Q + 1$（為了容納窗函數內所有取樣點）
- **方法三（Recursive）**：有 **4 個**限制——除了方法二的全部 3 個限制外，還多出第 4 個限制：
  4. **僅適用於矩形窗 STFT（Rec-STFT）**！

[▶ 25:37](https://youtu.be/ll4H0tHxvCU?t=1537) 方法三**不適用**於高斯窗（Gabor transform），也不適用於三角窗（triangular window）或 Hanning / Hamming 窗。

> ⚠️ 待確認：[▶ 25:37](https://youtu.be/ll4H0tHxvCU?t=1537) 原字幕將某種常用非矩形窗函數聽成「Heavy function」（`TFW2.pdf` II-E 並列 Hanning 與 Hamming 窗，皆為非矩形窗），確切口語念的是 Hanning 或 Hamming 待回聽原影片確認。

---

### 3.2 遞迴關係推導與兩步驟演算法

[▶ 26:09](https://youtu.be/ll4H0tHxvCU?t=1569)

從離散 STFT 公式（`TFW4.pdf` p. 115，課堂報舊版 p. 97）出發，並搭配條件 $\Delta_t \Delta_f = 1/N$：

$$
X\left(n\Delta_t, m\Delta_f\right) = \sum_{p = n - Q}^{n + Q} w\!\left(\left(n - p\right)\Delta_t\right) x\left(p\Delta_t\right) e^{-j \frac{2\pi p m}{N}}\, \Delta_t
$$

[▶ 27:25](https://youtu.be/ll4H0tHxvCU?t=1645) 當窗函數為**矩形窗**（$w\left(t\right) = 1$ for $\left|t\right| \le B$，故當 $n - Q \le p \le n + Q$ 時 $w\!\left(\left(n - p\right)\Delta_t\right) = 1$），窗函數因子直接消去，簡化為（`TFW4.pdf` p. 124，課堂報舊版 p. 104 右上方）：

$$
X\left(n\Delta_t, m\Delta_f\right) = \sum_{p = n - Q}^{n + Q} x\left(p\Delta_t\right) e^{-j \frac{2\pi p m}{N}}\, \Delta_t
$$

[▶ 28:32](https://youtu.be/ll4H0tHxvCU?t=1712) **核心洞察**：觀察求和符號裡面的被加項 $x\left(p\Delta_t\right) e^{-j \frac{2\pi p m}{N}} \Delta_t$——**它完全與 $n$ 無關！**唯一隨 $n$ 改變的只有求和的起訖範圍。將 $n$ 換成前一個時間點 $n - 1$：

$$
X\left(\left(n - 1\right)\Delta_t, m\Delta_f\right) = \sum_{p = n - 1 - Q}^{n - 1 + Q} x\left(p\Delta_t\right) e^{-j \frac{2\pi p m}{N}}\, \Delta_t
$$

[▶ 29:49](https://youtu.be/ll4H0tHxvCU?t=1789) 比較兩個求和區間 $\left[n - Q, n + Q\right]$ 與 $\left[n - 1 - Q, n - 1 + Q\right]$：
- 中間從 $p = n - Q$ 到 $p = n - 1 + Q$ 的 $2Q$ 項完全重疊；
- 相較於 $n - 1$，第 $n$ 點**少了**最左邊的 $p = n - Q - 1$ 那一項，**多了**最右邊的 $p = n + Q$ 那一項。

因此，直接得到相鄰時間點之間的**遞迴更新公式（Recursive Formula）**：

$$
\begin{aligned}
X\left(n\Delta_t, m\Delta_f\right) =\;& X\left(\left(n - 1\right)\Delta_t, m\Delta_f\right) \\
&- x\!\left(\left(n - Q - 1\right)\Delta_t\right) e^{-j \frac{2\pi \left(n - Q - 1\right) m}{N}}\, \Delta_t \\
&+ x\!\left(\left(n + Q\right)\Delta_t\right) e^{-j \frac{2\pi \left(n + Q\right) m}{N}}\, \Delta_t
\end{aligned}
$$

[▶ 31:57](https://youtu.be/ll4H0tHxvCU?t=1917) 由此構成方法三的**兩步驟演算法**（`TFW4.pdf` p. 124）：

1. **初始點 $n = n_0 = \min\left(n\right)$：只做一次 $N$ 點 FFT**
   $$
   X\left(n_0 \Delta_t, m\Delta_f\right) = \Delta_t\, e^{j \frac{2\pi \left(Q - n_0\right) m}{N}} \sum_{q = 0}^{N - 1} x_1\left(q\right) e^{-j \frac{2\pi q m}{N}}
   $$
   其中 $x_1\left(q\right) = x\!\left(\left(n_0 - Q + q\right)\Delta_t\right)$（$0 \le q \le 2Q$），$x_1\left(q\right) = 0$（$2Q < q < N$）。（註：`TFW4.pdf` p. 124 印刷稿在 $x_1\left(q\right)$ 處漏印下標 $0$ 而寫成 $n$，實際應為 $n_0$。）
2. **其餘所有點 $n = n_0 + 1, n_0 + 2, \dots, \max\left(n\right)$：完全不需再做 FFT！**
   直接利用前一點結果，套用上述遞迴公式「減掉離開窗的舊項、加上新進窗的新項」即可。

---

### 3.3 複雜度分析：從 O(TN log N) 降至 O(TF)

[▶ 32:27](https://youtu.be/ll4H0tHxvCU?t=1947)

逐步計算方法三的總運算量（`TFW_Write2.pdf` p. 124）：
1. **第 1 步（僅 1 次 $N$ 點 FFT）**：耗時 $N\log_2 N$（加上初始點外層相位乘算 $F$）。
2. **第 2 步（其餘 $T - 1$ 個時間點）**：[▶ 33:05](https://youtu.be/ll4H0tHxvCU?t=1985) 要特別注意，對每個固定的 $n$，減去與加上的那兩項裡都含有頻率索引 $m$，而 $m$ 共有 **$F$ 個值**！因此這兩項並非純量，而是**長度為 $F$ 的向量（$F$-point vector）**。每往前推一個 $n$，都需要做 $2F$ 次運算（減一個 $F$ 點向量、加一個 $F$ 點向量）。
3. **合併與近似**（[▶ 34:09](https://youtu.be/ll4H0tHxvCU?t=2049)）：
   $$
   \text{總運算量} = N\log_2 N + F + \left(T - 1\right)\cdot 2F \approx N\log_2 N + 2TF
   $$
   - 當 $T$ 很大時，$T - 1 \approx T$。
   - 比較 $N\log_2 N$ 與 $2TF$：$TF$ 是**兩個大常數相乘**，而 $N\log_2 N$ 介於「一個常數」與「兩個常數相乘」之間，通常遠小於 $TF$ 而可忽略。
   - 以 Big-O 表示時省略常數係數 $2$，最終複雜度為：
     $$
     \text{Complexity} = O\left(TF\right)
     $$

[▶ 35:44](https://youtu.be/ll4H0tHxvCU?t=2144) 因為輸出的時頻矩陣本身就有 $T \times F$ 個元素，$O\left(TF\right)$ 已經是僅剩兩個常數相乘的最低階複雜度，故方法三是所有 STFT 實作法中**運算量最少、速度最快**的方法。

> 【講義補充】`TFW_Write2.pdf` p. 118 在方法三（Recursive Method）的缺點欄除了「only suitable for rec-STFT（第 4 個限制）」外，亦簡列第二項缺點「accumulated error（誤差累積）」，本集課堂未展開細講。

---

### 3.4 為何非矩形窗無法使用遞迴法

[▶ 36:46](https://youtu.be/ll4H0tHxvCU?t=2206)

如果窗函數**不是**矩形窗（例如高斯窗、三角窗等），$w\!\left(\left(n - p\right)\Delta_t\right)$ 無法被省略：
- 當 $n$ 變成 $n - 1$ 時，不只是求和範圍左右移動一格，**求和符號內部的每一項權重 $w\!\left(\left(n - p\right)\Delta_t\right)$ 全部都會隨著 $n$ 改變**！
- 既然中間的 $2Q$ 項無法沿用前一點的總和，就完全不能寫成「前一點減一項、加一項」的遞迴形式。

[▶ 37:48](https://youtu.be/ll4H0tHxvCU?t=2268) **工程取捨總結**：這也呼應了前面章節的結論——雖然矩形窗 STFT（Rec-STFT）的時頻解析度與旁瓣表現不如 Gabor 轉換，但當應用場景**極度在意運算速度**時，Rec-STFT 反而是最佳選擇，因為唯有它能啟用 $O\left(TF\right)$ 的遞迴快速演算法。

---

## 4. 方法四：Chirp-Z 轉換法（Chirp-Z Transform）

### 4.1 動機：擺脫 ΔtΔf = 1/N 的取樣限制

[▶ 38:19](https://youtu.be/ll4H0tHxvCU?t=2299)

方法二與方法三都需要條件 $\Delta_t \Delta_f = 1/N$（$N$ 為正整數），這意味著取樣間隔不能任意挑選。

[▶ 39:21](https://youtu.be/ll4H0tHxvCU?t=2361) 舉例來說，如果我們希望取樣間隔選成包含無理數的形式（例如 $\Delta_t$ 與 $\pi$ 的倒數有關），就很難讓 $\Delta_t \Delta_f$ 剛好等於某個正整數的倒數。那麼，當 $\Delta_t \Delta_f \ne 1/N$ 時，難道只能退回超慢的方法一嗎？

答案是否定的——文獻中還有**方法四：Chirp-Z 轉換（Chirp-Z Transform, CZT，`TFW4.pdf` pp. 125–126）**（雖然普及度不如方法二與方法三，但仍具備快速演算法）。

---

### 4.2 二次相位拆解與三步驟架構

[▶ 39:51](https://youtu.be/ll4H0tHxvCU?t=2391)

Chirp-Z 轉換的核心精神全濃縮在一個配方法恆等式（`TFW4.pdf` p. 125）。由平方展開

$$
\left(p - m\right)^2 = p^2 - 2pm + m^2 \quad \Longrightarrow \quad -2pm = -p^2 + \left(p - m\right)^2 - m^2
$$

兩邊同乘 $j\pi \Delta_t \Delta_f$ 後取指數，即得頭尾 $p^2$、$m^2$ 抵銷、中間留下 $-2pm$ 的拆解式：

$$
\exp\!\left(-j 2\pi p m \Delta_t \Delta_f\right) = \exp\!\left(-j\pi p^2 \Delta_t \Delta_f\right) \exp\!\left(j\pi \left(p - m\right)^2 \Delta_t \Delta_f\right) \exp\!\left(-j\pi m^2 \Delta_t \Delta_f\right)
$$

將此拆解式直接代入離散 STFT（注意**完全不需要**假設 $\Delta_t \Delta_f = 1/N$）：

$$
X\left(n\Delta_t, m\Delta_f\right) = \Delta_t\, e^{-j\pi m^2 \Delta_t \Delta_f} \sum_{p = n - Q}^{n + Q} w\!\left(\left(n - p\right)\Delta_t\right) x\left(p\Delta_t\right) e^{-j\pi p^2 \Delta_t \Delta_f}\, e^{j\pi \left(p - m\right)^2 \Delta_t \Delta_f}
$$

[▶ 40:58](https://youtu.be/ll4H0tHxvCU?t=2458) **為何中間的求和就是卷積（Convolution）？**
回顧《信號與系統》中卷積的定義：$y\left(t\right) = \left(x * h\right)\left(t\right) = \int x\left(\tau\right) h\left(t - \tau\right) d\tau$，核心特徵是核函數的自變數為「輸出索引減去輸入索引」。在這裡，$p$ 是輸入索引、$m$ 是輸出索引，而 $\left(p - m\right)^2 = \left(m - p\right)^2$ 正是兩者相減的函數！

因此，對每一個固定的時間索引 $n$，整個 STFT 被拆成清晰的**三個步驟**（`TFW4.pdf` pp. 125–126）：

- **Step 1（乘上 Chirp）**：
  $$
  x_1\left[p\right] = w\!\left(\left(n - p\right)\Delta_t\right) x\left(p\Delta_t\right) e^{-j\pi p^2 \Delta_t \Delta_f}, \qquad n - Q \le p \le n + Q
  $$
- **Step 2（與 Chirp 做線性卷積）**：
  $$
  X_2\left[n, m\right] = \sum_{p = n - Q}^{n + Q} x_1\left[p\right] c\left[m - p\right], \qquad c\left[m\right] = e^{j\pi m^2 \Delta_t \Delta_f}
  $$
- **Step 3（再乘上 Chirp）**：
  $$
  X\left(n\Delta_t, m\Delta_f\right) = \Delta_t\, e^{-j\pi m^2 \Delta_t \Delta_f}\, X_2\left[n, m\right]
  $$

[▶ 42:23](https://youtu.be/ll4H0tHxvCU?t=2543) **物理意義與命名由來**：上述三個指數函數 $e^{-j\pi p^2 \Delta_t \Delta_f}$、$e^{j\pi m^2 \Delta_t \Delta_f}$、$e^{-j\pi m^2 \Delta_t \Delta_f}$ 的相位全都是**二次多項式**，也就是說它們全都是 **chirp 訊號**！整個演算法的本質就是「先乘第一個 chirp $\to$ 與第二個 chirp 做卷積 $\to$ 再乘第三個 chirp」，因此得名 **Chirp-Z Transform**。

---

### 4.3 以 FFT 實現卷積與複雜度比較：為何慢約 3 倍

[▶ 43:28](https://youtu.be/ll4H0tHxvCU?t=2608)

由於 Step 2 是一個線性卷積（linear convolution），我們可以利用「時域卷積＝頻域相乘」的性質，以 FFT 來加速計算，因此 Chirp-Z 轉換同樣是快速演算法。

[▶ 44:34](https://youtu.be/ll4H0tHxvCU?t=2674) 計算複雜度：
- 對每一個固定的 $n$（共 $T$ 點），需要執行一次 Step 1（$2Q + 1$ 次乘法）、一次 Step 2（卷積，複雜度 $O\left(N\log N\right)$）與一次 Step 3（$F$ 次乘法）。
- 因此漸近複雜度（Big-O）同樣是：
  $$
  \text{Complexity} = O\left(T N \log N\right)
  $$

[▶ 45:40](https://youtu.be/ll4H0tHxvCU?t=2740) 【課堂討論】老師提問：「方法二（FFT-Based）與方法四（Chirp-Z）的 Big-O 複雜度看起來一模一樣，都是 $O\left(TN\log N\right)$，但實際上哪一個比較慢？大約慢幾倍？」（提示：計算一次卷積需要幾次傅立葉轉換？）

[▶ 46:14](https://youtu.be/ll4H0tHxvCU?t=2774) 同學（學號尾數 021）答對：**一次卷積要做 3 次傅立葉轉換！**

老師接著寫出完整關係（[▶ 46:49](https://youtu.be/ll4H0tHxvCU?t=2809)，`TFW_Write2.pdf` p. 126）：要計算 $X_2 = x_1 * c$，必須利用卷積定理 $\mathcal{F}\left\{x_1 * c\right\} = \mathcal{F}\left\{x_1\right\} \cdot \mathcal{F}\left\{c\right\}$，也就是：

$$
X_2 = \mathrm{IFFT}\!\left(\mathrm{FFT}\left(x_1\right) \cdot \mathrm{FFT}\left(c\right)\right)
$$

這需要：
1. 對 $x_1$ 做一次 FFT；
2. 對 $c$ 做一次 FFT；
3. 將兩者逐點相乘後，再做一次反傅立葉轉換（IFFT）。

總共耗費 **$3$ 次 FFT**！因此每個 $n$ 的運算量為 $2Q + 1 + 3N\log_2 N + F$，總運算量近似為（`TFW_Write2.pdf` p. 126）：

$$
T\left(2Q + 1 + 3N\log_2 N + F\right) \approx 3TN\log_2 N = O\left(TN\log N\right)
$$

雖然漸近階數與方法二相同，但方法四的實際運算時間大約會是方法二的 **3 倍**左右。

> 【講義補充】`TFW4.pdf` p. 126 下方提出問題「Step 2 要用多少點的 DFT？」，並於 `TFW4.pdf` pp. 127–131 討論有限長對有限長（Case 1：$N + K - 1$ 點）與有限長對無限長序列（Case 2：求局部輸出時需截取之 $h\left[k\right]$ 範圍與 $L = N + M - 1$ 點 FFT）的線性卷積技巧，本集尚未講到。

---

## 5. 四種 STFT 實作方法總比較

[▶ 47:49](https://youtu.be/ll4H0tHxvCU?t=2869)

綜合第 8 集與本集所學，將 STFT 的四種實作方法依**運算速度**與**限制條件數量**做最終排序（`TFW4.pdf` pp. 117–118、`TFW_Write2.pdf` pp. 117–118）：

1. **運算速度排序（由快到慢）**：
   $$
   \text{方法三（Recursive）} \;>\; \text{方法二（FFT-Based）} \;>\; \text{方法四（Chirp-Z）} \;>\; \text{方法一（Direct）}
   $$
   （換算成運算時間，即筆跡檔 `TFW_Write2.pdf` p. 118 所記：$\text{(A)} > \text{(D)} > \text{(B)} > \text{(C)}$。）

2. **限制條件數量排序（由多到少）**：
   $$
   \text{方法三（4 條）} \;>\; \text{方法二（3 條）} \;>\; \text{方法四（1 條）} \;=\; \text{方法一（1 條）}
   $$
   [▶ 48:21](https://youtu.be/ll4H0tHxvCU?t=2901) 因為方法四從頭到尾沒有用到 $\Delta_t \Delta_f = 1/N$，所以原本方法二為了套用 DFT 而引入的兩條限制（$\Delta_t \Delta_f = 1/N$ 與 $N \ge 2Q + 1$）全部解除，**唯一的限制條件**與方法一相同，僅剩防混疊條件：
   $$
   \Delta_t < \frac{1}{2\left(\Omega_x + \Omega_w\right)}
   $$

| 方法 | 漸近複雜度 | 實務運算量估算 | 限制條件 | 適用窗函數 | 優缺點總結 |
|---|---|---|---|---|---|
| **(1) Direct Implementation** | $O\left(TFQ\right)$ | $\approx 2TFQ$ | 僅 1 條：$\Delta_t < \dfrac{1}{2\left(\Omega_x + \Omega_w\right)}$ | 任意窗 | 最簡單、最彈性，但最慢 |
| **(2) FFT-Based Method** | $O\left(TN\log N\right)$ | $\approx TN\log_2 N$ | 3 條：防混疊、$\Delta_t \Delta_f = \dfrac{1}{N}$、$N \ge 2Q + 1$ | 任意窗 | 速度快（一般實作主力），但 $\Delta_t \Delta_f$ 受限 |
| **(3) Recursive Method** | $O\left(TF\right)$ | $\approx N\log_2 N + 2TF$ | 4 條：同上 3 條 ＋ 矩形窗 | **僅矩形窗** | 速度最快，但限制最多（且有誤差累積【講義補充】） |
| **(4) Chirp-Z Transform** | $O\left(TN\log N\right)$ | $\approx 3TN\log_2 N$ | 僅 1 條：$\Delta_t < \dfrac{1}{2\left(\Omega_x + \Omega_w\right)}$ | 任意窗 | 與方法一一樣彈性且可加速，但約比方法二慢 3 倍 |

（[▶ 48:52](https://youtu.be/ll4H0tHxvCU?t=2932) 老師宣布今天上課到此結束，影片於 49:07 處在結語提醒中途結束。）

---

## 6. 一頁速查表

### 三種快速演算法核心公式與關鍵一步

| 方法 | 核心公式 | 推導／實作關鍵一步 | 複雜度 |
|---|---|---|---|
| **方法二：FFT-Based**（`TFW4.pdf` pp. 119–123） | $X\left(n\Delta_t, m\Delta_f\right) = \Delta_t e^{j\frac{2\pi\left(Q-n\right)m}{N}} X_1\left(m_1\right)$，$X_1 = \mathrm{FFT}\left(x_1\right)$，$m_1 = \mathrm{mod}\left(m, N\right)$ | 令 $\Delta_t \Delta_f = 1/N$、變數變換 $q = p - \left(n - Q\right)$、補零至 $N \ge 2Q + 1$ 點；以 DFT 週期性 $X_1\left[m+N\right]=X_1\left[m\right]$ 解決負頻率索引 | $O\left(TN\log N\right)$（$\approx TN\log_2 N$） |
| **方法三：Recursive**（`TFW4.pdf` p. 124） | $X\left(n\Delta_t, m\Delta_f\right) = X\left(\left(n-1\right)\Delta_t, m\Delta_f\right) - x\!\left(\left(n-Q-1\right)\Delta_t\right) e^{-j\frac{2\pi\left(n-Q-1\right)m}{N}}\Delta_t + x\!\left(\left(n+Q\right)\Delta_t\right) e^{-j\frac{2\pi\left(n+Q\right)m}{N}}\Delta_t$ | 矩形窗使 $w = 1$，被加項與 $n$ 無關；僅 $n = n_0$ 做 1 次 FFT，其餘 $T - 1$ 點每步加減兩支 $F$ 點向量（$2F$ 運算） | $O\left(TF\right)$（$\approx N\log_2 N + 2TF$） |
| **方法四：Chirp-Z**（`TFW4.pdf` pp. 125–126） | $e^{-j2\pi pm\Delta_t\Delta_f} = e^{-j\pi p^2\Delta_t\Delta_f}\, e^{j\pi\left(p-m\right)^2\Delta_t\Delta_f}\, e^{-j\pi m^2\Delta_t\Delta_f}$ | 拆成「乘 chirp $\to$ 卷積 chirp $\to$ 乘 chirp」，完全免除 $\Delta_t\Delta_f = 1/N$；卷積需 3 次 FFT（`IFFT(FFT(x1)*FFT(c))`）故慢約 3 倍 | $O\left(TN\log N\right)$（$\approx 3TN\log_2 N$） |

### MATLAB 實作易錯點速查

| 情境 | 正確寫法 | 原因 |
|---|---|---|
| 同時補零至 $N$ 點並算 FFT | `X1 = fft(x1, N);` | 若 `x1` 長度小於 $N$，自動尾端補零至 $N$ 點 |
| 負頻率 $m$ 轉 MATLAB 索引 | `X1(mod(m, N) + 1)` | DFT 具週期 $N$；`mod` 回傳 $0 \sim N-1$，MATLAB 陣列從 `1` 起算須 `+ 1` |
| 外層相位因子之 $m$ | `dt * exp(1j*2*pi*(Q-n)*m/N) .* X1(mod(m,N)+1)` | 相位指數直接代入原始 $m = f / \Delta_f$（可為負） |

### 總排序口訣

- **速度（快 → 慢）**：Recursive $\left(O\left(TF\right)\right)$ $>$ FFT-Based $\left(TN\log_2 N\right)$ $>$ Chirp-Z $\left(3TN\log_2 N\right)$ $>$ Direct $\left(2TFQ\right)$。
- **限制（多 → 少）**：Recursive（4 條）$>$ FFT-Based（3 條）$>$ Chirp-Z（1 條）$=$ Direct（1 條）。

---

## 7. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| Chirp-Z Step 2 線性卷積的 DFT 點數問題（`TFW4.pdf` p. 126） | 第 10 集（`TFW4.pdf` pp. 127–131）：有限長與無限長序列線性卷積的精確 FFT 點數設計（Case 1 / Case 2） |
| FFT-Based Method 的 $O\left(TN\log N\right)$ 瓶頸（對每個 $n$ 都要算一次 FFT） | 第 10 集（`TFW4.pdf` pp. 132–135）：不平衡取樣（Unbalanced Sampling，$\Delta_t = S\Delta_\tau$）將複雜度再降 $S$ 倍至 $O\left(\frac{T}{S}N\log N\right)$，以及非均勻 $\Delta_t$ |
| Chirp 訊號（二次相位）與線性卷積加速 | Ch. VIII（`TFW8.pdf`）：分數傅立葉轉換（FRFT）與線性正則轉換（LCT）之快速演算法 |
| 時頻實作與程式作業（作業二） | 後續 WDF（Ch. V）與其他時頻分布（Ch. VI–VII）之數值實作皆沿用本集之 FFT、補零與模運算索引架構 |

---

## 附：本集一句話總結

> **STFT 的快速實作是在「運算速度」與「取樣／窗函數限制」之間做取捨：FFT-Based 法藉 $\Delta_t\Delta_f = 1/N$ 與 DFT 週期性將複雜度降至 $O\left(TN\log N\right)$，矩形窗專屬的遞迴法以單次 FFT 加減向量達到極速 $O\left(TF\right)$，而 Chirp-Z 轉換則靠二次相位拆解免除 $\Delta_t\Delta_f$ 限制，代價是卷積需 3 次 FFT 而比 FFT-Based 慢約 3 倍。**

---

## ⚠️ 待確認清單

1. [▶ 25:37](https://youtu.be/ll4H0tHxvCU?t=1537) 講者列舉不適用遞迴法的非矩形窗函數時，whisper 將其中一種窗函數聽成「Heavy function」（對應 `TFW2.pdf` II-E 的 Hanning 或 Hamming 窗），確切口語念的是 Hanning 還是 Hamming 待回聽原影片確認。

---

*筆記依據丁建均教授「時頻分析與小波轉換」10/4-3 錄影逐字稿（whisper large-v3-turbo，49:07）與講義 `TFW4.pdf`、`TFW_Write2.pdf` 整理。*
