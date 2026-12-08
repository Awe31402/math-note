---
course: 高等微積分（臺大數學系，101 學年度）
episode: 11
lecture: 單元 11
date: 待補
video: https://youtu.be/3HsyF3m4244
notes: 講義 `10_講義_極限的 ε－δ 語言(1).pdf`（第四章）定義 4.2、例 4 p. 4；§4.3「極限的幾個基本定理」定理 4.1–4.2、引理 4.1 pp. 7–8；`9_講義` 習題三第 3 題
---

# 第 11 集 · 單元 11：極限的幾個基本性質 [▶ 影片](https://youtu.be/3HsyF3m4244)

← 上一集：[10](10-epsilon-delta-language.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[12](12-continuity-heine-borel.md) →

> **課程**：高等微積分（Advanced Calculus），臺大數學系，NTU OCW 101 學年度 — 第 11 集
> **講者**：陳金次教授
> **來源**：YouTube 錄影逐字稿（1:35:19，whisper large-v3-turbo）＋ 講義 `10_講義_極限的 ε－δ 語言(1).pdf` pp. 4、7–8
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【課堂討論】` 講者問、學生答
> - `【講義補充】` 講義有、課堂沒講
> - `⚠️ 逐字稿缺字` 字幕聽錯；寫出原字幕和修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：「ε」聽成「一種／一雙／一手／IPSON／Ipsom」，「δ」聽成「data」，「夾擠定理」聽成「夾皮圓／家具園」，「引理（lemma）」聽成「例碼」，「收斂」聽成「受念／收免」，「有理點」聽成「游離點／游鋁點」，「羅必達」聽成「羅必達」，「Riemann sum」聽成「Riemenzan／Lumen sum」，「遞增」聽成「地增」，「bounded」聽成「Bunded」。以下一律用正確的字。

> **本集與講義順序**：講義 §4.2 Cauchy 準則（pp. 5–7）本集沒有講，直接從 §4.1 的 ε–N 語言跳到 §4.3 極限的基本定理在 [第 13 集](13-uniform-continuity-cauchy-criterion.md#5-cauchy-準則) 補講。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 習題討論：$\ell^2$ 中互不相交的球](#1-習題討論ell2-中互不相交的球)
- [2. 定義 4.2：$x\to\infty$ 和數列的 ε–N 語言](#2-定義-42xto-infty-和數列的-εn-語言)
- [3. 定理 4.1：夾擠定理](#3-定理-41夾擠定理)
- [4. 例：$\sqrt[n]n\to1$、$\left(1+\frac1{n^2}\right)^n\to1$、$x\sin\frac1x\to0$](#4-例sqrtnnto1left1frac1n2rightnto1xsinfrac1xto0)
- [5. 定理 4.2(a)：和的極限](#5-定理-42a和的極限)
- [6. 無窮多項不能這樣拆](#6-無窮多項不能這樣拆)
- [7. 引理 4.1 與定理 4.2(b)：積的極限](#7-引理-41-與定理-42b積的極限)
- [8. 一頁速查表](#8-一頁速查表)
- [9. 與後續集數的連結](#9-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 講義 |
|---|---|---|
| 習題三：$\ell^2$ 中互不相交的球 | [▶ 07:40](https://youtu.be/3HsyF3m4244?t=460) | 習題三 3(b) |
| $\lim_{x\to\infty}\frac x{\sqrt{x^2-x-1}}=1$ | [▶ 19:01](https://youtu.be/3HsyF3m4244?t=1141) | 定義 4.2、例 4 p. 4 |
| 夾擠定理 | [▶ 32:52](https://youtu.be/3HsyF3m4244?t=1972) | 定理 4.1 p. 7 |
| $\sqrt[n]n$、$(1+\frac1{n^2})^n$、$x\sin\frac1x$ | [▶ 43:58](https://youtu.be/3HsyF3m4244?t=2638) | p. 8 |
| 和的極限 | [▶ 1:01:53](https://youtu.be/3HsyF3m4244?t=3713) | 定理 4.2(a) |
| $\lim\sum_{k=1}^n\frac1{n+k}$ | [▶ 1:07:26](https://youtu.be/3HsyF3m4244?t=4046) | — |
| 引理 4.1、積的極限 | [▶ 1:19:04](https://youtu.be/3HsyF3m4244?t=4744) | 引理 4.1、定理 4.2(b) |

---

## 1. 習題討論：$\ell^2$ 中互不相交的球

[▶ 00:00](https://youtu.be/3HsyF3m4244?t=0)–[▶ 18:18](https://youtu.be/3HsyF3m4244?t=1098)

> ⚠️ 逐字稿缺字：開頭約 7 分鐘幾乎全是雜訊，之後也斷斷續續。從片段（「$\ell^2$」「球心在 $x$、半徑 $r$」「$B_{r/3}(x)$」「座標都是有理數」「$\mathbb Q\times\mathbb Q\times\cdots$ 跟實數一樣多」「把尾巴砍掉」「對應是 1-1」）判斷是在講**習題三第 3(b) 題：在 $\ell^2$ 中，互不相交的球集是否可數？**以下依片段重建。

**想法**：平面上互不相交的圓盤，每個裡面挑一個有理點，就 1-1 對應到可數集（習題三 3(a)）。在 $\ell^2$ 中也想挑「有理點」，但問題是：

- 【口頭】[▶ 07:40](https://youtu.be/3HsyF3m4244?t=460) 每個座標都取有理數的點，全部是 $\mathbb Q\times\mathbb Q\times\cdots$，跟實數一樣多（第 6 集 Thm 3.6），不是可數的，沒辦法控制。

**酒瓶的比喻** [▶ 08:11](https://youtu.be/3HsyF3m4244?t=491)：有一瓶醇酒，瓶子很高很高（無窮高），喝不到。怎麼辦？把瓶子鋸掉一截，犧牲一點點，少喝一點，但保證喝得到。

**做法**（重建）：

1. 設 $B_r(\mathbf x)$ 是其中一個球（球心 $\mathbf x$、半徑 $r$）。**不要**在 $B_r(\mathbf x)$ 裡隨便找點，而是在 $B_{r/3}(\mathbf x)$ 裡找一點 $\mathbf y=(y_1,y_2,\dots)\in\ell^2$，座標 $y_n$ 都是有理數。 [▶ 10:59](https://youtu.be/3HsyF3m4244?t=659)
2. **砍尾巴**：$\sum y_n^2$ 收斂，所以存在 $N$ 使 $\sum_{n>N}y_n^2<\left(\frac r3\right)^2$。令 $\mathbf y'=(y_1,\dots,y_N,0,0,\dots)$。則 $\|\mathbf y-\mathbf y'\|<\frac r3$，所以 $\mathbf y'\in B_r(\mathbf x)$。 [▶ 13:24](https://youtu.be/3HsyF3m4244?t=804)
3. 令 $S=\{\mathbf y\in\ell^2:\ y_n\in\mathbb Q,\ \text{只有有限個 }y_n\ne0\}$。$S=\bigcup_N\mathbb Q^N$（可數個可數集的聯集），**$S$ 可數**。
4. 每個球都可以在 $S$ 中找一點對應；球互不相交，所以這個對應是 1-1。故互不相交的球集可數。 [▶ 16:51](https://youtu.be/3HsyF3m4244?t=1011)

> 以下**不是逐字稿內容**：第 1 步「在 $B_{r/3}(\mathbf x)$ 找有理座標的 $\mathbf y$」也可直接合併到第 2 步：先砍 $\mathbf x$ 的尾巴得到 $\mathbf x'$（$\|\mathbf x-\mathbf x'\|<\frac r3$），再把 $\mathbf x'$ 的前 $N$ 個座標各換成夠近的有理數（總誤差 $<\frac r3$）。

---

## 2. 定義 4.2：$x\to\infty$ 和數列的 ε–N 語言

[▶ 19:01](https://youtu.be/3HsyF3m4244?t=1141)

**定義 4.2**：

- (a) $\lim_{x\to\infty}f(x)=l$ 若且唯若 $\forall\varepsilon>0$，$\exists N\in\mathbb N$ 使 $|f(x)-l|<\varepsilon$ 當 $x>N$。
- (b) $\lim_{n\to\infty}a_n=l$ 若且唯若 $\forall\varepsilon>0$，$\exists N\in\mathbb N$ 使 $|a_n-l|<\varepsilon$ 當 $n>N$。

【口頭】[▶ 22:15](https://youtu.be/3HsyF3m4244?t=1335) 對 $x$ 來講 $N$ 不一定要是自然數，實數就 OK 了，沒有關係。

**例 4**：利用 ε–N 語言證明 $\lim_{x\to\infty}\frac{x}{\sqrt{x^2-x-1}}=1$。 [▶ 21:45](https://youtu.be/3HsyF3m4244?t=1305)

1. 給定 $\varepsilon>0$，欲求 $N$ 使 $\left|\frac x{\sqrt{x^2-x-1}}-1\right|<\varepsilon$ 當 $x>N$。
2. 分子有理化：[▶ 22:46](https://youtu.be/3HsyF3m4244?t=1366)
$$
\left|\frac{x}{\sqrt{x^2-x-1}}-1\right|=\left|\frac{x-\sqrt{x^2-x-1}}{\sqrt{x^2-x-1}}\right|=\left|\frac{x+1}{\sqrt{x^2-x-1}\left(x+\sqrt{x^2-x-1}\right)}\right|
$$
   - **分子**：$|x+1|<2x$ 當 $x>1$。 (6) [▶ 24:40](https://youtu.be/3HsyF3m4244?t=1480)
   - **分母**要變小：$x^2-x-1=\frac12x^2+\left(\frac12x^2-x-1\right)>\frac12x^2$ 當 $x>3$。 (7) [▶ 25:13](https://youtu.be/3HsyF3m4244?t=1513)
   - 所以 $\sqrt{x^2-x-1}\left(x+\sqrt{x^2-x-1}\right)>\frac x{\sqrt2}\left(x+\frac x{\sqrt2}\right)>\frac{x^2}{\sqrt2}$。
   - 【口頭】[▶ 27:29](https://youtu.be/3HsyF3m4244?t=1649) 分子是一次，分母只要弄出一個二次的，就可以統治它。
   - 故
$$
\left|\frac{x}{\sqrt{x^2-x-1}}-1\right|<\frac{2\sqrt2}{x}<\frac3x<\varepsilon\qquad\text{當 }x>\frac3\varepsilon . \tag{8}
$$
   （$2\sqrt2\approx2.8<3$。） [▶ 29:33](https://youtu.be/3HsyF3m4244?t=1773)
3. 取 $N>\max\{1,3,\frac3\varepsilon\}$，則當 $x>N$ ⇒ (6)(7) 估計成立，(8) 成立。 $\square$ [▶ 30:39](https://youtu.be/3HsyF3m4244?t=1839)

【口頭】[▶ 31:41](https://youtu.be/3HsyF3m4244?t=1901) 要 $N$ 是自然數，就把 $\frac3\varepsilon$ 取整數部分再加 1；對 $x$ 來說其實不一定要自然數。

【講義補充】例 5：$\lim_{n\to\infty}\frac{a^n}{n!}=0$（$a>0$）。當 $n>a$，$\frac{a^n}{n!}=\frac{a\cdots a}{1\cdots[a]}\cdot\frac{a\cdots a}{([a]+1)\cdots n}\le K\cdot\frac an$，$K=\frac{a^{[a]}}{[a]!}$；給定 $\varepsilon>0$，取 $N=[K\cdot\frac a\varepsilon]+1$ 即可。

---

## 3. 定理 4.1：夾擠定理

[▶ 32:52](https://youtu.be/3HsyF3m4244?t=1972)

**定理 4.1（夾擠定理）**：

- (a) $f,g,h$ 定義在 $(a-\rho,a+\rho)$ 上，$\rho>0$，滿足 $g(x)\le f(x)\le h(x)$，$\forall x\in(a-\rho,a+\rho)$。若 $\lim_{x\to a}g(x)=\lim_{x\to a}h(x)=l$，則 $\lim_{x\to a}f(x)=l$。
- (b) $g(x)\le f(x)\le h(x)$ 當 $x>a$。若 $\lim_{x\to\infty}g(x)=\lim_{x\to\infty}h(x)=l$，則 $\lim_{x\to\infty}f(x)=l$。
- (c) $b_n\le a_n\le c_n$ 當 $n>K$。若 $\lim b_n=\lim c_n=l$，則 $\lim a_n=l$。

【口頭】[▶ 37:12](https://youtu.be/3HsyF3m4244?t=2232) 夾擠定理很自然、很直接；以前大家原本就這樣用，只是沒有把它講清楚。

**證明 (a)** [▶ 37:43](https://youtu.be/3HsyF3m4244?t=2263)：給定 $\varepsilon>0$。

1. 由 $\lim_{x\to a}g(x)=l$，存在 $\delta_1<\rho$ 使 $|g(x)-l|<\varepsilon$（即 $l-\varepsilon<g(x)<l+\varepsilon$）當 $0<|x-a|<\delta_1$。
2. 由 $\lim_{x\to a}h(x)=l$，存在 $\delta_2<\rho$ 使 $l-\varepsilon<h(x)<l+\varepsilon$ 當 $0<|x-a|<\delta_2$。 [▶ 39:22](https://youtu.be/3HsyF3m4244?t=2362)
3. 取 $\delta=\min\{\delta_1,\delta_2\}$。當 $0<|x-a|<\delta$： [▶ 40:36](https://youtu.be/3HsyF3m4244?t=2436)
$$
l-\varepsilon<g(x)\le f(x)\le h(x)<l+\varepsilon,
$$
即 $|f(x)-l|<\varepsilon$。 $\square$

【口頭】[▶ 42:42](https://youtu.be/3HsyF3m4244?t=2562) 只用到兩個不等式：$g$ 的下半 $g(x)>l-\varepsilon$ 和 $h$ 的上半 $h(x)<l+\varepsilon$，拼起來。(b)(c) 同理，不證。

---

## 4. 例：$\sqrt[n]n\to1$、$\left(1+\frac1{n^2}\right)^n\to1$、$x\sin\frac1x\to0$

### 4.1 $\lim_{n\to\infty}\sqrt[n]n=1$

[▶ 43:58](https://youtu.be/3HsyF3m4244?t=2638)

【課堂討論】學生說「取 log 用羅必達」。老師：答案對，但不夠，不合乎高等微積分的要求。 [▶ 44:59](https://youtu.be/3HsyF3m4244?t=2699)

【口頭】高等微積分難在哪？你們習慣憑感覺做數學，高微一下子要你按部就班、守規矩、嚴謹，很多同學不習慣。「這樣做總是不踏實，規規矩矩要用不等式去把它逼出來。」

**證明** [▶ 46:14](https://youtu.be/3HsyF3m4244?t=2774)：

1. $\sqrt[n]n\ge1$，$\forall n$。令 $\sqrt[n]n=1+\epsilon_n$，$\epsilon_n\ge0$，欲證 $\lim\epsilon_n=0$。
2. 二項式展開：[▶ 47:18](https://youtu.be/3HsyF3m4244?t=2838)
$$
n=(1+\epsilon_n)^n=1+n\epsilon_n+\frac{n(n-1)}{2!}\epsilon_n^2+\cdots>\frac{n(n-1)}{2!}\epsilon_n^2 .
$$
   【口頭】只看這一項就好：左邊 $n$ 是一次，右邊有 $n$ 的二次，所以 $\epsilon_n^2$ 必須很小。 [▶ 48:21](https://youtu.be/3HsyF3m4244?t=2901)
3. 於是 $0\le\epsilon_n^2<\frac2{n-1}$。$\lim\frac2{n-1}=0$，根據夾擠定理 $\lim\epsilon_n^2=0$ ⇒ $\lim\epsilon_n=0$。 $\square$

> 以下**不是逐字稿內容**：「$\epsilon_n^2\to0\Rightarrow\epsilon_n\to0$」：給定 $\varepsilon>0$，對 $\varepsilon^2$ 存在 $N$ 使 $\epsilon_n^2<\varepsilon^2$ 當 $n>N$，即 $\epsilon_n<\varepsilon$（講義寫「請同學自行證明」）。

### 4.2 $\lim_{n\to\infty}\left(1+\frac1{n^2}\right)^n=1$

[▶ 49:32](https://youtu.be/3HsyF3m4244?t=2972)

【課堂討論】同學猜答案是 1。老師說以前在微積分考過這題，有「天才」同學這樣做：
$$
\left(1+\frac1{n^2}\right)^n=\left[\left(1+\frac1{n^2}\right)^{n^2}\right]^{1/n}\to e^{1/n}\to e^0=1 .
$$
**先讓裡面的 $n$ 跑到無窮大**得到 $e$，再讓外面的 $n$ 跑——「在這裡先把外面的 $n$ 煞車」。答案對，但**邏輯上有很大的問題**：兩個 $n$ 是同一個，不能一個先跑一個煞車。 [▶ 51:43](https://youtu.be/3HsyF3m4244?t=3103)

**證明一（ε 語言）** [▶ 53:20](https://youtu.be/3HsyF3m4244?t=3200)：

1. $\left(1+\frac1{n^2}\right)^n\ge1$。
2. 給定 $\varepsilon>0$，$n$ 夠大時 $\frac1n<\varepsilon$，所以
$$
\left(1+\frac1{n^2}\right)^n<\left(1+\frac\varepsilon n\right)^n\le e^\varepsilon .
$$
3. $\varepsilon$ 任意，$\lim_{\varepsilon\to0}e^\varepsilon=1$，得證。

（【口頭】[▶ 54:51](https://youtu.be/3HsyF3m4244?t=3291) 這裡用到 exponential 的連續性，先拿來用。）

**證明二（遞增性）** [▶ 56:34](https://youtu.be/3HsyF3m4244?t=3394)：已證 $\left(1+\frac1k\right)^k\nearrow e$（嚴格遞增，第 3 集），所以
$$
1\le\left(1+\frac1{n^2}\right)^n=\left[\left(1+\frac1{n^2}\right)^{n^2}\right]^{1/n}\le e^{1/n}.
$$
$\lim_{n\to\infty}e^{1/n}=1$，根據夾擠定理得證。 $\square$

【口頭】[▶ 57:54](https://youtu.be/3HsyF3m4244?t=3474) 那位同學在這邊煞車，是沒有看到遞增性。看到遞增性，裡面那個東西已經「先跑了」——反正它 $\le e$，不必煞車。「很多極限的問題要善用不等式。」

### 4.3 $\lim_{x\to0}x\sin\frac1x=0$

[▶ 58:58](https://youtu.be/3HsyF3m4244?t=3538)

$0\le\left|x\sin\frac1x\right|\le|x|$，$\forall x\ne0$；$\lim_{x\to0}|x|=0$，根據夾擠定理 $\lim_{x\to0}\left|x\sin\frac1x\right|=0$，故 $\lim_{x\to0}x\sin\frac1x=0$。

【講義補充】例 4：(a) $\lim\frac{n^n}{n!}=\infty$（$\frac{n^n}{n!}=\frac{n\cdot n\cdots n}{1\cdot2\cdots n}>n$）；(b) $\lim\frac{n^n}{(n!)^2}=0$（用 $(n!)^2=n^2\prod_{k=2}^{n-1}k(n-k+1)>n^2(2(n-1))^{n-2}$）。

---

## 5. 定理 4.2(a)：和的極限

[▶ 1:01:53](https://youtu.be/3HsyF3m4244?t=3713)

**定理 4.2**：設 $\lim_{x\to a}f(x)=l_1$，$\lim_{x\to a}g(x)=l_2$，則

- (a) $\lim_{x\to a}[f(x)+g(x)]=l_1+l_2$
- (b) $\lim_{x\to a}[f(x)g(x)]=l_1l_2$
- (c) $\lim_{x\to a}[f(x)/g(x)]=l_1/l_2$，$l_2\ne0$

【口頭】微積分裡就這樣 pass 過去；這是很繁瑣的東西，但我們還是要按部就班，用 ε–δ 語言講一遍。

**證明 (a)** [▶ 1:02:24](https://youtu.be/3HsyF3m4244?t=3744)：

$$
|(f(x)+g(x))-(l_1+l_2)|\le|f(x)-l_1|+|g(x)-l_2| . \tag{$\ast$}
$$

給定 $\varepsilon>0$：

1. 由 $\lim f=l_1$，對 $\frac\varepsilon2$ 存在 $\delta_1$ 使 $|f(x)-l_1|<\frac\varepsilon2$ 當 $0<|x-a|<\delta_1$。 (1) [▶ 1:04:06](https://youtu.be/3HsyF3m4244?t=3846)
2. 由 $\lim g=l_2$，存在 $\delta_2$ 使 $|g(x)-l_2|<\frac\varepsilon2$ 當 $0<|x-a|<\delta_2$。 (2)
3. 取 $\delta=\min\{\delta_1,\delta_2\}$，則 $0<|x-a|<\delta$ ⇒ (1)(2) 成立 ⇒ $(\ast)<\frac\varepsilon2+\frac\varepsilon2=\varepsilon$。 $\square$ [▶ 1:05:52](https://youtu.be/3HsyF3m4244?t=3952)

---

## 6. 無窮多項不能這樣拆

[▶ 1:07:26](https://youtu.be/3HsyF3m4244?t=4046)

**有窮項可以**：若 $\lim_{x\to a}f_k(x)=l_k$，$k=1,\dots,n$，則 $\lim_{x\to a}\sum_{k=1}^nf_k(x)=\sum_{k=1}^nl_k$（歸納法）。**無窮項不行。** [▶ 1:08:33](https://youtu.be/3HsyF3m4244?t=4113)

**例** [▶ 1:10:43](https://youtu.be/3HsyF3m4244?t=4243)：
$$
\lim_{n\to\infty}\left(\frac1{n+1}+\frac1{n+2}+\cdots+\frac1{n+n}\right)=?
$$

【口頭】[▶ 1:11:18](https://youtu.be/3HsyF3m4244?t=4278) 老師教微積分時每年都碰到不少「可愛的高中畢業生」這樣做：$\lim\frac1{n+k}=0$，所以把 limit pass 進去，$=0+0+\cdots+0=0$。這也是在「煞車」：項數隨 $n$ 在變，無窮多個很小的數加起來未必很小。 [▶ 1:12:56](https://youtu.be/3HsyF3m4244?t=4376)

**同樣的「論證」可以證明 $1=0$** [▶ 1:13:26](https://youtu.be/3HsyF3m4244?t=4406)：
$$
1=\underbrace{\frac1n+\frac1n+\cdots+\frac1n}_{n\text{ 項}}\ \xrightarrow{\text{pass limit}}\ 0+0+\cdots=0 .
$$
**項數隨 $n$ 在變的時候，不能 pass limit。** [▶ 1:14:21](https://youtu.be/3HsyF3m4244?t=4461)

**正確做法：化成 Riemann sum** [▶ 1:14:53](https://youtu.be/3HsyF3m4244?t=4493)：
$$
\sum_{k=1}^n\frac1{n+k}=\sum_{k=1}^n\frac1{1+\frac kn}\cdot\frac1n .
$$
把 $[0,1]$ $n$ 等分，這是 $f(x)=\frac1{1+x}$ 的 Riemann sum（斜線區域的面積），所以
$$
\lim_{n\to\infty}\sum_{k=1}^n\frac1{n+k}=\int_0^1\frac{dx}{1+x}=\ln2 .
$$
[▶ 1:18:04](https://youtu.be/3HsyF3m4244?t=4684)

---

## 7. 引理 4.1 與定理 4.2(b)：積的極限

### 7.1 引理 4.1

[▶ 1:19:04](https://youtu.be/3HsyF3m4244?t=4744)

**引理 4.1**：$\lim_{x\to a}f(x)=l$ ⇒ 存在 $a$ 的某鄰域 $(a-\delta,a+\delta)$ 使 $f$ 在上面（$x\ne a$）有界：存在 $\delta>0$、$M$ 使 $|f(x)|\le M$。

**證明** [▶ 1:21:26](https://youtu.be/3HsyF3m4244?t=4886)：對 $\varepsilon=1$，存在 $\delta$ 使 $|f(x)-l|<1$ 當 $0<|x-a|<\delta$ ⇒ $|f(x)|<|l|+1$。取 $M=|l|+1$。 $\square$

【講義補充】講義取 $M=\max\{|f(a)|,|l|+1\}$，使 $|f(x)|<M$ 對整個 $(a-\delta,a+\delta)$ 成立（含 $x=a$）。

### 7.2 定理 4.2(b)

[▶ 1:22:37](https://youtu.be/3HsyF3m4244?t=4957)

**加一個減一個** [▶ 1:23:43](https://youtu.be/3HsyF3m4244?t=5023)：
$$
|f(x)g(x)-l_1l_2|\le|f(x)g(x)-l_1g(x)|+|l_1g(x)-l_1l_2|=\underbrace{|g(x)|\,|f(x)-l_1|}_{①}+\underbrace{|l_1|\,|g(x)-l_2|}_{②}. \tag{$\ast$}
$$

【口頭】[▶ 1:25:18](https://youtu.be/3HsyF3m4244?t=5118) $\lim g$ 存在，所以 $g$ 在 $a$ 附近 bounded by $M$，可以用常數代替；只要 $x$ 夠近，$|f(x)-l_1|<\frac\varepsilon{2M}$，乘起來是 $\frac\varepsilon2$。另一邊 $|l_1|$ 是常數，$|g(x)-l_2|<\frac\varepsilon{2|l_1|}$，乘起來也是 $\frac\varepsilon2$。

**證明**：給定 $\varepsilon>0$。

1. 由引理 4.1，存在 $\delta_0$、$M$ 使 $|g(x)|<M$ 當 $0<|x-a|<\delta_0$。 [▶ 1:26:29](https://youtu.be/3HsyF3m4244?t=5189)
2. 由 $\lim f=l_1$，對 $\frac\varepsilon{2M}$ 存在 $\delta_1$ 使 $|f(x)-l_1|<\frac\varepsilon{2M}$ 當 $0<|x-a|<\delta_1$。 [▶ 1:27:36](https://youtu.be/3HsyF3m4244?t=5256)
3. 設 $l_1\ne0$。由 $\lim g=l_2$，存在 $\delta_2$ 使 $|g(x)-l_2|<\frac\varepsilon{2|l_1|}$ 當 $0<|x-a|<\delta_2$。 [▶ 1:29:19](https://youtu.be/3HsyF3m4244?t=5359)
4. 取 $\delta=\min\{\delta_0,\delta_1,\delta_2\}$，則 $0<|x-a|<\delta$ ⇒ [▶ 1:30:27](https://youtu.be/3HsyF3m4244?t=5427)
$$
|f(x)g(x)-l_1l_2|<M\cdot\frac\varepsilon{2M}+|l_1|\cdot\frac\varepsilon{2|l_1|}=\varepsilon .
$$
5. 若 $l_1=0$，② 這一項根本沒有，只估計 ① 就夠了。 $\square$ [▶ 1:31:42](https://youtu.be/3HsyF3m4244?t=5502)

**(c) 預告** [▶ 1:34:01](https://youtu.be/3HsyF3m4244?t=5641)：$\frac fg=f\cdot\frac1g$，所以只要證明 $\lim_{x\to a}\frac1{g(x)}=\frac1{l_2}$，再看成兩個相乘。下節課再講。

---

## 8. 一頁速查表

- **$\ell^2$ 中互不相交的球可數**：每球 $B_r(\mathbf x)$ 中取「有限個非零有理座標」的點（砍尾巴，誤差 $<\frac r3$）；這種點的集合 $\bigcup_N\mathbb Q^N$ 可數。
- **ε–N**：$\lim_{x\to\infty}f=l$：$\forall\varepsilon\ \exists N$，$x>N\Rightarrow|f(x)-l|<\varepsilon$。
- **例 4**：$\left|\frac x{\sqrt{x^2-x-1}}-1\right|<\frac{2\sqrt2}x<\frac3x$（$x>3$），$N>\max\{3,\frac3\varepsilon\}$。
- **夾擠**：$l-\varepsilon<g\le f\le h<l+\varepsilon$，$\delta=\min\{\delta_1,\delta_2\}$。
- **$\sqrt[n]n\to1$**：$n=(1+\epsilon_n)^n>\frac{n(n-1)}2\epsilon_n^2$ ⇒ $\epsilon_n^2<\frac2{n-1}$。
- **$(1+\frac1{n^2})^n\to1$**：$1\le(\cdot)\le e^{1/n}$（遞增性），不能「煞車」。
- **和**：$\frac\varepsilon2+\frac\varepsilon2$，$\delta=\min$。**有窮項才可拆**；$\sum_{k=1}^n\frac1{n+k}\to\ln2$（Riemann sum）。
- **引理 4.1**：有極限 ⇒ 局部有界（$\varepsilon=1$，$M=|l|+1$）。
- **積**：$|fg-l_1l_2|\le|g||f-l_1|+|l_1||g-l_2|$，用 $\frac\varepsilon{2M}$、$\frac\varepsilon{2|l_1|}$。

---

## 9. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 定理 4.2(c) $\lim\frac1\phi=\frac1l$（控制分母離開 0） | 第 12 集 |
| Riemann sum、$\int_0^1\frac{dx}{1+x}$ | 第 14 集 §4.5 積分的存在；第 43 集起 Riemann 積分 |
| 不能「煞車」（兩個極限交換） | 均勻收斂、極限與積分交換（後面章節） |
| $\ell^2$、可數稠密子集 | 第 19 集起 Metric Space |

---

## 附：本集一句話總結

> **ε–δ／ε–N 的證明一律用不等式規規矩矩逼出來：夾擠定理、和與積的極限都是「把誤差分成兩半、$\delta$ 取最小」；不能讓同一個 $n$ 一個先跑一個煞車，項數隨 $n$ 變時也不能把 limit 搬進去。**

---

## ⚠️ 待確認清單

1. [▶ 00:00](https://youtu.be/3HsyF3m4244?t=0)–[▶ 18:18](https://youtu.be/3HsyF3m4244?t=1098) 開頭的習題討論逐字稿大部分是雜訊；判斷為習題三 3(b)，內容依片段重建。
2. 上課日期：逐字稿和講義都沒寫。

---

*筆記依據陳金次教授「高等微積分」單元 11 錄影逐字稿（whisper large-v3-turbo，1:35:19）與講義 `10_講義_極限的 ε－δ 語言(1).pdf` 整理。*
