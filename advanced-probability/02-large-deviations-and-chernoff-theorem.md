---
course: 通訊高等機率（陽明交大電機系，109學年度，陳伯寧）
episode: 2
lecture: Lec02
date: 待補
video: https://youtu.be/PJgMha2D30c
notes: '講義 `3.pdf`（Section 9: Large Deviations and The Law of The Iterated Logarithm）`9-1` ～ `9-44`'
---

# 第 2 集 · Lec02：動差／累積量生成函數、大偏差理論與 Chernoff 上下界 [▶ 影片](https://youtu.be/PJgMha2D30c)

← 上一集：[01](01-the-law-of-large-numbers.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[03](03-chernoff-theorem-and-law-of-the-iterated-logarithm.md) →

> **課程**：通訊高等機率（Advanced Probability for Communications，課號 `ECM9028`），陽明交大電機系 109 學年度 — 第 2 集
> **講者**：陳伯寧教授（Po-Ning Chen）
> **來源**：YouTube 錄影逐字稿（2:12:06，whisper large-v3-turbo）＋ 講義 `3.pdf` `9-1`–`9-44`
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【講義補充】` 講義有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「Stieltjes integral」常聽成「stillt's / Steel-T's integral」，「Taylor 展開式」聽成「Tile / 態度展開式」，「moment generating function」聽成「moment-90 / moment 9-1 / moment 9000 / moment 轉移方形／整形方形」，「cumulant generating function」聽成「Cumulant 整合型／genuin / 90 function」，「Cauchy-Schwarz inequality」聽成「Colchus-Schwarz / cultured swatting / culture-swag inequality」，「Hölder's inequality」聽成「holder 型／holding equality」，「Jensen's inequality」聽成「Gensen Equality」，「Lyapunov's inequality」聽成「Leapo 的 equality」，「Neyman-Pearson Lemma」聽成「Newman Pearson Lemma」，「Chernoff's Theorem」聽成「churn of theorem」，「convolutional code」聽成「Compressional Code」，「importance sampling」聽成「important sampling」，「Billingsley」聽成「Biennesley / Biddens 里」，「Ethernet」聽成「醫生內」，「$\tau$」常聽成「兔／淘」，「$\rho$」常聽成「Role / Raw / Haw」，「$\hat{Y}$」聽成「Y head」。以下正文一律依講義還原為正確術語，不再逐處標註。

> 這一集展開 **Section 9（Large Deviations and The Law of The Iterated Logarithm）** 的前半部（`9-1`–`9-44`）：在確認大數法則成立之後，進一步追問「**樣本平均收斂到期望值到底有多快？**」。課程先建立**動差生成函數（MGF）**與**累積量生成函數（CGF）**的嚴謹性質（含收斂半徑與分布唯一決定性 Theorem 30.1、獨立和的累積量可加性），接著用指數型 Markov 不等式推導**大偏差速率函數（large deviation rate function）**與 Chernoff 上界，並透過**指數扭曲分布（exponentially twisted distribution）**（同時揭示通訊中**重要性取樣 Importance Sampling** 的核心機制）與**零均值隨機變數非負機率下界（Theorem 9.2）**，完整證明大數法則的錯誤機率具有**指數緊緻的上下界**，最後以高斯雜訊變異數估計與硬幣機率估計兩個數值實例，具體展現「大數」所需的樣本規模。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 上週回顧與 $\theta_n \ge 1$ 口頭說明更正](#1-上週回顧與-theta_n-ge-1-口頭說明更正)
- [2. 大偏差問題動機與 Markov 不等式的工程視角](#2-大偏差問題動機與-markov-不等式的工程視角)
- [3. 動差生成函數（MGF）與動差唯一決定分布](#3-動差生成函數mgf與動差唯一決定分布)
  - [3.1 MGF 定義、Stieltjes 積分與 Taylor 展開反例](#31-mgf-定義stieltjes-積分與-taylor-展開反例)
  - [3.2 逐項微分（Lemma A29）與分布唯一性（Theorem 30.1、Example 9.2）](#32-逐項微分lemma-a29與分布唯一性theorem-301example-92)
- [4. 累積量生成函數（CGF）與可加性](#4-累積量生成函數cgf與可加性)
- [5. 大偏差上界與大偏差速率函數](#5-大偏差上界與大偏差速率函數)
  - [5.1 大偏差 vs. 小偏差與平移歸約至 $\Pr\left[\bar{Y} \ge 0\right]$](#51-大偏差-vs-小偏差與平移歸約至-prleftbary-ge-0right)
  - [5.2 $-\infty < E\left[Y\right] < 0$ 下 $M_Y\left(t\right)$ 的嚴格凸性與極小值分析](#52--infty--eleftyright--0-下-m_ylefttright-的嚴格凸性與極小值分析)
- [6. 扭曲分布（Twisted Distribution）與重要性取樣](#6-扭曲分布twisted-distribution與重要性取樣)
  - [6.1 指數扭曲定義、可逆機率放大與三因子分解](#61-指數扭曲定義可逆機率放大與三因子分解)
  - [6.2 扭曲後的動差性質與 Jensen＋Lyapunov 下界](#62-扭曲後的動差性質與-jensenlyapunov-下界)
- [7. 零均值下界定理（Theorem 9.2）與純動差／累積量下界](#7-零均值下界定理theorem-92與純動差累積量下界)
- [8. Chernoff 定理的上下界推導與指數緊緻性](#8-chernoff-定理的上下界推導與指數緊緻性)
- [9. 兩道數值實例：大數究竟要多大？](#9-兩道數值實例大數究竟要多大)
  - [9.1 例一：估計零均值高斯雜訊變異數 $\sigma^2$](#91-例一估計零均值高斯雜訊變異數-sigma2)
  - [9.2 例二：估計硬幣正面機率 $p$（公平 vs. 偏倚硬幣）](#92-例二估計硬幣正面機率-p公平-vs-偏倚硬幣)
- [10. 一頁速查表](#10-一頁速查表)
- [11. 與後續集數的連結](#11-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 講義 |
|---|---|---|
| 上週回顧（Borel-Cantelli 引理）與 $\theta_n \ge 1$ 解釋更正 | [▶ 00:00](https://youtu.be/PJgMha2D30c?t=0) | 回顧 `2.pdf` `6-6`–`6-36` |
| 大偏差動機：收斂多快？Markov 不等式以動差界定機率 | [▶ 04:03](https://youtu.be/PJgMha2D30c?t=243) | `3.pdf` `9-1` |
| 動差生成函數（MGF）、Stieltjes 積分、反例、Lemma A29、Theorem 30.1 | [▶ 10:17](https://youtu.be/PJgMha2D30c?t=617) | `3.pdf` `9-2`–`9-7` |
| 累積量生成函數（CGF）、前四階累積量與兩大核心性質 | [▶ 25:26](https://youtu.be/PJgMha2D30c?t=1526) | `3.pdf` `9-8`–`9-10` |
| 大偏差 vs. 小偏差、指數型 Markov 上界與大偏差速率函數 $I_Y(y)$ | [▶ 36:09](https://youtu.be/PJgMha2D30c?t=2169) | `3.pdf` `9-11`–`9-13` |
| $-\infty < E[Y] < 0$ 下 $M_Y(t)$ 的嚴格凸性、$\tau < \infty$ 與 $\rho > 0$ | [▶ 54:03](https://youtu.be/PJgMha2D30c?t=3243) | `3.pdf` `9-14`–`9-16` |
| 指數扭曲分布（Twisted Distribution）、重要性取樣與三因子下界 | [▶ 1:06:24](https://youtu.be/PJgMha2D30c?t=3984) | `3.pdf` `9-17`–`9-22` |
| Theorem 9.2（零均值下界）與純累積量形式下界 | [▶ 1:33:21](https://youtu.be/PJgMha2D30c?t=5601) | `3.pdf` `9-23`–`9-26` |
| Chernoff 上下界完整推導與指數緊緻性（$\rho^n + \hat{\rho}^n$） | [▶ 1:50:48](https://youtu.be/PJgMha2D30c?t=6648) | `3.pdf` `9-27`–`9-37` |
| 例一（高斯雜訊變異數估計）與例二（硬幣正面機率估計） | [▶ 2:02:59](https://youtu.be/PJgMha2D30c?t=7379) | `3.pdf` `9-38`–`9-44` |

---

## 1. 上週回顧與 $\theta_n \ge 1$ 口頭說明更正

[▶ 00:00](https://youtu.be/PJgMha2D30c?t=0)

【口頭】開場先複習上週最關鍵的兩個工具——第一與第二 Borel-Cantelli 引理：
- 若 $\sum P\left(A_n\right) < \infty$，則 $P\left(\limsup A_n\right) = 0$，表示觀測到的現象全只會發生有限次，對漸近大數據統計沒有影響；強大數法則的證明核心皆源於此。
- 反向若 $\sum P\left(A_n\right) = \infty$，還需額外條件（獨立，或弱化至兩兩獨立 pairwise independent）才能保證 $P\left(\limsup A_n\right) = 1$（完整涵蓋所有無限多次發生之現象）；若缺乏獨立條件則無法判斷涵蓋比例。

【口頭】**更正上週（Lec01 `1:43:45`）對 $\theta_n \ge 1$ 的口頭解釋** [▶ 03:33](https://youtu.be/PJgMha2D30c?t=213)：老師主動澄清，上週證明精煉版第二 Borel-Cantelli 引理（Theorem 6.3）時，口頭把 $\theta_n$ 分子拆成 $k=j$ 與 $k \ne j$ 並說「對角項就是分母、非對角項是額外正項」——**那個口頭拆法是錯的**（因分母展開的對角項是 $\sum P^2(A_j)$ 而非 $\sum P(A_j)$）；不過結論 $\theta_n \ge 1$ 本身完全正確（嚴格理由如 `2.pdf` `6-34` 所示，來自 $\operatorname{Var}[S_n] = m_n^2(\theta_n - 1) \ge 0$）。

---

## 2. 大偏差問題動機與 Markov 不等式的工程視角

[▶ 04:03](https://youtu.be/PJgMha2D30c?t=243)（`3.pdf` `9-1`）

強／弱大數法則告訴我們樣本平均會收斂到期望值 $m$，下一個自然的問題是：**收斂到底有多快（How fast）？** 具體而言，我們想量化誤差機率

$$
\Pr\left[\left|\frac{1}{n}\left(X_1 + X_2 + \cdots + X_n\right) - m\right| \ge \varepsilon\right]
$$

趨近於 $0$ 的速度——是對數級、多項式級，還是指數級（exponentially fast，例如 $0.5^n$）？這就是**大偏差理論（Large Deviations）**的主題，其兩大核心工具是**動差生成函數（moment generating function）**與 **Markov 不等式（Markov's inequality）**。

【口頭】**為什麼 Markov 不等式如此重要？** [▶ 06:39](https://youtu.be/PJgMha2D30c?t=399)
觀察 Markov 不等式的左右兩邊：

$$
\underbrace{\Pr\left[\left|Z\right| \ge L\right]}_{\text{特定區間的機率（難算、難直接估）}} \le \frac{1}{L^k} \underbrace{E\left[\left|Z\right|^k\right]}_{\text{動差（易由大量觀測取得）}}.
$$

- 在通訊偵測問題中（例如 Neyman-Pearson 引理的對數概似比檢定 log-likelihood ratio test，$\ln \frac{p(x)}{q(x)} \gtrless \text{threshold}$），左側正是系統的**錯誤機率**，通常極小且難以直接解析或模擬求得。
- 右側的**動差（moments）**（如一階平均、二階能量／變異數，或在生醫訊號如腦波分析中用到的三階動差）則可以透過大數法則從實測資料穩定估計。
- 因此，機率論中大量不等式的共同精神就是：**用容易取得的動差，去夾出難以計算的事件機率上下界**。這也正是為何必須徹底掌握動差生成函數。

---

## 3. 動差生成函數（MGF）與動差唯一決定分布

[▶ 10:17](https://youtu.be/PJgMha2D30c?t=617)（`3.pdf` `9-2`–`9-7`）

### 3.1 MGF 定義、Stieltjes 積分與 Taylor 展開反例

#### 定義：動差生成函數（Moment Generating Function, MGF）（`9-2`）

隨機變數 $X$ 的動差生成函數定義為

$$
M\left(t\right) = E\left[\exp\left(tX\right)\right] = \int_{-\infty}^{\infty} e^{tx}\, dF\left(x\right),
$$

定義域為**所有使此積分有限（finite）的實數 $t$**，其中 $F\left(\cdot\right)$ 為 $X$ 的累積分布函數（cumulative distribution function, cdf）。若某處 $t$ 使其發散到 $\infty$，該處視為無定義（undefined）。

- **Stieltjes 積分記號** $\int_{\mathcal{X}} \left(\cdot\right)\, dF\left(x\right)$：同時統一連續型與離散型隨機變數。若 $X$ 為連續型且具機率密度函數 $f(x)$，則 $dF(x) = f(x)\,dx$；若 $X$ 為離散型，則自動理解為對所有支撐點求和 $\sum_n (\cdot) \Pr[X = x_n]$。往後推導一律採用此記號，一次證明就同時涵蓋連續與離散情形。

#### MGF 名稱的由來與陷阱（`9-3`）

對所有實數 $x$，指數函數的 Taylor 展開恆成立：$e^{tx} = \sum_{k=0}^{\infty} \frac{t^k}{k!} x^k$。代入 $X$ 並嘗試將期望值與無窮級數互換：

$$
E\left[\exp\left\{tX\right\}\right] = E\left[\sum_{k=0}^{\infty} \frac{t^k}{k!} X^k\right] \stackrel{?}{=} \sum_{k=0}^{\infty} \frac{t^k}{k!} E\left[X^k\right].
$$

**重要警語**：上述等號**不見得成立**！至少要求 $X$ 的**所有階動差都存在（有限）**，否則右側級數甚至沒有定義。

**反例（`9-3`）**：設 $X$ 的 pdf 為 $f(x) = \frac{1}{\left(x + 1\right)^2}$（$x \ge 0$），其餘為 $0$（總積分 $\int_0^\infty (x+1)^{-2}\,dx = 1$）。對所有 $k \ge 1$，動差 $E\left[X^k\right] = \infty$；但直接計算 MGF 卻在 $t \le 0$ 有限：

$$
E\left[e^{tX}\right] =
\begin{cases}
1 + t e^{-t} \int_{-t}^{\infty} s^{-1} e^{-s}\, ds, & \text{if } t < 0, \\
1, & \text{if } t = 0, \\
\infty, & \text{if } t > 0.
\end{cases}
$$

此時級數 $\sum_{k=0}^{\infty} \frac{t^k}{k!} E\left[X^k\right] = 1 + \sum_{k=1}^{\infty} \frac{t^k}{k!}\cdot \infty$ 並非良好定義的函數，故**絕不能**把 $E\left[e^{tX}\right]$ 寫成該冪級數展開。

【口頭】[▶ 16:49](https://youtu.be/PJgMha2D30c?t=1009) 實務上確實會遇到動差發散的現象：例如 1994–1995 年網路界量測未經流量整形（shaping）的乙太網路（Ethernet）封包流量時，就發現流量具有重尾特性，連二階動差（變異數）都會發散。

---

### 3.2 逐項微分（Lemma A29）與分布唯一性（Theorem 30.1、Example 9.2）

[▶ 17:50](https://youtu.be/PJgMha2D30c?t=1070)（`3.pdf` `9-4`–`9-7`）

#### Lemma（Billingsley Appendix A29）

若冪級數 $f\left(x\right) = \sum_{k=0}^{\infty} a_k x^k$ 對所有 $\left|x\right| < r$（某正數 $r > 0$）皆收斂，則 $f\left(\cdot\right)$ 在 $\left|x\right| < r$ 上可微分，且可逐項微分：

$$
f'\left(x\right) = \frac{df\left(x\right)}{dx} = \sum_{k=1}^{\infty} k a_k x^{k-1}.
$$

代入 $x = 0$ 得 $a_1 = f'\left(0\right)$；若導數級數仍在 $\left|x\right| < r$ 收斂，再微分代 $0$ 得 $a_2 = \frac{1}{2!} f''\left(0\right)$，依此類推可得所有係數。

- **應用至 MGF（`9-5`）**：若存在常數 $A > 0$ 使得 $E\left[\left|X^k\right|\right] < A^k$（例如 $X$ 為有界隨機變數），則講義 `9-5` 指出 $E\left[e^{tX}\right] = \sum_{k=0}^{\infty} \frac{t^k}{k!} E\left[X^k\right]$ 及其各階導數在 $\left|t\right| < 1/A$ 內皆收斂（以下**不是逐字稿內容**，是依比值檢驗推論的：因分母有 $k!$，此條件實際上足以保證對所有 $t \in \mathbb{R}$ 皆絕對收斂），於是對所有 $k \ge 1$：
  $$
  E\left[X^k\right] = M^{\left(k\right)}\left(0\right) = \left.\frac{d^k M\left(t\right)}{dt^k}\right|_{t=0}.
  $$
  這就是「動差生成函數」名稱的由來：透過連續微分並代 $t=0$ 即可生成各階動差。
- **本節預設假設（`9-5`）**：為求簡潔，除非另行聲明，**本節後續推導皆假設所討論隨機變數的所有階動差均存在，且皆可透過對 MGF 連續微分在 $t=0$ 處取得**。

#### 知道所有階動差，是否就唯一決定分布？（`9-6`–`9-7`）

**答案：不一定！** 即使所有動差都存在，兩個不同分布仍可能擁有完全相同的各階動差。必須加上**正收斂半徑（positive radius of convergence）**條件。

#### Theorem 30.1（動差唯一決定分布的充分條件）

假設 $X$ 的所有階動差均存在。若冪級數 $\sum_{k=0}^{\infty} \frac{t^k}{k!} E\left[X^k\right]$ 具有**正收斂半徑**（即存在 $r > 0$ 使對所有 $\left|t\right| < r$ 級數收斂），則 $X$ 的機率分布由其各階動差**唯一決定**。

#### Example 9.2（用 Theorem 30.1 決定二項和的分布）[▶ 23:55](https://youtu.be/PJgMha2D30c?t=1435)（`9-6`–`9-7`）

設 $X_1, \dots, X_n$ 為 i.i.d. 白努利隨機變數，$\Pr\left[X_j = 1\right] = p$、$\Pr\left[X_j = 0\right] = 1 - p$，令 $S_n = X_1 + \cdots + X_n$。

1. 由獨立性與二項式展開計算 $S_n$ 的 MGF：
   $$
   E\left[e^{t S_n}\right] = \prod_{j=1}^{n} E\left[e^{t X_j}\right] = \left(p e^t + \left(1 - p\right)\right)^n = \sum_{k=0}^{n} \binom{n}{k} p^k \left(1 - p\right)^{n-k} e^{tk}.
   $$
   （註：講義 `3.pdf` `9-7` 此處印刷誤植為 $\left(1-p\right)^k$，正確指數為 $\left(1-p\right)^{n-k}$。）
2. 檢驗 Theorem 30.1 條件：因 $0 \le S_n \le n$，所有動差滿足 $E\left[\left|S_n^k\right|\right] \le n^k < \infty$，且對**任意實數** $t \in \mathbb{R}$：
   $$
   \left|\sum_{k=0}^{\infty} \frac{t^k}{k!} E\left[S_n^k\right]\right|
   \le \sum_{k=0}^{\infty} \frac{\left|t\right|^k}{k!} E\left[\left|S_n\right|^k\right]
   \le \sum_{k=0}^{\infty} \frac{\left|tn\right|^k}{k!} = e^{\left|tn\right|} < \infty,
   $$
   故收斂半徑為無窮大（當然 $> 0$）。由 Theorem 30.1，$S_n$ 的分布被唯一決定為二項分布 $\Pr\left[S_n = k\right] = \binom{n}{k} p^k \left(1 - p\right)^{n-k}$。$\blacksquare$

---

## 4. 累積量生成函數（CGF）與可加性

[▶ 25:26](https://youtu.be/PJgMha2D30c?t=1526)（`3.pdf` `9-8`–`9-10`）

#### 定義：累積量生成函數（Cumulant Generating Function, CGF）（`9-8`）

$$
C\left(t\right) = \ln M\left(t\right)
$$

（講義以 $\log$ 表自然對數 $\ln$），其中 $M\left(t\right)$ 為 MGF（在 $M(t)$ 有限且為正處有定義）。

利用 $\ln\left(x + 1\right) = \sum_{v=1}^{\infty} \frac{\left(-1\right)^{v+1}}{v} x^v$，在 $M\left(t\right) = \sum_{k=0}^{\infty} \frac{t^k}{k!} E\left[X^k\right]$ 成立處（且 $\left|M(t) - 1\right| < 1$）：

$$
C\left(t\right) = \ln\left[\left(M\left(t\right) - 1\right) + 1\right]
= \sum_{v=1}^{\infty} \frac{\left(-1\right)^{v+1}}{v} \left(\sum_{k=1}^{\infty} \frac{t^k}{k!} E\left[X^k\right]\right)^v
\equiv \sum_{i=1}^{\infty} \frac{c_i}{i!} t^i,
$$

係數 $\left\{c_i\right\}_{i=1}^{\infty}$ 稱為 $X$ 的**累積量（cumulants）**，滿足 $c_i = C^{\left(i\right)}\left(0\right)$。

#### 前四階累積量與動差的關係（`9-9`）

比較兩邊冪級數係數得：
- $C^{\left(1\right)}\left(0\right) = c_1 = E\left[X\right]$（期望值）
- $C^{\left(2\right)}\left(0\right) = c_2 = E\left[X^2\right] - E^2\left[X\right] = \operatorname{Var}\left[X\right]$（變異數／AC 能量）
- $C^{\left(3\right)}\left(0\right) = c_3 = E\left[X^3\right] - 3 E\left[X\right] E\left[X^2\right] + 2 E^3\left[X\right]$（老師於 [▶ 28:15](https://youtu.be/PJgMha2D30c?t=1695) 指出講義 `9-9` 漏印一個 `E`，原寫作 `3E[X][X^2]`，應補為 `3E[X]E[X^2]`）
- $C^{\left(4\right)}\left(0\right) = c_4 = E\left[X^4\right] - 4 E\left[X\right] E\left[X^3\right] - 3 E^2\left[X^2\right] + 12 E^2\left[X\right] E\left[X^2\right] - 6 E^4\left[X\right]$

特別地，當 **$E\left[X\right] = 0$（零均值）** 時，公式大幅簡化（後面推導 Chernoff 下界會直接用到 $c_4$ 這一條！）：
- $c_1 = 0$
- $c_2 = E\left[X^2\right] = \operatorname{Var}\left[X\right]$
- $c_3 = E\left[X^3\right]$
- $c_4 = E\left[X^4\right] - 3 E^2\left[X^2\right] \iff E\left[X^4\right] = c_4 + 3 E^2\left[X^2\right]$

#### CGF 的兩大核心性質（老師自行整理補充，`9-10`）

1. **Property 1（獨立和的可加性——「累積量」的真正意義）**：
   若 $X_1, X_2, \dots, X_n$ 彼此獨立，$S_n = \sum_{j=1}^{n} X_j$，則因取對數把 MGF 的相乘變相加：
   $$
   C_{S_n}\left(t\right) = \ln\left(\prod_{j=1}^{n} M_{X_j}\left(t\right)\right) = C_{X_1}\left(t\right) + C_{X_2}\left(t\right) + \cdots + C_{X_n}\left(t\right).
   $$
   兩邊同取第 $k$ 階微分並代 $t = 0$，立即得知**對任意階數 $k$，獨立隨機變數之和的第 $k$ 階累積量等於個別第 $k$ 階累積量之和**！
   - 【口頭】這解釋了為何均值（$c_1$）與變異數（$c_2$）對獨立和可直接相加，而四階動差 $E[X^4]$ **不能**直接相加——必須轉換成四階累積量 $c_4 = E[X^4] - 3E^2[X^2]$（在零均值下）才具可加性！
2. **Property 2（平移造成線性項變化）**：對任意常數 $x \in \mathbb{R}$，
   $$
   C_{X - x}\left(t\right) = \ln E\left[e^{t\left(X - x\right)}\right] = \ln\left(e^{-tx} E\left[e^{tX}\right]\right) = C_X\left(t\right) - tx.
   $$

---

## 5. 大偏差上界與大偏差速率函數

[▶ 36:09](https://youtu.be/PJgMha2D30c?t=2169)（`3.pdf` `9-11`–`9-16`）

### 5.1 大偏差 vs. 小偏差與平移歸約至 $\Pr\left[\bar{Y} \ge 0\right]$

【口頭】**大偏差（Large Deviations）vs. 小偏差（Small Deviations）** [▶ 36:09](https://youtu.be/PJgMha2D30c?t=2169)：後面會看到，對 i.i.d. 序列，樣本平均偏差機率的精細漸近行為形如 $\frac{C}{\sqrt{n}} e^{-n \alpha}$（例如 $\frac{C}{\sqrt{n}} \rho^n$）。其中主導衰減速度的**指數部分** $e^{-n\alpha}$ 屬於**大偏差**研究範疇；而前面的多項式修正因子（如 $1/\sqrt{n}$）在對數尺度下影響微小，屬於**小偏差**範疇。

回到目標偏差機率，將雙側絕對值拆成兩個互斥事件之和（`9-11`）：

$$
\Pr\left[\left|\frac{1}{n}\left(X_1 + \cdots + X_n\right) - m\right| \ge \varepsilon\right]
= \Pr\left[\frac{1}{n}\left(X_1 + \cdots + X_n\right) - m \ge \varepsilon\right]
+ \Pr\left[\frac{1}{n}\left(X_1 + \cdots + X_n\right) - m \le -\varepsilon\right].
$$

第一項令 $Y = \frac{1}{n}\sum_{i=1}^n X_i$、$y = m + \varepsilon$，第二項令 $Y = -\frac{1}{n}\sum_{i=1}^n X_i$、$y = \varepsilon - m$，兩者都化約為統一形式：**求 $\Pr\left[Y \ge y\right]$ 的動差／累積量上界**。

**解決 $Y$ 可能取負值的關鍵一步（指數型 Markov 不等式，`9-12`）**：
標準 Markov 不等式 $\Pr\left[Y \ge y\right] \le E\left[Y\right]/y$ 要求 $Y \ge 0$，但這裡 $Y$ 可能為負。解法是對任意**正數** $t > 0$（以及 $t = 0$ 平凡成立），利用嚴格遞增且恆正的指數函數 $e^{tY} > 0$：

$$
\Pr\left[Y \ge y\right]
= \Pr\left[e^{tY} \ge e^{ty}\right]
\le \frac{E\left[e^{tY}\right]}{e^{ty}}
= \frac{M_Y\left(t\right)}{e^{ty}}
= \exp\left\{-\left[ty - C_Y\left(t\right)\right]\right\}
= \exp\left\{C_{Y - y}\left(t\right)\right\}, \qquad \forall\, t \ge 0.
$$

（若用 Markov 不等式第 $k$ 次方，得 $\frac{E[(e^{t'Y})^k]}{(e^{t'y})^k}$，令 $t = k t' > 0$ 完全回到同一個式子！）

對所有 $t \ge 0$ 取最緊上界，即取指數的下確界 $\inf_{t \ge 0} C_{Y - y}\left(t\right)$。同時定義**大偏差速率函數（large deviation rate function）**：

$$
I_Y\left(y\right) \equiv \sup_{t \in \mathbb{R}} \left[ty - C_Y\left(t\right)\right] = -\inf_{t \in \mathbb{R}} C_{Y - y}\left(t\right).
$$

**進一步平移歸約（`9-13`）**：令 $\bar{Y} = Y - y$，則 $\left[Y \ge y\right] = \left[\bar{Y} \ge 0\right]$，且

$$
\Pr\left[\bar{Y} \ge 0\right] \le \exp\left\{C_{\bar{Y}}\left(t\right)\right\} = M_{\bar{Y}}\left(t\right), \qquad \forall\, t \ge 0.
$$

- **何時此上界有意義（non-trivial）？** 若 $M_{\bar{Y}}(t) \ge 1$（即 $ty - C_Y(t) \le 0$），因機率本來就 $\le 1$，該上界毫無用處（trivial）。欲使上界嚴格小於 $1$，條件正是 **$E\left[\bar{Y}\right] < 0$**（直覺上代表 $0$ 落在平均的右側尾部，所估的正是通訊上關心的罕見錯誤事件）。以下省略橫槓，直接針對滿足 $-\infty < E\left[Y\right] < 0$ 的隨機變數 $Y$ 研究 $\Pr\left[Y \ge 0\right] \le M_Y\left(t\right)$。

---

### 5.2 $-\infty < E\left[Y\right] < 0$ 下 $M_Y\left(t\right)$ 的嚴格凸性與極小值分析

[▶ 54:03](https://youtu.be/PJgMha2D30c?t=3243)（`3.pdf` `9-14`–`9-16`）

首先驗證 $M_Y\left(t\right)$ 的幾何形狀（記 $M_Y\left(0\right) = 1$）：

1. **原點斜率為負**：$M_Y'\left(0\right) = E\left[Y\right] < 0$，表示曲線經過 $\left(0, 1\right)$ 時正在往右下方下降，故必然存在 $t > 0$ 使 $M_Y\left(t\right) < 1$（而在 $t < 0$ 處必 $> 1$，因此 $\inf_{t \ge 0} M_Y\left(t\right) = \inf_{t \in \mathbb{R}} M_Y\left(t\right)$！）。
2. **嚴格凸性（strict convexity）的補齊證明**（`9-14` 頂部 Claim）：
   由 $E\left[Y\right] < 0$ 知 $E\left[Y^2\right] \ge E^2\left[Y\right] > 0$。不僅 $M_Y''\left(0\right) > 0$，事實上**對所有 $t \in \mathbb{R}$ 都有 $M_Y''\left(t\right) > 0$**：
   - *反證法*：假設存在某點 $s$ 使 $M_Y''\left(s\right) = E\left[Y^2 e^{sY}\right] = 0$。因 $Y^2 e^{sY} \ge 0$ 以機率 $1$ 成立且期望值為 $0$，必有 $\Pr\left[Y^2 e^{sY} = 0\right] = 1$；又因 $e^{sY} > 0$ 恆正，故 $\Pr\left[Y = 0\right] = 1$，與 $E\left[Y^2\right] > 0$ 矛盾！
   - 因此 $M_Y\left(t\right)$ 處處嚴格凸，其極小值點若有限則必**唯一且嚴格為正**：記為 $t = \tau > 0$，最小值 $\rho = M_Y\left(\tau\right) < 1$（**Observation 1**）。

3. **何時極小值點會跑到無窮大（$\tau = \infty$）？（Observation 2，`9-14`–`9-15`）**：
   若 $\Pr\left[Y > 0\right] = 0$（$Y$ 沒有任何正值質量），則對所有 $y \le 0$ 當 $t \to \infty$ 時 $e^{ty}$ 無法拉高，$M_Y\left(t\right)$ 單調遞減至水平漸近線，$\tau = \infty$。
   - **例子**：$\Pr\left[Y = -1\right] = \Pr\left[Y = 0\right] = 1/2$，則 $M_Y\left(t\right) = \frac{1}{2}\left(e^{-t} + 1\right)$，$\tau = \infty$，$\rho = \frac{1}{2} = \Pr\left[Y = 0\right]$。
   - **Billingsley 條件 $\Pr\left[Y > 0\right] > 0$ 與工程條件 $\tau < \infty$ 的對應**：只要 $\Pr\left[Y > 0\right] > 0$，則 $t \to \infty$ 時 $M_Y\left(t\right) \to \infty$，從而必然保證 $\tau < \infty$。反之 $\tau = \infty$ 只發生於 $\Pr\left[Y > 0\right] = 0$ 的平凡情形（此時 $\Pr\left[Y \ge 0\right] = \Pr\left[Y = 0\right]$，無須動用大偏差估計）。

4. **為何必須假設 $E\left[Y\right] > -\infty$，且它保證 $\rho > 0$？（`9-15`）**：
   - 在 $\tau < \infty$ 且 $-\infty < E\left[Y\right] < 0$ 下，必有 **$\rho = M_Y\left(\tau\right) > 0$**：若 $M_Y\left(\tau\right) = E\left[e^{\tau Y}\right] = 0$，因 $e^{\tau Y} \ge 0$，必有 $\Pr\left[e^{\tau Y} = 0\right] = 1 \implies \Pr\left[Y = -\infty\right] = 1$，與 $E\left[Y\right] > -\infty$ 矛盾。
   - **反例（$E\left[Y\right] = -\infty$，`9-15`）**：設 $\Pr\left[Y = -n\right] = \frac{3}{\pi^2 n^2}$（$n \ge 1$，因 $\sum_{n=1}^\infty n^{-2} = \pi^2/6$，故負半部總機率為 $1/2$），且 $\Pr\left[Y = 0\right] = \Pr\left[Y = 1\right] = 1/4$。此時 $E\left[Y\right] = -\infty$，而
     $$
     M_Y\left(t\right) = \frac{3}{\pi^2} \sum_{k=1}^{\infty} \frac{e^{-kt}}{k^2} + \frac{1 + e^t}{4} =
     \begin{cases}
     \infty, & t < 0, \\
     1, & t = 0, \\
     M_Y\left(t\right) < \infty, & t > 0.
     \end{cases}
     $$
     在 $t=0$ 左側全部發散，無正收斂半徑，各階動差無法靠微分 $M_Y(t)$ 取得。

總結（`9-16`）：在 $-\infty < E\left[Y\right] < 0$、$\tau < \infty$（且所有動差可由 MGF 微分取得）條件下，我們有了極簡上界

$$
\Pr\left[Y \ge 0\right] \le \inf_{t \in \mathbb{R}} M_Y\left(t\right) = M_Y\left(\tau\right).
$$

接下來要證明：**這個上界在指數意義上是緊緻的（exponentially tight）**——方法是構造一個與之緊靠的下界，核心武器就是**扭曲分布（twisted distribution）**。

---

## 6. 扭曲分布（Twisted Distribution）與重要性取樣

[▶ 1:06:24](https://youtu.be/PJgMha2D30c?t=3984)（`3.pdf` `9-17`–`9-22`）

### 6.1 指數扭曲定義、可逆機率放大與三因子分解

#### 定義：扭曲分布（Twisted Distribution，`9-17`）

給定實數扭曲參數 $t$（使 $M_Y\left(t\right) < \infty$），$P_Y\left(y\right)$ 經指數權重 $e^{ty}$ 加權並正規化後所得的新機率分布稱為**扭曲分布**：

$$
dP_{Y^{\left(t\right)}}\left(y\right) = \frac{e^{ty}\, dP_Y\left(y\right)}{\int_{\mathcal{Y}} e^{ty'}\, dP_Y\left(y'\right)} = \frac{e^{ty}\, dP_Y\left(y\right)}{M_Y\left(t\right)}.
$$

對離散隨機變數可寫為 $\Pr\left[Y^{\left(t\right)} = y\right] = \frac{e^{ty} \Pr\left[Y = y\right]}{M_Y\left(t\right)}$，其中 $Y^{\left(t\right)}$ 記為服從此扭曲分布的隨機變數（上標括號 $\left(t\right)$ 不是次方，而是扭曲參數）。

#### 為什麼要扭曲分布？——可逆機率放大與重要性取樣（`9-18`）

將定義式移項 $dP_Y\left(y\right) = M_Y\left(t\right) e^{-ty}\, dP_{Y^{\left(t\right)}}\left(y\right)$，直接積分得**恆等式**：

$$
\Pr\left[Y \ge 0\right]
= \int_{0}^{\infty} dP_Y\left(y\right)
= M_Y\left(t\right) \int_{0}^{\infty} e^{-ty}\, dP_{Y^{\left(t\right)}}\left(y\right).
$$

【口頭】**工程直覺（顯微鏡比喻與重要性取樣 Importance Sampling）** [▶ 1:10:36](https://youtu.be/PJgMha2D30c?t=4236)：
- 舉 1970 年代估計卷積碼（convolutional code）錯誤率的例子：真實錯誤率可能是 $10^{-20}$ 甚至 $10^{-30}$，直接跑 Monte Carlo 模擬需要 $10^{22}$ 次以上，窮盡一生也算不完。
- 透過上述恆等式，若挑出極小的 $M_Y\left(\tau\right)$（例如 $10^{-15}$），則右側積分 $\int_{0}^{\infty} e^{-\tau y}\, dP_{Y^{(\tau)}}(y)$ 就被放大成 $10^{-5}$（量測 $0.32113$ 比量測 $0.0\dots 032113$ 容易得多！）。
- 這就像用**顯微鏡**看微小的細胞——放大倍率 $1/M_Y(\tau)$ 必須精確已知（**可逆 reversible**），才能把模擬扭曲系統得到的機率乘回 $M_Y(\tau)$ 還原真實機率。特別地，**高斯分布經指數扭曲後仍是高斯分布（僅期望值平移）**，因此通訊系統模擬極低錯誤率時，只需改注入平移後的高斯雜訊（重要性取樣），跑 $10^5$ 次模擬就能精準估出 $10^{-22}$ 等級的錯誤率 [▶ 1:20:28](https://youtu.be/PJgMha2D30c?t=4828)。
- **哪個 $t$ 放大倍率最大？** 恰好是使 $M_Y\left(t\right)$ 最小的 $t = \tau$！

---

### 6.2 扭曲後的動差性質與 Jensen＋Lyapunov 下界

[▶ 1:14:43](https://youtu.be/PJgMha2D30c?t=4483)（`3.pdf` `9-19`–`9-22`）

#### 扭曲隨機變數 $Y^{\left(t\right)}$ 的 MGF 與各階動差（`9-19`）

以 $s$ 為新變數計算 $Y^{\left(t\right)}$ 的 MGF：

$$
M_{Y^{\left(t\right)}}\left(s\right)
= E\left[e^{s Y^{\left(t\right)}}\right]
= \int_{\mathcal{Y}} e^{sy} \frac{e^{ty}}{M_Y\left(t\right)}\, dP_Y\left(y\right)
= \frac{M_Y\left(s + t\right)}{M_Y\left(t\right)}.
$$

幾何上只是把原本的 $M_Y$ 曲線**往左平移 $t$ 並除以 $M_Y(t)$ 正規化**！取第 $k$ 階微分代 $s = 0$ 得各階動差：

$$
E\left[\left(Y^{\left(t\right)}\right)^k\right]
= \left.\frac{d^k M_{Y^{\left(t\right)}}\left(s\right)}{ds^k}\right|_{s=0}
= \frac{M_Y^{\left(k\right)}\left(t\right)}{M_Y\left(t\right)}.
$$

代入最優參數 $t = \tau$（因 $\tau$ 為極小值點，滿足 $M_Y'\left(\tau\right) = 0$）：

$$
E\left[Y^{\left(\tau\right)}\right] = \frac{M_Y'\left(\tau\right)}{M_Y\left(\tau\right)} = 0!
$$

**核心洞見**：最優扭曲參數 $\tau$ 恰好把原本為負的期望值**平移到我們關心的門檻邊界 $0$ 上**，使 $\left[Y^{(\tau)} \ge 0\right]$ 不再是罕見尾部事件（機率大約在 $1/2$ 級別），從而達到最大放大效果。

#### 上界與三因子精確分解（`9-20`–`9-21`）

因 $\tau > 0$，在 $y \ge 0$ 上恆有 $e^{-\tau y} \le 1$，立即重新得到上界：

$$
\Pr\left[Y \ge 0\right]
= M_Y\left(\tau\right) \int_{0}^{\infty} e^{-\tau y}\, dP_{Y^{\left(\tau\right)}}\left(y\right)
\le M_Y\left(\tau\right) \int_{0}^{\infty} dP_{Y^{\left(\tau\right)}}\left(y\right)
= M_Y\left(\tau\right) \Pr\left[Y^{\left(\tau\right)} \ge 0\right]
\le M_Y\left(\tau\right).
$$

（註：由上式知 $\Pr\left[Y^{(\tau)} \ge 0\right] \ge \frac{\Pr[Y \ge 0]}{M_Y(\tau)} > 0$，因為若 $\Pr[Y \ge 0] = 0$ 則早已知機率為 $0$ 且 $\tau = \infty$；故以下作分母正規化完全合法，`9-21`。）

為了求**下界**，定義只保留 $Y^{\left(\tau\right)}$ 非負支撐 $\left\{y \in \mathbb{R} : y \ge 0\right\}$ 並正規化後的新隨機變數 $W$：

$$
dP_W\left(y\right) = \frac{dP_{Y^{\left(\tau\right)}}\left(y\right)}{\Pr\left[Y^{\left(\tau\right)} \ge 0\right]}, \qquad y \ge 0.
$$

（例如老師於 [▶ 1:23:03](https://youtu.be/PJgMha2D30c?t=4983) 舉例：若 $Y^{(\tau)}$ 取 $-1, 0, 1$ 機率各為 $1/2, 1/4, 1/4$，則條件到非負區間正規化後，$W$ 取 $0, 1$ 機率各為 $1/2, 1/2$。）

於是 $\Pr\left[Y \ge 0\right]$ 精確拆解為**三項乘積**（全程等號）：

$$
\begin{aligned}
\Pr\left[Y \ge 0\right]
&= M_Y\left(\tau\right) \int_{0}^{\infty} e^{-\tau y}\, dP_{Y^{\left(\tau\right)}}\left(y\right) \\
&= M_Y\left(\tau\right) \cdot \Pr\left[Y^{\left(\tau\right)} \ge 0\right] \int_{0}^{\infty} e^{-\tau y} \frac{dP_{Y^{\left(\tau\right)}}\left(y\right)}{\Pr\left[Y^{\left(\tau\right)} \ge 0\right]} \\
&= M_Y\left(\tau\right) \cdot \Pr\left[Y^{\left(\tau\right)} \ge 0\right] \cdot E\left[e^{-\tau W}\right].
\end{aligned}
$$

#### 套用 Jensen 不等式與 Lyapunov 不等式（`9-21`–`9-22`）

1. **Jensen 不等式**：對凸函數 $\phi\left(x\right) = e^{-\tau x}$，有 $\phi\left(E\left[W\right]\right) \le E\left[\phi\left(W\right)\right]$，故
   $$
   E\left[e^{-\tau W}\right] \ge e^{-\tau E\left[W\right]}
   \implies
   \Pr\left[Y \ge 0\right] \ge M_Y\left(\tau\right) \cdot \Pr\left[Y^{\left(\tau\right)} \ge 0\right] e^{-\tau E\left[W\right]}.
   $$
2. **用 $Y^{\left(\tau\right)}$ 的二階動差控制 $E\left[W\right]$**（因指數為負，給 $E[W]$ 找上界即給下界）：
   $$
   \begin{aligned}
   E\left[W\right]
   &= \int_{0}^{\infty} w\, dP_W\left(w\right)
   = \frac{1}{\Pr\left[Y^{\left(\tau\right)} \ge 0\right]} \int_{0}^{\infty} y\, dP_{Y^{\left(\tau\right)}}\left(y\right) \\
   &\le \frac{1}{\Pr\left[Y^{\left(\tau\right)} \ge 0\right]} \int_{-\infty}^{\infty} \left|y\right|\, dP_{Y^{\left(\tau\right)}}\left(y\right)
   = \frac{E\left[\left|Y^{\left(\tau\right)}\right|\right]}{\Pr\left[Y^{\left(\tau\right)} \ge 0\right]} \\
   &\le \frac{E^{1/2}\left[\left(Y^{\left(\tau\right)}\right)^2\right]}{\Pr\left[Y^{\left(\tau\right)} \ge 0\right]} && \text{（Lyapunov 不等式，} \alpha = 1 \le \beta = 2\text{）}.
   \end{aligned}
   $$

代回得（在 $-\infty < E\left[Y\right] < 0$ 與 $\tau < \infty$ 下）：

$$
M_Y\left(\tau\right)
\ge \Pr\left[Y \ge 0\right]
\ge M_Y\left(\tau\right) \cdot \Pr\left[Y^{\left(\tau\right)} \ge 0\right]
\exp\left\{-\frac{\tau}{\Pr\left[Y^{\left(\tau\right)} \ge 0\right]} E^{1/2}\left[\left(Y^{\left(\tau\right)}\right)^2\right]\right\}.
$$

現在下界中唯一還沒化成純動差的只剩 $\Pr\left[Y^{\left(\tau\right)} \ge 0\right]$——這正是接下來 Theorem 9.2 要解決的最後一塊拼圖！

---

## 7. 零均值下界定理（Theorem 9.2）與純動差／累積量下界

[▶ 1:33:21](https://youtu.be/PJgMha2D30c?t=5601)（`3.pdf` `9-23`–`9-26`）

【口頭】機率論裡絕大多數不等式都是用動差給機率找**上界**，極少見用動差給機率找**下界**；Theorem 9.2 就是難得一見的機率下界定理。

#### Theorem 9.2（零均值隨機變數的非負機率下界）

若隨機變數 $U$ 滿足 $E\left[U\right] = 0$ 且 $E\left[U^2\right] > 0$（並假設 $E\left[U^4\right] < \infty$），則

$$
\Pr\left[U \ge 0\right] \ge \frac{E^2\left[U^2\right]}{4 E\left[U^4\right]}.
$$

**所需不等式工具（`9-23`）**：
- **Cauchy-Schwarz 不等式**：$E\left[\left|XY\right|\right] \le E^{1/2}\left[X^2\right] E^{1/2}\left[Y^2\right]$（通訊中證明 matched filter 常用）。
- **Hölder 不等式**：對 $p > 1, q > 1$ 且 $\frac{1}{p} + \frac{1}{q} = 1$，$E\left[\left|XY\right|\right] \le E^{1/p}\left[\left|X\right|^p\right] E^{1/q}\left[\left|Y\right|^q\right]$（$p=q=2$ 即退化為 Schwarz；【口頭】$p \to \infty, q \to 1$ 時 $E^{1/p}[|X|^p]$ 趨近於 $|X|$ 支撐集的本質上界 essential supremum）。

**完整證明**（`3.pdf` `9-23`–`9-25`）：

1. **正負部拆解與指示函數（核心關鍵步）**：
   令
   $$
   U^+ = U \cdot I_{\left[U \ge 0\right]}, \qquad U^- = -U \cdot I_{\left[U < 0\right]},
   $$
   其中 $I_{\left[\cdot\right]}$ 為 0-1 指示隨機變數（indicator random variable）。則 $U^+, U^- \ge 0$、$U = U^+ - U^-$、兩者乘積恆為零（$U^+ U^- = 0$），且因 0-1 隨機變數所有次方皆相等：
   $$
   E\left[I_{\left[U \ge 0\right]}^r\right] = E\left[I_{\left[U \ge 0\right]}\right] = \Pr\left[U \ge 0\right], \qquad \forall\, r > 0.
   $$
2. **估計 $E\left[\left(U^+\right)^2\right]$（Schwarz 不等式）**：
   $$
   E\left[\left(U^+\right)^2\right]
   = E\left[U^2 \cdot I_{\left[U \ge 0\right]}\right]
   \le E^{1/2}\left[U^4\right] E^{1/2}\left[I_{\left[U \ge 0\right]}^2\right]
   = E^{1/2}\left[U^4\right] E^{1/2}\left[I_{\left[U \ge 0\right]}\right].
   $$
3. **估計 $E\left[\left(U^-\right)^2\right]$（兩次 Hölder 不等式）**：
   先將 $\left(U^-\right)^2 = \left(U^-\right)^{2/3} \left(U^-\right)^{4/3}$，對 $p = \frac{3}{2}, q = 3$（$\frac{2}{3} + \frac{1}{3} = 1$）套用 Hölder 不等式，再利用 $U^- \le \left|U\right|$：
   $$
   \begin{aligned}
   E\left[\left(U^-\right)^2\right]
   &= E\left[\left(U^-\right)^{2/3} \left(U^-\right)^{4/3}\right] \\
   &\le E^{2/3}\left[\left(\left(U^-\right)^{2/3}\right)^{3/2}\right] E^{1/3}\left[\left(\left(U^-\right)^{4/3}\right)^3\right] \\
   &= E^{2/3}\left[U^-\right] E^{1/3}\left[\left(U^-\right)^4\right]
   \le E^{2/3}\left[U^-\right] E^{1/3}\left[U^4\right].
   \end{aligned}
   $$
   再利用零均值條件 $E\left[U\right] = 0 \implies E\left[U^-\right] = E\left[U^+\right]$，對 $p = 4, q = \frac{4}{3}$（$\frac{1}{4} + \frac{3}{4} = 1$）套用 Hölder 不等式：
   $$
   E\left[U^-\right] = E\left[U^+\right] = E\left[\left|U \cdot I_{\left[U \ge 0\right]}\right|\right]
   \le E^{1/4}\left[U^4\right] E^{3/4}\left[I_{\left[U \ge 0\right]}^{4/3}\right]
   = E^{1/4}\left[U^4\right] E^{3/4}\left[I_{\left[U \ge 0\right]}\right].
   $$
4. **合併 $E\left[U^2\right] = E\left[\left(U^+\right)^2\right] + E\left[\left(U^-\right)^2\right]$**（因 $U^+ U^- = 0$）：
   $$
   \begin{aligned}
   E\left[U^2\right]
   &= E\left[\left(U^+\right)^2\right] + E\left[\left(U^-\right)^2\right] \\
   &\le E^{1/2}\left[U^4\right] E^{1/2}\left[I_{\left[U \ge 0\right]}\right]
      + \left(E^{1/4}\left[U^4\right] E^{3/4}\left[I_{\left[U \ge 0\right]}\right]\right)^{2/3} E^{1/3}\left[U^4\right] \\
   &= E^{1/2}\left[U^4\right] E^{1/2}\left[I_{\left[U \ge 0\right]}\right]
      + E^{1/6 + 1/3}\left[U^4\right] E^{1/2}\left[I_{\left[U \ge 0\right]}\right] \\
   &= 2 E^{1/2}\left[U^4\right] \left(\Pr\left[U \ge 0\right]\right)^{1/2}.
   \end{aligned}
   $$
   兩邊平方移項即得 $\Pr\left[U \ge 0\right] \ge \frac{E^2\left[U^2\right]}{4 E\left[U^4\right]}$。$\blacksquare$

#### 代回 $\Pr\left[Y \ge 0\right]$ 並改寫為累積量形式（`9-26`）

先驗證 $U = Y^{\left(\tau\right)}$ 滿足 Theorem 9.2 條件：已知 $E\left[Y^{(\tau)}\right] = 0$，且 $E\left[\left(Y^{(\tau)}\right)^2\right] > 0$（否則 $\Pr[Y^{(\tau)} = 0] = 1$；因 $Y^{(\tau)}$ 與 $Y$ 具相同支撐集，故 $\Pr[Y = 0] = 1 \implies E[Y] = 0$，與 $E[Y] < 0$ 矛盾！）。

將 $\Pr\left[Y^{(\tau)} \ge 0\right] \ge \frac{E^2\left[\left(Y^{(\tau)}\right)^2\right]}{4 E\left[\left(Y^{(\tau)}\right)^4\right]}$ 代入上節下界（注意指數內分母變小、負指數值變小，方向一致！）：

$$
\begin{aligned}
M_Y\left(\tau\right) \ge \Pr\left[Y \ge 0\right]
&\ge M_Y\left(\tau\right) \cdot \frac{E^2\left[\left(Y^{\left(\tau\right)}\right)^2\right]}{4 E\left[\left(Y^{\left(\tau\right)}\right)^4\right]}
\exp\left\{-\frac{4\tau E\left[\left(Y^{\left(\tau\right)}\right)^4\right]}{E^{3/2}\left[\left(Y^{\left(\tau\right)}\right)^2\right]}\right\}.
\end{aligned}
$$

最後為了後面能對獨立和直接累加，利用 $C_{Y^{(\tau)}}\left(s\right) = \ln M_{Y^{(\tau)}}\left(s\right) = C_Y\left(s + \tau\right) - C_Y\left(\tau\right)$ 及第 4 節零均值累積量公式，將二階與四階動差全數換成原隨機變數 $Y$ 在 $\tau$ 處的累積量導數：

$$
\begin{aligned}
E\left[\left(Y^{\left(\tau\right)}\right)^2\right] &= C_{Y^{\left(\tau\right)}}''\left(0\right) = C_Y''\left(\tau\right), \\
E\left[\left(Y^{\left(\tau\right)}\right)^4\right] &= C_{Y^{\left(\tau\right)}}^{\left(4\right)}\left(0\right) + 3 E^2\left[\left(Y^{\left(\tau\right)}\right)^2\right] = C_Y^{\left(4\right)}\left(\tau\right) + 3 \left(C_Y''\left(\tau\right)\right)^2.
\end{aligned}
$$

---

## 8. Chernoff 定理的上下界推導與指數緊緻性

[▶ 1:50:48](https://youtu.be/PJgMha2D30c?t=6648)（`3.pdf` `9-27`–`9-37`）

現在正式將上述純累積量上下界套用到 i.i.d. 序列 $\left\{X_i\right\}_{i=1}^{n}$（均值 $E\left[X_i\right] = m$）：

$$
\Pr\left[\left|\frac{1}{n}\left(X_1 + \cdots + X_n\right) - m\right| \ge \varepsilon\right]
= \Pr\left[Y \ge 0\right] + \Pr\left[\hat{Y} \ge 0\right],
$$

其中定義兩個負均值獨立和：

$$
Y = \sum_{i=1}^{n} \left(X_i - m - \varepsilon\right), \qquad \hat{Y} = \sum_{i=1}^{n} \left(m - X_i - \varepsilon\right).
$$

### 右尾 $\Pr\left[Y \ge 0\right]$ 的上下界（`9-28`–`9-31`）

1. **驗證條件與求上界**：
   - $-\infty < E\left[Y\right] = -n\varepsilon < 0$。
   - $M_Y\left(t\right) = \left[M_{X - m - \varepsilon}\left(t\right)\right]^n$，微分得 $M_Y'\left(t\right) = n \left[M_{X - m - \varepsilon}\left(t\right)\right]^{n-1} M_{X - m - \varepsilon}'\left(t\right)$。
   - 因 $M_{X - m - \varepsilon}\left(t\right) > 0$，極小值點 $\tau$ 滿足 $M_{X - m - \varepsilon}'\left(\tau\right) = 0$，等價於 $C_{X - m - \varepsilon}'\left(\tau\right) = 0 \iff C_X'\left(\tau\right) = m + \varepsilon$。**關鍵性質：$\tau$ 與樣本數 $n$ 完全無關！**
   - 令 $\rho = M_{X - m - \varepsilon}\left(\tau\right) = \exp\left\{C_X\left(\tau\right) - \left(m + \varepsilon\right)\tau\right\} \in \left(0, 1\right)$，得**指數遞減上界**：
     $$
     \Pr\left[Y \ge 0\right] \le M_Y\left(\tau\right) = \rho^n.
     $$

2. **用累積量可加性化簡下界**：
   由 CGF 兩大性質，$C_Y\left(t\right) = n C_{X - m - \varepsilon}\left(t\right) = n\left[C_X\left(t\right) - \left(m + \varepsilon\right)t\right]$。記與 $n$ 無關的常數 $\lambda_2 = C_X''\left(\tau\right) > 0$（由 `9-26` 保證嚴格正）與 $\lambda_4 = C_X^{\left(4\right)}\left(\tau\right)$（注意：$\lambda_4$ 是四階累積量而非四階動差，故**可能為負**；講義 `9-30` 由 $E[(Y^{(\tau)})^4] \ge E^2[(Y^{(\tau)})^2]$ 寫出 $\lambda_4 \ge -2n\lambda_2^2$，又因 $\lambda_4$ 與 $n$ 無關，取 $n=1$ 即得更緊的下界 $\lambda_4 \ge -2\lambda_2^2$）：
   - $E\left[\left(Y^{\left(\tau\right)}\right)^2\right] = C_Y''\left(\tau\right) = n \lambda_2$；
   - $E\left[\left(Y^{\left(\tau\right)}\right)^4\right] = C_Y^{\left(4\right)}\left(\tau\right) + 3 \left(C_Y''\left(\tau\right)\right)^2 = n\lambda_4 + 3n^2\lambda_2^2$。

   分別代入下界的兩項因子：
   - **前置係數**：分子分母同除以 $n^2$：
     $$
     \frac{E^2\left[\left(Y^{\left(\tau\right)}\right)^2\right]}{4 E\left[\left(Y^{\left(\tau\right)}\right)^4\right]}
     = \frac{n^2 \lambda_2^2}{4\left(n\lambda_4 + 3n^2 \lambda_2^2\right)}
     = \frac{1}{12 + \frac{4\lambda_4}{\lambda_2^2 n}} \xrightarrow{n \to \infty} \frac{1}{12}.
     $$
   - **指數修正因子**：
     $$
     \frac{4\tau E\left[\left(Y^{\left(\tau\right)}\right)^4\right]}{E^{3/2}\left[\left(Y^{\left(\tau\right)}\right)^2\right]}
     = \frac{4\tau \left(n\lambda_4 + 3n^2 \lambda_2^2\right)}{n^{3/2} \lambda_2^{3/2}}
     = 4\tau \lambda_2^{1/2} \left(3 + \frac{\lambda_4}{\lambda_2^2 n}\right) \sqrt{n}.
     $$

   合併得右尾上下界（`9-31`）：
   $$
   \rho^n \ge \Pr\left[Y \ge 0\right]
   \ge \rho^n \cdot \frac{1}{12 + \frac{4\lambda_4}{\lambda_2^2 n}}
   \exp\left\{-4\tau \lambda_2^{1/2} \left(3 + \frac{\lambda_4}{\lambda_2^2 n}\right) \sqrt{n}\right\}.
   $$

### 左尾 $\Pr\left[\hat{Y} \ge 0\right]$ 與總結（`9-32`–`9-37`）

對 $\hat{Y} = \sum_{i=1}^{n} \left(m - X_i - \varepsilon\right)$ 完全如法炮製（$C_{\hat{Y}}(t) = n\left[C_X(-t) + (m - \varepsilon)t\right]$）：
- $\hat{\tau} > 0$ 為 $C_X'\left(-\hat{\tau}\right) = m - \varepsilon$ 的唯一正有限解（與 $n$ 無關）；
- $\ln \hat{\rho} = C_X\left(-\hat{\tau}\right) + \left(m - \varepsilon\right)\hat{\tau}$；
- $\hat{\lambda}_2 = C_X''\left(-\hat{\tau}\right) > 0$，$\hat{\lambda}_4 = C_X^{\left(4\right)}\left(-\hat{\tau}\right)$。

將雙尾相加，即得**大數法則收斂速率的雙側夾擠定理**（`9-36`）：

$$
\begin{aligned}
\rho^n + \hat{\rho}^n
&\ge \Pr\left[\left|\frac{1}{n}\left(X_1 + \cdots + X_n\right) - m\right| \ge \varepsilon\right] \\
&\ge \rho^n \cdot \frac{e^{-4\tau \lambda_2^{1/2} \left[3 + \lambda_4/\left(\lambda_2^2 n\right)\right]\sqrt{n}}}{12 + 4\lambda_4/\left(\lambda_2^2 n\right)}
   + \hat{\rho}^n \cdot \frac{e^{-4\hat{\tau} \hat{\lambda}_2^{1/2} \left[3 + \hat{\lambda}_4/\left(\hat{\lambda}_2^2 n\right)\right]\sqrt{n}}}{12 + 4\hat{\lambda}_4/\left(\hat{\lambda}_2^2 n\right)},
\end{aligned}
$$

其中兩個指數底數皆完全由**邊際分布 $X$ 的大偏差速率函數 $I_X\left(x\right) = \sup_{t \in \mathbb{R}}\left[tx - C_X\left(t\right)\right]$** 決定：

$$
\begin{aligned}
\rho &= \inf_{t \in \mathbb{R}} M_{X - m - \varepsilon}\left(t\right) = \inf_{t \in \mathbb{R}} e^{-t\left(m+\varepsilon\right)} M_X\left(t\right) = \exp\left\{-I_X\left(m + \varepsilon\right)\right\}, \\
\hat{\rho} &= \inf_{t \in \mathbb{R}} M_{m - X - \varepsilon}\left(t\right) = \inf_{t \in \mathbb{R}} e^{t\left(m-\varepsilon\right)} M_X\left(-t\right) \stackrel{s=-t}{=} \inf_{s \in \mathbb{R}} e^{-s\left(m-\varepsilon\right)} M_X\left(s\right) = \exp\left\{-I_X\left(m - \varepsilon\right)\right\}.
\end{aligned}
$$

**核心結論（`9-37`）**：
- 下界中的 $e^{-c\sqrt{n}}$ 是**次指數（sub-exponential）**衰減，遠慢於主導項 $\rho^n$（指數衰減）。兩邊取 $-\frac{1}{n}\ln(\cdot)$ 令 $n \to \infty$ 時，次指數與前置常數因子全數消失，上下界收斂到**完全相同的指數衰減率**！
- 因此，對 i.i.d. 序列，樣本平均偏離均值超過 $\varepsilon$ 的機率**確切以指數速度衰減到 $0$**，且指數速率完全由邊際分布的大偏差速率函數 $I_X$ 決定。
- （註：`9-31`、`9-35` 提到，利用更精細的分析可把上下界都改進到 $\frac{C}{\sqrt{n}}\rho^n$，見 Fill & Wichura, 1989；本課為求證明自足，用 Jensen 不等式導出的 $e^{-c\sqrt{n}}$ 下界雖在有限 $n$ 處偏鬆，但足以嚴格證明指數緊緻性。）

---

## 9. 兩道數值實例：大數究竟要多大？

[▶ 2:02:59](https://youtu.be/PJgMha2D30c?t=7379)（`3.pdf` `9-38`–`9-44`）

### 9.1 例一：估計零均值高斯雜訊變異數 $\sigma^2$（`9-38`–`9-40`）

【口頭】通訊量測實務中（例如衛星通訊量測雜訊功率），以獨立同分布零均值高斯雜訊 $N_1, N_2, \dots, N_n \sim \mathcal{N}\left(0, \sigma^2\right)$ 的樣本平方平均來估計 $\sigma^2$：

$$
\Pr\left[\left|\frac{N_1^2 + N_2^2 + \cdots + N_n^2}{n} - \sigma^2\right| > \varepsilon\right] \le \rho^n + \hat{\rho}^n,
$$

其中 $\rho = \exp\left\{-I_{N^2}\left(\sigma^2 + \varepsilon\right)\right\}$、$\hat{\rho} = \exp\left\{-I_{N^2}\left(\sigma^2 - \varepsilon\right)\right\}$。

1. **計算 $N^2$ 的 MGF 與 CGF**：
   $$
   M_{N^2}\left(t\right) = \int_{-\infty}^{\infty} e^{tu^2} \frac{1}{\sqrt{2\pi \sigma^2}} e^{-u^2/\left(2\sigma^2\right)}\, du =
   \begin{cases}
   \dfrac{1}{\sqrt{1 - 2\sigma^2 t}}, & \text{if } t < \dfrac{1}{2\sigma^2}, \\
   \infty, & \text{otherwise},
   \end{cases}
   $$
   $$
   C_{N^2}\left(t\right) =
   \begin{cases}
   -\dfrac{1}{2}\ln\left(1 - 2\sigma^2 t\right), & \text{if } t < \dfrac{1}{2\sigma^2}, \\
   \infty, & \text{otherwise}.
   \end{cases}
   $$
   （在 $\left|t\right| < \frac{1}{2\sigma^2}$ 收斂，具有正收斂半徑。）

2. **求大偏差速率函數 $I_{N^2}\left(x\right)$**：
   對 $x > 0$，令 $\frac{d}{dt}\left[tx + \frac{1}{2}\ln\left(1 - 2\sigma^2 t\right)\right] = x - \frac{\sigma^2}{1 - 2\sigma^2 t} = 0$，解得最優 $t^* = \frac{1}{2\sigma^2} - \frac{1}{2x} < \frac{1}{2\sigma^2}$，代回得：
   $$
   I_{N^2}\left(x\right) = \sup_{t < 1/\left(2\sigma^2\right)} \left[tx + \frac{1}{2}\ln\left(1 - 2\sigma^2 t\right)\right] =
   \begin{cases}
   \infty, & \text{if } x \le 0, \\
   \dfrac{1}{2}\left(\dfrac{x}{\sigma^2} - 1\right) - \dfrac{1}{2}\ln\left(\dfrac{x}{\sigma^2}\right), & \text{if } x > 0.
   \end{cases}
   $$

3. **代入數值（相對誤差 $1\%$：$\varepsilon = 0.01\sigma^2$，`9-39`）**：
   - $-\ln\left(\rho\right) = I_{N^2}\left(1.01\sigma^2\right) = \frac{1}{2}(0.01) - \frac{1}{2}\ln(1.01) = 2.48346 \times 10^{-5}$
   - $-\ln\left(\hat{\rho}\right) = I_{N^2}\left(0.99\sigma^2\right) = -\frac{1}{2}(0.01) - \frac{1}{2}\ln(0.99) = 2.51679 \times 10^{-5}$
   - 若要求兩側誤差機率各自 $\le 10^{-5}$（總誤差機率 $\le 2\times 10^{-5}$），安全樣本數須滿足：
     $$
     n \ge \max\left\{\frac{\ln\left(10^{-5}\right)}{\ln\left(\rho\right)},\, \frac{\ln\left(10^{-5}\right)}{\ln\left(\hat{\rho}\right)}\right\} = \max\left\{463{,}583,\, 457{,}444\right\} = 463{,}583.
     $$

   **兩點觀察**：(1) 精度要求越高（$\varepsilon$ 越小），所需樣本數越多；(2) 因 $\varepsilon$ 取相對比例 $0.01\sigma^2$，**所需樣本數 $463{,}583$ 與 $\sigma^2$ 本身完全無關**（無論雜訊是 2 瓦、3 瓦或 5 瓦皆同）。

4. **檢視 Jensen 下界的寬鬆程度（`9-40`）**：
   代入 $\tau = \frac{\varepsilon}{2\sigma^2(\sigma^2 + \varepsilon)}$、$\lambda_2 = 2(\sigma^2+\varepsilon)^2$、$\lambda_4 = 48(\sigma^2+\varepsilon)^4$（以及對應的 $\hat{\tau}, \hat{\lambda}_2, \hat{\lambda}_4$，算得 $\lambda_4/\lambda_2^2 = \hat{\lambda}_4/\hat{\lambda}_2^2 = 12$ 與 $\tau\lambda_2^{1/2} = \hat{\tau}\hat{\lambda}_2^{1/2} = \frac{\varepsilon}{\sqrt{2}\sigma^2}$），得下界
   $$
   \Pr\left[\left|\frac{1}{n}\sum_{i=1}^{n} N_i^2 - \sigma^2\right| > 0.01\sigma^2\right]
   \ge \left(\rho^n + \hat{\rho}^n\right) \frac{e^{-0.06\left(1 + 4/n\right)\sqrt{2n}}}{12\left(1 + 4/n\right)}
   = 6.64514 \times 10^{-27}\left(\rho^n + \hat{\rho}^n\right).
   $$
   （註：講義 `9-40` 寫 `n = 463853`，應為 `9-39` 之 `463583` 數字倒置筆誤。）前置因子 $10^{-27}$ 在有限 $n$ 下極為寬鬆（源於 Jensen 不等式偏鬆），但當 $n \to \infty$（例如數百萬以上）時，$\rho^n$ 會遠小於 $10^{-27}$，指數速率仍完全吻合。

---

### 9.2 例二：估計硬幣正面機率 $p$（公平 vs. 偏倚硬幣）（`9-41`–`9-44`）

擲硬幣獨立試驗 $X_1, \dots, X_n \in \{0, 1\}$（$\Pr\left[X_i = 1\right] = p$），用正面比例估計 $p$：

1. **MGF、CGF 與大偏差速率函數**（`9-41`）：
   - $M_X\left(t\right) = p e^t + 1 - p$，$C_X\left(t\right) = \ln\left(p e^t + 1 - p\right)$。
   - 求導 $\frac{d}{dt}\left[tx - \ln\left(pe^t + 1 - p\right)\right] = x - \frac{pe^t}{pe^t + 1 - p} = 0 \implies e^{t^*} = \frac{x\left(1 - p\right)}{\left(1 - x\right)p}$，得大偏差速率函數（即二元 **KL 散度** $D(x \,\|\, p)$！）：
     $$
     I_X\left(x\right) =
     \begin{cases}
     x \ln\dfrac{x}{p} + \left(1 - x\right) \ln\dfrac{1 - x}{1 - p}, & \text{if } 0 < x < 1, \\
     -\ln\left(p\right), & \text{if } x = 1, \\
     -\ln\left(1 - p\right), & \text{if } x = 0, \\
     \infty, & \text{otherwise}.
     \end{cases}
     $$

2. **比較偏倚硬幣（$p = 0.1$）與公平硬幣（$p = 0.5$）**（均取相對誤差 $\varepsilon = 0.01p$，目標 $\rho^n + \hat{\rho}^n \le 2\times 10^{-5}$，`9-41`–`9-42`）：
   - **$p = 0.1, \varepsilon = 10^{-3}$**：
     - $-\ln\left(\rho\right) = I_X\left(0.101\right) = 5.53918 \times 10^{-6}$；$-\ln\left(\hat{\rho}\right) = I_X\left(0.099\right) = 5.5721 \times 10^{-6}$。
     - 安全樣本數：$n \ge \max\left\{2.07845\times 10^6,\, 2.06617\times 10^6\right\} = 2{,}078{,}450$（超過**兩百萬次**！）。
   - **$p = 0.5, \varepsilon = 0.005$**：
     - $-\ln\left(\rho\right) = -\ln\left(\hat{\rho}\right) = 5.00008 \times 10^{-5}$。
     - 安全樣本數：$n \ge 230{,}255$（約**二十三萬次**）。

   **關鍵洞見（`9-42`）**：
   - 在同樣 $1\%$ 相對誤差要求下，確認一枚**公平硬幣（$p=0.5$）比確認一枚高度偏倚的硬幣（$p=0.1$）容易得多**（樣本數差近 10 倍）。
   - 兩道例題也讓人切身感受到：**「大數法則」裡的「大數」真的非常大**——高精度的統計估計動輒需要數十萬至數百萬筆樣本。
   - （`9-43`–`9-44` 同樣列出 $\tau, \hat{\tau}, \lambda_2, \lambda_4$ 與對應的 Jensen 下界係數 $\sim 7.52\times 10^{-27}$、$8.20\times 10^{-27}$，並可見在 $p = 0.5$ 時四階累積量 $\lambda_4 = -0.12495 < 0$，印證前面所述累積量可為負值。）

---

## 10. 一頁速查表

### 函數定義與核心性質

| 工具 | 定義／公式 | 關鍵性質與用途 |
|---|---|---|
| **動差生成函數（MGF）** | $M_X(t) = E[e^{tX}] = \int_{-\infty}^{\infty} e^{tx}\, dF(x)$（僅在有限處有定義） | 若有正收斂半徑：逐項微分 $E[X^k] = M_X^{(k)}(0)$（Lemma A29）且動差唯一決定分布（Theorem 30.1） |
| **累積量生成函數（CGF）** | $C_X(t) = \ln M_X(t) = \sum_{i=1}^{\infty} \frac{c_i}{i!} t^i$ | (1) **獨立和可加**：$C_{S_n}(t) = \sum_{j=1}^n C_{X_j}(t)$（各階累積量可累加）；(2) **平移**：$C_{X-x}(t) = C_X(t) - tx$ |
| **零均值前四階累積量** | $c_1=0,\ c_2=E[X^2],\ c_3=E[X^3],\ c_4=E[X^4]-3E^2[X^2]$ | $E[X^4] = c_4 + 3E^2[X^2]$，注意 $c_4$ 可正可負 |
| **大偏差速率函數** | $I_Y(y) = \sup_{t \in \mathbb{R}}\left[ty - C_Y(t)\right] = -\inf_{t \in \mathbb{R}} C_{Y-y}(t)$ | 決定 i.i.d. 樣本平均偏差機率的精確指數衰減率：$\rho = e^{-I_X(m+\varepsilon)}$ |
| **指數扭曲分布** | $dP_{Y^{(t)}}(y) = \frac{e^{ty}}{M_Y(t)}\, dP_Y(y)$ | $M_{Y^{(t)}}(s) = \frac{M_Y(s+t)}{M_Y(t)}$、$C_{Y^{(t)}}(s) = C_Y(s+t)-C_Y(t)$；取 $t=\tau$ 把期望值平移到邊界 $E[Y^{(\tau)}]=0$（重要性取樣核心） |

### 關鍵定理與證明核心一步

| 定理／結果 | 條件與結論 | 證明核心一步 |
|---|---|---|
| **Chernoff 上界** | $-\infty < E[Y] < 0, \tau < \infty \implies \Pr[Y \ge 0] \le \inf_t M_Y(t) = M_Y(\tau) = \rho < 1$ | $e^{tY} > 0$ 套 Markov 不等式；$E[Y^2]>0 \Rightarrow M_Y''(t) > 0\ \forall t$（嚴格凸）與 $M_Y'(0) < 0$ 保證唯一正極小點 $\tau > 0$ |
| **三因子分解＋Jensen 下界** | $\Pr[Y \ge 0] \ge M_Y(\tau)\Pr[Y^{(\tau)}\ge 0]\exp\!\left(-\frac{\tau E^{1/2}[(Y^{(\tau)})^2]}{\Pr[Y^{(\tau)}\ge 0]}\right)$ | $\Pr[Y \ge 0] = M_Y(\tau)\Pr[Y^{(\tau)}\ge 0]E[e^{-\tau W}]$，對 $e^{-\tau W}$ 套 Jensen 不等式，再用 Lyapunov 上界 $E[W]$ |
| **零均值下界（Thm 9.2）** | $E[U]=0,\ E[U^2]>0 \implies \Pr[U \ge 0] \ge \frac{E^2[U^2]}{4 E[U^4]}$ | 拆 $U = U^+ - U^-$ 與指示變數 $I_{[U\ge 0]}$：用 Schwarz 界 $E[(U^+)^2]$、兩次 Hölder（$p=\frac{3}{2},3$ 與 $p=4,\frac{4}{3}$）界 $E[(U^-)^2]$，合併得 $E[U^2] \le 2E^{1/2}[U^4]\Pr[U\ge 0]^{1/2}$ |
| **Chernoff 雙側夾擠** | $\rho^n + \hat{\rho}^n \ge \Pr[\lvert\bar{X}_n - m\rvert\ge\varepsilon] \ge \text{sub-exp}\cdot\rho^n + \text{sub-exp}\cdot\hat{\rho}^n$ | 用 $C_Y(t) = n[C_X(t)-(m+\varepsilon)t]$ 得 $\tau$ 與 $n$ 無關、前置係數 $\to \frac{1}{12}$、次指數修正為 $e^{-O(\sqrt{n})}$，證得指數緊緻 |

---

## 11. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| Chernoff 上下界 $\rho^n + \hat{\rho}^n$ 與大偏差速率函數 $I_X$ | [第 03 集](03-chernoff-theorem-and-law-of-the-iterated-logarithm.md)（`3.pdf` `9-45`–`9-78`）：直接推得強大數法則（幾何級數可加和）、Chernoff 定理（Thm 9.3）、Cramér 定理，並以動態 $\tau_n \to 0$ 的扭曲分布完整證明**重對數律（LIL）** |
| Stieltjes 積分與期望值的嚴謹測度論定義 | [第 04 集](04-random-variables-borel-sets-and-lebesgue-integral.md)–[第 06 集](06-glivenko-cantelli-expected-values-and-moment-inequalities.md)（Section 20–21）：建立可測函數、Lebesgue 積分、並補齊 Markov、Lyapunov、Jensen、Hölder 與 Cauchy-Schwarz 等不等式的嚴格證明 |
| 動差生成函數存在性限制（重尾分布發散） | [第 08 集](08-convergence-in-distribution-and-characteristic-functions.md)–[第 10 集](10-fourier-series-weyl-criterion-and-lindeberg-clt.md)（Section 26）：改用對**所有隨機變數皆恆存在**的**特徵函數（Characteristic Function）** $\phi_X(t) = E[e^{itX}]$，徹底克服 MGF 可能發散的限制 |
| Theorem 30.1 唯一決定分布 | [第 09 集](09-characteristic-functions-uniqueness-and-continuity-theorems.md)（Section 26）：特徵函數的反轉定理與唯一性定理（不需正收斂半徑條件） |

---

## 附：本集一句話總結

> **以指數型 Markov 不等式搭配累積量生成函數可得大數法則偏差機率的指數上界 $\rho^n + \hat{\rho}^n$，再藉最優指數扭曲分布把均值移至邊界 $0$ 配合零均值下界定理（Theorem 9.2），即可證得該指數衰減率由大偏差速率函數 $I_X$ 精確決定。**

---

## ⚠️ 待確認清單

1. 上課日期待補：逐字稿與講義皆未記載實際錄影日期（NYCU OCW 網頁參考進度表僅列週六日期且共 17 週，與 14 部影片非一對一對應）。

---

*筆記依據陳伯寧教授「通訊高等機率」Lec02 錄影逐字稿（whisper large-v3-turbo，2:12:06）與講義 `3.pdf`（Section 9，`9-1`–`9-44`）整理。*
