---
course: 高等微積分（臺大數學系，101 學年度）
episode: 34
lecture: 單元 34
date: 待補
video: https://youtu.be/9lOPuThqV04
notes: 講義 `33_講義_凸函數與不等式(1).pdf`（第九章）§9.2 c. Hölder 不等式（等號、$\ell^p$、$p=1$、連續型、Lebesgue 積分簡介）、d. Minkowski 不等式、e. Jensen 不等式（例 1、2）、§9.3 定理 9.3 廣義均值定理、定理 9.4 L'Hospital $\frac00$ 型 pp. 5–12
---

# 第 34 集 · 單元 34：Minkowski 不等式、Jensen 不等式、廣義均值定理 [▶ 影片](https://youtu.be/9lOPuThqV04)

← 上一集：[33](33-convex-functions-and-inequalities.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[35](35-lhospital-infinity-convolution-perturbation.md) →

> **課程**：高等微積分（Advanced Calculus），臺大數學系，NTU OCW 101 學年度 — 第 34 集
> **講者**：陳金次教授
> **來源**：YouTube 錄影逐字稿（1:33:41，whisper large-v3-turbo；1:13 以後字幕很亂）＋ 講義 `33_講義_凸函數與不等式(1).pdf` pp. 5–12
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【Q&A】` 學生提問與回答
> - `【講義補充】` 講義有、課堂沒講
> - `⚠️ 逐字稿缺字` 字幕聽錯；寫出原字幕和修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：「Hölder」聽成「後條／後座／厚地牙／Hodeo／Hodia／PodeL」，「Minkowski」聽成「明科系／名口／敏科伊斯／minkos」，「Young 不等式」聽成「樣式不等式」，「Jensen 不等式」聽成「千森／堅神／間層／堅持／堅審不等式」，「Lebesgue 積分」聽成「The Beck／Lebeck／Lebecke 積分」，「Riemann 積分」聽成「Riemen／Liemen／Rumann 積分」，「測度」聽成「側度／mature」，「虧和／盈和」聽成「揮合／銀幅」，「定義域」聽成「斗面／左面」，「分割」聽成「哼歌／風歌／糞歌」，「完備性」照原字，「Banach space」照原字，「均值定理」聽成「金字定理／金質定義／均質定理」，「廣義均值定理」聽成「公義G制定／恐慰金質定義」，「Rolle 定理」聽成「弱勢定理／洛斯定理」，「L'Hospital（羅必達）」聽成「羅畢達」，「僑生」聽成「喬聲」。以下一律用正確的字。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 複習：嚴凸與等號](#1-複習嚴凸與等號)
- [2. Hölder 不等式：一般情形的等號、$\ell^p$、$p=1$](#2-hölder-不等式一般情形的等號ellpp1)
- [3. Minkowski 不等式](#3-minkowski-不等式)
- [4. 連續型 Hölder 與 Lebesgue 積分的概念](#4-連續型-hölder-與-lebesgue-積分的概念)
- [5. Jensen 不等式](#5-jensen-不等式)
- [6. 習題 19 的提示](#6-習題-19-的提示)
- [7. Jensen 不等式的證明](#7-jensen-不等式的證明)
- [8. 廣義均值定理與 L'Hospital（$\frac00$ 型）](#8-廣義均值定理與-lhospitalfrac00-型)
- [9. 一頁速查表](#9-一頁速查表)
- [10. 與後續集數的連結](#10-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 講義 |
|---|---|---|
| 複習、Hölder 等號 | [▶ 00:00](https://youtu.be/9lOPuThqV04?t=0) | §9.2 c |
| Minkowski | [▶ 11:15](https://youtu.be/9lOPuThqV04?t=675) | §9.2 d |
| 連續型 Hölder、Lebesgue | [▶ 26:47](https://youtu.be/9lOPuThqV04?t=1607) | §9.2 c(ii) |
| Jensen | [▶ 45:01](https://youtu.be/9lOPuThqV04?t=2701) | §9.2 e |
| 習題 19 提示 | [▶ 47:16](https://youtu.be/9lOPuThqV04?t=2836) | — |
| Jensen 證明 | [▶ 59:47](https://youtu.be/9lOPuThqV04?t=3587) | §9.2 e |
| 廣義均值定理、L'Hospital | [▶ 1:12:38](https://youtu.be/9lOPuThqV04?t=4358) | 定理 9.3、9.4 |

---

## 1. 複習：嚴凸與等號

[▶ 00:00](https://youtu.be/9lOPuThqV04?t=0)

上次寫的凸函數定義要強調：$f((1-t)x_1+tx_2)\le(1-t)f(x_1)+tf(x_2)$，**嚴凸**指等號成立 ⇔ $x_1=x_2$。

【Q&A】[▶ 02:23](https://youtu.be/9lOPuThqV04?t=143) 上次有同學問：等號成立為什麼那麼重要？老師：因為 $-\ln x$ 嚴凸，加權算幾的等號只在所有點都相同時成立；等號條件就是從嚴凸來的。

Young 不等式：$ab\le\frac{a^p}p+\frac{b^q}q$（$a,b\ge0$），等號 ⇔ $a^p=b^q$。 [▶ 02:55](https://youtu.be/9lOPuThqV04?t=175)

---

## 2. Hölder 不等式：一般情形的等號、$\ell^p$、$p=1$

[▶ 03:56](https://youtu.be/9lOPuThqV04?t=236)

$\sum a_ib_i\le\left(\sum a_i^p\right)^{1/p}\left(\sum b_i^q\right)^{1/q}$。上次先證單位向量（$\|a\|_p=\|b\|_q=1$），等號 ⇔ $a_i^p=b_i^q$。

**一般情形** [▶ 05:36](https://youtu.be/9lOPuThqV04?t=336)：除以範數變成單位向量：
$$
\sum\frac{a_i}{\|a\|_p}\cdot\frac{b_i}{\|b\|_q}\le1 .
$$
等號 ⇔ $\left(\frac{a_i}{\|a\|_p}\right)^p=\left(\frac{b_i}{\|b\|_q}\right)^q$，即 [▶ 07:28](https://youtu.be/9lOPuThqV04?t=448)
$$
\frac{a_i^p}{b_i^q}=\frac{\|a\|_p^p}{\|b\|_q^q}=\text{常數},\qquad i=1,\dots,n .
$$

**$\ell^p$ 空間** [▶ 08:34](https://youtu.be/9lOPuThqV04?t=514)：$a=(a_1,a_2,\dots)$，$\|a\|_p=\left(\sum_{i=1}^\infty|a_i|^p\right)^{1/p}$。若 $a\in\ell^p$、$b\in\ell^q$，$\frac1p+\frac1q=1$，有限維的不等式令 $n\to\infty$（pass limit）：
$$
\sum_{i=1}^\infty|a_ib_i|\le\|a\|_p\|b\|_q .
$$
（這時要取絕對值。）

**$p=1$** [▶ 19:59](https://youtu.be/9lOPuThqV04?t=1199)：$q=\infty$，$\|b\|_\infty=\max|b_i|$（無窮維是 $\sup$）。
$$
\sum|a_ib_i|\le\|b\|_\infty\sum|a_i|=\|a\|_1\|b\|_\infty .
$$
所以 Hölder 對 $p=1$ 也成立。 [▶ 22:09](https://youtu.be/9lOPuThqV04?t=1329)

---

## 3. Minkowski 不等式

[▶ 11:15](https://youtu.be/9lOPuThqV04?t=675)

**Minkowski 不等式**：$p\ge1$，
$$
\|a+b\|_p\le\|a\|_p+\|b\|_p,
$$
即 $p$-norm 滿足三角不等式。等號 ⇔ $b=\lambda a$，$\lambda>0$。 [▶ 24:15](https://youtu.be/9lOPuThqV04?t=1455)

**證明（$p>1$）** [▶ 12:15](https://youtu.be/9lOPuThqV04?t=735)：

1. 拿出一個 $|a_i+b_i|$，用三角不等式：
$$
\|a+b\|_p^p=\sum|a_i+b_i|^{p-1}|a_i+b_i|\le\sum|a_i+b_i|^{p-1}|a_i|+\sum|a_i+b_i|^{p-1}|b_i| .
$$
2. 每一項用 Hölder（$|a_i|$ 用 $p$，$|a_i+b_i|^{p-1}$ 用 $q$）： [▶ 14:16](https://youtu.be/9lOPuThqV04?t=856)
$$
\le\left(\sum|a_i|^p\right)^{1/p}\left(\sum|a_i+b_i|^{(p-1)q}\right)^{1/q}+\left(\sum|b_i|^p\right)^{1/p}\left(\sum|a_i+b_i|^{(p-1)q}\right)^{1/q}.
$$
3. $\frac1p+\frac1q=1$ ⇒ $pq=p+q$ ⇒ $(p-1)q=p$。 [▶ 15:51](https://youtu.be/9lOPuThqV04?t=951) 所以
$$
\|a+b\|_p^p\le\left(\|a\|_p+\|b\|_p\right)\left(\sum|a_i+b_i|^p\right)^{1/q}=\left(\|a\|_p+\|b\|_p\right)\|a+b\|_p^{p/q}.
$$
4. 除過去：$\|a+b\|_p^{p-p/q}\le\|a\|_p+\|b\|_p$，而 $p-\frac pq=p\left(1-\frac1q\right)=1$。 $\square$ [▶ 18:12](https://youtu.be/9lOPuThqV04?t=1092)

**$p=1$** [▶ 22:39](https://youtu.be/9lOPuThqV04?t=1359)：trivial，就是一般的三角不等式 $\sum|a_i+b_i|\le\sum|a_i|+\sum|b_i|$。

【口頭】[▶ 25:16](https://youtu.be/9lOPuThqV04?t=1516) 等號條件剛才擦掉了，你們自己 check 一下。有限維 pass limit 就得到 $\ell^p$ 的版本。

【講義補充】等號條件：步驟 1 等號 ⇔ $a_i,b_i$ 同號，$b_i=\lambda_ia_i$；步驟 2 等號 ⇔ $|a_i|^p$、$|b_i|^p$ 都和 $|a_i+b_i|^p$ 成比例。兩者同時成立 ⇔ $\lambda_i=\lambda$，即 $b=\lambda a$，$\lambda>0$。

---

## 4. 連續型 Hölder 與 Lebesgue 積分的概念

[▶ 26:47](https://youtu.be/9lOPuThqV04?t=1607)

**$L^p$**：若 $\int_a^b|f(x)|^pdx<\infty$，稱 $f\in L^p[a,b]$，$p\ge1$，$\|f\|_p=\left(\int_a^b|f|^p\right)^{1/p}$。

【口頭】[▶ 27:28](https://youtu.be/9lOPuThqV04?t=1648) 這裡的積分一般指 Lebesgue 積分。對有界函數，Lebesgue 積分是 Riemann 積分的推廣：Riemann 可積 ⇒ Lebesgue 可積，積分值相同。還沒學到，先把它當 Riemann 積分來了解。希望下學期（這學期後段）講一點。

**Riemann vs Lebesgue** [▶ 29:08](https://youtu.be/9lOPuThqV04?t=1748)：

- **Riemann**：在**定義域**上切割；每一小段取 inf 得虧和（lower sum）、取 sup 得盈和（upper sum）；兩者趨近同一極限，就是積分。
- **Lebesgue**：在**值域**（range）上切割 $[c,d]$；值落在每一小段的 $x$ 集合，取那一段的最小值乘上該集合的**測度**（measure），加起來。 [▶ 32:04](https://youtu.be/9lOPuThqV04?t=1924)
- 在值域上切割有一個性質：lower sum、upper sum 只要一個存在，另一個就存在。 [▶ 33:58](https://youtu.be/9lOPuThqV04?t=2038)

【口頭】[▶ 35:00](https://youtu.be/9lOPuThqV04?t=2100) 為什麼要這樣做？機率裡算期望值就是這樣：得到多少塊錢 × 那個機會；機會就是定義域裡的 measure。所以機率考慮的都是 Lebesgue 積分。$L^p$ 用 Lebesgue 積分，是因為它有**完備性**（是 Banach space），Riemann 積分沒有。

【講義補充】Range $=[c,d]$ 分 $n$ 等分，盈和 − 虧和 $=\frac{d-c}n(b-a)\to0$，所以一個存在另一個就存在且相等——這和 Riemann 積分大異其趣。

**連續型 Hölder** [▶ 36:45](https://youtu.be/9lOPuThqV04?t=2205)：$f\in L^p[a,b]$，$g\in L^q[a,b]$，$\frac1p+\frac1q=1$，則 $fg\in L^1$ 且
$$
\int_a^b|f(x)g(x)|\,dx\le\left(\int_a^b|f|^p\right)^{1/p}\left(\int_a^b|g|^q\right)^{1/q}.
$$
證 [▶ 38:18](https://youtu.be/9lOPuThqV04?t=2298)：和離散完全一樣，summation 換成積分。

1. 對 $f,g$ 成立 ⇔ 對 $\lambda f,\mu g$ 成立（$\lambda,\mu$ 提出來消掉）⇒ 只需 $\|f\|_p=\|g\|_q=1$。
2. Young：$|f(x)g(x)|\le\frac1p|f(x)|^p+\frac1q|g(x)|^q$，兩邊積分 ⇒ $\le\frac1p\|f\|_p^p+\frac1q\|g\|_q^q=1$。 $\square$ [▶ 40:22](https://youtu.be/9lOPuThqV04?t=2422)

**等號** [▶ 42:33](https://youtu.be/9lOPuThqV04?t=2553)：$|f(x)|^p=\lambda|g(x)|^q$ **almost everywhere**（a.e.）：讓它不成立的 $x$ 的集合測度為 0。【口頭】積分差一個點沒關係，積分值不變，所以不能要求對所有 $x$。

---

## 5. Jensen 不等式

[▶ 45:01](https://youtu.be/9lOPuThqV04?t=2701)

【口頭】問：$\exp\left(\int_0^1f\right)$ 和 $\int_0^1e^{f}$ 誰大？$f>0$ 時，$\left(\int_0^1f\right)^3$ 和 $\int_0^1f^3$ 誰大？判斷這類不等式的就是 Jensen 不等式。

**Jensen 不等式** [▶ 52:23](https://youtu.be/9lOPuThqV04?t=3143)：$f$ 在 $[0,1]$ 上 Riemann 可積，$\operatorname{Range}(f)\subset(c,d)$，$\varphi$ 在 $(c,d)$ 凸，則
$$
\varphi\left(\int_0^1f(x)\,dx\right)\le\int_0^1\varphi(f(x))\,dx .
$$
【口頭】$\int_0^1f$ 是平均值，一定在 $f$ 的值域裡，所以左邊有意義。 [▶ 53:37](https://youtu.be/9lOPuThqV04?t=3217)

**例 1** [▶ 54:47](https://youtu.be/9lOPuThqV04?t=3287)：$\varphi(x)=e^x$ 在 $\mathbb R$ 凸 ⇒ $\exp\left(\int_0^1f\right)\le\int_0^1e^{f(x)}dx$。右邊大。

**例 2** [▶ 56:31](https://youtu.be/9lOPuThqV04?t=3391)：$\varphi(x)=x^3$ 在 $(0,\infty)$ 凸，$f>0$ ⇒ $\left(\int_0^1f\right)^3\le\int_0^1f^3$。其實只要 $p>1$，$x^p$ 在 $(0,\infty)$ 就是向上翹的凸函數：$\left(\int_0^1f\right)^p\le\int_0^1f^p$。

【Q&A】[▶ 58:47](https://youtu.be/9lOPuThqV04?t=3527) 學生問：左邊 $\int_0^1f$ 的值是否要落在 $\varphi$ 凸的範圍？老師：當然，積分值除以區間長 $1-0$ 就是平均值，平均值不會跑到值域外面（不會比最大值大、比最小值小）。

【講義補充】例 2 也可由 Hölder 得到：$\int_0^1|f|\le\|f\|_p$。

---

## 6. 習題 19 的提示

[▶ 47:16](https://youtu.be/9lOPuThqV04?t=2836)

【口頭】上學期上課做過一個開三次方的例子（交錯級數 $\sum a_n$ 收斂但 $\sum a_n^3$ 發散之類）；習題 19 要仿照它，但對**任意** $p>0$ 都要發散，所以要找比任何 $p$-series 都遞減得更慢的 $a_n$：

1. 取 $a_n=\frac1{\ln n}$：$(\ln n)^p<n$（$n$ 夠大）⇒ $\frac1{(\ln n)^p}>\frac1n$，尾巴發散。 [▶ 49:27](https://youtu.be/9lOPuThqV04?t=2967)
2. 仿上課做法：奇數項保持不變，偶數項打散——第二項拆成兩項、第四項拆成四項、第八項拆成八項……。取 $p$ 次方後負項收斂、正項發散，所以整個級數發散。 [▶ 50:46](https://youtu.be/9lOPuThqV04?t=3046)

> ⚠️ 待確認：[▶ 47:50](https://youtu.be/9lOPuThqV04?t=2870)–[▶ 51:52](https://youtu.be/9lOPuThqV04?t=3112) 習題 19 的題目原文逐字稿沒唸出來；本章習題九（`33_講義_凸函數與不等式(2).pdf`）第 19 題是三重積分極值題，對不上，應是別份習題的第 19 題。推測題意為「構造收斂級數 $\sum a_n$，使 $\sum a_n^p$ 對所有 $p>1$ 都發散」，正負號安排未能從逐字稿確定。

---

## 7. Jensen 不等式的證明

[▶ 59:47](https://youtu.be/9lOPuThqV04?t=3587)

【口頭】這個不等式兩三下就出來：用 Riemann sum 一下子就看出來。

1. 把 $[0,1]$ $n$ 等分 $0=x_0<x_1<\cdots<x_n=1$，$t_i\in[x_{i-1},x_i]$，$\Delta x_i=x_i-x_{i-1}$，則 $\sum f(t_i)\Delta x_i\to\int_0^1f$。 [▶ 1:00:49](https://youtu.be/9lOPuThqV04?t=3649)
2. **區間長度是 1 很重要**：$\sum\Delta x_i=1$，可以把 $\Delta x_i$ 看成權重。 [▶ 1:03:15](https://youtu.be/9lOPuThqV04?t=3795)
3. 凸函數一定連續（習題裡有一題證明）⇒ limit 可以 pass 進去： [▶ 1:04:19](https://youtu.be/9lOPuThqV04?t=3859)
$$
\varphi\left(\int_0^1f\right)=\lim_{n\to\infty}\varphi\left(\sum f(t_i)\Delta x_i\right)\le\lim_{n\to\infty}\sum\varphi(f(t_i))\Delta x_i=\int_0^1\varphi(f(x))\,dx .
$$
   （中間用 Lemma 9.1；最後是 $\varphi\circ f$ 的 Riemann sum。） $\square$

**一般區間 $[a,b]$** [▶ 1:06:13](https://youtu.be/9lOPuThqV04?t=3973)：$\sum\Delta x_i=b-a$，不能直接用凸條件；要除一個 $b-a$：$\sum\frac{\Delta x_i}{b-a}=1$ 才是權重。得到
$$
\varphi\left(\frac1{b-a}\int_a^bf\right)\le\frac1{b-a}\int_a^b\varphi(f(x))\,dx .
$$

> ⚠️ 逐字稿缺字：[▶ 1:01:20](https://youtu.be/9lOPuThqV04?t=3680)–[▶ 1:11:49](https://youtu.be/9lOPuThqV04?t=4309) 這段字幕大量亂碼（「3xIzDW Ibw」「YFI Zeta XY」「中 heat T 個」），依講義 §9.2 e 證明與 Remark 2 補齊。

---

## 8. 廣義均值定理與 L'Hospital（$\frac00$ 型）

[▶ 1:12:38](https://youtu.be/9lOPuThqV04?t=4358)

【口頭】這是微積分欠你們好久的一個問題。高中就用 L'Hospital 算 $\lim\frac{\sin x}x$，導一下變 $\frac{\cos x}1\to1$。初微大概證了 $\frac00$ 的情形，$\frac\infty\infty$ 大概沒辦法證；這裡把漏洞補起來，重點是 $\frac\infty\infty$，順便都講一遍。 [▶ 1:16:53](https://youtu.be/9lOPuThqV04?t=4613)

**L'Hospital 法則（敘述）** [▶ 1:13:41](https://youtu.be/9lOPuThqV04?t=4421)：$\lim_{x\to a^+}f=\lim_{x\to a^+}g=0$（或都 $=\infty$），若 $\lim_{x\to a^+}\frac{f'(x)}{g'(x)}=l$，則 $\lim_{x\to a^+}\frac{f(x)}{g(x)}=l$。

**定理 9.3（廣義均值定理，Cauchy MVT）** [▶ 1:18:27](https://youtu.be/9lOPuThqV04?t=4707)：$f,g$ 在 $[a,b]$ 連續、$(a,b)$ 可導，則 $\exists c\in(a,b)$，
$$
\frac{f(b)-f(a)}{g(b)-g(a)}=\frac{f'(c)}{g'(c)},\qquad\text{即}\quad\left[f(b)-f(a)\right]g'(c)=\left[g(b)-g(a)\right]f'(c).
$$

【口頭】[▶ 1:20:23](https://youtu.be/9lOPuThqV04?t=4823) 剛進臺大時教微積分，很多僑生基礎不好。講到這裡有學生說「很簡單：$f(b)-f(a)=f'(c)(b-a)$、$g(b)-g(a)=g'(c)(b-a)$，相除就好」。老師說：這個 $c$ 跟那個 $c$ 不一樣。晚上還要幫他們補二次方程式。

**證明** [▶ 1:23:29](https://youtu.be/9lOPuThqV04?t=5009)：令
$$
\varphi(x)=\left[f(b)-f(a)\right]g(x)-\left[g(b)-g(a)\right]f(x).
$$
- $\varphi(a)=f(b)g(a)-g(b)f(a)$（$f(a)g(a)$ 一正一負消掉）；
- $\varphi(b)=-f(a)g(b)+g(a)f(b)$（$f(b)g(b)$ 消掉）⇒ $\varphi(a)=\varphi(b)$。 [▶ 1:25:39](https://youtu.be/9lOPuThqV04?t=5139)
- $\varphi$ 在 $[a,b]$ 連續、$(a,b)$ 可導，兩端等高，依 Rolle 定理 $\exists c$，$\varphi'(c)=0$，即所求。 $\square$ [▶ 1:26:47](https://youtu.be/9lOPuThqV04?t=5207)

【口頭】廣義均值定理就是用 Rolle 定理證出來的，它是 L'Hospital 的基本工具。

**定理 9.4（$\frac00$ 型）** [▶ 1:28:38](https://youtu.be/9lOPuThqV04?t=5318)：

1. 定義 $f(a)=g(a)=0$，則 $f,g$ 在 $[a,x]$ 連續、$(a,x)$ 可導。
2. 廣義均值定理：$\frac{f(x)}{g(x)}=\frac{f(x)-f(a)}{g(x)-g(a)}=\frac{f'(\xi)}{g'(\xi)}$，$\xi\in(a,x)$。 [▶ 1:29:33](https://youtu.be/9lOPuThqV04?t=5373)
3. $x\to a$ 時 $\xi$ 夾在 $a,x$ 之間，也 $\to a$ ⇒ $\frac{f(x)}{g(x)}=\frac{f'(\xi)}{g'(\xi)}\to l$。 $\square$ [▶ 1:31:12](https://youtu.be/9lOPuThqV04?t=5472)

【講義補充】嚴格寫法：給定 $\varepsilon$，$\exists\delta$，$x\in(a,a+\delta)$ 時 $\left|\frac{f'(x)}{g'(x)}-l\right|<\varepsilon$；$\xi\in(a,x)\subset(a,a+\delta)$，所以 $\left|\frac{f(x)}{g(x)}-l\right|<\varepsilon$。

【口頭】[▶ 1:32:12](https://youtu.be/9lOPuThqV04?t=5532) $\frac00$ 很簡單，可以補定義 $f(a)=0$ 寫成「減 0」；$\frac\infty\infty$ 沒辦法這樣寫，這個做法不能運作——下次講。

> ⚠️ 逐字稿缺字：[▶ 1:13:10](https://youtu.be/9lOPuThqV04?t=4390)–[▶ 1:32:47](https://youtu.be/9lOPuThqV04?t=5567) 字幕嚴重亂碼（「交錯移民」「C没 赛」「Yi,夜,和B R Hz」），敘述與證明依講義定理 9.3、9.4 補齊。

---

## 9. 一頁速查表

- **Hölder 等號（一般）**：$a_i^p/b_i^q=\|a\|_p^p/\|b\|_q^q$。$\ell^p$ 版 pass limit；$p=1$：$\sum|a_ib_i|\le\|a\|_1\|b\|_\infty$。
- **Minkowski**：$\|a+b\|_p\le\|a\|_p+\|b\|_p$。關鍵：$|a_i+b_i|^p\le|a_i+b_i|^{p-1}(|a_i|+|b_i|)$，Hölder，$(p-1)q=p$，除以 $\|a+b\|_p^{p/q}$，$p-\frac pq=1$。
- **Lebesgue**：在值域上切割 × 測度；Riemann 可積 ⇒ Lebesgue 可積、值同；$L^p$ 完備。
- **連續 Hölder**：$\int|fg|\le\|f\|_p\|g\|_q$，等號 $|f|^p=\lambda|g|^q$ a.e.
- **Jensen**：$\varphi\left(\int_0^1f\right)\le\int_0^1\varphi\circ f$。關鍵：Riemann sum，$\sum\Delta x_i=1$ 當權重，凸 ⇒ 連續可 pass limit。$[a,b]$ 上除以 $b-a$。例：$e^{\int f}\le\int e^f$；$\left(\int f\right)^p\le\int f^p$。
- **廣義均值定理**：$\varphi(x)=[f(b)-f(a)]g(x)-[g(b)-g(a)]f(x)$，$\varphi(a)=\varphi(b)$，Rolle。
- **L'Hospital $\frac00$**：補 $f(a)=g(a)=0$，$\frac fg=\frac{f'(\xi)}{g'(\xi)}$，$\xi\to a$。

---

## 10. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| L'Hospital $\frac\infty\infty$ 型（定理 9.5） | 第 35 集 |
| Lebesgue 積分 | 第 43 集起「再談積分」 |
| $\ell^p$、$L^p$ 的完備性 | 函數列章（第 54 集起） |

---

## 附：本集一句話總結

> **Minkowski 不等式（$p$-norm 的三角不等式）是把 $|a_i+b_i|^p$ 拆開後用 Hölder 得到的；連續型 Hölder 和離散一模一樣，背後是在值域上切割的 Lebesgue 積分；Jensen 不等式 $\varphi(\int f)\le\int\varphi(f)$ 就是把 Riemann sum 的 $\Delta x_i$ 當權重套凸函數不等式；最後用 Rolle 定理證廣義均值定理，補好 L'Hospital $\frac00$ 型的證明。**

---

## ⚠️ 待確認清單

1. [▶ 47:50](https://youtu.be/9lOPuThqV04?t=2870) 習題 19 的題目原文。
2. 上課日期：逐字稿和講義都沒寫。

---

*筆記依據陳金次教授「高等微積分」單元 34 錄影逐字稿（whisper large-v3-turbo，1:33:41）與講義 `33_講義_凸函數與不等式(1).pdf` 整理。*
