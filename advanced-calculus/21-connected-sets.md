---
course: 高等微積分（臺大數學系，101 學年度）
episode: 21
lecture: 單元 21
date: 待補
video: https://youtu.be/d4dlDg3_h70
notes: 講義 `19_講義_Metric Space(1).pdf`（第六章）§6.4 連通集：定義 6.4.1–6.4.5、定理 6.4.1、6.4.3、6.4.4（path connected ⇒ connected；連通空間中又開又閉）、6.4.5（open + connected ⇒ path connected）pp. 11–16
---

# 第 21 集 · 單元 21：Connected Sets [▶ 影片](https://youtu.be/d4dlDg3_h70)

← 上一集：[20](20-compact-iff-sequentially-compact.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[22](22-baire-category-theorem.md) →

> **課程**：高等微積分（Advanced Calculus），臺大數學系，NTU OCW 101 學年度 — 第 21 集
> **講者**：陳金次教授
> **來源**：YouTube 錄影逐字稿（1:32:40，whisper large-v3-turbo）＋ 講義 `19_講義_Metric Space(1).pdf` pp. 11–16
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【Q&A】` 學生提問與回答
> - `【課堂討論】` 講者問、學生答
> - `【講義補充】` 講義有、課堂沒講
> - `⚠️ 逐字稿缺字` 字幕聽錯；寫出原字幕和修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：「separated」聽成「separate／Cebrey」，「空集合」聽成「空氣核／空氣合／空幾何」，「intersection」聽成「indexion／relation／indexing／intercession」，「closure」聽成「Corture／Crossure」，「connected」聽成「Connexate／黏通」，「totally disconnected」聽成「全然的徽年通」，「path connected」聽成「Paste Connect／PASS CONNECT」，「Cantor set」聽成「canto set／Candle Set」，「metric space」聽成「max space／matric space」，「lemma」聽成「例碼」，「開 ball」聽成「open wall／open mode」。以下一律用正確的字。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 分離集（separated sets）](#1-分離集separated-sets)
- [2. 定理 6.4.1：分離 ⇔ 被互斥開集隔開](#2-定理-641分離--被互斥開集隔開)
- [3. 連通集；定理 6.4.3：$\mathbb R$ 中連通 ⇔ 區間](#3-連通集定理-643mathbb-r-中連通--區間)
- [4. 遍分離集（totally disconnected）](#4-遍分離集totally-disconnected)
- [5. 連續曲線、path connected](#5-連續曲線path-connected)
- [6. 定理 6.4.4：path connected ⇒ connected](#6-定理-644path-connected--connected)
- [7. $\mathbb R^n$ 中 open + connected ⇒ path connected](#7-mathbb-rn-中-open--connected--path-connected)
- [8. 一頁速查表](#8-一頁速查表)
- [9. 與後續集數的連結](#9-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 講義 |
|---|---|---|
| 分離集與例子 | [▶ 00:00](https://youtu.be/d4dlDg3_h70?t=0) | 定義 6.4.1、例 1–5 |
| 分離 ⇔ 互斥開集 | [▶ 10:06](https://youtu.be/d4dlDg3_h70?t=606) | 定理 6.4.1 |
| 連通、$\mathbb R$ 中的連通集 | [▶ 23:46](https://youtu.be/d4dlDg3_h70?t=1426) | 定義 6.4.2、定理 6.4.3 |
| 遍分離 | [▶ 40:16](https://youtu.be/d4dlDg3_h70?t=2416) | 定義 6.4.3 |
| path connected | [▶ 51:42](https://youtu.be/d4dlDg3_h70?t=3102) | 定義 6.4.4–6.4.5 |
| path connected ⇒ connected | [▶ 1:02:45](https://youtu.be/d4dlDg3_h70?t=3765) | 定理 6.4.4 |
| open + connected ⇒ path connected | [▶ 1:17:50](https://youtu.be/d4dlDg3_h70?t=4670) | 定理 6.4.5 |

---

## 1. 分離集（separated sets）

[▶ 00:00](https://youtu.be/d4dlDg3_h70?t=0)

【口頭】簡單說就是兩個集合 $A$、$B$ 互相分離。

**定義 6.4.1**：$(X,d)$ metric space，$A,B\subset X$，$A,B\ne\emptyset$。若
$$
\bar A\cap B=\emptyset\quad\text{且}\quad A\cap\bar B=\emptyset ,
$$
稱 $A,B$ 二集合為**分離**（separated）。

**例** [▶ 01:01](https://youtu.be/d4dlDg3_h70?t=61)：

1. 在 $\mathbb R$ 中，$(-1,0)$ 與 $(0,1)$ 分離。
2. $[0,1]$ 中的有理點集與無理點集**非**分離。 [▶ 01:32](https://youtu.be/d4dlDg3_h70?t=92)
3. $\mathbb R^2$ 中 $A=\{(x,y):y>x^2\}$（拋物線內部）、$B=\{(x,y):y<0\}$（下半平面）：兩者都 open，$\bar A\cap B=\emptyset$、$A\cap\bar B=\emptyset$，分離。 [▶ 02:15](https://youtu.be/d4dlDg3_h70?t=135)
4. $A$ = $y$ 軸、$B=\{(x,y):y=\sin\frac1x,\ x>0\}$：$B$ 在 $y$ 軸旁邊無窮震盪，$y$ 軸上 $\{(0,y):-1\le y\le1\}$ 這一段每一點都是 $B$ 的 limit point，所以 $\bar B\cap A\ne\emptyset$，**非**分離。 [▶ 03:52](https://youtu.be/d4dlDg3_h70?t=232)
5. $A=\{y=\sin\frac1x,\ x>0\}$、$B=\{y=\sin\frac1x,\ x<0\}$（左右兩條震盪曲線）：$\bar A\cap B=\emptyset$，$\bar B\cap A=\emptyset$，分離。 [▶ 08:24](https://youtu.be/d4dlDg3_h70?t=504)

> ⚠️ 逐字稿缺字：[▶ 04:33](https://youtu.be/d4dlDg3_h70?t=273)–[▶ 07:21](https://youtu.be/d4dlDg3_h70?t=441) 例 4 黑板上 $A$、$B$ 寫反、又改回（「改過來吧，因為已經寫了」），中間有亂碼。講義寫的是 $\bar A\cap B$ 的形式（$A$ 為曲線時是 $\bar A\cap B\ne\emptyset$），意思一樣：曲線的 closure 碰到 $y$ 軸。

---

## 2. 定理 6.4.1：分離 ⇔ 被互斥開集隔開

[▶ 10:06](https://youtu.be/d4dlDg3_h70?t=606)

**定理 6.4.1**：$A,B$ 分離 ⇔ 存在互不相交的開集 $U,V$，$A\subset U$、$B\subset V$。

**證明 (⇒)** [▶ 12:27](https://youtu.be/d4dlDg3_h70?t=747)：

1. $A\cap\bar B=\emptyset$ ⇒ $A\subset\bar B^c$（open）⇒ $\forall x\in A$，$\exists B_{r_x}(x)\subset\bar B^c$。令 $U=\bigcup_{x\in A}B_{\frac12r_x}(x)$（**縮一半**），$U$ open，$A\subset U$。 [▶ 13:29](https://youtu.be/d4dlDg3_h70?t=809)
2. 同理 $\bar A\cap B=\emptyset$ ⇒ $\forall y\in B$，$\exists B_{r_y}(y)\subset\bar A^c$。令 $V=\bigcup_{y\in B}B_{\frac12r_y}(y)$。 [▶ 14:45](https://youtu.be/d4dlDg3_h70?t=885)
3. **$U\cap V=\emptyset$**：若 $z\in U\cap V$，則 $z\in B_{\frac12r_x}(x)$、$z\in B_{\frac12r_y}(y)$ for some $x\in A$、$y\in B$。 [▶ 16:41](https://youtu.be/d4dlDg3_h70?t=1001)
$$
d(x,y)\le d(x,z)+d(z,y)<\tfrac12r_x+\tfrac12r_y\le\max\{r_x,r_y\}.
$$
   不妨設 $\max=r_x$，則 $y\in B_{r_x}(x)\subset\bar B^c$，但 $y\in B$，矛盾。 [▶ 18:03](https://youtu.be/d4dlDg3_h70?t=1083)

**證明 (⇐)** [▶ 21:40](https://youtu.be/d4dlDg3_h70?t=1300)：$A\subset U$、$B\subset V$、$U\cap V=\emptyset$ ⇒ $A\subset V^c$。$V^c$ closed ⇒ $\bar A\subset V^c$ ⇒ $\bar A\cap V=\emptyset$ ⇒ $\bar A\cap B=\emptyset$。同理 $A\cap\bar B=\emptyset$。故 $A,B$ 分離。 $\square$

> 以下**不是逐字稿內容**：「縮一半」的作用和均勻連續定理（第 13 集）一樣：兩個半徑各取一半，加起來不超過較大的那個半徑。

---

## 3. 連通集；定理 6.4.3：$\mathbb R$ 中連通 ⇔ 區間

[▶ 23:46](https://youtu.be/d4dlDg3_h70?t=1426)

**定義 6.4.2**：$E\subset X$ 稱為**連通集**（connected），若 $E$ 不能寫成 $E=A\cup B$，$A,B$ 分離（$A,B\ne\emptyset$，$\bar A\cap B=\emptyset$，$A\cap\bar B=\emptyset$）。 [▶ 25:05](https://youtu.be/d4dlDg3_h70?t=1505)

**定理 6.4.3**：$E\subset\mathbb R$ 為連通 ⇔ $\forall x,y\in E$，區間 $(x,y)\subset E$。【口頭】也就是 $E$ 是一個區間（可能開、可能閉、可能半開半閉）。這是 $\mathbb R$ 才有的特性。 [▶ 26:25](https://youtu.be/d4dlDg3_h70?t=1585)

**證明 (⇒)**（反證） [▶ 27:38](https://youtu.be/d4dlDg3_h70?t=1658)：

1. 若 $\exists x,y\in E$，$(x,y)\not\subset E$，則 $\exists z\in(x,y)$，$z\notin E$。
2. 令 $U=(-\infty,z)$、$V=(z,\infty)$，$A=E\cap U$、$B=E\cap V$。 [▶ 30:48](https://youtu.be/d4dlDg3_h70?t=1848)
3. $x\in A$、$y\in B$，$A,B\ne\emptyset$；$z\notin E$ ⇒ $E=A\cup B$；$A\subset U$、$B\subset V$，$U,V$ 為互斥開集 ⇒ $A,B$ 分離（定理 6.4.1）。與 $E$ 連通矛盾。

**證明 (⇐)** [▶ 34:31](https://youtu.be/d4dlDg3_h70?t=2071)：

1. 若 $E$ 非連通，$E=A\cup B$，$A,B$ 分離 ⇒ 存在互斥開集 $U\supset A$、$V\supset B$。
2. 取 $x\in A$、$y\in B$（不妨 $x<y$），依假設 $(x,y)\subset E$。令 $S_1=(x,y)\cap U$、$S_2=(x,y)\cap V$，兩者都是 $\mathbb R$ 中的開集，互斥，$(x,y)=S_1\cup S_2$。 [▶ 36:49](https://youtu.be/d4dlDg3_h70?t=2209)
3. $\mathbb R$ 中的開集 = 可數個互斥開區間的聯集（第 17 集）。所以 $(x,y)$ = 可數個互斥開區間的聯集，且至少兩個（$S_1,S_2$ 都非空）。 [▶ 37:52](https://youtu.be/d4dlDg3_h70?t=2272)
4. 但 $(x,y)$ 是一個完完整整的區間，不可能這樣寫。矛盾。 $\square$ [▶ 39:11](https://youtu.be/d4dlDg3_h70?t=2351)

> 以下**不是逐字稿內容**：第 2、3 步要 $S_1,S_2$ 都非空。$y\in V$ 不在 $(x,y)$ 裡；但 $V$ open，$y$ 附近一小段 $(y-\delta,y)\subset V$，所以 $S_2\ne\emptyset$；同理 $S_1\ne\emptyset$。講義直接寫「$S_1,S_2$ 為 $\mathbb R$ 中非空開集」。另外「至少兩個不能是一個區間」：若 $(x,y)=\bigcup I_n$ 互斥、至少兩個，取某個 $I_1=(a,b)$，$b<y$（或 $a>x$），則 $b\in(x,y)$ 卻不在任何 $I_n$ 裡（在 $I_1$ 外，且其他 $I_n$ 若含 $b$ 就會和 $I_1$ 相交）。

【講義補充】例：$[0,1]$ 中的無理點集 $E$ 非連通：任取有理數 $r\in(0,1)$，$A=E\cap(-\infty,r)$、$B=E\cap(r,\infty)$ 分離。定理 6.4.2：$E_1,E_2$ 連通且非分離 ⇒ $E_1\cup E_2$ 連通。例：$E_1=\{(x,0):x\le0\}$、$E_2=\{y=\sin\frac1x,\ x>0\}$，$\bar E_2\cap E_1=\{\mathbf 0\}\ne\emptyset$，所以 $E_1\cup E_2$ 連通。

---

## 4. 遍分離集（totally disconnected）

[▶ 40:16](https://youtu.be/d4dlDg3_h70?t=2416)

**定義 6.4.3**：$E$ 為**遍分離集**（totally disconnected），若 $\forall x,y\in E$（$x\ne y$），存在分離集 $A,B$，$E=A\cup B$，$x\in A$、$y\in B$。 [▶ 40:46](https://youtu.be/d4dlDg3_h70?t=2446)

**例 1：$[0,1]$ 中的有理點集** [▶ 41:49](https://youtu.be/d4dlDg3_h70?t=2509)：給定有理數 $x<y$，取無理數 $\alpha$，$x<\alpha<y$。令 $U=(-\infty,\alpha)$、$V=(\alpha,\infty)$，$A=E\cap U$、$B=E\cap V$。$A,B$ 被兩個互斥開集包住 ⇒ 分離，$x\in A$、$y\in B$。 [▶ 43:24](https://youtu.be/d4dlDg3_h70?t=2604)

【Q&A】[▶ 42:19](https://youtu.be/d4dlDg3_h70?t=2539) 老師把 $E$ 寫成整個 $\mathbb R$，學生提醒是有理點；老師說「對，謝謝」。

**例 2：$[0,1]$ 中的 Cantor set** [▶ 46:31](https://youtu.be/d4dlDg3_h70?t=2791)：$x<y$ 在 Cantor set $E$ 中。挖、挖、挖，不管 $x,y$ 多接近，經過 $n$ 次（$n$ 夠大）以後，$x,y$ 中間一定會被挖到一個開區間 $(a_n,b_n)$。任取 $z\in(a_n,b_n)$，令 $U=(-\infty,z)$、$V=(z,\infty)$，$A=E\cap U$、$B=E\cap V$，論述和例 1 完全一樣。 [▶ 48:15](https://youtu.be/d4dlDg3_h70?t=2895)

**例 3：$[0,1]$ 中的無理點集**：和有理點的做法完全一樣（中間取一個有理數）。 [▶ 51:08](https://youtu.be/d4dlDg3_h70?t=3068)

> 以下**不是逐字稿內容**：例 2 中「一定會被挖到」：第 $n$ 次剩下的閉區間長度 $\frac1{3^n}$；當 $\frac1{3^n}<y-x$，$x,y$ 不可能落在同一個剩下的小區間裡，所以中間有被挖走的部分。

【講義補充】$[0,1]^2$ 的有理座標點集也是遍分離：$p\ne q$ 不妨設 $x_1\ne x_2$，在中間取無理數 $\alpha$，用直線 $x=\alpha$ 切開。

---

## 5. 連續曲線、path connected

[▶ 51:42](https://youtu.be/d4dlDg3_h70?t=3102)

【口頭】集合 $E$ 中任取兩點 $P$、$Q$，可以在 $E$ 裡用一條連續的曲線 $\gamma$ 把它們接起來，這種集合叫 path connected。

**定義 6.4.4（連續曲線）** [▶ 54:19](https://youtu.be/d4dlDg3_h70?t=3259)：$\varphi:[a,b]\to X$。稱 $\varphi$ 在 $x_0$ 連續，若 $\forall\varepsilon>0\ \exists\delta>0$，
$$
d(\varphi(x),\varphi(x_0))<\varepsilon\qquad\text{當 }|x-x_0|<\delta,\ x\in[a,b]
$$
（即 $\lim_{x\to x_0}\varphi(x)=\varphi(x_0)$）。$\varphi$ 在 $[a,b]$ 每一點連續，稱 $\Gamma=\varphi([a,b])$ 為 $X$ 中的連續曲線。【口頭】$\mathbb R$ 中寫絕對值，metric space 中寫 $d$。

**定義 6.4.5（path connected）** [▶ 52:47](https://youtu.be/d4dlDg3_h70?t=3167)：$E\subset X$ 稱為**弧連通**（path connected），若 $\forall p,q\in E$，存在連續曲線 $\Gamma\subset E$ 連接 $p,q$。

【課堂討論】[▶ 57:51](https://youtu.be/d4dlDg3_h70?t=3471) 老師問：connected（不能被兩個分離集聯集）和 path connected（任兩點可用連續曲線連起來），哪一個比較強？學生提到剛才那個「震盪」的例子。

**Remark：connected ⇏ path connected** [▶ 59:15](https://youtu.be/d4dlDg3_h70?t=3555)：$A=\{(x,0):x\le0\}$、$B=\{(x,y):y=\sin\frac1x,\ x>0\}$。$\bar B\cap A\ne\emptyset$（含原點），$E=A\cup B$ 為 connected。但取 $p\in A$、$q\in B$，不存在連續曲線 $\Gamma\subset E$ 連接 $p,q$，所以 $E$ 非 path connected。 [▶ 1:00:34](https://youtu.be/d4dlDg3_h70?t=3634)

> ⚠️ 待確認：課堂只說「沒辦法用連續曲線連起來」，沒有證明；講義也沒有證明。

---

## 6. 定理 6.4.4：path connected ⇒ connected

[▶ 1:02:45](https://youtu.be/d4dlDg3_h70?t=3765)

**定理 6.4.4**：$E\subset X$ path connected ⇒ $E$ connected。

**證明**（反證） [▶ 1:04:32](https://youtu.be/d4dlDg3_h70?t=3872)：

1. 若 $E=A\cup B$，$A,B$ 分離（非空）。取 $x\in A$、$y\in B$。$E$ path connected ⇒ 存在連續 $\varphi:[a,b]\to E$，$\varphi(a)=x$、$\varphi(b)=y$，$\Gamma=\varphi([a,b])\subset E$。 [▶ 1:06:09](https://youtu.be/d4dlDg3_h70?t=3969)
2. 令 $\Gamma_A=\Gamma\cap A$、$\Gamma_B=\Gamma\cap B$，$[a,b]=\varphi^{-1}(\Gamma_A)\cup\varphi^{-1}(\Gamma_B)$。 [▶ 1:08:17](https://youtu.be/d4dlDg3_h70?t=4097)
3. 令 $x_0=\sup\varphi^{-1}(\Gamma_A)\in[a,b]$。兩種情況： [▶ 1:09:44](https://youtu.be/d4dlDg3_h70?t=4184)
   - **(i) $x_0\in\varphi^{-1}(\Gamma_A)$**：則 $\varphi(x_0)\in A$，且 $x_0<b$（$\varphi(b)=y\in B$）。取 $x_n\searrow x_0$，$x_n\in(x_0,b]$；$x_n>\sup$，所以 $x_n\in\varphi^{-1}(\Gamma_B)$，$\varphi(x_n)\in B$。$\varphi$ 連續 ⇒ $\varphi(x_n)\to\varphi(x_0)$ ⇒ $\varphi(x_0)\in\bar B$。所以 $A\cap\bar B\ne\emptyset$，與分離矛盾。 [▶ 1:12:04](https://youtu.be/d4dlDg3_h70?t=4324)
   - **(ii) $x_0\in\varphi^{-1}(\Gamma_B)$**：則 $\varphi(x_0)\in B$；$x_0$ 是 sup，存在 $x_n\in\varphi^{-1}(\Gamma_A)$，$x_n\to x_0$，$\varphi(x_n)\in A$，$\varphi(x_0)\in\bar A$。$\bar A\cap B\ne\emptyset$，矛盾。 $\square$ [▶ 1:16:30](https://youtu.be/d4dlDg3_h70?t=4590)

> ⚠️ 逐字稿缺字：[▶ 1:13:24](https://youtu.be/d4dlDg3_h70?t=4404) 老師說「從 $y$ 這邊找 sequence」，點列記號在黑板上改來改去（$y_n$／$x_n$），以講義的 $x_n\searrow x_0$ 為準。

【口頭】[▶ 1:17:50](https://youtu.be/d4dlDg3_h70?t=4670) path connected 比 connected 強；但在 $\mathbb R^n$ 中加上一些條件，兩者又一樣。

---

## 7. $\mathbb R^n$ 中 open + connected ⇒ path connected

[▶ 1:17:50](https://youtu.be/d4dlDg3_h70?t=4670)

**引理（講義定理 6.4.4 第二個）** [▶ 1:19:01](https://youtu.be/d4dlDg3_h70?t=4741)：$(X,d)$ 為連通的 metric space，$A\subset X$ 既 open 又 closed ⇒ $A=\emptyset$ 或 $A=X$。

【口頭】「好像是習題，不難。」設 $A\ne\emptyset$、$A\ne X$，取 $A$ 和 $B=A^c$：$A$ open ⇒ $A^c$ closed；$A$ closed ⇒ $A^c$ open。 [▶ 1:19:42](https://youtu.be/d4dlDg3_h70?t=4782)
- $A$ closed ⇒ $\bar A\cap B=A\cap B=\emptyset$；
- $A$ open ⇒ $B$ closed ⇒ $A\cap\bar B=A\cap B=\emptyset$。
所以 $A,B$ 分離，$X=A\cup B$，違背 $X$ 連通。剩下的「你們自己去把它完成」。 [▶ 1:22:24](https://youtu.be/d4dlDg3_h70?t=4944)

**定理 6.4.5**：$\mathbb R^n$ 中，open + connected ⇒ path connected。

**證明** [▶ 1:22:54](https://youtu.be/d4dlDg3_h70?t=4974)：設 $E\ne\emptyset$ 為開連通集。任取 $\mathbf x_0\in E$，令
$$
A=\{\mathbf x\in E:\text{存在連續曲線在 }E\text{ 中連接 }\mathbf x\text{ 和 }\mathbf x_0\}.
$$
要證 $A=E$。依引理（把 $E$ 本身看作連通的 metric space），只需證 (1) $A\ne\emptyset$、(2) $A$ open、(3) $A$ closed（在 $E$ 中）。 [▶ 1:23:26](https://youtu.be/d4dlDg3_h70?t=5006)

1. **$A\ne\emptyset$** [▶ 1:25:48](https://youtu.be/d4dlDg3_h70?t=5148)：$E$ open ⇒ $\exists B_r(\mathbf x_0)\subset E$。$\forall\mathbf y\in B_r(\mathbf x_0)$，線段 $\overline{\mathbf x_0\mathbf y}\subset B_r(\mathbf x_0)\subset E$ 是連續曲線。所以 $B_r(\mathbf x_0)\subset A$。
2. **$A$ open** [▶ 1:28:00](https://youtu.be/d4dlDg3_h70?t=5280)：$\mathbf x\in A$，存在連續曲線 $\Gamma\subset E$ 連接 $\mathbf x_0$ 和 $\mathbf x$。$E$ open ⇒ $\exists B_r(\mathbf x)\subset E$。$\forall\mathbf y\in B_r(\mathbf x)$，令 $\Gamma'=\Gamma\cup\overline{\mathbf x\mathbf y}\subset E$，是連接 $\mathbf x_0$ 和 $\mathbf y$ 的連續曲線，所以 $\mathbf y\in A$。故 $B_r(\mathbf x)\subset A$。 [▶ 1:29:46](https://youtu.be/d4dlDg3_h70?t=5386)
3. **$A$ closed**：「類似，下次再來講。」 [▶ 1:31:56](https://youtu.be/d4dlDg3_h70?t=5516)

【講義補充】(3) 設 $\mathbf z\in E$ 為 $A$ 的 limit point。$E$ open ⇒ $\exists B_\delta(\mathbf z)\subset E$；$\mathbf z$ 為 limit point ⇒ $\exists\mathbf y\in B_\delta(\mathbf z)\cap A$，$\mathbf y\ne\mathbf z$；$\mathbf y\in A$ ⇒ 有連續曲線 $\Gamma\subset E$ 連接 $\mathbf x_0$ 和 $\mathbf y$；令 $\Gamma'=\Gamma\cup\overline{\mathbf y\mathbf z}\subset E$，則 $\mathbf z\in A$。故 $A$ 為 closed。

> 以下**不是逐字稿內容**：兩段連續曲線接起來仍是連續曲線：把參數區間重新拼接（例如 $[a,b]$ 接 $[b,b+1]$），在接點 $b$ 左右極限都等於 $\varphi(b)$。

---

## 8. 一頁速查表

- **分離**：$\bar A\cap B=\emptyset$ 且 $A\cap\bar B=\emptyset$。例：$(-1,0)$、$(0,1)$ 分離；$\mathbb Q\cap[0,1]$ 與無理點不分離；$y$ 軸與 $\sin\frac1x$（$x>0$）不分離；左右兩支 $\sin\frac1x$ 分離。
- **定理 6.4.1**：分離 ⇔ 有互斥開集 $U\supset A$、$V\supset B$。關鍵：$U=\bigcup B_{r_x/2}(x)$、$V=\bigcup B_{r_y/2}(y)$，$d(x,y)<\frac12r_x+\frac12r_y\le\max$。
- **連通**：不能寫成兩個分離集的聯集。**$\mathbb R$ 中連通 ⇔ 區間**。關鍵：(⇒) 用缺點 $z$ 切成 $(-\infty,z)$、$(z,\infty)$；(⇐) $(x,y)=S_1\cup S_2$ 會變成至少兩個互斥開區間的聯集，不可能。
- **遍分離**：任兩點都能被分離集分開。$\mathbb Q\cap[0,1]$、無理點、Cantor set 都是（中間取一點切開）。
- **path connected** ⇒ **connected**（$x_0=\sup\varphi^{-1}(\Gamma_A)$，用連續性得 $\varphi(x_0)\in A\cap\bar B$ 或 $\bar A\cap B$）。反向不對：$\{(x,0):x\le0\}\cup\{\sin\frac1x,\ x>0\}$。
- **連通空間中又開又閉 ⇒ $\emptyset$ 或全空間**。
- **$\mathbb R^n$ 中 open + connected ⇒ path connected**：$A$ = 能連到 $\mathbf x_0$ 的點，證非空、open、closed（都用小球內的線段接上去）。

---

## 9. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| closed 部分的證明（下集開頭） | 第 22 集 |
| nowhere dense、complete | 第 22 集 Baire's Category Theorem |
| 連續函數把連通集映成連通集（中間值定理的推廣） | 第 24 集起 連續函數諸性質 |

---

## 附：本集一句話總結

> **兩個集合「分離」＝彼此碰不到對方的 closure，等價於能被兩個互斥開集隔開；不能拆成分離兩塊的叫連通——在 $\mathbb R$ 裡連通就是區間；path connected 一定連通，反過來不一定（$\sin\frac1x$），但在 $\mathbb R^n$ 的開集上兩者一樣。**

---

## ⚠️ 待確認清單

1. [▶ 1:00:34](https://youtu.be/d4dlDg3_h70?t=3634) 「$\{(x,0):x\le0\}\cup\{\sin\frac1x\}$ 非 path connected」課堂與講義都沒證明。
2. 上課日期：逐字稿和講義都沒寫。

---

*筆記依據陳金次教授「高等微積分」單元 21 錄影逐字稿（whisper large-v3-turbo，1:32:40）與講義 `19_講義_Metric Space(1).pdf` 整理。*
