---
course: 時頻分析與小波轉換（臺大電機系，丁建均）
episode: 18
lecture: 10/25-2（第七週第二節）
date: 10/25
video: https://youtu.be/H86kd5ftNaM
notes: 講義 `TFW6.pdf`（VI-B Modified WDF & VI-C Gabor-Wigner Transform）pp. 193（回顧）, 194–205（筆跡檔 `TFW_Write3.pdf` pp. 195–197, 199–200）；引用 `TFW4.pdf` 附錄七 p. 139
---

# 第 18 集 · 10/25-2：多項式維格納分布（PWDF）與 Gabor-Wigner Transform [▶ 影片](https://youtu.be/H86kd5ftNaM)

← 上一集：[17](17-cohens-class-kernels-and-windowed-wdf.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[19](19-s-transform-and-generalized-s-transform.md) →

> **課程**：時頻分析與小波轉換（Time-Frequency Analysis and Wavelet Transform），臺大電機系 — 第 18 集
> **講者**：丁建均教授
> **來源**：YouTube 錄影逐字稿（45:09，whisper large-v3-turbo）＋ 講義 `TFW6.pdf` pp. 193–205、`TFW_Write3.pdf` pp. 195–197, 199–200、`TFW4.pdf` p. 139
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【課堂討論】` 講者提問、學生回答
> - `【講義補充】` 講義或筆跡檔有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「維格納分布（Wigner distribution）」常聽成「維格納根部／維格納增幅／維格拉登木／偉格拉分部／韋克納分數／瑋格拉分部」，「交叉項（cross-term）」聽成「頭指噴／口子分／口齒分／狗斯特／扣實頓／托斯特／佛形／投尺針／脖子的／護士特／扣四分」，「Gabor Transform」聽成「Gaver 的存瘋／Gapen／Gabon 神奉／Gable 存貨／K 的存護」，「Gabor-Wigner Transform」聽成「Gap & Wiggler 的存貨／Gable Weak 的成功」，「Cohen's Class」聽成「可費夸／火焰伐爾斯／所謂法詞」，「phase」聽成「費時／費死／base／對子／貝斯」，「瞬時頻率（instantaneous frequency）」聽成「順時頻率／順此比例／四次平律／孫子比例」，「自相關函數（autocorrelation function）」聽成「Auto-Cologics／歐多孔倫西潘友／Auto-Polition-Fansion／Otocoretic Barney」，「傅立葉轉換」聽成「負列轉換／複裂轉換／附列轉化」，「$\tau$」聽成「淘／桃／拋／好」，「conjugate」聽成「坎的 Gash」，「Dirac delta function」聽成「可對的飛塔關群／本類的 data 發掘」，「$q$」聽成「切／車／徹」，「$d_l, d_{-1}$」聽成「PL／第二龍／第一萬／DPE／DV1／EU5」，「$0$」聽成「贏／銀／雲」，「component」聽成「傳統能力」，「single component」聽成「dine component」，「Short-Time Fourier Transform」聽成「修太福利恩神奉／修大菩利的存放」，「complexity」聽成「conversor 銀」。以下正文一律依講義還原為正確術語，不再逐處標註。

> 這一集接續 Ch. VI 消除維格納分布（WDF）交叉項（cross-term）的各種修正方法：先簡介 **Pseudo $L$-Wigner Distribution**，接著深入講解能消除單一成分高階多項式相位內交叉項的**多項式維格納分布（Polynomial Wigner Distribution Function, PWDF）**——包含連乘符號定義、階數條件（$\text{order} \le q/2 + 1$）、四次與三次相位模擬比較，以及位移係數 $d_l$ 的完整推導（證明 $q=2$ 唯一解即為原始 WDF 的 $d_1 = d_{-1} = 1/2$）；最後介紹丁建均與貝蘇章教授提出的 **Gabor-Wigner Transform（GWT）**，以極簡潔的乘法與非線性組合同時保留 Gabor 無交叉項與 WDF 高清晰度的優勢，並說明「先算 Gabor、零處跳過 WDF」的加速技巧。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 開場回顧：加窗修正的維格納分布（Modified Form I & II）](#1-開場回顧加窗修正的維格納分布modified-form-i--ii)
- [2. Modified Form III：Pseudo L-Wigner Distribution](#2-modified-form-iiipseudo-l-wigner-distribution)
- [3. Modified Form IV：多項式維格納分布（PWDF）的定義與階數條件](#3-modified-form-iv多項式維格納分布pwdf的定義與階數條件)
  - [3.1 連乘符號與 PWDF 定義](#31-連乘符號與-pwdf-定義)
  - [3.2 高階相位消除條件與課堂練習](#32-高階相位消除條件與課堂練習)
- [4. PWDF 模擬範例比較與優缺點限制](#4-pwdf-模擬範例比較與優缺點限制)
  - [4.1 範例一：單一成分四次相位訊號](#41-範例一單一成分四次相位訊號)
  - [4.2 範例二：雙成分三次相位餘弦訊號](#42-範例二雙成分三次相位餘弦訊號)
- [5. PWDF 的數學原理與位移係數推導](#5-pwdf-的數學原理與位移係數推導)
  - [5.1 為什麼設計好位移係數就能完美還原瞬時頻率](#51-為什麼設計好位移係數就能完美還原瞬時頻率)
  - [5.2 q = 2 完整推導：為何原始 WDF 位移是 1/2](#52-q--2-完整推導為何原始-wdf-位移是-12)
  - [5.3 q = 4 方程組與 PWDF 的兩大缺點](#53-q--4-方程組與-pwdf-的兩大缺點)
- [6. Gabor-Wigner Transform（GWT）](#6-gabor-wigner-transformgwt)
  - [6.1 核心直覺：結合 Gabor 無 cross-term 與 WDF 高清晰度](#61-核心直覺結合-gabor-無-cross-term-與-wdf-高清晰度)
  - [6.2 四種常見變形與實驗比較](#62-四種常見變形與實驗比較)
  - [6.3 快速實作簡化技巧：先算 Gabor，零處跳過 WDF](#63-快速實作簡化技巧先算-gabor零處跳過-wdf)
- [7. 一頁速查表](#7-一頁速查表)
- [8. 與後續集數的連結](#8-與後續集數的連結)

---

## 0. 這堂課要做什麼

> 註：錄影時課堂使用的舊版講義頁碼與現行 `TFW6.pdf` 有所不同（例如課堂 [▶ 37:50](https://youtu.be/H86kd5ftNaM?t=2270) 報的 176–177 頁對應現行 `TFW6.pdf` pp. 199–200），且**影片講解順序是先看模擬範例（現行 pp. 199–200）再回頭推導係數 $d_l$（現行 pp. 196–198）**。本筆記嚴格依影片時間順序編排，並一律標示現行講義頁碼。

| 主題 | 影片 | 講義 |
|---|---|---|
| 回顧加窗 WDF（Modified Form I & II） | [▶ 00:00](https://youtu.be/H86kd5ftNaM?t=0) | `TFW6.pdf` p. 193（回顧） |
| Modified Form III：Pseudo $L$-Wigner Distribution | [▶ 01:04](https://youtu.be/H86kd5ftNaM?t=64) | `TFW6.pdf` p. 194 |
| Modified Form IV：多項式維格納分布（PWDF）定義與階數條件 | [▶ 02:30](https://youtu.be/H86kd5ftNaM?t=150) | `TFW6.pdf` p. 195；`TFW_Write3.pdf` p. 195 |
| PWDF 模擬範例（四次相位單成分、三次相位雙成分）與限制 | [▶ 10:00](https://youtu.be/H86kd5ftNaM?t=600) | `TFW6.pdf` pp. 199–200；`TFW_Write3.pdf` pp. 199–200 |
| PWDF 數學原理與位移係數 $d_l$ 推導（$q=2$、$q=4$） | [▶ 15:25](https://youtu.be/H86kd5ftNaM?t=925) | `TFW6.pdf` pp. 196–198；`TFW_Write3.pdf` pp. 196–197；`TFW4.pdf` p. 139 |
| VI-C Gabor-Wigner Transform 核心觀念與四種變形 | [▶ 38:12](https://youtu.be/H86kd5ftNaM?t=2292) | `TFW6.pdf` pp. 201–204 |
| Gabor-Wigner Transform 快速實作簡化技巧 | [▶ 42:51](https://youtu.be/H86kd5ftNaM?t=2571) | `TFW6.pdf` p. 205 |

---

## 1. 開場回顧：加窗修正的維格納分布（Modified Form I & II）

[▶ 00:00](https://youtu.be/H86kd5ftNaM?t=0)

承接上一節（`TFW6.pdf` p. 193），為了改善原始**維格納分布函數（Wigner distribution function, WDF）**的**交叉項（cross-term）**問題，我們先介紹了兩種加窗修正形態：

1. **Modified Form I（時域加窗）**：在計算時域自相關乘積時乘上寬度為 $\left[-B, B\right]$ 的視窗 $w\left(\tau\right)$：
   $$
   W_x\left(t, f\right) = \int_{-B}^{B} w\left(\tau\right) x\!\left(t + \frac{\tau}{2}\right) x^*\!\left(t - \frac{\tau}{2}\right) e^{-j 2\pi \tau f}\, d\tau
   $$
   當訊號中兩個成分的**時間差大於 $B$** 時，可以有效消除它們之間的交叉項。

2. **Modified Form II（頻域加窗）**：先對 $x\left(t\right)$ 做傅立葉轉換得 $X\left(f\right)$，再於頻域自相關乘積上乘上視窗 $w\left(\eta\right)$：
   $$
   W_x\left(t, f\right) = \int_{-B}^{B} w\left(\eta\right) X\!\left(f + \frac{\eta}{2}\right) X^*\!\left(f - \frac{\eta}{2}\right) e^{j 2\pi t \eta}\, d\eta
   $$
   當訊號中兩個成分的**頻率差大於 $B$** 時，可以有效消除它們之間的交叉項。

這兩種加窗修正形態各有侷限，各自只能處理一部分（時間分隔或頻率分隔夠遠）的交叉項問題。接下來進入文獻上另外兩種更具代表性的修正形態。

---

## 2. Modified Form III：Pseudo L-Wigner Distribution

[▶ 01:04](https://youtu.be/H86kd5ftNaM?t=64)

對應講義 `TFW6.pdf` p. 194。這是由 L. J. Stanković、S. Stanković 與 E. Fakultet 於 **1995 年**在 *IEEE Transactions on Signal Processing*（vol. 43, no. 2, pp. 549–552）提出的修正形態，稱為 **Pseudo $L$-Wigner Distribution**：

> ⚠️ 逐字稿缺字：[▶ 01:04](https://youtu.be/H86kd5ftNaM?t=64) 原字幕將提出年份聽成「星月 199 年」，依講義 `TFW6.pdf` p. 194 應為 **1995 年**。

$$
W_x\left(t, f\right) = \int_{-\infty}^{\infty} w\left(\tau\right) x^L\!\left(t + \frac{\tau}{2L}\right) \cdot \overline{x^L\!\left(t - \frac{\tau}{2L}\right)} e^{-j 2\pi \tau f}\, d\tau
$$

其中頂橫線 $\overline{\;\cdot\;}$ 表示複共軛（complex conjugate，等效於 $\left[x^L\!\left(t - \frac{\tau}{2L}\right)\right]^*$），$L$ 為正整數參數。

### 與原始 WDF 的比較及優缺點

- **公式改造**：原本的自相關項是 $x\left(t + \frac{\tau}{2}\right) x^*\left(t - \frac{\tau}{2}\right)$；這裡將時間位移從 $\pm\frac{\tau}{2}$ 縮小為 $\pm\frac{\tau}{2L}$，再將兩個因子各自取 **$L$ 次方**，並乘上視窗 $w\left(\tau\right)$。
- **效果與限制**（[▶ 02:08](https://youtu.be/H86kd5ftNaM?t=128)）：
  - 增加 $L$ 可以**減輕**交叉項對主訊號的影響，但**無法完全消除**交叉項。
  - 【口頭】事實上，隨著 $L$ 增大（次方越高），展開後所產生的交叉項**數量反而會越來越多**，只是這些交叉項的能量與影響被**分散開來**，因此在局部看來干擾變小。

> 【講義補充】`TFW6.pdf` p. 194 頁底附註「P.S.: 感謝 2006 年修課的林政豪同學」提供此篇文獻。

---

## 3. Modified Form IV：多項式維格納分布（PWDF）的定義與階數條件

[▶ 02:30](https://youtu.be/H86kd5ftNaM?t=150)

對應講義 `TFW6.pdf` p. 195 與筆跡檔 `TFW_Write3.pdf` p. 195。這是文獻上非常著名的一種修正形態，稱為**多項式維格納分布函數（Polynomial Wigner Distribution Function, PWDF）**（由 B. Boashash 與 P. O'Shea 於 1994 年在 *IEEE Trans. Signal Processing*, vol. 42, pp. 216–220 提出，原文稱 Polynomial Wigner-Ville Distribution, PWVD）。

### 3.1 連乘符號與 PWDF 定義

[▶ 02:41](https://youtu.be/H86kd5ftNaM?t=161)

公式中使用了大寫希臘字母 $\prod$（外型像一個門框），它代表**連續乘法（product）**，與大家熟悉的連加符號 $\sum$（summation）相對應（`TFW_Write3.pdf` p. 195）：

$$
\prod_{n=1}^{5} n = 1 \times 2 \times 3 \times 4 \times 5 = 120
$$

PWDF 的定義為（`TFW6.pdf` p. 195）：

$$
W_x\left(t, f\right) = \int_{-\infty}^{\infty} \left[ \prod_{l=1}^{q/2} x\!\left(t + d_l \tau\right) x^*\!\left(t - d_{-l} \tau\right) \right] e^{-j 2\pi \tau f}\, d\tau
$$

其中 $q$ 為正偶數，$d_l$ 與 $d_{-l}$（$l = 1, 2, \dots, q/2$）為待設計的位移係數。

**與原始 WDF 的關係**（[▶ 04:00](https://youtu.be/H86kd5ftNaM?t=240)–[▶ 05:40](https://youtu.be/H86kd5ftNaM?t=340)）：
- 原始 WDF 只將 $x\left(t\right)$ 往正、負方向各做一次位移後相乘（共 $2$ 項相乘），再對 $\tau$ 做傅立葉轉換。
- PWDF 則將這個結構一般化，允許**多對（$q/2$ 對，共 $q$ 項）不同位移的訊號相乘**。
- 特例：當 **$q = 2$**（此時 $q/2 = 1$）且 **$d_1 = d_{-1} = 0.5$** 時，連乘項只剩 $x\left(t + 0.5\tau\right) x^*\left(t - 0.5\tau\right)$，PWDF 就完全退化為**原始 WDF**。

### 3.2 高階相位消除條件與課堂練習

[▶ 05:45](https://youtu.be/H86kd5ftNaM?t=345)

回顧先前 Ch. V 討論原始 WDF 時的結論：
- 對於**單一複指數成分** $x\left(t\right) = \exp\left(j\phi\left(t\right)\right)$，只有當相位 $\phi\left(t\right)$ 為**二次以下多項式**（對應瞬時頻率為一次以下多項式，例如常頻訊號或線性 chirp）時，原始 WDF 才不會產生內交叉項（inner cross-term）。
- 一旦相位達到**三次以上多項式**，即使是單一成分，原始 WDF 也會出現嚴重的內交叉項。

PWDF 正是為了解決這個問題而設計的。其核心性質為（`TFW6.pdf` p. 195）：

> **PWDF 階數條件**：對於單一複指數訊號，只要其**相位的階數（order of phase）不大於 $\dfrac{q}{2} + 1$**，PWDF 就能完全消除因高階相位產生的交叉項：
> $$
> \text{order of phase} \le \frac{q}{2} + 1
> $$

整理 $q$ 與可處理相位階數上限的對應表（`TFW_Write3.pdf` p. 195）：

| 參數 $q$ | 相乘對數 $q/2$（總相乘項數 $q$） | 可無 cross-term 處理的相位階數上限 $q/2 + 1$ | 備註 |
|---|---|---|---|
| $q = 2$ | $1$ 對（$2$ 項） | $2$ 階（瞬時頻率 $\le 1$ 階） | 即原始 WDF |
| $q = 4$ | $2$ 對（$4$ 項） | $3$ 階（瞬時頻率 $\le 2$ 階） | 可處理二次曲線瞬時頻率 |
| $q = 6$ | $3$ 對（$6$ 項） | $4$ 階（瞬時頻率 $\le 3$ 階） | 可處理三次曲線瞬時頻率 |
| $q = 8$ | $4$ 對（$8$ 項） | $5$ 階（瞬時頻率 $\le 4$ 階） | — |
| $q = 10$ | $5$ 對（$10$ 項） | $6$ 階（瞬時頻率 $\le 5$ 階） | 課堂提問答案 |

規律很簡單：相位階數上限**每提高 $1$ 階，$q$ 就要多加 $2$**（多一對相乘項）。

【課堂討論】[▶ 08:30](https://youtu.be/H86kd5ftNaM?t=510) 老師提問：「如果希望**六階**以下多項式相位的交叉項都可以去除掉，這時候 $q$ 要選擇多少？」
- 同學回答正確：**$q = 10$**（因為 $\frac{10}{2} + 1 = 6$，需要 $q/2 = 5$ 對相乘；若要處理七階則需 $q = 12$）。老師確認同學學號加分。
- 老師同時提醒，隨著 $q$ 增大，乘積項數變多，運算複雜度相較原始 WDF 也會明顯上升。

---

## 4. PWDF 模擬範例比較與優缺點限制

[▶ 10:00](https://youtu.be/H86kd5ftNaM?t=600)

在進入係數 $d_l$ 的數學推導之前，老師先透過兩個模擬範例（現行講義 `TFW6.pdf` pp. 199–200、`TFW_Write3.pdf` pp. 199–200）展示 PWDF 的實際威力與限制。

### 4.1 範例一：單一成分四次相位訊號

[▶ 10:00](https://youtu.be/H86kd5ftNaM?t=600)

考慮單一複指數訊號（`TFW6.pdf` p. 199）：

$$
x\left(t\right) = \exp\!\left(j\left(t - 5\right)^4 - j 5\pi\left(t - 5\right)^2\right)
$$

- **訊號特性**：相位是 **4 次多項式**，其瞬時頻率為
  $$
  f_{\text{inst}}\left(t\right) = \frac{1}{2\pi}\frac{d}{dt}\left[\left(t - 5\right)^4 - 5\pi\left(t - 5\right)^2\right] = \frac{2}{\pi}\left(t - 5\right)^3 - 5\left(t - 5\right)
  $$
  是一條 **3 次多項式**（在時頻圖上呈現 N 字型曲線）。
- **參數 $q$ 的選擇**：要求 $\frac{q}{2} + 1 \ge 4 \implies q \ge 6$，因此至少必須選擇 **$q = 6$**。
  > ⚠️ 逐字稿缺字：[▶ 10:24](https://youtu.be/H86kd5ftNaM?t=624) 原字幕將「$q$ 就要等於 6」誤聽為「Q 叫等于 L」、「Q 的理由」，對照筆跡檔 `TFW_Write3.pdf` p. 199 手寫明確為 `$q = 6$`、`$q \ge 6$`。

- **四種時頻分析結果對比**（`TFW6.pdf` p. 199）：
  1. **Gabor Transform**（$\sigma = 2.5$）：沒有交叉項，但能量軌跡較粗，清晰度有限。
  2. **原始 WDF**：因相位為 4 階（超過 2 階上限），整張時頻圖佈滿劇烈的內交叉項震盪條紋。
  3. **Cohen's Class Distribution**：雖比原始 WDF 改善，但 N 字曲線彎折內部依然存在大量橫向交叉項條紋。
  4. **多項式維格納分布**（講義圖標題為 `Proposed GPWS`，對應 `TFW6.pdf` p. 195 第二篇參考文獻：J. J. Ding, S. C. Pei, and Y. F. Chang, APSIPA ASC 2013）：交叉項被徹底消除得一乾二淨，而且清晰度遠比 Gabor Transform 銳利許多！

### 4.2 範例二：雙成分三次相位餘弦訊號

[▶ 11:32](https://youtu.be/H86kd5ftNaM?t=692)

考慮實數餘弦訊號（`TFW6.pdf` p. 200、`TFW_Write3.pdf` p. 200）：

$$
x\left(t\right) = 2\cos\!\left(\left(t - 5\right)^3 + 4\pi t\right) = e^{j\left(\left(t - 5\right)^3 + 4\pi t\right)} + e^{-j\left(\left(t - 5\right)^3 + 4\pi t\right)}
$$

- **訊號特性**：由尤拉公式可知這是**兩個複指數成分**的疊加（一正一負）。每個成分的相位是 **3 次多項式**，其瞬時頻率為 **2 次多項式**（拋物線）：
  $$
  f_{\pm}\left(t\right) = \pm\left(\frac{3\left(t - 5\right)^2}{2\pi} + 2\right)
  $$
  在時頻圖上形成上下對稱的兩條「微笑曲線」（在 $t = 5$ 時最靠近，分別位於 $+2\text{ Hz}$ 與 $-2\text{ Hz}$）。
- **參數 $q$ 的選擇**：每個成分相位最高 3 次，由 $\frac{q}{2} + 1 = 3$ 可知只需選 **$q = 4$** 即已足夠消除各別曲線內部的交叉項；講義中的模擬圖則使用了 8 階多項式維格納分布（`8-order PWVD (B=1)`，$q = 8$，相位上限可達 $\frac{8}{2} + 1 = 5$）。
  > ⚠️ 逐字稿缺字：[▶ 13:29](https://youtu.be/H86kd5ftNaM?t=809) 原字幕記為「當然我們這裡是又那 Q 等它 其實 Q 等式其實就已經不夠了」，對照 `TFW_Write3.pdf` p. 200 圖標題 `8-order PWVD` 與上文 [▶ 11:56](https://youtu.be/H86kd5ftNaM?t=716) 說明「這時候我們 $q$ 就選擇等於 4」，應還原為「當然我們這裡是用 $q = 8$，其實 $q = 4$ 就已經**夠了**」。

- **四種時頻分析結果對比**（`TFW6.pdf` p. 200）：
  1. **Gabor Transform**（$\sigma = 0.5$）：呈現兩條微笑曲線、無交叉項，但線條模糊、清晰度不夠。
  2. **原始 WDF**：不只兩條拋物線內部各自充滿內交叉項，兩條曲線之間（$f = 0$ 附近）也產生強烈的外交叉項。
  3. **Cohen's Class Distribution**：結果優於 WDF，但因為：(1) 在 $t = 5$ 附近兩成分距離太接近，以及 (2) 單一成分相位達 3 階，導致曲線間與曲線內的交叉項都仍無法完全消除。
  4. **8-order PWVD**：兩條拋物線**各自內部的**交叉項（來自 3 次相位）已完全消除、線條極為清晰；**但是兩條曲線之間（$f = 0$ 軸附近）的交叉項依然存在，無法消除**！

- **本節小結**（[▶ 14:29](https://youtu.be/H86kd5ftNaM?t=869)）：PWDF 的優勢在於提高 $q$ 即可徹底消除**單一成分高階（3 階以上）多項式相位**的內交叉項並維持高清晰度；但只要訊號包含**兩個以上成分**，成分之間的交叉項仍然無法用 PWDF 消除。

---

## 5. PWDF 的數學原理與位移係數推導

[▶ 15:25](https://youtu.be/H86kd5ftNaM?t=925)

對應講義 `TFW6.pdf` pp. 196–198 與筆跡檔 `TFW_Write3.pdf` pp. 196–197。接著我們從數學上解釋「為什麼 PWDF 可以消除高階相位交叉項」，並示範如何求出係數 $d_l$ 與 $d_{-l}$。

### 5.1 為什麼設計好位移係數就能完美還原瞬時頻率

[▶ 15:31](https://youtu.be/H86kd5ftNaM?t=931)

考慮一個相位最高為 $\left(q/2 + 1\right)$ 次多項式的單一複指數訊號（`TFW6.pdf` p. 196）：

$$
x\left(t\right) = \exp\!\left(j 2\pi \sum_{n=1}^{q/2 + 1} a_n t^n\right)
$$

（若相位含有常數項 $a_0$，在 $x\left(t + d_l\tau\right) x^*\left(t - d_{-l}\tau\right)$ 相乘時會因 $+a_0 - a_0 = 0$ 自動消去，不影響結果。）

先算此訊號的瞬時頻率（相位對 $t$ 微分再除以 $2\pi$）：

$$
f_{\text{inst}}\left(t\right) = \frac{1}{2\pi}\frac{d}{dt}\left(2\pi \sum_{n=1}^{q/2 + 1} a_n t^n\right) = \sum_{n=1}^{q/2 + 1} n a_n t^{n-1}
$$

**核心設計條件**：我們設法挑選適當的位移係數 $d_l, d_{-l}$（$l = 1, \dots, q/2$），使得 PWDF 積分內的連乘項恰好滿足：

$$
\prod_{l=1}^{q/2} x\!\left(t + d_l \tau\right) x^*\!\left(t - d_{-l} \tau\right) = \exp\!\left(j 2\pi \sum_{n=1}^{q/2 + 1} n a_n t^{n-1} \tau\right)
$$

換句話說，連乘之後指數上的相位**只保留對 $\tau$ 的一次項**，且其係數正好等於 $2\pi f_{\text{inst}}\left(t\right)$（所有 $\tau^2, \tau^3, \dots$ 高次項全部相消為 $0$）。

將此等式代回 PWDF 的定義（[▶ 18:33](https://youtu.be/H86kd5ftNaM?t=1113)）：

$$
\begin{aligned}
W_x\left(t, f\right)
&= \int_{-\infty}^{\infty} \exp\!\left(j 2\pi \sum_{n=1}^{q/2 + 1} n a_n t^{n-1} \tau\right) e^{-j 2\pi \tau f}\, d\tau \\
&= \int_{-\infty}^{\infty} \exp\!\left(-j 2\pi \left(f - \sum_{n=1}^{q/2 + 1} n a_n t^{n-1}\right) \tau\right) d\tau
\end{aligned}
$$

利用先前提過的 Dirac delta function 積分公式（講義標註 `from page 139(1), page 139(3)`，即 `TFW4.pdf` 附錄七 p. 139：$\int_{-\infty}^{\infty} e^{-j 2\pi t f}\, dt = \delta\left(f\right)$，此處積分變數由 $t$ 換成 $\tau$）：

$$
W_x\left(t, f\right) \cong \delta\!\left(f - \sum_{n=1}^{q/2 + 1} n a_n t^{n-1}\right) = \delta\!\left(f - f_{\text{inst}}\left(t\right)\right)
$$

**物理意義**（[▶ 20:15](https://youtu.be/H86kd5ftNaM?t=1215)）：輸出是一個只落在真實瞬時頻率軌跡 $f = f_{\text{inst}}\left(t\right)$ 上的脈衝函數（Dirac delta function），在軌跡以外的能量全為 $0$。這就從數學上嚴格說明了：只要 $d_l, d_{-l}$ 滿足設計條件，PWDF 的輸出就會極度清晰且完全沒有交叉項！

### 5.2 q = 2 完整推導：為何原始 WDF 位移是 1/2

[▶ 22:28](https://youtu.be/H86kd5ftNaM?t=1348)

對應講義 `TFW6.pdf` p. 197 與筆跡檔 `TFW_Write3.pdf` p. 197。我們用最簡單的 $q = 2$（相位階數上限 $\frac{q}{2} + 1 = 2$，即原始 WDF 的情況）一步步示範如何求解 $d_1, d_{-1}$。

**Step 1：寫出輸入訊號與設計等式**

設二次相位訊號為（課堂口頭一併寫出常數項 $a_0$，講義省略 $a_0$）：

$$
x\left(t\right) = \exp\!\left(j 2\pi \left(a_2 t^2 + a_1 t + a_0\right)\right)
$$

其瞬時頻率為 $a_1 + 2 a_2 t$，故設計條件要求：

$$
x\!\left(t + d_1 \tau\right) x^*\!\left(t - d_{-1} \tau\right) = \exp\!\left(j 2\pi \left(a_1 + 2 a_2 t\right)\tau\right)
$$

**Step 2：展開指數上的相位等式**（[▶ 24:17](https://youtu.be/H86kd5ftNaM?t=1457)）

注意 $x^*\left(t - d_{-1}\tau\right)$ 取複共軛後相位變號。比較兩邊指數（同除以 $j 2\pi$）：

$$
\left[a_2\left(t + d_1\tau\right)^2 + a_1\left(t + d_1\tau\right) + a_0\right] - \left[a_2\left(t - d_{-1}\tau\right)^2 + a_1\left(t - d_{-1}\tau\right) + a_0\right] = 2 a_2 t\tau + a_1\tau
$$

其中 $+a_0$ 與 $-a_0$ 直接相消。將左式依 $t$ 的冪次展開整理：

- **$t^2$ 項**：$a_2 t^2 - a_2 t^2 = 0$（自動消去）。
- **$t$ 的一次項**：
  - 平方項交叉項：$2 a_2 d_1 t\tau - \left(-2 a_2 d_{-1} t\tau\right) = 2 a_2\left(d_1 + d_{-1}\right) t\tau$。
  - 一次項：$a_1 t - a_1 t = 0$（自動消去）。
- **不含 $t$ 的項**（對 $t$ 而言的常數項，包含 $\tau$ 與 $\tau^2$）：
  - $\tau^2$ 項：$a_2 d_1^2 \tau^2 - a_2 d_{-1}^2 \tau^2 = a_2\left(d_1^2 - d_{-1}^2\right)\tau^2$。
  - $\tau$ 項：$a_1 d_1 \tau - \left(-a_1 d_{-1}\tau\right) = a_1\left(d_1 + d_{-1}\right)\tau$。

合併左式得到（`TFW6.pdf` p. 197）：

$$
2 a_2\left(d_1 + d_{-1}\right) t\tau + a_2\left(d_1^2 - d_{-1}^2\right)\tau^2 + a_1\left(d_1 + d_{-1}\right)\tau = 2 a_2 t\tau + a_1\tau
$$

**Step 3：比較係數與聯立求解**（[▶ 25:49](https://youtu.be/H86kd5ftNaM?t=1549)–[▶ 34:05](https://youtu.be/H86kd5ftNaM?t=2045)）

> ⚠️ 逐字稿缺字：[▶ 30:26](https://youtu.be/H86kd5ftNaM?t=1826)–[▶ 31:55](https://youtu.be/H86kd5ftNaM?t=1915) 老師於板書書寫常數項化簡的靜音空檔，whisper 產生靜音幻覺字幕（「以上で終わります」「请不吝点赞 订阅 转发 打赏支持明镜与点点栏目」「感谢观看」）。以下推導依 `TFW6.pdf` p. 197、`TFW_Write3.pdf` p. 197 與前後段講解完整還原。

要求上式對任意係數 $a_1, a_2$ 及變數 $t, \tau$ 恆成立：

1. **比較 $t$ 的一次項係數**（兩邊同除 $2 a_2 t\tau$）：
   $$
   d_1 + d_{-1} = 1
   $$
   同時檢查 $\tau$ 的一次項：$a_1\left(d_1 + d_{-1}\right)\tau = a_1\tau$ 也因此自動滿足！

2. **比較不含 $t$ 的項（$\tau^2$ 係數）**：扣除已相等的 $a_1\tau$ 項後，左式剩下 $a_2\left(d_1^2 - d_{-1}^2\right)\tau^2$，右式為 $0$，故必有：
   $$
   d_1^2 - d_{-1}^2 = 0
   $$

3. **因式分解化簡**（[▶ 33:03](https://youtu.be/H86kd5ftNaM?t=1983)，`TFW_Write3.pdf` p. 197 手寫）：
   $$
   d_1^2 - d_{-1}^2 = \left(d_1 + d_{-1}\right)\left(d_1 - d_{-1}\right) = 0
   $$
   因為第一式已知 $d_1 + d_{-1} = 1 \ne 0$，故可消去 $\left(d_1 + d_{-1}\right)$ 得：
   $$
   d_1 - d_{-1} = 0
   $$

4. **解聯立方程組**：由 $d_1 + d_{-1} = 1$ 與 $d_1 - d_{-1} = 0$，解得唯一解：
   $$
   d_1 = d_{-1} = \frac{1}{2}
   $$

**重要洞見**（[▶ 34:25](https://youtu.be/H86kd5ftNaM?t=2065)）：這正是為什麼原始 WDF 的定義裡，自相關位移一定要取 $t + \frac{\tau}{2}$ 與 $t - \frac{\tau}{2}$——唯有如此，當輸入是二次相位（線性 chirp）訊號時，乘積的相位才會精準變成 $2\pi f_{\text{inst}}\left(t\right)\tau$，進而積分出完美的脈衝函數！

### 5.3 q = 4 方程組與 PWDF 的兩大缺點

[▶ 35:00](https://youtu.be/H86kd5ftNaM?t=2100)

對應講義 `TFW6.pdf` p. 198。若要處理**三次以下相位多項式**（瞬時頻率為二次多項式），取 $q = 4$：

$$
x\left(t\right) = \exp\!\left(j 2\pi \left(a_1 t + a_2 t^2 + a_3 t^3\right)\right)
$$

設計條件要求兩對乘積（共 4 項相乘）滿足：

$$
x\!\left(t + d_1\tau\right) x^*\!\left(t - d_{-1}\tau\right) x\!\left(t + d_2\tau\right) x^*\!\left(t - d_{-2}\tau\right) = \exp\!\left(j 2\pi \sum_{n=1}^{3} n a_n t^{n-1} \tau\right)
$$

比較等號兩邊指數相位（同除 $j 2\pi$）：

$$
\begin{aligned}
&\phantom{+} a_3\left(t + d_1\tau\right)^3 + a_2\left(t + d_1\tau\right)^2 + a_1\left(t + d_1\tau\right) \\
&+ a_3\left(t + d_2\tau\right)^3 + a_2\left(t + d_2\tau\right)^2 + a_1\left(t + d_2\tau\right) \\
&- a_3\left(t - d_{-1}\tau\right)^3 - a_2\left(t - d_{-1}\tau\right)^2 - a_1\left(t - d_{-1}\tau\right) \\
&- a_3\left(t - d_{-2}\tau\right)^3 - a_2\left(t - d_{-2}\tau\right)^2 - a_1\left(t - d_{-2}\tau\right) \\
&= 3 a_3 t^2 \tau + 2 a_2 t\tau + a_1\tau
\end{aligned}
$$

依 $\tau^1$、$\tau^2$、$\tau^3$ 各次項比較係數（課堂未逐項展開，因代數計算冗長），可導出三個關於 $\left(d_1, d_2, d_{-1}, d_{-2}\right)$ 的方程組（`TFW6.pdf` p. 198）：

$$
\begin{cases}
d_1 + d_2 + d_{-1} + d_{-2} = 1 \\
d_1^2 + d_2^2 - d_{-1}^2 - d_{-2}^2 = 0 \\
d_1^3 + d_2^3 + d_{-1}^3 + d_{-2}^3 = 0
\end{cases}
$$

解出滿足此方程組的係數，即可構造出能消除三次相位內交叉項的 4 階 PWDF。

#### PWDF 的兩大缺點總結（[▶ 37:00](https://youtu.be/H86kd5ftNaM?t=2220)）

雖然 PWDF 的數學構想非常精巧，但在實務上有兩個明顯限制：
1. **高階相位設計與計算困難**：若單一成分的相位多項式階數很高，就必須把 $q$ 設得很大（如 $q=4$ 僅能處理 3 階、$q=6$ 僅能處理 4 階）；但 $q$ 越大，非線性方程組的求解與多項乘積的運算都越困難。
2. **無法消除多成分之間的交叉項**：一旦訊號有兩個以上成分（如範例二，課堂口頭報舊版頁碼 176–177 頁，對應現行 `TFW6.pdf` pp. 199–200），成分間的交叉項依然無法根除。

---

## 6. Gabor-Wigner Transform（GWT）

[▶ 38:12](https://youtu.be/H86kd5ftNaM?t=2292)

對應講義 `TFW6.pdf` pp. 201–205（VI-C Gabor-Wigner Transform）。相較於前面 PWDF 繁複的高次代數方程，接下來這個方法的數學非常簡潔直觀。

### 6.1 核心直覺：結合 Gabor 無 cross-term 與 WDF 高清晰度

[▶ 38:25](https://youtu.be/H86kd5ftNaM?t=2305)

回顧兩種經典時頻分析各自不可兼得的優缺點（`TFW6.pdf` p. 201）：
- **Gabor Transform**（STFT）：最大優點是**完全沒有交叉項（no cross-term）**，但缺點是清晰度不夠（在真實瞬時頻率周圍有發散暈開的區域）。
- **Wigner Distribution Function（WDF）**：最大優點是**清晰度極高（higher clarity）**，但缺點是會產生惱人的交叉項。

**核心巧思——「零乘以任何數都等於零」**（[▶ 39:15](https://youtu.be/H86kd5ftNaM?t=2355)）：
直接將 Gabor Transform $G_x\left(t, f\right)$ 與 WDF $W_x\left(t, f\right)$ 在時頻平面上**逐點相乘**！例如最基本的一種形態（`TFW6.pdf` p. 202）：

$$
D_x\left(t, f\right) = G_x^2\left(t, f\right) W_x\left(t, f\right)
$$

以雙成分訊號 $x\left(t\right) = \cos\left(2\pi t\right) = \frac{1}{2}e^{j 2\pi t} + \frac{1}{2}e^{-j 2\pi t}$（真實頻率在 $f = +1\text{ Hz}$ 與 $f = -1\text{ Hz}$）為例檢視乘積效果（[▶ 40:17](https://youtu.be/H86kd5ftNaM?t=2417)，`TFW6.pdf` p. 202）：

| 時頻平面位置 | Gabor Transform $G_x\left(t, f\right)$ | WDF $W_x\left(t, f\right)$ | Gabor-Wigner $G_x^2\left(t, f\right) W_x\left(t, f\right)$ |
|---|---|---|---|
| 真實頻率 $f = \pm 1$ | 不為 $0$（亮帶中心） | 不為 $0$（極細亮線） | **不為 $0$（清晰保留訊號）** |
| 中間交叉項位置 $f = 0$ | **$= 0$**（無交叉項） | 不為 $0$（強烈交叉項） | **$= 0$（交叉項被完全消滅！）** |
| 略微偏離處（如 $f = \pm 0.98, \pm 0.96$） | 不為 $0$（因視窗模糊殘留） | **$\approx 0$**（極銳利） | **$\approx 0$（保有 WDF 的高清晰度！）** |

不需動用複雜的高階多項式數學，僅靠逐點相乘就同時消除了交叉項並保留了極高清晰度！

### 6.2 四種常見變形與實驗比較

[▶ 40:55](https://youtu.be/H86kd5ftNaM?t=2455)

講義 `TFW6.pdf` p. 203 列出四種 Gabor-Wigner Transform 的推廣與變形（並以雙成分非線性訊號對比視覺效果）：

1. **(a) 直接相乘**：
   $$
   D_x\left(t, f\right) = G_x\left(t, f\right) W_x\left(t, f\right)
   $$
2. **(b) 非線性取最小值（minimum）**：
   $$
   D_x\left(t, f\right) = \min\!\left(\left|G_x\left(t, f\right)\right|^2,\; \left|W_x\left(t, f\right)\right|\right)
   $$
   直覺與乘法相同：兩個數只要其中一個接近 $0$，取最小值就會接近 $0$，同樣能去除交叉項並維持清晰度。
3. **(c) 門檻值邏輯遮罩（thresholding mask）**：
   $$
   D_x\left(t, f\right) = W_x\left(t, f\right) \times \left\{\left|G_x\left(t, f\right)\right| > 0.25\right\}
   $$
   其中 $\left\{\left|G_x\left(t, f\right)\right| > 0.25\right\}$ 為邏輯指示函數（當 $\left|G_x\left(t, f\right)\right| > 0.25$ 時輸出 $1$，否則輸出 $0$），相當於用 Gabor Transform 當作遮罩濾出有訊號的區域，再保留該處的 WDF 數值。
   > ⚠️ 逐字稿缺字：[▶ 41:49](https://youtu.be/H86kd5ftNaM?t=2509) 原字幕誤聽成「大於 1.25…為 1，小於 1.25…為 1」，依講義 `TFW6.pdf` p. 203 應為門檻值 **$0.25$**，且小於等於 $0.25$ 時邏輯值為 **$0$**。
4. **(d) 一般化次方加權（可調指數 $\alpha, \beta$）**：
   $$
   D_x\left(t, f\right) = G_x^\alpha\left(t, f\right) W_x^\beta\left(t, f\right), \qquad \text{例如 } \alpha = 2.6,\; \beta = 0.7
   $$
   老師指出 $\alpha$ 與 $\beta$ 可依需求自由調整；經實驗比較，取 $\alpha = 2.6, \beta = 0.7$ 時的視覺清晰度與去交叉項效果相當好。
   > ⚠️ 逐字稿缺字：[▶ 41:28](https://youtu.be/H86kd5ftNaM?t=2488) 原字幕將 $\beta = 0.7$ 誤聽為「1.7 次方」，依講義 `TFW6.pdf` p. 203 應為 **$\beta = 0.7$**。

> 【講義補充】`TFW6.pdf` p. 203 附註「(b)、(c) are real」（因為這兩種變形的輸出保證為實數，而 (a)、(d) 因含複數 $G_x$ 故為複數）；`TFW6.pdf` p. 204 另附兩道思考題「(1) Which type of the Gabor-Wigner transform is better? (2) Can we further generalize the results?」，本集課堂未展開討論。

**文獻出處與【口頭】花絮**（[▶ 42:20](https://youtu.be/H86kd5ftNaM?t=2540)，`TFW6.pdf` p. 201）：
- Gabor-Wigner Transform 出自貝蘇章教授與丁建均教授的論文：S. C. Pei and J. J. Ding, *"Relations between Gabor transforms and fractional Fourier transforms and their applications for signal processing,"* *IEEE Trans. Signal Processing*, vol. 55, no. 10, pp. 4839–4850, Oct. 2007。
- 【口頭】老師幽默地說有興趣的同學可以 Google 一下是誰提出的（講義標題頁已經寫上作者了），並謙稱這方法跟黃鍔院士提出的希爾伯特-黃轉換（Hilbert-Huang Transform）相比雖然微不足道，但也算是一種「台灣土產的」時頻分析方法。
  > ⚠️ 待確認：[▶ 42:35](https://youtu.be/H86kd5ftNaM?t=2555) 原字幕聽成「跟我們華俄法院院士所提出來的第二個範疇的功能…微不足道」，依音近與本課程後續 Ch. XI 主題推測為「黃鍔（中研院）院士所提出來的希爾伯特-黃轉換（Hilbert-Huang Transform）」，因講義無載此口頭比喻，列待確認以供日後回聽原影片核實。

### 6.3 快速實作簡化技巧：先算 Gabor，零處跳過 WDF

[▶ 42:51](https://youtu.be/H86kd5ftNaM?t=2571)

對應講義 `TFW6.pdf` p. 205。

**實作疑慮**：表面上看起來，GWT 需要把 $G_x\left(t, f\right)$ 和 $W_x\left(t, f\right)$ 兩個時頻分布都算出來才能相乘，計算量豈不是變成兩倍？

**簡化技巧 1（剪枝跳過 WDF 計算）**：
再次利用「其中一個數為 $0$，乘積就為 $0$，另一個數根本不必算」的性質，並結合 **WDF 計算量遠大於 Gabor Transform** 的事實：

1. **先計算速度較快的 $G_x\left(t, f\right)$**（Gabor Transform / STFT）；
2. 凡是在時頻平面上滿足 $G_x\left(t, f\right) \approx 0$ 的點 $\left(t, f\right)$，直接令 $D_x\left(t, f\right) = 0$，**完全不必計算該點的 $W_x\left(t, f\right)$**；
3. **只針對 $G_x\left(t, f\right) \not\approx 0$ 的少數非零區域計算 $W_x\left(t, f\right)$**，再執行相乘（或 min／遮罩）。

因為大多數訊號在二維時頻平面上只有極小比例的區域具有能量（絕大部分點 $G_x\left(t, f\right) \approx 0$），透過這個簡化技巧，整個 Gabor-Wigner Transform 的實際執行時間**只比單純計算 STFT／Gabor Transform 稍微多一點點而已**！

> 【講義補充】`TFW6.pdf` p. 205 第 (2) 點另列出實數訊號的加速技巧：當 $x\left(t\right)$ 為實數時，傅立葉轉換滿足共軛對稱性 $X\left(f\right) = X^*\left(-f\right)$，故 Gabor Transform 的負頻率部分無須重複計算；此外 `TFW6.pdf` pp. 206–208 附錄九整理了傅立葉轉換的 21 條常用性質（Properties of the Fourier Transform），本集課堂皆未講到。

（[▶ 44:45](https://youtu.be/H86kd5ftNaM?t=2685) 老師宣布下課休息 10 分鐘，提醒尚未拿回作業的同學可依學號順序領取，本集結束。）

---

## 7. 一頁速查表

### WDF 修正形態與 GWT 總整理

| 方法 | 核心公式 | 推導／運作關鍵一步 | 優點與限制 |
|---|---|---|---|
| **Modified Form I / II**（`TFW6.pdf` p. 193） | 時域乘 $w\left(\tau\right)$ 或頻域乘 $w\left(\eta\right)$ | 截斷距離 $> B$ 的時間差或頻率差交互作用 | 各自僅能消除時距夠遠或頻距夠遠的 cross-term |
| **Pseudo $L$-WDF**（`TFW6.pdf` p. 194） | $\displaystyle \int_{-\infty}^{\infty} w\left(\tau\right) x^L\!\left(t + \frac{\tau}{2L}\right) \overline{x^L\!\left(t - \frac{\tau}{2L}\right)} e^{-j 2\pi\tau f}\, d\tau$ | 將位移縮小為 $\frac{\tau}{2L}$ 並取 $L$ 次方 | 增大 $L$ 可分散並減輕 cross-term，但數量反而變多、無法完全消除 |
| **Polynomial WDF (PWDF)**（`TFW6.pdf` pp. 195–198） | $\displaystyle \int_{-\infty}^{\infty} \left[\prod_{l=1}^{q/2} x\!\left(t + d_l\tau\right) x^*\!\left(t - d_{-l}\tau\right)\right] e^{-j 2\pi\tau f}\, d\tau$ | 挑選 $d_l, d_{-l}$ 使連乘項相位對 $\tau$ 只剩一次項 $2\pi f_{\text{inst}}\left(t\right)\tau \implies W_x \cong \delta\!\left(f - f_{\text{inst}}\left(t\right)\right)$ | 可徹底消除單成分相位階數 $\le \frac{q}{2} + 1$ 的內交叉項；但 $q$ 大難設計，且**無法消除多成分間的 cross-term** |
| **Gabor-Wigner Transform (GWT)**（`TFW6.pdf` pp. 201–205） | $G_x^\alpha\left(t, f\right) W_x^\beta\left(t, f\right)$（或取 $\min$、門檻遮罩） | 「零乘任何數皆為零」：cross-term 處 $G_x = 0$ 消掉 WDF 偽影；訊號邊緣處 $W_x \approx 0$ 保持銳利 | 兼顧無 cross-term 與高清晰度、可處理多成分；實作可先算 $G_x$，零處跳過 $W_x$ 大幅省時 |

### PWDF 係數設計關鍵方程式速查

| 階數 $q$ | 可處理相位階數上限 | 係數 $d_l, d_{-l}$ 必須滿足的條件 | 解與意義 |
|---|---|---|---|
| $q = 2$ | $2$ 階（線性 chirp 以下） | $d_1 + d_{-1} = 1$ 且 $d_1^2 - d_{-1}^2 = 0 \implies d_1 - d_{-1} = 0$ | 唯一解 $d_1 = d_{-1} = \dfrac{1}{2}$（即原始 WDF） |
| $q = 4$ | $3$ 階（拋物線瞬時頻率以下） | $\begin{cases} d_1 + d_2 + d_{-1} + d_{-2} = 1 \\ d_1^2 + d_2^2 - d_{-1}^2 - d_{-2}^2 = 0 \\ d_1^3 + d_2^3 + d_{-1}^3 + d_{-2}^3 = 0 \end{cases}$ | 消去相位展開中的 $\tau^2$ 與 $\tau^3$ 高次項 |
| 一般偶數 $q$ | $\dfrac{q}{2} + 1$ 階 | 連乘項 $= \exp\!\left(j 2\pi \sum_{n=1}^{q/2+1} n a_n t^{n-1} \tau\right)$ | 相位上限每加 $1$ 階，$q$ 需增加 $2$ |

### Gabor-Wigner Transform 四種變形速查（`TFW6.pdf` p. 203）

| 編號 | 定義公式 | 輸出性質／備註 |
|---|---|---|
| (a) | $D_x\left(t, f\right) = G_x\left(t, f\right) W_x\left(t, f\right)$ | 複數；最直接乘積 |
| (b) | $D_x\left(t, f\right) = \min\!\left(\left|G_x\left(t, f\right)\right|^2,\; \left|W_x\left(t, f\right)\right|\right)$ | 實數（非負）；非線性取小 |
| (c) | $D_x\left(t, f\right) = W_x\left(t, f\right) \times \left\{\left|G_x\left(t, f\right)\right| > 0.25\right\}$ | 實數；以 Gabor 門檻作遮罩 |
| (d) | $D_x\left(t, f\right) = G_x^\alpha\left(t, f\right) W_x^\beta\left(t, f\right)$ | 複數；實驗推薦 $\alpha = 2.6, \beta = 0.7$ |

---

## 8. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 結合不同時頻分布取長補短的思路（GWT） | Ch. VII（`TFW7.pdf`）**Generalized Spectrogram**（用寬、窄雙視窗的 Gabor Transform 相乘 $G_{x, w_1} G_{x, w_2}^*$ 來兼顧時域與頻域解析度） |
| 提升時頻分布能量集中度與清晰度 | Ch. VII（`TFW7.pdf`）**S Transform**、**Reassignment Method** 與 **Synchrosqueezing Transform** 等新式高解析度時頻分析工具 |
| 本集口頭提及的 Hilbert-Huang Transform（HHT） | Ch. XI（`TFW11.pdf`）完整介紹經驗模態分解（EMD）與希爾伯特-黃轉換 |
| `TFW6.pdf` 附錄九傅立葉轉換 21 條性質（pp. 206–208） | Ch. VIII（`TFW8.pdf`）分數傅立葉轉換（FRFT）與時頻平面幾何變換推導的基礎工具 |

---

## 附：本集一句話總結

> **多項式維格納分布（PWDF）透過精心設計多組位移係數 $d_l$，能將單一成分高達 $\frac{q}{2}+1$ 階多項式相位的內交叉項完全消除並還原為尖銳的瞬時頻率脈衝，但仍無法解決多成分交叉項；而 Gabor-Wigner Transform 則巧妙利用「零乘以任何數皆為零」的原則，將無交叉項的 Gabor 與高清晰度的 WDF 結合，且只要「先算 Gabor、零處跳過 WDF」就能以接近 STFT 的計算成本同時獲得兩者的優勢。**

---

## ⚠️ 待確認清單

1. [▶ 42:35](https://youtu.be/H86kd5ftNaM?t=2555) 逐字稿原字幕記為「跟我們華俄法院院士所提出來的第二個範疇的功能…微不足道」，依音近與課程後續章節推測老師口頭說的是「黃鍔院士所提出來的希爾伯特-黃轉換（Hilbert-Huang Transform）」，因講義未載此口頭比喻，待需要完全還原口頭原句時再回聽原影片核實。

---

*筆記依據丁建均教授「時頻分析與小波轉換」10/25-2 錄影逐字稿（whisper large-v3-turbo，45:09）與講義 `TFW6.pdf`、`TFW_Write3.pdf`、`TFW4.pdf` 整理。*
