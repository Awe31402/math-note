---
course: 高等微積分（臺大數學系，101 學年度）
episode: 61
lecture: 單元 61
date: 待補
video: https://youtu.be/13qaU71ALHE
notes: 講義 `62_講義_隱函數定理(1).pdf`（第十五章）§15.1 定理 15-1 證明：第一部份 1–5（1-1、g 連續、b ∈ interior f(S)、U,V）、第二部份 g ∈ C¹、Remark f ∈ Cᵖ ⇒ g ∈ Cᵖ
---

# 第 61 集 · 單元 61：反函數定理的證明 [▶ 影片](https://youtu.be/13qaU71ALHE)

← 上一集：[60](60-inverse-function-theorem-intro.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[62](62-implicit-function-theorem.md) →

> **課程**：高等微積分（Advanced Calculus），臺大數學系，NTU OCW 101 學年度 — 第 61 集
> **講者**：陳金次教授
> **來源**：YouTube 錄影逐字稿（1:32:26，whisper large-v3-turbo）＋ 講義 `62_講義_隱函數定理(1).pdf` §15.1
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【Q&A】` 學生提問與回答
> - `【講義補充】` 講義有、課堂沒講
> - `⚠️ 逐字稿缺字` 字幕聽錯；寫出原字幕和修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：「反函數定理」聽成「環藍術／緩蘭素／粉蘭素／法南術／反難數／反彈數」，「隱函數定理」聽成「隱藍術／引蘭素」，「Lagrange 乘子法」聽成「Lagrange橙子法」，「Apostol」聽成「Apost／apostor／aposto」，「State and prove」聽成「State and Proof」，「默寫」聽成「莫寫／墨學」，「Jacobian」聽成「Jacobin／Giacobian／Jocobin」，「compact」聽成「compat／看貝／compensant」，「topology」聽成「toboloid」，「均值定理」聽成「禁止定理」，「homogeneous」聽成「其次次」（齊次式），「Cramer's rule」聽成「grammer rule／clamour rule」，「Kronecker delta」聽成「Chronic符號」，「線性代數」聽成「解放生死」，「contraction mapping」聽成「construction mapping」，「極小值」聽成「績效值／幾小時」，「1-1, onto」聽成「1 1 on 2」，「interior」照用，「continuous」聽成「抗力」，「大功告成」聽成「大公快告成」。開頭「字幕?」重複、[05:41]–[07:12] 的雜字、結尾「优优独播剧场」是字幕雜訊，略去。以下一律用正確的字。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 開場：反函數、隱函數定理的地位](#1-開場反函數隱函數定理的地位)
- [2. 複習：在 S 上 1-1](#2-複習在-s-上-1-1)
- [3. 反函數 g 在 f(S) 上連續](#3-反函數-g-在-fs-上連續)
- [4. b 在 f(S) 的內部](#4-b-在-fs-的內部)
- [5. 取 U、V：第一部份完成](#5-取-uv第一部份完成)
- [6. 第二部份：g ∈ C¹](#6-第二部份g--c)
- [7. f ∈ Cᵖ ⇒ g ∈ Cᵖ](#7-f--cᵖ--g--cᵖ)
- [8. 一頁速查表](#8-一頁速查表)
- [9. 與後續集數的連結](#9-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 講義 |
|---|---|---|
| 開場 | [▶ 00:00](https://youtu.be/13qaU71ALHE?t=0) | 歷史的回憶 |
| 複習 1-1 | [▶ 08:20](https://youtu.be/13qaU71ALHE?t=500) | 第一部份 1–2 |
| $g$ 連續 | [▶ 23:43](https://youtu.be/13qaU71ALHE?t=1423) | 第一部份 3 |
| $\mathbf b$ 在內部 | [▶ 28:56](https://youtu.be/13qaU71ALHE?t=1736) | 第一部份 4 |
| $U$、$V$ | [▶ 1:01:42](https://youtu.be/13qaU71ALHE?t=3702) | 第一部份 5 |
| $g\in C^1$ | [▶ 1:04:32](https://youtu.be/13qaU71ALHE?t=3872) | 第二部份 |
| $C^p$ | [▶ 1:28:42](https://youtu.be/13qaU71ALHE?t=5322) | Remark |

---

## 1. 開場：反函數、隱函數定理的地位

[▶ 00:00](https://youtu.be/13qaU71ALHE?t=0)

【口頭】這在高等微積分裡是滿深的定理，很多同學學完以後這裡都模模糊糊。之前介紹 Lagrange 乘子法時用幾何直觀處理——不嚴謹，但很有感覺；比較嚴謹的做法應該從隱函數定理把方程解出來、代進去求極值。當時還沒講到，所以用直觀處理。 [▶ 00:32](https://youtu.be/13qaU71ALHE?t=32)

【口頭】[▶ 01:53](https://youtu.be/13qaU71ALHE?t=113) 老師那個時代流行用 Apostol，一個定理接一個定理；期中、期末一定考「State and prove 某定理」，反函數定理每年必考。有同學能把 Apostol 的定理逐字背出來，有學長每天清晨五點起來默寫反函數定理；這樣下功夫也累積了功力，那位學長後來在美國自己的領域小有名氣，有定理以他為名。「任何事情用心用功總是會有收穫」，但默寫不是好方法。

【口頭】[▶ 04:35](https://youtu.be/13qaU71ALHE?t=275) 老師不會考 state and prove 反函數定理，但它的應用一定會考；今天發的習題是反函數、隱函數定理的應用，希望從習題體會它們的內涵。

---

## 2. 複習：在 S 上 1-1

[▶ 08:20](https://youtu.be/13qaU71ALHE?t=500)

問題：$y_i=f_i(x_1,\dots,x_n)$，能否局部解成 $x_i=g_i(y_1,\dots,y_n)$？

【口頭】[▶ 09:24](https://youtu.be/13qaU71ALHE?t=564) Jacobian $\ne0$ 表示一塊正的體積映過去還是正的體積；Jacobian $=0$ 時體積可能變 0（例如三維變二維），就不一定可解。

1. $A(P_1,\dots,P_n)=\det\left[D_jf_i(P_i)\right]$ 是 $\mathbb R^{n^2}$ 上的連續函數；$J_{\mathbf f}(\mathbf a)\ne0$ ⇒ 存在 $\delta$，$A\ne0$ 當所有 $P_i\in B_\delta(\mathbf a)$。 [▶ 09:59](https://youtu.be/13qaU71ALHE?t=599)
2. 取 $r<\delta$，$S=\overline{B_r(\mathbf a)}$。取 closure ⇒ 有界閉 ⇒ compact。 [▶ 12:35](https://youtu.be/13qaU71ALHE?t=755)
3. **$\mathbf f$ 在 $S$ 上 1-1** [▶ 14:10](https://youtu.be/13qaU71ALHE?t=850)：若 $\mathbf f(\mathbf x_1)=\mathbf f(\mathbf x_2)$，$S$ convex，均值定理給 $P_i$ 在連線上，
$$
0=f_i(\mathbf x_1)-f_i(\mathbf x_2)=\sum_{j=1}^n\frac{\partial f_i}{\partial x_j}(P_i)\,(x_{1j}-x_{2j}),\qquad i=1,\dots,n .\qquad(1)
$$
   $n\times n$ 齊次線性方程組，係數行列式 $A(P_1,\dots,P_n)\ne0$ ⇒ 只有零解 ⇒ $\mathbf x_1=\mathbf x_2$。 [▶ 17:50](https://youtu.be/13qaU71ALHE?t=1070)

【口頭】這裡就是為什麼要 $P_1,\dots,P_n$——不同的 $f_i$ 有不同的中間點。 [▶ 14:40](https://youtu.be/13qaU71ALHE?t=880)

---

## 3. 反函數 g 在 f(S) 上連續

[▶ 23:43](https://youtu.be/13qaU71ALHE?t=1423)

$\mathbf f:S\to\mathbf f(S)$ 是 1-1、onto，所以有反函數 $\mathbf g:\mathbf f(S)\to S$。

**用 topology 的觀點看連續** [▶ 13:09](https://youtu.be/13qaU71ALHE?t=789)：連續有三個等價說法——$\varepsilon$-$\delta$；開集的逆像是開集；閉集的逆像是閉集。

**證明** [▶ 25:04](https://youtu.be/13qaU71ALHE?t=1504)：

1. 設 $K\subset S$ 是閉集（$S$ 本身閉，所以 $K$ 在 $\mathbb R^n$ 也閉）。
2. compact 集裡的閉集是 compact ⇒ $K$ compact。 [▶ 25:35](https://youtu.be/13qaU71ALHE?t=1535)
3. $\mathbf f$ 連續，連續函數保 compact ⇒ $\mathbf f(K)$ compact ⇒ 在 $\mathbf f(S)$ 中閉。
4. $\mathbf f(K)=\mathbf g^{-1}(K)$：閉集的逆像是閉集 ⇒ $\mathbf g$ 連續。 [▶ 27:56](https://youtu.be/13qaU71ALHE?t=1676)

【口頭】這就是為什麼一開始要取 closure：要用到 compact 的性質。 [▶ 26:09](https://youtu.be/13qaU71ALHE?t=1569)

---

## 4. b 在 f(S) 的內部

[▶ 28:56](https://youtu.be/13qaU71ALHE?t=1736)

**要排除的情形（二維的圖）** [▶ 30:01](https://youtu.be/13qaU71ALHE?t=1801)：一個圓形橡皮，把裡面某點 $P$ 拉上去再壓回平面，$P$ 在 $S$ 的內部，$\mathbf f(P)$ 卻不在 $\mathbf f(S)$ 的內部。

【課堂討論】[▶ 32:10](https://youtu.be/13qaU71ALHE?t=1930) 學生說：這樣就不是 1-1 了。老師：「你講得很好」——跑到外面去會破壞 1-1，所以不會發生；但直覺歸直覺，還是要講清楚。 [▶ 33:12](https://youtu.be/13qaU71ALHE?t=1992)

**步驟 1：邊界離 $\mathbf b$ 有正距離** [▶ 34:12](https://youtu.be/13qaU71ALHE?t=2052)

$\mathbf f$ 在 $S$ 上 1-1，$\mathbf a$ 在內部，所以 $\mathbf f(\mathbf x)\ne\mathbf b$ $\forall\mathbf x\in\partial S$。$\partial S$ compact，$\|\mathbf f(\mathbf x)-\mathbf b\|$ 連續 ⇒ 取到最小值
$$
\lambda=\min_{\mathbf x\in\partial S}\|\mathbf f(\mathbf x)-\mathbf b\|>0 .
$$
[▶ 36:29](https://youtu.be/13qaU71ALHE?t=2189)

> ⚠️ 逐字稿缺字：[▶ 37:03](https://youtu.be/13qaU71ALHE?t=2223) 老師寫成 $\mathbf f(\mathbf x)-\mathbf a$，學生提醒應為 $-\mathbf b$（$\mathbf b=\mathbf f(\mathbf a)$）。

**步驟 2：Claim $B_{\lambda/2}(\mathbf b)\subset\mathbf f(S)$** [▶ 38:48](https://youtu.be/13qaU71ALHE?t=2328)

給 $\mathbf y\in B_{\lambda/2}(\mathbf b)$，看 $\|\mathbf f(\mathbf x)-\mathbf y\|$ 在 compact 集 $S$ 上的最小值：

- $\mathbf x\in\partial S$：$\|\mathbf f(\mathbf x)-\mathbf y\|\ge\|\mathbf f(\mathbf x)-\mathbf b\|-\|\mathbf b-\mathbf y\|>\lambda-\frac\lambda2=\frac\lambda2$。 [▶ 41:29](https://youtu.be/13qaU71ALHE?t=2489)
- $\mathbf x=\mathbf a$：$\|\mathbf f(\mathbf a)-\mathbf y\|=\|\mathbf b-\mathbf y\|<\frac\lambda2$。 [▶ 42:29](https://youtu.be/13qaU71ALHE?t=2549)

所以最小值發生在 $S$ 的**內部**某點 $\mathbf x_0$。 [▶ 43:01](https://youtu.be/13qaU71ALHE?t=2581)

**步驟 3：最小值是 0，即 $\mathbf f(\mathbf x_0)=\mathbf y$** [▶ 44:17](https://youtu.be/13qaU71ALHE?t=2657)

絕對值不好算，平方：$F(\mathbf x)=\sum_{i=1}^n\left(f_i(\mathbf x)-y_i\right)^2$ 在內部點 $\mathbf x_0$ 取最小 ⇒ 偏導數為 0： [▶ 48:09](https://youtu.be/13qaU71ALHE?t=2889)
$$
\frac{\partial F}{\partial x_j}(\mathbf x_0)=2\sum_{i=1}^n\frac{\partial f_i}{\partial x_j}(\mathbf x_0)\left(f_i(\mathbf x_0)-y_i\right)=0,\qquad j=1,\dots,n .\qquad(2)
$$
(2) 是 $f_i(\mathbf x_0)-y_i$ 的齊次線性方程組，係數行列式是 $J_{\mathbf f}(\mathbf x_0)$（轉置）$\ne0$ ⇒ 只有零解 ⇒ $\mathbf f(\mathbf x_0)=\mathbf y$。 [▶ 53:12](https://youtu.be/13qaU71ALHE?t=3192) 所以 $B_{\lambda/2}(\mathbf b)\subset\mathbf f(S)$，$\mathbf b$ 是內點。

> ⚠️ 逐字稿缺字：[▶ 49:18](https://youtu.be/13qaU71ALHE?t=2958)–[▶ 52:39](https://youtu.be/13qaU71ALHE?t=3159) 老師第一次偏導寫錯（「這裡沒有 $i$」「導錯了」），[▶ 59:30](https://youtu.be/13qaU71ALHE?t=3570) 休息後更正為上面的 (2) 式。

【Q&A】[▶ 56:05](https://youtu.be/13qaU71ALHE?t=3365) 學生問：如果最小點在邊界上呢？老師：「問得很好」——只有在內部取 local minimum，才能推出導數為 0；最小點在邊界上就沒有這個結論（單變數時 $x_0$ 是端點的最小值，$f'(x_0)$ 不一定是 0）。這裡邊界上都 $>\frac\lambda2$、內部有一點 $<\frac\lambda2$，所以 compact 集上的最小點一定在內部。 [▶ 58:29](https://youtu.be/13qaU71ALHE?t=3509)

【口頭】[▶ 55:04](https://youtu.be/13qaU71ALHE?t=3304) 很漂亮的做法：先證極小點在內部，再平方、偏導為零，得齊次方程組，係數行列式不為零。老師喜歡這個古典解法，一步一步有脈絡可循，也看得出裡面的功力。 [▶ 45:25](https://youtu.be/13qaU71ALHE?t=2725)

【講義補充】講義把步驟 1–3 稱為少林功夫三招：「鳳凰舞空」（$\lambda>0$，騰空才能在空中畫鄰域）、「玉蚌生珠」（取 $V=B_{\lambda/2}(\mathbf b)$，最小值在內部）、「仙女採珠」（證 $\mathbf f(\mathbf x_0)=\mathbf y$）。並說若沒有「$J_{\mathbf f}\ne0$ on $S$」守衛，$\mathbf b\in\partial\mathbf f(S)$ 是可能的（單變數圖中此時 $f'(a)=0$）。

---

## 5. 取 U、V：第一部份完成

[▶ 1:01:42](https://youtu.be/13qaU71ALHE?t=3702)

$V=B_{\lambda/2}(\mathbf b)$，$U=\mathbf f^{-1}(V)\cap S$。$\mathbf f:U\to V$ 1-1、onto，反函數 $\mathbf g:V\to U$，$\mathbf g(\mathbf f(\mathbf x))=\mathbf x$ $\forall\mathbf x\in U$。定理第一部份證完。 [▶ 1:03:27](https://youtu.be/13qaU71ALHE?t=3807)

---

## 6. 第二部份：g ∈ C¹

[▶ 1:04:32](https://youtu.be/13qaU71ALHE?t=3872)

【口頭】也很古典：化成線性方程組來解，從係數看出 $C^1$。 [▶ 1:05:10](https://youtu.be/13qaU71ALHE?t=3910)

1. $\mathbf g=(g_1,\dots,g_n)$，$\mathbf x=\mathbf g(\mathbf y)$。$\mathbf u_k=(0,\dots,1,\dots,0)$（第 $k$ 座標為 1），$|t|$ 小時 $\mathbf y+t\mathbf u_k\in V$。要看 [▶ 1:06:13](https://youtu.be/13qaU71ALHE?t=3973)
$$
\frac{\partial g_j}{\partial y_k}(\mathbf y)=\lim_{t\to0}\frac{g_j(\mathbf y+t\mathbf u_k)-g_j(\mathbf y)}t .
$$
2. 令 $\mathbf x'=\mathbf g(\mathbf y+t\mathbf u_k)$、$\mathbf x=\mathbf g(\mathbf y)$。則 $\mathbf f(\mathbf x')-\mathbf f(\mathbf x)=t\mathbf u_k$，即 $f_i(\mathbf x')-f_i(\mathbf x)=t\,\delta_{ik}$（Kronecker delta）。 [▶ 1:09:31](https://youtu.be/13qaU71ALHE?t=4171)
3. 均值定理（$S$ convex，$P_i\in S$）： [▶ 1:11:58](https://youtu.be/13qaU71ALHE?t=4318)
$$
\sum_{j=1}^n\frac{\partial f_i}{\partial x_j}(P_i)\,(x_j'-x_j)=t\,\delta_{ik},\qquad i=1,\dots,n .\qquad(3)
$$
4. 前兩次是齊次，這次不是；用 Cramer's rule，係數行列式 $A(P_1,\dots,P_n)\ne0$： [▶ 1:15:05](https://youtu.be/13qaU71ALHE?t=4505)
$$
x_j'-x_j=\frac{t\,A_j(P_1,\dots,P_n)}{A(P_1,\dots,P_n)},\qquad(4)
$$
   $A_j$ 是把 $A$ 的第 $j$ 行換成 $(0,\dots,1,\dots,0)^T$（1 在第 $k$ 位）。 [▶ 1:19:22](https://youtu.be/13qaU71ALHE?t=4762)
5. 除以 $t$、令 $t\to0$：$\mathbf g$ 連續 ⇒ $\mathbf x'\to\mathbf x$ ⇒ 所有 $P_i\to\mathbf x$（「大家都回歸本位」）： [▶ 1:22:30](https://youtu.be/13qaU71ALHE?t=4950)
$$
\frac{\partial g_j}{\partial y_k}(\mathbf y)=\frac{A_j(\mathbf x)}{J_{\mathbf f}(\mathbf x)}=\frac{A_j(\mathbf g(\mathbf y))}{J_{\mathbf f}(\mathbf g(\mathbf y))} .\qquad(5)
$$
6. $\mathbf f\in C^1$ ⇒ $\frac{\partial f_i}{\partial x_j}$ 連續；$\mathbf g$ 連續 ⇒ 合成 $\frac{\partial f_i}{\partial x_j}(\mathbf g(\mathbf y))$ 連續 ⇒ 分子、分母連續，分母 $\ne0$ ⇒ $\frac{\partial g_j}{\partial y_k}$ 連續。$\mathbf g\in C^1(V)$。 [▶ 1:26:48](https://youtu.be/13qaU71ALHE?t=5208)

> ⚠️ 逐字稿缺字：[▶ 1:20:57](https://youtu.be/13qaU71ALHE?t=4857) 老師發現 (4) 漏了 $t$，當場補上。

---

## 7. f ∈ Cᵖ ⇒ g ∈ Cᵖ

[▶ 1:28:42](https://youtu.be/13qaU71ALHE?t=5322)

看 (5) 式：$\mathbf f\in C^2$ ⇒ $\frac{\partial f_i}{\partial x_j}\in C^1$；已知 $\mathbf g\in C^1$ ⇒ 合成仍 $C^1$ ⇒ 分子、分母 $C^1$，分母 $\ne0$ ⇒ $\frac{\partial g_j}{\partial y_k}\in C^1$ ⇒ $\mathbf g\in C^2$。 [▶ 1:30:05](https://youtu.be/13qaU71ALHE?t=5405) 依此類推： [▶ 1:31:45](https://youtu.be/13qaU71ALHE?t=5505)
$$
\mathbf f\in C^p(U)\ \Rightarrow\ \mathbf g\in C^p(V),\qquad p\ge1 .
$$

【講義補充】講義接著是 §15.2 大域存在問題：$J_{\mathbf f}\ne0$ 處處成立時，反函數是否大域存在？$n=1$ 是；$n=2$ 時 $e^z$ 的 Jacobian $=e^{2x}\ne0$，但週期 $2\pi i$，否。定理 15-2（大域存在定理）：$\Omega$ compact、$J_{\mathbf f}\ne0$、$\mathbf f$ 在 $\partial\Omega$ 上 1-1 ⇒ 反函數在 $\mathbf f(\Omega)$ 上存在且 $C^1$。本集逐字稿沒講到這部分。

---

## 8. 一頁速查表

- **1-1**：$\nabla f_i(P_i)\cdot(\mathbf x_1-\mathbf x_2)=0$，係數行列式 $A(P_1,\dots,P_n)\ne0$ ⇒ $\mathbf x_1=\mathbf x_2$。
- **$\mathbf g$ 連續**：$K$ 閉 ⊂ compact $S$ ⇒ $K$ compact ⇒ $\mathbf f(K)$ compact ⇒ 閉；閉集逆像閉。
- **$\mathbf b$ 內點**：$\lambda=\min_{\partial S}\|\mathbf f-\mathbf b\|>0$；$\mathbf y\in B_{\lambda/2}(\mathbf b)$ ⇒ $\|\mathbf f-\mathbf y\|^2$ 在內部 $\mathbf x_0$ 取最小 ⇒ $\sum_i\partial_jf_i(\mathbf x_0)(f_i(\mathbf x_0)-y_i)=0$，$J_{\mathbf f}(\mathbf x_0)\ne0$ ⇒ $\mathbf f(\mathbf x_0)=\mathbf y$。
- **$\mathbf g\in C^1$**：$\sum_j\partial_jf_i(P_i)(x_j'-x_j)=t\delta_{ik}$，Cramer ⇒ $\frac{\partial g_j}{\partial y_k}=\frac{A_j(\mathbf g(\mathbf y))}{J_{\mathbf f}(\mathbf g(\mathbf y))}$，連續。
- **$C^p$**：由同一公式歸納。

---

## 9. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 反函數定理 ⇒ 隱函數定理 | 第 62–63 集 |
| 隱函數定理 ⇒ Lagrange 乘子法的嚴謹版本 | 第 64 集 |

---

## 附：本集一句話總結

> **反函數定理的古典證明：在閉球 $S$ 上用 $A(P_1,\dots,P_n)\ne0$ 證 1-1；compact 讓反函數連續；邊界離 $\mathbf b$ 有正距離 $\lambda$，在 $B_{\lambda/2}(\mathbf b)$ 中任取 $\mathbf y$，$\|\mathbf f-\mathbf y\|^2$ 的最小點在內部，偏導為零加上 Jacobian 非零得 $\mathbf f(\mathbf x_0)=\mathbf y$；最後用 Cramer's rule 寫出 $\partial g_j/\partial y_k=A_j/J_{\mathbf f}$，得 $C^1$，並歸納到 $C^p$。**

---

## ⚠️ 待確認清單

1. 上課日期：逐字稿和講義都沒寫。

---

*筆記依據陳金次教授「高等微積分」單元 61 錄影逐字稿（whisper large-v3-turbo，1:32:26）與講義 `62_講義_隱函數定理(1).pdf` 整理。*
