---
course: 高等微積分（臺大數學系，101 學年度）
episode: 6
lecture: 單元 6
date: 待補
video: https://youtu.be/MJ89EBReLDw
notes: 講義 `9_講義_集合論的公理化.pdf`（第三章 集合論的誕生）§3.1 基數 pp. 1–2、§3.2 有理數可數，實數不可數 pp. 2–3、§3.3 幾個基本定理 pp. 3–5、§3.4 開頭 p. 6
---

# 第 6 集 · 單元 6：不可數的實數 [▶ 影片](https://youtu.be/MJ89EBReLDw)

← 上一集：[05](05-completeness-archimedean-rectangle-area.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[07](07-cdsb-theorem.md) →

> **課程**：高等微積分（Advanced Calculus），臺大數學系，NTU OCW 101 學年度 — 第 6 集
> **講者**：陳金次教授
> **來源**：YouTube 錄影逐字稿（1:38:35，whisper large-v3-turbo）＋ 講義 `9_講義_集合論的公理化.pdf` pp. 1–6
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【Q&A】` 學生提問與回答
> - `【講義補充】` 講義有、課堂沒講
> - `⚠️ 逐字稿缺字` 字幕聽錯；寫出原字幕和修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：「Cantor」聽成「Kento／Kinto／Kentor」，「可數（countable）」聽成「可俗／可略／comfortable」，「實數」聽成「時數／十字／死數」，「onto」聽成「OMT／O2／凹凸／on-2／公圖」，「1-1」聽成「彎彎」，「基數」聽成「技術／技數」，「區間套」聽成「旗艦套」，「乘積（product）」聽成「成績／年成績」，「進位」聽成「靜位／經維／近微」，「矩陣（matrix）、方陣」聽成「方針」。以下一律用正確的字。

> ⚠️ 逐字稿缺字：開頭約 [▶ 00:00](https://youtu.be/MJ89EBReLDw?t=0)–[▶ 03:13](https://youtu.be/MJ89EBReLDw?t=193) 幾乎全是雜訊（「中文字幕提供」「謝謝觀看」）。只聽得出「$f$ 把 $A$ 映到 $B$，1-1 而且 onto」「可數或可列，英文叫 countable」。§1 依講義 §3.1 重建。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 基數與可數](#1-基數與可數)
- [2. 有理數可數](#2-有理數可數)
- [3. 實數不可數：Cantor 對角線法](#3-實數不可數cantor-對角線法)
- [4. 另一個證明：區間套](#4-另一個證明區間套)
- [5. 可數集的子集、聯集、有限乘積](#5-可數集的子集聯集有限乘積)
- [6. 無窮乘積：$\mathbb N\times\mathbb N\times\cdots$ 和實數一樣多](#6-無窮乘積mathbb-ntimesmathbb-ntimescdots-和實數一樣多)
- [7. $\mathbb R\times\mathbb R\times\cdots$ 也和實數一樣多](#7-mathbb-rtimesmathbb-rtimescdots-也和實數一樣多)
- [8. 下集預告：CDSB 定理的由來](#8-下集預告cdsb-定理的由來)
- [9. 一頁速查表](#9-一頁速查表)
- [10. 與後續集數的連結](#10-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 講義 |
|---|---|---|
| 基數、可數的定義 | [▶ 01:00](https://youtu.be/MJ89EBReLDw?t=60) | §3.1 pp. 1–2 |
| 有理數可數（Thm 3.1） | [▶ 03:43](https://youtu.be/MJ89EBReLDw?t=223) | p. 2 |
| 實數不可數（Thm 3.2，對角線法） | [▶ 09:51](https://youtu.be/MJ89EBReLDw?t=591) | p. 3 |
| 區間套證法（提示） | [▶ 22:35](https://youtu.be/MJ89EBReLDw?t=1355) | 習題三第 4 題 |
| 可數集的子集（Thm 3.3） | [▶ 30:53](https://youtu.be/MJ89EBReLDw?t=1853) | p. 3 |
| 可數個可數集的聯集（Thm 3.4） | [▶ 37:50](https://youtu.be/MJ89EBReLDw?t=2270) | p. 4 |
| 有限乘積（Thm 3.5） | [▶ 43:59](https://youtu.be/MJ89EBReLDw?t=2639) | p. 4 |
| $\mathbb N\times\mathbb N\times\cdots\sim\mathbb R$（Thm 3.6） | [▶ 52:31](https://youtu.be/MJ89EBReLDw?t=3151) | p. 5 |
| $\mathbb R\times\mathbb R\times\cdots\sim\mathbb R$（Thm 3.7） | [▶ 1:05:02](https://youtu.be/MJ89EBReLDw?t=3902) | pp. 5–6 |
| CDSB 定理的問題與歷史 | [▶ 1:33:21](https://youtu.be/MJ89EBReLDw?t=5601) | §3.4 p. 6 |

---

## 1. 基數與可數

【講義補充】（課堂開頭錄音不清，這段照講義 §3.1）

從 $\mathbb Q$ 到 $\mathbb R$，到底填進去多少東西？任兩有理數之間有無理數、任兩無理數之間有有理數，看起來兩者「等量齊觀」。但 $\mathbb Q+\sqrt2$ 和 $\mathbb Q$ 等量齊觀，而無理數中有無窮多個互不相交的 $\mathbb Q+\alpha$，由此觀之，無理數的量顯然比有理數多很多。到底誰對？

老師大一時，有人說任意兩線段中的點數相同：$\overline{AB}$ 比 $\overline{CD}$ 短好幾倍，但取 $\overline{AD}$ 與 $\overline{BC}$ 的交點 $E$，$\overline{CD}$ 上任一點 $P$ 連 $\overline{PE}$ 延長交 $\overline{AB}$ 於 $Q$，這是一對一的對應。老師「很不服氣，可是又無法反駁」，後來發現不服氣是來自**有窮世界的習性**。

**定義 3.1（Cardinal number，基數）**：若存在**一對一且映成**（1-1 and onto，又稱 bijective，雙射）的函數 $f:A\to B$，則稱 $A,B$ 有相同的基數，記作 $A\sim B$。

**定義 3.2（Countable，可數）**：若 $A$ 和自然數集 $\mathbb N$ 有相同的基數，即存在對射 $\varphi:A\to\mathbb N$，稱 $A$ 為可數（可列）。 [▶ 02:00](https://youtu.be/MJ89EBReLDw?t=120)

【口頭】[▶ 03:43](https://youtu.be/MJ89EBReLDw?t=223) 可數就是：可以一個一個「點名點出來」，排成一列，和自然數比。

自然數的基數記作 $\aleph_0$（aleph zero），是從有窮到無窮碰到的第一個無限大。

【口頭】[▶ 50:53](https://youtu.be/MJ89EBReLDw?t=3053) 到了無窮，有窮世界的很多法則行不通：一條線段放大兩倍、三倍，點還是一樣多。無窮世界就是要這樣去認識——**從一一對應去看它**。

---

## 2. 有理數可數

[▶ 03:43](https://youtu.be/MJ89EBReLDw?t=223)

**Theorem 3.1**：$(0,1)$ 中的有理數是可數的。

**證明**：

1. $x\in(0,1)$ 為有理數 ⇒ $x=\frac qp$，$p,q$ 互質，$0<q<p$，$p\ge2$。 [▶ 04:43](https://youtu.be/MJ89EBReLDw?t=283)
2. 依分母 $p=2,3,4,\dots$ 列出所有有理數（已出現過的不重複寫）： [▶ 05:43](https://youtu.be/MJ89EBReLDw?t=343)

| $p$ | 有理數 |
|---|---|
| 2 | $\frac12$ |
| 3 | $\frac13,\frac23$ |
| 4 | $\frac14,\frac34$（$\frac24=\frac12$ 已出現） |
| 5 | $\frac15,\frac25,\frac35,\frac45$ |
| 6 | $\frac16,\frac56$ |
| $\cdots$ | |

3. 依序編號：$\frac12,\frac13,\frac23,\frac14,\frac34,\frac15,\dots$ 是第 1、2、3、4、5、6……號。 [▶ 06:46](https://youtu.be/MJ89EBReLDw?t=406)
4. 每個分母只有有限個有理數，所以任一 $(0,1)$ 中的有理數都會出現在這列上，且只出現一次。這給出 $(0,1)\cap\mathbb Q\to\mathbb N$ 的 1-1 onto 對應。 $\square$ [▶ 08:30](https://youtu.be/MJ89EBReLDw?t=510)

【口頭】有理數雖然密密麻麻，你還是可以把它「叫出來」。

---

## 3. 實數不可數：Cantor 對角線法

[▶ 09:51](https://youtu.be/MJ89EBReLDw?t=591)

**Theorem 3.2**：$(0,1)$ 中的實數不可數。

【口頭】[▶ 11:09](https://youtu.be/MJ89EBReLDw?t=669) Cantor 大概在 1870 年代第一次證明不可數，用了相當複雜的辦法；約 1889 年（⚠️ 待確認：通常記為 1891 年）他給出另一個證明，就是有名的**對角線法**（Cantor diagonal process），簡潔有力。

**第一個想法** [▶ 12:11](https://youtu.be/MJ89EBReLDw?t=731)：設 $A=(0,1)$ 可數，$A=\{x_1,x_2,x_3,\dots\}$。用十進位表示

$$
\begin{aligned}
x_1&=0.\alpha_{11}\alpha_{12}\alpha_{13}\cdots\\
x_2&=0.\alpha_{21}\alpha_{22}\alpha_{23}\cdots\\
x_3&=0.\alpha_{31}\alpha_{32}\alpha_{33}\cdots\\
&\ \ \vdots
\end{aligned}
$$

看對角線 $\alpha_{11},\alpha_{22},\alpha_{33},\dots$。取 $\beta_n\ne\alpha_{nn}$，令 $y=0.\beta_1\beta_2\beta_3\cdots$。$y$ 第 $n$ 位和 $x_n$ 不同，所以 $y\ne x_n$，$\forall n$：$y$ 不在表裡，矛盾。 [▶ 14:53](https://youtu.be/MJ89EBReLDw?t=893)

**要修正的地方：進位問題** [▶ 15:54](https://youtu.be/MJ89EBReLDw?t=954)：若每次都選到 $\beta_n=9$，$y=0.999\cdots=1\notin(0,1)$；同理全選 0 會得到 0。另外同一個數可能有兩種表示（$y$ 雖然和表上的寫法不同，卻可能是同一個數）。

**修正**：

1. 為了清楚表示，**不取循環 9 的表示**。例 $\frac14=0.25000\cdots=0.24999\cdots$，取前者，不取後者。 [▶ 16:56](https://youtu.be/MJ89EBReLDw?t=1016)
2. 取 [▶ 19:03](https://youtu.be/MJ89EBReLDw?t=1143)
$$
\beta_n=\begin{cases}5, & \alpha_{nn}\ne5\\ 6, & \alpha_{nn}=5\end{cases}
$$
3. 則 $\beta_n\ne\alpha_{nn}$，$\forall n$。令 $y=0.\beta_1\beta_2\beta_3\cdots$。$y$ 的位數只有 5 和 6，沒有 0、9 的問題，$y$ 確實在 $(0,1)$ 裡，表示法唯一，且 $y\ne x_n$，$\forall n$。矛盾。 $\square$ [▶ 20:15](https://youtu.be/MJ89EBReLDw?t=1215)

【口頭】[▶ 21:31](https://youtu.be/MJ89EBReLDw?t=1291) 不一定要 5、6，也可以 3、8，或 2、7——只要避開 0 和 9，就沒有進位問題。

**系**：$(0,1)$ 和 $\mathbb R$ 可以對射（習題），所以實數集 $\mathbb R$ 不可數。

---

## 4. 另一個證明：區間套

[▶ 22:35](https://youtu.be/MJ89EBReLDw?t=1355)

【口頭】習題三第 4 題要你們用區間套定理證明 $[0,1]$ 不可數。區間套定理「一用再用，很管用」，這個證明不亞於對角線法。老師給了提示： [▶ 23:40](https://youtu.be/MJ89EBReLDw?t=1420)

1. 設 $[0,1]=\{x_1,x_2,x_3,\dots\}$。目標：用越來越小、一個套一個的閉區間逼出一個不在表上的數。
2. **為什麼要三等分？** [▶ 25:15](https://youtu.be/MJ89EBReLDw?t=1515) 二等分的話，$x_1$ 可能剛好落在分點上，兩個閉區間都含它。三等分成三個閉區間，$x_1$ 不可能同時在三個裡面，所以至少有一個不含 $x_1$，取為 $I_1$。
3. 把 $I_1$ 再三等分，取一個不含 $x_2$ 的，叫 $I_2$。依此類推，得區間套 $I_1\supset I_2\supset\cdots$，$I_n$ 不含 $x_n$，$|I_n|=3^{-n}\to0$。 [▶ 26:55](https://youtu.be/MJ89EBReLDw?t=1615)
4. 由完備性（區間套定理），$\bigcap I_n=\{x_0\}$。$x_0\in I_n$ 而 $x_n\notin I_n$，所以 $x_0\ne x_n$，$\forall n$。和列表矛盾。 [▶ 27:27](https://youtu.be/MJ89EBReLDw?t=1647)

「這個你們自己去把它完成，我這邊是給你們一個提示。」

> 以下**不是逐字稿內容**：第 2 步中 $x_1$ 最多落在兩個相鄰的三分之一閉區間（在分點上時），所以三個裡一定有一個不含它。

---

## 5. 可數集的子集、聯集、有限乘積

### 5.1 「可數」包含有限集

【口頭】[▶ 30:53](https://youtu.be/MJ89EBReLDw?t=1853) 英文 countable 譯作可數；中文裡有窮集當然也是「可以數」的，所以以後把**有限集也納進可數集**。

【口頭】[▶ 49:51](https://youtu.be/MJ89EBReLDw?t=2991) 有同學對「可數」包含有限集感到困擾。老師說：有窮就有窮，已經不在話下，不要拿來困擾；我們要討論的是無窮集。

### 5.2 Theorem 3.3：可數集的子集可數

[▶ 32:21](https://youtu.be/MJ89EBReLDw?t=1941)

**Theorem 3.3**：$A$ 可數，$B\subset A$，則 $B$ 可數。

**證明**：$B$ 有限，顯然。設 $B$ 無限，$A=\{x_1,x_2,x_3,\dots\}$。

1. 依 $x_1,x_2,\dots$ 的順序**依序檢驗**是否在 $B$ 中（又是撿雞蛋）。 [▶ 33:21](https://youtu.be/MJ89EBReLDw?t=2001)
2. 第一次出現在 $B$ 中的叫 $x_{n_1}$；從 $x_{n_1+1}$ 起再依序檢驗，第二次出現的叫 $x_{n_2}$；依此類推以致無窮。
3. $B=\{x_{n_1},x_{n_2},x_{n_3},\dots\}$，顯然 $B$ 和 $\mathbb N$ 對射。 $\square$ [▶ 36:19](https://youtu.be/MJ89EBReLDw?t=2179)

**系**（講義）：由 Thm 3.2、3.3，$\mathbb R$ 中一切無理數集不可數。（否則 $\mathbb R$ = 有理數 ∪ 無理數 會是可數的，見下一定理。）

### 5.3 Theorem 3.4：可數個可數集的聯集可數

[▶ 37:50](https://youtu.be/MJ89EBReLDw?t=2270)

**Theorem 3.4**：$A_1,A_2,\dots$ 為可數集，則 $S=\bigcup_{n=1}^\infty A_n$ 為可數集。

**證明**：不妨設每個 $A_n$ 都是無窮可數集。

$$
\begin{aligned}
A_1&: a_{11},\ a_{12},\ a_{13},\ a_{14},\ \cdots\\
A_2&: a_{21},\ a_{22},\ a_{23},\ a_{24},\ \cdots\\
A_3&: a_{31},\ a_{32},\ a_{33},\ a_{34},\ \cdots\\
&\ \ \vdots
\end{aligned}
$$

依**斜對角線**的箭頭方向依序編號：$a_{11}$ 第 1 號，$a_{12}$ 第 2 號，$a_{21}$ 第 3 號，$a_{31}$ 第 4 號，$a_{22}$ 第 5 號，$a_{13}$ 第 6 號……則 $S$ 中每一個元素都會被編到號。 $\square$ [▶ 40:54](https://youtu.be/MJ89EBReLDw?t=2454)

【Q&A】[▶ 41:46](https://youtu.be/MJ89EBReLDw?t=2506) 學生問：如果兩個元素重複了（例如第 8 號和第 5 號是同一個），編號要不要重排？老師：不必，就這樣編。重複的拿掉後，$S$ 對應到 $\mathbb N$ 的一個子集，而可數集的子集還是可數（Thm 3.3）。

**系**（講義）：$\mathbb R$ 上一切有理數是可數的。（$\mathbb Q=\bigcup_{k\in\mathbb Z}\big((k,k+1)\cap\mathbb Q\cup\{k\}\big)$，每一塊可數。）

### 5.4 Theorem 3.5：有限乘積可數

[▶ 43:59](https://youtu.be/MJ89EBReLDw?t=2639)

**定義 3.3**：$A\times B=\{(a,b): a\in A,\ b\in B\}$。

**定義 3.4**：$A_1\times\cdots\times A_n=\{(a_1,\dots,a_n): a_i\in A_i\}$。

**系**：$A,B$ 可數 ⇒ $A\times B$ 可數。 [▶ 45:45](https://youtu.be/MJ89EBReLDw?t=2745)

**理由**：$A\times B$ 排成和聯集一樣的方陣，第 $j$ 列是 $(a_1,b_j),(a_2,b_j),(a_3,b_j),\dots$。index 和 Thm 3.4 一樣，所以可數。 [▶ 46:20](https://youtu.be/MJ89EBReLDw?t=2780)

**Theorem 3.5**：$A_1,\dots,A_n$ 可數 ⇒ $A_1\times\cdots\times A_n$ 可數。

**證明**：$A_1\times A_2\times A_3=(A_1\times A_2)\times A_3$，兩個可數集的乘積可數；由歸納法得證。 $\square$ [▶ 51:25](https://youtu.be/MJ89EBReLDw?t=3085)

---

## 6. 無窮乘積：$\mathbb N\times\mathbb N\times\cdots$ 和實數一樣多

### 6.1 無窮乘積不再可數

[▶ 52:31](https://youtu.be/MJ89EBReLDw?t=3151)

有窮個可數集的乘積可數。那**無窮**個可數集的乘積呢？

**Remark**：$A_n$ 可數 $\forall n$ $\not\Rightarrow$ $\prod_{n=1}^\infty A_n$ 可數。

**例** [▶ 53:09](https://youtu.be/MJ89EBReLDw?t=3189)：用二進位看就「破功」了。$x\in[0,1]$ 可寫成 $x=0.\alpha_1\alpha_2\cdots$，$\alpha_i=0$ 或 $1$。令 $A_n=\{0,1\}$，每個只有兩個元素；但 $\prod_{n=1}^\infty A_n$ 和 $[0,1]$ 對射，所以不可數。

【口頭】[▶ 54:31](https://youtu.be/MJ89EBReLDw?t=3271) 只有兩個元素的集合，無窮乘積之後都變成不可數，何況每一個都有無窮多個元素的 $\mathbb N$。所以 $\mathbb N\times\mathbb N\times\cdots$ 顯然比 $[0,1]$「大」，當然不可數。那不可數，**到底多大**？

> ⚠️ 待確認：「$\prod\{0,1\}$ 和 $[0,1]$ 對射」嚴格說要處理 $0.0111\cdots=0.1000\cdots$ 這種雙重表示（可數個例外）。課堂和講義都直接說「對射」；更精確的說法要用下一集的 CDSB 定理。

### 6.2 Theorem 3.6

[▶ 56:46](https://youtu.be/MJ89EBReLDw?t=3406)

**Theorem 3.6**：設 $\mathbb N$ 為自然數集，$S=\mathbb N\times\mathbb N\times\cdots$，則 $S$ 的基數和實數相同。

【口頭】令人訝異：它和實數一樣多。

**分析**：

1. 取 $\mathbf x\in S$，$\mathbf x=(n_1,n_2,n_3,\dots)$，$n_i\in\mathbb N$。要把它 1-1 onto 地對應到 $(0,1)$ 中的實數。 [▶ 57:45](https://youtu.be/MJ89EBReLDw?t=3465)
2. 反過來看：取 $y\in(0,1)$，用**二進位**表示 $y=0.\alpha_1\alpha_2\cdots$，$\alpha_i\in\{0,1\}$。觀察 1 出現的位置。例如 [▶ 59:16](https://youtu.be/MJ89EBReLDw?t=3556)
$$
y=0.\underbrace{01}_{2}\,\underbrace{001}_{3}\,\underbrace{0001}_{4}\,\underbrace{1}_{1}\,\underbrace{1}_{1}\,\underbrace{01}_{2}\,\underbrace{01}_{2}\cdots
$$
每段「若干個 0 後接一個 1」的長度記下來，得自然數列 $(2,3,4,1,1,2,2,\dots)\in S$，就對應到 $y$。 [▶ 1:00:25](https://youtu.be/MJ89EBReLDw?t=3625)
3. **問題**：若 $y$ 的展開中 1 只出現有限次（例 $\frac12=0.1000\cdots$），之後 1 就「缺席」了，得不到無窮數列。所以採用**以下這種表示**：$\frac12=0.0111\cdots$，讓 1 無窮次出現。 [▶ 1:00:55](https://youtu.be/MJ89EBReLDw?t=3655)
   - 講義例：$\frac5{16}=0.0101000\cdots$（捨）$=0.01001111\cdots$（取）。
   - 這樣 $\frac12=0.0111\cdots$ 對應 $(2,1,1,1,\dots)$。 [▶ 1:01:55](https://youtu.be/MJ89EBReLDw?t=3715)
4. 反之，$(n_1,n_2,n_3,\dots)$ 對應到 [▶ 1:03:32](https://youtu.be/MJ89EBReLDw?t=3812)
$$
0.\underbrace{0\cdots01}_{n_1\text{ 位}}\underbrace{0\cdots01}_{n_2\text{ 位}}\underbrace{0\cdots01}_{n_3\text{ 位}}\cdots
$$
5. 這種對應是 1-1 且 onto，所以 $S$ 和 $(0,1)$ 基數相同，而 $(0,1)$ 和 $\mathbb R$ 一樣。 $\square$ [▶ 1:04:02](https://youtu.be/MJ89EBReLDw?t=3842)

【講義補充】講義說「又 $1=1.000\cdots=0.111\cdots$，因此 1 必須考慮進來。故數列 $(2,3,1,1,1,\dots)$ 對應到 $\frac5{16}$，$(1,1,1,\dots)$ 對應到 1，此對應為一對一，且把 $S$ 映成 $(0,1]$。」

> ⚠️ 待確認：課堂說映到 $(0,1)$；講義說映成 $(0,1]$（$(1,1,1,\dots)\mapsto0.111\cdots=1$）。以講義為準。

**系**（講義）：若 $A_n$ 為無窮可數集 $\forall n$，則 $\prod A_n$ 的基數與實數相同。

---

## 7. $\mathbb R\times\mathbb R\times\cdots$ 也和實數一樣多

[▶ 1:05:02](https://youtu.be/MJ89EBReLDw?t=3902)

再往上問：若 $A_n$ 的基數和實數相同，$\prod A_n$ 的基數是不是應該比實數大？

**Theorem 3.7**：$T=\mathbb R\times\mathbb R\times\cdots$，則 $T$ 的基數與實數相同。 [▶ 1:06:24](https://youtu.be/MJ89EBReLDw?t=3984)

【口頭】[▶ 1:07:23](https://youtu.be/MJ89EBReLDw?t=4043) 顯然 $A=\{(x,0,0,\dots)\}\subset T$，$A$ 和 $\mathbb R$ 無異，而 $T$ 看起來比 $A$ 大太多了。「可是無窮世界有時候會令你頭昏腦脹」——它跟實數的個數是一樣的。

**分析** [▶ 1:10:51](https://youtu.be/MJ89EBReLDw?t=4251)：

1. $\mathbf x\in T$，$\mathbf x=(x_1,x_2,x_3,\dots)$，$x_n\in\mathbb R$。
2. 由 Thm 3.6，$\mathbb R$ 和 $S=\mathbb N\times\mathbb N\times\cdots$ 對射，所以每個 $x_n$ 一對一映到一組自然數列 [▶ 1:12:25](https://youtu.be/MJ89EBReLDw?t=4345)
$$
x_n\mapsto(k_{n,1},k_{n,2},k_{n,3},\dots),\quad k_{n,j}\in\mathbb N .
$$
3. 把這些數列寫成**無窮方陣**（matrix），記作 $A(\mathbf x)$；$M$ 表一切這種自然數無窮方陣的集合。$A:\mathbf x\mapsto A(\mathbf x)$ 是 $T\to M$ 的對射。 [▶ 1:14:47](https://youtu.be/MJ89EBReLDw?t=4487)
$$
A(\mathbf x)=\begin{pmatrix}
k_{11}&k_{12}&k_{13}&k_{14}&\cdots\\
k_{21}&k_{22}&k_{23}&k_{24}&\cdots\\
k_{31}&k_{32}&k_{33}&k_{34}&\cdots\\
\vdots&&&&\ddots
\end{pmatrix}
$$
4. 依斜對角線的箭頭方向，把方陣**拉成一個數列** [▶ 1:20:54](https://youtu.be/MJ89EBReLDw?t=4854)
$$
\mathbf y=(k_{11},k_{12},k_{21},k_{31},k_{22},k_{13},k_{14},k_{23},k_{32},k_{41},\dots)\in S .
$$
這也是一對一、映成，把方陣映成 $S$。
5. 綜合：$T\to M\to S$，每一步都是對射，所以 $T$ 和 $S$ 基數相同；由 Thm 3.6，$T$ 的基數與實數相同。 $\square$ [▶ 1:23:50](https://youtu.be/MJ89EBReLDw?t=5030)

【Q&A】[▶ 1:25:28](https://youtu.be/MJ89EBReLDw?t=5128) 學生對中間的步驟有疑問（逐字稿聽不清）。老師原本在黑板上多寫了一步：把 $T$ 先映到「$S$ 的可數乘積」，發現「這樣寫不大恰當」——那一步的基礎集合不對、乘起來會有麻煩。改成**直接**把每個 $x_n$ 對應的數列放進方陣（第 3 步），避開那一步。 [▶ 1:30:02](https://youtu.be/MJ89EBReLDw?t=5402)

**應用預告** [▶ 1:32:21](https://youtu.be/MJ89EBReLDw?t=5541)：習題三第 17 題要求 $\#C[0,1]=c$（$[0,1]$ 上連續函數集的基數）。連續函數由它在有理點上的值決定，有理點可數；在每個有理點上放一條實數軸，連續函數在上面取值（雖然不能亂取）。所以 $C[0,1]$ 比 $T$ 小、比實數多，而 $T$ 和實數一樣多——那它是不是和實數一樣多？這就要用下一個定理。

---

## 8. 下集預告：CDSB 定理的由來

[▶ 1:33:21](https://youtu.be/MJ89EBReLDw?t=5601)

**問題**：$A\supset B\supset C$，若 $A\sim C$，是否 $A\sim B$？

【口頭】在有窮世界這當然對；在無窮世界這不是那麼容易回答的問題。

**歷史**（課堂和講義 §3.4 一致） [▶ 1:35:14](https://youtu.be/MJ89EBReLDw?t=5714)：

- Cantor 研究集合論時碰到這個問題，他的證明用了 Axiom of Choice，他覺得應該有更簡潔的辦法，可是想不出來。
- Dedekind 1887 年證明了，但沒有發表。
- Cantor 1895 年在 Seminar 上提出這個問題；Schröder 發表證明，後來被發現有瑕疵。
- Seminar 中的學生 Bernstein 1897 年提出證明，不需用 Axiom of Choice；Cantor 很欣賞，把它宣布出去。
- E. Borel 1898 年的書稱它為 Schröder–Bernstein 定理，名稱沿用至今。講義為了紀念這些人，稱為 **CDSB 定理**。

【口頭】[▶ 1:37:22](https://youtu.be/MJ89EBReLDw?t=5842) 有些事情就是掛出名人：三次方程式的解叫 Cardano 公式，真正原始的發明者是 Tartaglia。

---

## 9. 一頁速查表

- **$A\sim B$**：存在 1-1 onto $f:A\to B$。**可數**：$\sim\mathbb N$（以後含有限集）。$\#\mathbb N=\aleph_0$。
- **Thm 3.1** $\mathbb Q\cap(0,1)$ 可數：依分母 $p=2,3,\dots$ 列出，每個分母有限個。
- **Thm 3.2** $(0,1)$ 不可數：對角線法。**關鍵一步**：$\beta_n=5$（$\alpha_{nn}\ne5$）或 $6$（$\alpha_{nn}=5$），避開 0、9 的進位問題；不取循環 9。
- **區間套證法**：每次**三等分**，取不含 $x_n$ 的那段；交點不在表上。
- **Thm 3.3** 可數集的子集可數：依序檢驗、撿出 $x_{n_1},x_{n_2},\dots$。
- **Thm 3.4** 可數個可數集的聯集可數：方陣斜對角線編號。系：$\mathbb Q$ 可數；無理數不可數。
- **Thm 3.5** 有限乘積可數：$A\times B$ 同 Thm 3.4，再歸納。
- **無窮乘積不一定可數**：$\prod\{0,1\}\sim[0,1]$。
- **Thm 3.6** $\mathbb N^{\mathbb N}\sim\mathbb R$：$(n_1,n_2,\dots)\leftrightarrow0.\underbrace{0\cdots01}_{n_1}\underbrace{0\cdots01}_{n_2}\cdots$（二進位，取 1 出現無窮次的表示）。
- **Thm 3.7** $\mathbb R^{\mathbb N}\sim\mathbb R$：$T\to$ 自然數無窮方陣 $M\to$ 斜對角線拉直 $\to S$。

---

## 10. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| $A\supset B\supset C$，$A\sim C$ ⇒ $A\sim B$？ | 第 7 集 CDSB 定理（剝洋蔥法、溯源法） |
| 比實數更大的集合？$\#C[0,1]$ | 第 8 集「九霄雲外更有天」：冪集、$2^{\aleph_0}=c$ |
| 對角線法 | 第 8 集證明 $[0,1]$ 上一切函數集比 $\mathbb R$ 大、Cantor 定理 $\#\mathcal P(S)>\#S$ |
| 「$\bigcup A_n$ 真的是集合嗎？」 | 第 9 集「集合論的公理化」 |
| 有理數稠密、可數 | 第 43 集起 Riemann 積分、測度為 0 的集合（習題三第 5 題） |

---

## 附：本集一句話總結

> **有理數雖密卻可數（依分母列出），實數卻不可數（對角線法或三等分區間套）；更驚人的是 $\mathbb N\times\mathbb N\times\cdots$、甚至 $\mathbb R\times\mathbb R\times\cdots$ 都和 $\mathbb R$ 一樣多。**

---

## ⚠️ 待確認清單

1. [▶ 00:00](https://youtu.be/MJ89EBReLDw?t=0)–[▶ 03:13](https://youtu.be/MJ89EBReLDw?t=193) 開頭逐字稿是雜訊，§1 依講義重建；課堂開頭是否講了線段點數的故事不確定。
2. [▶ 11:09](https://youtu.be/MJ89EBReLDw?t=669) 老師說對角線法「大概是 1889 年」；常見記載是 1891 年。BRIEF 不用外部來源，照錄老師的說法並標示。
3. [▶ 53:09](https://youtu.be/MJ89EBReLDw?t=3189) $\prod\{0,1\}$ 和 $[0,1]$ 的「對射」要處理雙重表示，課堂沒有細講。
4. [▶ 1:04:02](https://youtu.be/MJ89EBReLDw?t=3842) Thm 3.6 的像：課堂說 $(0,1)$，講義說 $(0,1]$。
5. [▶ 1:25:28](https://youtu.be/MJ89EBReLDw?t=5128) 學生提問的內容聽不清，只能從老師的回答推測。
6. 上課日期：逐字稿和講義都沒寫（習題三日期為 2012.10.04）。

---

*筆記依據陳金次教授「高等微積分」單元 6 錄影逐字稿（whisper large-v3-turbo，1:38:35）與講義 `9_講義_集合論的公理化.pdf` 整理。*
