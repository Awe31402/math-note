---
course: 通訊高等機率（陽明交大電機系，109學年度，陳伯寧）
episode: 14
lecture: Lec14
date: 待補
video: https://youtu.be/GmkGIYnqIJs
notes: '講義 `15.pdf`（Basic Theories On Order Statistics）`OR2-24` ～ `OR2-54`；`16.pdf`（Order Statistics of Cumulative Sums）`OR3-2` ～ `OR3-17`；`17.pdf`（Induced Order Statistics）`OR4-2` ～ `OR4-13`'
---

# 第 14 集 · Lec14：與分布無關的信賴區間、順序統計量的 Markov 性、累加和與誘導順序統計量 [▶ 影片](https://youtu.be/GmkGIYnqIJs)

← 上一集：[13](13-berry-esseen-proof-and-basic-order-statistics.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：（本課最後一集）

> **課程**：通訊高等機率（Advanced Probability for Communications，課號 `ECM9028`），陽明交大電機系 109 學年度 — 第 14 集（最後一集）
> **講者**：陳伯寧教授（Po-Ning Chen）
> **來源**：YouTube 錄影逐字稿（1:55:27，whisper large-v3-turbo）＋ 講義 `15.pdf` `OR2-24`–`OR2-54`、`16.pdf` `OR3-2`–`OR3-17`、`17.pdf` `OR4-2`–`OR4-13`
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【講義補充】` 講義有、課堂沒講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：逐字稿第一行（`[00:00]`）有「在Oder buzzing 知道 zweiten 전體」這類雜訊，略過。whisper 將「order statistics」聽成「Oder Statistics / older statistics / orders / order status / Aldercy / order式 / orderty / order指揮 / OlderState」，「confidence interval」聽成「competence interval / competent interval / comfit interval / comfortable interval / confident interval」，「quantile」聽成「框胎 / 框台 / 框桃 / Quantity」，「Gaussian approximation」聽成「Gaussian Applasmation / Aproximated」，「log-likelihood ratio」聽成「like glucose ratio / Log-Galactic Ratio / like to ratio」，「bound」聽成「棒 / bond」，「Poisson」聽成「頗為重 / poison」，「封包」聽成「風包」，「Markov」聽成「馬可夫 / Marco」，「weighting」聽成「waiting」，「joint distribution」聽成「Joint 傳達 / product傳達」，「Hoeffding」聽成「Hofden / Hoftin / Hofting」，「Sen」聽成「Saint / San / sand」，「Skorohod embedding」聽成「Scroll Hold Embedding / scroll後的embedded / embedded scorehood」，「Brownian motion」聽成「Brownier / Bronnier / Bronning / Brownie motion」，「floor function」聽成「flower function」，「Wiener process」聽成「Winer Process」，「induced」聽成「induce」，「concomitant」聽成「Communitant」，「quasi-symmetric」聽成「quite side / quisi / quieside / quietly / quite's / Quisi-Symmetric / 快篩 symmetric」，「Egorov and Nevzorov」聽成「Ergoroth跟Neverzoroth / Ergorov / Nevsdorov」，「Berry-Esseen」聽成「Berry Assume / Berry-Athene / BuryAcyn」，「distribution」聽成「dittribution / Detribution / discipline」，「threshold」聽成「stretch hold」，「信心指數」聽成「星星指數 / 新興指數」，「得到」聽成「渠道」。以下正文一律依講義還原為正確術語，不再逐處標註。

> 這是整學期最後一堂課。先接上一集的結論——**順序統計量對上分位數，機率就和母體分布無關**——老師從概念上解釋為什麼這是「必然」的：排序和分位數都只在乎**順位**，不在乎真正的值。接著用它做統計上的三件事：(1) **中位數的信賴區間**（觀察 100 次，排第 40 和第 60 的值把中位數夾住，信心 95%）；(2) **分位數區間的 outer / inner 信賴區間**；(3) **容忍區間**（$\gamma = 0.95$、$\beta = 0.9$ 只要 77 個樣本）。然後是很重要的觀察：**排序之後就是 Markov chain**——知道排第 $r$ 的值，之前的都不用管，條件分布本身又是一組新的順序統計量；指數母體時兩兩相減乘上權重變成 i.i.d.（**加法 Markov chain**），均勻母體是**乘法** Markov chain。再來是**獨立但不同分布**時，Sen（1970）定理把它和「平均分布」$\bar{F}$ 比大小，證明靠 Hoeffding 引理和算幾不等式。第三部分是**累加和的順序統計量**：用 invariance principle 換成 Brownian motion，再用**反射原理**算出最大值、最大值與終點的聯合分布、最小值，以及 Brownian bridge。最後是**誘導（induced）／絕對順序統計量**：照絕對值排序（解碼時排 LLR 的可靠度），在 quasi-symmetric 母體下，排在 $\alpha n$ 的那個值在 $n \to \infty$ 時**集中在兩個點** $\pm h_{p,\alpha}$。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 為什麼「順序統計量 + 分位數」和母體無關（`OR2-24`）](#1-為什麼順序統計量--分位數和母體無關or2-24)
- [2. 中位數的信賴區間（`OR2-25`–`OR2-30`）](#2-中位數的信賴區間or2-25or2-30)
- [3. 分位數區間的 outer / inner 信賴區間（`OR2-31`–`OR2-34`）](#3-分位數區間的-outer--inner-信賴區間or2-31or2-34)
- [4. 與分布無關的容忍區間（`OR2-35`–`OR2-36`）](#4-與分布無關的容忍區間or2-35or2-36)
- [5. 條件分布與 Markov 性（`OR2-37`–`OR2-39`）](#5-條件分布與-markov-性or2-37or2-39)
- [6. 三個 Markov 的例子與高斯的獨立性（`OR2-40`–`OR2-46`）](#6-三個-markov-的例子與高斯的獨立性or2-40or2-46)
- [7. 獨立但不同分布：Sen 定理（`OR2-47`–`OR2-54`）](#7-獨立但不同分布sen-定理or2-47or2-54)
- [8. 累加和的順序統計量與 Brownian motion（`OR3-2`–`OR3-17`）](#8-累加和的順序統計量與-brownian-motionor3-2or3-17)
- [9. 誘導順序統計量與絕對順序統計量（`OR4-2`–`OR4-13`）](#9-誘導順序統計量與絕對順序統計量or4-2or4-13)
- [10. 一頁速查表](#10-一頁速查表)
- [11. 與前面集數的連結](#11-與前面集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 講義 |
|---|---|---|
| 回顧：順位與分位數都不在乎真正的值 | [▶ 00:00](https://youtu.be/GmkGIYnqIJs?t=0) | `OR2-24` |
| 中位數的信賴區間、常態近似、100 個樣本的例子 | [▶ 04:06](https://youtu.be/GmkGIYnqIJs?t=246) | `OR2-25`–`OR2-30` |
| outer / inner 信賴區間 | [▶ 13:52](https://youtu.be/GmkGIYnqIJs?t=832) | `OR2-31`–`OR2-34` |
| 容忍區間（77 個樣本） | [▶ 20:03](https://youtu.be/GmkGIYnqIJs?t=1203) | `OR2-35`–`OR2-36` |
| 條件分布、Markov 性 | [▶ 25:47](https://youtu.be/GmkGIYnqIJs?t=1547) | `OR2-37`–`OR2-39` |
| 指數、均勻、高斯三個例子；高斯平均與全距獨立 | [▶ 35:01](https://youtu.be/GmkGIYnqIJs?t=2101) | `OR2-40`–`OR2-46` |
| 獨立不同分布、Sen 定理、Hoeffding 引理 | [▶ 47:20](https://youtu.be/GmkGIYnqIJs?t=2840) | `OR2-47`–`OR2-54` |
| 累加和：invariance principle、反射原理、Brownian bridge | [▶ 1:08:52](https://youtu.be/GmkGIYnqIJs?t=4132) | `OR3-2`–`OR3-17` |
| 誘導／絕對順序統計量、Egorov–Nevzorov 定理 | [▶ 1:30:26](https://youtu.be/GmkGIYnqIJs?t=5426) | `OR4-2`–`OR4-13` |

---

## 1. 為什麼「順序統計量 + 分位數」和母體無關（`OR2-24`）

[▶ 00:00](https://youtu.be/GmkGIYnqIJs?t=0)

上一集（[第 13 集 §9](13-berry-esseen-proof-and-basic-order-statistics.md)）的結論：

$$
\Pr\left[X_{(r)} \le Q(p) < X_{(s)}\right] = \sum_{i=r}^{s-1}\binom{n}{i}p^i(1 - p)^{n-i}\qquad(F \text{ 有反函數}),
$$

和母體分布 $F$ 無關；但對一個**固定的數** $a$，$\Pr\left[X_{(r)} \le a < X_{(s)}\right]$ 仍然和 $F$ 有關。

【口頭】
- [▶ 00:31](https://youtu.be/GmkGIYnqIJs?t=31) 這其實是很自然的結果。排序理論不在乎真正的值，**只在乎順位**（我在所有人當中排第二、第三）；分位數也只在乎順位（中位數：一半的人比我高、一半比我低，不在乎我真正多高）。兩個量在概念上一致，所以合起來就和母體分布無關。希望從觀念上理解這件事的必然性，而不只是從數學上看。
- [▶ 01:31](https://youtu.be/GmkGIYnqIJs?t=91) distribution free 非常重要，因為很多時候我們不曉得資料真正的分布。所以算平均和算中位數在意義上很不一樣，很多統計資料兩個都提供（國民所得也是），甚至提供 25%、75%——叫分位數（quantile），英文也叫 **percentile**（百分位數）。
- [▶ 02:32](https://youtu.be/GmkGIYnqIJs?t=152) 這個機率只是 $p$ 的函數（$p = \frac{1}{2}$ 是中位數，$\frac{1}{4}$、$\frac{3}{4}$ 是 25%、75% 的 percentile），和 $F$ 無關。[▶ 03:03](https://youtu.be/GmkGIYnqIJs?t=183) 若關心的是「排第二小的 $\le 1.2$」這種**數值**，就和原來是高斯、beta 或其他分布都有關。

---

## 2. 中位數的信賴區間（`OR2-25`–`OR2-30`）

### 2.1 定義（`OR2-25`）

[▶ 04:06](https://youtu.be/GmkGIYnqIJs?t=246)

令

$$
\pi(r, s, n, p) = \Pr\left[X_{(r)} \le Q(p) < X_{(s)}\right] = \sum_{i=r}^{s-1}\binom{n}{i}p^i(1 - p)^{n-i}.
$$

**定義（信心係數 $\ge 1 - \alpha$ 的信賴區間）**：對給定的 $n$、$p$，在 $\pi(r, s, n, p) \ge 1 - \alpha$ 的限制下，讓 $(s - r)$ 越小越好。

**例子**：$p = \frac{1}{2}$（任意 $n$）時

$$
\pi\left(r, s, n, \tfrac{1}{2}\right) = \sum_{i=r}^{s-1}\binom{n}{i}\left(\frac{1}{2}\right)^n.
$$

固定 $d = s - r$，$\pi$ 在 $r \approx \frac{n+1}{2} - \frac{d}{2}$、$s \approx \frac{n+1}{2} + \frac{d}{2}$ 時最大（區間對稱放在正中間，二項係數最大的那幾項）。$Q\left(\frac{1}{2}\right)$ 就是中位數。

【口頭】
- [▶ 04:06](https://youtu.be/GmkGIYnqIJs?t=246) $\pi$ 有四個參數：$p$ 是你關心百分之多少的量；$n$ 是樣本數（觀察 100 次；現在 Big Data 講究觀察 100 萬次）；$r$、$s$ 是排序。
- [▶ 05:08](https://youtu.be/GmkGIYnqIJs?t=308) 做統計要告訴別人你的信心有多強。為什麼用 $1 - \alpha$：沒有人會說「我對這件事的把握只有 2%」，大家都說 90%，$\alpha$ 是很小的量。
- [▶ 05:40](https://youtu.be/GmkGIYnqIJs?t=340) 希望 $s - r$ 越小越好，區間越小講得越準（排序 2 到 6 比 2 到 8 好）。[▶ 06:41](https://youtu.be/GmkGIYnqIJs?t=401) 「給定 $\pi$ 讓 $d$ 越小越好」和「給定 $d$ 讓 $\pi$ 越大越好」是對偶（dual）問題，是同一件事。

### 2.2 用常態近似二項分布（`OR2-26`–`OR2-27`）

[▶ 07:13](https://youtu.be/GmkGIYnqIJs?t=433)

$B_1, \dots, B_n$ i.i.d.，取值 $\{0, 1\}$，$\Pr[B_1 = 1] = p$，則 $B_1 + \cdots + B_n$ 是二項分布；CLT 說

$$
\frac{(B_1 + \cdots + B_n) - np}{\sqrt{p(1 - p)n}} \Rightarrow N.
$$

取 $p = \frac{1}{2}$、$r = \frac{n+1}{2} - \frac{d}{2}$、$s = \frac{n+1}{2} + \frac{d}{2}$：

$$
\begin{aligned}
\pi\left(\tfrac{n+1}{2} - \tfrac{d}{2}, \tfrac{n+1}{2} + \tfrac{d}{2}, n, \tfrac{1}{2}\right)
&= \Pr\left[\frac{n+1}{2} - \frac{d}{2} \le B_1 + \cdots + B_n < \frac{n+1}{2} + \frac{d}{2}\right]
\approx \Pr\left[\frac{n}{2} - \frac{d}{2} \le B_1 + \cdots + B_n < \frac{n}{2} + \frac{d}{2}\right] \\
&= \Pr\left[-\frac{d}{\sqrt{n}} \le \frac{(B_1 + \cdots + B_n) - n/2}{\sqrt{(1/4)n}} < \frac{d}{\sqrt{n}}\right]
\approx \Phi\left(\frac{d}{\sqrt{n}}\right) - \Phi\left(-\frac{d}{\sqrt{n}}\right).
\end{aligned}
$$

所以

$$
2\Phi\left(\frac{d}{\sqrt{n}}\right) - 1 \ge 1 - \alpha
\iff \frac{d}{\sqrt{n}} \ge \Phi^{-1}\left(1 - \frac{\alpha}{2}\right)
\iff d = s - r \ge \sqrt{n}\,\Phi^{-1}\left(1 - \frac{\alpha}{2}\right).
$$

（⚠️ 講義 `OR2-27` 最後一行印成「$d = r - s \ge$」，依 $d$ 的定義應是 $s - r$。）

【口頭】
- [▶ 07:13](https://youtu.be/GmkGIYnqIJs?t=433) 二項分布不好算，工程上很多地方都用**高斯近似**——CLT 很常見，所以什麼都用高斯逼近。後來發現很多用高斯逼近的其實不是高斯，結果卻也蠻好：例如 iterative decoding 時 log-likelihood ratio 很難算，很多論文就用高斯近似；後來有人真的做統計，發現都不是高斯，但結果也蠻好，不知道為什麼，事後才去找解釋。
- [▶ 09:14](https://youtu.be/GmkGIYnqIJs?t=554) $n$ 很大時這個近似很準——還記得 Berry-Esseen 定理：$n$ 很大時差距非常小。所以統計上直接用這個函數取代 $\pi$。

### 2.3 程序與例子（`OR2-28`–`OR2-29`）

**程序**（`OR2-28`）：中位數的 $(1 - \alpha)$ 信賴區間：

1. 取 $n$ 個隨機樣本。
2. 算 $d = \sqrt{n}\,\Phi^{-1}\left(1 - \frac{\alpha}{2}\right)$。
3. 令 $r = \left\lfloor\frac{n+1}{2} - \frac{d}{2}\right\rfloor$、$s = \left\lfloor\frac{n+1}{2} + \frac{d}{2}\right\rfloor$。
4. 則中位數落在 $X_{(r)}$ 和 $X_{(s)}$ 之間，信心 $(1 - \alpha)$；即（常態近似下）$\Pr\left[X_{(r)} \le \text{median} < X_{(s)}\right] \ge 1 - \alpha$。

**例子**（`OR2-29`）[▶ 10:15](https://youtu.be/GmkGIYnqIJs?t=615)：$n = 100$、$\alpha = 0.05$：$d = 10\cdot\Phi^{-1}(0.975) = 10 \times 1.96 = 19.6$，

$$
r = \left\lfloor\frac{101}{2} - \frac{19.6}{2}\right\rfloor = \lfloor 40.7\rfloor = 40,\qquad
s = \left\lfloor\frac{101}{2} + \frac{19.6}{2}\right\rfloor = \lfloor 60.3\rfloor = 60.
$$

中位數落在 $X_{(40)}$ 和 $X_{(60)}$ 之間，信心 95%：$\Pr\left[X_{(40)} \le \text{median} < X_{(60)}\right] \ge 0.95$。

（以下**不是逐字稿內容**，是依講義推論的補充：(a) 講義 PDF 文字層的取整符號掉了，而且 `OR2-28` 的 $s$ 印成「$\frac{n+1}{2} - \frac{d}{2}$」；由例子 $r = 40$、$s = 60$ 反推，$s$ 應是 $+\frac{d}{2}$，兩者都取 floor。(b) 用精確的二項和驗算：$\pi(40, 60, 100, \frac{1}{2}) = \sum_{i=40}^{59}\binom{100}{i}2^{-100} \approx 0.954 \ge 0.95$，近似是對的。）

【口頭】
- [▶ 10:47](https://youtu.be/GmkGIYnqIJs?t=647) 做 100 次觀察、排序，排第 40 和第 60 的值把**真正分布的中位數**夾住。過去的做法是用 100 個樣本畫經驗 cdf（每個 1%）去近似，不是很準；現在可以講一個有明確量化的數據：例如某支股票明天的點數，排第 40 的是 200、排第 60 的是 262，「中位數落在 200 到 262 之間，信心 95%」。當然還是有 5% 的機會會錯，但這個評估非常科學。
- [▶ 11:47](https://youtu.be/GmkGIYnqIJs?t=707) 天氣預報常常不準：每個觀測站收集到的資料量通常不到 100，需要更多資料才能得到更準的信心指數。

### 2.4 平均值也可以給信心（`OR2-30`）

[▶ 12:49](https://youtu.be/GmkGIYnqIJs?t=769)

一般用 $\frac{X_1 + \cdots + X_n}{n}$ 估計平均。嚴格來說應該說：真正的平均 $m$ 落在 $\frac{X_1 + \cdots + X_n}{n} - \varepsilon$ 到 $\frac{X_1 + \cdots + X_n}{n} + \varepsilon$ 之間，信心至少 $(1 - \alpha)$：

$$
\Pr\left[\frac{X_1 + \cdots + X_n}{n} - \varepsilon \le m < \frac{X_1 + \cdots + X_n}{n} + \varepsilon\right] \ge 1 - \alpha.
$$

【口頭】只是在那個領域比較少人用這個角度陳述；順序統計量則把信賴區間當成一個重要章節。

---

## 3. 分位數區間的 outer / inner 信賴區間（`OR2-31`–`OR2-34`）

[▶ 13:20](https://youtu.be/GmkGIYnqIJs?t=800)

**問題（`OR2-31`）**：怎麼估計一個分布的「散布程度」？答案：用**分位數區間** $[Q(p), Q(q)]$ 的估計。

【口頭】[▶ 13:20](https://youtu.be/GmkGIYnqIJs?t=800) 講義寫「standard deviation」，但這裡指的不是一般「變異數開根號」，而是一個**範圍**。[▶ 14:23](https://youtu.be/GmkGIYnqIJs?t=863) 例如想知道落在 25% 到 30% 之間這群人的收入範圍。因為是一個範圍，可以從外面夾它，也可以從裡面估它：$r, s, u, v$ 是四個排序，例如排第 40 到 60 在外面、排第 45 到 50 在裡面。

**Lemma（`OR2-31`）**：對 $q > p$，

$$
\Pr\left[X_{(s)} - X_{(r)} \ge Q(q) - Q(p)\right] \ge I_p(r, n - r + 1) - I_q(s, n - s + 1),
$$

$$
\Pr\left[X_{(v)} - X_{(u)} \le Q(q) - Q(p)\right] \ge I_q(v, n - v + 1) - I_p(u, n - u + 1).
$$

**證明**：

$$
\begin{aligned}
\Pr\left[X_{(s)} - X_{(r)} \ge Q(q) - Q(p)\right]
&\ge \Pr\left[X_{(s)} \ge Q(q) \wedge X_{(r)} \le Q(p)\right] \\
&\ge \Pr\left[X_{(s)} \ge Q(q)\right] + \Pr\left[X_{(r)} \le Q(p)\right] - 1 \\
&= \Pr\left[X_{(r)} \le Q(p)\right] - \Pr\left[X_{(s)} < Q(q)\right] \\
&\ge I_p(r, n - r + 1) - I_q(s, n - s + 1).
\end{aligned}
$$

最後一步用 $\Pr\left[X_{(r)} \le Q(p)\right] = I_{F(Q(p))}(r, n - r + 1) \ge I_p(r, n - r + 1) \ge \Pr\left[X_{(r)} < Q(p)\right]$（同理 $\Pr\left[X_{(s)} < Q(q)\right] \le I_q(s, n - s + 1)$）。第二式（`OR2-32`）：

$$
\Pr\left[X_{(v)} - X_{(u)} \le Q(q) - Q(p)\right] = \Pr\left[X_{(u)} - X_{(v)} \ge Q(p) - Q(q)\right] \ge I_q(v, n - v + 1) - I_p(u, n - u + 1).\qquad\blacksquare
$$

（以下**不是逐字稿內容**，是依 $Q$ 的定義推論的補充：(a) $F(Q(p)) \ge p$ 由右連續性；$I_x(a, b)$ 對 $x$ 遞增，所以 $I_{F(Q(p))} \ge I_p$。(b) $\Pr[X_{(s)} < Q(q)] = I_{F(Q(q)^-)}(s, n - s + 1)$，而 $x < Q(q)$ 時 $F(x) \le q$，所以 $F(Q(q)^-) \le q$。(c) 第二式的寫法是「把 $p, q$ 的角色對調再套一次」，更直接的寫法是 $\Pr[X_{(u)} \ge Q(p) \wedge X_{(v)} \le Q(q)] \ge \Pr[X_{(v)} \le Q(q)] - \Pr[X_{(u)} < Q(p)]$，再用 (a)、(b) 同樣的不等式。）

【口頭】
- [▶ 15:57](https://youtu.be/GmkGIYnqIJs?t=957) 這個理論依據其實是蠻 **loose** 的 bound。outer 提供「比它大」，inner 提供「比它小」，一樣都用不完全 beta 函數——現在你應該知道不完全 beta 函數和二項分布關係非常密切。
- [▶ 16:30](https://youtu.be/GmkGIYnqIJs?t=990) 第一個 bound（事件包含）就很 loose；[▶ 17:00](https://youtu.be/GmkGIYnqIJs?t=1020) 第二個 $\Pr[A \cap B] \ge \Pr[A] + \Pr[B] - 1$ 更 loose，多扣了 1，搞不好 lower bound 是負的。不過 $\alpha$ 都取很小（95% 信心），還足夠扣。

**Observation（`OR2-33`）**：對任何 $0 < \alpha < 1$，存在一組整數 $r, s, u, v$ 使

$$
\Pr\left[X_{(s)} - X_{(r)} \ge Q(q) - Q(p)\right] \ge 1 - \frac{1}{2}\alpha,\qquad
\Pr\left[X_{(v)} - X_{(u)} \le Q(q) - Q(p)\right] \ge 1 - \frac{1}{2}\alpha.
$$

因此

$$
\begin{aligned}
\Pr\left[X_{(v)} - X_{(u)} \le Q(q) - Q(p) \le X_{(s)} - X_{(r)}\right]
&\ge \Pr\left[X_{(s)} - X_{(r)} \ge Q(q) - Q(p)\right] + \Pr\left[X_{(v)} - X_{(u)} \le Q(q) - Q(p)\right] - 1 \\
&\ge \left(1 - \frac{1}{2}\alpha\right) + \left(1 - \frac{1}{2}\alpha\right) - 1 = 1 - \alpha.
\end{aligned}
$$

**名稱的由來（`OR2-34`）**：證明裡真正要求的是

$$
\Pr\left[X_{(s)} \ge Q(q) > Q(p) \ge X_{(r)}\right] \ge 1 - \frac{1}{2}\alpha,\qquad
\Pr\left[Q(q) \ge X_{(v)} \ge X_{(u)} \ge Q(p)\right] \ge 1 - \frac{1}{2}\alpha.
$$

所以 $\left[X_{(r)}, X_{(s)}\right]$ 叫分位數區間 $[Q(p), Q(q)]$ 的 **outer 信賴區間**，$\left[X_{(u)}, X_{(v)}\right]$ 叫 **inner 信賴區間**。

【口頭】
- [▶ 15:26](https://youtu.be/GmkGIYnqIJs?t=926) 一般把 $\alpha$ 拆成一半一半，一半給 outer、一半給 inner，合起來信心是 $1 - \alpha$。
- [▶ 18:00](https://youtu.be/GmkGIYnqIJs?t=1080) 這門是介紹性的課，希望大家有印象：將來到業界做資料統計，或者（更可能的）看別人報告給你的資料時，至少有概念，不會被誤導。
- [▶ 19:02](https://youtu.be/GmkGIYnqIJs?t=1142) 例子：光明里有幾萬人，想知道 25% 到 30% 這群人的收入範圍；隨便抓 100 個人，排 40 到 60、排 45 到 50，分別提供外面和裡面的估計。[▶ 20:03](https://youtu.be/GmkGIYnqIJs?t=1203) 幾十年前取 100 個樣本恐怕都很困難；現在資料量都非常大，$n$ 幾萬起跳。

---

## 4. 與分布無關的容忍區間（`OR2-35`–`OR2-36`）

[▶ 20:03](https://youtu.be/GmkGIYnqIJs?t=1203)

**容忍區間（tolerance interval，`OR2-35`）**：對兩個常數 $0 \le \beta, \gamma \le 1$，找隨機變數 $L$、$V$ 使

$$
\Pr\left[F(V) - F(L) \ge \gamma\right] \ge \beta.
$$

**Lemma**：$\Pr\left[F(V) - F(L) \ge \gamma\right]$ 和母體分布 $F$ 無關，**若且唯若** $L$、$V$ 是順序統計量（例如 $X_{(r)}$、$X_{(s)}$；允許 $X_{(0)} = -\infty$、$X_{(n+1)} = +\infty$）。

**證明的想法**：
- $F\left(X_{(r)}\right)$、$F\left(X_{(s)}\right)$ 可以看成 $U_{(r)}$、$U_{(s)}$——$[0, 1)$ 上均勻母體的順序統計量。
- 所以（若 $F$ 有反函數）
  $$
  \Pr\left[F\left(X_{(s)}\right) - F\left(X_{(r)}\right) \ge \gamma\right] = \Pr\left[U_{(s)} - U_{(r)} \ge \gamma\right] = \Pr\left[W_{(r,s)} \ge \gamma\right] = 1 - I_\gamma\left(s - r, n - (s - r) + 1\right).
  $$
  （最後一步：[第 13 集 §7](13-berry-esseen-proof-and-basic-order-statistics.md)，均勻母體的全距 $W_{(r,s)}$ 是 Beta$(s - r, n - (s - r) + 1)$。）

【口頭】
- [▶ 20:33](https://youtu.be/GmkGIYnqIJs?t=1233) 這從另一個角度驗證：排序理論和分位數關係非常密切。把一個隨機變數代進自己的 cdf，要和 cdf 無關，這個隨機變數必須是排序。
- [▶ 21:05](https://youtu.be/GmkGIYnqIJs?t=1265) $X$ 的 cdf 連續時，$F(X)$ 是 $[0, 1)$ 上的均勻分布；$X$ 離散時這件事不見得成立（課後會給範例習題）。[▶ 21:36](https://youtu.be/GmkGIYnqIJs?t=1296) 反過來，C、C++、MATLAB 提供均勻分布的函數；把均勻代進 cdf 的**反函數** $F^{-1}(U)$，就得到那個分布（想產生高斯就代高斯 cdf 的反函數）。[▶ 22:06](https://youtu.be/GmkGIYnqIJs?t=1326) 但這不是很準：反函數不平均時，邊邊角角會有很大的數值誤差，所以一般不這樣產生；這只是一個概念。
- [▶ 22:37](https://youtu.be/GmkGIYnqIJs?t=1357) 這裡沒有 $p$ 的角色，是另一件事：$F$ 代進一個隨機變數，希望結果和 $F$ 無關——那它一定是 $X$ 的排序，因為 $F(X_{(r)})$ 會變成均勻母體排第 $r$ 的，用 beta 分布就出來了。

**例子（`OR2-36`）**[▶ 24:43](https://youtu.be/GmkGIYnqIJs?t=1483)：$F$ 有反函數，$r = 1$、$s = n$：

$$
\begin{aligned}
\Pr\left[F\left(X_{(n)}\right) - F\left(X_{(1)}\right) \ge \gamma\right]
&= \Pr\left[W_{(1,n)} \ge \gamma\right] = 1 - I_\gamma(n - 1, 2)
= 1 - \frac{\int_0^\gamma z^{n-2}(1 - z)\,dz}{\int_0^1 z^{n-2}(1 - z)\,dz} \\
&= 1 - \frac{\frac{1}{n-1}\gamma^{n-1} - \frac{1}{n}\gamma^n}{\frac{1}{n-1} - \frac{1}{n}}
= 1 - \left(n\gamma^{n-1} - (n - 1)\gamma^n\right) \ge \beta,
\end{aligned}
$$

等價於

$$
n\gamma^{n-1} - (n - 1)\gamma^n \le 1 - \beta.
$$

由此可以解「$n$ 要多大」：例如 $\gamma = 0.95$、$\beta = 0.9$，最小的 $n$ 是 **77**。

（以下**不是逐字稿內容**，是依講義推論的補充：(a) 講義寫「$1 - I_\gamma(n - 2, 2)$」，但它自己的被積函數 $z^{n-2}(1 - z)$ 是 Beta$(n - 1, 2)$ 的形狀，而且由 `OR2-35` 的公式 $s - r = n - 1$，應是 $I_\gamma(n - 1, 2)$，講義下標是筆誤。(b) 數值驗算：$n = 77$ 時 $n\gamma^{n-1} - (n - 1)\gamma^n \approx 0.0973 \le 0.1$，$n = 76$ 時大於 $0.1$，所以 77 正確。）

【口頭】[▶ 25:14](https://youtu.be/GmkGIYnqIJs?t=1514) 這大大降低了需要的樣本數，而且和母體分布無關。例如要看疫苗對人體 95% 有效，數學上好像不需要很多人；過去很多藥物測試大概幾百人就讓你上市，現在做得比較嚴謹，第三期大概要幾萬人。

---

## 5. 條件分布與 Markov 性（`OR2-37`–`OR2-39`）

[▶ 25:47](https://youtu.be/GmkGIYnqIJs?t=1547)

【口頭】先看結果：**排序完就是 Markov chain**。直觀上：告訴你排序第三的等於 8，那排第一、第二的你就不需要知道——它們一定比 8 小。想知道排第四、第五的統計特性時，前面兩個完全不需要，**斷開了**，這就是 Markov 的概念。

### 5.1 條件密度（`OR2-37`）

前提 $1 \le r < s \le n$。已知 $y \ge x$ 時

$$
f_{(r,s)}(x, y) = \frac{n!}{(r - 1)!(s - r - 1)!(n - s)!}F^{r-1}(x)f(x)\left[F(y) - F(x)\right]^{s-r-1}f(y)\left[1 - F(y)\right]^{n-s},
\qquad
f_{(r)}(x) = \frac{n!}{(r - 1)!(n - r)!}F^{r-1}(x)f(x)\left[1 - F(x)\right]^{n-r}.
$$

相除：

$$
\begin{aligned}
f_{X_{(s)}|X_{(r)}}(y|x) = \frac{f_{(r,s)}(x, y)}{f_{(r)}(x)}
&= \frac{(n - r)!}{(s - r - 1)!(n - s)!}\cdot\frac{\left[F(y) - F(x)\right]^{s-r-1}f(y)\left[1 - F(y)\right]^{n-s}}{\left[1 - F(x)\right]^{n-r}} \\
&= \frac{(n - r)!}{\left((s - r) - 1\right)!\left((n - r) - (s - r)\right)!}\left(\frac{F(y) - F(x)}{1 - F(x)}\right)^{(s-r)-1}\left(1 - \frac{F(y) - F(x)}{1 - F(x)}\right)^{(n-r)-(s-r)}\frac{f(y)}{1 - F(x)}.
\end{aligned}
$$

（指數相加：$(s - r - 1) + (n - s) + 1 = n - r$；$1 - \frac{F(y) - F(x)}{1 - F(x)} = \frac{1 - F(y)}{1 - F(x)}$。）

**Observation（`OR2-38`）**：母體大小 $n$、母體密度 $f$ 的 $f_{X_{(s)}|X_{(r)}}(y|x)$，**就是**母體大小 $(n - r)$、母體密度

$$
\tilde{f}(y) = \begin{cases}\dfrac{f(y)}{1 - F(x)}, & y \ge x, \\ 0, & y < x\end{cases}
$$

的第 $(s - r)$ 個順序統計量的密度。

【口頭】
- [▶ 28:23](https://youtu.be/GmkGIYnqIJs?t=1703) 用排序的圖來看：排第 $r$ 個等於 $x$，之前有 $r - 1$ 個比它小；現在 given $X_{(r)} = x$，之後的 $s - r - 1$ 個落在 $x$ 和 $y$ 之間、一個等於 $y$、其他比 $y$ 大。
- [▶ 30:55](https://youtu.be/GmkGIYnqIJs?t=1855) 第一個重要結論：**條件機率本身也是 order statistics**。例如 $n = 100$，告訴你排第三的等於 8，就形成一個新的母體，只剩後面 $100 - 3 = 97$ 個；新的分布就是原分布在 $y \ge x$ 的部分、之前都設為 0，再除以 $1 - F(x)$ 讓總和為 1。[▶ 31:55](https://youtu.be/GmkGIYnqIJs?t=1915) 排序中給你一個確定的數值，就直接斷開，後面和前面一點關係都沒有。
- [▶ 32:26](https://youtu.be/GmkGIYnqIJs?t=1946) Markov process 為什麼在工程上那麼有用：given 昨天的溫度，前天之前的資料全部可以丟掉。[▶ 32:57](https://youtu.be/GmkGIYnqIJs?t=1977) 重點不是記憶體存不下，而是預測的**計算量**——不必參考過去 365 天的溫度，只參考昨天就好。

### 5.2 Markov 性（`OR2-39`）

前提 $1 \le n_1 < n_2 < \cdots < n_k \le n$，已知 $x_1 \le \cdots \le x_k$ 時（[第 13 集 §6.3](13-berry-esseen-proof-and-basic-order-statistics.md)）

$$
f_{(n_1, \dots, n_k)}(x_1, \dots, x_k) = n!\left(\prod_{j=1}^{k}f(x_j)\right)\prod_{j=0}^{k}\frac{\left[F(x_{j+1}) - F(x_j)\right]^{n_{j+1} - n_j - 1}}{(n_{j+1} - n_j - 1)!}.
$$

同樣可以證明

$$
f_{X_{(s)}|X_{(r)}, X_{(r-1)}, \dots, X_{(1)}}\left(y \,\middle|\, x_{(r)}, x_{(r-1)}, \dots, x_{(1)}\right) = f_{X_{(s)}|X_{(r)}}\left(y \,\middle|\, x_{(r)}\right).
$$

**Observation**：母體有密度時，$X_{(1)}, X_{(2)}, \dots, X_{(n)}$ 形成**一階 Markov chain**。

【口頭】[▶ 34:29](https://youtu.be/GmkGIYnqIJs?t=2069) 為什麼叫 observation 不叫 theorem：數學上很直觀，大家看了都覺得很自然，不能發表成一個 theorem——當然，第一個觀察到的人非常不簡單。

---

## 6. 三個 Markov 的例子與高斯的獨立性（`OR2-40`–`OR2-46`）

### 6.1 指數母體：加法 Markov chain（`OR2-40`–`OR2-42`）

[▶ 35:01](https://youtu.be/GmkGIYnqIJs?t=2101)

母體密度 $e^{-x}$（$x \ge 0$）。對 $0 \le x_1 \le \cdots \le x_n$，取所有 $n$ 個順序統計量（$n_j = j$，指數 $(j + 1) - j - 1 = 0$）：

$$
f_{(1, \dots, n)}(x_1, \dots, x_n) = n!\prod_{j=1}^{n}e^{-x_j} = n!\exp\left\{-\sum_{j=1}^{n}x_j\right\}.
$$

令 $x_0 = 0$，觀察

$$
\sum_{j=1}^{n}(n - j + 1)(x_j - x_{j-1}) = n(x_1 - x_0) + (n - 1)(x_2 - x_1) + (n - 2)(x_3 - x_2) + \cdots + (x_n - x_{n-1}) = \sum_{j=1}^{n}x_j
$$

（每個 $x_j$ 的係數 $(n - j + 1) - (n - j) = 1$）。所以（`OR2-41`）

$$
f_{(1, \dots, n)}(x_1, \dots, x_n) = n!\prod_{j=1}^{n}\exp\left\{-(n - j + 1)(x_j - x_{j-1})\right\}.
$$

定義 $Y_j = (n - j + 1)\left(X_{(j)} - X_{(j-1)}\right)$，$X_{(0)} = 0$，即

$$
\begin{bmatrix}Y_1 \\ Y_2 \\ Y_3 \\ \vdots \\ Y_{n-1} \\ Y_n\end{bmatrix}
= \begin{bmatrix}
n & 0 & 0 & \cdots & 0 & 0 \\
-(n - 1) & (n - 1) & 0 & \cdots & 0 & 0 \\
0 & -(n - 2) & (n - 2) & \cdots & 0 & 0 \\
\vdots & \vdots & \vdots & \ddots & \vdots & \vdots \\
0 & 0 & 0 & \cdots & 2 & 0 \\
0 & 0 & 0 & \cdots & -1 & 1
\end{bmatrix}
\begin{bmatrix}X_{(1)} \\ X_{(2)} \\ X_{(3)} \\ \vdots \\ X_{(n-1)} \\ X_{(n)}\end{bmatrix},
$$

得到

$$
f(y_1, \dots, y_n) = \prod_{i=1}^{n}e^{-y_i},\qquad y_i \in [0, \infty).
$$

所以 **$Y_1, \dots, Y_n$ 是 i.i.d. 的指數分布**。

（以下**不是逐字稿內容**，是依講義推論的補充：這個矩陣是下三角，行列式 $= n(n - 1)\cdots 1 = n!$，所以變數變換時 $n!$ 剛好被 Jacobian 消掉；$Y_j \ge 0$ 因為排序後 $X_{(j)} \ge X_{(j-1)}$。）

**注意（`OR2-42`）**：

$$
f_{(1, \dots, n)}(x_1, \dots, x_n) = \begin{cases}n!\prod_{j=1}^{n}\exp\{-x_j\}, & x_1 \le x_2 \le \cdots \le x_n, \\ 0, & \text{otherwise}\end{cases}
$$

雖然是「乘積形式」，**不代表** $X_{(1)}, \dots, X_{(n)}$ 是 i.i.d.

- **Observation 1**：一階 Markov 性讓我們把它轉成 i.i.d. 序列 $Y_i = (n - i + 1)\left(X_{(i)} - X_{(i-1)}\right)$，即 $X_{(i)} = X_{(i-1)} + \frac{Y_i}{n - i + 1}$：$X_{(1)}, \dots, X_{(n)}$ 形成**加法 Markov chain**（additive Markov chain）。
- **Observation 2**：$X_{(r)} = \sum_{i=1}^{r}\left(X_{(i)} - X_{(i-1)}\right) = \sum_{i=1}^{r}\frac{Y_i}{n - i + 1}$。

【口頭】
- [▶ 35:01](https://youtu.be/GmkGIYnqIJs?t=2101) 網路上封包和封包之間的間隔常是指數分布，形成 Poisson；銀行櫃台前一個顧客和下一個顧客來的間隔也是。把顧客排序，看誰等很久。
- [▶ 36:02](https://youtu.be/GmkGIYnqIJs?t=2162) 看全部 $n$ 個的聯合分布有個好處：中間那一項不見了（0 次方、$0! = 1$）。[▶ 36:33](https://youtu.be/GmkGIYnqIJs?t=2193) 為什麼前面有 $n!$：排序把整個空間切成 $n!$ 塊（$n = 3$ 是 6 塊），只有 $x_1 \le x_2 \le x_3$ 那一塊有機率，其他 5 塊機率都是 0（排序後不可能出現 $x_3 < x_1 < x_2$），所以把它們的機率量全部堆到同一塊來。[▶ 38:03](https://youtu.be/GmkGIYnqIJs?t=2283) 有好幾塊是 0，所以不可能 independent。
- [▶ 38:33](https://youtu.be/GmkGIYnqIJs?t=2313) 既然是 Markov、只和前一個有關，就把前一個扣掉、乘上適當的權重，讓它恢復成 independent——這對分析有用。
- [▶ 40:05](https://youtu.be/GmkGIYnqIJs?t=2405) 老師一度說兩兩相減可以從負無限大到正無限大，[▶ 40:35](https://youtu.be/GmkGIYnqIJs?t=2435) 隨即更正：$Y_j$ 每一個都是從 0 到無限大；$X_{(j)}$ 的範圍才每個都不一樣（要從 $X_{(j-1)}$ 開始）。換成 $Y$ 之後每個範圍都一樣，不會有「6 塊中 5 塊為 0」的情形，所以是真正的乘積分布。
- [▶ 42:07](https://youtu.be/GmkGIYnqIJs?t=2527) 這個形式在通訊、工程上非常常見：前一個值加上一個 i.i.d. 的調整量就是下一個。Additive 很棒，因為通訊常常是「傳送值加雜訊得到接收值」。

### 6.2 均勻母體：乘法 Markov chain（`OR2-43`）

[▶ 43:12](https://youtu.be/GmkGIYnqIJs?t=2592)

$U_{(1)}, \dots, U_{(n)}$ 的母體是 $(0, 1]$ 上的均勻分布。則 $-\log U_{(n)} \le \cdots \le -\log U_{(1)}$ 是指數母體的順序統計量，因為

$$
\Pr[-\log U \le x] = \Pr\left[U \ge e^{-x}\right] = 1 - e^{-x}.
$$

由上一個例子，

$$
Y_{n-i+1} = i\left[\left(-\log U_{(i)}\right) - \left(-\log U_{(i+1)}\right)\right] = i\log\frac{U_{(i+1)}}{U_{(i)}}
$$

是 i.i.d.，所以 $\left(\frac{U_{(i+1)}}{U_{(i)}}\right)^i = \exp\{Y_{n-i+1}\}$ 也是 i.i.d.

**Observation**：$U_{(i+1)} = U_{(i)}\cdot\sqrt[i]{Z_i}$（$\{Z_i\}$ i.i.d.），形成**乘法 Markov chain**（multiplicative Markov chain）。

（以下**不是逐字稿內容**，是依講義推論的補充：講義寫「where $U_{(0)} = 1$」。由對應關係，指數的第 $j$ 小是 $-\log U_{(n-j+1)}$；$j = 1$ 時需要 $E_{(0)} = 0 = -\log U_{(n+1)}$，所以應該是 $U_{(n+1)} = 1$。）

### 6.3 高斯母體（`OR2-44`–`OR2-45`）

[▶ 44:14](https://youtu.be/GmkGIYnqIJs?t=2654)

母體是標準常態：

$$
f_{(1, \dots, n)}(x_1, \dots, x_n) = n!\prod_{j=1}^{n}\frac{1}{\sqrt{2\pi}}e^{-x_j^2/2} = \frac{n!}{(2\pi)^{n/2}}\exp\left\{-\frac{1}{2}\sum_{j=1}^{n}x_j^2\right\}.
$$

同樣的技巧（$x_0 = 0$）：$\sum_{j=1}^{n}(n - j + 1)\left(x_j^2 - x_{j-1}^2\right) = \sum_{j=1}^{n}x_j^2$，所以

$$
f_{(1, \dots, n)}(x_1, \dots, x_n) = n!\prod_{j=1}^{n}\frac{1}{\sqrt{2\pi}}\exp\left\{-\frac{(n - j + 1)}{2}\left(x_j^2 - x_{j-1}^2\right)\right\}.
$$

講義定義

$$
Y_j = S_j\sqrt{\frac{X_{(j)}^2 - X_{(j-1)}^2}{1/(n - j + 1)}},
$$

$X_{(0)} = 0$，$\Pr[S_j = +1] = \Pr[S_j = -1] = \frac{1}{2}$，$\{S_j\}$ 與 $\{X_j\}$ 獨立，並說得到 $f(y_1, \dots, y_n) = \prod\frac{1}{\sqrt{2\pi}}e^{-y_i^2/2}$，即 $Y_1, \dots, Y_n$ 是 i.i.d. 標準常態。

（⚠️ 待確認：這一頁照指數的例子平行寫下來，但有兩處說不通。(a) 講義寫「對 $0 \le x_1 \le \cdots \le x_n$」，可是標準常態的順序統計量可以是負的，此時 $X_{(j)}^2 - X_{(j-1)}^2$ 可能是負數，根號沒有定義。(b) 從 $x$ 換到 $x_j^2 - x_{j-1}^2$ 的 Jacobian 含有 $2x_j$ 的因子，不是常數，不能像指數例子那樣被 $n!$ 消掉。所以「$Y_j$ 是 i.i.d. 標準常態」這個結論在講義現有的推導下不成立，需要再查原始文獻。逐字稿裡老師只說它是「平方相減開根號」形式的 Markov chain。）

【口頭】[▶ 44:46](https://youtu.be/GmkGIYnqIJs?t=2686) 排序之後一定是 Markov chain；這裡形成的既不是 additive 也不是 multiplicative，而是「平方相減開根號」去改變累加量的 Markov chain。[▶ 45:16](https://youtu.be/GmkGIYnqIJs?t=2716) 用三個範例很清楚地陳述：Markov chain 還有很多變化，可以再和前面的信賴區間整合，產生很多新的變化。

### 6.4 高斯的一個著名性質（`OR2-46`）

[▶ 45:16](https://youtu.be/GmkGIYnqIJs?t=2716)

i.i.d. 標準常態：

1. **$\bar{X}$ 與 $(X_i - \bar{X})$ 獨立**（對每個 $i$）。
   證明：兩者是聯合高斯，所以不相關就代表獨立；
   $$
   E\left[(X_i - \bar{X})\bar{X}\right] = E\left[\left(X_i - \frac{1}{n}\sum_{j=1}^{n}X_j\right)\frac{1}{n}\sum_{j'=1}^{n}X_{j'}\right]
   = \frac{1}{n} - \frac{1}{n^2}\cdot n = 0 = E\left[X_i - \bar{X}\right]E\left[\bar{X}\right].
   $$
2. $\bar{X}$ 和 $\{(X_i - \bar{X})\}_{i=1}^n$ 的任何函數獨立，例如全距 $W_{(1,n)} = \max_j(X_j - \bar{X}) - \min_j(X_j - \bar{X})$。
3. $\bar{X}$ 和 $W_{(r,s)} = X_{(s)} - X_{(r)}$ 獨立。

【口頭】[▶ 45:46](https://youtu.be/GmkGIYnqIJs?t=2746) 這是高斯特有的特性。對高斯來說，平均和範圍是完全獨立的隨機變數：全距可以寫成「最大的和平均的差距」減「最小的和平均的差距」，每一個都和平均獨立。[▶ 46:49](https://youtu.be/GmkGIYnqIJs?t=2809) 所以排第八到第十的範圍，和平均是獨立的。

（以下**不是逐字稿內容**，是依講義推論的補充：第 1 點對**每個 $i$ 個別**成立；要推到第 2、3 點，需要的是 $\bar{X}$ 和整個向量 $(X_1 - \bar{X}, \dots, X_n - \bar{X})$ 獨立——這也成立，因為它們是聯合高斯且 $\bar{X}$ 和每個分量都不相關。）

---

## 7. 獨立但不同分布：Sen 定理（`OR2-47`–`OR2-54`）

[▶ 47:20](https://youtu.be/GmkGIYnqIJs?t=2840)

【口頭】之前講排序理論都假設 i.i.d.。但例如用排序理論看某個疫苗的信心指數，假設每個人的反應分布都一樣好像不太合理：每個人可能獨立，但身體狀況、年紀、環境不同，是 **non-identically distributed**。[▶ 48:21](https://youtu.be/GmkGIYnqIJs?t=2901) 我們希望每個分布都一樣，而這個分布是「所有人的平均現象」，平均現象比較好取；i.i.d. 的排序理論有很多好用的定理。[▶ 48:53](https://youtu.be/GmkGIYnqIJs?t=2933) 有時候個人差異很大，對最後結果卻好像沒什麼影響，反而就是一個平均現象——畢竟還是排序。

### 7.1 分布（`OR2-47`–`OR2-48`）

**假設**：$X_1, \dots, X_n$ 只獨立，不一定同分布；cdf 分別為 $F_1, \dots, F_n$。

$$
F_{(n)}(x) = \Pr\left[\max_{1 \le i \le n}X_i \le x\right] = \prod_{i=1}^{n}F_i(x),\qquad
F_{(1)}(x) = 1 - \Pr\left[\min_{1 \le i \le n}X_i > x\right] = 1 - \prod_{i=1}^{n}\left(1 - F_i(x)\right).
$$

$$
F_{(r)}(x) = \Pr\left[\text{至少 } r \text{ 個 } X_i \le x\right]
= \sum_{i=r}^{n}\ \sum_{\substack{(j_1, \dots, j_n) \in P_n \\ j_1 < \cdots < j_i,\ j_{i+1} < \cdots < j_n}}\ \prod_{\ell=1}^{i}F_{j_\ell}(x)\prod_{\ell=i+1}^{n}\left[1 - F_{j_\ell}(x)\right],
$$

$P_n$ 是 $(1, 2, \dots, n)$ 的所有排列。

【口頭】[▶ 49:53](https://youtu.be/GmkGIYnqIJs?t=2993) 第 $r$ 個比較麻煩：例如 $n = 5$、$r = 2$，有兩個 $\le x$、三個 $> x$，但是**哪兩個**？分布不一樣，就不能用 $\binom{5}{2}$，要算所有的可能（1、3 比 $x$ 小，2、4、5 比 $x$ 大；或 1、4 比 $x$ 小……）。分布都一樣時就回到二項分布。[▶ 51:27](https://youtu.be/GmkGIYnqIJs?t=3087) $n$ 很大時幾乎不可能算，必須有估計的方法。

### 7.2 Sen 定理（`OR2-49`）

**Theorem（Sen 1970）**：定義 $\bar{F}(x) = \frac{1}{n}\sum_{i=1}^{n}F_i(x)$。

1. 對所有實數 $y$：
   $$
   \Pr\left[X_{(1)} \le y \,\middle|\, (F_1, \dots, F_n)\right] \ge \Pr\left[X_{(1)} \le y \,\middle|\, (\bar{F}, \dots, \bar{F})\right],
   $$
   等號只在 $F_1(y) = \cdots = F_n(y) = \bar{F}(y)$ 時成立。
2. 對整數 $2 \le r \le n - 1$、滿足 $\bar{F}(x) \le \frac{r - 1}{n}$ 的實數 $x$、滿足 $\bar{F}(y) \ge \frac{r}{n}$ 的實數 $y$：
   $$
   \Pr\left[x < X_{(r)} \le y \,\middle|\, (F_1, \dots, F_n)\right] \ge \Pr\left[x < X_{(r)} \le y \,\middle|\, (\bar{F}, \dots, \bar{F})\right],
   $$
   等號只在 $F_i(x)$ 全等於 $\bar{F}(x)$、$F_i(y)$ 全等於 $\bar{F}(y)$ 時成立。
3. 對所有實數 $y$：
   $$
   \Pr\left[X_{(n)} \le y \,\middle|\, (F_1, \dots, F_n)\right] \le \Pr\left[X_{(n)} \le y \,\middle|\, (\bar{F}, \dots, \bar{F})\right],
   $$
   等號只在 $F_1(y) = \cdots = F_n(y) = \bar{F}(y)$ 時成立。

【口頭】
- [▶ 52:29](https://youtu.be/GmkGIYnqIJs?t=3149) 看最小的：用平均分布看，「最矮的 $\le y$」的機率只會變小；分布散開來時，這個機率會比較大。例如教室 10 個人，最矮的矮於 160 公分：如果大家有男有女、不同人種、來自南部或北部、營養不同（分布散開），機率比較大；大家來自同一分布時機率比較小。
- [▶ 54:00](https://youtu.be/GmkGIYnqIJs?t=3240) 中間的 $r$（2 到 $n - 1$）：「排第二矮的落在 150 到 170 公分」，散開來的機率比較大。[▶ 54:30](https://youtu.be/GmkGIYnqIJs?t=3270) 為什麼要做這種轉換：$n$ 很大時要有計算方法；平均分布就是二項分布，後續的信賴區間等很多事情都可以做。
- [▶ 55:00](https://youtu.be/GmkGIYnqIJs?t=3300) 最大的反過來：「最高的矮於 200 公分」，散開來的機率比較小。

### 7.3 Hoeffding 引理（`OR2-50`）

**Lemma（Hoeffding）**：第 $i$ 次試驗成功機率 $p_i$，各次獨立，$S$ 是 $n$ 次試驗的成功次數，$\bar{p} = \frac{p_1 + \cdots + p_n}{n}$，$c$ 是整數。則

$$
\Pr\left[S \le c \,\middle|\, (p_1, \dots, p_n)\right] \le \Pr\left[S \le c \,\middle|\, (\bar{p}, \dots, \bar{p})\right],\qquad 0 \le c \le n\bar{p} - 1;
$$

$$
\Pr\left[S \le c \,\middle|\, (p_1, \dots, p_n)\right] \ge \Pr\left[S \le c \,\middle|\, (\bar{p}, \dots, \bar{p})\right],\qquad n\bar{p} \le c \le n.
$$

$E[S] = n\bar{p}$ 是分界點。

【口頭】
- [▶ 55:33](https://youtu.be/GmkGIYnqIJs?t=3333) Hoeffding 是比較簡單的版本：試驗只有 0 和 1，對通訊來說很多時候就足夠了。[▶ 56:03](https://youtu.be/GmkGIYnqIJs?t=3363) 畫圖：實線是平均的 cdf、虛線是散開來的 cdf；$c$ 在某個值以內虛線在下面，$c$ 比期望值大時虛線追上去。
- [▶ 57:04](https://youtu.be/GmkGIYnqIJs?t=3424) 範圍看起來不一致（$n\bar{p} - 1$ 和 $n\bar{p}$ 之間？），但 $c$ 是整數，其實已經涵蓋全部：例如 $n\bar{p} = 8.2$，第一段是 $c \le 7.2$，即 $c = 0, \dots, 7$；第二段是 $c \ge 8.2$，即 $c = 9, 10, \dots$。

（以下**不是逐字稿內容**，是依講義推論的補充：照例子 $n\bar{p} = 8.2$，第二段 $c \ge 8.2$ 的整數是 $9, 10, \dots$；逐字稿說「8 9 10」，$c = 8$ 其實落在 $(7.2, 8.2)$ 之間，兩段條件都不滿足。所以兩段並沒有涵蓋所有整數，老師說「完全涵蓋」是口誤；$n\bar{p}$ 是整數時才剛好接起來。）

### 7.4 Sen 定理的證明（`OR2-50`–`OR2-53`）

[▶ 58:07](https://youtu.be/GmkGIYnqIJs?t=3487)

**先證 Case 2**（用 Hoeffding 引理）。把第 $i$ 次試驗的「成功」定義為 $[X_i \le y]$，成功機率 $F_i(y)$。則

$$
\begin{aligned}
\Pr\left[X_{(r)} \le y \,\middle|\, (F_1, \dots, F_n)\right]
&= \Pr\left[S > r - 1 \,\middle|\, (F_1(y), \dots, F_n(y))\right] = 1 - \Pr\left[S \le r - 1 \,\middle|\, (F_1(y), \dots, F_n(y))\right] \\
&\begin{cases}
\ge 1 - \Pr\left[S \le r - 1 \,\middle|\, (\bar{F}(y), \dots)\right], & 0 \le r - 1 \le n\bar{F}(y) - 1, \\
\le 1 - \Pr\left[S \le r - 1 \,\middle|\, (\bar{F}(y), \dots)\right], & n\bar{F}(y) \le r - 1 \le n
\end{cases} \\
&\begin{cases}
\ge \Pr\left[X_{(r)} \le y \,\middle|\, (\bar{F}, \dots, \bar{F})\right], & \bar{F}(y) \ge r/n, \\
\le \Pr\left[X_{(r)} \le y \,\middle|\, (\bar{F}, \dots, \bar{F})\right], & \bar{F}(y) \le (r - 1)/n.
\end{cases}
\end{aligned}
$$

（$1 \le r$ 和 $r \le n + 1$ 永遠成立，所以只剩 $\bar{F}(y)$ 的條件。）因此當 $\bar{F}(x) \le \frac{r - 1}{n}$、$\bar{F}(y) \ge \frac{r}{n}$、$r = 2, \dots, n - 1$：

$$
\begin{aligned}
\Pr\left[x < X_{(r)} \le y \,\middle|\, (F_1, \dots, F_n)\right]
&= \Pr\left[X_{(r)} \le y \,\middle|\, (F_i)\right] - \Pr\left[X_{(r)} \le x \,\middle|\, (F_i)\right] \\
&\ge \Pr\left[X_{(r)} \le y \,\middle|\, (\bar{F})\right] - \Pr\left[X_{(r)} \le x \,\middle|\, (\bar{F})\right]
= \Pr\left[x < X_{(r)} \le y \,\middle|\, (\bar{F}, \dots, \bar{F})\right]. \qquad (1)
\end{aligned}
$$

**Case 1 和 Case 3**（`OR2-52`–`OR2-53`）：不等式 (1) 的推導已經證出 $\Pr[X_{(1)} \le y|(F_i)] \ge \Pr[X_{(1)} \le y|(\bar{F})]$（當 $\bar{F}(y) \ge \frac{1}{n}$）和 $\Pr[X_{(n)} \le y|(F_i)] \le \Pr[X_{(n)} \le y|(\bar{F})]$（當 $\bar{F}(y) \le \frac{n-1}{n}$），但定理要求**所有** $y$。用算幾不等式（幾何平均 $\le$ 算術平均）：

$$
\Pr\left[X_{(n)} \le y \,\middle|\, (F_i)\right] = \prod_{i=1}^{n}F_i(y) \le \left(\frac{1}{n}\sum_{i=1}^{n}F_i(y)\right)^n = \bar{F}^n(y) = \Pr\left[X_{(n)} \le y \,\middle|\, (\bar{F})\right],
$$

$$
\Pr\left[X_{(1)} \le y \,\middle|\, (F_i)\right] = 1 - \prod_{i=1}^{n}\left(1 - F_i(y)\right) \ge 1 - \left(\frac{1}{n}\sum_{i=1}^{n}(1 - F_i(y))\right)^n = 1 - \left(1 - \bar{F}(y)\right)^n = \Pr\left[X_{(1)} \le y \,\middle|\, (\bar{F})\right].\qquad\blacksquare
$$

【口頭】
- [▶ 59:10](https://youtu.be/GmkGIYnqIJs?t=3550) 很多時候證完 binary 就證完了 general case：設一個門檻（threshold），$X_i \le y$ 算成功、$X_i > y$ 算失敗。通訊上常用這種 threshold decision maker。
- [▶ 1:01:45](https://youtu.be/GmkGIYnqIJs?t=3705) 這個理論的重要性：$n$ 可能是一萬、每個分布都不一樣，用所有 permutation 去算很可怕；當作平均的一個分布，計算量少很多。[▶ 1:02:15](https://youtu.be/GmkGIYnqIJs?t=3735) 做 optimization 時很常見：如果是 i.i.d.，就是二項分布，非常容易最佳化。
- [▶ 1:02:45](https://youtu.be/GmkGIYnqIJs?t=3765) $r = 1$、$r = n$ 前面已經證完了，為什麼還要再寫：前面的結果有範圍（$\bar{F}(y)$ 要比 $\frac{1}{n}$ 大、比 $\frac{n-1}{n}$ 小），而定理對最小和最大是**所有實數 $y$** 都對。[▶ 1:04:17](https://youtu.be/GmkGIYnqIJs?t=3857) 用算幾不等式就做完了，完全不需要 Hoeffding。統計上把最大、最小拉出來是很容易的。

### 7.5 中位數的 Sen 引理（`OR2-53`）

[▶ 1:04:49](https://youtu.be/GmkGIYnqIJs?t=3889)

**Lemma（Sen 1970）**：

$$
\left|\operatorname{median}\left(X_{(r)}(F_1, \dots, F_n)\right) - \operatorname{median}\left(X_{(r)}(\bar{F}, \dots, \bar{F})\right)\right| \le q_r - q_{r-1},
$$

前提是 $q_r$、$q_{r-1}$ 由 $\bar{F}(q_r) = \frac{r}{n}$、$\bar{F}(q_{r-1}) = \frac{r-1}{n}$ 唯一決定。

【口頭】
- [▶ 1:05:19](https://youtu.be/GmkGIYnqIJs?t=3919) 這比剛剛的定理更有用。$q_r$ 就是平均 cdf 對到 $\frac{r}{n}$ 的反函數值。[▶ 1:05:49](https://youtu.be/GmkGIYnqIJs?t=3949) 若 $\frac{r-1}{n}$ 和 $\frac{r}{n}$ 對回來是同一個值（cdf 在那裡很陡），$q_r - q_{r-1} \approx 0$，散開來的 median 和平均的完全一樣——怎麼散都散不開，median 已經被限制住了。[▶ 1:06:51](https://youtu.be/GmkGIYnqIJs?t=4011) 所以估中位數可以估得很準；什麼時候估得很不準也知道：$\bar{F}$ 在那裡有個平台，$q_r - q_{r-1}$ 差距很大。
- [▶ 1:07:21](https://youtu.be/GmkGIYnqIJs?t=4041) 對一般的 $Q(p)$ 也可以做類似的定理，median 只是 $p = \frac{1}{2}$ 的範例。

### 7.6 精確的聯合密度（`OR2-54`）

[▶ 1:07:51](https://youtu.be/GmkGIYnqIJs?t=4071)

$F_1, \dots, F_n$ 有密度 $f_1, \dots, f_n$。講義寫

$$
f_{(r,s)}\left(x, y \,\middle|\, (F_1, \dots, F_n)\right) = \frac{1}{(r - 1)!(s - r - 1)!(n - s)!}
\begin{vmatrix}
F_1(x) & \cdots & F_n(x) \\
\vdots & & \vdots \\
F_1(x) & \cdots & F_n(x) \\
f_1(x) & \cdots & f_n(x) \\
F_1(y) - F_1(x) & \cdots & F_n(y) - F_n(x) \\
\vdots & & \vdots \\
f_1(y) & \cdots & f_n(y) \\
1 - F_1(y) & \cdots & 1 - F_n(y) \\
\vdots & & \vdots
\end{vmatrix},
$$

其中 $F_i(x)$ 那一列重複 $(r - 1)$ 次、$F_i(y) - F_i(x)$ 那一列重複 $(s - r - 1)$ 次、$1 - F_i(y)$ 那一列重複 $(n - s)$ 次。

（以下**不是逐字稿內容**，是依機率的意義推論的：老師口頭說「用行列式」，但這裡應該是**積和式**（permanent）——和行列式一樣對所有排列求和，只是每一項都取 **+** 號。理由：密度是「把 $n$ 個指標分配到五個群組」的所有方式的機率總和，每一項都是正的機率，不會有負號；而且有重複的列時行列式恆為 0，就不合理了。前面的 $\frac{1}{(r-1)!(s-r-1)!(n-s)!}$ 是在扣掉同一群組內部的重複排列。）

【口頭】[▶ 1:08:21](https://youtu.be/GmkGIYnqIJs?t=4101) 高維時很複雜，維度一高根本沒辦法算：大概到 10×10 以上就很難，20×20 用現在的電腦應該不可能。所以 Sen 的定理（知道兩者的關係）很有用。

---

## 8. 累加和的順序統計量與 Brownian motion（`OR3-2`–`OR3-17`）

[▶ 1:08:52](https://youtu.be/GmkGIYnqIJs?t=4132)

【口頭】basic order statistics 會碰到的重要觀念都介紹完了。接著是一些變化：有時需要了解**累加和的排序**——$S_1, S_2, S_3, \dots$ 是累加到現在的值，有正有負，可能變大也可能變小，排序的是累加之後的數值，叫 cumulative sum。

### 8.1 記號與 invariance principle（`OR3-2`–`OR3-7`）

**記號（`OR3-2`）**：$X_1, \dots, X_n$ 是隨機變數序列，$S_n = X_1 + \cdots + X_n$，$S_0 = 0$；$S_{(1)}, \dots, S_{(n)}$ 是 $S_1, \dots, S_n$ 的順序統計量。

**假設（`OR3-3`）**：$X_1, \dots, X_n$ i.i.d.，均值 0，變異數 $\sigma^2 > 0$。

**Theorem 37.7（Skorohod embedding theorem）**：$X_1, X_2, \dots$ i.i.d.、均值 0、變異數有限，$S_n = X_1 + \cdots + X_n$。則存在非遞減的停止時間序列 $\tau_1, \tau_2, \dots$ 使得
1. $W_{\tau_n}$（Brownian motion 在 $\tau_n$ 的值）和 $S_n$ 同分布；
2. $\tau_1, \tau_2 - \tau_1, \tau_3 - \tau_2, \dots$ i.i.d.，$E[\tau_n - \tau_{n-1}] = E[X_1^2]$，$E[(\tau_n - \tau_{n-1})^2] \le 4E[X_1^4]$。

**Theorem 37.8（`OR3-4`）**：定義 $Y_t^{(n)} = \frac{S_{\lfloor nt\rfloor}}{\sigma\sqrt{n}}$（$0 \le t \le 1$，階梯狀）。若 $E[X_1^4] < \infty$，存在 $\{Z_t^{(n)}\}$ 和 $\{W_t^{(n)}\}$ 使
1. $\{Z_t^{(n)}\}$ 和 $\{Y_t^{(n)}\}$ 有相同的有限維分布；
2. $\{W_t^{(n)}\}$ 是 Brownian motion；
3. $\lim_{n\to\infty}\Pr\left[\sup_{0 \le t \le 1}\left|Z_t^{(n)} - W_t^{(n)}\right| \ge \varepsilon\right] = 0$。

**折線版本（`OR3-5`）**：用同樣的 invariance principle 想法，

$$
\bar{Y}_t^{(n)} = \frac{S_{\lfloor nt\rfloor} + (nt - \lfloor nt\rfloor)X_{\lfloor nt\rfloor + 1}}{\sigma\sqrt{n}} \Rightarrow W_t,\qquad 0 \le t \le 1,
$$

$W_t$ 是 Wiener process（這是連接端點 $\left(\frac{k}{n}, \frac{S_k}{\sigma\sqrt{n}}\right)$ 的折線）。用途（`OR3-5`–`OR3-6`）：

$$
\Pr\left[\sup_{0 \le t \le 1}\bar{Y}_t^{(n)} \le x \wedge \inf_{0 \le t \le 1}\bar{Y}_t^{(n)} \le y \wedge \bar{Y}_1^{(n)} \le z\right]
\xrightarrow{n\to\infty}
\Pr\left[\sup_{0 \le t \le 1}W_t \le x \wedge \inf_{0 \le t \le 1}W_t \le y \wedge W_1 \le z\right].
$$

而 $\frac{S_{(n)}}{\sigma\sqrt{n}} = \sup_t\bar{Y}_t^{(n)}$、$\frac{S_{(1)}}{\sigma\sqrt{n}} = \inf_t\bar{Y}_t^{(n)}$、$\frac{S_n}{\sigma\sqrt{n}} = \bar{Y}_1^{(n)}$，所以

$$
\Pr\left[S_{(n)} \le x\sigma\sqrt{n} \wedge S_{(1)} \le y\sigma\sqrt{n} \wedge S_n \le z\sigma\sqrt{n}\right]
\xrightarrow{n\to\infty}
\Pr\left[\sup_{0 \le t \le 1}W_t \le x \wedge \inf_{0 \le t \le 1}W_t \le y \wedge W_1 \le z\right].
$$

（以下**不是逐字稿內容**，是依折線的定義推論的補充：折線在端點之間是線性的，所以它的 sup、inf 一定發生在端點 $\frac{S_k}{\sigma\sqrt{n}}$（$k = 0, \dots, n$）上；嚴格說 $\sup_t\bar{Y}_t^{(n)} = \max\left(0, \frac{S_{(n)}}{\sigma\sqrt{n}}\right)$，因為 $t = 0$ 時 $\bar{Y}_0 = 0$。講義直接寫等號，是忽略 $S_0 = 0$ 這個端點。）

**獨立不同分布（`OR3-7`）**：令 $\sigma_k^2 = \operatorname{Var}[X_k]$、$E[X_k] = 0$、$s_n^2 = \sigma_1^2 + \cdots + \sigma_n^2$，把折線改用點 $\left(\frac{s_k^2}{s_n^2}, \frac{S_k}{s_n}\right)$ 定義。Prohorov 證明：若 $\frac{S_n}{s_n}$ 收斂到常態，invariance principle 仍成立。

**Theorem**：$X_1, \dots, X_n$ 是零均值的獨立隨機變數，滿足 Lindeberg 條件，則

$$
\Pr\left[S_{(n)} \le xs_n \wedge S_{(1)} \le ys_n \wedge S_n < zs_n\right] \xrightarrow{n\to\infty} \Pr\left[\sup_{0 \le t \le 1}W_t \le x \wedge \inf_{0 \le t \le 1}W_t \le y \wedge W_1 \le z\right].
$$

【口頭】
- [▶ 1:09:52](https://youtu.be/GmkGIYnqIJs?t=4192) 先看結論：為什麼要學 Brownian motion——functional central limit theorem 發現累加之後的值做適當的 normalization，就可以用 Brownian motion 估計它的分布。所以工程上很多人用 Brownian motion 估計東西：明明在做 Poisson，為什麼用 Brownian motion？因為做的是**累加量**，這對任何分布都對。
- [▶ 1:10:52](https://youtu.be/GmkGIYnqIJs?t=4252) 它的來源是 Skorohod embedding theorem（[第 12 集](12-canonical-measure-ninness-slln-brownian-motion-and-berry-esseen.md)講過）。
- [▶ 1:11:23](https://youtu.be/GmkGIYnqIJs?t=4283) 前面的範例是 piecewise 的平台（不連續）；不喜歡不連續，就用直線連起來，或用 interpolation 讓它更平滑，結果一樣都是 Brownian motion。
- [▶ 1:12:24](https://youtu.be/GmkGIYnqIJs?t=4344) 重要結論：要估計**曾經發生過的最大值**（或最小值）的 cdf，$n$ 很大時用 Brownian motion 算就好——Brownian motion 只有三個性質，很好算。[▶ 1:12:54](https://youtu.be/GmkGIYnqIJs?t=4374) 例如「最大值小於 8.2、最小值小於 1.1、最後的值小於 2.2」的機率。
- [▶ 1:13:55](https://youtu.be/GmkGIYnqIJs?t=4435) 不是 i.i.d. 時一樣是 Brownian motion，只是除以個別變異數總和的平方根 $s_n$——不管是 i.i.d. 還是獨立不同分布，$n$ 很大時都是 Brownian motion，這是 invariance principle 很棒的地方。

### 8.2 推廣到 stable process（`OR3-8`）

[▶ 1:14:56](https://youtu.be/GmkGIYnqIJs?t=4496)

**Theorem**：$X_1, \dots, X_n$ i.i.d.，$\frac{S_n}{s_n}$ 依分布收斂到一個零均值、特徵函數為

$$
\varphi(\theta) = \exp\left\{-\sigma^\alpha|\theta|^\alpha\left(1 + i\beta\cdot\operatorname{sign}(\theta)\cdot\tan\frac{\pi\alpha}{2}\right)\right\}
$$

的隨機變數，其中 $\sigma > 0$、$0 < \alpha \le 2$；$|\beta| < 1$（$0 < \alpha < 1$）、$\beta = 0$（$\alpha = 1$）、$|\beta| \le 1$（$1 < \alpha \le 2$）；$\operatorname{sign}(\theta) = 1, 0, -1$（$\theta > 0, = 0, < 0$）。則

$$
\Pr\left[S_{(n)} \le xs_n \wedge S_{(1)} \le ys_n \wedge S_n \le zs_n\right] \xrightarrow{n\to\infty} \Pr\left[\sup_{0 \le t \le 1}Z_t \le x \wedge \inf_{0 \le t \le 1}Z_t \le y \wedge Z_1 \le z\right],
$$

$Z_t$ 是具獨立增量的 **stable process**，$Z_t - Z_s$ 的特徵函數是 $\varphi^{t-s}(\theta)$，$Z_0 = 0$。

（⚠️ 講義此處第二個事件印成「$S_{(n)} \le ys_n$」，依前後文應是 $S_{(1)}$。）

【口頭】
- [▶ 1:14:56](https://youtu.be/GmkGIYnqIJs?t=4496) 這應該是從另一本書得到的獨立結果。教 Brownian motion 之前說過：中央極限定理不一定趨近高斯，可以趨近任何 **infinitely divisible distribution**（Poisson 是一個，高斯是常見的一個），之前用特徵函數的形式表達。[▶ 1:15:28](https://youtu.be/GmkGIYnqIJs?t=4528) $\alpha = 2$ 時就是高斯，可以試試看。
- [▶ 1:16:00](https://youtu.be/GmkGIYnqIJs?t=4560) 這時候極限不是 Brownian motion，而是更廣義的 stable process：Brownian motion 是 Gaussian increment，這裡的增量不見得是高斯；Brownian motion 變成它的一個特例。

（以下**不是逐字稿內容**，是依特徵函數推論的驗算：$\alpha = 2$ 時 $\tan\pi = 0$，$\varphi(\theta) = e^{-\sigma^2\theta^2}$，是變異數 $2\sigma^2$ 的零均值高斯。）

### 8.3 反射原理：$\sup W_t$ 的分布（`OR3-9`–`OR3-11`）

[▶ 1:16:35](https://youtu.be/GmkGIYnqIJs?t=4595)

**問題**：$\Pr\left[\sup_{0 \le t \le 1}W_t \le x\right]$ = ?

固定常數 $x > 0$。因為 $\Pr[W_1 = x] = 0$，

$$
\Pr\left[\sup_{0 \le t \le 1}W_t \ge x\right] = \Pr\left[\sup W_t \ge x \wedge W_1 \ge x\right] + \Pr\left[\sup W_t \ge x \wedge W_1 \le x\right] = \Pr[W_1 \ge x] + \Pr\left[\sup W_t \ge x \wedge W_1 \le x\right].
$$

路徑 $W_t(\omega)$ 對 $t$ 連續，所以存在 $\tau(\omega)$ 使

$$
\left\{\omega : \sup_{0 \le t \le 1}W_t(\omega) \ge x\right\} = \left\{\omega : W_{\tau(\omega)}(\omega) = x\right\},
$$

即 $\left[\sup W_t \ge x\right] = [W_\tau = x]$。

**反射原理（reflection principle，`OR3-10`）**：對停止時間 $\tau$（非負隨機變數），定義

$$
W_t'' = \begin{cases}W_t, & t \le \tau, \\ W_\tau - (W_t - W_\tau), & t \ge \tau.\end{cases}
$$

（$\tau$ 之後以 $W_\tau$ 為鏡子把路徑翻轉。）$W_t''$ 也是 Brownian motion。

由反射原理（`OR3-11`）：

$$
\begin{aligned}
\Pr\left[\sup W_t \ge x \wedge W_1 \le x\right]
&= \Pr[W_\tau = x \wedge W_1 \le x] = \Pr[W_\tau'' = x \wedge W_1'' \le x] \\
&= \Pr[W_\tau = x \wedge 2W_\tau - W_1 \le x]\qquad(\text{第一項取 } t = \tau\text{，第二項取 } t = 1) \\
&= \Pr[W_\tau = x \wedge W_1 \ge x] = \Pr\left[\sup W_t \ge x \wedge W_1 \ge x\right] = \Pr[W_1 \ge x].
\end{aligned}
$$

所以對 $x > 0$：

$$
\Pr\left[\sup_{0 \le t \le 1}W_t \ge x\right] = 2\Pr[W_1 \ge x] = 2\left(1 - \Phi(x)\right),
\qquad
\Pr\left[\sup_{0 \le t \le 1}W_t \le x\right] = \begin{cases}2\Phi(x) - 1, & x > 0, \\ 0, & \text{otherwise}\end{cases} = \max\{0, 2\Phi(x) - 1\}.
$$

【口頭】
- [▶ 1:16:35](https://youtu.be/GmkGIYnqIJs?t=4595) 算起來還算簡單，就一直重複用 embedding 的概念，這對 Brownian motion 的計算非常有用。$W_1 = W_1 - W_0$，根據 Brownian motion 的三大公設是均值 0、變異數 1 的高斯，所以 $W_1$ 落在任何一點的機率都是 0。
- [▶ 1:17:38](https://youtu.be/GmkGIYnqIJs?t=4658) 最後的值都比 8.2 大了，先前有沒有比 8.2 大就不重要，所以 $\Pr[\sup \ge x \wedge W_1 \ge x] = \Pr[W_1 \ge x]$。
- [▶ 1:18:10](https://youtu.be/GmkGIYnqIJs?t=4690) 嵌入一個停止時間 $\tau$，讓 $W_\tau = x$。[▶ 1:18:40](https://youtu.be/GmkGIYnqIJs?t=4720) 反射原理本來講的是小分子在自由空間任意動：走到某處打到平台就反射，入射角等於反射角，動能完全維持——這是 Brownian motion 不合理的地方（沒有能量耗損）。
- [▶ 1:19:12](https://youtu.be/GmkGIYnqIJs?t=4752) 反射之後的過程和原來不是同一個 random process，但它也符合三大公設，所以也是 Brownian motion；算機率只用三大公設，所以帶 $W''$ 也沒關係。[▶ 1:20:13](https://youtu.be/GmkGIYnqIJs?t=4813) 有點像愛因斯坦說光速一定。
- [▶ 1:20:46](https://youtu.be/GmkGIYnqIJs?t=4846) 代 $t = \tau$：在打到障礙物那一點 $W_\tau'' = W_\tau$；代 $t = 1$：$W_1'' = 2W_\tau - W_1$。這是最重要的一步。[▶ 1:21:46](https://youtu.be/GmkGIYnqIJs?t=4906) $W_1$ 比 $x$ 大時，曾經發生過的最大值比 $x$ 大是百分之百會發生的，所以回到 $\Pr[W_1 \ge x]$。[▶ 1:22:17](https://youtu.be/GmkGIYnqIJs?t=4937) 比較小的機率就是 1 減掉比較大的，得到 cdf。

### 8.4 $\sup W_t$ 與 $W_1$ 的聯合分布（`OR3-12`–`OR3-13`）

[▶ 1:22:47](https://youtu.be/GmkGIYnqIJs?t=4967)

$$
\begin{aligned}
\Phi(y) = \Pr[W_1 < y]
&= \Pr\left[\sup W_t < x \wedge W_1 < y\right] + \Pr\left[\sup W_t \ge x \wedge W_1 < y\right] \\
&= \Pr\left[\sup W_t < x \wedge W_1 < y\right] + \Pr[W_\tau'' = x \wedge W_1'' < y] \\
&= \Pr\left[\sup W_t < x \wedge W_1 < y\right] + \Pr[W_\tau = x \wedge 2W_\tau - W_1 < y] \\
&= \Pr\left[\sup W_t < x \wedge W_1 < y\right] + \Pr\left[\sup W_t \ge x \wedge W_1 > 2x - y\right].
\end{aligned}
$$

所以（`OR3-13`）

$$
\Pr\left[\sup_{0 \le t \le 1}W_t < x \wedge W_1 < y\right] = \begin{cases}
\Pr\left[\sup W_t < x\right] = 2\Phi(x) - 1, & y \ge x > 0, \\
\Phi(y) - \Pr\left[\sup W_t \ge x \wedge W_1 > 2x - y\right] = \Phi(y) - \Pr[W_1 > 2x - y] = \Phi(y) + \Phi(2x - y) - 1, & y < x\ (2x - y > x).
\end{cases}
$$

【口頭】
- [▶ 1:23:19](https://youtu.be/GmkGIYnqIJs?t=4999) 一定是用反射原理再做一次，大概知道都是怎麼處理的。
- [▶ 1:24:49](https://youtu.be/GmkGIYnqIJs?t=5089) 分兩種情況（老師一時卡住想了一下）：$2x - y \le x$ 就是 $y \ge x$，例如 $x = 2.1$、$y = 3.2$：曾經發生過的最大值（包含 $W_1$）比 2.1 小，那 $W_1 < 3.2$ 一定成立，不用看，所以等於前面算過的 $\Pr[\sup < x]$。[▶ 1:26:21](https://youtu.be/GmkGIYnqIJs?t=5181) 另一種情況 $2x - y > x$：$W_1 > 2x - y > x$，曾經發生過的最大值一定比 $x$ 大，所以 $\sup \ge x$ 那個條件拿掉，剩下高斯。

### 8.5 $\inf W_t$ 與 $\sup|W_t|$（`OR3-14`–`OR3-15`）

用 $\tau = 0$ 的反射原理（即 $-W_t$ 也是 Brownian motion）：

$$
\Pr\left[\inf_{0 \le t \le 1}W_t < x\right] = \Pr\left[\inf(-W_t) < x\right] = \Pr\left[\sup W_t > -x\right] = 1 - \max\{0, 2\Phi(-x) - 1\} = \min\{1, 2\Phi(x)\}.
$$

重複使用反射原理（細節省略）：

$$
\Pr\left[\sup_{0 \le t \le 1}|W_t| < x\right] = \Pr\left[-x < \inf W_t \le \sup W_t < x\right]
= \sum_{k=-\infty}^{\infty}(-1)^k\left[\Phi((2k + 1)x) - \Phi((2k - 1)x)\right]
= 1 - \frac{4}{\pi}\sum_{k=0}^{\infty}\frac{(-1)^k}{2k + 1}\exp\left\{-\frac{\pi^2(2k + 1)^2}{8x^2}\right\}.
$$

（以下**不是逐字稿內容**，是依級數推論的補充：講義最後一個和式的下標印成 $k = 1$；但用 $x \to \infty$ 檢查，需要 $\frac{4}{\pi}\sum_{k}\frac{(-1)^k}{2k + 1} = 1$，而 $\sum_{k=0}^\infty\frac{(-1)^k}{2k + 1} = \frac{\pi}{4}$（Leibniz 級數），所以應該從 $k = 0$ 起算。這兩頁課堂上沒有講。）

【口頭】[▶ 1:26:53](https://youtu.be/GmkGIYnqIJs?t=5213) 另外的範例概念一樣：用反射原理、代 $\tau = 0$。這裡沒有計算，只是讓大家知道很多計算都是用這樣的概念一步一步推出來的。

### 8.6 Brownian bridge（`OR3-16`–`OR3-17`）

[▶ 1:27:23](https://youtu.be/GmkGIYnqIJs?t=5243)

當關心的是「給定 $S_n = g$」之下 $S_1, \dots, S_n$ 的最大順序統計量，極限過程是 **Brownian bridge** 而不是 Brownian motion。

**定義**：Brownian bridge $\{W_t^{(a)}, 0 \le t \le 1\}$ 是 Wiener process $W_t$ 在 $W_1 = a$ 條件下的過程。

**$\sup_t W_t^{(a)}$ 的分布（`OR3-17`）**：用 §8.4 的結果，

$$
\begin{aligned}
\Pr\left[\sup W_t < x \,\middle|\, a \le W_1 < a + \varepsilon\right]
&= \frac{\Pr\left[\sup W_t < x \wedge W_1 < a + \varepsilon\right] - \Pr\left[\sup W_t < x \wedge W_1 < a\right]}{\Pr[a \le W_1 < a + \varepsilon]} \\
&= \begin{cases}
0, & x \le a, \\
\dfrac{2\Phi(x) - \Phi(a) - \Phi(2x - a)}{\Phi(a + \varepsilon) - \Phi(a)}, & a < x \le a + \varepsilon, \\
\dfrac{\Phi(a + \varepsilon) + \Phi(2x - a - \varepsilon) - \Phi(a) - \Phi(2x - a)}{\Phi(a + \varepsilon) - \Phi(a)}, & x > a + \varepsilon.
\end{cases}
\end{aligned}
$$

令 $\varepsilon \downarrow 0$：

$$
\Pr\left[\sup_{0 \le t \le 1}W_t^{(a)} < x\right] = 1 - e^{-2x(x-a)},\qquad x > a.
$$

（以下**不是逐字稿內容**，是依講義推論的驗算與補充：(a) 極限是導數之比：$\frac{\phi(a) - \phi(2x - a)}{\phi(a)} = 1 - \exp\left\{-\frac{(2x - a)^2 - a^2}{2}\right\} = 1 - e^{-2x(x-a)}$，$\phi$ 是標準常態密度。(b) §8.4 的公式要求 $x > 0$，而 $\sup_t W_t \ge W_0 = 0$；所以這個式子應該在 $x > \max\{0, a\}$ 時成立，$x \le \max\{0, a\}$ 時機率是 0。）

【口頭】
- [▶ 1:27:23](https://youtu.be/GmkGIYnqIJs?t=5243) Bridge 就是橋：吊橋兩端要綁住，中間的繩子可以隨機動。Brownian bridge 就是告訴你一端是 $a$（綁住了）的 Wiener process。對到順序統計量：看 cumulative sum，告訴你最後加總是 200 的前提下，從 $S_1$ 累加到 $S_n$ 的可能變化，就用 Brownian bridge 去估計。
- [▶ 1:28:24](https://youtu.be/GmkGIYnqIJs?t=5304) 曾經發生過的最大值一定不會比 $a$ 小。這是條件機率：$\Pr[A|B] = \frac{\Pr[A \cap B]}{\Pr[B]}$；分母是高斯，分子用前面 Brownian motion 的算法，再讓 $\varepsilon \to 0$。[▶ 1:29:24](https://youtu.be/GmkGIYnqIJs?t=5364) 結果長得很像指數。
- [▶ 1:29:54](https://youtu.be/GmkGIYnqIJs?t=5394) 小結：cumulative sum 要排序，就用 Brownian motion 估計；Brownian motion 的計算用反射原理一個一個算，沒有太複雜的東西。

---

## 9. 誘導順序統計量與絕對順序統計量（`OR4-2`–`OR4-13`）

[▶ 1:30:26](https://youtu.be/GmkGIYnqIJs?t=5426)

### 9.1 定義（`OR4-2`–`OR4-3`）

**誘導順序統計量（`OR4-2`）**：$(X_1, Y_1), \dots, (X_n, Y_n)$ 是 i.i.d. 隨機向量。把二維向量依 $\{Y_i\}$ 由小到大排序，得到 $\left(X_{D(i)}, Y_{(i)}\right)$；$X_{D(1)}, \dots, X_{D(n)}$ 叫 **induced order statistics** 或 **concomitants of order statistics**（伴隨的順序統計量）。

**例子**：$\varphi_1, \dots, \varphi_n$ 是收到的 log-likelihood ratio。組成 $(\varphi_1, |\varphi_1|), \dots, (\varphi_n, |\varphi_n|)$，解碼／解調時依 $\{|\varphi_i|\}$ 排序 $\{\varphi_i\}$。

**絕對順序統計量（`OR4-3`）**：把 $X_1, \dots, X_n$ 依絕對值排序得到 $X_{[1]}, \dots, X_{[n]}$，所以 $\left|X_{[1]}\right| \le \cdots \le \left|X_{[n]}\right|$。

【口頭】
- [▶ 1:30:26](https://youtu.be/GmkGIYnqIJs?t=5426) 通訊上常分析 log-likelihood ratio。排序時常用**絕對值**：$-2.2$ 和 $+2.2$ 的可靠度都是 2.2（一個很像傳 $-1$、一個很像傳 $+1$），信心度要取絕對值。用另一個值（絕對值）排序，就叫 induced。
- [▶ 1:31:59](https://youtu.be/GmkGIYnqIJs?t=5519) concomitant 是「附屬的、伴隨的」，比較不常見的字。
- [▶ 1:32:30](https://youtu.be/GmkGIYnqIJs?t=5550) 記號：圓括號是一般排序；**方括號**是依絕對值排序。方括號的值本身可正可負：例如 $-1.2, +2.1, -3.6$ 依絕對值排序就是這個順序。[▶ 1:33:01](https://youtu.be/GmkGIYnqIJs?t=5581) 分析蠻困難的，但有一個特殊狀況可以做：symmetric random variable。很可惜 log-likelihood ratio 不見得有這個性質，也許可以近似。

### 9.2 對稱與 quasi-symmetric（`OR4-3`–`OR4-6`）

**Proposition（`OR4-3`）**：任何**對稱**的隨機變數 $X$ 滿足

$$
\Pr[X \le x] = \Pr[G|X| \le x],
$$

$G$ 與 $X$ 獨立，$\Pr[G = -1] = \Pr[G = 1] = \frac{1}{2}$。這裡「對稱」指 $\Pr[X \le -|x|] = 1 - \Pr[X \le |x|]$。

**Proposition（Egorov and Nevzorov 1975，`OR4-4`）**：對稱的隨機變數 $X_1, \dots, X_n$，令 $Y_k = |X_k|$。則 $(X_1, \dots, X_n)$ 和 $(B_1Y_1, \dots, B_nY_n)$ 同分布，$B_1, \dots, B_n$ i.i.d.、在 $\{-1, +1\}$ 上等機率，且與 $Y_1, \dots, Y_n$ 獨立。

**定義（quasi-symmetric）**：隨機變數 $X$ 是 quasi-symmetric，若對某個 $0 \le p \le 1$

$$
p\Pr[X < -|x|] = (1 - p)\Pr[X > |x|].
$$

- $p = \frac{1}{2}$：對稱；
- $p = 1$：非負；
- $p = 0$：非正。

**Proposition（`OR4-5`）**：參數 $p$ 的 quasi-symmetric 隨機變數 $X_1, \dots, X_n$，令 $Y_k = |X_k|$，則 $(X_1, \dots, X_n)$ 和 $(B_1Y_1, \dots, B_nY_n)$ 同分布，$B_i$ i.i.d.、$\Pr[B_i = +1] = p$、$\Pr[B_i = -1] = 1 - p$，與 $Y$ 獨立。所以母體是 quasi-symmetric 時可以求出 $X_{[1]}, \dots, X_{[n]}$ 的分布。

**分布（`OR4-6`）**：令 $V_k = -|X_k|$（則 $-Y_{(k)} = V_{(n-k+1)}$）。對所有實數 $x$：

$$
\Pr\left[X_{[k]} < x\right] = \Pr\left[B_kY_{(k)} < x\right] = p\Pr\left[Y_{(k)} < x\right] + (1 - p)\Pr\left[-Y_{(k)} < x\right] = p\Pr\left[Y_{(k)} < x\right] + (1 - p)\Pr\left[V_{(n-k+1)} < x\right].
$$

【口頭】
- [▶ 1:33:31](https://youtu.be/GmkGIYnqIJs?t=5611) 對稱的分布切一半，兩邊一樣；只要知道一半就知道另一半。[▶ 1:34:31](https://youtu.be/GmkGIYnqIJs?t=5671) 取絕對值的 pdf 就是把左半邊拉到右半邊、原來的加倍而已。最後會看到，這種情況下 absolute order statistics 竟然會和高斯連起來。
- [▶ 1:35:01](https://youtu.be/GmkGIYnqIJs?t=5701) 加一個 $G$（$\pm 1$ 各 $\frac{1}{2}$）乘上絕對值，和 $X$ 是同一件事。沒有這個性質能不能做？有點困難；任何函數都可以寫成偶函數加奇函數，從這個角度慢慢分析說不定有些結果，但那是後續的事。
- [▶ 1:35:32](https://youtu.be/GmkGIYnqIJs?t=5732) 1975 年 Egorov 和 Nevzorov——看名字應該是俄國人，他們特別喜歡做這種奇怪的數學題目。
- [▶ 1:36:03](https://youtu.be/GmkGIYnqIJs?t=5763) quasi-symmetric：左右形狀一樣，只是權重差一個倍數，永遠等比例；同樣知道一半就知道另一半。[▶ 1:37:06](https://youtu.be/GmkGIYnqIJs?t=5826) 再推廣：$B$ 不只是 $\pm 1$，說不定也可以做一些事情，那就比較深了。
- [▶ 1:38:39](https://youtu.be/GmkGIYnqIJs?t=5919) 因為 quasi-symmetric，分布完全等效於另外找一個 $B_k$ 乘上對 $Y$（絕對值）排序的值——這是第一步、重點。然後是圓括號的排序，之前的結果都可以用。[▶ 1:39:42](https://youtu.be/GmkGIYnqIJs?t=5982) quasi-symmetry 的重要性在於：一定要找到一個 $V$，讓取絕對值和沒取絕對值能關聯起來，才可以算。

### 9.3 Egorov–Nevzorov 定理：順序統計量的高斯近似（`OR4-7`）

[▶ 1:40:13](https://youtu.be/GmkGIYnqIJs?t=6013)

**Theorem（Egorov and Nevzorov 1976）**：$X_1, \dots, X_n$ i.i.d.，邊際 cdf $F$ 有反函數，密度 $f$ 一階可微且 $\sup_{\{x : f(x) > 0\}}|f'(x)| \le M$。則

$$
\sup_{x \in \mathbb{R}}\left|\Pr\left[\frac{f(q_k)\left(X_{(k)} - q_k\right)}{\beta_2} < x\right] - \Phi(x)\right| \le C\left(\frac{1}{\sqrt{k}} + \frac{1}{\sqrt{n - k + 1}} + \frac{M\beta_2}{f^2(q_k)}\right),
$$

$C$ 是絕對常數，

$$
q_k = F^{-1}\left(\frac{k}{n + 1}\right),\qquad \beta_2 = \frac{\sqrt{k(n - k + 1)}}{(n + 1)\sqrt{n + 2}}.
$$

把它套到 $Y_{(k)}$ 和 $V_{(n-k+1)}$，就能估計 $\Pr\left[X_{[k]} < x\right] = p\Pr\left[Y_{(k)} < x\right] + (1 - p)\Pr\left[V_{(n-k+1)} < x\right]$。

（以下**不是逐字稿內容**，是依講義推論的補充：講義 PDF 文字層的 $\beta_2$ 掉了根號；$\beta_2$ 正好是均勻母體第 $k$ 個順序統計量 $U_{(k)} \sim$ Beta$(k, n - k + 1)$ 的標準差 $\sqrt{\frac{k(n - k + 1)}{(n + 1)^2(n + 2)}}$，而且 `OR4-11` 用到 $\frac{\beta_2\sqrt{n}}{\sqrt{\alpha(1 - \alpha)}} \to 1$，兩者都和上式一致。）

【口頭】
- [▶ 1:40:13](https://youtu.be/GmkGIYnqIJs?t=6013) 呼應之前介紹的高斯：順序統計量竟然可以和高斯串起來，甚至有 Berry-Esseen 型的結果。這個定理講的是圓括號（一般排序）。
- [▶ 1:40:45](https://youtu.be/GmkGIYnqIJs?t=6045) 像 CLT 減掉期望值、除以標準差；這裡減掉的是**分位數** $q_k$——$\frac{k}{n+1}$ 的 quantile。例如 $n = 10$、$k = 6$，排第六的 $X_{(6)}$ 最可能落在 cdf 約 0.6 對應回來的地方，更精確是 $\frac{6}{11}$。[▶ 1:43:17](https://youtu.be/GmkGIYnqIJs?t=6197) 所以順序統計量的「期望值」概念就是分位數，兩者綁得蠻緊；相減之後變成零均值的高斯，非常漂亮。
- [▶ 1:42:16](https://youtu.be/GmkGIYnqIJs?t=6136) 要求密度的微分有界——Berry-Esseen 的證明也用到「高斯 cdf 的微分最多是某個常數」。差距最多是常數乘上 $\frac{1}{\sqrt{k}} + \frac{1}{\sqrt{n - k + 1}}$ 再加上 $M\beta_2$ 那一項；$n$、$k$ 都很大時非常小，所以可以用高斯近似順序統計量。（⚠️ 逐字稿缺字：[▶ 1:42:16](https://youtu.be/GmkGIYnqIJs?t=6136) 逐字稿作「根號π分之一，它就是高斯的PDF的微分最多就是根號π分之一」；依[第 13 集](13-berry-esseen-proof-and-basic-order-statistics.md) `BE-10`，高斯 cdf 的微分（即 pdf）最大值是 $\frac{1}{\sqrt{2\pi}}$。）

### 9.4 套用到絕對順序統計量（`OR4-8`–`OR4-11`）

[▶ 1:43:47](https://youtu.be/GmkGIYnqIJs?t=6227)

**$|X|$ 的 cdf 與 pdf（`OR4-8`）**：$G$、$g$ 是 $|X|$ 的 cdf、pdf，$F$、$f$ 是 $X$ 的。對 $x > 0$，由 quasi-symmetric 條件 $\Pr[X < -x] = \frac{1-p}{p}\Pr[X > x]$：

$$
G(x) = \Pr[-x < X < x] = \Pr[X < x] - \Pr[X < -x] = \frac{1}{p}\left[F(x) - (1 - p)\right] = 1 - \frac{1}{1 - p}F(-x),
$$

所以

$$
g(x) = \frac{1}{p}f(x) = \frac{1}{1 - p}f(-x).
$$

**$-|X|$ 的 cdf 與 pdf（`OR4-9`）**：對 $x < 0$，

$$
\bar{G}(x) = \frac{1}{p}\left[1 - F(-x)\right] = \frac{1}{1 - p}F(x),\qquad \bar{g}(x) = \frac{1}{p}f(-x) = \frac{1}{1 - p}f(x).
$$

兩個分位數：

$$
q_k(G) = G^{-1}\left(\frac{k}{n + 1}\right) = F^{-1}\left(1 - p\,\frac{n - k + 1}{n + 1}\right),\qquad
q_{n-k+1}(\bar{G}) = \bar{G}^{-1}\left(\frac{n - k + 1}{n + 1}\right) = -F^{-1}\left(1 - p\,\frac{n - k + 1}{n + 1}\right).
$$

為方便令 $h = F^{-1}\left(1 - p\,\frac{n - k + 1}{n + 1}\right)$、$\bar{h} = -h$。

（以下**不是逐字稿內容**，是依定義推論的驗算：(a) $\bar{G}(x) = \Pr[-|X| < x] = \Pr[|X| > -x] = 1 - G(-x)$；代入 $G(-x) = 1 - \frac{1}{1-p}F(x)$ 得 $\bar{G}(x) = \frac{1}{1 - p}F(x)$，也等於 $\frac{1}{p}[1 - F(-x)]$。講義 PDF 這一行的文字層排版亂掉，上面的寫法以這個驗算為準。(b) $G(h) = \frac{1}{p}\left[1 - p\frac{n-k+1}{n+1} - (1 - p)\right] = 1 - \frac{n - k + 1}{n + 1} = \frac{k}{n + 1}$，確認 $h = q_k(G)$；$\bar{G}(-h) = \frac{1}{p}[1 - F(h)] = \frac{n - k + 1}{n + 1}$，確認 $-h = q_{n-k+1}(\bar{G})$。）

**改寫 Egorov–Nevzorov 定理（`OR4-10`）**：令 $z = q_k + \frac{\beta_2 x}{f(q_k)}$，

$$
\sup_{z \in \mathbb{R}}\left|\Pr\left[X_{(k)} < z\right] - \Phi\left(\frac{f(q_k)(z - q_k)}{\beta_2}\right)\right| \le C\left(\frac{1}{\sqrt{k}} + \frac{1}{\sqrt{n - k + 1}} + \frac{M\beta_2}{f^2(q_k)}\right).
$$

把 $X_{(k)}$ 換成 $Y_{(k)}$（母體 $G$，分位數 $h$）和 $V_{(n-k+1)}$（母體 $\bar{G}$，分位數 $\bar{h}$）：

$$
\begin{aligned}
&\sup_z\left|\Pr\left[X_{[k]} < z\right] - p\Phi\left(\frac{g(h)(z - h)}{\beta_2}\right) - (1 - p)\Phi\left(\frac{g(h)(z + h)}{\beta_2}\right)\right| \\
&\quad= \sup_z\left|p\Pr\left[Y_{(k)} < z\right] - p\Phi\left(\frac{g(h)(z - h)}{\beta_2}\right) + (1 - p)\Pr\left[V_{(n-k+1)} < z\right] - (1 - p)\Phi\left(\frac{\bar{g}(\bar{h})(z - \bar{h})}{\beta_2}\right)\right| \\
&\quad\le pC\left(\frac{1}{\sqrt{k}} + \frac{1}{\sqrt{n - k + 1}} + \frac{M\beta_2}{g^2(h)}\right) + (1 - p)C\left(\frac{1}{\sqrt{n - k + 1}} + \frac{1}{\sqrt{k}} + \frac{\bar{M}\beta_2}{\bar{g}^2(\bar{h})}\right),
\end{aligned}
$$

其中 $M = \sup|g'| = \frac{1}{p}\sup_{\{x \ge 0 : f(x) > 0\}}|f'(x)|$，而 $\bar{M} = \sup|\bar{g}'| = M$、$\bar{g}(\bar{h}) = g(h)$。

（以下**不是逐字稿內容**，是依 `OR4-8`–`OR4-9` 推論的補充：$\bar{g}(\bar{h}) = \bar{g}(-h) = \frac{1}{p}f(h) = g(h)$，所以第二個 $\Phi$ 的引數 $\frac{\bar{g}(\bar{h})(z - \bar{h})}{\beta_2} = \frac{g(h)(z + h)}{\beta_2}$；$V_{(n-k+1)}$ 對應的 $\beta_2$ 把 $k$ 換成 $n - k + 1$，表達式對稱不變。）

**結果（`OR4-11`）**：

$$
\sup_z\left|\Pr\left[X_{[k]} < z\right] - p\Phi\left(\frac{g(h)(z - h)}{\beta_2}\right) - (1 - p)\Phi\left(\frac{g(h)(z + h)}{\beta_2}\right)\right| \le C\left(\frac{1}{\sqrt{k}} + \frac{1}{\sqrt{n - k + 1}} + \frac{M\beta_2}{g^2(h)}\right).
$$

**取 $k = \alpha n$**：

$$
\frac{\beta_2\sqrt{n}}{\sqrt{\alpha(1 - \alpha)}} = \frac{n\sqrt{(1 - \alpha)n + 1}}{(n + 1)\sqrt{(1 - \alpha)(n + 2)}} = 1 + o(1),\qquad
h = h_{p,\alpha} + o(1) = F^{-1}\left(1 - (1 - \alpha)p\right) + o(1),
$$

不等式變成

$$
\sup_z\left|\Pr\left[X_{[\alpha n]} < z\right] - p\Phi\left(\frac{f(h_{p,\alpha})(z - h_{p,\alpha})\sqrt{n}}{p\sqrt{\alpha(1 - \alpha)}}\right) - (1 - p)\Phi\left(\frac{f(h_{p,\alpha})(z + h_{p,\alpha})\sqrt{n}}{p\sqrt{\alpha(1 - \alpha)}}\right)\right| \le C'\frac{1}{\sqrt{n}}.
$$

【口頭】
- [▶ 1:44:17](https://youtu.be/GmkGIYnqIJs?t=6257) 因為 quasi-symmetric，知道 $X$ 的分布就相當於知道 $|X|$ 的分布。[▶ 1:45:51](https://youtu.be/GmkGIYnqIJs?t=6351) 結論：取絕對值和沒取絕對值的 pdf **形狀完全一樣**，只差一個 $\frac{1}{p}$ 的倍數——只看一半、調整大小讓總和為 1。紅色的部分是說取左半邊也可以，調的量是 $\frac{1}{1-p}$。
- [▶ 1:46:22](https://youtu.be/GmkGIYnqIJs?t=6382) 正的和負的不是一樣嗎？再算一遍是為了等一下用 Egorov–Nevzorov 定理時，要證明正負兩邊考慮起來完全一樣。[▶ 1:46:52](https://youtu.be/GmkGIYnqIJs?t=6412) 用定理時必須看分位數，而 $G$ 和 $\bar{G}$ 的分位數不一樣（一個代 $\frac{k}{n+1}$、一個代 $\frac{n-k+1}{n+1}$），代進去發現只是同一個數值帶正負號。
- [▶ 1:48:23](https://youtu.be/GmkGIYnqIJs?t=6503) 寫的時候有點 abuse of notation：真正要估的是方括號（依絕對值排序）的第 $k$ 個，可以大於 0 也可以小於 0。[▶ 1:49:54](https://youtu.be/GmkGIYnqIJs?t=6594) $M$ 和 $\bar{M}$（微分）完全一樣，$h$ 和 $\bar{h}$ 差一個負號，代進來第三項完全一樣。結果就是兩個高斯用 $p$ 倍和 $1 - p$ 倍相加。
- [▶ 1:50:26](https://youtu.be/GmkGIYnqIJs?t=6626) 這是有人在用的：LLR 的分布很對稱時，用兩個高斯的確可以逼近排序的 cdf，差距可以很小。
- [▶ 1:50:56](https://youtu.be/GmkGIYnqIJs?t=6656) 第二個結果：$k/n$ 是常數 $\alpha$（$n = 10$ 看排第 6，$n = 100$ 看排第 60，$n = 1000$ 看排第 600）。代 $k = \alpha n$，$\frac{\beta_2\sqrt{n}}{\sqrt{\alpha(1-\alpha)}}$ 趨近 1，$h$ 和 $p$、$\alpha$ 有關，右邊 $\le \frac{C'}{\sqrt{n}} \to 0$。

### 9.5 極限：集中在兩個點（`OR4-12`–`OR4-13`）

[▶ 1:51:57](https://youtu.be/GmkGIYnqIJs?t=6717)

$n \to \infty$ 時，

$$
\Pr\left[X_{[\alpha n]} < z\right] \to \begin{cases}0, & z < -h_{p,\alpha}, \\ 1 - p, & -h_{p,\alpha} \le z < h_{p,\alpha}, \\ 1, & z \ge h_{p,\alpha}.\end{cases}
$$

也就是 **$X_{[\alpha n]}$ 依分布收斂到只取兩個值的隨機變數**：$-h_{p,\alpha}$（機率 $1 - p$）和 $h_{p,\alpha}$（機率 $p$）。

- 這個結果是對 quasi-symmetric 母體推出的。
- 1982 年 Egorov 和 Nevzorov 把它推廣到 i.i.d. 母體 $X_1, \dots, X_n$，只要求 $G(x) = \Pr[|X| \le x]$ 有反函數。

**Theorem（`OR4-13`）**：$k/n \to \alpha$（$0 < \alpha < 1$），$g_\alpha = G^{-1}(\alpha)$。母體密度 $f$ 一階可微，$f'(\pm g_\alpha) < \infty$，則

$$
\Pr\left[X_{[k]} < x\right] \xrightarrow{n\to\infty} \begin{cases}0, & x \le g_\alpha\ (\text{講義原文}), \\ \dfrac{\lambda_1}{\lambda_1 + \lambda_2}\ (\text{講義原文}), & -g_\alpha \le x < g_\alpha, \\ 1, & x \ge g_\alpha,\end{cases}
\qquad \lambda_1 = f(g_\alpha),\ \lambda_2 = f(-g_\alpha).
$$

（以下**不是逐字稿內容**，是依 `OR4-12` 推論的：這一頁講義有兩處看起來是筆誤。(a) 第一行應是 $x < -g_\alpha$。(b) 中間那一段是「落在 $-g_\alpha$」的機率，應是 $\frac{\lambda_2}{\lambda_1 + \lambda_2}$：用 quasi-symmetric 的情形檢查，$f(-x) = \frac{1-p}{p}f(x)$，所以 $\frac{\lambda_2}{\lambda_1 + \lambda_2} = \frac{(1-p)/p}{1 + (1-p)/p} = 1 - p$，正好和 `OR4-12` 一致；$\frac{\lambda_1}{\lambda_1 + \lambda_2} = p$ 則不一致。老師在 [▶ 1:54:31](https://youtu.be/GmkGIYnqIJs?t=6871) 也說「$\lambda_1$ 就是落在 $g_\alpha$ 的機率，$\lambda_2$ 是落在 $-g_\alpha$ 的機率」，支持這個更正。另外 $G(h_{p,\alpha}) = \alpha$，所以 $h_{p,\alpha} = g_\alpha$，兩個定理的記號一致。）

【口頭】
- [▶ 1:51:57](https://youtu.be/GmkGIYnqIJs?t=6717) 結論：$n \to \infty$ 時，依絕對值排序的第 $\alpha n$ 個，竟然**集中在兩個數** $\pm h$——因為取絕對值，它有正有負，機率分別是 $p$ 和 $1 - p$。例如把 LLR 依絕對值排序、永遠看排在 60% 的地方，$n$ 越大它就集中在兩個值；這是用數學實證這個現象。
- [▶ 1:52:58](https://youtu.be/GmkGIYnqIJs?t=6778) 這個結果限制很大：一定要 quasi-symmetric，而 LLR 不見得是；不是的話可能要調整，但你知道它怎麼來的。[▶ 1:53:28](https://youtu.be/GmkGIYnqIJs?t=6808) 1982 年推廣到 i.i.d. 母體，只要絕對值的 cdf 有反函數，不需要 quasi-symmetric；結果一樣是集中在 $\pm g_\alpha$，同樣是用高斯近似得到的。
- [▶ 1:55:01](https://youtu.be/GmkGIYnqIJs?t=6901) 這是最後一個影片，剛好教完，這學期就到這裡結束，希望同學都有收穫。

---

## 10. 一頁速查表

### 信賴區間與容忍區間

| 名稱 | 內容 | 關鍵一步 |
|---|---|---|
| 信賴係數（`OR2-25`） | $\pi(r, s, n, p) = \sum_{i=r}^{s-1}\binom{n}{i}p^i(1 - p)^{n-i} \ge 1 - \alpha$，讓 $s - r$ 最小 | $\Pr[X_{(r)} \le Q(p) < X_{(s)}]$ 與 $F$ 無關 |
| 中位數 CI（`OR2-27`–`OR2-29`） | $d = \sqrt{n}\,\Phi^{-1}(1 - \alpha/2)$，$r, s = \lfloor\frac{n+1}{2} \mp \frac{d}{2}\rfloor$；$n = 100$ → $X_{(40)}$、$X_{(60)}$ | 二項分布的常態近似 $2\Phi(d/\sqrt{n}) - 1$ |
| outer / inner（`OR2-31`–`OR2-34`） | $\Pr[X_{(s)} - X_{(r)} \ge Q(q) - Q(p)] \ge I_p(r, \cdot) - I_q(s, \cdot)$ | $\Pr[A \cap B] \ge \Pr A + \Pr B - 1$；$\alpha$ 對半分 |
| 容忍區間（`OR2-35`–`OR2-36`） | $\Pr[F(X_{(s)}) - F(X_{(r)}) \ge \gamma] = 1 - I_\gamma(s - r, n - s + r + 1)$；$n\gamma^{n-1} - (n-1)\gamma^n \le 1 - \beta$ | $F(X_{(r)})$ 是均勻母體的 $U_{(r)}$；$\gamma = 0.95, \beta = 0.9$ → $n = 77$ |

### Markov 性與獨立不同分布

| 名稱 | 內容 | 關鍵一步 |
|---|---|---|
| 條件分布（`OR2-37`–`OR2-38`） | $X_{(s)} \mid X_{(r)} = x$ 是母體 $\frac{f(y)}{1 - F(x)}\mathbb{1}_{y \ge x}$、大小 $n - r$ 的第 $s - r$ 個 | $f_{(r,s)}/f_{(r)}$，指數加總為 $n - r$ |
| Markov（`OR2-39`） | $X_{(1)}, \dots, X_{(n)}$ 是一階 Markov chain | 給定 $X_{(r)}$，之前的都斷開 |
| 指數母體（`OR2-40`–`OR2-42`） | $Y_j = (n - j + 1)(X_{(j)} - X_{(j-1)})$ i.i.d. Exp(1)；加法 Markov chain | $\sum(n - j + 1)(x_j - x_{j-1}) = \sum x_j$；Jacobian $= n!$ |
| 均勻母體（`OR2-43`） | $(U_{(i+1)}/U_{(i)})^i$ i.i.d.；乘法 Markov chain | $-\log U$ 是指數 |
| 高斯（`OR2-46`） | $\bar{X}$ 與 $X_i - \bar{X}$、全距獨立 | 聯合高斯 + 不相關 |
| Sen 定理（`OR2-49`） | 散開的 $F_i$ 讓 $\Pr[X_{(1)} \le y]$ 變大、$\Pr[X_{(n)} \le y]$ 變小、中間 $\Pr[x < X_{(r)} \le y]$ 變大 | Hoeffding 引理（$[X_i \le y]$ 當成功）；算幾不等式 |
| Hoeffding（`OR2-50`） | $c \le n\bar{p} - 1$：$\Pr[S \le c]$ 散開較小；$c \ge n\bar{p}$：較大 | 分界點 $E[S] = n\bar{p}$ |

### 累加和與誘導順序統計量

| 名稱 | 內容 | 關鍵一步 |
|---|---|---|
| Invariance（`OR3-5`–`OR3-7`） | $\Pr[S_{(n)} \le x\sigma\sqrt{n}, S_{(1)} \le y\sigma\sqrt{n}, S_n \le z\sigma\sqrt{n}] \to \Pr[\sup W \le x, \inf W \le y, W_1 \le z]$ | 折線 $\bar{Y}_t^{(n)} \Rightarrow W_t$；不同分布用 $s_n$（Lindeberg） |
| $\sup W$（`OR3-11`） | $\Pr[\sup_{[0,1]}W_t \le x] = \max\{0, 2\Phi(x) - 1\}$ | 反射原理：$W_1'' = 2W_\tau - W_1$ |
| 聯合（`OR3-13`） | $\Pr[\sup W < x, W_1 < y] = 2\Phi(x) - 1$（$y \ge x > 0$）；$\Phi(y) + \Phi(2x - y) - 1$（$y < x$） | 反射後 $W_1 > 2x - y$ |
| $\inf W$（`OR3-14`） | $\Pr[\inf W_t < x] = \min\{1, 2\Phi(x)\}$ | $-W_t$ 也是 BM |
| Brownian bridge（`OR3-17`） | $\Pr[\sup W_t^{(a)} < x] = 1 - e^{-2x(x-a)}$，$x > \max\{0, a\}$ | 對 $a$ 微分後相除 |
| quasi-symmetric（`OR4-4`–`OR4-6`） | $X \overset{d}{=} B\lvert X\rvert$，$\Pr[B = 1] = p$；$\Pr[X_{[k]} < x] = p\Pr[Y_{(k)} < x] + (1 - p)\Pr[V_{(n-k+1)} < x]$ | 符號和絕對值獨立 |
| Egorov–Nevzorov（`OR4-7`） | $\frac{f(q_k)(X_{(k)} - q_k)}{\beta_2} \approx N(0, 1)$，誤差 $C(\frac{1}{\sqrt{k}} + \frac{1}{\sqrt{n-k+1}} + \frac{M\beta_2}{f^2(q_k)})$ | $q_k = F^{-1}(\frac{k}{n+1})$ 扮演期望值 |
| 兩點集中（`OR4-12`–`OR4-13`） | $X_{[\alpha n]} \Rightarrow \pm h_{p,\alpha}$，機率 $p$、$1 - p$ | 兩個高斯的混合，寬度 $\sim \frac{1}{\sqrt{n}}$ |

---

## 11. 與前面集數的連結

| 本集觀念 | 前面在哪裡出現 |
|---|---|
| $\Pr[X_{(r)} \le Q(p) < X_{(s)}]$、不完全 beta、均勻母體的 beta 分布、全距 | [第 13 集](13-berry-esseen-proof-and-basic-order-statistics.md) §6–§9 |
| 二項分布的常態近似有多準：Berry-Esseen | [第 12 集](12-canonical-measure-ninness-slln-brownian-motion-and-berry-esseen.md)、[第 13 集](13-berry-esseen-proof-and-basic-order-statistics.md) |
| Brownian motion 的三大公設、Skorohod embedding、invariance principle | [第 12 集](12-canonical-measure-ninness-slln-brownian-motion-and-berry-esseen.md)（Section 37） |
| 無限可分分布、CLT 不一定收斂到高斯 | [第 11 集](11-lyapunov-dependent-clt-and-infinitely-divisible-distributions.md) |
| Lindeberg 條件 | [第 10 集](10-fourier-series-weyl-criterion-and-lindeberg-clt.md) |

---

## 附：本集一句話總結

> **排序和分位數都只在乎順位，所以 $\Pr[X_{(r)} \le Q(p) < X_{(s)}]$ 和母體無關，可以用來做與分布無關的信賴區間（100 個樣本，排第 40 到第 60 夾住中位數，信心 95%）和容忍區間（77 個樣本）；排序後的序列是 Markov chain，指數母體兩兩相減加權後就是 i.i.d.；獨立不同分布時，Sen 定理把它和平均分布 $\bar{F}$ 比大小；累加和的最大、最小值用 Brownian motion 和反射原理算（$\Pr[\sup W_t \le x] = 2\Phi(x) - 1$）；依絕對值排序的第 $\alpha n$ 個，在 quasi-symmetric 母體下會集中在 $\pm h_{p,\alpha}$ 兩個點。**

---

## ⚠️ 待確認清單

1. 上課日期待補：逐字稿和講義都沒有日期。
2. `OR2-44`–`OR2-45` 高斯母體的例子：講義定義 $Y_j = S_j\sqrt{(n - j + 1)(X_{(j)}^2 - X_{(j-1)}^2)}$ 並說 $Y_j$ 是 i.i.d. 標準常態；但 $X_{(j)}^2 - X_{(j-1)}^2$ 可能是負數，而且變數變換的 Jacobian 不是常數，這個結論在講義現有的推導下不成立，需要查原始文獻（見 §6.3）。

---

*筆記依據陳伯寧教授「通訊高等機率」Lec14 錄影逐字稿（whisper large-v3-turbo，1:55:27）與講義 `15.pdf`（`OR2-24`–`OR2-54`）、`16.pdf`（`OR3-2`–`OR3-17`）、`17.pdf`（`OR4-2`–`OR4-13`）整理。*
