---
course: 高等微積分（臺大數學系，101 學年度）
episode: 53
lecture: 單元 53
date: 待補
video: https://youtu.be/bwIc4CgAJ2Y
notes: 講義 `49_講義_曲面面積、形上觀微積分基本定理(1).pdf`（第十二章）§12.5 旋度與 Stokes 定理（a 循環量、b 旋度、c 旋度向量與定理 12-2、d Stokes 定理、例 1 陀螺的旋度）、div curl = 0 與其反問題
---

# 第 53 集 · 單元 53：旋度與 Stokes 定理 [▶ 影片](https://youtu.be/bwIc4CgAJ2Y)

← 上一集：[52](52-capillary-surfaces.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[54](54-gauss-bonnet-function-sequences.md) →

> **課程**：高等微積分（Advanced Calculus），臺大數學系，NTU OCW 101 學年度 — 第 53 集
> **講者**：陳金次教授
> **來源**：YouTube 錄影逐字稿（1:43:31，whisper large-v3-turbo）＋ 講義 `49_講義_曲面面積、形上觀微積分基本定理(1).pdf` §12.5
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【Q&A】` 學生提問與回答
> - `【講義補充】` 講義有、課堂沒講
> - `⚠️ 逐字稿缺字` 字幕聽錯；寫出原字幕和修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：「均曲率」聽成「金取率／均取率」，「Euler formula」聽成「歐一的公式」，「Stokes 定理」聽成「stock dim／STOCK定理／STOCKING」，「循環量」聽成「訊軟量／訊亂量」，「旋度」聽成「轉度／旋渡／懸渡／鹹度／弦度」，「旋軸」照用，「curl」聽成「刻／Cur／科歐／Cof／Core／科爾」，「Green 定理」聽成「Greens／GreenStream／Grin's」，「面元」聽成「面圓」，「弧元」聽成「忽原」，「扇形」聽成「扇窗」，「陀螺」照用，「divergence」聽成「Diversion／divergent」，「$\alpha,\beta,\gamma$」照用（「R化」= $\alpha$）。逐字稿中「soaked up treatments」「ありがとうございました」「宣传」「黃」「没有片尾」「データR データシュータ…」是字幕雜訊，略去。以下一律用正確的字。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 更正：均曲率的 ½](#1-更正均曲率的-½)
- [2. 循環量](#2-循環量)
- [3. 旋度](#3-旋度)
- [4. 三個座標方向的旋度與旋度向量](#4-三個座標方向的旋度與旋度向量)
- [5. 定理 12-2：沿 n 的旋度 = curl F · n](#5-定理-12-2沿-n-的旋度--curl-f--n)
- [6. Stokes 定理（形上觀）](#6-stokes-定理形上觀)
- [7. 例 1：陀螺的旋度](#7-例-1陀螺的旋度)
- [8. div curl = 0 與反問題](#8-div-curl--0-與反問題)
- [9. 一頁速查表](#9-一頁速查表)
- [10. 與後續集數的連結](#10-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 講義 |
|---|---|---|
| 均曲率更正 | [▶ 00:00](https://youtu.be/bwIc4CgAJ2Y?t=0) | §12.3 |
| 循環量 | [▶ 01:44](https://youtu.be/bwIc4CgAJ2Y?t=104) | §12.5 a |
| 旋度 | [▶ 04:09](https://youtu.be/bwIc4CgAJ2Y?t=249) | §12.5 b |
| 旋度向量 | [▶ 15:25](https://youtu.be/bwIc4CgAJ2Y?t=925) | §12.5 c |
| 定理 12-2 證明 | [▶ 24:36](https://youtu.be/bwIc4CgAJ2Y?t=1476) | 定理 12-2 |
| Stokes 定理 | [▶ 53:39](https://youtu.be/bwIc4CgAJ2Y?t=3219) | 定理 12-3 |
| 陀螺 | [▶ 1:09:29](https://youtu.be/bwIc4CgAJ2Y?t=4169) | 例 1 |
| div curl = 0 | [▶ 1:32:07](https://youtu.be/bwIc4CgAJ2Y?t=5527) | — |

---

## 1. 更正：均曲率的 ½

[▶ 00:00](https://youtu.be/bwIc4CgAJ2Y?t=0)

上次漏了 $\frac12$：$H=\frac{\kappa_1+\kappa_2}2$，函數型公式前面有 $\frac12$。

由 Euler formula $\kappa(\theta)=\kappa_1\cos^2\theta+\kappa_2\sin^2\theta$：任取**兩個互相垂直**的方向，$\kappa(\theta)+\kappa(\theta+\frac\pi2)=\kappa_1+\kappa_2$。所以均曲率不一定要取最彎和最不彎的方向，任兩個垂直方向的曲率平均就是 $H$。 [▶ 00:31](https://youtu.be/bwIc4CgAJ2Y?t=31)

---

## 2. 循環量

[▶ 01:44](https://youtu.be/bwIc4CgAJ2Y?t=104)

$\gamma\subset\mathbb R^3$ 是 $C^1$ 的簡單封閉曲線，$\mathbf F$ 是向量場。
$$
\oint_\gamma\mathbf F\cdot\mathbf T\,ds
$$
稱為 $\mathbf F$ 在 $\gamma$ 上的**循環量**（circulation）。積分方向：從 $z$ 軸往下看是逆時針（右手拇指指 $z$ 軸正向，四指方向）。 [▶ 02:50](https://youtu.be/bwIc4CgAJ2Y?t=170)

【講義補充】直角座標下 $\mathbf T\,ds=(dx,dy,dz)$，所以 $\oint\mathbf F\cdot\mathbf T\,ds=\oint P\,dx+Q\,dy+R\,dz$。

---

## 3. 旋度

[▶ 04:09](https://youtu.be/bwIc4CgAJ2Y?t=249)

給定點 $P$ 和方向 $\mathbf n$。過 $P$、以 $\mathbf n$ 為法向作平面 $E$，在 $E$ 上 $P$ 附近取適當領域 $D$。 [▶ 05:25](https://youtu.be/bwIc4CgAJ2Y?t=325)
$$
\lim_{D\to P}\frac1{|D|}\oint_{\partial D}\mathbf F\cdot\mathbf T\,ds
$$
（循環量除以面積 = 平均循環量，再取極限）若存在，稱為 $\mathbf F$ 在 $P$ 點**以 $\mathbf n$ 為旋軸的旋度**。 [▶ 07:32](https://youtu.be/bwIc4CgAJ2Y?t=452)

旋度 = 循環量對垂直於旋軸的平面面元微分。不同方向有不同的旋度。 [▶ 08:51](https://youtu.be/bwIc4CgAJ2Y?t=531)

**類比方向導數** [▶ 09:25](https://youtu.be/bwIc4CgAJ2Y?t=565)：把對 $x,y,z$ 的偏導數框在一起是梯度，$D_\mathbf uf=\nabla f\cdot\mathbf u$。旋度也一樣：把沿三個座標軸的旋度框在一起叫**旋度向量** $\operatorname{curl}\mathbf F$，沿任一方向的旋度就是 $\operatorname{curl}\mathbf F\cdot\mathbf n$。 [▶ 10:25](https://youtu.be/bwIc4CgAJ2Y?t=625)

---

## 4. 三個座標方向的旋度與旋度向量

[▶ 11:07](https://youtu.be/bwIc4CgAJ2Y?t=667)

記沿 $\mathbf n=(1,0,0),(0,1,0),(0,0,1)$ 的旋度為 $\alpha,\beta,\gamma$（講義記 $\lambda_1,\lambda_2,\lambda_3$）。給定直角座標 $\mathbf F=(P,Q,R)\in C^1$。 [▶ 15:25](https://youtu.be/bwIc4CgAJ2Y?t=925)

**沿 $z$ 軸** [▶ 17:01](https://youtu.be/bwIc4CgAJ2Y?t=1021)：$D$ 平行 $xy$ 平面，$dz=0$：
$$
\oint_{\partial D}\mathbf F\cdot\mathbf T\,ds=\oint_{\partial D}P\,dx+Q\,dy=\iint_D(Q_x-P_y)\,dx\,dy\ (\text{Green})=(Q_x-P_y)(\mathbf x)\,|D|\ (\text{均值定理}).
$$
除以 $|D|$、$D\to\mathbf x_0$：$\gamma=Q_x-P_y$。 [▶ 19:23](https://youtu.be/bwIc4CgAJ2Y?t=1163)

同理 $\alpha=R_y-Q_z$，$\beta=P_z-R_x$（注意積分方向）。 [▶ 20:39](https://youtu.be/bwIc4CgAJ2Y?t=1239)

**旋度向量** [▶ 21:41](https://youtu.be/bwIc4CgAJ2Y?t=1301)：
$$
\operatorname{curl}\mathbf F=(R_y-Q_z,\ P_z-R_x,\ Q_x-P_y)=\begin{vmatrix}\mathbf i&\mathbf j&\mathbf k\\\partial_x&\partial_y&\partial_z\\P&Q&R\end{vmatrix}.
$$
記憶法 [▶ 23:23](https://youtu.be/bwIc4CgAJ2Y?t=1403)：第一個分量蓋掉第一行，$\partial_y$ 作用到 $R$ 減 $\partial_z$ 作用到 $Q$；第二個分量蓋掉後要變號；第三個同理。【口頭】初等微積分應該都學過。

> ⚠️ 逐字稿缺字：[▶ 21:41](https://youtu.be/bwIc4CgAJ2Y?t=1301)–[▶ 22:15](https://youtu.be/bwIc4CgAJ2Y?t=1335) 老師先寫錯第一分量，邊講邊更正（「這裡不能有 $P$、不能對 $x$」）。上面是更正後的結果。

---

## 5. 定理 12-2：沿 n 的旋度 = curl F · n

[▶ 24:36](https://youtu.be/bwIc4CgAJ2Y?t=1476)

**定理 12-2**：$\mathbf F$ 在 $\mathbf x_0$ 點以 $\mathbf n$ 為軸的旋度 $=\operatorname{curl}\mathbf F(\mathbf x_0)\cdot\mathbf n$。

**證明** [▶ 27:00](https://youtu.be/bwIc4CgAJ2Y?t=1620)：平面 $E$ 寫成 $z=z(x,y)$（老師故意寫一般形式，這樣證明直接就是 Stokes 定理的證明）。$D\subset E$ 投影到 $xy$ 平面為 $D_{xy}$。 [▶ 28:40](https://youtu.be/bwIc4CgAJ2Y?t=1720)

**法向量與面元** [▶ 30:44](https://youtu.be/bwIc4CgAJ2Y?t=1844)：朝上單位法向量 $\mathbf n=\frac{(-z_x,-z_y,1)}{\sqrt{1+z_x^2+z_y^2}}=(\cos\alpha,\cos\beta,\cos\gamma)$，$dS=\sqrt{1+z_x^2+z_y^2}\,dx\,dy$，所以
$$
dS\cos\alpha=-z_x\,dx\,dy,\qquad dS\cos\beta=-z_y\,dx\,dy,\qquad dS\cos\gamma=dx\,dy .\qquad(\star)
$$
[▶ 34:06](https://youtu.be/bwIc4CgAJ2Y?t=2046)

【Q&A】[▶ 36:35](https://youtu.be/bwIc4CgAJ2Y?t=2195) 學生問 $\cos\alpha$、$\cos\beta$ 不是應該投影到其他平面嗎？老師：這裡沒有投影到其他平面，純粹在 $xy$ 平面上看這幾個量；投影到別的平面才會是 $dy\,dz$ 那些。

把 $\oint P\,dx+Q\,dy+R\,dz$ 一項一項拉到 $\partial D_{xy}$ 上，用 Green 定理和連鎖律：

1. **$P\,dx$** [▶ 28:10](https://youtu.be/bwIc4CgAJ2Y?t=1690)：$\oint_{\partial D_{xy}}P(x,y,z(x,y))\,dx=-\iint_{D_{xy}}(P_y+P_zz_y)\,dx\,dy$。用 $(\star)$： [▶ 37:39](https://youtu.be/bwIc4CgAJ2Y?t=2259)
$$
=\iint_D(-P_y\cos\gamma+P_z\cos\beta)\,dS .\qquad(1)
$$
2. **$Q\,dy$** [▶ 40:17](https://youtu.be/bwIc4CgAJ2Y?t=2417)：$=\iint_{D_{xy}}(Q_x+Q_zz_x)\,dx\,dy=\iint_D(Q_x\cos\gamma-Q_z\cos\alpha)\,dS$。 (2)
3. **$R\,dz$** [▶ 43:12](https://youtu.be/bwIc4CgAJ2Y?t=2592)：$dz=z_x\,dx+z_y\,dy$，
$$
\oint_{\partial D_{xy}}Rz_x\,dx+Rz_y\,dy=\iint_{D_{xy}}\left[\partial_x(Rz_y)-\partial_y(Rz_x)\right]dx\,dy .
$$
   展開：$R z_{yx}$ 和 $R z_{xy}$ 消掉；$R_zz_xz_y$ 兩項也消掉，剩 $\iint(R_xz_y-R_yz_x)\,dx\,dy$。用 $(\star)$： [▶ 46:26](https://youtu.be/bwIc4CgAJ2Y?t=2786)
$$
=\iint_D(R_y\cos\alpha-R_x\cos\beta)\,dS .\qquad(3)
$$
4. (1)+(2)+(3)： [▶ 48:58](https://youtu.be/bwIc4CgAJ2Y?t=2938)
$$
\oint_{\partial D}\mathbf F\cdot\mathbf T\,ds=\iint_D\left[(R_y-Q_z)\cos\alpha+(P_z-R_x)\cos\beta+(Q_x-P_y)\cos\gamma\right]dS=\iint_D\operatorname{curl}\mathbf F\cdot\mathbf n\,dS .
$$
5. 除以 $|D|$、$D\to\mathbf x_0$ ⇒ $\operatorname{curl}\mathbf F(\mathbf x_0)\cdot\mathbf n$。 [▶ 51:31](https://youtu.be/bwIc4CgAJ2Y?t=3091)

【Q&A】[▶ 1:07:20](https://youtu.be/bwIc4CgAJ2Y?t=4040) 學生問這些關係對曲面也成立嗎（剛剛是平面）？老師：任何曲面 $z=z(x,y)$ 的朝上法向量都是 $(-z_x,-z_y,1)$ 正規化，所以一樣；故意不把平面方程式代進去就是這個原因。參數型曲面也從 Green 定理去處理。 [▶ 1:07:51](https://youtu.be/bwIc4CgAJ2Y?t=4071)

---

## 6. Stokes 定理（形上觀）

[▶ 53:39](https://youtu.be/bwIc4CgAJ2Y?t=3219)

$S\subset\mathbb R^3$ 是 $C^1$ 曲面（要有切平面），$\mathbf F\in C^1$，$\mathbf n$ 為朝上單位法向量。 [▶ 54:09](https://youtu.be/bwIc4CgAJ2Y?t=3249)

在 $P\in S$ 作切平面，$\operatorname{curl}\mathbf F\cdot\mathbf n$ 就是循環量對切平面面元的微分：
$$
\operatorname{curl}\mathbf F\cdot\mathbf n=\frac{d(\text{循環量})}{dS}.
$$
切平面面元就是曲面面元。形上觀：乘過去、在 $S$ 上積分，還原成 $\partial S$ 上的總循環量—— [▶ 57:21](https://youtu.be/bwIc4CgAJ2Y?t=3441)

**定理 12-3（Stokes 定理）** [▶ 59:42](https://youtu.be/bwIc4CgAJ2Y?t=3582)：
$$
\iint_S\operatorname{curl}\mathbf F\cdot\mathbf n\,dS=\oint_{\partial S}\mathbf F\cdot\mathbf T\,ds .
$$
直角座標： [▶ 1:00:51](https://youtu.be/bwIc4CgAJ2Y?t=3651)
$$
\oint_{\partial S}P\,dx+Q\,dy+R\,dz=\iint_S\left[(R_y-Q_z)\cos\alpha+(P_z-R_x)\cos\beta+(Q_x-P_y)\cos\gamma\right]dS .
$$
證明就是第 5 節的推導，把平面 $D$ 換成曲面 $S$：$z=z(x,y)$，一切照舊，不再重複。 [▶ 1:02:06](https://youtu.be/bwIc4CgAJ2Y?t=3726)

> ⚠️ 逐字稿缺字：[▶ 1:00:51](https://youtu.be/bwIc4CgAJ2Y?t=3651) 字幕「$R_y$ 去減掉 $Q_x$」，老師馬上改成 $Q_z$。另外講義定理 12-2 證明最後一行把 $Q_x-P_y$ 印成 $Q_z-P_y$、$R_y-Q_z$ 印成 $R_y-Q_x$，是講義的筆誤；正確應如上。

---

## 7. 例 1：陀螺的旋度

[▶ 1:09:29](https://youtu.be/bwIc4CgAJ2Y?t=4169)

陀螺以等角速度 $\omega$ 繞中心軸（設為 $z$ 軸）旋轉，求速度場的旋度。【口頭】很簡單的題目，做一做對旋度有點感覺。 [▶ 1:06:49](https://youtu.be/bwIc4CgAJ2Y?t=4009)

**速度場** [▶ 1:10:44](https://youtu.be/bwIc4CgAJ2Y?t=4244)：陀螺上一點 $x=r\cos\omega t$、$y=r\sin\omega t$，$x'=-\omega y$、$y'=\omega x$ ⇒ $\mathbf F=\omega(-y,x,0)$。

**(a) 轉軸上一點，沿 $z$ 方向** [▶ 1:13:06](https://youtu.be/bwIc4CgAJ2Y?t=4386)：取半徑 $r$ 的圓盤 $D$，$x=r\cos\theta$、$y=r\sin\theta$：
$$
\oint_{\partial D}\omega(-y\,dx+x\,dy)=\omega\int_0^{2\pi}r^2\,d\theta=2\pi r^2\omega,\qquad\frac{2\pi r^2\omega}{\pi r^2}=2\omega .
$$
[▶ 1:17:42](https://youtu.be/bwIc4CgAJ2Y?t=4662)

> ⚠️ 逐字稿缺字：[▶ 1:16:11](https://youtu.be/bwIc4CgAJ2Y?t=4571)–[▶ 1:17:11](https://youtu.be/bwIc4CgAJ2Y?t=4631) 老師先漏了 $r^2$、也漏了除以面積，隨後補上。

**(b) 轉軸外一點，沿 $z$ 方向** [▶ 1:18:17](https://youtu.be/bwIc4CgAJ2Y?t=4697)：取平行 $xy$ 平面的扇形環 $\Omega$（半徑 $r$ 到 $r+\Delta r$、角 $\theta$ 到 $\theta+\Delta\theta$）。

1. 面積 $|\Omega|=\left(r+\frac12\Delta r\right)\Delta r\,\Delta\theta$。 [▶ 1:20:57](https://youtu.be/bwIc4CgAJ2Y?t=4857)
2. 兩條徑向邊上速度垂直於邊，$\mathbf F\cdot\mathbf T=0$。 [▶ 1:22:35](https://youtu.be/bwIc4CgAJ2Y?t=4955)
3. 外弧：$\mathbf F\cdot\mathbf T=(r+\Delta r)\omega$，$ds=(r+\Delta r)d\theta$，積分 $(r+\Delta r)^2\omega\Delta\theta$；內弧方向相反：$-r^2\omega\Delta\theta$。 [▶ 1:24:16](https://youtu.be/bwIc4CgAJ2Y?t=5056)
4. $$\frac{\left[(r+\Delta r)^2-r^2\right]\omega\Delta\theta}{\left(r+\frac12\Delta r\right)\Delta r\,\Delta\theta}=\frac{(2r+\Delta r)\omega}{r+\frac12\Delta r}=2\omega .$$ [▶ 1:29:22](https://youtu.be/bwIc4CgAJ2Y?t=5362)

所以轉軸上、轉軸外，沿軸方向的旋度都是 $2\omega$。

**直接算 curl** [▶ 1:29:53](https://youtu.be/bwIc4CgAJ2Y?t=5393)：$\operatorname{curl}\,\omega(-y,x,0)=(0,0,2\omega)$。【口頭】算出這個，前面兩個就不用算了；故意大費周章，是要從循環量的定義去做。

---

## 8. div curl = 0 與反問題

[▶ 1:32:07](https://youtu.be/bwIc4CgAJ2Y?t=5527)

**$\operatorname{div}\operatorname{curl}\mathbf F=0$**（$\mathbf F\in C^2$）：
$$
\partial_x(R_y-Q_z)+\partial_y(P_z-R_x)+\partial_z(Q_x-P_y)=0,
$$
$R_{yx}$ 與 $R_{xy}$、$Q_{zx}$ 與 $Q_{xz}$、$P_{zy}$ 與 $P_{yz}$ 兩兩消掉。 [▶ 1:33:13](https://youtu.be/bwIc4CgAJ2Y?t=5593)

**反問題** [▶ 1:34:18](https://youtu.be/bwIc4CgAJ2Y?t=5658)：$\mathbf V=(A,B,C)$ 滿足 $\operatorname{div}\mathbf V=0$，是否存在 $\mathbf F=(P,Q,R)$ 使 $\operatorname{curl}\mathbf F=\mathbf V$？
$$
R_y-Q_z=A,\qquad P_z-R_x=B,\qquad Q_x-P_y=C .
$$
【口頭】你猜猜看——是對的。碰到複雜問題就把它簡單化：讓 $R$ 缺席，找 $\mathbf F=(P,Q,0)$。這本來是習題，這裡只做一個例子，方法就在裡面。 [▶ 1:37:32](https://youtu.be/bwIc4CgAJ2Y?t=5852)

> ⚠️ 待確認：以下**不是逐字稿內容**，是背景說明：「$\operatorname{div}\mathbf V=0$ ⇒ 存在 $\mathbf F$ 使 $\operatorname{curl}\mathbf F=\mathbf V$」需要領域的條件（例如整個 $\mathbb R^3$ 或星形領域）；逐字稿沒有談條件。

**例** [▶ 1:38:02](https://youtu.be/bwIc4CgAJ2Y?t=5882)：$\mathbf V=(x-y,\ y-z,\ x+y-2z)$，$\operatorname{div}\mathbf V=1+1-2=0$。找 $\mathbf F=(P,Q,0)$：

1. $-Q_z=x-y$ ⇒ $Q=-xz+yz+g(x,y)$。 [▶ 1:39:39](https://youtu.be/bwIc4CgAJ2Y?t=5979)
2. $P_z=y-z$ ⇒ $P=yz-\frac12z^2+f(x,y)$。
3. $Q_x-P_y=(-z+g_x)-(z+f_y)=-2z+g_x-f_y$，要等於 $x+y-2z$ ⇒ $g_x-f_y=x+y$。 [▶ 1:41:56](https://youtu.be/bwIc4CgAJ2Y?t=6116)
4. 這種函數一大堆，例如 $g=\frac{x^2}2$、$f=-\frac{y^2}2$。

> ⚠️ 逐字稿缺字：[▶ 1:41:26](https://youtu.be/bwIc4CgAJ2Y?t=6086) 學生指出 $Q$ 的式子寫錯（$+yz$ 而不是 $+xy$），老師：「你講得沒錯，我是缺氧。」[▶ 1:43:01](https://youtu.be/bwIc4CgAJ2Y?t=6181) 字幕說取「$g=xy$、$f=-xy$」，這樣 $g_x-f_y=y+x$，也成立。上面另舉的 $g=\frac{x^2}2,f=-\frac{y^2}2$ 是**推論**，同樣滿足 $g_x-f_y=x+y$。

---

## 9. 一頁速查表

- **均曲率**：$H=\frac{\kappa_1+\kappa_2}2$ = 任兩垂直方向曲率的平均（Euler formula）。
- **循環量** $\oint\mathbf F\cdot\mathbf T\,ds=\oint P\,dx+Q\,dy+R\,dz$。
- **旋度（沿 $\mathbf n$）** $=\lim\frac1{|D|}\oint_{\partial D}\mathbf F\cdot\mathbf T\,ds$，$D\perp\mathbf n$。
- **curl** $=(R_y-Q_z,\ P_z-R_x,\ Q_x-P_y)$；沿 $z$ 軸那一個由 Green 定理 + 均值定理得到。
- **定理 12-2** 沿 $\mathbf n$ 的旋度 $=\operatorname{curl}\mathbf F\cdot\mathbf n$。關鍵：$z=z(x,y)$，$dS\cos\alpha=-z_xdxdy$、$dS\cos\beta=-z_ydxdy$、$dS\cos\gamma=dxdy$，三項分別用 Green + 連鎖律。
- **Stokes** $\iint_S\operatorname{curl}\mathbf F\cdot\mathbf n\,dS=\oint_{\partial S}\mathbf F\cdot\mathbf T\,ds$（形上觀：旋度 = 循環量對面元微分）。
- **陀螺** $\mathbf F=\omega(-y,x,0)$，$\operatorname{curl}\mathbf F=(0,0,2\omega)$，軸上軸外都是 $2\omega$。
- **div curl = 0**（混合偏導兩兩消去）；反問題可令 $R=0$ 逐一積分。

---

## 10. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 二維 Stokes = Green = 二維散度 | 第 51 集已提 |
| 函數列、一致收斂（新一章） | 第 54 集起 |
| 積分號下微分 | 第 58 集 |

---

## 附：本集一句話總結

> **旋度是「循環量除以面積取極限」，三個座標方向的旋度組成 $\operatorname{curl}\mathbf F$，任一方向的旋度就是 $\operatorname{curl}\mathbf F\cdot\mathbf n$（用 Green 定理一項一項證）；旋度是循環量對面元的微分，所以積分還原成邊界循環量——Stokes 定理。陀螺的速度場旋度處處是 $2\omega$；$\operatorname{div}\operatorname{curl}=0$。**

---

## ⚠️ 待確認清單

1. [▶ 1:34:18](https://youtu.be/bwIc4CgAJ2Y?t=5658) div $\mathbf V=0$ ⇒ $\mathbf V=\operatorname{curl}\mathbf F$ 的領域條件，逐字稿沒談。
2. 上課日期：逐字稿和講義都沒寫。

---

*筆記依據陳金次教授「高等微積分」單元 53 錄影逐字稿（whisper large-v3-turbo，1:43:31）與講義 `49_講義_曲面面積、形上觀微積分基本定理(1).pdf` 整理。*
