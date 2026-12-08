---
course: 高等微積分（臺大數學系，101 學年度）
episode: 22
lecture: 單元 22
date: 待補
video: https://youtu.be/UhklQYyloUQ
notes: 講義 `19_講義_Metric Space(1).pdf`（第六章）定理 6.4.5 (iii)、§6.5 完備賦距空間（定義 6.5.1、Remark：Banach space）、§6.6 Baire's Category Theorem（定義 6.6.1、6.6.2、定理 6.6.1、6.6.4、例 1、例 3）pp. 16–23
---

# 第 22 集 · 單元 22：Baire's Category Theorem [▶ 影片](https://youtu.be/UhklQYyloUQ)

← 上一集：[21](21-connected-sets.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[23](23-size-of-sets.md) →

> **課程**：高等微積分（Advanced Calculus），臺大數學系，NTU OCW 101 學年度 — 第 22 集
> **講者**：陳金次教授
> **來源**：YouTube 錄影逐字稿（1:37:30，whisper large-v3-turbo）＋ 講義 `19_講義_Metric Space(1).pdf` pp. 16–23
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【Q&A】` 學生提問與回答
> - `【講義補充】` 講義有、課堂沒講
> - `⚠️ 逐字稿缺字` 字幕聽錯；寫出原字幕和修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：「Baire」聽成「Bear／Bayer／貝爾」，「category」聽成「Kerrigo／Katechic」，「nowhere dense」聽成「no where dance／Normal Dense／Northair Dance」，「dense」聽成「dance／TENSE」，「complete metric space」聽成「Compate Matrix Space／Completed matrix／complementary space」，「Cauchy sequence」聽成「酷出／Kochikunz／coachy sequence」，「Bolzano–Weierstrass」聽成「莫薩諾／Mozano-Werthruss」，「Banach space」聽成「Banard／balance／barnal space」，「Hölder／Minkowski」聽成「header／minkois」，「lemma」聽成「列馬／雷馬／類碼／LEMA」，「有理點」聽成「有力點／游離點」，「無理點」聽成「無力點」，「習題」聽成「席題／CD／CT」。以下一律用正確的字。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 定理 6.4.5 收尾：$A$ 為 closed](#1-定理-645-收尾a-為-closed)
- [2. Complete metric space（複習與例子）](#2-complete-metric-space複習與例子)
- [3. Banach space、Hilbert space（聽聽就好）](#3-banach-spacehilbert-space聽聽就好)
- [4. Nowhere dense 與 Baire 定理的敘述](#4-nowhere-dense-與-baire-定理的敘述)
- [5. 引理（定理 6.6.1）：dense open sets 的可數交](#5-引理定理-661dense-open-sets-的可數交)
- [6. Baire's category theorem](#6-baires-category-theorem)
- [7. 應用 1：無理點不是可數個閉集的聯集](#7-應用-1無理點不是可數個閉集的聯集)
- [8. 應用 2：每點積分若干次為 0 ⇒ $f\equiv0$](#8-應用-2每點積分若干次為-0--fequiv0)
- [9. 一頁速查表](#9-一頁速查表)
- [10. 與後續集數的連結](#10-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 講義 |
|---|---|---|
| open + connected ⇒ path connected（收尾） | [▶ 00:00](https://youtu.be/UhklQYyloUQ?t=0) | 定理 6.4.5 (iii) |
| complete metric space | [▶ 12:34](https://youtu.be/UhklQYyloUQ?t=754) | §6.5 |
| Banach、Hilbert | [▶ 35:22](https://youtu.be/UhklQYyloUQ?t=2122) | Remark |
| nowhere dense、Baire 敘述 | [▶ 40:42](https://youtu.be/UhklQYyloUQ?t=2442) | 定義 6.6.1 |
| dense open sets 的交 | [▶ 45:11](https://youtu.be/UhklQYyloUQ?t=2711) | 定理 6.6.1 |
| Baire 定理 | [▶ 1:04:19](https://youtu.be/UhklQYyloUQ?t=3859) | 定理 6.6.4 |
| 無理點 ≠ 可數閉集聯集 | [▶ 1:08:57](https://youtu.be/UhklQYyloUQ?t=4137) | 例 1 |
| 積分若干次為 0 | [▶ 1:22:23](https://youtu.be/UhklQYyloUQ?t=4943) | 例 3 |

---

## 1. 定理 6.4.5 收尾：$A$ 為 closed

[▶ 00:00](https://youtu.be/UhklQYyloUQ?t=0)

複習：$E\subset\mathbb R^n$ 開連通，取 $\mathbf x\in E$，$A=\{\mathbf y\in E:\mathbf y\text{ 和 }\mathbf x\text{ 可用連續曲線在 }E\text{ 中相連}\}$。上次證了 $A\ne\emptyset$、$A$ open，今天證 $A$ closed。 [▶ 02:14](https://youtu.be/UhklQYyloUQ?t=134)

**證明** [▶ 02:46](https://youtu.be/UhklQYyloUQ?t=166)：

1. 設 $\mathbf z\in E$ 為 $A$ 的 limit point，$B_r(\mathbf z)\cap A-\{\mathbf z\}\ne\emptyset$，$\forall r>0$。
2. $E$ open ⇒ $r$ 夠小時 $B_r(\mathbf z)\subset E$。【口頭】這裡要利用 $E$ open：線段接上去是不是在 $E$ 裡面不知道，但 $r$ 夠小，這個 ball 包含在 $E$ 裡，就沒問題。 [▶ 09:12](https://youtu.be/UhklQYyloUQ?t=552)
3. 取 $\mathbf y\in B_r(\mathbf z)\cap A$，$\mathbf y\ne\mathbf z$。$\mathbf y\in A$ ⇒ 存在連續曲線 $\Gamma\subset E$ 連接 $\mathbf x$ 和 $\mathbf y$。 [▶ 06:52](https://youtu.be/UhklQYyloUQ?t=412)
4. 令 $\Gamma'=\Gamma\cup\overline{\mathbf y\mathbf z}$（紅色曲線接黃色線段）$\subset E$，連接 $\mathbf x$ 和 $\mathbf z$。所以 $\mathbf z\in A$，$A$ closed。 [▶ 08:31](https://youtu.be/UhklQYyloUQ?t=511)
5. $A$ 非空、又開又閉，$E$ 連通 ⇒ $A=E$。 $\square$ [▶ 11:36](https://youtu.be/UhklQYyloUQ?t=696)

> ⚠️ 逐字稿缺字：[▶ 05:11](https://youtu.be/UhklQYyloUQ?t=311) 老師一度以為 $A$、$E$ 符號寫反，確認後說「我原來寫的是對的」。

---

## 2. Complete metric space（複習與例子）

[▶ 12:34](https://youtu.be/UhklQYyloUQ?t=754)

- **極限**：$\lim x_n=x$ 若 $\forall\varepsilon\ \exists N$，$d(x_n,x)<\varepsilon$（$n>N$）——和實數一樣，只是把絕對值換成 $d$。
- **Cauchy sequence**：$\forall\varepsilon\ \exists N$，$d(x_m,x_n)<\varepsilon$（$m,n>N$）。 [▶ 14:23](https://youtu.be/UhklQYyloUQ?t=863)
- $\mathbb R^n$ 中 $\lim x_n$ 存在 ⇔ Cauchy（B–W）。【口頭】證明先證 bounded（$\varepsilon=1$，尾巴被第 $N+1$ 項加 1 控制，前面有窮項），再用 B–W 取收斂子數列把整個數列帶到極限。metric space 沒有 B–W，Cauchy 不一定收斂。 [▶ 16:36](https://youtu.be/UhklQYyloUQ?t=996)

**例（Cauchy 不收斂）** [▶ 20:15](https://youtu.be/UhklQYyloUQ?t=1215)：$X=[0,\infty)$，$f$ 嚴格遞增，$f(0)=0$，$0\le f(x)<1$。定義 $d(x,y)=|f(x)-f(y)|$。給定 $\varepsilon$，取 $x_\varepsilon=f^{-1}(1-\varepsilon)$，$N>x_\varepsilon$；$m,n>N$ 時 $f(m),f(n)\in(1-\varepsilon,1)$，$d(m,n)<\varepsilon$。所以 $\{n\}$ 是 Cauchy，但 $\lim n$ 不存在。 [▶ 24:22](https://youtu.be/UhklQYyloUQ?t=1462)

> ⚠️ 逐字稿缺字：[▶ 22:29](https://youtu.be/UhklQYyloUQ?t=1349) 「$d(x,y)=f^{-1}(x)-f^{-1}(y)$」→ 依講義應為 $|f(x)-f(y)|$（函數值的差）。

**定義 6.5.1** [▶ 27:46](https://youtu.be/UhklQYyloUQ?t=1666)：若 metric space 上的 Cauchy sequence 恆收斂，稱 $(X,d)$ 為 **complete metric space**。

【口頭】[▶ 28:53](https://youtu.be/UhklQYyloUQ?t=1733) 它沒辦法談實數的完備性，就用「Cauchy ⇒ 收斂」來補 metric space 的缺憾，讓它跟實數的性質接近一點。

**例** [▶ 30:45](https://youtu.be/UhklQYyloUQ?t=1845)：

- $[0,1]$ 配 $|x-y|$；$\mathbb R^n$ 配歐氏距離；
- $C[a,b]$ 配 $\|f\|_\infty=\max|f|$——要講到函數列：uniform convergence 的極限也連續，下學期談； [▶ 31:37](https://youtu.be/UhklQYyloUQ?t=1897)
- $\ell^p$（$p\ge1$）：Hölder ⇒ Minkowski（三角不等式）⇒ metric space；它是 complete 要另外證明。 [▶ 33:09](https://youtu.be/UhklQYyloUQ?t=1989)

【講義補充】例：$\mathbb R$ 配孤獨度規是 complete（Cauchy sequence 從某項以後全相同）；$\mathbb Q$ 配 $|x-y|$ 非 complete（有理點列 $\to\sqrt2$ 是 Cauchy，但在 $\mathbb Q$ 中無極限）。定理 6.5.1：$\ell^p$ complete（講義用「前進尋點、後退覓列、草船借箭」證明）。定理 6.5.2：compact ⇒ complete。

---

## 3. Banach space、Hilbert space（聽聽就好）

[▶ 35:22](https://youtu.be/UhklQYyloUQ?t=2122)

【口頭】
- **Banach space**：vector space 上有 norm（放大兩倍 norm 也放大兩倍，比 metric 好一點），在這個 norm 下 complete。Banach space 上沒有角度的概念——習題六有一題要你證明 $\ell^p$（$p\ne2$）沒辦法定義角度。 [▶ 35:57](https://youtu.be/UhklQYyloUQ?t=2157)
- **Hilbert space**（如 $\ell^2$）：有 Cauchy 不等式 $|(\mathbf x,\mathbf y)|\le\|\mathbf x\|_2\|\mathbf y\|_2$，所以 $\left|\frac{(\mathbf x,\mathbf y)}{\|\mathbf x\|\|\mathbf y\|}\right|\le1$，可定義角度 $\theta=\arccos\frac{(\mathbf x,\mathbf y)}{\|\mathbf x\|\|\mathbf y\|}$，有垂直的概念——把歐氏空間推廣到無窮維，這種空間相當好。 [▶ 37:01](https://youtu.be/UhklQYyloUQ?t=2221)
- metric space 更不用說，根本不一定是向量空間；topological space 又把距離打掉，只談鄰域。一直放寬，最好的 space 當然是 $\mathbb R^n$。「姑且談一談，將來你們都會碰到。」 [▶ 38:44](https://youtu.be/UhklQYyloUQ?t=2324)

【講義補充】Banach space 在數學上扮演極其重要的角色，泛函分析（functional analysis）就是討論其上的 linear functional 和 operator。常見的有 $\ell^p$、$C[a,b]$、$L^p[a,b]$（Lebesgue 積分下才 complete，Riesz–Fischer 定理）。

---

## 4. Nowhere dense 與 Baire 定理的敘述

[▶ 40:42](https://youtu.be/UhklQYyloUQ?t=2442)

**定義 6.6.1**：$E\subset X$ 稱為 **nowhere dense**（遍稀疏），若 $\bar E$ 不含任何 open set（open ball）。 [▶ 41:16](https://youtu.be/UhklQYyloUQ?t=2476)

【口頭】有理點是 dense：取 closure 就等於整個區間。nowhere dense 是「處處不 dense」：取 closure 以後一個區間都辦不到——**沒有肉**。

**定義 6.6.2**：$A$ 稱為在 $X$ 中 **dense**（稠密），若 $\bar A=X$。

**Baire's category theorem**（敘述） [▶ 42:22](https://youtu.be/UhklQYyloUQ?t=2542)：$(X,d)$ complete metric space ⇒ $X$ 不能寫成 $\bigcup_{n=1}^\infty E_n$，$E_n$ nowhere dense。

【口頭】[▶ 43:57](https://youtu.be/UhklQYyloUQ?t=2637) complete 就是把它跟實數的特性拉近：Cauchy 都收斂，可以生出許許多多東西出來，所以**裡面料很多**。nowhere dense 是沒有料的，可數個沒料的聯集也不很有料；有料的東西不可能寫成可數個沒料的東西的聯集。

【講義補充】可數個 nowhere dense 集的聯集，Baire 稱為**第一類集**（first category，meager）；非第一類集稱**第二類集**（second category）。Baire 定理：complete metric space 都是第二類集——「在自己先天賦予的拓樸眼光下，自我感覺富有」，知足常樂。René-Louis Baire（1874–1932），法國數學家，年輕時患廣場恐懼症（agoraphobia），35 歲後常發作，50 歲退休，流浪旅店度過餘生。例：$\mathbb Q$ 是第一類集（可數個單點）；$\mathbb R$ 在 $\mathbb R^2$ 中是第一類集（$\bar{\mathbb R}$ 不含 $\mathbb R^2$ 的 ball）；孤獨度規下單點 $\{x\}=B_{1/2}(x)$ 不是 nowhere dense（「明明沒什麼料，它自己卻覺得富有」）。

【講義補充】Remark：$E$ nowhere dense ⇔ 任何 open ball 都和 $\bar E^c$ 相交 ⇔ $O=\bar E^c$ 為 dense open set。

---

## 5. 引理（定理 6.6.1）：dense open sets 的可數交

[▶ 45:11](https://youtu.be/UhklQYyloUQ?t=2711)

**引理**：$(X,d)$ **complete** metric space，$V_n$（$n=1,2,\dots$）為 $X$ 中的 dense open set（$V_n$ open，$\bar V_n=X$），則 $\bigcap_{n=1}^\infty V_n\ne\emptyset$。

【Q&A】[▶ 48:21](https://youtu.be/UhklQYyloUQ?t=2901) 學生提醒老師漏寫 complete；老師：「對，這個不能忘掉，謝謝。」

【講義補充】講義的定理 6.6.1 結論更強：$\bigcap V_n$ dense in $X$（對任意 open $U$，在 $U$ 中找一點）。Remark：「$O_n$ 是 open」不可少——open 表示處處豐滿，「瘦皮猴」雖處處稠密也是枉然。

**想法** [▶ 48:55](https://youtu.be/UhklQYyloUQ?t=2935)：在 $V_1$ 裡隨便找一點 $x_1$，畫半徑 $r_1<1$ 的 ball；$V_2$ dense，這個 ball 裡會有 $V_2$ 的點 $x_2$，再畫更小的 ball（半徑 $<\frac1{2^2}$）；$V_3$ dense，裡面又有一點……得到一個點列，它是 Cauchy sequence，收斂到某一點，那一點就在整個交集裡。

**證明**：

1. 取 $x_1\in V_1$。$V_1$ open ⇒ $\exists r_1<1$，$B_{r_1}(x_1)\subset V_1$。 [▶ 51:08](https://youtu.be/UhklQYyloUQ?t=3068)
2. $V_2$ dense ⇒ $\exists x_2\in B_{r_1}(x_1)\cap V_2$。取 $r_2$ 夠小： [▶ 52:11](https://youtu.be/UhklQYyloUQ?t=3131)
   - $r_2<\frac12\min\{d(x_1,x_2),\ r_1-d(x_1,x_2)\}$（小球不包含 $x_1$，且 closure 在 $B_{r_1}(x_1)$ 裡）；
   - $V_2$ open ⇒ 可取 $r_2$ 使 $B_{r_2}(x_2)\subset V_2$。 [▶ 55:51](https://youtu.be/UhklQYyloUQ?t=3351)
   - 這樣 $r_2<\frac12r_1<\frac12$。
3. $V_3$ dense ⇒ $\exists x_3\in B_{r_2}(x_2)\cap V_3$；取 $r_3<\frac12\min\{d(x_2,x_3),\ r_2-d(x_2,x_3)\}$ 且 $B_{r_3}(x_3)\subset V_3$。依此類推以致無窮。 [▶ 56:59](https://youtu.be/UhklQYyloUQ?t=3419)
4. 得到開球 $B_{r_n}(x_n)$ 滿足： [▶ 1:00:47](https://youtu.be/UhklQYyloUQ?t=3647)
   - (i) $B_{r_n}(x_n)\subset V_n$；
   - (ii) $\overline{B_{r_{n+1}}(x_{n+1})}\subset B_{r_n}(x_n)$（紅球取 closure 還在黃球裡）；
   - (iii) $r_n<\frac1{2^{n-1}}$。
5. $x_{n+1}\in B_{r_n}(x_n)$ ⇒ $d(x_n,x_{n+1})<r_n<\frac1{2^{n-1}}$，$\sum\frac1{2^{n-1}}<\infty$ ⇒ $\{x_n\}$ 為 Cauchy sequence（第 14 集例 2）。 [▶ 1:02:32](https://youtu.be/UhklQYyloUQ?t=3752)
6. $X$ complete ⇒ $\exists x\in X$，$x_n\to x$。 [▶ 1:03:11](https://youtu.be/UhklQYyloUQ?t=3791)
7. $\{x_n,x_{n+1},\dots\}\subset B_{r_n}(x_n)$ ⇒ $x\in\overline{B_{r_{n+1}}(x_{n+1})}\subset B_{r_n}(x_n)\subset V_n$，$\forall n$。所以 $x\in\bigcap V_n\ne\emptyset$。 $\square$ [▶ 1:03:49](https://youtu.be/UhklQYyloUQ?t=3829)

> 以下**不是逐字稿內容**：第 7 步用「$\{x_m\}_{m\ge n+1}\subset B_{r_{n+1}}(x_{n+1})$，極限在它的 closure 裡」；而 (ii) 保證 closure 仍在 $B_{r_n}(x_n)\subset V_n$ 裡。$r_{n+1}<\frac12(r_n-d(x_n,x_{n+1}))$ 正是為了讓 closure 留在上一個球內。

---

## 6. Baire's category theorem

[▶ 1:04:19](https://youtu.be/UhklQYyloUQ?t=3859)

**定理 6.6.4（Baire's category theorem）**：$(X,d)$ complete metric space ⇒ $X\ne\bigcup_{n=1}^\infty E_n$，$E_n$ nowhere dense。

**證明** [▶ 1:05:19](https://youtu.be/UhklQYyloUQ?t=3919)：若 $X=\bigcup E_n$，則 $X=\bigcup\bar E_n$。取補集：
$$
\emptyset=\bigcap_{n=1}^\infty\bar E_n^c .
$$
令 $V_n=\bar E_n^c$。$\bar E_n$ closed ⇒ $V_n$ open；$E_n$ nowhere dense（$\bar E_n$ 不含任何 open ball）⇒ $V_n$ dense。依引理 $\bigcap V_n\ne\emptyset$，矛盾。 $\square$ [▶ 1:07:27](https://youtu.be/UhklQYyloUQ?t=4047)

> 以下**不是逐字稿內容**：$V_n$ dense：任一 open ball $B$ 若和 $V_n$ 不相交，則 $B\subset\bar E_n$，與 nowhere dense 矛盾；所以每個 ball 都碰到 $V_n$，$\bar V_n=X$。

---

## 7. 應用 1：無理點不是可數個閉集的聯集

[▶ 1:08:57](https://youtu.be/UhklQYyloUQ?t=4137)

【Q&A】[▶ 1:08:57](https://youtu.be/UhklQYyloUQ?t=4137) 有同學問習題：每個有理點畫一個小 open interval（總長 $\to0$），取交集是不是等於有理點？老師：**不是**等於有理點。論述和 Baire 有點類似，用 Baire category 去看就很簡單。

**例 1（習題六）**：$A$ = $[0,1]$ 中的無理點集，則 $A\ne\bigcup_{n=1}^\infty F_n$，$F_n$ closed。 [▶ 1:09:27](https://youtu.be/UhklQYyloUQ?t=4167)

**證明** [▶ 1:10:41](https://youtu.be/UhklQYyloUQ?t=4241)：

1. 若 $A=\bigcup F_n$，$F_n$ closed：$\bar F_n=F_n\subset A$ 只含無理點，**沒有包含任何 interval**（區間裡一定有有理點）⇒ $F_n$ nowhere dense。
2. 有理點 $\{r_1,r_2,\dots\}$，每個單點 $\{r_i\}$ 也是 nowhere dense。 [▶ 1:13:28](https://youtu.be/UhklQYyloUQ?t=4408)
3. $[0,1]=\bigcup F_n\cup\bigcup\{r_i\}$ = 可數個 nowhere dense 集的聯集。但 $[0,1]$ 是 complete metric space，違背 Baire 定理。 $\square$ [▶ 1:13:58](https://youtu.be/UhklQYyloUQ?t=4438)

**習題四的那題** [▶ 1:15:15](https://youtu.be/UhklQYyloUQ?t=4515)：$\{r_1,r_2,\dots\}$ 為 $[0,1]$ 中的有理點，
$$
B_\varepsilon=\bigcup_n\left(r_n-\frac\varepsilon{2^n},\ r_n+\frac\varepsilon{2^n}\right),\qquad B=\bigcap_{\varepsilon>0}B_\varepsilon .
$$
問 $B=\mathbb Q\cap[0,1]$？

1. $B_\varepsilon$ 隨 $\varepsilon$ 遞減，取 $\varepsilon_k\to0$，$B=\bigcap_kB_{\varepsilon_k}$。 [▶ 1:19:33](https://youtu.be/UhklQYyloUQ?t=4773)
2. 若 $B=\mathbb Q\cap[0,1]$，取補集：無理點 $A=B^c=\bigcup_kB_{\varepsilon_k}^c$；$B_{\varepsilon_k}$ open ⇒ $B_{\varepsilon_k}^c$ closed。無理點 = 可數個閉集的聯集，和例 1 矛盾。所以 $B\ne\mathbb Q$。 [▶ 1:20:45](https://youtu.be/UhklQYyloUQ?t=4845)

> 以下**不是逐字稿內容**：補集要在 $[0,1]$ 中取（$B_{\varepsilon_k}^c\cap[0,1]$ 仍是閉集）。講義另用測度說明 $m(B)=0$，所以 $B$ 不含區間、為遍分離。

【講義補充】例 2：不存在 $f:[0,1]\to\mathbb R$ 在有理點連續、在無理點不連續（對照習題四：$f(\frac qp)=\frac1p$ 在無理點連續、有理點不連續）。理由：振幅 $j(x)=\lim_{\delta\to0}\omega_\delta(x)$，$F_n=\{j\ge\frac1n\}$ closed，不連續點集 $=\bigcup F_n$；若它等於無理點，與例 1 矛盾。

---

## 8. 應用 2：每點積分若干次為 0 ⇒ $f\equiv0$

[▶ 1:22:23](https://youtu.be/UhklQYyloUQ?t=4943)

$f$ 在 $[a,b]$ 連續，$f_1(x)=\int_a^xf(t)\,dt$，$f_2(x)=\int_a^xf_1(t)\,dt$，……，$f_n(x)=\int_a^xf_{n-1}(t)\,dt$。

【口頭】簡單情形：若 $f_n\equiv0$ on $[a,b]$，一直求導下去就得 $f\equiv0$。Baire 定理常見的典型應用是：**不是**某個 $f_n$ 全部等於 0，而是**每一點**有一個 $n$（和 $x$ 有關）。 [▶ 1:23:27](https://youtu.be/UhklQYyloUQ?t=5007)

**例 3**：若 $\forall x\in[a,b]$，$\exists n=n(x)$ 使 $f_n(x)=0$，則 $f\equiv0$ on $[a,b]$。 [▶ 1:24:41](https://youtu.be/UhklQYyloUQ?t=5081)

**證明**：

1. 令 $E_n=\{x\in[a,b]:f_n(x)=0\}$。$f_n$ 連續 ⇒ 零點集 $E_n$ closed。依假設 $[a,b]=\bigcup E_n$。 [▶ 1:25:15](https://youtu.be/UhklQYyloUQ?t=5115)
2. $[a,b]$ complete，是有料的，不可能每個 $E_n$ 都沒料：依 Baire 定理，存在 $n$ 使 $E_n$ 不是 nowhere dense，即 $\bar E_n=E_n$ 包含某個開區間 $(\alpha,\beta)$。 [▶ 1:26:55](https://youtu.be/UhklQYyloUQ?t=5215)
3. $f_n\equiv0$ on $(\alpha,\beta)$，求導 $n$ 次 ⇒ $f\equiv0$ on $(\alpha,\beta)$。 [▶ 1:28:30](https://youtu.be/UhklQYyloUQ?t=5310)
4. 在剩下的區間重複上述論證，又可以找到一個開區間使 $f=0$；依此類推以致無窮，得可數個互斥開區間，聯集記為 $V$（open），$f\equiv0$ on $V$。 [▶ 1:29:00](https://youtu.be/UhklQYyloUQ?t=5340)
5. $V$ 在 $[a,b]$ 中 dense；$f$ 連續 ⇒ 端點可以 pass limit ⇒ $f\equiv0$ on $[a,b]$。 $\square$ [▶ 1:32:27](https://youtu.be/UhklQYyloUQ?t=5547)

【講義補充】第 4–5 步：把 $I_1$ 盡量取大；令 $E=[a,b]-\bigcup I_n$，$E$ closed 且不含任何區間（否則可以在那個區間繼續挖），所以 $E$ nowhere dense，$\bigcup I_n$ 在 $[a,b]$ 上稠密。

> ⚠️ 待確認：「在剩下的區間重複、以致無窮後 $V$ dense」的嚴格論證課堂只口述；講義用「剩下的 $E$ 若含區間就再挖」說明。嚴格說需要對 $E$ 的每個子區間（也是 complete）再用一次 Baire 定理。

**習題預告** [▶ 1:33:28](https://youtu.be/UhklQYyloUQ?t=5608)：

- $f^{(n+1)}\equiv0$ on $(a,b)$ ⇒ $f$ 頂多 $n$ 次多項式（簡單）。
- 若 $f$ 在 $[a,b]$ 無窮可導，且 $\forall x\ \exists n=n(x)$ 使 $f^{(n)}(x)=0$，問 $f$ 是否為多項式？【口頭】仿照剛才去做，但比較麻煩：剛才只要拼「等於 0」，現在要把不同區間上的多項式接起來。留著大家試試看。 [▶ 1:36:08](https://youtu.be/UhklQYyloUQ?t=5768)

---

## 9. 一頁速查表

- **complete**：Cauchy 都收斂。$[0,1]$、$\mathbb R^n$、$C[a,b]$、$\ell^p$、孤獨度規 $\mathbb R$ 是；$\mathbb Q$、$d=|f(x)-f(y)|$（$f$ 有界遞增）的 $[0,\infty)$ 不是。
- **Banach** = complete normed vector space（無角度）；**Hilbert** = 有內積（$\arccos\frac{(\mathbf x,\mathbf y)}{\|\mathbf x\|\|\mathbf y\|}$）。
- **nowhere dense**：$\bar E$ 不含 open ball（沒有肉）⇔ $\bar E^c$ 是 dense open set。
- **引理**：complete + $V_n$ dense open ⇒ $\bigcap V_n\ne\emptyset$。關鍵：球套 $\overline{B_{r_{n+1}}(x_{n+1})}\subset B_{r_n}(x_n)\cap V_{n+1}$，$r_n<2^{1-n}$，中心 Cauchy → 極限在每個 $V_n$ 中。
- **Baire**：complete ⇒ $X\ne\bigcup E_n$（$E_n$ nowhere dense）。取補集 $V_n=\bar E_n^c$ 用引理。
- **無理點 ≠ $\bigcup F_n$（$F_n$ closed）**：$F_n$ 只含無理點 ⇒ nowhere dense；加上可數個有理單點 ⇒ $[0,1]$ 為第一類集，矛盾。所以 $\bigcap_\varepsilon\bigcup(r_n\pm\frac\varepsilon{2^n})\ne\mathbb Q$。
- **每點某次積分為 0 ⇒ $f\equiv0$**：$E_n=\{f_n=0\}$ closed，Baire 給一個含區間，求導得 $f=0$；重複，零區間 dense，連續推到全區間。

---

## 10. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 集合「大小」的不同觀點（可數、測度、類別） | 第 23 集 集合的大小 |
| 振幅、連續點集 | 第 24 集起 連續函數諸性質 |
| 處處不可導的連續函數（講義用 Baire 證存在） | 第 23 集起 |
| $C[a,b]$ complete、uniform convergence | 第 54 集起 函數列 |

---

## 附：本集一句話總結

> **complete metric space「料很多」：它不能寫成可數個 nowhere dense（沒有肉）集合的聯集——證法是在可數個 dense open set 裡用越縮越小的球套逼出一個 Cauchy 點列；由此可知無理點不是可數個閉集的聯集，「每點某次積分為 0」的連續函數只能是 0。**

---

## ⚠️ 待確認清單

1. [▶ 1:29:00](https://youtu.be/UhklQYyloUQ?t=5340) 例 3「重複以致無窮，零區間 dense」的嚴格論證課堂只口述。
2. 上課日期：逐字稿和講義都沒寫。

---

*筆記依據陳金次教授「高等微積分」單元 22 錄影逐字稿（whisper large-v3-turbo，1:37:30）與講義 `19_講義_Metric Space(1).pdf` 整理。*
