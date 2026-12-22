---
course: 非線性控制系統（陽明交大機械系，程登湖，106 學年度）
episode: 27
lecture: Lec27（第十六週）
date: Week 16
video: https://youtu.be/76eZ43vaFhU
notes: 投影片（Hybrid Systems、Switched Systems）＋ 黑板
---

# 第 27 集 · 第十六週：混合系統與切換系統 [▶ 影片](https://youtu.be/76eZ43vaFhU)

← 上一集：[26](26-rise-control-with-neural-networks-and-switched-systems.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：無（本課程最後一集）

> **課程**：非線性控制系統（Nonlinear Control Systems），國立陽明交通大學（原交通大學 106 學年度）機械工程學系 — 第 27 集
> **講者**：程登湖教授
> **來源**：YouTube 錄影逐字稿（29:42，whisper large-v3-turbo，英語為主）＋ 影片投影片／黑板畫面核對
> **標記說明**：
> - `【口頭】` 講者口頭補充，投影片沒有
> - `⚠️ 投影片更正` 投影片的筆誤；寫出原文與修正
> - `⚠️ 口誤更正` 老師說錯的地方
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「common Lyapunov function」聽成「compound-able／compound-liable／command-reover／combinable function」，「multiple Lyapunov functions」聽成「multiple-liable／multiple-mobile functions」，「guard」聽成「guide／guided map」，「switched systems」聽成「switch systems」，「subsystems」聽成「subsistence」，「thermostat」聽成「the most state」，「Fahrenheit」後面多出「Celsius」，「asymptotic」聽成「syntactic」，「discrete behavior」聽成「create behavior」，「discontinuous」聽成「this continuous」，「$\dot{V}$」聽成「V-dial／V-dice／V double」，「pump the energy」聽成「pop the energy」。以下正文均已依投影片與黑板還原。

> 這是最後一集，把[第 26 集](26-rise-control-with-neural-networks-and-switched-systems.md)結尾的切換問題正式化。前半介紹**混合系統**的模型和三個例子：恆溫器、彈跳球、倒單擺甩上。後半講**切換系統**怎麼證明穩定，有兩個工具：**共同 Lyapunov 函數**（一個 $V$ 管全部，怎麼切都穩）和**多重 Lyapunov 函數**（每個模式一個 $V$）。最違反直覺的結論是：**兩個不穩定的系統，切換得當可以變穩定。**

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 混合系統](#1-混合系統)
  - [1.1 定義與混合自動機](#11-定義與混合自動機)
  - [1.2 例一：恆溫器](#12-例一恆溫器)
  - [1.3 例二：彈跳球](#13-例二彈跳球)
  - [1.4 例三：倒單擺甩上](#14-例三倒單擺甩上)
- [2. 切換系統](#2-切換系統)
- [3. 共同 Lyapunov 函數](#3-共同-lyapunov-函數)
  - [3.1 條件與證明](#31-條件與證明)
  - [3.2 怎麼找 P](#32-怎麼找-p)
  - [3.3 可以自己選模式時](#33-可以自己選模式時)
  - [3.4 只是充分條件](#34-只是充分條件)
- [4. 不穩定的系統也能切成穩定](#4-不穩定的系統也能切成穩定)
- [5. 多重 Lyapunov 函數](#5-多重-lyapunov-函數)
  - [5.1 想法](#51-想法)
  - [5.2 定理](#52-定理)
  - [5.3 用在第 4 節的例子](#53-用在第-4-節的例子)
- [6. 一頁速查表](#6-一頁速查表)
- [7. 與前面集數的連結](#7-與前面集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應材料 |
|---|---|---|
| 混合系統定義 | [▶ 00:00](https://youtu.be/76eZ43vaFhU?t=0) | 投影片 Hybrid Automata |
| 三個例子 | [▶ 02:40](https://youtu.be/76eZ43vaFhU?t=160) | 投影片 Examples #1–#3 |
| 狀態相依切換 | [▶ 09:46](https://youtu.be/76eZ43vaFhU?t=586) | 投影片 State-dependent Switching |
| 共同 Lyapunov 函數 | [▶ 11:24](https://youtu.be/76eZ43vaFhU?t=684) | 投影片 ＋ 黑板 |
| 兩個不穩定系統的切換 | [▶ 20:49](https://youtu.be/76eZ43vaFhU?t=1249) | 投影片 |
| 多重 Lyapunov 函數 | [▶ 22:58](https://youtu.be/76eZ43vaFhU?t=1378) | 投影片 |

---

## 1. 混合系統

### 1.1 定義與混合自動機

[▶ 00:00](https://youtu.be/76eZ43vaFhU?t=0) **混合系統（hybrid system）**是同時有**連續**和**離散**行為的動態系統。連續的部分是物理過程，離散的部分是邏輯判斷和嵌入式控制的動作。

[▶ 01:06](https://youtu.be/76eZ43vaFhU?t=66) 用**混合自動機（hybrid automaton）**來畫（影格 `27/00105.jpg`）：

```text
                 g(q0,q1) 成立 → 執行 R(q0,q1)
   (q0,x0)     ┌──────────────────────────────►┐
      │   ┌────┴─────────┐              ┌──────▼───────┐
      └──►│ q0           │              │ q1           │
          │ ẋ = f1(x)    │              │ ẋ = f2(x)    │
          │ x ∈ Inv(q0)  │              │ x ∈ Inv(q1)  │
          └────▲─────────┘              └──────┬───────┘
               └◄──────────────────────────────┘
                 g(q1,q0) 成立 → 執行 R(q1,q0)
```

| 符號 | 名稱 | 意思 |
|---|---|---|
| $q$ | 離散狀態（模式） | 現在是哪個系統；**任何時刻只有一個啟動** |
| $x$ | 連續狀態 | 依該模式的微分方程變化 |
| $\mathrm{Inv}\left(q\right)$ | 不變集 | 待在模式 $q$ 時，$x$ 必須留在這裡 |
| $g$ | 守衛條件（guard） | 什麼時候換模式 |
| $R$ | 重設映射（reset map） | 換模式時，$x$ 要不要跳、跳到哪裡 |

### 1.2 例一：恆溫器

[▶ 02:40](https://youtu.be/76eZ43vaFhU?t=160) 冬天開暖氣，希望室溫維持在 75°F 附近。做法是讓溫度在 73°F 到 77°F 之間來回（影格 `27/00180.jpg`、`27/00330.jpg`）：

| 模式 | 動態 | 往哪裡走 | 切換條件 |
|---|---|---|---|
| 關 | $\dot{x} \approx -x + 50$ | 降到 50°F | $x \le 73$ 時打開 |
| 開 | $\dot{x} \approx -x + 100$ | 升到 100°F | $x \ge 77$ 時關掉 |

[▶ 03:46](https://youtu.be/76eZ43vaFhU?t=226) 溫度 $x$ 是連續狀態，**不能跳**，所以沒有重設。離散狀態是「開／關」。

> ⚠️ 口誤更正：[▶ 02:40](https://youtu.be/76eZ43vaFhU?t=160) 老師說 75°F 大約是攝氏 20 度。換算是 $\left(75 - 32\right) \times 5/9 \approx 23.9$ °C。

> 以下**不是逐字稿內容**，是補充：為什麼要分 73 和 77 兩個門檻，不直接用 75？只用一個門檻時，溫度一碰到 75 就會瘋狂開開關關。兩個門檻之間的間隔叫**遲滯（hysteresis）**，專門用來避免高頻切換。

### 1.3 例二：彈跳球

[▶ 05:25](https://youtu.be/76eZ43vaFhU?t=325) $x_1 = y$ 是高度，$x_2 = \dot{y}$ 是速度（影格 `27/00405.jpg`）：

$$
\text{空中：}\ \ddot{y} = -g, \qquad
\text{碰撞：}\ y^+ = y^- = 0,\quad \boxed{\dot{y}^+ = -c\,\dot{y}^-}
$$

上標 $-$ 是碰撞前一瞬間，$+$ 是後一瞬間。[▶ 07:01](https://youtu.be/76eZ43vaFhU?t=421) 例如 $c = 0.9$，落地速度 100，彈起來就剩 90，方向相反。

[▶ 07:36](https://youtu.be/76eZ43vaFhU?t=456) 這個例子**只有一個模式**，切換是從自己回到自己。守衛條件是 $x_1 = 0$ 且 $x_2 < 0$，重設是 $x_2 := -c\,x_2^-$。這次連續狀態裡的速度**會跳**，一般的微分方程描述不了。

> ⚠️ 口誤更正：[▶ 06:31](https://youtu.be/76eZ43vaFhU?t=391) 老師先說 $y^+$ 是碰撞「前」，隨即改說是碰撞「後」。後者才對。

投影片另外註明：只要 $c < 1$，球會在**有限時間內彈無限多次**，叫 **Zeno 現象**。

> 以下**不是逐字稿內容**，是推論的：從高度 $h$ 放手，第一次落地要 $t_0 = \sqrt{2h/g}$。之後每次滯空時間都乘上 $c$，總時間是等比級數：
> $$
> t_0 + 2t_0\left(c + c^2 + \cdots\right) = t_0\,\frac{1 + c}{1 - c}
> $$
> 是有限值。這也是模型的極限：真的球不會彈無限多次。

### 1.4 例三：倒單擺甩上

[▶ 08:06](https://youtu.be/76eZ43vaFhU?t=486) 擺桿裝在車上，一開始垂在下面，要把它甩到正上方並停住。一個控制器做不到，要分階段切換（影格 `27/00565.jpg`）：

$$
\ddot{\theta} = \sin\theta - u\cos\theta, \qquad
E \triangleq \frac{1}{2}\omega^2 + \left(\cos\theta - 1\right), \qquad
\dot{E} = -u\,\omega\cos\theta
$$

$\theta = 0$ 是正上方，直立靜止時 $E = 0$，下垂靜止時 $E = -2$。

| 模式 | 控制 $u$ | 什麼時候離開 |
|---|---|---|
| 加能量 | $\dfrac{-\omega}{1 + \lvert\omega\rvert}\cos\theta$，使 $\dot{E} \ge 0$ | $E \in \left[-\varepsilon, \varepsilon\right]$ → 等待；$E > \varepsilon$ → 減能量 |
| 減能量 | $\dfrac{\omega}{1 + \lvert\omega\rvert}\cos\theta$，使 $\dot{E} \le 0$ | $E \in \left[-\varepsilon, \varepsilon\right]$ → 等待；$E < -\varepsilon$ → 加能量 |
| 等待 | $0$ | $\lvert\omega\rvert + \lvert\theta\rvert \le \delta$ → 穩定 |
| 穩定 | $\dfrac{2\omega + \theta + \sin\theta}{\cos\theta}$ | 不離開 |

[▶ 09:14](https://youtu.be/76eZ43vaFhU?t=554) 加能量和減能量只差一個正負號。等待階段什麼都不做，讓擺桿自己盪上去。

> ⚠️ 口誤更正：老師口頭把流程簡化成「加能量 → 等待 → 減能量並穩定」。投影片其實有四個模式：減能量是在**能量太多**時用的，靠近正上方後用的是另一個**回授線性化**控制器。

> 以下**不是逐字稿內容**，是推論的：
> 1. 穩定模式代入後是 $\ddot{\theta} = -2\dot{\theta} - \theta$，兩個極點都在 $-1$，所以穩定。
> 2. 投影片角落的問題：$\omega\left(0\right) = 0$、$\theta\left(0\right) = \pi$（完全靜止下垂）時怎麼辦？這時 $u = 0$、$\dot{E} = 0$，控制器永遠不動。解法是先隨便推一下，讓 $\omega \ne 0$。

---

## 2. 切換系統

[▶ 09:46](https://youtu.be/76eZ43vaFhU?t=586) **切換系統（switched system）**和混合系統很像，但這裡連續狀態 $x$ **不會跳**，只有動態會換：

$$
\dot{x} = f_{\sigma}\left(x\right), \qquad \sigma \in \left\{1, \dots, N\right\}
$$

$\sigma$ 是**切換訊號**，決定現在用哪個子系統。

[▶ 10:16](https://youtu.be/76eZ43vaFhU?t=616) **狀態相依切換**：把狀態空間切成幾塊，每塊配一個系統。軌跡碰到分界線就換系統（影格 `27/00630.jpg`、`27/00705.jpg`）。

[▶ 11:24](https://youtu.be/76eZ43vaFhU?t=684) 所以要設計兩樣東西：

1. 每個子系統的**控制器**。
2. **切換條件**，也就是分界線畫在哪裡。

---

## 3. 共同 Lyapunov 函數

### 3.1 條件與證明

[▶ 11:58](https://youtu.be/76eZ43vaFhU?t=718) 考慮線性切換系統（影格 `27/00780.jpg`）：

$$
\dot{x} = A_{q\left(t\right)}x, \qquad q\left(t\right) \in \left\{1, 2, \dots, N\right\}
$$

[▶ 13:01](https://youtu.be/76eZ43vaFhU?t=781) 如果找得到**同一個** $P$，讓每個子系統都滿足（影格 `27/00930.jpg`、`27/01175.jpg`）

$$
\boxed{P > 0, \qquad A_i^T P + PA_i < 0 \quad \text{對所有 } i}
$$

那麼 $V = x^T Px$ 就是**共同 Lyapunov 函數（common Lyapunov function）**。[▶ 14:59](https://youtu.be/76eZ43vaFhU?t=899) 這時**不管怎麼切換都穩定**，順序和時間都可以任意。

[▶ 15:37](https://youtu.be/76eZ43vaFhU?t=937) 證明（影格 `27/01005.jpg`）：

$$
\dot{V} = x^T P\dot{x} + \dot{x}^T Px = x^T\left(PA_i + A_i^T P\right)x < 0
$$

[▶ 16:38](https://youtu.be/76eZ43vaFhU?t=998) 不管哪個系統啟動，$V$ 都在降。[▶ 17:38](https://youtu.be/76eZ43vaFhU?t=1058) 又因為 $x$ 連續，$V$ 也連續，切換時不會往上跳。只是每段下降的快慢不同：

```text
 V │╲
   │ ╲           每一段都下降，
   │  ╲__        接點不會跳
   │     ╲
   │      ╲____
   └──┬──┬──┬───► t
    1   2  3  1     ← 啟動的系統
```

> 以下**不是逐字稿內容**，是補上最後一步：「一直下降」不等於「降到 0」。這裡能到 0，是因為子系統只有有限個，可以取最慢的那個下降率 $\lambda > 0$，使 $\dot{V} \le -\lambda V$ 對所有 $i$ 成立。所以其實是**指數穩定**。

### 3.2 怎麼找 P

[▶ 18:38](https://youtu.be/76eZ43vaFhU?t=1118) 【口頭】兩週前有同學問 Lyapunov 函數要怎麼找，因為之前都是老師直接給。這裡就是一種方法：把上面的不等式全部輸入 MATLAB，讓它解出 $P$。別忘了加上 $P > 0$。

> 以下**不是逐字稿內容**，是補充：這類不等式叫**線性矩陣不等式（LMI）**，未知數 $P$ 是線性出現的，屬於凸最佳化問題，電腦能有效率地解。

### 3.3 可以自己選模式時

[▶ 19:46](https://youtu.be/76eZ43vaFhU?t=1186) 如果切換時機由你決定，就選**下降最快**的那個（影格 `27/01185.jpg`）：

$$
i = \arg\min_k\ x^T f_k\left(x\right)
$$

$x^T f_k$ 可以看成 $\dot{V}$，越小表示降得越快。

> 以下**不是逐字稿內容**，是補充：$x^T f_k$ 對應的是 $V = \frac{1}{2}x^T x$。一般的 $V = x^T Px$ 要改成 $\arg\min_k x^T Pf_k\left(x\right)$。

### 3.4 只是充分條件

[▶ 19:46](https://youtu.be/76eZ43vaFhU?t=1186) 找得到共同 Lyapunov 函數，**保證穩定**。[▶ 20:18](https://youtu.be/76eZ43vaFhU?t=1218) 找不到，**不代表不穩定**，因為這個條件有時太保守（影格 `27/01230.jpg`）。

> ⚠️ 口誤更正：[▶ 20:18](https://youtu.be/76eZ43vaFhU?t=1218) 字幕為「if you cannot find one, that means system is unstable」。老師接著就說明「it doesn't imply the system is unstable」，投影片也寫 sufficient, not necessary。以後者為準。

> 以下**不是逐字稿內容**，是補充：投影片講的是**二次型**的共同 Lyapunov 函數。如果要求「任意切換都漸近穩定」，那麼一定存在某個共同 Lyapunov 函數，只是**不一定是二次型**，所以 $x^T Px$ 可能找不到。

---

## 4. 不穩定的系統也能切成穩定

[▶ 20:49](https://youtu.be/76eZ43vaFhU?t=1249) 如果每個子系統都不穩定，整體能靠切換變穩定嗎？**可以**（影格 `27/01305.jpg`、`27/01380.jpg`）：

$$
A_1 = \begin{bmatrix}0 & 10 \\ 0 & 0\end{bmatrix}, \qquad
A_2 = \begin{bmatrix}1.5 & 2 \\ -2 & -0.5\end{bmatrix}
$$

| 切換線 | 動作 |
|---|---|
| $x_2 = 0.5x_1$ | 系統 1 → 系統 2 |
| $x_2 = -0.25x_1$ | 系統 2 → 系統 1 |

[▶ 21:55](https://youtu.be/76eZ43vaFhU?t=1315) 系統 1 把軌跡水平推走，碰到切換線就換系統 2，把軌跡彎回來。每繞一圈都離原點更近，最後收斂到原點。

> ⚠️ 投影片更正（影格 `27/01305.jpg`）：投影片寫 $\lambda\left(A_1\right), \lambda\left(A_2\right) > 0$，老師也說特徵值都是正的。實際算出來：
> - $A_1$ 的特徵值是 $0, 0$。它不穩定是因為重根 0 無法對角化，$x_1$ 會隨時間線性增加。
> - $A_2$ 的特徵值是 $0.5 \pm 1.73j$，**實部**為正，所以往外螺旋。
>
> 「兩個都不穩定」的結論仍然正確。

> 以下**不是逐字稿內容**，是數值檢查：從 $\left(-10, 5\right)$ 出發，用系統 1 開始。每次碰到切換線的點是
> $$
> \left(10, 5\right) \to \left(17.33, -4.33\right) \to \left(-8.67, -4.33\right) \to \left(-15.02, 3.76\right) \to \left(7.51, 3.76\right) \to \cdots
> $$
> 每繞**半圈**，大小就乘上約 $0.867$，所以收斂。
>
> 反過來也要小心：兩個**穩定**的系統，切換不當也可能變不穩定。

---

## 5. 多重 Lyapunov 函數

### 5.1 想法

[▶ 22:58](https://youtu.be/76eZ43vaFhU?t=1378) 找不到共同的 $V$ 時，還有第二個工具：**多重 Lyapunov 函數（multiple Lyapunov-like functions）**。每個子系統有**自己的** $V_i = x^T P_i x$，再把它們一段一段接起來。

[▶ 24:33](https://youtu.be/76eZ43vaFhU?t=1473) 看圖（影格 `27/01530.jpg`）。規則有兩條：

1. 系統 $i$ **啟動時**，$V_i$ 要下降。沒啟動時，$V_i$ 上升也沒關係。
2. [▶ 25:04](https://youtu.be/76eZ43vaFhU?t=1504) 每次**切回**同一個系統時，$V_i$ 要比**上一次**切進來時小。

```text
 V1 │●╲                       ● = 切進系統 1 的時刻
    │  ╲__ . . .●╲            實線：系統 1 啟動，下降
    │            ╲__ . . .●   點線：系統 1 休息，可升可降
    │                      ╲  但每個 ● 都要比前一個低
    └────┬──────┬────┬────┬──► t
      1     2      1    2   1
```

[▶ 25:38](https://youtu.be/76eZ43vaFhU?t=1538) 拿 $V_1$ 跟 $V_1$ 比，$V_2$ 跟 $V_2$ 比，不要混著比。兩個都越來越小，最後都到 0。

### 5.2 定理

[▶ 26:11](https://youtu.be/76eZ43vaFhU?t=1571) 影格 `27/01605.jpg`。對 $i < j$，設 $t_i < t_j$ 是切到**同一個系統**的兩個時刻，$q\left(t_i\right) = q\left(t_j\right)$。若存在 $\gamma > 0$ 使

$$
\boxed{V_{q\left(t_j\right)}\left(x\left(t_{j+1}\right)\right) - V_{q\left(t_i\right)}\left(x\left(t_{i+1}\right)\right) \le -\gamma\left\|x\left(t_{i+1}\right)\right\|^2}
$$

則切換系統穩定。另外每個 $V_i$ 要滿足（影格 `27/01755.jpg`）：

1. $V_i\left(x\right) = x^T P_i x$ 正定，$V_i\left(0\right) = 0$。
2. $\dot{V}_i = \dfrac{\partial V_i}{\partial x}A_i x \le 0$。

[▶ 26:11](https://youtu.be/76eZ43vaFhU?t=1571) 這**也只是充分條件**，而且很保守。

> 以下**不是逐字稿內容**，是提醒：圖和公式比的時刻不一樣。圖比的是**切進來**的值（$t_i$ 和 $t_j$），公式比的是**切出去**的值（$t_{i+1}$ 和 $t_{j+1}$）。兩種寫法的精神相同，都是同一個 $V_i$ 隔一輪要變小。

### 5.3 用在第 4 節的例子

[▶ 27:52](https://youtu.be/76eZ43vaFhU?t=1672) 影格 `27/01680.jpg`：

$$
P_1 = \begin{bmatrix}0.468 & -1.875 \\ -1.875 & 15\end{bmatrix}, \qquad
P_2 = \begin{bmatrix}1 & 1.2 \\ 1.2 & 1.6\end{bmatrix}
$$

[▶ 28:28](https://youtu.be/76eZ43vaFhU?t=1708) 系統 1 啟動時 $V_1$ 下降；換到系統 2 時 $V_1$ 可能上升。真正要看的是，切回系統 1 時 $V_1$ 有沒有比上次小。有，所以 $V_1, V_2$ 都收斂到 0。

> ⚠️ 口誤更正：[▶ 27:52](https://youtu.be/76eZ43vaFhU?t=1672) 老師說 $P_1$ 要滿足 $A_1^T P_1 + P_1 A_1$ 負定。$A_1$ 不穩定，配上正定的 $P_1$，這**不可能**在整個平面成立。投影片的「$\dot{V}_i \le 0$」也一樣，只需要在**系統 $i$ 啟動的區域內**成立。

> 以下**不是逐字稿內容**，是驗算：
>
> | 系統 | $\dot{V}_i$ | 什麼時候是負的 | 啟動區域 |
> |---|---|---|---|
> | 1 | $x_2\left(9.36x_1 - 37.5x_2\right)$ | $x_1/x_2 < 4.01$ 且 $x_2 \ne 0$ | $x_1/x_2$ 從 $-4$ 到 $2$ ✓ |
> | 2 | $-1.8x_1^2 + 3.2x_2^2$ | $\lvert x_2\rvert < 0.75\lvert x_1\rvert$ | $x_2/x_1$ 從 $0.5$ 到 $-0.25$ ✓ |
>
> 兩個啟動區域都落在「負的」範圍內。再看切換點的值，每隔半圈都乘上 $0.867^2 \approx 0.75$，所以切回時一定比較小，定理的條件成立。

---

## 6. 一頁速查表

| 項目 | 式子 | 關鍵想法 |
|---|---|---|
| 混合系統 | $\left(q, x\right)$ ＋ $\mathrm{Inv}$、$g$、$R$ | 連續動態 + 離散跳躍，$x$ 可以跳 |
| 切換系統 | $\dot{x} = f_{\sigma}\left(x\right)$ | $x$ 連續，只有動態會換 |
| 彈跳球 | $\dot{y}^+ = -c\,\dot{y}^-$ | 一個模式，自己切回自己 |
| 共同 Lyapunov | $P > 0$，$A_i^T P + PA_i < 0\ \forall i$ | 任意切換都穩定；用 LMI 找 $P$ |
| 切換律 | $i = \arg\min_k x^T f_k\left(x\right)$ | 選下降最快的 |
| **關鍵步驟** | 同一個 $V_i$ 隔一輪再比，要變小 | 啟動時下降；休息時上升無妨 |
| 不穩定 + 不穩定 | 切換線選得好就穩定 | 每個 $V_i$ 只需在自己的區域下降 |
| 兩種工具的性質 | 都是充分條件 | 找不到不代表不穩定 |

---

## 7. 與前面集數的連結

這是本課程最後一集，所以改列它用到的舊觀念。

| 本集觀念 | 來自哪裡 |
|---|---|
| Lyapunov 函數與 $\dot{V} < 0$ | [第 07 集](07-positive-definite-functions-and-lyapunov-theorem.md) |
| 高頻控制的不連續 $\mathrm{sgn}$ | [第 13 集](13-high-frequency-and-adaptive-control.md) |
| 換檔、拍球、微分包含 | [第 26 集](26-rise-control-with-neural-networks-and-switched-systems.md) |

---

## 附：本集一句話總結

> **會切換的系統，能找到一個共同的 $V$ 就怎麼切都穩；找不到，就給每個模式一個 $V_i$，只要它啟動時下降、每次切回來都比上次小就行。所以就算每個子系統都不穩定，切換得好，整體仍然可以穩定。**

---

*筆記依據程登湖教授「非線性控制系統」Lec27 第十六週錄影逐字稿（whisper large-v3-turbo，29:42）與影片投影片、黑板畫面整理。*
