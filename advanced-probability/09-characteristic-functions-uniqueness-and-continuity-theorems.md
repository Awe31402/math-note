---
course: 通訊高等機率（陽明交大電機系，109學年度，陳伯寧）
episode: 9
lecture: Lec09
date: 待補
video: https://youtu.be/sI4o8zs-Esc
notes: '講義 `8.pdf`（Section 26: Characteristic Functions）`26-4` ～ `26-57`'
---

# 第 9 集 · Lec09：特徵函數的 Taylor 展開、唯一性定理與連續性定理 [▶ 影片](https://youtu.be/sI4o8zs-Esc)

← 上一集：[08](08-convergence-in-distribution-and-characteristic-functions.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[10](10-fourier-series-weyl-criterion-and-lindeberg-clt.md) →

> **課程**：通訊高等機率（Advanced Probability for Communications，課號 `ECM9028`），陽明交大電機系 109 學年度 — 第 9 集
> **講者**：陳伯寧教授（Po-Ning Chen）
> **來源**：YouTube 錄影逐字稿（2:06:03，whisper large-v3-turbo）＋ 講義 `8.pdf` `26-4`–`26-57`
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【Q&A】` 學生主動提問與回答
> - `【講義補充】` 講義有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「characteristic function（特徵函數）」聽成「特性函數 / characterized function / curricular function / 特勤函數 / 特型函數」（老師口頭說「特性函數」，本筆記與第 08 集一致寫「特徵函數」），「Fourier transform」聽成「福利的轉換 / 負利的轉換 / 負列轉換 / 複裂轉換 / 伏力的轉換」，「Fourier series」聽成「Fully A Series / 負列極數 / 負列系列」，「Dirac delta function」聽成「Direct Delta / Direct Dealer / Direct Data Function」，「Taylor」聽成「Tyler / Tiler / Tether / 態勒 / 太勒 / 太大」，「remainder」聽成「remender」，「Riemann」聽成「Reiman / Reimann / rhymen」，「Lebesgue」聽成「Lebesgue / the best / lebesque / Lebex / Lebet」，「Fubini」聽成「負比尼 / 負比例」，「bounded convergence theorem」聽成「Bounded Conversion / Bounding Conversion / Boundly Convergence」，「dominated convergence theorem」聽成「dominant conversion theorem」，「Helly」聽成「Haley / Heli / Helith / Helithium / 黑力」，「tight / tightness」聽成「Tite / tide / tied」，「Cauchy」聽成「Colch / Coldry / culture distribution」，「Stieltjes notation」聽成「steutist notation」，「Stirling」聽成「Storing」，「sinc function」聽成「Sync / sink 函數」，「sine integral $S(T)$」聽成「sine Psi function / si function」，「moment」聽成「molt / moment」，「time domain」聽成「Title 面 / tidal 面 / tide domain」，「Weyl」未出現（講義 `26-62` 才出現），「趨近於」聽成「去距離 / 趨勁於 / 取均於 / 區區」。以下正文一律依講義還原為正確術語，不再逐處標註。

> 這一集從 `8.pdf` `26-4` 一路講到 `26-57`，是 Section 26（特徵函數）的主體。老師一直把特徵函數當成**機率版的傅立葉轉換**來講，四條主線：(1) **特徵函數一定一致連續**，以及**它的 Taylor 展開**：從 $e^{ix}$ 的 Taylor 公式導出關鍵不等式 $\left|e^{ix} - \sum_{k=0}^{n} \frac{(ix)^k}{k!}\right| \le \min\left\{\frac{|x|^{n+1}}{(n+1)!}, \frac{2|x|^n}{n!}\right\}$（老師稱「三顆星不等式」），再推出「有 $k$ 階動差 ⇒ $\varphi$ 在原點 $k$ 次可微且 $\varphi^{(k)}(0) = i^k E[X^k]$」；(2) **Riemann-Lebesgue 定理**（有密度 ⇒ $\varphi(t) \to 0$）；(3) **唯一性定理 Theorem 26.2**：用 sinc 函數的積分 $S(T) \to \pi/2$ 與 Fubini、有界收斂定理，從 $\varphi$ 還原 $\Pr[a < X \le b]$；並從證明多讀出「$\int|\varphi| < \infty$ ⇒ 沒有點質量、有一致連續的密度」，用七個常見分布驗證「尾巴衰減速度決定另一邊的平滑度」；(4) **連續性定理 Theorem 26.3**：$X_n \Rightarrow X \iff \varphi_{X_n}(t) \to \varphi_X(t)$，證明的關鍵是「極限函數在 $0$ 連續 ⇒ tight」再配合 Helly 定理。最後預告「uniformly distributed modulo 1」（亂數產生器），並開始講用**傅立葉級數**決定 $[0, 2\pi]$ 上分布的定理。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 特徵函數一致連續（`26-4`）](#1-特徵函數一致連續26-4)
- [2. 特徵函數的 Taylor 展開](#2-特徵函數的-taylor-展開)
  - [2.1 帶餘項的 Taylor 公式與 $e^{ix}$（`26-5`）](#21-帶餘項的-taylor-公式與-eix26-5)
  - [2.2 降一階的餘項與「三顆星不等式」（`26-6`–`26-9`）](#22-降一階的餘項與三顆星不等式26-626-9)
  - [2.3 什麼時候有完整的 Taylor 級數（`26-10`–`26-11`）](#23-什麼時候有完整的-taylor-級數26-1026-11)
  - [2.4 有 $k$ 階動差 ⇒ $\varphi^{(k)}(0) = i^k E[X^k]$（`26-12`–`26-15`）](#24-有-k-階動差--varphik0--ik-exk26-1226-15)
- [3. Riemann-Lebesgue 定理（Theorem 26.1，`26-16`–`26-17`）](#3-riemann-lebesgue-定理theorem-26126-1626-17)
- [4. 獨立和與 $-X$（`26-18`）](#4-獨立和與--x26-18)
- [5. 唯一性定理（Theorem 26.2）](#5-唯一性定理theorem-262)
  - [5.1 準備一：$S(T) = \int_0^T \frac{\sin x}{x}dx \to \frac{\pi}{2}$ 與 Fubini 定理（`26-20`–`26-23`）](#51-準備一st--int_0t-fracsin-xxdx-to-fracpi2-與-fubini-定理26-2026-23)
  - [5.2 準備二：$\int_{-T}^{T} \frac{e^{itx}}{it}dt = 2\,\mathrm{sgn}(x) S(T|x|)$（`26-24`）](#52-準備二int_-tt-fraceitxitdt--2mathrmsgnx-stx26-24)
  - [5.3 定理與證明（`26-25`–`26-28`）](#53-定理與證明26-2526-28)
  - [5.4 從證明多讀出來的兩件事：沒有點質量、有密度（`26-28`–`26-33`）](#54-從證明多讀出來的兩件事沒有點質量有密度26-2826-33)
  - [5.5 cdf 性質總整理（`26-34`–`26-35`）](#55-cdf-性質總整理26-3426-35)
- [6. 七個常見分布的特徵函數（`26-36`–`26-44`）](#6-七個常見分布的特徵函數26-3626-44)
- [7. 連續性定理（Theorem 26.3）](#7-連續性定理theorem-263)
  - [7.1 定理與「⇒」方向（`26-45`）](#71-定理與-方向26-45)
  - [7.2 「⇐」方向：先證 tight，再用 Helly 與唯一性（`26-46`–`26-51`）](#72--方向先證-tight再用-helly-與唯一性26-4626-51)
  - [7.3 證明真正需要什麼：兩個推論（`26-52`–`26-53`）](#73-證明真正需要什麼兩個推論26-5226-53)
  - [7.4 反例：$(-n, n)$ 上的均勻分布（Example 26.2，`26-54`）](#74-反例-n-n-上的均勻分布example-26226-54)
- [8. 預告：uniformly distributed modulo 1 與傅立葉級數（`26-55`–`26-57`）](#8-預告uniformly-distributed-modulo-1-與傅立葉級數26-5526-57)
- [9. 一頁速查表](#9-一頁速查表)
- [10. 與後續集數的連結](#10-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 講義 |
|---|---|---|
| 特徵函數 = 傅立葉轉換；$\varphi(0) = 1$、在單位圓內；Dirac delta 的角色；一致連續證明 | [▶ 00:00](https://youtu.be/sI4o8zs-Esc?t=0) | `26-4` |
| 帶餘項的 Taylor 公式、降一階、三顆星不等式、Lemma | [▶ 08:41](https://youtu.be/sI4o8zs-Esc?t=521) | `26-5`–`26-9` |
| 什麼時候有 Taylor 級數；有 $k$ 階動差 ⇒ $k$ 次可微 | [▶ 23:34](https://youtu.be/sI4o8zs-Esc?t=1414) | `26-10`–`26-15` |
| Riemann-Lebesgue 定理（Theorem 26.1） | [▶ 35:15](https://youtu.be/sI4o8zs-Esc?t=2115) | `26-16`–`26-17` |
| 獨立和、$-X$ 的特徵函數 | [▶ 43:49](https://youtu.be/sI4o8zs-Esc?t=2629) | `26-18` |
| 唯一性定理：$S(T)$、Fubini、證明、從證明讀出的性質 | [▶ 45:23](https://youtu.be/sI4o8zs-Esc?t=2723) | `26-19`–`26-35` |
| 七個常見分布：常態、均勻、指數、雙邊指數、Cauchy、三角、無名 | [▶ 1:21:53](https://youtu.be/sI4o8zs-Esc?t=4913) | `26-36`–`26-44` |
| 連續性定理（Theorem 26.3）、推論、Example 26.2 | [▶ 1:35:15](https://youtu.be/sI4o8zs-Esc?t=5715) | `26-45`–`26-54` |
| 預告 uniformly distributed modulo 1；傅立葉級數版本的反轉公式 | [▶ 1:59:12](https://youtu.be/sI4o8zs-Esc?t=7152) | `26-55`–`26-57` |

---

## 1. 特徵函數一致連續（`26-4`）

[▶ 00:00](https://youtu.be/sI4o8zs-Esc?t=0)

【口頭】這一節是「特徵函數」，從測度論的角度看，它就是通訊裡的**傅立葉轉換（Fourier transform）**。很多特徵函數的性質和傅立葉轉換的性質完全一樣；之後的 Berry-Esseen 定理，老師也會直接用通訊（傅立葉）的角度來證。

回顧特徵函數的定義（第 08 集 `26-1`）：

$$
\varphi_X\left(t\right) = E\left[e^{itX}\right] = \int_{-\infty}^{\infty} e^{itx}\, dF_X\left(x\right).
$$

這裡 $\int \cdot\, dF_X(x)$ 是 Stieltjes 寫法，連續型、離散型都能一起寫。

【口頭】三個傅立葉直覺：

1. **$\varphi(0) = 1$**：機率的「訊號」總面積是 $1$，傅立葉轉換在 $0$ 的值就是總面積。若總面積是 $6$，那在 $0$ 的值就是 $6$。
2. **$|\varphi(t)| \le 1$**：特徵函數的值是複數，一定落在複數平面的單位圓裡面（也是因為總面積是 $1$）。
3. **一致連續（uniformly continuous）**：傅立葉轉換之後非常平滑。工程上有時看到不平滑的頻譜，是因為引進了 **Dirac delta 函數**——寬度 $0$、看不到，但量重量或能量時又真的存在的東西。數學上嚴格來說不承認 delta 函數；不考慮它的話，傅立葉轉換都是一致連續。

**一致連續的意思**：兩點 $t$ 和 $t + h$ 的函數值差，可以用一個**只跟 $h$ 有關、跟 $t$ 在哪裡無關**的上界壓住，而且 $h \to 0$ 時上界 $\to 0$。例如 $1$ 到 $1.1$、$2.2$ 到 $2.3$，間距都是 $0.1$，用同一個上界。

#### 證明（`26-4`）[▶ 05:38](https://youtu.be/sI4o8zs-Esc?t=338)

$$
\begin{aligned}
\left|\varphi\left(t + h\right) - \varphi\left(t\right)\right|
&= \left|\int_{-\infty}^{\infty} e^{i(t+h)x}\, dF_X(x) - \int_{-\infty}^{\infty} e^{itx}\, dF_X(x)\right|
 = \left|\int_{-\infty}^{\infty} \left(e^{ihx} - 1\right) e^{itx}\, dF_X(x)\right| \\
&\le \int_{-\infty}^{\infty} \left|e^{ihx} - 1\right| \cdot \left|e^{itx}\right|\, dF_X(x)
 = \int_{-\infty}^{\infty} \left|e^{ihx} - 1\right|\, dF_X(x) \\
&= \int_{-\infty}^{\infty} \sqrt{\left(\cos(hx) - 1\right)^2 + \sin^2(hx)}\, dF_X(x)
 = \int_{-\infty}^{\infty} \sqrt{2 - 2\cos(hx)}\, dF_X(x) \\
&= \int_{-\infty}^{\infty} 2\left|\sin\left(\frac{hx}{2}\right)\right|\, dF_X(x)
 = 2E\left[\left|\sin\left(\frac{hX}{2}\right)\right|\right].
\end{aligned}
$$

- 第二行：把絕對值放進積分裡。因為 $|e^{itx}| = 1$，**$t$ 就消失了**，所以上界跟 $t$ 無關。
- 還要說明 $h \to 0$ 時上界 $\to 0$：$\left|\sin(hX/2)\right| \le 1$，而且每個 $x$ 都有 $\sin(hx/2) \to 0$，由有界收斂定理得 $2E\left[\left|\sin(hX/2)\right|\right] \to 0$。$\blacksquare$

【口頭】考試時寫到「上界跟 $t$ 無關」就表示你懂了；後面化成 $\sin$ 只是把細節交代清楚。

---

## 2. 特徵函數的 Taylor 展開

### 2.1 帶餘項的 Taylor 公式與 $e^{ix}$（`26-5`）

[▶ 08:41](https://youtu.be/sI4o8zs-Esc?t=521)

【口頭】Taylor 展開把函數變成多項式，工程上（設計濾波器、做近似）幾乎都用多項式來實作，所以這是大一微積分裡非常重要的一節。

#### Theorem（Taylor's formula with remainder）

若 $f(\cdot)$ 在某個包含 $a$ 的**開區間**內有**連續的 $n+1$ 階導數**，則

$$
f\left(x\right) = \sum_{k=0}^{n} \frac{f^{(k)}(a)}{k!}\left(x - a\right)^k + \frac{1}{n!}\int_a^x \left(x - t\right)^n f^{(n+1)}\left(t\right)\, dt.
$$

【口頭】定理的每個字都重要：導數要**連續**；要**開區間**，因為可微要左右兩邊的極限都相等，所以要有 $(a - \varepsilon, a + \varepsilon)$。最後一項叫**餘項（remainder）**；如果餘項 $\to 0$，就有完整的 Taylor 展開。

**套到 $e^{ix}$**（在 $x = 0$ 展開）：$(e^{ix})^{(k)} = i^k e^{ix}$，在 $0$ 的值是 $i^k$，所以

$$
e^{ix} = \sum_{k=0}^{n} \frac{i^k}{k!} x^k + \frac{1}{n!}\int_0^x \left(x - t\right)^n i^{n+1} e^{it}\, dt
= \sum_{k=0}^{n} \frac{(ix)^k}{k!} + \frac{i^{n+1}}{n!}\int_0^x \left(x - t\right)^n e^{it}\, dt.
$$

【口頭】「指數 × 多項式」的積分通常有封閉形式，這是這類餘項好用的原因。

### 2.2 降一階的餘項與「三顆星不等式」（`26-6`–`26-9`）

[▶ 14:16](https://youtu.be/sI4o8zs-Esc?t=856)

【口頭】**為什麼要降階？** 之後要用特徵函數拿動差。有些分布只有 $2$ 階動差，$3$ 階動差是無限大。如果餘項只能用 $n+1$ 階寫，而 $n+1$ 階動差爆掉，這個餘項就沒用。所以要準備一個**只用到 $n$ 階**的餘項版本：手上有幾階就用幾階。

**分部積分（integration by parts）**：取 $u = e^{it}$、$dv = (x - t)^{n-1}dt$，則 $v = -\frac{(x-t)^n}{n}$、$du = ie^{it}dt$：

$$
\int_0^x \left(x - t\right)^{n-1} e^{it}\, dt
= \left[-\frac{(x - t)^n}{n} e^{it}\right]_0^x + \frac{i}{n}\int_0^x \left(x - t\right)^n e^{it}\, dt
= \frac{x^n}{n} + \frac{i}{n}\int_0^x \left(x - t\right)^n e^{it}\, dt.
$$

再利用多項式的積分很好寫：$\frac{x^n}{n} = \int_0^x (x - t)^{n-1}\, dt$，移項得

$$
\int_0^x \left(x - t\right)^{n-1}\left(e^{it} - 1\right) dt = \frac{i}{n}\int_0^x \left(x - t\right)^n e^{it}\, dt.
$$

所以餘項有兩種等價寫法（`26-6`）：

$$
e^{ix} - \sum_{k=0}^{n} \frac{(ix)^k}{k!}
= \frac{i^{n+1}}{n!}\int_0^x \left(x - t\right)^n e^{it}\, dt
= \frac{i^{n}}{(n-1)!}\int_0^x \left(x - t\right)^{n-1}\left(e^{it} - 1\right) dt.
$$

【口頭】[▶ 18:25](https://youtu.be/sI4o8zs-Esc?t=1105) 還可以再降一階（變成 $(x-t)^{n-2}$ 搭配 $e^{it} - 1 - it$），老師會放在習題讓大家自己推一次。這裡降一階就夠用。

**取絕對值**（`26-7`，$x \ge 0$）：把絕對值放進積分，$|e^{it}| = 1$、$|e^{it} - 1| \le |e^{it}| + 1 = 2$：

$$
\left|e^{ix} - \sum_{k=0}^{n} \frac{(ix)^k}{k!}\right|
\le
\begin{cases}
\dfrac{1}{n!}\displaystyle\int_0^x (x - t)^n\, dt = \dfrac{x^{n+1}}{(n+1)!}, \\[3mm]
\dfrac{2}{(n-1)!}\displaystyle\int_0^x (x - t)^{n-1}\, dt = \dfrac{2x^n}{n!}.
\end{cases}
$$

$x < 0$ 時（`26-8`）積分改成從 $x$ 到 $0$，同樣算出 $\frac{(-x)^{n+1}}{(n+1)!}$ 與 $\frac{2(-x)^n}{n!}$。合起來就是老師要大家「畫三顆星」的不等式（`26-9`）：

$$
\boxed{\ \left|e^{ix} - \sum_{k=0}^{n} \frac{(ix)^k}{k!}\right| \le \min\left\{\frac{|x|^{n+1}}{(n+1)!},\ \frac{2|x|^n}{n!}\right\}\ } \qquad (\star\star\star)
$$

【口頭】$|x|$ 很小時，誤差就非常非常小。

#### Lemma（`26-9`）[▶ 21:31](https://youtu.be/sI4o8zs-Esc?t=1291)

若 $X$ 有 $n$ 階動差，則

$$
\left|\varphi\left(t\right) - \sum_{k=0}^{n} \frac{(it)^k}{k!} E\left[X^k\right]\right|
\le E\left[\min\left\{\frac{|tX|^{n+1}}{(n+1)!},\ \frac{2|tX|^n}{n!}\right\}\right]
\le \min\left\{\frac{|t|^{n+1}E\left[|X|^{n+1}\right]}{(n+1)!},\ \frac{2|t|^n E\left[|X|^n\right]}{n!}\right\},
$$

最後一個不等號要 $n+1$ 階動差也存在才有意義。

**證明**：$\varphi(t) - \sum \frac{(it)^k}{k!}E[X^k] = \int \left(e^{itx} - \sum \frac{(itx)^k}{k!}\right) dF_X(x)$，絕對值放進去，再對 $itx$ 用 $(\star\star\star)$。$\blacksquare$

【口頭】右邊是「先取 min 再取期望值」，一定 $\le$ $n$ 階那一項的期望值，所以**只要 $n$ 階動差有限，這個誤差上界就一定有限**；$n+1$ 階動差爆掉也沒關係。

### 2.3 什麼時候有完整的 Taylor 級數（`26-10`–`26-11`）

[▶ 23:34](https://youtu.be/sI4o8zs-Esc?t=1414)

這些是老師整理的結論（沒有課本編號）：

- **Corollary（`26-10`）**：若對某個 $t$，$\displaystyle\lim_{n \to \infty} \frac{|t|^n E\left[|X|^n\right]}{n!} = 0$，則 $\varphi(t) = \displaystyle\sum_{k=0}^{\infty} \frac{(it)^k}{k!}E\left[X^k\right]$。（由 Lemma 的第二個上界 $\to 0$ 立刻得到。）
- **Theorem（`26-10`）**：若 $E\left[e^{|t||X|}\right] = \displaystyle\sum_{k=0}^{\infty} \frac{|t|^k}{k!}E\left[|X|^k\right] < \infty$，則同樣有 $\varphi(t) = \displaystyle\sum_{k=0}^{\infty} \frac{(it)^k}{k!}E\left[X^k\right]$。（級數收斂，所以一般項 $\frac{|t|^k E|X|^k}{k!} \to 0$，回到上一條。）
- **Corollary（`26-11`）**[▶ 24:35](https://youtu.be/sI4o8zs-Esc?t=1475)：若對某個 $t_0 \ne 0$ 有 Taylor 級數，則
  1. 對每個 $-|t_0| \le t \le |t_0|$ 也有 Taylor 級數（例如 $t = 2.3$ 有，$2.2$、$2.1$ 也一定有；更大的就不知道）；
  2. $\varphi^{(k)}(0) = i^k E\left[X^k\right]$，$k = 0, 1, 2, \dots$。

【口頭】Cauchy 分布、Student $t$ 分布的動差是無限大，所以沒有 Taylor 展開，但特徵函數照樣存在。

【口頭】性質 2 和動差生成函數（MGF）一樣是「微分拿動差」。但用特徵函數拿動差的**條件弱很多**：MGF 可能在原點有無界的跳躍（不連續），特徵函數卻永遠一致連續，根本不用檢查。

### 2.4 有 $k$ 階動差 ⇒ $\varphi^{(k)}(0) = i^k E[X^k]$（`26-12`–`26-15`）

[▶ 26:05](https://youtu.be/sI4o8zs-Esc?t=1565)

#### Lemma（`26-12`）

若 $E\left[|X|^k\right] < \infty$，則 $\varphi^{(k)}(0) = i^k E\left[X^k\right]$。

【口頭】通訊的解讀：$k = 2$ 代表「能量」。能量有限，就跟頻譜在原點的二次微分有關。

**證明（數學歸納法）**：

**$k = 1$**（`26-12`）[▶ 28:08](https://youtu.be/sI4o8zs-Esc?t=1688)：

$$
\begin{aligned}
\left|\frac{\varphi(t + h) - \varphi(t)}{h} - E\left[iXe^{itX}\right]\right|
&= \left|E\left[e^{itX}\,\frac{e^{ihX} - 1 - ihX}{h}\right]\right|
\le E\left[\left|e^{itX}\right| \cdot \left|\frac{e^{ihX} - 1 - ihX}{h}\right|\right] \\
&\le E\left[\frac{\min\left\{\frac{1}{2}|hX|^2,\ 2|hX|\right\}}{h}\right]
= E\left[\min\left\{\frac{1}{2}h|X|^2,\ 2|X|\right\}\right].
\end{aligned}
$$

第二行是 $(\star\star\star)$ 取 $n = 1$。現在用有界收斂定理（bounded convergence theorem，`26-13`：若 $|f_n| \le g$ a.e.、$g$ 可積、$f_n \to f$ a.e.，則 $\int f_n\, d\mu \to \int f\, d\mu$）：

1. $\min\left\{\frac{1}{2}h|X|^2, 2|X|\right\} \le 2|X|$；
2. $|X|$ 可積（這正是 $k = 1$ 的假設）；
3. 每個 $x$ 都有 $\lim_{h \downarrow 0}\min\left\{\frac{1}{2}h|x|^2, 2|x|\right\} = 0$。

所以 $\lim_{h \downarrow 0} E\left[\min\{\cdots\}\right] = E\left[\lim_{h \downarrow 0}\min\{\cdots\}\right] = 0$，得到 $\varphi'(t) = E\left[iXe^{itX}\right]$、$\varphi'(0) = E[iX]$。

【口頭】min 裡兩項各有分工：**第一項**（二階）帶著一個 $h$，負責讓極限 $\to 0$；**第二項**（一階）負責「有界」，讓期望值不會爆掉——即使二階動差是無限大也沒關係。這就是前面要「降階」的用途。

**$k = 2$**（`26-14`）[▶ 32:09](https://youtu.be/sI4o8zs-Esc?t=1929)：假設 $E[X^2] < \infty$。先說明一階已經成立：由 Lyapunov 不等式 $\left(E|X|^\alpha\right)^{1/\alpha} \le \left(E|X|^\beta\right)^{1/\beta}$（$\alpha < \beta$），二階有限 ⇒ 一階有限。（⚠️ 逐字稿缺字：「the upon of inequality」，依前面集數應為 Lyapunov's inequality。）於是

$$
\left|\frac{\varphi'(t + h) - \varphi'(t)}{h} - E\left[(iX)^2 e^{itX}\right]\right|
= \left|E\left[(iX)e^{itX}\,\frac{e^{ihX} - 1 - ihX}{h}\right]\right|
\le E\left[\min\left\{\frac{1}{2}h|X|^3,\ 2|X|^2\right\}\right],
$$

同樣用有界收斂定理得 $\varphi''(t) = E\left[(iX)^2 e^{itX}\right]$、$\varphi''(0) = E\left[(iX)^2\right]$。

**一般 $k$**：假設 $k = n$ 成立，同樣步驟證 $k = n + 1$。$\blacksquare$

#### 這個 Lemma 告訴我們什麼（`26-15`）[▶ 33:42](https://youtu.be/sI4o8zs-Esc?t=2022)

- 它**不是**說 $\varphi$ 一定可微。$\varphi$ 一定一致連續，但不一定可微。
- 它說的是：**$X$ 的動差越多，$\varphi$ 的導數就越多**。
- 對傅立葉轉換對（Fourier transform pair）也成立（只要函數可積）。
- **分布的尾巴衰減速度（rate of decaying）決定 $\varphi$ 的平滑度（可微次數）**。

【口頭】[▶ 34:43](https://youtu.be/sI4o8zs-Esc?t=2083) 用訊號來說：訊號 $f(t)$ 要有 $4$ 階動差，尾巴大概要衰減得比 $1/t^5$ 還快；訊號衰減得越快，頻譜就越平滑。
（以下**不是逐字稿內容**，是依動差定義推論的：精確地說，$\int |x|^4 f(x)\,dx < \infty$ 需要尾巴比 $1/|x|^5$ 再快一點，例如 $1/|x|^{5+\delta}$，$\delta > 0$；剛好 $1/|x|^5$ 時積分是 $\int \frac{dx}{|x|}$，會發散。）

---

## 3. Riemann-Lebesgue 定理（Theorem 26.1，`26-16`–`26-17`）

[▶ 35:15](https://youtu.be/sI4o8zs-Esc?t=2115)

#### Theorem 26.1（Riemann-Lebesgue theorem）

若 $X$ 有密度，則 $\varphi_X(t) \to 0$（$|t| \to \infty$）。

【口頭】名字不代表兩人合作，而是用到兩人的結果。通訊直覺：一般正常訊號面積有限，頻率到無限大時頻譜一定消失。反例是沒有密度的情形，例如 $\Pr[X = 1] = \Pr[X = -1] = \frac{1}{2}$——它只有機率質量函數（PMF），沒有密度，特徵函數 $\cos t$ 不會 $\to 0$。

#### Theorem 17.1（用 Riemann 可積函數逼近 Lebesgue 可積函數，`26-16`）

設 $\int |f(x)|\,dx < \infty$（$f$ 是 Lebesgue 可積），$\varepsilon > 0$ 固定。

1. 存在階梯函數 $g(x) = \sum_{j=1}^{k} x_j I_{(a_j, b_j]}(x)$（每個 $a_j, b_j$ 是有限實數；它是 Riemann 可積）使 $\int |f(x) - g(x)|\,dx < \varepsilon$。
2. 存在有界支撐的連續可積函數 $h$（也是 Riemann 可積）使 $\int |f(x) - h(x)|\,dx < \varepsilon$。

【口頭】[▶ 37:15](https://youtu.be/sI4o8zs-Esc?t=2235) 複習：Lebesgue 積分用「partition（值域切割）+ 每塊的測度」逼近；Riemann 積分用「切長方形（step function）」。兩者可以互相逼近到任意小，**但不能是 $0$**——「誤差任意小」和「完全沒有誤差」是兩件完全不同的事，這在通訊上也一再強調。

**證明（`26-17`）**：設 $f$ 是 $X$ 的密度（$\int f = 1 < \infty$），取 Theorem 17.1 的階梯函數 $g$。

$$
\left|\int f(x)e^{itx}\,dx - \int g(x)e^{itx}\,dx\right|
= \left|\int \left(f(x) - g(x)\right)e^{itx}\,dx\right|
\le \int \left|f(x) - g(x)\right|dx < \varepsilon.
$$

【口頭】也就是：時域差 $\varepsilon$，頻域也差不到 $\varepsilon$。而階梯函數的轉換可以直接算：

$$
\int g(x)e^{itx}\,dx = \sum_{j=1}^{k} x_j \int_{a_j}^{b_j} e^{itx}\,dx = \sum_{j=1}^{k} x_j\,\frac{e^{itb_j} - e^{ita_j}}{it} \xrightarrow{|t| \to \infty} 0
$$

（分子有界、分母 $\to \infty$，$k$ 項有限個加起來還是 $\to 0$）。所以 $\limsup_{|t|\to\infty}|\varphi_X(t)| \le \varepsilon$，而 $\varepsilon$ 任意。$\blacksquare$

---

## 4. 獨立和與 $-X$（`26-18`）

[▶ 43:49](https://youtu.be/sI4o8zs-Esc?t=2629)

- **獨立隨機變數和的特徵函數 = 各自特徵函數的乘積**：$X \perp Y \implies \varphi_{X+Y}(t) = \varphi_X(t)\varphi_Y(t)$。
  【口頭】通訊就是 $Y = X + Z$（訊號 + 雜訊），多使用者的訊號在空間中也是加在一起，所以輸出端的特徵函數就是相乘。
- **$-X$ 的特徵函數是 $X$ 的共軛複數**：$\varphi_{-X}(t) = \overline{\varphi_X(t)}$。
  【口頭】共軛 = 實部不變、虛部變號：**振幅（amplitude）不變**（能量不變），**相位（phase）變號**。

---

## 5. 唯一性定理（Theorem 26.2）

[▶ 45:23](https://youtu.be/sI4o8zs-Esc?t=2723)（`26-19`）

【口頭】特徵函數真正的用途不是拿動差，而是**唯一決定分布**——這就是 "characteristic"（刻畫一個人全部個性）這個字的由來。傅立葉轉換也一樣唯一決定訊號（前提是數學上合理的訊號；有 delta 函數就會有例外）。

注意要決定的是 **cdf 不是 pdf**：有些隨機變數（例如 $\pm 1$ 各 $\frac{1}{2}$）沒有 pdf，但 cdf 一定存在，而 cdf 就完全決定隨機變數的統計性質。

### 5.1 準備一：$S(T) = \int_0^T \frac{\sin x}{x}dx \to \frac{\pi}{2}$ 與 Fubini 定理（`26-20`–`26-23`）

[▶ 48:29](https://youtu.be/sI4o8zs-Esc?t=2909)

【口頭】sinc 函數 $\frac{\sin x}{x}$ 是通訊上方波的傅立葉轉換。只要對頻譜做「截斷」（truncation，例如只積 $-T$ 到 $T$），sinc 函數一定會跑出來。

#### Example 18.4（`26-20`）

$$
S\left(T\right) = \int_0^T \frac{\sin x}{x}\,dx \xrightarrow{T \to \infty} \frac{\pi}{2}.
$$

**證明**：$\frac{\sin x}{x}$ 不好直接積。技巧是把 $\frac{1}{x}$ 寫成指數的積分：$\frac{1}{x} = \int_0^\infty e^{-ux}\,du$（$x > 0$）。

$$
\begin{aligned}
\int_0^T \frac{\sin x}{x}\,dx
&= \int_0^T \left(\int_0^\infty e^{-ux}\,du\right)\sin x\,dx
 = \int_0^\infty \left(\int_0^T e^{-ux}\sin x\,dx\right)du \qquad \text{（Fubini）} \\
&= \int_0^\infty \frac{1 - e^{-uT}\left(u\sin T + \cos T\right)}{1 + u^2}\,du \\
&= \int_0^\infty \frac{du}{1 + u^2} - \int_0^\infty \frac{e^{-uT}}{\sqrt{1 + u^2}}\cdot\frac{u\sin T + \cos T}{\sqrt{1 + u^2}}\,du \\
&= \left.\tan^{-1}(u)\right|_0^\infty - \int_0^\infty \frac{e^{-uT}}{\sqrt{1 + u^2}}\cos\left(T - \phi_u\right)du
 = \frac{\pi}{2} - \int_0^\infty \frac{e^{-uT}}{\sqrt{1 + u^2}}\cos\left(T - \phi_u\right)du,
\end{aligned}
$$

其中 $\cos\phi_u = \frac{1}{\sqrt{1 + u^2}}$、$\sin\phi_u = \frac{u}{\sqrt{1 + u^2}}$，所以 $\frac{u\sin T + \cos T}{\sqrt{1+u^2}} = \cos(T - \phi_u)$。（第二行的積分「指數 × 正弦」有封閉形式。）

最後一項 $\to 0$（`26-21`）：$|\cos(T - \phi_u)| \le 1$、$\frac{1}{\sqrt{1 + u^2}} \le 1$（$u \ge 0$），所以

$$
\left|\int_0^\infty \frac{e^{-uT}}{\sqrt{1 + u^2}}\cos\left(T - \phi_u\right)du\right| \le \int_0^\infty e^{-uT}\,du = \frac{1}{T} \xrightarrow{T \to \infty} 0. \qquad \blacksquare
$$

#### Fubini 定理（`26-21`）[▶ 49:30](https://youtu.be/sI4o8zs-Esc?t=2970)

設 $\mathcal{X} = \bigcup_{i=1}^\infty U_i$、$\mathcal{Y} = \bigcup_{i=1}^\infty V_i$，且 $\mu(U_i) < \infty$、$\nu(V_i) < \infty$。若

$$
\int_{\mathcal{X}}\left(\int_{\mathcal{Y}} |f(x, y)|\,\nu(dy)\right)\mu(dx) < \infty
\quad \text{或} \quad
\int_{\mathcal{Y}}\left(\int_{\mathcal{X}} |f(x, y)|\,\mu(dx)\right)\nu(dy) < \infty,
$$

則兩個積分順序可以交換，結果相等。

【口頭】重點：**只要有一個順序（取絕對值後）是有限的，就可以交換**。「可數切割、每塊測度有限」這個條件在工程上幾乎都成立（例如 Lebesgue 測度切成 $(-3,-2], (-2,-1], \dots$，每塊長度 $1$；對 $dF_X$ 積分時每塊的「底面積」變成 $F(b_j) - F(a_j)$）。工程課本裡積分順序隨便換、也不檢查條件，是因為工程上很少遇到積分爆掉；但積分爆掉時就不能亂換——例外總是藏在細節裡。

**驗證 Fubini 的條件**（`26-22`）[▶ 54:03](https://youtu.be/sI4o8zs-Esc?t=3243)：先對 $u$ 積分，$\int_0^\infty |\sin x| e^{-ux}\,du = \frac{|\sin x|}{x}$，所以（$T > \pi$ 時）

$$
\int_0^T \frac{|\sin x|}{x}\,dx = \int_0^\pi \frac{\sin x}{x}\,dx + \int_\pi^T \frac{|\sin x|}{x}\,dx \le S\left(\pi\right) + \frac{T - \pi}{\pi} < \infty.
$$

（後一段用 $|\sin x| \le 1$、$\frac{1}{x} \le \frac{1}{\pi}$。）另外講義 `26-23` 畫出 $S(T)$ 的圖：**$0 \le S(T) \le S(\pi)$**，最大值在 $T = \pi$。

### 5.2 準備二：$\int_{-T}^{T} \frac{e^{itx}}{it}dt = 2\,\mathrm{sgn}(x) S(T|x|)$（`26-24`）

[▶ 55:07](https://youtu.be/sI4o8zs-Esc?t=3307)

#### Observation

$$
\int_{-T}^{T} \frac{e^{itx}}{it}\,dt = 2\,\mathrm{sgn}(x)\,S\left(T|x|\right), \qquad
\mathrm{sgn}(x) =
\begin{cases}
1, & x > 0, \\
0, & x = 0, \\
-1, & x < 0.
\end{cases}
$$

**證明**：把 $[-T, 0]$ 那段換變數 $t \to -t$ 併到 $[0, T]$：

$$
\int_{-T}^{T} \frac{e^{itx}}{it}\,dt
= \int_0^T \frac{e^{itx} - e^{-itx}}{it}\,dt
= 2\int_0^T \frac{\sin(tx)}{t}\,dt
= 2\,\mathrm{sgn}(x)\int_0^T \frac{\sin(t|x|)}{t}\,dt
= 2\,\mathrm{sgn}(x)\int_0^{T|x|} \frac{\sin s}{s}\,ds.
$$

最後一步代 $s = t|x|$。$\blacksquare$

【口頭】[▶ 56:10](https://youtu.be/sI4o8zs-Esc?t=3370) 對稱地從 $-T$ 積到 $T$，$\cos$ 的部分抵消，只剩 $\sin$，再除以 $x$ 就是 sinc。**$x = 0$ 時嚴格來說 $\int_{-T}^T \frac{1}{it}\,dt$ 是不定值（indeterminate）**，工程上不會寫這麼細，但數學上要知道。

### 5.3 定理與證明（`26-25`–`26-28`）

[▶ 57:13](https://youtu.be/sI4o8zs-Esc?t=3433)

#### Theorem 26.2（Uniqueness theorem）

對任意 $a < b$ 且 $\Pr[X = a] = \Pr[X = b] = 0$：

$$
\Pr\left[a < X \le b\right] = \lim_{T \to \infty} \frac{1}{2\pi}\int_{-T}^{T} \frac{e^{-ita} - e^{-itb}}{it}\,\varphi_X\left(t\right)dt.
$$

（$a \to -\infty$ 就是 cdf $\Pr[X \le b]$。）

【口頭】[▶ 1:00:47](https://youtu.be/sI4o8zs-Esc?t=3647) 證明只有兩個要素：(1) 對頻譜做 $-T$ 到 $T$ 的截斷 → sinc 跑出來 → 積分是 $S$；(2) 極限和積分要互換 → 有界（控制）收斂定理。

**證明**：令 $I_T$ 是極限裡面的量。特徵函數沒有什麼性質可用，只能把定義寫出來：

$$
\begin{aligned}
I_T
&= \frac{1}{2\pi}\int_{-T}^{T} \frac{e^{-ita} - e^{-itb}}{it}\left(\int_{-\infty}^{\infty} e^{itx}\,dF_X(x)\right)dt
 = \frac{1}{2\pi}\int_{-\infty}^{\infty}\left(\int_{-T}^{T} \frac{e^{it(x-a)} - e^{it(x-b)}}{it}\,dt\right)dF_X(x) \qquad \text{（Fubini）} \\
&= \frac{1}{\pi}\int_{-\infty}^{\infty}\left[\mathrm{sgn}(x - a)\,S\left(T|x - a|\right) - \mathrm{sgn}(x - b)\,S\left(T|x - b|\right)\right]dF_X(x). \qquad \text{（`26-24`）}
\end{aligned}
$$

（以下**不是逐字稿內容**，是依 `26-4`、`26-28` 的不等式推論的 Fubini 條件：$\left|\frac{e^{-ita} - e^{-itb}}{it}\right| = \left|\frac{e^{it(b-a)} - 1}{t}\right| \le b - a$，而 $|e^{itx}| = 1$，所以在 $[-T, T] \times \mathbb{R}$ 上絕對值的積分 $\le 2T(b - a) < \infty$。）

【口頭】寫成 $e^{-ita} - e^{-itb}$ 的形式，就是為了跟傅立葉轉換的核 $e^{itx}$ 合併。

**極限和積分互換**（`26-25`–`26-26`）[▶ 1:03:24](https://youtu.be/sI4o8zs-Esc?t=3804)：被積函數的絕對值 $\le 2S(\pi)$（因為 $0 \le S \le S(\pi)$），常數對機率測度 $dF_X$ 一定可積。所以由有界收斂定理

$$
\lim_{T \to \infty} I_T = \frac{1}{\pi}\int_{-\infty}^{\infty}\psi_{a,b}(x)\,dF_X(x),
\qquad
\psi_{a,b}(x) = \lim_{T \to \infty}\left[\mathrm{sgn}(x - a)S\left(T|x - a|\right) - \mathrm{sgn}(x - b)S\left(T|x - b|\right)\right].
$$

【口頭】機率分布本身總量有限，所以只要被積函數被一個常數壓住，控制收斂定理就自動成立。

**算 $\psi_{a,b}$**（`26-27`）[▶ 1:03:55](https://youtu.be/sI4o8zs-Esc?t=3835)：用 $S(T|\cdot|) \to \frac{\pi}{2}$（只要 $|\cdot| > 0$）：

| $x$ 的位置 | 括號內 | 極限 $\psi_{a,b}(x)$ |
|---|---|---|
| $x < a$ | $S(T\lvert x-b\rvert) - S(T\lvert x-a\rvert)$ | $\frac{\pi}{2} - \frac{\pi}{2} = 0$ |
| $x = a$ | $S(T\lvert x-b\rvert)$ | $\frac{\pi}{2}$（講義註：indeterminable!） |
| $a < x < b$ | $S(T\lvert x-a\rvert) + S(T\lvert x-b\rvert)$ | $\frac{\pi}{2} + \frac{\pi}{2} = \pi$ |
| $x = b$ | $S(T\lvert x-a\rvert)$ | $\frac{\pi}{2}$（講義註：indeterminable!） |
| $x > b$ | $S(T\lvert x-a\rvert) - S(T\lvert x-b\rvert)$ | $0$ |

所以

$$
\lim_{T \to \infty} I_T = \frac{1}{\pi}\int \psi_{a,b}\,dF_X
= \frac{1}{2}\Pr\left[X = a\right] + \Pr\left[a < X < b\right] + \frac{1}{2}\Pr\left[X = b\right].
$$

最後用 $\Pr[X = a] = \Pr[X = b] = 0$ 即得定理。$\blacksquare$

【口頭】[▶ 1:04:56](https://youtu.be/sI4o8zs-Esc?t=3896) 在 $x = a$、$x = b$ 這兩點，嚴格來說 $\int \frac{1}{it}dt$ 是不定值，到底是多少老師說他也不是很確定；但定理只用在 $a, b$ 沒有點質量的情形（就像依分布收斂只看連續點），所以這兩點的值無所謂。

（以下**不是逐字稿內容**，是依定理敘述推論的：為什麼這叫「唯一」決定分布？若 $\varphi_X = \varphi_Y$，則對所有「$X$ 和 $Y$ 都沒有點質量」的 $a < b$，$\Pr[a < X \le b] = \Pr[a < Y \le b]$。點質量最多可數個，所以這樣的 $a, b$ 是稠密的；讓 $a \to -\infty$ 得 $F_X(b) = F_Y(b)$ 在一個稠密集合上成立，再由 cdf 右連續推到每一個 $b$。）

【口頭】[▶ 1:06:29](https://youtu.be/sI4o8zs-Esc?t=3989) 對訊號來說：給我傅立葉轉換，我就能告訴你訊號在任何區間的積分。

### 5.4 從證明多讀出來的兩件事：沒有點質量、有密度（`26-28`–`26-33`）

[▶ 1:07:00](https://youtu.be/sI4o8zs-Esc?t=4020)

【口頭】為什麼工程的人也要學證明？因為**從證明能讀出比定理敘述更多的東西**。

#### Theorem（`26-28`）：若 $\int_{-\infty}^{\infty}|\varphi_X(t)|\,dt < \infty$，則沒有點質量（$\Pr[X = a] = 0$，$\forall a$）。

**證明（`26-29`）**[▶ 1:08:32](https://youtu.be/sI4o8zs-Esc?t=4112)：由 `26-27` 的結果（這一步不需要 $a, b$ 沒有點質量），

$$
\begin{aligned}
\frac{1}{2}\Pr[X = a] + \Pr[a < X < b] + \frac{1}{2}\Pr[X = b]
&= \lim_{T \to \infty}\frac{1}{2\pi}\int_{-T}^{T}\frac{e^{-ita} - e^{-itb}}{it}\,\varphi_X(t)\,dt \\
&\le \limsup_{T \to \infty}\frac{1}{2\pi}\int_{-T}^{T}\left|\frac{e^{-ita} - e^{-itb}}{it}\right|\left|\varphi_X(t)\right|dt
\le \frac{1}{2\pi}\int_{-\infty}^{\infty}\left|\frac{e^{it(b-a)} - 1}{t(b - a)}\right|\left|b - a\right|\left|\varphi_X(t)\right|dt \\
&\le \frac{|b - a|}{2\pi}\int_{-\infty}^{\infty}\left|\varphi_X(t)\right|dt.
\end{aligned}
$$

最後一步用 $(\star\star\star)$ 的 $n = 0$ 版本 $|e^{ix} - 1| \le |x|$（`26-29` 列出 $n = 0, 1, 2$ 的版本）。【口頭】左邊是複數積分卻能比大小，表示它算出來一定是實數——這就是為什麼要**對稱地**從 $-T$ 積到 $T$。講義接著寫「取 $a = b$ 立刻得 $\Pr[X = a] \le 0$」。（以下**不是逐字稿內容**，是把這一步寫嚴謹的推論：上式是在 $a < b$ 下導出的，所以改成固定 $a$、令 $b \downarrow a$：左邊 $\ge \frac{1}{2}\Pr[X = a]$，右邊 $\to 0$，所以 $\Pr[X = a] = 0$。）$\blacksquare$

【口頭】[▶ 1:11:03](https://youtu.be/sI4o8zs-Esc?t=4263) 通訊直覺：頻譜的絕對值總面積有限 ⇒ 原始訊號絕對不會瞬間跳躍（沒有 jump）。

#### Theorem（`26-30`）：若 $\int_{-\infty}^{\infty}|\varphi_X(t)|\,dt < \infty$，則 $X$ 有密度 $f$，而且（可以取成）

1. $f_X(x) = \dfrac{1}{2\pi}\displaystyle\int_{-\infty}^{\infty}\varphi_X(t)\,e^{-itx}\,dt$（反傅立葉轉換）；
2. $f_X(x) = F_X'(x)$ 對**每一個** $x$ 成立；
3. $f_X$ 在 $\mathbb{R}$ 上一致連續。

【口頭】[▶ 1:11:35](https://youtu.be/sI4o8zs-Esc?t=4295) 數學上，一個函數的傅立葉轉換要存在，前提是它的**絕對值積分有限**，所以這個條件就是「反傅立葉轉換存在」的前提。（⚠️ 逐字稿此處說成「它的總積分要是無限大」，依上下文是口誤，應為「有限」。）

【口頭】老師接著說，反過來「有密度 ⇒ $\int|\varphi| < \infty$」「幾乎是 even only if」。
（以下**不是逐字稿內容**，是依講義 `26-39`、`26-40` 的例子推論的：反方向不成立。均勻分布、指數分布都有密度，但 $\int|\varphi| = \infty$。所以 $\int|\varphi| < \infty$ 是有密度的**充分**條件，不是必要條件。）

**證明（`26-30`–`26-31`）**[▶ 1:14:08](https://youtu.be/sI4o8zs-Esc?t=4448)：由 `26-28`，$X$ 沒有點質量，所以每個 $x$、$x + h$ 都可以套 Theorem 26.2：

$$
\frac{F_X(x + h) - F_X(x)}{h} = \lim_{T \to \infty}\frac{1}{2\pi}\int_{-\infty}^{\infty} I_{[-T,T]}(t)\,\frac{e^{-itx} - e^{-it(x+h)}}{ith}\,\varphi_X(t)\,dt.
$$

被積函數被 $|\varphi_X(t)|$ 控制：

$$
\left|I_{[-T,T]}(t)\,\frac{e^{-itx} - e^{-it(x+h)}}{ith}\,\varphi_X(t)\right|
\le \left|\frac{e^{ith} - 1}{th}\right|\left|\varphi_X(t)\right| \le \left|\varphi_X(t)\right|,
$$

而 $|\varphi_X|$ 對 Lebesgue 測度可積。由控制收斂定理（dominated convergence theorem）先讓 $T \to \infty$：

$$
\frac{F_X(x + h) - F_X(x)}{h} = \frac{1}{2\pi}\int_{-\infty}^{\infty}\frac{e^{-itx} - e^{-it(x+h)}}{ith}\,\varphi_X(t)\,dt.
$$

再對 $h \to 0$ 用一次控制收斂定理：

$$
\lim_{h \to 0}\frac{F_X(x + h) - F_X(x)}{h}
= \frac{1}{2\pi}\int_{-\infty}^{\infty}\varphi_X(t)\,\frac{-1}{it}\lim_{h \to 0}\frac{e^{-it(x+h)} - e^{-itx}}{h}\,dt
= \frac{1}{2\pi}\int_{-\infty}^{\infty}\varphi_X(t)\,e^{-itx}\,dt.
$$

【口頭】[▶ 1:14:38](https://youtu.be/sI4o8zs-Esc?t=4478) 這就是為什麼公式裡要「除以 $it$」——為了造出這個微分。左右逼近答案一樣，所以 $F_X'(x)$ 存在，而且就是反傅立葉轉換。

**一致連續（`26-32`）**[▶ 1:15:13](https://youtu.be/sI4o8zs-Esc?t=4513)：和 `26-4` 完全一樣的手法。令 $f_U(t) = |\varphi_X(t)| / \int|\varphi_X|$（把 $|\varphi_X|$ 正規化成一個機率密度），則

$$
\left|f_X(x + h) - f_X(x)\right|
\le \frac{1}{2\pi}\int_{-\infty}^{\infty}\left|\varphi_X(t)\right|\left|e^{-iht} - 1\right|dt
= \frac{\int|\varphi_X|}{2\pi}\int_{-\infty}^{\infty}\left|e^{iht} - 1\right|f_U(t)\,dt
= \frac{\int|\varphi_X|}{\pi}\,E\left[\left|\sin\left(\frac{hU}{2}\right)\right|\right],
$$

上界跟 $x$ 無關，且 $h \to 0$ 時 $\to 0$。（講義 `26-32` 這裡寫成 $F_X(x+h) - F_X(x)$、$e^{itx}$，依上下文應是密度 $f_X$ 與 $e^{-itx}$；不影響結論。）

**最後一步（`26-33`）**[▶ 1:15:44](https://youtu.be/sI4o8zs-Esc?t=4544)：引用 Section 17（課本 p. 224）的定理——若 $F$ 有**連續**導數 $F'$，則 $\int_a^b F'(x)\,dx = F(b) - F(a)$。所以 $F_X'$ 對所有 $a, b$ 積回 cdf 的差，它就是一個密度。

【口頭】注意 Cantor 函數那種例子：導數幾乎處處是 $0$，但導數**不連續**，所以導數積回去不會等於自己。

【口頭】[▶ 1:16:46](https://youtu.be/sI4o8zs-Esc?t=4606) **密度不唯一**：任何 $g$ 只要對所有 $a, b$ 滿足 $\int_a^b g = F(b) - F(a)$ 就是密度。把某一點的值故意改掉，兩個函數的傅立葉轉換一樣，兩個都是合法密度；但反傅立葉轉換只會給你一致連續的那一個。這就是講義寫「can be made to」的原因。

### 5.5 cdf 性質總整理（`26-34`–`26-35`）

[▶ 1:19:17](https://youtu.be/sI4o8zs-Esc?t=4757)

- **$F$ 幾乎處處可微**。依據（Royden, *Real Analysis*, 3rd ed., p. 100）：$[a, b]$ 上的遞增實函數 $g$ 幾乎處處可微，$g'$ 可測，而且 $\int_a^b g'(x)\,dx \le g(b) - g(a)$。
  【口頭】最一般的情形是「$\le$」，不一定相等——Cantor 函數就是「$<$」的例子。
- $F$ 不一定每一點都可微；$F$ 不一定有密度。
- 若 $F$ 有密度 $f$，則 $F' = f$ 幾乎處處成立。
- 若 $F$ 有**連續**密度 $f$，則 $F' = f$ 處處成立。（兩條都可以從 $\frac{1}{h}\int_x^{x+h} f = \frac{F(x+h) - F(x)}{h}$ 推出。）
- 若 $F'$ 連續，則 $F'$（可以取成）是密度。

**Remarks**（`26-35`）[▶ 1:20:49](https://youtu.be/sI4o8zs-Esc?t=4849)：

- **特徵函數的尾巴決定密度 $f_X$ 的平滑度**；
- **密度的尾巴決定特徵函數 $\varphi_X$ 的平滑度**。

【口頭】通訊解釋：一個訊號要有尖銳的轉折，一定要有很強的高頻；尾巴衰減慢 = 高頻多 = 另一邊尖銳。

---

## 6. 七個常見分布的特徵函數（`26-36`–`26-44`）

[▶ 1:21:53](https://youtu.be/sI4o8zs-Esc?t=4913)

每個例子都檢查三件事：(a) $\int|\varphi| < \infty$ 嗎（能不能用反傅立葉轉換拿回密度、密度是否一致連續）；(b) 平滑度；(c) 有沒有 Taylor 級數。

| 分布 | 密度 $f_X(x)$ | $\varphi_X(t)$ | $\int\lvert\varphi\rvert\,dt$ | 平滑度 | Taylor 級數 |
|---|---|---|---|---|---|
| 標準常態 | $\frac{1}{\sqrt{2\pi}}e^{-x^2/2}$ | $e^{-t^2/2}$ | $\sqrt{2\pi}$ | 各階可微，非常平滑 | 所有 $t$ |
| 均勻 $(0,1)$ | $1$，$0<x<1$ | $\frac{e^{it} - 1}{it}$ | $\infty$ | $x = 0, 1$ 有跳躍 | 所有 $t$ |
| 指數 | $e^{-x}$，$x>0$ | $\frac{1}{1 - it}$ | $\infty$ | $x = 0$ 有跳躍 | 只有 $\lvert t\rvert < 1$ |
| 雙邊指數 | $\frac{1}{2}e^{-\lvert x\rvert}$ | $\frac{1}{1 + t^2}$ | $\pi$ | 一致連續，$x = 0$ 不可微 | 只有 $\lvert t\rvert < 1$ |
| Cauchy | $\frac{1}{\pi(1 + x^2)}$ | $e^{-\lvert t\rvert}$ | $2$ | 一致連續、可微，非常平滑 | 沒有（原點） |
| 三角 | $1 - \lvert x\rvert$，$\lvert x\rvert<1$ | $\frac{2(1 - \cos t)}{t^2}$ | $2\pi$ | 一致連續，$x = -1, 0, 1$ 不可微 | 所有 $t$ |
| 無名 | $\frac{1}{\pi}\frac{1 - \cos x}{x^2}$ | $(1 - \lvert t\rvert)I_{(-1,1)}(t)$ | $1$ | 一致連續、各階可微 | 沒有 |

以下逐一說明。

**標準常態（`26-36`–`26-38`）**[▶ 1:22:23](https://youtu.be/sI4o8zs-Esc?t=4943)：$\int e^{-t^2/2}dt = \sqrt{2\pi} < \infty$，所以密度可由反傅立葉轉換拿回、一致連續。$\varphi$ 指數衰減非常快，所以 $f_X$ 各階導數都存在，「very, very smooth」。Taylor 級數：用 $E|X|^n = \frac{2^{n/2}\Gamma((n+1)/2)}{\sqrt{\pi}}$、$\Gamma(x+1) = x\Gamma(x)$、$\Gamma(1/2) = \sqrt\pi$ 與 Stirling 近似 $\sqrt{2n\pi}\left(\frac{n}{e}\right)^n < n! < \sqrt{2n\pi}\left(\frac{n}{e}\right)^n\left(1 + \frac{1}{12n - 1}\right)$（推出 $j! > (j/e)^j$），講義 `26-37` 證明

$$
\frac{|t|^n E\left[|X|^n\right]}{n!} \le \max\left\{\frac{1}{|t|}, 1\right\}\left(\frac{2e|t|^2}{j}\right)^j \xrightarrow{n \to \infty} 0
\quad (n = 2j - 1 \text{ 或 } 2j),
$$

所以對所有 $t$ 都有 Taylor 級數。代入奇數階動差為 $0$、偶數階 $E[X^{2j}] = \frac{(2j)!}{2^j j!}$（講義寫成 $\frac{2^j\Gamma((2j+1)/2)}{\sqrt\pi}$）：

$$
\varphi_X(t) = \sum_{j=0}^{\infty}\frac{(-1)^j t^{2j}}{(2j)!}\cdot\frac{(2j)!}{2^j j!} = \sum_{j=0}^{\infty}\frac{1}{j!}\left(-\frac{t^2}{2}\right)^j = e^{-t^2/2}.
$$

【口頭】高斯太好了，$t$ 從 $-\infty$ 到 $\infty$ 都有 Taylor 展開；有些分布只在 $-1 < t < 1$ 有。

**均勻 $(0,1)$（`26-39`）**[▶ 1:24:25](https://youtu.be/sI4o8zs-Esc?t=5065)：

$$
\int_{-\infty}^{\infty}|\varphi_X(t)|\,dt = \int_{-\infty}^{\infty}\frac{|\sin(t/2)|}{|t/2|}\,dt = 4\int_0^\infty\frac{|\sin s|}{s}\,ds = \infty.
$$

所以密度**不能**用反傅立葉轉換拿回，也不是一致連續——確實在 $x = 0$、$x = 1$ 有跳躍。【口頭】工程上會說「可以」，因為引進了 Dirac delta 函數硬做；比較嚴謹的書把那種東西叫「extended Fourier transform」，它已經不是原本的傅立葉轉換。

Taylor 級數：$E|X|^n = \frac{1}{n+1}$，$\frac{|t|^n}{(n+1)!} \to 0$，所以對所有 $t$：

$$
\varphi_X(t) = \sum_{k=0}^{\infty}\frac{(it)^k}{k!}\cdot\frac{1}{k+1} = \frac{1}{it}\sum_{k=0}^{\infty}\frac{(it)^{k+1}}{(k+1)!} = \frac{e^{it} - 1}{it}.
$$

【Q&A】[▶ 1:25:57](https://youtu.be/sI4o8zs-Esc?t=5157) 老師說「剛剛有同學問，我們為什麼要做這件事情」（學生的提問本身錄音沒錄到）。**老師回答**：這是在驗證前面 `26-10` 的定理——什麼時候特徵函數能寫成多項式。$\frac{e^{it} - 1}{it}$ 明顯不是多項式，但 Taylor 級數讓我們能用多項式**確實地**逼近它；多項式是工程上最喜歡用的東西。

**指數（`26-40`）**[▶ 1:27:32](https://youtu.be/sI4o8zs-Esc?t=5252)：$\left|\frac{1}{1 - it}\right| = \frac{1}{\sqrt{1 + t^2}}$，$\int = 2\int_0^\infty\frac{dt}{\sqrt{1+t^2}} = \infty$，密度拿不回來、不一致連續（$x = 0$ 跳躍）。Taylor：$E|X|^n = n!$，$\frac{|t|^n n!}{n!} = |t|^n \to 0$ **只在 $|t| < 1$**；或用 $E[e^{|tX|}] = \frac{1}{1 - |t|} < \infty$（$|t| < 1$）。所以 $|t| < 1$ 時 $\varphi_X(t) = \sum_k (it)^k = \frac{1}{1 - it}$。

**雙邊指數（`26-41`）**[▶ 1:29:33](https://youtu.be/sI4o8zs-Esc?t=5373)：$\int\frac{dt}{1 + t^2} = \pi < \infty$，所以密度可拿回、一致連續；但在 $x = 0$ 太尖、不可微——因為 $\varphi$ 的尾巴只有 $\frac{1}{t^2}$ 的衰減，太慢。Taylor：$|t| < 1$ 時

$$
\varphi_X(t) = \sum_{k=0}^{\infty}\frac{(it)^k}{k!}\cdot\frac{(1 + (-1)^k)k!}{2} = \sum_{j=0}^{\infty}(it)^{2j} = \sum_{j=0}^{\infty}(-t^2)^j = \frac{1}{1 + t^2}.
$$

【口頭】只有偶次項，因為它是偶函數；奇函數的 Taylor 展開只有奇次項。

**Cauchy（`26-42`）**[▶ 1:32:06](https://youtu.be/sI4o8zs-Esc?t=5526)：$\int e^{-|t|}dt = 2 < \infty$，密度可拿回、一致連續；$\varphi$ 衰減非常快，所以密度處處可微、非常平滑。但連一階動差都沒有：

$$
\lim_{n \to \infty}\frac{|t|^n E\left[|X|^n\right]}{n!} =
\begin{cases}
\infty, & |t| > 0, \\
\text{不定（} 0 \times \infty \text{）}, & t = 0,
\end{cases}
$$

在原點沒有 Taylor 展開。【口頭】$e^{-|t|}$ 在 $t = 0$ 是尖角，連微分都不存在，當然沒有 Taylor 展開。

**三角（`26-43`）**[▶ 1:33:39](https://youtu.be/sI4o8zs-Esc?t=5619)：$\int\frac{2(1 - \cos t)}{t^2}dt = 2\pi < \infty$，可拿回、一致連續，但在 $x = -1, 0, 1$ 不可微（$\varphi$ 尾巴 $\sim \frac{1}{t^2}$）。$E|X|^n = \frac{2}{(n+1)(n+2)}$，$\frac{2|t|^n}{(n+2)!} \to 0$，所以對所有 $t$：

$$
\varphi_X(t) = \sum_{k=0}^{\infty}\frac{(it)^k}{k!}\cdot\frac{1 + (-1)^k}{(k+1)(k+2)} = 2\sum_{j=0}^{\infty}\frac{(-1)^j t^{2j}}{(2j+2)!} = \frac{2(1 - \cos t)}{t^2}.
$$

**無名分布（`26-44`）**[▶ 1:34:11](https://youtu.be/sI4o8zs-Esc?t=5651)：這是三角分布「對調」過來：密度是 $\frac{1}{\pi}\frac{1 - \cos x}{x^2}$，特徵函數是三角形 $(1 - |t|)I_{(-1,1)}(t)$，$\int = 1$。$\varphi$ 在 $|t| \ge 1$ 是 $0$（衰減「非常非常快」），所以密度各階可微、非常平滑。動差爆掉，所以沒有 Taylor 級數。

（以下**不是逐字稿內容**，是依動差定義推論的：講義 `26-44` 寫「$E[|X|^n] = \infty$ for $n \ge 3$」。但這個密度的尾巴是 $\sim \frac{1}{x^2}$，所以 $E|X| = \int\frac{1 - \cos x}{\pi|x|}dx$ 已經發散，應該是 $n \ge 1$ 時 $E|X|^n = \infty$。結論「沒有 Taylor 級數」不受影響。⚠️ 待確認）

【口頭】[▶ 1:34:44](https://youtu.be/sI4o8zs-Esc?t=5684) 這兩個例子只是時域、頻域對調。對學通訊的人來說，時間和頻率是同一件事，所以有 time-frequency product（兩者相乘是常數）的概念；通訊效能可以用時間換頻率、用頻率換時間。未來還有二維、三維的傅立葉轉換（例如低軌衛星通訊的 3D 訊號），能交換的東西會更多。

---

## 7. 連續性定理（Theorem 26.3）

[▶ 1:35:15](https://youtu.be/sI4o8zs-Esc?t=5715)

### 7.1 定理與「⇒」方向（`26-45`）

#### Theorem 26.3（Continuity theorem）

$$
X_n \Rightarrow X \iff \varphi_{X_n}(t) \xrightarrow{n \to \infty} \varphi_X(t) \quad \text{對每一個 } t \in \mathbb{R}.
$$

【口頭】唯一性定理講的是「一個」隨機變數；連續性定理講的是「一串」隨機變數：特徵函數逐點收斂 ⇔ 依分布收斂。這是證明中央極限定理要用的工具。訊號的說法：一串頻譜收斂，時域訊號也會收斂。

**「⇒」**[▶ 1:36:47](https://youtu.be/sI4o8zs-Esc?t=5807)：引用第 08 集的 Theorem 25.8——$F_n \Rightarrow F$ ⇔ 對**每一個有界連續實函數** $f$，$\int f\,dF_n \to \int f\,dF$。$\cos(tx)$ 和 $\sin(tx)$ 都有界（介於 $\pm 1$）、連續，所以

$$
\int\cos(tx)\,dF_{X_n}(x) \to \int\cos(tx)\,dF_X(x), \qquad \int\sin(tx)\,dF_{X_n}(x) \to \int\sin(tx)\,dF_X(x),
$$

合起來（$e^{itx} = \cos(tx) + i\sin(tx)$）就是 $\varphi_{X_n}(t) \to \varphi_X(t)$。$\blacksquare$

### 7.2 「⇐」方向：先證 tight，再用 Helly 與唯一性（`26-46`–`26-51`）

[▶ 1:38:18](https://youtu.be/sI4o8zs-Esc?t=5898)

**複習第 08 集的工具**（`26-46`）：

- **Theorem 25.9（Helly）**：任何 cdf 序列 $\{F_n\}$ 都有子序列 $\{F_{n_k}\}$ 和一個非遞減、右連續的函數 $F$（**不一定是 cdf**），使得在 $F$ 的每個連續點 $F_{n_k}(x) \to F(x)$。
  【口頭】一串亂七八糟的分布，一定能挑出一個收斂的子序列。可能違反的是 cdf 的第三個性質（左端 $0$、右端 $1$）：機率質量可能跑到無限遠去。
- **Theorem 25.10（改寫）**：tightness 是 Helly 極限 $F$ 為 cdf 的充要條件。
- **Tightness 定義**：對任意 $\varepsilon > 0$，存在 $x, y$ 使所有夠大的 $n$ 都有 $F_n(x) < \varepsilon$、$F_n(y) > 1 - \varepsilon$。

**證明策略**：已知 $\varphi_{X_n} \to \varphi_X$，要證 $X_n \Rightarrow X$。

1. 先證 $\{X_n\}$ tight；
2. Helly ⇒ 有子序列 $X_{n_k} \Rightarrow Y$，而且因為 tight，$Y$ 是合法隨機變數；
3. 證 $Y$ 一定是 $X$；
4. 用反證法推到整個序列。

#### Step 1：關鍵不等式（`26-47`）[▶ 1:40:22](https://youtu.be/sI4o8zs-Esc?t=6022)

對任意 $u > 0$，

$$
\frac{1}{u}\int_{-u}^{u}\left(1 - \varphi_{X_n}(t)\right)dt \ge \Pr\left[|X_n| \ge \frac{2}{u}\right].
$$

**證明**：還是把定義寫出來，用 Fubini 交換：

$$
\begin{aligned}
\frac{1}{u}\int_{-u}^{u}\left(1 - \varphi_{X_n}(t)\right)dt
&= \frac{1}{u}\int_{-u}^{u}\int_{-\infty}^{\infty}\left(1 - e^{itx}\right)dF_n(x)\,dt
 = \int_{-\infty}^{\infty}\left[\frac{1}{u}\int_{-u}^{u}\left(1 - e^{itx}\right)dt\right]dF_n(x) \\
&= 2\int_{-\infty}^{\infty}\left(1 - \frac{\sin(ux)}{ux}\right)dF_n(x).
\end{aligned}
$$

（$\frac{1}{u}\int_{-u}^{u}(1 - e^{itx})dt = \frac{1}{u}\left(2u - \frac{2\sin(ux)}{x}\right)$，對稱積分又讓 sinc 出現；而且這說明左邊是**非負實數**，所以可以比大小。）因為 $1 - \frac{\sin(ux)}{ux} \ge 0$，只保留 $|x| \ge \frac{2}{u}$ 那段，並用 $\frac{\sin(ux)}{ux} \le \frac{1}{|ux|}$：

$$
\ge 2\int_{|x| \ge 2/u}\left(1 - \frac{\sin(ux)}{ux}\right)dF_n(x)
\ge 2\int_{|x| \ge 2/u}\left(1 - \frac{1}{|ux|}\right)dF_n(x)
\ge \int_{|x| \ge 2/u}dF_n(x) = \Pr\left[|X_n| \ge \frac{2}{u}\right].
$$

最後一步：$|ux| \ge 2 \implies 1 - \frac{1}{|ux|} \ge \frac{1}{2}$。$\blacksquare$

**Fubini 條件**（`26-48`）：$\int_{-u}^{u}\int|1 - e^{itx}|\,dF_n(x)\,dt \le \int_{-u}^{u}2\,dt = 4u < \infty$。

【口頭】[▶ 1:41:54](https://youtu.be/sI4o8zs-Esc?t=6114) 合法的特徵函數有三個性質：$\varphi(0) = 1$、$|\varphi(t)| \le 1$、一致連續。$1 - \varphi$ 在 $t = 0$ 附近接近 $0$，$u$ 取很小時左邊就很小，所以 $|X_n| \ge \frac{2}{u}$ 的機率很小——這就是 tight。（⚠️ 逐字稿此處說「在原點的地方是 0」，依上下文是口誤，應為 $\varphi(0) = 1$。）

#### Step 1（續）：證明 tight（`26-48`–`26-49`）[▶ 1:47:34](https://youtu.be/sI4o8zs-Esc?t=6454)

固定 $\varepsilon > 0$。

1. $\varphi_X$ 在 $t = 0$ 連續且 $\varphi_X(0) = 1$：存在 $u > 0$ 使 $|1 - \varphi_X(t)| < \frac{\varepsilon}{4}$ 對 $-u \le t \le u$，所以
   $$
   \left|\frac{1}{u}\int_{-u}^{u}\left(1 - \varphi_X(t)\right)dt\right| \le \frac{1}{u}\cdot 2u\cdot\frac{\varepsilon}{4} = \frac{\varepsilon}{2}.
   $$
2. $|1 - \varphi_{X_n}(t)| \le 1 + |\varphi_{X_n}(t)| \le 2$，而且逐點 $\varphi_{X_n} \to \varphi_X$，由有界收斂定理
   $$
   \frac{1}{u}\int_{-u}^{u}\left(1 - \varphi_{X_n}(t)\right)dt \xrightarrow{n \to \infty} \frac{1}{u}\int_{-u}^{u}\left(1 - \varphi_X(t)\right)dt.
   $$
3. 所以存在 $N_0$ 使 $n > N_0$ 時 $\frac{1}{u}\int_{-u}^{u}(1 - \varphi_{X_n}(t))dt < \varepsilon$（極限 $< \varepsilon/2$，夠大的 $n$ 一定 $< \varepsilon$）。配合關鍵不等式：
   $$
   \Pr\left[|X_n| \ge \frac{2}{u}\right] < \varepsilon \qquad \forall\, n > N_0,
   $$
   取 $x = -\frac{2}{u}$、$y = \frac{2}{u}$（以下**不是逐字稿內容**，是依 tightness 定義補的細節：$x$ 稍微再往左取一點避開「$<$」與「$\le$」的差別即可），$\{F_{X_n}\}$ tight。

【口頭】[▶ 1:45:32](https://youtu.be/sI4o8zs-Esc?t=6332) 這一整頁的重點一句話：**合法特徵函數一致連續（在 $0$ 附近接近 $1$）⇒ tight**，證明可以忘記，但要能用口語講出重點。研討會只給你 15 分鐘，要練習講出證明的重點。

#### Step 2–3：子序列的極限一定是 $X$（`26-49`）[▶ 1:49:36](https://youtu.be/sI4o8zs-Esc?t=6576)

由 Helly 定理與 tightness，任何子序列都有更進一步的子序列 $X_{n_k} \Rightarrow Y$，$Y$ 是合法隨機變數。由已證的「⇒」方向，$\varphi_{X_{n_k}}(t) \to \varphi_Y(t)$；但題目給的是 $\varphi_{X_{n_k}}(t) \to \varphi_X(t)$。極限唯一，所以 $\varphi_X = \varphi_Y$，由**唯一性定理**得 $Y$ 和 $X$ 同分布，即 $X_{n_k} \Rightarrow X$。

#### Step 4：反證法（`26-50`–`26-51`）

假設 $X_n \not\Rightarrow X$。則存在 $x$（$\Pr[X = x] = 0$）使 $\Pr[X_n \le x] \not\to \Pr[X \le x]$，所以有子序列 $\{n_j\}$ 使

$$
\liminf_{j \to \infty}\left|\Pr\left[X_{n_j} \le x\right] - \Pr\left[X \le x\right]\right| > 0.
$$

但對這個子序列，Step 2–3 說它還有更進一步的子序列 $X_{n_{j_k}} \Rightarrow X$，所以在連續點 $x$ 有 $\Pr[X_{n_{j_k}} \le x] \to \Pr[X \le x]$，與上式矛盾。$\blacksquare$

【口頭】[▶ 1:51:37](https://youtu.be/sI4o8zs-Esc?t=6697) 這時候就知道 Helly 定理為什麼重要了。記得它是用對角線法（diagonal method）證的：有理數 × $n$ 的二維排列。

### 7.3 證明真正需要什麼：兩個推論（`26-52`–`26-53`）

[▶ 1:52:08](https://youtu.be/sI4o8zs-Esc?t=6728)

【口頭】整個證明的關鍵只有 tight 那一頁，其他都是從 Helly 推出來的。而 tight 那一頁只用到極限函數的兩個性質：**在 $t = 0$ 連續**、**在 $0$ 的值是 $1$**。

#### Corollary 1（`26-52`）

設特徵函數序列 $\{\varphi_n\}$ 對每個 $t$ 都有極限，令 $g(t) = \lim_n \varphi_n(t)$。若 **$g$ 在 $t = 0$ 連續**，則存在機率測度 $\mu$ 使 $\mu_n \Rightarrow \mu$，而且 $\mu$ 的特徵函數就是 $g$（$\mu_n$ 是 $\varphi_n$ 對應的機率測度）。

【口頭】為什麼不用寫「$g(0) = 1$」？因為每個 $\varphi_n$ 都是合法特徵函數，$\varphi_n(0) = 1$，極限自然 $g(0) = 1$，自動成立。這個版本比原定理有用：**不需要事先知道極限是某個 $X$ 的特徵函數**，只要極限在 $0$ 連續，就保證收斂到一個合法分布。

#### Corollary 2（`26-53`）

同樣設 $g(t) = \lim_n \varphi_n(t)$ 存在。若 **$\{\mu_n\}$ tight**，則存在 $\mu$ 使 $\mu_n \Rightarrow \mu$，且 $\mu$ 的特徵函數是 $g$。

（講義 `26-53` 寫成 $\lim_{t \to \infty}\varphi_n(t)$，依上下文應是 $\lim_{n \to \infty}$。）

【口頭】$g$ 的連續性只是用來證 tight；如果一開始就知道 tight，那推論直接成立。

**Observation（`26-53`）**：若 $\{X_n\}$ **一致有界（uniformly bounded）**，則 $\{F_{X_n}\}$ tight。

【口頭】[▶ 1:55:10](https://youtu.be/sI4o8zs-Esc?t=6910) 訊號的說法：極限頻譜平滑（在 $0$ 沒有跳躍），時域波形就會**局限住**，不會一直往外散、拉平、消失。如果訊號永遠落在 $[-M, M]$（例如 $M = 2$ 萬）之間，就一定 tight。

### 7.4 反例：$(-n, n)$ 上的均勻分布（Example 26.2，`26-54`）

[▶ 1:56:11](https://youtu.be/sI4o8zs-Esc?t=6971)

令 $X_n \sim \mathrm{Uniform}(-n, n)$。則

$$
\varphi_{X_n}(t) = \int_{-n}^{n}\frac{1}{2n}e^{itx}\,dx = \frac{\sin(nt)}{nt},
\qquad
g(t) = \lim_{n \to \infty}\frac{\sin(nt)}{nt} =
\begin{cases}
0, & t \ne 0, \\
1, & t = 0.
\end{cases}
$$

（$t = 0$ 時 $\frac{\sin(nt)}{nt}$ 取極限值 $1$。）

- $\{F_{X_n}\}$ **不 tight**：方波越來越寬、越來越矮（$n = 1$ 高 $\frac{1}{2}$、$n = 2$ 高 $\frac{1}{4}$……），機率跑到外面去了。
- 果然 **$g$ 在 $t = 0$ 不連續**：每個 $\varphi_{X_n}$ 都是合法的 sinc，但極限變成在原點的一根「脈衝」。

【口頭】[▶ 1:58:41](https://youtu.be/sI4o8zs-Esc?t=7121) $X_n$ 的機率測度 vaguely 收斂到「全零測度」（加雙引號）。真正的全零測度對 $e^{itx}$ 積分得不到 $g(t)$；$g$ 對應的是一個怪異的「測度」：每一點都是 $0$，但整個實數線積分起來是 $1$。所以它不是一個合法的量度。

---

## 8. 預告：uniformly distributed modulo 1 與傅立葉級數（`26-55`–`26-57`）

[▶ 1:59:12](https://youtu.be/sI4o8zs-Esc?t=7152)

【口頭】這是本章最後的準備工作，對工程很重要：為什麼有時候模擬怎麼做都不夠準？可能是**亂數產生器**做得不好。

亂數產生器其實產生一串**確定的**實數，然後只取小數部分（modulo 1），假裝它在 $[0, 1)$ 上均勻。例如 $3.1, 4.28, 1.22, 0.63$ 取小數部分得 $0.1, 0.28, 0.22, 0.63$，經驗 cdf 在這四點各跳 $\frac{1}{4}$。點數越來越多時，它會不會越來越像均勻分布？

- 種子（seed）選得不好（例如**有理數**），經驗分布會收斂到某個**離散**分布，不是均勻；
- 用**無理數**當種子去做 modulo，才保證收斂到均勻。

這要用傅立葉級數來證（講義 `26-62`–`26-63`，下一集）。

#### Theorem（`26-55`）：用傅立葉級數決定 $[0, 2\pi]$ 上的分布

[▶ 2:01:15](https://youtu.be/sI4o8zs-Esc?t=7275)

設 $X$ 的支撐包含在 $[0, 2\pi]$ 內。若 $\Pr[X = a] = \Pr[X = b] = 0$ 且 $0 < a < b < 2\pi$，則

$$
\Pr\left[a < X \le b\right] = \lim_{m \to \infty}\int_a^b \sigma_m(t)\,dt,
\qquad
\sigma_m(t) = \frac{1}{2\pi m}\int_0^{2\pi}\frac{\sin^2\left[m(x - t)/2\right]}{\sin^2\left[(x - t)/2\right]}\,dF_X(x).
$$

【口頭】傅立葉級數處理的是週期函數，只看一個週期 $[0, 2\pi]$。這時唯一性定理 26.2 仍然成立，但因為支撐有限，還有另一個做法：不用 $\frac{e^{-ita} - e^{-itb}}{it}$，改用兩個 $\sin^2$ 相除——它就是傅立葉級數的變形。

**證明（`26-55`–`26-57`）**[▶ 2:03:19](https://youtu.be/sI4o8zs-Esc?t=7399)：和唯一性定理的證明很像。

1. **Fubini 交換積分**，再代 $s = t - x$：
   $$
   \int_a^b \sigma_m(t)\,dt = \int_0^{2\pi}\left[\frac{1}{2\pi m}\int_{a-x}^{b-x}\frac{\sin^2(ms/2)}{\sin^2(s/2)}\,ds\right]dF_X(x).
   $$
2. **離開原點的部分消失**（`26-56`）：對任意 $\delta \in (0, 2\pi)$，在 $\delta < |s| < 2\pi$ 上 $\sin^2(s/2)$ 離開 $0$，被積函數有界，前面又有 $\frac{1}{m}$，所以由控制收斂定理
   $$
   \lim_{m \to \infty}\frac{1}{2\pi m}\int_{\delta < |s| < 2\pi}\frac{\sin^2(ms/2)}{\sin^2(s/2)}\,ds = 0.
   $$
   （以下**不是逐字稿內容**，是依 $0 < a < b < 2\pi$ 推論的細節：$|s| \to 2\pi$ 時分母 $\sin^2(s/2)$ 也會 $\to 0$，所以「有界」嚴格來說要避開 $\pm 2\pi$。實際用到的 $s$ 只在 $[a - x, b - x] \subset [a - 2\pi, b]$，取 $\delta < \min\{a, 2\pi - b\}$，這些 $s$ 都落在 $|s| \le 2\pi - \delta$ 內，被積函數在 $\delta < |s| \le 2\pi - \delta$ 上確實有界。）
3. **一個週期的總積分是 $1$**：關鍵恆等式（`26-57`）
   $$
   \sum_{\ell=0}^{m-1}\sum_{k=-\ell}^{\ell}e^{isk} = \frac{\sin^2(ms/2)}{\sin^2(s/2)},
   $$
   所以（只有 $k = 0$ 的項積分不為 $0$，每個 $\ell$ 貢獻 $2\pi$）
   $$
   \frac{1}{2\pi m}\int_{-\pi}^{\pi}\frac{\sin^2(ms/2)}{\sin^2(s/2)}\,ds = \frac{1}{2\pi m}\sum_{\ell=0}^{m-1}\sum_{k=-\ell}^{\ell}\int_{-\pi}^{\pi}e^{isk}\,ds = \frac{1}{m}\sum_{\ell=0}^{m-1}1 = 1.
   $$
   合併 2、3：$\frac{1}{2\pi m}\int_{|s| \le \delta}\frac{\sin^2(ms/2)}{\sin^2(s/2)}ds \to 1$。
4. **看區間**：因 $-2\pi < a - x < b - x < 2\pi$，
   $$
   \lim_{m \to \infty}\frac{1}{2\pi m}\int_{a-x}^{b-x}\frac{\sin^2(ms/2)}{\sin^2(s/2)}\,ds =
   \begin{cases}
   0, & x < a \text{ 或 } x > b, \\
   1, & a < x < b.
   \end{cases}
   $$
   【口頭】[▶ 2:04:50](https://youtu.be/sI4o8zs-Esc?t=7490) 之前唯一性定理是「$0, \pi, 0$」，這裡變成「$0, 1, 0$」。
5. 由 $\Pr[X = a] = \Pr[X = b] = 0$ 與控制收斂定理，$\lim_m\int_a^b\sigma_m = \Pr[a < X < b]$。$\blacksquare$

【口頭】[▶ 2:05:20](https://youtu.be/sI4o8zs-Esc?t=7520) 恆等式左邊 $\sum e^{isk}$（$k$ 是整數）就是傅立葉級數的基底，所以這整個是傅立葉級數在機率上的應用。下次用這個結果證明 uniformly distributed modulo 1，Section 26 就講完了。

【講義補充】`26-57` 用兩次等比級數求和證明這個恆等式，課堂沒有逐步推。
（以下**不是逐字稿內容**，是另一條較短的驗證路線，依三角恆等式推論的：先對 $k$ 求和得 Dirichlet 核 $\sum_{k=-\ell}^{\ell}e^{isk} = \frac{\sin\left((2\ell+1)s/2\right)}{\sin(s/2)}$；再用 $2\sin\theta\sin\left((2\ell+1)\theta\right) = \cos(2\ell\theta) - \cos\left((2\ell+2)\theta\right)$ 對 $\ell = 0, \dots, m-1$ 望遠鏡相消，得 $\sum_{\ell=0}^{m-1}\sin\left((2\ell+1)\theta\right) = \frac{1 - \cos(2m\theta)}{2\sin\theta} = \frac{\sin^2(m\theta)}{\sin\theta}$。取 $\theta = s/2$ 即得 $\frac{\sin^2(ms/2)}{\sin^2(s/2)}$。）

（`26-58`–`26-66`：傅立葉係數 $c_m = \varphi_X(m)$、端點 $\{0, 2\pi\}$ 的質量分不出來、Weyl 準則與無理數種子的證明、傅立葉轉換的一般性質，課堂尚未講到，見下一集。）

---

## 9. 一頁速查表

### 定義與工具

| 名稱 | 內容 |
|---|---|
| 特徵函數 | $\varphi_X(t) = E[e^{itX}] = \int e^{itx}\,dF_X(x)$；$\varphi(0) = 1$、$\lvert\varphi\rvert \le 1$、一致連續 |
| 三顆星不等式 | $\left\lvert e^{ix} - \sum_{k=0}^{n}\frac{(ix)^k}{k!}\right\rvert \le \min\left\{\frac{\lvert x\rvert^{n+1}}{(n+1)!}, \frac{2\lvert x\rvert^n}{n!}\right\}$ |
| $S(T)$ | $\int_0^T\frac{\sin x}{x}dx \to \frac{\pi}{2}$；$0 \le S(T) \le S(\pi)$ |
| 截斷積分 | $\int_{-T}^{T}\frac{e^{itx}}{it}dt = 2\,\mathrm{sgn}(x)S(T\lvert x\rvert)$ |
| Fubini | 兩個積分順序中**一個**（取絕對值後）有限，就可以交換 |
| Tightness | $\forall\varepsilon\ \exists x, y$：夠大的 $n$ 都有 $F_n(x) < \varepsilon$、$F_n(y) > 1 - \varepsilon$ |

### 定理與證明關鍵一步

| 定理 | 敘述 | 證明關鍵一步 |
|---|---|---|
| 一致連續（`26-4`） | $\lvert\varphi(t+h) - \varphi(t)\rvert \le 2E\lvert\sin(hX/2)\rvert$ | 絕對值放進去，$\lvert e^{itx}\rvert = 1$ 讓 $t$ 消失 |
| Taylor 餘項（`26-6`） | 餘項 $= \frac{i^n}{(n-1)!}\int_0^x(x-t)^{n-1}(e^{it} - 1)dt$ | 分部積分 + $\frac{x^n}{n} = \int_0^x(x-t)^{n-1}dt$ 降一階 |
| Lemma（`26-9`） | $\lvert\varphi(t) - \sum_{k\le n}\frac{(it)^k}{k!}E X^k\rvert \le E\min\{\frac{\lvert tX\rvert^{n+1}}{(n+1)!}, \frac{2\lvert tX\rvert^n}{n!}\}$ | 對 $itx$ 套三顆星再取期望值 |
| Taylor 級數（`26-10`–`26-11`） | $\frac{\lvert t\rvert^n E\lvert X\rvert^n}{n!} \to 0$ 或 $E e^{\lvert tX\rvert} < \infty$ ⇒ 有級數；$t_0$ 有 ⇒ $\lvert t\rvert \le \lvert t_0\rvert$ 都有 | Lemma 的上界 $\to 0$ |
| $\varphi^{(k)}(0) = i^kE X^k$（`26-12`） | $E\lvert X\rvert^k < \infty$ 即可 | 誤差 $\le E\min\{\frac{1}{2}h\lvert X\rvert^{k+1}, 2\lvert X\rvert^k\}$：前項 $\to 0$、後項可積，有界收斂定理 |
| Riemann-Lebesgue（26.1） | 有密度 ⇒ $\varphi(t) \to 0$ | 用階梯函數逼近密度（差 $< \varepsilon$），階梯函數的轉換 $\sum x_j\frac{e^{itb_j} - e^{ita_j}}{it} \to 0$ |
| 唯一性（26.2） | $\Pr[a < X \le b] = \lim_T\frac{1}{2\pi}\int_{-T}^{T}\frac{e^{-ita} - e^{-itb}}{it}\varphi_X(t)dt$ | Fubini 後內層 $= 2[\mathrm{sgn}(x-a)S(T\lvert x-a\rvert) - \mathrm{sgn}(x-b)S(T\lvert x-b\rvert)]$，被 $2S(\pi)$ 壓住，極限 $0, \frac{\pi}{2}, \pi, \frac{\pi}{2}, 0$ |
| 沒有點質量（`26-28`） | $\int\lvert\varphi\rvert < \infty$ ⇒ $\Pr[X = a] = 0$ | $\lvert e^{ix} - 1\rvert \le \lvert x\rvert$ 給出上界 $\frac{b-a}{2\pi}\int\lvert\varphi\rvert$，令 $b = a$ |
| 反轉公式（`26-30`） | $\int\lvert\varphi\rvert < \infty$ ⇒ $f = \frac{1}{2\pi}\int\varphi e^{-itx}dt = F'$ 處處、一致連續 | 差商被 $\lvert\varphi\rvert$ 控制，兩次控制收斂定理（$T \to \infty$、$h \to 0$） |
| 連續性（26.3） | $X_n \Rightarrow X \iff \varphi_{X_n} \to \varphi_X$ 逐點 | ⇒：$\cos, \sin$ 有界連續 + Thm 25.8；⇐：$\frac{1}{u}\int_{-u}^{u}(1 - \varphi_n) \ge \Pr[\lvert X_n\rvert \ge \frac{2}{u}]$ 證 tight，Helly + 唯一性 + 反證 |
| Corollary 1（`26-52`） | $\varphi_n \to g$ 且 $g$ 在 $0$ 連續 ⇒ $\mu_n \Rightarrow \mu$，$\mu$ 的特徵函數是 $g$ | tight 那一步只用到 $g$ 在 $0$ 連續、$g(0) = 1$ |
| 傅立葉級數版（`26-55`） | 支撐在 $[0, 2\pi]$：$\Pr[a < X \le b] = \lim_m\int_a^b\sigma_m$ | $\sum_{\ell<m}\sum_{\lvert k\rvert\le\ell}e^{isk} = \frac{\sin^2(ms/2)}{\sin^2(s/2)}$，核積分 $\to 1$ 集中在 $s = 0$ |

### 直覺

- 動差越多 ⇔ $\varphi$ 越可微；$\varphi$ 尾巴越快衰減 ⇔ 密度越平滑（時域、頻域對調一樣成立）。
- 合法特徵函數一致連續 ⇒（取極限時若保持在 $0$ 連續）tight ⇒ 極限是合法分布。

---

## 10. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 傅立葉級數版的反轉公式、Weyl 準則、無理數種子 ⇒ uniformly distributed modulo 1 | `8.pdf` `26-58`–`26-63`，預計第 10 集；也回收第 08 集提到的 Theorem 25.1 |
| 三顆星不等式、Lemma（`26-9`）、$\varphi^{(k)}(0) = i^kE X^k$ | 中央極限定理的證明：把 $\varphi$ 展開到二階並控制誤差（`9.pdf` Section 27，預計第 10–11 集） |
| 連續性定理（Theorem 26.3）、Corollary 1 | 中央極限定理、Lindeberg 定理（`9.pdf` Theorem 27.2）：證明特徵函數收斂到 $e^{-t^2/2}$ 就得到依分布收斂 |
| 獨立和的特徵函數 = 乘積 | 同上，$S_n$ 的特徵函數是 $\varphi^n$ |
| 傅立葉轉換觀點、時域/頻域對調 | Berry-Esseen 定理（`13.pdf`，預計第 12–13 集），老師說會用通訊（濾波器）的角度證 |
| 「動差」與 MGF 的比較 | 第 02–03 集的 MGF、大偏差（MGF 需要在原點附近存在，特徵函數不用） |

---

## 附：本集一句話總結

> **特徵函數就是機率版的傅立葉轉換：它永遠存在、一致連續，有幾階動差就有幾階導數；用 sinc 積分 $S(T) \to \pi/2$ 加上 Fubini 與有界收斂定理，它唯一決定 cdf（唯一性定理），$\int|\varphi| < \infty$ 時還直接給出一致連續的密度；而「特徵函數逐點收斂 ⇔ 依分布收斂」（連續性定理）的關鍵只是一句話——極限在 $0$ 連續 ⇒ tight，剩下交給 Helly 定理。**

---

## ⚠️ 待確認清單

1. 上課日期待補：逐字稿和講義都沒有日期。
2. 講義 `26-44`（無名分布 $\frac{1}{\pi}\frac{1 - \cos x}{x^2}$）寫「$E[|X|^n] = \infty$ for $n \ge 3$」；依密度尾巴 $\sim \frac{1}{x^2}$ 推算，應是 $n \ge 1$ 就發散。結論（沒有 Taylor 級數）不受影響。

---

*筆記依據陳伯寧教授「通訊高等機率」Lec09 錄影逐字稿（whisper large-v3-turbo，2:06:03）與講義 `8.pdf`（Section 26，`26-4`–`26-57`）整理。*
