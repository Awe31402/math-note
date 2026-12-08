---
course: 高等微積分（臺大數學系，101 學年度）
episode: 43
lecture: 單元 43
date: 待補
video: https://youtu.be/v1BldXJNwug
notes: 講義 `43_講義_再談積分－ Riemann 積分與 Darboux 積分(1).pdf`（第十一章 再談 Riemann 積分）§11.1 a Riemann 的觀點、b Darboux 的觀點、定理 11-1、c 定理 11-2 與 Lemma 11-1；§11.2 定理 11-3（d）pp. 1–5
---

# 第 43 集 · 單元 43：再談積分——Riemann 積分與 Darboux 積分 [▶ 影片](https://youtu.be/v1BldXJNwug)

← 上一集：[42](42-extrema-lagrange-multipliers.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[44](44-riemann-integral-tricks.md) →

> **課程**：高等微積分（Advanced Calculus），臺大數學系，NTU OCW 101 學年度 — 第 43 集
> **講者**：陳金次教授
> **來源**：YouTube 錄影逐字稿（1:44:26，whisper large-v3-turbo）＋ 講義 `43_講義_再談積分－ Riemann 積分與 Darboux 積分(1).pdf` pp. 1–5
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【Q&A】` 學生提問與回答
> - `【課堂討論】` 講者問、學生答
> - `【講義補充】` 講義有、課堂沒講
> - `⚠️ 逐字稿缺字` 字幕聽錯；寫出原字幕和修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：「Riemann」聽成「Rieman／Lieman／Limman／Rimen／Rumen／零門／倫利分哥」，「Darboux」聽成「Darbox／Dabos／Dablos／Dubox／Double／達伯斯／打BOX」，「Weierstrass」聽成「Welsbach」，「Cauchy」聽成「科學」，「$\varepsilon$-$\delta$」聽成「Ipsom Data／Ibsen Delta」，「分割（partition）」聽成「分课」，「mesh」聽成「Mesh／match」，「可積分」聽成「可積／可計／可及／可機／可G／格基／科技／可基因」，「積分」聽成「寄分／季婚／疾婚／次溫／銀河」，「有界（bounded）」聽成「Bunded／Mounted／Bundit」，「sup／inf」聽成「Soup／數不／硬／硬斧／應付」，「upper sum／lower sum」聽成「Apple上／up sum／Rho上／low sum／洛洛萨妙」，「upper／lower integral」聽成「up to integral／Law Integle」，「實數的完備性」聽成「十字的完備性」，「實數的建構」聽成「十字的建構／時速的建構」，「Lemma」聽成「類嘛／例碼／列印碼／雷媽」，「$\varepsilon'$」聽成「一種prime／YPSON-BELL／一宗貝勒索」，「習題」聽成「集體／吸體／C題」，「曙光」照用。逐字稿中「请不吝点赞…」「中文字幕志愿者」等是字幕雜訊，略去。以下一律用正確的字。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. Riemann 的觀點](#1-riemann-的觀點)
- [2. Darboux 的觀點](#2-darboux-的觀點)
- [3. 加細與定理 11-1](#3-加細與定理-11-1)
- [4. 定理 11-2：(R) ⇒ (D)](#4-定理-11-2r--d)
- [5. Lemma 11-1 與 (D) ⇒ (R)](#5-lemma-11-1-與-d--r)
- [6. 定理 11-3：乘積可積](#6-定理-11-3乘積可積)
- [7. 預告：用 lower sum 處理習題](#7-預告用-lower-sum-處理習題)
- [8. 一頁速查表](#8-一頁速查表)
- [9. 與後續集數的連結](#9-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 講義 |
|---|---|---|
| 歷史、Riemann 和 | [▶ 00:00](https://youtu.be/v1BldXJNwug?t=0) | §11.1 a |
| Riemann 可積 ⇒ 有界 | [▶ 10:35](https://youtu.be/v1BldXJNwug?t=635) | Remark 1 |
| Darboux 積分 | [▶ 11:35](https://youtu.be/v1BldXJNwug?t=695) | §11.1 b |
| 加細、定理 11-1 | [▶ 20:04](https://youtu.be/v1BldXJNwug?t=1204) | Remark 2、定理 11-1 |
| (R) ⇒ (D) | [▶ 27:03](https://youtu.be/v1BldXJNwug?t=1623) | 定理 11-2 |
| (D) ⇒ (R)、Lemma | [▶ 39:10](https://youtu.be/v1BldXJNwug?t=2350) | Lemma 11-1 |
| 乘積可積 | [▶ 1:23:51](https://youtu.be/v1BldXJNwug?t=5031) | 定理 11-3 |
| lower sum 竅門 | [▶ 1:42:07](https://youtu.be/v1BldXJNwug?t=6127) | — |

---

## 1. Riemann 的觀點

[▶ 00:00](https://youtu.be/v1BldXJNwug?t=0)

【課堂討論】老師問：初微的積分是做等分，還是任意分割？學生：做等分。老師：早期的積分就是做等分，因為那時數學還沒發展到很嚴密。今天介紹兩個給積分嚴格定義的人：Riemann 與 Darboux。

【口頭】[▶ 01:02](https://youtu.be/v1BldXJNwug?t=62) 第四章講過：極限到 1820 年代 Cauchy 給出 $\varepsilon$ 的觀念但不很嚴格；現在的寫法是 Weierstrass 在 1860 年左右講清楚的。Riemann 大概在那個時代，也用 $\varepsilon$-$\delta$ 講極限。

**定義** [▶ 02:22](https://youtu.be/v1BldXJNwug?t=142)：$f$ 定義在 $[a,b]$，$P:a=x_0<x_1<\cdots<x_n=b$ 為分割（partition），$\Delta x_i=x_i-x_{i-1}$，$\|P\|=\max\Delta x_i$（the mesh of $P$）。任取 $t_i\in[x_{i-1},x_i]$， [▶ 03:36](https://youtu.be/v1BldXJNwug?t=216)
$$
\sum_{i=1}^nf(t_i)\Delta x_i
$$
稱為 **Riemann sum**（每個小區間任意取一點，做長方形）。 [▶ 05:09](https://youtu.be/v1BldXJNwug?t=309)

若存在 $A$ 使 [▶ 06:09](https://youtu.be/v1BldXJNwug?t=369)
$$
\forall\varepsilon>0,\ \exists\delta>0:\quad\left|\sum_{i=1}^nf(t_i)\Delta x_i-A\right|<\varepsilon\quad\text{當 }\|P\|<\delta,
$$
稱 $f$ 在 $[a,b]$ 上 **Riemann 可積分**，$A=(R)\int_a^bf(x)\,dx$。前面加 $(R)$，因為等一下要介紹 Darboux 積分。 [▶ 07:12](https://youtu.be/v1BldXJNwug?t=432)

【口頭】[▶ 08:31](https://youtu.be/v1BldXJNwug?t=511) Riemann 活到 1866 年；實數的建構大約在 1860–1870 年代，Riemann 定義積分時實數的完備性可能還沒出來，所以只能這樣定義。Darboux 晚幾年，實數的完備性已普遍被接受，所以能用 sup、inf。初微看到的其實是 Darboux 積分；兩者等價，很多課本把 Darboux 積分也叫 Riemann 積分，「這實在是委屈了 Darboux」。 [▶ 09:03](https://youtu.be/v1BldXJNwug?t=543)

**Remark：Riemann 可積 ⇒ 有界** [▶ 10:35](https://youtu.be/v1BldXJNwug?t=635)：定義沒要求 $f$ 有界。但若 $f$ 無界，分割好後可以把某個 $t_i$ 取在 $f$ 很大的地方，Riemann sum 可以任意大，不可能和 $A$ 相差小於 $\varepsilon$。

【講義補充】講義用 $\varepsilon=1$ 說明；$A$ 唯一；以及 Remark 3：$\left|\sum f(t_i)\Delta x_i-\sum f(s_i)\Delta x_i\right|<\varepsilon$（$\|P\|<\delta$，$t_i,s_i$ 任取）。Riemann（1826–1866）約 1854 年提出，Darboux（1842–1917）約 1870 年代提出。

---

## 2. Darboux 的觀點

[▶ 11:35](https://youtu.be/v1BldXJNwug?t=695)

$f$ 在 $[a,b]$ **有界**，$P$ 為分割。 [▶ 12:08](https://youtu.be/v1BldXJNwug?t=728)
$$
M_i=\sup_{x_{i-1}\le x\le x_i}f(x),\qquad m_i=\inf_{x_{i-1}\le x\le x_i}f(x).
$$
【口頭】初微考慮連續函數，所以取 maximum、minimum；Darboux 時代實數有完備性，就有 sup、inf。 [▶ 13:10](https://youtu.be/v1BldXJNwug?t=790)

- **upper sum（盈和）**：$U(P,f)=\sum M_i\Delta x_i$； [▶ 14:31](https://youtu.be/v1BldXJNwug?t=871)
- **lower sum（虧和）**：$L(P,f)=\sum m_i\Delta x_i$。

上、下積分（upper / lower integral）： [▶ 16:14](https://youtu.be/v1BldXJNwug?t=974)
$$
\overline{\int_a^b}f\,dx=\inf_PU(P,f),\qquad\underline{\int_a^b}f\,dx=\sup_PL(P,f).
$$
兩者相等時稱 $f$ **Darboux 可積分**，共同值記作 $(D)\int_a^bf(x)\,dx$。 [▶ 17:54](https://youtu.be/v1BldXJNwug?t=1074)

【口頭】[▶ 18:56](https://youtu.be/v1BldXJNwug?t=1136) Darboux 積分一開始就要求有界，不然 sup、inf 會出問題。Darboux 積分處理上比較方便。

---

## 3. 加細與定理 11-1

[▶ 20:04](https://youtu.be/v1BldXJNwug?t=1204)

**Remark** [▶ 20:38](https://youtu.be/v1BldXJNwug?t=1238)：$P_1\subset P_2$（$P_2$ 分得更細）⇒
$$
U(P_2,f)\le U(P_1,f),\qquad L(P_2,f)\ge L(P_1,f).
$$
圖：中間多插點，原本整段取的 sup 變成兩段各取 sup，只會變小。 [▶ 22:45](https://youtu.be/v1BldXJNwug?t=1365)

> ⚠️ 逐字稿缺字：[▶ 28:03](https://youtu.be/v1BldXJNwug?t=1683) 學生指出板書 $P_1$、$P_2$ 寫反，老師：「對對對，謝謝。」上面已照講義寫成 $P_1\subset P_2$。

**定理 11-1** [▶ 24:34](https://youtu.be/v1BldXJNwug?t=1474)：$f$ 在 $[a,b]$ 上 Darboux 可積分 ⇔ $\forall\varepsilon>0$，$\exists P$，$U(P,f)-L(P,f)<\varepsilon$。

【口頭】第四章講過，那時為了打通微積分的「任督二脈」，沒提 Darboux 的名字，用 Riemann 積分稱呼它；其實那裡講的是 Darboux 積分。

---

## 4. 定理 11-2：(R) ⇒ (D)

[▶ 27:03](https://youtu.be/v1BldXJNwug?t=1623)

**定理 11-2**：$f$ 在 $[a,b]$ 有界。$f$ Riemann 可積分 ⇔ Darboux 可積分，且 $(R)\int_a^bf=(D)\int_a^bf$。

【口頭】[▶ 28:33](https://youtu.be/v1BldXJNwug?t=1713) Riemann 在每個區間選一點，Darboux 取 sup、inf。sup 不一定被取到，但可以取一點跟它很接近，事情就結束了。

**證明 (R) ⇒ (D)** [▶ 29:03](https://youtu.be/v1BldXJNwug?t=1743)：

1. $f$ Riemann 可積 ⇒ $f$ 有界，$M_i$、$m_i$ 有意義。$\forall\varepsilon>0$，$\exists\delta$，$\|P\|<\delta$ 時 $\left|\sum f(t_i)\Delta x_i-A\right|<\frac\varepsilon4$（$t_i$ 任取）。 [▶ 30:10](https://youtu.be/v1BldXJNwug?t=1810)
2. 固定這樣的 $P$。給 $\varepsilon'>0$，取 $t_i,s_i\in[x_{i-1},x_i]$ 使 [▶ 31:49](https://youtu.be/v1BldXJNwug?t=1909)
$$
f(t_i)>M_i-\varepsilon',\qquad f(s_i)<m_i+\varepsilon'.
$$
3. 於是 [▶ 33:30](https://youtu.be/v1BldXJNwug?t=2010)
$$
U(P,f)=\sum M_i\Delta x_i<\sum f(t_i)\Delta x_i+\varepsilon'(b-a),\qquad L(P,f)>\sum f(s_i)\Delta x_i-\varepsilon'(b-a).
$$
   取 $\varepsilon'=\frac\varepsilon{4(b-a)}$。 [▶ 34:36](https://youtu.be/v1BldXJNwug?t=2076)
4. 相減： [▶ 37:08](https://youtu.be/v1BldXJNwug?t=2228)
$$
U-L<\left|\sum f(t_i)\Delta x_i-A\right|+\left|A-\sum f(s_i)\Delta x_i\right|+\frac\varepsilon2<\frac\varepsilon4+\frac\varepsilon4+\frac\varepsilon2=\varepsilon .
$$
5. 由定理 11-1，$f$ Darboux 可積。 $\square$ [▶ 38:40](https://youtu.be/v1BldXJNwug?t=2320)

> ⚠️ 逐字稿缺字：[▶ 36:38](https://youtu.be/v1BldXJNwug?t=2198) 老師邊講邊調整常數（「除一個 2」「除一個 4」）；上面整理成一致的 $\frac\varepsilon4$、$\frac\varepsilon2$ 寫法。

【講義補充】講義寫法：Remark 3 的不等式對 $t_i$ 取 sup、對 $s_i$ 取 inf，直接得 $U-L\le\frac\varepsilon2$。

---

## 5. Lemma 11-1 與 (D) ⇒ (R)

[▶ 39:10](https://youtu.be/v1BldXJNwug?t=2350)

**Lemma 11-1**：$f$ 在 $[a,b]$ 有界 ⇒ $\forall\varepsilon>0$，$\exists\delta$，$\|P\|<\delta$ 時
$$
\underline{\int_a^b}f-\varepsilon<L(P,f),\qquad U(P,f)<\overline{\int_a^b}f+\varepsilon .
$$
【口頭】重點是：不是「存在某個 $P$」，而是**所有 mesh 夠小的 $P$** 都行。 [▶ 47:48](https://youtu.be/v1BldXJNwug?t=2868)

**先用 Lemma 證 (D) ⇒ (R)** [▶ 41:13](https://youtu.be/v1BldXJNwug?t=2473)：$f$ Darboux 可積，$A=(D)\int_a^bf$ 等於上、下積分。$\|P\|<\delta$ 時，
$$
A-\varepsilon<L(P,f)\le\sum f(t_i)\Delta x_i\le U(P,f)<A+\varepsilon
$$
（$t_i$ 任取，$f(t_i)$ 夾在 $m_i$、$M_i$ 之間）⇒ $\left|\sum f(t_i)\Delta x_i-A\right|<\varepsilon$ ⇒ Riemann 可積，積分相等。 $\square$ [▶ 45:09](https://youtu.be/v1BldXJNwug?t=2709)

**Lemma 的證明**（只證 upper sum；lower sum 同理，最後取 $\delta=\min(\delta_1,\delta_2)$）[▶ 50:22](https://youtu.be/v1BldXJNwug?t=3022)：

1. 由 inf 的定義，$\exists P_0:a=x_0<x_1<\cdots<x_n=b$，$U(P_0,f)<\overline\int f+\frac\varepsilon2$。這個 $n$ 由 $P_0$ 決定，固定。 [▶ 52:37](https://youtu.be/v1BldXJNwug?t=3157)
2. 令 $\lambda=\min\Delta x_i$（$P_0$ 的），取 $\delta<\lambda$（待定）。設 $P:a=y_0<\cdots<y_m=b$，$\|P\|<\delta$。 [▶ 53:53](https://youtu.be/v1BldXJNwug?t=3233)
3. 找出 $P$ 中夾住 $x_1,\dots,x_{n-1}$ 的區間 $I_1,\dots,I_{n-1}$。令 $P'=P\cup P_0$（更細）。 [▶ 55:23](https://youtu.be/v1BldXJNwug?t=3323)
4. $U(P,f)\ge U(P',f)$；而且兩者只在 $I_j$ 上不同：其他區間沒有插進點，sup 一樣，一減就消掉。 [▶ 59:33](https://youtu.be/v1BldXJNwug?t=3573)
5. 設 $m\le f\le M$。每個 $I_j$ 上差不超過 $(M-m)\cdot|I_j|\le(M-m)\delta$，共不到 $n$ 塊： [▶ 1:05:57](https://youtu.be/v1BldXJNwug?t=3957)
$$
U(P,f)-U(P',f)\le n(M-m)\delta<\frac\varepsilon2\quad\text{當 }\delta<\frac{\varepsilon}{2n(M-m)} .
$$
6. $P'\supset P_0$ ⇒ $U(P',f)\le U(P_0,f)<\overline\int f+\frac\varepsilon2$。合起來 $U(P,f)<\overline\int f+\varepsilon$。 $\square$ [▶ 1:09:41](https://youtu.be/v1BldXJNwug?t=4181)

【口頭】[▶ 1:12:36](https://youtu.be/v1BldXJNwug?t=4356) 以後就把 Darboux 積分也叫 Riemann 積分，因為 Riemann 先提出觀念；Darboux 的方法比較簡單。

**圖解** [▶ 1:13:30](https://youtu.be/v1BldXJNwug?t=4410)：老師用 $P_0:x_0<x_1<x_2<x_3$、$P:y_0<\dots<y_4$ 畫簡單例子：只有含 $x_1$、$x_2$ 的 $[y_1,y_2]$、$[y_2,y_3]$ 會被干擾，其餘區間對 $P$ 與 $P'$ 的 sup 一樣，相減消掉。

【Q&A】[▶ 1:21:13](https://youtu.be/v1BldXJNwug?t=4873) 學生問順序。老師：先選 $P_0$（使 $U(P_0)$ 和上積分差小於 $\frac\varepsilon2$），$n$ 就由 $P_0$ 決定；再選 $\delta$ 讓分割夠細，使估計成立。和 $P_0$ 做 union 是為了得到比兩者都細的分割，才有 $U(P')\le U(P_0)$。

【講義補充】講義用 $|f|<M$，估計成 $2nM\delta_1<\frac\varepsilon2$（$\delta_1<\frac\varepsilon{4nM}$）。

> ⚠️ 待確認：講義 Lemma 11-1 敘述寫「$U(P,f)<\int_a^bf(x)f(x)dx+\epsilon$」，多了一個 $f(x)$；(R) ⇒ (D) 證明寫「依定理 10-1」，應是定理 11-1。都疑似筆誤。

---

## 6. 定理 11-3：乘積可積

[▶ 1:23:51](https://youtu.be/v1BldXJNwug?t=5031)

**定理 11-3**：$f,g$ 在 $[a,b]$ Riemann 可積 ⇒ $kf$、$f+g$、$f-g$、$fg$ 都可積（$\int kf=k\int f$，$\int(f+g)=\int f+\int g$，$\int_a^b=\int_a^c+\int_c^b$）。前面幾個留作習題，只證 $fg$。 [▶ 1:24:53](https://youtu.be/v1BldXJNwug?t=5093)

【口頭】[▶ 1:26:24](https://youtu.be/v1BldXJNwug?t=5184) $M_i(fg)=\sup f(x)g(x)$ 跟 $M_i(f)$、$M_i(g)$ 怎麼扯上關係，真的不知所措。數學有個竅門，不只是數學：**碰到難的問題，就把它簡單化**，看簡單的會不會做，看能不能看出一點曙光。

**步驟**：

1. **最簡單：$f=g$，且 $f\ge0$** [▶ 1:27:28](https://youtu.be/v1BldXJNwug?t=5248)。一般 $M_i(f^2)\ne M_i(f)^2$（正負號會出問題），但 $f\ge0$ 時 sup 的平方 = 平方的 sup：$M_i(f^2)=M_i(f)^2$、$m_i(f^2)=m_i(f)^2$。設 $0\le f\le M$： [▶ 1:30:18](https://youtu.be/v1BldXJNwug?t=5418)
$$
U(P,f^2)-L(P,f^2)=\sum(M_i+m_i)(M_i-m_i)\Delta x_i\le2M\left[U(P,f)-L(P,f)\right].
$$
   取 $P$ 使 $U(P,f)-L(P,f)<\frac\varepsilon{2M}$ ⇒ $f^2$ 可積。 [▶ 1:33:15](https://youtu.be/v1BldXJNwug?t=5595)
2. **一般 $f$** [▶ 1:34:53](https://youtu.be/v1BldXJNwug?t=5693)：「$f$ 不大於 0，你讓它大於 0，怕什麼？」$f$ 有界 ⇒ $\exists k$，$f+k>0$。$f+k$ 可積 ⇒ $(f+k)^2=f^2+2kf+k^2$ 可積；$2kf$、$k^2$ 可積 ⇒ $f^2$ 可積。 [▶ 1:37:01](https://youtu.be/v1BldXJNwug?t=5821)
3. **$fg$** [▶ 1:39:44](https://youtu.be/v1BldXJNwug?t=5984)：$f+g$ 可積 ⇒ $(f+g)^2=f^2+2fg+g^2$ 可積 ⇒ $2fg$ 可積 ⇒ $fg$ 可積。 $\square$

【口頭】[▶ 1:38:10](https://youtu.be/v1BldXJNwug?t=5890) 碰到困難就做簡單的；簡單的不會做，就加條件，弄到能 handle；能 handle 之後，曙光常常就出來了。

---

## 7. 預告：用 lower sum 處理習題

[▶ 1:42:07](https://youtu.be/v1BldXJNwug?t=6127)

【口頭】Riemann 積分有個竅門，習題裡好幾題要用：把 lower sum 看成一個階梯函數 $\psi=\sum m_i\chi_{I_i}$ 的積分。分割夠細（例如 $n$ 等分）時 $\int\psi=L(P,f)\to\int_a^bf$。要問某性質對可積函數成不成立，常常只要看它對這些 lower sum（階梯函數）對不對，再 pass limit。下節課再講。

以下**不是逐字稿內容**，是依板書描述推論的記號：$\chi_{I_i}$ 表示區間 $I_i$ 的特徵函數；老師口頭只說「令 $\psi=\sum m_i$…這個東西的積分就是 lower sum」。

---

## 8. 一頁速查表

- **Riemann 可積**：$\exists A$，$\forall\varepsilon\,\exists\delta$，$\|P\|<\delta$ ⇒ $\left|\sum f(t_i)\Delta x_i-A\right|<\varepsilon$。可積 ⇒ 有界。
- **Darboux 可積**：$\inf_PU(P,f)=\sup_PL(P,f)$；⇔ $\forall\varepsilon\,\exists P$，$U-L<\varepsilon$（定理 11-1）。
- **加細**：$P_1\subset P_2$ ⇒ $U$ 變小、$L$ 變大。
- **(R) ⇒ (D)**：取 $f(t_i)>M_i-\varepsilon'$、$f(s_i)<m_i+\varepsilon'$，兩個 Riemann sum 都接近 $A$ ⇒ $U-L$ 小。
- **Lemma 11-1**：所有 $\|P\|<\delta$ 的 $U(P,f)$ 都接近上積分。關鍵：$P'=P\cup P_0$，$U(P)-U(P')\le n(M-m)\delta$（只有夾住 $P_0$ 分點的 $n$ 塊不同）。
- **(D) ⇒ (R)**：$L(P)\le\sum f(t_i)\Delta x_i\le U(P)$，兩端都在 $A\pm\varepsilon$ 內。
- **$fg$ 可積**：$f\ge0$ ⇒ $U(f^2)-L(f^2)\le2M(U(f)-L(f))$；一般 $f$ 加常數；$fg=\frac12\left[(f+g)^2-f^2-g^2\right]$。

---

## 9. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 定理 11-4（$g\circ f$ 可積）、$|f|$ 可積、可積函數的刻畫 | 第 44 集 |
| lower sum ＝ 階梯函數的積分（處理習題的竅門） | 第 44 集 |
| 重積分、曲面面積 | 第 49 集起 |

---

## 附：本集一句話總結

> **Riemann 用「任取一點」的和、Darboux 用 sup/inf 的盈和虧和來定義積分；兩者等價——(R)⇒(D) 靠 sup、inf 可以被逼近，(D)⇒(R) 靠 Lemma：mesh 夠小時盈和一定接近上積分（和 $P_0$ 取聯集，只有 $n$ 塊不同）。乘積可積則示範「先做簡單的（$f=g$、$f\ge0$），再加常數推廣」。**

---

## ⚠️ 待確認清單

1. 講義 Lemma 11-1 的 $\int f(x)f(x)dx$ 與 (R)⇒(D) 引用「定理 10-1」，疑似筆誤（應為 $\int f(x)dx$、定理 11-1）。
2. 上課日期：逐字稿和講義都沒寫。

---

*筆記依據陳金次教授「高等微積分」單元 43 錄影逐字稿（whisper large-v3-turbo，1:44:26）與講義 `43_講義_再談積分－ Riemann 積分與 Darboux 積分(1).pdf` 整理。*
