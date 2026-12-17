---
course: 通訊高等機率（陽明交大電機系，109學年度，陳伯寧）
episode: 1
lecture: Lec01
date: 待補
video: https://youtu.be/4ek1XlEBids
notes: '講義 `1-syllabus20.pdf` pp. 1–3；`2.pdf`（Section 6: The Law of Large Numbers）`6-1` ～ `6-36`'
---

# 第 1 集 · Lec01：大數法則與 Borel-Cantelli 引理 [▶ 影片](https://youtu.be/4ek1XlEBids)

← 上一集：無 ｜ [總目錄](PROGRESS.md) ｜ 下一集：[02](02-large-deviations-and-chernoff-theorem.md) →

> **課程**：通訊高等機率（Advanced Probability for Communications，課號 `ECM9028`），陽明交大電機系 109 學年度 — 第 1 集
> **講者**：陳伯寧教授（Po-Ning Chen）
> **來源**：YouTube 錄影逐字稿（2:07:54，whisper large-v3-turbo）＋ 講義 `1-syllabus20.pdf` pp. 1–3、`2.pdf` `6-1`–`6-36`
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【講義補充】` 講義有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「大數法則」常聽成「大樹／大術法則」，「Borel-Cantelli Lemma」聽成「Barrell Cantley / Beryl Canilema / Beric Nelema / Bareknelema」，「Kolmogorov」聽成「Komogorov / Comargrove / Karmagrove」，「Lyapunov」聽成「Leopold / Liyapunov / 李亞彭」，「Chebyshev」聽成「財皮學／財皮球／Tribution」，「Berry-Esseen Theorem」聽成「Barrier Thin Deer」，「Feller」聽成「Feader / Feather」，「Weierstrass」聽成「Winster's」，「dyadic」聽成「Diatic」，「i.i.d.」聽成「IID / RID」，「in probability」聽成「improbability」，「Weak Law」聽成「Weed / Week Law」，「$\limsup$」聽成「Limit Sub / LimitSoup」，「$\liminf$」聽成「LimitInf」，「$\varepsilon$」聽成「Epson / absent」，「infinitely often」聽成「Infinite Orphan」，「interleaver」聽成「Liever」，「Ninness」聽成「Ninan」，「outlier」聽成「outliner」，「importance sampling」聽成「important sampling」，「Law of the Iterated Logarithm」聽成「Low of Iterative Logarism / Law of Ethereum Logarine」。以下正文一律依講義還原為正確術語，不再逐處標註。

> 這一集是全課第 1 堂課：先說明開課動機與三大參考書脈絡，隨後完整講授 **Section 6（The Law of Large Numbers）**——從通訊系統的雜訊／負載彙整動機切入，釐清**強大數法則（幾乎處處收斂）**與**弱大數法則（依機率收斂）**的本質差異（以打字機序列為反例），建立 **Kolmogorov 機率公設**、**第一與第二 Borel-Cantelli 引理**及**簡化版 Kolmogorov 0-1 律**，再依次證明**四階中心動差有界下的強大數法則（Theorem 6.1）**、**強法則蘊含弱法則**、**有限變異數下的弱大數法則**、**隨機交錯器循環數的廣義弱大數法則（Example 6.3）**，最後展示弱大數法則論證（Chebyshev 不等式）的兩大經典應用：**Bernstein 多項式逼近定理（Theorem 6.2）**與**第二 Borel-Cantelli 引理的精煉（Theorem 6.3 與兩兩獨立版本 Theorem 4.4'）**。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 課程導論與參考書目](#1-課程導論與參考書目)
- [2. 大數法則的通訊動機與期望值核心](#2-大數法則的通訊動機與期望值核心)
- [3. 強大數法則與弱大數法則的關鍵差異](#3-強大數法則與弱大數法則的關鍵差異)
  - [3.1 符號約定與強／弱法則定義](#31-符號約定與強弱法則定義)
  - [3.2 反例：打字機序列（依機率收斂但幾乎處處極限不存在）](#32-反例打字機序列依機率收斂但幾乎處處極限不存在)
- [4. Borel-Cantelli 引理與 Kolmogorov 0-1 律](#4-borel-cantelli-引理與-kolmogorov-0-1-律)
  - [4.1 上極限事件 $\limsup A_n$ 與「無限多次發生（i.o.）」](#41-上極限事件-limsup-a_n-與無限多次發生io)
  - [4.2 Kolmogorov 機率三大公設與第一 Borel-Cantelli 引理](#42-kolmogorov-機率三大公設與第一-borel-cantelli-引理)
  - [4.3 第二 Borel-Cantelli 引理與簡化版 Kolmogorov 0-1 律](#43-第二-borel-cantelli-引理與簡化版-kolmogorov-0-1-律)
- [5. 用第一 Borel-Cantelli 引理證明強大數法則（Theorem 6.1）](#5-用第一-borel-cantelli-引理證明強大數法則theorem-61)
  - [5.1 將「極限存在且等於 $m$」翻譯成可數集合運算](#51-將極限存在且等於-m-翻譯成可數集合運算)
  - [5.2 Markov 與 Lyapunov 不等式展開四次方](#52-markov-與-lyapunov-不等式展開四次方)
- [6. 強大數法則蘊含弱大數法則，以及弱大數法則驗證](#6-強大數法則蘊含弱大數法則以及弱大數法則驗證)
  - [6.1 證明強大數法則蘊含弱大數法則](#61-證明強大數法則蘊含弱大數法則)
  - [6.2 有限變異數下的弱大數法則與非必要性](#62-有限變異數下的弱大數法則與非必要性)
- [7. 弱大數法則的推廣：隨機排列與交錯器循環數（Example 6.3）](#7-弱大數法則的推廣隨機排列與交錯器循環數example-63)
  - [7.1 機率空間、循環分解與隨機變數的嚴謹定義](#71-機率空間循環分解與隨機變數的嚴謹定義)
  - [7.2 廣義弱大數法則推導與為何不能直接套用強法則](#72-廣義弱大數法則推導與為何不能直接套用強法則)
- [8. 弱大數法則論證的兩大應用](#8-弱大數法則論證的兩大應用)
  - [8.1 Bernstein 定理（Theorem 6.2）：多項式均勻逼近](#81-bernstein-定理theorem-62多項式均勻逼近)
  - [8.2 第二 Borel-Cantelli 引理的精煉（Theorem 6.3 與 Theorem 4.4'）](#82-第二-borel-cantelli-引理的精煉theorem-63-與-theorem-44)
- [9. 課堂總結與下週預告](#9-課堂總結與下週預告)
- [10. 一頁速查表](#10-一頁速查表)
- [11. 與後續集數的連結](#11-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 講義 |
|---|---|---|
| 課程導論、通訊視角與參考書目 | [▶ 00:00](https://youtu.be/4ek1XlEBids?t=0) | `1-syllabus20.pdf` pp. 1–3 |
| 大數法則的通訊動機與為何只需研究平均（Mean） | [▶ 05:10](https://youtu.be/4ek1XlEBids?t=310) | `2.pdf` `6-1`–`6-2` |
| 強／弱大數法則定義、符號約定與打字機序列反例 | [▶ 12:50](https://youtu.be/4ek1XlEBids?t=770) | `2.pdf` `6-3`–`6-5` |
| $\limsup A_n$、二進位展開、Kolmogorov 公設與 Borel-Cantelli 引理 | [▶ 22:34](https://youtu.be/4ek1XlEBids?t=1354) | `2.pdf` `6-6`–`6-11` |
| Theorem 6.1：四階中心動差有界下的強大數法則完整證明 | [▶ 44:37](https://youtu.be/4ek1XlEBids?t=2677) | `2.pdf` `6-12`–`6-16` |
| 強大數法則蘊含弱大數法則；Chebyshev 不等式證弱大數法則 | [▶ 59:25](https://youtu.be/4ek1XlEBids?t=3565) | `2.pdf` `6-17`–`6-20` |
| Example 6.3：隨機置換／交錯器循環數與廣義弱大數法則 | [▶ 1:08:43](https://youtu.be/4ek1XlEBids?t=4123) | `2.pdf` `6-21`–`6-26` |
| 應用一：Bernstein 多項式逼近定理（Theorem 6.2） | [▶ 1:28:14](https://youtu.be/4ek1XlEBids?t=5294) | `2.pdf` `6-27`–`6-31` |
| 應用二：第二 Borel-Cantelli 引理精煉（Theorem 6.3 & 4.4'） | [▶ 1:41:41](https://youtu.be/4ek1XlEBids?t=6101) | `2.pdf` `6-32`–`6-36` |
| 第六章總結與下週預告（Large Deviations、LIL） | [▶ 2:03:43](https://youtu.be/4ek1XlEBids?t=7423) | 預告 `3.pdf`（Section 9） |

---

## 1. 課程導論與參考書目

[▶ 00:00](https://youtu.be/4ek1XlEBids?t=0)

【口頭】本課程（**通訊高等機率**，Advanced Probability for Communications）的開設緣由，是老師在指導研究時發現：通訊理論論文中的許多方程式背後都仰賴高等機率論的嚴謹結果（例如大數法則、大偏差理論、中央極限定理的收斂速率等），而且現今的資料分析（Data Analytics）與大數據（Big Data）同樣大量建立在這些統計收斂性質之上。為了在一學期內完整涵蓋核心理論與證明，授課節奏會偏快，重點在於理解**定理為何成立與如何證明**，而非只背結論。

【口頭】[▶ 02:00](https://youtu.be/4ek1XlEBids?t=120) 課程主軸與三大部分參考文獻（對照 `1-syllabus20.pdf` pp. 2–3）：

1. **主教材**：Patrick Billingsley, *Probability and Measure*, 3rd Edition, Wiley, 1995（美國機率統計研究所經典教材）。本課精選其中與資料統計／通訊最相關的章節（Sections 6, 9, 20, 21, 22, 25, 26, 27, 28, 37），講義已整理完整，不需一定要購買紙本。
2. **進階專題一（Berry-Esseen 定理）**：William Feller, *An Introduction to Probability Theory and Its Applications*, 2nd ed., Vol. II, Wiley, 1971（老師形容 Feller 兩冊如機率界的百科全書／聖經，近代重要理論皆附完整證明）。【口頭】課堂上證明 Berry-Esseen 定理時，會改採**通訊系統與濾波器（filtering）及傅立葉轉換（Fourier transform）的觀點**，而非純數學機率學家的切入路徑，讀完再回頭看 Feller 會更透徹。
3. **進階專題二（順序統計量，Order Statistics）**：實務資料常含離群值（outlier），需先排序（sorting）再去除異常值；解碼（decoding）與解調（demodulation）時先排序再處理也常帶來意想不到的效果。因無單一完整教材，將從三本書（Herbert A. David 1981、Balakrishnan & Rao 1998、Ahsanullah & Nevzorov 2001）抽取基礎理論，並連結到**泛函中央極限定理（Functional Central Limit Theorem）**。

【講義補充】`1-syllabus20.pdf` p. 1 另有行政資訊（本集未詳述）：上課時間為週五 BCD（9:10–12:00）、教室 SC204；評分為作業 50% ＋ 期末研究報告（study report）50%。

---

## 2. 大數法則的通訊動機與期望值核心

[▶ 05:10](https://youtu.be/4ek1XlEBids?t=310)（`2.pdf` `6-1`–`6-2`）

### 為什麼通訊需要大數法則（Law of Large Numbers, LLN）？

- 【口頭】不管是機器學習（Machine Learning）、AI 或大數據，本質上都是在處理大量數據（large numbers）。若大量樣本的統計結果不會收斂，一切資料分析便無從談起。
- 【口頭】通訊理論的基石——**消息理論（Information Theory）中的 Shannon 三大定律**——本質上全都可以用大數法則證明（老師提到自己撰寫消息理論教科書時，便刻意統一用大數法則來證明三大定律）。
- **通訊中的「彙整（aggregated）」現象**（`6-1`）：
  - 通訊裝置不會只傳送一次就丟棄，而是連續傳送數十萬、數百萬次（例如期望一百萬次傳輸中錯誤不超過十次）；每次面對的雜訊（noise）與干擾（interference）都是大量微小因素（無論獨立或相依）疊加而成的綜合結果。
  - 通訊網路的系統負載（load）也是大量使用者與封包行為彙整的結果。
  - 講義上將「summing（相加）」刻意加上引號【口頭】：這裡的加法不限於十進位實數加法，而是指某種合適的彙整函數（aggregation）。
  - **大數法則的定位**：為大量隨機現象的彙整結果提供一個**簡化的統計模型（simplified statistical model）**，使理論分析（theoretical study）與實驗量測（empirical study）得以進行。

### 為什麼只要研究「平均（Mean）」就夠了？

[▶ 09:48](https://youtu.be/4ek1XlEBids?t=588)（`2.pdf` `6-2`）

面對一串**獨立同分布（independent and identically distributed, i.i.d.）**隨機變數 $X_1, X_2, X_3, \dots$，人腦無法直接理解一百萬筆原始數值，最先關心的彙整量是**期望值（mean）** $E\left[X_n\right]$，自然想問：能否用樣本平均 $\frac{1}{n}\left(X_1 + X_2 + \cdots + X_n\right)$ 來估計 $E\left[X_n\right]$？

【口頭】若我們想估計的不是平均本身，而是**雜訊能量**（振幅平方的期望值 $E\left[X_n^2\right]$）、三階動差 $E\left[X_n^3\right]$ 或其他函數期望值 $E\left[f(X_n)\right]$，是否需要為每種函數另立新定理？

答案是**不需要**！只要定義新的 i.i.d. 隨機變數序列 $Y_n = f\left(X_n\right)$（在函數 $f\left(\cdot\right)$ 滿足適當可測條件下），估計 $E\left[f(X_n)\right]$ 就完全等價於估計 $Y_n$ 的平均：

$$
\frac{Y_1 + Y_2 + \cdots + Y_n}{n} = \frac{f\left(X_1\right) + f\left(X_2\right) + \cdots + f\left(X_n\right)}{n} \longrightarrow E\left[Y_n\right] = E\left[f\left(X_n\right)\right].
$$

因此，大數法則只需針對**「平均」**建立收斂定理，就足以涵蓋所有函數的統計估計。

---

## 3. 強大數法則與弱大數法則的關鍵差異

[▶ 12:50](https://youtu.be/4ek1XlEBids?t=770)（`2.pdf` `6-3`–`6-5`）

### 3.1 符號約定與強／弱法則定義

講義 `6-3` 明確規定全課程的機率與集合記號：

- **事件（event）**用**中括號** $\left[\,\cdot\,\right]$ 表示，例如 $\left[X > 0\right]$；其機率記為 $\Pr\left[X > 0\right]$（由隨機變數所定義的事件機率）。
- **集合（set）**用**大括號** $\left\{\,\cdot\,\right\}$ 表示，例如 $\left\{x \in \mathcal{X} : x > 0\right\}$；在機率測度（probability measure）$P$ 或 $P_X$ 下的機率記為 $P\left(\left\{x \in \mathcal{X} : x > 0\right\}\right)$ 或 $P_X\left(\left\{x \in \mathcal{X} : x > 0\right\}\right)$。

大數法則分為**強大數法則（Strong Law of Large Numbers, SLLN）**與**弱大數法則（Weak Law of Large Numbers, WLLN）**，兩者在數學形式上最核心的差異在於**極限放在機率括號裡面還是外面**：

1. **強大數法則（極限在內）**：
   $$
   \Pr\left[\lim_{n \to \infty} \frac{1}{n}\left(X_1 + X_2 + \cdots + X_n\right) = m\right] = 1.
   $$
   對應術語：**以機率 1 收斂（convergence with probability one, w.p.1）**（或幾乎必然收斂，almost surely）。
2. **弱大數法則（極限在外）**：對任意 $\varepsilon > 0$，
   $$
   \lim_{n \to \infty} \Pr\left[\left|\frac{1}{n}\left(X_1 + X_2 + \cdots + X_n\right) - m\right| < \varepsilon\right] = 1.
   $$
   對應術語：**依機率收斂（convergence in probability）**。

【口頭】[▶ 14:00](https://youtu.be/4ek1XlEBids?t=840) 各種不同名字的大數法則（例如 Kolmogorov 大數法則、後續第 12 集會講的 Ninness 大數法則），目標結論都是上述兩式之一，真正的差異在於**各自給出什麼充分條件（sufficient conditions）讓強／弱法則成立**。在通訊應用上，例如 Shannon 三大定律其實只需要弱大數法則（in probability）就夠了 [▶ 22:02](https://youtu.be/4ek1XlEBids?t=1322)。

---

### 3.2 反例：打字機序列（依機率收斂但幾乎處處極限不存在）

[▶ 16:55](https://youtu.be/4ek1XlEBids?t=1015)（`2.pdf` `6-4`–`6-5`）

為什麼「極限在內」比「極限在外」強得多？因為把極限放在裡面時，**隨機變數序列的極限必須先存在**，才談得上計算它等於 $m$ 的機率；把極限放在外面時，只要對每個 $n$ 都能算出機率值（實數），再看這串實數的極限即可。

**構造反例（打字機序列，typewriter sequence）**：
對任意正整數 $i, j \in \mathbb{N}$，在區間 $\left[0, 1\right)$ 上定義指示函數：

$$
f_{i,j}\left(\omega\right) =
\begin{cases}
1, & \text{if } \left(j - 1\right) 2^{-i} \le \omega < j 2^{-i}, \\
0, & \text{otherwise.}
\end{cases}
$$

幾何上就是把 $\left[0, 1\right)$ 依序對半切（$i=1$ 切 2 塊：$f_{1,1}, f_{1,2}$）、四等分（$i=2$ 切 4 塊：$f_{2,1}, f_{2,2}, f_{2,3}, f_{2,4}$）、八等分（$i=3$ 切 8 塊）……每一塊輪流高度為 $1$，其餘為 $0$。

設隨機變數 $Z$ 在 $\left[0, 1\right)$ 上服從均勻分布（uniform distribution），定義二元隨機變數序列 $Y_1, Y_2, Y_3, \dots$ 為

$$
Y_n = f_{i,j}\left(Z\right), \quad \text{其中 } i = \left\lfloor \log_2\left(n + 1\right) \right\rfloor,\quad j = n + 2 - 2^i.
$$

驗算前六項對應：
- $n=1$：$i=1, j=1 \implies Y_1 = f_{1,1}(Z)$（在 $[0, 1/2)$ 為 $1$）
- $n=2$：$i=1, j=2 \implies Y_2 = f_{1,2}(Z)$（在 $[1/2, 1)$ 為 $1$）
- $n=3, 4, 5, 6$：$i=2, j=1,2,3,4 \implies Y_3=f_{2,1}(Z), Y_4=f_{2,2}(Z), Y_5=f_{2,3}(Z), Y_6=f_{2,4}(Z)$（例如 $Y_6$ 在 $[3/4, 1)$ 為 $1$，機率 $25\%$；其餘為 $0$，機率 $75\%$）。

**比較兩種收斂**：
1. **極限在內（with probability 1）不成立**：對**每一個**固定的 $z \in \left[0, 1\right)$，無論 $i$ 多大，把 $\left[0, 1\right)$ 切成 $2^i$ 塊時，$z$ 必定恰好落在某一塊內（使 $f_{i,j}(z) = 1$）且落在其餘 $2^i - 1$ 塊外（使 $f_{i,j'}(z) = 0$）。因此數列 $Y_n(z)$ 會**永遠在 $0$ 與 $1$ 之間無限次震盪**，$\lim_{n \to \infty} Y_n(z)$ 對任何 $z \in [0, 1)$ 都不存在，寫 $\Pr\left[\lim_{n \to \infty} Y_n = 0\right]$ 甚至沒有意義（或該收斂事件為空集合，機率為 $0$）。
2. **極限在外（in probability）成立**：對任意 $0 < \varepsilon < 1$（若 $\varepsilon \ge 1$ 則機率恆為 $1$），因為 $Y_n$ 只取值 $0$ 或 $1$，事件 $\left[\left|Y_n - 0\right| < \varepsilon\right]$ 等價於 $\left[Y_n = 0\right]$：
   $$
   \begin{aligned}
   \lim_{n \to \infty} \Pr\left[\left|Y_n - 0\right| < \varepsilon\right]
   &= \lim_{n \to \infty} \Pr\left[\left|f_{\left\lfloor \log_2(n+1) \right\rfloor,\, n + 2 - 2^{\left\lfloor \log_2(n+1) \right\rfloor}}\left(Z\right)\right| < \varepsilon\right] \\
   &= \lim_{n \to \infty} \Pr\left[f_{\left\lfloor \log_2(n+1) \right\rfloor,\, n + 2 - 2^{\left\lfloor \log_2(n+1) \right\rfloor}}\left(Z\right) = 0\right] \\
   &= \lim_{n \to \infty} \left(1 - 2^{-\left\lfloor \log_2(n+1) \right\rfloor}\right) = 1.
   \end{aligned}
   $$

結論：$Y_n$ **依機率收斂到 $0$**，但**不以機率 $1$ 收斂到 $0$**。這說明強法則確實嚴格強於弱法則；而接下來要問的核心問題就是：**既然強法則把極限放在括號裡面，究竟要怎麼證明它？答案是 Borel-Cantelli 引理。**

---

## 4. Borel-Cantelli 引理與 Kolmogorov 0-1 律

[▶ 22:34](https://youtu.be/4ek1XlEBids?t=1354)（`2.pdf` `6-6`–`6-11`）

### 4.1 上極限事件 $\limsup A_n$ 與「無限多次發生（i.o.）」

[▶ 24:07](https://youtu.be/4ek1XlEBids?t=1447)（`2.pdf` `6-6`–`6-7`）

給定事件序列 $\left\{A_n\right\}_{n=1}^{\infty}$，定義集合序列的**上極限（limit superior）**：

$$
\limsup_{n \to \infty} A_n \equiv \bigcap_{n=1}^{\infty} \bigcup_{k=n}^{\infty} A_k.
$$

- **直覺與翻譯**：先對尾端取聯集 $\bigcup_{k=n}^{\infty} A_k$（相當於「從第 $n$ 步之後至少還會發生一次」，類比取 $\sup$），再對所有 $n \ge 1$ 取交集（類比取 $\inf$，要求無論從哪個 $n$ 開始往後看，都還會再發生）。
- **物理與統計意義**：
  $$
  \omega \in \limsup_{n \to \infty} A_n \iff \omega \text{ 屬於無限多個 } A_n \text{（簡記為 } A_n\ \text{i.o., infinitely often）}.
  $$
  【口頭】若某個現象 $\omega$ 只在有限次觀察中出現（例如只在 $A_1, A_5, A_7$ 出現），則當 $n \ge 8$ 時 $\omega \notin \bigcup_{k=8}^{\infty} A_k$，因此 $\omega \notin \limsup_{n \to \infty} A_n$。在大量資料的漸近統計裡，**只發生有限次的現象不會影響最終統計極限，可以忽略；唯有發生無限多次的現象才會影響長期行為。**

#### 例子：二進位展開（Dyadic Expansion）[▶ 27:41](https://youtu.be/4ek1XlEBids?t=1661)（`2.pdf` `6-6`–`6-7`）

對任意 $\omega \in \left[0, 1\right)$，將其寫成二進位小數展開 $\omega = .d_1 d_2 d_3 \cdots = \sum_{n=1}^{\infty} d_n 2^{-n}$，其中第 $n$ 個位元 $d_n = d_n(\omega) \in \{0, 1\}$ 是 $\omega$ 的函數（例如 $d_1(\omega) = 0$ 若 $0 \le \omega < 1/2$，$1$ 若 $1/2 \le \omega < 1$）。定義事件

$$
A_n = \left\{\omega \in \left[0, 1\right) : d_n(\omega) = 0\right\}.
$$

逐項列出：
- $A_1 = \left[0, \frac{1}{2}\right)$
- $A_2 = \left[0, \frac{1}{4}\right) \cup \left[\frac{1}{2}, \frac{3}{4}\right)$
- $A_3 = \left[0, \frac{1}{8}\right) \cup \left[\frac{1}{4}, \frac{3}{8}\right) \cup \left[\frac{1}{2}, \frac{5}{8}\right) \cup \left[\frac{3}{4}, \frac{7}{8}\right)$

（註：在標準不以無限循環 $1$ 結尾的 dyadic 展開約定下，每個 $\omega \in [0, 1)$ 都有無限多個位元為 $0$。）因此對任意 $n$，$\bigcup_{k=n}^{\infty} A_k = \left[0, 1\right)$，故

$$
\limsup_{n \to \infty} A_n = \bigcap_{n=1}^{\infty} \bigcup_{k=n}^{\infty} A_k = \bigcap_{n=1}^{\infty} \left[0, 1\right) = \left[0, 1\right).
$$

換言之，$\left[0, 1\right)$ 中的每一個數都會無限多次落在 $\left\{A_n\right\}_{n=1}^{\infty}$ 中。

---

### 4.2 Kolmogorov 機率三大公設與第一 Borel-Cantelli 引理

[▶ 29:42](https://youtu.be/4ek1XlEBids?t=1782)（`2.pdf` `6-6`, `6-8`）

#### 定義：機率測度（Probability Measure，Kolmogorov 三大公設）

> ⚠️ 待確認：[▶ 29:42](https://youtu.be/4ek1XlEBids?t=1782) 講義 `2.pdf` `6-8` 與老師口頭皆寫／說「Kolmogorov axioms (1936)」，但一般文獻記載 Kolmogorov 公理化著作發表年份為 1933 年（原文待核對）。

設 $\left(S, \mathcal{F}\right)$ 為一個可測空間（measurable space），集合函數 $P : \mathcal{F} \to \mathbb{R}$ 滿足下列三條公設，則稱 $P$ 為**機率測度**：

1. **非負性（non-negativity）**：對所有 $A \in \mathcal{F}$，$P\left(A\right) \ge 0$。
2. **單位測度（unit measure）**：$P\left(S\right) = 1$。
3. **可數可加性（countable additivity / $\sigma$-additivity）**：若 $A_1, A_2, \dots \in \mathcal{F}$ 為兩兩互斥（disjoint）集合序列，則
   $$
   P\left(\bigcup_{k=1}^{\infty} A_k\right) = \sum_{k=1}^{\infty} P\left(A_k\right).
   $$

【口頭】[▶ 31:45](https://youtu.be/4ek1XlEBids?t=1905) 公設不需證明，它定義了我們所處的數學世界（就像歐氏幾何假設平行線不相交，而投影幾何假設平行線相交於無窮遠處，在密碼／安全領域也有應用；量子領域偶爾會考慮次可加性 sub-additivity）。從上述三條公設立即推得兩條常用性質：
- **單調性**：若 $A \subset B$，因 $B = A \cup \left(B \setminus A\right)$ 且兩者互斥，由公設 3 與公設 1 得 $P\left(B\right) = P\left(A\right) + P\left(B \setminus A\right) \ge P\left(A\right)$。
- **可數次可加性（union bound）**：對未必互斥的事件序列，$P\left(\bigcup_{k=m}^{\infty} A_k\right) \le \sum_{k=m}^{\infty} P\left(A_k\right)$。

#### Theorem 4.3（第一 Borel-Cantelli 引理，The First Borel-Cantelli Lemma）

若事件序列 $\left\{A_n\right\}_{n=1}^{\infty}$ 的機率級數收斂，即 $\sum_{k=1}^{\infty} P\left(A_k\right) < \infty$，則

$$
P\left(\limsup_{n \to \infty} A_n\right) = P\left(A_n\ \text{i.o.}\right) = 0.
$$

**注意**：此引理**不需要任何獨立性假設**！

**證明**（`2.pdf` `6-8`）：
1. 由定義，交集一定包含於其中任一項，故對任意正整數 $m$：
   $$
   \limsup_{n \to \infty} A_n = \bigcap_{j=1}^{\infty} \bigcup_{k=j}^{\infty} A_k \subset \bigcup_{k=m}^{\infty} A_k.
   $$
2. 由測度單調性（$A \subset B \implies P(A) \le P(B)$）與可數次可加性：
   $$
   P\left(\limsup_{n \to \infty} A_n\right) \le P\left(\bigcup_{k=m}^{\infty} A_k\right) \le \sum_{k=m}^{\infty} P\left(A_k\right) \quad \forall\, m \ge 1.
   $$
3. 因為 $\sum_{k=1}^{\infty} P\left(A_k\right) < \infty$，收斂級數的尾端和必趨近於 $0$：
   $$
   \lim_{m \to \infty} \sum_{k=m}^{\infty} P\left(A_k\right) = 0.
   $$
   又因機率非負，故 $P\left(\limsup_{n \to \infty} A_n\right) = 0$。$\blacksquare$

---

### 4.3 第二 Borel-Cantelli 引理與簡化版 Kolmogorov 0-1 律

[▶ 36:24](https://youtu.be/4ek1XlEBids?t=2184)（`2.pdf` `6-9`–`6-11`）

#### Theorem 4.4（第二 Borel-Cantelli 引理，The Second Borel-Cantelli Lemma）

若 $\left\{A_n\right\}_{n=1}^{\infty}$ 在機率測度 $P$ 下為**獨立（independent）事件序列**，且級數發散，即 $\sum_{k=1}^{\infty} P\left(A_k\right) = \infty$，則

$$
P\left(\limsup_{n \to \infty} A_n\right) = 1.
$$

**證明**（`2.pdf` `6-9`–`6-10`）：
1. 因要利用「獨立性」（交集機率等於機率相乘），先從補集的交集出發。對任意正整數 $m$：
   $$
   \begin{aligned}
   P\left(\bigcap_{k=m}^{\infty} A_k^c\right)
   &= \prod_{k=m}^{\infty} P\left(A_k^c\right) && \text{（獨立性）} \\
   &= \prod_{k=m}^{\infty} \left[1 - P\left(A_k\right)\right] \\
   &\le \exp\left(-\sum_{k=m}^{\infty} P\left(A_k\right)\right) && \text{（利用 } 1 - x \le e^{-x}\ \forall\, x \in \mathbb{R}\text{）} \\
   &= 0 && \text{（因 } \sum_{k=1}^{\infty} P\left(A_k\right) = \infty \implies \sum_{k=m}^{\infty} P\left(A_k\right) = \infty\text{）}.
   \end{aligned}
   $$
   （註：嚴格來說，無窮交集 $\bigcap_{k=m}^{\infty} A_k^c = \lim_{N \to \infty} \bigcap_{k=m}^{N} A_k^c$，對每個有限 $N$ 乘積 $\prod_{k=m}^{N} [1 - P(A_k)] \le \exp(-\sum_{k=m}^{N} P(A_k))$，再取 $N \to \infty$ 即得 $0$。）
2. 接著套用 De Morgan 定律與可數次可加性：
   $$
   \begin{aligned}
   P\left(\limsup_{n \to \infty} A_n\right)
   &= P\left(\bigcap_{m=1}^{\infty} \bigcup_{k=m}^{\infty} A_k\right) \\
   &= 1 - P\left(\left(\bigcap_{m=1}^{\infty} \bigcup_{k=m}^{\infty} A_k\right)^c\right) \\
   &= 1 - P\left(\bigcup_{m=1}^{\infty} \bigcap_{k=m}^{\infty} A_k^c\right) && \text{（De Morgan 定律）} \\
   &\ge 1 - \sum_{m=1}^{\infty} P\left(\bigcap_{k=m}^{\infty} A_k^c\right) && \text{（可數次可加性）} \\
   &= 1 - \sum_{m=1}^{\infty} 0 = 1.
   \end{aligned}
   $$
   因機率不超過 $1$，故 $P\left(\limsup_{n \to \infty} A_n\right) = 1$。$\blacksquare$

【口頭】第一 Borel-Cantelli 引理直覺範例 [▶ 39:27](https://youtu.be/4ek1XlEBids?t=2367)：講完兩條引理後，老師不照講義而另舉一個例子——在 $\left[0, 1\right]$ 上以均勻測度觀察事件，$A_1 = [0, 1]$（機率 $1$），之後越來越懶得收集資料：$A_2 = [1/2, 1]$（機率 $1/2$）、$A_3 = [0, 1/4]$（機率 $1/4$）、$A_4 = [1/8, 1/4]$（機率 $1/8$）……因為等比級數 $1 + \frac{1}{2} + \frac{1}{4} + \frac{1}{8} + \cdots = 2 < \infty$，總機率量太小了，幾乎所有點都在有限步之後再也不會被觀測到，因此會無限次出現的點集合機率為 $0$。

#### 二進位展開續論與簡化版 Kolmogorov 0-1 律 [▶ 41:30](https://youtu.be/4ek1XlEBids?t=2490)（`2.pdf` `6-11`）

承接二進位展開例子：若 $d_n$ 為獨立公平硬幣第 $n$ 次投擲結果（使 $\omega = .d_1 d_2 d_3 \cdots$ 均勻分布於 $[0, 1)$），則 $A_n = \{\omega \in [0, 1) : d_n(\omega) = 0\}$ 彼此獨立且 $P(A_n) = 1/2$，級數發散，故 $P(\limsup A_n) = 1$。

更一般地，由於非負級數 $\sum_{k=1}^{\infty} P\left(A_k\right)$ **要麼收斂、要麼發散**，沒有第三種可能，結合第一與第二 Borel-Cantelli 引理立即得到：

#### Theorem（簡化版 Theorem 4.5：Kolmogorov's Zero-One Law）

若 $A_1, A_2, \dots$ 在機率測度 $P$ 下為**獨立事件序列**，則 $P\left(\limsup_{n \to \infty} A_n\right)$ **只能是 $0$ 或 $1$**，不可能出現任何介於其間的數值（例如 $0.8$）——唯有事件彼此**相依（dependent）**時，才可能出現中間值。

換句話說，對獨立事件序列，「無限多次發生」這件事不是**確定發生（certainty，機率 $1$）**，就是**不可能發生（impossible，機率 $0$）**。

---

## 5. 用第一 Borel-Cantelli 引理證明強大數法則（Theorem 6.1）

[▶ 44:37](https://youtu.be/4ek1XlEBids?t=2677)（`2.pdf` `6-12`–`6-16`）

#### Theorem 6.1（四階中心動差有界下的強大數法則）

若 $X_1, X_2, \dots$ 為 i.i.d. 隨機變數，具有**有界的四階中心動差（bounded fourth central moment）**，即 $E\left[\left(X_n - m\right)^4\right] < \infty$，且期望值 $E\left[X_n\right] = m$（有限實數），則**強大數法則成立**：

$$
\Pr\left[\lim_{n \to \infty} \frac{1}{n}\left(X_1 + X_2 + \cdots + X_n\right) = m\right] = 1.
$$

【口頭】這裡要求四階中心動差有限，是為了讓現階段的證明簡潔易懂；後續章節（例如 Section 22）會逐步拿掉四階動差甚至變異數的強條件，只保留一階期望值存在（甚至推廣到相依序列）。

### 5.1 將「極限存在且等於 $m$」翻譯成可數集合運算

[▶ 46:08](https://youtu.be/4ek1XlEBids?t=2768)（`2.pdf` `6-12`–`6-14`）

1. **微積分 $\varepsilon$-$N$ 定義**：數列 $\lim_{n \to \infty} a_n = a$（有限實數）若且唯若
   $$
   \left(\forall\, \varepsilon > 0\right)\left(\exists\, N\right)\left(\forall\, n > N\right)\ \left|a_n - a\right| < \varepsilon.
   $$
2. **為何要把實數 $\varepsilon$ 換成可數的 $1/j$？**
   因所有正實數 $\varepsilon > 0$ 是**不可數（uncountable）**的，而數學上**不可數個 $0$ 的總和不一定是 $0$**（在測度論上無法套用可數次可加性）。幸好對任何 $\varepsilon > 0$ 都存在正整數 $j$ 使 $1/j < \varepsilon$，因此原敘述完全等價於：
   $$
   \left(\forall\, \text{integer } j > 0\right)\left(\exists\, N\right)\left(\forall\, n > N\right)\ \left|a_n - a\right| < \frac{1}{j}.
   $$
3. **翻譯成集合論語言（`∀` 對應交集 $\bigcap$，`∃` 對應聯集 $\bigcup$）**：
   將所有樣本路徑視為無限維實數序列 $x = \left(x_1, x_2, \dots\right) \in \mathbb{R}^\infty$，並定義壞事件（誤差達到 $\varepsilon$ 以上）：
   $$
   A_n\left(\varepsilon\right) \equiv \left\{x \in \mathbb{R}^\infty : \left|\frac{1}{n}\left(x_1 + x_2 + \cdots + x_n\right) - m\right| \ge \varepsilon\right\}.
   $$
   則「樣本平均收斂到 $m$」的集合可寫成：
   $$
   \begin{aligned}
   \left\{x \in \mathbb{R}^\infty : \lim_{n \to \infty} \frac{1}{n}\left(x_1 + \cdots + x_n\right) = m\right\}
   &= \bigcap_{j=1}^{\infty} \bigcup_{N=1}^{\infty} \bigcap_{n=N+1}^{\infty} \left\{x \in \mathbb{R}^\infty : \left|\frac{1}{n}\left(x_1 + \cdots + x_n\right) - m\right| < \frac{1}{j}\right\} \\
   &= \bigcap_{j=1}^{\infty} \bigcup_{N=1}^{\infty} \bigcap_{n=N+1}^{\infty} A_n^c\left(\frac{1}{j}\right).
   \end{aligned}
   $$
4. **取補集（De Morgan 定律），現出 $\limsup$ 原形**：
   $$
   \begin{aligned}
   \left\{x \in \mathbb{R}^\infty : \lim_{n \to \infty} \frac{1}{n}\left(x_1 + \cdots + x_n\right) = m\right\}^c
   &= \bigcup_{j=1}^{\infty} \bigcap_{N=1}^{\infty} \bigcup_{n=N+1}^{\infty} A_n\left(\frac{1}{j}\right) \\
   &= \bigcup_{j=1}^{\infty} \limsup_{n \to \infty} A_n\left(\frac{1}{j}\right).
   \end{aligned}
   $$
5. **套用第一 Borel-Cantelli 引理與可數次可加性**：
   只要對每一個正整數 $j$ 都能證明 $\sum_{n=1}^{\infty} P\left(A_n\left(1/j\right)\right) < \infty$，由第一 Borel-Cantelli 引理即有 $P\left(\limsup_{n \to \infty} A_n\left(1/j\right)\right) = 0$，進而
   $$
   \begin{aligned}
   P\left(\left\{x \in \mathbb{R}^\infty : \lim_{n \to \infty} \frac{1}{n}\left(x_1 + \cdots + x_n\right) = m\right\}^c\right)
   &= P\left(\bigcup_{j=1}^{\infty} \limsup_{n \to \infty} A_n\left(\frac{1}{j}\right)\right) \\
   &\le \sum_{j=1}^{\infty} P\left(\limsup_{n \to \infty} A_n\left(\frac{1}{j}\right)\right) \\
   &= \sum_{j=1}^{\infty} 0 = 0.
   \end{aligned}
   $$
   因此收斂事件本身機率為 $1$！

（這就立即給出 `2.pdf` `6-16` 的**推論 Corollary**：對**每一個**任意小的 $\varepsilon > 0$（即 $\forall\, \varepsilon > 0$），只要 $\sum_{n=1}^{\infty} \Pr\left[\left|\frac{1}{n}\left(X_1 + \cdots + X_n\right) - m\right| \ge \varepsilon\right] < \infty$，則強大數法則必成立。）

---

### 5.2 Markov 與 Lyapunov 不等式展開四次方

[▶ 54:48](https://youtu.be/4ek1XlEBids?t=3288)（`2.pdf` `6-15`）

本步會預先使用兩個重要不等式（將在 Section 20/21 正式證明）：
- **Markov 不等式（Markov's inequality）**：對任意 $\alpha > 0$ 與 $k > 0$，
  $$
  \Pr\left[\left|Z\right| \ge \alpha\right] \le \frac{1}{\alpha^k} E\left[\left|Z\right|^k\right].
  $$
- **Lyapunov 不等式（Lyapunov's inequality）**：對 $0 < \alpha \le \beta$，
  $$
  E^{1/\alpha}\left[\left|Z\right|^\alpha\right] \le E^{1/\beta}\left[\left|Z\right|^\beta\right].
  $$
  特別取 $\alpha = 2, \beta = 4$ 並兩邊平方，可得**高階動差控制低階動差**：
  $$
  E\left[\left|Z\right|^2\right] \le E^{1/2}\left[\left|Z\right|^4\right] \implies \left(E\left[\left|Z\right|^2\right]\right)^2 \le E\left[\left|Z\right|^4\right].
  $$

**正式估計 $P\left(A_n(\varepsilon)\right)$**：

$$
\begin{aligned}
P\left(A_n\left(\varepsilon\right)\right)
&= \Pr\left[\left|\left(X_1 - m\right) + \left(X_2 - m\right) + \cdots + \left(X_n - m\right)\right| \ge n\varepsilon\right] \\
&\le \frac{1}{n^4 \varepsilon^4} E\left[\left(\left(X_1 - m\right) + \left(X_2 - m\right) + \cdots + \left(X_n - m\right)\right)^4\right] && \text{（Markov 不等式，} k = 4\text{）}.
\end{aligned}
$$

展開四次方並取期望值：令 $Y_i = X_i - m$，因 $Y_1, \dots, Y_n$ 彼此獨立且 $E\left[Y_i\right] = 0$，展開式中凡是含有**任何一次方因子**的項（即 $Y_i^3 Y_j$、$Y_i^2 Y_j Y_k$、$Y_i Y_j Y_k Y_\ell$，下標互異），由獨立性拆成期望值乘積後都會乘到 $E\left[Y_i\right] = 0$ 而全數消失！只剩下兩種非零項：
1. 四次方項 $Y_i^4$：共 $n$ 項。
2. 兩兩平方乘積項 $Y_i^2 Y_j^2$（$i < j$）：每組無序對 $\{i, j\}$ 出現 $\binom{4}{2} = 6$ 次，共有 $\binom{n}{2} = \frac{n(n-1)}{2}$ 組。

因此（記同分布之代表變數為 $X$）：

$$
\begin{aligned}
P\left(A_n\left(\varepsilon\right)\right)
&\le \frac{1}{n^4 \varepsilon^4} \left( \sum_{i=1}^{n} E\left[\left(X_i - m\right)^4\right] + \binom{4}{2} \sum_{i=1}^{n} \sum_{j=i+1}^{n} E\left[\left(X_i - m\right)^2\right] E\left[\left(X_j - m\right)^2\right] \right) \\
&\le \frac{1}{n^4 \varepsilon^4} \left( \sum_{i=1}^{n} 1 + \binom{4}{2} \sum_{i=1}^{n} \sum_{j=i+1}^{n} 1 \right) E\left[\left(X - m\right)^4\right] && \text{（Lyapunov 不等式：} E\left[Y_i^2\right] E\left[Y_j^2\right] \le E\left[\left(X - m\right)^4\right]\text{）} \\
&= \frac{1}{n^4 \varepsilon^4} \left( n + 6 \cdot \frac{n\left(n - 1\right)}{2} \right) E\left[\left(X - m\right)^4\right] \\
&= \frac{n\left(3n - 2\right)}{n^4 \varepsilon^4} E\left[\left(X - m\right)^4\right] = \frac{3n - 2}{n^3 \varepsilon^4} E\left[\left(X - m\right)^4\right].
\end{aligned}
$$

因為 $\frac{3n - 2}{n^3} = O\left(\frac{1}{n^2}\right)$，而 $p$-級數 $\sum_{n=1}^{\infty} \frac{1}{n^2} < \infty$，再加上 $E\left[\left(X - m\right)^4\right] < \infty$，故對任意 $\varepsilon > 0$：

$$
\sum_{n=1}^{\infty} P\left(A_n\left(\varepsilon\right)\right) < \infty.
$$

由第一 Borel-Cantelli 引理，Theorem 6.1 得證。$\blacksquare$

（以下**不是逐字稿內容**，是依第一 Borel-Cantelli 引理的收斂條件推論的：為何這裡不能只用 $k=2$？若只取二次方展開，上界為 $O(1/n)$，調和級數 $\sum 1/n$ 發散，無法套用第一 Borel-Cantelli 引理；取四次方才把階數壓到 $O(1/n^2)$ 使其可加和。）

---

## 6. 強大數法則蘊含弱大數法則，以及弱大數法則驗證

[▶ 59:25](https://youtu.be/4ek1XlEBids?t=3565)（`2.pdf` `6-17`–`6-20`）

### 6.1 證明強大數法則蘊含弱大數法則

#### Lemma（Strong Law Implies Weak Law）

若強大數法則成立，則弱大數法則必成立（等價說法：**以機率 1 收斂蘊含依機率收斂**）。

**證明**（`2.pdf` `6-17`–`6-19`）：
任給固定 $\varepsilon > 0$（注意下行對 $\varepsilon' > 0$ 取交集，如第 5 節說明理解為對可數序列 $\varepsilon' = 1/j$ 取交集）。先由極限定義寫出：

$$
\begin{aligned}
\Pr\left[\lim_{n \to \infty} \frac{1}{n}\left(X_1 + \cdots + X_n\right) = m\right]
&= \Pr\left[\left(\forall\, \varepsilon' > 0\right)\left(\exists\, N\right)\left(\forall\, n \ge N\right)\ \left|\frac{1}{n}\left(X_1 + \cdots + X_n\right) - m\right| < \varepsilon'\right] \\
&= P\left(\bigcap_{\varepsilon' > 0} \bigcup_{N=1}^{\infty} \bigcap_{n=N}^{\infty} \left\{x \in \mathbb{R}^\infty : \left|\frac{1}{n}\left(x_1 + \cdots + x_n\right) - m\right| < \varepsilon'\right\}\right) \\
&\le P\left(\bigcup_{N=1}^{\infty} \bigcap_{n=N}^{\infty} \left\{x \in \mathbb{R}^\infty : \left|\frac{1}{n}\left(x_1 + \cdots + x_n\right) - m\right| < \varepsilon\right\}\right) \quad \text{（去掉對其他 } \varepsilon' \text{ 的交集，集合變大）}.
\end{aligned}
$$

定義尾端事件

$$
B_N \equiv \bigcap_{n=N}^{\infty} \left\{x \in \mathbb{R}^\infty : \left|\frac{1}{n}\left(x_1 + \cdots + x_n\right) - m\right| < \varepsilon\right\}.
$$

觀察到 $N$ 越大、取交集的條件越少，因此 $\left\{B_N\right\}$ 是**單調遞增（monotonically increasing）集合序列**：

$$
B_1 \subset B_2 \subset \cdots \subset B_N \subset B_{N+1} \subset \cdots, \quad \text{即 } B_N \uparrow \bigcup_{N=1}^{\infty} B_N.
$$

【口頭】[▶ 1:02:33](https://youtu.be/4ek1XlEBids?t=3753) **互斥差分技巧（測度由下連續性的證明，Cover《消息理論》也常使用）**：因為 Kolmogorov 第三公設只對**互斥集合**成立，令

$$
C_1 = B_1, \qquad C_N = B_N \setminus B_{N-1} \quad \left(N > 1\right).
$$

則 $\left\{C_N\right\}_{N=1}^{\infty}$ 兩兩互斥，且對每個 $N$ 滿足 $\bigcup_{n=1}^{N} C_n = B_N$ 及 $\bigcup_{N=1}^{\infty} C_N = \bigcup_{N=1}^{\infty} B_N$。由公設 3：

$$
\begin{aligned}
P\left(\bigcup_{N=1}^{\infty} B_N\right)
&= P\left(\bigcup_{N=1}^{\infty} C_N\right)
= \sum_{N=1}^{\infty} P\left(C_N\right)
= \lim_{N \to \infty} \sum_{n=1}^{N} P\left(C_n\right)
= \lim_{N \to \infty} P\left(B_N\right) \\
&= \lim_{N \to \infty} P\left(\bigcap_{n=N}^{\infty} \left\{x \in \mathbb{R}^\infty : \left|\frac{1}{n}\left(x_1 + \cdots + x_n\right) - m\right| < \varepsilon\right\}\right) \\
&\le \lim_{N \to \infty} P\left(\left\{x \in \mathbb{R}^\infty : \left|\frac{1}{N}\left(x_1 + \cdots + x_N\right) - m\right| < \varepsilon\right\}\right) && \text{（只保留 } n = N \text{ 一項，集合變大）} \\
&= \lim_{N \to \infty} \Pr\left[\left|\frac{1}{N}\left(X_1 + \cdots + X_N\right) - m\right| < \varepsilon\right].
\end{aligned}
$$

（註：更嚴謹地說，倒數第二行應先寫成 $\liminf_{N \to \infty}$，但當左側等於 $1$ 時，配合每個機率值均 $\le 1$，夾擠定理立即保證右側極限存在且必等於 $1$。）

綜上，我們證得：

$$
\Pr\left[\lim_{n \to \infty} \frac{1}{n}\left(X_1 + \cdots + X_n\right) = m\right] \le \lim_{n \to \infty} \Pr\left[\left|\frac{1}{n}\left(X_1 + \cdots + X_n\right) - m\right| < \varepsilon\right].
$$

若左側為 $1$，因機率上限為 $1$，右側必為 $1$，弱大數法則成立。$\blacksquare$

---

### 6.2 有限變異數下的弱大數法則與非必要性

[▶ 1:07:12](https://youtu.be/4ek1XlEBids?t=4032)（`2.pdf` `6-20`）

#### Lemma（有限變異數下的弱大數法則）

若 $X_1, X_2, \dots$ 為 i.i.d. 隨機變數，具有**有界變異數（bounded variance）**（通訊觀點：能量有限），且 $E\left[X_n\right] = m$，則弱大數法則成立。

**證明**：直接套用 **Chebyshev 不等式**（即 Markov 不等式取 $k=2$ 且以均值為中心）：

$$
\Pr\left[\left|\frac{1}{n}\left(X_1 + X_2 + \cdots + X_n\right) - m\right| \ge \varepsilon\right]
\le \frac{\operatorname{Var}\left[\frac{1}{n}\sum_{i=1}^{n} X_i\right]}{\varepsilon^2}
= \frac{\frac{1}{n^2} \cdot n \operatorname{Var}\left[X_1\right]}{\varepsilon^2}
= \frac{\operatorname{Var}\left[X_1\right]}{n\varepsilon^2} \xrightarrow{n \to \infty} 0. \qquad \blacksquare
$$

**問題（必要性檢驗）**：在 i.i.d. 假設下，「有限變異數」是否是弱大數法則成立的**必要條件**？
**答案：否！**（`6-20`）【口頭】[▶ 1:08:12](https://youtu.be/4ek1XlEBids?t=4092) 有限變異數條件還可以被進一步弱化；老師指出在許多相依（dependent）或能量（變異數）非有限的情況下，弱大數法則依然成立。

---

## 7. 弱大數法則的推廣：隨機排列與交錯器循環數（Example 6.3）

[▶ 1:08:43](https://youtu.be/4ek1XlEBids?t=4123)（`2.pdf` `6-21`–`6-26`）

當隨機變數**不同分布**（非 i.i.d.，例如網路封包流量或通訊系統元件分析），大數法則不一定以「總和除以樣本數 $n$」的形式出現，而是可以推廣成「**總和除以總和的期望值 $S_n / E[S_n] \to 1$**」。講義以**隨機排列（permutation）**——通訊上稱為**交錯器（interleaver）**——的循環數分析作為範例。

### 7.1 機率空間、循環分解與隨機變數的嚴謹定義

1. **機率空間 $\left(\Omega_n, 2^{\Omega_n}, P_{\boldsymbol{\omega}_n}\right)$**（`6-21`）：
   - **樣本空間 $\Omega_n$**：$\{1, 2, \dots, n\}$ 的所有 $n!$ 種排列（permutation）。
   - **事件空間（event space）$2^{\Omega_n}$**：$\Omega_n$ 的冪集合（power set，所有子集合構成的集合族，共 $2^{n!}$ 個元素）。
   - **「事件」的意義**：唯有屬於事件空間的集合才能賦予機率。例如機率空間 $\left(\{0, 1\}, \{\emptyset, \{0, 1\}\}, P\right)$ 中，$\{0\}$ 不在事件空間內，故無法討論 $P(\{0\})$。這裡取冪集合表示任何排列子集皆可計算機率。
   - **機率測度 $P_{\boldsymbol{\omega}_n}$**：在 $\Omega_n$ 上均勻分布（每種排列機率均為 $1/n!$）；記定義於此空間上的隨機排列為 $\boldsymbol{\omega}_n$。

2. **排列的循環分解（Product-of-Cycle Representation）**（`6-22`）：
   以 $n = 7$、排列 $\omega = \left(5, 1, 7, 4, 6, 2, 3\right)$ 為例（代表位置映射 $1 \mapsto 5, 2 \mapsto 1, 3 \mapsto 7, 4 \mapsto 4, 5 \mapsto 6, 6 \mapsto 2, 7 \mapsto 3$）：
   - 從 $1$ 出發：$1 \mapsto 5 \mapsto 6 \mapsto 2 \mapsto 1$，構成第一循環 $\left(1, 5, 6, 2\right)$。
   - 找下一個尚未出現的最小數 $3$：$3 \mapsto 7 \mapsto 3$，構成第二循環 $\left(3, 7\right)$。
   - 剩下自映射的 $4$：$4 \mapsto 4$，構成第三循環 $\left(4\right)$。
   - 寫成循環乘積形式：$\left(1, 5, 6, 2\right)\left(3, 7\right)\left(4\right)$（共 $3$ 個循環）。
   - 【口頭】在通訊交錯器設計中，希望打亂後把突發雜訊分散開來：若循環太短（例如幾乎都是自映射，如老師口頭舉的糟糕交錯器 $1\mapsto 1, 2\mapsto 3, 3\mapsto 2, 4\mapsto 4, 5\mapsto 5, 6\mapsto 6, 7\mapsto 7$ 共有 6 個循環），打亂效果差；理想上希望**循環越長越好、循環總數越少越好**。

3. **指示隨機變數與「隨機變數是函數」的強調**（`6-23`）：
   定義函數 $f_{n,k}\left(\omega\right)$：若在 $\omega$ 的循環乘積表示中，**第 $k$ 個位置恰好結束一個循環（completes a cycle）**，則 $f_{n,k}(\omega) = 1$，否則為 $0$。
   - 上例 $\left(1, 5, 6, 2\right)\left(3, 7\right)\left(4\right)$ 中，第 $4, 6, 7$ 個位置（數字 $2, 7, 4$）結束循環，故 $f_{7,4} = f_{7,6} = f_{7,7} = 1$，其餘為 $0$。
   - 定義隨機變數 $X_{n,k} = f_{n,k}\left(\boldsymbol{\omega}_n\right)$（一般機率書如 Billingsley 會簡記為 $X_{n,k} = X_{n,k}(\omega)$）。
   - 老師藉此強調基礎定義：**隨機變數 $X$ 本質上是定義在樣本空間 $\Omega$ 上的實值函數 $X : \Omega \to \mathbb{R}$**，且須滿足逆像可測（在此冪集合事件空間下自動成立），從而可以合法計算 $\Pr\left[X_{n,k} = 1\right] = P_{\boldsymbol{\omega}_n}\left(\left\{\omega \in \Omega_n : f_{n,k}(\omega) = 1\right\}\right)$。【口頭】映射到實數線 $\mathbb{R}$ 是因為實數具備完整的四則運算與全序（排序）結構，便於分析。
   - 排列 $\boldsymbol{\omega}_n$ 的**總循環數**即為總和：
     $$
     S_n = X_{n,1} + X_{n,2} + \cdots + X_{n,n}.
     $$

4. **$\left\{X_{n,k}\right\}_{k=1}^{n}$ 的分布與期望值**（`6-24`，引用 Billingsley Example 5.6）：
   可以證明 $X_{n,1}, X_{n,2}, \dots, X_{n,n}$ **彼此獨立**（但不同分布！），且第 $k$ 個位置結束循環的機率為
   $$
   \Pr\left[X_{n,k} = 1\right] = \frac{1}{n - k + 1}, \qquad k = 1, 2, \dots, n.
   $$
   （例如 $k=1$ 時 $1 \mapsto 1$ 機率為 $1/n$；$k=n$ 時最後一個元素必定收尾，機率為 $1$。）因此總循環數的期望值為調和級數：
   $$
   E\left[S_n\right] = \sum_{k=1}^{n} E\left[X_{n,k}\right] = \sum_{k=1}^{n} \Pr\left[X_{n,k} = 1\right] = \sum_{k=1}^{n} \frac{1}{n - k + 1} = \sum_{k=1}^{n} \frac{1}{k}.
   $$

---

### 7.2 廣義弱大數法則推導與為何不能直接套用強法則

[▶ 1:21:00](https://youtu.be/4ek1XlEBids?t=4860)（`2.pdf` `6-25`–`6-26`）

將「樣本平均減去 $m$」自然推廣為「**樣本總和除以期望總和是否趨近於 $1$**」：

$$
\begin{aligned}
\Pr\left[\left|\frac{X_{n,1} + X_{n,2} + \cdots + X_{n,n}}{E\left[X_{n,1}\right] + E\left[X_{n,2}\right] + \cdots + E\left[X_{n,n}\right]} - 1\right| \ge \varepsilon\right]
&= \Pr\left[\left|\frac{S_n}{E\left[S_n\right]} - 1\right| \ge \varepsilon\right] \\
&= \Pr\left[\left|S_n - E\left[S_n\right]\right| \ge \varepsilon \left|E\left[S_n\right]\right|\right] \\
&\le \frac{E\left[\left(S_n - E\left[S_n\right]\right)^2\right]}{\varepsilon^2 E^2\left[S_n\right]} && \text{（Markov 不等式，} k = 2\text{）} \\
&= \frac{E\left[\left(\sum_{j=1}^{n} \left(X_{n,j} - E\left[X_{n,j}\right]\right)\right)^2\right]}{\varepsilon^2 E^2\left[S_n\right]} \\
&= \frac{\sum_{j=1}^{n} \operatorname{Var}\left[X_{n,j}\right]}{\varepsilon^2 E^2\left[S_n\right]} && \text{（由獨立性，交叉項期望為 } 0\text{）} \\
&\le \frac{\sum_{j=1}^{n} E\left[X_{n,j}^2\right]}{\varepsilon^2 E^2\left[S_n\right]} && \text{（變異數 } \le \text{ 二階動差）} \\
&= \frac{\sum_{j=1}^{n} E\left[X_{n,j}\right]}{\varepsilon^2 E^2\left[S_n\right]} && \text{（0-1 隨機變數：} X_{n,j}^2 = X_{n,j} \implies E\left[X_{n,j}^2\right] = E\left[X_{n,j}\right]\text{）} \\
&= \frac{E\left[S_n\right]}{\varepsilon^2 E^2\left[S_n\right]} = \frac{1}{\varepsilon^2 E\left[S_n\right]} = \frac{1}{\varepsilon^2 \sum_{k=1}^{n} \frac{1}{k}} \le \frac{1}{\varepsilon^2 \ln\left(n + 1\right)}.
\end{aligned}
$$

（最後一步利用左黎曼和下界：$\sum_{k=1}^{n} \frac{1}{k} \ge \int_{1}^{n+1} \frac{1}{x}\,dx = \ln\left(n + 1\right)$。）

【口頭】**數位通訊重要直覺** [▶ 1:24:06](https://youtu.be/4ek1XlEBids?t=5046)：對任何 **0-1 二元隨機變數** $X \in \{0, 1\}$，有 $X = X^2 = X^3 = X^4 = \cdots$，故所有正整數階動差皆相等：$E\left[X^r\right] = E\left[X\right] = \Pr\left[X = 1\right]$。這在數位通訊與消息理論分析中極常使用。

**結論與延伸思考**（`2.pdf` `6-26`）：
1. **廣義弱大數法則成立**：當 $n \to \infty$，$\frac{1}{\varepsilon^2 \ln(n+1)} \to 0$，代表隨機挑一個交錯器，其循環數 $S_n$ 以至少 $1 - \frac{1}{\varepsilon^2 \ln(n+1)}$ 的機率（講義 `6-26` 寫作 $1 - \frac{1}{\varepsilon^2 \ln n}$）落在 $\left[\left(1 - \varepsilon\right) E[S_n],\, \left(1 + \varepsilon\right) E[S_n]\right]$ 內——換言之，**絕大多數隨機交錯器的循環數大約就是 $E\left[S_n\right] \approx \ln n$**（但收斂速率相當慢，是 $1/\ln n$ 級別）。
   - 【口頭】老師在 [▶ 1:28:14](https://youtu.be/4ek1XlEBids?t=5294) 隨口舉例「用 10 為底時 $n=10$ 大約是 1」，這是為了抓數量級感；嚴格公式中為自然對數 $\ln(n+1)$。
2. **思考題：上述推導是否足以用第一 Borel-Cantelli 引理證明強大數法則 $\Pr\left[\lim_{n \to \infty} \frac{S_n}{E[S_n]} = 1\right] = 1$？**
   - **答案：不足以！** [▶ 1:26:41](https://youtu.be/4ek1XlEBids?t=5201) 因為所得上界為 $\frac{1}{\varepsilon^2 \ln(n+1)}$，而級數 $\sum_{n=1}^{\infty} \frac{1}{\ln(n+1)}$ **發散**（比調和級數 $\sum \frac{1}{n}$ 更大），無法滿足第一 Borel-Cantelli 引理的收斂條件。

---

## 8. 弱大數法則論證的兩大應用

[▶ 1:28:14](https://youtu.be/4ek1XlEBids?t=5294)（`2.pdf` `6-27`–`6-36`）

弱大數法則論證（Chebyshev 不等式）的威力遠不只在估計樣本平均（例如消息理論中證明 Shannon 編碼定理即用弱大數法則），以下展示兩個純數學與機率論上的經典應用。

### 8.1 Bernstein 定理（Theorem 6.2）：多項式均勻逼近

[▶ 1:29:15](https://youtu.be/4ek1XlEBids?t=5355)（`2.pdf` `6-27`–`6-31`）

【口頭】**工程動機**：設計類比／數位濾波器（例如微分器）時，常希望用多項式來逼近目標頻率響應，因為多項式可用多級運算放大器（op-amp）實作。

#### Theorem 6.2（Bernstein's Theorem）

若函數 $f\left(\cdot\right)$ 在閉區間 $\left[0, 1\right]$ 上連續，則定義其 $n$ 次 **Bernstein 多項式（Bernstein polynomial of degree $n$）**為

$$
B_n\left(x\right) = \sum_{k=0}^{n} \binom{n}{k} x^k \left(1 - x\right)^{n-k} f\left(\frac{k}{n}\right),
$$

則 $B_n\left(x\right)$ 在 $\left[0, 1\right]$ 上**均勻收斂（converges uniformly）**於 $f\left(x\right)$。

**關鍵細節**（`6-27`–`6-28`）：
- **閉區間 $\left[0, 1\right]$ vs. 開區間 $\left(0, 1\right)$**：在閉有界區間（緊緻集，compact set）$\left[0, 1\right]$ 上連續，保證 $f$ 同時**有界（bounded）**且**均勻連續（uniformly continuous）**（開區間上連續函數如 $1/x$ 則未必有界）。
- **均勻收斂定義**：稱 $g_n(x)$ 在定義域 $\mathcal{X}$ 上均勻收斂於 $f(x)$，是指
  $$
  \lim_{n \to \infty} \sup_{x \in \mathcal{X}} \left|g_n\left(x\right) - f\left(x\right)\right| = 0.
  $$
- **與 Weierstrass 逼近定理的差異**：Weierstrass 逼近定理只宣告緊緻區間上的連續函數「存在」逼近多項式，而 Bernstein 定理更進一步**明確給出了構造公式** $B_n(x)$，只需在等距取樣點 $k/n$ 上對 $f$ 取樣作為係數即可。
- 【口頭】[▶ 1:32:54](https://youtu.be/4ek1XlEBids?t=5574) 老師透露過去考題曾要求推廣此定理：不一定要用 $0, 1$ 二元隨機變數，改用 $\{0, 1, 2\}$ 三值隨機變數也能如法炮製出不同的逼近多項式！

**證明（純機率弱大數法則論證）**（`2.pdf` `6-29`–`6-31`）：

1. **利用緊緻性上的連續性**：令
   $$
   M = \sup_{x \in \left[0, 1\right]} \left|f\left(x\right)\right| < \infty, \qquad \delta\left(\varepsilon\right) = \sup_{\left(x, y\right) \in \left[0, 1\right]^2 :\, \left|x - y\right| < \varepsilon} \left|f\left(x\right) - f\left(y\right)\right|.
   $$
   因為 $f$ 在緊緻集 $\left[0, 1\right]$ 上連續（從而均勻連續），故 $\lim_{\varepsilon \downarrow 0} \delta\left(\varepsilon\right) = 0$。

2. **引入輔助 i.i.d. 白努利隨機變數**：對任意固定 $x \in \left[0, 1\right]$，構造獨立同分布隨機變數 $X_1, X_2, \dots, X_n$ 滿足
   $$
   \Pr\left[X_i = 1\right] = x, \qquad \Pr\left[X_i = 0\right] = 1 - x.
   $$
   其期望值 $E\left[X_i\right] = x$，變異數 $\operatorname{Var}\left[X_i\right] = x\left(1 - x\right)$。令 $S_n = X_1 + X_2 + \cdots + X_n \sim \operatorname{Binomial}\left(n, x\right)$，則 Bernstein 多項式恰好是期望值：
   $$
   E\left[f\left(\frac{S_n}{n}\right)\right] = \sum_{k=0}^{n} \binom{n}{k} x^k \left(1 - x\right)^{n-k} f\left(\frac{k}{n}\right) = B_n\left(x\right).
   $$

3. **切分典型區域與尾端區域（弱大數法則核心技巧）**：記 $\mathcal{N}_n = \{0, 1, 2, \dots, n\}$。對任意 $\varepsilon > 0$，
   $$
   \begin{aligned}
   \left|B_n\left(x\right) - f\left(x\right)\right|
   &= \left|E\left[f\left(\frac{S_n}{n}\right)\right] - f\left(x\right)\right| \\
   &= \left|E\left[f\left(\frac{S_n}{n}\right) - f\left(x\right)\right]\right| && \text{（} f(x) \text{ 為常數，可移入期望值）} \\
   &\le E\left[\left|f\left(\frac{S_n}{n}\right) - f\left(x\right)\right|\right] && \text{（三角不等式：} \left|E[W]\right| \le E[\left|W\right|]\text{）} \\
   &= \sum_{s_n \in \mathcal{N}_n} \left|f\left(\frac{s_n}{n}\right) - f\left(x\right)\right| \Pr\left[S_n = s_n\right] \\
   &= \sum_{\left\{s_n \in \mathcal{N}_n :\, \left|s_n/n - x\right| < \varepsilon\right\}} \left|f\left(\frac{s_n}{n}\right) - f\left(x\right)\right| \Pr\left[S_n = s_n\right] \\
   &\quad + \sum_{\left\{s_n \in \mathcal{N}_n :\, \left|s_n/n - x\right| \ge \varepsilon\right\}} \left|f\left(\frac{s_n}{n}\right) - f\left(x\right)\right| \Pr\left[S_n = s_n\right].
   \end{aligned}
   $$

4. **分別放大兩項並套用 Chebyshev 不等式**：
   - 在 $\left|s_n/n - x\right| < \varepsilon$ 區域：由 $\delta(\varepsilon)$ 定義，$\left|f(s_n/n) - f(x)\right| \le \delta(\varepsilon)$。
   - 在 $\left|s_n/n - x\right| \ge \varepsilon$ 區域：由三角不等式，$\left|f(s_n/n) - f(x)\right| \le \left|f(s_n/n)\right| + \left|f(x)\right| \le 2M$。

   代回得：
   $$
   \begin{aligned}
   \left|B_n\left(x\right) - f\left(x\right)\right|
   &\le \delta\left(\varepsilon\right) \Pr\left[\left|\frac{S_n}{n} - x\right| < \varepsilon\right] + 2M \Pr\left[\left|\frac{S_n}{n} - x\right| \ge \varepsilon\right] \\
   &\le \delta\left(\varepsilon\right) + 2M \cdot \frac{\operatorname{Var}\left[X_1\right]}{n \varepsilon^2} && \text{（機率 } \le 1\text{；後項用 Chebyshev 不等式）} \\
   &= \delta\left(\varepsilon\right) + 2M \cdot \frac{x\left(1 - x\right)}{n \varepsilon^2} \\
   &\le \delta\left(\varepsilon\right) + 2M \cdot \frac{1}{4 n \varepsilon^2} && \text{（對 } x \in [0, 1]\text{，} x(1-x) \le \frac{1}{4}\text{）} \\
   &= \delta\left(\varepsilon\right) + \frac{M}{2 n \varepsilon^2}.
   \end{aligned}
   $$

5. **與 $x$ 無關 $\implies$ 均勻收斂**：對所有 $x \in [0, 1]$ 取上確界：
   $$
   \sup_{x \in \left[0, 1\right]} \left|B_n\left(x\right) - f\left(x\right)\right| \le \delta\left(\varepsilon\right) + \frac{M}{2 n \varepsilon^2}.
   $$
   先令 $n \to \infty$ 得 $\limsup_{n \to \infty} \sup_{x \in [0, 1]} \left|B_n(x) - f(x)\right| \le \delta(\varepsilon)$；再令 $\varepsilon \downarrow 0$ 則 $\delta(\varepsilon) \to 0$，故 $B_n(x)$ 均勻收斂於 $f(x)$。$\blacksquare$

---

### 8.2 第二 Borel-Cantelli 引理的精煉（Theorem 6.3 與 Theorem 4.4'）

[▶ 1:41:41](https://youtu.be/4ek1XlEBids?t=6101)（`2.pdf` `6-32`–`6-36`）

原始的第二 Borel-Cantelli 引理（Theorem 4.4）要求事件序列 $\left\{A_n\right\}_{n=1}^{\infty}$ **完全獨立（mutually independent）**，這個條件其實過強。利用 Chebyshev 不等式（弱大數法則論證），可以把獨立性大幅弱化！

#### Theorem 6.3（第二 Borel-Cantelli 引理的精煉）

對機率測度 $P$ 下的事件序列 $\left\{A_n\right\}_{n=1}^{\infty}$，若滿足：
1. $\sum_{n=1}^{\infty} P\left(A_n\right) = \infty$（級數發散），且
2. 定義
   $$
   \theta_n \equiv \frac{\sum_{j=1}^{n} \sum_{k=1}^{n} P\left(A_j \cap A_k\right)}{\left(\sum_{k=1}^{n} P\left(A_k\right)\right)^2}, \qquad \text{滿足 } \liminf_{n \to \infty} \theta_n \le 1,
   $$
則必有 $P\left(\limsup_{n \to \infty} A_n\right) = 1$。

【口頭】**條件直覺** [▶ 1:43:13](https://youtu.be/4ek1XlEBids?t=6193)：$\theta_n$ 永遠 $\ge 1$（嚴謹理由見下方證明中的 $\operatorname{Var}[S_n] = m_n^2(\theta_n - 1) \ge 0$），因此條件 $\liminf_{n \to \infty} \theta_n \le 1$ 其實等價於 $\liminf_{n \to \infty} (\theta_n - 1) = 0$。它的物理意義是：**各事件之間的兩兩交集 $P(A_j \cap A_k)$ 不能有過多重複重疊**——只要事件總機率發散、且彼此重疊度漸近夠小，你的觀測集合就足夠豐富，必能以機率 $1$ 涵蓋所有事件無限多次發生。
（註：老師在 [▶ 1:43:45](https://youtu.be/4ek1XlEBids?t=6225) 口頭快速拆解分子時，大致用「對角線＋非對角線」比喻分子比分母多出重疊項；更精確的代數比較見下方 Step 4：分子對角線為 $\sum P(A_k)$、分母對角線為 $\sum P(A_k)^2$，而 $\theta_n \ge 1$ 的嚴格保證來自 $\operatorname{Var}[S_n] = m_n^2(\theta_n - 1) \ge 0$。）

**完整證明**（`2.pdf` `6-33`–`6-35`）：

- **Step 1：定義指示隨機變數與總和**
  設隨機變數 $Z$ 具有機率測度 $P$，定義 0-1 指示隨機變數
  $$
  X_n\left(Z\right) =
  \begin{cases}
  1, & \text{if } Z \in A_n, \\
  0, & \text{if } Z \notin A_n,
  \end{cases}
  \qquad S_n = X_1 + X_2 + \cdots + X_n.
  $$
  記 $m_n = E\left[S_n\right] = \sum_{k=1}^{n} P\left(A_k\right)$。由機率公設與級數發散假設，立即知道：
  - $m_n$ 單調非遞減且 $m_n \uparrow \infty$；
  - $m_n \le n$；
  - 對任意固定常數 $s$，當 $n \to \infty$ 時 $\frac{m_n^2}{\left(m_n - s\right)^2} \to 1$。

- **Step 2：將 $\limsup A_n$ 改寫成總和發散事件**
  $Z$ 無限多次落在 $A_n$ 內，等價於不斷累加 $1$ 使部分和 $S_k$ 趨向無窮大：
  $$
  P\left(\limsup_{n \to \infty} A_n\right) = P\left(A_n\ \text{i.o.}\right) = \Pr\left[\sup_{k \ge 1} S_k = \infty\right].
  $$
  因此只需證明其補集機率為零：$\Pr\left[\sup_{k \ge 1} S_k < \infty\right] = 0$。

- **Step 3：對固定 $s < m_n$ 套用 Chebyshev 不等式**
  先以「多加一個或事件讓事件變大」的對稱化技巧，將單側尾機率轉成中心偏差：
  $$
  \begin{aligned}
  \Pr\left[S_n \le s\right]
  &\le \Pr\left[S_n \le s \text{ or } S_n \ge 2m_n - s\right] \\
  &= \Pr\left[S_n - m_n \le -\left(m_n - s\right) \text{ or } S_n - m_n \ge m_n - s\right] \\
  &= \Pr\left[\left|S_n - m_n\right| \ge m_n - s\right] \\
  &\le \frac{E\left[\left|S_n - m_n\right|^2\right]}{\left(m_n - s\right)^2} = \frac{\operatorname{Var}\left[S_n\right]}{\left(m_n - s\right)^2} && \text{（Markov / Chebyshev 不等式）}.
  \end{aligned}
  $$

- **Step 4：計算 $\operatorname{Var}\left[S_n\right]$ 並現出 $\theta_n - 1$**
  因為 $X_j, X_k \in \{0, 1\}$，乘積 $X_j X_k = 1$ 若且唯若 $Z \in A_j \cap A_k$，故 $E\left[X_j X_k\right] = P\left(A_j \cap A_k\right)$：
  $$
  \begin{aligned}
  \operatorname{Var}\left[S_n\right]
  &= E\left[S_n^2\right] - E^2\left[S_n\right] \\
  &= \sum_{j=1}^{n} \sum_{k=1}^{n} E\left[X_j X_k\right] - \left(\sum_{k=1}^{n} E\left[X_k\right]\right)^2 \\
  &= \sum_{j=1}^{n} \sum_{k=1}^{n} P\left(A_j \cap A_k\right) - \left(\sum_{k=1}^{n} P\left(A_k\right)\right)^2 \\
  &= \left(\sum_{k=1}^{n} P\left(A_k\right)\right)^2 \left(\theta_n - 1\right) = m_n^2 \left(\theta_n - 1\right).
  \end{aligned}
  $$
  由此順帶證得：因 $\operatorname{Var}\left[S_n\right] \ge 0$ 且 $m_n > 0$（當 $n$ 足夠大），必有 $\theta_n \ge 1$。代回 Step 3 得：
  $$
  \Pr\left[S_n \le s\right] \le \left(\theta_n - 1\right) \frac{m_n^2}{\left(m_n - s\right)^2}, \qquad \forall\, n \text{ 滿足 } m_n > s.
  $$

  【口頭】[▶ 1:56:00](https://youtu.be/4ek1XlEBids?t=6960) 老師笑談教學經驗：這個定理的條件其實就是從 Chebyshev 不等式（$k=2$）反推出來的！過去曾出考題要同學把 $k=2$ 換成 $k=4$（或把 Bernstein 的 0-1 換成其他變數）推出新定理，原本 3 小時 open-book 考試，最後改成一週的 take-home exam，因為唯有真正走過推導步驟才能舉一反三。

- **Step 5：對兩邊取 $\liminf$**
  【口頭】[▶ 1:59:36](https://youtu.be/4ek1XlEBids?t=7176) 複習實數序列的 $\liminf$（最小極限點／集中點）與 $\limsup$（最大極限點），例如數列 $1, 0, -1, 1, 0, -1, \dots$ 的 $\limsup = 1$、$\liminf = -1$。對非負數列 $a_n, b_n \ge 0$，恆有乘積上界性質：
  $$
  \liminf_{n \to \infty} \left(a_n b_n\right) \le \left(\liminf_{n \to \infty} a_n\right)\left(\limsup_{n \to \infty} b_n\right).
  $$
  （注意右側必須是一個 $\liminf$ 乘一個 $\limsup$，兩邊都寫 $\liminf$ 並不成立！）
  因為 $\theta_n \ge 1$ 且假設 $\liminf_{n \to \infty} \theta_n \le 1$，故 $\liminf_{n \to \infty} \left(\theta_n - 1\right) = 0$。對固定 $s$，令 $n \to \infty$：
  $$
  \begin{aligned}
  \liminf_{n \to \infty} \Pr\left[S_n \le s\right]
  &\le \liminf_{n \to \infty} \left[\left(\theta_n - 1\right) \frac{m_n^2}{\left(m_n - s\right)^2}\right] \\
  &\le \left(\liminf_{n \to \infty} \left(\theta_n - 1\right)\right)\left(\limsup_{n \to \infty} \frac{m_n^2}{\left(m_n - s\right)^2}\right) \\
  &= 0 \cdot 1 = 0.
  \end{aligned}
  $$

- **Step 6：從固定 $s$ 過渡到 $<\infty$（可數聯集技巧）**
  因為「全班最高的人小於 $s$」必蘊含「特定第 $n$ 個人小於 $s$」，對任意 $n \ge 1$ 有
  $$
  \Pr\left[\sup_{k \ge 1} S_k < s\right] \le \Pr\left[S_n < s\right] \le \Pr\left[S_n \le s\right].
  $$
  對右側取 $\liminf_{n \to \infty}$ 即得對任意固定 $s$：
  $$
  \Pr\left[\sup_{k \ge 1} S_k < s\right] \le \liminf_{n \to \infty} \Pr\left[S_n < s\right] = 0.
  $$
  最後將「小於無窮大」拆解為可數個整數上界的聯集（就像前面把不可數 $\varepsilon$ 換成 $1/j$ 一樣，這裡把 $\infty$ 換成 $s = 1, 2, 3, \dots$）：
  $$
  \begin{aligned}
  \Pr\left[\sup_{k \ge 1} S_k < \infty\right]
  &= \Pr\left[\sup_{k \ge 1} S_k < 1 \text{ or } \sup_{k \ge 1} S_k < 2 \text{ or } \sup_{k \ge 1} S_k < 3 \text{ or } \cdots\right] \\
  &\le \sum_{s=1}^{\infty} \Pr\left[\sup_{k \ge 1} S_k < s\right] = \sum_{s=1}^{\infty} 0 = 0.
  \end{aligned}
  $$
  因此 $P\left(\limsup_{n \to \infty} A_n\right) = \Pr\left[\sup_{k \ge 1} S_k = \infty\right] = 1$。$\blacksquare$

#### Theorem 4.4'（兩兩獨立版本的第二 Borel-Cantelli 引理）[▶ 2:03:11](https://youtu.be/4ek1XlEBids?t=7391)（`2.pdf` `6-36`）

若 $\left\{A_n\right\}_{n=1}^{\infty}$ 僅需滿足**兩兩獨立（pairwise independent）**（即任意兩個事件滿足 $P\left(A_j \cap A_k\right) = P\left(A_j\right) P\left(A_k\right)$ 對所有 $j \ne k$，不要求三個以上事件聯合獨立），且 $\sum_{n=1}^{\infty} P\left(A_n\right) = \infty$，則

$$
P\left(\limsup_{n \to \infty} A_n\right) = 1.
$$

**證明**（依 `6-36` 展開補齊每一步）：
利用兩兩獨立 $P\left(A_j \cap A_k\right) = P\left(A_j\right) P\left(A_k\right)$（$j \ne k$）及對角項 $P\left(A_k \cap A_k\right) = P\left(A_k\right)$，將 $\theta_n$ 展開：

$$
\begin{aligned}
\theta_n
&= \frac{\sum_{k=1}^{n} P\left(A_k\right) + \sum_{j \ne k} P\left(A_j\right) P\left(A_k\right)}{\left(\sum_{k=1}^{n} P\left(A_k\right)\right)^2} \\
&= \frac{m_n + \left(m_n^2 - \sum_{k=1}^{n} P^2\left(A_k\right)\right)}{m_n^2} \\
&= 1 + \frac{m_n - \sum_{k=1}^{n} P^2\left(A_k\right)}{m_n^2}
\le 1 + \frac{1}{m_n} \xrightarrow{n \to \infty} 1 \qquad \left(\text{因 } m_n \to \infty\right).
\end{aligned}
$$

故 $\liminf_{n \to \infty} \theta_n \le 1$，直接套用 Theorem 6.3 即得 $P\left(\limsup_{n \to \infty} A_n\right) = 1$。$\blacksquare$

---

## 9. 課堂總結與下週預告

[▶ 2:03:43](https://youtu.be/4ek1XlEBids?t=7423)

【口頭】第六章回顧：
- 大數法則描述大量隨機數據彙整後的統計行為；強法則（極限在內）與弱法則（極限在外）各自對應不同條件。
- 證強大數法則的核心武器是 **Borel-Cantelli 引理**；證弱大數法則的核心武器是 **Chebyshev 不等式**，且弱大數法則論證還能順帶證明 **Bernstein 定理**與**兩兩獨立版第二 Borel-Cantelli 引理**。

【口頭】**下週預告（Section 9：`3.pdf`）**[▶ 2:04:45](https://youtu.be/4ek1XlEBids?t=7485)：
1. **大偏差理論（Large Deviations）**：分析大數法則的收斂速率，也是**重要性取樣（Importance Sampling）**的理論根源——如何在模擬罕見事件時，不需抽樣一百萬次，只要挑出機率上重要的樣本抽一萬次就能達到同等精度。
2. **重對數律（Law of the Iterated Logarithm, LIL）**：中央極限定理（CLT）把零均值總和除以 $\sigma\sqrt{n}$ 會依分布收斂到高斯分布；但若分母稍微多乘一個成長極慢的 $\sqrt{\ln \ln n}$（即除以 $\sigma\sqrt{2n \ln \ln n}$ 級別，兩層對數 iterated logarithm），無論原本隨機變數是什麼分布，幾乎每條樣本路徑都會在 $[-1, 1]$ 之間反覆震盪而不收斂（老師口頭對照 CLT 說「不會穩定收斂到高斯，而會在正負一之間震盪」）！下週將完整剖析其證明與現象。

---

## 10. 一頁速查表

### 核心定義與公設

| 概念 | 定義／公式 | 關鍵直覺與性質 |
|---|---|---|
| **強大數法則（SLLN）** | $\Pr\left[\lim_{n\to\infty}\frac{1}{n}\sum_{i=1}^n X_i = m\right] = 1$ | 極限在內（w.p.1）；極限須先存在 |
| **弱大數法則（WLLN）** | $\forall\,\varepsilon>0,\ \lim_{n\to\infty}\Pr\left[\left\lvert\frac{1}{n}\sum_{i=1}^n X_i - m\right\rvert<\varepsilon\right] = 1$ | 極限在外（in probability）；只要求機率值收斂 |
| **上極限事件 $\limsup A_n$** | $\bigcap_{n=1}^{\infty}\bigcup_{k=n}^{\infty} A_k = \left[A_n\ \text{i.o.}\right]$ | 屬於無限多個 $A_n$ 的元素；有限次現象不影響漸近統計 |
| **Kolmogorov 三公設** | (1) $P(A)\ge 0$；(2) $P(S)=1$；(3) 互斥可數可加性 | 推得單調性（$A\subset B\Rightarrow P(A)\le P(B)$）與 union bound |
| **打字機序列反例** | $Y_n = f_{i,j}(Z)$，區間寬 $2^{-i}$ 輪流掃過 $[0,1)$ | $Y_n \xrightarrow{P} 0$（in probability），但對所有 $z$ 極限均不存在 |

### 關鍵定理、不等式與證明核心一步

| 定理／不等式 | 條件與結論 | 證明核心一步 |
|---|---|---|
| **First Borel-Cantelli（Thm 4.3）** | $\sum_{k=1}^{\infty} P(A_k) < \infty \implies P(\limsup A_n) = 0$（**免獨立**） | $P(\limsup A_n) \le P(\bigcup_{k=m}^{\infty} A_k) \le \sum_{k=m}^{\infty} P(A_k) \to 0$ |
| **Second Borel-Cantelli（Thm 4.4）** | $A_n$ 獨立且 $\sum_{k=1}^{\infty} P(A_k) = \infty \implies P(\limsup A_n) = 1$ | $P(\bigcap_{k=m}^\infty A_k^c) = \prod (1 - P(A_k)) \le \exp(-\sum_{k=m}^\infty P(A_k)) = 0$，再用 De Morgan |
| **Kolmogorov 0-1 律（簡化）** | $A_n$ 獨立 $\implies P(\limsup A_n) \in \{0, 1\}$ | 級數 $\sum P(A_k)$ 非收斂即發散，直接結合兩條 BC 引理 |
| **SLLN（Thm 6.1）** | i.i.d.、$E[X_n]=m$、$E[(X_n-m)^4]<\infty \implies$ SLLN | 用 $1/j$ 轉成可數聯集 $\bigcup_j \limsup A_n(1/j)$；Markov($k=4$)＋Lyapunov 得 $P(A_n) \le \frac{3n-2}{n^3\varepsilon^4}E[(X-m)^4]$ 可加和 |
| **SLLN $\implies$ WLLN** | 以機率 1 收斂 $\implies$ 依機率收斂 | 令 $B_N = \bigcap_{n=N}^\infty [\lvert\bar X_n - m\rvert<\varepsilon]$ 單調遞增，取互斥差分 $C_N = B_N \setminus B_{N-1}$ 證 $P(\bigcup B_N) = \lim P(B_N) \le \lim \Pr[\lvert\bar X_N - m\rvert<\varepsilon]$ |
| **WLLN（有限變異數）** | i.i.d.、$\operatorname{Var}[X_1]<\infty \implies$ WLLN（非必要條件） | Chebyshev 不等式：$\Pr[\lvert\bar X_n - m\rvert\ge\varepsilon] \le \frac{\operatorname{Var}[X_1]}{n\varepsilon^2} \to 0$ |
| **隨機排列循環數（Ex 6.3）** | $S_n = \sum_{k=1}^n X_{n,k}$，$E[S_n] = \sum_{k=1}^n \frac{1}{k} \approx \ln n$ | $X_{n,k}$ 獨立且為 0-1 變數（$E[X^2]=E[X]$），Chebyshev 得 $\Pr[\lvert S_n/E[S_n]-1\rvert\ge\varepsilon] \le \frac{1}{\varepsilon^2\ln(n+1)} \to 0$ |
| **Bernstein 定理（Thm 6.2）** | $f \in C[0,1] \implies B_n(x) = E[f(S_n/n)] \to f(x)$ 均勻收斂 | 切分 $\lvert S_n/n - x\rvert<\varepsilon$（用 $\delta(\varepsilon)$）與 $\ge\varepsilon$（用 $2M$＋Chebyshev＋$x(1-x)\le \frac{1}{4}$），得與 $x$ 無關上界 $\delta(\varepsilon) + \frac{M}{2n\varepsilon^2}$ |
| **精煉版 Second BC（Thm 6.3 / 4.4'）** | $\sum P(A_n)=\infty$ 且 $\liminf \theta_n \le 1$（特別是**兩兩獨立**）$\implies P(\limsup A_n)=1$ | $S_n = \sum \mathbf{1}_{A_k}$、$\operatorname{Var}[S_n] = m_n^2(\theta_n - 1)$，Chebyshev＋$\liminf(a_n b_n) \le (\liminf a_n)(\limsup b_n)$ 證 $\Pr[\sup S_k < s]=0$，再對 $s\in\mathbb{N}$ 取可數聯集 |

---

## 11. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 大數法則的收斂速率問題（$O(1/n^2)$ 只是粗界） | **Lec02–Lec03**（Section 9）：大偏差理論（Large Deviations，指數級衰減率）、Chernoff 定理與重對數律（LIL） |
| 隨機變數作為可測函數、依機率收斂與幾乎處處收斂 | **Lec04–Lec06**（Section 20–21）：嚴謹定義隨機變數、分布函數、期望值作為 Lebesgue 積分，並正式證明 Markov 與 Lyapunov 不等式 |
| 移除 Theorem 6.1 的四階中心動差條件 | **Lec07**（Section 22）：獨立隨機變數和、Kolmogorov 0-1 律完整版、最大不等式與更強的 SLLN（僅需一階期望值有限） |
| 推廣到相依序列的大數法則 | **Lec12**：Ninness's Strong Law of Large Numbers（`11.pdf`） |
| 中央極限定理逼近速率與濾波器觀點 | **Lec10–Lec13**：Central Limit Theorem（`9.pdf`）、Berry-Esseen Theorem（`13.pdf`） |
| 排序去除離群值與泛函中央極限定理 | **Lec13–Lec14**：Order Statistics（`14.pdf`–`17.pdf`） |

---

## 附：本集一句話總結

> **強大數法則把極限放在機率內（須藉 Borel-Cantelli 引理與可數化拆解證明），弱大數法則把極限放在機率外（用 Chebyshev 不等式即可掌控，並能威力驚人地衍生出 Bernstein 均勻逼近與兩兩獨立版第二 Borel-Cantelli 引理）。**

---

## ⚠️ 待確認清單

1. 上課日期待補：逐字稿與講義皆未記載實際錄影日期（NYCU OCW 網頁參考進度表僅列週六日期且共 17 週，與 14 部影片非一對一對應）。
2. [▶ 29:42](https://youtu.be/4ek1XlEBids?t=1782) 講義 `2.pdf` `6-8` 與老師口頭皆記載 Kolmogorov 機率公設年份為 `1936`，但一般機率史記載 Kolmogorov 發表公理化體系（*Grundbegriffe der Wahrscheinlichkeitsrechnung*）為 `1933`，待確認講義是否沿用特定版本或筆誤。

---

*筆記依據陳伯寧教授「通訊高等機率」Lec01 錄影逐字稿（whisper large-v3-turbo，2:07:54）與講義 `1-syllabus20.pdf`、`2.pdf`（Section 6，`6-1`–`6-36`）整理。*
