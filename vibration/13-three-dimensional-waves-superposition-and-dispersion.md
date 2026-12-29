---
course: 振動・波動論（京都大學全學共通科目，2012 前期，前川覺）
episode: 13
lecture: 第 13 回講義
date: 2012-07-20
video: https://youtu.be/AQuD7EPzW2E
notes: 無指定課本；章節依影片說明欄（§5.4 三次元空間の波、§6.1 重ね合わせと分散）
---

# 第 13 集 · 第 13 回：三維空間的波（平面波、三維波動方程式）、重疊與分散 [▶ 影片](https://youtu.be/AQuD7EPzW2E)

← 上一集：[12](12-wave-equation-dalembert-sine-wave-reflection.md) ｜ [總目錄](README.md) ｜ 下一集：[14](14-beats-group-velocity-and-musical-scale.md) →

> **課程**：振動・波動論（Vibration and Wave Theory），京都大學全學共通科目，2012 年度前期 — 第 13 集
> **講者**：前川覺（人間・環境學研究科 教授）
> **來源**：YouTube 錄影逐字稿（1:26:17，YouTube 日語自動字幕）
> **標記說明**：
> - `【口頭】` 講者口頭補充
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：「波面」聽成「破面」、「近似」聽成「禁止／禁じ」、「正弦波」聽成「制限波」、「波数ベクトル」正確、「演算子」聽成「円山子／塩山子」、「ラプラシアン」聽成「ラプラシアンフィルタ」、「弦」聽成「元」、「弾性体」聽成「男性体」、「気柱」聽成「基柱／地中」、「離散的」聽成「産的／理的」、「多粒子系」聽成「多留死刑」、「連成振動」聽成「連星振動」、「漸近」聽成「前金」、「分散（dispersion）」聽成「ディスパージョン」（正確）、「微視的」聽成「美子的」。以下正文依物理脈絡還原。

> 前半把一維的波推廣到三維：**波面**（相位相同的面）與傳播方向垂直；波面是平面的叫**平面波**，用傳播方向的單位向量 $\boldsymbol{n}$ 寫成 $f\left(\boldsymbol{r}\cdot\boldsymbol{n} - vt\right)$；正弦平面波用**波數向量** $\boldsymbol{k} = k\boldsymbol{n}$ 寫成 $A\cos\left(\boldsymbol{k}\cdot\boldsymbol{r} - \omega t - \phi\right)$；三維波動方程式是 $\partial_t^2u - v^2\nabla^2u = 0$。平面波沿傳播方向看就是一維，所以之後只用一維討論。後半是**分散**：以前的波動方程式只有「鄰居之間的相互作用」，若每個粒子還有**自己的恢復力**（例如示範用的彈簧鏈其實是用線吊著的；金屬中電子被正離子拉住），方程式多一項 $\omega_0^2u$。這時 d'Alembert 解不再成立，正弦波必須滿足 $\omega = \sqrt{v^2k^2 + \omega_0^2}$——相速度隨波數而異，長波快、短波慢，於是**波形會一邊傳播一邊變形**。$\omega$ 與 $k$ 的關係叫**分散關係**，是描述波的最重要的關係之一。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. §5.4 三維空間的波](#1-54-三維空間的波)
  - [1.1 波面、平面波、球面波](#11-波面平面波球面波)
  - [1.2 a) 平面波的表示式](#12-a-平面波的表示式)
  - [1.3 正弦平面波與波數向量](#13-正弦平面波與波數向量)
  - [1.4 b) 三維波動方程式](#14-b-三維波動方程式)
- [2. §6.1 重疊與分散](#2-61-重疊與分散)
  - [2.1 複習：一維波動方程式與正弦波](#21-複習一維波動方程式與正弦波)
  - [2.2 a) 離散系：每個粒子有自己的恢復力](#22-a-離散系每個粒子有自己的恢復力)
  - [2.3 b) 連續體：有個別恢復力與相互作用的波動方程式](#23-b-連續體有個別恢復力與相互作用的波動方程式)
  - [2.4 這個方程式的解](#24-這個方程式的解)
  - [2.5 d'Alembert 解的特徵：形狀不變](#25-dalembert-解的特徵形狀不變)
  - [2.6 非線性分散關係的波：形狀會變](#26-非線性分散關係的波形狀會變)
- [3. 今後的預定](#3-今後的預定)
- [4. 一頁速查表](#4-一頁速查表)
- [5. 與後續集數的連結](#5-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 說明欄章節 |
|---|---|---|
| 三維空間的波、波面 | [▶ 00:00](https://youtu.be/AQuD7EPzW2E?t=0) | §5.4 |
| 平面波的表示式、正弦平面波 | [▶ 05:50](https://youtu.be/AQuD7EPzW2E?t=350) | a) |
| 三維波動方程式 | [▶ 20:21](https://youtu.be/AQuD7EPzW2E?t=1221) | b) |
| 重疊與分散 | [▶ 30:40](https://youtu.be/AQuD7EPzW2E?t=1840) | §6.1 |
| 離散系 | [▶ 39:55](https://youtu.be/AQuD7EPzW2E?t=2395) | a) 離散的な系 |
| 連續體的方程式與解 | [▶ 51:54](https://youtu.be/AQuD7EPzW2E?t=3114) | b) |
| d'Alembert 解的特徵、非線性分散 | [▶ 1:16:18](https://youtu.be/AQuD7EPzW2E?t=4578) | 非直線的分散関係 |
| 今後的預定 | [▶ 1:25:11](https://youtu.be/AQuD7EPzW2E?t=5111) | 今後の予定 |

---

## 1. §5.4 三維空間的波

[▶ 00:00](https://youtu.be/AQuD7EPzW2E?t=0)

到目前為止都是一維的波，這回講我們所住的三維 $xyz$ 空間的波。取傳播方向為 $x$ 軸，三維的波也可以當成一維的波來考慮。

### 1.1 波面、平面波、球面波

[▶ 01:30](https://youtu.be/AQuD7EPzW2E?t=90)

- 想像泳池或浴缸裡的水波（二維）。取前進方向為 $x$ 軸，就可以看成一維的波。
- **同樣高度**的地方：對正弦波來說就是 $\sin$ 裡面（相位）相同的地方。各處都做同樣的微小位移，所以波沿著**垂直於等高線**的方向傳播。
- 二維時是線；三維時是面。例如我說話產生的空氣疏密波，同樣密度的地方構成一個面；聲音幾乎從我嘴這一點發出，所以是**球面**擴散到大家那裡。

**定義**：

- **波面（波面，wave front）**：相位相同（高度相同）的點的集合（三維中是面）。
- 波面與傳播方向**垂直**。
- **平面波（平面波，plane wave）**：波面是平面的波。
- **球面波**：例如從嘴巴發出的聲音，嚴格說是球面波。但**離得非常遠**時，球面的微小彎曲可以近似為平面 → 可以看成平面波。

### 1.2 a) 平面波的表示式

[▶ 05:50](https://youtu.be/AQuD7EPzW2E?t=350)

- 右手系 $xyz$；傳播方向的**單位向量** $\boldsymbol{n}$（$\lvert\boldsymbol{n}\rvert = 1$），波面與 $\boldsymbol{n}$ 垂直，沿 $\boldsymbol{n}$ 前進。
- 波面上任意點的位置向量 $\boldsymbol{r}$。它在 $\boldsymbol{n}$ 方向的分量對波面上所有點都**相同**（波面垂直於 $\boldsymbol{n}$）：

$$
\boldsymbol{r}\cdot\boldsymbol{n} = r\cos\theta = \text{const（在同一波面上）}
$$

- 波面以速度 $v$ 前進 = $\boldsymbol{r}\cdot\boldsymbol{n}$ 這個量以 $vt$ 前進。由 d'Alembert 解的形式：

$$
u\left(\boldsymbol{r}, t\right) = f\left(\boldsymbol{r}\cdot\boldsymbol{n} \mp vt\right)
$$

  - 負號：往 $+\boldsymbol{n}$ 方向的波；正號：往 $-\boldsymbol{n}$ 方向。
  - $f$ 不必是漂亮的正弦波，**任何形狀**都可以；只要相位相同的地方（波面）以速度 $v$ 傳播，就能寫成這種形式。

用分量寫（$\boldsymbol{n} = \left(n_x, n_y, n_z\right)$，$\boldsymbol{r} = \left(x, y, z\right)$）：

$$
u = f\left(n_xx + n_yy + n_zz \mp vt\right)
$$

### 1.3 正弦平面波與波數向量

[▶ 12:10](https://youtu.be/AQuD7EPzW2E?t=730)

若 $f$ 是正弦函數：

$$
u\left(\boldsymbol{r}, t\right) = A\cos\left[k\left(n_xx + n_yy + n_zz \mp vt\right) - \phi\right]
$$

**波數向量（波数ベクトル，wave vector）**：

$$
\boldsymbol{k} = k\boldsymbol{n} = \left(kn_x, kn_y, kn_z\right), \qquad \lvert\boldsymbol{k}\rvert = k = \frac{2\pi}{\lambda}
$$

- 波數 $k = 2\pi/\lambda$（波長的倒數乘 $2\pi$）在波動論中很常用，**請直接背起來**（上一回已推導）。
- $\boldsymbol{k}$ 同時表示**波的前進方向**（$\boldsymbol{n}$）和**波長**（空間週期）——非常重要的物理量。

再令 $\omega = vk$：

$$
u\left(\boldsymbol{r}, t\right) = A\cos\left(\boldsymbol{k}\cdot\boldsymbol{r} \mp \omega t - \phi\right)
$$

（老師寫完才補上初相位 $\phi$。）

**複數指數表示**（[▶ 17:00](https://youtu.be/AQuD7EPzW2E?t=1020)）：

$$
u\left(\boldsymbol{r}, t\right) = \mathrm{Re}\left[Ae^{i\left(\boldsymbol{k}\cdot\boldsymbol{r} \mp \omega t - \phi\right)}\right]
$$

`【口頭】` 用複數指數函數表示波，計算比較輕鬆。將來學**量子力學**時，平面波會突然以 $e^{i\left(\boldsymbol{k}\cdot\boldsymbol{r} - \omega t\right)}$ 的形式出現；它就是從這裡來的。

**球面波**（[▶ 19:30](https://youtu.be/AQuD7EPzW2E?t=1170)）：不是這種形式；整體會帶一個 $1/r$ 的因子，例如 $\dfrac{1}{r}\cos\left(\cdots\right)$。老師省略。

### 1.4 b) 三維波動方程式

[▶ 20:21](https://youtu.be/AQuD7EPzW2E?t=1221)

一維時，從微小部分的運動方程式嚴格推得 $\partial_t^2u - v^2\partial_x^2u = 0$，$v^2$ 依系統（弦、氣柱、彈性棒）而異，而 $v$ 是傳播速度。三維也能同樣從運動方程式推導（每個方向都有波傳遞），老師省略推導，只給結論：

$$
\frac{\partial^2u\left(\boldsymbol{r}, t\right)}{\partial t^2} - v^2\nabla^2u\left(\boldsymbol{r}, t\right) = 0
$$

**運算子**（[▶ 23:30](https://youtu.be/AQuD7EPzW2E?t=1410)）：積分號、微分號這種「作用在函數上、把它變成別的函數」的記號叫**運算子（演算子，operator）**。

- **nabla 運算子** $\nabla$：向量形式的運算子，

$$
\nabla = \left(\frac{\partial}{\partial x}, \frac{\partial}{\partial y}, \frac{\partial}{\partial z}\right)
$$

- $\nabla^2$：向量和自己的**內積**，變成純量：

$$
\nabla^2 = \frac{\partial^2}{\partial x^2} + \frac{\partial^2}{\partial y^2} + \frac{\partial^2}{\partial z^2}
$$

叫 **Laplacian**。所以

$$
\nabla^2u = \frac{\partial^2u}{\partial x^2} + \frac{\partial^2u}{\partial y^2} + \frac{\partial^2u}{\partial z^2}
$$

**退化到一維**：$\boldsymbol{r} \to x$，$u$ 只有 $x$ 成分，$y$、$z$ 的偏微分為 0，只剩 $\partial_x^2u$。三維方程式只是把 $x$ 的偏微分擴展到 $y$、$z$。

**結論**（[▶ 29:00](https://youtu.be/AQuD7EPzW2E?t=1740)）：平面波只要取前進方向為 $x$ 軸，垂直方向（$y$、$z$）在波面上都相同，不必特別考慮——和一維等價（球面波就不能只用 $x$ 表示）。所以三維就講到這裡，之後用**一維的波**討論各種重要性質就夠了。

---

## 2. §6.1 重疊與分散

[▶ 30:40](https://youtu.be/AQuD7EPzW2E?t=1840)

波動方程式是線性的：若 $F\left(x\right)$、$G\left(x\right)$、$H\left(x\right)$ 都是解，$F + G + H$ 也是解（各自代入成立 → 相加代入也是 0）。也就是**波可以重疊**。這回看重疊狀態在現實中還有什麼有趣的性質。

### 2.1 複習：一維波動方程式與正弦波

[▶ 32:30](https://youtu.be/AQuD7EPzW2E?t=1950)

$$
\frac{\partial^2u}{\partial t^2} - v^2\frac{\partial^2u}{\partial x^2} = 0
\tag{1}
$$

（老師：學了波動論，這個式子請記住。）

- d'Alembert 解 $f\left(x \mp vt\right)$ 不論 $f$ 是什麼都滿足 (1)。
- 正弦波：

$$
u = A\cos\left(kx - \omega t - \phi\right) = A\cos\left[k\left(x - \frac{\omega}{k}t\right) - \phi\right]
$$

  是 $f$ 為三角函數的 d'Alembert 解，$v = \omega/k$ 是**相速度**（同樣高度的地方——我們通常看的是波峰——移動的速度）。

- 寫成 $\omega = vk$：
  - $\omega = 2\pi f$（角振動數）：表示**時間的週期性**。（請背起來。）
  - $k = 2\pi/\lambda$（波數）：表示**空間的週期性**。（請背起來。）
  - 時間週期與空間週期的關係 $\omega = vk$：畫成圖是**通過原點、斜率 $v$ 的直線**，斜率就是相速度。

**問題**：身邊所有被我們認為是「波」的東西，都由 (1) 描述嗎？其實**不是**。

### 2.2 a) 離散系：每個粒子有自己的恢復力

[▶ 39:55](https://youtu.be/AQuD7EPzW2E?t=2395)

(1) 是怎麼來的？彈性體的微小部分受到**鄰居**的相互作用（連續體中的 Hooke 定律）；弦的微小部分是兩側張力的差。全都是基於**和鄰居的相互作用**導出的。但還有別的情況，我們同樣會認為是波。

**典型例子**（[▶ 42:30](https://youtu.be/AQuD7EPzW2E?t=2550)）：講連成振動（第 7 回）時拿來的模型，為了消除摩擦是**用線從上面吊著**的（用很細的釣魚線）。嚴格說，吊著的效果是存在的：每個粒子除了彈簧的相互作用，還想回到**自己正下方**的穩定點。線很長、位移很小時，彈簧的效果大得多，可以忽略；但線很短時這個效果就很大。

**$N$ 粒子系**（第 8 回）原本是

$$
m\ddot{x}_n = k\left(x_{n+1} - x_n\right) - k\left(x_n - x_{n-1}\right)
$$

**吊起來**（[▶ 47:00](https://youtu.be/AQuD7EPzW2E?t=2820)）：每個粒子再受單擺的恢復力。線長 $l$、角度 $\theta$：

$$
F = -mg\sin\theta, \qquad \theta = \frac{x_n}{l}
$$

微小位移時 $\sin\theta \approx \theta$：

$$
F \approx -\frac{mg}{l}x_n = -m\omega_0^2x_n, \qquad \omega_0^2 = \frac{g}{l}
$$

單獨一個粒子時就是 $\ddot{x}_n = -\omega_0^2x_n$，以 $\omega_0$ 單振動。所以 $N$ 粒子系的每個粒子都多一項：

$$
m\ddot{x}_n = k\left(x_{n+1} - x_n\right) - k\left(x_n - x_{n-1}\right) - m\omega_0^2x_n
$$

解也會跟著改變。但我們搖它時，仍然認為那是振動、是波。

### 2.3 b) 連續體：有個別恢復力與相互作用的波動方程式

[▶ 51:54](https://youtu.be/AQuD7EPzW2E?t=3114)

推廣到連續體（弦、彈性棒、氣柱）：除了鄰居的 Hooke 型相互作用，每一點**自己**也想回到穩定點。由離散系類推（老師不嚴格推導；離散式除以 $m$ 對應連續式）：

$$
\frac{\partial^2u}{\partial t^2} - v^2\frac{\partial^2u}{\partial x^2} + \omega_0^2u = 0
\tag{2}
$$

- 第一項：加速度（運動方程式「質量 × 加速度」去掉質量）。
- 第二項：來自 Hooke 定律的**相互作用**。
- 第三項：**個別（單獨）的恢復力**。

吊起來的模型搖一搖也是波，所以 (2) 也是一種描述波動的方程式。

**另一個例子：金屬中的電子**（[▶ 56:00](https://youtu.be/AQuD7EPzW2E?t=3360)）：

- 金屬是固體，原子規則排列成**結晶**。原子最外側的電子離開原子的束縛、自由地動來動去——這就是金屬。加電壓時帶負電的電子被拉向正極，電子的流動就是電流（電流方向定義為正電荷流動的方向，所以和電子流動方向相反）。
- 從外部瞬間加一下電壓，讓電子晃動起來：
  - 失去電子的原子帶正電，電子被它以 Coulomb 力拉住 → 相當於**個別的恢復力**。
  - 電子之間也有相互作用（斥力），若能以 Hooke 型近似 → 相當於**相互作用項**。
- 所以這種情況由 (2) 型的方程式描述。

自然界除了 (1) 型的波動方程式，也有 (2) 型的。

### 2.4 這個方程式的解

[▶ 59:57](https://youtu.be/AQuD7EPzW2E?t=3597)

**d'Alembert 解不行**：它滿足 (1)，代進 (2) 前兩項就是 0，剩下 $\omega_0^2u \ne 0$ → **不是 (2) 的解**。

**正弦波在某個條件下可以**（[▶ 1:01:30](https://youtu.be/AQuD7EPzW2E?t=3690)）：代入 $u = A\cos\left(kx - \omega t - \phi\right)$，$\partial_t^2u = -\omega^2u$，$\partial_x^2u = -k^2u$：

$$
\left(-\omega^2 + v^2k^2 + \omega_0^2\right)u = 0
$$

所以只要

$$
\omega = \sqrt{v^2k^2 + \omega_0^2}
$$

正弦波就是 (2) 的解。

- 對照 (1)：$\omega = vk$。新的關係只是多了 $\omega_0^2$；$\omega_0 = 0$ 就回到 $\omega = vk$。
- 任何 $k$ 的正弦波都是解（只要 $\omega$ 跟著取對應的值），所以它們的和也是解：

$$
u\left(x, t\right) = \sum_kA_k\cos\left(kx - \omega_kt - \phi_k\right), \qquad \omega_k = \sqrt{v^2k^2 + \omega_0^2}
$$

  $A_k$ 是重疊的係數（振幅），$\phi_k$ 也可以各自不同；$\omega_k$ 由 $k$ 決定。

**各成分的相速度**（[▶ 1:06:30](https://youtu.be/AQuD7EPzW2E?t=3990)）：相位 $kx - \omega_kt - \phi_k$ 保持常數 ⇒ $k\,dx/dt - \omega_k = 0$：

$$
v_k = \frac{\omega_k}{k}
$$

形式和以前相同，但 $\omega_k$ 必須滿足上面的關係 → **相速度依 $k$ 而不同**。

### 2.5 d'Alembert 解的特徵：形狀不變

[▶ 1:16:18](https://youtu.be/AQuD7EPzW2E?t=4578)

(1) 的情形：任意形狀的波 $f\left(x \mp vt\right)$，時間經過**形狀不變**地傳播。

- 由 Fourier 展開，任意連續函數都能分解成正弦波（基準振動）的和。
- $\omega = vk$ 是直線 → **所有成分以相同的相速度**傳播 → 疊起來的形狀不變。

### 2.6 非線性分散關係的波：形狀會變

[▶ 1:18:42](https://youtu.be/AQuD7EPzW2E?t=4722)

**$\omega\left(k\right) = \sqrt{v^2k^2 + \omega_0^2}$ 的圖**（[▶ 1:09:30](https://youtu.be/AQuD7EPzW2E?t=4170)）：

- $k = 0$：$\omega = \omega_0$。
- $k$ 很大：$\omega_0$ 可忽略，**漸近於直線** $\omega = vk$。
- 所以是一條從 $\left(0, \omega_0\right)$ 出發、漸近於 $\omega = vk$ 的曲線。

**解讀**：

- $k = 2\pi/\lambda$：$k$ 小 = 波長長（平緩的波），$k$ 大 = 波長短（細小的波）。
- 某一個 $k$ 的波對應曲線上的一點 $\left(k, \omega\right)$。它的相速度 $\omega/k$ = **從原點到那一點的直線的斜率**。
- 不同的 $k_1$、$k_2$，斜率不同 → **相速度不同**。

⚠️ 逐字稿缺字：字幕把相速度念成「K÷オガ」，依前面的定義應為 $\omega/k$。

由 $v_k = \omega_k/k = \sqrt{v^2 + \omega_0^2/k^2}$：

- **波長短（$k$ 大）的成分慢**，**波長長（$k$ 小）的成分快**。

**結果**（[▶ 1:20:00](https://youtu.be/AQuD7EPzW2E?t=4800)）：一個任意形狀的波 = 平緩的大波 + 細小的波 + ……。各成分速度不同：大的波跑得快、細小的波落在後面，誇張地畫就是它們**分開**了 → **波形一邊傳播一邊改變**。

- 這叫**波的分散（分散，dispersion）**——波散開的意思。
- $\omega$ 與 $k$ 的關係（那條曲線）叫**分散關係（分散関係，dispersion relation）**或**分散曲線（dispersion curve）**。

**分散關係的重要性**（[▶ 1:22:30](https://youtu.be/AQuD7EPzW2E?t=4950)）`【口頭】`：

- 它把描述時間變動的 $\omega$ 和描述空間變動的 $k$ 連起來，是考慮波時**極其重要**的關係。
- 將來進到原子分子等**微觀世界**、學量子力學時，分散關係是什麼樣子非常重要。
- 海浪、海嘯也一樣：傳遞波的介質有什麼性質，決定運動方程式是 (1) 型還是 (2) 型（有個別恢復力），波可能會分散。
- **地震**：一處發生，不同波長以不同速度傳播。建築系的同學要注意：發源處決定了波形，不代表會以同樣的形狀傳過來。(1) 型時形狀不變，(2) 型（有個別恢復力）時形狀會變——描述這個特徵的就是分散關係。

---

## 3. 今後的預定

[▶ 1:25:11](https://youtu.be/AQuD7EPzW2E?t=5111)

`【口頭】`

- 下週（27 日）再講一次分散，讓大家掌握圖像；那是最後一次課。8 月 3 日考試。
- 老師今年退休；後期只擔任物理實驗，講課就到下週為止，是在京大的最後一堂課。「能健康地講到最後，覺得真好。」

---

## 4. 一頁速查表

**三維的波**

- 波面 = 相位相同的面，垂直於傳播方向；波面為平面 → 平面波（遠處的球面波可近似）。
- 平面波：$u = f\left(\boldsymbol{r}\cdot\boldsymbol{n} \mp vt\right)$（關鍵：同一波面上 $\boldsymbol{r}\cdot\boldsymbol{n}$ 相同）。
- 正弦平面波：$u = A\cos\left(\boldsymbol{k}\cdot\boldsymbol{r} \mp \omega t - \phi\right) = \mathrm{Re}\left[Ae^{i\left(\boldsymbol{k}\cdot\boldsymbol{r} \mp \omega t - \phi\right)}\right]$，$\boldsymbol{k} = k\boldsymbol{n}$，$k = 2\pi/\lambda$，$\omega = vk$。
- 三維波動方程式：$\partial_t^2u - v^2\nabla^2u = 0$，$\nabla^2 = \partial_x^2 + \partial_y^2 + \partial_z^2$（Laplacian）。

**兩種波動方程式**

| | (1) 只有相互作用 | (2) 相互作用 + 個別恢復力 |
|---|---|---|
| 方程式 | $\partial_t^2u - v^2\partial_x^2u = 0$ | $\partial_t^2u - v^2\partial_x^2u + \omega_0^2u = 0$ |
| d'Alembert 解 | 是解 | 不是解 |
| 分散關係 | $\omega = vk$（直線） | $\omega = \sqrt{v^2k^2 + \omega_0^2}$（曲線） |
| 相速度 $\omega/k$ | 全部 $= v$ | $\sqrt{v^2 + \omega_0^2/k^2}$，長波快、短波慢 |
| 波形 | 不變 | 改變（分散） |
| 例 | 弦、彈性棒、氣柱、電磁波 | 吊起來的彈簧鏈（$\omega_0^2 = g/l$）、金屬中的電子 |

關鍵一步：正弦波代入 (2) ⇒ $\left(-\omega^2 + v^2k^2 + \omega_0^2\right)u = 0$。

---

## 5. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 不同 $k$ 的波重疊 | 第 14 回兩個波的重疊 → 拍 |
| 相速度隨 $k$ 變 | 第 14 回群速度 $d\omega/dk$ 與相速度的區別 |
| 分散關係 $\omega\left(k\right)$ | 第 14 回相速度、群速度與分散關係的關係 |

---

## 附：本集一句話總結

> **三維平面波沿前進方向看就是一維的波（$\boldsymbol{k}\cdot\boldsymbol{r} - \omega t$）；若介質中每一點除了和鄰居的相互作用外還有自己的恢復力，分散關係變成 $\omega = \sqrt{v^2k^2 + \omega_0^2}$，不同波長的成分以不同的相速度前進，波形就會一邊傳播一邊散開——這就是分散。**

---

*筆記依據前川覺「振動・波動論」第 13 回講義錄影逐字稿（YouTube 日語自動字幕，1:26:17）整理。板書影格因 YouTube 存取限制本次未核對。*
