---
course: 高等微積分（臺大數學系，101 學年度）
episode: 15
lecture: 單元 15
date: 待補
video: https://youtu.be/HpjzstFYMHc
notes: 講義 `10_講義_極限的 ε－δ 語言(1).pdf` §4.4.4（單調函數的不連續點）；`15_講義_Rn 的 Topology(1).pdf`（第五章）§5.2 Topology、§5.3 open set、closed set、interior、limit point、定理 5.3.7 pp. 1–4
---

# 第 15 集 · 單元 15：$\mathbb R^n$ 的 Topology——開集與閉集 [▶ 影片](https://youtu.be/HpjzstFYMHc)

← 上一集：[14](14-riemann-integrability-of-continuous-functions.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[16](16-perfect-set.md) →

> **課程**：高等微積分（Advanced Calculus），臺大數學系，NTU OCW 101 學年度 — 第 15 集
> **講者**：陳金次教授
> **來源**：YouTube 錄影逐字稿（1:37:10，whisper large-v3-turbo）＋ 講義第四章 §4.4.4、第五章 pp. 1–4
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【講義補充】` 講義有、課堂沒講
> - `⚠️ 逐字稿缺字` 字幕聽錯；寫出原字幕和修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：「遞增」聽成「地增」，「topology」聽成「頭部落筋／TOPLOE／Toppoli」，「鄰近關係」聽成「鄉林／靈異／淋綠／相應關係」，「鄰域」聽成「領域」，「剛性」聽成「鋼性」，「空集合」聽成「空氣核／沒空氣核」，「complement」聽成「Company／Compliment／Combinment」，「intersection」聽成「intercession／indecision」，「Cantor set」聽成「kento set」，「interior」聽成「A0」（即 $A^\circ$），「derived set」聽成「derive set」。以下一律用正確的字。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 單調函數的不連續點頂多可數](#1-單調函數的不連續點頂多可數)
- [2. 什麼是 Topology](#2-什麼是-topology)
- [3. Open ball、open set、closed set](#3-open-ballopen-setclosed-set)
- [4. 定理 5.3.4：開集的聯集與交集](#4-定理-534開集的聯集與交集)
- [5. 補充：延拓與均勻連續](#5-補充延拓與均勻連續)
- [6. 閉集版本、反例、Cantor set 是閉集](#6-閉集版本反例cantor-set-是閉集)
- [7. Interior point](#7-interior-point)
- [8. Limit point、derived set、closure](#8-limit-pointderived-setclosure)
- [9. 定理 5.3.7：$A$ closed ⇔ $A\supset A'$](#9-定理-537a-closed--asupset-a)
- [10. 一頁速查表](#10-一頁速查表)
- [11. 與後續集數的連結](#11-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 講義 |
|---|---|---|
| 單調函數的不連續點 | [▶ 00:00](https://youtu.be/HpjzstFYMHc?t=0) | §4.4.4 |
| Topology 是什麼 | [▶ 13:04](https://youtu.be/HpjzstFYMHc?t=784) | §5.2 |
| open ball／open／closed | [▶ 24:47](https://youtu.be/HpjzstFYMHc?t=1487) | 定義 5.3.1–5.3.3 |
| 開集的聯集與交集 | [▶ 42:37](https://youtu.be/HpjzstFYMHc?t=2557) | 定理 5.3.4 |
| 延拓與均勻連續（插話） | [▶ 48:52](https://youtu.be/HpjzstFYMHc?t=2932) | — |
| 閉集版、Cantor set | [▶ 53:38](https://youtu.be/HpjzstFYMHc?t=3218) | 定理 5.3.4'、Remark |
| interior | [▶ 1:05:49](https://youtu.be/HpjzstFYMHc?t=3949) | 定義 5.3.4、定理 5.3.3 |
| limit point | [▶ 1:13:12](https://youtu.be/HpjzstFYMHc?t=4392) | 定義 5.3.5–5.3.8 |
| closed ⇔ $A\supset A'$ | [▶ 1:25:41](https://youtu.be/HpjzstFYMHc?t=5141) | 定理 5.3.7 |

---

## 1. 單調函數的不連續點頂多可數

[▶ 00:00](https://youtu.be/HpjzstFYMHc?t=0)

【口頭】遞增函數不連續的點應該不會太多：它不連續就一定有 jump，這些 jump 頂多 countable。

**定理**（講義 §4.4.4，講義編號也寫作定理 4.13）：設 $f$ 在 $(a,b)$ 上單調，則 $f$ 在 $(a,b)$ 上的不連續點頂多可數。

**證法一（塞有理數）** [▶ 02:10](https://youtu.be/HpjzstFYMHc?t=130)：

1. 不妨設 $f$ 遞增。$x$ 為不連續點，則左右極限 $f(x^-)=\lim_{y\to x^-}f(y)$、$f(x^+)=\lim_{y\to x^+}f(y)$ 都存在（單調），且 $f(x^-)<f(x^+)$（不連續，左右極限不相等）。
2. 在 $(f(x^-),f(x^+))$ 中任取一有理數 $r(x)$。 [▶ 03:54](https://youtu.be/HpjzstFYMHc?t=234)
3. 令 $S=\{x\in(a,b):f\text{ 在 }x\text{ 不連續}\}$。$f$ 遞增 ⇒ $x\ne y$ 時兩個 jump 區間不重疊 ⇒ $r(x)\ne r(y)$。所以 $x\mapsto r(x)$ 是 $S\to\mathbb Q$ 的 1-1 映射，$S$ 頂多可數。 $\square$ [▶ 05:18](https://youtu.be/HpjzstFYMHc?t=318)

**證法二（jump 總和有界）** [▶ 06:19](https://youtu.be/HpjzstFYMHc?t=379)：

1. 令 jump $J(x)=f(x^+)-f(x^-)>0$，$x\in S$（課堂以 $[a,b]$ 為例）。
2. 任取 $S$ 中有窮個點 $A$，$\sum_{x\in A}J(x)\le f(b)-f(a)$：這些 jump 疊起來不會超過總高度。 [▶ 07:54](https://youtu.be/HpjzstFYMHc?t=474)
3. 令 $A_n=\{x\in S:J(x)>\frac1n\}$，則 $A_n$ 頂多有窮多點（最多 $n(f(b)-f(a))$ 個）。 [▶ 10:42](https://youtu.be/HpjzstFYMHc?t=642)
4. $S=\bigcup_nA_n$，可數個有窮集的聯集，所以 $S$ 頂多可數。 $\square$ [▶ 11:17](https://youtu.be/HpjzstFYMHc?t=677)

【口頭】[▶ 10:10](https://youtu.be/HpjzstFYMHc?t=610) 習題（老師說「CT1 還是 CT2 裡面有這個問題」）：一個正數集合，任取可數個相加都收斂，則這個集合頂多可數——證法二就是這個想法。

> ⚠️ 待確認：老師說的是哪份習題的第幾題，逐字稿聽不清。

---

## 2. 什麼是 Topology

[▶ 13:04](https://youtu.be/HpjzstFYMHc?t=784)

【口頭】老師拿袋子揉來揉去：怎麼弄都還是這個袋子，鄰近的點沒有跑掉——這就是 topology。

- **原住民圍圈跳舞**：隊形一下向內一下向外變來變去，但「我的隔壁」都沒改變。 [▶ 13:34](https://youtu.be/HpjzstFYMHc?t=814)
- topology 放棄剛性：平面幾何裡正方形、長方形、三角形各不相同；topology 的眼光下，圓、方形、三角形是一樣的。 [▶ 14:07](https://youtu.be/HpjzstFYMHc?t=847)
- 海綿球壓來壓去、背包怎麼背怎麼放，鄰近關係都不變。但**剪開**（像拉鍊、撕紙）就破壞了鄰近關係，topology 就不同。 [▶ 17:14](https://youtu.be/HpjzstFYMHc?t=1034)
- 球和 torus（輪胎）：不剪開，沒辦法把球捏成輪胎，topology 不同。 [▶ 20:43](https://youtu.be/HpjzstFYMHc?t=1243)

**簡而言之**：topology 研究鄰近關係不變下的幾何特性。 [▶ 21:53](https://youtu.be/HpjzstFYMHc?t=1313)

**例：Euler 特徵數** [▶ 22:33](https://youtu.be/HpjzstFYMHc?t=1353)：立方體 $A$ 有 6 個面、12 個邊、8 個頂點，
$$
\chi(A)=\text{頂點}-\text{邊}+\text{面}=8-12+6=2 .
$$
球面和立方體 topology 一樣，$\chi=2$；torus 不一樣，$\chi=0$。

> ⚠️ 逐字稿缺字：[▶ 23:07](https://youtu.be/HpjzstFYMHc?t=1387) 邊數沒聽到，依講義和立方體實際邊數補 12。

【講義補充】Topology 中文譯作拓樸學（音譯），日文譯作位相學（意譯，很傳神）。馬克杯和輪胎無異，$\chi=0$。動物身上的毛髮場可看成球面的向量場，漩就是向量迷失之處；球面上的連續向量場至少有兩個漩，輪胎上的向量場可以無漩。

---

## 3. Open ball、open set、closed set

[▶ 24:47](https://youtu.be/HpjzstFYMHc?t=1487)

【口頭】談鄰近關係要先有「附近」。$\mathbb R^n$ 有 Euclidean distance，很容易定義 neighborhood。

**定義 5.3.1** [▶ 25:53](https://youtu.be/HpjzstFYMHc?t=1553)：$\mathbf x=(x_1,\dots,x_n)$，$\mathbf y=(y_1,\dots,y_n)$，$|\mathbf y-\mathbf x|=\left(\sum_{i=1}^n|y_i-x_i|^2\right)^{1/2}$。$r>0$，
$$
B_r(\mathbf x)=\{\mathbf y\in\mathbb R^n:|\mathbf y-\mathbf x|<r\}
$$
稱為以 $\mathbf x$ 為心、半徑 $r$ 的**開球**（open ball）；$C_r(\mathbf x)=\{\mathbf y:|\mathbf y-\mathbf x|\le r\}$ 稱為**閉球**（closed ball）。

**定義 5.3.2** [▶ 27:43](https://youtu.be/HpjzstFYMHc?t=1663)：$V\subset\mathbb R^n$ 稱為**開集**（open set），若 $\forall\mathbf x\in V$，$\exists r>0$ 使 $B_r(\mathbf x)\subset V$。

**定義 5.3.3** [▶ 28:51](https://youtu.be/HpjzstFYMHc?t=1731)：$F\subset\mathbb R^n$ 為**閉集**（closed set），若 $F^c$ 為開集。

**例** [▶ 29:53](https://youtu.be/HpjzstFYMHc?t=1793)：

1. $[0,1]$ 是 closed（補集 $(-\infty,0)\cup(1,\infty)$ 是 open）。
2. $A=\{\frac1n:n=1,2,\dots\}$ **既不 open 也不 closed** [▶ 31:28](https://youtu.be/HpjzstFYMHc?t=1888)：
   - 不 open：在 $\frac12$ 隨便畫一個小區間，就有不在 $A$ 裡的點。
   - 不 closed：$A^c=(-\infty,0]\cup(1,\infty)\cup\bigcup_{n=1}^\infty\left(\frac1{n+1},\frac1n\right)$。$0\in A^c$，但 $B_r(0)=(-r,r)$ 中一定有 $\frac1n$ 跑進來，不存在 $r$ 使 $B_r(0)\subset A^c$，所以 $A^c$ 不 open。 [▶ 34:16](https://youtu.be/HpjzstFYMHc?t=2056)
3. **$\emptyset$ 是 open** [▶ 35:56](https://youtu.be/HpjzstFYMHc?t=2156)：「$\mathbf x\in\emptyset$ ⇒ $\exists r$，$B_r(\mathbf x)\subset\emptyset$」——假設恆假，怎麼講都對。$\emptyset^c=\mathbb R^n$，所以 $\emptyset$ 也是 closed。
4. **$\mathbb R^n$ 是 open**（任一點總可以畫一個 ball 在 $\mathbb R^n$ 裡）；$(\mathbb R^n)^c=\emptyset$ 是 open，所以 $\mathbb R^n$ 也是 closed。 [▶ 38:21](https://youtu.be/HpjzstFYMHc?t=2301)
   - 【口頭】$\mathbb R^n$ 中又 open 又 closed 的集合只有 $\emptyset$ 和 $\mathbb R^n$，沒有別的選擇——這個之後的習題會有。 [▶ 39:52](https://youtu.be/HpjzstFYMHc?t=2392)
5. **挖掉正 $x$ 軸的開圓盤** [▶ 40:22](https://youtu.be/HpjzstFYMHc?t=2422)：$B=\{(x,y):x^2+y^2<1\}$，$A=\{(x,0):x\ge0\}$，則 $B-A$ 是 open：任一點都可以畫一個 ball 在裡面。注意 $A$ 包含圓心（$x\ge0$ 有等號）；如果圓心留著，在圓心就畫不出 ball，就不 open。 [▶ 41:36](https://youtu.be/HpjzstFYMHc?t=2496)

---

## 4. 定理 5.3.4：開集的聯集與交集

[▶ 42:37](https://youtu.be/HpjzstFYMHc?t=2557)

**定理 5.3.4**：
- (a) 任意開集的聯集恆為開集。
- (b) **有窮個**開集的交集恆為開集。（【口頭】這裡要注意，是 finite。）

**證明**：

**(a)** [▶ 43:43](https://youtu.be/HpjzstFYMHc?t=2623) 設 $\{V_\lambda\}_{\lambda\in\Lambda}$ 為一族開集，$\mathbf x\in\bigcup_\lambda V_\lambda$ ⇒ $\mathbf x\in V_\lambda$ for some $\lambda$。$V_\lambda$ open ⇒ $\exists r>0$，$B_r(\mathbf x)\subset V_\lambda\subset\bigcup_\lambda V_\lambda$。所以聯集是 open。

**(b)** [▶ 46:11](https://youtu.be/HpjzstFYMHc?t=2771) 設 $V_1,\dots,V_n$ open，$\mathbf x\in\bigcap_{k=1}^nV_k$ ⇒ $\mathbf x\in V_k$，$\forall k$ ⇒ $\exists r_k>0$，$B_{r_k}(\mathbf x)\subset V_k$。取 $r=\min\{r_1,\dots,r_n\}$，則 $B_r(\mathbf x)\subset B_{r_k}(\mathbf x)\subset V_k$，$\forall k$，所以 $B_r(\mathbf x)\subset\bigcap V_k$。 $\square$

> 以下**不是逐字稿內容**：有窮的關鍵在 $r=\min\{r_k\}>0$；無窮個時 $\inf r_k$ 可能是 0（見 §6 反例 (i)）。

---

## 5. 補充：延拓與均勻連續

[▶ 48:52](https://youtu.be/HpjzstFYMHc?t=2932)

【口頭】很多同學對上次「$x\log x$ 在 $(0,1]$ 上均勻連續」搞不清楚，讓老師「百思不解」。

1. 類比：$f(x)=\frac{\sin x}x$ 在 0 沒定義；$\lim_{x\to0}\frac{\sin x}x=1$，就定義 $f(0)=1$，新函數在 0 連續。 [▶ 48:52](https://youtu.be/HpjzstFYMHc?t=2932)
2. $f(x)=x\log x$，$\lim_{x\to0^+}x\log x=0$，$f(1)=0$。定義 [▶ 50:24](https://youtu.be/HpjzstFYMHc?t=3024)
$$
g(x)=\begin{cases}f(x), & 0<x\le1\\ 0, & x=0\end{cases}
$$
   $g$ 在 $[0,1]$ 連續 ⇒ 均勻連續。
3. $g$ 均勻連續 ⇒ $f$ 均勻連續：任兩點 $|x-y|<\delta$ ⇒ $|g(x)-g(y)|<\varepsilon$；$x,y\in(0,1]$ 時 $g(x)-g(y)=f(x)-f(y)$。 [▶ 51:33](https://youtu.be/HpjzstFYMHc?t=3093)

【口頭】[▶ 52:36](https://youtu.be/HpjzstFYMHc?t=3156) 好比我們班上，新加進兩個人以後大家都變 uniform，那原來在班上的人當然也是 uniform。

---

## 6. 閉集版本、反例、Cantor set 是閉集

[▶ 53:38](https://youtu.be/HpjzstFYMHc?t=3218)

> ⚠️ 逐字稿缺字：[▶ 53:38](https://youtu.be/HpjzstFYMHc?t=3218)–[▶ 1:00:57](https://youtu.be/HpjzstFYMHc?t=3657) 這段逐字稿大量缺字（含一段亂碼），以下依講義補。

**定理 5.3.4'**（對定理 5.3.4 取補集，De Morgan）：
- (a) 任意閉集的交集恆為閉集。
- (b) **有窮個**閉集的聯集恆為閉集。（【口頭】這裡一樣要 finite。） [▶ 55:06](https://youtu.be/HpjzstFYMHc?t=3306)

**Remark（反例）**：
- (i) 無窮個開集的交集未必為開集：$I_n=\left(-\frac1n,\frac1n\right)$，$\bigcap_{n=1}^\infty I_n=\{0\}$ 非開集。 [▶ 56:35](https://youtu.be/HpjzstFYMHc?t=3395)
- (ii) 無窮個閉集的聯集未必為閉集：$J_n=\left[\frac1n,1-\frac1n\right]$，$\bigcup J_n=(0,1)$ 為開集。 [▶ 58:23](https://youtu.be/HpjzstFYMHc?t=3503)

**單點集是 closed** [▶ 59:26](https://youtu.be/HpjzstFYMHc?t=3566)：$\mathbb R^n-\{\mathbf x_0\}$ 是 open，所以 $\{\mathbf x_0\}$ 是 closed。

> 以下**不是逐字稿內容**：由此和定理 5.3.4'(b)，有窮點集都是 closed。

**Cantor set 是 closed** [▶ 1:00:57](https://youtu.be/HpjzstFYMHc?t=3657)：

- 第一次從 $[0,1]$ 挖掉 $I_1=\left(\frac13,\frac23\right)$，第二次挖掉 $I_2=\left(\frac19,\frac29\right)\cup\left(\frac79,\frac89\right)$，……每次挖掉的都是 open set。 [▶ 1:02:11](https://youtu.be/HpjzstFYMHc?t=3731)
- Cantor set $E$ 的補集
$$
E^c=(-\infty,0)\cup\bigcup_{n=1}^\infty I_n\cup(1,\infty)
$$
  是開集的聯集，所以 open，故 $E$ 為 closed。 [▶ 1:04:03](https://youtu.be/HpjzstFYMHc?t=3843)

---

## 7. Interior point

[▶ 1:05:49](https://youtu.be/HpjzstFYMHc?t=3949)

**定義 5.3.4**：$A\subset\mathbb R^n$。
- (a) $\mathbf x\in A$ 稱為 $A$ 的**內點**（interior point），若 $\exists r>0$ 使 $B_r(\mathbf x)\subset A$。【口頭】以 $\mathbf x$ 為心畫一個 ball，整個 ball 包含在 $A$ 裡面。
- (b) $A^\circ=\{\mathbf x:\mathbf x\text{ 為 }A\text{ 的內點}\}$ 稱為 $A$ 的**內集**（the interior of $A$）。 [▶ 1:07:00](https://youtu.be/HpjzstFYMHc?t=4020)

【講義補充】例：$A=[0,1]$，$A^\circ=(0,1)$；$A=[0,1]$ 中的有理點集，$A^\circ=\emptyset$；$A$ = Cantor set，$A^\circ=\emptyset$。

**定理 5.3.3**：$A\subset\mathbb R^n$，$A^\circ$ 恆為開集。 [▶ 1:08:00](https://youtu.be/HpjzstFYMHc?t=4080)

**證明** [▶ 1:08:30](https://youtu.be/HpjzstFYMHc?t=4110)：

1. $\mathbf x\in A^\circ$ ⇒ $\mathbf x$ 為內點 ⇒ $\exists r>0$，$B_r(\mathbf x)\subset A$（黃球）。
2. $\forall\mathbf y\in B_r(\mathbf x)$，取 $\delta=\frac12(r-|\mathbf y-\mathbf x|)$，則 $B_\delta(\mathbf y)\subset B_r(\mathbf x)\subset A$（紅球在黃球裡、黃球在 $A$ 裡）。 [▶ 1:10:22](https://youtu.be/HpjzstFYMHc?t=4222)
3. 所以 $\mathbf y$ 為 $A$ 的內點，$\forall\mathbf y\in B_r(\mathbf x)$ ⇒ $B_r(\mathbf x)\subset A^\circ$。故 $A^\circ$ 為 open。 $\square$

> 以下**不是逐字稿內容**：$\delta$ 的值依講義補（課堂只畫圖）。$B_\delta(\mathbf y)\subset B_r(\mathbf x)$ 是因 $|\mathbf z-\mathbf x|\le|\mathbf z-\mathbf y|+|\mathbf y-\mathbf x|<\delta+|\mathbf y-\mathbf x|<r$。

---

## 8. Limit point、derived set、closure

[▶ 1:13:12](https://youtu.be/HpjzstFYMHc?t=4392)

**定義 5.3.5**：$A\subset\mathbb R^n$，$\mathbf x\in\mathbb R^n$ 稱為 $A$ 的 **limit point**，若
$$
B_r(\mathbf x)\cap A-\{\mathbf x\}\ne\emptyset\qquad\forall r>0 .
$$
不同書有不同名稱：accumulation point、cluster point；中文也可以譯作凝聚點（講義：匯聚點）。【口頭】limit point 和極限的 limit 有關，但不完全一樣。 [▶ 1:13:42](https://youtu.be/HpjzstFYMHc?t=4422)

**Remark (i)：limit point ⇔ 有相異點列收斂到它** [▶ 1:15:50](https://youtu.be/HpjzstFYMHc?t=4550)：

【口頭】隨便畫一個半徑，裡面一定有 $A$ 的點；半徑一直縮小，就有無窮多點進來，得到一個不同於 $\mathbf x$ 的數列。

1. $r_1=1$：取 $\mathbf x_1\in B_{r_1}(\mathbf x)\cap A$，$\mathbf x_1\ne\mathbf x$。 [▶ 1:19:48](https://youtu.be/HpjzstFYMHc?t=4788)
2. $r_2=\frac12|\mathbf x-\mathbf x_1|$：取 $\mathbf x_2\in B_{r_2}(\mathbf x)\cap A-\{\mathbf x\}$，則 $\mathbf x_2\ne\mathbf x_1,\mathbf x$。（【口頭】其實取 $|\mathbf x-\mathbf x_1|$ 就可以了。） [▶ 1:20:21](https://youtu.be/HpjzstFYMHc?t=4821)
3. 依此類推，以致無窮，得相異點列 $\{\mathbf x_n\}\subset A$，$\mathbf x_n\to\mathbf x$。 [▶ 1:22:11](https://youtu.be/HpjzstFYMHc?t=4931) 「為什麼叫 limit point，就是由這裡來。」

整理：$\mathbf x$ 為 $A$ 的 limit point ⇔ $\exists\{\mathbf x_n\}\subset A$，$\mathbf x_i\ne\mathbf x_j$（$i\ne j$），$\lim\mathbf x_n=\mathbf x$。

【講義補充】Remark (ii)：limit point 是點集的概念，和數列的 limit 有別。例：$\{x_n\}=\{0,1,1,1,\dots\}$，$\lim x_n=1$，但點集 $A=\{0,1\}$ 只有兩點，1 不是 $A$ 的 limit point。

【講義補充】**定義 5.3.6**：$\mathbf x\in A$ 稱為**孤立點**（isolated point），若 $\exists r>0$ 使 $B_r(\mathbf x)\cap A=\{\mathbf x\}$。孤立點都不是 limit point。

**定義 5.3.7**：$A'=\{\mathbf x\in\mathbb R^n:\mathbf x\text{ 為 }A\text{ 的 limit point}\}$ 稱為 $A$ 的 **derived set**（講義：匯聚點集）。 [▶ 1:23:41](https://youtu.be/HpjzstFYMHc?t=5021)

**定義 5.3.8**：$\bar A=A\cup A'$ 稱為 $A$ 的**閉包**（closure）。 [▶ 1:24:41](https://youtu.be/HpjzstFYMHc?t=5081)

【口頭】[▶ 1:24:11](https://youtu.be/HpjzstFYMHc?t=5051) 對照：把內點找出來，內點集是 open；把 limit point 都找出來，它應該是 closed（定理 5.3.8，下集）。

---

## 9. 定理 5.3.7：$A$ closed ⇔ $A\supset A'$

[▶ 1:25:41](https://youtu.be/HpjzstFYMHc?t=5141)

> ⚠️ 逐字稿缺字：老師先想直接證「$A'$ closed」，說「這慢一點」，改證定理 5.3.7。 [▶ 1:26:17](https://youtu.be/HpjzstFYMHc?t=5177)

**定理 5.3.7**：$A\subset\mathbb R^n$ 為 closed ⇔ $A\supset A'$（每個 limit point 都在 $A$ 裡）。

**證明**：

**(⇒)**（反證法） [▶ 1:29:28](https://youtu.be/HpjzstFYMHc?t=5368) 設 $\mathbf x\in A'$，要證 $\mathbf x\in A$。若 $\mathbf x\notin A$，則 $\mathbf x\in A^c$。$A$ closed ⇒ $A^c$ open ⇒ $\exists r$，$B_r(\mathbf x)\subset A^c$ ⇒ $B_r(\mathbf x)\cap A=\emptyset$，$\mathbf x$ 不可能是 $A$ 的 limit point，矛盾。 [▶ 1:32:23](https://youtu.be/HpjzstFYMHc?t=5543)

【口頭】畫圖：$\mathbf x$ 在 $A^c$ 裡，$A^c$ open，可以畫一個 open ball 在 $A^c$ 裡，這個 ball 跟 $A$ 沒有交集。

**(⇐)** [▶ 1:34:46](https://youtu.be/HpjzstFYMHc?t=5686) 要證 $A^c$ open。$\mathbf x\in A^c$；$A\supset A'$ ⇒ $\mathbf x\notin A'$，$\mathbf x$ 不是 limit point ⇒ $\exists r$，$B_r(\mathbf x)\cap A-\{\mathbf x\}=\emptyset$。又 $\mathbf x\notin A$，所以 $B_r(\mathbf x)\cap A=\emptyset$，即 $B_r(\mathbf x)\subset A^c$。故 $A^c$ open。 $\square$ [▶ 1:35:57](https://youtu.be/HpjzstFYMHc?t=5757)

---

## 10. 一頁速查表

- **單調函數**：不連續點頂多可數。關鍵：jump 區間 $(f(x^-),f(x^+))$ 互不重疊，各塞一個有理數（1-1 到 $\mathbb Q$）；或 $A_n=\{J>\frac1n\}$ 有窮。
- **Topology**：鄰近關係不變下的性質。$\chi$（頂點－邊＋面）：立方體＝球＝2，torus＝0。
- **open**：$\forall\mathbf x\in V\ \exists r$，$B_r(\mathbf x)\subset V$。**closed**：補集 open。$\emptyset$、$\mathbb R^n$ 又開又閉。$\{\frac1n\}$ 不開不閉。
- **定理 5.3.4**：任意聯集 open、有窮交集 open（$r=\min r_k$）。閉集：任意交集 closed、有窮聯集 closed。反例 $\bigcap(-\frac1n,\frac1n)=\{0\}$、$\bigcup[\frac1n,1-\frac1n]=(0,1)$。
- **Cantor set closed**：補集是挖掉的開區間的聯集。
- **$A^\circ$ open**：$\mathbf y\in B_r(\mathbf x)$，$\delta=\frac12(r-|\mathbf y-\mathbf x|)$，$B_\delta(\mathbf y)\subset B_r(\mathbf x)\subset A$。
- **limit point**：$B_r(\mathbf x)\cap A-\{\mathbf x\}\ne\emptyset$ $\forall r$ ⇔ 有相異點列收斂到 $\mathbf x$。$A'$ derived set，$\bar A=A\cup A'$。
- **定理 5.3.7**：closed ⇔ $A\supset A'$。(⇒) $\mathbf x\in A^c$ 有 ball 在 $A^c$ 裡、碰不到 $A$；(⇐) 非 limit point 且不在 $A$ ⇒ 有 ball 和 $A$ 不交。

---

## 11. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| $A'$ closed、$\bar A$ closed、perfect set | 第 16 集 Perfect Set |
| compact、Heine–Borel 在 $\mathbb R^n$ | 第 17 集 Compact Set |
| limit point ⇔ 點列 | 第 18 集 Sequentially Compact |
| open／closed 推到一般空間 | 第 19 集 Metric Space |
| 又開又閉只有 $\emptyset$、$\mathbb R^n$ | 第 21 集 Connected Sets |

---

## 附：本集一句話總結

> **Topology 只談鄰近關係；$\mathbb R^n$ 用開球定義開集，補集 open 就是閉集——任意聯集、有窮交集保持 open；閉集就是把自己所有 limit point 都包住的集合。**

---

## ⚠️ 待確認清單

1. [▶ 10:10](https://youtu.be/HpjzstFYMHc?t=610) 「任取可數個相加都收斂 ⇒ 集合頂多可數」是哪份習題的哪一題，聽不清。
2. [▶ 53:38](https://youtu.be/HpjzstFYMHc?t=3218)–[▶ 1:00:57](https://youtu.be/HpjzstFYMHc?t=3657) 閉集版定理與反例那段逐字稿大量缺字（含亂碼），內容依講義補。
3. 上課日期：逐字稿和講義都沒寫。

---

*筆記依據陳金次教授「高等微積分」單元 15 錄影逐字稿（whisper large-v3-turbo，1:37:10）與講義第四章 §4.4.4、`15_講義_Rn 的 Topology(1).pdf` 整理。*
