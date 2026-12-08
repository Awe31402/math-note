---
course: 高等微積分（臺大數學系，101 學年度）
episode: 42
lecture: 單元 42
date: 待補
video: https://youtu.be/alzoVx1Etzs
notes: 講義 `38_講義_再談導數(1).pdf`（第十章）§10.9 B 鞍點與定理 10-14（b）(c)、定理 10-15（$n$ 變數）；三變數 chain rule、方向導數、梯度垂直等位面（承 §10.4）；§10.10 Lagrange 乘子法 A 二變數、B 三變數（一個、兩個限制條件）、C 定理 10-16 pp. 28–37
---

# 第 42 集 · 單元 42：極值、Lagrange 乘子法 [▶ 影片](https://youtu.be/alzoVx1Etzs)

← 上一集：[41](41-derivatives-and-extrema.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[43](43-riemann-and-darboux-integrals.md) →

> **課程**：高等微積分（Advanced Calculus），臺大數學系，NTU OCW 101 學年度 — 第 42 集
> **講者**：陳金次教授
> **來源**：YouTube 錄影逐字稿（1:37:02，whisper large-v3-turbo）＋ 講義 `38_講義_再談導數(1).pdf` pp. 28–37
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【Q&A】` 學生提問與回答
> - `【講義補充】` 講義有、課堂沒講
> - `⚠️ 逐字稿缺字` 字幕聽錯；寫出原字幕和修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：「寒假作業／習題」聽成「橫假作業／集題」，「Hessian」聽成「黑線／黑遜」，「鞍點」聽成「暗點／安典」，「Lemma」聽成「Lema／雷馬／雷瑪」，「極小點」聽成「G小點／績小點」，「極大點」聽成「幾大點」，「拋物線」聽成「power線」，「三次曲線」聽成「三次四」，「quadratic form」聽成「quadric form／二次四」，「正定」聽成「鎮定」，「線性代數」聽成「線性代書」，「chain rule」聽成「嵌入／遷入／前路」，「方向導數」聽成「方向导式」，「等位面／等溫面」聽成「等路面／等於面／等分面」，「切向量」聽成「切僵量／切像」，「軌跡（曲線）」聽成「矩漸」，「共線」聽成「貢獻」，「Lagrange 乘子法」聽成「Lagrin稱之法／Grange 陳志華」，「隱函數定理」聽成「隱含術定理」，「未知數」聽成「位置數／位子數／微子數」，「方程式」聽成「方正式／換成數／方針式」，「三變數」聽成「酸變數」，「共面」照用，「可解」聽成「科解」。逐字稿中「请不吝点赞…」「优优独播剧场」等是字幕雜訊，略去。以下一律用正確的字。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 鞍點與 Hessian 判別（複習＋補完）](#1-鞍點與-hessian-判別複習補完)
- [2. $H=0$ 不定的例子](#2-h0-不定的例子)
- [3. $n$ 變數：正定二次型與極值](#3-n-變數正定二次型與極值)
- [4. 三變數 chain rule 與座標變換](#4-三變數-chain-rule-與座標變換)
- [5. 方向導數與梯度](#5-方向導數與梯度)
- [6. 梯度垂直等位面](#6-梯度垂直等位面)
- [7. Lagrange 乘子法：二變數](#7-lagrange-乘子法二變數)
- [8. 三變數：一個限制條件](#8-三變數一個限制條件)
- [9. 三變數：兩個限制條件](#9-三變數兩個限制條件)
- [10. $n$ 變數、$m$ 個限制條件](#10-n-變數m-個限制條件)
- [11. 一頁速查表](#11-一頁速查表)
- [12. 與後續集數的連結](#12-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 講義 |
|---|---|---|
| 鞍點 Lemma、Hessian 判別 | [▶ 00:00](https://youtu.be/alzoVx1Etzs?t=0) | Lemma 10-2、定理 10-14 |
| $H=0$ 的例子 | [▶ 06:30](https://youtu.be/alzoVx1Etzs?t=390) | 定理 10-14 (c) |
| $n$ 變數 | [▶ 14:13](https://youtu.be/alzoVx1Etzs?t=853) | 定理 10-15 |
| 三變數 chain rule | [▶ 25:40](https://youtu.be/alzoVx1Etzs?t=1540) | — |
| 方向導數、梯度 | [▶ 33:01](https://youtu.be/alzoVx1Etzs?t=1981) | — |
| 梯度垂直等位面 | [▶ 40:23](https://youtu.be/alzoVx1Etzs?t=2423) | — |
| Lagrange 二變數 | [▶ 56:48](https://youtu.be/alzoVx1Etzs?t=3408) | §10.10 A |
| 三變數 | [▶ 1:10:44](https://youtu.be/alzoVx1Etzs?t=4244) | §10.10 B |
| $n$ 變數 | [▶ 1:33:34](https://youtu.be/alzoVx1Etzs?t=5614) | 定理 10-16 |

---

## 1. 鞍點與 Hessian 判別（複習＋補完）

[▶ 00:00](https://youtu.be/alzoVx1Etzs?t=0)

**Lemma**（寒假作業做過）[▶ 00:30](https://youtu.be/alzoVx1Etzs?t=30)：$Q(x,y)=a(x,y)x^2+2b(x,y)xy+c(x,y)y^2$，$a,b,c$ 連續。若在 $(x_0,y_0)$
$$
\begin{vmatrix}a&b\\b&c\end{vmatrix}<0\quad(\text{即 }b^2-ac>0),
$$
則在 $(x_0,y_0)$ 的任何鄰域 $N_\delta(x_0,y_0)$ 裡都有 $(x_1,y_1)$、$(x_2,y_2)$ 使 $Q(x_1,y_1)>0$、$Q(x_2,y_2)<0$。 [▶ 02:06](https://youtu.be/alzoVx1Etzs?t=126)

**定理 10-14（完整）** [▶ 02:38](https://youtu.be/alzoVx1Etzs?t=158)：$f\in C^2(B_\delta(x_0,y_0))$，$f_x=f_y=0$ 在 $(x_0,y_0)$。

1. $H(x_0,y_0)>0$、$f_{xx}(x_0,y_0)>0$ ⇒ 極小點（$f_{xx}<0$ ⇒ 極大點）。
2. $H(x_0,y_0)<0$ ⇒ **鞍點**（saddle point）。 [▶ 04:28](https://youtu.be/alzoVx1Etzs?t=268)
3. $H(x_0,y_0)=0$ ⇒ 不定。 [▶ 05:54](https://youtu.be/alzoVx1Etzs?t=354)

**鞍點**：一階偏導數為 0，而且 $\forall\delta>0$，$B_\delta(x_0,y_0)$ 裡有 $f(x_1,y_1)>f(x_0,y_0)$、$f(x_2,y_2)<f(x_0,y_0)$——附近有時大、有時小。 [▶ 05:14](https://youtu.be/alzoVx1Etzs?t=314)

第 2 點由 Lemma 得到：Taylor 展開後 $f-f(x_0,y_0)=\frac12Q$，$Q$ 的係數在中間點取值、連續。 [▶ 06:30](https://youtu.be/alzoVx1Etzs?t=390)

---

## 2. $H=0$ 不定的例子

[▶ 06:30](https://youtu.be/alzoVx1Etzs?t=390)

1. $f=x^2$：$f_x=2x=0$、$f_y=0$ ⇒ $(0,0)$；$f_{xx}=2$、$f_{xy}=f_{yy}=0$ ⇒ $H(0,0)=0$。$(0,0)$ 是**極小點**。 [▶ 07:03](https://youtu.be/alzoVx1Etzs?t=423)
2. $f=-x^2$：一樣 $H(0,0)=0$，$(0,0)$ 是**極大點**。 [▶ 08:47](https://youtu.be/alzoVx1Etzs?t=527)
3. $f=y^3-x^2$：$f_x=-2x$、$f_y=3y^2$ ⇒ $(0,0)$；$f_{xx}=-2$、$f_{xy}=0$、$f_{yy}=6y$ ⇒ $H(0,0)=\begin{vmatrix}-2&0\\0&0\end{vmatrix}=0$。這一點是**鞍點**。 [▶ 09:49](https://youtu.be/alzoVx1Etzs?t=589)

【Q&A】[▶ 08:47](https://youtu.be/alzoVx1Etzs?t=527) 學生問 Lemma 裡寫的是 $H$ 還是 $b^2-ac$。老師：$H$ 和 $b^2-ac$ 差一個符號；$H<0$ 就是 $b^2-ac>0$。

**圖** [▶ 12:10](https://youtu.be/alzoVx1Etzs?t=730)：$x=0$ 時（$yz$ 平面）$z=y^3$ 是三次曲線；$y=0$ 時 $z=-x^2$ 是拋物線。【口頭】就像醫院裡常看到的、沒有扶手的椅子。 [▶ 13:25](https://youtu.be/alzoVx1Etzs?t=805)

所以 $H=0$ 時極小、極大、鞍點都可能。

---

## 3. $n$ 變數：正定二次型與極值

[▶ 14:13](https://youtu.be/alzoVx1Etzs?t=853)

**Lemma**（線性代數的基本定理，不證）[▶ 14:13](https://youtu.be/alzoVx1Etzs?t=853)：$A=(a_{ij})_{n\times n}$ 對稱（$a_{ij}=a_{ji}$），二次型（quadratic form）
$$
Q(\mathbf x)=A\mathbf x\cdot\mathbf x=\sum_{i,j=1}^na_{ij}x_ix_j .
$$
$Q(\mathbf x)>0$ $\forall\mathbf x\ne0$ 時稱 $A$ **正定**（positive definite）。 [▶ 16:51](https://youtu.be/alzoVx1Etzs?t=1011) 判別：主子式
$$
\Delta_1=a_{11},\quad\Delta_2=\begin{vmatrix}a_{11}&a_{12}\\a_{21}&a_{22}\end{vmatrix},\quad\dots,\quad\Delta_n=\det A
$$
全都 $>0$ ⇒ 正定。 [▶ 17:21](https://youtu.be/alzoVx1Etzs?t=1041)

**定理 10-15** [▶ 19:51](https://youtu.be/alzoVx1Etzs?t=1191)：$f\in C^2(B_\delta(\mathbf x_0))$，

1. $D_if(\mathbf x_0)=0$，$i=1,\dots,n$；
2. $\Delta_k(\mathbf x_0)=\begin{vmatrix}D_{11}f&\cdots&D_{1k}f\\\vdots&&\vdots\\D_{k1}f&\cdots&D_{kk}f\end{vmatrix}_{\mathbf x_0}>0$，$k=1,\dots,n$（$D_{ij}f$：先對第 $i$ 個座標、再對第 $j$ 個座標偏導）

⇒ $\mathbf x_0$ 為極小點。 [▶ 23:09](https://youtu.be/alzoVx1Etzs?t=1389)

理由：Taylor 展開到二階，剩一個 quadratic form；主子式在 $\mathbf x_0$ 都大於 0，連續 ⇒ 附近也大於 0，證明和二變數一模一樣。

**極大** [▶ 23:41](https://youtu.be/alzoVx1Etzs?t=1421)：$\mathbf x_0$ 是 $f$ 的極大點 ⇔ 是 $-f$ 的極小點。$\Delta_k$ 是 $k$ 階行列式，換成 $-f$ 乘上 $(-1)^k$：奇數階變號、偶數階不變號 ⇒ $\Delta_1<0,\Delta_2>0,\Delta_3<0,\dots$ 為極大點。 [▶ 24:13](https://youtu.be/alzoVx1Etzs?t=1453)

【講義補充】若有某 $\begin{vmatrix}f_{ii}&f_{ij}\\f_{ji}&f_{jj}\end{vmatrix}(\mathbf x_0)<0$ ⇒ 鞍點。例 1：$f=x^3+y^3-3xy$，$(0,0)$ 鞍點（$H=-9$）、$(1,1)$ 極小（$f_{xx}=6$、$H=27$，極小值 $-1$）。例 2：$f=x^3+y^3+z^3-3xyz=\frac12(x+y+z)\left[(x-y)^2+(y-z)^2+(z-x)^2\right]$，臨界點 $x=y=z$ 上 $H=0$；$x>0$ 的點為極小點、$x<0$ 的為極大點、原點為鞍點。

---

## 4. 三變數 chain rule 與座標變換

[▶ 25:40](https://youtu.be/alzoVx1Etzs?t=1540)

**沿曲線**：$x=x(t)$、$y=y(t)$、$z=z(t)$，$\varphi(t)=f(x(t),y(t),z(t))$， [▶ 26:11](https://youtu.be/alzoVx1Etzs?t=1571)
$$
\varphi'(t)=f_x\,x'+f_y\,y'+f_z\,z',\qquad\text{記作 }\frac{df}{dt}=\frac{\partial f}{\partial x}\frac{dx}{dt}+\frac{\partial f}{\partial y}\frac{dy}{dt}+\frac{\partial f}{\partial z}\frac{dz}{dt}.
$$

**座標變換** [▶ 27:35](https://youtu.be/alzoVx1Etzs?t=1655)：$f$ 原本定義在 $xyz$ 空間；換到 $uvw$ 空間，$x=x(u,v,w)$、$y=y(u,v,w)$、$z=z(u,v,w)$，$f$ 變成 $u,v,w$ 的函數（仍記作 $f$）。chain rule： [▶ 30:22](https://youtu.be/alzoVx1Etzs?t=1822)
$$
\frac{\partial f}{\partial u}=\frac{\partial f}{\partial x}\frac{\partial x}{\partial u}+\frac{\partial f}{\partial y}\frac{\partial y}{\partial u}+\frac{\partial f}{\partial z}\frac{\partial z}{\partial u},
$$
$\frac{\partial f}{\partial v}$、$\frac{\partial f}{\partial w}$ 同理。【口頭】初微大家都學過。 [▶ 31:36](https://youtu.be/alzoVx1Etzs?t=1896)

---

## 5. 方向導數與梯度

[▶ 33:01](https://youtu.be/alzoVx1Etzs?t=1981)

**定義**：$\mathbf u=(u_1,u_2,u_3)$，$|\mathbf u|=1$，
$$
D_{\mathbf u}f(\mathbf x)=\lim_{h\to0}\frac{f(\mathbf x+h\mathbf u)-f(\mathbf x)}h,
$$
稱為 $f$ 在 $\mathbf x$ 點 $\mathbf u$ 方向的方向導數。 [▶ 34:06](https://youtu.be/alzoVx1Etzs?t=2046)

**定理**（仿二維，用 chain rule）[▶ 35:01](https://youtu.be/alzoVx1Etzs?t=2101)：
$$
D_{\mathbf u}f(\mathbf x)=\nabla f(\mathbf x)\cdot\mathbf u .
$$
$n$ 維類推。所以 $D_{\mathbf u}f=|\nabla f|\cos\theta\le|\nabla f|$（$\theta$：$\mathbf u$ 與 $\nabla f$ 的夾角），等號 ⇔ $\theta=0$ ⇔ $\mathbf u$ 與 $\nabla f$ 同向。 [▶ 36:13](https://youtu.be/alzoVx1Etzs?t=2173)

**第一點**：$\nabla f(\mathbf x)$ 指向 $f$ 在 $\mathbf x$ 點方向導數最大的方向。 [▶ 39:12](https://youtu.be/alzoVx1Etzs?t=2352)

---

## 6. 梯度垂直等位面

[▶ 40:23](https://youtu.be/alzoVx1Etzs?t=2423)

$f\in C^1$，給定 $k$，$S_k=\{(x,y,z)\mid f(x,y,z)=k\}$ 稱為 $f$ 的 $k$ **等位面**（level surface）。

**第二點**：$P\in S_k$ ⇒ $\nabla f(P)\perp S_k$。 [▶ 42:09](https://youtu.be/alzoVx1Etzs?t=2529)

**理由** [▶ 43:05](https://youtu.be/alzoVx1Etzs?t=2585)：

1. 設 $S_k$ 在 $P$ 附近有參數式：$uv$ 平面上的領域 $D$ 映到 $S_k$，$x=x(u,v)$、$y=y(u,v)$、$z=z(u,v)$。 [▶ 45:05](https://youtu.be/alzoVx1Etzs?t=2705)
2. $f(x(u,v),y(u,v),z(u,v))=k$。對 $u$、$v$ 偏導（chain rule）： [▶ 45:35](https://youtu.be/alzoVx1Etzs?t=2735)
$$
f_xx_u+f_yy_u+f_zz_u=0,\qquad f_xx_v+f_yy_v+f_zz_v=0,
$$
   即 $\nabla f\cdot\mathbf a=0$、$\nabla f\cdot\mathbf b=0$，$\mathbf a=(x_u,y_u,z_u)$、$\mathbf b=(x_v,y_v,z_v)$。 [▶ 46:41](https://youtu.be/alzoVx1Etzs?t=2801)
3. $\mathbf a$、$\mathbf b$ 是什麼？固定 $v$，讓 $u$ 變，在曲面上描出一條曲線；$\mathbf a$ 就是它的切向量。同理固定 $u$，$\mathbf b$ 是另一條曲線的切向量。 [▶ 48:31](https://youtu.be/alzoVx1Etzs?t=2911)
4. $\mathbf a$、$\mathbf b$ 張開切平面（$S_k\in C^1$）⇒ $\nabla f(P)$ 垂直切平面 ⇒ $\nabla f(P)\perp S_k$。 [▶ 53:42](https://youtu.be/alzoVx1Etzs?t=3222)

【口頭】[▶ 55:40](https://youtu.be/alzoVx1Etzs?t=3340) 和二維一樣：二維時梯度指向最陡峭的方向、垂直等高線；三維時把 $f$ 想成空間中的溫度分布，梯度指向溫度變化最快的方向，並且垂直等溫面。$n$ 維搬過去就好。

---

## 7. Lagrange 乘子法：二變數

[▶ 56:48](https://youtu.be/alzoVx1Etzs?t=3408)

【口頭】嚴格處理要用隱函數定理；現在用直覺的觀點介紹，微積分應該都學過，很快帶過。

**問題**：在 $g(x,y)=0$ 的條件下求 $f$ 的極值（$f,g$ 都很 smooth）。 [▶ 57:18](https://youtu.be/alzoVx1Etzs?t=3438)

1. $\Gamma=\{(x,y)\mid g(x,y)=0\}$（$g$ 的 0 等高線），$C_k=\{(x,y)\mid f(x,y)=k\}$（$f$ 的 $k$ 等高線）。 [▶ 58:53](https://youtu.be/alzoVx1Etzs?t=3533)
2. 圖：等高線 $k=98,99,100,101,\dots$ 往某方向遞增。沿著 $\Gamma$ 走，碰到的 $k$ 從 101 降到 100 再回升 ⇒ 和 $C_{100}$ 相切的點 $P_1$ 是 $\Gamma$ 上的極小點；同理另一處 $k$ 升到 150 再下降，相切點 $Q$ 是極大點。 [▶ 59:53](https://youtu.be/alzoVx1Etzs?t=3593)
3. 所以極值點必發生在 $C_k$ 與 $\Gamma$ **相切**處。 [▶ 1:02:29](https://youtu.be/alzoVx1Etzs?t=3749)
4. $\nabla f\perp C_k$、$\nabla g\perp\Gamma$，兩曲線相切 ⇒ $\nabla f$、$\nabla g$ 共線 ⇒ $\exists\lambda$， [▶ 1:03:11](https://youtu.be/alzoVx1Etzs?t=3791)
$$
\nabla f=\lambda\nabla g .
$$
5. 方程組： [▶ 1:04:47](https://youtu.be/alzoVx1Etzs?t=3887)
$$
f_x-\lambda g_x=0,\qquad f_y-\lambda g_y=0,\qquad g=0 .
$$
   三個方程式、三個未知數 $x,y,\lambda$（$\lambda$ 是引進來的），一般可解。

【口頭】[▶ 1:06:31](https://youtu.be/alzoVx1Etzs?t=3991) Lagrange 乘子法沒有公式判斷是極大或極小，要憑經驗、就問題本身去分析。

> ⚠️ 逐字稿缺字：[▶ 1:07:01](https://youtu.be/alzoVx1Etzs?t=4021)–[▶ 1:08:50](https://youtu.be/alzoVx1Etzs?t=4130) 字幕只有雜訊（可能是休息）。

【口頭】[▶ 1:09:54](https://youtu.be/alzoVx1Etzs?t=4194) 先前提過的問題：$\ell^p$ 在 $\ell^2$ 裡是 first category 還是 second category，老師回去想出來了；另一題解析函數的問題想了半年還沒想出來，誰想出來要站出來讓老師拍拍手。

> ⚠️ 待確認：[▶ 1:09:54](https://youtu.be/alzoVx1Etzs?t=4194) 「LP 在 L2 裡面」的原題（是 $\ell^p$ 還是 $L^p$、在哪一集提出）逐字稿沒交代。

【講義補充】例：在 $x^2+y^2=1$ 下求 $xy$ 的極值。$C_k$ 是以座標軸為漸近線的雙曲線；$k=\frac12$ 時與圓相切於 $\pm\left(\frac1{\sqrt2},\frac1{\sqrt2}\right)$，最大值 $\frac12$；最小值 $-\frac12$。講義 Remark：$L=f-\lambda g$ 稱為 Lagrange 函數；$\lambda$ 是借助量。

> ⚠️ 待確認：講義此例寫「xy 有最大值 1」「最小值 −1」，但切點 $\left(\frac1{\sqrt2},\frac1{\sqrt2}\right)$ 的 $xy=\frac12$，且講義自己也寫「當 $k=\frac12$ 時相切」。應是講義筆誤，最大值 $\frac12$、最小值 $-\frac12$。

---

## 8. 三變數：一個限制條件

[▶ 1:10:44](https://youtu.be/alzoVx1Etzs?t=4244)

在 $g(x,y,z)=0$ 下求 $f$ 的極值（$f,g\in C^1$）。和二變數一樣，曲線換成曲面。 [▶ 1:11:24](https://youtu.be/alzoVx1Etzs?t=4284)

1. $\Sigma=\{g=0\}$（$g$ 的 0 等位面），$S_k=\{f=k\}$（$f$ 的 $k$ 等位面）。 [▶ 1:12:31](https://youtu.be/alzoVx1Etzs?t=4351)
2. 極值點必發生在 $S_k$ 與 $\Sigma$ 相切處。 [▶ 1:14:53](https://youtu.be/alzoVx1Etzs?t=4493)
3. $\nabla f\perp S_k$、$\nabla g\perp\Sigma$，相切 ⇒ 共線 ⇒ $\nabla f=\lambda\nabla g$。 [▶ 1:15:27](https://youtu.be/alzoVx1Etzs?t=4527)
4. 方程組 $f_x-\lambda g_x=f_y-\lambda g_y=f_z-\lambda g_z=0$、$g=0$：四個方程式、四個未知數 $x,y,z,\lambda$，可解。 [▶ 1:17:00](https://youtu.be/alzoVx1Etzs?t=4620)

---

## 9. 三變數：兩個限制條件

[▶ 1:18:07](https://youtu.be/alzoVx1Etzs?t=4687)

在 $g_1=0$、$g_2=0$ 下求 $f$ 的極值。

【口頭】[▶ 1:20:18](https://youtu.be/alzoVx1Etzs?t=4818) 這裡寫的是很直覺的東西，數學上不是很嚴格；為什麼這些曲面、曲線夠好，談下去會牽涉許多問題，就大而化之，假設都是很好的曲面。

1. $\Sigma_1=\{g_1=0\}$、$\Sigma_2=\{g_2=0\}$，交線 $\Gamma=\Sigma_1\cap\Sigma_2$；$S_k=\{f=k\}$。 [▶ 1:21:46](https://youtu.be/alzoVx1Etzs?t=4906)
2. 極值點必發生在 $S_k$ 與 $\Gamma$ 相切處 $P$。設 $T$ 為 $\Gamma$ 在 $P$ 的切線。 [▶ 1:22:30](https://youtu.be/alzoVx1Etzs?t=4950)
3. $T$ 落在 $\Sigma_1$、$\Sigma_2$、$S_k$ 在 $P$ 的切平面 $L_1$、$L_2$、$L_k$ 上；而 $\nabla g_1$、$\nabla g_2$、$\nabla f$ 分別垂直 $L_1$、$L_2$、$L_k$。 [▶ 1:26:33](https://youtu.be/alzoVx1Etzs?t=5193)
4. ⇒ $\nabla f(P)$、$\nabla g_1(P)$、$\nabla g_2(P)$ 都垂直 $T$ ⇒ **共平面**（都垂直同一條直線）⇒ $\exists\lambda_1,\lambda_2$， [▶ 1:29:21](https://youtu.be/alzoVx1Etzs?t=5361)
$$
\nabla f=\lambda_1\nabla g_1+\lambda_2\nabla g_2 .
$$
5. 三個方程式加上 $g_1=g_2=0$：五個方程式、五個未知數 $x,y,z,\lambda_1,\lambda_2$，可解。 [▶ 1:30:55](https://youtu.be/alzoVx1Etzs?t=5455)

> ⚠️ 逐字稿缺字：[▶ 1:31:59](https://youtu.be/alzoVx1Etzs?t=5519) 字幕「fy減掉λgy A 加上Lambda GX」混亂；依講義應是 $f_x-\lambda_1g_{1x}-\lambda_2g_{2x}=0$ 等三式。

【講義補充】需 $\nabla g_1(P)$、$\nabla g_2(P)$ 線性獨立。

---

## 10. $n$ 變數、$m$ 個限制條件

[▶ 1:33:34](https://youtu.be/alzoVx1Etzs?t=5614)

**定理 10-16**：在 $g_i(\mathbf x)=0$（$i=1,\dots,m$，$m<n$）下求 $f$ 的極值。令 [▶ 1:34:37](https://youtu.be/alzoVx1Etzs?t=5677)
$$
\Phi(\mathbf x)=f(\mathbf x)-\sum_{i=1}^m\lambda_ig_i(\mathbf x),
$$
解
$$
\Phi_{x_1}=\cdots=\Phi_{x_n}=0,\qquad g_1=\cdots=g_m=0 :
$$
$m+n$ 個方程式、$m+n$ 個未知數 $x_1,\dots,x_n,\lambda_1,\dots,\lambda_m$，一般可解。 [▶ 1:35:46](https://youtu.be/alzoVx1Etzs?t=5746)

【口頭】從兩個變數到三個變數、兩個限制條件，類推上去，不詳細處理。

【講義補充】需 $\nabla g_i(\mathbf x_0)$ 線性獨立。較嚴謹的處理要用隱函數定理（第十五章）；「嚴謹有其邏輯上的必要，直觀有其心靈上的神會。」講義另有例：四邊形四邊長給定，內接於圓時面積最大；推廣到 $n$ 邊形；以及等周界不等式 $L^2\ge4\pi|A|$。

---

## 11. 一頁速查表

- **二變數判別**：$f_x=f_y=0$；$H>0$：$f_{xx}>0$ 極小、$<0$ 極大；$H<0$ 鞍點（Lemma：$b^2-ac>0$ 時 $Q$ 在任何鄰域變號）；$H=0$ 不定（$x^2$、$-x^2$、$y^3-x^2$）。
- **$n$ 變數**：主子式 $\Delta_1,\dots,\Delta_n>0$ ⇒ 極小；$-,+,-,\dots$ ⇒ 極大（$-f$ 使 $k$ 階行列式乘 $(-1)^k$）。
- **方向導數**：$D_{\mathbf u}f=\nabla f\cdot\mathbf u=|\nabla f|\cos\theta$；$\nabla f$ 指向增加最快的方向。
- **梯度垂直等位面**：參數化 $S_k$，對 $f(x(u,v),\dots)=k$ 偏導 ⇒ $\nabla f\cdot\mathbf a=\nabla f\cdot\mathbf b=0$，$\mathbf a,\mathbf b$ 張開切平面。
- **Lagrange**：極值點必在限制集合與等位集合**相切**處 ⇒ 梯度共線（共面）：
  - 一個條件：$\nabla f=\lambda\nabla g$，加上 $g=0$；
  - 兩個條件：$\nabla f=\lambda_1\nabla g_1+\lambda_2\nabla g_2$（三個梯度都垂直交線的切線 $T$）；
  - 一般：$\Phi=f-\sum\lambda_ig_i$，$\nabla\Phi=0$、$g_i=0$，$m+n$ 個方程式。
  - 只給必要條件，極大極小要就問題本身判斷。

---

## 12. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| Riemann 積分的嚴格理論 | 第 43 集起 |
| 隱函數定理（Lagrange 乘子法的嚴格根據） | 講義第十五章（第 62 集起） |

---

## 附：本集一句話總結

> **Hessian $H<0$ 是鞍點、$H=0$ 什麼都可能；$n$ 變數看主子式。梯度指向增加最快的方向並垂直等位面，所以限制條件下的極值點必是等位面與限制集合相切的地方——梯度共線或共面，這就是 Lagrange 乘子法 $\nabla f=\sum\lambda_i\nabla g_i$。**

---

## ⚠️ 待確認清單

1. [▶ 1:09:54](https://youtu.be/alzoVx1Etzs?t=4194) 「LP 在 L2 裡」first/second category 的原題出處。
2. 講義 §10.10 例（$x^2+y^2=1$ 下 $xy$ 的極值）寫最大值 1、最小值 −1，與切點算出的 $\pm\frac12$ 不符，疑似筆誤。
3. 上課日期：逐字稿和講義都沒寫。

---

*筆記依據陳金次教授「高等微積分」單元 42 錄影逐字稿（whisper large-v3-turbo，1:37:02）與講義 `38_講義_再談導數(1).pdf` 整理。*
