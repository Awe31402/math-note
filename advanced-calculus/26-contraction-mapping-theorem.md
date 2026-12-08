---
course: 高等微積分（臺大數學系，101 學年度）
episode: 26
lecture: 單元 26
date: 待補
video: https://youtu.be/Q41lIW3VBZo
notes: 講義 `24_講義_連續函數諸性質(1).pdf`（第七章）§7.6 收縮寫像定理（定理 7.8、例 1–3，Picard 存在唯一定理）pp. 10–12；`27_講義_正項級數(1).pdf`（第八章 數列與級數）§8.1 上極限和下極限（8.1.1–8.1.3）pp. 1–2
---

# 第 26 集 · 單元 26：收縮寫像定理 [▶ 影片](https://youtu.be/Q41lIW3VBZo)

← 上一集：[25](25-uniform-continuity-in-rn.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[27](27-series-of-positive-terms.md) →

> **課程**：高等微積分（Advanced Calculus），臺大數學系，NTU OCW 101 學年度 — 第 26 集
> **講者**：陳金次教授
> **來源**：YouTube 錄影逐字稿（1:32:50，whisper large-v3-turbo）＋ 講義第七章 pp. 10–12、第八章 pp. 1–2
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【Q&A】` 學生提問與回答
> - `【課堂討論】` 講者問、學生答
> - `【講義補充】` 講義有、課堂沒講
> - `⚠️ 逐字稿缺字` 字幕聽錯；寫出原字幕和修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：「寫像（mapping）」聽成「血象／血像」，「Brouwer fixed point theorem」聽成「Brower Fixed Point System」，「Lipschitz condition」聽成「Lipsch condition／lipsy congestion／立ья屏平／力的抗力量／Lipschitz-Compression」，「微分方程」聽成「維運方程／圍問方程／雲方程／分晃層」，「積分方程」聽成「基本方程」，「Cauchy sequence」聽成「Cosche chicken」，「收縮寫像」聽成「籌籌寫項」，「limit sup／limit inf」聽成「limit soup／limit in」，「$\alpha$」聽成「阿化／阿華／阿娃／R化」，「finitely many」聽成「Pinite／finine」，「有理點集」聽成「有力點極」，「漸近線」聽成「間近線」。以下一律用正確的字。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 收縮寫像定理](#1-收縮寫像定理)
- [2. $\lambda$ 必須是小於 1 的常數](#2-lambda-必須是小於-1-的常數)
- [3. Lipschitz 條件](#3-lipschitz-條件)
- [4. 應用：微分方程解的存在（Picard）](#4-應用微分方程解的存在picard)
- [5. 唯一性與反例](#5-唯一性與反例)
- [6. 第八章：上極限與下極限](#6-第八章上極限與下極限)
- [7. $\varepsilon$-$N$ 說帖](#7-varepsilon-n-說帖)
- [8. 點集說帖：最大、最小的 limit point](#8-點集說帖最大最小的-limit-point)
- [9. 一頁速查表](#9-一頁速查表)
- [10. 與後續集數的連結](#10-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 講義 |
|---|---|---|
| 收縮寫像定理 | [▶ 00:00](https://youtu.be/Q41lIW3VBZo?t=0) | 定理 7.8 |
| $\lambda$ 不可廢 | [▶ 09:14](https://youtu.be/Q41lIW3VBZo?t=554) | 例 1 |
| Lipschitz 條件 | [▶ 16:28](https://youtu.be/Q41lIW3VBZo?t=988) | — |
| Picard 存在定理 | [▶ 22:07](https://youtu.be/Q41lIW3VBZo?t=1327) | 例 2 |
| 唯一性 | [▶ 43:31](https://youtu.be/Q41lIW3VBZo?t=2611) | 例 2 (6) |
| 上極限、下極限 | [▶ 48:47](https://youtu.be/Q41lIW3VBZo?t=2927) | §8.1.1 |
| $\varepsilon$-$N$ 說帖 | [▶ 1:04:43](https://youtu.be/Q41lIW3VBZo?t=3883) | §8.1.2 |
| 點集說帖 | [▶ 1:19:14](https://youtu.be/Q41lIW3VBZo?t=4754) | §8.1.3 |
| 不唯一的反例 | [▶ 1:29:00](https://youtu.be/Q41lIW3VBZo?t=5340) | 例 3 |

---

## 1. 收縮寫像定理

[▶ 00:00](https://youtu.be/Q41lIW3VBZo?t=0)

**定義**：$(X,d)$ 為 complete metric space，$T:X\to X$。若存在常數 $0\le\lambda<1$ 使
$$
d(T(x),T(y))\le\lambda\,d(x,y)\qquad\forall x,y\in X ,
$$
稱 $T$ 為**收縮寫像**（contraction mapping）。

【口頭】兩點映過去，距離可能少一半——反正乘上一個 $\lambda<1$，越來越緊；一直映下去，到後來就收縮成一點，那一點就是固定點。 [▶ 00:32](https://youtu.be/Q41lIW3VBZo?t=32)

【口頭】[▶ 01:08](https://youtu.be/Q41lIW3VBZo?t=68) 固定點定理有很多：$\mathbb R$ 上閉區間映到自己的連續函數有固定點；$\mathbb R^2$、$\mathbb R^3$ 裡一個海綿球，把它捏到自己裡面去，一定有一點不動——**Brouwer fixed point theorem**。

**定理 7.8（收縮寫像定理）**：$(X,d)$ complete，$T$ 為收縮寫像 ⇒ $T$ 有固定點（fixed point）：$\exists x\in X$，$T(x)=x$。 [▶ 01:42](https://youtu.be/Q41lIW3VBZo?t=102)

**證明** [▶ 02:47](https://youtu.be/Q41lIW3VBZo?t=167)：

1. 任取 $x_1\in X$，令 $x_2=T(x_1)$，$x_3=T(x_2)$，……，$x_{n+1}=T(x_n)$。
2. $d(x_2,x_3)=d(T(x_1),T(x_2))\le\lambda d(x_1,x_2)$；$d(x_3,x_4)\le\lambda d(x_2,x_3)\le\lambda^2d(x_1,x_2)$。 [▶ 03:17](https://youtu.be/Q41lIW3VBZo?t=197)
3. 依此類推（by induction）： [▶ 04:24](https://youtu.be/Q41lIW3VBZo?t=264)
$$
d(x_n,x_{n+1})=d(T(x_{n-1}),T(x_n))\le\lambda d(x_{n-1},x_n)\le\cdots\le\lambda^{n-1}d(x_1,x_2).
$$
4. $0\le\lambda<1$ ⇒ $\sum\lambda^n<\infty$ ⇒ $\{x_n\}$ 為 Cauchy sequence（第 14 集例 2）。 [▶ 05:42](https://youtu.be/Q41lIW3VBZo?t=342)
5. $X$ complete ⇒ $\exists x\in X$，$x_n\to x$。 [▶ 06:16](https://youtu.be/Q41lIW3VBZo?t=376)
6. $T$ 連續（$d(T(x),T(y))\le\lambda d(x,y)$，$y\to x$ 時 $T(y)\to T(x)$），所以 [▶ 07:25](https://youtu.be/Q41lIW3VBZo?t=445)
$$
T(x)=T\left(\lim_{n\to\infty}x_n\right)=\lim_{n\to\infty}T(x_n)=\lim_{n\to\infty}x_{n+1}=x .\qquad\square
$$

---

## 2. $\lambda$ 必須是小於 1 的常數

[▶ 09:14](https://youtu.be/Q41lIW3VBZo?t=554)

【口頭】$0<\lambda<1$、$\lambda$ 為**常數**，這是要點，「這個條件你不可以把它廢掉」。

**反例** [▶ 10:26](https://youtu.be/Q41lIW3VBZo?t=626)：$f:[0,\infty)\to[0,\infty)$ 遞增，以直線 $y=x$ 為漸近線、曲線始終在 $y=x$ 上方，$0<f'(x)<1$，但 $\lim_{x\to\infty}f'(x)=1$。

- 均值定理：$|f(x)-f(y)|=|f'(\xi)||x-y|$，$\xi$ 介於 $x,y$ 之間。 [▶ 11:46](https://youtu.be/Q41lIW3VBZo?t=706)
- 「$\lambda$」$=|f'(\xi)|=\lambda(x,y)<1$，但它**隨兩點在變**，不是常數。 [▶ 12:55](https://youtu.be/Q41lIW3VBZo?t=775)
- 曲線 $y=f(x)$ 與 $y=x$ 不相交 ⇒ 不存在 $x$ 使 $f(x)=x$。 [▶ 13:28](https://youtu.be/Q41lIW3VBZo?t=808)

【講義補充】例 1：(a) $|f'(x)|\le\lambda<1$（常數）⇒ $f$ 是 $\mathbb R$ 上的收縮寫像，有固定點。(b) 具體反例：雙曲線 $y(y-x)=1$，$y>0$，即 $y=\frac12\left(x+\sqrt{x^2+4}\right)$，以 $y=0$ 和 $y=x$ 為漸近線，$0<y'<1$，但無固定點。

【口頭】[▶ 14:00](https://youtu.be/Q41lIW3VBZo?t=840) 各種形式的固定點定理，在解方程式、解微分方程時扮演很重要的角色。

---

## 3. Lipschitz 條件

[▶ 16:28](https://youtu.be/Q41lIW3VBZo?t=988)

【口頭】解微分方程 $y'=f(x,y)$，$f$ 當然不能太壞，至少要滿足一些條件。

**定義** [▶ 17:02](https://youtu.be/Q41lIW3VBZo?t=1022)：$\varphi$ 定義在 $[a,b]$ 上，若存在 $M$ 使
$$
|\varphi(x)-\varphi(y)|\le M|x-y|\qquad\forall x,y\in[a,b],
$$
稱 $\varphi$ 滿足 **Lipschitz 條件**。

【口頭】[▶ 18:49](https://youtu.be/Q41lIW3VBZo?t=1129) 除過去就是 $\left|\frac{\varphi(y)-\varphi(x)}{y-x}\right|\le M$：過每一點畫斜率 $\pm M$ 的兩條紅線，函數圖形不會超過這兩條紅線。函數不一定可導，但斜率至少不會是無窮大。滿足 Lipschitz 條件當然連續：$y\to x$ 時 $\varphi(y)-\varphi(x)\to0$。 [▶ 21:37](https://youtu.be/Q41lIW3VBZo?t=1297)

---

## 4. 應用：微分方程解的存在（Picard）

[▶ 22:07](https://youtu.be/Q41lIW3VBZo?t=1327)

**定理（存在定理）**：$f$ 在 $[a,b]\times[c,d]$ 上連續，且對 $y$ 滿足 Lipschitz 條件：
$$
|f(x,y_1)-f(x,y_2)|\le M|y_1-y_2|\qquad\forall x\in[a,b],\ y_1,y_2\in[c,d].
$$
則
$$
\begin{cases}y'(x)=f(x,y)\\ y(x_0)=y_0\end{cases}\qquad(1)
$$
（$x_0\in(a,b)$ 內點，$y_0$ 給定，即初始條件）在 $x_0$ 附近可解。 [▶ 24:40](https://youtu.be/Q41lIW3VBZo?t=1480)

【Q&A】[▶ 26:42](https://youtu.be/Q41lIW3VBZo?t=1602) 學生提醒初始條件應寫 $y(x_0)=y_0$；老師：「對，謝謝。」

**證明**：

1. **化成積分方程** [▶ 27:12](https://youtu.be/Q41lIW3VBZo?t=1632)：$y$ 滿足 (1)，兩邊積分
$$
y(x)=y_0+\int_{x_0}^xf(t,y(t))\,dt.\qquad(2)
$$
   反過來把 (2) 微分就回到 (1)。所以問題變成：是否存在 $y$ 滿足 (2)。 [▶ 28:13](https://youtu.be/Q41lIW3VBZo?t=1693)
2. **到哪裡找 $y$？** [▶ 29:39](https://youtu.be/Q41lIW3VBZo?t=1779) 先把空間設定出來：$C[a,b]$ 配 $\|g\|=\max|g|$，是 complete metric space（講函數列時再證，先接受）。complete 就有收縮寫像定理可用。 [▶ 30:09](https://youtu.be/Q41lIW3VBZo?t=1809)
3. **定義寫像** [▶ 31:45](https://youtu.be/Q41lIW3VBZo?t=1905)：
$$
T[y](x)=y_0+\int_{x_0}^xf(t,y(t))\,dt .
$$
   【口頭】這是一台機器，丟一個函數進去，跑出一個函數出來。要找一根甘蔗丟進去、跑出來還是同一根甘蔗——固定點 $T[y]=y$ 就是 (2) 的解。 [▶ 32:55](https://youtu.be/Q41lIW3VBZo?t=1975)
4. **證明 $T$ 收縮** [▶ 34:38](https://youtu.be/Q41lIW3VBZo?t=2078)：
$$
\begin{aligned}
\|T[y_1]-T[y_2]\|&=\sup_x\left|\int_{x_0}^x\big(f(t,y_1(t))-f(t,y_2(t))\big)dt\right|\\
&\le\sup_x\left|\int_{x_0}^xM|y_1(t)-y_2(t)|\,dt\right|\\
&\le M\cdot\sup_x|x-x_0|\cdot\|y_1-y_2\|.
\end{aligned}
$$
   要讓係數 $<1$，只要 $x$ 和 $x_0$ 夠接近：$|x-x_0|<\frac\lambda M$ 時 $\le\lambda\|y_1-y_2\|$，$0<\lambda<1$。 [▶ 38:05](https://youtu.be/Q41lIW3VBZo?t=2285)
5. **縮小區間** [▶ 39:15](https://youtu.be/Q41lIW3VBZo?t=2355)：取 $\delta=\frac\lambda M$，考慮 $C[x_0-\delta,x_0+\delta]$，$T$ 在上面是收縮寫像 ⇒ 有固定點 $y$ ⇒ (1) 有解。 [▶ 41:02](https://youtu.be/Q41lIW3VBZo?t=2462)

【口頭】[▶ 42:16](https://youtu.be/Q41lIW3VBZo?t=2536) 注意：解只在 $x_0$ 附近，沒辦法弄到整個 $[a,b]$；附近多大，可能跟 Lipschitz 常數 $M$ 有關。

> 以下**不是逐字稿內容**：嚴格說還要確認 $T[y]$ 的值留在 $[c,d]$ 內（$f$ 只在 $[a,b]\times[c,d]$ 上定義），所以 $\delta$ 還要依 $|f|$ 的上界再縮小。課堂和講義都沒處理這點。

---

## 5. 唯一性與反例

[▶ 43:31](https://youtu.be/Q41lIW3VBZo?t=2611)

**唯一性**：若 $y_1,y_2$ 都是 (2) 在 $(x_0-\delta,x_0+\delta)$ 上的解，則它們都是 $T$ 的固定點，依上面的估計 [▶ 44:28](https://youtu.be/Q41lIW3VBZo?t=2668)
$$
\|y_1-y_2\|=\|T[y_1]-T[y_2]\|\le M\delta\|y_1-y_2\|=\lambda\|y_1-y_2\|.
$$
$\lambda<1$ ⇒ $\|y_1-y_2\|=0$ ⇒ $y_1=y_2$。 $\square$ [▶ 47:30](https://youtu.be/Q41lIW3VBZo?t=2850)

**反例：沒有 Lipschitz 條件，解未必唯一** [▶ 1:29:00](https://youtu.be/Q41lIW3VBZo?t=5340)：
$$
\begin{cases}y'=\sqrt y\\ y(0)=0\end{cases}
$$
- $y\equiv0$ 是一個解； [▶ 1:30:14](https://youtu.be/Q41lIW3VBZo?t=5414)
- 分離變數積分：$2\sqrt y=x$，$y=\frac14x^2$（$x\ge0$）也是解。 [▶ 1:30:45](https://youtu.be/Q41lIW3VBZo?t=5445)
- $f(x,y)=\sqrt y$ 在 $y=0$ 這一點不滿足 Lipschitz 條件：斜率 $\pm M$ 的兩條線夾不住 $\sqrt y$（在 0 的切線是垂直的）。 [▶ 1:31:18](https://youtu.be/Q41lIW3VBZo?t=5478)

> ⚠️ 逐字稿缺字：[▶ 1:30:45](https://youtu.be/Q41lIW3VBZo?t=5445) 「y應該是等於2分之3 2分之1 所以y的2分之3 3分之2」積分過程聽不清，依講義例 3 補為 $y=\frac14x^2$。

【口頭】[▶ 48:09](https://youtu.be/Q41lIW3VBZo?t=2889) metric space 就粗略介紹到這裡。

---

## 6. 第八章：上極限與下極限

[▶ 48:47](https://youtu.be/Q41lIW3VBZo?t=2927)

複習：$\lim x_n=x$ 若 $\forall\varepsilon\ \exists N$，$|x_n-x|<\varepsilon$（$n>N$）。極限有時不存在，就定義上極限、下極限。 [▶ 49:48](https://youtu.be/Q41lIW3VBZo?t=2988)

**定義（§8.1.1）** [▶ 50:49](https://youtu.be/Q41lIW3VBZo?t=3049)：

- $\beta_n=\sup\{x_n,x_{n+1},x_{n+2},\dots\}$。$n$ 越大，取 sup 的集合越小，所以 $\beta_n$ **遞減**。令 $\beta=\lim_{n\to\infty}\beta_n$，稱為 $\{x_n\}$ 的**上極限**，記 $\limsup_{n\to\infty}x_n$。 [▶ 52:01](https://youtu.be/Q41lIW3VBZo?t=3121)
- $\alpha_n=\inf\{x_n,x_{n+1},\dots\}$ **遞增**，$\alpha=\lim\alpha_n$ 稱為**下極限**，記 $\liminf_{n\to\infty}x_n$。 [▶ 56:41](https://youtu.be/Q41lIW3VBZo?t=3401)
- $\beta$、$\alpha$ 可以是有限數，也可以是 $\pm\infty$。 [▶ 52:32](https://youtu.be/Q41lIW3VBZo?t=3152)

【講義補充】講義用 $\beta_n=\sup\{a_{n+1},a_{n+2},\dots\}$（從第 $n+1$ 項起），差一項不影響極限。

**例** [▶ 53:02](https://youtu.be/Q41lIW3VBZo?t=3182)：

1. $x_n=n$（$n$ 奇）、$-n$（$n$ 偶）：$1,-2,3,-4,\dots$。後面總有奇數項趨近 $\infty$ ⇒ $\beta_n=\infty$，$\limsup=\infty$；同理 $\alpha_n=-\infty$，$\liminf=-\infty$。 [▶ 54:11](https://youtu.be/Q41lIW3VBZo?t=3251)
2. $x_n=-n$：$\beta_n=-n\to-\infty$，$\alpha_n=-\infty$ ⇒ $\limsup=\liminf=-\infty$。 [▶ 56:00](https://youtu.be/Q41lIW3VBZo?t=3360)
3. $x_n=\left(1+\frac1n\right)(-1)^n$：$x_1=-2$，$x_2=\frac32$，$x_3=-\frac43$，……奇數項從 $-2$ 往 $-1$ 走，偶數項從 $\frac32$ 往 1 走。$\limsup=1$，$\liminf=-1$（自己回去 check）。 [▶ 1:00:12](https://youtu.be/Q41lIW3VBZo?t=3612)

【講義補充】例：$1,2,3,1,2,3,\dots$ 的 $\limsup=3$、$\liminf=1$；$0,1,2,\dots$ 的 $\limsup=\liminf=\infty$。

【口頭】[▶ 1:32:22](https://youtu.be/Q41lIW3VBZo?t=5542) 極限存在 ⇔ $\limsup=\liminf$，下次講。

---

## 7. $\varepsilon$-$N$ 說帖

[▶ 1:04:43](https://youtu.be/Q41lIW3VBZo?t=3883)

$\beta=\limsup x_n$ 有限，$\beta_n\downarrow\beta$：$\forall\varepsilon>0\ \exists N$，$n>N$ ⇒ $0\le\beta_n-\beta<\varepsilon$。 [▶ 1:05:46](https://youtu.be/Q41lIW3VBZo?t=3946)

1. **$\beta_n<\beta+\varepsilon$** ⇒ $\sup\{x_{n+1},x_{n+2},\dots\}<\beta+\varepsilon$ ⇒ $x_n<\beta+\varepsilon$，$n>N$。所以**比 $\beta+\varepsilon$ 大的 $x_n$ 頂多有窮個**（只有前面那 $N$ 個不知道）。 [▶ 1:08:57](https://youtu.be/Q41lIW3VBZo?t=4137)
2. **$\beta-\varepsilon<\beta_n=\sup\{x_{n+1},\dots\}$**，$\forall n>N$ ⇒ 不管 $n$ 怎麼取，後面總有人比 $\beta-\varepsilon$ 大 ⇒ **有無窮多個 $x_n>\beta-\varepsilon$**。 [▶ 1:11:08](https://youtu.be/Q41lIW3VBZo?t=4268)

```
        i.m. x_n        |  f.m. x_n
  ----(--------β--------)------------>
     β−ε               β+ε
```

【口頭】[▶ 1:16:08](https://youtu.be/Q41lIW3VBZo?t=4568) 記住：limsup 往右加一點點，右邊頂多有窮項；往左退一點點，這邊就有無窮多項。

**同理 $\alpha=\liminf x_n$** [▶ 1:16:38](https://youtu.be/Q41lIW3VBZo?t=4598)：比 $\alpha-\varepsilon$ 小的 $x_n$ 頂多有窮個；$(\alpha-\varepsilon,\alpha+\varepsilon)$ 裡（比 $\alpha+\varepsilon$ 小的）有無窮多個 $x_n$。

【口頭】[▶ 1:18:08](https://youtu.be/Q41lIW3VBZo?t=4688) $\liminf x_n=-\limsup(-x_n)$。

---

## 8. 點集說帖：最大、最小的 limit point

[▶ 1:19:14](https://youtu.be/Q41lIW3VBZo?t=4754)

令 $S=\{x_n:n=1,2,\dots\}$，$\beta=\limsup x_n$（有限），暫設 $x_i\ne x_j$（$i\ne j$；有同點會原地踏步，暫時拋開）。 [▶ 1:20:46](https://youtu.be/Q41lIW3VBZo?t=4846)

1. **$\beta$ 是 $S$ 的 limit point** [▶ 1:21:18](https://youtu.be/Q41lIW3VBZo?t=4878)：$(\beta-\varepsilon,\beta+\varepsilon)$ 裡有無窮多點。找一點 $x_{n_1}$，再取一半的 $\varepsilon$，裡面又有無窮多點，再找 $x_{n_2}$，……得到 $x_{n_k}\to\beta$。
2. **比 $\beta$ 大的點都不是 limit point** [▶ 1:23:29](https://youtu.be/Q41lIW3VBZo?t=5009)：$\xi>\beta$，取 $\varepsilon$ 使 $\beta+\varepsilon<\xi$ 附近只有有窮多點，當然不是 limit point。
3. 由 1、2：**$\beta$ 為 $S$ 最大的 limit point**；同理 **$\alpha=\liminf x_n$ 為 $S$ 最小的 limit point**。 [▶ 1:24:57](https://youtu.be/Q41lIW3VBZo?t=5097)

**例** [▶ 1:25:27](https://youtu.be/Q41lIW3VBZo?t=5127)：$r_1,r_2,r_3,\dots$ 為 $[0,1]$ 中有理點。當然可以從原始定義去做，但最簡單看：這個點集最大的 limit point 是 1、最小是 0 ⇒ $\limsup r_n=1$，$\liminf r_n=0$。 [▶ 1:28:09](https://youtu.be/Q41lIW3VBZo?t=5289)

【課堂討論】[▶ 1:26:33](https://youtu.be/Q41lIW3VBZo?t=5193) 老師問「這個點集最大的 limit point 是哪一點？」沒人敢回答。【口頭】中國學生比較害羞、內斂，有好有壞；該說的時候不敢說也不是很好。美國人聽演講問很 stupid 的問題也沒關係，大家接受、包容別人表達不同，這是很好的文化。

> ⚠️ 逐字稿缺字：[▶ 1:28:09](https://youtu.be/Q41lIW3VBZo?t=5289) 「limit in rn是等於一」→ 依前句「0 為 S 的最小 limit point」應為 $\liminf r_n=0$。

【講義補充】Remark：(1) 若有 $a_i=a_j$，可把它們看成「再次到訪的旅客，雖是同一個人，其衣著、年歲、樣貌已不相同」。(2) $\limsup$、$\liminf$ 是 $S$ 的幾何性質，與數列的排列無關。

---

## 9. 一頁速查表

- **收縮寫像**：$d(Tx,Ty)\le\lambda d(x,y)$，$\lambda<1$ **常數**，$X$ complete ⇒ 有固定點。證：$x_{n+1}=Tx_n$，$d(x_n,x_{n+1})\le\lambda^{n-1}d(x_1,x_2)$ ⇒ Cauchy ⇒ $x_n\to x$，$Tx=\lim Tx_n=\lim x_{n+1}=x$。
- **$\lambda$ 不能隨點變**：$y=\frac12(x+\sqrt{x^2+4})$，$0<y'<1$，無固定點。
- **Lipschitz**：$|\varphi(x)-\varphi(y)|\le M|x-y|$（斜率夾在 $\pm M$）⇒ 連續。
- **Picard**：$y'=f(x,y)$，$y(x_0)=y_0$，$f$ 連續且對 $y$ Lipschitz ⇒ $T[y]=y_0+\int_{x_0}^xf(t,y(t))dt$ 在 $C[x_0-\delta,x_0+\delta]$ 上 $\|T y_1-Ty_2\|\le M\delta\|y_1-y_2\|$；$\delta<\frac1M$ ⇒ 收縮 ⇒ 局部存在唯一。
- **不唯一**：$y'=\sqrt y$，$y(0)=0$：$y\equiv0$ 與 $y=\frac{x^2}4$。
- **$\limsup x_n=\lim_n\sup_{k\ge n}x_k$**（遞減極限）；**$\liminf=\lim_n\inf_{k\ge n}x_k$**（遞增極限）。
- **$\varepsilon$-$N$**：$>\beta+\varepsilon$ 的頂多有窮個、$>\beta-\varepsilon$ 的有無窮多個。**點集**：$\limsup$ = 最大 limit point，$\liminf$ = 最小 limit point。

---

## 10. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| $\limsup$、$\liminf$，極限存在 ⇔ 兩者相等 | 第 27 集起 正項級數（root test、ratio test） |
| $C[a,b]$ complete | 第 54 集起 函數列、均勻收斂 |
| 固定點、Lipschitz | 多變數反函數定理（下學期） |

---

## 附：本集一句話總結

> **complete metric space 上的收縮寫像（$\lambda<1$ 為常數）一定有唯一的固定點——拿它在連續函數空間上找 $T[y]=y$，就得到微分方程 $y'=f(x,y)$ 的局部存在唯一解（要 Lipschitz 條件）；第八章開場：上極限、下極限是點集最大、最小的 limit point。**

---

## ⚠️ 待確認清單

1. 上課日期：逐字稿和講義都沒寫。

---

*筆記依據陳金次教授「高等微積分」單元 26 錄影逐字稿（whisper large-v3-turbo，1:32:50）與講義 `24_講義_連續函數諸性質(1).pdf`、`27_講義_正項級數(1).pdf` 整理。*
