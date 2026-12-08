---
course: 高等微積分（臺大數學系，101 學年度）
episode: 57
lecture: 單元 57
date: 待補
video: https://youtu.be/i2Kc_3-NW7s
notes: 講義 `54_講義_函數列(1).pdf`（第十三章）§13.6 Weierstrass 證明的修正；§13.7 Arzela–Ascoli 定理（C[a,b] 是 Banach space、無收斂子序列的反例、定義 13-4 一致連續、定理 13-10、證一「羅漢降龍」、證二「天女散花」）
---

# 第 57 集 · 單元 57：Arzelà–Ascoli 定理 [▶ 影片](https://youtu.be/i2Kc_3-NW7s)

← 上一集：[56](56-weierstrass-stone-approximation.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[58](58-differentiation-under-integral.md) →

> **課程**：高等微積分（Advanced Calculus），臺大數學系，NTU OCW 101 學年度 — 第 57 集
> **講者**：陳金次教授
> **來源**：YouTube 錄影逐字稿（1:51:25，whisper large-v3-turbo）＋ 講義 `54_講義_函數列(1).pdf` §13.6–13.7
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【Q&A】` 學生提問與回答
> - `【課堂討論】` 講者問、學生答
> - `【講義補充】` 講義有、課堂沒講
> - `⚠️ 逐字稿缺字` 字幕聽錯；寫出原字幕和修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：「Weierstrass」聽成「Wethelswethels'／Westrath」，「Arzelà」聽成「Archita／Achita／Ajita／Achira／阿吉拉」，「Ascoli」聽成「阿斯科里／阿斯科麗／Archoling／Arcycology」，「Bolzano–Weierstrass（B-W）定理」聽成「BW電力／VW定理／Mosano-Westrath／Bossano」，「metric space」聽成「matric space」，「Banach space」聽成「Banahal space」，「Cauchy sequence」聽成「唯口去去滾池／coachy sequence／Cochie sequence」，「uniformly bounded」聽成「Union Mounted／unihonibunding」，「equicontinuous」聽成「Equicontinuous／Iquicontinuity／伊貴康林領」，「discontinuous」聽成「不黏去」，「subsequence」聽成「紫序列／指數列」，「open cover」聽成「open check cover／Open Carbon」，「finite subcover」聽成「finite subcoloring」，「compact」聽成「康北」，「斜線域」聽成「寫進域／斜進域」，「龍」照用。逐字稿中「方 autre 詞文的節目 int maxunuz」「英語彙彙彙彙…」「中文字幕志愿者 李宗盛」是字幕雜訊，略去。以下一律用正確的字。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 修正上次 Weierstrass 證明](#1-修正上次-weierstrass-證明)
- [2. C[a,b] 是 Banach space](#2-cab-是-banach-space)
- [3. 有界但沒有收斂子序列](#3-有界但沒有收斂子序列)
- [4. 一致連續（equicontinuity）](#4-一致連續equicontinuity)
- [5. Arzelà–Ascoli 定理](#5-arzelàascoli-定理)
- [6. 證一：迎龍法（羅漢降龍）](#6-證一迎龍法羅漢降龍)
- [7. 證二：有理點 + 對角線（天女散花）](#7-證二有理點--對角線天女散花)
- [8. 一頁速查表](#8-一頁速查表)
- [9. 與後續集數的連結](#9-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 講義 |
|---|---|---|
| Weierstrass 修正 | [▶ 00:00](https://youtu.be/i2Kc_3-NW7s?t=0) | §13.6 |
| Banach space | [▶ 23:26](https://youtu.be/i2Kc_3-NW7s?t=1406) | §13.7 |
| 反例 | [▶ 31:44](https://youtu.be/i2Kc_3-NW7s?t=1904) | §13.7 |
| 一致連續 | [▶ 43:39](https://youtu.be/i2Kc_3-NW7s?t=2619) | 定義 13-4 |
| 定理 | [▶ 49:12](https://youtu.be/i2Kc_3-NW7s?t=2952) | 定理 13-10 |
| 證一 | [▶ 52:02](https://youtu.be/i2Kc_3-NW7s?t=3122) | 證一 |
| 證二 | [▶ 1:20:26](https://youtu.be/i2Kc_3-NW7s?t=4826) | 證二 |

---

## 1. 修正上次 Weierstrass 證明

[▶ 00:00](https://youtu.be/i2Kc_3-NW7s?t=0)

上次有同學（第 56 集 Q&A）提出：積分範圍和 $x$ 有關，需要更正。

**問題** [▶ 04:29](https://youtu.be/i2Kc_3-NW7s?t=269)：$K_n$ 只在 $[-1,1]$ 上非零。若 $[a,b]$ 很大，
$$
(K_n*f)(x)=\frac1{2\alpha_n}\int_{x-1}^{x+1}\left(1-(x-t)^2\right)^nf(t)\,dt,
$$
上下限和 $x$ 有關，不能說它是多項式。 [▶ 05:31](https://youtu.be/i2Kc_3-NW7s?t=331)

【課堂討論】[▶ 06:35](https://youtu.be/i2Kc_3-NW7s?t=395) 老師問大家有什麼辦法解決，學生想不出來。老師的建議：**區間不要那麼大**，再用線性映射搬過去。 [▶ 07:53](https://youtu.be/i2Kc_3-NW7s?t=473)

**修正** [▶ 09:28](https://youtu.be/i2Kc_3-NW7s?t=568)：

1. **延拓一點點**：$f\in C[a,b]$，在兩端用直線延拓到 $[\alpha,\beta]=[a-\delta,b+\delta]$ 仍連續；convolution 在內部的 $[a,b]$ 上均勻收斂。 [▶ 10:32](https://youtu.be/i2Kc_3-NW7s?t=632)
2. **先設 $\beta-\alpha<1$**：$x\in[\alpha,\beta]$ 時 $[x-1,x+1]\supset[\alpha,\beta]$，所以（$f$ 在 $[\alpha,\beta]$ 外視為 0） [▶ 13:46](https://youtu.be/i2Kc_3-NW7s?t=826)
$$
(K_n*f)(x)=\frac1{2\alpha_n}\int_\alpha^\beta\left(1-(x-t)^2\right)^nf(t)\,dt,
$$
   上下限是常數，展開後確實是 $x$ 的多項式。 [▶ 14:16](https://youtu.be/i2Kc_3-NW7s?t=856)
3. **一般 $[a,b]$**：線性映射 $L(x)=2(b-a)x+a$ 把 $[0,\frac12]$ 映到 $[a,b]$。$f(L(x))$ 在 $[0,\frac12]$ 上連續 ⇒ 存在多項式 $P$，$|f(L(x))-P(x)|<\varepsilon$。令 $y=L(x)$、$x=\frac{y-a}{2(b-a)}$： [▶ 19:27](https://youtu.be/i2Kc_3-NW7s?t=1167)
$$
\left|f(y)-P\!\left(\frac{y-a}{2(b-a)}\right)\right|<\varepsilon\quad\forall y\in[a,b],
$$
   右邊仍是 $y$ 的多項式。 [▶ 20:41](https://youtu.be/i2Kc_3-NW7s?t=1241)

【Q&A】[▶ 12:34](https://youtu.be/i2Kc_3-NW7s?t=754) 學生問核函數要不要加 $\frac12$？老師：不需要，核就是拋物線 $n$ 次方除以它的面積，跟區間寬度無關。

> ⚠️ 逐字稿缺字：[▶ 17:52](https://youtu.be/i2Kc_3-NW7s?t=1072) 老師先寫 $L(x)=2bx+a$，學生提醒應為 $2(b-a)x+a$，老師同意。

---

## 2. C[a,b] 是 Banach space

[▶ 22:26](https://youtu.be/i2Kc_3-NW7s?t=1346)

【口頭】Arzelà 大約 1883 年提出這個定理，Ascoli 推廣它，兩人都是義大利數學家。（講義：兩人獨立思考，於 1880 年代提出一致連續的概念。）

**$\mathbb R^n$ 中的 B-W 定理** [▶ 23:26](https://youtu.be/i2Kc_3-NW7s?t=1406)：$\{x_n\}\subset\mathbb R^n$ 有界 ⇒ 有收斂子序列。一般 metric space 不對（看過很多例子）。

**$C[a,b]$ 與 sup norm** [▶ 24:37](https://youtu.be/i2Kc_3-NW7s?t=1477)：$\|f\|=\max_{a\le x\le b}|f(x)|$，誘導出 metric space。

**完備（complete）** [▶ 26:11](https://youtu.be/i2Kc_3-NW7s?t=1571)：完備的 normed linear space 叫 **Banach space**。

- $\{f_n\}$ 是 Cauchy：$\|f_m-f_n\|<\varepsilon$（$m,n>N$）⇔ $|f_m(x)-f_n(x)|<\varepsilon$ $\forall x$——正是均勻收斂的 Cauchy 準則。 [▶ 27:34](https://youtu.be/i2Kc_3-NW7s?t=1654)
- 所以 $f_n\rightrightarrows f$，$f_n$ 連續 ⇒ $f$ 連續（定理 13-1）⇒ $f\in C[a,b]$。不會跑出去，所以完備。 [▶ 28:37](https://youtu.be/i2Kc_3-NW7s?t=1717)

**問題** [▶ 29:57](https://youtu.be/i2Kc_3-NW7s?t=1797)：$C[a,b]$ 中的有界序列會不會有收斂（= 均勻收斂）子序列？這是 Arzelà–Ascoli 要解決的主要問題。

【口頭】[▶ 30:27](https://youtu.be/i2Kc_3-NW7s?t=1827) 這是現代分析非常重要的定理。很多偏微分方程有沒有解，常用它：先在條件好的時候解出一列解，證明它們 uniformly bounded、equicontinuous，就有極限，再證極限滿足方程。

---

## 3. 有界但沒有收斂子序列

[▶ 31:44](https://youtu.be/i2Kc_3-NW7s?t=1904)

**例 1** [▶ 32:53](https://youtu.be/i2Kc_3-NW7s?t=1973)：$f_n$ 在 $[0,1-\frac1n]$ 為 0，然後直線升到 $f_n(1)=1$。$|f_n|\le1$。逐點極限 $f=0$（$0\le x<1$）、$1$（$x=1$），不連續。若有子序列在 $C[0,1]$ 中收斂（均勻收斂），極限必須連續——矛盾。 [▶ 34:00](https://youtu.be/i2Kc_3-NW7s?t=2040)

**例 2：$f_n=\sin nx$** [▶ 35:13](https://youtu.be/i2Kc_3-NW7s?t=2113)：$|f_n|\le1$。在 $[0,2\pi]$ 上，$m\ne n$：
$$
\int_0^{2\pi}(\sin mx-\sin nx)^2\,dx=\int\sin^2mx-2\int\sin mx\sin nx+\int\sin^2nx=\pi+0+\pi=2\pi .
$$
（$\sin^2nx=\frac{1-\cos2nx}2$，交叉項正交。）[▶ 37:19](https://youtu.be/i2Kc_3-NW7s?t=2239) 若有均勻收斂子序列 $\sin n_kx$，則 $k,l$ 大時 $|\sin n_kx-\sin n_lx|<\varepsilon$，積分 $<2\pi\varepsilon^2$，和 $=2\pi$ 矛盾。 [▶ 40:14](https://youtu.be/i2Kc_3-NW7s?t=2414)

所以光 uniformly bounded 不夠。 [▶ 41:46](https://youtu.be/i2Kc_3-NW7s?t=2506)

> ⚠️ 逐字稿缺字：[▶ 38:28](https://youtu.be/i2Kc_3-NW7s?t=2308) 字幕說積分等於 $2\pi$，與上面計算一致；[▶ 40:14](https://youtu.be/i2Kc_3-NW7s?t=2414) 字幕寫「小於 $\varepsilon$ 乘上 $2\pi$」，若 $|\cdot|<\varepsilon$ 則平方的積分 $<2\pi\varepsilon^2$，結論相同。

---

## 4. 一致連續（equicontinuity）

[▶ 43:39](https://youtu.be/i2Kc_3-NW7s?t=2619)

【口頭】什麼叫一致連續？「大家脾氣差不多」。每個 $f_n$ 在 $[a,b]$ 上均勻連續，但給定 $\varepsilon$ 所需的 $\delta$ 因函數而異。像 $\sin nx$，$n$ 很大時振得很猛，需要的 $\delta$ 越來越小——「道不同不相為謀」。若一個 $\delta$ 對所有函數都夠用，表示性情相近，就可以從中挑出均勻收斂子序列。 [▶ 44:10](https://youtu.be/i2Kc_3-NW7s?t=2650)

**定義 13-4** [▶ 45:13](https://youtu.be/i2Kc_3-NW7s?t=2713)：$\mathcal F\subset C[a,b]$ 在 $[a,b]$ 上**一致連續**（equicontinuous），若 $\forall\varepsilon>0$，$\exists\delta$，
$$
|f(x)-f(y)|<\varepsilon\qquad\forall f\in\mathcal F,\ |x-y|<\delta .
$$

【口頭】[▶ 47:27](https://youtu.be/i2Kc_3-NW7s?t=2847) 要強調：**uniform** 通常是對空間的點講（一個 $\delta$ 對所有點夠用）；**equi** 是對一群函數講（一個 $\delta$ 對所有函數夠用）。文字上差別不大，數學上要記住。

【講義補充】例：$|f'|\le M$ 的函數族（取 $\delta=\varepsilon/M$）；$\int_a^bf'^2\le M$ 的函數族（Cauchy–Schwarz：$|f(x)-f(y)|\le M^{1/2}|x-y|^{1/2}$）；有共同 Hölder bound 的函數族，都是一致連續。

---

## 5. Arzelà–Ascoli 定理

[▶ 49:12](https://youtu.be/i2Kc_3-NW7s?t=2952)

**定理 13-10**：$\{f_n\}\subset C[a,b]$ 滿足

1. **uniformly bounded**：$|f_n(x)|\le M$ $\forall x,n$；
2. **equicontinuous** on $[a,b]$，

則存在子序列 $f_{n_k}$ 在 $[a,b]$ 上均勻收斂。 [▶ 50:24](https://youtu.be/i2Kc_3-NW7s?t=3024)

【口頭】[▶ 51:31](https://youtu.be/i2Kc_3-NW7s?t=3091) 介紹兩個方法，想法不同，都很漂亮：一個受空間限制，一個可以推廣到一般空間。

【講義補充】講義說條件 (i) 嚴格講應稱 equi-bounded（一致有界），並用「牛羚渡河、群雁南飛，行動一致」比喻。

---

## 6. 證一：迎龍法（羅漢降龍）

[▶ 52:02](https://youtu.be/i2Kc_3-NW7s?t=3122)

【口頭】老師把這個方法叫「迎龍法」——把龍迎出來。（講義稱「羅漢降龍」。）

**想法** [▶ 53:13](https://youtu.be/i2Kc_3-NW7s?t=3193)：

1. 一致有界：所有 $f_n$ 都在方塊 $Q=[a,b]\times[-M,M]$ 裡。 [▶ 54:24](https://youtu.be/i2Kc_3-NW7s?t=3264)
2. 一致連續：給 $\varepsilon_1$，有 $\delta_1$ 使 $|f_n(x)-f_n(y)|<\varepsilon_1$（$|x-y|<\delta_1$，所有 $n$）。 [▶ 55:26](https://youtu.be/i2Kc_3-NW7s?t=3326)
3. 把 $[a,b]$ 分成寬度 $<\delta_1$ 的鉛直**長條**，把 $[-M,M]$ 分成高度 $=\varepsilon_1$ 的「樓層」。 [▶ 56:41](https://youtu.be/i2Kc_3-NW7s?t=3401)
4. 在第一個長條裡，任兩點距離 $<\delta_1$ ⇒ 函數值差 $<\varepsilon_1$ ⇒ 每個函數在長條裡**頂多住上下兩層樓**，不能從一樓跳到三樓。 [▶ 58:53](https://youtu.be/i2Kc_3-NW7s?t=3533)
5. 相鄰兩層的組合只有有限個，函數有無窮多個 ⇒ 某個「兩層樓」住了無窮多個函數。 [▶ 1:00:25](https://youtu.be/i2Kc_3-NW7s?t=3625)
6. 這無窮多個函數進入第二個長條，頂多再上一層或下一層 ⇒ 只有三個可能的「兩層樓」，其中一個又住了無窮多個。 [▶ 1:02:35](https://youtu.be/i2Kc_3-NW7s?t=3755)
7. 依此類推走完有限個長條，得到一條寬度約 $\varepsilon_1$ 級的**斜線域** $A_1$，裡面住無窮多個 $f_n$。 [▶ 1:04:40](https://youtu.be/i2Kc_3-NW7s?t=3880)
8. 對 $\varepsilon_2<\varepsilon_1$（$\varepsilon_k\to0$）在 $A_1$ 的函數裡重複，得 $A_2\subset A_1$……
9. 對角線：從每一層各挑一個，$g_k\in A_k$，則 $g_k$ 均勻收斂——長條越來越細，「龍」就被迎出來了。 [▶ 1:18:53](https://youtu.be/i2Kc_3-NW7s?t=4733)

> ⚠️ 逐字稿缺字：[▶ 59:24](https://youtu.be/i2Kc_3-NW7s?t=3564)–[▶ 1:01:58](https://youtu.be/i2Kc_3-NW7s?t=3718) 老師討論樓層高度要取「等於 $\varepsilon$」還是除以 2 比較好說，最後沒有定論；講義取高度 $\varepsilon=\frac M{2^n}$ 的等分。

【口頭】[▶ 1:05:11](https://youtu.be/i2Kc_3-NW7s?t=3911) 數學理解是一回事，把它寫清楚是另一回事，也要訓練——就是寫數學文章。

【口頭】[▶ 1:07:01](https://youtu.be/i2Kc_3-NW7s?t=4021) 講到「兩層樓」，老師說朋友勸他千萬別買樓中樓：家裡人口不多，一人在樓上打電腦、一人在廚房，叫吃飯都找不到人，親情的流動會受阻；所以要買一舉手就看得到彼此的房子。

---

## 7. 證二：有理點 + 對角線（天女散花）

[▶ 1:20:26](https://youtu.be/i2Kc_3-NW7s?t=4826)

**想法** [▶ 1:21:15](https://youtu.be/i2Kc_3-NW7s?t=4875)：

1. $[a,b]$ 中有理點可數：$r_1,r_2,r_3,\dots$
2. $\{f_n(r_1)\}$ 有界，由 B-W 有收斂子序列 $f_{n,1}$，$f_{n,1}(r_1)\to F(r_1)$。 [▶ 1:21:54](https://youtu.be/i2Kc_3-NW7s?t=4914)
3. 把它套到 $r_2$：$\{f_{n,1}(r_2)\}$ 有界，取子序列 $f_{n,2}\subset f_{n,1}$，$f_{n,2}(r_2)\to F(r_2)$。依此類推，$f_{n,k+1}\subset f_{n,k}$。 [▶ 1:25:53](https://youtu.be/i2Kc_3-NW7s?t=5153)
4. **對角線** $g_k=f_{k,k}$：在每個有理點 $r_j$ 上都收斂。 [▶ 1:28:51](https://youtu.be/i2Kc_3-NW7s?t=5331)

【口頭】[▶ 1:23:00](https://youtu.be/i2Kc_3-NW7s?t=4980) 這像 $\mathbb R^n$ 中 B-W 定理的論述，只是那裡做有限次，這裡做到無窮，再取對角線。有理點上的極限函數未必能延拓成連續函數；但這些函數「脾氣溫和」（一致連續），就可以。

> ⚠️ 逐字稿缺字：[▶ 1:28:19](https://youtu.be/i2Kc_3-NW7s?t=5299)–[▶ 1:31:16](https://youtu.be/i2Kc_3-NW7s?t=5476) 老師說這裡的下標「寫得不是很好」，改成 $N_1\supset N_2\supset\cdots$ 的指標集寫法。[▶ 1:35:55](https://youtu.be/i2Kc_3-NW7s?t=5755)–[▶ 1:37:41](https://youtu.be/i2Kc_3-NW7s?t=5861) 又更正：「$g_k$ 均勻收斂」是要證明的結論，不是 Lemma 的條件。

**證 $g_k$ 均勻收斂（Cauchy 準則）** [▶ 1:38:11](https://youtu.be/i2Kc_3-NW7s?t=5891)：

1. 一致連續：給 $\varepsilon$，有 $\delta$，$|x-y|<\delta$ ⇒ $|g_k(x)-g_k(y)|<\frac\varepsilon3$ $\forall k$。
2. $\{(r_j-\delta,r_j+\delta)\}_j$ 蓋住 $[a,b]$（有理點稠密）；compact ⇒ 有限個 $r_{j_1},\dots,r_{j_N}$ 就蓋住。 [▶ 1:39:19](https://youtu.be/i2Kc_3-NW7s?t=5959)
3. 任一 $x$ 落在某個 $(r_{j_l}-\delta,r_{j_l}+\delta)$： [▶ 1:42:46](https://youtu.be/i2Kc_3-NW7s?t=6166)
$$
|g_k(x)-g_m(x)|\le\underbrace{|g_k(x)-g_k(r_{j_l})|}_{<\varepsilon/3}+\underbrace{|g_k(r_{j_l})-g_m(r_{j_l})|}_{(2)}+\underbrace{|g_m(r_{j_l})-g_m(x)|}_{<\varepsilon/3}.
$$
4. (2)：每個 $r_{j_l}$ 上 $g_k$ 收斂，各有一個 $N_l$；只有**有限個**點，取最大的 $N$ ⇒ $k,m>N$ 時 (2) $<\frac\varepsilon3$ 對所有 $l$。 [▶ 1:45:32](https://youtu.be/i2Kc_3-NW7s?t=6332) 這就是為什麼要用 open cover 取有限個。 [▶ 1:46:40](https://youtu.be/i2Kc_3-NW7s?t=6400)
5. 所以 $|g_k(x)-g_m(x)|<\varepsilon$ $\forall x$，$k,m>N$ ⇒ 均勻收斂。 [▶ 1:49:32](https://youtu.be/i2Kc_3-NW7s?t=6572)

【口頭】[▶ 1:50:42](https://youtu.be/i2Kc_3-NW7s?t=6642) 先在有理點上處理，要推到整個空間，就要善用 compact 和 equicontinuity 兩個條件合起來。

【講義補充】講義稱此法為「天女散花」，並指出把它的要素抽離出來，Arzelà–Ascoli 可推廣到一般空間（定理 13-11，留作習題）。

---

## 8. 一頁速查表

- **Weierstrass 修正**：先在寬度 $<1$ 的區間做（積分上下限變常數），再用線性映射 $L(x)=2(b-a)x+a$ 搬到 $[a,b]$。
- **$C[a,b]$**：sup norm 下是 Banach space（Cauchy ⇔ 均勻 Cauchy ⇒ 極限連續）。
- **反例**：$f_n$ 斜坡（極限不連續）；$\sin nx$（$\int_0^{2\pi}(\sin mx-\sin nx)^2=2\pi$）。
- **equicontinuous**：一個 $\delta$ 對所有 $f\in\mathcal F$ 都夠用（equi 對函數，uniform 對點）。
- **Arzelà–Ascoli**：uniformly bounded + equicontinuous ⇒ 有均勻收斂子序列。
- **證一**：長條寬 $<\delta$ ⇒ 每個函數在長條中頂多住兩層樓；鴿籠原理逐條挑出無窮多個，$\varepsilon_k\to0$ 再取對角線。
- **證二**：有理點 + B-W + 對角線 ⇒ 在有理點收斂；equicontinuity + compact（有限個點取最大 $N$）⇒ $\varepsilon/3$ 得均勻 Cauchy。

---

## 9. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 積分號下微分、交換積分順序（第十四章） | 第 58 集起 |
| Arzelà–Ascoli 在 ODE／PDE 存在性的應用 | 課程未再展開 |

---

## 附：本集一句話總結

> **$C[a,b]$ 是完備的 Banach space，但有界序列未必有收斂子序列（$\sin nx$）；Arzelà–Ascoli 說再加上「一致連續」（一群函數共用一個 $\delta$）就有均勻收斂子序列——可以用「長條與樓層」的鴿籠論證把龍迎出來，也可以在有理點上取對角線、再靠 compact 推到全區間。**

---

## ⚠️ 待確認清單

1. 上課日期：逐字稿和講義都沒寫。

---

*筆記依據陳金次教授「高等微積分」單元 57 錄影逐字稿（whisper large-v3-turbo，1:51:25）與講義 `54_講義_函數列(1).pdf` 整理。*
