---
course: 非線性控制系統（陽明交大機械系，程登湖，106 學年度）
episode: 23
lecture: Lec23（第十四週）
date: Week 14
video: https://youtu.be/TXpP4LD4ADc
notes: 投影片「Design controller (1/4)–(4/4)」（適應反步，version 3）＋ 講義 `DCAL.pdf`（2016-12-15，共 5 頁，本集講到第 2 頁）
---

# 第 23 集 · 第十四週：適應反步法重講與 DCAL 輸出回授控制 [▶ 影片](https://youtu.be/TXpP4LD4ADc)

← 上一集：[22](22-adaptive-backstepping.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[24](24-dcal-stability-global-dcal-and-neural-networks.md) →

> **課程**：非線性控制系統（Nonlinear Control Systems），國立陽明交通大學（原交通大學 106 學年度）機械工程學系 — 第 23 集
> **講者**：程登湖教授
> **來源**：YouTube 錄影逐字稿（23:08，whisper large-v3-turbo，英語為主）＋ 影片投影片／講義／黑板畫面核對
> **標記說明**：
> - `【口頭】` 講者口頭補充，投影片沒有
> - `⚠️ 投影片更正` 投影片或講義的筆誤；寫出原文與修正
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「closed-loop error system」聽成「cross-due／cross-root error／cross-layer system」，「backstepping」聽成「stepping」，「tracking error」聽成「tracking area／tricking air／Trachian Air」，「regression matrix」聽成「regression」，「Lyapunov function」聽成「level function」，「adaptive law」聽成「adaptive load」，「$\dot{V}$」聽成「beta」，「Barbalat's lemma」聽成「Barbaros lemma」，「DCAL」聽成「DECAL」，「Euler–Lagrange」聽成「all the Grange」，「two-joint robot」聽成「two-join robot」，「task space」聽成「text space」，「skew-symmetric」聽成「skews the metric」，「bound」聽成「bond」，「auxiliary signal」聽成「acidity signal」，「$p$-filter」聽成「phi filter」，「open-loop」聽成「open-toe／open-door」。以下正文均已依投影片、講義與黑板還原。

> 這一集分成兩半。前半重講上一集的**適應反步法**例題：難的地方是第二層要微分虛擬控制 $x_{2d}$，微完要把**未知項**和**已知項**重新分組，未知的交給適應律，已知的直接抵消。後半開新主題 **DCAL**：感測器只量得到位置誤差 $e$、量不到速度時，怎麼控制 Euler–Lagrange 系統？做法是設計一個只吃 $e$ 的 **$p$-filter**，用它產生的 $e_f$ 代替速度資訊，再把未知動態沿著**期望軌跡**參數化成 $Y_d\theta$。本集推到開迴路誤差動態 (2) 式為止，控制器留到下一集。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 適應反步法重講](#1-適應反步法重講)
  - [1.1 問題與第一層](#11-問題與第一層)
  - [1.2 第二層：微分虛擬控制](#12-第二層微分虛擬控制)
  - [1.3 重新分組：未知放一邊，已知放一邊](#13-重新分組未知放一邊已知放一邊)
  - [1.4 控制器、適應律與穩定性](#14-控制器適應律與穩定性)
- [2. 為什麼需要輸出回授](#2-為什麼需要輸出回授)
- [3. DCAL 的問題設定](#3-dcal-的問題設定)
  - [3.1 目標與動力學](#31-目標與動力學)
  - [3.2 五條性質](#32-五條性質)
- [4. p-filter：只用位置誤差造出輔助訊號](#4-p-filter只用位置誤差造出輔助訊號)
- [5. 開迴路誤差動態](#5-開迴路誤差動態)
  - [5.1 對 r 微分](#51-對-r-微分)
  - [5.2 拆開科氏力項](#52-拆開科氏力項)
  - [5.3 合併成 (2) 式](#53-合併成-2-式)
- [6. 一頁速查表](#6-一頁速查表)
- [7. 與後續集數的連結](#7-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應材料 |
|---|---|---|
| 適應反步法重講（version 3） | [▶ 00:00](https://youtu.be/TXpP4LD4ADc?t=0) | 投影片 Design controller (1/4)–(4/4) |
| 輸出回授的動機：相機只量到位置 | [▶ 08:08](https://youtu.be/TXpP4LD4ADc?t=488) | 黑板 |
| DCAL 目標、動力學、性質 | [▶ 12:45](https://youtu.be/TXpP4LD4ADc?t=765) | `DCAL.pdf` §1、§2.1–2.2 |
| $p$-filter | [▶ 14:26](https://youtu.be/TXpP4LD4ADc?t=866) | `DCAL.pdf` §2.3 |
| 開迴路誤差動態 (1)、(2) 式 | [▶ 16:07](https://youtu.be/TXpP4LD4ADc?t=967) | `DCAL.pdf` §3 |

---

## 1. 適應反步法重講

### 1.1 問題與第一層

[▶ 00:00](https://youtu.be/TXpP4LD4ADc?t=0) 有些同學推不出第二層的閉迴路誤差系統，所以老師把這題重講一次。系統是（$a, b, c$ 為**未知常數**，$x_1, x_2$ 可量測）：

$$
\begin{cases}
\dot{x}_1 = a\cos^2 t + \left(b + c\right)\left(\sin^2 t + x_1\right) + x_1^2 + x_2 \\
\dot{x}_2 = a^2\cos x_1 + u
\end{cases}
$$

目標是追蹤：$e \triangleq x_1 - x_{1d} \to 0$。

[▶ 01:04](https://youtu.be/TXpP4LD4ADc?t=64) 第一層把未知參數收進 $\theta_1$，並定義 $\eta \triangleq x_2 - x_{2d}$：

$$
Y_1^T = \begin{bmatrix}\cos^2 t & \sin^2 t + x_1\end{bmatrix}, \qquad
\theta_1 = \begin{bmatrix}a \\ b + c\end{bmatrix}
$$

$$
\dot{e} = Y_1^T\theta_1 + x_1^2 + \eta + x_{2d} - \dot{x}_{1d}
$$

虛擬控制器與第一層閉迴路誤差系統（CLES 1）：

$$
\boxed{x_{2d} = -Y_1^T\hat{\theta}_1 - x_1^2 + \dot{x}_{1d} - ke}
\quad\Rightarrow\quad
\boxed{\dot{e} = Y_1^T\tilde{\theta}_1 + \eta - ke}
$$

其中 $\tilde{\theta}_1 = \theta_1 - \hat{\theta}_1$，$k > 0$。

> ⚠️ 投影片更正：
> 1. [▶ 01:39](https://youtu.be/TXpP4LD4ADc?t=99) 老師自己說明舊版寫成 $Y, \theta$ 是筆誤，應為 $Y_1, \theta_1$，因為第二層還有 $Y_2, \theta_2$。
> 2. 投影片有的地方印 $\cos^3\left(t\right)$（$\dot{x}_1$ 與 $Y_2$），有的地方印 $\cos^2\left(t\right)$（$Y_1$）。兩者必須一致。本文依上一集的題目統一用 $\cos^2 t$。

### 1.2 第二層：微分虛擬控制

[▶ 02:13](https://youtu.be/TXpP4LD4ADc?t=133) 第二層比較難，因為 $u$ 除了要補償未知項，還要補償 $\dot{x}_{2d}$：

$$
\dot{\eta} = \dot{x}_2 - \dot{x}_{2d} = a^2\cos x_1 + u - \dot{x}_{2d}
$$

$x_{2d}$ 有四項，逐項微分：

$$
-\dot{x}_{2d} = \dot{Y}_1^T\hat{\theta}_1 + Y_1^T\dot{\hat{\theta}}_1 + 2x_1\dot{x}_1 - \ddot{x}_{1d} + k\left(\dot{x}_1 - \dot{x}_{1d}\right)
$$

[▶ 03:18](https://youtu.be/TXpP4LD4ADc?t=198) **最容易漏的一項**：$Y_1$ 同時是 $x_1$ 和 $t$ 的函數，所以

$$
\boxed{\dot{Y}_1 = \frac{\partial Y_1}{\partial x_1}\dot{x}_1 + \frac{\partial Y_1}{\partial t}}
$$

【口頭】老師說有些同學只寫了第一項，忘了 $\dfrac{\partial Y_1}{\partial t}$。

> 以下**不是逐字稿內容**，是把這題的偏導數算出來：
> $$
> \frac{\partial Y_1}{\partial x_1} = \begin{bmatrix}0 \\ 1\end{bmatrix}, \qquad
> \frac{\partial Y_1}{\partial t} = \begin{bmatrix}-\sin 2t \\ \sin 2t\end{bmatrix}
> $$

### 1.3 重新分組：未知放一邊，已知放一邊

[▶ 03:54](https://youtu.be/TXpP4LD4ADc?t=234) 第一次分組：把所有乘著 $\dot{x}_1$ 的項放在一起。$\dot{x}_1$ 來自開迴路動態，裡面有未知的 $a$、$b + c$；其餘各項都已知。定義

$$
\omega \triangleq \left(\frac{\partial Y_1}{\partial x_1}\right)^T\hat{\theta}_1 + 2x_1 + k
$$

則

$$
\dot{\eta} = a^2\cos x_1 + u + \omega\dot{x}_1 + \left(\frac{\partial Y_1}{\partial t}\right)^T\hat{\theta}_1 + Y_1^T\dot{\hat{\theta}}_1 - \ddot{x}_{1d} - k\dot{x}_{1d}
$$

[▶ 04:54](https://youtu.be/TXpP4LD4ADc?t=294) 第二次分組：代入 $\dot{x}_1$ 展開，未知的進 $Y_2^T\theta_2$，已知的進 $\omega_2$：

$$
\boxed{\dot{\eta} = Y_2^T\theta_2 + \omega_2 + u}
$$

$$
Y_2^T = \begin{bmatrix}\cos x_1 & \cos^2 t\cdot\omega & \left(\sin^2 t + x_1\right)\omega\end{bmatrix}, \qquad
\theta_2 = \begin{bmatrix}a^2 \\ a \\ b + c\end{bmatrix}
$$

$$
\omega_2 = \omega\left(x_1^2 + x_2\right) + \left(\frac{\partial Y_1}{\partial t}\right)^T\hat{\theta}_1 + Y_1^T\dot{\hat{\theta}}_1 - \ddot{x}_{1d} - k\dot{x}_{1d}
$$

> ⚠️ 投影片更正（Design controller (3/4)）：
> 1. $\omega_2$ 裡 $Y_1^T\dot{\hat{\theta}}_1$ 印了**兩次**，依上面的微分只該有**一次**。
> 2. $\omega$ 裡的 $\dfrac{\partial Y_1}{\partial x_1}$ 漏了轉置，乘 $\hat{\theta}_1$ 才會是純量。

[▶ 05:25](https://youtu.be/TXpP4LD4ADc?t=325) 【口頭】這一段的重點就是**重新分組**：未知項交給適應控制，已知項直接在 $u$ 裡補償掉。

### 1.4 控制器、適應律與穩定性

[▶ 06:00](https://youtu.be/TXpP4LD4ADc?t=360) 實體控制器與 CLES 2（影格 `23/00405.jpg`）：

$$
\boxed{u = -Y_2^T\hat{\theta}_2 - \omega_2 - k\eta - e}
\quad\Rightarrow\quad
\boxed{\dot{\eta} = Y_2^T\tilde{\theta}_2 - k\eta - e}
$$

| 項 | 功能 |
|---|---|
| $-Y_2^T\hat{\theta}_2$ | 適應項：估計並補償未知參數 |
| $-\omega_2$ | 抵消已知非線性項 |
| $-k\eta$ | 回授項 |
| $-e$ | 交叉項：抵消第一層留下的 $+e\eta$ |

因為有兩組未知參數，Lyapunov 函數要放兩個 $\tilde{\theta}$：

$$
V = \frac{1}{2}e^2 + \frac{1}{2}\eta^2 + \frac{1}{2}\tilde{\theta}_1^T\Gamma_1^{-1}\tilde{\theta}_1 + \frac{1}{2}\tilde{\theta}_2^T\Gamma_2^{-1}\tilde{\theta}_2
$$

用 $\dot{\tilde{\theta}} = -\dot{\hat{\theta}}$：

$$
\dot{V} = e\left(Y_1^T\tilde{\theta}_1 + \eta - ke\right) + \eta\left(Y_2^T\tilde{\theta}_2 - k\eta - e\right) - \tilde{\theta}_1^T\Gamma_1^{-1}\dot{\hat{\theta}}_1 - \tilde{\theta}_2^T\Gamma_2^{-1}\dot{\hat{\theta}}_2
$$

選適應律

$$
\boxed{\dot{\hat{\theta}}_1 = \Gamma_1 Y_1 e, \qquad \dot{\hat{\theta}}_2 = \Gamma_2 Y_2\eta}
$$

就得到

$$
\dot{V} = -ke^2 - k\eta^2 \le 0 \quad\text{（NSD，因為沒有 } \tilde{\theta}_1, \tilde{\theta}_2\text{）}
$$

再用 [Barbalat 引理](11-uub-and-barbalat-lemma.md)得 $e, \eta \to 0$。

> ⚠️ 投影片更正（影格 `23/00405.jpg`）：第一條適應律印成 $\dot{\hat{\theta}} = \Gamma_1 Ye$，應為 $\dot{\hat{\theta}}_1 = \Gamma_1 Y_1 e$。
>
> ⚠️ 用詞：[▶ 06:32](https://youtu.be/TXpP4LD4ADc?t=392) 老師說「globally asymptotically stable or tracking」。這裡證到的是**全域漸近追蹤**（$e, \eta \to 0$），並沒有證明 $\tilde{\theta}_1, \tilde{\theta}_2 \to 0$，所以不是整個狀態的 GAS。

[▶ 07:02](https://youtu.be/TXpP4LD4ADc?t=422) 【口頭】第二次期中考**不考**這一段，因為閉卷考太難；但希望同學學期後回來複習，以後做研究遇到類似問題可以拿來用。

---

## 2. 為什麼需要輸出回授

[▶ 08:08](https://youtu.be/TXpP4LD4ADc?t=488) 新主題是 **DCAL**，一種 Euler–Lagrange 系統的**輸出回授（output feedback）**控制。

> 以下**不是逐字稿內容**，是名稱說明：講義標題寫「Design Compensation Adaptive Law」，老師也這樣唸。文獻上 DCAL 通常是 **Desired** Compensation Adaptation Law，「desired」指的正是後面沿**期望軌跡**計算的 $Y_d\theta$。

[▶ 08:42](https://youtu.be/TXpP4LD4ADc?t=522) 老師用黑板上的兩軸手臂說明（影格 `23/00630.jpg`、`23/00705.jpg`）：

- 末端點 $x$ 要追蹤任務空間裡的軌跡 $x_d$。
- 感測器是**相機**，它只看得到位置差 $e = x_d - x$。
- 但力矩控制的是加速度，之前的回授項 $\tau = kr + \cdots$ 中，$r$ 需要**速度**資訊。

[▶ 11:38](https://youtu.be/TXpP4LD4ADc?t=698) 需要位置和速度，手上卻只有位置，所以必須想辦法補上速度資訊。用線性系統的寫法就是

$$
y = Cx, \qquad C = \begin{bmatrix}1 & 0 & 0\end{bmatrix}, \qquad
x = \begin{bmatrix}\text{位置} \\ \text{速度} \\ \text{加速度}\end{bmatrix}
$$

| | 狀態回授（state feedback） | 輸出回授（output feedback） |
|---|---|---|
| 控制器能用什麼 | 全部狀態 $q, \dot{q}$ | 只有感測器量得到的 $q$（與 $e$） |
| 例子 | 第 [14](14-euler-lagrange-tracking-control-with-exact-model-knowledge.md)–[17](17-adaptive-control-implementation-and-signal-chasing.md) 集 | DCAL（本集起） |

---

## 3. DCAL 的問題設定

### 3.1 目標與動力學

[▶ 12:45](https://youtu.be/TXpP4LD4ADc?t=765) 目標（影格 `23/00780.jpg`）：

$$
e \triangleq q_d - q \to 0 \quad\text{as } t \to \infty
$$

- **只有 $q, e$ 可量測**；$\dot{q}, \ddot{q}$ 都不行。
- 期望軌跡有界：$q_d, \dot{q}_d, \ddot{q}_d \in \mathcal{L}_\infty$。

動力學：

$$
m\left(q\right)\ddot{q} + V_m\left(q, \dot{q}\right)\dot{q} + G\left(q\right) + F_d\dot{q} = \tau
$$

> ⚠️ 投影片更正（講義第 1 頁，影格 `23/00780.jpg`）：
> 1. 目標印成「as $t \to 0$」，應為 $t \to \infty$。
> 2. 動力學印成 $m\left(q\right)\ddot{q} + V_m\left(q, \dot{q}\right) + \cdots$，漏了乘 $\dot{q}$。講義第 2 頁的 (1) 式寫的就是 $V_m\left(q, \dot{q}\right)\dot{q}$。
> 3. 有界條件只印了 $\dot{q}_d, \ddot{q}_d$；老師口頭說 $q_d$ 也必須有界。

> ⚠️ 符號提醒：這裡 $e = q_d - q$，和第 1 節的 $e = x_1 - x_{1d}$ **正負號相反**。

### 3.2 五條性質

[▶ 13:23](https://youtu.be/TXpP4LD4ADc?t=803) 講義列出（影格 `23/00780.jpg`、`23/00864.jpg`、`23/00868.jpg`）：

| # | 性質 | 式子 |
|---|---|---|
| 1 | $m\left(q\right)$ 正定 | $c_2\lVert\varepsilon\rVert^2 \le \varepsilon^T m\left(q\right)\varepsilon \le c_1\lVert\varepsilon\rVert^2$ |
| 2 | 反對稱（skew-symmetric） | $\varepsilon^T\left(\frac{1}{2}\dot{m} - V_m\right)\varepsilon = 0$ |
| 3 | 交換（switching） | $V_m\left(a, b\right)c = V_m\left(a, c\right)b$ |
| 4 | $V_m$ 有界 | $\lVert V_m\left(q, \dot{q}\right)\rVert \le c_m\lVert\dot{q}\rVert$ |
| 5 | 差值有界 | 見下 |

[▶ 13:54](https://youtu.be/TXpP4LD4ADc?t=834) 【口頭】性質 3 只能交換 $V_m$ 的**第二個**變數：把 $c$ 放進去、$b$ 拿出來。性質 4 的上界也是看第二個變數。

性質 5 是四條「真實值減期望值」的上界：

$$
\begin{aligned}
\left\|m\left(q\right) - m\left(q_d\right)\right\| &\le c_m\left\|e\right\| \\
\left\|V_m\left(q, \dot{q}\right) - V_m\left(q, \dot{q}_d\right)\right\| &\le c_{vm2}\left\|\dot{e}\right\| \\
\left\|G\left(q\right) - G\left(q_d\right)\right\| &\le c_G\left\|e\right\| \\
\left\|F_d\dot{q} - F_d\dot{q}_d\right\| &\le c_F\left\|\dot{e}\right\|
\end{aligned}
$$

> ⚠️ 投影片更正（影格 `23/00868.jpg`）：第 2、4 條右邊在畫面上看起來是 $\left\|e\right\|$，沒有上點。左邊是**速度**的差，所以應為 $\left\|\dot{e}\right\|$。例如 $F_d\dot{q} - F_d\dot{q}_d = -F_d\dot{e}$，位置誤差為零時它也可以不為零。另外性質 4 和性質 5 第 1 條都用了 $c_m$，兩者是不同的常數。

---

## 4. p-filter：只用位置誤差造出輔助訊號

[▶ 14:26](https://youtu.be/TXpP4LD4ADc?t=866) 定義三條式子（影格 `23/00868.jpg`）：

$$
\boxed{
\begin{aligned}
r &= \dot{e} + e + e_f \\
e_f &= -ke + p \\
\dot{p} &= -\left(k + 1\right)p + \left(k^2 + 1\right)e
\end{aligned}
}
$$

- $p$ 是濾波器的狀態，$e_f$ 是為輸出回授而設的輔助訊號。
- [▶ 14:59](https://youtu.be/TXpP4LD4ADc?t=899) **做得出來**：算 $\dot{p}$ 只需要 $e$，而 $e$ 只需要 $q$，沒有違反「只有 $q$ 可量測」的假設。
- [▶ 15:32](https://youtu.be/TXpP4LD4ADc?t=932) 這裡的 $r$ 和第 14 集的 $r = \dot{e} + \alpha e$ **不一樣**，多了 $e_f$。
- [▶ 16:07](https://youtu.be/TXpP4LD4ADc?t=967) 三條是一串的：$r$ 靠 $e_f$，$e_f$ 靠 $p$，$p$ 靠 $e$。實際拿來用的是 $e_f$ 和 $p$。

> 以下**不是逐字稿內容**，是推論的：
> 1. **這組係數怎麼來的？** 把 $\dot{e} = r - e - e_f$ 和 $p = e_f + ke$ 代入 $\dot{e}_f = -k\dot{e} + \dot{p}$，$k^2 e$ 和 $ke$ 全部消掉，只剩
>    $$
>    \dot{e}_f = -kr - e_f + e
>    $$
>    $\left(k + 1\right)$ 和 $\left(k^2 + 1\right)$ 就是為了湊出這條乾淨的式子。$-e_f$ 讓 $e_f$ 自己會衰減，$+e$ 之後可以當交叉項抵消。
> 2. **$e_f$ 為什麼能代替速度？** 從 $e$ 到 $e_f$ 的轉移函數是
>    $$
>    \frac{E_f\left(s\right)}{E\left(s\right)} = \frac{-ks - k + 1}{s + k + 1}
>    $$
>    分子有 $s$（微分），分母有低通濾波，所以 $e_f$ 帶有「濾過的 $-\dot{e}$」的資訊。老師口頭說 $p$ 是模仿加速度；依這條式子，$e_f$ 補的是速度資訊。

---

## 5. 開迴路誤差動態

### 5.1 對 r 微分

[▶ 16:07](https://youtu.be/TXpP4LD4ADc?t=967) 對 $r$ 微分再乘 $m\left(q\right)$：

$$
m\dot{r} = m\ddot{e} + m\dot{e} + m\dot{e}_f
$$

逐項代入：

| 項 | 代入 |
|---|---|
| $m\ddot{e}$ | $m\ddot{q}_d - m\ddot{q} = m\ddot{q}_d + V_m\dot{q} + G + F_d\dot{q} - \tau$ |
| $m\dot{e}$ | $m\left(r - e - e_f\right)$ |
| $m\dot{e}_f$ | $m\left(-k\dot{e} + \dot{p}\right)$ |

再加減同一項 $Y_d\theta$（和為零），得到講義的 (1) 式：

$$
\begin{aligned}
m\left(q\right)\dot{r} ={}& m\left(q\right)\ddot{q}_d + V_m\left(q, \dot{q}\right)\dot{q} + G\left(q\right) + F_d\dot{q} - \tau \\
&+ m\left(q\right)\left(r - e - e_f\right) + m\left(q\right)\left(-k\dot{e} + \dot{p}\right) + Y_d\theta - Y_d\theta
\end{aligned}
\tag{1}
$$

其中 $Y_d$ 是**沿期望軌跡**的回歸矩陣，$\theta$ 是未知參數（[▶ 20:39](https://youtu.be/TXpP4LD4ADc?t=1239)）：

$$
\boxed{Y_d\left(q_d, \dot{q}_d, \ddot{q}_d\right)\theta \triangleq m\left(q_d\right)\ddot{q}_d + V_m\left(q_d, \dot{q}_d\right)\dot{q}_d + G\left(q_d\right) + F_d\dot{q}_d}
$$

也就是把動力學裡每個 $q$ 都換成 $q_d$。

> 以下**不是逐字稿內容**，是推論的：為什麼要用 $Y_d$？一般的回歸矩陣 $Y\left(q, \dot{q}, \cdot\right)$ 含有 $\dot{q}$，輸出回授時算不出來。$Y_d$ 只含期望軌跡，事先就全部知道，所以可以放進控制器。

### 5.2 拆開科氏力項

[▶ 17:41](https://youtu.be/TXpP4LD4ADc?t=1061) $V_m\left(q, \dot{q}\right)\dot{q}$ 裡有量不到的 $\dot{q}$。用 $\dot{q} = \dot{q}_d - \dot{e}$ 與 $\dot{e} = r - e - e_f$ 改寫（影格 `23/01080.jpg`）：

$$
\begin{aligned}
V_m\left(q, \dot{q}\right)\dot{q} &= V_m\left(q, \dot{q}\right)\left(\dot{q}_d - \dot{e}\right) \\
&= V_m\left(q, \dot{q}\right)\left(\dot{q}_d - \left(r - e - e_f\right)\right) \\
&= V_m\left(q, \dot{q}\right)\dot{q}_d - V_m\left(q, \dot{q}\right)r + V_m\left(q, \dot{q}\right)\left(e + e_f\right)
\end{aligned}
$$

> 以下**不是逐字稿內容**，是推論的：多出來的 $-V_m r$ 很有用。之後選 $\frac{1}{2}r^T m r$ 當 Lyapunov 函數的一部分時，它會和 $\frac{1}{2}\dot{m}$ 用性質 2 抵消，和[第 19 集](19-backstepping-robot-manipulator-kinematics-and-dynamics.md)的手法一樣。

> ⚠️ 口誤更正：[▶ 19:32](https://youtu.be/TXpP4LD4ADc?t=1172) 老師說 $r, e, e_f, p$ 都可量測。其實 $r = \dot{e} + e + e_f$ 含有 $\dot{e}$，**$r$ 量不到**；可用的只有 $e, e_f, p$。上面的改寫是為了**分析**，式子裡的 $V_m\left(q, \dot{q}\right)$ 也仍含 $\dot{q}$。所以控制器裡不能直接放 $r$。

### 5.3 合併成 (2) 式

[▶ 20:08](https://youtu.be/TXpP4LD4ADc?t=1208) 把 5.2 代回 (1)，並展開 $-Y_d\theta$ 的四項，讓每一項和對應的「真實值」配成一對：

$$
\boxed{
\begin{aligned}
m\left(q\right)\dot{r} ={}& \left[m\left(q\right) - m\left(q_d\right)\right]\ddot{q}_d + \left[G\left(q\right) - G\left(q_d\right)\right] + \left[F_d\dot{q} - F_d\dot{q}_d\right] \\
&- V_m\left(q, \dot{q}\right)r + Y_d\theta \\
&+ V_m\left(q, \dot{q}\right)\left(\dot{q}_d + e + e_f\right) - V_m\left(q_d, \dot{q}_d\right)\dot{q}_d \\
&+ m\left(q\right)\left(r - e - e_f\right) + m\left(q\right)\left(-k\dot{e} + \dot{p}\right) - \tau
\end{aligned}
}
\tag{2}
$$

[▶ 22:12](https://youtu.be/TXpP4LD4ADc?t=1332) 【口頭】這樣分組的理由：每一對差值都能用性質 5 以**追蹤誤差的範數**當上界。剩下的工作就是代入、重新分組、取上界。最後的結果會是**半全域（semi-global）追蹤**，下一集繼續。

> 以下**不是逐字稿內容**，是推論的：用第 4 節的 $\dot{e}_f = -kr - e_f + e$，(2) 式最後兩個 $m\left(q\right)$ 項可合併成
> $$
> m\left(q\right)\left(r - e - e_f\right) + m\left(q\right)\dot{e}_f = -\left(k - 1\right)m\left(q\right)r - 2m\left(q\right)e_f
> $$
> 所以 $k > 1$ 時，**濾波器自己就帶來一個 $r$ 的回授項** $-\left(k - 1\right)m r$，不需要量到 $r$。這就是輸出回授行得通的關鍵。

---

## 6. 一頁速查表

| 項目 | 式子 | 關鍵想法 |
|---|---|---|
| 適應反步：虛擬控制 | $x_{2d} = -Y_1^T\hat{\theta}_1 - x_1^2 + \dot{x}_{1d} - ke$ | 未知用 $\hat{\theta}_1$ 補償 |
| 適應反步：易漏項 | $\dot{Y}_1 = \dfrac{\partial Y_1}{\partial x_1}\dot{x}_1 + \dfrac{\partial Y_1}{\partial t}$ | $Y_1$ 也是 $t$ 的函數 |
| 適應反步：分組 | $\dot{\eta} = Y_2^T\theta_2 + \omega_2 + u$ | 未知進 $\theta_2$，已知進 $\omega_2$ |
| 適應反步：控制器 | $u = -Y_2^T\hat{\theta}_2 - \omega_2 - k\eta - e$ | 適應＋抵消＋回授＋交叉 |
| 適應律 | $\dot{\hat{\theta}}_1 = \Gamma_1 Y_1 e$，$\dot{\hat{\theta}}_2 = \Gamma_2 Y_2\eta$ | $\dot{V} = -ke^2 - k\eta^2$，再用 Barbalat |
| DCAL 限制 | 只有 $q, e$ 可量測 | 輸出回授，不能用 $\dot{q}$ |
| $p$-filter | $e_f = -ke + p$，$\dot{p} = -\left(k+1\right)p + \left(k^2+1\right)e$ | 只吃 $e$，做得出來 |
| 分析用誤差 | $r = \dot{e} + e + e_f$ | $r$ **量不到**，只用在分析 |
| 期望回歸 | $Y_d\left(q_d, \dot{q}_d, \ddot{q}_d\right)\theta$ | 沿期望軌跡，事先已知 |
| **關鍵步驟** | 加減 $Y_d\theta$，把項配成「真實值 − 期望值」 | 差值能用誤差範數當上界 |

---

## 7. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 開迴路誤差動態 (2) 式 | 第 24 集：接著做上界、設計 DCAL 控制器與穩定性分析 |
| 性質 5 的差值上界 | 第 24 集：把 (2) 式的差值換成誤差範數 |

---

## 附：本集一句話總結

> **適應反步法的難處只在「微分虛擬控制後重新分組」；而當速度量不到時，DCAL 用只吃位置誤差的 $p$-filter 補上速度資訊，再把未知動態改沿期望軌跡寫成 $Y_d\theta$，讓控制器只需要量得到的訊號。**

---

*筆記依據程登湖教授「非線性控制系統」Lec23 第十四週錄影逐字稿（whisper large-v3-turbo，23:08）、影片投影片／黑板畫面與講義 `DCAL.pdf` 第 1–2 頁整理。*
