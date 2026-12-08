---
course: 高等微積分（臺大數學系，101 學年度）
episode: 18
lecture: 單元 18
date: 待補
video: https://youtu.be/BYb2-krHCKA
notes: 講義 `15_講義_Rn 的 Topology(1).pdf`（第五章）定理 5.4.1、5.4.2 Remark、§5.5 Sequentially compact set、定理 5.5.1 pp. 9–11；`19_講義_Metric Space(1).pdf`（第六章）§6.1 定義、例 1–5 pp. 1–3
---

# 第 18 集 · 單元 18：Sequentially Compact Set [▶ 影片](https://youtu.be/BYb2-krHCKA)

← 上一集：[17](17-compact-set.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[19](19-metric-space.md) →

> **課程**：高等微積分（Advanced Calculus），臺大數學系，NTU OCW 101 學年度 — 第 18 集
> **講者**：陳金次教授
> **來源**：YouTube 錄影逐字稿（1:43:30，whisper large-v3-turbo）＋ 講義第五章 pp. 9–11、第六章 pp. 1–3
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【講義補充】` 講義有、課堂沒講
> - `⚠️ 逐字稿缺字` 字幕聽錯；寫出原字幕和修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：「compact」聽成「Compassive／Compat／Campay」，「open covering」聽成「Open Covenant／open carbon」，「complement」聽成「Combinment」，「實數的完備性」聽成「十字王倍性／十度的完配性／十字環背性」，「方塊套」聽成「放塊套／換快道」，「Bolzano–Weierstrass」聽成「Bosano-Wespaus／Mosano Vessor」，「metric space」聽成「matric space／Matrix-based／Magic Space／maxtric space」，「sequentially compact」聽成「Sequential Compate／Sequentural compact」，「convergent subsequence」聽成「Combogen Subsequence／conversion subsequence」，「geodesic」聽成「Jodesk」，「賦距空間」聽成「戶具空間」。以下一律用正確的字。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 複習：compact ⇔ bounded and closed，哪一半純 topology](#1-複習compact--bounded-and-closed哪一半純-topology)
- [2. Sequentially compact 的定義與例子](#2-sequentially-compact-的定義與例子)
- [3. $\ell^2$ 的閉單位球不是 sequentially compact](#3-ell2-的閉單位球不是-sequentially-compact)
- [4. 定理 5.5.1：sequentially compact ⇔ bounded and closed](#4-定理-551sequentially-compact--bounded-and-closed)
- [5. 橋樑：$\mathbb R^n$ 與 metric space](#5-橋樑mathbb-rn-與-metric-space)
- [6. Metric space 的定義與例子](#6-metric-space-的定義與例子)
- [7. 一頁速查表](#7-一頁速查表)
- [8. 與後續集數的連結](#8-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 講義 |
|---|---|---|
| 複習 compact ⇔ bounded, closed | [▶ 00:00](https://youtu.be/BYb2-krHCKA?t=0) | 定理 5.4.1–5.4.2 |
| sequentially compact | [▶ 29:31](https://youtu.be/BYb2-krHCKA?t=1771) | §5.5 定義、例 |
| 父母與子女（插話） | [▶ 36:40](https://youtu.be/BYb2-krHCKA?t=2200) | — |
| $\ell^2$ 閉單位球 | [▶ 40:49](https://youtu.be/BYb2-krHCKA?t=2449) | — |
| 定理 5.5.1 | [▶ 51:00](https://youtu.be/BYb2-krHCKA?t=3060) | 定理 5.5.1 |
| 橋樑圖 | [▶ 1:19:00](https://youtu.be/BYb2-krHCKA?t=4740) | Remark (b) |
| metric space | [▶ 1:25:20](https://youtu.be/BYb2-krHCKA?t=5120) | §6.1 |

---

## 1. 複習：compact ⇔ bounded and closed，哪一半純 topology

[▶ 00:00](https://youtu.be/BYb2-krHCKA?t=0)

【口頭】判斷一個集合是不是 compact，不能每次都拿 covering 去 reduce，那個條件很難 check；看它是不是 bounded、是不是 closed，這兩個條件很容易。

**compact ⇒ bounded** [▶ 01:34](https://youtu.be/BYb2-krHCKA?t=94)：$\mathcal F=\{B_1(\mathbf x):\mathbf x\in A\}$，取有窮個 $B_1(\mathbf x_1),\dots,B_1(\mathbf x_k)$，$R=1+\max\|\mathbf x_i\|$，$A\subset B_R(\mathbf 0)$。

**compact ⇒ closed** [▶ 05:41](https://youtu.be/BYb2-krHCKA?t=341)：$\mathbf x\in A^c$，對每個 $\mathbf y\in A$ 取 $r_{\mathbf y}=\|\mathbf y-\mathbf x\|$，$\mathcal F=\{B_{\frac12r_{\mathbf y}}(\mathbf y):\mathbf y\in A\}$；取有窮個，$\delta=\min\{\frac12r_1,\dots,\frac12r_k\}$，則 $B_\delta(\mathbf x)\cap B_{\frac12r_j}(\mathbf y_j)=\emptyset$，$\forall j$ ⇒ $B_\delta(\mathbf x)\subset A^c$。

> ⚠️ 逐字稿缺字：[▶ 10:28](https://youtu.be/BYb2-krHCKA?t=628) 老師發現黑板上把 $r_{\mathbf y}$ 寫成 $r_{\mathbf x}$，改過來。（本集和上集的 $\mathbf x$、$\mathbf y$ 角色對調。）

【口頭】[▶ 12:27](https://youtu.be/BYb2-krHCKA?t=747) 這兩個證明有用到實數的完備性嗎？沒有，都是 topology 的論證，和 $\mathbb R^n$ 的特性無關。$\mathbb R^n$ 的特性是：實數完備性 → 區間套 → 方塊套、B–W 定理。所以這兩個論證可以 copy 到 metric space：**compact ⇒ bounded and closed 在 metric space 也成立**。 [▶ 14:31](https://youtu.be/BYb2-krHCKA?t=871)

**bounded and closed ⇒ compact** [▶ 15:45](https://youtu.be/BYb2-krHCKA?t=945)：方塊套住、四等分、選點 $\mathbf x_j\in A\cap Q_j$、$\mathbf x_j\to\mathbf x_0$、closed 把 $\mathbf x_0$ 叫進 $A$、單一個 $V$ 蓋住 $Q_j\cap A$，矛盾（見[上集 §6](17-compact-set.md#6-定理-542bounded-and-closed--compact)）。用到方塊套 = 區間套 = 實數完備性，**只在 $\mathbb R^n$ 成立**。 [▶ 25:13](https://youtu.be/BYb2-krHCKA?t=1513)

【口頭】[▶ 26:53](https://youtu.be/BYb2-krHCKA?t=1613) metric space 是一個可以定義距離、滿足三角不等式的空間；它不一定有完備性（實數是人類建構時就賦予了完備性）。那在 metric space 裡怎麼辨識 compact？bounded、closed 已經不管用了，所以要引進新觀念：**sequentially compact**。

---

## 2. Sequentially compact 的定義與例子

[▶ 29:31](https://youtu.be/BYb2-krHCKA?t=1771)

**定義**：$A\subset\mathbb R^n$ 稱為 **sequentially compact**，若 $A$ 中任意點列都有收斂子點列，而且**收斂到 $A$ 中某點**：$\forall\{\mathbf x_n\}\subset A$，$\exists\{\mathbf x_{n_k}\}$ 使 $\lim_{k\to\infty}\mathbf x_{n_k}=\mathbf x_0\in A$。 [▶ 30:02](https://youtu.be/BYb2-krHCKA?t=1802)

【口頭】注意，**$\mathbf x_0$ 要在 $A$ 裡面**，這很重要。 [▶ 30:48](https://youtu.be/BYb2-krHCKA?t=1848)

**例** [▶ 32:40](https://youtu.be/BYb2-krHCKA?t=1960)：

1. $(0,1)$ 非 sequentially compact：$x_n=\frac1n\to0\notin(0,1)$。
2. $[0,1]$ 是 sequentially compact（closed）。 [▶ 33:11](https://youtu.be/BYb2-krHCKA?t=1991)
3. $\mathbb R^n$ 中閉單位球 $\{\mathbf x:\|\mathbf x\|\le1\}$（邊界包進來）是 sequentially compact。 [▶ 34:15](https://youtu.be/BYb2-krHCKA?t=2055)

【講義補充】$\emptyset$ 為 sequentially compact；$\mathbb R$ 非 sequentially compact（$x_n=n$ 無收斂子點列）。Sequentially compact 在處理許多數學問題上十分管用，尤其在函數空間上，透過它處理許多偏微分方程式解的存在問題。

【口頭】[▶ 35:05](https://youtu.be/BYb2-krHCKA?t=2105) sequentially compact 和 compact 在 $\mathbb R^n$ 中一樣，甚至在 metric space 中也一樣。在 $\mathbb R^n$ 好證：兩者都和 bounded and closed 等價，bounded and closed 是一座**橋**。但在 metric space 裡，兩邊都能推出 bounded and closed，卻回不去，中間沒有橋——要另外動腦筋。「這是我介紹 metric space 裡最難的部分，同學學到這裡都有點開始暈眩，我會慢慢講。」

【口頭】[▶ 36:40](https://youtu.be/BYb2-krHCKA?t=2200) 數學是這樣，你不理它它就讓你暈眩，你越理它越會引起興趣。有些同學都不來上課，考好也就算了，考不好讓父母操心。父母最開心的不是中了樂透一千萬，而是兒女成材——兒女在臺大高等微積分修 A+。最傷心的是台語說的「不肖」：不但不成材，而且行為不檢；最近新聞有人罪刑加起來 120 年，出身富裕家庭，父母只能遮著臉見人。好好做一個讓自己生命有光彩的人。高等微積分不像聽歷史故事，唐朝沒聽可以聽宋朝；沒跟上腳步，接下來就聽不懂。 [▶ 39:59](https://youtu.be/BYb2-krHCKA?t=2399)

---

## 3. $\ell^2$ 的閉單位球不是 sequentially compact

[▶ 40:49](https://youtu.be/BYb2-krHCKA?t=2449)

【口頭】$\mathbb R^n$ 的閉單位球是 sequentially compact，這在無窮維空間就不對了。

- $\ell^2=\{\mathbf x=(x_1,x_2,\dots):x_n\in\mathbb R,\ \sum_{n=1}^\infty x_n^2<\infty\}$，把 $\mathbb R^n$ 推廣到無窮維，是一個 Hilbert space。 [▶ 41:38](https://youtu.be/BYb2-krHCKA?t=2498)
- $A=\{\mathbf x\in\ell^2:\|\mathbf x\|\le1\}$（閉單位球）。
- 取 $\mathbf e_n=(0,\dots,0,1,0,\dots)$（第 $n$ 個座標是 1）。$\|\mathbf e_m-\mathbf e_n\|=\sqrt2$（$m\ne n$），任兩點距離都是 $\sqrt2$，所以不可能有收斂子數列。$A$ 非 sequentially compact。 [▶ 42:45](https://youtu.be/BYb2-krHCKA?t=2565)

**習題：證明它不是 compact** [▶ 43:50](https://youtu.be/BYb2-krHCKA?t=2630)：

【口頭】如果證明了 metric space 中 compact ⇔ sequentially compact，就馬上知道它不是 compact。但那個定理還沒證，所以要「規規矩矩」：找一個 open covering，沒辦法 reduce 到 finite subcovering。（老師說是習題「好像是最後一題」，⚠️ 待確認題號。）

**提示**（2 維圖） [▶ 46:19](https://youtu.be/BYb2-krHCKA?t=2779)：$\mathbf e_1$、$\mathbf e_2$ 距離 $\sqrt2$。以 $\pm\mathbf e_1$、$\pm\mathbf e_2$ 為心、$\sqrt2$ 為半徑各畫一個開圓盤（記 $B_i^+$、$B_i^-$）。這四個圓蓋住單位圓盤；每個圓只蓋住自己的圓心那一個座標點、沒蓋住其他三個，所以**抽掉任何一個就蓋不住了**。 [▶ 52:32](https://youtu.be/BYb2-krHCKA?t=3152) 在無窮維空間每個座標都這樣做：
$$
\bigcup_{i=1}^\infty B_i^+\cup\bigcup_{i=1}^\infty B_i^-\supset A ,
$$
你去 check 它蓋住 $A$，而且找不到 finite subcovering。「留點工作讓你們做吧，再講下去都變成我在做了。」 [▶ 54:12](https://youtu.be/BYb2-krHCKA?t=3252)

> 以下**不是逐字稿內容**，是依提示推論的：(1) 蓋住：$\mathbf x=\mathbf 0$ 時 $\|\mathbf x-\mathbf e_1\|=1<\sqrt2$；$\mathbf x\ne\mathbf 0$ 時取 $x_i\ne0$，$s=\operatorname{sign}x_i$，$\|\mathbf x-s\mathbf e_i\|^2=\|\mathbf x\|^2-2|x_i|+1<2$。(2) 不能少：$\mathbf e_i$ 和其他圓心 $\pm\mathbf e_j$、$-\mathbf e_i$ 的距離都 $\ge\sqrt2$，開球不含它，所以 $\mathbf e_i$ 只在 $B_i^+$ 裡；有窮個球只能蓋住有窮個 $\mathbf e_i$。

---

## 4. 定理 5.5.1：sequentially compact ⇔ bounded and closed

[▶ 51:00](https://youtu.be/BYb2-krHCKA?t=3060)

**定理 5.5.1**：$A\subset\mathbb R^n$，則 $A$ 為 sequentially compact ⇔ $A$ 為 bounded and closed。

**(⇒) (a) bounded**（反證） [▶ 54:51](https://youtu.be/BYb2-krHCKA?t=3291)：

1. 若 $A$ 非 bounded，任取 $\mathbf x_0\in A$；$\forall n$，$\exists\mathbf x_n\in A$ 使 $\|\mathbf x_n-\mathbf x_0\|>n$。 [▶ 55:59](https://youtu.be/BYb2-krHCKA?t=3359)
2. $A$ sequentially compact ⇒ 存在收斂子點列 $\mathbf x_{n_k}\to\mathbf y_0\in A$。 [▶ 57:19](https://youtu.be/BYb2-krHCKA?t=3439)
3. 三角不等式： [▶ 58:28](https://youtu.be/BYb2-krHCKA?t=3508)
$$
\|\mathbf x_0-\mathbf y_0\|\ge\|\mathbf x_0-\mathbf x_{n_k}\|-\|\mathbf x_{n_k}-\mathbf y_0\|>n_k-\|\mathbf x_{n_k}-\mathbf y_0\|\to\infty .
$$
   兩個給定點的距離是有限數，卻跑到無窮大，矛盾。

> ⚠️ 逐字稿缺字：[▶ 59:01](https://youtu.be/BYb2-krHCKA?t=3541) 黑板先寫成「$\le\|\mathbf x_0-\mathbf x_{n_k}\|+\|\mathbf x_{n_k}-\mathbf y_0\|$」，[▶ 1:01:16](https://youtu.be/BYb2-krHCKA?t=3676) 學生提醒後改成上面的「$\ge$ 差」形式（「我這個手又不聽話了」）。

【口頭】[▶ 1:00:44](https://youtu.be/BYb2-krHCKA?t=3644) 這裡用到實數的特性嗎？任取一點是 axiom of choice；三角不等式、收斂子點列的定義，metric space 也有。所以這在 metric space 也成立。

**(⇒) (b) closed** [▶ 1:03:26](https://youtu.be/BYb2-krHCKA?t=3806)：設 $\mathbf x$ 為 $A$ 的 limit point，則存在 $A$ 中相異點列 $\mathbf x_n\to\mathbf x$。$A$ sequentially compact ⇒ 子點列收斂到 $A$ 中的點；而子點列的極限就是 $\mathbf x$，所以 $\mathbf x\in A$。$A$ closed。 [▶ 1:05:47](https://youtu.be/BYb2-krHCKA?t=3947)

【口頭】純粹是 topology 的論述，metric space 中也成立。所以 **sequentially compact ⇒ bounded and closed 在 metric space 也成立**。 [▶ 1:06:56](https://youtu.be/BYb2-krHCKA?t=4016)

**(⇐)** [▶ 1:08:46](https://youtu.be/BYb2-krHCKA?t=4126)：給定 $\{\mathbf x_n\}\subset A$，要證它有收斂子點列收斂到 $A$ 中某點。令 $S=\{\mathbf x_n:n=1,2,\dots\}$（點列的點集）。

1. **$S$ 為有窮集** [▶ 1:10:35](https://youtu.be/BYb2-krHCKA?t=4235)：至少有一點在 $\{\mathbf x_n\}$ 中出現無窮多次，把它找出來，就是收斂（常數）子點列，極限在 $A$ 中。
2. **$S$ 為無窮集** [▶ 1:13:43](https://youtu.be/BYb2-krHCKA?t=4423)：$S\subset A$，$A$ bounded，依 B–W 定理，$\{\mathbf x_n\}$ 有收斂子點列（取相異點）$\mathbf x_{n_k}\to\mathbf x_0\in\mathbb R^n$——B–W 只保證 $\mathbf x_0$ 在 $\mathbb R^n$ 裡。相異點趨近 $\mathbf x_0$ ⇒ $\mathbf x_0$ 為 $A$ 的 limit point；$A$ closed ⇒ $\mathbf x_0\in A$。 $\square$ [▶ 1:15:26](https://youtu.be/BYb2-krHCKA?t=4526)

【口頭】[▶ 1:17:31](https://youtu.be/BYb2-krHCKA?t=4651) 這裡用到 B–W 定理，只有 $\mathbb R^n$ 才成立。所以 **bounded and closed ⇒ sequentially compact 用到 $\mathbb R^n$ 的特性**。

【講義補充】Remark (a)：B–W 定理由區間套定理而來，背後就是實數的完備性，在一般 metric space 中不再成立。

---

## 5. 橋樑：$\mathbb R^n$ 與 metric space

[▶ 1:19:00](https://youtu.be/BYb2-krHCKA?t=4740)

**在 $\mathbb R^n$ 中**（bounded and closed 作媒）：

```
  compact  ⇐⇒  bounded + closed  ⇐⇒  sequentially compact
```

**在 metric space 中** [▶ 1:20:34](https://youtu.be/BYb2-krHCKA?t=4834)：

```
  compact  ──⇒  bounded + closed  ⇐──  sequentially compact
           ⇍                      ⇏
```

兩邊都推得到 bounded and closed，但回不去——**橋不見了**。然而在 metric space 中，**compact ⇔ sequentially compact** 仍然成立。如何證明？下回分解。 [▶ 1:23:31](https://youtu.be/BYb2-krHCKA?t=5011)

【口頭】[▶ 1:25:20](https://youtu.be/BYb2-krHCKA?t=5120) 為什麼要這個定理？compact 要 check 任意 open covering，太難；sequentially compact 容易 check。像 $\ell^2$ 的閉單位球，很容易看出它不是 sequentially compact，就知道它不是 compact；但要直接證它不是 compact，就得自己想 open ball 去蓋，難。

【講義補充】橋不見了，它們如何暗度陳倉？且待下回分解。

---

## 6. Metric space 的定義與例子

[▶ 1:26:23](https://youtu.be/BYb2-krHCKA?t=5183)

**定義（§6.1）**：$X$ 為一集合，$d:X\times X\to[0,\infty)$ 滿足 [▶ 1:26:55](https://youtu.be/BYb2-krHCKA?t=5215)

- (a) $d(x,y)\ge0$，$\forall x,y\in X$，且 $d(x,y)=0$ ⇔ $x=y$；
- (b) $d(x,y)=d(y,x)$（symmetric）；
- (c) 三角不等式：$d(x,y)\le d(x,z)+d(z,y)$，$\forall x,y,z\in X$。

稱 $d$ 為 $X$ 上的一個 **metric**（度規），$(X,d)$ 為一 **metric space**（賦距空間）。 [▶ 1:29:14](https://youtu.be/BYb2-krHCKA?t=5354)

> ⚠️ 逐字稿缺字：[▶ 1:28:10](https://youtu.be/BYb2-krHCKA?t=5290) 老師先把三角不等式寫成第二條，改口「對不起，這個已經在 $d(x,y)=d(y,x)$」。

**例** [▶ 1:31:04](https://youtu.be/BYb2-krHCKA?t=5464)：

1. **$\mathbb R^n$** 配上歐氏距離。
2. **單位球面** $S^2=\{x^2+y^2+z^2=1\}$：$d(p,q)$ = 過 $p,q$ 兩點的大圓之**小弧**弧長（不要取大弧）——那是測地線。 [▶ 1:31:34](https://youtu.be/BYb2-krHCKA?t=5494)
3. **平滑曲面** $X\subset\mathbb R^3$：$\gamma$ 為 $X$ 上連接 $p,q$ 的平滑曲線，[▶ 1:34:30](https://youtu.be/BYb2-krHCKA?t=5670)
$$
d(p,q)=\inf_\gamma|\gamma|
$$
   稱為測地距；達到最短的曲線叫**測地線**（geodesic curve）。
4. **孤獨世界** [▶ 1:37:17](https://youtu.be/BYb2-krHCKA?t=5837)：$X$ 任意集合，$d(x,y)=1$（$x\ne y$）、$d(x,x)=0$。
   - 【口頭】要記住這個例子：很多「$\mathbb R^n$ 中對、metric space 中不對」的反例都跟它有關。那個 1 也許是一億光年：夫妻兩個幾何距離很近，心靈距離一億光年，回家一個看電視一個打電腦，冷冰冰沒有互動。 [▶ 1:38:18](https://youtu.be/BYb2-krHCKA?t=5898)
   - **三角不等式** [▶ 1:39:21](https://youtu.be/BYb2-krHCKA?t=5961)：$x=y$ 時左邊是 0，不用 check。$x\ne y$ 時左邊是 1；$z$ 不可能同時等於 $x$ 和 $y$，所以右邊 $d(x,z)+d(z,y)\ge1$。

**孤獨世界：bounded and closed 但非 compact** [▶ 1:40:23](https://youtu.be/BYb2-krHCKA?t=6023)：取 $X=\mathbb R$ 配孤獨 metric。

- bounded：任兩點距離了不起是 1。
- closed：半徑 $<1$ 的 ball 只含圓心自己，每點都是孤立點，沒有 limit point，$X'=\emptyset\subset X$。 [▶ 1:41:37](https://youtu.be/BYb2-krHCKA?t=6097)
- 非 compact：以每一點為心、半徑 $\frac12$ 畫圓，每個圓只含它自己；這個 open covering 蓋住無窮多點，找不到 finite subcovering。 [▶ 1:42:08](https://youtu.be/BYb2-krHCKA?t=6128)

【口頭】「這是 metric space 中 bounded and closed 不 imply compact 一個很簡單的例子，自己回去 check 一下。」

【講義補充】例 5：$\ell^2$ 配 $d(\mathbf x,\mathbf y)=\|\mathbf x-\mathbf y\|_2=\left[\sum(x_i-y_i)^2\right]^{1/2}$；由 Cauchy 不等式 $\sum|x_iy_i|\le\|\mathbf x\|_2\|\mathbf y\|_2$，可定義內積 $(\mathbf x,\mathbf y)=\sum x_iy_i$。

---

## 7. 一頁速查表

- **compact ⇒ bounded, closed**：純 topology（半徑 1 的球；$\frac12$ 距離的球、$\delta=\min$），metric space 也對。
- **bounded, closed ⇒ compact**：方塊套（完備性），只有 $\mathbb R^n$。
- **sequentially compact**：任意點列有子點列收斂到 **$A$ 中**的點。$(0,1)$ 不是，$[0,1]$ 是。
- **$\ell^2$ 閉單位球**：$\|\mathbf e_m-\mathbf e_n\|=\sqrt2$，非 sequentially compact；$\{B_{\sqrt2}(\pm\mathbf e_i)\}$ 蓋住但無 finite subcovering，非 compact。
- **定理 5.5.1**：seq. compact ⇔ bounded + closed。(⇒) 無界則 $\|\mathbf x_0-\mathbf y_0\|>n_k-\|\mathbf x_{n_k}-\mathbf y_0\|\to\infty$；limit point 的相異點列極限在 $A$ 中。(⇐) $S$ 有窮取重複點；無窮用 B–W + closed。前一半純 topology，後一半用 B–W。
- **橋**：$\mathbb R^n$ 中 compact ⇔ bounded+closed ⇔ seq. compact；metric space 中橋斷了，但 compact ⇔ seq. compact 仍成立（下集）。
- **metric**：$d\ge0$（$=0$ ⇔ 同點）、對稱、三角不等式。例：$\mathbb R^n$、球面大圓小弧、測地距、孤獨世界（bounded+closed 但非 compact）、$\ell^2$。

---

## 8. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| metric space 的 open／closed／Cauchy／complete | 第 19 集 Metric Space |
| compact ⇔ sequentially compact（無橋） | 第 20 集 Compact ⇔ Sequentially Compact |
| 孤獨世界當反例 | 第 19–22 集 |

---

## 附：本集一句話總結

> **sequentially compact＝任意點列都有子點列收斂到集合內；在 $\mathbb R^n$ 中它和 compact 都等價於 bounded and closed（這座橋靠完備性），到了 metric space 橋斷了——孤獨世界就是 bounded、closed 卻不 compact 的例子。**

---

## ⚠️ 待確認清單

1. [▶ 44:31](https://youtu.be/BYb2-krHCKA?t=2671) 「$\ell^2$ 閉單位球非 compact」是哪份習題的哪一題（老師說「好像是最後一題」）。
2. 上課日期：逐字稿和講義都沒寫。

---

*筆記依據陳金次教授「高等微積分」單元 18 錄影逐字稿（whisper large-v3-turbo，1:43:30）與講義 `15_講義_Rn 的 Topology(1).pdf`、`19_講義_Metric Space(1).pdf` 整理。*
