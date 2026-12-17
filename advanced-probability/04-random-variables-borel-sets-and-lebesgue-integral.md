---
course: 通訊高等機率（陽明交大電機系，109學年度，陳伯寧）
episode: 4
lecture: Lec04
date: 待補
video: https://youtu.be/szdB35XU79A
notes: '講義 `4.pdf`（Section 20: Random Variables and Distributions）`20-1` ～ `20-26`（含 `20-27` 預告）'
---

# 第 4 集 · Lec04：機率空間、隨機變數、Lebesgue 積分、Borel 集與隨機過程 [▶ 影片](https://youtu.be/szdB35XU79A)

← 上一集：[03](03-chernoff-theorem-and-law-of-the-iterated-logarithm.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[05](05-sigma-fields-distributions-and-convergence-in-probability.md) →

> **課程**：通訊高等機率（Advanced Probability for Communications，課號 `ECM9028`），陽明交大電機系 109 學年度 — 第 4 集
> **講者**：陳伯寧教授（Po-Ning Chen）
> **來源**：YouTube 錄影逐字稿（2:18:32，whisper large-v3-turbo）＋ 講義 `4.pdf`（Section 20，`20-1`–`20-26`）
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【Q&A】` 學生主動提問與回答
> - `【講義補充】` 講義有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「$\limsup$」聽成「limit soup / limit sub / limit supremant」，「$\liminf$」聽成「limit if」，「probability measure」聽成「probability major / private major / privileged major」，「probability space」聽成「property space / purpose space / publish phase / preview space」，「$\sigma$-field / $\sigma$-algebra」聽成「Sigma Field / Sigma Fill / Sussig Algebra」，「Borel set」聽成「Barrell set / Beryl set / Barreal / boreal set」，「Lebesgue」聽成「the best / Lebecq / Le Best / LaBette」，「Riemann」聽成「Reiman / Reyman / Rheumann / 李曼 / 理慢」，「Kolmogorov」聽成「Komagrov / Karmogorov / Cormar Grove」，「Vitali」聽成「Batelli」，「Cauchy」聽成「Quarget」，「Brownian motion」聽成「Bronnier Motion」，「real analysis（實變分析）」聽成「十遍分析 / 十遍分級」，「observable / non-observable」偶聽成「Apulation」，「merit」聽成「marriage」。以下正文一律依講義還原為正確術語，不再逐處標註。

> 這一集正式進入 **Section 20：Random Variables and Distributions**，核心目的是把大學部「直接拿 CDF 當起點」的機率，徹底升級為建立在機率空間 $\left(\Omega, \mathcal{F}, P\right)$ 上的嚴謹測度論架構。老師從複習 LIL 的 $\limsup$ 直覺切入，串起五大主線：(1) 隨機變數作為函數映射 $X: \Omega \to \mathbb{R}$、$\sigma$-體與 Kolmogorov 三大公設，以及定義在 $\left(\Omega, \mathcal{F}, P\right)$ 上的前兩個優點（區分不可觀測與可觀測、借用實數的排序與運算）；(2) 避免 $\left(+\infty\right) + \left(-\infty\right)$ 的 $X^+ / X^-$ 拆解（Cauchy 期望值不存在），並對比 **Riemann 積分（step function）**與 **Lebesgue 積分（partition + simple function）**；(3) $\mathcal{F}/\mathcal{B}$-可測函數、Borel 集 $\mathcal{B}$，以及 **Vitali 非 Borel 集**的精巧構造；(4) **Theorem 13.5 / 13.5a**：在值域 $Y$ 軸切割 $2^{-n}$ 格點，以簡單隨機變數單調逼近任意隨機變數；(5) 隨機向量與隨機過程「必須定義在**同一個**機率空間」的第三個優點（所有有限維聯合分布自動 well-defined），並以連續時間反例說明有限維分布相同仍可能導出不同的不可數極值統計性質。

---

## 目錄

- [0. 本集導覽與結構](#0-本集導覽與結構)
- [1. 複習與直覺強化：從數列 $\limsup$ 到隨機變數 $\limsup Y_n$](#1-複習與直覺強化從數列-limsup-到隨機變數-limsup-y_n)
- [2. 機率空間與隨機變數的嚴謹定義（`20-1`–`20-9`）](#2-機率空間與隨機變數的嚴謹定義20-120-9)
  - [2.1 隨機變數與機率空間三元組（`20-1`）](#21-隨機變數與機率空間三元組20-1)
  - [2.2 Field / Algebra 與為何必須升級為 $\sigma$-Field（`20-2`–`20-3`）](#22-field--algebra-與為何必須升級為-sigma-field20-220-3)
  - [2.3 機率測度與 Kolmogorov 三大公設（`20-4`）](#23-機率測度與-kolmogorov-三大公設20-4)
  - [2.4 定義在 $\left(\Omega, \mathcal{F}, P\right)$ 上的優點一與優點二（`20-5`–`20-9`）](#24-定義在-omega-mathcalf-p-上的優點一與優點二20-520-9)
- [3. 期望值的存在性、Riemann 積分與 Lebesgue 積分（`20-10`–`20-13`）](#3-期望值的存在性riemann-積分與-lebesgue-積分20-1020-13)
  - [3.1 正負部拆解 $X^+ / X^-$ 與 Cauchy 分布反例（`20-10`、`20-13`）](#31-正負部拆解-x--x--與-cauchy-分布反例20-1020-13)
  - [3.2 Riemann 積分 vs. Lebesgue 積分與 Dirichlet 函數（`20-11`–`20-12`）](#32-riemann-積分-vs-lebesgue-積分與-dirichlet-函數20-1120-12)
- [4. 可測函數、Borel 集與 Vitali 非 Borel 集（`20-14`–`20-17`）](#4-可測函數borel-集與-vitali-非-borel-集20-1420-17)
  - [4.1 $\mathcal{F}/\mathcal{B}$-可測函數與 Borel 集（`20-14`）](#41-mathcalfmathcalb-可測函數與-borel-集20-14)
  - [4.2 Vitali 非 Borel 集構造與證明（`20-15`–`20-17`）](#42-vitali-非-borel-集構造與證明20-1520-17)
- [5. 簡單函數單調逼近定理：Theorem 13.5 與 13.5a（`20-18`–`20-20`）](#5-簡單函數單調逼近定理theorem-135-與-135a20-1820-20)
- [6. 隨機向量、隨機過程與「同一機率空間」的威力與限制（`20-21`–`20-26`）](#6-隨機向量隨機過程與同一機率空間的威力與限制20-2120-26)
  - [6.1 隨機向量與聯合分布自動可測（`20-21`–`20-23`）](#61-隨機向量與聯合分布自動可測20-2120-23)
  - [6.2 隨機過程與優點三（`20-24`–`20-25`）](#62-隨機過程與優點三20-2420-25)
  - [6.3 反例：有限維分布全同，連續時間極值卻完全不同（`20-25`–`20-26`）](#63-反例有限維分布全同連續時間極值卻完全不同20-2520-26)
- [7. 下集預告：由隨機變數生成的 $\sigma$-體 $\sigma\left(X\right)$（`20-27`）](#7-下集預告由隨機變數生成的-sigma-體-sigmax20-27)
- [8. 一頁速查表](#8-一頁速查表)
- [9. 與前後集數的連結](#9-與前後集數的連結)
- [附：本集一句話總結](#附本集一句話總結)
- [⚠️ 待確認清單](#️-待確認清單)

---

## 0. 本集導覽與結構

| 主題 | 影片 | 講義 |
|---|---|---|
| 複習 LIL：數列 $\limsup$、透過 $Y_n(\omega)$ 理解 $\Pr[\limsup Y_n = a]$、CLT/LIL/SLLN 比較 | [▶ 00:00](https://youtu.be/szdB35XU79A?t=0) | （口頭複習） |
| 隨機變數定義、Field / $\sigma$-Field、機率測度與 Kolmogorov 三大公設 | [▶ 16:34](https://youtu.be/szdB35XU79A?t=994) | `20-1`–`20-4` |
| 建立在 $(\Omega, \mathcal{F}, P)$ 上的優點 1（原子自旋）與優點 2（圖形排序與多對一映射） | [▶ 40:10](https://youtu.be/szdB35XU79A?t=2410) | `20-5`–`20-9` |
| 期望值存在性（$X^+/X^-$、Cauchy 分布）；Riemann vs. Lebesgue 積分（Dirichlet 函數） | [▶ 56:33](https://youtu.be/szdB35XU79A?t=3393) | `20-10`–`20-13` |
| $\mathcal{F}/\mathcal{B}$-可測、Borel 集與 Vitali 非 Borel 集構造及證明 | [▶ 1:23:15](https://youtu.be/szdB35XU79A?t=4995) | `20-14`–`20-17` |
| Theorem 13.5 與 13.5a：在值域 $Y$ 軸切割 $2^{-n}$ 以簡單函數單調逼近隨機變數 | [▶ 1:49:17](https://youtu.be/szdB35XU79A?t=6557) | `20-18`–`20-20` |
| 隨機向量、隨機過程（優點 3）與「有限維分布相同但 $\min_{t\in[0,1)}$ 機率不同」反例 | [▶ 1:59:04](https://youtu.be/szdB35XU79A?t=7144) | `20-21`–`20-26` |
| 下集預告：由隨機變數生成的最小 $\sigma$-體 $\sigma(X)$ | [▶ 2:15:21](https://youtu.be/szdB35XU79A?t=8121) | `20-27`（預告） |

---

## 1. 複習與直覺強化：從數列 $\limsup$ 到隨機變數 $\limsup Y_n$

[▶ 00:00](https://youtu.be/szdB35XU79A?t=0)

【口頭】老師在進入第 20 章前，先回頭強化同學對上週重對數律（LIL）中 $\limsup$ 與「隨機變數極限」的直覺：

1. **確定性數列的 $\limsup$**：
   對數列 $\left\{a_n\right\}$（例如 $-1, 1, -1, 1, \dots$ 或 $0.9, -1, 0.99, -1, 0.999, \dots$），極限不存在，但仍有最大聚點（上極限）與最小聚點（下極限）：
   $$
   \limsup_{n \to \infty} a_n = \lim_{n \to \infty} \sup_{k \ge n} a_k = \inf_{n \ge 1} \sup_{k \ge n} a_k.
   $$
   直覺上，$\limsup_{n \to \infty} a_n = a$ 意味著：對任意小的 $\varepsilon > 0$，區間 $\left(a - \varepsilon, a + \varepsilon\right)$ 內有**無限多項**，而在 $a + \varepsilon$ 之上在 $n$ 夠大之後**不再出現任何項**（只會出現有限次）。
2. **透過函數映射 $Y_n\left(\omega\right)$ 理解隨機變數的 $\limsup$** [▶ 04:07](https://youtu.be/szdB35XU79A?t=247)：
   當我們寫 $\Pr\left[\limsup_{n \to \infty} Y_n = a\right]$ 時，正確的測度論解讀是把它還原到樣本空間 $\Omega$ 上：
   $$
   \Pr\left[\limsup_{n \to \infty} Y_n = a\right] = P\left(\left\{\omega \in \Omega : \limsup_{n \to \infty} Y_n\left(\omega\right) = a\right\}\right).
   $$
   固定每一個 $\omega \in \Omega$，序列 $a_n \equiv Y_n\left(\omega\right)$ 就是一條**完全確定（deterministic）的實數列**；我們把所有使得該確定性數列上極限等於 $a$ 的 $\omega$ 收集起來，再把這些 $\omega$ 的機率加總，就得到整個事件的機率。
3. **三個經典極限定理的「有效支撐（support）」對比** [▶ 12:22](https://youtu.be/szdB35XU79A?t=742)：

   | 正規化統計量 | 對應定理 | 幾乎必然的上／下極限 | 直覺意義 |
   |---|---|---|---|
   | $\dfrac{S_n - n\mu}{\sigma\sqrt{n}}$ | 中央極限定理（CLT） | $\limsup = +\infty$，$\liminf = -\infty$ | 極限分布為高斯，支撐為整條 $\left(-\infty, +\infty\right)$，無論多大值都有正機率反覆出現 |
   | $\dfrac{S_n - n\mu}{\sigma\sqrt{2n\log\log n}}$ | 重對數律（LIL） | $\limsup = +1$，$\liminf = -1$ | 幾乎不可能超過 $\pm 1$（極限在機率**裡面**，屬於 strong law） |
   | $\dfrac{S_n}{n}$ | 強大數法則（SLLN） | $\limsup = \liminf = \mu$ | 上下極限重合，極限存在，有效支撐縮成單點 $\mu$ 附近 |

---

## 2. 機率空間與隨機變數的嚴謹定義（`20-1`–`20-9`）

[▶ 16:34](https://youtu.be/szdB35XU79A?t=994)

### 2.1 隨機變數與機率空間三元組（`20-1`）

[▶ 18:39](https://youtu.be/szdB35XU79A?t=1119)

#### 定義：隨機變數（Random Variable，`20-1`）

建立在機率空間（probability space）三元組 $\left(\Omega, \mathcal{F}, P\right)$ 上的**隨機變數**，是一個實值函數 $X = X\left(\omega\right)$（即 $X : \Omega \to \mathbb{R}$，單值映射、允許多對一），滿足對每一個 $x \in \mathbb{R}$：

$$
\left\{\omega \in \Omega : X\left(\omega\right) \le x\right\} \in \mathcal{F}.
$$

三個組件的操作意義：
- **樣本空間 $\Omega$（sample space）**：所有可能發生的原始結果（outcomes）之集合（例如擲骰子 $\Omega = \{1, 2, 3, 4, 5, 6\}$）。
- **事件空間 $\mathcal{F}$（event space）**：列出所有「我們關心且可以量度機率」的 $\Omega$ 子集合（稱為**事件（event）**），亦即 $\mathcal{F}$-可測集（$\mathcal{F}$-measurable sets）。$\mathcal{F}$ 必須是 **$\sigma$-體**。
- **機率測度 $P$（probability measure）**：一把把事件量化成數字的「尺」（quantitative mechanism）。
- **為何要求 $\left\{\omega : X(\omega) \le x\right\} \in \mathcal{F}$**：確保累積分布函數（cdf）對每個 $x \in \mathbb{R}$ 都有明確定義：
  $$
  \Pr\left[X \le x\right] = P\left(\left\{\omega \in \Omega : X\left(\omega\right) \le x\right\}\right).
  $$

---

### 2.2 Field / Algebra 與為何必須升級為 $\sigma$-Field（`20-2`–`20-3`）

[▶ 25:45](https://youtu.be/szdB35XU79A?t=1545)

#### 定義：體／代數（Field / Algebra，`20-2`）

設 $\mathcal{F}$ 為樣本空間 $\Omega$ 之子集合構成的**非空**收集（nonempty collection），若滿足下列三條公設，稱 $\mathcal{F}$ 為 $\Omega$ 上的一個 **field（或 algebra）**：
1. **$\emptyset \in \mathcal{F}$ 且 $\Omega \in \mathcal{F}$**：必存在自然機制判定結果是否落於不可能事件 $\emptyset$（機率 $0$）或必然事件 $\Omega$（機率 $1$）。
2. **補集封閉（closure under complement）**：$A \in \mathcal{F} \implies A^c \in \mathcal{F}$。能判定結果是否落於 $A$（如偶數點 $\{2, 4, 6\}$，機率 $0.3$），自然能判定是否落於 $A^c$（奇數點 $\{1, 3, 5\}$，機率 $0.7$）。
3. **有限聯集封閉（closure under finite union）**：$A \in \mathcal{F}$ 且 $B \in \mathcal{F} \implies A \cup B \in \mathcal{F}$。能判定是否落於 $A$ 與是否落於 $B$，就能判定是否落於 $A \cup B$。

【口頭】這三條就像數學上的「憲法」——越精簡越好，能涵蓋操作所需就不再加第四條。

#### 為何 Field 不夠用？處理「極限」的反例（`20-3`）

[▶ 32:20](https://youtu.be/szdB35XU79A?t=1940)

令 $\Omega = \mathbb{R}$，取 $\mathcal{F}$ 為所有**兩端點皆為有理數**的開、半開、閉區間（再加上 $\mathbb{R}$ 本身）所構成的集合族（以下**不是逐字稿內容**，是依 field 定義補的嚴謹註記：單一區間族本身對有限聯集尚未封閉，嚴格構成 field 應取「有限個有理端點區間的聯集」；即使如此，下面的可數聯集依然不在其中）。考慮一串漸增區間：

$$
A_i = \left[0,\ 1.\underbrace{010010001\dots 1}_{i\text{ 個 } 1}\right) \in \mathcal{F}.
$$

取它們的無窮聯集 $\bigcup_{i=1}^{\infty} A_i$，其右端點收斂到一個**無理數** $1.01001000100001\dots$，因此 $\bigcup_{i=1}^{\infty} A_i \notin \mathcal{F}$！
亦即：在單純的 field 上做極限運算，極限事件可能掉出 $\mathcal{F}$ 之外、無法量度機率。

#### 定義：$\sigma$-體／$\sigma$-代數（$\sigma$-Field / $\sigma$-Algebra，`20-3`）

將 field 的第 3 條升級為**可數聯集封閉（closure under countable union）**（$\sigma$ 代表求和／極限）：
1. $\emptyset \in \mathcal{F}$ 且 $\Omega \in \mathcal{F}$；
2. $A \in \mathcal{F} \implies A^c \in \mathcal{F}$；
3. 若 $A_i \in \mathcal{F}$（$i = 1, 2, 3, \dots$），則 $\bigcup_{i=1}^{\infty} A_i \in \mathcal{F}$。

【口頭】務必把 **countable（可數）** 這個關鍵字刻在心裡——現代機率論與測度論所有完善的定義都建立在「可數」上；遇到「不可數（uncountable）」時會出現大量未定義漏洞（見第 4.2 節與第 6.3 節）。

---

### 2.3 機率測度與 Kolmogorov 三大公設（`20-4`）

[▶ 35:00](https://youtu.be/szdB35XU79A?t=2100)

#### 定義：機率測度（Probability Measure，`20-4`）

定義在可測空間（measurable space）$\left(\Omega, \mathcal{F}\right)$ 上的集合函數 $P$ 若滿足 **Kolmogorov 三大公設**，稱為機率測度：
1. $0 \le P\left(A\right) \le 1$，$\forall A \in \mathcal{F}$；
2. $P\left(\emptyset\right) = 0$ 且 $P\left(\Omega\right) = 1$；
3. **可數可加性（countable additivity）**：若 $A_1, A_2, \dots \in \mathcal{F}$ 兩兩互斥（disjoint），則
   $$
   P\left(\bigcup_{k=1}^{\infty} A_k\right) = \sum_{k=1}^{\infty} P\left(A_k\right).
   $$

【口頭】
- **巨觀世界的相對頻率（relative frequency）詮釋**：連擲骰子十萬次，出現 $\{1, 2\}$ 的次數加上出現 $\{3, 4\}$ 的次數，必等於出現 $\{1, 2, 3, 4\}$ 的總次數，因此可數可加性在巨觀工程世界完全合理。
- 在某些更深的機率書會討論**次可加性（countable sub-additivity）**（例如微觀量子世界若出現質能轉換概念），屆時許多經典定理將不再成立。
- （以下**不是逐字稿內容**，是與第 01 集 `6-8` 標記呼應的附註：老師口頭稱 Kolmogorov 為「19 世紀的蘇俄機率學家」，但 Kolmogorov 提出公理化機率論屬於 **20 世紀**。）

---

### 2.4 定義在 $\left(\Omega, \mathcal{F}, P\right)$ 上的優點一與優點二（`20-5`–`20-9`）

#### 優點 1：區分「不可觀測的真實世界」與「可觀測的實驗數值」（`20-5`–`20-6`）

[▶ 40:10](https://youtu.be/szdB35XU79A?t=2410)

- 原始機率空間 $\left(\Omega, \mathcal{F}, P\right)$ 代表內部真實發生、但**不可直接觀測（non-observable）**的隨機現象。
- 我們透過實驗裝置 $X$ 將 $\omega \in \Omega$ 映射為**可觀測（observable）**的實數 $x = X(\omega)$，由此誘發出觀測機率空間 $\left(X(\Omega), \mathcal{B}, Q\right)$。
  （以下**不是逐字稿內容**，是對講義 `20-5` 記號的嚴謹補充：講義寫 $\mathcal{B} = \{X(A) : A \subset \mathcal{F}\}$ 與 $Q(X(A)) = P(A)$；嚴格而言應為 $A \in \mathcal{F}$，且僅當 $X$ 為一對一時 $Q(X(A)) = P(A)$ 才無歧義；一般多對一情形的推前測度定義為 $Q(B) = P\left(\left\{\omega : X(\omega) \in B\right\}\right)$。）
- **範例：原子自旋（`20-6`）**：
  - $\Omega = \left\{\text{counterclockwise}, \text{clockwise}\right\}$，$\mathcal{F} = \left\{\emptyset, \{\text{ccw}\}, \{\text{cw}\}, \Omega\right\}$，$P(\{\text{ccw}\}) = 0.4$、$P(\{\text{cw}\}) = 0.6$。
  - 無雜訊實驗裝置將逆時針映到 $+1$（正向電流）、順時針映到 $-1$（逆向電流），定義出兩值隨機變數 $X(\text{ccw}) = 1$、$X(\text{cw}) = -1$。

#### 優點 2：為抽象樣本空間借用實數的排序與代數結構（`20-7`–`20-9`）

[▶ 46:16](https://youtu.be/szdB35XU79A?t=2776)

- 樣本空間 $\Omega$ 本身只是抽象集合（例如動物園裡的動物，或六種交通標誌幾何圖形 $\Omega = \{\blacktriangle, \triangledown, \square, \blacksquare, \diamondsuit, \circ\}$），不像向量空間（vector space）具備公認的加法與純量乘法，更不像實數 $\mathbb{R}$ 擁有公認的四則運算與全序**排序（ordering）**（複數 $\mathbb{C}$ 也無公認全序！）。
- 映射到實數 $\mathbb{R}$ 後，立即借用實數公認的全序關係 $\le$ 來定義 cdf，並可做期望值與四則運算。
- **範例 A（1-1 映射 $X$，`20-7`–`20-8`）**：將 6 個圖形依序映到 $1, 2, 3, 4, 5, 6$。檢驗所有左半區間逆像 $\left\{\omega : X(\omega) \le x\right\}$ 共有 7 個集合（從 $\emptyset$、單元素 $\{\blacktriangle\}$……一路累加到 $\Omega$），$\mathcal{F}$ 必須是包含這 7 個集合（及其補集與聯集）的 $\sigma$-體。
- **範例 B（多對一、無反函數的 $Y$，`20-9`）**：前 3 個圖形映到 $1$，後 3 個映到 $2$。逆像 $\left\{\omega : Y(\omega) \le y\right\}$ 只有 3 個集合（$\emptyset$、前三個圖形集合、$\Omega$），因此只需較小的 $\sigma$-體即可使 $Y$ 成為合法隨機變數。

---

## 3. 期望值的存在性、Riemann 積分與 Lebesgue 積分（`20-10`–`20-13`）

[▶ 56:33](https://youtu.be/szdB35XU79A?t=3393)

### 3.1 正負部拆解 $X^+ / X^-$ 與 Cauchy 分布反例（`20-10`、`20-13`）

[▶ 58:06](https://youtu.be/szdB35XU79A?t=3486)

數學上 **$\left(+\infty\right) + \left(-\infty\right)$ 是未定義的（undefined）**。為避免積分過程中出現無意義的 $\infty - \infty$，實變分析（Real Analysis）採取「先非負、再拆解」的標準路線：

1. **一般函數積分**：先定義非負函數的積分，再將任意實函數拆為正部與負部（呼應 Lec02 `9-23` 的 $u = u^+ - u^-$）：
   $$
   f^+\left(x\right) \equiv \max\left\{f\left(x\right), 0\right\} \ge 0, \qquad
   f^-\left(x\right) \equiv \max\left\{-f\left(x\right), 0\right\} \ge 0, \qquad
   \int f\left(x\right)\, dx \equiv \int f^+\left(x\right)\, dx - \int f^-\left(x\right)\, dx.
   $$
   若 $\int f^+\left(x\right)\, dx = \int f^-\left(x\right)\, dx = \infty$，則此積分**不存在（undefined）**（例如 $\int_{-\infty}^{\infty} \sin x\, dx$）。
2. **隨機變數期望值（`20-13`）**：同理定義 $X^+ = \max\{X, 0\}$、$X^- = \max\{-X, 0\}$，使 $X = X^+ - X^-$，並定義
   $$
   E\left[X\right] \equiv E\left[X^+\right] - E\left[X^-\right] = \int_{0}^{\infty} x\, dP_X\left(x\right) - \int_{-\infty}^{0} \left(-x\right) dP_X\left(x\right).
   $$
   同樣規則適用於 $E[X^3], E[X^5], E[f(X)]$；而 $X^2 \ge 0$ 恆非負，永不會出現 $\infty - \infty$（頂多為 $+\infty$）。
3. **經典反例：Cauchy 分布的期望值不存在（`20-10`）** [▶ 1:02:12](https://youtu.be/szdB35XU79A?t=3732)：
   設 $X$ 的密度為 $f_X(x) = \dfrac{1}{\pi\left(1 + x^2\right)}$，則正部與負部積分皆發散：
   $$
   \int_{0}^{\infty} x \cdot \frac{1}{\pi\left(1 + x^2\right)}\, dx = \int_{-\infty}^{0} \left(-x\right) \cdot \frac{1}{\pi\left(1 + x^2\right)}\, dx = \infty.
   $$
   因此 Cauchy 分布的期望值**不是 $0$，而是不存在（undefined）**！

---

### 3.2 Riemann 積分 vs. Lebesgue 積分與 Dirichlet 函數（`20-11`–`20-12`）

[▶ 1:03:14](https://youtu.be/szdB35XU79A?t=3794)

【口頭】老師以古埃及尼羅河氾濫後重新丈量不規則農地（以及後來建亞斯文高壩改變施肥習慣）的典故，說明 Riemann 積分「切長方形直條」的本質。

#### 1. Riemann 積分（`20-11`）

在 $\left[a, b\right)$ 上定義**階梯函數（step function）** $s(x)$：存在分割 $a = x_0 < x_1 < \dots < x_n = b$ 使 $s(x)$ 在每個開區間 $\left(x_i, x_{i+1}\right)$ 上為常數。若下積分等於上積分，則稱 $f$ 為 Riemann 可積：

$$
\int_{a}^{b} f\left(x\right)\, dx = \sup_{s : s \le f} \int_{a}^{b} s\left(x\right)\, dx = \inf_{s : s \ge f} \int_{a}^{b} s\left(x\right)\, dx.
$$

- **Riemann 不可積的反例（Dirichlet 函數）**：
  $$
  f\left(x\right) = \begin{cases} 1, & x \in \mathbb{Q}, \\ 0, & x \notin \mathbb{Q}. \end{cases}
  $$
  因任意小區間內同時稠密存在有理數與無理數，任何 $s \le f$ 必 $\le 0$、任何 $s \ge f$ 必 $\ge 1$，故下積分 $= 0$、上積分 $= b - a \ne 0$，Riemann 積分失敗！

#### 2. Lebesgue 積分（`20-12`）

[▶ 1:08:21](https://youtu.be/szdB35XU79A?t=4101)

Lebesgue 的觀念突破：**放棄「必須在連續區間上切平台」的限制，改以任意互斥的 Borel 集分割（partition）定義簡單函數！**

- **簡單函數（simple function）**：設 $U_1, \dots, U_m$ 為定義域 $\mathcal{X}$ 的有限個兩兩互斥分割（每個 $U_i$ 為 Borel 集，且 $\bigcup_{i=1}^{m} U_i = \mathcal{X}$），指示函數 $\mathbf{1}\left(x; U_i\right)$ 在 $x \in U_i$ 時為 $1$、否則為 $0$，則線性組合
  $$
  t\left(x\right) = \sum_{i=1}^{m} a_i \mathbf{1}\left(x; U_i\right)
  $$
  稱為簡單函數，其 Lebesgue 積分為
  $$
  \int t\left(x\right)\, dx = \sum_{i=1}^{m} a_i \lambda\left(U_i\right),
  $$
  其中 $\lambda\left(\cdot\right)$ 為一維 **Lebesgue 測度**（對單一區間為「右端減左端」，並依測度論唯一延伸至整個 Borel $\sigma$-體 $\mathcal{B}$；【口頭】課堂上老師為便於直覺理解，簡稱任何 Borel 集都可切成互斥區間的可數聯集再套用可數可加性，但嚴格而言並非每個 Borel 集都是區間的可數聯集，例如無理數集或 Cantor 集）。（註：講義 `20-12` 漏印積分號寫成 $t(x) = \sum a_i \lambda(U_i)$，實際指積分 $\int t(x)\,dx$。）
- 若 $\sup_{t \le f} \int_a^b t(x)\,dx = \inf_{t \ge f} \int_a^b t(x)\,dx$，即為 $f$ 的 **Lebesgue 積分**。
- **重算 Dirichlet 函數的 Lebesgue 積分** [▶ 1:18:39](https://youtu.be/szdB35XU79A?t=4719)：
  將 $[a, b]$ 切成兩個 Borel 集：$U_1 = \mathbb{Q} \cap [a, b]$ 與 $U_2 = [a, b] \setminus \mathbb{Q}$。因為有理數可數，每一個單點 $\{x_i\} = [x_i, x_i]$ 的 Lebesgue 測度皆為 $x_i - x_i = 0$，由可數可加性得 $\lambda(U_1) = \sum 0 = 0$。故 $f$ 本身即為簡單函數，其 Lebesgue 積分為
  $$
  \int_{a}^{b} f\left(x\right)\, dx = 1 \cdot \lambda\left(U_1\right) + 0 \cdot \lambda\left(U_2\right) = 1 \cdot 0 + 0 \cdot \left(b - a\right) = 0!
  $$
- **關係**：每個 step function 都是 simple function 的特例，故 **Riemann 積分是 Lebesgue 積分的特例**，現代機率論全部建立在 Lebesgue 測度與積分之上。

---

## 4. 可測函數、Borel 集與 Vitali 非 Borel 集（`20-14`–`20-17`）

[▶ 1:23:15](https://youtu.be/szdB35XU79A?t=4995)

### 4.1 $\mathcal{F}/\mathcal{B}$-可測函數與 Borel 集（`20-14`）

[▶ 1:24:48](https://youtu.be/szdB35XU79A?t=5088)

#### 定義：$\mathcal{F}/\mathcal{B}$-可測（$\mathcal{F}/\mathcal{B}$-measurable，`20-14`）

實值函數 $f : \left(\Omega, \mathcal{F}\right) \to \left(\mathbb{R}, \mathcal{B}\right)$ 稱為 **$\mathcal{F}/\mathcal{B}$-可測**（因實數軸預設使用 Borel 集 $\mathcal{B}$，常簡稱為 **$\mathcal{F}$-measurable**），若對每一個一維 Borel 集 $H \in \mathcal{B}$ 皆有

$$
\left\{\omega \in \Omega : f\left(\omega\right) \in H\right\} \in \mathcal{F}.
$$

- **Borel 集（Borel set / Borel $\sigma$-algebra $\mathcal{B}$）** [▶ 1:11:56](https://youtu.be/szdB35XU79A?t=4316)：從實數軸上所有開、半開、閉區間出發，經過重複**有限次或可數次集合運算（聯集、交集、補集）**所構成的 $\sigma$-體。
- 【口頭】「Borel set」在文獻中有兩種指涉，需依上下文判別：(1) 單一某個可由區間經可數集合運算生成的實數子集 $H$；(2) 所有這類集合組成的 $\sigma$-體 $\mathcal{B}$。
- **實用性與極限**：$\mathcal{B}$ 在幾乎所有巨觀工程應用中都夠大（usually large enough for practical purposes），但它**並不包含 $\mathbb{R}$ 的所有子集**！

---

### 4.2 Vitali 非 Borel 集構造與證明（`20-15`–`20-17`）

[▶ 1:33:28](https://youtu.be/szdB35XU79A?t=5608)

我們在 $\left[0, 1\right)$ 上構造一個**不屬於 $\mathcal{B}\left[0, 1\right)$ 的實數子集**（由義大利數學家 Vitali 提出）：

#### 步驟 1：模 1 平移與等價類分割（`20-15`）

1. 定義 $\left[0, 1\right)$ 上的**模 1 加法**（圓周平移，超過 $1$ 折回）：
   $$
   x \oplus y \equiv \left(x + y\right) \bmod 1, \qquad
   A \oplus x \equiv \left\{a \oplus x : a \in A\right\}.
   $$
   直觀上，區間（或區間聯集）做模 1 平移**不改變其總長度**（例如 $[0.1, 0.9] \oplus 0.6 = [0.7, 1) \cup [0, 0.5]$，長度仍為 $0.8$）。
2. 定義**等價關係**：對 $x, y \in [0, 1)$，稱 $x \sim y$ 若存在有理數 $r \in \mathbb{Q} \cap [0, 1)$ 使 $x \oplus r = y$（兩者模 1 之差為有理數）。
   - 具遞移性：$x \oplus r_1 = y$ 且 $y \oplus r_2 = z \implies z = x \oplus (r_1 \oplus r_2)$，仍差一個有理數。
   - 任意兩個等價類（equivalence class）要嘛**完全重合**、要嘛**完全互斥**。每個等價類含**可數個**元素（與 $\mathbb{Q}\cap[0,1)$ 一一對應），而全體 $[0, 1)$ 被分割為**不可數個**兩兩互斥的等價類。
3. **構造集合 $H \subset [0, 1)$**：從每一個等價類中**恰選出一個代表點**組成 $H$。

> 【講義補充／待確認討論（`20-17`）】 [▶ 1:40:07](https://youtu.be/szdB35XU79A?t=6007)
> 課堂上老師透過 `20-17` 複習不可數索引集合族 $\{A_\varepsilon\}_{\varepsilon > 0}$ 的上下極限表達：
> - $\bigcap_{\varepsilon > 0}\bigcup_{\alpha > \varepsilon} A_\alpha$ 代表在 $\{A_\alpha\}$ 中出現無窮多次的元素；
> - 其補集 $\bigcup_{\varepsilon > 0}\bigcap_{\alpha > \varepsilon} A_\alpha^c$ 代表只出現有限次的元素；當 $\{A_\alpha\}$ 兩兩互斥且聯集為樣本空間時，其中每個元素恰出現一次。
>
> （以下**不是逐字稿內容**，是依集合論標準定理推論的嚴謹說明：1. 在標準公理化集合論 ZFC 中，保證能從不可數個互斥等價類中「各挑恰好一點」組成 Vitali 集 $H$ 的依據是**選擇公理（Axiom of Choice）**；2. 講義 `20-17` 的表達式 $\bigcup_{\varepsilon>0}\bigcap_{\alpha>\varepsilon} A_\alpha^c$ 當 $\{A_\alpha\}_{\alpha>0}$ 兩兩互斥且聯集為 $\Omega$ 時，因為 $\Omega$ 中**每一個**點都本來就只落於單一一個 $A_\alpha$，該式算出來是整個 $\Omega$，並無法篩選出「每類只留一個代表點」的子集 $H$。此點已列入文末 `⚠️ 待確認清單`。）

#### 步驟 2：反證法證明 $H \notin \mathcal{B}\left[0, 1\right)$（`20-16`）

[▶ 1:44:41](https://youtu.be/szdB35XU79A?t=6281)

對每個有理數 $r \in \mathbb{Q} \cap [0, 1)$ 造出平移集合 $H \oplus r$（共有**可數個**）：

1. **Claim（兩兩互斥）**：對任意 $r_1 \ne r_2 \in \mathbb{Q}\cap[0,1)$，$\left(H \oplus r_1\right) \cap \left(H \oplus r_2\right) = \emptyset$。
   - **證明**：若存在 $a \in (H \oplus r_1) \cap (H \oplus r_2)$，則存在 $h_1, h_2 \in H$ 使 $a = h_1 \oplus r_1 = h_2 \oplus r_2$。因 $r_1 \ne r_2$ 故 $h_1 \ne h_2$；但 $h_1 \sim a \sim h_2$，代表 $h_1, h_2$ 屬於同一等價類，與「$H$ 在每個等價類只取一點」矛盾！$\blacksquare$
2. **完整覆蓋 $[0, 1)$**：因每個 $x \in [0, 1)$ 都屬於某個等價類，必與該類在 $H$ 中的唯一代表點差某個有理數 $r$，故
   $$
   \left[0, 1\right) = \bigcup_{r \in \mathbb{Q}\cap\left[0, 1\right)} \left(H \oplus r\right) \qquad \left(\text{可數個互斥集合的聯集}\right).
   $$
3. **導出矛盾**：假設 $H \in \mathcal{B}\left[0, 1\right)$，在機率空間 $\left([0, 1), \mathcal{B}[0, 1), P\right)$（$P(A) = \int_A dx$ 為 Lebesgue 測度）上套用**可數可加性**與**平移不變性**（對所有 $r \in \mathbb{Q}\cap[0,1)$ 皆有 $\int_{H\oplus r} dx = \int_H dx \equiv \lambda$）：
   $$
   1 = \int_{\left[0, 1\right)} dx = \sum_{r \in \mathbb{Q}\cap\left[0, 1\right)} \int_{H \oplus r} dx = \sum_{r \in \mathbb{Q}\cap\left[0, 1\right)} \lambda.
   $$
   - 若 $\lambda > 0$，右式為可數無窮個正數 $\lambda$ 相加，等於 $\infty \ne 1$；
   - 若 $\lambda = 0$，右式為可數無窮個 $0$ 相加，等於 $0 \ne 1$。
   兩者皆矛盾！因此 $H \notin \mathcal{B}\left[0, 1\right)$（甚至非 Lebesgue 可測）。$\blacksquare$

---

## 5. 簡單函數單調逼近定理：Theorem 13.5 與 13.5a（`20-18`–`20-20`）

[▶ 1:49:17](https://youtu.be/szdB35XU79A?t=6557)

#### Theorem 13.5（`20-18`–`20-19`）

若實值函數 $f : \Omega \to \mathbb{R}$ 為 $\mathcal{F}$-可測，則存在一串 $\mathcal{F}$-可測的簡單函數 $f_n : \Omega \to \mathbb{R}$ 使得：

$$
\begin{cases}
0 \le f_n\left(\omega\right) \uparrow f\left(\omega\right), & \text{對所有滿足 } f\left(\omega\right) \ge 0 \text{ 的 } \omega \in \Omega, \\
0 \ge f_n\left(\omega\right) \downarrow f\left(\omega\right), & \text{對所有滿足 } f\left(\omega\right) \le 0 \text{ 的 } \omega \in \Omega.
\end{cases}
$$

#### 構造性證明（在值域 $Y$ 軸切割 $2^{-n}$ 格點）

對每個正整數 $n$，將實數軸 $Y$ 在 $\left[-n, n\right)$ 內切成寬度為 $2^{-n}$ 的等寬小區間（共 $2n \cdot 2^n$ 段，加上超過 $+n$ 與低於 $-n$ 兩端），定義兩兩互斥的 $\Omega$ 分割 $A_k \in \mathcal{F}$：

$$
A_k =
\begin{cases}
\left\{\omega \in \Omega : n \le f\left(\omega\right)\right\}, & k = n2^n + 1, \\
\left\{\omega \in \Omega : \left(k - 1\right)2^{-n} \le f\left(\omega\right) < k2^{-n}\right\}, & -n2^n + 1 \le k \le n2^n, \\
\left\{\omega \in \Omega : f\left(\omega\right) < -n\right\}, & k = -n2^n.
\end{cases}
$$

接著定義有限值簡單函數 $f_n\left(\omega\right)$（正部取小區間**下端點**使其由下遞增逼近，負部取**上端點**使其由上遞減逼近）：

$$
f_n\left(\omega\right) =
\begin{cases}
n, & \omega \in A_{n2^n + 1}, \\
\left(k - 1\right)2^{-n}, & \omega \in A_k \text{（} 1 \le k \le n2^n \text{）}, \\
k2^{-n}, & \omega \in A_k \text{（} -n2^n + 1 \le k \le 0 \text{）}, \\
-n, & \omega \in A_{-n2^n}.
\end{cases}
$$

因每當 $n \to n + 1$ 時，舊的每個長度 $2^{-n}$ 區間恰好對半切為兩個長度 $2^{-(n+1)}$ 區間且截斷範圍 $[-n, n]$ 擴大，故 $\left|f_n(\omega)\right|$ 單調不減，且對任意固定 $\omega$，一旦 $n > |f(\omega)|$ 便有 $|f(\omega) - f_n(\omega)| \le 2^{-n} \to 0$。$\blacksquare$

【口頭】**這個證明最核心的啟發**：為何不能像微積分一樣在橫軸（定義域 $\Omega$）切，而一定要在**縱軸（值域 $Y$ 軸）切**？因為 $\Omega$ 是抽象樣本空間，元素之間沒有大小順序，無法直接寫 $\le$ 或 $<$；唯有透過函數映射把 $\omega$ 送進實數軸 $Y$，才能用實數區間切出對應回 $\Omega$ 的 partition！

#### Theorem 13.5a（簡單隨機變數逼近，`20-20`）

[▶ 1:56:01](https://youtu.be/szdB35XU79A?t=6961)

- **簡單隨機變數（simple random variable）**：僅取**有限個值**的隨機變數（例如通訊調變常見的 $\pm 1$ 或 $\pm 1, \pm 3$ 符號）。
- **Theorem 13.5a**：若 $X : \Omega \to \mathbb{R}$ 為 $\mathcal{F}$-可測隨機變數，則存在一串 $\mathcal{F}$-可測簡單隨機變數 $X_n$，使得
  $$
  X_n^+ \uparrow X^+ \qquad \text{且} \qquad X_n^- \uparrow X^-.
  $$
  （等價於 $X(\omega) \ge 0$ 時 $0 \le X_n(\omega) \uparrow X(\omega)$、$X(\omega) \le 0$ 時 $0 \ge X_n(\omega) \downarrow X(\omega)$。）
- **威力與用途**：簡單隨機變數只取有限個值，因此**所有高階動差必有界且存在**，動差生成函數（MGF）處處可微；許多機率定理只要先對簡單隨機變數證明，再透過 Theorem 13.5a 取單調極限，即可推廣至所有一般隨機變數（下一集 Lec05 證明 Theorem 20.1 與 Lec06 建立期望值積分皆仰賴此定理！）。

---

## 6. 隨機向量、隨機過程與「同一機率空間」的威力與限制（`20-21`–`20-26`）

[▶ 1:59:04](https://youtu.be/szdB35XU79A?t=7144)

### 6.1 隨機向量與聯合分布自動可測（`20-21`–`20-23`）

#### 三種等價定義（`20-21`）

1. 建立在 $\left(\Omega, \mathcal{F}, P\right)$ 上的向量值可測函數 $\mathbf{X} : \Omega \to \mathbb{R}^k$（對所有 $k$ 維 Borel 集 $H \in \mathcal{B}^k$，逆像屬於 $\mathcal{F}$；例如二維 Borel 集由長方形經可數交聯生成）。（註：講義 `20-21` 第一行印成 $\{\omega \in \Omega : \mathbf{X}(\omega) = x_k\} \in \mathcal{F}$，依上下文應指各分量可測或對任意 $H \in \mathcal{B}^k$ 有 $\{\omega : \mathbf{X}(\omega) \in H\} \in \mathcal{F}$。）
2. 有限個隨機變數的集合，**每一個都定義在同一個機率空間（the same probability space）上**。
3. 帶有限指標集 $I$ 的隨機變數族 $\left\{X_i, i \in I\right\}$，每個 $X_i$ 皆定義在**同一個機率空間**上。

#### 為何關鍵字是「the same probability space」？（`20-22`）

[▶ 2:02:08](https://youtu.be/szdB35XU79A?t=7328)

若 $X_1, \dots, X_k$ 定義在**同一個** $\left(\Omega, \mathcal{F}, P\right)$ 上，則任意兩個（或多個）分量的**聯合分布（joint distribution）**自動 well-defined，完全不須額外逐條指定兩兩、三三關係！證明只用 De Morgan 定律與 $\sigma$-體封閉性：

$$
\begin{aligned}
A_i \equiv \left\{\omega \in \Omega : X_i\left(\omega\right) \le x_i\right\} \in \mathcal{F}, &\qquad A_j \equiv \left\{\omega \in \Omega : X_j\left(\omega\right) \le x_j\right\} \in \mathcal{F} \\
\implies A_i^c, A_j^c \in \mathcal{F} \quad &\text{（補集封閉）} \\
\implies A_i^c \cup A_j^c \in \mathcal{F} \quad &\text{（可數聯集封閉）} \\
\implies \left(A_i^c \cup A_j^c\right)^c = A_i \cap A_j \in \mathcal{F} \quad &\text{（補集封閉）}.
\end{aligned}
$$

因此 $\Pr\left[X_i \le x_i \wedge X_j \le x_j\right] = P\left(A_i \cap A_j\right)$ 必定可量度！（同理可證 $\sigma$-體對**可數交集**也封閉。）

- **練習範例（`20-23`）**：在 6 個幾何圖形 $\Omega$ 上同時定義 $X_1$（交替映到 $1, 2$）與 $X_2$（前三映到 $1$、後三映到 $2$），$\mathcal{F}$ 只要包含使 $X_1, X_2$ 各自可測的 6 個集合所生成的 $\sigma$-體，即可立刻計算任意聯合事件如 $\Pr[X_1 \le 1 \wedge X_2 \le 1]$。

---

### 6.2 隨機過程與優點三（`20-24`–`20-25`）

[▶ 2:06:44](https://youtu.be/szdB35XU79A?t=7604)

#### 定義：隨機過程（Random Process，`20-24`）

將隨機向量推廣至指標集 $I$ 可為可數無窮（如 $I = \mathbb{N}$，離散時間）或不可數無窮（如 $I = \mathbb{R}$ 或 $[0, 1)$，連續時間）的隨機變數族 $\left\{X_t, t \in I\right\}$，其中**每一個 $X_t$ 皆定義在同一個機率空間 $\left(\Omega, \mathcal{F}, P\right)$ 上**。

#### 建立在 $\left(\Omega, \mathcal{F}, P\right)$ 上的優點 3（`20-25`）

對任意有限個時間點 $t_1, \dots, t_k \in I$ 與任意實數 $x_1, \dots, x_k$，所有**有限維聯合分布（finite-dimensional joint distributions）**自動為事件且一致地 well-defined，無須冗長地枚舉所有兩兩、三三與 $k$ 維聯合分布：

$$
\left[X_{t_1} \le x_1 \wedge \cdots \wedge X_{t_k} \le x_k\right] = \bigcap_{i=1}^{k} \left\{\omega \in \Omega : X_{t_i}\left(\omega\right) \le x_i\right\} \in \mathcal{F}.
$$

---

### 6.3 反例：有限維分布全同，連續時間極值卻完全不同（`20-25`–`20-26`）

[▶ 2:10:47](https://youtu.be/szdB35XU79A?t=7847)

然而，**逆命題並不成立**：僅給定一個連續時間隨機過程的所有有限維聯合分布，**並不足以完全決定其所有統計性質**（特別是涉及「不可數個時間點」的極值事件，例如雜訊在連續時間區間 $[0, 1)$ 內的最大／最小值）！

#### 反例構造（`20-26`）

取機率空間 $\Omega = \left[0, 1\right)$，配 Lebesgue 均勻測度 $P\left(A\right) = \int_A d\alpha$。對 $t \in \left[0, 1\right)$ 定義兩個連續時間隨機過程：

$$
X_t\left(\omega\right) =
\begin{cases}
1, & \omega \ne t, \\
0, & \omega = t,
\end{cases}
\qquad \text{與} \qquad
Y_t\left(\omega\right) \equiv 1 \quad \left(\forall\, \omega \in \left[0, 1\right)\right).
$$

（註：講義 `20-26` PDF 文字層抽出時 `≠` 缺字印成兩行皆 `ω = t`，逐字稿 `[2:11:47]` 明確說明 $X_t(\omega)$ 唯有在 $\omega = t$ 那一點掉到 $0$、其餘皆為 $1$。）

1. **所有有限維聯合分布完全相同**：任取有限個時間點 $t_1, \dots, t_k \in [0, 1)$ 與任意 $x_1, \dots, x_k \in \mathbb{R}$：
   - 若 $\min_{1 \le i \le k} x_i \ge 1$，則對所有 $\omega$ 皆有 $X_{t_i}(\omega) \le 1 \le x_i$，交集為 $\Omega$，機率 $= 1$；
   - 若存在某個 $x_j < 1$，則 $\left\{\omega : X_{t_j}(\omega) \le x_j\right\}$ 最多只包含單點 $\{t_j\}$（若 $0 \le x_j < 1$）或為空集合（若 $x_j < 0$），其 Lebesgue 測度必為 $0$！
   故對任意 $k$ 與任意取樣點，兩者聯合分布完全一致：
   $$
   \Pr\left[X_{t_1} \le x_1 \wedge \cdots \wedge X_{t_k} \le x_k\right]
   = \begin{cases} 1, & \min_{1 \le i \le k} x_i \ge 1, \\ 0, & \text{otherwise} \end{cases}
   = \Pr\left[Y_{t_1} \le x_1 \wedge \cdots \wedge Y_{t_k} \le x_k\right].
   $$
2. **不可數時間區間上的最小值機率卻截然相反**：
   - 對每一個 $\omega \in [0, 1)$，只要取 $t = \omega$ 便有 $X_\omega(\omega) = 0 < 1$，因此 $\min_{t\in[0,1)} X_t(\omega) = 0 < 1$ 對所有 $\omega$ 成立：
     $$
     \Pr\left[\min_{t \in \left[0, 1\right)} X_t < 1\right] = P\left(\Omega\right) = 1.
     $$
   - 反觀 $Y_t(\omega) \equiv 1$，永遠不會小於 $1$：
     $$
     \Pr\left[\min_{t \in \left[0, 1\right)} Y_t < 1\right] = P\left(\emptyset\right) = 0!
     $$

【口頭】老師預告在 **Section 37（布朗運動，Brownian motion）** 中，我們將會深入處理連續時間隨機過程在區間內的最大／最小值分布（屆時靠路徑連續性解決不可數問題；課堂上老師也提到布朗運動與 Wiener、Einstein 的歷史淵源）。

---

## 7. 下集預告：由隨機變數生成的 $\sigma$-體 $\sigma\left(X\right)$（`20-27`）

[▶ 2:15:21](https://youtu.be/szdB35XU79A?t=8121)

課堂最後 3 分鐘，老師反轉思考方向作為下週開場：
- 前面都是**先給定 $\mathcal{F}$**，再檢查函數 $X$ 是否為合法隨機變數。
- 反過來，若**先給定映射 $X$**（例如只取 $+1$ 與 $-1$ 的二值函數），我們其實只關心 4 種 Borel 集逆像（不含 $\pm 1$、只含 $+1$、只含 $-1$、兩者皆含），不需要龐大的事件空間。
- 使 $X$ 成為合法隨機變數的**最小 $\sigma$-體**，稱為由 $X$ 生成的 $\sigma$-體 $\sigma\left(X\right)$——下一集（[第 05 集](05-sigma-fields-distributions-and-convergence-in-probability.md)）將從 **Theorem 20.1** 正式展開！

---

## 8. 一頁速查表

### 核心定義與公設

| 名稱 | 內容 |
|---|---|
| 隨機變數（`20-1`） | $X : \Omega \to \mathbb{R}$ 滿足 $\left\{\omega : X(\omega) \le x\right\} \in \mathcal{F}\ \forall x \in \mathbb{R}$（使 cdf 有定義） |
| $\sigma$-體（`20-3`） | 非空子集族：$\emptyset, \Omega \in \mathcal{F}$；補集封閉；**可數聯集**封閉（推得可數交集也封閉） |
| 機率測度（`20-4`） | Kolmogorov 三公設：$0 \le P(A) \le 1$；$P(\emptyset)=0, P(\Omega)=1$；互斥列**可數可加性** |
| 期望值存在性（`20-10`, `20-13`） | $X = X^+ - X^-$，$E[X] = E[X^+] - E[X^-]$；若兩者皆 $\infty$ 則不存在（如 Cauchy 分布） |
| $\mathcal{F}/\mathcal{B}$-可測（`20-14`） | $\forall H \in \mathcal{B}$，$\left\{\omega : f(\omega) \in H\right\} \in \mathcal{F}$；$\mathcal{B}$ 為區間經可數運算生成的 Borel $\sigma$-體 |
| 隨機向量／過程（`20-21`, `20-24`） | 定義在**同一個** $\left(\Omega, \mathcal{F}, P\right)$ 上的有限／無限隨機變數族 |

### 關鍵定理、反例與直覺對照

| 項目 | 結論 | 核心機制／關鍵一步 |
|---|---|---|
| 建立在 $\left(\Omega,\mathcal{F},P\right)$ 的三大優點 | 1. 不可觀測→可觀測；2. 借用 $\mathbb{R}$ 排序與運算；3. 有限維聯合分布自動 well-defined | $A_i \cap A_j = (A_i^c \cup A_j^c)^c \in \mathcal{F}$ |
| Field 升級 $\sigma$-Field（`20-3`） | 僅有理端點區間族對無限聯集不封閉 | $A_i = [0, 1.01001\dots 1)$ 的可數聯集右端點為無理數 |
| Riemann vs. Lebesgue（`20-11`–`20-12`） | Dirichlet 函數 Riemann 不可積，Lebesgue 積分 $= 0$ | 放棄區間 step function，改用 Borel 集 partition（$\lambda(\mathbb{Q}) = 0$） |
| Vitali 非 Borel 集（`20-15`–`20-16`） | 存在 $H \subset [0, 1)$ 不屬於 $\mathcal{B}[0, 1)$ | 模 1 有理數等價類各取一點；$1 = \sum_{r\in\mathbb{Q}\cap[0,1)} \lambda$ 導出 $\infty$ 或 $0$ 矛盾 |
| Theorem 13.5 / 13.5a（`20-18`–`20-20`） | 任意 $\mathcal{F}$-可測 $X$ 可被簡單隨機變數單調逼近（$X_n^+ \uparrow X^+, X_n^- \uparrow X^-$） | 在**值域 $Y$ 軸**切 $2^{-n}$ 格點反推 $\Omega$ 分割；先證簡單再推一般 |
| 連續時間反例（`20-26`） | 有限維分布全同 $\not\Rightarrow$ 不可數極值統計性質相同 | $X_t(\omega) = \mathbf{1}_{\omega\ne t}$ 與 $Y_t \equiv 1$：有限維同，但 $\Pr[\min X_t < 1] = 1 \ne 0$ |

---

## 9. 與前後集數的連結

| 本集觀念 | 前後在哪裡用到 |
|---|---|
| 數列 $\limsup$ 與 $Y_n(\omega)$ 的測度詮釋 | 承接 [第 03 集](03-chernoff-theorem-and-law-of-the-iterated-logarithm.md) 的重對數律（LIL）與 [第 01 集](01-the-law-of-large-numbers.md) 的強／弱大數法則 |
| 正負部拆解 $X = X^+ - X^-$ | 承接 [第 02 集](02-large-deviations-and-chernoff-theorem.md) `9-23`，並用於 [第 06 集](06-glivenko-cantelli-expected-values-and-moment-inequalities.md) Section 21 期望值完整建構 |
| Theorem 13.5a 簡單隨機變數逼近 | 直接用於 [第 05 集](05-sigma-fields-distributions-and-convergence-in-probability.md) Theorem 20.1 的證明，以及後續期望值與單調收斂定理 |
| 由 $X$ 生成的 $\sigma$-體 $\sigma(X)$ 預告 | 直接銜接 [第 05 集](05-sigma-fields-distributions-and-convergence-in-probability.md) 開場（`20-27`–`20-32`） |
| 連續時間隨機過程的極值微妙處（`20-26`） | 預告 Section 37 布朗運動（`12.pdf`，預計第 12 集） |

---

## 附：本集一句話總結

> **把隨機變數嚴謹定義為共同機率空間 $\left(\Omega, \mathcal{F}, P\right)$ 上映射到實數軸的可測函數，一口氣解決了觀測建模、實數排序與任意有限維聯合分布的完備性；而從 Riemann 升級到 Lebesgue（以 Borel 分割取代區間階梯）並在值域 $Y$ 軸切割 $2^{-n}$ 用簡單隨機變數單調逼近，則是整個高等機率論能從有限狀態平滑跨向一般測度空間的基石——但同時也要警惕「不可數」帶來的 Vitali 非 Borel 集與連續時間極值漏洞。**

---

## ⚠️ 待確認清單

1. **上課日期待補**：逐字稿與講義均未記載實際錄影日期，暫以 `待補` 標註。
2. **講義 `20-17` 與 Vitali 集存在性表達**：講義 `20-17` 寫出 $\bigcup_{\varepsilon>0}\bigcap_{\alpha>\varepsilon} A_\alpha^c$ 並註記「當 $\{A_\alpha\}_{\alpha>0}$ 兩兩互斥時，包含恰出現一次的元素」；但在標準 ZFC 集合論中，從不可數個互斥等價類各選一點構成 $H$ 需仰賴**選擇公理（Axiom of Choice）**，且若 $\{A_\alpha\}$ 互斥並覆蓋 $\Omega$，該集合運算結果為整個 $\Omega$ 而非僅取每類一點。此細節待與老師原意再確認。
3. **講義 `20-21` 隨機向量定義筆誤**：第一行寫作 `$\{\omega \in \Omega : \mathbf{X}(\omega) = x_k\} \in \mathcal{F}$`，依上下文與 `20-22`、`20-27` 應指各分量可測或對任意 $H \in \mathcal{B}^k$ 滿足 $\{\omega \in \Omega : \mathbf{X}(\omega) \in H\} \in \mathcal{F}$。

---

*筆記依據陳伯寧教授「通訊高等機率」Lec04 錄影逐字稿（whisper large-v3-turbo，2:18:32）與講義 `4.pdf`（Section 20，`20-1`–`20-26`）整理。*
