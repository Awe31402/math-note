---
course: 高等微積分（臺大數學系，101 學年度）
episode: 24
lecture: 單元 24
date: 待補
video: https://youtu.be/zpxYR4djJFA
notes: 講義 `24_講義_連續函數諸性質(1).pdf`（第七章 再談連續函數）§7.1 拓樸空間、§7.2 保緊緻（定理 7.2.1–7.2.3）、§7.3 均勻連續（定義 7.3.1、定理 7.3.1）、§7.4 保連通（定理 7.4.1）、§7.5 同胚寫像（定理 7.4.3、7.4.4）pp. 2–9
---

# 第 24 集 · 單元 24：連續函數諸性質 [▶ 影片](https://youtu.be/zpxYR4djJFA)

← 上一集：[23](23-size-of-sets.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[25](25-uniform-continuity-in-rn.md) →

> **課程**：高等微積分（Advanced Calculus），臺大數學系，NTU OCW 101 學年度 — 第 24 集
> **講者**：陳金次教授
> **來源**：YouTube 錄影逐字稿（1:42:00，whisper large-v3-turbo）＋ 講義 `24_講義_連續函數諸性質(1).pdf` pp. 2–9
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【講義補充】` 講義有、課堂沒講
> - `⚠️ 逐字稿缺字` 字幕聽錯；寫出原字幕和修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：「topology」聽成「拓譜／TOPOLOGY」，「compact」聽成「compat／combat／campaign／Combin」，「connected」聽成「康內／Connect」，「uniformly continuous」聽成「均衡連續／輕盈連續／金融詞」，「sequentially compact」聽成「Sequential is Compact」，「bounded」聽成「棒率／邦輪／Bunday」，「perfect」聽成「特位／特味噴／Purfect」，「homeomorphism（同胚寫像）」聽成「同飛寫項」，「finite subcovering」聽成「飯奶茶餅／finance of covering」，「metric space」聽成「Magic Space／mixed space／make a space」，「連續函數」聽成「年紀函數／凝聚函數／遲寒數」，「discrete」聽成「discreet／discrit」。後半段（[▶ 49:55](https://youtu.be/zpxYR4djJFA?t=2995) 以後）錄音品質差，有大段亂碼。以下一律用正確的字。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 拓樸空間與連續（聽聽故事）](#1-拓樸空間與連續聽聽故事)
- [2. 四個問題](#2-四個問題)
- [3. 連續函數保 compact](#3-連續函數保-compact)
- [4. 最大最小值定理](#4-最大最小值定理)
- [5. 連續函數保 connected](#5-連續函數保-connected)
- [6. 均勻連續定理](#6-均勻連續定理)
- [7. 習題：反過來對不對？](#7-習題反過來對不對)
- [8. 保 perfect？同胚寫像](#8-保-perfect同胚寫像)
- [9. 一頁速查表](#9-一頁速查表)
- [10. 與後續集數的連結](#10-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 講義 |
|---|---|---|
| 拓樸空間 | [▶ 00:00](https://youtu.be/zpxYR4djJFA?t=0) | §7.1 |
| 三大定理、四個問題 | [▶ 09:48](https://youtu.be/zpxYR4djJFA?t=588) | §7.1 末 |
| 保 compact | [▶ 18:46](https://youtu.be/zpxYR4djJFA?t=1126) | 定理 7.2.1 |
| 最大最小值 | [▶ 24:30](https://youtu.be/zpxYR4djJFA?t=1470) | 定理 7.2.3 |
| 保 connected | [▶ 35:01](https://youtu.be/zpxYR4djJFA?t=2101) | 定理 7.4.1 |
| 均勻連續 | [▶ 46:06](https://youtu.be/zpxYR4djJFA?t=2766) | 定理 7.3.1 |
| 習題：反方向 | [▶ 1:08:09](https://youtu.be/zpxYR4djJFA?t=4089) | — |
| 保 perfect、同胚 | [▶ 1:26:50](https://youtu.be/zpxYR4djJFA?t=5210) | §7.5 |

---

## 1. 拓樸空間與連續（聽聽故事）

[▶ 00:00](https://youtu.be/zpxYR4djJFA?t=0)

複習定理 7.1.1：$f:X\to Y$ 連續 ⇔ 開集的原像是開集 ⇔ 閉集的原像是閉集。【口頭】在拓樸空間上已經沒有距離，沒有距離怎麼定義連續函數？就用這個條件。 [▶ 01:39](https://youtu.be/zpxYR4djJFA?t=99)

**拓樸** [▶ 02:10](https://youtu.be/zpxYR4djJFA?t=130)：$X$ 是集合，$\mathcal F\subset\mathcal P(X)$（power set）。稱 $\mathcal F$ 為 $X$ 上的一個 **topology**，若

1. $\emptyset,X\in\mathcal F$；
2. $V_\lambda\in\mathcal F$（$\lambda\in\Lambda$，任意 index）⇒ $\bigcup_{\lambda\in\Lambda}V_\lambda\in\mathcal F$（任意聯集）； [▶ 03:20](https://youtu.be/zpxYR4djJFA?t=200)
3. $V_1,\dots,V_n\in\mathcal F$ ⇒ $\bigcap_{i=1}^nV_i\in\mathcal F$（有窮交集）。 [▶ 04:56](https://youtu.be/zpxYR4djJFA?t=296)

$\mathcal F$ 中的元素稱為 open set。

**例** [▶ 05:26](https://youtu.be/zpxYR4djJFA?t=326)：$X=[0,1]$，$\mathcal F$ 由 $\emptyset$、$X$ 和形如 $\left(\frac1n,1\right]$ 的集合組成——任意聯集、有窮交集都還在裡面。

> ⚠️ 待確認：[▶ 06:01](https://youtu.be/zpxYR4djJFA?t=361) 這個例子的集合寫法逐字稿聽不清（「所有的 1分分之1 到1」），開閉端點依「任意聯集仍在裡面」推為 $(\frac1n,1]$；但 $\bigcup_n(\frac1n,1]=(0,1]$ 也要放進 $\mathcal F$ 才封閉。

**拓樸空間上的連續** [▶ 07:34](https://youtu.be/zpxYR4djJFA?t=454)：$f:(X,\mathcal F)\to(Y,\mathcal G)$ 連續，若 $f^{-1}(V)\in\mathcal F$，$\forall V\in\mathcal G$。

【口頭】[▶ 08:36](https://youtu.be/zpxYR4djJFA?t=516) 這跟高等微積分沒有關係，主要是那個條件很重要：metric space 可以用 $\varepsilon$-$\delta$ 定義連續，topological space 沒辦法，因為已經沒有距離，就用 open set 的概念。「聽聽故事，增加見聞就好。」

---

## 2. 四個問題

[▶ 09:48](https://youtu.be/zpxYR4djJFA?t=588)

回憶 $f$ 在 $[a,b]$ 上連續的三個定理：

1. **中間值定理**：$f(a)f(b)<0$ ⇒ $\exists c\in(a,b)$，$f(c)=0$。 [▶ 10:18](https://youtu.be/zpxYR4djJFA?t=618)
2. **最大最小值定理**：$\exists x_1,x_2\in[a,b]$，$m=f(x_1)\le f(x)\le f(x_2)=M$。 [▶ 10:51](https://youtu.be/zpxYR4djJFA?t=651)
3. **均勻連續定理**：$f$ 在 $[a,b]$ 連續 ⇒ 均勻連續。 [▶ 12:12](https://youtu.be/zpxYR4djJFA?t=732)

【口頭】[▶ 13:17](https://youtu.be/zpxYR4djJFA?t=797) 中間值定理顯然跟 connected 有關；最大最小值和均勻連續跟 compact 有關。

把它推廣到一般 metric space：$f:(X,d)\to(Y,\rho)$ 連續。 [▶ 14:47](https://youtu.be/zpxYR4djJFA?t=887)

1. $A\subset X$ compact ⇒ $f(A)$ compact？
2. $A$ connected ⇒ $f(A)$ connected？
3. $A$ compact ⇒ $f$ 在 $A$ 上均勻連續？（閉區間換成 compact） [▶ 16:17](https://youtu.be/zpxYR4djJFA?t=977)
4. $A$ perfect ⇒ $f(A)$ perfect？【口頭】「上次習題我出得太猛」，加這一題。 [▶ 17:27](https://youtu.be/zpxYR4djJFA?t=1047)

複習：perfect = closed 且每一點都是自己的 limit point。 [▶ 18:46](https://youtu.be/zpxYR4djJFA?t=1126)

---

## 3. 連續函數保 compact

[▶ 19:16](https://youtu.be/zpxYR4djJFA?t=1156)

【口頭】改考卷看到很多人犯嚴重錯誤：說「它 compact 所以有 finite subcovering」，卻沒給 covering 就開始做，洋洋灑灑不知道在說什麼。要先給一個 open covering，才能在裡面找 finite subcovering。「自己要小心，不要犯這些邏輯上的錯誤。」

**想法** [▶ 20:24](https://youtu.be/zpxYR4djJFA?t=1224)：在 $f(A)$ 上隨便給一組 open covering，用 $f^{-1}$ 拉回來是 $A$ 上的 open covering；$A$ compact 有 finite subcovering，再推回去就得到 $f(A)$ 的 finite subcovering。

**定理 7.2.1**：$A\subset X$ compact，$f:X\to Y$ 連續 ⇒ $f(A)$ compact。

**證明** [▶ 21:27](https://youtu.be/zpxYR4djJFA?t=1287)：

1. 設 $\mathcal G$ 為 $f(A)$ 的一組 open covering。令 $\mathcal F=\{f^{-1}(V):V\in\mathcal G\}$。
2. $f$ 連續、$V$ open in $Y$ ⇒ $f^{-1}(V)$ open in $X$（定理 7.1.1）。 [▶ 22:11](https://youtu.be/zpxYR4djJFA?t=1331)
3. $\mathcal G$ covers $f(A)$ ⇒ $\mathcal F$ covers $A$。$A$ compact ⇒ $\exists f^{-1}(V_1),\dots,f^{-1}(V_n)$ covers $A$。 [▶ 22:52](https://youtu.be/zpxYR4djJFA?t=1372)
4. ⇒ $V_1,\dots,V_n$ covers $f(A)$。 $\square$ [▶ 24:00](https://youtu.be/zpxYR4djJFA?t=1440)

---

## 4. 最大最小值定理

[▶ 24:30](https://youtu.be/zpxYR4djJFA?t=1470)

**定理 7.2.2–7.2.3**：$(X,d)$ metric space，$A\subset X$ compact，$f:A\to\mathbb R$ 連續 ⇒ $f$ 在 $A$ 上有界，且取最大最小值：$\exists x_1,x_2\in A$，
$$
m=f(x_1)\le f(x)\le f(x_2)=M\qquad\forall x\in A .
$$

**證明（最大值）** [▶ 27:13](https://youtu.be/zpxYR4djJFA?t=1633)：

1. 由定理 7.2.1，$f(A)$ 是 $\mathbb R$ 中的 compact set ⇒ bounded and closed。令 $M=\sup_{x\in A}f(x)<\infty$。【口頭】跟實數的證明完全一樣，只是換換符號。 [▶ 27:46](https://youtu.be/zpxYR4djJFA?t=1666)
2. $M-\frac1n$ 不是 upper bound ⇒ $\exists x_n\in A$，$f(x_n)\ge M-\frac1n$。 [▶ 28:59](https://youtu.be/zpxYR4djJFA?t=1739)
3. $A$ compact ⇒ sequentially compact ⇒ $\exists x_{n_k}\to x\in A$。【口頭】「我們花很大力氣證明 metric space 中 compact 和 sequentially compact 等價，現在派上用場了。」$\mathbb R^n$ 有 B–W，metric space 沒有，就借 sequentially compact 來處理。**極限要在 $A$ 裡**，這個條件不能漏掉。 [▶ 30:08](https://youtu.be/zpxYR4djJFA?t=1808)
4. $f$ 在 $x$ 連續 ⇒ $f(x_{n_k})\to f(x)$，所以 [▶ 31:29](https://youtu.be/zpxYR4djJFA?t=1889)
$$
M\ge f(x)=\lim_{k\to\infty}f(x_{n_k})\ge\lim_{k\to\infty}\left(M-\frac1{n_k}\right)=M .
$$
   $M$ 果然被取到。 [▶ 32:55](https://youtu.be/zpxYR4djJFA?t=1975)
5. 同理取最小值。 $\square$ [▶ 34:17](https://youtu.be/zpxYR4djJFA?t=2057)

【講義補充】講義直接用「$f(A)$ closed，所以 $M$ 被取到」，不用子數列。

---

## 5. 連續函數保 connected

[▶ 35:01](https://youtu.be/zpxYR4djJFA?t=2101)

**定理 7.4.1**：$f:X\to Y$ 連續，$E\subset X$ connected ⇒ $f(E)$ connected。答案是 yes。（符號從 $A$ 改成 $E$，因為 separated 要用 $A,B$。） [▶ 36:33](https://youtu.be/zpxYR4djJFA?t=2193)

**證明（反證）** [▶ 37:16](https://youtu.be/zpxYR4djJFA?t=2236)：

1. 若 $f(E)=C\cup D$，$C,D$ separated（非空，$\bar C\cap D=C\cap\bar D=\emptyset$）。
2. ⇒ 存在互不相交的開集 $V_1,V_2$，$C\subset V_1$，$D\subset V_2$。 [▶ 37:47](https://youtu.be/zpxYR4djJFA?t=2267)
3. 令 $A=f^{-1}(C)$，$B=f^{-1}(D)$，$U_1=f^{-1}(V_1)$，$U_2=f^{-1}(V_2)$。 [▶ 42:08](https://youtu.be/zpxYR4djJFA?t=2528)
   - $E=f^{-1}(C\cup D)=f^{-1}(C)\cup f^{-1}(D)=A\cup B$（這個等式是今天發的習題之一）。 [▶ 38:56](https://youtu.be/zpxYR4djJFA?t=2336)
   - $U_1,U_2$ open（$f$ 連續）；$U_1\cap U_2=f^{-1}(V_1\cap V_2)=\emptyset$。 [▶ 43:21](https://youtu.be/zpxYR4djJFA?t=2601)
   - $A\subset U_1$，$B\subset U_2$；$A,B\ne\emptyset$（$C,D$ 有東西拉回去）。 [▶ 43:59](https://youtu.be/zpxYR4djJFA?t=2639)
4. ⇒ $A,B$ separated，$E=A\cup B$，與 $E$ connected 矛盾。 $\square$ [▶ 44:29](https://youtu.be/zpxYR4djJFA?t=2669)

【口頭】連續函數把連通集對應到連通集。 [▶ 45:32](https://youtu.be/zpxYR4djJFA?t=2732)

> 以下**不是逐字稿內容**：第 2 步「separated ⇒ 有不相交開集包住」在 metric space 成立：取 $V_1=\{y:\rho(y,C)<\rho(y,D)\}$、$V_2=\{y:\rho(y,D)<\rho(y,C)\}$。講義同樣直接使用。

【講義補充】Remark：(a) 定理 7.4.1 是中間值定理的延伸：$Y=\mathbb R$ 時 $f(E)$ 是 $\mathbb R$ 上連通集，$a,b\in f(E)$ ⇒ $(a,b)\subset f(E)$。(b) $E$ path connected ⇒ $f(E)$ path connected，顯而易見。

---

## 6. 均勻連續定理

[▶ 46:06](https://youtu.be/zpxYR4djJFA?t=2766)

**定義 7.3.1**：$f:A\to Y$ 在 $A$ 上**均勻連續**，若 $\forall\varepsilon>0\ \exists\delta>0$（**只跟 $\varepsilon$ 有關**，跟位置無關），
$$
\rho(f(x),f(x'))<\varepsilon\qquad\text{當 }d(x,x')<\delta,\ \forall x,x'\in A ,
$$
即 $x'\in B_\delta(x)$ ⇒ $f(x')\in B_\varepsilon(f(x))$。【口頭】完全是 $\mathbb R$ 上的性質搬過來，絕對值換成 $d$ 和 $\rho$。 [▶ 47:46](https://youtu.be/zpxYR4djJFA?t=2866)

【口頭】[▶ 49:55](https://youtu.be/zpxYR4djJFA?t=2995) 這一講的第二節原本錄音有兩個聲音，在網路上聽會受干擾，所以重錄。舊講有些處理不理想，這一節都更正了；如果下一講提到「上一節課怎麼樣」，那是對舊講說的，照著聽下去不會有障礙。

【口頭】[▶ 54:13](https://youtu.be/zpxYR4djJFA?t=3253) 逐點連續：$\delta$ 跟 $x$ 有關，不同的 $x$ 需要的 $\delta$ 不一樣；均勻連續：$\delta$ 跟 $x$ 無關。這是近代數學相當重要的定理。

**定理 7.3.1**：$A$ compact，$f$ 在 $A$ 上連續 ⇒ $f$ 在 $A$ 上均勻連續。【口頭】證明和 $\mathbb R^n$ 完全一樣，copy 過來，「再炒一次冷飯」。 [▶ 49:25](https://youtu.be/zpxYR4djJFA?t=2965)

**證明** [▶ 57:18](https://youtu.be/zpxYR4djJFA?t=3438)：

1. 給定 $\varepsilon>0$。$\forall x\in A$，$f$ 在 $x$ 連續 ⇒ $\exists\delta_x$，$x'\in B_{\delta_x}(x)$ ⇒ $f(x')\in B_{\varepsilon/2}(f(x))$。
2. 用 $\frac12\delta_x$（**不是** $\delta_x$）的球去蓋：$\{B_{\delta_x/2}(x):x\in A\}$ 是 $A$ 的 open covering。 [▶ 58:30](https://youtu.be/zpxYR4djJFA?t=3510)
3. $A$ compact ⇒ 有窮個 $B_{\delta_i/2}(x_i)$（$i=1,\dots,n$，$\delta_i=\delta_{x_i}$）蓋住 $A$。【口頭】compact 的妙處就在這裡：無窮個去蓋，結果可以 reduce 到有窮個，有窮個就可以取最小。 [▶ 1:00:45](https://youtu.be/zpxYR4djJFA?t=3645)
4. 取 $\delta=\min_i\frac12\delta_i$。 [▶ 1:01:15](https://youtu.be/zpxYR4djJFA?t=3675)
5. **Claim**：$x,x'\in A$，$d(x,x')<\delta$ ⇒ $\rho(f(x),f(x'))<\varepsilon$。 [▶ 1:02:15](https://youtu.be/zpxYR4djJFA?t=3735)
   - $x$ 落在某個黃色小球 $B_{\delta_i/2}(x_i)$ 裡。
   - $d(x',x_i)\le d(x',x)+d(x,x_i)<\frac{\delta_i}2+\frac{\delta_i}2=\delta_i$——紅球半徑小於黃球半徑，所以白色大球（半徑 $\delta_i$）會把 $x'$ 包進來。 [▶ 1:05:28](https://youtu.be/zpxYR4djJFA?t=3928)
   - $x,x'\in B_{\delta_i}(x_i)$ ⇒ $\rho(f(x),f(x'))\le\rho(f(x),f(x_i))+\rho(f(x_i),f(x'))<\frac\varepsilon2+\frac\varepsilon2=\varepsilon$。 $\square$ [▶ 1:06:28](https://youtu.be/zpxYR4djJFA?t=3988)

> ⚠️ 逐字稿缺字：[▶ 57:48](https://youtu.be/zpxYR4djJFA?t=3468) 一整段亂碼（重複的「F == F」）、[▶ 1:02:15](https://youtu.be/zpxYR4djJFA?t=3735)–[▶ 1:06:58](https://youtu.be/zpxYR4djJFA?t=4018) 多處缺字，證明依講義定理 7.3.1 補。

---

## 7. 習題：反過來對不對？

[▶ 1:08:09](https://youtu.be/zpxYR4djJFA?t=4089)

**習題 A** [▶ 1:10:57](https://youtu.be/zpxYR4djJFA?t=4257)：$X$ metric space。若每個連續函數 $f:X\to\mathbb R$ 都有界（或都取最大最小值），問 $X$ 是否 compact？**答案：對。** [▶ 1:14:23](https://youtu.be/zpxYR4djJFA?t=4463)

**提示** [▶ 1:14:53](https://youtu.be/zpxYR4djJFA?t=4493)：metric space 中 compact ⇔ sequentially compact，所以證 sequentially compact 即可。若不是，就有數列 $\{x_n\}$ 找不到收斂子數列——每個 $x_n$ 都不是它的 limit point。

- 在每個 $x_n$ 附近畫一個小 ball，ball 裡不含數列的其他點；ball 越來越小（往哪裡跑不知道）。 [▶ 1:17:00](https://youtu.be/zpxYR4djJFA?t=4620)
- 在每個 ball 裡「豎一根電線桿再拉下來」，搭一個帳篷形狀：中心高度 $n$，邊界是 0，ball 外面都定為 0。 [▶ 1:18:18](https://youtu.be/zpxYR4djJFA?t=4698)
- 這是定義在 $X$ 上的連續函數，越來越高，**不 bounded**，矛盾。 [▶ 1:18:52](https://youtu.be/zpxYR4djJFA?t=4732)

> 以下**不是逐字稿內容**：「帳篷」可寫成 $f(x)=\sum_n n\cdot\max\left\{0,1-\frac{d(x,x_n)}{r_n}\right\}$，ball 半徑 $r_n$ 取得兩兩不相交且 $r_n\to0$，才能保證每點附近只有一頂帳篷，$f$ 連續。

**習題 B** [▶ 1:21:02](https://youtu.be/zpxYR4djJFA?t=4862)：若每個連續函數 $f:X\to\mathbb R$ 都均勻連續，問 $X$ 是否 compact？**光是這樣不夠。** [▶ 1:22:09](https://youtu.be/zpxYR4djJFA?t=4929)

- **反例**：孤獨度規（$d(x,y)=1$，$x\ne y$）。任意兩點距離都是 1，取 $\delta<1$，$d(x,y)<\delta$ 只有 $y=x$，$|f(x)-f(y)|=0<\varepsilon$。所以**任意**函數都均勻連續，但 $\mathbb R$ 配孤獨度規不 compact。 [▶ 1:22:45](https://youtu.be/zpxYR4djJFA?t=4965)
- 問題出在 discrete point（孤立點），要再加條件：space 不能有孤立點。留給同學發揮。 [▶ 1:24:22](https://youtu.be/zpxYR4djJFA?t=5062)

> ⚠️ 待確認：[▶ 1:24:58](https://youtu.be/zpxYR4djJFA?t=5098)–[▶ 1:26:15](https://youtu.be/zpxYR4djJFA?t=5175) 修正後的題目敘述逐字稿聽不清（只有「他沒有福利」「F 那 O F M 就直接滿足這個性」），確切加了什麼條件待補。

---

## 8. 保 perfect？同胚寫像

[▶ 1:26:50](https://youtu.be/zpxYR4djJFA?t=5210)

**問題 4**：$A$ perfect，$f$ 連續 ⇒ $f(A)$ perfect？**不對。**

- **反例 1**：常數函數把 perfect set（例如 $[0,1]$）map 到一個點，單點不是 perfect。 [▶ 1:27:50](https://youtu.be/zpxYR4djJFA?t=5270)
- **反例 2** [▶ 1:29:01](https://youtu.be/zpxYR4djJFA?t=5341)：取一個遞增、有界的連續函數（例如 $\arctan$），$A=[0,\infty)$ 在 $\mathbb R$ 中 perfect，$f(A)=[0,\frac\pi2)$ 不是 closed，不 perfect。

> ⚠️ 逐字稿缺字：[▶ 1:28:24](https://youtu.be/zpxYR4djJFA?t=5304)–[▶ 1:30:06](https://youtu.be/zpxYR4djJFA?t=5406) 反例 2 的函數和集合聽不清，依講義 §7.5 的 $\arctan x$、$A=[0,\infty)$ 補。

**同胚寫像** [▶ 1:31:16](https://youtu.be/zpxYR4djJFA?t=5476)：$f:X\to Y$ 一對一、onto，$f$ 和 $f^{-1}$ 都連續，稱 $f$ 為 **homeomorphism**（同胚寫像）。【口頭】玩過陶土嗎？陶土捏來捏去形狀變來變去，但拓樸性質不變——這種寫像叫同胚寫像，它保結構不變。

【口頭】[▶ 1:30:39](https://youtu.be/zpxYR4djJFA?t=5439) 連續函數「光是連續不夠」，要修正。換成同胚，問題就對了嗎？

【口頭】[▶ 1:33:28](https://youtu.be/zpxYR4djJFA?t=5608) 老師更正：剛才的例子（$\arctan$ 是同胚，$[0,\infty)$ 卻變成非 perfect）說明在 $\mathbb R^n$ 中看還要再加 **$A$ bounded**。

**定理 7.4.4**：$A\subset\mathbb R^n$ 為 bounded perfect set，$f:A\to f(A)$ 為同胚 ⇒ $f(A)$ 為 $\mathbb R^n$ 中的 bounded perfect set。

**證明** [▶ 1:34:48](https://youtu.be/zpxYR4djJFA?t=5688)：

1. perfect ⇒ closed；bounded + closed ⇒ compact；$f$ 連續 ⇒ $f(A)$ compact ⇒ bounded and closed。
2. 要證 $f(A)$ 每一點都是 limit point。 [▶ 1:36:11](https://youtu.be/zpxYR4djJFA?t=5771) $\mathbf y\in f(A)$ ⇒ $\mathbf y=f(\mathbf x)$，$\mathbf x\in A$。
3. $A$ perfect ⇒ $\mathbf x$ 是 $A$ 的 limit point ⇒ 存在相異點列 $\{\mathbf x_n\}\subset A$，$\mathbf x_n\to\mathbf x$。 [▶ 1:38:48](https://youtu.be/zpxYR4djJFA?t=5928)
4. 令 $\mathbf y_n=f(\mathbf x_n)$。$f$ 一對一 ⇒ $\{\mathbf y_n\}$ 是 $f(A)$ 中的相異點列。 [▶ 1:39:51](https://youtu.be/zpxYR4djJFA?t=5991)
5. $f$ 在 $\mathbf x$ 連續 ⇒ $\mathbf y_n=f(\mathbf x_n)\to f(\mathbf x)=\mathbf y$。所以 $\mathbf y$ 是 $f(A)$ 的 limit point。 $\square$ [▶ 1:40:27](https://youtu.be/zpxYR4djJFA?t=6027)

【講義補充】定理 7.4.3：在一般 metric space，$f:X\to Y$ 同胚，$A$ perfect in $X$ ⇒ $f(A)$ perfect in $Y$（closed 由 $f^{-1}$ 連續得到）。若把 $(-\frac\pi2,\frac\pi2)$ 看成由 $\mathbb R$ 遺傳的 metric space，$[0,\frac\pi2)$ 就是它裡面的 perfect set；問題只出在「要在 $\mathbb R$ 中看」。例：$\mathbb R^n$（$n\ge2$）的方塊挖走可數個互斥開球，剩下的是 perfect（$n=1$ 要求挖走的區間沒有共同端點）；肺臟、吐司、青花菜「至少在苦讀高微之餘，在日常生活上有個現實的相應」。

---

## 9. 一頁速查表

- **topology**：$\emptyset,X\in\mathcal F$；任意聯集、有窮交集封閉。連續 := 開集原像是開集。
- **保 compact**：$\mathcal G$ covers $f(A)$ ⇒ $\{f^{-1}(V)\}$ covers $A$ ⇒ 有窮個 ⇒ $V_1,\dots,V_n$ covers $f(A)$。**先給 covering 再找有窮子覆蓋。**
- **最大最小值**：$f(x_n)\ge M-\frac1n$，sequentially compact 取 $x_{n_k}\to x\in A$，$f(x)=M$。
- **保 connected**：$f(E)=C\cup D$ separated ⇒ $A=f^{-1}(C)$、$B=f^{-1}(D)$ 被不相交開集 $f^{-1}(V_1)$、$f^{-1}(V_2)$ 分開 ⇒ $E$ 不連通。
- **均勻連續**：$\frac12\delta_x$ 的球覆蓋、取有窮個、$\delta=\min\frac12\delta_i$；$d(x',x_i)<\frac{\delta_i}2+\frac{\delta_i}2=\delta_i$。
- **反方向**：每個連續 $f$ 有界 ⇒ compact（帳篷函數）；每個連續 $f$ 均勻連續 ⇏ compact（孤獨度規）。
- **perfect**：連續不保（常數函數、$\arctan$）；同胚 + bounded（在 $\mathbb R^n$）才保：$\mathbf x_n\to\mathbf x$ 相異 ⇒ $f(\mathbf x_n)\to f(\mathbf x)$ 相異。

---

## 10. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 均勻連續、梯度有界 | 第 25 集 $\mathbb R^n$ 中的均勻連續 |
| complete、連續 | 第 26 集 收縮寫像定理 |
| compact 上連續函數取最大最小 | 第 43 集起 積分、多變數極值 |

---

## 附：本集一句話總結

> **把 $[a,b]$ 上連續函數的三大定理搬到 metric space：連續函數保 compact（⇒ 最大最小值、均勻連續）、保 connected（⇒ 中間值）；但不保 perfect，要同胚（在 $\mathbb R^n$ 中再加 bounded）才保。**

---

## ⚠️ 待確認清單

1. [▶ 06:01](https://youtu.be/zpxYR4djJFA?t=361) 拓樸的例子 $\{(\frac1n,1]\}$ 的確切寫法。
2. [▶ 1:24:58](https://youtu.be/zpxYR4djJFA?t=5098) 習題 B 修正後加的條件。
3. 上課日期：逐字稿和講義都沒寫。

---

*筆記依據陳金次教授「高等微積分」單元 24 錄影逐字稿（whisper large-v3-turbo，1:42:00）與講義 `24_講義_連續函數諸性質(1).pdf` 整理。*
