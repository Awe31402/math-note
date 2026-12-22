---
course: 非線性控制系統（陽明交大機械系，程登湖，106 學年度）
episode: 19
lecture: Lec19（第十週 2/2）
date: Week 10 (2/2)
video: https://youtu.be/THWv3uwLnFw
notes: 本集以投影片與黑板為主，將第 18 集反步法應用於機器手臂運動學＋動力學串級系統
---

# 第 19 集 · 第十週 (2/2)：反步法應用——機器手臂的運動學與動力學串級控制 [▶ 影片](https://youtu.be/THWv3uwLnFw)

← 上一集：[18](18-backstepping-introduction-and-first-order-cascade.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[20](20-backstepping-mechatronic-and-higher-order-systems.md) →

> **課程**：非線性控制系統（Nonlinear Control Systems），國立陽明交通大學（原交通大學 106 學年度）機械工程學系 — 第 19 集
> **講者**：程登湖教授
> **來源**：YouTube 錄影逐字稿（24:54，whisper large-v3-turbo，英語為主）＋ 影片投影片／黑板畫面核對
> **標記說明**：
> - `【口頭】` 講者口頭補充，投影片沒有
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「objective」聽成「adjective」，「task space」聽成「text／test space」，「joint space」聽成「join space」，「two-joint robot」聽成「two drawing robots」，「Coriolis」聽成「correlator's」，「known constants」聽成「non-constants」，「Lyapunov function」聽成「default／labor／variable function」，「control access」聽成「control axis」，「open-loop」聽成「open-door」，「closed-loop」聽成「cross-loop」，「$\eta \to 0$」聽成「enable A times 0」，「negative definite」聽成「negative definitely」，「payload」聽成「parallel」。以下正文均已依投影片與黑板還原。

> 這一集先把第 18 集的反步法從 $\dot{V}$ 倒推一次，再把反步法套用到真實的**機器手臂**問題：操作人員在**任務空間**（task space，$x$）指定末端點目標，但馬達是在**關節空間**（joint space，$q$）輸出**力矩** $\tau$。運動學 $\dot{x} = J\left(q\right)\dot{q}$ 與動力學 $m\left(q\right)\ddot{q} + V_m\left(q, \dot{q}\right)\dot{q} + f\left(\dot{q}\right) + G\left(q\right) = \tau$ 形成兩層串級系統。由於慣量 $m\left(q\right)$ 隨姿態改變而不再是常數，求導後冒出的 $\frac{1}{2}\dot{m}\eta^2$ 要靠機器手臂的**反對稱性質（skew-symmetric property）**來與科氏力項 $V_m$ 抵消。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 回顧：從 $\dot{V}$ 倒推反步法控制律](#1-回顧從-dotv-倒推反步法控制律)
- [2. 機器手臂的動力學與運動學串級系統](#2-機器手臂的動力學與運動學串級系統)
  - [2.1 關節空間動力學（System 2）](#21-關節空間動力學system-2)
  - [2.2 任務空間運動學（System 1）](#22-任務空間運動學system-1)
  - [2.3 假設與反對稱性質](#23-假設與反對稱性質)
- [3. 反步法控制器設計](#3-反步法控制器設計)
  - [3.1 System 1：虛擬關節速度 $\dot{q}_d$ 與誤差 $\eta$](#31-system-1虛擬關節速度-dotq_d-與誤差-eta)
  - [3.2 System 2：開迴路誤差動態與力矩控制律 $\tau$](#32-system-2開迴路誤差動態與力矩控制律-tau)
- [4. 穩定性分析預覽與奇異點限制](#4-穩定性分析預覽與奇異點限制)
  - [4.1 Lyapunov 導數與反對稱抵消](#41-lyapunov-導數與反對稱抵消)
  - [4.2 為什麼 Jacobian 不能奇異？](#42-為什麼-jacobian-不能奇異)
- [5. 一頁速查表](#5-一頁速查表)
- [6. 與後續集數的連結](#6-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本 |
|---|---|---|
| 回顧第 18 集：虛擬控制與從 $\dot{V}$ 倒推 $u$ | [▶ 00:00](https://youtu.be/THWv3uwLnFw?t=0) | `Khalil` §14.3（pp. 589–592） |
| 機器手臂動力學（$m\left(q\right)$ 隨姿態改變） | [▶ 07:53](https://youtu.be/THWv3uwLnFw?t=473) | — |
| 運動學 $\dot{x} = J\left(q\right)\dot{q}$：任務空間 vs. 關節空間 | [▶ 10:28](https://youtu.be/THWv3uwLnFw?t=628) | — |
| 假設與反對稱性質 | [▶ 15:43](https://youtu.be/THWv3uwLnFw?t=943) | — |
| 兩層反步法設計（System 1 與 System 2） | [▶ 17:16](https://youtu.be/THWv3uwLnFw?t=1036) | — |
| 穩定性分析預覽與 $J^{-1}$ 存在條件 | [▶ 22:10](https://youtu.be/THWv3uwLnFw?t=1330) | — |

---

## 1. 回顧：從 $\dot{V}$ 倒推反步法控制律

[▶ 00:00](https://youtu.be/THWv3uwLnFw?t=0) 老師先重申[第 18 集](18-backstepping-introduction-and-first-order-cascade.md)的核心角色分工：

- 整個系統只有**一個實體控制輸入** $u$，但設計過程引入了兩個控制器：System 1 的**虛擬控制器** $y_d$，與 System 2 的**實體控制器** $u$。
- **$y_d$ 是兩層之間的橋樑**：對 System 1 而言，$y_d$ 是讓 $x \to 0$ 所需的輸入；對 System 2 而言，$y_d$ 是 $y$ 必須追蹤的參考軌跡（目標 $\eta = y - y_d \to 0$）。

[▶ 04:37](https://youtu.be/THWv3uwLnFw?t=277) 老師再次示範如何在不先背答案的情況下，直接從 $V = \frac{1}{2}x^2 + \frac{1}{2}\eta^2$ 的導數「湊出」實體控制律 $u$：

$$
\begin{aligned}
\dot{V} &= x\dot{x} + \eta\dot{\eta} \\
&= x\left(-k_1 x + g\left(x\right)\eta\right) + \eta\left(u - \dot{y}_d\right) \\
&= -k_1 x^2 + x g\left(x\right)\eta + \eta\left(u - \dot{y}_d\right)
\end{aligned}
$$

為了讓 $\dot{V}$ 變成負定（$-k_1 x^2 - k_2\eta^2$），看著括號裡的 $u$ 逐項設計（[▶ 06:49](https://youtu.be/THWv3uwLnFw?t=409)）：

1. 加上回授項 $-k_2\eta$，產生 $-k_2\eta^2$；
2. 加上交叉項 $-x g\left(x\right)$，乘上 $\eta$ 後抵消 $+x g\left(x\right)\eta$；
3. 加上前饋項 $+\dot{y}_d$，抵消 $-\dot{y}_d$。

合起來就是 $u = \dot{y}_d - k_2\eta - x g\left(x\right)$，且每一項皆已知或可量測。

---

## 2. 機器手臂的動力學與運動學串級系統

### 2.1 關節空間動力學（System 2）

[▶ 07:53](https://youtu.be/THWv3uwLnFw?t=473) 投影片給出比第 14–17 集更完整的機器手臂動力學（影格 `19/00480.jpg`）：

$$
m\left(q\right)\ddot{q} + V_m\left(q, \dot{q}\right)\dot{q} + f\left(\dot{q}\right) + G\left(q\right) = \tau
$$

| 符號 | 物理意義 | 本集投影片設定（純量版） |
|---|---|---|
| $q,\ \dot{q},\ \ddot{q}$ | 關節角度、角速度、角加速度 | $q, \dot{q} \in \mathbb{R}$，可量測 |
| $m\left(q\right)$ | 質量／慣量（inertia） | $m : \mathbb{R} \to \mathbb{R}$，**是 $q$ 的函數，不再是常數** |
| $V_m\left(q, \dot{q}\right)\dot{q}$ | 科氏力與離心力項（Coriolis / centrifugal） | $V_m : \mathbb{R} \times \mathbb{R} \to \mathbb{R}$ |
| $f\left(\dot{q}\right)$ | 摩擦力（friction） | $f : \mathbb{R} \to \mathbb{R}$ |
| $G\left(q\right)$ | 重力項（gravity） | $G \in \mathbb{R}$ |
| $\tau$ | 關節馬達力矩（實體控制輸入） | $\tau \in \mathbb{R}$ |

【口頭】[▶ 08:55](https://youtu.be/THWv3uwLnFw?t=535) **為什麼 $m\left(q\right)$ 不是常數？** 以兩軸機械手臂為例：手臂整個伸直時，質心離底座馬達很遠，等效轉動慣量大、需要更大的力矩支撐；手臂折起來時，質心靠近底座，慣量小得多。因此慣量取決於手臂的**姿態（pose）** $q$。當手臂在運動（$q$ 隨時間變化）時，$m\left(q\left(t\right)\right)$ 也是時間的函數，對 Lyapunov 函數求導時**必須保留 $\dot{m}$**。

> ⚠️ 投影片用字更正：影格 `19/00480.jpg` 的文字把 $m\left(q\right), V_m\left(q, \dot{q}\right)$ 寫成「mass and coriolis/centrifugal constant」，但兩者皆是狀態函數而非常數（老師口頭亦明確強調 $m\left(q\right)$ 是變數）。此外，投影片為推導簡潔採純量記號（$q, x, \tau \in \mathbb{R}$），但概念直接對應多軸向量／矩陣系統。

### 2.2 任務空間運動學（System 1）

[▶ 10:28](https://youtu.be/THWv3uwLnFw?t=628) 除了動力學，機器手臂還有**運動學（kinematics）**——只描述幾何運動關係，不含質量、力或動量（影格 `19/00630.jpg`）：

$$
\dot{x} = J\left(q\right)\dot{q}
$$

- **$q$（關節空間，joint space）**：各關節馬達的角度（如 $q_1, q_2, q_3$），也是力矩 $\tau$ 實際作用的地方。
- **$x$（任務空間，task space）**：末端效應器（end-effector）在工作空間中的位置 $\left(x, y, z\right)$（及姿態角），是操作人員規劃作業路徑的空間。
- **$J\left(q\right)$（Jacobian 矩陣）**：把關節速度 $\dot{q}$ 轉換到任務空間速度 $\dot{x}$。

【口頭】[▶ 12:21](https://youtu.be/THWv3uwLnFw?t=741) 工廠組裝汽車（例如搬運擋風玻璃）時，操作人員是在**任務空間**指定路徑點（waypoints，$x_d$），但控制工程師只能給關節馬達輸出**力矩** $\tau$。本集先以調節目標 $x \to 0$（將末端點送回原點）為例，整個系統自然形成兩層串級結構（影格 `19/00930.jpg`）：

```text
  τ ──► [ System 2：關節動力學 ] ──q̇──► [ System 1：運動學 ẋ = J(q)q̇ ] ──► x
```

控制目標在 System 1（$x \to 0$），實體控制輸入 $\tau$ 卻在 System 2——正是**反步法**的用武之地。

### 2.3 假設與反對稱性質

[▶ 15:43](https://youtu.be/THWv3uwLnFw?t=943) 設計控制器前，投影片列出四條條件（影格 `19/01005.jpg`）：

1. **精確模型（EMK）**：$m\left(q\right), V_m\left(q, \dot{q}\right), f\left(\dot{q}\right), G\left(q\right), J\left(q\right)$ 全部已知。
2. **狀態可量測**：$q, \dot{q}$ 可量測。
3. **$J^{-1}\left(q\right)$ 存在且有界**：即 $J\left(q\right)$ 不可為奇異矩陣（純量版即 $J\left(q\right) \ne 0$），否則控制力矩會發散到無窮大。
4. **反對稱性質（skew-symmetric property）**：對任意向量 $\varepsilon$，

$$
\boxed{\varepsilon^T\left(\frac{1}{2}\dot{m} - V_m\right)\varepsilon = 0}
$$

這個機器手臂動力學的標準結構性質，用來把求導時冒出來的 $\frac{1}{2}\dot{m}$ 項與科氏力項 $V_m$ 剛好消掉。

> ⚠️ 投影片更正（影格 `19/01005.jpg`）：
> 1. 第二點投影片寫成「$q_d, \dot{q}_d$ are measurable」，應為 **$q, \dot{q}$ are measurable**（影格 `19/00480.jpg` 亦寫 $q, \dot{q}$ 可量測；$\dot{q}_d$ 是後面設計出來的虛擬控制訊號，並非量測狀態）。
> 2. 第四點反對稱式子在投影片上漏寫了右邊的「$= 0$」。

---

## 3. 反步法控制器設計

### 3.1 System 1：虛擬關節速度 $\dot{q}_d$ 與誤差 $\eta$

[▶ 17:16](https://youtu.be/THWv3uwLnFw?t=1036) 先看運動學子系統（System 1，影格 `19/01080.jpg`、`19/01155.jpg`、`19/01280.jpg`）：

$$
\dot{x} = J\left(q\right)\dot{q}, \qquad \text{目標：} x \to 0
$$

把關節速度 $\dot{q}$ 視為虛擬控制輸入，設計它的期望訊號 $\dot{q}_d$（相應的任務空間期望速度為 $\dot{x}_d = J\left(q\right)\dot{q}_d$）：

$$
\boxed{\dot{q}_d \triangleq -J^{-1}\left(q\right)kx}, \qquad k > 0
$$

因為真實關節速度 $\dot{q}$ 的初始值不一定等於 $\dot{q}_d$，在 $\dot{x}$ 裡**加減 $\dot{x}_d = J\dot{q}_d$**，並定義關節速度追蹤誤差 $\eta$：

$$
\boxed{\eta \triangleq \dot{q} - \dot{q}_d}
$$

整理得 System 1 的閉迴路誤差動態（[▶ 18:53](https://youtu.be/THWv3uwLnFw?t=1133)）：

$$
\begin{aligned}
\dot{x} &= \dot{x} - \dot{x}_d + \dot{x}_d \\
&= J\dot{q} - J\dot{q}_d + J\dot{q}_d \\
&= J\eta + J\dot{q}_d \\
&= J\eta - kx
\end{aligned}
$$

只要 System 2 能把 $\eta$ 推到 $0$（也就是 $\dot{q} \to \dot{q}_d$），System 1 就會退化成 $\dot{x} = -kx$，使 $x$ 指數收斂到 $0$。

> ⚠️ 黑板更正：黑板在 [▶ 20:03](https://youtu.be/THWv3uwLnFw?t=1203) 附近（影格 `19/01230.jpg`、`19/01455.jpg`）將誤差簡寫成「$\eta = q - q_d$」（漏寫上點），正確定義依投影片（影格 `19/01280.jpg`）為速度誤差 $\eta \triangleq \dot{q} - \dot{q}_d$。

### 3.2 System 2：開迴路誤差動態與力矩控制律 $\tau$

[▶ 21:09](https://youtu.be/THWv3uwLnFw?t=1269) System 2 的目標是讓 $\dot{q} \to \dot{q}_d$（即 $\eta \to 0$）。把 $\dot{\eta} = \ddot{q} - \ddot{q}_d$ 兩邊乘以 $m\left(q\right)$，在 $m\ddot{q}$ 中找到實體力矩 $\tau$ 的入口（影格 `19/01305.jpg`）：

$$
m\dot{\eta} = m\ddot{q} - m\ddot{q}_d
$$

分別代入兩項：

- 由關節動力學：$m\ddot{q} = \tau - V_m\dot{q} - f\left(\dot{q}\right) - G\left(q\right)$；
- 由虛擬控制律 $\dot{q}_d = -J^{-1}\left(q\right)kx$：$-m\ddot{q}_d = -m\dfrac{d}{dt}\left(-J^{-1}\left(q\right)kx\right) = +m\dfrac{d}{dt}\left(J^{-1}\left(q\right)kx\right)$。

因此 System 2 的開迴路誤差動態為：

$$
m\dot{\eta} = \tau - V_m\dot{q} - f\left(\dot{q}\right) - G\left(q\right) + m\frac{d}{dt}\left(J^{-1}\left(q\right)kx\right)
$$

為了抵消重力、摩擦力與 $-m\ddot{q}_d$、保留 $-V_m\eta$ 給反對稱性質消去 $\frac{1}{2}\dot{m}\eta^2$，同時加上交叉項 $-Jx$ 與回授項 $-k\eta$，**修正正負號後的實體力矩控制器**為：

$$
\boxed{\tau = V_m\dot{q}_d + G\left(q\right) + f\left(\dot{q}\right) - m\frac{d}{dt}\left(J^{-1}\left(q\right)kx\right) - Jx - k\eta}
$$

> ⚠️ **投影片正負號更正**（影格 `19/01320.jpg`）：投影片底部的方框寫成
> $$
> \tau = V_m\dot{q}_d + G\left(q\right) + f\left(\dot{q}\right) \mathbf{+} m\frac{d}{dt}\left(J^{-1}\left(kx\right)\right) - Jx - k\eta
> $$
> 其中的「$+m\dfrac{d}{dt}\left(J^{-1}\left(kx\right)\right)$」正負號寫反了。因為開迴路裡的 $-m\ddot{q}_d$ 本身就是 $+m\dfrac{d}{dt}\left(J^{-1}\left(kx\right)\right)$，若 $\tau$ 再加一次正號，兩項相加會變成 $2m\dfrac{d}{dt}\left(J^{-1}\left(kx\right)\right)$ 而無法抵消。改為 $-m\dfrac{d}{dt}\left(J^{-1}\left(kx\right)\right)$（即 $+m\ddot{q}_d$）後，代入才正好得到下一頁（影格 `19/01350.jpg`）的閉迴路誤差動態：
> $$
> m\dot{\eta} = -V_m\dot{q} + V_m\dot{q}_d - Jx - k\eta = -V_m\eta - Jx - k\eta
> $$

控制律六項的各自功能：

| 控制律中的項 | 功能 |
|---|---|
| $G\left(q\right) + f\left(\dot{q}\right)$ | 消去動力學中的重力與摩擦力 |
| $-m\dfrac{d}{dt}\left(J^{-1}\left(q\right)kx\right) = m\ddot{q}_d$ | 前饋項：消去 $-m\ddot{q}_d$ |
| $V_m\dot{q}_d$ | 與 $-V_m\dot{q}$ 湊成 $-V_m\left(\dot{q} - \dot{q}_d\right) = -V_m\eta$，配給反對稱性質消去 $\frac{1}{2}\dot{m}\eta^2$ |
| $-Jx$ | 交叉項：抵消 System 1 留在 $\dot{V}$ 中的 $+xJ\eta$ |
| $-k\eta$ | 回授項：產生 $-k\eta^2$ |

【口頭】[▶ 21:39](https://youtu.be/THWv3uwLnFw?t=1299) 老師再次強調，這個看似嚇人的六項控制器不可能光靠直覺先寫出來，**全部都是從下面的 Lyapunov 分析倒推出來的**（完整推導將於第 20 集開頭一步步拆解）。

---

## 4. 穩定性分析預覽與奇異點限制

### 4.1 Lyapunov 導數與反對稱抵消

[▶ 22:10](https://youtu.be/THWv3uwLnFw?t=1330) 本集最後先預覽穩定性結果（影格 `19/01350.jpg`、`19/01370.jpg`）。選複合 Lyapunov 函數：

$$
V\left(x, \eta\right) = \frac{1}{2}x^2 + \frac{1}{2}m\left(q\right)\eta^2
$$

對時間求導時，因為 $m\left(q\right)$ 隨時間變化，由乘法規則多出 $\frac{1}{2}\dot{m}\eta^2$：

$$
\begin{aligned}
\dot{V} &= x\dot{x} + \frac{1}{2}\dot{m}\eta^2 + \eta m\dot{\eta} \\
&= x\left(J\eta - kx\right) + \frac{1}{2}\dot{m}\eta^2 + \eta\left(-V_m\dot{q} + V_m\dot{q}_d - Jx - k\eta\right)
\end{aligned}
$$

把 $\dot{q} = \eta + \dot{q}_d$ 代入括號中，得 $-V_m\dot{q} + V_m\dot{q}_d = -V_m\eta$，於是：

$$
\begin{aligned}
\dot{V} &= x\left(J\eta - kx\right) + \underbrace{\eta\left(\frac{1}{2}\dot{m} - V_m\right)\eta}_{= 0\text{（反對稱性質）}} + \eta\left(-Jx - k\eta\right) \\
&= -kx^2 \underbrace{+ xJ\eta - \eta Jx}_{= 0\text{（交叉項抵消）}} - k\eta^2 \\
&= -kx^2 - k\eta^2 \quad \text{（ND）}
\end{aligned}
$$

因此 $x \to 0$ 且 $\eta \to 0$（亦即 $\dot{q} \to \dot{q}_d$），達成末端點調節至原點的目標。

> 以下**不是逐字稿內容**，是推論的：
> 1. **GES 需要慣量有上下界**：投影片寫「GES w.r.t. the eq. pt. $x = 0$」。要嚴格從 $\dot{V} = -kx^2 - k\eta^2$ 推出全域指數穩定，需要機器手臂慣量滿足 $0 < m_1 \le m\left(q\right) \le m_2 < \infty$，如此才有 $V \le \frac{1}{2}\max\left(1, m_2\right)\left(x^2 + \eta^2\right)$，進而 $\dot{V} \le -\dfrac{2k}{\max\left(1, m_2\right)}V$。
> 2. **多軸向量／矩陣版**：若 $x, q \in \mathbb{R}^n$、$M\left(q\right) = M^T\left(q\right) > 0$，則 $V = \frac{1}{2}x^T x + \frac{1}{2}\eta^T M\left(q\right)\eta$，反步控制律中的交叉項應為 $-J^T\left(q\right)x$（而非 $-Jx$），使 $\dot{V}$ 中的 $x^T J\eta$ 與 $-\eta^T J^T x$ 互相抵消。

### 4.2 為什麼 Jacobian 不能奇異？

[▶ 23:13](https://youtu.be/THWv3uwLnFw?t=1393) 老師最後提醒實作上的關鍵限制（影格 `19/01455.jpg`）：

- 控制器裡每一項（$V_m, G, f, m, J^{-1}$）都必須已知；若是一台六軸機械手臂，$J\left(q\right)$ 就是一個 $6 \times 6$ 矩陣。
- 因為 $\dot{q}_d$ 與 $\tau$ 都用到了 $J^{-1}\left(q\right)$，**$J\left(q\right)$ 絕對不能奇異**（純量版即 $J \ne 0$）。一旦靠近奇異姿態，$J^{-1}$ 會爆衝到無窮大，要求馬達輸出無窮大的力矩。

---

## 5. 一頁速查表

| 項目 | 式子（純量版） | 關鍵想法 |
|---|---|---|
| System 1（運動學） | $\dot{x} = J\left(q\right)\dot{q}$ | 任務空間 $x$（目標 $x \to 0$） |
| System 2（動力學） | $m\left(q\right)\ddot{q} + V_m\left(q, \dot{q}\right)\dot{q} + f\left(\dot{q}\right) + G\left(q\right) = \tau$ | 關節空間 $q$（實體輸入 $\tau$），$m\left(q\right)$ 非常數 |
| 反對稱性質 | $\varepsilon^T\left(\frac{1}{2}\dot{m} - V_m\right)\varepsilon = 0$ | 消去求導時多出來的 $\frac{1}{2}\dot{m}\eta^2$ |
| 虛擬控制與誤差 | $\dot{q}_d \triangleq -J^{-1}\left(q\right)kx$，$\eta \triangleq \dot{q} - \dot{q}_d$ | 需 $J^{-1}$ 存在且有界（避免奇異點） |
| CLES 1 | $\dot{x} = J\eta - kx$ | 殘留耦合項 $+J\eta$ |
| 實體力矩控制器 | $\tau = V_m\dot{q}_d + G + f - m\dfrac{d}{dt}\left(J^{-1}kx\right) - Jx - k\eta$ | 投影片第四項誤寫正號，修正為負號 |
| CLES 2 | $m\dot{\eta} = -V_m\eta - Jx - k\eta$ | 保留 $-V_m\eta$ 與反對稱性質配對 |
| 穩定性 | $V = \frac{1}{2}x^2 + \frac{1}{2}m\eta^2 \Rightarrow \dot{V} = -kx^2 - k\eta^2$ | 反對稱與交叉項同時抵消 $\Rightarrow$ GES |

---

## 6. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 六項力矩控制器的完整黑板推導 | 第 20 集開頭（老師在 [▶ 22:40](https://youtu.be/THWv3uwLnFw?t=1360) 預告下堂課逐步帶推） |
| 兩層串級反步與實體控制實作 | 第 20 集後半：機電系統（馬達電壓內迴路＋連桿外迴路）與高階（三階）反步 |
| 精確模型反步法 | 第 21–22 集：加入未知干擾（強健反步）與未知參數（適應反步） |

---

## 附：本集一句話總結

> **機器手臂把任務空間運動學 $\dot{x} = J\dot{q}$ 與關節動力學串成兩層反步系統：先設計虛擬關節速度 $\dot{q}_d = -J^{-1}kx$，再在力矩 $\tau$ 中同時配好反對稱項 $V_m\dot{q}_d$ 與交叉項 $-Jx$，就能同時消掉 $\dot{m}$ 與跨層耦合項。**

---

*筆記依據程登湖教授「非線性控制系統」Lec19 第十週 (2/2) 錄影逐字稿（whisper large-v3-turbo，24:54）與影片投影片／黑板畫面整理。*
