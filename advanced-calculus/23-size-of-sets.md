---
course: 高等微積分（臺大數學系，101 學年度）
episode: 23
lecture: 單元 23
date: 待補
video: https://youtu.be/DMIshEbE9Tw
notes: 講義 `19_講義_Metric Space(1).pdf`（第六章）§6.6 例 2（有理點連續、無理點不連續的函數不存在）、§6.7 集合的大小 pp. 21–25；`24_講義_連續函數諸性質(1).pdf`（第七章 再談連續函數）§7.1 定義 7.1.1、定理 7.1.1 pp. 1–2
---

# 第 23 集 · 單元 23：集合的大小 [▶ 影片](https://youtu.be/DMIshEbE9Tw)

← 上一集：[22](22-baire-category-theorem.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[24](24-properties-of-continuous-functions.md) →

> **課程**：高等微積分（Advanced Calculus），臺大數學系，NTU OCW 101 學年度 — 第 23 集
> **講者**：陳金次教授
> **來源**：YouTube 錄影逐字稿（1:32:30，whisper large-v3-turbo）＋ 講義第六章 pp. 21–25、第七章 pp. 1–2
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【講義補充】` 講義有、課堂沒講
> - `⚠️ 逐字稿缺字` 字幕聽錯；寫出原字幕和修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：「Baire」聽成「Bias／佩斯／貝斯」，「nowhere dense」聽成「Nowhere to dance／Norquia電池／North Korea Dance」，「jump」聽成「醬／降」，「振幅」聽成「震乎／正乎／政府」，「first／second category」聽成「Fulls Category／D類集」，「poor／rich」聽成「Pool／Reach」，「測度」聽成「側度」，「Lebesgue」聽成「The big／The Bag／Lebec」，「Cantor set」聽成「Kento set／candle set」，「topology」聽成「拓幅／拓譜／拓埔／頭髮」，「metric space」聽成「matric space」，「inverse」聽成「inverse／印」。以下一律用正確的字。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 不存在「有理點連續、無理點不連續」的函數](#1-不存在有理點連續無理點不連續的函數)
- [2. 第一類集、第二類集](#2-第一類集第二類集)
- [3. 三種看集合大小的觀點](#3-三種看集合大小的觀點)
- [4. Lebesgue 測度（概念）](#4-lebesgue-測度概念)
- [5. 三種觀點的比較](#5-三種觀點的比較)
- [6. 第六章回顧：期中考的重點](#6-第六章回顧期中考的重點)
- [7. 第七章：metric space 上的連續函數](#7-第七章metric-space-上的連續函數)
- [8. 一頁速查表](#8-一頁速查表)
- [9. 與後續集數的連結](#9-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 講義 |
|---|---|---|
| 有理點連續、無理點不連續？ | [▶ 01:30](https://youtu.be/DMIshEbE9Tw?t=90) | §6.6 例 2 |
| 第一類、第二類集 | [▶ 24:13](https://youtu.be/DMIshEbE9Tw?t=1453) | 定義 |
| 三種觀點、測度 | [▶ 28:48](https://youtu.be/DMIshEbE9Tw?t=1728) | §6.7 |
| 比較 | [▶ 40:58](https://youtu.be/DMIshEbE9Tw?t=2458) | §6.7 A–C |
| 第六章回顧 | [▶ 1:00:54](https://youtu.be/DMIshEbE9Tw?t=3654) | — |
| 連續 ⇔ 開集的原像是開集 | [▶ 1:04:36](https://youtu.be/DMIshEbE9Tw?t=3876) | 定理 7.1.1 |

---

## 1. 不存在「有理點連續、無理點不連續」的函數

[▶ 01:30](https://youtu.be/DMIshEbE9Tw?t=90)

【口頭】complete metric space 裡面有很多料，不可能寫成可數個 nowhere dense 的聯集。習題（習題四）：
$$
f(x)=\begin{cases}\frac1p, & x=\frac qp,\ p,q\text{ 互質}\\ 0, & \text{其他}\end{cases}
$$
在無理點連續、在有理點不連續。習題六反過來問：**不存在**函數在有理點連續、在無理點不連續。「這是一個很典型的 Baire category 的問題。」 [▶ 02:01](https://youtu.be/DMIshEbE9Tw?t=121)

**工具**：上一集證了：$[0,1]$ 中的無理點 $A$ 不能寫成 $\bigcup F_n$（$F_n$ closed）。 [▶ 05:36](https://youtu.be/DMIshEbE9Tw?t=336)

**振幅與 jump** [▶ 06:52](https://youtu.be/DMIshEbE9Tw?t=412)：$x\in[0,1]$，$\delta>0$，$I_\delta(x)=(x-\delta,x+\delta)\cap[0,1]$。
$$
\omega_\delta(x)=\sup_{x_1,x_2\in I_\delta(x)}|f(x_1)-f(x_2)|\quad(\text{f 在 }I_\delta(x)\text{ 上的振幅}),
$$
$\omega_\delta(x)$ 隨 $\delta$ 遞減（$\delta\downarrow$ 區間變小）而遞減，所以可取極限
$$
j(x)=\lim_{\delta\to0}\omega_\delta(x)\quad(\text{f 在 }x\text{ 的 jump}).
$$
$f$ 在 $x$ 不連續 ⇔ $j(x)>0$。 [▶ 08:57](https://youtu.be/DMIshEbE9Tw?t=537)

**證明**：

1. 令 $F_n=\{x:j(x)\ge\frac1n\}$。若存在這樣的 $f$，則不連續點集 = 無理點 $A=\bigcup_nF_n$。 [▶ 10:22](https://youtu.be/DMIshEbE9Tw?t=622)
2. **Claim：$F_n$ closed**，即 $F_n^c$ open。 [▶ 13:12](https://youtu.be/DMIshEbE9Tw?t=792)
   - $x\in F_n^c$ ⇒ $j(x)<\frac1n$ ⇒ $\exists\delta>0$，$\omega_\delta(x)<\frac1n$（$\omega_\delta$ 遞減趨近 $j(x)$）。 [▶ 14:45](https://youtu.be/DMIshEbE9Tw?t=885)
   - 即 $|f(x_1)-f(x_2)|<\frac1n$，$\forall x_1,x_2\in I_\delta(x)$。
   - $\forall z\in I_\delta(x)$，$\exists\rho>0$，$I_\rho(z)\subset I_\delta(x)$。小區域的振幅 $\le$ 大區域的振幅：$\omega_\rho(z)\le\omega_\delta(x)<\frac1n$ ⇒ $j(z)<\frac1n$ ⇒ $z\in F_n^c$。 [▶ 20:38](https://youtu.be/DMIshEbE9Tw?t=1238)
   - 所以 $I_\delta(x)\subset F_n^c$，$F_n^c$ open。
3. 無理點 = 可數個閉集的聯集，矛盾。 $\square$ [▶ 22:52](https://youtu.be/DMIshEbE9Tw?t=1372)

> ⚠️ 逐字稿缺字：[▶ 17:14](https://youtu.be/DMIshEbE9Tw?t=1034)–[▶ 18:58](https://youtu.be/DMIshEbE9Tw?t=1138) 有一段亂碼（英文雜訊），內容依講義 §6.6 例 2 補。

【口頭】[▶ 05:04](https://youtu.be/DMIshEbE9Tw?t=304) 老師先問有沒有同學做出來，請做出來的上台講。

---

## 2. 第一類集、第二類集

[▶ 24:13](https://youtu.be/DMIshEbE9Tw?t=1453)

- $E$ nowhere dense：$\bar E$ 不含 open set。【口頭】在拓樸的眼光下，這是沒有什麼內容的東西——**poor**。 [▶ 24:43](https://youtu.be/DMIshEbE9Tw?t=1483)
- $A=\bigcup_{n=1}^\infty E_n$，$E_n$ nowhere dense：雖然是可數個聯集，但每一個都很 poor，所以還是 poor。稱 $A$ 為**第一類集**（first category）。 [▶ 25:16](https://youtu.be/DMIshEbE9Tw?t=1516)
- 非第一類集稱為**第二類集**（second category）。 [▶ 26:53](https://youtu.be/DMIshEbE9Tw?t=1613)

**Baire 定理**：complete metric space 是 second category。 [▶ 28:09](https://youtu.be/DMIshEbE9Tw?t=1689)

---

## 3. 三種看集合大小的觀點

[▶ 28:48](https://youtu.be/DMIshEbE9Tw?t=1728)

1. **計數（counting）**：Cantor 用 1-1 對應去看——countable 很少，uncountable 很多。
2. **測度（measure）**：測度 0 好像沒什麼東西；測度大一點好像蠻有東西。
3. **拓樸（topology）**：nowhere dense、第一類集沒什麼東西；第二類集有東西。

【口頭】[▶ 29:53](https://youtu.be/DMIshEbE9Tw?t=1793) 這三種觀點不一定互通：塊頭很大的人未必學問很好，很有錢的人不一定有學問、也不一定快樂。用不同的面貌去看一個東西，對它的了解就更清楚；但不是說誰一定 imply 誰。

【講義補充】人有高矮胖瘦，富貴清貧，賢智愚鈍。高大者未必富貴，富貴者未必賢智，賢智不必高大。於集合亦然。

---

## 4. Lebesgue 測度（概念）

[▶ 30:57](https://youtu.be/DMIshEbE9Tw?t=1857)

1. **區間**：$I=(a,b),[a,b),(a,b],[a,b]$，$m(I)=b-a$。
2. **有界開集** [▶ 31:37](https://youtu.be/DMIshEbE9Tw?t=1897)：$V=\bigcup_{n=1}^\infty I_n$，$I_n$ 互斥開區間（$\mathbb R$ 中開集的結構，第 17 集），定義 $m(V)=\sum m(I_n)$。
3. **外測度** [▶ 33:59](https://youtu.be/DMIshEbE9Tw?t=2039)：$E$ 任意集合，
$$
m^*(E)=\inf\{m(V):V\text{ 為有界開集},\ V\supset E\}.
$$
   【口頭】從外面用 open set 去蓋它，open set 可測，取 inf。
4. **compact 集** [▶ 35:00](https://youtu.be/DMIshEbE9Tw?t=2100)：$K$ compact ⇒ bounded，取 $[a,b]\supset K$，$(a,b)-K$ 是有界開集，定義 $m(K)=m([a,b])-m([a,b]-K)$。這個定義和 $[a,b]$ 的選取無關（老師不去證）。
5. **內測度** [▶ 37:11](https://youtu.be/DMIshEbE9Tw?t=2231)：
$$
m_*(E)=\sup\{m(K):K\text{ compact},\ K\subset E\}.
$$
   【口頭】從裡面用 compact set 去撐開它，取 sup。
6. 若 $m^*(E)=m_*(E)$，稱 $E$ 為 **Lebesgue 可測**，共同值記 $m(E)$。 [▶ 37:54](https://youtu.be/DMIshEbE9Tw?t=2274)

【口頭】[▶ 39:35](https://youtu.be/DMIshEbE9Tw?t=2375) 不一定每個集合都可測，書上有反例，這裡不談太多。

【講義補充】7. $m$ 具可列加性：$A_n$ 互斥可測 ⇒ $m(\bigcup A_n)=\sum m(A_n)$。以上只是概念性描述，任何實分析的課本都有完整介紹。

---

## 5. 三種觀點的比較

[▶ 40:58](https://youtu.be/DMIshEbE9Tw?t=2458)

| | poor | rich |
|---|---|---|
| counting | countable | uncountable |
| 測度 | $m(E)=0$ | $m(E)>0$ |
| topology | first category | second category |

[▶ 41:28](https://youtu.be/DMIshEbE9Tw?t=2488)

**A. counting poor ⇒ 其他兩個都 poor**

- $E$ countable ⇒ first category：每一點都是 nowhere dense，可數個點的聯集。 [▶ 43:18](https://youtu.be/DMIshEbE9Tw?t=2598)
- $E$ countable ⇒ $m(E)=0$ [▶ 45:40](https://youtu.be/DMIshEbE9Tw?t=2740)：$E=\{x_1,x_2,\dots\}$，給定 $\varepsilon>0$，$I_n=\left(x_n-\frac\varepsilon{2^{n+1}},x_n+\frac\varepsilon{2^{n+1}}\right)$，$m(I_n)=\frac\varepsilon{2^n}$。$E\subset\bigcup I_n$，
$$
m^*(E)\le\sum_n\frac\varepsilon{2^n}=\varepsilon
$$
  （有重疊會更小）。$\varepsilon$ 任意 ⇒ $m^*(E)=0$，內測度當然也是 0。 [▶ 47:16](https://youtu.be/DMIshEbE9Tw?t=2836)

> ⚠️ 逐字稿缺字：[▶ 47:46](https://youtu.be/DMIshEbE9Tw?t=2866) 老師口誤說「等於兩倍的 $\varepsilon$」；依上面 $I_n$ 的取法總長為 $\varepsilon$（上一集用 $\frac\varepsilon{2^n}$ 半徑時是 $2\varepsilon$）。

【口頭】「各位有點東西」的反方向就不一定了。 [▶ 48:50](https://youtu.be/DMIshEbE9Tw?t=2930)

**B. uncountable ⇏ rich**

- **uncountable ⇏ $m>0$**：Cantor set 挖掉的總長是 1，剩下測度 0，但 uncountable。 [▶ 49:25](https://youtu.be/DMIshEbE9Tw?t=2965)
- **uncountable ⇏ second category**：Cantor set 是 closed，幾乎被挖光，取 closure 還是它本身，不包含任何開區間 ⇒ nowhere dense ⇒ first category。 [▶ 50:36](https://youtu.be/DMIshEbE9Tw?t=3036)

**C. $m>0$ ⇏ second category** [▶ 52:15](https://youtu.be/DMIshEbE9Tw?t=3135)：$m>0$ 當然 uncountable；但不一定 second category。**測度為正的 Cantor 型集**：給定 $0<\varepsilon<1$，

- 第一次從正中間挖走長 $\frac\varepsilon3$ 的開區間；
- 第二次從剩下兩段的正中間各挖走 $\frac\varepsilon{3^2}$；
- 第三次各挖走 $\frac\varepsilon{3^3}$（共 $2^2$ 段）……

挖走的總長 [▶ 55:50](https://youtu.be/DMIshEbE9Tw?t=3350)
$$
\frac\varepsilon3+2\cdot\frac\varepsilon{3^2}+2^2\cdot\frac\varepsilon{3^3}+\cdots=\frac\varepsilon3\left(1+\frac23+\left(\frac23\right)^2+\cdots\right)=\frac\varepsilon3\cdot3=\varepsilon ,
$$
剩下的集合 $E$ 測度 $1-\varepsilon>0$。但 $E$ closed、不含任何開區間 ⇒ nowhere dense ⇒ first category。【口頭】topology 和測度 0 的 Cantor set 一樣，沒有改變。 [▶ 57:23](https://youtu.be/DMIshEbE9Tw?t=3443)

**D. second category ⇒ $m>0$？** 留作習題。 [▶ 58:31](https://youtu.be/DMIshEbE9Tw?t=3511)

【講義補充】講義 §6.7 的完整列表：B-b-(ii) 第二類集的測度未必 $>0$；C-a-(ii) 測度 0 的集合未必是第一類集——兩者是同一個習題。

> 以下**不是逐字稿內容**：講義列的「習題」的答案方向：可以把 $[0,1]$ 拆成一個第一類集和一個測度 0 的集合（例如用測度 $1-\frac1k$ 的 Cantor 型集 $E_k$，$\bigcup E_k$ 是第一類、測度 1，補集測度 0 卻是第二類）。

---

## 6. 第六章回顧：期中考的重點

[▶ 1:00:54](https://youtu.be/DMIshEbE9Tw?t=3654)

【口頭】
- 這一章主要介紹 compact 和 sequentially compact。$\mathbb R^n$ 中間有一道橋（bounded and closed），所以兩者等價；metric space 中沒有實數完備性，橋不見了，怎麼「暗度陳倉」？Lebesgue 很聰明：先用同樣大的「魚丸」（$\varepsilon$-ball）去蓋，蓋滿以後每個魚丸都有一個人吃得下，就有有窮個人蓋住它。為什麼有 Lebesgue number？因為 sequentially compact。這是目前講到比較深的定理。 [▶ 1:02:02](https://youtu.be/DMIshEbE9Tw?t=3722)
- 「微 compact，近代數學其當機矣」——這次考試的重心就是 compact。至少要把 $\mathbb R^n$ 中 compact ⇔ bounded + closed ⇔ sequentially compact 搞清楚。成績有困難的同學不要再考三四十分，compact「一考就是至少二十分以上」。 [▶ 1:03:35](https://youtu.be/DMIshEbE9Tw?t=3815)

---

## 7. 第七章：metric space 上的連續函數

[▶ 1:04:36](https://youtu.be/DMIshEbE9Tw?t=3876)

【講義補充】第四章談 $\mathbb R$ 上連續函數有三個主要定理：中間值、最大最小值、均勻連續（打通督脈的鑰匙）。這一章把它們推廣到 metric space。

**定義 7.1.1** [▶ 1:05:08](https://youtu.be/DMIshEbE9Tw?t=3908)：$(X,d)$、$(Y,\rho)$ 為 metric space，$f:X\to Y$。稱 $f$ 在 $x\in X$ 連續，若 $\forall\varepsilon>0\ \exists\delta>0$，
$$
\rho(f(x'),f(x))<\varepsilon\qquad\text{當 }d(x',x)<\delta ,
$$
即 $x'\in B_\delta(x)$ ⇒ $f(x')\in B_\varepsilon(f(x))$。【口頭】和 $\mathbb R^n$ 一樣，只是換成 metric 的符號。 [▶ 1:07:24](https://youtu.be/DMIshEbE9Tw?t=4044)

**定理 7.1.1** [▶ 1:08:42](https://youtu.be/DMIshEbE9Tw?t=4122)：$f:X\to Y$，下列三者等價：

- (a) $f$ 在 $X$ 上連續；
- (b) $\forall V$ open in $Y$，$f^{-1}(V)$ open in $X$；
- (c) $\forall F$ closed in $Y$，$f^{-1}(F)$ closed in $X$。

【口頭】[▶ 1:10:55](https://youtu.be/DMIshEbE9Tw?t=4255) 這是很重要的定理：把連續從「距離」的觀點換成純粹 topology 的觀點——這邊是 open，拉回去也要是 open。topological space 不談距離，只有 open set（鄰域）的概念；topological space 之間的函數怎麼定義連續？就用條件 (b)。

**證明 (a) ⇒ (b)** [▶ 1:12:25](https://youtu.be/DMIshEbE9Tw?t=4345)：

1. $V$ open in $Y$，$x\in f^{-1}(V)$ ⇒ $f(x)\in V$。
2. $V$ open ⇒ $\exists\varepsilon>0$，$B_\varepsilon(f(x))\subset V$。 [▶ 1:15:18](https://youtu.be/DMIshEbE9Tw?t=4518)
3. $f$ 在 $x$ 連續，對此 $\varepsilon$ 存在 $\delta$，$x'\in B_\delta(x)$ ⇒ $f(x')\in B_\varepsilon(f(x))$。 [▶ 1:17:38](https://youtu.be/DMIshEbE9Tw?t=4658)
4. 即 $f(B_\delta(x))\subset B_\varepsilon(f(x))\subset V$ ⇒ $B_\delta(x)\subset f^{-1}(V)$。故 $f^{-1}(V)$ open。 [▶ 1:18:51](https://youtu.be/DMIshEbE9Tw?t=4731)

**證明 (b) ⇒ (a)** [▶ 1:19:21](https://youtu.be/DMIshEbE9Tw?t=4761)：

1. 給定 $x\in X$、$\varepsilon>0$。$B_\varepsilon(f(x))$ open ⇒ $f^{-1}(B_\varepsilon(f(x)))$ open，且含 $x$。 [▶ 1:25:22](https://youtu.be/DMIshEbE9Tw?t=5122)
2. ⇒ $\exists\delta>0$，$B_\delta(x)\subset f^{-1}(B_\varepsilon(f(x)))$ ⇒ $f(B_\delta(x))\subset B_\varepsilon(f(x))$。
3. 即 $x'\in B_\delta(x)$ ⇒ $f(x')\in B_\varepsilon(f(x))$，$f$ 在 $x$ 連續。 $\square$ [▶ 1:27:06](https://youtu.be/DMIshEbE9Tw?t=5226)

【口頭】[▶ 1:27:38](https://youtu.be/DMIshEbE9Tw?t=5258) 畫圖：$x$ 經 $f$ 到 $f(x)$，以 $f(x)$ 為心畫 $\varepsilon$ ball，先用 $f^{-1}$ 拉回去是 open，就能畫一個 $\delta$ 鄰域在裡面；再用 $f$ 印過來，當然在 $\varepsilon$ ball 裡。

> ⚠️ 逐字稿缺字：[▶ 1:24:17](https://youtu.be/DMIshEbE9Tw?t=5057) 老師說「有一點缺氧」，(b) ⇒ (a) 一開始寫亂了，重來一次。

**(b) ⇔ (c)** [▶ 1:30:07](https://youtu.be/DMIshEbE9Tw?t=5407)：$F$ closed ⇔ $F^c$ open，而 $f^{-1}(F^c)=[f^{-1}(F)]^c$。取補集即可。

【講義補充】Remark：若 $f$ 不是 onto，$f^{-1}(V)$ open 中的 $V$ 指 $f(X)$ 的相對開集（relative open set）$V\cap f(X)$。**拓樸空間**：$\mathcal J\subset\mathcal P(X)$ 滿足 (i) $\emptyset,X\in\mathcal J$；(ii) 任意聯集仍在 $\mathcal J$；(iii) 有窮交集仍在 $\mathcal J$。$\mathcal J$ 中的元素稱為開集；$f$ 連續定義為 $f^{-1}(V)\in\mathcal J$，$\forall V\in\mathcal S$。

---

## 8. 一頁速查表

- **振幅** $\omega_\delta(x)=\sup_{I_\delta(x)}|f(x_1)-f(x_2)|$，**jump** $j(x)=\lim_{\delta\to0}\omega_\delta(x)$；不連續 ⇔ $j>0$。$F_n=\{j\ge\frac1n\}$ closed（$\omega_\rho(z)\le\omega_\delta(x)$）。
- **不存在有理點連續、無理點不連續的 $f$**：否則無理點 $=\bigcup F_n$（可數閉集），與 Baire 矛盾。
- **first category** = 可數個 nowhere dense 的聯集（poor）；**second category** = 其他（rich）。Baire：complete ⇒ second category。
- **測度**：$m^*(E)=\inf m(V)$（開集從外蓋）、$m_*(E)=\sup m(K)$（compact 從內撐），相等即 Lebesgue 可測。
- **比較**：countable ⇒ 測度 0、first category；Cantor set uncountable 但測度 0、first category；正測度 Cantor 型集（挖 $\frac\varepsilon3,\frac\varepsilon{3^2},\dots$，剩 $1-\varepsilon$）測度 $>0$ 但 first category。
- **定理 7.1.1**：連續 ⇔ 開集的原像是開集 ⇔ 閉集的原像是閉集。關鍵：$B_\delta(x)\subset f^{-1}(B_\varepsilon(f(x)))$。

---

## 9. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 連續函數保 compact、保 connected | 第 24 集起 連續函數諸性質 |
| 最大最小值、均勻連續推廣到 metric space | 第 24–26 集 |
| Lebesgue 測度、可測 | 第 43 集起 Riemann／Darboux 積分（Lebesgue 準則） |

---

## 附：本集一句話總結

> **集合的大小有三把尺——可數與否、測度、拓樸的第一／第二類——彼此不互相蘊含（Cantor set 不可數卻測度 0 又「沒料」）；Baire 定理說明沒有函數能「有理點連續、無理點不連續」；第七章開場：連續＝開集拉回仍是開集。**

---

## ⚠️ 待確認清單

1. [▶ 17:14](https://youtu.be/DMIshEbE9Tw?t=1034)–[▶ 18:58](https://youtu.be/DMIshEbE9Tw?t=1138) 「$F_n$ closed」中間一段逐字稿亂碼，依講義補。
2. 上課日期：逐字稿和講義都沒寫。

---

*筆記依據陳金次教授「高等微積分」單元 23 錄影逐字稿（whisper large-v3-turbo，1:32:30）與講義 `19_講義_Metric Space(1).pdf`、`24_講義_連續函數諸性質(1).pdf` 整理。*
