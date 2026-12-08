---
course: 高等微積分（臺大數學系，101 學年度）
episode: 27
lecture: 單元 27
date: 待補
video: https://youtu.be/Y7Se5fFHzXo
notes: 講義 `27_講義_正項級數(1).pdf`（第八章 數列與級數）§8.1.4 定理 8.1、§8.2 級數、§8.3 正項級數：比較法（定理 8.3）、輩分法（定理 8.4）、積分法、比率法（定理 8.5）、根式法 pp. 2–9
---

# 第 27 集 · 單元 27：正項級數 [▶ 影片](https://youtu.be/Y7Se5fFHzXo)

← 上一集：[26](26-contraction-mapping-theorem.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[28](28-root-test-beats-ratio-test.md) →

> **課程**：高等微積分（Advanced Calculus），臺大數學系，NTU OCW 101 學年度 — 第 27 集
> **講者**：陳金次教授
> **來源**：YouTube 錄影逐字稿（1:46:00，whisper large-v3-turbo）＋ 講義 `27_講義_正項級數(1).pdf` pp. 2–9
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【Q&A】` 學生提問與回答
> - `【講義補充】` 講義有、課堂沒講
> - `⚠️ 逐字稿缺字` 字幕聽錯；寫出原字幕和修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：「積分方程」聽成「基因方程」，「Lipschitz condition」聽成「力Fecondition／力是抗力性」，「limit sup／limit inf」聽成「Limit soup／Limit-Supes／limit in」，「$\alpha$」聽成「阿化／阿華」，「收斂／發散」聽成「收念／sonia／受念／書年／化散／划算」，「級數（series）」聽成「極數／極速」，「正項級數」聽成「正向極速／恢復項」，「輩分法」聽成「背分法／被婚法／配分法」，「同輩」聽成「同倍／同比／同別」，「積分法」聽成「激溫法／激婚法／計分路法／indical test」，「ratio test」聽成「Ratial test／Rachel Tate」，「Euler」聽成「奧伊勒／Oyler」，「Fourier series」聽成「Hulia series」，「monotone」聽成「摩托動作」，「電線桿」指長方形條。以下一律用正確的字。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 補上次：Picard 的區間](#1-補上次picard-的區間)
- [2. 定理 8.1：極限存在 ⇔ limsup = liminf](#2-定理-81極限存在--limsup--liminf)
- [3. 級數的收斂與發散](#3-級數的收斂與發散)
- [4. 萬法歸宗：比較法](#4-萬法歸宗比較法)
- [5. 輩分法](#5-輩分法)
- [6. 積分法](#6-積分法)
- [7. 比率法（ratio test）](#7-比率法ratio-test)
- [8. 根式法（root test）](#8-根式法root-test)
- [9. root test 優於 ratio test](#9-root-test-優於-ratio-test)
- [10. 一頁速查表](#10-一頁速查表)
- [11. 與後續集數的連結](#11-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 講義 |
|---|---|---|
| 補 Picard | [▶ 00:30](https://youtu.be/Y7Se5fFHzXo?t=30) | §7.6 例 2 |
| 極限 ⇔ limsup = liminf | [▶ 09:31](https://youtu.be/Y7Se5fFHzXo?t=571) | 定理 8.1 |
| 級數 | [▶ 20:16](https://youtu.be/Y7Se5fFHzXo?t=1216) | §8.2 |
| 比較法 | [▶ 24:40](https://youtu.be/Y7Se5fFHzXo?t=1480) | 定理 8.3 |
| 輩分法 | [▶ 36:36](https://youtu.be/Y7Se5fFHzXo?t=2196) | 定理 8.4 |
| 積分法 | [▶ 47:54](https://youtu.be/Y7Se5fFHzXo?t=2874) | §8.3.3 |
| ratio test | [▶ 1:06:50](https://youtu.be/Y7Se5fFHzXo?t=4010) | 定理 8.5 |
| root test | [▶ 1:25:26](https://youtu.be/Y7Se5fFHzXo?t=5126) | §8.3.5 |
| root 優於 ratio | [▶ 1:34:01](https://youtu.be/Y7Se5fFHzXo?t=5641) | — |

---

## 1. 補上次：Picard 的區間

[▶ 00:30](https://youtu.be/Y7Se5fFHzXo?t=30)

【口頭】上次直接在 $[a,b]$ 上做，符號不清楚；$\delta$ 是待定的，應該一開始就在 $C(I_\delta)$ 上考慮。

- 令 $I_\delta=(x_0-\delta,x_0+\delta)$，在 complete metric space $C(I_\delta)$ 上求解。 [▶ 01:05](https://youtu.be/Y7Se5fFHzXo?t=65)
- $T[y](x)=y_0+\int_{x_0}^xf(t,y(t))\,dt$。
- Lipschitz ⇒ $\|T[y_1]-T[y_2]\|\le M\delta\|y_1-y_2\|$，其中 $\|y\|=\sup_{x\in I_\delta}|y(x)|$。 [▶ 03:59](https://youtu.be/Y7Se5fFHzXo?t=239)
- $\delta$ 夠小使 $M\delta<1$，$T$ 就是收縮寫像。 [▶ 05:08](https://youtu.be/Y7Se5fFHzXo?t=308)

**複習** [▶ 05:40](https://youtu.be/Y7Se5fFHzXo?t=340)：$\beta=\limsup x_n$：$\beta+\varepsilon$ 右邊頂多有窮項，$\beta-\varepsilon$ 右邊有無窮多項；$\alpha=\liminf x_n$：$\alpha-\varepsilon$ 左邊頂多有窮項，$\alpha+\varepsilon$ 左邊有無窮多項。【口頭】這兩個圖要記住。limsup 是最大的 limit point，再過去沒有 limit point。 [▶ 08:31](https://youtu.be/Y7Se5fFHzXo?t=511)

---

## 2. 定理 8.1：極限存在 ⇔ limsup = liminf

[▶ 09:31](https://youtu.be/Y7Se5fFHzXo?t=571)

**定理 8.1**：$\lim_{n\to\infty}x_n$ 存在 ⇔ $\limsup x_n=\liminf x_n$。

**(⇒)** [▶ 10:21](https://youtu.be/Y7Se5fFHzXo?t=621)：$\lim x_n=x$ ⇒ $\forall\varepsilon\ \exists N$，$x-\varepsilon<x_n<x+\varepsilon$（$n>N$）。

- $x+\varepsilon$ 右邊頂多有窮項；$x-\varepsilon$ 右邊有無窮多項 ⇒ $\limsup x_n=x$。 [▶ 11:56](https://youtu.be/Y7Se5fFHzXo?t=716)
- 同理 $x+\varepsilon$ 左邊無窮多項、$x-\varepsilon$ 左邊有窮項 ⇒ $\liminf x_n=x$。 [▶ 14:32](https://youtu.be/Y7Se5fFHzXo?t=872)

**(⇐)** [▶ 15:46](https://youtu.be/Y7Se5fFHzXo?t=946)：設兩者都等於 $x$，給定 $\varepsilon$。

1. $\limsup x_n=x$ ⇒ $x+\varepsilon$ 右邊只有有窮項 ⇒ $\exists N_1$，$x_n<x+\varepsilon$（$n>N_1$）。【口頭】也許到一億項，一億項以後就都在左邊。 [▶ 16:24](https://youtu.be/Y7Se5fFHzXo?t=984)
2. $\liminf x_n=x$ ⇒ $\exists N_2$，$x-\varepsilon<x_n$（$n>N_2$）。 [▶ 17:25](https://youtu.be/Y7Se5fFHzXo?t=1045)
3. $N=\max\{N_1,N_2\}$ ⇒ $x-\varepsilon<x_n<x+\varepsilon$（$n>N$），極限存在。 $\square$ [▶ 18:39](https://youtu.be/Y7Se5fFHzXo?t=1119)

---

## 3. 級數的收斂與發散

[▶ 20:16](https://youtu.be/Y7Se5fFHzXo?t=1216)

$x_n\in\mathbb R$，部分和 $S_n=x_1+x_2+\cdots+x_n$。

- $\lim S_n=S$ 存在 ⇒ 稱級數 $\sum_{n=1}^\infty x_n$ **收斂**（converges）到 $S$。 [▶ 20:51](https://youtu.be/Y7Se5fFHzXo?t=1251)
- 極限不存在（可能是無窮大、可能擺盪，反正不是有限實數）⇒ 稱**發散**（diverges）。 [▶ 22:13](https://youtu.be/Y7Se5fFHzXo?t=1333)

【講義補充】定理 8.2：$\sum a_n$ 收斂 ⇒ $a_n=S_n-S_{n-1}\to0$。幾何級數 $\sum r^n$ 收斂 ⇔ $|r|<1$。Cauchy criterion：$\sum a_n$ 收斂 ⇔ $\forall\varepsilon\ \exists N$，$\left|\sum_{i=n}^ma_i\right|<\varepsilon$（$m>n>N$）。

【口頭】[▶ 23:14](https://youtu.be/Y7Se5fFHzXo?t=1394) 初微講過比較法、積分法、ratio test、root test。要比較的是 ratio test 和 root test——哪一個比較好？（學生說初微沒講 root test。）

---

## 4. 萬法歸宗：比較法

[▶ 24:40](https://youtu.be/Y7Se5fFHzXo?t=1480)

【口頭】講很多方法，其實只有一種——**比較法**。只不過應用上常用，就分類標出來：輩分法、積分法、ratio test、root test。

以下 $a_n\ge0$（正項級數）。

**定理 8.3（比較法）** [▶ 25:25](https://youtu.be/Y7Se5fFHzXo?t=1525)：$0\le a_n\le b_n$，

- $\sum b_n$ 收斂 ⇒ $\sum a_n$ 收斂；
- $\sum a_n$ 發散 ⇒ $\sum b_n$ 發散。

**Remark** [▶ 26:42](https://youtu.be/Y7Se5fFHzXo?t=1602)：正項級數的 $S_n$ 遞增。若 $S_n\le K$（bounded），依實數完備性 $\lim S_n$ 存在。所以正項級數可以寫 $\sum a_n<\infty$ 表示收斂；非正項級數不能這樣寫。 [▶ 28:26](https://youtu.be/Y7Se5fFHzXo?t=1706)

**例 1：調和級數發散** [▶ 29:30](https://youtu.be/Y7Se5fFHzXo?t=1770)：
$$
1+\frac12+\left(\frac13+\frac14\right)+\left(\frac15+\cdots+\frac18\right)+\left(\frac19+\cdots+\frac1{16}\right)+\cdots\ge1+\frac12+\frac12+\frac12+\cdots=\infty .
$$
（兩個 $\frac14$、四個 $\frac18$、八個 $\frac1{16}$ 各跑出 $\frac12$。）

**例 2：裂項** [▶ 31:34](https://youtu.be/Y7Se5fFHzXo?t=1894)：
$$
S_n=\sum_{k=1}^n\frac1{k(k+1)}=\left(1-\frac12\right)+\left(\frac12-\frac13\right)+\cdots+\left(\frac1n-\frac1{n+1}\right)=1-\frac1{n+1}\to1 .
$$

**例 3：$\sum\frac1{n^2}$ 收斂** [▶ 33:14](https://youtu.be/Y7Se5fFHzXo?t=1994)：
$$
\frac1{1^2}+\frac1{2^2}+\frac1{3^2}+\cdots\le1+\frac1{1\cdot2}+\frac1{2\cdot3}+\cdots=2 .
$$
【口頭】這個級數收斂到 $\frac{\pi^2}6$，是 Euler 很出名的結果；如果有機會講 Fourier series，一算就出來，看有沒有時間。 [▶ 34:26](https://youtu.be/Y7Se5fFHzXo?t=2066)

**例 4：$p$-series 初步** [▶ 35:28](https://youtu.be/Y7Se5fFHzXo?t=2128)：$p\le1$ ⇒ $\frac1{n^p}\ge\frac1n$，發散；$p\ge2$ ⇒ $\frac1{n^p}\le\frac1{n^2}$，收斂。$1<p<2$ 目前未知，講積分法馬上就知道。

---

## 5. 輩分法

[▶ 36:36](https://youtu.be/Y7Se5fFHzXo?t=2196)

**定義**：$a_n,b_n>0$，若
$$
\lim_{n\to\infty}\frac{a_n}{b_n}=\alpha,\qquad0<\alpha<\infty,
$$
稱 $\{a_n\}$、$\{b_n\}$ **同輩**（same order）。注意 $\alpha$ 不能是 0、不能是 $\infty$（例如 $n$ 和 $n^2$ 不同輩）。 [▶ 37:12](https://youtu.be/Y7Se5fFHzXo?t=2232)

**例** [▶ 38:28](https://youtu.be/Y7Se5fFHzXo?t=2308)：$5n+9$ 和 $n$；$n^2-101n+999$ 和 $n^2$；$\sin\frac1n$ 和 $\frac1n$（$\lim_{x\to0}\frac{\sin x}x=1$）；$1-\cos\frac1n$ 和 $\frac1{n^2}$（L'Hôpital：$\lim_{x\to0}\frac{1-\cos x}{x^2}=\frac12$）。 [▶ 39:51](https://youtu.be/Y7Se5fFHzXo?t=2391)

**定理 8.4（輩分法）** [▶ 40:21](https://youtu.be/Y7Se5fFHzXo?t=2421)：$a_n,b_n$ 同輩 ⇒ $\sum a_n<\infty$ ⇔ $\sum b_n<\infty$。【口頭】同輩就可以換一個比較簡單的同輩來看。

**證明 (⇐)** [▶ 41:27](https://youtu.be/Y7Se5fFHzXo?t=2487)：$\frac{a_n}{b_n}\to\alpha$，對 $\varepsilon=1$，$\exists N$，$\frac{a_n}{b_n}<\alpha+1$（$n>N$）⇒ $a_n<(\alpha+1)b_n$ ⇒
$$
\sum_{n>N}a_n<(\alpha+1)\sum_{n>N}b_n<\infty .
$$
第 $N$ 項以後收斂，前面了不起加有窮項 ⇒ $\sum a_n<\infty$。

**(⇒)** [▶ 43:29](https://youtu.be/Y7Se5fFHzXo?t=2609)：$\frac{b_n}{a_n}\to\frac1\alpha$，$0<\frac1\alpha<\infty$，同理。 $\square$

**例** [▶ 45:11](https://youtu.be/Y7Se5fFHzXo?t=2711)：

- $\sum\frac{5n+3}{n^2-101n+999}$：和 $\frac1n$ 同輩 ⇒ 發散。
- $\sum\sin\frac1n$：和 $\frac1n$ 同輩，$\sum\frac1n=\infty$ ⇒ 發散。 [▶ 46:36](https://youtu.be/Y7Se5fFHzXo?t=2796)
- $\sum\left(1-\cos\frac1n\right)$：和 $\frac1{n^2}$ 同輩 ⇒ 收斂。 [▶ 47:13](https://youtu.be/Y7Se5fFHzXo?t=2833)

> ⚠️ 逐字稿缺字：[▶ 47:13](https://youtu.be/Y7Se5fFHzXo?t=2833) 「e減掉cos n分之1」→「1 減掉 $\cos\frac1n$」（「一」聽成「e」）。

【講義補充】若 $\lim\frac{a_n}{b_n}$ 不存在，可改用 $0<\liminf\frac{a_n}{b_n}\le\limsup\frac{a_n}{b_n}<\infty$ 定義同輩，定理仍成立。例：$\sum\frac1{\sqrt{n^2-n+1}}=\infty$；$\sum\frac{2n+3}{\sqrt{n^5-n+1}}<\infty$（和 $\frac1{n^{3/2}}$ 同輩）。

---

## 6. 積分法

[▶ 47:54](https://youtu.be/Y7Se5fFHzXo?t=2874)

**定理（積分法）**：$f(x)\searrow0$（$x\to\infty$），$a_n=f(n)$ ⇒
$$
\int_1^\infty f(x)\,dx<\infty\iff\sum_{n=1}^\infty a_n<\infty .
$$

**證明（畫電線桿）** [▶ 50:09](https://youtu.be/Y7Se5fFHzXo?t=3009)：在 $x=1,2,3,\dots$ 豎電線桿，高度 $f(n)=a_n$，寬度 1，所以電線桿高度 = 長方形面積。

1. 長方形往**左**做（$[n-1,n]$ 上高 $a_n$），落在曲線下方： [▶ 51:16](https://youtu.be/Y7Se5fFHzXo?t=3076)
$$
a_1+a_2+a_3+\cdots\le a_1+\int_1^\infty f(x)\,dx .
$$
   積分收斂 ⇒ 級數收斂。
2. 長方形往**右**做（$[n,n+1]$ 上高 $a_n$），蓋住曲線： [▶ 52:57](https://youtu.be/Y7Se5fFHzXo?t=3177)
$$
a_1+a_2+\cdots\ge\int_1^\infty f(x)\,dx .
$$
   積分發散 ⇒ 級數發散。 $\square$

【口頭】[▶ 53:33](https://youtu.be/Y7Se5fFHzXo?t=3213) 其實還是比較法，只不過用積分來比較；輩分法也是比較法。

**例 1：$p$-series** [▶ 54:05](https://youtu.be/Y7Se5fFHzXo?t=3245)：$\sum\frac1{n^p}$，$p>0$，$f(x)=\frac1{x^p}\searrow0$。

- $p\ne1$：$\int_1^\infty\frac{dx}{x^p}=\left.\frac{x^{-p+1}}{-p+1}\right|_1^\infty$。$p>1$ 時 $-p+1<0$，$x^{-p+1}\to0$，收斂；$p<1$ 時發散。 [▶ 55:15](https://youtu.be/Y7Se5fFHzXo?t=3315)
- $p=1$：$\int_1^\infty\frac{dx}x=\ln x\big|_1^\infty=\infty$。 [▶ 56:56](https://youtu.be/Y7Se5fFHzXo?t=3416)

$$
\sum_{n=1}^\infty\frac1{n^p}\ \begin{cases}<\infty, & p>1\\ =\infty, & p\le1\end{cases}
$$
[▶ 57:31](https://youtu.be/Y7Se5fFHzXo?t=3451)

**例 2** [▶ 58:02](https://youtu.be/Y7Se5fFHzXo?t=3482)：$\sum_{n=2}^\infty\frac1{n(\ln n)^p}$（$n$ 從 2 開始），$f(x)=\frac1{x(\ln x)^p}\searrow0$：
$$
\int_2^\infty\frac{dx}{x(\ln x)^p}=\int_2^\infty\frac{d(\ln x)}{(\ln x)^p}=\int_{\ln2}^\infty\frac{du}{u^p}.
$$
- $p\ne1$：$=\left.\frac{(\ln x)^{-p+1}}{-p+1}\right|_2^\infty$，$p>1$ 有限、$p<1$ 無窮大。 [▶ 59:40](https://youtu.be/Y7Se5fFHzXo?t=3580)
- $p=1$：$=\ln(\ln x)\big|_2^\infty=\infty$。 [▶ 1:00:46](https://youtu.be/Y7Se5fFHzXo?t=3646)

所以 $p>1$ 收斂，$p\le1$ 發散。

【口頭】[▶ 1:02:03](https://youtu.be/Y7Se5fFHzXo?t=3723) 下課鐘有時候敲有時候不敲，真麻煩。很多同學學習的 energy 很強，態度 positive 就會成功；這門課每年一開始很多人選、後來退掉，沒關係，明年再來，但習題要花時間做——「曾經滄海難為水」，習題做個七八成，高微就修得差不多，你就成了身上佩劍、可以進出數學的俠士。初微學得不好但戰戰兢兢、每節課坐同一個位置的學生，通常都學得很好。

【口頭】[▶ 1:05:18](https://youtu.be/Y7Se5fFHzXo?t=3918) 電視報導：一個小朋友撿到 4500 元交給警察，警察說依法可要求 30%，他說「這不是我的錢，我不要」。小朋友是非善惡很清楚，大人反而立這種法，老師認為是邪門的法。

---

## 7. 比率法（ratio test）

[▶ 1:06:50](https://youtu.be/Y7Se5fFHzXo?t=4010)

**極限存在版**：$\lim\frac{a_{n+1}}{a_n}=r$。

- (i) $r<1$ ⇒ $\sum a_n$ 收斂；
- (ii) $r>1$ ⇒ 發散；
- (iii) $r=1$ 不定。

**證明 (i)** [▶ 1:08:30](https://youtu.be/Y7Se5fFHzXo?t=4110)：

1. 取 $\varepsilon$ 使 $\lambda=r+\varepsilon<1$。$\exists N$，$\frac{a_{n+1}}{a_n}<\lambda$（$n\ge N$）⇒ $a_{n+1}<\lambda a_n$。
2. $a_{N+1}<\lambda a_N$，$a_{N+2}<\lambda a_{N+1}<\lambda^2a_N$，$a_{N+3}<\lambda^3a_N$，…… [▶ 1:10:05](https://youtu.be/Y7Se5fFHzXo?t=4205)
3. $\sum_{n\ge N}a_n\le a_N\sum_{k\ge0}\lambda^k<\infty$（$\lambda<1$）⇒ 收斂。 [▶ 1:10:37](https://youtu.be/Y7Se5fFHzXo?t=4237)

**證明 (ii)** [▶ 1:12:26](https://youtu.be/Y7Se5fFHzXo?t=4346)：取 $\varepsilon$ 使 $\lambda=r-\varepsilon>1$。$\exists N$，$a_{n+1}>\lambda a_n$（$n\ge N$）⇒ $a_{N+k}>\lambda^ka_N$ ⇒ $\sum_{n\ge N}a_n\ge a_N\sum\lambda^{n-N}=\infty$。

**(iii) 不定** [▶ 1:15:34](https://youtu.be/Y7Se5fFHzXo?t=4534)：$\sum\frac1n$ 發散，$\frac{1/(n+1)}{1/n}\to1$；$\sum\frac1{n^2}$ 收斂，比值也 $\to1$。

**limsup／liminf 版（定理 8.5）** [▶ 1:17:49](https://youtu.be/Y7Se5fFHzXo?t=4669)：【口頭】係數不一定那麼好、剛好極限存在；不存在就看 limsup、liminf。令
$$
r=\limsup_{n\to\infty}\frac{a_{n+1}}{a_n},\qquad\rho=\liminf_{n\to\infty}\frac{a_{n+1}}{a_n}.
$$
- (i) $r<1$ ⇒ 收斂；
- (ii) $\rho>1$ ⇒ 發散；
- (iii) $\rho\le1\le r$ 不定。 [▶ 1:19:49](https://youtu.be/Y7Se5fFHzXo?t=4789)

證明同上：(i) $r+\varepsilon<1$ 右邊只有有窮項 ⇒ 第 $N$ 項以後 $\frac{a_{n+1}}{a_n}<\lambda$，copy 剛才的論述。 [▶ 1:20:26](https://youtu.be/Y7Se5fFHzXo?t=4826) (ii) $\rho-\varepsilon>1$，liminf 左邊只有有窮項 ⇒ 第 $N$ 項以後 $\frac{a_{n+1}}{a_n}>\lambda>1$。 [▶ 1:23:06](https://youtu.be/Y7Se5fFHzXo?t=4986)

---

## 8. 根式法（root test）

[▶ 1:25:26](https://youtu.be/Y7Se5fFHzXo?t=5126)

**極限存在版**：$\lim\sqrt[n]{a_n}=r$：$r<1$ 收斂；$r>1$ 發散；$r=1$ 不定。

**limsup／liminf 版** [▶ 1:28:04](https://youtu.be/Y7Se5fFHzXo?t=5284)：$r=\limsup\sqrt[n]{a_n}$，$\rho=\liminf\sqrt[n]{a_n}$。

- (i) $r<1$ ⇒ 收斂；
- (ii) $\rho>1$ ⇒ 發散；
- (iii) $\rho\le1\le r$ 不定。

**證明 (i)** [▶ 1:29:07](https://youtu.be/Y7Se5fFHzXo?t=5347)：$\lambda=r+\varepsilon<1$，limsup ⇒ $\exists N$，$\sqrt[n]{a_n}<\lambda$（$n\ge N$）⇒ $a_n<\lambda^n$ ⇒ $\sum_{n\ge N}a_n\le\sum\lambda^n<\infty$。 [▶ 1:30:21](https://youtu.be/Y7Se5fFHzXo?t=5421)

**證明 (ii)** [▶ 1:30:54](https://youtu.be/Y7Se5fFHzXo?t=5454)：$\lambda=\rho-\varepsilon>1$，liminf ⇒ $\exists N$，$\sqrt[n]{a_n}>\lambda$（$n\ge N$）⇒ $a_n>\lambda^n$ ⇒ $\sum a_n=\infty$。

**(iii)** [▶ 1:33:22](https://youtu.be/Y7Se5fFHzXo?t=5602)：$\sum\frac1n$ 和 $\sum\frac1{n^2}$ 的 $\sqrt[n]{a_n}\to1$（同 ratio test 的例子）。

【講義補充】定理 8.6 的發散條件是 $\limsup\sqrt[n]{a_n}>1$（條件比課堂的 $\liminf>1$ 寬，定理更強）：此時有無窮多項 $a_n>\lambda^n>1$，$a_n\not\to0$，級數發散（定理 8.2）。

---

## 9. root test 優於 ratio test

[▶ 1:34:01](https://youtu.be/Y7Se5fFHzXo?t=5641)

【口頭】ratio test 比較好算——不是它比較好，是它比較簡單。下面這個定理告訴你 root test 要比 ratio test 好。

**引理**：$a_n>0$ ⇒ [▶ 1:34:33](https://youtu.be/Y7Se5fFHzXo?t=5673)
$$
\liminf\frac{a_{n+1}}{a_n}\le\liminf\sqrt[n]{a_n}\le\limsup\sqrt[n]{a_n}\le\limsup\frac{a_{n+1}}{a_n}.
$$
【口頭】ratio test 可以判斷，root test 一定可以判斷（$\limsup\frac{a_{n+1}}{a_n}<1$ ⇒ $\limsup\sqrt[n]{a_n}<1$）；反過來未必。證明下次。 [▶ 1:36:18](https://youtu.be/Y7Se5fFHzXo?t=5778)

**例** [▶ 1:36:48](https://youtu.be/Y7Se5fFHzXo?t=5808)：$\sum\frac1{2^n}$、$\sum\frac1{3^n}$ 都收斂（等比級數）。把它們穿插：
$$
\sum a_n=\frac12+\frac13+\frac1{2^2}+\frac1{3^2}+\frac1{2^3}+\frac1{3^3}+\cdots
$$
當然收斂。

【Q&A】[▶ 1:38:33](https://youtu.be/Y7Se5fFHzXo?t=5913) 學生指出老師跳過了 $2^3$、$3^3$ 項；老師：「這位同學每次都會指出我的盲點來，這個很好。」

**ratio test 失敗** [▶ 1:39:04](https://youtu.be/Y7Se5fFHzXo?t=5944)：後項比前項依序是
$$
\frac23,\ \frac3{2^2},\ \left(\frac23\right)^2,\ \frac{3^2}{2^3},\ \left(\frac23\right)^3,\ \frac{3^3}{2^4},\ \dots
$$
一類是 $\left(\frac23\right)^n\to0$，另一類是 $\frac{3^n}{2^{n+1}}\to\infty$ ⇒ $\limsup=\infty$、$\liminf=0$，不定。 [▶ 1:40:49](https://youtu.be/Y7Se5fFHzXo?t=6049)

**root test 成功** [▶ 1:42:25](https://youtu.be/Y7Se5fFHzXo?t=6145)：$a_{2n-1}=\frac1{2^n}$，$a_{2n}=\frac1{3^n}$，
$$
\sqrt[2n-1]{\frac1{2^n}}\to\frac1{\sqrt2},\qquad\sqrt[2n]{\frac1{3^n}}=\frac1{\sqrt3}.
$$
$\limsup\sqrt[n]{a_n}=\frac1{\sqrt2}<1$ ⇒ 收斂，「達成任務」。 [▶ 1:44:02](https://youtu.be/Y7Se5fFHzXo?t=6242)

**總結** [▶ 1:45:18](https://youtu.be/Y7Se5fFHzXo?t=6318)：正項級數五個判斷法——比較法、輩分法、積分法、ratio test、root test。微積分沒講 limsup、liminf，都假設極限存在；但不一定存在，像穿插起來的級數極限就不存在。結論：**root test 優於 ratio test**。

---

## 10. 一頁速查表

- **極限存在 ⇔ limsup = liminf**：兩邊各給一個 $N_1,N_2$，取 max。
- **正項級數**：$S_n\uparrow$，bounded ⇔ 收斂，可寫 $\sum a_n<\infty$。
- **比較法**：$0\le a_n\le b_n$。例：$\sum\frac1n=\infty$（分組 $\ge\frac12+\frac12+\cdots$）；$\sum\frac1{n^2}\le1+\sum\frac1{n(n+1)}=2$（$=\frac{\pi^2}6$）。
- **輩分法**：$\frac{a_n}{b_n}\to\alpha\in(0,\infty)$ ⇒ 同斂散。證：$a_n<(\alpha+1)b_n$（$n>N$）。
- **積分法**：$f\searrow0$，$\int_1^\infty f<\infty$ ⇔ $\sum f(n)<\infty$（長方形往左／往右）。$\sum\frac1{n^p}$、$\sum\frac1{n(\ln n)^p}$：$p>1$ 收斂，$p\le1$ 發散。
- **ratio test**：$\limsup\frac{a_{n+1}}{a_n}<1$ 收斂（$a_{N+k}<\lambda^ka_N$）；$\liminf>1$ 發散。
- **root test**：$\limsup\sqrt[n]{a_n}<1$ 收斂（$a_n<\lambda^n$）；$\liminf>1$ 發散。
- **root ≥ ratio**：$\liminf\frac{a_{n+1}}{a_n}\le\liminf\sqrt[n]{a_n}\le\limsup\sqrt[n]{a_n}\le\limsup\frac{a_{n+1}}{a_n}$。例：$\frac12+\frac13+\frac1{2^2}+\frac1{3^2}+\cdots$ ratio 失敗、root 得 $\frac1{\sqrt2}$。

---

## 11. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| root test 優於 ratio test 的引理證明 | 第 28 集 |
| 正項級數判斷法 | 第 28 集起 一般級數、絕對收斂 |
| 冪級數收斂半徑 $\frac1{\limsup\sqrt[n]{|a_n|}}$ | 冪級數（第 54 集起） |
| $\sum\frac1{n^2}=\frac{\pi^2}6$ | Fourier series（若有時間） |

---

## 附：本集一句話總結

> **正項級數的五個判斷法——比較、輩分、積分、ratio、root——萬法歸宗都是比較法；極限不存在時改用 limsup／liminf，而且 root test 嚴格優於 ratio test（把 $\frac1{2^n}$、$\frac1{3^n}$ 穿插，ratio 失敗、root 成功）。**

---

## ⚠️ 待確認清單

1. 上課日期：逐字稿和講義都沒寫。

---

*筆記依據陳金次教授「高等微積分」單元 27 錄影逐字稿（whisper large-v3-turbo，1:46:00）與講義 `27_講義_正項級數(1).pdf` 整理。*
