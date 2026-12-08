---
course: 高等微積分（臺大數學系，101 學年度）
episode: 25
lecture: 單元 25
date: 待補
video: https://youtu.be/fnzTP2UfrBA
notes: 講義 `24_講義_連續函數諸性質(1).pdf`（第七章）§7.5 例 1（方塊挖開球為 perfect）、同胚寫像；§7.3 定理 7.3.2（凸集上梯度有界 ⇒ 均勻連續）、Remark 幅角例、例 $\sqrt{x^2+y}$ pp. 3–9
---

# 第 25 集 · 單元 25：$\mathbb R^n$ 中的均勻連續 [▶ 影片](https://youtu.be/fnzTP2UfrBA)

← 上一集：[24](24-properties-of-continuous-functions.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[26](26-contraction-mapping-theorem.md) →

> **課程**：高等微積分（Advanced Calculus），臺大數學系，NTU OCW 101 學年度 — 第 25 集
> **講者**：陳金次教授
> **來源**：YouTube 錄影逐字稿（1:41:40，whisper large-v3-turbo）＋ 講義 `24_講義_連續函數諸性質(1).pdf` pp. 3–9
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【Q&A】` 學生提問與回答
> - `【講義補充】` 講義有、課堂沒講
> - `⚠️ 逐字稿缺字` 字幕聽錯；寫出原字幕和修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：「homeomorphism（同胚寫像）」聽成「HOMEOMOISO／銅碑寫項／銅碑血像」，「perfect」聽成「特位」，「uniformly continuous」聽成「Union of Continuous／英立分比」，「gradient」聽成「grading／鬼一點」，「convex」聽成「combex／compact」（[▶ 1:28:30](https://youtu.be/fnzTP2UfrBA?t=5310) 「not compact」應為「not convex」），「mean value theorem（均值定理）」聽成「君子定理／mean varic theorem」，「chain rule（連鎖律）」聽成「嵌入」，「Cauchy–Schwarz 不等式」聽成「徐瓦斯／虛化式不等式」，「等高線」聽成「很高興」，「θ」聽成「C他／系塔／細塔」，「拋物線」聽成「POWER線／power線」，「初微」聽成「粗微／諸位」，「Δθ」聽成「データ系塔」，「feel」聽成「Few」。以下一律用正確的字。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 補上次：方塊挖開球剩下的是 perfect](#1-補上次方塊挖開球剩下的是-perfect)
- [2. 同胚寫像、發酵的麵包](#2-同胚寫像發酵的麵包)
- [3. 更正：Cauchy 不收斂的例子](#3-更正cauchy-不收斂的例子)
- [4. 定理 7.3.2：凸集上梯度有界 ⇒ 均勻連續](#4-定理-732凸集上梯度有界--均勻連續)
- [5. 多變數均值定理](#5-多變數均值定理)
- [6. 例：$\frac1{1+x^2+y^2}$ 與梯度的兩個性質](#6-例frac11x2y2-與梯度的兩個性質)
- [7. 凸集不可省：幅角 $\theta$](#7-凸集不可省幅角-theta)
- [8. 例：$\sqrt{x^2+y}$](#8-例sqrtx2y)
- [9. 一頁速查表](#9-一頁速查表)
- [10. 與後續集數的連結](#10-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 講義 |
|---|---|---|
| 方塊挖開球為 perfect | [▶ 00:00](https://youtu.be/fnzTP2UfrBA?t=0) | §7.5 例 1 |
| 同胚、麵包 | [▶ 07:29](https://youtu.be/fnzTP2UfrBA?t=449) | §7.5 |
| 更正 Cauchy 例 | [▶ 18:08](https://youtu.be/fnzTP2UfrBA?t=1088) | §6.5 |
| 梯度有界 ⇒ 均勻連續 | [▶ 23:00](https://youtu.be/fnzTP2UfrBA?t=1380) | 定理 7.3.2 |
| 多變數均值定理 | [▶ 29:14](https://youtu.be/fnzTP2UfrBA?t=1754) | — |
| 例 $\frac1{1+r^2}$、梯度性質 | [▶ 45:03](https://youtu.be/fnzTP2UfrBA?t=2703) | — |
| 幅角 $\theta$ | [▶ 1:02:25](https://youtu.be/fnzTP2UfrBA?t=3745) | Remark |
| 例 $\sqrt{x^2+y}$ | [▶ 1:18:07](https://youtu.be/fnzTP2UfrBA?t=4687) | 例 |

---

## 1. 補上次：方塊挖開球剩下的是 perfect

[▶ 00:00](https://youtu.be/fnzTP2UfrBA?t=0)

【口頭】上次時間很緊迫，這裡再停一下。

**例 1**：$A$ 為 $\mathbb R^n$（$n\ge2$）中的方塊，挖走互不相交的開球 $B_1,B_2,\dots$，剩下 $E=A-\bigcup B_i$ 為 perfect。 [▶ 02:00](https://youtu.be/fnzTP2UfrBA?t=120)

**證明（$n=2$ 畫圖）**：

1. $\bigcup B_i$ open ⇒ $E$ closed。 [▶ 02:00](https://youtu.be/fnzTP2UfrBA?t=120)
2. 任取 $x\in E$。把方塊四等分，$x$ 落在其中一塊 $Q_1$。$Q_1$ 挖走互斥開球後扣掉 $x$ 不是空的，取 $x_1\in Q_1\cap E-\{x\}$。 [▶ 03:06](https://youtu.be/fnzTP2UfrBA?t=186)
3. 再把 $Q_1$ 四等分，$x$ 所在那塊為 $Q_2$，取 $x_2\in Q_2\cap E-\{x,x_1\}$。 [▶ 05:12](https://youtu.be/fnzTP2UfrBA?t=312)
4. 依此類推以致無窮，得相異點列 $x_n\to x$，所以 $x$ 是 $E$ 的 limit point。$n$ 維情形類推。 $\square$ [▶ 06:27](https://youtu.be/fnzTP2UfrBA?t=387)

> 以下**不是逐字稿內容**：第 2 步「$Q_k\cap E$ 含無窮多點」用到 $n\ge2$：互斥開球無法把一個小方塊（扣掉一點）蓋滿。講義 Remark：$n=1$ 不成立，例如 $[0,1]$ 挖走 $(0,\frac12)$、$(\frac12,1)$ 剩 $\{0,\frac12,1\}$；挖走的區間沒有共同端點才行。

---

## 2. 同胚寫像、發酵的麵包

[▶ 07:29](https://youtu.be/fnzTP2UfrBA?t=449)

**同胚寫像（homeomorphism）**：$f:A\to B$ 一對一、onto、連續，且 $f^{-1}$ 連續。$f^{-1}$ 連續 ⇔ $f$ 把 open set 映到 open set：$U$ open ⇒ $f(U)=(f^{-1})^{-1}(U)$ open。 [▶ 08:05](https://youtu.be/fnzTP2UfrBA?t=485)

【口頭】[▶ 10:23](https://youtu.be/fnzTP2UfrBA?t=623) 上次少寫了 homeomorphism：光是連續不夠，常數函數把所有點映到一個點也是連續，但那不是 perfect。正確敘述：$A$ bounded perfect，$f$ 同胚 ⇒ $f(A)$ perfect（定理 7.4.4）。

**例** [▶ 12:41](https://youtu.be/fnzTP2UfrBA?t=761)：$E=A-\bigcup B_n$（方塊挖走可數個互斥開球）是 perfect，$f$ 同胚 ⇒ $f(E)$ perfect。

【口頭】[▶ 15:01](https://youtu.be/fnzTP2UfrBA?t=901) 簡單講就是麵包師傅做麵包：一團麵粉發酵膨脹，裡面產生大大小小一大堆氣泡，就像方塊裡挖掉很多洞——是一個 perfect set。到福利社買一個麵包，一口咬進去，裡面其實有很多空氣。

---

## 3. 更正：Cauchy 不收斂的例子

[▶ 18:08](https://youtu.be/fnzTP2UfrBA?t=1088)

【口頭】上次 metric space 中「Cauchy sequence 不一定收斂」的例子寫錯了：$f$ 為遞增有界函數，距離應是
$$
d(x,y)=|f(x)-f(y)|,
$$
「上次寫 $f^{-1}$，真的糊塗。」 [▶ 18:42](https://youtu.be/fnzTP2UfrBA?t=1122)

【Q&A】[▶ 19:51](https://youtu.be/fnzTP2UfrBA?t=1191)–[▶ 22:30](https://youtu.be/fnzTP2UfrBA?t=1350) 有同學問上一集同胚的例子（$f:[0,\infty)\to[0,1)$）：值域 $[0,1)$ 到底算不算 perfect？老師：看在它的 range 本身（遺傳的 metric space）裡是對的。

> ⚠️ 待確認：[▶ 19:51](https://youtu.be/fnzTP2UfrBA?t=1191)–[▶ 22:30](https://youtu.be/fnzTP2UfrBA?t=1350) 這段問答逐字稿大量亂碼（「它是close-in open是不拍」「relative close」），只能大致判斷是在談 relative closed；確切內容待補。

---

## 4. 定理 7.3.2：凸集上梯度有界 ⇒ 均勻連續

[▶ 23:00](https://youtu.be/fnzTP2UfrBA?t=1380)

複習：$A$ compact、$f$ 在 $A$ 上連續 ⇒ $f$ 均勻連續。

**一維版** [▶ 26:23](https://youtu.be/fnzTP2UfrBA?t=1583)：$f\in C^1(I)$，$I$ 是區間（有限或無限），$|f'(x)|\le M$，$\forall x\in I$ ⇒ $f$ 在 $I$ 上均勻連續。

證明 [▶ 26:56](https://youtu.be/fnzTP2UfrBA?t=1616)：均值定理 $f(x)-f(y)=f'(z)(x-y)$，$z$ 介於 $x,y$ 之間 ⇒ $|f(x)-f(y)|\le M|x-y|$。給定 $\varepsilon$，取 $\delta=\frac\varepsilon M$，$|x-y|<\delta$ ⇒ $|f(x)-f(y)|<\varepsilon$；$\delta$ 跟 $x,y$ 無關。

**定理 7.3.2**：$A\subset\mathbb R^n$ 為**凸集**，$f\in C^1$（$\nabla f$ 的 $n$ 個分量都連續），$|\nabla f(\mathbf x)|\le M$，$\forall\mathbf x\in A$ ⇒ $f$ 在 $A$ 上均勻連續。 [▶ 24:17](https://youtu.be/fnzTP2UfrBA?t=1457)

**凸集（convex）** [▶ 29:14](https://youtu.be/fnzTP2UfrBA?t=1754)：$A$ 中任兩點的連線都在 $A$ 裡。

**證明** [▶ 41:30](https://youtu.be/fnzTP2UfrBA?t=2490)：

1. 多變數均值定理：$f(\mathbf y)-f(\mathbf x)=\nabla f(\mathbf z)\cdot(\mathbf y-\mathbf x)$，$\mathbf z$ 在 $\mathbf x,\mathbf y$ 連線上。
2. $A$ convex ⇒ 連線 $\subset A$ ⇒ $\mathbf z\in A$ ⇒ $|\nabla f(\mathbf z)|\le M$。 [▶ 42:05](https://youtu.be/fnzTP2UfrBA?t=2525)
3. Cauchy 不等式 ⇒ $|f(\mathbf y)-f(\mathbf x)|\le M|\mathbf y-\mathbf x|$。 [▶ 42:35](https://youtu.be/fnzTP2UfrBA?t=2555)
4. 取 $\delta=\frac\varepsilon M$：$|\mathbf y-\mathbf x|<\delta$ ⇒ $|f(\mathbf y)-f(\mathbf x)|<M\delta=\varepsilon$。 $\square$ [▶ 43:50](https://youtu.be/fnzTP2UfrBA?t=2630)

---

## 5. 多變數均值定理

[▶ 29:49](https://youtu.be/fnzTP2UfrBA?t=1789)

$$
f(\mathbf y)-f(\mathbf x)=\nabla f(\mathbf z)\cdot(\mathbf y-\mathbf x),\qquad\mathbf z\text{ 在 }\mathbf x,\mathbf y\text{ 的連線上}.
$$

【口頭】[▶ 30:21](https://youtu.be/fnzTP2UfrBA?t=1821) 初微裡學過，「還給老師了？」它就是均值定理，一模一樣，只不過寫成高維。

**證明**：

1. 連線參數化 [▶ 30:54](https://youtu.be/fnzTP2UfrBA?t=1854)：$L(t)=\mathbf x+t(\mathbf y-\mathbf x)$，$L(0)=\mathbf x$，$L(1)=\mathbf y$；$0\le t\le1$ 是中間那一段。
2. 令 [▶ 33:04](https://youtu.be/fnzTP2UfrBA?t=1984)
$$
\varphi(t)=f(\mathbf x+t(\mathbf y-\mathbf x))=f(x_1+t(y_1-x_1),\dots,x_n+t(y_n-x_n)),
$$
   變成單變數函數。$f(\mathbf y)-f(\mathbf x)=\varphi(1)-\varphi(0)=\varphi'(t_0)\cdot(1-0)$，$0<t_0<1$（一維均值定理）。 [▶ 34:09](https://youtu.be/fnzTP2UfrBA?t=2049)
3. **連鎖律**（chain rule）複習 [▶ 35:10](https://youtu.be/fnzTP2UfrBA?t=2110)：
   - 1 維：$\varphi(t)=f(g(t))$ ⇒ $\varphi'(t)=f'(g(t))g'(t)$；
   - 2 維：$\varphi(t)=f(x(t),y(t))$ ⇒ $\varphi'(t)=f_x\,x'(t)+f_y\,y'(t)$； [▶ 36:11](https://youtu.be/fnzTP2UfrBA?t=2171)
   - $n$ 維：$\varphi(t)=f(x_1(t),\dots,x_n(t))$ ⇒ $\varphi'(t)=\sum_{i=1}^nD_if\cdot x_i'(t)$。 [▶ 37:24](https://youtu.be/fnzTP2UfrBA?t=2244)
4. 這裡 $x_i'(t)=y_i-x_i$，所以 [▶ 38:27](https://youtu.be/fnzTP2UfrBA?t=2307)
$$
\varphi'(t_0)=\sum_iD_if(\mathbf x+t_0(\mathbf y-\mathbf x))(y_i-x_i)=\nabla f(\mathbf z)\cdot(\mathbf y-\mathbf x),\quad\mathbf z=\mathbf x+t_0(\mathbf y-\mathbf x).
$$
   $0<t_0<1$ ⇒ $\mathbf z$ 在連線中間某一點，到底在哪裡不知道。 $\square$ [▶ 40:15](https://youtu.be/fnzTP2UfrBA?t=2415)

---

## 6. 例：$\frac1{1+x^2+y^2}$ 與梯度的兩個性質

[▶ 45:03](https://youtu.be/fnzTP2UfrBA?t=2703)

**例**：$f(x,y)=\dfrac1{1+x^2+y^2}=\dfrac1{1+r^2}$ 在 $\mathbb R^2$ 上均勻連續？

> ⚠️ 逐字稿缺字：[▶ 45:03](https://youtu.be/fnzTP2UfrBA?t=2703) 「e加上x平方加上y平方分子1」→「1 加上 $x^2+y^2$ 分之 1」（「一」聽成「e」），依後文 $f=\frac1{1+r^2}$ 修正。

【口頭】當然可以老老實實算 $f_x,f_y$ 平方相加。但等高線是圓（$r=$ 常數），梯度一定跟等高線垂直，所以只要算 $r$ 方向的導數就好。 [▶ 46:06](https://youtu.be/fnzTP2UfrBA?t=2766)

**梯度的兩個性質** [▶ 46:39](https://youtu.be/fnzTP2UfrBA?t=2799)：

1. **梯度方向是方向導數最大的方向**（登山最陡峭的方向）。
2. **梯度垂直等高線**（在山上沿等高線走如履平地，變化為 0）。一個最陡、一個變化為 0，這兩個方向一定垂直。 [▶ 48:43](https://youtu.be/fnzTP2UfrBA?t=2923)

**性質 1 的證明** [▶ 49:52](https://youtu.be/fnzTP2UfrBA?t=2992)：$\mathbf u$ 為單位向量，沿 $\mathbf u$ 的方向導數
$$
D_{\mathbf u}f(x,y)=\nabla f\cdot\mathbf u=f_xu_1+f_yu_2 .
$$
（要單位向量，否則放大幾倍量就變了。）Cauchy–Schwarz 不等式 ⇒ $|D_{\mathbf u}f|\le|\nabla f||\mathbf u|=|\nabla f|$。等號成立 ⇔ $\mathbf u$ 和 $\nabla f$ 平行，即 $\mathbf u=\pm\frac{\nabla f}{|\nabla f|}$。所以沿任何方向的方向導數都不超過 $|\nabla f|$，而沿梯度方向達到。 [▶ 52:27](https://youtu.be/fnzTP2UfrBA?t=3147)

【口頭】[▶ 55:41](https://youtu.be/fnzTP2UfrBA?t=3341) 性質 2 以後講多變數微積分時會再講。

**解** [▶ 56:45](https://youtu.be/fnzTP2UfrBA?t=3405)：$\nabla f$ 沿 $r$ 方向，
$$
|\nabla f|=\left|\frac{df}{dr}\right|=\frac{2r}{(1+r^2)^2}\le\frac{2r}{1+r^2}\le1\quad(2r\le1+r^2).
$$
所以 $|\nabla f|$ bounded，$\mathbb R^2$ convex ⇒ $f$ 在 $\mathbb R^2$ 上均勻連續。 [▶ 58:57](https://youtu.be/fnzTP2UfrBA?t=3537)

> 以下**不是逐字稿內容**：老師說「小於等於 2」[▶ 58:26](https://youtu.be/fnzTP2UfrBA?t=3506)；上式用 $2r\le1+r^2$ 得到 $\le1$；精確最大值在 $r=\frac1{\sqrt3}$，為 $\frac{3\sqrt3}8$。只要有界即可。

【口頭】[▶ 1:00:52](https://youtu.be/fnzTP2UfrBA?t=3652) 覺得用等高線不舒服，就規規矩矩對 $x$、$y$ 偏導再平方相加，結果一樣。讀數學要培養 feel：有感覺，處理數學問題就像打拳一樣有勁道、有神韻；做數學有神韻就是數學大家了，任何學問都這樣，「在那個領域裡面就可以成一家之言」。

---

## 7. 凸集不可省：幅角 $\theta$

[▶ 1:02:25](https://youtu.be/fnzTP2UfrBA?t=3745)

$\theta(x,y)$ 為幅角：從 $x$ 軸 0 度轉到 90、180、360 度，回到原處時兩點很近，函數值卻差很大——不均勻連續。$\theta$ 在一條射線上沒辦法定義，要剪掉：

$$
D=\mathbb R^2-(-\infty,0],\qquad-\pi<\theta<\pi .
$$
[▶ 1:04:15](https://youtu.be/fnzTP2UfrBA?t=3855)

**$|\nabla\theta|$（直覺）** [▶ 1:05:42](https://youtu.be/fnzTP2UfrBA?t=3942)：射線 $\theta=$ 常數是等高線，梯度垂直它，沿圓周方向。沿圓周走弧長 $r\Delta\theta$，$\theta$ 變 $\Delta\theta$：
$$
|\nabla\theta|=\frac{\Delta\theta}{r\Delta\theta}=\frac1r .
$$

**$|\nabla\theta|$（代數）** [▶ 1:10:48](https://youtu.be/fnzTP2UfrBA?t=4248)：$\theta=\arctan\frac yx+C$，
$$
\theta_x=\frac1{1+(y/x)^2}\cdot\left(-\frac y{x^2}\right)=\frac{-y}{x^2+y^2},\qquad\theta_y=\frac x{x^2+y^2},
$$
$|\nabla\theta|^2=\frac{x^2+y^2}{(x^2+y^2)^2}=\frac1{r^2}$，$|\nabla\theta|=\frac1r$。

【口頭】[▶ 1:09:34](https://youtu.be/fnzTP2UfrBA?t=4174) 直覺是比較好的，表示你對事情了解得比較透徹；沒有 feel 就規規矩矩導一導，也沒關係，不用煩惱。

**反例** [▶ 1:12:24](https://youtu.be/fnzTP2UfrBA?t=4344)：$B=\{1\le r\le2\}$ 扣掉負 $x$ 軸（圓環剪一刀）。$|\nabla\theta|=\frac1r\le1$ 有界，但 $B$ 不 convex。取
$$
P=\left(-\tfrac32,\ \tfrac\delta4\right),\qquad Q=\left(-\tfrac32,\ -\tfrac\delta4\right),
$$
$|P-Q|=\frac\delta2<\delta$，但 $\theta(P)\to\pi$、$\theta(Q)\to-\pi$，$|\theta(P)-\theta(Q)|\to2\pi$。取 $\varepsilon<1$，對任意 $\delta$ 都找得到這樣的 $P,Q$ ⇒ $\theta$ 在 $B$ 上**非**均勻連續。 [▶ 1:15:21](https://youtu.be/fnzTP2UfrBA?t=4521)

【口頭】[▶ 1:17:28](https://youtu.be/fnzTP2UfrBA?t=4648) 這裡講得不是很嚴謹（$\delta$ 不要大到跑出去），反正兩點距離可以任意小，函數值差接近 $2\pi$。

---

## 8. 例：$\sqrt{x^2+y}$

[▶ 1:18:07](https://youtu.be/fnzTP2UfrBA?t=4687)

$f(x,y)=\sqrt{x^2+y}$。問 (a) 在第一象限 $x\ge0,y\ge0$；(b) 在拋物線外 $S=\{x^2+y\ge0\}$ 上是否均勻連續？

**梯度** [▶ 1:19:56](https://youtu.be/fnzTP2UfrBA?t=4796)：$f_x=\frac{x}{\sqrt{x^2+y}}$，$f_y=\frac1{2\sqrt{x^2+y}}$，
$$
|\nabla f|^2=\frac{x^2+\frac14}{x^2+y}.
$$

【Q&A】[▶ 1:21:30](https://youtu.be/fnzTP2UfrBA?t=4890) 老師一開始把分子寫成 4，學生指正是 $\frac14$；老師：「好，四分之一，謝謝。」

**(a) 是均勻連續** [▶ 1:21:30](https://youtu.be/fnzTP2UfrBA?t=4890)：靠近原點時分母 $\to0$、分子 $\to\frac14$，梯度 $\to\infty$。分開看：

1. $y\ge\frac14$ ⇒ $|\nabla f|^2\le1$。 [▶ 1:22:34](https://youtu.be/fnzTP2UfrBA?t=4954)
2. $x\ge1$ ⇒ $|\nabla f|^2\le\frac{x^2+\frac14}{x^2}=1+\frac1{4x^2}\le1+\frac14$。 [▶ 1:24:19](https://youtu.be/fnzTP2UfrBA?t=5059)
3. 這兩塊的聯集不是 convex，修一下：過 $(1,\frac14)$ 畫 45° 直線 $x+y=\frac54$，令 $A=\{x+y\ge\frac54,\ x,y\ge0\}$。$A$ convex，$|\nabla f|\le\sqrt{1+\frac14}$ ⇒ $f$ 在 $A$ 上均勻連續：$\exists\delta_1$。 [▶ 1:28:30](https://youtu.be/fnzTP2UfrBA?t=5310)
4. 原點附近梯度無窮大，不管它：令 $B=\{x+y\le\frac54+\sqrt2,\ x,y\ge0\}$（往外退一點、和 $A$ 重疊），$B$ compact，$f$ 連續 ⇒ 均勻連續：$\exists\delta_2$。 [▶ 1:31:36](https://youtu.be/fnzTP2UfrBA?t=5496)
5. 取 $\delta=\min\{\delta_1,\delta_2,1\}$（1 是重疊的寬度）：$|\mathbf x-\mathbf y|<\delta$ ⇒ $\mathbf x,\mathbf y\in A$ 或 $\mathbf x,\mathbf y\in B$ ⇒ $|f(\mathbf x)-f(\mathbf y)|<\varepsilon$。 $\square$ [▶ 1:33:38](https://youtu.be/fnzTP2UfrBA?t=5618)

【口頭】這跟一維 $\sqrt x$ 的情形類似（第 13 集）。 [▶ 1:34:45](https://youtu.be/fnzTP2UfrBA?t=5685)

**(b) 不是均勻連續** [▶ 1:35:15](https://youtu.be/fnzTP2UfrBA?t=5715)：邊界是拋物線 $y=-x^2$；靠近它時 $x^2+y\to0$，梯度 $\to\infty$，函數很陡，大概不會均勻連續。

- 取邊界上的點 $(x_0,y_0)$，$x_0^2+y_0=0$，$f(x_0,y_0)=0$。橫著看 $(x_0+\delta,y_0)$： [▶ 1:39:19](https://youtu.be/fnzTP2UfrBA?t=5959)
$$
f(x_0+\delta,y_0)=\sqrt{(x_0+\delta)^2+y_0}=\sqrt{2x_0\delta+\delta^2}>\sqrt{x_0\delta}.
$$
- 固定 $\delta$，$x_0\to\infty$ 時這個值 $\to\infty$：沿拋物線往下走，小小的位差，函數值的差很大 ⇒ 非均勻連續。 [▶ 1:40:30](https://youtu.be/fnzTP2UfrBA?t=6030)

【講義補充】講義取 $(x_0+\frac\delta2,y_0)$，$|f-f(\mathbf x_0)|=\sqrt{x_0\delta+\frac{\delta^2}4}>\sqrt{x_0\delta}>1$ 當 $x_0>\frac1\delta$，對 $\varepsilon=1$ 不成立。

---

## 9. 一頁速查表

- **方塊挖互斥開球（$n\ge2$）⇒ perfect**：四等分逐層找 $x_k\in Q_k\cap E-\{x,\dots\}$。$n=1$ 要挖的區間無共同端點。
- **同胚**：一對一、onto、$f$、$f^{-1}$ 連續（保開集）。
- **多變數均值定理**：$\varphi(t)=f(\mathbf x+t(\mathbf y-\mathbf x))$，$\varphi'(t)=\nabla f\cdot(\mathbf y-\mathbf x)$ ⇒ $f(\mathbf y)-f(\mathbf x)=\nabla f(\mathbf z)\cdot(\mathbf y-\mathbf x)$。
- **定理 7.3.2**：$A$ convex、$|\nabla f|\le M$ ⇒ $|f(\mathbf y)-f(\mathbf x)|\le M|\mathbf y-\mathbf x|$ ⇒ 均勻連續（$\delta=\frac\varepsilon M$）。
- **梯度**：$D_{\mathbf u}f=\nabla f\cdot\mathbf u\le|\nabla f|$（Cauchy–Schwarz），沿梯度最大；梯度 ⊥ 等高線。
- **凸集不可省**：$\theta$ 在剪開的圓環上 $|\nabla\theta|=\frac1r\le1$，但 $P,Q$ 夾著切口 $|\theta(P)-\theta(Q)|\to2\pi$。
- **$\sqrt{x^2+y}$**：$|\nabla f|^2=\frac{x^2+1/4}{x^2+y}$。第一象限 = 凸集 $A$（梯度有界）∪ compact $B$（重疊寬 1）⇒ 均勻連續；拋物線外 $f(x_0+\delta,y_0)>\sqrt{x_0\delta}\to\infty$ ⇒ 不是。

---

## 10. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| $|f(\mathbf y)-f(\mathbf x)|\le M|\mathbf y-\mathbf x|$（Lipschitz） | 第 26 集 收縮寫像定理 |
| 多變數均值定理、梯度、方向導數 | 多變數微分（下學期） |

---

## 附：本集一句話總結

> **在 $\mathbb R^n$ 中，凸集上梯度有界的函數一定均勻連續（多變數均值定理給 $|f(\mathbf y)-f(\mathbf x)|\le M|\mathbf y-\mathbf x|$）；凸集不能省（剪開圓環上的幅角 $\theta$ 是反例），不凸時可以拆成「凸集＋compact 集」兩塊重疊來處理。**

---

## ⚠️ 待確認清單

1. [▶ 19:51](https://youtu.be/fnzTP2UfrBA?t=1191) 同胚例子值域 $[0,1)$ 是否 perfect 的問答內容。
2. 上課日期：逐字稿和講義都沒寫。

---

*筆記依據陳金次教授「高等微積分」單元 25 錄影逐字稿（whisper large-v3-turbo，1:41:40）與講義 `24_講義_連續函數諸性質(1).pdf` 整理。*
