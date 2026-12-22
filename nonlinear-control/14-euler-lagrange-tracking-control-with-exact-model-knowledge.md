---
course: 非線性控制系統（陽明交大機械系，程登湖，106 學年度）
episode: 14
lecture: Lec14（第九週）
date: Week 9
video: https://youtu.be/rONOW7GL6IQ
notes: 本集以投影片與黑板為主，未指定課本章節
---

# 第 14 集 · 第九週：Euler–Lagrange 系統與已知模型的追蹤控制 [▶ 影片](https://youtu.be/rONOW7GL6IQ)

← 上一集：[13](13-high-frequency-and-adaptive-control.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[15](15-robust-tracking-high-gain-for-euler-lagrange.md) →

> **課程**：非線性控制系統（Nonlinear Control Systems），國立陽明交通大學（原交通大學 106 學年度）機械工程學系 — 第 14 集
> **講者**：程登湖教授
> **來源**：YouTube 錄影逐字稿（34:46，whisper large-v3-turbo，英語為主）＋ 影片投影片／黑板畫面核對
> **標記說明**：
> - `【口頭】` 講者口頭補充，投影片沒有
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「Euler–Lagrange systems」聽成「oil-lagrange／all the Grange／Grand J systems」，「open-loop」聽成「open-door／open-root／open-new／open-tooth」，「closed-loop」聽成「closed-tooth／closer」，「feedforward」聽成「fee-for-wall／feed for work／free forward」，「tracking」聽成「tricking／checking」，「filtered tracking error」聽成「filter tricking error」，「$\tau$（torque）」聽成「talk／true／power」，「$\dot e$」聽成「eta／E-dial」，「Lyapunov function」聽成「Leopard／labor／liberal／abort／table／double function」，「radially unbounded」聽成「ready unbounded」，「known constant」聽成「non-constant」。以下正文均已依投影片與黑板還原。

> 這一集把控制目標從「讓 $x$ 回到零」換成「讓機器手臂的角度 $q$ **跟上**指定的軌跡 $q_d\left(t\right)$」。系統是 $m\ddot{q} + mgl\sin\left(q\right) = \tau$，模型完全已知。困難在於：控制輸入 $\tau$ 影響的是 $\ddot{q}$，所以 $V$ 選不好，控制輸入就進不來，或者只能得到 NSD。解法是定義**濾波追蹤誤差** $r = \dot{e} + \alpha e$，取 $V = \frac{1}{2}mr^2$，就能讓 $r \to 0$，進而 $e, \dot{e} \to 0$。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 系統與控制目標](#1-系統與控制目標)
  - [1.1 Euler–Lagrange 系統](#11-eulerlagrange-系統)
  - [1.2 追蹤控制](#12-追蹤控制)
  - [1.3 為什麼要微分兩次？](#13-為什麼要微分兩次)
- [2. 設計流程](#2-設計流程)
  - [2.1 回授、強健與前饋項](#21-回授強健與前饋項)
  - [2.2 六個步驟](#22-六個步驟)
- [3. 三種 Lyapunov 函數](#3-三種-lyapunov-函數)
  - [3.1 選項 1：控制輸入進不來](#31-選項-1控制輸入進不來)
  - [3.2 選項 2：只能得到 NSD](#32-選項-2只能得到-nsd)
  - [3.3 濾波追蹤誤差 $r$](#33-濾波追蹤誤差-r)
  - [3.4 選項 3：成功](#34-選項-3成功)
- [4. 一頁速查表](#4-一頁速查表)
- [5. 與後續集數的連結](#5-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本 |
|---|---|---|
| Euler–Lagrange 系統 | [▶ 00:00](https://youtu.be/rONOW7GL6IQ?t=0) | — |
| 追蹤控制的目標與假設 | [▶ 04:19](https://youtu.be/rONOW7GL6IQ?t=259) | — |
| 回授、強健、前饋項；設計流程 | [▶ 08:08](https://youtu.be/rONOW7GL6IQ?t=488) | — |
| 選項 1、選項 2 為什麼不行 | [▶ 16:40](https://youtu.be/rONOW7GL6IQ?t=1000) | — |
| 濾波追蹤誤差與選項 3 | [▶ 26:02](https://youtu.be/rONOW7GL6IQ?t=1562) | — |

---

## 1. 系統與控制目標

### 1.1 Euler–Lagrange 系統

[▶ 00:35](https://youtu.be/rONOW7GL6IQ?t=35) 這類系統可以描述很多東西，例如機器手臂。本集用單一關節的版本：

$$
m\ddot{q} + mgl\sin\left(q\right) = \tau
$$

| 符號 | 意思 |
|---|---|
| $q,\ \dot{q},\ \ddot{q}$ | 關節角度、角速度、角加速度 |
| $m$ | 質量（或慣量） |
| $l$ | 連桿的幾何常數 |
| $g$ | 重力 |
| $\tau$ | 力矩，由馬達輸出，是**控制輸入** |

本集的假設是**精確模型（EMK）**：$m$、$l$ 都是已知常數，$q$ 和 $\dot{q}$ 可以量測。

【口頭】[▶ 02:42](https://youtu.be/rONOW7GL6IQ?t=162) 角度用編碼器（encoder）量。編碼器是數位元件，雜訊通常很小，所以可以用數值微分得到 $\dot{q}$。但 $\ddot{q}$ 通常量不到，**不能寫進控制器**。

兩邊除以 $m$，寫成控制設計常用的形式：

$$
\ddot{q} = -gl\sin\left(q\right) + \frac{\tau}{m}
$$

> ⚠️ 投影片更正：[▶ 04:15](https://youtu.be/rONOW7GL6IQ?t=255) 的投影片寫成 $-\dfrac{\tau}{m}$，後面黑板的選項 2 也沿用這個負號。由原式可知應為 $+\dfrac{\tau}{m}$；[▶ 08:00](https://youtu.be/rONOW7GL6IQ?t=480) 的投影片與選項 3 的黑板都是正號。

### 1.2 追蹤控制

[▶ 04:19](https://youtu.be/rONOW7GL6IQ?t=259) 例如汽車工廠要手臂沿著一條路徑噴漆，這條路徑就是**期望軌跡** $q_d\left(t\right)$，由使用者指定。定義**追蹤誤差**：

$$
e = q_d\left(t\right) - q\left(t\right)
$$

- **目標**：$t \to \infty$ 時 $e \to 0$，稱為**漸近追蹤**（asymptotic tracking）。
- **假設**：$q_d, \dot{q}_d, \ddot{q}_d$ 都已知而且有界（$\in L_\infty$）。【口頭】指定一條加速度無限大的軌跡沒有意義，那是在給自己找麻煩。

| | 調節（regulation） | 追蹤（tracking） |
|---|---|---|
| 目標 | $q \to 0$ | $q \to q_d\left(t\right)$ |
| 要變成零的東西 | 狀態 | **誤差** $e$ |

### 1.3 為什麼要微分兩次？

[▶ 06:32](https://youtu.be/rONOW7GL6IQ?t=392) 設計控制器之前，先看誤差怎麼變化：

1. $\dot{e} = \dot{q}_d - \dot{q}$ → 沒有控制輸入。
2. $\ddot{e} = \ddot{q}_d - \ddot{q}$ → $\ddot{q}$ 裡面有 $\tau$，**控制輸入出現了**。

力矩控制的是角加速度，不是角速度。所以要一直微分，直到 $\ddot{q}$ 出現，才能代入系統動態。

---

## 2. 設計流程

### 2.1 回授、強健與前饋項

[▶ 08:38](https://youtu.be/rONOW7GL6IQ?t=518) 控制器裡的項，看的是**功能**，不是長相：

| 項 | 例子 | 功能 |
|---|---|---|
| 回授（feedback） | $-kx$ | 把迴路閉合，確保穩定 |
| 強健（robust） | $v_R = -k_2x$ | 對付擾動和雜訊 |
| 前饋（feedforward） | $\ddot{q}_d$ | 把期望軌跡的資訊先告訴控制器 |

$-kx$ 和 $-k_2x$ 長得一樣，但負責的事不同。

【口頭】[▶ 12:24](https://youtu.be/rONOW7GL6IQ?t=744) 前饋就像開車時用眼睛看前面的彎道，先知道彎道的半徑，再決定方向盤怎麼打。

- **回授**：誤差**已經發生**了，再去補償。
- **前饋**：**先知道**接下來要去哪裡，提早補償。

調節問題的目標不會動，所以不需要前饋；追蹤問題的目標會動，加上前饋效果比較好。

### 2.2 六個步驟

[▶ 14:34](https://youtu.be/rONOW7GL6IQ?t=874)

1. 寫出開迴路動態：$m\ddot{q} + mgl\sin\left(q\right) = \tau$。
2. 設計控制器：$\tau$ = 前饋項 + 回授項。
3. 代回去，得到閉迴路動態，例如 $\dot{e} = g\left(e\right)$。
4. 選 Lyapunov 函數 $V\left(e\right)$，通常要 PD 且徑向無界。
5. 求導：$\dot{V}\left(e\right) = \dfrac{\partial V}{\partial e}\dot{e}$，代入閉迴路動態。
6. 調整控制器，讓 $\dot{V}$ 是 ND（漸近追蹤），或至少是 NSD（穩定）。

---

## 3. 三種 Lyapunov 函數

[▶ 16:08](https://youtu.be/rONOW7GL6IQ?t=968)

| 選項 | $V$ | 想要的 $\dot{V}$ | 結果 |
|---|---|---|---|
| 1 | $\frac{1}{2}me^2$ | $-kme^2$ | ✗ 控制輸入進不來 |
| 2 | $\frac{1}{2}me^2 + \frac{1}{2}m\dot{e}^2$ | $-ke^2 - k\dot{e}^2$ | ✗ 只能得到 NSD |
| 3 | $\frac{1}{2}mr^2$，$r = \dot{e} + \alpha e$ | $-kr^2$ | ✓ |

### 3.1 選項 1：控制輸入進不來

[▶ 16:40](https://youtu.be/rONOW7GL6IQ?t=1000) $V = \frac{1}{2}me^2$ 是 PD、徑向無界，本身沒有錯。但求導後

$$
\dot{V} = em\dot{e} = em\left(\dot{q}_d - \dot{q}\right)
$$

裡面只有 $\dot{q}$，沒有 $\ddot{q}$，所以 $\tau$ 代不進來。到這裡就走不下去了。

### 3.2 選項 2：只能得到 NSD

[▶ 18:12](https://youtu.be/rONOW7GL6IQ?t=1092) 加上 $\frac{1}{2}m\dot{e}^2$，就會出現 $\ddot{e}$：

$$
\begin{aligned}
\dot{V} &= em\dot{e} + \dot{e}m\ddot{e} \\
&= em\dot{e} + \dot{e}m\left(\ddot{q}_d + gl\sin\left(q\right) - \frac{\tau}{m}\right)
\end{aligned}
$$

現在可以設計 $\tau$ 了。黑板的做法（[▶ 22:04](https://youtu.be/rONOW7GL6IQ?t=1324)）是消掉非線性項和 $\ddot{q}_d$，再加一項做出 $-\dot{e}^2$：

$$
\tau = m\left(gl\sin\left(q\right) + \ddot{q}_d + \dot{e}\right) \quad\Longrightarrow\quad \dot{V} = em\dot{e} - m\dot{e}^2
$$

**問題**（[▶ 24:25](https://youtu.be/rONOW7GL6IQ?t=1465)）：$\tau$ 前面永遠乘著 $\dot{e}$。不管怎麼設計 $\tau$，都做不出 $-e^2$。投影片的說法是：第二項和第一項互相獨立。

【口頭】所以問題不在控制器，而在 **$V$ 選錯了**；這個 $V$ 最多得到 NSD。

> ⚠️ 投影片更正：選項 2 的步驟 4、5，$\dot{e}\left(\ddot{q}_d - \ddot{q}\right)$ 前面漏了 $m$；黑板有寫 $m$。

> 以下**不是逐字稿內容**，是推論的：
> 1. **NSD 怎麼來**：在 $\tau$ 裡多放一個 $me$，就能消掉交叉項 $em\dot{e}$。取 $\tau = m\left(\ddot{q}_d + gl\sin\left(q\right) + e + k\dot{e}\right)$，得 $\dot{V} = -km\dot{e}^2$，沒有 $e^2$，所以是 NSD。
> 2. **這個控制器其實有用**：閉迴路是 $\ddot{e} + k\dot{e} + e = 0$，是穩定的線性系統，$e$ 會收斂到零。它對 $e$ 來說是自治系統，也可以用 LaSalle 證明。所以「選項 2 不行」是指**這個 $V$ 無法直接給出 ND**，不是控制器一定失敗。

### 3.3 濾波追蹤誤差 $r$

[▶ 26:02](https://youtu.be/rONOW7GL6IQ?t=1562) 選項 2 失敗，是因為 $e$ 和 $\dot{e}$ 分開放。所以把它們**合成一個訊號**，叫**濾波追蹤誤差**（filtered tracking error）：

$$
\boxed{r = \dot{e} + \alpha e}, \qquad \alpha > 0
$$

$\alpha$ 是正的常數，也可以看成控制增益。

之後的證明只會告訴我們 $r \to 0$，但真正要的是 $e \to 0$。所以需要下面的引理。

> **引理**：若 $r \in L_\infty$ 且 $t \to \infty$ 時 $r \to 0$，則 $e \to 0$、$\dot{e} \to 0$。

投影片列出三個性質：

| 如果 | 那麼 |
|---|---|
| $r \in L_\infty$ | $e, \dot{e} \in L_\infty$ |
| $r \in L_2$ | $e, \dot{e} \in L_2$ |
| $r \to 0$ | $e, \dot{e} \to 0$ |

> ⚠️ 投影片更正：投影片（影格 `14/01605.jpg`）的證明有三處要改：
> 1. 由 $\left|\dot{e} + \alpha e\right| < \varepsilon$ 推出 $\left|\dot{e}\right| + \alpha\left|e\right| < \varepsilon$ **不成立**。三角不等式的方向相反。例如 $e = 1$、$\dot{e} = -\alpha$ 時，左邊是 $0$，但 $\left|\dot{e}\right| + \alpha\left|e\right| = 2\alpha$。
> 2. 最後的 $\left(1 + e^{-\alpha t}\right)$ 應為 $\left(1 - e^{-\alpha t}\right)$。
> 3. 「$\left|e\left(t\right)\right| < 0$」應為「$\left|e\left(t\right)\right| \to 0$」。
>
> 引理本身是對的，下面是修正後的證明。

> 以下**不是逐字稿內容**，是補上的證明。把 $r = \dot{e} + \alpha e$ 看成一階線性方程 $\dot{e} = -\alpha e + r$，直接解：
> $$
> e\left(t\right) = e^{-\alpha\left(t - t_0\right)}e\left(t_0\right) + \int_{t_0}^{t}e^{-\alpha\left(t - s\right)}r\left(s\right)ds
> $$
> 1. **有界**：若 $t \ge t_0$ 時 $\left|r\right| \le \varepsilon$，則
>    $$
>    \left|e\left(t\right)\right| \le \left|e\left(t_0\right)\right|e^{-\alpha\left(t - t_0\right)} + \frac{\varepsilon}{\alpha}\left(1 - e^{-\alpha\left(t - t_0\right)}\right)
>    $$
> 2. **趨近零**：因為 $r \to 0$，任取 $\varepsilon > 0$，都能找到 $t_0$，使之後 $\left|r\right| \le \varepsilon$。由上式，$\left|e\right|$ 最後不會超過 $\varepsilon/\alpha$（極限意義下）。$\varepsilon$ 可以任意小，所以 $e \to 0$。
> 3. 最後 $\dot{e} = r - \alpha e \to 0$。
>
> 這也說明了「濾波」的意思：$e$ 就是 $r$ 通過一階低通濾波器 $\dfrac{1}{s + \alpha}$ 的輸出。

### 3.4 選項 3：成功

[▶ 29:11](https://youtu.be/rONOW7GL6IQ?t=1751) 取 $V = \frac{1}{2}mr^2$。因為 $\dot{r} = \ddot{e} + \alpha\dot{e}$，裡面有 $\ddot{q}$，所以控制輸入會出現：

$$
\begin{aligned}
\dot{V} &= rm\dot{r} = rm\left(\ddot{e} + \alpha\dot{e}\right) \\
&= rm\left(\ddot{q}_d + gl\sin\left(q\right) - \frac{\tau}{m} + \alpha\dot{e}\right)
\end{aligned}
$$

想要括號裡只剩 $-kr$，就設計（[▶ 31:48](https://youtu.be/rONOW7GL6IQ?t=1908)）：

$$
\boxed{\tau = m\left(\ddot{q}_d + gl\sin\left(q\right) + \alpha\dot{e} + kr\right)}
$$

| 項 | 作用 |
|---|---|
| $\ddot{q}_d$ | 前饋：期望加速度 |
| $gl\sin\left(q\right)$ | 消掉非線性項（重力） |
| $\alpha\dot{e}$ | 消掉交叉項 |
| $kr$ | 回授：產生 $-r^2$ |

每一項都是已知或可量測的（$\dot{e} = \dot{q}_d - \dot{q}$ 可量測），所以做得出來。代入後：

$$
\dot{V} = -kmr^2
$$

$V$ 對 $r$ 是 PD 且徑向無界，$\dot{V}$ 是 ND，所以 $r \to 0$；再由 §3.3 的引理，$e \to 0$、$\dot{e} \to 0$。**角度跟上了，角速度也跟上了**（[▶ 34:10](https://youtu.be/rONOW7GL6IQ?t=2050)）。

> ⚠️ 投影片更正：依投影片的 $\tau$ 代入，結果是 $\dot{V} = -kmr^2$；投影片步驟 4 寫 $-kr^2$，少了 $m$。黑板與口述是 $KmR$。$m > 0$，結論不變。

> 以下**不是逐字稿內容**，是推論的：
> 1. **收斂速度**：閉迴路是 $\dot{r} = -kr$，所以 $r\left(t\right) = r\left(0\right)e^{-kt}$，是指數收斂。$k$ 決定 $r$ 多快到零，$\alpha$ 決定 $e$ 多快跟著 $r$ 到零。
> 2. **這也是回授線性化**：控制器消掉所有非線性項，剩下線性系統，和[第 12 集](12-feedback-linearization-and-high-gain-control.md)的想法一樣，因此同樣需要精確模型。
> 3. **數值檢查**：$m = 2$、$l = 0.5$、$k = 3$、$\alpha = 2$、$q_d = \sin t$、$q\left(0\right) = 1$、$\dot{q}\left(0\right) = 0$。模擬到 $t = 15$，$e$ 和 $\dot{e}$ 都降到接近零，$r$ 和 $r\left(0\right)e^{-kt}$ 一致。

---

## 4. 一頁速查表

| 目的 | 式子 | 關鍵一步 |
|---|---|---|
| 系統 | $\ddot{q} = -gl\sin\left(q\right) + \dfrac{\tau}{m}$ | $\tau$ 只出現在 $\ddot{q}$ |
| 追蹤誤差 | $e = q_d - q$ | 微分兩次，$\tau$ 才出現 |
| 選項 1 | $\dot{V} = em\dot{e}$ | 沒有 $\ddot{q}$，走不下去 |
| 選項 2 | $\dot{V} = em\dot{e} + \dot{e}m\ddot{e}$ | $\tau$ 只能乘在 $\dot{e}$ 上，做不出 $-e^2$ |
| 濾波追蹤誤差 | $r = \dot{e} + \alpha e$ | 把兩個訊號合成一個 |
| $r \to 0 \Rightarrow e \to 0$ | $\dot{e} = -\alpha e + r$ | 穩定的一階系統，輸入趨近零，輸出也趨近零 |
| 控制器 | $\tau = m\left(\ddot{q}_d + gl\sin\left(q\right) + \alpha\dot{e} + kr\right)$ | 前饋 ＋ 消非線性 ＋ 消交叉項 ＋ 回授 |
| 結果 | $\dot{V} = -kmr^2$ | $r \to 0$，所以 $e, \dot{e} \to 0$ |

---

## 5. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 同一個系統，但 $m$、$l$ 未知 | 第 15 集起（老師在 [▶ 00:35](https://youtu.be/rONOW7GL6IQ?t=35) 預告） |
| 濾波追蹤誤差 $r = \dot{e} + \alpha e$ | 之後的強健與適應追蹤控制 |
| 從 $\dot{V}$ 倒推控制器 | 之後所有設計 |

---

## 附：本集一句話總結

> **要讓手臂跟上軌跡，先把 $e$ 和 $\dot{e}$ 合成 $r = \dot{e} + \alpha e$，再用已知的模型消掉多餘的項、加上回授 $kr$，讓 $r \to 0$，誤差就會跟著到零。**

---

*筆記依據程登湖教授「非線性控制系統」Lec14 第九週錄影逐字稿（whisper large-v3-turbo，34:46）與影片投影片／黑板畫面整理。*
