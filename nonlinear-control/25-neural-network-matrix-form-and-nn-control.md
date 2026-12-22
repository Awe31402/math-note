---
course: 非線性控制系統（陽明交大機械系，程登湖，106 學年度）
episode: 25
lecture: Lec25（第十五週）
date: Week 15
video: https://youtu.be/2I9vuQxIOps
notes: 論文 `ANN Lewis.pdf`（p. 207，Eqs. 1–5）＋ 黑板
---

# 第 25 集 · 第十五週：類神經網路的矩陣形式與 NN 前饋控制 [▶ 影片](https://youtu.be/2I9vuQxIOps)

← 上一集：[24](24-dcal-stability-global-dcal-and-neural-networks.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[26](26-rise-control-with-neural-networks-and-switched-systems.md) →

> **課程**：非線性控制系統（Nonlinear Control Systems），國立陽明交通大學（原交通大學 106 學年度）機械工程學系 — 第 25 集
> **講者**：程登湖教授
> **來源**：YouTube 錄影逐字稿（31:25，whisper large-v3-turbo，英語為主）＋ 影片論文／黑板畫面核對
> **標記說明**：
> - `【口頭】` 講者口頭補充，板書沒有
> - `⚠️ 黑板更正` 黑板的筆誤；寫出原文與修正
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「Euler–Lagrange」聽成「Oreligandry」，「open-loop」聽成「open-load」，「feedforward term」聽成「p-for-term」，「linearly parameterized」聽成「linearly separatized」，「auxiliary function」聽成「a theory function」，「tracking error」聽成「tracking air」，「$\Gamma_1$」聽成「comma 1」，「adaptive law」聽成「adaptive flow／adaptive low／adaptive log」，「desired trajectory」聽成「Giza trajectory」，「$\dot{\hat{V}}$」聽成「Vida」，「neural network」聽成「Neon Network」。以下正文均已依黑板還原。

> 這一集分兩段。第一段把網路從「一個一個神經元」的寫法，收成矩陣式 $y = W^T\sigma\left(V^T x\right)$。第二段把它放進控制器：未知動態不能線性參數化時，適應控制的 $Y\theta$ 用不了，就改用 NN 去逼近。關鍵技巧是只逼近**期望軌跡上的**動態 $f_d$，因為期望軌跡一定有界。最後用**投影（projection）**保證權重估計不會發散。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 從神經元到矩陣形式](#1-從神經元到矩陣形式)
  - [1.1 輸入層到隱藏層](#11-輸入層到隱藏層)
  - [1.2 隱藏層到輸出層](#12-隱藏層到輸出層)
  - [1.3 收成矩陣](#13-收成矩陣)
- [2. 為什麼控制要用 NN](#2-為什麼控制要用-nn)
  - [2.1 和適應控制比較](#21-和適應控制比較)
  - [2.2 估計與估計誤差](#22-估計與估計誤差)
- [3. 用在 Euler–Lagrange 系統](#3-用在-eulerlagrange-系統)
  - [3.1 為什麼要定義期望軌跡上的函數](#31-為什麼要定義期望軌跡上的函數)
  - [3.2 誤差訊號與開迴路動態](#32-誤差訊號與開迴路動態)
  - [3.3 控制器與權重更新律](#33-控制器與權重更新律)
  - [3.4 投影函數](#34-投影函數)
  - [3.5 學會之後回授就歸零](#35-學會之後回授就歸零)
- [4. 一頁速查表](#4-一頁速查表)
- [5. 與後續集數的連結](#5-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應材料 |
|---|---|---|
| 網路結構複習 | [▶ 00:00](https://youtu.be/2I9vuQxIOps?t=0) | 黑板；`ANN Lewis.pdf` Fig. 1 |
| 推導矩陣形式 | [▶ 02:09](https://youtu.be/2I9vuQxIOps?t=129) | `ANN Lewis.pdf` Eqs. (1)、(4) |
| NN 與適應控制比較 | [▶ 14:30](https://youtu.be/2I9vuQxIOps?t=870) | 黑板；Eq. (5) |
| Euler–Lagrange 例子 | [▶ 19:00](https://youtu.be/2I9vuQxIOps?t=1140) | 黑板 |
| 控制器、更新律、投影 | [▶ 23:38](https://youtu.be/2I9vuQxIOps?t=1418) | 黑板 |

---

## 1. 從神經元到矩陣形式

[▶ 00:00](https://youtu.be/2I9vuQxIOps?t=0) 目標是把整張網路圖濃縮成論文的 (4) 式 $y = W^T\sigma\left(V^T x\right)$。網路有 $n$ 個輸入、$L$ 個隱藏層神經元、$m$ 個輸出。

```text
 輸入層          隱藏層（L 個）        輸出層
 x1 ──┐  v_jk   ┌─ σ(input_1) ─┐  w_ij  ┌──► y1
 x2 ──┼────────►├─ σ(input_2) ─┼───────►├──► y2
 …    │         │     …        │        │    …
 xn ──┘         └─ σ(input_L) ─┘        └──► ym
        + θ_vj                   + θ_wi
```

[▶ 01:04](https://youtu.be/2I9vuQxIOps?t=64) 每個神經元除了加權輸入，還多吃一個常數**偏移（offset，也叫 bias）**。$\theta_v$、$\theta_w$ 也當成權重，一樣要估計。

### 1.1 輸入層到隱藏層

[▶ 02:09](https://youtu.be/2I9vuQxIOps?t=129) 第一個神經元的輸入：

$$
\text{input}_1 = \theta_{v1} + v_{11}x_1 + v_{12}x_2 + \cdots + v_{1n}x_n = \sum_{k=1}^{n}v_{1k}x_k + \theta_{v1}
$$

[▶ 03:27](https://youtu.be/2I9vuQxIOps?t=207) 其他神經元一樣，換掉第一個下標就好。第 $j$ 個是 $\sum_{k=1}^{n}v_{jk}x_k + \theta_{vj}$，$j = 1, \dots, L$。[▶ 05:06](https://youtu.be/2I9vuQxIOps?t=306) 它的輸出就是 $\sigma\left(\text{input}_j\right)$。

> ⚠️ 黑板更正（影格 `25/00255.jpg`、`25/00330.jpg`）：
> 1. 黑板寫成 $\sum_k\left(v_{1k}x_k + \theta_{v1}\right)$，$\theta_{v1}$ 在加總裡面，會加 $n$ 次。應為 $\sum_k v_{1k}x_k + \theta_{v1}$。
> 2. 後面幾行又寫成 $\sum_k\left(v_{1k} + \theta_{v1}\right)$，漏了 $x_k$。
> 3. 最後一個神經元標成第 $n$ 個，應為第 $L$ 個；$n$ 是輸入的個數。

### 1.2 隱藏層到輸出層

[▶ 05:36](https://youtu.be/2I9vuQxIOps?t=336) 輸出是所有神經元輸出的加權和，再加偏移：

$$
y_1 = w_{11}\,\sigma\left(\text{input}_1\right) + \cdots + w_{1L}\,\sigma\left(\text{input}_L\right) + \theta_{w1}
$$

[▶ 07:36](https://youtu.be/2I9vuQxIOps?t=456) 兩層合起來，就是論文的 (1) 式：

$$
\boxed{y_i = \sum_{j=1}^{L}w_{ij}\,\sigma\left(\sum_{k=1}^{n}v_{jk}x_k + \theta_{vj}\right) + \theta_{wi}}, \qquad i = 1, \dots, m
$$

> ⚠️ 投影片更正：論文 (1) 式把 $\theta_{wi}$ 印在對 $j$ 加總的中括號裡，會加 $L$ 次。應在外面，和上面逐項推導的結果一致。

### 1.3 收成矩陣

[▶ 10:11](https://youtu.be/2I9vuQxIOps?t=611) 要把偏移吸收進矩陣，就在 $x$ 裡多補一個 1：

$$
V^T x =
\begin{bmatrix}
v_{11} & v_{12} & \cdots & v_{1n} & \theta_{v1} \\
\vdots & & & & \vdots \\
v_{L1} & v_{L2} & \cdots & v_{Ln} & \theta_{vL}
\end{bmatrix}
\begin{bmatrix}x_1 \\ \vdots \\ x_n \\ 1\end{bmatrix}
$$

乘出來有 $L$ 列，第 $j$ 列剛好是 $\text{input}_j$。輸出層照做：$\sigma$ 的 $L$ 個輸出後面也補一個 1，再乘 $W^T$：

$$
\boxed{y = W^T\sigma\left(V^T x\right)}
$$

| 量 | 大小 |
|---|---|
| $x$（補 1 後） | $n + 1$ |
| $V^T$ | $L \times \left(n + 1\right)$ |
| $\sigma$（補 1 後） | $L + 1$ |
| $W^T$ | $m \times \left(L + 1\right)$ |
| $y$ | $m$ |

> 以下**不是逐字稿內容**，是提醒：黑板把 1 補在**最後**，所以偏移在矩陣的最後一行。論文把 1 補在**最前面**（$x = \left[1, x_1, \dots, x_n\right]^T$），偏移就在第一行。兩種只是排列不同，結果一樣。

---

## 2. 為什麼控制要用 NN

### 2.1 和適應控制比較

[▶ 14:30](https://youtu.be/2I9vuQxIOps?t=870) 適應控制的做法是把未知動態收成 $Y^T\theta$，再設計 $u$（影格 `25/01005.jpg`）：

$$
mr = Y^T\theta + u, \qquad u = -Y^T\hat{\theta} - kr
$$

> ⚠️ 黑板更正：黑板寫 $u = Y^T\hat{\theta} - kr$。既然動態是 $+u$，前饋項要是 $-Y^T\hat{\theta}$，才會和 $Y^T\theta$ 相減成 $Y^T\tilde{\theta}$。這裡是示意，老師口頭也只說「加或減 $kr$」。

[▶ 16:12](https://youtu.be/2I9vuQxIOps?t=972) 已經有適應控制，為什麼還要學 NN？因為適應控制有一個限制：動態必須能**線性參數化**。NN **沒有這個限制**。收不成 $Y^T\theta$ 時，就把整個未知函數叫作 $f$，用 NN 逼近：

$$
mr = f + u, \qquad f\left(x\right) = W^T\sigma\left(V^T x\right) + \epsilon
$$

[▶ 17:19](https://youtu.be/2I9vuQxIOps?t=1039) NN 只能**逼近**，不能完全取代 $f$。增加神經元或隱藏層的數量，可以讓 $\epsilon$ 變小。

| | 適應控制 | NN 控制 |
|---|---|---|
| 模型 | $Y^T\theta$ | $W^T\sigma\left(V^T x\right) + \epsilon$ |
| 未知的東西 | 常數 $\theta$ | 理想權重 $W, V$ |
| 前提 | 必須線性參數化 | 輸入在緊緻集合內 |
| 殘餘誤差 | 無 | $\epsilon$ |

### 2.2 估計與估計誤差

[▶ 17:50](https://youtu.be/2I9vuQxIOps?t=1070) 理想權重 $W, V$ 不知道，所以用估計值 $\hat{W}, \hat{V}$（影格 `25/01155.jpg`）：

$$
\hat{f} = \hat{W}^T\sigma\left(\hat{V}^T x\right)
$$

$$
\tilde{W} \triangleq W - \hat{W}, \qquad
\tilde{V} \triangleq V - \hat{V}, \qquad
\tilde{\sigma} \triangleq \sigma - \hat{\sigma} = \sigma\left(V^T x\right) - \sigma\left(\hat{V}^T x\right)
$$

[▶ 19:00](https://youtu.be/2I9vuQxIOps?t=1140) $\tilde{\sigma}$ 是「用真權重」和「用估計權重」時，激活函數輸出的差。

---

## 3. 用在 Euler–Lagrange 系統

### 3.1 為什麼要定義期望軌跡上的函數

[▶ 19:00](https://youtu.be/2I9vuQxIOps?t=1140) 系統：

$$
M\left(q\right)\ddot{q} + V_m\left(q, \dot{q}\right)\dot{q} + G\left(q\right) + F\left(\dot{q}\right) + \tau_d = \tau
$$

[▶ 19:31](https://youtu.be/2I9vuQxIOps?t=1171) 定義一個**輔助函數**，形式和左邊一樣，但全部換成期望軌跡：

$$
\boxed{f_d\left(q_d, \dot{q}_d, \ddot{q}_d\right) \triangleq M\left(q_d\right)\ddot{q}_d + V_m\left(q_d, \dot{q}_d\right)\dot{q}_d + G\left(q_d\right) + F\left(\dot{q}_d\right)}
$$

[▶ 20:05](https://youtu.be/2I9vuQxIOps?t=1205) 為什麼不直接逼近真實狀態上的動態？

1. NN 的逼近性質要求輸入 $x$ 在**緊緻集合**內，也就是 $x$ 必須有界。
2. [▶ 20:47](https://youtu.be/2I9vuQxIOps?t=1247) 但 $x$ 如果是狀態，在證明穩定之前，**不能先假設它有界**。
3. [▶ 21:25](https://youtu.be/2I9vuQxIOps?t=1285) 期望軌跡是自己設計的，$q_d, \dot{q}_d, \ddot{q}_d$ 本來就有界，所以條件自動成立。

> 以下**不是逐字稿內容**，是補充：老師說「compact 就是 bounded」。在 $\mathbb{R}^n$ 裡，嚴格的說法是**閉而且有界**。這裡只要有界就夠，因為有界的軌跡一定裝得進某個閉球裡。

### 3.2 誤差訊號與開迴路動態

[▶ 22:33](https://youtu.be/2I9vuQxIOps?t=1353) 定義三層誤差（影格 `25/01530.jpg`）：

$$
e_1 = q_d - q, \qquad e_2 = \dot{e}_1 + \alpha_1 e_1, \qquad r = \dot{e}_2 + \alpha_2 e_2
$$

代入動態：

$$
\boxed{M\left(q\right)r = f_d + S + \tau_d - \tau}
$$

[▶ 23:38](https://youtu.be/2I9vuQxIOps?t=1418) $S$ 收集所有「真實值減期望值」的差：

$$
\begin{aligned}
S \triangleq\ & M\left(q\right)\left(\alpha_1\dot{e}_1 + \alpha_2 e_2\right) + M\left(q\right)\ddot{q}_d - M\left(q_d\right)\ddot{q}_d \\
&+ V_m\left(q, \dot{q}\right)\dot{q} - V_m\left(q_d, \dot{q}_d\right)\dot{q}_d + G\left(q\right) - G\left(q_d\right) + F\left(\dot{q}\right) - F\left(\dot{q}_d\right)
\end{aligned}
$$

於是動態分成兩部分：$S$ 能用**誤差的函數**當上界，$f_d$ 能用 **NN** 逼近。

> 以下**不是逐字稿內容**，是驗算：$r = \ddot{e}_1 + \alpha_1\dot{e}_1 + \alpha_2 e_2 = \ddot{q}_d - \ddot{q} + \alpha_1\dot{e}_1 + \alpha_2 e_2$。乘上 $M\left(q\right)$，用動態把 $-M\left(q\right)\ddot{q}$ 換成 $V_m\dot{q} + G + F + \tau_d - \tau$，再加減 $f_d$，就得到上式。

### 3.3 控制器與權重更新律

[▶ 23:38](https://youtu.be/2I9vuQxIOps?t=1418) 控制器是「NN 前饋 + 回授」：

$$
\boxed{\tau = \hat{f}_d + \mu}, \qquad \hat{f}_d = \hat{W}^T\sigma\left(\hat{V}^T x_d\right)
$$

$\mu$ 是回授項，$x_d$ 由 $q_d, \dot{q}_d, \ddot{q}_d$（和補上的 1）組成。

[▶ 24:46](https://youtu.be/2I9vuQxIOps?t=1486) 權重更新律：

$$
\boxed{
\dot{\hat{W}} = \mathrm{proj}\left(\Gamma_1\hat{\sigma}'\hat{V}^T\dot{x}_d e_2^T\right), \qquad
\dot{\hat{V}} = \mathrm{proj}\left(\Gamma_2\dot{x}_d\left(\hat{\sigma}'^T\hat{W}e_2\right)^T\right)
}
$$

> ⚠️ 黑板更正（影格 `25/01560.jpg`、`25/01830.jpg`）：黑板把兩條的**左邊寫反了**，第一條標成 $\dot{\hat{V}}$、第二條標成 $\dot{\hat{W}}$。從矩陣大小就看得出來（$N$ 是 $x_d$ 補 1 後的長度，$m$ 是輸出個數）：
>
> | 右邊 | 大小 | 應該配 |
> |---|---|---|
> | $\hat{\sigma}'\hat{V}^T\dot{x}_d e_2^T$ | $\left(L + 1\right) \times m$ | $\hat{W}$ |
> | $\dot{x}_d\left(\hat{\sigma}'^T\hat{W}e_2\right)^T$ | $N \times L$ | $\hat{V}$ |

> 以下**不是逐字稿內容**，是推論的：
> 1. **為什麼用 $e_2$ 而不用 $r$？** $r$ 含有 $\ddot{q}$，加速度通常量不到；$e_2$ 只要位置和速度。
> 2. **為什麼是 $\dot{x}_d$ 而不是 $x_d$？** 這組更新律是配合「對 $\tau$ 再微分一次」的設計，$\hat{f}_d$ 微分後就出現 $\dot{x}_d$。這個設計就是[第 26 集](26-rise-control-with-neural-networks-and-switched-systems.md)的 RISE 控制。

### 3.4 投影函數

[▶ 25:39](https://youtu.be/2I9vuQxIOps?t=1539) $\hat{V}$ 是把 $\dot{\hat{V}}$ 積分得到的，可能一直長大。**投影函數**的用途是防止它無界：先設一個門檻，碰到就停（影格 `25/01755.jpg`、`25/01830.jpg`）。

$$
\dot{\hat{V}} =
\begin{cases}
\text{更新律}, & \left|\hat{V}\right| < \text{門檻} \\
0, & \text{其他}
\end{cases}
$$

```text
 V̂
 │━━━━━━━━━━━━━━━━━━━━  門檻
 │        ╭───────────  碰到後停止積分，維持常數
 │     ╭──╯
 │  ╭──╯
 └──────────────────► t
```

[▶ 28:31](https://youtu.be/2I9vuQxIOps?t=1711) 在門檻內就照更新律走；碰到門檻還想往外，就把 $\dot{\hat{V}}$ 設為 0，$\hat{V}$ 留在邊界上。所以 $\hat{V}$ 一定有界。

> 以下**不是逐字稿內容**，是補充：照上面的簡化寫法，$\hat{V}$ 一碰到門檻就**永遠卡住**。標準的投影只擋「往外」的更新，更新方向若是往內，仍然放行。另外要先知道理想權重的大致範圍，門檻才能設在它外面。

### 3.5 學會之後回授就歸零

[▶ 26:45](https://youtu.be/2I9vuQxIOps?t=1605) 這個控制器和適應控制的架構一樣：一個學習項加一個回授項。差別只在不需要線性參數化。

[▶ 27:22](https://youtu.be/2I9vuQxIOps?t=1642) $f_d$ 是沿著期望軌跡所需要的力矩。[▶ 28:31](https://youtu.be/2I9vuQxIOps?t=1711) 若 $\hat{f}_d = f_d$，就代表 NN 學會了動態，前饋給的正好是需要的力矩。$\mu$ 只在有誤差要補償時才存在，這時會歸零。

> 以下**不是逐字稿內容**，是提醒：這是理想情況。實際上還有 $\epsilon$ 和干擾 $\tau_d$，$\mu$ 必須負責抵消它們，所以不會剛好是零。

[▶ 30:20](https://youtu.be/2I9vuQxIOps?t=1820) 【口頭】老師說這只是概論，不期望大家一堂課就懂。先知道有這個工具，以後研究需要時再回來查。

---

## 4. 一頁速查表

| 項目 | 式子 | 關鍵想法 |
|---|---|---|
| 單一輸出 | $y_i = \sum_j w_{ij}\sigma\left(\sum_k v_{jk}x_k + \theta_{vj}\right) + \theta_{wi}$ | 兩個偏移都在加總外面 |
| 矩陣形式 | $y = W^T\sigma\left(V^T x\right)$ | $x$ 和 $\sigma$ 各補一個 1 來吸收偏移 |
| 函數逼近 | $f = W^T\sigma\left(V^T x\right) + \epsilon$ | 不需要線性參數化 |
| **關鍵步驟** | 用 $f_d\left(q_d, \dot{q}_d, \ddot{q}_d\right)$ 取代真實動態 | 期望軌跡有界，NN 才能合法使用 |
| 開迴路動態 | $Mr = f_d + S + \tau_d - \tau$ | $S$ 是真實與期望的差，用誤差當上界 |
| 控制器 | $\tau = \hat{W}^T\sigma\left(\hat{V}^T x_d\right) + \mu$ | NN 前饋 + 回授 |
| 更新律 | $\dot{\hat{W}}, \dot{\hat{V}} = \mathrm{proj}\left(\cdot\right)$，用 $e_2$ | $r$ 含加速度，不能用 |
| 投影 | 碰到門檻就停止積分 | 保證 $\hat{W}, \hat{V}$ 有界 |

---

## 5. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 回授項 $\mu$ 還沒設計 | [第 26 集](26-rise-control-with-neural-networks-and-switched-systems.md)：用 RISE 設計 $\dot{\mu}$ |
| 逼近誤差 $\epsilon$ | 第 26 集：RISE 的 $\mathrm{sgn}$ 項把它抵消，得到漸近穩定 |
| $e_1, e_2, r$ 與 $f_d + S$ 的分法 | 第 26 集直接沿用 |

---

## 附：本集一句話總結

> **把偏移吸收進矩陣，網路就是 $y = W^T\sigma\left(V^T x\right)$；動態不能線性參數化時，用它去逼近期望軌跡上的 $f_d$ 當前饋，再加回授 $\mu$，並用投影保證權重有界。**

---

*筆記依據程登湖教授「非線性控制系統」Lec25 第十五週錄影逐字稿（whisper large-v3-turbo，31:25）、影片黑板畫面與論文 `ANN Lewis.pdf` p. 207 整理。*
