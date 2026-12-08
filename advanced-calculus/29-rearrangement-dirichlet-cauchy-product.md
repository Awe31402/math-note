---
course: 高等微積分（臺大數學系，101 學年度）
episode: 29
lecture: 單元 29
date: 待補
video: https://youtu.be/jIpvWmLk8cw
notes: 講義 `27_講義_正項級數(1).pdf`（第八章）§8.5.1 重排（定理 8.9 與引理）、§8.6 Dirichlet Test（定理 8.13、例 $\sum\frac{\sin nx}n$）、§8.7 Cauchy product（例 1–2、定理 8.14、8.15、8.16 Mertens）pp. 15–21
---

# 第 29 集 · 單元 29：重排、Dirichlet Test、Cauchy Product [▶ 影片](https://youtu.be/jIpvWmLk8cw)

← 上一集：[28](28-root-test-beats-ratio-test.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[30](30-power-series.md) →

> **課程**：高等微積分（Advanced Calculus），臺大數學系，NTU OCW 101 學年度 — 第 29 集
> **講者**：陳金次教授
> **來源**：YouTube 錄影逐字稿（1:42:20，whisper large-v3-turbo；開頭約 5 分鐘無講課內容）＋ 講義 `27_講義_正項級數(1).pdf` pp. 15–21
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【Q&A】` 學生提問與回答
> - `【講義補充】` 講義有、課堂沒講
> - `⚠️ 逐字稿缺字` 字幕聽錯；寫出原字幕和修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：「條件收斂」聽成「條件收免」，「重排」聽成「重拍」，「$\alpha$／$\beta$」聽成「阿華／阿化／貝達／倍大」，「引理（lemma）」聽成「類罵／列馬」，「習題」聽成「洗涕／吸體」，「Dirichlet test」聽成「取律器 test／底律其」，「積化和差／和差化積」聽成「G化核差／核差化G」，「Fourier series」聽成「忽利亞希律」，「冪級數」聽成「密集數／密基數」，「Cauchy product」聽成「coachy product／Corshi-Proto」，「Abel」聽成「阿比爾」，「Mertens」聽成「Murtens」，「Dedekind」聽成「Dedekin」，「Gödel」聽成「Göder」，「收斂／發散」聽成「收念／受念／熟練／花散／化散」。以下一律用正確的字。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 重排定理（Riemann）的證明](#1-重排定理riemann的證明)
- [2. Dirichlet test](#2-dirichlet-test)
- [3. 例：$\sum\frac{\sin nx}n$](#3-例sumfracsin-nxn)
- [4. Cauchy product：問題與兩個怪例子](#4-cauchy-product問題與兩個怪例子)
- [5. 兩個都絕對收斂 ⇒ Cauchy product 成立](#5-兩個都絕對收斂--cauchy-product-成立)
- [6. Mertens 定理：一個絕對收斂就夠](#6-mertens-定理一個絕對收斂就夠)
- [7. 一頁速查表](#7-一頁速查表)
- [8. 與後續集數的連結](#8-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 講義 |
|---|---|---|
| 重排定理 | [▶ 07:00](https://youtu.be/jIpvWmLk8cw?t=420) | 定理 8.9 |
| Dirichlet test | [▶ 29:55](https://youtu.be/jIpvWmLk8cw?t=1795) | 定理 8.13 |
| $\sum\frac{\sin nx}n$ | [▶ 44:45](https://youtu.be/jIpvWmLk8cw?t=2685) | 例 |
| Cauchy product 的例子 | [▶ 56:37](https://youtu.be/jIpvWmLk8cw?t=3397) | §8.7 例 1–2 |
| 兩個絕對收斂 | [▶ 1:13:16](https://youtu.be/jIpvWmLk8cw?t=4396) | 定理 8.14 |
| Mertens 定理 | [▶ 1:22:05](https://youtu.be/jIpvWmLk8cw?t=4925) | 定理 8.16 |

---

## 1. 重排定理（Riemann）的證明

[▶ 07:00](https://youtu.be/jIpvWmLk8cw?t=420)

**定理 8.9**：$\sum a_n$ 條件收斂（收斂，但取絕對值後發散），給定 $\alpha\le\beta$，存在重排 $\sum b_n$，其部分和 $B_n=b_1+\cdots+b_n$ 滿足
$$
\limsup B_n=\beta,\qquad\liminf B_n=\alpha .
$$

**想法** [▶ 08:10](https://youtu.be/jIpvWmLk8cw?t=490)：像 $1-\frac12+\frac13-\cdots$，正項和是無窮大，負項和也是無窮大。用正項去拉，一超過 $\beta$ 就回頭；用負項去拉，一低於 $\alpha$ 就回頭。不要讓它跑到無窮大，一超過就回頭——在這邊拔河、左右擺動，步伐越來越小。

**引理** [▶ 09:48](https://youtu.be/jIpvWmLk8cw?t=588)：$\sum a_n=A$、$\sum b_n=B$ 收斂 ⇒ $\sum(a_n+b_n)=A+B$。（不一定正項；用部分和處理一下就出來，留作習題。）

**第一步：正、負項各自發散** [▶ 10:58](https://youtu.be/jIpvWmLk8cw?t=658)：令
$$
p_n=\frac{|a_n|+a_n}2=\begin{cases}a_n,&a_n>0\\0,&a_n\le0\end{cases},\qquad q_n=\frac{|a_n|-a_n}2=\begin{cases}0,&a_n>0\\-a_n,&a_n\le0\end{cases}.
$$
若 $\sum p_n$ 收斂，則 $|a_n|=2p_n-a_n$，依引理 $\sum|a_n|$ 收斂，矛盾。所以 $\sum p_n=\infty$；同理 $\sum q_n=\infty$。【口頭】「我現在找了兩列馬力無窮的火車，一個往右開，一個往左開，開始拔河。」 [▶ 15:42](https://youtu.be/jIpvWmLk8cw?t=942)

**第二步：拔河** [▶ 16:15](https://youtu.be/jIpvWmLk8cw?t=975)（以下 $p_n,q_n$ 指正項、負項依序排列）：

1. 存在最小的 $n_1$ 使 $X_1=p_1+\cdots+p_{n_1}>\beta$（所以 $p_1+\cdots+p_{n_1-1}\le\beta$）⇒ $X_1-\beta<p_{n_1}$。
2. 存在最小的 $m_1$ 使 $X_1-X_2<\alpha$，$X_2=q_1+\cdots+q_{m_1}$ ⇒ $\alpha-(X_1-X_2)<q_{m_1}$。 [▶ 17:20](https://youtu.be/jIpvWmLk8cw?t=1040)
3. 存在最小的 $n_2$ 使 $X_1-X_2+X_3>\beta$，$X_3=p_{n_1+1}+\cdots+p_{n_2}$ ⇒ 超過量 $<p_{n_2}$。 [▶ 19:16](https://youtu.be/jIpvWmLk8cw?t=1156)
4. 存在最小的 $m_2$ 使 $X_1-X_2+X_3-X_4<\alpha$ ⇒ 不足量 $<q_{m_2}$。 [▶ 20:56](https://youtu.be/jIpvWmLk8cw?t=1256)
5. 依此類推以致無窮。

**第三步：limsup、liminf** [▶ 22:27](https://youtu.be/jIpvWmLk8cw?t=1347)：每次超過 $\beta$ 的量 $<p_{n_k}$、低於 $\alpha$ 的量 $<q_{m_k}$。$\sum a_n$ 收斂 ⇒ $a_n\to0$ ⇒ $p_k\to0$、$q_k\to0$。所以部分和最高點趨近 $\beta$、最低點趨近 $\alpha$ ⇒ $\limsup B_n=\beta$，$\liminf B_n=\alpha$。 $\square$ [▶ 25:00](https://youtu.be/jIpvWmLk8cw?t=1500)

**$\beta=\infty$ 的情形** [▶ 26:26](https://youtu.be/jIpvWmLk8cw?t=1586)：上面的論點是有限的情形。取 $\beta_k\nearrow\infty$，第一次超過 $\beta_1$ 就返回，第二次超過 $\beta_2$ 立刻返回，第三次超過 $\beta_3$……得 $\limsup=\infty$。$\alpha=-\infty$ 同理。 [▶ 28:55](https://youtu.be/jIpvWmLk8cw?t=1735)

【講義補充】以下三個定理可由 Cauchy criterion 證得（請同學自證）：定理 8.10：$a_n\ge0$ 分成兩個不相交子列 $\{b_n\}\cup\{c_n\}$，則 $\sum a_n=\sum b_n+\sum c_n$。定理 8.11：$\sum|a_n|<\infty$，重排不改變和。定理 8.12：$a_n\to0$，每組不超過固定 $k$ 項加括號，斂散與和不變。例：$1+\frac12-\frac13+\frac14+\frac15-\frac16+\cdots=\infty$；$1+\frac12-\frac13-\frac14+\frac15+\frac16-\cdots=\frac\pi4+\frac12\ln2$。

---

## 2. Dirichlet test

[▶ 29:55](https://youtu.be/jIpvWmLk8cw?t=1795)

針對兩數列相乘 $\sum a_nb_n$ 的收斂判斷。

**定理 8.13（Dirichlet test）**：$a_n\searrow0$，$B_n=b_1+\cdots+b_n$ **有界** ⇒ $\sum a_nb_n$ 收斂。 [▶ 31:06](https://youtu.be/jIpvWmLk8cw?t=1866)

【口頭】這沒有說是正項級數，任何級數滿足這個條件都可以；$a_n$ 遞減到 0 所以是正的，$b_n$ 可以是負數。 [▶ 31:36](https://youtu.be/jIpvWmLk8cw?t=1896)

**證明** [▶ 32:36](https://youtu.be/jIpvWmLk8cw?t=1956)：設 $|B_n|\le M$（上下都有界），$S_n=\sum_{k=1}^na_kb_k$。不知道極限是什麼，判斷收斂最好用 Cauchy criterion。

1. $m>n$，$b_k=B_k-B_{k-1}$： [▶ 34:13](https://youtu.be/jIpvWmLk8cw?t=2053)
$$
S_m-S_n=a_{n+1}(B_{n+1}-B_n)+a_{n+2}(B_{n+2}-B_{n+1})+\cdots+a_m(B_m-B_{m-1}).
$$
2. 重新整理（Abel 分部求和）： [▶ 37:30](https://youtu.be/jIpvWmLk8cw?t=2250)
$$
S_m-S_n=-a_{n+1}B_n+(a_{n+1}-a_{n+2})B_{n+1}+\cdots+(a_{m-1}-a_m)B_{m-1}+a_mB_m .
$$
3. $a_n$ 遞減 ⇒ 每個 $a_k-a_{k+1}\ge0$，$a_m\ge0$。取絕對值： [▶ 39:07](https://youtu.be/jIpvWmLk8cw?t=2347)
$$
|S_m-S_n|\le M\left[a_{n+1}+(a_{n+1}-a_{n+2})+\cdots+(a_{m-1}-a_m)+a_m\right]=2Ma_{n+1}.
$$
   中間正正負負都消掉。
4. $a_n\to0$ ⇒ $\exists N$，$a_n<\frac\varepsilon{2M}$（$n>N$）⇒ $|S_m-S_n|<\varepsilon$ ⇒ Cauchy ⇒ 收斂。 $\square$ [▶ 40:48](https://youtu.be/jIpvWmLk8cw?t=2448)

> 以下**不是逐字稿內容**：交錯級數（定理 8.8）是 Dirichlet test 的特例：$b_n=(-1)^{n+1}$，$B_n\in\{0,1\}$ 有界。

---

## 3. 例：$\sum\frac{\sin nx}n$

[▶ 44:45](https://youtu.be/jIpvWmLk8cw?t=2685)

【口頭】這是一個很有名的級數。

**證明它收斂（$\forall x$）**：

1. $a_n=\frac1n\searrow0$；$b_n=\sin nx$。只要證 $B_n=\sum_{k=1}^n\sin kx$ 有界。 [▶ 45:20](https://youtu.be/jIpvWmLk8cw?t=2720)
2. 乘上 $2\sin\frac x2$，積化和差： [▶ 47:07](https://youtu.be/jIpvWmLk8cw?t=2827)
$$
2\sin\frac x2\,B_n=\sum_{k=1}^n2\sin\frac x2\sin kx=\sum_{k=1}^n\left[\cos\left(k-\tfrac12\right)x-\cos\left(k+\tfrac12\right)x\right].
$$
3. 中間的項都消掉，只剩首尾兩項；再和差化積： [▶ 48:24](https://youtu.be/jIpvWmLk8cw?t=2904)
$$
=\cos\frac x2-\cos\left(n+\tfrac12\right)x=2\sin\frac{nx}2\sin\frac{(n+1)x}2 .
$$
4. 所以（$x\ne0$）[▶ 50:19](https://youtu.be/jIpvWmLk8cw?t=3019)
$$
B_n=\frac{\sin\frac{nx}2\sin\frac{(n+1)x}2}{\sin\frac x2},\qquad|B_n|\le\frac1{|\sin\frac x2|},
$$
   與 $n$ 無關，有界。依 Dirichlet test 收斂。$x=0$ 時每項是 0，顯然收斂。

> 以下**不是逐字稿內容**：上界在 $x=2k\pi$ 時要另外看（那時每項都是 0）。

**收斂到什麼** [▶ 51:46](https://youtu.be/jIpvWmLk8cw?t=3106)：週期函數只要看一個週期 $[-\pi,\pi]$：
$$
\sum_{n=1}^\infty\frac{\sin nx}n=\begin{cases}\frac12(\pi-x),&0<x\le\pi\\0,&x=0\\-\frac12(\pi+x),&-\pi\le x<0\end{cases}
$$
原點函數值是 0，右邊靠近 $\frac\pi2$、左邊靠近 $-\frac\pi2$（兩端點挖掉）。【口頭】典型求法是算這個函數的 Fourier series；另一個是找一個特殊的冪級數，證明它收斂到這個函數。講 power series 時會有一個習題叫你們算。 [▶ 54:39](https://youtu.be/jIpvWmLk8cw?t=3279)

> ⚠️ 逐字稿缺字：[▶ 52:46](https://youtu.be/jIpvWmLk8cw?t=3166)–[▶ 54:09](https://youtu.be/jIpvWmLk8cw?t=3249) 函數的公式聽不清（只有「二分子π」「護和分子排」），依講義 Remark 補。

---

## 4. Cauchy product：問題與兩個怪例子

[▶ 56:37](https://youtu.be/jIpvWmLk8cw?t=3397)

$\sum_{n=0}^\infty a_n=A$、$\sum_{n=0}^\infty b_n=B$（index 從 0 開始，方便和冪級數對照）。

**問題**：$AB$ 可不可以像有窮項那樣用分配律寫成
$$
a_0b_0+(a_1b_0+a_0b_1)+(a_2b_0+a_1b_1+a_0b_2)+\cdots=\sum_{n=0}^\infty c_n,\qquad c_n=\sum_{k=0}^na_kb_{n-k}?
$$
[▶ 57:37](https://youtu.be/jIpvWmLk8cw?t=3457)

【口頭】[▶ 58:37](https://youtu.be/jIpvWmLk8cw?t=3517) 這常常和冪級數有關：$\left(\sum a_nx^n\right)\left(\sum b_nx^n\right)$ 可不可以寫成 $\sum c_nx^n$？$c_0$ 是常數項、$c_1$ 是一次項、$c_2$ 是二次項的係數；再令 $x=1$ 是不是要成立？

**例 1：兩個收斂，乘積發散** [▶ 59:40](https://youtu.be/jIpvWmLk8cw?t=3580)：
$$
a_n=b_n=\frac{(-1)^n}{\sqrt{n+1}}:\quad1-\frac1{\sqrt2}+\frac1{\sqrt3}-\cdots\ \text{收斂（交錯）}.
$$
$$
|c_n|=\frac1{\sqrt1\sqrt{n+1}}+\frac1{\sqrt2\sqrt n}+\cdots+\frac1{\sqrt{n+1}\sqrt1}.
$$
每項分母 $\sqrt{k+1}\sqrt{n-k+1}$ 裡兩數相加都是 $n+2$；和為定數時兩數相等乘積最大，所以每項 $\ge\frac1{\frac{n+2}2}=\frac2{n+2}$。共 $n+1$ 項： [▶ 1:03:51](https://youtu.be/jIpvWmLk8cw?t=3831)
$$
|c_n|\ge\frac{2(n+1)}{n+2}\to2 .
$$
$c_n\not\to0$ ⇒ $\sum c_n$ 發散。 [▶ 1:04:52](https://youtu.be/jIpvWmLk8cw?t=3892)

【口頭】[▶ 1:05:41](https://youtu.be/jIpvWmLk8cw?t=3941) 這裡寫絕對值就不會有正負號的問題。

**例 2：兩個發散，乘積收斂** [▶ 1:06:41](https://youtu.be/jIpvWmLk8cw?t=4001)：
$$
\sum a_n=3+3+3^2+3^3+\cdots,\qquad\sum b_n=-2+2+2^2+2^3+\cdots,
$$
都發散。但
- $c_0=3\cdot(-2)=-6$；
- $c_1=3\cdot2+3\cdot(-2)=0$；
- $c_2=3\cdot2^2+3\cdot2-3^2\cdot2=3\cdot2(2+1)-3^2\cdot2=0$；
- $c_3=3\cdot2^3+3\cdot2^2+3^2\cdot2-3^3\cdot2=0$；……

$c_n=0$（$n\ge1$）⇒ $\sum c_n=-6$，它卻收斂了！ [▶ 1:12:08](https://youtu.be/jIpvWmLk8cw?t=4328)

【Q&A】[▶ 1:10:36](https://youtu.be/jIpvWmLk8cw?t=4236) 學生指出老師算的其實是 $c_3$ 不是 $c_2$，而且多了一個平方；老師：「對，真糟糕。」重算後 $c_3=0$。

【口頭】[▶ 1:12:41](https://youtu.be/jIpvWmLk8cw?t=4361) 兩個都收斂，Cauchy product 可能發散；兩個都發散，它又可能收斂。什麼條件下可以？

---

## 5. 兩個都絕對收斂 ⇒ Cauchy product 成立

[▶ 1:13:16](https://youtu.be/jIpvWmLk8cw?t=4396)

**定理 8.14**：$\sum|a_n|<\infty$ 且 $\sum|b_n|<\infty$ ⇒ $\sum c_n$ 收斂，且 $\sum c_n=\left(\sum a_n\right)\left(\sum b_n\right)$。（對複數也成立。）

**證明** [▶ 1:15:09](https://youtu.be/jIpvWmLk8cw?t=4509)：令 $\alpha=\sum|a_n|$、$\beta=\sum|b_n|$。

1. 有窮項分配律一定成立： [▶ 1:16:09](https://youtu.be/jIpvWmLk8cw?t=4569)
$$
\sum_{k=0}^n|c_k|\le\left(\sum_{k=0}^n|a_k|\right)\left(\sum_{k=0}^n|b_k|\right)\le\alpha\beta .
$$
   正項級數有界 ⇒ $\sum|c_k|$ 收斂 ⇒ $\sum c_k$ 收斂，記為 $C$。 [▶ 1:17:09](https://youtu.be/jIpvWmLk8cw?t=4629)
2. 再用有窮項分配律，令 $n\to\infty$，得 $C=AB$。 $\square$ [▶ 1:18:18](https://youtu.be/jIpvWmLk8cw?t=4698)

> 以下**不是逐字稿內容**：第 2 步嚴格寫法：$\left(\sum_{k\le n}a_k\right)\left(\sum_{l\le n}b_l\right)-\sum_{k\le n}c_k=\sum_{\substack{k,l\le n\\k+l>n}}a_kb_l$，其絕對值 $\le\sum_{k>n/2}|a_k|\cdot\beta+\alpha\cdot\sum_{l>n/2}|b_l|\to0$。課堂和講義都直接說「令 $n\to\infty$」。

【口頭】[▶ 1:19:23](https://youtu.be/jIpvWmLk8cw?t=4763) 這個條件太強了。

**定理 8.15**：$\sum a_n=A$、$\sum b_n=B$、$\sum c_n$ **三個都收斂** ⇒ $\sum c_n=AB$。 [▶ 1:20:07](https://youtu.be/jIpvWmLk8cw?t=4807) 【口頭】從 Abel 定理來看很簡單，過幾天談 Abel 定理時再證明。但要判斷 $\sum c_n$ 收斂有時並不容易——有沒有不需要看 $c_n$ 臉色的方法？ [▶ 1:22:05](https://youtu.be/jIpvWmLk8cw?t=4925)

---

## 6. Mertens 定理：一個絕對收斂就夠

[▶ 1:22:40](https://youtu.be/jIpvWmLk8cw?t=4960)

【口頭】[▶ 1:23:10](https://youtu.be/jIpvWmLk8cw?t=4990) Mertens 是德國數學家，和 Dedekind、Cantor 同時代。他很長壽、子孫眾多，沒有患憂鬱症——我們談過的 Cantor、Gödel、Baire 都是精神上出問題，這個人很健康。

**定理 8.16（Mertens）**：$\sum a_n=A$、$\sum b_n=B$，若 $\sum|a_n|<\infty$（只要一個絕對收斂），則 $\sum c_n=AB$。

**證明** [▶ 1:29:05](https://youtu.be/jIpvWmLk8cw?t=5345)：令 $A_n=\sum_{k\le n}a_k$、$B_n=\sum_{k\le n}b_k$、$C_n=\sum_{k\le n}c_k$、$\beta_n=B-B_n\to0$。

1. 按 $a_k$ 整理： [▶ 1:29:05](https://youtu.be/jIpvWmLk8cw?t=5345)
$$
C_n=a_0B_n+a_1B_{n-1}+\cdots+a_nB_0=a_0(B-\beta_n)+\cdots+a_n(B-\beta_0)=A_nB-\lambda_n,
$$
   $\lambda_n=a_0\beta_n+a_1\beta_{n-1}+\cdots+a_n\beta_0$。把 $B$ 抽出來，$A_n\to A$；只要證 $\lambda_n\to0$。 [▶ 1:30:31](https://youtu.be/jIpvWmLk8cw?t=5431)
2. 【口頭】$a_k$ 能發生作用的地方讓 $a_k$ 發揮（尾巴的 $a_k\to0$），$a_k$ 沒辦法發揮的地方讓 $\beta$ 發揮（$\beta_n\to0$）。 [▶ 1:31:40](https://youtu.be/jIpvWmLk8cw?t=5500)
3. 令 $\alpha=\sum|a_n|$。給定 $\varepsilon$，$\exists N$，$|\beta_k|<\varepsilon$（$k\ge N$）。拆成兩段（$n>N$）： [▶ 1:33:23](https://youtu.be/jIpvWmLk8cw?t=5603)
$$
|\lambda_n|\le\underbrace{|a_0\beta_n+\cdots+a_{n-N}\beta_N|}_{\beta\text{ 都 }<\varepsilon}+\underbrace{|a_{n-N+1}\beta_{N-1}+\cdots+a_n\beta_0|}_{\text{固定 }N\text{ 項}}\le\varepsilon\alpha+|a_{n-N+1}\beta_{N-1}+\cdots+a_n\beta_0| .
$$
4. 固定 $N$，令 $n\to\infty$：後面那 $N$ 項中每個 $a_{n-j}\to0$，整段 $\to0$。所以 [▶ 1:38:51](https://youtu.be/jIpvWmLk8cw?t=5931)
$$
\limsup_{n\to\infty}|\lambda_n|\le\varepsilon\alpha .
$$
   （不知道極限存不存在，但 limsup 一定存在。）
5. $\varepsilon$ 任意 ⇒ $\limsup|\lambda_n|=0$ ⇒ $\lambda_n\to0$ ⇒ $C=AB$。 $\square$ [▶ 1:39:21](https://youtu.be/jIpvWmLk8cw?t=5961)

【Q&A】[▶ 1:37:15](https://youtu.be/jIpvWmLk8cw?t=5835) 學生指出下標寫錯（應為 $a_{n-N}$），老師更正；最後也補上 $\lambda_n$ 要取絕對值。

> ⚠️ 逐字稿缺字：[▶ 1:24:20](https://youtu.be/jIpvWmLk8cw?t=5060)–[▶ 1:28:35](https://youtu.be/jIpvWmLk8cw?t=5315) 定理敘述和證明開頭大段雜訊（「明镜需要您的支持」等），依講義定理 8.16 補。

【口頭】[▶ 1:41:40](https://youtu.be/jIpvWmLk8cw?t=6100) 下節課講冪級數定理，再介紹 Abel 定理；剛才定理 8.15 從 Abel 定理來看很簡單。

---

## 7. 一頁速查表

- **正負項拆開**：$p_n=\frac{|a_n|+a_n}2$、$q_n=\frac{|a_n|-a_n}2$；條件收斂 ⇒ $\sum p_n=\sum q_n=\infty$（否則 $|a_n|=2p_n-a_n$ 收斂）。
- **Riemann 重排**：正項拉過 $\beta$ 就回頭、負項拉過 $\alpha$ 就回頭；超出量 $<$ 最後一項 $\to0$ ⇒ $\limsup B_n=\beta$、$\liminf B_n=\alpha$。$\beta=\infty$：取 $\beta_k\nearrow\infty$。
- **Dirichlet test**：$a_n\searrow0$、$|B_n|\le M$ ⇒ $\sum a_nb_n$ 收斂。分部求和 $|S_m-S_n|\le2Ma_{n+1}$。
- **$\sum\frac{\sin nx}n$**：$B_n=\frac{\sin\frac{nx}2\sin\frac{(n+1)x}2}{\sin\frac x2}$，$|B_n|\le\frac1{|\sin\frac x2|}$；和為 $\frac{\pi-x}2$（$0<x\le\pi$）。
- **Cauchy product** $c_n=\sum_{k=0}^na_kb_{n-k}$：$\frac{(-1)^n}{\sqrt{n+1}}$ 自乘 $|c_n|\ge\frac{2(n+1)}{n+2}\to2$ 發散；$3+3+3^2+\cdots$ 乘 $-2+2+2^2+\cdots$ 得 $-6$ 收斂。
- **兩個絕對收斂** ⇒ $\sum|c_k|\le\alpha\beta$ ⇒ 成立。**三個都收斂** ⇒ 成立（Abel，後證）。
- **Mertens**：一個絕對收斂即可。$C_n=A_nB-\lambda_n$，$\lambda_n=\sum a_k\beta_{n-k}$；$\limsup|\lambda_n|\le\varepsilon\alpha$。

---

## 8. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| Cauchy product 與冪級數相乘 | 第 30 集 冪級數 |
| 定理 8.15（三個都收斂）用 Abel 定理證 | 第 32 集 Abel 定理 |
| $\sum\frac{\sin nx}n$ 的和、$1-\frac13+\frac15-\cdots=\frac\pi4$ | 第 30–32 集 冪級數求和、Fourier series |

---

## 附：本集一句話總結

> **條件收斂的級數正負項各自發散，兩列火車拔河就能重排出任意 limsup／liminf；Dirichlet test 用分部求和證 $a_n\searrow0$ 乘部分和有界的 $b_n$ 必收斂（如 $\sum\frac{\sin nx}n$）；Cauchy product 不是隨便能乘——兩個都絕對收斂當然可以，Mertens 說一個絕對收斂就夠。**

---

## ⚠️ 待確認清單

1. 上課日期：逐字稿和講義都沒寫。

---

*筆記依據陳金次教授「高等微積分」單元 29 錄影逐字稿（whisper large-v3-turbo，1:42:20）與講義 `27_講義_正項級數(1).pdf` 整理。*
