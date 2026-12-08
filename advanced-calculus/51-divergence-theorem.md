---
course: 高等微積分（臺大數學系，101 學年度）
episode: 51
lecture: 單元 51
date: 待補
video: https://youtu.be/s9MY-luJnTk
notes: 講義 `49_講義_曲面面積、形上觀微積分基本定理(1).pdf`（第十二章）§12.4 淨流量與散度定理（A. R² 散度定理＝Green 定理；B. R³ 散度定理與證明；例 1 單位球面 ∫x⁴dS、例 2 調和函數的球均定理、例 3 熱傳導方程式）
---

# 第 51 集 · 單元 51：散度定理 [▶ 影片](https://youtu.be/s9MY-luJnTk)

← 上一集：[50](50-gauss-curvature-mean-curvature.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[52](52-capillary-surfaces.md) →

> **課程**：高等微積分（Advanced Calculus），臺大數學系，NTU OCW 101 學年度 — 第 51 集
> **講者**：陳金次教授
> **來源**：YouTube 錄影逐字稿（1:47:27，whisper large-v3-turbo）＋ 講義 `49_講義_曲面面積、形上觀微積分基本定理(1).pdf` §12.4
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【講義補充】` 講義有、課堂沒講
> - `⚠️ 逐字稿缺字` 字幕聽錯；寫出原字幕和修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：「散度定理」聽成「三度定理／散路定理／善路定理」，「淨流量」聽成「靜瘤量／靜靈量／徑流量」，「法向量」聽成「法項量／滑向量」，「面元」聽成「面圓／面緣／服務員」，「體元」聽成「體圓／體源」，「線元」聽成「線源」，「mean value theorem」聽成「min bariturium／mean variation」，「$\xi,\eta,\zeta$」聽成「可惜／E打／Eda」，「Green 定理」聽成「Grins／Greens」，「Stokes 定理」聽成「Stock 定理」，「調和函數」聽成「喬爾函數／調額函數／調二函數」，「球均性質」聽成「求均性／求君性質／求菌性質／球菌性質」，「Laplacian」聽成「Plus in／那巴薪」，「熱傳導方程式」聽成「熱傳道方程式／熱傳導方生式」，「偏微分方程」聽成「偏緣方程／片方程／文方程」，「拋物型」聽成「泡物形」，「虎克定律」聽成「輔課定律」，「振幅」聽成「正如／震乳」，「鼓皮」聽成「骨皮／鼓鼻」，「丘成桐」聽成「秋成童／邱成龍」，「Calabi conjecture」聽成「KLABICONJECT」，「密度」聽成「Density」照用，「比熱」照用。逐字稿中「字幕志愿者 李宗盛」「谢谢观看」「細 photon 기분 Wiedersehen」是字幕雜訊，略去。以下一律用正確的字。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 散度定理的形上觀（二維、三維）](#1-散度定理的形上觀二維三維)
- [2. 二維：直角座標下的散度](#2-二維直角座標下的散度)
- [3. 二維散度定理就是 Green 定理](#3-二維散度定理就是-green-定理)
- [4. 三維：直角座標下的散度](#4-三維直角座標下的散度)
- [5. 三維散度定理的證明](#5-三維散度定理的證明)
- [6. 例 1：單位球面上的 ∫x⁴ dS](#6-例-1單位球面上的-x⁴-ds)
- [7. 例 2：調和函數的球均性質](#7-例-2調和函數的球均性質)
- [8. 偏微分方程的三種型](#8-偏微分方程的三種型)
- [9. 例 3：熱傳導方程式的推導](#9-例-3熱傳導方程式的推導)
- [10. 一頁速查表](#10-一頁速查表)
- [11. 與後續集數的連結](#11-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 講義 |
|---|---|---|
| 形上觀複習 | [▶ 00:00](https://youtu.be/s9MY-luJnTk?t=0) | §12.4 c |
| 二維散度 | [▶ 06:55](https://youtu.be/s9MY-luJnTk?t=415) | §12.4 A |
| ＝Green 定理 | [▶ 19:18](https://youtu.be/s9MY-luJnTk?t=1158) | 定理 12-3 |
| 三維散度 | [▶ 27:16](https://youtu.be/s9MY-luJnTk?t=1636) | §12.4 B |
| 證明 | [▶ 43:00](https://youtu.be/s9MY-luJnTk?t=2580) | 定理 12-4 |
| 例 1 | [▶ 56:51](https://youtu.be/s9MY-luJnTk?t=3411) | 例 1 |
| 例 2 球均 | [▶ 1:07:42](https://youtu.be/s9MY-luJnTk?t=4062) | 例 2 |
| PDE 三型 | [▶ 1:28:56](https://youtu.be/s9MY-luJnTk?t=5336) | — |
| 例 3 熱傳導 | [▶ 1:24:50](https://youtu.be/s9MY-luJnTk?t=5090) | 例 3 |

---

## 1. 散度定理的形上觀（二維、三維）

[▶ 00:00](https://youtu.be/s9MY-luJnTk?t=0)

複習：$\Omega$ 的邊界上取朝外單位法向量 $\mathbf n$，$\mathbf V\cdot\mathbf n\,dS$ 是從面元 $dS$ 流出的量，沿 $\partial D$ 積分是**淨流量**。

- 三維：$\operatorname{div}\mathbf V(\mathbf x_0)=\lim_{D\to\mathbf x_0}\frac1{|D|}\iint_{\partial D}\mathbf V\cdot\mathbf n\,dS$（除以體積）。 [▶ 01:33](https://youtu.be/s9MY-luJnTk?t=93)
- 二維：一樣，$\partial D$ 上用線元 $ds$，除以面積。 [▶ 02:05](https://youtu.be/s9MY-luJnTk?t=125)

散度 = 淨流量對面積（體積）微分 ⇒ 形上觀：
$$
\iint_\Omega\operatorname{div}\mathbf V\,dx\,dy=\oint_{\partial\Omega}\mathbf V\cdot\mathbf n\,ds,\qquad\iiint_\Omega\operatorname{div}\mathbf V\,dV=\iint_{\partial\Omega}\mathbf V\cdot\mathbf n\,dS .
$$
[▶ 03:40](https://youtu.be/s9MY-luJnTk?t=220) 應該有這個定理；但還是要把它推導出來。 [▶ 06:23](https://youtu.be/s9MY-luJnTk?t=383)

---

## 2. 二維：直角座標下的散度

[▶ 06:55](https://youtu.be/s9MY-luJnTk?t=415)

$\mathbf V=(A,B)$，$A,B\in C^1$，$\mathbf x_0=(x_0,y_0)$。取正方形 $D=[x_0-h,x_0+h]\times[y_0-h,y_0+h]$。 [▶ 09:12](https://youtu.be/s9MY-luJnTk?t=552)

1. 淨流量分成左右兩邊（第 1 項）＋上下兩邊（第 2 項）。 [▶ 10:55](https://youtu.be/s9MY-luJnTk?t=655)
2. 右邊 $\mathbf n=(1,0)$、左邊 $\mathbf n=(-1,0)$，$\mathbf V\cdot\mathbf n=\pm A$： [▶ 12:52](https://youtu.be/s9MY-luJnTk?t=772)
$$
(1)=\int_{y_0-h}^{y_0+h}\left[A(x_0+h,y)-A(x_0-h,y)\right]dy .
$$
3. 積分形式均值定理：$=\left[A(x_0+h,\eta)-A(x_0-h,\eta)\right]\cdot2h$；再用微分形式均值定理：$=A_x(\xi,\eta)\cdot(2h)^2$。 [▶ 14:34](https://youtu.be/s9MY-luJnTk?t=874)
4. 除以面積 $(2h)^2$：$\to A_x(x_0,y_0)$（$A\in C^1$）。同理 $(2)/|D|\to B_y(x_0,y_0)$。 [▶ 16:44](https://youtu.be/s9MY-luJnTk?t=1004)

$$
\operatorname{div}\mathbf V=A_x+B_y .
$$
[▶ 18:32](https://youtu.be/s9MY-luJnTk?t=1112)

> ⚠️ 逐字稿缺字：[▶ 16:44](https://youtu.be/s9MY-luJnTk?t=1004) 字幕說面積是「兩倍的 $h$ 平方」，正方形邊長 $2h$，面積應為 $4h^2$；不影響極限。

---

## 3. 二維散度定理就是 Green 定理

[▶ 19:18](https://youtu.be/s9MY-luJnTk?t=1158)

**朝外法向量** [▶ 20:14](https://youtu.be/s9MY-luJnTk?t=1214)：$\partial\Omega:(x(t),y(t))$ 正向（逆時針），單位切向量 $\mathbf T=\frac{(x',y')}{\sqrt{x'^2+y'^2}}$，$ds=\sqrt{x'^2+y'^2}\,dt$，所以 $\mathbf T\,ds=(dx,dy)$。法向和它垂直：$(-dy,dx)$ 或 $(dy,-dx)$。切向在第一象限時朝外應指向第四象限，所以取 $\mathbf n\,ds=(dy,-dx)$。 [▶ 21:50](https://youtu.be/s9MY-luJnTk?t=1310)

**二維散度定理（定理 12-3）** [▶ 23:24](https://youtu.be/s9MY-luJnTk?t=1404)：
$$
\iint_\Omega(A_x+B_y)\,dx\,dy=\oint_{\partial\Omega}\mathbf V\cdot\mathbf n\,ds=\oint_{\partial\Omega}A\,dy-B\,dx .
$$

對照 **Green 定理** [▶ 24:32](https://youtu.be/s9MY-luJnTk?t=1472)：$\oint P\,dx+Q\,dy=\iint(Q_x-P_y)\,dx\,dy$。取 $P=-B$、$Q=A$ 兩式就一樣——**二維散度定理就是 Green 定理**。 [▶ 25:43](https://youtu.be/s9MY-luJnTk?t=1543) 【口頭】接下來介紹的二維 Stokes 定理也是 Green 定理，三個是同一件事。Green 定理已經證過，不再重複。 [▶ 27:16](https://youtu.be/s9MY-luJnTk?t=1636)

---

## 4. 三維：直角座標下的散度

[▶ 27:46](https://youtu.be/s9MY-luJnTk?t=1666)

$\mathbf V=(A,B,C)\in C^1$。取立方體 $D=[x_0\pm h]\times[y_0\pm h]\times[z_0\pm h]$，淨流量 = 上下 (1) ＋ 左右 (2) ＋ 前後 (3)。 [▶ 28:57](https://youtu.be/s9MY-luJnTk?t=1737)

1. 上面 $\mathbf n=(0,0,1)$、下面 $(0,0,-1)$：
$$
(1)=\iint_{D_{xy}}\left[C(x,y,z_0+h)-C(x,y,z_0-h)\right]dx\,dy .
$$
[▶ 32:50](https://youtu.be/s9MY-luJnTk?t=1970)
2. 積分形式均值定理 + 微分形式均值定理：$(1)=C_z(\xi,\eta,\zeta)\cdot2h\cdot(2h)^2$。除以體積 $(2h)^3$ → $C_z(\mathbf x_0)$。 [▶ 34:23](https://youtu.be/s9MY-luJnTk?t=2063)
3. 同理左右 → $B_y$，前後 → $A_x$。 [▶ 36:37](https://youtu.be/s9MY-luJnTk?t=2197)

$$
\operatorname{div}\mathbf V=A_x+B_y+C_z .
$$
[▶ 38:31](https://youtu.be/s9MY-luJnTk?t=2311)

**直角座標下的散度定理（定理 12-4）** [▶ 39:21](https://youtu.be/s9MY-luJnTk?t=2361)：$\mathbf n=(\cos\alpha,\cos\beta,\cos\gamma)$，
$$
\iiint_\Omega(A_x+B_y+C_z)\,dx\,dy\,dz=\iint_{\partial\Omega}(A\cos\alpha+B\cos\beta+C\cos\gamma)\,dS\qquad(\star)
$$
【口頭】有的書寫三個、兩個積分號，這裡都只寫一個；體元也可以寫 $dV$。 [▶ 40:22](https://youtu.be/s9MY-luJnTk?t=2422)

---

## 5. 三維散度定理的證明

[▶ 43:00](https://youtu.be/s9MY-luJnTk?t=2580)

形上觀寫出來的定理，邏輯上還是要嚴謹證明。

**投影關係** [▶ 44:05](https://youtu.be/s9MY-luJnTk?t=2645)：面元投影 $dS\cos\gamma=dx\,dy$、$dS\cos\beta=dz\,dx$、$dS\cos\alpha=dy\,dz$。

**只證 $C_z$ 那一項** [▶ 45:42](https://youtu.be/s9MY-luJnTk?t=2742)：設 $\Omega$ 上下兩片可寫成函數 $z=z_2(x,y)$（上）、$z=z_1(x,y)$（下），在 $xy$ 平面的投影為 $\Omega_{xy}$。

1. 微積分基本定理： [▶ 48:55](https://youtu.be/s9MY-luJnTk?t=2935)
$$
\iiint_\Omega C_z=\iint_{\Omega_{xy}}\int_{z_1}^{z_2}C_z\,dz\,dx\,dy=\iint_{\Omega_{xy}}\left[C(x,y,z_2)-C(x,y,z_1)\right]dx\,dy .
$$
2. 把 $dx\,dy$ 換成 $\cos\gamma\,dS$，這時 $\gamma$ 是**朝上**法向量的角。 [▶ 50:38](https://youtu.be/s9MY-luJnTk?t=3038)
3. 散度定理要的是**朝外**：上片朝外 = 朝上；下片朝外 = 朝下，差一個負號，正好吸收掉前面的減號。 [▶ 52:23](https://youtu.be/s9MY-luJnTk?t=3143) 所以
$$
\iiint_\Omega C_z\,dV=\iint_{\partial\Omega}C\cos\gamma\,dS .
$$
4. 同理（$\partial\Omega$ 對 $x$、$y$ 軸也可寫成兩個函數時）$\iiint B_y=\iint B\cos\beta\,dS$、$\iiint A_x=\iint A\cos\alpha\,dS$。相加得 $(\star)$。 [▶ 54:36](https://youtu.be/s9MY-luJnTk?t=3276)

**一般領域** [▶ 56:17](https://youtu.be/s9MY-luJnTk?t=3377)：邊界含水平或垂直的平面也 OK。一般領域就用水平、垂直平面把它切開，使每塊都能寫成函數形式，加起來（內部切面法向相反、互相抵消）。【口頭】這和 Green 定理的證明類似。

---

## 6. 例 1：單位球面上的 ∫x⁴ dS

[▶ 56:51](https://youtu.be/s9MY-luJnTk?t=3411)

**球座標**：$x=r\sin\varphi\cos\theta$、$y=r\sin\varphi\sin\theta$、$z=r\cos\varphi$；$dV=r^2\sin\varphi\,dr\,d\theta\,d\varphi$，球面面元 $dS=r^2\sin\varphi\,d\theta\,d\varphi$。 [▶ 57:23](https://youtu.be/s9MY-luJnTk?t=3443)

求 $I=\iint_Sx^4\,dS$，$S$ 為單位球面。

1. **直接算** [▶ 59:11](https://youtu.be/s9MY-luJnTk?t=3551)：$I=\int_0^{2\pi}\cos^4\theta\,d\theta\int_0^\pi\sin^5\varphi\,d\varphi$，用遞迴公式（分部積分）可以做，但比較累。
2. **直接用散度定理** [▶ 1:00:50](https://youtu.be/s9MY-luJnTk?t=3650)：$x^4=(x^3,0,0)\cdot(x,y,z)$，單位球面上 $\mathbf n=(x,y,z)$，所以 $I=\iiint_B3x^2\,dV$。積分降下來簡單一點，但沒有善用球的特性。
3. **用對稱** [▶ 1:03:00](https://youtu.be/s9MY-luJnTk?t=3780)：球沒有方向性，$\iint x^4=\iint y^4=\iint z^4$，所以 [▶ 1:04:04](https://youtu.be/s9MY-luJnTk?t=3844)
$$
I=\frac13\iint_S(x^3,y^3,z^3)\cdot(x,y,z)\,dS=\frac13\iiint_B3(x^2+y^2+z^2)\,dV=\int_0^1\!\!\int_0^{2\pi}\!\!\int_0^\pi r^4\sin\varphi\,d\varphi\,d\theta\,dr=\frac15\cdot2\pi\cdot2=\frac{4\pi}5 .
$$
[▶ 1:07:02](https://youtu.be/s9MY-luJnTk?t=4022)

> ⚠️ 逐字稿缺字：[▶ 1:06:17](https://youtu.be/s9MY-luJnTk?t=3977) 老師先說 $d\varphi$ 積分是 $\pi$，馬上更正為 $\int_0^\pi\sin\varphi\,d\varphi=2$。

---

## 7. 例 2：調和函數的球均性質

[▶ 1:07:42](https://youtu.be/s9MY-luJnTk?t=4062)

$\Delta u=u_{xx}+u_{yy}+u_{zz}=0$ 於開集 $\Omega$（$u$ 稱**調和函數**，harmonic）。$\overline{B_r(\mathbf x_0)}\subset\Omega$。

**球均性質** [▶ 1:09:26](https://youtu.be/s9MY-luJnTk?t=4166)：$u$ 在球面上的平均值等於球心的函數值：
$$
\frac{1}{4\pi r^2}\iint_{\partial B_r(\mathbf x_0)}u\,dS=u(\mathbf x_0).
$$
【口頭】這是調和函數非常重要的性質；反過來，**連續**函數若有球均性質就是調和函數。二維的圓均性質類似。 [▶ 1:11:08](https://youtu.be/s9MY-luJnTk?t=4268)

**證明** [▶ 1:11:43](https://youtu.be/s9MY-luJnTk?t=4303)：

1. 球座標，$dS=r^2\sin\varphi\,d\theta\,d\varphi$，$r^2$ 消掉，左邊變成
$$
I(r)=\frac1{4\pi}\int_0^\pi\!\!\int_0^{2\pi}u(x_0+r\sin\varphi\cos\theta,\ y_0+r\sin\varphi\sin\theta,\ z_0+r\cos\varphi)\sin\varphi\,d\theta\,d\varphi .
$$
2. 證 $I(r)$ 是常數：證 $I'(r)=0$。把導數搬進積分（$u\in C^2$ 所以 $C^1$，可以；這個定理後面才講）。 [▶ 1:15:29](https://youtu.be/s9MY-luJnTk?t=4529)
3. 連鎖律：$\frac{\partial}{\partial r}u=u_x x_r+u_y y_r+u_z z_r$，而 $(x_r,y_r,z_r)=(\sin\varphi\cos\theta,\sin\varphi\sin\theta,\cos\varphi)$ 正是朝外單位法向量 $\mathbf n$。 [▶ 1:17:04](https://youtu.be/s9MY-luJnTk?t=4624)
4. 乘除 $r^2$ 湊回面元：
$$
I'(r)=\frac1{4\pi r^2}\iint_{\partial B_r}\nabla u\cdot\mathbf n\,dS=\frac1{4\pi r^2}\iiint_{B_r}\operatorname{div}\nabla u\,dV=\frac1{4\pi r^2}\iiint_{B_r}\Delta u\,dV=0 .
$$
[▶ 1:21:06](https://youtu.be/s9MY-luJnTk?t=4866)
5. 所以 $I(r)\equiv k$。令 $r\to0$，$u$ 連續 ⇒ $I(r)\to u(\mathbf x_0)$，故 $k=u(\mathbf x_0)$。 [▶ 1:23:20](https://youtu.be/s9MY-luJnTk?t=5000)

---

## 8. 偏微分方程的三種型

[▶ 1:28:56](https://youtu.be/s9MY-luJnTk?t=5336)

【口頭】偏微分方程分三大支，像二次曲線一樣依 $b^2-4ac$ 分類，各有不同處理方法： [▶ 1:37:08](https://youtu.be/s9MY-luJnTk?t=5828)

| 型 | 例 | 判別 |
|---|---|---|
| 橢圓型 elliptic | Laplace 方程 $\Delta u=0$、最小曲面方程 | $b^2-4ac<0$ |
| 拋物型 parabolic | 熱傳導 $u_t=k\Delta u$ | $=0$ |
| 雙曲型 hyperbolic | 波動方程 | $>0$ |

- **波動方程** [▶ 1:31:12](https://youtu.be/s9MY-luJnTk?t=5472)：弦振動 $u_{tt}=k\,u_{xx}$（由 $F=ma$、虎克定律、張力）；鼓皮 $u_{tt}=k(u_{xx}+u_{yy})$；三維（地震）$u_{tt}=k(u_{xx}+u_{yy}+u_{zz})$。【口頭】真正的物理是 nonlinear 的，振幅很小時丟掉非線性項成為 linear，雖是近似模型但用起來很準（吉他、小提琴的弦、鼓皮）。 [▶ 1:33:54](https://youtu.be/s9MY-luJnTk?t=5634)
- **最小曲面方程（更正上次）** [▶ 1:36:03](https://youtu.be/s9MY-luJnTk?t=5763)：$u=u(x,y)$，
$$
(1+u_y^2)u_{xx}-2u_xu_yu_{xy}+(1+u_x^2)u_{yy}=0 .
$$

> ⚠️ 逐字稿缺字：[▶ 1:36:03](https://youtu.be/s9MY-luJnTk?t=5763) 老師說「上次那個均曲率寫錯了」，改成上式。第 50 集筆記的 $H$ 公式是依講義寫的，分子和此式一致。

【口頭】[▶ 1:37:39](https://youtu.be/s9MY-luJnTk?t=5859) 研究幾何一定要熟橢圓型方程；好的幾何學家一定也是橢圓型 PDE 的專家。丘成桐解 Calabi conjecture，其實是把它化成橢圓型偏微分方程再解出來；他開創的學派大概就是 geometric analysis——把幾何問題化成橢圓型 PDE 處理。

---

## 9. 例 3：熱傳導方程式的推導

[▶ 1:24:50](https://youtu.be/s9MY-luJnTk?t=5090)

**物理假設** [▶ 1:24:50](https://youtu.be/s9MY-luJnTk?t=5090)：熱量從高溫傳到低溫，走捷徑——沿溫度的 gradient 方向；傳遞速率與 $|\nabla u|$ 成正比。$u(\mathbf x,t)$ 為均勻物體 $\Omega$ 內 $\mathbf x$ 點在 $t$ 時刻的溫度（$\nabla$ 只對 $\mathbf x$，不對 $t$）。 [▶ 1:27:08](https://youtu.be/s9MY-luJnTk?t=5228)

設 $\rho$ 密度、$s$ 比熱、$c$ 熱傳導係數（比例常數，和材質有關）。 [▶ 1:39:13](https://youtu.be/s9MY-luJnTk?t=5953)

1. 在 $\mathbf x_0$ 附近取領域 $D$。從 $t$ 到 $t+\Delta t$ 流進 $D$ 的熱量： [▶ 1:41:43](https://youtu.be/s9MY-luJnTk?t=6103)
$$
\int_t^{t+\Delta t}\iint_{\partial D}c\,\nabla u\cdot\mathbf n\,dS\,d\tau .
$$
2. 熱量守恆：流進的熱量讓溫度升高（$H=mst$）： [▶ 1:42:57](https://youtu.be/s9MY-luJnTk?t=6177)
$$
=\iiint_D\rho s\left[u(\mathbf x,t+\Delta t)-u(\mathbf x,t)\right]dV .
$$
3. 兩邊除以 $\Delta t$、令 $\Delta t\to0$；左邊用散度定理： [▶ 1:44:13](https://youtu.be/s9MY-luJnTk?t=6253)
$$
\iiint_Dc\,\Delta u\,dV=\iiint_D\rho s\,u_t\,dV .
$$
4. 除以 $|D|$、令 $D\to\mathbf x_0$： [▶ 1:46:14](https://youtu.be/s9MY-luJnTk?t=6374)
$$
u_t=k\,\Delta u,\qquad k=\frac{c}{\rho s}.
$$

> ⚠️ 逐字稿缺字：[▶ 1:45:13](https://youtu.be/s9MY-luJnTk?t=6313) 老師說板書少寫了一個積分符號（對 $\tau$ 的積分），上面已補。逐字稿最後的式子只寫到 $u_t=\Delta u$，常數 $k=\frac{c}{\rho s}$ 依前面的設定整理。

【講義補充】§12.4 例 4：毛細現象（Capillary phenomenon），課堂沒講。

---

## 10. 一頁速查表

- **散度**：$\operatorname{div}\mathbf V=\lim\frac{\text{淨流量}}{|D|}=A_x+B_y(+C_z)$。推導關鍵：方塊對邊相減，積分均值＋微分均值定理。
- **二維散度定理** $\iint(A_x+B_y)=\oint A\,dy-B\,dx$，$\mathbf n\,ds=(dy,-dx)$；取 $P=-B,Q=A$ 即 Green 定理。
- **三維散度定理** $\iiint(A_x+B_y+C_z)=\iint(A\cos\alpha+B\cos\beta+C\cos\gamma)dS$。關鍵：$\int_{z_1}^{z_2}C_z\,dz=C(z_2)-C(z_1)$，$dx\,dy=\pm\cos\gamma\,dS$，下片朝外法向朝下吸收負號。
- **例 1**：$\iint_{S^2}x^4\,dS=\frac13\iiint3r^2\,dV=\frac{4\pi}5$。
- **球均性質**：$\Delta u=0$ ⇒ $\frac1{4\pi r^2}\iint_{\partial B_r}u=u(\mathbf x_0)$。關鍵：$I'(r)=\frac1{4\pi r^2}\iint\partial_nu\,dS=\frac1{4\pi r^2}\iiint\Delta u=0$。
- **熱傳導**：$u_t=\frac c{\rho s}\Delta u$。關鍵：流入熱量（散度定理）= 溫升所需熱量，除以體積取極限。
- **PDE 三型**：橢圓（Laplace、最小曲面）、拋物（熱）、雙曲（波）。

---

## 11. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 旋度與 Stokes 定理（形上觀） | 第 52 集 |
| 積分號下微分（$I'(r)$ 搬進積分） | 第 58 集「微分與積分的變換」 |
| 二維散度 = Green = 二維 Stokes | 第 52 集 |

---

## 附：本集一句話總結

> **在小方塊上算淨流量、除以體積，得到直角座標的散度 $A_x+B_y+C_z$；二維散度定理就是 Green 定理，三維散度定理用「上片減下片」的微積分基本定理證明。應用：對稱性讓 $\iint x^4\,dS=\frac{4\pi}5$ 變簡單、調和函數的球均性質、以及熱傳導方程式 $u_t=k\Delta u$。**

---

## ⚠️ 待確認清單

1. 上課日期：逐字稿和講義都沒寫。

---

*筆記依據陳金次教授「高等微積分」單元 51 錄影逐字稿（whisper large-v3-turbo，1:47:27）與講義 `49_講義_曲面面積、形上觀微積分基本定理(1).pdf` 整理。*
