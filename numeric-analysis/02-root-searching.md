---
course: 數值分析（臺大機械系，黃美嬌；臺大開放式課程 110S101）
episode: 2
lecture: CH2 Root Searching
date: 未標示（OCW 110S101 錄影）
video: https://youtu.be/pj94s2dW10Y
notes: 講義 `2_講義_CH2 Root Searching.pdf` pp. 1–23
---

# 第 2 集 · CH2：Root Searching（求根法） [▶ 影片](https://youtu.be/pj94s2dW10Y)

← 上一集：[01](01-rounding-error.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[03](03-interpolation.md) →

> **課程**：數值分析（Numerical Analysis），臺大機械工程學系，臺大開放式課程 110S101 — 第 2 集
> **講者**：黃美嬌教授
> **來源**：YouTube 錄影逐字稿（1:50:25，whisper large-v3-turbo）＋ 講義 `2_講義_CH2 Root Searching.pdf` pp. 1–23
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【講義補充】` 講義有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：whisper 把「Fixed-Point Method」聽成「Fixed Point Measure／Mason／Master」，「Newton-Raphson」聽成「Newton Reficient／Refeson／Represent／Rivison／Rabson」，「Secant Method」聽成「Second Measure／Messor」，「rounding error」聽成「Rounding Arrow／Rounding A／Rounding L」，「Bairstow's method」聽成「Bell-Skos-Mason／Belsstormacer／Bell-Stokes Message」，「Horner's method」聽成「Holner's method」，「Aitken's Δ² 法」聽成「dota平方法」，「Lagrange remainder」聽成「Logrange Remender」，「asymptotic error constant」聽成「asymptotic L constant／asimplical particle constant」，「Jacobian」聽成「Jocopi／Jocopy」，「λ」聽成「Lamb」；中文方面「收斂」常成「修煉／熟練」，「初猜值」成「出差值／出差子／初拆」，「微分」成「尾分／為分／維分」，「異號」成「一號」，「一正一負」成「一陣一陣」，「奇數」成「基數」，「交點」成「焦點」，「斜率」成「邪率」，「泰勒級數」成「泰勒極數／態熱急速／碳熱急速」，「倒數」成「導數／檔數」，「聯立」成「聯力／連利」，「實根」成「十根」，「共軛複根」成「共二負根」，「因式」成「音試」，「商」成「傷」，「求根」成「球根」，「照抄」成「造超」，「趨近」成「區域」，「多項式」成「多像式／多向式」，「無解」成「五解」，「第 n 次」成「DN次」。結尾「字幕志願者 楊茜茜」是 whisper 幻覺，不是課堂內容。以下正文一律依講義還原，不再逐處標註。

> 這一集是第一個真正的數值方法：**求根**（root searching）。老師依序介紹四個經典方法——**Bisection、Fixed-Point、Newton-Raphson、Secant**——每個都講清楚「怎麼迭代」「圖形上在做什麼」「收斂多快（一階／一階／二階／1.62 階）」「什麼時候會失敗」，中間插入「收斂」與「收斂階數」的嚴格定義與 fixed-point 收斂階數定理的證明。最後是幾個實用技巧：**Secant＋Bisection 混合法**（保證收斂）、**Aitken's Δ² 加速**、**Horner's method**（快速算多項式值與微分值），以及用二元 Newton-Raphson 找實係數多項式二次因式（進而找共軛複根）的 **Bairstow's method**。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 問題設定與四個經典方法](#1-問題設定與四個經典方法)
- [2. Bisection Method（二分法）](#2-bisection-method二分法)
- [3. Fixed-Point Method（固定點法）](#3-fixed-point-method固定點法)
- [4. Fixed-Point Theorems：存在、唯一、收斂](#4-fixed-point-theorems存在唯一收斂)
- [5. 收斂與收斂速度的定義](#5-收斂與收斂速度的定義)
  - [5.1 數列收斂的 ε–N 定義](#51-數列收斂的-εn-定義)
  - [5.2 收斂階數 α 與 asymptotic error constant λ](#52-收斂階數-α-與-asymptotic-error-constant-λ)
- [6. Fixed-Point Method 的收斂階數定理與證明](#6-fixed-point-method-的收斂階數定理與證明)
- [7. Newton-Raphson Method](#7-newton-raphson-method)
  - [7.1 設計一個 g′(x₀)=0 的 g 函數](#71-設計一個-gx₀0-的-g-函數)
  - [7.2 切線的幾何意義與 f′(Pₙ)=0 的失效](#72-切線的幾何意義與-fpₙ0-的失效)
  - [7.3 另一個角度：一階泰勒展開求修正量](#73-另一個角度一階泰勒展開求修正量)
  - [7.4 收斂定理與「先 Bisection 再 Newton」](#74-收斂定理與先-bisection-再-newton)
  - [7.5 重根：改求 μ = f/f′ 的根](#75-重根改求-μ--ff-的根)
- [8. Secant Method（割線法）](#8-secant-method割線法)
  - [8.1 用差分取代微分](#81-用差分取代微分)
  - [8.2 收斂階數定理與誤差式推導](#82-收斂階數定理與誤差式推導)
  - [8.3 由 eₙ₊₁ ≈ C eₙ eₙ₋₁ 求出 α = (1+√5)/2](#83-由-eₙ₁--c-eₙ-eₙ₋₁-求出-α--15)
  - [8.4 割線的幾何意義](#84-割線的幾何意義)
- [9. 四個方法小結](#9-四個方法小結)
- [10. Secant + Bisection 混合法](#10-secant--bisection-混合法)
- [11. Aitken's Δ² 法：加速收斂](#11-aitkens-δ²-法加速收斂)
- [12. Horner's Method：快速計算多項式值與微分值](#12-horners-method快速計算多項式值與微分值)
- [13. Bairstow's Method：實係數多項式的共軛複根](#13-bairstows-method實係數多項式的共軛複根)
  - [13.1 改找二次因式：商與餘式的係數遞迴](#131-改找二次因式商與餘式的係數遞迴)
  - [13.2 執行步驟](#132-執行步驟)
  - [13.3 用二元 Newton-Raphson 推導修正量](#133-用二元-newton-raphson-推導修正量)
  - [13.4 偏微分係數 cₖ、dₖ 與 cₖ = dₖ](#134-偏微分係數-cₖdₖ-與-cₖ--dₖ)
- [14. 一頁速查表](#14-一頁速查表)
- [15. 與後續集數的連結](#15-與後續集數的連結)
- [附：本集一句話總結](#附本集一句話總結)
- [⚠️ 待確認清單](#️-待確認清單)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 講義 |
|---|---|---|
| 問題設定、四個經典求根法 | [▶ 00:00](https://youtu.be/pj94s2dW10Y?t=0) | p. 1 |
| Bisection Method | [▶ 01:32](https://youtu.be/pj94s2dW10Y?t=92) | pp. 1–2 |
| Fixed-Point Method：定義、流程、圖解 | [▶ 07:38](https://youtu.be/pj94s2dW10Y?t=458) | p. 3 |
| Fixed-Point Theorems（存在、唯一、收斂） | [▶ 12:48](https://youtu.be/pj94s2dW10Y?t=768) | p. 4 |
| 收斂與收斂階數的定義 | [▶ 19:24](https://youtu.be/pj94s2dW10Y?t=1164) | pp. 4–5 |
| Fixed-Point 收斂階數定理與證明 | [▶ 25:31](https://youtu.be/pj94s2dW10Y?t=1531) | pp. 6–7 |
| Newton-Raphson Method | [▶ 37:18](https://youtu.be/pj94s2dW10Y?t=2238) | pp. 8–10 |
| Secant Method 與 1.62 階證明 | [▶ 53:23](https://youtu.be/pj94s2dW10Y?t=3203) | pp. 11–14 |
| 四方法小結 | [▶ 1:09:16](https://youtu.be/pj94s2dW10Y?t=4156) | p. 14 |
| Secant + Bisection 混合法 | [▶ 1:11:17](https://youtu.be/pj94s2dW10Y?t=4277) | p. 15 |
| Aitken's Δ² 法 | [▶ 1:17:31](https://youtu.be/pj94s2dW10Y?t=4651) | pp. 16–17 |
| Horner's method | [▶ 1:24:16](https://youtu.be/pj94s2dW10Y?t=5056) | pp. 17–18 |
| Bairstow's method | [▶ 1:32:38](https://youtu.be/pj94s2dW10Y?t=5558) | pp. 19–23 |

> 註：講義每頁印兩張投影片，頁碼以 PDF 頁碼（頁尾數字）為準。

---

## 1. 問題設定與四個經典方法

[▶ 00:00](https://youtu.be/pj94s2dW10Y?t=0) 學完 rounding error 之後要記住：電腦給的答案都帶有 rounding error。第一個數值方法就是**求根**（講義 p. 1）：

- **已知**：$f\left(x\right)$ 在區間 $X$ 上連續，$f\in C\left(X\right)$。
- **求**：$x_0$ 使 $f\left(x_0\right)=0$。$x_0$ 稱為 $f$ 的**根**（root）。

本章介紹四個最經典的方法：**Bisection、Fixed-Point、Newton-Raphson、Secant**。

[▶ 01:02](https://youtu.be/pj94s2dW10Y?t=62) 【口頭】文獻上還有很多求根法。實務上先用這四個試；如果函數有特殊性質讓它們不適用，學會基本精神後可以**自己組合、截長補短**，或去找文獻上更合適的方法。

---

## 2. Bisection Method（二分法）

[▶ 01:32](https://youtu.be/pj94s2dW10Y?t=92)（講義 pp. 1–2）

**Step 1：找一個端點異號的子區間** $\left(a,b\right)$，使 $f\left(a\right)\cdot f\left(b\right)<0$。

為什麼？**中間值定理**（intermediate value theorem）：$f$ 在 $\left[a,b\right]$ 連續，則 $f\left(a\right)$ 與 $f\left(b\right)$ 之間任一條水平線 $y=K$ 一定和曲線在 $\left(a,b\right)$ 內相交。取 $K=0$：端點一正一負 ⇒ $\left(a,b\right)$ 內**至少有一個根**。

[▶ 03:02](https://youtu.be/pj94s2dW10Y?t=182) 【口頭】更精確地說，連續曲線從負走到正，穿過 $y=0$ 的次數一定是**奇數**次（1、3、5、…），所以「至少一個根」。

**Step 2：取中點、判斷正負**（[▶ 03:33](https://youtu.be/pj94s2dW10Y?t=213)）。算 $f\left(\frac{a+b}{2}\right)$，它一定和其中一個端點**異號**：

$$
\text{new }\left(a,b\right)=
\begin{cases}
\left(a,\ \dfrac{a+b}{2}\right) & \text{if } f\left(\dfrac{a+b}{2}\right)\cdot f\left(a\right)<0\\
\left(\dfrac{a+b}{2},\ b\right) & \text{otherwise}
\end{cases}
$$

保留異號那一半（至少有一個根）；同號那一半可能沒有根、也可能有偶數個根，**不予考慮**。每做一次，區間剩一半。

**Step 3：重複 Step 2**，直到 $\left|f\left(\frac{a+b}{2}\right)\right|<\varepsilon$（[▶ 05:36](https://youtu.be/pj94s2dW10Y?t=336)）。因為有 rounding error，很難剛好找到函數值「不多不少是 0」的點，所以要設一個**誤差容忍度**（error tolerance），例如 $10^{-10}$、$10^{-12}$。

**誤差上界**（[▶ 06:38](https://youtu.be/pj94s2dW10Y?t=398)，講義 p. 2）：若 $f\in C\left[a,b\right]$，$P_n$ 是第 $n$ 次迭代的中點，則

$$
\left|P_n-x_0\right|\le\frac{b-a}{2^n}\ \xrightarrow{n\to\infty}\ 0 .
$$

每次砍半，$n$ 次後剩 $\left(b-a\right)/2^n$。

[▶ 07:08](https://youtu.be/pj94s2dW10Y?t=428) 【口頭】程式不難寫：先 try and error 找到端點異號的區間，然後不斷取中點、丟掉一半。

---

## 3. Fixed-Point Method（固定點法）

[▶ 07:38](https://youtu.be/pj94s2dW10Y?t=458)（講義 p. 3）

**定義**：給定 $g\left(x\right)$，若 $g\left(x_0\right)=x_0$（代進去出來還是自己），$x_0$ 稱為 $g$ 的 **fixed point**。

**和求根的關係**：令

$$
g\left(x\right)\equiv x+f\left(x\right),
$$

則 $f\left(x_0\right)=0 \iff g\left(x_0\right)=x_0$。**找 $f$ 的根 = 找 $g$ 的 fixed point。**

**流程**（[▶ 08:38](https://youtu.be/pj94s2dW10Y?t=518)）：

1. 隨便猜一個初猜值 $P_0$。
2. $P_1=g\left(P_0\right)=P_0+f\left(P_0\right)$；若 $P_1=P_0$ 就找到了。通常不會猜中，就把 $P_1$ 當下一次的猜測：
   $$P_n=g\left(P_{n-1}\right)=P_{n-1}+f\left(P_{n-1}\right).$$
3. 當 $\left|P_n-g\left(P_n\right)\right|<\varepsilon$ 時停止，取 $x_0\approx P_n$（一樣因為 rounding error，不會剛好是 0）。

**圖解**（[▶ 11:17](https://youtu.be/pj94s2dW10Y?t=677)）：畫 $y=g\left(x\right)$ 和 $y=x$，兩線交點就是 fixed point。從 $P_0$ 往上到曲線得高度 $g\left(P_0\right)$，水平走到 $y=x$ 上，該點的 $x$ 座標就是 $P_1=g\left(P_0\right)$；再往上到曲線、再水平走到對角線……一步步逼近交點。

[▶ 12:48](https://youtu.be/pj94s2dW10Y?t=768) 這方法有兩個問題：

1. $g$ 一定和 $y=x$ 有交點嗎？（$f$ 一定有根嗎？）
2. 這樣迭代一定收斂嗎？圖上舉的是會收斂的例子，但**更多時候其實不收斂**。

---

## 4. Fixed-Point Theorems：存在、唯一、收斂

[▶ 13:18](https://youtu.be/pj94s2dW10Y?t=798)（講義 p. 4）老師只做觀念介紹，嚴格證明請看教科書。

**(1) 存在性**（[▶ 13:48](https://youtu.be/pj94s2dW10Y?t=828)）：若 $g\in C\left[a,b\right]$，且對所有 $x\in\left[a,b\right]$ 都有 $g\left(x\right)\in\left[a,b\right]$，則 $g$ 在 $\left[a,b\right]$ 內有 fixed point。

圖形直覺：$x$ 和 $g\left(x\right)$ 都在 $\left[a,b\right]$，等於在正方形 $\left[a,b\right]\times\left[a,b\right]$ 裡從左邊畫一條連續曲線到右邊，**無論如何都會碰到對角線** $y=x$。

[▶ 14:49](https://youtu.be/pj94s2dW10Y?t=889) 提醒：這是**充分條件**，不是必要條件。不滿足時不一定沒有 fixed point。

**(2) 唯一性**（[▶ 15:19](https://youtu.be/pj94s2dW10Y?t=919)）：在 (1) 之外，若 $g'$ 在 $\left[a,b\right]$ 存在，且存在 $k$，$0<k<1$，使

$$
\left|g'\left(x\right)\right|\le k<1\quad\forall x\in\left(a,b\right),
$$

則 fixed point **唯一**。

- 【口頭】為什麼數值上在乎唯一性？迭代是「猜→修正→再猜」，若有兩個以上答案，電腦有時收斂到 A、有時收斂到 B，再加上 rounding error 干擾，不容易得到想要的答案。最好只有唯一一個目標。
- 圖形直覺（[▶ 16:53](https://youtu.be/pj94s2dW10Y?t=1013)）：第一次與 $y=x$ 相交時斜率小於 1；要再交第二次，曲線勢必要「拉上來」，斜率就會超過 1。斜率被限制在 1 以內，就不可能交第二次。
- 一樣只是**充分條件**。

**(3) 收斂性**（[▶ 17:53](https://youtu.be/pj94s2dW10Y?t=1073)）：在上述條件下，fixed-point 迭代會收斂，且

$$
\left|P_n-x_0\right|\le k^n\left|P_0-x_0\right|\ \xrightarrow{n\to\infty}\ 0\qquad\left(k<1\right).
$$

$\left|P_0-x_0\right|$ 是第一次亂猜的誤差；每迭代一次誤差最多乘上 $k$。迭代到何時停止看誤差容忍度。這一條在第 6 節會證明。

---

## 5. 收斂與收斂速度的定義

### 5.1 數列收斂的 ε–N 定義

[▶ 19:24](https://youtu.be/pj94s2dW10Y?t=1164)（講義 p. 4）迭代法都會產生數列 $\left\{P_n\right\}_{n=0}^{\infty}$，我們希望它收斂到根。

**定義**：若對任意 $\varepsilon>0$，都存在正數 $N\left(\varepsilon\right)$，使所有 $n>N\left(\varepsilon\right)$ 都有 $\left|P_n-x_0\right|<\varepsilon$，就說 $P_n$ 收斂到 $x_0$，寫成 $\displaystyle\lim_{n\to\infty}P_n=x_0$。

白話：你指定任何誤差容忍度，我都能找到第 $N$ 項，**之後每一項**和收斂值的差都小於它；容忍度越小，$N$ 可能越後面。

**例**（[▶ 20:57](https://youtu.be/pj94s2dW10Y?t=1257)）：$P_n=\dfrac{n+1}{n}$（$P_1=2,\ P_2=\tfrac32,\ P_3=\tfrac43,\dots$），證明 $\lim P_n=1$。

選 $N=1/\varepsilon$（例如 $\varepsilon=0.01$ 時 $N=100$，$\varepsilon=0.001$ 時 $N=1000$）。對 $n>N$：

$$
\left|P_n-x_0\right|=\left|\frac{n+1}{n}-1\right|=\frac1n<\frac1N=\varepsilon .
$$

### 5.2 收斂階數 α 與 asymptotic error constant λ

[▶ 22:31](https://youtu.be/pj94s2dW10Y?t=1351)（講義 p. 5）**有收斂是一回事，多快收斂又是另一回事。**

**定義**：$\left\{P_n\right\}$ 收斂到 $x_0$。若存在 $\lambda,\alpha>0$ 使

$$
\lim_{n\to\infty}\frac{\left|P_{n+1}-x_0\right|}{\left|P_n-x_0\right|^{\alpha}}=\lambda,
$$

就說數列以 **$\alpha$ 階**（order $\alpha$）收斂到 $x_0$，**asymptotic error constant** 為 $\lambda$。$\alpha$ 越大，收斂越快。

**直覺**（[▶ 23:31](https://youtu.be/pj94s2dW10Y?t=1411)）：大約 $\left|e_{n+1}\right|\sim\left|e_n\right|^{\alpha}$。若某次誤差是 $O\left(10^{-2}\right)$：

| $\alpha$ | 下一次誤差 | 再下一次 |
|---|---|---|
| 1（線性 linear） | $O\left(10^{-2}\right)$ | $O\left(10^{-2}\right)$ |
| 2（二階 quadratic） | $O\left(10^{-4}\right)$ | $O\left(10^{-8}\right)$ |

- **線性收斂** $\alpha=1$：大部分方法都是。例如 Bisection 每次誤差減半，$0.1\to0.05\to0.025\to0.0125$，都還在 $10^{-2}$ 這個 order，要迭代很多次才能從 $10^{-2}$ 降到 $10^{-3}$。
- **Fixed-Point**：收斂速度隨題目的 $f$ 而不同（第 6 節）。
- **二階收斂** $\alpha=2$：Newton-Raphson 保證**至少**二階，非常快。
- **Superlinear**（[▶ 25:01](https://youtu.be/pj94s2dW10Y?t=1501)）：講義定義為 $\alpha=1$ 但 $\lambda=0$，雖然只是線性，趨近 0 的速度還是蛮快的。

> 以下**不是逐字稿內容**，是依講義定義推論的：第 8 節的 Secant 法收斂階數是 $1.62$，同時也被稱為 superlinear。兩者不矛盾——若 $\left|e_{n+1}\right|\approx\lambda\left|e_n\right|^{1.62}$，則以 $\alpha=1$ 檢查時 $\left|e_{n+1}\right|/\left|e_n\right|\approx\lambda\left|e_n\right|^{0.62}\to0$，正好符合「$\alpha=1$ 且 $\lambda=0$」。

---

## 6. Fixed-Point Method 的收斂階數定理與證明

[▶ 25:31](https://youtu.be/pj94s2dW10Y?t=1531)（講義 pp. 6–7）

**定理**：令 $g\in C^r\left[a,b\right]$，$x_0=g\left(x_0\right)$，$x_0\in\left[a,b\right]$。若

$$
g'\left(x_0\right)=g''\left(x_0\right)=\cdots=g^{\left(r-1\right)}\left(x_0\right)=0\quad\text{但}\quad g^{\left(r\right)}\left(x_0\right)\ne0,
$$

則存在 $\delta>0$，只要 $P_0\in\left[x_0-\delta,\ x_0+\delta\right]$：

1. $\left\{P_n\right\}$ 以 **$r$ 階**收斂到 $x_0$；
2. 若 $\left|g^{\left(r\right)}\left(x\right)\right|\le M$ 於 $\left[x_0-\delta,x_0+\delta\right]$，則
$$\left|P_{n+1}-x_0\right|<\frac{M}{r!}\left|P_n-x_0\right|^r .$$

[▶ 27:34](https://youtu.be/pj94s2dW10Y?t=1654) 因為 $g=x+f$，不同的 $f$ 給出不同的 $g$，$g$ 在 fixed point 上的各階微分是否為 0 **因題目而異**，所以 $r$ 也因題目而異——fixed-point 法用在不同問題上收斂速度不同。

**證明**（[▶ 28:06](https://youtu.be/pj94s2dW10Y?t=1686)）：先假設數列已經收斂，只證速度。

定義第 $n$ 次誤差 $e_n\equiv P_n-x_0$，所以 $P_n=x_0+e_n$。收斂 ⇒ $n$ 夠大時 $e_n$ 很小，落在泰勒級數的收斂半徑內，可把 $g$ 對 $x_0$ 展開到 $r-1$ 次，餘項用 **Lagrange remainder**（微分形式）：

$$
P_{n+1}=g\left(P_n\right)=g\left(x_0+e_n\right)
=g\left(x_0\right)+e_n g'\left(x_0\right)+\frac{e_n^2}{2!}g''\left(x_0\right)+\cdots+\frac{e_n^{r-1}}{\left(r-1\right)!}g^{\left(r-1\right)}\left(x_0\right)+\frac{e_n^r}{r!}g^{\left(r\right)}\left(\xi\right),
$$

其中 $\xi$ 介於 $x_0$ 與 $x_0+e_n$ 之間。

【口頭】[▶ 29:37](https://youtu.be/pj94s2dW10Y?t=1777) 老師提到「前面介紹過」單變數泰勒展開的 remainder 有積分形式與微分形式兩種寫法，這裡用微分形式。

代入條件：$g\left(x_0\right)=x_0$，中間各項都是 0：

$$
P_{n+1}=x_0+\frac{e_n^r}{r!}g^{\left(r\right)}\left(\xi\right)
\ \Longrightarrow\
\underbrace{P_{n+1}-x_0}_{e_{n+1}}=\frac{e_n^r}{r!}g^{\left(r\right)}\left(\xi\right).
$$

所以

$$
\frac{\left|e_{n+1}\right|}{\left|e_n\right|^r}=\frac{1}{r!}\left|g^{\left(r\right)}\left(\xi\right)\right|<\frac{M}{r!}.
$$

和 5.2 的定義比較，$\alpha=r$，asymptotic error constant 小於 $M/r!$。∎

**實務上一般當作一階方法**（[▶ 32:39](https://youtu.be/pj94s2dW10Y?t=1959)，講義 p. 7）：$x_0$ 是未知數，根本無從判斷 $g'\left(x_0\right)$ 是不是 0。一般情況 $g'\left(x_0\right)\ne0$，即 $r=1$，所以 **fixed-point 法視為一階方法**；除非運氣好碰到特殊的 $f$ 讓 $g'\left(x_0\right)=0$，才有二階。

**$r=1$ 時回到第 4 節的收斂式**（[▶ 34:10](https://youtu.be/pj94s2dW10Y?t=2050)）：若 $\left|g'\left(x\right)\right|\le k$，代入定理（$r=1$、$1!=1$、$M=k$）：

$$
\left|P_{n+1}-x_0\right|<k\left|P_n-x_0\right|
\ \Longrightarrow\
\left|P_n-x_0\right|<k^n\left|P_0-x_0\right| .
$$

每迭代一次乘一個 $k$，$n$ 次後乘 $k^n$。$k<1$ ⇒ 趨近 0。

**套用時的問題**（[▶ 35:45](https://youtu.be/pj94s2dW10Y?t=2145)，講義 p. 7）：

- 不知道 $x_0$ 在哪；
- 不知道 $\delta$ 多大（甚至不知道 $\delta$ 和 $f$ 的關係）；
- 不知道 $r$ 是多少。

初猜值沒落在 $\left[x_0-\delta,x_0+\delta\right]$ 就不保證收斂。【口頭】程式怎麼跑都跑不出答案時，就多猜幾個初猜值；實在不行只好換方法。

**結論**（[▶ 37:18](https://youtu.be/pj94s2dW10Y?t=2238)）：fixed-point 法**至少一階**，但初猜值需要 try and error。

---

## 7. Newton-Raphson Method

### 7.1 設計一個 g′(x₀)=0 的 g 函數

[▶ 37:18](https://youtu.be/pj94s2dW10Y?t=2238)（講義 p. 8）Newton-Raphson 是 fixed-point 法的延伸。想法：能不能對任意 $f$ 設計一個新的 $g$，**在不知道根的情況下**保證 $g'\left(x_0\right)=0$？這樣由第 6 節的定理，至少是二階收斂。

令

$$
g\left(x\right)=x-\varphi\left(x\right)f\left(x\right)
$$

（舊的 fixed-point 法相當於 $\varphi\equiv-1$；現在放大自由度，讓 $\varphi$ 是任意函數）。則

$$
g'\left(x\right)=1-\varphi'\left(x\right)f\left(x\right)-\varphi\left(x\right)f'\left(x\right).
$$

代 $x=x_0$，因 $f\left(x_0\right)=0$：

$$
g\left(x_0\right)=x_0-\varphi\left(x_0\right)\cdot0=x_0,\qquad
g'\left(x_0\right)=1-\varphi\left(x_0\right)f'\left(x_0\right).
$$

希望 $g'\left(x_0\right)=0$，最自然的選擇是

$$
\varphi\left(x\right)=\frac{1}{f'\left(x\right)}
\ \Longrightarrow\
g\left(x\right)=x-\frac{f\left(x\right)}{f'\left(x\right)} .
$$

這個 $g$ 保證 $g\left(x_0\right)=x_0$ 且 $g'\left(x_0\right)=0$，不需要知道 $x_0$。

**步驟**（[▶ 41:26](https://youtu.be/pj94s2dW10Y?t=2486)）：

1. 初猜值 $P_0$。
2. $\displaystyle P_{n+1}=g\left(P_n\right)=P_n-\frac{f\left(P_n\right)}{f'\left(P_n\right)}$，直到 $\left|P_{n+1}-P_n\right|$ 小於誤差容忍度。

對照舊的 fixed-point：$P_{n+1}=P_n+f\left(P_n\right)$。

### 7.2 切線的幾何意義與 f′(Pₙ)=0 的失效

[▶ 42:28](https://youtu.be/pj94s2dW10Y?t=2548)（講義 p. 9）在 $\left(P_n,f\left(P_n\right)\right)$ 畫切線：

$$
\frac{y-f\left(P_n\right)}{x-P_n}=f'\left(P_n\right).
$$

令 $y=0$ 求和 $x$ 軸的交點：$x=P_n-\dfrac{f\left(P_n\right)}{f'\left(P_n\right)}=P_{n+1}$。**下一個猜測 = 切線與 $x$ 軸的交點。** 猜不對就在新點再畫切線，不斷迭代。

**最怕分母 $f'\left(P_n\right)=0$**（[▶ 43:32](https://youtu.be/pj94s2dW10Y?t=2612)）：

- 數值上：【口頭】人還會想 $0/0$ 可能是無窮大、有限值或 0，但電腦只要分母是 0 就不會算。
- 幾何上：斜率 0 的切線是水平線，和 $x$ 軸沒有交點，找不到下一個猜測。

對策：換一個初猜值重新迭代；怎樣都避不開就換方法。

### 7.3 另一個角度：一階泰勒展開求修正量

[▶ 44:34](https://youtu.be/pj94s2dW10Y?t=2674)（講義 p. 9）第 $n$ 次猜 $P_n$，$f\left(P_n\right)\ne0$（或大於容忍度），要修正 $\delta P$，希望修正後剛好 $f\left(P_n+\delta P\right)=0$。修正量小 ⇒ 泰勒展開只留線性項：

$$
f\left(P_n+\delta P\right)\approx f\left(P_n\right)+\delta P\cdot f'\left(P_n\right)=0
\ \Longrightarrow\
\delta P=-\frac{f\left(P_n\right)}{f'\left(P_n\right)},
$$

$P_{n+1}=P_n+\delta P$，正是 Newton-Raphson 公式。

### 7.4 收斂定理與「先 Bisection 再 Newton」

[▶ 46:35](https://youtu.be/pj94s2dW10Y?t=2795)（講義 p. 10）fixed-point 定理對 Newton-Raphson 一樣適用（它就是 fixed-point 的延伸）。另外：

**定理**：若 $f\in C^2\left[a,b\right]$，$f\left(x_0\right)=0$ 且 $f'\left(x_0\right)\ne0$（$x_0$ 是**單根** simple root），則存在 $\delta>0$，只要 $P_0\in\left[x_0-\delta,x_0+\delta\right]$，Newton-Raphson 產生的數列**至少以二階**收斂到 $x_0$。

**問題 1**（[▶ 47:37](https://youtu.be/pj94s2dW10Y?t=2857)）：和 fixed-point 一樣——不知道 $x_0$、不知道 $\delta$，初猜值怎麼落進這個小區間？答案是**初猜值要夠準**。

**實務做法**（[▶ 48:08](https://youtu.be/pj94s2dW10Y?t=2888)）：先用收斂慢但**保證收斂**的低階方法（如 Bisection）迭代幾次，把根「逼」到有一定準確度——還不到可接受，但可能已落進那個小區間——再把這個值當 Newton-Raphson 的初猜值，切換過去以二階速度收斂。

### 7.5 重根：改求 μ = f/f′ 的根

**問題 2**（[▶ 49:40](https://youtu.be/pj94s2dW10Y?t=2980)）：二階收斂只針對單根。遇到**重根**，根上 $f'\left(x_0\right)=0$，附近 $f'\left(P_n\right)\approx0$，每次迭代都要除以很小的數。第 1 集講過：**除以很小的數會放大 rounding error**，收斂性變差。

**重根的定義**（[▶ 50:43](https://youtu.be/pj94s2dW10Y?t=3043)，講義 p. 10）：$f\in C^r\left[a,b\right]$ 有 $r$ 重根 $x_0$ 的**充分必要條件**是

$$
f\left(x_0\right)=f'\left(x_0\right)=\cdots=f^{\left(r-1\right)}\left(x_0\right)=0\quad\text{但}\quad f^{\left(r\right)}\left(x_0\right)\ne0 .
$$

**解法**（[▶ 51:15](https://youtu.be/pj94s2dW10Y?t=3075)）：Newton-Raphson 收斂不好時，很可能碰到重根。寫

$$
f\left(x\right)=\left(x-x_0\right)^r q\left(x\right),\qquad q\left(x_0\right)\ne0,
$$

定義

$$
\mu\left(x\right)\equiv\frac{f\left(x\right)}{f'\left(x\right)} .
$$

- $\mu\left(x_0\right)=0$：分子是「0 的 $r$ 次方」乘非零數，分母微分過一次是「0 的 $r-1$ 次方」，相除還是 0。所以 $x_0$ 也是 $\mu$ 的根。
- $\mu'\left(x_0\right)=\dfrac1r\ne0$：所以 $x_0$ 是 $\mu$ 的**單根**。

老師說這是簡單的微積分，請同學自己推。

> 以下**不是逐字稿內容**，是依講義 p. 10 的結論補的推導：
> $f'\left(x\right)=r\left(x-x_0\right)^{r-1}q\left(x\right)+\left(x-x_0\right)^r q'\left(x\right)$，所以
> $$\mu\left(x\right)=\frac{\left(x-x_0\right)q\left(x\right)}{r\,q\left(x\right)+\left(x-x_0\right)q'\left(x\right)} .$$
> 令 $h\left(x\right)=q\left(x\right)/\left[r\,q\left(x\right)+\left(x-x_0\right)q'\left(x\right)\right]$，則 $\mu=\left(x-x_0\right)h$，$\mu'\left(x_0\right)=h\left(x_0\right)=\dfrac{q\left(x_0\right)}{r\,q\left(x_0\right)}=\dfrac1r$。

既然是單根，就把 Newton-Raphson 用在 $\mu$ 上：$g\left(x\right)=x-\mu\left(x\right)/\mu'\left(x\right)$，**保證二階收斂**；$\mu$ 的根就是 $f$ 的根。

---

## 8. Secant Method（割線法）

### 8.1 用差分取代微分

[▶ 53:23](https://youtu.be/pj94s2dW10Y?t=3203)（講義 p. 11）Secant 是 Newton-Raphson 的變形，預告它是 superlinear。

動機：Newton-Raphson 要 $g=x-f/f'$（或重根時 $x-\mu/\mu'$），拿到題目的 $f$ 後**必須手動推導微分**才能寫程式，有點麻烦。能不能避開？

微分的定義是兩個很近的點的函數差除以距離、距離趨近 0 的極限。迭代數列收斂時，相鄰點越來越近，所以用**差分**近似微分：

$$
f'\left(P_n\right)\approx\frac{f\left(P_n\right)-f\left(P_{n-1}\right)}{P_n-P_{n-1}} .
$$

**步驟**（[▶ 55:56](https://youtu.be/pj94s2dW10Y?t=3356)）：

1. 取**兩個**初猜值 $P_0$、$P_1$（都隨便猜）。
2. $$P_{n+1}=P_n-f\left(P_n\right)\cdot\frac{P_n-P_{n-1}}{f\left(P_n\right)-f\left(P_{n-1}\right)} .$$

它要用前兩個答案 $P_n$、$P_{n-1}$ 算下一個（老師稱「二階的差分公式」）：$P_0,P_1\to P_2$，$P_1,P_2\to P_3$，依此類推。

優點：不用推導微分。疑問：把微分換成差分，還有二階收斂嗎？

### 8.2 收斂階數定理與誤差式推導

[▶ 56:57](https://youtu.be/pj94s2dW10Y?t=3417)（講義 pp. 11–13）

**定理**：令 $f\in C^2\left[a,b\right]$，存在 $x_0\in\left[a,b\right]$ 使 $f\left(x_0\right)=0$，且 $f'\left(x_0\right)\ne0$（單根）、$f''\left(x_0\right)\ne0$。則 Secant 迭代以 $\dfrac{1+\sqrt5}{2}\approx1.62$ 階收斂到 $x_0$（superlinear）——比線性快，比二階慢一點。

**證明 Step 1：誤差遞迴**（[▶ 57:27](https://youtu.be/pj94s2dW10Y?t=3447)）。令 $e_n=P_n-x_0$。迭代式兩邊減 $x_0$；分子 $P_n-P_{n-1}$ 加減 $x_0$ 得 $e_n-e_{n-1}$：

$$
e_{n+1}=e_n-f\left(P_n\right)\cdot\frac{e_n-e_{n-1}}{f\left(P_n\right)-f\left(P_{n-1}\right)} .
$$

**Step 2：泰勒展開**（[▶ 58:27](https://youtu.be/pj94s2dW10Y?t=3507)）。假設數列收斂、$n$ 夠大，$e_n$ 落在收斂半徑內。對 $x_0$ 展開，第一項 $f\left(x_0\right)=0$（以下 $f',f''$ 都在 $x_0$ 取值）：

$$
f\left(P_n\right)=f\left(x_0+e_n\right)\approx f'e_n+\frac{1}{2!}f''e_n^2+\cdots,\qquad
f\left(P_{n-1}\right)\approx f'e_{n-1}+\frac{1}{2!}f''e_{n-1}^2+\cdots
$$

相減：

$$
f\left(P_n\right)-f\left(P_{n-1}\right)\approx f'\left(e_n-e_{n-1}\right)+\frac12f''\left(e_n^2-e_{n-1}^2\right)+\cdots
$$

**Step 3：除以 $e_n-e_{n-1}$ 再取倒數**（[▶ 1:00:02](https://youtu.be/pj94s2dW10Y?t=3602)）。用 $a^2-b^2=\left(a+b\right)\left(a-b\right)$：

$$
\frac{f\left(P_n\right)-f\left(P_{n-1}\right)}{e_n-e_{n-1}}\approx f'+\frac12f''\left(e_n+e_{n-1}\right)+\cdots
=f'\left[1+\frac12\frac{f''}{f'}\left(e_n+e_{n-1}\right)+\cdots\right].
$$

取倒數；括號裡是「1 + 微小量」，用 $\dfrac{1}{1+x}\approx1-x$（$x$ 很小時的 leading order）：

$$
\frac{e_n-e_{n-1}}{f\left(P_n\right)-f\left(P_{n-1}\right)}\approx\frac{1}{f'}\left[1-\frac12\frac{f''}{f'}\left(e_n+e_{n-1}\right)+\cdots\right].
$$

同樣把 $f\left(P_n\right)$ 寫成

$$
f\left(P_n\right)\approx f'e_n\left[1+\frac12\frac{f''}{f'}e_n+\cdots\right].
$$

**Step 4：代回相乘**（[▶ 1:02:37](https://youtu.be/pj94s2dW10Y?t=3757)）。$f'$ 約掉：

$$
e_{n+1}\approx e_n-e_n\left[1+\frac12\frac{f''}{f'}e_n\right]\left[1-\frac12\frac{f''}{f'}\left(e_n+e_{n-1}\right)\right].
$$

兩個括號乘開只留到線性項（$x\cdot y$ 是誤差平方，屬高階項）：

$$
\left[\cdots\right]\left[\cdots\right]\approx1+\frac12\frac{f''}{f'}e_n-\frac12\frac{f''}{f'}\left(e_n+e_{n-1}\right).
$$

代回：$e_n$ 和 $-e_n\cdot1$ 抵消；$\frac12\frac{f''}{f'}e_n$ 兩項抵消；只剩 $-e_n\cdot\left(-\frac12\frac{f''}{f'}e_{n-1}\right)$，負負得正：

$$
\boxed{\,e_{n+1}\approx\frac12\frac{f''\left(x_0\right)}{f'\left(x_0\right)}\,e_n\,e_{n-1}\equiv C\,e_n e_{n-1}\,}
$$

成立條件（講義 p. 13）：$e_n,e_{n-1}$ 夠小（$n$ 夠大），且 $f'\left(x_0\right)$、$f''\left(x_0\right)$ 非零，所以 $C$ 是**非零常數**。

### 8.3 由 eₙ₊₁ ≈ C eₙ eₙ₋₁ 求出 α = (1+√5)/2

[▶ 1:05:09](https://youtu.be/pj94s2dW10Y?t=3909)（講義 p. 13）設 Secant 法收斂階數為 $\alpha$：

$$
\lim_{n\to\infty}\frac{\left|e_{n+1}\right|}{\left|e_n\right|^{\alpha}}=\lambda
\ \Longrightarrow\
\left|e_{n+1}\right|\approx\lambda\left|e_n\right|^{\alpha}.
$$

$n$ 夠大時相鄰兩項都滿足，所以也有 $\left|e_n\right|\approx\lambda\left|e_{n-1}\right|^{\alpha}$。除以 $\lambda$、兩邊取 $1/\alpha$ 次方：

$$
\left|e_{n-1}\right|\approx\left(\frac{\left|e_n\right|}{\lambda}\right)^{1/\alpha}.
$$

代入 $e_{n+1}=Ce_ne_{n-1}$：

$$
\lambda\left|e_n\right|^{\alpha}\approx C\left|e_n\right|\left(\frac{\left|e_n\right|}{\lambda}\right)^{1/\alpha}
\ \Longrightarrow\
\left|e_n\right|^{\alpha}\sim\left|e_n\right|^{1+1/\alpha}.
$$

兩邊次方要一樣：

$$
\alpha=1+\frac1\alpha\ \Longrightarrow\ \alpha^2-\alpha-1=0\ \Longrightarrow\ \alpha=\frac{1+\sqrt5}{2}\approx1.62 .
$$

**結論**（[▶ 1:07:45](https://youtu.be/pj94s2dW10Y?t=4065)）：Secant 若收斂，速度是 1.62 階：比線性快、比 Newton-Raphson 的二階慢一點，換來的是**不用推導微分**。

### 8.4 割線的幾何意義

[▶ 1:08:15](https://youtu.be/pj94s2dW10Y?t=4095)（講義 p. 14）兩個猜測 $P_{n-1}$、$P_n$ 都不對時，把兩點**連線**（割線）：

$$
\frac{y-f\left(P_n\right)}{x-P_n}=\frac{f\left(P_n\right)-f\left(P_{n-1}\right)}{P_n-P_{n-1}} .
$$

令 $y=0$ 得 $x$ 截距 $x=P_n-f\left(P_n\right)\cdot\dfrac{P_n-P_{n-1}}{f\left(P_n\right)-f\left(P_{n-1}\right)}$，和 Secant 公式完全一樣。**下一個猜測 = 割線與 $x$ 軸的交點**；再不對就用 $P_n$、$P_{n+1}$ 連線，交點逐步逼近根。

---

## 9. 四個方法小結

[▶ 1:09:16](https://youtu.be/pj94s2dW10Y?t=4156)（講義 p. 14）

| 方法 | 收斂階數 $\alpha$ | 初猜值 | 保證收斂？ |
|---|---|---|---|
| Bisection | 1（$\lambda=\tfrac12$：每次誤差比值 1/2） | 一個端點異號的區間 | **是**，根永遠夾在相鄰兩個點之間 |
| Fixed-Point | 一般為 1 | 1 個，要夠準 | 否 |
| Newton-Raphson | 2（單根） | 1 個，要夠準 | 否 |
| Secant | 1.62（單根） | 2 個，要夠準 | 否 |

只有 Bisection 保證收斂。前面提過，可以先用 Bisection 找一個「有點準但還不夠準」的答案，當後三個方法的初猜值。

【口頭】[▶ 1:10:46](https://youtu.be/pj94s2dW10Y?t=4246) **數值方法就是一套合理的邏輯**；如果有數學家幫忙證明它確實行得通更好。數值方法**沒有標準答案**，只要想得到一套合理的邏輯，就可以自己嘗試、設計自己的數值方法。

---

## 10. Secant + Bisection 混合法

[▶ 1:11:17](https://youtu.be/pj94s2dW10Y?t=4277)（講義 p. 15）本章最後是幾個**加速收斂或減少計算量**的小技巧。第一個是結合兩者優點：

- Bisection：要兩個端點異號，**保證收斂**，但慢。
- Secant：兩個初猜值隨便猜，1.62 階很快，但猜不準就**不保證收斂**。

**做法**：流程照 Secant，但借用 Bisection 的想法做小修改。

1. **Step 1**（[▶ 1:12:50](https://youtu.be/pj94s2dW10Y?t=4370)）：兩個初猜值 $a_0$、$b_0$ 不再隨便猜，要求 $f\left(a_0\right)\cdot f\left(b_0\right)<0$，根一定在 $\left(a_0,b_0\right)$ 之間。
2. **Step 2**：用 Secant 公式求割線交點
$$P_{n+1}=b_n-f\left(b_n\right)\cdot\frac{b_n-a_n}{f\left(b_n\right)-f\left(a_n\right)} .$$
3. **Step 3**（[▶ 1:13:54](https://youtu.be/pj94s2dW10Y?t=4434)）：原本 Secant 一定拿 $P_{n+1}$ 和 $P_n$ 連線——但為什麼不能和 $P_{n-1}$ 連？借用 Bisection：交點把區間切成兩部分（一般不等大），**看根落在哪一邊**，就選那一邊的端點來連線：
$$
\left(a_{n+1},b_{n+1}\right)=
\begin{cases}
\left(a_n,\ P_{n+1}\right) & \text{if } f\left(a_n\right)\cdot f\left(P_{n+1}\right)<0\\
\left(P_{n+1},\ b_n\right) & \text{if } f\left(b_n\right)\cdot f\left(P_{n+1}\right)<0
\end{cases}
$$

如此 **$x_0\in\left(a_{n+1},b_{n+1}\right)$ 永遠成立**，等於保證收斂。

**例**（[▶ 1:15:58](https://youtu.be/pj94s2dW10Y?t=4558)）：$f\left(a_0\right)<0$、$f\left(b_0\right)>0$。連線交點函數值為正 ⇒ 根在左邊，改和 $a_0$ 連線；下一個交點函數值為負 ⇒ 根在右邊，改和 $b_1$ 連線……逐步逼近根。

收斂速度會因為加入 Bisection 的觀念而有些變化；老師說有興趣可以自己寫程式測試（課堂沒有給出結論）。

---

## 11. Aitken's Δ² 法：加速收斂

[▶ 1:17:31](https://youtu.be/pj94s2dW10Y?t=4651)（講義 pp. 16–17）

**已知**：一個收斂到 $x_0$ 的數列 $\left\{P_n\right\}$。**目標**：嫌它太慢時，除了換更高階的方法重算，也可以對手上的數列做些加減乘除，得到一個**更快收斂到 $x_0$ 的新數列**。

**想法**（[▶ 1:18:35](https://youtu.be/pj94s2dW10Y?t=4715)）：數列收斂、$n$ 夠大時，相鄰誤差的比值差不多：

$$
\frac{P_{n+1}-x_0}{P_n-x_0}\approx\frac{P_{n+2}-x_0}{P_{n+1}-x_0}.
$$

假設等號成立，把 $x_0$ 當唯一未知數解出來：

$$
x_0\approx P_n-\frac{\left(P_{n+1}-P_n\right)^2}{P_{n+2}-2P_{n+1}+P_n} .
$$

> 以下**不是逐字稿內容**，是依講義式子補的中間步驟：交叉相乘 $\left(P_{n+1}-x_0\right)^2=\left(P_n-x_0\right)\left(P_{n+2}-x_0\right)$，展開後 $x_0^2$ 消去：$P_{n+1}^2-2P_{n+1}x_0=P_nP_{n+2}-\left(P_n+P_{n+2}\right)x_0$，得 $x_0=\dfrac{P_nP_{n+2}-P_{n+1}^2}{P_{n+2}-2P_{n+1}+P_n}$，再整理成上式。

不會剛好等於 $x_0$，但期待更接近。定義新數列

$$
\hat P_n\equiv P_n-\frac{\left(P_{n+1}-P_n\right)^2}{P_{n+2}-2P_{n+1}+P_n}=P_n-\frac{\left(\Delta P_n\right)^2}{\Delta^2P_n},
$$

其中（[▶ 1:20:11](https://youtu.be/pj94s2dW10Y?t=4811)）

$$
\Delta P_n\equiv P_{n+1}-P_n,\qquad
\Delta^2P_n\equiv\Delta\left(\Delta P_n\right)=\Delta P_{n+1}-\Delta P_n=P_{n+2}-2P_{n+1}+P_n,\qquad
\Delta^kP_n\equiv\Delta\left(\Delta^{k-1}P_n\right).
$$

分母是 $\Delta^2P_n$、分子是 $\left(\Delta P_n\right)^2$，所以叫 **Δ² 法**。每三個舊點算一個新點：$P_0,P_1,P_2\to\hat P_0$；$P_1,P_2,P_3\to\hat P_1$……

**定理**（[▶ 1:21:11](https://youtu.be/pj94s2dW10Y?t=4871)，講義 p. 16）：若 $\displaystyle\lim_{n\to\infty}\frac{P_{n+1}-x_0}{P_n-x_0}=\lambda$，$\left|\lambda\right|<1$（舊數列一階收斂），且 $P_n-x_0\ne0$ 對所有 $n$，則 $\left\{\hat P_n\right\}$ 比 $\left\{P_n\right\}$ 更快收斂：

$$
\lim_{n\to\infty}\frac{\hat P_n-x_0}{P_n-x_0}=0 .
$$

（分子遠小於分母：新數列比較準。）

**例**（[▶ 1:22:13](https://youtu.be/pj94s2dW10Y?t=4933)，講義 p. 17）：$f\left(x\right)=\sin x-x+0.1$，用 fixed-point 法，初猜值 $P_0=0.5$。半對數圖（縱軸誤差取對數，橫軸迭代次數）上方形是舊數列、三角形是新數列，兩者都趨近 0，新數列快得多。

- 目標準確度 $10^{-6}$：舊數列迭代到 30 次都還達不到；新數列大約第 15 個就達到。
- 要 $\hat P_{15}$ 需要 $P_{15},P_{16},P_{17}$，所以舊數列只要算到第 17 次。

**邊算邊加速**（[▶ 1:23:46](https://youtu.be/pj94s2dW10Y?t=5026)）：不是一口氣把舊數列全算完再算新的。算完 $P_0,P_1,P_2$ 就馬上算 $\hat P_0$；再算 $P_3$ 就能算 $\hat P_1$；算 $P_4$ 就能算 $\hat P_2$……

---

## 12. Horner's Method：快速計算多項式值與微分值

[▶ 1:24:16](https://youtu.be/pj94s2dW10Y?t=5056)（講義 pp. 17–18）

【口頭】工程上常要算多項式的值或求多項式的根；用求根法求多項式的根時，也經常要算多項式值。一項一項算計算量很大。更少的計算次數不只**更有效率**，累積的 rounding error 也更少，**更準確**。

**設定**：$P_n\left(x\right)=a_nx^n+a_{n-1}x^{n-1}+\cdots+a_1x+a_0$。用 Newton-Raphson 求根時，需要在目前猜測 $c$ 上算 $P_n\left(c\right)$ 和 $P_n'\left(c\right)$。

> 【口頭】[▶ 1:25:50](https://youtu.be/pj94s2dW10Y?t=5150) 符號注意：這裡的 $P_n$ 是 **$n$ 次多項式**（P 代表 polynomial），不是前面「第 $n$ 次迭代的點」。

**直接計算的成本**（[▶ 1:26:21](https://youtu.be/pj94s2dW10Y?t=5181)）：第一項 $a_nx^n$ 需 $n$ 個乘法，第二項 $n-1$ 個，…，$a_1x$ 需 1 個：

$$
n+\left(n-1\right)+\cdots+1=\frac{n\left(n+1\right)}{2}\ \text{個乘法}\ \left(\sim n^2\right),\qquad n\ \text{個加法}.
$$

**Horner's method**（[▶ 1:27:23](https://youtu.be/pj94s2dW10Y?t=5243)）：倒著算一個數列 $b_k$：

$$
b_n=a_n,\qquad b_k=a_k+b_{k+1}\cdot c,\quad k=n-1,\dots,1,0 .
$$

最後的 $b_0=P_n\left(c\right)$。迴圈 $n$ 次、每次一乘一加，只需 **$n$ 個乘法、$n$ 個加法**。

老師說這就是中學學過的除法直式（中文名稱老師稱為「長除法」，⚠️ 待確認）。

**例**（[▶ 1:28:59](https://youtu.be/pj94s2dW10Y?t=5339)，講義 p. 18）：$P_4\left(x\right)=2x^4-3x^2+3x-4$，求 $P_4\left(-2\right)$ 與 $P_4'\left(-2\right)$。係數依序寫下（缺的 $x^3$ 項補 0），$c=-2$：

| | $a_4$ | $a_3$ | $a_2$ | $a_1$ | $a_0$ |
|---|---|---|---|---|---|
| 係數 | 2 | 0 | −3 | 3 | −4 |
| $\times c$ | | −4 | 8 | −10 | 14 |
| $b_k$ | $b_4=2$ | $b_3=-4$ | $b_2=5$ | $b_1=-7$ | $b_0=\mathbf{10}$ |
| $\times c$ | | −4 | 16 | −42 | |
| 第二輪 | 2 | −8 | 21 | $\mathbf{-49}$ | |

- $b_3=0+2\cdot\left(-2\right)=-4$；$b_2=-3+\left(-4\right)\left(-2\right)=5$；$b_1=3+5\cdot\left(-2\right)=-7$；$b_0=-4+\left(-7\right)\left(-2\right)=10$。
- 對 $b_4,\dots,b_1$ 再做一次：$2$；$-4+2\cdot\left(-2\right)=-8$；$5+\left(-8\right)\left(-2\right)=21$；$-7+21\cdot\left(-2\right)=-49$。

所以 $P_4\left(-2\right)=10$，$P_4'\left(-2\right)=-49$。

> ⚠️ 逐字稿缺字：[▶ 1:30:00](https://youtu.be/pj94s2dW10Y?t=5400) 字幕「-7乘2是正14」應為 $-7\times\left(-2\right)=14$（依講義 p. 18 表格）。

**為什麼第二輪得到微分**（[▶ 1:30:32](https://youtu.be/pj94s2dW10Y?t=5432)，講義 p. 18）：$b_1,\dots,b_n$ 是除以 $\left(x-c\right)$ 的**商**的係數，$b_0$ 是**餘數**。定義

$$
Q\left(x\right)=b_nx^{n-1}+b_{n-1}x^{n-2}+\cdots+b_2x+b_1,
$$

則

$$
P_n\left(x\right)=\left(x-c\right)Q\left(x\right)+b_0 .
$$

- 代 $x=c$：第一項為 0 ⇒ $P_n\left(c\right)=b_0$。
- 兩邊微分：$P_n'\left(x\right)=Q\left(x\right)+\left(x-c\right)Q'\left(x\right)$，代 $x=c$ ⇒ $P_n'\left(c\right)=Q\left(c\right)$，也就是對 $Q$ 再做一次 Horner。

**證明**（[▶ 1:31:34](https://youtu.be/pj94s2dW10Y?t=5494)）：把 $Q$ 代入右手邊、和 $x-c$ 乘開再加 $b_0$，兩邊都是 $n$ 次多項式，**對應項係數必須相等**。寫下所有係數相等的關係並整理，就是 $b_n=a_n$、$b_k=a_k+b_{k+1}c$。

> 以下**不是逐字稿內容**，是依上式展開推的：$\left(x-c\right)Q\left(x\right)+b_0=b_nx^n+\sum_{k=1}^{n-1}\left(b_k-c\,b_{k+1}\right)x^k+\left(b_0-c\,b_1\right)$。比較 $x^n$：$a_n=b_n$；比較 $x^k$（$0\le k\le n-1$）：$a_k=b_k-c\,b_{k+1}$，即 $b_k=a_k+b_{k+1}c$。

【講義補充】講義 p. 18 還有 **Müller's method**（取三個實數或複數初猜值，用通過三點的二次多項式之根當下一個猜測，類比 Secant 用通過兩點的直線），本集沒講。

---

## 13. Bairstow's Method：實係數多項式的共軛複根

### 13.1 改找二次因式：商與餘式的係數遞迴

[▶ 1:32:38](https://youtu.be/pj94s2dW10Y?t=5558)（講義 p. 19）實係數多項式的根可能是實根，也可能是複根（complex root）；複根一定成**共軛**對出現。前面四個方法只能找實根，要找共軛複根得設計新方法。

**想法**：若 $z=a+ib$ 是根，$\bar z=a-ib$ 也是根，所以 $P_n\left(z\right)$ 有實係數二次因式

$$
\left(z-a-ib\right)\left(z-a+ib\right)=z^2-2az+a^2+b^2 .
$$

把「找複根」改成「**找實數 $\alpha,\beta$ 使 $z^2-\alpha z-\beta$ 是 $P_n\left(z\right)$ 的因式**」。找到任一個二次因式，用公式解就得到兩個根（可能相異實根、重根或共軛複根）。

**除法**（[▶ 1:34:10](https://youtu.be/pj94s2dW10Y?t=5650)）：$P_n\left(z\right)=a_nz^n+\cdots+a_1z+a_0$ 除以 $z^2-\alpha z-\beta$：

$$
P_n\left(z\right)=\left(z^2-\alpha z-\beta\right)Q_{n-2}\left(z\right)+R_1\left(z\right),
$$
$$
Q_{n-2}\left(z\right)=b_nz^{n-2}+b_{n-1}z^{n-3}+\cdots+b_3z+b_2,\qquad R_1\left(z\right)=b_1\left(z-\alpha\right)+b_0 .
$$

把 $Q$、$R_1$ 代入右邊乘開，兩邊對應項係數相等，整理得

$$
b_{n+2}=b_{n+1}=0,\qquad b_k=a_k+\alpha\,b_{k+1}+\beta\,b_{k+2},\quad k=n,n-1,\dots,1,0 .
$$

【口頭】[▶ 1:35:42](https://youtu.be/pj94s2dW10Y?t=5742) 多定義 $b_{n+1}$、$b_{n+2}$ 是一個小技巧：這樣「係數相等」整理出來的一堆條件可以寫成**單一一條簡潔的遞迴式**。

**目標**（[▶ 1:36:13](https://youtu.be/pj94s2dW10Y?t=5773)）：找 $\left(\alpha,\beta\right)$ 使餘式為 0，即 $b_0=b_1=0$。

### 13.2 執行步驟

[▶ 1:36:45](https://youtu.be/pj94s2dW10Y?t=5805)（講義 pp. 20, 23）

1. 隨便猜一組實數 $\left(\alpha_0,\beta_0\right)$。
2. 用遞迴算出 $\left\{b_k\right\}_{k=0}^{n+2}$；若 $b_0=b_1=0$ 就找到二次因式了。
3. 否則用 $b_k$ 與目前的 $\alpha_i,\beta_i$ 算數列 $c_k$：
$$c_{n+1}=c_{n+2}=0,\qquad c_k=b_{k+1}+\alpha_i\,c_{k+1}+\beta_i\,c_{k+2}.$$
4. 算 $J=c_0c_2-c_1^2$，修正：
$$
\alpha_{i+1}=\alpha_i+\frac{c_1b_1-c_2b_0}{J},\qquad
\beta_{i+1}=\beta_i+\frac{c_1b_0-c_0b_1}{J}.
$$
回到 2，直到找到二次因式。

> 講義 pp. 20、23 的 Step 3 寫成「$c_{n+1}=c_n=0$，$k=n-1,\dots,0$」，p. 22 的 Summary 寫成「$c_k=0$ for $k=n+1,n+2$，遞迴 $k=n,\dots,0$」。兩者一致：由後者，$c_n=b_{n+1}+\alpha c_{n+1}+\beta c_{n+2}=0$，所以 $c_n$ 本來就是 0（此說明**不是逐字稿內容**，是依講義兩處式子推論的）。課堂上老師講的是 $c_{n+1}=c_{n+2}=0$ 的版本。

### 13.3 用二元 Newton-Raphson 推導修正量

[▶ 1:38:19](https://youtu.be/pj94s2dW10Y?t=5899)（講義 pp. 20–21）第 $i$ 次猜 $\left(\alpha_i,\beta_i\right)$，用 $z^2-\alpha_iz-\beta_i$ 去除；商和餘式的係數都和除式有關，所以

$$
b_0=b_0\left(\alpha_i,\beta_i\right),\qquad b_1=b_1\left(\alpha_i,\beta_i\right).
$$

找 $b_0=b_1=0$ 等於解**兩條聯立方程式的根**。【口頭】Newton-Raphson 的精神可以從一條方程式延伸到兩條、三條、多條聯立方程式。

猜不對就修正：$\alpha_{i+1}=\alpha_i+\delta\alpha$、$\beta_{i+1}=\beta_i+\delta\beta$，期待修正後 $b_0=b_1=0$。迭代順利時修正量是微小量，把 $b_0$、$b_1$ 對 $\left(\alpha_i,\beta_i\right)$ 做**雙變數泰勒展開**，只留到線性項：

$$
\begin{aligned}
b_0\left(\alpha_i+\delta\alpha,\beta_i+\delta\beta\right)&\approx b_0+\delta\alpha\frac{\partial b_0}{\partial\alpha}+\delta\beta\frac{\partial b_0}{\partial\beta}=0\\
b_1\left(\alpha_i+\delta\alpha,\beta_i+\delta\beta\right)&\approx b_1+\delta\alpha\frac{\partial b_1}{\partial\alpha}+\delta\beta\frac{\partial b_1}{\partial\beta}=0
\end{aligned}
$$

（偏微分都在 $\left(\alpha_i,\beta_i\right)$ 取值。）這是 $\delta\alpha,\delta\beta$ 的二元一次聯立方程式。問題是：偏微分怎麼算？

### 13.4 偏微分係數 cₖ、dₖ 與 cₖ = dₖ

**對 α 偏微**（[▶ 1:41:55](https://youtu.be/pj94s2dW10Y?t=6115)，講義 p. 21）：定義 $c_k\equiv\dfrac{\partial b_k}{\partial\alpha}$。

- $k=n+1,n+2$：$b_{n+1}=b_{n+2}=0$ 和 $\alpha,\beta$ 無關 ⇒ $c_{n+1}=c_{n+2}=0$。
- 其他 $k$：$b_k=a_k+\alpha b_{k+1}+\beta b_{k+2}$。$a_k$ 是題目給的係數，偏微為 0；$\alpha b_{k+1}$ 用乘積法則得兩項；$\alpha,\beta$ 是獨立變數，$\partial\beta/\partial\alpha=0$：
$$
c_k=\frac{\partial}{\partial\alpha}\left(a_k+\alpha b_{k+1}+\beta b_{k+2}\right)=b_{k+1}+\alpha\frac{\partial b_{k+1}}{\partial\alpha}+\beta\frac{\partial b_{k+2}}{\partial\alpha}=b_{k+1}+\alpha c_{k+1}+\beta c_{k+2}.
$$

有初始值加遞迴，所有 $c_k$ 都算得出來。

**對 β 偏微**（[▶ 1:43:30](https://youtu.be/pj94s2dW10Y?t=6210)）：定義 $d_k\equiv\dfrac{\partial b_{k-1}}{\partial\beta}$（注意下標錯開一格）。

- $k=n+2$：$d_{n+2}=\partial b_{n+1}/\partial\beta=0$。
- 其他 $k$：$b_{k-1}=a_{k-1}+\alpha b_k+\beta b_{k+1}$，對 $\beta$ 偏微（$\alpha$ 視為常數）：
$$
d_k=\alpha\frac{\partial b_k}{\partial\beta}+b_{k+1}+\beta\frac{\partial b_{k+1}}{\partial\beta}=b_{k+1}+\alpha d_{k+1}+\beta d_{k+2}.
$$
- 還缺一個初始條件（[▶ 1:46:05](https://youtu.be/pj94s2dW10Y?t=6365)）：$d_{n+1}=\partial b_n/\partial\beta$，而 $b_n=a_n+\alpha b_{n+1}+\beta b_{n+2}=a_n$ 和 $\beta$ 無關 ⇒ $d_{n+1}=0$。

**$c_k=d_k$**（[▶ 1:46:36](https://youtu.be/pj94s2dW10Y?t=6396)，講義 p. 22）：

| | 初始值 | 遞迴 |
|---|---|---|
| $c_k$ | $c_{n+1}=c_{n+2}=0$ | $c_k=b_{k+1}+\alpha c_{k+1}+\beta c_{k+2}$ |
| $d_k$ | $d_{n+1}=d_{n+2}=0$ | $d_k=b_{k+1}+\alpha d_{k+1}+\beta d_{k+2}$ |

**相同的初始條件、相同的遞迴**，所以 $c_k=d_k$，$k=1,\dots,n+2$。唯一差別：$c_k$ 用 $b_k$ 定義，可以有 $c_0$；$d_k$ 用 $b_{k-1}$ 定義，最小只到 $d_1$。沒關係，**額外定義 $d_0\equiv c_0$**，於是 $c_k=d_k$ 對 $k=0,1,\dots,n+2$ 都成立。

**代回聯立方程式**（[▶ 1:48:09](https://youtu.be/pj94s2dW10Y?t=6489)）：

$$
\frac{\partial b_0}{\partial\alpha}=c_0,\quad
\frac{\partial b_0}{\partial\beta}=d_1=c_1,\quad
\frac{\partial b_1}{\partial\alpha}=c_1,\quad
\frac{\partial b_1}{\partial\beta}=d_2=c_2,
$$

$$
\begin{cases}
b_0+c_0\,\delta\alpha+c_1\,\delta\beta=0\\
b_1+c_1\,\delta\alpha+c_2\,\delta\beta=0
\end{cases}
\ \Longrightarrow\
\delta\alpha=\frac{c_1b_1-c_2b_0}{J},\quad
\delta\beta=\frac{c_1b_0-c_0b_1}{J},\quad
J=c_0c_2-c_1^2 .
$$

（用 Cramer's rule：係數行列式 $J=c_0c_2-c_1^2$，$\delta\alpha=\left[\left(-b_0\right)c_2-c_1\left(-b_1\right)\right]/J$，$\delta\beta=\left[c_0\left(-b_1\right)-\left(-b_0\right)c_1\right]/J$。這一行是依講義結果補的驗算，**不是逐字稿內容**。）

**失效**（[▶ 1:49:12](https://youtu.be/pj94s2dW10Y?t=6552)）：二元一次聯立方程式可能唯一解、無解或無窮多解。$J=0$ 時（無解或無窮多解）電腦束手無策，迭代進行不下去（講義 p. 22：This method fails whenever $J=0$）。對策：換不同初始條件重來，實在不行就換方法。

---

## 14. 一頁速查表

### 四個求根法

| 方法 | 迭代式 | 階數 | 關鍵一步 | 失效／注意 |
|---|---|---|---|---|
| Bisection | 取中點，保留 $f$ 異號的那一半 | 1，$\lambda=\tfrac12$ | 中間值定理 ⇒ $\lvert P_n-x_0\rvert \le\dfrac{b-a}{2^n}$ | 要先找到 $f\left(a\right)f\left(b\right)<0$；保證收斂 |
| Fixed-Point | $P_{n+1}=g\left(P_n\right)$，$g=x+f$ | 一般 1 | $e_{n+1}=\dfrac{e_n^r}{r!}g^{\left(r\right)}\left(\xi\right)$（Taylor＋Lagrange remainder） | 初猜值要落在 $\left[x_0-\delta,x_0+\delta\right]$ |
| Newton-Raphson | $P_{n+1}=P_n-\dfrac{f\left(P_n\right)}{f'\left(P_n\right)}$ | 2（單根） | 選 $\varphi=1/f'$ 使 $g'\left(x_0\right)=1-\varphi f'=0$ | $f'\left(P_n\right)=0$；重根改用 $\mu=f/f'$ |
| Secant | $P_{n+1}=P_n-f\left(P_n\right)\dfrac{P_n-P_{n-1}}{f\left(P_n\right)-f\left(P_{n-1}\right)}$ | $\dfrac{1+\sqrt5}{2}\approx1.62$ | $e_{n+1}\approx\dfrac12\dfrac{f''}{f'}e_ne_{n-1}$ ⇒ $\alpha=1+\dfrac1\alpha$ | 要兩個初猜值；不用推導微分 |

### 定義與定理

| 項目 | 內容 | 關鍵一步 |
|---|---|---|
| 收斂 | $\forall\varepsilon>0,\ \exists N:\ n>N\Rightarrow\lvert P_n-x_0\rvert <\varepsilon$ | $\frac{n+1}{n}\to1$：取 $N=1/\varepsilon$，$\lvert P_n-1\rvert =\frac1n<\varepsilon$ |
| 收斂階數 | $\displaystyle\lim\frac{\lvert P_{n+1}-x_0\rvert }{\lvert P_n-x_0\rvert ^{\alpha}}=\lambda$ | $\alpha=1$ 線性；$\alpha=2$ 二階；$\alpha=1,\lambda=0$ superlinear |
| Fixed-point 存在 | $g\in C\left[a,b\right]$，$g\left(\left[a,b\right]\right)\subset\left[a,b\right]$ | 曲線必碰對角線 $y=x$ |
| Fixed-point 唯一 | 另加 $\lvert g'\rvert \le k<1$ | 第二次相交需斜率 $>1$ |
| Fixed-point 收斂 | $\lvert P_n-x_0\rvert \le k^n\lvert P_0-x_0\rvert $ | $r=1$、$M=k$ 代入階數定理 |
| Fixed-point 階數 | $g'=\cdots=g^{\left(r-1\right)}=0\ne g^{\left(r\right)}$ 於 $x_0$ ⇒ $r$ 階，$\lvert e_{n+1}\rvert <\frac{M}{r!}\lvert e_n\rvert ^r$ | 泰勒展開中間項全為 0 |
| 重根 | $r$ 重根 $\iff f=\cdots=f^{\left(r-1\right)}=0\ne f^{\left(r\right)}$ 於 $x_0$ | $f=\left(x-x_0\right)^rq$ ⇒ $\mu'\left(x_0\right)=\frac1r$ |
| 先低階後高階 | Bisection 逼近幾次 → 切換 Newton-Raphson | 讓初猜值落入收斂區間 |

### 技巧

| 技巧 | 公式 | 重點 |
|---|---|---|
| Secant＋Bisection | $P_{n+1}=b_n-f\left(b_n\right)\dfrac{b_n-a_n}{f\left(b_n\right)-f\left(a_n\right)}$，保留異號那側 | $x_0\in\left(a_n,b_n\right)$ 永遠成立 |
| Aitken's Δ² | $\hat P_n=P_n-\dfrac{\left(\Delta P_n\right)^2}{\Delta^2P_n}$，$\Delta^2P_n=P_{n+2}-2P_{n+1}+P_n$ | 由 $\frac{P_{n+1}-x_0}{P_n-x_0}\approx\frac{P_{n+2}-x_0}{P_{n+1}-x_0}$ 解 $x_0$；$\lim\frac{\hat P_n-x_0}{P_n-x_0}=0$ |
| Horner | $b_n=a_n$，$b_k=a_k+b_{k+1}c$；$P_n\left(c\right)=b_0$，$P_n'\left(c\right)=Q\left(c\right)$ | $P_n=\left(x-c\right)Q+b_0$；乘法 $\frac{n\left(n+1\right)}{2}\to n$ |
| Bairstow | $b_k=a_k+\alpha b_{k+1}+\beta b_{k+2}$；$c_k=b_{k+1}+\alpha c_{k+1}+\beta c_{k+2}$；$\delta\alpha=\frac{c_1b_1-c_2b_0}{J}$，$\delta\beta=\frac{c_1b_0-c_0b_1}{J}$，$J=c_0c_2-c_1^2$ | 二元 Newton-Raphson；$c_k=\partial b_k/\partial\alpha=\partial b_{k-1}/\partial\beta$；$J=0$ 失效 |

---

## 15. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 收斂階數 $\alpha$、誤差 $e_n$ 的泰勒展開分析 | 第 05 集數值微分與積分的截斷誤差階數；第 06–07 集 ODE 解法的精度階數 |
| 多變數 Newton-Raphson（Bairstow 的二元版本） | 第 04 集矩陣方程（聯立方程組求解）；[第 06 集](06-ordinary-differential-equation-1.md) §4、§12隱性 ODE 每步要求根、聯立隱性要聯立求根；[第 07 集](07-ordinary-differential-equation-2.md) §11.2 shooting method 用 secant 重猜斜率 |
| Horner's method（多項式快速求值） | 第 03 集插值多項式的求值 |
| 「除以很小的數放大 rounding error」 | 承接第 01 集；第 04 集病態矩陣（ill-conditioning） |
| 疊代法的收斂條件（$\lvert g'\rvert <1$ 型的壓縮條件） | [第 04 集](04-matrix-equation.md) §8 迭代法一般架構，收斂 $\iff\rho\left(T\right)<1$ |

---

## 附：本集一句話總結

> **求根就是把 $f\left(x\right)=0$ 變成一個會收斂的迭代：Bisection 慢（一階）但保證收斂，Fixed-Point 一般一階且看運氣，Newton-Raphson 刻意讓 $g'\left(x_0\right)=0$ 得到二階，Secant 用差分換掉微分得到 1.62 階；實務上先用 Bisection 逼近再換高階法，並可用 Aitken's Δ² 加速、Horner 快速算多項式、Bairstow 找共軛複根。**

---

## ⚠️ 待確認清單

1. [▶ 1:28:28](https://youtu.be/pj94s2dW10Y?t=5308) Horner's method 的中文名稱：字幕為「长处法／常处法／仓图法／常储法」，最可能是「長除法」，也可能是「綜合除法」。講義沒有中文名稱，需回聽影片確認。
2. [▶ 1:11:17](https://youtu.be/pj94s2dW10Y?t=4277) Secant＋Bisection 混合法在課堂上沒有命名（講義標題只寫「Secant Method + Bisection Method」）。筆記沿用講義標題，不另外給名稱。

---

*筆記依據黃美嬌教授「數值分析」（臺大開放式課程 110S101）CH2 Root Searching 錄影逐字稿（whisper large-v3-turbo，1:50:25）與講義 `2_講義_CH2 Root Searching.pdf` 整理。*
