---
course: 高等微積分（臺大數學系，101 學年度）
episode: 46
lecture: 單元 46
date: 待補
video: https://youtu.be/FX84Lgh44KM
notes: 講義 `43_講義_再談積分－ Riemann 積分與 Darboux 積分(1).pdf`（第十一章）§11.7 Fubini 定理（定理 11-11 證明、例 1、定理 11-13 的想法）、§11.8 弧長公式、§11.9 線積分（線元、籬笆面積、功）、Green 定理（簡單領域） pp. 26–40
---

# 第 46 集 · 單元 46：Fubini 定理、弧長與 Green 定理 [▶ 影片](https://youtu.be/FX84Lgh44KM)

← 上一集：[45](45-bounded-variation-multiple-integrals.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[47](47-green-theorem-jacobian.md) →

> **課程**：高等微積分（Advanced Calculus），臺大數學系，NTU OCW 101 學年度 — 第 46 集
> **講者**：陳金次教授
> **來源**：YouTube 錄影逐字稿（1:40:11，whisper large-v3-turbo）＋ 講義 `43_講義_再談積分－ Riemann 積分與 Darboux 積分(1).pdf` pp. 26–40
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【Q&A】` 學生提問與回答
> - `【課堂討論】` 講者問、學生答
> - `【講義補充】` 講義有、課堂沒講
> - `⚠️ 逐字稿缺字` 字幕聽錯；寫出原字幕和修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：「Fubini」聽成「忽宾／伏面力／伏明率／弗密尼」，「integrable」聽成「indigrable」，「upper sum／lower sum」聽成「アップサム／ローサム／dorsum」，「微積分」聽成「維軍／維俊／粗位／粗維／處圍」，「弧長」聽成「浮長／幅長」，「弧元」聽成「幅圓」，「線元」聽成「線緣」，「質點」聽成「指點／支點」，「速率」聽成「數率」，「均值定理」聽成「均質定理／均質之領」，「$\xi_i$、$\eta_i$」聽成「可惜i／e的i／e打i」，「Riemann sum」聽成「Lumensan／Rimansum」，「均勻連續」照用，「Jacobian」聽成「Jacobean／Jacovin」，「放大率」聽成「放達率」，「築籬、籬高、籬笆」聽成「插黎巴／逐離高／離八」，「向量場」聽成「向量長」，「力場」聽成「立場」，「功」聽成「公」，「切向量」聽成「切相量／切項量」，「Green 定理」聽成「Greens定理／國雲式定理／軍事定理／Grinstein」，「逆時針」聽成「逆時項／逆時向」，「piecewise smooth」照用，「微積分基本定理」聽成「維俊基本定理」。逐字稿中「请不吝点赞…」「优优独播剧场」是字幕雜訊，略去。以下一律用正確的字。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. Fubini 定理：只要證 $f\ge0$](#1-fubini-定理只要證-fge0)
- [2. Fubini 定理的證明](#2-fubini-定理的證明)
- [3. 反例：條件不可略](#3-反例條件不可略)
- [4. 弧長：物理觀點與數學定義](#4-弧長物理觀點與數學定義)
- [5. 函數型與參數型的弧長公式](#5-函數型與參數型的弧長公式)
- [6. 線積分：籬笆面積與功](#6-線積分籬笆面積與功)
- [7. Green 定理](#7-green-定理)
- [8. 一頁速查表](#8-一頁速查表)
- [9. 與後續集數的連結](#9-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 講義 |
|---|---|---|
| Fubini：化到 $f^\pm$ | [▶ 01:00](https://youtu.be/FX84Lgh44KM?t=60) | §11.7 |
| Fubini 證明 | [▶ 06:53](https://youtu.be/FX84Lgh44KM?t=413) | 定理 11-11 |
| 反例 | [▶ 32:53](https://youtu.be/FX84Lgh44KM?t=1973) | 例 1 |
| 弧長 | [▶ 41:43](https://youtu.be/FX84Lgh44KM?t=2503) | §11.8 |
| 參數型弧長 | [▶ 53:04](https://youtu.be/FX84Lgh44KM?t=3184) | §11.8 (ii) |
| 座標變換預告、線積分 | [▶ 1:08:15](https://youtu.be/FX84Lgh44KM?t=4095) | §11.9 |
| Green 定理 | [▶ 1:23:15](https://youtu.be/FX84Lgh44KM?t=4995) | — |

---

## 1. Fubini 定理：只要證 $f\ge0$

[▶ 01:00](https://youtu.be/FX84Lgh44KM?t=60)

二維的積分可以化成單變數積分：先對 $x$ 積、再對 $y$ 積，或反過來。

【口頭】[▶ 01:31](https://youtu.be/FX84Lgh44KM?t=91) 這個定理只要證 $f\ge0$ 的情形（A），一般情形（B）自然成立。

**由 A 推 B** [▶ 02:03](https://youtu.be/FX84Lgh44KM?t=123)：$f=f^+-f^-$。$\int|f|<\infty$ ⇒ $\int f^+$、$\int f^-$ 都有限。對 $f^\pm$ 用 A：
$$
\iint f\,dx\,dy=\iint f^+-\iint f^-=\int_a^b\!\!\int_c^df^+\,dy\,dx-\int_a^b\!\!\int_c^df^-\,dy\,dx=\int_a^b\!\!\int_c^df\,dy\,dx .
$$
[▶ 05:16](https://youtu.be/FX84Lgh44KM?t=316)

---

## 2. Fubini 定理的證明

[▶ 06:53](https://youtu.be/FX84Lgh44KM?t=413)

**要證**：$f$ 在 $R=[a,b]\times[c,d]$ 上可積，$\varphi(x)=\int_c^df(x,y)\,dy$ 存在，則
$$
\iint_Rf\,dx\,dy=\int_a^b\varphi(x)\,dx .
$$
（另一個順序同理。）

1. $P_x:a=x_0<\cdots<x_n=b$，$P_y:c=y_0<\cdots<y_m=d$，$Q_{ij}=[x_{i-1},x_i]\times[y_{j-1},y_j]$。 [▶ 08:33](https://youtu.be/FX84Lgh44KM?t=513)
2. $m_{ij}=\inf_{Q_{ij}}f$、$M_{ij}=\sup_{Q_{ij}}f$；固定 $x$，$m_j(x)=\inf_{[y_{j-1},y_j]}f(x,\cdot)$、$M_j(x)=\sup$。 [▶ 10:19](https://youtu.be/FX84Lgh44KM?t=619)
3. 圖：$m_j(x)$ 是在一條直線段上看 $f$ 的 inf，$m_{ij}$ 是在整個方塊上看，所以 [▶ 13:57](https://youtu.be/FX84Lgh44KM?t=837)
$$
m_{ij}\le m_j(x)\le M_j(x)\le M_{ij},\qquad x\in[x_{i-1},x_i].
$$
4. 對 $y$ 積分（每一段取 inf、sup 乘寬度）： [▶ 15:52](https://youtu.be/FX84Lgh44KM?t=952)
$$
\sum_jm_{ij}\Delta y_j\le\sum_jm_j(x)\Delta y_j\le\varphi(x)\le\sum_jM_j(x)\Delta y_j\le\sum_jM_{ij}\Delta y_j .
$$
5. 令 $n_i=\inf_{[x_{i-1},x_i]}\varphi$、$N_i=\sup_{[x_{i-1},x_i]}\varphi$。上式對所有 $x\in[x_{i-1},x_i]$ 成立，取 inf、sup： [▶ 20:28](https://youtu.be/FX84Lgh44KM?t=1228)
$$
\sum_jm_{ij}\Delta y_j\le n_i\le N_i\le\sum_jM_{ij}\Delta y_j .
$$
6. 乘 $\Delta x_i$、對 $i$ 加總： [▶ 22:43](https://youtu.be/FX84Lgh44KM?t=1363)
$$
L(P,f)=\sum_{i,j}m_{ij}\Delta x_i\Delta y_j\le L(P_x,\varphi)\le U(P_x,\varphi)\le\sum_{i,j}M_{ij}\Delta x_i\Delta y_j=U(P,f),
$$
   $P=P_x\times P_y$。中間是 $\varphi$ 的 lower / upper sum，兩端是二維積分的 lower / upper sum。 [▶ 23:52](https://youtu.be/FX84Lgh44KM?t=1432)
7. 對一切分割成立，左邊取 sup、右邊取 inf；$f$ 可積 ⇒ 兩端相等 ⇒ $\varphi$ 可積且 $\int_a^b\varphi=\iint_Rf$。 $\square$ [▶ 29:29](https://youtu.be/FX84Lgh44KM?t=1769)

> ⚠️ 逐字稿缺字：開頭 [▶ 01:31](https://youtu.be/FX84Lgh44KM?t=91) 老師說「只要證 A（$f\ge0$）」，但上面的證明其實沒用到 $f\ge0$——它對任何在 $R$ 上可積、且 $\varphi(x)$ 存在的 $f$ 都成立（講義定理 11-11 就是這樣敘述）。$f\ge0$ 與 $|f|$ 可積的條件，是為了處理 $\varphi$ 不一定存在、或瑕積分的情形。

---

## 3. 反例：條件不可略

[▶ 32:53](https://youtu.be/FX84Lgh44KM?t=1973)

【口頭】上次舉的是數列，數列其實也是一種積分；今天舉積分的例子。

$$
f(x,y)=\begin{cases}-\dfrac1{x^2},&0<y<x\le1\\[2mm]\dfrac1{y^2},&0<x<y\le1\\[1mm]0,&\text{其他（含對角線、邊界）}\end{cases}
$$

1. 先對 $y$ 積（固定 $x$）：[▶ 34:53](https://youtu.be/FX84Lgh44KM?t=2093)
$$
\int_0^1f\,dy=\int_0^x\left(-\frac1{x^2}\right)dy+\int_x^1\frac{dy}{y^2}=-\frac1x+\left(\frac1x-1\right)=-1
$$
   ⇒ $\int_0^1\!\int_0^1f\,dy\,dx=-1$。 [▶ 36:03](https://youtu.be/FX84Lgh44KM?t=2163)
2. $f(x,y)=-f(y,x)$（反對稱）⇒ $\int_0^1\!\int_0^1f\,dx\,dy=1$。 [▶ 37:03](https://youtu.be/FX84Lgh44KM?t=2223)
3. 兩個不一樣。原因在絕對值：若 $\iint|f|<\infty$，Fubini 給 [▶ 39:26](https://youtu.be/FX84Lgh44KM?t=2366)
$$
\iint|f|=\int_0^1\left(\frac1x+\frac1x-1\right)dx=\int_0^1\left(\frac2x-1\right)dx=\infty,
$$
   矛盾。取絕對值後 $\frac1x$ 不再互相消掉。 [▶ 40:29](https://youtu.be/FX84Lgh44KM?t=2429)

**結論**：$|f|$ 可積這個條件不能廢掉。高維度一樣，任意兩個變數都可以這樣處理。 [▶ 41:06](https://youtu.be/FX84Lgh44KM?t=2466)

【講義補充】$f$ 在 $[0,1]^2$ 上無界，所以這裡牽涉瑕積分；借 Lebesgue 積分看，$\iint f^+=\iint f^-=\infty$，$f$ Lebesgue 不可積。例 2：$\frac{xy}{(x^2+y^2)^2}$ 在 $[-1,1]^2$ 上兩個累次積分都是 0，但 $\iint|f|=\infty$。

---

## 4. 弧長：物理觀點與數學定義

[▶ 41:43](https://youtu.be/FX84Lgh44KM?t=2503)

【口頭】微積分裡很多東西是「蒙混過關」的，那時剛學數學、不知道那麼嚴謹，就接受了。例如弧長。

**物理觀點** [▶ 42:13](https://youtu.be/FX84Lgh44KM?t=2533)：$\gamma:(x(t),y(t))$，$a\le t\le b$，$x',y'$ 連續。把 $t$ 想成時間、一個質點在平面上運動。速度 $\mathbf v=(x',y')$，速率 $|\mathbf v|=\sqrt{x'^2+y'^2}$。弧長 = 質點在這段時間走的距離：
$$
|\gamma|=\int_a^b\sqrt{x'^2(t)+y'^2(t)}\,dt .
$$
感覺當然對，但數學不能這樣講。 [▶ 45:18](https://youtu.be/FX84Lgh44KM?t=2718)

**數學定義** [▶ 45:51](https://youtu.be/FX84Lgh44KM?t=2751)：在 $[a,b]$ 上取分割 $P$，對應曲線上的點，連成折線，長度 $L(P)$ 可算。
$$
|\gamma|=\sup_PL(P).
$$

【課堂討論】[▶ 48:08](https://youtu.be/FX84Lgh44KM?t=2888) 老師問：微積分是怎麼得到這個公式的？學生：用折線（中值定理）。老師：「那馬上會出問題。」

---

## 5. 函數型與參數型的弧長公式

[▶ 48:39](https://youtu.be/FX84Lgh44KM?t=2919)

**函數型** $\gamma:(x,f(x))$，$a\le x\le b$——沒有問題 [▶ 49:12](https://youtu.be/FX84Lgh44KM?t=2952)：
$$
L(P)=\sum\sqrt{(\Delta x_i)^2+(f(x_i)-f(x_{i-1}))^2}=\sum\sqrt{1+f'(\xi_i)^2}\,\Delta x_i
$$
（均值定理）。這是 $\sqrt{1+f'^2}$ 的 Riemann sum，趨近 $\int_a^b\sqrt{1+f'^2}\,dx$。 [▶ 52:03](https://youtu.be/FX84Lgh44KM?t=3123)

**參數型**——出問題 [▶ 53:04](https://youtu.be/FX84Lgh44KM?t=3184)：
$$
L(P)=\sum\sqrt{(x(t_i)-x(t_{i-1}))^2+(y(t_i)-y(t_{i-1}))^2}=\sum\sqrt{x'(\xi_i)^2+y'(\eta_i)^2}\,\Delta t_i .
$$
$x$、$y$ 各用一次均值定理，$\xi_i$ 未必等於 $\eta_i$，所以**不是** Riemann sum。 [▶ 55:15](https://youtu.be/FX84Lgh44KM?t=3315)

【口頭】[▶ 56:16](https://youtu.be/FX84Lgh44KM?t=3376) 兩點不一樣也沒關係，其實它很接近 Riemann sum。

**修補** [▶ 56:51](https://youtu.be/FX84Lgh44KM?t=3411)：

1. 向量不等式 $\big||\mathbf a|-|\mathbf b|\big|\le|\mathbf a-\mathbf b|$。取 $\mathbf a=(x'(\xi_i),y'(\eta_i))$、$\mathbf b=(x'(\tau_i),y'(\tau_i))$，$\tau_i\in[t_{i-1},t_i]$： [▶ 57:25](https://youtu.be/FX84Lgh44KM?t=3445)
$$
\left|\sqrt{x'(\xi_i)^2+y'(\eta_i)^2}-\sqrt{x'(\tau_i)^2+y'(\tau_i)^2}\right|\le\sqrt{(x'(\xi_i)-x'(\tau_i))^2+(y'(\eta_i)-y'(\tau_i))^2}.
$$
2. $x',y'\in C[a,b]$ ⇒ **均勻連續**：$\forall\varepsilon\,\exists\delta$，$|t-s|<\delta$ ⇒ $|x'(t)-x'(s)|<\varepsilon$、$|y'(t)-y'(s)|<\varepsilon$。 [▶ 1:00:42](https://youtu.be/FX84Lgh44KM?t=3642)
3. $\|P\|<\delta$ ⇒ [▶ 1:04:04](https://youtu.be/FX84Lgh44KM?t=3844)
$$
\left|L(P)-\sum\sqrt{x'(\tau_i)^2+y'(\tau_i)^2}\,\Delta t_i\right|<\sqrt2\,\varepsilon(b-a).
$$
   把 $\varepsilon$ 換成 $\frac{\varepsilon}{2\sqrt2(b-a)}$，差 $<\frac\varepsilon2$。 [▶ 1:05:16](https://youtu.be/FX84Lgh44KM?t=3916)
4. 後者是真的 Riemann sum，$\|P\|$ 夠小時和 $\int_a^b\sqrt{x'^2+y'^2}\,dt$ 差 $<\frac\varepsilon2$ ⇒ $L(P)$ 和積分差 $<\varepsilon$。 [▶ 1:06:31](https://youtu.be/FX84Lgh44KM?t=3991)

【口頭】[▶ 1:07:45](https://youtu.be/FX84Lgh44KM?t=4065) 它雖然不是 Riemann sum，但一階導數連續 ⇒ 均勻連續，所以跟 Riemann sum 很接近。

> ⚠️ 逐字稿缺字：[▶ 1:01:12](https://youtu.be/FX84Lgh44KM?t=3672) 學生指出板書不等式寫錯，老師：「抱歉抱歉，謝謝。」

【講義補充】講義只讓 $y'$ 換點（$\mathbf b=(x'(\xi),y'(\xi))$），估計更省事；還要說明 $|\gamma|=\sup L(P)$ 確實等於這個極限。$\mathbb R^n$ 中：$|\Gamma|=\int_a^b|\mathbf x'(t)|\,dt$。 [▶ 1:09:15](https://youtu.be/FX84Lgh44KM?t=4155)

---

## 6. 線積分：籬笆面積與功

[▶ 1:08:15](https://youtu.be/FX84Lgh44KM?t=4095)

【口頭】另一個重頭戲是座標變換：極座標、球座標或更一般的座標。中間差一個量——直線到直線是線元的放大率、平面到平面是面元的放大率、空間到空間是體元的放大率，數學上叫 **Jacobian**。要先介紹線積分。

**直線上的線元** [▶ 1:11:21](https://youtu.be/FX84Lgh44KM?t=4281)：在 $[a,b]$ 上築籬，$x$ 點籬高 $f(x)$；$f(x)\,dx$ 是小小長方形，積起來 $\int_a^bf\,dx$ 是籬笆面積。$dx$ 是直線上的線元。

**曲線上的弧元** [▶ 1:13:05](https://youtu.be/FX84Lgh44KM?t=4385)：$\gamma:(x(t),y(t))$，弧元 $ds=\sqrt{x'^2+y'^2}\,dt$，弧長 $|\gamma|=\int_\gamma ds$。

**在曲線上築籬** [▶ 1:14:42](https://youtu.be/FX84Lgh44KM?t=4482)：$(x(t),y(t))$ 上籬高 $f(x(t),y(t))$，籬笆面積
$$
\int_\gamma f\,ds=\int_a^bf(x(t),y(t))\sqrt{x'^2(t)+y'^2(t)}\,dt .
$$
直線上乘直線的線元，曲線上乘曲線的弧元。 [▶ 1:17:56](https://youtu.be/FX84Lgh44KM?t=4676)

**功** [▶ 1:18:31](https://youtu.be/FX84Lgh44KM?t=4711)：力場 $\mathbf F=(P,Q)$，單位質點沿 $\gamma$ 從 $A$ 到 $B$。只有位移方向（切方向）的分力有效：
$$
W=\int_\gamma\mathbf F\cdot\mathbf T\,ds,\qquad\mathbf T=\frac{(x',y')}{\sqrt{x'^2+y'^2}}\ (\text{單位切向量}).
$$
$\mathbf T\,ds=(x',y')\,dt=(dx,dy)$ ⇒ [▶ 1:22:11](https://youtu.be/FX84Lgh44KM?t=4931)
$$
W=\int_\gamma P\,dx+Q\,dy .
$$

---

## 7. Green 定理

[▶ 1:23:15](https://youtu.be/FX84Lgh44KM?t=4995)

**Green 定理**：
$$
\oint_{\partial\Omega}P\,dx+Q\,dy=\iint_\Omega\left(Q_x-P_y\right)dx\,dy ,
$$
線積分沿逆時針方向。 [▶ 1:23:53](https://youtu.be/FX84Lgh44KM?t=5033)

【課堂討論】[▶ 1:24:54](https://youtu.be/FX84Lgh44KM?t=5094) 老師問：微積分有證明嗎？條件是什麼？$\Omega$ 有沒有洞沒關係，但邊界不能像布朗運動那樣「毛茸茸」。

**條件** [▶ 1:25:57](https://youtu.be/FX84Lgh44KM?t=5157)：

1. $\partial\Omega$ piecewise smooth；
2. $P,Q\in C^1(\overline\Omega)$——右邊至少要可積分；偏導數連續就一定可積。 [▶ 1:27:04](https://youtu.be/FX84Lgh44KM?t=5224)

【口頭】不要去記條件，看公式就知道需要什麼。

**一般領域的 Fubini** [▶ 1:30:31](https://youtu.be/FX84Lgh44KM?t=5431)：$\Omega=\{a\le x\le b,\ y_1(x)\le y\le y_2(x)\}$ ⇒
$$
\iint_\Omega f\,dx\,dy=\int_a^b\int_{y_1(x)}^{y_2(x)}f(x,y)\,dy\,dx .
$$
理由：用大方框 $R$ 框住 $\Omega$，外面令 $f=0$，在 $R$ 上用 Fubini；固定 $x$ 時只有 $y_1(x)$ 到 $y_2(x)$ 那段不是 0。 [▶ 1:32:06](https://youtu.be/FX84Lgh44KM?t=5526)

**證明（簡單領域）** [▶ 1:28:10](https://youtu.be/FX84Lgh44KM?t=5290)：設 $\Omega$ 不一定 convex，但從 $x$ 方向看可寫成 $y_1(x)\le y\le y_2(x)$（$a\le x\le b$），從 $y$ 方向看也可寫成 $x_1(y)\le x\le x_2(y)$（$c\le y\le d$）。

1. $P$ 的部分（固定 $x$ 先對 $y$ 積、微積分基本定理）： [▶ 1:34:12](https://youtu.be/FX84Lgh44KM?t=5652)
$$
\iint_\Omega(-P_y)\,dx\,dy=\int_a^b\int_{y_1(x)}^{y_2(x)}(-P_y)\,dy\,dx=\int_a^b\left[-P(x,y_2(x))+P(x,y_1(x))\right]dx .
$$
   $\int_a^bP(x,y_1(x))dx$ 是沿下邊界從左到右；$-\int_a^bP(x,y_2(x))dx$ 是沿上邊界從右到左。合起來就是 $\oint_{\partial\Omega}P\,dx$（逆時針）。 [▶ 1:35:55](https://youtu.be/FX84Lgh44KM?t=5755)
2. $Q$ 的部分同理： [▶ 1:36:26](https://youtu.be/FX84Lgh44KM?t=5786)
$$
\iint_\Omega Q_x\,dx\,dy=\int_c^d\left[Q(x_2(y),y)-Q(x_1(y),y)\right]dy=\oint_{\partial\Omega}Q\,dy .
$$
3. 兩式相加即得。 $\square$ [▶ 1:38:37](https://youtu.be/FX84Lgh44KM?t=5917)

【口頭】[▶ 1:39:07](https://youtu.be/FX84Lgh44KM?t=5947) 這是最簡單的情形，邊界都能表成函數；複雜的領域就把它切割，下節課再講。微積分不太強調什麼時候成立：邊界不能「毛茸茸」，piecewise smooth 就對了；$P,Q\in C^1$ 就可積。主要是要透過 Green 定理來介紹 Jacobian。

---

## 8. 一頁速查表

- **Fubini**：$f$ 在 $R$ 上可積、$\varphi(x)=\int_c^df(x,y)dy$ 存在 ⇒ $\iint_Rf=\int_a^b\varphi$。關鍵一步：$m_{ij}\le m_j(x)$、$M_j(x)\le M_{ij}$ ⇒ $L(P,f)\le L(P_x,\varphi)\le U(P_x,\varphi)\le U(P,f)$。
- **反例**：$-\frac1{x^2}$（$y<x$）、$\frac1{y^2}$（$y>x$）：累次積分 $-1\ne1$；$\iint|f|=\int(\frac2x-1)=\infty$。
- **弧長**：$|\gamma|=\sup_PL(P)$。函數型 $\int\sqrt{1+f'^2}$（直接是 Riemann sum）；參數型 $\xi_i\ne\eta_i$，靠 $\big||\mathbf a|-|\mathbf b|\big|\le|\mathbf a-\mathbf b|$ 與 $x',y'$ 均勻連續，得 $\int\sqrt{x'^2+y'^2}dt$。
- **線積分**：$\int_\gamma f\,ds=\int f\sqrt{x'^2+y'^2}dt$；功 $W=\int\mathbf F\cdot\mathbf T\,ds=\int P\,dx+Q\,dy$。
- **Green**：$\oint_{\partial\Omega}P\,dx+Q\,dy=\iint_\Omega(Q_x-P_y)$；條件 $\partial\Omega$ piecewise smooth、$P,Q\in C^1$。證法：$-\iint P_y$ 先對 $y$ 積得上下邊界，$\iint Q_x$ 先對 $x$ 積得左右邊界。

---

## 9. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| Green 定理（複雜領域）、Jacobian 與座標變換 | 第 47 集 |
| 曲面面積 | 第 49 集起 |
| 微分與積分的對調（Fubini 的另一證明） | 第 58 集起 |

---

## 附：本集一句話總結

> **Fubini 的證明就是把「線段上的 inf/sup」夾在「方塊上的 inf/sup」之間，讓 $\varphi$ 的盈虧和被二維的盈虧和夾住；$|f|$ 不可積時順序可以換出不同答案。參數型弧長的折線和不是 Riemann sum，但均勻連續讓它跟 Riemann sum 很接近。最後用 Fubini 加微積分基本定理證明 Green 定理，為 Jacobian 鋪路。**

---

## ⚠️ 待確認清單

1. 上課日期：逐字稿和講義都沒寫。

---

*筆記依據陳金次教授「高等微積分」單元 46 錄影逐字稿（whisper large-v3-turbo，1:40:11）與講義 `43_講義_再談積分－ Riemann 積分與 Darboux 積分(1).pdf` 整理。*
