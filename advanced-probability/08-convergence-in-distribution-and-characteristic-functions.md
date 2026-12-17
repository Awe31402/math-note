---
course: 通訊高等機率（陽明交大電機系，109學年度，陳伯寧）
episode: 8
lecture: Lec08
date: 待補
video: https://youtu.be/Y95vJYZvvig
notes: '講義 `7.pdf`（Section 25: Convergence of Distributions）`25-7` ～ `25-44`；`8.pdf`（Section 26: Characteristic Functions）`26-1` ～ `26-3`'
---

# 第 8 集 · Lec08：依分布收斂的性質、Helly 定理、一致可積與特徵函數入門 [▶ 影片](https://youtu.be/Y95vJYZvvig)

← 上一集：[07](07-etemadi-slln-maximal-inequalities-and-convergence-in-distribution.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[09](09-characteristic-functions-uniqueness-and-continuity-theorems.md) →

> **課程**：通訊高等機率（Advanced Probability for Communications，課號 `ECM9028`），陽明交大電機系 109 學年度 — 第 8 集
> **講者**：陳伯寧教授（Po-Ning Chen）
> **來源**：YouTube 錄影逐字稿（2:11:45，whisper large-v3-turbo）＋ 講義 `7.pdf` `25-7`–`25-44`、`8.pdf` `26-1`–`26-3`
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【講義補充】` 講義有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「convergence in probability」常聽成「Convergence Improbability / Convergence in Poverty」，「probability space」聽成「Public Space / Profit Space / Police Base / private space / Probless Base」，「probability measure」聽成「Private Major」，「point mass」聽成「promise / permitting mass / Private Mass」，「distribution」聽成「Detribution / dittribution」，「Borel set / Borel measurable」聽成「Barrell / barrayal / boreal / for real」，「Skorohod」聽成「scorehold」，「Helly」聽成「Haley / Heli / Helith / Helithium」，「diagonal method」聽成「Diagnome method / Diognomizer / diagnometer」，「Fatou's lemma」聽成「Fertuss-Lema / FATU's Lemma / Fertusslema」，「Lyapunov」聽成「Liapunov / 李阿波 / Liapano」，「Lindeberg」大致正確，「dominated convergence theorem」聽成「dominic convergent theorem」，「Fourier transform」聽成「复利的转换 / 負列轉換 / 複裂轉換」，「Dirichlet condition」聽成「Direct-Lick Tondition」，「Cauchy distribution」聽成「coach / Cultured Distribution」，「Poisson」聽成「point zone」，「supremum」聽成「Supremant / supplement」，「infimum」聽成「硬幅 / infament」，「Brownian motion」聽成「brownia motion / 步兩運動」，「收斂」常聽成「熟練 / 收鏈」，「趨近於」聽成「去距離 / 曲循 / 區域」，「Theorem」聽成「Tier / Year / theory」。以下正文一律依講義還原為正確術語，不再逐處標註。

> 這一集把 **Section 25（Convergence of Distributions）** 從 `25-7` 一路講到 `25-44`，最後開頭 **Section 26（Characteristic Functions）** 的 `26-1`–`26-3`。主軸有四條：(1) 老師自己整理的「**AB 不等式**」，用它一口氣證出「依機率收斂 ⇒ 依分布收斂」、退化極限時兩者等價、$\delta_n X_n \Rightarrow 0$、Theorem 25.4、二維的 Theorem 25.5 與弱極限唯一性；(2) 不證明但很重要的 **Skorohod 定理**、**Mapping theorem**、**Theorem 25.8**（依分布收斂 ⇔ 所有有界連續函數的積分收斂）；(3) **Helly 定理**（用對角線法從任何 cdf 序列抽出收斂子序列）與**緊緻性（tightness）**——極限是不是 cdf 的充要條件；(4) **一致可積（uniform integrability）**——什麼時候依分布收斂可以推出期望值收斂（Theorem 25.12），並預告它和中央極限定理 Lindeberg / Lyapunov 條件的關係。最後定義**特徵函數**，強調它就是 cdf 的（反）傅立葉轉換、永遠存在、唯一決定分布、而且一致連續。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 回顧：依分布收斂（convergence in law）的定義](#1-回顧依分布收斂convergence-in-law的定義)
- [2. Example 25.5：i.i.d. 指數分布最大值的極限分布](#2-example-255iid-指數分布最大值的極限分布)
- [3. AB 不等式與「依機率收斂 ⇒ 依分布收斂」](#3-ab-不等式與依機率收斂--依分布收斂)
  - [3.1 AB 不等式](#31-ab-不等式)
  - [3.2 定理：依機率收斂蘊含依分布收斂](#32-定理依機率收斂蘊含依分布收斂)
- [4. 反方向不成立：同一個機率空間的問題](#4-反方向不成立同一個機率空間的問題)
  - [4.1 反例（`25-12`）](#41-反例25-12)
  - [4.2 依機率收斂需要聯合分布](#42-依機率收斂需要聯合分布)
  - [4.3 例外：極限是常數（退化隨機變數）](#43-例外極限是常數退化隨機變數)
- [5. 依分布收斂的四個性質（都用 AB 不等式證）](#5-依分布收斂的四個性質都用-ab-不等式證)
  - [5.1 $\delta_n \to 0$ 則 $\delta_n X_n \Rightarrow 0$](#51-delta_n-to-0-則-delta_n-x_n-rightarrow-0)
  - [5.2 Theorem 25.4：$X_n \Rightarrow X$ 且 $X_n - Y_n \Rightarrow 0$ 則 $Y_n \Rightarrow X$](#52-theorem-254x_n-rightarrow-x-且-x_n---y_n-rightarrow-0-則-y_n-rightarrow-x)
  - [5.3 Theorem 25.5：二維（雙下標）的收斂](#53-theorem-255二維雙下標的收斂)
  - [5.4 弱極限唯一](#54-弱極限唯一)
- [6. 三個不證明的基本定理](#6-三個不證明的基本定理)
  - [6.1 Theorem 25.6：Skorohod 定理](#61-theorem-256skorohod-定理)
  - [6.2 Mapping theorem 與 $a_n X_n + b_n$ 的例子](#62-mapping-theorem-與-a_n-x_n--b_n-的例子)
  - [6.3 Theorem 25.8：依分布收斂 ⇔ 有界連續函數的積分收斂](#63-theorem-258依分布收斂--有界連續函數的積分收斂)
- [7. Helly 定理與對角線法](#7-helly-定理與對角線法)
  - [7.1 Theorem 25.9（Helly 定理）的敘述](#71-theorem-259helly-定理的敘述)
  - [7.2 對角線法（diagonal method）](#72-對角線法diagonal-method)
  - [7.3 Helly 定理的證明](#73-helly-定理的證明)
  - [7.4 極限不一定是 cdf：機率「逃到無窮遠」](#74-極限不一定是-cdf機率逃到無窮遠)
- [8. 緊緻性（Tightness）](#8-緊緻性tightness)
  - [8.1 定義與 Theorem 25.10](#81-定義與-theorem-2510)
  - [8.2 與實數數列「有界」的對應；Example 25.10 高斯序列](#82-與實數數列有界的對應example-2510-高斯序列)
- [9. 動差與依分布收斂：一致可積](#9-動差與依分布收斂一致可積)
  - [9.1 各種收斂的關係圖與 Theorem 25.11（Fatou）](#91-各種收斂的關係圖與-theorem-2511fatou)
  - [9.2 可積（integrability）的兩種定義](#92-可積integrability的兩種定義)
  - [9.3 一致可積（uniform integrability）](#93-一致可積uniform-integrability)
  - [9.4 三個圈圈：$\sup E|X_n|^{1+\varepsilon}<\infty$ ⊂ 一致可積 ⊂ $\sup E|X_n|<\infty$](#94-三個圈圈)
  - [9.5 推廣的 Markov 不等式](#95-推廣的-markov-不等式)
  - [9.6 Theorem 25.12：依分布收斂＋一致可積 ⇒ 期望值收斂](#96-theorem-2512依分布收斂一致可積--期望值收斂)
  - [9.7 推論（`25-44`）與一致可積的判別法（`25-41`）](#97-推論25-44與一致可積的判別法25-41)
- [10. 特徵函數（Characteristic Function）入門](#10-特徵函數characteristic-function入門)
  - [10.1 定義與「它就是傅立葉轉換」](#101-定義與它就是傅立葉轉換)
  - [10.2 為什麼永遠存在、為什麼能唯一決定分布](#102-為什麼永遠存在為什麼能唯一決定分布)
  - [10.3 基本性質（`26-2`–`26-3`）](#103-基本性質26-226-3)
- [11. 一頁速查表](#11-一頁速查表)
- [12. 與後續集數的連結](#12-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 講義 |
|---|---|---|
| 回顧：uniform distribution modulo 1、依分布收斂（convergence in law）的定義 | [▶ 00:00](https://youtu.be/Y95vJYZvvig?t=0) | `7.pdf` `25-7`–`25-8` |
| Example 25.5：i.i.d. 指數分布最大值 | [▶ 03:03](https://youtu.be/Y95vJYZvvig?t=183) | `25-9` |
| AB 不等式；依機率收斂 ⇒ 依分布收斂 | [▶ 06:34](https://youtu.be/Y95vJYZvvig?t=394) | `25-10`–`25-11` |
| 反方向不成立；同一機率空間；退化極限的例外 | [▶ 12:41](https://youtu.be/Y95vJYZvvig?t=761) | `25-12`–`25-14` |
| $\delta_n X_n \Rightarrow 0$、Theorem 25.4、Theorem 25.5（二維）、弱極限唯一 | [▶ 21:23](https://youtu.be/Y95vJYZvvig?t=1283) | `25-15`–`25-20` |
| Skorohod 定理、Mapping theorem、Theorem 25.8 與反例 | [▶ 37:47](https://youtu.be/Y95vJYZvvig?t=2267) | `25-21`–`25-23` |
| Helly 定理、對角線法、證明 | [▶ 51:40](https://youtu.be/Y95vJYZvvig?t=3100) | `25-24`–`25-28` |
| 緊緻性、Theorem 25.10、高斯序列例子 | [▶ 1:17:51](https://youtu.be/Y95vJYZvvig?t=4671) | `25-29`–`25-33` |
| Theorem 25.11（Fatou）、可積、一致可積、Theorem 25.12 | [▶ 1:26:05](https://youtu.be/Y95vJYZvvig?t=5165) | `25-34`–`25-44` |
| 特徵函數的定義與基本性質 | [▶ 1:58:41](https://youtu.be/Y95vJYZvvig?t=7121) | `8.pdf` `26-1`–`26-3` |

記號（同講義）：$F_n \Rightarrow F$ 或 $X_n \Rightarrow X$ 表示依分布收斂（雙槓箭頭）；$X_n \xrightarrow{p} X$ 表示依機率收斂。

---

## 1. 回顧：依分布收斂（convergence in law）的定義

[▶ 00:00](https://youtu.be/Y95vJYZvvig?t=0)（`7.pdf` `25-7`–`25-8`）

【口頭】上一集停在 **Theorem 25.1（uniform distribution modulo 1）**：對任何無理數 $\theta$，序列 $\theta, 2\theta, 3\theta, \dots$ 的小數部分在 $[0,1)$ 上「均勻分布」（`25-7`）。這是數值上產生 $[0,1)$ 上均勻分布（Lebesgue 測度）的基礎。證明要用到特徵函數，所以延到 Section 26 才講。老師提醒：**特徵函數對通訊人來說就是傅立葉轉換**，這也是通訊和機率關係很深的原因。

#### 定義（`25-8`）

設 $X_n$、$X$ 的分布函數（cdf）是 $F_n$、$F$。若

$$
\lim_{n \to \infty} \Pr\left[X_n \le x\right] = \Pr\left[X \le x\right] \quad \text{對每個滿足 } \Pr\left[X = x\right] = 0 \text{ 的 } x,
$$

就說 $X_n$ **依分布收斂（converge in distribution）**到 $X$，記作 $F_n \Rightarrow F$ 或 $X_n \Rightarrow X$。

- 只看 $F$ 的**連續點**。有**點質量（point mass）**的點（$\Pr[X = x] > 0$，也就是 $F$ 跳躍的地方）不檢查。【口頭】上一集舉過例子：如果連不連續點也要求收斂，很多自然的情況都會不成立。
- 【口頭】[▶ 01:32](https://youtu.be/Y95vJYZvvig?t=92) **為什麼也叫 convergence in law？** 老師回顧 Billingsley 的 Theorem 14.1：原本隨機變數要嚴謹地定義在機率空間（樣本空間、$\sigma$-field、機率測度）上，但 Theorem 14.1 告訴我們**只要給 cdf 就夠了**（一定存在某個機率空間上的隨機變數有這個 cdf）。所以 cdf 就像機率世界的「法律（law）」，依分布收斂也叫依法收斂（convergence in law），兩個名詞完全相同。

---

## 2. Example 25.5：i.i.d. 指數分布最大值的極限分布

[▶ 03:03](https://youtu.be/Y95vJYZvvig?t=183)（`25-9`）

設 $X_1, X_2, \dots$ i.i.d.，$\Pr\left[X_n \ge x\right] = e^{-\alpha x}$（$x \ge 0$），$x < 0$ 時為 $1$。

【口頭】[▶ 03:33](https://youtu.be/Y95vJYZvvig?t=213) 事先給定的原始分布叫 **parent distribution**（有父母才有子女：先有它，才有由它衍生的分布），也有人叫 genetic distribution。

**推導**：「最大值 $\le c$」等於「每一個都 $\le c$」（三個人最高的不超過 190 公分，表示每個人都不超過 190 公分）。再用獨立性把「且」變成相乘：

$$
\begin{aligned}
\Pr\left[\max\left\{X_1, \dots, X_n\right\} - \frac{1}{\alpha}\log n \le x\right]
&= \Pr\left[X_1 \le x + \frac{1}{\alpha}\log n,\ \dots,\ X_n \le x + \frac{1}{\alpha}\log n\right] \\
&= \begin{cases}
\left(1 - e^{-\left(\alpha x + \log n\right)}\right)^n, & \alpha x \ge -\log n, \\
0, & \alpha x < -\log n
\end{cases} \\
&= \begin{cases}
\left(1 - \dfrac{e^{-\alpha x}}{n}\right)^n, & \alpha x \ge -\log n, \\
0, & \alpha x < -\log n
\end{cases} \\
&\xrightarrow{n \to \infty} e^{-e^{-\alpha x}} \quad \text{對所有 } x \in \mathbb{R}.
\end{aligned}
$$

最後一步是微積分的 $\left(1 - \frac{c}{n}\right)^n \to e^{-c}$；而對固定的 $x$，$n$ 夠大時 $\alpha x \ge -\log n$ 一定成立，所以第二種情況最後不會出現。若把 cdf 為 $e^{-e^{-\alpha x}}$ 的隨機變數記為 $X$，就有

$$
\max\left\{X_1, \dots, X_n\right\} - \frac{1}{\alpha}\log n \Rightarrow X.
$$

這個例子只看「$\le x$ 的機率」，也就是只看 cdf，所以是依分布收斂。

---

## 3. AB 不等式與「依機率收斂 ⇒ 依分布收斂」

### 3.1 AB 不等式

[▶ 06:34](https://youtu.be/Y95vJYZvvig?t=394)（`25-10`，講義綠框）

【口頭】這個不等式課本沒有名字，是老師自己整理出來的。他發現這一節「九成以上」關於依分布收斂的證明都用到它，所以特別框起來。下面沿用老師的叫法「**AB 不等式**」。

> **AB 不等式**：對任意兩個隨機變數 $A, B$（定義在同一個機率空間）和實數 $a$、$b > 0$，
> $$
> \Pr\left[A \le a\right] - \Pr\left[\left|A - B\right| > b\right] \le \Pr\left[B \le a + b\right].
> $$

讀法：左邊是 $A$ 的 cdf，右邊是 $B$ 的 cdf，中間用「$A$ 和 $B$ 差多少」把兩者連起來。

**證明**：
1. 對任意事件 $G, H$：$\Pr[G] = \Pr[G \cap H] + \Pr[G \cap H^c] \le \Pr[H] + \Pr[G \cap H^c]$，所以 $\Pr[G] - \Pr[H] \le \Pr[G \cap H^c]$（畫 Venn 圖就看得出來）。
2. 取 $G = [A \le a]$、$H = [|A - B| > b]$：
   $$
   \begin{aligned}
   \Pr\left[A \le a\right] - \Pr\left[\left|A - B\right| > b\right]
   &\le \Pr\left[\left(A \le a\right) \wedge \left(\left|A - B\right| \le b\right)\right] \\
   &= \Pr\left[\left(A + b \le a + b\right) \wedge \left(A - b \le B \le A + b\right)\right] \\
   &\le \Pr\left[B \le a + b\right].
   \end{aligned}
   $$
   最後一步：$B \le A + b \le a + b$。$\blacksquare$

【口頭】這個上界其實相當鬆（loose），但對依分布收斂的證明非常好用。

### 3.2 定理：依機率收斂蘊含依分布收斂

[▶ 09:37](https://youtu.be/Y95vJYZvvig?t=577)（`25-10`–`25-11`）

> **定理**：$X_n \xrightarrow{p} X \implies X_n \Rightarrow X$。

依機率收斂的意思是：對每個 $\varepsilon > 0$，$\lim_{n \to \infty} \Pr\left[\left|X_n - X\right| > \varepsilon\right] = 0$（極限在機率外面）。

**證明**：用兩次 AB 不等式。
1. $A = X$、$a = x - \varepsilon$、$B = X_n$、$b = \varepsilon$：
   $$
   \Pr\left[X \le x - \varepsilon\right] - \Pr\left[\left|X_n - X\right| > \varepsilon\right] \le \Pr\left[X_n \le x\right].
   $$
2. $A = X_n$、$a = x$、$B = X$、$b = \varepsilon$：
   $$
   \Pr\left[X_n \le x\right] - \Pr\left[\left|X_n - X\right| > \varepsilon\right] \le \Pr\left[X \le x + \varepsilon\right].
   $$
3. 合起來，再令 $n \to \infty$（中間那項 $\Pr[|X_n - X| > \varepsilon] \to 0$）：
   $$
   \Pr\left[X \le x - \varepsilon\right] \le \liminf_{n \to \infty} \Pr\left[X_n \le x\right] \le \limsup_{n \to \infty} \Pr\left[X_n \le x\right] \le \Pr\left[X \le x + \varepsilon\right].
   $$
4. 若 $x$ 是 $F$ 的連續點，令 $\varepsilon \downarrow 0$ 上下兩端都趨近 $F(x)$，所以 $\lim_n \Pr[X_n \le x] = \Pr[X \le x]$。$\blacksquare$

【口頭】[▶ 11:37](https://youtu.be/Y95vJYZvvig?t=697) **從證明看出定義為什麼要排除不連續點**：下界是 $F(x - \varepsilon)$，上界是 $F(x + \varepsilon)$。如果 $x$ 是跳躍點，$\varepsilon \to 0$ 時兩者分別趨近左極限和右極限，不會相等，夾不出來。只看連續點，上下界才會相等。老師藉此說：好的定義常常是從推導和應用需求反推出來的，自己提出新概念時也要想清楚「需要什麼樣的定義才有用」。

【口頭】[▶ 09:37](https://youtu.be/Y95vJYZvvig?t=577) 越弱的收斂越容易成立。通訊上大部分時候只需要依分布收斂，不需要依機率收斂。

---

## 4. 反方向不成立：同一個機率空間的問題

### 4.1 反例（`25-12`）

[▶ 12:41](https://youtu.be/Y95vJYZvvig?t=761)

設 $X$、$Y$ **獨立**，都是 $\Pr[\,\cdot = 0] = \Pr[\,\cdot = 1] = \frac{1}{2}$ 的 0-1 隨機變數。令 $X_n = Y$（對每個 $n$）。

- $X_n$ 的分布永遠和 $X$ 一樣，所以 $X_n \Rightarrow X$。
- 但對 $0 < \varepsilon < 1$：
  $$
  \begin{aligned}
  \Pr\left[\left|X_n - X\right| > \varepsilon\right]
  &= \Pr\left[\left|Y - X\right| > \varepsilon\right]
  = \Pr\left[X = 0 \wedge Y = 1\right] + \Pr\left[X = 1 \wedge Y = 0\right] \\
  &= \frac{1}{2} \cdot \frac{1}{2} + \frac{1}{2} \cdot \frac{1}{2} = \frac{1}{2} \not\to 0.
  \end{aligned}
  $$
  所以 $X_n$ 不依機率收斂到 $X$。

【口頭】直覺：依分布收斂完全不在乎 $X_n$ 和 $X$ 之間的關係。就像「我收斂到高斯」，可是我實際觀察到的高斯，和我真正想了解的那個高斯不一定是同一個；只是分布長得一樣。最壞的情況就是兩者獨立。講義也說：這種反例非常好造，所以「什麼條件下依分布收斂能推出依機率收斂」的一般條件很難找。

### 4.2 依機率收斂需要聯合分布

[▶ 14:11](https://youtu.be/Y95vJYZvvig?t=851)（`25-13`）

- **依機率收斂**要算 $\Pr[|X_n - X| > \varepsilon]$，必須知道 $X_n$ 和 $X$ 的**聯合分布（joint distribution）**。所以 $X_1, X_2, \dots$ 和 $X$ 必須定義在**同一個機率空間**上。
- **依分布收斂**只比較各自的 cdf，**不需要任何聯合分布**，$X_1, X_2, X_3, \dots$ 可以各自定義在不同的機率空間上。

【口頭】老師認為這個觀念比數學結果本身更重要，而書上沒有清楚交代。他的比喻：機率空間像「憲法」，cdf 像「法律（law）」；定義在同一個機率空間，就是在同一部憲法底下訂法律，彼此才不會矛盾、才有關聯。因為依機率收斂的要求這麼強（要求彼此有關係），它遠強於依分布收斂。這也給應用很大的自由：資訊理論或通訊的很多定理（例如前面 Example 25.5）其實只用到依分布收斂。

### 4.3 例外：極限是常數（退化隨機變數）

[▶ 17:47](https://youtu.be/Y95vJYZvvig?t=1067)（`25-13`–`25-14`）

> **定理**：設 $\Pr[X = a] = 1$，且 $X_1, X_2, \dots$ 定義在同一個機率空間。則
> $$
> X_n \xrightarrow{p} X \iff X_n \Rightarrow X.
> $$

$X$ 叫**退化隨機變數（degenerated random variable）**——整個分布「垮」成一個點。此時 $X_n \xrightarrow{p} X$ 就是 $\lim_n \Pr\left[\left|X_n - a\right| \ge \varepsilon\right] = 0$（對所有 $\varepsilon > 0$）。

【口頭】[▶ 18:18](https://youtu.be/Y95vJYZvvig?t=1098) **為什麼這時候不用擔心聯合分布？** 任何隨機變數 $X_n$ 和一個常數 $Y \equiv a$ 的聯合分布都是確定的：$\Pr[X_n = 1 \wedge Y = a] = \Pr[X_n = 1]$，而 $\Pr[X_n = 1 \wedge Y = a + 1] = 0$。所以 $\Pr[|X_n - a| \ge \varepsilon]$ 只用到 $X_n$ 自己的分布。因此講義 `25-14` 把定理改寫成不需要同一機率空間的版本：

> 設 $\Pr[X = a] = 1$。則「$\lim_n \Pr[|X_n - a| \ge \varepsilon] = 0$ 對所有 $\varepsilon > 0$」$\iff X_n \Rightarrow X$。

**「⇐」方向的推導**（以下**不是逐字稿內容**，是依定義補寫的）：$X$ 的 cdf 只在 $a$ 跳一次，所以 $a - \varepsilon$、$a + \varepsilon/2$ 都是連續點，$F_n(a - \varepsilon) \to 0$、$F_n(a + \varepsilon/2) \to 1$。於是
$$
\Pr\left[\left|X_n - a\right| \ge \varepsilon\right] \le \Pr\left[X_n \le a - \varepsilon\right] + \Pr\left[X_n > a + \tfrac{\varepsilon}{2}\right] = F_n\left(a - \varepsilon\right) + 1 - F_n\left(a + \tfrac{\varepsilon}{2}\right) \to 0.
$$
「⇒」方向就是 3.2 的定理。

【口頭】[▶ 19:21](https://youtu.be/Y95vJYZvvig?t=1161) 這個特例在通訊應用很常見：收斂的對象常常是一個期望值（單點），這時兩種收斂講的是同一件事。

---

## 5. 依分布收斂的四個性質（都用 AB 不等式證）

### 5.1 $\delta_n \to 0$ 則 $\delta_n X_n \Rightarrow 0$

[▶ 21:23](https://youtu.be/Y95vJYZvvig?t=1283)（`25-15`–`25-16`）

> **定理**：$X_n \Rightarrow X$ 且確定性數列 $\delta_n \to 0$，則 $\delta_n X_n \Rightarrow 0$。

因為極限 $0$ 是單點，依 4.3，這也等於 $\delta_n X_n \xrightarrow{p} 0$。【口頭】證明有點囉嗦，只是為了嚴謹；很多論文直接拿來用。

**證明**：
1. 任給 $\eta > 0$，選 $x > 0$ 使 $\Pr[|X| \ge x] < \eta$ 且 $\Pr[X = \pm x] = 0$。（直覺：$\eta$ 越小，$x$ 要越大。cdf 的跳躍點最多可數個，所以一定選得到避開它們的 $x$。若 $X$ 退化在 $x_0$，任何 $x > |x_0|$ 都給出 $\Pr[|X| \ge x] = 0$。）
2. 任給 $\varepsilon > 0$，選 $N_0$ 使 $n \ge N_0$ 時 $|\delta_n| < \varepsilon / x$。
3. 因 $\pm x$ 不是點質量且 $X_n \Rightarrow X$，$\left|\Pr[|X_n| \ge x] - \Pr[|X| \ge x]\right| \to 0$，選 $N_1$ 使 $n > N_1$ 時差小於 $\eta$。
4. 對 $n > \max\{N_0, N_1\}$，因 $\varepsilon / |\delta_n| > x$：
   $$
   \Pr\left[\left|\delta_n X_n\right| \ge \varepsilon\right]
   = \Pr\left[\left|X_n\right| \ge \frac{\varepsilon}{\left|\delta_n\right|}\right]
   \le \Pr\left[\left|X_n\right| \ge x\right]
   \le \Pr\left[\left|X\right| \ge x\right] + \eta < 2\eta.
   $$
5. 所以 $\limsup_n \Pr[|\delta_n X_n| \ge \varepsilon] \le 2\eta$；$\eta$ 可任意小（且和 $\varepsilon$ 無關），得 $\lim_n \Pr[|\delta_n X_n| \ge \varepsilon] = 0$。$\blacksquare$

（講義 `25-15` 寫 $\delta_n < \varepsilon / x$；$\delta_n$ 可能是負的，嚴格應寫 $|\delta_n| < \varepsilon / x$。）

### 5.2 Theorem 25.4：$X_n \Rightarrow X$ 且 $X_n - Y_n \Rightarrow 0$ 則 $Y_n \Rightarrow X$

[▶ 24:58](https://youtu.be/Y95vJYZvvig?t=1498)（`25-17`）

【口頭】意思是：$X_n$ 和 $Y_n$ 越來越接近，那 $Y_n$ 也收斂到同一個極限。以後大家都直接用。

**證明**：任給 $x$，取很小的 $\varepsilon > 0$，使 $y' = x - \varepsilon$、$y'' = x + \varepsilon$ 都不是 $X$ 的點質量（跳躍點可數，一定取得到）。
1. AB 不等式（$A = X_n$、$a = y'$、$B = Y_n$、$b = \varepsilon$）：$\Pr[X_n \le y'] - \Pr[|X_n - Y_n| > \varepsilon] \le \Pr[Y_n \le y' + \varepsilon] = \Pr[Y_n \le x]$。
2. AB 不等式（$A = Y_n$、$a = x$、$B = X_n$、$b = \varepsilon$）：$\Pr[Y_n \le x] - \Pr[|X_n - Y_n| > \varepsilon] \le \Pr[X_n \le x + \varepsilon] = \Pr[X_n \le y'']$。
3. 合起來：
   $$
   \Pr\left[X_n \le y'\right] - \Pr\left[\left|X_n - Y_n\right| > \varepsilon\right] \le \Pr\left[Y_n \le x\right] \le \Pr\left[X_n \le y''\right] + \Pr\left[\left|X_n - Y_n\right| > \varepsilon\right].
   $$
4. $X_n - Y_n \Rightarrow 0$ 是退化極限，依 4.3 等於依機率收斂，所以 $\Pr[|X_n - Y_n| > \varepsilon] \to 0$。又 $y', y''$ 是連續點，$\Pr[X_n \le y'] \to F(y')$、$\Pr[X_n \le y''] \to F(y'')$：
   $$
   \Pr\left[X \le x - \varepsilon\right] \le \liminf_{n \to \infty} \Pr\left[Y_n \le x\right] \le \limsup_{n \to \infty} \Pr\left[Y_n \le x\right] \le \Pr\left[X \le x + \varepsilon\right].
   $$
5. $x$ 是 $F$ 的連續點時，令 $\varepsilon \downarrow 0$ 即得 $Y_n \Rightarrow X$。$\blacksquare$

【口頭】[▶ 26:01](https://youtu.be/Y95vJYZvvig?t=1561) 看別人的證明時抓重點就好（這裡的重點：上下夾擠、避開點質量、AB 不等式）；自己要開發新定理時才需要每個細節都顧到。

### 5.3 Theorem 25.5：二維（雙下標）的收斂

[▶ 28:32](https://youtu.be/Y95vJYZvvig?t=1712)（`25-18`–`25-19`）

【口頭】這是同學可能第一次碰到的「二維」定理。之後證明中央極限定理會用到二維隨機變數；會處理二維，三維、四維都能舉一反三。工程上的例子：很多天線（陣列很大）時，有兩個指標 $n, m$ 都要趨近無窮大。**取極限是有順序的**，順序一換結果可能不同。工程論文常寫「$n, m \to \infty$」而不講順序，通常是默認順序無關，但要小心。

示意（老師畫的圖）：

```
        m=1      m=2      m=3     ...
n=1   X_{1,1}  X_{1,2}  X_{1,3}
n=2   X_{2,1}  X_{2,2}  X_{2,3}
 ⋮       ⋮        ⋮        ⋮
n→∞     X_1      X_2      X_3    ...  →(m→∞)  X
```

> **Theorem 25.5**：若
> 1. 對每個 $m$：$X_{n,m} \Rightarrow X_m$（$n \to \infty$）；
> 2. $X_m \Rightarrow X$（$m \to \infty$）；
> 3. 對每個 $\varepsilon > 0$：$\lim_{m \to \infty} \limsup_{n \to \infty} \Pr\left[\left|X_{n,m} - Y_n\right| > \varepsilon\right] = 0$，
>
> 則 $Y_n \Rightarrow X$。

條件 3 是依機率收斂的形式（兩個隨機變數相減大於 $\varepsilon$ 的機率趨近 0），而且是**先取 $n$ 再取 $m$**。

**證明**：
1. 任給 $x$，選很小的 $\varepsilon$，使 $y' = x - \varepsilon$、$y'' = x + \varepsilon$ 對 $X, X_1, X_2, \dots$ 都不是點質量（可數個 cdf 的跳躍點合起來仍可數，一定避得開）。
2. 和 5.2 一樣用兩次 AB 不等式：
   $$
   \Pr\left[X_{n,m} \le y'\right] - \Pr\left[\left|X_{n,m} - Y_n\right| > \varepsilon\right] \le \Pr\left[Y_n \le x\right] \le \Pr\left[X_{n,m} \le y''\right] + \Pr\left[\left|X_{n,m} - Y_n\right| > \varepsilon\right].
   $$
3. **先令 $n \to \infty$**（$m$ 固定），用條件 1：
   $$
   \Pr\left[X_m \le y'\right] - \limsup_{n \to \infty} \Pr\left[\left|X_{n,m} - Y_n\right| > \varepsilon\right]
   \le \liminf_{n \to \infty} \Pr\left[Y_n \le x\right]
   \le \limsup_{n \to \infty} \Pr\left[Y_n \le x\right]
   \le \Pr\left[X_m \le y''\right] + \limsup_{n \to \infty} \Pr\left[\left|X_{n,m} - Y_n\right| > \varepsilon\right].
   $$
4. **再令 $m \to \infty$**，用條件 2、3：
   $$
   \Pr\left[X \le y'\right] \le \liminf_{n \to \infty} \Pr\left[Y_n \le x\right] \le \limsup_{n \to \infty} \Pr\left[Y_n \le x\right] \le \Pr\left[X \le y''\right].
   $$
5. $x$ 是連續點時令 $\varepsilon \downarrow 0$ 即可。$\blacksquare$

【口頭】有了 AB 不等式，證明變得很乾淨，不用每次重推。

### 5.4 弱極限唯一

[▶ 36:15](https://youtu.be/Y95vJYZvvig?t=2175)（`25-20`）

> **定理**：若 $F_n \Rightarrow F$ 且 $F_n \Rightarrow G$（$F, G$ 都是 cdf），則對所有 $x \in \mathbb{R}$，$F(x) = G(x)$。

【口頭】依分布收斂是很弱的收斂，所以極限叫**弱極限（weak limit）**（對照 weak law）。一個序列不可能有兩個不同的弱極限。

**證明**：$F$ 和 $G$ 在兩者共同的連續點上一定相等（都是 $\lim F_n$）。不連續點最多可數，所以共同連續點在實數中稠密；cdf 一定**右連續**，在不連續點 $x$ 從右邊用共同連續點逼近，$F(x) = G(x)$ 也成立。$\blacksquare$

---

## 6. 三個不證明的基本定理

### 6.1 Theorem 25.6：Skorohod 定理

[▶ 37:47](https://youtu.be/Y95vJYZvvig?t=2267)（`25-21`）

> **Theorem 25.6（Skorohod's theorem）**：設 $\mu_n$、$\mu$ 是 $(\mathbb{R}, \mathcal{B})$ 上的機率測度，且 $\mu_n \Rightarrow \mu$。則存在隨機變數 $Y_n$、$Y$，使得
> 1. 它們都定義在**同一個**機率空間 $(\Omega, \mathcal{F}, P)$ 上；
> 2. $\Pr[Y_n \le y] = \mu_n(-\infty, y]$ 對每個 $y$；
> 3. $\Pr[Y \le y] = \mu(-\infty, y]$ 對每個 $y$；
> 4. $\lim_{n \to \infty} Y_n(\omega) = Y(\omega)$ 對**每個** $\omega$。

【口頭】Skorohod 在依分布收斂上有好幾個定理，之後講布朗運動（Brownian motion）還會看到他。這個定理的意義和 Theorem 14.1 一樣：**cdf 就夠了，不需要原本繼承的機率空間**。只要給依分布收斂的 cdf，就一定能在**某個**機率空間上造出有同樣 cdf、而且**逐點收斂**的隨機變數（$\omega$ 是抽象的東西，不一定是實數）。用憲法和法律的比喻：平常只用法律（cdf）判斷就夠了，必要時才把憲法（機率空間）拉出來。

### 6.2 Mapping theorem 與 $a_n X_n + b_n$ 的例子

[▶ 40:53](https://youtu.be/Y95vJYZvvig?t=2453)（`25-22`）

【口頭】工程上常常「理所當然」地說：$X_n$ 收斂到 $X$，那 $h(X_n)$ 就收斂到 $h(X)$。這**不一定對**。例如雜訊是一個隨機變數，處理時會把它轉成概似比（likelihood ratio）函數，那也是隨機變數；知道 $X_n$ 的分布收斂，不代表任何函數的分布都收斂。

> **Mapping theorem（簡化版）**：設實函數 $h$ 是 $\mathcal{B}/\mathcal{B}$-可測（Borel 集映到 Borel 集），且它的不連續點集合 $D_h$ 也是 Borel 集。則
> $$
> X_n \Rightarrow X \ \text{且}\ \Pr\left[X \in D_h\right] = 0 \implies h\left(X_n\right) \Rightarrow h\left(X\right).
> $$

- 關鍵條件：**$X$ 落在 $h$ 的不連續點上的機率必須是 0**。【口頭】反例很容易：若 $\Pr[X = 3] = 0.1$（$3$ 是點質量），而 $h$ 剛好在 $x = 3$ 不連續，就會出問題。工程上大多處理連續函數，所以很少碰到，但要知道。
- 為什麼要 Borel 可測：工程應用只關心「量得出來」的函數，非 Borel 集量不了。

**直接推論**（`25-22`）：若 $X_n \Rightarrow a$（單點）且 $h$ 在 $a$ 連續，則 $h(X_n) \Rightarrow h(a)$。理由：$X$ 全部機率都在 $a$，而 $a \notin D_h$，所以 $\Pr[X \in D_h] = 0$。

**例一**：$h(x) = ax + b$ 連續，所以 $X_n \Rightarrow X$ 推得 $aX_n + b \Rightarrow aX + b$。

**例二**（[▶ 46:32](https://youtu.be/Y95vJYZvvig?t=2792)）：若 $X_n \Rightarrow X$、$a_n \to a$、$b_n \to b$，則 $a_n X_n + b_n \Rightarrow aX + b$。
1. $(aX_n + b) - (a_n X_n + b_n) = (a - a_n) X_n + (b - b_n) \Rightarrow 0$：前一項用 5.1（$\delta_n = a - a_n \to 0$），後一項是趨近 0 的常數。
2. $aX_n + b \Rightarrow aX + b$（例一）。
3. 由 Theorem 25.4 得 $a_n X_n + b_n \Rightarrow aX + b$。

【口頭】依分布收斂其實很容易成立，只要不碰到不連續點、用的都是連續函數。

【口頭】[▶ 46:01](https://youtu.be/Y95vJYZvvig?t=2761) （下課休息後閒聊）工程對機率說法的要求比較高；其他領域的說法有時讓人困惑，例如氣象報告「降雨機率 30%」、或「疫苗有效率 94%」到底怎麼算的。

### 6.3 Theorem 25.8：依分布收斂 ⇔ 有界連續函數的積分收斂

[▶ 48:03](https://youtu.be/Y95vJYZvvig?t=2883)（`25-23`）

> **Theorem 25.8（改寫版）**：下面兩個條件等價：
> - $F_n \Rightarrow F$；
> - $\displaystyle \lim_{n \to \infty} \int f(x)\, dF_n(x) = \int f(x)\, dF(x)$ 對**每個有界、連續**的實函數 $f$ 都成立。

【口頭】為什麼積分有意義：給 cdf 就能量區間（$(a, b]$ 的測度是 $F(b) - F(a)$），能量區間就能量所有 Borel 集，就能對簡單函數（simple function）積分，進而對一般函數積分。實務上常常需要對函數積分而不只是看 cdf，所以這個定理在工程上很好用：只要證明（或假設）系統依分布收斂，任何有界連續函數的積分極限都對。

**兩個條件都不能拿掉**——反例不是無界、就是不連續。講義給的是不連續的反例：
- $X_n$ 在 $\{0, \frac{1}{n}, \frac{2}{n}, \dots, \frac{n-1}{n}\}$ 上均勻分布；$X$ 在 $[0, 1)$ 上均勻分布。$X_n \Rightarrow X$（cdf 收斂，見上一集 Example 25.3）。
- $A$ = $[0, 1)$ 中所有有理數。$A$ 是 Borel 集（每個有理數 $\{x_0\} = [x_0, x_0]$ 是區間，可數個的聯集）。
- $f(x) = 1$（$x \in A$）、$0$（否則）。$f$ 是 Borel 可測、有界（只取 0、1），但**處處不連續**。
- 因為 $X_n$ 的取值 $k/n$ 全是有理數：$\int f\, dF_n = 1$ 對每個 $n$；但有理數的 Lebesgue 測度是 0：$\int f\, dF = 0$。所以 $1 \not\to 0$，積分的極限 ≠ 極限的積分。

---

## 7. Helly 定理與對角線法

### 7.1 Theorem 25.9（Helly 定理）的敘述

[▶ 51:40](https://youtu.be/Y95vJYZvvig?t=3100)（`25-24`）

> **Theorem 25.9（Helly's theorem）**：對**任何** cdf 序列 $\{F_n\}_{n=1}^{\infty}$，一定存在子序列 $\{F_{n_k}\}_{k=1}^{\infty}$ 和一個**非遞減、右連續**的函數 $F$（**不一定是 cdf**），使得
> $$
> \lim_{k \to \infty} F_{n_k}(x) = F(x) \quad \text{對 } F \text{ 的每個連續點 } x.
> $$

【口頭】$F_n$ 可以亂給：第一個高斯、第二個二項、第三個 Poisson、第四個 Cauchy……也沒說要定義在同一個機率空間上。Helly 說：再亂都沒關係，一定能從中挑出一個「小委員會」$F_{n_1}, F_{n_2}, \dots$ 讓它們收斂。工程上的意義：**再亂的系統，總能找到一個子集合讓它有規律**（雖然可能要刪掉很多「聲音」）。但收斂到的東西不一定是 cdf——這是下一節 tightness 要處理的。

### 7.2 對角線法（diagonal method）

[▶ 55:16](https://youtu.be/Y95vJYZvvig?t=3316)（`25-25`）

背景（一維）：任何**有界**實數數列都有收斂的子數列（老師之前講過、沒給證明）。對角線法把它推到二維：

> **定理（對角線法）**：給一個有界的二維實數陣列
> $$
> \begin{matrix}
> x_{1,1} & x_{1,2} & x_{1,3} & \cdots \\
> x_{2,1} & x_{2,2} & x_{2,3} & \cdots \\
> \vdots & \vdots & \vdots &
> \end{matrix}
> $$
> 存在遞增序列 $n_1 < n_2 < \cdots$，使得對**每一列** $m = 1, 2, 3, \dots$，$\lim_{k \to \infty} x_{m, n_k}$ 都存在。

重點：要用**同一組**欄位 $n_1, n_2, \dots$ 讓**所有列同時**收斂（槓掉整行，留下的每一列都有規律），比一維的版本強。

**證明**：
1. 第 1 列 $x_{1,1}, x_{1,2}, \dots$ 有界，有子序列 $n_{1,1} < n_{1,2} < \cdots$ 使 $\lim_k x_{1, n_{1,k}}$ 存在。其餘欄位都丟掉。
2. 第 2 列只看保留下來的欄位 $x_{2, n_{1,1}}, x_{2, n_{1,2}}, \dots$，它可能還是很亂；再從中抽子序列 $n_{2,1} < n_{2,2} < \cdots$ 使 $\lim_k x_{2, n_{2,k}}$ 存在。因為 $\{n_{2,k}\}$ 是 $\{n_{1,k}\}$ 的子序列，第 1 列沿著它也仍然收斂（收斂數列的子數列還是收斂）。
3. 重複下去，得到
   $$
   \begin{matrix}
   n_{1,1} & n_{1,2} & n_{1,3} & \cdots \\
   n_{2,1} & n_{2,2} & n_{2,3} & \cdots \\
   \vdots & \vdots & \vdots &
   \end{matrix}
   $$
   每一列都是上一列的子序列。
4. 取**對角線** $n_k = n_{k,k}$。因每列是上一列的子序列，$n_{k,k}$ 對 $k$ 遞增。對固定的第 $m$ 列，從 $k \ge m$ 開始 $n_{k,k}$ 都落在第 $m$ 列的序列 $\{n_{m,j}\}$ 裡，所以 $\lim_k x_{m, n_{k,k}}$ 存在。$\blacksquare$

### 7.3 Helly 定理的證明

[▶ 1:01:33](https://youtu.be/Y95vJYZvvig?t=3693)（`25-26`–`25-28`）

【口頭】**二維在哪裡？** $F_n(x)$ 有兩個「下標」：一個是 $n$，一個是括號裡的 $x$。所以它本質上是二維陣列 $F_1(x_1), F_1(x_2), \dots, F_2(x_1), \dots$。但對角線法要求兩個維度都**可數**，實數 $x$ 不可數、排不出 1, 2, 3。所以 Helly 的關鍵精神是：
> **先處理有理數（可數），再用有理數逼近無理數。**

**證明**：
1. **有理數上的收斂**：把 $F_n(r)$（$r$ 為有理數）排成二維陣列（一維是 $n$、一維是 $r$，都可數），值都在 $[0, 1]$ 有界。由對角線法，存在 $n_1 < n_2 < \cdots$ 使 $\lim_k F_{n_k}(r)$ 對**每個**有理數 $r$ 都存在。
2. **定義 $G$ 和 $F$**：令 $G(r) = \lim_k F_{n_k}(r)$（只定義在有理數上）。因每個 $F_n$ 是 cdf，$s < r$ 時 $F_{n_k}(s) \le F_{n_k}(r)$，取極限得 $G(s) \le G(r)$。再對所有實數 $x$ 定義
   $$
   F(x) = \inf\left\{G(r) : r > x,\ r \text{ 有理數}\right\}.
   $$
   - $F$ 非遞減：$x$ 越大，取 inf 的集合越小，inf 越大。
   - 對任何有理數 $r > x$：$G(r) \ge F(x)$。
   - $0 \le F \le 1$。
3. **inf 的定義**（[▶ 1:09:10](https://youtu.be/Y95vJYZvvig?t=4150)，老師特別花時間解釋）：對任意 $\varepsilon > 0$，存在有理數 $r > x$ 使
   $$
   G(r) < F(x) + \varepsilon.
   $$
   【口頭】反證：如果所有 $r > x$ 都有 $G(r) \ge F(x) + \varepsilon$，那 $F(x) + \varepsilon$ 就是一個更大的下界，inf 就不會是 $F(x)$。例如 inf 是 0.2，若代進所有比 $x$ 大的有理數，$G$ 都 $\ge 0.3$，那 inf 應該是（至少）0.3，不是 0.2。inf 加一點點就一定不是 inf 了。
4. **$F$ 右連續**：取上面的 $r$。對任何 $\mu$ 滿足 $x < x + \mu < r$，因 $r > x + \mu$，
   $$
   F(x) \le F(x + \mu) \le G(r) < F(x) + \varepsilon.
   $$
   $F(x + \mu)$ 隨 $\mu \downarrow 0$ 單調遞減且有下界，由單調收斂（monotone convergence）極限 $\lim_{\mu \downarrow 0} F(x + \mu)$ 存在，且 $F(x) \le \lim_{\mu \downarrow 0} F(x + \mu) \le F(x) + \varepsilon$。$\varepsilon$ 任意小，所以 $\lim_{\mu \downarrow 0} F(x + \mu) = F(x)$，$F$ 右連續。
5. **在 $F$ 的連續點收斂**（[▶ 1:13:13](https://youtu.be/Y95vJYZvvig?t=4393)）：設 $F$ 在 $x$ 連續。任給 $\varepsilon > 0$：
   - 同 3，存在有理數 $r > x$ 使 $G(r) < F(x) + \varepsilon$；
   - 由連續性，存在 $y < x$ 使 $F(x) - \varepsilon < F(y)$（$x$ 左邊沒有跳躍）；
   - 再取有理數 $s$ 滿足 $y < s < x\ (< r)$。因 $s > y$，$F(y) \le G(s)$；又 $s < r$，$G(s) \le G(r)$。所以
     $$
     F(x) - \varepsilon < G(s) \le G(r) < F(x) + \varepsilon.
     $$
   - 另一方面 $F_n(s) \le F_n(x) \le F_n(r)$，沿 $n_k$ 取極限：
     $$
     G(s) = \lim_{k \to \infty} F_{n_k}(s) \le \liminf_{k \to \infty} F_{n_k}(x) \le \limsup_{k \to \infty} F_{n_k}(x) \le \lim_{k \to \infty} F_{n_k}(r) = G(r).
     $$
   - 合起來：$F(x) - \varepsilon \le \liminf_k F_{n_k}(x) \le \limsup_k F_{n_k}(x) \le F(x) + \varepsilon$，$\varepsilon$ 任意小即得 $\lim_k F_{n_k}(x) = F(x)$。$\blacksquare$

【口頭】[▶ 1:06:39](https://youtu.be/Y95vJYZvvig?t=3999) 以後數學細節忘了沒關係，要記得兩個精神：(1) 二維世界一定找得到規律（對角線法）；(2) 先處理有理數、再處理無理數——這是很多證明的基本手法。老師也說他不喜歡讓學生抄黑板，寧可給投影片，讓同學邊看邊跟證明，回去再自己整理。

### 7.4 極限不一定是 cdf：機率「逃到無窮遠」

[▶ 1:16:48](https://youtu.be/Y95vJYZvvig?t=4608)（`25-28`）

上面證明了 $F$ 非遞減、右連續、在連續點收斂，但**沒有證明** $\lim_{x \to -\infty} F(x) = 0$ 和 $\lim_{x \to \infty} F(x) = 1$——因為這不一定對。

**例**：$F_n(x) = 0$（$x < n$）、$1$（$x \ge n$），也就是全部機率放在點 $n$。每個 $F_n$ 都是 cdf，但 $\lim_n F_n(x) = 0$ 對每個 $x$，極限是恆為 0 的函數，不是 cdf。

【口頭】點質量越來越往無窮大跑，最後「不見了」，英文叫 **escape to infinity**。通訊上有人在考慮這種事：沒有控制好，取極限時機率跑掉、爆掉，就會出現很多工程上的例外。所以「有界」對我們非常重要。如果網路流量有 escape to infinity 的傾向（重尾 heavy tail），都是不好的。

---

## 8. 緊緻性（Tightness）

### 8.1 定義與 Theorem 25.10

[▶ 1:17:51](https://youtu.be/Y95vJYZvvig?t=4671)（`25-29`–`25-31`）

【口頭】tight 字面上是「緊靠」（兩個東西 tightly coupled）。機率上的意思：所有的機率值都緊緊靠在一個我們能掌控的範圍內，不會跑掉。

> **定義（tightness）**：cdf 序列 $\{F_n\}$ 稱為 **tight**，若對任意 $\varepsilon > 0$，存在 $x$ 和 $y$ 使
> $$
> F_n(x) < \varepsilon \quad \text{且} \quad F_n(y) > 1 - \varepsilon \quad \text{對所有夠大的 } n.
> $$

也就是：切一個範圍 $(x, y]$，對（夠後面的）每一個 $F_n$，範圍外的機率最多 $2\varepsilon$、範圍內至少 $1 - 2\varepsilon$。【口頭】範圍可以很大（例如 $-10000$ 到 $10000$），重點是**有一個固定的範圍**，不會有「極限時 $x = \infty$ 處有 0.2 的機率」這種事。

`25-29` 整理：Helly 定理的極限 $F$ 滿足 $0 \le F \le 1$、右連續、非遞減；所以只要再有 $\lim_{x \to -\infty} F(x) = 0$、$\lim_{x \to \infty} F(x) = 1$，$F$ 就是 cdf。tightness 就是防止機率質量逃到無窮遠的條件。

> **Theorem 25.10（改寫版）**：$\{F_{n_k}\}_{k=1}^{\infty}$ 是 tight，**若且唯若** Helly 定理的極限 $F$ 是 cdf。

【口頭】Helly 定理一出來，大家就問「少了一個條件，什麼時候會成立？」答案就是 tightness，而且是充要條件。（Helly 是 25.9，這是 25.10。）

**證明**：
1. **充分性**：設 tight。任給 $\varepsilon > 0$，有 $x, y$ 使 $F_{n_k}(x) < \varepsilon$、$F_{n_k}(y) > 1 - \varepsilon$（$k$ 夠大）。所以 $F(x) = \lim_k F_{n_k}(x) \le \varepsilon$、$F(y) \ge 1 - \varepsilon$。（若 $x$、$y$ 不是 $F$ 的連續點，可稍微往左／右移到連續點；cdf 單調，不等式方向不變。）$F$ 單調，故 $\lim_{x \downarrow -\infty} F(x) \le \varepsilon$、$\lim_{y \uparrow \infty} F(y) \ge 1 - \varepsilon$。$\varepsilon$ 任意小，$F$ 是 cdf。
2. **必要性**：設 $F$ 是 cdf。合法 cdf 左端極限 0、右端極限 1，所以任給 $\varepsilon$ 有（連續點）$x, y$ 使 $F(x) < \varepsilon$、$F(y) > 1 - \varepsilon$。即 $\lim_k F_{n_k}(x) < \varepsilon$、$\lim_k F_{n_k}(y) > 1 - \varepsilon$，所以 $k$ 夠大時 $F_{n_k}(x) < \varepsilon$、$F_{n_k}(y) > 1 - \varepsilon$。$\blacksquare$

### 8.2 與實數數列「有界」的對應；Example 25.10 高斯序列

[▶ 1:23:29](https://youtu.be/Y95vJYZvvig?t=5009)（`25-31`–`25-33`）

> **Observation**：若 $F_n$ 是退化在 $x_n$ 的 cdf（全部機率在 $x_n$），則 $\{F_n\}$ 是 tight **若且唯若** 數列 $\{x_n\}$ 有界。

所以：**機率測度序列的 tightness，就對應到實數數列的有界性（boundedness）**。【口頭】微積分講數列時，「tight」就是不會爆掉、有界；英文裡說一個 bound 很 tight，就是它緊靠在真正的值上。兩個用法定義不同，概念一致。

**Example 25.10**（[▶ 1:24:31](https://youtu.be/Y95vJYZvvig?t=5071)）：$X_n$ 是平均 $m_n$、變異數 $\sigma_n^2$ 的高斯（normal）隨機變數。
- **若 $\{m_n\}$、$\{\sigma_n\}$ 都有界，則 $\{X_n\}$ tight**。設 $|m_n| \le m_{\max}$、$\sigma_n \le \sigma_{\max}$。由 Markov 不等式（$k = 2$）：
  $$
  \Pr\left[\left|X_n\right| > a\right] \le \frac{E\left[X_n^2\right]}{a^2} = \frac{\sigma_n^2 + m_n^2}{a^2} \le \frac{\sigma_{\max}^2 + m_{\max}^2}{a^2}.
  $$
  取 $a = \sqrt{\left(\sigma_{\max}^2 + m_{\max}^2\right)/\varepsilon}$、$x = -a$、$y = a$，則 $F_n(x) \le \Pr[|X_n| \ge a]$ 和 $1 - F_n(y) = \Pr[X_n > a]$ 都不超過 $\varepsilon$（要嚴格小於，把 $a$ 再放大一點即可），滿足 tightness。
- **若 $\{m_n\}$ 無界，則不 tight**：高斯對平均對稱，$\Pr[X_n \ge m_n] = \Pr[X_n \le m_n] = \frac{1}{2}$。若 $m_n$ 沿某子序列跑到 $+\infty$，對任何固定的 $y$，那些 $n$ 都有 $F_n(y) \le \frac{1}{2}$，無法 $> 1 - \varepsilon$（$\varepsilon < \frac{1}{2}$）；跑到 $-\infty$ 時同理看 $x$。

【口頭】高斯由平均和變異數兩個參數唯一決定，平均和變異數不跑掉就 tight。推廣成一個概念：**任何有參數的分布，參數不跑掉（有限），分布就 tight**。

---

## 9. 動差與依分布收斂：一致可積

### 9.1 各種收斂的關係圖與 Theorem 25.11（Fatou）

[▶ 1:26:05](https://youtu.be/Y95vJYZvvig?t=5165)（`25-34`）

【口頭】這一段是為中央極限定理（下一個重頭戲，先講特徵函數再講 CLT）做準備。目前的收斂有：

```
以機率 1 收斂（a.s.）  ⟹  依機率收斂  ⟹  依分布收斂
                                         ⇑
                               依平均收斂（in mean）
```

- 以機率 1 收斂：先取極限、再取機率；依機率收斂：先取機率、再取極限；依分布收斂：只看 cdf，而且只看連續點。
- 反方向都不容易成立（依分布收斂非常弱）。
- 講義 `25-34`：依平均收斂 ⇒ 依分布收斂，反之不一定。【口頭】依平均收斂和依分布收斂之間「基本上沒有」其他互相的關係。

**問題**：依分布收斂了，期望值是不是也該收斂？【口頭】用 cdf 看期望值：$E[X]$ 是「$x > 0$ 那塊 $1 - F$ 的面積」減「$x < 0$ 那塊 $F$ 的面積」。cdf 每一點都收斂了，面積是不是也收斂？**答案：不一定**。只能說一個不等式方向（而且不需要聯合分布）：

> **Theorem 25.11**：若 $X_n \Rightarrow X$，則 $E\left[\left|X\right|\right] \le \liminf_{n \to \infty} E\left[\left|X_n\right|\right]$。

> **Fatou 引理（Fatou's lemma）**：若 $\{f_n\}$ 是非負可測函數，且除了一個 Lebesgue 測度為 0 的集合外 $\lim_n f_n(x) = f(x)$，則
> $$
> \int_E f(x)\, dx \le \liminf_{n \to \infty} \int_E f_n(x)\, dx.
> $$
> 口訣：**先取極限再積分 ≤ 先積分再取極限**（取 liminf）。

講義的證明一行：由 Fatou 引理，$\int |x|\, dF(x) \le \liminf_n \int |x|\, dF_n(x)$。

以下**不是逐字稿內容**，是依 Theorem 25.6 推論的補充：上面這行要嚴格成立，需要先把「對不同的 $dF_n$ 積分」變成「對同一個測度積分」。做法是用 Skorohod 定理（6.1）在同一個機率空間上造出 $Y_n(\omega) \to Y(\omega)$（逐點）、$Y_n$ 與 $X_n$ 同分布、$Y$ 與 $X$ 同分布，再對非負函數 $|Y_n(\omega)|$ 套 Fatou 引理：$E|X| = E|Y| \le \liminf_n E|Y_n| = \liminf_n E|X_n|$。

【口頭】[▶ 1:31:12](https://youtu.be/Y95vJYZvvig?t=5472) 老師當場修正投影片：這裡是**絕對值** $E[|X|]$，代表正、負兩塊面積相加。

### 9.2 可積（integrability）的兩種定義

[▶ 1:31:44](https://youtu.be/Y95vJYZvvig?t=5504)（`25-35`）

【口頭】integr-**able**：-able 表示「可以被……」（老師舉看電影的台詞 "It's understandable"），integrable 就是「可以積分的」；名詞 integrability 是可積性。

> **定義（可積）**：隨機變數 $X$ 稱為**可積（integrable）**，若
> $$
> \lim_{\alpha \to \infty} \int_{[|x| \ge \alpha]} |x|\, dF_X(x) = 0.
> $$

意思是：切一個很大的 $\alpha$，只看 $|x| \ge \alpha$ 外面那兩小塊的面積，$\alpha$ 越大它要趨近 0。

> **Lemma**：$X$ 可積 $\iff E\left[\left|X\right|\right] < \infty$。

**證明**：
- (⇒) 由極限定義，對任意 $\varepsilon > 0$ 存在 $\alpha'$ 使 $\int_{[|x| \ge \alpha']} |x|\, dF_X < \varepsilon$。把 $E|X|$ 切兩塊：
  $$
  E\left[\left|X\right|\right] = \int_{[|x| < \alpha']} |x|\, dF_X(x) + \int_{[|x| \ge \alpha']} |x|\, dF_X(x) \le \alpha' + \varepsilon < \infty.
  $$
  （第一塊：$|x| < \alpha'$ 且總機率 $\le 1$。）
- (⇐) 若 $E|X| < \infty$，則
  $$
  \lim_{\alpha \to \infty} \int_{[|x| \ge \alpha]} |x|\, dF_X(x) = E\left[\left|X\right|\right] - \lim_{\alpha \to \infty} \int_{[|x| < \alpha]} |x|\, dF_X(x) = E\left[\left|X\right|\right] - E\left[\left|X\right|\right] = 0. \qquad \blacksquare
  $$

【口頭】$E|X| < \infty$（整體面積有限）其實更符合 integrable 的字面意義，很多早期的書也這樣定義。那為什麼後來的書（包括 Billingsley）改用「切 $\alpha$、看外面」的形式？**因為只有這個形式能推廣成「一致可積」**，而一致可積跟中央極限定理有關。

### 9.3 一致可積（uniform integrability）

[▶ 1:35:45](https://youtu.be/Y95vJYZvvig?t=5745)（`25-36`）

【口頭】一講到 uniform 就是「大家一致」：很多個分布，要它們一致地可積。

> **定義（一致可積）**：隨機變數序列 $\{X_n\}_{n=1}^{\infty}$（講義括號註明「定義在同一個機率空間」）稱為**一致可積（uniformly integrable）**，若
> $$
> \lim_{\alpha \to \infty} \sup_{n \ge 1} \int_{[|x| \ge \alpha]} |x|\, dF_{X_n}(x) = 0.
> $$

讀法：每個分布都在 $\alpha$ 外面切，只看外面兩小塊面積；在所有 $n$ 裡取**最大**的那個（sup），它還是要趨近 0——最大的都很小，每一個就都很小。

**關於「同一機率空間」這個括號**：若寫成 $\lim_{\alpha \to \infty} \sup_n \int_{\{\omega : |X_n(\omega)| \ge \alpha\}} |X_n(\omega)|\, dP(\omega) = 0$，同一機率空間的需要看起來很自然。但【口頭】老師個人認為這個條件可以拿掉（講義 `25-36` 也這樣寫）：計算時從來不需要 $X_3$ 和 $X_4$、$X_3$ 和 $X_5$ 的聯合分布，每一項都只是 $X_n$ 自己 cdf 下的面積。所以這是依分布收斂型的概念，不是依機率收斂型的概念，因此他把這句話用括號括起來。

【口頭】[▶ 1:36:46](https://youtu.be/Y95vJYZvvig?t=5806) 為什麼不直接定義成「$\sup_n E|X_n| < \infty$」？因為那樣**不等價、而且太弱**（見下一節），中央極限定理需要的是上面這個定義。老師提到：早期（大約 1900 年代）有人用 $\sup_n E|X_n| < \infty$ 當一致可積的定義，後來發現現在這個定義比較好，就逐漸統一了。

### 9.4 三個圈圈

[▶ 1:40:21](https://youtu.be/Y95vJYZvvig?t=6021)（`25-37`–`25-39`）

**Lemma（`25-37`）**：一致可積 $\implies \sup_{n \ge 1} E\left[\left|X_n\right|\right] < \infty$。

**證明**：對任意 $\varepsilon > 0$ 存在 $\alpha'$ 使 $\sup_n \int_{[|x| \ge \alpha']} |x|\, dF_{X_n} < \varepsilon$，所以
$$
\sup_{n \ge 1} E\left[\left|X_n\right|\right] = \sup_{n \ge 1} \left( \int_{[|x| < \alpha']} |x|\, dF_{X_n}(x) + \int_{[|x| \ge \alpha']} |x|\, dF_{X_n}(x) \right) \le \alpha' + \varepsilon < \infty. \qquad \blacksquare
$$

**反方向不成立（`25-38`）**：令 $\Pr[X_n = 0] = 1 - \frac{1}{n}$、$\Pr[X_n = n] = \frac{1}{n}$。
- $E\left[\left|X_n\right|\right] = n \cdot \frac{1}{n} = 1$ 對每個 $n$，所以 $\sup_n E|X_n| = 1 < \infty$。
- 但
  $$
  \int_{[|x| > \alpha]} |x|\, dF_n(x) = \begin{cases} 0, & n < \alpha, \\ 1, & n > \alpha, \end{cases}
  $$
  不管 $\alpha$ 多大，總有 $n > \alpha$，所以 $\sup_n \int_{[|x| > \alpha]} |x|\, dF_n = 1 \not\to 0$，不是一致可積。

【口頭】[▶ 1:41:55](https://youtu.be/Y95vJYZvvig?t=6115) 這個二元隨機變數不是 0 就是 $n$。$n = 100$ 時是 0 或 100，機率 0.99、0.01；$n = 10000$ 時跑到 10000，但只有萬分之一的機率。機率質量一直往外跑，但跑得剛好讓期望值永遠是 1（cdf 底下的面積不變）。所以**光看期望值不準**：期望值有界，不代表機率沒有往外拉。

**Remark（`25-39`）**：上例中 $n > \alpha$ 時 $E|X_n| = \int_{[|x| > \alpha]} |x|\, dF_n$，所以「$E|X_n|$ 一致有界」不代表「外面那塊一致趨近 0」。

**但再多一點點動差就夠了**（`25-39`）：
$$
\sup_{n \ge 1} E\left[\left|X_n\right|^{1+\varepsilon}\right] < \infty \ (\text{某個 } \varepsilon > 0) \implies \{X_n\} \text{ 一致可積}.
$$
講義說可以用下一節的推廣 Markov 不等式（$b = 1$、$k = \varepsilon$）證明。以下**不是逐字稿內容**，是依講義提示補寫的：設 $\sup_n E|X_n|^{1+\varepsilon} = C < \infty$，則
$$
\sup_{n \ge 1} \int_{[|x| \ge \alpha]} |x|\, dF_{X_n}(x) \le \sup_{n \ge 1} \frac{E\left[\left|X_n\right|^{1+\varepsilon}\right]}{\alpha^{\varepsilon}} = \frac{C}{\alpha^{\varepsilon}} \xrightarrow{\alpha \to \infty} 0.
$$

**三個圈圈**（[▶ 1:44:59](https://youtu.be/Y95vJYZvvig?t=6299)，老師畫的圖）：

$$
\left\{ \sup_n E\left[\left|X_n\right|^{1+\varepsilon}\right] < \infty \right\}
\ \subsetneq\
\left\{ \text{一致可積} \right\}
\ \subsetneq\
\left\{ \sup_n E\left[\left|X_n\right|\right] < \infty \right\}.
$$

【口頭】[▶ 1:43:57](https://youtu.be/Y95vJYZvvig?t=6237) 和中央極限定理（CLT）的歷史連結（老師要大家圈起來的重點）：大約 1900 年代，大家觀察到雜訊好像都是高斯，想從數學上證明為什麼，於是問「一串隨機變數做平均、乘上 $\sqrt{n}$，什麼時候收斂到高斯」。
- **Lindeberg** 找到的條件是「一致可積」那種形式（切 $\alpha$、看外面），形式醜、不自然，但幾乎是「若且唯若」的條件——老師說 Lindeberg 比較高明。
- **Lyapunov** 的條件只看動差，但要看更高階的動差，是比較小的圈圈、過強的條件；好處是動差比較自然、好量（例如只要能量／二階動差不跑掉）。
- 直覺：CLT 成立的涵蓋條件就是「沒有任何一個隨機變數主導（dominate）整個平均」。

（講義 `9.pdf` `27-23` 對應的精確說法：Lindeberg 條件在「各變異數一致且漸近可忽略」的前提下，是正規化列和收斂到標準常態的**充要**條件；Lyapounov 條件用的是 $2 + \delta$ 階動差，是 Lindeberg 條件的一個常用充分條件。老師這裡口頭用 $1 + \varepsilon$ 的圈圈類比，精確形式留到 CLT 那幾集。）

### 9.5 推廣的 Markov 不等式

[▶ 1:46:32](https://youtu.be/Y95vJYZvvig?t=6392)（`25-40`）

【口頭】Markov 是 Chebyshev 的學生；Chebyshev 不等式是 Markov 不等式的特例。

- **Markov 不等式**：$\displaystyle \int_{[|x| \ge \alpha]} dF_X(x) = \Pr\left[\left|X\right| \ge \alpha\right] \le \frac{1}{\alpha^k} E\left[\left|X\right|^k\right]$。
- **推廣的 Markov 不等式（generalized Markov's inequality）**：
  $$
  \int_{[|x| \ge \alpha]} |x|^b\, dF_X(x) \le \frac{1}{\alpha^k} E\left[\left|X\right|^{b+k}\right].
  $$

**證明**：
$$
E\left[\left|X\right|^{b+k}\right] = \int |x|^{b+k}\, dF_X(x) \ge \int_{[|x| \ge \alpha]} |x|^{b+k}\, dF_X(x) = \int_{[|x| \ge \alpha]} |x|^{k} |x|^{b}\, dF_X(x) \ge \alpha^k \int_{[|x| \ge \alpha]} |x|^b\, dF_X(x).
$$
（在 $|x| \ge \alpha$ 上 $|x|^k \ge \alpha^k$，把 $\alpha^k$ 拉出來。）$\blacksquare$

### 9.6 Theorem 25.12：依分布收斂＋一致可積 ⇒ 期望值收斂

[▶ 1:48:04](https://youtu.be/Y95vJYZvvig?t=6484)（`25-42`–`25-43`）

> **Theorem 25.12**：若 $X_n \Rightarrow X$ 且 $\{X_n\}$ 一致可積，則 $X$ 可積，且 $E\left[X_n\right] \to E\left[X\right]$。

【口頭】依分布收斂這麼弱的收斂，什麼時候能推出期望值也收斂？答案是加上一致可積：分布的質量（以期望值的角度看）不會跑掉。老師說它其實就是**控制收斂定理（dominated convergence theorem）**的變形：切割之後被「控制」住了，不會跑掉。

**證明**：
1. **$X$ 可積**：由 Theorem 25.11 和 9.4 的 Lemma，
   $$
   E\left[\left|X\right|\right] \le \liminf_{n \to \infty} E\left[\left|X_n\right|\right] \le \sup_{n \ge 1} E\left[\left|X_n\right|\right] < \infty.
   $$
2. **截斷後的期望值收斂**：定義 $Y_n = X_n I_{[|X_n| < \alpha]}$、$Y = X I_{[|X| < \alpha]}$（用 $\alpha$ 切掉尾巴，$|Y_n|, |Y| < \alpha$）。因 $X_n \Rightarrow X$，有 $Y_n^+ \Rightarrow Y^+$。
   以下**不是逐字稿內容**，是依 Mapping theorem 推論的補充：$Y_n^+ = h(X_n)$，其中 $h(x) = \max(x, 0) \cdot I_{[|x| < \alpha]}$ 只在 $x = \alpha$ 不連續；所以 Mapping theorem 需要 $\Pr[X = \alpha] = 0$。同理，後面的 $Y_n^- \Rightarrow Y^-$ 截斷點在 $x = -\alpha$，需要 $\Pr[X = -\alpha] = 0$。合起來就是要求 $\Pr[X = \pm\alpha] = 0$。點質量最多可數個，所以 $\alpha$ 一律取 $\pm\alpha$ 都不是點質量的值，最後讓 $\alpha \to \infty$ 沿著這些值走即可。講義沒有寫出這個條件。
   
   對兩個**非負**的序列套 Theorem 25.11（$Y_n^+ \ge 0$，且 $\alpha - Y_n^+ > 0$；$\alpha - Y_n^+ \Rightarrow \alpha - Y^+$）：
   $$
   E\left[Y^+\right] \le \liminf_{n \to \infty} E\left[Y_n^+\right], \qquad
   \alpha - E\left[Y^+\right] \le \liminf_{n \to \infty} \left(\alpha - E\left[Y_n^+\right]\right) = \alpha - \limsup_{n \to \infty} E\left[Y_n^+\right].
   $$
   第二式得 $\limsup_n E[Y_n^+] \le E[Y^+]$，合起來 $\limsup \le E[Y^+] \le \liminf$，而 $\limsup \ge \liminf$，所以全部相等：$\lim_n E[Y_n^+] = E[Y^+]$。【口頭】這就是 Fatou 用兩次：「下面的面積比上面的面積小」，正著用一次、用 $\alpha$ 翻過來再用一次。同理 $\lim_n E[Y_n^-] = E[Y^-]$，所以 $\lim_n E[Y_n] = E[Y]$。
3. **把尾巴加回來**（`25-43`）：
   $$
   \begin{aligned}
   \left| \int x\, dF_{X_n}(x) - \int x\, dF_X(x) \right|
   &= \left| \int_{[|x| < \alpha]} x\, dF_{X_n} - \int_{[|x| < \alpha]} x\, dF_X + \int_{[|x| \ge \alpha]} x\, dF_{X_n} - \int_{[|x| \ge \alpha]} x\, dF_X \right| \\
   &\le \left| \int y\, dF_{Y_n}(y) - \int y\, dF_Y(y) \right| + \sup_{n \ge 1} \int_{[|x| \ge \alpha]} |x|\, dF_{X_n}(x) + \int_{[|x| \ge \alpha]} |x|\, dF_X(x).
   \end{aligned}
   $$
   （三角不等式 $|a + b| \le |a| + |b|$，尾巴那項用絕對值放大、再對 $n$ 取 sup。）
4. 令 $n \to \infty$，第一項 → 0（步驟 2）：
   $$
   \limsup_{n \to \infty} \left| E\left[X_n\right] - E\left[X\right] \right| \le \sup_{n \ge 1} \int_{[|x| \ge \alpha]} |x|\, dF_{X_n}(x) + \int_{[|x| \ge \alpha]} |x|\, dF_X(x).
   $$
   再令 $\alpha \to \infty$：第一項 → 0 是一致可積的定義，第二項 → 0 是 $X$ 可積的定義。$\blacksquare$

【口頭】[▶ 1:52:08](https://youtu.be/Y95vJYZvvig?t=6728) 這就是 **Lindeberg 條件**的由來：任何期望值都是對實數積分，積分時一定會切成「$< \alpha$」和「$\ge \alpha$」兩塊分別處理，外面那塊要一致地趨近 0——從這裡就看得出為什麼真的需要這個條件。

### 9.7 推論（`25-44`）與一致可積的判別法（`25-41`）

[▶ 1:53:08](https://youtu.be/Y95vJYZvvig?t=6788)

> **Corollary（`25-44`）**：設 $r$ 是正整數。若 $X_n \Rightarrow X$ 且 $\sup_{n \ge 1} E\left[\left|X_n\right|^{r+\varepsilon}\right] < \infty$（某 $\varepsilon > 0$），則 $|X|^r$ 可積，且 $E\left[\left|X_n\right|^r\right] \to E\left[\left|X\right|^r\right]$。

**證明**：Theorem 25.12 直接套用到 $\{|X_n|^r\}$：
1. $h(x) = |x|^r$ 是連續函數（沒有不連續點），由 Mapping theorem，$X_n \Rightarrow X$ 推得 $|X_n|^r \Rightarrow |X|^r$。
2. $\sup_n E\left[\left(|X_n|^r\right)^{1 + \varepsilon/r}\right] = \sup_n E\left[|X_n|^{r+\varepsilon}\right] < \infty$，由 9.4 得 $\{|X_n|^r\}$ 一致可積。$\blacksquare$

【口頭】這是 Lyapunov 的想法：不用一致可積（Lindeberg 那個複雜、不自然的式子——它甚至不是真正的期望值，只是外面切一小塊），改用更強的動差條件。例如 $r + \varepsilon = 2$：只要二階動差（能量）一致有界，就有類似的結論。動差比較自然、可量測，但條件過強；確實有些情況動差沒有任何上界，中央極限定理仍然成立。

**一致可積的判別法**（[▶ 1:56:09](https://youtu.be/Y95vJYZvvig?t=6969)，`25-41`；老師說課本沒有，是他自己加的）。【口頭】一致可積的形式很怪（切 $\alpha$、$\alpha \to \infty$、還要對所有 $n$），很不好檢驗，所以需要一個好用的判別法：

> **Lemma**：若存在**可積**隨機變數 $Z$，使
> $$
> \Pr\left[\left|X_n\right| \ge t\right] \le \Pr\left[\left|Z\right| \ge t\right] \quad \text{對所有 } t \text{ 和 } n,
> $$
> 則 $\{X_n\}$ 一致可積。

也就是：找一個 $Z$，它的互補 cdf（complementary cdf，$1 - $ cdf）**整條壓在**每一個 $|X_n|$ 的互補 cdf 上面；只要這個 $Z$ 可積（一維時用 $E|Z| < \infty$ 檢驗就好），整個序列就一致可積。

**證明**：
1. 對非負隨機變數 $X$，有
   $$
   \int_{[x \ge \alpha]} x\, dF_X(x) = \alpha \Pr\left[X \ge \alpha\right] + \int_{\alpha}^{\infty} \Pr\left[X \ge t\right] dt.
   $$
   以下**不是逐字稿內容**，是補寫的推導：對 $x \ge \alpha$ 寫 $x = \alpha + \int_{\alpha}^{\infty} I_{[t \le x]}\, dt$，代入後交換積分順序（被積函數非負），$\int_{[x \ge \alpha]} \int_{\alpha}^{\infty} I_{[t \le x]}\, dt\, dF_X(x) = \int_{\alpha}^{\infty} \Pr[X \ge t]\, dt$（$t \ge \alpha$ 時 $[X \ge t] \subset [X \ge \alpha]$）。
2. 套到 $|X_n|$，用假設逐點壓住，再反向套用步驟 1 的等式到 $|Z|$：
   $$
   \begin{aligned}
   \int_{[|x| \ge \alpha]} |x|\, dF_{X_n}(x)
   &= \alpha \Pr\left[\left|X_n\right| \ge \alpha\right] + \int_{\alpha}^{\infty} \Pr\left[\left|X_n\right| \ge t\right] dt \\
   &\le \alpha \Pr\left[\left|Z\right| \ge \alpha\right] + \int_{\alpha}^{\infty} \Pr\left[\left|Z\right| \ge t\right] dt
   = \int_{[|z| \ge \alpha]} |z|\, dF_Z(z).
   \end{aligned}
   $$
3. 右邊和 $n$ 無關，所以對 $n$ 取 sup 仍成立；$Z$ 可積，$\alpha \to \infty$ 時右邊 → 0。$\blacksquare$

---

## 10. 特徵函數（Characteristic Function）入門

### 10.1 定義與「它就是傅立葉轉換」

[▶ 1:58:41](https://youtu.be/Y95vJYZvvig?t=7121)（`8.pdf` `26-1`）

【口頭】Section 26 非常重要。Billingsley 的書有三十幾章，一學期只能跳著教，但不管怎麼跳，**特徵函數一定要教**。因為特徵函數就是傅立葉轉換：知道一個訊號的頻譜就完全知道這個訊號；同樣地，特徵函數完全決定一個隨機變數的特性，所以叫「characteristic」function。我們是工程背景，所以一定要用傅立葉轉換的角度看它。

> **定義（特徵函數）**：隨機變數 $X$ 的特徵函數定義為（$t$ 為實數）
> $$
> \varphi(t) = \int_{-\infty}^{\infty} e^{itx}\, dF_X(x) = \int_{-\infty}^{\infty} \cos(tx)\, dF_X(x) + i \int_{-\infty}^{\infty} \sin(tx)\, dF_X(x).
> $$

- $e^{itx}$ 的實部是 $\cos(tx)$、虛部是 $\sin(tx)$，兩者都是**有界連續函數**，所以兩個積分都 well-defined，中間乘上虛數單位 $i = \sqrt{-1}$。
- $\varphi(t) = M(it)$，$M$ 是動差生成函數（MGF，見第 2 集）。【口頭】但這只是形式上的關係：MGF 在很多情況下沒有定義，不一定能這樣代。
- 特徵函數是 cdf 的**（反）傅立葉轉換**。【口頭】因為指數上沒有負號（$e^{+itx}$），所以叫 inverse Fourier transform，兩者完全對稱。

**和 MGF 的最大差別**（[▶ 2:00:44](https://youtu.be/Y95vJYZvvig?t=7244)）：MGF 的定義特別強調「只在積分有限的地方有定義」，特徵函數的定義裡沒有這句話，因為它**永遠有限**。【口頭】例如 **Cauchy 分布**的 MGF 只在原點有定義（$M(0) = 1$），其他地方都是無限大；Student-t 分布也一樣。所以 MGF 的定義不完整，也沒辦法完全決定分布；特徵函數沒有任何一點是 undefined。

### 10.2 為什麼永遠存在、為什麼能唯一決定分布

[▶ 2:01:47](https://youtu.be/Y95vJYZvvig?t=7307)（`26-1`）

**永遠存在**：講義的理由是「分布函數永遠可積」。【口頭】學工程都知道傅立葉轉換不一定存在：訊號 $g(t)$ 要有傅立葉轉換，需要 $\int |g(t)|\, dt < \infty$，還要滿足 **Dirichlet 條件**（在任何有界區間內，不連續點和局部極值的個數都要有限）。但特徵函數沒有這個問題：
- 若 $X$ 有機率密度函數（pdf）$f$，則 $dF_X(x) = f(x)\, dx$，$\varphi(t) = \int e^{itx} f(x)\, dx$ 就是對 pdf 做傅立葉轉換，而 $\int |f(x)|\, dx = 1$ 一定有限。
- 一般情況：$|e^{itx}| = 1$，總機率是 1，所以積分永遠有限（見 10.3 的 $|\varphi(t)| \le 1$）。

**唯一決定分布**（[▶ 2:04:19](https://youtu.be/Y95vJYZvvig?t=7459)）：知道特徵函數，就畫得出 cdf。【口頭】要注意：傅立葉轉換其實**只決定連續點**——兩個函數若只有不連續點的值不同，傅立葉轉換可能一樣（傅立葉轉換看不出跳躍點上的值）。但在機率裡，合法的 cdf 一定**右連續**，所以不連續點的值也被連續點決定（和 5.4 弱極限唯一的論證一樣）。因此在機率的世界才說「特徵函數完全、唯一地決定 cdf」。

### 10.3 基本性質（`26-2`–`26-3`）

[▶ 2:05:55](https://youtu.be/Y95vJYZvvig?t=7555)

**`26-2` 三個基本性質**（之後都會用到）：
1. **獨立和 → 相乘**：$X, Y$ 獨立時，$E\left[e^{it(X+Y)}\right] = E\left[e^{itX}\right] E\left[e^{itY}\right]$，所以和的特徵函數等於個別特徵函數的乘積（和 MGF 一樣）。
2. **唯一決定分布函數**（10.2）。
3. **特徵函數逐點收斂 ⇒ 隨機變數依分布收斂**。
   【口頭】[▶ 2:06:58](https://youtu.be/Y95vJYZvvig?t=7618) 為什麼叫「逐點收斂（pointwise convergence）」？特徵函數已經取過期望值，它是 $t$ 的**確定性函數**，沒有隨機性了。所以不能談依分布、依機率或以機率 1 收斂，只能談 $\varphi_n(t) \to \varphi(t)$ 一點一點收斂——就是微積分裡兩個確定函數的收斂。因為傅立葉轉換唯一決定分布的所有連續點，所以特徵函數收斂就帶出依分布收斂。
   【口頭】這就是將來證明**中央極限定理**的方法：在「頻域（frequency domain）」證明一串特徵函數收斂到高斯的特徵函數，就得到依分布收斂到高斯。（精確敘述是之後的 Theorem 26.3 continuity theorem，講義 `9.pdf` 證 CLT 時引用。）

**`26-3` 特徵函數本身的性質**：
1. $\varphi(0) = 1$：$t = 0$ 時 $e^{0} = 1$，期望值是 1。
2. $|\varphi(t)| \le 1$ 對所有 $t \in \mathbb{R}$。【口頭】$\varphi(t)$ 是複數（例如 $a + ib$），在複數平面上它永遠落在**單位圓內**。（理由：$|\varphi(t)| = \left|\int e^{itx}\, dF_X\right| \le \int |e^{itx}|\, dF_X = 1$。）
3. **$\varphi(t)$ 一致連續（uniformly continuous）**。

> **定義（一致連續）**：函數 $f$ 在集合 $A$ 上**一致連續**，若對任意 $\delta > 0$，存在 $h > 0$ 使
> $$
> \sup_{\{(x, y) \in A^2 :\ |x - y| \le h\}} \left| f(x) - f(y) \right| < \delta.
> $$

【口頭】[▶ 2:09:31](https://youtu.be/Y95vJYZvvig?t=7771) 一般的連續函數，某一點可能比較平滑、某一點比較不平滑；一致連續要求**每一點都一樣平滑**。例如 $h = 0.1$：$[1, 1.1]$、$[3, 3.1]$、$[5.6, 5.7]$……任何兩點距離 $\le 0.1$ 的地方，函數值的差都不能大，取 sup 也要很小，大家一起被壓下來。這比傳統的連續更強。特徵函數不只連續，而且是「一起平滑」，這是它非常重要的特性。
⚠️ 逐字稿缺字：老師在 [▶ 2:09:31](https://youtu.be/Y95vJYZvvig?t=7771) 與 [▶ 2:10:33](https://youtu.be/Y95vJYZvvig?t=7833) 兩度說成「uniformly convergence」，依講義 `26-3` 與 [▶ 2:11:03](https://youtu.be/Y95vJYZvvig?t=7863) 的結語，應為 uniformly continuous（一致連續）。

【講義補充】`26-4` 有一致連續的證明（$|\varphi(t + h) - \varphi(t)| \le 2E\left[\left|\sin(hX/2)\right|\right]$，上界和 $t$ 無關），`26-5` 之後是特徵函數的 Taylor 展開；本集沒講，下一集繼續。

【口頭】[▶ 2:11:33](https://youtu.be/Y95vJYZvvig?t=7893) 今天講到這裡，記得交作業。

---

## 11. 一頁速查表

### 定義

| 概念 | 定義 | 重點 |
|---|---|---|
| 依分布收斂 $X_n \Rightarrow X$ | $\Pr[X_n \le x] \to \Pr[X \le x]$，對所有 $\Pr[X = x] = 0$ 的 $x$ | 只看 cdf、只看連續點；不需要同一機率空間；又叫 convergence in law |
| 依機率收斂 $X_n \xrightarrow{p} X$ | $\Pr[\lvert X_n - X\rvert > \varepsilon] \to 0$ | 需要聯合分布 ⇒ 必須在同一機率空間 |
| tightness | $\forall \varepsilon\ \exists x, y$：$F_n(x) < \varepsilon$、$F_n(y) > 1 - \varepsilon$（$n$ 夠大） | 機率質量不逃到無窮遠；對應實數數列的有界 |
| 可積 | $\lim_{\alpha \to \infty} \int_{[\lvert x\rvert \ge \alpha]} \lvert x\rvert\, dF_X = 0$ | $\iff E\lvert X\rvert < \infty$ |
| 一致可積 | $\lim_{\alpha \to \infty} \sup_n \int_{[\lvert x\rvert \ge \alpha]} \lvert x\rvert\, dF_{X_n} = 0$ | 外面那塊對所有 $n$ 一致趨近 0 |
| 特徵函數 | $\varphi(t) = \int e^{itx}\, dF_X(x)$ | cdf 的（反）傅立葉轉換；永遠存在；$\varphi(0) = 1$、$\lvert\varphi\rvert \le 1$、一致連續 |
| 一致連續 | $\forall \delta\ \exists h$：$\sup_{\lvert x - y\rvert \le h} \lvert f(x) - f(y)\rvert < \delta$ | 每一點「一樣平滑」 |

### 定理與證明關鍵一步

| 定理 | 敘述 | 關鍵一步 |
|---|---|---|
| **AB 不等式** | $\Pr[A \le a] - \Pr[\lvert A - B\rvert > b] \le \Pr[B \le a + b]$ | $\Pr[G] - \Pr[H] \le \Pr[G \cap H^c]$；$B \le A + b \le a + b$ |
| 依機率 ⇒ 依分布 | $X_n \xrightarrow{p} X \implies X_n \Rightarrow X$ | AB 兩次：$F(x - \varepsilon) \le \liminf \le \limsup \le F(x + \varepsilon)$，連續點 $\varepsilon \to 0$ |
| 退化極限 | $\Pr[X = a] = 1$：$X_n \Rightarrow X \iff \Pr[\lvert X_n - a\rvert \ge \varepsilon] \to 0$ | 和常數的聯合分布永遠確定；$a \pm \varepsilon$ 都是連續點 |
| $\delta_n X_n \Rightarrow 0$ | $X_n \Rightarrow X$、$\delta_n \to 0$ | 選 $x$ 使 $\Pr[\lvert X\rvert \ge x] < \eta$；$\lvert\delta_n\rvert < \varepsilon / x$ 時 $\Pr[\lvert\delta_n X_n\rvert \ge \varepsilon] \le \Pr[\lvert X_n\rvert \ge x] < 2\eta$ |
| Thm 25.4 | $X_n \Rightarrow X$、$X_n - Y_n \Rightarrow 0 \implies Y_n \Rightarrow X$ | AB 兩次，$y' = x - \varepsilon$、$y'' = x + \varepsilon$ 避開點質量 |
| Thm 25.5（二維） | $X_{n,m} \Rightarrow X_m$、$X_m \Rightarrow X$、$\lim_m \limsup_n \Pr[\lvert X_{n,m} - Y_n\rvert > \varepsilon] = 0 \implies Y_n \Rightarrow X$ | 同上；**先 $n \to \infty$ 再 $m \to \infty$** |
| 弱極限唯一 | $F_n \Rightarrow F$、$F_n \Rightarrow G \implies F \equiv G$ | 連續點相等＋右連續 |
| Skorohod（25.6） | $\mu_n \Rightarrow \mu$ ⇒ 同一空間上有同分布的 $Y_n(\omega) \to Y(\omega)$ 逐點 | 不證；cdf 就夠了 |
| Mapping theorem | $X_n \Rightarrow X$、$\Pr[X \in D_h] = 0 \implies h(X_n) \Rightarrow h(X)$ | 不證；例：$a_n X_n + b_n \Rightarrow aX + b$（用 $\delta_n X_n$ 定理＋25.4） |
| Thm 25.8 | $F_n \Rightarrow F \iff \int f\, dF_n \to \int f\, dF$ 對所有有界連續 $f$ | 反例：有理數指示函數（有界、處處不連續），$1 \not\to 0$ |
| Helly（25.9） | 任何 cdf 序列有子序列在連續點收斂到非遞減右連續的 $F$ | 對角線法抽出在所有有理數上收斂的子序列；$F(x) = \inf\{G(r) : r > x\}$；inf 定義＋夾擠 |
| 對角線法 | 有界二維陣列存在同一組 $n_k$ 使每一列都收斂 | 逐列取子序列，最後取對角線 $n_{k,k}$ |
| Thm 25.10 | Helly 極限是 cdf $\iff$ tight | 充分：$F(x) \le \varepsilon$、$F(y) \ge 1 - \varepsilon$；必要：cdf 兩端極限 0、1 |
| Example 25.10 | 高斯序列：$m_n, \sigma_n$ 有界 ⇒ tight；$m_n$ 無界 ⇒ 不 tight | Markov：$\Pr[\lvert X_n\rvert > a] \le (\sigma_{\max}^2 + m_{\max}^2) / a^2$；$\Pr[X_n \ge m_n] = \frac{1}{2}$ |
| Thm 25.11 | $X_n \Rightarrow X \implies E\lvert X\rvert \le \liminf E\lvert X_n\rvert$ | Fatou 引理（嚴格做法：先用 Skorohod 放到同一空間） |
| 三個圈圈 | $\sup E\lvert X_n\rvert^{1+\varepsilon} < \infty$ ⊊ 一致可積 ⊊ $\sup E\lvert X_n\rvert < \infty$ | 反例 $\Pr[X_n = n] = 1/n$；推廣 Markov：$\int_{[\lvert x\rvert \ge \alpha]} \lvert x\rvert\, dF \le E\lvert X\rvert^{1+\varepsilon} / \alpha^\varepsilon$ |
| 推廣 Markov | $\int_{[\lvert x\rvert \ge \alpha]} \lvert x\rvert^b\, dF \le E\lvert X\rvert^{b+k} / \alpha^k$ | $\lvert x\rvert \ge \alpha$ 上 $\lvert x\rvert^k \ge \alpha^k$ |
| **Thm 25.12** | $X_n \Rightarrow X$＋一致可積 ⇒ $X$ 可積且 $E X_n \to E X$ | 截斷 $Y_n = X_n I_{[\lvert X_n\rvert < \alpha]}$，Fatou 正反各一次；尾巴用一致可積壓到 0 |
| Cor. 25-44 | $X_n \Rightarrow X$、$\sup E\lvert X_n\rvert^{r+\varepsilon} < \infty$ ⇒ $E\lvert X_n\rvert^r \to E\lvert X\rvert^r$ | $\lvert x\rvert^r$ 連續＋$(r + \varepsilon)$ 階動差 ⇒ $\{\lvert X_n\rvert^r\}$ 一致可積 |
| 判別法 25-41 | $\Pr[\lvert X_n\rvert \ge t] \le \Pr[\lvert Z\rvert \ge t]$、$Z$ 可積 ⇒ 一致可積 | $\int_{[x \ge \alpha]} x\, dF = \alpha \Pr[X \ge \alpha] + \int_\alpha^\infty \Pr[X \ge t]\, dt$ |
| 特徵函數性質 | 獨立和 → 相乘；唯一決定分布；逐點收斂 ⇒ 依分布收斂 | $E[e^{it(X+Y)}] = E[e^{itX}] E[e^{itY}]$；右連續補上跳躍點 |

---

## 12. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| Theorem 25.1（uniform distribution modulo 1）的證明 | Section 26（`8.pdf`）用特徵函數證明，預計第 09–10 集 |
| 特徵函數的一致連續證明（`26-4`）、Taylor 展開（`26-5` 起） | 第 09 集（`8.pdf` 後續） |
| 特徵函數逐點收斂 ⇒ 依分布收斂 | Theorem 26.3（continuity theorem），用來證中央極限定理（`9.pdf`，預計第 10–11 集） |
| Theorem 25.5（二維收斂）、AB 不等式 | 中央極限定理的證明（老師說會用到二維隨機變數） |
| 一致可積、Lindeberg 與 Lyapunov 的圈圈 | `9.pdf` Theorem 27.2（Lindeberg theorem）、Lyapounov's condition（`27-23`） |
| Skorohod 定理 | 布朗運動（`12.pdf`，Section 37，預計第 12 集） |
| tightness、escape to infinity | 無窮可分分布（`10.pdf`）等需要確認極限是合法分布的地方 |

---

## 附：本集一句話總結

> **依分布收斂只看 cdf 的連續點、不需要同一個機率空間，所以很弱、很好用：一個「AB 不等式」就證完它的各種性質；Helly 定理保證任何 cdf 序列都有收斂的子序列，而 tightness 正是極限為 cdf 的充要條件；要從依分布收斂推出期望值收斂，需要一致可積；最後特徵函數（cdf 的傅立葉轉換）永遠存在、唯一決定分布，將用來證明中央極限定理。**

---

## ⚠️ 待確認清單

1. 上課日期待補：逐字稿和講義都沒有日期。（另：第 01 集 frontmatter 的 2020/09/19 是星期六，但課綱寫週五上課，可能也需要核對。）

---

*筆記依據陳伯寧教授「通訊高等機率」Lec08 錄影逐字稿（whisper large-v3-turbo，2:11:45）與講義 `7.pdf`（Section 25，`25-7`–`25-44`）、`8.pdf`（Section 26，`26-1`–`26-3`）整理。*
