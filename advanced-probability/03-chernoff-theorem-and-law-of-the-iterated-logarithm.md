---
course: 通訊高等機率（陽明交大電機系，109學年度，陳伯寧）
episode: 3
lecture: Lec03
date: 待補
video: https://youtu.be/8t1pG53FGr0
notes: '講義 `3.pdf`（Section 9: Large Deviations and The Law of The Iterated Logarithm）`9-45` ～ `9-78`'
---

# 第 3 集 · Lec03：Chernoff 定理、Cramér 定理與重對數律完整證明 [▶ 影片](https://youtu.be/8t1pG53FGr0)

← 上一集：[02](02-large-deviations-and-chernoff-theorem.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[04](04-random-variables-borel-sets-and-lebesgue-integral.md) →

> **課程**：通訊高等機率（Advanced Probability for Communications，課號 `ECM9028`），陽明交大電機系 109 學年度 — 第 3 集
> **講者**：陳伯寧教授（Po-Ning Chen）
> **來源**：YouTube 錄影逐字稿（2:19:43，whisper large-v3-turbo）＋ 講義 `3.pdf` `9-45`–`9-78`
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【Q&A】` 學生主動提問與回答
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「Borel-Cantelli Lemma」常聽成「Borel Kyntela / Barrell Canada / Beryl Cantilemma / Barricanilema」，「Chernoff's Theorem」聽成「churnal theory」，「Cramér's Theorem」聽成「Cramer / Kramer Theory」，「Law of the Iterated Logarithm」聽成「Law of Legitative / Arbiterial / Iterative Logarism」，「Khinchin」聽成「Chinchin / Kim Chin」，「Kolmogorov」聽成「Komagrov / Comagro / Karmogorov」，「Billingsley」聽成「Villainsley / Billions 里」，「Chebyshev」聽成「財幣學物／Tabysheft / 蔡比雄」，「$\tau_n$」聽成「桃 N / 拋 N / ΔN」，「$\xi$」聽成「casi / 克系 / 課系 / cos」，「$\zeta_n$」聽成「ZetaN / kxk」，「floor function」聽成「flower function」，「High/Low Gain Mode」聽成「High/Low Game Mode」，「i.i.d.」聽成「RID / ID」。以下正文一律依講義還原為正確術語，不再逐處標註。

> 這一集完整收尾 **Section 9**（`3.pdf` `9-45`–`9-78`）：先用上集的大偏差指數上界回頭輕鬆證得**強大數法則**，整理出 **Chernoff 定理（Theorem 9.3）**與 **Cramér 定理**，並證明「**先加總再扭曲**」與「**先個別扭曲再加總**」完全同分布；接著進入本集重頭戲——**重對數律（Law of the Iterated Logarithm, LIL，Theorem 9.5）**：說明為何將零均值 i.i.d. 總和除以 $\sigma\sqrt{2n\ln\ln n}$ 後，無論母分布為何，樣本路徑都會以機率 $1$ 在 $\left[-1, 1\right]$ 之間反覆震盪；隨後以操作觀點拆解為兩個 Borel-Cantelli 目標，並依序完整證明兩條前置定理——**中偏差漸近定理（Theorem 9.4）**與**最大值不等式（Theorem 9.6）**——最後以指數子序列切割 $n_k = \lfloor \theta^k \rfloor$、$\lfloor \xi^k \rfloor$ 完成重對數律上下界完整證明。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 前兩週回顧與通訊精度需求的務實觀點](#1-前兩週回顧與通訊精度需求的務實觀點)
- [2. 用大偏差重證強大數法則，以及 Chernoff 與 Cramér 定理](#2-用大偏差重證強大數法則以及-chernoff-與-cramér-定理)
  - [2.1 指數衰減直接推得強大數法則（`9-45`–`9-46`）](#21-指數衰減直接推得強大數法則9-459-46)
  - [2.2 Chernoff 定理（Theorem 9.3）與 Cramér 定理（`9-47`）](#22-chernoff-定理theorem-93與-cramér-定理9-47)
- [3. 加總與扭曲的可交換性，以及三大縮放極限定理對照](#3-加總與扭曲的可交換性以及三大縮放極限定理對照)
  - [3.1 先加再扭曲 ＝ 先扭曲再加（`9-48`–`9-49`）](#31-先加再扭曲--先扭曲再加9-489-49)
  - [3.2 SLLN、LIL 與 CLT 三大縮放尺度與 $\left[-1, 1\right]$ 震盪現象（`9-50`–`9-51`）](#32-sllnlil-與-clt-三大縮放尺度與-left-1-1right-震盪現象9-509-51)
  - [3.3 $\limsup$ 的操作型定義與轉化為兩條 Borel-Cantelli 目標（`9-52`–`9-54`）](#33-limsup-的操作型定義與轉化為兩條-borel-cantelli-目標9-529-54)
- [4. 前置定理一：Theorem 9.4（中偏差漸近定理）](#4-前置定理一theorem-94中偏差漸近定理)
  - [4.1 定理敘述、與高斯尾部的關係與 $o$/$O$ 記號（`9-55`–`9-57`）](#41-定理敘述與高斯尾部的關係與-oo-記號9-559-57)
  - [4.2 完整證明：動態扭曲參數 $\tau_n \to 0$ 與 Big-$O$ 夾擠（`9-56`, `9-58`–`9-63`）](#42-完整證明動態扭曲參數-tau_n-to-0-與-big-o-夾擠9-56-9-589-63)
- [5. 前置定理二：Theorem 9.6（最大值不等式）](#5-前置定理二theorem-96最大值不等式)
- [6. 重對數律（Theorem 9.5）完整證明](#6-重對數律theorem-95完整證明)
  - [6.1 第一部分（上界）：$\Pr\left[S_n \ge \left(1 + \varepsilon\right)\sqrt{2n\ln\ln n}\ \text{i.o.}\right] = 0$（`9-68`–`9-72`）](#61-第一部分上界prlefts_n-ge-left1--varepsilonrightsqrt2nlnln-n-ioright--09-689-72)
  - [6.2 第二部分（下界）：$\Pr\left[S_n > \left(1 - \varepsilon\right)\sqrt{2n\ln\ln n}\ \text{i.o.}\right] = 1$（`9-73`–`9-78`）](#62-第二部分下界prlefts_n--left1---varepsilonrightsqrt2nlnln-n-ioright--19-739-78)
- [7. 一頁速查表](#7-一頁速查表)
- [8. 與後續集數的連結](#8-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 講義 |
|---|---|---|
| 前兩週回顧與高斯變異數估計的實務精度比較（Wi-Fi 例子） | [▶ 00:00](https://youtu.be/8t1pG53FGr0?t=0) | 回顧 `3.pdf` `9-38`–`9-44` |
| 用指數上界重證強大數法則；Chernoff 定理與 Cramér 定理 | [▶ 06:44](https://youtu.be/8t1pG53FGr0?t=404) | `3.pdf` `9-45`–`9-47` |
| 扭曲與加總的交換性；SLLN / LIL / CLT 對照與震盪直覺 | [▶ 20:38](https://youtu.be/8t1pG53FGr0?t=1238) | `3.pdf` `9-48`–`9-51` |
| $\limsup$ 操作型定義、集合 vs. 數列 $\limsup$ Q&A、拆為兩條 BC 目標 | [▶ 38:06](https://youtu.be/8t1pG53FGr0?t=2286) | `3.pdf` `9-52`–`9-54` |
| 前置定理一：Theorem 9.4（$a_n \to \infty, a_n/\sqrt{n}\to 0$）與 Big-$O$/$o$ 完整證明 | [▶ 51:55](https://youtu.be/8t1pG53FGr0?t=3115) | `3.pdf` `9-55`–`9-63` |
| 前置定理二：Theorem 9.6（最大值不等式）與首次越界互斥切割 | [▶ 1:31:29](https://youtu.be/8t1pG53FGr0?t=5489) | `3.pdf` `9-64`–`9-67` |
| Theorem 9.5（重對數律）Part 1 上界：幾何子序列 $n_k = \lfloor \theta^k \rfloor$＋First BC | [▶ 1:46:53](https://youtu.be/8t1pG53FGr0?t=6413) | `3.pdf` `9-68`–`9-72` |
| Theorem 9.5（重對數律）Part 2 下界：獨立區塊 $S_{n_k}-S_{n_{k-1}}$＋Second BC 與歷史註記 | [▶ 2:04:21](https://youtu.be/8t1pG53FGr0?t=7461) | `3.pdf` `9-73`–`9-78` |

---

## 1. 前兩週回顧與通訊精度需求的務實觀點

[▶ 00:00](https://youtu.be/8t1pG53FGr0?t=0)

【口頭】先複習前兩堂的核心概念：
1. **Borel-Cantelli 引理**：$\sum P\left(A_n\right) < \infty \implies P\left(\limsup A_n\right) = 0$（所有事件最多只發生有限次，不影響漸近統計）；反向需獨立（或兩兩獨立）且級數發散才得機率 $1$。
2. **上週數值例題的實務解讀** [▶ 03:05](https://youtu.be/8t1pG53FGr0?t=185)：上週估計零均值高斯雜訊變異數 $\sigma^2$ 算出需要 **46 萬筆**樣本，是因為我們刻意設了極高門檻（誤差 $1\%$、失敗機率 $\le 2\times 10^{-5}$）。實務通訊系統如 Wireless LAN（Wi-Fi）可能只需粗分 High Gain Mode 與 Low Gain Mode，精度放寬後所需樣本數會劇降：
   - 誤差 $\varepsilon = 0.1\sigma^2$（$10\%$）、單側失敗率 $\le 10^{-2}$：約 **$1{,}964$ 筆**樣本；
   - 誤差 $\varepsilon = 0.2\sigma^2$（$20\%$）、單側失敗率 $\le 10^{-1}$：僅需 **$261$ 筆**樣本。
   此外，離散隨機變數（例二 $p=0.1$ 需 207 萬筆）在同等相對誤差下通常比連續變數更難估計，且分布越均勻（$p=0.5$ 僅 23 萬筆）越容易確認。

---

## 2. 用大偏差重證強大數法則，以及 Chernoff 與 Cramér 定理

[▶ 06:44](https://youtu.be/8t1pG53FGr0?t=404)（`3.pdf` `9-45`–`9-47`）

### 2.1 指數衰減直接推得強大數法則（`9-45`–`9-46`）

回顧第 1 集的強大數法則判準：只要對每一個任意小的 $\varepsilon > 0$，有 $\sum_{n=1}^{\infty} \Pr\left[\left|\frac{1}{n}\sum_{i=1}^{n} X_i - m\right| \ge \varepsilon\right] < \infty$，強大數法則即成立。

#### 定理（MGF 條件下的強大數法則）

若 $\left\{X_j\right\}_{j=1}^{\infty}$ 為 i.i.d.，且 $X_i$ 的所有階動差皆存在並可由 MGF 微分取得（老師再次強調這句話常被教科書省略，但證明必用到 $M'(0) = E[X]$），則對任意 $\varepsilon > 0$，

$$
\sum_{n=1}^{\infty} \Pr\left[\left|\frac{1}{n}\left(X_1 + \cdots + X_n\right) - m\right| \ge \varepsilon\right]
\le \sum_{n=1}^{\infty} \left(\rho^n + \hat{\rho}^n\right) < \infty,
$$

故**強大數法則成立**。

**證明**（`9-45`–`9-46`）：
- 因 $E\left[X - m - \varepsilon\right] = -\varepsilon < 0$，曲線 $M_{X - m - \varepsilon}(t)$ 在原點值為 $1$、斜率為負且凸，故**必存在** $0 < \tau < \infty$ 使 $\rho \equiv M_{X - m - \varepsilon}\left(\tau\right) < 1$（注意：**$\tau$ 不需要是極小值點**，隨便一個使函數值 $< 1$ 的正數即可！）。
- 同理存在 $0 < \hat{\tau} < \infty$ 使 $\hat{\rho} \equiv M_{m - X - \varepsilon}\left(\hat{\tau}\right) < 1$。
- 對右尾與左尾分別套用指數型 Markov 不等式：
  $$
  \Pr\left[\sum_{i=1}^{n} \left(X_i - m - \varepsilon\right) \ge 0\right]
  = \Pr\left[e^{\tau \sum_{i=1}^{n} \left(X_i - m - \varepsilon\right)} \ge 1\right]
  \le \left(E\left[e^{\tau\left(X - m - \varepsilon\right)}\right]\right)^n
  = M_{X - m - \varepsilon}^n\left(\tau\right) = \rho^n,
  $$
  $$
  \Pr\left[\sum_{i=1}^{n} \left(m - X_i - \varepsilon\right) \ge 0\right]
  \le M_{m - X - \varepsilon}^n\left(\hat{\tau}\right) = \hat{\rho}^n.
  $$
- 因 $0 < \rho, \hat{\rho} < 1$，等比級數 $\sum_{n=1}^{\infty} (\rho^n + \hat{\rho}^n)$ 收斂，由第一 Borel-Cantelli 引理得強大數法則成立。$\blacksquare$

（【口頭】[▶ 07:45](https://youtu.be/8t1pG53FGr0?t=465) 實務觀測如每日 PM2.5 濃度往往不是 i.i.d.；後面第 12 集會介紹 2000 年以後基於功率頻譜密度 power spectral density 的 Ninness 強大數法則。）

---

### 2.2 Chernoff 定理（Theorem 9.3）與 Cramér 定理（`9-47`）

[▶ 12:23](https://youtu.be/8t1pG53FGr0?t=743)

結合第 2 集推導出的雙側夾擠 $\rho^n \ge \Pr\left[\sum_{i=1}^n X_i > 0\right] \ge \text{sub-exp}\cdot \rho^n$，兩邊取 $-\frac{1}{n}\ln\left(\cdot\right)$ 令 $n \to \infty$ 以取出指數衰減率（exponent），立即得到：

#### Theorem 9.3（Chernoff's Theorem）

設 $X_1, X_2, \dots$ 為 i.i.d. 隨機變數，滿足 $-\infty < E\left[X_n\right] < 0$、$\Pr\left[X_n > 0\right] > 0$（保證 $M_X(t)$ 在 $t \to \infty$ 翹起，存在有限極小值點 $\tau$ 使 $\inf_{t \in \mathbb{R}} M_X(t) = M_X(\tau)$），且所有階動差存在並可由 MGF 微分取得。則

$$
\lim_{n \to \infty} -\frac{1}{n} \ln \Pr\left[\frac{X_1 + X_2 + \cdots + X_n}{n} > 0\right]
= -\inf_{t \in \mathbb{R}} \ln M_X\left(t\right)
= -\inf_{t \in \mathbb{R}} C_X\left(t\right)
= I_X\left(0\right),
$$

其中 $I_X\left(x\right) = \sup_{t \in \mathbb{R}}\left[tx - C_X\left(t\right)\right]$ 為大偏差速率函數。

#### Theorem（Cramér's Theorem，一般門檻 $a$ 的推廣）

設 $X_1, X_2, \dots$ 為 i.i.d.，且對所有 $t \in \mathbb{R}$ 有 $M_X\left(t\right) < \infty$。則對任意實數 $a$：

$$
\inf_{x \ge a} I_X\left(x\right)
\le \liminf_{n \to \infty} -\frac{1}{n}\ln \Pr\left[\frac{X_1 + \cdots + X_n}{n} > a\right]
\le \limsup_{n \to \infty} -\frac{1}{n}\ln \Pr\left[\frac{X_1 + \cdots + X_n}{n} > a\right]
\le \inf_{x > a} I_X\left(x\right).
$$

- **何時上下界相等（極限存在）？** 下界集合 $\{x \ge a\}$ 比上界集合 $\{x > a\}$ 多了一點 $a$，故 $\inf_{x \ge a} I_X(x) \le \inf_{x > a} I_X(x)$。只要 $I_X$ 在 $a$ 處連續，兩端即相等，極限存在；唯有 $I_X$ 在 $a$ 處跳躍不連續時，上下界才可能分開。

---

## 3. 加總與扭曲的可交換性，以及三大縮放極限定理對照

[▶ 20:38](https://youtu.be/8t1pG53FGr0?t=1238)（`3.pdf` `9-48`–`9-54`）

### 3.1 先加再扭曲 ＝ 先扭曲再加（`9-48`–`9-49`）

在將大偏差推進到零均值獨立和（重對數律）之前，先釐清一個嚴謹的順序問題：**把獨立隨機變數「先加總、再對和做參數 $\tau$ 扭曲」，與「先對個別隨機變數做參數 $\tau$ 扭曲、再獨立加總」，兩者是否同分布？**

#### Claim（`9-48`–`9-49`，以 $n = 2$ 為例）

設 $X_1, X_2$ 為 i.i.d.，令 $Y = X_1 + X_2$；另取 i.i.d. 的 $Z_1, Z_2$ 服從扭曲分布 $P_{X^{(\tau)}}$，令 $W = Z_1 + Z_2$。則 $Y^{\left(\tau\right)}$ 與 $W$ 具**完全相同的分布**（一般 $n$ 項同理：$Y^{(\tau)} \stackrel{d}{=} X_1^{(\tau)} + \cdots + X_n^{(\tau)}$，且各項依然 i.i.d.）。

**證明**：對任意實數 $b$，比較兩者 cdf：
1. 先加再扭曲（由 $M_Y(\tau) = M_X^2(\tau)$）：
   $$
   \Pr\left[Y^{\left(\tau\right)} \le b\right]
   = \int_{-\infty}^{b} dP_{Y^{\left(\tau\right)}}\left(y\right)
   = \int_{-\infty}^{b} \frac{e^{\tau y}}{M_Y\left(\tau\right)}\, dP_Y\left(y\right)
   = \frac{1}{M_X^2\left(\tau\right)} \int_{-\infty}^{b} e^{\tau y}\, dP_Y\left(y\right).
   $$
2. 先扭曲再加（二維區域 $x_1 + x_2 \le b$ 積分）：
   $$
   \begin{aligned}
   \Pr\left[W \le b\right]
   &= \int_{-\infty}^{\infty} \int_{-\infty}^{b - x_1} dP_{X^{\left(\tau\right)}}\left(x_2\right)\, dP_{X^{\left(\tau\right)}}\left(x_1\right) \\
   &= \int_{-\infty}^{\infty} \int_{-\infty}^{b - x_1} \frac{e^{\tau x_2}}{M_X\left(\tau\right)}\, dP_X\left(x_2\right)\, \frac{e^{\tau x_1}}{M_X\left(\tau\right)}\, dP_X\left(x_1\right) \\
   &= \frac{1}{M_X^2\left(\tau\right)} \int_{-\infty}^{\infty} \int_{-\infty}^{b - x_1} e^{\tau\left(x_1 + x_2\right)}\, dP_X\left(x_2\right)\, dP_X\left(x_1\right).
   \end{aligned}
   $$
3. 因 $Y = X_1 + X_2$，對任何可測函數 $f\left(\cdot\right)$ 恆有 $\int_{-\infty}^{b} f\left(y\right)\, dP_Y\left(y\right) = \int_{-\infty}^{\infty} \int_{-\infty}^{b - x_1} f\left(x_1 + x_2\right)\, dP_X\left(x_2\right)\, dP_X\left(x_1\right)$，取 $f(y) = e^{\tau y}$ 即得 $\Pr\left[Y^{(\tau)} \le b\right] = \Pr\left[W \le b\right]$。$\blacksquare$

---

### 3.2 SLLN、LIL 與 CLT 三大縮放尺度與 $\left[-1, 1\right]$ 震盪現象（`9-50`–`9-51`）

[▶ 28:53](https://youtu.be/8t1pG53FGr0?t=1733)

設 $\left\{X_j\right\}_{j=1}^{\infty}$ 為 i.i.d.，**零均值**、**有限變異數 $\sigma^2$**（且所有動差可由 MGF 微分取得）。對部分和 $S_n = X_1 + X_2 + \cdots + X_n$ 採用三種不同尺度的正規化分母，會出現截然不同的普適行為（**皆與母分布 parent distribution 無關**）：

1. **除以 $n$（強大數法則，SLLN）**：
   $$
   \Pr\left[\lim_{n \to \infty} \frac{X_1 + X_2 + \cdots + X_n}{n} = 0\right] = 1.
   $$
2. **除以 $\sigma\sqrt{2n\ln\ln n}$（重對數律，Law of the Iterated Logarithm, LIL）**：
   $$
   \Pr\left[\limsup_{n \to \infty} \frac{X_1 + X_2 + \cdots + X_n}{\sigma\sqrt{2n\ln\ln n}} = 1\right] = 1.
   $$
3. **除以 $\sigma\sqrt{n}$（中央極限定理，CLT）**：
   $$
   \lim_{n \to \infty} \Pr\left[\frac{X_1 + X_2 + \cdots + X_n}{\sigma\sqrt{n}} \le y\right] = \Phi\left(y\right),
   $$
   其中 $\Phi\left(\cdot\right)$ 為標準常態分布 $\mathcal{N}\left(0, 1\right)$ 的 cdf。

【口頭】**兩點關鍵直覺**：
- **為什麼會有 $\left[-1, 1\right]$ 震盪？** [▶ 34:03](https://youtu.be/8t1pG53FGr0?t=2043) 因為 LIL 與母分布無關，將每個 $X_i$ 換成 $-Z_i$（取負號不改變零均值與變異數 $\sigma^2$），由 $\limsup\left(-a_n\right) = -\liminf\left(a_n\right)$ 立即得對稱結果：
  $$
  \Pr\left[\liminf_{n \to \infty} \frac{X_1 + \cdots + X_n}{\sigma\sqrt{2n\ln\ln n}} = -1\right] = 1.
  $$
  也就是說：原本除以 $\sigma\sqrt{n}$ 會在 $\left(-\infty, \infty\right)$ 上服從穩定的高斯分布；但只要分母**多除一個成長極其緩慢的 $\sqrt{2\ln\ln n}$**（例如 $n = 200$ 萬時 $\ln\ln n$ 也僅約 $2.7$），幾乎每一條樣本路徑都會被壓進區間 $\left[-1, 1\right]$，且無限多次逼近 $+1$、無限多次逼近 $-1$，永不收斂！若分母只除以 $\sqrt{n\ln\ln n}$，則是在 $\left[-\sqrt{2}\sigma, +\sqrt{2}\sigma\right]$ 之間震盪。
- **老師對 CLT 除以 $\sqrt{n}$ 的非正式直覺** [▶ 29:55](https://youtu.be/8t1pG53FGr0?t=1795)：在通訊中振幅單位是伏特、平方才是能量；除以 $\sqrt{n}$ 平方後剛好是除以 $n$，類似密閉空間中能量平均化後的振幅分布。

---

### 3.3 $\limsup$ 的操作型定義與轉化為兩條 Borel-Cantelli 目標（`9-52`–`9-54`）

[▶ 38:06](https://youtu.be/8t1pG53FGr0?t=2286)

比較實數數列 $\lim a_n = a$ 與 $\limsup a_n = a$ 的**操作型等價定義**：
- $\lim_{n \to \infty} a_n = a \iff \left(\forall\, \varepsilon > 0\right)\left(\exists\, N\right)\left(\forall\, n > N\right)\ a_n - a < \varepsilon$ **且** $\left(\forall\, \varepsilon > 0\right)\left(\exists\, N\right)\left(\forall\, n > N\right)\ a_n - a > -\varepsilon$（最後永遠關在 $\left(a-\varepsilon, a+\varepsilon\right)$ 內）。
- $\limsup_{n \to \infty} a_n = a \iff$
  1. $\left(\forall\, \varepsilon > 0\right)\left(\exists\, N\right)\left(\forall\, n > N\right)\ a_n - a < \varepsilon$（最後永遠**不超過** $a + \varepsilon$，確保 $a$ 是**最大**集中點）；
  2. $\left(\forall\, \varepsilon > 0\right)\left(\forall\, N\right)\left(\exists\, n > N\right)\ a_n - a > -\varepsilon$（即使掉下去，往後總還會**無限多次跳回來**大於 $a - \varepsilon$，確保 $a$ 真的是集中點）。

【Q&A】[▶ 44:15](https://youtu.be/8t1pG53FGr0?t=2655) **學生提問**：之前介紹過「集合的 $\limsup A_n$」，這裡又是「數列的 $\limsup a_n$」，為何兩者使用同一個名詞？
**老師回答**：兩者結構完全對偶——集合的 $\limsup A_n = \bigcap_{n=1}^{\infty} \bigcup_{k=n}^{\infty} A_k$（聯集對應 $\sup$、交集對應 $\inf$），數列的 $\limsup a_n = \inf_{n \ge 1} \sup_{k \ge n} a_k = \lim_{n \to \infty} \sup_{k \ge n} a_k$，都是「先看尾端最大，再壓縮取最小」，概念一致而操作對象不同。

#### 轉化為兩條 Borel-Cantelli 目標（`9-52`–`9-54`）

同樣把 $\varepsilon > 0$ 理解為可數範圍（如 $1/j$）。將上述兩條操作條件翻成集合運算（`∃` $\leftrightarrow \bigcup$，`∀` $\leftrightarrow \bigcap$），並對第一條取補集（De Morgan 定律，機率 $1 \leftrightarrow$ 補集機率 $0$），即知欲證 LIL，等價於對任意 $\varepsilon > 0$ 同時證明：

1. **上界（目標用 First Borel-Cantelli Lemma）**：
   $$
   \Pr\left[X_1 + \cdots + X_n \ge \left(1 + \varepsilon\right)\sigma\sqrt{2n\ln\ln n}\ \text{i.o.}\right] = 0,
   $$
2. **下界（目標用 Second Borel-Cantelli Lemma）**：
   $$
   \Pr\left[X_1 + \cdots + X_n > \left(1 - \varepsilon\right)\sigma\sqrt{2n\ln\ln n}\ \text{i.o.}\right] = 1.
   $$

**無失一般性假設 $\sigma^2 = 1$**（`9-54`）：只需定義標準化變數 $Z_i = X_i / \sigma$ 即可把 $\sigma$ 消掉，因此以下證明一律設 $\sigma^2 = 1$。

---

## 4. 前置定理一：Theorem 9.4（中偏差漸近定理）

[▶ 51:55](https://youtu.be/8t1pG53FGr0?t=3115)（`3.pdf` `9-55`–`9-63`）

### 4.1 定理敘述、與高斯尾部的關係與 $o$/$O$ 記號（`9-55`–`9-57`）

#### Theorem 9.4（中偏差漸近公式）

設 $S_n = X_1 + \cdots + X_n$，其中 $\left\{X_j\right\}_{j=1}^{\infty}$ 為 i.i.d.、零均值、單位變異數（且所有動差可由 MGF 微分取得）。若正常數序列 $\left\{a_n\right\}$ 滿足

$$
a_n \to \infty \qquad \text{且} \qquad \frac{a_n}{\sqrt{n}} \to 0,
$$

則存在數列 $\zeta_1, \zeta_2, \dots$ 滿足 $\zeta_n \to 0$，使得

$$
\Pr\left[S_n \ge a_n\sqrt{n}\right] = \exp\left\{-\frac{1}{2} a_n^2 \left(1 + \zeta_n\right)\right\}.
$$

- **直覺對照（`9-55`）**：若 $a_n \equiv a$ 為常數，CLT 給出 $\Pr\left[S_n \ge a\sqrt{n}\right] \to Q\left(a\right) = \frac{1}{\sqrt{2\pi}}\int_{a}^{\infty} e^{-s^2/2}\,ds = \frac{1}{\sqrt{2\pi}\,a} e^{-a^2/2}\left(1 - \frac{1}{a^2} + \frac{1\cdot 3}{a^4} - \frac{1\cdot 3\cdot 5}{a^6} + \cdots\right)$（對 $a > 0$，交替級數截斷即得上下界）。Theorem 9.4 告訴我們：即使門檻 $a_n$ 隨 $n$ 緩慢發散（比 $\sqrt{n}$ 慢，例如 $a_n = \sqrt{2\ln\ln n}$ 或 $a_n = n^{1/4}$ 對應除以 $n^{3/4}$），尾機率的指數主項仍保持高斯型態 $e^{-a_n^2/2}$！

#### 漸近記號定義（`9-57`）

設在包含 $a$ 的某開區間內對所有 $x \ne a$ 均有 $g(x) \ne 0$：
- **Little-$o$**：$f\left(x\right) = o\left(g\left(x\right)\right)$ as $x \to a \iff \lim_{x \to a} \frac{f\left(x\right)}{g\left(x\right)} = 0$（$f$ 比 $g$ 低一個數量級）。
- **Big-$O$**：$f\left(x\right) = O\left(g\left(x\right)\right)$ as $x \to a \iff \lim_{\varepsilon \to 0} \sup_{\left\{x \in \mathbb{R} :\, 0 < \left|x - a\right| < \varepsilon\right\}} \left|\frac{f\left(x\right)}{g\left(x\right)}\right| < \infty$（$f$ 與 $g$ 最多同數量級，不關心常數倍數；特別地 $O(1)$ 代表有界量）。

---

### 4.2 完整證明：動態扭曲參數 $\tau_n \to 0$ 與 Big-$O$ 夾擠（`9-56`, `9-58`–`9-63`）

- **Step 1：平移成負均值獨立和，並驗證 $\Pr\left[Y > 0\right] > 0$（`9-56`）**
  將 $a_n\sqrt{n}$ 均分給 $n$ 項（每項分到 $a_n / \sqrt{n}$）：
  $$
  Y = \sum_{j=1}^{n} \left(X_j - \frac{a_n}{\sqrt{n}}\right), \qquad \Pr\left[S_n \ge a_n\sqrt{n}\right] = \Pr\left[Y \ge 0\right].
  $$
  顯然 $-\infty < E\left[Y\right] = -a_n\sqrt{n} < 0$。為確保有限極小點 $\tau_n$ 存在，先證當 $n$ 足夠大時 $\Pr\left[Y > 0\right] > 0$：
  - 必存在 $\varepsilon > 0$ 使 $\Pr\left[X_1 > \varepsilon\right] > 0$（否則對所有 $\varepsilon > 0$ 皆為 $0 \implies \Pr\left[X_1 \le 0\right] = 1$，配合 $E[X_1] = 0$ 得 $\Pr[X_1 = 0] = 1$，與 $E[X_1^2] = 1$ 矛盾）。
  - 因 $a_n / \sqrt{n} \to 0$，對夠大的 $n$ 有 $a_n/\sqrt{n} < \varepsilon$，於是
    $$
    \Pr\left[Y > 0\right] \ge \Pr\left[\bigcap_{j=1}^{n} \left[X_j - \frac{a_n}{\sqrt{n}} > 0\right]\right] = \left(\Pr\left[X_1 > \frac{a_n}{\sqrt{n}}\right]\right)^n \ge \left(\Pr\left[X_1 > \varepsilon\right]\right)^n > 0.
    $$
  因此可直接套用第 2 集推導的 Chernoff 上下界（其中扭曲參數 $\tau_n$ 現在**依賴於 $n$**！）。

- **Step 2：求動態極小點 $\tau_n$ 與其漸近展開（`9-58`–`9-59`）**
  $M_Y\left(t\right) = \left[M_{X - a_n/\sqrt{n}}\left(t\right)\right]^n$，極小點 $\tau_n$ 滿足
  $$
  C_{X - a_n/\sqrt{n}}'\left(\tau_n\right) = 0 \iff C_X'\left(\tau_n\right) = \frac{a_n}{\sqrt{n}}.
  $$
  因 $E\left[X\right] = 0 \implies C_X'\left(0\right) = 0$，且 $E\left[X^2\right] = 1 > 0 \implies C_X(t)$ 嚴格凸、$C_X'(t)$ 嚴格遞增，故 $a_n/\sqrt{n} \to 0 \implies \tau_n \to 0$（$\tau_n > 0$ 且終將有限）。
  對 $C_X(t)$ 在 $t = 0$ 處做帶餘項 Taylor 展開（因 $C_X(0) = \ln 1 = 0$、$C_X'(0) = 0$、$C_X''(0) = \operatorname{Var}[X] = 1$）：
  $$
  C_X\left(t\right) = \frac{1}{2} t^2 + O\left(t^3\right) \quad \text{as } t \to 0 \implies C_X'\left(\tau_n\right) = \tau_n + O\left(\tau_n^2\right) = \frac{a_n}{\sqrt{n}}.
  $$
  **將 $O\left(\tau_n^2\right)$ 換成 $O\left(a_n^2/n\right)$（`9-59`）**：由 $\left|\tau_n - a_n/\sqrt{n}\right| < C \tau_n^2$（對夠大 $n$）得 $\tau_n\left(1 - C\tau_n\right) < a_n/\sqrt{n}$。因 $\tau_n \to 0$，當 $n$ 夠大時 $1 - C\tau_n > \frac{1}{2}$，故 $a_n^2 / n > \tau_n^2 \left(1 - C\tau_n\right)^2 > \frac{1}{4}\tau_n^2$，從而
  $$
  \frac{\left|\tau_n - a_n/\sqrt{n}\right|}{a_n^2 / n} < \frac{C\tau_n^2}{\tau_n^2\left(1 - C\tau_n\right)^2} < 4C \implies \tau_n = \frac{a_n}{\sqrt{n}} + O\left(\frac{a_n^2}{n}\right) \to 0.
  $$
  （這正是為何定理必須假設 $a_n / \sqrt{n} \to 0$：唯有如此才能保證 $\tau_n \to 0$ 使 $t=0$ 附近的 Taylor 展開生效！）

- **Step 3：計算 $\ln \rho_n$、$\lambda_{2,n}$ 與 $\lambda_{4,n}$ 的漸近階數（`9-60`–`9-62`）**
  令 $\rho_n = M_{X - a_n/\sqrt{n}}\left(\tau_n\right)$，則
  $$
  \begin{aligned}
  \ln \rho_n
  &= C_X\left(\tau_n\right) - \frac{a_n}{\sqrt{n}} \tau_n
   = \left[\frac{1}{2}\tau_n^2 + O\left(\tau_n^3\right)\right] - \left[\tau_n + O\left(\tau_n^2\right)\right]\tau_n \\
  &= -\frac{1}{2}\tau_n^2 + O\left(\tau_n^3\right)
   = -\frac{a_n^2}{2n} + O\left(\frac{a_n^3}{n^{3/2}}\right).
  \end{aligned}
  $$
  同時由 $C_X\left(t\right) = \frac{1}{2}t^2 + \frac{E[X^3]}{3!}t^3 + O\left(t^4\right)$ 逐次微分得：
  - $\lambda_{2,n} = C_X''\left(\tau_n\right) = 1 + O\left(\tau_n\right) = 1 + O\left(\frac{a_n}{\sqrt{n}}\right)$；
  - $\lambda_{4,n} = C_X^{\left(4\right)}\left(\tau_n\right) = O\left(1\right)$；
  - 因此 $\dfrac{\lambda_{4,n}}{\lambda_{2,n}^2} = \dfrac{O\left(1\right)}{\left(1 + O\left(a_n/\sqrt{n}\right)\right)^2} = O\left(1\right)$。

- **Step 4：代入 Chernoff 雙側夾擠並解出 $\zeta_n \to 0$（`9-60`–`9-63`）**
  與第 2 集完全相同的累積量代入（只是將 $\tau, \rho, \lambda_2, \lambda_4$ 加上下標 $n$）給出：
  $$
  \rho_n^n \ge \Pr\left[Y \ge 0\right] \ge \rho_n^n \cdot \frac{1}{12 + \frac{4\lambda_{4,n}}{\lambda_{2,n}^2 n}} \exp\left\{-4\tau_n \left(3 + \frac{\lambda_{4,n}}{\lambda_{2,n}^2 n}\right)\sqrt{\lambda_{2,n} n}\right\}.
  $$
  令 $\Pr\left[Y \ge 0\right] = e^{-\frac{1}{2}a_n^2\left(1 + \zeta_n\right)}$，三邊同取對數：
  $$
  n\ln\rho_n
  \ge -\frac{1}{2}a_n^2\left(1 + \zeta_n\right)
  \ge n\ln\rho_n - \ln\left(12 + \frac{4\lambda_{4,n}}{\lambda_{2,n}^2 n}\right) - 4\tau_n\left(3 + \frac{\lambda_{4,n}}{\lambda_{2,n}^2 n}\right)\sqrt{\lambda_{2,n} n}.
  $$
  將 Step 3 的 Big-$O$ 展開代入（注意 $n\ln\rho_n = -\frac{1}{2}a_n^2 + O\left(\frac{a_n^3}{\sqrt{n}}\right)$，而 $\tau_n\sqrt{n} = a_n + O\left(\frac{a_n^2}{\sqrt{n}}\right)$），三邊同加 $\frac{1}{2}a_n^2$ 後再同除以 $-\frac{1}{2}a_n^2$（不等號反轉）：
  $$
  O\left(\frac{a_n}{\sqrt{n}}\right)
  \le \zeta_n
  \le O\left(\frac{a_n}{\sqrt{n}}\right)
    + \frac{2}{a_n^2}\ln\left(12 + O\left(\frac{1}{n}\right)\right)
    + \frac{8}{a_n}\left(1 + O\left(\frac{a_n}{\sqrt{n}}\right)\right)\left(3 + O\left(\frac{1}{n}\right)\right)\sqrt{1 + O\left(\frac{a_n}{\sqrt{n}}\right)}.
  $$
  因為 $a_n \to \infty$（壓掉 $\frac{1}{a_n}$ 與 $\frac{1}{a_n^2}$ 項）且 $\frac{a_n}{\sqrt{n}} \to 0$（壓掉 $O\left(\frac{a_n}{\sqrt{n}}\right)$ 項），夾擠立即給出 $\zeta_n \to 0$。$\blacksquare$

---

## 5. 前置定理二：Theorem 9.6（最大值不等式）

[▶ 1:31:29](https://youtu.be/8t1pG53FGr0?t=5489)（`3.pdf` `9-64`–`9-67`）

【口頭】這個不等式與 Markov／Chebyshev 不同，它**左右兩邊都是機率**：左邊要追蹤 $S_0, S_1, \dots, S_n$ 歷史最大值（操作複雜），右邊只看最後一天 $S_n$（操作極簡），用單日尾機率把歷史最大值的尾機率壓住！

#### Theorem 9.6（Maximal Inequality）

設 $S_n = X_1 + \cdots + X_n$（$\left\{X_i\right\}$ i.i.d.，零均值、單位變異數），$S_0 = 0$，記 $M_n = \max\left\{S_0, S_1, \dots, S_n\right\}$。則對所有 $\alpha \ge \sqrt{2}$，

$$
\Pr\left[\frac{M_n}{\sqrt{n}} \ge \alpha\right] \le 2 \Pr\left[\frac{S_n}{\sqrt{n}} \ge \alpha - \sqrt{2}\right].
$$

**完整證明（首次越界互斥切割法，`9-64`–`9-67`）**：

- **Step 1：依「首次達到 $\alpha\sqrt{n}$ 的時間 $j$」做互斥切割（`9-64`）**
  因 $S_0 = 0$，$M_n$ 非負且對 $n$ 非遞減，且 $M_0/\sqrt{n} = 0 < \alpha$。事件 $\left[\frac{M_n}{\sqrt{n}} \ge \alpha\right]$ 必在某個唯一的首次時刻 $j \in \{1, \dots, n\}$ 跨過 $\alpha$：
  $$
  \Pr\left[\frac{M_n}{\sqrt{n}} \ge \alpha\right]
  = \Pr\left[\bigvee_{j=1}^{n} \left(\frac{M_j}{\sqrt{n}} \ge \alpha > \frac{M_{j-1}}{\sqrt{n}}\right)\right]
  = \sum_{j=1}^{n} \Pr\left[\frac{M_j}{\sqrt{n}} \ge \alpha > \frac{M_{j-1}}{\sqrt{n}}\right]
  $$
  （因各事件彼此互斥，由 Kolmogorov 第三公設拆為加總）。

- **Step 2：引入終點 $S_n/\sqrt{n}$ 的門檻 $\alpha - \sqrt{2}$ 做二分切割（`9-65`）**
  $$
  \begin{aligned}
  \Pr\left[\frac{M_n}{\sqrt{n}} \ge \alpha\right]
  &= \Pr\left[\frac{M_n}{\sqrt{n}} \ge \alpha \wedge \frac{S_n}{\sqrt{n}} \ge \alpha - \sqrt{2}\right]
   + \Pr\left[\frac{M_n}{\sqrt{n}} \ge \alpha \wedge \frac{S_n}{\sqrt{n}} < \alpha - \sqrt{2}\right] \\
  &\le \Pr\left[\frac{S_n}{\sqrt{n}} \ge \alpha - \sqrt{2}\right]
   + \sum_{j=1}^{n} \Pr\left[\frac{M_j}{\sqrt{n}} \ge \alpha > \frac{M_{j-1}}{\sqrt{n}} \wedge \frac{S_n}{\sqrt{n}} < \alpha - \sqrt{2}\right].
  \end{aligned}
  $$

- **Step 3：關鍵獨立拆分與 Chebyshev 不等式（`9-66`）**
  若第 $j$ 步首次跨過 $\alpha$（即 $M_j/\sqrt{n} \ge \alpha > M_{j-1}/\sqrt{n}$），那必是第 $j$ 步本身達到最大值，故 $S_j/\sqrt{n} = M_j/\sqrt{n} \ge \alpha$！因此將第二條件中的 $\alpha$ 換成更大的 $S_j/\sqrt{n}$ 會讓事件變大：
  $$
  \begin{aligned}
  \Pr\left[\frac{M_j}{\sqrt{n}} \ge \alpha > \frac{M_{j-1}}{\sqrt{n}} \wedge \frac{S_n}{\sqrt{n}} < \alpha - \sqrt{2}\right]
  &\le \Pr\left[\frac{M_j}{\sqrt{n}} \ge \alpha > \frac{M_{j-1}}{\sqrt{n}} \wedge \frac{S_n}{\sqrt{n}} < \frac{S_j}{\sqrt{n}} - \sqrt{2}\right] \\
  &= \Pr\left[\frac{M_j}{\sqrt{n}} \ge \alpha > \frac{M_{j-1}}{\sqrt{n}} \wedge \frac{S_j - S_n}{\sqrt{n}} > \sqrt{2}\right] \\
  &= \Pr\left[\frac{M_j}{\sqrt{n}} \ge \alpha > \frac{M_{j-1}}{\sqrt{n}}\right] \Pr\left[\frac{S_j - S_n}{\sqrt{n}} > \sqrt{2}\right]
  \end{aligned}
  $$
  （**關鍵獨立性**：$M_j, M_{j-1}$ 只依賴 $X_1, \dots, X_j$，而 $S_j - S_n = -(X_{j+1} + \cdots + X_n)$ 只依賴 $X_{j+1}, \dots, X_n$，兩事件完全獨立！）。對後項加上絕對值並套用 Chebyshev 不等式（且由獨立和變異數可加，$\operatorname{Var}[S_n - S_j] = n - j$）：
  $$
  \Pr\left[\frac{S_j - S_n}{\sqrt{n}} > \sqrt{2}\right]
  \le \Pr\left[\frac{\left|S_j - S_n\right|}{\sqrt{n}} > \sqrt{2}\right]
  \le \frac{\operatorname{Var}\left[S_n - S_j\right]}{2n}
  = \frac{n - j}{2n} \le \frac{1}{2}.
  $$

- **Step 4：回代並移項（`9-67`）**
  將 Step 3 代回 Step 2，再用 Step 1 把互斥和合回 $\Pr[M_n/\sqrt{n} \ge \alpha]$：
  $$
  \Pr\left[\frac{M_n}{\sqrt{n}} \ge \alpha\right]
  \le \Pr\left[\frac{S_n}{\sqrt{n}} \ge \alpha - \sqrt{2}\right] + \frac{1}{2}\sum_{j=1}^{n} \Pr\left[\frac{M_j}{\sqrt{n}} \ge \alpha > \frac{M_{j-1}}{\sqrt{n}}\right]
  = \Pr\left[\frac{S_n}{\sqrt{n}} \ge \alpha - \sqrt{2}\right] + \frac{1}{2}\Pr\left[\frac{M_n}{\sqrt{n}} \ge \alpha\right].
  $$
  把右側的 $\frac{1}{2}\Pr\left[M_n/\sqrt{n} \ge \alpha\right]$ 移到左側並同乘 $2$，即證得 Theorem 9.6！$\blacksquare$

---

## 6. 重對數律（Theorem 9.5）完整證明

[▶ 1:46:53](https://youtu.be/8t1pG53FGr0?t=6413)（`3.pdf` `9-68`–`9-78`）

#### Theorem 9.5（Law of the Iterated Logarithm）

設 $S_n = X_1 + \cdots + X_n$，其中 $\left\{X_i\right\}_{i=1}^{\infty}$ 為 i.i.d.、零均值、單位變異數（且所有動差可由 MGF 微分取得），則

$$
P\left(\limsup_{n \to \infty} \frac{S_n}{\sqrt{2n\ln\ln n}} = 1\right) = 1.
$$

（【口頭】老師對 Billingsley 的證明做了工程化改寫，使其推導更直接；核心策略是**對數尺度／dB 級別的幾何子序列切割** $n_k = \lfloor \theta^k \rfloor$ 與 $\lfloor \xi^k \rfloor$——就像做實驗不會測 $10, 20, 30$，而是測 $10, 100, 1000$。）

---

### 6.1 第一部分（上界）：$\Pr\left[S_n \ge \left(1 + \varepsilon\right)\sqrt{2n\ln\ln n}\ \text{i.o.}\right] = 0$（`9-68`–`9-72`）

1. **挑選幾何子序列與門檻（`9-68`）**：
   對任意 $\varepsilon > 0$，挑選 $\theta > 1$ 使 $1 < \theta^3 < 1 + \varepsilon$。定義幾何子序列
   $$
   n_k \equiv \left\lfloor \theta^k \right\rfloor > \theta^k - 1.
   $$
   取 $k \ge \log_\theta\left(e^e + 1\right)$（確保 $n_k \ge e^e \implies \ln\ln n_k \ge 1$，使根號內恆正），定義
   $$
   x_k \equiv \theta\sqrt{2\ln\ln n_k} \ge \theta\sqrt{2} > \sqrt{2}.
   $$

2. **用 Theorem 9.6 ＋ Theorem 9.4 把最大值尾機率壓成可加和的 $p$-級數 $2/k^\theta$（`9-69`–`9-70`）**：
   先以 Theorem 9.6 把 $M_{n_k}$ 換成 $S_{n_k}$，再對 $a_{n_k} = x_k - \sqrt{2}$（顯然 $a_{n_k} \to \infty$ 且 $a_{n_k}/\sqrt{n_k} \to 0$）套用 Theorem 9.4：
   $$
   \begin{aligned}
   \Pr\left[\frac{M_{n_k}}{\sqrt{n_k}} \ge x_k\right]
   &\le 2 \Pr\left[\frac{S_{n_k}}{\sqrt{n_k}} \ge x_k - \sqrt{2}\right] && \text{（Theorem 9.6）} \\
   &= 2 \exp\left\{-\frac{1}{2}\left(x_k - \sqrt{2}\right)^2\left(1 + \zeta_k\right)\right\} && \text{（Theorem 9.4，} \zeta_k \to 0\text{）} \\
   &= 2 \exp\left\{-\theta^2 \ln k \cdot \frac{\left(x_k - \sqrt{2}\right)^2\left(1 + \zeta_k\right)}{2\theta^2 \ln k}\right\}.
   \end{aligned}
   $$
   計算分子分母極限（注意 $\ln\ln\left(\theta^k\right) = \ln\left(k\ln\theta\right) = \ln k + \ln\ln\theta$）：
   $$
   \lim_{k \to \infty} \frac{\left(x_k - \sqrt{2}\right)^2\left(1 + \zeta_k\right)}{2\theta^2 \ln k}
   = \lim_{k \to \infty} \frac{\left(\theta\sqrt{\ln k + \ln\ln\theta} - 1\right)^2}{\theta^2 \ln k} = 1.
   $$
   因 $\theta > 1 \implies \frac{1}{\theta} < 1$，故存在 $K$ 使所有 $k \ge K$ 滿足該比值 $\ge \frac{1}{\theta}$。令 $K_0 = \max\left\{K,\, \log_\theta(e^e + 1)\right\}$，對所有 $k \ge K_0$：
   $$
   \Pr\left[\frac{M_{n_k}}{\sqrt{n_k}} \ge x_k\right] \le 2\exp\left\{-\theta \ln k\right\} = \frac{2}{k^\theta}.
   $$
   （註：$\sum_{k > K_0} \frac{2}{k^\theta}$ 因 $\theta > 1$ 是收斂的 **$p$-級數**——見下方步驟 4 的積分審斂；老師在 [▶ 1:55:42](https://youtu.be/8t1pG53FGr0?t=6942) 口誤說成「等比級數」，實際上為 $p$-級數。）

3. **填補區間 $n_{k-1} < n \le n_k$ 之間的所有整數 $n$（`9-70`–`9-71`）**：
   對任意夠大的 $n \ge e^e$，必存在唯一整數 $k = \lceil \log_\theta n \rceil$ 使 $n_{k-1} < n \le n_k$。利用
   $$
   n_{k-1} = \left\lfloor \theta^{k-1} \right\rfloor > \theta^{k-1} - 1 = \frac{\theta^k}{\theta} - 1 \ge \frac{\left\lfloor \theta^k \right\rfloor}{\theta} - 1 = \frac{n_k}{\theta} - 1 \implies n_{k-1} + 1 > \frac{n_k}{\theta},
   $$
   得（**此處是唯一用到 $\theta^3 < 1 + \varepsilon$ 的地方**）：
   $$
   \begin{aligned}
   \left(1 + \varepsilon\right)\sqrt{2n\ln\ln n}
   &> \theta^3 \sqrt{2 \frac{n_k}{\theta}\ln\ln\left(\frac{n_k}{\theta}\right)}
    = \theta^2 \sqrt{2 n_k \cdot \theta\ln\ln\left(\frac{n_k}{\theta}\right)}
   \ge \theta \sqrt{2 n_k \ln\ln n_k}.
   \end{aligned}
   $$
   最後一步用到 `9-71` 的輔助 **Claim**（以及 $\theta^2 > \theta$）：對 $\theta > 1$，函數 $f_\theta\left(x\right) = \ln\ln\left(\frac{x}{\theta}\right) - \frac{1}{\theta}\ln\ln x \ge 0$ 對所有 $x \ge e^{e^\theta}$ 成立（驗證：$f_\theta'\left(x\right) = \frac{\left(\theta - 1\right)\ln x + \ln\theta}{x\theta\ln x\left[\ln x - \ln\theta\right]} > 0$ 且 $f_\theta(e^{e^\theta}) = \ln\left(e^\theta - \ln\theta\right) - 1 > 0$）。

   因此對所有夠大的 $n$（落在區間 $(n_{k-1}, n_k]$ 內），事件蘊含關係成立：
   $$
   S_n \ge \left(1 + \varepsilon\right)\sqrt{2n\ln\ln n}
   \implies
   M_{n_k} \ge S_n \ge \theta\sqrt{2n_k\ln\ln n_k},
   $$
   從而
   $$
   \Pr\left[S_n \ge \left(1 + \varepsilon\right)\sqrt{2n\ln\ln n}\ \text{i.o. in } n\right]
   \le \Pr\left[M_{n_k} \ge \theta\sqrt{2n_k\ln\ln n_k}\ \text{i.o. in } k\right].
   $$

4. **套用第一 Borel-Cantelli 引理（`9-72`）**：
   $$
   \sum_{k=1}^{\infty} \Pr\left[M_{n_k} \ge \theta\sqrt{2n_k\ln\ln n_k}\right]
   \le K_0 + \sum_{k=K_0+1}^{\infty} \frac{2}{k^\theta}
   \le K_0 + \int_{K_0}^{\infty} \frac{2}{x^\theta}\, dx
   = K_0 + \frac{2}{\left(\theta - 1\right)K_0^{\theta - 1}} < \infty.
   $$
   由第一 Borel-Cantelli 引理，右式機率為 $0$，故 $\Pr\left[S_n \ge \left(1 + \varepsilon\right)\sqrt{2n\ln\ln n}\ \text{i.o.}\right] = 0$。第一部分得證！$\blacksquare$
   （重要伏筆：`9-72` 特別註明，**只要 $\theta > 1$，不需 $\theta^3 < 1 + \varepsilon$ 就有 $\Pr\left[M_{n_k} \ge \theta\sqrt{2n_k\ln\ln n_k}\ \text{i.o. in } k\right] = 0$**——第二部分會直接拿來用！）

---

### 6.2 第二部分（下界）：$\Pr\left[S_n > \left(1 - \varepsilon\right)\sqrt{2n\ln\ln n}\ \text{i.o.}\right] = 1$（`9-73`–`9-78`）

[▶ 2:04:21](https://youtu.be/8t1pG53FGr0?t=7461)

要證某事件無限多次發生的機率為 $1$，必須動用**第二 Borel-Cantelli 引理**——需要兩大要素：(1) **獨立事件序列**（因此必須把部分和**切斷成互不重疊的區塊差** $S_{n_k} - S_{n_{k-1}}$！），(2) **機率級數發散**。

1. **取較寬的幾何子序列並切出獨立區塊（`9-73`）**：
   選取實數 $\xi > \max\left\{1,\, \frac{9}{\varepsilon^2}\right\}$，令 $n_k \equiv \left\lfloor \xi^k \right\rfloor$、區塊長度 $m_k \equiv n_k - n_{k-1}$，並定義
   $$
   a_k = \frac{\left(1 - \frac{1}{\xi}\right)\sqrt{2 n_k \ln\ln n_k}}{\sqrt{m_k}}.
   $$
   容易驗證滿足 Theorem 9.4 的兩項條件：
   - $a_k \ge \left(1 - \frac{1}{\xi}\right)\sqrt{2\ln\ln n_k} \to \infty$（因 $m_k \le n_k$）；
   - $\lim_{k \to \infty} \frac{a_k}{\sqrt{m_k}} = \lim_{k \to \infty} \frac{\left(1 - 1/\xi\right)\sqrt{2\xi^k \ln\ln\left(\xi^k\right)}}{\xi^k - \xi^{k-1}} = \lim_{k \to \infty} \sqrt{\frac{2\ln\ln\left(\xi^k\right)}{\xi^k}} = 0$。

2. **套用 Theorem 9.4 得發散下界 $\frac{1}{k\ln\xi}$（`9-74`–`9-75`）**：
   區塊和 $S_{n_k} - S_{n_{k-1}} = X_{n_{k-1}+1} + \cdots + X_{n_k}$ 共 $m_k$ 項 i.i.d.，由 Theorem 9.4（對某 $\zeta_k \to 0$）：
   $$
   \begin{aligned}
   \Pr\left[S_{n_k} - S_{n_{k-1}} \ge \left(1 - \frac{1}{\xi}\right)\sqrt{2n_k\ln\ln n_k}\right]
   &= \Pr\left[X_{n_{k-1}+1} + \cdots + X_{n_k} \ge a_k \sqrt{m_k}\right] \\
   &= \exp\left\{-\frac{1}{2}a_k^2\left(1 + \zeta_k\right)\right\} \\
   &= \exp\left\{-\frac{\left(\xi - 1\right)^2 n_k \ln\ln\left(n_k\right)\left(1 + \zeta_k\right)}{\xi^2\left(n_k - n_{k-1}\right)}\right\}.
   \end{aligned}
   $$
   利用 $\xi^k - 1 < n_k \le \xi^k$ 與 $n_{k-1} \le \xi^{k-1}$（故 $n_k - n_{k-1} > (\xi^k - \xi^{k-1})\left(1 - \frac{1}{\xi^k - \xi^{k-1}}\right)$）：
   $$
   \Pr\left[S_{n_k} - S_{n_{k-1}} \ge \left(1 - \frac{1}{\xi}\right)\sqrt{2n_k\ln\ln n_k}\right]
   \ge \exp\left\{-\frac{\left(\xi - 1\right)\ln\ln\left(\xi^k\right)\left(1 + \zeta_k\right)}{\xi\left(1 - \frac{1}{\xi^k - \xi^{k-1}}\right)}\right\}.
   $$
   因為 $\zeta_k \to 0$ 且 $\frac{1}{\xi^k - \xi^{k-1}} \to 0$，存在 $K_2$ 使對所有 $k \ge K_2$ 同時滿足 $\zeta_k < \frac{1}{2\xi - 1}$ 且 $\frac{1}{\xi^k - \xi^{k-1}} \le \frac{1}{2\xi - 1}$。代入後分子分母恰好消成 $1$！驗證：
   $$
   \frac{\left(\xi - 1\right)\left(1 + \frac{1}{2\xi - 1}\right)}{\xi\left(1 - \frac{1}{2\xi - 1}\right)}
   = \frac{\left(\xi - 1\right)\cdot \frac{2\xi}{2\xi - 1}}{\xi \cdot \frac{2\xi - 2}{2\xi - 1}} = 1.
   $$
   於是對所有 $k \ge K_2$：
   $$
   \Pr\left[S_{n_k} - S_{n_{k-1}} \ge \left(1 - \frac{1}{\xi}\right)\sqrt{2n_k\ln\ln n_k}\right]
   \ge \exp\left\{-\ln\ln\left(\xi^k\right)\right\} = \frac{1}{k\ln\xi}.
   $$

3. **套用第二 Borel-Cantelli 引理（`9-76`）**：
   事件序列 $\left[S_{n_k} - S_{n_{k-1}} \ge \left(1 - \frac{1}{\xi}\right)\sqrt{2n_k\ln\ln n_k}\right]$（$k = 1, 2, \dots$）彼此**獨立**（各區塊下標不相交），且調和級數 $\sum_{k=K_2}^{\infty} \frac{1}{k\ln\xi} = \infty$ 發散！由第二 Borel-Cantelli 引理，以機率 $1$：
   $$
   S_{n_k} - S_{n_{k-1}} \ge \left(1 - \frac{1}{\xi}\right)\sqrt{2n_k\ln\ln n_k} \quad \text{對無限多個 } k \text{ 成立}.
   $$

4. **控制減去的頭端 $S_{n_{k-1}}$ 不會太負（反用第一部分，`9-77`）**：
   令 $\bar{X}_n = -X_n$（同樣零均值、單位變異數），對應部分和與最大值為 $\bar{S}_n = -S_n$、$\bar{M}_n$。將第一部分結論（`9-72`，對任意 $\theta > 1$ 皆成立）套用在 $\left\{\bar{X}_n\right\}$、幾何子序列 $n_k = \lfloor \xi^k \rfloor$ 與門檻倍數 $\theta = \sqrt{2}$ 上（以下**不是逐字稿內容**，是依 Part 1 步驟 2 推論的補充：Part 1 雖把底與倍數同記為 $\theta$，但實質上底換成任意 $\xi > 1$ 時仍有 $\ln\ln\left(\xi^k\right) = \ln k + \ln\ln\xi \sim \ln k$，指數主項仍由倍數 $\theta = \sqrt{2} > 1$ 決定而得 $2/k^{\sqrt{2}}$ 可加和）：
   $$
   \Pr\left[\bar{M}_{n_k} \ge \sqrt{2}\sqrt{2n_k\ln\ln n_k}\ \text{i.o. in } k\right] = 0.
   $$
   這表示以機率 $1$，除有限個 $k$ 外恆有 $-S_{n_{k-1}} = \bar{S}_{n_{k-1}} \le \bar{M}_{n_{k-1}} < \sqrt{2}\sqrt{2n_{k-1}\ln\ln n_{k-1}}$。再利用 $n_{k-1} = \lfloor \xi^{k-1} \rfloor \le \frac{\xi^k}{\xi} < \frac{n_k + 1}{\xi} \le \frac{2n_k}{\xi}$（以及 $\ln\ln n_{k-1} \le \ln\ln n_k$），得：
   $$
   -S_{n_{k-1}} \le \sqrt{2}\sqrt{2 \cdot \frac{2n_k}{\xi}\ln\ln n_k} = \frac{2}{\sqrt{\xi}}\sqrt{2n_k\ln\ln n_k} \quad \text{除有限個 } k \text{ 外以機率 } 1 \text{ 成立}.
   $$

5. **合併步驟 3（無限多次成立）與步驟 4（除有限次外皆成立）（`9-78`）**：
   以機率 $1$，對無限多個 $k$ 兩式同時成立，故（因 $\xi > 1 \implies \frac{1}{\xi} < \frac{1}{\sqrt{\xi}}$，且 $\xi > \frac{9}{\varepsilon^2} \implies \frac{3}{\sqrt{\xi}} < \varepsilon$）：
   $$
   \begin{aligned}
   S_{n_k}
   &\ge \left(1 - \frac{1}{\xi}\right)\sqrt{2n_k\ln\ln n_k} + S_{n_{k-1}} \\
   &\ge \left(1 - \frac{1}{\xi} - \frac{2}{\sqrt{\xi}}\right)\sqrt{2n_k\ln\ln n_k} \\
   &\ge \left(1 - \frac{3}{\sqrt{\xi}}\right)\sqrt{2n_k\ln\ln n_k} \\
   &> \left(1 - \varepsilon\right)\sqrt{2n_k\ln\ln n_k}.
   \end{aligned}
   $$
   既對無限多個 $n_k$ 成立，當然對無限多個 $n$ 成立，即 $\Pr\left[S_n > \left(1 - \varepsilon\right)\sqrt{2n\ln\ln n}\ \text{i.o.}\right] = 1$。第二部分得證，重對數律完整證明完畢！$\blacksquare$

**歷史註記（`9-78`）**：
- 原始版本（白努利試驗）由 **A. Y. Khinchin** 於 **1924 年**提出（通訊中常聽到的 Wiener-Khinchin 定理即同一人）。
- 一般化版本由 **A. N. Kolmogorov** 於 **1929 年**證明。

---

## 7. 一頁速查表

### 核心定理與證明關鍵一步

| 定理／工具 | 條件與結論 | 證明核心一步 |
|---|---|---|
| **MGF 證強大數法則** | i.i.d.、所有動差可由 MGF 微分取得 $\implies$ SLLN | 任取 $0<\tau<\infty$ 使 $\rho = M_{X-m-\varepsilon}(\tau)<1$，等比級數 $\sum(\rho^n+\hat\rho^n)<\infty$ 套第一 BC |
| **Chernoff 定理（Thm 9.3）** | $-\infty < E[X] < 0, \Pr[X>0]>0 \implies \lim -\frac{1}{n}\ln\Pr[\bar{X}_n > 0] = I_X(0)$ | 第 2 集雙側夾擠取 $-\frac{1}{n}\ln$ 令 $n\to\infty$，次指數因子消失 |
| **Cramér 定理** | $M_X(t)<\infty\ \forall t \implies \inf_{x\ge a} I_X(x) \le \liminf \le \limsup \le \inf_{x>a} I_X(x)$ | $I_X$ 在 $a$ 連續時上下界相等 |
| **加總與扭曲交換性** | i.i.d. $X_i$：$(\sum X_i)^{(\tau)} \stackrel{d}{=} \sum X_i^{(\tau)}$ | $M_Y(\tau) = M_X^n(\tau)$，二維積分與邊際和積分變換直接相等 |
| **三大縮放尺度** | $\frac{S_n}{n}\xrightarrow{\text{a.s.}} 0$；$\frac{S_n}{\sigma\sqrt{2n\ln\ln n}}$ 在 $[-1,1]$ 震盪（LIL）；$\frac{S_n}{\sigma\sqrt{n}}\Rightarrow \mathcal{N}(0,1)$ | 皆與母分布無關；LIL 換 $-X_i$ 立即得 $\liminf = -1$ |
| **Theorem 9.4（中偏差）** | $a_n\to\infty,\ a_n/\sqrt{n}\to 0 \implies \Pr[S_n \ge a_n\sqrt{n}] = e^{-a_n^2(1+\zeta_n)/2},\ \zeta_n\to 0$ | 動態 $\tau_n$ 解 $C_X'(\tau_n) = a_n/\sqrt{n} \Rightarrow \tau_n = \frac{a_n}{\sqrt{n}} + O(\frac{a_n^2}{n})\to 0$，代入 Chernoff 雙側夾擠解 $\zeta_n = O(a_n/\sqrt{n}) + O(1/a_n)$ |
| **Theorem 9.6（最大值不等式）** | $\alpha \ge \sqrt{2} \implies \Pr\left[\frac{M_n}{\sqrt{n}}\ge\alpha\right] \le 2\Pr\left[\frac{S_n}{\sqrt{n}}\ge\alpha-\sqrt{2}\right]$ | 首次越界事件互斥切割＋$(M_j, M_{j-1}) \perp (S_n - S_j)$＋Chebyshev 得 $\frac{n-j}{2n}\le\frac{1}{2}$ 後移項 |
| **重對數律（Thm 9.5）** | $\Pr\left[\limsup_{n\to\infty}\frac{S_n}{\sqrt{2n\ln\ln n}} = 1\right] = 1$ | **Part 1**：$n_k=\lfloor\theta^k\rfloor$＋Thm 9.6/9.4 得 $\frac{2}{k^\theta}$ 可加和（First BC）；**Part 2**：$n_k=\lfloor\xi^k\rfloor$ 切獨立區塊 $S_{n_k}-S_{n_{k-1}}$ 得 $\frac{1}{k\ln\xi}$ 發散（Second BC），並對 $-X_n$ 用 Part 1 壓住 $-S_{n_{k-1}}$ |

---

## 8. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 首次越界互斥切割與最大值不等式（Theorem 9.6） | **Lec07**（Section 22）：Kolmogorov 最大不等式與獨立隨機變數和的強大數法則 |
| 中央極限定理（$\frac{S_n}{\sigma\sqrt{n}} \Rightarrow \mathcal{N}(0,1)$） | **Lec10–Lec11**（Section 27）：正式用特徵函數證明 CLT、Lindeberg 與 Lyapunov 定理 |
| 放寬 i.i.d. 假設、以功率頻譜密度證大數法則 | **Lec12**：Ninness's Strong Law of Large Numbers（`11.pdf`） |
| 歷史最大值 $M_n = \max\{S_0, \dots, S_n\}$ 與排序 | **Lec12–Lec14**：布朗運動（`12.pdf`）與累積和的順序統計量（`16.pdf`） |

---

## 附：本集一句話總結

> **Chernoff 與 Cramér 定理把大偏差速率函數固化為 i.i.d. 尾機率的精確指數律；而重對數律（LIL）則結合「動態中偏差（Thm 9.4）＋首次越界最大值不等式（Thm 9.6）＋幾何子序列切割」，用兩條 Borel-Cantelli 引理嚴謹刻畫出零均值隨機遊走在 $\pm\sigma\sqrt{2n\ln\ln n}$ 包絡線間永不止息的普適震盪。**

---

## ⚠️ 待確認清單

1. 上課日期待補：逐字稿與講義皆未記載實際錄影日期（NYCU OCW 網頁參考進度表僅列週六日期且共 17 週，與 14 部影片非一對一對應）。

---

*筆記依據陳伯寧教授「通訊高等機率」Lec03 錄影逐字稿（whisper large-v3-turbo，2:19:43）與講義 `3.pdf`（Section 9，`9-45`–`9-78`）整理。*
