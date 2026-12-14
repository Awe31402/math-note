---
course: 時頻分析與小波轉換（臺大電機系，丁建均）
episode: 14
lecture: 10/18-2（第六週第二節）
date: 10/18
video: https://youtu.be/m-eQOuwD0eU
notes: 講義 `TFW5.pdf`（V. Wigner Distribution Function）pp. 160–164, 167–169（參照 pp. 147, 151, 153–154；筆跡檔 `TFW_Write3.pdf` pp. 161, 163, 167–168）；`TFW4.pdf` 附錄七 p. 139；`TFW6.pdf` 附錄九 pp. 206–207
---

# 第 14 集 · 10/18-2：WDF 數學性質、優缺點限制與加窗韋格納分布（Windowed WDF） [▶ 影片](https://youtu.be/m-eQOuwD0eU)

← 上一集：[13](13-wdf-fast-algorithms.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[15](15-windowed-wdf-and-cross-term-analysis.md) →

> **課程**：時頻分析與小波轉換（Time-Frequency Analysis and Wavelet Transform），臺大電機系 — 第 14 集
> **講者**：丁建均教授
> **來源**：YouTube 錄影逐字稿（39:43，whisper large-v3-turbo）＋ 講義 `TFW5.pdf` pp. 160–164, 167–169（參照 pp. 147, 151, 153–154）、`TFW_Write3.pdf` pp. 161, 163, 167–168、`TFW4.pdf` 附錄七 p. 139、`TFW6.pdf` 附錄九 pp. 206–207
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【課堂討論】` 講者提問、學生回答
> - `【講義補充】` 講義或筆跡檔有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「韋格納分布（Wigner distribution function, WDF）」常聽成「瑋格納／維格拉／偽跟那／糾纳分部（分布／分母／根部）」，「短時傅立葉轉換（STFT）」聽成「修太／邱泰／休胎伏列純鳳（純孔／存貨／存放）」，「Gabor transform」聽成「GAPER寸封」，「傅立葉轉換」聽成「負列／複裂／副理轉換（轉化）」，「交叉項（cross-term）」聽成「Costent／Coshton／Costham／投資可能／口水」，「實數（real）」聽成「綠額／綠二／時速／次數／死數」，「複數（complex）」聽成「長灰時／負數」，「共軛（conjugate / conjugation）」聽成「坎尼h／Candigation／坎基編曲／坎淋滅順／configation」，「時間反轉（time-reverse）」聽成「Pypiverse／TIEVERSE」，「自相關函數（autocorrelation function）」聽成「autocoration犯學／Auto-Poletician法學／歐多孔維新發展」，「區域性質（region property）」聽成「綠間化合體／余間伐分離／綠間普阿波提」，「投影（projection）」聽成「走影／同一個」，「卷積（convolution）」聽成「康布區／卡布群／concussion」，「相關（correlation）」聽成「collection」，「功率（power）」聽成「泡／號」，「$\tau$」聽成「桃／濤／TOW／TALLA」，「$\tau'$」聽成「偷普案／Top1」，「$\delta(\tau)$」聽成「貼塔桃／data TOW」，「$\Delta_t$」聽成「DataT／data t」，「相位（phase）」聽成「FACE／費子」，「$\phi$」聽成「筷／Fight」，「視窗（window）」聽成「Mindle／Widdle／大谷（$w(\tau)$）」，「時限（time-limited）」聽成「太匿名／太密密」，「補零（填零）」聽成「填寧／天移／貼你雲」，「空集合」聽成「空極核／空積核」，「指數函數（exponential function）」聽成「以普林奇尔／Eucolidium／implant的發尋」。以下正文一律依講義還原為正確術語，不再逐處標註。

> 這一集先補充作業實作中視窗超出訊號邊界時的補零處理，接著系統化整理 **Wigner Distribution Function（WDF）的數學性質與三大優點**，並逐一證明最重要的三項性質（**實數輸出性質**、**區域性質**與**投影性質**）；隨後總結 WDF 的四大缺點（特別證明其**非一對一**特性），最後引出兼顧清晰度、運算速度與抑制交叉項的第一個改進工具——**加窗韋格納分布（Windowed WDF / Pseudo Wigner-Ville Distribution）**並推導其離散實作公式。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 程式實作補充：視窗超出邊界時的補零（Zero-Padding）處理](#1-程式實作補充視窗超出邊界時的補零zero-padding處理)
- [2. WDF 三大優點與數學性質總覽](#2-wdf-三大優點與數學性質總覽)
  - [2.1 WDF 相較於 STFT 的三大優點](#21-wdf-相較於-stft-的三大優點)
  - [2.2 WDF 的數學性質一覽（TFW5.pdf pp. 160–162）](#22-wdf-的數學性質一覽tfw5pdf-pp-160162)
- [3. 核心性質深入推導](#3-核心性質深入推導)
  - [3.1 實數輸出性質（Property (6)）：為何 WDF 必為實數？](#31-實數輸出性質property-6為何-wdf-必為實數)
  - [3.2 區域性質（Property (7)）：為何 WDF 不會滲出訊號邊界？](#32-區域性質property-7為何-wdf-不會滲出訊號邊界)
  - [3.3 投影性質（Property (1)）：利用 Dirac Delta 函數完整證明](#33-投影性質property-1利用-dirac-delta-函數完整證明)
- [4. WDF 的優缺點與限制總結（含「非一對一」證明）](#4-wdf-的優缺點與限制總結含非一對一證明)
  - [4.1 四大缺點與限制](#41-四大缺點與限制)
  - [4.2 為何 WDF 不是一對一運算？](#42-為何-wdf-不是一對一運算)
  - [4.3 WDF 與 STFT 的核心權衡](#43-wdf-與-stft-的核心權衡)
- [5. 加窗韋格納分布（Windowed WDF / Pseudo Wigner-Ville Distribution）](#5-加窗韋格納分布windowed-wdf--pseudo-wigner-ville-distribution)
  - [5.1 動機與定義](#51-動機與定義)
  - [5.2 為何非時限訊號也能畫出 WDF？——離散化推導與有限求和](#52-為何非時限訊號也能畫出-wdf離散化推導與有限求和)
  - [5.3 優點、限制與下集預告](#53-優點限制與下集預告)
- [6. 一頁速查表](#6-一頁速查表)
- [7. 與後續集數的連結](#7-與後續集數的連結)

---

## 0. 這堂課要做什麼

> 註：錄影年份的講義頁碼與現行新版講義有固定偏移——課堂口頭報的 **pp. 140–142** 對應新版 `TFW5.pdf` **pp. 160–162**；**p. 145** 對應 `TFW5.pdf` **p. 167**（新版於 pp. 165–166 新增性質 (16)）；**pp. 128, 130** 對應 `TFW5.pdf` **pp. 147, 151**；**附錄四 p. 119** 對應 `TFW4.pdf` **附錄七 p. 139**；**附錄六 p. 183** 對應 `TFW6.pdf` **附錄九 pp. 206–207**。下表一律標示現行講義頁碼。

| 主題 | 影片 | 講義 |
|---|---|---|
| 作業程式實作：視窗超出邊界時的補零處理 | [▶ 00:00](https://youtu.be/m-eQOuwD0eU?t=0) | 口頭補充（承接 STFT/Gabor 作業實作） |
| WDF 三大優點與數學性質總覽（V-F） | [▶ 02:44](https://youtu.be/m-eQOuwD0eU?t=164) | `TFW5.pdf` pp. 147, 160–162, 167 |
| 實數輸出性質（Property (6)）與共軛對稱證明 | [▶ 08:35](https://youtu.be/m-eQOuwD0eU?t=515) | `TFW5.pdf` pp. 161, 163；`TFW_Write3.pdf` pp. 161, 163；`TFW6.pdf` 附錄九 pp. 206–207 |
| 區域性質（Property (7)）與 STFT 對比 | [▶ 15:30](https://youtu.be/m-eQOuwD0eU?t=930) | `TFW5.pdf` pp. 153–154, 161, 164 |
| 投影性質（Property (1)）完整證明 | [▶ 19:50](https://youtu.be/m-eQOuwD0eU?t=1190) | `TFW5.pdf` pp. 160, 163；`TFW4.pdf` 附錄七 p. 139 |
| WDF 優缺點總結與「非一對一」證明（V-G） | [▶ 25:43](https://youtu.be/m-eQOuwD0eU?t=1543) | `TFW5.pdf` pp. 151, 167；`TFW_Write3.pdf` p. 167 |
| 加窗韋格納分布（Windowed WDF）定義與離散化（V-H） | [▶ 31:34](https://youtu.be/m-eQOuwD0eU?t=1894) | `TFW5.pdf` pp. 147, 151, 168–169；`TFW_Write3.pdf` pp. 168–169 |

---

## 1. 程式實作補充：視窗超出邊界時的補零（Zero-Padding）處理

[▶ 00:00](https://youtu.be/m-eQOuwD0eU?t=0)

【口頭】本節開頭先針對課堂作業（STFT／Gabor transform 程式實作）中常見的邊界索引越界問題做統一說明：

- **情境**：假設輸入連續時間訊號定義在 $t \in \left[0, 30\right]$，取樣後對應離散索引 $n \in \left[0, 600\right]$。計算時頻轉換時，每個時刻 $n$ 的視窗（window）選取範圍以 $n$ 為中心，從 $n - Q$ 到 $n + Q$。
  > ⚠️ 逐字稿缺字：[▶ 00:00](https://youtu.be/m-eQOuwD0eU?t=0) 原字幕誤記「N-Q 到 N-Q 之間」，應為「$n - Q$ 到 $n + Q$ 之間」（見 [▶ 00:38](https://youtu.be/m-eQOuwD0eU?t=38)「從 $n - 20$ 到 $n + 20$ 之間」）。
- **越界情形**：舉例若 $Q = 20$，視窗為 $\left[n - 20,\, n + 20\right]$：
  - 當 $n < 20$（例如 $n = 0$）時，$n - Q < 0$，會超出左邊界；
  - 當 $n > 580$ 時，$n + Q > 600$，會超出右邊界。
- **處理方式（直接補零，zero-padding）**：假設輸入訊號在定義區間以外一律為 $0$，即：
  $$
  x\left(t\right) = 0 \quad \text{for } t < 0 \text{ or } t > 30 \qquad \Longleftrightarrow \qquad x\left[n\right] = 0 \quad \text{for } n < 0 \text{ or } n > 600
  $$
  凡視窗選取超出 $\left[0, 600\right]$ 的索引位置，一律補零處理。
- **實務權衡**（[▶ 01:43](https://youtu.be/m-eQOuwD0eU?t=103)）：補零雖然在靠近邊界（$t \approx 0$ 或 $t \approx 30$，即 $n \approx 0$ 或 $n \approx 600$）處會相較原始完整訊號引入一些邊界誤差，但至少能夠順利算出邊界附近的時頻分析結果。

---

## 2. WDF 三大優點與數學性質總覽

[▶ 02:44](https://youtu.be/m-eQOuwD0eU?t=164)

### 2.1 WDF 相較於 STFT 的三大優點

承接上一節對**韋格納分布（Wigner distribution function, WDF）**的定義與數位實作，老師先整理 WDF 優於**短時傅立葉轉換（short-time Fourier transform, STFT）**的三個核心優點（對應 `TFW5.pdf` p. 167）：

1. **高清晰度（clarity）**（最主要的優點，[▶ 03:18](https://youtu.be/m-eQOuwD0eU?t=198)）：
   - 回顧 `TFW5.pdf` p. 147（舊版 p. 128）的範例 $x\left(t\right) = \cos\left(2\pi t\right)$：
     - 用 **Gabor transform** 分析時，雖然看得出 $f = \pm 1\text{ Hz}$ 附近有能量，但能量擴散成兩條模糊亮帶，無法判斷像 $f = 1.01$ 或 $0.99\text{ Hz}$ 處究竟是真的有能量，還是因解析度不足所造成的擴散。
     - 用 **WDF** 分析時，瞬時頻率精準集中在 $f = \pm 1\text{ Hz}$ 兩條極細的線上，稍微偏離一點點能量即歸零。
2. **適合分析隨機程序（random process）**（[▶ 04:21](https://youtu.be/m-eQOuwD0eU?t=261)）：
   - 因為 WDF 與**功率頻譜密度（power spectral density, PSD）**在公式結構上高度相似——兩者都是對**自相關函數（autocorrelation function）**取傅立葉轉換（後續章節會進一步說明其應用）。
   > ⚠️ 逐字稿缺字：[▶ 04:21](https://youtu.be/m-eQOuwD0eU?t=261) 老師口頭一時口誤將 WDF 說成「我們的 STFT 跟 Power Spectral Density 公式很類似」，由緊接的「同樣都是對 autocorrelation function 做傅立葉轉換，所以我們 WDF 是分析隨機程序非常有效的方法」可知此處所指為 **WDF**。
3. **擁有眾多完美的數學性質（many good mathematical properties）**（[▶ 04:53](https://youtu.be/m-eQOuwD0eU?t=293)）：
   - 這些性質多數是 STFT（包含 rec-STFT 與 Gabor transform）所不具備的。

### 2.2 WDF 的數學性質一覽（`TFW5.pdf` pp. 160–162）

[▶ 04:53](https://youtu.be/m-eQOuwD0eU?t=293) 講義 `TFW5.pdf` pp. 160–162（課堂報舊版 pp. 140–142）共整理了 15 條 WDF 的數學性質。下表依課堂講解重點列出各性質公式與 STFT 對照：

| 編號與性質名稱 | 數學公式 | 課堂重點與 STFT 比較 |
|---|---|---|
| **(1) Projection property**<br>（投影性質／邊際性質） | $\displaystyle \left|x\left(t\right)\right|^2 = \int_{-\infty}^{\infty} W_x\left(t, f\right) df$<br>$\displaystyle \left|X\left(f\right)\right|^2 = \int_{-\infty}^{\infty} W_x\left(t, f\right) dt$ | 沿縱軸（$f$ 軸）積分得時域功率 $\left|x\left(t\right)\right|^2$；沿橫軸（$t$ 軸）積分得頻域功率 $\left|X\left(f\right)\right|^2$。**STFT 沒有**（第 3.3 節證明）。 |
| **(3) Recovery property**<br>（還原性質） | $\displaystyle \int_{-\infty}^{\infty} W_x\!\left(\frac{t}{2}, f\right) e^{j2\pi f t}\,df = x\left(t\right)\cdot x^*\left(0\right)$<br>$\displaystyle \int_{-\infty}^{\infty} W_x\!\left(t, \frac{f}{2}\right) e^{-j2\pi f t}\,dt = X\left(f\right)\cdot X^*\left(0\right)$ | 已知 $x^*\left(0\right)$（或 $X^*\left(0\right)$）時，可由 WDF 還原原始訊號 $x\left(t\right)$（或頻譜 $X\left(f\right)$）。 |
| **(4) Mean condition frequency & time**<br>（平均條件頻率與時間） | 若 $x\left(t\right) = \left|x\left(t\right)\right| e^{j2\pi\phi\left(t\right)}$、$X\left(f\right) = \left|X\left(f\right)\right| e^{j2\pi\Psi\left(f\right)}$，則：<br>$\displaystyle \phi'\left(t\right) = \left|x\left(t\right)\right|^{-2}\!\int_{-\infty}^{\infty} f\,W_x\left(t, f\right) df$<br>$\displaystyle -\Psi'\left(f\right) = \left|X\left(f\right)\right|^{-2}\!\int_{-\infty}^{\infty} t\,W_x\left(t, f\right) dt$ | 課堂簡略帶過：由 WDF 的一階頻率／時間條件平均可直接得到瞬時頻率 $\phi'\left(t\right)$ 與群延遲（group delay）$-\Psi'\left(f\right)$。 |
| **(5) Moment properties**<br>（動差性質） | $\displaystyle \int_{-\infty}^{\infty}\!\int_{-\infty}^{\infty} t^n W_x\left(t, f\right) dt\,df = \int_{-\infty}^{\infty} t^n \left|x\left(t\right)\right|^2 dt$<br>$\displaystyle \int_{-\infty}^{\infty}\!\int_{-\infty}^{\infty} f^n W_x\left(t, f\right) dt\,df = \int_{-\infty}^{\infty} f^n \left|X\left(f\right)\right|^2 df$ | 課堂簡略帶過：二維時頻動差等於時域／頻域的一維能量動差。 |
| **(6) Real output**<br>（實數輸出性質） | $\displaystyle \overline{W_x\left(t, f\right)} = W_x\left(t, f\right)$ | WDF 輸出必為實數。**STFT 沒有**（第 3.1 節證明）。 |
| **(7) Region properties**<br>（區域性質） | 若 $x\left(t\right) = 0\ \left(t > t_2\right) \implies W_x\left(t, f\right) = 0\ \left(t > t_2\right)$<br>若 $x\left(t\right) = 0\ \left(t < t_1\right) \implies W_x\left(t, f\right) = 0\ \left(t < t_1\right)$ | 訊號支撐區間外 WDF 嚴格為 $0$。**STFT 沒有**（第 3.2 節詳述）。 |
| **(8) Multiplication theory**<br>（相乘定理） | 若 $y\left(t\right) = x\left(t\right) h\left(t\right)$，則<br>$\displaystyle W_y\left(t, f\right) = \int_{-\infty}^{\infty} W_x\left(t, \rho\right) W_h\left(t, f - \rho\right) d\rho$ | 時域相乘 $\implies$ WDF 沿縱軸（$f$ 軸）做卷積，完美呼應傅立葉轉換「時域相乘 $\leftrightarrow$ 頻域卷積」。**STFT 沒有**。 |
| **(9) Convolution theory**<br>（卷積定理） | 若 $y\left(t\right) = \int_{-\infty}^{\infty} x\left(t - \tau\right) h\left(\tau\right) d\tau$，則<br>$\displaystyle W_y\left(t, f\right) = \int_{-\infty}^{\infty} W_x\left(\rho, f\right) W_h\left(t - \rho, f\right) d\rho$ | 時域卷積 $\implies$ WDF 沿橫軸（$t$ 軸）做卷積。**STFT 沒有**。 |
| **(10) Correlation theory**<br>（相關定理） | 若 $y\left(t\right) = \int_{-\infty}^{\infty} x\left(t + \tau\right) h^*\left(\tau\right) d\tau$，則<br>$\displaystyle W_y\left(t, f\right) = \int_{-\infty}^{\infty} W_x\left(\rho, f\right) W_h\left(-t + \rho, f\right) d\rho$ | 時域相關 $\implies$ WDF 沿橫軸（$t$ 軸）做相關。**STFT 沒有**。 |
| **(11) Time-shifting property**<br>（時移性質） | 若 $y\left(t\right) = x\left(t - t_0\right)$，則 $W_y\left(t, f\right) = W_x\left(t - t_0, f\right)$ | 時域位移 $\implies$ WDF 沿橫軸位移。（**STFT 亦有**） |
| **(12) Modulation property**<br>（調變性質） | 若 $y\left(t\right) = e^{j2\pi f_0 t} x\left(t\right)$，則 $W_y\left(t, f\right) = W_x\left(t, f - f_0\right)$ | 時域調變 $\implies$ WDF 沿縱軸位移。（**STFT 亦有**） |

> ⚠️ 逐字稿缺字：[▶ 05:25](https://youtu.be/m-eQOuwD0eU?t=325) 原字幕記「沿著 $t$ 軸做積分就是 time domain 的 power，沿著橫軸做積分就是 time domain 的 power」，此處為字幕聽錯／口誤；對照前一句 [▶ 04:53](https://youtu.be/m-eQOuwD0eU?t=293) 與講義 `TFW5.pdf` p. 160，正確為**沿縱軸（$f$ 軸）積分得時域功率 $\left|x\left(t\right)\right|^2$**、**沿橫軸（$t$ 軸）積分得頻域功率 $\left|X\left(f\right)\right|^2$**。

> 【講義補充】講義 `TFW5.pdf` pp. 160, 162, 165–166 另列出 (2) 能量守恆性質（Energy preservation property：$\iint W_x\left(t, f\right) dt\,df = \int \left|x\left(t\right)\right|^2 dt = \int \left|X\left(f\right)\right|^2 df$）、(13) 常數倍性質（$y = cx \implies W_y = \left|c\right|^2 W_x$）、(14) 共軛性質（$y = x^* \implies W_y\left(t, f\right) = W_x\left(t, -f\right)$）、(15) 縮放性質（$y\left(t\right) = x\left(ct\right) \implies W_y\left(t, f\right) = \frac{1}{\left|c\right|} W_x\!\left(ct, \frac{f}{c}\right)$），以及額外性質 (16) WDF 與頻譜圖（spectrogram）之二維卷積關係 $\left|X\left(t, f\right)\right|^2 = W_x\left(t, f\right) * W_w\left(t, f\right)$，本集課堂未展開講解。

---

## 3. 核心性質深入推導

在 15 條性質中，老師挑選三個最具代表性、且為 STFT 所缺乏的性質深入講解與證明：**實數輸出性質 (6)**、**區域性質 (7)** 與**投影性質 (1)**。

### 3.1 實數輸出性質（Property (6)）：為何 WDF 必為實數？

[▶ 08:35](https://youtu.be/m-eQOuwD0eU?t=515) 對應講義 `TFW5.pdf` pp. 161, 163、筆跡檔 `TFW_Write3.pdf` pp. 161, 163 與 `TFW6.pdf` 附錄九 pp. 206–207（課堂報舊版附錄六 p. 183）。

- **對比**：STFT 是將訊號乘上視窗後做傅立葉轉換，輸出一般為**複數（complex）**；反觀 WDF 不論輸入訊號 $x\left(t\right)$ 是實數或任意複雜的複數訊號，其輸出**必定是實數（real）**：
  $$
  \overline{W_x\left(t, f\right)} = W_x\left(t, f\right)
  $$

#### 前置複習：傅立葉轉換的共軛對稱性質

【課堂討論】[▶ 09:05](https://youtu.be/m-eQOuwD0eU?t=545) 老師提問：根據《信號與系統》或《數位信號處理》，一個訊號在時域滿足什麼條件，它的傅立葉轉換輸出就保證是實數？（或是反過來，實數訊號的傅立葉轉換滿足什麼性質？）

查閱講義 `TFW6.pdf` 附錄九 pp. 206–207（舊版附錄六 p. 183）中傅立葉轉換的兩條對偶性質：
- **性質 (8)（Real input）**：若 $s\left(t\right)$ 為實數，則其傅立葉轉換滿足 $S\left(f\right) = S^*\left(-f\right)$。
- **性質 (7)（Real output）**：因為傅立葉轉換具有對稱性，反過來說，若訊號滿足**時間反轉（time-reverse）後取複共軛（conjugation）等於自己**：
  $$
  s\left(t\right) = s^*\left(-t\right)
  $$
  則其傅立葉轉換 $S\left(f\right)$ 必定是**實數**！

#### 課堂證明（利用傅立葉轉換實數輸出性質）

[▶ 12:04](https://youtu.be/m-eQOuwD0eU?t=724) 觀察 WDF 的定義：

$$
W_x\left(t, f\right) = \int_{-\infty}^{\infty} \underbrace{x\!\left(t + \frac{\tau}{2}\right) x^*\!\left(t - \frac{\tau}{2}\right)}_{C_x\left(t, \tau\right)} e^{-j2\pi \tau f}\,d\tau
$$

WDF 本質上是固定時間 $t$，對**訊號自相關函數** $C_x\left(t, \tau\right) = x\!\left(t + \dfrac{\tau}{2}\right) x^*\!\left(t - \dfrac{\tau}{2}\right)$ 沿著變數 $\tau$ 做傅立葉轉換（因此此處的積分自變數是 $\tau$ 而非 $t$）。

[▶ 13:09](https://youtu.be/m-eQOuwD0eU?t=789) 對 $C_x\left(t, \tau\right)$ 沿 $\tau$ 做時間反轉（$\tau \to -\tau$）再取複共軛：

$$
\begin{aligned}
C_x^*\left(t, -\tau\right)
&= \left[x\!\left(t + \frac{-\tau}{2}\right) x^*\!\left(t - \frac{-\tau}{2}\right)\right]^* \\
&= \left[x\!\left(t - \frac{\tau}{2}\right) x^*\!\left(t + \frac{\tau}{2}\right)\right]^* \\
&= x^*\!\left(t - \frac{\tau}{2}\right) \cdot \left(x^*\!\left(t + \frac{\tau}{2}\right)\right)^* \\
&= x^*\!\left(t - \frac{\tau}{2}\right) x\!\left(t + \frac{\tau}{2}\right) \\
&= C_x\left(t, \tau\right)
\end{aligned}
$$

- 第一項 $x\!\left(t - \frac{\tau}{2}\right)$ 取共軛後變成原來的第二項 $x^*\!\left(t - \frac{\tau}{2}\right)$；
- 第二項的 $-\frac{\tau}{2}$ 反轉成 $+\frac{\tau}{2}$，雙重共軛抵消後變成原來的第一項 $x\!\left(t + \frac{\tau}{2}\right)$。

因此 $C_x\left(t, \tau\right)$ 恆滿足 $C_x\left(t, \tau\right) = C_x^*\left(t, -\tau\right)$，由傅立葉轉換的 Real output 性質即得證：$W_x\left(t, f\right)$ **必定為實數**！

> 【講義補充】筆跡檔 `TFW_Write3.pdf` p. 163 亦提供直接對定義積分取共軛並做變數變換 $\tau_1 = -\tau$（$d\tau = -d\tau_1$）的等價證明：
> $$
> \begin{aligned}
> \overline{W_x\left(t, f\right)}
> &= \int_{-\infty}^{\infty} \overline{x\!\left(t + \frac{\tau}{2}\right) x^*\!\left(t - \frac{\tau}{2}\right) e^{-j2\pi f\tau}}\,d\tau \\
> &= \int_{-\infty}^{\infty} x^*\!\left(t + \frac{\tau}{2}\right) x\!\left(t - \frac{\tau}{2}\right) e^{j2\pi f\tau}\,d\tau \\
> &\stackrel{\tau_1 = -\tau}{=} -\int_{\infty}^{-\infty} x^*\!\left(t - \frac{\tau_1}{2}\right) x\!\left(t + \frac{\tau_1}{2}\right) e^{-j2\pi f\tau_1}\,d\tau_1 \\
> &= \int_{-\infty}^{\infty} x\!\left(t + \frac{\tau_1}{2}\right) x^*\!\left(t - \frac{\tau_1}{2}\right) e^{-j2\pi f\tau_1}\,d\tau_1 = W_x\left(t, f\right).
> \end{aligned}
> $$

#### 實數輸出的優點

[▶ 14:42](https://youtu.be/m-eQOuwD0eU?t=882) 因為虛部恆為 $0$，儲存 WDF 時頻分析結果時**只需記錄實部**，資料量減半；反觀 STFT 的輸出同時有實部與虛部，若要完整記錄結果就必須兩者皆存。（註：實數輸出同時也帶來「非一對一」的缺點，見第 4.2 節。）

---

### 3.2 區域性質（Property (7)）：為何 WDF 不會滲出訊號邊界？

[▶ 15:30](https://youtu.be/m-eQOuwD0eU?t=930) 對應講義 `TFW5.pdf` pp. 153–154, 161, 164。

**性質敘述**：若訊號 $x\left(t\right)$ 的非零範圍落在 $\left[t_1, t_2\right]$ 之間（亦即在 $t < t_1$ 與 $t > t_2$ 處 $x\left(t\right) = 0$），則其 WDF 保證在相同的範圍外也嚴格為 $0$：

$$
x\left(t\right) = 0 \text{ for } t < t_1 \text{ or } t > t_2 \quad \Longrightarrow \quad W_x\left(t, f\right) = 0 \text{ for } t < t_1 \text{ or } t > t_2
$$

例如在作業中訊號範圍為 $t \in \left[0, 30\right]$，則 WDF 在 $t < 0$ 與 $t > 30$ 處必定全為 $0$。

#### 課堂解釋（從離散實作的求和範圍來看）

[▶ 16:17](https://youtu.be/m-eQOuwD0eU?t=977) 回顧前幾集 WDF 的數位實作（`TFW5.pdf` pp. 153–154）：設訊號取樣後的非零索引為 $n \in \left[n_1, n_2\right]$，則離散 WDF 的求和指標 $p$ 落在 $\left[-Q, Q\right]$，其中：

$$
Q = \min\left(n_2 - n,\, n - n_1\right)
$$

- 當 $n > n_2$ 時，$n_2 - n < 0 \implies Q < 0$；
- 當 $n < n_1$ 時，$n - n_1 < 0 \implies Q < 0$。

只要 $n$ 落在 $\left[n_1, n_2\right]$ 以外，$Q < 0$ 使得區間 $\left[-Q, Q\right]$ 成為**空集合（empty set）**，沒有任何整數 $p$ 能滿足條件，故輸出 $W_x\left(n\Delta_t, m\Delta_f\right) = 0$。

> 【講義補充】講義 `TFW5.pdf` p. 164 給出連續時間證明：若 $x\left(t\right) = 0$ for $t < t_0$，則 $x\!\left(t + \frac{\tau}{2}\right)$ 僅在 $t + \frac{\tau}{2} \ge t_0 \iff \tau \ge -2\left(t - t_0\right)$ 處可能非零，而 $x^*\!\left(t - \frac{\tau}{2}\right)$ 僅在 $t - \frac{\tau}{2} \ge t_0 \iff \tau \le 2\left(t - t_0\right)$ 處可能非零。當 $t < t_0$（即 $t - t_0 < 0$）時，$-2\left(t - t_0\right) > 0 > 2\left(t - t_0\right)$，兩項的非零區間完全不重疊，故對所有 $\tau$ 皆有 $x\!\left(t + \frac{\tau}{2}\right) x^*\!\left(t - \frac{\tau}{2}\right) = 0$，積分必為 $0$。（註：`TFW5.pdf` p. 164 原文誤將 $2\left(t - t_0\right)$ 印成 $\left(t - t_0\right)/2$，此處已依正確代數修正，不影響不重疊之結論。）

#### 與 STFT 的對比

[▶ 17:50](https://youtu.be/m-eQOuwD0eU?t=1070) 即使是同樣只定義在 $\left[0, 30\right]$ 的訊號，**STFT 在 $t < 0$ 或 $t > 30$ 處仍然可能不為 $0$**：

- 假設 STFT 的視窗半寬為 $B$（視窗區間為 $\left[t - B,\, t + B\right]$），例如取 $B = 1$。
- 當 $t = -0.5$ 時，視窗涵蓋 $\left[-1.5,\, +0.5\right]$，其中 $\left[0,\, 0.5\right]$ 這一段仍與原訊號 $\left[0, 30\right]$ 發生**重疊（overlap）**，因此 $X\left(-0.5, f\right)$ 仍會有非零值！
  > ⚠️ 逐字稿缺字：[▶ 18:20](https://youtu.be/m-eQOuwD0eU?t=1100) 原字幕誤記「就是從 $-1.5$ 到 $-0.5$」，應為「$-1.5$ 到 $+0.5$」（緊接著老師明確說明「其中 $0$ 到 $0.5$ 的地方會跟原本訊號有值的範圍互相 overlap」）。
- STFT 必須等到整個視窗都脫離訊號範圍——也就是 $t + B < t_1$（視窗右緣小於左邊界）或 $t - B > t_2$（視窗左緣大於右邊界）——才能保證輸出為 $0$。

由此可見，單就數學性質的完美程度而言，WDF 明顯勝過 STFT。

---

### 3.3 投影性質（Property (1)）：利用 Dirac Delta 函數完整證明

[▶ 19:50](https://youtu.be/m-eQOuwD0eU?t=1190) 對應講義 `TFW5.pdf` pp. 160, 163 與 `TFW4.pdf` 附錄七 p. 139（課堂報舊版附錄四 p. 119）。

**待證目標**（沿縱軸 $f$ 積分得到時域瞬時功率）：

$$
\int_{-\infty}^{\infty} W_x\left(t, f\right) df = \left|x\left(t\right)\right|^2
$$

#### 逐步推導

1. **代入 WDF 定義**：
   $$
   \int_{-\infty}^{\infty} W_x\left(t, f\right) df
   = \int_{-\infty}^{\infty} \left[\int_{-\infty}^{\infty} x\!\left(t + \frac{\tau}{2}\right) x^*\!\left(t - \frac{\tau}{2}\right) e^{-j2\pi \tau f}\,d\tau\right] df
   $$
2. **調換積分順序**（先對 $f$ 積分，再對 $\tau$ 積分，將與 $f$ 無關的項提出內層積分）：
   $$
   = \int_{-\infty}^{\infty} x\!\left(t + \frac{\tau}{2}\right) x^*\!\left(t - \frac{\tau}{2}\right) \left(\int_{-\infty}^{\infty} e^{-j2\pi \tau f}\,df\right) d\tau
   $$
3. **計算內層複指數積分**：
   - 【課堂討論】[▶ 21:50](https://youtu.be/m-eQOuwD0eU?t=1310) 老師問同學 $\displaystyle \int_{-\infty}^{\infty} e^{-j2\pi \tau f}\,df$ 等於什麼？同學正確答出：$\delta\left(\tau\right)$！
   - 依講義 `TFW4.pdf` 附錄七 p. 139（舊版 p. 119）公式 (1)：
     $$
     \int_{-\infty}^{\infty} e^{-j2\pi t f}\,dt = \delta\left(f\right)
     $$
     口訣：對某變數做 $e^{-j2\pi (\text{積分變數})(\text{剩餘變數})}$ 的全實數積分，結果就是「$-j2\pi$ 與積分變數後面所接的那個東西」的 Dirac delta function。此處積分變數是 $f$，後面所接的是 $\tau$，因此：
     $$
     \int_{-\infty}^{\infty} e^{-j2\pi \tau f}\,df = \delta\left(\tau\right)
     $$
   代回原式得：
   $$
   \int_{-\infty}^{\infty} W_x\left(t, f\right) df = \int_{-\infty}^{\infty} x\!\left(t + \frac{\tau}{2}\right) x^*\!\left(t - \frac{\tau}{2}\right) \delta\left(\tau\right) d\tau
   $$
4. **套用篩選性質（sifting property I）**（[▶ 24:08](https://youtu.be/m-eQOuwD0eU?t=1448)，`TFW4.pdf` p. 139 公式 (4)）：
   $$
   \int_{-\infty}^{\infty} \delta\left(\tau - \tau_0\right) y\left(\tau\right) d\tau = y\left(\tau_0\right)
   $$
   因為 $\delta\left(\tau\right)$ 只在 $\tau = 0$ 處有值、其餘皆為 $0$，積分時只需將 $\tau = 0$ 代入被積函數即可：
   $$
   \int_{-\infty}^{\infty} x\!\left(t + \frac{\tau}{2}\right) x^*\!\left(t - \frac{\tau}{2}\right) \delta\left(\tau\right) d\tau
   = x\!\left(t + 0\right) x^*\!\left(t - 0\right)
   = x\left(t\right) x^*\left(t\right)
   = \left|x\left(t\right)\right|^2 \qquad \blacksquare
   $$

【口頭】[▶ 25:11](https://youtu.be/m-eQOuwD0eU?t=1511) 老師提醒：若將來做研究不滿足於只寫程式、想要深入數學理論，務必熟練 Dirac delta function 與複指數的這組積分公式（本次作業第二題也會用到 `TFW4.pdf` p. 139 的公式）。

> 【講義補充】頻域投影性質 $\displaystyle \int_{-\infty}^{\infty} W_x\left(t, f\right) dt = \left|X\left(f\right)\right|^2$ 可由 WDF 的頻域定義 $W_x\left(t, f\right) = \int_{-\infty}^{\infty} X\!\left(f + \frac{\eta}{2}\right) X^*\!\left(f - \frac{\eta}{2}\right) e^{j2\pi \eta t}\,d\eta$ 以完全相同的步驟證明。

---

## 4. WDF 的優缺點與限制總結（含「非一對一」證明）

[▶ 25:43](https://youtu.be/m-eQOuwD0eU?t=1543) 對應講義 `TFW5.pdf` p. 167（課堂報舊版 p. 145）與筆跡檔 `TFW_Write3.pdf` p. 167。

### 4.1 四大缺點與限制

複習完 WDF 的三大優點（高清晰度、適合分析隨機程序、擁有眾多完美數學性質）後，老師整理其四大缺點與限制：

1. **交叉項問題（cross-term problem）**（[▶ 26:13](https://youtu.be/m-eQOuwD0eU?t=1573)，最明顯的缺點）：
   - 由於 WDF 是非線性（二次型）分布，當訊號包含兩個以上成分時，成分之間的中間區域必然產生虛假的交叉項。
2. **不適合相位為三次以上多項式的複指數訊號**（`not suitable for` $\exp\!\left(jt^n\right),\, n \ne 0, 1, 2$，[▶ 26:45](https://youtu.be/m-eQOuwD0eU?t=1605)）：
   - 即使訊號**只有單一成分**，只要相位多項式次數達三次以上，仍會產生嚴重的自交叉項（inner cross-term）。
   - 以 `TFW5.pdf` p. 151（舊版 p. 130）的三次相位訊號 $x\left(t\right) = \exp\!\left(\frac{j}{2}\left(t - 5\right)^3 - j6\pi t\right)$ 為例：其相位是三次式，微分後的瞬時頻率是二次式（一條**拋物線**）。幾何上，一條拋物線可視為許多小段直線的組合，這些不同時刻的直線段彼此交互作用，便在拋物線的內部產生密密麻麻的交叉項波紋。
3. **運算時間較長（more time for computation）**（[▶ 27:48](https://youtu.be/m-eQOuwD0eU?t=1668)）：
   - 雖然複雜度公式看起來形式相近，但實務上（尤其針對時間長度很長的訊號）因為缺少窄視窗限制求和長度，WDF 的實際運算量比 rec-STFT 與 Gabor transform 來得大。
4. **不是一對一運算（not one-to-one）**（[▶ 28:18](https://youtu.be/m-eQOuwD0eU?t=1698)）：
   - 這正是「輸出必為實數」的一體兩面——實數輸出雖省了一半資料量，代價卻是丟失了全域常數相位資訊，使不同訊號對應到完全相同的 WDF。

### 4.2 為何 WDF 不是一對一運算？

[▶ 28:54](https://youtu.be/m-eQOuwD0eU?t=1734) 對應筆跡檔 `TFW_Write3.pdf` p. 167。

比較訊號 $x\left(t\right)$ 與乘上任意常數相位因子（constant phase）的新訊號 $y\left(t\right) = e^{j\phi} x\left(t\right)$（其中 $\phi \in \mathbb{R}$ 為常數）。計算 $y\left(t\right)$ 的自相關函數：

$$
\begin{aligned}
y\!\left(t + \frac{\tau}{2}\right) y^*\!\left(t - \frac{\tau}{2}\right)
&= \left[e^{j\phi}\, x\!\left(t + \frac{\tau}{2}\right)\right] \left[e^{j\phi}\, x\!\left(t - \frac{\tau}{2}\right)\right]^* \\
&= e^{j\phi}\, e^{-j\phi}\, x\!\left(t + \frac{\tau}{2}\right) x^*\!\left(t - \frac{\tau}{2}\right) \\
&= x\!\left(t + \frac{\tau}{2}\right) x^*\!\left(t - \frac{\tau}{2}\right)
\end{aligned}
$$

因為 $e^{j\phi}$ 與其共軛 $e^{-j\phi}$ 恰好相消（$e^{j\phi} e^{-j\phi} = 1$），所以兩者代入 WDF 定義後結果完全相同：

$$
W_{e^{j\phi} x}\left(t, f\right) = W_x\left(t, f\right)
$$

兩個具體特例（[▶ 29:58](https://youtu.be/m-eQOuwD0eU?t=1798)）：
- $\phi = \dfrac{\pi}{2}$（$90^\circ$）：$x\left(t\right)$ 與 $j x\left(t\right)$ 的 WDF 完全相同；
- $\phi = \pi$（$180^\circ$）：$x\left(t\right)$ 與 $-x\left(t\right)$（整個訊號變號）的 WDF 完全相同（因為 $\left(-1\right)\left(-1\right) = 1$）。

只要兩個訊號僅差一個常數相位因子 $e^{j\phi}$，它們的 WDF 就無法區分，故 WDF 不是一對一的映射（這也是為什麼還原性質 (3) 必須額外已知 $x^*\left(0\right)$ 才能還原相位）。

### 4.3 WDF 與 STFT 的核心權衡

[▶ 31:34](https://youtu.be/m-eQOuwD0eU?t=1894) 綜合所有優缺點，影響層面最關鍵的一對互補關係是：

| 方法 | 最主要的優點 | 最主要的缺點 |
|---|---|---|
| **STFT（含 Gabor transform）** | **沒有交叉項（cross-term）問題** | **清晰度不足（較模糊）** |
| **WDF** | **清晰度極高** | **有交叉項（cross-term）問題** |

---

## 5. 加窗韋格納分布（Windowed WDF / Pseudo Wigner-Ville Distribution）

[▶ 31:34](https://youtu.be/m-eQOuwD0eU?t=1894) 對應講義 `TFW5.pdf` pp. 168–169 與筆跡檔 `TFW_Write3.pdf` pp. 168–169。

### 5.1 動機與定義

既然 STFT 與 WDF 的優缺點剛好互補，近五、六十年來時頻分析領域學者一直在追尋的核心問題便是：

> 是否存在一種時頻分析方法，能**同時擁有接近 WDF 的清晰度**，又**能避免 cross-term 問題**？

接下來幾節課將依序介紹數種方法來達成這個目標，第一個便是**加窗韋格納分布（Windowed WDF）**，文獻上亦稱為**偽韋格納分布（pseudo Wigner-Ville distribution）**。

[▶ 32:39](https://youtu.be/m-eQOuwD0eU?t=1959) **定義**：在原始 WDF 的被積函數前，額外乘上一個**實數且時間有限（real and time-limited）**的視窗／遮罩函數（window / mask function）$w\left(\tau\right)$：

$$
W_x\left(t, f\right) = \int_{-\infty}^{\infty} w\left(\tau\right)\, x\!\left(t + \frac{\tau}{2}\right) x^*\!\left(t - \frac{\tau}{2}\right) e^{-j2\pi \tau f}\,d\tau
$$

其中 $w\left(\tau\right)$ 與 STFT 的視窗類似，假設為實數且在 $\left[-B, B\right]$ 以外為 $0$（即 $w\left(\tau\right) = 0$ for $\left|\tau\right| > B$）。

### 5.2 為何非時限訊號也能畫出 WDF？——離散化推導與有限求和

[▶ 33:44](https://youtu.be/m-eQOuwD0eU?t=2024) 加上視窗 $w\left(\tau\right)$ 立刻解決了一個先前留下的疑問：

- 前幾集講 WDF 數位實作時曾指出，若輸入訊號 $x\left(t\right)$ **不是時限訊號（time-limited）**，積分範圍從 $-\infty$ 到 $+\infty$ 就無法直接轉為有限點數的離散求和。
- 但先前展示的兩個例子：
  - `TFW5.pdf` p. 147（舊版 p. 128）：$x\left(t\right) = \cos\left(2\pi t\right)$，在 $t \in \left(-\infty, \infty\right)$ 皆持續振盪；
  - `TFW5.pdf` p. 151（舊版 p. 130）：$x\left(t\right) = \exp\!\left(\frac{j}{2}\left(t - 5\right)^3 - j6\pi t\right)$，對所有 $t$ 振幅恆為 $\left|x\left(t\right)\right| = 1$；
  兩者都不是 time-limited 訊號，為什麼講義卻能畫出它們的 WDF？
- **解答**（[▶ 34:53](https://youtu.be/m-eQOuwD0eU?t=2093)）：講義上這兩張模擬圖，實際上都是使用**加窗韋格納分布（Windowed WDF）**計算出來的！

#### 離散化推導（`TFW5.pdf` p. 169）

[▶ 35:26](https://youtu.be/m-eQOuwD0eU?t=2126) 推導 Windowed WDF 的離散實作公式：

1. **變數變換**：令 $\tau' = \dfrac{\tau}{2}$，則 $\tau = 2\tau'$、$d\tau = 2\,d\tau'$，代入定義式：
   $$
   W_x\left(t, f\right) = 2\int_{-\infty}^{\infty} w\left(2\tau'\right)\, x\left(t + \tau'\right) x^*\left(t - \tau'\right) e^{-j4\pi \tau' f}\,d\tau'
   $$
2. **離散取樣**：令 $t = n\Delta_t$、$f = m\Delta_f$、$\tau' = p\Delta_t$、$d\tau' \to \Delta_t$：
   $$
   W_x\left(n\Delta_t, m\Delta_f\right) = 2\sum_{p=-\infty}^{\infty} w\left(2p\Delta_t\right)\, x\!\left(\left(n + p\right)\Delta_t\right) x^*\!\left(\left(n - p\right)\Delta_t\right) e^{-j4\pi mp\Delta_t\Delta_f}\,\Delta_t
   $$
3. **套用視窗時限條件**（[▶ 36:58](https://youtu.be/m-eQOuwD0eU?t=2218)）：假設 $w\left(\tau\right) = 0$ for $\left|\tau\right| > B$。此處 $w$ 的引數為 $2p\Delta_t$，因此：
   $$
   \left|2p\Delta_t\right| > B \quad \Longleftrightarrow \quad \left|p\right| > \frac{B}{2\Delta_t} \quad \Longrightarrow \quad w\left(2p\Delta_t\right) = 0
   $$
   定義求和半寬：
   $$
   Q = \frac{B}{2\Delta_t}
   $$
   （程式實作時取整數上限；講義記作 $Q = \dfrac{B}{2\Delta_t}$。）如此一來，$p < -Q$ 或 $p > Q$ 的項皆為 $0$，原本的無窮求和立刻簡化為**有限求和**：
   $$
   W_x\left(n\Delta_t, m\Delta_f\right) = 2\sum_{p=-Q}^{Q} w\left(2p\Delta_t\right)\, x\!\left(\left(n + p\right)\Delta_t\right) x^*\!\left(\left(n - p\right)\Delta_t\right) e^{-j4\pi mp\Delta_t\Delta_f}\,\Delta_t
   $$

於是即使 $x\left(t\right)$ 的時間長度為無限長（例如 $\cos\left(2\pi t\right)$ 或常振幅複指數訊號），只要選取適當的有限寬視窗 $w\left(\tau\right)$，就能順利實作並大幅縮短運算時間。

### 5.3 優點、限制與下集預告

[▶ 38:09](https://youtu.be/m-eQOuwD0eU?t=2289) 對應 `TFW5.pdf` pp. 168–169、`TFW_Write3.pdf` p. 168：

- **兩大優點**：
  1. **大幅減少運算時間**（並使非時限訊號得以數位實作）；
  2. **或許（may）能減少交叉項問題**。
- **為什麼講義特別用紅字強調「may」？**（[▶ 38:39](https://youtu.be/m-eQOuwD0eU?t=2319)）
  - 因為 Windowed WDF 只能**在某些情形下**避免 cross-term，而非在所有情形下都能消除！
  - 最直接的反例就是剛才提到的 `TFW5.pdf` p. 147（$\cos\left(2\pi t\right)$）與 p. 151（三次相位複指數）：這兩張圖本身就已經是用 Windowed WDF 算出來的，卻依然明顯存在交叉項。

> 【講義補充】筆跡檔 `TFW_Write3.pdf` p. 168 與 `TFW5.pdf` p. 169 註記亦點出 Windowed WDF 的兩大缺點：(1) 一般情形下交叉項仍會出現（In usual the cross terms still appear）；(2) 乘上遮罩 $w\left(\tau\right)$ 之後，原本 WDF 擁有的許多完美數學性質將會消失。

（[▶ 39:09](https://youtu.be/m-eQOuwD0eU?t=2349) 老師預告下節課將深入分析：究竟在什麼情形下 Windowed WDF 可以避免 cross-term、在什麼情形下 cross-term 依然存在？隨後下課休息十分鐘，本集結束。）

---

## 6. 一頁速查表

### WDF 核心性質與證明關鍵一步（`TFW5.pdf` pp. 160–164）

| 性質 | 公式 | 推導／直覺的關鍵一步 | STFT 是否有？ |
|---|---|---|---|
| **(1) 投影性質** | $\displaystyle \int_{-\infty}^{\infty} W_x\left(t, f\right) df = \left|x\left(t\right)\right|^2$<br>$\displaystyle \int_{-\infty}^{\infty} W_x\left(t, f\right) dt = \left|X\left(f\right)\right|^2$ | 調換積分順序 $\to$ $\displaystyle \int e^{-j2\pi\tau f}\,df = \delta\left(\tau\right)$ $\to$ sifting property 代入 $\tau = 0$ 得 $x\left(t\right) x^*\left(t\right)$ | 否 |
| **(6) 實數輸出** | $\overline{W_x\left(t, f\right)} = W_x\left(t, f\right)$ | 自相關函數 $C_x\left(t, \tau\right) = x\!\left(t+\frac{\tau}{2}\right) x^*\!\left(t-\frac{\tau}{2}\right)$ 滿足共軛對稱 $C_x^*\left(t, -\tau\right) = C_x\left(t, \tau\right)$ $\implies$ FT 必為實數（優點：省一半空間；缺點：非一對一） | 否 |
| **(7) 區域性質** | $x\left(t\right) = 0\ \left(t \notin \left[t_1, t_2\right]\right) \implies W_x\left(t, f\right) = 0\ \left(t \notin \left[t_1, t_2\right]\right)$ | 離散求和範圍 $p \in \left[-Q, Q\right]$，$Q = \min\left(n_2 - n, n - n_1\right)$；界外 $Q < 0$ 成空集合（對比 STFT 須至 $t+B < t_1$ 或 $t-B > t_2$ 才歸零） | 否 |
| **(8) 相乘定理** | $y = xh \implies W_y = W_x *_f W_h$ | 時域相乘 $\implies$ WDF 沿 $f$ 軸（縱軸）卷積 | 否 |
| **(9) 卷積定理** | $y = x * h \implies W_y = W_x *_t W_h$ | 時域卷積 $\implies$ WDF 沿 $t$ 軸（橫軸）卷積 | 否 |
| **(11)–(12) 時移／調變** | $x\left(t - t_0\right) \to W_x\left(t - t_0, f\right)$<br>$e^{j2\pi f_0 t} x\left(t\right) \to W_x\left(t, f - f_0\right)$ | 時域平移對應橫軸位移、調變對應縱軸位移 | 是 |

### WDF 優缺點與 Windowed WDF 速查（`TFW5.pdf` pp. 167–169）

| 項目 | 內容／公式 | 關鍵一步／備註 |
|---|---|---|
| **WDF 三大優點** | (1) 高清晰度、(2) 適合隨機程序、(3) 眾多完美數學性質 | 清晰度顯著優於 STFT；與 PSD 同為自相關函數之 FT |
| **WDF 四大缺點** | (1) Cross-term、(2) 不適 $\exp\left(jt^n\right)\ \left(n \ne 0, 1, 2\right)$、(3) 運算較耗時、(4) 非一對一 | $y = e^{j\phi} x \implies \left(e^{j\phi}\right)\left(e^{-j\phi}\right) = 1 \implies W_y = W_x$（如 $x, jx, -x$ 同 WDF） |
| **Windowed WDF（連續）** | $\displaystyle W_x\left(t, f\right) = \int_{-\infty}^{\infty} w\left(\tau\right) x\!\left(t + \frac{\tau}{2}\right) x^*\!\left(t - \frac{\tau}{2}\right) e^{-j2\pi \tau f}\,d\tau$ | 又稱 pseudo Wigner-Ville distribution；$w\left(\tau\right)$ 為實數且時限（$\left|\tau\right| > B$ 時為 $0$） |
| **Windowed WDF（離散）** | $\displaystyle W_x\left(n\Delta_t, m\Delta_f\right) = 2\sum_{p=-Q}^{Q} w\left(2p\Delta_t\right) x\!\left(\left(n+p\right)\Delta_t\right) x^*\!\left(\left(n-p\right)\Delta_t\right) e^{-j4\pi mp\Delta_t\Delta_f}\,\Delta_t$ | $\tau' = \tau/2 = p\Delta_t$，由 $\left|2p\Delta_t\right| \le B$ 得 $Q = \dfrac{B}{2\Delta_t}$；大幅加速且可處理非時限訊號，但**僅可能（may）**減少 cross-term |
| **作業邊界補零** | 視窗 $\left[n - Q,\, n + Q\right]$ 超出 $\left[0, N\right]$ 時令界外 $x\left[k\right] = 0$ | 雖有輕微邊界誤差，但可計算靠近邊界的時頻結果 |

### 本集必備附錄工具公式

- **傅立葉轉換實數輸出**（`TFW6.pdf` 附錄九 p. 206）：$s\left(t\right) = s^*\left(-t\right) \implies S\left(f\right) \in \mathbb{R}$。
- **Dirac Delta 積分與篩選性質**（`TFW4.pdf` 附錄七 p. 139）：
  $$
  \int_{-\infty}^{\infty} e^{-j2\pi t f}\,dt = \delta\left(f\right), \qquad \int_{-\infty}^{\infty} \delta\left(t - t_0\right) y\left(t\right) dt = y\left(t_0\right)
  $$

---

## 7. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| Windowed WDF 的「may reduce cross-term」伏筆 | 緊接下一集（第 15 集，`TFW5.pdf` pp. 170–174）以雙脈衝 $x\left(t\right) = \delta\left(t - t_1\right) + \delta\left(t - t_2\right)$ 精確推導視窗半寬 $B < t_2 - t_1$ 何時能（或不能）消去交叉項 |
| 兼顧高清晰度與無交叉項的理想時頻分布 | Ch. VI（`TFW6.pdf`）Cohen's Class、Gabor-Wigner Transform 與各類改良型時頻分布 |
| WDF 與 PSD 結構相似、適合分析隨機程序 | Ch. X（`TFW10.pdf`）時頻分析應用於非平穩隨機程序分析 |
| 傅立葉轉換共軛對稱性質（`TFW6.pdf` 附錄九） | Ch. VI（`TFW6.pdf` p. 205）實數輸入訊號之 Gabor-Wigner Transform 減半加速技巧與後續理論推導 |

---

## 附：本集一句話總結

> **WDF 雖擁有遠勝 STFT 的高清晰度與完美數學性質（實數輸出、嚴格區域性質、投影與相乘／卷積定理），卻受限於交叉項、耗時與非一對一等缺陷；透過引入時限實視窗 $w\left(\tau\right)$ 構成加窗韋格納分布（Windowed WDF），不僅讓非時限訊號得以有限求和實作並大幅加速，也開啟了抑制交叉項的第一條道路。**

---

*筆記依據丁建均教授「時頻分析與小波轉換」10/18-2 錄影逐字稿（whisper large-v3-turbo，39:43）與講義 `TFW5.pdf`、`TFW_Write3.pdf`、`TFW4.pdf`、`TFW6.pdf` 整理。*
