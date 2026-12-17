---
course: 通訊高等機率（陽明交大電機系，109學年度，陳伯寧）
episode: 13
lecture: Lec13
date: 待補
video: https://youtu.be/7Wl0kz2txrw
notes: '講義 `13.pdf`（Berry-Esseen Theorem）`BE-7` ～ `BE-29`；`14.pdf`（Basic Order Statistics）`OR1-2` ～ `OR1-3`；`15.pdf`（Basic Theories On Order Statistics）`OR2-2` ～ `OR2-24`'
---

# 第 13 集 · Lec13：Berry-Esseen 定理的濾波器證明、順序統計量入門 [▶ 影片](https://youtu.be/7Wl0kz2txrw)

← 上一集：[12](12-canonical-measure-ninness-slln-brownian-motion-and-berry-esseen.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[14](14-confidence-intervals-markov-order-statistics-cumulative-sums-and-induced-order-statistics.md) →

> **課程**：通訊高等機率（Advanced Probability for Communications，課號 `ECM9028`），陽明交大電機系 109 學年度 — 第 13 集
> **講者**：陳伯寧教授（Po-Ning Chen）
> **來源**：YouTube 錄影逐字稿（2:01:43，whisper large-v3-turbo）＋ 講義 `13.pdf` `BE-7`–`BE-29`、`14.pdf` `OR1-2`–`OR1-3`、`15.pdf` `OR2-2`–`OR2-24`
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：逐字稿第一行（`[00:00]`）開頭「homepage DammieLand and Jetory ensuing變數 Graham e.ondskani seller-prone」是錄影開頭的雜音，略過。whisper 將「Berry-Esseen」聽成「Berry-Essene / Berry Asin / Buried of Sin / Burial Sincere」，「Esseen」聽成「Ascene」，「Lyapunov」聽成「Liapunov / 里阿彭隆」，「Feller」聽成「Feathers」，「Shiganov」聽成「Shkangarov」，「time domain（時域）」聽成「Time Domain / titleman / Tile Domain / tine domain / Title面 / tidal domain / 食欲」，「傅立葉轉換」聽成「複裂轉換 / 幅列轉換 / 負列轉換 / 敷列轉換 / 復列轉換 / 負率的轉換」，「lemma」聽成「Lamma」，「sinc」聽成「sync」，「truncation」聽成「tuncation」，「convolution」聽成「combolution」，「supremum」聽成「Supreme X / Supremium / supremant / Suprement」，「bound」聽成「bomb / bund / bunded / 棒」，「loose」聽成「路子 / lose」，「Taylor」聽成「Tiler / 胎的 / 態勒 / titer」，「η（eta）」聽成「ETA / ε / 1塔 / 1分之1ta」，「γ」有時寫成「r」（老師自己說明投影片上下用了兩個符號），「Central Limit Theorem」聽成「Central Limit Zero / 中壓鑑定理 / 中華基金」，「大數法則」聽成「大術法則」，「order statistics」聽成「order式 / Odysic / O2 / orderty / Alder / older state / older時期 / older here」，「incomplete beta function」聽成「impromplete beta function」，「Euler」聽成「Uler / uter / U的」，「beta distribution」聽成「β distribution」，「confidence interval」聽成「competent interval / confident interval」，「quantile」聽成「quantial / 框台 / 框檯」，「outlier」聽成「outliner」，「threshold」聽成「stretch hold」，「Poisson」聽成「prozone」，「non-decreasing」聽成「non-decreation」，「parent distribution」聽成「parenting / PairsDivision / parent issue」。以下正文一律依講義還原為正確術語，不再逐處標註。

> 這一集分兩半。**前半（約 56 分鐘）把 Berry-Esseen 定理證完**，老師用通訊的觀點把證明分三段：(1) **時域 Lemma**：把差距 $H - \Phi$ 當成訊號，通過一個對稱、帶限的濾波器 $v_T$；只用「高斯 cdf 的斜率最多 $\frac{1}{\sqrt{2\pi}}$」和「濾波器對稱」兩個觀念，就證出**輸出的最大值 bound 住輸入的最大值**；(2) **頻域 Lemma**：特徵函數是 cdf「微分」的傅立葉轉換，摺積變相乘、帶限讓積分範圍有限、取絕對值後 $e^{-j\zeta x}$ 消失，sup over $x$ 就不見了；(3) **定理**：用 $\left|\alpha^n - \beta^n\right| \le n\left|\alpha - \beta\right|\gamma^{n-1}$ 處理 $n$ 次方，用 Taylor 展開帶餘項把差距壓成三階動差，巧妙選 $T$ 與 $\gamma$，得到 $\sup_y\left|H_n(y) - \Phi(y)\right| \le 4.19\frac{\hat{\rho}}{\hat{\sigma}^3\sqrt{n}} \le 5\frac{\hat{\rho}}{\hat{\sigma}^3\sqrt{n}}$。**後半進入順序統計量（order statistics）**：最大值、最小值的分布；第 $r$ 個順序統計量的 cdf 是二項分布的尾端和，也是**不完全 beta 函數** $I_{F(x)}(r, n - r + 1)$；兩個順序統計量的聯合密度；全距（range）；**均勻母體時一切都是 beta 分布**；離散母體要處理「相等」的情況，四重和可化簡成 beta 形式的二重積分；最後是**分位數（quantile）**：$\Pr\left[X_{(r)} \le Q(p) < X_{(s)}\right]$ 與母體分布無關，這是下一集「與分布無關的信賴區間」的基礎。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. Berry-Esseen 回顧與證明的三段架構](#1-berry-esseen-回顧與證明的三段架構)
- [2. 第一段：時域 Lemma——濾波器輸出 bound 住輸入（`BE-7`–`BE-15`）](#2-第一段時域-lemma濾波器輸出-bound-住輸入be-7be-15)
- [3. 第二段：頻域 Lemma——轉到特徵函數（`BE-16`–`BE-20`）](#3-第二段頻域-lemma轉到特徵函數be-16be-20)
- [4. 第三段：Berry-Esseen 定理（常數 5）的證明（`BE-21`–`BE-29`）](#4-第三段berry-esseen-定理常數-5的證明be-21be-29)
- [5. 順序統計量入門（`OR1-2`–`OR1-3`）](#5-順序統計量入門or1-2or1-3)
- [6. 單一與聯合順序統計量的分布（`OR2-2`–`OR2-10`）](#6-單一與聯合順序統計量的分布or2-2or2-10)
- [7. 均勻母體：一切都是 beta 分布（`OR2-11`–`OR2-12`）](#7-均勻母體一切都是-beta-分布or2-11or2-12)
- [8. 離散母體（`OR2-13`–`OR2-20`）](#8-離散母體or2-13or2-20)
- [9. 分位數與「與母體分布無關」（`OR2-21`–`OR2-24`）](#9-分位數與與母體分布無關or2-21or2-24)
- [10. 一頁速查表](#10-一頁速查表)
- [11. 與後續集數的連結](#11-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 講義 |
|---|---|---|
| Berry-Esseen 回顧、常數的歷史、證明的三段架構 | [▶ 00:00](https://youtu.be/7Wl0kz2txrw?t=0) | `BE-3`–`BE-5`（回顧） |
| 時域 Lemma：濾波器、三種情況 | [▶ 07:39](https://youtu.be/7Wl0kz2txrw?t=459) | `BE-7`–`BE-15` |
| 頻域 Lemma：特徵函數、sup 消失 | [▶ 26:03](https://youtu.be/7Wl0kz2txrw?t=1563) | `BE-16`–`BE-20` |
| 定理（常數 5）：$n$ 次方、Taylor、選 $T$ 與 $\gamma$ | [▶ 38:14](https://youtu.be/7Wl0kz2txrw?t=2294) | `BE-21`–`BE-29` |
| 順序統計量：記號、應用 | [▶ 56:10](https://youtu.be/7Wl0kz2txrw?t=3370) | `OR1-2`–`OR1-3` |
| 最大、最小、第 $r$ 個、聯合分布、全距 | [▶ 1:01:47](https://youtu.be/7Wl0kz2txrw?t=3707) | `OR2-2`–`OR2-10` |
| 均勻母體：beta 分布 | [▶ 1:17:47](https://youtu.be/7Wl0kz2txrw?t=4667) | `OR2-11`–`OR2-12` |
| 離散母體：相等的情況、四重和化簡 | [▶ 1:23:53](https://youtu.be/7Wl0kz2txrw?t=5033) | `OR2-13`–`OR2-20` |
| 分位數、中位數、與母體無關 | [▶ 1:46:31](https://youtu.be/7Wl0kz2txrw?t=6391) | `OR2-21`–`OR2-24` |

---

## 1. Berry-Esseen 回顧與證明的三段架構

[▶ 00:00](https://youtu.be/7Wl0kz2txrw?t=0)

【口頭】CLT 發展之後，大家了解到看到的高斯大多是 CLT 的表現：密閉空間、總能量固定、非常多小現象、**沒有任何個體主導整體**（Normal 這個字就是「正常」——社會上也不希望財富過於集中）。但 CLT 要 $n \to \infty$；1900 年左右大家開始問收斂多快，到 1940 年代 Berry 和 Esseen 證出：速度大約是 $\frac{1}{\sqrt{n}}$，前面的係數由**二階和三階動差唯一決定**，而且 $\frac{1}{\sqrt{n}}$ 不能改善。

- [▶ 01:34](https://youtu.be/7Wl0kz2txrw?t=94) 今天交最後一份習題（Homework 12）。之後還會給習題，但直接附解答。
- [▶ 02:35](https://youtu.be/7Wl0kz2txrw?t=155) **Lyapunov（1901）**只做出 $O(n^{-\delta/2})$：$\delta = 1$ 時就是 $\frac{1}{\sqrt{n}}$。若三階動差是無限大，$\beta_3 = \infty$ 這個 bound 就沒用，要降低 $\delta$（例如 $\delta = \frac{1}{2}$，收斂成 $n^{-1/4}$，比較慢）。Lyapunov 用 big-O，沒寫出係數；Berry-Esseen 把 big-O 拿掉，**完全知道差距的大小**。
- [▶ 04:06](https://youtu.be/7Wl0kz2txrw?t=246) 證明方法很多，老師選從通訊的角度看。學通訊大概是所有基礎學科裡對數學要求比較高的一個；其他領域有新結果，也可以試著從通訊的角度理解。
- [▶ 04:36](https://youtu.be/7Wl0kz2txrw?t=276) 常數的歷史（`BE-5`）：Feller 的書（上下兩冊，收集了機率上所有重要理論並附完整證明，「很多人買來供著每天拜一拜但從來不讀」）為了方便用 $C = 6$（獨立）、$3$（i.i.d.）；1972 年 Beek 改善到 $0.7975$；1986 年 Shiganov 到 $0.7655$（i.i.d.）。【口頭】[▶ 05:37](https://youtu.be/7Wl0kz2txrw?t=337) 2000 年後已經改善到 $0.49$ 左右，能不能再改善不知道，大家都在抓小數位數。（⚠️ 待確認：講義沒有這個數字。）

#### 證明的三段架構 [▶ 06:08](https://youtu.be/7Wl0kz2txrw?t=368)

1. **時域（time domain）的 Lemma**：真實的訊號都在時域；頻譜是「人類最美好的想像」。
2. **轉到頻域**：對機率來說就是特徵函數。時域的摺積在頻域是相乘，兩個頻譜直接相乘哪裡變大、哪裡變小非常直觀。
3. **用頻譜證出定理**。

【口頭】學通訊的人最重要的基本背景，是**對頻譜要有直覺**：看到任何訊號都想到頻譜。

---

## 2. 第一段：時域 Lemma——濾波器輸出 bound 住輸入（`BE-7`–`BE-15`）

[▶ 07:39](https://youtu.be/7Wl0kz2txrw?t=459)

### 2.1 濾波器與 Lemma 的敘述（`BE-7`–`BE-8`）

濾波器（第 12 集 §5 已介紹）：

$$
v_T(x) = \frac{1 - \cos(Tx)}{\pi Tx^2} = \frac{2\sin^2(Tx/2)}{\pi Tx^2},\qquad
\omega_T(\zeta) = \int_{-\infty}^{\infty}v_T(x)e^{-j\zeta x}\,dx = \begin{cases}1 - \frac{|\zeta|}{T}, & |\zeta| \le T, \\ 0, & \text{otherwise}.\end{cases}
$$

【口頭】
- 頻譜是高度 $1$、從 $-T$ 到 $T$ 的**三角波**（時域長得很複雜，直接看頻譜就好）。濾波器就是乘上訊號的頻譜：在 $\zeta = 0$ 乘以 $1$ 不變，其他地方慢慢削減。
- [▶ 08:10](https://youtu.be/7Wl0kz2txrw?t=490) 它最重要的作用是**截斷、帶限（band-limited）**；選任何帶限濾波器，後面的證明完全一樣，只是常數不同。不選方波，是因為方波有些步驟需要額外處理。換不同的濾波器可以慢慢改善常數，大概可以到 $0.7$ 幾；老師曾試過找很好的頻譜，再往下就需要更好的證明方法。
- [▶ 09:41](https://youtu.be/7Wl0kz2txrw?t=581) 函數 $h$ 裡面出現 sinc（$\frac{\sin x}{x}$）很自然：學通訊的都知道，把訊號截斷之後自然會出現 sinc 的效應，沒有才奇怪。$h$ 就是濾波器 $v_T$ 從 $u$ 到無限大的積分（用 $h$ 這個字母，因為濾波器設計一般用 $h$ 表示）。

**Lemma（`BE-7`）**：對實數線上任何 cdf $H$，

$$
\sup_{x \in \mathbb{R}}\left|\Delta_T(x)\right| \ge \frac{1}{2}\eta - \frac{6}{T\pi\sqrt{2\pi}}\,h\left(\frac{T\sqrt{2\pi}}{2}\eta\right),
$$

$$
\eta = \sup_{x \in \mathbb{R}}\left|H(x) - \Phi(x)\right|,\qquad
\Delta_T(t) = \int_{-\infty}^{\infty}\left[H(t - x) - \Phi(t - x)\right]v_T(x)\,dx,\qquad
h(u) = \pi u\int_u^\infty v_T\left(\frac{t}{T}\right)\frac{dt}{T}.
$$

$\Delta_T$ 是**濾波器輸出**（輸入 $H - \Phi$ 和 $v_T$ 的摺積），$\eta$ 是**輸入的最大絕對值**。

**整理成 Summary（`BE-8`）**[▶ 11:13](https://youtu.be/7Wl0kz2txrw?t=673)：

$$
\sup_{x}\left|\left[H(x) - \Phi(x)\right] * v_T(x)\right| \ge \sup_x\left|H(x) - \Phi(x)\right|\left(\frac{1}{2} - 3\int_{\sqrt{2\pi}\eta/2}^\infty v_T(y)\,dy\right).
$$

【口頭】[▶ 12:16](https://youtu.be/7Wl0kz2txrw?t=736) 輸出被「輸入 × 一個常數」從下方 bound 住：
- **輸入很大，輸出一定很大**——線性濾波器要反應。
- 輸入很小，輸出**不見得**很小：看的是 $\sup_x$，也就是曾經出現過的瞬間脈衝最大值；摺積是加權平均，可能把很多值累積起來，輸出還是出現很大的脈衝。
- [▶ 13:17](https://youtu.be/7Wl0kz2txrw?t=797) 所以**要量一個誤差，可以在濾波器的輸出去量**。這就是 Berry-Esseen 證明看見的重要事情。

### 2.2 證明：找最大值發生的點（`BE-9`）

[▶ 13:48](https://youtu.be/7Wl0kz2txrw?t=828)

$H$ 右連續、$\Phi$ 連續，所以 $\left|H - \Phi\right|$ 右連續。存在 $x_0$ 使得

- $\eta = \left|H(x_0) - \Phi(x_0)\right|$，或
- $\eta = \lim_{x \uparrow x_0}\left|H(x) - \Phi(x)\right| > \left|H(x_0) - \Phi(x_0)\right|$（從左邊逼近才達到 sup，$x_0$ 本身達不到）。

分三種情況：

- **Case A**：$\eta = H(x_0) - \Phi(x_0)$（$H$ 比較大）；
- **Case B**：$\eta = \Phi(x_0) - H(x_0)$（$H$ 比較小）；
- **Case C**：$\eta = \lim_{x \uparrow x_0}\left|H(x) - \Phi(x)\right| > \left|H(x_0) - \Phi(x_0)\right|$（極限的情況）。

【口頭】[▶ 14:18](https://youtu.be/7Wl0kz2txrw?t=858) $|H - \Phi|$ 不一定非遞減，可能左邊慢慢升到一個很大的值，在右邊變成一個空心圈再下來——最大值存在，但沒有 $x_0$ 代進去剛好等號，這時要用極限逼近。看懂一個 case，就知道其他的。

### 2.3 Case A（`BE-10`–`BE-12`）

[▶ 15:50](https://youtu.be/7Wl0kz2txrw?t=950)

**Step 1：往右移一點**。對 $s > 0$：

$$
H(x_0 + s) - \Phi(x_0 + s) \ge H(x_0) - \Phi(x_0) - \frac{s}{\sqrt{2\pi}} = \eta - \frac{s}{\sqrt{2\pi}}.
$$

理由：$H$ 非遞減，所以 $H(x_0 + s) \ge H(x_0)$；而 $\sup_x\left|\Phi'(x)\right| = \frac{1}{\sqrt{2\pi}}$（標準常態密度最大值在原點），所以 $\Phi(x_0 + s) \le \Phi(x_0) + \frac{s}{\sqrt{2\pi}}$。

【口頭】[▶ 16:20](https://youtu.be/7Wl0kz2txrw?t=980) 這一張唯一的概念就是：**高斯的微分最大是 $\frac{1}{\sqrt{2\pi}}$**。減多一點（減掉 $\frac{s}{\sqrt{2\pi}}$）一定不會超過，所以是 lower bound；這是一個很 loose 的 bound。其他都是技巧。要改善常數，就細緻分析每個點的微分。

**Step 2：取 $s = \frac{\sqrt{2\pi}}{2}\eta - x$**（$|x| < \frac{\sqrt{2\pi}}{2}\eta$ 時 $s > 0$）：

$$
H\left(x_0 + \frac{\sqrt{2\pi}}{2}\eta - x\right) - \Phi\left(x_0 + \frac{\sqrt{2\pi}}{2}\eta - x\right) \ge \eta - \frac{1}{\sqrt{2\pi}}\left(\frac{\sqrt{2\pi}}{2}\eta - x\right) = \frac{1}{2}\eta + \frac{x}{\sqrt{2\pi}},\qquad |x| < \frac{\sqrt{2\pi}}{2}\eta.
$$

【口頭】[▶ 18:22](https://youtu.be/7Wl0kz2txrw?t=1102) 為什麼選 $\frac{\sqrt{2\pi}}{2}\eta$：$\sqrt{2\pi}$ 是為了和 $\frac{1}{\sqrt{2\pi}}$ 消掉；取 $\frac{1}{2}$ 是不希望把 $\eta$ 全部減掉，保留 $\frac{1}{2}\eta$。這裡有改善空間（例如改成 $\frac{3}{4}$），證明的每個細微部分都可以調整，這就是常數一直往下降的原因——當然這是數學家的事。
（⚠️ 逐字稿缺字：[▶ 18:53](https://youtu.be/7Wl0kz2txrw?t=1133) 逐字稿作「從0.7776一直往下降」；講義 `BE-5` 的數字是 $0.7975$（Beek），應是聽錯。）

**Step 3：代入一個點、拆兩段積分**[▶ 19:27](https://youtu.be/7Wl0kz2txrw?t=1167)。另外，對所有 $x$ 都有 $H(x) - \Phi(x) \ge -\eta$（$\eta$ 是最大絕對值）。sup 至少大於任何一個點的值，取點 $x_0 + \frac{\sqrt{2\pi}}{2}\eta$：

$$
\begin{aligned}
\sup_x\left|\Delta_T(x)\right| &\ge \Delta_T\left(x_0 + \frac{\sqrt{2\pi}}{2}\eta\right)
= \int_{-\infty}^{\infty}\left[H\left(x_0 + \tfrac{\sqrt{2\pi}}{2}\eta - x\right) - \Phi\left(x_0 + \tfrac{\sqrt{2\pi}}{2}\eta - x\right)\right]v_T(x)\,dx \\
&\ge \int_{|x| < \eta\sqrt{2\pi}/2}\left(\frac{1}{2}\eta + \frac{x}{\sqrt{2\pi}}\right)v_T(x)\,dx + \int_{|x| \ge \eta\sqrt{2\pi}/2}(-\eta)\,v_T(x)\,dx \\
&= \int_{|x| < \eta\sqrt{2\pi}/2}\frac{1}{2}\eta\,v_T(x)\,dx + \int_{|x| \ge \eta\sqrt{2\pi}/2}(-\eta)\,v_T(x)\,dx. \qquad (3)
\end{aligned}
$$

最後一個等號：$v_T$ **左右對稱**，$\frac{x}{\sqrt{2\pi}}v_T(x)$ 是奇函數，在對稱範圍積分為 $0$。

【口頭】[▶ 20:58](https://youtu.be/7Wl0kz2txrw?t=1258) 濾波器的選擇非常重要：我們很喜歡**對 $y$ 軸對稱**的濾波器（三角波從 $-T$ 到 $T$），一次項才能左右消掉。[▶ 22:28](https://youtu.be/7Wl0kz2txrw?t=1348) 整個證明抓兩個重點：**(1) 濾波器要對稱；(2) 高斯的微分有界，不可能變化太大。**

**Step 4：算尾端面積**（`BE-11`）。令 $I = \int_{|x| \ge \eta\sqrt{2\pi}/2}v_T(x)\,dx$（$v_T$ 總面積是 $\omega_T(0) = 1$，所以 $\int_{|x| < \cdots}v_T = 1 - I$）。代 $x = \frac{u}{T}$：

$$
I = 2\int_{\eta\sqrt{2\pi}/2}^\infty v_T(x)\,dx = 2\int_{\eta T\sqrt{2\pi}/2}^\infty v_T\left(\frac{u}{T}\right)\frac{du}{T} = \frac{4}{\eta T\pi\sqrt{2\pi}}\,h\left(\frac{T\sqrt{2\pi}}{2}\eta\right).
$$

（最後一步：由 $h$ 的定義，$\int_a^\infty v_T(t/T)\frac{dt}{T} = \frac{h(a)}{\pi a}$，代 $a = \frac{T\sqrt{2\pi}}{2}\eta$。）代回 (3)：

$$
\sup_x\left|\Delta_T(x)\right| \ge \frac{1}{2}\eta(1 - I) - \eta I = \frac{1}{2}\eta - \frac{3}{2}\eta I = \frac{1}{2}\eta - \frac{6}{T\pi\sqrt{2\pi}}\,h\left(\frac{T\sqrt{2\pi}}{2}\eta\right).
$$

【口頭】[▶ 21:58](https://youtu.be/7Wl0kz2txrw?t=1318) $h$ 積不出來，所以定義一個函數 $h$ 代表它，只是方便表示。

### 2.4 Case B 與 Case C（`BE-13`–`BE-15`）

[▶ 22:59](https://youtu.be/7Wl0kz2txrw?t=1379)

**Case B**（$H$ 比較小、高斯比較大）：**往左移**。對 $s > 0$，

$$
\Phi(x_0 - s) - H(x_0 - s) \ge \Phi(x_0) - \frac{s}{\sqrt{2\pi}} - H(x_0) = \eta - \frac{s}{\sqrt{2\pi}}
$$

（$H(x_0 - s) \le H(x_0)$；$\Phi(x_0 - s) \ge \Phi(x_0) - \frac{s}{\sqrt{2\pi}}$）。取 $s = \frac{\sqrt{2\pi}}{2}\eta + x$，對 $|x| < \frac{\sqrt{2\pi}}{2}\eta$ 得 $\ge \frac{1}{2}\eta - \frac{x}{\sqrt{2\pi}}$。再用 $\Phi(x) - H(x) \ge -\eta$，看 $-\Delta_T\left(x_0 - \frac{\sqrt{2\pi}}{2}\eta\right)$：

$$
\sup_x\left|\Delta_T(x)\right| \ge -\Delta_T\left(x_0 - \frac{\sqrt{2\pi}}{2}\eta\right) \ge \int_{|x| < \eta\sqrt{2\pi}/2}\left(\frac{1}{2}\eta - \frac{x}{\sqrt{2\pi}}\right)v_T(x)\,dx + \int_{|x| \ge \eta\sqrt{2\pi}/2}(-\eta)v_T(x)\,dx = \frac{1}{2}\eta - \frac{6}{T\pi\sqrt{2\pi}}h\left(\frac{T\sqrt{2\pi}}{2}\eta\right).
$$

【口頭】[▶ 24:02](https://youtu.be/7Wl0kz2txrw?t=1442) 湊出來的形式和 Case A 完全一樣；一次項是加或減不重要，因為濾波器對稱。同樣的概念再用一次而已。

**Case C**（`BE-15`）[▶ 24:33](https://youtu.be/7Wl0kz2txrw?t=1473)：對任何 $0 < \delta < \eta$，存在 $x_0$ 使 $\left|H(x_0) - \Phi(x_0)\right| \ge \eta - \delta \equiv \eta'$。照前兩個 case 做（以 $\eta'$ 代替 $\eta$）得到同樣的不等式；$\eta'$ 可以任意接近 $\eta$，證畢。$\blacksquare$

（以下**不是逐字稿內容**，是依講義推論的細節：Case C 的不等式右邊 $\frac{1}{2}\eta' - \frac{6}{T\pi\sqrt{2\pi}}h\left(\frac{T\sqrt{2\pi}}{2}\eta'\right)$ 要能讓 $\eta' \to \eta$ 取極限，需要 $h$ 連續；由 $h(u) = 1 - \cos u + u\int_u^\infty\frac{\sin x}{x}dx$（第 12 集 §5）可知 $h$ 連續。另外 Case A、B 用的 $x_0$ 在 Case C 裡改成「讓差距 $\ge \eta'$ 的點」，同樣要分 $H$ 大或 $\Phi$ 大兩種。）

【口頭】[▶ 25:03](https://youtu.be/7Wl0kz2txrw?t=1503) 這是為什麼通訊、控制一般只做**線性**濾波器（大學部的課名還叫「線性控制」）：線性可以掌控，非線性沒辦法做這樣的分析，頻譜也更難分析。老師在美國上過非線性控制的課，概念完全不一樣，很多部分要轉成線性來做，不然就要 case by case 的額外技巧。

---

## 3. 第二段：頻域 Lemma——轉到特徵函數（`BE-16`–`BE-20`）

[▶ 26:03](https://youtu.be/7Wl0kz2txrw?t=1563)

**Lemma（`BE-16`）**：對任何**零均值、單位變異數**的 cdf $H$，其特徵函數 $\varphi_H$ 滿足

$$
\eta \le \frac{1}{\pi}\int_{-T}^{T}\left|\varphi_H(\zeta) - e^{-\frac{1}{2}\zeta^2}\right|\frac{d\zeta}{|\zeta|} + \frac{12}{T\pi\sqrt{2\pi}}\,h\left(\frac{T\sqrt{2\pi}}{2}\eta\right),
$$

$\eta$、$h$ 同上一個 Lemma。這個 Lemma 把上一個的 bound 轉到**頻域**（特徵函數的世界）。

### 3.1 證明

**Step 1：$\Delta_T$ 是摺積**（`BE-17`）。$\Delta_T(t) = \int\left[H(t - x) - \Phi(t - x)\right]v_T(x)dx$ 就是 $v_T$ 和 $H - \Phi$ 的摺積。

**Step 2：傅立葉反轉換**。

$$
\frac{d\Delta_T(t)}{dt}\bigg|_{t = x} = \frac{1}{2\pi}\int_{-\infty}^{\infty}e^{-j\zeta x}\left(\varphi_H(\zeta) - e^{-\frac{1}{2}\zeta^2}\right)\omega_T(\zeta)\,d\zeta = \frac{1}{2\pi}\int_{-T}^{T}e^{-j\zeta x}\left(\varphi_H(\zeta) - e^{-\frac{1}{2}\zeta^2}\right)\omega_T(\zeta)\,d\zeta,
$$

第二步用**帶限**（$|\zeta| > T$ 時 $\omega_T = 0$）。

**注意**：$\varphi_H(\zeta)$ 和 $e^{-\zeta^2/2}$ 是對**測度** $dH(x)$、$d\Phi(x)$ 的傅立葉轉換，**不是** $H(x)$、$\Phi(x)$ 本身的傅立葉轉換——事實上 $H$、$\Phi$ 沒有傅立葉轉換。

【口頭】
- [▶ 26:03](https://youtu.be/7Wl0kz2txrw?t=1563) 特徵函數是原訊號在時域的**微分**（$h$、$\varphi'$，即密度）的傅立葉轉換。處理「訊號微分」的傅立葉轉換時，頻域還是相乘，但要**除以 $\zeta$**（$\zeta$ 就是頻率，通訊上用 $f$，$\omega = 2\pi f$）。
- [▶ 29:04](https://youtu.be/7Wl0kz2txrw?t=1744) cdf 為什麼沒有傅立葉轉換：在右端趨近 $1$，總面積是無限大，積分一定爆掉；但微分可以不爆掉，照樣可以做頻譜分析。這是數位通訊沒有深入介紹的：**訊號沒有傅立葉轉換時，可以做它的微分的傅立葉轉換**，這樣的「不穩定系統」照樣可以分析。
- [▶ 29:34](https://youtu.be/7Wl0kz2txrw?t=1774) 傅立葉轉換和微分都是線性的，所以兩個訊號相減的轉換就是轉換相減；摺積在頻域變相乘。因為是線性濾波器，輸入微分，輸出也是微分。

**Step 3：積分回來**（`BE-18`）[▶ 31:34](https://youtu.be/7Wl0kz2txrw?t=1894)。對 $x$ 積分（$e^{-j\zeta x}$ 的積分是 $\frac{e^{-j\zeta x}}{-j\zeta}$）：

$$
\Delta_T(x) = \frac{1}{2\pi}\int_{-T}^{T}e^{-j\zeta x}\,\frac{\varphi_H(\zeta) - e^{-\frac{1}{2}\zeta^2}}{-j\zeta}\,\omega_T(\zeta)\,d\zeta. \qquad (4)
$$

沒有積分常數，因為 $|x| \to \infty$ 時兩邊都趨近 $0$。（$f'(x) = g'(x) \Rightarrow f(x) = g(x) + c$。）

【口頭】[▶ 32:04](https://youtu.be/7Wl0kz2txrw?t=1924) 微分和積分互換：假設函數很 nice、有界，用有界收斂定理（微分就是取極限），不細講。[▶ 32:35](https://youtu.be/7Wl0kz2txrw?t=1955) 積分常數：既然是常數，帶一個值就知道——帶 $x = \pm\infty$，兩邊都趨近 $0$，常數是 $0$。[▶ 33:07](https://youtu.be/7Wl0kz2txrw?t=1987) 投影片上綠色的方塊都是老師加的註解，正式證明不需要，但有了比較容易懂每一步在做什麼。

（以下**不是逐字稿內容**，是依講義推論的補充：(4) 右邊在 $|x| \to \infty$ 趨近 $0$，是 Riemann-Lebesgue 引理（被積函數在 $[-T, T]$ 可積，需要 $\frac{\varphi_H(\zeta) - e^{-\zeta^2/2}}{\zeta}$ 在 $\zeta = 0$ 附近有界——這正是 Lemma 假設「零均值、單位變異數」的用處：此時 $\varphi_H(\zeta) - e^{-\zeta^2/2} = o(\zeta^2)$）。左邊 $\Delta_T(x) \to 0$ 則因為 $H - \Phi$ 在 $\pm\infty$ 都趨近 $0$ 且有界，再由控制收斂定理。）

**Step 4：取絕對值，sup 消失**（`BE-19`）[▶ 33:37](https://youtu.be/7Wl0kz2txrw?t=2017)：

$$
\begin{aligned}
\sup_x\left|\Delta_T(x)\right|
&\le \sup_x\frac{1}{2\pi}\int_{-T}^{T}\left|e^{-j\zeta x}\right|\cdot\left|\varphi_H(\zeta) - e^{-\frac{1}{2}\zeta^2}\right|\cdot\left|\omega_T(\zeta)\right|\frac{d\zeta}{|\zeta|} \\
&\le \frac{1}{2\pi}\int_{-T}^{T}\left|\varphi_H(\zeta) - e^{-\frac{1}{2}\zeta^2}\right|\frac{d\zeta}{|\zeta|}
\qquad\left(\left|e^{-j\zeta x}\right| = 1,\ |\omega_T| \le 1\right).
\end{aligned}
$$

【口頭】[▶ 34:07](https://youtu.be/7Wl0kz2txrw?t=2047) 非常奇妙：取絕對值之後 $\left|e^{-j\zeta x}\right| = 1$，**和 $x$ 無關**，所以 $\sup_x$ 直接拿掉。頻譜的世界裡，時域的參數只出現在 $e^{-j\zeta x}$ 那裡（$f(t) = \int e^{-jt\omega}F(\omega)d\omega$）。**頻譜的好處：可以從頻譜直接看所有發生過的最大值。**

**Step 5：合併**（`BE-20`）。和時域 Lemma 合起來：

$$
\frac{1}{2}\eta - \frac{6}{T\pi\sqrt{2\pi}}h\left(\frac{T\sqrt{2\pi}}{2}\eta\right) \le \sup_x\left|\Delta_T(x)\right| \le \frac{1}{2\pi}\int_{-T}^{T}\left|\varphi_H(\zeta) - e^{-\frac{1}{2}\zeta^2}\right|\frac{d\zeta}{|\zeta|},
$$

乘以 $2$ 就是 Lemma。$\blacksquare$

【口頭】[▶ 36:09](https://youtu.be/7Wl0kz2txrw?t=2169) 中間這一項是**特徵函數相減**——證 CLT 時就是用 Taylor 展開去逼近（展開到一次、二次、三次項，所以動差會出來）。[▶ 37:10](https://youtu.be/7Wl0kz2txrw?t=2230) 做理論分析，要的是**精準的重要概念**；很多學生看了很多證明卻糊裡糊塗。真正解釋好一個證明，是抓到「少了什麼條件就證不出來」。能夠整理是一個非常重要的能力。

---

## 4. 第三段：Berry-Esseen 定理（常數 5）的證明（`BE-21`–`BE-29`）

[▶ 38:14](https://youtu.be/7Wl0kz2txrw?t=2294)

**Theorem（`BE-21`）**：$Y_n = \sum_{i=1}^{n}X_i$ 是 i.i.d. 隨機變數的和，$n \ge 3$。$X_1$ 的均值 $\hat{\mu}$、變異數 $\hat{\sigma}^2$，$\hat{\rho} = E\left[\left|X_1 - \hat{\mu}\right|^3\right]$。令 $H_n$ 是 $\frac{Y_n - E[Y_n]}{\hat{\sigma}\sqrt{n}}$ 的 cdf，則

$$
\sup_{y \in \mathbb{R}}\left|H_n(y) - \Phi(y)\right| \le 5\frac{\hat{\rho}}{\hat{\sigma}^3\sqrt{n}}.
$$

### 4.1 起點與 $n$ 次方的處理（`BE-22`）

**(5)**：把頻域 Lemma 乘以 $\pi$，套到 $H_n$（它的特徵函數是 $\hat{\varphi}\left(\frac{\zeta}{\hat{\sigma}\sqrt{n}}\right)^n$，$\hat{\varphi}$ 是 $X_1 - \hat{\mu}$ 的特徵函數）：

$$
\pi\eta \le \int_{-T}^{T}\left|\hat{\varphi}^n\left(\frac{\zeta}{\hat{\sigma}\sqrt{n}}\right) - e^{-\zeta^2/2}\right|\frac{d\zeta}{|\zeta|} + \frac{12}{T\sqrt{2\pi}}h\left(\frac{T\sqrt{2\pi}}{2}\eta\right). \qquad (5)
$$

【口頭】[▶ 38:44](https://youtu.be/7Wl0kz2txrw?t=2324) 前面乘 $\pi$，只是把右邊原本的 $\frac{1}{\pi}$ 乘過去。

**Lemma（`BE-22`）**：對任何複數 $\alpha$、$\beta$，

$$
\left|\alpha^n - \beta^n\right| \le n\left|\alpha - \beta\right|\gamma^{n-1},\qquad \gamma \ge \max\{|\alpha|, |\beta|\}.
$$

**證明**：令 $r = \gamma$（若 $\gamma = 0$ 則 $\alpha = \beta = 0$，顯然）。$\frac{\alpha}{r}$、$\frac{\beta}{r}$ 都在單位圓內，用前面證 CLT 時的引理（模 $\le 1$ 的複數：$\left|\prod w_i - \prod z_i\right| \le \sum\left|w_i - z_i\right|$）：

$$
\left|\alpha^n - \beta^n\right| = \left|\left(\frac{\alpha}{r}\right)^n - \left(\frac{\beta}{r}\right)^n\right|r^n \le n\left|\frac{\alpha}{r} - \frac{\beta}{r}\right|r^n = n\left|\alpha - \beta\right|r^{n-1}.\qquad\blacksquare
$$

【口頭】[▶ 39:14](https://youtu.be/7Wl0kz2txrw?t=2354) $n$ 次方是因為 i.i.d. 相加。原本的引理要求每個複數都在單位圓內；這裡不知道，而且希望更精準，所以除以 $\gamma$（投影片上面寫 $\gamma$、下面寫 $r$，是同一個東西）。這是稍微改善過的版本。

### 4.2 Taylor 展開（`BE-23`）

[▶ 41:48](https://youtu.be/7Wl0kz2txrw?t=2508)

用上面的 Lemma（$\alpha = \hat{\varphi}\left(\frac{\zeta}{\hat{\sigma}\sqrt{n}}\right)$，$\beta = e^{-\zeta^2/(2n)}$，$\beta^n = e^{-\zeta^2/2}$），再用三角不等式插入 $1 - \frac{\zeta^2}{2n}$：

$$
\begin{aligned}
\left|\hat{\varphi}^n\left(\frac{\zeta}{\hat{\sigma}\sqrt{n}}\right) - e^{-\zeta^2/2}\right|
&\le n\left|\hat{\varphi}\left(\frac{\zeta}{\hat{\sigma}\sqrt{n}}\right) - e^{-\zeta^2/(2n)}\right|\gamma^{n-1} & (6) \\
&\le n\left(\left|\hat{\varphi}\left(\frac{\zeta}{\hat{\sigma}\sqrt{n}}\right) - \left(1 - \frac{\zeta^2}{2n}\right)\right| + \left|1 - \frac{\zeta^2}{2n} - e^{-\zeta^2/(2n)}\right|\right)\gamma^{n-1}, & (7)
\end{aligned}
$$

其中 $\gamma$ 要滿足 $\left|\hat{\varphi}\left(\frac{\zeta}{\hat{\sigma}\sqrt{n}}\right)\right| \le \gamma$ 且 $\left|e^{-\zeta^2/(2n)}\right| \le \gamma$。括號內兩項分別用 Taylor 展開帶餘項：

$$
\left|\hat{\varphi}\left(\frac{\zeta}{\hat{\sigma}\sqrt{n}}\right) - 1 + \frac{\zeta^2}{2n}\right| \le \frac{\hat{\rho}}{6\hat{\sigma}^3n^{3/2}}|\zeta|^3,
\qquad
\left|1 - \frac{\zeta^2}{2n} - e^{-\zeta^2/(2n)}\right| \le \frac{1}{8n^2}\zeta^4.
$$

- 第一個：$\hat{\varphi}(t) = 1 - \frac{\hat{\sigma}^2t^2}{2} + R$，$|R| \le \frac{\hat{\rho}|t|^3}{3!}$（零均值，一次項為 $0$；三顆星不等式），代 $t = \frac{\zeta}{\hat{\sigma}\sqrt{n}}$。
- 第二個：$e^{-y} = 1 - y + R'$，$|R'| \le \frac{y^2}{2}$（$y \ge 0$），代 $y = \frac{\zeta^2}{2n}$。

所以

$$
\left|\hat{\varphi}^n\left(\frac{\zeta}{\hat{\sigma}\sqrt{n}}\right) - e^{-\zeta^2/2}\right| \le n\left(\frac{\hat{\rho}}{6\hat{\sigma}^3n^{3/2}}|\zeta|^3 + \frac{1}{8n^2}\zeta^4\right)\gamma^{n-1}. \qquad (8)
$$

【口頭】[▶ 42:19](https://youtu.be/7Wl0kz2txrw?t=2539)
- 看到這個式子就該想到 Taylor 在原點展開到二次項：需要一階動差（零）、二階動差，upper bound 是三階動差——非常自然。二次項除以 $\sqrt{n}$ 的平方，變成 $\frac{\zeta^2}{n}$。
- [▶ 42:49](https://youtu.be/7Wl0kz2txrw?t=2569) 為什麼高斯那一項用**四次**：標準常態的特徵函數，一、三、五階動差都是 $0$，三次項係數是 $0$，所以「只寫到二次」等於已經展到三次，可以直接用四次 bound，稍微準一點；寫三次對整個證明也夠。
- [▶ 43:50](https://youtu.be/7Wl0kz2txrw?t=2630) Taylor 展開、特徵函數、複數平面上的差距分析，是非常經典的步驟。

### 4.3 選 $\gamma$ 的準備：$|\hat{\varphi}|$ 的上界（`BE-24`）

[▶ 44:20](https://youtu.be/7Wl0kz2txrw?t=2660)

對複數 $z$ 與實數 $b$、$c$：$|z - b| \le c \Rightarrow |z| \le |b| + c$。所以

$$
\left|\hat{\varphi}\left(\frac{\zeta}{\hat{\sigma}\sqrt{n}}\right)\right| \le \left|1 - \frac{\zeta^2}{2n}\right| + \frac{\hat{\rho}}{6\hat{\sigma}^3n^{3/2}}|\zeta|^3 = 1 - \frac{\zeta^2}{2n} + \frac{\hat{\rho}}{6\hat{\sigma}^3n^{3/2}}|\zeta|^3,\qquad\text{若 } \frac{\zeta^2}{2n} \le 1. \qquad (9)
$$

【口頭】
- [▶ 44:50](https://youtu.be/7Wl0kz2txrw?t=2690) 這是很 loose 的 bound。這一步的**目的是選 $\gamma$**：要知道 $|\hat{\varphi}|$ 有多大。每個步驟都有它的目的，要了解它「為什麼」做，而不是只看數學上一步一步是對的。
- [▶ 46:23](https://youtu.be/7Wl0kz2txrw?t=2783) 為什麼 CLT 要 $n$ 很大才比較對：$\zeta$ 是頻率，例如 20000 Hz，平方是 4 億；但除以 $2n$，$n$ 可以趨近無限大，所以 $n$ 大時條件一定成立。
- [▶ 46:54](https://youtu.be/7Wl0kz2txrw?t=2814) $\zeta$ 的範圍是 $[-T, T]$（正好是 (5) 的積分範圍）。這就是為什麼選**帶限**濾波器：有界、帶限的東西都非常好處理。

**選 $T$**[▶ 47:24](https://youtu.be/7Wl0kz2txrw?t=2844)：

$$
T \equiv \frac{\hat{\sigma}^3\sqrt{n}}{\hat{\rho}}\cdot\frac{\sqrt{2}n - 3}{n - 1}.
$$

則對 $|\zeta| \le T$、$n \ge 3$：

$$
\frac{\zeta^2}{2n} \le \frac{T^2}{2n} = \frac{\hat{\sigma}^6}{2\hat{\rho}^2}\left(\frac{\sqrt{2}n - 3}{n - 1}\right)^2 \le \frac{1}{2}\left(\frac{\sqrt{2}n - 3}{n - 1}\right)^2 \le 1.
$$

- 中間用 **Lyapunov 不等式**：$\left(E|X|^2\right)^{1/2} \le \left(E|X|^3\right)^{1/3}$，即 $\hat{\sigma}^3 \le \hat{\rho}$。
- 最後：$\sqrt{2}n - 3 \le \sqrt{2}(n - 1)$（因 $3 \ge \sqrt{2}$），所以 $\left(\frac{\sqrt{2}n - 3}{n - 1}\right)^2 \le 2$。

【口頭】[▶ 47:54](https://youtu.be/7Wl0kz2txrw?t=2874) 比較重要的是前面的 $\frac{\hat{\sigma}^3\sqrt{n}}{\hat{\rho}}$：三階動差、二階動差、$\sqrt{n}$ **一定要有**，這是不能改善的部分；後面那個因子（$\frac{\sqrt{2}n - 3}{n - 1}$）每個人可以選自己的，考試時請選你自己的，證明都對。它是刻意選的，從後面才看得出為什麼。
（⚠️ 逐字稿缺字：[▶ 47:54](https://youtu.be/7Wl0kz2txrw?t=2874) 逐字稿作「1分之1 根號 n 減3」、[▶ 49:27](https://youtu.be/7Wl0kz2txrw?t=2967) 作「根號2n-3」；依講義 `BE-29` 的 $6.52738/(\sqrt{\pi}(2n - 3\sqrt{2}))$ 反推，因子是 $\frac{\sqrt{2}n - 3}{n - 1}$。）

### 4.4 選 $\gamma$（`BE-25`）

[▶ 49:59](https://youtu.be/7Wl0kz2txrw?t=2999)

對 $|\zeta| \le T$，用 $1 + x \le e^x$ 和 $|\zeta|^3 \le T\zeta^2$：

$$
\begin{aligned}
\left|\hat{\varphi}\left(\frac{\zeta}{\hat{\sigma}\sqrt{n}}\right)\right|
&\le 1 - \frac{\zeta^2}{2n} + \frac{\hat{\rho}}{6\hat{\sigma}^3n^{3/2}}|\zeta|^3
\le \exp\left\{-\frac{\zeta^2}{2n} + \frac{\hat{\rho}}{6\hat{\sigma}^3n^{3/2}}|\zeta|^3\right\}
\le \exp\left\{-\frac{\zeta^2}{2n} + \frac{\hat{\rho}T}{6\hat{\sigma}^3n^{3/2}}\zeta^2\right\} \\
&= \exp\left\{-\left(\frac{1}{2n} - \frac{\hat{\rho}T}{6\hat{\sigma}^3n^{3/2}}\right)\zeta^2\right\}
= \exp\left\{-\frac{3 - \sqrt{2}}{6(n - 1)}\zeta^2\right\}.
\end{aligned}
$$

（最後一步：代 $T$，$\frac{\hat{\rho}T}{6\hat{\sigma}^3n^{3/2}} = \frac{\sqrt{2}n - 3}{6n(n - 1)}$，所以括號 $= \frac{3(n - 1) - (\sqrt{2}n - 3)}{6n(n - 1)} = \frac{(3 - \sqrt{2})n}{6n(n - 1)}$。）於是選

$$
\gamma \equiv \exp\left\{-\frac{3 - \sqrt{2}}{6(n - 1)}\zeta^2\right\}.
$$

它也是 $e^{-\zeta^2/(2n)}$ 的上界：需要 $\frac{3 - \sqrt{2}}{6(n - 1)} \le \frac{1}{2n}$，即 $\sqrt{2}n \ge 3$，**$n \ge \frac{3}{\sqrt{2}} \approx 2.12$**。

【口頭】[▶ 50:30](https://youtu.be/7Wl0kz2txrw?t=3030) 整個證明用的都是很 loose 的 bound，但已經夠好；把細節調整就能得到很好的係數（$0.79$、$0.76$，有人做到 $0.49$）。[▶ 51:01](https://youtu.be/7Wl0kz2txrw?t=3061) $|\zeta|^3$ 不能和 $\zeta^2$ 合併，所以取一個 $\zeta$ 用 $T$ bound；代進去之後就知道 $T$ 為什麼要選那個值——**兩項可以對消**。有個 $\sqrt{2}$ 在裡面，所以每個人做出來是 $0.6$ 幾、$0.7$ 幾。

### 4.5 算積分（`BE-26`）

[▶ 52:04](https://youtu.be/7Wl0kz2txrw?t=3124)

把 $\gamma$ 代入 (8)，$\gamma^{n-1} = \exp\left\{-\frac{3 - \sqrt{2}}{6}\zeta^2\right\}$，再把積分範圍放大到整條實數線：

$$
\begin{aligned}
\int_{-T}^{T}\left|\hat{\varphi}^n\left(\frac{\zeta}{\hat{\sigma}\sqrt{n}}\right) - e^{-\zeta^2/2}\right|\frac{d\zeta}{|\zeta|}
&\le \int_{-\infty}^{\infty}\exp\left\{-\frac{3 - \sqrt{2}}{6}\zeta^2\right\}\left(\frac{\hat{\rho}}{6\hat{\sigma}^3\sqrt{n}}\zeta^2 + \frac{1}{8n}|\zeta|^3\right)d\zeta \\
&= \frac{\hat{\rho}}{\hat{\sigma}^3\sqrt{n}}\left(\frac{\sqrt{6\pi}}{2\left(3 - \sqrt{2}\right)^{3/2}} + \frac{\hat{\sigma}^3}{\hat{\rho}}\cdot\frac{9}{2\left(3 - \sqrt{2}\right)^2\sqrt{n}}\right) \\
&\le \frac{\hat{\rho}}{\hat{\sigma}^3\sqrt{n}}\left(\frac{\sqrt{6\pi}}{2\left(3 - \sqrt{2}\right)^{3/2}} + \frac{9}{2\left(3 - \sqrt{2}\right)^2\sqrt{n}}\right)
= \frac{1}{T}\cdot\frac{\sqrt{2}n - 3}{n - 1}\left(\frac{\sqrt{6\pi}}{2\left(3 - \sqrt{2}\right)^{3/2}} + \frac{9}{2\left(3 - \sqrt{2}\right)^2\sqrt{n}}\right). \qquad (10)
\end{aligned}
$$

- 第一個等號：令 $a = \frac{3 - \sqrt{2}}{6}$，$\int_{-\infty}^{\infty}\zeta^2e^{-a\zeta^2}d\zeta = \frac{\sqrt{\pi}}{2a^{3/2}}$、$\int_{-\infty}^{\infty}|\zeta|^3e^{-a\zeta^2}d\zeta = \frac{1}{a^2}$。代入：$\frac{1}{6}\cdot\frac{\sqrt{\pi}}{2a^{3/2}} = \frac{\sqrt{6\pi}}{2(3 - \sqrt{2})^{3/2}}$、$\frac{1}{8a^2} = \frac{9}{2(3 - \sqrt{2})^2}$。
- 不等號：Lyapunov 不等式 $\hat{\sigma} = \left(E|X_1 - \hat{\mu}|^2\right)^{1/2} \le \left(E|X_1 - \hat{\mu}|^3\right)^{1/3} = \hat{\rho}^{1/3}$。
- 最後的等號：由 $T$ 的定義，$\frac{\hat{\rho}}{\hat{\sigma}^3\sqrt{n}} = \frac{1}{T}\cdot\frac{\sqrt{2}n - 3}{n - 1}$。

【口頭】[▶ 52:34](https://youtu.be/7Wl0kz2txrw?t=3154) 用到的工具：Taylor 展開、簡單的複數 bound；有平方、三次方，乘上 $e^{-x^2}$ 都可以積分。本來是 $-T$ 到 $T$，積到正負無限大也可積，就直接積出來；出來滿醜的，整理一下。

### 4.6 收尾：求 $u$ 的上界（`BE-27`–`BE-29`）

[▶ 53:36](https://youtu.be/7Wl0kz2txrw?t=3216)

把 (10) 代入 (5)：

$$
\pi\eta \le \frac{1}{T}\cdot\frac{\sqrt{2}n - 3}{n - 1}\left(\frac{\sqrt{6\pi}}{2\left(3 - \sqrt{2}\right)^{3/2}} + \frac{9}{2\left(3 - \sqrt{2}\right)^2\sqrt{n}}\right) + \frac{12}{T\sqrt{2\pi}}h\left(\frac{T\sqrt{2\pi}}{2}\eta\right).
$$

令 $u \equiv \frac{T\sqrt{2\pi}}{2}\eta$，兩邊乘 $T\sqrt{\pi/2}$（左邊 $\pi\eta\cdot T\sqrt{\pi/2} = \pi u$），等價於

$$
\pi u - 6h(u) \le \frac{\sqrt{\pi}\left(2n - 3\sqrt{2}\right)}{4(n - 1)}\left(\frac{\sqrt{6\pi}}{\left(3 - \sqrt{2}\right)^{3/2}} + \frac{9}{\left(3 - \sqrt{2}\right)^2\sqrt{n}}\right). \qquad (11)
$$

**$u$ 的上界**（`BE-28`）：左邊

$$
\pi u - 6h(u) = \pi u\left(1 - 6\int_u^\infty v_T\left(\frac{t}{T}\right)\frac{dt}{T}\right)
$$

連續、在 $u = 0$ 為 $0$、$u \to \infty$ 時趨近 $\infty$，所以 (11) 有正解，且

$$
u \le \max\left\{a \ge 0 : \pi a - 6h(a) \le \frac{\sqrt{\pi}(2n - 3\sqrt{2})}{4(n - 1)}\left(\frac{\sqrt{6\pi}}{(3 - \sqrt{2})^{3/2}} + \frac{9}{(3 - \sqrt{2})^2\sqrt{n}}\right)\right\}.
$$

又 $\frac{\sqrt{\pi}(2n - 3\sqrt{2})}{4(n - 1)} = \frac{\sqrt{\pi}}{4}\left(2 - \frac{3\sqrt{2} - 2}{n - 1}\right) \le \frac{\sqrt{\pi}}{2}$，且 $n \ge 3$ 時 $\frac{1}{\sqrt{n}} \le \frac{1}{\sqrt{3}}$，所以

$$
u \le \max\left\{a \ge 0 : \pi a - 6h(a) \le \frac{\sqrt{\pi}}{2}\left(\frac{\sqrt{6\pi}}{(3 - \sqrt{2})^{3/2}} + \frac{9}{(3 - \sqrt{2})^2\sqrt{3}}\right)\right\} = 3.26369\ldots
$$

**完成**（`BE-29`）：

$$
\begin{aligned}
\eta = u\frac{2}{T\sqrt{2\pi}} \le 3.26369\cdot\frac{2}{T\sqrt{2\pi}}
&= 6.52738\cdot\frac{(n - 1)}{\sqrt{\pi}\left(2n - 3\sqrt{2}\right)}\cdot\frac{\hat{\rho}}{\hat{\sigma}^3\sqrt{n}}
= \frac{6.52738}{2\sqrt{\pi}}\left(1 + \frac{3\sqrt{2} - 2}{2n - 3\sqrt{2}}\right)\frac{\hat{\rho}}{\hat{\sigma}^3\sqrt{n}} \\
&\le \frac{6.52738}{2\sqrt{\pi}}\left(1 + \frac{3\sqrt{2} - 2}{6 - 3\sqrt{2}}\right)\frac{\hat{\rho}}{\hat{\sigma}^3\sqrt{n}}
= 4.19115\frac{\hat{\rho}}{\hat{\sigma}^3\sqrt{n}} \le 5\frac{\hat{\rho}}{\hat{\sigma}^3\sqrt{n}}.\qquad\blacksquare
\end{aligned}
$$

【口頭】
- [▶ 53:36](https://youtu.be/7Wl0kz2txrw?t=3216) 最後是一個常數乘上 $\frac{1}{T}$，而 $\frac{1}{T}$ 就是 $\frac{\hat{\rho}}{\hat{\sigma}^3\sqrt{n}}$ 乘一個常數，所以完成：$\le C\frac{\hat{\rho}}{\hat{\sigma}^3\sqrt{n}}$。
- [▶ 54:38](https://youtu.be/7Wl0kz2txrw?t=3278) 讓 (11) 成立的 $u$（也就是 $\eta$）不多，$u$ 和 $\eta$ 有絕對的關係；$u$ 最大最大就是 $3.26$。這個數字和 $n$ 有關，取了 $n$ 之後選了 $5$——最後是很技巧性地選一個好用的數字。
- [▶ 55:38](https://youtu.be/7Wl0kz2txrw?t=3338) 這個定理是很多通訊定理的核心：例如分析複雜度時用高斯近似，想知道和真正的值差多少，就用 Berry-Esseen，可以得到非常準確的估計，好幾篇論文都是這樣做。大數法則、CLT 到這裡教得非常完整了。

（以下**不是逐字稿內容**，是依講義推論的補充：(a) $4.19115$ 的驗算：$6 - 3\sqrt{2} \approx 1.75736$，$1 + \frac{3\sqrt{2} - 2}{6 - 3\sqrt{2}} = \frac{4}{6 - 3\sqrt{2}}$，所以常數 $= \frac{6.52738\cdot 2}{\sqrt{\pi}(6 - 3\sqrt{2})} \approx \frac{13.0548}{3.1149} \approx 4.191$。(b)「$u \le \max\{\cdots\}$」用到的是：$u$ 本身屬於那個集合，而且右邊的常數變大時集合只會變大。）

---

## 5. 順序統計量入門（`OR1-2`–`OR1-3`）

[▶ 56:10](https://youtu.be/7Wl0kz2txrw?t=3370)

【口頭】這門課最後一個部分：工程上比較少接觸，但很重要。做網路或偵測（detection）會用到**順序統計量（order statistics）**：很多工程操作稍微**排序**一下會得到更好的結果——解碼時先排序再解碼會更快、效能更好；多天線系統把得到的值排序，選重要的幾個，系統效能會變好。這其實可以是一整學期的課。

**記號（`OR1-2`）**[▶ 57:11](https://youtu.be/7Wl0kz2txrw?t=3431)：把 $X_1, X_2, \dots, X_n$ 由小到大排列，寫成

$$
X_{(1)} \le X_{(2)} \le \cdots \le X_{(n)},
$$

$X_{(i)}$ 稱為**第 $i$ 個順序統計量**（$i$th order statistic）。括號內數字越大，值越大：$X_{(n)}$ 最大、$X_{(1)}$ 最小。

順序統計量這門學問處理這些排序後隨機變數的性質與應用，以及和它們有關的函數，例如：

- **全距（range）** $W_n = X_{(n)} - X_{(1)}$；
- **極端偏差（extreme deviate）** $D_n = X_{(n)} - \bar{X}$，$\bar{X}$ 是 $X_1, \dots, X_n$ 的平均。

**應用（`OR1-3`）**[▶ 58:43](https://youtu.be/7Wl0kz2txrw?t=3523)：

- 若實驗在 $n$ 次結果中有 $k$ 次超過門檻（threshold）就算失敗，則第 $(n - k + 1)$ 個順序統計量給出實驗失敗的機率。
- 樣本少時，**去掉離群值（outlier，極端值）**可以給出更好的估計。

【口頭】
- [▶ 58:43](https://youtu.be/7Wl0kz2txrw?t=3523) 老師以前在業界做過**網路管理**：要抓網路異常。一次異常可能是誤判，所以設一個門檻，例如一天之內某節點有三次異常訊號才派人去看——這就是順序統計量要看的事情。
- [▶ 59:44](https://youtu.be/7Wl0kz2txrw?t=3584) 例子：量 10 次溫度（$n = 10$），有 2 次（$k = 2$）超過攝氏 40 度系統可能異常。$10 - 2 + 1 = 9$，就看排第九的 $X_{(9)}$：$X_{(9)}$ 和 $X_{(10)}$ 是最大和次大，$X_{(9)} > 40$ 的機率就是發生異常的機率。
- [▶ 1:00:46](https://youtu.be/7Wl0kz2txrw?t=3646) 整個順序統計量分三部分：(1) 基本的順序統計量，包含**信賴區間**（「明天濕冷天氣機率 30%」這種說法的來源）；(2) **induced order statistics**；(3) 順序統計量和 CLT 的關係——順序統計量也會出現高斯。內容來自三本不同的書，老師把重點抽出來。

---

## 6. 單一與聯合順序統計量的分布（`OR2-2`–`OR2-10`）

**假設**：$X_1, \dots, X_n$ i.i.d.，邊際 cdf 為 $F$。

### 6.1 兩端：最大與最小（`OR2-2`）

[▶ 1:01:47](https://youtu.be/7Wl0kz2txrw?t=3707)

$$
F_{(n)}(x) = \Pr\left[X_{(n)} \le x\right] = \Pr\left[\max_{1 \le i \le n}X_i \le x\right] = \Pr[X_1 \le x \wedge \cdots \wedge X_n \le x] = \Pr[X_1 \le x]\cdots\Pr[X_n \le x] = F^n(x),
$$

$$
F_{(1)}(x) = \Pr\left[X_{(1)} \le x\right] = 1 - \Pr\left[X_{(1)} > x\right] = 1 - \left(1 - F(x)\right)^n.
$$

【口頭】最大值 $\le x$ 就是每一個都 $\le x$，獨立所以相乘。$F$ 在 $0$ 到 $1$ 之間，越乘越小，形狀往大的方向偏——這就是**極值（extreme）**。最小值 $> x$ 就是每一個都 $> x$。

### 6.2 第 $r$ 個：二項和 = 不完全 beta 函數（`OR2-3`–`OR2-4`）

[▶ 1:03:18](https://youtu.be/7Wl0kz2txrw?t=3798)

$$
F_{(r)}(x) = \Pr\left[X_{(r)} \le x\right] = \Pr\left[\text{至少 } r \text{ 個 } X_i \le x\right] = \sum_{i=r}^{n}\binom{n}{i}F^i(x)\left[1 - F(x)\right]^{n-i} = I_{F(x)}(r, n - r + 1).
$$

其中，對 $a > 0$、$b > 0$、$0 \le p \le 1$，

$$
I_p(a, b) = \frac{\int_0^p t^{a-1}(1 - t)^{b-1}\,dt}{\int_0^1 t^{a-1}(1 - t)^{b-1}\,dt}
$$

是**不完全 beta 函數**（incomplete beta function）。一個有名的結果：

$$
\sum_{i=r}^{n}\binom{n}{i}p^i(1 - p)^{n-i} = I_p(r, n - r + 1).
$$

【口頭】
- [▶ 1:03:50](https://youtu.be/7Wl0kz2txrw?t=3830) $X_{(9)} \le 40$（安全）就是「至少 9 個比 40 小、最多 1 個比 40 大」，所以是 $i = 9$ 和 $i = 10$ 兩項：$i = 9$ 時 $\binom{10}{9}F^9(1 - F)^1$。這就是**二項分布**。
- [▶ 1:05:23](https://youtu.be/7Wl0kz2txrw?t=3923) 二項和的形式不適合求**密度**（要微分）。不完全 beta 函數雖然是積分形式，但完全等於這個和，而且可以微分。二項分布在網路（有或沒有、傳或不傳）和通訊的世界都非常常見，多了這個背景很有用。

**密度**（`OR2-4`）[▶ 1:06:28](https://youtu.be/7Wl0kz2txrw?t=3988)：若 $X$ 有密度 $f$，$X_{(r)}$ 也有，

$$
f_{(r)}(x) = \frac{d}{dx}I_{F(x)}(r, n - r + 1) = \frac{d}{dx}\frac{\int_0^{F(x)}t^{r-1}(1 - t)^{n-r}dt}{\int_0^1 t^{r-1}(1 - t)^{n-r}dt} = \frac{1}{B(r, n - r + 1)}F^{r-1}(x)\left[1 - F(x)\right]^{n-r}f(x),
$$

其中 $B(a, b) = \int_0^1 t^{a-1}(1 - t)^{b-1}dt = \frac{\Gamma(a)\Gamma(b)}{\Gamma(a + b)}$ 是 **Euler beta 函數**，$\Gamma(a) = \int_0^\infty t^{a-1}e^{-t}dt$ 是 Euler gamma 函數。

【口頭】分母是常數；對分子微分，就是把積分上限 $F(x)$ 代進被積函數、再乘上 $F'(x) = f(x)$——大一微積分。

### 6.3 兩個順序統計量的聯合密度（`OR2-5`–`OR2-7`）

[▶ 1:07:00](https://youtu.be/7Wl0kz2txrw?t=4020)

設 $1 \le r < s \le n$，$X_{(r)}$、$X_{(s)}$ 的聯合密度 $f_{(r,s)}(x, y)$ 存在。$x > y$ 時 $f_{(r,s)}(x, y) = 0$（排第 $s$ 的一定不比排第 $r$ 的小）。$x < y$ 時，事件

$$
\left[x < X_{(r)} \le x + \delta x\right] \wedge \left[y < X_{(s)} \le y + \delta y\right]
$$

可以描述成（`OR2-5`）：

1. $(r - 1)$ 個 $X$ 小於 $x$；
2. 1 個 $X$ 落在 $x$ 和 $x + \delta x$ 之間；
3. $(s - r - 1)$ 個 $X$ 落在 $x + \delta x$ 和 $y$ 之間；
4. 1 個 $X$ 落在 $y$ 和 $y + \delta y$ 之間；
5. $(n - s)$ 個 $X$ 大於 $y + \delta y$。

```
 r−1 個   1   s−r−1 個   1   n−s 個
───────┼─────┼──────────┼─────┼──────
       x   x+δx         y   y+δy
```

所以（`OR2-6`）機率約為

$$
\frac{n!}{(r - 1)!\,1!\,(s - r - 1)!\,1!\,(n - s)!}F^{r-1}(x)\left[F(x + \delta x) - F(x)\right]\left[F(y) - F(x + \delta x)\right]^{s-r-1}\left[F(y + \delta y) - F(y)\right]\left[1 - F(y)\right]^{n-s}.
$$

除以 $\delta x\,\delta y$、令兩者趨近 $0$，對 $x < y$：

$$
f_{(r,s)}(x, y) = \frac{n!}{(r - 1)!\,(s - r - 1)!\,(n - s)!}F^{r-1}(x)f(x)\left[F(y) - F(x)\right]^{s-r-1}f(y)\left[1 - F(y)\right]^{n-s}.
$$

【口頭】
- [▶ 1:08:02](https://youtu.be/7Wl0kz2txrw?t=4082) 例子：排第 7 的是 32 度、排第 9 的是 39 度的機率。排第七是 32 度，所以有 6 個比 32 度低，1 個在 32 度附近，$9 - 7 - 1 = 1$ 個在 32 和 39 度之間，1 個在 39 度附近，$10 - 9 = 1$ 個超過 39 度。用這個圖就很清楚所有的狀況。
- [▶ 1:09:02](https://youtu.be/7Wl0kz2txrw?t=4142) 十個數字亂排，有 $10!$ 種排序，再除以每一群內部的階乘——排列組合最基本的概念。心中有那個圖，推導就不會難。

**$k$ 個順序統計量（`OR2-7`）**[▶ 1:10:03](https://youtu.be/7Wl0kz2txrw?t=4203)：對 $x_1 < x_2 < \cdots < x_k$（$n_1 < \cdots < n_k$），

$$
f_{(n_1, \dots, n_k)}(x_1, \dots, x_k) = n!\left(\prod_{j=1}^{k}f(x_j)\right)\prod_{j=0}^{k}\frac{\left[F(x_{j+1}) - F(x_j)\right]^{n_{j+1} - n_j - 1}}{(n_{j+1} - n_j - 1)!},
$$

其中 $x_0 = -\infty$、$x_{k+1} = \infty$、$n_0 = 0$、$n_{k+1} = n + 1$。

【口頭】[▶ 1:10:36](https://youtu.be/7Wl0kz2txrw?t=4236) 例如 $X_{(3)}, X_{(5)}, X_{(7)}, X_{(9)}$，舉一反三。若問 $X_{(7)} = 39$、$X_{(9)} = 32$ 的機率，一定是 $0$：排第九的一定要比排第七的大，這是排序理論的基本概念。中間的「$-1$」是因為每個點本身都要扣掉一個。

### 6.4 聯合 cdf（`OR2-8`）

[▶ 1:12:09](https://youtu.be/7Wl0kz2txrw?t=4329)

對 $1 \le r < s \le n$，$x < y$：

$$
\begin{aligned}
F_{(r,s)}(x, y) &= \Pr\left[\text{至少 } r \text{ 個 } X \le x \text{ 且至少 } s \text{ 個 } X \le y\right]
= \sum_{j=s}^{n}\sum_{i=r}^{j}\Pr\left[\text{恰 } i \text{ 個 } X \le x \text{ 且恰 } j \text{ 個 } X \le y\right] \\
&= \sum_{j=s}^{n}\sum_{i=r}^{j}\frac{n!}{i!\,(j - i)!\,(n - j)!}F^i(x)\left[F(y) - F(x)\right]^{j-i}\left[1 - F(y)\right]^{n-j}.
\end{aligned}
$$

對 $x \ge y$：

$$
F_{(r,s)}(x, y) = \Pr\left[\text{至少 } r \text{ 個 } X \le x \text{ 且至少 } s \text{ 個 } X \le y\right] = \Pr\left[\text{至少 } s \text{ 個 } X \le y\right] = F_{(s)}(y).
$$

【口頭】
- [▶ 1:12:09](https://youtu.be/7Wl0kz2txrw?t=4329) 兩種表示式：**排列組合的和**、**不完全 beta 函數**，完全等效，各有利弊；離散的時候排列組合的寫法有必要。
- [▶ 1:14:11](https://youtu.be/7Wl0kz2txrw?t=4451) $x \ge y$ 的例子：10 個數字，「至少 7 個 $\le 39$ 度」且「至少 9 個 $\le 32$ 度」。若至少 9 個 $\le 32$，那至少 7 個 $\le 39$ 一定發生，所以前者是多餘的事件。對 $x$ 來說是常數，cdf 是平的、微分都是 $0$——反映這種情況不會發生（密度為 $0$）。

### 6.5 全距的分布（`OR2-9`–`OR2-10`）

[▶ 1:15:12](https://youtu.be/7Wl0kz2txrw?t=4512)

令 $W_{(r,s)} = X_{(s)} - X_{(r)}$。由聯合密度，對 $w > 0$：

$$
\omega_{(r,s)}(w) = \int_{-\infty}^{\infty}f_{(r,s)}(x, w + x)\,dx.
$$

最常分析的是最大減最小（$r = 1$、$s = n$）：

$$
f_{(1,n)}(x, y) = \frac{n!}{(n - 2)!}f(x)\left[F(y) - F(x)\right]^{n-2}f(y),\qquad
\omega_{(1,n)}(w) = \int_{-\infty}^{\infty}\frac{n!}{(n - 2)!}f(x)f(w + x)\left[F(w + x) - F(x)\right]^{n-2}dx.
$$

**全距的 cdf**（`OR2-10`）：交換積分順序，先對 $z$ 積分：

$$
\begin{aligned}
\Omega_{(1,n)}(w) &= \int_0^w\int_{-\infty}^{\infty}\frac{n!}{(n - 2)!}f(x)f(z + x)\left[F(z + x) - F(x)\right]^{n-2}dx\,dz
= \int_{-\infty}^{\infty}\frac{n!}{(n - 2)!}f(x)\int_0^w f(z + x)\left[F(z + x) - F(x)\right]^{n-2}dz\,dx \\
&= \int_{-\infty}^{\infty}\frac{n!}{(n - 2)!}f(x)\left[\frac{1}{n - 1}\left[F(z + x) - F(x)\right]^{n-1}\right]_{z=0}^{z=w}dx
= \int_{-\infty}^{\infty}nf(x)\left[F(w + x) - F(x)\right]^{n-1}dx.
\end{aligned}
$$

【口頭】
- [▶ 1:15:43](https://youtu.be/7Wl0kz2txrw?t=4543) 全距就是用聯合密度積分：第一個是 $x$，第二個是 $w + x$，寬度 $w$ 一定是正的，因為排序後第九個一定比第七個大。
- [▶ 1:16:45](https://youtu.be/7Wl0kz2txrw?t=4605) 從雙重積分簡化成一重積分是有意義的：數學軟體做 symbolic 積分時，雙重積分常常做不出來，一重的會給你；就算積不出來，也可以用數學軟體很簡單地畫圖。

---

## 7. 均勻母體：一切都是 beta 分布（`OR2-11`–`OR2-12`）

[▶ 1:17:47](https://youtu.be/7Wl0kz2txrw?t=4667)

【口頭】這個例子**非常重要**，和後面的課題有關，不是一般說明性的範例。$[0, 1)$ 上的均勻分布在網路、通訊上很常見——幾乎都是用它來產生高斯。

**Example（`OR2-11`）**：$f(x) = 1$（$0 \le x < 1$），其他為 $0$，所以 $F(x) = x$。

- $F_{(r)}(x) = I_{F(x)}(r, n - r + 1) = I_x(r, n - r + 1)$（$0 \le x < 1$）。
- $0 \le x < 1$ 時
  $$
  f_{(r)}(x) = \frac{1}{B(r, n - r + 1)}x^{r-1}(1 - x)^{n-r},
  $$
  所以 $X_{(r)}$ 是 **beta 分布**。
- $1 \le r < s \le n$、$0 \le x \le y \le 1$ 時
  $$
  f_{(r,s)}(x, y) = \frac{n!}{(r - 1)!\,(s - r - 1)!\,(n - s)!}x^{r-1}(y - x)^{s-r-1}(1 - y)^{n-s}.
  $$

**全距（`OR2-12`）**[▶ 1:20:51](https://youtu.be/7Wl0kz2txrw?t=4851)：$0 \le x \le y = w + x \le 1$，所以 $x$ 從 $0$ 到 $1 - w$：

$$
\begin{aligned}
\omega_{(r,s)}(w) &= \frac{n!}{(r - 1)!(s - r - 1)!(n - s)!}\int_0^{1-w}x^{r-1}\left((w + x) - x\right)^{s-r-1}\left(1 - (w + x)\right)^{n-s}dx \\
&= \frac{n!}{(r - 1)!(s - r - 1)!(n - s)!}w^{s-r-1}\int_0^{1-w}x^{r-1}\left((1 - w) - x\right)^{n-s}dx \\
&= \frac{n!}{(r - 1)!(s - r - 1)!(n - s)!}w^{(s-r)-1}(1 - w)^{n-(s-r)}\int_0^1 z^{r-1}(1 - z)^{n-s}dz \qquad (x = z(1 - w)) \\
&= \frac{n!}{(r - 1)!(s - r - 1)!(n - s)!}w^{(s-r)-1}(1 - w)^{n-(s-r)}\cdot\frac{(r - 1)!(n - s)!}{(n + r - s)!} \\
&= \frac{n!}{\left((s - r) - 1\right)!\left(n - (s - r)\right)!}w^{(s-r)-1}(1 - w)^{n-(s-r)}.
\end{aligned}
$$

（第三行：$x^{r-1}((1 - w) - x)^{n-s}dx = (1 - w)^{r-1+n-s+1}z^{r-1}(1 - z)^{n-s}dz$。第四行：$B(r, n - s + 1) = \frac{\Gamma(r)\Gamma(n - s + 1)}{\Gamma(n + r - s + 1)}$。）

全距**也是 beta 分布**，而且**只和 $s - r$ 有關**，和個別的 $r$、$s$ 無關。$\blacksquare$

【口頭】
- [▶ 1:21:52](https://youtu.be/7Wl0kz2txrw?t=4912) 看到 $x^{r-1}(1 - w - x)^{n-s}$ 就要敏感：這是 beta 的樣子。均勻母體時，個別的順序統計量是 beta、全距也是 beta，不停地重複出現。
- [▶ 1:22:22](https://youtu.be/7Wl0kz2txrw?t=4942) 這個特性會用在**信賴區間**（「明天 26 到 30 度之間，信心 30%」）。怎麼把一般分布轉到這裡：**用 cdf 做映射**。$F(X)$ 在 $0$ 到 $1$ 之間、是均勻分布；而且 cdf 非遞減，映射後**排序不變**（$-0.6 < 3.2$，映射後 $F(-0.6) \le F(3.2)$）。所以都可以回到 $[0, 1)$ 上的均勻、用 beta 分布估計信心指數。

（以下**不是逐字稿內容**，是依機率積分轉換推論的補充：「$F(X)$ 是均勻分布」需要 $F$ 連續；$F$ 有跳躍時（離散母體）就不成立，下一節 §8 會看到這時要改用「區間」$[F(x - 1), F(x))$ 的寫法。）

---

## 8. 離散母體（`OR2-13`–`OR2-20`）

[▶ 1:23:53](https://youtu.be/7Wl0kz2txrw?t=5033)

【口頭】什麼是**母體（parent）**：$X_1, X_2, X_3$ 還沒排序之前的分布叫 parent，排序之後的叫 children——先有父母才有子女，只是概念性的說法。[▶ 1:24:23](https://youtu.be/7Wl0kz2txrw?t=5063) 題外話：最近有新聞說通訊標準決議不准用 master、slave 這兩個字（因為 Black Lives Matter 的爭議），所有標準都要改，master 可能改成 primary；老師個人覺得有點過頭了，不過這是字眼的問題，看個人想法。

### 8.1 單一順序統計量（`OR2-13`）

不失一般性設 $X$ 取值於 $\{0, 1, 2, \dots\}$。$X_{(r)}$ 的分布仍然是

$$
F_{(r)}(x) = \sum_{i=r}^{n}\binom{n}{i}F^i(x)\left[1 - F(x)\right]^{n-i} = I_{F(x)}(r, n - r + 1).
$$

所以對非負整數 $x$：

$$
\Pr\left[X_{(r)} = x\right] = F_{(r)}(x) - F_{(r)}(x - 1) = I_{F(x)}(r, n - r + 1) - I_{F(x-1)}(r, n - r + 1).
$$

【口頭】[▶ 1:25:57](https://youtu.be/7Wl0kz2txrw?t=5157) $F$ 不連續，沒有 pdf，不能微分；只有 pmf，只能用**差分**相減。（值也可以是 $0.1, 0.2, 0.3$，對排序沒有關係。）

### 8.2 兩個順序統計量（`OR2-14`）

聯合 cdf 的公式和連續時一樣（$x < y$ 的雙重和；$x \ge y$ 時等於 $F_{(s)}(y)$）。對非負整數 $x \le y$，用**有界矩形（bounded rectangle）**的加減減加：

$$
\Pr\left[X_{(r)} = x \wedge X_{(s)} = y\right] = \begin{cases}
F_{(r,s)}(x, y) - F_{(r,s)}(x - 1, y) - F_{(r,s)}(x, y - 1) + F_{(r,s)}(x - 1, y - 1), & x \le y, \\
0, & x > y.
\end{cases}
$$

【口頭】[▶ 1:27:29](https://youtu.be/7Wl0kz2txrw?t=5249) 一維是右端減左端；二維是加減減加；三維是立方體的八個角，四個加四個減，隔壁一定變號。

### 8.3 另一種寫法：處理「相等」（`OR2-15`–`OR2-16`）

[▶ 1:28:29](https://youtu.be/7Wl0kz2txrw?t=5309)

對非負整數 $x < y$，一種可能的情形（snapshot）：

| 個數 | 值的範圍 |
|---|---|
| $r - i$（$\le r - 1$） | $< x$ |
| $i + t$ | $= x$ |
| $s - u - (r + t)$ | $> x$ 且 $< y$ |
| $u + j$ | $= y$ |
| $n - (s + j)$ | $> y$ |

記 $p_x = \Pr[X = x]$。這種情形的機率是

$$
A_{i,j,u,t}\,F^{r-i}(x - 1)\,p_x^{i+t}\left[F(y - 1) - F(x)\right]^{s-u-r-t}p_y^{u+j}\left[1 - F(y)\right]^{n-s-j},
\qquad
A_{i,j,u,t} = \frac{n!}{(r - i)!\,(i + t)!\,(s - u - r - t)!\,(u + j)!\,(n - s - j)!}.
$$

條件：$(r - i) \le (r - 1)$、$(s - u) \le (s - 1)$、$j \ge 0$、$t \ge 0$、$r - i \ge 0$、$i + t \ge 1$、$s - u - (r + t) \ge 0$、$u + j \ge 1$、$n - (s + j) \ge 0$。整理成範圍（`OR2-16`）：

$$
\Pr\left[X_{(r)} = x \wedge X_{(s)} = y\right] = \sum_{i=1}^{r}\sum_{j=0}^{n-s}\sum_{u=1}^{s-r}\sum_{t=0}^{s-r-u}A_{i,j,u,t}\,F^{r-i}(x - 1)\,p_x^{i+t}\left[F(y - 1) - F(x)\right]^{s-u-r-t}p_y^{u+j}\left[1 - F(y)\right]^{n-s-j}.
$$

【口頭】
- [▶ 1:29:01](https://youtu.be/7Wl0kz2txrw?t=5341) 離散母體麻煩的地方是**可以相等**：要求排第七的等於 32 度，排第六的也可以是 32 度。排出來可能是「31 31 32 32 32 32 … 39 39 39」，誰在前面誰在後面都沒關係，所以會有 $i + t$ 個 32、$u + j$ 個 39。給定 $r$、$s$ 後有 $i$、$j$、$u$、$t$ 四個整數參數。
- [▶ 1:31:08](https://youtu.be/7Wl0kz2txrw?t=5468) 條件的意思：$r - i \le r - 1$，不然排第七的不會是 32；$i + t \ge 1$，至少一個等於 32；$u + j \ge 1$，至少一個等於 39。
- [▶ 1:32:08](https://youtu.be/7Wl0kz2txrw?t=5528) 範圍逐一推：$i$ 由 $r - i \ge 0$ 與 $r - i \le r - 1$ 得 $1 \le i \le r$；$j$ 由 $j \ge 0$ 與 $n - s - j \ge 0$ 得 $0 \le j \le n - s$；$u \ge 1$（由 $s - u \le s - 1$，所以 $\max\{1 - j, 1\} = 1$），$u + t \le s - r$；$t \ge \max\{1 - i, 0\} = 0$（因 $i \ge 1$）。

### 8.4 化簡成 beta 形式（`OR2-17`–`OR2-20`）

[▶ 1:34:13](https://youtu.be/7Wl0kz2txrw?t=5653)

【口頭】四個 summation 硬算，寫程式可能跑非常久甚至爆掉。就像前面把雙重積分換成一重積分，這種推導雖然好像沒有「解出來」，但對工程上的**數值計算**是有效的，同樣可以發表。

**Step 1：拆係數**（`OR2-17`）。分子分母同乘 $(r - 1)!$、$(s - r - 1)!$、$(n - s)!$ 等（投影片上紅色、藍色的項），再用 $\int_0^1 t^a(1 - t)^b dt = \frac{a!\,b!}{(a + b + 1)!}$（$a, b$ 為非負整數）把 $\frac{(i - 1)!\,t!}{(i + t)!}$ 與 $\frac{j!\,(u - 1)!}{(u + j)!}$ 寫成積分：

$$
A_{i,j,u,t} = C_{rs}\binom{r - 1}{i - 1}\binom{n - s}{j}\binom{s - r - 1}{u - 1}\binom{s - u - r}{t}\left(\int_0^1 z^{i-1}(1 - z)^t dz\right)\left(\int_0^1\theta^j(1 - \theta)^{u-1}d\theta\right),
\qquad C_{rs} = \frac{n!}{(r - 1)!\,(s - r - 1)!\,(n - s)!}.
$$

【口頭】[▶ 1:35:45](https://youtu.be/7Wl0kz2txrw?t=5745) 這樣寫之後，參數 $i$、$j$、$u$、$t$ **各自是一個二項係數**——這是化簡的關鍵，因為二項式的和可以用 $(a + b)^n = \sum\binom{n}{i}a^ib^{n-i}$ 消掉。最後兩個剛好倒過來（$\frac{(i - 1)!\,t!}{(i + t)!}$），不是二項係數，就用 beta 積分表示。

**Step 2：積分與和交換、變數變換**（`OR2-18`）[▶ 1:37:48](https://youtu.be/7Wl0kz2txrw?t=5868)。把和搬進積分裡面，令

$$
w = F(x - 1) + zp_x,\qquad v = F(y) - \theta p_y,
$$

則 $w - F(x - 1) = zp_x$、$F(x) - w = p_x(1 - z)$、$F(y) - v = \theta p_y$、$v - F(y - 1) = (1 - \theta)p_y$，$dw = p_x\,dz$。這樣 $p_x^{i+t}z^{i-1}(1 - z)^t\,dz = \left[w - F(x - 1)\right]^{i-1}\left[F(x) - w\right]^t dw$，$p_y$ 同理。

**Step 3：用二項定理消掉和**（`OR2-19`）[▶ 1:42:25](https://youtu.be/7Wl0kz2txrw?t=6145)：

- $j$：$\sum_{j}\binom{n-s}{j}\left[1 - F(y)\right]^{n-s-j}\left[F(y) - v\right]^j = (1 - v)^{n-s}$；
- $i$：$\sum_{i}\binom{r-1}{i-1}F^{r-i}(x - 1)\left[w - F(x - 1)\right]^{i-1} = w^{r-1}$；
- $t$：$\sum_t\binom{s-u-r}{t}\left[F(y - 1) - F(x)\right]^{s-u-r-t}\left[F(x) - w\right]^t = \left[F(y - 1) - w\right]^{s-u-r}$；
- $u$：$\sum_u\binom{s-r-1}{u-1}\left[v - F(y - 1)\right]^{u-1}\left[F(y - 1) - w\right]^{s-r-u} = (v - w)^{s-r-1}$。

結果：

$$
\Pr\left[X_{(r)} = x \wedge X_{(s)} = y\right] = \frac{n!}{(r - 1)!\,(s - r - 1)!\,(n - s)!}\int_{F(y-1)}^{F(y)}\int_{F(x-1)}^{F(x)}w^{r-1}(v - w)^{s-r-1}(1 - v)^{n-s}\,dw\,dv.
$$

四個 summation 換成**兩個積分**，而且是標準的 beta 形式。

【口頭】[▶ 1:41:54](https://youtu.be/7Wl0kz2txrw?t=6114) 要記得的是**目的**：整個推導是為了把四個 summation 化掉（數值計算太複雜），方法是**湊二項式**。四個參數 $i$、$j$、$u$、$t$ 真的都能化成二項式，這不是巧合，順序統計量常常發生這種事。數學細節可以忘掉，過幾天就會忘；記得概念就好。

**Interesting though（`OR2-20`）**[▶ 1:46:00](https://youtu.be/7Wl0kz2txrw?t=6360)：pmf $\Pr\left[X_{(r)} = x \wedge X_{(s)} = y\right]$ 正好是密度

$$
\begin{cases}\dfrac{n!}{(r - 1)!(s - r - 1)!(n - s)!}w^{r-1}(v - w)^{s-r-1}(1 - v)^{n-s}, & 0 \le w \le v < 1, \\ 0, & \text{otherwise}\end{cases}
$$

在區域 $\left(F(x - 1), F(x)\right) \times \left(F(y - 1), F(y)\right)$ 上的積分。這個密度就是 §7 均勻例子裡的 $f_{(r,s)}$，也就是**均勻 $[0, 1)$ 母體**的順序統計量 $U_{(r)}$、$U_{(s)}$ 的聯合密度。這就像在 $f_{(r,s)}$ 的 cdf 上做分位數（quantile）。

【口頭】[▶ 1:45:00](https://youtu.be/7Wl0kz2txrw?t=6300) 對照單一的情況：二項式可以換成不完全 beta 函數，差異只在下標（積分範圍 $0$ 到 $F(x)$）。聯合分布也是一樣的 beta 形式，只是更高維度——就是一個高維度的不完全 beta 函數。把所有事情映射到 $0$ 到 $1$ 之間，看一個區間（$x$ 軸 $F(x - 1)$ 到 $F(x)$、$y$ 軸 $F(y - 1)$ 到 $F(y)$），積那個範圍就好。

---

## 9. 分位數與「與母體分布無關」（`OR2-21`–`OR2-24`）

### 9.1 分位數是什麼

[▶ 1:46:31](https://youtu.be/7Wl0kz2txrw?t=6391)

【口頭】
- **量化（quantization）**是把某一軸做切分，一般是等切分。非均勻量化可以看成在**另一軸**做均勻量化再映射回來（A-law、μ-law 就是這樣）。
- [▶ 1:47:34](https://youtu.be/7Wl0kz2txrw?t=6454) **分位數（quantile）**就是對 **cdf 的 $y$ 軸**做均勻切分、映射回 $x$ 軸的值。
- [▶ 1:48:05](https://youtu.be/7Wl0kz2txrw?t=6485) 對 §7 的 beta 形式（均勻母體）做一份**分位數查表**，就可以查所有順序統計量的機率，對任何母體分布都可以用。
- [▶ 1:48:36](https://youtu.be/7Wl0kz2txrw?t=6516) 動機：你不知道天氣、河流流量真正的分布 $F$ 是什麼，卻需要估計（例如流速在每分鐘 2 到 3 公里之間的機率、信賴區間）——這時排序理論就有它的重要性。
- [▶ 1:49:37](https://youtu.be/7Wl0kz2txrw?t=6577) **中位數（median）**就是在 $\frac{1}{2}$ 的地方切的分位數。內政部公布每個里的收入除了平均也提供中位數：如果這裡住了一位張忠謀，平均會被拉高，但大部分人可能沒那麼有錢。

### 9.2 Can we establish a parent-distribution-free theory?（`OR2-21`）

[▶ 1:51:08](https://youtu.be/7Wl0kz2txrw?t=6668)

設 $x$ 是中位數，$F(x) = \frac{1}{2}$（離散母體）。則

$$
\begin{aligned}
\Pr\left[X_{(r)} \le x < X_{(s)}\right]
&= \sum_{i=0}^{x}\sum_{j=x+1}^{\infty}\Pr\left[X_{(r)} = i \wedge X_{(s)} = j\right]
= \sum_{i=0}^{x}\sum_{j=x+1}^{\infty}\Pr\left[F(i - 1) \le U_{(r)} < F(i) \wedge F(j - 1) \le U_{(s)} < F(j)\right] \\
&= \sum_{i=0}^{x}\Pr\left[F(i - 1) \le U_{(r)} < F(i) \wedge U_{(s)} \ge F(x)\right]
= \Pr\left[U_{(r)} < F(x) \wedge U_{(s)} \ge F(x)\right]
= \Pr\left[U_{(r)} < \frac{1}{2} \le U_{(s)}\right],
\end{aligned}
$$

**和函數 $F$ 的形狀無關**。（第二個等號用 §8.4 的結論：pmf 是均勻順序統計量密度在矩形上的積分。）

【口頭】[▶ 1:51:08](https://youtu.be/7Wl0kz2txrw?t=6668) 例子：中位數是 16 度。「排第 7 的 $\le 16$ 度、排第 9 的 $> 16$ 度」的機率：$i$ 從 $0$ 到 $16$，$j$ 從 $17$ 到無限大。[▶ 1:53:41](https://youtu.be/7Wl0kz2txrw?t=6821) 因為 $F(16) = \frac{1}{2}$，直接代 $\frac{1}{2}$ 查表，這個機率**和原來的分布一點關係都沒有**——是高斯、Poisson、均勻都沒關係。**排序之後看分位數，得到的分布和母體無關。**

### 9.3 分位數的定義與 Observation（`OR2-22`）

[▶ 1:54:11](https://youtu.be/7Wl0kz2txrw?t=6851)

**定義**：隨機變數 $X$ 的分位數

$$
Q(p) = \sup\left\{x \in \mathbb{R} : F(x) \le p\right\}.
$$

**Observation**：對 $1 \le r < s \le n$，$Q(p)$ 落在 $\left[X_{(r)}, X_{(s)}\right)$ 的機率

$$
\Pr\left[X_{(r)} \le Q(p) < X_{(s)}\right]
$$

**和 $X$ 的分布無關**。這讓我們可以為 $Q(p)$ 建構**與分布無關的信賴區間**（distribution-free confidence intervals）。

【口頭】
- [▶ 1:54:42](https://youtu.be/7Wl0kz2txrw?t=6882) 中位數：一半的人收入超過這個數字、一半低於。75% 的分位數：25% 的人收入在前面、75% 在後面。10% 的人收入超過多少、90% 的人低於多少，都看得到。
- [▶ 1:55:14](https://youtu.be/7Wl0kz2txrw?t=6914) 分位數隨機變數：看一個機率 $p$（例如 $\frac{1}{2}$ 叫中位數），映射回來的 $x$ 的最大值在哪裡。
- [▶ 1:55:44](https://youtu.be/7Wl0kz2txrw?t=6944) 把觀察到的數字排序之後，$X_{(r)} \le Q(p) < X_{(s)}$ 的機率和母體完全沒有關係，不需要知道母體分布——這對統計非常有用，例如不知道明天天氣真正的分布，也可以有根據地給出信賴區間（「30%，我有這個把握」）。

### 9.4 推導（`OR2-23`–`OR2-24`）

[▶ 1:56:47](https://youtu.be/7Wl0kz2txrw?t=7007)

$$
\Pr\left[X_{(r)} \le Q(p)\right] = \Pr\left[X_{(r)} \le Q(p) \wedge X_{(s)} > Q(p)\right] + \Pr\left[X_{(r)} \le Q(p) \wedge X_{(s)} \le Q(p)\right]
= \Pr\left[X_{(r)} \le Q(p) < X_{(s)}\right] + \Pr\left[X_{(s)} \le Q(p)\right]
$$

（$X_{(s)} \le Q(p)$ 已經保證 $X_{(r)} \le Q(p)$）。所以若 $F$ 有反函數：

$$
\begin{aligned}
\Pr\left[X_{(r)} \le Q(p) < X_{(s)}\right] &= \Pr\left[X_{(r)} \le Q(p)\right] - \Pr\left[X_{(s)} \le Q(p)\right]
= I_{F(Q(p))}(r, n - r + 1) - I_{F(Q(p))}(s, n - s + 1) \\
&= I_p(r, n - r + 1) - I_p(s, n - s + 1)
= \sum_{i=r}^{n}\binom{n}{i}p^i(1 - p)^{n-i} - \sum_{i=s}^{n}\binom{n}{i}p^i(1 - p)^{n-i}
= \sum_{i=r}^{s-1}\binom{n}{i}p^i(1 - p)^{n-i},
\end{aligned}
$$

**和 $F$ 無關**。

【口頭】
- [▶ 1:57:17](https://youtu.be/7Wl0kz2txrw?t=7037) $X_{(r)} \le Q(p) < X_{(s)}$ 的寫法很重要，信賴區間就來自這裡：例如做 100 次觀察，排第 40 和排第 60 的值形成一個區間。
- [▶ 1:58:17](https://youtu.be/7Wl0kz2txrw?t=7097) $F$ 和 $Q$ 是反函數的關係：$\frac{1}{2}$ 映射得到分位數，分位數映射回去回到 $\frac{1}{2}$。
- [▶ 1:58:47](https://youtu.be/7Wl0kz2txrw?t=7127) 但 cdf 只是右連續；若剛好碰到不連續點（沒有人剛好落在機率 $\frac{1}{2}$），映射下來再映射回去會比 $\frac{1}{2}$ 大，$F(Q(p)) > p$。大部分不碰到斷點時 $F(Q(p)) = p$，結果就是二項分布的和，跟母體長什麼樣一點關係都沒有。
- [▶ 2:00:20](https://youtu.be/7Wl0kz2txrw?t=7220) 還好不連續點只有可數個：$p$ 取 $\frac{1}{2}$ 沒有反函數，就取 $0.49$。

**$F$ 沒有反函數時**（`OR2-24`）：

$$
\Pr\left[X_{(r)} < Q(p) < X_{(s)}\right] \le \sum_{i=r}^{s-1}\binom{n}{i}p^i(1 - p)^{n-i} \le \Pr\left[X_{(r)} \le Q(p) \le X_{(s)}\right].
$$

**Observation（`OR2-24`）**：對一個**固定的數** $a$（不是分位數），$\left[X_{(r)} \le a < X_{(s)}\right]$ 的機率**仍然和 $F$ 有關**。例如 $F$ 有反函數時

$$
\Pr\left[X_{(r)} \le a < X_{(s)}\right] = \sum_{i=r}^{s-1}\binom{n}{i}F^i(a)\left(1 - F(a)\right)^{n-i}.
$$

【口頭】[▶ 2:00:50](https://youtu.be/7Wl0kz2txrw?t=7250) 用 $Q(p)$ 寫，這個量只是 $p$ 的函數（$p$ 是 25%、50%、75%）；若看的是一個數值 $a$，就和母體有關。要區隔清楚：**只要順序統計量對上分位數，就和母體無關**。[▶ 2:01:20](https://youtu.be/7Wl0kz2txrw?t=7280) 下一個主題是 distribution-free confidence interval for quantile，下節課繼續。

（以下**不是逐字稿內容**，是依 $Q(p)$ 的定義推論的補充：(1) 「$F$ 有反函數」時，由右連續性 $F(Q(p)) = p$，所以 $\Pr[X_{(r)} \le Q(p)] = I_p(r, n - r + 1)$。更一般地，只要 $F$ 在 $Q(p)$ 連續就有 $F(Q(p)) = p$（因 $x < Q(p)$ 時 $F(x) \le p$、$x > Q(p)$ 時 $F(x) > p$）。(2) 老師口頭說「$F(Q(p)) > p$」的情形，對應 $F$ 在 $Q(p)$ 有跳躍。）

---

## 10. 一頁速查表

### Berry-Esseen 證明

| 名稱 | 內容 | 關鍵一步 |
|---|---|---|
| 時域 Lemma（`BE-7`） | $\sup\lvert\Delta_T\rvert \ge \frac{1}{2}\eta - \frac{6}{T\pi\sqrt{2\pi}}h\left(\frac{T\sqrt{2\pi}}{2}\eta\right)$ | $\sup\lvert\Phi'\rvert = \frac{1}{\sqrt{2\pi}}$；移 $\frac{\sqrt{2\pi}}{2}\eta - x$；$v_T$ 對稱消一次項；尾端面積 $= \frac{4h}{\eta T\pi\sqrt{2\pi}}$ |
| 三種情況（`BE-9`） | A：$H$ 大；B：$\Phi$ 大；C：sup 只能從左逼近 | B 往左移；C 用 $\eta' \to \eta$ |
| 頻域 Lemma（`BE-16`） | $\eta \le \frac{1}{\pi}\int_{-T}^{T}\lvert\varphi_H - e^{-\zeta^2/2}\rvert\frac{d\zeta}{\lvert\zeta\rvert} + \frac{12}{T\pi\sqrt{2\pi}}h(\cdot)$ | 特徵函數 = 微分的傅立葉轉換；積分得 $\frac{1}{-j\zeta}$；$\lvert e^{-j\zeta x}\rvert = 1$ 讓 $\sup_x$ 消失 |
| $n$ 次方引理（`BE-22`） | $\lvert\alpha^n - \beta^n\rvert \le n\lvert\alpha - \beta\rvert\gamma^{n-1}$ | 除以 $\gamma$ 回到單位圓內 |
| Taylor（`BE-23`） | $\lvert\hat{\varphi} - 1 + \frac{\zeta^2}{2n}\rvert \le \frac{\hat{\rho}\lvert\zeta\rvert^3}{6\hat{\sigma}^3n^{3/2}}$，$\lvert 1 - \frac{\zeta^2}{2n} - e^{-\zeta^2/(2n)}\rvert \le \frac{\zeta^4}{8n^2}$ | 三階動差控制餘項 |
| 選 $T$、$\gamma$（`BE-24`–`BE-25`） | $T = \frac{\hat{\sigma}^3\sqrt{n}}{\hat{\rho}}\frac{\sqrt{2}n - 3}{n - 1}$，$\gamma = e^{-\frac{3 - \sqrt{2}}{6(n-1)}\zeta^2}$ | Lyapunov $\hat{\sigma}^3 \le \hat{\rho}$；$1 + x \le e^x$；$\lvert\zeta\rvert^3 \le T\zeta^2$；$n \ge 2.12$ |
| 定理（`BE-21`、`BE-29`） | $\sup\lvert H_n - \Phi\rvert \le 4.19115\frac{\hat{\rho}}{\hat{\sigma}^3\sqrt{n}} \le 5\frac{\hat{\rho}}{\hat{\sigma}^3\sqrt{n}}$（$n \ge 3$） | $u = \frac{T\sqrt{2\pi}}{2}\eta \le 3.26369$ |

### 順序統計量

| 名稱 | 內容 | 關鍵一步 |
|---|---|---|
| 最大、最小（`OR2-2`） | $F_{(n)} = F^n$，$F_{(1)} = 1 - (1 - F)^n$ | 獨立相乘 |
| 第 $r$ 個（`OR2-3`–`OR2-4`） | $F_{(r)}(x) = \sum_{i=r}^{n}\binom{n}{i}F^i(1 - F)^{n-i} = I_{F(x)}(r, n - r + 1)$；$f_{(r)} = \frac{F^{r-1}(1 - F)^{n-r}f}{B(r, n - r + 1)}$ | 「至少 $r$ 個 $\le x$」；不完全 beta 可微分 |
| 聯合密度（`OR2-6`） | $f_{(r,s)} = \frac{n!}{(r-1)!(s-r-1)!(n-s)!}F^{r-1}(x)f(x)[F(y) - F(x)]^{s-r-1}f(y)[1 - F(y)]^{n-s}$（$x < y$） | 五段圖；除以 $\delta x\,\delta y$ |
| 聯合 cdf（`OR2-8`） | $x \ge y$ 時 $F_{(r,s)}(x, y) = F_{(s)}(y)$ | 「至少 $s$ 個 $\le y$」蘊含另一個條件 |
| 全距（`OR2-10`） | $\Omega_{(1,n)}(w) = \int nf(x)[F(w + x) - F(x)]^{n-1}dx$ | 交換積分順序，雙重變一重 |
| 均勻母體（`OR2-11`–`OR2-12`） | $X_{(r)} \sim$ Beta$(r, n - r + 1)$；$W_{(r,s)} \sim$ Beta$(s - r, n - s + r + 1)$ | 代 $x = z(1 - w)$ |
| 離散母體（`OR2-19`–`OR2-20`） | $\Pr[X_{(r)} = x, X_{(s)} = y] = C_{rs}\int_{F(y-1)}^{F(y)}\int_{F(x-1)}^{F(x)}w^{r-1}(v - w)^{s-r-1}(1 - v)^{n-s}dw\,dv$ | 湊二項式消掉四重和 |
| 分位數（`OR2-22`–`OR2-23`） | $Q(p) = \sup\{x : F(x) \le p\}$；$\Pr[X_{(r)} \le Q(p) < X_{(s)}] = \sum_{i=r}^{s-1}\binom{n}{i}p^i(1 - p)^{n-i}$ | $\Pr[X_{(r)} \le Q] - \Pr[X_{(s)} \le Q]$；$F(Q(p)) = p$ |

---

## 11. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| $\Pr[X_{(r)} \le Q(p) < X_{(s)}]$ 與分布無關 | [第 14 集](14-confidence-intervals-markov-order-statistics-cumulative-sums-and-induced-order-statistics.md)（`15.pdf` `OR2-25` 起）：與分布無關的信賴區間、中位數的常態近似 |
| 順序統計量與 CLT（高斯近似） | [第 14 集](14-confidence-intervals-markov-order-statistics-cumulative-sums-and-induced-order-statistics.md)：order statistics of cumulative sums、induced order statistics（`16.pdf`、`17.pdf`） |
| 三顆星不等式、$\lvert\prod w_i - \prod z_i\rvert \le \sum\lvert w_i - z_i\rvert$、Lyapunov 不等式 | 回顧 [第 09](09-characteristic-functions-uniqueness-and-continuity-theorems.md)、[10 集](10-fourier-series-weyl-criterion-and-lindeberg-clt.md)（Lindeberg CLT 的證明）與 [第 06 集](06-glivenko-cantelli-expected-values-and-moment-inequalities.md)（動差不等式） |
| 有界矩形的加減減加 | 回顧 [第 05 集](05-sigma-fields-distributions-and-convergence-in-probability.md)（分布函數） |

---

## 附：本集一句話總結

> **Berry-Esseen 的證明分三段：把 $H - \Phi$ 當訊號通過對稱的帶限濾波器，靠「高斯斜率 $\le \frac{1}{\sqrt{2\pi}}$」證出輸出的最大值 bound 住輸入的最大值；轉到頻域，特徵函數是 cdf 微分的傅立葉轉換，取絕對值讓 $\sup_x$ 消失；再用 $n$ 次方引理加 Taylor 展開、巧妙選 $T$ 與 $\gamma$，得到 $\sup\lvert H_n - \Phi\rvert \le 5\frac{\hat{\rho}}{\hat{\sigma}^3\sqrt{n}}$。順序統計量的核心是「至少 $r$ 個 $\le x$」的二項和 = 不完全 beta 函數；均勻母體時一切都是 beta 分布，離散母體的四重和也能化成 beta 形式的積分；所以 $\Pr[X_{(r)} \le Q(p) < X_{(s)}]$ 只和 $p$ 有關、和母體分布無關。**

---

## ⚠️ 待確認清單

1. 上課日期待補：逐字稿和講義都沒有日期。
2. [▶ 05:37](https://youtu.be/7Wl0kz2txrw?t=337) 老師口頭說 2000 年後 Berry-Esseen 常數已改善到 $0.49$ 左右；講義 `BE-5` 只列到 Shiganov（1986）的 $0.7655$，這個數字講義沒有，無法查證。

---

*筆記依據陳伯寧教授「通訊高等機率」Lec13 錄影逐字稿（whisper large-v3-turbo，2:01:43）與講義 `13.pdf`（`BE-7`–`BE-29`）、`14.pdf`（`OR1-2`–`OR1-3`）、`15.pdf`（`OR2-2`–`OR2-24`）整理。*
