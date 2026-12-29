---
course: 振動・波動論（京都大學全學共通科目，2012 前期，前川覺）
episode: 2
lecture: 第 2 回講義
date: 2012-04-20
video: https://youtu.be/VRRgJ4FAkYY
notes: 無指定課本；章節依影片說明欄（§1.3 解法①②、§1.4、§1.5 (1)）
---

# 第 2 集 · 第 2 回：單振動的解法（三角函數、複數指數）與調和振子的能量 [▶ 影片](https://youtu.be/VRRgJ4FAkYY)

← 上一集：[01](01-simple-harmonic-oscillation-and-differential-equations.md) ｜ [總目錄](README.md) ｜ 下一集：[03](03-pendulum-lc-circuit-and-damped-oscillation.md) →

> **課程**：振動・波動論（Vibration and Wave Theory），京都大學全學共通科目，2012 年度前期 — 第 2 集
> **講者**：前川覺（人間・環境學研究科 教授）
> **來源**：YouTube 錄影逐字稿（1:26:46，YouTube 日語自動字幕）
> **標記說明**：
> - `【口頭】` 講者口頭補充
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：「一般解」聽成「一般会／一般回」、「任意定数」聽成「2定数／2位」、「複素共役」聽成「複素協約」、「加法定理」聽成「下方定理」、「位相 $\phi$」聽成「5／ファ」、「$\phi'$」聽成「ダシュ」、「$\omega$」聽成「オメガ／OM／オ」、「運動エネルギー」常聽成「カネテックエネルギー」（kinetic energy）、「等高線」聽成「東校線／登行線」、「調和振動子」聽成「調和振動士／調和心同士」、「静止」聽成「精子」。以下正文依物理脈絡還原。

> 這一集正式解單振動方程式 $\ddot{x} + \omega^2 x = 0$。先用三角函數找到兩個獨立解，組成含兩個任意常數的一般解，並說明 $C_1\sin\omega t + C_2\cos\omega t$ 和 $A\sin\left(\omega t + \alpha\right)$ 是同一個一般解的兩種寫法。接著介紹**複數指數函數法**：複習複數與 Euler 公式，證明「把實方程式換成同形的複數方程式來解，最後取實部或虛部」是合法的，再用 $z = Ae^{pt}$ 的假設把 $n$ 階線性微分方程式化成 $n$ 次代數方程式。後半從能量看單振動：位能（potential）的定義、調和振子的位能與動能、力學能守恆，以及動能與位能的時間平均各為總能量的一半。最後一個例子：鉛直彈簧上的質點仍做單振動，$\omega = \sqrt{k/m}$ 不變。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. §1.3 解法①：三角函數法](#1-13-解法三角函數法)
  - [1.1 一個解不是一般解](#11-一個解不是一般解)
  - [1.2 兩個獨立解 → 一般解](#12-兩個獨立解--一般解)
  - [1.3 兩種一般解寫法等價：$(C_1, C_2)$ 與 $(A, \alpha)$](#13-兩種一般解寫法等價c_1-c_2-與-a-alpha)
- [2. §1.3 解法②：複數指數函數法](#2-13-解法複數指數函數法)
  - [2.1 複數複習](#21-複數複習)
  - [2.2 虛數的指數函數（Euler 公式）](#22-虛數的指數函數euler-公式)
  - [2.3 單振動的複數表示](#23-單振動的複數表示)
  - [2.4 複數解：為什麼可以用複數函數來解](#24-複數解為什麼可以用複數函數來解)
  - [2.5 用 $z = Ae^{pt}$ 解單振動方程式](#25-用-z--aept-解單振動方程式)
  - [2.6 一般的 $n$ 階線性微分方程式 → $n$ 次方程式](#26-一般的-n-階線性微分方程式--n-次方程式)
- [3. §1.4 調和振子的能量](#3-14-調和振子的能量)
  - [3.1 (a) 位能（potential）](#31-a-位能potential)
  - [3.2 (b) 調和振子的位能](#32-b-調和振子的位能)
  - [3.3 (c) 動能](#33-c-動能)
  - [3.4 (d) 總能量與能量守恆](#34-d-總能量與能量守恆)
  - [3.5 (e) 單位時間的平均能量](#35-e-單位時間的平均能量)
  - [3.6 能量隨時間變化的圖](#36-能量隨時間變化的圖)
- [4. §1.5 單振動的例 (1)：吊在彈簧上的質點的上下振動](#4-15-單振動的例-1吊在彈簧上的質點的上下振動)
- [5. 一頁速查表](#5-一頁速查表)
- [6. 與後續集數的連結](#6-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 說明欄章節 |
|---|---|---|
| 三角函數法：獨立解、一般解、兩種寫法等價 | [▶ 00:00](https://youtu.be/VRRgJ4FAkYY?t=0) | §1.3 解法① |
| 複數複習、Euler 公式、單振動的複數表示 | [▶ 10:11](https://youtu.be/VRRgJ4FAkYY?t=611) | §1.3 解法② |
| 複數解的合法性、$z = Ae^{pt}$ 解法 | [▶ 23:50](https://youtu.be/VRRgJ4FAkYY?t=1430) | 複素解、指數関数による解法 |
| 位能、調和振子的位能／動能／總能量 | [▶ 46:20](https://youtu.be/VRRgJ4FAkYY?t=2780) | §1.4 (a)–(d) |
| 單位時間平均能量與能量圖 | [▶ 1:05:36](https://youtu.be/VRRgJ4FAkYY?t=3936) | §1.4 (e) |
| 鉛直彈簧的上下振動 | [▶ 1:20:56](https://youtu.be/VRRgJ4FAkYY?t=4856) | §1.5 (1) |

---

## 1. §1.3 解法①：三角函數法

[▶ 00:00](https://youtu.be/VRRgJ4FAkYY?t=0)

上一回由 Hooke 定律得到單振動的微分方程式（**請記住這個式子就代表單振動**）：

$$
\frac{d^2x}{dt^2} = -\omega^2 x
$$

這是**二階線性微分方程式**。

### 1.1 一個解不是一般解

[▶ 02:00](https://youtu.be/VRRgJ4FAkYY?t=120)

試 $x = C_1\sin\omega t$。微分兩次：

$$
\frac{d^2x}{dt^2} = -C_1\omega^2\sin\omega t = -\omega^2 x
$$

代進去成立，所以是解。但它是一般解嗎？

- 上一回說過：$n$ 階微分方程式的一般解含 $n$ 個任意常數。這是二階，需要 **2 個**。
- $\omega$ 是角振動數（給定的值），$t$ 是變數，真正的任意常數只有 $C_1$ 一個 → **是解，但不是一般解**。

### 1.2 兩個獨立解 → 一般解

[▶ 04:00](https://youtu.be/VRRgJ4FAkYY?t=240)

再試 $x = C_2\cos\omega t$，代入同樣成立，也是解。

- 它和 $C_1\sin\omega t$ **獨立**嗎？把 $\sin\omega t$ 乘上任何常數都不會變成 $\cos\omega t$ → 不是常數倍關係 → 獨立。
- 上一回的性質 2：兩個獨立解相加仍是解。所以

$$
x = C_1\sin\omega t + C_2\cos\omega t
$$

是解，而且含 $C_1$、$C_2$ 兩個任意常數 → **這就是一般解**。

### 1.3 兩種一般解寫法等價：$(C_1, C_2)$ 與 $(A, \alpha)$

[▶ 06:00](https://youtu.be/VRRgJ4FAkYY?t=360)

上一回寫的是 $A\sin\left(\omega t + \alpha\right)$ 的形式，和這裡看起來不一樣。用三角函數的合成可以互換，老師介紹一個簡單的想法：

- $C_1$、$C_2$ 可以取任意實數 ⇔ 點 $\left(C_1, C_2\right)$ 可以是 $C_1C_2$ 平面上的**任意點**。
- 平面上的點也可以用**極座標**表示：長度 $A$、角度 $\alpha$。$A$、$\alpha$ 任意，就能表示平面上任意點。所以換成 $(A, \alpha)$ 仍是兩個任意常數。

$$
C_1 = A\cos\alpha, \qquad C_2 = A\sin\alpha
$$

代回去，用加法定理：

$$
x = A\cos\alpha\,\sin\omega t + A\sin\alpha\,\cos\omega t = A\sin\left(\omega t + \alpha\right)
$$

兩者用等號直接連起來，只是一般解的**表示形式**不同，都含兩個任意常數。

`【口頭】` 這裡因為一眼就看得出 $\sin$、$\cos$ 是解，才用三角函數寫。接下來講一般線性微分方程式的系統解法。

---

## 2. §1.3 解法②：複數指數函數法

[▶ 10:11](https://youtu.be/VRRgJ4FAkYY?t=611)

**複數指數函數法（複素指数関数の方法）**是解線性微分方程式的一般方法。

### 2.1 複數複習

[▶ 11:23](https://youtu.be/VRRgJ4FAkYY?t=683)

| 名稱 | 定義 |
|---|---|
| 複數 | $z = u + iv$，$u, v$ 為實數，$i = \sqrt{-1}$ |
| 實部（real part） | $\mathrm{Re}\,z = u$ |
| 虛部（imaginary part） | $\mathrm{Im}\,z = v$ |
| 絕對值 | $\lvert z \rvert = r = \sqrt{u^2 + v^2}$ |
| 共軛複數（複素共役，complex conjugate） | $z^* = u - iv$（虛部變號） |
| 共軛乘積 | $z^* z = \left(u - iv\right)\left(u + iv\right) = u^2 + v^2 = \lvert z \rvert^2$ |

**複數平面**：橫軸取實部、縱軸取虛部，$z$ 是座標 $(u, v)$ 的點；$z^*$ 是對實軸的鏡像 $(u, -v)$；$r$ 是點到原點的距離。

**極座標表示**（[▶ 16:00](https://youtu.be/VRRgJ4FAkYY?t=960)）：令 $z$ 與實軸的夾角為 $\phi$，

$$
z = r\left(\cos\phi + i\sin\phi\right)
$$

$\phi$ 叫做 $z$ 的**相位（位相）**（數學上也叫輻角）。

### 2.2 虛數的指數函數（Euler 公式）

[▶ 17:00](https://youtu.be/VRRgJ4FAkYY?t=1020)

$$
e^{i\phi} = \cos\phi + i\sin\phi
$$

$e$ 是自然對數的底。這在數學課學過，可以把 $e^{x}$、$\cos$、$\sin$ 各自做 Taylor 展開比較而證明。於是

$$
z = re^{i\phi}
$$

這是用 $r$ 和 $\phi$ 簡潔表示複數的形式。把 $\phi$ 換成 $-\phi$：

$$
e^{-i\phi} = \cos\phi - i\sin\phi
$$

兩式相加除以 2、相減除以 $2i$：

$$
\cos\phi = \frac{1}{2}\left(e^{i\phi} + e^{-i\phi}\right), \qquad \sin\phi = \frac{1}{2i}\left(e^{i\phi} - e^{-i\phi}\right)
$$

老師要大家**習慣**用指數形式表示複數。

### 2.3 單振動的複數表示

[▶ 20:46](https://youtu.be/VRRgJ4FAkYY?t=1246)

令 $\phi = \omega t + \alpha$：

$$
z = Ae^{i\left(\omega t + \alpha\right)} = A\cos\left(\omega t + \alpha\right) + iA\sin\left(\omega t + \alpha\right)
$$

- 實部 $A\cos\left(\omega t + \alpha\right)$ 是單振動。
- 虛部 $A\sin\left(\omega t + \alpha\right)$ 也是單振動（只是寫成 $\sin$）。
- 幾何上：上一回用圓周運動表示單振動；這裡就是**複數平面上的等速圓周運動**——點 $z$ 以角速度 $\omega$ 繞原點轉，角度是 $\omega t + \alpha$。

### 2.4 複數解：為什麼可以用複數函數來解

[▶ 23:50](https://youtu.be/VRRgJ4FAkYY?t=1430)

**複數函數**：依賴某個實變數 $t$ 的複數值函數

$$
z\left(t\right) = x\left(t\right) + iy\left(t\right)
$$

$x\left(t\right)$、$y\left(t\right)$ 是實函數。

想解的是實函數的方程式（以二階為代表，以下論證對一般線性微分方程式都成立）：

$$
\frac{d^2x}{dt^2} + \omega^2 x = 0
$$

把它換成**同形的複數函數方程式**：

$$
\frac{d^2z}{dt^2} + \omega^2 z = 0
$$

**為什麼這樣可以？**（[▶ 27:00](https://youtu.be/VRRgJ4FAkYY?t=1620)）把 $z = x + iy$ 代入。因為方程式是**線性**（一次式），實部和虛部可以直接分開：

$$
\left(\frac{d^2x}{dt^2} + \omega^2 x\right) + i\left(\frac{d^2y}{dt^2} + \omega^2 y\right) = 0
$$

複數為 0 ⇔ 實部為 0 **且** 虛部為 0，所以

$$
\frac{d^2x}{dt^2} + \omega^2 x = 0 \quad \text{且} \quad \frac{d^2y}{dt^2} + \omega^2 y = 0
$$

- 第一式正是原本想解的方程式。
- 第二式只是函數名字從 $x$ 換成 $y$，數學上是同一個方程式。

> **結論**：把方程式當成複數函數方程式解出 $z$，取它的**實部或虛部**，就得到原本實數方程式的解。

### 2.5 用 $z = Ae^{pt}$ 解單振動方程式

[▶ 31:47](https://youtu.be/VRRgJ4FAkYY?t=1907)

`【口頭】` 微分方程式不像二次方程式有萬用公式：有些解得出、有些解不出；有些花了很長時間才找到解法。目前的做法是把微分方程式分類，每一類有適合的解法（變數變換、級數展開——假設解是多項式形式代入決定係數……）。$n$ 階線性微分方程式這一類的標準解法，就是**用複數函數**，並**假設解的形式**為

$$
z = Ae^{pt}
$$

其中 $A$、$p$ 都是**複數**。這是解線性微分方程式的**常用手段（常套手段）**。

**代入**：$\dfrac{dz}{dt} = pAe^{pt}$，$\dfrac{d^2z}{dt^2} = p^2Ae^{pt}$，所以

$$
A\left(p^2 + \omega^2\right)e^{pt} = 0
$$

- $A = 0$ 會讓 $z \equiv 0$，雖然滿足方程式但沒意義。
- $e^{pt} \ne 0$。
- 所以必須 $p^2 + \omega^2 = 0$，即

$$
p = \pm i\omega
$$

**取 $p = +i\omega$**：$z = Ae^{i\omega t}$。

$A$ 是複數，直接取實部不乾淨。把 $A$ 也寫成極座標形式：複數平面上長度 $a$、角度 $\phi$，

$$
A = ae^{i\phi}
$$

（$a$、$\phi$ 都是實數。）代入，指數相乘 = 指數相加：

$$
z = ae^{i\phi}e^{i\omega t} = ae^{i\left(\omega t + \phi\right)}
$$

**取實部**：

$$
x = \mathrm{Re}\,z = a\cos\left(\omega t + \phi\right)
$$

含 $a$、$\phi$ 兩個任意常數 → 一般解。

**取虛部**（[▶ 42:00](https://youtu.be/VRRgJ4FAkYY?t=2520)）：$y = \mathrm{Im}\,z = a\sin\left(\omega t + \phi\right)$。一個是 $\cos$、一個是 $\sin$，哪個才是一般解？其實**完全等價**：令 $\phi = \phi' + \dfrac{\pi}{2}$（$\phi'$ 也是任意常數），

$$
a\sin\left(\omega t + \phi' + \frac{\pi}{2}\right) = a\cos\left(\omega t + \phi'\right)
$$

和實部的形式相同，只是常數名字不同。兩者各自都是一般解。

### 2.6 一般的 $n$ 階線性微分方程式 → $n$ 次方程式

[▶ 44:00](https://youtu.be/VRRgJ4FAkYY?t=2640)

一般的線性微分方程式

$$
a_n\frac{d^nx}{dt^n} + a_{n-1}\frac{d^{n-1}x}{dt^{n-1}} + \cdots + a_1\frac{dx}{dt} + a_0 x = 0
$$

假設 $z = Ae^{pt}$ 代入。微分 $k$ 次就在前面多出 $p^k$：

$$
\left(a_n p^n + a_{n-1}p^{n-1} + \cdots + a_1 p + a_0\right)Ae^{pt} = 0
\quad \Longrightarrow \quad
a_n p^n + a_{n-1}p^{n-1} + \cdots + a_1 p + a_0 = 0
$$

> 假設解為 $Ae^{pt}$，就能把 **$n$ 階線性微分方程式化成 $p$ 的 $n$ 次方程式**。解出 $p$ 代回去就得到解。這是一般的解法；剛才的單振動是 $n = 2$ 的情形。

---

## 3. §1.4 調和振子的能量

[▶ 46:20](https://youtu.be/VRRgJ4FAkYY?t=2780)

`【口頭】` 能量的實體不容易看見，某種意義上是想像出來的量，但它能用數式定量表示。引入能量（熱力學的熵、電磁學的位勢也類似）可以統一地理解各種現象。單振動用能量看還算簡單；之後的**阻尼振動**、**強制振動**（從外部施力），能量怎麼流動就非常重要。例如**微波爐**就是巧妙利用振動能量、在短時間內加熱物體（之後再講）。

**調和振子（調和振動子，harmonic oscillator）**就是做單振動的系統。

### 3.1 (a) 位能（potential）

[▶ 49:30](https://youtu.be/VRRgJ4FAkYY?t=2970)

**保守力（保存力，conservative force）**：只依賴於粒子**位置**的力。例如彈力 $F = -kx = -m\omega^2 x$、重力 $F = mg$。

- 不是保守力的例子：電流產生磁場、磁場再施力這類現象，力和路徑有關，不能引入純量位能，要用**向量位勢**。
- 對保守力可以引入**位能（ポテンシャル，potential）** $U$：

$$
\boldsymbol{F} = -\operatorname{grad} U = -\nabla U
$$

**梯度（gradient）的意義**（[▶ 53:00](https://youtu.be/VRRgJ4FAkYY?t=3180)）：$U$ 是純量；$\nabla U$ 是以 $\dfrac{\partial U}{\partial x}$、$\dfrac{\partial U}{\partial y}$、$\dfrac{\partial U}{\partial z}$ 為 $x$、$y$、$z$ 分量的向量。

- 把 $U$ 想成山的**等高線**（高度函數）；偏微分是各方向的斜率，$\nabla U$ 指向**坡度方向**。
- 雨滴落在那裡往下流的方向就是 $-\nabla U$。所以「力往位能下降最陡的方向作用」。

**一維**（[▶ 55:30](https://youtu.be/VRRgJ4FAkYY?t=3330)）：$F$ 只依賴 $x$ 時

$$
F = -\frac{dU}{dx}
\quad \Longleftrightarrow \quad
U\left(x\right) = \int_{x_0}^{x}\left(-F\left(x'\right)\right)dx'
$$

- $x_0$ 是**基準點**，位能的值依基準點的取法而變。
- 力 × 微小位移 = 微小**功**。積分有負號 → 這是**抵抗力 $F$**、把粒子從 $x_0$ 移到 $x$ 所需的功。
- 外界做的這份功被儲存在系統裡，這就是**位能（ポテンシャルエネルギー，potential energy）**，也叫**位置能（位置エネルギー）**。

### 3.2 (b) 調和振子的位能

[▶ 59:45](https://youtu.be/VRRgJ4FAkYY?t=3585)

取基準點 $x_0 = 0$，力 $F = -kx = -m\omega^2 x$（$k = m\omega^2$）：

$$
U = \int_0^x m\omega^2 x'\,dx' = \frac{1}{2}m\omega^2 x^2
$$

代入解 $x = A\cos\left(\omega t + \alpha\right)$：

$$
U = \frac{1}{2}m\omega^2A^2\cos^2\left(\omega t + \alpha\right)
$$

位能以 $\cos^2$ 的形式振動。

### 3.3 (c) 動能

[▶ 1:02:27](https://youtu.be/VRRgJ4FAkYY?t=3747)

$$
K = \frac{1}{2}mv^2 = \frac{1}{2}m\left(\frac{dx}{dt}\right)^2
$$

$v = -A\omega\sin\left(\omega t + \alpha\right)$，所以

$$
K = \frac{1}{2}m\omega^2A^2\sin^2\left(\omega t + \alpha\right)
$$

### 3.4 (d) 總能量與能量守恆

[▶ 1:03:43](https://youtu.be/VRRgJ4FAkYY?t=3823)

力學總能量 = 動能 + 位能。兩者前面的係數都是 $\frac{1}{2}m\omega^2A^2$，只差 $\sin^2$ 與 $\cos^2$，相加為 1：

$$
E = K + U = \frac{1}{2}m\omega^2A^2\left[\sin^2\left(\omega t + \alpha\right) + \cos^2\left(\omega t + \alpha\right)\right] = \frac{1}{2}m\omega^2A^2
$$

$m$ 是質量、$\omega$ 是角振動數、$A$ 是振幅，**和時間 $t$ 無關**（常數）→ 調和振子系統內**能量守恆**。

### 3.5 (e) 單位時間的平均能量

[▶ 1:05:36](https://youtu.be/VRRgJ4FAkYY?t=3936)

運動以週期 $T$ 重複，所以只要在一個週期內平均：對一週期積分再除以 $T$。

$$
\langle K \rangle = \frac{1}{T}\int_0^T \frac{1}{2}m\omega^2A^2\sin^2\left(\omega t + \alpha\right)dt
$$

**$\sin^2$ 一週期的積分**（[▶ 1:08:30](https://youtu.be/VRRgJ4FAkYY?t=4110)）：可以用倍角公式化成一次再積分，但老師介紹**看圖**的方法。

- $\sin^2$ 的圖形在 0 和 1 之間起伏。在高度 $\frac{1}{2}$ 畫一條水平線。
- $\frac{1}{2}$ 以上凸出的部分，剛好可以填進 $\frac{1}{2}$ 以下凹下去的部分（兩塊面積相等，圖形對 $\left(\cdot, \frac{1}{2}\right)$ 對稱）。
- 所以 $\sin^2$ 下的面積 = 長 $T$、高 $\frac{1}{2}$ 的長方形面積：

$$
\int_0^T \sin^2\left(\omega t + \alpha\right)dt = \frac{T}{2}
$$

（用倍角公式：$\sin^2\theta = \frac{1}{2}\left(1 - \cos 2\theta\right)$，$\cos 2\theta$ 在一週期內積分為 0，結果相同。）

因此

$$
\langle K \rangle = \frac{1}{T}\cdot\frac{1}{2}m\omega^2A^2\cdot\frac{T}{2} = \frac{1}{4}m\omega^2A^2
$$

位能把 $\sin^2$ 換成 $\cos^2$，只是相位錯開，積分同樣是 $T/2$：

$$
\langle U \rangle = \frac{1}{4}m\omega^2A^2
$$

> **動能的時間平均 = 位能的時間平均 = 總能量的一半**：$\langle K \rangle = \langle U \rangle = \dfrac{1}{2}E$。

### 3.6 能量隨時間變化的圖

[▶ 1:13:56](https://youtu.be/VRRgJ4FAkYY?t=4436)

老師在黑板上畫了兩張對齊的圖：

- 上圖：位移 $x = A\cos\left(\omega t + \alpha\right)$，週期 $T$。
- 下圖（能量都是正的）：
  - 位能 $U = \frac{1}{2}m\omega^2A^2\cos^2\left(\omega t + \alpha\right)$：$x$ 在端點時最大、通過原點時為 0。
  - 動能 $K = \frac{1}{2}m\omega^2A^2\sin^2\left(\omega t + \alpha\right)$：和 $U$ 錯開，通過原點時最大。
  - 總能量 $E = \frac{1}{2}m\omega^2A^2$：水平線（紅）。
  - 平均能量 $\frac{1}{4}m\omega^2A^2$：$E$ 的一半處的水平線（綠）。

重點：

- 能量變化的**週期是振動的一半**（$\cos^2$、$\sin^2$ 的週期是 $T/2$）。
- 位能和動能互相交換，平均值相同，總能量保持常數——這就是振動狀態。

---

## 4. §1.5 單振動的例 (1)：吊在彈簧上的質點的上下振動

[▶ 1:20:56](https://youtu.be/VRRgJ4FAkYY?t=4856)

水平彈簧已經做過。這次彈簧從天花板垂下來（理想彈簧、忽略質量），問：上下振動還是單振動嗎？是什麼樣的單振動？

**設定**：

- 彈簧自然長 $L$，彈簧常數 $k$。掛上質量 $m$ 的質點後伸長 $x_0$ 並靜止。
- **靜止 = 力平衡**：向下重力 $mg$、向上彈力 $kx_0$，所以

$$
mg = kx_0
$$

**運動方程式**（[▶ 1:23:30](https://youtu.be/VRRgJ4FAkYY?t=5010)）：

- 處理這種平衡問題，**取靜止（平衡）位置為原點**，從那裡量的位移叫 $x$，向下為正。
- 運動中：向下仍是 $mg$；向上的彈力要用**相對自然長的伸長量** $x_0 + x$，即 $k\left(x_0 + x\right)$。

$$
m\frac{d^2x}{dt^2} = mg - k\left(x_0 + x\right)
$$

用平衡條件 $mg = kx_0$ 消去 $mg - kx_0$：

$$
m\frac{d^2x}{dt^2} = -kx
\quad \Longrightarrow \quad
\frac{d^2x}{dt^2} = -\frac{k}{m}x = -\omega^2 x
$$

正是單振動方程式：

$$
\omega = \sqrt{\frac{k}{m}}, \qquad T = \frac{2\pi}{\omega} = 2\pi\sqrt{\frac{m}{k}}, \qquad x = A\cos\left(\omega t + \alpha\right)
$$

重力只改變平衡位置，不改變振動的角振動數。

---

## 5. 一頁速查表

**一般解的兩種寫法**

$$
x = C_1\sin\omega t + C_2\cos\omega t = A\sin\left(\omega t + \alpha\right), \qquad C_1 = A\cos\alpha,\ C_2 = A\sin\alpha
$$

關鍵一步：$(C_1, C_2)$ 是平面上任意點 ⇔ 極座標 $(A, \alpha)$ 任意；再用加法定理。

**複數**

- $z = u + iv = re^{i\phi}$，$r = \sqrt{u^2 + v^2}$，$z^*z = \lvert z \rvert^2$。
- Euler：$e^{i\phi} = \cos\phi + i\sin\phi$；$\cos\phi = \frac{1}{2}\left(e^{i\phi} + e^{-i\phi}\right)$，$\sin\phi = \frac{1}{2i}\left(e^{i\phi} - e^{-i\phi}\right)$。

**複數指數函數法**

1. 把實方程式換成同形的複數方程式（合法，因為線性 ⇒ 實部、虛部各自滿足原方程式）。
2. 假設 $z = Ae^{pt}$，代入得 $p$ 的特性方程式（$n$ 階 → $n$ 次）。
3. 單振動：$p^2 + \omega^2 = 0 \Rightarrow p = \pm i\omega$。
4. $A = ae^{i\phi}$ ⇒ $z = ae^{i\left(\omega t + \phi\right)}$，取實部 $x = a\cos\left(\omega t + \phi\right)$。

**能量**

| 量 | 式子 | 時間平均 |
|---|---|---|
| 位能 | $U = \frac{1}{2}m\omega^2x^2 = \frac{1}{2}m\omega^2A^2\cos^2\left(\omega t + \alpha\right)$ | $\frac{1}{4}m\omega^2A^2$ |
| 動能 | $K = \frac{1}{2}m\omega^2A^2\sin^2\left(\omega t + \alpha\right)$ | $\frac{1}{4}m\omega^2A^2$ |
| 總能量 | $E = \frac{1}{2}m\omega^2A^2$（常數） | — |

- 位能定義：$F = -dU/dx$，$U\left(x\right) = \int_{x_0}^{x}\left(-F\right)dx'$（抵抗力所做的功）。
- 關鍵一步：$\int_0^T\sin^2 dt = T/2$（$\frac{1}{2}$ 以上的面積填補 $\frac{1}{2}$ 以下）。

**鉛直彈簧**：以平衡點為原點，$mg = kx_0$ 抵消重力 → $\ddot{x} = -\frac{k}{m}x$，$\omega = \sqrt{k/m}$ 不變。

---

## 6. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| $z = Ae^{pt}$ ⇒ 特性方程式 | 第 3 回阻尼振動（$p$ 有實部 → 衰減）；第 4 回強制振動的齊次解 |
| 複數解取實部 | 第 4 回強制振動的特解；第 5 回 LCR 電路的複數阻抗 |
| 能量、時間平均 | 第 6 回強制振動的能量、吸收能量與共振 |
| 以平衡點為原點 | 第 3 回單擺；第 7 回連成振動（位能極小點附近展開） |

---

## 附：本集一句話總結

> **線性微分方程式可以當成複數方程式來解：假設 $z = Ae^{pt}$ 把它變成代數方程式，最後取實部；單振動的動能與位能互相交換，總能量 $\frac{1}{2}m\omega^2A^2$ 守恆，兩者的時間平均各占一半。**

---

*筆記依據前川覺「振動・波動論」第 2 回講義錄影逐字稿（YouTube 日語自動字幕，1:26:46）整理。板書影格因 YouTube 存取限制本次未核對。*
