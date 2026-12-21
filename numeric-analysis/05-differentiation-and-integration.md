---
course: 數值分析（臺大開放式課程 110S101，機械工程學系 黃美嬌）
episode: 5
lecture: CH6 Differentiation & Integration
date: 未標註（NTU OCW 110S101）
video: https://youtu.be/nA7Job1TuOY
notes: 講義 `5_講義_CH6 Differentiation & Integration.pdf` pp. 1–21
---

# 第 5 集 · CH6 Differentiation & Integration：有限差分法、高斯積分、分段積分與 Richardson 外插法 [▶ 影片](https://youtu.be/nA7Job1TuOY)

← 上一集：[04](04-matrix-equation.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[06](06-ordinary-differential-equation-1.md) →

> **課程**：數值分析（Numerical Analysis），臺大開放式課程 110S101（機械工程學系）— 第 5 集
> **講者**：黃美嬌教授
> **來源**：YouTube 錄影逐字稿（2:14:59，whisper large-v3-turbo）＋ 講義 `5_講義_CH6 Differentiation & Integration.pdf` pp. 1–21
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「截斷誤差（truncation error）」聽成「tuncation alone／troncation L／transcation L／tuncation arrow」，「捨入誤差（rounding error）」聽成「Rounding L／Runding L／Rounding Arrow」，「泰勒級數」聽成「胎勒急速／太樂極數／tiler 急速」，「Lagrange」聽成「Log range／Lugrange」，「Legendre Polynomial」聽成「Legender／Lagenda／Lagender Polynomial」，「Chebyshev」聽成「trop-trop」，「Hermite」聽成「Hermit」，「spectral accuracy」聽成「spatial accuracy」，「Gaussian-Legendre quadrature method」聽成「高斯 legenda quadratual measure」，「Simpson's rule」聽成「Simpson Mason／Sibson／SimpleSense 法」，「梯形積分法」聽成「T 型積分法」，「Richardson」聽成「Richardson 外差法」，「奇數／偶數」聽成「基數／偶次」，「$\phi_N$」聽成「Vn／phn」，「$\xi$」聽成「casi」，「$\alpha$」聽成「AVA／ABA」，「公數（工程數學）」聽成「公數／公述」。以下正文一律依講義還原為正確術語與符號，不再逐處標註。

> 這一集為後續常微分與偏微分方程數值解鋪路，分為**數值微分**、**數值積分**與**加速後處理**三大塊：微分部分從 Lagrange 多項式求導與 Taylor 展開建立**有限差分法（finite difference）**（前差、後差、中差、四階格式、二階導數、任意階數與非等距網格的系統推導），並剖析截斷誤差與捨入誤差拉鋸形成的「微笑曲線」；積分部分推導能對 $\Pi_{2N-1}$ 精確成立且具**頻譜精度（spectral accuracy）**的**高斯—勒讓德積分法**與加權推廣，再比較**長方形（中點）法、梯形法、Simpson 法**及**二維規則／不規則區域積分**；最後介紹只靠單一低階公式搭配網格加密即可大幅拉升階數的 **Richardson 外插法**。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 數值微分：多項式近似求導法](#1-數值微分多項式近似求導法)
- [2. 有限差分法（Finite Difference Approximation）](#2-有限差分法finite-difference-approximation)
  - [2.1 一階導數：前差、後差、中差與四階中心差分](#21-一階導數前差後差中差與四階中心差分)
  - [2.2 二階導數中心差分](#22-二階導數中心差分)
  - [2.3 一般化系統推導：任意 $m$ 階導數與非等距網格](#23-一般化系統推導任意-m-階導數與非等距網格)
  - [2.4 截斷誤差 vs 捨入誤差：最佳步長 $h$ 的「微笑曲線」](#24-截斷誤差-vs-捨入誤差最佳步長-h-的微笑曲線)
- [3. 數值積分：全域多項式與高斯積分法](#3-數值積分全域多項式與高斯積分法)
  - [3.1 全域多項式積分與「最佳 $2N$ 自由度」定義](#31-全域多項式積分與最佳-2n-自由度定義)
  - [3.2 高斯—勒讓德積分法（Gaussian-Legendre Quadrature）推導](#32-高斯勒讓德積分法gaussian-legendre-quadrature推導)
  - [3.3 實作技巧：遞迴求 $L_N\left(x\right)$ 係數與高精度求根](#33-實作技巧遞迴求-l_nleftxright-係數與高精度求根)
  - [3.4 加權高斯積分法與頻譜精度（Spectral Accuracy）](#34-加權高斯積分法與頻譜精度spectral-accuracy)
- [4. 分段數值積分法（Piecewise Approaches）](#4-分段數值積分法piecewise-approaches)
  - [4.1 左／右端點矩形與長方形（中點）積分法（Rectangular Rule）](#41-左右端點矩形與長方形中點積分法rectangular-rule)
  - [4.2 梯形積分法（Trapezoidal Rule）](#42-梯形積分法trapezoidal-rule)
  - [4.3 Simpson 積分法（四階精度完整推導）](#43-simpson-積分法四階精度完整推導)
- [5. 多重積分（Multiple Integrals）](#5-多重積分multiple-integrals)
  - [5.1 規則長方形區域](#51-規則長方形區域)
  - [5.2 不規則區域](#52-不規則區域)
- [6. Richardson 外插法（Richardson's Extrapolation）](#6-richardson-外插法richardsons-extrapolation)
- [7. 一頁速查表](#7-一頁速查表)
- [8. 與後續集數的連結](#8-與後續集數的連結)
- [附：本集一句話總結](#附本集一句話總結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 講義（`5_講義_CH6 Differentiation & Integration.pdf`） |
|---|---|---|
| 數值微分問題設定與多項式求導法（含 3 點算例） | [▶ 00:00](https://youtu.be/nA7Job1TuOY?t=0) | pp. 1–2 |
| 有限差分法：一階導數（前差／後差／中差／四階）與二階導數 | [▶ 12:22](https://youtu.be/nA7Job1TuOY?t=742) | pp. 3–5 |
| 一般化系統推導（非等距網格、$m$ 階導數、$j+k+1-m$ 階數） | [▶ 26:46](https://youtu.be/nA7Job1TuOY?t=1606) | pp. 6–8 |
| 數值微分的截斷誤差 vs 捨入誤差（最佳 $h$） | [▶ 45:47](https://youtu.be/nA7Job1TuOY?t=2747) | p. 8 |
| 數值積分：全域多項式與 $2N$ 自由度最佳化（$\Pi_{2N-1}$） | [▶ 49:00](https://youtu.be/nA7Job1TuOY?t=2940) | pp. 9–10 |
| 高斯—勒讓德積分法推導與程式遞迴求根技巧 | [▶ 1:00:51](https://youtu.be/nA7Job1TuOY?t=3651) | pp. 11–14 |
| 加權高斯積分（Legendre / Chebyshev / Hermite）與頻譜精度 | [▶ 1:23:18](https://youtu.be/nA7Job1TuOY?t=4998) | pp. 14–15 |
| 分段積分：矩形／長方形（中點）法、梯形法、Simpson 法 | [▶ 1:30:06](https://youtu.be/nA7Job1TuOY?t=5406) | pp. 15–18 |
| 多重積分：規則長方形與不規則區域 | [▶ 1:54:25](https://youtu.be/nA7Job1TuOY?t=6865) | p. 19 |
| Richardson 外插法與階層加速表 | [▶ 2:03:49](https://youtu.be/nA7Job1TuOY?t=7429) | pp. 20–21 |

---

## 1. 數值微分：多項式近似求導法

[▶ 00:00](https://youtu.be/nA7Job1TuOY?t=0)

對應講義 `5_講義_CH6 Differentiation & Integration.pdf` pp. 1–2。

**問題設定**：已知 $f_i = f\left(x_i\right)$（$i = 0, 1, \ldots, N$），想求網格點上的導數近似值 $f'\left(x_i\right)$（或任意位置 $f'\left(x\right)$）。

### 透過 Lagrange 內插多項式微分

承接第 03 集，先以 $N$ 次 Lagrange 內插多項式附誤差項表示 $f\left(x\right)$：

$$
f\left(x\right) = \sum_{j=0}^{N} f_j L_{N,j}\left(x\right) + \frac{1}{\left(N+1\right)!} f^{\left(N+1\right)}\left(\xi\left(x\right)\right) \prod_{j=0}^{N}\left(x - x_j\right)
$$

對 $x$ 微分（注意中間點 $\xi = \xi\left(x\right)$ 與 $x$ 有關，因此誤差項微分須用乘積法則得兩項）：

$$
f'\left(x\right) = \sum_{j=0}^{N} f_j L'_{N,j}\left(x\right) + \frac{1}{\left(N+1\right)!}\frac{d}{dx}\left\{f^{\left(N+1\right)}\left(\xi\left(x\right)\right)\right\}\prod_{j=0}^{N}\left(x - x_j\right) + \frac{1}{\left(N+1\right)!} f^{\left(N+1\right)}\left(\xi\left(x\right)\right)\frac{d}{dx}\left\{\prod_{j=0}^{N}\left(x - x_j\right)\right\}
$$

**特別取在網格點 $x = x_k$ 時**：
- 第一個誤差項中 $\prod_{j=0}^{N}\left(x_k - x_j\right) = 0$（含 $j = k$ 因子），整項消去；
- 第二個誤差項對 $N+1$ 個括號逐一微分得 $N+1$ 項，代入 $x = x_k$ 後凡未微掉 $\left(x - x_k\right)$ 者皆歸零，僅剩微掉 $j = k$ 括號的那一項：

$$
f'\left(x_k\right) \approx \sum_{j=0}^{N} f_j L'_{N,j}\left(x_k\right), \qquad E_{\text{tr}}\left(x_k\right) = \frac{1}{\left(N+1\right)!} f^{\left(N+1\right)}\left(\xi\left(x_k\right)\right) \prod_{\substack{j=0 \\ j \neq k}}^{N}\left(x_k - x_j\right)
$$

其中 $E_{\text{tr}}$ 稱為**截斷誤差（truncation error）**。

### 三點等距範例（$N + 1 = 3$，講義 p. 2）

[▶ 06:14](https://youtu.be/nA7Job1TuOY?t=374) 取 $\left\{x_0, x_1, x_2\right\} = \left\{x_0, x_0 + h, x_0 + 2h\right\}$，寫出三個二次 Lagrange 基底多項式並求導：

$$
\begin{aligned}
L'_{N,0}\left(x\right) &= \frac{\left(x - x_1\right) + \left(x - x_2\right)}{2 h^2}, \\
L'_{N,1}\left(x\right) &= \frac{\left(x - x_0\right) + \left(x - x_2\right)}{-h^2}, \\
L'_{N,2}\left(x\right) &= \frac{\left(x - x_0\right) + \left(x - x_1\right)}{2 h^2}.
\end{aligned}
$$

- **在左端點 $x_0$**：
  $$
  f'\left(x_0\right) \approx f_0 \cdot \frac{-3h}{2 h^2} + f_1 \cdot \frac{-2h}{-h^2} + f_2 \cdot \frac{-h}{2 h^2} = \frac{1}{h}\left(-\frac{3}{2} f_0 + 2 f_1 - \frac{1}{2} f_2\right)
  $$
  $$
  E_{\text{tr}}\left(x_0\right) = \frac{1}{3!} f^{\left(3\right)}\left(\xi\left(x_0\right)\right)\left(-h\right)\left(-2h\right) = \frac{h^2}{3} f^{\left(3\right)}\left(\xi\left(x_0\right)\right) = O\left(h^2\right) \quad\text{（二階精度）}
  $$
- **在中點 $x_1$**：
  $$
  f'\left(x_1\right) \approx f_0 \cdot \frac{-h}{2 h^2} + f_1 \cdot \frac{0}{-h^2} + f_2 \cdot \frac{h}{2 h^2} = \frac{1}{2h}\left(f_2 - f_0\right)
  $$
  $$
  E_{\text{tr}}\left(x_1\right) = \frac{1}{3!} f^{\left(3\right)}\left(\xi\left(x_1\right)\right)\left(h\right)\left(-h\right) = -\frac{h^2}{6} f^{\left(3\right)}\left(\xi\left(x_1\right)\right) = O\left(h^2\right) \quad\text{（二階精度）}
  $$

這正是**有限差分公式（finite difference formula）**的雛形：僅以網格點函數值的線性組合搭配加減乘除，就能逼近任意階導數（且因量綱一致，一次微分除以 $h$、二次微分除以 $h^2$、$m$ 次微分除以 $h^m$）。

---

## 2. 有限差分法（Finite Difference Approximation）

[▶ 12:22](https://youtu.be/nA7Job1TuOY?t=742)

對應講義 `5_講義_CH6 Differentiation & Integration.pdf` pp. 3–8。

### 2.1 一階導數：前差、後差、中差與四階中心差分

在等距網格 $x_i = a + i h$（$h = \left(b - a\right)/N$）上，將鄰點 $f_{i+1}, f_{i-1}$ 對 $x_i$ 做 Taylor 展開：

$$
\begin{aligned}
\text{(a)}\quad f_{i+1} &= f_i + h f'\left(x_i\right) + \frac{1}{2} h^2 f''\left(x_i\right) + \frac{1}{6} h^3 f^{\left(3\right)}\left(x_i\right) + \frac{1}{24} h^4 f^{\left(4\right)}\left(x_i\right) + \cdots \\
\text{(b)}\quad f_{i-1} &= f_i - h f'\left(x_i\right) + \frac{1}{2} h^2 f''\left(x_i\right) - \frac{1}{6} h^3 f^{\left(3\right)}\left(x_i\right) + \frac{1}{24} h^4 f^{\left(4\right)}\left(x_i\right) - \cdots
\end{aligned}
$$

分別由 (a)、(b) 及 $\text{(a)} - \text{(b)}$ 解出 $f'\left(x_i\right)$（講義 pp. 3–4）：

1. **前差法（forward difference，一階精度）**：
   $$
   f'\left(x_i\right) = \frac{f_{i+1} - f_i}{h} - \frac{1}{2} h f''\left(x_i\right) + O\left(h^2\right)
   $$
2. **後差法（backward difference，一階精度）**：
   $$
   f'\left(x_i\right) = \frac{f_i - f_{i-1}}{h} + \frac{1}{2} h f''\left(x_i\right) + O\left(h^2\right)
   $$
3. **中心差分法（central difference，二階精度）**：兩式相減自動消去偶次項 $h^2 f''$：
   $$
   \text{(iii)}\quad f'\left(x_i\right) = \frac{f_{i+1} - f_{i-1}}{2h} \underbrace{- \frac{1}{6} h^2 f^{\left(3\right)}\left(x_i\right) + O\left(h^4\right)}_{\text{truncation error}}
   $$

#### 加入 $i \pm 2$ 湊出四階中心差分（講義 pp. 4–5）

[▶ 19:02](https://youtu.be/nA7Job1TuOY?t=1142) 同理將 $f_{i+2}, f_{i-2}$ 對 $x_i$ 展開（步長換為 $\pm 2h$）並相減 $\text{(c)} - \text{(d)}$：

$$
f_{i+2} - f_{i-2} = 4 h f'\left(x_i\right) + \frac{8}{3} h^3 f^{\left(3\right)}\left(x_i\right) + O\left(h^5\right)
$$

$$
\implies \text{(iv)}\quad f'\left(x_i\right) = \frac{f_{i+2} - f_{i-2}}{4h} - \frac{2}{3} h^2 f^{\left(3\right)}\left(x_i\right) + O\left(h^4\right)
$$

觀察 (iii) 與 (iv) 的 $h^2$ 誤差係數（$-\frac{1}{6}$ 與 $-\frac{2}{3}$，恰好差 4 倍），計算 $4 \times \text{(iii)} - \text{(iv)}$ 即可完全消去 $h^2$ 主誤差項：

$$
3 f'\left(x_i\right) = 4 \cdot \frac{f_{i+1} - f_{i-1}}{2h} - \frac{f_{i+2} - f_{i-2}}{4h} + O\left(h^4\right)
$$

$$
\implies f'\left(x_i\right) = \frac{f_{i-2} - 8 f_{i-1} + 8 f_{i+1} - f_{i+2}}{12 h} + O\left(h^4\right) \quad\text{（四階精度）}
$$

【口頭】真正導數值只有一個，但數值近似公式可以設計出無窮多個——精度越高通常計算量與捨入誤差也需同步評估。

### 2.2 二階導數中心差分

[▶ 24:13](https://youtu.be/nA7Job1TuOY?t=1453) 對應講義 p. 5 下頁。將 (a) 與 (b) **相加**，所有奇次項（$h, h^3, h^5, \ldots$）全數消去：

$$
f_{i+1} + f_{i-1} = 2 f_i + h^2 f''\left(x_i\right) + \frac{1}{12} h^4 f^{\left(4\right)}\left(x_i\right) + O\left(h^6\right)
$$

$$
\implies f''\left(x_i\right) = \frac{f_{i+1} - 2 f_i + f_{i-1}}{h^2} \underbrace{- \frac{1}{12} h^2 f^{\left(4\right)}\left(x_i\right) + O\left(h^4\right)}_{\text{truncation error（二階精度）}}
$$

### 2.3 一般化系統推導：任意 $m$ 階導數與非等距網格

[▶ 26:46](https://youtu.be/nA7Job1TuOY?t=1606) 對應講義 pp. 6–8。靠肉眼湊加減不適用於高階導數或非等距網格，改採標準的**待定係數法**：

1. **選定點數**：在 $x_i$ 左側取 $j$ 個點、右側取 $k$ 個點，寫成線性組合（共 $j + k + 1$ 個未知係數 $\alpha$，由量綱一致知 $\alpha_\ell \sim O\left(h^{-m}\right)$）：
   $$
   f^{\left(m\right)}\left(x_i\right) \approx \alpha_{-j} f_{i-j} + \cdots + \alpha_0 f_i + \cdots + \alpha_k f_{i+k}
   $$
2. **Taylor 展開整理**：將所有 $f_\ell$（除 $f_i$）對 $x_i$ 展開至 $j + k$ 階導數，合併同階導數係數 $\beta_r\left(\boldsymbol{\alpha}\right)$：
   $$
   \text{RHS} = \beta_0 f_i + \beta_1 f'\left(x_i\right) + \cdots + \beta_m f^{\left(m\right)}\left(x_i\right) + \cdots + \beta_{j+k} f^{\left(j+k\right)}\left(x_i\right) + O\left(\alpha h^{j+k+1}\right)
   $$
3. **建立 $j + k + 1$ 道線性聯立方程**：
   $$
   \begin{cases}
   \beta_m = 1, \\
   \beta_r = 0, & r = 0, 1, \ldots, j + k,\; r \neq m.
   \end{cases}
   $$
   - 【口頭】[▶ 39:38](https://youtu.be/nA7Job1TuOY?t=2378) **務必用手解出精確解（exact solution）**：切忌把這組小型聯立方程丟給電腦數值求解，否則係數 $\alpha$ 本身就會先被捨入誤差污染。
4. **一般精度階數公式**：因 $\alpha \sim O\left(h^{-m}\right)$，截斷誤差為 $O\left(\alpha h^{j+k+1}\right) = O\left(h^{j+k+1-m}\right)$，故：
   $$
   \text{order} = j + k + 1 - m
   $$

#### 課堂實例：$m = 2, j = 1, k = 2$（非等距與等距特例，講義 pp. 7–8）

[▶ 34:58](https://youtu.be/nA7Job1TuOY?t=2098) 設非等距步長 $h_{-1} = \left|x_{i-1} - x_i\right|$、$h_1 = \left|x_{i+1} - x_i\right|$、$h_2 = \left|x_{i+2} - x_i\right|$，展開 $f_{i-1}, f_{i+1}, f_{i+2}$ 並整理 $\beta_0 = 0, \beta_1 = 0, \beta_2 = 1, \beta_3 = 0$ 得 4 道方程：

$$
\begin{cases}
\alpha_{-1} + \alpha_0 + \alpha_1 + \alpha_2 = 0, \\
-\alpha_{-1} h_{-1} + \alpha_1 h_1 + \alpha_2 h_2 = 0, \\
\dfrac{1}{2}\left(\alpha_{-1} h_{-1}^2 + \alpha_1 h_1^2 + \alpha_2 h_2^2\right) = 1, \\
-\alpha_{-1} h_{-1}^3 + \alpha_1 h_1^3 + \alpha_2 h_2^3 = 0.
\end{cases}
$$

- 誤差階數 $= 1 + 2 + 1 - 2 = 2$（即 $O\left(h^2\right)$）。
- **等距特例**（$h_{-1} = h_1 = h,\; h_2 = 2h$）：手解得 $\alpha_{-1} = \frac{1}{h^2},\; \alpha_0 = -\frac{2}{h^2},\; \alpha_1 = \frac{1}{h^2},\; \alpha_2 = 0$，恰好退化回標準二階中心差分 $f''\left(x_i\right) = \dfrac{f_{i-1} - 2 f_i + f_{i+1}}{h^2} + O\left(h^2\right)$！

#### 選點實務設計邏輯（[▶ 42:10](https://youtu.be/nA7Job1TuOY?t=2530)）

【口頭】先決定導數階數 $m$ 與目標精度 order，反推所需鄰點總數 $j + k = \text{order} + m - 1$；再依兩原則分配左右點數：
1. **邊界與資源限制**：最左端點只能取 $j = 0$；左邊僅剩 1 點時 $j \le 1$；
2. **物理特性**：若系統具「下游不影響上游」的物理因果性，不應拿下游點去湊上游導數；若無特殊限制，左右對稱（中心差分）通常最準。

### 2.4 截斷誤差 vs 捨入誤差：最佳步長 $h$ 的「微笑曲線」

[▶ 45:47](https://youtu.be/nA7Job1TuOY?t=2747) 對應講義 p. 8 下頁。

- **截斷誤差（truncation error）**：隨 $h$ 變小而遞減（$O\left(h^p\right)$）；
- **捨入誤差（rounding error）**：求 $m$ 階導數必定要除以 $h^m$，依第 01 集原則三「除以極小數會放大誤差」，故隨 $h$ 變小反而劇烈上升！
- **總誤差（total error）**：兩者相加隨 $h$ 變化呈一條 U 型的「**微笑曲線**」——$h$ 太大由截斷誤差主導，$h$ 太小由捨入誤差主導，中間存在一個**最佳步長 $h$** 使總誤差最小。

---

## 3. 數值積分：全域多項式與高斯積分法

[▶ 49:00](https://youtu.be/nA7Job1TuOY?t=2940)

對應講義 `5_講義_CH6 Differentiation & Integration.pdf` pp. 9–15。

### 3.1 全域多項式積分與「最佳 $2N$ 自由度」定義

已知 $N$ 個點 $\left\{\left(x_i, f_i\right)\right\}_{i=1}^{N}$，欲求 $I = \displaystyle\int_a^b f\left(x\right) dx$。以通過這 $N$ 點的唯一 $N - 1$ 次 Lagrange 多項式近似 $f\left(x\right)$ 再積分（講義 p. 9）：

$$
I \approx \sum_{i=1}^{N} f_i \int_a^b L_{N-1,i}\left(x\right) dx = \sum_{i=1}^{N} c_i f_i, \qquad c_i \equiv \int_a^b L_{N-1,i}\left(x\right) dx
$$

若連 $N$ 個取點位置 $\left\{x_i\right\}_{i=1}^{N}$ 也可自由挑選，則連同 $N$ 個權重 $\left\{c_i\right\}_{i=1}^{N}$ 共有 **$2N$ 個自由度**。

**「最佳」積分的定義（講義 pp. 9–10）**：選擇一組 $\left\{x_i, c_i\right\}_{i=1}^{N}$，使積分近似式對**最大集合的多項式空間 $\Pi\left(\mathbb{R}\right)$** 完全精確（`=` 而非 `≈`）。因 $2N$ 個自由度恰對應 $2N - 1$ 次多項式 $\Pi_{2N-1}\left(\mathbb{R}\right)$ 的 $2N$ 個係數 $a_0, \ldots, a_{2N-1}$，要求：

$$
\int_a^b P_{2N-1}\left(x\right) dx = \sum_{i=1}^{N} c_i P_{2N-1}\left(x_i\right) \quad \forall\, P_{2N-1} \in \Pi_{2N-1}\left(\mathbb{R}\right)
$$

比較任意係數 $a_m$ 得 $2N$ 道**非線性**聯立方程式：

$$
\sum_{i=1}^{N} c_i x_i^m = \int_a^b x^m dx = \frac{b^{m+1} - a^{m+1}}{m + 1}, \qquad m = 0, 1, \ldots, 2N - 1
$$

直接解 $2N$ 元非線性方程組太困難，以下改採正交多項式的巧妙構造法。

### 3.2 高斯—勒讓德積分法（Gaussian-Legendre Quadrature）推導

[▶ 1:00:51](https://youtu.be/nA7Job1TuOY?t=3651) 對應講義 pp. 11–12。

**Step 1：改寫任意 $f \in \Pi_{2N-1}\left(\mathbb{R}\right)$**。設 $\phi_N\left(x\right) = \prod_{i=1}^{N}\left(x - x_i\right)$（以 $N$ 個節點為根的 $N$ 次多項式），$P_{N-1}\left(x\right)$ 為通過 $\left(x_i, f_i\right)$ 的唯一 $N - 1$ 次多項式，則任意 $2N - 1$ 次多項式皆可唯一寫成（具 $N$ 個 $x_i$ 與 $N$ 個 $\alpha_m$ 共 $2N$ 自由度）：

$$
f\left(x\right) = P_{N-1}\left(x\right) + \phi_N\left(x\right)\sum_{m=0}^{N-1} \alpha_m x^m
$$

其中可驗證 Lagrange 基底與 $\phi_N$ 的恆等關係（講義 p. 11）：

$$
\phi'_N\left(x\right) = \sum_{k=1}^{N} \prod_{\substack{j=1 \\ j \neq k}}^{N}\left(x - x_j\right) \implies \phi'_N\left(x_i\right) = \prod_{\substack{j=1 \\ j \neq i}}^{N}\left(x_i - x_j\right)
$$

$$
\implies L_{N-1,i}\left(x\right) = \frac{\phi_N\left(x\right)}{\left(x - x_i\right)\phi'_N\left(x_i\right)}, \qquad P_{N-1}\left(x\right) = \sum_{i=1}^{N} f\left(x_i\right)\frac{\phi_N\left(x\right)}{\left(x - x_i\right)\phi'_N\left(x_i\right)}
$$

**Step 2：積分並要求正交性**。不失一般性透過線性變數變換將 $\left[a, b\right]$ 映至 $\left[-1, 1\right]$，兩邊積分：

$$
\int_{-1}^{1} f\left(x\right) dx = \sum_{i=1}^{N} f\left(x_i\right)\underbrace{\int_{-1}^{1} \frac{\phi_N\left(x\right)}{\left(x - x_i\right)\phi'_N\left(x_i\right)} dx}_{\equiv\, c_i} + \int_{-1}^{1} \left(\sum_{m=0}^{N-1} \alpha_m x^m\right)\phi_N\left(x\right) dx
$$

要讓上式對**所有**次數 $\le N - 1$ 的多項式 $\sum_{m=0}^{N-1} \alpha_m x^m$ 都讓第二項為 $0$，意即 $\phi_N\left(x\right)$ 必須與所有次數 $\le N - 1$ 的多項式在 $\left[-1, 1\right]$ 上**正交（orthogonal）**！

**Step 3：辨識為 Legendre 多項式 $L_N\left(x\right)$**（講義 p. 12，注意與 Lagrange 的 $L_{N,k}$ 區分）：

- 遞迴定義：
  $$
  L_0\left(x\right) = 1, \qquad L_1\left(x\right) = x, \qquad L_2\left(x\right) = \frac{3}{2} x^2 - \frac{1}{2}
  $$
  $$
  N L_N\left(x\right) = \left(2N - 1\right) x L_{N-1}\left(x\right) - \left(N - 1\right) L_{N-2}\left(x\right)
  $$
- 正交性：$\displaystyle\int_{-1}^{1} L_n\left(x\right) L_m\left(x\right) dx = \frac{2}{2n+1}\delta_{nm} \implies \int_{-1}^{1} P_{N-1}\left(x\right) L_N\left(x\right) dx = 0$。

因此 $\phi_N\left(x\right)$ 就是 $N$ 階 **Legendre 多項式 $L_N\left(x\right)$**（差一常數倍不影響根與權重）！

> **Gaussian-Legendre Quadrature Method（$-1 \le x \le 1$）**：
> $$
> I = \int_{-1}^{1} f\left(x\right) dx \approx \sum_{i=1}^{N} c_i f\left(x_i\right)
> $$
> - **節點 $x_i$**：$L_N\left(x\right)$ 在 $\left(-1, 1\right)$ 內的 $N$ 個相異實根；
> - **權重 $c_i$**：
>   $$
>   c_i = \int_{-1}^{1} \frac{L_N\left(x\right)}{\left(x - x_i\right) L'_N\left(x_i\right)} dx = \frac{2\left(1 - x_i^2\right)}{\left(N + 1\right)^2 \left[L_{N+1}\left(x_i\right)\right]^2}
>   $$
> - 當 $f\left(x\right)$ 為次數 $\le 2N - 1$ 的多項式時，等號**完全精確成立**。

### 3.3 實作技巧：遞迴求 $L_N\left(x\right)$ 係數與高精度求根

[▶ 1:17:38](https://youtu.be/nA7Job1TuOY?t=4658) 對應講義 pp. 13–14。寫程式實作高斯積分時：

1. **勿直接抄網路低精度表**：網路上常見僅給小數點後 5–6 位（連單精度都不到），會讓原本應精確的 $2N-1$ 次多項式也出現誤差。
2. **遞迴建立 $L_N\left(x\right)$ 係數**：設 $L_N, L_{N-1}, L_{N-2}$ 係數向量分別為 $a_k, b_k, c_k$，比較 $N L_N = \left(2N-1\right) x L_{N-1} - \left(N-1\right) L_{N-2}$ 兩邊同次項係數（講義 pp. 13–14）：
   $$
   \begin{cases}
   N a_N = \left(2N - 1\right) b_{N-1}, \\
   N a_{N-1} = \left(2N - 1\right) b_{N-2}, \\
   N a_k = \left(2N - 1\right) b_{k-1} - \left(N - 1\right) c_k, & 1 \le k \le N - 2, \\
   N a_0 = -\left(N - 1\right) c_0.
   \end{cases}
   $$
   由 $L_1\left(x\right) = x$（`C(0)=0, C(1)=1`）與 $L_2\left(x\right) = \frac{3}{2}x^2 - \frac{1}{2}$（`B(0)=-0.5d0, B(1)=0, B(2)=1.5d0`）出發即可逐階遞推至任意 $N$。
   > ⚠️ 逐字稿缺字：[▶ 1:20:44](https://youtu.be/nA7Job1TuOY?t=4844) 講者口頭將 $L_2$ 一次項係數誤說為「1」（或字幕誤記），依講義 p. 14 程式碼 `B(1)=0` 確認 $L_2\left(x\right) = 1.5 x^2 - 0.5$ 一次項係數應為 $0$。
3. **高精度求根與降階後回代精煉**：用第 02 集的求根法設容忍度 $10^{-15}\text{–}10^{-16}$ 逐一求根，每找到一個根用長除法降階求下一個根；但因反覆降階會累積捨入誤差，**【口頭】每求得一個新根後，務必拿它當初猜值、回頭直接對原 $N$ 階 $L_N\left(x\right)$ 再做一次求根迭代逼至雙精度**，才能確保所有 $x_i, c_i$ 皆達雙精度。

### 3.4 加權高斯積分法與頻譜精度（Spectral Accuracy）

[▶ 1:23:18](https://youtu.be/nA7Job1TuOY?t=4998) 對應講義 pp. 14–15。

若積分帶有正權重函數 $\omega\left(x\right) > 0$：

$$
\int_a^b \omega\left(x\right) f\left(x\right) dx \approx \sum_{i=1}^{N} c_i f\left(x_i\right)
$$

（注意求和式內不再出現 $\omega\left(x\right)$，其效應已吸收進 $x_i, c_i$。）完全相同的推導給出：

> **加權高斯積分定理**：令 $\phi_N\left(x\right)$ 為在權重 $\omega\left(x\right)$ 下與 $\Pi_{N-1}\left(\mathbb{R}\right)$ 正交的 $N$ 次多項式（即 $\displaystyle\int_a^b \omega\left(x\right) \phi_N\left(x\right) P_{N-1}\left(x\right) dx = 0$），則取 $\left\{x_i\right\}_{i=1}^{N}$ 為 $\phi_N\left(x\right)$ 的 $N$ 個根，且：
> $$
> c_i = \int_a^b \frac{\omega\left(x\right)\phi_N\left(x\right)}{\left(x - x_i\right)\phi'_N\left(x_i\right)} dx
> $$
> 則對所有 $f \in \Pi_{2N-1}\left(\mathbb{R}\right)$ 完全精確；若 $f \in C^{2N}\left[a, b\right]$，誤差項為：
> $$
> E = \frac{f^{\left(2N\right)}\left(\xi\right)}{\left(2N\right)!} \int_a^b \phi_N^2\left(x\right) \omega\left(x\right) dx \qquad \left(a < \xi < b\right)
> $$

**三種常見加權正交多項式家族（講義 p. 15）**：

| 權重函數 $\omega\left(x\right)$ | 積分區間 $\left(a, b\right)$ | 對應正交多項式 $\phi_N\left(x\right)$ | 物理／權重焦點 |
|---|---|---|---|
| $1$ | $\left(-1, 1\right)$ | **Legendre** $L_N\left(x\right)$ | 區間內均勻權重 |
| $\dfrac{1}{\sqrt{1 - x^2}}$ | $\left(-1, 1\right)$ | **Chebyshev** $T_N\left(x\right)$ | 邊界 $\pm 1$ 處權重趨近 $\infty$，特別重視邊界 |
| $\exp\!\left(-x^2\right)$ | $\left(-\infty, \infty\right)$ | **Hermite** $H_N\left(x\right)$ | 高斯鐘形權重，重視 $x = 0$ 附近、遠處衰減 |

**頻譜精度（Spectral Accuracy）**（[▶ 1:28:01](https://youtu.be/nA7Job1TuOY?t=5281)）：當 $f$ 足夠光滑時，由於誤差含 $\left(2N\right)!$ 分母，高斯積分法的截斷誤差隨點數 $N$ 呈**指數級遞減**（在「橫軸線性 $N$、縱軸 $\log\left(\text{error}\right)$」的半對數圖上呈現負斜率直線）——這是數值方法能達到的最高收斂等級。

---

## 4. 分段數值積分法（Piecewise Approaches）

[▶ 1:30:06](https://youtu.be/nA7Job1TuOY?t=5406)

對應講義 `5_講義_CH6 Differentiation & Integration.pdf` pp. 15–18。高斯積分法雖極準，但須事先求根與權重；實務上當資料點 $a = x_0 < x_1 < \cdots < x_N = b$ 已固定時，更常使用簡便的**分段數值積分**（以各小區間面積和逼近曲線下面積）。最陽春的左／右端點矩形法為 $I \approx \sum_{i=0}^{N-1} f_i\left(x_{i+1}-x_i\right)$ 或 $\sum_{i=1}^{N} f_i\left(x_i-x_{i-1}\right)$。

### 4.1 左／右端點矩形與長方形（中點）積分法（Rectangular Rule）

[▶ 1:33:10](https://youtu.be/nA7Job1TuOY?t=5590) 對應講義 pp. 16–17。改以每段中點 $\bar{x}_i \equiv \dfrac{x_i + x_{i+1}}{2}$ 的函數值為矩形高度：

$$
I = \sum_{i=0}^{N-1} \int_{x_i}^{x_{i+1}} f\left(x\right) dx \approx \sum_{i=0}^{N-1} f\!\left(\frac{x_i + x_{i+1}}{2}\right)\left(x_{i+1} - x_i\right)
$$

**誤差分析**：對 $x \in \left[x_i, x_{i+1}\right]$ 將 $f\left(x\right)$ 對中點 $\bar{x}_i$ 做 Taylor 展開並積分：

$$
\int_{x_i}^{x_{i+1}} \left\{f\left(\bar{x}_i\right) + \left(x - \bar{x}_i\right) f'\left(\bar{x}_i\right) + \frac{\left(x - \bar{x}_i\right)^2}{2} f''\left(\bar{x}_i\right) + O\left(\Delta x^3\right)\right\} dx
$$

由於積分區間關於 $\bar{x}_i$ 對稱，**所有奇次項（一次、三次、五次…）積分全數為 $0$**，故單區間結果為：

$$
\int_{x_i}^{x_{i+1}} f\left(x\right) dx = f\left(\bar{x}_i\right)\left(x_{i+1} - x_i\right) + \frac{f''\left(\bar{x}_i\right)}{24}\left(x_{i+1} - x_i\right)^3 + O\left(\Delta x^5\right)
$$

- **單區間截斷誤差**：$O\left(\Delta x^3\right)$；
- **全區間累積截斷誤差**（$N \sim \dfrac{b - a}{\Delta x}$ 個區間相加）：
  $$
  \text{total truncation error} \sim \frac{b - a}{\Delta x} \cdot O\left(\Delta x^3\right) \sim O\left(\left(b - a\right)\Delta x^2\right) \quad\text{（二階精度）}
  $$

**實作問題與配對技巧（講義 p. 17 上頁）**：手邊通常只有節點值 $f\left(x_i\right)$、沒有中點值 $f\left(\bar{x}_i\right)$。對策是將區間切成**偶數個子區間**，且每相鄰兩段等寬（$x_{i+1} - x_i = x_i - x_{i-1}$），讓奇數點 $x_{2i+1}$ 剛好成為 $\left[x_{2i}, x_{2i+2}\right]$ 的中點：

$$
I \approx \sum_{i=0}^{N/2 - 1} f\left(x_{2i+1}\right)\left(x_{2i+2} - x_{2i}\right) \xlongequal{\text{等距 } h} 2h \sum_{i=0}^{N/2 - 1} f\left(x_{2i+1}\right)
$$

### 4.2 梯形積分法（Trapezoidal Rule）

[▶ 1:43:00](https://youtu.be/nA7Job1TuOY?t=6180) 對應講義 p. 17 下頁。每段以直線連接端點形成梯形：

$$
I \approx \sum_{i=0}^{N-1} \left(x_{i+1} - x_i\right)\left(\frac{f\left(x_{i+1}\right) + f\left(x_i\right)}{2}\right)
$$

**誤差分析**：將 $f\left(x_i\right)$ 與 $f\left(x_{i+1}\right)$ 分別對中點 $\bar{x}_i$ 展開（偏移量為 $\mp \dfrac{x_{i+1} - x_i}{2}$）：

$$
\begin{aligned}
f\left(x_i\right) &= f\left(\bar{x}_i\right) - \frac{x_{i+1} - x_i}{2} f'\left(\bar{x}_i\right) + \frac{\left(x_{i+1} - x_i\right)^2}{8} f''\left(\bar{x}_i\right) + O\left(\Delta x^3\right), \\
f\left(x_{i+1}\right) &= f\left(\bar{x}_i\right) + \frac{x_{i+1} - x_i}{2} f'\left(\bar{x}_i\right) + \frac{\left(x_{i+1} - x_i\right)^2}{8} f''\left(\bar{x}_i\right) + O\left(\Delta x^3\right).
\end{aligned}
$$

相加除以 $2$ 再乘以寬度 $\left(x_{i+1} - x_i\right)$，一次項抵銷，得：

$$
\left(x_{i+1} - x_i\right)\frac{f\left(x_{i+1}\right) + f\left(x_i\right)}{2} = f\left(\bar{x}_i\right)\left(x_{i+1} - x_i\right) + O\left(\Delta x^3\right)
$$

它與長方形（中點）法的單段差異為 $O\left(\Delta x^3\right)$，故全區間累積截斷誤差同為 $O\left(\left(b - a\right)\Delta x^2\right)$（**二階精度**）。優點是**直接使用端點值、完全不需等距或偶數區間限制**，因此極受歡迎。

### 4.3 Simpson 積分法（四階精度完整推導）

[▶ 1:47:11](https://youtu.be/nA7Job1TuOY?t=6431) 對應講義 p. 18。要求區間成對等寬：$x_{i+1} - x_i = x_i - x_{i-1} \equiv h_i$（$N$ 為偶數）。

**推導步驟**：
1. 在 $\left[x_{i-1}, x_{i+1}\right]$ 上對中點 $x_i$ 做 Taylor 展開至五次項並積分（因對稱，所有奇次項 $1, 3, 5$ 積分全為 $0$）：
   $$
   \int_{x_{i-1}}^{x_{i+1}} f\left(x\right) dx = 2 h_i f_i + \frac{1}{3} h_i^3 f''_i + \frac{1}{60} h_i^5 f^{\left(4\right)}_i + O\left(h_i^7\right)
   $$
2. 第一項 $2 h_i f_i$ 就是長方形法；Simpson 法進一步把第二項 $\frac{1}{3} h_i^3 f''_i$ 也算進來——以第 2.2 節的**二階中心差分**近似未知的 $f''_i$：
   $$
   f''_i = \frac{f_{i+1} - 2 f_i + f_{i-1}}{h_i^2} + O\left(h_i^2\right)
   $$
3. 代回積分式並合併 $O\left(h_i^5\right)$ 誤差項：
   $$
   \begin{aligned}
   \int_{x_{i-1}}^{x_{i+1}} f\left(x\right) dx &= 2 h_i f_i + \frac{1}{3} h_i^3 \left\{\frac{f_{i+1} - 2 f_i + f_{i-1}}{h_i^2} + O\left(h_i^2\right)\right\} + \frac{1}{60} h_i^5 f^{\left(4\right)}_i + O\left(h_i^7\right) \\
   &= 2 h_i f_i + \frac{1}{3} h_i\left(f_{i+1} - 2 f_i + f_{i-1}\right) + O\left(h_i^5\right) \\
   &= \frac{h_i}{3}\left(f_{i-1} + 4 f_i + f_{i+1}\right) + O\left(h_i^5\right)
   \end{aligned}
   $$
   > 註：講義 p. 18 投影片 43、44 紅字總結處印成 $f_{i-1} + 4 f_i + f_{i-1}$（應為 $f_{i+1}$ 之筆誤，其前一行代數展開與下方複合求和式皆正確為 $f_{i+1}$）。

4. **全區間複合公式與四階精度**：共 $N/2$ 組雙區間，累積截斷誤差為 $\frac{N}{2} \cdot O\left(\Delta x^5\right) \sim O\left(\left(b - a\right)\Delta x^4\right)$（**四階精度**！）。若全部網格等距 $h_i = h$，兩相鄰組交界的偶數點會被加兩次，整理成經典 `1-4-2-4-2-...-4-1` 權重形式：
   $$
   \int_a^b f\left(x\right) dx \approx \frac{h}{3}\left\{f_0 + 4\left(\sum_{i=0}^{N/2 - 1} f_{2i+1}\right) + 2\left(\sum_{i=0}^{N/2 - 2} f_{2i+2}\right) + f_N\right\}
   $$

---

## 5. 多重積分（Multiple Integrals）

[▶ 1:54:25](https://youtu.be/nA7Job1TuOY?t=6865)

對應講義 `5_講義_CH6 Differentiation & Integration.pdf` p. 19。以二維積分為例，本質仍是**兩層一維數值積分**。

### 5.1 規則長方形區域

對 $\left[a, b\right] \times \left[c, d\right]$，先固定 $x$ 沿 $y$ 選 $N+1$ 點（權重 $\beta_j$）做一維積分，再交換求和與積分順序，對 $x$ 選 $M+1$ 點（權重 $\alpha_i$）做一維積分：

$$
\int_a^b dx \int_c^d f\left(x, y\right) dy \approx \int_a^b dx \sum_{j=0}^{N} \beta_j f\left(x, y_j\right) = \sum_{j=0}^{N} \beta_j \int_a^b f\left(x, y_j\right) dx \approx \sum_{j=0}^{N}\sum_{i=0}^{M} \alpha_i \beta_j f\left(x_i, y_j\right)
$$

- $x$ 與 $y$ 兩方向可各自選用不同數值積分法（例如 $y$ 用二階、$x$ 用四階），對應各自方向的誤差階數（$O\left(\Delta y^2\right) + O\left(\Delta x^4\right)$）。

### 5.2 不規則區域

[▶ 1:58:35](https://youtu.be/nA7Job1TuOY?t=7115) 當 $y$ 的積分上下限隨 $x$ 改變（從 $c\left(x\right)$ 到 $d\left(x\right)$），先將內層積分定義為單變數函數 $H\left(x\right)$：

$$
\int_a^b dx \int_{c\left(x\right)}^{d\left(x\right)} f\left(x, y\right) dy \equiv \int_a^b H\left(x\right) dx \approx \sum_{i=0}^{M} \alpha_i H\left(x_i\right)
$$

接著對每個外層節點 $x_i$，個別在垂直線段 $\left[c\left(x_i\right), d\left(x_i\right)\right]$ 上獨立選取 $N_i + 1$ 個點 $y_{ij}$ 與對應權重 $\beta_{ij}$（點數 $N_i$、座標 $y_{ij}$ 與權重 $\beta_{ij}$ 皆隨 $x_i$ 而異）：

$$
H\left(x_i\right) = \int_{c\left(x_i\right)}^{d\left(x_i\right)} f\left(x_i, y\right) dy \approx \sum_{j=0}^{N_i} \beta_{ij} f\left(x_i, y_{ij}\right) \implies \int_a^b dx \int_{c\left(x\right)}^{d\left(x\right)} f\left(x, y\right) dy \approx \sum_{i=0}^{M}\sum_{j=0}^{N_i} \alpha_i \beta_{ij} f\left(x_i, y_{ij}\right)
$$

---

## 6. Richardson 外插法（Richardson's Extrapolation）

[▶ 2:03:49](https://youtu.be/nA7Job1TuOY?t=7429)

對應講義 `5_講義_CH6 Differentiation & Integration.pdf` pp. 20–21。這是一個通用的**後處理加速工具**（適用於數值微分、積分或其他具步長展開式的數值法）：**用幾個不夠準的低階近似答案，線性組合出高階精確答案**。

### 推導過程

假設手上只有一個**一階精度**公式 $N_1\left(h\right)$ 逼近真值 $M$，其截斷誤差展開為（未知係數 $C_1, C_2, C_3, \ldots$）：

$$
\text{(1)}\quad M = N_1\left(h\right) + C_1 h + C_2 h^2 + C_3 h^3 + \cdots
$$

將網格加密一倍（步長減半為 $h/2$），用**同一個公式**算出第二個答案 $N_1\!\left(\frac{h}{2}\right)$：

$$
\text{(2)}\quad M = N_1\!\left(\frac{h}{2}\right) + C_1 \frac{h}{2} + C_2 \frac{h^2}{4} + C_3 \frac{h^3}{8} + \cdots
$$

- **消去一階誤差（升至二階）**：計算 $2 \times \text{(2)} - \text{(1)}$：
  $$
  \text{(3)}\quad M = \underbrace{2 N_1\!\left(\frac{h}{2}\right) - N_1\left(h\right)}_{\equiv\, N_2\left(h\right)} - C_2 \frac{h^2}{2} - C_3 \frac{3 h^3}{4} + \cdots
  $$
  定義 $N_2\left(h\right) \equiv 2 N_1\!\left(\dfrac{h}{2}\right) - N_1\left(h\right)$，直接躍升為**二階精度**！

- **再加密消去二階誤差（升至三階）**：將 (3) 的 $h$ 換為 $h/2$（需先算 $N_1\!\left(\frac{h}{4}\right)$ 合成 $N_2\!\left(\frac{h}{2}\right) = 2 N_1\!\left(\frac{h}{4}\right) - N_1\!\left(\frac{h}{2}\right)$）：
  $$
  \text{(4)}\quad M = N_2\!\left(\frac{h}{2}\right) - C_2 \frac{h^2}{8} - C_3 \frac{3 h^3}{32} + \cdots
  $$
  計算 $\dfrac{4 \times \text{(4)} - \text{(3)}}{3}$ 消去 $h^2$ 項：
  $$
  M = \underbrace{\frac{4}{3} N_2\!\left(\frac{h}{2}\right) - \frac{1}{3} N_2\left(h\right)}_{\equiv\, N_3\left(h\right)} + C_3 \frac{3 h^3}{8} + \cdots
  $$
  定義 $N_3\left(h\right) \equiv \dfrac{4}{3} N_2\!\left(\dfrac{h}{2}\right) - \dfrac{1}{3} N_2\left(h\right)$，躍升為**三階精度**！

### 一般外插遞迴與計算表（講義 pp. 20–21）

反覆推廣，對任意 $j \ge 2$ 可得 **$j$ 階精度**公式 $M = N_j\left(h\right) + O\left(h^j\right)$：

$$
N_j\left(h\right) = N_{j-1}\!\left(\frac{h}{2}\right) + \frac{1}{2^{j-1} - 1}\left(N_{j-1}\!\left(\frac{h}{2}\right) - N_{j-1}\left(h\right)\right), \qquad j \ge 2
$$

實際計算時，程式自始至終**只需要實作一個最低階公式 $N_1$**，依網格 $h, h/2, h/4, h/8, \ldots$ 填入第一欄，其餘各欄僅靠單純乘減由左上、左下兩格往右遞推，**越往右、越往下越精確**，達誤差容忍度即停：

$$
\begin{array}{llll}
N_1\left(h\right) & & & \\
N_1\!\left(\frac{h}{2}\right) & N_2\left(h\right) & & \\
N_1\!\left(\frac{h}{4}\right) & N_2\!\left(\frac{h}{2}\right) & N_3\left(h\right) & \\
N_1\!\left(\frac{h}{8}\right) & N_2\!\left(\frac{h}{4}\right) & N_3\!\left(\frac{h}{2}\right) & N_4\left(h\right)
\end{array}
$$

---

## 7. 一頁速查表

### 有限差分公式速查（等距步長 $h$）

| 目標導數 | 名稱／點數 | 公式 | 截斷誤差主項與階數 |
|---|---|---|---|
| $f'\left(x_i\right)$ | 前差（Forward） | $\dfrac{f_{i+1} - f_i}{h}$ | $-\dfrac{1}{2} h f''_i$，$O\left(h\right)$ |
| $f'\left(x_i\right)$ | 後差（Backward） | $\dfrac{f_i - f_{i-1}}{h}$ | $+\dfrac{1}{2} h f''_i$，$O\left(h\right)$ |
| $f'\left(x_i\right)$ | 中心差分（Central） | $\dfrac{f_{i+1} - f_{i-1}}{2h}$ | $-\dfrac{1}{6} h^2 f^{\left(3\right)}_i$，$O\left(h^2\right)$ |
| $f'\left(x_0\right)$ | 三點單側（Lagrange） | $\dfrac{-3 f_0 + 4 f_1 - f_2}{2h}$ | $+\dfrac{1}{3} h^2 f^{\left(3\right)}\left(\xi\right)$，$O\left(h^2\right)$ |
| $f'\left(x_i\right)$ | 四階中心差分（$4\times\text{(iii)}-\text{(iv)}$） | $\dfrac{f_{i-2} - 8 f_{i-1} + 8 f_{i+1} - f_{i+2}}{12 h}$ | $O\left(h^4\right)$ |
| $f''\left(x_i\right)$ | 二階中心差分 | $\dfrac{f_{i+1} - 2 f_i + f_{i-1}}{h^2}$ | $-\dfrac{1}{12} h^2 f^{\left(4\right)}_i$，$O\left(h^2\right)$ |
| $f^{\left(m\right)}\left(x_i\right)$ | 一般待定係數法（左 $j$ 右 $k$） | 解 $\beta_m = 1,\; \beta_{r\neq m}=0$（務必手解） | $\text{order} = j + k + 1 - m$ |

### 數值積分與外插加速速查

| 方法 | 核心公式 | 網格要求 | 誤差與關鍵一步 |
|---|---|---|---|
| **Gaussian-Legendre** | $\displaystyle\int_{-1}^{1} f dx \approx \sum_{i=1}^{N} c_i f\left(x_i\right)$，$x_i$ 為 $L_N$ 根，$c_i = \dfrac{2\left(1-x_i^2\right)}{\left(N+1\right)^2\left[L_{N+1}\left(x_i\right)\right]^2}$ | 需特定節點 $x_i$ | 對 $\Pi_{2N-1}$ 精確；具 **spectral accuracy**（指數收斂） |
| **加權高斯積分** | $\phi_N$ 與 $\Pi_{N-1}$ 在權重 $\omega$ 下正交 | 特定根（Legendre / Chebyshev / Hermite） | 誤差 $\dfrac{f^{\left(2N\right)}\left(\xi\right)}{\left(2N\right)!}\int_a^b \phi_N^2 \omega dx$ |
| **長方形（中點）法** | $\sum f\left(\bar{x}_i\right)\left(x_{i+1}-x_i\right)$；實作取偶數段配對 | 需成對等寬（$N$ 偶數） | 對中點展開奇次項全消；總誤差 $O\left(\left(b-a\right)\Delta x^2\right)$（二階） |
| **梯形法** | $\sum \left(x_{i+1}-x_i\right)\dfrac{f_{i+1}+f_i}{2}$ | 任意非等距皆可 | 與中點法單段差 $O\left(\Delta x^3\right)$；總誤差 $O\left(\left(b-a\right)\Delta x^2\right)$（二階） |
| **Simpson 法** | 單組 $\dfrac{h_i}{3}\left(f_{i-1}+4f_i+f_{i+1}\right)$；等距 `1-4-2-4-...-1` | 需成對等寬（$N$ 偶數） | 中點展開＋二階中心差分代換 $f''_i$；總誤差 $O\left(\left(b-a\right)\Delta x^4\right)$（四階） |
| **Richardson 外插** | $N_j\left(h\right) = N_{j-1}\!\left(\frac{h}{2}\right) + \dfrac{N_{j-1}\!\left(\frac{h}{2}\right) - N_{j-1}\left(h\right)}{2^{j-1}-1}$ | 步長逐次減半 | 單一低階公式線性消去主誤差項，升至 $O\left(h^j\right)$ |

---

## 8. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 有限差分公式（前差、後差、中心差分、二階導數） | 第 06–07 集（CH7 ODE）初值與邊界值離散；第 08–09 集（CH8 PDE）橢圓／拋物／雙曲型 PDE 離散核心工具 |
| 數值積分（中點長方形法、梯形法、高斯積分節點） | 第 06 集（CH7 ODE I）以梯形法得 Crank-Nicolson、中點法得 leap-frog；第 10–11 集（CH9）用於變分法與 Galerkin 積分及 spectral element 節點 |
| 正交多項式（Legendre、Chebyshev）與頻譜精度 | 第 10–11 集（CH9 Approximation Theory）展開函數正交對角化與熱邊界層譜方法 |
| 最佳步長 $h$（截斷誤差 vs 捨入誤差拉鋸） | 承接第 01 集「避免除以極小數」；貫穿後續所有 ODE/PDE 網格加密與收斂測試 |

---

## 附：本集一句話總結

> **數值微分以 Taylor 展開與待定係數法系統構造任意階有限差分公式（須在截斷誤差與除以 $h^m$ 的捨入誤差間取捨最佳 $h$）；數值積分則分為對 $\Pi_{2N-1}$ 精確且達頻譜精度的正交多項式高斯積分，以及實務靈活的分段中點、梯形與四階 Simpson 法，搭配 Richardson 外插法可僅用單一低階公式逐層消去誤差大幅提速。**

---

*筆記依據黃美嬌教授「數值分析」（臺大 OCW 110S101）CH6 Differentiation & Integration 錄影逐字稿（whisper large-v3-turbo，2:14:59）與講義 `5_講義_CH6 Differentiation & Integration.pdf` 整理。*
