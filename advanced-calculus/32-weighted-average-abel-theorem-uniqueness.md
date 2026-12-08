---
course: 高等微積分（臺大數學系，101 學年度）
episode: 32
lecture: 單元 32
date: 待補
video: https://youtu.be/DZBA2YVXdiM
notes: 講義 `27_講義_正項級數(1).pdf`（第八章）§8.9.3 加權平均（定理 8.15 諸權凋萎定理及證明、Remark、定理 8.17 古典和 ⇒ Césaro 和、定理 8.18 Abel limit theorem、定理 8.19 Césaro 和 ⇒ Abel 和）、§8.8.4 解析函數的唯一定理（定理 8.15、8.16）pp. 26–32
---

# 第 32 集 · 單元 32：諸權凋萎定理、Abel 定理、冪級數唯一定理 [▶ 影片](https://youtu.be/DZBA2YVXdiM)

← 上一集：[31](31-complex-exp-log-cesaro-abel-sums.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[33](33-convex-functions-and-inequalities.md) →

> **課程**：高等微積分（Advanced Calculus），臺大數學系，NTU OCW 101 學年度 — 第 32 集（上學期最後一講）
> **講者**：陳金次教授
> **來源**：YouTube 錄影逐字稿（1:48:30，whisper large-v3-turbo）＋ 講義 `27_講義_正項級數(1).pdf` pp. 26–32
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【講義補充】` 講義有、課堂沒講
> - `⚠️ 逐字稿缺字` 字幕聽錯；寫出原字幕和修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：「諸權凋萎」聽成「朱全雕尾／住權雕尾／猪圈雕尾／前段要雕尾」，「加權平均」聽成「家群平均／價錢平均」，「Cesàro」聽成「喜沙羅／希薩洛／洗澡」，「Abel」聽成「阿比爾／阿錶／阿貝爾／RBL」，「Apostol」聽成「阿波斯特」，「冪級數」聽成「密集數／密基礎」，「Cauchy–Riemann equations」聽成「Colation Remain Equation／Koji-Ru-Minggui」，「Cauchy」聽成「Cossey／coxy／科學」，「Cauchy 積分定理」聽成「coxy基因定理」，「均值定理／Rolle 定理」聽成「君子定理／弱勢定理」，「複變函數」聽成「負編談書／互變難處」，「解析（analytic）」聽成「Analypt」，「連續」聽成「黏去」。以下一律用正確的字。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 諸權凋萎定理與證明](#1-諸權凋萎定理與證明)
- [2. 古典和 ⇒ Cesàro 和](#2-古典和--cesàro-和)
- [3. Abel 定理：古典和 ⇒ Abel 和](#3-abel-定理古典和--abel-和)
- [4. Cesàro 和 ⇒ Abel 和](#4-cesàro-和--abel-和)
- [5. 複變導數為什麼那麼強：Cauchy–Riemann 方程](#5-複變導數為什麼那麼強cauchyriemann-方程)
- [6. 複變函數沒有均值定理](#6-複變函數沒有均值定理)
- [7. 冪級數唯一定理](#7-冪級數唯一定理)
- [8. 例：唯一定理的應用](#8-例唯一定理的應用)
- [9. 一頁速查表](#9-一頁速查表)
- [10. 與後續集數的連結](#10-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 講義 |
|---|---|---|
| 諸權凋萎定理 | [▶ 00:00](https://youtu.be/DZBA2YVXdiM?t=0) | 定理 8.15 |
| 古典 ⇒ Cesàro | [▶ 18:39](https://youtu.be/DZBA2YVXdiM?t=1119) | 定理 8.17 |
| Abel 定理 | [▶ 21:51](https://youtu.be/DZBA2YVXdiM?t=1311) | 定理 8.18 |
| Cesàro ⇒ Abel | [▶ 33:56](https://youtu.be/DZBA2YVXdiM?t=2036) | 定理 8.19 |
| 複變導數、C–R 方程 | [▶ 53:06](https://youtu.be/DZBA2YVXdiM?t=3186) | — |
| 沒有均值定理 | [▶ 1:28:13](https://youtu.be/DZBA2YVXdiM?t=5293) | — |
| 冪級數唯一定理 | [▶ 1:20:28](https://youtu.be/DZBA2YVXdiM?t=4828) | 定理 8.16 |
| 例 | [▶ 1:43:39](https://youtu.be/DZBA2YVXdiM?t=6219) | — |

---

## 1. 諸權凋萎定理與證明

[▶ 00:00](https://youtu.be/DZBA2YVXdiM?t=0)

**定理 8.15（諸權凋萎定理）**：

- **連續版**：$\alpha_i(t)\ge0$，$\sum_i\alpha_i(t)=1$；固定 $i$，$\lim_{t\to1^-}\alpha_i(t)=0$。若 $\lim_{i\to\infty}a_i=a$，則
$$
\varphi(t)=\sum_i\alpha_i(t)a_i\to a\qquad(t\to1^-).
$$
- **離散版** [▶ 03:16](https://youtu.be/DZBA2YVXdiM?t=196)：$\alpha_i(n)\ge0$，$\sum_i\alpha_i(n)=1$；固定 $i$，$\lim_{n\to\infty}\alpha_i(n)=0$。若 $a_i\to a$，則 $\varphi_n=\sum_i\alpha_i(n)a_i\to a$。

【口頭】[▶ 02:11](https://youtu.be/DZBA2YVXdiM?t=131) 固定一個 $i$，$t\to1$ 時這個權慢慢凋萎。想像唐明皇和楊貴妃：楊貴妃在馬嵬坡死了，變成太真仙子，唐明皇念念不忘，「三千寵愛在一身」，愛隨楊貴妃而去。兩個版本精神上一樣。

**證明（連續版）** [▶ 05:41](https://youtu.be/DZBA2YVXdiM?t=341)：

1. $a_i\to a$：給定 $\varepsilon$，$\exists N$，$|a_i-a|<\varepsilon$（$i>N$）。 [▶ 06:44](https://youtu.be/DZBA2YVXdiM?t=404)
2. $\sum\alpha_i=1$ ⇒ $\varphi(t)-a=\sum_i\alpha_i(t)(a_i-a)$。拆兩段： [▶ 07:16](https://youtu.be/DZBA2YVXdiM?t=436)
$$
|\varphi(t)-a|\le\underbrace{\sum_{i\le N}\alpha_i(t)|a_i-a|}_{①}+\underbrace{\sum_{i>N}\alpha_i(t)|a_i-a|}_{②}.
$$
3. ② $<\varepsilon\sum_i\alpha_i(t)\le\varepsilon$。 [▶ 09:01](https://youtu.be/DZBA2YVXdiM?t=541)
4. ① 只有有窮項，$t\to1^-$ 時每一項都凋萎 ⇒ ① $\to0$。 [▶ 10:05](https://youtu.be/DZBA2YVXdiM?t=605)
5. 所以 $\limsup_{t\to1^-}|\varphi(t)-a|\le\varepsilon$；$\varepsilon$ 任意 ⇒ $=0$ ⇒ $\varphi(t)\to a$。 $\square$ [▶ 10:46](https://youtu.be/DZBA2YVXdiM?t=646)

**Remark** [▶ 13:03](https://youtu.be/DZBA2YVXdiM?t=783)：

1. 函數的 limsup：$\limsup_{t\to1^-}g(t)=\lim_{\varepsilon\to0}\sup_{1-\varepsilon<t<1}g(t)$，概念和數列的 limsup 一樣。 [▶ 13:44](https://youtu.be/DZBA2YVXdiM?t=824)
2. 【講義補充】$0\le t<1$ 不必要，$t$ 可定義在任何區間（例如 $t\to\infty$），證明照樣成立。

【口頭】[▶ 16:41](https://youtu.be/DZBA2YVXdiM?t=1001) 去讀 Apostol 的書，一個定義、一個證明，不講道理，你證完也不曉得那就是諸權凋萎。用諸權凋萎統一來看這些和，就一目了然。「課本不會有諸權凋萎定理，這是我給它命名的。」

【講義補充】「在天願做比翼鳥，在地願為連理枝。楊貴妃獲唐明皇無盡的愛，愛隨魂去，成了太真仙子，仍然一身是愛。」

---

## 2. 古典和 ⇒ Cesàro 和

[▶ 18:39](https://youtu.be/DZBA2YVXdiM?t=1119)

**定理 8.17**：$S_n\to S$ ⇒ $C_n=\frac{S_1+\cdots+S_n}n\to S$。

【口頭】[▶ 20:19](https://youtu.be/DZBA2YVXdiM?t=1219) $C_n$ 是 $S_1,\dots,S_n$ 的等權平均，每個權都是 $\frac1n$。固定某個 $i$，這個權是 $n$ 的函數，$n\to\infty$ 時凋萎了；而 $S_n\to S$。依諸權凋萎定理，$C_n\to S$。

---

## 3. Abel 定理：古典和 ⇒ Abel 和

[▶ 21:51](https://youtu.be/DZBA2YVXdiM?t=1311)

**定理 8.18（Abel limit theorem）**：$\sum_{n=0}^\infty a_n=S$（收斂），$f(x)=\sum a_nx^n$，則 $\lim_{x\to1^-}f(x)=S$。（$x$ 換成複數 $z$ 也可以。） [▶ 23:22](https://youtu.be/DZBA2YVXdiM?t=1402)

**收斂半徑 $\ge1$** [▶ 24:25](https://youtu.be/DZBA2YVXdiM?t=1465)：$\sum a_n$ 收斂 ⇒ $a_n\to0$ ⇒ 某項以後 $|a_n|<1$ ⇒ $\frac1R=\limsup\sqrt[n]{|a_n|}\le1$ ⇒ $R\ge1$。所以 $|x|<1$ 時 $f(x)$ 收斂。

**證明** [▶ 26:47](https://youtu.be/DZBA2YVXdiM?t=1607)：$S_n=a_0+\cdots+a_n$，

1. $f(x)=S_0+(S_1-S_0)x+(S_2-S_1)x^2+\cdots=(1-x)\left[S_0+xS_1+x^2S_2+\cdots\right]$。 [▶ 27:17](https://youtu.be/DZBA2YVXdiM?t=1637)
2. $=\sum_i\alpha_i(x)S_i$，$\alpha_i(x)=(1-x)x^i$。 [▶ 29:35](https://youtu.be/DZBA2YVXdiM?t=1775)
3. $\sum_i\alpha_i(x)=(1-x)\sum x^i=1$；固定 $i$，$x\to1^-$ 時 $\alpha_i(x)\to0$——諸權凋萎；$S_i\to S$（古典和）。 [▶ 30:43](https://youtu.be/DZBA2YVXdiM?t=1843)
4. 依諸權凋萎定理 $\lim_{x\to1^-}f(x)=S$。 $\square$ [▶ 31:56](https://youtu.be/DZBA2YVXdiM?t=1916)

【口頭】[▶ 33:26](https://youtu.be/DZBA2YVXdiM?t=2006) 記住關鍵一步：把對 $a_n$ 的 power series 化成 $(1-x)\sum x^nS_n$。重複這個 argument 就得到 Cesàro 和 ⇒ Abel 和。

---

## 4. Cesàro 和 ⇒ Abel 和

[▶ 33:56](https://youtu.be/DZBA2YVXdiM?t=2036)

**定理 8.19**：$S_n=a_0+\cdots+a_n$，$C_n=\frac{S_0+S_1+\cdots+S_n}{n+1}$（$n+1$ 項，所以除 $n+1$）。若 $C_n\to C$，則 $\lim_{x\to1^-}\sum a_nx^n=C$。 [▶ 36:23](https://youtu.be/DZBA2YVXdiM?t=2183)

**證明**：

1. 由 §3：$f(x)=(1-x)\sum S_nx^n$。 [▶ 38:52](https://youtu.be/DZBA2YVXdiM?t=2332)
2. 把 $\sum S_nx^n$ 看成係數為 $S_n$ 的冪級數，**再操作一次**：其「部分和」是 $S_0+\cdots+S_n=(n+1)C_n$，所以 [▶ 39:22](https://youtu.be/DZBA2YVXdiM?t=2362)
$$
f(x)=(1-x)^2\left[C_0+2C_1x+3C_2x^2+\cdots\right]=\sum_i\alpha_i(x)C_i,\qquad\alpha_i(x)=(1-x)^2(i+1)x^i .
$$
3. **是不是權？** [▶ 44:55](https://youtu.be/DZBA2YVXdiM?t=2695) 凋萎沒問題（固定 $i$，$x\to1^-$ 時 $\to0$）；要問加起來是不是 1。令 $g(x)=1+2x+3x^2+\cdots$，逐項積分 $\int_0^xg=x+x^2+\cdots=\frac x{1-x}$，求導 [▶ 46:40](https://youtu.be/DZBA2YVXdiM?t=2800)
$$
g(x)=\left(\frac x{1-x}\right)'=\frac{(1-x)+x}{(1-x)^2}=\frac1{(1-x)^2}.
$$
   前面剛好有 $(1-x)^2$ ⇒ $\sum\alpha_i(x)=1$，確實是權。 [▶ 48:45](https://youtu.be/DZBA2YVXdiM?t=2925)
4. $C_i\to C$，依諸權凋萎定理 $\lim_{x\to1^-}f(x)=C$。 $\square$ [▶ 49:51](https://youtu.be/DZBA2YVXdiM?t=2991)

【口頭】[▶ 52:02](https://youtu.be/DZBA2YVXdiM?t=3122) 從古典和到 Cesàro 和、Cesàro 和到 Abel 和，都是權變的關係。古典和 ⇒ Abel 和在微積分裡是偷偷地用；那時候沒辦法講，老師大概也不願意麻煩。其實 $x=1$ 不能隨便帶進去，要收斂才能帶。習題裡有關複變函數的那部分都不考——沒講就考你們，「我良心不安」。

【講義補充】用 Abel limit theorem 補證 Cauchy product 定理（三個都收斂 ⇒ $C=AB$）：$f(x)=\sum a_nx^n$、$g(x)=\sum b_nx^n$ 在 $|x|<1$ 絕對收斂，依定理 8.14，$f(x)g(x)=\sum c_nx^n$；令 $x\to1^-$，由 Abel 定理得 $C=AB$。

---

## 5. 複變導數為什麼那麼強：Cauchy–Riemann 方程

[▶ 53:06](https://youtu.be/DZBA2YVXdiM?t=3186)

【口頭】兩個禮拜前寫 Cauchy product 時，寫著寫著就寫到 Cauchy 這個人身上。大三讀複變，天字第一號定理是 Cauchy 積分定理，整個複變從這裡導出來。

**實變：可導不一定導函數連續** [▶ 55:37](https://youtu.be/DZBA2YVXdiM?t=3337)：
$$
f(x)=\begin{cases}x^2\sin\frac1x,&x\ne0\\0,&x=0\end{cases}
$$
- $x=0$：$\left|\frac{f(x)}x\right|=|x\sin\frac1x|\le|x|\to0$，$f'(0)=0$。 [▶ 56:37](https://youtu.be/DZBA2YVXdiM?t=3397)
- $x\ne0$：$f'(x)=2x\sin\frac1x-\cos\frac1x$，$x\to0$ 時 $\cos\frac1x$ 沒有極限 ⇒ $f'$ 在 0 不連續。 [▶ 57:42](https://youtu.be/DZBA2YVXdiM?t=3462)

【口頭】[▶ 58:54](https://youtu.be/DZBA2YVXdiM?t=3534) 在複變函數會讓你嚇一跳：一個函數可導就**解析**（各階導數存在且連續，還可以冪級數展開）。實變裡各階導數都存在且連續的函數也不一定解析。為什麼？代數結構不同：偏導數是固定一個方向在導；複變導數是 $\Delta z$ 從**任何方向**進來，$\frac{f(z+\Delta z)-f(z)}{\Delta z}$ 的極限都要存在，這個很強。

**推導** [▶ 1:01:11](https://youtu.be/DZBA2YVXdiM?t=3671)：$f=u+iv$，$u=u(x,y)$，$v=v(x,y)$。

1. 沿 $x$ 軸：$\Delta z=\Delta x$ ⇒ $f'(z)=u_x+iv_x$。 [▶ 1:01:52](https://youtu.be/DZBA2YVXdiM?t=3712)
2. 沿 $y$ 軸：$\Delta z=i\Delta y$，分母多一個 $i$ ⇒ $f'(z)=\frac1i(u_y+iv_y)=v_y-iu_y$。 [▶ 1:03:04](https://youtu.be/DZBA2YVXdiM?t=3784)
3. 兩個方向要一樣： [▶ 1:04:42](https://youtu.be/DZBA2YVXdiM?t=3882)
$$
u_x=v_y,\qquad v_x=-u_y\qquad(\textbf{Cauchy–Riemann equations}).
$$

**例：很好的函數卻不可導** [▶ 1:13:50](https://youtu.be/DZBA2YVXdiM?t=4430)：

- $f(z)=|z|^2=x^2+y^2$：$u=x^2+y^2$，$v=0$，$u_x=2x\ne v_y=0$（$x\ne0$），不滿足 C–R ⇒ 不可導。 [▶ 1:14:21](https://youtu.be/DZBA2YVXdiM?t=4461)
- $g(z)=\bar z=x-iy$：$u=x$，$v=-y$，$u_x=1\ne v_y=-1$ ⇒ 不可導。 [▶ 1:17:41](https://youtu.be/DZBA2YVXdiM?t=4661)

> ⚠️ 逐字稿缺字：[▶ 1:14:21](https://youtu.be/DZBA2YVXdiM?t=4461) 「z平方這個太好了」「U是等於X加Y」→ 依後文 $u=x^2+y^2$、$v=0$，函數是 $|z|^2$。

【口頭】[▶ 1:15:24](https://youtu.be/DZBA2YVXdiM?t=4524) 複數的代數結構對導數的要求非常強烈：一階導數存在，各階導數都存在且連續，而且可以冪級數展開——整個複變的要點就在這裡，會有很多實變想不到的美妙性質。

【口頭】[▶ 1:05:22](https://youtu.be/DZBA2YVXdiM?t=3922) Cauchy（1789–1857）生於法國大革命號角響起那一年。老師認為那個動盪的年代人才輩出是因為言論自由；並對比《戰國策》顏斶見齊宣王（「士貴耳，王者不貴」「生王之頭，曾不若死士之壟」）、1957 年前後「言者無罪」的號召，以及自己在中國大陸旅遊時計程車臨時加價的經歷。 [▶ 1:13:20](https://youtu.be/DZBA2YVXdiM?t=4400)

---

## 6. 複變函數沒有均值定理

[▶ 1:28:13](https://youtu.be/DZBA2YVXdiM?t=5293)

【口頭】均值定理從 Rolle 定理來；Rolle 定理用極大極小：兩端等高，極值在中間切線就水平。複數不能比較大小，沒有極大極小，均值定理在複變裡已經沒有支撐。（微積分基本定理在複變是對的。）

**反例** [▶ 1:29:49](https://youtu.be/DZBA2YVXdiM?t=5389)：問 $f(b)-f(a)=f'(z)(b-a)$（$z$ 在 $a,b$ 連線上）是否成立？取 $f(z)=e^z$，$a=z$，$b=z+2\pi i$：

- 左邊 $e^{z+2\pi i}-e^z=0$；
- $b-a=2\pi i\ne0$；
- 所以要 $f'(\xi)=e^\xi=0$，但 $e^\xi$ 恆不為 0（$|e^\xi|=e^{\operatorname{Re}\xi}>0$）。矛盾。 [▶ 1:31:39](https://youtu.be/DZBA2YVXdiM?t=5499)

所以複變沒有均值定理。

---

## 7. 冪級數唯一定理

[▶ 1:20:28](https://youtu.be/DZBA2YVXdiM?t=4828)

**定理 8.16**：$f(z)=\sum a_nz^n$ 在 $|z|<R$ 收斂。若 $f(z_k)=0$，$z_k\ne0$，$z_k\to z_0$（$|z_0|<R$），則 $f\equiv0$。 [▶ 1:20:58](https://youtu.be/DZBA2YVXdiM?t=4858)

【口頭】冪級數的零點不能有凝聚點，除非它恆等於 0。不妨設 $z_0=0$（不然平移，在 $z_0$ 展開）。 [▶ 1:22:40](https://youtu.be/DZBA2YVXdiM?t=4960)

【講義補充】定理 8.15：$f,g$ 在 $D_R(a)$ 解析，$f(z_k)=g(z_k)$，$z_k\to z_0\in D_R(a)$ ⇒ $f\equiv g$。兩個 $C^\infty$ 函數可以在某點附近相交無窮多次，解析函數不行。

**實數版的想法** [▶ 1:23:23](https://youtu.be/DZBA2YVXdiM?t=5003)：

1. $f$ 連續 ⇒ $a_0=f(0)=\lim f(x_k)=0$。
2. $f(x_{k-1})=f(x_k)=0$，中間有一點 $y_k$ 使 $f'(y_k)=0$（Rolle），$y_k\to0$ ⇒ $a_1=f'(0)=0$。 [▶ 1:25:13](https://youtu.be/DZBA2YVXdiM?t=5113)
3. 重複 ⇒ 所有 $a_n=0$。

但複變沒有均值定理（§6），這個方法不能用。 [▶ 1:32:58](https://youtu.be/DZBA2YVXdiM?t=5578)

**複數版的證明（反證）** [▶ 1:33:30](https://youtu.be/DZBA2YVXdiM?t=5610)：

1. 若 $f\not\equiv0$，取最小的 $k$ 使 $a_k\ne0$（$a_i=0$，$i<k$）：
$$
f(z)=a_kz^k+a_{k+1}z^{k+1}+\cdots
$$
2. 取 $0<\rho<R$。級數在 $|z|=\rho$ 收斂 ⇒ $a_n\rho^n\to0$ ⇒ 有界：$|a_n|\rho^n\le M$。 [▶ 1:35:48](https://youtu.be/DZBA2YVXdiM?t=5748)
3. 對 $|z|<\rho$： [▶ 1:37:08](https://youtu.be/DZBA2YVXdiM?t=5828)
$$
|f(z)|\ge|z|^k\left[|a_k|-\sum_{n\ge1}|a_{k+n}||z|^n\right]\ge|z|^k\left[|a_k|-\frac M{\rho^k}\sum_{n\ge1}\left(\frac{|z|}\rho\right)^n\right]=|z|^k\left[|a_k|-\frac M{\rho^k}\cdot\frac{|z|/\rho}{1-|z|/\rho}\right].
$$
4. $|z|$ 很小時，中括號裡第二項（前面是常數，後面有一個 $|z|$）會比 $|a_k|$ 小 ⇒ 中括號 $>0$；只要 $z\ne0$，$|z|^k>0$ ⇒ $f(z)\ne0$（$0<|z|<\delta$）。 [▶ 1:40:30](https://youtu.be/DZBA2YVXdiM?t=6030)
5. 但 $f(z_k)=0$ 且 $z_k\to0$，$k$ 大時 $z_k$ 跑進 $0<|z|<\delta$，矛盾。 $\square$ [▶ 1:41:33](https://youtu.be/DZBA2YVXdiM?t=6093)

【口頭】[▶ 1:42:35](https://youtu.be/DZBA2YVXdiM?t=6155) 黑板寫得有點擠，觀念上很簡單：主要是有一個 $|z|$，$z$ 很小時那一串就很小，常數減很小一定大於 0；而零點要慢慢跑進來，就違背了 $z_k\to0$。複變函數那部分不考，**這個唯一性會考**。

> ⚠️ 逐字稿缺字：[▶ 1:38:09](https://youtu.be/DZBA2YVXdiM?t=5889)–[▶ 1:40:00](https://youtu.be/DZBA2YVXdiM?t=6000) 不等式推導聽不完整（「我把這個Z的K字號提出來，這是M」「E 剪掉 Z 出上肉」），依講義與上下文補成上式。

【講義補充】講義用另一個方法（定理 8.16 分析）：$a_0=f(0)=\lim f(z_k)=0$ ⇒ $f(z)=zf_1(z)$，$f_1$ 在 $|z|<\rho$ 解析且 $f_1(z_k)=0$（$z_k\ne0$）；對 $f_1$ 重複得 $a_1=0$；依此類推所有 $a_n=0$。

---

## 8. 例：唯一定理的應用

[▶ 1:43:39](https://youtu.be/DZBA2YVXdiM?t=6219)

【口頭】因為會考，所以舉一個例子，不然考出來你們不知道怎麼做。

**例**：是否存在 $f$ 在 $|z|<1+\delta$（$\delta>0$）上解析（可以冪級數展開），且 $f\left(\frac1n\right)=\frac1{n+1}$，$n=1,2,\dots$？

**解** [▶ 1:45:09](https://youtu.be/DZBA2YVXdiM?t=6309)：

1. 看起來和唯一性沒關係。想辦法弄回 $\frac1n$ 的形式：$\frac1{n+1}=\frac{1/n}{1/n+1}$。
2. 令 $g(z)=f(z)-\frac z{1+z}$。$\frac z{1+z}$ 在 $|z|<1$ 解析（不包括 $z=-1$，分母為 0 爆掉了），所以 $g$ 在 $|z|<1$ 解析，且 $g\left(\frac1n\right)=0$，$\frac1n\to0$。 [▶ 1:46:19](https://youtu.be/DZBA2YVXdiM?t=6379)
3. 依唯一定理 $g\equiv0$ ⇒ $f(z)=\frac z{1+z}$（$|z|<1$）。 [▶ 1:47:25](https://youtu.be/DZBA2YVXdiM?t=6445)
4. 但 $f$ 在 $|z|<1+\delta$ 解析，在 $z=-1$ 附近有界；而 $\frac z{1+z}$ 在 $z\to-1$ 時爆掉。不可能 ⇒ 不存在這樣的 $f$。

> ⚠️ 待確認：[▶ 1:43:39](https://youtu.be/DZBA2YVXdiM?t=6219)–[▶ 1:45:09](https://youtu.be/DZBA2YVXdiM?t=6309) 題目敘述逐字稿聽不清，依後文「$f(z)=\frac z{z+1}$」「$f$ analytic 在 $1+\delta$」「$-1$ 這一點就爆掉了」推為 $f(\frac1n)=\frac1{n+1}$。

【口頭】[▶ 1:47:59](https://youtu.be/DZBA2YVXdiM?t=6479) 這是唯一定理的一種表現形式。這學期就到這裡。

---

## 9. 一頁速查表

- **諸權凋萎**：$\sum\alpha_i(t)=1$、每個 $\alpha_i(t)\to0$、$a_i\to a$ ⇒ $\sum\alpha_i(t)a_i\to a$。證：拆 $i\le N$（有窮項凋萎）和 $i>N$（$<\varepsilon$）。
- **古典 ⇒ Cesàro**：權 $\frac1n\mathbf 1_{i\le n}$。
- **Abel 定理（古典 ⇒ Abel）**：$f(x)=(1-x)\sum x^nS_n$，權 $(1-x)x^n$。
- **Cesàro ⇒ Abel**：再操作一次，$f(x)=(1-x)^2\sum(n+1)C_nx^n$，權 $(1-x)^2(n+1)x^n$，$\sum(n+1)x^n=\frac1{(1-x)^2}$。
- **C–R 方程**：$f'=u_x+iv_x=v_y-iu_y$ ⇒ $u_x=v_y$、$v_x=-u_y$。$|z|^2$、$\bar z$ 不可導。實變 $x^2\sin\frac1x$ 可導但 $f'$ 不連續。
- **複變無均值定理**：$e^{z+2\pi i}-e^z=0$ 但 $e^\xi\ne0$。
- **唯一定理**：零點在圓內有凝聚點 ⇒ $f\equiv0$。證：最小 $k$，$|f(z)|\ge|z|^k\left[|a_k|-C|z|\right]>0$（$|z|$ 小）。例：不存在 $|z|<1+\delta$ 上解析且 $f(\frac1n)=\frac1{n+1}$ 的 $f$。

---

## 10. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 下學期開始：凸函數與不等式 | 第 33 集起 |
| Abel 定理、冪級數 | 函數列章（第 54 集起）均勻收斂 |
| 複變函數、Cauchy 積分定理 | 大三複變（課外） |

---

## 附：本集一句話總結

> **古典和、Cesàro 和、Abel 和都是部分和的加權平均——用「諸權凋萎、權匯無窮」一個定理就證完古典 ⇒ Cesàro ⇒ Abel（Abel 定理）；複變導數要求任何方向的極限都一樣（Cauchy–Riemann 方程），強到可導就解析，卻沒有均值定理；冪級數的零點若在圓內有凝聚點，它就恆等於零。**

---

## ⚠️ 待確認清單

1. [▶ 1:43:39](https://youtu.be/DZBA2YVXdiM?t=6219) 例題的確切敘述。
2. 上課日期：逐字稿和講義都沒寫。

---

*筆記依據陳金次教授「高等微積分」單元 32 錄影逐字稿（whisper large-v3-turbo，1:48:30）與講義 `27_講義_正項級數(1).pdf` 整理。*
