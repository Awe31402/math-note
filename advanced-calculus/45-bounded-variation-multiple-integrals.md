---
course: 高等微積分（臺大數學系，101 學年度）
episode: 45
lecture: 單元 45
date: 待補
video: https://youtu.be/PRV-n2oKjw4
notes: 講義 `43_講義_再談積分－ Riemann 積分與 Darboux 積分(1).pdf`（第十一章）§11.5 A 遞增函數的 Riemann–Stieltjes 積分、B 有界變分函數（例 1、2、5、6，性質 1–4，定理 11-8）、C 有界變分函數的 RS 積分；§11.6 多變數函數的 Riemann 積分 A、B；§11.7 Fubini（只引述） pp. 15–26
---

# 第 45 集 · 單元 45：有界變分函數與重積分 [▶ 影片](https://youtu.be/PRV-n2oKjw4)

← 上一集：[44](44-riemann-integral-tricks.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[46](46-fubini-arc-length-green.md) →

> **課程**：高等微積分（Advanced Calculus），臺大數學系，NTU OCW 101 學年度 — 第 45 集
> **講者**：陳金次教授
> **來源**：YouTube 錄影逐字稿（1:31:42，whisper large-v3-turbo）＋ 講義 `43_講義_再談積分－ Riemann 積分與 Darboux 積分(1).pdf` pp. 15–26
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【課堂討論】` 講者問、學生答
> - `【講義補充】` 講義有、課堂沒講
> - `⚠️ 逐字稿缺字` 字幕聽錯；寫出原字幕和修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：「Riemann–Stieltjes」聽成「Riemann Stegius／Rieman's 地球基因／remix digit／Limax Studio」，「$\alpha$」聽成「阿化／R化／大法」，「有界變分（bounded variation）」聽成「有界辨分／有界邊分／有界編論／bound liberation／vontal variation／Vountable Variation」，「總變分（total variation）」聽成「Total Relation」，「遞增」聽成「地增」，「單調」聽成「異正」，「分割」聽成「分格／分课／峰格／分隔」，「收斂」聽成「收念／周年」，「發散」聽成「化散」，「拋物線」聽成「泡物線／power線」，「Fubini」聽成「Cubini／伏斌力」，「微積分」聽成「維均／彎杆明星」，「Jordan content」聽成「jordan-content」，「Lebesgue measure」聽成「the-back-match」，「可數（countable）」聽成「contable」，「空集合」聽成「空氣核」，「有界」聽成「bounded／bundable」，「積分」聽成「氣氛／幾分／寄分」。逐字稿中「请不吝点赞…」「感谢观看」「中文字幕志愿者」是字幕雜訊，略去。以下一律用正確的字。

> ⚠️ 待確認：本集錄影從 Riemann–Stieltjes 積分的定義中途開始；第 44 集結尾停在 §11.4 例 2，沒講到 RS 積分，所以開頭的定義部分可能沒錄到。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 遞增 $\alpha$ 的 Riemann–Stieltjes 積分](#1-遞增-alpha-的-riemannstieltjes-積分)
- [2. 有界變分的定義](#2-有界變分的定義)
- [3. 例：$x\sin\frac1x$ 與 $x^2\sin\frac1x$](#3-例xsinfrac1x-與-x2sinfrac1x)
- [4. 有界變分函數的性質](#4-有界變分函數的性質)
- [5. 定理 11-8：BV ＝ 兩個遞增函數之差](#5-定理-11-8bv--兩個遞增函數之差)
- [6. $\mathbb R^2$ 長方形上的 Riemann 積分](#6-mathbb-r2-長方形上的-riemann-積分)
- [7. Fubini 定理（引述）與重級數的例子](#7-fubini-定理引述與重級數的例子)
- [8. 一般有界領域上的積分](#8-一般有界領域上的積分)
- [9. 一頁速查表](#9-一頁速查表)
- [10. 與後續集數的連結](#10-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 講義 |
|---|---|---|
| RS 積分（遞增 $\alpha$） | [▶ 00:00](https://youtu.be/PRV-n2oKjw4?t=0) | §11.5 A |
| 有界變分定義 | [▶ 04:33](https://youtu.be/PRV-n2oKjw4?t=273) | §11.5 B |
| 例 | [▶ 13:50](https://youtu.be/PRV-n2oKjw4?t=830) | 例 5、6 |
| 性質 | [▶ 29:43](https://youtu.be/PRV-n2oKjw4?t=1783) | 性質 1–4 |
| 定理 11-8 | [▶ 50:44](https://youtu.be/PRV-n2oKjw4?t=3044) | 定理 11-8、§11.5 C |
| 長方形上的重積分 | [▶ 58:48](https://youtu.be/PRV-n2oKjw4?t=3528) | §11.6 A |
| Fubini | [▶ 1:07:25](https://youtu.be/PRV-n2oKjw4?t=4045) | §11.7 |
| 一般領域 | [▶ 1:15:14](https://youtu.be/PRV-n2oKjw4?t=4514) | §11.6 B |

---

## 1. 遞增 $\alpha$ 的 Riemann–Stieltjes 積分

[▶ 00:00](https://youtu.be/PRV-n2oKjw4?t=0)

$\alpha$ 在 $[a,b]$ 遞增，$P$ 為分割，$\Delta\alpha_i=\alpha(x_i)-\alpha(x_{i-1})$；$M_i$、$m_i$ 如前。
$$
U(P,f,\alpha)=\sum M_i\Delta\alpha_i,\qquad L(P,f,\alpha)=\sum m_i\Delta\alpha_i,
$$
$$
\overline{\int_a^b}f\,d\alpha=\inf_PU(P,f,\alpha),\qquad\underline{\int_a^b}f\,d\alpha=\sup_PL(P,f,\alpha).
$$
兩者相等時，稱 $f$ 在 $[a,b]$ 上對 $\alpha$ **Riemann–Stieltjes 可積分**，共同值記作 $\int_a^bf\,d\alpha$。 [▶ 01:48](https://youtu.be/PRV-n2oKjw4?t=108)

$\alpha$ 是 monotone 時可以這樣做。現在要把它推廣到更一般的 $\alpha$：**有界變分函數**。 [▶ 03:52](https://youtu.be/PRV-n2oKjw4?t=232)

【講義補充】$\alpha\in C^1[a,b]$ 時 $\Delta\alpha_i=\alpha'(\xi_i)\Delta x_i$，仿定理 11-2 可得 $\int_a^bf\,d\alpha=\int_a^bf(x)\alpha'(x)\,dx$。

> ⚠️ 逐字稿缺字：[▶ 00:30](https://youtu.be/PRV-n2oKjw4?t=30) 字幕寫 $U=\sum M_i\Delta\alpha_i$；講義此處寫成 $\sum M_i\Delta x_i$、$m_i=\lim$，應是講義筆誤（RS 積分要用 $\Delta\alpha_i$、$\inf$）。

---

## 2. 有界變分的定義

[▶ 04:33](https://youtu.be/PRV-n2oKjw4?t=273)

**定義** [▶ 05:10](https://youtu.be/PRV-n2oKjw4?t=310)：$f$ 定義在 $[a,b]$，$P:a=x_0<\cdots<x_n=b$，$\Delta_if=f(x_i)-f(x_{i-1})$。
$$
V_a^b(f)=\sup_P\sum_{i=1}^n|\Delta_if| .
$$
若 $V_a^b(f)<\infty$，稱 $f$ 在 $[a,b]$ 上 **有界變分**（bounded variation），記作 $f\in BV[a,b]$；$V_a^b(f)$ 稱為 **總變分**（total variation）。 [▶ 07:22](https://youtu.be/PRV-n2oKjw4?t=442)

**例** [▶ 07:59](https://youtu.be/PRV-n2oKjw4?t=479)：

1. $f$ 遞增 ⇒ 任何分割的和都是 $f(b)-f(a)$，$V_a^b(f)=f(b)-f(a)$；遞減 ⇒ $f(a)-f(b)$。monotone ⇒ $V_a^b(f)=|f(b)-f(a)|$。
2. 圖：$f$ 上升 $\lambda_1$、下降 $\lambda_2$、上升 $\lambda_3$、下降 $\lambda_4$ ⇒ $V_a^b(f)=\lambda_1+\lambda_2+\lambda_3+\lambda_4$。 [▶ 09:57](https://youtu.be/PRV-n2oKjw4?t=597)

【口頭】[▶ 10:59](https://youtu.be/PRV-n2oKjw4?t=659) 變分就是看函數的起伏：上下起伏的落差取絕對值加起來。有界變分就是函數起起落落、震盪的振幅總和是有限的。

【講義補充】例 3：$x-[x]$ 在 $[0,n]$ 上總變分 $n$；例 4：$\frac1{[1/x]}$…總變分 $n-1$。

---

## 3. 例：$x\sin\frac1x$ 與 $x^2\sin\frac1x$

[▶ 13:50](https://youtu.be/PRV-n2oKjw4?t=830)

**例 5：$f(x)=x\sin\frac1x$（$f(0)=0$）不是 BV** [▶ 14:31](https://youtu.be/PRV-n2oKjw4?t=871)

1. $\sin\frac1x=0$ ⇔ $x=x_n=\frac1{n\pi}$；$\sin\frac1x=\pm1$ ⇔ $x=t_n=\frac1{(n+\frac12)\pi}$。 [▶ 16:10](https://youtu.be/PRV-n2oKjw4?t=970)
2. 在 $I_n=\left[\frac1{(n+1)\pi},\frac1{n\pi}\right]$ 上 $f$ 從 0 出發、到極值 $\lambda_n$、再回到 0；$f$ 在 $y=\pm x$ 之間擺盪，在 $t_n$ 碰到直線，所以 $|\lambda_n|\ge|f(t_n)|=t_n$。 [▶ 18:52](https://youtu.be/PRV-n2oKjw4?t=1132)
3. $\sum t_n=\sum\frac1{(n+\frac12)\pi}=\infty$ ⇒ $\sum|\lambda_n|=\infty$ ⇒ $f\notin BV[0,1]$。 [▶ 21:07](https://youtu.be/PRV-n2oKjw4?t=1267)

**例 6：$f(x)=x^2\sin\frac1x$ 是 BV** [▶ 22:20](https://youtu.be/PRV-n2oKjw4?t=1340)

1. 同樣在拋物線 $y=\pm x^2$ 之間擺盪，$|f(t_n)|=t_n^2$。 [▶ 24:30](https://youtu.be/PRV-n2oKjw4?t=1470)
2. 【課堂討論】[▶ 25:55](https://youtu.be/PRV-n2oKjw4?t=1555) 老師：$|\lambda_n|\ge t_n^2$，$\sum t_n^2$ 收斂——大於一個收斂的東西，收斂還發散？不知道，怎麼辦？學生建議往前比。老師：「對對對，你很聰明。」不要用下界，改用上界：$|\lambda_{n+1}|<t_n^2$（$\lambda_{n+1}$ 所在區間的點都比 $t_n$ 小）。 [▶ 26:26](https://youtu.be/PRV-n2oKjw4?t=1586)
3. $\sum t_n^2=\sum\frac1{(n+\frac12)^2\pi^2}<\infty$ ⇒ $\sum|\lambda_n|<\infty$ ⇒ $f\in BV[0,1]$。 [▶ 28:22](https://youtu.be/PRV-n2oKjw4?t=1702)

---

## 4. 有界變分函數的性質

[▶ 29:43](https://youtu.be/PRV-n2oKjw4?t=1783)

**1. $f\in BV$ ⇒ $f$ 有界** [▶ 30:26](https://youtu.be/PRV-n2oKjw4?t=1826)：任取 $x$，$\{a,x,b\}$ 是分割，
$$
|f(x)-f(a)|+|f(b)-f(x)|\le V_a^b(f)<\infty ⇒ 2|f(x)|\le|f(a)|+|f(b)|+V_a^b(f).
$$

> ⚠️ 逐字稿缺字：[▶ 32:15](https://youtu.be/PRV-n2oKjw4?t=1935) 字幕不清；講義寫「$2|f(x)|<|f(a)|+|f(b)|<V_a^b(f)$」，順序也不對。以下**不是逐字稿內容**，是依三角不等式推論的：$2|f(x)|\le|f(x)-f(a)|+|f(b)-f(x)|+|f(a)|+|f(b)|\le V_a^b(f)+|f(a)|+|f(b)|$。

**2. 線性** [▶ 34:32](https://youtu.be/PRV-n2oKjw4?t=2072)：$f,g\in BV$ ⇒ $\alpha f$、$f+g\in BV$，$V(\alpha f)=|\alpha|V(f)$，$V(f+g)\le V(f)+V(g)$（代定義、三角不等式）。

**3. 乘積** [▶ 36:37](https://youtu.be/PRV-n2oKjw4?t=2197)：$fg\in BV$。

【口頭】[▶ 37:07](https://youtu.be/PRV-n2oKjw4?t=2227) 可以和上次證 $fg$ Riemann 可積「如出一轍」：先證 $f^2$，再用 $(f+g)^2=f^2+2fg+g^2$。

直接估計 [▶ 38:59](https://youtu.be/PRV-n2oKjw4?t=2339)：$M_f=\sup|f|$、$M_g=\sup|g|$。加一項減一項：
$$
|\Delta_i(fg)|=|f(x_i)g(x_i)-f(x_{i-1})g(x_{i-1})|\le|g(x_i)||\Delta_if|+|f(x_{i-1})||\Delta_ig|,
$$
取 sup 得 $V(fg)\le M_gV(f)+M_fV(g)$。 [▶ 42:04](https://youtu.be/PRV-n2oKjw4?t=2524)

**4. 可加性** [▶ 42:34](https://youtu.be/PRV-n2oKjw4?t=2554)：$c\in(a,b)$ ⇒ $V_a^b(f)=V_a^c(f)+V_c^b(f)$。

- 先說明：$P\subset P'$（更細）⇒ $\sum_P|\Delta_if|\le\sum_{P'}|\Delta_if|$（三角不等式）。 [▶ 44:20](https://youtu.be/PRV-n2oKjw4?t=2660)
- **$\le$**：$P$ 任意，$P'=P\cup\{c\}$，$P_1=P'\cap[a,c]$，$P_2=P'\cap[c,b]$： [▶ 44:54](https://youtu.be/PRV-n2oKjw4?t=2694)
$$
\sum_P|\Delta_if|\le\sum_{P'}|\Delta_if|=\sum_{P_1}+\sum_{P_2}\le V_a^c(f)+V_c^b(f);
$$
  對 $P$ 取 sup。
- **$\ge$**：取 $P_1$、$P_2$ 使 $\sum_{P_1}>V_a^c-\frac\varepsilon2$、$\sum_{P_2}>V_c^b-\frac\varepsilon2$；$P=P_1\cup P_2$ ⇒ $V_a^b\ge\sum_P=\sum_{P_1}+\sum_{P_2}>V_a^c+V_c^b-\varepsilon$。$\varepsilon$ 任意。 [▶ 47:01](https://youtu.be/PRV-n2oKjw4?t=2821)

【講義補充】$|f|\in BV$，$V(|f|)\le V(f)$；$f\in BV$、$\varphi\in C^1$ ⇒ $\varphi\circ f\in BV$，但 $\varphi$ 只連續時不成立（$\varphi(y)=y\sin\frac1y$、$f(x)=x$）。

---

## 5. 定理 11-8：BV ＝ 兩個遞增函數之差

[▶ 50:44](https://youtu.be/PRV-n2oKjw4?t=3044)

**定理 11-8（BV 函數的主要定理）**：$f\in BV[a,b]$ ⇒ $\exists g,h$ 在 $[a,b]$ 遞增，$f=g-h$。

**證明** [▶ 51:15](https://youtu.be/PRV-n2oKjw4?t=3075)：

1. $g(x)=V_a^x(f)$，顯然遞增。
2. $h=g-f$，要證遞增：$x_1<x_2$ ⇒ $h(x_1)\le h(x_2)$ ⇔ $f(x_2)-f(x_1)\le g(x_2)-g(x_1)$。 [▶ 53:12](https://youtu.be/PRV-n2oKjw4?t=3192)
3. 由性質 4，$g(x_2)-g(x_1)=V_{x_1}^{x_2}(f)$；而 $f(x_2)-f(x_1)$ 是「不做分割」的那一項，當然 $\le$ 總變分。 $\square$ [▶ 54:45](https://youtu.be/PRV-n2oKjw4?t=3285)

**推廣 RS 積分** [▶ 56:30](https://youtu.be/PRV-n2oKjw4?t=3390)：$\alpha\in BV[a,b]$ ⇒ $\alpha=\alpha_1-\alpha_2$（$\alpha_1,\alpha_2$ 遞增），定義
$$
\int_a^bf\,d\alpha=\int_a^bf\,d\alpha_1-\int_a^bf\,d\alpha_2 .
$$
右邊兩項是遞增函數的 RS 積分，已有意義。 [▶ 57:33](https://youtu.be/PRV-n2oKjw4?t=3453)

【講義補充】這個定義要檢查 well-defined（換一組 $\beta_1-\beta_2=\alpha$ 結果一樣）；講義說是對的，留作習題。

---

## 6. $\mathbb R^2$ 長方形上的 Riemann 積分

[▶ 58:48](https://youtu.be/PRV-n2oKjw4?t=3528)

$f$ 定義在 $K=[a,b]\times[c,d]$。$P_1$ 為 $[a,b]$ 的分割、$P_2$ 為 $[c,d]$ 的分割，$P=P_1\times P_2$ 把 $K$ 切成小方塊 $Q_{ij}=[x_{i-1},x_i]\times[y_{j-1},y_j]$，面積 $\Delta x_i\Delta y_j$。 [▶ 1:00:18](https://youtu.be/PRV-n2oKjw4?t=3618)
$$
M_{ij}=\sup_{Q_{ij}}f,\quad m_{ij}=\inf_{Q_{ij}}f,\qquad U(P,f)=\sum M_{ij}\Delta x_i\Delta y_j,\quad L(P,f)=\sum m_{ij}\Delta x_i\Delta y_j .
$$
上積分 $\inf_PU$、下積分 $\sup_PL$ 相等時，稱 $f$ 在 $K$ 上 Riemann 可積，記作 $\int_Kf(x,y)\,dx\,dy$。 [▶ 1:04:37](https://youtu.be/PRV-n2oKjw4?t=3877)

【口頭】有人寫兩個積分號，微積分多半這樣寫，沒有關係。 [▶ 1:04:06](https://youtu.be/PRV-n2oKjw4?t=3846)

---

## 7. Fubini 定理（引述）與重級數的例子

[▶ 1:07:25](https://youtu.be/PRV-n2oKjw4?t=4045)

【口頭】定義是這樣，但真正計算時都要用一維來算——一維有微積分基本定理可以操作。

**Fubini 定理**（現在沒辦法證，先引述）[▶ 1:08:03](https://youtu.be/PRV-n2oKjw4?t=4083)：若 $|f|$ 在 $[a,b]\times[c,d]$ 上可積，則可以先對 $x$ 積分再對 $y$ 積分，也可以先對 $y$ 再對 $x$，結果相同。另外 $f\ge0$ 時一定對。 [▶ 1:09:45](https://youtu.be/PRV-n2oKjw4?t=4185)

**類比：重級數** [▶ 1:10:45](https://youtu.be/PRV-n2oKjw4?t=4245)：積分和求和一樣。老師舉一個雙重數列 $a_{mn}$ 的例子：

- 先橫向加：各列和是 $1,\frac12,\frac1{2^2},\dots$，再縱向加得 $2$；
- 先縱向加：各行和是 $-1,-\frac12,-\frac1{2^2},\dots$，再加得 $-2$。

所以 $\sum_n\sum_ma_{mn}\ne\sum_m\sum_na_{mn}$。若 $a_{mn}\ge0$ 怎麼加都一樣；若 $\sum|a_{mn}|$ 收斂也可以交換——對應 Fubini 定理。 [▶ 1:13:58](https://youtu.be/PRV-n2oKjw4?t=4438)

> ⚠️ 待確認：[▶ 1:11:27](https://youtu.be/PRV-n2oKjw4?t=4287) 板書矩陣的確切元素逐字稿看不出（只聽到「對角線」）。

【講義補充】§11.7 定理 11-11（Fubini）完整敘述與 Lebesgue 版定理 11-12；證明將於第十三章用微分與積分的對調處理。

---

## 8. 一般有界領域上的積分

[▶ 1:15:14](https://youtu.be/PRV-n2oKjw4?t=4514)

**$f\ge0$ 的情形** [▶ 1:15:55](https://youtu.be/PRV-n2oKjw4?t=4555)：$\Omega$ 有界 ⇒ 包在某個長方形 $K=[a,b]\times[c,d]$ 裡；$K-\Omega$ 上令 $f=0$。取分割 $P=P_1\times P_2$， [▶ 1:17:35](https://youtu.be/PRV-n2oKjw4?t=4655)

- $A=\bigcup\{Q_{ij}\mid Q_{ij}\subset\Omega\}$：完全落在 $\Omega$ 裡的小方塊；
- $B=\bigcup\{Q_{ij}\mid Q_{ij}\cap\Omega\ne\emptyset\}$：碰到 $\Omega$ 的（包括含邊界的）小方塊。 [▶ 1:18:54](https://youtu.be/PRV-n2oKjw4?t=4734)

$A$、$B$ 上的積分是小方塊積分加起來，可定義；$f\ge0$ ⇒ $\int_A f\le\int_Bf$。若 [▶ 1:21:40](https://youtu.be/PRV-n2oKjw4?t=4900)
$$
\sup_P\int_Af=\inf_P\int_Bf,
$$
稱 $f$ 在 $\Omega$ 上 Riemann 可積，記作 $\int_\Omega f\,dx\,dy$。 [▶ 1:23:49](https://youtu.be/PRV-n2oKjw4?t=5029)

【口頭】[▶ 1:24:57](https://youtu.be/PRV-n2oKjw4?t=5097) 注意要先考慮 $f\ge0$，才有這種不等式：從外面（含邊界）壓下來取 inf，從裡面張開來取 sup。

**一般 $f$** [▶ 1:25:31](https://youtu.be/PRV-n2oKjw4?t=5131)：$f=f^+-f^-$，定義 $\int_\Omega f=\int_\Omega f^+-\int_\Omega f^-$。$n$ 維類推。

**邊界的條件** [▶ 1:28:01](https://youtu.be/PRV-n2oKjw4?t=5281)：$f$ 有界、在 $\Omega$ 上可積時，$\partial\Omega$ 可以用有限個小方塊蓋住，而這些方塊的面積總和趨近 0——稱 $\partial\Omega$ 的 **Jordan content 為 0**。

【口頭】[▶ 1:30:00](https://youtu.be/PRV-n2oKjw4?t=5400) 這和 Lebesgue measure 不同：Lebesgue 用可數多個去蓋，這裡分割一定是有限個。真正要算 $\mathbb R^n$ 上的 Riemann 積分，還是要用微積分的累次積分來算。 [▶ 1:31:11](https://youtu.be/PRV-n2oKjw4?t=5471)

【講義補充】定義 11-3：$\Omega$ 稱為 Jordan region。講義另有 Lemma 11-2、定理 11-9（長方形分割與任意 Jordan 分割得到的積分相同）、定理 11-10。

---

## 9. 一頁速查表

- **RS 積分**（$\alpha$ 遞增）：$U=\sum M_i\Delta\alpha_i$、$L=\sum m_i\Delta\alpha_i$，$\inf U=\sup L$；$\alpha\in C^1$ ⇒ $\int f\,d\alpha=\int f\alpha'dx$。
- **總變分**：$V_a^b(f)=\sup_P\sum|\Delta_if|$；monotone ⇒ $|f(b)-f(a)|$。
- **$x\sin\frac1x\notin BV$**：$|\lambda_n|\ge t_n=\frac1{(n+\frac12)\pi}$，$\sum t_n=\infty$。
- **$x^2\sin\frac1x\in BV$**：用上界 $|\lambda_{n+1}|<t_n^2$，$\sum t_n^2<\infty$。
- **性質**：BV ⇒ 有界；線性；$V(fg)\le M_gV(f)+M_fV(g)$；$V_a^b=V_a^c+V_c^b$（加細只會變大）。
- **定理 11-8**：$g(x)=V_a^x(f)$、$h=g-f$ 都遞增；關鍵 $f(x_2)-f(x_1)\le V_{x_1}^{x_2}(f)$。⇒ $\int f\,d\alpha=\int f\,d\alpha_1-\int f\,d\alpha_2$。
- **重積分**：長方形上 $P=P_1\times P_2$；一般領域 $f\ge0$ 時用內方塊 $A$ 的 sup 與碰到的方塊 $B$ 的 inf；一般 $f$ 拆成 $f^\pm$。
- **Fubini**：$|f|$ 可積（或 $f\ge0$）⇒ 累次積分可交換；重級數反例 $2\ne-2$。

---

## 10. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| Fubini 定理、一般領域上的累次積分 | 第 46 集起 |
| 弧長公式（§11.8） | 第 46–48 集 |
| 微分與積分的對調（Fubini 的另一證明） | 第 58 集起 |

---

## 附：本集一句話總結

> **有界變分就是「起伏總量有限」：$x\sin\frac1x$ 不是、$x^2\sin\frac1x$ 是；總變分對區間可加，所以 $V_a^x(f)$ 和 $V_a^x(f)-f$ 都遞增——BV 函數是兩個遞增函數之差，RS 積分因此推廣到 BV 的 $\alpha$。接著把盈和虧和搬到 $\mathbb R^2$ 的小方塊上定義重積分，計算則靠 Fubini 化成一維。**

---

## ⚠️ 待確認清單

1. 本集錄影從 RS 積分定義中途開始；第 44 集沒講到 RS，開頭部分可能沒錄到。
2. [▶ 1:11:27](https://youtu.be/PRV-n2oKjw4?t=4287) 重級數反例的矩陣元素。
3. 上課日期：逐字稿和講義都沒寫。

---

*筆記依據陳金次教授「高等微積分」單元 45 錄影逐字稿（whisper large-v3-turbo，1:31:42）與講義 `43_講義_再談積分－ Riemann 積分與 Darboux 積分(1).pdf` 整理。*
