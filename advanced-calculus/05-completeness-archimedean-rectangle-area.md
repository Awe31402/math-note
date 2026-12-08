---
course: 高等微積分（臺大數學系，101 學年度）
episode: 5
lecture: 單元 5
date: 待補
video: https://youtu.be/t-hpxfOxZXM
notes: 講義 `4_講義_實數的建構.pdf` Lemma 3.1 pp. 7–8、§2.4「實數的完備性」pp. 9–10、§2.5「長方形面積公式的證明」p. 11、§2.6「一個小問題」p. 12、§2.7「實數系的幾個基本性質」pp. 13–14、§2.8「讚嘆與省思」pp. 14–16
---

# 第 5 集 · 單元 5：實數的完備性、長方形面積、Archimedes 性質 [▶ 影片](https://youtu.be/t-hpxfOxZXM)

← 上一集：[04](04-construction-of-reals.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[06](06-uncountable-reals.md) →

> **課程**：高等微積分（Advanced Calculus），臺大數學系，NTU OCW 101 學年度 — 第 5 集
> **講者**：陳金次教授
> **來源**：YouTube 錄影逐字稿（1:59:05，whisper large-v3-turbo）＋ 講義 `4_講義_實數的建構.pdf` pp. 7–16
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【講義補充】` 講義有、課堂沒講
> - `⚠️ 逐字稿缺字` 字幕聽錯；寫出原字幕和修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：「實數」聽成「時數／十字／十數／石樹／死柱」，「完備性」聽成「丸背性／文貝心／完備精英」，「上確界」聽成「上卻界／上學界／上稅界」，「上界」聽成「上階／上解／上鍵」，「A 版／B 版」聽成「A 板／B 板」，「引理（Lemma）」聽成「例碼／類碼／lima」，「遞增」聽成「地增／增速列／幀數列」，「良序原理」聽成「良性原理／量序原理／量具原理」，「有理數」聽成「游理數／優離數／有鋁數」。以下一律用正確的字。

> **本集分兩段錄影**。[▶ 41:27](https://youtu.be/t-hpxfOxZXM?t=2487) 老師說：前半錄影之後「錄音出了狀況，所以重錄，重錄已經是一年以後」（衣服不同、頭髮更白）。後半從 Lemma 3.1 重新講起，和前半有部分**重複**（完備性 A、Archimedes 性質）。筆記把兩段合併整理，時間點兩段都附。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 完備性的兩個版本](#1-完備性的兩個版本)
- [2. Lemma 3.1](#2-lemma-31)
- [3. 定理 2.4.1：遞增有界的實數列有上確界](#3-定理-241遞增有界的實數列有上確界)
- [4. 完備性 B（上確界版）的證明](#4-完備性-b上確界版的證明)
- [5. 一個小問題：杯子是連續存在的嗎？](#5-一個小問題杯子是連續存在的嗎)
- [6. 長方形面積公式的證明](#6-長方形面積公式的證明)
- [7. Archimedes 性質與推論](#7-archimedes-性質與推論)
- [8. 良序原理與 $n\le x<n+1$](#8-良序原理與-nle-xn1)
- [9. 第二章總結：數的由來、讚嘆與省思](#9-第二章總結數的由來讚嘆與省思)
- [10. 一頁速查表](#10-一頁速查表)
- [11. 與後續集數的連結](#11-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 講義 |
|---|---|---|
| 完備性 A：遞增有界數列有上確界 | [▶ 01:11](https://youtu.be/t-hpxfOxZXM?t=71)、[▶ 51:35](https://youtu.be/t-hpxfOxZXM?t=3095) | §2.4 pp. 9–10 |
| 完備性 B：二分法 | [▶ 18:30](https://youtu.be/t-hpxfOxZXM?t=1110) | p. 10 |
| 一個小問題（杯子） | [▶ 28:15](https://youtu.be/t-hpxfOxZXM?t=1695) | §2.6 p. 12 |
| Archimedes 性質 | [▶ 32:34](https://youtu.be/t-hpxfOxZXM?t=1954)、[▶ 1:17:24](https://youtu.be/t-hpxfOxZXM?t=4644) | §2.7 p. 13 |
| Lemma 3.1（重錄段） | [▶ 43:02](https://youtu.be/t-hpxfOxZXM?t=2582) | pp. 7–8 |
| 長方形面積公式 | [▶ 1:05:43](https://youtu.be/t-hpxfOxZXM?t=3943) | §2.5 p. 11 |
| 良序原理、$n\le x<n+1$ | [▶ 1:26:43](https://youtu.be/t-hpxfOxZXM?t=5203) | §2.7 pp. 13–14 |
| 第二章總結、讚嘆與省思 | [▶ 1:36:10](https://youtu.be/t-hpxfOxZXM?t=5770) | §2.8 pp. 14–16 |

【口頭】符號約定 [▶ 00:00](https://youtu.be/t-hpxfOxZXM?t=0)：為了省黑板，寫 $\xi=\{x_1,x_2,\dots\}$ 表示「實數 $\xi$ 是一個班，從班上選出的一位同學是 $\{x_n\}$」。

---

## 1. 完備性的兩個版本

[▶ 01:11](https://youtu.be/t-hpxfOxZXM?t=71)

**完備性**（completeness）：實數的建構既成，有理數的坑洞已被填滿，完備性乃是順理成章之事（講義 p. 9）。

- **A 版**：任意有界遞增（實數）數列必有極限。即：若 $a_n\le a_{n+1}$、且存在 $k\in\mathbb R$ 使 $a_n\le k$，$\forall n$，則存在 $l\in\mathbb R$ 使 $\lim a_n=l$。
- **B 版**：任意上方有界的（實數）集合必有上確界（最小上界）。

下面的定理告訴我們：**完備性是由建構時所賦與的**。 [▶ 16:05](https://youtu.be/t-hpxfOxZXM?t=965)

---

## 2. Lemma 3.1

[▶ 43:02](https://youtu.be/t-hpxfOxZXM?t=2582)（重錄段；講義 pp. 7–8，上一集筆記 §6 已附）

**Lemma 3.1**：設 $\xi<\eta$，$\mathbf x=\{x_1,x_2,\dots\}\in\xi$，$\mathbf y=\{y_1,y_2,\dots\}\in\eta$。則存在 $y_j\in\mathbf y$ 使 $y_j>x_n$，$\forall n$。

【口頭】「$\eta$ 班裡一定有一個元素，把 $\xi$ 班那位同學的元素**全部吃定**。」 [▶ 44:13](https://youtu.be/t-hpxfOxZXM?t=2653)

**證明**：令 $\mathbf x^+,\mathbf y^+$ 分別是 $\mathbf x,\mathbf y$ 的上界集。

1. $\xi<\eta$ ⇒ $\mathbf y^+\subset\mathbf x^+$ 且 $\mathbf y^+\ne\mathbf x^+$（沒有等號，兩個集合不相等）。 [▶ 46:22](https://youtu.be/t-hpxfOxZXM?t=2782)
2. 所以存在 $\alpha\in\mathbb Q$，$\alpha\in\mathbf x^+$、$\alpha\notin\mathbf y^+$。 [▶ 48:10](https://youtu.be/t-hpxfOxZXM?t=2890)
3. $\alpha\notin\mathbf y^+$ ⇒ $\alpha$ 不是 $\mathbf y$ 的上界 ⇒ 存在 $y_j>\alpha$。
4. $\alpha\in\mathbf x^+$ ⇒ $x_n\le\alpha$，$\forall n$。
5. 由 3、4：$y_j>\alpha\ge x_n$，$\forall n$。 $\square$

**為什麼要嚴格的 $<$** [▶ 11:57](https://youtu.be/t-hpxfOxZXM?t=717)：若 $\xi=\eta$，例如 $\eta$ 選 $\{2,2,2,\dots\}$、$\xi$ 選 $\{1.9,1.99,1.999,\dots\}$（兩者同班，都是 2），$\eta$ 這位同學沒有任何一項比 $\xi$ 那位同學的所有項都大。

---

## 3. 定理 2.4.1：遞增有界的實數列有上確界

[▶ 03:31](https://youtu.be/t-hpxfOxZXM?t=211)、[▶ 51:35](https://youtu.be/t-hpxfOxZXM?t=3095)

**定理 2.4.1**：任意有界遞增**實數**數列必有上確界。

【口頭】[▶ 05:01](https://youtu.be/t-hpxfOxZXM?t=301) 注意：上一集的「數列」是**有理數**列（用來定義實數）；這裡是**實數**列——每一項 $\xi_n$ 本身是一個班。

**證明**：設 $\xi_1\le\xi_2\le\cdots$，$\xi_n\le K$（$K\in\mathbb R$）。

1. **(i) 若存在 $N$ 使 $\xi_N=\xi_{N+1}=\cdots$**：數列只有有限個值，$\xi_N$ 是最大元素，就是上確界。 [▶ 06:14](https://youtu.be/t-hpxfOxZXM?t=374)
2. **(ii) 否則**，數列中不等號出現無窮多次。把相等的項去掉（只保留其一），得到**嚴格遞增**的數列；新舊數列的上界集相同。所以不妨設一開始就有 $\xi_1<\xi_2<\xi_3<\cdots$。 [▶ 07:15](https://youtu.be/t-hpxfOxZXM?t=435)
3. 從每個 $\xi_k$ 的班中選一位同學 $\mathbf x_k=\{x_{k,1},x_{k,2},x_{k,3},\dots\}$。 [▶ 10:16](https://youtu.be/t-hpxfOxZXM?t=616)
4. **對角線式的挑選** [▶ 11:23](https://youtu.be/t-hpxfOxZXM?t=683)：
   - 令 $y_1=x_{1,1}$。
   - $\xi_1<\xi_2$，由 Lemma 3.1，$\mathbf x_2$ 中存在 $x_{2,n_2}>x_{1,j}$，$\forall j$。令 $y_2=x_{2,n_2}$。
   - $\xi_2<\xi_3$，$\mathbf x_3$ 中存在 $x_{3,n_3}>x_{2,j}$，$\forall j$。令 $y_3=x_{3,n_3}$。
   - 依此類推以致無窮，得有界遞增有理數列 $\mathbf y=\{y_1,y_2,y_3,\dots\}$，$y_1<y_2<y_3<\cdots$。
5. 令 $\zeta$ 為 $\mathbf y$ 所屬的實數（班）。則 $\zeta$ 即為 $\{\xi_1,\xi_2,\dots\}$ 的上確界。 [▶ 1:01:17](https://youtu.be/t-hpxfOxZXM?t=3677)

老師說第 5 步「自己回去補充」。 [▶ 16:05](https://youtu.be/t-hpxfOxZXM?t=965) **第 9 集開頭老師修改了挑選方式（$y_{k+1}$ 要大於 $\mathbf x_k$ 的所有項、index 往後退）並補完證明，見 [09 §1](09-power-set-cantor-set-algebraic-numbers.md#1-補證定理-241-的上確界)。**

> 以下**不是逐字稿內容**，是補完第 5 步（講義也只寫結論）：
> - **$\mathbf y$ 有界**：$y_k$ 是 $\mathbf x_k$ 的一項，所以 $y_k\le\xi_k\le K$；取 $K$ 的代表數列的一個有理上界即可。
> - **$\zeta$ 是上界**：固定 $k$。$y_{k+1}>x_{k,j}$，$\forall j$，所以 $\mathbf y$ 的任何上界都 $\ge y_{k+1}>x_{k,j}$，也是 $\mathbf x_k$ 的上界：$\mathbf y^+\subset\mathbf x_k^+$，即 $\xi_k\le\zeta$。
> - **$\zeta$ 是最小的**：設 $\eta\ge\xi_k$，$\forall k$，取代表 $\mathbf z\in\eta$。任取 $q\in\mathbf z^+$，則（作為實數）$q\ge\eta\ge\xi_k\ge y_k$，對所有 $k$；所以 $q\in\mathbf y^+$。即 $\mathbf z^+\subset\mathbf y^+$，$\zeta\le\eta$。

**推出完備性 A** [▶ 1:02:42](https://youtu.be/t-hpxfOxZXM?t=3762)：遞增有界數列的上確界 $\zeta$ 就是它的極限，$\zeta=\lim_{n\to\infty}\xi_n$。所以定理 2.4.1 實際上就是完備性 A（講義 Theorem 2.4.2）。

> ⚠️ 待確認：「上確界就是極限」需要極限的定義（對每個 $\varepsilon>0$，$\zeta-\varepsilon$ 不是上界，所以某項之後都在 $(\zeta-\varepsilon,\zeta]$ 裡）。課堂和講義都直接說「那個上確界就是數列的極限」，極限的嚴格定義要到第 10 集才講。

**再往下** [▶ 17:51](https://youtu.be/t-hpxfOxZXM?t=1071)：第一章已證

$$
\text{完備性 A}\Rightarrow\text{區間套定理}\Rightarrow\text{Bolzano–Weierstrass 定理}
$$

（講義 Theorem 2.4.3、2.4.4），這裡不再重複。

---

## 4. 完備性 B（上確界版）的證明

[▶ 18:30](https://youtu.be/t-hpxfOxZXM?t=1110)

**定理 2.4.5（完備性 B）**：設 $S\subset\mathbb R$，且存在 $K\in\mathbb R$ 使 $x\le K$，$\forall x\in S$。則 $S$ 有最小上界。

**證明**（用區間套；課堂和講義的開頭略有不同，這裡照課堂）：

1. 取 $b$ 為 $S$ 的上界，任取 $a\in S$。令 $a_1=a$，$b_1=b$，$m_1=\frac{a_1+b_1}2$。 [▶ 19:10](https://youtu.be/t-hpxfOxZXM?t=1150)
2. 兩種情況：
   - (i) $m_1$ 是 $S$ 的上界：令 $a_2=a_1$，$b_2=m_1$。 [▶ 19:49](https://youtu.be/t-hpxfOxZXM?t=1189)
   - (ii) $m_1$ 不是 $S$ 的上界：存在 $x_1\in S$，$x_1>m_1$。令 $a_2=x_1$，$b_2=b_1$。 [▶ 22:01](https://youtu.be/t-hpxfOxZXM?t=1321)

   令 $I_2=[a_2,b_2]$，$|I_2|\le\frac{b_1-a_1}2$。保持：**$a_2\in S$，$b_2$ 是上界**。
3. 依此類推以致無窮，得區間套 $I_n=[a_n,b_n]$，$I_1\supset I_2\supset\cdots$，[▶ 24:25](https://youtu.be/t-hpxfOxZXM?t=1465)
$$
|I_n|=b_n-a_n\le\frac{b_1-a_1}{2^{n-1}}\to0 .
$$
4. 由區間套定理，存在 $x_0\in\mathbb R$ 使 $\bigcap I_n=\{x_0\}$。$x_0$ 就是最小上界。 $\square$ [▶ 26:03](https://youtu.be/t-hpxfOxZXM?t=1563)

**想法** [▶ 27:06](https://youtu.be/t-hpxfOxZXM?t=1626)：$a_n$ 不超過上確界（取自 $S$），$b_n$ 是上界；區間越來越小，交於一點 $x_0$。$x_0$ 從左邊可以由 $S$ 中的元素逼近，從右邊可以由上界逼近，所以它就是上確界。老師說「你們自己去把它描述一下」。

> 以下**不是逐字稿內容**，是補完第 4 步：
> - **$x_0$ 是上界**：若有 $s\in S$ 使 $s>x_0$，因 $b_n\to x_0$，某個 $b_n<s$，與 $b_n$ 是上界矛盾。
> - **最小**：若 $\beta<x_0$ 是上界，因 $a_n\to x_0$，某個 $a_n>\beta$，而 $a_n\in S$，矛盾。
>
> 【講義補充】講義 p. 10 的寫法：若 $K$ 已是最小上界則「幸運已極」；否則取 $a_1\in S$、$b_1=K$，(i) $m_1$ 非上界：$a_2=m_1$；(ii) $m_1$ 為上界：$b_2=m_1$。講義版本的 $a_n$ 是「非上界」而不一定在 $S$ 裡，結論相同。

【口頭】[▶ 30:36](https://youtu.be/t-hpxfOxZXM?t=1836) 邏輯順序：B 版是從區間套來的，區間套是從 A 版來的，所以 B 版事實上是從 A 版來的；而 A 版是建構時就賦與的。國中老師說「數軸是連續的」，那個「連續」就是完備性：已經沒有洞了，補起來了。

---

## 5. 一個小問題：杯子是連續存在的嗎？

[▶ 28:15](https://youtu.be/t-hpxfOxZXM?t=1695)

【口頭】（講義 §2.6）人類因發現視覺有暫留作用（約 $\frac1{16}$ 秒）而有電影。看李小龍一拳把壞蛋打倒大家拍手叫好，其實那是斷斷續續的光影在眼前閃過。老師年輕時拿起一個杯子問：**我眼前看到的杯子是連續存在的嗎？** 「當然是，但請你給個說詞。」這有點接近哲學問題，老師不給答案，請大家自己想一想。

---

## 6. 長方形面積公式的證明

[▶ 1:05:43](https://youtu.be/t-hpxfOxZXM?t=3943)

回到兩千年前 Pythagoras 的苦惱。給定長方形 $S$，邊長 $a,b$，以 $|S|$ 表面積。要證 $|S|=ab$。

**(i) $a,b$ 為正整數** [▶ 1:06:51](https://youtu.be/t-hpxfOxZXM?t=4011)：例 $a=5$、$b=3$，切成 $5\times3$ 個單位正方形，$|S|=15=ab$，顯而易見。

**(ii) $a,b$ 為有理數** [▶ 1:08:59](https://youtu.be/t-hpxfOxZXM?t=4139)：令 $a=\frac nm$，$b=\frac qp$（$n,m,q,p$ 為正整數）。例：$a=\frac{12}7$，$b=\frac43$。

1. 把 $a$ 延長 $m$ 倍：$a'=ma=n$；$b$ 延長 $p$ 倍：$b'=pb=q$。以 $a',b'$ 為邊作新長方形 $S'$。（例：$a'=12$，$b'=4$。）
2. 由 (i)：$|S'|=a'b'=nq$。 (1)
3. $S'$ 中有 $mp$ 個 $S$（例：$7\times3$ 個），所以 $|S'|=mp\,|S|$。 (2)
4. 由 (1)(2)：
$$
|S|=\frac1{mp}|S'|=\frac nm\cdot\frac qp=ab .
$$
（例：$|S|=\frac{12\times4}{7\times3}=\frac{12}7\cdot\frac43$。）

【口頭】有理數的情形，兩千年前 Pythagoras 就證出來了。困難是 $a,b$ 為**實數**（無理數）時，那時人類還不認識實數，所以無能為力。 [▶ 1:13:31](https://youtu.be/t-hpxfOxZXM?t=4411)

> ⚠️ 逐字稿缺字：[▶ 1:13:01](https://youtu.be/t-hpxfOxZXM?t=4381) 「等於 7 分之 12 乘上 3 分之 10」→ $\frac{12}7\cdot\frac43$（前文設 $b=\frac43$）。

**(iii) $a,b$ 為實數** [▶ 1:13:31](https://youtu.be/t-hpxfOxZXM?t=4411)：

1. 取有理數列 $a_n\nearrow a$、$a'_n\searrow a$；$b_n\nearrow b$、$b'_n\searrow b$。（用有理數從兩邊把 $a$、$b$「夾住」。）
2. 令 $S_n$、$S'_n$ 分別為邊長 $(a_n,b_n)$、$(a'_n,b'_n)$ 的長方形。則 $S_n\subset S\subset S'_n$，所以 [▶ 1:15:39](https://youtu.be/t-hpxfOxZXM?t=4539)
$$
|S_n|\le|S|\le|S'_n| .
$$
3. 由 (ii)：$|S_n|=a_nb_n$，$|S'_n|=a'_nb'_n$，所以
$$
a_nb_n\le|S|\le a'_nb'_n .
$$
4. $\lim a_n=\lim a'_n=a$，$\lim b_n=\lim b'_n=b$，兩邊都趨近 $ab$，所以 $|S|=ab$。 $\square$

「Pythagoras，請安息吧。」（講義 p. 11）

【口頭】這必須透過實數的建構、要 pass to the limit 才能講清楚；兩千年前的人對 limit 搞不清楚。 [▶ 1:16:53](https://youtu.be/t-hpxfOxZXM?t=4613)

> 以下**不是逐字稿內容**：第 1 步「有理數列從兩邊逼近實數」用到有理數在實數中稠密（習題二第 4 題：任意兩相異實數間必存在有理數）。第 2 步用到面積的單調性（$S_n\subset S$ ⇒ $|S_n|\le|S|$），這是面積概念本身的要求。

---

## 7. Archimedes 性質與推論

[▶ 32:34](https://youtu.be/t-hpxfOxZXM?t=1954)、[▶ 1:18:21](https://youtu.be/t-hpxfOxZXM?t=4701)

【口頭】這些性質我們經常在用，用到習慣成自然，忘了去懷疑。既然實數建構了，還是要從建構（完備性）把它說清楚。

**Theorem 2.7.1（Archimedean property）**：$a,b\in\mathbb R$，$a,b>0$，則存在自然數 $n$ 使 $na>b$。

【口頭】$a$ 不管多接近 0，像烏龜走路一步、兩步、三步……總有一天會超過 $b$。 [▶ 1:19:52](https://youtu.be/t-hpxfOxZXM?t=4792)

**證明**（反證）：

1. 若不然，$na\le b$，$\forall n$。令 $S=\{na: n=1,2,3,\dots\}$，則 $b$ 是 $S$ 的上界。 [▶ 1:20:52](https://youtu.be/t-hpxfOxZXM?t=4852)
2. 由實數的完備性，$S$ 有最小上界，令其為 $\alpha$：$na\le\alpha$，$\forall n$。
3. 把 $n$ 換成 $n+1$：$(n+1)a\le\alpha$，$\forall n$，即 $na\le\alpha-a$，$\forall n$。 [▶ 1:21:55](https://youtu.be/t-hpxfOxZXM?t=4915)
4. 所以 $\alpha-a$ 也是 $S$ 的上界。但 $a>0$，$\alpha-a<\alpha$，違背 $\alpha$ 是最小上界。 $\square$

**推論** [▶ 37:25](https://youtu.be/t-hpxfOxZXM?t=2245)、[▶ 1:24:01](https://youtu.be/t-hpxfOxZXM?t=5041)：

- **系 1**：$x\in\mathbb R$，$x>0$ ⇒ 存在自然數 $n$ 使 $n>x$。（取 $a=1$，$b=x$。）
- **系 2**：$\varepsilon>0$ ⇒ 存在自然數 $n$ 使 $\frac1n<\varepsilon$。（取 $a=\varepsilon$，$b=1$：$n\varepsilon>1$。）
- **系 3**：$x\in\mathbb R$，$x>1$ ⇒ 存在自然數 $m,n$ 使 $m\le x<n$。（取 $m=1$，$n$ 由系 1。）

> ⚠️ 逐字稿缺字：[▶ 1:24:33](https://youtu.be/t-hpxfOxZXM?t=5073) 「Ipsum」→ $\varepsilon$。

---

## 8. 良序原理與 $n\le x<n+1$

[▶ 1:26:07](https://youtu.be/t-hpxfOxZXM?t=5167)

**Theorem 2.7.2**：$x\in\mathbb R$，$x\ge1$，則存在自然數 $n$ 使 $n\le x<n+1$。

系 3 找到的兩個整數不一定相連；這裡要找**兩個相連的整數**把 $x$ 夾住。證明要用自然數系的一個性質：

**良序原理**（Well-ordering principle） [▶ 1:27:15](https://youtu.be/t-hpxfOxZXM?t=5235)：任意**非空**的自然數子集 $S\subset\mathbb N$，必含最小元素。

**理由（撿雞蛋）** [▶ 1:28:45](https://youtu.be/t-hpxfOxZXM?t=5325)：$S\ne\varnothing$，所以存在 $n\in S$。從 $1,2,3,\dots$ 依次檢驗是否落在 $S$ 裡；不是就跳過，第一次被檢驗出在 $S$ 裡的數，就是 $S$ 的最小元素。

**Theorem 2.7.2 的證明** [▶ 1:31:42](https://youtu.be/t-hpxfOxZXM?t=5502)：

1. 由系 1，存在自然數 $k$ 使 $k>x$。令 $S=\{k\in\mathbb N: k>x\}\ne\varnothing$。 [▶ 1:32:46](https://youtu.be/t-hpxfOxZXM?t=5566)
2. 由良序原理，$S$ 有最小元素 $p$：$x<p$。
3. $p\ge2$（因為 $x\ge1$，$1\notin S$），所以 $p-1$ 是自然數；而 $p-1<p$ 是最小的，所以 $p-1\notin S$，即 $p-1\le x$。 [▶ 1:33:56](https://youtu.be/t-hpxfOxZXM?t=5636)
4. 取 $n=p-1$：$n\le x<n+1$。 $\square$

【講義補充】講義 p. 13 的證明多繞了一步：先由系 3 取 $r<x<s$，再考慮所有 $k$ 使 $r+k>x$，取最小的 $p$，令 $n=r+p-1$，分 $p=1$、$p\ge2$ 兩種情況。另外討論**唯一性**：若 $m\le x<m+1$ 且 $n\le x<n+1$，則 $m=n$；否則不妨設 $n<m$，則 $n<m\le x<n+1$，但 $n,n+1$ 之間不再有任何自然數，矛盾。

> 課堂版第 3 步「$p\ge2$」是補上的理由，**不是逐字稿內容**；逐字稿直接說 $p-1\notin S$。

---

## 9. 第二章總結：數的由來、讚嘆與省思

[▶ 1:36:10](https://youtu.be/t-hpxfOxZXM?t=5770)

**整條脈絡**（講義 §2.8 之一）：

$$
\text{微積分} \Leftarrow \text{實數的完備性} \Leftarrow \text{有理數} \Leftarrow \text{整數} \Leftarrow \text{自然數}
$$

自然數怎麼來的？【口頭】人看到天上一個太陽、一個月亮、樹上一隻小鳥，抽離出「1」；另一隻鳥不甘寂寞飛來唱和，有了「2」；依此類推有了自然數。鳥飛走了、泡泡破了，有了「0」；我欠你三塊錢，有了負數。兩人分一塊餅，有了 $\frac12$……有了有理數。之後經過兩千餘年，到 1860 年代人類才真正把實數搞清楚。 [▶ 1:36:42](https://youtu.be/t-hpxfOxZXM?t=5802)

**近似與「幽隱的存在」** [▶ 1:39:52](https://youtu.be/t-hpxfOxZXM?t=5992)：現實世界找不到 $\sqrt2$，工程師用 $1.414\ldots$；算圓面積用 $3.14$、$3.1416$、$3.14159265\ldots$。現實世界都是近似、都是逼近；$\sqrt2$、$\pi$ 透過有理數來表現它的存在——我們的實數建構也正是用有理數列去逼近。$i$ 也是一種「幽隱的存在」。

【口頭】（濃縮，講義 §2.8 之二）

- **科學是工具**：要「用」科學，不要「役於」科學。有學者說只相信能測量的東西；很多人整天抱著電腦（捷運上八個人有五個低頭滑手機），成了電腦的奴隸。想像力是人類的根本。 [▶ 1:43:28](https://youtu.be/t-hpxfOxZXM?t=6208)
- **邏輯有它的範圍**：莊子與惠子「子非魚，安知魚之樂」的辯論，不是邏輯問題。「我不是我媽媽，但我知道她愛我」，不需要邏輯證明。鬼神之事「如人飲水，冷暖自知」，不要迷信、也不要否定。 [▶ 1:45:07](https://youtu.be/t-hpxfOxZXM?t=6307)
- **定理、定律、論**：$F=ma$ 在哪裡做都一樣，是歸納出的「律」；達爾文的進化「論」；只有數學從公理推出，是「定理」。但「絕對也不要絕對過頭」，對非科學領域要保持 open mind。 [▶ 1:47:50](https://youtu.be/t-hpxfOxZXM?t=6470)
- **不要被牽著鼻子走**：信仰不要變成迷信；老師舉了親戚的兒子讀研究所時參加營隊後不告而別出家、父母以淚洗面的例子：「個人有個人的選擇，但不要傷父母的心。」 [▶ 1:49:55](https://youtu.be/t-hpxfOxZXM?t=6595)
- **生命的本質**：算命看生辰八字，但同一時刻出生的嬰兒命運不同；基因在受精時就定了。重要的是怎麼走你的人生、點亮內心的明燈；老師喜歡孔子直接問你的心該怎麼做人。「凡事問心無愧。」 [▶ 1:55:04](https://youtu.be/t-hpxfOxZXM?t=6904)

第二章到此結束。

---

## 10. 一頁速查表

- **Lemma 3.1**：$\xi<\eta$ ⇒ $\eta$ 的代表中有一項 $y_j$ 大於 $\xi$ 代表的所有項。**關鍵一步**：$\mathbf y^+\subsetneq\mathbf x^+$，取 $\alpha\in\mathbf x^+\setminus\mathbf y^+$。
- **定理 2.4.1（完備性 A）**：嚴格遞增 $\xi_k$，代表 $\mathbf x_k$；對角挑選 $y_{k+1}=x_{k+1,n_{k+1}}>\mathbf x_k$ 的所有項；$\zeta=[\mathbf y]=\sup\xi_k=\lim\xi_k$。
- **完備性 B**：二分法，保持 $a_n\in S$、$b_n$ 為上界；區間套交點即上確界。
- **完備性 A ⇒ 區間套 ⇒ B–W**（第一章）。
- **長方形面積**：整數 → 有理數（放大 $m,p$ 倍成整數邊，$|S'|=mp|S|$）→ 實數（有理數從兩邊夾住，$a_nb_n\le|S|\le a'_nb'_n$）。
- **Archimedes**：$a,b>0$ ⇒ $\exists n$，$na>b$。**關鍵一步**：$\alpha=\sup\{na\}$ ⇒ $\alpha-a$ 也是上界，矛盾。系：$\exists n>x$；$\exists\frac1n<\varepsilon$。
- **良序原理**：非空 $S\subset\mathbb N$ 有最小元素。
- **$n\le x<n+1$**：$p=\min\{k\in\mathbb N:k>x\}$，$n=p-1$。唯一。

---

## 11. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 從有理數到實數「放進了多少東西」 | 第 6 集「不可數的實數」 |
| 等價類、集合的大小 | 第 7–8 集 CDSB 定理、九霄雲外更有天 |
| 公理化 | 第 9 集「集合論的公理化」 |
| 上確界即極限、Archimedes（$\frac1n<\varepsilon$） | 第 10–11 集 ε–δ 語言、極限的性質 |
| 完備性 | 第 19 集起 Metric Space、complete metric space；第 26 集收縮映射定理 |
| 面積 = 夾擠的極限 | 第 43 集起 Riemann／Darboux 積分 |

---

## 附：本集一句話總結

> **用 Lemma 3.1 從一串遞增實數的代表中對角挑出一個有理遞增數列，它的班就是上確界——完備性是在建構時就賦與的；有了完備性，長方形面積公式、Archimedes 性質才有嚴格的證明。**

---

## ⚠️ 待確認清單

1. [▶ 1:04:40](https://youtu.be/t-hpxfOxZXM?t=3880) 「上確界就是極限」需要極限的定義，第 10 集才正式講。
2. [▶ 32:04](https://youtu.be/t-hpxfOxZXM?t=1924) 32:04 一段逐字稿全是亂碼，可能是學生提問（老師在 30:36 說「這樣有沒有回答你的問題」，回答了 A 版、B 版和區間套的邏輯順序）。
3. 上課日期：逐字稿和講義都沒寫；本集後半是約一年後重錄。

---

*筆記依據陳金次教授「高等微積分」單元 5 錄影逐字稿（whisper large-v3-turbo，1:59:05）與講義 `4_講義_實數的建構.pdf` 整理。*
