---
course: 非線性控制系統（陽明交大機械系，程登湖，106 學年度）
episode: 4
lecture: Lec04（第二週 1/2）
date: Week 2
video: https://youtu.be/SX0_NWBI-00
notes: 課堂投影片與黑板（本集未對應 `Khalil` 章節）；NYCU OCW 課程綱要
---

# 第 4 集 · 第二週 (1/2)：非線性系統的可控性與 Lie Bracket [▶ 影片](https://youtu.be/SX0_NWBI-00)

← 上一集：[03](03-equilibrium-stability-phase-portraits-and-controllability.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[05](05-limit-cycles-lipschitz-existence-uniqueness-and-stability.md) →

> **課程**：非線性控制系統（Nonlinear Control Systems），國立陽明交通大學（原交通大學 106 學年度）機械工程學系 — 第 4 集
> **講者**：程登湖教授
> **來源**：YouTube 錄影逐字稿（25:01，whisper large-v3-turbo，英語為主、少量中文）＋ 影片投影片／黑板畫面核對
> **標記說明**：
> - `【口頭】` 講者口頭補充，投影片沒有
> - `【課堂討論】` 講者提問、學生回答
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「controllability」聽成「contrability」，「linearly independent」聽成「nearly independent」，「full rank」聽成「full ring／foreign／flowing／for a rank」，「Lie bracket」聽成「L-bracket／d bracket／lead bracket／deep bracket／landmark」，「$\theta$」聽成「zeta／tidality of theta」，「wriggle」聽成「wiggle」，「slide」聽成「slice」，「special case」聽成「spatial caps」。以下正文均已依投影片與黑板還原。

> 這一集把可控性從線性推廣到非線性：先用**矩陣的秩**複習 $C = \left[B\ AB\ A^2B\ \cdots\right]$，再用「車子能不能轉向」說明非線性可控性的直覺；接著引入 **Lie bracket** $\left[X, Y\right] = Y'X - X'Y$ 當作系統化工具，算出 $\left[g_1, g_2\right]$ 正好是車子的**側向滑移方向**（路邊停車的原理）；最後說明如何用一層層的 bracket 湊出滿秩矩陣，以及判斷時的注意事項。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 複習：矩陣的秩與線性系統可控性](#1-複習矩陣的秩與線性系統可控性)
- [2. 非線性系統的可控性：直覺](#2-非線性系統的可控性直覺)
  - [2.1 $g\left(x\right)$ 不是常數](#21-gleftxright-不是常數)
  - [2.2 兩台車：能不能到任何位置與朝向？](#22-兩台車能不能到任何位置與朝向)
  - [2.3 路邊停車：用允許的動作湊出不允許的動作](#23-路邊停車用允許的動作湊出不允許的動作)
- [3. Lie Bracket 的定義與意義](#3-lie-bracket-的定義與意義)
- [4. 例題：可轉向車輛的 Lie Bracket](#4-例題可轉向車輛的-lie-bracket)
  - [4.1 寫成控制仿射形式](#41-寫成控制仿射形式)
  - [4.2 為什麼 $g_1'$ 是 $3 \times 3$ 矩陣？](#42-為什麼-g_1-是-3-times-3-矩陣)
  - [4.3 計算 $\left[f, g_1\right]$ 與 $\left[f, g_2\right]$](#43-計算-leftf-g_1right-與-leftf-g_2right)
  - [4.4 計算 $\left[g_1, g_2\right]$：側向滑移](#44-計算-leftg_1-g_2right側向滑移)
- [5. 四維例題：後軸固定的車（Wriggle）](#5-四維例題後軸固定的車wriggle)
- [6. 用滿秩判斷可控性](#6-用滿秩判斷可控性)
  - [6.1 逐欄加入 Lie bracket](#61-逐欄加入-lie-bracket)
  - [6.2 秩會隨狀態改變](#62-秩會隨狀態改變)
  - [6.3 必要條件與反對稱性](#63-必要條件與反對稱性)
- [7. 一頁速查表](#7-一頁速查表)
- [8. 與後續集數的連結](#8-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應資料 |
|---|---|---|
| 矩陣的秩、線性可控性複習與三維例題 | [▶ 00:00](https://youtu.be/SX0_NWBI-00?t=0) | 黑板；投影片 Controllability – Linear Systems |
| 非線性可控性的直覺：兩台車、路邊停車 | [▶ 01:50](https://youtu.be/SX0_NWBI-00?t=110) | 投影片 Controllability – Nonlinear Systems |
| Lie bracket 定義與意義 | [▶ 06:40](https://youtu.be/SX0_NWBI-00?t=400) | 同上 |
| 可轉向車輛的完整計算 | [▶ 08:35](https://youtu.be/SX0_NWBI-00?t=515) | 黑板 |
| 四維車輛與 Wriggle | [▶ 19:20](https://youtu.be/SX0_NWBI-00?t=1160) | 投影片 Example 2 |
| 滿秩判斷、必要條件、反對稱性 | [▶ 20:15](https://youtu.be/SX0_NWBI-00?t=1215) | 投影片 Definition 5–6；黑板 |

---

## 1. 複習：矩陣的秩與線性系統可控性

[▶ 00:00](https://youtu.be/SX0_NWBI-00?t=0)

**矩陣的秩（rank）**：矩陣中線性獨立的行（或列）的個數。黑板例子：

$$
A = \begin{bmatrix} 1 & 1 \\ 2 & 2 \end{bmatrix}
\xrightarrow{\ \text{第 2 列} - 2 \times \text{第 1 列}\ }
\begin{bmatrix} 1 & 1 \\ 0 & 0 \end{bmatrix}
\quad\Longrightarrow\quad \mathrm{rank}\left(A\right) = 1
$$

高斯消去後只剩一列不為零。$2 \times 2$ 矩陣要秩等於 $2$ 才叫**滿秩（full rank）**，所以這個 $A$ 不是滿秩。

線性系統 $\dot{x} = Ax + Bu$ 的可控性，就是檢查 $C \triangleq \left[B\ \ AB\ \ A^2B\ \cdots\right]$ 是否滿秩（見[第 03 集](03-equilibrium-stability-phase-portraits-and-controllability.md)）。

**三維例題**（[▶ 01:15](https://youtu.be/SX0_NWBI-00?t=75)）：狀態有三個，所以要看到 $A^2B$：

$$
A = \begin{bmatrix} 0 & 1 & 0 \\ 0 & 0 & 1 \\ 1 & 2 & 3 \end{bmatrix},\qquad
B = \begin{bmatrix} 0 \\ 0 \\ 1 \end{bmatrix}
$$

$$
AB = \begin{bmatrix} 0 \\ 1 \\ 3 \end{bmatrix},\qquad
A^2B = A\left(AB\right) = \begin{bmatrix} 1 \\ 3 \\ 0 + 2 + 9 \end{bmatrix} = \begin{bmatrix} 1 \\ 3 \\ 11 \end{bmatrix}
\quad\Longrightarrow\quad
C = \begin{bmatrix} 0 & 0 & 1 \\ 0 & 1 & 3 \\ 1 & 3 & 11 \end{bmatrix}
$$

$C$ 的秩是 $3$（滿秩），系統可控。投影片在三個行下方分別標 $t = 0$、$\Delta t$、$2\Delta t$，表示每一行代表輸入的影響在那個時間步傳到哪個狀態。

---

## 2. 非線性系統的可控性：直覺

### 2.1 $g\left(x\right)$ 不是常數

[▶ 01:50](https://youtu.be/SX0_NWBI-00?t=110) 考慮**控制仿射系統（affine system）**：

$$
\dot{x} = f\left(x\right) + g\left(x\right)u
$$

線性系統的 $A$、$B$ 是常數；這裡的 $g\left(x\right)$ 會跟著 $x$ 變。輸入 $u$ 改變 $\dot{x}$，$\dot{x}$ 積分後改變 $x$，$x$ 又回頭改變 $f\left(x\right)$ 與 $g\left(x\right)$。投影片寫「$x$ and $u$ are coupled!」，所以不能直接套用 $\left[B\ AB\ \cdots\right]$。

### 2.2 兩台車：能不能到任何位置與朝向？

[▶ 02:35](https://youtu.be/SX0_NWBI-00?t=155) 狀態是 $\left(x, y, \theta\right)$，$u_1$ 是沿車頭方向的線速度，$u_2$ 是轉向角速度。

| | 例 1：只有 $u_1$ | 例 2：有 $u_1$、$u_2$ |
|---|---|---|
| 方程式 | $\dot{x} = u_1\cos\theta,\ \dot{y} = u_1\sin\theta,\ \dot{\theta} = 0$ | $\dot{x} = u_1\cos\theta,\ \dot{y} = u_1\sin\theta,\ \dot{\theta} = u_2$ |
| 能做的動作 | 只能沿一條直線前進、後退 | 前進、後退，加上轉向 |
| 可控？ | **不可控**（朝向改不了，直線以外的點到不了） | **可控** |

**可控的意思**（[▶ 03:30](https://youtu.be/SX0_NWBI-00?t=210)）：找得到一組輸入，讓每一個狀態都能被影響、被帶到想要的值。對車子來說，就是能開到平面上任何位置、任何朝向。

> ⚠️ 逐字稿缺字：[▶ 04:44](https://youtu.be/SX0_NWBI-00?t=284) 字幕寫「any location in the x, y, z plane」。依投影片，狀態是 $\left(x, y, \theta\right)$，應為平面上的任何位置與朝向。

### 2.3 路邊停車：用允許的動作湊出不允許的動作

[▶ 06:00](https://youtu.be/SX0_NWBI-00?t=360) 車子不能直接橫移（投影片標為 forbidden），但可以用四個允許的動作湊出來：

1. 往前開（motion forward）
2. 逆時針轉（rotation counterclockwise）
3. 往後退（motion backward）
4. 順時針轉（rotation clockwise）

最後車子就橫移進停車格了。問題是：**有沒有系統化的方法算出「組合之後能往哪裡動」？** 答案就是 Lie bracket。

---

## 3. Lie Bracket 的定義與意義

[▶ 06:40](https://youtu.be/SX0_NWBI-00?t=400)

> **定義**：對兩個向量場 $X\left(x\right)$、$Y\left(x\right)$，
> $$
> \left[X, Y\right]\left(x\right) \triangleq Y'\left(x\right)X\left(x\right) - X'\left(x\right)Y\left(x\right)
> $$
> 其中 $Y' = \dfrac{\partial Y}{\partial x}$、$X' = \dfrac{\partial X}{\partial x}$ 是對狀態 $x$ 的 Jacobian 矩陣。

**物理意義**（投影片）：the derivative of $Y$ along the flow generated by $X$，也就是「沿著 $X$ 產生的流動方向走時，$Y$ 會改變多少」。

【口頭】$x$ 不能隨便變，必須遵守系統的動態方程式；機器人有機器人的動態，車子有車子的動態，運動都受到限制。

**用在可控性**（[▶ 07:59](https://youtu.be/SX0_NWBI-00?t=479)）：把 $X$、$Y$ 換成 $f$、$g$，一直算

$$
\left[f, g\right],\quad \left[f, \left[f, g\right]\right],\quad \left[g, \left[f, g\right]\right],\ \cdots
$$

每一個都是一個行向量。把它們排成矩陣，直到**滿秩**為止。投影片特地把 $B$、$AB$、$A^2B$ 疊在這些 bracket 上：角色是類似的。

> 以下**不是逐字稿內容**，是依定義推論的：取線性系統 $f\left(x\right) = Ax$、$g = B$（常數），則 $g' = 0$、$f' = A$，所以 $\left[f, g\right] = 0 \cdot Ax - A B = -AB$，再算一次得 $\left[f, \left[f, g\right]\right] = A^2B$。只差正負號，不影響秩，所以 Lie bracket 的判斷法確實包含了線性的 $\left[B\ AB\ A^2B\ \cdots\right]$。

---

## 4. 例題：可轉向車輛的 Lie Bracket

### 4.1 寫成控制仿射形式

[▶ 08:35](https://youtu.be/SX0_NWBI-00?t=515) 黑板把例 2 的狀態記為 $x = \left[x_1\ x_2\ \theta\right]^T \in \mathbb{R}^3$，有兩個輸入，所以寫成

$$
\dot{x} = f\left(x\right) + g_1\left(x\right)u_1 + g_2\left(x\right)u_2
$$

【課堂討論】$g_1$ 是 $u_1$ 的係數、$g_2$ 是 $u_2$ 的係數，沒有其他項，所以 $f = 0$：

$$
f\left(x\right) = 0,\qquad
g_1\left(x\right) = \begin{bmatrix} \cos\theta \\ \sin\theta \\ 0 \end{bmatrix},\qquad
g_2\left(x\right) = \begin{bmatrix} 0 \\ 0 \\ 1 \end{bmatrix}
$$

### 4.2 為什麼 $g_1'$ 是 $3 \times 3$ 矩陣？

[▶ 11:50](https://youtu.be/SX0_NWBI-00?t=710) 【課堂討論】因為微分的意思是

$$
\underbrace{\frac{\partial g_1}{\partial x}}_{?}\ \underbrace{\Delta x}_{3 \times 1} = \underbrace{\Delta g_1}_{3 \times 1}
$$

$3 \times 1$ 的 $\Delta x$ 乘完要變成 $3 \times 1$ 的 $\Delta g_1$，中間只能是 $3 \times 3$。第 1、2、3 行分別乘到 $\Delta x_1$、$\Delta x_2$、$\Delta\theta$，所以三行依序是對 $x_1$、$x_2$、$\theta$ 的偏微分。記 $g_{1i}$ 為 $g_1$ 的第 $i$ 個元素：

$$
g_1' = \frac{\partial g_1}{\partial x} =
\begin{bmatrix}
\dfrac{\partial g_{11}}{\partial x_1} & \dfrac{\partial g_{11}}{\partial x_2} & \dfrac{\partial g_{11}}{\partial \theta} \\[6pt]
\dfrac{\partial g_{12}}{\partial x_1} & \dfrac{\partial g_{12}}{\partial x_2} & \dfrac{\partial g_{12}}{\partial \theta} \\[6pt]
\dfrac{\partial g_{13}}{\partial x_1} & \dfrac{\partial g_{13}}{\partial x_2} & \dfrac{\partial g_{13}}{\partial \theta}
\end{bmatrix}
= \begin{bmatrix} 0 & 0 & -\sin\theta \\ 0 & 0 & \cos\theta \\ 0 & 0 & 0 \end{bmatrix}
$$

### 4.3 計算 $\left[f, g_1\right]$ 與 $\left[f, g_2\right]$

[▶ 15:45](https://youtu.be/SX0_NWBI-00?t=945) 因為 $f = 0$，$f' = \dfrac{\partial f}{\partial x} = 0$（$3 \times 3$ 零矩陣），所以

$$
\left[f, g_1\right] = g_1' f - f' g_1 = 0 - 0 = 0
$$

同理 $\left[f, g_2\right] = 0$。只要 $f = 0$，和 $f$ 做 bracket 永遠是零，得不到新方向，因此要改試 $\left[g_1, g_2\right]$。

### 4.4 計算 $\left[g_1, g_2\right]$：側向滑移

[▶ 17:29](https://youtu.be/SX0_NWBI-00?t=1049) $g_2$ 是常數向量，所以 $g_2' = 0$：

$$
\left[g_1, g_2\right] = g_2' g_1 - g_1' g_2
= 0 - \begin{bmatrix} 0 & 0 & -\sin\theta \\ 0 & 0 & \cos\theta \\ 0 & 0 & 0 \end{bmatrix}\begin{bmatrix} 0 \\ 0 \\ 1 \end{bmatrix}
= \begin{bmatrix} \sin\theta \\ -\cos\theta \\ 0 \end{bmatrix}
$$

**意義**（投影片 The Lie bracket does your job!）：

| 向量場 | 產生的動作 |
|---|---|
| $g_1$ | 前進／後退 |
| $g_2$ | 順時針／逆時針旋轉 |
| $\left[g_1, g_2\right]$ | 沿**垂直車身的方向**移動（slide） |

檢查垂直：$g_1 \cdot \left[g_1, g_2\right] = \cos\theta\sin\theta - \sin\theta\cos\theta = 0$。這正是 2.3 節路邊停車的橫移：單獨開車或轉向都做不到，**交替組合兩者**就做得到。

---

## 5. 四維例題：後軸固定的車（Wriggle）

[▶ 19:20](https://youtu.be/SX0_NWBI-00?t=1160) 投影片 Example 2（cart with fixed rear axis）多了一個狀態。$u_1$ 是驅動（Drive），$u_2$ 是轉向（Steer）；記 $x_3 = \varphi$、$x_4 = \theta$：

$$
\frac{d}{dt}\begin{bmatrix} x_1 \\ x_2 \\ \varphi \\ \theta \end{bmatrix}
= \underbrace{\begin{bmatrix} \cos\left(\varphi + \theta\right) \\ \sin\left(\varphi + \theta\right) \\ \sin\theta \\ 0 \end{bmatrix}}_{g_1\ \text{(Drive)}} u_1
+ \underbrace{\begin{bmatrix} 0 \\ 0 \\ 0 \\ 1 \end{bmatrix}}_{g_2\ \text{(Steer)}} u_2
$$

$g_2$ 是常數，$\dfrac{\partial g_2}{\partial x} = 0$，所以

$$
\left[\text{Steer}, \text{Drive}\right] = \frac{\partial g_1}{\partial x}g_2 - \frac{\partial g_2}{\partial x}g_1
= \begin{bmatrix}
0 & 0 & -\sin\left(x_3 + x_4\right) & -\sin\left(x_3 + x_4\right) \\
0 & 0 & \cos\left(x_3 + x_4\right) & \cos\left(x_3 + x_4\right) \\
0 & 0 & 0 & \cos x_4 \\
0 & 0 & 0 & 0
\end{bmatrix}
\begin{bmatrix} 0 \\ 0 \\ 0 \\ 1 \end{bmatrix}
= \begin{bmatrix} -\sin\left(x_3 + x_4\right) \\ \cos\left(x_3 + x_4\right) \\ \cos x_4 \\ 0 \end{bmatrix}
$$

這個動作叫 **Wriggle**（扭動），【口頭】有點像蛇在扭。再把 Wriggle 和 Drive 組合，就得到**側滑（Slide）**。

> 以下**不是逐字稿內容**，是依定義補算的：老師只口頭說 Wriggle 加 Drive 會得到 Slide，沒有寫算式。令 $W = \left[\text{Steer}, \text{Drive}\right]$，
> $$
> \left[W, \text{Drive}\right] = \frac{\partial g_1}{\partial x}W - \frac{\partial W}{\partial x}g_1 = \begin{bmatrix} -\sin x_3 \\ \cos x_3 \\ 0 \\ 0 \end{bmatrix}
> $$
> 兩個角度都不變，只沿著垂直車身（車身朝向為 $\varphi = x_3$）的方向移動，確實是側滑。而且 $\det\left[\text{Drive}\ \ \text{Steer}\ \ W\ \ \left[W, \text{Drive}\right]\right] = -1 \ne 0$，四個方向在任何狀態都線性獨立。

---

## 6. 用滿秩判斷可控性

### 6.1 逐欄加入 Lie bracket

[▶ 20:15](https://youtu.be/SX0_NWBI-00?t=1215) 老師把可控性講成 **accessibility（可達性）**：能不能用輸入碰得到所有的狀態。投影片的定義是：

> **Accessibility algebra $\mathcal{C}$**：對 $\dot{x} = f\left(x\right) + g_1\left(x\right)u_1 + \cdots + g_m\left(x\right)u_m$，由所有重複的 Lie bracket
> $$
> \left[X_k, \left[X_{k-1}, \left[\cdots, \left[X_2, X_1\right]\cdots\right]\right]\right],\quad k = 1, 2, \dots,\qquad X_i \in \left\{f, g_1, \dots, g_m\right\}
> $$
> 的線性組合構成。
>
> **Accessibility distribution**：$C\left(x\right) = \mathrm{span}\left\{X\left(x\right) \mid X \text{ 是 } \mathcal{C} \text{ 中的向量場}\right\}$。

**做法**：狀態是 $n$ 維，就要找到 $n$ 個線性獨立的行。三維車子的例子，黑板排成

$$
\left[\ \left[g_1, g_2\right]\ \Big|\ \left[g_1, \left[g_1, g_2\right]\right]\ \Big|\ \left[g_2, \left[g_1, g_2\right]\right]\ \Big|\ \cdots\ \right]
$$

【口頭】不是滿秩也別放棄，在前面已有的 bracket 外面再套一層 $g_1$ 或 $g_2$，繼續加行。一旦滿秩，就表示用這兩個輸入可以碰到所有狀態。

> 以下**不是逐字稿內容**，是依上面的定義推論的：老師在黑板只列了行，沒有把數字算完。實際算出來是
> $$
> \left[g_1, \left[g_1, g_2\right]\right] = \begin{bmatrix} 0 \\ 0 \\ 0 \end{bmatrix},\qquad
> \left[g_2, \left[g_1, g_2\right]\right] = \begin{bmatrix} \cos\theta \\ \sin\theta \\ 0 \end{bmatrix} = g_1
> $$
> 所以只看黑板上這三行，秩是 $2$，**不是滿秩**。關鍵是投影片定義裡 $k = 1$ 的項，也就是 **$g_1$、$g_2$ 本身也要放進矩陣**：
> $$
> \det\left[g_1\ \ g_2\ \ \left[g_1, g_2\right]\right]
> = \det\begin{bmatrix} \cos\theta & 0 & \sin\theta \\ \sin\theta & 0 & -\cos\theta \\ 0 & 1 & 0 \end{bmatrix}
> = \cos^2\theta + \sin^2\theta = 1 \ne 0
> $$
> 對任何 $\theta$ 都滿秩，和 2.2 節「例 2 可控」的直覺一致。例 1 只有 $g_1$（$f = 0$），$\left[g_1, g_1\right] = 0$，秩永遠是 $1$，所以不可控。

### 6.2 秩會隨狀態改變

[▶ 22:22](https://youtu.be/SX0_NWBI-00?t=1342) Lie bracket 算出來是狀態的函數。以第 5 節的 Wriggle 為例，$x_3 = x_4 = 0$ 時是 $\left[0\ 1\ 1\ 0\right]^T$，換個狀態數值就不同。因此這個矩陣**可能在某些狀態滿秩、在某些狀態不滿秩**；不滿秩的地方，這個方法就不能保證可控，使用時要留意。

### 6.3 必要條件與反對稱性

[▶ 23:10](https://youtu.be/SX0_NWBI-00?t=1390)

**必要條件**（投影片）：

$$
\left[f, g\right] \notin \mathrm{span}\left\{f, g\right\}
$$

如果 $\left[f, g\right]$ 只是 $f$、$g$ 的線性組合，就沒有產生新方向，系統不可控。老師強調這只是**必要條件，不是充分條件**：成立了也不保證可控。

> 以下**不是逐字稿內容**，是推論的：這個條件是針對單一輸入、狀態維度大於 $2$ 的情形。維度只有 $2$ 時，$f$、$g$ 可能本身就張滿整個空間；多輸入時則要看所有的 bracket，例如本集的車子 $\left[f, g_1\right] = 0$，新方向來自 $\left[g_1, g_2\right]$。

**反對稱性**（[▶ 23:35](https://youtu.be/SX0_NWBI-00?t=1415)）：

$$
\left[f, g\right] = -\left[g, f\right]
$$

*證明*：由定義，

$$
\left[f, g\right] = g'f - f'g,\qquad \left[g, f\right] = f'g - g'f = -\left(g'f - f'g\right) = -\left[f, g\right] \qquad\blacksquare
$$

【口頭】交換兩個輸入的先後順序，只差一個正負號，不為零的元素還是不為零，所以對秩沒有影響。

---

## 7. 一頁速查表

| 概念 | 公式／條件 | 關鍵一步 |
|---|---|---|
| 滿秩 | $n \times n$ 矩陣的秩為 $n$ | 高斯消去後數不為零的列 |
| 線性可控 | $\left[B\ AB\ A^2B\ \cdots\right]$ 滿秩 | 三維系統要算到 $A^2B$ |
| 控制仿射系統 | $\dot{x} = f\left(x\right) + \sum_i g_i\left(x\right)u_i$ | $g_i$ 就是 $u_i$ 的係數；沒有輸入的項歸給 $f$ |
| Lie bracket | $\left[X, Y\right] = Y'X - X'Y$ | 先算 Jacobian（第 $j$ 行是對 $x_j$ 微分），再乘向量 |
| 車子的側滑 | $\left[g_1, g_2\right] = \left[\sin\theta\ \ -\cos\theta\ \ 0\right]^T$ | $g_2' = 0$，只剩 $-g_1'g_2$；與 $g_1$ 內積為 $0$ |
| 非線性可控性判斷 | $g_1, \dots, g_m$ 與各層 bracket 排成的矩陣滿秩 | 不夠就再套一層 bracket；秩會隨狀態 $x$ 改變 |
| 必要條件 | $\left[f, g\right] \notin \mathrm{span}\left\{f, g\right\}$ | 落在 span 裡就沒有新方向；非充分條件 |
| 反對稱性 | $\left[f, g\right] = -\left[g, f\right]$ | 直接代定義，兩項對調 |

---

## 8. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| Lie bracket 與非線性可控性 | 第 05 集（第二週 2/2）：接續本週主題 |
| 線性可控性矩陣 | 第 06 集（第三週）：課綱列有線性化系統的可控性 |
| 控制仿射形式 $\dot{x} = f\left(x\right) + g\left(x\right)u$ | 第 12 集（第七週）：回授線性化 |

---

## 附：本集一句話總結

> **Lie bracket $\left[g_1, g_2\right]$ 算的是「交替使用兩個輸入」所產生的新方向；把原本的方向和這些新方向排在一起，若能滿秩，就表示輸入碰得到所有狀態——車子不能橫移，卻能路邊停車，就是這個道理。**

---

*筆記依據程登湖教授「非線性控制系統」Lec04 第二週 (1/2) 錄影逐字稿（whisper large-v3-turbo，25:01）與影片投影片／黑板畫面整理。*
