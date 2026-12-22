---
course: 非線性控制系統（陽明交大機械系，程登湖，106 學年度）
episode: 20
lecture: Lec20（第十一週）
date: Week 11
video: https://youtu.be/VN1k6pZY4j0
notes: 本集承接第 19 集機器手臂反步法推導，並以機電系統（馬達電壓內迴路）與三階系統說明反步法優勢與複雜度
---

# 第 20 集 · 第十一週：機器手臂反步法補完、機電系統與高階反步法 [▶ 影片](https://youtu.be/VN1k6pZY4j0)

← 上一集：[19](19-backstepping-robot-manipulator-kinematics-and-dynamics.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[21](21-backstepping-robust-control-with-disturbance.md) →

> **課程**：非線性控制系統（Nonlinear Control Systems），國立陽明交通大學（原交通大學 106 學年度）機械工程學系 — 第 20 集
> **講者**：程登湖教授
> **來源**：YouTube 錄影逐字稿（39:23，whisper large-v3-turbo，英語為主、偶有中文）＋ 影片投影片／黑板畫面核對
> **標記說明**：
> - `【口頭】` 講者口頭補充，投影片沒有
> - `【Q&A】` 課堂提問與回答
> - `【課堂討論】` 老師在課堂上出的思考題與討論
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「backstepping」聽成「backstab pin／backstabbing」，「mechatronic systems（機電系統）」聽成「mechanically systems, Jidian Jidou」，「open-loop」聽成「open-tooth／open-root」，「closed-loop」聽成「cross-loop／cross-root／crossover」，「objective」聽成「adjective」，「filtered tracking error」聽成「filter tracking air」，「Lyapunov function」聽成「level／approach function」，「skew-symmetric」聽成「skewed symmetric」，「chain rule」聽成「change rules」，「asymptotic」聽成「syntactic／synthetic」，「high gain」聽成「high GAN」，「task space」聽成「text space」，「$\eta$」聽成「A tie／Leta／foranda」。另外 [▶ 09:39](https://youtu.be/VN1k6pZY4j0?t=579) 與 [▶ 35:40](https://youtu.be/VN1k6pZY4j0?t=2140) 附近有零星幻聽亂碼。以下正文均已依投影片與黑板還原。

> 這一集把反步法推進到真實機電系統與高階系統：先完整帶完第 19 集機器手臂（運動學＋動力學）的逐步推導並回答實作疑問；接著引入**機電系統**（單連桿機械外迴路＋直流馬達電流／電壓內迴路），對比「不用反步法（被迫需要量測 $\dot{I}$）」與「使用反步法（只需 $q, \dot{q}, I$ 即可達 GES）」及「工程簡易 P/PI 解（只有 UUB）」的差異；最後用反例說明何時**不能**用反步法，並以三階系統展示多層虛擬控制會帶來高階導數的實作複雜度。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 機器手臂反步法完整推導與實作 Q&A](#1-機器手臂反步法完整推導與實作-qa)
  - [1.1 逐步推導回顧（承第 19 集）](#11-逐步推導回顧承第-19-集)
  - [1.2 實作疑問：方塊圖裡沒有 $\eta$，怎麼寫進程式？](#12-實作疑問方塊圖裡沒有-eta怎麼寫進程式)
- [2. 機電系統（Mechatronic Systems）：為什麼需要反步法？](#2-機電系統mechatronic-systems為什麼需要反步法)
  - [2.1 機械外迴路與電機內迴路模型](#21-機械外迴路與電機內迴路模型)
  - [2.2 不用反步法的代價：被迫用到 $\dot{I}$](#22-不用反步法的代價被迫用到-doti)
- [3. 機電系統的反步法控制器設計與穩定性分析](#3-機電系統的反步法控制器設計與穩定性分析)
  - [3.1 System 1（機械系統）：虛擬電流 $I_d$](#31-system-1機械系統虛擬電流-i_d)
  - [3.2 System 2（電機系統）：實體電壓 $v$](#32-system-2電機系統實體電壓-v)
  - [3.3 複合 Lyapunov 分析（兩組交叉項抵消）](#33-複合-lyapunov-分析兩組交叉項抵消)
  - [3.4 工程簡易解（P/PI 內迴路）vs. 反步法](#34-工程簡易解ppi-內迴路vs-反步法)
- [4. 反步法的適用條件與三階系統範例](#4-反步法的適用條件與三階系統範例)
  - [4.1 反例：缺乏串級耦合就不能用反步法](#41-反例缺乏串級耦合就不能用反步法)
  - [4.2 三階串級系統與高階導數複雜度](#42-三階串級系統與高階導數複雜度)
- [5. 一頁速查表](#5-一頁速查表)
- [6. 與後續集數的連結](#6-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本 |
|---|---|---|
| 機器手臂反步法逐步推導（承第 19 集） | [▶ 00:00](https://youtu.be/VN1k6pZY4j0?t=0) | — |
| 機電系統模型（機械＋電機內外迴路） | [▶ 12:01](https://youtu.be/VN1k6pZY4j0?t=721) | — |
| 不用反步法為何失敗（出現 $\dot{I}$）與實作 Q&A | [▶ 15:44](https://youtu.be/VN1k6pZY4j0?t=944) | — |
| 機電系統反步法設計、GES 證明與工程解比較 | [▶ 21:28](https://youtu.be/VN1k6pZY4j0?t=1288) | — |
| 反步法反例與三階串級系統設計 | [▶ 33:29](https://youtu.be/VN1k6pZY4j0?t=2009) | `Khalil` §14.3（p. 595，strict-feedback） |

---

## 1. 機器手臂反步法完整推導與實作 Q&A

### 1.1 逐步推導回顧（承第 19 集）

[▶ 00:00](https://youtu.be/VN1k6pZY4j0?t=0) 老師從[第 19 集](19-backstepping-robot-manipulator-kinematics-and-dynamics.md)的結尾接續，在黑板上重新走一遍兩層系統的推導流程：

1. **System 1（運動學）**：$\dot{x} = J\left(q\right)\dot{q}$，加減 $J\left(q\right)\dot{q}_d$，定義 $\eta \triangleq \dot{q} - \dot{q}_d$，設計虛擬關節速度 $\dot{q}_d = -J^{-1}\left(q\right)kx$，得 CLES 1：$\dot{x} = J\eta - kx$。
2. **System 2（動力學）**：$m\dot{\eta} = m\ddot{q} - m\ddot{q}_d$，其中 $\ddot{q}_d = \dfrac{d}{dt}\left(-J^{-1}\left(q\right)kx\right)$（因為 $\dot{q}_d$ 與第一層耦合，不能隨意指定）。代入實體力矩控制器 $\tau$（見第 19 集 §3.2 正負號更正），消去 $f\left(\dot{q}\right), G\left(q\right), -m\ddot{q}_d$，得 CLES 2：$m\dot{\eta} = -V_m\eta - Jx - k\eta$。
3. **Lyapunov 分析**（[▶ 10:09](https://youtu.be/VN1k6pZY4j0?t=609)）：$V = \frac{1}{2}x^2 + \frac{1}{2}m\left(q\right)\eta^2$。求導時因 $m\left(q\right)$ 隨時間變化而跑出 $\frac{1}{2}\dot{m}\eta^2$，與 $-V_m\eta^2$ 依**反對稱性質** $\eta\left(\frac{1}{2}\dot{m} - V_m\right)\eta = 0$ 相消；$+xJ\eta$ 與 $-\eta Jx$ 互消，得 $\dot{V} = -kx^2 - k\eta^2$（ND $\Rightarrow x, \eta \to 0$）。

### 1.2 實作疑問：方塊圖裡沒有 $\eta$，怎麼寫進程式？

【Q&A】[▶ 17:43](https://youtu.be/VN1k6pZY4j0?t=1063) 課堂上有同學發問：系統方塊圖裡只看得到 $\tau$、$\dot{q}$、$x$，根本沒畫出 $\eta$（影格 `20/01080.jpg`），那控制器裡的 $\eta$ 要怎麼實作？

老師釐清**物理訊號**與**控制器內部訊號**的差別：

- **實體連接**：System 2 接受實體力矩 $\tau$，輸出實體關節速度 $\dot{q}$，直接驅動 System 1；$\dot{q}_d$ 與 $\eta$ 都**不是物理存在的硬體訊號**。
- **程式實作**：你實際上只輸出**實體控制器 $\tau$**，不必「實體輸出」$\dot{q}_d$。但 $\tau$ 的算式裡用到了 $\eta = \dot{q} - \dot{q}_d$，其中 $\dot{q}$ 是感測器量到的，$\dot{q}_d = -J^{-1}\left(q\right)kx$ 是已知公式算出的——兩者相減就是程式內部的輔助變數 $\eta$，直接代進 $\tau$ 計算即可。

---

## 2. 機電系統（Mechatronic Systems）：為什麼需要反步法？

### 2.1 機械外迴路與電機內迴路模型

[▶ 12:01](https://youtu.be/VN1k6pZY4j0?t=721) 之前假設可以直接命令馬達「輸出想要的力矩 $\tau$」，但實際上馬達力矩由**電流 $I$** 決定，而電流又由**輸入電壓 $v$** 透過電樞電路（一階 ODE）驅動。這就是典型的**機電系統**（影格 `20/00780.jpg`）：

$$
\begin{cases}
\text{System 1（機械外迴路）：} & m\ddot{q} + mgl\sin\left(q\right) = \tau, \qquad \tau = k_\tau I \\
\text{System 2（電機內迴路）：} & L\dot{I} + RI + k_v\dot{q} = v
\end{cases}
$$

| 符號 | 物理意義 |
|---|---|
| $q,\ \dot{q},\ \ddot{q}$ | 單連桿關節角度、角速度、角加速度 |
| $\tau = k_\tau I$ | 馬達力矩與電樞電流 $I$ 成正比（$k_\tau$ 為力矩常數） |
| $L,\ R$ | 馬達電樞電感（inductance）、電阻（resistance） |
| $k_v\dot{q}$ | 反電動勢（back-EMF）項，與馬達角速度 $\dot{q}$ 耦合 |
| $v$ | **實體控制輸入**：輸入給馬達的電壓 |

- **假設**：**精確模型（EMK）**（$m, g, l, k_\tau, L, R, k_v$ 全部已知）；$q, \dot{q}, I$ 皆可量測。
- **目標**：設計**電壓 $v$**，讓關節角度追蹤期望軌跡 $q \to q_d\left(t\right)$ as $t \to \infty$（$q_d, \dot{q}_d, \ddot{q}_d, \dddot{q}_d$ 已知有界）。

### 2.2 不用反步法的代價：被迫用到 $\dot{I}$

[▶ 15:44](https://youtu.be/VN1k6pZY4j0?t=944) 老師先示範如果**不用反步法**、硬把兩條方程式合併成一條會發生什麼事（影格 `20/01230.jpg`）：

從電機方程式解出電流 $I$：

$$
I = \frac{v - L\dot{I} - k_v\dot{q}}{R}
$$

> ⚠️ 黑板與投影片更正：黑板（影格 `20/01230.jpg`）與投影片（影格 `20/01305.jpg`，Without using backstepping）皆把分子寫成 $v - L\dot{I} + k_v\dot{q}$，移項時 $k_v\dot{q}$ 漏變號，應為 $v - L\dot{I} - k_v\dot{q}$。

直接代入機械方程式：

$$
m\ddot{q} + mgl\sin\left(q\right) = k_\tau I = k_\tau\frac{v - L\dot{I} - k_v\dot{q}}{R}
$$

表面上實體控制輸入 $v$ 已經出現在機械動態裡了，但要設計 $v$ 消掉右邊多餘的項時，控制器裡會被迫出現 **$L\dot{I}$（電流的時間微分）**（[▶ 20:56](https://youtu.be/VN1k6pZY4j0?t=1256)）：

- 電流 $I$ 可以用電流感測器量測，但**電流的微分 $\dot{I}$ 很難可靠量測或計算**（實務上電流雜訊高，數值微分會嚴重放大雜訊）。
- **結論**：硬合併會付出「需要 $\dot{I}$」的代價；改用**反步法**拆成兩層設計，就能完全避開 $\dot{I}$！

---

## 3. 機電系統的反步法控制器設計與穩定性分析

### 3.1 System 1（機械系統）：虛擬電流 $I_d$

[▶ 21:28](https://youtu.be/VN1k6pZY4j0?t=1288) 因為目標是追蹤 $q \to q_d$，沿用第 14–17 集的**追蹤誤差**與**濾波追蹤誤差**（影格 `20/01380.jpg`、`20/01455.jpg`）：

$$
e \triangleq q_d - q, \qquad r \triangleq \dot{e} + \alpha e \quad \left(\alpha > 0\right)
$$

同時定義 System 2 的**電流追蹤誤差**（輔助訊號）：

$$
\boxed{\eta \triangleq I_d - I}, \qquad \tau_d \triangleq k_\tau I_d
$$

寫出 $m\dot{r}$ 的開迴路誤差動態，並把已知項打包成 $w \triangleq m\ddot{q}_d + mgl\sin\left(q\right)$，再加減虛擬力矩 $\tau_d = k_\tau I_d$：

$$
\begin{aligned}
m\dot{r} &= m\left(\ddot{e} + \alpha\dot{e}\right) \\
&= \underbrace{m\ddot{q}_d + mgl\sin\left(q\right)}_{w} - \tau + \alpha m\dot{e} \\
&= w + \underbrace{\left(\tau_d - \tau\right)}_{k_\tau\left(I_d - I\right) = k_\tau\eta} + \alpha m\dot{e} - k_\tau I_d
\end{aligned}
$$

設計**虛擬電流控制器** $I_d$ 來消去 $w$ 並加上回授項 $kr$（[▶ 23:48](https://youtu.be/VN1k6pZY4j0?t=1428)，影格 `20/01530.jpg`）：

$$
\boxed{I_d = \frac{1}{k_\tau}\left(w + kr\right) = \frac{1}{k_\tau}\left(m\ddot{q}_d + mgl\sin\left(q\right) + kr\right)}
$$

代回並將 $\dot{e}$ 換成 $r - \alpha e$，得 **CLES 1**：

$$
\boxed{m\dot{r} = k_\tau\eta + \alpha m\left(r - \alpha e\right) - kr}
$$

### 3.2 System 2（電機系統）：實體電壓 $v$

[▶ 25:12](https://youtu.be/VN1k6pZY4j0?t=1512) System 2 的目標是讓 $\eta = I_d - I \to 0$。將 $\dot{\eta} = \dot{I}_d - \dot{I}$ 兩邊乘以電感 $L$，代入 $L\dot{I} = v - RI - k_v\dot{q}$（影格 `20/01680.jpg`）：

$$
\text{OLES 2：}\quad L\dot{\eta} = L\dot{I}_d - L\dot{I} = L\dot{I}_d + RI + k_v\dot{q} - v
$$

設計**實體電壓控制器 $v$**（[▶ 26:24](https://youtu.be/VN1k6pZY4j0?t=1584)，影格 `20/01830.jpg`、`20/01980.jpg`）：

$$
\boxed{v = L\dot{I}_d + RI + k_v\dot{q} + k\eta + r^T k_\tau}
$$

（純量情況下 $r^T k_\tau = k_\tau r$；老師寫成 $r^T k_\tau$ 以保留多關節向量擴充的結構。）代入 OLES 2，得 **CLES 2**：

$$
\boxed{L\dot{\eta} = -k\eta - r^T k_\tau}
$$

> 以下**不是逐字稿內容**，是推論的：**$v$ 裡的 $\dot{I}_d$ 真的不需要 $\dot{I}$ 或 $\ddot{q}$ 嗎？** 展開 $I_d$ 的導數：
> $$
> \dot{I}_d = \frac{1}{k_\tau}\left(m\dddot{q}_d + mgl\cos\left(q\right)\dot{q} + k\dot{r}\right)
> $$
> 其中 $\dot{r} = \ddot{q}_d - \ddot{q} + \alpha\dot{e}$。因為機械模型已知，可以直接用可量測的 $I$ 與 $q$ 代換 $\ddot{q} = \dfrac{k_\tau I - mgl\sin\left(q\right)}{m}$，全程**完全不需要量測 $\ddot{q}$ 或 $\dot{I}$**，只需要 $q, \dot{q}, I$ 與期望軌跡至三階導數 $\dddot{q}_d$。這正是反步法勝過直接合併法的原因。

### 3.3 複合 Lyapunov 分析（兩組交叉項抵消）

[▶ 28:14](https://youtu.be/VN1k6pZY4j0?t=1694) 選包含三個誤差（$r, \eta, e$）的複合 Lyapunov 函數（影格 `20/01830.jpg`、`20/01980.jpg`）：

$$
V\left(r, \eta, e\right) = \frac{1}{2}r^T m r + \frac{1}{2}L\eta^2 + \frac{1}{2}e^T \alpha^2 m e
$$

對時間求導，並代入 CLES 1、CLES 2 與 $\dot{e} = r - \alpha e$：

$$
\begin{aligned}
\dot{V} &= r^T m\dot{r} + \eta L\dot{\eta} + e^T\alpha^2 m\dot{e} \\
&= r^T\left[k_\tau\eta + \alpha m\left(r - \alpha e\right) - kr\right] + \eta\left(-k\eta - r^T k_\tau\right) + e^T\alpha^2 m\left(r - \alpha e\right) \\
&= \underbrace{r^T k_\tau\eta - \eta r^T k_\tau}_{= 0\text{（交叉項 1）}} \underbrace{- \alpha^2 m r^T e + \alpha^2 m e^T r}_{= 0\text{（交叉項 2）}} - \left(k - \alpha m\right)r^T r - k\eta^2 - \alpha^3 m e^T e \\
&= -\left(k - \alpha m\right)r^T r - k\eta^2 - \alpha^3 m e^T e
\end{aligned}
$$

只要增益滿足 **$k > \alpha m$**，$\dot{V}$ 即為負定（ND），系統為**全域指數穩定（GES）**（[▶ 31:11](https://youtu.be/VN1k6pZY4j0?t=1871)）：$e, r, \eta \to 0$，角度指數追蹤 $q_d$。

> 以下**不是逐字稿內容**，是推論的：
> 1. 這裡兩層共用同一個符號 $k$；若分別設增益 $k_1, k_2 > 0$，條件是 $k_1 > \alpha m$ 且 $k_2 > 0$。
> 2. 若在虛擬控制 $I_d$ 中順手把 $+\alpha m\dot{e}$ 也放進去消掉（類似[第 14 集](14-euler-lagrange-tracking-control-with-exact-model-knowledge.md)選項 3），則 $V$ 甚至不需要 $\frac{1}{2}\alpha^2 me^2$ 這一項，也不必限制 $k > \alpha m$；本集保留 $\alpha m\dot{e}$ 在外，則與第 15–16 集的 $\alpha^2 m e^2$ 消交叉項技巧前後呼應。

### 3.4 工程簡易解（P/PI 內迴路）vs. 反步法

[▶ 31:47](https://youtu.be/VN1k6pZY4j0?t=1907) 老師在黑板上寫出實務工程師常見的簡易電流內迴路解（影格 `20/01980.jpg`）：

$$
\text{Engineering solution：}\quad v = k_p\left(I_d - I\right) = k_p\eta
$$

| 比較項目 | 工程簡易解（P／PI 電流內迴路） | 反步法（Backstepping） |
|---|---|---|
| 電壓控制律 $v$ | $k_p\eta$（只留回授項） | $L\dot{I}_d + RI + k_v\dot{q} + k\eta + r^T k_\tau$ |
| 實作難度 | 簡單、不必算 $\dot{I}_d$ 與模型項 | 較複雜、需精確模型與前饋／交叉項 |
| 穩定性本質 | 屬於**高增益控制**，僅得 **UUB**（非漸近追蹤） | **GES**（漸近／指數追蹤至零） |
| 控制代價 | 需拉高 $k_p$ 縮小誤差，控制能量大 | 不必靠極端高增益即可達零誤差 |

---

## 4. 反步法的適用條件與三階系統範例

### 4.1 反例：缺乏串級耦合就不能用反步法

【課堂討論】[▶ 33:29](https://youtu.be/VN1k6pZY4j0?t=2009) 老師在黑板寫出以下三階系統，問同學能否用反步法穩定、第一層的虛擬控制是 $x_1$ 還是 $x_2$（影格 `20/02055.jpg`）：

$$
\begin{cases}
\dot{x}_1 = a x_1^2 \\
\dot{x}_2 = x_2 \\
\dot{x}_3 = u
\end{cases}
$$

**答案：兩者都不是，完全不能用反步法！**

- 在機電系統裡，第一層的虛擬控制 $\tau = k_\tau I$ 可以透過第二層的電流 $I$ 改變；
- 但上式中，$\dot{x}_1$ 裡**沒有 $x_2$**，$\dot{x}_2$ 裡**沒有 $x_3$**，三個子系統之間沒有任何傳遞鏈，控制輸入 $u$ 根本影響不到 $x_2$ 與 $x_1$（系統不可控）。

### 4.2 三階串級系統與高階導數複雜度

【課堂討論】[▶ 35:09](https://youtu.be/VN1k6pZY4j0?t=2109) 把上面的系統改成真正有串級耦合的三階系統（影格 `20/02130.jpg`、`20/02280.jpg`）：

$$
\begin{cases}
\dot{x}_1 = a x_1^2 + x_2 \\
\dot{x}_2 = x_3 \\
\dot{x}_3 = u
\end{cases}
$$

現在有兩層誤差與兩個虛擬控制器（$\eta \triangleq x_{2d} - x_2$，$\eta_2 \triangleq x_{3d} - x_3$）：

1. **System 1（目標 $x_1 \to 0$）**：加減 $x_{2d}$，
   $$
   \dot{x}_1 = a x_1^2 + x_2 - x_{2d} + x_{2d} = a x_1^2 - \eta + x_{2d}
   $$
   設計**第一虛擬控制器**：
   $$
   x_{2d} = -a x_1^2 - k x_1 \quad\Longrightarrow\quad \dot{x}_1 = -k x_1 - \eta
   $$

2. **System 2（目標 $\eta \to 0$）**：對 $\eta = x_{2d} - x_2$ 求導並加減 $x_{3d}$，
   $$
   \dot{\eta} = \dot{x}_{2d} - \dot{x}_2 = \dot{x}_{2d} - x_3 + x_{3d} - x_{3d} = \dot{x}_{2d} + \eta_2 - x_{3d}
   $$
   若先只看抵消 $\dot{x}_{2d}$ 並加上回授項，**第二虛擬控制器**應為：
   $$
   x_{3d} = \dot{x}_{2d} + k\eta \quad\Longrightarrow\quad \dot{\eta} = -k\eta + \eta_2
   $$

> ⚠️ **黑板正負號更正**（影格 `20/02280.jpg`）：黑板在 System 2 出現兩處正負號筆誤：
> 1. 由 $\eta_2 = x_{3d} - x_3$ 得 $-x_3 + x_{3d} = +\eta_2$，但黑板右側寫成了 $\dot{\eta} = \dot{x}_{2d} - \eta_2 - x_{3d}$。
> 2. 接著黑板把第二虛擬控制器寫成 $x_{3d} = -\dot{x}_{2d} + k\eta$；若代入 $\dot{\eta} = \dot{x}_{2d} - x_{3d} + \eta_2$ 會得到 $2\dot{x}_{2d} - k\eta + \eta_2$ 而無法消掉 $\dot{x}_{2d}$，正確應為 $x_{3d} = \mathbf{+}\dot{x}_{2d} + k\eta$。
>
> 以下**不是逐字稿內容**，是依完整 Lyapunov 設計補上的：若要同時消去 System 1 在 $V = \frac{1}{2}x_1^2 + \frac{1}{2}\eta^2 + \frac{1}{2}\eta_2^2$ 中留下的交叉項 $-x_1\eta$，應在 $x_{3d}$ 補上 $-x_1$（即 $x_{3d} = \dot{x}_{2d} + k_2\eta - x_1$，得 $\dot{\eta} = -k_2\eta + x_1 + \eta_2$）；再於第三層 $\dot{\eta}_2 = \dot{x}_{3d} - u$ 設計實體控制律 $u = \dot{x}_{3d} + k_3\eta_2 + \eta$，即可得 $\dot{V} = -k_1 x_1^2 - k_2\eta^2 - k_3\eta_2^2$（GES）。

3. **實作的代價（[▶ 38:20](https://youtu.be/VN1k6pZY4j0?t=2300)）**：$x_{3d}$ 需要對第一虛擬控制做一次微分 $\dot{x}_{2d} = \left(-2a x_1 - k\right)\left(a x_1^2 + x_2\right)$；到了第三層設計實體控制律 $u$ 時，還得再對 $x_{3d}$ 微分出 $\dot{x}_{3d}$（包含 $\ddot{x}_{2d}$）。**系統階數越高，反覆對虛擬控制器微分所產生的項就越龐大複雜**（文獻常稱「項數爆炸」explosion of complexity）。

---

## 5. 一頁速查表

### 機電系統反步法摘要

| 項目 | 式子 | 關鍵想法 |
|---|---|---|
| 系統模型 | $m\ddot{q} + mgl\sin\left(q\right) = k_\tau I$，$L\dot{I} + RI + k_v\dot{q} = v$ | 外迴路機械＋內迴路電機，輸入為電壓 $v$ |
| 為什麼用反步 | 直接合併會出現 $L\dot{I}$ | $\dot{I}$ 難量測；拆兩層可完全避開 $\dot{I}$ |
| 誤差定義 | $e = q_d - q$，$r = \dot{e} + \alpha e$，$\eta = I_d - I$ | 外層濾波追蹤誤差＋內層電流誤差 |
| 虛擬電流 $I_d$ | $I_d = \dfrac{1}{k_\tau}\left(m\ddot{q}_d + mgl\sin\left(q\right) + kr\right)$ | 抵消 $w$ 並加回授，CLES 1 留 $+k_\tau\eta$ |
| 實體電壓 $v$ | $v = L\dot{I}_d + RI + k_v\dot{q} + k\eta + r^T k_\tau$ | 前饋＋模型補償＋回授＋交叉項 |
| 穩定性 | $V = \frac{1}{2}r^T mr + \frac{1}{2}L\eta^2 + \frac{1}{2}e^T\alpha^2 me$ | $k > \alpha m \Rightarrow \dot{V}$ ND $\Rightarrow$ GES |
| 工程簡易解 | $v = k_p\left(I_d - I\right)$ | 高增益本質，僅 UUB，省去模型計算 |

### 反步法適用與限制

| 問題 | 結論 |
|---|---|
| 狀態間沒有串級耦合（如 $\dot{x}_1 = ax_1^2, \dot{x}_2 = x_2, \dot{x}_3 = u$） | 無法使用反步法（不可控） |
| 三階以上串級系統 | 每往後一層都要再對前一層虛擬控制微分，公式迅速膨脹 |

---

## 6. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 精確模型（EMK）下的反步法 | 第 21 集：系統出現**未知干擾**時，如何結合強健控制做反步設計 |
| 精確模型下的反步法 | 第 22 集：系統有**未知參數**時，如何設計**適應反步法** |

---

## 附：本集一句話總結

> **在機電系統裡，硬合併機械與電機方程式會被迫用到量不到的 $\dot{I}$；反步法把電流 $I_d$ 當虛擬控制、電壓 $v$ 當實體控制，不必量 $\dot{I}$ 就能拿到 GES——但階數越高，反覆對虛擬控制微分的計算也越龐大。**

---

*筆記依據程登湖教授「非線性控制系統」Lec20 第十一週錄影逐字稿（whisper large-v3-turbo，39:23）與影片投影片／黑板畫面整理。*
