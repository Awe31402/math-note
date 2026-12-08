---
course: 高等微積分（臺大數學系，101 學年度）
episode: 13
lecture: 單元 13
date: 待補
video: https://youtu.be/TvYxKEToNIk
notes: 講義 `10_講義_極限的 ε－δ 語言(1).pdf`（第四章）定理 4.13（均勻連續定理）pp. 12–13；均勻連續的例 p. 13；§4.2「Cauchy 準則」定理 4.5、例 1、例 3 pp. 5–7
---

# 第 13 集 · 單元 13：均勻連續定理、Cauchy 準則 [▶ 影片](https://youtu.be/TvYxKEToNIk)

← 上一集：[12](12-continuity-heine-borel.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[14](14-riemann-integrability-of-continuous-functions.md) →

> **課程**：高等微積分（Advanced Calculus），臺大數學系，NTU OCW 101 學年度 — 第 13 集
> **講者**：陳金次教授
> **來源**：YouTube 錄影逐字稿（1:34:38，whisper large-v3-turbo）＋ 講義 `10_講義_極限的 ε－δ 語言(1).pdf` pp. 5–7、12–13
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【講義補充】` 講義有、課堂沒講
> - `⚠️ 逐字稿缺字` 字幕聽錯；寫出原字幕和修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：「Heine–Borel」聽成「Tamperet／Time-Borad／Heinberg」，「均勻連續」聽成「免具點／精靈練續／經濟連續」，「ε」聽成「一種／一不松／IPSON」，「δ」聽成「data／データ」，「$\frac{\delta}{2}$」聽成「被二除／貝爾除／廢二廚」，「Bolzano–Weierstrass」聽成「Bosano-Wears-Fast／Vorzano-Orsus／無常用OS」，「convergent subsequence」聽成「Combotian Subsequence／Comburgent」，「Cauchy」聽成「Coshi／Kauchy／コシ／格式」，「收斂」聽成「收念／sonion」，「compact」聽成「Coblin／堪貝」，「metric space」聽成「matric space／Magic Space」。以下一律用正確的字。

> **本集與講義順序**：講義 §4.2 Cauchy 準則（第 11 集跳過的部分）在本集後半講。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 定理 4.13：均勻連續定理（Heine–Borel 證法）](#1-定理-413均勻連續定理heineborel-證法)
- [2. 第二個證法：反證法＋B–W](#2-第二個證法反證法bw)
- [3. 例：$x\log x$、$\sqrt x$](#3-例xlog-xsqrt-x)
- [4. 連續函數的三個基本定理](#4-連續函數的三個基本定理)
- [5. Cauchy 準則](#5-cauchy-準則)
- [6. 例：收斂得夠快才行](#6-例收斂得夠快才行)
- [7. 一頁速查表](#7-一頁速查表)
- [8. 與後續集數的連結](#8-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 講義 |
|---|---|---|
| 均勻連續定理（H–B 證法） | [▶ 02:29](https://youtu.be/TvYxKEToNIk?t=149) | 定理 4.13 pp. 12–13 |
| 第二證法（B–W） | [▶ 22:01](https://youtu.be/TvYxKEToNIk?t=1321) | 習題 |
| $x\log x$、$\sqrt x$ | [▶ 40:45](https://youtu.be/TvYxKEToNIk?t=2445) | p. 13 例 |
| 三個基本定理 | [▶ 57:50](https://youtu.be/TvYxKEToNIk?t=3470) | — |
| Cauchy 準則 | [▶ 1:03:18](https://youtu.be/TvYxKEToNIk?t=3798) | §4.2 定理 4.5 |
| $|x_{n+1}-x_n|<\frac1{2^n}$ vs $<\frac1n$ | [▶ 1:25:13](https://youtu.be/TvYxKEToNIk?t=5113) | 例 1、例 3 |

---

## 1. 定理 4.13：均勻連續定理（Heine–Borel 證法）

[▶ 02:29](https://youtu.be/TvYxKEToNIk?t=149)

> ⚠️ 逐字稿缺字：開頭約 2 分鐘是雜訊。

**定理 4.13（均勻連續定理）**：設 $f$ 在 $[a,b]$ 上連續，則 $f$ 在 $[a,b]$ 上均勻連續。

【口頭】從 Heine–Borel 定理馬上得到這個「非常重要的定理」。要找的 $\delta$ 和 $x$ 沒有關係；我們用 Heine–Borel 把這個 $\delta$ 找出來。 [▶ 03:22](https://youtu.be/TvYxKEToNIk?t=202)

**想法** [▶ 04:26](https://youtu.be/TvYxKEToNIk?t=266)：$f$ 在每一點連續，所以每一點有一個區間，裡面任意點和中心點的函數差 $<\varepsilon$；這些區間構成 $[a,b]$ 的 open covering。但**直接拿這些區間去蓋，做不出來**；要把它**縮一半**才行。

**證明**：給定 $\varepsilon>0$。

1. $x\in[a,b]$，$f$ 在 $x$ 點連續，存在 $\delta_x$（和 $x$ 有關）使 [▶ 05:30](https://youtu.be/TvYxKEToNIk?t=330)
$$
|f(y)-f(x)|<\frac\varepsilon2\qquad\text{當 }y\in I_{\delta_x}(x)=(x-\delta_x,x+\delta_x),\ y\in[a,b].
$$
2. **用一半去蓋** [▶ 07:03](https://youtu.be/TvYxKEToNIk?t=423)：考慮 $\mathcal F=\{I_{\frac12\delta_x}(x)\mid x\in[a,b]\}$，$\mathcal F$ 為 $[a,b]$ 上一族 open covering。
3. 根據 H–B 定理，可以在 $\mathcal F$ 中找到有窮子覆蓋 [▶ 08:51](https://youtu.be/TvYxKEToNIk?t=531)
$$
\left\{I_{\frac12\delta_1}(x_1),\ I_{\frac12\delta_2}(x_2),\ \dots,\ I_{\frac12\delta_n}(x_n)\right\},\qquad\delta_i=\delta_{x_i}.
$$
4. 取 $\delta=\min\left\{\frac12\delta_1,\dots,\frac12\delta_n\right\}$（有窮個，所以最小值 $>0$）。則當 $|x-y|<\delta$，$x,y\in[a,b]$： [▶ 09:58](https://youtu.be/TvYxKEToNIk?t=598)
   - (i) $x\in[a,b]$ ⇒ $x\in I_{\frac12\delta_j}(x_j)$ for some $j$。 [▶ 11:41](https://youtu.be/TvYxKEToNIk?t=701)
   - (ii) $|y-x|<\delta\le\frac12\delta_j$，$x\in I_{\frac12\delta_j}(x_j)$ ⇒ $|y-x_j|\le|y-x|+|x-x_j|<\frac12\delta_j+\frac12\delta_j=\delta_j$，所以 $x,y\in I_{\delta_j}(x_j)$。 [▶ 14:40](https://youtu.be/TvYxKEToNIk?t=880)
   - 所以 [▶ 17:25](https://youtu.be/TvYxKEToNIk?t=1045)
$$
|f(x)-f(y)|\le|f(x)-f(x_j)|+|f(x_j)-f(y)|<\frac\varepsilon2+\frac\varepsilon2=\varepsilon .\qquad\square
$$

**圖示**（講義 Figure 4.5；老師用二維圓盤畫） [▶ 12:21](https://youtu.be/TvYxKEToNIk?t=741)：$x$ 落在以 $x_j$ 為心、半徑 $\frac12\delta_j$ 的小圓盤裡；$y$ 和 $x$ 的距離 $<\delta\le\frac12\delta_j$，所以以 $x$ 為心、半徑 $\delta$ 的圓盤整個落在以 $x_j$ 為心、半徑 $\delta_j$ 的大圓盤裡。$x,y$ 都在大圓盤裡，各自和圓心 $x_j$ 的函數差 $<\frac\varepsilon2$，兩點的差就 $<\varepsilon$。

【口頭】[▶ 19:08](https://youtu.be/TvYxKEToNIk?t=1148) 要點：用原來的區間去蓋，那個 $\delta$ 取不出來；縮一半，用一半去蓋。以前這題常被拿來考，很多同學做不出來，就是用原來那個區間去蓋。 [▶ 21:31](https://youtu.be/TvYxKEToNIk?t=1291)

【講義補充】Remark：(1) 分析中第 2 點考慮 $\mathcal F=\{I_{\delta_x/2}(x)\}$，取 $\delta_x/2$ 是關鍵，$\delta_x$ 太鬆逼不出來。(2) 我們初次見識到 Heine–Borel 的妙處：無窮化有窮，有窮可以取最小的，最小的大於 0，可以讓我們渡過關山，妙！

> 以下**不是逐字稿內容**：為什麼用 $\delta_x$ 本身去蓋不行？若 $x\in I_{\delta_j}(x_j)$ 且 $|y-x|<\delta$，$y$ 可能跑出 $I_{\delta_j}(x_j)$（$x$ 靠近邊界時），就無法用 $f(x_j)$ 當中介。縮一半保證 $x$ 離邊界至少 $\frac12\delta_j$。

---

## 2. 第二個證法：反證法＋B–W

[▶ 22:01](https://youtu.be/TvYxKEToNIk?t=1321)

【口頭】這個證明本來放在習題四，老師還是拿來講。看起來比較簡單，但**只能在 $\mathbb R^n$ 裡用**，在一般的 metric space 裡行不通。

**證明**（反證法）：

1. **否定命題** [▶ 24:01](https://youtu.be/TvYxKEToNIk?t=1441)：若 $f$ 在 $[a,b]$ 上非均勻連續，則存在 $\varepsilon>0$，對任意 $\delta>0$，存在 $x,y\in[a,b]$，$|x-y|<\delta$，但 $|f(x)-f(y)|\ge\varepsilon$。
2. 取 $\delta_n=\frac1n$：存在 $x_n,y_n\in[a,b]$，[▶ 26:18](https://youtu.be/TvYxKEToNIk?t=1578)
$$
|x_n-y_n|<\frac1n,\qquad|f(x_n)-f(y_n)|\ge\varepsilon . \tag{1}
$$
3. $\{x_n\}\subset[a,b]$ 為有界數列，由 B–W 定理，存在收斂子數列 $x_{n_k}\to x_0$。$x_{n_k}\in[a,b]$，所以 $x_0\in[a,b]$——**閉區間才有這個性質**。 [▶ 28:18](https://youtu.be/TvYxKEToNIk?t=1698)
4. 把 index 套到 $\{y_{n_k}\}\subset[a,b]$，同理存在收斂子數列 $y_{n_{k_j}}\to y_0\in[a,b]$。（$x_{n_{k_j}}$ 是 $x_{n_k}$ 的子數列，仍收斂到 $x_0$。） [▶ 29:48](https://youtu.be/TvYxKEToNIk?t=1788)
5. $|x_{n_{k_j}}-y_{n_{k_j}}|<\frac1{n_{k_j}}\to0$，所以 $x_0=y_0$。 [▶ 33:46](https://youtu.be/TvYxKEToNIk?t=2026)
6. $f$ 在 $x_0,y_0$ 連續：$f(x_{n_{k_j}})\to f(x_0)$，$f(y_{n_{k_j}})\to f(y_0)$。 [▶ 32:01](https://youtu.be/TvYxKEToNIk?t=1921) 所以 $f(x_0)=f(y_0)$。 (2)
7. 但由 (1)，$|f(x_{n_{k_j}})-f(y_{n_{k_j}})|\ge\varepsilon$；令 $j\to\infty$ 得 $|f(x_0)-f(y_0)|\ge\varepsilon$。 (3) 這與 (2) 衝突。 $\square$ [▶ 35:24](https://youtu.be/TvYxKEToNIk?t=2124)

> 以下**不是逐字稿內容**：第 6 步用到「$f$ 在 $x_0$ 連續 ⇒ $x_n\to x_0$ 時 $f(x_n)\to f(x_0)$」，這是習題四第 4 題（序列式極限）的一個方向。

【口頭】[▶ 37:39](https://youtu.be/TvYxKEToNIk?t=2259) 在 $\mathbb R^n$ 中可以這樣做：第一個座標取子數列，再套到第二個座標取子數列，一直堆下來。但在無窮維的 $\ell^2$ 或一般 metric space 裡，沒有 B–W 定理，這方法就不行。「這個方法好像不必用到 compact 的觀念，但老師還是建議你們吸收消化第一個證明」：H–B 定理衍生出 compact 的概念——用 open set 去蓋一個集合，總能 reduce 到 finite subcovering，就稱它為 compact。推廣到 $\mathbb R^n$ 或更一般的 metric space，有 compact 就能操作第一個證明。所以**第一個證明比較重要**。 [▶ 39:42](https://youtu.be/TvYxKEToNIk?t=2382)

---

## 3. 例：$x\log x$、$\sqrt x$

[▶ 40:45](https://youtu.be/TvYxKEToNIk?t=2445)

### 3.1 $f(x)=x\log x$

**(a) 在 $(0,1]$ 上均勻連續** [▶ 41:55](https://youtu.be/TvYxKEToNIk?t=2515)：

1. 羅必達（$\frac\infty\infty$）：
$$
\lim_{x\to0^+}x\log x=\lim_{x\to0^+}\frac{\log x}{1/x}=\lim_{x\to0^+}\frac{1/x}{-1/x^2}=\lim_{x\to0^+}(-x)=0 .
$$
2. 把 $f$ 延拓：定義 $f(0)=0$，則 $f$ 在 $[0,1]$ 上連續，由定理 4.13 均勻連續，所以在 $(0,1]$ 上均勻連續。 [▶ 44:00](https://youtu.be/TvYxKEToNIk?t=2640)

**(b) 在 $(0,\infty)$ 上非均勻連續** [▶ 45:04](https://youtu.be/TvYxKEToNIk?t=2704)：$x\log x$ 比一次式長得快，猜它不均勻連續。對任意 $\delta>0$，取 $y=x+\delta$：
$$
f(y)-f(x)=(x+\delta)\log(x+\delta)-x\log x>(x+\delta)\log x-x\log x=\delta\log x\to\infty\quad(x\to\infty).
$$
所以對 $\varepsilon=1$，總能找到 $x$ 使 $|f(x+\delta)-f(x)|>1$，不可能均勻連續。 [▶ 46:37](https://youtu.be/TvYxKEToNIk?t=2797)

### 3.2 $f(x)=\sqrt x$ 在 $[0,\infty)$ 上均勻連續

[▶ 48:15](https://youtu.be/TvYxKEToNIk?t=2895)

【口頭】$\sqrt x$ 跑得比一次式慢，看起來應該均勻連續。$f'(x)=\frac1{2\sqrt x}$，在 0 那一點導數無窮大，不能直接用定理 4.11；但在 0 點是連續的。

1. $|f'(x)|=\frac1{2\sqrt x}\le\frac12$ 當 $x\ge1$，所以 $f$ 在 $[1,\infty)$ 上均勻連續（定理 4.11）。給定 $\varepsilon>0$，$\exists\delta_1$（不妨設 $\delta_1<1$）使 [▶ 50:41](https://youtu.be/TvYxKEToNIk?t=3041)
$$
|f(x)-f(y)|<\varepsilon\quad\text{當 }|x-y|<\delta_1,\ x,y\in[1,\infty). \tag{1}
$$
2. **稍微退一下**，考慮 $[0,2]$（不要用 $[0,1]$）：$f$ 在 $[0,2]$ 上連續 ⇒ 均勻連續，$\exists\delta_2$（不妨設 $\delta_2<1$）使 [▶ 53:28](https://youtu.be/TvYxKEToNIk?t=3208)
$$
|f(x)-f(y)|<\varepsilon\quad\text{當 }|x-y|<\delta_2,\ x,y\in[0,2]. \tag{2}
$$
3. 取 $\delta=\min\{\delta_1,\delta_2\}$。則 $|x-y|<\delta<1$ ⇒ $x,y\in[0,2]$ 或 $x,y\in[1,\infty)$，分別被 (2) 或 (1) 控制，所以 $|f(x)-f(y)|<\varepsilon$。 $\square$ [▶ 55:06](https://youtu.be/TvYxKEToNIk?t=3306)

【口頭】[▶ 55:39](https://youtu.be/TvYxKEToNIk?t=3339) 為什麼要讓兩個區間 **overlap**（重疊寬度 1）？這樣取出的 $\delta<1$ 保證 $x,y$ 要嘛都在這一段、要嘛都在那一段，不會一個在 $[0,1]$、一個在 $[1,\infty)$ 而需要另外討論。「重疊一下才有轉圜的空間」；不重疊也可以做，但比較麻煩。

【講義補充】講義例 (a)：$f(x)=x^2$ 在 $[0,\infty)$ 上非均勻連續：對 $\varepsilon=1$、任意 $\delta>0$，取 $y=x+\frac\delta2$，$|y^2-x^2|=\frac\delta2(2x+\frac\delta2)>\delta x>1$ 當 $x>\frac1\delta$。

---

## 4. 連續函數的三個基本定理

[▶ 57:50](https://youtu.be/TvYxKEToNIk?t=3470)

$f$ 在 $[a,b]$ 上連續：

1. **中間值定理**：$f(a)f(b)<0$ ⇒ $\exists c\in(a,b)$，$f(c)=0$。
2. **最大最小值定理**：$\exists x_1,x_2\in[a,b]$，$m=f(x_1)\le f(x)\le f(x_2)=M$，$\forall x\in[a,b]$。
3. **均勻連續定理**。

【口頭】[▶ 1:01:29](https://youtu.be/TvYxKEToNIk?t=3689) 1 和 2 ⇒ 連續函數把最大最小值之間的任何值填滿：$m<y<M$ ⇒ $\exists x\in[a,b]$，$f(x)=y$。3 將保證 $\int_a^bf(x)\,dx$ 存在（Riemann 可積）。「這三個基本定理大家要切記在心。」 [▶ 1:00:26](https://youtu.be/TvYxKEToNIk?t=3626)

---

## 5. Cauchy 準則

[▶ 1:03:18](https://youtu.be/TvYxKEToNIk?t=3798)

數列 $\{a_n\}$ 若 $\lim a_n$ 存在且等於 $l$，依定義：$\forall\varepsilon>0\ \exists N$ 使 $|a_n-l|<\varepsilon$ 當 $n>N$。要判斷收斂，依定義你必須知道 $l$，但很多情況 $l$ 未必容易求得！ [▶ 1:04:21](https://youtu.be/TvYxKEToNIk?t=3861)

【口頭】Cauchy 從另一個觀點看：這些數列如果收斂得夠快，它應該就有極限。

**Cauchy's Criterion**：稱數列 $\{a_n\}$ 滿足 Cauchy's criterion，若且唯若 $\forall\varepsilon>0\ \exists N$ 使 [▶ 1:05:45](https://youtu.be/TvYxKEToNIk?t=3945)
$$
|a_m-a_n|<\varepsilon\qquad\text{當 }m,n>N
$$
（或 $|a_{n+k}-a_n|<\varepsilon$ 當 $n>N$，$\forall k\in\mathbb N$）。

**定義 4.3**：稱 $\{a_n\}$ 為 **Cauchy sequence**，若其滿足 Cauchy's criterion。

**定理 4.5**：$\lim_{n\to\infty}a_n$ 存在 ⇔ $\{a_n\}$ 為 Cauchy sequence。 [▶ 1:06:45](https://youtu.be/TvYxKEToNIk?t=4005)

**證明**：

**(⇒)** [▶ 1:07:25](https://youtu.be/TvYxKEToNIk?t=4045) 設 $\lim a_n=l$。給定 $\varepsilon>0$，$\exists N$ 使 $|a_n-l|<\frac\varepsilon2$ 當 $n>N$。於是
$$
|a_m-a_n|\le|a_m-l|+|a_n-l|<\frac\varepsilon2+\frac\varepsilon2=\varepsilon,\qquad m,n>N .
$$

**(⇐)** [▶ 1:09:03](https://youtu.be/TvYxKEToNIk?t=4143)

1. **Claim：$\{a_n\}$ 有界。** 對 $\varepsilon=1$，$\exists N$ 使 $|a_m-a_n|<1$ 當 $m,n>N$；特別 $|a_m-a_{N+1}|<1$，$\forall m>N$ ⇒ $|a_m|<1+|a_{N+1}|$，$m>N$。取 $M=\max\{|a_1|,\dots,|a_N|,|a_{N+1}|+1\}$，則 $|a_n|\le M$，$\forall n$。 [▶ 1:09:44](https://youtu.be/TvYxKEToNIk?t=4184)
   - 【口頭】bounded 有什麼好處？收斂子數列就會出來了，子數列會把原來的數列帶進收斂。 [▶ 1:11:44](https://youtu.be/TvYxKEToNIk?t=4304)
2. 依 B–W 定理，$\{a_n\}$ 有收斂子數列 $\{a_{n_k}\}$，$\lim_{k\to\infty}a_{n_k}=l$。 [▶ 1:12:21](https://youtu.be/TvYxKEToNIk?t=4341)
3. **Claim：$\lim a_n=l$。** 給定 $\varepsilon>0$：
   - $\{a_n\}$ 為 Cauchy sequence，$\exists N_1$ 使 $|a_m-a_n|<\frac\varepsilon2$ 當 $m,n>N_1$。
   - $\lim a_{n_k}=l$，$\exists N_2$ 使 $|a_{n_k}-l|<\frac\varepsilon2$ 當 $k>N_2$。 [▶ 1:13:25](https://youtu.be/TvYxKEToNIk?t=4405)
   - 取 $N=\max\{N_1,N_2\}$，並選定 $k>N$（則 $n_k\ge k>N$）。當 $n>N$： [▶ 1:19:18](https://youtu.be/TvYxKEToNIk?t=4758)
$$
|a_n-l|\le|a_n-a_{n_k}|+|a_{n_k}-l|<\frac\varepsilon2+\frac\varepsilon2=\varepsilon .\qquad\square
$$

【口頭】[▶ 1:18:07](https://youtu.be/TvYxKEToNIk?t=4687) 老師寫到一半說「我大概肚子餓了，有點沒力氣，我太太常說那是血糖不夠。」

**Remark** [▶ 1:20:20](https://youtu.be/TvYxKEToNIk?t=4820)：

- (a) 「$\lim a_n$ 存在」⇒「$\{a_n\}$ 為 Cauchy sequence」純為極限的論述，與實數的完備性無關。
- (b) 「Cauchy sequence」⇒「$\lim a_n$ 存在」需要 B–W 定理（用子數列把整個數列帶出來），其背後就是**實數的完備性**。因此「Cauchy sequence 等價於收斂數列」只有在 $\mathbb R^n$ 中成立，對一般的 metric space 不一定成立。 [▶ 1:22:00](https://youtu.be/TvYxKEToNIk?t=4920)
- 【口頭】有些 metric space 要求它的 Cauchy sequence 都收斂，這種 metric space 叫**完備**（complete）——等於把實數的完備性灌進去，這種空間有很多好的特性，以後再談。 [▶ 1:22:41](https://youtu.be/TvYxKEToNIk?t=4961)

**$\mathbb R^2$ 的 B–W** [▶ 1:23:43](https://youtu.be/TvYxKEToNIk?t=5023)：$\mathbb R$ 中用閉區間套住、二等分，總有一半含無窮多項；$\mathbb R^2$ 中一個有界數列，用一個方塊套住，**四等分**，四塊中一定有一塊含數列中無窮多點；再四等分……方塊套逼出一點，就是收斂子數列的極限。$\mathbb R^n$ 一樣。但無窮維（$\ell^2$）沒辦法這樣做。

【講義補充】於 $\mathbb R^n$ 中，稱 $\{\mathbf x_n\}$ 為 Cauchy sequence 若 $\forall\varepsilon>0\ \exists N$ 使 $\|\mathbf x_m-\mathbf x_n\|<\varepsilon$ 當 $m,n>N$。$\mathbb R^n$ 中有 B–W 定理，故**定理 4.6**：$\{\mathbf x_n\}\subset\mathbb R^n$，則 $\lim\mathbf x_n$ 存在 ⇔ $\{\mathbf x_n\}$ 為 Cauchy sequence。

---

## 6. 例：收斂得夠快才行

### 6.1 例 1：$|x_{n+1}-x_n|<\frac1{2^n}$ ⇒ $\lim x_n$ 存在

[▶ 1:25:13](https://youtu.be/TvYxKEToNIk?t=5113)

【口頭】前後兩項的差收斂得夠快，數列就「跑不遠」：這一步 $<\frac12$，下一步 $<\frac1{2^2}$，再下一步 $<\frac1{2^3}$……它只好收斂。 [▶ 1:26:16](https://youtu.be/TvYxKEToNIk?t=5176)

**證明**：
$$
|x_{n+k}-x_n|\le\sum_{j=n}^{n+k-1}|x_{j+1}-x_j|<\sum_{j=n}^\infty\frac1{2^j}=\frac1{2^{n-1}} .
$$
給定 $\varepsilon>0$，取 $N$ 使 $\frac1{2^{N-1}}<\varepsilon$，則 $|x_{n+k}-x_n|<\varepsilon$，$\forall n>N$，$\forall k$。$\{x_n\}$ 為 Cauchy sequence，故 $\lim x_n$ 存在。 $\square$ [▶ 1:26:47](https://youtu.be/TvYxKEToNIk?t=5207)

【口頭】[▶ 1:30:12](https://youtu.be/TvYxKEToNIk?t=5412) 主要是用到 $\sum\frac1{2^n}$ 是收斂級數：被一個收斂級數 bounded，$n$ 夠大尾巴就會很小。

### 6.2 例 3：$|x_{n+1}-x_n|<\frac1n$ $\not\Rightarrow$ $\lim x_n$ 存在

[▶ 1:29:42](https://youtu.be/TvYxKEToNIk?t=5382)

雖然 $\frac1n\to0$，但 $\sum\frac1n=\infty$（發散），無法保證 $\{x_n\}$ 為 Cauchy sequence。

**例** [▶ 1:31:15](https://youtu.be/TvYxKEToNIk?t=5475)：$x_n=\ln n$。$\ln n$ 是 $y=\frac1x$ 從 1 到 $n$ 下方的面積；
$$
|x_{n+1}-x_n|=\ln(n+1)-\ln n=\int_n^{n+1}\frac{dx}x<\frac1n
$$
（$n$ 到 $n+1$ 那一塊面積小於高 $\frac1n$、寬 1 的長方形）。但 $\lim\ln n=\infty$！

【講義補充】講義寫 $|x_{n+1}-x_n|=\ln\left(1+\frac1n\right)<\frac1n$（注意 $\ln(1+x)<x$，$\forall x>-1$）。

> ⚠️ 逐字稿缺字：[▶ 1:30:43](https://youtu.be/TvYxKEToNIk?t=5443) 老師先說「$x_n=n\log n$」，接著畫圖用的是 $\log n$，以講義的 $\ln n$ 為準。

---

## 7. 一頁速查表

- **定理 4.13**：$[a,b]$ 上連續 ⇒ 均勻連續。**關鍵一步**：用 $I_{\delta_x/2}(x)$ 蓋，H–B 取有窮個，$\delta=\min\frac{\delta_j}2$；$x\in I_{\delta_j/2}(x_j)$、$|y-x|<\delta$ ⇒ $x,y\in I_{\delta_j}(x_j)$，$\frac\varepsilon2+\frac\varepsilon2$。
- **第二證法**：否定命題取 $\delta=\frac1n$，B–W 取子數列兩次，$x_0=y_0$ 但 $|f(x_0)-f(y_0)|\ge\varepsilon$。只在 $\mathbb R^n$ 可用。
- **$x\log x$**：$(0,1]$ 上延拓 $f(0)=0$ 後均勻連續；$(0,\infty)$ 上 $f(x+\delta)-f(x)>\delta\log x\to\infty$，非均勻連續。
- **$\sqrt x$ 在 $[0,\infty)$**：$[1,\infty)$ 用 $|f'|\le\frac12$、$[0,2]$ 用定理 4.13，**重疊**，$\delta=\min\{\delta_1,\delta_2\}<1$。
- **三大定理**：中間值、最大最小值、均勻連續（⇒ 積分存在）。
- **Cauchy**：$|a_m-a_n|<\varepsilon$（$m,n>N$）⇔ 收斂。(⇐) 有界 → B–W 子數列 → $|a_n-l|\le|a_n-a_{n_k}|+|a_{n_k}-l|$。背後是完備性。
- **$|x_{n+1}-x_n|<2^{-n}$ ⇒ 收斂**（尾巴 $<2^{1-n}$）；**$<\frac1n$ 不行**（$\ln n$）。

---

## 8. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 均勻連續 ⇒ $\int_a^bf$ 存在 | 第 14 集「打通督脈」 |
| compact、H–B 在 $\mathbb R^n$ | 第 15 集起 $\mathbb R^n$ 的 Topology |
| complete metric space、Cauchy 不一定收斂 | 第 19 集起 Metric Space |
| 序列式極限 | 習題四第 4 題 |

---

## 附：本集一句話總結

> **閉區間上的連續函數均勻連續：關鍵是用「一半的區間」去蓋，H–B 取有窮個再取最小；Cauchy 準則讓我們不必知道極限值就能判斷收斂，但它背後靠的是實數的完備性。**

---

## ⚠️ 待確認清單

1. [▶ 00:00](https://youtu.be/TvYxKEToNIk?t=0)–[▶ 02:29](https://youtu.be/TvYxKEToNIk?t=149) 開頭逐字稿是雜訊。
2. 上課日期：逐字稿和講義都沒寫。

---

*筆記依據陳金次教授「高等微積分」單元 13 錄影逐字稿（whisper large-v3-turbo，1:34:38）與講義 `10_講義_極限的 ε－δ 語言(1).pdf` 整理。*
