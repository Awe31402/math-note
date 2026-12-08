---
course: 高等微積分（臺大數學系，101 學年度）
episode: 35
lecture: 單元 35
date: 待補
video: https://youtu.be/We_OESOi4R0
notes: 講義 `33_講義_凸函數與不等式(1).pdf`（第九章）§9.3 定理 9.5 L'Hospital $\frac\infty\infty$ 型、§9.4 再談加權平均（連續的情形）a. Convolution、b. Summability kernel functions（Lemma、定理）、§9.5 微擾與極值問題（開頭）pp. 12–17
---

# 第 35 集 · 單元 35：L'Hospital（$\frac\infty\infty$）；再談加權平均；另類極值—微擾 [▶ 影片](https://youtu.be/We_OESOi4R0)

← 上一集：[34](34-minkowski-jensen-cauchy-mvt.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[36](36-perturbation-and-extremum-problems.md) →

> **課程**：高等微積分（Advanced Calculus），臺大數學系，NTU OCW 101 學年度 — 第 35 集
> **講者**：陳金次教授
> **來源**：YouTube 錄影逐字稿（1:48:03，whisper large-v3-turbo；33:41–35:22 字幕是雜訊）＋ 講義 `33_講義_凸函數與不等式(1).pdf` pp. 12–17
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【課堂討論】` 講者問、學生答
> - `【講義補充】` 講義有、課堂沒講
> - `⚠️ 逐字稿缺字` 字幕聽錯；寫出原字幕和修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：「L'Hospital（羅必達）」聽成「羅必達」照用，「廣義均值定理」聽成「加尖平均值定理／加全」，「$\xi$」聽成「克系／可C／細」，「Lebesgue 積分」聽成「debeck／The Big Geum」，「convolution（摺積）」聽成「compolution／conclusion／Conversion」，「kernel function（核函數）」聽成「kernel方群」，「諸權凋萎定理」聽成「租權雕尾定義」，「加權平均」聽成「價錢平均／價格平均」，「Young 不等式」聽成「央子不等式」，「Hölder」聽成「hodia」，「Minkowski」聽成「民口也是」，「uniformly continuous」聽成「Union Continuum」，「compact set」聽成「Compat Set」，「微擾（perturbation）」聽成「圍繞／圍分」，「損多益少」聽成「順多益少／損多一勺」，「習題」聽成「棋體／吸體」，「$\lambda$」聽成「レーマ」（老師說的是 lemma）。以下一律用正確的字。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 習題勘誤與 Hölder 保證 $fg\in L^1$](#1-習題勘誤與-hölder-保證-fgin-l1)
- [2. L'Hospital $\frac\infty\infty$ 型：為什麼不能化成 $\frac00$](#2-lhospital-fracinftyinfty-型為什麼不能化成-frac00)
- [3. L'Hospital $\frac\infty\infty$ 型的證明](#3-lhospital-fracinftyinfty-型的證明)
- [4. 習題提示：$\frac1x\int_x^1\frac{f(t)}{t^2}dt$](#4-習題提示frac1xint_x1fractt2dt)
- [5. Convolution](#5-convolution)
- [6. 核函數與 $\kappa_n*f\to f$](#6-核函數與-kappa_nfto-f)
- [7. 例：$\kappa_n(x)=(n+1)x^n$](#7-例kappa_nxn1xn)
- [8. 另類極值：微擾](#8-另類極值微擾)
- [9. 一頁速查表](#9-一頁速查表)
- [10. 與後續集數的連結](#10-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 講義 |
|---|---|---|
| 習題勘誤、Hölder | [▶ 00:00](https://youtu.be/We_OESOi4R0?t=0) | — |
| L'Hospital $\frac\infty\infty$ | [▶ 07:58](https://youtu.be/We_OESOi4R0?t=478) | 定理 9.5 |
| 習題提示 | [▶ 35:22](https://youtu.be/We_OESOi4R0?t=2122) | — |
| Convolution | [▶ 42:07](https://youtu.be/We_OESOi4R0?t=2527) | §9.4 a |
| 核函數 | [▶ 51:34](https://youtu.be/We_OESOi4R0?t=3094) | §9.4 b |
| 例 $(n+1)x^n$ | [▶ 1:26:43](https://youtu.be/We_OESOi4R0?t=5203) | — |
| 微擾 | [▶ 1:35:39](https://youtu.be/We_OESOi4R0?t=5739) | §9.5 |

---

## 1. 習題勘誤與 Hölder 保證 $fg\in L^1$

[▶ 00:00](https://youtu.be/We_OESOi4R0?t=0)

【口頭】習題有的沒講明、有的打錯了：

- 第 12 題多打了，$\lambda$ 可以是任意常數。和上次的固定點定理（Fredholm 型）比，那個是 $\int_a^b$，現在是 $\int_a^x$；迭代幾次以後前面會跑出一個常數，$n$ 夠大時自然小於 1。 [▶ 01:19](https://youtu.be/We_OESOi4R0?t=79)
- 有同學問 $\ell^p$：$\ell^p$ 是無窮維空間。 [▶ 02:27](https://youtu.be/We_OESOi4R0?t=147)
- 第 22 題好幾年都沒答好，更正了提示（$x^2$ 被 2 除、$t^2$ 被 2 除、配完全平方，$h'\le xh$ 之類）。 [▶ 03:06](https://youtu.be/We_OESOi4R0?t=186)

> ⚠️ 待確認：[▶ 03:48](https://youtu.be/We_OESOi4R0?t=228)–[▶ 04:51](https://youtu.be/We_OESOi4R0?t=291) 第 22 題的更正內容逐字稿不清楚（「這個叫孔馬子，這是他的 1955」），未能確定題目與出處。

**Hölder 保證 $fg\in L^1$** [▶ 05:36](https://youtu.be/We_OESOi4R0?t=336)：$f\in L^p[a,b]$、$g\in L^q[a,b]$ ⇒ $\int_a^b|fg|\le\|f\|_p\|g\|_q<\infty$，這個不等式本身就保證 $fg\in L^1$。

【口頭】[▶ 06:57](https://youtu.be/We_OESOi4R0?t=417) 這是 Lebesgue 積分的特性：Riemann 積分要 upper sum 和 lower sum 的差夠小；Lebesgue 積分（在值域上切割、區間有限）只要其中一個有界，它的 sup（或 inf）就存在。以後講 Lebesgue 積分再詳談。

---

## 2. L'Hospital $\frac\infty\infty$ 型：為什麼不能化成 $\frac00$

[▶ 07:58](https://youtu.be/We_OESOi4R0?t=478)

**定理 9.5** [▶ 08:35](https://youtu.be/We_OESOi4R0?t=515)：$f,g$ 在 $(a,b)$ 可導，$\lim_{x\to a^+}f(x)=\lim_{x\to a^+}g(x)=\infty$。若 $\lim_{x\to a^+}\frac{f'(x)}{g'(x)}=l$，則 $\lim_{x\to a^+}\frac{f(x)}{g(x)}$ 存在且等於 $l$。

【口頭】[▶ 11:02](https://youtu.be/We_OESOi4R0?t=662) 這個定理初微用得不亦樂乎。有同學說：這跟 $\frac00$ 有什麼差別？

**「大膽」的做法** [▶ 11:38](https://youtu.be/We_OESOi4R0?t=698)：
$$
\lim\frac fg=\lim\frac{1/g}{1/f}\overset{\frac00}=\lim\frac{-g'/g^2}{-f'/f^2}=\lim\frac{g'}{f'}\cdot\left(\frac fg\right)^2=\frac1l\left(\lim\frac fg\right)^2\ \Rightarrow\ \lim\frac fg=l .
$$

**問題出在哪裡** [▶ 14:41](https://youtu.be/We_OESOi4R0?t=881)：

1. $\frac00$ 型要求的是分子分母**導數比**的極限存在；這裡要用的 $\lim\frac{(1/g)'}{(1/f)'}$ 存不存在還不知道。
2. 把極限拆成兩個極限相乘，要兩個都存在才能拆；$\lim\frac fg$ 存不存在正是要證的。 [▶ 15:51](https://youtu.be/We_OESOi4R0?t=951)

【口頭】[▶ 16:24](https://youtu.be/We_OESOi4R0?t=984) 初微這樣算老師都會給分數，但高微要講清楚。

---

## 3. L'Hospital $\frac\infty\infty$ 型的證明

[▶ 16:24](https://youtu.be/We_OESOi4R0?t=984)

1. **導數比靠近 $l$** [▶ 16:58](https://youtu.be/We_OESOi4R0?t=1018)：給定 $\varepsilon$，$\exists\delta$，$\left|\frac{f'(x)}{g'(x)}-l\right|<\frac\varepsilon2$，$x\in(a,a+\delta)$。
2. **任取 $c\in(a,a+\delta)$ 固定**，考慮 $x\in(a,c)$。拆成兩項： [▶ 18:15](https://youtu.be/We_OESOi4R0?t=1095)
$$
\left|\frac{f(x)}{g(x)}-l\right|\le\underbrace{\left|\frac{f(x)}{g(x)}-\frac{f(x)-f(c)}{g(x)-g(c)}\right|}_{①}+\underbrace{\left|\frac{f(x)-f(c)}{g(x)-g(c)}-l\right|}_{②}.
$$
3. **②**：廣義均值定理 $\frac{f(x)-f(c)}{g(x)-g(c)}=\frac{f'(\xi)}{g'(\xi)}$，$\xi\in(x,c)\subset(a,a+\delta)$ ⇒ ② $<\frac\varepsilon2$。 [▶ 21:07](https://youtu.be/We_OESOi4R0?t=1267)
4. **①：把跑到無窮大的東西搬到分母** [▶ 22:30](https://youtu.be/We_OESOi4R0?t=1350)。代數恆等式（Lemma）：
$$
\frac xy-\frac{x-\alpha}{y-\beta}=\frac{x(y-\beta)-y(x-\alpha)}{y(y-\beta)}=\frac{\alpha y-\beta x}{y(y-\beta)}=\frac{(\alpha y-\alpha\beta)-(\beta x-\alpha\beta)}{y(y-\beta)}=\frac\alpha y-\frac\beta y\cdot\frac{x-\alpha}{y-\beta}.
$$
   （加一個 $\alpha\beta$、減一個 $\alpha\beta$，$y-\beta$ 消掉。） [▶ 24:32](https://youtu.be/We_OESOi4R0?t=1472)
5. 取 $x=f(x)$、$y=g(x)$、$\alpha=f(c)$、$\beta=g(c)$： [▶ 26:16](https://youtu.be/We_OESOi4R0?t=1576)
$$
①=\left|\frac{f(c)}{g(x)}-\frac{g(c)}{g(x)}\cdot\frac{f'(\xi)}{g'(\xi)}\right|\le\frac{|f(c)|+|g(c)|\left(|l|+\frac\varepsilon2\right)}{|g(x)|}.
$$
6. 分子是常數，$x\to a^+$ 時 $g(x)\to\infty$ ⇒ ① $\to0$。 [▶ 30:03](https://youtu.be/We_OESOi4R0?t=1803)
7. 「$\lim\frac fg$ 存不存在我不知道，所以規規矩矩用 limsup」： [▶ 31:04](https://youtu.be/We_OESOi4R0?t=1864)
$$
\limsup_{x\to a^+}\left|\frac{f(x)}{g(x)}-l\right|\le0+\frac\varepsilon2 ;
$$
   $\varepsilon$ 任意 ⇒ $=0$ ⇒ $\lim\frac fg=l$。 $\square$

【課堂討論】[▶ 29:00](https://youtu.be/We_OESOi4R0?t=1740) 學生指出老師在 ① 的估計裡把 $\xi$ 寫成 $a$；老師：「對對對，糊塗掉了，是 $\xi$，謝謝。」

【講義補充】講義第 6 步不用 limsup：令 $\lambda=|f(c)|+|g(c)|\cdot|l|+\frac\varepsilon2$，取 $\delta_2$ 使 $|g(x)|>\frac{2\lambda}\varepsilon$，則 ① $\le\frac\varepsilon2$；$\delta=\min\{\delta_1,\delta_2\}$。「至此，明月當空，$A$ 可控制了。」另有定理 9.6（$x\to\infty$ 的情形，令 $t=\frac1x$ 化成定理 9.4、9.5）。

【口頭】[▶ 32:54](https://youtu.be/We_OESOi4R0?t=1974) 羅必達的漏洞補齊了。例子你們在初微算了很多，寒假作業也有，這裡不再舉例。

---

## 4. 習題提示：$\frac1x\int_x^1\frac{f(t)}{t^2}dt$

[▶ 35:22](https://youtu.be/We_OESOi4R0?t=2122)

$$
\int_0^1\frac{dt}{t^p}=\left.\frac{t^{1-p}}{1-p}\right|_0^1=\infty\qquad(p>1),
$$
指數是負的，$t$ 在分母，代 0 就無窮大。 [▶ 36:46](https://youtu.be/We_OESOi4R0?t=2206)

所以 $x\to0^+$ 時 $\int_x^1\frac{f(t)}{t^2}dt\to\infty$——但要加條件 $f(0)>0$（$f$ 連續，$f(t)$ 在 0 附近趨近固定值）。【口頭】[▶ 39:45](https://youtu.be/We_OESOi4R0?t=2385) 如果 $f(x)=x^3$，就把 $t^2$ 吃掉了，所以要加 $f(0)>0$。

然後寫成 $\frac{\int_x^1f(t)/t^2\,dt}{1/x}$，是 $\frac\infty\infty$ 型，就可以用 L'Hospital 做出來。 [▶ 40:17](https://youtu.be/We_OESOi4R0?t=2417)

> 以下**不是逐字稿內容**，是依 L'Hospital 推論的：分子導數 $-\frac{f(x)}{x^2}$，分母導數 $-\frac1{x^2}$，比值 $f(x)\to f(0)$，所以 $\lim_{x\to0^+}x\int_x^1\frac{f(t)}{t^2}dt=f(0)$。

> ⚠️ 待確認：題號和題目原文逐字稿沒唸清楚（[▶ 34:15](https://youtu.be/We_OESOi4R0?t=2055) 只聽到「第十二題」），推測是寒假作業的題目。

---

## 5. Convolution

[▶ 42:07](https://youtu.be/We_OESOi4R0?t=2527)

【口頭】開學談凸函數 → 加權平均不等式 → 特例 Young → Hölder → Minkowski。現在回過頭再談加權平均，連續的情形。

**定義** [▶ 42:49](https://youtu.be/We_OESOi4R0?t=2569)：
$$
(f*g)(x)=\int_{-\infty}^\infty f(t)g(x-t)\,dt,
$$
稱為 convolution（摺積）。

> ⚠️ 逐字稿缺字：講義式 (16) 印成 $\int g(t)g(x-t)dt$，應為 $f(t)g(x-t)$（老師板書如此）。

**交換性** [▶ 44:05](https://youtu.be/We_OESOi4R0?t=2645)：$(g*f)(x)=\int g(t)f(x-t)dt$，令 $u=x-t$，$dt=-du$；$t:-\infty\to\infty$ 時 $u:\infty\to-\infty$，負號把上下限調回來：
$$
(g*f)(x)=\int_{-\infty}^\infty g(x-u)f(u)\,du=(f*g)(x).
$$

**意義** [▶ 46:16](https://youtu.be/We_OESOi4R0?t=2776)：convolution 是一種疊合。把 $g$ **左右對調**、平移到 $x$，得 $g(x-t)$，再和 $f(t)$ 相乘積分——若 $\|g\|_1=1$，就是對 $f$ 做加權平均。

【口頭】[▶ 49:30](https://youtu.be/We_OESOi4R0?t=2970) 為什麼要左右對調（用 $x-t$ 不用 $t-x$）？為了讓它有交換性：變數變換時才能把積分區間調回來。不對調也可以，但有交換律處理問題比較方便。

【講義補充】不對調會變成 $(f*g)(x)=-(g*f)(x)$。

---

## 6. 核函數與 $\kappa_n*f\to f$

[▶ 51:34](https://youtu.be/We_OESOi4R0?t=3094)

**核函數（summability kernel）** [▶ 52:18](https://youtu.be/We_OESOi4R0?t=3138)：$\kappa_n$ 定義在 $\mathbb R$，

1. $\kappa_n(t)\ge0$；
2. $\int_{-\infty}^\infty\kappa_n(t)\,dt=1$（權重為 1）；
3. 固定 $\delta>0$，$\lim_{n\to\infty}\int_{|t|\ge\delta}\kappa_n(t)\,dt=0$（獨鍾原點）。

【口頭】[▶ 53:20](https://youtu.be/We_OESOi4R0?t=3200) $\kappa_n$ 是連續的權重：權要大於 0，總和 1，原點附近隨便畫一個 $\delta$，外面的積分趨近 0——權慢慢集中在原點。拿它和 $f$ 相乘，依諸權凋萎定理應該趨近 $f(0)$；平移到 $x$ 就趨近 $f(x)$。

$$
(\kappa_n*f)(x)=\int_{-\infty}^\infty\kappa_n(t)f(x-t)\,dt\to f(x).
$$
$f$ 不能亂來：要連續、有界。 [▶ 58:23](https://youtu.be/We_OESOi4R0?t=3503)

**定理** [▶ 1:01:46](https://youtu.be/We_OESOi4R0?t=3706)：$f$ 在 $(a,b)$ 連續（外面令它為 0）、有界 $|f|\le M$。則對任意 compact $K=[\alpha,\beta]\subset(a,b)$，$\kappa_n*f\to f$ 在 $K$ 上**均勻收斂**。

**證明**：

1. **準備** [▶ 1:05:53](https://youtu.be/We_OESOi4R0?t=3953)：均勻連續不在 $K$ 上考慮，在大一點的 $K'=[\alpha',\beta']$ 上考慮，$a<\alpha'<\alpha$，$\beta<\beta'<b$。$f$ 在 $K'$ 均勻連續：給定 $\varepsilon$，$\exists\delta'$，$|f(t_1)-f(t_2)|<\varepsilon$（$|t_1-t_2|<\delta'$，$t_1,t_2\in K'$）。
2. **取 $\delta$**（老師說「手順錯誤」，要先取 $\delta$ 再取 $N$）[▶ 1:13:17](https://youtu.be/We_OESOi4R0?t=4397)：$\delta<\min\{\delta',\alpha-\alpha',\beta'-\beta\}$，則 $x\in K$ ⇒ $(x-\delta,x+\delta)\subset K'$。**$\delta$ 的選取與 $x$ 無關**。 [▶ 1:19:31](https://youtu.be/We_OESOi4R0?t=4771)
3. **拆兩項**（$\int\kappa_n=1$，所以 $f(x)$ 可以乘進去）[▶ 1:08:24](https://youtu.be/We_OESOi4R0?t=4104)：
$$
|(\kappa_n*f)(x)-f(x)|\le\underbrace{\int_{|t|<\delta}\kappa_n(t)|f(x-t)-f(x)|\,dt}_{①}+\underbrace{\int_{|t|\ge\delta}\kappa_n(t)|f(x-t)-f(x)|\,dt}_{②}.
$$
4. **①**：$|t|<\delta$ ⇒ $x-t,x\in K'$ 且相距 $<\delta'$ ⇒ $|f(x-t)-f(x)|<\varepsilon$ ⇒ ① $<\varepsilon\int\kappa_n\le\varepsilon$。 [▶ 1:16:54](https://youtu.be/We_OESOi4R0?t=4614)
5. **②**：$|f(x-t)-f(x)|\le2M$ ⇒ ② $\le2M\int_{|t|\ge\delta}\kappa_n$。$\delta$ 已定，$\exists N$，$n>N$ 時 $\int_{|t|\ge\delta}\kappa_n<\frac\varepsilon{2M}$ ⇒ ② $<\varepsilon$。 [▶ 1:20:44](https://youtu.be/We_OESOi4R0?t=4844)
6. 所以 $|(\kappa_n*f)(x)-f(x)|<2\varepsilon$，$\forall x\in K$，$n>N$（$N$ 與 $x$ 無關）⇒ 均勻收斂。 $\square$ [▶ 1:22:54](https://youtu.be/We_OESOi4R0?t=4974)

> ⚠️ 逐字稿缺字：[▶ 1:17:58](https://youtu.be/We_OESOi4R0?t=4678) 老師把積分變數寫成 $x$，自己更正：「這寫錯了，這是 $t$……$x$ 是定數」。

**Remark** [▶ 1:24:07](https://youtu.be/We_OESOi4R0?t=5047)：若 $f$ 在 $[a,b]$ 連續，把 $f$ 稍微延拓（常數延拓）到 $(c,d)\supset[a,b]$，就在開區間上滿足剛才的定理，得 $\kappa_n*f\to f$ 在 $[a,b]$ 上均勻。

【講義補充】講義先證單點版 Lemma（$f$ 在 $x_0$ 連續、有界 ⇒ $(\kappa_n*f)(x_0)\to f(x_0)$），再說明 $N$ 與 $\delta$ 有關、$\delta$ 與 $x_0$ 有關；在 $[a,b]$ 上均勻連續時 $\delta$ 只跟 $\varepsilon$ 有關，所以均勻。例：$\kappa_n(x)=\frac n{\sqrt\pi}e^{-(nx)^2}$（$\int e^{-x^2}=\sqrt\pi$，橫向內縮、縱向拉高）。若 $f(x_0^+)\ne f(x_0^-)$ 且 $\kappa_n$ 為偶函數，則極限是 $\frac12[f(x_0^+)+f(x_0^-)]$。

---

## 7. 例：$\kappa_n(x)=(n+1)x^n$

[▶ 1:26:43](https://youtu.be/We_OESOi4R0?t=5203)

$x^n$ 在 $[0,1]$：$x$ 固定在 $(0,1)$，$n$ 很大時 $\to0$。$\int_0^1x^ndx=\frac1{n+1}$，所以令
$$
\kappa_n(x)=(n+1)x^n\quad\text{on }[0,1].
$$
- $\kappa_n\ge0$；$\int_0^1\kappa_n=1$；
- $\int_0^{1-\delta}\kappa_n=(1-\delta)^{n+1}\to0$。 [▶ 1:30:41](https://youtu.be/We_OESOi4R0?t=5441)

權匯聚在 **1** 那一點（不是原點），所以
$$
\int_0^1(n+1)x^nf(x)\,dx\to f(1).
$$
證：$\int_0^1(n+1)x^n\left[f(x)-f(1)\right]dx$ 拆成 $\int_0^{1-\delta}+\int_{1-\delta}^1$。後段 $|f(x)-f(1)|<\varepsilon$（連續），權重不超過 1；前段 $f$ 有界，積分 $\to0$。和剛才的證明一模一樣，「自己去完成它」。 [▶ 1:33:56](https://youtu.be/We_OESOi4R0?t=5636)

---

## 8. 另類極值：微擾

[▶ 1:35:39](https://youtu.be/We_OESOi4R0?t=5739)

【口頭】寒假作業很多求最大最小，有同學一看就去微分。微分是大機器。有的人出門走幾步路去 7-Eleven 也要騎機車、甚至開車；學數學學多了動不動就微分，這也是壞習慣。那幾題就是要改掉這個壞習慣——用**微擾**（perturbation）的觀點去看。

**例**：求 $k$ 使 $\int_0^1|x^2-k|\,dx$ 最小。 [▶ 1:37:13](https://youtu.be/We_OESOi4R0?t=5833)

【口頭】很多同學分成 $x^2>k$、$<k$ 兩部分再微分，也做得出來；換成 $|x^2-ax-b|$ 用兩變數求極值也勉強可以；換成拋物面和平面（三變數）就沒辦法做了。 [▶ 1:37:53](https://youtu.be/We_OESOi4R0?t=5873)

1. **極小存在**：積分是 $k$ 的連續函數。 [▶ 1:38:24](https://youtu.be/We_OESOi4R0?t=5904)
2. 積分值是拋物線 $y=x^2$ 和水平線 $y=k$ 之間兩塊面積的和。令水平線上 $x^2<k$ 的那段長 $\alpha$、$x^2>k$ 的那段長 $\beta$（$\alpha+\beta=1$）。 [▶ 1:39:28](https://youtu.be/We_OESOi4R0?t=5968)
3. **若 $\alpha>\beta$**：把 $k$ 降一點點 $\Delta k$。$x^2<k$ 那塊（寬約 $\alpha$）少了約 $\alpha\Delta k$；另一塊（寬約 $\beta$）多了約 $\beta\Delta k$。**損多益少**，積分變小 ⇒ $k$ 不是極小點。 [▶ 1:40:58](https://youtu.be/We_OESOi4R0?t=6058)
4. **若 $\alpha<\beta$**：把 $k$ 往上抬一點，同理積分變小。 [▶ 1:42:22](https://youtu.be/We_OESOi4R0?t=6142)
5. 所以極小點 $\alpha=\beta=\frac12$：分界點 $x=\frac12$，$k=\left(\frac12\right)^2=\frac14$。 [▶ 1:44:59](https://youtu.be/We_OESOi4R0?t=6299)

> ⚠️ 待確認：[▶ 1:45:33](https://youtu.be/We_OESOi4R0?t=6333) 逐字稿說「這一點應該是二分之一，那這個是 K，所以 K 應該是等於 1 2」，聽不出是 $k=\frac12$ 還是 $k=\frac14$。依推導（$x=\frac12$ 處 $x^2=k$）應為 $k=\frac14$。

**預告：$\int_0^1|x^2-ax-b|\,dx$** [▶ 1:46:09](https://youtu.be/We_OESOi4R0?t=6369)：三塊面積的極小值。

- 先上下平移微擾：中間那一段要等於旁邊兩段的和。
- 再固定中間那段的中點，像翹翹板一樣轉動微擾（微面積像極座標面積 $\frac12r^2d\theta$）：兩邊不等長就損多益少。
- 結論：中間一段 = 旁邊兩段之和，且轉動中心是整段的中點，才會平衡；由此求出係數。下次再講。

【講義補充】§9.5 開頭：「數學無定法，有些問題大工具未必靈巧，有時甚至窒礙難行。」

---

## 9. 一頁速查表

- **L'Hospital $\frac\infty\infty$**：不能化成 $\frac00$（導數比與 $\lim\frac fg$ 的存在性未知）。證：固定 $c$，① $=\left|\frac{f(x)}{g(x)}-\frac{f(x)-f(c)}{g(x)-g(c)}\right|$ 用 $\frac xy-\frac{x-\alpha}{y-\beta}=\frac\alpha y-\frac\beta y\cdot\frac{x-\alpha}{y-\beta}$ 變成「常數 $/g(x)\to0$」；② 用廣義均值定理 $<\frac\varepsilon2$；用 limsup 收尾。
- **Convolution**：$(f*g)(x)=\int f(t)g(x-t)dt$，左右對調保證交換性；$u=x-t$。
- **核函數**：$\kappa_n\ge0$、$\int\kappa_n=1$、$\int_{|t|\ge\delta}\kappa_n\to0$。
- **定理**：$f$ 連續有界 ⇒ $\kappa_n*f\to f$ 在 compact 上均勻。關鍵：在稍大的 $K'$ 上均勻連續，先取 $\delta$（與 $x$ 無關）再取 $N$；① $<\varepsilon$、② $\le2M\int_{|t|\ge\delta}\kappa_n$。
- **例**：$(n+1)x^n$ 權匯 1：$\int_0^1(n+1)x^nf\to f(1)$；$\frac n{\sqrt\pi}e^{-n^2x^2}$。
- **微擾**：$\int_0^1|x^2-k|$ 最小 ⇔ $x^2<k$、$x^2>k$ 兩段等長（損多益少），$k=\frac14$。

---

## 10. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 微擾求極值（$|x^2-ax-b|$、光學） | 第 36、37 集 |
| 核函數、convolution 均勻逼近 | Weierstrass 逼近定理（函數列章，第 54 集起） |
| Lebesgue 積分 | 第 43 集起 |

---

## 附：本集一句話總結

> **$\frac\infty\infty$ 型 L'Hospital 不能偷懶化成 $\frac00$，要固定一點 $c$、用廣義均值定理和一個代數恆等式把無窮大搬到分母；連續的加權平均就是 convolution，核函數「權重為 1、獨鍾原點」，所以 $\kappa_n*f$ 會均勻收斂到 $f$；最後用「損多益少」的微擾觀點，不微分也能求極值。**

---

## ⚠️ 待確認清單

1. [▶ 03:48](https://youtu.be/We_OESOi4R0?t=228) 習題第 22 題的更正內容與出處。
2. [▶ 34:15](https://youtu.be/We_OESOi4R0?t=2055) $\frac1x\int_x^1\frac{f(t)}{t^2}dt$ 那題的題號與原文。
3. [▶ 1:45:33](https://youtu.be/We_OESOi4R0?t=6333) 例題答案 $k=\frac14$（逐字稿聽成「1 2」）。
4. 上課日期：逐字稿和講義都沒寫。

---

*筆記依據陳金次教授「高等微積分」單元 35 錄影逐字稿（whisper large-v3-turbo，1:48:03）與講義 `33_講義_凸函數與不等式(1).pdf` 整理。*
