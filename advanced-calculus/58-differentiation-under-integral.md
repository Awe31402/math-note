---
course: 高等微積分（臺大數學系，101 學年度）
episode: 58
lecture: 單元 58
date: 待補
video: https://youtu.be/YJAzYk4AasU
notes: 講義 `54_講義_函數列(1).pdf` §13.7 Arzela–Ascoli 證二的修正、一致連續的例子；`58_講義_微分與積分的變換 (可控型)(1).pdf`（第十四章）§14.1 定理 14-1、§14.2 瑕積分－可控型（定理 14-2）、例 2 ∫₀^∞ sin t / t dt 的 Laplace transform 求法
---

# 第 58 集 · 單元 58：積分號下微分（可控型） [▶ 影片](https://youtu.be/YJAzYk4AasU)

← 上一集：[57](57-arzela-ascoli-theorem.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[59](59-uniform-convergence-improper-integrals.md) →

> **課程**：高等微積分（Advanced Calculus），臺大數學系，NTU OCW 101 學年度 — 第 58 集
> **講者**：陳金次教授
> **來源**：YouTube 錄影逐字稿（1:58:21，whisper large-v3-turbo）＋ 講義 `54_講義_函數列(1).pdf` §13.7、`58_講義_微分與積分的變換 (可控型)(1).pdf` §14.1–14.2
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【Q&A】` 學生提問與回答
> - `【課堂討論】` 講者問、學生答
> - `【講義補充】` 講義有、課堂沒講
> - `⚠️ 逐字稿缺字` 字幕聽錯；寫出原字幕和修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：「uniformly bounded」聽成「一綠紅綠棒的／Union Mound」，「equicontinuous」聽成「equicontinearity／Iquicontinue／EQCONNININI」，「countable dense subset」照用，「Bolzano–Weierstrass」聽成「Bosano-Westers／Mosanna-Wessler／Borzona-Wearsus」，「Arzelà–Ascoli」聽成「阿吉拉斯科里／Achila-Skoli／Archida Ascordi／Aziracos-Ascolid」，「迎龍法」聽成「螢龍法」，「metric space」聽成「matric space／Magic Space」，「微分」聽成「維芬／微婚／微溫」，「積分」聽成「積婚／季溫／激氛」，「mean value theorem」聽成「mean-variate theorem」，「$\xi$」聽成「可惜／Cxy」，「瑕積分」聽成「遐積分／俠基因／轄軍」，「improper integral」聽成「in-purple-in-lue」，「Lebesgue dominated convergence」聽成「the backdominant composition／Level Dommel composition」，「複變函數」聽成「十遍檀數／負片藍術／負邊藍柱」，「Cauchy 積分定理」聽成「科學 西文定理」，「Gauss–Bonnet」聽成「GOSMA內定理」，「微積分基本定理」聽成「微君基本定理／維晶基本理」，「留數定理（residue）」聽成「流速定理／residution」，「Laplace transform」聽成「Laplace算數」，「integrate by parts」照用，「arctan」聽成「Octane／Octanon」，「Apostol」聽成「阿波斯」，「杜鵑花」聽成「杜鑑花」。逐字稿中「字幕提供」「谢谢观看」「字幕志愿者 杨茜茜」是字幕雜訊，略去。以下一律用正確的字。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. Arzelà–Ascoli 證二的補正](#1-arzelàascoli-證二的補正)
- [2. 推廣到 compact metric space](#2-推廣到-compact-metric-space)
- [3. 什麼樣的函數族一致連續](#3-什麼樣的函數族一致連續)
- [4. 定理 14-1：有界閉區域上的積分號下微分](#4-定理-14-1有界閉區域上的積分號下微分)
- [5. 【口頭】每門學問的天字第一號定理](#5-口頭每門學問的天字第一號定理)
- [6. 定理 14-2：瑕積分（可控型）](#6-定理-14-2瑕積分可控型)
- [7. 例：∫₀^∞ sin t / t dt = π/2](#7-例-sin-t--t-dt--π2)
- [8. 三個要說明的問題](#8-三個要說明的問題)
- [9. 一頁速查表](#9-一頁速查表)
- [10. 與後續集數的連結](#10-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 講義 |
|---|---|---|
| A-A 證二補正 | [▶ 00:00](https://youtu.be/YJAzYk4AasU?t=0) | §13.7 證二 |
| 推廣 | [▶ 25:07](https://youtu.be/YJAzYk4AasU?t=1507) | 定理 13-11 |
| 一致連續例子 | [▶ 34:56](https://youtu.be/YJAzYk4AasU?t=2096) | §13.7 例 1–2 |
| 定理 14-1 | [▶ 42:36](https://youtu.be/YJAzYk4AasU?t=2556) | §14.1 |
| 定理 14-2 | [▶ 55:24](https://youtu.be/YJAzYk4AasU?t=3324) | §14.2 |
| $\int\frac{\sin t}t$ | [▶ 1:18:48](https://youtu.be/YJAzYk4AasU?t=4728) | §14.2 例 2 |
| 三個問題 | [▶ 1:35:19](https://youtu.be/YJAzYk4AasU?t=5719) | — |

---

## 1. Arzelà–Ascoli 證二的補正

[▶ 00:00](https://youtu.be/YJAzYk4AasU?t=0)

【口頭】上次時間緊迫講得倉促，再稍微提一下。

重點：$[a,b]$ 有 **countable dense subset**（有理點 $r_1,r_2,\dots$）。B-W + 對角線得 $g_k=f_{k,k}$，在每個 $r_j$ 上收斂。 [▶ 02:04](https://youtu.be/YJAzYk4AasU?t=124)

**一個錯誤的寫法** [▶ 07:27](https://youtu.be/YJAzYk4AasU?t=447)：對任意 $x$，選一個靠近它的 $r_j$，
$$
|g_m(x)-g_n(x)|\le|g_m(x)-g_m(r_j)|+|g_m(r_j)-g_n(r_j)|+|g_n(r_j)-g_n(x)| .
$$
第 1、3 項 $<\frac\varepsilon3$（equicontinuity），第 2 項在 $m,n$ 夠大時 $<\frac\varepsilon3$。好像證出來了？

【課堂討論】[▶ 10:10](https://youtu.be/YJAzYk4AasU?t=610) 老師問為什麼沒證出來。學生：那個 $N$ 只對那個 $r_j$ 有用。老師：「你滿有 feeling 的」——不同的 $x$ 用不同的 $r_j$，$N$ 隨 $r_j$ 變，所以 $N$ 其實依賴 $x$，怎麼可能是 uniform。 [▶ 10:43](https://youtu.be/YJAzYk4AasU?t=643)

**修正** [▶ 13:12](https://youtu.be/YJAzYk4AasU?t=792)：用 equicontinuity 的 $\delta$，$\{(r_j-\delta,r_j+\delta)\}$ 是 $[a,b]$ 的 open cover；compact ⇒ 有限個 $r_{j_1},\dots,r_{j_L}$ 就蓋住。在這有限個點上各取一個 $N_i$，取最大的 $N$，第 2 項就和 $x$ 無關。 [▶ 16:40](https://youtu.be/YJAzYk4AasU?t=1000) 於是 $|g_m(x)-g_n(x)|<\varepsilon$ $\forall x$，$m,n>N$。 [▶ 23:20](https://youtu.be/YJAzYk4AasU?t=1400)

---

## 2. 推廣到 compact metric space

[▶ 25:07](https://youtu.be/YJAzYk4AasU?t=1507)

【口頭】迎龍法要畫框框，用到太強的 $\mathbb R^n$ 性質，在 metric space 畫不出來；有理點的方法只要空間有 countable dense subset，就能推廣。 [▶ 25:37](https://youtu.be/YJAzYk4AasU?t=1537)

**推廣**：

- $K\subset\mathbb R^n$ compact，$\{f_n\}\subset C(K)$ uniformly bounded、equicontinuous ⇒ 有均勻收斂子序列。 [▶ 26:07](https://youtu.be/YJAzYk4AasU?t=1567)
- $X$ compact metric space，$\{f_n\}\subset C(X)$（$f:X\to\mathbb R$）同樣成立。 [▶ 28:21](https://youtu.be/YJAzYk4AasU?t=1701)

**compact metric space 有 countable dense subset**（習題）[▶ 30:32](https://youtu.be/YJAzYk4AasU?t=1832)：取 $\varepsilon_n\to0$，每個 $\varepsilon_n$ 用半徑 $\varepsilon_n$ 的球蓋住 $X$，compact ⇒ 有限個球心；可數個有限集的聯集仍可數，而且稠密。值域在 $\mathbb R$ 所以 B-W 可用，對角線照抄。 [▶ 32:42](https://youtu.be/YJAzYk4AasU?t=1962)

【口頭】[▶ 33:46](https://youtu.be/YJAzYk4AasU?t=2026) 要掌握 Arzelà–Ascoli 的精神：在 countable dense subset 上用 B-W 取對角線；equicontinuity 保證推到整個空間是均勻的；處理方法是先用 $(r_j-\delta,r_j+\delta)$ 蓋住、化成有限。

---

## 3. 什麼樣的函數族一致連續

[▶ 34:56](https://youtu.be/YJAzYk4AasU?t=2096)

【口頭】振盪很厲害的（像 $\sin nx$）、導數很陡的，大概都不行——越陡 $\delta$ 越小。通常跟導數有關。

1. **$|f_n'|\le M$** [▶ 35:32](https://youtu.be/YJAzYk4AasU?t=2132)：均值定理 $|f_n(x)-f_n(y)|=|f_n'(z)||x-y|\le M|x-y|$，取 $\delta=\frac\varepsilon M$。「這裡面沒有性情很兇暴的。」 [▶ 37:10](https://youtu.be/YJAzYk4AasU?t=2230)
2. **$\int_a^bf_n'^2\le M$** [▶ 37:40](https://youtu.be/YJAzYk4AasU?t=2260)：微積分基本定理 + Cauchy 不等式：
$$
|f_n(x)-f_n(y)|=\left|\int_y^xf_n'\right|\le\left(\int_y^x1^2\right)^{1/2}\left(\int_y^xf_n'^2\right)^{1/2}\le\sqrt M\,|x-y|^{1/2},
$$
   取 $\delta=\frac{\varepsilon^2}M$。 [▶ 40:56](https://youtu.be/YJAzYk4AasU?t=2456)

【口頭】還有別的條件放在習題裡。Arzelà–Ascoli 在現代分析裡很重要，尤其解常微分、偏微分方程。 [▶ 42:36](https://youtu.be/YJAzYk4AasU?t=2556)

---

## 4. 定理 14-1：有界閉區域上的積分號下微分

[▶ 42:36](https://youtu.be/YJAzYk4AasU?t=2556)

$f$ 在 $[a,b]\times[c,d]$ 上連續，$\varphi(x)=\int_c^df(x,y)\,dy$。可以把 $\frac{d}{dx}$ 搬進去變成偏導嗎？ [▶ 43:38](https://youtu.be/YJAzYk4AasU?t=2618)

當然不能亂做：只有 $f$ 連續太弱；搬進去後 $\int f_x\,dy$ 存不存在都成問題。至少要假設 $f_x$ 連續。 [▶ 45:26](https://youtu.be/YJAzYk4AasU?t=2726)

**定理 14-1**：$f$、$f_x$ 在 $[a,b]\times[c,d]$ 上連續 ⇒
$$
\frac{d}{dx}\int_c^df(x,y)\,dy=\int_c^d\frac{\partial f}{\partial x}(x,y)\,dy .
$$

**證明** [▶ 46:35](https://youtu.be/YJAzYk4AasU?t=2795)：

1. 均值定理（對每個 $y$）：
$$
\frac{\varphi(x+\Delta x)-\varphi(x)}{\Delta x}=\int_c^d\frac{f(x+\Delta x,y)-f(x,y)}{\Delta x}\,dy=\int_c^df_x(\xi,y)\,dy,
$$
$\xi=\xi(y)$ 介於 $x$、$x+\Delta x$ 之間。 [▶ 47:47](https://youtu.be/YJAzYk4AasU?t=2867)
2. $$\left|\frac{\varphi(x+\Delta x)-\varphi(x)}{\Delta x}-\int_c^df_x(x,y)\,dy\right|\le\int_c^d|f_x(\xi,y)-f_x(x,y)|\,dy .$$ [▶ 49:29](https://youtu.be/YJAzYk4AasU?t=2969)
3. 希望在這裡：$f_x$ 在 compact 集上連續 ⇒ 均勻連續。給 $\varepsilon$，存在 $\delta$，兩點距離 $<\delta$ ⇒ $|f_x(\cdot)-f_x(\cdot)|<\frac\varepsilon{d-c}$。 [▶ 51:10](https://youtu.be/YJAzYk4AasU?t=3070)
4. $|\Delta x|<\delta$ ⇒ $|(\xi,y)-(x,y)|<\delta$ ⇒ 上式 $<\varepsilon$。 [▶ 53:19](https://youtu.be/YJAzYk4AasU?t=3199)

【講義補充】$f$ 的連續性不可廢：$f(x,y)=\varphi(y)$（Dirichlet 函數），$f_x\equiv0$ 連續，但 $f$ 不能 Riemann 積分。講義還有例 1（$\frac{\sin xt}t$）、例 2 Leibniz rule、例 3（$f_x$ 不連續時定理在 $x=0$ 失效）。

---

## 5. 【口頭】每門學問的天字第一號定理

[▶ 58:40](https://youtu.be/YJAzYk4AasU?t=3520)

【口頭】讀完書要問：這裡面最重要的是什麼？精要在哪裡？問了就知道脈絡。複變函數的天字第一號定理是 Cauchy 定理；微分幾何要把 Gauss–Bonnet 搞清楚才算修過；實變函數是 dominated／monotone convergence theorem。高等微積分很難說哪個最重要，但微積分基本定理是近代數學之母——上學期前兩個月就是在打通這個「任督二脈」，從實數完備性一路貫通到微積分基本定理；能把它講給別人聽，高等微積分就頭腦清楚地修過了。 [▶ 59:43](https://youtu.be/YJAzYk4AasU?t=3583)

【口頭】[▶ 1:00:48](https://youtu.be/YJAzYk4AasU?t=3648) 有大一同學問大二同學什麼是高等微積分，回答是「就是 $\varepsilon$-$\delta$」——就像說台大校園就是椰子樹，沒錯，但不夠深入；台大有它的歷史、人文、自然環境。

---

## 6. 定理 14-2：瑕積分（可控型）

[▶ 55:24](https://youtu.be/YJAzYk4AasU?t=3324)

$f$ 在 $[a,b]\times[0,\infty)$ 上連續，$\varphi(x)=\int_0^\infty f(x,y)\,dy$，可以微分進去嗎？剛才用到 compact ⇒ $f_x$ 均勻連續；現在沒有 compact 了，怎麼辦？ [▶ 56:38](https://youtu.be/YJAzYk4AasU?t=3398)

【課堂討論】[▶ 57:39](https://youtu.be/YJAzYk4AasU?t=3459) 老師問什麼條件可以保證。學生答：$f_x$ 連續、瑕積分存在。老師：還不夠，要想 Lebesgue 的 dominated convergence theorem。

**Dominated convergence theorem**（拿來用，不要客氣）[▶ 1:02:36](https://youtu.be/YJAzYk4AasU?t=3756)：$f_n\to f$ almost everywhere，$|f_n|\le g$，$\int g<\infty$ ⇒ $\lim\int f_n=\int f$。【口頭】pass limit 是數學的核心問題，微分也是 pass limit。 [▶ 1:03:41](https://youtu.be/YJAzYk4AasU?t=3821)

套用：差商 $\frac{f(x+\Delta x,y)-f(x,y)}{\Delta x}=f_x(\xi,y)$ 相當於 $f_n$，只要被一個可積函數控制就行。 [▶ 1:07:07](https://youtu.be/YJAzYk4AasU?t=4027)

**定理 14-2**：$f$、$f_x$ 在 $[a,b]\times[0,\infty)$ 上連續，存在 $g$ 使 [▶ 1:08:08](https://youtu.be/YJAzYk4AasU?t=4088)
$$
|f_x(x,y)|\le g(y)\ \ \forall x\in[a,b],\qquad\int_0^\infty g(y)\,dy<\infty
$$
⇒ $\varphi'(x)=\int_0^\infty f_x(x,y)\,dy$。

**證明（不用 Lebesgue，直接證）** [▶ 1:09:48](https://youtu.be/YJAzYk4AasU?t=4188)：截成 $[0,N]$ 和 $[N,\infty)$：
$$
\left|\frac{\Delta\varphi}{\Delta x}-\int_0^\infty f_x\right|\le\underbrace{\int_0^N|f_x(\xi,y)-f_x(x,y)|\,dy}_{(1)}+\underbrace{\int_N^\infty|f_x(\xi,y)|\,dy}_{(2)}+\underbrace{\int_N^\infty|f_x(x,y)|\,dy}_{(3)} .
$$
1. (2)、(3) $\le\int_N^\infty g$；$\int g$ 收斂 ⇒ 取 $N$ 使尾巴 $<\frac\varepsilon3$。兩個尾巴被控制住了。 [▶ 1:13:53](https://youtu.be/YJAzYk4AasU?t=4433)
2. $N$ 固定後，$f_x$ 在 compact 的 $[a,b]\times[0,N]$ 上均勻連續，和定理 14-1 一樣 ⇒ (1) $<\frac\varepsilon3$（$|\Delta x|$ 夠小）。 [▶ 1:15:36](https://youtu.be/YJAzYk4AasU?t=4536)

> ⚠️ 逐字稿缺字：[▶ 1:16:43](https://youtu.be/YJAzYk4AasU?t=4603) 字幕說 $|f_x(\cdot)-f_x(\cdot)|$ 要小於「$\frac1{d-c}$ 乘 $\frac\varepsilon3$」，這裡積分區間是 $[0,N]$，應為 $\frac{\varepsilon}{3N}$。

【講義補充】瑕積分不一定要 $[0,\infty)$，$(-\infty,\infty)$、$[a,b)$ 等都可以，只要有可積的控制函數。

---

## 7. 例：∫₀^∞ sin t / t dt = π/2

[▶ 1:18:48](https://youtu.be/YJAzYk4AasU?t=4728)

【口頭】習題證過這個瑕積分收斂，之前也假設它是 $\frac\pi2$ 算了一些例子。它是歷史上有名的瑕積分，求值方法很多；複變用留數定理，以前一週五小時時會一起講，現在只用剛才的定理，化成微分方程來解——很傳統、很典型的解法。 [▶ 1:19:31](https://youtu.be/YJAzYk4AasU?t=4771)

**Laplace transform** [▶ 1:20:38](https://youtu.be/YJAzYk4AasU?t=4838)：令
$$
\varphi(x)=\int_0^\infty e^{-xt}\frac{\sin t}t\,dt,\qquad x\ge0 .
$$

1. **大膽微分進去**（問題一：為什麼可以？）[▶ 1:22:19](https://youtu.be/YJAzYk4AasU?t=4939)：$t$ 被消掉，
$$
\varphi'(x)=-\int_0^\infty e^{-xt}\sin t\,dt .
$$
2. **分部積分兩次會還原**（微積分學過）[▶ 1:23:58](https://youtu.be/YJAzYk4AasU?t=5038)：$\int_0^\infty e^{-xt}\sin t\,dt=1-x^2\int_0^\infty e^{-xt}\sin t\,dt$，所以
$$
\int_0^\infty e^{-xt}\sin t\,dt=\frac1{1+x^2},\qquad\varphi'(x)=-\frac1{1+x^2}.
$$
[▶ 1:30:43](https://youtu.be/YJAzYk4AasU?t=5443)
3. $\varphi(x)=-\tan^{-1}x+C$。 [▶ 1:31:17](https://youtu.be/YJAzYk4AasU?t=5477)
4. 令 $x\to\infty$（問題二：為什麼 $\varphi\to0$？）：$0=-\frac\pi2+C$，$C=\frac\pi2$。 [▶ 1:32:18](https://youtu.be/YJAzYk4AasU?t=5538)
5. $\varphi(x)=\frac\pi2-\tan^{-1}x$。令 $x=0$（問題三：為什麼可以代 0？）：
$$
\int_0^\infty\frac{\sin t}t\,dt=\varphi(0)=\frac\pi2 .
$$
[▶ 1:34:05](https://youtu.be/YJAzYk4AasU?t=5645)

> ⚠️ 逐字稿缺字：[▶ 1:26:09](https://youtu.be/YJAzYk4AasU?t=5169)–[▶ 1:29:37](https://youtu.be/YJAzYk4AasU?t=5377) 分部積分過程中老師漏了負號和 $x$，學生提醒後更正（「真幸運」）；上面是整理後的結果。

---

## 8. 三個要說明的問題

[▶ 1:35:19](https://youtu.be/YJAzYk4AasU?t=5719)

【口頭】很大膽地做，答案看起來求出來了；但要說明三件事。前兩個好處理，第三個比較麻煩。 [▶ 1:35:49](https://youtu.be/YJAzYk4AasU?t=5749)

**問題一：微分號為什麼可以搬進去** [▶ 1:37:08](https://youtu.be/YJAzYk4AasU?t=5828)：$\left|\frac{\partial}{\partial x}\left(e^{-xt}\frac{\sin t}t\right)\right|=|e^{-xt}\sin t|\le e^{-xt}$，而 $\int_0^\infty e^{-xt}\,dt=\frac1x<\infty$（$x>0$）。由定理 14-2 可以。 [▶ 1:38:11](https://youtu.be/YJAzYk4AasU?t=5891)

> ⚠️ 待確認：以下**不是逐字稿內容**，是依定理 14-2 的條件推論的：定理要求控制函數 $g$ 與 $x$ 無關，所以應在 $x\ge a>0$ 上取 $g(t)=e^{-at}$；因 $a>0$ 任意，對所有 $x>0$ 成立。逐字稿只寫 $\int e^{-xt}=\frac1x$。

**問題二：$x\to\infty$ 時 $\varphi\to0$** [▶ 1:40:09](https://youtu.be/YJAzYk4AasU?t=6009)：$\left|\frac{\sin t}t\right|\le1$ ⇒ $|\varphi(x)|\le\int_0^\infty e^{-xt}\,dt=\frac1x\to0$。 [▶ 1:41:37](https://youtu.be/YJAzYk4AasU?t=6097)

**問題三：$\varphi$ 在 $x=0$ 連續（右連續）** [▶ 1:42:14](https://youtu.be/YJAzYk4AasU?t=6134)：【口頭】這蠻難的，不少課本在這裡語焉不詳。

1. 分段：$N$ 待定， [▶ 1:45:40](https://youtu.be/YJAzYk4AasU?t=6340)
$$
\varphi(x)-\varphi(0)=\underbrace{\int_0^{N\pi}\left(e^{-xt}-1\right)\frac{\sin t}t\,dt}_{A}+\underbrace{\int_{N\pi}^\infty e^{-xt}\frac{\sin t}t\,dt}_{B}-\underbrace{\int_{N\pi}^\infty\frac{\sin t}t\,dt}_{C}.
$$
2. **$C$**：$\frac{\sin t}t$ 在 $[(n-1)\pi,n\pi]$ 上的面積 $a_n$ 正負交錯、遞減到 0，是收斂的交錯級數（之前講過），尾巴很小。 [▶ 1:47:48](https://youtu.be/YJAzYk4AasU?t=6468)
3. **$B$**：$b_n=\int_{(n-1)\pi}^{n\pi}e^{-xt}\frac{\sin t}t\,dt$，$|b_n|\le a_n$，也是交錯、遞減的級數，尾巴同樣 $\le a_{N+1}$ 很小。 [▶ 1:49:20](https://youtu.be/YJAzYk4AasU?t=6560) 所以存在 $N$ 使 $|B|,|C|<\frac\varepsilon3$（與 $x$ 無關）。 [▶ 1:51:35](https://youtu.be/YJAzYk4AasU?t=6695)
4. **$A$**：剪掉尾巴就變成 compact 集。$h(x,t)=e^{-xt}\frac{\sin t}t$（$t=0$ 時為 1）在 $[0,\pi]\times[0,N\pi]$ 上連續 ⇒ 均勻連續：$|x|<\delta$ ⇒ $|h(x,t)-h(0,t)|<\frac\varepsilon{3N\pi}$ ⇒ $|A|<\frac\varepsilon3$。 [▶ 1:52:40](https://youtu.be/YJAzYk4AasU?t=6760)
5. 所以 $|\varphi(x)-\varphi(0)|<\varepsilon$（$0\le x<\delta$），$\varphi$ 在 0 連續，可以代 $x=0$。 [▶ 1:56:58](https://youtu.be/YJAzYk4AasU?t=7018)

【口頭】[▶ 1:57:29](https://youtu.be/YJAzYk4AasU?t=7049) 很多同學在這裡模糊，老師看 Apostol 的書也沒寫清楚；希望大家釐清，這個問題常常會被考。

> ⚠️ 逐字稿缺字：[▶ 1:54:13](https://youtu.be/YJAzYk4AasU?t=6853) 老師把 $h(0,t)$ 寫成 $h(1,0)$，學生提醒後更正（「大概我又缺氧了」）。

---

## 9. 一頁速查表

- **A-A 證二關鍵**：先用 $(r_j\pm\delta)$ 蓋住、取有限個，才能取與 $x$ 無關的 $N$。compact metric space 有 countable dense subset ⇒ 定理推廣。
- **一致連續的充分條件**：$|f_n'|\le M$（$\delta=\varepsilon/M$）；$\int f_n'^2\le M$（$|f_n(x)-f_n(y)|\le\sqrt M|x-y|^{1/2}$）。
- **定理 14-1**：$f,f_x$ 在 $[a,b]\times[c,d]$ 連續 ⇒ $\frac d{dx}\int_c^df=\int_c^df_x$。關鍵：均值定理 + $f_x$ 均勻連續。
- **定理 14-2**：$|f_x(x,y)|\le g(y)$、$\int_0^\infty g<\infty$ ⇒ 可微分進瑕積分。關鍵：尾巴用 $g$ 控制，前段回到 compact。
- **$\int_0^\infty\frac{\sin t}t=\frac\pi2$**：$\varphi(x)=\int_0^\infty e^{-xt}\frac{\sin t}tdt$，$\varphi'=-\frac1{1+x^2}$，$\varphi=\frac\pi2-\tan^{-1}x$；要說明微分可進、$\varphi(\infty)=0$、$\varphi$ 在 0 連續（交錯級數尾巴 + compact 均勻連續）。

---

## 10. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 瑕積分－不可控型（定理 14-3，均勻收斂） | 第 59 集 |
| 積分順序交換、更多例子 | 第 59–61 集 |
| 隱函數定理（第十五章） | 第 62 集起 |

---

## 附：本集一句話總結

> **先補正 Arzelà–Ascoli 證二（一定要先用有限覆蓋才能取與 $x$ 無關的 $N$），再進入第十四章：在 compact 區域上，$f_x$ 連續就能把微分搬進積分；瑕積分則要一個可積的控制函數（dominated convergence 的精神）。用它把 $\int_0^\infty\frac{\sin t}t$ 化成微分方程，得到 $\frac\pi2$——但必須說明微分可進、極限可取、以及 $x=0$ 處的連續性。**

---

## ⚠️ 待確認清單

1. [▶ 1:37:08](https://youtu.be/YJAzYk4AasU?t=5828) 問題一的控制函數應與 $x$ 無關（$x\ge a>0$ 取 $e^{-at}$），逐字稿只寫 $\frac1x$。
2. 上課日期：逐字稿和講義都沒寫。

---

*筆記依據陳金次教授「高等微積分」單元 58 錄影逐字稿（whisper large-v3-turbo，1:58:21）與講義 `54_講義_函數列(1).pdf`、`58_講義_微分與積分的變換 (可控型)(1).pdf` 整理。*
