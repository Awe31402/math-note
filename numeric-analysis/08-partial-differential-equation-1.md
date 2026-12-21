---
course: 數值分析（臺大開放式課程 110S101，機械工程學系 黃美嬌）
episode: 8
lecture: CH8 Partial Differential Equation (I)
date: 未標註（NTU OCW 110S101）
video: https://youtu.be/a4jSxVLmMmc
notes: 講義 `8_講義_CH8 Partial Differential Equation (I).pdf` pp. 1–12
---

# 第 8 集 · CH8 Partial Differential Equation (I)：PDE 分類、橢圓與拋物線型有限差分、數值擴散／色散與 Von Neumann 穩定性 [▶ 影片](https://youtu.be/a4jSxVLmMmc)

← 上一集：[07](07-ordinary-differential-equation-2.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[09](09-partial-differential-equation-2.md) →

> **課程**：數值分析（Numerical Analysis），臺大開放式課程 110S101（機械工程學系）— 第 8 集
> **講者**：黃美嬌教授
> **來源**：YouTube 錄影逐字稿（1:51:59，whisper large-v3-turbo）＋ 講義 `8_講義_CH8 Partial Differential Equation (I).pdf` pp. 1–12
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正
> - `⚠️ 待確認` 查不清楚或待後續集數核對，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「Lax Equivalence Theorem」聽成「Lux Equivalence Serum」，「Poisson equation」聽成「prassome／prison／Plaçon equation」，「Laplace」聽成「laplus」，「$\xi, \eta$」聽成「CSI ETA／Xeeta」，「$\tilde{T}$」聽成「Ttuda」，「振幅」聽成「正幅／正輔／政府」，「波／波長／波數」聽成「坡／頗長／with number」，「phase velocity」聽成「Face Velocity」，「physical diffusion」聽成「Fiscal Diffusion」，「Von Neumann method」聽成「monumen／MonumMessor」，「Fourier 級數」聽成「負列／負利液級數」，「$\rho$」聽成「Row／Low」，「Forward Euler」聽成「Full World Oil Maser／FORWARD OILER MESER」，「Crank-Nicolson」聽成「Kranco-Nikason／Cranco-Nixon-Messor」，「Leap-frog」聽成「LipFlogMacer／Lipoflug-Maser」，「Dufort-Frankel」聽成「Dufel-Francol-Maser／FrancoMaser」，「time marching」聽成「time margin」，「truncation error」聽成「tuncation L／transcation error」，「rounding error」聽成「Rounding Arrow／Rounding L」，「奇次／偶次」聽成「基次／G次／o次」。以下正文一律依講義還原為正確術語與符號，不再逐處標註。

> 這一集正式進入**偏微分方程式（PDE）數值解**：開場確立有限差分法的三大檢驗準則——**一致性（consistency）、穩定性（stability）、收斂性（convergence）**與 **Lax 等價定理**，並依判別式 $b^2 - 4ac$ 將二階線性 PDE 分為雙曲線型、拋物線型與橢圓型。隨後深入剖析**橢圓型 Poisson/Laplace 方程**（五點中心差分、Modified Equation 與負數值擴散）以及**偶階擴散 vs 奇階色散**的波動機制；再以**拋物線型熱擴散方程**完整演練時間推進（FTCS 的 hyper-viscosity）、**Von Neumann 單波穩定性分析與 CFL 條件**、結合第 07 集 ODE 穩定區的半離散判別法，最後以 **Dufort-Frankel 法**示範「無條件穩定卻有條件一致」的經典網格測試陷阱。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 一致性、穩定性、收斂性與 Lax 等價定理](#1-一致性穩定性收斂性與-lax-等價定理)
- [2. 二階線性雙變數 PDE 的三大分類與特徵曲線](#2-二階線性雙變數-pde-的三大分類與特徵曲線)
- [3. 橢圓型 PDE：Laplace / Poisson 方程式有限差分求解](#3-橢圓型-pdelaplace--poisson-方程式有限差分求解)
  - [3.1 區域座標映射（Mapping）與五點中心差分離散](#31-區域座標映射mapping與五點中心差分離散)
  - [3.2 一致性檢查、Modified Equation 與負數值擴散](#32-一致性檢查modified-equation-與負數值擴散)
- [4. 數值擴散（偶階導數）與數值色散（奇階導數）的物理分析](#4-數值擴散偶階導數與數值色散奇階導數的物理分析)
  - [4.1 偶階空間導數：正向與反向擴散條件](#41-偶階空間導數正向與反向擴散條件)
  - [4.2 奇階空間導數：相位偏移與色散（Dispersion）](#42-奇階空間導數相位偏移與色散dispersion)
- [5. 拋物線型 PDE：熱擴散方程式（Heat Diffusion Equation）](#5-拋物線型-pde熱擴散方程式heat-diffusion-equation)
  - [5.1 空間中心差分＋時間 Forward Euler（FTCS）](#51-空間中心差分時間-forward-eulerftcs)
  - [5.2 一致性、Modified Equation 與 Hyper-viscosity](#52-一致性modified-equation-與-hyper-viscosity)
- [6. Von Neumann 穩定性分析與 CFL 條件](#6-von-neumann-穩定性分析與-cfl-條件)
  - [6.1 Fourier 波分解與全離散單波放大因子](#61-fourier-波分解與全離散單波放大因子)
  - [6.2 半離散法連結 ODE 穩定區域（FE / Leap-frog / Crank-Nicolson）](#62-半離散法連結-ode-穩定區域fe--leap-frog--crank-nicolson)
- [7. 一致性陷阱實例：Dufort-Frankel 法與網格測試（Grid Testing）](#7-一致性陷阱實例dufort-frankel-法與網格測試grid-testing)
- [8. 一頁速查表](#8-一頁速查表)
- [9. 與後續集數的連結](#9-與後續集數的連結)
- [附：本集一句話總結](#附本集一句話總結)
- [⚠️ 待確認清單](#️-待確認清單)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 講義（`8_講義_CH8 Partial Differential Equation (I).pdf`） |
|---|---|---|
| 一致性、穩定性、收斂性與 Lax Equivalence Theorem | [▶ 00:00](https://youtu.be/a4jSxVLmMmc?t=0) | p. 1 |
| 二階線性雙變數 PDE 分類（雙曲／拋物／橢圓）與特徵曲線 | [▶ 07:48](https://youtu.be/a4jSxVLmMmc?t=468) | p. 2 |
| 橢圓型 Poisson 方程：Mapping、五點中心差分與人腦／電腦分工 | [▶ 12:59](https://youtu.be/a4jSxVLmMmc?t=779) | pp. 2–4 |
| Poisson 方程一致性、Modified Equation 與負數值擴散 | [▶ 31:04](https://youtu.be/a4jSxVLmMmc?t=1864) | p. 4 |
| 偶階導數擴散 vs 奇階導數色散（Dispersion）推導 | [▶ 39:48](https://youtu.be/a4jSxVLmMmc?t=2388) | p. 5 |
| 拋物線型熱擴散方程：中心差分＋Forward Euler 與 Hyper-viscosity | [▶ 48:37](https://youtu.be/a4jSxVLmMmc?t=2917) | pp. 6–8 |
| Von Neumann 穩定性分析與 CFL 條件（$\alpha\Delta t/\Delta x^2 \le 1/2$） | [▶ 1:09:03](https://youtu.be/a4jSxVLmMmc?t=4143) | pp. 8–9 |
| 半離散分析：套用 ODE 穩定區域判別 FE、Leap-frog、Crank-Nicolson | [▶ 1:26:06](https://youtu.be/a4jSxVLmMmc?t=5166) | pp. 10–11 |
| 一致性反例：Dufort-Frankel 法與 Grid Testing 陷阱 | [▶ 1:38:36](https://youtu.be/a4jSxVLmMmc?t=5916) | pp. 11–12 |

---

## 1. 一致性、穩定性、收斂性與 Lax 等價定理

[▶ 00:00](https://youtu.be/a4jSxVLmMmc?t=0)

對應講義 `8_講義_CH8 Partial Differential Equation (I).pdf` p. 1。設計 PDE 的有限差分數值方法時，必須檢驗三個核心性質：

1. **一致性（Consistency）**：當步長 $dt, dx \to 0$ 時，差分方程式是否能還原為原微分方程式（即 truncation error $\to 0$）？若不具一致性，網格再密算出的也不是原 PDE 的解。
2. **穩定性（Stability）**：電腦算出的差分方程式數值解，是否接近差分方程式本身的精確解（即 rounding error 是否受控而不發散）？
3. **收斂性（Convergence）**：當網格加密（$dt \to 0$）時，電腦算出的最終數值解是否真正趨近於原微分方程式的精確解？（同時牽涉 truncation error 縮小與步數增多導致 rounding error 累積的拉鋸。）

> **Lax 等價定理（Lax Equivalence Theorem）**（[▶ 06:14](https://youtu.be/a4jSxVLmMmc?t=374)，講義 p. 1）：
> 給定一個良置（properly posed）的**線性初值問題（linear initial value problem）**及其滿足**一致性**的有限差分近似，則**穩定性是收斂性的充分必要條件**（Consistency $+$ Stability $\iff$ Convergence）。

【口頭】雖然該定理適用範圍較窄（僅限線性初值問題，工程常見非線性與邊界值問題），但仍明確指出設計任何數值方法都應緊盯**一致性**與**穩定性**。

---

## 2. 二階線性雙變數 PDE 的三大分類與特徵曲線

[▶ 07:48](https://youtu.be/a4jSxVLmMmc?t=468)

對應講義 `8_講義_CH8 Partial Differential Equation (I).pdf` p. 2。考慮一般二階線性雙變數 PDE（係數 $a, b, c, d, e, f, g$ 僅為 $x, y$ 的函數、不含未知數 $u$；$g \neq 0$ 為 non-homogeneous，$g = 0$ 為 homogeneous）：

$$
a\left(x, y\right)\frac{\partial^2 u}{\partial x^2} + b\left(x, y\right)\frac{\partial^2 u}{\partial x \partial y} + c\left(x, y\right)\frac{\partial^2 u}{\partial y^2} + d\left(x, y\right)\frac{\partial u}{\partial x} + e\left(x, y\right)\frac{\partial u}{\partial y} + f\left(x, y\right) u = g\left(x, y\right)
$$

依最高階項係數判別式 $b^2 - 4ac$ 分為三大類：

| 判別式 | PDE 類型 | 特徵曲線（Characteristic Curves） | 代表方程式 |
|---|---|---|---|
| $b^2 - 4ac > 0$ | **雙曲線型（Hyperbolic PDE）** | **2 條**特徵曲線 | 波動方程式（Wave equation） |
| $b^2 - 4ac = 0$ | **拋物線型（Parabolic PDE）** | **1 條**特徵曲線 | 熱擴散方程式（Heat diffusion equation） |
| $b^2 - 4ac < 0$ | **橢圓型（Elliptic PDE）** | **無**特徵曲線 | Laplace / Poisson 方程式 |

- **特徵曲線直覺**：在 $x\text{-}y$ 平面上，某些 PDE 的解訊息會沿特定曲線由上游往下游傳遞；橢圓型無特徵曲線，因此必須給定**封閉邊界上所有邊界條件**才能唯一求解。

---

## 3. 橢圓型 PDE：Laplace / Poisson 方程式有限差分求解

[▶ 12:59](https://youtu.be/a4jSxVLmMmc?t=779)

對應講義 `8_講義_CH8 Partial Differential Equation (I).pdf` pp. 2–4。

考慮二維 **Poisson 方程式**（$g = 0$ 時即 **Laplace 方程式**；此處 $a = 1, b = 0, c = 1 \implies b^2 - 4ac = -4 < 0$，屬橢圓型）：

$$
\frac{\partial^2 T}{\partial x^2} + \frac{\partial^2 T}{\partial y^2} = g\left(x, y\right) \quad\text{in }\Omega, \qquad\text{B.C. } T\left(x, y\right) = f\left(x, y\right) \quad\text{on }\partial\Omega
$$

### 3.1 區域座標映射（Mapping）與五點中心差分離散

- **不規則區域的處理**（[▶ 15:02](https://youtu.be/a4jSxVLmMmc?t=902)，講義 p. 2）：有限差分需要方正網格；若原區域 $\Omega$ 不規則，實務上須先找座標映射 $\left(x, y\right) = \left(x\left(\xi, \eta\right), y\left(\xi, \eta\right)\right)$ 將其映至計算平面 $\left(\xi, \eta\right)$ 的矩形區域，再把原 PDE 轉成較複雜的 $\tilde{T}\left(\xi, \eta\right)$ 方程式。本課先直接假設矩形區域 $a \le x \le b,\; c \le y \le d$。
- **Step 1 切網格**（[▶ 17:40](https://youtu.be/a4jSxVLmMmc?t=1060)，講義 p. 3）：$x$ 方向切為 $0, 1, \ldots, N_x$（間距 $\Delta x$）、$y$ 方向切為 $0, 1, \ldots, N_y$（間距 $\Delta y$）。邊界點（$i=0, N_x$ 或 $j=0, N_y$）由 $f\left(x,y\right)$ 已知；未知數為所有內部點 $T_{i,j}$（$i = 1, \ldots, N_x - 1$；$j = 1, \ldots, N_y - 1$），共 $\left(N_x - 1\right)\left(N_y - 1\right)$ 個。
- **Step 2 偏導數中心差分近似**（固定 $y$ 索引 $j$ 對 $x$ 差分、固定 $x$ 索引 $i$ 對 $y$ 差分）：
  $$
  \left(\frac{\partial^2 T}{\partial x^2}\right)_{i,j} = \frac{T_{i+1,j} - 2 T_{i,j} + T_{i-1,j}}{\Delta x^2} + O\left(\Delta x^2\right), \qquad
  \left(\frac{\partial^2 T}{\partial y^2}\right)_{i,j} = \frac{T_{i,j+1} - 2 T_{i,j} + T_{i,j-1}}{\Delta y^2} + O\left(\Delta y^2\right)
  $$
  代入 PDE 得**五點差分方程式**（每點牽涉上、下、左、右與自身 5 個點）：
  $$
  \frac{T_{i+1,j} - 2 T_{i,j} + T_{i-1,j}}{\Delta x^2} + \frac{T_{i,j+1} - 2 T_{i,j} + T_{i,j-1}}{\Delta y^2} = g_{i,j}
  $$
  - 截斷誤差為 $O\left(\Delta x^2, \Delta y^2\right)$；鄰近邊界之點直接代入已知邊界值並移至等號右端。
  - 全部內部點聯立組成 $\left(N_x - 1\right)\left(N_y - 1\right)$ 階線性矩陣方程式（例如圖中 $N_x=8, N_y=6$ 對應 $7\times 5 = 35$ 階矩陣），以第 04 集直接法或迭代法求解即可。

【口頭】[▶ 27:30](https://youtu.be/a4jSxVLmMmc?t=1650) **人腦 vs 電腦分工盤點**：從切網格、選差分法、推導矩陣、寫程式邏輯到事後判讀收斂與誤差，**99% 都是人腦在做**；電腦唯一幫忙的只是憑藉大記憶體與高算力執行中間大量的加減乘除。

### 3.2 一致性檢查、Modified Equation 與負數值擴散

[▶ 31:04](https://youtu.be/a4jSxVLmMmc?t=1864) 對應講義 p. 4 下頁。將差分方程中各點對 $\left(x_i, y_j\right)$ 做 Taylor 展開整理：

$$
g_{i,j} = \left(\frac{\partial^2 T}{\partial x^2}\right)_{i,j} + \left(\frac{\partial^2 T}{\partial y^2}\right)_{i,j} + \frac{\Delta x^2}{12}\left(\frac{\partial^4 T}{\partial x^4}\right)_{i,j} + \frac{\Delta y^2}{12}\left(\frac{\partial^4 T}{\partial y^4}\right)_{i,j} + O\left(\Delta x^4, \Delta y^4\right)
$$

- **一致性**：當 $\Delta x, \Delta y \to 0$ 時高階項歸零，精確還原回原 PDE，具一致性。
- **修正方程式（Modified Equation）**：實務中 $\Delta x, \Delta y$ 有限不為零，保留截斷誤差主項即可看出差分方程實際更精確逼近以下 PDE：
  $$
  g = \underbrace{\frac{\partial^2 T}{\partial x^2} + \frac{\partial^2 T}{\partial y^2}}_{\text{physical diffusion}} + \underbrace{\frac{\Delta x^2}{12}\frac{\partial^4 T}{\partial x^4} + \frac{\Delta y^2}{12}\frac{\partial^4 T}{\partial y^4}}_{\text{negative numerical diffusion}}
  $$
  - 二階導數（係數正）代表正向的**物理擴散（physical diffusion）**（由高溫／高濃度往低處擴散）；
  - 多出來的四階導數（係數為正）則是數值方法引入的**負數值擴散（negative numerical diffusion）**（反向由低濃度往高濃度集中，若系統缺乏足夠正向物理擴散便會使梯度越拉越大而爆掉）。
- **穩定性**：因無時間推進（no time marching），僅解一次矩陣方程，故沒有迭代累積發散的穩定性問題。

---

## 4. 數值擴散（偶階導數）與數值色散（奇階導數）的物理分析

[▶ 39:48](https://youtu.be/a4jSxVLmMmc?t=2388)

對應講義 `8_講義_CH8 Partial Differential Equation (I).pdf` p. 5。為何能從導數階數與係數正負判斷截斷誤差會造成擴散（甚至負擴散）或波形失真？

### 4.1 偶階空間導數：正向與反向擴散條件

考慮偶階空間導數模型方程式 $\dfrac{\partial u}{\partial t} = D_{2n}\dfrac{\partial^{2n} u}{\partial x^{2n}}$，代入波數（wave number）為 $k$（波長 $2\pi/k$）的單色波 $u\left(x, t\right) = A\left(t\right)\exp\left(ikx\right)$：

$$
e^{ikx}\frac{dA}{dt} = D_{2n}\left(ik\right)^{2n} A e^{ikx} = \left(-1\right)^n D_{2n} k^{2n} A e^{ikx}
$$

約去 $e^{ikx}$ 並解一階 ODE 得：

$$
A\left(t\right) = A\left(0\right)\exp\!\left\{D_{2n}\left(-1\right)^n k^{2n} t\right\} \implies u\left(x, t\right) = A\left(0\right)\exp\!\left\{D_{2n}\left(-1\right)^n k^{2n} t\right\}\exp\left(ikx\right)
$$

振幅隨時間**衰減（正向擴散）**的條件是 $\left(-1\right)^n D_{2n} < 0$：
- **$n$ 為奇數**（2、6、10 階導數）：須 $D_2, D_6, D_{10}, \ldots > 0$（係數正為正向擴散、負為反向擴散）；
- **$n$ 為偶數**（4、8、12 階導數）：須 $D_4, D_8, D_{12}, \ldots < 0$（係數**負**才為正向擴散、**正**則為反向／負擴散！這正是第 3.2 節中 $+\frac{\Delta x^2}{12}\frac{\partial^4 T}{\partial x^4}$ 屬負數值擴散的原因）。

### 4.2 奇階空間導數：相位偏移與色散（Dispersion）

[▶ 44:28](https://youtu.be/a4jSxVLmMmc?t=2668) 考慮奇階空間導數模型方程式 $\dfrac{\partial u}{\partial t} = D\dfrac{\partial^{2n+1} u}{\partial x^{2n+1}}$，代入 $u\left(x, t\right) = A\left(t\right)\exp\left(ikx\right)$（利用 $i^{2n+1} = \left(-1\right)^n i$）：

$$
\frac{dA}{dt} = D\left(ik\right)^{2n+1} A = \left(-1\right)^n i\, D k^{2n+1} A \implies A\left(t\right) = A\left(0\right)\exp\!\left\{\left(-1\right)^n i\, D k^{2n+1} t\right\}
$$

合併指數項：

$$
u\left(x, t\right) = A\left(0\right)\exp\!\left\{i\left(kx + \left(-1\right)^n D k^{2n+1} t\right)\right\}
$$

三大物理效應：
1. **振幅完全不變**（純虛數指數僅改變相位）；
2. **相位隨時間改變**；
3. 相速度（phase velocity）量級為 $\left(-1\right)^n D k^{2n}$，當 $n \ge 1$（3 階以上奇階導數）且 $D \neq 0$ 時相速度依賴波數 $k$（即依賴波長），導致不同波長的波以不同速度傳播而使複合波形漸漸散開——稱為**色散（dispersion）**。

---

## 5. 拋物線型 PDE：熱擴散方程式（Heat Diffusion Equation）

[▶ 48:37](https://youtu.be/a4jSxVLmMmc?t=2917)

對應講義 `8_講義_CH8 Partial Differential Equation (I).pdf` pp. 6–8。

$$
\frac{\partial u}{\partial t} = \alpha\frac{\partial^2 u}{\partial x^2}, \qquad\text{IC: } u\left(x, 0\right) = g\left(x\right), \qquad\text{BC: } u\left(a, t\right) = p\left(t\right),\; u\left(b, t\right) = q\left(t\right)
$$

可視為**時間推進問題（time marching problem）**：$x\text{-}t$ 平面上的垂直線（固定 $x_i$）即為其唯一一族特徵曲線，初值訊息沿時間軸往 $t > 0$ 傳遞。

### 5.1 空間中心差分＋時間 Forward Euler（FTCS）

1. **空間離散**（$i = 0, 1, \ldots, N$，已知 $u_0\left(t\right) = p\left(t\right),\; u_N\left(t\right) = q\left(t\right)$）：以二階中心差分近似 $\partial^2 u/\partial x^2$，得到內部 $N - 1$ 道聯立 ODE：
   $$
   \left(\frac{\partial u}{\partial t}\right)_i \approx \alpha\frac{u_{i+1} - 2 u_i + u_{i-1}}{\Delta x^2}, \qquad i = 1, 2, \ldots, N - 1
   $$
2. **時間推進**：記 $u_i^n \equiv u\left(x_i, t_n\right)$，採用 Forward Euler 法推進：
   $$
   u_i^{n+1} = u_i^n + \frac{\alpha\Delta t}{\Delta x^2}\left(u_{i+1}^n - 2 u_i^n + u_{i-1}^n\right)
   $$
   - 等價寫成 $\dfrac{u_i^{n+1} - u_i^n}{\Delta t} = \alpha\dfrac{u_{i+1}^n - 2 u_i^n + u_{i-1}^n}{\Delta x^2} + O\left(\Delta t, \Delta x^2\right)$（時間一階、空間二階）。
   - 為**顯性格式**：由第 $n$ 步的 $i-1, i, i+1$ 三點直接算出第 $n+1$ 步的 $u_i^{n+1}$，由 $n = 0$（初值 $g\left(x\right)$）逐層往上算。

### 5.2 一致性、Modified Equation 與 Hyper-viscosity

[▶ 1:01:19](https://youtu.be/a4jSxVLmMmc?t=3679) 對應講義 pp. 7–8。將差分式對 $\left(x_i, t_n\right)$ 做 Taylor 展開：

$$
\left(\frac{\partial u}{\partial t}\right)_i^n + \frac{\Delta t}{2}\left(\frac{\partial^2 u}{\partial t^2}\right)_i^n + O\left(\Delta t^2\right) = \alpha\left\{\left(\frac{\partial^2 u}{\partial x^2}\right)_i^n + \frac{\Delta x^2}{12}\left(\frac{\partial^4 u}{\partial x^4}\right)_i^n + O\left(\Delta x^4\right)\right\}
$$

當 $\Delta t, \Delta x \to 0$ 精確還原回原方程（具一致性）。為判讀 $\frac{\Delta t}{2}\frac{\partial^2 u}{\partial t^2}$ 的物理效應，利用原 PDE $\frac{\partial u}{\partial t} = \alpha\frac{\partial^2 u}{\partial x^2}$ 再次對 $t$ 偏微並交換偏微次序：

$$
\frac{\partial^2 u}{\partial t^2} = \alpha\frac{\partial}{\partial t}\frac{\partial^2 u}{\partial x^2} = \alpha\frac{\partial^2}{\partial x^2}\left(\frac{\partial u}{\partial t}\right) = \alpha\frac{\partial^2}{\partial x^2}\left(\alpha\frac{\partial^2 u}{\partial x^2}\right) = \alpha^2\frac{\partial^4 u}{\partial x^4}
$$

代回並移項得 **Modified Equation**：

$$
\frac{\partial u}{\partial t} = \alpha\frac{\partial^2 u}{\partial x^2} - \underbrace{\left\{\frac{\alpha^2\Delta t}{2} - \frac{\alpha\Delta x^2}{12}\right\}}_{\text{hyper-viscosity}}\frac{\partial^4 u}{\partial x^4}
$$

- **數值黏滯度（hyper-viscosity）分析**：依第 4.1 節，四階空間導數係數為**負**代表正向擴散、為**正**代表反向擴散。
  - 若大括號 $> 0$（四階項係數為負）：額外增加**正向數值擴散**，數值解擴散略快於真解；
  - 若大括號 $< 0$（負負得正，四階項係數為正）：產生**反向數值擴散**，數值解擴散略慢於真解（甚至可能危及穩定）。
  - 物理黏滯度 $\alpha > 0$ 恆正，但數值黏滯度正負取決於網格 $\Delta t, \Delta x$ 的切割比例！

---

## 6. Von Neumann 穩定性分析與 CFL 條件

[▶ 1:09:03](https://youtu.be/a4jSxVLmMmc?t=4143)

對應講義 `8_講義_CH8 Partial Differential Equation (I).pdf` pp. 8–11。有時間推進就有 rounding error 累積發散的風險。

### 6.1 Fourier 波分解與全離散單波放大因子

**Von Neumann method 思路**：將空間函數（或隨機紊亂的 rounding error 分布）透過 Fourier 積分分解為各種波數 $k \in \left(-\infty, \infty\right)$ 的單色波疊加：

$$
u\left(x, t\right) = \int_{-\infty}^{\infty} A\left(k, t\right)\exp\left(ikx\right) dk
$$

由於隨機誤差可能包含**任意實數波數 $k$**，只要有任何一個波數 $k$ 的振幅 $A\left(k, t\right)$ 隨時間指數成長，總誤差便會發散；故格式穩定的條件為**對所有波數 $k$ 逐一檢驗，振幅皆保持有界**。

#### FTCS 格式的單波分析（講義 p. 9）

[▶ 1:14:44](https://youtu.be/a4jSxVLmMmc?t=4484) 令單一波數解為 $u_i^n = C \rho^n \exp\left(ik x_i\right)$（線性一階時間差分方程試探解），代入 $u_i^{n+1} = u_i^n + \frac{\alpha\Delta t}{\Delta x^2}\left(u_{i+1}^n - 2 u_i^n + u_{i-1}^n\right)$：

$$
C \rho^{n+1} e^{ik x_i} = C \rho^n e^{ik x_i} + \frac{\alpha\Delta t}{\Delta x^2} C \rho^n \left(e^{ik x_{i+1}} - 2 e^{ik x_i} + e^{ik x_{i-1}}\right)
$$

兩邊同除以 $C \rho^n e^{ik x_i}$，利用等距 $x_{i\pm 1} - x_i = \pm\Delta x$ 與 Euler 公式 $e^{i\theta} + e^{-i\theta} = 2\cos\theta$：

$$
\rho = 1 + \frac{\alpha\Delta t}{\Delta x^2}\left(e^{ik\Delta x} - 2 + e^{-ik\Delta x}\right) = 1 + \frac{\alpha\Delta t}{\Delta x^2}\left(2\cos\left(k\Delta x\right) - 2\right) = 1 + \frac{2\alpha\Delta t}{\Delta x^2}\left(\cos\left(k\Delta x\right) - 1\right)
$$

因 $\cos\left(k\Delta x\right) \in \left[-1, 1\right]$，對所有實數 $k$ 放大因子 $\rho$ 的取值範圍為：

$$
1 - \frac{4\alpha\Delta t}{\Delta x^2} \le \rho \le 1
$$

不發散要求 $\left|\rho\right| \le 1 \iff -1 \le 1 - \dfrac{4\alpha\Delta t}{\Delta x^2}$，整理即得著名的 **CFL 條件（Courant-Friedrichs-Lewy condition）**：

$$
\alpha\frac{\Delta t}{\Delta x^2} \le \frac{1}{2}
$$

【口頭】切網格時相對於空間間距 $\Delta x$，時間步長 $\Delta t$ 必須切得足夠細（$\Delta t \le \frac{\Delta x^2}{2\alpha}$）才能穩定不發散（例如把 $\Delta x$ 減半，$\Delta t$ 必須縮為四分之一）。

### 6.2 半離散法連結 ODE 穩定區域（FE / Leap-frog / Crank-Nicolson）

[▶ 1:26:06](https://youtu.be/a4jSxVLmMmc?t=5166) 對應講義 pp. 10–11。若空間維持中心差分、但想更換時間推進格式，不必每個格式重推一遍全離散式，只需直接對**半離散方程式**代入 $u_i\left(t\right) = A\left(k, t\right)\exp\left(ik x_i\right)$：

$$
\frac{dA}{dt} = \frac{\alpha}{\Delta x^2} A\left(e^{ik\Delta x} - 2 + e^{-ik\Delta x}\right) = \underbrace{\frac{2\alpha}{\Delta x^2}\left(\cos\left(k\Delta x\right) - 1\right)}_{\equiv\,\lambda} A = \lambda A
$$

乘上 $\Delta t$ 得複數平面上所有波數 $k$ 對應的 $\lambda\Delta t$ 分布——恆落在**負實軸線段**上：

$$
-\frac{4\alpha\Delta t}{\Delta x^2} \le \lambda\Delta t \le 0 \qquad\text{（對任意實數 } k \text{ 皆為實數）}
$$

只要整個線段都落在第 07 集 ODE 測試題 $y' = \lambda y$ 的穩定區域內，該時間格式即為穩定：

| 時間推進格式 | ODE 穩定區域（第 07 集） | 與負實軸區間 $\left[-\frac{4\alpha\Delta t}{\Delta x^2}, 0\right]$ 的關係 | 熱擴散方程穩定性結論 |
|---|---|---|---|
| **Forward Euler** | 圓心 $\left(-1,0\right)$、半徑 $1$ 之圓（負實軸 $\left[-2, 0\right]$） | 須滿足 $-2 \le -\dfrac{4\alpha\Delta t}{\Delta x^2}$（講義 p. 10 寫嚴格小於 $<$） | **有條件穩定**：$\dfrac{\alpha\Delta t}{\Delta x^2} \le \dfrac{1}{2}$（與全離散一致） |
| **Leap-frog** | 僅虛軸線段 $\left[-i, i\right]$ | 負實軸完全落在區域外 | **無條件發散（unconditionally unstable）**，無法使用 |
| **Crank-Nicolson** | 整個左半平面（$\lambda_r\Delta t \le 0$） | 負實軸恆全數落於內部 | **無條件穩定（unconditionally stable）**，隱性優勢 |

---

## 7. 一致性陷阱實例：Dufort-Frankel 法與網格測試（Grid Testing）

[▶ 1:38:36](https://youtu.be/a4jSxVLmMmc?t=5916)

對應講義 `8_講義_CH8 Partial Differential Equation (I).pdf` pp. 11–12。為了展示「看似高階又無條件穩定，卻可能違反一致性」的風險，講義介紹 **Dufort-Frankel 法**：

將原本無條件發散的 Leap-frog 格式 $\dfrac{u_i^{n+1} - u_i^{n-1}}{2\Delta t} = \alpha\dfrac{u_{i+1}^n - 2 u_i^n + u_{i-1}^n}{\Delta x^2}$ 右邊的 $2 u_i^n$ 改寫為前後兩步之和 $u_i^{n+1} + u_i^{n-1}$：

$$
\frac{u_i^{n+1} - u_i^{n-1}}{2\Delta t} = \alpha\frac{u_{i+1}^n - \left(u_i^{n+1} + u_i^{n-1}\right) + u_{i-1}^n}{\Delta x^2}
$$

- **優點**：講義與課堂稱其為隱性（因右端出現 $u_i^{n+1}$）、兩步法，由無條件發散一舉變為**無條件穩定**，且維持二階截斷誤差 $O\left(\Delta t^2, \Delta x^2\right)$。
  - > 以下**不是逐字稿內容**，是依代數結構推論的：線性熱擴散方程中右端僅出現單一節點的 $u_i^{n+1}$，可直接移項顯式解出，故許多教科書也視其為可顯式計算的格式。
- **一致性檢查（Modified Equation）**：將所有項對 $\left(x_i, t_n\right)$ 做 Taylor 展開，講義 pp. 11–12 給出：
  $$
  \frac{\partial u}{\partial t} = \alpha\frac{\partial^2 u}{\partial x^2} - \frac{\Delta t^2}{6}\frac{\partial^3 u}{\partial t^3} + \frac{\alpha\Delta x^2}{12}\frac{\partial^4 u}{\partial x^4} + \alpha\frac{\Delta t^2}{\Delta x^2}\frac{\partial^2 u}{\partial t^2} + O\left(\Delta t^4, \Delta x^4, \frac{\Delta t^4}{\Delta x^2}\right)
  $$
  > ⚠️ 待確認（以下**不是逐字稿內容**，是依 Taylor 展開驗算推論的）：由於右端含 $-\dfrac{u_i^{n+1} + u_i^{n-1}}{\Delta x^2} = -\dfrac{2 u_i^n + \Delta t^2 u_{tt} + O\left(\Delta t^4\right)}{\Delta x^2}$，該項展開後在等號右側應為負號 $-\alpha\dfrac{\Delta t^2}{\Delta x^2}\dfrac{\partial^2 u}{\partial t^2}$（亦即等比例縮小 $\Delta t/\Delta x = 1$ 時會收斂至 $\frac{\partial u}{\partial t} + \alpha\frac{\partial^2 u}{\partial t^2} = \alpha\frac{\partial^2 u}{\partial x^2}$）。講義 pp. 11–12 印作正號，不影響須滿足 $\lim\frac{\Delta t}{\Delta x} = 0$ 的一致性結論，保留講義原式並列入待確認清單。

  注意第四項 $\pm\alpha\dfrac{\Delta t^2}{\Delta x^2}\dfrac{\partial^2 u}{\partial t^2}$：當 $\Delta t, \Delta x \to 0$ 時，該項**未必趨近於 $0$**！唯有滿足以下額外條件才具一致性：
  $$
  \lim_{\Delta t, \Delta x \to 0} \frac{\Delta t}{\Delta x} = 0
  $$

### 網格測試（Grid Testing）正反實例（講義 p. 12）

[▶ 1:45:53](https://youtu.be/a4jSxVLmMmc?t=6353) 實務上常透過由粗到細加密網格做 **grid testing**，觀察解是否不再變動以確認網格已足夠細。對 Dufort-Frankel 法而言：

- **錯誤網格測試（等比例縮小 $\Delta t = \Delta x$）**：如 $\left(\Delta t, \Delta x\right) = \left(0.1, 0.1\right) \to \left(0.05, 0.05\right) \to \left(0.01, 0.01\right) \to \left(0.005, 0.005\right)$，比值 $\Delta t/\Delta x \equiv 1$。數值解確實會「收斂」，但依講義 p. 12 收斂到**錯誤的 PDE**：
  $$
  \frac{\partial u}{\partial t} = \alpha\frac{\partial^2 u}{\partial x^2} + \alpha\frac{\partial^2 u}{\partial t^2} \quad\text{（converges to the wrong PDE!）}
  $$
- **正確網格測試（使 $\Delta t/\Delta x \to 0$）**：例如每輪讓 $\Delta x$ 減半、$\Delta t$ 縮為四分之一（維持 $\Delta t/\Delta x = 1/2^m \to 0$）：$\left(0.1, 0.1\right) \to \left(0.025, 0.05\right) \to \left(0.00625, 0.025\right) \to \cdots$，所有截斷誤差項才同步歸零，收斂到正確的 $\dfrac{\partial u}{\partial t} = \alpha\dfrac{\partial^2 u}{\partial x^2}$！

---

## 8. 一頁速查表

### PDE 理論與分類

| 項目 | 核心公式／內容 | 關鍵一步 |
|---|---|---|
| **Lax 等價定理** | Properly posed 線性 IVP $+$ 一致性：穩定性 $\iff$ 收斂性 | 設計任何有限差分法須同時檢查一致性與穩定性 |
| **二階線性 PDE 分類** | $b^2 - 4ac > 0$ 雙曲（2 條特徵線）；$=0$ 拋物（1 條）；$<0$ 橢圓（0 條） | Wave / Heat Diffusion / Laplace (Poisson) |
| **Modified Equation** | 保留差分式 Taylor 展開之截斷誤差主項 | 診斷截斷誤差對解造成何種物理污染（擴散或色散） |
| **偶階導數（擴散）** | $u_t = D_{2n} u^{\left(2n\right)} \implies A\left(t\right) = A\left(0\right)\exp\!\left\{D_{2n}\left(-1\right)^n k^{2n} t\right\}$ | 正向擴散：$D_2, D_6, \ldots > 0$；$D_4, D_8, \ldots < 0$ |
| **奇階導數（色散）** | $u_t = D u^{\left(2n+1\right)} \implies A\left(t\right) = A\left(0\right)\exp\!\left\{\left(-1\right)^n i D k^{2n+1} t\right\}$ | 振幅不變、相速度依賴波數 $k$ $\implies$ dispersion |

### 橢圓型與拋物線型格式速查

| 方程式與格式 | 差分公式 | 截斷誤差與一致性 | 穩定性結論 |
|---|---|---|---|
| **Poisson 五點中心差分** | $\dfrac{T_{i+1,j}-2T_{i,j}+T_{i-1,j}}{\Delta x^2} + \dfrac{T_{i,j+1}-2T_{i,j}+T_{i,j-1}}{\Delta y^2} = g_{i,j}$ | $O\left(\Delta x^2, \Delta y^2\right)$；帶負四階數值擴散 | 無時間推進，無發散問題 |
| **熱擴散 FTCS（FE＋中差）** | $u_i^{n+1} = u_i^n + \dfrac{\alpha\Delta t}{\Delta x^2}\left(u_{i+1}^n - 2 u_i^n + u_{i-1}^n\right)$ | $O\left(\Delta t, \Delta x^2\right)$；hyper-viscosity $= \frac{\alpha^2\Delta t}{2} - \frac{\alpha\Delta x^2}{12}$ | **CFL 條件**：$\alpha\dfrac{\Delta t}{\Delta x^2} \le \dfrac{1}{2}$ |
| **熱擴散 Leap-frog＋中差** | $u_i^{n+1} = u_i^{n-1} + \dfrac{2\alpha\Delta t}{\Delta x^2}\left(u_{i+1}^n - 2 u_i^n + u_{i-1}^n\right)$ | $O\left(\Delta t^2, \Delta x^2\right)$ | 負實軸不在 $\left[-i,i\right]$ $\implies$ **無條件發散** |
| **熱擴散 Crank-Nicolson** | 空間中心差分＋時間梯形法（隱性） | $O\left(\Delta t^2, \Delta x^2\right)$ | 負實軸全在左半平面 $\implies$ **無條件穩定** |
| **Dufort-Frankel** | $\dfrac{u_i^{n+1}-u_i^{n-1}}{2\Delta t} = \alpha\dfrac{u_{i+1}^n - \left(u_i^{n+1}+u_i^{n-1}\right) + u_{i-1}^n}{\Delta x^2}$ | **條件一致**：須 $\lim \dfrac{\Delta t}{\Delta x} = 0$（否則收斂到錯 PDE） | 隱性兩步，**無條件穩定** |

---

## 9. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 雙曲線型 PDE（Wave Equation）、兩條特徵曲線與色散（Dispersion） | 第 09 集（CH8 PDE II）波動方程式半離散穩定性、數值色散相速度分析、Upwind 與特徵曲線法 |
| 橢圓型 PDE 離散為大型稀疏線性矩陣 | 承接第 04 集直接法／迭代法與第 07 集 BVP 有限差分 |
| 半離散法直接對照 $\lambda\Delta t$ 平面穩定區域 | 承接第 07 集 ODE 測試題 $y' = \lambda y$ 之穩定區域圖 |

---

## 附：本集一句話總結

> **PDE 有限差分法必須同時通過一致性（Modified Equation 診斷數值擴散／色散，並防範如 Dufort-Frankel 的條件一致陷阱）與穩定性（Von Neumann 單波分析或半離散對照 ODE 穩定區得出 CFL 條件）兩道關卡，才能確保網格加密時真正收斂到原 PDE 的精確解。**

---

## ⚠️ 待確認清單

1. 第 7 節 Dufort-Frankel 法的 Modified Equation 中 $\alpha\dfrac{\Delta t^2}{\Delta x^2}\dfrac{\partial^2 u}{\partial t^2}$ 一項的符號：講義 pp. 11–12 與課堂口述為正號（$+$），但直接對 $-\left(u_i^{n+1}+u_i^{n-1}\right)/\Delta x^2$ 做 Taylor 展開在等號右側應為負號（$-$），不影響一致性條件 $\lim\Delta t/\Delta x = 0$，保留兩說並待確認。

---

*筆記依據黃美嬌教授「數值分析」（臺大 OCW 110S101）CH8 Partial Differential Equation (I) 錄影逐字稿（whisper large-v3-turbo，1:51:59）與講義 `8_講義_CH8 Partial Differential Equation (I).pdf` 整理。*
