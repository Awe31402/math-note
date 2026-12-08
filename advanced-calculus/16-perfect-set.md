---
course: 高等微積分（臺大數學系，101 學年度）
episode: 16
lecture: 單元 16
date: 待補
video: https://youtu.be/zqFGNAdE_6Y
notes: 講義 `15_講義_Rn 的 Topology(1).pdf`（第五章）定理 5.3.8、5.3.9、定義 5.3.9 perfect、引理 5.3.1、命題 5.3.1、定理 5.3.10 pp. 4–7
---

# 第 16 集 · 單元 16：Perfect Set [▶ 影片](https://youtu.be/zqFGNAdE_6Y)

← 上一集：[15](15-rn-topology-open-closed-sets.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[17](17-compact-set.md) →

> **課程**：高等微積分（Advanced Calculus），臺大數學系，NTU OCW 101 學年度 — 第 16 集
> **講者**：陳金次教授
> **來源**：YouTube 錄影逐字稿（1:37:00，whisper large-v3-turbo）＋ 講義 `15_講義_Rn 的 Topology(1).pdf` pp. 4–7
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【課堂討論】` 講者問、學生答
> - `【講義補充】` 講義有、課堂沒講
> - `⚠️ 逐字稿缺字` 字幕聽錯；寫出原字幕和修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：「derived set」聽成「derived state」，「空集合」聽成「空氣合／空氣核／空氣盒」，「intersection」聽成「indensation／intercession／indexion」，「Cantor set」聽成「Kentoset／candle set／Kindle set」，「perfect」聽成「破壞」，「dense」聽成「TENSE」，「nowhere dense」聽成「normal dense」，「dimension」聽成「地面形／歹面／代表群」，「Hausdorff」聽成「House-to／Hausdow／hostal」，「Sierpiński」聽成「Pinsky／Ciapensky」，「Cauchy sequence」聽成「酷細細菌子／coachy sequence」，「cardinality」聽成「Cartinetti／卡尼利利」。以下一律用正確的字。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 定理 5.3.8：$A'$ 為閉集（投桃報李）](#1-定理-538a-為閉集投桃報李)
- [2. Closure、boundary](#2-closureboundary)
- [3. Perfect set、dense、nowhere dense](#3-perfect-setdensenowhere-dense)
- [4. $\mathbb R^2$ 的 Cantor set 是 perfect](#4-mathbb-r2-的-cantor-set-是-perfect)
- [5. 碎形維度](#5-碎形維度)
- [6. 定理 5.3.10：非空 perfect set 不可數](#6-定理-5310非空-perfect-set-不可數)
- [7. 一頁速查表](#7-一頁速查表)
- [8. 與後續集數的連結](#8-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 講義 |
|---|---|---|
| $A'$ closed | [▶ 02:37](https://youtu.be/zqFGNAdE_6Y?t=157) | 定理 5.3.8 |
| $\bar A$ closed、boundary | [▶ 10:32](https://youtu.be/zqFGNAdE_6Y?t=632) | 定理 5.3.9 |
| 例：$\sin\frac1x$ 下方區域 | [▶ 23:08](https://youtu.be/zqFGNAdE_6Y?t=1388) | — |
| perfect、dense | [▶ 31:38](https://youtu.be/zqFGNAdE_6Y?t=1898) | 定義 5.3.9 |
| $\mathbb R^2$ Cantor set perfect | [▶ 41:55](https://youtu.be/zqFGNAdE_6Y?t=2515) | 命題 5.3.1 |
| 碎形維度 | [▶ 1:00:41](https://youtu.be/zqFGNAdE_6Y?t=3641) | — |
| perfect ⇒ 不可數 | [▶ 1:19:43](https://youtu.be/zqFGNAdE_6Y?t=4783) | 定理 5.3.10 |

---

## 1. 定理 5.3.8：$A'$ 為閉集（投桃報李）

[▶ 01:00](https://youtu.be/zqFGNAdE_6Y?t=60)

【口頭】考試改這種題目最頭痛，都是在「講話」。剛接受這些觀念時，語言轉來轉去會讓你暈頭轉向；只有下功夫消化它，沒有捷徑。消化了，就像學拳馬步蹲得好，打出的拳就有力道。 [▶ 01:35](https://youtu.be/zqFGNAdE_6Y?t=95)

**定理 5.3.8**：$A'$ 為閉集，$\forall A\subset\mathbb R^n$。 [▶ 02:37](https://youtu.be/zqFGNAdE_6Y?t=157)

**證明**：依定理 5.3.7，只要證 $A'\supset(A')'$（$A'=\emptyset$ 時顯然）。

1. 設 $\mathbf x$ 為 $A'$ 的 limit point，則 $B_r(\mathbf x)\cap A'-\{\mathbf x\}\ne\emptyset$，$\forall r>0$。任取 $\mathbf y\in B_r(\mathbf x)\cap A'$，$\mathbf y\ne\mathbf x$。 [▶ 04:00](https://youtu.be/zqFGNAdE_6Y?t=240)
2. 取 $\delta$ 夠小，使 $B_\delta(\mathbf y)\subset B_r(\mathbf x)$ 且 $\mathbf x\notin B_\delta(\mathbf y)$（講義：例如 $\delta=\frac12\min\{|\mathbf y-\mathbf x|,\ r-|\mathbf y-\mathbf x|\}$）。 [▶ 07:29](https://youtu.be/zqFGNAdE_6Y?t=449)
3. $\mathbf y\in A'$ ⇒ $B_\delta(\mathbf y)\cap A-\{\mathbf y\}\ne\emptyset$。取 $\mathbf z\in B_\delta(\mathbf y)\cap A$，$\mathbf z\ne\mathbf y$；又 $\mathbf z\ne\mathbf x$（$\mathbf x\notin B_\delta(\mathbf y)$）。 [▶ 08:08](https://youtu.be/zqFGNAdE_6Y?t=488)
4. 則 $\mathbf z\in B_r(\mathbf x)\cap A-\{\mathbf x\}$。$r$ 任意，所以 $\mathbf x$ 為 $A$ 的 limit point，$\mathbf x\in A'$。故 $A'\supset(A')'$。 $\square$

【口頭】[▶ 09:25](https://youtu.be/zqFGNAdE_6Y?t=565) 用一個成語幫你記：**投桃報李**。$\mathbf y$ 是桃，$\mathbf z$ 是你要的李——你想在大圓裡找一顆李子，把 $\mathbf y$ 找進來，$\mathbf y$ 自然就把你要的東西帶進來。

> 以下**不是逐字稿內容**：課堂畫圖時沒有特別說 $\mathbf x\notin B_\delta(\mathbf y)$；講義的 $\delta$ 取法保證 $\mathbf z\ne\mathbf x$。

---

## 2. Closure、boundary

[▶ 10:32](https://youtu.be/zqFGNAdE_6Y?t=632)

**定義**：$\bar A=A\cup A'$（closure，閉包）；$A^\circ$ = 內點集（interior）；【口頭】**boundary**：$\partial A=\bar A-A^\circ$。 [▶ 11:02](https://youtu.be/zqFGNAdE_6Y?t=662)

**定理 5.3.9**：$\bar A$ 為 closed。 [▶ 14:02](https://youtu.be/zqFGNAdE_6Y?t=842)

**證明**：設 $\mathbf x$ 為 $\bar A$ 的 limit point，則任意 $B_r(\mathbf x)$ 含 $\bar A=A\cup A'$ 中無窮多相異點（上集 Remark），所以有兩個可能： [▶ 15:51](https://youtu.be/zqFGNAdE_6Y?t=951)

1. $B_r(\mathbf x)$ 含 $A$ 中無窮多點 ⇒ $\mathbf x$ 為 $A$ 的 limit point ⇒ $\mathbf x\in A'\subset\bar A$；
2. $B_r(\mathbf x)$ 含 $A'$ 中無窮多點 ⇒ $\mathbf x$ 為 $A'$ 的 limit point；$A'$ closed（定理 5.3.8）⇒ $\mathbf x\in A'\subset\bar A$。

故 $\bar A\supset(\bar A)'$，$\bar A$ 為 closed。 $\square$

> 以下**不是逐字稿內容**：嚴格說，「對每個 $r$ 屬於情形 1 或 2」要換成「情形 1 對所有 $r$ 成立，或情形 2 對所有 $r$ 成立」。若情形 1 對某個 $r_0$ 不成立，則對 $r<r_0$ 也不成立，於是情形 2 對所有 $r<r_0$ 成立，結論不變。

**$\partial A$ 為 closed** [▶ 18:41](https://youtu.be/zqFGNAdE_6Y?t=1121)：$\partial A=\bar A-A^\circ$，$\bar A$ closed、$A^\circ$ open。一般地，
$$
A\text{ closed},\ B\text{ open}\ \Rightarrow\ A-B=A\cap B^c\text{ 為 closed（兩個閉集的交）};
$$
同理 $A$ open、$B$ closed ⇒ $A-B=A\cap B^c$ 為 open。 [▶ 19:11](https://youtu.be/zqFGNAdE_6Y?t=1151)

**例** [▶ 20:19](https://youtu.be/zqFGNAdE_6Y?t=1219)：

1. $A=(0,1)$（⚠️ 待確認：逐字稿沒聽到 $A$ 是哪個區間，依「$\bar A=[0,1]$、$A^\circ=(0,1)$」推）：$\bar A=[0,1]$，$A^\circ=(0,1)$，$\partial A=\{0,1\}$，只剩兩點。
2. $A=[0,1]\cap\mathbb Q$ [▶ 21:19](https://youtu.be/zqFGNAdE_6Y?t=1279)：$[0,1]$ 每一點都是它的 limit point，$A'=[0,1]$，$\bar A=[0,1]$；$A^\circ=\emptyset$（裡面畫不出任何 ball）；所以 $\partial A=[0,1]$。
3. **$\sin\frac1x$ 下方的區域** [▶ 23:08](https://youtu.be/zqFGNAdE_6Y?t=1388)：
$$
A=\left\{(x,y):0<x<1,\ -1<y<\sin\frac1x\right\}
$$
   （⚠️ 待確認：下界逐字稿聽成「$y$ 小一」，依圖推為 $y>-1$。）曲線在 $x\to0$ 附近無窮震盪。
   - $A$ 本身 open，所以 $A^\circ=A$。 [▶ 26:41](https://youtu.be/zqFGNAdE_6Y?t=1601)
   - $y$ 軸上那一條線段（$x=0$，$-1\le y\le1$）每一點都是 limit point：上面任取一點，都可以找黃色區域的點去逼近它。曲線本身、下緣、右緣也都是 limit point。
   - $\bar A$ = $A$ 加上這些邊界；$\partial A$ = 原來的曲線 + $y$ 軸上的那一段線段 + 下緣與右緣的線段。 [▶ 30:21](https://youtu.be/zqFGNAdE_6Y?t=1821)

---

## 3. Perfect set、dense、nowhere dense

[▶ 31:38](https://youtu.be/zqFGNAdE_6Y?t=1898)

**定義 5.3.9**：$A$ 為 **perfect**，若 $A=A'$。

【口頭】有人把 perfect 翻成「完備集」，這不大好，因為實數的 completeness 也翻作完備。perfect 可以翻作「完美」或「無瑕」。 [▶ 32:08](https://youtu.be/zqFGNAdE_6Y?t=1928)

**例** [▶ 32:46](https://youtu.be/zqFGNAdE_6Y?t=1966)：

- $[0,1]$：每一點都是自己的 limit point，perfect。
- $A=\{\frac1n\}\cup\{0\}$ 是 closed，但 $\frac1n$ 這些點不是 limit point——**孤立點都不是 limit point**。所以 $A'=\{0\}\ne A$，非 perfect。 [▶ 33:20](https://youtu.be/zqFGNAdE_6Y?t=2000)
- 孤立點 $\mathbf x$：存在 $B_r(\mathbf x)$ 使 $B_r(\mathbf x)\cap A-\{\mathbf x\}=\emptyset$。有孤立點的集合，$A'\ne A$。 [▶ 33:54](https://youtu.be/zqFGNAdE_6Y?t=2034)

【講義補充】Perfect 是數學上的稱呼，不要帶感情：難道 $[0,1]$ 完美，$(0,1)$ 就不完美了嗎？$(0,1)$ 少了邊界上那兩點，倒自成一天地！例：$[0,\infty)$、$C_r(\mathbf x)$ 為 perfect；$B_r(\mathbf x)$、$\mathbb N$ 非 perfect；$\mathbb R^n$ 為 perfect；$\mathbb R^n$ 中的有窮點集、可數點集都非 perfect（定理 5.3.10）。

**Dense 與 nowhere dense**（【口頭】講義第五章沒有） [▶ 37:02](https://youtu.be/zqFGNAdE_6Y?t=2222)：

> ⚠️ 逐字稿缺字：[▶ 37:02](https://youtu.be/zqFGNAdE_6Y?t=2222)–[▶ 41:25](https://youtu.be/zqFGNAdE_6Y?t=2485) 這段定義缺字很多，以下依聽得出的部分整理。

- **nowhere dense**：$A$ 的 closure 不含任何 open interval（open set）。例：Cantor set $E$ 是 closed set 扣掉 open set，所以 closed，$\bar E=E$；Cantor set 不包含任何開區間，所以 nowhere dense。 [▶ 38:02](https://youtu.be/zqFGNAdE_6Y?t=2282)
- **dense**：例 $A=[0,1]$ 中的有理點，$[0,1]$ 中每一點都是它的 limit point，$\bar A=[0,1]$，稱 $A$ 在 $[0,1]$ 中 dense。 [▶ 40:04](https://youtu.be/zqFGNAdE_6Y?t=2404)

> ⚠️ 待確認：dense、nowhere dense 的精確定義逐字稿聽不清楚，上面是依例子推的。

---

## 4. $\mathbb R^2$ 的 Cantor set 是 perfect

[▶ 41:55](https://youtu.be/zqFGNAdE_6Y?t=2515)

**2 維 Cantor set 的構造** [▶ 42:25](https://youtu.be/zqFGNAdE_6Y?t=2545)：在單位方塊 $[0,1]\times[0,1]$ 上，每邊三等分，第一次挖走中間寬 $\frac13$ 的**開十字區域**，剩 4 塊；剩餘 4 塊中再各挖走寬 $\frac1{3^2}$ 的開十字區域，剩 16 塊；一直做下去，以致無窮。剩下沒被挖走的就是 2 維 Cantor set $E^2$。

【口頭】[▶ 47:28](https://youtu.be/zqFGNAdE_6Y?t=2848) 上次有同學看不懂考題第 7 題，老師請他上來聽。

**命題 5.3.1**：$E^2$ 為 perfect。

**證明**（仿 $\mathbb R$ 中引理 5.3.1） [▶ 48:01](https://youtu.be/zqFGNAdE_6Y?t=2881)：

1. **closed**：挖掉的都是 open set，所以 $E^2$ 是 closed，$(E^2)'\subset E^2$。
2. 令 $F_n$ 為第 $n$ 次挖完的餘集：
$$
F_1=A_{1,1}\cup\cdots\cup A_{1,4},\quad F_2=A_{2,1}\cup\cdots\cup A_{2,16},\quad\dots,\quad F_n=\bigcup_{j=1}^{4^n}A_{n,j},
$$
   $A_{n,j}$ 為邊長 $\frac1{3^n}$ 的閉小方塊；$E^2=\bigcap_nF_n$。 [▶ 50:09](https://youtu.be/zqFGNAdE_6Y?t=3009)
3. **$E^2\subset(E^2)'$**：$\mathbf x\in E^2$ ⇒ $\mathbf x\in F_n$，$\forall n$ ⇒ $\mathbf x\in A_{n,j}$ for some $j$。 [▶ 53:04](https://youtu.be/zqFGNAdE_6Y?t=3184)
4. 取 $\mathbf x_n$ = $A_{n,j}$ 的**左下角**那一點。【口頭】不要選接下來會被挖掉的點；方塊的角永遠不會被挖掉，所以 $\mathbf x_n\in E^2$。 [▶ 55:18](https://youtu.be/zqFGNAdE_6Y?t=3318)
5. $|\mathbf x_n-\mathbf x|\le\text{對角線長}=\frac{\sqrt2}{3^n}\to0$。所以 $\mathbf x$ 為 $E^2$ 的 limit point。 $\square$ [▶ 59:01](https://youtu.be/zqFGNAdE_6Y?t=3541)

> 以下**不是逐字稿內容**：若 $\mathbf x$ 剛好就是左下角，$\mathbf x_n=\mathbf x$；此時改取右上角（也不會被挖掉），以保證 $\mathbf x_n\ne\mathbf x$。

> ⚠️ 逐字稿缺字：[▶ 59:01](https://youtu.be/zqFGNAdE_6Y?t=3541) 「邊長是 4 的 N 次方分之 1」→ 應為 $\frac1{3^n}$（老師隨即改口「3 吧」）。

【講義補充】另一個方法：$E^2=E\times E$，可證：$A,B\subset\mathbb R$ 為非空 perfect set，則 $A\times B$ 為 $\mathbb R^2$ 中的 perfect set（留作習題）。兩個方法都可推廣到 $\mathbb R^n$。

---

## 5. 碎形維度

[▶ 1:00:41](https://youtu.be/zqFGNAdE_6Y?t=3641)

【口頭】Cantor set 挖到後來，剩下的東西測度（長度、面積）等於 0，那它的 dimension 是多少？

【課堂討論】[▶ 1:01:19](https://youtu.be/zqFGNAdE_6Y?t=3679) 老師拿出不同物件問同學幾維（不考慮厚度）：一條線是 1 維、一張紙是 2 維、魔術方塊是 3 維。學生答：2 維是因為有兩個自由度，上面任何向量可以拆成兩個基底向量。老師：一般感覺是這樣定義，但有些毛茸茸的東西——像處處連續、處處不可導的圖形——你說它有幾個自由度？

【口頭】[▶ 1:03:28](https://youtu.be/zqFGNAdE_6Y?t=3808) 魔術方塊（Rubik's cube）剛出來時，老師在 Stanford Bookstore 買了一個，剛好回臺灣，是第一個帶進臺灣的。很多人拿去玩，一頭栽進去；有同事的爸爸來找他：「你把那個東西借給我兒子，他整晚都沒睡覺，趕快拿回去。」

【口頭】dimension 有不同觀點：Hausdorff dimension、topological dimension，在一般空間裡定義出來一樣，在某些集合上未必一樣。 [▶ 1:06:07](https://youtu.be/zqFGNAdE_6Y?t=3967)

**簡單的看法（自相似維度）** [▶ 1:06:43](https://youtu.be/zqFGNAdE_6Y?t=4003)：把圖形每邊 $n$ 等分，得到 $n^d$ 個縮小 $n$ 倍的小塊，$d$ 就是 dimension。

| 圖形 | 每邊等分 | 得到小塊 | $n^d=$ 塊數 | $d$ |
|---|---|---|---|---|
| 線段 | $n$ | $n$ | $n^d=n$ | 1 |
| 正方形 | $n$ | $n^2$ | $n^d=n^2$ | 2 |
| 立方體 | $n$ | $n^3$ | $n^d=n^3$ | 3 |
| Cantor set | 3 | 2 | $3^d=2$ | $\frac{\log2}{\log3}\approx0.63$ |
| 2 維 Cantor set | 3 | 4 | $3^d=4$ | $\frac{\log4}{\log3}\approx1.26$ |
| Koch 雪花邊界 | 3 | 4 | $3^d=4$ | $\frac{\log4}{\log3}\approx1.26$ |
| Sierpiński 三角形 | 2 | 3 | $2^d=3$ | $\frac{\log3}{\log2}\approx1.58$ |

[▶ 1:09:25](https://youtu.be/zqFGNAdE_6Y?t=4165)

- **Koch 雪花** [▶ 1:12:28](https://youtu.be/zqFGNAdE_6Y?t=4348)：正三角形每邊三等分，擦掉中間那段，往外長出一個正三角形；一直做下去，就是六角形雪花的邊界。每段三等分後變 4 小段，所以 $3^d=4$，和 2 維 Cantor set 一樣。
- **Sierpiński 三角形** [▶ 1:16:45](https://youtu.be/zqFGNAdE_6Y?t=4605)：正三角形挖掉中間那個開的正三角形，剩下三塊再各自挖……剩下的集合。邊二等分得 3 塊，$2^d=3$，$d\approx1.58$。

> ⚠️ 逐字稿缺字：[▶ 1:11:54](https://youtu.be/zqFGNAdE_6Y?t=4314) 「D 應該是等於 log 3 log 4」→ 由 $3^D=4$ 解得 $D=\frac{\log4}{\log3}$。[▶ 1:08:55](https://youtu.be/zqFGNAdE_6Y?t=4135) 老師說這叫 Hausdorff dimension，又改口用 fractal dimension（「大部分都相同」）。

---

## 6. 定理 5.3.10：非空 perfect set 不可數

[▶ 1:19:43](https://youtu.be/zqFGNAdE_6Y?t=4783)

**定理 5.3.10**：$P\subset\mathbb R^n$ 為非空 perfect set，則 $\#P=c$（和實數一樣多），特別地 $P$ 不可數。

**證明**（樹形點列） [▶ 1:21:31](https://youtu.be/zqFGNAdE_6Y?t=4891)：

1. $P\ne\emptyset$，任取 $\mathbf a\in P$。$P$ perfect ⇒ $\mathbf a$ 為 limit point ⇒ $B_1(\mathbf a)$ 含 $P$ 中無窮多點。任取相異兩點 $\mathbf x_0,\mathbf x_1\in B_1(\mathbf a)\cap P$。 [▶ 1:22:12](https://youtu.be/zqFGNAdE_6Y?t=4932)
2. $\mathbf x_0,\mathbf x_1\in P$ ⇒ 都是 limit point。取 $r_1<\frac12$（夠小，使兩球不相交），則 $B_{r_1}(\mathbf x_0)$、$B_{r_1}(\mathbf x_1)$ 各含 $P$ 中無窮多點；分別任取相異兩點 [▶ 1:23:19](https://youtu.be/zqFGNAdE_6Y?t=4999)
$$
\mathbf x_{00},\mathbf x_{01}\in B_{r_1}(\mathbf x_0),\qquad\mathbf x_{10},\mathbf x_{11}\in B_{r_1}(\mathbf x_1).
$$
3. 重複：取 $r_2<\frac1{2^2}$，在四個小球中各取兩點，得 $\mathbf x_{000},\mathbf x_{001},\dots,\mathbf x_{111}$ 共 8 點，和上一代的距離 $<\frac1{2^2}$。依此類推，以致無窮。 [▶ 1:29:25](https://youtu.be/zqFGNAdE_6Y?t=5365)
4. **樹形圖** [▶ 1:31:11](https://youtu.be/zqFGNAdE_6Y?t=5471)：$\mathbf a$ 生出 $\mathbf x_0,\mathbf x_1$（距離 $<1$），每一點再生兩點（距離 $<\frac12$），再生兩點（距離 $<\frac1{2^2}$）……第 $n+1$ 代和第 $n$ 代之間距離 $<\frac1{2^n}$。
5. **彈珠** [▶ 1:26:42](https://youtu.be/zqFGNAdE_6Y?t=5202)：想像玩彈珠，從 $\mathbf a$ 丟下去，「咕咕咕」每個分岔點選 0 或 1，選出一條路徑，對應一個二進位小數 $0.\epsilon_1\epsilon_2\epsilon_3\cdots$。路徑上的點相鄰距離 $<\frac1{2^n}$，$\sum\frac1{2^n}<\infty$，所以是 Cauchy sequence（上集例 2），收斂到 $P$ 中一點（$P$ closed）。
6. 不同路徑收斂到不同點（各代的球互不相交），所以 $[0,1]$ 的二進位表示 1-1 對應到 $P$ 的子集，$\#P\ge c$。又 $P\subset\mathbb R^n$，$\mathbb R^n$ 中任何集合的基數不超過 $c$。故 $\#P=c$。 $\square$ [▶ 1:35:17](https://youtu.be/zqFGNAdE_6Y?t=5717)

> 以下**不是逐字稿內容**：第 5 步「極限在 $P$ 中」用到 $P=P'$ 是 closed；第 6 步「不同路徑收斂到不同點」需要把球取成閉球也互不相交（例如半徑再縮小一半），極限才不會落在共同邊界上。逐字稿和講義都沒寫這兩點。

> ⚠️ 逐字稿缺字：[▶ 1:24:37](https://youtu.be/zqFGNAdE_6Y?t=5077) 「包含在 $B_1(\mathbf a)$」：講義寫 $B_{r_1}(\mathbf x_1)\cap B_{r_0}(\mathbf x_0)=\emptyset$，下標有誤，應為兩個 $r_1$ 球互不相交。

---

## 7. 一頁速查表

- **$A'$ closed**（投桃報李）：$\mathbf y\in B_r(\mathbf x)\cap A'$，小球 $B_\delta(\mathbf y)\subset B_r(\mathbf x)$、$\mathbf x\notin B_\delta(\mathbf y)$，取 $\mathbf z\in B_\delta(\mathbf y)\cap A-\{\mathbf y\}$ ⇒ $\mathbf z\in B_r(\mathbf x)\cap A-\{\mathbf x\}$。
- **$\bar A=A\cup A'$ closed**：$\bar A$ 的 limit point 是 $A$ 或 $A'$ 的 limit point。**$\partial A=\bar A-A^\circ$ closed**（closed ∩ closed）。
- 例：$\partial(0,1)=\{0,1\}$；$\partial([0,1]\cap\mathbb Q)=[0,1]$。
- **perfect**：$A=A'$（closed 且無孤立點）。$[0,1]$、Cantor set、$E^2$ 是；$\{\frac1n\}\cup\{0\}$ 不是。
- **$E^2$ perfect**：$\mathbf x\in A_{n,j}$，取方塊左下角 $\mathbf x_n\in E^2$，$|\mathbf x_n-\mathbf x|\le\frac{\sqrt2}{3^n}$。
- **碎形維度**：$n$ 等分得 $N$ 塊，$n^d=N$。Cantor $\frac{\log2}{\log3}$、$E^2$／Koch $\frac{\log4}{\log3}$、Sierpiński $\frac{\log3}{\log2}$。
- **定理 5.3.10**：非空 perfect ⇒ $\#P=c$。關鍵：每點生兩點、半徑 $<2^{-n}$，二進位路徑 → Cauchy → 1-1 對應 $[0,1]$。

---

## 8. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| closed、bounded ⇒ compact | 第 17 集 Compact Set |
| Cauchy、樹形點列 | 第 18 集 Sequentially Compact、第 19 集 Metric Space |
| dense、nowhere dense | 第 22 集 Baire's Category Theorem |
| perfect set 不可數 | 對照第 6、9 集的不可數集合 |

---

## 附：本集一句話總結

> **derived set 和 closure 都是閉集（投桃報李）；perfect set 是「每點都是自己的 limit point」的閉集，像 Cantor set——它面積為 0、維度非整數，但非空 perfect set 一定和實數一樣多。**

---

## ⚠️ 待確認清單

1. [▶ 20:19](https://youtu.be/zqFGNAdE_6Y?t=1219) boundary 第一個例子的 $A$ 沒聽到，推為 $(0,1)$。
2. [▶ 23:08](https://youtu.be/zqFGNAdE_6Y?t=1388) $\sin\frac1x$ 例子的下界聽不清，推為 $y>-1$。
3. [▶ 37:02](https://youtu.be/zqFGNAdE_6Y?t=2222) dense、nowhere dense 的精確定義聽不清。
4. 上課日期：逐字稿和講義都沒寫。

---

*筆記依據陳金次教授「高等微積分」單元 16 錄影逐字稿（whisper large-v3-turbo，1:37:00）與講義 `15_講義_Rn 的 Topology(1).pdf` 整理。*
