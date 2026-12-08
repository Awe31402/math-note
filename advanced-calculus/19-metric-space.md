---
course: 高等微積分（臺大數學系，101 學年度）
episode: 19
lecture: 單元 19
date: 待補
video: https://youtu.be/1M8u080FEW0
notes: 講義 `19_講義_Metric Space(1).pdf`（第六章 賦距空間）§6.1 例 5–7、§6.2 開閉諸集（定義 6.2.1–6.2.10、定理 6.2.1–6.2.4）、§6.3 定義 6.3.1–6.3.3、定理 6.3.2、Remark、「Compact ⇒ Sequentially compact」 pp. 3–10
---

# 第 19 集 · 單元 19：Metric Space [▶ 影片](https://youtu.be/1M8u080FEW0)

← 上一集：[18](18-sequentially-compact-set.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[20](20-compact-iff-sequentially-compact.md) →

> **課程**：高等微積分（Advanced Calculus），臺大數學系，NTU OCW 101 學年度 — 第 19 集
> **講者**：陳金次教授
> **來源**：YouTube 錄影逐字稿（1:42:20，whisper large-v3-turbo）＋ 講義 `19_講義_Metric Space(1).pdf` pp. 3–10
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【Q&A】` 學生提問與回答
> - `【講義補充】` 講義有、課堂沒講
> - `⚠️ 逐字稿缺字` 字幕聽錯；寫出原字幕和修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：「Hilbert space」聽成「heable space」，「Cauchy 不等式」聽成「學化是不等式／虛化值不等式」，「Minkowski」聽成「minkovic／明科伊斯／Minkois」，「Hölder」聽成「Hodya／Hodeo／輝瑞」，「metric space」聽成「matric space／Makerate／Mage Space」，「Cauchy sequence」聽成「Cock sequence／Cogitian／corsi sequence」，「Banach space」聽成「balance space／Banao space／baland space」，「interior」聽成「インテリ」，「intersection」聽成「interception／indecision」，「compact」聽成「Compat／看配」，「open covering」聽成「open carbon／open common」，「Bolzano–Weierstrass」聽成「Bosano-Wesos／Bosano-Webster」。以下一律用正確的字。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. $\ell^2$、$\ell^p$ 與 Minkowski、Hölder 不等式](#1-ell2ellp-與-minkowskihölder-不等式)
- [2. $p$-norm 的單位圓、$C[a,b]$](#2-p-norm-的單位圓cab)
- [3. Metric space 中的開集、閉集](#3-metric-space-中的開集閉集)
- [4. Limit point、極限、Cauchy sequence](#4-limit-point極限cauchy-sequence)
- [5. Complete metric space、Banach space](#5-complete-metric-spacebanach-space)
- [6. Metric space 中的 compact](#6-metric-space-中的-compact)
- [7. Sequentially compact 與孤獨世界](#7-sequentially-compact-與孤獨世界)
- [8. Compact ⇒ sequentially compact（開頭）](#8-compact--sequentially-compact開頭)
- [9. 一頁速查表](#9-一頁速查表)
- [10. 與後續集數的連結](#10-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 講義 |
|---|---|---|
| $\ell^2$、$\ell^p$ | [▶ 00:00](https://youtu.be/1M8u080FEW0?t=0) | §6.1 例 5–6 |
| 德國的學術氛圍（插話） | [▶ 09:53](https://youtu.be/1M8u080FEW0?t=593) | — |
| $p$-norm 單位圓、$C[a,b]$ | [▶ 17:15](https://youtu.be/1M8u080FEW0?t=1035) | 例 7、Figure 6.3 |
| 開集、閉集 | [▶ 25:42](https://youtu.be/1M8u080FEW0?t=1542) | §6.2 |
| 極限、Cauchy | [▶ 46:12](https://youtu.be/1M8u080FEW0?t=2772) | 定義 6.2.6 |
| complete、Banach | [▶ 1:01:40](https://youtu.be/1M8u080FEW0?t=3700) | p. 3 |
| compact、閉子集 | [▶ 1:09:23](https://youtu.be/1M8u080FEW0?t=4163) | 定理 6.3.2 |
| sequentially compact | [▶ 1:28:21](https://youtu.be/1M8u080FEW0?t=5301) | 定義 6.3.3 |
| compact ⇒ seq. compact | [▶ 1:37:48](https://youtu.be/1M8u080FEW0?t=5868) | p. 9 |

---

## 1. $\ell^2$、$\ell^p$ 與 Minkowski、Hölder 不等式

[▶ 00:00](https://youtu.be/1M8u080FEW0?t=0)

**$\ell^2$**：$\ell^2=\{\mathbf x=(x_1,x_2,\dots):\sum x_i^2<\infty\}$，$\|\mathbf x\|_2=\left(\sum x_i^2\right)^{1/2}$，$d(\mathbf x,\mathbf y)=\|\mathbf x-\mathbf y\|_2$。

【口頭】這是無窮維的歐氏空間，上面還有垂直的概念，可以定義內積 $(\mathbf x,\mathbf y)=\sum x_iy_i$，所以是 Hilbert space。三角不等式 $\|\mathbf x-\mathbf y\|_2\le\|\mathbf x-\mathbf z\|_2+\|\mathbf z-\mathbf y\|_2$ 由 Cauchy 不等式得到，自己 check。 [▶ 01:42](https://youtu.be/1M8u080FEW0?t=102)

**$\ell^p$**（$p\ge1$） [▶ 03:33](https://youtu.be/1M8u080FEW0?t=213)：$\ell^p=\{\mathbf x:\sum|x_i|^p<\infty\}$，$\|\mathbf x\|_p=\left(\sum|x_i|^p\right)^{1/p}$。

- 【口頭】這個空間已經沒有垂直的概念，沒辦法定義內積：$\sum|x_i|^p$ 收斂，$\sum x_iy_i$ 未必收斂。$\ell^2$ 中有 Cauchy 不等式 $|\mathbf x\cdot\mathbf y|\le\|\mathbf x\|\|\mathbf y\|$ 保證收斂。 [▶ 05:20](https://youtu.be/1M8u080FEW0?t=320)
- 三角不等式（$p\ge1$）叫 **Minkowski 不等式**：$\|\mathbf x+\mathbf y\|_p\le\|\mathbf x\|_p+\|\mathbf y\|_p$。它由 **Hölder 不等式**而得： [▶ 06:25](https://youtu.be/1M8u080FEW0?t=385)
$$
\left|\sum a_ib_i\right|\le\left(\sum|a_i|^p\right)^{1/p}\left(\sum|b_i|^q\right)^{1/q},\qquad\frac1p+\frac1q=1,\ p,q\ge1 .
$$
- $p=q=2$ 就是 Cauchy 不等式。 [▶ 09:19](https://youtu.be/1M8u080FEW0?t=559)
- 【口頭】Hölder 的 ö 是德文，平常唸 Hodeo（逐字稿音譯），我們不大習慣。這兩個不等式等講到凸函數時再證，先接受。 [▶ 08:09](https://youtu.be/1M8u080FEW0?t=489)

【口頭】[▶ 09:53](https://youtu.be/1M8u080FEW0?t=593) Minkowski 是 Einstein 的老師。二次大戰前的德國人才輩出：從 Gauss、Riemann、Dedekind 一代代，有氛圍、人才互相激盪。納粹出現後氛圍不見、人才消散；文革十年也是一樣——政治激情有時像洪水猛獸。

【口頭】[▶ 12:00](https://youtu.be/1M8u080FEW0?t=720) 系也有系的氛圍。數學系學生不大上課不是好事，把不上課當傳統更糟。Gödel 22 歲去聽 Hilbert 的演講，一頭栽進去，25 歲提出不完備定理——年輕很可貴。讀書不要閉門造車：想不通時走出去看看天、看看樹，或跟同學討論，說不定靈光就出來了。留學要去人才匯聚的地方（像以前的 Göttingen、Berlin）；老師一位親戚去了 Mississippi State，一片平原看不到山海，晚上開車常撞到老鼠烏龜，「要留就不如留在台大讀書」。 [▶ 15:38](https://youtu.be/1M8u080FEW0?t=938)

---

## 2. $p$-norm 的單位圓、$C[a,b]$

[▶ 17:15](https://youtu.be/1M8u080FEW0?t=1035)

**$\mathbb R^2$ 上的 $p$-norm**：$\|(x,y)\|_p=(|x|^p+|y|^p)^{1/p}$，單位圓 $|x|^p+|y|^p=1$： [▶ 18:31](https://youtu.be/1M8u080FEW0?t=1111)

- $p=1$：菱形（$|x|+|y|=1$）；
- $p=2$：圓；
- $p=4$：比圓胖；
- $p=\infty$：正方形（$\max\{|x|,|y|\}=1$）。

【口頭】從 $p=1$ 的菱形慢慢張開，$p=2$ 是圓，然後變胖，$p\to\infty$ 變成正方形。 [▶ 20:09](https://youtu.be/1M8u080FEW0?t=1209)

**$C[a,b]$**（講義例 7） [▶ 21:09](https://youtu.be/1M8u080FEW0?t=1269)：$C[a,b]=\{f:[a,b]\to\mathbb R\text{ 連續}\}$，$\|f\|_\infty=\max_{a\le x\le b}|f(x)|$，$d(f,g)=\|f-g\|_\infty$。

【口頭】[▶ 23:06](https://youtu.be/1M8u080FEW0?t=1386) 為什麼記成 $\infty$？離散的情形 $(|x|^p+|y|^p)^{1/p}\to\max\{|x|,|y|\}$（$p\to\infty$）；連續的情形
$$
\left(\int_a^b|f(x)|^p\,dx\right)^{1/p}\to\max_{a\le x\le b}|f(x)|\qquad(p\to\infty)
$$
「好像是習題裡面的問題」（習題四第 17 題）。所以把它叫做 $\|f\|_\infty$。 [▶ 24:38](https://youtu.be/1M8u080FEW0?t=1478)

> ⚠️ 逐字稿缺字：[▶ 24:38](https://youtu.be/1M8u080FEW0?t=1478) 積分式聽不清（「F 的 P 次方 1 over P」），依習題四第 17(b) 題補。

【講義補充】$\ell^2$ 可看做無窮維歐氏空間，其上仍有垂直的概念，可定義向量夾角，一般稱做 Hilbert space。$p\ne2$ 時 $\ell^p$ 上無法定義夾角，$C[a,b]$ 亦復如此，這類向量空間一般稱做 Banach space。

---

## 3. Metric space 中的開集、閉集

[▶ 25:42](https://youtu.be/1M8u080FEW0?t=1542)

設 $(X,d)$ 為 metric space。

**開球、閉球** [▶ 26:12](https://youtu.be/1M8u080FEW0?t=1572)：$B_r(a)=\{x\in X:d(x,a)<r\}$；$C_r(a)=\{x\in X:d(x,a)\le r\}$（多一個等號）。

**定義 6.2.1**：$A\subset X$ 稱為 open，若 $\forall a\in A$，$\exists r>0$ 使 $B_r(a)\subset A$。 [▶ 27:57](https://youtu.be/1M8u080FEW0?t=1677)

**例：$B_r(a)$ 是 open** [▶ 28:36](https://youtu.be/1M8u080FEW0?t=1716)：$b\in B_r(a)$，取 $\delta=\frac12(r-d(b,a))$（這段距離的一半），則 $B_\delta(b)\subset B_r(a)$。

**定義 6.2.2**：$F\subset X$ 稱為 closed，若 $F^c$ 為 open。

**例：$C_r(a)$ 是 closed** [▶ 31:39](https://youtu.be/1M8u080FEW0?t=1899)：$x\in C_r(a)^c$，即 $d(x,a)>r$。取 $\delta=\frac12(d(x,a)-r)$，則 $B_\delta(x)\subset C_r(a)^c$。

> 以下**不是逐字稿內容**：兩個例子的包含關係都用三角不等式：$y\in B_\delta(b)$ ⇒ $d(y,a)\le d(y,b)+d(b,a)<\delta+d(b,a)<r$；$y\in B_\delta(x)$ ⇒ $d(y,a)\ge d(x,a)-d(x,y)>d(x,a)-\delta>r$。

> ⚠️ 逐字稿缺字：[▶ 33:13](https://youtu.be/1M8u080FEW0?t=1993) 「則 $B_r(x)$ 包含在 …」→ 應為 $B_\delta(x)$。

**定義 6.2.3–6.2.4（內點、內集）** [▶ 34:26](https://youtu.be/1M8u080FEW0?t=2066)：$x\in A$ 稱為內點，若 $\exists r>0$，$B_r(x)\subset A$；$A^\circ=\{x:x\text{ 為 }A\text{ 的內點}\}$。

**定理 6.2.3–6.2.4** [▶ 38:41](https://youtu.be/1M8u080FEW0?t=2321)：任意開集的聯集為開集，有窮個開集的交集為開集；任意閉集的交集為閉集，有窮個閉集的聯集為閉集。

【Q&A】[▶ 39:22](https://youtu.be/1M8u080FEW0?t=2362) 黑板上「任意閉集的交集」和「有窮」寫混了，學生提醒；老師改成：閉集是任意交集、有窮聯集。「這跟 $\mathbb R^n$ 的做法完全一樣，這裡不再浪費時間。」

**定義（closure，課堂版）** [▶ 41:34](https://youtu.be/1M8u080FEW0?t=2494)：
$$
\bar A=\bigcap\{F:F\text{ closed},\ F\supset A\}
$$
（所有包含 $A$ 的閉集的交集）。【口頭】和 $\mathbb R^n$ 中的做法（$A\cup A'$）有點不同，兩者等價；這裡還沒講 limit point，所以先用這個。

【講義補充】講義定義 6.2.8 用 $\bar A=A\cup A'$，並在 Remark 說兩個定義等價、留作習題；定義 6.2.9 boundary $\partial A=\bar A-A^\circ$；定義 6.2.10 perfect $A=A'$。例：$\mathbb R$ 配孤獨度規，任意 $A\subset\mathbb R$ 都有 $A'=\emptyset$（closed），且 $B_r(x)=\{x\}\subset A$（$r\le1$，open）——每個集合都又開又閉。

---

## 4. Limit point、極限、Cauchy sequence

[▶ 42:34](https://youtu.be/1M8u080FEW0?t=2554)

**定義 6.2.5（limit point）**：$x\in X$ 稱為 $A$ 的 limit point，若 $B_r(x)\cap A-\{x\}\ne\emptyset$，$\forall r>0$。$A'$ = 所有 limit point 的集合（derived set）。 [▶ 44:34](https://youtu.be/1M8u080FEW0?t=2674)

**定理 6.2.1**：$A'$ closed。【口頭】去看 $\mathbb R^n$ 那個證明——投桃報李。 [▶ 45:04](https://youtu.be/1M8u080FEW0?t=2704)

【口頭】[▶ 46:12](https://youtu.be/1M8u080FEW0?t=2772) 很多概念是把 $\mathbb R^n$ 的性質引過來；但 metric space 已經沒有實數的完備性，要把完備性拿掉以後還剩下的那些性質找出來。

**定義 6.2.6（極限）** [▶ 46:48](https://youtu.be/1M8u080FEW0?t=2808)：$\{x_n\}\subset X$，$\lim x_n=x\in X$，若 $\forall\varepsilon>0\ \exists N$，$d(x_n,x)<\varepsilon$ 當 $n>N$。

**Cauchy sequence** [▶ 47:53](https://youtu.be/1M8u080FEW0?t=2873)：$\forall\varepsilon>0\ \exists N$，$d(x_m,x_n)<\varepsilon$ 當 $m,n>N$。

**複習：$\mathbb R$ 中 Cauchy ⇒ 收斂，哪一步用到完備性** [▶ 49:23](https://youtu.be/1M8u080FEW0?t=2963)：

1. **有界**（只牽涉極限的定義，和 $\mathbb R^n$ 無關）：對 $\varepsilon=1$，$\exists N$，$|x_m-x_{N+1}|<1$（$m>N$），$|x_m|<|x_{N+1}|+1$；取 $M=\max\{|x_1|,\dots,|x_N|,|x_{N+1}|+1\}$，$|x_n|\le M$。 [▶ 50:28](https://youtu.be/1M8u080FEW0?t=3028)
   - 【Q&A】[▶ 53:09](https://youtu.be/1M8u080FEW0?t=3189) 學生問：這裡不需要等號吧？老師：$x_1$ 到 $x_N$ 可能剛好是最大值，等號可能發生。
2. **收斂**：B–W 給收斂子數列 $x_{n_k}\to x$；$\forall\varepsilon$，$\exists N_1$（$|x_{n_k}-x|<\frac\varepsilon2$，$k>N_1$）、$N_2$（Cauchy，$\frac\varepsilon2$），$N=\max\{N_1,N_2\}$，取 $n_k>N$： [▶ 54:11](https://youtu.be/1M8u080FEW0?t=3251)
$$
|x_n-x|\le|x_n-x_{n_k}|+|x_{n_k}-x|<\frac\varepsilon2+\frac\varepsilon2=\varepsilon .
$$
   用到 B–W——$\mathbb R$ 中特有，來自實數完備性。 [▶ 58:15](https://youtu.be/1M8u080FEW0?t=3495)

【口頭】[▶ 59:15](https://youtu.be/1M8u080FEW0?t=3555) metric space 沒有完備性，也沒有 B–W，所以 **Cauchy 不一定收斂**。（如果硬把 B–W property 加進去，那就對了，現在不談。）例（第 14 集）：$\mathbb R$ 上用一個有界遞增函數（如 $\arctan$）的函數值差定距離，$x_n=n$ 是 Cauchy，但 $\lim x_n$ 不存在。 [▶ 59:52](https://youtu.be/1M8u080FEW0?t=3592)

---

## 5. Complete metric space、Banach space

[▶ 1:01:40](https://youtu.be/1M8u080FEW0?t=3700)

**定義**：若一個 metric space 中的 Cauchy sequence 都收斂，稱為 **complete metric space**。【口頭】這種 metric space 很好。

**例** [▶ 1:02:10](https://youtu.be/1M8u080FEW0?t=3730)：

- $\mathbb R^n$ 配歐氏距離；
- $\ell^2$、$\ell^p$——【口頭】這是有名的定理，暫時沒辦法證；
- $C[a,b]$ 配 $\|\cdot\|_\infty$——【口頭】要等講 sequence of functions：連續函數列 uniformly converge 到某個函數，那個函數一定連續。大概下學期才談，高微裡大概不去證。 [▶ 1:03:52](https://youtu.be/1M8u080FEW0?t=3832)

**Banach space** [▶ 1:04:22](https://youtu.be/1M8u080FEW0?t=3862)：complete normed linear space。條件：

1. 它是 vector space；
2. 上面有 **norm** $\|\cdot\|$：
   - $\|\mathbf x\|\ge0$，$\|\mathbf x\|=0$ ⇔ $\mathbf x=\mathbf 0$；
   - $\|\alpha\mathbf x\|=|\alpha|\|\mathbf x\|$（放大 $\alpha$ 倍，norm 也放大 $|\alpha|$ 倍）；
   - 三角不等式 $\|\mathbf x+\mathbf y\|\le\|\mathbf x\|+\|\mathbf y\|$；
3. 在 $d(\mathbf x,\mathbf y)=\|\mathbf x-\mathbf y\|$ 下是 complete。

【口頭】[▶ 1:06:03](https://youtu.be/1M8u080FEW0?t=3963) 「姑且聽之，不要背」，學數學多多少少會聽到。norm 比 metric 強一點：多了 $\|\alpha\mathbf x\|=|\alpha|\|\mathbf x\|$ 這個線性的性質。Hilbert space 是有內積的；Banach space 把 $\mathbb R^n$ 推廣到無窮維，上面沒辦法定義內積，但 Cauchy sequence 仍收斂。 [▶ 1:08:52](https://youtu.be/1M8u080FEW0?t=4132)

> ⚠️ 逐字稿缺字：[▶ 1:07:41](https://youtu.be/1M8u080FEW0?t=4061) 黑板先寫「$\mathbf x=0$」，學生提醒後改為「⇔ $\mathbf x=\mathbf 0$」（if and only if）。

---

## 6. Metric space 中的 compact

[▶ 1:09:23](https://youtu.be/1M8u080FEW0?t=4163)

**定義 6.3.1–6.3.2**：$A\subset X$，$\mathcal F$ 為一族開集，$\forall x\in A\ \exists V\in\mathcal F$，$x\in V$，稱 $\mathcal F$ 覆蓋 $A$。$A$ 稱為 compact，若任意 open covering 都有 finite subcovering。【口頭】定義和 $\mathbb R^n$ 完全一樣。 [▶ 1:10:48](https://youtu.be/1M8u080FEW0?t=4248)

【口頭】[▶ 1:13:07](https://youtu.be/1M8u080FEW0?t=4387) compact 不容易 check，所以上次介紹 sequentially compact。metric space 中兩者都 ⇒ bounded and closed，但回不去，兩者是否一樣目前不清楚。主要工作就是證明它們在 metric space 中一樣。先介紹 compact set 的一些特性。

**定理 6.3.2（compact 集的閉子集是 compact）** [▶ 1:13:37](https://youtu.be/1M8u080FEW0?t=4417)：$A$ compact，$F\subset A$ closed ⇒ $F$ compact。

**證明** [▶ 1:15:46](https://youtu.be/1M8u080FEW0?t=4546)：

1. 給定 $F$ 上的 open covering $\mathcal F$。$F$ closed ⇒ $F^c$ open。
2. $\mathcal F\cup\{F^c\}$ 為 $A$ 上的 open covering：$\mathcal F$ 蓋住 $F$，$F^c$（黃色）蓋住其餘部分。
3. $A$ compact ⇒ 存在 finite subcovering $V_1,\dots,V_n,F^c$ 蓋住 $A$。
4. 把 $F^c$ 拿掉，$V_1,\dots,V_n\in\mathcal F$ 就蓋住 $F$（$F^c$ 和 $F$ 不相交）。故 $F$ compact。 $\square$ [▶ 1:18:02](https://youtu.be/1M8u080FEW0?t=4682)

【講義補充】$K^c$ 不能缺席，否則無法保證一定蓋住 $A$。

**compact ⇒ bounded and closed**：copy $\mathbb R^n$ 中的論述（純 topology）。 [▶ 1:20:15](https://youtu.be/1M8u080FEW0?t=4815)

**Remark：metric space 中 bounded and closed ⇏ compact** [▶ 1:20:45](https://youtu.be/1M8u080FEW0?t=4845)：

- **例 1（孤獨世界）**：$X=\mathbb R$，$d(x,y)=1$（$x\ne y$）。[▶ 1:21:33](https://youtu.be/1M8u080FEW0?t=4893)
  - bounded：$X\subset B_2(0)$（任兩點距離了不起 1）。
  - closed：$r<1$ 時 $B_r(x)=\{x\}$，$B_r(x)\cap X-\{x\}=\emptyset$，沒有 limit point，當然 closed。 [▶ 1:23:39](https://youtu.be/1M8u080FEW0?t=5019)
  - 非 compact：$\mathcal F=\{B_{1/2}(x):x\in\mathbb R\}$，每個球只含自己一點，一點都不能丟，沒有 finite subcovering。 [▶ 1:25:43](https://youtu.be/1M8u080FEW0?t=5143)
- **例 2**：$\ell^2$ 中的閉單位球（上次習題）。**例 3**：$C[0,1]$ 中的閉單位球也一樣。 [▶ 1:27:50](https://youtu.be/1M8u080FEW0?t=5270)

【口頭】[▶ 1:27:18](https://youtu.be/1M8u080FEW0?t=5238) $\mathbb R^n$ 中 bounded and closed ⇒ compact 靠的是 B–W 定理幫忙；metric space 沒有 B–W。

【講義補充】例 2 的另一個證法（用定理 6.3.2）：$K=\{\mathbf e_n\}$ 每點都是孤立點，$K'=\emptyset$，$K$ closed。若閉單位球 $B$ compact，則 $K$ compact；但 $\{B_{1/2}(\mathbf e_n)\}$ 是 $K$ 的 open covering，彼此不相交，一個也少不了，矛盾。

---

## 7. Sequentially compact 與孤獨世界

[▶ 1:28:21](https://youtu.be/1M8u080FEW0?t=5301)

**定義 6.3.3**：$A\subset X$ 稱為 sequentially compact，若 $A$ 中任意點列 $\{x_n\}$ 都有子點列 $x_{n_k}\to x\in A$（收斂到 $A$ 中某點）。 [▶ 1:28:54](https://youtu.be/1M8u080FEW0?t=5334)

**例 1：孤獨世界 $\mathbb R$** [▶ 1:31:18](https://youtu.be/1M8u080FEW0?t=5478)：

1. **收斂的意思**：$\lim x_n=x$ ⇔ $\forall\varepsilon\ \exists N$，$d(x_n,x)<\varepsilon$（$n>N$）。取 $\varepsilon<1$，$d(x_n,x)<1$ ⇒ $x_n=x$。所以收斂點列**最後都是常數**。 [▶ 1:32:48](https://youtu.be/1M8u080FEW0?t=5568)
2. 所以 $A\subset\mathbb R$ 為 sequentially compact ⇔ $A$ 只含有窮多點（無窮集可取一列相異點，沒有收斂子點列）。 [▶ 1:33:21](https://youtu.be/1M8u080FEW0?t=5601)
3. $\mathbb R$ 本身 bounded and closed，但**非** sequentially compact。 [▶ 1:34:08](https://youtu.be/1M8u080FEW0?t=5648)

**例 2：$\ell^2$ 中的閉單位球**：$\mathbf e_n$ 兩兩距離 $\sqrt2$，沒有收斂子點列，非 sequentially compact。 [▶ 1:35:11](https://youtu.be/1M8u080FEW0?t=5711)

【講義補充】講義例 1 用 $[0,1]$ 配孤獨度規、$x_n=\frac1n$：$d(x_n,x_m)=1$，無收斂子點列。

**sequentially compact ⇒ bounded and closed**：copy $\mathbb R^n$ 中的論述（上集定理 5.5.1 (⇒)）。 [▶ 1:37:18](https://youtu.be/1M8u080FEW0?t=5838)

---

## 8. Compact ⇒ sequentially compact（開頭）

[▶ 1:37:48](https://youtu.be/1M8u080FEW0?t=5868)

【口頭】compact 這個條件很強，所以 compact ⇒ sequentially compact 是簡單的方向；反過來才難。

**定理**：$A\subset X$ compact ⇒ $A$ sequentially compact。

**證明**：設 $\{x_n\}\subset A$，令 $S=\{x_n:n=1,2,\dots\}$。 [▶ 1:38:49](https://youtu.be/1M8u080FEW0?t=5929)

1. **$S$ 有窮**：至少有一個元素在點列中重複無窮多次，取這個重複點列，就是收斂子點列。 [▶ 1:39:25](https://youtu.be/1M8u080FEW0?t=5965)
2. **$S$ 無窮**（課堂只口述，下次講） [▶ 1:40:53](https://youtu.be/1M8u080FEW0?t=6053)：若沒有收斂子點列，則 $A$ 中每一點都不是 $S$ 的 limit point，每一點可畫一個圈，圈裡頂多有 $S$ 的有窮多點。讓那一點在 $A$ 裡跑，得 open covering；$A$ compact ⇒ finite subcovering；有窮個圈、每個含有窮多點，$S$ 就只有有窮多點，矛盾。

【講義補充】講義把第 2 步寫成：假設 $\{x_n\}$ 無收斂子點列，則任意 $x\in A$ 都不是 $S$ 的匯聚點，$\exists r(x)$ 使 $B_{r(x)}(x)$ 頂多含 $S$ 中有窮點；$\mathcal F=\{B_{r(x)}(x):x\in A\}$ 為 open covering，取有窮個 $B_{r_i}(x_i)$ 蓋住 $A\supset S$ ⇒ $S$ 有窮，矛盾。

> 以下**不是逐字稿內容**：「無收斂子點列 ⇒ $A$ 中每點都不是 $S$ 的 limit point」用到上集 Remark：若 $x\in A$ 是 $S$ 的 limit point，可從 $S$ 中選出相異點列收斂到 $x$，它就是 $\{x_n\}$ 的子點列（重新排序成遞增 index 即可）。

【口頭】[▶ 1:41:24](https://youtu.be/1M8u080FEW0?t=6084) 反過來 sequentially compact ⇒ compact 就不容易了，它轉了不止一個彎；很多同學學到這裡開始有障礙。下次再介紹。

---

## 9. 一頁速查表

- **$\ell^p$**：$\|\mathbf x\|_p=(\sum|x_i|^p)^{1/p}$；三角不等式 = Minkowski ← Hölder（$\frac1p+\frac1q=1$）；$p=2$ 有內積（Hilbert），$p\ne2$ 沒有。
- **單位圓**：$p=1$ 菱形、$2$ 圓、$4$ 胖、$\infty$ 正方形。$\|f\|_\infty=\max|f|=\lim_{p\to\infty}(\int|f|^p)^{1/p}$。
- **開閉**：$B_r(a)$ open（$\delta=\frac12(r-d(b,a))$）；$C_r(a)$ closed（$\delta=\frac12(d(x,a)-r)$）。聯集／交集規則同 $\mathbb R^n$。$\bar A$ = 包含 $A$ 的閉集的交集 = $A\cup A'$。
- **Cauchy ⇒ 有界** 純極限論述；**有界 ⇒ 收斂** 要 B–W（完備性）。metric space 中 Cauchy 不一定收斂。
- **complete**：Cauchy 都收斂。$\mathbb R^n$、$\ell^p$、$C[a,b]$ 都是。**Banach** = complete normed vector space（$\|\alpha\mathbf x\|=|\alpha|\|\mathbf x\|$）。
- **閉子集**：$A$ compact、$F\subset A$ closed ⇒ $F$ compact。關鍵：$\mathcal F\cup\{F^c\}$ 蓋 $A$，取有窮個再丟掉 $F^c$。
- **孤獨世界 $\mathbb R$**：bounded、closed，非 compact（$B_{1/2}(x)$）、非 seq. compact（收斂點列最後是常數，seq. compact ⇔ 有窮集）。
- **compact ⇒ seq. compact**：$S$ 有窮取重複點；$S$ 無窮，沒有收斂子點列 ⇒ 每點有圈只含 $S$ 有窮點 ⇒ 有窮個圈蓋住 ⇒ $S$ 有窮，矛盾。

---

## 10. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| seq. compact ⇒ compact（ε-ball、Lebesgue number） | 第 20 集 |
| Hölder、Minkowski 的證明 | 第 33 集起 凸函數與不等式 |
| $C[a,b]$ complete、uniform convergence | 第 54 集起 函數列 |
| complete metric space | 第 22 集 Baire's Category Theorem |

---

## 附：本集一句話總結

> **metric space 把 $\mathbb R^n$ 的開集、閉集、極限、Cauchy、compact 都照抄過來，但拿掉了完備性：Cauchy 不一定收斂（Cauchy 都收斂的叫 complete）、bounded + closed 不再保證 compact；compact ⇒ sequentially compact 還算容易，反方向留到下集。**

---

## ⚠️ 待確認清單

1. [▶ 20:39](https://youtu.be/1M8u080FEW0?t=1239)–[▶ 21:52](https://youtu.be/1M8u080FEW0?t=1312) 引入 $C[a,b]$ 那段逐字稿缺字，定義依講義例 7 補。
2. 上課日期：逐字稿和講義都沒寫。

---

*筆記依據陳金次教授「高等微積分」單元 19 錄影逐字稿（whisper large-v3-turbo，1:42:20）與講義 `19_講義_Metric Space(1).pdf` 整理。*
