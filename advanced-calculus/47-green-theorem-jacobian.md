---
course: 高等微積分（臺大數學系，101 學年度）
episode: 47
lecture: 單元 47
date: 待補
video: https://youtu.be/fm1Dpqcax2U
notes: 講義 `43_講義_再談積分－ Riemann 積分與 Darboux 積分(1).pdf`（第十一章）§11.9 d Green's 定理（定理 11-15，一般領域、逆時向的意義）；§11.10 坐標變換 a 面元間的放大率（定義 11-4 Jacobian）、b 定理 11-16、c 定理 11-17 與 Lemma 11-4 的敘述、工具 1–3 pp. 36–47
---

# 第 47 集 · 單元 47：Green 定理與 Jacobian [▶ 影片](https://youtu.be/fm1Dpqcax2U)

← 上一集：[46](46-fubini-arc-length-green.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[48](48-change-of-variables-area-preserving.md) →

> **課程**：高等微積分（Advanced Calculus），臺大數學系，NTU OCW 101 學年度 — 第 47 集
> **講者**：陳金次教授
> **來源**：YouTube 錄影逐字稿（1:35:22，whisper large-v3-turbo）＋ 講義 `43_講義_再談積分－ Riemann 積分與 Darboux 積分(1).pdf` pp. 36–47
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【講義補充】` 講義有、課堂沒講
> - `⚠️ 逐字稿缺字` 字幕聽錯；寫出原字幕和修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：本集字幕品質差，多段只剩亂碼（例如 [▶ 26:21](https://youtu.be/fm1Dpqcax2U?t=1581) 起一串百分比、[▶ 33:44](https://youtu.be/fm1Dpqcax2U?t=2024)「右看看加上右…」），計算過程依講義 §11.10 補齊。常見誤聽：「piecewise smooth」聽成「Pacewise」，「領域」聽成「凝率／揉麵的」，「Green 定理」聽成「紅蜜蓋／bring steam／Greenstein／Greece In」，「線積分」聽成「現積分／限季溫／獻祭分／現金」，「逆時向」聽成「逆時項」，「Jacobian」聽成「甲鋼病／甲殼兵／Jakobium／Jagorium／Jacobean」，「線元／面元／體元」聽成「線圓／面園／密輪圓／體源」，「放大率」聽成「放大力」，「映射 $T$」聽成「雞／MOMIDA」，「正負號」聽成「正乎／正入法／振爐」，「Divergence 定理」照用，「Stokes 定理」聽成「Store定理」，「行列式」照用，「平行六面體」照用，「uniform」照用，「Riemann sum」聽成「Lumen sum／零門上」，「Lemma」聽成「例碼」。逐字稿中「请不吝点赞…」「感谢观看」是字幕雜訊，略去。以下一律用正確的字。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. Green 定理：一般領域](#1-green-定理一般領域)
- [2. 逆時向的真正意思](#2-逆時向的真正意思)
- [3. 面積公式](#3-面積公式)
- [4. 單變數的變數變換：線元的放大率](#4-單變數的變數變換線元的放大率)
- [5. 面元的放大率：Jacobian](#5-面元的放大率jacobian)
- [6. 定理 11-16：二維座標變換公式](#6-定理-11-16二維座標變換公式)
- [7. $n$ 維：預告與工具](#7-n-維預告與工具)
- [8. 一頁速查表](#8-一頁速查表)
- [9. 與後續集數的連結](#9-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 講義 |
|---|---|---|
| Green：一般領域 | [▶ 00:30](https://youtu.be/fm1Dpqcax2U?t=30) | 定理 11-15 |
| 逆時向的意思 | [▶ 14:50](https://youtu.be/fm1Dpqcax2U?t=890) | Remark |
| 面積公式 | [▶ 16:53](https://youtu.be/fm1Dpqcax2U?t=1013) | — |
| 線元放大率 | [▶ 19:43](https://youtu.be/fm1Dpqcax2U?t=1183) | §11.10 b (i) |
| Jacobian | [▶ 23:35](https://youtu.be/fm1Dpqcax2U?t=1415) | §11.10 a |
| 定理 11-16 | [▶ 48:22](https://youtu.be/fm1Dpqcax2U?t=2902) | 定理 11-16 |
| $n$ 維 | [▶ 1:00:54](https://youtu.be/fm1Dpqcax2U?t=3654) | 定理 11-17、Lemma 11-4 |

---

## 1. Green 定理：一般領域

[▶ 00:30](https://youtu.be/fm1Dpqcax2U?t=30)

**條件複習**：$\partial\Omega$ piecewise smooth（線積分的 $dx$ 才有意義）；$P,Q\in C^1(\overline\Omega)$（右邊積分才存在）。

上次證的是「好領域」：對 $x$ 可表成上下兩函數、對 $y$ 可表成左右兩函數。

**情形 2：邊界含鉛直線段** [▶ 02:48](https://youtu.be/fm1Dpqcax2U?t=168)：例如 $\Omega=\{a\le x\le b,\ y_1(x)\le y\le y_2(x)\}$，左右兩邊是鉛直線段。

$$
\iint_\Omega(-P_y)\,dx\,dy=\int_a^b\left[P(x,y_1(x))-P(x,y_2(x))\right]dx=\int_{\gamma_1}P\,dx+\int_{\gamma_2}P\,dx ,
$$
$\gamma_1$ 是下邊界（左到右）、$\gamma_2$ 是上邊界（右到左）。鉛直線段上 $dx=0$，補上它們不影響 ⇒ 仍等於 $\oint_{\partial\Omega}P\,dx$。$Q$ 的部分不變，定理成立。 [▶ 06:40](https://youtu.be/fm1Dpqcax2U?t=400)（含水平線段同理。）

**情形 3：一般領域** [▶ 08:11](https://youtu.be/fm1Dpqcax2U?t=491)：把 $\Omega$ 切成 $\Omega_1,\dots,\Omega_k$，每塊滿足前面的條件。各塊用 Green 定理後相加：
- 右邊：面積分加起來就是 $\iint_\Omega$；
- 左邊：每塊沿自己的邊界逆時向積；內部的切割線被兩塊各走一次、方向相反，互相抵消，只剩 $\partial\Omega$。 [▶ 12:47](https://youtu.be/fm1Dpqcax2U?t=767)

**中間有洞** [▶ 13:17](https://youtu.be/fm1Dpqcax2U?t=797)：一樣切成幾塊，內部線積分互相抵消，定理成立。

---

## 2. 逆時向的真正意思

[▶ 14:50](https://youtu.be/fm1Dpqcax2U?t=890)

【口頭】「線積分是逆時向」這句話要修正。精確的說法：把 $\Omega$ 想成一座海島，你沿水而行，**陸地永遠在你左邊**，你走的方向就是積分方向。沿海岸走是逆時針；島中間有湖，沿湖而行時陸地在左邊，就要**順時針**走。 [▶ 15:21](https://youtu.be/fm1Dpqcax2U?t=921)

---

## 3. 面積公式

[▶ 16:53](https://youtu.be/fm1Dpqcax2U?t=1013)

Green 定理的重要推論：取 $P=-y$、$Q=x$，$Q_x-P_y=1-(-1)=2$：
$$
|\Omega|=\frac12\oint_{\partial\Omega}x\,dy-y\,dx .
$$
[▶ 18:27](https://youtu.be/fm1Dpqcax2U?t=1107)

---

## 4. 單變數的變數變換：線元的放大率

[▶ 19:43](https://youtu.be/fm1Dpqcax2U?t=1183)

$\int_a^bf(x)\,dx$，換變數 $x=x(t)$，$a=x(\alpha)$、$b=x(\beta)$：
$$
\int_a^bf(x)\,dx=\int_\alpha^\beta f(x(t))\,x'(t)\,dt .
$$
$dx$ 是 $x$ 軸上的線元，$dt$ 是 $t$ 軸上的線元；$x'(t)=\lim\frac{\Delta x}{\Delta t}$ 是**線元間的放大率**。不能只乘 $dt$，要乘上放大率。 [▶ 22:27](https://youtu.be/fm1Dpqcax2U?t=1347)

---

## 5. 面元的放大率：Jacobian

[▶ 23:35](https://youtu.be/fm1Dpqcax2U?t=1415)

**動機** [▶ 24:05](https://youtu.be/fm1Dpqcax2U?t=1445)：$\Omega$ 長得奇奇怪怪，$\iint_\Omega f\,dx\,dy$ 難算；換座標 $x=x(u,v)$、$y=y(u,v)$ 後，在 $uv$ 平面上變成好算的領域 $D$（例如方塊）。$du\,dv$ 前面也要乘上**面元間的放大率**。

**求放大率** [▶ 27:25](https://youtu.be/fm1Dpqcax2U?t=1645)：$T:(u,v)\mapsto(x,y)$，$x,y\in C^1$，$T(u_0,v_0)=(x_0,y_0)$。在 $(u_0,v_0)$ 附近取一個適當的領域 $D$（「不要自找麻煩，畫一個圓盤就好」），映到 $T(D)$。放大率 = $\lim_{D\to(u_0,v_0)}\frac{|T(D)|}{|D|}$。 [▶ 28:35](https://youtu.be/fm1Dpqcax2U?t=1715)

**計算**（用 Green 定理）[▶ 30:42](https://youtu.be/fm1Dpqcax2U?t=1842)：設 $\partial D:(u(t),v(t))$，$\alpha\le t\le\beta$。

1. 面積公式：
$$
|T(D)|=\frac12\oint_{\partial T(D)}x\,dy-y\,dx=\frac12\int_\alpha^\beta\left[x(y_uu'+y_vv')-y(x_uu'+x_vv')\right]dt .
$$
2. 拉到 $uv$ 平面上的線積分： [▶ 34:49](https://youtu.be/fm1Dpqcax2U?t=2089)
$$
=\pm\frac12\oint_{\partial D}\underbrace{(xy_u-yx_u)}_{P}\,du+\underbrace{(xy_v-yx_v)}_{Q}\,dv .
$$
   【口頭】[▶ 36:25](https://youtu.be/fm1Dpqcax2U?t=2185) 規定的線積分是逆時向；但從 $xy$ 平面拉過來，$uv$ 平面上的方向可能是順也可能是逆，所以加上 $\pm$ 號調整（逆取正、順取負）。
3. 再用 Green 定理，算一算（交叉項 $xy_{uv}$、$yx_{uv}$ 消掉）： [▶ 38:02](https://youtu.be/fm1Dpqcax2U?t=2282)
$$
Q_u-P_v=2(x_uy_v-x_vy_u)\quad\Rightarrow\quad|T(D)|=\pm\iint_D(x_uy_v-x_vy_u)\,du\,dv .
$$
4. 若 $x_uy_v-x_vy_u\ne0$ 在 $D$ 上，連續 ⇒ 恆正或恆負 ⇒ [▶ 42:29](https://youtu.be/fm1Dpqcax2U?t=2549)
$$
|T(D)|=\iint_D|x_uy_v-x_vy_u|\,du\,dv,\qquad\lim_{D\to(u_0,v_0)}\frac{|T(D)|}{|D|}=\left|\det\begin{pmatrix}x_u&x_v\\y_u&y_v\end{pmatrix}\right|_{(u_0,v_0)} .
$$

**定義 11-4** [▶ 44:27](https://youtu.be/fm1Dpqcax2U?t=2667)：
$$
J_T(u,v)=\frac{\partial(x,y)}{\partial(u,v)}=\begin{vmatrix}x_u&x_v\\y_u&y_v\end{vmatrix}
$$
稱為此座標變換的 **Jacobian**；$|J_T|$ 是面元間的放大率，$dx\,dy=\left|\frac{\partial(x,y)}{\partial(u,v)}\right|du\,dv$。 [▶ 46:02](https://youtu.be/fm1Dpqcax2U?t=2762)

---

## 6. 定理 11-16：二維座標變換公式

[▶ 46:34](https://youtu.be/fm1Dpqcax2U?t=2794)

由 Jacobian 的意義可以猜出：
$$
\iint_\Omega f(x,y)\,dx\,dy=\iint_Df(x(u,v),y(u,v))\left|\frac{\partial(x,y)}{\partial(u,v)}\right|du\,dv .
$$
【口頭】[▶ 47:12](https://youtu.be/fm1Dpqcax2U?t=2832) 應該歸應該。天馬行空、兩腳沒有著地，力從何來？只能看、不中用，還是要證明。

**定理 11-16**：$\Omega$、$D$ 邊界 piecewise smooth，$T:D\to\Omega$ 一對一、映成，$x,y\in C^1$，$J_T\ne0$ 在 $D$ 上 ⇒ 上式成立。

**證明（$f\ge0$）** [▶ 48:54](https://youtu.be/fm1Dpqcax2U?t=2934)：

1. 取 $Q$ 使 $Q_x=f$、$P=0$。Green：$\iint_\Omega f=\oint_{\partial\Omega}Q\,dy$。
2. 設 $\partial D:(u(t),v(t))$。$dy=y_u\,du+y_v\,dv$： [▶ 51:02](https://youtu.be/fm1Dpqcax2U?t=3062)
$$
\oint_{\partial\Omega}Q\,dy=\pm\oint_{\partial D}Qy_u\,du+Qy_v\,dv=\pm\iint_D\left[(Qy_v)_u-(Qy_u)_v\right]du\,dv .
$$
   【口頭】$J\ne0$ 這個條件在這裡就要用上。
3. 算一算（$Qy_{uv}$ 消掉，chain rule $Q_u=Q_xx_u+Q_yy_u$）： [▶ 54:20](https://youtu.be/fm1Dpqcax2U?t=3260)
$$
(Qy_v)_u-(Qy_u)_v=Q_uy_v-Q_vy_u=Q_x(x_uy_v-x_vy_u)=f\cdot J_T .
$$
4. $\iint_\Omega f=\pm\iint_DfJ_T$。$J_T$ 恆正或恆負、$f\ge0$、左邊 $\ge0$ ⇒ 正負號正好讓它變成 $|J_T|$。 [▶ 58:26](https://youtu.be/fm1Dpqcax2U?t=3506)

【口頭】[▶ 1:00:14](https://youtu.be/fm1Dpqcax2U?t=3614) 極座標、球座標的例子微積分都學過，不花時間舉。

【講義補充】一般 $f$：$f=f^+-f^-$。

---

## 7. $n$ 維：預告與工具

[▶ 1:00:54](https://youtu.be/fm1Dpqcax2U?t=3654)

【口頭】$n$ 維座標變換也要乘 Jacobian（$n$ 維體元的放大率），但這在高微是一個浩大的工程。二維用 Green 定理：面積分 → 邊界線積分 → 拉到 $D$ 的邊界 → 再用 Green 變回面積分。三維可用 Divergence 定理把體積分化成表面積分，照樣做，但計算繁複。老師「覽遍群書」，採用一本 2005 年的書的講法，簡潔有力、很聰明。 [▶ 1:01:55](https://youtu.be/fm1Dpqcax2U?t=3715)

> ⚠️ 待確認：[▶ 1:04:31](https://youtu.be/fm1Dpqcax2U?t=3871) 書名逐字稿沒錄到；講義 Remark 寫「我參閱群書，最後採 J. Cooper」（講義 §11.7 另引 *Working Analysis*, Elsevier 2005）。

**線性代數的假設** [▶ 1:06:06](https://youtu.be/fm1Dpqcax2U?t=3966)：$2\times2$ 行列式的兩個 column $\mathbf a,\mathbf b$ 張出平行四邊形，面積 = $|\det|$；$3\times3$ 的三個 column 張出平行六面體，體積 = $|\det|$。

**定理 11-17（敘述）** [▶ 1:08:21](https://youtu.be/fm1Dpqcax2U?t=4101)：$g:D\subset\mathbb R^n_y\to\Omega\subset\mathbb R^n_x$，$C^1$、一對一，$\det Dg(y)\ne0$。
$$
\int_\Omega f(\mathbf x)\,d\mathbf x=\int_Df(g(\mathbf y))\,|\det Dg(\mathbf y)|\,d\mathbf y,\qquad Dg=\begin{pmatrix}D_1g_1&\cdots&D_ng_1\\\vdots&&\vdots\\D_1g_n&\cdots&D_ng_n\end{pmatrix}
$$
（Jacobian matrix，$D_jg_i=\partial g_i/\partial y_j$，第 $i$ 列是 $\nabla g_i$）。 [▶ 1:10:49](https://youtu.be/fm1Dpqcax2U?t=4249)

**工具**：

1. **$C^1$ ⇒ uniform 可微** [▶ 1:17:21](https://youtu.be/fm1Dpqcax2U?t=4641)：$f(\mathbf x+\Delta\mathbf x)=f(\mathbf x)+\nabla f(\mathbf x)\cdot\Delta\mathbf x+\varepsilon|\Delta\mathbf x|$，$f\in C^1$ 時 $\varepsilon\to0$ 對 $\mathbf x$ uniform。【口頭】把 $|\Delta\mathbf x|$ 除過去後那個函數連續，連續就均勻連續。 [▶ 1:20:08](https://youtu.be/fm1Dpqcax2U?t=4808)
2. **$Dh(0)=I$ 的映射** [▶ 1:21:17](https://youtu.be/fm1Dpqcax2U?t=4877)：$h\in C^1$、$h(0)=0$、$Dh(0)=I$ ⇒ $h(\mathbf x)=\mathbf x+R(\mathbf x)$，$R(\mathbf x)=o(|\mathbf x|)$ uniform。（每個分量 $h_i$ 在原點的線性部分只剩 $x_i$。）
3. **「幾乎是 Riemann sum」** [▶ 1:24:33](https://youtu.be/fm1Dpqcax2U?t=5073)：$\alpha,\beta$ 在 $[a,b]$ 連續 ⇒ $\sum\alpha(x_i)\beta(\xi_i)\Delta x_i\to\int_a^b\alpha\beta\,dx$（$\xi_i\in[x_{i-1},x_i]$）。理由：和 Riemann sum $\sum\alpha(x_i)\beta(x_i)\Delta x_i$ 差 $\le M\sum|\beta(\xi_i)-\beta(x_i)|\Delta x_i$，$\beta$ 均勻連續；和上次弧長公式的證法一樣。 [▶ 1:25:37](https://youtu.be/fm1Dpqcax2U?t=5137)

**Lemma 11-4（敘述，下次證）** [▶ 1:28:10](https://youtu.be/fm1Dpqcax2U?t=5290)：$G$ 開集，$g:G\to\mathbb R^n$ 為 $C^1$、一對一，$\det Dg\ne0$。給定 $\mathbf x_0\in G$，$A=Dg(\mathbf x_0)$。$\forall\varepsilon>0\,\exists\delta$，對以 $\mathbf x_0$ 為心、邊長 $<\delta$ 的 cube $K$：
$$
(1-\varepsilon)^n|\det A|\,\mathrm{Vol}(K)\le\mathrm{Vol}(g(K))\le(1+\varepsilon)^n|\det A|\,\mathrm{Vol}(K).
$$
【口頭】[▶ 1:32:58](https://youtu.be/fm1Dpqcax2U?t=5578) 這是估計 $y$-space 的一個 cube 映到 $x$-space 後的體積：用 cube 的體積乘上放大率 $|\det A|$，上下夾住。夾住之後，Riemann 積分的公式就出來了。

【講義補充】Lemma 11-4 的證明分 6 步：平移到原點、在原點正規化 $h=A^{-1}\tilde g$（$Dh(0)=I$）、線性逼近 $(1-\varepsilon)|\mathbf x|\le|h(\mathbf x)|\le(1+\varepsilon)|\mathbf x|$、$(1-\varepsilon)K\subset h(K)\subset(1+\varepsilon)K$、作用 $A$、取體積。

---

## 8. 一頁速查表

- **Green（一般領域）**：切成好領域，內部切割線方向相反抵消；有洞也成立。方向：陸地在左邊（外邊界逆時針、內邊界順時針）。
- **面積**：$|\Omega|=\frac12\oint x\,dy-y\,dx$。
- **線元放大率**：$\int f(x)dx=\int f(x(t))x'(t)dt$。
- **Jacobian**：$J=\frac{\partial(x,y)}{\partial(u,v)}=x_uy_v-x_vy_u$。推導：$|T(D)|=\frac12\oint x\,dy-y\,dx$ 拉到 $\partial D$，Green 得 $Q_u-P_v=2J$。
- **定理 11-16**：$\iint_\Omega f\,dx\,dy=\iint_Df\,|J|\,du\,dv$。關鍵：$Q_x=f$，$\oint Q\,dy=\pm\oint Qy_udu+Qy_vdv$，$(Qy_v)_u-(Qy_u)_v=Q_xJ=fJ$。
- **$n$ 維**：$\int_\Omega f=\int_Df\circ g\,|\det Dg|$；Lemma 11-4 用 $|\det A|\,\mathrm{Vol}(K)$ 的 $(1\pm\varepsilon)^n$ 倍夾住 $\mathrm{Vol}(g(K))$。

---

## 9. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| Lemma 11-4 的證明、定理 11-17 的證明 | 第 48 集 |
| 曲面面積（§11.11） | 第 48–49 集 |
| 隱函數定理、反函數定理（$\det Dg\ne0$） | 第 62 集起 |

---

## 附：本集一句話總結

> **Green 定理對一般領域也成立（切塊、內部邊界抵消；方向是「陸地在左邊」）；用它的面積公式把 $T(D)$ 的面積拉回 $uv$ 平面，算出面元放大率就是 Jacobian $x_uy_v-x_vy_u$，再用一次 Green 證出 $\iint f\,dx\,dy=\iint f|J|\,du\,dv$；$n$ 維則改走「小 cube 的體積被 $|\det A|$ 夾住」的路線。**

---

## ⚠️ 待確認清單

1. [▶ 1:04:31](https://youtu.be/fm1Dpqcax2U?t=3871) $n$ 維座標變換所依據的書名（講義寫 J. Cooper）。
2. 上課日期：逐字稿和講義都沒寫。

---

*筆記依據陳金次教授「高等微積分」單元 47 錄影逐字稿（whisper large-v3-turbo，1:35:22）與講義 `43_講義_再談積分－ Riemann 積分與 Darboux 積分(1).pdf` 整理。*
