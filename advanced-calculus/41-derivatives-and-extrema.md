---
course: 高等微積分（臺大數學系，101 學年度）
episode: 41
lecture: 單元 41
date: 待補
video: https://youtu.be/hXDJvRfszso
notes: 講義 `38_講義_再談導數(1).pdf`（第十章）§10.8 Lagrange 剩餘項、B 二變數與 C $n$ 變數 Taylor 展式；§10.9 極值問題 A 單變數（定理 10-11 一階判斷、例 1、定理 10-12 二階判斷、定理 10-13 $n$ 階判斷）、B 二變數（Lemma 10-1、定理 10-14）、三變數判別 pp. 20–30
---

# 第 41 集 · 單元 41：導數與極值 [▶ 影片](https://youtu.be/hXDJvRfszso)

← 上一集：[40](40-differentiable-functions-taylor.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[42](42-extrema-lagrange-multipliers.md) →

> **課程**：高等微積分（Advanced Calculus），臺大數學系，NTU OCW 101 學年度 — 第 41 集
> **講者**：陳金次教授
> **來源**：YouTube 錄影逐字稿（1:34:46，whisper large-v3-turbo）＋ 講義 `38_講義_再談導數(1).pdf` pp. 20–30
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【課堂討論】` 講者問、學生答
> - `【講義補充】` 講義有、課堂沒講
> - `⚠️ 逐字稿缺字` 字幕聽錯；寫出原字幕和修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：「剩餘項」聽成「聖御相／剩餘下」，「Lagrange remainder」聽成「Lagrange's Reminder」，「Taylor 展式」聽成「tile 展示／泰勒展示／胎的整胎／態度展開」，「chain rule」聽成「嵌入」，「作用素」聽成「作用數」，「極小點」聽成「績小點／Z小點」，「極大」聽成「幾大／危機大電」，「非極值」聽成「灰气质／回極子／會幾值」，「$\xi$」聽成「可惜／可C」，「$\theta$」聽成「C打／Cた」，「偏導數」聽成「篇老數／騙導數」，「Hessian」聽成「黑形／黑旋／ヘッション」，「判別式」照用，「行列式」聽成「行業式／慣基式」，「學測／聯考」聽成「年考」，「習題」聽成「吸體／席題／CT」，「首項係數」聽成「首降係數」，「微積分」聽成「維積分／維吉雲／維軍」。以下一律用正確的字。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. Lagrange 剩餘項](#1-lagrange-剩餘項)
- [2. 二變數與 $n$ 變數 Taylor 展式](#2-二變數與-n-變數-taylor-展式)
- [3. 一階判斷（大域判斷）](#3-一階判斷大域判斷)
- [4. 二階判斷（局部判斷）](#4-二階判斷局部判斷)
- [5. $n$ 階判斷](#5-n-階判斷)
- [6. 例：$\frac2\pi x<\sin x<x$](#6-例frac2pi-xsin-xx)
- [7. 二變數極值：Hessian 判別](#7-二變數極值hessian-判別)
- [8. 三變數極值](#8-三變數極值)
- [附：習題討論片段](#附習題討論片段)
- [9. 一頁速查表](#9-一頁速查表)
- [10. 與後續集數的連結](#10-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 講義 |
|---|---|---|
| Lagrange 剩餘項 | [▶ 00:00](https://youtu.be/hXDJvRfszso?t=0) | §10.8 A |
| 二維、$n$ 維 Taylor | [▶ 01:43](https://youtu.be/hXDJvRfszso?t=103) | §10.8 B、C |
| 一階判斷 | [▶ 20:22](https://youtu.be/hXDJvRfszso?t=1222) | 定理 10-11 |
| 二階判斷 | [▶ 30:03](https://youtu.be/hXDJvRfszso?t=1803) | 定理 10-12 |
| $n$ 階判斷 | [▶ 41:00](https://youtu.be/hXDJvRfszso?t=2460) | 定理 10-13 |
| 習題討論 | [▶ 55:42](https://youtu.be/hXDJvRfszso?t=3342) | — |
| $\sin x$ 估計 | [▶ 1:01:58](https://youtu.be/hXDJvRfszso?t=3718) | 例 1 |
| 二變數、三變數 | [▶ 1:06:14](https://youtu.be/hXDJvRfszso?t=3974) | 定理 10-14 |

---

## 1. Lagrange 剩餘項

[▶ 00:00](https://youtu.be/hXDJvRfszso?t=0)

上次一直做下去得到剩餘項
$$
R_n=\frac1{(n-1)!}\int_a^b(b-x)^{n-1}f^{(n)}(x)\,dx .
$$
$g(x)=(b-x)^{n-1}\ge0$，用加權平均值定理： [▶ 00:32](https://youtu.be/hXDJvRfszso?t=32)
$$
R_n=\frac{f^{(n)}(c)}{(n-1)!}\int_a^b(b-x)^{n-1}dx=\frac{f^{(n)}(c)}{n!}(b-a)^n .
$$
這種形式叫 **Lagrange remainder**。 [▶ 01:43](https://youtu.be/hXDJvRfszso?t=103)

---

## 2. 二變數與 $n$ 變數 Taylor 展式

[▶ 01:43](https://youtu.be/hXDJvRfszso?t=103)

【口頭】[▶ 02:22](https://youtu.be/hXDJvRfszso?t=142) 用 $(x,y)$ 這一點的函數值和各階偏導數，描述附近 $(x+h,y+k)$ 的行為——對一點了解夠多，附近的點就可以被描述出來。

**化成一維** [▶ 03:57](https://youtu.be/hXDJvRfszso?t=237)：連線 $L:(x,y)+t(h,k)$，令 $\varphi(t)=f(x+th,y+tk)$，則
$$
f(x+h,y+k)-f(x,y)=\varphi(1)-\varphi(0)=\varphi'(0)+\frac{\varphi''(0)}{2!}+\cdots+\frac{\varphi^{(n-1)}(0)}{(n-1)!}+\frac{\varphi^{(n)}(\theta)}{n!}.
$$
（一維 Taylor，$b-a=1$。）再用 chain rule 算 $\varphi$ 的各階導數。 [▶ 05:37](https://youtu.be/hXDJvRfszso?t=337)

**$\varphi$ 的導數** [▶ 07:14](https://youtu.be/hXDJvRfszso?t=434)：

- $\varphi'(t)=hf_x+kf_y$（在 $(x+th,y+tk)$ 取值）⇒ $\varphi'(0)=\left(h\frac\partial{\partial x}+k\frac\partial{\partial y}\right)f\Big|_{(x,y)}=Df(x,y)$，$D=h\frac\partial{\partial x}+k\frac\partial{\partial y}$ 是一個作用素（operator）。 [▶ 08:19](https://youtu.be/hXDJvRfszso?t=499)
- $\varphi''(t)=f_{xx}h^2+2f_{xy}hk+f_{yy}k^2=D^2f$（在 $(x+th,y+tk)$）⇒ $\varphi''(0)=D^2f(x,y)$。 [▶ 09:54](https://youtu.be/hXDJvRfszso?t=594)
- 一般 $\varphi^{(j)}(0)=D^jf(x,y)$，$\varphi^{(n)}(\theta)=D^nf(x+\theta h,y+\theta k)$。 [▶ 13:34](https://youtu.be/hXDJvRfszso?t=814)

**二維 Taylor 展式** [▶ 15:15](https://youtu.be/hXDJvRfszso?t=915)：
$$
f(x+h,y+k)=f(x,y)+\sum_{j=1}^{n-1}\frac{D^jf(x,y)}{j!}+R_n,\qquad R_n=\frac{D^nf(x+\theta h,y+\theta k)}{n!},\ 0<\theta<1 .
$$

**$n$ 維** [▶ 16:58](https://youtu.be/hXDJvRfszso?t=1018)：$\mathbf x=(x_1,\dots,x_n)$，$\mathbf h=(h_1,\dots,h_n)$，
$$
f(\mathbf x+\mathbf h)-f(\mathbf x)=\sum_{j=1}^{m-1}\frac{D^jf(\mathbf x)}{j!}+\frac{D^mf(\mathbf x+\theta\mathbf h)}{m!},\qquad D=h_1\frac\partial{\partial x_1}+\cdots+h_n\frac\partial{\partial x_n}=\mathbf h\cdot\nabla .
$$
【口頭】很多課本喜歡用 $\theta$ 這個符號。二維做出來，$n$ 維類推。

【講義補充】「心有靈犀一點通，不必多言。」

---

## 3. 一階判斷（大域判斷）

[▶ 20:22](https://youtu.be/hXDJvRfszso?t=1222)

$f'>0$ on $(a,b)$ ⇒ $f$ 嚴格遞增。若 $x_0$ 右邊 $f'>0$、左邊 $f'<0$，圖形左降右升，$x_0$ 是最小點。 [▶ 21:35](https://youtu.be/hXDJvRfszso?t=1295)

**定理 10-11** [▶ 23:09](https://youtu.be/hXDJvRfszso?t=1389)：$f$ 在 $(a,b)$ 可導，$x_0\in(a,b)$。若 $f'(x)>0$（$x\in(x_0,b)$）、$f'(x)<0$（$x\in(a,x_0)$），則
$$
f(x)>f(x_0),\qquad\forall x\in(a,b),\ x\ne x_0 .
$$
（若只有 $\ge,\le$，結論是 $f(x)\ge f(x_0)$。）證：右邊嚴格遞增、左邊嚴格遞減。 [▶ 25:23](https://youtu.be/hXDJvRfszso?t=1523)

【口頭】[▶ 26:59](https://youtu.be/hXDJvRfszso?t=1619) 很多初學微積分的人求極值多半用二階判斷：找 $f'=0$ 的點，看二階導數大於 0 就說極小。以前高中聯考考求極大極小，這樣做一題十分頂多給四分——邏輯上不對：二階判斷只知道那一點附近是極小，範圍多大完全不知道。最好的方法是一階判斷（大域判斷），清清楚楚告訴你在 $(a,b)$ 上都比 $f(x_0)$ 大。 [▶ 28:01](https://youtu.be/hXDJvRfszso?t=1681)

【講義補充】Remark：$f$ 在 $x_0$ 可不可導和定理無關。

---

## 4. 二階判斷（局部判斷）

[▶ 30:03](https://youtu.be/hXDJvRfszso?t=1803)

**定理 10-12** [▶ 30:49](https://youtu.be/hXDJvRfszso?t=1849)：$f'(x_0)=0$，$f''$ 在 $x_0$ 連續，$f''(x_0)>0$ ⇒ $x_0$ 為極小點：$\exists\delta>0$，$f(x)\ge f(x_0)$，$x\in(x_0-\delta,x_0+\delta)$。

【口頭】[▶ 32:26](https://youtu.be/hXDJvRfszso?t=1946) $\delta$ 多大，定理沒告訴你。要證明某個不等式在某區間（例如 $(0,\pi)$）成立，用二階判斷說極小值大於 0，邏輯上就錯了——所以聯考扣那麼多。

**證明（Taylor）** [▶ 35:03](https://youtu.be/hXDJvRfszso?t=2103)：
$$
f(x)-f(x_0)=f'(x_0)(x-x_0)+\frac{f''(\xi)}2(x-x_0)^2=\frac{f''(\xi)}2(x-x_0)^2,\quad\xi\text{ 介於 }x,x_0 .
$$
$f''$ 連續、$f''(x_0)>0$ ⇒ $\exists\delta$，$f''>0$ 在 $(x_0-\delta,x_0+\delta)$（連續函數的正鄰域性質）。$x$ 在這區間 ⇒ $\xi$ 也在 ⇒ $f''(\xi)>0$ ⇒ $f(x)-f(x_0)\ge0$。 $\square$ [▶ 36:44](https://youtu.be/hXDJvRfszso?t=2204)

> ⚠️ 逐字稿缺字：[▶ 35:38](https://youtu.be/hXDJvRfszso?t=2138) 老師先只寫「二階可導」，隨即改成「二階導數要連續」。

$f''(x_0)<0$ ⇒ 極大。【口頭】二階判斷最好不要用，是沒辦法時才用；碰到問題最好用一階的大域判斷。 [▶ 40:29](https://youtu.be/hXDJvRfszso?t=2429)

【講義補充】講義的證明走一階判斷：$f''>0$ ⇒ $f'$ 在 $(x_0-\delta,x_0+\delta)$ 嚴增，$f'(x_0)=0$ ⇒ 右正左負。

---

## 5. $n$ 階判斷

[▶ 41:00](https://youtu.be/hXDJvRfszso?t=2460)

**$f'(x_0)=f''(x_0)=0$，$f'''(x_0)\ne0$ ⇒ 非極值點** [▶ 41:30](https://youtu.be/hXDJvRfszso?t=2490)：
$$
f(x)-f(x_0)=\frac{f'''(\xi)}{3!}(x-x_0)^3 .
$$
二階判斷時是平方，恆正；三次方 $x>x_0$ 正、$x<x_0$ 負。若 $f'''(x_0)>0$，附近 $f'''>0$，所以 $f(x)-f(x_0)$ 一邊正一邊負 ⇒ 不是極值。 [▶ 44:13](https://youtu.be/hXDJvRfszso?t=2653)

**四階** [▶ 46:32](https://youtu.be/hXDJvRfszso?t=2792)：$f'=f''=f'''=0$，$f^{(4)}(x_0)>0$ ⇒ 極小；$<0$ ⇒ 極大。（展開到 $(x-x_0)^4\ge0$。）偶次可判斷，奇次不是極值。

**定理 10-13** [▶ 52:45](https://youtu.be/hXDJvRfszso?t=3165)：$f\in C^n(I)$，$f^{(k)}(x_0)=0$（$k=1,\dots,n-1$），$f^{(n)}(x_0)\ne0$。

1. $n$ 奇數 ⇒ $x_0$ 非極值點；
2. $n$ 偶數 ⇒ $x_0$ 為極值點：$f^{(n)}(x_0)>0$ 極小，$<0$ 極大。

---

## 6. 例：$\frac2\pi x<\sin x<x$

[▶ 1:01:58](https://youtu.be/hXDJvRfszso?t=3718)

**題目**：$0<x<\frac\pi2$，證 $\frac2\pi x<\sin x<x$。（習題大家都做過。）

1. 令 $g(x)=\frac{\sin x}x$， [▶ 1:02:28](https://youtu.be/hXDJvRfszso?t=3748)
$$
g'(x)=\frac{x\cos x-\sin x}{x^2}=\frac{\cos x\,(x-\tan x)}{x^2}<0,\qquad x\in\left(0,\tfrac\pi2\right)
$$
   （$x<\tan x$，不必再花時間）⇒ $g$ 嚴格遞減。 [▶ 1:03:32](https://youtu.be/hXDJvRfszso?t=3812)
2. $g$ 連續（$g(0)=1$），$g\left(\frac\pi2\right)=\frac2\pi$ ⇒ $\frac2\pi<\frac{\sin x}x<1$。 [▶ 1:04:35](https://youtu.be/hXDJvRfszso?t=3875)

【口頭】[▶ 1:05:42](https://youtu.be/hXDJvRfszso?t=3942) 這個不等式做估計時常用到，最好記住：$\sin x<x$ 大家都知道，但 $\sin x$ 大於某個常數乘 $x$ 是很好的估計。習題很多都是用一階判斷證不等式；二階判斷幫不上忙，少用。

【講義補充】例 2：$x>-1$、$x\ne0$、$p>1$ ⇒ $(1+x)^p>1+px$。例 3：Komatsu 估計（1955）$\frac2{\sqrt{x^2+4}+x}<e^{x^2/2}\int_x^\infty e^{-t^2/2}dt<\frac2{\sqrt{x^2+2}+x}$，用 $f'=xf-1$ 與 $\left[e^{-x^2/2}(g-f)\right]'<0$。

---

## 7. 二變數極值：Hessian 判別

[▶ 1:06:14](https://youtu.be/hXDJvRfszso?t=3974)

**Lemma 10-1**（高中學過）[▶ 1:06:55](https://youtu.be/hXDJvRfszso?t=4015)：
$$
ax^2+2bxy+cy^2>0\ \ \forall(x,y)\ne(0,0)\quad\Leftrightarrow\quad a>0,\ \begin{vmatrix}a&b\\b&c\end{vmatrix}>0 .
$$
（單變數：$ax^2+2bx+c>0$ 恆成立 ⇔ $a>0$、$b^2-ac<0$。）【口頭】以後都寫成行列式的形式，可以推到 $n$ 階。 [▶ 1:07:28](https://youtu.be/hXDJvRfszso?t=4048)

**定理 10-14** [▶ 1:09:06](https://youtu.be/hXDJvRfszso?t=4146)：$f\in C^2(B_\rho(x_0,y_0))$，$f_x(x_0,y_0)=f_y(x_0,y_0)=0$（沿 $x$、$y$ 方向都要極值，即切平面水平）。令 Hessian
$$
H(x,y)=\begin{vmatrix}f_{xx}&f_{xy}\\f_{yx}&f_{yy}\end{vmatrix}_{(x,y)} .
$$
若 $H(x_0,y_0)>0$：$f_{xx}(x_0,y_0)>0$ ⇒ 極小點；$f_{xx}(x_0,y_0)<0$ ⇒ 極大點。 [▶ 1:10:36](https://youtu.be/hXDJvRfszso?t=4236)

【課堂討論】[▶ 1:12:21](https://youtu.be/hXDJvRfszso?t=4341) 老師問：微積分老師有沒有證明？學生：沒有。

【口頭】[▶ 1:12:59](https://youtu.be/hXDJvRfszso?t=4379) 老師認為臺大工學院等科系統一教學用的美國教科書寫得太淺（為一般中等學生、為書商出版而寫），「太對不起你們這些優秀的學生」；念書不能念太簡單的東西，高微的習題會做才厲害。

**證明（極小的情形）** [▶ 1:14:51](https://youtu.be/hXDJvRfszso?t=4491)：

1. Taylor（一階項為 0）： [▶ 1:15:29](https://youtu.be/hXDJvRfszso?t=4529)
$$
f(x_0+h,y_0+k)-f(x_0,y_0)=\frac12Q,\qquad Q=f_{xx}h^2+2f_{xy}hk+f_{yy}k^2\Big|_{(x_0+\theta h,y_0+\theta k)} .
$$
   和單變數一樣，要證 $Q$ 恆正。
2. $f_{xx}(x_0,y_0)>0$、$f_{xx}$ 連續 ⇒ $\exists\delta_1$，$f_{xx}>0$ 在 $B_{\delta_1}$。 [▶ 1:18:12](https://youtu.be/hXDJvRfszso?t=4692)
3. $H$ 連續（$f\in C^2$）、$H(x_0,y_0)>0$ ⇒ $\exists\delta_2$，$H>0$ 在 $B_{\delta_2}$。 [▶ 1:19:48](https://youtu.be/hXDJvRfszso?t=4788)
4. $\delta=\min(\delta_1,\delta_2)$。$h^2+k^2<\delta^2$ ⇒ $(x_0+\theta h,y_0+\theta k)\in B_\delta$ ⇒ 在那點 $f_{xx}>0$、判別式 $<0$ ⇒ 由 Lemma 10-1，$Q>0$（$(h,k)\ne0$）。 [▶ 1:22:18](https://youtu.be/hXDJvRfszso?t=4938)
5. ⇒ $f(x_0+h,y_0+k)>f(x_0,y_0)$，$(x_0,y_0)$ 為極小點。 $\square$ [▶ 1:24:30](https://youtu.be/hXDJvRfszso?t=5070)

**極大**：$f$ 極大 ⇔ $-f$ 極小 ⇒ $H>0$、$f_{xx}<0$ ⇒ 極大。 [▶ 1:25:42](https://youtu.be/hXDJvRfszso?t=5142)

> ⚠️ 逐字稿缺字：[▶ 1:18:44](https://youtu.be/hXDJvRfszso?t=4724) 老師把 $f\in C^2$ 的球半徑從 $\delta$ 改成 $R$，「因為等一下要取 $\delta$」。

【講義補充】$H(x_0,y_0)<0$ ⇒ 鞍點（Lemma 10-2：$Q$ 在原點附近變號四次）；$H=0$ 不定。

---

## 8. 三變數極值

[▶ 1:26:58](https://youtu.be/hXDJvRfszso?t=5218)

**Lemma**（習題要你們做）[▶ 1:27:34](https://youtu.be/hXDJvRfszso?t=5254)：$\sum_{i,j=1}^3a_{ij}x_ix_j>0$（$x$ 不全為 0，$a_{ij}=a_{ji}$）⇔
$$
\Delta_1=a_{11}>0,\qquad\Delta_2=\begin{vmatrix}a_{11}&a_{12}\\a_{21}&a_{22}\end{vmatrix}>0,\qquad\Delta_3=\det(a_{ij})_{3\times3}>0 .
$$

**定理** [▶ 1:30:01](https://youtu.be/hXDJvRfszso?t=5401)：$f\in C^2(B_R(x_0,y_0,z_0))$，$f_x=f_y=f_z=0$；在 $(x_0,y_0,z_0)$
$$
\Delta_1=f_{xx}>0,\quad\Delta_2=\begin{vmatrix}f_{xx}&f_{xy}\\f_{yx}&f_{yy}\end{vmatrix}>0,\quad\Delta_3=\begin{vmatrix}f_{xx}&f_{xy}&f_{xz}\\f_{yx}&f_{yy}&f_{yz}\\f_{zx}&f_{zy}&f_{zz}\end{vmatrix}>0
$$
⇒ 極小點。證法和二變數完全一樣（Taylor 展開，一階為 0，二階項恆正）。 [▶ 1:32:24](https://youtu.be/hXDJvRfszso?t=5544)

**極大**：把 $f$ 換成 $-f$：$\Delta_1<0$、$\Delta_2>0$、$\Delta_3<0$ ⇒ 極大點。 [▶ 1:33:37](https://youtu.be/hXDJvRfszso?t=5617)

---

## 附：習題討論片段

[▶ 55:42](https://youtu.be/hXDJvRfszso?t=3342)

【口頭】中間有一段討論習題：老師更正板書（「這不是趨近無窮大，這是 $n+k$、$n+2k$」），估計
$$
\sum_{j=k}^{2k}\frac1{n+j}>\int_{n+k}^{n+2k}\frac{dx}x=\ln\frac{n+2k}{n+k}\to\ln2,
$$
所以 $k$ 夠大時 $>\frac12\ln2$；並提醒 $\varepsilon_0$ 不能選 1，要選比 $\frac12\ln2$ 小的數。 [▶ 57:18](https://youtu.be/hXDJvRfszso?t=3438)

> ⚠️ 待確認：[▶ 55:42](https://youtu.be/hXDJvRfszso?t=3342)–[▶ 1:01:28](https://youtu.be/hXDJvRfszso?t=3688) 這段在講哪一題、原題內容，逐字稿沒有交代（字幕也有缺漏）。

---

## 9. 一頁速查表

- **Lagrange 剩餘項**：$R_n=\frac1{(n-1)!}\int_a^b(b-x)^{n-1}f^{(n)}=\frac{f^{(n)}(c)}{n!}(b-a)^n$。
- **多變數 Taylor**：$\varphi(t)=f(\mathbf x+t\mathbf h)$，$\varphi^{(j)}(0)=D^jf(\mathbf x)$，$D=\mathbf h\cdot\nabla$；$R_m=\frac{D^mf(\mathbf x+\theta\mathbf h)}{m!}$。
- **一階判斷（大域）**：右 $f'>0$、左 $f'<0$ ⇒ $f(x)>f(x_0)$ 在整個 $(a,b)$。證不等式用這個。
- **二階判斷（局部）**：$f'=0$、$f''(x_0)>0$ 且連續 ⇒ 極小；鄰域大小未知。
- **$n$ 階判斷**：前 $n-1$ 階為 0，$f^{(n)}(x_0)\ne0$：$n$ 偶 ⇒ 極值（正極小、負極大）；$n$ 奇 ⇒ 非極值。關鍵：$\frac{f^{(n)}(\xi)}{n!}(x-x_0)^n$ 的正負。
- **$\frac2\pi x<\sin x<x$**：$\frac{\sin x}x$ 遞減（$x<\tan x$）。
- **二變數**：$f_x=f_y=0$，$H=f_{xx}f_{yy}-f_{xy}^2>0$：$f_{xx}>0$ 極小、$<0$ 極大；$H<0$ 鞍點。關鍵：Taylor 二階項 $Q$ 在 $(x_0+\theta h,\cdot)$ 取值，靠 $f_{xx}$、$H$ 的連續性保持正號。
- **三變數**：主子式 $\Delta_1,\Delta_2,\Delta_3$ 全正 ⇒ 極小；$-,+,-$ ⇒ 極大。

---

## 10. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 條件極值、Lagrange 乘子法 | 第 42 集 |
| 二次型正定的判別（主子式） | 第 42 集、習題 |
| 隱函數定理（Lagrange 乘子法的根據） | 第 62 集起 |

---

## 附：本集一句話總結

> **把 $f$ 限制在線段上變成 $\varphi(t)$，一維 Taylor 加上 chain rule 就得到多變數 Taylor 展式；用它判斷極值時，一階判斷是大域的、最可靠，二階（$n$ 階）判斷只說明附近的事——偶數階看正負、奇數階不是極值，二、三變數則看 Hessian 的主子式。**

---

## ⚠️ 待確認清單

1. [▶ 55:42](https://youtu.be/hXDJvRfszso?t=3342) 習題討論片段是哪一題。
2. 上課日期：逐字稿和講義都沒寫。

---

*筆記依據陳金次教授「高等微積分」單元 41 錄影逐字稿（whisper large-v3-turbo，1:34:46）與講義 `38_講義_再談導數(1).pdf` 整理。*
