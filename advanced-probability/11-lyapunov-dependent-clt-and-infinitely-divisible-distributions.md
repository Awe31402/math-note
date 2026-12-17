---
course: 通訊高等機率（陽明交大電機系，109學年度，陳伯寧）
episode: 11
lecture: Lec11
date: 待補
video: https://youtu.be/9zqCvYZxm_Q
notes: '講義 `9.pdf`（Section 27: The Central Limit Theorem）`27-23` ～ `27-40`；`10.pdf`（Section 28: Infinitely Divisible Distributions）`28-1` ～ `28-19`'
---

# 第 11 集 · Lec11：Lyapunov 條件、相依序列的中央極限定理與無窮可分分布 [▶ 影片](https://youtu.be/9zqCvYZxm_Q)

← 上一集：[10](10-fourier-series-weyl-criterion-and-lindeberg-clt.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[12](12-canonical-measure-ninness-slln-brownian-motion-and-berry-esseen.md) →

> **課程**：通訊高等機率（Advanced Probability for Communications，課號 `ECM9028`），陽明交大電機系 109 學年度 — 第 11 集
> **講者**：陳伯寧教授（Po-Ning Chen）
> **來源**：YouTube 錄影逐字稿（2:10:07，whisper large-v3-turbo）＋ 講義 `9.pdf` `27-23`–`27-40`、`10.pdf` `28-1`–`28-19`
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【講義補充】` 講義有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「Lyapunov（講義拼作 Lyapounov）」聽成「Leopold / Leoponoff / Leapontal / Liapno / Liafanoff / 李阿普诺夫 / The App of / Liabondom / Leabonov」，「Lindeberg」聽成「Lindberg / Linderberg / Lindenburg / Linda-Bride / Linearberg」，「Gaussian（高斯）」聽成「高師 / 高濕 / 高失 / 高四 / 齊群也高斯」，「趨近於」聽成「去距離 / 區均於 / 趨劝於 / 取均於 / 去均匀 / 收莲到」，「Poisson」聽成「破縱 / 頗重 / 伯仲 / 婆頌 / 火縱 / 伐縱 / prozone / Portron / porz」，「Cauchy」聽成「Colch / coach」，「coupon collector」大致正確，「α-mixing」聽成「Alpha Mixed / Alpha 媒體」，「Markov」聽成「Marco / Markle / 馬可夫」，「aperiodic」聽成「periodic / operatic」（老師口頭講的都是 aperiodic，字幕常掉了前面的 a），「stationary」大致正確，「Borel set」聽成「Boreal / Barreal / Braille / Beryl」，「Kolmogorov」聽成「Komaragov」，「triangular array」聽成「Triangle Array / Tangle Array / Triangular rate」，「canonical measure」聽成「Canonic Measure / Cononic Major / connotical measure」，「measure」常聽成「major / 良度」，「vaguely」聽成「Vagely」，「Helly」聽成「helly / 黑力」，「L'Hôpital」聽成「L-Hospital」，「i.i.d.」聽成「RID」，「Taylor」聽成「Tiler / Tyler / 泰勒」，「modulus at most 1」聽成「Modular at most 1 / module as most 1」，「zero mean」聽成「Gio mean / ZioMean / 0min」。以下正文一律依講義還原為正確術語，不再逐處標註。

> 這一集是中央極限定理（Section 27）的收尾，再進入 Section 28「無窮可分分布」。前半段三件事：(1) **Lyapunov 條件**——只看 $2+\delta$ 階動差，比 Lindeberg 條件好驗證，而且 Lyapunov ⇒ Lindeberg；i.i.d. 有界 $2+\delta$ 階動差時一定成立；用它解決**集點問題（coupon collector）**的高斯近似；並舉一個 Lindeberg 成立但 Lyapunov 不成立的反例。(2) **相依序列的中央極限定理**：$\alpha$-mixing、$m$-dependent 的定義；證明「有限狀態、irreducible、aperiodic 的一階 Markov chain 是指數衰減的 $\alpha$-mixing」；Theorem 27.4（$\alpha$-mixing 序列的 CLT），並算出 $\pm 1$ 兩狀態 Markov chain 的極限變異數 $\frac{1}{\varepsilon} - 1$。(3) **無窮可分分布**：「獨立小現象的和，極限可能長什麼樣子？」答案是所有零均值、有限變異數的極限律都可以寫成 $\exp\left\{\int\left(e^{itx} - 1 - itx\right)\frac{1}{x^2}\mu(dx)\right\}$（canonical representation）；canonical measure 是原點的單點 ⇒ 高斯，非原點的單點 ⇒ Poisson，所以**所有極限律都是高斯和 Poisson 的混合**。證明了 Theorem 28.1、28.2，並開始證 Theorem 28.3。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 開場：為什麼量測總是看到高斯](#1-開場為什麼量測總是看到高斯)
- [2. Lyapunov 條件（`27-23`–`27-25`）](#2-lyapunov-條件27-2327-25)
- [3. 集點問題（Example 27.5，`27-26`–`27-29`）](#3-集點問題example-27527-2627-29)
- [4. Lindeberg 成立但 Lyapunov 不成立的反例（`27-30`）](#4-lindeberg-成立但-lyapunov-不成立的反例27-30)
- [5. 相依序列：$\alpha$-mixing 與 $m$-dependent](#5-相依序列alpha-mixing-與-m-dependent)
  - [5.1 定義（`27-31`–`27-32`）](#51-定義27-3127-32)
  - [5.2 有限狀態 Markov chain 是 $\alpha$-mixing（Example 27.6，`27-33`–`27-36`）](#52-有限狀態-markov-chain-是-alpha-mixingexample-27627-3327-36)
  - [5.3 $\alpha$-mixing 序列的中央極限定理（Theorem 27.4，`27-37`）](#53-alpha-mixing-序列的中央極限定理theorem-27427-37)
  - [5.4 例子：$\pm 1$ 兩狀態 Markov chain（Example 27.8，`27-38`–`27-40`）](#54-例子pm-1-兩狀態-markov-chainexample-27827-3827-40)
- [6. 無窮可分分布：動機與定義（`28-1`–`28-3`）](#6-無窮可分分布動機與定義28-128-3)
- [7. Canonical representation：Theorem 28.1、28.2](#7-canonical-representationtheorem-281282)
  - [7.1 定理敘述與為什麼長這樣（`28-4`–`28-5`）](#71-定理敘述與為什麼長這樣28-428-5)
  - [7.2 單點測度：原點 ⇒ 高斯，非原點 ⇒ Poisson（Example 28.1、28.2，`28-6`–`28-7`）](#72-單點測度原點--高斯非原點--poissonexample-281282-28-628-7)
  - [7.3 Theorem 28.1 的證明（`28-8`–`28-13`）](#73-theorem-281-的證明28-828-13)
  - [7.4 Theorem 28.2 的證明（`28-14`–`28-15`）](#74-theorem-282-的證明28-1428-15)
- [8. Theorem 28.3（逆定理）與證明的前半（`28-16`–`28-19`）](#8-theorem-283逆定理與證明的前半28-1628-19)
- [9. 一頁速查表](#9-一頁速查表)
- [10. 與後續集數的連結](#10-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 講義 |
|---|---|---|
| 開場：儀器有界 ⇒ 看到高斯；複習 Lindeberg 條件 | [▶ 00:00](https://youtu.be/9zqCvYZxm_Q?t=0) | — |
| Lyapunov 條件、Lyapunov ⇒ Lindeberg、Theorem 27.3、Example 27.4 | [▶ 03:44](https://youtu.be/9zqCvYZxm_Q?t=224) | `27-23`–`27-25` |
| 集點問題的高斯近似 | [▶ 11:05](https://youtu.be/9zqCvYZxm_Q?t=665) | `27-26`–`27-29` |
| 反例：Lindeberg 成立、Lyapunov 不成立 | [▶ 21:22](https://youtu.be/9zqCvYZxm_Q?t=1282) | `27-30` |
| 相依序列：$\alpha$-mixing、$m$-dependent、Markov chain | [▶ 23:54](https://youtu.be/9zqCvYZxm_Q?t=1434) | `27-31`–`27-36` |
| Theorem 27.4 與 $\pm 1$ Markov chain 例子 | [▶ 49:55](https://youtu.be/9zqCvYZxm_Q?t=2995) | `27-37`–`27-40` |
| 無窮可分分布：Poisson 與常態兩個極限律、定義 | [▶ 59:05](https://youtu.be/9zqCvYZxm_Q?t=3545) | `28-1`–`28-3` |
| Theorem 28.1、28.2 與兩個單點例子 | [▶ 1:06:14](https://youtu.be/9zqCvYZxm_Q?t=3974) | `28-4`–`28-7` |
| Theorem 28.1 的證明、Theorem 28.2 的證明 | [▶ 1:32:31](https://youtu.be/9zqCvYZxm_Q?t=5551) | `28-8`–`28-15` |
| Theorem 28.3 與證明前半 | [▶ 1:55:15](https://youtu.be/9zqCvYZxm_Q?t=6915) | `28-16`–`28-19` |

---

## 1. 開場：為什麼量測總是看到高斯

[▶ 00:00](https://youtu.be/9zqCvYZxm_Q?t=0)

【口頭】上週習題請大家想一件事：做量測（例如外太空通訊量雜訊）時，大部分都量到「像高斯」。但換個角度想——**量測儀器本身是有界的**：超過某個最大、最小值就量不到。在這種情況下，自然就量到高斯（下面 Example 27.4 會說明：有界 ⇒ 所有動差有界 ⇒ Lyapunov／Lindeberg 條件成立）。所以「大部分現象都收斂到高斯」的理由，可能不是現象本身，而是**大部分儀器都有限制，你不得不量到高斯**。手機接收端也有同樣的限制，所以用高斯雜訊來設計也是一致、合理的。

**複習 Lindeberg 條件**（第 10 集，`27-23` Discussions）[▶ 02:08](https://youtu.be/9zqCvYZxm_Q?t=128)：

- 它是「正規化後的列和收斂到標準常態」的**充分且必要條件**，前提是**個別變異數一致地、漸近地可忽略**（任何一個小現象的能量和總能量相比都可忽略）。
- 反例（第 10 集）：若最大的那一個能量占總能量一半，Lindeberg 條件和收斂到高斯就不再是 if and only if。
- 缺點：形式很技巧性（看 $|x| \ge \varepsilon s_n$ 以外的二次積分），**不好驗證**。工程上動差比較容易量，所以有下面的 Lyapunov 條件。

---

## 2. Lyapunov 條件（`27-23`–`27-25`）

[▶ 03:44](https://youtu.be/9zqCvYZxm_Q?t=224)

#### Lyapunov's condition（`27-23`）

固定一個獨立、零均值的三角陣列（triangular array）$X_{n,1}, \dots, X_{n,r_n}$，$s_n^2 = \sum_{k=1}^{r_n} E\left[X_{n,k}^2\right]$。若存在某個 $\delta > 0$ 使

$$
\lim_{n \to \infty} \sum_{k=1}^{r_n} \frac{1}{s_n^{2+\delta}}\, E\left[\left|X_{n,k}\right|^{2+\delta}\right] = 0,
$$

就說 Lyapunov 條件成立。

【口頭】$\delta$ 可以是任何正實數（$0.1$、$0.2$、$2$、$3$ 都可以）。實務上最常用 $\delta = 1$（三階動差）或 $\delta = 2$（四階動差），因為整數階動差好算、好量；腦波研究、機械手臂的控制常常要量到三、四階動差才能穩定。

#### Observation：Lyapunov ⇒ Lindeberg（`27-24`）[▶ 05:50](https://youtu.be/9zqCvYZxm_Q?t=350)

**證明**：在積分範圍 $|x| \ge \varepsilon s_n$ 上，$\frac{|x|^\delta}{(\varepsilon s_n)^\delta} \ge 1$，乘上去只會變大：

$$
\begin{aligned}
\sum_{k=1}^{r_n} \frac{1}{s_n^2}\int_{|x| \ge \varepsilon s_n} x^2\, dF_{X_{n,k}}(x)
&\le \sum_{k=1}^{r_n} \frac{1}{s_n^2}\int_{|x| \ge \varepsilon s_n} x^2\,\frac{|x|^\delta}{(\varepsilon s_n)^\delta}\, dF_{X_{n,k}}(x)
= \frac{1}{\varepsilon^\delta}\sum_{k=1}^{r_n}\frac{1}{s_n^{2+\delta}}\int_{|x| \ge \varepsilon s_n} |x|^{2+\delta}\, dF_{X_{n,k}}(x) \\
&\le \frac{1}{\varepsilon^\delta}\sum_{k=1}^{r_n}\frac{1}{s_n^{2+\delta}}\int_{-\infty}^{\infty} |x|^{2+\delta}\, dF_{X_{n,k}}(x).
\end{aligned}
$$

最後一步：被積函數非負，積整個實數線一定更大（很鬆的上界）。右邊 $\to 0$（Lyapunov），左邊就 $\to 0$（Lindeberg）。$\blacksquare$

#### Theorem 27.3（`27-24`）[▶ 07:55](https://youtu.be/9zqCvYZxm_Q?t=475)

獨立、零均值的三角陣列，若對某個 $\delta > 0$ Lyapunov 條件成立，則 $\frac{S_n}{s_n} \Rightarrow N$（標準常態），$S_n = X_{n,1} + \cdots + X_{n,r_n}$。（直接由上面的 Observation 加上 Lindeberg 定理 Theorem 27.2。）

#### Example 27.4（`27-25`）：i.i.d. 且 $2+\delta$ 階動差有界 ⇒ Lyapunov 條件成立 [▶ 08:28](https://youtu.be/9zqCvYZxm_Q?t=508)

i.i.d. 時每項都可以換成 $X_1$，$s_n^2 = r_n E\left[X_1^2\right]$，$s_n^{2+\delta} = r_n^{1+\delta/2} E^{1+\delta/2}\left[X_1^2\right]$：

$$
\sum_{k=1}^{r_n}\frac{E\left[|X_{n,k}|^{2+\delta}\right]}{s_n^{2+\delta}}
= \frac{r_n E\left[|X_1|^{2+\delta}\right]}{r_n^{1+\delta/2} E^{1+\delta/2}\left[X_1^2\right]}
= \frac{E\left[|X_1|^{2+\delta}\right]}{E^{1+\delta/2}\left[X_1^2\right]}\, r_n^{-\delta/2} \xrightarrow{n \to \infty} 0.
$$

$\blacksquare$

【口頭】[▶ 10:02](https://youtu.be/9zqCvYZxm_Q?t=602) 這就是開場說的：只要儀器量測有上限（例如超過 $200$、低於 $-200$ 就量不到），所有動差都有界，中央極限定理自然出現。**想觀察到不是高斯的極限，一定要 Lindeberg 條件不成立**——儀器要好到能量到 $-\infty$ 到 $\infty$ 的所有可能。

---

## 3. 集點問題（Example 27.5，`27-26`–`27-29`）

[▶ 11:05](https://youtu.be/9zqCvYZxm_Q?t=665)

【口頭】這是一個「toy problem」，像遊戲，但有很多應用。例如便利商店有 32 種不同的貼紙，每次消費隨機給一張，收集到某個數量的不同貼紙就能換獎品。通訊上的對應是**分散式儲存（distributed storage）**：資料分散存在 $n$ 個裝置上，只要收集到其中 $r_n$ 個就能還原全部資訊。

**問題（`27-26`）**：

- 從 $n$ 種 coupon 中**隨機、可重複（with replacement）**地抽，直到收集到 $r_n$ 種**不同**的 coupon（$1 \le r_n \le n$）。【口頭】可重複很重要：如果偷偷請店員給你不一樣的，就破壞了隨機性，變成相依。
- $S_n$ = 需要的購買次數。
- 假設 $\frac{r_n}{n} \to \rho > 0$。
- 問：$\frac{S_n - E[S_n]}{\sqrt{\operatorname{Var}[S_n]}}$ 的近似分布是什麼？

**解（`27-27`）**[▶ 14:12](https://youtu.be/9zqCvYZxm_Q?t=852)：

- 設已經收集到 $k-1$ 種不同的，令 $X_k$ = 再收集到下一種新的需要的購買次數。則 $S_n = X_1 + X_2 + \cdots + X_{r_n}$，而且 **$X_1, X_2, \dots$ 彼此獨立**。【口頭】獨立是最重要的前提：小現象要獨立才有高斯；相依可能會破壞高斯。
- $X_k$ 是**幾何分布（geometric distribution）**：前 $j-1$ 次都買到已經有的，第 $j$ 次才買到新的，
  $$
  \Pr\left[X_k = j\right] = \left(1 - p_k\right)^{j-1} p_k,\quad j = 1, 2, 3, \dots,
  \qquad p_k = \frac{n - (k-1)}{n} = 1 - \frac{k-1}{n}.
  $$
  （還沒有的有 $n - (k-1)$ 種，抽到其中任一種就算成功。）
- $E[X_k] = \frac{1}{p_k}$，$\operatorname{Var}[X_k] = \frac{1 - p_k}{p_k^2}$。

**期望值（`27-28`）**[▶ 16:46](https://youtu.be/9zqCvYZxm_Q?t=1006)：$E[S_n] = \sum_{k=1}^{r_n}\frac{1}{1 - \frac{k-1}{n}}$。把 $\frac{k-1}{n} = 0, \frac{1}{n}, \frac{2}{n}, \dots$ 看成函數 $\frac{1}{1-x}$ 的取樣點，乘上寬度 $\frac{1}{n}$ 就是長方形面積，所以可以用積分上下夾：

$$
n\int_{-1/n}^{r_n/n - 1/n}\frac{dx}{1 - x} \le E\left[S_n\right] = \sum_{k=1}^{r_n}\frac{1}{1 - \frac{k-1}{n}} \le n\int_0^{r_n/n}\frac{dx}{1 - x},
$$

兩邊除以 $n$、令 $n \to \infty$（$\frac{r_n}{n} \to \rho$），都趨近 $\int_0^\rho\frac{dx}{1-x} = \log\frac{1}{1 - \rho}$，所以

$$
\lim_{n \to \infty}\frac{E\left[S_n\right]}{n\log\left[1/(1 - \rho)\right]} = 1.
$$

**變異數**[▶ 18:50](https://youtu.be/9zqCvYZxm_Q?t=1130)：同樣的手法，

$$
\operatorname{Var}\left[S_n\right] = \sum_{k=1}^{r_n}\frac{1 - p_k}{p_k^2} = \sum_{k=1}^{r_n}\frac{\frac{k-1}{n}}{\left(1 - \frac{k-1}{n}\right)^2}
\quad\Longrightarrow\quad
\lim_{n \to \infty}\frac{\operatorname{Var}[S_n]}{n\int_0^\rho\frac{x}{(1-x)^2}dx} = \lim_{n \to \infty}\frac{\operatorname{Var}[S_n]}{n\left[\frac{\rho}{1-\rho} + \log(1 - \rho)\right]} = 1.
$$

（$\int_0^\rho\frac{x}{(1-x)^2}dx = \left[\frac{1}{1-x} + \log(1-x)\right]_0^\rho = \frac{\rho}{1-\rho} + \log(1-\rho)$。）

**驗證 Lyapunov 條件，取 $\delta = 2$（`27-29`）**[▶ 19:20](https://youtu.be/9zqCvYZxm_Q?t=1160)：幾何分布的四階動差 $E\left[X_k^4\right] = \frac{(2 - p_k)(12 - 12p_k + p_k^2)}{p_k^4} \le \frac{24}{p_k^4}$，所以

$$
\sum_{k=1}^{r_n}\frac{E\left[|X_k - E[X_k]|^4\right]}{s_n^4}
\le \sum_{k=1}^{r_n}\frac{E\left[|X_k|^4\right]}{s_n^4}
\le \frac{1}{s_n^4}\sum_{k=1}^{r_n}\frac{24}{p_k^4}
\le \frac{24n}{s_n^4}\int_0^{r_n/n}\frac{dx}{(1-x)^4} \xrightarrow{n \to \infty} 0,
$$

因為分子 $\sim n$，分母 $s_n^4 \sim n^2$。所以

$$
\frac{S_n - n\log\left[1/(1 - \rho)\right]}{\sqrt{n\left[\rho/(1 - \rho) + \log(1 - \rho)\right]}} \Rightarrow N.
$$

（以下**不是逐字稿內容**，是依上面的估計推論的細節：Lyapunov 直接給的是 $\frac{S_n - E[S_n]}{\sqrt{\operatorname{Var}[S_n]}} \Rightarrow N$。把分母換成 $\sqrt{n[\cdots]}$ 沒問題（比值 $\to 1$）；但把分子的 $E[S_n]$ 換成 $n\log\frac{1}{1-\rho}$，需要兩者的差比 $\sqrt{n}$ 小。$E[S_n] \approx n\log\frac{1}{1 - r_n/n}$，所以需要類似 $\sqrt{n}\left(\frac{r_n}{n} - \rho\right) \to 0$ 的條件（例如 $r_n = \lfloor n\rho \rfloor$）；只有 $\frac{r_n}{n} \to \rho$ 時，差可能比 $\sqrt{n}$ 大。）

（以下**不是逐字稿內容**，是補講義第一個不等號的理由：$X_k \ge 0$ 時 $E\left[(X_k - \mu)^4\right] \le E\left[X_k^4\right]$。展開後兩者的差是 $4\mu m_3 - 6\mu^2 m_2 + 3\mu^4$（$m_j = E[X_k^j]$）；由 Cauchy-Schwarz $m_2^2 \le \mu m_3$ 得差 $\ge 4m_2^2 - 6\mu^2 m_2 + 3\mu^4$，這是 $m_2$ 的二次式，判別式 $36\mu^4 - 48\mu^4 < 0$，所以恆正。）

**解讀**【口頭】[▶ 19:51](https://youtu.be/9zqCvYZxm_Q?t=1191)：例如 $\rho = \frac{1}{2}$（要收集一半），期望購買次數 $\approx n\log 2$。老師口頭說「$\log 2$ 大概 $0.6$ 左右，100 種要買 60 次才拿到 50 種不同的」。
（以下**不是逐字稿內容**，是依數值計算的：$\log 2 \approx 0.693$，所以 $n = 100$ 時大約要買 $69$ 次。）
標準差 $\sigma = \sqrt{\operatorname{Var}[S_n]}$，一般估計範圍是「期望值 $\pm\,\sigma$」，而且有了高斯近似還能算出機率。

---

## 4. Lindeberg 成立但 Lyapunov 不成立的反例（`27-30`）

[▶ 21:22](https://youtu.be/9zqCvYZxm_Q?t=1282)

【口頭】舉反例的直覺：讓**二階動差有限、但 $2+\delta$ 階動差爆掉**。二階動差有限（i.i.d.、沒有哪一個占總能量太大比例）⇒ Lindeberg 成立；$2+\delta$ 階爆掉 ⇒ Lyapunov 根本沒辦法算。所以密度大約像 $\frac{1}{x^3}$ 衰減，再乘一個 $\log$ 修正。

**反例**：獨立同分布，密度

$$
f(x) = \frac{c}{x^3\left(\log x\right)^2},\quad x \ge e \approx 2.71828.
$$

- **二階動差有限**（代 $u = \log x$）：
  $$
  \int_e^\infty x^2\cdot\frac{c}{x^3(\log x)^2}\,dx = \int_e^\infty\frac{c}{x(\log x)^2}\,dx = \int_1^\infty\frac{c}{u^2}\,du = c < \infty,
  $$
  所以 Lindeberg 條件成立（老師說前面講過：i.i.d.、有限變異數、沒有哪一個占總能量太大比例）。
- **$2+\delta$ 階動差爆掉**：
  $$
  E\left[|X_1|^{2+\delta}\right] = \int_e^\infty\frac{c}{x^{1-\delta}(\log x)^2}\,dx = c\int_1^\infty\frac{e^{\delta u}}{u^2}\,du = \infty.
  $$
  所以 Lyapunov 條件不成立。【口頭】不管 $\log$ 取幾次方都補不回來。

【口頭】這個例子只是說：Lindeberg 條件剛剛好，Lyapunov 有點 over。但實務上很少碰到；工程上碰到的通常是所有動差都有界的 nice 情形。

（以下**不是逐字稿內容**，是依數值積分推論的：講義寫 $c = \left(e^{-2} - 2\int_2^\infty t^{-1}e^{-t}dt\right)^{-1} \approx 0.0375343$。但括號內的值 $\int_1^\infty\frac{e^{-2u}}{u^2}du = e^{-2} - 2\int_2^\infty\frac{e^{-t}}{t}dt \approx 0.0375343$，取倒數後 $c \approx 26.64$。也就是講義的近似值是 $1/c$，不是 $c$。不影響反例的結論。⚠️ 待確認）

---

## 5. 相依序列：$\alpha$-mixing 與 $m$-dependent

[▶ 23:54](https://youtu.be/9zqCvYZxm_Q?t=1434)

【口頭】工程上會不會碰到相依的觀察值？會。如果總是假設獨立，有些工程情況就用不上；這個小小的延伸能讓研究有更多空間。

### 5.1 定義（`27-31`–`27-32`）

#### Definition（$\alpha$-mixing，`27-31`）[▶ 24:56](https://youtu.be/9zqCvYZxm_Q?t=1496)

隨機變數序列稱為 **$\alpha$-mixing**，若存在非負數列 $\alpha_1, \alpha_2, \dots$，$\lim_{n \to \infty}\alpha_n = 0$，而且

$$
\sup_{k \ge 1}\ \sup_{H \in \mathcal{B}^k,\ G \in \mathcal{B}^\infty}\left|\Pr\left[X_1^k \in H \wedge X_{n+k}^\infty \in G\right] - \Pr\left[X_1^k \in H\right]\Pr\left[X_{n+k}^\infty \in G\right]\right| \le \alpha_n.
$$

（$X_1^k = (X_1, \dots, X_k)$，$X_{n+k}^\infty = (X_{n+k}, X_{n+k+1}, \dots)$。名字來自提出者用的符號 $\alpha$。）

- **操作意義**：前一段 $X_1^k$ 和**隔了 $n$ 之後**的後一段 $X_{n+k}^\infty$ 在 $n$ 大時**近似獨立**。【口頭】今天和明天關係比較近，今天和後天、和下禮拜同一天，相關性越來越弱。獨立時聯合機率 = 機率相乘，差是 $0$；相依時差不是 $0$，但要被 $\alpha_n$ 壓住，而且間隔越遠 $\alpha_n$ 越小。
- **獨立序列**是 $\alpha$-mixing，$\alpha_k = 0$ 對所有 $k$。

#### Definition（$m$-dependent，`27-32`）[▶ 27:59](https://youtu.be/9zqCvYZxm_Q?t=1679)

若只要 $n > m$，$(X_i, \dots, X_{i+k})$ 和 $(X_{i+k+n}, \dots, X_{i+k+n+\ell})$ 就獨立，稱為 **$m$-dependent**。

- 獨立序列是 $0$-dependent。
- $m$-dependent 是 $\alpha$-mixing，$\alpha_n = 0$ 對 $n > m$。

【口頭】$m$-dependent 是比較強的簡化（例如隔兩天就直接獨立），一般不會這麼剛好，但下面的例子顯示它真的會發生。

#### Example 27.7（`27-32`）[▶ 28:59](https://youtu.be/9zqCvYZxm_Q?t=1739)

$Y_1, Y_2, \dots$ i.i.d.，$X_n = f(Y_n, Y_{n+1}, \dots, Y_{n+m})$，$f$ 是 $\mathbb{R}^{m+1}$ 上的 Borel 可測實函數。則 $X_1, X_2, \dots$ 是 stationary 而且 $m$-dependent。

【口頭】實作上的例子：接收端的 buffer 存了過去幾個值，拿 buffer 裡的東西做運算，輸出就是「過去 $m+1$ 個值的函數」。任何實作都是有限記憶，所以雖然相依，其實是 $m$-dependent。寫論文時用這個名詞並引用這本書，人家會覺得你的知識基礎比較廣。

### 5.2 有限狀態 Markov chain 是 $\alpha$-mixing（Example 27.6，`27-33`–`27-36`）

[▶ 30:02](https://youtu.be/9zqCvYZxm_Q?t=1802)

【口頭】語音的 source 基本上用 Markov 模型，影像也用類似的概念。

#### Example 27.6（`27-33`）

$Y_1, Y_2, \dots$ 是**一階、有限狀態、轉移機率都為正**的 Markov chain，初始機率取成讓它 **stationary** 的那一個。

【口頭】名詞：
- **一階（first order）**：只跟前一刻有關（高階可以擴充狀態變成一階）。
- **有限狀態（finite state）**：例如 $Y \in \{-3, -1, 1, 3\}$，四個狀態。
- **轉移機率為正（positive transition probabilities）**：從每個狀態跳到另一個狀態的機率都不是 $0$。
- **初始機率**很重要：取不好就不是 stationary；一定存在一個讓它 stationary 的初始機率。

**聯合機率**（Markov 鏈式拆解，Bayes 拆解後每項只跟前一刻有關）：

$$
\Pr\left[Y_1 = i_1, \dots, Y_k = i_k, Y_{k+n} = j_0, \dots, Y_{k+n+\ell} = j_\ell\right]
= p_{i_1}\, p_{i_1 i_2}\cdots p_{i_{k-1}i_k}\, p_{i_k j_0}^{(n)}\, p_{j_0 j_1}\cdots p_{j_{\ell-1}j_\ell},
$$

其中 $p_{ij} = P_{Y_n | Y_{n-1}}(j | i)$（一步轉移），$p_{ij}^{(n)} = P_{Y_{k+n}|Y_k}(j | i)$ 是 $n$ 步轉移（轉移矩陣的 $n$ 次方）。而如果把兩段當成獨立：

$$
\Pr\left[Y_1 = i_1, \dots, Y_k = i_k\right]\Pr\left[Y_{k+n} = j_0, \dots, Y_{k+n+\ell} = j_\ell\right]
= p_{i_1}\, p_{i_1 i_2}\cdots p_{i_{k-1}i_k}\, p_{j_0}\, p_{j_0 j_1}\cdots p_{j_{\ell-1}j_\ell}.
$$

【口頭】[▶ 34:36](https://youtu.be/9zqCvYZxm_Q?t=2076) 兩個式子**只差中間一項**：$p_{i_k j_0}^{(n)}$（跳 $n$ 次的轉移機率）對 $p_{j_0}$（stationary 機率）。這兩個越接近就越像獨立。抓概念，不要抓數學。

#### Theorem 8.9（`27-34`）[▶ 35:38](https://youtu.be/9zqCvYZxm_Q?t=2138)

**有限狀態、irreducible、aperiodic 的一階 Markov chain** 存在 stationary 分布 $\{\pi_i\}$，使

$$
\left|p_{ij}^{(n)} - \pi_j\right| \le A\rho^n,\qquad A \ge 0,\ 0 \le \rho < 1.
$$

- **aperiodic**：對每個 $j$，集合 $\left\{n \in \mathbb{N} : p_{jj}^{(n)} > 0\right\}$ 的最大公因數是 $1$。
- **irreducible**：對每個 $i, j$，存在某個 $n$ 使 $p_{ij}^{(n)} > 0$。

【口頭】$|p_{ij}^{(n)} - \pi_j|$ **指數遞減**：例如 $\rho = 0.5$，$n = 3$ 時是 $\frac{1}{8}$，$n = 40$ 時是 $2^{-40}$。這告訴我們 Markov chain 是 **asymptotically independent**。例如語音：今天講的話，隔天就「忘了」——除非語音根本不是 Markov。

【口頭】[▶ 37:09](https://youtu.be/9zqCvYZxm_Q?t=2229) 每個假設的意思：
- **有限狀態**：像「有界」——只會出現 $\pm 1, \pm 3$，最大絕對值就是 $3$。要不出現高斯，一定要有無限多種可能。無限狀態時這件事不一定成立。
- **irreducible**（不可約，reduce = 消失）：經過很多次轉移之後，**沒有任何狀態會消失**；每個狀態永遠有正的機率出現（哪怕只有 $0.0001$）。【口頭】高斯是很中性的東西，不排除任何人；用規則把某個族群排除，就不會出現高斯，「只會出現抗議」。
- **aperiodic**（非週期）：沒有週期性的 pattern。例如每隔 $3$ 個就以很大機率再出現 $-1$。把所有 $p_{jj}^{(n)} > 0$ 的 $n$ 抓出來取最大公因數，若是 $2$，就有每隔兩個出現的 pattern；aperiodic 要求它是 $1$——**要夠亂**，才有高斯。【口頭】DNA 研究（bioinformatics）就有 pattern，而那個 pattern 反而是要抓的東西。

#### 證明 Markov chain 是 $\alpha$-mixing（`27-35`–`27-36`）[▶ 44:17](https://youtu.be/9zqCvYZxm_Q?t=2657)

$$
\begin{aligned}
&\left|\Pr\left[Y_1^k \in H \wedge Y_{n+k}^{n+k+\ell} \in G\right] - \Pr\left[Y_1^k \in H\right]\Pr\left[Y_{n+k}^{n+k+\ell} \in G\right]\right| \\
&= \left|\sum_{i_1^k \in H}\sum_{j_0^\ell \in G} p_{i_1}p_{i_1i_2}\cdots p_{i_{k-1}i_k}\left(p_{i_kj_0}^{(n)} - p_{j_0}\right)p_{j_0j_1}\cdots p_{j_{\ell-1}j_\ell}\right| \\
&\le \sum_{i_1^k \in H}\sum_{j_0^\ell \in G} p_{i_1}p_{i_1i_2}\cdots p_{i_{k-1}i_k}\left|p_{i_kj_0}^{(n)} - p_{j_0}\right|p_{j_0j_1}\cdots p_{j_{\ell-1}j_\ell} \\
&\le A\rho^n\sum_{i_1^k \in H}\sum_{j_0^\ell \in G} p_{i_1}p_{i_1i_2}\cdots p_{i_{k-1}i_k}\, p_{j_0j_1}\cdots p_{j_{\ell-1}j_\ell}
\le A\rho^n\sum_{i_1^k \in \mathcal{Y}^k}\sum_{j_0^\ell \in \mathcal{Y}^{\ell+1}} p_{i_1}p_{i_1i_2}\cdots p_{i_{k-1}i_k}\, p_{j_0j_1}\cdots p_{j_{\ell-1}j_\ell} \\
&= A\rho^n\sum_{j_0 \in \mathcal{Y}} 1 = A|\mathcal{Y}|\rho^n.
\end{aligned}
$$

- 第二行：用 stationary（$\Pr[Y_{k+n} = j_0] = p_{j_0}$）並把兩式相減，只剩中間那一項的差。
- 第三行：絕對值放進去（正負不會再互相抵消，所以變大）。
- 第四行：Theorem 8.9；再把 $H, G$ 擴大到所有可能（每項非負，加更多項只會變大）。
- 最後一行【口頭】[▶ 47:19](https://youtu.be/9zqCvYZxm_Q?t=2839)（黑板）：從最後面一個一個加掉，例如 $\sum_{j_2}p_{j_1j_2} = \sum_{j_2}P(j_2 | j_1) = 1$（Kolmogorov 公設：機率總和為 $1$），乘以 $1$ 等於沒做；$\sum_{j_1}p_{j_0j_1} = 1$ 也消掉；前半段 $\sum p_{i_1}p_{i_1i_2}\cdots = 1$ 同理。最後只剩 $\sum_{j_0 \in \mathcal{Y}}1 = |\mathcal{Y}|$（狀態個數，有限）。

上界跟 $k \ge 1$、$\ell \ge 0$、$H$、$G$ 都無關，所以 $Y_1, Y_2, \dots$ 是 $\alpha$-mixing，$\alpha_n = A|\mathcal{Y}|\rho^n$ **指數衰減**。$\blacksquare$

【口頭】[▶ 48:21](https://youtu.be/9zqCvYZxm_Q?t=2901) 學到的事：任何夠亂的（irreducible、aperiodic）Markov chain 都越來越像獨立。工程上碰到的語音、影像大多是這種。

### 5.3 $\alpha$-mixing 序列的中央極限定理（Theorem 27.4，`27-37`）

[▶ 49:55](https://youtu.be/9zqCvYZxm_Q?t=2995)

#### Theorem 27.4

設 $X_1, X_2, \dots$ **零均值、stationary、$\alpha$-mixing**，且 $\alpha_n = O\left(n^{-5}\right)$（$n \to \infty$）。假設 $E\left[X_n^{12}\right] < \infty$。則

1. $\displaystyle\frac{1}{n}\operatorname{Var}\left[S_n\right] \xrightarrow{n \to \infty} \sigma^2 = E\left[X_1^2\right] + 2\sum_{k=1}^{\infty}E\left[X_1X_{1+k}\right]$；
2. $\displaystyle\frac{S_n}{\sigma\sqrt{n}} \Rightarrow N$（等價地 $\frac{S_n}{\sqrt{\operatorname{Var}[S_n]}} \Rightarrow N$）。

講義不給證明。

【口頭】
- 不是零均值也沒關係，減掉均值就好。
- stationary：初始機率要是穩態的那一個，不能一開始 $-1$ 很多、$+1$ 很少。
- $\alpha_n$ 要至少像 $n^{-5}$ 那樣衰減；Markov chain 是 $\rho^n$ 指數衰減，比 $n^{-5}$ 快得多。
- $12$ 階動差有限是**證明需要**的技術條件，說不定定理本身不需要。
- [▶ 51:25](https://youtu.be/9zqCvYZxm_Q?t=3085) $\sigma^2$ 不是傳統的變異數，是一個方便的記號：除了自己對自己的影響 $E[X_1^2]$，還加上**過去所有兩兩之間的影響**（$k = 1$ 是 $X_1, X_2$，$k = 2$ 是 $X_1, X_3$……）；乘以 $2$ 是因為左右兩邊都會互相影響。這才是 Markov 真正看到的「變異數」。

### 5.4 例子：$\pm 1$ 兩狀態 Markov chain（Example 27.8，`27-38`–`27-40`）

[▶ 52:57](https://youtu.be/9zqCvYZxm_Q?t=3177)

**Example 27.8（`27-38`）**：$Y_n$ 是一階有限狀態、轉移機率為正、stationary 的 Markov chain。由 Example 27.6 它是 $\alpha$-mixing，$\alpha_n = A|\mathcal{Y}|\rho^n$；$X_n = Y_n - E[Y_n]$ 也一樣。有限狀態 ⇒ 所有動差有界。所以 Theorem 27.4 成立：

$$
\frac{X_1 + \cdots + X_n}{\sqrt{\operatorname{Var}\left[X_1 + \cdots + X_n\right]}} \Rightarrow N.
$$

**具體化（`27-39`）**[▶ 53:57](https://youtu.be/9zqCvYZxm_Q?t=3237)：通訊送 $Y_n \in \{-1, +1\}$，但前後不獨立：

$$
P_{Y_n|Y_{n-1}}(+1 | -1) = P_{Y_n|Y_{n-1}}(-1 | +1) = \varepsilon
\qquad\text{（換狀態的機率）}.
$$

轉移矩陣做特徵分解（eigen-decomposition）：

$$
\begin{bmatrix} 1 - \varepsilon & \varepsilon \\ \varepsilon & 1 - \varepsilon \end{bmatrix}
= \begin{bmatrix} \frac{1}{\sqrt2} & -\frac{1}{\sqrt2} \\ \frac{1}{\sqrt2} & \frac{1}{\sqrt2} \end{bmatrix}
\begin{bmatrix} 1 & 0 \\ 0 & 1 - 2\varepsilon \end{bmatrix}
\begin{bmatrix} \frac{1}{\sqrt2} & -\frac{1}{\sqrt2} \\ \frac{1}{\sqrt2} & \frac{1}{\sqrt2} \end{bmatrix}^T,
$$

所以

$$
\begin{bmatrix} 1 - \varepsilon & \varepsilon \\ \varepsilon & 1 - \varepsilon \end{bmatrix}^n
= \begin{bmatrix} \frac{1}{2} + \frac{1}{2}(1 - 2\varepsilon)^n & \frac{1}{2} - \frac{1}{2}(1 - 2\varepsilon)^n \\ \frac{1}{2} - \frac{1}{2}(1 - 2\varepsilon)^n & \frac{1}{2} + \frac{1}{2}(1 - 2\varepsilon)^n \end{bmatrix},
$$

stationary 分布是 $\left(\frac{1}{2}, \frac{1}{2}\right)$，$Y_1, Y_2, \dots$ 是 $\alpha$-mixing，$\alpha_n = 2\cdot\frac{1}{2}|1 - 2\varepsilon|^n = |1 - 2\varepsilon|^n$。

【口頭】[▶ 54:27](https://youtu.be/9zqCvYZxm_Q?t=3267) 隨機（stochastic）轉移矩陣一定有特徵值 $1$，其他都比 $1$ 小。$n$ 次轉移後特徵值變 $n$ 次方：$1^n = 1$ 不會消失，$(1 - 2\varepsilon)^n$ 慢慢消失。**決定收斂速度（$\rho$）的，是「不是 $1$ 的最大特徵值」**：它越小越接近獨立；它越大（例如 $0.99$）關聯就越強。線性代數的東西在這裡是有用的。

**極限變異數（`27-40`）**[▶ 55:58](https://youtu.be/9zqCvYZxm_Q?t=3358)：$E[Y_1^2] = 1$，$E\left[Y_1Y_{1+k}\right] = \sum_{y_1}\sum_{y_{1+k}}y_1y_{1+k}P_{Y_{1+k}|Y_1}(y_{1+k}|y_1)\cdot\frac{1}{2} = (1 - 2\varepsilon)^k$，所以

$$
\frac{\operatorname{Var}\left[Y_1 + \cdots + Y_n\right]}{n} \xrightarrow{n \to \infty} 1 + 2\sum_{k=1}^{\infty}(1 - 2\varepsilon)^k = 1 + \frac{2(1 - 2\varepsilon)}{2\varepsilon} = \frac{1}{\varepsilon} - 1,
\qquad
\frac{Y_1 + \cdots + Y_n}{\sqrt{n\left(\frac{1}{\varepsilon} - 1\right)}} \Rightarrow N.
$$

【口頭】[▶ 56:30](https://youtu.be/9zqCvYZxm_Q?t=3390) 解讀 $\varepsilon$（換狀態的機率）：
- $\varepsilon = \frac{1}{2}$：$\frac{1}{\varepsilon} - 1 = 1$，跟獨立一樣，幾乎不用額外正規化。
- $\varepsilon = 0.01$：$\frac{1}{\varepsilon} - 1 = 99$，$Y_1 + \cdots + Y_n$ 要除以 $\sqrt{99n}$ 才是標準常態。因為很少換狀態，一直是 $+1$（或一直 $-1$）往同一個方向累積，和會衝得很大；常常換狀態的話 $+1$、$-1$ 會互相抵消。
- 反過來，如果觀察到和常常很大，就表示 $\varepsilon$ 很小、相關性很強。

【口頭】[▶ 58:03](https://youtu.be/9zqCvYZxm_Q?t=3483) 期末報告（老師提醒 1 月 8 日一定要報告）希望看到這類討論：論文作者不一定會討論的東西，從工程、應用的角度去解讀。

---

## 6. 無窮可分分布：動機與定義（`28-1`–`28-3`）

[▶ 59:05](https://youtu.be/9zqCvYZxm_Q?t=3545)

【口頭】大家都以為和會趨近高斯，但不一定。自然界最常見的兩個極限律（limiting law）：**Poisson** 和**高斯**。它們都有「可以無限累加、無限切割」的性質：

- 獨立高斯 + 獨立高斯 = 高斯。
- Poisson：銀行每單位時間來的顧客數（各人獨立決定何時來）是 Poisson；只看男生、只看女生，各自也是 Poisson，期望值相加（例如男生 $2$、女生 $1$，合起來 $3$）。
- **Cauchy** + Cauchy 也還是 Cauchy。

問題是：除了高斯、Poisson、Cauchy，自然界獨立小現象累加，還能產生哪些分布？能不能描述**所有的可能**？

#### 兩個已知的極限律（`28-1`）[▶ 1:02:07](https://youtu.be/9zqCvYZxm_Q?t=3727)

- **Theorem 23.2（Poisson 極限）**：$Z_{n,1}, \dots, Z_{n,r_n}$ 獨立，$\Pr[Z_{n,k} = 1] = p_{n,k}$、$\Pr[Z_{n,k} = 0] = 1 - p_{n,k}$。若 (i) $\lim_n\sum_{k=1}^{r_n}p_{n,k} = \lambda$、(ii) $\lim_n\max_{1 \le k \le r_n}p_{n,k} = 0$，則 $\Pr\left[\sum_{k=1}^{r_n}Z_{n,k} = i\right] \to e^{-\lambda}\frac{\lambda^i}{i!}$。
  【口頭】(ii) 就像高斯：沒有任何一個小現象 dominate；(i) 像總能量是定值。
- **Theorem 27.2（Lindeberg）**：獨立零均值陣列，Lindeberg 條件對所有 $\varepsilon > 0$ 成立 ⇒ $\frac{S_n}{s_n} \Rightarrow N$。

**問題（`28-2`）**：獨立三角陣列的和，所有可能的極限律是哪一類？

#### Definition（Infinitely divisible，`28-3`）[▶ 1:03:38](https://youtu.be/9zqCvYZxm_Q?t=3818)

分布 $F$ 稱為**無窮可分（infinitely divisible）**，若對每個 $n$，存在分布函數 $F_n$ 使 $F$ 是 $F_n$ 的 $n$ 重摺積（convolution）：$F = \underbrace{F_n * \cdots * F_n}_{n \text{ 個}}$。

（也就是：$Y$ 可以寫成 $n$ 個 i.i.d. 碎片的和，對每個 $n$ 都可以。）

**答案（`28-3`）**：獨立三角陣列和的所有可能極限律，正好就是無窮可分分布這一類。

【口頭】[▶ 1:04:40](https://youtu.be/9zqCvYZxm_Q?t=3880) 在時域（分布）做摺積很難處理；學通訊的人會轉到頻域，摺積變相乘——也就是特徵函數：$\varphi_Y(t) = E\left[e^{it(X_1 + \cdots + X_n)}\right] = \prod_i\varphi_{X_i}(t)$。所以通訊和機率其實很像，都用特徵函數（頻譜）描述訊號。

---

## 7. Canonical representation：Theorem 28.1、28.2

### 7.1 定理敘述與為什麼長這樣（`28-4`–`28-5`）

[▶ 1:06:14](https://youtu.be/9zqCvYZxm_Q?t=3974)

#### Theorem 28.1（`28-4`）

對任意**有限（非負）測度** $\mu$（不一定是機率測度），

$$
\varphi(t) = \exp\left\{\int_{\mathbb{R}}\left(e^{itx} - 1 - itx\right)\frac{1}{x^2}\,\mu(dx)\right\}
$$

是一個**無窮可分分布**的特徵函數，這個分布的**均值是 $0$、變異數是 $\mu(\mathbb{R})$**。

- $\mu$ 稱為 **canonical measure**；上面的 $\exp\{\cdots\}$ 稱為（零均值、有限變異數的）無窮可分分布的 **canonical representation**。
- 被積函數在 $x = 0$ 取極限值 $-\frac{t^2}{2}$（見 Example 28.1）。

【口頭】為什麼長這樣？
1. $e^{itx} - 1 - itx$ 是 $e^{itx}$ 的 Taylor 展開減掉到一次項。
2. **代 $t = 0$**：$e^0 - 1 - 0 = 0$，積分是 $0$，$\exp(0) = 1$，所以 $\varphi(0) = 1$。
3. **在 $t = 0$ 附近連續**（老師先說 absolutely continuous，隨即改口應該是 uniformly continuous；依第 09 集 Corollary 1，要的是極限函數在 $0$ 連續）。
4. **無窮可分是一眼看出的**：要 $\varphi = \psi_n^n$，只要把 $\mu$ 換成 $\frac{\mu}{n}$（指數裡乘 $\frac{1}{n}$）；$\psi_n$ 一樣在 $0$ 是 $1$、一樣連續，所以還是特徵函數。
5. Canon 是宗教上的「基本教義」，比 fundamental 還強烈；canonical representation 表示所有極限律都可以寫成這個樣子。
6. 從傅立葉的角度：一堆訊號一直自己跟自己做摺積，無限多次之後頻譜就長這樣（只是實作上很少做無限次摺積）。

#### Theorem 28.2（`28-4`）[▶ 1:11:18](https://youtu.be/9zqCvYZxm_Q?t=4278)

每一個**零均值、有限變異數**的無窮可分分布，都是某個獨立三角陣列 $S_n = X_{n,1} + \cdots + X_{n,r_n}$ 的極限律，而且這個陣列滿足：

1. $E\left[X_{n,k}\right] = 0$；
2. $\lim_{n \to \infty}\max_{1 \le k \le r_n}E\left[X_{n,k}^2\right] = 0$；
3. $\sup_{n \ge 1}s_n^2 < \infty$，$s_n^2 = \sum_{k=1}^{r_n}E\left[X_{n,k}^2\right]$。

【口頭】三個條件的意思：(1) 先把期望值調成 $0$；(2) **正規化後任何一個的能量占比都趨近 $0$**（沒有人 dominate）；(3) **正規化後的總能量有限**（例如「總能量 1 瓦，一直無限切割」）——如果封閉空間裡總能量一直變大，就不會是這些極限律。

#### 為什麼要三角陣列？Theorem 27.2 是特例（`28-5`）[▶ 1:12:49](https://youtu.be/9zqCvYZxm_Q?t=4369)

【口頭】原本的 CLT 是 $\frac{X_1 + \cdots + X_n}{\sigma\sqrt{n}}$，每個 $n$ 要除的量不一樣，所以要用三角陣列來寫：

$$
X_{1,1} = \frac{X_1}{\sigma\sqrt1};\quad
X_{2,1} = \frac{X_1}{\sigma\sqrt2},\ X_{2,2} = \frac{X_2}{\sigma\sqrt2};\quad
X_{3,1} = \frac{X_1}{\sigma\sqrt3},\ X_{3,2} = \frac{X_2}{\sigma\sqrt3},\ X_{3,3} = \frac{X_3}{\sigma\sqrt3};\ \dots
$$

i.i.d. 時：$E[X_{n,k}] = 0$；$E[X_{n,k}^2] = \frac{E[X_k^2]}{\sigma^2 n} = \frac{1}{n} \to 0$；$s_n^2 = 1$，三個條件都成立。

一般地（`28-5`），令 $\tilde{X}_{n,k} = \frac{X_{n,k}}{s_n}$（$X_{n,k}$、$s_n$ 是 Theorem 27.2 的），則 $\tilde{S}_n = \frac{S_n}{s_n}$，且

1. $E[\tilde{X}_{n,k}] = 0$；
2. $\max_k E[\tilde{X}_{n,k}^2] = \max_k\frac{E[X_{n,k}^2]}{s_n^2} \to 0$（Lindeberg 條件下成立，這就是「變異數一致地漸近可忽略」）；
3. $\tilde{s}_n^2 = \sum_k\frac{E[X_{n,k}^2]}{s_n^2} = 1$。

所以 Theorem 27.2 是 Theorem 28.2 考慮的情形中的特例。

【口頭】[▶ 1:17:59](https://youtu.be/9zqCvYZxm_Q?t=4679) 兩個定理合起來：28.1 說「特徵函數長這樣 ⇒ 無窮可分」；28.2 說「無窮可分 ⇒ 是極限律」。再加上 28.3（逆向）就確定：**所有極限律都找到了，用頻譜就能描述**。實作上不會混到無限多個訊號，但資料分析會（幾十萬、幾百萬筆資料疊加）。

### 7.2 單點測度：原點 ⇒ 高斯，非原點 ⇒ Poisson（Example 28.1、28.2，`28-6`–`28-7`）

#### Example 28.1（`28-6`）：$\mu$ 是原點的單點質量，$\mu\{0\} = \sigma^2$ [▶ 1:20:02](https://youtu.be/9zqCvYZxm_Q?t=4802)

【口頭】**point mass（單點質量）**：只有包含 $0$ 這一點的集合量出來是 $\sigma^2$，不包含 $0$ 的集合（例如 $[-1, -0.5]$、$[1, 20]$）量出來都是 $0$。

只要代 $x \to 0$ 這一點。這時 $\frac{e^{itx} - 1 - itx}{x^2}$ 是 $\frac{0}{0}$，用兩次 L'Hôpital：

$$
\begin{aligned}
\varphi(t)
&= \exp\left\{\sigma^2\lim_{x \to 0}\frac{e^{itx} - 1 - itx}{x^2}\right\}
= \exp\left\{\sigma^2\lim_{x \to 0}\frac{ite^{itx} - it}{2x}\right\}
= \exp\left\{\sigma^2\lim_{x \to 0}\frac{(it)^2e^{itx}}{2}\right\}
= \exp\left\{-\frac{\sigma^2t^2}{2}\right\}.
\end{aligned}
$$

這是 $N(0, \sigma^2)$ 的特徵函數。所以零均值常態（變異數 $\sigma^2 = \mu(\mathbb{R})$）是無窮可分的。

【口頭】[▶ 1:21:32](https://youtu.be/9zqCvYZxm_Q?t=4892) 為什麼分母要 $x^2$？因為分子在 $x = 0$ 附近是 $O(x^2)$（Taylor 展開到一次項，誤差是二次），除以 $x^2$ 在原點才有不為 $0$ 的值；否則原點那一點會量出 $0$。

#### Example 28.2（`28-7`）：$\mu$ 是某個 $x \ne 0$ 的單點質量 $\lambda x^2$ [▶ 1:26:13](https://youtu.be/9zqCvYZxm_Q?t=5173)

$$
\varphi(t) = \exp\left\{\left(e^{itx} - 1 - itx\right)\frac{1}{x^2}\cdot\lambda x^2\right\} = \exp\left\{\lambda\left(e^{itx} - 1 - itx\right)\right\},
$$

這是 $x\left(Z_\lambda - \lambda\right)$ 的特徵函數，$Z_\lambda$ 是均值 $\lambda$ 的 Poisson。

- $x(Z_\lambda - \lambda)$ 的變異數是 $\lambda x^2 = \mu(\mathbb{R})$。
- 對任何 $n$，它的 cdf 是 $F_n$ 的 $n$ 重摺積，$F_n$ 是 $x\left(Z_{\lambda/n} - \frac{\lambda}{n}\right)$ 的 cdf。

【口頭】例如 $x = 3$、$\mu\{3\} = 9\lambda$。Poisson 本來取值 $0, 1, 2, \dots$、期望值 $\lambda$，減掉 $\lambda$ 變零均值，再乘上 $x$。點選得越遠，$\lambda = \frac{\mu\{x\}}{x^2}$ 就要除以越多。
（⚠️ 逐字稿此處說「如果 $x$ 選 6，要除以 16」；依 $\lambda = \mu\{x\}/x^2$，$x = 6$ 應除以 $36$（除以 $16$ 對應 $x = 4$）。）

**高斯和 Poisson 的差別**：canonical measure 都是單點；**在原點 ⇒ 高斯**，**不在原點 ⇒ Poisson**。

#### 多個點 ⇒ 高斯與 Poisson 的混合 [▶ 1:28:49](https://youtu.be/9zqCvYZxm_Q?t=5329)

【口頭】例如 $\mu\{0\} = 2$、$\mu\{3\} = 18$（兩個 point mass）。積分變成兩點的和，指數上的和 = 底數的乘積：

$$
\varphi(t) = \exp\left\{2\cdot\left(-\frac{t^2}{2}\right)\right\}\cdot\exp\left\{\frac{18}{9}\left(e^{3it} - 1 - 3it\right)\right\},
$$

就是兩個特徵函數相乘 ⇒ 時域上是「一個高斯 $X$ + 一個（平移、放大的）Poisson $3(Z_2 - 2)$」的獨立和。三個點就是一個高斯加兩個 Poisson，依權重混合。

【口頭】[▶ 1:31:27](https://youtu.be/9zqCvYZxm_Q?t=5487) 任何連續的 $\mu$ 都可以用 point mass 逼近（$[0, 1)$ 的量全部放到 $0$、$[1, 2)$ 的放到 $1$……切得越來越細）。所以**所有的極限律都是高斯和好多好多 Poisson 的混合**——這兩個是極限律的「基本元素」。

### 7.3 Theorem 28.1 的證明（`28-8`–`28-13`）

[▶ 1:32:31](https://youtu.be/9zqCvYZxm_Q?t=5551)

【口頭】要證四件事：(a) $\varphi$ 是特徵函數；(b) 均值 $0$；(c) 變異數 $\mu(\mathbb{R})$；(d) 無窮可分。一件一件來。

#### (a) $\varphi$ 是特徵函數（`28-8`–`28-10`）

1. **離散化**：對有限測度 $\mu$，定義新測度 $\mu_k$：在 $j2^{-k}$ 放點質量 $\mu\left(j2^{-k}, (j+1)2^{-k}\right]$，$j = 0, \pm1, \pm2, \dots, \pm2^{2k}$。則 $\mu_k$ **vaguely** 收斂到 $\mu$。（**有限**是關鍵：無限測度可能某一格量出無限大，就沒辦法放到一點上。）
   【口頭】[▶ 1:34:35](https://youtu.be/9zqCvYZxm_Q?t=5675) 例如 $k = 3$：$j$ 從 $-64$ 到 $64$，共 $129$ 個點（$64 + 64 + $ 原點）；每一格 $(j/8, (j+1)/8]$ 的量（例如 $3$、$2.9$）全部放到左端點。範圍 $\pm 2^{2k}2^{-k} = \pm 2^k$ 以外不看。
2. **Lemma（`28-8`）**：若 $\mu_n \xrightarrow{v} \mu$ 且 $\sup_n\mu_n(\mathbb{R}) < \infty$，則對每個**在 $|x| \to \infty$ 時趨近 $0$ 的連續實函數** $f$，$\int f\,d\mu_n \to \int f\,d\mu$。
   套用到 $f(x) = \left(e^{itx} - 1 - itx\right)\frac{1}{x^2}$，得 $\varphi_k(t) \to \varphi(t)$，其中 $\varphi_k$ 是把 $\mu$ 換成 $\mu_k$ 的版本。
   【講義補充】（`28-9`）這就是**為什麼要放 $\frac{1}{x^2}$**：Lemma 需要 $f(x) \to 0$（$|x| \to \infty$）。
   【口頭】[▶ 1:39:45](https://youtu.be/9zqCvYZxm_Q?t=5985) 由帶餘項的 Taylor 展開，$\left|e^{itx} - 1 - itx\right| \le \min\left\{\frac{(tx)^2}{2}, 2|tx|\right\}$（第 09 集的三顆星不等式，$n = 1$），除以 $x^2$ 之後在原點是 $O(1)$（有界），在無窮遠 $\le \frac{2|t|}{|x|} \to 0$。
3. **每個 $\varphi_k$ 是特徵函數**（`28-9`–`28-10`）：由 Example 28.1、28.2，單點有限測度（在 $0$ 或不在 $0$）給出某個隨機變數的特徵函數，而且二階動差等於那一點的測度值。多點的有限測度是單點測度的和，所以 $\varphi_k$ 是很多特徵函數的乘積（獨立和），本身也是特徵函數；它的二階動差是各個二階動差的和。
4. **極限也是特徵函數**：極限 $\varphi(t)$ 顯然在 $t = 0$ 連續，由第 09 集的 **Corollary 1**（`26-52`：特徵函數序列逐點收斂到 $g$ 且 $g$ 在 $0$ 連續 ⇒ $g$ 是某個機率測度的特徵函數），$\varphi$ 是特徵函數。

【口頭】[▶ 1:42:51](https://youtu.be/9zqCvYZxm_Q?t=6171) 老師說這部分其實有點囉嗦——特徵函數只要兩個條件（$\varphi(0) = 1$、在 $0$ 連續），直接驗也可以。但這樣切割的好處是讓我們學到：很多極限律都只是高斯和 Poisson 的組合。
（以下**不是逐字稿內容**，是依 Bochner 定理推論的：單靠「$\varphi(0) = 1$、在 $0$ 連續」**不足以**保證一個函數是特徵函數，還需要正半定（positive definite）。Corollary 1 只要求極限在 $0$ 連續，是因為前提已經是「合法特徵函數 $\varphi_k$ 的逐點極限」。所以把 $\mu$ 離散化成「高斯 × Poisson」的步驟其實是必要的，不只是為了直覺。）

#### (b)(c) 均值 $0$、變異數 $\mu(\mathbb{R})$（`28-11`–`28-12`）[▶ 1:43:22](https://youtu.be/9zqCvYZxm_Q?t=6202)

1. **先證二階動差有限**：用 **Theorem 25.11**（第 08 集：$X_n \Rightarrow X$ ⇒ $E|X| \le \liminf E|X_n|$）。$\mu_k$ 是點質量測度，對應的隨機變數 $X_k$ 均值 $0$、$E[X_k^2] = \mu_k(\mathbb{R})$。所以
   $$
   E\left[X^2\right] \le \liminf_{k \to \infty}E\left[X_k^2\right] \le \sup_{k \ge 1}\mu_k(\mathbb{R}) \le \mu(\mathbb{R}) < \infty.
   $$
   （最後一個 $\le$ 依 $\mu_k$ 的定義：只是把每一格的量搬到一點，而且 $\pm 2^k$ 以外的丟掉，總量不會超過 $\mu(\mathbb{R})$。）
   （以下**不是逐字稿內容**，是補一個細節：講義引用的 Theorem 25.11 是對 $E|X|$ 寫的；這裡套在 $X_k^2 \Rightarrow X^2$ 上，$X_k^2 \Rightarrow X^2$ 由 Mapping theorem 得到。）
2. **有限動差 ⇒ 可微**：第 09 集的 Lemma——$E|X|^n < \infty$ ⇒ $\varphi^{(n)}(0) = i^nE[X^n]$。所以可以微分兩次。
3. **一次微分**（指數函數微分後保留原函數）：
   $$
   i\cdot\text{mean} = \varphi'(0) = \left.\int\left(ixe^{itx} - ix\right)\frac{1}{x^2}\,\mu(dx)\cdot\exp\left\{\int\left(e^{itx} - 1 - itx\right)\frac{1}{x^2}\,\mu(dx)\right\}\right|_{t=0} = 0,
   $$
   因為 $t = 0$ 時 $ix - ix = 0$。所以均值是 $0$。
4. **二次微分**：
   $$
   \begin{aligned}
   i^2\cdot(\text{2nd moment}) = \varphi''(0)
   &= \left.\left[\int (ix)^2e^{itx}\frac{1}{x^2}\,\mu(dx) + \left(\int\left(ixe^{itx} - ix\right)\frac{1}{x^2}\,\mu(dx)\right)^2\right]\exp\left\{\cdots\right\}\right|_{t=0} \\
   &= -\int_{\mathbb{R}}\mu(dx) = -\mu(\mathbb{R}).
   \end{aligned}
   $$
   所以二階動差（= 變異數，因為均值是 $0$）是 $\mu(\mathbb{R})$。

【口頭】要讓均值不是 $0$，就要改這個形式（下次會看到其他形式）。

#### (d) 無窮可分（`28-13`）[▶ 1:49:03](https://youtu.be/9zqCvYZxm_Q?t=6543)

令 $\mu_n = \frac{\mu}{n}$、$\psi_n(t) = \exp\left\{\int\left(e^{itx} - 1 - itx\right)\frac{1}{x^2}\,\mu_n(dx)\right\}$。由 (a)，$\psi_n$ 也是特徵函數，而且 $\varphi(t) = \left[\psi_n(t)\right]^n$。所以 $\varphi$ 對應的分布無窮可分。$\blacksquare$

【口頭】例如某一格量出 $3.2$，切成 $n$ 份就是每份 $\frac{3.2}{n}$。單點的話就是高度變小：高斯 $\sigma^2$ 切兩半是兩個 $\frac{\sigma^2}{2}$ 的高斯（都在原點）；Poisson 也一樣在同一點切。

### 7.4 Theorem 28.2 的證明（`28-14`–`28-15`）

[▶ 1:51:07](https://youtu.be/9zqCvYZxm_Q?t=6667)

#### Claim（`28-14`）：若 $X \perp Y$ 且 $E\left[(X + Y)^2\right] < \infty$，則 $E[X^2] < \infty$、$E[Y^2] < \infty$。

**證明**（反證法）：

1. 對任何 $x$，$|Y| \le |x| + |x + Y|$，所以 $E|Y| \le |x| + E|x + Y|$。若 $E|Y| = \infty$，則對每個 $x$ 都有 $E|x + Y| = \infty$，因此（$X$ 和 $Y$ 獨立，先固定 $X = x$ 再對 $x$ 積分）$E|X + Y| = \infty$，和 $E[(X + Y)^2] < \infty$ 矛盾。同理 $E|X| < \infty$。
2. 由 $x^2 + y^2 \le (x + y)^2 + 2|x||y|$ 與獨立性：
   $$
   E\left[X^2\right] + E\left[Y^2\right] \le E\left[(X + Y)^2\right] + 2E|X|\,E|Y| < \infty.
   $$
   $\blacksquare$

【口頭】很合理：加起來能量有限，個別不可能爆掉。數學上還是要證一下。

#### 主證明（`28-15`）[▶ 1:53:45](https://youtu.be/9zqCvYZxm_Q?t=6825)

設 $F$ 是零均值、變異數 $\sigma^2 < \infty$ 的無窮可分分布，$F$ 是 $F_n$ 的 $n$ 重摺積。由 Claim（重複使用），$F_n$ 有有限的均值和變異數。在「有限」之下可以放心推：

1. $n \times (F_n$ 的變異數$) = F$ 的變異數 ⇒ $F_n$ 的變異數是 $\frac{\sigma^2}{n}$；
2. $n \times (F_n$ 的均值$) = F$ 的均值 ⇒ $F_n$ 的均值是 $0$。

取 $r_n = n$，$X_{n,1}, \dots, X_{n,n}$ i.i.d.、分布 $F_n$。則

$$
E\left[X_{n,k}\right] = 0,\qquad \max_{1 \le k \le n}E\left[X_{n,k}^2\right] = \frac{\sigma^2}{n} \to 0,\qquad s_n^2 = \sum_{k=1}^{n}\frac{\sigma^2}{n} = \sigma^2 < \infty,
$$

三個條件都成立，而 $S_n = X_{n,1} + \cdots + X_{n,n}$ 的分布每一個 $n$ 都正好是 $F$，當然以 $F$ 為極限律。$\blacksquare$

【口頭】[▶ 1:54:45](https://youtu.be/9zqCvYZxm_Q?t=6885) 定理只要求「存在某一個」三角陣列，所以用 $\frac{1}{n}$ 切割就切完了。

---

## 8. Theorem 28.3（逆定理）與證明的前半（`28-16`–`28-19`）

[▶ 1:55:15](https://youtu.be/9zqCvYZxm_Q?t=6915)

#### Theorem 28.3（`28-16`）

若 $F$ 是獨立三角陣列 $S_n = X_{n,1} + \cdots + X_{n,r_n}$ 的極限律，而陣列滿足 28.2 的三個條件（零均值、$\max_k E[X_{n,k}^2] \to 0$、$\sup_n s_n^2 < \infty$），則 $F$ 的特徵函數一定可以寫成

$$
\varphi(t) = \exp\left\{\int_{\mathbb{R}}\left(e^{itx} - 1 - itx\right)\frac{1}{x^2}\,\mu(dx)\right\}
$$

（對某個有限測度 $\mu$）。

#### 總結（`28-17`）[▶ 1:56:46](https://youtu.be/9zqCvYZxm_Q?t=7006)

對滿足三個條件的獨立三角陣列：

$$
F \text{ 是 } S_n \text{ 的極限律} \iff F \text{ 的特徵函數是 canonical representation（某個有限測度 } \mu\text{）}.
$$

【口頭】這三個條件是**做資料分析時非常重要的基本條件**：不可以讓任何一筆資料的能量（二階動差）在總能量中占太大比例，才會有極限出來、才會有高斯。我們在高斯也學過同樣的事（Lindeberg 條件的逆定理）。只有寫成這個形式的，才是無限多資料累加時看得到的極限律。

#### 證明的前半（`28-18`–`28-19`）[▶ 1:57:49](https://youtu.be/9zqCvYZxm_Q?t=7069)

【口頭】證明很像高斯 CLT 的證明：用 Taylor 展開與上界、用到 Lindeberg 條件的樣子。重點是 $\mu$ 是我們**挑出來的某一個**（some），不是任意一個。

**Step 1：定義 $\theta$ 並估計大小（`28-18`）**：令 $\theta_{n,k}(t) = \varphi_{X_{n,k}}(t) - 1$（可以看成 Taylor 展開扣掉第 $0$ 項）。因為 $E[X_{n,k}] = 0$，一次項不見了，直接用二次項上界（三顆星不等式 $n = 1$：$|e^{ix} - 1 - ix| \le \frac{x^2}{2}$）：

$$
\left|\theta_{n,k}(t)\right| = \left|\varphi_{X_{n,k}}(t) - 1\right| \le \frac{1}{2}t^2E\left[X_{n,k}^2\right].
$$

【口頭】[▶ 1:59:50](https://youtu.be/9zqCvYZxm_Q?t=7190) 原本應該是 $\varphi - 1 - it\,E[X]$，但 $E[X] = 0$，所以那項消失，直接用二次項壓住。

於是條件 2、3 分別給出

$$
\lim_{n \to \infty}\max_{1 \le k \le r_n}\left|\theta_{n,k}(t)\right| \le \frac{1}{2}t^2\lim_{n \to \infty}\max_{1 \le k \le r_n}E\left[X_{n,k}^2\right] = 0,
\qquad
\sup_{n \ge 1}\sum_{k=1}^{r_n}\left|\theta_{n,k}(t)\right| \le \frac{1}{2}t^2\sup_{n \ge 1}\sum_{k=1}^{r_n}E\left[X_{n,k}^2\right] < \infty.
$$

**Step 2：把乘積換成指數（`28-19`）**[▶ 2:01:54](https://youtu.be/9zqCvYZxm_Q?t=7314)：獨立和的特徵函數是乘積 $\prod_k\varphi_{X_{n,k}}(t)$，但 canonical representation 要的是 $\exp\{\cdots\}$。要證兩者很接近：

$$
\begin{aligned}
\left|\prod_{k=1}^{r_n}\varphi_{X_{n,k}}(t) - \exp\left\{\sum_{k=1}^{r_n}\left(\varphi_{X_{n,k}}(t) - 1\right)\right\}\right|
&= \left|\prod_{k=1}^{r_n}\varphi_{X_{n,k}}(t) - \prod_{k=1}^{r_n}\exp\left\{\varphi_{X_{n,k}}(t) - 1\right\}\right| \\
&\le \sum_{k=1}^{r_n}\left|\varphi_{X_{n,k}}(t) - \exp\left\{\varphi_{X_{n,k}}(t) - 1\right\}\right|
= \sum_{k=1}^{r_n}\left|1 + \theta_{n,k}(t) - e^{\theta_{n,k}(t)}\right| \\
&\le \sum_{k=1}^{r_n}\left|\theta_{n,k}(t)\right|^2e^{|\theta_{n,k}(t)|}
\le e^{t^2s_n^2/2}\sum_{k=1}^{r_n}\left|\theta_{n,k}(t)\right|^2 \\
&\le e^{t^2s_n^2/2}\left(\max_{1 \le k \le r_n}\left|\theta_{n,k}(t)\right|\right)\sum_{k=1}^{r_n}\left|\theta_{n,k}(t)\right| \xrightarrow{n \to \infty} 0.
\end{aligned}
$$

逐步說明：

- **第一個 $\le$**【口頭】[▶ 2:02:56](https://youtu.be/9zqCvYZxm_Q?t=7376)：複數不等式——若 $|z_k| \le 1$、$|w_k| \le 1$，則 $\left|\prod z_k - \prod w_k\right| \le \sum|z_k - w_k|$（老師說之前證明時用過，很鬆但很簡單）。要檢查兩邊的模都 $\le 1$：
  - $|\varphi_{X_{n,k}}(t)| \le 1$：特徵函數在單位圓內。
  - $\left|\exp\{\varphi_{X_{n,k}} - 1\}\right| \le 1$：【口頭】[▶ 2:03:57](https://youtu.be/9zqCvYZxm_Q?t=7437) $\varphi$ 在單位圓內，減 $1$ 等於整個往左平移，實部一定 $\le 0$，寫成 $\varphi - 1 = -a + jb$（$a \ge 0$），則 $|e^{-a + jb}| = e^{-a} \le 1$。
- **第二個 $\le$**：複數 $z$ 的不等式
  $$
  \left|e^z - 1 - z\right| \le |z|^2\sum_{k=2}^{\infty}\frac{|z|^{k-2}}{k!} \le |z|^2\sum_{k=2}^{\infty}\frac{|z|^{k-2}}{(k-2)!} = |z|^2e^{|z|}.
  $$
- **第三個 $\le$**：$|\theta_{n,k}| \le \frac{1}{2}t^2E[X_{n,k}^2] \le \frac{1}{2}t^2s_n^2$（個別一定比總和小）。這是很鬆的上界。
- **最後**：$|\theta|^2$ 不知道怎麼壓，就拆成「最大值 × 總和」。最大值 $\to 0$（條件 2），總和有界（條件 3），$e^{t^2s_n^2/2}$ 也有界（條件 3），乘起來 $\to 0$。

【口頭】[▶ 2:07:03](https://youtu.be/9zqCvYZxm_Q?t=7623) **三個條件全部用到了**：有這三個條件，才能把特徵函數的連乘轉成指數形式。這是獨立性得到的結果。所以

$$
\varphi(t) = \lim_{n \to \infty}\varphi_{S_n}(t) = \lim_{n \to \infty}\exp\left\{\sum_{k=1}^{r_n}\left(\varphi_{X_{n,k}}(t) - 1\right)\right\}.
$$

【口頭】[▶ 2:08:04](https://youtu.be/9zqCvYZxm_Q?t=7684) 第一步成功了：極限的特徵函數已經是 $\exp\{\cdots\}$，但裡面還不是 canonical 的形式。下次要定義那個 canonical measure，再用 Helly 定理一步一步證完。

【講義補充】（`28-20`–`28-22`，課堂留到下次）接下來的步驟：令 $F_{n,k}$ 是 $X_{n,k}$ 的 cdf，利用 $E[X_{n,k}] = 0$，
$$
\sum_{k=1}^{r_n}\left(\varphi_{X_{n,k}}(t) - 1\right) = \sum_{k=1}^{r_n}\int\left(e^{itx} - 1 - itx\right)dF_{n,k}(x) = \int\left(e^{itx} - 1 - itx\right)\frac{1}{x^2}\,\mu_n(dx),
\qquad
\mu_n(-\infty, x] = \sum_{k=1}^{r_n}\int_{-\infty}^{x}y^2\,dF_{n,k}(y),
$$
$\mu_n(\mathbb{R}) = s_n^2$ 一致有界；再用「有限測度版的 Helly 定理」取 vaguely 收斂的子序列 $\mu_{n_j} \xrightarrow{v} \mu$，配合 `28-8` 的 Lemma 得 $\varphi(t) = \exp\left\{\int\left(e^{itx} - 1 - itx\right)\frac{1}{x^2}\,\mu(dx)\right\}$。

【口頭】[▶ 2:08:35](https://youtu.be/9zqCvYZxm_Q?t=7715) 這個 canonical form 不是唯一的寫法，只是其中一種（它代表所有符合三個條件的情形）。例如 **Cauchy** 不符合三個條件（變異數無限），所以它的特徵函數要寫成另一種「怪怪的」形式；但它也是極限看得到的分布。下次會把證明做完，並介紹不同的形式怎麼組合出來。

---

## 9. 一頁速查表

### 條件與定義

| 名稱 | 內容 |
|---|---|
| Lindeberg 條件 | $\sum_{k}\frac{1}{s_n^2}\int_{\lvert x\rvert\ge\varepsilon s_n}x^2\,dF_{X_{n,k}} \to 0$，$\forall\varepsilon > 0$ |
| Lyapunov 條件 | $\exists\,\delta > 0$：$\sum_k\frac{E\lvert X_{n,k}\rvert^{2+\delta}}{s_n^{2+\delta}} \to 0$ |
| $\alpha$-mixing | $\sup_k\sup_{H,G}\lvert\Pr[X_1^k\in H, X_{n+k}^\infty\in G] - \Pr[X_1^k\in H]\Pr[X_{n+k}^\infty\in G]\rvert \le \alpha_n \to 0$ |
| $m$-dependent | 間隔 $n > m$ 的兩段獨立；是 $\alpha_n = 0\ (n > m)$ 的 $\alpha$-mixing |
| 無窮可分 | $\forall n\ \exists F_n$：$F = F_n^{*n}$ |
| Canonical representation | $\varphi(t) = \exp\left\{\int(e^{itx} - 1 - itx)\frac{1}{x^2}\mu(dx)\right\}$，$\mu$ 有限測度 |

### 定理與證明關鍵一步

| 定理 | 敘述 | 關鍵一步 |
|---|---|---|
| Lyapunov ⇒ Lindeberg（`27-24`） | 對某 $\delta > 0$ 成立 ⇒ Lindeberg 成立 | 在 $\lvert x\rvert\ge\varepsilon s_n$ 乘上 $\frac{\lvert x\rvert^\delta}{(\varepsilon s_n)^\delta}\ge 1$，再積整條實數線 |
| Theorem 27.3 | Lyapunov ⇒ $S_n/s_n \Rightarrow N$ | 上一條 + Lindeberg 定理 |
| Example 27.4 | i.i.d.、$E\lvert X\rvert^{2+\delta} < \infty$ ⇒ Lyapunov | 比值 $= \frac{E\lvert X\rvert^{2+\delta}}{E^{1+\delta/2}X^2}r_n^{-\delta/2} \to 0$ |
| 集點問題（Ex. 27.5） | $\frac{S_n - n\log\frac{1}{1-\rho}}{\sqrt{n[\frac{\rho}{1-\rho} + \log(1-\rho)]}} \Rightarrow N$ | $X_k \sim$ 幾何$(p_k)$ 獨立；黎曼和夾積分；Lyapunov $\delta = 2$：$\frac{24n\int(1-x)^{-4}}{s_n^4}\to 0$ |
| 反例（`27-30`） | $f = \frac{c}{x^3(\log x)^2}$：Lindeberg 成立、Lyapunov 不成立 | $u = \log x$：二階 $= c$，$2+\delta$ 階 $= c\int e^{\delta u}u^{-2} = \infty$ |
| Theorem 8.9 | 有限、irreducible、aperiodic Markov：$\lvert p_{ij}^{(n)} - \pi_j\rvert \le A\rho^n$ | （引用） |
| Markov 是 $\alpha$-mixing（Ex. 27.6） | $\alpha_n = A\lvert\mathcal{Y}\rvert\rho^n$ | 聯合機率與乘積只差 $p_{i_kj_0}^{(n)}$ 對 $p_{j_0}$；轉移機率逐項加總為 $1$ |
| Theorem 27.4 | 零均值、stationary、$\alpha_n = O(n^{-5})$、$E X^{12} < \infty$ ⇒ $\frac{S_n}{\sigma\sqrt n}\Rightarrow N$，$\sigma^2 = EX_1^2 + 2\sum_k E X_1X_{1+k}$ | （不證） |
| $\pm1$ Markov（Ex. 27.8） | $\frac{\operatorname{Var}S_n}{n} \to \frac{1}{\varepsilon} - 1$ | 特徵值 $1, 1-2\varepsilon$；$E Y_1Y_{1+k} = (1-2\varepsilon)^k$ |
| Theorem 28.1 | canonical representation 是均值 $0$、變異數 $\mu(\mathbb{R})$ 的無窮可分分布 | $\mu_k$ 離散化（高斯 × Poisson 乘積）+ vague 收斂 Lemma + Corollary 1；Thm 25.11 得 $E X^2 < \infty$ 再微分；$\mu/n$ 給 $n$ 次根 |
| Example 28.1/28.2 | $\mu = \sigma^2\delta_0$ ⇒ $N(0,\sigma^2)$；$\mu = \lambda x^2\delta_x$ ⇒ $x(Z_\lambda - \lambda)$ | 兩次 L'Hôpital；$x^2$ 消掉 |
| Theorem 28.2 | 零均值有限變異數的無窮可分分布都是滿足三條件的陣列的極限律 | Claim（和的二階有限 ⇒ 個別有限）；取 $r_n = n$、i.i.d. $F_n$，變異數 $\sigma^2/n$ |
| Theorem 28.3 | 滿足三條件的陣列的極限律一定是 canonical representation | $\lvert\theta\rvert \le \frac{t^2}{2}EX^2$；$\lvert\prod z - \prod w\rvert \le \sum\lvert z - w\rvert$；$\lvert e^z - 1 - z\rvert \le \lvert z\rvert^2e^{\lvert z\rvert}$；（下次）Helly 取 $\mu$ |

### 直覺

- 儀器有界 ⇒ 所有動差有界 ⇒ Lyapunov ⇒ 看到高斯；想看到非高斯，Lindeberg 一定要不成立。
- Markov chain 夠亂（irreducible、aperiodic、有限狀態）⇒ 指數 $\alpha$-mixing ⇒ 還是高斯，但變異數要加上所有兩兩相關。
- 極限律 = canonical measure：原點的質量是高斯部分，其他點的質量是 Poisson 部分。

---

## 10. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| Theorem 28.3 證明的後半（定義 $\mu_n$、有限測度版 Helly、vague 收斂） | 下一集（`10.pdf` `28-20`–`28-22`，預計第 12 集） |
| 其他 canonical form、Cauchy 等不符合三條件的極限律 | `10.pdf` `28-23` 起（雙邊指數、中心化指數的例子），預計第 12 集 |
| CLT 的誤差有多大（收斂速度） | Berry-Esseen 定理（`13.pdf`，預計第 12–13 集） |
| 相依序列、$\alpha$-mixing | Ninness 的強大數法則（`11.pdf`，預計第 12 集）：放寬 i.i.d. 假設 |
| 高斯 CLT 的極限過程 | 布朗運動（`12.pdf`，Section 37，預計第 12 集） |
| 集點問題的高斯近似、Order statistics 的高斯近似 | 老師說之後看 order statistics 時高斯近似非常有用（`14.pdf`–`17.pdf`，預計第 13–14 集） |

---

## 附：本集一句話總結

> **Lyapunov 條件用 $2+\delta$ 階動差取代技巧性的 Lindeberg 條件（儀器有界時一定成立，所以到處看到高斯）；夠亂的有限狀態 Markov chain 是指數衰減的 $\alpha$-mixing，仍然收斂到高斯，只是變異數要加上所有兩兩相關；而在「零均值、沒有人 dominate、總能量有限」三個條件下，獨立小現象累加的所有可能極限律正好是無窮可分分布，特徵函數都是 $\exp\{\int(e^{itx} - 1 - itx)x^{-2}\mu(dx)\}$——canonical measure 在原點的部分是高斯、其他點是 Poisson，所以所有極限律都是高斯和 Poisson 的混合。**

---

## ⚠️ 待確認清單

1. 上課日期待補：逐字稿和講義都沒有日期。
2. 講義 `27-30` 反例的常數：講義寫 $c \approx 0.0375343$，但數值積分 $\int_1^\infty e^{-2u}u^{-2}du \approx 0.0375343$ 是 $1/c$，所以 $c \approx 26.64$。結論不受影響。

---

*筆記依據陳伯寧教授「通訊高等機率」Lec11 錄影逐字稿（whisper large-v3-turbo，2:10:07）與講義 `9.pdf`（Section 27，`27-23`–`27-40`）、`10.pdf`（Section 28，`28-1`–`28-19`）整理。*
