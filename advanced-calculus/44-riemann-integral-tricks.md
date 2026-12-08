---
course: 高等微積分（臺大數學系，101 學年度）
episode: 44
lecture: 單元 44
date: 待補
video: https://youtu.be/c97VopR3be4
notes: 講義 `43_講義_再談積分－ Riemann 積分與 Darboux 積分(1).pdf`（第十一章）Lemma 11-1 與 (D)⇒(R) 再說明；§11.2 定理 11-3、定理 11-4（$g\circ f$）、系、定理 11-5；§11.3 瑕積分（定義 11-1、11-2，例 1–3）；§11.4 Riemann 積分的竅門（定理 11-7 Riemann–Lebesgue Lemma、例 1、例 2） pp. 3–15
---

# 第 44 集 · 單元 44：Riemann 積分的竅門 [▶ 影片](https://youtu.be/c97VopR3be4)

← 上一集：[43](43-riemann-and-darboux-integrals.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[45](45-bounded-variation-multiple-integrals.md) →

> **課程**：高等微積分（Advanced Calculus），臺大數學系，NTU OCW 101 學年度 — 第 44 集
> **講者**：陳金次教授
> **來源**：YouTube 錄影逐字稿（1:43:53，whisper large-v3-turbo）＋ 講義 `43_講義_再談積分－ Riemann 積分與 Darboux 積分(1).pdf` pp. 3–15
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【講義補充】` 講義有、課堂沒講
> - `⚠️ 逐字稿缺字` 字幕聽錯；寫出原字幕和修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：「Darboux integral」聽成「davours integral／Double-Sinkigo／ダーボックスインディグル」，「Riemann integrable」聽成「リムニグル／Lumen可積／零門可計／雲門可積」，「upper integral」聽成「upper-in-team／upper-indigo」，「Lemma」聽成「Lema／lama／例碼」，「mesh」聽成「match」，「$\varepsilon$」聽成「一種／Ipsom／一宗倍二處」，「待取」聽成「代取」，「連續」聽成「黏去」，「均值定理」聽成「均質定理」，「$\xi$」聽成「可惜」，「習題」聽成「席題」，「瑕積分」聽成「俠基本／寫幾分／improper-indegal」，「瑕可積」聽成「瑕可基／俠可基」，「收斂」聽成「收念／熟練／sonian」，「交錯級數」聽成「交錯基」，「特徵函數」照用，「step function」照用，「Riemann–Lebesgue Lemma」聽成「remanded back lemma」，「almost everywhere」照用，「Lebesgue 積分」聽成「Lebec積分」。逐字稿中「中文字幕志愿者」「字幕志愿者」是字幕雜訊，略去；[▶ 1:38:31](https://youtu.be/c97VopR3be4?t=5911) 一段字幕全是亂碼。以下一律用正確的字。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. (D) ⇒ (R) 與 Lemma 11-1 再說明](#1-d--r-與-lemma-11-1-再說明)
- [2. 定理 11-4：$g\circ f$ 可積](#2-定理-11-4gcirc-f-可積)
- [3. $|f|$、$f^+$、$f^-$ 可積](#3-ff-f-可積)
- [4. 瑕積分](#4-瑕積分)
- [5. 例：$\int_0^\infty\frac{\sin x}x\,dx$](#5-例int_0inftyfracsin-xxdx)
- [6. Riemann 積分的竅門：step function](#6-riemann-積分的竅門step-function)
- [7. 定理 11-7：Riemann–Lebesgue Lemma](#7-定理-11-7riemannlebesgue-lemma)
- [8. 例 1：任意區間積分為 0](#8-例-1任意區間積分為-0)
- [9. 例 2：平移的連續性](#9-例-2平移的連續性)
- [10. 一頁速查表](#10-一頁速查表)
- [11. 與後續集數的連結](#11-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 講義 |
|---|---|---|
| (D)⇒(R)、Lemma 再說明 | [▶ 00:31](https://youtu.be/c97VopR3be4?t=31) | Lemma 11-1 |
| 定理 11-3 複習 | [▶ 26:33](https://youtu.be/c97VopR3be4?t=1593) | 定理 11-3 |
| $g\circ f$ 可積 | [▶ 28:44](https://youtu.be/c97VopR3be4?t=1724) | 定理 11-4 |
| $|f|$、$f^\pm$ | [▶ 41:38](https://youtu.be/c97VopR3be4?t=2498) | 系、定理 11-5 |
| 瑕積分 | [▶ 46:30](https://youtu.be/c97VopR3be4?t=2790) | §11.3 |
| $\frac{\sin x}x$ | [▶ 58:37](https://youtu.be/c97VopR3be4?t=3517) | 例 3 |
| 竅門 | [▶ 1:08:33](https://youtu.be/c97VopR3be4?t=4113) | §11.4 |
| Riemann–Lebesgue | [▶ 1:14:47](https://youtu.be/c97VopR3be4?t=4487) | 定理 11-7 |
| 例 1、例 2 | [▶ 1:26:56](https://youtu.be/c97VopR3be4?t=5216) | 例 1、2 |

---

## 1. (D) ⇒ (R) 與 Lemma 11-1 再說明

[▶ 00:31](https://youtu.be/c97VopR3be4?t=31)

**由 Lemma 推 (D) ⇒ (R)** [▶ 01:18](https://youtu.be/c97VopR3be4?t=78)：上積分是一切 upper sum 的 inf；Lemma 說：加一點點 $\varepsilon$，存在 $\delta$，只要 $\|P\|<\delta$，upper sum 都比上積分 $+\varepsilon$ 小。所以 $\|P\|<\delta$ 時
$$
\int_a^bf-\varepsilon<L(P,f)\le\sum f(t_i)\Delta x_i\le U(P,f)<\int_a^bf+\varepsilon ,
$$
即所有 Riemann sum 和 Darboux 積分差 $<\varepsilon$ ⇒ Riemann 可積，積分值相同。 [▶ 03:32](https://youtu.be/c97VopR3be4?t=212)

【口頭】[▶ 05:38](https://youtu.be/c97VopR3be4?t=338) 這個 Lemma 其實不難但有點複雜，上次講得不是很好，再說明一次。

**Lemma 11-1 的證明（再說明）** [▶ 06:08](https://youtu.be/c97VopR3be4?t=368)：只要證 $\exists\delta_1$ 使 $U(P,f)<\overline\int f+\varepsilon$（$\|P\|<\delta_1$）；lower sum 同理得 $\delta_2$，取 $\delta=\min$。

1. 由 inf 的定義，$\exists P_0:a=x_0<\cdots<x_n=b$，$U(P_0,f)<\overline\int f+\frac\varepsilon2$。$n$ 由 $P_0$ 決定。 [▶ 07:13](https://youtu.be/c97VopR3be4?t=433)
2. $\lambda=\min\Delta x_i$；$\delta<\lambda$ 待取。$\|P\|<\delta$，令 $P'=P_0\cup P$，更細 ⇒ $U(P',f)\le U(P_0,f)<\overline\int f+\frac\varepsilon2$。 [▶ 08:20](https://youtu.be/c97VopR3be4?t=500)
3. 比較 $U(P,f)$ 與 $U(P',f)$ [▶ 11:51](https://youtu.be/c97VopR3be4?t=711)：$P$ 的小區間分兩種——夾住某個 $x_i$ 的 $I_1,\dots,I_{n-1}$，以及沒被插進點的 $J_1,\dots,J_k$。
   - $J$ 上：兩個分割的區間一樣，sup 一樣，差為 0。 [▶ 17:56](https://youtu.be/c97VopR3be4?t=1076)
   - $I_i$ 上：設 $|f|\le M$，差 $\le2M|I_i|<2M\delta$；共 $n-1$ 塊。 [▶ 22:31](https://youtu.be/c97VopR3be4?t=1351)
$$
U(P,f)-U(P',f)<2Mn\delta<\frac\varepsilon2\quad\text{當 }\delta<\frac{\varepsilon}{4Mn}.
$$
4. 合起來 $U(P,f)<\overline\int f+\varepsilon$。 $\square$ [▶ 24:31](https://youtu.be/c97VopR3be4?t=1471)

---

## 2. 定理 11-4：$g\circ f$ 可積

[▶ 26:33](https://youtu.be/c97VopR3be4?t=1593)

**定理 11-3 複習**：$f,g$ 可積 ⇒ $\alpha f$、$f+g$、$fg$ 可積，積分具線性。

**定理 11-4** [▶ 28:44](https://youtu.be/c97VopR3be4?t=1724)：$f$ 在 $[a,b]$ Riemann 可積，$\mathrm{Range}(f)\subset[c,d]$（可積 ⇒ 有界，所以可用區間包住），$g$ 在 $[c,d]$ 連續 ⇒ $g\circ f$ 在 $[a,b]$ 可積。

【口頭】[▶ 30:14](https://youtu.be/c97VopR3be4?t=1814) 這次講義寫出證明了，但為了時間還是留作習題，只說怎麼想。

**想法** [▶ 30:47](https://youtu.be/c97VopR3be4?t=1847)：

1. 要證 $\forall\varepsilon\,\exists P$，$U(P,g\circ f)-L(P,g\circ f)<\varepsilon$（第四章就有的 Lemma，這次又列出，因為簡單、基本、重要）。
2. 只要證：$\left|\sum g(f(t_i))\Delta x_i-\sum g(f(s_i))\Delta x_i\right|<\frac\varepsilon2$ 對任意 $t_i,s_i$ 成立；再對 $t_i$ 取 sup、對 $s_i$ 取 inf，得 $U-L\le\frac\varepsilon2<\varepsilon$。 [▶ 32:30](https://youtu.be/c97VopR3be4?t=1950)
3. **大膽先假設 $g\in C^1$** [▶ 33:01](https://youtu.be/c97VopR3be4?t=1981)：均值定理，$K=\max|g'|$，
$$
\left|\sum\left[g(f(t_i))-g(f(s_i))\right]\Delta x_i\right|\le K\sum|f(t_i)-f(s_i)|\Delta x_i\le K\left[U(P,f)-L(P,f)\right].
$$
   取 $P$ 使 $U(P,f)-L(P,f)<\frac\varepsilon{2K}$ 即可。 [▶ 36:03](https://youtu.be/c97VopR3be4?t=2163)
4. **一般連續 $g$** [▶ 39:28](https://youtu.be/c97VopR3be4?t=2368)：用 $C^1$ 函數 $h$ 逼近 $g$（$|g-h|<\varepsilon'$），剩下的請你們完成。

【講義補充】第 4 步：拆成 $|g\circ f-h\circ f|$ 兩項（各 $\le\varepsilon'(b-a)$）加上 $h\circ f$ 的部分（$<\varepsilon'$），取 $\varepsilon'=\frac\varepsilon{2[2(b-a)+1]}$。

【口頭】[▶ 41:07](https://youtu.be/c97VopR3be4?t=2467) 網站上的講義總是拖一個月以上，上學期的還沒全部放上去，覺得很虧欠；這學期多了一位助教，希望趕快追上。

---

## 3. $|f|$、$f^+$、$f^-$ 可積

[▶ 41:38](https://youtu.be/c97VopR3be4?t=2498)

**系**：$f$ 可積 ⇒ $|f|$ 可積（取 $g(y)=|y|$，連續）。 [▶ 42:09](https://youtu.be/c97VopR3be4?t=2529)

**定理 11-5** [▶ 42:42](https://youtu.be/c97VopR3be4?t=2562)：
$$
f^+(x)=\begin{cases}f(x),&f(x)>0\\0,&f(x)\le0\end{cases},\qquad f^-(x)=\begin{cases}0,&f(x)>0\\-f(x),&f(x)\le0\end{cases}
$$
都可積，且 $\int_a^bf=\int_a^bf^+-\int_a^bf^-$。理由：$f^+=\frac12(|f|+f)$、$f^-=\frac12(|f|-f)$。 [▶ 45:59](https://youtu.be/c97VopR3be4?t=2759)

【口頭】[▶ 45:27](https://youtu.be/c97VopR3be4?t=2727) 這定理簡單但很重要：推廣到高維度時就用它來定義 Riemann 積分，處理上比較簡單；Lebesgue 積分也是這樣處理。

【講義補充】定理 11-6（述而不證，見 Rudin 定理 11.33）：有界 $f$ Riemann 可積 ⇔ $f$ 幾乎處處連續（不連續點集的 Lebesgue 測度為 0）。

---

## 4. 瑕積分

[▶ 46:30](https://youtu.be/c97VopR3be4?t=2790)

Riemann 積分一定要有界——取 sup 時無界就是無窮大。 [▶ 47:05](https://youtu.be/c97VopR3be4?t=2825)

**定義 11-1（無界函數）** [▶ 47:36](https://youtu.be/c97VopR3be4?t=2856)：$f$ 在 $(a,b]$ 上無界，但在 $[a+\varepsilon,b]$ 上可積。若極限存在，定義
$$
\int_a^bf\,dx=\lim_{\varepsilon\to0^+}\int_{a+\varepsilon}^bf\,dx ,
$$
稱為 $f$ 在 $(a,b]$ 上的**瑕積分**（improper integral）。 [▶ 49:47](https://youtu.be/c97VopR3be4?t=2987)

【口頭】[▶ 50:34](https://youtu.be/c97VopR3be4?t=3034) 在 Riemann 的眼光下它不可積，但這個極限存在，它其實也蠻不錯的，就把這個極限當作一種積分。以後 Riemann 積分、Darboux 積分都叫 Riemann 積分。

**定義 11-2（無界領域）** [▶ 51:04](https://youtu.be/c97VopR3be4?t=3064)：$[a,\infty)$ 做不出 mesh 有限的分割，Riemann 不可積。若 $f$ 在每個 $[a,b]$ 上可積，定義
$$
\int_a^\infty f\,dx=\lim_{b\to\infty}\int_a^bf\,dx .
$$

**例 1** [▶ 52:09](https://youtu.be/c97VopR3be4?t=3129)：$f=\frac1{x^p}$，$0<x\le1$。$p\ne1$：$\int_\varepsilon^1x^{-p}dx=\frac{1-\varepsilon^{1-p}}{1-p}$，$p<1$ 時 $\to\frac1{1-p}$，$p>1$ 時 $\to\infty$；$p=1$：$-\ln\varepsilon\to\infty$。⇒ 瑕可積 ⇔ $p<1$。 [▶ 54:25](https://youtu.be/c97VopR3be4?t=3265)

**例 2** [▶ 55:26](https://youtu.be/c97VopR3be4?t=3326)：$f=\frac1{x^p}$，$1\le x<\infty$。$\int_1^bx^{-p}dx=\frac{b^{1-p}-1}{1-p}$，$p>1$ 時 $\to\frac1{p-1}$；$p\le1$ 時 $\to\infty$。⇒ 瑕可積 ⇔ $p>1$。 [▶ 57:00](https://youtu.be/c97VopR3be4?t=3420)

瑕可積也叫**收斂**，不可積叫**發散**。 [▶ 58:02](https://youtu.be/c97VopR3be4?t=3482)

---

## 5. 例：$\int_0^\infty\frac{\sin x}x\,dx$

[▶ 58:37](https://youtu.be/c97VopR3be4?t=3517)

**(a) $\int_0^\infty\frac{\sin x}x\,dx$ 收斂** [▶ 59:53](https://youtu.be/c97VopR3be4?t=3593)：

1. $x\to0$ 時 $\frac{\sin x}x\to1$；圖形在 $\pm\frac1x$ 之間震盪。令 $a_n=\left|\int_{(n-1)\pi}^{n\pi}\frac{\sin x}x\,dx\right|$，則 [▶ 1:02:07](https://youtu.be/c97VopR3be4?t=3727)
$$
\int_0^\infty\frac{\sin x}x\,dx=a_1-a_2+a_3-a_4+\cdots
$$
   ——問瑕積分收不收斂，等於問交錯級數收不收斂。
2. 每段上 $\sin$ 不變號，$\int_{(n-1)\pi}^{n\pi}|\sin x|\,dx=2$： [▶ 1:03:53](https://youtu.be/c97VopR3be4?t=3833)
$$
\frac2{n\pi}\le a_n\le\frac2{(n-1)\pi}\quad\Rightarrow\quad a_{n+1}\le\frac2{n\pi}\le a_n ,
$$
   $a_n$ 遞減到 0 ⇒ 交錯級數收斂。 [▶ 1:05:50](https://youtu.be/c97VopR3be4?t=3950)

**(b) $\int_0^\infty\frac{|\sin x|}x\,dx$ 發散** [▶ 1:07:03](https://youtu.be/c97VopR3be4?t=4023)：$=a_1+a_2+\cdots\ge\sum\frac2{n\pi}=\infty$。

【講義補充】$\int_0^\infty\frac{\sin x}x\,dx=\frac\pi2$，將於第十四章見到。

> ⚠️ 逐字稿缺字：[▶ 1:00:49](https://youtu.be/c97VopR3be4?t=3649) 字幕寫「$f(x)$ 小於 $\frac1x$」；精確應是 $\left|\frac{\sin x}x\right|\le\frac1x$。

---

## 6. Riemann 積分的竅門：step function

[▶ 1:08:33](https://youtu.be/c97VopR3be4?t=4113)

$f$ Riemann 可積：可以用 lower sum 從下面逼近，也可以用 upper sum 從上面蓋下來。取分割 $P_n$，$\|P_n\|\to0$，則 $L(P_n,f)\uparrow\int_a^bf$（或用 $n$ 等分）。 [▶ 1:09:03](https://youtu.be/c97VopR3be4?t=4143)

**lower sum 是一個 step function 的積分** [▶ 1:10:47](https://youtu.be/c97VopR3be4?t=4247)：小區間 $I_1,\dots,I_n$，$m_i=\inf_{I_i}f$，
$$
\varphi(x)=\sum_{i=1}^nm_i\,\chi_{I_i}(x),\qquad\chi_A(x)=\begin{cases}1,&x\in A\\0,&x\notin A\end{cases}\ (\text{特徵函數}).
$$
$\varphi$ 是 step function，$\varphi\le f$，$\int_a^b\varphi=L(P,f)$。 [▶ 1:12:01](https://youtu.be/c97VopR3be4?t=4321)

**結論** [▶ 1:13:06](https://youtu.be/c97VopR3be4?t=4386)：$f$ 可積 ⇒ $\exists$ step function $\varphi_n\le f$，$\int_a^b\varphi_n\uparrow\int_a^bf$。

**竅門**：要問 Riemann 可積函數有沒有某個性質——
1. 先看它對特徵函數 $\chi_{[\alpha,\beta]}$ 對不對；
2. 對特徵函數對，對 step function 就對（線性組合）；
3. 用 step function 逼近 $f$，看能不能 pass limit。 [▶ 1:14:14](https://youtu.be/c97VopR3be4?t=4454)

【講義補充】「庖丁解牛，知其筋脈；魯班刨木，識其紋理。」將來學 Lebesgue 積分，Lebesgue 可積函數與 Riemann 可積函數「同竅」。

---

## 7. 定理 11-7：Riemann–Lebesgue Lemma

[▶ 1:14:47](https://youtu.be/c97VopR3be4?t=4487)

**定理 11-7**：$f$ 在 $[a,b]$ Riemann 可積 ⇒
$$
\lim_{n\to\infty}\int_a^bf(x)\sin nx\,dx=0.\qquad(*)
$$

**證明** [▶ 1:16:09](https://youtu.be/c97VopR3be4?t=4569)：

1. **特徵函數** $f=\chi_{[\alpha,\beta]}$：$\int_\alpha^\beta\sin nx\,dx$。$n$ 很大時 $\sin nx$ 的週期被無限壓縮，在 $\pm1$ 之間擺盪，正負兩塊互相抵消，了不起前後留下三小塊沒被抵消，每塊寬度 $\le\frac\pi n$： [▶ 1:17:58](https://youtu.be/c97VopR3be4?t=4678)
$$
\left|\int_\alpha^\beta\sin nx\,dx\right|\le\frac{3\pi}n\to0 .
$$
2. **step function**：線性組合 ⇒ $(*)$ 成立。 [▶ 1:21:54](https://youtu.be/c97VopR3be4?t=4914)
3. **一般 $f$**：取 step function $\varphi\le f$，$\int_a^b(f-\varphi)<\varepsilon$。 [▶ 1:22:31](https://youtu.be/c97VopR3be4?t=4951)
$$
\left|\int_a^bf\sin nx\right|\le\underbrace{\int_a^b(f-\varphi)|\sin nx|}_{(1)\ <\ \varepsilon}+\underbrace{\left|\int_a^b\varphi\sin nx\right|}_{(2)\ \to\ 0}.
$$
   $\limsup_{n\to\infty}\left|\int_a^bf\sin nx\right|\le\varepsilon$，$\varepsilon$ 任意 ⇒ 極限為 0。 $\square$ [▶ 1:25:18](https://youtu.be/c97VopR3be4?t=5118)

---

## 8. 例 1：任意區間積分為 0

[▶ 1:26:56](https://youtu.be/c97VopR3be4?t=5216)

**題目**：$f$ 在 $[a,b]$ Riemann 可積，$\int_\alpha^\beta f\,dx=0$ 對所有 $a\le\alpha<\beta\le b$ ⇒ $\int_a^b|f|\,dx=0$（$f$ 幾乎處處為 0）。

【口頭】[▶ 1:29:02](https://youtu.be/c97VopR3be4?t=5342) 條件的意思是什麼？就是 $f$ 乘上任意特徵函數，積分都是 0。

**解** [▶ 1:30:11](https://youtu.be/c97VopR3be4?t=5411)：

1. ⇒ $\int_a^bf\varphi=0$ 對所有 step function $\varphi$。【口頭】而可積函數可用 step function 逼近——「雖然天還沒有亮，黎明的景象已經出來了」。
2. 取 step function $\varphi\le f$，$\int_a^b(f-\varphi)<\frac\varepsilon M$（$M=\max|f|$）。 [▶ 1:31:15](https://youtu.be/c97VopR3be4?t=5475)
3. $$\int_a^bf^2=\int_a^bf(f-\varphi)+\underbrace{\int_a^bf\varphi}_{=0}\le M\int_a^b(f-\varphi)<\varepsilon .$$ [▶ 1:31:50](https://youtu.be/c97VopR3be4?t=5510)
4. $\varepsilon$ 任意 ⇒ $\int_a^bf^2=0$ ⇒ $\int_a^b|f|=0$。 [▶ 1:34:05](https://youtu.be/c97VopR3be4?t=5645)

> ⚠️ 逐字稿缺字：最後一步老師說「平方積分等於 0，絕對值當然就等於 0」並提到一個不等式 [▶ 1:34:42](https://youtu.be/c97VopR3be4?t=5682)。以下**不是逐字稿內容**，是依 Cauchy–Schwarz 不等式推論的：$\int|f|\le\left(\int1\right)^{1/2}\left(\int f^2\right)^{1/2}=0$。

【口頭】[▶ 1:35:13](https://youtu.be/c97VopR3be4?t=5713) 大家要心靈神會：Riemann 積分用 upper sum、lower sum；剛才用 lower sum（有個函數比它小去逼近它），也可以用 upper sum。要問某性質，先看特徵函數，再看 step function，再用 step function 逼近原來的函數，問題常常就解開了。

---

## 9. 例 2：平移的連續性

[▶ 1:35:45](https://youtu.be/c97VopR3be4?t=5745)

**題目**：$\int_{-\infty}^\infty|f(x)|\,dx$ 收斂（瑕積分），則
$$
\lim_{h\to0}\int_{-\infty}^\infty|f(x+h)-f(x)|\,dx=0 .
$$
圖：$f(x+h)$ 是 $f$ 往左移 $h$，要證兩者之間那塊面積趨近 0。 [▶ 1:36:50](https://youtu.be/c97VopR3be4?t=5810)

**思路** [▶ 1:39:01](https://youtu.be/c97VopR3be4?t=5941)：

1. 瑕積分存在 ⇒ 外面的積分量很小：$\exists N$，$\int_{|x|\ge N}|f|<\varepsilon$。
2. $f$ 在 $[-N,N]$ 上可積 ⇒ $\exists$ step function $\varphi\le f$，$\int_{-N}^N(f-\varphi)<\varepsilon$（$\varphi$ 在外面令為 0）。 [▶ 1:39:33](https://youtu.be/c97VopR3be4?t=5973)
3. 對特徵函數 $\chi_{[\alpha,\beta]}$ 沒問題：移一點點，差只有兩端寬 $|h|$ 的小段 ⇒ 對 step function 成立。 [▶ 1:40:42](https://youtu.be/c97VopR3be4?t=6042)
4. 三角不等式拆開：$|f(x+h)-\varphi(x+h)|+|\varphi(x+h)-\varphi(x)|+|\varphi(x)-f(x)|$。剩下請回去完成。 [▶ 1:42:19](https://youtu.be/c97VopR3be4?t=6139)

【口頭】[▶ 1:43:23](https://youtu.be/c97VopR3be4?t=6203) 要善用 step function 去逼近 Riemann 可積函數，很多 Riemann 積分的問題就迎刃而解。

---

## 10. 一頁速查表

- **Lemma 11-1**：$\|P\|<\delta$ ⇒ $U(P,f)<\overline\int f+\varepsilon$。關鍵：$P'=P\cup P_0$，只有夾住 $P_0$ 分點的 $n-1$ 塊不同，差 $<2Mn\delta$。
- **定理 11-4**：$g\in C^1$ 時 $\left|\sum[g(f(t_i))-g(f(s_i))]\Delta x_i\right|\le K(U(P,f)-L(P,f))$；一般 $g$ 用 $C^1$ 逼近。⇒ $|f|$、$f^\pm=\frac12(|f|\pm f)$ 可積。
- **瑕積分**：$\int_0^1x^{-p}$ 收斂 ⇔ $p<1$；$\int_1^\infty x^{-p}$ 收斂 ⇔ $p>1$。
- **$\frac{\sin x}x$**：$\frac2{n\pi}\le a_n\le\frac2{(n-1)\pi}$ ⇒ 交錯級數收斂；取絕對值 $\ge\sum\frac2{n\pi}$ 發散。
- **竅門**：特徵函數 → step function → 逼近（$\varphi\le f$，$\int(f-\varphi)<\varepsilon$）。
- **Riemann–Lebesgue**：$\left|\int_\alpha^\beta\sin nx\right|\le\frac{3\pi}n$；$\left|\int f\sin nx\right|\le\int(f-\varphi)+\left|\int\varphi\sin nx\right|$。
- **例 1**：$\int f^2=\int f(f-\varphi)\le M\varepsilon$。

---

## 11. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| Riemann–Stieltjes 積分、有界變分 | 第 45 集 |
| $\int_0^\infty\frac{\sin x}x\,dx=\frac\pi2$ | 第十四章（第 58 集起） |
| step function 逼近、Lebesgue 積分的觀點 | 第 54 集起（函數列） |

---

## 附：本集一句話總結

> **重講 Lemma 11-1 後，把可積性推到 $g\circ f$、$|f|$、$f^\pm$，再用極限定義瑕積分（$\frac{\sin x}x$ 收斂但不絕對收斂）；最重要的是「Riemann 積分的竅門」：lower sum 就是 step function 的積分，所以性質只要對特徵函數成立、能 pass limit，就對所有可積函數成立——Riemann–Lebesgue Lemma 就是這樣證的。**

---

## ⚠️ 待確認清單

1. 上課日期：逐字稿和講義都沒寫。

---

*筆記依據陳金次教授「高等微積分」單元 44 錄影逐字稿（whisper large-v3-turbo，1:43:53）與講義 `43_講義_再談積分－ Riemann 積分與 Darboux 積分(1).pdf` 整理。*
