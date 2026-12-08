---
course: 高等微積分（臺大數學系，101 學年度）
episode: 55
lecture: 單元 55
date: 待補
video: https://youtu.be/4B5FxNLaEdQ
notes: 講義 `54_講義_函數列(1).pdf`（第十三章）定理 13-2（可積性可遞）、定理 13-3（推窗望月）、冪級數逐項求導、Cauchy 準則（均勻收斂）、定理 13-4（靈貓捕鼠）、§13.2 例 2–3（非均勻收斂）、§13.5 定理 13-5 Weierstrass M-test、例 1–2
---

# 第 55 集 · 單元 55：均勻收斂與可積、可導 [▶ 影片](https://youtu.be/4B5FxNLaEdQ)

← 上一集：[54](54-gauss-bonnet-function-sequences.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[56](56-weierstrass-stone-approximation.md) →

> **課程**：高等微積分（Advanced Calculus），臺大數學系，NTU OCW 101 學年度 — 第 55 集
> **講者**：陳金次教授
> **來源**：YouTube 錄影逐字稿（1:49:25，whisper large-v3-turbo）＋ 講義 `54_講義_函數列(1).pdf` §13.2–13.5
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【Q&A】` 學生提問與回答
> - `【講義補充】` 講義有、課堂沒講
> - `⚠️ 逐字稿缺字` 字幕聽錯；寫出原字幕和修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：「Riemann 可積」聽成「Rumann integral／Liemen格基／Lumen可積」，「均勻收斂」聽成「均雲連續／均零收念／Union Conversion」，「upper sum／lower sum」聽成「UPF／LPF」照用，「Lemma」聽成「雷碼／漏獎」，「逐點收斂」聽成「組點收念」，「微積分基本定理」聽成「微君基本定理／維新第一基本定理／違均基本定理」，「任督二脈」照用，「冪級數」聽成「密集數」，「Hadamard 公式」聽成「哈達瑪公司／Hadama公式」，「級數」聽成「極速」，「逐項求導」聽成「逐降求倒」，「Cauchy criterion」聽成「Causse Criterion／Cogic Criterion／Cosy-Correterium」，「Cauchy sequence」聽成「coachy sequence」，「mean value theorem」聽成「mean barriculum／meanVariate here／mean varicium」，「$\xi$」聽成「可惜／cc」，「Weierstrass M-test」聽成「Warswas M-Test／VS plus mTest」，「discontinuous」聽成「不黏去／黏去（＝連續）」，「習題」聽成「Ct／習底」。逐字稿中「input czy C」「兩個結環是妈咪圍的…17 18 20 21」「詞曲 李宗盛」「撒刀 勒 拿赛…jakby」「优优独播剧场」是字幕雜訊，略去。以下一律用正確的字。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 定理 13-2：可積性可遞](#1-定理-13-2可積性可遞)
- [2. 定理 13-3（推窗望月）](#2-定理-13-3推窗望月)
- [3. 應用：冪級數逐項求導](#3-應用冪級數逐項求導)
- [4. 均勻收斂的 Cauchy 準則](#4-均勻收斂的-cauchy-準則)
- [5. 定理 13-4（靈貓捕鼠）：條件放寬](#5-定理-13-4靈貓捕鼠條件放寬)
- [6. 非均勻收斂的例子](#6-非均勻收斂的例子)
- [7. Weierstrass M-test](#7-weierstrass-m-test)
- [8. 一頁速查表](#8-一頁速查表)
- [9. 與後續集數的連結](#9-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 講義 |
|---|---|---|
| 可積性可遞 | [▶ 00:00](https://youtu.be/4B5FxNLaEdQ?t=0) | 定理 13-2 |
| 推窗望月 | [▶ 14:27](https://youtu.be/4B5FxNLaEdQ?t=867) | 定理 13-3 |
| 冪級數 | [▶ 28:00](https://youtu.be/4B5FxNLaEdQ?t=1680) | 例 |
| Cauchy 準則 | [▶ 43:06](https://youtu.be/4B5FxNLaEdQ?t=2586) | §13.3 B |
| 靈貓捕鼠 | [▶ 38:33](https://youtu.be/4B5FxNLaEdQ?t=2313) | 定理 13-4 |
| 非均勻例子 | [▶ 1:17:37](https://youtu.be/4B5FxNLaEdQ?t=4657) | §13.2 例 3 |
| M-test | [▶ 1:39:15](https://youtu.be/4B5FxNLaEdQ?t=5955) | 定理 13-5 |

---

## 1. 定理 13-2：可積性可遞

[▶ 00:00](https://youtu.be/4B5FxNLaEdQ?t=0)

**定理 13-2**：$f_n\in\mathcal R[a,b]$，$f_n\rightrightarrows f$ ⇒ $f\in\mathcal R[a,b]$（積分值可遞上次已證）。

**Riemann 的 Lemma** [▶ 01:05](https://youtu.be/4B5FxNLaEdQ?t=65)：$f\in\mathcal R[a,b]$ ⇔ $\forall\varepsilon>0$，存在分割 $P$，使 $U(P,f)-L(P,f)<\varepsilon$。其中 $U=\sum M_i\Delta x_i$、$L=\sum m_i\Delta x_i$，$M_i,m_i$ 是 $f$ 在 $[x_{i-1},x_i]$ 上的 sup、inf。

**證明** [▶ 03:52](https://youtu.be/4B5FxNLaEdQ?t=232)：

1. 均勻收斂：給 $\varepsilon_1$，存在 $N$，$n>N$ ⇒ $f_n(x)-\varepsilon_1<f(x)<f_n(x)+\varepsilon_1$ $\forall x$。
2. 每個小區間取 sup、inf：$M_i(f)\le M_i(f_n)+\varepsilon_1$，$m_i(f)\ge m_i(f_n)-\varepsilon_1$。 [▶ 05:27](https://youtu.be/4B5FxNLaEdQ?t=327) 所以**對所有分割** $P$：
$$
U(P,f)\le U(P,f_n)+\varepsilon_1(b-a),\qquad L(P,f)\ge L(P,f_n)-\varepsilon_1(b-a).
$$
3. 固定這個 $n$。$f_n$ 可積：給 $\varepsilon_2$，存在 $P$ 使 $U(P,f_n)-L(P,f_n)<\varepsilon_2$。 [▶ 09:23](https://youtu.be/4B5FxNLaEdQ?t=563)
4. 合起來： [▶ 11:56](https://youtu.be/4B5FxNLaEdQ?t=716)
$$
U(P,f)-L(P,f)\le\varepsilon_2+2\varepsilon_1(b-a).
$$
5. 取 $\varepsilon_2=\frac\varepsilon2$、$\varepsilon_1=\frac{\varepsilon}{4(b-a)}$，得 $<\varepsilon$ ⇒ $f\in\mathcal R[a,b]$。 [▶ 13:33](https://youtu.be/4B5FxNLaEdQ?t=813)

> ⚠️ 逐字稿缺字：[▶ 17:26](https://youtu.be/4B5FxNLaEdQ?t=1046) 學生提醒最後一式的 $\varepsilon_1$、$\varepsilon_2$ 寫反了（$b-a$ 應乘在 $\varepsilon_1$ 上），老師道謝更正。上面是更正後的寫法。

---

## 2. 定理 13-3（推窗望月）

[▶ 14:27](https://youtu.be/4B5FxNLaEdQ?t=867)

複習：$f_n$ 可導，極限未必可導；即使可導，導數也未必是極限的導數。條件不是放在 $f_n$ 上，要放在 $f_n'$ 上。

【口頭】[▶ 15:00](https://youtu.be/4B5FxNLaEdQ?t=900) 先講簡單的版本——其實很 powerful，平常用這個就夠了。數學家常常要把條件放寬，放寬了題目就變難、證明就不那麼簡單。

**定理 13-3（推窗望月）** [▶ 16:01](https://youtu.be/4B5FxNLaEdQ?t=961)：$f_n\in C^1[a,b]$，$f_n\to f$ **pointwise**，$f_n'\rightrightarrows g$ **uniformly** ⇒ $f$ 在 $[a,b]$ 上可導，且 $f'=g$。

【口頭】[▶ 19:24](https://youtu.be/4B5FxNLaEdQ?t=1164) 這個定理說穿了不值三文錢：用微積分基本定理看就很簡單。

**微積分基本定理（建立在連續函數上）** [▶ 19:54](https://youtu.be/4B5FxNLaEdQ?t=1194)：

- 第一：$f\in C[a,b]$，$G(x)=\int_a^xf(t)\,dt$ ⇒ $G'=f$。
- 第二：$F'=f$ 於 $[a,b]$（$f$ 連續）⇒ $\int_a^bf=F(b)-F(a)$。

【口頭】上學期一開始講的「任督二脈」，就是建立在連續函數性質上的這兩個定理。 [▶ 20:57](https://youtu.be/4B5FxNLaEdQ?t=1257)

**證明** [▶ 22:05](https://youtu.be/4B5FxNLaEdQ?t=1325)：

1. $f_n'$ 連續，由第二基本定理：
$$
f_n(x)=f_n(a)+\int_a^xf_n'(t)\,dt .\qquad(1)
$$
2. $f_n'\rightrightarrows g$ ⇒ $g$ 連續（定理 13-1）、積分可遞（定理 13-2）：$\int_a^xf_n'\to\int_a^xg$。 [▶ 23:43](https://youtu.be/4B5FxNLaEdQ?t=1423)
3. 左邊 $f_n(x)\to f(x)$、$f_n(a)\to f(a)$（逐點；其實只要一點收斂）。所以
$$
f(x)=f(a)+\int_a^xg(t)\,dt .
$$
4. 兩邊對 $x$ 求導（第一基本定理，$g$ 連續）：$f'(x)=g(x)$。 [▶ 26:01](https://youtu.be/4B5FxNLaEdQ?t=1561)

【講義補充】講義稱此定理條件太好、用微積分基本定理容易導出，「猶如桌上取柑」；實務上碰到的問題條件都不太壞，應用起來游刃有餘。

---

## 3. 應用：冪級數逐項求導

[▶ 28:00](https://youtu.be/4B5FxNLaEdQ?t=1680)

$f(x)=\sum_{n=0}^\infty a_nx^n$，Hadamard 公式 $\frac1R=\limsup_{n\to\infty}\sqrt[n]{|a_n|}$。上學期已知：

- (a) 在 $|x|\le\rho<R$ 上均勻收斂；$|x|>R$ 發散。 [▶ 28:36](https://youtu.be/4B5FxNLaEdQ?t=1716)
- (b) 可以逐項求導：$f'(x)=\sum na_nx^{n-1}$，$|x|<R$。【口頭】上學期是期末考（或什麼考）考過，那時直接從導數定義去估計；現在用定理 13-3 看。 [▶ 30:10](https://youtu.be/4B5FxNLaEdQ?t=1810)

**證明 (b)** [▶ 31:49](https://youtu.be/4B5FxNLaEdQ?t=1909)：

1. $S_n(x)=\sum_{k=0}^na_kx^k$，由 (a)：$S_n\rightrightarrows f$ on $|x|\le\rho$。
2. $g(x)=\sum na_nx^{n-1}$ 的收斂半徑：$x\,g(x)=\sum na_nx^n$ 和 $g$ 收斂半徑相同；$\limsup\sqrt[n]{n|a_n|}=\limsup\sqrt[n]{|a_n|}$（因 $\sqrt[n]n\to1$），所以 $R_g=R_f$。 [▶ 33:32](https://youtu.be/4B5FxNLaEdQ?t=2012)
3. $S_n'$ 正是 $g$ 的部分和，由 (a)：$S_n'\rightrightarrows g$ on $|x|\le\rho$。 [▶ 35:29](https://youtu.be/4B5FxNLaEdQ?t=2129)
4. 定理 13-3（$S_n$ 甚至是均勻收斂，逐點就夠）⇒ $f'=g$。 [▶ 36:53](https://youtu.be/4B5FxNLaEdQ?t=2213)

---

## 4. 均勻收斂的 Cauchy 準則

[▶ 43:06](https://youtu.be/4B5FxNLaEdQ?t=2586)

**Lemma（Cauchy criterion）**：$f_n\rightrightarrows f$ on $[a,b]$ ⇔ $\forall\varepsilon>0$，$\exists N$（與 $x$ 無關），
$$
|f_n(x)-f_m(x)|<\varepsilon\qquad\forall x\in[a,b],\ m,n>N .
$$

**(⇒)** [▶ 45:58](https://youtu.be/4B5FxNLaEdQ?t=2758)：$n>N$ ⇒ $|f_n-f|<\frac\varepsilon2$，三角不等式 $|f_n-f_m|\le|f_n-f|+|f_m-f|<\varepsilon$。【口頭】trivial。

**(⇐)** [▶ 47:39](https://youtu.be/4B5FxNLaEdQ?t=2859)：

1. 每個固定 $x$，$\{f_n(x)\}$ 是 Cauchy 數列，一定收斂；令 $f(x)=\lim f_n(x)$。
2. $|f_n(x)-f_m(x)|<\frac\varepsilon2$（$m,n>N$），令 $m\to\infty$：$|f_n(x)-f(x)|\le\frac\varepsilon2<\varepsilon$ $\forall x$。 [▶ 50:10](https://youtu.be/4B5FxNLaEdQ?t=3010)

【口頭】[▶ 51:32](https://youtu.be/4B5FxNLaEdQ?t=3092) 其實我們都用過了，不知不覺在用它，今天把邏輯講清楚。

---

## 5. 定理 13-4（靈貓捕鼠）：條件放寬

[▶ 38:33](https://youtu.be/4B5FxNLaEdQ?t=2313)

**定理 13-4** [▶ 39:15](https://youtu.be/4B5FxNLaEdQ?t=2355)：$f_n$ 在 $[a,b]$ 上可導（$f_n'$ **不知道連不連續**），$f_n'\rightrightarrows g$ uniformly，且存在一點 $x_0\in[a,b]$ 使 $\lim f_n(x_0)$ 存在。則

1. $f_n$ 在 $[a,b]$ 上均勻收斂到某個 $f$；
2. $f'(x)$ 存在，且 $f'(x)=g(x)$ $\forall x$。 [▶ 41:19](https://youtu.be/4B5FxNLaEdQ?t=2479)

【口頭】[▶ 42:03](https://youtu.be/4B5FxNLaEdQ?t=2523) 條件放寬後微積分基本定理派不上用場（它要求導函數連續）；但因為可導，均值定理可以用。

**(1) 的證明** [▶ 52:45](https://youtu.be/4B5FxNLaEdQ?t=3165)：令 $h_n(x)=f_n(x)-f_n(x_0)$，證它滿足 Cauchy 準則。

1. 對 $f_n-f_m$ 用均值定理： [▶ 55:32](https://youtu.be/4B5FxNLaEdQ?t=3332)
$$
h_n(x)-h_m(x)=\left[(f_n-f_m)(x)-(f_n-f_m)(x_0)\right]=(f_n'-f_m')(\xi)\,(x-x_0),
$$
$\xi$ 介於 $x$、$x_0$ 之間。
2. $f_n'$ 均勻收斂 ⇒ Cauchy：$m,n>N$ ⇒ $|f_n'-f_m'|<\frac\varepsilon{b-a}$；而 $|x-x_0|\le b-a$ ⇒ $|h_n-h_m|<\varepsilon$ $\forall x$。 [▶ 57:39](https://youtu.be/4B5FxNLaEdQ?t=3459)
3. 所以 $h_n$ 均勻收斂；加上 $f_n(x_0)$ 收斂，$f_n=h_n+f_n(x_0)$ 均勻收斂，極限記作 $f$。 [▶ 59:15](https://youtu.be/4B5FxNLaEdQ?t=3555)

**(2) 的證明** [▶ 1:00:15](https://youtu.be/4B5FxNLaEdQ?t=3615)：固定 $x$，令
$$
\varphi_n(t)=\begin{cases}\dfrac{f_n(t)-f_n(x)}{t-x},&t\ne x\\[2mm]f_n'(x),&t=x\end{cases}
$$
$f_n$ 在 $x$ 可導 ⇒ $\varphi_n$ 連續。 [▶ 1:01:18](https://youtu.be/4B5FxNLaEdQ?t=3678)

1. **思路**：若 $\varphi_n$ 均勻收斂，極限是
$$
\varphi(t)=\begin{cases}\dfrac{f(t)-f(x)}{t-x},&t\ne x\\g(x),&t=x\end{cases}
$$
   由定理 13-1，$\varphi$ 連續 ⇒ $\lim_{t\to x}\frac{f(t)-f(x)}{t-x}=g(x)$，即 $f'(x)=g(x)$。 [▶ 1:03:29](https://youtu.be/4B5FxNLaEdQ?t=3809)
2. **證 $\varphi_n$ 均勻收斂（Cauchy 準則）** [▶ 1:10:46](https://youtu.be/4B5FxNLaEdQ?t=4246)：
   - $t\ne x$：對 $f_n-f_m$ 用均值定理，$\varphi_n(t)-\varphi_m(t)=(f_n'-f_m')(\xi)$。
   - $t=x$：$\varphi_n(x)-\varphi_m(x)=f_n'(x)-f_m'(x)$。
   - $f_n'$ 均勻 Cauchy：$m,n>N$ ⇒ $|f_n'-f_m'|<\varepsilon$ ⇒ $|\varphi_n(t)-\varphi_m(t)|<\varepsilon$ $\forall t$。 [▶ 1:17:02](https://youtu.be/4B5FxNLaEdQ?t=4622)

> ⚠️ 逐字稿缺字：[▶ 1:10:15](https://youtu.be/4B5FxNLaEdQ?t=4215) 老師說前面那樣講「不是很嚴謹、很勉強」，改回用 Cauchy 準則重講；[▶ 1:14:18](https://youtu.be/4B5FxNLaEdQ?t=4458) 又自稱「缺氧」更正 $f_n$ 為 $f_n'$。上面是整理後的版本。

【講義補充】講義的評語：條件強則推窗望月，條件弱則靈貓捕鼠。

---

## 6. 非均勻收斂的例子

[▶ 1:17:37](https://youtu.be/4B5FxNLaEdQ?t=4657)

**例 A：極限不連續 ⇒ 不是均勻收斂** [▶ 1:19:39](https://youtu.be/4B5FxNLaEdQ?t=4779)：某個 $f_n$（連續），極限為
$$
f(x)=\begin{cases}0,&|x|<1\\\frac12,&x=1\\1,&x>1\end{cases}
$$
$f_n$ 連續而 $f$ 不連續，由定理 13-1，收斂不可能均勻。 [▶ 1:22:06](https://youtu.be/4B5FxNLaEdQ?t=4926)

> ⚠️ 待確認：[▶ 1:18:31](https://youtu.be/4B5FxNLaEdQ?t=4711) 例 A 的 $f_n$ 式子逐字稿沒有唸出（只聽到 convolution 等雜訊）；從極限看可能是 $\frac{x^n}{1+x^n}$ 一類，**這是推論**。

**例 B：$f_n(x)=nx(1-x)^n$，$0\le x\le1$（講義 §13.2 例 3）** [▶ 1:24:48](https://youtu.be/4B5FxNLaEdQ?t=5088)：

1. $x=0,1$ 時 $f_n=0$；$0<x<1$ 時 $(1-x)^n$ 幾何遞減、$n$ 只是線性（「小物碰到大物」），$f_n(x)\to0$。極限 $f\equiv0$ 連續，不能用定理 13-1 判斷，要看收斂的行為。 [▶ 1:26:27](https://youtu.be/4B5FxNLaEdQ?t=5187)
2. $f_n'(x)=n(1-x)^{n-1}\left[1-(n+1)x\right]$，零點 $x=1$、$x_n=\frac1{n+1}$；$f_n$ 在 $[0,x_n]$ 遞增、$[x_n,1]$ 遞減，$x_n$ 是最大點。 [▶ 1:28:07](https://youtu.be/4B5FxNLaEdQ?t=5287)
3. $$M_n=f_n(x_n)=\frac n{n+1}\left(\frac n{n+1}\right)^n=\left(\frac n{n+1}\right)^{n+1}=\frac1{\left(1+\frac1n\right)^{n+1}} .$$ [▶ 1:30:49](https://youtu.be/4B5FxNLaEdQ?t=5449)
4. 上學期習題：$b_n=\left(1+\frac1n\right)^{n+1}$ 遞減到 $e$ ⇒ $M_n$ 遞增到 $\frac1e$。 [▶ 1:32:11](https://youtu.be/4B5FxNLaEdQ?t=5531)
5. 均勻收斂到 0 需要 $M_n\to0$，但 $M_n\to\frac1e$——峰頂一直往原點跑卻不下降。**逐點收斂但不均勻。** [▶ 1:37:00](https://youtu.be/4B5FxNLaEdQ?t=5820)

> ⚠️ 逐字稿缺字：[▶ 1:32:44](https://youtu.be/4B5FxNLaEdQ?t=5564)–[▶ 1:34:55](https://youtu.be/4B5FxNLaEdQ?t=5695) 老師討論 $n$ 奇偶與 $x>1$ 時的正負號，對 $[0,1]$ 上的結論不影響；上面依講義整理。

---

## 7. Weierstrass M-test

[▶ 1:39:15](https://youtu.be/4B5FxNLaEdQ?t=5955)

【口頭】今天發考卷就下課，借十分鐘把 M-test 講完。

**定理 13-5（Weierstrass M-test）** [▶ 1:39:52](https://youtu.be/4B5FxNLaEdQ?t=5992)：$f_n$ 定義在 $[a,b]$，$|f_n(x)|\le M_n$ $\forall x$。若 $\sum M_n<\infty$，則 $\sum f_n(x)$ 在 $[a,b]$ 上均勻收斂。【口頭】$M_n$ 是 Weierstrass 原始的符號。很簡單但很 powerful。

**證明（Cauchy 準則）** [▶ 1:40:57](https://youtu.be/4B5FxNLaEdQ?t=6057)：$S_n=\sum_{k=1}^nf_k$，
$$
|S_{n+k}(x)-S_n(x)|=\left|\sum_{i=n+1}^{n+k}f_i(x)\right|\le\sum_{i=n+1}^{n+k}M_i<\varepsilon\qquad(n>N),
$$
對所有 $x$、$k$ 成立（$\sum M_i$ 收斂 ⇒ 尾巴小）。所以 $S_n$ 均勻收斂。 [▶ 1:44:34](https://youtu.be/4B5FxNLaEdQ?t=6274)

**例 1** [▶ 1:45:04](https://youtu.be/4B5FxNLaEdQ?t=6304)：$\sum\frac{\sin nx}{n^2}$，$\left|\frac{\sin nx}{n^2}\right|\le\frac1{n^2}$，$\sum\frac1{n^2}<\infty$ ⇒ 均勻收斂。

**例 2** [▶ 1:46:28](https://youtu.be/4B5FxNLaEdQ?t=6388)：$\sum\frac{\sin nx}n$ 不能用 M-test（$\sum\frac1n$ 發散）。它收斂到
$$
f(x)=\begin{cases}\frac{\pi-x}2,&0<x\le\pi\\0,&x=0\\-\frac{\pi+x}2,&-\pi\le x<0\end{cases}
$$
$f$ 在 0 不連續，每一項連續 ⇒ 在 $[-\pi,\pi]$ 上**不可能均勻收斂**。 [▶ 1:48:54](https://youtu.be/4B5FxNLaEdQ?t=6534)

> ⚠️ 逐字稿缺字：[▶ 1:47:04](https://youtu.be/4B5FxNLaEdQ?t=6424) 字幕說極限在 $0^+$ 處是「二分之 $\pi$」，與 $\frac{\pi-x}2$ 在 $x\to0^+$ 的值一致。[▶ 1:48:14](https://youtu.be/4B5FxNLaEdQ?t=6494) 字幕「上次習題裡我們有證明它會均勻收斂」，應指在不含 0 的區間（如 $[\delta,\pi]$）上均勻收斂（⚠️ 見待確認）。

---

## 8. 一頁速查表

- **定理 13-2**：$f_n\in\mathcal R$、$f_n\rightrightarrows f$ ⇒ $f\in\mathcal R$。關鍵：$U(P,f)-L(P,f)\le U(P,f_n)-L(P,f_n)+2\varepsilon_1(b-a)$。
- **推窗望月 13-3**：$f_n\in C^1$、$f_n\to f$、$f_n'\rightrightarrows g$ ⇒ $f'=g$。關鍵：$f_n(x)=f_n(a)+\int_a^xf_n'$ 取極限再微分。
- **冪級數**：$\sum na_nx^{n-1}$ 收斂半徑同 $R$（$\sqrt[n]n\to1$）⇒ 逐項求導。
- **Cauchy 準則**：均勻收斂 ⇔ $\sup_x|f_n-f_m|<\varepsilon$（$m,n>N$）。
- **靈貓捕鼠 13-4**：$f_n'\rightrightarrows g$ + 一點收斂 ⇒ $f_n\rightrightarrows f$、$f'=g$。關鍵：均值定理 $h_n-h_m=(f_n'-f_m')(\xi)(x-x_0)$；差商函數 $\varphi_n$ 均勻 Cauchy。
- **$nx(1-x)^n$**：$M_n=\left(\frac n{n+1}\right)^{n+1}\to\frac1e\ne0$ ⇒ 不均勻。
- **M-test**：$|f_n|\le M_n$、$\sum M_n<\infty$ ⇒ $\sum f_n$ 均勻收斂。$\sum\frac{\sin nx}n$ 極限不連續 ⇒ 在 $[-\pi,\pi]$ 不均勻。

---

## 9. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 定理 13-6（Abel／Dirichlet 型判別）、$L^p$ 例 | 第 56 集 |
| Weierstrass 逼近定理 | 第 56–57 集 |
| 積分號下微分（推窗望月的模式） | 第 58 集 |

---

## 附：本集一句話總結

> **均勻收斂把 Riemann 可積性傳過去（上下和差只多 $2\varepsilon_1(b-a)$）；可導性要對導函數要求均勻收斂：$f_n\in C^1$ 時用微積分基本定理「推窗望月」，條件放寬時用均值定理和 Cauchy 準則「靈貓捕鼠」。最後用 Weierstrass M-test 判斷級數的均勻收斂。**

---

## ⚠️ 待確認清單

1. [▶ 1:18:31](https://youtu.be/4B5FxNLaEdQ?t=4711) 例 A 的 $f_n$ 式子逐字稿沒唸出。
2. [▶ 1:48:14](https://youtu.be/4B5FxNLaEdQ?t=6494) $\sum\frac{\sin nx}n$ 在習題中均勻收斂的區間（應不含 0）。
3. 上課日期：逐字稿和講義都沒寫。

---

*筆記依據陳金次教授「高等微積分」單元 55 錄影逐字稿（whisper large-v3-turbo，1:49:25）與講義 `54_講義_函數列(1).pdf` 整理。*
