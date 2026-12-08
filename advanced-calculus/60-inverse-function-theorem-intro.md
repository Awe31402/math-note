---
course: 高等微積分（臺大數學系，101 學年度）
episode: 60
lecture: 單元 60
date: 待補
video: https://youtu.be/akZSi4ykZhc
notes: 講義 `58_講義_微分與積分的變換 (可控型)(1).pdf` §14.3 例 2（φ(x)=∫sin xt/(t(t²+1))dt）、§14.1 例 2 Leibniz rule、例 3 反例；`62_講義_隱函數定理(1).pdf`（第十五章）§15.1 反函數定理 a–c、定理 15-1、證明第一部份 1–2
---

# 第 60 集 · 單元 60：積分號下微分的收尾、反函數定理（一） [▶ 影片](https://youtu.be/akZSi4ykZhc)

← 上一集：[59](59-uniform-convergence-improper-integrals.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[61](61-inverse-function-theorem-proof.md) →

> **課程**：高等微積分（Advanced Calculus），臺大數學系，NTU OCW 101 學年度 — 第 60 集
> **講者**：陳金次教授
> **來源**：YouTube 錄影逐字稿（1:34:45，whisper large-v3-turbo）＋ 講義 `58_講義_微分與積分的變換 (可控型)(1).pdf` §14.1、§14.3、`62_講義_隱函數定理(1).pdf` §15.1
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【課堂討論】` 講者問、學生答
> - `【講義補充】` 講義有、課堂沒講
> - `⚠️ 逐字稿缺字` 字幕聽錯；寫出原字幕和修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：本集前 22 分鐘字幕**嚴重損壞**（大量「東東東…」「搜搜搜…」、俄文、無關詞），§1 主要依講義 §14.3 例 2 重建，只用逐字稿確認順序與零星關鍵詞。其他：「連續」聽成「年續／年紀／黏去／黏聚」，「均勻收斂」聽成「均勻受虐／晶圓Sony／均勻收捏」，「可積函數」聽成「可及函數／可激暗處」，「Lebesgue dominated convergence」聽成「the back dominant composing／SWAMI CONTORTING／東美麗」，「compact」聽成「Compat／comvex（指 convex 時另計）／Compass／compag」，「微積分基本定理」聽成「圍巾基本定」，「偏導數」聽成「偏長數／偏導術」，「常數函數」聽成「長函數」，「反函數定理」聽成「函南枝錠／反難處境文／反彈柱」，「隱函數」照用，「contraction mapping」聽成「concept making」，「Rudin」聽成「Rooting」，「Apostol」聽成「Postor」，「線性代數」聽成「解放人士／解定業」，「1-1, onto」聽成「彎彎公圖／換換方式／緩亂／彎頭彎」，「neighborhood」聽成「Nable／莫尼／模林律」，「Jacobian」聽成「Kobin／甲科威變／迦枯片／夾口面」，「polynomial」聽成「Poninomial」，「行列式」聽成「行列史／衡略／黃烈士」，「interior」聽成「Enterial」，「closure」聽成「Closure／Colossio」，「Cauchy–Riemann」照用。「优优独播剧场」「请不吝点赞…明镜与点点栏目」「字幕志愿者」是字幕雜訊，略去。以下一律用正確的字。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 例：φ(x)=∫ sin xt / t(t²+1) dt](#1-例φxsin-xt--tt1-dt)
- [2. Leibniz rule](#2-leibniz-rule)
- [3. 反例：f、f_x 不連續時定理 14-1 失效](#3-反例ff_x-不連續時定理-14-1-失效)
- [4. 偏導數和函數的平滑性無關](#4-偏導數和函數的平滑性無關)
- [5. 第十五章：反函數定理的問題](#5-第十五章反函數定理的問題)
- [6. 定理 15-1 反函數定理](#6-定理-15-1-反函數定理)
- [7. 證明（一）：在小球上 1-1](#7-證明一在小球上-1-1)
- [8. 證明的後續步驟（預告）](#8-證明的後續步驟預告)
- [9. 一頁速查表](#9-一頁速查表)
- [10. 與後續集數的連結](#10-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 講義 |
|---|---|---|
| $\int\frac{\sin xt}{t(t^2+1)}$ | [▶ 00:00](https://youtu.be/akZSi4ykZhc?t=0) | §14.3 例 2 |
| Leibniz rule | [▶ 22:08](https://youtu.be/akZSi4ykZhc?t=1328) | §14.1 例 2 |
| 反例 | [▶ 27:18](https://youtu.be/akZSi4ykZhc?t=1638) | §14.1 例 3 |
| 偏導 vs 連續 | [▶ 37:30](https://youtu.be/akZSi4ykZhc?t=2250) | — |
| 反函數問題 | [▶ 41:57](https://youtu.be/akZSi4ykZhc?t=2517) | §15.1 a–c |
| 定理 15-1 | [▶ 1:02:42](https://youtu.be/akZSi4ykZhc?t=3762) | 定理 15-1 |
| 證明 1–2 | [▶ 1:08:56](https://youtu.be/akZSi4ykZhc?t=4136) | 第一部份 1–2 |

---

## 1. 例：φ(x)=∫ sin xt / t(t²+1) dt

[▶ 00:00](https://youtu.be/akZSi4ykZhc?t=0)

> ⚠️ 逐字稿缺字：本節字幕大多無法辨認。以下推導依講義 §14.3 例 2；逐字稿可辨認的片段（「可控」「定理 14.2」「再倒下去不可控但是均勻收斂」「二分之 π」「x 乘上 … 趨近 0」「limit 可不可以 pass 進來」「dominated convergence」「A 要等於、B 要等於」「符號錯了」）和講義一致。

**目標**：
$$
\varphi(x)=\int_0^\infty\frac{\sin xt}{t(t^2+1)}\,dt=\frac\pi2\left(1-e^{-x}\right),\qquad x\ge0 .
$$

1. **一次微分（可控）** [▶ 01:48](https://youtu.be/akZSi4ykZhc?t=108)：$f_x=\frac{\cos xt}{t^2+1}$，$|f_x|\le\frac1{t^2+1}$ 可積，由定理 14-2：$\varphi'(x)=\int_0^\infty\frac{\cos xt}{t^2+1}\,dt$。
2. **二次微分（不可控，但均勻收斂）** [▶ 02:59](https://youtu.be/akZSi4ykZhc?t=179)：由上集例 1 和定理 14-3，$x>0$ 時
$$
\varphi''(x)=-\int_0^\infty\frac{t\sin xt}{t^2+1}\,dt=\int_0^\infty\frac{1-(t^2+1)}{t(t^2+1)}\sin xt\,dt=\varphi(x)-\int_0^\infty\frac{\sin xt}t\,dt=\varphi(x)-\frac\pi2 .
$$
   其中 $\int_0^\infty\frac{\sin xt}t\,dt$ 換變數 $u=xt$ 得 $\frac\pi2$（上集做過）。 [▶ 06:20](https://youtu.be/akZSi4ykZhc?t=380)
3. **解 ODE** $\varphi''-\varphi=-\frac\pi2$：$\varphi(x)=ae^x+be^{-x}+\frac\pi2$，$x>0$。 [▶ 07:25](https://youtu.be/akZSi4ykZhc?t=445)

> ⚠️ 待確認：講義 §14.3 例 2 寫 $\varphi''=\varphi+\frac\pi2$、$\varphi''-\varphi=\frac\pi2$，特解 $-\frac\pi2$，通解 $ae^x+be^{-x}-\frac\pi2$；但由 $\frac{1-(t^2+1)}{t(t^2+1)}=\frac1{t(t^2+1)}-\frac1t$，應為 $\varphi''=\varphi-\frac\pi2$，特解 $+\frac\pi2$。逐字稿 [▶ 19:56](https://youtu.be/akZSi4ykZhc?t=1196) 老師說「哪個地方錯了一個符號」並當場更正，但字幕看不清改成什麼。以下用 $+\frac\pi2$ 的版本（以下**不是逐字稿內容**，是依代數推論的），最後結果與講義一致。

4. **定常數** [▶ 09:19](https://youtu.be/akZSi4ykZhc?t=559)：
   - (i) $|\varphi(x)|=\left|x\int_0^\infty\frac{\sin xt}{xt}\frac1{t^2+1}\,dt\right|\le|x|\cdot\frac\pi2\to0$（$x\to0$），因 $\left|\frac{\sin u}u\right|\le1$。
   - (ii) $\lim_{x\to0}\varphi'(x)=\int_0^\infty\frac1{t^2+1}\,dt=\frac\pi2$——limit 可以 pass 進去嗎？ [▶ 10:43](https://youtu.be/akZSi4ykZhc?t=643)

   【課堂討論】[▶ 12:45](https://youtu.be/akZSi4ykZhc?t=765) 老師問用什麼定理。學生答均勻收斂；老師說也可以（尾巴砍掉，前段 compact 上均勻連續），但最簡單是 Lebesgue dominated convergence：$\left|\frac{\cos xt}{t^2+1}\right|\le\frac1{t^2+1}$ 可積。 [▶ 13:15](https://youtu.be/akZSi4ykZhc?t=795)【口頭】DCT 不管積分範圍是有限還是無限都可以。 [▶ 15:31](https://youtu.be/akZSi4ykZhc?t=931)

5. 由 (i)：$a+b+\frac\pi2=0$；由 (ii)：$\varphi'=ae^x-be^{-x}$，令 $x\to0$ 得 $a-b=\frac\pi2$。所以 $a=0$、$b=-\frac\pi2$。 [▶ 18:46](https://youtu.be/akZSi4ykZhc?t=1126)

**結論** [▶ 20:57](https://youtu.be/akZSi4ykZhc?t=1257)：$\varphi(x)=\frac\pi2\left(1-e^{-x}\right)$，$x\ge0$（$x=0$ 時兩邊都是 0）。

【講義補充】Remark：$\varphi'(0)=\lim\frac{\varphi(x)}x=\frac\pi2=\int f_x(0,t)\,dt$，一次微分在 0 可以搬進去；但 $\varphi''(0)=-\frac\pi2\ne\int_0^\infty f_{xx}(0,t)\,dt=0$，二次微分在 $x=0$ 不能搬進去（回答上集例 1 的提問）。

---

## 2. Leibniz rule

[▶ 22:08](https://youtu.be/akZSi4ykZhc?t=1328)

$f$、$f_x$ 連續，$a(x),b(x)\in C^1$，$\varphi(x)=\int_{a(x)}^{b(x)}f(x,t)\,dt$。

1. 令 $F(x,y,z)=\int_y^zf(x,t)\,dt$。由定理 14-1 $F_x=\int_y^zf_x(x,t)\,dt$；由微積分基本定理 $F_y=-f(x,y)$、$F_z=f(x,z)$。 [▶ 23:32](https://youtu.be/akZSi4ykZhc?t=1412)
2. $\varphi(x)=F(x,a(x),b(x))$，chain rule： [▶ 24:53](https://youtu.be/akZSi4ykZhc?t=1493)
$$
\varphi'(x)=\int_{a(x)}^{b(x)}f_x(x,t)\,dt-f(x,a(x))\,a'(x)+f(x,b(x))\,b'(x).
$$

---

## 3. 反例：f、f_x 不連續時定理 14-1 失效

[▶ 27:18](https://youtu.be/akZSi4ykZhc?t=1638)

$$
f(x,y)=\begin{cases}\dfrac{x^3}{y^2}e^{-x^2/y}&y>0\\0&y=0\end{cases},\qquad0\le x,y\le1 .
$$

【口頭】$y$ 在分母，$y$ 很小時會很大，用 exponential 來「把它吃掉」——$-\frac{x^2}y$ 負得很大。 [▶ 28:19](https://youtu.be/akZSi4ykZhc?t=1699)

1. $\varphi(x)=\int_0^1f\,dy=xe^{-x^2/y}\Big|_{y=0}^{y=1}=xe^{-x^2}$，$\varphi'(x)=e^{-x^2}(1-2x^2)$，$\varphi'(0)=1$。 [▶ 30:08](https://youtu.be/akZSi4ykZhc?t=1808)
2. $f_x=e^{-x^2/y}\left(\frac{3x^2}{y^2}-\frac{2x^4}{y^3}\right)$，$f_x(0,y)=0$，所以 $\int_0^1f_x(0,y)\,dy=0\ne\varphi'(0)=1$。 [▶ 33:04](https://youtu.be/akZSi4ykZhc?t=1984)
3. **為什麼**：沿拋物線 $y=x^2$，$f(x,x^2)=\frac1xe^{-1}\to\infty$，$f$ 在 $(0,0)$ 不連續；定理的假設不成立。 [▶ 35:11](https://youtu.be/akZSi4ykZhc?t=2111)

> ⚠️ 逐字稿缺字：[▶ 31:18](https://youtu.be/akZSi4ykZhc?t=1878)–[▶ 32:18](https://youtu.be/akZSi4ykZhc?t=1938) 求 $f_x$ 一段字幕損壞，依講義 §14.1 例 3 補。

【講義補充】$f_x(x,x^2)=\frac1{x^2}\cdot e^{-1}\to\infty$，$f_x$ 在原點也不連續；$f,f_x$ 在 $[0,1]^2\setminus\{(0,0)\}$ 上連續，「功虧一簣」，而那一點起了決定性作用。$x\ne0$ 時定理成立（在 $[\delta,1]\times[0,1]$ 上連續）。

---

## 4. 偏導數和函數的平滑性無關

[▶ 36:22](https://youtu.be/akZSi4ykZhc?t=2182)

【課堂討論】老師問：定理 14-1 只假設 $f_x$ 連續行不行？$f_x$ 連續能保證 $f$ 連續嗎？ [▶ 36:57](https://youtu.be/akZSi4ykZhc?t=2217) 不行——上次講可微時說過，偏導數只看一個方向，和連續性沒有關係。 [▶ 37:30](https://youtu.be/akZSi4ykZhc?t=2250)

**例** [▶ 38:34](https://youtu.be/akZSi4ykZhc?t=2314)：$g(y)=\begin{cases}1&y\in\mathbb Q\\0&y\notin\mathbb Q\end{cases}$，令 $f(x,y)=g(y)$。固定 $y$ 是常數函數，$f_x\equiv0$ 連續；但 $f$ 一點都不連續。 [▶ 40:25](https://youtu.be/akZSi4ykZhc?t=2425)

【口頭】偏導數是固定一個方向看可不可導，整個區域上那個函數可能很糟糕。所以定理 14-1 的兩個條件（$f$ 和 $f_x$ 都連續）都不能少。 [▶ 41:57](https://youtu.be/akZSi4ykZhc?t=2517)

---

## 5. 第十五章：反函數定理的問題

[▶ 41:57](https://youtu.be/akZSi4ykZhc?t=2517)

【口頭】反函數定理是高等微積分裡相當深的定理；根據以往經驗，同學讀到這裡不知道黑板上在做什麼，要下點功夫。它有各種證法；大約 1974 或 1975 年有人用 contraction mapping 的方法，現在很多書都用。老師看來看去還是原來的古典方法好：Rudin 舊版、Apostol 等 1960 年代的書，純粹用線性代數加 compact 的方法，比較直覺。 [▶ 42:59](https://youtu.be/akZSi4ykZhc?t=2579)

**a. 單變數** [▶ 45:21](https://youtu.be/akZSi4ykZhc?t=2721)：$y=f(x)$，$x$ 可不可以寫成 $y$ 的函數？這樣問不恰當，要問「在某點附近」。

- $f'\ne0$ 的點附近嚴格單調 ⇒ 反函數局部存在。
- $f'=0$：不一定。在極值點附近不存在（一個 $y$ 對兩個 $x$）；在切線水平的鞍點反函數可能存在。 [▶ 46:30](https://youtu.be/akZSi4ykZhc?t=2790)
- 正確問法：給 $(x_0,y_0)$，$y_0=f(x_0)$，是否存在 $x_0$ 的鄰域 $U$、$y_0$ 的鄰域 $V$，使 $f:U\to V$ 是 1-1、onto？ [▶ 47:32](https://youtu.be/akZSi4ykZhc?t=2852) 如果 $f\in C^1$，反函數是否也 $C^1$？ [▶ 49:20](https://youtu.be/akZSi4ykZhc?t=2960)

【講義補充】鞍點附近也可能很複雜：$f(x)=x^4\sin\frac1x$，0 是鞍點，但 $f'$ 在原點任意小的鄰域上正負來回擺盪，反函數不存在。

**b. 二維** [▶ 49:20](https://youtu.be/akZSi4ykZhc?t=2960)：$u=x^2-y^2$，$v=2xy$。$u+iv=(x+iy)^2$，即 $w=z^2$。 [▶ 50:21](https://youtu.be/akZSi4ykZhc?t=3021)

- $z_0\ne0$：存在鄰域 $U\ni z_0$、$V\ni w_0$，$w:U\to V$ 1-1、onto。 [▶ 53:00](https://youtu.be/akZSi4ykZhc?t=3180)
- $z_0=0$：角度 $\theta$ 變成 $2\theta$；$z$ 繞半圈，$w$ 就繞一圈——原點附近是二對一，反函數不存在。 [▶ 54:34](https://youtu.be/akZSi4ykZhc?t=3274)

**Jacobian** [▶ 56:41](https://youtu.be/akZSi4ykZhc?t=3401)：
$$
\frac{\partial(u,v)}{\partial(x,y)}=\begin{vmatrix}u_x&u_y\\v_x&v_y\end{vmatrix}=\begin{vmatrix}2x&-2y\\2y&2x\end{vmatrix}=4(x^2+y^2),
$$
只在 $(0,0)$ 等於 0。Jacobian $\ne0$ 時有反函數，$=0$ 時反函數不見了。 [▶ 57:47](https://youtu.be/akZSi4ykZhc?t=3467)

【口頭】[▶ 58:49](https://youtu.be/akZSi4ykZhc?t=3529) Jacobian 是面元的放大率：面元映過去面積變 0，表示縮成一團，反函數就不存在。

【講義補充】對解析映射，Cauchy–Riemann 方程給 $|w'|^2=u_x^2+v_x^2=u_xv_y-u_yv_x=\frac{\partial(u,v)}{\partial(x,y)}$，所以 $w'(z_0)\ne0\iff$ Jacobian $\ne0$。非解析時這個條件也足以保證反函數存在——這就是二維反函數定理。

**c. $n$ 維** [▶ 59:20](https://youtu.be/akZSi4ykZhc?t=3560)：$y_i=f_i(x_1,\dots,x_n)$，$i=1,\dots,n$，簡寫 $\mathbf y=\mathbf f(\mathbf x)$。問 $\mathbf x$ 能否局部寫成 $\mathbf g(\mathbf y)$。 [▶ 1:01:05](https://youtu.be/akZSi4ykZhc?t=3665)

---

## 6. 定理 15-1 反函數定理

[▶ 1:02:42](https://youtu.be/akZSi4ykZhc?t=3762)

**定理 15-1（The Inverse Function Theorem）**：$E\subset\mathbb R^n$ 開集，$\mathbf f=(f_1,\dots,f_n)\in C^1(E)$，$\mathbf a\in E$，$\mathbf b=\mathbf f(\mathbf a)$。若 Jacobian
$$
J_{\mathbf f}(\mathbf a)=\begin{vmatrix}D_1f_1&D_2f_1&\cdots&D_nf_1\\D_1f_2&D_2f_2&\cdots&D_nf_2\\\vdots&&&\vdots\\D_1f_n&D_2f_n&\cdots&D_nf_n\end{vmatrix}(\mathbf a)\ne0,\qquad D_kf_i=\frac{\partial f_i}{\partial x_k},
$$
則
1. 存在 $\mathbf a$ 的鄰域 $U$、$\mathbf b$ 的鄰域 $V$，使 $\mathbf f:U\to V$ 是 1-1、onto；所以有 $\mathbf g:V\to U$，$\mathbf g(\mathbf f(\mathbf x))=\mathbf x$。 [▶ 1:04:21](https://youtu.be/akZSi4ykZhc?t=3861)
2. $\mathbf g\in C^1(V)$——原來是 $C^1$，解出的也是 $C^1$。 [▶ 1:05:58](https://youtu.be/akZSi4ykZhc?t=3958)

簡單講：Jacobian 不等於 0，反函數就局部存在，而且也是 $C^1$。 [▶ 1:07:47](https://youtu.be/akZSi4ykZhc?t=4067)

【講義補充】「歷史的回憶」：老師讀大學時，"State and prove the Inverse Function Theorem" 是一再被考的期中考題；宿舍有人清晨五點起來默寫 Apostol。講義也提到 Nijenhuis 在 American Mathematical Monthly 提出的收縮映射證法，可參考 Rudin 第三版 pp.221–223、Cooper《Working Analysis》pp.347–351；這裡用的是古典的 Cramer's rule + compact 上取最大最小值的方法。

---

## 7. 證明（一）：在小球上 1-1

[▶ 1:08:56](https://youtu.be/akZSi4ykZhc?t=4136)

**步驟 1：把變數放寬到 $\mathbb R^{n^2}$** [▶ 1:09:29](https://youtu.be/akZSi4ykZhc?t=4169)

$n\times n$ 行列式是 $n^2$ 個元素 $c_{ij}$ 的多項式，所以是連續的。定義（每一列在**不同的點**取值）：
$$
A(P_1,\dots,P_n)=\begin{vmatrix}D_1f_1(P_1)&\cdots&D_nf_1(P_1)\\D_1f_2(P_2)&\cdots&D_nf_2(P_2)\\\vdots&&\vdots\\D_1f_n(P_n)&\cdots&D_nf_n(P_n)\end{vmatrix},\qquad P_i\in E .
$$
$D_kf_i$ 連續 ⇒ $A$ 在 $E\times\cdots\times E$ 上連續；$A(\mathbf a,\dots,\mathbf a)=J_{\mathbf f}(\mathbf a)\ne0$ ⇒ 存在 $\delta>0$，使 $A(P_1,\dots,P_n)\ne0$ 對所有 $P_i\in B_\delta(\mathbf a)$。 [▶ 1:13:19](https://youtu.be/akZSi4ykZhc?t=4399)

【口頭】為什麼要把變數增加到 $n^2$ 維？等一下就知道——這也是經過嘗試失敗以後才知道的。 [▶ 1:16:52](https://youtu.be/akZSi4ykZhc?t=4612)

**步驟 2：$S=\overline{B_{\delta/2}(\mathbf a)}$，$\mathbf f$ 在 $S$ 上 1-1** [▶ 1:14:55](https://youtu.be/akZSi4ykZhc?t=4495)

取 closure 讓它 compact：compact 上連續函數有最大最小值。【口頭】講 compact 時說過，沒有 compact 就取不到最大值、最小值，下面就沒辦法談。 [▶ 1:15:58](https://youtu.be/akZSi4ykZhc?t=4558)

設 $\mathbf x,\mathbf x'\in S$，$\mathbf f(\mathbf x)=\mathbf f(\mathbf x')$。$S$ 是 convex，對每個 $f_i$ 用均值定理：存在 $P_i$ 在 $\mathbf x,\mathbf x'$ 連線上， [▶ 1:18:29](https://youtu.be/akZSi4ykZhc?t=4709)
$$
0=f_i(\mathbf x)-f_i(\mathbf x')=\nabla f_i(P_i)\cdot(\mathbf x-\mathbf x'),\qquad i=1,\dots,n .
$$
這是關於 $\mathbf x-\mathbf x'$ 的 $n$ 條**齊次線性方程組**，係數行列式正是 $A(P_1,\dots,P_n)\ne0$（$P_i\in B_\delta(\mathbf a)$）⇒ 只有零解 ⇒ $\mathbf x=\mathbf x'$。 [▶ 1:20:14](https://youtu.be/akZSi4ykZhc?t=4814)

【口頭】這就是為什麼要放到 $n^2$ 維：不同的 $f_i$ 給出不同的中間點 $P_i$，如果只看 $J_{\mathbf f}$ 在一點的值就處理不了。 [▶ 1:21:15](https://youtu.be/akZSi4ykZhc?t=4875)

---

## 8. 證明的後續步驟（預告）

[▶ 1:23:30](https://youtu.be/akZSi4ykZhc?t=5010)

**要排除的情形**：$\mathbf f$ 在 $S$ 上 1-1，但 $\mathbf b=\mathbf f(\mathbf a)$ 會不會在 $\mathbf f(S)$ 的邊界上？像一個邊界固定的橡皮圓盤，把裡面一點拉出去，邊界映到邊界，但內部某點 $x_0$ 跑到 range 的邊界 $y_0$。 [▶ 1:24:31](https://youtu.be/akZSi4ykZhc?t=5071) 當然不會發生，但要證明。 [▶ 1:26:45](https://youtu.be/akZSi4ykZhc?t=5205)

【口頭】很多同學反應讀反函數定理「霧煞煞」（台語，搞不清楚），不知道為什麼要這樣做；關鍵就是要證 $\mathbf b$ 在 $\mathbf f(S)$ 的 interior。 [▶ 1:26:45](https://youtu.be/akZSi4ykZhc?t=5205)

- **步驟 4**：$\mathbf b\in\operatorname{int}\mathbf f(S)$——下次做。 [▶ 1:29:24](https://youtu.be/akZSi4ykZhc?t=5364)
- **步驟 5**：有了 4，取球 $V\subset\mathbf f(S)$，$U=\mathbf f^{-1}(V)\cap S$，$\mathbf f:U\to V$ 1-1、onto，$\mathbf g=\mathbf f^{-1}$。 [▶ 1:30:35](https://youtu.be/akZSi4ykZhc?t=5435)
- **$\mathbf g$ 連續** [▶ 1:31:42](https://youtu.be/akZSi4ykZhc?t=5502)：$K\subset S$ 閉 ⇒ $K$ compact（compact 裡的閉集）⇒ $\mathbf f(K)$ compact ⇒ 閉。即 $\mathbf g$ 的「閉集的逆像是閉集」⇒ $\mathbf g$ 連續。這又是一開始取 closure 的理由。 [▶ 1:32:44](https://youtu.be/akZSi4ykZhc?t=5564)
- **$\mathbf g\in C^1$**：要用線性代數做些工作，下次再講。 [▶ 1:33:44](https://youtu.be/akZSi4ykZhc?t=5624)

【口頭】[▶ 1:33:14](https://youtu.be/akZSi4ykZhc?t=5594) 這是經典的證明，不是誰一下子弄出來的，是經過許多人努力的結果；取 closure 是「妙招」。

---

## 9. 一頁速查表

- **$\int_0^\infty\frac{\sin xt}{t(t^2+1)}dt=\frac\pi2(1-e^{-x})$**：一次微分可控、二次微分靠均勻收斂；$\varphi''=\varphi-\frac\pi2$（關鍵：$\frac{-t}{t^2+1}=\frac1{t(t^2+1)}-\frac1t$）；常數由 $\varphi(0^+)=0$、$\varphi'(0^+)=\frac\pi2$（DCT）定。
- **Leibniz rule**：$\frac d{dx}\int_{a(x)}^{b(x)}f=\int_a^bf_x+f(x,b)b'-f(x,a)a'$。關鍵：$F(x,y,z)=\int_y^zf$ 加 chain rule。
- **反例** $\frac{x^3}{y^2}e^{-x^2/y}$：沿 $y=x^2$ 爆掉，$f$ 不連續 ⇒ $\varphi'(0)=1\ne0=\int f_x(0,y)$。
- **偏導數 ≠ 平滑**：$f(x,y)=\chi_{\mathbb Q}(y)$，$f_x\equiv0$ 但 $f$ 處處不連續。
- **定理 15-1**：$\mathbf f\in C^1$，$J_{\mathbf f}(\mathbf a)\ne0$ ⇒ 局部 1-1 onto，反函數 $C^1$。
- **證明關鍵**：$A(P_1,\dots,P_n)$（各列不同點）連續且在 $\mathbf a$ 非零 ⇒ 小球上非零；均值定理 ⇒ $\nabla f_i(P_i)\cdot(\mathbf x-\mathbf x')=0$ 齊次方程組只有零解 ⇒ 1-1；closure 給 compact ⇒ 反函數連續。

---

## 10. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 反函數定理步驟 4（$\mathbf b$ 在 interior）、$\mathbf g\in C^1$ | 第 61 集 |
| 隱函數定理 | 第 62–63 集 |
| 隱函數定理的應用 | 第 64 集 |

---

## 附：本集一句話總結

> **用兩次積分號下微分把 $\int\frac{\sin xt}{t(t^2+1)}$ 化成 ODE 求出 $\frac\pi2(1-e^{-x})$，補上 Leibniz rule 和「$f$ 不連續則定理失效」的反例後，進入第十五章：Jacobian $\ne0$ ⇒ 局部反函數存在且 $C^1$；古典證法先把 Jacobian 推廣成各列在不同點取值的 $A(P_1,\dots,P_n)$，用均值定理和齊次方程組證 1-1，取 closure 讓一切 compact。**

---

## ⚠️ 待確認清單

1. [▶ 07:25](https://youtu.be/akZSi4ykZhc?t=445) 講義 §14.3 例 2 的 ODE 符號（$\varphi''-\varphi=\frac\pi2$、特解 $-\frac\pi2$）依代數應為 $-\frac\pi2$、特解 $+\frac\pi2$；老師 [▶ 19:56](https://youtu.be/akZSi4ykZhc?t=1196) 當場改了一個符號，但字幕看不清。
2. [▶ 00:00](https://youtu.be/akZSi4ykZhc?t=0)–[▶ 22:08](https://youtu.be/akZSi4ykZhc?t=1328) 字幕嚴重損壞，§1 依講義重建；口頭內容（例如老師是否另有說明）無法確認。
3. 上課日期：逐字稿和講義都沒寫。

---

*筆記依據陳金次教授「高等微積分」單元 60 錄影逐字稿（whisper large-v3-turbo，1:34:45）與講義 `58_講義_微分與積分的變換 (可控型)(1).pdf`、`62_講義_隱函數定理(1).pdf` 整理。*
