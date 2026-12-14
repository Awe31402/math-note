---
course: 時頻分析與小波轉換（臺大電機系，丁建均）
episode: 17
lecture: 10/25-1（第七週第一節）
date: 10/25
video: https://youtu.be/t5acXZLcrOE
notes: 講義 `TFW6.pdf`（VI. Other Time Frequency Distributions）pp. 177, 180–193, 199, 206（筆跡檔 `TFW_Write3.pdf` pp. 143, 181–193）；回顧 `TFW5.pdf` pp. 141, 143, 147, 150, 168–174、`TFW4.pdf` p. 139
---

# 第 17 集 · 10/25-1：Cohen's Class 核函數、限制與修正型維格納分布（Type I & II） [▶ 影片](https://youtu.be/t5acXZLcrOE)

← 上一集：[16](16-cohens-class-and-ambiguity-function.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[18](18-polynomial-wdf-and-gabor-wigner-transform.md) →

> **課程**：時頻分析與小波轉換（Time-Frequency Analysis and Wavelet Transform），臺大電機系 — 第 17 集
> **講者**：丁建均教授
> **來源**：YouTube 錄影逐字稿（43:41，whisper large-v3-turbo）＋ 講義 `TFW6.pdf` pp. 177, 180–193, 199, 206、`TFW_Write3.pdf` pp. 143, 181–193、`TFW5.pdf` pp. 141, 143, 147, 150, 168–174、`TFW4.pdf` p. 139
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【課堂討論】` 講者提問、學生回答
> - `【講義補充】` 講義或筆跡檔有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「時頻分析」常聽成「詩皮分析／實力分析／實名分析／時評分布」，「STFT（Short-Time Fourier Transform）」聽成「修太、弗里恩純鳳／胸太弗利爾傳統／修泰夫妮純不」，「Gabor transform」聽成「Gaber 傳統／Gator」，「WDF（Wigner distribution function）」聽成「韋格拉分布／偉格納分布／偽格納分布」，「Cohen's class distribution」聽成「Cohen-Fast-Dich-Ducing／Cohent Plus／Cohair Plus／Cocaine Plus／Covet Parts／可佩克拉斯／鵝佩爾巴士／國配化石／火配 520／國面化學」，「Ambiguity function」聽成「Antiguity-Busher／Ebicure Dibanch／Envigure Devention／MQ 運行／Ampiculti 班寫」，「auto-term」聽成「歐多頓／奧多特／Ototum／Portotin」，「cross-term」聽成「Coshton／托斯特／口誠症／投資坦／頭齒症／國時症／佛神」，「auto-correlation function」聽成「Auto-Croversing-8 群／Auto-Coalition-Busher／Otocoretic Baggio」，「low-pass mask」聽成「Low-Path-Maste／洛帕斯梅斯克」，「passband / stopband」聽成「x-band／Hastbank／expanning／hp／stab」，「Choi-Williams」聽成「9510／90／修理理／邱無依林」，「Cone-Shape」聽成「Fonchamp／空缺和／空縮／瘋穴」，「sinc function」聽成「Sik／shake／性格番群」，「rectangular / elliptical mask」聽成「天加 mask／MBL／Eleven」，「$\tau$、$\eta$」聽成「操／濤／高、EY／Dta／伊塔／浴塔」，「phase」聽成「費死／貝子」，「real」聽成「育兒／綠耳／月兒」，「conjugate symmetric」聽成「共二／共惡對稱／動惡對稱／風格對稱」，「modified WDF」聽成「單的版的維格納／Multiphy 的維格納／阿德牌的維格納」，並於兩段板書靜默處（`16:13`、`42:15`）出現幻覺字幕「法定人數不足」「感謝觀看」。以下正文一律依講義還原為正確術語，關鍵數值或名詞誤差另於段落內標註。

> 本集承接第 16 集的 **Cohen's class distribution**，先從模糊函數（ambiguity function）與流程路徑圖系統整理其**優點與三大限制**（約三倍運算量、近距離分量去交叉項與自項品質的取捨、無法消除三次以上多項式相位的交叉項），接著透過傅立葉轉換的共軛對稱性質引導思考「Cohen's class 輸出為實數」的條件，並比較 **Rectangular／Circular、Choi-Williams、Cone-Shape** 等經典核函數的優劣；後半堂轉入**修正型維格納分布（Modified WDF）**的 **Type I（時域加窗）**與 **Type II（頻域加窗）**，以模糊平面上的垂直／水平帶狀遮罩對照兩者如何分別消除時間分離與頻率分離的交叉項，並以 $x\left(t\right) = \cos\!\left(2\pi t\right)$ 實算窗寬條件。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 開場回顧：STFT 與 WDF 的取捨，以及 Cohen's Class 的核心機制](#1-開場回顧stft-與-wdf-的取捨以及-cohens-class-的核心機制)
  - [1.1 STFT／Gabor 與 WDF 的優缺點取捨](#11-stftgabor-與-wdf-的優缺點取捨)
  - [1.2 從路徑圖回顧模糊函數（Ambiguity Function）與低通遮罩](#12-從路徑圖回顧模糊函數ambiguity-function與低通遮罩)
  - [1.3 雙分量模擬對比](#13-雙分量模擬對比)
- [2. Cohen's Class Distribution 的三大缺點與限制](#2-cohens-class-distribution-的三大缺點與限制)
  - [2.1 缺點一：運算量約為 WDF 的三倍](#21-缺點一運算量約為-wdf-的三倍)
  - [2.2 缺點二：兩分量距離太近時無法去交叉項（Auto-Term 品質與去交叉項的取捨）](#22-缺點二兩分量距離太近時無法去交叉項auto-term-品質與去交叉項的取捨)
  - [2.3 缺點三：無法解決單一分量三次以上多項式相位的交叉項](#23-缺點三無法解決單一分量三次以上多項式相位的交叉項)
- [3. 課堂思考與作業提示：何時 Cohen's Class 的結果必為實數？](#3-課堂思考與作業提示何時-cohens-class-的結果必為實數)
- [4. 各種常見的 Cohen's Class 核函數（Kernels / Masks）](#4-各種常見的-cohens-class-核函數kernels--masks)
  - [4.1 理想低通遮罩：矩形與圓形／橢圓形（Rectangular / Circular）](#41-理想低通遮罩矩形與圓形橢圓形rectangular--circular)
  - [4.2 Choi-Williams Distribution（1989）](#42-choi-williams-distribution1989)
  - [4.3 Cone-Shape Distribution（Zhao-Atlas-Marks, 1990）](#43-cone-shape-distributionzhao-atlas-marks-1990)
  - [4.4 實務比較：為何矩形／圓形遮罩往往比 Choi-Williams 與 Cone-Shape 更常用？](#44-實務比較為何矩形圓形遮罩往往比-choi-williams-與-cone-shape-更常用)
- [5. 修正型維格納分布（Modified WDF）——Type I（時域加窗）](#5-修正型維格納分布modified-wdftype-i時域加窗)
  - [5.1 定義與兩大優點（減少計算量、消除時間分離的交叉項）](#51-定義與兩大優點減少計算量消除時間分離的交叉項)
  - [5.2 為什麼時間差大於 B 就能去交叉項？（數學與位移雙重視角）](#52-為什麼時間差大於-b-就能去交叉項數學與位移雙重視角)
  - [5.3 從模糊平面看 Type I 的等效遮罩與侷限](#53-從模糊平面看-type-i-的等效遮罩與侷限)
- [6. 修正型維格納分布（Modified WDF）——Type II（頻域加窗）](#6-修正型維格納分布modified-wdftype-ii頻域加窗)
  - [6.1 回顧 WDF 的第二種計算法：頻譜自相關函數](#61-回顧-wdf-的第二種計算法頻譜自相關函數)
  - [6.2 Type II 定義、優點與模糊平面等效遮罩](#62-type-ii-定義優點與模糊平面等效遮罩)
  - [6.3 Type I、Type II 與 Cohen's Class 綜合比較](#63-type-itype-ii-與-cohens-class-綜合比較)
  - [6.4 課堂實例：以 Type II 消除 cos(2πt) 的交叉項](#64-課堂實例以-type-ii-消除-cos2πt-的交叉項)
- [7. 一頁速查表](#7-一頁速查表)
- [8. 與後續集數的連結](#8-與後續集數的連結)

---

## 0. 這堂課要做什麼

> 註：錄影年份的舊版講義頁碼比現行新版少約 20–23 頁（例如課堂口頭報的舊版 p. 119、121、170、171 分別對應新版 `TFW4.pdf` p. 139、`TFW5.pdf` pp. 141, 143、`TFW6.pdf` p. 193；其中新版 `TFW6.pdf` 已將 Modified Form I 與 II 合併於 p. 193）。下表一律以現行講義頁碼標示。

| 主題 | 影片 | 講義 |
|---|---|---|
| 回顧 STFT／WDF 取捨與 Cohen's Class 機制 | [▶ 00:00](https://youtu.be/t5acXZLcrOE?t=0) | `TFW6.pdf` pp. 177, 180–185, 188；`TFW5.pdf` pp. 143, 147, 150 |
| Cohen's Class 三大缺點與限制 | [▶ 07:34](https://youtu.be/t5acXZLcrOE?t=454) | `TFW6.pdf` pp. 182, 184, 190, 199；`TFW_Write3.pdf` pp. 143, 184 |
| 作業思考提示：Cohen's Class 為實數的條件 | [▶ 13:54](https://youtu.be/t5acXZLcrOE?t=834) | `TFW6.pdf` p. 206 Property (7)；`TFW_Write3.pdf` p. 143；`TFW4.pdf` p. 139 |
| 常見 Cohen's Class 核函數（Rectangular、Circular、Choi-Williams、Cone-Shape） | [▶ 19:20](https://youtu.be/t5acXZLcrOE?t=1160) | `TFW6.pdf` pp. 185–189 |
| Modified WDF Type I（時域加窗） | [▶ 25:11](https://youtu.be/t5acXZLcrOE?t=1511) | `TFW6.pdf` p. 193；回顧 `TFW5.pdf` pp. 168–174 |
| Modified WDF Type II（頻域加窗）與實例計算 | [▶ 34:39](https://youtu.be/t5acXZLcrOE?t=2079) | `TFW6.pdf` p. 193；`TFW_Write3.pdf` pp. 182, 193；回顧 `TFW5.pdf` pp. 141, 143, 147 |

---

## 1. 開場回顧：STFT 與 WDF 的取捨，以及 Cohen's Class 的核心機制

### 1.1 STFT／Gabor 與 WDF 的優缺點取捨

[▶ 00:00](https://youtu.be/t5acXZLcrOE?t=0)

進入本章（`TFW6.pdf` p. 177）各種新型時頻分布前，老師先複習前兩大類方法的根本取捨（tradeoff）：

- **短時距傅立葉轉換（Short-Time Fourier Transform, STFT）與加伯轉換（Gabor transform）**：
  - **優點**：線性轉換，**完全避免交叉項（cross-term）**。
  - **缺點**：**清晰度（clarity）較差**，時頻圖中能量在瞬時頻率（instantaneous frequency）附近會有明顯發散。
- **維格納分布（Wigner Distribution Function, WDF）**：
  - **優點**：**清晰度極高**，能量高度集中在瞬時頻率軌跡上。
  - **缺點**：非線性（二次型）轉換，不同訊號分量之間會產生虛假的 **cross-term**（例如 `TFW5.pdf` p. 147 的 $x\left(t\right) = \cos\!\left(2\pi t\right)$ 或 p. 150 的雙分量 chirp）。

`TFW6.pdf` p. 177 列出理想時頻分析的四大需求：
1. **高清晰度（higher clarity）** $\longleftrightarrow$ *tradeoff* $\longleftrightarrow$ 2. **避免交叉項（avoid cross-term）**
3. **較少計算時間（less computation time）**
4. **良好的數學性質（good mathematical properties）**

接下來的章節將陸續介紹多種試圖兼顧「無交叉項」與「高清晰度」的時頻分布方法。

> ⚠️ 待確認：[▶ 01:32](https://youtu.be/t5acXZLcrOE?t=92) 老師口頭提到「這些時頻分析的方法都在我們這張表上面會出現」，現行 `TFW6.pdf` p. 177 僅列出四大需求而無方法總表（p. 189 僅為 Cohen's class 核函數表），課堂畫面當下投影的總表內容無法從現行講義確認。

### 1.2 從路徑圖回顧模糊函數（Ambiguity Function）與低通遮罩

[▶ 02:04](https://youtu.be/t5acXZLcrOE?t=124)

對照 `TFW5.pdf` p. 143 與筆跡檔 `TFW_Write3.pdf` p. 143 的轉換路徑圖，比較 WDF 與 **Cohen's class distribution** 的計算流程：

1. **原始 WDF（直接路徑）**：先計算訊號自相關函數（signal auto-correlation function）
   $$
   C_x\left(t, \tau\right) = x\!\left(t + \frac{\tau}{2}\right) x^*\!\left(t - \frac{\tau}{2}\right)
   $$
   再直接沿 $\tau$ 軸做傅立葉轉換（$\mathrm{FT}_{\tau \to f}$）即得 $W_x\left(t, f\right)$。
2. **Cohen's Class Distribution（間接路徑，`TFW6.pdf` p. 184）**：
   - **步驟一**：算出 $C_x\left(t, \tau\right)$ 後，改先沿 **$t$ 軸**做傅立葉轉換（$\mathrm{FT}_{t \to \eta}$），得到**模糊函數（ambiguity function, AF）**：
     $$
     A_x\left(\tau, \eta\right) = \int_{-\infty}^{\infty} x\!\left(t + \frac{\tau}{2}\right) x^*\!\left(t - \frac{\tau}{2}\right) e^{-j 2\pi t \eta}\,dt
     $$
     （ambiguity 意為「模糊不清」，$A_x\left(\tau, \eta\right)$ 本身不是時頻分布，但若直接對它沿 $\eta$ 軸做反傅立葉轉換 $\mathrm{IFT}_{\eta \to t}$、再沿 $\tau$ 軸做正傅立葉轉換 $\mathrm{FT}_{\tau \to f}$，就會完全還原回原始的 $W_x\left(t, f\right)$。）
   - **步驟二**：在 $\left(\tau, \eta\right)$ 模糊平面上乘上一個二維遮罩／核函數（mask / kernel）$\Phi\left(\tau, \eta\right)$（選取為**低通遮罩 low-pass mask**）。
   - **步驟三**：再沿 $\eta$ 軸做 $\mathrm{IFT}_{\eta \to t}$、沿 $\tau$ 軸做 $\mathrm{FT}_{\tau \to f}$，得到 Cohen's class distribution：
     $$
     C_x\left(t, f\right) = \int_{-\infty}^{\infty}\int_{-\infty}^{\infty} A_x\left(\tau, \eta\right)\Phi\left(\tau, \eta\right) \exp\!\left(j 2\pi \left(\eta t - \tau f\right)\right)\,d\eta\,d\tau
     $$
     當 $\Phi\left(\tau, \eta\right) \equiv 1$ 時，即退化回原始 WDF。

【課堂討論】[▶ 03:36](https://youtu.be/t5acXZLcrOE?t=216) **為何要在模糊函數平面乘上低通遮罩 $\Phi\left(\tau, \eta\right)$？**

承接第 16 集的雙分量高斯訊號分析（`TFW6.pdf` pp. 180–183）：
- **自項（auto-term）永遠集中在原點附近**：對任一分量 $x_k\left(t\right) = \exp\!\left(-\alpha_k \pi\left(t - t_k\right)^2 + j 2\pi f_k t\right)$，其模糊函數為
  $$
  A_{x_k}\left(\tau, \eta\right) = \sqrt{\frac{1}{2\alpha_k}}\exp\!\left[-\pi\left(\frac{\alpha_k \tau^2}{2} + \frac{\eta^2}{2\alpha_k}\right)\right]\exp\!\left[j 2\pi \left(f_k \tau - t_k \eta\right)\right]
  $$
  只看振幅大小 $\left|A_{x_k}\left(\tau, \eta\right)\right|$ 時，不論中心位置 $t_k$、中心頻率 $f_k$ 或寬度參數 $\alpha_k$ 為何（$t_k, f_k$ 只出現在後面的相位因子），最大值永遠位於原點 $\left(\tau, \eta\right) = \left(0, 0\right)$。
- **交叉項（cross-term）永遠遠離原點**：當 $\alpha_1 = \alpha_2 = \alpha_\mu$ 時，兩分量間的交叉項 $A_{x_1 x_2}\left(\tau, \eta\right)$ 與 $A_{x_2 x_1}\left(\tau, \eta\right)$ 之振幅最大值分別位於 $\left(t_d, f_d\right)$ 與 $\left(-t_d, -f_d\right)$，其中：
  $$
  t_d = t_1 - t_2 \quad\text{（兩分量的時間差）}, \qquad f_d = f_1 - f_2 \quad\text{（兩分量的頻率差）}
  $$
- **低通遮罩的功效**：只要設計一個在原點附近 $\Phi\left(\tau, \eta\right) \approx 1$（通帶 passband）、遠離原點 $\Phi\left(\tau, \eta\right) \approx 0$（阻帶 stopband）的低通遮罩，相乘後就能把集中在原點的 auto-term 保留下來，並將遠離原點的 cross-term 濾除。

### 1.3 雙分量模擬對比

[▶ 05:49](https://youtu.be/t5acXZLcrOE?t=349)

以 `TFW5.pdf` p. 150 與 `TFW6.pdf` p. 188 的雙分量訊號 $f\left(t\right) = s\left(t\right) + r\left(t\right)$ 為例：
- **WDF**（`TFW5.pdf` p. 150）：兩個分量中間出現大片劇烈振盪的 cross-term。
- **Cohen's class**（`TFW6.pdf` p. 188，Cone-Shape distribution，$\alpha = 1$）：兩分量的時頻軌跡位置精準呈現，中間的 cross-term 幾乎完全消失；且因為其結構本質上與 WDF 相同（僅在 AF 平面多乘低通遮罩），**清晰度與能量集中度明顯優於 STFT／Gabor**。

---

## 2. Cohen's Class Distribution 的三大缺點與限制

[▶ 07:34](https://youtu.be/t5acXZLcrOE?t=454)

既然 Cohen's class 能同時兼顧高清晰度與抑制交叉項，為什麼實務上不是所有問題都直接用它？本節整理其三大缺點與限制（對應 `TFW6.pdf` pp. 184, 190, 199 與 `TFW_Write3.pdf` pp. 143, 184）。

### 2.1 缺點一：運算量約為 WDF 的三倍

【課堂討論】[▶ 07:34](https://youtu.be/t5acXZLcrOE?t=454)

對照 `TFW_Write3.pdf` p. 143 的運算流程圖：
- **原始 WDF**：算出 $C_x\left(t, \tau\right)$ 後，只需沿 $\tau$ 軸做 **1 次**傅立葉轉換（$\mathrm{FT}_{\tau \to f}$）。
- **Cohen's Class**：算出 $C_x\left(t, \tau\right)$ 後，必須先沿 $t$ 軸做 **1 次**正向傅立葉轉換（$\mathrm{FT}_{t \to \eta}$）得到 $A_x\left(\tau, \eta\right)$；乘上 $\Phi\left(\tau, \eta\right)$ 後，還得再沿 $\eta$ 軸做 **1 次**反傅立葉轉換（$\mathrm{IFT}_{\eta \to t}$）以及沿 $\tau$ 軸做 **1 次**正傅立葉轉換（$\mathrm{FT}_{\tau \to f}$）。

因此，Cohen's class 總計需要執行 **3 次**傅立葉轉換，計算量幾乎是原始 WDF 的 **3 倍**。實務上若有其他運算更便宜且能避免交叉項的方法，不一定會首選 Cohen's class。

> 【講義補充】`TFW6.pdf` p. 190 亦指出 Cohen's class 相較原始 WDF 會喪失部分良好的數學性質；`TFW6.pdf` pp. 191–192（VI-A-5）則提供兩種加速實作的化簡法（利用 $\Phi\left(\tau, \eta\right)$ 的有限支撐縮小積分範圍，以及事先對 $\eta$ 積分算出與輸入無關的 $\Psi\left(\tau, t\right) = \int_{-B}^{B}\Phi\left(\tau, \eta\right)e^{j2\pi\eta t}\,d\eta$ 以消去一層積分），本集課堂未展開講解。

### 2.2 缺點二：兩分量距離太近時無法去交叉項（Auto-Term 品質與去交叉項的取捨）

【課堂討論】[▶ 08:39](https://youtu.be/t5acXZLcrOE?t=519)

Cohen's class 並不能百分之百去除所有的交叉項。假設兩個訊號分量在時間上的距離 $t_d = t_1 - t_2$ 與頻率上的距離 $f_d = f_1 - f_2$ 都非常小，導致交叉項中心 $\left(t_d, f_d\right)$ **落入低通遮罩 $\Phi\left(\tau, \eta\right)$ 的通帶內部**，此時低通遮罩就無法把它濾除。

[▶ 10:14](https://youtu.be/t5acXZLcrOE?t=614) **那為何不把低通遮罩的範圍縮到極小？**
- 因為 auto-term 並非集中在面積為零的單一點 $\left(0, 0\right)$，它在原點附近仍有相當寬度的支撐範圍。
- 這造成 `TFW6.pdf` p. 190 所述的根本取捨（tradeoff）：
  - **遮罩取太小** $\implies$ 會裁切並**破壞 auto-term**（清晰度變差、波形失真）；
  - **遮罩取太大** $\implies$ **濾除 cross-term 的能力下降**。

### 2.3 缺點三：無法解決單一分量三次以上多項式相位的交叉項

【課堂討論】[▶ 11:17](https://youtu.be/t5acXZLcrOE?t=677)

WDF 並非只有在「兩個以上分量」時才會產生交叉項——即使訊號只有**單一分量**，只要其相位 $\phi\left(t\right)$ 是**三次以上的多項式**（亦即形如 $\exp\!\left(j t^n\right),\ n \ge 3$，`TFW_Write3.pdf` p. 184 紅字註記），就會產生內部交叉項：
- 當相位為三次以上多項式時，瞬時頻率 $f_{\text{inst}}\left(t\right) = \dfrac{\phi'\left(t\right)}{2\pi}$ 為**二次以上多項式**；
- 瞬時頻率在時頻平面上不再是一條直線，而是**彎曲的曲線**；
- 曲線的不同段落彼此之間會形成交叉項，填滿在曲線彎折的凹側內部。

[▶ 12:54](https://youtu.be/t5acXZLcrOE?t=774) **實例驗證（`TFW6.pdf` p. 199）**：考慮相位為**四次多項式**（瞬時頻率為**三次多項式**）的單分量訊號：
$$
x\left(t\right) = \exp\!\left(j\left(t - 5\right)^4 - j 5\pi\left(t - 5\right)^2\right)
$$
比較四種時頻分析結果（`TFW6.pdf` p. 199）：
1. **Gabor Transform（$\sigma = 2.5$）**：呈現平滑清楚的 N 字形三次多項式瞬時頻率曲線，無 cross-term（但軌跡較寬）。
2. **WDF**：曲線內部完全亂成一團，佈滿強烈交叉項，甚至反客為主讓真正的 auto-term 變得模糊不清。
3. **Cohen's Class Distribution**：雖然比 WDF 稍微好一點（外圍曲線輪廓較可見），但曲線彎折的內部依然殘留大片明顯的橫紋交叉項。

> ⚠️ 逐字稿缺字：[▶ 13:24](https://youtu.be/t5acXZLcrOE?t=804) 原字幕誤記「那如果我們用偉格納的話呢，雖然跟偉格納比起來會好一點」，前者應為「Cohen's class」（對照 `TFW6.pdf` p. 199 左下圖為 Cohen's Class Distribution，且緊接著下一句老師明確總結「所以說 Cohen's class 它是沒有辦法解決當我們 phase 是三次以上多項式所造成的 cross-term」）。

因此，Cohen's class **只能解決「多分量且彼此相距不太近」的交叉項**，對於「距離過近的雙分量」與「單分量三次以上多項式相位」兩類交叉項皆力有未逮。（圖中第四張 `Proposed GPWS` 將於第 18 集介紹。）

---

## 3. 課堂思考與作業提示：何時 Cohen's Class 的結果必為實數？

[▶ 13:54](https://youtu.be/t5acXZLcrOE?t=834)

【口頭】老師提到本次作業中有一道較需要動腦的題目：

> **問題**：在什麼樣的條件下，Cohen's class distribution $C_x\left(t, f\right)$ 會保證是一個**實數函數（real function）**？

（老師說明此題只要推論合理，助教批改時會從寬給分；以下僅記錄課堂給出的思考引導，不代寫完整作業解答。）

【課堂討論】[▶ 15:28](https://youtu.be/t5acXZLcrOE?t=928) **引導工具：傅立葉轉換輸出為實數的條件**（`TFW6.pdf` p. 206，附錄九 Property (7)）：
- 若一個一維函數滿足**共軛對稱（conjugate symmetry）**：
  $$
  g\left(t\right) = g^*\left(-t\right)
  $$
  則其傅立葉轉換 $G\left(f\right) = \mathrm{FT}\!\left[g\left(t\right)\right]$ 必為**實數**。

[▶ 17:47](https://youtu.be/t5acXZLcrOE?t=1067) **先看原始 WDF 為何必定是實數**（`TFW_Write3.pdf` p. 143 紅字註記）：
- WDF 是將訊號自相關函數 $C_x\left(t, \tau\right) = x\!\left(t + \tau/2\right) x^*\!\left(t - \tau/2\right)$ 沿 $\tau$ 軸做傅立葉轉換。
- 將 $\tau$ 換成 $-\tau$，檢查對 $\tau$ 的共軛對稱性：
  $$
  C_x\left(t, -\tau\right) = x\!\left(t - \frac{\tau}{2}\right) x^*\!\left(t + \frac{\tau}{2}\right) = \left[x\!\left(t + \frac{\tau}{2}\right) x^*\!\left(t - \frac{\tau}{2}\right)\right]^* = C_x^*\left(t, \tau\right)
  $$
  因為對任意訊號 $x\left(t\right)$ 皆恆滿足 $C_x\left(t, \tau\right) = C_x^*\left(t, -\tau\right)$，故 $W_x\left(t, f\right)$ 永遠是實數。

**延伸至 Cohen's Class 的思考方向**：
- Cohen's class distribution
  $$
  C_x\left(t, f\right) = \int_{-\infty}^{\infty}\int_{-\infty}^{\infty} \left[A_x\left(\tau, \eta\right)\Phi\left(\tau, \eta\right)\right] e^{j 2\pi \left(\eta t - \tau f\right)}\,d\eta\,d\tau
  $$
  同樣可視為對乘積 $A_x\left(\tau, \eta\right)\Phi\left(\tau, \eta\right)$ 進行二維傅立葉轉換（沿 $\eta$ 軸做 IFT、沿 $\tau$ 軸做 FT）。
- 因此可循相同思路：先檢查 $A_x\left(\tau, \eta\right)$ 在 $\left(\tau, \eta\right)$ 變號時的共軛對稱關係，進而推導遮罩 $\Phi\left(\tau, \eta\right)$ 必須滿足何種對稱條件，才能使整體轉換對象滿足共軛對稱、確保 $C_x\left(t, f\right)$ 恆為實數。

【口頭】[▶ 19:20](https://youtu.be/t5acXZLcrOE?t=1160) 老師另提醒，本次作業的其他題目有的需參考舊版講義 p. 119（即新版 `TFW4.pdf` p. 139「附錄七：和 Dirac Delta Function 相關的常用公式」）。

---

## 4. 各種常見的 Cohen's Class 核函數（Kernels / Masks）

[▶ 19:20](https://youtu.be/t5acXZLcrOE?t=1160)

設計 Cohen's class 的關鍵在於挑選合適的二維低通核函數 $\Phi\left(\tau, \eta\right)$（`TFW6.pdf` pp. 185–189）：當 $\left|\tau\right|, \left|\eta\right|$ 很小時為通帶（passband，$\Phi \approx 1$），當 $\left|\tau\right|, \left|\eta\right|$ 較大時為阻帶（stopband，$\Phi \approx 0$）。

### 4.1 理想低通遮罩：矩形與圓形／橢圓形（Rectangular / Circular）

[▶ 19:50](https://youtu.be/t5acXZLcrOE?t=1190)

最直觀且實務上最常用的設計，是以原點 $\left(\tau, \eta\right) = \left(0, 0\right)$ 為中心，直接取一個二維理想低通區域作為通帶（`TFW6.pdf` p. 189）：

- **圓形遮罩（Circular Cohen's class）**：
  $$
  \Phi\left(\tau, \eta\right) = \begin{cases}
  1, & \sqrt{\eta^2 + \tau^2} < r, \\
  0, & \text{otherwise}.
  \end{cases}
  $$
  （亦可視需要伸縮成橢圓形 elliptical mask。）
- **矩形／正方形遮罩（Rectangular Cohen's class）**：
  $$
  \Phi\left(\tau, \eta\right) = \begin{cases}
  1, & \max\!\left(\left|\eta\right|, \left|\tau\right|\right) < T, \\
  0, & \text{otherwise}.
  \end{cases}
  $$
  （亦可視需要取成不同長寬的長方形。）

### 4.2 Choi-Williams Distribution（1989）

[▶ 20:22](https://youtu.be/t5acXZLcrOE?t=1222)

由 H. Choi 與 W. J. Williams 於 1989 年提出（`TFW6.pdf` p. 186），採用指數型核函數（exponential kernel）：

$$
\Phi\left(\tau, \eta\right) = \exp\!\left[-\alpha\left(\eta\tau\right)^2\right], \qquad \alpha > 0
$$

**通帶形狀與特性**：
- 當 $\eta = 0$ **或** $\tau = 0$ 時，$\eta\tau = 0 \implies \Phi\left(\tau, \eta\right) = 1$（整條 $\tau$ 軸與整條 $\eta$ 軸上響應皆為 $1$）。
- 當乘積 $\left|\eta\tau\right|$ 越大時，$\Phi\left(\tau, \eta\right)$ 迅速衰減趨近於 $0$。
- 因此在 $\left(\tau, \eta\right)$ 平面上，其通帶呈現**沿 $\tau$ 軸與 $\eta$ 軸向外延伸的十字雙曲線星形**（見 `TFW6.pdf` p. 186 圖示）：越靠近兩條座標軸屬於 passband，遠離兩軸的四個象限內部則屬於 stopband。

### 4.3 Cone-Shape Distribution（Zhao-Atlas-Marks, 1990）

[▶ 21:27](https://youtu.be/t5acXZLcrOE?t=1287)

由 Y. Zhao、L. E. Atlas 與 R. J. Marks 於 1990 年提出（`TFW6.pdf` p. 187），又稱圓錐形分布（cone-shape distribution），其時域核函數 $\phi\left(t, \tau\right)$ 與模糊域核函數 $\Phi\left(\tau, \eta\right)$ 分別為：

$$
\phi\left(t, \tau\right) = \frac{1}{\left|\tau\right|}\exp\!\left(-2\pi\alpha\tau^2\right)\Pi\!\left(\frac{t}{\tau}\right)
$$

$$
\Phi\left(\tau, \eta\right) = \mathrm{sinc}\!\left(\eta\tau\right)\exp\!\left(-2\pi\alpha\tau^2\right)
$$

> 驗證兩式關係（對應 `TFW6.pdf` p. 184 的 $\phi\left(t, \tau\right) = \int_{-\infty}^{\infty}\Phi\left(\tau, \eta\right)e^{j2\pi\eta t}\,d\eta$）：因矩形函數 $\Pi\!\left(t/\tau\right)$ 在 $\left|t\right| \le \left|\tau\right|/2$ 為 $1$、其餘為 $0$，對 $t$ 做傅立葉轉換得
> $$
> \int_{-\infty}^{\infty} \frac{1}{\left|\tau\right|}\Pi\!\left(\frac{t}{\tau}\right) e^{-j 2\pi \eta t}\,dt = \frac{1}{\left|\tau\right|}\int_{-\left|\tau\right|/2}^{\left|\tau\right|/2} e^{-j 2\pi \eta t}\,dt = \frac{\sin\!\left(\pi\eta\left|\tau\right|\right)}{\pi\eta\left|\tau\right|} = \mathrm{sinc}\!\left(\eta\tau\right)
> $$
> 兩邊同乘與 $t, \eta$ 無關的因子 $\exp\!\left(-2\pi\alpha\tau^2\right)$ 即得上列對應關係。

**通帶形狀與特性**：
- **沿 $\tau$ 軸方向**：受高斯因子 $\exp\!\left(-2\pi\alpha\tau^2\right)$ 控制，在 $\tau = 0$ 處最大，隨 $\left|\tau\right|$ 增大快速衰減至 $0$（在 `TFW6.pdf` p. 187 圖中，通帶主要被限制在 $\tau$ 軸左右兩條垂直虛線之間）。
- **乘上 $\mathrm{sinc}\!\left(\eta\tau\right)$ 因子**：$\mathrm{sinc}$ 函數在自變數 $\eta\tau = 0$ 時達最大值 $1$，隨 $\left|\eta\tau\right|$ 增大並非像高斯函數般單調遞減，而是**來回正負振盪並漸漸衰減**。因此將 passband 畫在 $\left(\tau, \eta\right)$ 平面上時，除了中央主瓣外，外圍還會呈現一條一條弧形條紋狀的旁瓣。
- 整體而言，當 $\tau = 0$ 或 $\eta\tau = 0$ 時有最大響應 $1$；當 $\left|\tau\right|$ 與 $\left|\eta\right|$ 都變大時，遮罩值趨近於 $0$。

### 4.4 實務比較：為何矩形／圓形遮罩往往比 Choi-Williams 與 Cone-Shape 更常用？

【口頭】[▶ 23:36](https://youtu.be/t5acXZLcrOE?t=1416)

老師強調，雖然文獻中提出了許多不同核函數，但在實務應用中，最常用也最實用的往往反而是最單純的**矩形（rectangular）或圓形／橢圓形（circular / elliptical）低通遮罩**。原因在於 Choi-Williams 與 Cone-Shape 存在一個明顯的結構弱點——**無法保證「只要 $\left|\tau\right|$ 或 $\left|\eta\right|$ 越大，遮罩響應就越小」**：

- **Choi-Williams**：$\Phi\left(\tau, \eta\right) = \exp\!\left[-\alpha\left(\eta\tau\right)^2\right]$。當 $\tau = 0$ 時，**無論 $\left|\eta\right|$ 多大**，都有 $\Phi\left(0, \eta\right) = 1$！（同理，當 $\eta = 0$ 時，無論 $\left|\tau\right|$ 多大，亦有 $\Phi\left(\tau, 0\right) = 1$。）
- **Cone-Shape**：$\Phi\left(\tau, \eta\right) = \mathrm{sinc}\!\left(\eta\tau\right)\exp\!\left(-2\pi\alpha\tau^2\right)$。當 $\tau = 0$ 時，**無論 $\left|\eta\right|$ 多大**，都有 $\Phi\left(0, \eta\right) = \mathrm{sinc}\!\left(0\right) \cdot 1 = 1$！

換言之，如果兩個訊號分量剛好落在同一時刻（$t_d = 0$）僅頻率不同（$f_d \ne 0$），它們的交叉項正好位於 $\tau = 0$ 軸上，Choi-Williams 與 Cone-Shape 對此完全無法衰減。因此就「普遍消除交叉項」的能力來看，這兩種核函數反而不如簡單的矩形或圓形／橢圓形低通遮罩。

> 【講義補充】`TFW6.pdf` p. 189 的核函數總表另列出文獻中的 **Page**（$\Phi\left(\tau, \eta\right) = \exp\!\left(j\pi\eta\left|\tau\right|\right)$）、**Levin / Margenau-Hill**（$\Phi\left(\tau, \eta\right) = \cos\!\left(\pi\eta\tau\right)$）與 **Born-Jordan**（$\Phi\left(\tau, \eta\right) = \mathrm{sinc}\!\left(\eta\tau\right)$），本集課堂未逐一展開講解。

---

## 5. 修正型維格納分布（Modified WDF）——Type I（時域加窗）

[▶ 25:11](https://youtu.be/t5acXZLcrOE?t=1511)

除了 Cohen's class 之外，還有沒有運算量較低、又能部分解決交叉項的方法？接著進入 `TFW6.pdf` Section VI-B（p. 193，課堂報舊版 p. 170）：**修正型維格納分布（Modified Wigner Distribution Function）**。

### 5.1 定義與兩大優點（減少計算量、消除時間分離的交叉項）

[▶ 25:42](https://youtu.be/t5acXZLcrOE?t=1542)

**Modified Form I（Windowed WDF，亦稱 Pseudo Wigner-Ville Distribution）**已在上一週（`TFW5.pdf` pp. 168–174）初步介紹過：在對訊號自相關函數 $x\!\left(t + \tau/2\right) x^*\!\left(t - \tau/2\right)$ 沿 $\tau$ 軸做傅立葉轉換之前，先乘上一個有限寬度（time-limited）的實數窗函數 $w\left(\tau\right)$。假設當 $\left|\tau\right| > B$ 時 $w\left(\tau\right) = 0$，積分範圍便從 $\left(-\infty, \infty\right)$ 縮減為 $\left[-B, B\right]$：

$$
W_x^{\text{I}}\left(t, f\right) = \int_{-B}^{B} w\left(\tau\right)\, x\!\left(t + \frac{\tau}{2}\right) x^*\!\left(t - \frac{\tau}{2}\right) e^{-j 2\pi \tau f}\,d\tau
$$

乘上窗函數 $w\left(\tau\right)$ 帶來兩大優點（[▶ 26:45](https://youtu.be/t5acXZLcrOE?t=1605)）：
1. **大幅減少計算量，並使無限長訊號得以實作**：原本積分上限為 $\pm\infty$，對非時限（non-time-limited）訊號無法直接數位計算；加窗截斷至 $\left[-B, B\right]$ 後即可在有限點數內完成運算。
2. **能消除特定情形下的交叉項**。

### 5.2 為什麼時間差大於 B 就能去交叉項？（數學與位移雙重視角）

【課堂討論】[▶ 27:15](https://youtu.be/t5acXZLcrOE?t=1635) **問：Modified Form I 可以解決哪一種情形下的 cross-term？**
**答**：當兩個訊號分量之間的**時間差大於窗半寬 $B$**（$\left|t_1 - t_2\right| > B$）時，交叉項就會被完全濾除！

老師給出兩種互補的解釋角度：

1. **數學驗證——雙衝激函數例子**（[▶ 28:49](https://youtu.be/t5acXZLcrOE?t=1729)，回顧 `TFW5.pdf` pp. 171–174）：
   考慮 $x\left(t\right) = \delta\left(t - t_1\right) + \delta\left(t - t_2\right)$（假設 $t_2 > t_1$），展開自相關函數 $x\!\left(t + \tau/2\right) x^*\!\left(t - \tau/2\right)$：
   - **Auto-term**（在 $t = t_1$ 與 $t = t_2$ 時非零）出現在 **$\tau = 0$** 處；
   - **Cross-term**（在中間時刻 $t = \left(t_1 + t_2\right)/2$ 時非零）出現在 **$\tau = t_2 - t_1$** 與 **$\tau = t_1 - t_2$** 處（即兩分量的時間差位置）。
   - 乘上只在 $\left|\tau\right| \le B$ 非零（通帶）的窗函數 $w\left(\tau\right)$ 後：只要 $\left|t_2 - t_1\right| > B$，兩個 cross-term 都會落在 $\left[-B, B\right]$ 之外而被歸零，同時位於 $\tau = 0$ 的 auto-term 完好保留。

2. **直觀位移角度**（[▶ 30:24](https://youtu.be/t5acXZLcrOE?t=1824)）：
   - 乘上 $w\left(\tau\right)$ 後只積分 $\left|\tau\right| \le B$，因此 $x\!\left(t + \tau/2\right)$ 與 $x^*\!\left(t - \tau/2\right)$ 各自相對中心時刻 $t$ 的位移量最多只有 $\pm B/2$。
   - 兩者之間的總相對位移量為：
     $$
     \left(t + \frac{\tau}{2}\right) - \left(t - \frac{\tau}{2}\right) = \tau \in \left[-B, B\right]
     $$
     最大不超過 $B$。
   - 因此只要兩個訊號分量在時間軸上相隔超過 $B$，不管 $t$ 移到哪裡，這兩個分量在乘積 $x\!\left(t + \tau/2\right)x^*\!\left(t - \tau/2\right)$ 中**永遠不會碰到一起（無重疊）**，自然完全不會產生交叉項。

### 5.3 從模糊平面看 Type I 的等效遮罩與侷限

[▶ 31:56](https://youtu.be/t5acXZLcrOE?t=1916)

- **侷限**：如果兩個分量是在**不同頻率**出現，但在**時間上沒有差異或重疊**（例如 $x\left(t\right) = \cos\!\left(2\pi t\right)$），它們在時域永遠重疊，Modified Form I **完全無法去除**它們之間的交叉項。
- **從 Cohen's Class 視角詮釋 Type I**（[▶ 32:26](https://youtu.be/t5acXZLcrOE?t=1946)）：
  若在 Cohen's class 中取核函數 $\Phi\left(\tau, \eta\right) = w\left(\tau\right)$（只與 $\tau$ 有關、與 $\eta$ 無關），則對應時域核為
  $$
  \phi\left(t, \tau\right) = \int_{-\infty}^{\infty} w\left(\tau\right) e^{j 2\pi \eta t}\,d\eta = w\left(\tau\right)\delta\left(t\right)
  $$
  代入 `TFW6.pdf` p. 184 的等價式即得：
  $$
  C_x\left(t, f\right) = \int_{-\infty}^{\infty}\int_{-\infty}^{\infty} x\!\left(u + \frac{\tau}{2}\right) x^*\!\left(u - \frac{\tau}{2}\right) w\left(\tau\right)\delta\left(t - u\right)\,du\,e^{-j 2\pi f \tau}\,d\tau = \int_{-B}^{B} w\left(\tau\right)\, x\!\left(t + \frac{\tau}{2}\right) x^*\!\left(t - \frac{\tau}{2}\right) e^{-j 2\pi f \tau}\,d\tau
  $$
  正是 Modified Form I！
- **幾何意義**：在 $\left(\tau, \eta\right)$ 模糊平面上，Type I 等價於**只在 $\tau \in \left[-B, B\right]$ 範圍內放行的垂直帶狀通帶（vertical strip）**，沿 $\eta$ 軸方向則無限延伸（完全不濾波）。
  - 兩分量時間差 $\left|t_d\right| > B \implies$ 交叉項 $\left(\pm t_d, \pm f_d\right)$ 落在垂直帶外 $\implies$ **成功濾除**。
  - 兩分量時間差 $\left|t_d\right| \le B$（特別是 $t_d = 0, f_d \ne 0$）$\implies$ 交叉項落在垂直帶內 $\implies$ **無法濾除**。
- **與 Cohen's Class 相比**：雖然去交叉項能力較弱，但計算量遠低於 Cohen's class（只需 1 次 FT，而非 3 次）。

---

## 6. 修正型維格納分布（Modified WDF）——Type II（頻域加窗）

[▶ 34:39](https://youtu.be/t5acXZLcrOE?t=2079)

反過來思考：如果遇到像 $\cos\!\left(2\pi t\right)$ 這樣**沒有時間差、但有頻率差**的兩分量，我們能否改在模糊平面沿 $\eta$ 軸切一刀（水平帶狀通帶），把頻率差夠大的交叉項濾除？這正是 `TFW6.pdf` p. 193（課堂報舊版 p. 171）的 **Modified Form II**。

### 6.1 回顧 WDF 的第二種計算法：頻譜自相關函數

[▶ 35:11](https://youtu.be/t5acXZLcrOE?t=2111)

回顧 WDF 的第二種等價計算方式——**從頻域出發**（`TFW5.pdf` pp. 141, 143；課堂口頭報舊版 p. 121，筆跡檔 `TFW_Write3.pdf` p. 193 註記 `modified from page 142`）：

1. 先對訊號 $x\left(t\right)$ 做傅立葉轉換，算出其頻譜 $X\left(f\right) = \mathrm{FT}\!\left[x\left(t\right)\right]$；
2. 計算**頻譜自相關函數（spectrum auto-correlation function）**：
   $$
   S_x\left(\eta, f\right) = X\!\left(f + \frac{\eta}{2}\right) X^*\!\left(f - \frac{\eta}{2}\right)
   $$
   > ⚠️ 逐字稿缺字：[▶ 36:49](https://youtu.be/t5acXZLcrOE?t=2209) 原字幕將「spectrum auto-correlation function」聽成「Spatial Auto-Correlation Function」，對照 `TFW5.pdf` p. 143 正確術語應為 **spectrum auto-correlation function**。
3. 再沿 $\eta$ 軸做反傅立葉轉換（$\mathrm{IFT}_{\eta \to t}$），即得與時域定義完全相同的 WDF：
   $$
   W_x\left(t, f\right) = \int_{-\infty}^{\infty} X\!\left(f + \frac{\eta}{2}\right) X^*\!\left(f - \frac{\eta}{2}\right) e^{j 2\pi t \eta}\,d\eta
   $$

### 6.2 Type II 定義、優點與模糊平面等效遮罩

[▶ 37:21](https://youtu.be/t5acXZLcrOE?t=2241)

仿照 Type I 的思路，在對頻譜自相關函數做 $\mathrm{IFT}_{\eta \to t}$ 之前，先乘上一個有限寬度的頻域窗函數 $w\left(\eta\right)$（$\left|\eta\right| > B$ 時 $w\left(\eta\right) = 0$），即得 **Modified Form II**：

$$
W_x^{\text{II}}\left(t, f\right) = \int_{-B}^{B} w\left(\eta\right)\, X\!\left(f + \frac{\eta}{2}\right) X^*\!\left(f - \frac{\eta}{2}\right) e^{j 2\pi t \eta}\,d\eta
$$

**兩大優點**（與 Type I 完全對偶）：
1. **減少計算量**：積分範圍由 $\left(-\infty, \infty\right)$ 縮減為有限區間 $\left[-B, B\right]$。
2. **消除頻率分離的交叉項**：
   - 由 `TFW5.pdf` p. 143 關係可知 $\int_{-\infty}^{\infty} A_x\left(\tau, \eta\right) e^{-j 2\pi \tau f}\,d\tau = S_x\left(\eta, f\right)$。因此在 Cohen's class 中取核函數 $\Phi\left(\tau, \eta\right) = w\left(\eta\right)$（只與 $\eta$ 有關、與 $\tau$ 無關）時：
     $$
     C_x\left(t, f\right) = \int_{-\infty}^{\infty} w\left(\eta\right)\left[\int_{-\infty}^{\infty} A_x\left(\tau, \eta\right) e^{-j 2\pi \tau f}\,d\tau\right] e^{j 2\pi \eta t}\,d\eta = \int_{-B}^{B} w\left(\eta\right)\, X\!\left(f + \frac{\eta}{2}\right) X^*\!\left(f - \frac{\eta}{2}\right) e^{j 2\pi t \eta}\,d\eta
     $$
     正好等於 Modified Form II！
   - **幾何意義**：在 $\left(\tau, \eta\right)$ 模糊平面上，Type II 等價於**只在 $\eta \in \left[-B, B\right]$ 範圍內放行的水平帶狀通帶（horizontal strip）**，沿 $\tau$ 軸無限延伸。
   - 只要兩個分量的**頻率差大於 $B$**（$\left|f_1 - f_2\right| > B$），其交叉項 $\left(\pm t_d, \pm f_d\right)$ 就會落在水平帶之外而被濾除，而原點附近的 auto-term 得以保留。

### 6.3 Type I、Type II 與 Cohen's Class 綜合比較

[▶ 39:27](https://youtu.be/t5acXZLcrOE?t=2367)

| 方法 | 模糊平面等效遮罩 $\Phi\left(\tau, \eta\right)$ | 可去除的交叉項類型 | 計算量 |
|---|---|---|---|
| **Cohen's Class**（矩形／圓形） | 原點附近二維封閉區域（同時截斷 $\tau$ 與 $\eta$） | **同時**可去除時間分離與頻率分離的交叉項（只要不同時太近） | 高（約 WDF 的 3 倍） |
| **Modified WDF Type I** | $w\left(\tau\right)$：垂直帶狀 $\left|\tau\right| \le B$ | 僅去除**時間差**夠大（$\left|t_1 - t_2\right| > B$）的交叉項 | 較低（1 次 FT，積分有限） |
| **Modified WDF Type II** | $w\left(\eta\right)$：水平帶狀 $\left|\eta\right| \le B$ | 僅去除**頻率差**夠大（$\left|f_1 - f_2\right| > B$）的交叉項 | 較低（需先做 1D FT 得 $X\left(f\right)$，再做有限區間 IFT） |

### 6.4 課堂實例：以 Type II 消除 cos(2πt) 的交叉項

【課堂討論】[▶ 40:33](https://youtu.be/t5acXZLcrOE?t=2433)

回顧 `TFW5.pdf` p. 147 的訊號（並見 `TFW_Write3.pdf` pp. 182, 193 手寫註記）：
$$
x\left(t\right) = \cos\!\left(2\pi t\right) = \frac{1}{2}e^{j 2\pi \left(1\right) t} + \frac{1}{2}e^{j 2\pi \left(-1\right) t}
$$

- 此訊號由兩個在時間上完全重疊（$t_d = 0$）、頻率分別為 $f_1 = 1\text{ Hz}$ 與 $f_2 = -1\text{ Hz}$ 的複指數分量組成。
  > ⚠️ 逐字稿缺字：[▶ 42:45](https://youtu.be/t5acXZLcrOE?t=2565) 原字幕誤記「F2 的 1，然後我們的 F1 的 4」，應為一個頻率為 $1\text{ Hz}$、另一個為 $-1\text{ Hz}$（對照 `TFW5.pdf` p. 147 與 `TFW_Write3.pdf` pp. 182, 193 紅字註記 `for page 147: (td, fd) = (0, 2)` 與 `B < f1 - f2 = 2`）。
- 由於 $t_d = 0$，Modified Form I 完全無法去除其中間的交叉項。
- 改用 **Modified Form II** 時，兩分量的頻率差為：
  $$
  \left|f_1 - f_2\right| = \left|1 - \left(-1\right)\right| = 2\text{ Hz}
  $$
- 在模糊平面中，交叉項位於 $\left(t_d, f_d\right) = \left(0, \pm 2\right)$。為將交叉項排除於 $\left[-B, B\right]$ 窗外，窗半寬 $B$ 必須滿足：
  $$
  B < \left|f_1 - f_2\right| = 2
  $$
- **實務提醒**（[▶ 42:45](https://youtu.be/t5acXZLcrOE?t=2565)）：若實際訊號的 auto-term 在 $\eta = 0$ 附近有一定寬度，窗半寬 $B$ 雖須小於 $2$ 以濾除交叉項，但也不宜設得過窄，否則會同步破壞 auto-term 的品質。

（[▶ 43:17](https://youtu.be/t5acXZLcrOE?t=2597) 老師登記回答同學學號加分，宣布下課休息十分鐘，本集結束。）

---

## 7. 一頁速查表

### 核心公式與關鍵推導

| 概念 | 定義／公式 | 關鍵一步／物理意義 |
|---|---|---|
| Ambiguity Function（`TFW6.pdf` p. 178） | $A_x\left(\tau, \eta\right) = \int_{-\infty}^{\infty} x\!\left(t + \frac{\tau}{2}\right) x^*\!\left(t - \frac{\tau}{2}\right) e^{-j 2\pi t \eta}\,dt$ | Auto-term 恆集中在原點 $\left(0, 0\right)$；cross-term 恆遠離原點於 $\left(\pm t_d, \pm f_d\right)$ |
| Cohen's Class（`TFW6.pdf` p. 184） | $C_x\left(t, f\right) = \iint A_x\left(\tau, \eta\right)\Phi\left(\tau, \eta\right) e^{j 2\pi \left(\eta t - \tau f\right)}\,d\eta\,d\tau$ | 在 AF 平面乘低通遮罩 $\Phi$ 去交叉項；需 3 次 FT（約 WDF 的 3 倍計算量） |
| 實數輸出的 FT 性質（`TFW6.pdf` p. 206） | $g\left(t\right) = g^*\left(-t\right) \implies G\left(f\right) \in \mathbb{R}$ | 原始 WDF 因 $C_x\left(t, -\tau\right) = C_x^*\left(t, \tau\right)$ 恆實；Cohen's class 同理檢驗 $A_x \Phi$ 的共軛對稱性 |
| Modified WDF Type I（`TFW6.pdf` p. 193） | $W_x^{\text{I}}\left(t, f\right) = \int_{-B}^{B} w\left(\tau\right) x\!\left(t + \frac{\tau}{2}\right) x^*\!\left(t - \frac{\tau}{2}\right) e^{-j 2\pi \tau f}\,d\tau$ | 等效 $\Phi\left(\tau, \eta\right) = w\left(\tau\right)$（垂直帶）；可去 $\left|t_1 - t_2\right| > B$ 的交叉項 |
| Modified WDF Type II（`TFW6.pdf` p. 193） | $W_x^{\text{II}}\left(t, f\right) = \int_{-B}^{B} w\left(\eta\right) X\!\left(f + \frac{\eta}{2}\right) X^*\!\left(f - \frac{\eta}{2}\right) e^{j 2\pi t \eta}\,d\eta$ | 等效 $\Phi\left(\tau, \eta\right) = w\left(\eta\right)$（水平帶）；可去 $\left|f_1 - f_2\right| > B$ 的交叉項（如 $\cos\!\left(2\pi t\right)$ 取 $B < 2$） |

### 常見 Cohen's Class 核函數比較（`TFW6.pdf` pp. 186–189）

| 分布名稱 | 核函數 $\Phi\left(\tau, \eta\right)$ | 幾何通帶與優缺點重點 |
|---|---|---|
| Wigner | $1$ | 無濾波；高清晰度但有完整 cross-term |
| Circular / Elliptical | $\mathbf{1}_{\sqrt{\eta^2 + \tau^2} < r}$ | 原點附近圓／橢圓通帶；**實務最常用**，無座標軸漏網漏洞 |
| Rectangular | $\mathbf{1}_{\max\left(\left|\eta\right|, \left|\tau\right|\right) < T}$ | 原點附近矩／正方形通帶；**實務最常用** |
| Choi-Williams（1989） | $\exp\!\left[-\alpha\left(\eta\tau\right)^2\right]$ | 貼近 $\tau, \eta$ 兩軸的十字星形；缺點：$\tau = 0$ 或 $\eta = 0$ 時恆為 $1$，無法濾除純頻率差或純時間差交叉項 |
| Cone-Shape（1990） | $\mathrm{sinc}\!\left(\eta\tau\right)\exp\!\left(-2\pi\alpha\tau^2\right)$ | $\tau$ 軸高斯衰減乘上振盪 $\mathrm{sinc}$ 條紋；缺點：$\tau = 0$ 時恆為 $1$，無法濾除 $t_d = 0$ 的交叉項 |

---

## 8. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 單分量三次以上多項式相位的交叉項限制（`TFW6.pdf` p. 199） | 第 18 集（`TFW6.pdf` pp. 194–200）介紹 Modified Form III（Pseudo $L$-Wigner）與 Modified Form IV（Polynomial WDF / GPWS），專門消除高次多項式相位的內部交叉項 |
| 高清晰度、無交叉項與低運算量的三方取捨 | 第 18 集（`TFW6.pdf` pp. 201–205）介紹 Gabor-Wigner Transform（結合 Gabor 去交叉項與 WDF 高清晰度，且只計算 $G_x \not\approx 0$ 處以節省運算量） |
| 頻域與時域加窗對偶性 | 第 19 集起 Ch. VII（`TFW7.pdf`）S Transform 等其他非線性／適應性時頻分布的對照比較 |

---

## 附：本集一句話總結

> **Cohen's class 透過模糊平面的二維低通遮罩兼顧高清晰度與去交叉項，但受限於約三倍運算量、近距離分量取捨與高次相位盲區（且實務上矩形／圓形遮罩常勝過沿軸不衰減的 Choi-Williams 與 Cone-Shape）；而只沿單一軸加窗的 Modified WDF Type I 與 Type II 則以較低計算成本，分別專攻時間分離與頻率分離的交叉項。**

---

## ⚠️ 待確認清單

1. [▶ 01:32](https://youtu.be/t5acXZLcrOE?t=92) 講者口頭提及「這些時頻分析的方法都在我們這張表上面會出現」，現行 `TFW6.pdf` p. 177 僅列出四大需求而無方法總覽表（p. 189 僅為 Cohen's class 核函數表），課堂當時投影的表格內容待對照原影片畫面確認。

---

*筆記依據丁建均教授「時頻分析與小波轉換」10/25-1 錄影逐字稿（whisper large-v3-turbo，43:41）與講義 `TFW6.pdf`、`TFW_Write3.pdf`、`TFW5.pdf`、`TFW4.pdf` 整理。*
