---
course: 時頻分析與小波轉換（臺大電機系，丁建均）
episode: 11
lecture: 10/11-2（第五週第二節）
date: 10/11
video: https://youtu.be/_0I4DP8jhsI
notes: 講義 `TFW5.pdf`（V. Wigner Distribution Function）pp. 140–145, 147（筆跡檔 `TFW_Write3.pdf` pp. 140–145）；`TFW4.pdf` 附錄七 p. 139（回顧 `TFW1.pdf` p. 31、`TFW2.pdf` pp. 68, 71、`TFW3.pdf` p. 95）
---

# 第 11 集 · 10/11-2：Wigner Distribution Function 定義、相關運算子與高清晰度範例 [▶ 影片](https://youtu.be/_0I4DP8jhsI)

← 上一集：[10](10-gabor-fast-algorithms-and-unbalanced-sampling.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[12](12-wigner-distribution-properties-and-implementation.md) →

> **課程**：時頻分析與小波轉換（Time-Frequency Analysis and Wavelet Transform），臺大電機系 — 第 11 集
> **講者**：丁建均教授
> **來源**：YouTube 錄影逐字稿（53:17，whisper large-v3-turbo）＋ 講義 `TFW5.pdf` pp. 140–145, 147、`TFW_Write3.pdf` pp. 140–145、`TFW4.pdf` 附錄七 p. 139（亦回顧 `TFW1.pdf` p. 31、`TFW2.pdf` pp. 68, 71、`TFW3.pdf` p. 95）
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【課堂討論】` 講者提問、學生回答
> - `【講義補充】` 講義或筆跡檔有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「時頻分析」常聽成「視頻分析／師批分析／食品分析」，「Wigner distribution function（維格納分布）」聽成「維格納的領域不去翻詢／韋格納分部／維克拉分布／VN」，「Short-Time Fourier Transform（STFT）」聽成「修泰弗利亞純鳳／修胎伏列存縫」，「Gabor transform」聽成「根本存縫／Gable存貨」，「Fourier transform」聽成「負裂轉換／複利轉換／忽略狀態」，「auto-correlation function」聽成「AutoCore Ratio／Otocoretic Fash／歐托狗雷群發尋／auto-collection-function」，「conjugation」聽成「Candegation／盤子貼曲」，「Power Spectral Density (PSD)」聽成「Power Spectral Dancer／Paul Spatial Density／pospatial density」，「Ambiguity function」聽成「Meguality / Miguality function」，「Cohen's class distribution」聽成「Cocaine class distribution」，「sidelobe」聽成「塞洛文／腮肉骨」，「chirp function」聽成「切門翻訊／Check」，「Dirac delta function」聽成「The Great Data Bunch／debated data function／RateData關係／βT翻學」，「$\tau$（tau）」聽成「超／淘／桃／兔」，「$\eta$（eta）」聽成「一塔／YTA」，「$\exp$（exponential）」聽成「IpplH／impotential／influential／尼佛年希爾」，「phase」聽成「face／背石」，「sinc function」聽成「性格翻訊」，「西元 1980／1992 年」聽成「CNN 1980／1992 年」，「學號」聽成「需要」。以下正文一律依講義與筆跡檔還原為正確術語，不再逐處標註。

> 這一集正式進入時頻分析的另一大核心家族——**維格納分布函數（Wigner Distribution Function, WDF）**：先回顧 WDF 從 1932 年量子力學起源到 1980 年代引入訊號處理的歷史脈絡，接著建立 WDF 的**時域與頻域定義**、剖析它與**自相關函數、功率頻譜密度（PSD）及模糊函數（Ambiguity Function）**的轉換關係，並說明 WDF 如何藉著「先做自相關再做傅立葉轉換」的非線性結構打破測不準原理對 STFT 的清晰度限制；最後搭配 `TFW4.pdf` 附錄七的 Dirac delta 恆等式，完整推導 $e^{j2\pi h t}$、$1$、線性 chirp $e^{j2\pi k t^2}$ 與 $\delta\left(t\right)$ 四個解析範例，驗證 WDF 在時頻平面上高度集中的理想分布。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 開場與 Wigner Distribution Function 的歷史淵源](#1-開場與-wigner-distribution-function-的歷史淵源)
- [2. WDF 的時域定義與自相關／PSD 的物理意義](#2-wdf-的時域定義與自相關psd-的物理意義)
  - [2.1 與 STFT 的架構差異：從線性加窗到非線性自相關](#21-與-stft-的架構差異從線性加窗到非線性自相關)
  - [2.2 WDF 的時域定義（頻率與角頻率版本）](#22-wdf-的時域定義頻率與角頻率版本)
  - [2.3 與隨機程序、自相關函數及功率頻譜密度（PSD）的連結](#23-與隨機程序自相關函數及功率頻譜密度psd的連結)
- [3. WDF 的頻域定義與相關運算子系統圖](#3-wdf-的頻域定義與相關運算子系統圖)
  - [3.1 從頻域計算 WDF](#31-從頻域計算-wdf)
  - [3.2 三大相關運算子與轉換關係圖](#32-三大相關運算子與轉換關係圖)
  - [3.3 非線性本質與交叉項預告](#33-非線性本質與交叉項預告)
- [4. 為何 WDF 具有極高清晰度？打破測不準原理的限制](#4-為何-wdf-具有極高清晰度打破測不準原理的限制)
  - [4.1 STFT 與 Gabor Transform 的清晰度瓶頸](#41-stft-與-gabor-transform-的清晰度瓶頸)
  - [4.2 WDF 繞過測不準原理限制的機制](#42-wdf-繞過測不準原理限制的機制)
  - [4.3 模擬預覽：餘弦訊號的 WDF 與 Gabor 比較](#43-模擬預覽餘弦訊號的-wdf-與-gabor-比較)
- [5. 四個解析範例：驗證 WDF 的理想時頻分布](#5-四個解析範例驗證-wdf-的理想時頻分布)
  - [5.1 範例（2）與（1）：複指數訊號與常數訊號](#51-範例2與1複指數訊號與常數訊號)
  - [5.2 範例（3）：線性 Chirp 訊號](#52-範例3線性-chirp-訊號)
  - [5.3 範例（4）：單位脈衝訊號與 Dirac Delta 常用性質](#53-範例4單位脈衝訊號與-dirac-delta-常用性質)
  - [5.4 本節小結與下集預告](#54-本節小結與下集預告)
- [6. 一頁速查表](#6-一頁速查表)
- [7. 與後續集數的連結](#7-與後續集數的連結)

---

## 0. 這堂課要做什麼

> 註：錄影年份（2018 年）的舊版講義頁碼比現行新版 `TFW4.pdf` / `TFW5.pdf` 少約 19–20 頁（例如課堂口頭報的 p. 119 對應現行 `TFW4.pdf` p. 139；p. 125 對應 `TFW5.pdf` p. 145；p. 128 對應 `TFW5.pdf` p. 147）。下表與正文一律以現行講義頁碼標示，並於關鍵處括號註明課堂舊頁碼。

| 主題 | 影片 | 講義 |
|---|---|---|
| 作業繳交提醒與 WDF 歷史淵源（1932 量子力學 → 1980 訊號處理） | [▶ 00:00](https://youtu.be/_0I4DP8jhsI?t=0) | `TFW5.pdf` p. 142 |
| WDF 時域定義、與 STFT 差異、與自相關及 PSD 的關係 | [▶ 04:56](https://youtu.be/_0I4DP8jhsI?t=296) | `TFW1.pdf` p. 31；`TFW5.pdf` p. 140；`TFW_Write3.pdf` p. 140 |
| WDF 頻域計算式、三大相關運算子與系統轉換圖 | [▶ 11:22](https://youtu.be/_0I4DP8jhsI?t=682) | `TFW5.pdf` pp. 141, 143；`TFW_Write3.pdf` pp. 141, 143 |
| WDF 為何清晰度高：STFT 瓶頸、突破測不準原理與餘弦模擬預覽 | [▶ 16:05](https://youtu.be/_0I4DP8jhsI?t=965) | `TFW2.pdf` p. 71；`TFW3.pdf` p. 95；`TFW5.pdf` pp. 144, 147 |
| 範例（2）$e^{j2\pi h t}$ 與範例（1）$x\left(t\right)=1$（附錄七公式 1） | [▶ 21:26](https://youtu.be/_0I4DP8jhsI?t=1286) | `TFW2.pdf` p. 68；`TFW4.pdf` p. 139；`TFW5.pdf` p. 144；`TFW_Write3.pdf` p. 144 |
| 範例（3）線性 chirp 訊號 $e^{j2\pi k t^2}$ | [▶ 31:22](https://youtu.be/_0I4DP8jhsI?t=1882) | `TFW5.pdf` p. 145；`TFW_Write3.pdf` p. 145 |
| 範例（4）單位脈衝訊號 $\delta\left(t\right)$（附錄七公式 2, 4, 5） | [▶ 41:22](https://youtu.be/_0I4DP8jhsI?t=2482) | `TFW4.pdf` p. 139；`TFW5.pdf` p. 145；`TFW_Write3.pdf` p. 145 |

---

## 1. 開場與 Wigner Distribution Function 的歷史淵源

[▶ 00:00](https://youtu.be/_0I4DP8jhsI?t=0)

【口頭】老師先提醒尚未繳交作業的同學，可於第二節或第三節下課繳交，或於下午投入老師位於一樓的信箱。接著正式開啟第五章——時頻分析大家族的另一個主要分支：**維格納分布函數（Wigner Distribution Function, WDF）**。

[▶ 00:32](https://youtu.be/_0I4DP8jhsI?t=32) 【口頭】老師打趣問道：英文的 *wig* 是「假髮」，那 Wigner 是發明假髮的人嗎？當然不是，它只是以提出此方法的物理學家 **Eugene P. Wigner** 的姓氏來命名。

### 歷史時間軸（`TFW5.pdf` p. 142）

[▶ 01:40](https://youtu.be/_0I4DP8jhsI?t=100) WDF 提出的時間比先前學過的短時距傅立葉轉換（Short-Time Fourier Transform, STFT／Gabor Transform）還要早：

- **1932 年（WDF 誕生）**：E. P. Wigner 於 *Physical Review*（vol. 40, pp. 749–759）發表論文 *"On the quantum correlation for thermodynamic equilibrium"*。
  - 【口頭】老師比較兩個年代的歷史背景：1946 年是 Gabor 提出 Gabor Transform 的年份，同時也是第一台電子計算機組裝完成的年份；而 1932 年在政治史上正值羅斯福新政與希特勒上台（⚠️ 逐字稿缺字：原字幕聽成「羅斯福星鎮還有希特勒善牌」），在科學史上則是**近代物理（modern physics）**最火紅的黃金年代，涵蓋愛因斯坦相對論、海森堡測不準原理（uncertainty principle）以及**量子力學（quantum mechanics）**（物理量並非連續，而是以量子形態存在）。
  - 從論文標題中的 *quantum* 一詞即可看出，WDF 最初是為了分析**量子力學**問題而誕生的產物。
- **1932–1980 年**：[▶ 03:48](https://youtu.be/_0I4DP8jhsI?t=228) 將近半個世紀的時間裡，WDF 主要只在物理學界與量子力學領域被使用。
- **1980 年（正式引入訊號處理）**：T. A. C. M. Classen 與 W. F. G. Mecklenbrauker 於 *Philips J. Res.*（vol. 35, pp. 217–250）發表經典論文 *"The Wigner distribution—A tool for time-frequency signal analysis; Part I"*，自此 WDF 才開始受到訊號處理學界的廣泛關注。
- **1980–1992 年**：[▶ 04:18](https://youtu.be/_0I4DP8jhsI?t=258) WDF 在訊號處理領域的理論與應用大幅發展（`TFW5.pdf` p. 142 亦列出 1992 年 F. Hlawatsch 與 G. F. Boudreaux-Bartels 於 *IEEE Signal Processing Magazine* 的經典綜述論文）。
- **整個時頻分析領域的起點**：1932 年這篇論文不只標誌 WDF 的問世，通常也被視為**時頻分析（time-frequency analysis）**整個領域的起始點（至 2018 年錄影當時已有 86 年歷史）。

> 【講義補充】`TFW5.pdf` p. 142 另列出本章主要參考書 S. Qian 與 D. Chen, *Joint Time-Frequency Analysis: Methods and Applications*, Chap. 5 (Prentice Hall, 1996)，以及 R. L. Allen 與 D. W. Mills, *Signal Analysis: Time, Frequency, Scale, and Structure* (Wiley-Interscience, 2004)。

---

## 2. WDF 的時域定義與自相關／PSD 的物理意義

### 2.1 與 STFT 的架構差異：從線性加窗到非線性自相關

[▶ 04:56](https://youtu.be/_0I4DP8jhsI?t=296) 回顧先前「時頻分析大家族」的分類圖（`TFW1.pdf` p. 31），為何把 WDF 歸為與 STFT 截然不同的另一套架構？

- **STFT**：將輸入訊號 $x\left(t\right)$ 乘上一個窗函數（window）後再做傅立葉轉換。本質上仍與傅立葉轉換相近，是一個**線性運算（linear operation）**。
- **WDF**：**並非線性運算**。它不是直接把 $x\left(t\right)$ 乘上 window，而是先把輸入訊號分別往正、負方向平移相同距離 $\dfrac{\tau}{2}$、對其中一項取共軛複數（complex conjugate）後相乘——形成**自相關函數（auto-correlation function）**——最後再對平移量 $\tau$ 做傅立葉轉換。

### 2.2 WDF 的時域定義（頻率與角頻率版本）

[▶ 06:02](https://youtu.be/_0I4DP8jhsI?t=362) 對應講義 `TFW5.pdf` p. 140 與筆跡檔 `TFW_Write3.pdf` p. 140。

**定義 1（以頻率 $f$ 表示，本課程主要採用）**：

$$
W_x\left(t, f\right) = \int_{-\infty}^{\infty} x\left(t + \frac{\tau}{2}\right) \cdot x^*\left(t - \frac{\tau}{2}\right) e^{-j 2\pi \tau f} \, d\tau
$$

其中上標 $*$ 表示**共軛複數（complex conjugate）**（若 $x\left(t\right)$ 為實數訊號，則 $x^* = x$），積分變數 $\tau$ 讀作 *tau*（`/taʊ/`）。

[▶ 10:49](https://youtu.be/_0I4DP8jhsI?t=649) 國際文獻亦常改用**角頻率（angular frequency）** $\omega = 2\pi f$ 取代 $f$，寫為：

**定義 2（以角頻率 $\omega$ 表示）**：

$$
W_x\left(t, \omega\right) = \int_{-\infty}^{\infty} x\left(t + \frac{\tau}{2}\right) \cdot x^*\left(t - \frac{\tau}{2}\right) e^{-j \omega \tau} \, d\tau
$$

### 2.3 與隨機程序、自相關函數及功率頻譜密度（PSD）的連結

[▶ 07:08](https://youtu.be/_0I4DP8jhsI?t=428) 觀察被積函數中的乘積項 $x\left(t + \dfrac{\tau}{2}\right) x^*\left(t - \dfrac{\tau}{2}\right)$：

- 兩個位置 $t + \dfrac{\tau}{2}$ 與 $t - \dfrac{\tau}{2}$ 之間的時間差剛好為 $\tau$；
- 一個訊號與自身平移後的共軛相乘，在訊號處理中稱為**自相關函數（auto-correlation function）**，衡量訊號自己與自己在時間差 $\tau$ 下的相關程度。
- 在時頻分析裡，$x\left(t\right)$ 通常是**確定性訊號（deterministic signal）**；但如果 $x\left(t\right)$ 是一個**隨機程序（random process）**，則自相關函數還需要加上期望值（平均值）$E\!\left[\,\cdot\,\right]$（`TFW_Write3.pdf` p. 140 寫作 $E\!\left[x\left(t\right) x^*\left(t+\tau\right)\right]$）。

【課堂討論】[▶ 08:12](https://youtu.be/_0I4DP8jhsI?t=492) 老師提問：在通訊原理或隨機程序課程裡，對自相關函數做傅立葉轉換會得到什麼？同學回答：「頻譜密度」——老師確認就是**功率頻譜密度（Power Spectral Density, PSD）**！

因此，依據筆跡檔 `TFW_Write3.pdf` p. 140，當 $x\left(t\right)$ 為隨機程序時，對 WDF 取期望值（expected value）就會直接對應到 $x\left(t\right)$ 的功率頻譜密度（[▶ 09:17](https://youtu.be/_0I4DP8jhsI?t=557)）：

$$
E\!\left[W_x\left(t, f\right)\right] = \text{PSD of } x\left(t\right)
$$

這也說明了 WDF 除了能做時頻分析與量子力學研究外，同時也是分析隨機程序非常有力的工具。

---

## 3. WDF 的頻域定義與相關運算子系統圖

### 3.1 從頻域計算 WDF

[▶ 11:22](https://youtu.be/_0I4DP8jhsI?t=682) 對應講義 `TFW5.pdf` p. 141（⚠️ 逐字稿缺字：字幕聽成「在前一頁的 120 頁」，實指下一頁舊版 p. 121，對應現行 `TFW5.pdf` p. 141）。

除了在時域對 $x\left(t\right)$ 計算自相關再做傅立葉轉換之外，WDF 也可以完全從**頻域（frequency domain）**計算：

1. 先對輸入訊號 $x\left(t\right)$ 做傅立葉轉換，得到頻譜 $X\left(f\right)$；
2. 計算頻譜的自相關乘積 $X\left(f + \dfrac{\eta}{2}\right) X^*\left(f - \dfrac{\eta}{2}\right)$；
3. 沿著頻率差變數 $\eta$ 做**反傅立葉轉換（Inverse Fourier Transform, IFT）**（注意指數上為**正號** $+j 2\pi \eta t$，而非傅立葉轉換的負號 $-j$）：

$$
W_x\left(t, f\right) = \int_{-\infty}^{\infty} X\left(f + \frac{\eta}{2}\right) \cdot X^*\left(f - \frac{\eta}{2}\right) e^{j 2\pi \eta t} \, d\eta
$$

【口頭】[▶ 12:58](https://youtu.be/_0I4DP8jhsI?t=778) 老師特別提醒希臘字母 $\eta$（長得像 $n$ 但右腳往下延伸）唸作 *eta*（`TFW_Write3.pdf` p. 141 註記 `ita /itə/`），後面章節還會反覆出現。

> 【講義補充】`TFW5.pdf` p. 141 亦列出頻域角頻率版本 $W_x\left(t, \omega\right) = \int_{-\infty}^{\infty} X\left(\omega + \eta/2\right) X^*\left(\omega - \eta/2\right) e^{j\eta t}\,d\eta$（註：此處未寫 $\frac{1}{2\pi}$ 係數，與具體採用的角頻率 FT 正規化慣例有關），並在頁底註記 Wigner distribution function 亦常稱為 **Wigner-Ville distribution**；本集課堂未口頭提及這兩點。

### 3.2 三大相關運算子與轉換關係圖

[▶ 13:29](https://youtu.be/_0I4DP8jhsI?t=809) 講義 `TFW5.pdf` p. 143 系統整理了與 WDF 密切相關的三個運算子：

1. **訊號自相關函數（Signal auto-correlation function，時域）**：
   $$
   C_x\left(t, \tau\right) = x\left(t + \frac{\tau}{2}\right) \cdot x^*\left(t - \frac{\tau}{2}\right)
   $$
2. **頻譜自相關函數（Spectrum auto-correlation function，頻域）**（[▶ 14:34](https://youtu.be/_0I4DP8jhsI?t=874) 課堂口頭亦稱 spectral auto-correlation function，以與時域區分）：
   $$
   S_x\left(\eta, f\right) = X\left(f + \frac{\eta}{2}\right) \cdot X^*\left(f - \frac{\eta}{2}\right)
   $$
3. **模糊函數（Ambiguity Function, AF）**：
   $$
   A_x\left(\tau, \eta\right) = \int_{-\infty}^{\infty} x\left(t + \frac{\tau}{2}\right) x^*\left(t - \frac{\tau}{2}\right) e^{-j 2\pi t \eta} \, dt
   $$

四者之間的轉換關係如下（`TFW5.pdf` p. 143 系統圖）：

```text
                       x(t) ──► C_x(t, τ)
                              ╱          ╲
                 FT_{τ → f} ╱            ╲ FT_{t → η}
                           ▼              ▼
                     W_x(t, f) ◄──────── A_x(τ, η)
                           ▲  FT_{τ→f}    ▲
                           │  IFT_{η→t}   │
                IFT_{η → t} ╲            ╱ IFT_{f → τ}
                              ╲          ╱
                  x(t) ─FT─► X(f) ──► S_x(η, f)
```

各路徑的意義：

- **標準算法（時域路徑）**：由 $x\left(t\right)$ 算出 $C_x\left(t, \tau\right)$，再**沿著 $\tau$ 軸**做傅立葉轉換（$\text{FT}_{\tau \to f}$）即得 $W_x\left(t, f\right)$。
- **第二種算法（頻域路徑）**：先由 $x\left(t\right)$ 做 FT 得 $X\left(f\right)$，算出 $S_x\left(\eta, f\right)$，再**沿著 $\eta$ 軸**做反傅立葉轉換（$\text{IFT}_{\eta \to t}$）即得 $W_x\left(t, f\right)$。
- **與模糊函數 $A_x\left(\tau, \eta\right)$ 的關係**（[▶ 15:04](https://youtu.be/_0I4DP8jhsI?t=904)）：
  - $C_x\left(t, \tau\right)$ 有兩個自變數 $t$ 與 $\tau$：沿 $\tau$ 軸做 FT 得到 $W_x\left(t, f\right)$；改沿 **$t$ 軸**做 FT（$\text{FT}_{t \to \eta}$）就得到模糊函數 $A_x\left(\tau, \eta\right)$。
  - 因此，$A_x\left(\tau, \eta\right)$ 與 $W_x\left(t, f\right)$ 之間恰好隔著「沿一軸做正向傅立葉轉換（$\text{FT}_{\tau \to f}$）、沿另一軸做反傅立葉轉換（$\text{IFT}_{\eta \to t}$）」的二維轉換關係。
  - 老師預告：下週講授 **Cohen's class distribution** 時，會再次大幅用到 $A_x\left(\tau, \eta\right)$（筆跡檔 `TFW_Write3.pdf` p. 143 紅筆亦標註乘上核函數 $\Phi\left(\tau, \eta\right)$ 的路徑，將於後續集數展開）。

> 【講義補充】筆跡檔 `TFW_Write3.pdf` p. 143 旁註 $C_x\left(t, \tau\right) = C_x^*\left(t, -\tau\right)$（Hermitian 對稱性），本集課堂未口頭提及。

### 3.3 非線性本質與交叉項預告

[▶ 15:34](https://youtu.be/_0I4DP8jhsI?t=934) 既然 WDF 把輸入訊號與自身的共軛相乘，它顯然不是線性運算。老師用國中代數類比：

$$
\left(a + b\right)^2 = a^2 + b^2 + 2ab
$$

除了各自的平方項 $a^2$、$b^2$ 外，還會多出兩者交互作用的交叉項 $2ab$。這種非線性特性既是 WDF 強大優點的來源，也會在下集帶來關鍵的缺點（cross terms）。

---

## 4. 為何 WDF 具有極高清晰度？打破測不準原理的限制

### 4.1 STFT 與 Gabor Transform 的清晰度瓶頸

[▶ 16:05](https://youtu.be/_0I4DP8jhsI?t=965) WDF 相較於 STFT 最核心的優點，就是**時頻分布的清晰度（clarity）非常高**（`TFW5.pdf` p. 144；⚠️ 逐字稿缺字：字幕聽成「120 頁」，實指舊版 p. 124，對應現行 `TFW5.pdf` p. 144）。

[▶ 17:12](https://youtu.be/_0I4DP8jhsI?t=1032) 老師回顧先前對分段餘弦訊號（當 $t < 10\text{ s}$ 時 $x\left(t\right) = \cos\left(2\pi t\right)$，真實瞬時頻率為 $f = \pm 1\text{ Hz}$）所做的模擬結果：

- **矩形窗 STFT**（`TFW2.pdf` p. 71）：在 $f = \pm 1$ 附近形成相當寬的亮帶，且旁邊伴隨明顯的**旁瓣（sidelobes）**震盪。
- **高斯窗（Gabor Transform）**（`TFW3.pdf` p. 95）：雖能消除旁瓣，效果優於其他 STFT，但能量依然無法完全緊密集中在 $f = \pm 1$ 這兩條線上。
- **調整窗寬的兩難**：
  - 窗寬拉大 → 頻率軸（$f$ 軸）解析度變好，但時間軸（$t$ 軸）解析度變差；
  - 窗寬縮小 → 時間軸解析度變好，但頻率軸解析度變差。

[▶ 18:48](https://youtu.be/_0I4DP8jhsI?t=1128) **根本原因**：STFT 本質上是對加窗後的訊號直接做傅立葉轉換，因此必然受制於**測不準原理（uncertainty principle）**——無法同時讓時域與頻域的清晰度都無限好。

### 4.2 WDF 繞過測不準原理限制的機制

[▶ 19:20](https://youtu.be/_0I4DP8jhsI?t=1160) 那麼，測不準原理的限制有沒有辦法打破呢？

- 測不準原理限制的是：**對一個訊號做「一次」直接線性測量（直接做傅立葉轉換）**，無法同時兼顧時域與頻域的極高解析度。
- 但是，如果我們不是直接對原訊號 $x\left(t\right)$ 做傅立葉轉換，而是像「測量兩次」那樣，先計算訊號與自己的**自相關函數** $x\left(t + \tau/2\right) x^*\left(t - \tau/2\right)$ 再對 $\tau$ 做傅立葉轉換，就有機會**繞過測不準原理對 STFT 的限制**，讓時域與頻域同時獲得極佳的清晰度！

### 4.3 模擬預覽：餘弦訊號的 WDF 與 Gabor 比較

[▶ 20:21](https://youtu.be/_0I4DP8jhsI?t=1221) 老師先翻到講義 `TFW5.pdf` p. 147（課堂報舊版 p. 128）的模擬圖做預覽，輸入訊號為：

$$
x\left(t\right) = \cos\left(2\pi t\right) = \frac{1}{2}\left(e^{j 2\pi t} + e^{-j 2\pi t}\right)
$$

其真實瞬時頻率顯然為 $f = +1\text{ Hz}$ 與 $f = -1\text{ Hz}$：

- **Gabor Transform（右圖）**：能量雖然集中在 $f = \pm 1$ 附近，但亮帶寬鬆、集中程度不足。
- **WDF（左圖）**：能量極為銳利地集中在 $f = +1$ 與 $f = -1$ 兩條細線上，只要稍微偏離 $\pm 1$ 一點點，能量立刻降為 $0$！
- **埋下伏筆**：細看左圖會發現，在 $f = +1$ 與 $f = -1$ 的正中間（$f = 0$ 處）出現了一排虛線般的亮點——老師說明這正是後續要探討的非線性產物（cross term），將於下集詳細解釋來源。

---

## 5. 四個解析範例：驗證 WDF 的理想時頻分布

[▶ 21:26](https://youtu.be/_0I4DP8jhsI?t=1286) 接下來透過四個基本訊號的解析計算（`TFW5.pdf` pp. 144–145、`TFW_Write3.pdf` pp. 144–145），從數學上直接看清楚為何 WDF 的清晰度遠勝 STFT。

### 5.1 範例（2）與（1）：複指數訊號與常數訊號

對應講義 `TFW5.pdf` p. 144 與筆跡檔 `TFW_Write3.pdf` p. 144。

#### 先對照 STFT 的表現（`TFW2.pdf` p. 68）

[▶ 22:27](https://youtu.be/_0I4DP8jhsI?t=1347) 若輸入為常數訊號 $x\left(t\right) = 1$：
- **理想時頻分布**：只在 $f = 0$（直流）有能量，其他所有頻率 $f \neq 0$ 皆為 $0$。
- **矩形窗 STFT**：沿縱軸（$f$ 軸）會得到 $\mathrm{sinc}$ 函數（$X\left(t, f\right) = 2B\,\mathrm{sinc}\left(2Bf\right) e^{-j 2\pi f t}$），產生明顯的主瓣擴散與旁瓣震盪。

#### 範例（2）：線性相位複指數 $x\left(t\right) = \exp\left(j 2\pi h t\right)$

[▶ 22:57](https://youtu.be/_0I4DP8jhsI?t=1377) 考慮更一般化的單位振幅、常數頻率訊號（$h$ 為實常數）：

$$
x\left(t\right) = e^{j 2\pi h t}
$$

先算其瞬時頻率：相位 $\phi\left(t\right) = 2\pi h t$，故

$$
f_{\text{inst}}\left(t\right) = \frac{1}{2\pi}\frac{d}{dt}\left(2\pi h t\right) = h
$$

現在一步步代入 WDF 定義式：

1. **求自相關項**（把 $t$ 分別代換為 $t + \dfrac{\tau}{2}$ 與 $t - \dfrac{\tau}{2}$，後者取共軛使 $+j$ 變 $-j$）：
   $$
   W_x\left(t, f\right) = \int_{-\infty}^{\infty} e^{j 2\pi h \left(t + \tau/2\right)} e^{-j 2\pi h \left(t - \tau/2\right)} \cdot e^{-j 2\pi \tau f} \, d\tau
   $$
2. **合併自相關項的指數**（注意 $t$ 彼此相消，只剩下 $\dfrac{\tau}{2} - \left(-\dfrac{\tau}{2}\right) = \tau$）：
   $$
   W_x\left(t, f\right) = \int_{-\infty}^{\infty} e^{j 2\pi h \tau} \cdot e^{-j 2\pi \tau f} \, d\tau
   $$
3. **與傅立葉核合併**：
   $$
   W_x\left(t, f\right) = \int_{-\infty}^{\infty} e^{-j 2\pi \tau \left(f - h\right)} \, d\tau
   $$

#### 關鍵積分公式：`TFW4.pdf` 附錄七 p. 139 公式（1）

[▶ 24:36](https://youtu.be/_0I4DP8jhsI?t=1476) 老師帶領複習工程數學中關於 **Dirac delta function** 的基本積分式（`TFW4.pdf` p. 139，課堂報舊版 p. 119）：

$$
\int_{-\infty}^{\infty} e^{-j 2\pi t f} \, dt = \delta\left(f\right) \qquad \text{（公式 1）}
$$

推廣使用口訣：若 $-j 2\pi t$ 後面乘上的是某個與 $f$ 相關的式子 $\phi\left(f\right)$（在線性情形 $\phi\left(f\right) = f - c$ 下），只要把右式的 $f$ 直接替換為該式即可。

[▶ 26:13](https://youtu.be/_0I4DP8jhsI?t=1573) 回到上式，積分變數是 $\tau$，$-j 2\pi \tau$ 後面接的是 $f - h$，直接套用公式（1）便得到：

$$
W_x\left(t, f\right) = \delta\left(f - h\right)
$$

#### 時頻圖幾何意義

[▶ 27:15](https://youtu.be/_0I4DP8jhsI?t=1635) 在橫軸為 $t$、縱軸為 $f$ 的二維時頻平面上：
- 只有在水平直線 $f = h$（通過點 $\left(0, h\right)$）上，$\delta\left(f - h\right)$ 具有無限大能量；
- 只要 $f \neq h$（即使只偏移極微小量），$W_x\left(t, f\right) = 0$。

因此，不論 $t$ 為何，能量完全鎖定在真實瞬時頻率 $f = h$ 上，完美反映 $x\left(t\right)$ 的時頻特性。

#### 範例（1）：常數訊號 $x\left(t\right) = 1$

[▶ 29:50](https://youtu.be/_0I4DP8jhsI?t=1790) 令範例（2）中的 $h = 0$，即得 $x\left(t\right) = 1$，其 WDF 直接為：

$$
W_x\left(t, f\right) = \delta\left(f\right)
$$

能量完全集中在 $f = 0$（也就是整個 $t$ 軸）上，只要離開 $t$ 軸一點點能量就變為 $0$。對比矩形窗 STFT 產生的 $\mathrm{sinc}$ 震盪，WDF 的結果與理想時頻分布**完全一致**。

---

### 5.2 範例（3）：線性 Chirp 訊號

[▶ 31:22](https://youtu.be/_0I4DP8jhsI?t=1882) 對應講義 `TFW5.pdf` p. 145（課堂報舊版 p. 125）與筆跡檔 `TFW_Write3.pdf` p. 145。考慮相位為二次多項式的訊號：

$$
x\left(t\right) = e^{j 2\pi k t^2}
$$

【課堂討論】[▶ 31:22](https://youtu.be/_0I4DP8jhsI?t=1882)–[▶ 32:25](https://youtu.be/_0I4DP8jhsI?t=1945)
1. 老師問：相位為二次多項式的訊號在訊號處理上稱為什麼函數？同學答出 **chirp function**（老師記下學號加分，並叮嚀這是本課程必知術語）。
2. 老師再問：這個訊號的瞬時頻率是多少？同學答出 $2kt$（記學號加分）。驗證如下：
   $$
   f_{\text{inst}}\left(t\right) = \frac{1}{2\pi}\frac{d}{dt}\left(2\pi k t^2\right) = \frac{4\pi k t}{2\pi} = 2kt
   $$
   可見其瞬時頻率是 $t$ 的一次線性函數。

#### 完整推導（`TFW_Write3.pdf` p. 145）

[▶ 33:36](https://youtu.be/_0I4DP8jhsI?t=2016) 將 $x\left(t\right) = e^{j 2\pi k t^2}$ 代入 WDF 定義：

1. **寫出積分式**（第二項取共軛，故指數加負號）：
   $$
   W_x\left(t, f\right) = \int_{-\infty}^{\infty} e^{j 2\pi k \left(t + \tau/2\right)^2} e^{-j 2\pi k \left(t - \tau/2\right)^2} e^{-j 2\pi \tau f} \, d\tau
   $$
2. **化簡平方差**（[▶ 35:32](https://youtu.be/_0I4DP8jhsI?t=2132) 關鍵一步！$t^2$ 與 $\dfrac{\tau^2}{4}$ 全數消去，只留下對 $\tau$ 的一次項）：
   $$
   \left(t + \frac{\tau}{2}\right)^2 - \left(t - \frac{\tau}{2}\right)^2 = \left(t^2 + t\tau + \frac{\tau^2}{4}\right) - \left(t^2 - t\tau + \frac{\tau^2}{4}\right) = 2t\tau
   $$
3. **合併指數項**：
   $$
   W_x\left(t, f\right) = \int_{-\infty}^{\infty} \exp\left(j 2\pi k \left(2t\tau\right) - j 2\pi \tau f\right) d\tau = \int_{-\infty}^{\infty} e^{-j 2\pi \tau \left(f - 2kt\right)} \, d\tau
   $$
4. **套用 `TFW4.pdf` p. 139 公式（1）**：
   【課堂討論】[▶ 37:26](https://youtu.be/_0I4DP8jhsI?t=2246) 老師請同學直接套用附錄七公式（1），同學答出正確結果：
   $$
   W_x\left(t, f\right) = \delta\left(f - 2kt\right)
   $$

#### 時頻圖幾何意義

[▶ 39:04](https://youtu.be/_0I4DP8jhsI?t=2344)–[▶ 40:16](https://youtu.be/_0I4DP8jhsI?t=2416)
- 當且僅當 $f = 2kt$ 時，$W_x\left(t, f\right)$ 為無限大脈衝；只要 $f$ 與 $2kt$ 有一點點差別，值即為 $0$（⚠️ 逐字稿缺字：[▶ 39:04](https://youtu.be/_0I4DP8jhsI?t=2344) 原字幕誤記「稍微有一點點不一樣大值就會等於 1」，實為「就會等於 $0$」）。
- 在 $\left(t, f\right)$ 平面上，$f = 2kt$ 是一條**通過原點 $\left(0, 0\right)$、斜率為 $2k$ 的斜直線**。
- 這表示不只相位為零次（常數）與一次（複指數）的訊號，連**相位為二次多項式的 chirp 訊號**，WDF 都能毫無模糊地忠實呈現其時變瞬時頻率！

---

### 5.3 範例（4）：單位脈衝訊號與 Dirac Delta 常用性質

[▶ 41:22](https://youtu.be/_0I4DP8jhsI?t=2482) 對應講義 `TFW5.pdf` p. 145、`TFW_Write3.pdf` p. 145 與 `TFW4.pdf` 附錄七 p. 139。現在考慮輸入為 Dirac delta 函數：

$$
x\left(t\right) = \delta\left(t\right)
$$

直接代入 WDF 定義（因 $\delta\left(t\right)$ 為實數函數，取共軛不變）：

$$
W_x\left(t, f\right) = \int_{-\infty}^{\infty} \delta\left(t + \frac{\tau}{2}\right) \cdot \delta\left(t - \frac{\tau}{2}\right) e^{-j 2\pi \tau f} \, d\tau
$$

#### 預備工具：`TFW4.pdf` 附錄七 p. 139 公式（2）、（4）、（5）

[▶ 41:54](https://youtu.be/_0I4DP8jhsI?t=2514) 為了化簡上述兩個 delta 函數的乘積積分，老師先複習工程數學較少深入強調的三條 delta 函數性質（⚠️ 逐字稿缺字：字幕將舊頁碼「119 頁」聽成「129 頁／191 頁／190 頁／19A」，均對應現行 `TFW4.pdf` p. 139）：

1. **公式（2）縮放性質（Scaling property）**：
   $$
   \delta\left(t\right) = \left|a\right| \delta\left(a t\right)
   $$
   - **面積守恆直觀證明**（[▶ 42:24](https://youtu.be/_0I4DP8jhsI?t=2544)）：把 $\delta\left(t\right)$ 視為寬度極窄、總面積恆為 $1$ 的矩形脈衝（例如寬度 $\Delta$、高度 $\dfrac{1}{\Delta}$；【口頭】老師口述示意時以 $[-\Delta, \Delta]$ 與高度 $1/\Delta$ 比喻寬高成反比關係）。將自變數從 $t$ 縮放成 $a t$ 後，脈衝寬度變為原本的 $\dfrac{1}{\left|a\right|}$ 倍；為了保持積分面積仍為 $1$，其高度必須放大為原本的 $\left|a\right|$ 倍，即 $\delta\left(a t\right)$ 的面積只剩 $\dfrac{1}{\left|a\right|}$，因此外面需乘上 $\left|a\right|$（加絕對值以涵蓋 $a < 0$ 的情形）才會等回 $\delta\left(t\right)$。

2. **公式（4）篩選性質 I（Sifting property I，帶積分）**（[▶ 44:00](https://youtu.be/_0I4DP8jhsI?t=2640)）：
   $$
   \int_{-\infty}^{\infty} \delta\left(t - t_0\right) y\left(t, \dots\right) dt = y\left(t_0, \dots\right)
   $$
   積分完直接把函數中的 $t$ 換成 $t_0$。

3. **公式（5）篩選性質 II（Sifting property II，不帶積分）**（[▶ 44:00](https://youtu.be/_0I4DP8jhsI?t=2640)）：
   $$
   \delta\left(t - t_0\right) y\left(t, \dots\right) = \delta\left(t - t_0\right) y\left(t_0, \dots\right)
   $$
   因為 $\delta\left(t - t_0\right)$ 只在 $t = t_0$ 處有值，故乘積中的 $y\left(t\right)$ 可直接代入 $t_0$，但沒有積分符號時 $\delta\left(t - t_0\right)$ 本身仍需保留。

> 【講義補充】`TFW4.pdf` p. 139 另有公式（3）$\int_{-\infty}^{\infty} e^{-j 2\pi t g\left(f\right)} dt = \delta\left(g\left(f\right)\right) = \sum_n \left|g'\left(f_n\right)\right|^{-1} \delta\left(f - f_n\right)$（其中 $f_n$ 為 $g\left(f\right)$ 的零點），本集範例皆屬線性情形 $g'\left(f\right) = 1$，未單獨展開公式（3）。

#### 範例（4）完整推導（`TFW5.pdf` p. 145、`TFW_Write3.pdf` p. 145）

[▶ 45:08](https://youtu.be/_0I4DP8jhsI?t=2708) 逐步套用上述公式：

1. **套用公式（2）（取 $a = 2$）消去分母 $2$**：
   對兩個 delta 函數分別套用 $\delta\left(u\right) = 2\,\delta\left(2u\right)$：
   $$
   \delta\left(t + \frac{\tau}{2}\right) = 2\,\delta\left(2t + \tau\right), \qquad \delta\left(t - \frac{\tau}{2}\right) = 2\,\delta\left(2t - \tau\right)
   $$
   兩者相乘提出係數 $2^2 = 4$：
   $$
   W_x\left(t, f\right) = 4 \int_{-\infty}^{\infty} \delta\left(2t + \tau\right) \cdot \delta\left(2t - \tau\right) e^{-j 2\pi \tau f} \, d\tau
   $$

2. **套用公式（4）（對積分變數 $\tau$ 做篩選）**（[▶ 46:11](https://youtu.be/_0I4DP8jhsI?t=2771)–[▶ 48:13](https://youtu.be/_0I4DP8jhsI?t=2893)）：
   將第一個 delta 寫成 $\delta\left(\tau - \left(-2t\right)\right)$，對應公式（4）中 $\tau_0 = -2t$，其餘項視為
   $$
   y\left(\tau\right) = \delta\left(2t - \tau\right) e^{-j 2\pi \tau f}
   $$
   積分後將 $y\left(\tau\right)$ 中的 $\tau$ 全部代換為 $\tau_0 = -2t$：
   - $2t - \tau \longrightarrow 2t - \left(-2t\right) = 4t$；
   - $e^{-j 2\pi \tau f} \longrightarrow e^{-j 2\pi \left(-2t\right) f} = e^{j 4\pi t f}$。
   
   因此積分消去，得到：
   $$
   W_x\left(t, f\right) = 4\,\delta\left(4t\right) e^{j 4\pi t f}
   $$

3. **再次套用公式（2）（取 $a = 4$）**（[▶ 48:47](https://youtu.be/_0I4DP8jhsI?t=2927)）：
   利用 $4\,\delta\left(4t\right) = \delta\left(t\right)$，化簡為：
   $$
   W_x\left(t, f\right) = \delta\left(t\right) e^{j 4\pi t f}
   $$

4. **套用公式（5）（取 $t_0 = 0$）**（[▶ 49:18](https://youtu.be/_0I4DP8jhsI?t=2958)）：
   將指數中的 $t$ 代入 $t_0 = 0$（得 $e^{0} = 1$），保留 $\delta\left(t\right)$：
   $$
   W_x\left(t, f\right) = \delta\left(t\right) e^{j 4\pi \cdot 0 \cdot f} = \delta\left(t\right)
   $$

#### 關鍵辨析：輸出的 $\delta\left(t\right)$ 和輸入的 $\delta\left(t\right)$ 一樣嗎？

[▶ 49:49](https://youtu.be/_0I4DP8jhsI?t=2989)–[▶ 52:02](https://youtu.be/_0I4DP8jhsI?t=3122) 老師特別提醒：雖然輸入 $x\left(t\right) = \delta\left(t\right)$、輸出 $W_x\left(t, f\right) = \delta\left(t\right)$ 看起來長得一模一樣，但兩者的**維度不同**：

- **輸入 $x\left(t\right) = \delta\left(t\right)$**：是一維函數（只有 $t$ 軸）。
- **輸出 $W_x\left(t, f\right) = \delta\left(t\right)$**：是**二維（2D）時頻分布**（有 $t$ 軸也有 $f$ 軸），只是數值剛好不隨 $f$ 變化！

因此畫在時頻平面上（[▶ 50:58](https://youtu.be/_0I4DP8jhsI?t=3058)）：
- 當 $t = 0$ 時，**無論頻率 $f$ 為何**，$W_x\left(0, f\right)$ 都是無限大——亦即整條垂直的 **$f$ 軸**；
- 當 $t \neq 0$ 時，數值全為 $0$。

**物理意義驗證**（[▶ 51:29](https://youtu.be/_0I4DP8jhsI?t=3089)）：$\delta\left(t\right)$ 在時域上只在 $t = 0$ 瞬間有能量、$t \neq 0$ 皆無能量（⚠️ 逐字稿缺字：原字幕誤記「在 $t$ 等 $1$ 的時候有能壓，$t$ 不等 $1$ 的地方都沒有能壓」，且將「$f$ 軸」聽成「因果軸」），而它的傅立葉轉換 $\mathcal{F}\left\{\delta\left(t\right)\right\} = 1$，在所有頻率 $f \in \left(-\infty, \infty\right)$ 上均勻有值。所以集中在整個 $f$ 軸（$t = 0$）的垂直線，正是最理想的時頻分布！（相較之下，`TFW2.pdf` p. 68 的矩形窗 STFT 會把 $\delta\left(t\right)$ 擴散到 $-B < t < B$ 的寬帶上。）

### 5.4 本節小結與下集預告

[▶ 52:02](https://youtu.be/_0I4DP8jhsI?t=3122) 綜觀這四個範例——$x\left(t\right) = 1$、$e^{j 2\pi h t}$、線性 chirp $e^{j 2\pi k t^2}$、$\delta\left(t\right)$——WDF 得到的時頻分布全都完美貼合理想瞬時頻率或脈衝位置，清晰度遠高於 STFT 與 Gabor Transform。

但任何工具既有優點就必有缺點：老師預告下一節課將深入剖析 WDF 的**缺點與限制**（尤其是來自非線性的交叉項 cross-term 問題與數位實作困難），說明為何 WDF 並不能在所有場合全面取代 STFT。

（[▶ 53:04](https://youtu.be/_0I4DP8jhsI?t=3184) 宣布休息 10 分鐘，本集結束。）

---

## 6. 一頁速查表

### WDF 定義與相關運算子（`TFW5.pdf` pp. 140–141, 143）

| 名稱 | 公式 | 關鍵一步／物理意義 |
|---|---|---|
| WDF 時域定義（$f$ 版） | $W_x\left(t, f\right) = \int_{-\infty}^{\infty} x\left(t + \dfrac{\tau}{2}\right) x^*\left(t - \dfrac{\tau}{2}\right) e^{-j 2\pi \tau f} \, d\tau$ | 對訊號自相關函數沿 $\tau$ 軸做 FT；非線性運算，可突破 STFT 的測不準原理清晰度限制 |
| WDF 時域定義（$\omega$ 版） | $W_x\left(t, \omega\right) = \int_{-\infty}^{\infty} x\left(t + \dfrac{\tau}{2}\right) x^*\left(t - \dfrac{\tau}{2}\right) e^{-j \omega \tau} \, d\tau$ | 以角頻率 $\omega = 2\pi f$ 取代 $f$，國際文獻常用 |
| WDF 頻域定義（$f$ 版） | $W_x\left(t, f\right) = \int_{-\infty}^{\infty} X\left(f + \dfrac{\eta}{2}\right) X^*\left(f - \dfrac{\eta}{2}\right) e^{j 2\pi \eta t} \, d\eta$ | 先求 $X\left(f\right)$，對頻譜自相關函數沿 $\eta$ 軸做 IFT（指數為 $+j$） |
| 隨機程序與 PSD 關係 | $E\!\left[W_x\left(t, f\right)\right] = \text{PSD of } x\left(t\right)$ | 自相關函數的傅立葉轉換即功率頻譜密度（`TFW_Write3.pdf` p. 140） |
| 訊號自相關函數 | $C_x\left(t, \tau\right) = x\left(t + \dfrac{\tau}{2}\right) x^*\left(t - \dfrac{\tau}{2}\right)$ | $\text{FT}_{\tau \to f}\!\left\{C_x\right\} = W_x\left(t, f\right)$；$\text{FT}_{t \to \eta}\!\left\{C_x\right\} = A_x\left(\tau, \eta\right)$ |
| 頻譜自相關函數 | $S_x\left(\eta, f\right) = X\left(f + \dfrac{\eta}{2}\right) X^*\left(f - \dfrac{\eta}{2}\right)$ | $\text{IFT}_{\eta \to t}\!\left\{S_x\right\} = W_x\left(t, f\right)$；$\text{IFT}_{f \to \tau}\!\left\{S_x\right\} = A_x\left(\tau, \eta\right)$ |
| 模糊函數（AF） | $A_x\left(\tau, \eta\right) = \int_{-\infty}^{\infty} x\left(t + \dfrac{\tau}{2}\right) x^*\left(t - \dfrac{\tau}{2}\right) e^{-j 2\pi t \eta} \, dt$ | 對 $A_x\left(\tau, \eta\right)$ 做 $\text{FT}_{\tau \to f}$ 與 $\text{IFT}_{\eta \to t}$ 可回推 $W_x\left(t, f\right)$ |

### Dirac Delta Function 常用公式（`TFW4.pdf` 附錄七 p. 139）

| 編號 | 公式 | 關鍵推導直覺／本集用途 |
|---|---|---|
| 公式（1） | $\int_{-\infty}^{\infty} e^{-j 2\pi t f} \, dt = \delta\left(f\right)$ | 凡 $-j 2\pi \tau$ 後面接線性項（如 $f - h$ 或 $f - 2kt$），直接代入 $\delta\left(\cdot\right)$ |
| 公式（2） | $\delta\left(t\right) = \left|a\right| \delta\left(a t\right)$ | 寬度縮為 $1/\left|a\right|$ 倍，高度需乘 $\left|a\right|$ 以保面積為 $1$；用來消去 $\tau/2$ 分母與還原 $4\delta\left(4t\right)$ |
| 公式（4） | $\int_{-\infty}^{\infty} \delta\left(t - t_0\right) y\left(t, \dots\right) dt = y\left(t_0, \dots\right)$ | 帶積分之篩選性質；將積分變數全部換為 $\tau_0 = -2t$ |
| 公式（5） | $\delta\left(t - t_0\right) y\left(t, \dots\right) = \delta\left(t - t_0\right) y\left(t_0, \dots\right)$ | 不帶積分之篩選性質；保留 $\delta\left(t\right)$ 並令 $e^{j4\pi t f}\big|_{t=0} = 1$ |

### 四個解析範例彙總（`TFW5.pdf` pp. 144–145）

| 範例 | 輸入訊號 $x\left(t\right)$ | WDF 結果 $W_x\left(t, f\right)$ | 關鍵化簡一步 | 時頻圖幾何形狀 |
|---|---|---|---|---|
| （1） | $1$ | $\delta\left(f\right)$ | 取範例（2）中 $h = 0$ | 整個 $t$ 軸（$f = 0$） |
| （2） | $e^{j 2\pi h t}$ | $\delta\left(f - h\right)$ | $\left(t+\frac{\tau}{2}\right)-\left(t-\frac{\tau}{2}\right)=\tau$ 消去 $t$，套公式（1） | 水平直線 $f = h$ |
| （3） | $e^{j 2\pi k t^2}$ | $\delta\left(f - 2kt\right)$ | $\left(t+\frac{\tau}{2}\right)^2-\left(t-\frac{\tau}{2}\right)^2=2t\tau$ 消去 $t^2,\tau^2$，套公式（1） | 過原點斜直線 $f = 2kt$ |
| （4） | $\delta\left(t\right)$ | $\delta\left(t\right)$（2D 分布） | 公式（2）提出 $4$ → 公式（4）代 $\tau=-2t$ → 公式（2）→ 公式（5）代 $t=0$ | 整個 $f$ 軸（$t = 0$） |

---

## 7. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| WDF 的非線性與 $\cos\left(2\pi t\right)$ 中間亮點（cross term 預告） | 第 12 集（`TFW5.pdf` V-C, V-D pp. 146–151）正式推導非線性交叉項、比較各類訊號模擬，並進入 WDF 性質與數位實作（V-E） |
| 模糊函數 $A_x\left(\tau, \eta\right)$ 與 $C_x \to A_x \to W_x$ 轉換路徑 | Ch. VI（`TFW6.pdf`）**Cohen's Class Time-Frequency Distribution**：在模糊函數域乘上二維核函數 $\Phi\left(\tau, \eta\right)$ 來壓抑交叉項 |
| WDF 與 Gabor Transform 各自的優缺點對比 | Ch. VII（`TFW7.pdf`）**Gabor-Wigner Transform (GWT)** 結合兩者以同時兼顧高清晰度與無交叉項 |
| 訊號自相關中二次相位差消去 $t^2, \tau^2$（僅對二次相位完美） | Ch. VII（`TFW7.pdf`）更高次相位訊號（如三次相位）需改用 Polynomial Wigner Distribution 等進階方法 |

---

## 附：本集一句話總結

> **Wigner Distribution Function 不對訊號直接加窗做傅立葉轉換，而是對訊號（或頻譜）的自相關函數做（反）傅立葉轉換，藉此打破測不準原理對 STFT 的清晰度瓶頸，讓常數、複指數、線性 chirp 與脈衝訊號都能呈現出極度銳利的理想時頻分布。**

---

*筆記依據丁建均教授「時頻分析與小波轉換」10/11-2 錄影逐字稿（whisper large-v3-turbo，53:17）與講義 `TFW5.pdf`、`TFW_Write3.pdf`、`TFW4.pdf`（並對照 `TFW1.pdf`、`TFW2.pdf`、`TFW3.pdf`）整理。*
