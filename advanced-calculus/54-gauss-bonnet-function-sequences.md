---
course: 高等微積分（臺大數學系，101 學年度）
episode: 54
lecture: 單元 54
date: 待補
video: https://youtu.be/2WQGdfZfXHg
notes: 【口頭】Gauss–Bonnet 定理的形上觀（講義第十二章無此節）；講義 `54_講義_函數列(1).pdf`（第十三章）§13.1 有窮與無窮之間、§13.2 逐點收斂（例 1–4）、§13.3 均勻收斂的定義、定理 13-1（連續性可遞）、定理 13-2（a）的證明開頭
---

# 第 54 集 · 單元 54：Gauss–Bonnet 定理與函數列 [▶ 影片](https://youtu.be/2WQGdfZfXHg)

← 上一集：[53](53-curl-stokes-theorem.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[55](55-uniform-convergence-differentiation.md) →

> **課程**：高等微積分（Advanced Calculus），臺大數學系，NTU OCW 101 學年度 — 第 54 集
> **講者**：陳金次教授
> **來源**：YouTube 錄影逐字稿（1:43:13，whisper large-v3-turbo）＋ 講義 `54_講義_函數列(1).pdf` §13.1–13.3
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【Q&A】` 學生提問與回答
> - `【講義補充】` 講義有、課堂沒講
> - `⚠️ 逐字稿缺字` 字幕聽錯；寫出原字幕和修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：「立體角」聽成「立體腳／立地角／立領」，「Gauss 曲率」聽成「高思規律／高枝取粒／高次距離／高視舉例」，「習題」聽成「CDE／CTE」，「測地線」聽成「側地線／側立線」，「測地曲率（geodesic curvature）」聽成「側地曲率／策略距離／測粒曲粒／Jodacic 科比球」，「Bonnet」聽成「Monet／莫內／伯內／膜內／Bernet／門內」，「Gauss–Bonnet 定理」聽成「高斯莫內定義／GOSPOR內定理／Gosmo的定理」，「微分幾何」聽成「維文集合／無緣集合／維穩幾何」，「piecewise」聽成「Peace-wise」，「2π」聽成「突拍／圖牌／圖拍」，「manifold」聽成「Manifor」，「逐點收斂」聽成「主點收念／組點收斂」，「均勻收斂」聽成「均勻收念／均勵／均衡連續／Union Conversion」，「Riemann」聽成「Lumen／Rumann」，「Lebesgue dominated convergence theorem」聽成「the back dominant composition theorem／the backdominant composition share」，「monotone convergence」聽成「monotone composition share」，「Cauchy 定理」聽成「Cos 定理」，「複變函數」聽成「負邊函數／十變凡數」，「Brownian motion」聽成「browning motion」，「Weierstrass approximation」聽成「OS plus approximation／Wells Apossumation」，「功成身退」聽成「攻城身退」。逐字稿中「文静文革詞…Randy Witteno」「這種顏色的顏色…」「農民共同乳你的同 З员…」「感谢观看」「中文字幕志愿者 李宗盛」是字幕雜訊，略去。以下一律用正確的字。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. Gauss 定理：測地三角形的內角和](#1-gauss-定理測地三角形的內角和)
- [2. Bonnet 的推廣：測地曲率](#2-bonnet-的推廣測地曲率)
- [3. 空間曲線的切向、法向、扭向](#3-空間曲線的切向法向扭向)
- [4. Gauss–Bonnet 的特例](#4-gaussbonnet-的特例)
- [5. 第十三章：有窮與無窮之間](#5-第十三章有窮與無窮之間)
- [6. 逐點收斂傳不過去的性質](#6-逐點收斂傳不過去的性質)
- [7. 均勻收斂](#7-均勻收斂)
- [8. 均勻收斂能傳遞什麼（三個定理）](#8-均勻收斂能傳遞什麼三個定理)
- [9. 定理 13-1：連續性可遞](#9-定理-13-1連續性可遞)
- [10. 積分可遞（有界區間）與無窮區間的反例](#10-積分可遞有界區間與無窮區間的反例)
- [11. 一頁速查表](#11-一頁速查表)
- [12. 與後續集數的連結](#12-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 講義 |
|---|---|---|
| Gauss 定理 | [▶ 00:00](https://youtu.be/2WQGdfZfXHg?t=0) | — |
| Bonnet 推廣 | [▶ 08:00](https://youtu.be/2WQGdfZfXHg?t=480) | — |
| 曲線的 T, N, τ | [▶ 25:49](https://youtu.be/2WQGdfZfXHg?t=1549) | — |
| 特例 | [▶ 36:26](https://youtu.be/2WQGdfZfXHg?t=2186) | — |
| 第十三章引言 | [▶ 43:46](https://youtu.be/2WQGdfZfXHg?t=2626) | §13.1 |
| 逐點收斂反例 | [▶ 46:29](https://youtu.be/2WQGdfZfXHg?t=2789) | §13.2 |
| 均勻收斂 | [▶ 1:00:53](https://youtu.be/2WQGdfZfXHg?t=3653) | §13.3 |
| 定理 13-1 | [▶ 1:22:32](https://youtu.be/2WQGdfZfXHg?t=4952) | 定理 13-1 |
| 積分可遞 | [▶ 1:31:02](https://youtu.be/2WQGdfZfXHg?t=5462) | 定理 13-2 |

---

## 1. Gauss 定理：測地三角形的內角和

[▶ 00:00](https://youtu.be/2WQGdfZfXHg?t=0)

複習：Gauss 曲率是立體角對面積微分，所以 $\iint K\,dS$ 還原成立體角。【口頭】想談一談，將來學微分幾何會比較有感覺。

**單位球面上的三角形**（習題做過）[▶ 01:06](https://youtu.be/2WQGdfZfXHg?t=66)：三邊是大圓，內角 $\alpha,\beta,\gamma$，
$$
\alpha+\beta+\gamma=\pi+\Delta,\qquad\Delta=\text{三角形面積}.
$$

**一般曲面上的測地三角形** [▶ 01:40](https://youtu.be/2WQGdfZfXHg?t=100)：三邊是**測地線**（geodesic，兩點間在曲面上最短的曲線），內角和比 $\pi$ 多多少？多的是這塊區域上法向量所張的立體角：
$$
\alpha+\beta+\gamma=\pi+\iint_\Delta K\,dS\qquad(\text{Gauss 定理}).
$$
[▶ 03:16](https://youtu.be/2WQGdfZfXHg?t=196)

**Gauss 怎麼看出來的** [▶ 04:54](https://youtu.be/2WQGdfZfXHg?t=294)：沿測地線走，除了隨曲面起起落落，你不覺得左右偏離（偏離就不是最短）。所以把測地線上的法向量平移到單位球上，就是一條**大圓**。三條測地線的 Gauss map 是球面上的大圓三角形，角度一樣是 $\alpha,\beta,\gamma$；它的面積就是 $\iint K\,dS$，再用球面三角形的公式。 [▶ 07:29](https://youtu.be/2WQGdfZfXHg?t=449)

---

## 2. Bonnet 的推廣：測地曲率

[▶ 08:00](https://youtu.be/2WQGdfZfXHg?t=480)

【口頭】Bonnet 把它推廣到一般領域，就是 **Gauss–Bonnet 定理**。老師認為這是整本微分幾何最重要的定理，內容最豐富、牽涉的領域最廣；學完微分幾何要能把 Gauss–Bonnet 講給中學生聽懂，才算修過。 [▶ 08:31](https://youtu.be/2WQGdfZfXHg?t=511)

推廣：$\Omega$ 不必是三角形，邊界也不必是測地線，$\partial\Omega$ piecewise $C^1$。 [▶ 09:05](https://youtu.be/2WQGdfZfXHg?t=545)

**例：單位球上的球冠** [▶ 11:08](https://youtu.be/2WQGdfZfXHg?t=668)：邊界是半徑 $a$ 的圓。

1. 面積：球冠高 $1-\sqrt{1-a^2}$，球被兩平行平面截的面積只和寬度有關，$|\Omega|=\frac{1-\sqrt{1-a^2}}2\cdot4\pi=2\pi\left(1-\sqrt{1-a^2}\right)$。$K=1$，所以 $\iint_\Omega K\,dS=2\pi\left(1-\sqrt{1-a^2}\right)$。 [▶ 14:01](https://youtu.be/2WQGdfZfXHg?t=841)
2. 邊界不是測地線。作為 $\mathbb R^3$ 中的曲線，曲率 $\kappa=\frac1a$；它在切平面上的分量叫**測地曲率** $\kappa_g$（對曲面的彎曲程度）：$\kappa_g=\frac1a\cos\theta=\frac{\sqrt{1-a^2}}a$。 [▶ 15:41](https://youtu.be/2WQGdfZfXHg?t=941)
3. $\oint_{\partial\Omega}\kappa_g\,ds=2\pi a\cdot\frac{\sqrt{1-a^2}}a=2\pi\sqrt{1-a^2}$。 [▶ 17:47](https://youtu.be/2WQGdfZfXHg?t=1067)
4. 兩者相加 $=2\pi$。

**Gauss–Bonnet（邊界 $C^1$）** [▶ 18:20](https://youtu.be/2WQGdfZfXHg?t=1100)：
$$
\oint_{\partial\Omega}\kappa_g\,ds+\iint_\Omega K\,dS=2\pi .
$$

**邊界 piecewise $C^1$** [▶ 21:06](https://youtu.be/2WQGdfZfXHg?t=1266)：$\partial\Omega=\gamma_1\cup\cdots\cup\gamma_n$，在轉角處切向量跳了外角 $\theta_i$（逆時針為正），要補上 loss 掉的外角：
$$
\sum_i\theta_i+\sum_i\int_{\gamma_i}\kappa_g\,ds+\iint_\Omega K\,dS=2\pi .
$$
[▶ 23:43](https://youtu.be/2WQGdfZfXHg?t=1423)

> ⚠️ 待確認：講義第十二章沒有 Gauss–Bonnet 這一段（本筆記依逐字稿整理）；這裡的 Gauss–Bonnet 是單連通、與圓盤同胚的領域版本，逐字稿沒有講拓撲條件。

---

## 3. 空間曲線的切向、法向、扭向

[▶ 25:49](https://youtu.be/2WQGdfZfXHg?t=1549)

【Q&A】學生問 $\kappa_g$ 怎麼理解。老師補充空間曲線的曲率：

1. 以弧長 $s$ 為參數 $\gamma:\mathbf x(s)$，$\mathbf T=\dot{\mathbf x}$ 是單位切向量。 [▶ 26:19](https://youtu.be/2WQGdfZfXHg?t=1579)
2. $|\dot{\mathbf x}|^2=1$ 微分得 $\dot{\mathbf x}\cdot\ddot{\mathbf x}=0$，所以 $\ddot{\mathbf x}\perp\mathbf T$；$\ddot{\mathbf x}$ 的方向定義為曲線的法向 $\mathbf N$，大小 $\kappa=|\ddot{\mathbf x}|$ 是曲率（帶方向的彎曲度）。 [▶ 29:26](https://youtu.be/2WQGdfZfXHg?t=1766)
3. $\boldsymbol\tau=\mathbf T\times\mathbf N$ 是扭向，可以算扭率。這是微分幾何曲線論第一章，不多談。 [▶ 32:43](https://youtu.be/2WQGdfZfXHg?t=1963)
4. 曲面上一條曲線，它的曲率向量在切平面上的投影分量就是 $\kappa_g$——對曲面（不是對 $\mathbb R^3$）的彎曲程度。 [▶ 35:24](https://youtu.be/2WQGdfZfXHg?t=2124)

【口頭】[▶ 30:31](https://youtu.be/2WQGdfZfXHg?t=1831) 老師回憶大學時微分幾何一開始就講 manifold、atlas，舉不出例子，大家都變書呆子，沒有碰到事物的本質，當然越學越沒興趣。這裡不是證明，是從形上觀看 Gauss 為什麼能猜出定理、Bonnet 怎麼推廣。

---

## 4. Gauss–Bonnet 的特例

[▶ 36:26](https://youtu.be/2WQGdfZfXHg?t=2186)

| 情形 | $K$ | $\kappa_g$ | 結果 |
|---|---|---|---|
| A. 平面多邊形 [▶ 37:08](https://youtu.be/2WQGdfZfXHg?t=2228) | 0 | 0（直線） | 外角和 $=2\pi$ |
| 平面光滑曲線 [▶ 38:10](https://youtu.be/2WQGdfZfXHg?t=2290) | 0 | $=\kappa$ | $\oint\kappa\,ds=2\pi$（定理 12-1：切向總變量） |
| B. 單位球面上的多邊形 [▶ 39:15](https://youtu.be/2WQGdfZfXHg?t=2355) | 1 | 0（大圓） | 外角和 + 面積 $=2\pi$ |

【口頭】[▶ 43:11](https://youtu.be/2WQGdfZfXHg?t=2591) 不是談證明，是談感覺、怎麼看問題。看問題比證明更重要；證明是 follow 別人一步一步推，是邏輯上的必要，但心靈上要有自己的感覺。

---

## 5. 第十三章：有窮與無窮之間

[▶ 43:46](https://youtu.be/2WQGdfZfXHg?t=2626)

【口頭】這章在高等微積分裡很重要。實數建構起來以後，人類懂得的數少得可憐——有理數加上幾個 $\sqrt2$、$\sqrt3$，在實數裡 measure 是 0。但人類一樣可以發射衛星：一切都用有理數去逼近。連續函數千千萬萬，能寫出來的只有多項式、三角、指數、對數。**用有窮逼近無窮、用已知探尋未知**，就是數學主要做的事。 [▶ 45:57](https://youtu.be/2WQGdfZfXHg?t=2757)

**逐點收斂** [▶ 46:29](https://youtu.be/2WQGdfZfXHg?t=2789)：$f_n$（熟悉的函數）、$f$（不知道的函數）定義在 $[a,b]$。若對每個固定的 $x$，$\lim_{n\to\infty}f_n(x)=f(x)$，稱 $f_n\to f$ **pointwise**。

問題 [▶ 48:02](https://youtu.be/2WQGdfZfXHg?t=2882)：$f_n$ 有美好的性質（連續、可積、可導…），$f$ 有沒有？積分能不能傳過去？

---

## 6. 逐點收斂傳不過去的性質

[▶ 49:50](https://youtu.be/2WQGdfZfXHg?t=2990)

1. **連續性不可遞** [▶ 50:26](https://youtu.be/2WQGdfZfXHg?t=3026)：$[0,1]$ 上，$f_n$ 在 $[0,\frac12-\frac1n]$ 為 0、在 $[\frac12+\frac1n,1]$ 為 1、中間用直線連起來。極限 $f=0$（$x<\frac12$）、$\frac12$（$x=\frac12$）、$1$（$x>\frac12$），不連續。 [▶ 51:38](https://youtu.be/2WQGdfZfXHg?t=3098)
2. **可積性不可遞** [▶ 52:41](https://youtu.be/2WQGdfZfXHg?t=3161)：$[0,1]$ 中有理數排成 $r_1,r_2,\dots$，$A_n=\{r_1,\dots,r_n\}$，$f_n=\chi_{A_n}$（有限個點為 1）Riemann 可積；但極限是 Dirichlet 函數（有理點 1、無理點 0），Riemann 不可積。 [▶ 54:24](https://youtu.be/2WQGdfZfXHg?t=3264)
3. **即使 $f$ 可積，積分值也不可遞** [▶ 56:10](https://youtu.be/2WQGdfZfXHg?t=3370)：$f_n$ 是底 $[0,\frac1n]$、高 $2n$ 的三角形。每個固定 $x$，$n$ 夠大時 $f_n(x)=0$，所以 $f=0$；但 $\int_0^1f_n=1\ne0$。 [▶ 58:23](https://youtu.be/2WQGdfZfXHg?t=3503)
4. **可導性不可遞**（講義例 4 一類）[▶ 58:53](https://youtu.be/2WQGdfZfXHg?t=3533)：逐字稿此處片段（「$\cos nx$」「$f_n'$ 不存在」），⚠️ 見待確認。

---

## 7. 均勻收斂

[▶ 1:00:53](https://youtu.be/2WQGdfZfXHg?t=3653)

逐點收斂：給 $\varepsilon>0$，存在 $N$，$n>N$ ⇒ $|f_n(x)-f(x)|<\varepsilon$。這個 $N$ **和 $x$、$\varepsilon$ 有關**。 [▶ 1:01:58](https://youtu.be/2WQGdfZfXHg?t=3718) $\varepsilon$ 固定時，能不能找到一個 $N$ 對所有 $x$ 都夠用？

**定義** [▶ 1:04:06](https://youtu.be/2WQGdfZfXHg?t=3846)：$f_n\to f$ **uniformly** on $[a,b]$ ⇔ $\forall\varepsilon>0$，$\exists N$（independent of $x$），使
$$
|f_n(x)-f(x)|<\varepsilon\qquad\forall n>N,\ \forall x\in[a,b].
$$
圖像：$n>N$ 後所有 $f_n$ 都落在 $f-\varepsilon$ 和 $f+\varepsilon$ 兩條線之間的帶子裡。 [▶ 1:04:43](https://youtu.be/2WQGdfZfXHg?t=3883)

> ⚠️ 逐字稿缺字：老師口頭常把「均勻收斂」說成「均勻連續」（如 [▶ 58:53](https://youtu.be/2WQGdfZfXHg?t=3533)、[▶ 1:06:24](https://youtu.be/2WQGdfZfXHg?t=3984)），指的是均勻收斂。

---

## 8. 均勻收斂能傳遞什麼（三個定理）

[▶ 1:06:24](https://youtu.be/2WQGdfZfXHg?t=3984)

1. $f_n$ 連續、$f_n\rightrightarrows f$ ⇒ $f$ 連續。 [▶ 1:07:25](https://youtu.be/2WQGdfZfXHg?t=4045)
2. $f_n\in\mathcal R[a,b]$、$f_n\rightrightarrows f$ ⇒ $f\in\mathcal R[a,b]$，而且
$$
\lim_{n\to\infty}\int_a^bf_n\,dx=\int_a^bf\,dx\quad(\text{limit 可以 pass 進積分}).
$$
3. **可導性**：只靠 $f_n\rightrightarrows f$ 傳不過去——可導牽涉切線，函數很接近但可能「毛茸茸」的。 [▶ 1:06:54](https://youtu.be/2WQGdfZfXHg?t=4014) 例：$f_n=\frac{\sin nx}n$，$|f_n|\le\frac1n$，$f_n\rightrightarrows0$ on $[0,\pi]$，但 $f_n'=\cos nx$ 不收斂。 [▶ 1:14:17](https://youtu.be/2WQGdfZfXHg?t=4457)
   - 更極端：一維 Brownian motion（醉漢走路，下一步向左向右不知道）是處處不可導的連續函數 $\varphi$。由 Weierstrass 逼近定理（後面會講），可以找多項式 $f_n\rightrightarrows\varphi$——$f_n$ 處處可導，極限卻處處不可導。 [▶ 1:15:26](https://youtu.be/2WQGdfZfXHg?t=4526)
   - **正確條件**（推窗望月，下次證）[▶ 1:20:16](https://youtu.be/2WQGdfZfXHg?t=4816)：$f_n'\rightrightarrows g$ 均勻，且 $f_n(x)\to f(x)$（逐點即可，甚至只要某一點收斂）⇒ $f$ 可導且 $f'=g$。均勻收斂要放在導函數 $f_n'$ 本身，不能放在 $f_n$。

【口頭】[▶ 1:09:05](https://youtu.be/2WQGdfZfXHg?t=4145) 均勻收斂其實太強了。Lebesgue 積分有 **dominated convergence theorem**：$f_n\to f$ almost everywhere，$|f_n|\le g$，$g$ 可積 ⇒ $\lim\int f_n=\int f$。它和 monotone convergence theorem 等價，是 Lebesgue 積分理論最基本重要的定理——像複變的 Cauchy 定理、微分幾何的 Gauss–Bonnet 一樣是「天字第一號」定理。 [▶ 1:11:52](https://youtu.be/2WQGdfZfXHg?t=4312)

---

## 9. 定理 13-1：連續性可遞

[▶ 1:22:32](https://youtu.be/2WQGdfZfXHg?t=4952)

**定理 13-1**：$f_n$ 在 $[a,b]$ 上連續，$f_n\rightrightarrows f$ ⇒ $f$ 在 $[a,b]$ 上連續。

**證明**（直接證均勻連續）[▶ 1:24:14](https://youtu.be/2WQGdfZfXHg?t=5054)：給 $\varepsilon>0$。
$$
|f(x)-f(y)|\le\underbrace{|f(x)-f_n(x)|}_{(1)}+\underbrace{|f_n(x)-f_n(y)|}_{(2)}+\underbrace{|f_n(y)-f(y)|}_{(3)} .
$$
1. 均勻收斂：存在 $N$，$n>N$ ⇒ $|f_n(z)-f(z)|<\frac\varepsilon3$ $\forall z$。所以 (1)、(3) $<\frac\varepsilon3$。 [▶ 1:25:31](https://youtu.be/2WQGdfZfXHg?t=5131)
2. 固定這個 $n$。$f_n$ 在 $[a,b]$ 連續 ⇒ 均勻連續：存在 $\delta$（由 $f_n$ 決定），$|x-y|<\delta$ ⇒ (2) $<\frac\varepsilon3$。 [▶ 1:27:10](https://youtu.be/2WQGdfZfXHg?t=5230)
3. 所以 $|x-y|<\delta$ ⇒ $|f(x)-f(y)|<\varepsilon$。 [▶ 1:28:46](https://youtu.be/2WQGdfZfXHg?t=5326)

【口頭】[▶ 1:29:19](https://youtu.be/2WQGdfZfXHg?t=5359) 結論裡 $f_n$ 不見了——「功成身退」，像化學反應的催化劑，看不到，但 $\delta$ 是由它決定的。

【Q&A】[▶ 1:29:51](https://youtu.be/2WQGdfZfXHg?t=5391) 學生說：第二項只要用 $f_n$ 在一點的連續性就夠了。老師：對，證某一點就可以；這裡乾脆直接證均勻連續。

【講義補充】連續是局部性質，$[a,b]$ 可改成任何區間 $I$，只要在 $I$ 的每個緊緻子區間上均勻收斂。

---

## 10. 積分可遞（有界區間）與無窮區間的反例

[▶ 1:31:02](https://youtu.be/2WQGdfZfXHg?t=5462)

**定理 13-2 的積分部分** [▶ 1:33:14](https://youtu.be/2WQGdfZfXHg?t=5594)：若 $f$ 已知可積（可積性下次證），
$$
\left|\int_a^bf_n-\int_a^bf\right|\le\int_a^b|f_n-f|\,dx .
$$
均勻收斂：$n>N$ ⇒ $|f_n-f|<\frac\varepsilon{b-a}$，所以上式 $\le\varepsilon$。 [▶ 1:35:06](https://youtu.be/2WQGdfZfXHg?t=5706)

【口頭】[▶ 1:32:44](https://youtu.be/2WQGdfZfXHg?t=5564) 有同學（在習題裡）把它用到 $[0,\infty)$ 上——太大膽了：$b-a$ 變無窮大，證明就壞了。

**反例** [▶ 1:37:41](https://youtu.be/2WQGdfZfXHg?t=5861)：$f_n$ 是高 $\frac1n$、底 $[0,n]$ 的三角形（高度降為 $\frac1n$、寬度拉長 $n$ 倍）。$|f_n|\le\frac1n$，$f_n\rightrightarrows0$ on $[0,\infty)$，但
$$
\int_0^\infty f_n\,dx=\frac12\ne0 .
$$
[▶ 1:41:40](https://youtu.be/2WQGdfZfXHg?t=6100) 所以這只能在有界（compact）區間上做。

> ⚠️ 逐字稿缺字：[▶ 1:37:41](https://youtu.be/2WQGdfZfXHg?t=5861)–[▶ 1:40:58](https://youtu.be/2WQGdfZfXHg?t=6058) 老師先描述「平移」的版本（只逐點收斂、不均勻），再改成「壓低拉寬」的均勻版本；形狀（三角形）是依積分值 $\frac12$ 推定的。

---

## 11. 一頁速查表

- **Gauss**：測地三角形 $\alpha+\beta+\gamma=\pi+\iint_\Delta K\,dS$（測地線的 Gauss map 是大圓）。
- **Gauss–Bonnet**：$\sum\theta_i+\oint\kappa_g\,ds+\iint K\,dS=2\pi$。球冠：$2\pi\sqrt{1-a^2}+2\pi(1-\sqrt{1-a^2})=2\pi$。
- **逐點收斂**：$N=N(x,\varepsilon)$；連續、可積、積分值、可導都傳不過去。
- **均勻收斂**：$N=N(\varepsilon)$，$\sup_x|f_n-f|\to0$。
- **定理 13-1**：$\varepsilon/3$ 論證——(1)(3) 用均勻收斂，固定 $n$ 後 (2) 用 $f_n$ 的均勻連續。
- **積分**：$|\int f_n-\int f|\le(b-a)\sup|f_n-f|$；無窮區間反例 $\int_0^\infty f_n=\frac12$。
- **可導**：$f_n=\frac{\sin nx}n$ 反例；需 $f_n'\rightrightarrows g$ + 一點收斂 ⇒ $f'=g$。
- **Lebesgue DCT**：$f_n\to f$ a.e.、$|f_n|\le g\in L^1$ ⇒ $\int f_n\to\int f$。

---

## 12. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 定理 13-2 可積性證明、定理 13-3（推窗望月） | 第 55 集 |
| 均勻收斂判別（Weierstrass M-test） | 第 55–56 集 |
| Weierstrass 逼近定理、Stone–Weierstrass | 第 56–57 集 |

---

## 附：本集一句話總結

> **先用形上觀看 Gauss–Bonnet：測地曲率積分 + 外角和 + Gauss 曲率積分 = $2\pi$。接著開第十三章：逐點收斂什麼都傳不過去，均勻收斂（一個 $N$ 對所有 $x$ 都夠用）能傳連續性（$\varepsilon/3$ 論證）和有界區間上的積分，但傳不了可導性——要對 $f_n'$ 要求均勻收斂。**

---

## ⚠️ 待確認清單

1. Gauss–Bonnet 那一段講義第十二章沒有，依逐字稿整理；拓撲條件逐字稿沒講。
2. [▶ 58:53](https://youtu.be/2WQGdfZfXHg?t=3533) 休息前後「$\cos nx$、$f_n'$ 不存在」的片段，逐字稿不完整；講義 §13.2 例 4 的內容未逐字比對。
3. 上課日期：逐字稿和講義都沒寫。

---

*筆記依據陳金次教授「高等微積分」單元 54 錄影逐字稿（whisper large-v3-turbo，1:43:13）與講義 `54_講義_函數列(1).pdf` 整理。*
