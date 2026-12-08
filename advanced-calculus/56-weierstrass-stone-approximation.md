---
course: 高等微積分（臺大數學系，101 學年度）
episode: 56
lecture: 單元 56
date: 待補
video: https://youtu.be/ZuQ_vfGqXoU
notes: 講義 `54_講義_函數列(1).pdf`（第十三章）§13.6 A. 古典 Weierstrass 逼近定理（定理 13-7，加權平均證法、Bernstein polynomial）、B. Stone 的推廣（定義 13-2 Algebra、定義 13-3 辨識相異點、例 1–7、Lemma 13-1、13-2、定理 13-9 證明步驟 1–4 的前半）
---

# 第 56 集 · 單元 56：Weierstrass 逼近定理與 Stone 的推廣 [▶ 影片](https://youtu.be/ZuQ_vfGqXoU)

← 上一集：[55](55-uniform-convergence-differentiation.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[57](57-arzela-ascoli-theorem.md) →

> **課程**：高等微積分（Advanced Calculus），臺大數學系，NTU OCW 101 學年度 — 第 56 集
> **講者**：陳金次教授
> **來源**：YouTube 錄影逐字稿（1:41:33，whisper large-v3-turbo）＋ 講義 `54_講義_函數列(1).pdf` §13.6
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【Q&A】` 學生提問與回答
> - `【講義補充】` 講義有、課堂沒講
> - `⚠️ 逐字稿缺字` 字幕聽錯；寫出原字幕和修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：「Weierstrass approximation」聽成「WESA approximation／OS approximation／Wrestal Appossumation／OSR／Wessels Apportionment」，「polynomial」聽成「Polynoma／Poninomial／Polimium」，「kernel function」聽成「Colonel-Function／Kernohan／Curnal／kernol」，「加權平均」聽成「架圈平均／家眷瓶金／架權平均」，「convolution」聽成「compolution／conflation」，「$\alpha_n$」聽成「阿花N／rn」，「Bernstein」聽成「文斯坦／Brunstein」，「algebra」聽成「Ardua／argebra／Archive／Archival／r去」，「separate points」聽成「Severate Point」照用，「even polynomial」聽成「event polynomial」，「dense」聽成「dance」，「compact metric space」聽成「Compat Matrix Space」，「Bernoulli」聽成「Belounia」，「擺線（cycloid）」聽成「白線／百線」，「變分學」聽成「辯論學」，「Abel」聽成「阿伯爾／阿比爾」，「open covering」聽成「OpenCovering／OpenCoupling」，「finite subcover」聽成「finite subcarbin」，「天羅」聽成「天螺」。逐字稿中「字幕翻譯…」「ます иссala 整理 分解 cav詞 assignment 笹」「谢谢观看」「优优独播剧场」是字幕雜訊，略去。以下一律用正確的字。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. Weierstrass 逼近定理](#1-weierstrass-逼近定理)
- [2. 核函數與加權平均](#2-核函數與加權平均)
- [3. 證明：把拋物線 n 次方](#3-證明把拋物線-n-次方)
- [4. 推廣到 ℝᵐ](#4-推廣到-ℝᵐ)
- [5. Stone：Algebra 與辨識相異點](#5-stonealgebra-與辨識相異點)
- [6. 例子：偶次多項式、三角多項式](#6-例子偶次多項式三角多項式)
- [7. Stone–Weierstrass 定理](#7-stoneweierstrass-定理)
- [8. 【口頭】巧與拙：Bernstein、Bernoulli 兄弟](#8-口頭巧與拙bernsteinbernoulli-兄弟)
- [9. 證明步驟 1–3](#9-證明步驟-13)
- [10. 證明步驟 4：天羅地網](#10-證明步驟-4天羅地網)
- [11. 一頁速查表](#11-一頁速查表)
- [12. 與後續集數的連結](#12-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 講義 |
|---|---|---|
| Weierstrass 定理 | [▶ 00:00](https://youtu.be/ZuQ_vfGqXoU?t=0) | 定理 13-7 |
| 核函數 | [▶ 02:46](https://youtu.be/ZuQ_vfGqXoU?t=166) | §13.6 A |
| 證明 | [▶ 07:03](https://youtu.be/ZuQ_vfGqXoU?t=423) | §13.6 A |
| $\mathbb R^m$ | [▶ 23:18](https://youtu.be/ZuQ_vfGqXoU?t=1398) | — |
| Algebra、separate | [▶ 33:18](https://youtu.be/ZuQ_vfGqXoU?t=1998) | 定義 13-2、13-3 |
| Stone–Weierstrass | [▶ 49:55](https://youtu.be/ZuQ_vfGqXoU?t=2995) | 定理 13-9 |
| 證明 1–3 | [▶ 58:21](https://youtu.be/ZuQ_vfGqXoU?t=3501) | — |
| 證明 4 | [▶ 1:16:39](https://youtu.be/ZuQ_vfGqXoU?t=4599) | — |

---

## 1. Weierstrass 逼近定理

[▶ 00:00](https://youtu.be/ZuQ_vfGqXoU?t=0)

**定理 13-7**：$f$ 在 $[a,b]$ 上連續，則 $\forall\varepsilon>0$，存在多項式 $P$ 使
$$
|f(x)-P(x)|<\varepsilon\qquad\forall x\in[a,b].
$$
簡單講：任意連續函數都可以用多項式均勻逼近——在 $f\pm\varepsilon$ 的帶子裡可以找到一個多項式。 [▶ 01:43](https://youtu.be/ZuQ_vfGqXoU?t=103)

證法很多：Bernstein 的妙證、用核函數（加權平均）、Stone 推廣到一般的 algebra。這裡用加權平均。 [▶ 02:14](https://youtu.be/ZuQ_vfGqXoU?t=134)

---

## 2. 核函數與加權平均

[▶ 02:46](https://youtu.be/ZuQ_vfGqXoU?t=166)

**核函數**（kernel）$\{K_n\}$：

1. $K_n\ge0$，$\int K_n=1$；
2. $\forall\delta>0$：$\int_{|x|<\delta}K_n\,dx\to1$（$n\to\infty$）——權重匯集到原點。 [▶ 03:50](https://youtu.be/ZuQ_vfGqXoU?t=230)

**加權平均** [▶ 04:56](https://youtu.be/ZuQ_vfGqXoU?t=296)：$f$ 連續（且有界或緊支撐），
$$
(K_n*f)(x)=\int_{\mathbb R}K_n(x-t)f(t)\,dt\to f(x)\quad\text{uniformly}.
$$
把核平移到 $x$（左右對調），對 $f$ 做加權平均；權重集中在 $x$，所以 $n$ 大時趨近 $f(x)$；$f$ 連續則收斂是均勻的（上次講過）。 [▶ 06:00](https://youtu.be/ZuQ_vfGqXoU?t=360)

---

## 3. 證明：把拋物線 n 次方

[▶ 07:03](https://youtu.be/ZuQ_vfGqXoU?t=423)

不妨設 $[a,b]\subset$ 某個區間、$f$ 連續延拓到 $\mathbb R$ 上適當處（講義做法）。

**造核** [▶ 07:38](https://youtu.be/ZuQ_vfGqXoU?t=458)：
$$
K_n(x)=\begin{cases}\dfrac{(1-x^2)^n}{2\alpha_n},&|x|\le1\\0,&|x|>1\end{cases},\qquad\alpha_n=\int_0^1(1-x^2)^n\,dx .
$$
拋物線 $1-x^2$ 在 $|x|<1$ 處小於 1，取 $n$ 次方後就降下來趨近 0（只有 $x=0$ 還是 1）；再除以面積 $2\alpha_n$，又把它拉上去，積分為 1。 [▶ 08:08](https://youtu.be/ZuQ_vfGqXoU?t=488)

**檢查條件 2** [▶ 11:57](https://youtu.be/ZuQ_vfGqXoU?t=717)：令 $\beta_n=\int_\delta^1(1-x^2)^n\,dx$，
$$
\int_{|x|\ge\delta}K_n=\frac{\beta_n}{\alpha_n},\quad\text{要證}\to0 .
$$
1. **分母放小**（積不出來就變成會積的）[▶ 14:03](https://youtu.be/ZuQ_vfGqXoU?t=843)：$0\le x\le1$ 時 $x^2\le x$，$1-x^2\ge1-x$：
$$
\alpha_n\ge\int_0^1(1-x)^n\,dx=\frac1{n+1}.
$$
   （另一個辦法是乘上 $x$：$\int_0^1x(1-x^2)^n\,dx$ 也會積。）
2. **分子放大** [▶ 17:39](https://youtu.be/ZuQ_vfGqXoU?t=1059)：在 $[\delta,1]$ 上 $(1-x^2)^n\le(1-\delta^2)^n$ ⇒ $\beta_n\le(1-\delta^2)^n(1-\delta)$。
3. $$\frac{\beta_n}{\alpha_n}\le(n+1)(1-\delta)(1-\delta^2)^n\to0,$$ 因為 $1-\delta^2<1$，它的 $n$ 次方一定「吃定」$n+1$。 [▶ 18:48](https://youtu.be/ZuQ_vfGqXoU?t=1128)

**結論** [▶ 19:49](https://youtu.be/ZuQ_vfGqXoU?t=1189)：
$$
(K_n*f)(x)=\frac1{2\alpha_n}\int\left(1-(x-t)^2\right)^nf(t)\,dt\rightrightarrows f(x),
$$
而左邊展開後是 $x$ 的 $2n$ 次**多項式** $P_{2n}(x)$。 [▶ 21:32](https://youtu.be/ZuQ_vfGqXoU?t=1292)

【口頭】[▶ 22:42](https://youtu.be/ZuQ_vfGqXoU?t=1362) 知道用 convolution 其實很簡單：加權平均，找一個適當的函數做加權平均，它就變成 polynomial。

【Q&A】[▶ 29:30](https://youtu.be/ZuQ_vfGqXoU?t=1770) 學生問：核在 $[-1,1]$ 外是 0，積分範圍實際是 $t\in[x-1,x+1]$，會隨 $x$ 改變，為什麼還是多項式？老師：不要那樣困擾自己；（講義的做法是 $f$ 只在一個小區間上非零，使 $|x-t|\le1$ 永遠成立）展開 $(1-(x-t)^2)^n$ 對 $t$ 積分出來就是 $x$ 的多項式。 [▶ 31:14](https://youtu.be/ZuQ_vfGqXoU?t=1874)

> ⚠️ 待確認：[▶ 29:30](https://youtu.be/ZuQ_vfGqXoU?t=1770)–[▶ 31:45](https://youtu.be/ZuQ_vfGqXoU?t=1905) 這段問答字幕很亂，老師的回答沒有明確說「把 $f$ 的支撐限制在長度 < 1 的區間」；括號內的說明是**推論**（依講義的標準做法），講義此處細節未逐字比對。

---

## 4. 推廣到 ℝᵐ

[▶ 23:18](https://youtu.be/ZuQ_vfGqXoU?t=1398)

$f$ 在方體 $Q\subset\mathbb R^m$ 上連續，用乘積核
$$
\frac{1}{(2\alpha_n)^m}\int_Q\prod_{i=1}^m\left(1-(x_i-t_i)^2\right)^nf(t)\,dt\rightrightarrows f(x),
$$
左邊是 $x_1,\dots,x_m$ 的多項式。 [▶ 24:03](https://youtu.be/ZuQ_vfGqXoU?t=1443)

> ⚠️ 逐字稿缺字：[▶ 26:00](https://youtu.be/ZuQ_vfGqXoU?t=1560)–[▶ 32:45](https://youtu.be/ZuQ_vfGqXoU?t=1965) 學生陸續提醒：分母要除 $2\alpha_n$（$m$ 次方）、$f(t)$ 漏寫、維度 $\mathbb R^n$ 的 $n$ 和次方的 $n$ 打架——老師改成 $\mathbb R^m$，次方仍是 $n$。上面已整理。

---

## 5. Stone：Algebra 與辨識相異點

[▶ 33:18](https://youtu.be/ZuQ_vfGqXoU?t=1998)

【口頭】Stone（美國數學家）把 Weierstrass 定理推廣到更一般的空間，而且不限多項式——很漂亮的推廣。

$X$ 為 **compact metric space**，$C(X)$ 為 $X$ 上一切實連續函數。 [▶ 34:37](https://youtu.be/ZuQ_vfGqXoU?t=2077)

想法 [▶ 35:12](https://youtu.be/ZuQ_vfGqXoU?t=2112)：多項式相加、相乘還是多項式——把這個要素抽出來。但只有 $\{0,1\}$ 這種也滿足，用它去逼任何函數是笑話；所以東西不能太少，要能**辨識相異點**。 [▶ 36:15](https://youtu.be/ZuQ_vfGqXoU?t=2175)

**定義 13-2（Algebra）** [▶ 37:17](https://youtu.be/ZuQ_vfGqXoU?t=2237)：$\mathcal A\subset C(X)$ 稱為 algebra，若

1. （講義）$1\in\mathcal A$；
2. $f\in\mathcal A$ ⇒ $cf\in\mathcal A$；
3. $f,g\in\mathcal A$ ⇒ $f+g$、$fg\in\mathcal A$。

**定義 13-3（separate points）** [▶ 37:52](https://youtu.be/ZuQ_vfGqXoU?t=2272)：$\forall x\ne y\in X$，$\exists f\in\mathcal A$ 使 $f(x)\ne f(y)$。表示 $\mathcal A$ 裡的東西不能太少。

【講義補充】講義比喻：能辨識相異點的叫「鷹眼集」，不能的叫「老花集」（兩點看成一點）。

---

## 6. 例子：偶次多項式、三角多項式

[▶ 39:26](https://youtu.be/ZuQ_vfGqXoU?t=2366)

1. **$C[a,b]$，由 $1$、$x$ 生成的 algebra** = 一切多項式 [▶ 40:31](https://youtu.be/ZuQ_vfGqXoU?t=2431)：相乘封閉 ⇒ $x^2,x^3,\dots$ 都在，再乘常數相加。它 separate points（$x\ne y$ 時 $p(x)=x$ 就分得開）。 [▶ 43:11](https://youtu.be/ZuQ_vfGqXoU?t=2591)
2. **由 $1$、$x^2$ 生成** = 一切偶次多項式 [▶ 43:41](https://youtu.be/ZuQ_vfGqXoU?t=2621)：
   - 在 $[a,b]$、$a>0$（講義：$[0,1]$）上 separate points ⇒ 連續函數可以用偶次多項式逼近。 [▶ 44:41](https://youtu.be/ZuQ_vfGqXoU?t=2681)
   - 在 $[-1,1]$ 上不行：偶次多項式看不出 $x$ 和 $-x$ 的差別。例如 $f(x)=x$：偶次多項式左右對稱，能逼近一邊就逼近不了另一邊。 [▶ 45:45](https://youtu.be/ZuQ_vfGqXoU?t=2745)
3. **單位圓周 $T$ 上的三角多項式**（由 $1$、$\sin x$、$\cos x$ 生成）[▶ 46:57](https://youtu.be/ZuQ_vfGqXoU?t=2817)：separate points ⇒ $T$ 上的連續函數都可以用三角多項式均勻逼近。 [▶ 48:52](https://youtu.be/ZuQ_vfGqXoU?t=2932)
   - 【口頭】這也可以從 Weierstrass 定理得到（講義定理 13-8），因為要講 Stone，這個工作就不講了。 [▶ 49:22](https://youtu.be/ZuQ_vfGqXoU?t=2962)
   - 【講義補充】若改成 $[0,2\pi]$，三角多項式就「老花」了：分不出 $0$ 和 $2\pi$（在 $T$ 上是同一點）。

---

## 7. Stone–Weierstrass 定理

[▶ 49:55](https://youtu.be/ZuQ_vfGqXoU?t=2995)

**定理 13-9** [▶ 50:32](https://youtu.be/ZuQ_vfGqXoU?t=3032)：$X$ compact，$\mathcal A\subset C(X)$ 為 algebra，且 separate points ⇒ $\mathcal A$ 在 $C(X)$ 中 **dense**：$\forall f\in C(X)$、$\varepsilon>0$，$\exists g\in\mathcal A$，
$$
|f(x)-g(x)|<\varepsilon\qquad\forall x\in X .
$$
[▶ 51:07](https://youtu.be/ZuQ_vfGqXoU?t=3067)

---

## 8. 【口頭】巧與拙：Bernstein、Bernoulli 兄弟

[▶ 51:39](https://youtu.be/ZuQ_vfGqXoU?t=3099)

【口頭】Bernstein 用機率的觀點看出應該用 **Bernstein polynomial** 逼近（網路上一查就有），$B_n\rightrightarrows f$。很漂亮但太巧；巧有巧的妙處，也有巧的缺陷。用核函數看是很自然的觀點（加權平均）。以前高等微積分沒有助教演習課、一週五堂時老師會講它，現在只有四堂就不講。 [▶ 53:17](https://youtu.be/ZuQ_vfGqXoU?t=3197)

【講義補充】$B_n(x)=\sum_{k=0}^n\binom nkf\!\left(\frac kn\right)x^k(1-x)^{n-k}$；背後是不均勻銅板（正面機率 $x$）丟 $n$ 次的期望值與大數法則。講義說它「慧眼獨具，不過太過巧妙，而且只限單變數函數」，捨而不取。

【口頭】[▶ 54:38](https://youtu.be/ZuQ_vfGqXoU?t=3278) 最速下降曲線：鉛直平面上兩點，沿哪條曲線滑下最省時？答案是擺線。Bernoulli 兄弟都花了很多時間：弟弟（數學是哥哥教的，相差十幾歲）遊歷學術中心後帶回這個問題，用光學反射原理巧妙解決；哥哥列出方程式去解，看起來比較笨，卻開拓了整個**變分學**。所以巧未必好、拙未必不好，要看背後的思維影響多深遠。 [▶ 56:48](https://youtu.be/ZuQ_vfGqXoU?t=3408)

> ⚠️ 待確認：哪一位 Bernoulli 用光學方法、哪一位用方程式，逐字稿只說「弟弟」「哥哥」，這裡照錄，不另外查證。

---

## 9. 證明步驟 1–3

[▶ 58:21](https://youtu.be/ZuQ_vfGqXoU?t=3501)

**步驟 0：不妨設 $\mathcal A$ 是閉的** [▶ 59:00](https://youtu.be/ZuQ_vfGqXoU?t=3540)：要證 $\overline{\mathcal A}=C(X)$。$\overline{\mathcal A}$ 也是 algebra（講義 Lemma 13-1），也 separate points，所以以下設 $\mathcal A$ closed，證 $\mathcal A=C(X)$。 [▶ 1:00:55](https://youtu.be/ZuQ_vfGqXoU?t=3655)

**步驟 1：$f\in\mathcal A$ ⇒ $|f|\in\mathcal A$** [▶ 1:01:26](https://youtu.be/ZuQ_vfGqXoU?t=3686)：

1. 先設 $|f|\le1$。$|t|$ 在 $[-1,1]$ 上連續，由 Weierstrass 定理，存在多項式 $P$ 使 $\big||t|-P(t)\big|<\varepsilon$（講義 Lemma 13-2）。 [▶ 1:02:20](https://youtu.be/ZuQ_vfGqXoU?t=3740)
2. $P(f)$ 只是 $f$ 的加、乘、乘常數 ⇒ $P(f)\in\mathcal A$；$\big||f(x)|-P(f(x))\big|<\varepsilon$ $\forall x$ ⇒ $|f|\in\overline{\mathcal A}=\mathcal A$。 [▶ 1:02:53](https://youtu.be/ZuQ_vfGqXoU?t=3773)
3. 一般 $f$：取 $\alpha>0$ 使 $|\alpha f|\le1$，$|\alpha f|\in\mathcal A$ ⇒ $|f|\in\mathcal A$。 [▶ 1:05:02](https://youtu.be/ZuQ_vfGqXoU?t=3902)

【口頭】[▶ 1:05:32](https://youtu.be/ZuQ_vfGqXoU?t=3932) Stone 連 Weierstrass 定理都不用，自己造一個多項式逼近 $|t|$（表示論文獨立完整）。其實不必，Weierstrass 已經證明在前，「請這位老先生出來幫幫忙，他也很高興」。

**步驟 2：$f,g\in\mathcal A$ ⇒ $\max(f,g)$、$\min(f,g)\in\mathcal A$** [▶ 1:06:34](https://youtu.be/ZuQ_vfGqXoU?t=3994)：
$$
\max(f,g)=\frac{f+g+|f-g|}2,\qquad\min(f,g)=\frac{f+g-|f-g|}2 .
$$
由步驟 1 都在 $\mathcal A$ 裡。

**步驟 3：兩點插值** [▶ 1:08:14](https://youtu.be/ZuQ_vfGqXoU?t=4094)：$f\in C(X)$，$x\ne y$ ⇒ 存在 $f_{xy}\in\mathcal A$ 使 $f_{xy}(x)=f(x)$、$f_{xy}(y)=f(y)$。（任給連續函數、任給兩點，都能在 $\mathcal A$ 裡找到一個在這兩點和 $f$ 相同的函數——因為 separate points，函數夠多。） [▶ 1:10:24](https://youtu.be/ZuQ_vfGqXoU?t=4224)

1. 常數函數 $g(z)\equiv f(x)$（$1\in\mathcal A$）。 [▶ 1:11:04](https://youtu.be/ZuQ_vfGqXoU?t=4264)
2. separate points：存在 $h\in\mathcal A$，$h(x)\ne h(y)$；不妨設 $h(x)=0$（否則用 $h-h(x)$）。 [▶ 1:12:06](https://youtu.be/ZuQ_vfGqXoU?t=4326)
3. 令 $f_{xy}=g+\lambda h$。$f_{xy}(x)=f(x)$；要 $f_{xy}(y)=f(x)+\lambda h(y)=f(y)$，取 [▶ 1:15:59](https://youtu.be/ZuQ_vfGqXoU?t=4559)
$$
\lambda=\frac{f(y)-f(x)}{h(y)} .
$$

---

## 10. 證明步驟 4：天羅地網

[▶ 1:16:39](https://youtu.be/ZuQ_vfGqXoU?t=4599)

【口頭】[▶ 1:17:56](https://youtu.be/ZuQ_vfGqXoU?t=4676) Stone 的證法真的很聰明、神來之筆；常接觸這樣的數學，境界就不一樣。有人問 Abel 為什麼這麼了得，他說 *"By following the masters, not their pupils"*——要讀大師寫的文章、親近大師，像孔子說「無友不如己者」。老師勸同學將來留學要去學術重鎮，那裡人來人往，大師會講他的研究，久了思維自然改變。 [▶ 1:19:29](https://youtu.be/ZuQ_vfGqXoU?t=4769)

**先壓下來（天羅）** [▶ 1:22:10](https://youtu.be/ZuQ_vfGqXoU?t=4930)：固定 $x$。

1. 對每個 $y$，步驟 3 給 $f_{xy}\in\mathcal A$，$f_{xy}(x)=f(x)$、$f_{xy}(y)=f(y)$。 [▶ 1:22:41](https://youtu.be/ZuQ_vfGqXoU?t=4961)
2. $f_{xy}-f$ 連續，在 $y$ 點為 $0<\varepsilon$ ⇒ 存在鄰域 $B_{\delta_y}(y)$，使 $f_{xy}(z)<f(z)+\varepsilon$ $\forall z\in B_{\delta_y}(y)$。 [▶ 1:27:25](https://youtu.be/ZuQ_vfGqXoU?t=5245)
3. $\{B_{\delta_y}(y)\}_{y\in X}$ 是 $X$ 的 open covering，$X$ compact ⇒ 有 finite subcover $y_1,\dots,y_n$。 [▶ 1:25:13](https://youtu.be/ZuQ_vfGqXoU?t=5113)
4. 取 $f_x=\min(f_{xy_1},\dots,f_{xy_n})\in\mathcal A$（步驟 2）： [▶ 1:28:33](https://youtu.be/ZuQ_vfGqXoU?t=5313)
$$
f_x(x)=f(x),\qquad f_x(z)<f(z)+\varepsilon\quad\forall z\in X .
$$

> ⚠️ 逐字稿缺字：[▶ 1:27:25](https://youtu.be/ZuQ_vfGqXoU?t=5245) 老師把原先「$f_{xy}(z)<f(y)+\varepsilon$」改成看 $f_{xy}-f$ 這個連續函數，右邊變成 $f(z)+\varepsilon$；[▶ 1:28:33](https://youtu.be/ZuQ_vfGqXoU?t=5313) 先說取 max，更正為取 **min**。

**再抬上去（地網）** [▶ 1:31:51](https://youtu.be/ZuQ_vfGqXoU?t=5511)：現在讓 $x$ 跑。

1. $f_x-f$ 連續，在 $x$ 點為 $0>-\varepsilon$ ⇒ 存在 $B_{\delta_x}(x)$，使 $f_x(z)>f(z)-\varepsilon$ $\forall z\in B_{\delta_x}(x)$。 [▶ 1:33:21](https://youtu.be/ZuQ_vfGqXoU?t=5601)
2. compact ⇒ finite subcover $x_1,\dots,x_m$。 [▶ 1:34:53](https://youtu.be/ZuQ_vfGqXoU?t=5693)
3. 取 $g=\max(f_{x_1},\dots,f_{x_m})\in\mathcal A$：每個 $f_{x_i}<f+\varepsilon$ ⇒ $g<f+\varepsilon$；每個 $z$ 落在某個 $B_{\delta_{x_i}}$ ⇒ $g(z)\ge f_{x_i}(z)>f(z)-\varepsilon$。 [▶ 1:37:03](https://youtu.be/ZuQ_vfGqXoU?t=5823)
4. 所以 $|g-f|<\varepsilon$；$\mathcal A$ 閉 ⇒ $f\in\mathcal A$。

**圖像** [▶ 1:39:15](https://youtu.be/ZuQ_vfGqXoU?t=5955)：$f\pm\varepsilon$ 兩條線。固定 $x$，每個 $y$ 有一個紅色函數 $f_{xy}$ 在 $y$ 附近低於上面的「天羅」$f+\varepsilon$；這些鄰域蓋住 $X$，取有限個再取 min，整個壓下來。然後再從下面用 max 抬上去，超過 $f-\varepsilon$。 [▶ 1:41:03](https://youtu.be/ZuQ_vfGqXoU?t=6063)

---

## 11. 一頁速查表

- **Weierstrass 13-7**：$f\in C[a,b]$ ⇒ 多項式均勻逼近。
- **核** $K_n=\frac{(1-x^2)^n}{2\alpha_n}$：關鍵估計 $\alpha_n\ge\frac1{n+1}$、$\beta_n\le(1-\delta^2)^n$ ⇒ $\frac{\beta_n}{\alpha_n}\le(n+1)(1-\delta^2)^n\to0$；$K_n*f$ 是 $2n$ 次多項式。
- **Algebra**：含 1、對純量乘、加、乘封閉；**separate points**：$x\ne y$ ⇒ $\exists f$，$f(x)\ne f(y)$。
- **Stone–Weierstrass 13-9**：$X$ compact、$\mathcal A$ algebra 且 separate ⇒ $\overline{\mathcal A}=C(X)$。
- **證明四步**：(1) $|f|\in\mathcal A$（多項式逼近 $|t|$）；(2) $\max,\min=\frac{f+g\pm|f-g|}2$；(3) 兩點插值 $f_{xy}=f(x)+\lambda h$；(4) compact：對 $y$ 取 min 壓下、對 $x$ 取 max 抬上。
- **例**：偶次多項式在 $[0,1]$ dense、在 $[-1,1]$ 不 dense；$T$ 上三角多項式 dense。

---

## 12. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| Stone–Weierstrass 的應用、三角多項式逼近 | 第 57 集 |
| 積分號下微分、Fubini 的應用 | 第 58 集起 |

---

## 附：本集一句話總結

> **把拋物線 $1-x^2$ 取 $n$ 次方再正規化，就是一個核函數；和 $f$ 做加權平均得到的正是多項式，於是證出 Weierstrass 逼近定理。Stone 把「多項式」抽象成「能辨識相異點的 algebra」，用 $|f|$、max/min、兩點插值，再靠 compact 性先壓下、再抬上，證明它在 $C(X)$ 中稠密。**

---

## ⚠️ 待確認清單

1. [▶ 29:30](https://youtu.be/ZuQ_vfGqXoU?t=1770) 學生問「積分範圍隨 $x$ 變、為何仍是多項式」的回答細節（支撐限制是推論）。
2. [▶ 55:45](https://youtu.be/ZuQ_vfGqXoU?t=3345) Bernoulli 兄弟誰用哪種方法，照錄口述。
3. 上課日期：逐字稿和講義都沒寫。

---

*筆記依據陳金次教授「高等微積分」單元 56 錄影逐字稿（whisper large-v3-turbo，1:41:33）與講義 `54_講義_函數列(1).pdf` 整理。*
