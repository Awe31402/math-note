---
course: 高等微積分（臺大數學系，101 學年度）
episode: 14
lecture: 單元 14
date: 待補
video: https://youtu.be/IvKQm9E894c
notes: 講義 `10_講義_極限的 ε－δ 語言(1).pdf`（第四章）§4.2 定理 4.6、例 2 p. 6；§4.5「督脈的貫通」§4.5.1 Riemann 積分的存在問題、引理 4.2、定理 4.14、任督二脈圖 pp. 14–17
---

# 第 14 集 · 單元 14：打通督脈——連續函數可積分 [▶ 影片](https://youtu.be/IvKQm9E894c)

← 上一集：[13](13-uniform-continuity-cauchy-criterion.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[15](15-rn-topology-open-closed-sets.md) →

> **課程**：高等微積分（Advanced Calculus），臺大數學系，NTU OCW 101 學年度 — 第 14 集
> **講者**：陳金次教授
> **來源**：YouTube 錄影逐字稿（1:32:12，whisper large-v3-turbo）＋ 講義 `10_講義_極限的 ε－δ 語言(1).pdf` pp. 6、14–17
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【Q&A】` 學生提問與回答
> - `【講義補充】` 講義有、課堂沒講
> - `⚠️ 逐字稿缺字` 字幕聽錯；寫出原字幕和修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：「督脈」聽成「都脈／do-mine」，「任脈」聽成「認賣／任賣／韌度二賣」，「Riemann 積分」聽成「零門可積分／Riemen積婚／LUMENGYUN」，「上和、下和」聽成「銀河、虧合」，「sup／inf」聽成「soup／素／應付／硬幅」，「metric space」聽成「matric space／Micrispate／互聚空間」，「Cauchy」聽成「科技／酷式／可惜／corgic」，「compact」聽成「Compat／Kambe／看配」，「Heine–Borel」聽成「Heinberg／Handler／Himbray」，「lemma」聽成「列印碼／lame／列馬」，「ξ」聽成「克西」，「η」聽成「E的」。以下一律用正確的字。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 習題講評](#1-習題講評)
- [2. $\mathbb R^n$ 中的 Cauchy sequence](#2-mathbb-rn-中的-cauchy-sequence)
- [3. Metric space 小引：Cauchy 不一定收斂](#3-metric-space-小引cauchy-不一定收斂)
- [4. Riemann 積分的定義](#4-riemann-積分的定義)
- [5. 引理 4.2：$U-L<\varepsilon$ ⇒ 可積](#5-引理-42u-lvarepsilon--可積)
- [6. 定理 4.14：連續 ⇒ 可積（打通督脈）](#6-定理-414連續--可積打通督脈)
- [7. 任督二脈](#7-任督二脈)
- [8. Compact 的定義（預告）](#8-compact-的定義預告)
- [9. 一頁速查表](#9-一頁速查表)
- [10. 與後續集數的連結](#10-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 講義 |
|---|---|---|
| 習題講評（開根號近似、$\ell^2$ 中的均勻連續） | [▶ 00:00](https://youtu.be/IvKQm9E894c?t=0) | 習題 |
| $\mathbb R^n$ 中的 Cauchy sequence | [▶ 14:08](https://youtu.be/IvKQm9E894c?t=848) | 定理 4.6、例 2 |
| Metric space、$d(x,y)=|\arctan x-\arctan y|$ | [▶ 26:50](https://youtu.be/IvKQm9E894c?t=1610) | — |
| Riemann 積分、上下和 | [▶ 48:02](https://youtu.be/IvKQm9E894c?t=2882) | §4.5.1 |
| 引理 4.2 | [▶ 1:02:47](https://youtu.be/IvKQm9E894c?t=3767) | p. 16 |
| 定理 4.14 | [▶ 1:05:49](https://youtu.be/IvKQm9E894c?t=3949) | p. 16 |
| 任督二脈 | [▶ 1:15:23](https://youtu.be/IvKQm9E894c?t=4523) | p. 17 圖 |
| compact 的定義 | [▶ 1:24:24](https://youtu.be/IvKQm9E894c?t=5064) | — |

---

## 1. 習題講評

[▶ 00:00](https://youtu.be/IvKQm9E894c?t=0)

> ⚠️ 逐字稿缺字：開頭約 4 分鐘多是雜訊。只聽得出：習題有很多答錯；第 3 題「地爭」應改成「遞增」；第 7 題 (c)；後面題號忘記標，「這不是助教的錯」，題號順延為 14、15、16、17 題。

> ⚠️ 待確認：OCW 提供的習題四是 **102 學年度**版本，題號和本集（101 學年度）講評的不一致，無法對照題號。

**開根號的近似值（增乘開方法）** [▶ 05:02](https://youtu.be/IvKQm9E894c?t=302)：

【口頭】高中學過「勘根」：找出整數部分、減掉、再把根乘 10。這是宋朝數學家（逐字稿聽成「竇憲／鬥憲」，⚠️ 待確認：可能是賈憲）的方法，西洋人叫 Horner method。以求 $\sqrt2$ 的小數為例：

1. $f(x)=x^2-2$，$f(1)<0<f(2)$，所以 $\sqrt2=1.\alpha_1\alpha_2\cdots$。 [▶ 06:51](https://youtu.be/IvKQm9E894c?t=411)
2. 把整數部分減掉：$(x+1)^2-2=0$，即 $x^2+2x-1=0$，它的根是 $0.\alpha_1\alpha_2\cdots$。 [▶ 07:21](https://youtu.be/IvKQm9E894c?t=441)
3. 根乘 10：令 $x=\frac y{10}$，得 $y^2+20y-100=0$，它的根是 $\alpha_1.\alpha_2\cdots$。記 $f_1(y)=y^2+20y-100$。 [▶ 08:24](https://youtu.be/IvKQm9E894c?t=504)
4. 勘根：$f_1(4)<0<f_1(5)$，所以 $\alpha_1=4$。 [▶ 09:28](https://youtu.be/IvKQm9E894c?t=568)
5. 重複：各根減 4、再乘 10，把 $\alpha_2$ 弄到整數部分，再勘根。

> ⚠️ 逐字稿缺字：[▶ 08:55](https://youtu.be/IvKQm9E894c?t=535) 「$x^2-20x-100$」→ 依步驟 2–3 推算應為 $y^2+20y-100$。

**$\ell^2$ 中 compact 集上的連續函數** [▶ 10:31](https://youtu.be/IvKQm9E894c?t=631)：

- 在 $\ell^2$ 中，$A=\{\mathbf x:|x_n|\le\frac1n\}$（Hilbert cube），前面一題要你們證明它是 compact（任何 open covering 都可以 reduce 到 finite subcovering）。現在 $f:A\to\mathbb R$ 連續，要證 $f$ 在 $A$ 上均勻連續。 [▶ 11:21](https://youtu.be/IvKQm9E894c?t=681)
- 【口頭】上次證明均勻連續定理用了兩個辦法：Heine–Borel（open covering）和反證法（B–W）。這題就是要告訴你**反證法行不通了**：$\ell^2$ 裡沒有 B–W 定理。但 $A$ 是 compact，所以用 Heine–Borel 的那個方法在這裡還是管用。「還是 Heine–Borel 定理略勝一籌。」 [▶ 12:33](https://youtu.be/IvKQm9E894c?t=753)

---

## 2. $\mathbb R^n$ 中的 Cauchy sequence

[▶ 14:08](https://youtu.be/IvKQm9E894c?t=848)

複習：$\{x_n\}\subset\mathbb R$，$\forall\varepsilon>0\ \exists N$，$|x_m-x_n|<\varepsilon$ 當 $m,n>N$，稱為 Cauchy sequence；它保證極限存在。

【口頭】[▶ 16:03](https://youtu.be/IvKQm9E894c?t=963) Cauchy sequence 的好處：證明極限存在，原本你得知道極限值 $l$；Cauchy 準則告訴你不需要知道 $l$，純粹是數列中點跟點之間的關係。

**$\mathbb R^2$** [▶ 17:05](https://youtu.be/IvKQm9E894c?t=1025)：$\mathbf x_n=(x_n,y_n)$。稱 $\{\mathbf x_n\}$ 為 Cauchy sequence 若 $\forall\varepsilon>0\ \exists N$，
$$
\|\mathbf x_m-\mathbf x_n\|=\sqrt{(x_m-x_n)^2+(y_m-y_n)^2}<\varepsilon\qquad\text{當 }m,n>N .
$$
$|x_m-x_n|,|y_m-y_n|\le\|\mathbf x_m-\mathbf x_n\|$，所以 $\{\mathbf x_n\}$ Cauchy ⇒ 每一個座標 $\{x_n\}$、$\{y_n\}$ 都是 Cauchy sequence ⇒ 每一個座標都收斂 ⇒ $\lim\mathbf x_n$ 存在。 [▶ 18:31](https://youtu.be/IvKQm9E894c?t=1111) 推到 $\mathbb R^n$ 也一樣（定理 4.6）。 [▶ 19:44](https://youtu.be/IvKQm9E894c?t=1184)

**例 2**（講義）：$\{\mathbf x_k\}\subset\mathbb R^n$，$\|\mathbf x_{k+1}-\mathbf x_k\|<\alpha_k$，$\sum\alpha_k<\infty$，則 $\lim\mathbf x_k$ 存在。 [▶ 22:09](https://youtu.be/IvKQm9E894c?t=1329)

【口頭】[▶ 23:39](https://youtu.be/IvKQm9E894c?t=1419) $\mathbf x_n=\mathbf x_1+(\mathbf x_2-\mathbf x_1)+\cdots+(\mathbf x_n-\mathbf x_{n-1})$：$\mathbf x_1$ 在這裡，$\mathbf x_2$ 也許這樣過去、$\mathbf x_3$ 也許那樣來，怎麼走不知道，但這些線段的長度加起來收斂，它只好收斂到一個點——「bounded by a convergent series」。仿照上次 $\frac1{2^n}$ 的證明即得：

**證明**（講義）：$\sum\alpha_m<\infty$，給定 $\varepsilon>0$，$\exists N$ 使 $\sum_{m>N}\alpha_m<\varepsilon$。當 $m>N$：
$$
\|\mathbf x_{m+k}-\mathbf x_m\|\le\sum_{j=0}^{k-1}\|\mathbf x_{m+j+1}-\mathbf x_{m+j}\|<\sum_{i=m}^{m+k-1}\alpha_i<\sum_{i>N}\alpha_i<\varepsilon .
$$
所以 $\{\mathbf x_m\}$ 為 Cauchy sequence，由定理 4.6 知其極限存在。 $\square$

【Q&A】[▶ 25:15](https://youtu.be/IvKQm9E894c?t=1515) 學生問：路徑是折來折去的，需不需要額外條件？老師：不需要，這個條件就保證它是 Cauchy。

---

## 3. Metric space 小引：Cauchy 不一定收斂

[▶ 26:50](https://youtu.be/IvKQm9E894c?t=1610)

【口頭】上次說 metric space 裡 Cauchy sequence 不一定收斂。不講的話，你對 Cauchy sequence 的感覺好像不踏實，所以花五分鐘講一點 metric space。

**Metric space（距離空間）** [▶ 27:24](https://youtu.be/IvKQm9E894c?t=1644)：任兩點之間可以量距離的空間（例：馬背上任兩點，沿馬背的最短距離——測地線）。$X$ 為集合，$d:X\times X\to\mathbb R^+$ 滿足：

1. $d(x,y)\ge0$，等號成立 ⇔ $x=y$； [▶ 28:36](https://youtu.be/IvKQm9E894c?t=1716)
2. $d(x,y)=d(y,x)$；
3. **三角不等式**（最重要）：$d(x,y)\le d(x,t)+d(t,y)$。 [▶ 29:45](https://youtu.be/IvKQm9E894c?t=1785)

**例**：

- **球面** [▶ 30:19](https://youtu.be/IvKQm9E894c?t=1819)：$P,Q$ 兩點，過 $P,Q$ 有一個大圓，$d(P,Q)$ = 小的那段大圓弧長。
- **孤獨世界** [▶ 32:03](https://youtu.be/IvKQm9E894c?t=1923)：$X=\mathbb R$，$d(x,y)=1$（$x\ne y$），$d(x,x)=0$。【口頭】任兩點的距離都是 1，「那個 1 可能是一萬兆公里」——這個世界裡沒有朋友，只感覺自己。可以 check 它滿足三個條件。
- **用遞增有界函數定距離** [▶ 34:30](https://youtu.be/IvKQm9E894c?t=2070)：$X=\mathbb R$，$f(x)=\arctan x$（嚴格遞增，值域 $\left(-\frac\pi2,\frac\pi2\right)$），定義 $d(x,y)=|\arctan x-\arctan y|$。條件 1、2 沒問題；三角不等式：$t$ 在 $x,y$ 之間時等號成立，$t$ 在外面時不等式成立。 [▶ 37:03](https://youtu.be/IvKQm9E894c?t=2223)

**在這個 metric 下，Cauchy sequence 不收斂** [▶ 39:52](https://youtu.be/IvKQm9E894c?t=2392)：

- 定義：$\{x_n\}\subset X$ 是 Cauchy sequence 若 $\forall\varepsilon>0\ \exists N$，$d(x_m,x_n)<\varepsilon$ 當 $m,n>N$。
- 考慮 $x_n=n$。給定 $\varepsilon>0$，在 $y$ 軸上 $\frac\pi2$ 下方取長度 $\varepsilon$ 的一段，對應 $x$ 軸上的一點 $\alpha$（$\arctan\alpha=\frac\pi2-\varepsilon$）。取 $N>\alpha$，則 $m,n>N$ 時 $d(x_m,x_n)=|\arctan m-\arctan n|<\varepsilon$。所以 $\{n\}$ 是 Cauchy sequence。 [▶ 42:36](https://youtu.be/IvKQm9E894c?t=2556)
- 但 $\lim x_n$ 不存在（在 $\mathbb R$ 中沒有點是它的極限）。 [▶ 45:59](https://youtu.be/IvKQm9E894c?t=2759)

【Q&A】[▶ 46:29](https://youtu.be/IvKQm9E894c?t=2789) 學生問：$\alpha$ 可不可以取在下面一點？老師：你要辦一件事，找一個辦得通的方式就好。「好比我說從這裡走到台大校門口十分鐘一定走得到；你說『那我先走到 101 大樓再走回來』，十分鐘就走不到——你要這樣走，我也沒辦法。」從頂端 $\frac\pi2$ 往下量 $\varepsilon$ 就可以了。

---

## 4. Riemann 積分的定義

[▶ 48:02](https://youtu.be/IvKQm9E894c?t=2882)

【口頭】今天要打通**督脈**。微積分這兩個脈理清楚，微積分就通了，整個微積分的核心就在這裡。督脈就是：**$f$ 在 $[a,b]$ 上連續 ⇒ $\int_a^bf(x)\,dx$ 存在**。 [▶ 48:35](https://youtu.be/IvKQm9E894c?t=2915)

【講義補充】（§4.5 開頭）微積分的出現改變了數學的思維和內容。早期的數學是有限的數學，微積分則處處是 limit，以有窮探索無窮……微積分基本定理是近代數學的核心定理。如果石頭風化成泥沙是微分，泥沙沉積日久又成石頭就是積分。從實數的完備性到微積分基本定理的導出，這一連串的數學推演稱之為微積分的**任脈**，前已證明；但積分的存在問題一直懸而未決。現在萬事俱備，只欠東風——只需運一點功，督脈立通，任督二脈既通，你的數學思想就了無障礙。

**定義** [▶ 50:15](https://youtu.be/IvKQm9E894c?t=3015)：設 $f$ 為定義於 $[a,b]$ 上的（有界）實函數。

- $P:\ a=x_0<x_1<x_2<\cdots<x_n=b$ 稱為 $[a,b]$ 上的一個**分割**（partition）。
- 令 [▶ 51:25](https://youtu.be/IvKQm9E894c?t=3085)
$$
M_i=\sup_{x_{i-1}\le x\le x_i}f(x),\qquad m_i=\inf_{x_{i-1}\le x\le x_i}f(x),\qquad\Delta x_i=x_i-x_{i-1}.
$$
（sup = least upper bound，inf = greatest lower bound。）
- $U(P,f)=\sum M_i\Delta x_i$ 稱為 $f$ 對 $P$ 的**上和**（upper sum）；$L(P,f)=\sum m_i\Delta x_i$ 稱為**下和**（lower sum）。 [▶ 52:37](https://youtu.be/IvKQm9E894c?t=3157)
- $\overline{\int_a^b}f(x)\,dx=\inf_PU(P,f)$ 稱為**上積分**；$\underline{\int_a^b}f(x)\,dx=\sup_PL(P,f)$ 稱為**下積分**。 [▶ 53:14](https://youtu.be/IvKQm9E894c?t=3194)
- 若 $\overline{\int_a^b}f\,dx=\underline{\int_a^b}f\,dx$，稱 $f$ 在 $[a,b]$ 上 **Riemann 可積分**，以 $\int_a^bf(x)\,dx$ 表此共同值，稱為 $f$ 在 $[a,b]$ 上的 Riemann 積分。 [▶ 53:44](https://youtu.be/IvKQm9E894c?t=3224)

**觀察** [▶ 56:29](https://youtu.be/IvKQm9E894c?t=3389)：

1. $P$ 為 $[a,b]$ 上一分割，$c\in[a,b]$，$P'=P\cup\{c\}$，則
$$
U(P',f)\le U(P,f),\qquad L(P',f)\ge L(P,f). \tag{24, 25}
$$
   【口頭】[▶ 57:38](https://youtu.be/IvKQm9E894c?t=3458) 設 $c\in(x_{i-1},x_i)$。原來在整段 $[x_{i-1},x_i]$ 上取 sup；加了 $c$ 以後，左右兩段各自取 sup，各自都 $\le$ 原來的 sup，所以新的長方形面積（黃色）比舊的（白色）小：**分得越細，上和越小，下和越大**。（講義 Figure 4.6：$U(P,f)-U(P',f)$ = 斜線區小長方形面積 $\ge0$。）
2. $P_1\subset P_2$ ⇒ $U(P_2,f)\le U(P_1,f)$，$L(P_2,f)\ge L(P_1,f)$。 [▶ 1:00:16](https://youtu.be/IvKQm9E894c?t=3616)
3. $L(P_1,f)\le U(P_2,f)$，$\forall P_1,P_2$。說明：令 $P=P_1\cup P_2$，根據觀察 2，$L(P_1,f)\le L(P,f)\le U(P,f)\le U(P_2,f)$。 [▶ 1:00:48](https://youtu.be/IvKQm9E894c?t=3648)
4. $\underline{\int_a^b}f\,dx\le\overline{\int_a^b}f\,dx$。（固定 $P$，兩邊取 sup／inf。）【口頭】「這個稍微要 check 一下，自己去當作 exercise。」 [▶ 1:01:20](https://youtu.be/IvKQm9E894c?t=3680)

---

## 5. 引理 4.2：$U-L<\varepsilon$ ⇒ 可積

[▶ 1:02:47](https://youtu.be/IvKQm9E894c?t=3767)

**引理 4.2**：$\int_a^bf(x)\,dx$ 存在 ⇔ $\forall\varepsilon>0\ \exists P$ 使 $U(P,f)-L(P,f)<\varepsilon$。

**證明 (⇐)**（課堂證這個方向） [▶ 1:03:24](https://youtu.be/IvKQm9E894c?t=3804)：
$$
L(P,f)\le\underline{\int_a^b}f\,dx\le\overline{\int_a^b}f\,dx\le U(P,f),\qquad\forall P . \tag{28}
$$
依假設，$\forall\varepsilon>0\ \exists P$ 使 $U(P,f)-L(P,f)<\varepsilon$ ⇒ $0\le\overline{\int_a^b}f\,dx-\underline{\int_a^b}f\,dx<\varepsilon$。$\varepsilon$ 任意，所以上下積分相等，$f$ 在 $[a,b]$ 上 Riemann 可積分。 $\square$ [▶ 1:04:38](https://youtu.be/IvKQm9E894c?t=3878)

【講義補充】**(⇒)**：根據定義，$\forall\varepsilon>0$，$\exists P_1$ 使 $U(P_1,f)\le\int_a^bf\,dx+\frac\varepsilon2$，$\exists P_2$ 使 $L(P_2,f)\ge\int_a^bf\,dx-\frac\varepsilon2$。令 $P=P_1\cup P_2$，根據觀察 2，$U(P,f)\le U(P_1,f)\le\int_a^bf\,dx+\frac\varepsilon2$，$L(P,f)\ge L(P_2,f)\ge\int_a^bf\,dx-\frac\varepsilon2$，所以 $U(P,f)-L(P,f)<\varepsilon$。

---

## 6. 定理 4.14：連續 ⇒ 可積（打通督脈）

[▶ 1:05:49](https://youtu.be/IvKQm9E894c?t=3949)

**定理 4.14（積分的存在定理）**：設 $f$ 在 $[a,b]$ 上連續，則 $f$ 在 $[a,b]$ 上 Riemann 可積分。

【講義補充】好了！我現在就要打通你的督脈。

**證明**：

1. $f$ 在 $[a,b]$ 上連續，則 $f$ 在 $[a,b]$ 上均勻連續（定理 4.13）：給定 $\varepsilon>0$，$\exists\delta$ 使 [▶ 1:10:19](https://youtu.be/IvKQm9E894c?t=4219)
$$
|f(x)-f(y)|<\frac\varepsilon{b-a}\qquad\text{當 }|x-y|<\delta,\ x,y\in[a,b].
$$
   （【口頭】「這裡可能要除上一個數，等一等我們再來加。」最後才回頭補上 $b-a$。）
2. 設 $P$ 為 $[a,b]$ 上的分割 $a=x_0<x_1<\cdots<x_n=b$，考慮 $P$ 夠細，使 $\|P\|=\max\Delta x_i<\delta$（課堂取 $n$ 等分，$\frac{b-a}n<\delta$）。 [▶ 1:11:26](https://youtu.be/IvKQm9E894c?t=4286)
3. $f$ 在 $[x_{i-1},x_i]$ 上連續，所以在上面取得最大最小值： [▶ 1:07:36](https://youtu.be/IvKQm9E894c?t=4056)
$$
M_i=\max_{[x_{i-1},x_i]}f(x)=f(\xi_i),\qquad m_i=\min_{[x_{i-1},x_i]}f(x)=f(\eta_i),\qquad\xi_i,\eta_i\in[x_{i-1},x_i].
$$
   $|\xi_i-\eta_i|\le\Delta x_i<\delta$，所以 $M_i-m_i<\frac\varepsilon{b-a}$。
4. 據此： [▶ 1:12:37](https://youtu.be/IvKQm9E894c?t=4357)
$$
U(P,f)-L(P,f)=\sum(M_i-m_i)\Delta x_i<\frac\varepsilon{b-a}\sum\Delta x_i=\frac\varepsilon{b-a}(b-a)=\varepsilon .
$$
5. 根據引理 4.2，$\int_a^bf(x)\,dx$ 存在。 $\square$ [▶ 1:14:45](https://youtu.be/IvKQm9E894c?t=4485)

【口頭】[▶ 1:08:42](https://youtu.be/IvKQm9E894c?t=4122) 看考卷，很多同學 $\varepsilon$ 和 $\xi$ 分不清楚。這是 $\varepsilon$（epsilon），這是 $\xi$（xi），這是 $\eta$（eta）——這些希臘字母要加點功夫唸一唸。

【講義補充】至此，任督二脈全通矣，好不快哉！從微積分的誕生到任督二脈的貫通，中間經歷了兩百年，由憑直覺做數學飽受批判，到對極限的認識以及對實數的了解，微積分走過千山、渡過萬水。它不但改變了數學的內容，也改變了人類生活的樣貌：**沒有微積分就沒有現代文明**。

---

## 7. 任督二脈

[▶ 1:15:23](https://youtu.be/IvKQm9E894c?t=4523)

```
            任脈                                 督脈

     F.T.C. (I)(II)                         ∫_a^b f(x)dx 存在
          ↑                                        ↑
     M.V.T. (A)(B)                     均勻連續定理、最大最小值定理
          ↑                                        ↑
    連續函數基本定理                       Heine–Borel 定理、B–W 定理  →  Compact 的誕生
          ↑                                        ↑
        B–W 定理                                    │
            ↖                                     ↗
                          區間套定理
                              ↑
                          實數完備性
                              ↑
                          實數的建構
```

- **任脈**（講義：前已證明） [▶ 1:16:27](https://youtu.be/IvKQm9E894c?t=4587)：微積分基本定理（F.T.C. I、II）← 均值定理（M.V.T. (A) 微分型、(B) 積分型）← 連續函數基本定理（中間值定理、最大最小值定理）← B–W 定理、區間套定理 ← 實數的完備性。
- **督脈**（今天打通） [▶ 1:19:13](https://youtu.be/IvKQm9E894c?t=4753)：積分存在 ← 均勻連續定理（+ 最大最小值定理）← Heine–Borel 定理 ← 區間套定理 ← 實數的完備性。

【口頭】[▶ 1:19:13](https://youtu.be/IvKQm9E894c?t=4753) 督脈是**存在問題**，必須解決。如果積分不存在，那邊做的東西都是虛空——上次講有人「證明」1 是最大正整數，如果東西不存在，做了半年都沒有用。邏輯上這個督脈必須處理。

【口頭】[▶ 1:22:02](https://youtu.be/IvKQm9E894c?t=4922) 複習 Heine–Borel 的證明：不能被有窮個蓋住的那一半一直切下去，得區間套，逼出一點；這一點被 $\mathcal F$ 中某個開區間蓋住，$n$ 很大時 $I_n$ 跑進來，一進來就被單一個開區間蓋住，矛盾。所以 Heine–Borel 定理是從區間套定理來的，區間套定理來自實數的完備性。

---

## 8. Compact 的定義（預告）

[▶ 1:24:24](https://youtu.be/IvKQm9E894c?t=5064)

【口頭】特別強調：在打通督脈中間，我們導出 Heine–Borel 定理，它產生了 **compact** 的概念。之前用 open interval 去蓋；在 $\mathbb R^n$ 用 open ball 去蓋，可以 reduce 到 finite subcovering，就叫 compact。每次都要蓋太麻煩了；接下來要找出 $\mathbb R^n$ 中的 compact set 是什麼樣子：**只要是 bounded and closed 就是 compact**。bounded 很容易 check，closed 也不難——這太好了。compact 的好處多多：變成有窮，就可以取最大最小、隨心所欲地操作。 [▶ 1:25:31](https://youtu.be/IvKQm9E894c?t=5131)

**定義（open set）** [▶ 1:27:07](https://youtu.be/IvKQm9E894c?t=5227)：$A\subset\mathbb R^n$。稱 $A$ 為 open，若 $\forall\mathbf x\in A$，$\exists r>0$ 使 $B_r(\mathbf x)\subset A$（以 $\mathbf x$ 為心、半徑 $r$ 的 open ball）。【口頭】裡面任何一點，都可以畫一個小球在這個集合裡面。

**定義（compact）** [▶ 1:28:40](https://youtu.be/IvKQm9E894c?t=5320)：$A\subset\mathbb R^n$。若對所有覆蓋 $A$ 的 open set 族 $\mathcal F$，都存在有窮個 $B_1,\dots,B_n\in\mathcal F$（不一定是 ball）使 $A\subset\bigcup B_i$，稱 $A$ 為 **compact**。

【口頭】[▶ 1:30:25](https://youtu.be/IvKQm9E894c?t=5425) 是**任意** open covering，不要去說「我造了一個 open set」，不要去找特殊的。compact 在近代分析裡如影隨形，是必須吸收消化的新概念。下次證明：在 $\mathbb R^n$ 中 compact ⇔ bounded and closed（相當於 Heine–Borel）。

---

## 9. 一頁速查表

- **$\mathbb R^n$ Cauchy** ⇔ 每個座標 Cauchy ⇔ 收斂。**例 2**：$\|\mathbf x_{k+1}-\mathbf x_k\|<\alpha_k$，$\sum\alpha_k<\infty$ ⇒ 收斂（尾巴 $\sum_{i>N}\alpha_i<\varepsilon$）。
- **Metric**：$d\ge0$（$=0$ ⇔ 同點）、對稱、三角不等式。$d(x,y)=|\arctan x-\arctan y|$ 下 $x_n=n$ 是 Cauchy 但不收斂。
- **Riemann**：$U(P,f)=\sum M_i\Delta x_i$，$L(P,f)=\sum m_i\Delta x_i$；$\overline\int=\inf_PU$，$\underline\int=\sup_PL$；相等即可積。分割加細：$U\downarrow$、$L\uparrow$；$L(P_1)\le U(P_2)$。
- **引理 4.2**：可積 ⇔ $\forall\varepsilon\ \exists P$，$U-L<\varepsilon$。
- **定理 4.14**：連續 ⇒ 可積。**關鍵一步**：均勻連續給 $\delta$（對 $\frac\varepsilon{b-a}$），$\|P\|<\delta$ ⇒ $M_i-m_i=f(\xi_i)-f(\eta_i)<\frac\varepsilon{b-a}$ ⇒ $U-L<\varepsilon$。
- **任脈**：完備性 → 區間套 → B–W → 中間值／最大最小值 → MVT → FTC。**督脈**：完備性 → 區間套 → H–B → 均勻連續 → 積分存在。
- **compact**：任意 open covering 有 finite subcovering；$\mathbb R^n$ 中 ⇔ bounded and closed（下集）。

---

## 10. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| open set、compact ⇔ bounded and closed | 第 15 集起 $\mathbb R^n$ 的 Topology |
| metric space、complete | 第 19 集起 Metric Space |
| Riemann 積分、上下和 | 第 43 集起 Riemann／Darboux 積分 |
| 習題四第 21 題（哪些函數可積） | Riemann 可積的判別（Lebesgue 準則） |

---

## 附：本集一句話總結

> **用 $U(P,f)-L(P,f)<\varepsilon$ 判斷可積，再用均勻連續定理把每一小段的 $M_i-m_i$ 壓到 $\frac\varepsilon{b-a}$——連續函數一定可積，督脈打通；任督二脈都源自實數的完備性，而 Heine–Borel 定理催生了 compact 的概念。**

---

## ⚠️ 待確認清單

1. [▶ 00:00](https://youtu.be/IvKQm9E894c?t=0)–[▶ 04:30](https://youtu.be/IvKQm9E894c?t=270) 開頭習題講評逐字稿是雜訊；OCW 習題四是 102 學年度版，題號無法對照。
2. [▶ 05:02](https://youtu.be/IvKQm9E894c?t=302) 開根號近似法的宋朝數學家名字聽不清（「竇憲／鬥憲」），可能是賈憲。
3. 上課日期：逐字稿和講義都沒寫。

---

*筆記依據陳金次教授「高等微積分」單元 14 錄影逐字稿（whisper large-v3-turbo，1:32:12）與講義 `10_講義_極限的 ε－δ 語言(1).pdf` 整理。*
