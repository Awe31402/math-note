---
course: 振動・波動論（京都大學全學共通科目，2012 前期，前川覺）
episode: 8
lecture: 第 8 回講義
date: 2012-06-08
video: https://youtu.be/HE_REfJXhYQ
notes: 無指定課本；章節依影片說明欄（§3.3 一次元多粒子バネ系の振動）
---

# 第 8 集 · 第 8 回：一維 $N$ 粒子彈簧系的基準振動 [▶ 影片](https://youtu.be/HE_REfJXhYQ)

← 上一集：[07](07-coupled-oscillation-and-normal-modes.md) ｜ [總目錄](README.md) ｜ 下一集：[09](09-longitudinal-vibration-of-elastic-rod.md) →

> **課程**：振動・波動論（Vibration and Wave Theory），京都大學全學共通科目，2012 年度前期 — 第 8 集
> **講者**：前川覺（人間・環境學研究科 教授）
> **來源**：YouTube 錄影逐字稿（1:29:05，YouTube 日語自動字幕）
> **標記說明**：
> - `【口頭】` 講者口頭補充
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：「多粒子系」聽成「多留死刑／多留子系」、「二粒子」聽成「2流子／二流死刑」、「$\sum$（シグマ）」聽成「3メンション」、「境界条件」聽成「教会条件」、「解法」聽成「開放／解放」、「正攻法」聽成「成功法／正当な方」、「行列式」正確（determinant 聽成「デターミナント」）、「高次方程式」聽成「工事の方程式」、「$\phi$」聽成「5／プ」、「$\alpha$」聽成「ア／アル」、「$\beta$」聽成「ベ」、「表式」聽成「標識」、「加法定理」聽成「下方定理」、「波長」正確。以下正文依物理脈絡還原。

> 上一回的二粒子系推廣到 $N$ 個質點、$N + 1$ 條相同彈簧、兩端固定的一維鏈。運動方程式是 $N$ 元聯立線性微分方程式。原理上可以線性變換到基準座標，但其實只要求出**基準振動數**就夠了。假設只有一個基準振動在動，$x_n = a_ne^{i\left(\omega t + \beta\right)}$，得到振幅的聯立方程式。**解法①**（正攻法）：寫成矩陣、令行列式為 0，得 $\omega^2$ 的 $N$ 次方程式——一般解不出來（$N = 2$ 時可以，和上一回一致）。**解法②**：從物理圖像預測「某一瞬間的位移排起來像正弦波」，假設 $a_n = A\sin\left(n\alpha + \phi\right)$，代入得 $\omega = 2\sqrt{k/m}\,\sin\left(\alpha/2\right)$，再用兩端固定的邊界條件得到 $\alpha = p\pi/\left(N + 1\right)$。結果：$N$ 個基準振動 $\omega_p = 2\sqrt{k/m}\,\sin\dfrac{p\pi}{2\left(N + 1\right)}$，第 $p$ 個的空間形狀是波長 $2L/p$ 的正弦波；一般的振動是它們的疊加。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 更正上一回](#1-更正上一回)
- [2. §3.3 一維多粒子彈簧系](#2-33-一維多粒子彈簧系)
  - [2.1 模型與運動方程式](#21-模型與運動方程式)
  - [2.2 從位能導出](#22-從位能導出)
  - [2.3 兩端固定的邊界條件](#23-兩端固定的邊界條件)
- [3. 解法的方針：其實只要基準振動數](#3-解法的方針其實只要基準振動數)
  - [3.1 線性變換到基準座標](#31-線性變換到基準座標)
  - [3.2 只需要 $\omega_i$](#32-只需要-omega_i)
  - [3.3 假設只有一個基準振動在動](#33-假設只有一個基準振動在動)
- [4. 解法①：矩陣與行列式](#4-解法矩陣與行列式)
  - [4.1 $N = 2$ 的檢查](#41-n--2-的檢查)
- [5. 解法②：預測正弦波形](#5-解法預測正弦波形)
  - [5.1 位移排起來像波](#51-位移排起來像波)
  - [5.2 代入求 $\omega$](#52-代入求-omega)
  - [5.3 邊界條件決定 $\phi$ 與 $\alpha$](#53-邊界條件決定-phi-與-alpha)
  - [5.4 為什麼只取 $p = 1, \ldots, N$](#54-為什麼只取-p--1-ldots-n)
- [6. 解的意義](#6-解的意義)
  - [6.1 用連續座標 $x$ 表示：波長 $2L/p$](#61-用連續座標-x-表示波長-2lp)
  - [6.2 $N = 9$ 的例子](#62-n--9-的例子)
  - [6.3 $N = 2$ 的例子](#63-n--2-的例子)
  - [6.4 一般振動的表示式](#64-一般振動的表示式)
- [7. 一頁速查表](#7-一頁速查表)
- [8. 與後續集數的連結](#8-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 說明欄章節 |
|---|---|---|
| 更正 | [▶ 00:00](https://youtu.be/HE_REfJXhYQ?t=0) | 訂正 |
| 模型、運動方程式、邊界條件 | [▶ 02:19](https://youtu.be/HE_REfJXhYQ?t=139) | §3.3 |
| 聯立方程式的解法方針 | [▶ 16:10](https://youtu.be/HE_REfJXhYQ?t=970) | 連立線形微分方程式の解法 |
| 基準振動數的導出 | [▶ 27:24](https://youtu.be/HE_REfJXhYQ?t=1644) | 基準振動数の導出 |
| 解法①：矩陣、$N = 2$ 的行列式 | [▶ 33:00](https://youtu.be/HE_REfJXhYQ?t=1980) | 解法① |
| 解法②：正弦波 | [▶ 45:27](https://youtu.be/HE_REfJXhYQ?t=2727) | 解法② |
| 兩端固定的邊界條件 | [▶ 56:58](https://youtu.be/HE_REfJXhYQ?t=3418) | 境界条件の導入 |
| $x$ 座標表示、$N = 9$、$N = 2$ | [▶ 1:08:30](https://youtu.be/HE_REfJXhYQ?t=4110) | 各粒子の変位量の x 座標表示 |
| 一般振動的表示式 | [▶ 1:25:04](https://youtu.be/HE_REfJXhYQ?t=5104) | 一般の振動の表式 |

---

## 1. 更正上一回

[▶ 00:00](https://youtu.be/HE_REfJXhYQ?t=0)

`【口頭】`

- 第 6 回共鳴例子中單擺的角振動數應為 $\sqrt{g/L}$（擺越短，角振動數越大）；板書寫錯了。
- 第 6 回能量共振曲線「變得像 delta 函數那樣尖」的條件是 $\gamma \to 0$，不是 $\gamma \to \infty$。

（本筆記第 6 集已照正確的寫。）

---

## 2. §3.3 一維多粒子彈簧系

[▶ 02:19](https://youtu.be/HE_REfJXhYQ?t=139)

上一回：一維二粒子系的自由度是 2，一般振動是 2 個基準振動（同相、反相）的和。可以預期一維 $N$ 粒子系的自由度是 $N$，一般振動是 $N$ 個基準振動的和。這回要證明這件事，並看看是什麼樣的基準振動、怎麼解。

### 2.1 模型與運動方程式

[▶ 05:00](https://youtu.be/HE_REfJXhYQ?t=300)

- $N$ 個質量 $m$ 的粒子，編號 $1, 2, \ldots, N$，用彈簧常數 $k$ 的彈簧串起來，兩端接牆。沒有摩擦。
- 和上一回一樣，各粒子以自己的穩定點為原點，位移 $x_n$。

**第 $n$ 個粒子**（[▶ 07:00](https://youtu.be/HE_REfJXhYQ?t=420)）：

- 右邊彈簧伸長 $x_{n+1} - x_n$；若為正，彈簧要縮，把粒子 $n$ 往右拉 → $+k\left(x_{n+1} - x_n\right)$。
- 左邊彈簧伸長 $x_n - x_{n-1}$；若為正，彈簧要縮，把粒子 $n$ 往左拉 → $-k\left(x_n - x_{n-1}\right)$。

$$
m\frac{d^2x_n}{dt^2} = k\left(x_{n+1} - x_n\right) - k\left(x_n - x_{n-1}\right)
\tag{1}
$$

令 $K = k/m$：

$$
\frac{d^2x_n}{dt^2} = -K\left(-x_{n-1} + 2x_n - x_{n+1}\right)
\tag{2}
$$

$n = 1, \ldots, N$，所以這是 **$N$ 元聯立微分方程式**：$\ddot{x}_n$ 不只和 $x_n$ 有關，還和鄰居 $x_{n\pm 1}$ 糾纏，不容易解。

### 2.2 從位能導出

[▶ 08:30](https://youtu.be/HE_REfJXhYQ?t=510)

系統的位能是所有彈簧位能的和：

$$
V = \sum_{n=0}^{N}\frac{1}{2}k\left(x_{n+1} - x_n\right)^2
$$

（老師先寫成 $n = 1$ 起，再更正為 $n = 0$：把左牆當作第 0 號、右牆當作第 $N + 1$ 號，兩端的彈簧才會被算進去，共 $N + 1$ 條彈簧。）

$m\ddot{x}_n = -\partial V/\partial x_n$。$x_n$ 出現在 $\left(x_{n+1} - x_n\right)^2$ 和 $\left(x_n - x_{n-1}\right)^2$ 兩項中：

$$
-\frac{\partial V}{\partial x_n} = k\left(x_{n+1} - x_n\right) - k\left(x_n - x_{n-1}\right)
$$

和 (1) 一致。

### 2.3 兩端固定的邊界條件

[▶ 14:30](https://youtu.be/HE_REfJXhYQ?t=870)

兩端是牆，任何時刻都不動：

$$
x_0 = 0, \qquad x_{N+1} = 0
$$

這樣 (2) 對 $n = 1, \ldots, N$ 都能用同一個式子寫。

---

## 3. 解法的方針：其實只要基準振動數

[▶ 16:10](https://youtu.be/HE_REfJXhYQ?t=970)

### 3.1 線性變換到基準座標

上一回二粒子時用了 $Q_1 = x_1 + x_2$、$Q_2 = x_1 - x_2$。$N$ 粒子時同樣做**線性變換**：

$$
Q_i = \sum_{j=1}^{N}B_{ij}x_j, \qquad i = 1, \ldots, N
$$

（二粒子時 $B_{11} = B_{12} = 1$，$B_{21} = 1$、$B_{22} = -1$。）若巧妙選取 $B_{ij}$，使每個 $Q_i$ 都滿足

$$
\frac{d^2Q_i}{dt^2} = -\omega_i^2Q_i
$$

$Q_i$ 就是**基準座標**，各自做基準振動：

$$
Q_i = A_i\cos\left(\omega_it + \alpha_i\right)
$$

**逆變換**（[▶ 22:30](https://youtu.be/HE_REfJXhYQ?t=1350)）：

$$
x_j = \sum_{i=1}^{N}C_{ji}Q_i
$$

> 第 $j$ 個粒子的實際位移，是 **$N$ 個基準振動的疊加**。

### 3.2 只需要 $\omega_i$

[▶ 25:00](https://youtu.be/HE_REfJXhYQ?t=1500)

- $A_i$、$\alpha_i$ 是任意常數（基準振動的振幅與初相位），由初始條件（一開始怎麼搖、$t = 0$ 時怎麼設定）決定。
- 真正不知道的只有**基準振動數 $\omega_i$**。
- 只要求出 $\omega_i$，寫成 $\cos\left(\omega_it + \alpha_i\right)$ 再疊加，就知道原來的振動。變換 $B$、$C$ 的具體形式**不一定需要**。

### 3.3 假設只有一個基準振動在動

[▶ 27:24](https://youtu.be/HE_REfJXhYQ?t=1644)

二粒子時，巧妙設定初始條件就能只激發一個基準振動（同相或反相）。所以「所有粒子都以同一個基準振動數 $\omega$ 振動」也是一個實際存在的解。為了數學方便用指數形式：

$$
x_n = a_ne^{i\left(\omega t + \beta\right)}
\tag{3}
$$

代入 (2)：微分兩次帶出 $-\omega^2$，兩邊的負號與指數消掉：

$$
\omega^2a_n = K\left(2a_n - a_{n-1} - a_{n+1}\right)
\tag{4}
$$

這表示：只激發一個基準振動時，第 $n$ 個粒子的振幅 $a_n$ 和兩鄰的振幅有這樣的關係。實際上是 $N$ 元聯立方程式。

---

## 4. 解法①：矩陣與行列式

[▶ 33:00](https://youtu.be/HE_REfJXhYQ?t=1980)

先用線性代數的正攻法。整理 (4)：

$$
Ka_{n-1} + \left(\omega^2 - 2K\right)a_n + Ka_{n+1} = 0, \qquad n = 1, \ldots, N
$$

寫成矩陣（$a_0 = a_{N+1} = 0$ 的邊界條件已經放進去）：

$$
\begin{pmatrix}
\omega^2 - 2K & K & 0 & \cdots & 0 \\
K & \omega^2 - 2K & K & \cdots & 0 \\
0 & K & \omega^2 - 2K & \ddots & \vdots \\
\vdots & & \ddots & \ddots & K \\
0 & \cdots & 0 & K & \omega^2 - 2K
\end{pmatrix}
\begin{pmatrix} a_1 \\ a_2 \\ a_3 \\ \vdots \\ a_N \end{pmatrix}
= \boldsymbol{0}
$$

- $a_1 = a_2 = \cdots = a_N = 0$ 顯然是解，但沒有意義。
- 有**非零解**的條件（線性代數學過）：係數矩陣 $\mathsf{A}$ 的**行列式（determinant）為 0**：$\det\mathsf{A} = 0$。

展開行列式，得到 $\omega^2$ 的 **$N$ 次方程式**：

$$
\left(\omega^2\right)^N + \cdots = 0
$$

解出 $N$ 個 $\omega^2$ → $N$ 個基準振動數。故事上完美。

**但是**（[▶ 41:00](https://youtu.be/HE_REfJXhYQ?t=2460)）：$N$ 次方程式一般**解析上解不出來**，無法得到具體形式 → 解法①在實際上行不通。

### 4.1 $N = 2$ 的檢查

[▶ 41:43](https://youtu.be/HE_REfJXhYQ?t=2503)

二次方程式解得出來。$N = 2$：

$$
\det\begin{pmatrix}\omega^2 - 2K & K \\ K & \omega^2 - 2K\end{pmatrix} = \left(\omega^2 - 2K\right)^2 - K^2 = 0
$$

因式分解：

$$
\left(\omega^2 - K\right)\left(\omega^2 - 3K\right) = 0
\quad \Longrightarrow \quad
\omega = \sqrt{K} = \sqrt{\frac{k}{m}}, \qquad \omega = \sqrt{3K} = \sqrt{\frac{3k}{m}}
$$

上一回中間彈簧是 $c$，得 $\omega_1 = \sqrt{k/m}$、$\omega_2 = \sqrt{\left(k + 2c\right)/m}$；令 $c = k$ 就完全一致。

但粒子多時是高次方程式，不能漂亮地因式分解 → 需要別的方法。

---

## 5. 解法②：預測正弦波形

[▶ 45:27](https://youtu.be/HE_REfJXhYQ?t=2727)

正攻法解不出來，就**預測解的形式**。純數學看解不出來，但想到它和物理現象的關聯，就能預測解的樣子、順利解開。

### 5.1 位移排起來像波

[▶ 46:30](https://youtu.be/HE_REfJXhYQ?t=2790)

- (4) 的意思：只激發一個基準振動時，第 $n$ 個粒子的振幅和兩鄰相關。
- 粒子實際上只沿橫向動，但把每個粒子離穩定點的位移**畫成縱向**（往左動畫成往下、往右動畫成往上）。
- 讓時間停在某一瞬間看：就像海浪一樣，彈簧連著的粒子的位移在**空間上**也應該排成**波**的樣子。

所以**假設**振幅是正弦形：

$$
a_n = A\sin\left(n\alpha + \phi\right)
\tag{5}
$$

$A$（振幅）、$\alpha$、$\phi$（相位偏移）都是**待定常數**。

### 5.2 代入求 $\omega$

[▶ 52:00](https://youtu.be/HE_REfJXhYQ?t=3120)

(4) 的右邊：

$$
K\left(2a_n - a_{n-1} - a_{n+1}\right) = KA\left[2\sin\left(n\alpha + \phi\right) - \sin\left(\left(n - 1\right)\alpha + \phi\right) - \sin\left(\left(n + 1\right)\alpha + \phi\right)\right]
$$

後兩項用加法定理（和差化積）：

$$
\sin\left(\left(n - 1\right)\alpha + \phi\right) + \sin\left(\left(n + 1\right)\alpha + \phi\right) = 2\sin\left(n\alpha + \phi\right)\cos\alpha
$$

所以

$$
\text{右邊} = 2KA\left(1 - \cos\alpha\right)\sin\left(n\alpha + \phi\right) = 4K\sin^2\frac{\alpha}{2}\cdot a_n
$$

（用了 $1 - \cos\alpha = 2\sin^2\frac{\alpha}{2}$，並注意 $A\sin\left(n\alpha + \phi\right) = a_n$ 又出現了。）

和左邊 $\omega^2a_n$ 比較，$a_n$ 漂亮地消掉：

$$
\omega^2 = 4K\sin^2\frac{\alpha}{2}
\quad \Longrightarrow \quad
\omega = 2\sqrt{K}\,\sin\frac{\alpha}{2}
\tag{6}
$$

只差 $\alpha$ 還沒決定。

### 5.3 邊界條件決定 $\phi$ 與 $\alpha$

[▶ 56:58](https://youtu.be/HE_REfJXhYQ?t=3418)

(5) 的正弦波還沒用到「兩端固定」。由 (3)，$x_0 = x_{N+1} = 0$ 對所有時刻成立 ⇒ 振幅 $a_0 = a_{N+1} = 0$。代入 (5)：

- $a_0 = A\sin\phi = 0$ ⇒ $\phi = 0$。
- $a_{N+1} = A\sin\left(\left(N + 1\right)\alpha\right) = 0$ ⇒ $\left(N + 1\right)\alpha$ 是 $\pi$ 的整數倍：

$$
\alpha = \frac{p\pi}{N + 1}, \qquad p\ \text{為整數}
\tag{7}
$$

$\alpha$ 依 $p$ 而定，記為 $\alpha_p$。

### 5.4 為什麼只取 $p = 1, \ldots, N$

[▶ 1:01:30](https://youtu.be/HE_REfJXhYQ?t=3690)

$p$ 是整數，看起來有無限多個 $\alpha_p$、無限多個 $\omega$。但不可能：一維 $N$ 粒子系的自由度是 $N$，基準振動只有 $N$ 個。

- 有意義的是 $p = 1, 2, \ldots, N$。
- $p$ 為負或大於 $N$ 的值，因為以 $\sin\left(\alpha/2\right)$ 的形式出現，結果會和 $1 \le p \le N$ 中的某個給出相同的值，沒有新的基準振動。

**結果**（[▶ 1:05:00](https://youtu.be/HE_REfJXhYQ?t=3900)）：

$$
\omega_p = 2\sqrt{\frac{k}{m}}\,\sin\frac{p\pi}{2\left(N + 1\right)}, \qquad p = 1, 2, \ldots, N
$$

第 $p$ 個基準振動時，第 $n$ 個粒子的振幅：

$$
a_n^{(p)} = A_p\sin\frac{p\pi n}{N + 1}
\tag{9}
$$

數學上解完了。

---

## 6. 解的意義

[▶ 1:08:30](https://youtu.be/HE_REfJXhYQ?t=4110)

### 6.1 用連續座標 $x$ 表示：波長 $2L/p$

[▶ 1:09:00](https://youtu.be/HE_REfJXhYQ?t=4140)

- 相鄰粒子間距 $l$，整條鏈長 $L$。間隔共 $N + 1$ 個：$L = \left(N + 1\right)l$。
- 用連續座標表示粒子位置：第 $n$ 個粒子在 $x = nl$。

於是 $\dfrac{n}{N + 1} = \dfrac{nl}{L} = \dfrac{x}{L}$，(9) 變成

$$
a^{(p)}\left(x\right) = A_p\sin\frac{p\pi x}{L}
$$

這是空間上的正弦變化。**波長** $\lambda$：$x$ 前進 $\lambda$ 時相位差 $2\pi$，

$$
\frac{p\pi\lambda}{L} = 2\pi \quad \Longrightarrow \quad \lambda = \frac{2L}{p}
$$

- $p = 1$：$\lambda = 2L$，整條鏈是**半個波長**。所有粒子同方向位移（中間最大），以 $\omega_1$ 一起振動。
- $p = 2$：$\lambda = L$，整條鏈是一個波長。左半往一邊、右半往另一邊，以 $\omega_2$ 振動。
- $p = 3$：$\lambda = 2L/3$。兩側往右時中間往左，以 $\omega_3$ 振動。

（記得縱向畫的位移實際上是**橫向**的運動。）

### 6.2 $N = 9$ 的例子

[▶ 1:16:55](https://youtu.be/HE_REfJXhYQ?t=4615)

9 個粒子，第 10 號是牆：

| $p$ | 振幅 $a_n$ | 基準振動數 |
|---|---|---|
| 1 | $A_1\sin\dfrac{n\pi}{10}$ | $\omega_1 = 2\sqrt{K}\sin\dfrac{\pi}{20}$ |
| 2 | $A_2\sin\dfrac{n\pi}{5}$ | $\omega_2 = 2\sqrt{K}\sin\dfrac{\pi}{10}$ |
| 3 | $A_3\sin\dfrac{3n\pi}{10}$ | $\omega_3 = 2\sqrt{K}\sin\dfrac{3\pi}{20}$ |
| ⋮ | ⋮ | ⋮ |
| 9 | $A_9\sin\dfrac{9n\pi}{10}$ | $\omega_9 = 2\sqrt{K}\sin\dfrac{9\pi}{20}$ |

- $p = 1$：9 個粒子的位移排成半個正弦波，全部往正方向（右）擺，以 $\omega_1$ 振動。
- $p = 2$：第 5 號是節點，左右兩半反向。
- $p = 3$：第 3、6 號附近是節點。
- 一直到 $p = 9$。

### 6.3 $N = 2$ 的例子

[▶ 1:21:58](https://youtu.be/HE_REfJXhYQ?t=4918)

老師說「自己驗算」。以下是代入的結果：

- $p = 1$：$a_n = A_1\sin\dfrac{n\pi}{3}$ → $a_1 = a_2$（同向、同量），$\omega_1 = 2\sqrt{K}\sin\dfrac{\pi}{6} = \sqrt{K}$。
- $p = 2$：$a_n = A_2\sin\dfrac{2n\pi}{3}$ → $a_2 = -a_1$（反向、同量），$\omega_2 = 2\sqrt{K}\sin\dfrac{\pi}{3} = \sqrt{3K}$。

正是上一回示範的兩個基準振動：同相（$\sqrt{K}$）與反相（$\sqrt{3K}$，比前者快 $\sqrt{3}$ 倍）。和 4.1 的行列式結果一致。

### 6.4 一般振動的表示式

[▶ 1:25:04](https://youtu.be/HE_REfJXhYQ?t=5104)

一般振動是 $N$ 個基準振動的疊加。取實部（實際的振動），第 $n$ 個粒子的位移：

$$
x_n\left(t\right) = \sum_{p=1}^{N}A_p\sin\frac{p\pi n}{N + 1}\cos\left(\omega_pt + \beta_p\right)
$$

$$
= \sum_{p=1}^{N}A_p\sin\frac{p\pi n}{N + 1}\cos\left(2\sqrt{\frac{k}{m}}\,\sin\frac{p\pi}{2\left(N + 1\right)}\,t + \beta_p\right)
$$

- $A_p\sin\dfrac{p\pi n}{N + 1}$：**空間部分**（振幅），空間上是正弦函數。
- $\cos\left(\omega_pt + \beta_p\right)$：**時間振動**，時間上是餘弦函數。
- $A_p$、$\beta_p$ 共 $2N$ 個任意常數（$N$ 個變數 × 二階），由初始條件決定。

> 時間上和空間上都是三角函數形式的振動狀態。

---

## 7. 一頁速查表

**模型**：$N$ 個質量 $m$、$N + 1$ 條彈簧 $k$、兩端固定（$x_0 = x_{N+1} = 0$），$K = k/m$。

$$
\ddot{x}_n = -K\left(-x_{n-1} + 2x_n - x_{n+1}\right), \qquad V = \sum_{n=0}^{N}\frac{1}{2}k\left(x_{n+1} - x_n\right)^2
$$

**方針**：只需基準振動數。假設 $x_n = a_ne^{i\left(\omega t + \beta\right)}$ ⇒ $\omega^2a_n = K\left(2a_n - a_{n-1} - a_{n+1}\right)$。

**解法①**：三對角矩陣（對角 $\omega^2 - 2K$、次對角 $K$），$\det = 0$ ⇒ $\omega^2$ 的 $N$ 次方程式；只有 $N = 2$ 好解：$\left(\omega^2 - K\right)\left(\omega^2 - 3K\right) = 0$。

**解法②**：假設 $a_n = A\sin\left(n\alpha + \phi\right)$。關鍵一步：$\sin\left(\left(n - 1\right)\alpha + \phi\right) + \sin\left(\left(n + 1\right)\alpha + \phi\right) = 2\sin\left(n\alpha + \phi\right)\cos\alpha$ ⇒ $\omega^2 = 4K\sin^2\frac{\alpha}{2}$。

邊界條件：$\phi = 0$，$\alpha_p = \dfrac{p\pi}{N + 1}$，$p = 1, \ldots, N$。

$$
\omega_p = 2\sqrt{\frac{k}{m}}\,\sin\frac{p\pi}{2\left(N + 1\right)}, \qquad a_n^{(p)} = A_p\sin\frac{p\pi n}{N + 1} = A_p\sin\frac{p\pi x}{L}, \qquad \lambda_p = \frac{2L}{p}
$$

**一般解**：$x_n = \sum_{p=1}^{N}A_p\sin\dfrac{p\pi n}{N + 1}\cos\left(\omega_pt + \beta_p\right)$。

---

## 8. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 粒子間距 → 0 的極限 | 第 9 回一維彈性體（棒）的縱振動（連續體） |
| 兩端固定 ⇒ $\sin\left(p\pi x/L\right)$、$\lambda = 2L/p$ | 第 9 回棒、第 10 回弦的基準振動 |
| 基準振動的疊加，係數由初始條件決定 | 第 10 回初始條件決定振幅 → 第 11 回 Fourier 級數 |
| $\omega_p$ 與波長的關係 | 第 13 回分散關係、第 14 回群速度 |

---

## 附：本集一句話總結

> **兩端固定的一維 $N$ 粒子彈簧鏈有 $N$ 個基準振動：第 $p$ 個的位移在空間上排成 $\sin\left(p\pi n/\left(N + 1\right)\right)$ 的正弦波（波長 $2L/p$），角振動數 $\omega_p = 2\sqrt{k/m}\,\sin\left(p\pi/2\left(N + 1\right)\right)$；任何振動都是它們的疊加——求法的關鍵是放棄行列式、從物理圖像猜出正弦形式。**

---

*筆記依據前川覺「振動・波動論」第 8 回講義錄影逐字稿（YouTube 日語自動字幕，1:29:05）整理。板書影格因 YouTube 存取限制本次未核對。*
