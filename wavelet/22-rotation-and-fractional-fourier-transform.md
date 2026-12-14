---
course: 時頻分析與小波轉換（臺大電機系，丁建均）
episode: 22
lecture: 11/1-3（第八週第三節）
date: 11/1
video: https://youtu.be/GEC030H0U6c
notes: 講義 `TFW8.pdf`（VIII. Motions on the Time-Frequency Distribution）pp. 237, 244–263（筆跡檔 `TFW_Write4.pdf` pp. 244–263）
---

# 第 22 集 · 11/1-3：時頻分布旋轉與分數傅立葉轉換（FRFT） [▶ 影片](https://youtu.be/GEC030H0U6c)

← 上一集：[21](21-tf-plane-motions-shifting-scaling-shearing.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[23](23-linear-canonical-transform-intro.md) →

> **課程**：時頻分析與小波轉換（Time-Frequency Analysis and Wavelet Transform），臺大電機系 — 第 22 集
> **講者**：丁建均教授
> **來源**：YouTube 錄影逐字稿（44:16，whisper large-v3-turbo）＋ 講義 `TFW8.pdf` pp. 237, 244–263、`TFW_Write4.pdf` pp. 244–263
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【課堂討論】` 講者提問、學生回答
> - `【講義補充】` 講義或筆跡檔有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「時頻分布／時頻分析」常聽成「視頻分布／實體分布／士兵燈木／私體分析」，「傅立葉轉換」聽成「負力轉化／伏列轉換／副業轉換／複裂轉換／浮煙轉換」，「分數傅立葉轉換（Fractional Fourier Transform）」聽成「肥血羅負列存縫／推行的負列轉換」，「Short-Time Fourier Transform」聽成「修探伏列轉換／修大弗力量轉換」，「Wigner 分布」聽成「尾克拉分布／偉格納分布／五個圍結納分布」，「Gabor 轉換」聽成「貼格純封／GAP存貨／gaper存放」，「eigenfunction」聽成「艾根繁群／哀歌翻群」，「Hermite-Gaussian function」聽成「和買的高師函數／喝滿的高色函數」，「rectangular function」聽成「Retangular／來天加／維天下／等級標單詢」，「sinc function」聽成「SYNC／SIG／性格／系可／四個翻譯」，「chirp function」聽成「舊的翻群／share function／球」，「phase」聽成「費子／place」，「time / frequency domain」聽成「泰斗內／抬頭面／PiDomain／VueDomain／Vivian-Domain」，「$\phi$」聽成「Five／Py／Fighton／筷子／5」，「clockwise」聽成「法可外式／發可敗時」，「distortion」聽成「底多選」。以下正文一律依講義還原為正確術語，不再逐處標註。

> 本集承接第八章「時頻分布上的運動與變形（Motions on the Time-Frequency Distribution）」前五種基本變換，深入探討第六種運動——**旋轉（Rotation）**：先揭示傳統**傅立葉轉換（Fourier transform）**在時頻平面上正好對應**順時針旋轉 $90^\circ$**，並由此直觀解釋連續 $2, 3, 4$ 次傅立葉轉換與**高斯／Hermite-Gaussian 特徵函數**的圓對稱幾何意義；接著為突破「只能轉 $90^\circ$ 整數倍」的限制，引入**分數傅立葉轉換（Fractional Fourier Transform, FRFT）**，完整介紹其「Chirp 乘積 → 縮放傅立葉轉換 → Chirp 乘積」的定義結構、順時針旋轉任意角度 $\phi$ 的定理、介於時域與頻域之間的**分數域（fractional domain）**物理意義、微分與位移／調變性質，以及從 1929 年 Wiener 到 1994 年 Almeida 的歷史脈絡。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 旋轉 90°：傅立葉轉換在時頻平面上的幾何意義（8-2）](#1-旋轉-90傅立葉轉換在時頻平面上的幾何意義8-2)
  - [1.1 以特例驗證順時針旋轉 90°](#11-以特例驗證順時針旋轉-90)
  - [1.2 實例驗證：矩形函數 Π(t) 與 sinc(f)](#12-實例驗證矩形函數-πt-與-sincf)
  - [1.3 連續做 2、3、4 次傅立葉轉換](#13-連續做-234-次傅立葉轉換)
  - [1.4 不同時頻分布的精確度比較與修正版 Gabor 轉換](#14-不同時頻分布的精確度比較與修正版-gabor-轉換)
- [2. 傅立葉轉換的特徵函數：高斯函數與 Hermite-Gaussian 函數](#2-傅立葉轉換的特徵函數高斯函數與-hermite-gaussian-函數)
  - [2.1 高斯函數的圓形時頻分布](#21-高斯函數的圓形時頻分布)
  - [2.2 Hermite-Gaussian 函數與同心圓對稱性](#22-hermite-gaussian-函數與同心圓對稱性)
- [3. 任意角度旋轉：分數傅立葉轉換（FRFT）的定義（8-3）](#3-任意角度旋轉分數傅立葉轉換frft的定義8-3)
  - [3.1 動機與物理意義：做 a 次傅立葉轉換](#31-動機與物理意義做-a-次傅立葉轉換)
  - [3.2 數學定義與三大組成（Chirp → Scaled FT → Chirp）](#32-數學定義與三大組成chirp--scaled-ft--chirp)
  - [3.3 特例驗證：φ = π/2 退化回傳統傅立葉轉換](#33-特例驗證φ--π2-退化回傳統傅立葉轉換)
- [4. FRFT 的時頻旋轉定理與視覺化範例](#4-frft-的時頻旋轉定理與視覺化範例)
  - [4.1 順時針旋轉 φ 度的關係式與特例檢驗](#41-順時針旋轉-φ-度的關係式與特例檢驗)
  - [4.2 範例：餘弦函數與矩形函數的漸進旋轉](#42-範例餘弦函數與矩形函數的漸進旋轉)
- [5. 分數域（Fractional Domain）的物理意義與實驗觀察](#5-分數域fractional-domain的物理意義與實驗觀察)
  - [5.1 介於時域與頻域之間的過渡域](#51-介於時域與頻域之間的過渡域)
  - [5.2 矩形函數的漸變實驗（φ = 0 → 0.5π）](#52-矩形函數的漸變實驗φ--0--05π)
- [6. FRFT 的微分與位移／調變性質](#6-frft-的微分與位移調變性質)
  - [6.1 微分性質：微分與乘 j2πu 的線性組合](#61-微分性質微分與乘-j2πu-的線性組合)
  - [6.2 位移性質：位移與調變的混合效應](#62-位移性質位移與調變的混合效應)
- [7. FRFT 的發展歷史、代表文獻與本集收尾](#7-frft-的發展歷史代表文獻與本集收尾)
- [8. 一頁速查表](#8-一頁速查表)
- [9. 與後續集數的連結](#9-與後續集數的連結)

---

## 0. 這堂課要做什麼

> 註：錄影年份的舊版講義頁碼比現行新版 `TFW8.pdf` 固定少 **29 頁**（課堂口頭報的 p. 217、224、226、229、230 分別對應新版 `TFW8.pdf` p. 246、253、255、258、259）。此外，課堂實際講授順序將視覺化範例與性質穿插安排，與新版講義頁碼順序略有不同；本筆記依**影片時間順序**整理，下表一律標示現行 `TFW8.pdf` 頁碼。

| 主題 | 影片 | 講義 |
|---|---|---|
| 前情提要：七大時頻平面運動中的旋轉與扭曲 | [▶ 00:00](https://youtu.be/GEC030H0U6c?t=0) | `TFW8.pdf` p. 237 |
| 8-2 旋轉 $90^\circ$：傅立葉轉換與特例驗證 | [▶ 00:30](https://youtu.be/GEC030H0U6c?t=30) | `TFW8.pdf` p. 244、`TFW_Write4.pdf` p. 244 |
| 範例：$\Pi\left(t\right)$ 與 $\mathrm{sinc}\left(f\right)$ 的 WDF 與 Gabor 轉換 | [▶ 04:56](https://youtu.be/GEC030H0U6c?t=296) | `TFW8.pdf` p. 249、`TFW_Write4.pdf` p. 249 |
| 連續做 $2$、$3$、$4$ 次傅立葉轉換的幾何詮釋 | [▶ 06:57](https://youtu.be/GEC030H0U6c?t=417) | `TFW8.pdf` pp. 244, 248, 257、`TFW_Write4.pdf` p. 244 |
| WDF、Gabor、rec-STFT 精確度與修正版 Gabor 轉換 | [▶ 11:54](https://youtu.be/GEC030H0U6c?t=714) | `TFW8.pdf` pp. 244–247 |
| FT 特徵函數：高斯函數與 Hermite-Gaussian 函數 | [▶ 13:28](https://youtu.be/GEC030H0U6c?t=808) | `TFW8.pdf` pp. 250–253 |
| 8-3 任意角度旋轉：分數傅立葉轉換（FRFT）定義與特例 | [▶ 19:03](https://youtu.be/GEC030H0U6c?t=1143) | `TFW8.pdf` pp. 254–255、`TFW_Write4.pdf` p. 255 |
| FRFT 時頻旋轉定理與餘弦／矩形函數範例 | [▶ 24:49](https://youtu.be/GEC030H0U6c?t=1489) | `TFW8.pdf` pp. 260–263、`TFW_Write4.pdf` p. 262 |
| 分數域物理意義與矩形函數漸變實驗 | [▶ 29:35](https://youtu.be/GEC030H0U6c?t=1775) | `TFW8.pdf` pp. 257–258、`TFW_Write4.pdf` p. 258 |
| FRFT 的微分與位移／調變性質 | [▶ 34:27](https://youtu.be/GEC030H0U6c?t=2067) | `TFW8.pdf` p. 259 |
| FRFT 發展歷史、文獻回顧與下集預告（Twisting） | [▶ 41:06](https://youtu.be/GEC030H0U6c?t=2466) | `TFW8.pdf` p. 256 |

---

## 1. 旋轉 90°：傅立葉轉換在時頻平面上的幾何意義（8-2）

[▶ 00:00](https://youtu.be/GEC030H0U6c?t=0)

上一集已經介紹了二維時頻平面上七種運動或變形（`TFW8.pdf` p. 237）的前五種：水平位移（horizontal shifting）、垂直位移（vertical shifting）、縮放（dilation）、錯切（shearing）與廣義錯切（generalized shearing）。剩下最後兩種：

- **(6) 旋轉（Rotation）**——本集主角；
- **(7) 扭曲（Twisting）**——留待下一集（第 23 集）講解。

[▶ 00:30](https://youtu.be/GEC030H0U6c?t=30) 要把一個訊號的時頻分布旋轉 $\dfrac{\pi}{2}$（即 $90^\circ$），最簡單的做法就是對該訊號做一次**傅立葉轉換（Fourier transform, FT）**。設 $X\left(f\right) = \mathrm{FT}\!\left[x\left(t\right)\right]$，則新訊號 $X$ 與原訊號 $x$ 的時頻分布滿足以下關係（`TFW8.pdf` p. 244）：

$$
\begin{aligned}
\left|S_X\left(t, f\right)\right| &\approx \left|S_x\left(-f, t\right)\right| && \text{（STFT）} \\
G_X\left(t, f\right) &= G_x\left(-f, t\right) e^{-j2\pi f t} && \text{（Gabor 轉換）} \\
W_X\left(t, f\right) &= W_x\left(-f, t\right) && \text{（Wigner 分布，WDF）}
\end{aligned}
$$

（註：這裡 $S_X\left(t, f\right)$、$G_X\left(t, f\right)$、$W_X\left(t, f\right)$ 是把頻譜函數 $X\left(\cdot\right)$ 當成新的輸入訊號再做一次時頻分析，其兩個座標軸仍記為 $\left(t, f\right)$。）

### 1.1 以特例驗證順時針旋轉 90°

[▶ 01:01](https://youtu.be/GEC030H0U6c?t=61) 看到座標從 $\left(t, f\right)$ 變成 $\left(-f, t\right)$，乍看之下很容易搞混究竟是順時針還是逆時針旋轉。老師強調一個看懂複雜數學式的實用技巧：**代入特例**——只要幾個座標軸上的特例弄懂了，一般情形就一目了然（對應 `TFW_Write4.pdf` p. 244 板書圖）。

1. **特例一：取新座標 $\left(t, f\right) = \left(\hat{t}, 0\right)$**（[▶ 01:31](https://youtu.be/GEC030H0U6c?t=91)）
   代入關係式 $\left|S_X\left(t, f\right)\right| \approx \left|S_x\left(-f, t\right)\right|$，令 $t = \hat{t}$、$f = 0$，得：
   $$
   \left|S_X\left(\hat{t}, 0\right)\right| \approx \left|S_x\left(0, \hat{t}\right)\right|
   $$
   這代表原本位在正縱軸上 $\left(0, \hat{t}\right)$ 的數值，經過傅立葉轉換後，搬到了正橫軸上的 $\left(\hat{t}, 0\right)$。

2. **特例二：取新座標 $\left(t, f\right) = \left(0, \hat{f}\right)$**（[▶ 02:40](https://youtu.be/GEC030H0U6c?t=160)）
   令 $t = 0$、$f = \hat{f}$，代入得：
   $$
   \left|S_X\left(0, \hat{f}\right)\right| \approx \left|S_x\left(-\hat{f}, 0\right)\right|
   $$
   這代表原本位在負橫軸上 $\left(-\hat{f}, 0\right)$ 的數值，經過傅立葉轉換後，搬到了正縱軸上的 $\left(0, \hat{f}\right)$。

[▶ 04:23](https://youtu.be/GEC030H0U6c?t=263) 將兩個特例畫在 $\left(t, f\right)$ 平面上對照（如板書 `TFW_Write4.pdf` p. 244 將第二象限的一個矩形轉到第一象限）：

- $\left(-\hat{f}, 0\right) \longrightarrow \left(0, \hat{f}\right)$（負橫軸轉到正縱軸）；
- $\left(0, \hat{t}\right) \longrightarrow \left(\hat{t}, 0\right)$（正縱軸轉到正橫軸）。

兩點皆沿**順時針（clockwise）方向旋轉 $90^\circ$**！因此無論是 WDF 還是 Gabor 轉換，做一次傅立葉轉換的幾何效果就是**將整個時頻分布順時針旋轉 $90^\circ$**。

### 1.2 實例驗證：矩形函數 Π(t) 與 sinc(f)

[▶ 04:56](https://youtu.be/GEC030H0U6c?t=296) 對應講義 `TFW8.pdf` p. 249（`TFW_Write4.pdf` p. 249）。考慮一對熟知的傅立葉轉換對：

$$
x\left(t\right) = \Pi\left(t\right) \quad\xrightarrow{\mathrm{FT}}\quad X\left(f\right) = \mathrm{sinc}\left(f\right)
$$

其中矩形函數（rectangular function）$\Pi\left(t\right)$ 在 $t \in \left[-1/2, 1/2\right]$ 為 $1$、其餘為 $0$：

- **$\Pi\left(t\right)$ 的 WDF**：能量集中在 $t \in \left[-1/2, 1/2\right]$ 的縱向帶狀區，特別是在左右兩個跳變邊緣 $t = \pm 1/2$ 附近出現大量往上下延伸的高頻成分（呈直立的束狀／蝴蝶形結構）。
- **$\mathrm{sinc}\left(t\right)$ 的 WDF**：將 $\mathrm{sinc}$ 視為輸入訊號繪製 WDF，結果呈現沿橫軸水平展開的完全相同結構——正好是 $\Pi\left(t\right)$ 的 WDF **旋轉 $90^\circ$** 的樣子。
- **Gabor 轉換**：觀察 `TFW_Write4.pdf` p. 249 老師以紅線描出的外輪廓，$\Pi\left(t\right)$ 的 Gabor 分布向縱軸兩端伸出觸角般的對稱花瓣，而 $\mathrm{sinc}\left(t\right)$ 的 Gabor 分布則完全旋轉了 $90^\circ$ 改向橫軸兩端伸展，再次印證傅立葉轉換的 $90^\circ$ 旋轉性質。

### 1.3 連續做 2、3、4 次傅立葉轉換

[▶ 06:57](https://youtu.be/GEC030H0U6c?t=417) 結合 `TFW8.pdf` pp. 244, 248, 257 與 `TFW_Write4.pdf` p. 244，從「每做一次 FT ＝ 順時針轉 $90^\circ$」的幾何觀點，就能立刻理解工程數學中連續做多次傅立葉轉換的性質：

1. **做 2 次傅立葉轉換（順時針轉 $180^\circ$）**
   【課堂討論】[▶ 07:27](https://youtu.be/GEC030H0U6c?t=447) 老師問連續做兩次 FT 會得到什麼（學生一開始較害羞，隨後答出時間反轉）：
   $$
   \mathrm{FT}^2\!\left[x\left(t\right)\right] = \mathrm{FT}\!\left\{\mathrm{FT}\!\left[x\left(t\right)\right]\right\} = x\left(-t\right)
   $$
   幾何上，時頻分布順時針轉 $180^\circ$（$\pi$ 弧度），相當於 $\left(t, f\right) \mapsto \left(-t, -f\right)$，時間軸與頻率軸同時反號，對應 `TFW8.pdf` p. 248：$W_X\left(t, f\right) = W_x\left(-t, -f\right)$、$G_X\left(t, f\right) = G_x\left(-t, -f\right)$。

2. **做 3 次傅立葉轉換（順時針轉 $270^\circ$ ＝ 逆時針轉 $90^\circ$）**
   【課堂討論】[▶ 08:59](https://youtu.be/GEC030H0U6c?t=539) 再對 $X\left(f\right)$ 多做 2 次 FT 會把自變數反號，因此：
   $$
   \mathrm{FT}^3\!\left[x\left(t\right)\right] = X\left(-f\right) = \mathrm{IFT}\!\left[x\left(t\right)\right]
   $$
   對應 `TFW8.pdf` p. 248 的逆傅立葉轉換（inverse Fourier transform, IFT）：$W_X\left(t, f\right) = W_x\left(f, -t\right)$、$G_X\left(t, f\right) = G_x\left(f, -t\right) e^{j2\pi t f}$，幾何效果為**逆時針旋轉 $90^\circ$**。

3. **做 4 次傅立葉轉換（順時針轉 $360^\circ$）**
   【課堂討論】[▶ 10:04](https://youtu.be/GEC030H0U6c?t=604) 連續旋轉 $4 \times 90^\circ = 360^\circ$ 回到原位，因此還原成原訊號本身：
   $$
   \mathrm{FT}^4\!\left[x\left(t\right)\right] = x\left(t\right)
   $$
   [▶ 11:20](https://youtu.be/GEC030H0U6c?t=680) 由此也可直接用代數把一個 $\mathrm{FT}$ 移項到等號右邊，立刻看出為什麼「做 3 次 FT 等於做 1 次 IFT」：
   $$
   \mathrm{FT}^4 = I \quad\Longrightarrow\quad \mathrm{FT}^3 = \mathrm{FT}^{-1} = \mathrm{IFT}
   $$
   > ⚠️ 逐字稿缺字：[▶ 10:04](https://youtu.be/GEC030H0U6c?t=604) 原字幕將「360 度」誤記為「390 度」，[▶ 10:44](https://youtu.be/GEC030H0U6c?t=644) 與 [▶ 11:20](https://youtu.be/GEC030H0U6c?t=680) 將「IFT（一次的逆傅立葉轉換）」誤聽為「以二次的複裂寸鋒」，均依講義 `TFW8.pdf` pp. 248, 257 與板書還原。另註：`TFW8.pdf` p. 257 第三行講義誤植為 `IFT[f(t)]`，依上下文應為 `IFT[x(t)]`。

### 1.4 不同時頻分布的精確度比較與修正版 Gabor 轉換

[▶ 11:54](https://youtu.be/GEC030H0U6c?t=714) 雖然直覺上都說「做 FT 就是旋轉 $90^\circ$」，但講義 `TFW8.pdf` pp. 244–247 嚴謹區分了三種時頻分布的精確程度：

| 時頻分布 | 旋轉 $90^\circ$ 關係式 | 精確程度 |
|---|---|---|
| **WDF**（p. 247） | $W_X\left(t, f\right) = W_x\left(-f, t\right)$ | **完全相等**（不附帶多餘相位） |
| **標準 Gabor 轉換**（p. 245） | $G_X\left(t, f\right) = G_x\left(-f, t\right) e^{-j2\pi f t}$ | 振幅完全相等，複數值多了一個相位項 $e^{-j2\pi f t}$ |
| **矩形窗 STFT（rec-STFT）**（p. 244） | $\left|S_X\left(t, f\right)\right| \approx \left|S_x\left(-f, t\right)\right|$ | 僅為**近似**；嚴格來說 rec-STFT 沒有旋轉性質 |

[▶ 12:25](https://youtu.be/GEC030H0U6c?t=745) 針對標準 Gabor 轉換多出相位項 $e^{-j2\pi f t}$ 的問題，若改採講義 `TFW8.pdf` p. 246（課堂報舊版 p. 217）的**修正版 Gabor 轉換定義**，在積分號外額外乘上一項 $e^{j\pi f t}$：

$$
\widetilde{G}_x\left(t, f\right) = e^{j\pi f t} \int_{-\infty}^{\infty} e^{-\pi\left(\tau - t\right)^2} e^{-j2\pi f\tau} x\left(\tau\right)\,d\tau
$$

則相位項會恰好互相抵銷，使旋轉 $90^\circ$ 的等式**完全成立**（連相位也相等）：

$$
\widetilde{G}_X\left(t, f\right) = \widetilde{G}_x\left(-f, t\right)
$$

**一步代數驗證**（依 `TFW8.pdf` pp. 245–246）：令 $G_x\left(t, f\right)$ 表標準 Gabor 轉換，則 $\widetilde{G}_x\left(t, f\right) = e^{j\pi f t} G_x\left(t, f\right)$。代入標準關係式 $G_X\left(t, f\right) = G_x\left(-f, t\right) e^{-j2\pi f t}$ 得：

$$
\widetilde{G}_X\left(t, f\right) = e^{j\pi f t} G_X\left(t, f\right) = e^{j\pi f t} \cdot e^{-j2\pi f t} G_x\left(-f, t\right) = e^{-j\pi f t} G_x\left(-f, t\right) = e^{j\pi \left(-f\right) t} G_x\left(-f, t\right) = \widetilde{G}_x\left(-f, t\right)
$$

> 【講義補充】`TFW8.pdf` p. 245 另有標準 Gabor 轉換滿足 $G_X\left(t, f\right) = G_x\left(-f, t\right) e^{-j2\pi t f}$ 的完整交換積分順序證明（關鍵一步為利用 $\mathrm{FT}\!\left[e^{-\pi\left(\tau - t\right)^2}\right] = e^{-j2\pi t f} e^{-\pi f^2}$）；p. 247 並提問其他時頻分布是否也具備類似旋轉性質。兩者本集課堂皆未展開細講。

---

## 2. 傅立葉轉換的特徵函數：高斯函數與 Hermite-Gaussian 函數

[▶ 13:28](https://youtu.be/GEC030H0U6c?t=808)

對應講義 `TFW8.pdf` pp. 250–253。若一個非零函數 $x\left(t\right)$ 是傅立葉轉換的**特徵函數（eigenfunction）**，意即做完傅立葉轉換後只差一個常數倍（特徵值 eigenvalue $\lambda$）：

$$
\int_{-\infty}^{\infty} e^{-j2\pi f t} x\left(t\right)\,dt = \lambda\, x\left(f\right)
$$

因為 $\mathrm{FT}^4 = I$，必有 $\lambda^4 = 1$，故所有可能的特徵值只有四個：$\lambda \in \left\{1, -j, -1, j\right\}$（注意 $\left|\lambda\right| = 1$）。將此關係代入 WDF 與 Gabor 轉換的 $90^\circ$ 旋轉性質，可得（`TFW8.pdf` p. 250）：

$$
W_x\left(t, f\right) = W_x\left(f, -t\right), \qquad \left|G_x\left(t, f\right)\right| = \left|G_x\left(f, -t\right)\right|
$$

（註：由 $W_X\left(t, f\right) = \left|\lambda\right|^2 W_x\left(t, f\right) = W_x\left(t, f\right)$ 及 $W_X\left(t, f\right) = W_x\left(-f, t\right)$，將座標改代 $\left(f, -t\right)$ 即得 $W_x\left(f, -t\right) = W_x\left(t, f\right)$，順時針與逆時針轉 $90^\circ$ 皆不變。）

### 2.1 高斯函數的圓形時頻分布

【課堂討論】[▶ 13:28](https://youtu.be/GEC030H0U6c?t=808) 老師回顧先前提過高斯函數（Gaussian function）$\exp\!\left(-\pi t^2\right)$ 是傅立葉轉換的特徵函數，並問大家它的時頻分布是什麼形狀（同學答：**圓形**）。

[▶ 14:14](https://youtu.be/GEC030H0U6c?t=854) 從時頻分析的角度來看，這給出了一個極為直觀的幾何詮釋：

- 高斯函數的時頻分布是一個以原點為中心的**圓形**；
- 圓形不管旋轉 $90^\circ$ 還是任何角度，轉完之後都還是它自己；
- 因此除了直接用微積分算高斯積分證明之外，單看時頻分布的圓對稱性，就能立即明白為何高斯函數是傅立葉轉換的特徵函數！

進一步類推：**任何在時頻平面上旋轉 $90^\circ$ 之後仍然等於它自己的函數，全都是傅立葉轉換的特徵函數**。

### 2.2 Hermite-Gaussian 函數與同心圓對稱性

[▶ 15:16](https://youtu.be/GEC030H0U6c?t=916) 除了高斯函數外，還有一整族重要的傅立葉轉換特徵函數——**Hermite-Gaussian 函數（厄米特—高斯函數）**（`TFW8.pdf` pp. 251–253）。【口頭】老師提到同學過去大概只在電波工程等課程見過 Hermite 多項式，但它其實在訊號處理與光學系統中扮演極為核心的角色。

第 $m$ 階 Hermite-Gaussian 函數定義為「高斯函數乘上一個 $m$ 次 **Hermite 多項式（Hermite polynomial）** $H_m\left(t\right)$」（`TFW8.pdf` p. 251）：

$$
\phi_m\left(t\right) = \exp\!\left(-\pi t^2\right) H_m\left(t\right), \qquad H_m\left(t\right) = C_m\, e^{2\pi t^2} \frac{d^m}{dt^m} e^{-2\pi t^2}
$$

其中 $C_m$ 為常數，前幾階多項式為：

$$
\begin{aligned}
H_0\left(t\right) &= 1, \qquad H_1\left(t\right) = t, \qquad H_2\left(t\right) = 4\pi t^2 - 1, \\
H_3\left(t\right) &= 4\pi t^3 - 3t, \qquad H_4\left(t\right) = 16\pi^2 t^4 - 24\pi t^2 + 3
\end{aligned}
$$

它們全都滿足傅立葉轉換的特徵函數方程式（`TFW8.pdf` p. 252）：

$$
\int_{-\infty}^{\infty} \phi_m\left(t\right) e^{-j2\pi f t}\,dt = \left(-j\right)^m \phi_m\left(f\right)
$$

[▶ 17:16](https://youtu.be/GEC030H0U6c?t=1036) 觀察講義 `TFW8.pdf` p. 253（課堂報舊版 p. 224）所繪製的 $\phi_1\left(t\right)$ 與 $\phi_2\left(t\right)$ 的 WDF 與 Gabor 轉換圖形，可以清楚看出它們在時頻平面上都是**同心圓（concentric circles）**：

- $m = 0$（即高斯函數 $\phi_0\left(t\right) = e^{-\pi t^2}$）：$1$ 個實心圓；
- $m = 1$（$\phi_1\left(t\right)$）：WDF 呈現中心圓＋外圍 $1$ 圈亮環（共 $2$ 個同心圓）；
- $m = 2$（$\phi_2\left(t\right)$）：WDF 呈現中心圓＋外圍 $2$ 圈亮環（共 $3$ 個同心圓）；
- 一般而言，第 $m$ 階 Hermite-Gaussian 函數的 WDF 呈現 **$m + 1$ 個同心圓**（課堂上老師先口誤稱 $n=1, 2, 3$ 分別為 $1, 2, 3$ 個同心圓，隨即於 [▶ 17:46](https://youtu.be/GEC030H0U6c?t=1066) 修正為「$n + 1$ 個同心圓」）。

無論有幾層同心圓，圖形皆具有完整的**圓對稱性**，轉了 $90^\circ$（甚至任意角度）依然完全不變，因此必定是傅立葉轉換的特徵函數。

【口頭】[▶ 18:15](https://youtu.be/GEC030H0U6c?t=1095) **工程應用價值**：在光學（optics）與微波工程（microwave engineering）中，有許多系統的輸入與輸出關係正好可以用傅立葉轉換來描述。如果將 Hermite-Gaussian 函數作為這種系統的輸入，輸出波形會與輸入一模一樣，頂多只差一個常數相位 $\left(-j\right)^m$，完全不會發生**失真（distortion）**。

> 【講義補充】`TFW8.pdf` p. 251 另列出 Hermite 多項式的加權正交性 $\int_{-\infty}^{\infty} e^{-2\pi t^2} H_m\left(t\right) H_n\left(t\right)\,dt = D_m \delta_{m,n}$；p. 252 指出任意傅立葉轉換特徵函數皆可展開為同餘類的線性組合 $k\left(t\right) = \sum_{q=0}^{\infty} a_{4q+r}\phi_{4q+r}\left(t\right)$（$r \in \{0, 1, 2, 3\}$），對應特徵值 $\left(-j\right)^r$。這兩項性質本集課堂未展開細講。

---

## 3. 任意角度旋轉：分數傅立葉轉換（FRFT）的定義（8-3）

[▶ 19:03](https://youtu.be/GEC030H0U6c?t=1143)

### 3.1 動機與物理意義：做 a 次傅立葉轉換

我們剛才看到：連續做 $1, 2, 3, 4$ 次傳統傅立葉轉換，分別對應時頻分布順時針旋轉 $90^\circ$、$180^\circ$、$270^\circ$、$360^\circ$（即 $\dfrac{\pi}{2}, \pi, \dfrac{3\pi}{2}, 2\pi$）。那麼問題來了（`TFW8.pdf` p. 254）：

> **核心問題**：如果我們想把時頻分布旋轉 $30^\circ$、$45^\circ$，或任何**不是 $90^\circ$ 整數倍**的角度，該怎麼辦？

[▶ 19:34](https://youtu.be/GEC030H0U6c?t=1174) 順著「次數與角度成正比」的直覺來想：

- 轉 $90^\circ$ $\Longleftrightarrow$ 做 $1$ 次傅立葉轉換；
- 轉 $45^\circ$ $\Longleftrightarrow$ 做 **$0.5$ 次**傅立葉轉換；
- 轉 $30^\circ$ $\Longleftrightarrow$ 做 **$\dfrac{1}{3}$ 次**傅立葉轉換！

能夠實現「做**非整數次**（$a$ 次）傅立葉轉換」的數學工具，就是**分數傅立葉轉換（Fractional Fourier Transform, FRFT）**。旋轉角度 $\phi$（弧度）與轉換次數（階數）$a$ 之間滿足簡單的線性換算（`TFW8.pdf` p. 255、`TFW_Write4.pdf` p. 255）：

$$
\phi = 0.5\, a\,\pi = \frac{a\pi}{2} \qquad\Longleftrightarrow\qquad a = \frac{\phi}{0.5\pi} = \frac{2\phi}{\pi}
$$

例如 $a = 1 \iff \phi = 0.5\pi\left(90^\circ\right)$；$a = 0.5 \iff \phi = 0.25\pi\left(45^\circ\right)$。

### 3.2 數學定義與三大組成（Chirp → Scaled FT → Chirp）

[▶ 20:39](https://youtu.be/GEC030H0U6c?t=1239) 對應講義 `TFW8.pdf` p. 255（課堂報舊版 p. 226）與板書 `TFW_Write4.pdf` p. 255。當 $\phi$ 不為 $\pi$ 的整數倍時，訊號 $x\left(t\right)$ 的角度為 $\phi$ 之分數傅立葉轉換定義為：

$$
X_\phi\left(u\right) = \sqrt{1 - j\cot\phi}\; e^{j\pi \cot\phi \cdot u^2} \int_{-\infty}^{\infty} e^{-j2\pi \csc\phi \cdot u t}\, e^{j\pi \cot\phi \cdot t^2}\, x\left(t\right)\,dt, \qquad \phi = 0.5\,a\pi
$$

[▶ 21:39](https://youtu.be/GEC030H0U6c?t=1299) 這個積分式乍看之下有點複雜，但老師在板書上將它拆解為**三個我們全部學過的基本運算**（`TFW_Write4.pdf` p. 255 紅字註記：`chirp mul. + scaled FT + chirp mul.`）：

1. **輸入端 Chirp 乘積（chirp multiplication）**：將輸入訊號 $x\left(t\right)$ 乘上二次相位項 $e^{j\pi \cot\phi \cdot t^2}$，這本質上就是一個 **chirp 函數**；
2. **縮放傅立葉轉換（scaled FT）**：對乘積結果積分 $\int_{-\infty}^{\infty} \left(\cdots\right) e^{-j2\pi \left(\csc\phi \cdot u\right) t}\,dt$。與傳統傅立葉轉換核 $e^{-j2\pi f t}$ 相比，只是將輸出變數名稱改寫為 $u$（代表分數域變數），並額外乘上一個**縮放因子（scaling factor）** $\csc\phi$；
3. **輸出端 Chirp 乘積（chirp multiplication）**：積分完成、變數轉為 $u$ 後，再乘上以 $u$ 為自變數的 chirp 函數 $e^{j\pi \cot\phi \cdot u^2}$ 以及常數正規化係數 $\sqrt{1 - j\cot\phi}$。

因此，FRFT 與傳統傅立葉轉換相比，其實只是「**前後各多乘一個 chirp 函數，中間把 FT 改成縮放版 FT**」而已！

### 3.3 特例驗證：φ = π/2 退化回傳統傅立葉轉換

[▶ 23:49](https://youtu.be/GEC030H0U6c?t=1429) 為了檢驗這個定義是否真的在 $a = 1$（即 $\phi = \dfrac{\pi}{2} = 90^\circ$）時還原為傳統傅立葉轉換，我們直接代入三角函數值：

1. $\cot\!\left(\dfrac{\pi}{2}\right) = 0$，因此：
   - 前方常數：$\sqrt{1 - j \cdot 0} = 1$；
   - 頭尾兩個 chirp 函數：$e^{j\pi \cdot 0 \cdot t^2} = 1$、$e^{j\pi \cdot 0 \cdot u^2} = 1$，兩項直接消失。
2. $\csc\!\left(\dfrac{\pi}{2}\right) = \dfrac{1}{\sin\!\left(\pi/2\right)} = 1$，因此中間積分核變成 $e^{-j2\pi u t}$。

合併後得到：

$$
X_{\pi/2}\left(u\right) = \int_{-\infty}^{\infty} e^{-j2\pi u t} x\left(t\right)\,dt = X\left(u\right)
$$

與傳統傅立葉轉換**完全一致**！

> 【講義補充】`TFW8.pdf` p. 255 另列出 FRFT 的**可加性（additivity property）**：記 $X_\phi\left(u\right) = O_F^\phi\!\left[x\left(t\right)\right]$，則 $O_F^\sigma\!\left\{O_F^\phi\!\left[x\left(t\right)\right]\right\} = O_F^{\phi+\sigma}\!\left[x\left(t\right)\right]$；p. 256 另給出角頻率（$\omega$ 系統）下的另一種常見定義 $X_\phi\left(u\right) = \sqrt{\dfrac{1 - j\cot\phi}{2\pi}}\, e^{j\frac{\cot\phi}{2} u^2} \int_{-\infty}^{\infty} e^{-j\csc\phi \cdot u t} e^{j\frac{\cot\phi}{2} t^2} x\left(t\right)\,dt$。兩者本集課堂未展開細講。

---

## 4. FRFT 的時頻旋轉定理與視覺化範例

[▶ 24:49](https://youtu.be/GEC030H0U6c?t=1489)

### 4.1 順時針旋轉 φ 度的關係式與特例檢驗

對應講義 `TFW8.pdf` pp. 260–261。就像傳統傅立葉轉換會把時頻分布順時針旋轉 $90^\circ$，分數傅立葉轉換的核心幾何定理為：

> **定理（FRFT 時頻旋轉定理，`TFW8.pdf` p. 260）**：對訊號 $x\left(t\right)$ 做參數為 $\phi$ 的分數傅立葉轉換 $X_\phi\left(u\right)$，等價於將其 WDF（或 Gabor 轉換）在時頻平面上**順時針旋轉角度 $\phi$**。對 WDF 而言：
> $$
> W_{X_\phi}\left(u, v\right) = W_x\left(u\cos\phi - v\sin\phi,\; u\sin\phi + v\cos\phi\right)
> $$

[▶ 25:51](https://youtu.be/GEC030H0U6c?t=1551) 同樣用「代入特例」來確認旋轉方向！令新座標為 $\left(u, v\right) = \left(1, 0\right)$，代入上式得：

$$
W_{X_\phi}\left(1, 0\right) = W_x\left(\cos\phi,\; \sin\phi\right)
$$

在原時頻平面 $\left(t, f\right)$ 上，點 $\left(\cos\phi, \sin\phi\right)$ 位於單位圓上與正橫軸夾角為 $+\phi$ 的位置；經過 FRFT 之後，它的值被搬到正橫軸上的 $\left(1, 0\right)$——也就是正好沿**順時針方向轉了 $\phi$ 度**！

**矩陣觀點（輔助理解）**：原座標 $\begin{bmatrix} t \\ f \end{bmatrix}$ 順時針旋轉 $\phi$ 後變成新座標 $\begin{bmatrix} u \\ v \end{bmatrix} = \begin{bmatrix} \cos\phi & \sin\phi \\ -\sin\phi & \cos\phi \end{bmatrix} \begin{bmatrix} t \\ f \end{bmatrix}$，將此正交矩陣反轉即得原座標與新座標的對應：

$$
\begin{bmatrix} t \\ f \end{bmatrix} = \begin{bmatrix} \cos\phi & -\sin\phi \\ \sin\phi & \cos\phi \end{bmatrix} \begin{bmatrix} u \\ v \end{bmatrix} = \begin{bmatrix} u\cos\phi - v\sin\phi \\ u\sin\phi + v\cos\phi \end{bmatrix}
$$

故 $W_{X_\phi}\left(u, v\right) = W_x\left(t, f\right) = W_x\left(u\cos\phi - v\sin\phi,\; u\sin\phi + v\cos\phi\right)$；且當 $\phi = \dfrac{\pi}{2}$ 時立刻化簡為 $W_{X_{\pi/2}}\left(u, v\right) = W_x\left(-v, u\right)$，與第 1 節完全銜接。

> 【講義補充】`TFW8.pdf` p. 261 列出標準 Gabor 轉換在 FRFT 下同樣滿足順時針旋轉 $\phi$ 度（振幅完全相等 $\left|G_{X_\phi}\left(u, v\right)\right| = \left|G_x\left(u\cos\phi - v\sin\phi,\, u\sin\phi + v\cos\phi\right)\right|$，複數值附帶相位因子 $e^{j\left[-2\pi uv\sin^2\phi + \pi\left(u^2 - v^2\right)\sin\left(2\phi\right)/2\right]}$），而採用 p. 246 修正版 Gabor 定義時則完全無多餘相位；此外 Cohen's class 分布與 Gabor-Wigner 轉換亦具備此旋轉性質。本集課堂未逐式細講。

### 4.2 範例：餘弦函數與矩形函數的漸進旋轉

1. **範例一：餘弦函數 $\cos\!\left(6\pi t\right)$**（[▶ 26:55](https://youtu.be/GEC030H0U6c?t=1615)，`TFW8.pdf` p. 262、`TFW_Write4.pdf` p. 262）
   - 原訊號 $\cos\!\left(6\pi t\right)$ 含有 $f = +3\text{ Hz}$ 與 $f = -3\text{ Hz}$ 兩個固定頻率，在 Gabor 時頻圖上為兩條水平亮線（$\phi = 0$）。
   - 依序施加不同角度的 FRFT，兩條亮線沿**順時針方向**等角度旋轉：

   | 子圖 | 角度 $\phi$ | 相當於幾次 FT（$a = \dfrac{2\phi}{\pi}$） | 順時針旋轉角度 | 時頻圖外觀 |
   |---|---|---|---|---|
   | (a) | $0$ | $0$ 次 | $0^\circ$ | 兩條水平線（$f = \pm 3$） |
   | (b) | $\dfrac{\pi}{6}$ | $\dfrac{1}{3}$ 次 | $30^\circ$ | 順時針傾斜 $30^\circ$ 的兩條平行斜線 |
   | (c) | $\dfrac{2\pi}{6}$ | $\dfrac{2}{3}$ 次 | $60^\circ$ | 順時針傾斜 $60^\circ$ 的兩條平行斜線 |
   | (d) | $\dfrac{3\pi}{6} = \dfrac{\pi}{2}$ | $1$ 次 | $90^\circ$ | 兩條垂直線（傳統 FT，對應 $\pm 3$ 的兩根脈衝） |
   | (e) | $\dfrac{4\pi}{6}$ | $\dfrac{4}{3}$ 次 | $120^\circ$ | 順時針轉至 $120^\circ$ 的兩條平行斜線 |
   | (f) | $\dfrac{5\pi}{6}$ | $\dfrac{5}{3}$ 次 | $150^\circ$ | 順時針轉至 $150^\circ$ 的兩條平行斜線 |

   > ⚠️ 逐字稿缺字：[▶ 28:00](https://youtu.be/GEC030H0U6c?t=1680) 原字幕將對應 $\phi = \frac{4\pi}{6}$ 與 $\frac{5\pi}{6}$ 的次數連聽成「3 分之 4 次，還有 3 分之 4 次」，應分別為 $\dfrac{4}{3}$ 次與 $\dfrac{5}{3}$ 次。

2. **範例二：矩形函數的 Gabor 轉換**（[▶ 28:33](https://youtu.be/GEC030H0U6c?t=1713)，`TFW8.pdf` p. 263）
   - 對矩形函數同樣依序施加 $\phi = 0, \dfrac{\pi}{6}, \dfrac{2\pi}{6}, \dfrac{3\pi}{6}, \dfrac{4\pi}{6}, \dfrac{5\pi}{6}$ 的 FRFT，再畫 Gabor 時頻圖，可看到整個時頻圖案如剛體般依序順時針旋轉 $30^\circ$、$60^\circ$、$90^\circ$、$120^\circ$、$150^\circ$。

---

## 5. 分數域（Fractional Domain）的物理意義與實驗觀察

[▶ 29:35](https://youtu.be/GEC030H0U6c?t=1775)

### 5.1 介於時域與頻域之間的過渡域

除了在二維時頻平面上扮演「旋轉操作」之外，分數傅立葉轉換算出來的**一維結果 $X_\phi\left(u\right)$ 本身**代表什麼物理意義呢？（`TFW8.pdf` p. 257）

- **傳統傅立葉轉換**：將訊號從**時域（time domain）**映射到**頻域（frequency domain）**。
- **分數傅立葉轉換**：將訊號從**時域**映射到**分數域（fractional domain）**——一個**介於時域與頻域之間的過渡領域**（部分像時域、部分像頻域）。

當旋轉角 $\phi$ 越接近 $0$，輸出結果越接近原始時域訊號；當 $\phi$ 越接近 $0.5\pi$，輸出結果越接近頻域頻譜；例如做 $0.5$ 次傅立葉轉換（$\phi = 45^\circ$），輸出就恰好兼具一半時域、一半頻域的特性。

### 5.2 矩形函數的漸變實驗（φ = 0 → 0.5π）

[▶ 30:08](https://youtu.be/GEC030H0U6c?t=1808) 對應講義 `TFW8.pdf` p. 258（課堂報舊版 p. 229，取自 Almeida 1994 論文）與板書 `TFW_Write4.pdf` p. 258。已知矩形函數（時域）做完傅立葉轉換是 $\mathrm{sinc}$ 函數（頻域）；將 $\phi$ 從 $0$ 逐步增加到 $0.5\pi$，觀察 $X_\phi\left(u\right)$ 的實部（藍線）與虛部（綠線）變化：

| 參數 $\phi$ | 相當於幾次 FT（$a = \dfrac{\phi}{0.5\pi}$） | 波形特徵（`TFW8.pdf` p. 258） |
|---|---|---|
| $\phi = 0$ | $0$ 次 | 純矩形函數（純實數，虛部為 $0$） |
| $\phi = 0.01\pi$ | **$0.02$ 次** | 【課堂討論】[▶ 30:41](https://youtu.be/GEC030H0U6c?t=1841) 非常接近 $0$ 次，外形仍很像矩形函數，但邊緣與頂部已開始出現細微的來回震盪（頻域 $\mathrm{sinc}$ 的初期特徵） |
| $\phi = 0.05\pi$ | **$0.1$ 次** | 【課堂討論】[▶ 31:44](https://youtu.be/GEC030H0U6c?t=1904) 仍略帶矩形輪廓，但開始明顯向矩形與 $\mathrm{sinc}$ 的中間態過渡 |
| $\phi = 0.2\pi$ | **$0.4$ 次** | $\mathrm{sinc}$ 來回震盪的特徵已非常明顯，但中央隆起區域仍保留部分矩形函數的輪廓 |
| $\phi = 0.4\pi$ | **$0.8$ 次** | 波形與特性已經非常接近 $\mathrm{sinc}$ 函數（僅剩小幅度虛部殘留） |
| $\phi = 0.5\pi$ | **$1$ 次** | 還原為純 $\mathrm{sinc}$ 函數（純實數，虛部歸零） |

> ⚠️ 逐字稿缺字：[▶ 30:41](https://youtu.be/GEC030H0U6c?t=1841) 原字幕將 $0.01\pi$ 對應的次數誤聽為「0.0.24」，應為 $0.02$ 次；[▶ 31:44](https://youtu.be/GEC030H0U6c?t=1904) 原字幕將 $0.05\pi$ 對應的次數誤聽為「0.0 一次」，依板書 `TFW_Write4.pdf` p. 258 紅字標註 `0.1 FT` 應為 $0.1$ 次（因 $0.05\pi / 0.5\pi = 0.1$）。另於 [▶ 33:19](https://youtu.be/GEC030H0U6c?t=1999) 老師先口誤說「0.8π」隨即自正為「$0.4\pi$ 相當於 $0.8$ 次傅立葉轉換」。

---

## 6. FRFT 的微分與位移／調變性質

[▶ 34:27](https://youtu.be/GEC030H0U6c?t=2067)

除了直接看波形漸變之外，講義 `TFW8.pdf` p. 259（課堂報舊版 p. 230）從訊號處理的基本運算性質出發，再次證明分數域確實「介於時域與頻域之間」。下表先總覽三種領域的對應關係：

| 時域（Time domain） | 頻域（Frequency domain） | 分數域（Fractional domain） |
|---|---|---|
| 調變（Modulation） | 位移（Shifting） | 調變＋位移（Modulation + Shifting） |
| 位移（Shifting） | 調變（Modulation） | 調變＋位移（Modulation + Shifting） |
| 微分（Differentiation） | 乘以 $j2\pi f$ | 微分與乘以 $j2\pi u$ 的線性組合 |
| 乘以 $-j2\pi t$（註：講義誤植為 $-j2\pi f$） | 微分（Differentiation） | 微分與乘以 $-j2\pi u$ 的線性組合 |

以下詳細檢視課堂上講解的兩條核心公式（為求簡明，公式中以 $X\left(u\right)$ 簡記 $X_\phi\left(u\right)$）：

### 6.1 微分性質：微分與乘 j2πu 的線性組合

[▶ 34:27](https://youtu.be/GEC030H0U6c?t=2067) 在傳統傅立葉轉換中，時域微分對應頻域乘以 $j2\pi f$：

$$
\frac{d}{dt} x\left(t\right) \;\xrightarrow{\;\mathrm{FT}\;}\; j2\pi f\, X\left(f\right)
$$

改做角度為 $\phi$ 的分數傅立葉轉換後，結果為（`TFW8.pdf` p. 259）：

$$
\frac{d}{dt} x\left(t\right) \;\xrightarrow{\;\mathrm{FRFT}\;}\; j2\pi u\, X_\phi\left(u\right)\sin\phi + \frac{d}{du} X_\phi\left(u\right)\cos\phi
$$

[▶ 35:30](https://youtu.be/GEC030H0U6c?t=2130) 檢驗兩個極端與中間狀態：

- **$\phi = 0^\circ$（純時域，不做轉換）**：$\sin 0 = 0$、$\cos 0 = 1$，右式退化為 $\dfrac{d}{du} X_0\left(u\right)$，就是原本的微分；
- **$\phi = 90^\circ$（$\phi = \dfrac{\pi}{2}$，純頻域）**：$\sin\!\left(\pi/2\right) = 1$、$\cos\!\left(\pi/2\right) = 0$，右式退化為 $j2\pi u\, X_{\pi/2}\left(u\right)$，與傳統 FT 性質完全相同；
- **$0^\circ < \phi < 90^\circ$（分數域）**：結果正好是「乘以 $j2\pi u$（權重 $\sin\phi$）」與「對 $u$ 微分（權重 $\cos\phi$）」的**線性組合（linear combination）**！

### 6.2 位移性質：位移與調變的混合效應

[▶ 36:04](https://youtu.be/GEC030H0U6c?t=2164) 在傳統傅立葉轉換中，時域位移 $t_0$ 對應頻域調變：

$$
x\left(t - t_0\right) \;\xrightarrow{\;\mathrm{FT}\;}\; \exp\!\left(-j2\pi f t_0\right) X\left(f\right)
$$

改做角度為 $\phi$ 的分數傅立葉轉換後，結果為（`TFW8.pdf` p. 259）：

$$
x\left(t - t_0\right) \;\xrightarrow{\;\mathrm{FRFT}\;}\; \exp\!\left(j\varphi - j2\pi u t_0 \sin\phi\right) X_\phi\left(u - t_0\cos\phi\right), \qquad \varphi = \pi t_0^2 \sin\phi\cos\phi
$$

> ⚠️ 待確認：[▶ 37:04](https://youtu.be/GEC030H0U6c?t=2224) 至 [▶ 38:32](https://youtu.be/GEC030H0U6c?t=2312) 之間約 82 秒內無口語語音（whisper 出現「感謝觀看」「法定人數不足」幻覺字幕），隨後於 `38:32` 老師接續說「這個雖然有點鬼畫符，不過各位同學應該可以猜出是什麼意思」，推測當時老師正在黑板或投影片上書寫位移性質的公式或推導，需回看原影片畫面才能確認該段是否有額外板書內容。

[▶ 38:32](https://youtu.be/GEC030H0U6c?t=2312) 結果同時包含**位移**與**調變**兩種成分，且權重隨角度 $\phi$ 連續切換：

1. **位移項 $X_\phi\left(u - t_0\cos\phi\right)$**：
   - 位移量為 $t_0\cos\phi$。
   - $\phi$ 越接近 $0^\circ$，$\cos\phi \to 1$，位移效應越明顯（完全時域位移）；
   - $\phi$ 越接近 $90^\circ$，$\cos\phi \to 0$，位移量消失（回到傳統 FT 不位移的特性）。
2. **調變項 $\exp\!\left(j\varphi - j2\pi u t_0\sin\phi\right)$**：
   - 與傳統 FT 的調變相位 $-j2\pi f t_0$ 相比，多乘了 $\sin\phi$（另加一個與 $u$ 無關的常數相位 $\varphi = \pi t_0^2\sin\phi\cos\phi$）。
   - $\phi$ 越接近 $0^\circ$，$\sin\phi \to 0$，調變效應趨近於 $0$；
   - $\phi = 90^\circ$ 時，$\sin\phi = 1$、$\cos\phi = 0 \implies \varphi = 0$，整式退化為 $\exp\!\left(-j2\pi u t_0\right) X\left(u\right)$，與傳統 FT 完全一致。

---

## 7. FRFT 的發展歷史、代表文獻與本集收尾

[▶ 41:06](https://youtu.be/GEC030H0U6c?t=2466)

對應講義 `TFW8.pdf` p. 256。相信多數同學都是第一次接觸分數傅立葉轉換，老師最後簡要回顧了 FRFT 曲折有趣的發展史與參考文獻：

1. **1929 年（最早提出——經濟大恐慌同年）**：
   - **N. Wiener**, *"Hermitian polynomials and Fourier analysis,"* *Journal of Mathematics and Physics MIT*, vol. 18, pp. 70–73, 1929.
   - 【口頭】雖然早在 1929 年（世界經濟大恐慌那一年）就已提出，但當時寫法過於深奧、幾乎沒有人看得懂，結果這篇開創性論文就被遺忘在圖書館深處長達半個世紀。
2. **1980 年（獨立重新發現——應用於量子力學）**：
   - **V. Namias**, *"The fractional order Fourier transform and its application to quantum mechanics,"* *J. Inst. Maths. Applics.*, vol. 25, pp. 241–265, 1980.
   - 【口頭】隔了半個世紀，Namias 在完全不知道 Wiener 1929 年論文的情況下獨立重新提出了同樣的概念，並因文章寫得清晰得多而廣受注意；最初主要應用於物理學的**量子力學（quantum mechanics）**領域。
3. **1994 年（正式引入訊號處理與時頻分析）**：
   - **L. B. Almeida**, *"The fractional Fourier transform and time-frequency representations,"* *IEEE Trans. Signal Processing*, vol. 42, no. 11, pp. 3084–3091, Nov. 1994.
   - 真正將 FRFT 帶入訊號處理界並與時頻分析旋轉定理連結的里程碑論文，此後相關研究大量爆發。
4. **2000 年（專書整理與離散化研究）**：
   - **H. M. Ozaktas, Z. Zalevsky, and M. A. Kutay**, *The Fractional Fourier Transform with Applications in Optics and Signal Processing*, New York, John Wiley & Sons, **2000**。（老師口頭約略提及「2001 年」有學者整理成專書，數學推導偏多但算淺顯易懂。）
   - **S. C. Pei and J. J. Ding**, *"Closed form discrete fractional and affine Fourier transforms,"* *IEEE Trans. Signal Processing*, vol. 48, no. 5, pp. 1338–1353, May 2000.
   - 【口頭】[▶ 43:15](https://youtu.be/GEC030H0U6c?t=2595) 老師笑談個人淵源：他正好在 **1995 年**（Almeida 論文發表隔年）進入碩士班，因此碩士論文與博士論文都緊扣分數傅立葉轉換與時頻分析主題。

[▶ 43:45](https://youtu.be/GEC030H0U6c?t=2625) **本集收尾與預告**：至此，二維時頻平面上七種運動中的前六種都已講授完畢；最後一種運動——**(7) 扭曲（Twisting）**（即線性正則轉換 Linear Canonical Transform, LCT）——將於下一集（第 23 集）介紹。

---

## 8. 一頁速查表

### 傅立葉轉換與 $90^\circ$ 旋轉（`TFW8.pdf` pp. 244–253）

| 概念 | 公式／結果 | 關鍵一步／幾何意義 |
|---|---|---|
| FT 的 $90^\circ$ 旋轉 | $W_X\left(t, f\right) = W_x\left(-f, t\right)$；$G_X\left(t, f\right) = G_x\left(-f, t\right) e^{-j2\pi f t}$；$\left|S_X\left(t, f\right)\right| \approx \left|S_x\left(-f, t\right)\right|$ | 代特例 $\left(0, \hat{t}\right) \to \left(\hat{t}, 0\right)$、$\left(-\hat{f}, 0\right) \to \left(0, \hat{f}\right)$ $\implies$ **順時針轉 $90^\circ$** |
| 修正版 Gabor 轉換（p. 246） | $\widetilde{G}_x\left(t, f\right) = e^{j\pi f t} \int_{-\infty}^{\infty} e^{-\pi\left(\tau-t\right)^2} e^{-j2\pi f\tau} x\left(\tau\right)\,d\tau$ | 外乘 $e^{j\pi f t}$ 恰好抵銷 $e^{-j2\pi f t}$，使 $\widetilde{G}_X\left(t, f\right) = \widetilde{G}_x\left(-f, t\right)$ 完全成立 |
| 連續多次 FT（pp. 248, 257） | $\mathrm{FT}^2\left[x\right] = x\left(-t\right)$；$\mathrm{FT}^3\left[x\right] = X\left(-f\right) = \mathrm{IFT}\left[x\right]$；$\mathrm{FT}^4\left[x\right] = x\left(t\right)$ | 順時針連轉 $180^\circ$、$270^\circ$（＝逆時針 $90^\circ$）、$360^\circ$；$\mathrm{FT}^4 = I \implies \mathrm{FT}^3 = \mathrm{FT}^{-1}$ |
| FT 特徵函數與 Hermite-Gaussian（pp. 250–253） | $\phi_m\left(t\right) = e^{-\pi t^2} H_m\left(t\right)$，$\mathrm{FT}\!\left[\phi_m\right] = \left(-j\right)^m \phi_m\left(f\right)$ | WDF 呈現 **$m + 1$ 個同心圓**，圓對稱 $\implies$ 轉 $90^\circ$ 不變；通過 FT 系統無失真 |

### 分數傅立葉轉換（FRFT）核心定義與性質（`TFW8.pdf` pp. 255–263）

| 概念 | 公式／結果 | 關鍵一步／物理意義 |
|---|---|---|
| 角度與次數換算（p. 255） | $\phi = 0.5\,a\pi \iff a = \dfrac{\phi}{0.5\pi} = \dfrac{2\phi}{\pi}$ | 做 $a$ 次 FT ＝ 順時針旋轉 $\phi$ 弧度（如 $a = 0.5 \iff \phi = 45^\circ$） |
| FRFT 定義（p. 255） | $X_\phi\left(u\right) = \sqrt{1 - j\cot\phi}\, e^{j\pi\cot\phi\cdot u^2} \int_{-\infty}^{\infty} e^{-j2\pi\csc\phi\cdot u t} e^{j\pi\cot\phi\cdot t^2} x\left(t\right)\,dt$ | **Chirp 乘積 → 縮放 FT（因子 $\csc\phi$）→ Chirp 乘積**；$\phi = \pi/2$ 時 $\cot = 0, \csc = 1$ 退化回 FT |
| FRFT 旋轉定理（p. 260） | $W_{X_\phi}\left(u, v\right) = W_x\left(u\cos\phi - v\sin\phi,\; u\sin\phi + v\cos\phi\right)$ | 代特例 $\left(u, v\right) = \left(1, 0\right) \leftarrow \left(\cos\phi, \sin\phi\right)$ $\implies$ **順時針旋轉 $\phi$ 度** |
| 分數域物理意義（pp. 257–258） | 時域 $\xrightarrow{\mathrm{FRFT}}$ 分數域（介於時域與頻域之間） | $\phi = 0 \to 0.5\pi$ 時，$\Pi\left(t\right)$ 從矩形連續漸變為 $\mathrm{sinc}$ |
| 微分性質（p. 259） | $\dfrac{d}{dt} x\left(t\right) \xrightarrow{\mathrm{FRFT}} j2\pi u\, X_\phi\left(u\right)\sin\phi + \dfrac{d}{du} X_\phi\left(u\right)\cos\phi$ | $\phi = 0$ 為純微分，$\phi = \pi/2$ 為純乘 $j2\pi u$，中間為兩者線性組合 |
| 位移性質（p. 259） | $x\left(t - t_0\right) \xrightarrow{\mathrm{FRFT}} e^{j\left(\pi t_0^2\sin\phi\cos\phi - 2\pi u t_0\sin\phi\right)} X_\phi\left(u - t_0\cos\phi\right)$ | 同時產生位移（量 $t_0\cos\phi$）與調變（頻率 $-t_0\sin\phi$）；隨 $\phi$ 連續切換 |

---

## 9. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| FRFT 的「Chirp → Scaled FT → Chirp」結構與 $2\times 2$ 旋轉矩陣 | Ch. VIII 8-4（`TFW8.pdf` pp. 264–273，第 23 集）：推廣至一般線性正則轉換（Linear Canonical Transform, LCT）與時頻扭曲（Twisting）、ABCD 光學系統分析 |
| FRFT 將斜向 chirp 訊號旋轉至垂直／水平軸 | Ch. IX（`TFW9.pdf`）：以 FRFT 設計濾波器分離在時域與頻域皆重疊、但在分數域不重疊的訊號與雜訊 |
| 分數域與旋轉後的時頻外接面積縮小 | Ch. X（`TFW10.pdf`）：利用 FRFT 進行斜向訊號的省點取樣、調變與多工 |

---

## 附：本集一句話總結

> **傳統傅立葉轉換對應時頻平面的順時針 $90^\circ$ 旋轉，而分數傅立葉轉換（FRFT）透過「Chirp 乘積 → 縮放 FT → Chirp 乘積」將旋轉推廣到任意角度 $\phi = 0.5 a\pi$，把訊號送入介於時域與頻域之間、兼具位移／調變與微分／乘法混合特性的分數域。**

---

## ⚠️ 待確認清單

1. [▶ 37:04](https://youtu.be/GEC030H0U6c?t=2224) 在講解 FRFT 位移性質（`TFW8.pdf` p. 259）時，`37:10–38:32` 約有 82 秒無口語語音（whisper 輸出「感謝觀看」「法定人數不足」幻覺字幕），隨後於 `38:32` 老師提及「這個雖然有點鬼畫符，不過各位同學應該可以猜出是什麼意思」；因 `TFW_Write4.pdf` p. 259 未留存手寫筆跡，需回看原影片畫面確認該段是否有額外的板書推導或塗寫內容。

---

*筆記依據丁建均教授「時頻分析與小波轉換」11/1-3 錄影逐字稿（whisper large-v3-turbo，44:16）與講義 `TFW8.pdf`、`TFW_Write4.pdf` 整理。*
