---
course: 非線性控制系統（陽明交大機械系，程登湖，106 學年度）
episode: 18
lecture: Lec18（第十週 1/2）
date: Week 10 (1/2)
video: https://youtu.be/h3qKEYl8Ulk
notes: 對應課本 `Khalil` 3rd ed. §14.3 Backstepping（pp. 589–592，Eqs. 14.49–14.52、Lemma 14.2）
---

# 第 18 集 · 第十週 (1/2)：反步法（Backstepping）入門與一階串級系統 [▶ 影片](https://youtu.be/h3qKEYl8Ulk)

← 上一集：[17](17-adaptive-control-implementation-and-signal-chasing.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[19](19-backstepping-robot-manipulator-kinematics-and-dynamics.md) →

> **課程**：非線性控制系統（Nonlinear Control Systems），國立陽明交通大學（原交通大學 106 學年度）機械工程學系 — 第 18 集
> **講者**：程登湖教授
> **來源**：YouTube 錄影逐字稿（30:09，whisper large-v3-turbo，英語為主、偶有中文）＋ 影片投影片／黑板畫面核對 ＋ 課本 `Khalil` 3rd ed. §14.3
> **標記說明**：
> - `【口頭】` 講者口頭補充，投影片沒有
> - `【課本補充】` 指定課本 Khalil 3rd ed. 有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「scalar」聽成「scatter」，「$g\left(x\right) > 0$」聽成「$3x$ is greater than $0$」，「plant」聽成「plane／parent」，「block diagram」聽成「bread diagram」，「exact model knowledge」聽成「easy model knowledge」，「tracking」聽成「tricking／checking」，「time derivative」聽成「titility／titularity」，「Lyapunov function」聽成「double／neural function」，「signal chasing」聽成「signal tracing」，「closed-loop」聽成「cross-through／cross loop」，「stability analysis」聽成「step-of-theity analysis」，「arbitrary initial condition」聽成「正義 unition condition」，「彌補」聽成「逆補」。以下正文均已依投影片與黑板還原。

> 之前的控制問題裡，控制輸入不是直接出現在一階動態，就是微分兩次就出現。但高階串級（strict-feedback）系統裡，真正的控制輸入 $u$ 藏在**很後面**的方程式裡，前面好幾層都看不到 $u$。**反步法（Backstepping）**的想法是一層一層往回設計：先把中間狀態 $y$ 當成**虛擬控制輸入**，設計它該走的期望軌跡 $y_d$；再把下一層 $\dot{y} = u$ 變成追蹤問題，定義誤差 $\eta = y - y_d$，並在真正的控制律 $u$ 裡補上**交叉項（cross term）** $-g\left(x\right)x$，讓兩層的 Lyapunov 導數互相抵消，得到**全域指數穩定（GES）**。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 高階串級系統與為什麼需要反步法](#1-高階串級系統與為什麼需要反步法)
  - [1.1 一般形式（Strict-Feedback 結構）](#11-一般形式strict-feedback-結構)
  - [1.2 為什麼不能直接用之前的做法？](#12-為什麼不能直接用之前的做法)
- [2. 一階積分器反步法：問題設定與系統方塊圖](#2-一階積分器反步法問題設定與系統方塊圖)
  - [2.1 串級系統模型](#21-串級系統模型)
  - [2.2 為什麼不能直接把 $y$ 當成 $u$？](#22-為什麼不能直接把-y-當成-u)
- [3. 反步法控制器設計（兩層分解）](#3-反步法控制器設計兩層分解)
  - [3.1 System 1：設計虛擬控制器 $y_d$](#31-system-1設計虛擬控制器-y_d)
  - [3.2 定義追蹤誤差 $\eta$ 與 System 1 閉迴路動態](#32-定義追蹤誤差-eta-與-system-1-閉迴路動態)
  - [3.3 System 2：設計真正的控制器 $u$](#33-system-2設計真正的控制器-u)
- [4. 穩定性分析：交叉項如何互相抵消](#4-穩定性分析交叉項如何互相抵消)
  - [4.1 複合 Lyapunov 函數與 GES 證明](#41-複合-lyapunov-函數與-ges-證明)
  - [4.2 從分析倒推設計：控制律三項的角色](#42-從分析倒推設計控制律三項的角色)
- [5. 一頁速查表](#5-一頁速查表)
- [6. 與後續集數的連結](#6-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本 |
|---|---|---|
| 高階串級系統的一般形式與動機 | [▶ 00:00](https://youtu.be/h3qKEYl8Ulk?t=0) | `Khalil` §14.3（p. 595，strict-feedback） |
| 一階串級系統模型與方塊圖 | [▶ 03:50](https://youtu.be/h3qKEYl8Ulk?t=230) | `Khalil` §14.3（pp. 589–590，Eqs. 14.49–14.50） |
| 虛擬控制輸入 $y_d$ 與初始條件落差 | [▶ 08:34](https://youtu.be/h3qKEYl8Ulk?t=514) | `Khalil` §14.3（p. 589） |
| 輔助誤差 $\eta = y - y_d$ 與兩層閉迴路動態 | [▶ 16:32](https://youtu.be/h3qKEYl8Ulk?t=992) | `Khalil` §14.3（p. 590） |
| 真正控制律 $u$、交叉項抵消與 GES 證明 | [▶ 21:59](https://youtu.be/h3qKEYl8Ulk?t=1319) | `Khalil` §14.3（pp. 590–592，Eq. 14.52、Lemma 14.2） |

---

## 1. 高階串級系統與為什麼需要反步法

### 1.1 一般形式（Strict-Feedback 結構）

[▶ 00:00](https://youtu.be/h3qKEYl8Ulk?t=0) 投影片給出反步法處理的高階動態系統一般形式（影格 `18/00030.jpg`、`18/00330.jpg`）：

$$
\begin{aligned}
\dot{x} &= f\left(x\right) + g\left(x\right)y_1 && \text{（不含 } y_2, y_3, \dots\text{）} \\
\dot{y}_1 &= f\left(x, y_1\right) + g\left(x, y_1\right)y_2 && \text{（不含 } y_3, y_4, \dots\text{）} \\
\dot{y}_2 &= f\left(x, y_1, y_2\right) + g\left(x, y_1, y_2\right)y_3 && \text{（不含 } y_4, y_5, \dots\text{）} \\
&\ \ \vdots \\
\dot{y}_k &= f\left(x, y_1, y_2, \dots, y_k\right) + g\left(x, y_1, y_2, \dots, y_k\right)u
\end{aligned}
$$

- **目標（投影片）**：調節問題 $x \to 0$ as $t \to \infty$（【口頭】老師在投影片旁也寫了更一般的追蹤目標 $x \to x_d$）。
- **結構特徵**：每一層只依賴「自己和更前面的狀態」，以及「下一層的單一狀態」——這就是下三角（strict-feedback）串級結構；真正的控制輸入 $u$ 只出現在**最後一條方程式** $\dot{y}_k$。

> 【課本補充】`Khalil` §14.3（p. 595）把這種下三角形式稱為**嚴格回授系統**（strict-feedback systems）；第 18 集先從最簡單的 $k = 1$、且第二層為純積分器 $\dot{y} = u$ 的情形開始，這在課本裡稱為**積分器反步法**（integrator backstepping，pp. 589–592）。

### 1.2 為什麼不能直接用之前的做法？

[▶ 01:03](https://youtu.be/h3qKEYl8Ulk?t=63) 如果直接看著最後一條方程式設計 $u$，最多只知道怎麼讓 $y_k$ 去追蹤某個期望訊號 $y_{kd}$；但我們真正要控制的是最前面的 $x$，而第一條、第二條方程式裡根本看不到 $u$。

[▶ 02:40](https://youtu.be/h3qKEYl8Ulk?t=160) 老師拿前面幾集的適應控制（Euler–Lagrange 系統）作對比：

| 系統 | 控制輸入出現在哪裡 | 怎麼切入 |
|---|---|---|
| Euler–Lagrange（[第 14](14-euler-lagrange-tracking-control-with-exact-model-knowledge.md)–[17 集](17-adaptive-control-implementation-and-signal-chasing.md)） | 二階導數 $\ddot{q}$ | 定義 $r = \dot{e} + \alpha e$，對 $V = \frac{1}{2}mr^2$ 求導即出現 $m\dot{r}$ 與 $\tau$ |
| 高階串級系統（本集） | 藏在 $k+1$ 層之後的 $\dot{y}_k$ | 無法一次帶入 $u$，必須逐層**往回推步（backstepping）** |

[▶ 04:32](https://youtu.be/h3qKEYl8Ulk?t=272) 若只有兩層（$\dot{x} = f\left(x\right) + g\left(x\right)y$、$\dot{y} = u$），勉強可以對第一式再微一次把 $\dot{y} = u$ 塞進去；但層數一多，反覆微分會非常複雜，因此需要系統化的**反步法**。

---

## 2. 一階積分器反步法：問題設定與系統方塊圖

### 2.1 串級系統模型

[▶ 03:50](https://youtu.be/h3qKEYl8Ulk?t=230) 本集聚焦在最基本的一階積分器串級系統（影格 `18/00255.jpg`、`18/00480.jpg`）：

$$
\begin{cases}
\dot{x} = f\left(x\right) + g\left(x\right)y, & g\left(x\right) > 0 \\
\dot{y} = u
\end{cases}
$$

- **狀態**：純量 $x, y \in \mathbb{R}$。
- **控制輸入**：純量 $u \in \mathbb{R}$。
- **假設**：$f\left(x\right)$、$g\left(x\right)$ 完全已知（EMK），且 $g\left(x\right) > 0$（不會為零，因此可以除）。
- **控制目標**：$x \to 0$ as $t \to \infty$（調節問題）。

[▶ 05:41](https://youtu.be/h3qKEYl8Ulk?t=341) 投影片把整個受控體（plant）拆成兩個**串級子系統（cascade system）**（影格 `18/00480.jpg`）：

```text
         ┌── System 2 ──┐      ┌─────────────── System 1 ───────────────┐
  u ────►│      ∫       │──y──►│  g(x)  ──►( + )──►  ∫  ──┬──► x        │
         └──────────────┘      │             ▲            │             │
                               │             └── f(·) ◄───┘             │
                               └────────────────────────────────────────┘
```

- **System 1**：$\dot{x} = f\left(x\right) + g\left(x\right)y$，輸入是中間狀態 $y$，輸出是 $x$。
- **System 2**：$\dot{y} = u$，輸入是真正的控制量 $u$，輸出是 $y$。

### 2.2 為什麼不能直接把 $y$ 當成 $u$？

[▶ 08:34](https://youtu.be/h3qKEYl8Ulk?t=514) 如果先只看 System 1，而且假裝 $y$ 就是我們能隨意指定的控制輸入，因為模型已知且 $g\left(x\right) > 0$，直接用[第 12 集](12-feedback-linearization-and-high-gain-control.md)的回授線性化就能寫出：

$$
y_d = \frac{1}{g\left(x\right)}\left(-f\left(x\right) - k_1 x\right), \qquad k_1 > 0
$$

只要 $y$ 真的等於 $y_d$，就有 $\dot{x} = -k_1 x$，$x$ 會從任意初始條件（例如 $x\left(0\right) = 3$）收斂到 $0$。

【口頭】[▶ 11:17](https://youtu.be/h3qKEYl8Ulk?t=677) **但 $y$ 不是 $u$，物理上控制的是 $\dot{y}$ 而不是 $y$！** 老師用位置與速度（或位置與加速度）作比喻：

- System 1 要求 $y\left(t\right)$ 立刻等於由 $x\left(t\right)$ 決定的函數 $y_d\left(x\right)$；但真實系統裡，$y\left(0\right)$ 可以是**任意初始條件**（例如 $y\left(0\right) = 8$），不一定剛好等於把 $x\left(0\right) = 3$ 代進去算出的 $y_d\left(0\right)$。
- 既然無法強迫 $y$ 在 $t = 0$ 就剛好站在 $y_d\left(0\right)$，這個落差（gap）就要靠 System 2 來**彌補**：把 $y_d$ 視為 System 2 的**期望軌跡**，讓 $u$ 控制 $y$ 去**追蹤** $y_d$。

| 子系統 | 問題性質 | 控制量 | 目標 |
|---|---|---|---|
| System 1 | 調節問題（regulation） | 虛擬控制輸入 $y_d$（輔助訊號，非實體） | $x \to 0$ |
| System 2 | 追蹤問題（tracking） | 真正控制輸入 $u$（實體馬達／致動器） | $y \to y_d$（即 $\eta \to 0$） |

---

## 3. 反步法控制器設計（兩層分解）

### 3.1 System 1：設計虛擬控制器 $y_d$

[▶ 16:32](https://youtu.be/h3qKEYl8Ulk?t=992) 先把 $y_d$ 設計為虛擬控制器（virtual controller，影格 `18/01680.jpg`）：

$$
\boxed{y_d = \frac{1}{g\left(x\right)}\left(-f\left(x\right) - k_1 x\right)}, \qquad k_1 > 0
$$

> ⚠️ 投影片符號說明：投影片 `18/01680.jpg` 第 2 步寫的是 $k$，第 3、7 步改寫成 $k_1$（黑板寫 $k$）。為與第 2 層增益 $k_2$ 區分，本文統一記為 $k_1 > 0$。

### 3.2 定義追蹤誤差 $\eta$ 與 System 1 閉迴路動態

[▶ 16:32](https://youtu.be/h3qKEYl8Ulk?t=992) 定義 System 2 的追蹤誤差（輔助誤差變數）：

$$
\boxed{\eta \triangleq y - y_d}
$$

> ⚠️ 黑板更正：黑板在約 [▶ 18:00](https://youtu.be/h3qKEYl8Ulk?t=1080)（影格 `18/01080.jpg`）一開始誤寫成 $\eta \triangleq y_d - y$，但隨後配出 $+g\left(x\right)\eta$；老師在 19:15 前（影格 `18/01155.jpg`、`18/01230.jpg`）已自行把黑板改回 $\eta \triangleq y - y_d$，與投影片（影格 `18/01680.jpg`）一致。

對 System 1 做**加減同一項** $g\left(x\right)y_d$（不改變原動態）：

$$
\begin{aligned}
\dot{x} &= f\left(x\right) + g\left(x\right)y - g\left(x\right)y_d + g\left(x\right)y_d \\
&= f\left(x\right) + g\left(x\right)\underbrace{\left(y - y_d\right)}_{\eta} + g\left(x\right)y_d
\end{aligned}
$$

代入虛擬控制器 $y_d = \dfrac{1}{g\left(x\right)}\left(-f\left(x\right) - k_1 x\right)$，其中的 $f\left(x\right)$ 剛好消掉，得到 **System 1 的閉迴路誤差動態（CLES 1）**（[▶ 19:12](https://youtu.be/h3qKEYl8Ulk?t=1152)）：

$$
\boxed{\dot{x} = -k_1 x + g\left(x\right)\eta}
$$

- 如果 $y$ 已經完全追上 $y_d$（$\eta = 0$），上式就退化成線性穩定系統 $\dot{x} = -k_1 x$。
- 當 $\eta \ne 0$ 時，多出來一項 $+g\left(x\right)\eta$，它看起來像個「壞項」，但接下來會由 System 2 的交叉項抵消。

### 3.3 System 2：設計真正的控制器 $u$

[▶ 20:50](https://youtu.be/h3qKEYl8Ulk?t=1250) 寫出 System 2 的開迴路追蹤誤差動態：

$$
\dot{\eta} = \dot{y} - \dot{y}_d = u - \dot{y}_d
$$

這裡真正實體存在的控制輸入 $u$ 出現了。設計**真正的控制器**（[▶ 21:59](https://youtu.be/h3qKEYl8Ulk?t=1319)，影格 `18/01680.jpg`）：

$$
\boxed{u = \dot{y}_d - k_2\eta - g\left(x\right)x}, \qquad k_2 > 0
$$

代回開迴路誤差動態，$\dot{y}_d$ 消掉，得到 **System 2 的閉迴路誤差動態（CLES 2）**：

$$
\boxed{\dot{\eta} = -k_2\eta - g\left(x\right)x}
$$

> 以下**不是逐字稿內容**，是依 `Khalil` §14.3（pp. 590–592，Eq. 14.52）補充的：
> **$\dot{y}_d$ 在實作上怎麼算？** 實務上不需要對 $y_d$ 做數值微分。因為 $y_d$ 是 $x$ 的已知函數，只要 $f\left(x\right)$、$g\left(x\right)$ 可微（$C^1$），由連鎖律直接解析計算：
> $$
> \dot{y}_d = \frac{\partial y_d}{\partial x}\dot{x} = \frac{\partial y_d}{\partial x}\left[f\left(x\right) + g\left(x\right)y\right]
> $$
> 這只用到可量測的狀態 $x, y$ 與已知函數 $f, g$，對應 `Khalil` Eq. (14.52)：
> $$
> u = \frac{\partial\phi}{\partial\eta}\left[f\left(\eta\right) + g\left(\eta\right)\xi\right] - \frac{\partial V}{\partial\eta}g\left(\eta\right) - k\left[\xi - \phi\left(\eta\right)\right]
> $$
> （課本把這裡的 $x, y, y_d, \eta$ 分別記成 $\eta, \xi, \phi\left(\eta\right), z$，且 $V\left(x\right) = \frac{1}{2}x^2$ 時 $\frac{\partial V}{\partial x}g\left(x\right) = g\left(x\right)x$，兩邊完全吻合。）

---

## 4. 穩定性分析：交叉項如何互相抵消

### 4.1 複合 Lyapunov 函數與 GES 證明

[▶ 23:51](https://youtu.be/h3qKEYl8Ulk?t=1431) 目標是讓 $x \to 0$ 且 $\eta \to 0$，因此把兩個誤差都放進**複合 Lyapunov 函數**（影格 `18/01605.jpg`、`18/01680.jpg`）：

$$
V\left(x, \eta\right) = \frac{1}{2}x^2 + \frac{1}{2}\eta^2
$$

$V$ 對 $\left(x, \eta\right)$ 是正定（PD）且徑向無界。對時間微分並代入兩條閉迴路誤差動態（CLES 1 與 CLES 2）：

$$
\begin{aligned}
\dot{V} &= x\dot{x} + \eta\dot{\eta} \\
&= x\left(-k_1 x + g\left(x\right)\eta\right) + \eta\left(-k_2\eta - g\left(x\right)x\right) \\
&= -k_1 x^2 \underbrace{+ x g\left(x\right)\eta - \eta g\left(x\right)x}_{= 0\text{（交叉項抵消）}} - k_2\eta^2 \\
&= -k_1 x^2 - k_2\eta^2
\end{aligned}
$$

- $\dot{V}$ 是負定（ND），因此 $x \to 0$ 且 $\eta \to 0$。
- 投影片結論標為 **GES（全域指數穩定）**（影格 `18/01680.jpg` 第 7 步）。
- [▶ 24:24](https://youtu.be/h3qKEYl8Ulk?t=1464) 老師亦提醒，可再用 **signal chasing** 確認 $u$ 等所有訊號都有界。

> 以下**不是逐字稿內容**，是依 Lyapunov 理論補完的細節：
> 1. **為何確實是 GES**：取 $\lambda = 2\min\left(k_1, k_2\right) > 0$，就有
>    $$
>    \dot{V} = -k_1 x^2 - k_2\eta^2 \le -\lambda\left(\frac{1}{2}x^2 + \frac{1}{2}\eta^2\right) = -\lambda V
>    $$
>    因此 $\left\|\left[x\left(t\right), \eta\left(t\right)\right]^T\right\| \le \left\|\left[x\left(0\right), \eta\left(0\right)\right]^T\right\|e^{-\frac{\lambda}{2}t}$，平衡點 $\left(x, \eta\right) = \left(0, 0\right)$ 確實全域指數穩定。
> 2. **$y$ 會收斂到哪裡？** 因為 $x \to 0$ 且 $\eta = y - y_d \to 0$，所以 $y \to y_d\left(0\right) = -\dfrac{f\left(0\right)}{g\left(0\right)}$。若 $f\left(0\right) = 0$（如 `Khalil` §14.3 的假設，確保 $\phi\left(0\right) = 0$），則原點 $\left(x, y\right) = \left(0, 0\right)$ 亦全域漸近穩定；若 $f\left(0\right) \ne 0$，$x$ 仍指數收斂到 $0$，而 $y$ 會收斂到抵消 $f\left(0\right)$ 所需的常數平衡值 $-f\left(0\right)/g\left(0\right)$。
> 3. **Signal chasing 檢查 $u \in L_\infty$**：由 $\dot{V} \le 0$ 得 $x, \eta \in L_\infty$。若 $f, g \in C^1$ 且 $g\left(x\right) > 0$，在有界閉區間上 $f\left(x\right), g\left(x\right), 1/g\left(x\right), f'\left(x\right), g'\left(x\right)$ 皆有界，故 $y_d \in L_\infty \Rightarrow y = \eta + y_d \in L_\infty \Rightarrow \dot{x}, \dot{y}_d \in L_\infty \Rightarrow u = \dot{y}_d - k_2\eta - g\left(x\right)x \in L_\infty$。

### 4.2 從分析倒推設計：控制律三項的角色

【口頭】[▶ 26:30](https://youtu.be/h3qKEYl8Ulk?t=1590) 老師特別強調「教學順序」與「實際設計順序」剛好相反：

- **教學上**，為了順暢呈現分析流程，會先寫出控制器再代入 $\dot{V}$。
- **自己設計控制器時**，是**倒過來**的：先把 $u$ 留著，寫到 $\dot{V}$ 這一步，看到 CLES 1 留下一個跨系統的乘積項 $+x g\left(x\right)\eta$，就知道必須在 $u$ 裡補上 $-g\left(x\right)x$，讓乘上 $\eta$ 之後剛好把它消掉。

[▶ 27:05](https://youtu.be/h3qKEYl8Ulk?t=1625) 因此真正的控制律 $u = \dot{y}_d - k_2\eta - g\left(x\right)x$ 裡，每一項各司其職：

| 項 | 名稱 | 功能 |
|---|---|---|
| $\dot{y}_d$ | 前饋項（feedforward） | 抵消開迴路誤差 $\dot{\eta} = u - \dot{y}_d$ 中的期望軌跡變化率 |
| $-k_2\eta$ | 回授項（feedback） | 產生 $-k_2\eta^2$，把追蹤誤差 $\eta$ 拉回零 |
| $-g\left(x\right)x$ | 交叉項（cross term） | 乘上 $\eta$ 後變成 $-\eta g\left(x\right)x$，剛好抵消 System 1 留在 $\dot{V}$ 中的 $+x g\left(x\right)\eta$ |

[▶ 29:09](https://youtu.be/h3qKEYl8Ulk?t=1749) 如果不加交叉項 $-g\left(x\right)x$，$+x g\left(x\right)\eta$ 就會殘留在 $\dot{V}$ 裡成為壞項，擋住全域漸近／指數穩定的證明。

---

## 5. 一頁速查表

| 步驟 | 方程式 | 關鍵想法 |
|---|---|---|
| 串級模型 | $\dot{x} = f\left(x\right) + g\left(x\right)y$，$\dot{y} = u$（$g\left(x\right) > 0$） | $u$ 不在第一式，拆成 System 1 與 System 2 |
| 加減虛擬控制 | $\dot{x} = f\left(x\right) + g\left(x\right)\left(y - y_d\right) + g\left(x\right)y_d$ | 不改變動態，引出追蹤誤差 $\eta \triangleq y - y_d$ |
| 虛擬控制器 | $y_d = \dfrac{1}{g\left(x\right)}\left(-f\left(x\right) - k_1 x\right)$ | 把 System 1 視同回授線性化 |
| CLES 1 | $\dot{x} = -k_1 x + g\left(x\right)\eta$ | 殘留耦合項 $+g\left(x\right)\eta$ |
| System 2 動態 | $\dot{\eta} = u - \dot{y}_d$ | 把 $y \to y_d$ 轉成追蹤控制問題 |
| 真正控制器 | $u = \dot{y}_d - k_2\eta - g\left(x\right)x$ | 前饋 ＋ 回授 ＋ 交叉項抵消 |
| CLES 2 | $\dot{\eta} = -k_2\eta - g\left(x\right)x$ | 耦合項變成 $-g\left(x\right)x$ |
| 穩定性證明 | $V = \frac{1}{2}x^2 + \frac{1}{2}\eta^2 \Rightarrow \dot{V} = -k_1 x^2 - k_2\eta^2$ | 交叉項 $\pm x g\left(x\right)\eta$ 相消 $\Rightarrow$ $\left(x, \eta\right)$ GES |

---

## 6. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 一階積分器反步法與交叉項抵消 | 第 19 集：套用到機器手臂（仍為兩層）；第 20 集：高階（三階）串級系統（老師在 [▶ 29:40](https://youtu.be/h3qKEYl8Ulk?t=1780) 預告未來會談高階情形） |
| 虛擬控制輸入 $y_d$ 與追蹤誤差 $\eta$ | 第 20–22 集：機電系統反步、含干擾強健反步、適應反步 |
| `Khalil` §14.3 Integrator Backstepping | 本集為最簡一階版；課本 Lemma 14.2 允許更一般的 $V\left(\eta\right)$ 與非線性穩定虛擬律 $\phi\left(\eta\right)$ |

---

## 附：本集一句話總結

> **反步法把「控制輸入藏在後面」的串級系統拆成兩層：先用虛擬控制器 $y_d$ 穩住第一層，再讓真正的控制輸入 $u$ 追蹤 $y_d$ 並補上交叉項 $-g\left(x\right)x$，使兩層在複合 Lyapunov 導數中完美抵消。**

---

*筆記依據程登湖教授「非線性控制系統」Lec18 第十週 (1/2) 錄影逐字稿（whisper large-v3-turbo，30:09）、影片投影片／黑板畫面與課本 `Khalil` 3rd ed. §14.3 整理。*
