---
course: 高等微積分（臺大數學系，101 學年度）
episode: 33
lecture: 單元 33
date: 待補
video: https://youtu.be/AsaLStfeuP8
notes: 講義 `33_講義_凸函數與不等式(1).pdf`（第九章）§9.1 凸函數（定義 9.1、9.2、定理 9.1、9.2、Lemma 9.1、例 1–3）、§9.2 有關不等式 a. 加權平均不等式、b. Young 不等式、c. Hölder 不等式（離散型）pp. 1–6
---

# 第 33 集 · 單元 33：凸函數與不等式 [▶ 影片](https://youtu.be/AsaLStfeuP8)

← 上一集：[32](32-weighted-average-abel-theorem-uniqueness.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[34](34-minkowski-jensen-cauchy-mvt.md) →

> **課程**：高等微積分（Advanced Calculus），臺大數學系，NTU OCW 101 學年度 — 第 33 集（下學期第一講）
> **講者**：陳金次教授
> **來源**：YouTube 錄影逐字稿（1:40:57，whisper large-v3-turbo）＋ 講義 `33_講義_凸函數與不等式(1).pdf` pp. 1–6
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【課堂討論】` 講者問、學生答
> - `【講義補充】` 講義有、課堂沒講
> - `⚠️ 逐字稿缺字` 字幕聽錯；寫出原字幕和修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：「凸函數」聽成「突然處／康飛方園／combex／Convacs」，「均值定理」聽成「君子定理／均資定義」，「Hölder 不等式」聽成「Horiginal 不等待世／Hodier／Hodea／Hotel／後條／後來不等字」，「Minkowski 不等式」聽成「Mechoise／Milkoe／μ寇一次」，「Young 不等式」聽成「Yance／樣子不等式／樣式不等式」，「嚴格遞增」聽成「嚴格抵爭／遞生」，「$1-t$」常聽成「E減掉T／e減t」，「$\tan$」聽成「Tanin／碳音／Tennine」，「$\theta$」聽成「Ceta／系達／系拉」，「加權」聽成「家權／加全」，「算術」聽成「算數／算住」，「幾何」聽成「極合／幾個」，「等號成立」聽成「等到成立」，「習題課」聽成「演習課」。以下一律用正確的字。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 均值定理與單調函數](#1-均值定理與單調函數)
- [2. 凸函數：幾何觀點與分析說帖](#2-凸函數幾何觀點與分析說帖)
- [3. $f'$ 遞增 ⇒ $f$ 凸](#3-f-遞增--f-凸)
- [4. 二階導數判別與 $-\ln x$](#4-二階導數判別與--ln-x)
- [5. Lemma 9.1：$n$ 個點的凸不等式](#5-lemma-91n-個點的凸不等式)
- [6. 例：$\sin$ 與外切多邊形](#6-例sin-與外切多邊形)
- [7. 加權平均不等式（算幾不等式）](#7-加權平均不等式算幾不等式)
- [8. Young 不等式](#8-young-不等式)
- [9. Hölder 不等式（離散型）](#9-hölder-不等式離散型)
- [10. 一頁速查表](#10-一頁速查表)
- [11. 與後續集數的連結](#11-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 講義 |
|---|---|---|
| 均值定理、單調 | [▶ 00:33](https://youtu.be/AsaLStfeuP8?t=33) | — |
| 凸函數定義 | [▶ 09:17](https://youtu.be/AsaLStfeuP8?t=557) | 定義 9.1、9.2 |
| $f'\nearrow$ ⇒ 凸 | [▶ 26:20](https://youtu.be/AsaLStfeuP8?t=1580) | 定理 9.1 |
| $f''$、$-\ln x$ | [▶ 43:43](https://youtu.be/AsaLStfeuP8?t=2623) | 定理 9.2、例 1 |
| Lemma 9.1 | [▶ 49:07](https://youtu.be/AsaLStfeuP8?t=2947) | Lemma 9.1 |
| 例 | [▶ 56:23](https://youtu.be/AsaLStfeuP8?t=3383) | 例 2、3 |
| 加權算幾 | [▶ 1:11:11](https://youtu.be/AsaLStfeuP8?t=4271) | §9.2 a |
| Young、Hölder | [▶ 1:23:25](https://youtu.be/AsaLStfeuP8?t=5005) | §9.2 b、c |

---

## 1. 均值定理與單調函數

[▶ 00:00](https://youtu.be/AsaLStfeuP8?t=0)

【口頭】上學期介紹過 Hölder 不等式、Minkowski 不等式，但沒有證明。那些都是從凸函數導出來的，所以這一章先介紹凸函數。

**均值定理（Mean Value Theorem）** [▶ 00:33](https://youtu.be/AsaLStfeuP8?t=33)：$f$ 在 $[a,b]$ 連續、在 $(a,b)$ 可導，則存在 $c\in(a,b)$ 使
$$
f(b)-f(a)=f'(c)(b-a).
$$

**單調（monotone）** [▶ 02:19](https://youtu.be/AsaLStfeuP8?t=139)：

- $f$ **遞增**（increasing）：$x<y$ ⇒ $f(x)\le f(y)$；
- $f$ **嚴格遞增**（strictly increasing）：$x<y$ ⇒ $f(x)<f(y)$；
- $f$ 遞減 ⇔ $-f$ 遞增。 [▶ 04:17](https://youtu.be/AsaLStfeuP8?t=257)

**定理**：$f'>0$ on $(a,b)$ ⇒ $f$ 嚴格遞增。 [▶ 05:03](https://youtu.be/AsaLStfeuP8?t=303)

證：$x<y$，均值定理 $f(y)-f(x)=f'(z)(y-x)$，$z\in(x,y)$。$f'(z)>0$、$y-x>0$ ⇒ $f(y)>f(x)$。 $\square$

**Remark**：$f'\ge0$ ⇒ $f$ 遞增（可能有等號：$f'=0$ 的一段上函數值相等）。 [▶ 07:09](https://youtu.be/AsaLStfeuP8?t=429)

---

## 2. 凸函數：幾何觀點與分析說帖

[▶ 09:17](https://youtu.be/AsaLStfeuP8?t=557)

**幾何觀點** [▶ 10:02](https://youtu.be/AsaLStfeuP8?t=602)：往上翹的函數叫凸函數（convex function）。$\Gamma=\{(x,f(x)):a<x<b\}$；$\Gamma$ 上任意兩點 $P,Q$，線段 $PQ$ 恆在 $\Gamma$ 的上方。

【口頭】[▶ 12:34](https://youtu.be/AsaLStfeuP8?t=754) 這只是看圖說話，數學不能光看圖說話，要把不等式導出來。

**分析說帖** [▶ 13:23](https://youtu.be/AsaLStfeuP8?t=803)：$P=(x_1,f(x_1))$，$Q=(x_2,f(x_2))$，$l(x)$ 是直線 $PQ$。「$PQ$ 在上方」就是 $f(x)\le l(x)$（$x_1<x<x_2$）。

1. 引進參數 $t$： [▶ 15:29](https://youtu.be/AsaLStfeuP8?t=929)
$$
x=x_1+t(x_2-x_1)=(1-t)x_1+tx_2,\qquad0<t<1 .
$$
2. 求 $l(x)$ [▶ 19:05](https://youtu.be/AsaLStfeuP8?t=1145)：老師用相似三角形：$l(x)=f(x_1)+l_0(x)$，其中 $l_0$ 是過 $P$ 的平行線以上的高度，
$$
\frac{l_0(x)}{x-x_1}=\frac{l_0(x_2)}{x_2-x_1}\ \Rightarrow\ l_0(x)=t\,l_0(x_2)=t\left[f(x_2)-f(x_1)\right].
$$
   所以 $l(x)=(1-t)f(x_1)+tf(x_2)$。 [▶ 22:38](https://youtu.be/AsaLStfeuP8?t=1358)

【講義補充】講義用 $l(x)=px+q$ 直接算：$l(x)=(1-t)(px_1+q)+t(px_2+q)=(1-t)l(x_1)+tl(x_2)$，又 $l(x_i)=f(x_i)$。

> ⚠️ 逐字稿缺字：[▶ 16:39](https://youtu.be/AsaLStfeuP8?t=999)–[▶ 18:26](https://youtu.be/AsaLStfeuP8?t=1106) 老師先想用 $l(x)=ax+by+c$ 推，覺得符號不好（「這個符號這樣不太好」），改用相似三角形。

**定義 9.1（凸）** [▶ 23:33](https://youtu.be/AsaLStfeuP8?t=1413)：
$$
f((1-t)x_1+tx_2)\le(1-t)f(x_1)+tf(x_2),\qquad\forall x_1,x_2\in(a,b),\ 0<t<1 .
$$

**定義 9.2（嚴凸，strictly convex）** [▶ 24:03](https://youtu.be/AsaLStfeuP8?t=1443)：上式對 $x_1\ne x_2$ 都是嚴格 $<$；也就是等號只在 $x_1=x_2$ 時成立。

---

## 3. $f'$ 遞增 ⇒ $f$ 凸

[▶ 26:20](https://youtu.be/AsaLStfeuP8?t=1580)

【口頭】凸函數的切線斜率從負的慢慢增加、變成 0、再變成正的——看來 $f'$ 遞增可以保證 $f$ 凸。

**定理 9.1**：$f'$ 在 $(a,b)$ 嚴格遞增 ⇒ $f$ 嚴凸。 [▶ 27:28](https://youtu.be/AsaLStfeuP8?t=1648)

【課堂討論】[▶ 29:05](https://youtu.be/AsaLStfeuP8?t=1745) 老師寫成「$f'>0$」，學生更正應是「$f'$ 遞增」；老師：「謝謝，還沒有睡醒。」

**先看簡單的情形 $t=\frac12$** [▶ 30:18](https://youtu.be/AsaLStfeuP8?t=1818)：$\bar x=\frac{x_1+x_2}2$，要證 $2f(\bar x)<f(x_1)+f(x_2)$，即
$$
f(\bar x)-f(x_1)<f(x_2)-f(\bar x).
$$
均值定理：左 $=f'(z_1)(\bar x-x_1)$，右 $=f'(z_2)(x_2-\bar x)$，$x_1<z_1<\bar x<z_2<x_2$。中點兩段寬度相等，消掉 ⇒ 要問 $f'(z_1)<f'(z_2)$：$f'$ 嚴格遞增、$z_1<z_2$，Yes。 [▶ 33:33](https://youtu.be/AsaLStfeuP8?t=2013)

**一般 $t$（copy 中點的做法）** [▶ 35:20](https://youtu.be/AsaLStfeuP8?t=2120)：$\bar x=(1-t)x_1+tx_2$。把 $f(\bar x)$ 拆成 $(1-t)f(\bar x)+tf(\bar x)$，要證
$$
(1-t)\left[f(\bar x)-f(x_1)\right]<t\left[f(x_2)-f(\bar x)\right].
$$

1. 左 $=(1-t)f'(z_1)(\bar x-x_1)$，$\bar x-x_1=t(x_2-x_1)$ ⇒ 左 $=t(1-t)(x_2-x_1)f'(z_1)$。 [▶ 37:42](https://youtu.be/AsaLStfeuP8?t=2262)
2. 右 $=tf'(z_2)(x_2-\bar x)$，$x_2-\bar x=(1-t)(x_2-x_1)$ ⇒ 右 $=t(1-t)(x_2-x_1)f'(z_2)$。 [▶ 38:54](https://youtu.be/AsaLStfeuP8?t=2334)
3. $t(1-t)(x_2-x_1)>0$ 消掉，要問 $f'(z_1)<f'(z_2)$，$z_1<\bar x<z_2$，Yes。 $\square$ [▶ 40:57](https://youtu.be/AsaLStfeuP8?t=2457)

【口頭】[▶ 39:54](https://youtu.be/AsaLStfeuP8?t=2394) 這邊 $1-t$，那邊就跑出一個 $t$；這邊 $t$，那邊跑出 $1-t$——配合得天衣無縫。

**系**：$f'$ 遞增（不一定嚴格）⇒ $f$ 凸。因為 $z_1<z_2$ 只能保證 $f'(z_1)\le f'(z_2)$，可能有等號。 [▶ 42:31](https://youtu.be/AsaLStfeuP8?t=2551)

---

## 4. 二階導數判別與 $-\ln x$

[▶ 43:43](https://youtu.be/AsaLStfeuP8?t=2623)

**例 1**：$f(x)=-\ln x$，$x\in(0,\infty)$。$f'(x)=-\frac1x$ 嚴格遞增 ⇒ $f$ 嚴凸。 [▶ 44:58](https://youtu.be/AsaLStfeuP8?t=2698)

【口頭】[▶ 44:19](https://youtu.be/AsaLStfeuP8?t=2659) 這是一切不等式的根源：Hölder 不等式、加權平均不等式、Minkowski 不等式，都從這個函數看出來。

**定理 9.2** [▶ 47:21](https://youtu.be/AsaLStfeuP8?t=2841)：

- $f''>0$ on $(a,b)$ ⇒ $f'$ 嚴格遞增 ⇒ $f$ 嚴凸；
- $f''\ge0$ on $(a,b)$ ⇒ $f'$ 遞增 ⇒ $f$ 凸。

---

## 5. Lemma 9.1：$n$ 個點的凸不等式

[▶ 49:07](https://youtu.be/AsaLStfeuP8?t=2947)

令 $\alpha_1=1-t$，$\alpha_2=t$，定義就是 $f(\alpha_1x_1+\alpha_2x_2)\le\alpha_1f(x_1)+\alpha_2f(x_2)$，$\alpha_1+\alpha_2=1$，$\alpha_i>0$。

**Lemma 9.1** [▶ 50:09](https://youtu.be/AsaLStfeuP8?t=3009)：$f$ 在 $(a,b)$ 凸，$\sum_{i=1}^n\alpha_i=1$，$\alpha_i>0$，$x_i\in(a,b)$，則
$$
f(\alpha_1x_1+\cdots+\alpha_nx_n)\le\alpha_1f(x_1)+\cdots+\alpha_nf(x_n).
$$
若 $f$ 嚴凸，等號成立 ⇔ $x_1=\cdots=x_n$。

**證明（$n=3$，一般用數學歸納法）** [▶ 51:45](https://youtu.be/AsaLStfeuP8?t=3105)：
$$
\begin{aligned}
f(\alpha_1x_1+\alpha_2x_2+\alpha_3x_3)&=f\left(\alpha_1x_1+(\alpha_2+\alpha_3)\left[\frac{\alpha_2}{\alpha_2+\alpha_3}x_2+\frac{\alpha_3}{\alpha_2+\alpha_3}x_3\right]\right)\\
&\le\alpha_1f(x_1)+(\alpha_2+\alpha_3)f\left(\frac{\alpha_2}{\alpha_2+\alpha_3}x_2+\frac{\alpha_3}{\alpha_2+\alpha_3}x_3\right)\\
&\le\alpha_1f(x_1)+(\alpha_2+\alpha_3)\left[\frac{\alpha_2}{\alpha_2+\alpha_3}f(x_2)+\frac{\alpha_3}{\alpha_2+\alpha_3}f(x_3)\right]\\
&=\alpha_1f(x_1)+\alpha_2f(x_2)+\alpha_3f(x_3).
\end{aligned}
$$
【口頭】把方括號看作一個點，$\alpha_1$ 和 $\alpha_2+\alpha_3$ 看作兩個權，加起來是 1，套 $n=2$；方括號裡兩個係數加起來又是 1，再套一次，分母就消掉了。

【講義補充】講義是先把 $x_1,x_2$ 合併（提出 $\alpha_1+\alpha_2$），方法相同。

---

## 6. 例：$\sin$ 與外切多邊形

[▶ 56:23](https://youtu.be/AsaLStfeuP8?t=3383)

**例 2**：$x,y,z\in(0,\pi)$，
$$
\sin\frac{x+y+z}3\ge\frac{\sin x+\sin y+\sin z}3 .
$$
$\sin$ 在 $(0,\pi)$ 不是凸的，但 $-\sin$ 是（嚴凸）。取 $\alpha_i=\frac13$：$-\sin\left(\frac x3+\frac y3+\frac z3\right)\le\frac13(-\sin x)+\frac13(-\sin y)+\frac13(-\sin z)$。等號只在 $x=y=z$。 [▶ 58:58](https://youtu.be/AsaLStfeuP8?t=3538)

**例 3：外切於單位圓的四邊形中，正方形面積最小** [▶ 1:02:24](https://youtu.be/AsaLStfeuP8?t=3744)

1. 連圓心和切點，把四邊形切成 4 塊；每塊是兩個全等直角三角形，角度 $\theta_i$，對邊長 $\tan\theta_i$（半徑 1）⇒ 每塊面積 $2\cdot\frac12\tan\theta_i=\tan\theta_i$。 [▶ 1:04:11](https://youtu.be/AsaLStfeuP8?t=3851)
2. 面積 $A=\tan\theta_1+\tan\theta_2+\tan\theta_3+\tan\theta_4$；圓心角總和 $360°$ ⇒ $\theta_1+\cdots+\theta_4=\pi$，$0<\theta_i<\frac\pi2$。 [▶ 1:05:44](https://youtu.be/AsaLStfeuP8?t=3944)
3. $\tan$ 在 $(0,\frac\pi2)$ 嚴凸： [▶ 1:07:26](https://youtu.be/AsaLStfeuP8?t=4046)
$$
\frac14\sum\tan\theta_i\ge\tan\frac{\theta_1+\cdots+\theta_4}4=\tan\frac\pi4=1\ \Rightarrow\ A\ge4 .
$$
4. 等號 ⇔ 四個 $\theta_i$ 相等，即正方形。$n$ 邊形一樣。 [▶ 1:09:31](https://youtu.be/AsaLStfeuP8?t=4171)

> ⚠️ 逐字稿缺字：[▶ 1:08:01](https://youtu.be/AsaLStfeuP8?t=4081) 「1分之1F θ1 … 小於等於 F 四分之一」→ 應為 $\frac14f(\theta_1)+\cdots\ge f\left(\frac{\theta_1+\cdots+\theta_4}4\right)$；老師隨後自己改成「大於等於」。

【講義補充】講義的例 3 用**三角形**：$\theta_1+\theta_2+\theta_3=\pi$，面積 $\ge3\tan\frac\pi3=3\sqrt3$，正三角形最小。

---

## 7. 加權平均不等式（算幾不等式）

[▶ 1:11:11](https://youtu.be/AsaLStfeuP8?t=4271)

**等權**：$a_i>0$，算術平均 $A=\frac1na_1+\cdots+\frac1na_n$，幾何平均 $G=a_1^{1/n}\cdots a_n^{1/n}$；高中學過 $G\le A$，等號 ⇔ $a_1=\cdots=a_n$。 [▶ 1:12:59](https://youtu.be/AsaLStfeuP8?t=4379)

**加權** [▶ 1:14:00](https://youtu.be/AsaLStfeuP8?t=4440)：$\alpha_i>0$，$\sum\alpha_i=1$，
$$
A=\alpha_1a_1+\cdots+\alpha_na_n,\qquad G=a_1^{\alpha_1}\cdots a_n^{\alpha_n}\qquad(a_i>0,\ \text{不然開 }\alpha_i\text{ 次方會出問題}).
$$
**定理**：$G\le A$，等號 ⇔ $a_1=\cdots=a_n$。 [▶ 1:16:30](https://youtu.be/AsaLStfeuP8?t=4590)

**證明** [▶ 1:17:19](https://youtu.be/AsaLStfeuP8?t=4639)：$f(x)=-\ln x$ 在 $(0,\infty)$ 嚴凸，套 Lemma 9.1：
$$
-\ln(\alpha_1a_1+\cdots+\alpha_na_n)\le-\alpha_1\ln a_1-\cdots-\alpha_n\ln a_n
$$
變號：$\ln A\ge\ln\left(a_1^{\alpha_1}\cdots a_n^{\alpha_n}\right)=\ln G$。$\ln$ 嚴格遞增 ⇒ $A\ge G$；等號 ⇔ $a_1=\cdots=a_n$。 $\square$ [▶ 1:21:55](https://youtu.be/AsaLStfeuP8?t=4915)

---

## 8. Young 不等式

[▶ 1:23:25](https://youtu.be/AsaLStfeuP8?t=5005)

【口頭】Hölder 不等式其實是從加權算幾來的，中間有一個特別的名字叫 Young 不等式。

**Young 不等式** [▶ 1:23:55](https://youtu.be/AsaLStfeuP8?t=5035)：$a,b>0$，$\frac1p+\frac1q=1$（$p,q>1$），則
$$
\frac{a^p}p+\frac{b^q}q\ge ab,\qquad\text{等號}\Leftrightarrow a^p=b^q .
$$
證 [▶ 1:25:10](https://youtu.be/AsaLStfeuP8?t=5110)：$a^p$、$b^q$ 兩數，權 $\frac1p+\frac1q=1$，加權算幾：
$$
\frac1p(a^p)+\frac1q(b^q)\ge(a^p)^{1/p}(b^q)^{1/q}=ab .\qquad\square
$$

> ⚠️ 待確認：講義 §9.2 b 寫「等號成立 ⇔ $a=b$」，但說明最後一行寫「⇔ $a^p=b^q$」；老師口頭也是 $a^p=b^q$。後者才對，前者應是講義筆誤。

【口頭】[▶ 1:26:40](https://youtu.be/AsaLStfeuP8?t=5200) 不要小看這個不等式，Hölder 不等式馬上就從這裡出來。

---

## 9. Hölder 不等式（離散型）

[▶ 1:26:40](https://youtu.be/AsaLStfeuP8?t=5200)

**Hölder 不等式**：$a_i,b_i>0$，$\frac1p+\frac1q=1$，$p,q>1$，則
$$
a_1b_1+\cdots+a_nb_n\le\left(a_1^p+\cdots+a_n^p\right)^{1/p}\left(b_1^q+\cdots+b_n^q\right)^{1/q}.\qquad(\star)
$$
即 $\sum a_ib_i\le\|a\|_p\|b\|_q$。

【口頭】[▶ 1:27:10](https://youtu.be/AsaLStfeuP8?t=5230) $\frac1p$、$\frac1q$ 都小於 1，所以 $p,q>1$。

**證明**：

1. **齊次性** [▶ 1:29:21](https://youtu.be/AsaLStfeuP8?t=5361)：$a\to\lambda a$、$b\to\mu b$，左邊多 $\lambda\mu$；右邊 $(\lambda^p\cdots)^{1/p}$ 跑出 $\lambda$、另一個跑出 $\mu$ ⇒ 也多 $\lambda\mu$，消掉。所以 $(\star)$ 對 $a,b$ 成立 ⇔ 對 $\lambda a,\mu b$ 成立。
2. 只要證 $\|a\|_p=\|b\|_q=1$ 的情形（單位向量）。 [▶ 1:31:01](https://youtu.be/AsaLStfeuP8?t=5461)
3. Young：$a_ib_i\le\frac1pa_i^p+\frac1qb_i^q$，$i=1,\dots,n$，加起來： [▶ 1:34:29](https://youtu.be/AsaLStfeuP8?t=5669)
$$
\sum a_ib_i\le\frac1p\sum a_i^p+\frac1q\sum b_i^q=\frac1p+\frac1q=1=\|a\|_p\|b\|_q .\qquad\square
$$

**等號** [▶ 1:32:59](https://youtu.be/AsaLStfeuP8?t=5579)：單位向量時，等號 ⇔ 每個 $a_i^p=b_i^q$。一般情形乘上 $\lambda,\mu$ 後不會相等，但**成比例**： [▶ 1:37:26](https://youtu.be/AsaLStfeuP8?t=5846)
$$
\frac{a_1^p}{b_1^q}=\frac{a_2^p}{b_2^q}=\cdots=\frac{a_n^p}{b_n^q}.
$$
【口頭】你們自己把它理解一下。

【講義補充】講義寫成 $|a_ib_i|$、$|a_i|^p$ 的形式（$a_i,b_i$ 可正可負），等號 ⇔ $|a_i|^p=\lambda|b_i|^q$，$\lambda=\frac{\|a\|_p^p}{\|b\|_q^q}$。另有 Remark：$n\to\infty$ 照樣成立；$p=1$、$q=\infty$ 時 $\sum|a_ib_i|\le\|a\|_1\|b\|_\infty$；以及連續型 $\int|fg|\le\|f\|_p\|g\|_q$（Lebesgue 積分）。

【口頭】[▶ 1:39:48](https://youtu.be/AsaLStfeuP8?t=5988) Minkowski 不等式從 Hölder 馬上可以導出來，下節課再證。下禮拜是習題課，助教上。

---

## 10. 一頁速查表

- **均值定理** ⇒ $f'>0$ 嚴格遞增；$f'\ge0$ 遞增。
- **凸**：$f((1-t)x_1+tx_2)\le(1-t)f(x_1)+tf(x_2)$。嚴凸：$x_1\ne x_2$ 時嚴格。由弦 $l(x)=(1-t)f(x_1)+tf(x_2)$ 得來。
- **定理 9.1**：$f'$ 嚴增 ⇒ 嚴凸。關鍵：$(1-t)[f(\bar x)-f(x_1)]=t(1-t)(x_2-x_1)f'(z_1)$，右邊同式換 $z_2$，$z_1<z_2$。
- **定理 9.2**：$f''>0$ ⇒ 嚴凸；$f''\ge0$ ⇒ 凸。$-\ln x$、$\tan x$（$(0,\frac\pi2)$）、$-\sin x$（$(0,\pi)$）嚴凸。
- **Lemma 9.1**：$f(\sum\alpha_ix_i)\le\sum\alpha_if(x_i)$；歸納：提出 $\alpha_2+\alpha_3$。
- **外切 $n$ 邊形**：$A=\sum\tan\theta_i\ge n\tan\frac\pi n$，正 $n$ 邊形最小。
- **加權算幾**：$\sum\alpha_ia_i\ge\prod a_i^{\alpha_i}$（$-\ln$ 凸）。
- **Young**：$\frac{a^p}p+\frac{b^q}q\ge ab$（加權算幾，權 $\frac1p,\frac1q$）。
- **Hölder**：$\sum a_ib_i\le\|a\|_p\|b\|_q$。齊次 ⇒ 化成單位向量 ⇒ Young 加總得 $\frac1p+\frac1q=1$。等號：$a_i^p/b_i^q$ 為常數。

---

## 11. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| Hölder ⇒ Minkowski 不等式、連續型 Hölder | 第 34 集 |
| 均值定理的推廣（廣義均值定理）、L'Hospital | 第 34–35 集起（講義定理 9.3–9.6） |
| Hölder／Minkowski 補上了前面 $p$-norm 三角不等式的證明 | 回頭看第 19 集 metric space |

---

## 附：本集一句話總結

> **凸函數就是「弦在曲線上方」：$f((1-t)x_1+tx_2)\le(1-t)f(x_1)+tf(x_2)$；用均值定理可證 $f'$ 遞增（或 $f''\ge0$）就凸，再推廣到 $n$ 個點。套在 $-\ln x$ 上得到加權算幾不等式，權取 $\frac1p,\frac1q$ 就是 Young 不等式，把向量化成單位長再把 Young 加起來，就是 Hölder 不等式。**

---

## ⚠️ 待確認清單

1. 講義 Young 不等式「等號成立 ⇔ $a=b$」應為「$a^p=b^q$」？
2. 上課日期：逐字稿和講義都沒寫。

---

*筆記依據陳金次教授「高等微積分」單元 33 錄影逐字稿（whisper large-v3-turbo，1:40:57）與講義 `33_講義_凸函數與不等式(1).pdf` 整理。*
