---
course: 數值分析（臺大開放式課程 110S101，機械工程學系 黃美嬌）
episode: 9
lecture: CH8 Partial Differential Equation (II)
date: 未標註（NTU OCW 110S101）
video: https://youtu.be/LfrszwPMkc8
notes: 講義 `9_講義_CH8 Partial Differential Equation (II).pdf` pp. 1–11
---

# 第 9 集 · CH8 Partial Differential Equation (II)：雙曲線型波動方程、數值色散與特徵曲線法 [▶ 影片](https://youtu.be/LfrszwPMkc8)

← 上一集：[08](08-partial-differential-equation-1.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[10](10-approximation-theory-1.md) →

> **課程**：數值分析（Numerical Analysis），臺大開放式課程 110S101（機械工程學系）— 第 9 集
> **講者**：黃美嬌教授
> **來源**：YouTube 錄影逐字稿（1:17:25，whisper large-v3-turbo）＋ 講義 `9_講義_CH8 Partial Differential Equation (II).pdf` pp. 1–11
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【講義補充】` 講義有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正
> - `⚠️ 待確認` 查不清楚或需驗算核對，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「$\xi, \eta$」聽成「cc／cassi／cos／casi／cx 與 eta／et／ETH／ε」，「波／波形／波長」聽成「坡／坡型／坡藏／頗長」，「震波（shock wave）」聽成「正坡」，「振幅」聽成「正幅／正輔／政府」，「chain rule」聽成「train rule」，「Forward Euler」聽成「Forward Oiler／Fulled Oil Masser」，「Leap-frog」聽成「Lipflag／LipflugMaser」，「Crank-Nicolson」聽成「Cranco-Nixon-Maser」，「Runge-Kutta」聽成「Rongjin／Round Gen Kuta」，「truncation error」聽成「tuncation alone／trunkation L／闯CationL」，「rounding error」聽成「Runding L」，「$\tan^{-1}$」聽成「hypertension 函数」，「暫態（transient）」聽成「站态」，「統御方程式（governing equation）」聽成「统一方程式／同律方程式」，「奇次／偶次」聽成「基次／几次／偶次」，「Poisson」聽成「Prasol」，「explicit / implicit numerical dissipation」聽成「Explicit / Impricited numerical diffusion」。以下正文一律依講義還原為正確術語與符號，不再逐處標註。

> 這一集完成 PDE 三大家族的最後一塊拼圖——**雙曲線型（Hyperbolic）波動方程式**：先透過變數變換 $\xi = x - ct,\; \eta = x + ct$ 求出二階波動方程的精確解 $u = F\left(x - ct\right) + G\left(x + ct\right)$ 與兩條特徵曲線，再簡化為單向右行的一階波動方程 $u_t + c u_x = 0$。對空間中心差分做半離散穩定性分析（$\lambda\Delta t$ 落在**純虛軸**，使 Forward Euler 與 RK2 無條件發散，而 Leap-frog、RK3/RK4 條件穩定、Crank-Nicolson 無條件穩定），並定量剖析**數值色散**（相速度 $c' = c\frac{\sin\left(k\Delta x\right)}{k\Delta x}$，短波跑得慢導致波後產生抖動）與震波模擬中數值擴散／色散與人工顯性耗散的對比；最後推導 **Upwind 格式**在 $\Delta x = c\Delta t$ 時奇蹟般零截斷誤差的原因，進而引出**特徵曲線法（characteristic-curve method）**求解變波速 $c\left(x\right)$ 波動問題。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 雙曲線型 PDE：二階波動方程式與特徵曲線精確解](#1-雙曲線型-pde二階波動方程式與特徵曲線精確解)
  - [1.1 座標變換 $\left(\xi, \eta\right)$ 與通解推導](#11-座標變換-leftxi-etaright-與通解推導)
  - [1.2 特徵曲線、相容條件與逆向追蹤求任意點解](#12-特徵曲線相容條件與逆向追蹤求任意點解)
- [2. 一階波動方程式與空間中心差分之穩定性分析](#2-一階波動方程式與空間中心差分之穩定性分析)
  - [2.1 半離散單波分析：純虛數 $\lambda\Delta t$](#21-半離散單波分析純虛數-lambdadelta-t)
  - [2.2 各時間推進格式的穩定性比較（FE / Leap-frog / CN / RK2–RK4）](#22-各時間推進格式的穩定性比較fe--leap-frog--cn--rk2rk4)
- [3. 一階波動方程的數值色散（Numerical Dispersion）深度分析](#3-一階波動方程的數值色散numerical-dispersion深度分析)
  - [3.1 一致性、Modified Equation 與色散現象實例](#31-一致性modified-equation-與色散現象實例)
  - [3.2 半離散精確解與相速度衰減因子 $\dfrac{\sin\left(k\Delta x\right)}{k\Delta x}$](#32-半離散精確解與相速度衰減因子-dfracsinleftkdelta-xrightkdelta-x)
- [4. 總結：數值擴散 vs 數值色散與人工顯性耗散](#4-總結數值擴散-vs-數值色散與人工顯性耗散)
- [5. Upwind 格式與特徵曲線法（Characteristic-Curve Method）](#5-upwind-格式與特徵曲線法characteristic-curve-method)
  - [5.1 Upwind（前差＋後差）在 $\Delta x = c\Delta t$ 的零截斷誤差奧秘](#51-upwind前差後差在-delta-x--cdelta-t-的零截斷誤差奧秘)
  - [5.2 變波速問題的特徵曲線法完整求解流程](#52-變波速問題的特徵曲線法完整求解流程)
- [6. 一頁速查表](#6-一頁速查表)
- [7. 與後續集數的連結](#7-與後續集數的連結)
- [附：本集一句話總結](#附本集一句話總結)
- [⚠️ 待確認清單](#️-待確認清單)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 講義（`9_講義_CH8 Partial Differential Equation (II).pdf`） |
|---|---|---|
| 二階波動方程式變數變換、精確解與兩條特徵曲線 | [▶ 00:00](https://youtu.be/LfrszwPMkc8?t=0) | pp. 1–2 |
| 一階波動方程式與空間中心差分半離散穩定性分析（FE / LF / CN / RK） | [▶ 17:06](https://youtu.be/LfrszwPMkc8?t=1026) | pp. 2–4 |
| 一致性、Modified Equation、色散實例與相速度因子 $\frac{\sin\left(k\Delta x\right)}{k\Delta x}$ | [▶ 31:04](https://youtu.be/LfrszwPMkc8?t=1864) | pp. 4–6 |
| 總結：偶階擴散 vs 奇階色散、震波模擬與人工顯性耗散 | [▶ 48:45](https://youtu.be/LfrszwPMkc8?t=2925) | pp. 6–7（p. 8 講義補充未講） |
| Upwind 格式與 $\Delta x = c\Delta t$ 零截斷誤差解釋 | [▶ 55:01](https://youtu.be/LfrszwPMkc8?t=3301) | p. 9 |
| 變波速 PDE 之特徵曲線法求解與物理波形演變 | [▶ 1:04:51](https://youtu.be/LfrszwPMkc8?t=3891) | pp. 10–11 |

---

## 1. 雙曲線型 PDE：二階波動方程式與特徵曲線精確解

[▶ 00:00](https://youtu.be/LfrszwPMkc8?t=0)

對應講義 `9_講義_CH8 Partial Differential Equation (II).pdf` pp. 1–2。

考慮一維二階**波動方程式（wave equation）**（因有精確解可作為基準，最便於觀察數值誤差效應）：

$$
\frac{\partial^2 u}{\partial t^2} - c^2 \frac{\partial^2 u}{\partial x^2} = \left(\frac{\partial}{\partial t} - c\frac{\partial}{\partial x}\right)\left(\frac{\partial}{\partial t} + c\frac{\partial}{\partial x}\right) u = 0
$$

### 1.1 座標變換 $\left(\xi, \eta\right)$ 與通解推導

定義兩個新座標變數 $\xi = x - ct$ 與 $\eta = x + ct$，記 $u\left(x, t\right) = U\left(\xi, \eta\right)$。由連鎖律（chain rule）：

$$
\frac{\partial}{\partial t} = \frac{\partial\xi}{\partial t}\frac{\partial}{\partial\xi} + \frac{\partial\eta}{\partial t}\frac{\partial}{\partial\eta} = c\left(-\frac{\partial}{\partial\xi} + \frac{\partial}{\partial\eta}\right), \qquad
\frac{\partial}{\partial x} = \frac{\partial\xi}{\partial x}\frac{\partial}{\partial\xi} + \frac{\partial\eta}{\partial x}\frac{\partial}{\partial\eta} = \frac{\partial}{\partial\xi} + \frac{\partial}{\partial\eta}
$$

分別組合成原方程的兩個微分算子：

$$
\frac{\partial}{\partial t} + c\frac{\partial}{\partial x} = 2c\frac{\partial}{\partial\eta}, \qquad
\frac{\partial}{\partial t} - c\frac{\partial}{\partial x} = -2c\frac{\partial}{\partial\xi}
$$

代入波動方程（約去常數 $-4c^2$），原 PDE 化簡為極簡單的混合偏導數方程：

$$
\left(\frac{\partial}{\partial\xi}\frac{\partial}{\partial\eta}\right) U = 0 \implies \frac{\partial}{\partial\xi}\left(\frac{\partial U}{\partial\eta}\right) = 0 \implies \frac{\partial U}{\partial\eta} = \text{fn. of }\eta\text{ only}
$$

對 $\eta$ 積分（積分常數可為任意僅含 $\xi$ 的函數 $F\left(\xi\right)$），得通解：

$$
U\left(\xi, \eta\right) = F\left(\xi\right) + G\left(\eta\right) \implies u\left(x, t\right) = F\left(x - ct\right) + G\left(x + ct\right)
$$

（先對 $\xi$ 再對 $\eta$ 積分結果完全相同。）

### 1.2 特徵曲線、相容條件與逆向追蹤求任意點解

[▶ 10:22](https://youtu.be/LfrszwPMkc8?t=622) 對應講義 pp. 1–2。在 $x\text{-}t$ 平面上存在兩條**特徵曲線（characteristic curves）**與對應的**相容條件（compatibility conditions）**：

| 特徵曲線 | 物理意義 | 相容條件（沿線守恆之訊息） |
|---|---|---|
| $x - ct = \text{constant}$ | 以速度 $c$ 向右傳播的波 | $F\left(x - ct\right) = \text{constant}$ |
| $x + ct = \text{constant}$ | 以速度 $c$ 向左傳播的波 | $G\left(x + ct\right) = \text{constant}$ |

**由初始條件逆向求任意點 $\left(x, t\right)$ 的精確解**（講義 p. 2 上頁）：從 $\left(x, t\right)$ 沿兩條特徵曲線往回（$t \to 0$）追蹤至 $x$ 軸的交點 $\xi_0 = x - ct$ 與 $\eta_0 = x + ct$，即可直接由初始值讀出：

$$
u\left(x, t\right) = F\left(x - ct\right) + G\left(x + ct\right) = F\left(\xi_0\right) + G\left(\eta_0\right)
$$

---

## 2. 一階波動方程式與空間中心差分之穩定性分析

[▶ 17:06](https://youtu.be/LfrszwPMkc8?t=1026)

對應講義 `9_講義_CH8 Partial Differential Equation (II).pdf` pp. 2–4。既然二階波動方程只是左右兩個行進波的線性疊加，以下僅擷取向右行進的單波——**一階波動方程式（first-order wave equation）**作為數值方法示範：

$$
\frac{\partial u}{\partial t} + c\frac{\partial u}{\partial x} = 0, \qquad u\left(x, 0\right) = f\left(x\right) \quad\left(-\infty < x < \infty\right)
$$

- **精確解**：$u\left(x, t\right) = f\left(x - ct\right)$（初始波形原封不動、振幅不變地以速度 $c$ 往右平移）。
- **特徵曲線與相容條件**：$\dfrac{dx}{dt} = c$，沿線 $u\left(x, t\right) = \text{constant}$。

### 2.1 半離散單波分析：純虛數 $\lambda\Delta t$

以二階**中心差分**離散空間導數，保留時間微分構成半離散方程式：

$$
\frac{\partial u_i}{\partial t} = -c\frac{u_{i+1} - u_{i-1}}{2\Delta x}
$$

代入單波 $u_i\left(t\right) = A\left(t\right) e^{ik x_i}$，兩邊除以 $e^{ik x_i}$ 並利用 $e^{ik\Delta x} - e^{-ik\Delta x} = 2i\sin\left(k\Delta x\right)$：

$$
\frac{dA}{dt} = -\frac{c}{2\Delta x}\left(e^{ik\Delta x} - e^{-ik\Delta x}\right) A = \underbrace{-i\frac{c}{\Delta x}\sin\left(k\Delta x\right)}_{\equiv\,\lambda} A = \lambda A
$$

乘上 $\Delta t$ 得複數平面上所有實數波數 $k$ 的 $\lambda\Delta t$ 分布——恆為**純虛數（pure imaginary）**，落在**虛軸（$y$ 軸）**對稱線段上：

$$
\lambda_r \Delta t = 0, \qquad -\frac{c\Delta t}{\Delta x} \le \lambda_i \Delta t \le \frac{c\Delta t}{\Delta x}
$$

### 2.2 各時間推進格式的穩定性比較（FE / Leap-frog / CN / RK2–RK4）

[▶ 24:22](https://youtu.be/LfrszwPMkc8?t=1462) 對應講義 pp. 3–4。將上述虛軸線段直接對照第 07 集 ODE 測試題 $y' = \lambda y$ 的穩定區域：

| 時間推進格式 | 虛軸上的穩定區間 | 搭配空間中心差分解一階波動方程之穩定性 |
|---|---|---|
| **Forward Euler** | 單位圓與虛軸僅切於原點 $0$ | **無條件發散（unconditionally unstable）**（註：【口頭】FE 精度差，除非只求穩態解且不在乎暫態過程否則少用） |
| **Leap-frog** | 虛軸線段 $\left[-i, i\right]$ | **有條件穩定**：$\dfrac{c\Delta t}{\Delta x} \le 1$（熱擴散無條件發散，換成波動方程反而適用！） |
| **Crank-Nicolson** | 整個左半平面含整條虛軸 | **無條件穩定（unconditionally stable）**（但仍須控制 $\Delta t, \Delta x$ 降低截斷誤差） |
| **RK2** | 與虛軸相切於原點 $0$ | **無條件發散（unconditionally unstable）** |
| **RK3** | 含虛軸線段 $\left[-1.73205 i,\; 1.73205 i\right]$ | **有條件穩定**：$\dfrac{c\Delta t}{\Delta x} \le 1.73205$ |
| **RK4** | 含虛軸線段 $\left[-2.82843 i,\; 2.82843 i\right]$ | **有條件穩定**：$\dfrac{c\Delta t}{\Delta x} \le 2.82843$（階數越高容許 $\frac{c\Delta t}{\Delta x}$ 越大） |

---

## 3. 一階波動方程的數值色散（Numerical Dispersion）深度分析

[▶ 31:04](https://youtu.be/LfrszwPMkc8?t=1864)

對應講義 `9_講義_CH8 Partial Differential Equation (II).pdf` pp. 4–6。

### 3.1 一致性、Modified Equation 與色散現象實例

對半離散方程式 $\dfrac{\partial u_i}{\partial t} = -c\dfrac{u_{i+1} - u_{i-1}}{2\Delta x}$ 做空間 Taylor 展開（先不計時間離散誤差）：

$$
\frac{\partial u_i}{\partial t} = -c\left\{\left(\frac{\partial u}{\partial x}\right)_i + \frac{\Delta x^2}{6}\left(\frac{\partial^3 u}{\partial x^3}\right)_i + O\left(\Delta x^4\right)\right\}
$$

- **一致性**：$\Delta x \to 0$ 時精確還原回原方程。
- **Modified Equation**：
  $$
  \frac{\partial u}{\partial t} = -c\left(\frac{\partial u}{\partial x}\right) \underbrace{- c\frac{\Delta x^2}{6}\left(\frac{\partial^3 u}{\partial x^3}\right)}_{\text{numerical dispersion}}
  $$
  多出的主截斷誤差項為**奇階（三階）空間導數**！依第 08 集分析，奇階空間導數不會改變振幅，但會引發**數值色散（numerical dispersion）**。

**色散現象視覺示範**（[▶ 35:47](https://youtu.be/LfrszwPMkc8?t=2147)，講義 p. 5）：考慮三個不同波長（$1,\; 0.5,\; 0.25$）正弦波的疊加：

$$
y\left(x, t\right) = \sin\!\left(2\pi\left(x - 3t\right)\right) + 0.5\sin\!\left(4\pi\left(x - t\right)\right) + 0.2\sin\left(8\pi x\right)
$$

三成分各以速度 $3, 1, 0$ 移動，因速度不同產生相位偏移，使疊加波形在 $t = 0, 0.1, 0.2$ 時完全變形；反觀原波動方程的精確解 $u\left(x,t\right) = A\left(0\right)\exp\!\left\{ik\left(x - ct\right)\right\}$，對所有波數 $k$ 相速度皆為常數 $c$，完全沒有色散。

### 3.2 半離散精確解與相速度衰減因子 $\dfrac{\sin\left(k\Delta x\right)}{k\Delta x}$

[▶ 40:59](https://youtu.be/LfrszwPMkc8?t=2459) 對應講義 pp. 5–6。直接求半離散 ODE $\dfrac{dA}{dt} = -i\dfrac{c}{\Delta x}\sin\left(k\Delta x\right) A$ 的精確解並代回 $u\left(x, t\right) = A\left(t\right) e^{ikx}$：

$$
A\left(t\right) = A\left(0\right)\exp\!\left\{-i\frac{\sin\left(k\Delta x\right)}{\Delta x}\cdot ct\right\} \implies u\left(x, t\right) = A\left(0\right)\exp\!\left\{ik\left[x - \frac{\sin\left(k\Delta x\right)}{k\Delta x}\cdot ct\right]\right\}
$$

- **振幅**：與真解相同，完全不隨時間衰減；
- **數值相速度（numerical phase speed）**：
  $$
  c' = c \cdot \frac{\sin\left(k\Delta x\right)}{k\Delta x}
  $$
  明顯依賴波數 $k$！繪製 $\dfrac{\sin\left(k\Delta x\right)}{k\Delta x}$ 在 $k\Delta x \in \left[0, \pi\right]$ 之曲線（講義 p. 6）：
  - 當 $k\Delta x \to 0$（長波或網格極密）時 $c' \to c$；
  - 隨 $k\Delta x$ 增大（**波長越短**），$c'$ 單調下降至 $0$，意即**短波跑得慢、長波跑得快（Shorter waves move slower）**。
- **典型數值波形特徵**：初始平滑波包隨時間前進時，短波成分逐漸落後在主波後方，導致波尾出現一連串「抖抖抖」的高頻振盪假影——這純屬數值色散，而非物理現象。

---

## 4. 總結：數值擴散 vs 數值色散與人工顯性耗散

[▶ 48:45](https://youtu.be/LfrszwPMkc8?t=2925)

對應講義 `9_講義_CH8 Partial Differential Equation (II).pdf` pp. 6–7（註：講義 pp. 6–7 再次重列第 08 集的偶階擴散與奇階色散推導頁以供複習）。

以模擬理想無黏滯、無擴散的**不連續震波（shock wave）**為例（講義 p. 7 下頁）：

- **精確解（exact）**：陡峭階梯狀不連續面維持銳利並等速前進。
- **帶正數值擴散（positive numerical diffusion）**：額外引入耗散（energy sink），使原本銳利的階梯跳變被抹平、變得過度平滑（smooth）。
- **帶負數值擴散（negative numerical diffusion）**：等效於注入能量源（energy source），若未被物理耗散抵銷，最終將導致程式發散爆掉。
- **帶數值色散（numerical dispersion）**：雖仍大致保留跳變位置，但在不連續面附近會出現劇烈高頻振盪（「抖抖抖」）。
- **顯性人工數值耗散（explicit artificial numerical dissipation）**（[▶ 53:22](https://youtu.be/LfrszwPMkc8?t=3202)）：前面由離散格式自然產生的稱為**隱性數值擴散（implicit numerical diffusion）**；當格式因強烈負數值擴散而不斷發散時，實務上常刻意在方程式中手動額外加入一項可控的**正向人工數值耗散項**去抵銷負擴散，以**犧牲部分精度換取數值穩定性**。

> 【講義補充】`9_講義_CH8 Partial Differential Equation (II).pdf` p. 8（投影片 38–39）另以複數頻率精確解 $u = C e^{\omega_i t} e^{i\left(kx - \omega_r t\right)}$ 對比數值解 $u_i^n = C\left|\rho\right|^n e^{i\left(kx - n\theta\right)}$，定量定義 diffusion/dissipation error $\equiv \left|\rho\right| / e^{\omega_i\Delta t}$（$=1$ 無耗散誤差）與 dispersion error $\equiv \theta - \omega_r\Delta t$（$=0$ 無色散誤差），本集課堂未講。

---

## 5. Upwind 格式與特徵曲線法（Characteristic-Curve Method）

[▶ 55:01](https://youtu.be/LfrszwPMkc8?t=3301)

對應講義 `9_講義_CH8 Partial Differential Equation (II).pdf` pp. 9–11。

### 5.1 Upwind（前差＋後差）在 $\Delta x = c\Delta t$ 的零截斷誤差奧秘

對一階波動方程 $\dfrac{\partial u}{\partial t} + c\dfrac{\partial u}{\partial x} = 0$，改採最簡單的**時間前差（Forward Euler）＋空間後差（Backward Difference）**——稱為 **Upwind 格式（upwind scheme）**：

$$
\frac{u_i^{n+1} - u_i^n}{\Delta t} + c\frac{u_i^n - u_{i-1}^n}{\Delta x} = 0 \implies u_i^{n+1} = \left(1 - \frac{c\Delta t}{\Delta x}\right) u_i^n + \frac{c\Delta t}{\Delta x} u_{i-1}^n
$$

一般而言截斷誤差僅為一階 $O\left(\Delta t, \Delta x\right)$。但做 Taylor 展開並利用波動方程性質 $\dfrac{\partial^2 u}{\partial t^2} = c^2\dfrac{\partial^2 u}{\partial x^2}$ 合併二階誤差項，整理出 Modified Equation（講義 p. 9 下頁）：

$$
\frac{\partial u}{\partial t} + c\frac{\partial u}{\partial x} = -\frac{\Delta t}{2}\frac{\partial^2 u}{\partial t^2} + \frac{c\Delta x}{2}\frac{\partial^2 u}{\partial x^2} + O\left(\Delta t^2, \Delta x^2\right) = \frac{c\Delta t}{2}\left(\frac{\Delta x}{\Delta t} - c\right)\frac{\partial^2 u}{\partial x^2} + O\left(\Delta t^2, \Delta x^2\right)
$$

> ⚠️ 待確認（以下**不是逐字稿內容**，是依 Taylor 展開驗算推論的）：講義 p. 9 下頁（投影片 41）將 $c\frac{\partial u}{\partial x}$ 移到等號右邊時漏印負號（印作 $\frac{\partial u}{\partial t} = c\frac{\partial u}{\partial x} + \frac{c\Delta t}{2}\left(\frac{\Delta x}{\Delta t} - c\right)\frac{\partial^2 u}{\partial x^2} + O\left(\Delta t^2, \Delta x^2\right)$），正確應為 $\frac{\partial u}{\partial t} = -c\frac{\partial u}{\partial x} + \frac{c\Delta t}{2}\left(\frac{\Delta x}{\Delta t} - c\right)\frac{\partial^2 u}{\partial x^2} + O\left(\Delta t^2, \Delta x^2\right)$；其截斷誤差項與下方特例結論完全正確。

**驚人現象**：當刻意切網格使 **$\Delta x = c\Delta t$** 時：
- 不只一階誤差係數 $\left(\frac{\Delta x}{\Delta t} - c\right) = 0$，實際上**所有高階截斷誤差全部為 $0$（truncation error $= 0$ exactly）**！
- **物理與幾何原因**：代入 $\Delta x = c\Delta t$ 後，Upwind 迭代式直接簡化為：
  $$
  u_i^{n+1} = u_{i-1}^n
  $$
  因為 $\left(x_{i-1}, t_n\right)$ 與 $\left(x_i, t_{n+1}\right)$ 兩點連線的斜率剛好為 $\frac{\Delta x}{\Delta t} = c$，兩點恰好落在**同一條特徵曲線**上！依相容條件沿線 $u$ 恆為常數，故 $u_i^{n+1} = u_{i-1}^n$ 本身就是精確解！

### 5.2 變波速問題的特徵曲線法完整求解流程

[▶ 1:04:51](https://youtu.be/LfrszwPMkc8?t=3891) 對應講義 pp. 10–11。將上述思想推廣至波速隨空間變化的雙曲線型 PDE：

$$
\frac{\partial u\left(x, t\right)}{\partial t} = \frac{\partial}{\partial x}\left\{c\left(x\right) u\left(x, t\right)\right\}, \qquad c\left(x\right) = 1 - \frac{1 - c_{\min}}{1 + a^2 x^2}, \qquad u\left(x, 0\right) = \exp\!\left(-\frac{\left(x - x_0\right)^2}{b^2}\right)
$$

1. **化為守恆量 $Q \equiv c u$ 的標準形式**：因 $c = c\left(x\right)$ 與時間 $t$ 無關，兩邊同乘 $c\left(x\right)$ 並移入時間微分內：
   $$
   \frac{\partial\left(cu\right)}{\partial t} = c\frac{\partial}{\partial x}\left(cu\right) \iff \frac{\partial Q}{\partial t} = c\frac{\partial Q}{\partial x}, \qquad Q \equiv c u
   $$
   講義由此給出特徵曲線與相容條件：
   $$
   \begin{cases}
   \text{characteristic curve: } \dfrac{dx}{dt} = c\left(x\right), \\
   \text{compatibility condition: } Q\left(x, t\right) = c\left(x\right) u\left(x, t\right) = \text{constant}.
   \end{cases}
   $$
   > ⚠️ 待確認（以下**不是逐字稿內容**，是依全微分 $dQ/dt = Q_t + \left(dx/dt\right)Q_x = 0$ 驗算推論的）：對右行特徵曲線 $\frac{dx}{dt} = +c\left(x\right)$（見講義 p. 11 波包由 $x_0 = -50$ 往右移至 $+50$），對應的守恆方程應為 $\frac{\partial Q}{\partial t} + c\frac{\partial Q}{\partial x} = 0$（即原 PDE 右端帶負號 $-\frac{\partial}{\partial x}\left\{c u\right\}$）；講義 p. 10 寫成正號但特徵曲線與模擬皆採右行 $\frac{dx}{dt} = +c\left(x\right)$，以下依講義流程整理。

2. **積分特徵曲線方程**：分離變數 $\dfrac{dx'}{c\left(x'\right)} = dt$，由初始交點 $\left(\xi, 0\right)$ 積分至目標點 $\left(x, t\right)$：
   $$
   t - 0 = \int_{\xi}^{x} \frac{dx'}{c\left(x'\right)} = \left(x - \xi\right) + \frac{1 - c_{\min}}{c_{\min}}\cdot\frac{\sqrt{c_{\min}}}{a}\left\{\tan^{-1}\frac{ax}{\sqrt{c_{\min}}} - \tan^{-1}\frac{a\xi}{\sqrt{c_{\min}}}\right\}
   $$

3. **特徵曲線法兩步驟演算法**（給定任意目標點 $\left(x, t\right)$）：
   - **Step 1**：由上式以第 02 集**求根法**解出特徵曲線在 $t = 0$ 時的起點 $\xi$（【口頭】若對其他 $c\left(x\right)$ 無法手算積分，可將第 05 集**數值積分**與第 02 集**求根法**串接直接求 $\xi$！）；
   - **Step 2**：套用相容條件 $c\left(x\right) u\left(x, t\right) = c\left(\xi\right) u\left(\xi, 0\right)$，直接算出目標值：
     $$
     u\left(x, t\right) = \frac{c\left(\xi\right) u\left(\xi, 0\right)}{c\left(x\right)}
     $$

4. **波包演變的物理直覺**（[▶ 1:14:12](https://youtu.be/LfrszwPMkc8?t=4452)，講義 p. 11）：波速 $c\left(x\right)$ 在遠離原點處趨近 $1$、在原點 $x = 0$ 處最慢（$c_{\min}$）。當高斯波包從 $x_0 = -50$ 往右行進：
   - **接近原點時**：波包右側較靠近原點跑得慢、左側較遠跑得快而追上，導致波包寬度**變窄**；同時由 $c u = \text{const}$ 知 $c$ 變小處 $u$ 必須變大，故波包**變瘦、變高**；
   - **越過原點後**：右側跑得比左側快而拉開距離，且 $c$ 回復接近 $1$，波包重新**變矮、變胖**。

---

## 6. 一頁速查表

### 雙曲線型波動方程與穩定性總覽

| 項目 | 公式／條件 | 關鍵一步 |
|---|---|---|
| **二階波動方程精確解** | $u_{tt} - c^2 u_{xx} = 0 \implies u\left(x,t\right) = F\left(x-ct\right) + G\left(x+ct\right)$ | 令 $\xi=x-ct,\; \eta=x+ct \implies U_{\xi\eta} = 0$ |
| **一階波動方程＋空間中差** | $u_t + c u_x = 0 \implies \dfrac{dA}{dt} = -i\dfrac{c}{\Delta x}\sin\left(k\Delta x\right) A$ | $\lambda\Delta t$ 為純虛數，落於 $\left[-i\frac{c\Delta t}{\Delta x}, i\frac{c\Delta t}{\Delta x}\right]$ |
| **時間格式穩定性（搭配中差）** | **FE / RK2**：無條件發散；**CN**：無條件穩定；**Leap-frog / RK3 / RK4**：$\dfrac{c\Delta t}{\Delta x} \le 1\;/\;1.732\;/\;2.828$ | 直接比對 ODE 穩定區在虛軸上的截距 |
| **數值色散相速度** | $c' = c \cdot \dfrac{\sin\left(k\Delta x\right)}{k\Delta x}$ | Modified eq. 含 $-\frac{c\Delta x^2}{6} u_{xxx}$；短波（大 $k$）跑得慢，波後起振盪 |
| **震波與人工耗散** | 正擴散抹平階梯；色散造成階梯旁抖動；負擴散易爆掉 | 可手動加顯性人工正向耗散項換取穩定（犧牲精度） |
| **Upwind 格式** | $u_i^{n+1} = \left(1 - \frac{c\Delta t}{\Delta x}\right) u_i^n + \frac{c\Delta t}{\Delta x} u_{i-1}^n$ | $\Delta x = c\Delta t$ 時恰好沿特徵曲線 $u_i^{n+1} = u_{i-1}^n$，零截斷誤差 |
| **特徵曲線法（變波速）** | 積 $\int_\xi^x \dfrac{dx'}{c\left(x'\right)} = t$ 求 $\xi$，再由 $c\left(x\right)u\left(x,t\right) = c\left(\xi\right)u\left(\xi,0\right)$ 得 $u$ | 結合數值積分與求根法；$c$ 慢處波包變瘦變高 |

---

## 7. 與後續集數的連結

| 本集觀念 | 前後連結 |
|---|---|
| 有限差分法解橢圓／拋物／雙曲 PDE 全套收尾 | 承接第 08 集；第 10–11 集（CH9 Approximation Theory）轉向另一大類 PDE 數值法（展開函數、有限元素法、頻譜法） |
| 特徵曲線法結合數值積分與求根法求解 $\xi$ | 承接第 02 集求根法與第 05 集數值積分 |
| 半離散虛軸分布直接對照 ODE 穩定區域 | 承接第 07 集 ODE 測試題 $y' = \lambda y$ 之穩定區域圖 |

---

## 附：本集一句話總結

> **雙曲線型波動方程沿特徵曲線無變形傳遞訊息；以空間中心差分離散會使特徵值落於純虛軸（因而 FE 與 RK2 無條件發散、Leap-frog 與高階 RK 條件穩定）並因三階截斷誤差引入「短波跑得慢」的數值色散，而沿著特徵曲線追蹤的 Upwind（$\Delta x = c\Delta t$）與特徵曲線法更能從本質上消除離散誤差。**

---

## ⚠️ 待確認清單

1. 第 5.1 節 Upwind 格式之 Modified Equation：講義 p. 9（投影片 41）將 $c\frac{\partial u}{\partial x}$ 移至等號右邊時印為正號（缺少負號），但截斷誤差項 $\frac{c\Delta t}{2}\left(\frac{\Delta x}{\Delta t} - c\right)\frac{\partial^2 u}{\partial x^2}$ 與零誤差結論無誤，已加推論說明並待確認。
2. 第 5.2 節變波速波動方程：講義 p. 10 原 PDE 寫為 $\frac{\partial u}{\partial t} = +\frac{\partial}{\partial x}\left\{cu\right\}$ 同時配右行特徵曲線 $\frac{dx}{dt} = +c\left(x\right)$ 與向右移動波形，依全微分檢驗右行波方程右側應帶負號 $-\frac{\partial}{\partial x}\left\{cu\right\}$，已加推論說明並待確認。

---

*筆記依據黃美嬌教授「數值分析」（臺大 OCW 110S101）CH8 Partial Differential Equation (II) 錄影逐字稿（whisper large-v3-turbo，1:17:25）與講義 `9_講義_CH8 Partial Differential Equation (II).pdf` 整理。*
