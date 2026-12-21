---
course: 數值分析（臺大開放式課程 110S101，機械工程學系 黃美嬌）
episode: 3
lecture: CH3 Interpolation
date: 未標註（NTU OCW 110S101）
video: https://youtu.be/nkLOb511ScI
notes: 講義 `3_講義_CH3 Interpolation.pdf` pp. 1–19
---

# 第 3 集 · CH3 Interpolation：多項式內插、牛頓均差、樣條函數與二維內插 [▶ 影片](https://youtu.be/nkLOb511ScI)

← 上一集：[02](02-root-searching.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[04](04-matrix-equation.md) →

> **課程**：數值分析（Numerical Analysis），臺大開放式課程 110S101（機械工程學系）— 第 3 集
> **講者**：黃美嬌教授
> **來源**：YouTube 錄影逐字稿（1:45:02，whisper large-v3-turbo）＋ 講義 `3_講義_CH3 Interpolation.pdf` pp. 1–19
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【講義補充】` 講義有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「內插（interpolation）」常聽成「內差」，「Lagrange」聽成「Lagrangian／lock range／Lugrange／LogRange」，「Chebyshev」聽成「TripleTriple／Trope-Trope／Tripetual／chope-chope」，「Newton Form」聽成「Newton Phone」，「巢狀結構」聽成「潮状结构」，「Cubic Spline」聽成「Cubic Sprite／Cupid Supply／TubicSpy」，「Clamped Spline」聽成「Calmptor Sprite／ClampedSprime」，「Tension Spline」聽成「TensionSply／Tension Sprite」，「$\tau$」聽成「Tal／tow／t／掏」，「$\xi$」聽成「c／可是」，「$\Phi$」聽成「費／F」，「工數（工程數學）」聽成「公述／公訴／公數」，「beam（樑）」聽成「病」，「Lancaster & Salkauskas, *Curve & Surface Fitting* / Kincaid & Cheney」聽成「Curban Service Fitting / Kincade 跟 Chili」。以下正文一律依講義還原為正確術語與符號，不再逐處標註。

> 這一集系統建立**內插法（interpolation）**的完整工具箱：從全區間的 **Lagrange 多項式**、誤差公式與 **Chebyshev 節點**的極小化誤差原理出發，接著介紹利於巢狀運算與動態擴充的 **Newton 均差（divided difference）形式**；針對高階多項式震盪問題，轉入分段光滑的 **三次樣條（cubic spline）**（推導出 $C^2$ 連續的三對角線性系統、四階誤差界與五種邊界條件）與廣義的 **張力樣條（tension spline）**；最後延伸至**二維內插**（規則網格的兩層一維內插、不規則點集的二元多項式與 **Shepard 內插法**）。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 內插問題設定與多項式近似的理論基礎](#1-內插問題設定與多項式近似的理論基礎)
- [2. Lagrange 內插多項式與誤差分析](#2-lagrange-內插多項式與誤差分析)
  - [2.1 Lagrange 基底多項式定義與證明](#21-lagrange-基底多項式定義與證明)
  - [2.2 多項式內插誤差定理與分段線性內插（二階精度）](#22-多項式內插誤差定理與分段線性內插二階精度)
- [3. 量測點選取策略：等距節點 vs Chebyshev 節點](#3-量測點選取策略等距節點-vs-chebyshev-節點)
- [4. Newton 形式內插多項式與均差表](#4-newton-形式內插多項式與均差表)
  - [4.1 巢狀乘法（Nested Multiplication）與 $O\left(N\right)$ 求值](#41-巢狀乘法nested-multiplication與-oleftnright-求值)
  - [4.2 Newton 均差（Divided Difference）定義與係數推導](#42-newton-均差divided-difference定義與係數推導)
- [5. 三次樣條內插（Cubic Spline Interpolation）](#5-三次樣條內插cubic-spline-interpolation)
  - [5.1 高階多項式震盪與分段 $C^2$ 設計目標](#51-高階多項式震盪與分段-c2-設計目標)
  - [5.2 自由度計算與三對角線性系統完整推導](#52-自由度計算與三對角線性系統完整推導)
  - [5.3 三對角矩陣形式、求值步驟與四階精度定理](#53-三對角矩陣形式求值步驟與四階精度定理)
  - [5.4 五種樣條邊界條件](#54-五種樣條邊界條件)
- [6. 張力樣條內插（Tension Spline Interpolation）](#6-張力樣條內插tension-spline-interpolation)
- [7. 二維內插法（Two-Dimensional Interpolations）](#7-二維內插法two-dimensional-interpolations)
  - [7.1 規則笛卡兒網格：兩層一維內插](#71-規則笛卡兒網格兩層一維內插)
  - [7.2 不規則點集：二元多項式 $\Pi_m\left(\mathbb{R}^2\right)$ 與非奇異性限制](#72-不規則點集二元多項式-pi_mleftmathbbr2right-與非奇異性限制)
  - [7.3 Shepard 內插法（廣義二維 Lagrange 基底）](#73-shepard-內插法廣義二維-lagrange-基底)
- [8. 一頁速查表](#8-一頁速查表)
- [9. 與後續集數的連結](#9-與後續集數的連結)
- [附：本集一句話總結](#附本集一句話總結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 講義（`3_講義_CH3 Interpolation.pdf`） |
|---|---|---|
| 內插問題設定、Weierstrass 近似定理與唯一 $N$ 次多項式 | [▶ 00:00](https://youtu.be/nkLOb511ScI?t=0) | p. 1 |
| Lagrange 內插多項式、誤差公式與分段線性內插誤差 | [▶ 04:41](https://youtu.be/nkLOb511ScI?t=281) | p. 2 |
| 節點選取：等間隔節點 vs Chebyshev 節點 | [▶ 13:32](https://youtu.be/nkLOb511ScI?t=812) | pp. 3–4 |
| Newton 形式多項式、巢狀乘法與均差表推導 | [▶ 23:51](https://youtu.be/nkLOb511ScI?t=1431) | pp. 4–7 |
| 三次樣條（Cubic Spline）：動機、自由度、三對角方程與誤差階數 | [▶ 39:17](https://youtu.be/nkLOb511ScI?t=2357) | pp. 7–13 |
| 樣條五種邊界條件（Natural, Clamped, Parabolic runout, Cubic fit, Periodic） | [▶ 1:06:02](https://youtu.be/nkLOb511ScI?t=3962) | pp. 13–14 |
| 張力樣條（Tension Spline）：四階 ODE、極限特例與三對角系統 | [▶ 1:10:11](https://youtu.be/nkLOb511ScI?t=4211) | pp. 14–15 |
| 二維內插：規則網格、不規則二元多項式與 Shepard 內插法 | [▶ 1:23:04](https://youtu.be/nkLOb511ScI?t=4984) | pp. 16–19 |

---

## 1. 內插問題設定與多項式近似的理論基礎

[▶ 00:00](https://youtu.be/nkLOb511ScI?t=0)

對應講義 `3_講義_CH3 Interpolation.pdf` p. 1。

**問題設定**：已知未知函數 $y = f\left(x\right)$ 在 $N + 1$ 個相異量測點上的實驗數據：

$$
\left\{\left(x_k, y_k\right),\; k = 0, 1, 2, \ldots, N\right\}
$$

想求某個未量測位置 $x^* \in \left[\min\left(x_k\right), \max\left(x_k\right)\right]$ 的函數值 $y\left(x^*\right)$，這就是**內插（interpolation）**。最常見的是熱力學查表使用的**分段線性內插（piecewise linear interpolation）**——相鄰兩點之間以直線連接。

### Weierstrass 近似定理（Polynomial Approximation）

[▶ 02:06](https://youtu.be/nkLOb511ScI?t=126) 多項式近似的想法源於經典存在性定理：

> **Weierstrass Approximation Theorem（存在性）**：若 $f \in C\left[a, b\right]$（在閉區間 $\left[a, b\right]$ 上連續），則對任意誤差容忍度 $\varepsilon > 0$，必存在某個多項式 $P\left(x\right)$ 使得對所有 $x \in \left[a, b\right]$ 皆滿足：
> $$
> \left|f\left(x\right) - P\left(x\right)\right| < \varepsilon
> $$

雖然定理保證多項式必然存在，但沒有告訴我們如何構造它，且我們對 $f\left(x\right)$ 的唯一資訊就是它通過這 $N + 1$ 個點。由於通過 $N + 1$ 個相異點可以唯一決定一個**最高 $N$ 次多項式（unique polynomial of degree $N$）** $P_N\left(x\right)$，工程上便取它作為內插函數：

$$
P_N\left(x\right) = a_N x^N + a_{N-1} x^{N-1} + \cdots + a_1 x + a_0
$$

- 若直接將 $N + 1$ 個點代入上式解 $N + 1$ 道線性聯立方程式求 $a_0, \ldots, a_N$，計算量過大；因此以下介紹兩種能快速構造此唯一 $N$ 次多項式的方法：**Lagrange 形式**與 **Newton 形式**。

---

## 2. Lagrange 內插多項式與誤差分析

[▶ 04:41](https://youtu.be/nkLOb511ScI?t=281)

對應講義 `3_講義_CH3 Interpolation.pdf` p. 2。

### 2.1 Lagrange 基底多項式定義與證明

利用 $N + 1$ 個節點的 $x$ 座標，定義第 $k$ 個 **$N$ 階 Lagrange 內插多項式（Lagrange interpolating polynomial）**（連乘時跳過第 $k$ 個點）：

$$
L_{N,k}\left(x\right) \equiv \prod_{\substack{i=0 \\ i \neq k}}^{N} \frac{\left(x - x_i\right)}{\left(x_k - x_i\right)} = \frac{\left(x - x_0\right)\cdots\left(x - x_{k-1}\right)\left(x - x_{k+1}\right)\cdots\left(x - x_N\right)}{\left(x_k - x_0\right)\cdots\left(x_k - x_{k-1}\right)\left(x_k - x_{k+1}\right)\cdots\left(x_k - x_N\right)}
$$

- **次數**：分母皆為常數，分子為 $N$ 個一次式相乘，故 $L_{N,k}\left(x\right)$ 是 $N$ 次多項式。
- **Kronecker delta 性質**：在任一量測點 $x_j$ 上取值：
  $$
  L_{N,k}\left(x_j\right) = \delta_{jk} = \begin{cases} 1, & \text{if } j = k, \\ 0, & \text{if } j \neq k. \end{cases}
  $$
  - 若 $j = k$，分子與分母完全相同，比值為 $1$；
  - 若 $j \neq k$，分子 $N$ 個括號中必包含 $\left(x - x_j\right)$，代入 $x = x_j$ 即為 $0$。

**構造內插多項式**：將 $N + 1$ 個基底多項式以量測值 $y_k$ 加權相加：

$$
P_N\left(x\right) = \sum_{k=0}^{N} y_k \cdot L_{N,k}\left(x\right)
$$

**驗證通過所有量測點**：對任意 $j \in \left\{0, 1, \ldots, N\right\}$：

$$
P_N\left(x_j\right) = \sum_{k=0}^{N} y_k \cdot L_{N,k}\left(x_j\right) = \sum_{k=0}^{N} y_k \cdot \delta_{jk} = y_j
$$

由於通過 $N + 1$ 點的 $N$ 次多項式唯一，此 $P_N\left(x\right)$ 即為目標內插多項式。要內插 $x = c$ 時，只需分別算出 $L_{N,k}\left(c\right)$ 再與 $y_k$ 乘積求和即可。

### 2.2 多項式內插誤差定理與分段線性內插（二階精度）

[▶ 09:52](https://youtu.be/nkLOb511ScI?t=592) 對應講義 p. 2 下頁。

> **多項式內插誤差定理**：若 $x_0, x_1, \ldots, x_N$ 是 $\left[a, b\right]$ 中相異點，且 $f \in C^{N+1}\left[a, b\right]$，則對每個 $x \in \left[a, b\right]$，必存在 $\xi \in \left[a, b\right]$ 使得：
> $$
> f\left(x\right) = P_N\left(x\right) + \frac{f^{\left(N+1\right)}\left(\xi\right)}{\left(N+1\right)!}\left(x - x_0\right)\left(x - x_1\right)\cdots\left(x - x_N\right)
> $$

雖然真實函數 $f$ 與中間點 $\xi$ 皆未知（無法直接算出精確誤差值），但該公式揭示了誤差的三個關鍵影響因素：
1. **點數 $N$**：分母有 $\left(N+1\right)!$，通常量測點越多誤差越小；
2. **節點位置 $x_0, \ldots, x_N$**：節點分布會改變乘積項 $\prod_{i=0}^{N}\left(x - x_i\right)$；
3. **內插位置 $x$**：離量測點越近誤差越小，越遠則越大。

#### 分段線性內插（Piecewise Linear Interpolation）的誤差階數

[▶ 11:26](https://youtu.be/nkLOb511ScI?t=686) 在相鄰兩點 $\left[x_i, x_{i+1}\right]$ 間使用一次多項式 $P_1\left(x\right)$（$N = 1$）：

$$
\text{Lagrange error} = \left|\frac{f''\left(\xi\right)}{2!}\left(x - x_i\right)\left(x - x_{i+1}\right)\right| \le \frac{\max\left|f''\right|}{2} \cdot \max_{x_i \le x \le x_{i+1}} \left|\left(x - x_i\right)\left(x - x_{i+1}\right)\right|
$$

二次函數 $\left|\left(x - x_i\right)\left(x - x_{i+1}\right)\right|$ 在區間中點 $x = \dfrac{x_i + x_{i+1}}{2}$ 達到最大值 $\dfrac{\left(x_{i+1} - x_i\right)^2}{4}$，故：

$$
\text{Lagrange error} \le \frac{\max\left|f''\right|}{2} \cdot \frac{\left(x_{i+1} - x_i\right)^2}{4} \sim O\left(\Delta x^2\right)
$$

因此分段線性內插是**二階精度（2nd-order accuracy）**的方法——將點距 $\Delta x$ 減半，誤差可降至原本的 $\dfrac{1}{4}$。

---

## 3. 量測點選取策略：等距節點 vs Chebyshev 節點

[▶ 13:32](https://youtu.be/nkLOb511ScI?t=812)

對應講義 `3_講義_CH3 Interpolation.pdf` pp. 3–4。若做實驗時我們有自由度決定要在哪些位置 $x_i$ 取點，如何選擇節點能把誤差因子 $\left|\prod_{i=0}^{N}\left(x - x_i\right)\right|$ 壓到最小？

透過線性變數變換，可不失一般性地將任意區間 $\left[a, b\right]$ 映射至標準區間 $\left[-1, 1\right]$，比較兩種常見取點法：

1. **等間隔節點（Uniformly spaced nodes）**：
   $$
   x_{k+1} - x_k = \text{constant}, \qquad x_k = \frac{2k}{N} - 1, \quad k = 0, 1, \ldots, N
   $$
2. **Chebyshev 節點（Chebyshev nodes）**：取第 $\left(N+1\right)$ 階 **Chebyshev 多項式（Chebyshev polynomial）**的 $N + 1$ 個實根：
   $$
   T_{N+1}\left(x\right) \equiv \cos\!\left(\left(N+1\right)\cos^{-1} x\right)
   $$
   - **為何看起來像三角函數卻是多項式？** 令 $\theta = \cos^{-1} x$（即 $\cos\theta = x$），利用三角倍角公式可將 $\cos\left(\left(N+1\right)\theta\right)$ 展開為 $\cos\theta$ 的 $\left(N+1\right)$ 次多項式，亦即 $x$ 的 $\left(N+1\right)$ 次多項式。
   - **求所有實根**：令 $\cos\!\left(\left(N+1\right)\cos^{-1} x_k\right) = 0$，角度須為 $\dfrac{\pi}{2}$ 的奇數倍：
     $$
     \left(N+1\right)\cos^{-1} x_k = \frac{\pi}{2} + k\pi \implies x_k = \cos\!\left(\frac{\left(2k + 1\right)\pi}{2\left(N + 1\right)}\right), \quad k = 0, 1, \ldots, N
     $$
   - **分布幾何特徵**（以講義 p. 3 的 $T_{20}\left(x\right)$ 為例）：振幅固定在 $\left[-1, 1\right]$ 間震盪，**靠近兩端點 $\pm 1$ 處零點較密、中間 $x \approx 0$ 處較疏**。

### 極小化最大誤差性質（Minimax Property）

[▶ 19:10](https://youtu.be/nkLOb511ScI?t=1150) 數學家證明，在 $\left[-1, 1\right]$ 上所有可能的節點選法中，**Chebyshev 節點**能使連乘項的最大絕對值達到全域最小，且最小值精確等於 $2^{-N}$：

$$
\min_{\text{all sets of nodes}} \left\{\max_{-1 \le x \le 1} \left|\prod_{i=0}^{N}\left(x - x_i\right)\right|\right\} = 2^{-N}
$$

**等距節點 vs Chebyshev 節點的直覺對比**（講義 p. 4，$N = 10$）：
- **等距節點（實線）**：區間中央誤差較小，但靠近左右邊界 $\pm 1$ 時因離多數節點距離偏遠，乘積項劇烈飆升（圖中峰值超過 $0.010$）。
- **Chebyshev 節點（點虛線）**：透過「邊界加密、中央略疏」的權衡，讓連乘項在整個 $\left[-1, 1\right]$ 上以固定振幅震盪，峰值均勻壓低至 $2^{-10} \approx 0.000977$，遠小於等距節點的最大誤差。

---

## 4. Newton 形式內插多項式與均差表

[▶ 23:51](https://youtu.be/nkLOb511ScI?t=1431)

對應講義 `3_講義_CH3 Interpolation.pdf` pp. 4–7。這是求取同一唯一 $N$ 次多項式 $P_N\left(x\right)$ 的第二種高速方法——**Newton 形式（Newton form）**。

### 4.1 巢狀乘法（Nested Multiplication）與 $O\left(N\right)$ 求值

將 $N$ 次多項式改寫為以量測點為基底的展開式：

$$
P_N\left(x\right) = \sum_{k=0}^{N} \left\{a_k \prod_{i=0}^{k-1} \left(x - x_i\right)\right\} = a_0 + a_1\left(x - x_0\right) + a_2\left(x - x_0\right)\left(x - x_1\right) + \cdots + a_N\left(x - x_0\right)\cdots\left(x - x_{N-1}\right)
$$

（規定 $k = 0$ 時空連乘為 $1$。）由外往內依序提出公因式 $\left(x - x_0\right)$、$\left(x - x_1\right)$、…、$\left(x - x_{N-2}\right)$，即可化為**巢狀乘法（nested multiplication）**結構（講義 p. 5）：

$$
P_N\left(x\right) = a_0 + \left(x - x_0\right)\Big\{a_1 + \left(x - x_1\right)\Big[a_2 + \cdots + \left(x - x_{N-2}\right)\big(a_{N-1} + \left(x - x_{N-1}\right) a_N\big)\cdots\Big]\Big\}
$$

**求值演算法（STEP 2）**：一旦算出所有係數 $a_0, a_1, \ldots, a_N$，欲求任意 $x^*$ 處的內插值 $P_N\left(x^*\right)$，只需由最內層往外迭代 $N$ 次：

1. 令 $b_N = a_N$；
2. 依序計算 $b_k = a_k + b_{k+1}\left(x^* - x_k\right)$，對 $k = N - 1, N - 2, \ldots, 1, 0$；
3. 最終結果即為 $P_N\left(x^*\right) = b_0$。

每步僅需 $1$ 次減法、$1$ 次乘法與 $1$ 次加法（總計 $N$ 次乘法），速度極快且減少捨入誤差。

### 4.2 Newton 均差（Divided Difference）定義與係數推導

[▶ 28:57](https://youtu.be/nkLOb511ScI?t=1737) 對應講義 pp. 6–7。如何求係數 $a_0, \ldots, a_N$（STEP 1）？先定義 **Newton 均差（Newton's divided difference）**（以中括號 `f[...]` 區別於一般函數記號）：

- **1 點（講義口頭稱一階）均差**：
  $$
  f\left[x_i\right] \equiv y_i
  $$
- **2 點（二階）均差**：
  $$
  f\left[x_i, x_{i+1}\right] \equiv \frac{f\left[x_{i+1}\right] - f\left[x_i\right]}{x_{i+1} - x_i}
  $$
- **3 點（三階）均差**：
  $$
  f\left[x_i, x_{i+1}, x_{i+2}\right] \equiv \frac{f\left[x_{i+1}, x_{i+2}\right] - f\left[x_i, x_{i+1}\right]}{x_{i+2} - x_i}
  $$
- **一般遞迴定義（$k + 1$ 點）**：分子為扣掉頭點與扣掉尾點之兩組 $k$ 點均差之差，分母為兩組不共同點 $x_{i+k}$ 與 $x_i$ 之差：
  $$
  f\left[x_i, x_{i+1}, \ldots, x_{i+k}\right] \equiv \frac{f\left[x_{i+1}, \ldots, x_{i+k}\right] - f\left[x_i, x_{i+1}, \ldots, x_{i+k-1}\right]}{x_{i+k} - x_i}
  $$

#### 逐步代入求係數 $a_k$（講義 p. 6 下頁）

1. 代入 $x = x_0$（自第二項起皆含 $\left(x - x_0\right)$ 故歸零）：
   $$
   P_N\left(x_0\right) = a_0 = y_0 = f\left[x_0\right]
   $$
2. 代入 $x = x_1$（自第三項起皆含 $\left(x - x_1\right)$ 故歸零）：
   $$
   P_N\left(x_1\right) = a_0 + a_1\left(x_1 - x_0\right) = y_1 = f\left[x_1\right] \implies a_1 = \frac{f\left[x_1\right] - f\left[x_0\right]}{x_1 - x_0} = f\left[x_0, x_1\right]
   $$
3. 代入 $x = x_2$（自第四項起皆歸零）：
   $$
   P_N\left(x_2\right) = f\left[x_0\right] + f\left[x_0, x_1\right]\left(x_2 - x_0\right) + a_2\left(x_2 - x_0\right)\left(x_2 - x_1\right) = f\left[x_2\right]
   $$
   移項並同除以 $\left(x_2 - x_0\right)$ 再除以 $\left(x_2 - x_1\right)$：
   $$
   a_2\left(x_2 - x_1\right) = \frac{f\left[x_2\right] - f\left[x_0\right]}{x_2 - x_0} - f\left[x_0, x_1\right] = f\left[x_0, x_2\right] - f\left[x_0, x_1\right]
   $$
   $$
   a_2 = \frac{f\left[x_0, x_2\right] - f\left[x_0, x_1\right]}{x_2 - x_1} = f\left[x_0, x_1, x_2\right]
   $$
4. 歸納可得一般公式：
   $$
   a_k = f\left[x_0, x_1, \ldots, x_k\right], \qquad k = 0, 1, \ldots, N
   $$

#### 均差表計算階層（以 4 個點為例，講義 p. 7）

[▶ 37:11](https://youtu.be/nkLOb511ScI?t=2231) 只需以兩層迴圈（外層逐欄往右、內層逐列往下）填完下表，**最上緣對角線**即為所有係數 $a_0, a_1, a_2, a_3$：

$$
\begin{array}{llll}
f\left[x_0\right] \equiv y_0 = \mathbf{a_0} & & & \\
f\left[x_1\right] \equiv y_1 & f\left[x_0, x_1\right] = \mathbf{a_1} & & \\
f\left[x_2\right] \equiv y_2 & f\left[x_1, x_2\right] & f\left[x_0, x_1, x_2\right] = \mathbf{a_2} & \\
f\left[x_3\right] \equiv y_3 & f\left[x_2, x_3\right] & f\left[x_1, x_2, x_3\right] & f\left[x_0, x_1, x_2, x_3\right] = \mathbf{a_3}
\end{array}
$$

---

## 5. 三次樣條內插（Cubic Spline Interpolation）

[▶ 39:17](https://youtu.be/nkLOb511ScI?t=2357)

對應講義 `3_講義_CH3 Interpolation.pdf` pp. 7–14。

### 5.1 高階多項式震盪與分段 $C^2$ 設計目標

當量測點數增加時（例如 6 個點決定 5 階多項式），單一高階多項式本身是 $C^\infty$（無窮次可微）的極度光滑函數，為了強行以極光滑的方式一次穿過所有點，它往往會在點與點之間**劇烈震盪（oscillating nature）**，與真實平滑趨勢完全背離。

解決之道是改採**分段多項式近似（piecewise polynomial approximation）**：
- **分段線性（1 次）**：每段僅 $2$ 個自由度，雖不震盪但僅達 $C^0$ 連續，在節點處一階導數（斜率）不連續，曲線呈折線。
- **分段三次（Cubic Spline）**：每段三次多項式有 **$4$ 個自由度**（比直線多出 $2$ 個），正好用來在每個內部節點同時保證**函數連續（$C^0$）、一階導數／斜率連續（$C^1$）、二階導數／曲率連續（$C^2$）**。肉眼完全看不出高階導數的不連續，視覺上極為平滑。

### 5.2 自由度計算與三對角線性系統完整推導

[▶ 44:57](https://youtu.be/nkLOb511ScI?t=2697) 對應講義 pp. 8–11。

設 $a = x_0 < x_1 < \cdots < x_N = b$ 共 $N + 1$ 個點，切割出 $N$ 個子區間 $\left[x_k, x_{k+1}\right]$（$k = 0, 1, \ldots, N - 1$），記區間寬度 $h_k \equiv x_{k+1} - x_k$（不要求等距）。在每段上定義一個三次多項式 $S_k\left(x\right)$：

1. **自由度**：$N$ 段三次多項式 $\implies \mathbf{4N}$ 個未知係數。
2. **限制條件**：
   - $C^0$（每段過左右兩端點）：$S_k\left(x_k\right) = y_k$ 且 $S_k\left(x_{k+1}\right) = y_{k+1}$（$k = 0, \ldots, N-1$）$\implies \mathbf{2N}$ 個。
   - $C^1$（內部節點斜率連續）：$S_k'\left(x_{k+1}\right) = S_{k+1}'\left(x_{k+1}\right)$（$k = 0, \ldots, N-2$）$\implies \mathbf{N - 1}$ 個。
   - $C^2$（內部節點曲率連續）：$S_k''\left(x_{k+1}\right) = S_{k+1}''\left(x_{k+1}\right)$（$k = 0, \ldots, N-2$）$\implies \mathbf{N - 1}$ 個。
   - 總限制條件數 $= 2N + \left(N - 1\right) + \left(N - 1\right) = \mathbf{4N - 2}$ 個。
3. **結論**：不論點數 $N$ 多大，自由度永遠不多不少比限制條件**多出 $2$ 個**（須由兩端點的邊界條件決定）。

#### 係數表示與四組方程式（講義 pp. 9–10）

[▶ 52:08](https://youtu.be/nkLOb511ScI?t=3128) 以每段左端點 $x_k$ 為參考點寫出 $S_k\left(x\right)$ 及其一、二階導數（$k = 0, 1, \ldots, N - 1$）：

$$
\begin{aligned}
S_k\left(x\right) &= a_k + b_k\left(x - x_k\right) + c_k\left(x - x_k\right)^2 + d_k\left(x - x_k\right)^3 \\
S_k'\left(x\right) &= b_k + 2 c_k\left(x - x_k\right) + 3 d_k\left(x - x_k\right)^2 \\
S_k''\left(x\right) &= 2 c_k + 6 d_k\left(x - x_k\right)
\end{aligned}
$$

套用 $C^0, C^1, C^2$ 條件得四組方程式：

$$
\begin{aligned}
\text{(i)}\quad & a_k = y_k, && k = 0, 1, \ldots, N - 1 \\
\text{(ii)}\quad & a_k + b_k h_k + c_k h_k^2 + d_k h_k^3 = y_{k+1}, && k = 0, 1, \ldots, N - 1 \\
\text{(iii)}\quad & b_k + 2 c_k h_k + 3 d_k h_k^2 = b_{k+1}, && k = 0, 1, \ldots, N - 2 \\
\text{(iv)}\quad & 2 c_k + 6 d_k h_k = 2 c_{k+1}, && k = 0, 1, \ldots, N - 2
\end{aligned}
$$

#### 消元推導（化為僅含 $c_k$ 的三對角線性系統）

[▶ 55:46](https://youtu.be/nkLOb511ScI?t=3346) 為使 $k = N - 1$ 也能統一寫入，額外定義右端點輔助量（講義 p. 11）：

$$
a_N \equiv S_{N-1}\left(x_N\right) = y_N = a_{N-1} + b_{N-1} h_{N-1} + c_{N-1} h_{N-1}^2 + d_{N-1} h_{N-1}^3
$$
$$
2 c_N \equiv S_{N-1}''\left(x_N\right) = 2 c_{N-1} + 6 d_{N-1} h_{N-1}
$$

依序消去 $d_k$ 與 $b_k$（講義 p. 10 簡記為 (v) $d_k = d_k\left(\vec{c}\right)$、(vi) $b_k = b_k\left(\vec{a}, \vec{c}\right)$；以下寫出完整代數步驟）：

1. **由 (iv) 解 $d_k$**（式 (v)）：
   $$
   d_k = \frac{c_{k+1} - c_k}{3 h_k}, \qquad k = 0, 1, \ldots, N - 1
   $$
2. **將 (v) 代入 (ii) 解 $b_k$**（式 (vi)，且以 $y_{k+1} = a_{k+1}$ 代換）：
   $$
   a_{k+1} = a_k + b_k h_k + c_k h_k^2 + \frac{c_{k+1} - c_k}{3} h_k^2 = a_k + b_k h_k + \frac{h_k^2}{3}\left(2 c_k + c_{k+1}\right)
   $$
   $$
   \implies b_k = \frac{a_{k+1} - a_k}{h_k} - \frac{h_k}{3}\left(2 c_k + c_{k+1}\right), \qquad k = 0, 1, \ldots, N - 1
   $$
3. **將 (v)、(vi) 代入 (iii)**（將 (iii) 指標左移一格改寫為 $b_{k-1} + 2 c_{k-1} h_{k-1} + 3 d_{k-1} h_{k-1}^2 = b_k$，對 $k = 1, \ldots, N - 1$）：
   $$
   \left[\frac{a_k - a_{k-1}}{h_{k-1}} - \frac{h_{k-1}}{3}\left(2 c_{k-1} + c_k\right)\right] + 2 c_{k-1} h_{k-1} + \left(c_k - c_{k-1}\right) h_{k-1} = \frac{a_{k+1} - a_k}{h_k} - \frac{h_k}{3}\left(2 c_k + c_{k+1}\right)
   $$
   左邊合併得 $\dfrac{a_k - a_{k-1}}{h_{k-1}} + \dfrac{h_{k-1}}{3}\left(c_{k-1} + 2 c_k\right)$，移項並同乘以 $3$，即得講義 p. 11 核心方程：
   $$
   h_{k-1} c_{k-1} + 2\left(h_{k-1} + h_k\right) c_k + h_k c_{k+1} = \frac{3}{h_k}\left(a_{k+1} - a_k\right) - \frac{3}{h_{k-1}}\left(a_k - a_{k-1}\right), \qquad k = 1, 2, \ldots, N - 1
   $$

這組方程共有 $N - 1$ 道式子、$N + 1$ 個未知數 $\left\{c_k\right\}_{k=0}^{N}$；補上 2 道邊界條件即可唯一解出全部 $c_k$，再代回 (v)、(vi) 即得全部 $d_k$ 與 $b_k$。

### 5.3 三對角矩陣形式、求值步驟與四階精度定理

[▶ 1:01:54](https://youtu.be/nkLOb511ScI?t=3714) 對應講義 pp. 11–13。記右端已知向量 $r_k \equiv \dfrac{3}{h_k}\left(a_{k+1} - a_k\right) - \dfrac{3}{h_{k-1}}\left(a_k - a_{k-1}\right)$。由於每條方程式只牽涉相鄰三個未知數 $c_{k-1}, c_k, c_{k+1}$，寫成矩陣形式必定是**三對角矩陣（tridiagonal matrix）**（僅主對角線與上下各一條副對角線非零，用高斯消去法極易求解）：

- **自然／自由樣條（Natural / Free Spline）**：令兩端曲率為零 $S_0''\left(x_0\right) = S_{N-1}''\left(x_N\right) = 0 \iff c_0 = 0,\; c_N = 0$（講義 p. 11）：
  $$
  \begin{pmatrix}
  1 & 0 & 0 & \cdots & 0 \\
  h_0 & 2\left(h_0 + h_1\right) & h_1 & \cdots & 0 \\
  0 & h_1 & 2\left(h_1 + h_2\right) & \ddots & \vdots \\
  \vdots & \ddots & \ddots & \ddots & h_{N-1} \\
  0 & \cdots & 0 & 0 & 1
  \end{pmatrix}
  \begin{pmatrix} c_0 \\ c_1 \\ c_2 \\ \vdots \\ c_N \end{pmatrix}
  =
  \begin{pmatrix} 0 \\ r_1 \\ r_2 \\ \vdots \\ 0 \end{pmatrix}
  $$
  （材料力學直覺：樑 beam 端點二次微分為 $0$ 代表彎矩／應力為 $0$，即懸空自由端。）

- **固定斜率樣條（Clamped Spline）**：給定兩端斜率 $S_0'\left(x_0\right) = f'\left(x_0\right)$ 與 $S_{N-1}'\left(x_N\right) = f'\left(x_N\right)$（講義 p. 12）。將式 (v)、(vi) 代入邊界條件整理得首尾兩列：
  $$
  \begin{cases}
  -\dfrac{2 h_0}{3} c_0 - \dfrac{h_0}{3} c_1 = f'\left(x_0\right) - \dfrac{a_1 - a_0}{h_0} \equiv r_0 \\[8pt]
  \dfrac{h_{N-1}}{3} c_{N-1} + \dfrac{2 h_{N-1}}{3} c_N = f'\left(x_N\right) - \dfrac{a_N - a_{N-1}}{h_{N-1}} \equiv r_N
  \end{cases}
  $$
  > 註：講義 p. 12 矩陣僅換掉第一列與最後一列，依然是**三對角矩陣**。

#### 內插求值與四階誤差界（講義 p. 13）

[▶ 1:04:30](https://youtu.be/nkLOb511ScI?t=3870) 欲求 $f\left(x^*\right)$：先定位 $x^* \in \left[x_k, x_{k+1}\right]$，再代入該段多項式 $S_k\left(x^*\right)$ 即可。

> **三次樣條誤差定理**：若 $f \in C^4\left[a, b\right]$ 且 $\max_{a \le x \le b} \left|f^{\left(4\right)}\left(x\right)\right| = M$，則唯一 Clamped Cubic Spline 滿足：
> $$
> \max_{a \le x \le b} \left|f\left(x\right) - S\left(x\right)\right| \le \frac{5M}{384} \cdot \max_{0 \le j \le N-1} \left(x_{j+1} - x_j\right)^4
> $$
> **Natural Spline 同為四階精度（4th order）**。亦即點距減半，誤差降至 $\dfrac{1}{16}$，遠勝線性內插的二階精度。

### 5.4 五種樣條邊界條件

[▶ 1:06:02](https://youtu.be/nkLOb511ScI?t=3962) 對應講義 pp. 13–14。決定多出 2 個自由度的五種常見做法：

1. **Natural spline**：$S_0''\left(x_0\right) = S_{N-1}''\left(x_N\right) = 0$。此選擇可使曲率平方積分 $\displaystyle\int_a^b \left[S''\left(x\right)\right]^2 dx$ 最小化（曲線總彎曲程度最平滑）。
2. **Clamped spline**：已知兩端點的導數資訊——不限於一階斜率 $f'$，若已知曲率 $f''$ 或三階導數 $f'''$ 亦可直接施加。
3. **Parabolic runout**：令首尾兩段在各自兩端點曲率相等：
   $$
   S_0''\left(x_0\right) = S_0''\left(x_1\right), \qquad S_{N-1}''\left(x_N\right) = S_{N-1}''\left(x_{N-1}\right)
   $$
   等價於 $S_0'''\left(x_0\right) = S_{N-1}'''\left(x_N\right) = 0$，使兩端退化為拋物線（parabolic ending curves）。
4. **以最外側四點配適三次多項式估算三階導數**：過最左四點 $\left(x_0, x_1, x_2, x_3\right)$ 求唯一三次多項式 $C\left(x\right)$，以其三階導數 $C'''\left(x_0\right)$ 近似 $f'''\left(x_0\right)$，並以差分式近似樣條三階導數（右端同理）：
   $$
   f'''\left(x_0\right) \approx C'''\left(x_0\right) \approx \frac{S_0''\left(x_1\right) - S_0''\left(x_0\right)}{h_0}, \qquad f'''\left(x_N\right) \approx C'''\left(x_N\right) \approx \frac{S_{N-1}''\left(x_N\right) - S_{N-1}''\left(x_{N-1}\right)}{h_{N-1}}
   $$
5. **週期性邊界條件（Periodic boundary condition）**：若已知 $f$ 為週期函數，則左右端點函數值與一、二階導數皆相等：
   $$
   S_0\left(x_0\right) = S_{N-1}\left(x_N\right), \qquad S_0'\left(x_0\right) = S_{N-1}'\left(x_N\right), \qquad S_0''\left(x_0\right) = S_{N-1}''\left(x_N\right)
   $$
   從中取兩個獨立導數條件即可補足 $2$ 個自由度（函數值相等已含於資料中）。

---

## 6. 張力樣條內插（Tension Spline Interpolation）

[▶ 1:10:11](https://youtu.be/nkLOb511ScI?t=4211)

對應講義 `3_講義_CH3 Interpolation.pdf` pp. 14–15。

**延伸動機**：分段內插每段不一定要選三次多項式（例如作業還會練習有理函數 rational spline）。**張力樣條（tension spline）**同樣在每段 $\left[x_k, x_{k+1}\right]$ 上要求 $C^0, C^1, C^2$ 連續，但改取以下四階常微分方程式的解（給定張力常數 $\tau$）：

$$
S_k^{\left(iv\right)} - \tau^2 S_k'' = 0
$$

- **通解結構**：令 $S_k\left(x\right) = e^{\lambda x}$，特徵方程式 $\lambda^4 - \tau^2 \lambda^2 = 0 \implies \lambda = 0, 0, \pm\tau$（含 $0$ 為二重根）。因此通解為**線性函數**與**指數／雙曲函數（$\sinh, \cosh$）**的線性組合，同樣具有 **$4$ 個積分常數（4 個自由度）**。
- **兩個極限特例**（[▶ 1:14:49](https://youtu.be/nkLOb511ScI?t=4489)）：
  - $\tau = 0 \implies S_k^{\left(iv\right)} = 0 \implies$ 退化回三次多項式，即 **Cubic Spline 為 Tension Spline 的特例**！
  - $\tau \to \infty \implies$ 第二項主導，近似 $S_k'' = 0 \implies$ **極接近分段線性內插**（消弭過衝震盪），但因仍解四階 ODE 具備 4 個自由度，在節點處**依然維持 $C^2$ 連續**！

### 閉合形式與三對角系統（講義 p. 15）

[▶ 1:16:52](https://youtu.be/nkLOb511ScI?t=4612) **求解技巧**：先設各節點處共同的未知二階導數值（曲率）為 $z_k \equiv S''\left(x_k\right)$（$k = 0, 1, \ldots, N$），對每段 $\left[x_k, x_{k+1}\right]$ 施加 $C^0$（過 $y_k, y_{k+1}$）與 $C^2$（兩端曲率等於 $z_k, z_{k+1}$）四個條件，即可自動保證 $C^2$ 連續並解出 4 個積分常數：

$$
S_k\left(x\right) = \frac{z_k \sinh\!\left[\tau\left(x_{k+1} - x\right)\right] + z_{k+1}\sinh\!\left[\tau\left(x - x_k\right)\right]}{\tau^2 \sinh\!\left(\tau h_k\right)} + \left(y_k - \frac{z_k}{\tau^2}\right)\frac{x_{k+1} - x}{h_k} + \left(y_{k+1} - \frac{z_{k+1}}{\tau^2}\right)\frac{x - x_k}{h_k}
$$

最後再強制要求 $C^1$ 連續（$S_k'\left(x_{k+1}\right) = S_{k+1}'\left(x_{k+1}\right)$），整理可得關於未知曲率 $\left\{z_k\right\}_{k=0}^{N}$ 的 **$N - 1$ 道三對角聯立方程式**（$k = 1, 2, \ldots, N - 1$）：

$$
\alpha_{k-1} z_{k-1} + \left(\beta_{k-1} + \beta_k\right) z_k + \alpha_k z_{k+1} = \gamma_k - \gamma_{k-1}
$$

其中係數為：

$$
\alpha_k = \frac{1}{h_k} - \frac{\tau}{\sinh\!\left(\tau h_k\right)}, \qquad \beta_k = \frac{\tau\cosh\!\left(\tau h_k\right)}{\sinh\!\left(\tau h_k\right)} - \frac{1}{h_k}, \qquad \gamma_k = \frac{\tau^2\left(y_{k+1} - y_k\right)}{h_k}
$$

同樣尚缺 $2$ 個自由度，補上兩端邊界條件（例如 Natural Spline：$z_0 = z_N = 0$）即構成完整可解的**三對角矩陣系統**。

---

## 7. 二維內插法（Two-Dimensional Interpolations）

[▶ 1:23:04](https://youtu.be/nkLOb511ScI?t=4984)

對應講義 `3_講義_CH3 Interpolation.pdf` pp. 16–19。高維度內插概念可由一維自然延伸，課堂以二維空間 $\left(x, y\right)$ 分兩種點集分布介紹：

### 7.1 規則笛卡兒網格：兩層一維內插

[▶ 1:24:35](https://youtu.be/nkLOb511ScI?t=5075) 對應講義 p. 16。若量測點構成規則的**笛卡兒網格（Cartesian Product and Grid）**：水平方向 $M + 1$ 點 $x_i$、垂直方向 $N + 1$ 點 $y_j$，已知網格點函數值 $f_{ij} = f\left(x_i, y_j\right)$（$0 \le i \le M,\; 0 \le j \le N$）。

**解法：兩層一維內插（two-layer 1D interpolations）**——例如先沿水平線做多次一維內插求得目標垂直線上所有交點值，再沿該垂直線做一次一維內插求目標點；先垂直再水平答案完全相同。

以 Lagrange 多項式推導驗證順序無關性：
- 固定 $y$ 沿 $x$ 內插：$f\left(x, y\right) \approx \sum_{i=0}^{M} f\left(x_i, y\right) L_{M,i}\left(x\right)$；
- 固定 $x = x_i$ 沿 $y$ 內插：$f\left(x_i, y\right) \approx \sum_{j=0}^{N} f\left(x_i, y_j\right) L_{N,j}\left(y\right) = \sum_{j=0}^{N} f_{ij} L_{N,j}\left(y\right)$；
- 合併兩式得雙重求和（交換 $i, j$ 求和順序結果相同）：
  $$
  f\left(x, y\right) \approx \sum_{i=0}^{M} \sum_{j=0}^{N} f_{ij} \cdot L_{N,j}\left(y\right) L_{M,i}\left(x\right)
  $$

### 7.2 不規則點集：二元多項式 $\Pi_m\left(\mathbb{R}^2\right)$ 與非奇異性限制

[▶ 1:31:19](https://youtu.be/nkLOb511ScI?t=5479) 對應講義 pp. 17–18。若 $N + 1$ 個量測點 $\left(x_k, y_k\right)$ 不規則分布在平面上，定義所有實係數、總次數不超過 $m$ 的二元多項式集合 $\Pi_m\left(\mathbb{R}^2\right)$：

$$
P_m\left(x, y\right) = \sum_{0 \le r + s \le m} C_{rs}\, x^r y^s
$$

- **自由度（係數個數）**：依 $s = m, m-1, \ldots, 0$ 對應的 $r$ 選擇數相加，得等差級數和：
  $$
  \text{DOF} = 1 + 2 + 3 + \cdots + \left(m + 1\right) = \frac{\left(m + 1\right)\left(m + 2\right)}{2}
  $$
- 唯有當量測點數 $N + 1 = \dfrac{\left(m + 1\right)\left(m + 2\right)}{2}$ 時，才可能配出唯一二元 $m$ 次多項式：
  - **$m = 1$（$N + 1 = 3$ 點）**：$P_1\left(x, y\right) = C_{00} + C_{10} x + C_{01} y$，解 $3 \times 3$ 矩陣方程（【口頭】廣泛用於**有限元素法 FEM** 的三角形網格元素內插，CH9 會再提及）。
  - **$m = 2$（$N + 1 = 6$ 點）**：$P_2\left(x, y\right) = C_{00} + C_{10} x + C_{01} y + C_{20} x^2 + C_{11} x y + C_{02} y^2$，解 $6 \times 6$ 矩陣方程。
- **二維與一維的關鍵差異（Matrix invertible? Not always!）**：即使點數剛好吻合，一維相異點保證唯一多項式存在，但二維座標組成的矩陣**未必可逆**（可能為奇異矩陣 singular，行列式為 $0$）；量測點的幾何位置必須使係數矩陣 non-singular 才有唯一解。

> 【講義補充】講義 p. 18 列出幾何充分條件定理（課堂未展開細讀）：若 $\left(m+1\right)\left(m+2\right)/2$ 個節點分別落在 $m+1$ 條直線 $L_0, L_1, \ldots, L_m$ 上，且每條直線 $L_i$ 恰好包含 $i + 1$ 個節點，則對任意資料皆存在唯一的 $\Pi_m\left(\mathbb{R}^2\right)$ 內插多項式。

### 7.3 Shepard 內插法（廣義二維 Lagrange 基底）

[▶ 1:38:34](https://youtu.be/nkLOb511ScI?t=5914) 對應講義 pp. 18–19。為了擺脫二元多項式對不規則點幾何排列的限制，**Shepard 內插法（Shepard interpolation method）**將點記為 $P = \left(x, y\right),\, Q \in \mathbb{R}^2$，選取一個滿足以下充要條件的實值函數 $\Phi\left(P, Q\right)$：

$$
\Phi\left(P, Q\right) = 0 \iff P = Q
$$

例如最常用的歐氏距離平方：

$$
\Phi\left(P, Q\right) \equiv \left|P - Q\right|^2 = \left(x_p - x_q\right)^2 + \left(y_p - y_q\right)^2
$$

仿照一維 Lagrange 構造**二維 Lagrange 內插基底函數**（不一定是多項式）：

$$
L_{N,i}\left(P\right) \equiv \prod_{\substack{k=0 \\ k \neq i}}^{N} \frac{\Phi\left(P, P_k\right)}{\Phi\left(P_i, P_k\right)}
$$

- **性質驗證**：當 $P = P_j$ 時，若 $j = i$ 則分子分母完全相同得 $1$；若 $j \neq i$ 則分子連乘中必含 $\Phi\left(P_j, P_j\right) = 0$ 而得 $0$，故 $L_{N,i}\left(P_j\right) = \delta_{ij}$。
- **合成二維內插函數**：
  $$
  P\left(x, y\right) = \sum_{i=0}^{N} f_i \cdot L_{N,i}\left(x, y\right) \implies P\left(x_j, y_j\right) = \sum_{i=0}^{N} f_i \cdot \delta_{ij} = f_j
  $$
  自動保證通過所有不規則分布的 $N + 1$ 個量測點，無須求解矩陣亦無奇異矩陣風險。

（講義 p. 19 進階參考書：Kincaid & Cheney；Lancaster & Salkauskas, *Curve & Surface Fitting*, 1980。）

---

## 8. 一頁速查表

### 一維內插方法比較與核心公式

| 方法 | 核心公式／構造 | 連續性與精度 | 優缺點與關鍵一步 |
|---|---|---|---|
| **Lagrange 多項式** | $P_N\left(x\right) = \sum_{k=0}^{N} y_k \prod_{i \neq k} \dfrac{x - x_i}{x_k - x_i}$ | 全域 $C^\infty$；誤差 $\dfrac{f^{\left(N+1\right)}\left(\xi\right)}{\left(N+1\right)!}\prod_{i=0}^{N}\left(x-x_i\right)$ | 構造直觀（$L_{N,k}\left(x_j\right)=\delta_{jk}$），但高階易震盪、增點須全重算 |
| **分段線性內插** | 每段用 $P_1\left(x\right)$ 連接 | $C^0$（節點斜率不連續）；$O\left(\Delta x^2\right)$（二階） | $\max \left\lvert \left(x-x_i\right)\left(x-x_{i+1}\right)\right\rvert = \Delta x^2/4$ |
| **Chebyshev 節點** | $x_k = \cos\!\left(\dfrac{\left(2k+1\right)\pi}{2\left(N+1\right)}\right)$（$T_{N+1}$ 根） | 使 $\max_{\left[-1,1\right]}\left\lvert \prod\left(x-x_i\right)\right\rvert = 2^{-N}$ 最小 | 兩端密、中央疏，以等振幅壓抑邊界誤差暴衝 |
| **Newton 均差形式** | $a_k = f\left[x_0, \ldots, x_k\right]$；巢狀求值 $b_k = a_k + b_{k+1}\left(x^*-x_k\right)$ | 與 Lagrange 為同一唯一 $N$ 次多項式 | 兩層迴圈建均差表，求值僅 $N$ 次乘法 |
| **Cubic Spline** | 每段三次多項式，解 $h_{k-1}c_{k-1} + 2\left(h_{k-1}+h_k\right)c_k + h_k c_{k+1} = r_k$ | $C^2$ 連續；$O\left(h_{\max}^4\right)$（四階，$\le \dfrac{5M}{384}h_{\max}^4$） | 永遠多 2 自由度（Natural: $c_0=c_N=0$；Clamped 給端點導數）；三對角矩陣極快 |
| **Tension Spline** | 解 $S_k^{\left(iv\right)} - \tau^2 S_k'' = 0$，以 $z_k = S''\left(x_k\right)$ 解三對角方程 | $C^2$ 連續 | $\tau=0 \to$ Cubic Spline；$\tau\to\infty \to$ 趨近分段線性仍保 $C^2$ |

### 二維內插速查

| 情境 | 方法 | 核心公式／要點 |
|---|---|---|
| **規則笛卡兒網格** | 兩層一維內插 | $f\left(x,y\right) \approx \sum_{i=0}^{M}\sum_{j=0}^{N} f_{ij} L_{N,j}\left(y\right) L_{M,i}\left(x\right)$（先 $x$ 或先 $y$ 結果相同） |
| **不規則點集（多項式）** | 二元多項式 $\Pi_m\left(\mathbb{R}^2\right)$ | 需 $N+1 = \dfrac{\left(m+1\right)\left(m+2\right)}{2}$ 且係數矩陣 non-singular（$m=1$ 用於 FEM 三角元素） |
| **不規則點集（無限制）** | Shepard 內插法 | 選 $\Phi\left(P,Q\right)=0 \iff P=Q$（如 $\left\lvert P-Q\right\rvert^2$），$L_{N,i}\left(P\right)=\prod_{k\neq i}\dfrac{\Phi\left(P,P_k\right)}{\Phi\left(P_i,P_k\right)}$ |

---

## 9. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 三對角矩陣（Tridiagonal Matrix）與高斯消去法 | 第 04 集（CH4 Matrix Equation）線性聯立方程求解與稀疏／帶狀矩陣演算法 |
| Lagrange 多項式與誤差公式 | 第 05 集（CH6 Differentiation & Integration）對內插多項式微分／積分推導數值微分公式與 Newton-Cotes 數值積分（梯形法、Simpson 法） |
| Chebyshev 多項式與正交性 | 第 10–11 集（CH9 Approximation Theory）正交多項式逼近與函數最小平方法 |
| 二元一次多項式 $\Pi_1\left(\mathbb{R}^2\right)$ 與三角形元素 | 第 11 集（CH9 Approximation Theory II）有限元素法（FEM）介紹 |

---

## 附：本集一句話總結

> **高階全域多項式內插雖可透過 Lagrange、Newton 均差與 Chebyshev 節點優化計算與誤差，但點數多時仍易震盪；改採分段 $C^2$ 連續的三次樣條與張力樣條能以三對角線性系統穩定達成四階精度，並可進一步透過張量積或 Shepard 基底推廣至二維空間。**

---

*筆記依據黃美嬌教授「數值分析」（臺大 OCW 110S101）CH3 Interpolation 錄影逐字稿（whisper large-v3-turbo，1:45:02）與講義 `3_講義_CH3 Interpolation.pdf` 整理。*
