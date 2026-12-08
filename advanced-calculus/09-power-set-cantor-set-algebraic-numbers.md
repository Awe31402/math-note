---
course: 高等微積分（臺大數學系，101 學年度）
episode: 9
lecture: 單元 9
date: 待補
video: https://youtu.be/GCKsBDwbE6c
notes: 講義 `4_講義_實數的建構.pdf` Thm 2.4.1 p. 9（補證明）；`9_講義_集合論的公理化.pdf`（第三章）§3.5「九霄雲外更有天」pp. 11–12、§3.6「Cantor 的憂鬱」pp. 13–14、§3.7「代數數、超越數」pp. 14–17、§3.8 開頭 p. 18
---

# 第 9 集 · 單元 9：冪集、Cantor set、代數數與超越數 [▶ 影片](https://youtu.be/GCKsBDwbE6c)

← 上一集：[08](08-beyond-infinity-axioms-of-set-theory.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[10](10-epsilon-delta-language.md) →

> **課程**：高等微積分（Advanced Calculus），臺大數學系，NTU OCW 101 學年度 — 第 9 集
> **講者**：陳金次教授
> **來源**：YouTube 錄影逐字稿（1:35:22，whisper large-v3-turbo）＋ 講義 `9_講義_集合論的公理化.pdf` pp. 11–18
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【課堂討論】` 講者和學生的對話
> - `【講義補充】` 講義有、課堂沒講
> - `⚠️ 逐字稿缺字` 字幕聽錯；寫出原字幕和修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> **集數順序**：YouTube 播放清單上的「單元 9 集合論的公理化」，內容其實是**第 8 集的前一堂課**：它講 §3.5 後半–§3.7，第 8 集開頭說「不少同學對這個證明（函數集）一頭霧水」，就是在複習本集 [▶ 18:38](https://youtu.be/GCKsBDwbE6c?t=1118) 的證明，然後接著講 §3.8 公理化。建議**先讀本集，再讀第 8 集**。筆記保留播放清單的編號。

> ⚠️ 逐字稿缺字（整集通用）：「上確界」聽成「喪卻界／上闕階」，「實數」聽成「時數／磁數／十柱」，「對射」聽成「對色」，「1-1 onto」聽成「彎彎凹凸」，「基數（cardinality）」聽成「激素／Cartinality」，「冪集（power set）」聽成「密集合／Pawerset」，「aleph」聽成「alpha／aliphate」，「Cantor set」聽成「Kento Set／聖家集合」，「三進位」聽成「三敬畏」，「代數數」聽成「戴叔叔／帶素素」，「Gelfond–Schneider」聽成「Galvang-Shineyde」，「Hillary」聽成「Hillary」，「Norgay」聽成「Noget」，「林語堂」聽成「林旅堂」。以下一律用正確的字。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 補證：定理 2.4.1 的上確界](#1-補證定理-241-的上確界)
- [2. 比實數更大：$[0,1]$ 上的函數集](#2-比實數更大01-上的函數集)
- [3. Theorem 3.10：冪集的基數恆大於 $S$](#3-theorem-310冪集的基數恆大於-s)
- [4. 基數整理：$\aleph_0$、$c$、$c_1$、$c_2$……](#4-基數整理aleph_0cc_1c_2)
- [5. Cantor 的憂鬱：Cantor set 與連續統假設](#5-cantor-的憂鬱cantor-set-與連續統假設)
- [6. 代數數可數、超越數](#6-代數數可數超越數)
- [7. 選問題的品味](#7-選問題的品味)
- [8. 一頁速查表](#8-一頁速查表)
- [9. 與後續集數的連結](#9-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 講義 |
|---|---|---|
| 補證定理 2.4.1 | [▶ 00:00](https://youtu.be/GCKsBDwbE6c?t=0) | `4_講義` p. 9 |
| 函數集比 $\mathbb R$ 大 | [▶ 17:34](https://youtu.be/GCKsBDwbE6c?t=1054) | §3.5 p. 11 |
| Thm 3.10 冪集 | [▶ 28:01](https://youtu.be/GCKsBDwbE6c?t=1681) | p. 12 |
| 基數整理 | [▶ 34:54](https://youtu.be/GCKsBDwbE6c?t=2094) | p. 12 |
| Cantor set、CH、Cantor 的晚年 | [▶ 42:20](https://youtu.be/GCKsBDwbE6c?t=2540) | §3.6 pp. 13–14 |
| Hilbert 23 問題、ZF | [▶ 1:07:40](https://youtu.be/GCKsBDwbE6c?t=4060) | p. 13 |
| 代數數、超越數 | [▶ 1:14:30](https://youtu.be/GCKsBDwbE6c?t=4470) | §3.7 pp. 14–17 |
| 選問題的品味 | [▶ 1:32:46](https://youtu.be/GCKsBDwbE6c?t=5566) | p. 17 |

---

## 1. 補證：定理 2.4.1 的上確界

[▶ 00:00](https://youtu.be/GCKsBDwbE6c?t=0)

【口頭】第 5 集證明「遞增有界實數列有上確界」時，最後一步（$\mathbf y$ 的班就是上確界）留給同學。老師說「要證明它是上確界確實有困難」，所以**把挑選的方式修改**：每次挑的那一項要「通吃」前一個數列的**所有項**，而且 index 要往後退。

**設定**：$\xi_1<\xi_2<\xi_3<\cdots$（已假設嚴格遞增），上方有界，$S=\{\xi_1,\xi_2,\dots\}$。每個 $\xi_k$ 取一位代表 $\mathbf x_k=\{x_{k,1},x_{k,2},x_{k,3},\dots\}$。 [▶ 01:10](https://youtu.be/GCKsBDwbE6c?t=70)

**修改後的挑選** [▶ 02:48](https://youtu.be/GCKsBDwbE6c?t=168)：

1. $y_1=x_{1,1}$。
2. $\xi_1<\xi_2$，由 Lemma 3.1，存在 $x_{2,n_2}$ 使 $x_{2,n_2}>x_{1,n}$，$\forall n$——「不只贏它（$y_1$），而且贏過它裡面任何一個」。令 $y_2=x_{2,n_2}$。 [▶ 03:18](https://youtu.be/GCKsBDwbE6c?t=198)
3. $\xi_2<\xi_3$，存在 $x_{3,n_3}$，**$n_3>n_2$**，使 $x_{3,n_3}>x_{2,n}$，$\forall n$。令 $y_3=x_{3,n_3}$。 [▶ 05:11](https://youtu.be/GCKsBDwbE6c?t=311)
   - 【口頭】「我希望它往後退，不要滯留在前面。」
4. 依此類推，得有理遞增數列 $\mathbf y=\{y_1,y_2,y_3,\dots\}$，$y_k=x_{k,n_k}$。令 $\alpha$ 為 $\mathbf y$ 所屬的班相應的實數。 [▶ 07:59](https://youtu.be/GCKsBDwbE6c?t=479)

**$\alpha$ 是 $S$ 的上確界** [▶ 09:15](https://youtu.be/GCKsBDwbE6c?t=555)：

**(1) $\alpha$ 是上界**：要證 $\xi_n\le\alpha$，$\forall n$。 [▶ 10:51](https://youtu.be/GCKsBDwbE6c?t=651)
$y_{n+1}=x_{n+1,n_{n+1}}>x_{n,j}$，$\forall j$；而 $\alpha\ge y_{n+1}$（$\alpha$ 對應的數列以 $y_{n+1}$ 為其中一項）。所以 $\alpha\ge x_{n,j}$，$\forall j$，即 $\alpha\ge\xi_n$。 [▶ 11:52](https://youtu.be/GCKsBDwbE6c?t=712)

**(2) $\alpha$ 是最小的**：

【課堂討論】[▶ 13:02](https://youtu.be/GCKsBDwbE6c?t=782) 老師先寫「若 $\beta>\alpha$，則 $\beta$ 是 $S$ 的上界」（$\beta>\alpha\ge y_{n+1}>x_{n,j}$）。學生指出：這只說比 $\alpha$ 大的都是上界，沒說 $\alpha$ 最小；應該證「**若 $\beta<\alpha$，則 $\beta$ 不是上界**」。老師：「對，應該這樣講，謝謝。」 [▶ 15:12](https://youtu.be/GCKsBDwbE6c?t=912)

若 $\beta<\alpha$，則存在 $y_k>\beta$。$y_k=x_{k,n_k}$ 是 $\xi_k$ 代表數列的一項，所以 $\xi_k\ge y_k>\beta$。故 $\beta$ 不是 $S$ 的上界。 $\square$ [▶ 15:43](https://youtu.be/GCKsBDwbE6c?t=943)

【口頭】[▶ 14:03](https://youtu.be/GCKsBDwbE6c?t=843) 關鍵：「你不要只吃前面那一個，要通吃，這樣那個論證才會簡單。」

> 以下**不是逐字稿內容**，是補兩個小步驟：
> - 「$\beta<\alpha$ ⇒ 存在 $y_k>\beta$」：若所有 $y_k\le\beta$，取 $\beta$ 代表數列的上界 $q\in\mathbb Q$，則 $q\ge\beta\ge y_k$，$q$ 是 $\mathbf y$ 的上界，於是 $\beta$ 的上界集包含於 $\mathbf y$ 的上界集，$\alpha\le\beta$，矛盾。
> - 「$x_{k,j}\le\xi_k$」：$\xi_k$ 的代表數列遞增趨近 $\xi_k$，每一項都不超過它。

（第 5 集筆記 §3 的對應段落已加註指向這裡。）

---

## 2. 比實數更大：$[0,1]$ 上的函數集

[▶ 17:34](https://youtu.be/GCKsBDwbE6c?t=1054)

上次講無窮大之外還有無窮大。到目前為止看到最大的無窮大是實數的個數。有沒有比實數更大的？有。

**例**：$S=\{f\mid f\text{ 為定義於 }[0,1]\text{ 上的實函數}\}$，則 $\#S>\#\mathbb R$。

**證明**（Cantor diagonal process） [▶ 20:23](https://youtu.be/GCKsBDwbE6c?t=1223)：

1. 若存在對射 $\phi$ 把 $[0,1]$（與 $\mathbb R$ 同基數）映到 $S$，$x\mapsto f_x$。 [▶ 21:13](https://youtu.be/GCKsBDwbE6c?t=1273)
2. 令 $g(x)=f_x(x)+1$。「所謂 diagonal process 就是在對角線那一點把它破壞掉，讓它跟原來那個函數不一樣。」 [▶ 22:26](https://youtu.be/GCKsBDwbE6c?t=1346)
3. $g$ 為定義在 $[0,1]$ 上的實函數，$g\in S$；$\phi$ 為對射，所以存在 $t$ 使 $\phi(t)=f_t=g$。 [▶ 24:12](https://youtu.be/GCKsBDwbE6c?t=1452)
4. 在 $t$ 這一點：$f_t(t)=g(t)=f_t(t)+1$，矛盾。 [▶ 25:17](https://youtu.be/GCKsBDwbE6c?t=1517)
5. 而常數函數 $A$ 已經可以和 $\mathbb R$ 1-1 onto 對應，$A\subset S$，所以 $S$ 比 $\mathbb R$ 大很多。 $\square$ [▶ 26:22](https://youtu.be/GCKsBDwbE6c?t=1582)

（第 8 集開頭重講了一次這個證明。）

---

## 3. Theorem 3.10：冪集的基數恆大於 $S$

[▶ 28:01](https://youtu.be/GCKsBDwbE6c?t=1681)

**Theorem 3.10**：設 $S$ 為給定集合，$\mathcal P(S)=\{A\mid A\subset S\}$ 為其冪集（power set）。則 $\mathcal P(S)$ 的基數恆大於 $S$ 的基數。

**證明**：

1. **$S$ 可以 1-1 映進 $\mathcal P(S)$** [▶ 29:13](https://youtu.be/GCKsBDwbE6c?t=1753)：令 $B=\{\{x\}\mid x\in S\}$（只有一個元素的子集），則 $B\sim S$，$B\subsetneq\mathcal P(S)$。
2. **不能對射**：若 $\phi:S\to\mathcal P(S)$ 為對射，$x\mapsto\phi(x)\subset S$。 [▶ 30:27](https://youtu.be/GCKsBDwbE6c?t=1827)
3. 令 $A=\{x\in S\mid x\notin\phi(x)\}$：$x$ 不落在它的像那個集合裡面，這種點叫出來。$A\in\mathcal P(S)$，故存在 $a\in S$ 使 $\phi(a)=A$。 [▶ 31:40](https://youtu.be/GCKsBDwbE6c?t=1900)
4. 只有兩種情況： [▶ 33:12](https://youtu.be/GCKsBDwbE6c?t=1992)
   - (i) $a\in A$：則 $a\notin\phi(a)=A$（by definition of $A$），矛盾。
   - (ii) $a\notin A=\phi(a)$：則 $a$ 滿足 $A$ 的條件，$a\in A$，矛盾。
5. 故 $\mathcal P(S)$ 的基數大於 $S$ 的基數。 $\square$ [▶ 34:54](https://youtu.be/GCKsBDwbE6c?t=2094)

> ⚠️ 逐字稿缺字：[▶ 43:55](https://youtu.be/GCKsBDwbE6c?t=2635) 「應該改成 $\phi(a)=A$，他把一個 element 對應到這個集合」——老師訂正黑板上的寫法。

---

## 4. 基數整理：$\aleph_0$、$c$、$c_1$、$c_2$……

[▶ 34:54](https://youtu.be/GCKsBDwbE6c?t=2094)

- $\mathbb N$：自然數集；以 $\#A$ 表 $A$ 的基數。
- $\aleph_0=\#\mathbb N$（讀作 aleph zero）。【口頭】aleph 是希伯來文第一個字母，大概相當於英文的 N；可能 Cantor 一開始就用它，數學上通用。$\aleph_0$ 是第一個無窮大，可數的，又稱 countable infinity。 [▶ 36:04](https://youtu.be/GCKsBDwbE6c?t=2164)
- $c=\#\mathbb R$，是目前出現的第二個無窮大，不可數；$\mathbb R$ 是連續的，所以又稱 continuous infinity——為什麼用 $c$ 就是這個意思。 [▶ 42:20](https://youtu.be/GCKsBDwbE6c?t=2540)

我們有：

1. $\#\mathbb Q=\aleph_0$（定理 3.1）
2. $(\aleph_0)^n=\aleph_0$，$n\in\mathbb N$（定理 3.5）
3. $2^{\aleph_0}=c$：$(0,1)$ 中的實數用二進位表示，每一位有 0 或 1 兩個選法，共 $2^{\aleph_0}$ 個。 [▶ 37:13](https://youtu.be/GCKsBDwbE6c?t=2233)
4. $c^n=c$，$\forall n\in\mathbb N$（習題）
5. $(\aleph_0)^{\aleph_0}=c$（定理 3.6，$\mathbb N\times\mathbb N\times\cdots\sim\mathbb R$） [▶ 38:16](https://youtu.be/GCKsBDwbE6c?t=2296)
6. $c^{\aleph_0}=c$（定理 3.7）
7. $c_1=2^c>c$（$c_1=\#\mathcal P(\mathbb R)>\#\mathbb R$，定理 3.10）。【口頭】冪集中每一點有兩種選擇：取或不取，所以 $\#\mathcal P(\mathbb R)=2^c$。 [▶ 39:33](https://youtu.be/GCKsBDwbE6c?t=2373)
8. 設 $\mathcal P_1(A)=\mathcal P(A)$，$\mathcal P_2(A)=\mathcal P(\mathcal P(A))$，……，$\mathcal P_n(A)=\mathcal P(\mathcal P_{n-1}(A))$，令 $c_n=\#\mathcal P_n(\mathbb R)$，則 $c_1<c_2<\cdots$（定理 3.10），$c_2=2^{c_1}$…… [▶ 40:43](https://youtu.be/GCKsBDwbE6c?t=2443)

所謂「山外青山樓外樓，九霄天外更有天」：無窮大之外更有無窮大，永無止境！

---

## 5. Cantor 的憂鬱：Cantor set 與連續統假設

### 5.1 問題

[▶ 41:50](https://youtu.be/GCKsBDwbE6c?t=2510)

Cantor 把無窮大分級後，很自然地問：在 countable infinity 和 continuous infinity 之間，是否存在另一種 infinity？即：是否存在無窮集合 $A\subset\mathbb R$，$A$ 既不能和 $\mathbb N$ 對射，也不能和 $\mathbb R$ 對射？

【口頭】「如果是你，你也會問這個問題。」這個問題耗盡 Cantor 的心思，他晚年在精神崩潰邊緣，老師猜可能和這個問題有關：一方面外在環境，一方面自己的 conjecture 做不出來。結果這個問題「不能被證明也不能被否定」，就像平行公理——兩千年多少聰明豪傑在裡面耗盡青春。 [▶ 42:50](https://youtu.be/GCKsBDwbE6c?t=2570)

### 5.2 Cantor set

[▶ 47:01](https://youtu.be/GCKsBDwbE6c?t=2821)

為了創建這樣的集合，Cantor 把 $[0,1]$ 三等份：

1. 挖去中間的開區間 $A_1=\left(\frac13,\frac23\right)$。 [▶ 48:14](https://youtu.be/GCKsBDwbE6c?t=2894)
2. 剩下的 $\left[0,\frac13\right]$、$\left[\frac23,1\right]$ 分別三等分，各自挖去中間的開區間 $\left(\frac19,\frac29\right)$、$\left(\frac79,\frac89\right)$，令 $A_2$ 為這兩個開區間的聯集。 [▶ 49:14](https://youtu.be/GCKsBDwbE6c?t=2954)
3. 依此類推，以致無窮。剩下來的集合 $E=[0,1]-\bigcup_{n=1}^\infty A_n$ 稱為 **Cantor set**。

**挖掉多少**（$\|A_n\|$ 表 $A_n$ 的長度） [▶ 52:05](https://youtu.be/GCKsBDwbE6c?t=3125)：

$$
\|A_1\|=\frac13,\quad \|A_2\|=2\cdot\frac1{3^2},\quad \|A_3\|=2^2\cdot\frac1{3^3},\quad\dots,\quad \|A_n\|=\frac{2^{n-1}}{3^n}
$$

$$
\text{挖去的總長度}=\frac13\left[1+\frac23+\left(\frac23\right)^2+\cdots\right]=\frac13\cdot\frac1{1-\frac23}=1 .
$$

Cantor 心想：幾乎把 $[0,1]$ 挖空了，它應該比 $[0,1]$ 少得可憐。

【口頭】[▶ 53:42](https://youtu.be/GCKsBDwbE6c?t=3222) 老師引一句名言：「得意的時候高興一天就好。」Cantor 連這一天都沒有。

**留下來的數是什麼？** [▶ 55:03](https://youtu.be/GCKsBDwbE6c?t=3303) $x\in E$ 表示它每次都沒有被挖走，即每次都留在剩餘兩個閉區間中的一個：二選一。挖 $n$ 次後 $x$ 所在的閉區間為 $I_n$，$|I_n|=3^{-n}\to0$，由區間套定理 $\{x\}=\bigcap I_n$。$x$ 與區間列 $I_1\supset I_2\supset\cdots$ 一一對應，每個 $I_n$ 有二種選擇，所以 $x$ 和 $(0,1)$ 中的二進位實數可以對射。**因此 $E$ 的基數和實數同！**

**用三進位看** [▶ 56:52](https://youtu.be/GCKsBDwbE6c?t=3412)：$x=0.\alpha_1\alpha_2\alpha_3\cdots$（三進位）。挖去 $\left(\frac13,\frac23\right)$ 就是挖去 $\alpha_1=1$ 的數，所以留下的 $\alpha_1\in\{0,2\}$；同理 $\alpha_2,\alpha_3,\dots\in\{0,2\}$。把 2 換成 1，就是 $[0,1]$ 中數的二進位表示。

> ⚠️ 逐字稿缺字：[▶ 1:00:16](https://youtu.be/GCKsBDwbE6c?t=3616) 學生問端點（如 $\frac13=0.1000\cdots_3=0.0222\cdots_3$）怎麼辦。老師：沒關係，那些點是 countable，對留下來的點的基數沒有影響。

「怎麼辦？」

### 5.3 Continuum Hypothesis

[▶ 1:01:18](https://youtu.be/GCKsBDwbE6c?t=3678)

Cantor 花了許多時間和精力要建構這樣的集合，一直沒成功。最後他認定：**「這個集合是不存在的！」** 這就是有名的 **Continuum Hypothesis（連續統假設）**。【口頭】他敢這樣假設，表示花了很多心思，慢慢了解這個集合應該不存在。Cantor 轉而要證明這個 conjecture，廢寢忘食、絞盡腦汁，終究沒有成功。 [▶ 1:02:27](https://youtu.be/GCKsBDwbE6c?t=3747)

【口頭】[▶ 1:06:31](https://youtu.be/GCKsBDwbE6c?t=3991) 為什麼叫 continuum：$c$ 是 $\mathbb R$，continuous；$\aleph_0$ 是 discrete。從 discrete 的無窮大一下子跳到 continuous 的無窮大。

- **1900 年**第一屆國際數學大會在巴黎舉行，Hilbert 提出影響深遠的 **23 個問題**，第一個問題就是 CH 到底對不對。20 世紀數學很大部分的發展都和這 23 個問題息息相關。 [▶ 1:07:40](https://youtu.be/GCKsBDwbE6c?t=4060)
- **1940 年** Gödel 證明 CH 和現有集合論公理**相容**（不會矛盾）；更難的「是否**獨立**」要到 **1963 年**（Paul Cohen）。 [▶ 1:09:12](https://youtu.be/GCKsBDwbE6c?t=4152)
- **ZF 系統** [▶ 1:11:06](https://youtu.be/GCKsBDwbE6c?t=4266)：Z 是 Zermelo（【口頭】幫 Cantor 整理遺稿的數學家），1908 年提出 7 個集合論公理；處理更複雜的問題時不足，Fraenkel 又加上兩個。在這個系統裡 CH 既不能被證明，也不能被否定——要嘛接受，要嘛不接受，就跟平行公理一樣。
- 【口頭】[▶ 1:12:39](https://youtu.be/GCKsBDwbE6c?t=4359) 現在的數學接受 CH：從自然數到實數之間沒有另一種無窮大。也可以像非歐幾何那樣承認中間有另一種無窮大，但那套數學沒人做；老師問過學邏輯的朋友，那會做出一些奇奇怪怪、和經驗不相符的東西。

【講義補充】1904 年第三屆國際數學大會在 Heidelberg 舉行，來自 Budapest 的 Kőnig 宣稱他 disprove 了 Cantor 的 conjecture；他講完，第二天 Zermelo 就提出他的質疑，最後 Kőnig 撤回了自己的論文。

### 5.4 Cantor 的晚年

[▶ 1:03:54](https://youtu.be/GCKsBDwbE6c?t=3834)

【口頭】外在的批判，尤其柏林大學 Kronecker 的排擠（講義：Kronecker 用 "Corrupter of Youth" 形容他，Poincaré 公開表明 *"Most of the ideas of Cantorian set theory should be banished from mathematics once and for all"*）；Cantor 有四五個小孩，1904 年最疼愛的小兒子去世。精神每況愈下，約 1911 年起長期住在療養院，又碰上第一次世界大戰，生活窮困，1918 年在療養院過世。「想來也是令人惋惜」：他是新觀念的開拓者，那個時代很多數學家無法接受；邏輯系統的思維架構和文獻都不足，「雖然他是一代大師，碰到這樣的問題，也只好得了憂鬱症。」 [▶ 1:04:25](https://youtu.be/GCKsBDwbE6c?t=3865)

【講義補充】到俄國 Saint Petersburg 旅遊，Cantor 的故居門旁掛著一塊黑色銅板：*"In this building was born and lived from 1845–1955 the great mathematician and the creator of set theory Georg Cantor"*（俄翻英）。⚠️ 待確認：「1845–1955」和講義 §3.1 寫的 Cantor 生卒年（1845–1918）不合，應是筆誤。

---

## 6. 代數數可數、超越數

[▶ 1:05:19](https://youtu.be/GCKsBDwbE6c?t=3919)、[▶ 1:14:30](https://youtu.be/GCKsBDwbE6c?t=4470)

$\sqrt2$ 雖是無理數，但它有個規範，滿足方程式 $x^2-2=0$。

**定義**：稱 $P_n(x)=a_nx^n+a_{n-1}x^{n-1}+\cdots+a_0$ 為**整係數多項式**，若 $a_j\in\mathbb Z$，$\forall j$。稱 $x\in\mathbb R$ 為**代數數**（algebraic number），若它滿足某一整係數多項式方程式 $P_n(x)=0$；稱 $x$ 為**超越數**（transcendental number），若它不是代數數。

**歷史**：

- 第一個對超越數下定義的可能是 Euler。
- 【口頭】[▶ 1:16:58](https://youtu.be/GCKsBDwbE6c?t=4618) Liouville 1844 年首先證明超越數的存在——注意那時實數還沒建構（1860 年代才建構出來）。他於 1851 年證明
$$
\sum_{k=1}^\infty10^{-k!}=0.110001000\cdots
$$
為超越數：1 出現在第 $1!,2!,3!,\dots$ 位，「這個 1 跳得很厲害，跟階乘一樣跳」。當時相當轟動：果然有超越數。 [▶ 1:17:29](https://youtu.be/GCKsBDwbE6c?t=4649)
- 【講義補充】1873 年 Hermite 證明 $e$ 為超越數；1882 年 Lindemann 和 Weierstrass 證明 $\pi$ 為超越數。當時所知的超越數寥寥無幾。

【口頭】[▶ 1:20:16](https://youtu.be/GCKsBDwbE6c?t=4816) 人們以為超越數就這麼幾個。Cantor 用集合論去看代數數，發覺**代數數是可數的**——代數數少得可憐，原來超越數這麼多，給人很大的 shock。

**Theorem 3.11**：一切代數數集是可數的。

**證明** [▶ 1:21:38](https://youtu.be/GCKsBDwbE6c?t=4898)：

1. 固定 $n\in\mathbb N$，考慮整係數 $n$ 次方程式 $a_nx^n+a_{n-1}x^{n-1}+\cdots+a_0=0$（$a_n\ne0$，否則變成 $n-1$ 次）。係數 $(a_n,\dots,a_0)\in\mathbb Z^{n+1}$，整數可數，有限乘積可數（定理 3.5），所以所有這種多項式是可數的；每個多項式了不起 $n$ 個實根。 [▶ 1:22:44](https://youtu.be/GCKsBDwbE6c?t=4964)
2. 令 $S_n=\{x\in\mathbb R\mid x\text{ 滿足某一 }n\text{ 次整係數方程式}\}$。由 (1)，$S_n$ 是可數個有限集的聯集，可數，$\forall n$。 [▶ 1:25:06](https://youtu.be/GCKsBDwbE6c?t=5106)
3. 一切代數數集 $=\bigcup_{n=1}^\infty S_n$，可數個可數集的聯集，可數（定理 3.4）。 $\square$

**超越數不可數！** 原來我們所知道的實數少得可憐。【口頭】「大部分的實數都是我們不認識的。」 [▶ 1:27:07](https://youtu.be/GCKsBDwbE6c?t=5227)

**一些問題** [▶ 1:27:41](https://youtu.be/GCKsBDwbE6c?t=5261)：

- $2^{\sqrt2}$ 是超越數嗎？$3^{\sqrt5}$ 是超越數嗎？給定二代數數 $a,b$，$b$ 為無理數，$a^b$ 是超越數嗎？（當然 $a\ne0$ 或 $1$。）這是 Hilbert 23 個問題中的第 7 個。
- 34 年後有人這樣回答："Yes!" Gelfond（俄國數學家）和 Schneider 提出 **Gelfond–Schneider 定理**。 [▶ 1:29:21](https://youtu.be/GCKsBDwbE6c?t=5361)
- 有人心血來潮寫著 $0.123456789101112\cdots$，並問這是超越數嗎？（講義：有人回答了他：是的！） [▶ 1:29:53](https://youtu.be/GCKsBDwbE6c?t=5393)
- 至於 $e$ 和 $\pi$ 所衍生出來的數如 $\pi+e$、$\pi-e$、$\pi e$、$\pi/e$、$\pi^\pi$、$e^e$、$\pi^e$……是否為超越數，目前仍不得而知，僅 $e^\pi$ 可透過 Gelfond–Schneider 定理判定其為超越數（講義）。

【口頭】[▶ 1:31:01](https://youtu.be/GCKsBDwbE6c?t=5461) 這種問題問也問不完：超越數實在太多，隨便問一個數大概都是。老師也可以隨便問：$0.2357111317192329\cdots$（質數列）是超越數嗎？$0.(1!)(2!)(3!)\cdots$ 呢？

---

## 7. 選問題的品味

[▶ 1:32:46](https://youtu.be/GCKsBDwbE6c?t=5566)

【口頭】（濃縮，講義 p. 17）

- **要懂得選問題**：一個偉大的登山家不會看到山就想爬、創造踏過幾座百岳的紀錄。人類第一次登上 Everest 是 1953 年，紐西蘭的 Hillary 和雪巴人 Tenzing Norgay。有人問 Hillary 為何冒生命危險去登那座山，他答："Because it is there." 科學研究也是一樣，對知識的探尋不為什麼。 [▶ 1:33:16](https://youtu.be/GCKsBDwbE6c?t=5596)
- 但對知識的探尋不是看到山就爬。要有品味：什麼問題值得用生命去探尋。不要為了出名亂 publish paper——現在很多 paper 沒人看。 [▶ 1:33:48](https://youtu.be/GCKsBDwbE6c?t=5628)
- **有不為齋**：老師參觀林語堂故居，書齋名為「有不為齋」：人生很多事看得清楚，有些事不屑去做，不是為名為利，而是對自己有所期許。做學問也要「有不為」。 [▶ 1:34:22](https://youtu.be/GCKsBDwbE6c?t=5662)

【講義補充】不過，對 transcendental number 的追問，我以為宜適可而止。除非它顯得那麼獨特，或者牽涉到其他問題有待釐清，否則這類問題問也問不完。

---

## 8. 一頁速查表

- **補證 Thm 2.4.1**：挑 $y_{k+1}=x_{k+1,n_{k+1}}$ **大於 $\mathbf x_k$ 所有項**，且 $n_{k+1}>n_k$。上界：$\alpha\ge y_{n+1}>x_{n,j}$。最小：$\beta<\alpha$ ⇒ $\exists y_k>\beta$ ⇒ $\xi_k>\beta$。
- **$\#\{f:[0,1]\to\mathbb R\}>c$**：$g(x)=f_x(x)+1$。
- **Thm 3.10** $\#\mathcal P(S)>\#S$。**關鍵一步**：$A=\{x\mid x\notin\phi(x)\}=\phi(a)$，$a\in A\iff a\notin A$。
- **基數**：$\#\mathbb Q=\aleph_0$，$\aleph_0^n=\aleph_0$，$2^{\aleph_0}=c$，$c^n=c$，$\aleph_0^{\aleph_0}=c$，$c^{\aleph_0}=c$，$c_1=2^c>c$，$c_1<c_2<\cdots$。
- **Cantor set**：挖去總長 $\frac13\sum\left(\frac23\right)^k=1$，但三進位只用 0、2，$\#E=c$。
- **CH**：$\aleph_0$ 與 $c$ 之間無別的基數。Hilbert 第 1 問題；Gödel 1940 相容、Cohen 1963 獨立。
- **Thm 3.11** 代數數可數：$S_n$ = 可數個 $n$ 次整係數多項式 × 至多 $n$ 根，$\bigcup S_n$ 可數 ⇒ 超越數不可數。
- **Liouville** $\sum10^{-k!}$；Hermite $e$（1873）；Lindemann $\pi$（1882）；Gelfond–Schneider（Hilbert 第 7 問題）。

---

## 9. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 函數集比 $\mathbb R$ 大（複習）、ZFC 公理 | 第 8 集（播放清單順序在前，內容在後） |
| Cantor set：挖去長度 1 卻和 $\mathbb R$ 一樣多 | 第 43 集起 Riemann 積分、測度為 0 的集合；習題三第 12 題 |
| 冪集、Axiom of Powers | 第 8 集 A5 |
| 有理點稠密、可數 | 第 10 集起 ε–δ 語言、連續函數 |

---

## 附：本集一句話總結

> **冪集永遠比原集合大（$a\in A\iff a\notin A$ 的矛盾），所以無窮大之外更有無窮大；Cantor 挖空 $[0,1]$ 造出的 Cantor set 仍和實數一樣多，他終究證不出中間的無窮大不存在；而代數數只有可數個，大部分實數都是超越數。**

---

## ⚠️ 待確認清單

1. 播放清單把本集排在第 9，但內容是第 8 集的前一堂課（第 8 集開頭在複習本集 §2）。
2. 講義 Cantor 故居銅牌寫「1845–1955」，和講義自己寫的生卒年 1845–1918 不合，應是筆誤；筆記照引並標示。
3. [▶ 1:19:16](https://youtu.be/GCKsBDwbE6c?t=4756)–[▶ 1:20:16](https://youtu.be/GCKsBDwbE6c?t=4816) 逐字稿雜訊（「4分」「red sauce」），可能是講 Hermite（$e$）、Lindemann（$\pi$），依講義補。
4. 上課日期：逐字稿和講義都沒寫。

---

*筆記依據陳金次教授「高等微積分」單元 9 錄影逐字稿（whisper large-v3-turbo，1:35:22）與講義 `9_講義_集合論的公理化.pdf`、`4_講義_實數的建構.pdf` 整理。*
