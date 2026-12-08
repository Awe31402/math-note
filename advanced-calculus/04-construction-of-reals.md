---
course: 高等微積分（臺大數學系，101 學年度）
episode: 4
lecture: 單元 4
date: 待補
video: https://youtu.be/It86Q148DzA
notes: 講義 `4_講義_實數的建構.pdf` §2.1.3「揪出漏子」p. 2、§2.2「Dedekind cut」p. 4、§2.3「實數的建構」2.3.1–2.3.8 pp. 5–9
---

# 第 4 集 · 單元 4：實數的建構 [▶ 影片](https://youtu.be/It86Q148DzA)

← 上一集：[03](03-e-fibonacci-irrational-discovery.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[05](05-completeness-archimedean-rectangle-area.md) →

> **課程**：高等微積分（Advanced Calculus），臺大數學系，NTU OCW 101 學年度 — 第 4 集
> **講者**：陳金次教授
> **來源**：YouTube 錄影逐字稿（1:38:45，whisper large-v3-turbo）＋ 講義 `4_講義_實數的建構.pdf` pp. 2–9
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【Q&A】` 學生提問與回答
> - `【講義補充】` 講義有、課堂沒講
> - `⚠️ 逐字稿缺字` 字幕聽錯；寫出原字幕和修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：「實數」聽成「時數／十數／石柱」，「班」聽成「斑」，「遞增」聽成「地增／幀數列／真數列」，「上界」聽成「上階／上解／上線」，「無缺損」聽成「無助」，「well-defined」聽成「Weil de Juan」，「$\xi$（可惜／克希）」「$\eta$（逸大／異大／一來）」「$\zeta$（切／切達／赤達）」是希臘字母的讀音，「反元素」聽成「緩元素／緩年數／反連數」，「乘法」聽成「程碼」。以下一律用正確的字。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. Hippasus 的結局與「困頓」](#1-hippasus-的結局與困頓)
- [2. Dedekind cut](#2-dedekind-cut)
- [3. 用有理遞增數列定義實數](#3-用有理遞增數列定義實數)
- [4. 加法與合理性（well-defined）](#4-加法與合理性well-defined)
- [5. 加法諸律、加法反元素](#5-加法諸律加法反元素)
- [6. 大小關係](#6-大小關係)
- [7. 乘法與乘法諸律](#7-乘法與乘法諸律)
- [8. 一頁速查表](#8-一頁速查表)
- [9. 與後續集數的連結](#9-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 講義 |
|---|---|---|
| Hippasus 的結局、人生的困頓 | [▶ 00:00](https://youtu.be/It86Q148DzA?t=0) | §2.1.3 p. 2 |
| Dedekind cut | [▶ 13:26](https://youtu.be/It86Q148DzA?t=806) | §2.2 p. 4 |
| 實數 = 有理遞增有界數列的「班」 | [▶ 21:05](https://youtu.be/It86Q148DzA?t=1265) | §2.3.1 p. 5 |
| 加法、合理性 | [▶ 30:34](https://youtu.be/It86Q148DzA?t=1834) | §2.3.2–2.3.3 pp. 5–6 |
| 加法諸律、反元素 | [▶ 52:21](https://youtu.be/It86Q148DzA?t=3141) | §2.3.4 pp. 6–7 |
| 大小關係 | [▶ 1:16:48](https://youtu.be/It86Q148DzA?t=4608) | §2.3.5 p. 7 |
| 乘法、乘法諸律 | [▶ 1:20:38](https://youtu.be/It86Q148DzA?t=4838) | §2.3.6–2.3.8 pp. 8–9 |

【口頭】老師的心理建設：「你們聽完實數的建構一定會一團疑惑：我本來對實數很有感覺，被你一講反而糊里糊塗。」這是必經的「陣痛」；建構完知道實數有完備性之後，再回到原來的感覺去操作，就無礙了。 [▶ 1:15:28](https://youtu.be/It86Q148DzA?t=4528)

---

## 1. Hippasus 的結局與「困頓」

[▶ 00:00](https://youtu.be/It86Q148DzA?t=0)

**故事的結局**（講義 p. 2）：學生守著秘密很痛苦。有一次朋友請他喝酒、讚美他的才華，酒酣耳熱之際他說：「我告訴你們一個秘密，但你們不能告訴第三人……正五邊形的邊長和對角線不能被共度。」還當場「秀」給他們看，秘密就傳開了。掌門人下令追捕，他逃到義大利地中海邊的小漁村，最後還是被抓，以「瀆犯神明」之罪被丟進地中海。

【口頭】（濃縮）

- 真理的發現以悲劇收場，人類一直在演這種戲。之後講集合論的開山始祖 **Cantor**：他對無窮集合分類（「無窮之外還有無窮」），受到保守派和教會排山倒海的攻擊，晚年得憂鬱症、在精神病院度過。攻擊他最厲害的之一是他的老師 Kronecker。 [▶ 03:10](https://youtu.be/It86Q148DzA?t=190)
- **基本教條出問題不是壞事**：它代表文明要更上層樓。人生也一樣，有困頓才精彩；要面對困頓、思考怎麼解決，「柳暗花明又一村」。
- 老師舉了一張得普立茲獎的饑荒照片的攝影師後來自殺的例子，以及自己小時候繳不出學費被老師打、被老師在臉上用毛筆寫「害蟲」的經驗，勉勵學生：碰到困難要面對、珍惜生命；「問心無愧，就頂天立地了」。 [▶ 05:21](https://youtu.be/It86Q148DzA?t=321)
- Pythagoras 為了教派的面子把學生丟進海裡，「他不要真理，他要面子」。 [▶ 12:56](https://youtu.be/It86Q148DzA?t=776)

---

## 2. Dedekind cut

[▶ 13:26](https://youtu.be/It86Q148DzA?t=806)

**背景**（講義 p. 4）：有理數坑坑洞洞，不是「綿密連續」的。人們相信有一個包含有理數、而且綿密連續（**完備**）的數系，稱為實數系。但它怎麼建構？要從有理數填進多少東西？這要到 1860 年代 Dedekind 提出實數的建構、以及稍後 Cantor 提出可數／不可數之後，才有清楚的認識。

【口頭】Dedekind（1831–1916）1850 年進 Göttingen，那時 Gauss 快退休，他和 Riemann 同時代，是 Gauss 晚年教的幾位傑出學生之一。實數的建構約在 1860 年，他當時在瑞士蘇黎世（Polytechnic）教書，所以有人說他是瑞士數學家。 [▶ 14:23](https://youtu.be/It86Q148DzA?t=863)

**Dedekind cut**：把有理數系 $\mathbb Q$ 分成上下兩集 $(A,B)$：

- **下集** $A\ne\varnothing$：**無缺損直達 $-\infty$**，而且**無最大元素**。「無缺損直達 $-\infty$」的意思是：對任意 $y\in\mathbb Q$，若存在 $x\in A$ 使 $y<x$，則 $y\in A$。（中間不會被挖掉一個洞。）
- **上集** $B=\mathbb Q-A$：無缺損直達 $+\infty$。

$(A,B)$ 稱為 $\mathbb Q$ 的一個 **cut**，這個 cut 就叫做**實數**。 [▶ 18:30](https://youtu.be/It86Q148DzA?t=1110)

【Q&A】[▶ 24:26](https://youtu.be/It86Q148DzA?t=1466) 有同學指出黑板上「無缺損」的條件寫錯（結論應是 $y\in A$）。老師：「對，謝謝。」

**例** [▶ 19:01](https://youtu.be/It86Q148DzA?t=1141)：

$$
\begin{aligned}
A_1&=\{x\in\mathbb Q: x<3\}, & B_1&=\{x\in\mathbb Q: x\ge3\};\\
A_2&=\{x\in\mathbb Q: x^2<2\ \text{或}\ x<0\}, & B_2&=\{x\in\mathbb Q: x>0\ \text{且}\ x^2>2\}.
\end{aligned}
$$

- $B$ **有最小元素**時，$(A,B)$ 決定一個**有理數**：$(A_1,B_1)=3$。
- $B$ **無最小元素**時，$(A,B)$ 決定一個**無理數**：$(A_2,B_2)=\sqrt2$。

換句話說，Dedekind 用 cut **強行把有理數系填滿**。

**為什麼不用 cut？** [▶ 20:34](https://youtu.be/It86Q148DzA?t=1234) 觀念不難，但用 cut 處理四則運算（加法、乘法怎麼定義、滿足哪些律）稍嫌麻煩。後人把它修正，改用**有界有理遞增數列**來定義實數，「其實差不多」，處理上簡單一點。

---

## 3. 用有理遞增數列定義實數

[▶ 21:43](https://youtu.be/It86Q148DzA?t=1303)

**上界集**：設 $A\subset\mathbb Q$。若 $x\le y$，$\forall x\in A$，稱 $y\in\mathbb Q$ 為 $A$ 的上界。令

$$
A^+=\{y\in\mathbb Q: y\text{ 為 }A\text{ 的上界}\},
$$

稱為 $A$ 的**上界集**（the set of all upper bounds of $A$）。

**有界有理遞增數列**：$\mathbf x=\{x_1,x_2,x_3,\dots\}$，$x_n\in\mathbb Q$，滿足

1. 存在 $k\in\mathbb Q$ 使 $x_n\le k$，$\forall n$（上方有界）；
2. $x_1\le x_2\le x_3\le\cdots$（遞增）。

令 $S$ 表 $\mathbb Q$ 中一切有界遞增數列所成的集合。 [▶ 28:36](https://youtu.be/It86Q148DzA?t=1716)

**等價（同班）**：定義 $\mathbf x\sim\mathbf y$ 若 $\mathbf x^+=\mathbf y^+$（兩數列的上界集相同）。 [▶ 27:02](https://youtu.be/It86Q148DzA?t=1622)

「$\sim$」把 $S$ 分成許多 class。【口頭】有人把 class 譯成「類」，老師認為譯成「**班**」比較傳神：每班的同學，其上界集都相同。

**定義**：這些**班**（class）就叫做**實數**，以 $\mathbb R$ 表示。 [▶ 27:33](https://youtu.be/It86Q148DzA?t=1653)

**直觀** [▶ 30:02](https://youtu.be/It86Q148DzA?t=1802)：不同的有理數列遞增地「去撞同一道牆」，那道牆就是我們心中的實數；撞同一道牆的數列就是同一班。

【口頭】「實數明明是實數，你怎麼把一個班叫做實數？」老師再引「凡所有相皆是虛妄」：實數是無相的，用班來解釋它，接下來處理四則運算比較清楚。 [▶ 28:03](https://youtu.be/It86Q148DzA?t=1683)

**有理數在裡面** [▶ 38:36](https://youtu.be/It86Q148DzA?t=2316)：有理數 $r$ 用常數數列 $\{r,r,r,\dots\}$ 所在的班表示。例：$3$ 取 $\{3,3,\dots\}$、$6$ 取 $\{6,6,\dots\}$，相加得 $\{9,9,\dots\}$，和有理數的運算一模一樣。所以這個系統包含有理數（及其運算），還多了「有理數之外那些莫名其妙的東西」。

> ⚠️ 待確認：[▶ 29:27](https://youtu.be/It86Q148DzA?t=1767) 老師說「講義上好像是用 S 的，換一個符號，令 F 好了」，之後黑板上數列集合用 $F$、班的集合用 $S$。筆記照講義：數列集合為 $S$，班的集合為 $\mathbb R$。

---

## 4. 加法與合理性（well-defined）

[▶ 30:34](https://youtu.be/It86Q148DzA?t=1834)

**加法**：取 $\xi,\eta\in\mathbb R$（兩個班），各選一位同學

$$
\mathbf x=\{x_1,x_2,\dots\}\in\xi,\qquad\mathbf y=\{y_1,y_2,\dots\}\in\eta .
$$

則 $\mathbf x+\mathbf y=\{x_1+y_1,\ x_2+y_2,\ \dots\}\in S$（遞增；上界相加仍是上界）。設它所屬的班為 $\zeta$，定義

$$
\xi+\eta=\zeta .
$$

**問題：這樣定義合理嗎？** [▶ 35:47](https://youtu.be/It86Q148DzA?t=2147) 選不同的同學，定義出來還會一樣嗎？即：

$$
\mathbf x\sim\mathbf x',\ \mathbf y\sim\mathbf y'\ \Longrightarrow\ \mathbf x+\mathbf y\sim\mathbf x'+\mathbf y' ?
$$

**證明** [▶ 42:43](https://youtu.be/It86Q148DzA?t=2563)：要證兩者的上界集相同。設 $\alpha\in\mathbb Q$ 為 $\mathbf x+\mathbf y$ 的上界：$x_n+y_n\le\alpha$，$\forall n$。

1. **固定 $k$**，看 $x_k+y_n$： [▶ 44:04](https://youtu.be/It86Q148DzA?t=2644)
   - 若 $n\le k$：$x_k+y_n\le x_k+y_k\le\alpha$（$y$ 遞增）。
   - 若 $n>k$：$x_k+y_n\le x_n+y_n\le\alpha$（$x$ 遞增）。

   所以 $y_n\le\alpha-x_k$，$\forall n$：$\alpha-x_k$ 是 $\mathbf y$ 的上界。
2. $\mathbf y\sim\mathbf y'$，上界集相同，所以 $\alpha-x_k$ 也是 $\mathbf y'$ 的上界：$y'_n\le\alpha-x_k$，$\forall n$。這對任意 $k$ 成立。 [▶ 46:50](https://youtu.be/It86Q148DzA?t=2810)
3. **固定 $n$**：$x_k\le\alpha-y'_n$，$\forall k$，即 $\alpha-y'_n$ 是 $\mathbf x$ 的上界。又 $\mathbf x\sim\mathbf x'$，所以 $x'_k\le\alpha-y'_n$，$\forall k$。 [▶ 48:57](https://youtu.be/It86Q148DzA?t=2937)
4. 特別取 $k=n$：$x'_n+y'_n\le\alpha$，$\forall n$。即 $\alpha$ 是 $\mathbf x'+\mathbf y'$ 的上界。 [▶ 50:02](https://youtu.be/It86Q148DzA?t=3002)
5. 同理，$\mathbf x'+\mathbf y'$ 的上界也是 $\mathbf x+\mathbf y$ 的上界。故 $\mathbf x'+\mathbf y'\sim\mathbf x+\mathbf y$。 $\square$

【口頭】[▶ 48:25](https://youtu.be/It86Q148DzA?t=2905) 「等一下下課一定有同學來問我：怎麼可以這樣（取 $k=n$）？你先把它沉澱下來。」關鍵是第 2 步之後，「$x_k+y'_n\le\alpha$」對**所有** $k$ 和**所有** $n$ 都成立，所以當然可以取 $k=n$。

---

## 5. 加法諸律、加法反元素

[▶ 52:21](https://youtu.be/It86Q148DzA?t=3141)

- $A_1$ **交換律**：$\xi+\eta=\eta+\xi$。
- $A_2$ **結合律**：$(\xi+\eta)+\zeta=\xi+(\eta+\zeta)$。
- $A_3$ **零元素存在**：令 $0$ 表 $\{0,0,\dots\}$ 所屬的班，則 $\xi+0=\xi$。 [▶ 53:51](https://youtu.be/It86Q148DzA?t=3231)
- $A_4$ **負元素存在**：$\forall\xi\in\mathbb R$，$\exists\eta\in\mathbb R$ 使 $\xi+\eta=0$。

$A_1,A_2$ 由有理數系遺傳而得：【口頭】「它的原生父母有交換律、結合律，生下來的也有。」 [▶ 55:58](https://youtu.be/It86Q148DzA?t=3358)

【Q&A】[▶ 56:28](https://youtu.be/It86Q148DzA?t=3388) 同學指出 $A_3$ 等號右邊應是 $\xi$，老師更正。

**$A_4$ 為什麼不簡單？** [▶ 57:06](https://youtu.be/It86Q148DzA?t=3426) 直覺：取 $\mathbf x\in\xi$，令 $\mathbf y=\{-x_1,-x_2,\dots\}$。但 $-x_n$ 是**遞減**的，$\mathbf y\notin S$，它不代表任何班。要另外找一個**遞增**數列。

**想法** [▶ 1:13:27](https://youtu.be/It86Q148DzA?t=4407)：從 $\mathbf x$ 裡挑出遞增的子數列 $u_n$ 從下面逼近 $\xi$，同時找遞減的上界 $v_n$ 從上面逼近 $\xi$，而且 $v_n-u_n\to0$。$v_n$ 遞減，加個負號 $-v_n$ 就遞增了，它代表的班就是 $\xi$ 的反元素。

**證明**（講義 pp. 6–7，二分法）：取 $\mathbf x\in\xi$，$r\in\mathbb Q$ 為 $\mathbf x$ 的上界。 [▶ 1:00:28](https://youtu.be/It86Q148DzA?t=3628)

1. 令 $m_1=\frac{x_1+r}2$。兩種情況：
   - (i) $m_1$ 為 $\mathbf x$ 的上界：令 $u_1=x_1$，$v_1=m_1$。
   - (ii) $m_1$ 非 $\mathbf x$ 的上界：存在 $x_{n_1}>m_1$，取 $u_1=x_{n_1}$，$v_1=r$。

   都有：$u_1$ 是 $\mathbf x$ 的某一項，$v_1$ 是 $\mathbf x$ 的上界，$0\le v_1-u_1\le\frac{r-x_1}2$。
2. 令 $m_2=\frac{u_1+v_1}2$，同樣兩種情況（(i) $m_2$ 為上界：$u_2=u_1$，$v_2=m_2$；(ii) 否則存在 $n_2>n_1$ 使 $x_{n_2}>m_2$，取 $u_2=x_{n_2}$，$v_2=v_1$），得 $0\le v_2-u_2\le\frac{r-x_1}{2^2}$。 [▶ 1:05:58](https://youtu.be/It86Q148DzA?t=3958)
3. 依此類推以致無窮，得數列 $\mathbf u=\{u_1,u_2,\dots\}$：它是 $\mathbf x$ 的（遞增）子數列，所以 $\mathbf u\sim\mathbf x$。 [▶ 1:07:24](https://youtu.be/It86Q148DzA?t=4044)
4. $v_n$ 遞減、$v_n\ge x_1$，所以 $-v_n$ 遞增、$-v_n\le-x_1$：$\mathbf y=\{-v_1,-v_2,\dots\}\in S$。令 $\eta$ 為 $\mathbf y$ 所屬的班。 [▶ 1:09:54](https://youtu.be/It86Q148DzA?t=4194)
5. $\xi+\eta$ 是 $\mathbf u+\mathbf y=\{u_1-v_1,u_2-v_2,\dots\}$ 所屬的班。注意：
   - $u_n-v_n<0$（每個 $u_n$ 是 $\mathbf x$ 的項，$v_n$ 是上界；講義寫 $<$），所以 $0$ 是 $\mathbf u+\mathbf y$ 的上界；
   - $u_n-v_n\ge-\frac{r-x_1}{2^n}\to0$，所以任何比 $0$ 小的有理數都不是上界。

   因此 $\mathbf u+\mathbf y$ 的上界集 $=\{q\in\mathbb Q:q\ge0\}=\{0,0,\dots\}^+$，即 $\mathbf u+\mathbf y\sim\{0,0,\dots\}$。
6. 故 $\xi+\eta=0$。 $\square$ [▶ 1:12:52](https://youtu.be/It86Q148DzA?t=4372)

> ⚠️ 待確認：第 5 步講義寫「$u_n-v_n<0$」，但若某一步 $v_n=m_n$ 恰等於某一項（數列達到上界），會有 $u_n-v_n$ 可能為 0 的情形。用 $\le0$ 結論不變（0 仍是上界）。

---

## 6. 大小關係

[▶ 1:16:48](https://youtu.be/It86Q148DzA?t=4608)

取 $\xi,\eta\in\mathbb R$，各選一位同學 $\mathbf x\in\xi$、$\mathbf y\in\eta$。若

$$
\mathbf x^+\supset\mathbf y^+,
$$

定義 $\xi\le\eta$。若 $\xi\le\eta$ 但 $\xi\ne\eta$，稱 $\xi<\eta$（或 $\eta>\xi$）。

直觀：$\mathbf x$ 的上界集比較大（$\mathbf y$ 的上界都是 $\mathbf x$ 的上界），表示 $\xi$ 比較小。

**三一律**（trichotomy）：給定 $\xi,\eta\in\mathbb R$，下列三種情況必有一個、且只能有一個發生：(i) $\xi<\eta$；(ii) $\xi>\eta$；(iii) $\xi=\eta$。 [▶ 1:18:55](https://youtu.be/It86Q148DzA?t=4735)（講義：請讀者自行證明。）

【講義補充】（pp. 7–8）**Lemma 3.1**：設 $\xi<\eta$，$\mathbf x\in\xi$、$\mathbf y\in\eta$，則存在 $y_j$ 使 $y_j>x_n$，$\forall n$。
證：$\xi<\eta$ ⇒ $\mathbf y^+\subset\mathbf x^+$ 且 $\mathbf y^+\ne\mathbf x^+$，所以存在 $\alpha\in\mathbb Q$，$\alpha\in\mathbf x^+$、$\alpha\notin\mathbf y^+$。(i) $\alpha\notin\mathbf y^+$ ⇒ 存在 $y_j>\alpha$；(ii) $\alpha\in\mathbf x^+$ ⇒ $x_n\le\alpha$，$\forall n$。故 $y_j>\alpha\ge x_n$，$\forall n$。（這個引理下一集證完備性時會用到。）

> ⚠️ 待確認：[▶ 1:19:38](https://youtu.be/It86Q148DzA?t=4778) 1:19:38–1:20:38 逐字稿亂碼，老師是否在這裡講了 Lemma 3.1 無法確認。

---

## 7. 乘法與乘法諸律

[▶ 1:20:38](https://youtu.be/It86Q148DzA?t=4838)

**乘法**：設 $\xi,\eta\in\mathbb R$。

1. $\xi=0$ 或 $\eta=0$：定義 $\xi\cdot\eta=0$。
2. $\xi>0$ 且 $\eta>0$：在 $\xi$ 班中選一位同學 $\mathbf x$，在 $\eta$ 班中選 $\mathbf y$。不妨設 $x_n>0$、$y_n>0$，$\forall n$（否則把負的項丟掉）。則 $\{x_1y_1,x_2y_2,\dots\}$ 是有界遞增數列。令 $\zeta$ 為它所屬的班，定義 $\xi\cdot\eta=\zeta$。 [▶ 1:21:45](https://youtu.be/It86Q148DzA?t=4905)
   【口頭】一定要先弄成正的再乘，否則乘出來不一定遞增。
3. $\xi>0$，$\eta<0$：定義 $\xi\cdot\eta=-\left(\xi\cdot(-\eta)\right)$；$\xi<0$，$\eta>0$：定義 $\xi\cdot\eta=-\left((-\xi)\cdot\eta\right)$。
4. $\xi<0$，$\eta<0$：定義 $\xi\cdot\eta=(-\xi)\cdot(-\eta)$。

**合理性**：仿照加法的證明可得，留作習題（講義 §2.3.8；習題二第 5 題）。 [▶ 1:25:13](https://youtu.be/It86Q148DzA?t=5113)

**乘法諸律**： [▶ 1:27:09](https://youtu.be/It86Q148DzA?t=5229)

- $M_1$ 交換律：$\xi\cdot\eta=\eta\cdot\xi$。
- $M_2$ 結合律：$(\xi\cdot\eta)\cdot\zeta=\xi\cdot(\eta\cdot\zeta)$。
- $M_3$ 分配律：$\xi\cdot(\eta+\zeta)=\xi\cdot\eta+\xi\cdot\zeta$。
- $M_4$ 單位元素存在：以 $1$ 表 $\{1,1,\dots\}$ 所屬的班，則 $\xi\cdot1=\xi$。
- $M_5$ 乘法反元素存在：若 $\xi\ne0$，則存在 $\eta$ 使 $\xi\cdot\eta=1$。

$M_1$–$M_3$ 由有理數系遺傳而得。

**$M_5$ 的證明** [▶ 1:30:55](https://youtu.be/It86Q148DzA?t=5455)：不妨設 $\xi>0$。

1. 取 $\mathbf x\in\xi$ 使 $x_n>0$，$\forall n$（負的項丟掉）。 [▶ 1:32:08](https://youtu.be/It86Q148DzA?t=5528)
2. $x_n$ 遞增且為正 ⇒ $\frac1{x_n}$ 遞減 ⇒ $-\frac1{x_n}$ 遞增，且 $<0$（有界）。所以 $\left\{-\frac1{x_1},-\frac1{x_2},\dots\right\}\in S$，令其所屬的班為 $\zeta$。 [▶ 1:33:10](https://youtu.be/It86Q148DzA?t=5590)
3. 令 $\eta$ 為 $\zeta$ 的加法反元素：$\eta+\zeta=0$（§5 已證存在）。 [▶ 1:34:40](https://youtu.be/It86Q148DzA?t=5680)
4. $\xi\cdot\zeta$：逐項相乘 $x_n\cdot\left(-\frac1{x_n}\right)=-1$，所以 $\xi\cdot\zeta=\{-1,-1,\dots\}=-1$。（講義：請驗證它。這裡 $\zeta<0$，要用乘法定義 3 檢查。）
5. 由分配律： [▶ 1:35:12](https://youtu.be/It86Q148DzA?t=5712)
$$
0=\xi\cdot(\eta+\zeta)=\xi\cdot\eta+\xi\cdot\zeta=\xi\cdot\eta-1 .
$$
故 $\xi\cdot\eta=1$。 $\square$

【口頭】[▶ 1:35:56](https://youtu.be/It86Q148DzA?t=5756) 第 4 步「$\xi\cdot\zeta$ 相應的是 $-1$」，因為乘法定義在負數時也可以逐項相乘，留給同學回去自己補充。

> 以下**不是逐字稿內容**：為什麼不直接取 $\left\{\frac1{x_n}\right\}$？因為它遞減，不在 $S$ 裡；所以繞道「先取 $-\frac1{x_n}$（遞增），再取加法反元素」。

**小結** [▶ 1:37:01](https://youtu.be/It86Q148DzA?t=5821)：實數的建構完成。有加法和它的反元素（就有減法），有乘法和它的反元素（就有除法），四則運算都有了。下一集證**實數的完備性**（從建構過程中很容易看出來），之後談「從有理數到實數，到底放進了多少東西」——近代集合論就從這裡濫觴，先驅是 Cantor。

---

## 8. 一頁速查表

- **Dedekind cut**：$\mathbb Q=A\cup B$，$A$ 無缺損直達 $-\infty$、無最大元素。$B$ 有最小元素 ⇒ 有理數（$x<3$ ⇒ 3）；無最小元素 ⇒ 無理數（$x^2<2$ ⇒ $\sqrt2$）。
- **實數 = 班**：$S$ = 有界有理遞增數列；$\mathbf x\sim\mathbf y\iff\mathbf x^+=\mathbf y^+$（上界集相同）；$\mathbb R=S/\!\sim$。有理數 $r$ ↔ $\{r,r,\dots\}$。
- **加法**：$\xi+\eta$ = $\{x_n+y_n\}$ 的班。**合理性關鍵一步**：固定 $k$，$x_k+y_n\le\alpha$ 對所有 $n$ ⇒ $\alpha-x_k\in\mathbf y^+=\mathbf y'^+$；再固定 $n$ ⇒ $\alpha-y'_n\in\mathbf x^+=\mathbf x'^+$；取 $k=n$。
- **零元素**：$\{0,0,\dots\}$。**負元素**：不能直接取 $-x_n$（遞減）。二分法得 $u_n$（$\mathbf x$ 的子列）、$v_n$（上界，遞減），$v_n-u_n\le\frac{r-x_1}{2^n}$；取 $\{-v_n\}$，則 $\{u_n-v_n\}\sim\{0\}$。
- **大小**：$\xi\le\eta\iff\mathbf x^+\supset\mathbf y^+$。三一律。Lemma：$\xi<\eta$ ⇒ $\exists y_j>x_n\ \forall n$。
- **乘法**：正 × 正 = $\{x_ny_n\}$（先丟掉負項）；其他用負號化成正 × 正。
- **乘法反元素（$\xi>0$）**：$\zeta=\left[\left\{-\frac1{x_n}\right\}\right]$，$\eta=-\zeta$；$0=\xi(\eta+\zeta)=\xi\eta-1$。

---

## 9. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 實數的完備性（由建構而來）、長方形面積公式 | 第 5 集「實數的完備性」（講義 §2.4–2.5） |
| Archimedean property、Well-ordering | 第 5 集（講義 §2.7） |
| Cantor、可數與不可數 | 第 6–8 集「不可數的實數」「CDSB 定理」「九霄雲外更有天」 |
| 等價關係、class（班） | 第 9 集「集合論的公理化」；之後的商空間、度量空間的完備化 |

---

## 附：本集一句話總結

> **實數就是「有界有理遞增數列」按「上界集相同」分成的班；加法、乘法都逐項定義，再證明選哪位同學都一樣（well-defined），難點是反元素——遞減的 $-x_n$ 不在班裡，要用二分法造出遞增的代表。**

---

## ⚠️ 待確認清單

1. [▶ 29:27](https://youtu.be/It86Q148DzA?t=1767) 課堂臨時把數列集合改記為 $F$，筆記照講義記為 $S$。
2. [▶ 1:11:13](https://youtu.be/It86Q148DzA?t=4273) 加法反元素證明中 $u_n-v_n<0$ 是否應為 $\le0$（講義寫 $<$）。
3. [▶ 1:19:38](https://youtu.be/It86Q148DzA?t=4778) 大小關係之後一段逐字稿亂碼，是否講了 Lemma 3.1 不確定。
4. 上課日期：逐字稿和講義都沒寫。

---

*筆記依據陳金次教授「高等微積分」單元 4 錄影逐字稿（whisper large-v3-turbo，1:38:45）與講義 `4_講義_實數的建構.pdf` 整理。*
