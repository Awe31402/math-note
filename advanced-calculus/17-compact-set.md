---
course: 高等微積分（臺大數學系，101 學年度）
episode: 17
lecture: 單元 17
date: 待補
video: https://youtu.be/BvCrc41jF3I
notes: 講義 `15_講義_Rn 的 Topology(1).pdf`（第五章）§5.4 Rn 中的 compact sets：定義 4.1、4.2、定理 5.4.1–5.4.3、Remark pp. 7–10；習題五第 10 題（`15_講義_Rn 的 Topology(2).pdf`）
---

# 第 17 集 · 單元 17：Compact Set [▶ 影片](https://youtu.be/BvCrc41jF3I)

← 上一集：[16](16-perfect-set.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[18](18-sequentially-compact-set.md) →

> **課程**：高等微積分（Advanced Calculus），臺大數學系，NTU OCW 101 學年度 — 第 17 集
> **講者**：陳金次教授
> **來源**：YouTube 錄影逐字稿（1:39:30，whisper large-v3-turbo）＋ 講義 `15_講義_Rn 的 Topology(1).pdf` pp. 7–10、習題五
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【Q&A】` 學生提問與回答
> - `【講義補充】` 講義有、課堂沒講
> - `⚠️ 逐字稿缺字` 字幕聽錯；寫出原字幕和修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：「countable」聽成「contour／counterpart」，「disjoint」聽成「disjoin」，「空集合」聽成「空氣合／空幾何」，「sup／inf」聽成「數／硬幅」，「compact」聽成「Compat／堪配／看貝」，「open covering」聽成「open carving／Open-Cublin」，「finite subcovering」聽成「finite subcurrent／finance subcarbon」，「Heine–Borel」聽成「Heinberg／漢伯洛／韓伯勒」，「方塊套」聽成「空外道／換快道／分快到」，「Bolzano–Weierstrass」聽成「莫薩諾」，「實數的完備性」聽成「十字萬倍性／磁柱軟背心」，「metric space」聽成「matric space／matrix space」，「Cantor set」聽成「Kandoset／canto set」。以下一律用正確的字。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. $\mathbb R$ 中的開集＝可數個互斥開區間的聯集](#1-mathbb-r-中的開集可數個互斥開區間的聯集)
- [2. $\mathbb R$ 中又開又閉的集合](#2-mathbb-r-中又開又閉的集合)
- [3. Compact 的定義](#3-compact-的定義)
- [4. 方塊套定理、$\mathbb R^n$ 的 B–W 定理](#4-方塊套定理mathbb-rn-的-bw-定理)
- [5. 定理 5.4.1：compact ⇒ bounded and closed](#5-定理-541compact--bounded-and-closed)
- [6. 定理 5.4.2：bounded and closed ⇒ compact](#6-定理-542bounded-and-closed--compact)
- [7. 例與 Remark：哪一半用到完備性](#7-例與-remark哪一半用到完備性)
- [8. 一頁速查表](#8-一頁速查表)
- [9. 與後續集數的連結](#9-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 講義 |
|---|---|---|
| $\mathbb R$ 中開集的結構 | [▶ 00:00](https://youtu.be/BvCrc41jF3I?t=0) | — |
| 又開又閉 ⇒ $\emptyset$ 或 $\mathbb R$ | [▶ 21:03](https://youtu.be/BvCrc41jF3I?t=1263) | 習題五 #10 |
| compact 定義 | [▶ 31:30](https://youtu.be/BvCrc41jF3I?t=1890) | 定義 4.1、4.2 |
| 方塊套、B–W | [▶ 39:16](https://youtu.be/BvCrc41jF3I?t=2356) | 定理 5.4.3 |
| compact ⇒ bounded, closed | [▶ 47:33](https://youtu.be/BvCrc41jF3I?t=2853) | 定理 5.4.1 |
| bounded, closed ⇒ compact | [▶ 1:02:08](https://youtu.be/BvCrc41jF3I?t=3728) | 定理 5.4.2 |
| 例、Remark | [▶ 1:27:30](https://youtu.be/BvCrc41jF3I?t=5250) | p. 8、p. 10 |

---

## 1. $\mathbb R$ 中的開集＝可數個互斥開區間的聯集

[▶ 00:00](https://youtu.be/BvCrc41jF3I?t=0)

> ⚠️ 逐字稿缺字：開頭約 1 分鐘缺字，定理敘述依後面的證明整理。

**定理**（【口頭】講義第五章沒有）：$A\subset\mathbb R$ 為 open，則 $A$ 為可數個互斥開區間的聯集：$A=\bigcup_nI_n$，$I_m\cap I_n=\emptyset$（$m\ne n$）。 [▶ 01:00](https://youtu.be/BvCrc41jF3I?t=60)

【口頭】這只有 $\mathbb R$ 才有這種性質。$\mathbb R^2$ 中的 open set 不能說是可數個互斥 open disk 的聯集：兩個相交的 open disk 聯集起來不是一個 disk。 [▶ 01:35](https://youtu.be/BvCrc41jF3I?t=95)

**證明**：

1. **兩個相交的開區間，聯集還是開區間** [▶ 02:06](https://youtu.be/BvCrc41jF3I?t=126)：$I_1,I_2$ 為開區間，$I_1\cap I_2\ne\emptyset$ ⇒ $I_1\cup I_2$ 為開區間。這只在 $\mathbb R$ 中成立；$\mathbb R^n$ 中兩個 open ball 的聯集不是 ball。
2. **包含 $x$ 的最大開區間** [▶ 05:31](https://youtu.be/BvCrc41jF3I?t=331)：$x\in A$，$A$ open ⇒ 存在開區間 $(\alpha,\beta)$，$x\in(\alpha,\beta)\subset A$。令
$$
a_x=\inf\{\alpha:x\in(\alpha,\beta)\subset A\},\qquad b_x=\sup\{\beta:x\in(\alpha,\beta)\subset A\},\qquad I_x=(a_x,b_x).
$$
   $I_x$ 就是包含 $x$、含於 $A$ 的**最大開區間**。（【口頭】sup 可以是無窮大，任意集合都可以取 sup。） [▶ 15:01](https://youtu.be/BvCrc41jF3I?t=901)
3. **$I_x=I_y$ 或 $I_x\cap I_y=\emptyset$** [▶ 09:09](https://youtu.be/BvCrc41jF3I?t=549)：若 $I_x\ne I_y$ 且 $I_x\cap I_y\ne\emptyset$，則 $I=I_x\cup I_y$ 是開區間（第 1 步），$I\subset A$，$x\in I$，而且 $I$ 比 $I_x$ 大（例如右端點 $b_y>b_x$），違背 $b_x$（$I_x$ 最大）的定義。 [▶ 12:06](https://youtu.be/BvCrc41jF3I?t=726)
4. 令 $S=\{I_x:x\in A\}$，其中的區間兩兩相等或互斥，$A=\bigcup_{I\in S}I$。 [▶ 15:33](https://youtu.be/BvCrc41jF3I?t=933)
5. **$S$ 頂多可數** [▶ 17:52](https://youtu.be/BvCrc41jF3I?t=1072)：每個 $I\in S$ 任取一有理數 $r\in I$，得映射 $\varphi:S\to\mathbb Q$；區間互斥 ⇒ $\varphi$ 為 1-1。 $\square$

**反例（$\mathbb R^2$）** [▶ 19:05](https://youtu.be/BvCrc41jF3I?t=1145)：$A=(0,1)\times(0,1)$ 是開方塊，open，但 $A$ 不可能是可數個互斥 open disk 的聯集。【口頭】你在裡面畫一個圓 $B_1$，這些圓的邊界沒辦法再用互斥的 open disk 去吃掉它——回去比畫比畫。

> 以下**不是逐字稿內容**：嚴格證明可用連通性（第 21 集）：若 $A=\bigcup B_n$（互斥、至少兩個），取 $B_1$ 和 $\bigcup_{n\ge2}B_n$，這是兩個互斥的非空開集，聯集是連通的 $A$，矛盾。

---

## 2. $\mathbb R$ 中又開又閉的集合

[▶ 21:03](https://youtu.be/BvCrc41jF3I?t=1263)

**習題五第 10 題 (a)**：$A\subset\mathbb R$ 既 open 又 closed ⇒ $A=\emptyset$ 或 $A=\mathbb R$。【口頭】$\mathbb R^n$ 也對；老師做 $\mathbb R$ 的，「剩下的禮物給你們做」。

**證明** [▶ 23:24](https://youtu.be/BvCrc41jF3I?t=1404)：設 $A\ne\emptyset$，要證 $A=\mathbb R$。

1. 取 $x\in A$，如上節取 $I_x=(a,b)$，包含 $x$ 的最大開區間。**Claim：$b=+\infty$。** [▶ 24:15](https://youtu.be/BvCrc41jF3I?t=1455)
2. 若 $b<\infty$：存在 $\beta_n\nearrow b$，$(\alpha_n,\beta_n)\subset A$。取 $x_n\in A$，$\beta_n-\frac1n<x_n<\beta_n$，則 $x_n\to b$。 [▶ 24:47](https://youtu.be/BvCrc41jF3I?t=1487)
3. $A$ closed ⇒ $b\in A$。（【口頭】利用 closed 把 $b$ 吃進去。） [▶ 27:29](https://youtu.be/BvCrc41jF3I?t=1649)
4. $A$ open ⇒ $\exists\delta>0$，$(b-\delta,b+\delta)\subset A$ ⇒ $(a,b+\delta)\subset A$，包含 $x$，比 $I_x$ 更大，與 $b$ 的定義（sup）矛盾。所以 $b=+\infty$。 [▶ 28:00](https://youtu.be/BvCrc41jF3I?t=1680)
5. 同理 $a=-\infty$。故 $A=\mathbb R$。 $\square$ [▶ 29:36](https://youtu.be/BvCrc41jF3I?t=1776)

【口頭】[▶ 30:20](https://youtu.be/BvCrc41jF3I?t=1820) $\mathbb R^n$ 的情形你們自己做：選一點，因為 open 就找 open ball，盡量裝、裝到不能再裝，那個地方一定有一點；closed 把那點吃進來，open 又可以在那點畫開，就有更大的 ball 包起來，矛盾。

---

## 3. Compact 的定義

[▶ 31:30](https://youtu.be/BvCrc41jF3I?t=1890)

【口頭】打通督脈時引進 Heine–Borel 定理：閉區間被開區間蓋住，可以 reduce 到 finite subcovering，從這裡證明均勻連續定理。把這個概念推廣一下。

**定義 4.1**：$A\subset\mathbb R^n$，$\mathcal F$ 為 $\mathbb R^n$ 中一族開集。若 $\forall\mathbf x\in A$，$\exists V\in\mathcal F$ 使 $\mathbf x\in V$，稱 $A$ 被 $\mathcal F$ **覆蓋**（cover），$\mathcal F$ 稱為 $A$ 上的一個 **open covering**。 [▶ 32:46](https://youtu.be/BvCrc41jF3I?t=1966)

**定義 4.2**：稱 $A$ 為 **compact**，若對任意 $A$ 上的 open covering $\mathcal F$，恆存在有窮個 $V_1,\dots,V_k\in\mathcal F$ 使 $A\subset\bigcup_{i=1}^kV_i$。 [▶ 34:40](https://youtu.be/BvCrc41jF3I?t=2080)

【口頭】[▶ 36:23](https://youtu.be/BvCrc41jF3I?t=2183) compact 好在 finite，就可以隨心所欲。連續函數在 compact 上一樣有最大最小值，一維那些好性質都照樣顯現。但要驗證一個集合是不是 compact 很麻煩：隨便給一個 open covering 都要去 check 有沒有 finite subcovering。所以要找一個容易 check 的條件——**在 $\mathbb R^n$ 中，compact = bounded + closed**。 [▶ 37:48](https://youtu.be/BvCrc41jF3I?t=2268)

【講義補充】例：$\mathbb N$ 非 compact（$I_k=(k-\frac1{2^k},k+\frac1{2^k})$ 沒有 finite subcovering）；$(0,1)$ 非 compact（$\{(\frac1k,\frac2k)\}$）；$\emptyset$ compact；$\mathbb R^n$ 非 compact；$[a,b]$ compact（H–B）；$\{\frac1k\}$ 非 compact，但 $\{\frac1k\}\cup\{0\}$ compact（蓋住 0 的那個開集吃掉 $k>N$ 的所有點，剩下有窮個點）。「微 compact，近代數學其當機矣！」

---

## 4. 方塊套定理、$\mathbb R^n$ 的 B–W 定理

[▶ 39:16](https://youtu.be/BvCrc41jF3I?t=2356)

**定理 5.4.3（$\mathbb R^n$ 中的方塊套定理）** [▶ 39:55](https://youtu.be/BvCrc41jF3I?t=2395)：設
$$
Q_j=[a_{1,j},b_{1,j}]\times[a_{2,j},b_{2,j}]\times\cdots\times[a_{n,j},b_{n,j}]
$$
滿足 (a) $Q_1\supset Q_2\supset\cdots$；(b) $\lim_{j\to\infty}|b_{i,j}-a_{i,j}|=0$，$\forall i=1,\dots,n$（每個邊長都趨近於 0）。則唯一存在 $\mathbf x_0\in\mathbb R^n$ 使 $\bigcap_{j=1}^\infty Q_j=\{\mathbf x_0\}$。

【口頭】這其實就是區間套定理（每個座標各用一次），不證了。 [▶ 43:28](https://youtu.be/BvCrc41jF3I?t=2608)

**$\mathbb R^n$ 的 B–W 定理**（複習） [▶ 44:07](https://youtu.be/BvCrc41jF3I?t=2647)：$\{\mathbf x_n\}\subset\mathbb R^n$ 有界 ⇒ 存在收斂子數列 $\mathbf x_{n_k}\to\mathbf x_0\in\mathbb R^n$。可以用方塊套處理，或用 $\mathbb R$ 的 B–W：第一個座標取收斂子數列，把 index 套到第二個座標，一直這樣做。 [▶ 46:01](https://youtu.be/BvCrc41jF3I?t=2761)

---

## 5. 定理 5.4.1：compact ⇒ bounded and closed

[▶ 47:33](https://youtu.be/BvCrc41jF3I?t=2853)

**定理 5.4.1**：$A\subset\mathbb R^n$ compact ⇒ $A$ bounded and closed。

**(a) bounded** [▶ 48:13](https://youtu.be/BvCrc41jF3I?t=2893)：

1. 考慮 $\mathcal F=\{B_1(\mathbf x):\mathbf x\in A\}$（每一點畫半徑 1 的 ball），為 $A$ 上的 open covering。
2. $A$ compact ⇒ 存在 finite subcovering $B_1(\mathbf x_1),\dots,B_1(\mathbf x_k)$。 [▶ 49:49](https://youtu.be/BvCrc41jF3I?t=2989)
3. 令 $R=1+\max_{1\le i\le k}\|\mathbf x_i\|$（這些點到原點最遠的距離再加 1），則 $A\subset B_R(\mathbf 0)$，$A$ 有界。 [▶ 50:19](https://youtu.be/BvCrc41jF3I?t=3019)

【Q&A】[▶ 50:54](https://youtu.be/BvCrc41jF3I?t=3054) 有同學指出前面「disjoint open interval」那裡寫成「$\ne\emptyset$」，應該是 $I_m\cap I_n=\emptyset$。老師：「我的手常常會不聽指揮」，改過來。

**(b) closed** [▶ 52:34](https://youtu.be/BvCrc41jF3I?t=3154)：證 $A^c$ open。

1. 給定 $\mathbf y\in A^c$。$\forall\mathbf x\in A$，令 $r_{\mathbf x}=\frac12\|\mathbf x-\mathbf y\|$，考慮 $\mathcal F=\{B_{r_{\mathbf x}}(\mathbf x):\mathbf x\in A\}$，為 $A$ 上的 open covering。 [▶ 55:48](https://youtu.be/BvCrc41jF3I?t=3348)
   - 【口頭】$A$ 裡隨便取一點 $\mathbf x$，和 $\mathbf y$ 連一條線段，用這線段的一半畫一個黃色的球。$\mathbf x$ 在 $A$ 上跑，這些球構成 $A$ 的 open covering。 [▶ 54:13](https://youtu.be/BvCrc41jF3I?t=3253)
2. $A$ compact ⇒ 存在 finite subcovering $\{B_{r_j}(\mathbf x_j)\}_{j=1}^k$，$r_j=r_{\mathbf x_j}$。 [▶ 56:56](https://youtu.be/BvCrc41jF3I?t=3416)
3. 取 $\delta=\min\{r_1,\dots,r_k\}$。則 $B_\delta(\mathbf y)\cap B_{r_j}(\mathbf x_j)=\emptyset$，$\forall j$：$\mathbf y$ 和 $\mathbf x_j$ 距離 $2r_j$，兩球半徑 $\delta\le r_j$ 和 $r_j$，不會相交。 [▶ 58:19](https://youtu.be/BvCrc41jF3I?t=3499)
4. $A\subset\bigcup B_{r_j}(\mathbf x_j)$ ⇒ $B_\delta(\mathbf y)\cap A=\emptyset$ ⇒ $B_\delta(\mathbf y)\subset A^c$。故 $A^c$ open，$A$ closed。 $\square$ [▶ 1:00:54](https://youtu.be/BvCrc41jF3I?t=3654)

【口頭】[▶ 55:16](https://youtu.be/BvCrc41jF3I?t=3316) 這裡看出 compact 的好處：變成有窮就好辦了，有窮個距離可以取最短的。

> ⚠️ 逐字稿缺字：[▶ 48:13](https://youtu.be/BvCrc41jF3I?t=2893) 老師先說「說它為什麼是 close」，[▶ 52:01](https://youtu.be/BvCrc41jF3I?t=3121) 改口「這個又錯了，這個應該 bounded」。

---

## 6. 定理 5.4.2：bounded and closed ⇒ compact

[▶ 1:02:08](https://youtu.be/BvCrc41jF3I?t=3728)

**定理 5.4.2**：$A\subset\mathbb R^n$ bounded and closed ⇒ $A$ compact。

【口頭】這部分的證明就是 $\mathbb R$ 中 Heine–Borel 定理的翻版，完全 copy。以 $\mathbb R^2$ 為例：用方塊把 $A$ 包起來，四等分，四塊中一定有一塊不能被有窮個蓋住；再四等分……得方塊套，逼出一點；那一點被某個 open set 蓋住，$n$ 夠大方塊擠進去就被它吃定了，矛盾。 [▶ 1:05:15](https://youtu.be/BvCrc41jF3I?t=3915)

【Q&A】[▶ 1:06:15](https://youtu.be/BvCrc41jF3I?t=3975) 學生提醒：反證的假設要寫「存在一個 open covering」沒有 finite subcovering。老師：對，存在，謝謝。

**證明**（反證法，以 $\mathbb R^2$ 為例） [▶ 1:02:42](https://youtu.be/BvCrc41jF3I?t=3762)：

1. 若 $A$ 非 compact，存在 $A$ 上的 open covering $\mathcal F$，找不到 finite subcovering。
2. $A$ bounded ⇒ $A\subset Q=[a,b]\times[c,d]$。 [▶ 1:04:28](https://youtu.be/BvCrc41jF3I?t=3868)
3. 把 $Q$ 四等分為閉方塊 $Q_1,\dots,Q_4$（邊界都算進去），令 $A_i=A\cap Q_i$。$A$ 不能被 $\mathcal F$ 中有窮個開集蓋住 ⇒ $A_1,\dots,A_4$ 中至少一塊不能。設此塊為 $B_1=A\cap R_1$，$R_1$ 為閉方塊，邊長為 $Q$ 的一半。 [▶ 1:08:31](https://youtu.be/BvCrc41jF3I?t=4111)
4. 重複於 $R_1$，得 $B_2=A\cap R_2$ 不能被有窮蓋住；依此類推以致無窮，得方塊套 $R_1\supset R_2\supset\cdots$，邊長 $\frac1{2^j}|b-a|$、$\frac1{2^j}|d-c|\to0$，且 $B_j=A\cap R_j$ 都不能被 $\mathcal F$ 中有窮個開集蓋住。 [▶ 1:13:35](https://youtu.be/BvCrc41jF3I?t=4415)
   - 【口頭】$A$ closed、$R_j$ closed，所以 $B_j$ 也 closed，「取 closed 比較好處理」。 [▶ 1:15:27](https://youtu.be/BvCrc41jF3I?t=4527)
5. 依方塊套定理，$\exists\mathbf x_0$，$\bigcap R_j=\{\mathbf x_0\}$。（【口頭】這一點是不是在 $A$ 裡面還不知道。） [▶ 1:19:25](https://youtu.be/BvCrc41jF3I?t=4765)
6. 任取 $\mathbf x_j\in B_j=A\cap R_j$，則 $\mathbf x_j\to\mathbf x_0$（$\mathbf x_j,\mathbf x_0\in R_j$，$R_j$ 縮成一點）。$\{\mathbf x_j\}\subset A$，$A$ closed ⇒ $\mathbf x_0\in A$。「把那一點吸進來了，吸進來就好辦了。」 [▶ 1:20:09](https://youtu.be/BvCrc41jF3I?t=4809)
7. $\mathcal F$ 蓋住 $A$ ⇒ $\exists V\in\mathcal F$，$\mathbf x_0\in V$；$V$ open ⇒ $\exists\delta>0$，$B_\delta(\mathbf x_0)\subset V$。 [▶ 1:21:46](https://youtu.be/BvCrc41jF3I?t=4906)
8. $R_j$ 縮成一點 $\mathbf x_0$ ⇒ $j$ 夠大時 $R_j\subset B_\delta(\mathbf x_0)$ ⇒ $B_j\subset R_j\subset B_\delta(\mathbf x_0)\subset V$。$B_j$ 被 $\mathcal F$ 中**單一個** open set 蓋住，與「$B_j$ 不能被有窮個蓋住」矛盾。 $\square$ [▶ 1:25:03](https://youtu.be/BvCrc41jF3I?t=5103)

> 以下**不是逐字稿內容**：第 6 步若 $\{\mathbf x_j\}$ 有重複點，「$\mathbf x_0$ 是 limit point」要另外說明；直接用「closed 集中收斂點列的極限仍在集合中」即可（$\mathbf x_0\notin A$ 時 $A^c$ 有 ball 包住 $\mathbf x_0$，但 $\mathbf x_j\in A$ 會跑進去，矛盾）。

【口頭】[▶ 1:26:57](https://youtu.be/BvCrc41jF3I?t=5217) 基本上是 Heine–Borel 定理的證明。2 維四等分，3 維八等分，$n$ 維 $2^n$ 等分。

---

## 7. 例與 Remark：哪一半用到完備性

[▶ 1:27:30](https://youtu.be/BvCrc41jF3I?t=5250)

【口頭】「有這個定理真好。」

**例**：

- **Cantor set 是 compact**：bounded，且 closed（上集）。 [▶ 1:28:00](https://youtu.be/BvCrc41jF3I?t=5280)
- **$[0,1]$ 中的有理點集非 compact**：不 closed（取 closure 變 $[0,1]$，很多 limit point 不在裡面）。$[0,1]$ 中的無理點集也一樣。 [▶ 1:29:30](https://youtu.be/BvCrc41jF3I?t=5370)
- **$\mathbb R^n$ 中的閉單位球 $B=\{\mathbf x:\|\mathbf x\|\le1\}$ 是 compact** [▶ 1:30:53](https://youtu.be/BvCrc41jF3I?t=5453)：bounded 沒問題。closed：設 $\mathbf x$ 為 $B$ 的 limit point，$\exists\mathbf x_j\in B$，$\mathbf x_j\to\mathbf x$，$\|\mathbf x_j\|\le1$。由三角不等式
$$
\|\mathbf x\|\le\|\mathbf x_j\|+\|\mathbf x-\mathbf x_j\|\le1+\|\mathbf x-\mathbf x_j\|\to1 ,
$$
  所以 $\|\mathbf x\|\le1$，$\mathbf x\in B$。 [▶ 1:32:25](https://youtu.be/BvCrc41jF3I?t=5545)

【講義補充】依此定理：$\mathbb R^n$ 中的閉球、閉輪胎體、單位球面 $\{x^2+y^2+z^2=1\}$ 為 compact；$B_r(\mathbf x)$ 非 compact（非 closed）；雙曲面 $\{x^2+y^2-z^2=1\}$ 非 compact（非 bounded）。

**Remark（特別注意）** [▶ 1:34:04](https://youtu.be/BvCrc41jF3I?t=5644)：

- **compact ⇒ bounded**：純粹用半徑 1 的 open covering 去蓋；**compact ⇒ closed**：取一點、連線、用一半去蓋。兩者都**純為 topology 的論述**，和 $\mathbb R^n$ 的完備性無關，在一般 metric space 都對。 [▶ 1:35:05](https://youtu.be/BvCrc41jF3I?t=5705)
- **bounded and closed ⇒ compact**：用到方塊套定理 = 區間套定理 = **實數的完備性**，只有 $\mathbb R^n$ 才有，在一般 metric space 中不再成立。 [▶ 1:36:51](https://youtu.be/BvCrc41jF3I?t=5811)

【口頭】[▶ 1:37:57](https://youtu.be/BvCrc41jF3I?t=5877) 習題會問 $\ell^2$：$\mathbb R^n$ 中閉單位球 bounded and closed ⇒ compact；但無窮維沒有實數完備性可用，這個定理就不對。要你在 $\ell^2$ 中找一個閉單位球上的 open covering，沒辦法 reduce 到 finite subcovering——回去想一想。

> 以下**不是逐字稿內容**：一個提示：$\ell^2$ 中的單位向量 $\mathbf e_n$ 兩兩距離 $\sqrt2$，用半徑 $\frac{\sqrt2}2$ 的開球蓋住閉單位球，每個球最多含一個 $\mathbf e_n$，有窮個球蓋不完。

---

## 8. 一頁速查表

- **$\mathbb R$ 中開集** = 可數個互斥開區間的聯集。關鍵：包含 $x$ 的最大開區間 $I_x=(a_x,b_x)$；兩個要嘛相等要嘛互斥；各塞一個有理數。$\mathbb R^2$ 沒有這性質。
- **又開又閉** ⇒ $\emptyset$ 或 $\mathbb R$：$I_x$ 右端點 $b<\infty$ ⇒ closed 吃進 $b$ ⇒ open 再往外擴，矛盾。
- **compact**：任意 open covering 有 finite subcovering。
- **方塊套**：$Q_1\supset Q_2\supset\cdots$，邊長 $\to0$ ⇒ 交集恰一點。
- **compact ⇒ bounded**：$\{B_1(\mathbf x)\}$ 取有窮個，$R=1+\max\|\mathbf x_i\|$。
- **compact ⇒ closed**：$\mathbf y\notin A$，$\{B_{\|\mathbf x-\mathbf y\|/2}(\mathbf x)\}$ 取有窮個，$\delta=\min r_j$，$B_\delta(\mathbf y)\cap A=\emptyset$。
- **bounded + closed ⇒ compact**：反證，$2^n$ 等分，方塊套逼出 $\mathbf x_0\in A$（closed），單一個 $V$ 吃掉小方塊，矛盾。
- **Remark**：前一半純 topology（metric space 也對）；後一半用到完備性（只有 $\mathbb R^n$）。$\ell^2$ 閉單位球 bounded, closed 但非 compact。

---

## 9. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| bounded + closed ⇔ sequentially compact | 第 18 集 Sequentially Compact Set |
| compact 在一般 metric space、$\ell^2$ 反例 | 第 19、20 集 Metric Space、Compact ⇔ Sequentially Compact |
| 又開又閉只有 $\emptyset$、$\mathbb R^n$ | 第 21 集 Connected Sets |
| 連續函數在 compact 上取最大最小值 | 第 24 集起 連續函數諸性質 |

---

## 附：本集一句話總結

> **compact＝任意 open covering 都有 finite subcovering；在 $\mathbb R^n$ 中 compact ⇔ bounded and closed——「⇒」是純 topology，「⇐」是 Heine–Borel 的翻版，靠方塊套（實數完備性），所以只在 $\mathbb R^n$ 成立。**

---

## ⚠️ 待確認清單

1. [▶ 00:00](https://youtu.be/BvCrc41jF3I?t=0)–[▶ 01:00](https://youtu.be/BvCrc41jF3I?t=60) 開頭缺字；「$\mathbb R$ 中開集是可數個互斥開區間的聯集」的敘述依後面證明整理，講義第五章沒有這個定理。
2. 上課日期：逐字稿和講義都沒寫。

---

*筆記依據陳金次教授「高等微積分」單元 17 錄影逐字稿（whisper large-v3-turbo，1:39:30）與講義 `15_講義_Rn 的 Topology(1).pdf`、習題五整理。*
