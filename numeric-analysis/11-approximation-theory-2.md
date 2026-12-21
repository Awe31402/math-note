---
course: 數值分析（臺大機械系，黃美嬌；臺大開放式課程 110S101）
episode: 11
lecture: CH9 Approximation Theory (II)
date: 未標示（OCW 110S101 錄影）
video: https://youtu.be/DASrP2T7yE0
notes: 講義 `11_講義_CH9 Approximation Theory (II).pdf` pp. 1–20
---

# 第 11 集 · CH9：近似理論（II）——PDE 的 global／local approximation、Galerkin、collocation 與有限元素法 [▶ 影片](https://youtu.be/DASrP2T7yE0)

← 上一集：[10](10-approximation-theory-1.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：無（本課最後一集）

> **課程**：數值分析（Numerical Analysis），臺大機械工程學系，臺大開放式課程 110S101 — 第 11 集
> **講者**：黃美嬌教授
> **來源**：YouTube 錄影逐字稿（2:03:40，whisper large-v3-turbo）＋ 講義 `11_講義_CH9 Approximation Theory (II).pdf` pp. 1–20
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【講義補充】` 講義有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：whisper 把「偏微分」聽成「編尾分／片尾分／偏為分」，「常微分」聽成「長尾分／長維分／常為分」，「例題」聽成「力挺／立體」，「Galerkin」聽成「Gellicine／Galekin／Galaxy Maser／Gellekin／Galakin」，「collocation method」聽成「Plocation measures／Clocation Measure」，「best approximation」聽成「Based Approximation」，「Tau method」聽成「Tow／Tom／Tao／Town Mason」，「method」聽成「measure／Maser／Mesor」，「weighting」聽成「waiting」，「spatial operator」聽成「Special Operator」，「source」聽成「sustain」，「norm」聽成「None」，「time marching」聽成「time margin／TimeMatch」，「decoupled」聽成「decaple」，「耦合」聽成「偶合／O 和」，「聯立」聽成「連利／連力／連例」，「未知函數／未知係數」聽成「位置函數／位置係數」，「係數」聽成「細數」，「題目」聽成「屏幕」，「Chebyshev」聽成「trop-trop／chop-chop／Tropchev／Trobitrobit」，「Legendre」聽成「gender」，「無因次化」聽成「五英次化」，「governing equation」聽成「Government Equation」，「熱邊界層」聽成「熱疊界層」，「梯度」聽成「t 度」，「疏」聽成「酥」，「級數」聽成「急速／急速展開」，「收斂」聽成「收鏈」，「半對數」聽成「反對數」，「spectral accuracy」聽成「spatial accuracy」，「truncation／rounding error」聽成「tuncation L／rounding L」，「Lagrange」聽成「Log Range／LAC Rangium／Lug range」，「聯集」聽成「連擊／連級」，「stiffness summation」聽成「Steveness Summation」，「spectral element method」聽成「spatial animate method」，「finite element method」聽成「finite animate method」，「Poisson equation」聽成「prosome equation」，「121」聽成「1 把 21」，「擬合」聽成「擬橫／擬核」，「投影片」聽成「頭影片」，「近似」聽成「近視」，「PDE」聽成「PTE／PVE」，「$\varphi$ 函數」聽成「費函數」，「e 這個自由度」聽成「1 這個自由度」。以下正文一律依講義還原，不再逐處標註。

> 上一集把近似理論用在 ODE 邊界值問題。本集把它用到 **PDE**，分兩條路線：**global approximation**（一組展開函數管整個區間，像全域內插）和 **local approximation**（把區間切成小塊、各塊各自擬合，像分段內插）。Global 部分：展開係數變成時間的函數 $c_j\left(t\right)$，把 PDE 變成一組 ODE；三種讓「近似等號」成立的方法（best approximation、collocation、Galerkin）；初始條件與邊界條件的處理（展開函數自帶 BC 或 Tau method）；熱邊界層例題各用 collocation＋Tau 和 Galerkin＋自帶 BC 解一次。Local 部分：**有限元素法**，從變分法、元素矩陣、$C^0$ 連續要求，到三角形元素的 **stiffness summation**。最後是全課總結：穩定性、準確性、效率。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. Global 與 piecewise 兩條路線](#1-global-與-piecewise-兩條路線)
- [2. Global approximation 解 PDE](#2-global-approximation-解-pde)
  - [2.1 問題設定](#21-問題設定)
  - [2.2 STEP 1：係數變成時間的函數](#22-step-1係數變成時間的函數)
  - [2.3 STEP 2：代入 PDE，等號一般不成立](#23-step-2代入-pde等號一般不成立)
  - [2.4 STEP 3：三種近似法](#24-step-3三種近似法)
  - [2.5 Galerkin 的矩陣形式與正交化簡](#25-galerkin-的矩陣形式與正交化簡)
- [3. 初始條件與邊界條件](#3-初始條件與邊界條件)
  - [3.1 初始條件](#31-初始條件)
  - [3.2 邊界條件：自帶 BC 或 Tau method](#32-邊界條件自帶-bc-或-tau-method)
- [4. 例題：熱邊界層](#4-例題熱邊界層)
  - [4.1 物理問題與無因次化](#41-物理問題與無因次化)
  - [4.2 選展開函數：偶數階 Chebyshev](#42-選展開函數偶數階-chebyshev)
  - [4.3 解法一：collocation＋Tau method](#43-解法一collocationtau-method)
  - [4.4 近似理論和有限差分法的不同](#44-近似理論和有限差分法的不同)
  - [4.5 解法二：Galerkin＋展開函數自帶 BC](#45-解法二galerkin展開函數自帶-bc)
- [5. Local approximation 與有限元素法](#5-local-approximation-與有限元素法)
  - [5.1 Local approximation 的想法](#51-local-approximation-的想法)
  - [5.2 測試問題與變分法](#52-測試問題與變分法)
  - [5.3 三步驟與元素矩陣方程式](#53-三步驟與元素矩陣方程式)
  - [5.4 問題：元素矩陣 singular，需要連續性](#54-問題元素矩陣-singular需要連續性)
  - [5.5 例：Lagrange 內插展開函數，係數＝節點值](#55-例lagrange-內插展開函數係數節點值)
  - [5.6 例：三個三角形元素與 stiffness summation](#56-例三個三角形元素與-stiffness-summation)
  - [5.7 老師的程式：spectral element method](#57-老師的程式spectral-element-method)
- [6. 全課總結](#6-全課總結)
- [7. 一頁速查表](#7-一頁速查表)
- [8. 與前面集數的連結](#8-與前面集數的連結)
- [附：本集一句話總結](#附本集一句話總結)
- [⚠️ 待確認清單](#️-待確認清單)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 講義 |
|---|---|---|
| Global vs piecewise | [▶ 00:00](https://youtu.be/DASrP2T7yE0?t=0) | — |
| 9.4 PDE 問題設定、STEP 1 | [▶ 02:06](https://youtu.be/DASrP2T7yE0?t=126) | p. 1 |
| STEP 2、STEP 3（best、collocation） | [▶ 08:21](https://youtu.be/DASrP2T7yE0?t=501) | p. 2 |
| Galerkin | [▶ 17:42](https://youtu.be/DASrP2T7yE0?t=1062) | pp. 3–4 |
| 9.5 初始條件 | [▶ 26:31](https://youtu.be/DASrP2T7yE0?t=1591) | p. 4 |
| 邊界條件（自帶 BC、Tau） | [▶ 31:14](https://youtu.be/DASrP2T7yE0?t=1874) | p. 5 |
| 熱邊界層例題設定 | [▶ 37:24](https://youtu.be/DASrP2T7yE0?t=2244) | pp. 5–6 |
| collocation＋Tau | [▶ 44:10](https://youtu.be/DASrP2T7yE0?t=2650) | pp. 6–7 |
| 和有限差分法的不同、spectral accuracy | [▶ 50:49](https://youtu.be/DASrP2T7yE0?t=3049) | — |
| Galerkin＋自帶 BC | [▶ 54:53](https://youtu.be/DASrP2T7yE0?t=3293) | pp. 8–9 |
| 9.6 Local approximation | [▶ 1:08:14](https://youtu.be/DASrP2T7yE0?t=4094) | p. 10 |
| 有限元素法：變分法、元素矩陣 | [▶ 1:11:55](https://youtu.be/DASrP2T7yE0?t=4315) | pp. 10–13 |
| 連續性、Lagrange 展開函數 | [▶ 1:30:18](https://youtu.be/DASrP2T7yE0?t=5418) | pp. 13–14 |
| 三角形元素、stiffness summation | [▶ 1:39:37](https://youtu.be/DASrP2T7yE0?t=5977) | pp. 15–19 |
| Spectral element 程式例 | [▶ 1:56:43](https://youtu.be/DASrP2T7yE0?t=7003) | pp. 19–20 |
| 全課總結 | [▶ 1:59:18](https://youtu.be/DASrP2T7yE0?t=7158) | p. 20 |

> 註：講義每頁印兩張投影片，頁碼以 PDF 頁碼（頁尾數字）為準。

---

## 1. Global 與 piecewise 兩條路線

[▶ 00:00](https://youtu.be/DASrP2T7yE0?t=0)【口頭】本集要把近似理論的觀念應用到偏微分方程式，並用 PDE 的例題介紹 **global** 和 **piecewise** 兩種做法。

> ⚠️ 逐字稿缺字：[▶ 00:00](https://youtu.be/DASrP2T7yE0?t=0) 開頭「moved to, to, to, to encourage you.」是 whisper 幻覺；「如何把 Williamians multiplyало 這樣的一個觀念」依講義 9.4 標題推測是「approximation theory」。

回想內插法（第 03 集）的兩個角度（[▶ 00:30](https://youtu.be/DASrP2T7yE0?t=30)）：

- **全域**：量到 $n+1$ 個點，找一個函數（例如通過它們的唯一 $n$ 次多項式），不管內插哪裡都用它。
- **分段（piecewise）**：點和點之間分成小區間，每段各找一條曲線，相鄰段之間要求連續條件（例如 cubic spline：函數、一次、二次微分連續）。

近似理論也發展出同樣的兩條路線（[▶ 01:33](https://youtu.be/DASrP2T7yE0?t=93)）：**global approximation**（一條擬合曲線適用整個感興趣的區間）和 **piecewise／local approximation**（切成小區間，各自找擬合曲線）。本集先講 global，再講 local。

---

## 2. Global approximation 解 PDE

### 2.1 問題設定

[▶ 02:06](https://youtu.be/DASrP2T7yE0?t=126)（講義 p. 1，9.4 Application to PDEs ~ global approximation）

$$
\frac{\partial u}{\partial t}=L\left(u\right)+f\left(x,t\right)
$$

- $u=u\left(x,t\right)$；$L$ 是對 $x$ 的**線性空間運算子**（linear spatial operator），例如 Laplacian $L=\nabla^2$。【口頭】實際工程常有非線性的空間運算，這裡為了說明方便先假設線性。
- $f\left(x,t\right)$：已知的外部源項（external source term）。
- **I.C.**：$u\left(x,0\right)=g\left(x\right)$，$a\le x\le b$（對時間有一次微分，所以需要一個初始條件）。
- **B.C.**：$Bu\left(x,t\right)=0$，$B$ 也是線性的空間運算子。例：$B=1$ 表示邊界值為 0；$B=\partial/\partial x$ 表示邊界上梯度為 0（[▶ 04:10](https://youtu.be/DASrP2T7yE0?t=250)）。
- **FIND**：$u\left(x,t\right)$，$t\ge0$。

### 2.2 STEP 1：係數變成時間的函數

[▶ 05:14](https://youtu.be/DASrP2T7yE0?t=314)（講義 p. 1）找一組線性獨立的展開函數 $\left\{\varphi_j\left(x\right)\right\}$（只是 $x$ 的函數）和對應的權重函數 $\omega\left(x\right)$（例：Chebyshev 配 $1/\sqrt{1-x^2}$，Legendre 配 1）：

$$
u\left(x,t\right)\approx u_n\left(x,t\right)=\sum_{j=0}^nc_j\left(t\right)\varphi_j\left(x\right)\qquad\text{for all }x\in\Omega .
$$

**係數為什麼是時間的函數？**（[▶ 06:17](https://youtu.be/DASrP2T7yE0?t=377)）$u$ 同時是 $x,t$ 的函數，展開函數只有 $x$，時間的相依性只能放在係數裡。換個角度：不同時間 $u$ 在空間的分布不同，用同一組展開函數去擬合，需要的係數自然也不同，所以係數跟著時間變。

**為什麼叫 global？**（[▶ 07:20](https://youtu.be/DASrP2T7yE0?t=440)）不管 $x$ 落在區間的哪裡，一律用同一個線性組合的值當近似值。

### 2.3 STEP 2：代入 PDE，等號一般不成立

[▶ 08:21](https://youtu.be/DASrP2T7yE0?t=501)（講義 p. 2）把 $u_n$ 代入 PDE。左邊：summation 和時間偏微對調，$\varphi_j$ 與時間無關，$c_j$ 只是 $t$ 的函數，所以變常微分。右邊：$L$ 線性，可以和 summation 對調：

$$
\sum_{j=0}^n\frac{dc_j}{dt}\varphi_j\left(x\right)\overset{?}{=}L\left(\sum_{j=0}^nc_j\varphi_j\left(x\right)\right)+f\left(x,t\right).
$$

令 $\Phi_n$ 為 $\left\{\varphi_j\right\}_{j=0}^n$ span 出來的空間（[▶ 09:54](https://youtu.be/DASrP2T7yE0?t=594)）：

- 左邊是 $\varphi_j$ 的線性組合，**LHS $\in\Phi_n$**。
- 右邊 **RHS $\in\Phi_n$？不一定（not necessary）**：$f$ 是題目隨便給的，很可能一開始就不在 $\Phi_n$ 裡；$L\varphi_j$ 是什麼函數取決於 $L$，也可能不在 $\Phi_n$ 裡。

所以 $u_n$ 一般不滿足 PDE。【口頭】沒關係，數值方法只求近似解，想辦法讓等號「盡量」成立就好（[▶ 12:01](https://youtu.be/DASrP2T7yE0?t=721)）。

### 2.4 STEP 3：三種近似法

[▶ 12:31](https://youtu.be/DASrP2T7yE0?t=751)（講義 pp. 2–3）

**(i) Best approximation**：找一組 $\left\{c_j\left(t\right)\right\}$ 讓左右兩邊差的 norm 最小：

$$
\min\left\lVert\sum_{j=0}^n\frac{dc_j}{dt}\varphi_j\left(x\right)-L\left(\sum_{j=0}^nc_j\varphi_j\left(x\right)\right)-f\left(x,t\right)\right\rVert .
$$

norm 例如取差的平方乘權重 $\omega$、從 $a$ 積到 $b$——相當於誤差平方和。【口頭】理想上最好，但數學上不容易做，導出來求 $c_j$ 的方程式通常非常複雜、很難執行，實際上很少人用。

**(ii) Collocation method**（[▶ 14:03](https://youtu.be/DASrP2T7yE0?t=843)）：在 $\left[a,b\right]$ 選 $n+1$ 個節點 $\left\{x_i\right\}_{i=0}^n$，要求左右兩個函數**在這些點上相等**：

$$
\sum_{j=0}^n\frac{dc_j}{dt}\varphi_j\left(x_i\right)=L\left(\sum_{j=0}^nc_j\varphi_j\left(x_i\right)\right)+f\left(x_i,t\right),\qquad i=0,1,\dots,n .
$$

- 【口頭】兩條曲線（紅、藍）不相同，但至少在黑色那些點相交。要求的交點越多，兩條曲線越接近；$n\to\infty$ 相交無窮多次，幾乎重疊。
- 這是 $\left(n+1\right)$ 個點上的 $\left(n+1\right)$ 道一階 ODE（[▶ 15:38](https://youtu.be/DASrP2T7yE0?t=938)）。令 $a_{ij}=\varphi_j\left(x_i\right)$，左邊是 $A\,d\mathbf c/dt$，方程式是**耦合**的。【口頭】聯立的一階 ODE 在第 06、07 集教過怎麼解，對數值方法來說差別不大，可以 time marching 求 $c_j\left(t\right)$。

**(iii) Galerkin approximation**（[▶ 17:42](https://youtu.be/DASrP2T7yE0?t=1062)，講義 p. 3）：左右兩邊**都乘上 $\omega\left(x\right)\varphi_i\left(x\right)$，再從 $a$ 積到 $b$**：

$$
\int_a^b\omega\left(x\right)\varphi_i\left(x\right)\sum_{j=0}^n\frac{dc_j}{dt}\varphi_j\left(x\right)dx
=\int_a^b\omega\left(x\right)\varphi_i\left(x\right)L\left(\sum_{j=0}^nc_j\varphi_j\left(x\right)\right)dx+\int_a^b\omega\left(x\right)\varphi_i\left(x\right)f\left(x,t\right)dx .
$$

【口頭】兩個函數未必相等，但積分以後兩邊都只是一個**值**、不再是 $x$ 的函數，就有機會靠調整係數讓等號成立。$\varphi_i$ 可以取 $\varphi_0,\dots,\varphi_n$，得到 $n+1$ 道方程式求 $n+1$ 個未知係數（[▶ 19:19](https://youtu.be/DASrP2T7yE0?t=1159)）。

### 2.5 Galerkin 的矩陣形式與正交化簡

[▶ 19:49](https://youtu.be/DASrP2T7yE0?t=1189)（講義 pp. 3–4）summation 和積分對調，$c_j$、$dc_j/dt$ 不是 $x$ 的函數，移到積分外；$L$ 線性，$c_j$ 與空間無關，提到 $L$ 外：

$$
\sum_{j=0}^n\frac{dc_j}{dt}\int_a^b\omega\varphi_i\varphi_jdx=\sum_{j=0}^nc_j\int_a^b\omega\varphi_iL\varphi_jdx+\int_a^b\omega\varphi_if\,dx .
$$

定義

$$
a_{ij}=\int_a^b\omega\left(x\right)\varphi_i\left(x\right)\varphi_j\left(x\right)dx,\qquad
b_{ij}=\int_a^b\omega\left(x\right)\varphi_i\left(x\right)L\varphi_j\left(x\right)dx,\qquad
r_i\left(t\right)=\int_a^b\omega\left(x\right)\varphi_i\left(x\right)f\left(x,t\right)dx ,
$$

得

$$
\boxed{\ \sum_{j=0}^na_{ij}\frac{dc_j}{dt}=\sum_{j=0}^nb_{ij}c_j\left(t\right)+r_i\left(t\right)\qquad\left(A\frac{d\mathbf c}{dt}=B\mathbf c+\mathbf r\right)\ }
$$

- $A$ 是**對稱矩陣**（$i,j$ 對調是同一個積分）（[▶ 21:22](https://youtu.be/DASrP2T7yE0?t=1282)）。
- $\omega,\varphi$ 自己選，$L,f$ 題目給，積分裡全是已知函數，$a_{ij},b_{ij},r_i$ 都算得出來。
- 講義：**PDE is reduced to a system of coupled ODEs ~ go time-marching**。【口頭】和 collocation 一樣，最後要解 $n+1$ 道聯立一階 ODE；耦合太厲害時計算量也很驚人（[▶ 23:59](https://youtu.be/DASrP2T7yE0?t=1439)）。

**特例：$\omega$-orthogonal 的 $\left\{\varphi_j\right\}$**（[▶ 24:29](https://youtu.be/DASrP2T7yE0?t=1469)，講義 p. 4）：$a_{ij}=\alpha_i\delta_{ij}$，$A$ 是對角矩陣，summation 只剩 $j=i$：

$$
\alpha_i\frac{dc_i}{dt}=\sum_{j=0}^nb_{ij}c_j\left(t\right)+r_i\left(t\right)\qquad\text{（decoupled ODEs）}.
$$

【口頭】時間微分項完全 decoupled，time marching 簡單很多；特別是用顯式積分法時，$n+1$ 道方程式可以同步推進。再一次呼應：展開函數正交，數學簡化很多。

---

## 3. 初始條件與邊界條件

[▶ 26:31](https://youtu.be/DASrP2T7yE0?t=1591)【口頭】找到的線性組合不只要滿足 PDE，也要滿足初始條件和邊界條件；而且 time marching 之前必須先知道每個 $c_j\left(0\right)$。

### 3.1 初始條件

[▶ 27:03](https://youtu.be/DASrP2T7yE0?t=1623)（講義 p. 4，9.5 Initial and Boundary conditions）

$$
u\left(x,0\right)=g\left(x\right)\approx u_n\left(x,0\right)=\sum_{j=0}^nc_j\left(0\right)\varphi_j\left(x\right).
$$

$g$ 未必落在 $\Phi_n$ 裡，等號未必成立。處理方式和 PDE 完全一樣，三種：

- **Best approximation**：最小化 $\left\lVert g\left(x\right)-\sum_jc_j\left(0\right)\varphi_j\left(x\right)\right\rVert$。【口頭】推導繁瑣艱深、導出的式子很難用，一般很少用。
- **Collocation**（[▶ 29:09](https://youtu.be/DASrP2T7yE0?t=1749)）：$g\left(x_i\right)=\sum_jc_j\left(0\right)\varphi_j\left(x_i\right)$，$n+1$ 道代數方程式，即矩陣方程式 $A\mathbf c\left(0\right)=\mathbf g$。
- **Galerkin**（[▶ 30:11](https://youtu.be/DASrP2T7yE0?t=1811)）：
$$
\int_a^b\omega\varphi_ig\,dx=\sum_{j=0}^nc_j\left(0\right)\int_a^b\omega\varphi_i\varphi_jdx .
$$
又是矩陣方程式；$\varphi$ 正交時矩陣對角，初始值很容易求。

【口頭】一般 PDE 用哪一種，初始條件就用同一種（[▶ 28:06](https://youtu.be/DASrP2T7yE0?t=1686)）。

### 3.2 邊界條件：自帶 BC 或 Tau method

[▶ 31:14](https://youtu.be/DASrP2T7yE0?t=1874)（講義 p. 5）$Bu=0$，$B$ 線性，右邊 0：homogeneous BC。【口頭】non-homogeneous 時下面的方法仍可用，只是要配合題目做一點變化，後面會舉例（見 [§4.5](#45-解法二galerkin展開函數自帶-bc)）。

**(a) 展開函數自帶 BC**（[▶ 32:16](https://youtu.be/DASrP2T7yE0?t=1936)）：選 $\varphi_j$ 時加限制，讓每一個都滿足 $B\varphi_j=0$。$B$ 線性、$c_j$ 與空間無關：

$$
Bu_n\left(x,t\right)=B\sum_{j=0}^nc_j\left(t\right)\varphi_j\left(x\right)=\sum_{j=0}^nc_j\left(t\right)B\varphi_j\left(x\right)=0 .
$$

任意線性組合自動滿足 BC。

**(b) Tau method**（[▶ 33:50](https://youtu.be/DASrP2T7yE0?t=2030)）：$\varphi_j$ 不滿足 BC 時，把

$$
Bu_n\left(x,t\right)=\sum_{j=0}^nc_j\left(t\right)B\varphi_j\left(x\right)=0
$$

當成額外的限制條件。問題：原本 $n+1$ 個未知 $c_j$ 配 $n+1$ 道 ODE，現在多了 BC，限制條件比自由度多（例：10 個自由度要滿足 11 個條件，除非條件相依，否則無解）。講義：**Discard as many ODEs as the number of BCs**——有幾個 BC，就放棄幾道 ODE。

【口頭】放棄哪幾道？最微不足道的（[▶ 36:24](https://youtu.be/DASrP2T7yE0?t=2184)）。線性展開像級數展開，主要貢獻在前面，$j$ 越大越 minor；$j=n$ 那項通常是最高階項、貢獻最小，所以從 $j=n$ 開始放棄。

---

## 4. 例題：熱邊界層

### 4.1 物理問題與無因次化

[▶ 37:24](https://youtu.be/DASrP2T7yE0?t=2244)（講義 pp. 5–6）一面厚 $2L$ 的牆，$x$ 從 $-L$ 到 $L$。一開始整面牆是室溫 $T_i$；$t=0$ 瞬間把表面溫度突然提高到 $T_s$ 並一直維持（【口頭】例如兩面泡進沸騰的水裡，相變化讓溫度維持在 100°C）。熱從表面滲進牆內，越靠表面越熱；溫度曲線越長越往裡面，碰到中心線後整體開始上升。這就是**熱邊界層（thermal boundary layer）**問題。

Governing equation（$D$：材料的熱擴散係數）：

$$
\frac{\partial T}{\partial t}=D\frac{\partial^2T}{\partial x^2},\qquad T\left(x,t=0\right)=T_i,\qquad T\left(x=\pm L,t\ge0^+\right)=T_s .
$$

**無因次化**（[▶ 40:34](https://youtu.be/DASrP2T7yE0?t=2434)）：

$$
\Theta\left(x,t\right)=\frac{T-T_i}{T_s-T_i},\qquad x\to\frac{x}{L},\qquad t\to\frac{tD}{L^2}
$$

（之後的 $x,t$ 都指無因次化以後的。）初始 $T=T_i$ 得 $\Theta=0$；邊界 $T=T_s$ 得 $\Theta=1$：

$$
\frac{\partial\Theta}{\partial t}=\frac{\partial^2\Theta}{\partial x^2},\qquad\Theta\left(x,0\right)=0,\qquad\Theta\left(\pm1,t\right)=1 .
$$

### 4.2 選展開函數：偶數階 Chebyshev

[▶ 42:05](https://youtu.be/DASrP2T7yE0?t=2525)（講義 p. 6）

- 時間還不大時，靠近 $x=\pm1$ 會有很大的溫度梯度，內部變化不大 ⇒ 靠近表面的網格點要密、中間可以疏 ⇒ **Chebyshev polynomials**。
- 問題左右對稱，解是**偶函數** ⇒ 只用**偶數階**：
$$
\left\{\varphi_j\left(x\right)=T_{2j}\left(x\right)=\cos\left(2j\cos^{-1}x\right)\right\}.
$$

### 4.3 解法一：collocation＋Tau method

[▶ 44:10](https://youtu.be/DASrP2T7yE0?t=2650)（講義 pp. 6–7）PDE 和初始條件用 collocation，邊界條件用 Tau method。

**Collocation 點：Chebyshev 的波峰位置**（[▶ 44:40](https://youtu.be/DASrP2T7yE0?t=2680)）

$$
x_i\equiv\text{locations of peak of }T_{4n}\left(x\right)=\cos\left(\frac{2\left(n-i\right)\pi}{4n}\right),\qquad i=0,1,2,\dots,n\qquad\text{（including the end points）}.
$$

- 【口頭】講義圖是 $T_{24}$：$-1$ 到 $1$ 有 24 個根；取的是**波峰**不是根，因為波峰包含兩個端點 $\pm1$，處理邊界條件很方便。
- 解是偶函數，偶函數的線性組合還是偶函數，只要 $x=0$ 到 $x=1$ 的點就夠，滿足右端點 BC 就自動滿足左端點 BC。
- $T_{4n}$ 有 $4n$ 個根、$2n+1$ 個波峰；右半邊含 0 和 1 共 $n+1$ 個波峰，拿來當 collocation points（[▶ 46:12](https://youtu.be/DASrP2T7yE0?t=2772)）。

> 以下**不是逐字稿內容**，是依 $T_{4n}=\cos\left(4n\theta\right)$、$x=\cos\theta$ 推論的驗算：波峰（值 $+1$）在 $4n\theta=2m\pi$，$\theta=2m\pi/\left(4n\right)$，$m=0..2n$，共 $2n+1$ 個；取 $m=n-i$，$i=0$ 得 $x_0=\cos\left(\pi/2\right)=0$，$i=n$ 得 $x_n=\cos0=1$，正好是右半邊的 $n+1$ 個。

**代入 PDE**（[▶ 46:44](https://youtu.be/DASrP2T7yE0?t=2804)）：$\Theta\approx\Theta_n\equiv\sum_{j=0}^nc_j\left(t\right)T_{2j}\left(x\right)$，

$$
\sum_{j=0}^n\frac{dc_j}{dt}T_{2j}\left(x_i\right)=\sum_{j=0}^nc_j\left(t\right)\frac{d^2T_{2j}\left(x_i\right)}{dx^2},\qquad i=0,1,2,\dots,n-1\quad\left(i=n\text{ discarded}\right).
$$

$i=n$ 就是 $x=1$ 那一點，不要求它滿足 PDE，改要求它滿足**邊界條件**（[▶ 47:46](https://youtu.be/DASrP2T7yE0?t=2866)）。偶數階 Chebyshev 在右端點恆為 1，$T_{2j}\left(1\right)=1$：

$$
\text{B.C.: }\Theta\left(1,t\right)=\sum_{j=0}^nc_j\left(t\right)T_{2j}\left(1\right)=\sum_{j=0}^nc_j\left(t\right)=1 .
$$

$n$ 道聯立一階 ODE ＋ 1 道 BC ＝ $n+1$ 個條件，解 $n+1$ 個未知函數 $c_j\left(t\right)$。

**初始條件**（[▶ 49:18](https://youtu.be/DASrP2T7yE0?t=2958)）：和 PDE 一致，用 collocation：

$$
\Theta\left(x_i,0\right)=0=\sum_{j=0}^nc_j\left(0\right)T_{2j}\left(x_i\right),\quad i=0,1,\dots,n-1;\qquad\Theta\left(1,0\right)=1=\sum_{j=0}^nc_j\left(0\right).
$$

講義：$\left(n+1\right)$ equations for $\left(n+1\right)$ unknowns $c_j\left(0\right)$。求出初始值後 time marching，逐步得到各時間的解（[▶ 50:19](https://youtu.be/DASrP2T7yE0?t=3019)）。

### 4.4 近似理論和有限差分法的不同

[▶ 50:49](https://youtu.be/DASrP2T7yE0?t=3049)【口頭】

1. **得到的是函數，不是網格點上的值**：有限差分法在空間切網格，只能得到網格點上的近似值。近似理論在時間軸上可能要切網格，但每個時間點求出 $c_j$ 後代回線性組合，得到的是**完整的空間分布函數**，任意 $x$ 都能求近似值。
2. **準確度**（[▶ 52:50](https://youtu.be/DASrP2T7yE0?t=3170)）：有限差分有一階、二階……準確性（中央差分二階、前差後差一階）。近似理論像做級數展開、展開到第 $n$ 項，被忽略的高階項就是 truncation error，大小取決於級數**收斂的速度**；解的連續性越好收斂越快。對 $C^\infty$ 函數收斂相當快，具有 **spectral accuracy**（和第 05 集高斯積分法一樣）：在半對數座標上誤差對 $n$ 是直線，隨 $n$ 增加 **exponentially 趨近 0**。

### 4.5 解法二：Galerkin＋展開函數自帶 BC

[▶ 54:53](https://youtu.be/DASrP2T7yE0?t=3293)（講義 pp. 8–9）改用 Galerkin，BC 不用 Tau，改用展開函數自帶 BC。

**造展開函數**（[▶ 55:28](https://youtu.be/DASrP2T7yE0?t=3328)）：$T_0\left(x\right)=1$，且 $T_{2j}\left(\pm1\right)=1$，所以

$$
\varphi_j\left(x\right)\equiv T_{2j}\left(x\right)-T_0\left(x\right)\quad\Longrightarrow\quad\varphi_j\left(\pm1\right)=0 .
$$

**配合 non-homogeneous BC 的小技巧**（[▶ 56:03](https://youtu.be/DASrP2T7yE0?t=3363)）：這題邊界值要等於 1，不是 0。把 1 刻意挑出來：

$$
\Theta\approx\Theta_n\equiv1+\sum_{j=1}^nc_j\left(t\right)\varphi_j\left(x\right)=1+\sum_{j=1}^nc_j\left(t\right)\left(T_{2j}\left(x\right)-T_0\left(x\right)\right).
$$

- $j$ 從 1 開始：$j=0$ 是 $T_0-T_0=0$，零函數沒有用。
- $\Theta_n\left(\pm1,t\right)=1+\sum_jc_j\cdot0=1$，不管 $c_j$ 是多少，**BC 自動滿足**，求 $c_j$ 時完全不用考慮 BC（[▶ 57:07](https://youtu.be/DASrP2T7yE0?t=3427)）。

**代入 PDE**（[▶ 58:11](https://youtu.be/DASrP2T7yE0?t=3491)）：1 的時間、空間微分都是 0：

$$
\sum_{j=1}^n\frac{dc_j}{dt}\varphi_j\left(x\right)\overset{?}{=}\sum_{j=1}^nc_j\left(t\right)\frac{d^2\varphi_j\left(x\right)}{dx^2}.
$$

兩邊乘 $\varphi_i/\sqrt{1-x^2}$、從 $-1$ 積到 1（[▶ 59:45](https://youtu.be/DASrP2T7yE0?t=3585)）——只要求**積分值**相等，做得到：

$$
\sum_{j=1}^n\frac{dc_j}{dt}\int_{-1}^1\frac{\varphi_i\varphi_j}{\sqrt{1-x^2}}dx=\sum_{j=1}^nc_j\left(t\right)\int_{-1}^1\frac{\varphi_i\left(d^2\varphi_j/dx^2\right)}{\sqrt{1-x^2}}dx
\quad\Longrightarrow\quad
\sum_{j=1}^na_{ij}\frac{dc_j}{dt}=\sum_{j=1}^nb_{ij}c_j\left(t\right),\quad i=1,2,\dots,n .
$$

【口頭】$n$ 個係數配 $n$ 道 ODE，**不需要放棄任何一道**——BC 在選 $\varphi_j$ 時已處理掉（[▶ 1:01:53](https://youtu.be/DASrP2T7yE0?t=3713)）。

**$A$ 是對角矩陣嗎？**（[▶ 1:02:23](https://youtu.be/DASrP2T7yE0?t=3743)，講義 p. 9）$\varphi$ 不再是單純的 Chebyshev，正交未必成立，要檢查：

$$
\begin{aligned}
a_{ij}&=\int_{-1}^1\frac{\left(T_{2i}-T_0\right)\left(T_{2j}-T_0\right)}{\sqrt{1-x^2}}dx
=\int_{-1}^1\frac{T_{2i}T_{2j}-T_0T_{2i}-T_0T_{2j}+T_0^2}{\sqrt{1-x^2}}dx\\
&=\int_{-1}^1\frac{T_{2i}T_{2j}+T_0^2}{\sqrt{1-x^2}}dx
=\begin{cases}\pi&\text{if }i\ne j\\ \dfrac{3\pi}{2}&\text{if }i=j\ge1\end{cases}.
\end{aligned}
$$

- $i,j\ge1$，$2i,2j\ne0$，$T_0$ 和 $T_{2i}$、$T_{2j}$ 正交，中間兩項積分為 0。
- $i\ne j$：$T_{2i}T_{2j}$ 正交消失，只剩 $\int T_0^2/\sqrt{1-x^2}=\pi$。
- $i=j$：$\pi/2+\pi=3\pi/2$（第 10 集 Chebyshev 的 $\pi/2$ 和 $\pi$）。

非對角線都是 $\pi\ne0$，**$A$ 不是對角矩陣**。【口頭】這組展開函數免除了 BC 的麻煩，但解耦合的一階 ODE 會多一點麻煩。

**初始條件**（[▶ 1:05:03](https://youtu.be/DASrP2T7yE0?t=3903)）：$\Theta\left(x,0\right)=0$，把 1 移到左邊：

$$
\Theta_n\left(x,0\right)-1=\sum_{j=1}^nc_j\left(0\right)\varphi_j\left(x\right).
$$

用 Galerkin，兩邊乘 $\varphi_i/\sqrt{1-x^2}$ 積分。右邊正是 $\sum_ja_{ij}c_j\left(0\right)$；左邊 $\Theta\left(x,0\right)-1=-1$，$-\varphi_i=1-T_{2i}$：

$$
\text{LHS}=\int_{-1}^1\frac{1-T_{2i}\left(x\right)}{\sqrt{1-x^2}}dx=\pi=\text{RHS}=\sum_{j=1}^na_{ij}c_j\left(0\right),\qquad i=1,2,\dots,n .
$$

右邊向量 $n$ 個分量全是 $\pi$。解這個矩陣方程式得 $c_j\left(0\right)$，再 time marching 那 $n$ 道耦合 ODE，就得到各時間、任意 $x$ 的 $\Theta_n$（[▶ 1:07:08](https://youtu.be/DASrP2T7yE0?t=4028)）。

---

## 5. Local approximation 與有限元素法

### 5.1 Local approximation 的想法

[▶ 1:08:14](https://youtu.be/DASrP2T7yE0?t=4094)（講義 p. 10，9.6 Application to PDEs ~ local approximation）【口頭】Global 和 local 的差異，跟全域內插和分段內插完全一樣。想擬合的函數在不同部分區間的變化趨勢未必相同，適合某區的展開函數未必適合另一區——就像 cubic spline：10 個量測點分成 9 個小區間，各自找三次多項式（[▶ 1:09:15](https://youtu.be/DASrP2T7yE0?t=4155)）。

把區間切成 $K$ 個子區間（$\bigcup$ 是聯集）：

$$
\Omega\equiv\left[a,b\right]=\bigcup_{k=1}^K\Omega_k,\qquad
u\left(x,t\right)\approx u_n^k\left(x,t\right)\equiv\sum_{j=0}^nc_j^k\left(t\right)\varphi_j^k\left(x\right)\quad\text{for all }x\in\Omega_k .
$$

上標 $k$ 表示第 $k$ 個子區間。$\left\{\varphi_j^k\right\}$ 每個子區間不同：需要 $K$ 組線性獨立函數，對應 $K$ 組係數。

**有限元素法（Finite Element Method）**是 local approximation 中最經典、最有代表性的；每個子區間叫一個**元素（element）**（[▶ 1:11:55](https://youtu.be/DASrP2T7yE0?t=4315)）。【口頭】這裡只做入門、介紹觀念；實際設計開發的許多細節不詳談，有興趣要修進階課。

### 5.2 測試問題與變分法

[▶ 1:13:00](https://youtu.be/DASrP2T7yE0?t=4380)（講義 p. 10）二維區域 $\Omega$、邊界 $\partial\Omega$ 上的二階線性 PDE 邊界值問題（$p,q,r,f,g$ 都是題目給的 $x,y$ 函數）：

$$
\frac{\partial}{\partial x}\left(p\left(x,y\right)\frac{\partial u}{\partial x}\right)+\frac{\partial}{\partial y}\left(q\left(x,y\right)\frac{\partial u}{\partial y}\right)+r\left(x,y\right)u\left(x,y\right)=f\left(x,y\right),\qquad u\left(x,y\right)=g\left(x,y\right)\text{ on }\partial\Omega .
$$

**Principle of variation**（[▶ 1:14:05](https://youtu.be/DASrP2T7yE0?t=4445)）：精確解（若存在且唯一）是 $C^2\left(\Omega\right)$ 中滿足 BC、並讓下式最小的函數：

$$
I\left(u\right)=\iint_\Omega\left\{\frac12\left[p\left(x,y\right)\left(\frac{\partial u}{\partial x}\right)^2+q\left(x,y\right)\left(\frac{\partial u}{\partial y}\right)^2-r\left(x,y\right)u^2\right]+f\left(x,y\right)u\left(x,y\right)\right\}dxdy .
$$

【口頭】和第 10 集 ODE 例題類似，$I$ 是「函數的函數」；解邊界值問題轉成求最小值問題。

> 以下**不是逐字稿內容**，是依第 10 集 §8 同樣的擾動論證推論的驗證：$u\to u+\epsilon v$（$v=0$ on $\partial\Omega$），$I$ 的一階變化為 $\iint\left(pu_xv_x+qu_yv_y-ruv+fv\right)dxdy$；分部積分（邊界項因 $v=0$ 消失）得 $\iint v\left\{-\left(pu_x\right)_x-\left(qu_y\right)_y-ru+f\right\}dxdy$。對所有 $v$ 為 0 即 $\left(pu_x\right)_x+\left(qu_y\right)_y+ru=f$，與講義 PDE 一致。

### 5.3 三步驟與元素矩陣方程式

[▶ 1:16:42](https://youtu.be/DASrP2T7yE0?t=4602)（講義 pp. 11–13）

1. **STEP 1**：把區域切成許多部分，$\Omega=\bigcup_{k=1}^K\Omega_k$，每個 $\Omega_k$ 叫一個 element。
2. **STEP 2**：每個元素選一組 $\left\{\varphi_j^k\left(x,y\right)\right\}_{j=0}^n$：
$$
u\approx u_n^k\left(x,y\right)\equiv\sum_{j=0}^nc_j^k\varphi_j^k\left(x,y\right)\ \text{for }\left(x,y\right)\in\Omega_k,\qquad
u\approx\bigcup_{k=1}^Ku_n^k=\bigcup_{k=1}^K\sum_{j=0}^nc_j^k\varphi_j^k .
$$
3. **STEP 3**：找 $\left\{c_j^k\right\}$（$j=0..n$，$k=1..K$，共 $K\left(n+1\right)$ 個）讓 $I$ 最小（[▶ 1:17:44](https://youtu.be/DASrP2T7yE0?t=4664)）。

**拆成各元素的積分**（[▶ 1:18:15](https://youtu.be/DASrP2T7yE0?t=4695)）：$I=\iint_\Omega\left\{\cdots\right\}=\sum_{k=1}^K\iint_{\Omega_k}\left\{\cdots\right\}$，每個元素代自己的擬合函數。$p,q,r,f$ 給定、$\varphi$ 選定，$I$ 只是 $c_j^k$ 的函數。

**對 $c_i^m$ 偏微**（第 $m$ 個元素的第 $i$ 個係數，$i=0..n$，$m=1..K$）（[▶ 1:19:49](https://youtu.be/DASrP2T7yE0?t=4789)）：以第一項為例（其餘類似）。

- 不同元素的係數互相獨立，$K$ 項中**只有 $k=m$ 那一塊**含 $c_i^m$，其他微分為 0（[▶ 1:21:55](https://youtu.be/DASrP2T7yE0?t=4915)）。
- 積分與微分對調；平方微分得 2 倍，和 $\frac12$ 約掉；summation 裡只有 $j=i$ 那項含 $c_i^m$，微分得 $\partial\varphi_i^m/\partial x$（[▶ 1:23:28](https://youtu.be/DASrP2T7yE0?t=5008)）。

$$
\frac{\partial}{\partial c_i^m}\iint_{\Omega_m}\frac12p\left(\sum_{j=0}^nc_j^m\frac{\partial\varphi_j^m}{\partial x}\right)^2dxdy=\iint_{\Omega_m}p\left(\sum_{j=0}^nc_j^m\frac{\partial\varphi_j^m}{\partial x}\right)\frac{\partial\varphi_i^m}{\partial x}dxdy .
$$

全部項（講義 p. 12）：

$$
0=\frac{\partial I}{\partial c_i^m}=\iint_{\Omega_m}\left\{p\sum_{j=0}^nc_j^m\frac{\partial\varphi_j^m}{\partial x}\frac{\partial\varphi_i^m}{\partial x}+q\sum_{j=0}^nc_j^m\frac{\partial\varphi_j^m}{\partial y}\frac{\partial\varphi_i^m}{\partial y}-r\sum_{j=0}^nc_j^m\varphi_j^m\varphi_i^m+f\varphi_i^m\right\}dxdy .
$$

**整理**（[▶ 1:25:39](https://youtu.be/DASrP2T7yE0?t=5139)）：$m$ 改寫成 $k$，summation 和 $c_j^k$ 提到外面，$f$ 項移到右邊：

$$
\sum_{j=0}^nc_j^k\iint_{\Omega_k}\left\{p\frac{\partial\varphi_j^k}{\partial x}\frac{\partial\varphi_i^k}{\partial x}+q\frac{\partial\varphi_j^k}{\partial y}\frac{\partial\varphi_i^k}{\partial y}-r\varphi_j^k\varphi_i^k\right\}dxdy=-\iint_{\Omega_k}f\varphi_i^kdxdy .
$$

定義（講義 p. 13）

$$
a_{ij}^k=\iint_{\Omega_k}\left\{p\frac{\partial\varphi_i^k}{\partial x}\frac{\partial\varphi_j^k}{\partial x}+q\frac{\partial\varphi_i^k}{\partial y}\frac{\partial\varphi_j^k}{\partial y}-r\varphi_i^k\varphi_j^k\right\}dxdy=a_{ji}^k,\qquad
b_i^k=-\iint_{\Omega_k}f\varphi_i^kdxdy ,
$$

$$
\boxed{\ \sum_{j=0}^na_{ij}^kc_j^k=b_i^k\quad\text{or}\quad A^k\mathbf c^k=\mathbf b^k,\qquad k=1,2,\dots,K\ }\qquad\text{（elemental matrix equation）}
$$

- 大括號只用到第 $k$ 個元素的資訊（[▶ 1:27:41](https://youtu.be/DASrP2T7yE0?t=5261)）。
- $i,j$ 對調積分不變，$A^k$ **對稱**。
- 每個元素一組 $\left(n+1\right)\times\left(n+1\right)$ 矩陣方程式，共 $K$ 組（[▶ 1:29:18](https://youtu.be/DASrP2T7yE0?t=5358)）。

### 5.4 問題：元素矩陣 singular，需要連續性

[▶ 1:30:18](https://youtu.be/DASrP2T7yE0?t=5418)（講義 p. 13）看似只要解 $K$ 組矩陣方程式就好，但真的去解會解不出來：**$A^k$ is singular**，每個元素矩陣方程式的解不唯一——**自由度太多**。

【口頭】原因（[▶ 1:30:49](https://youtu.be/DASrP2T7yE0?t=5449)）：分段線性內插連起來仍是連續函數（只是一次微分不連續）；cubic spline 連到二次微分都連續。但剛才整個過程完全沒管**相鄰元素共同邊上的連續性**。點落在 $\Omega_{k_1}$、$\Omega_{k_2}$ 的共同邊上時，用兩個元素的擬合函數算出的值未必相同，一個點可以有兩個值——不連續的解通常不能接受（[▶ 1:31:50](https://youtu.be/DASrP2T7yE0?t=5510)）。

**Continuity requirement**：若 $\left(x,y\right)\in\Omega_{k_1}$ 且 $\in\Omega_{k_2}$，$C^0$-requirement 要求

$$
\sum_{j=0}^nc_j^{k_1}\varphi_j^{k_1}\left(x,y\right)=\sum_{j=0}^nc_j^{k_2}\varphi_j^{k_2}\left(x,y\right).
$$

講義：**The minimization problem should be redone with the $C^0$-requirements.**【口頭】也可以要求一次、二次微分連續，但要求越多、限制越多、數學越難；以下只示範 $C^0$（[▶ 1:33:22](https://youtu.be/DASrP2T7yE0?t=5602)）。

### 5.5 例：Lagrange 內插展開函數，係數＝節點值

[▶ 1:34:25](https://youtu.be/DASrP2T7yE0?t=5665)（講義 p. 14，Example: use collocation points）【口頭】為了具體說明連續性，選一組特殊的展開函數；這**只是例子**，不是所有有限元素法都用它，展開函數可以自己設計。

1. **STEP 1**：每個元素 $\Omega_k$ 選 $n+1$ 個點 $\left(x_i^k,y_i^k\right)$，$i=0..n$。
2. **STEP 2**：用它們造**二維 Lagrange 內插函數**（[▶ 1:35:28](https://youtu.be/DASrP2T7yE0?t=5728)）：
$$
\varphi_i^k\left(x,y\right)\equiv\prod_{\substack{l=0\\l\ne i}}^n\frac{\sqrt{\left(x-x_l^k\right)^2+\left(y-y_l^k\right)^2}}{\sqrt{\left(x_i^k-x_l^k\right)^2+\left(y_i^k-y_l^k\right)^2}}\quad\ni\quad\varphi_i^k\left(x_j^k,y_j^k\right)=\delta_{ij}.
$$
分母是第 $i$ 點和第 $l$ 點的距離，分子是任意位置和第 $l$ 點的距離。$j=i$ 分子分母一樣，值為 1；$j\ne i$ 時乘積裡有一個 $l=j$，分子為 0（[▶ 1:37:02](https://youtu.be/DASrP2T7yE0?t=5822)）。

**係數就是節點上的函數值**（[▶ 1:38:05](https://youtu.be/DASrP2T7yE0?t=5885)）：

$$
u_n^k\left(x_i,y_i\right)\equiv u_i^k=\sum_{j=0}^nc_j^k\varphi_j^k\left(x_i,y_i\right)=\sum_{j=0}^nc_j^k\delta_{ij}=c_i^k
\quad\Longrightarrow\quad
u_n^k\left(x,y\right)=\sum_{j=0}^nu_j^k\varphi_j^k\left(x,y\right).
$$

> 以下**不是逐字稿內容**，是依講義 p. 14 與 p. 15 對照推論的：p. 14 的距離乘積形式確實滿足 $\varphi_i^k\left(x_j^k,y_j^k\right)=\delta_{ij}$，下面的推導只用到這個性質。但它不是多項式；p. 15 標題寫「linear interpolation」，三角形元素常用的線性（重心座標）形狀函數是另一種寫法。兩者在節點上的值一樣，節點之間的形狀不同。

### 5.6 例：三個三角形元素與 stiffness summation

[▶ 1:39:37](https://youtu.be/DASrP2T7yE0?t=5977)（講義 pp. 15–19）

**切元素**：用**三角形元素**。【口頭】三角形可以大大小小，很容易逼近複雜的幾何；曲率變化大的地方用小三角形（[▶ 1:40:07](https://youtu.be/DASrP2T7yE0?t=6007)）。這裡只切成三個元素 $\Omega_1,\Omega_2,\Omega_3$；每個元素選 3 個點（$n=2$），最直覺是三個**頂點**（[▶ 1:41:09](https://youtu.be/DASrP2T7yE0?t=6069)）。

**$C^0$ 條件**（講義 p. 15）：$u_i^k$ 上標是元素、下標是點。

$$
C^0:\quad u_1^1=u_a,\quad u_2^1=u_1^2=u_b,\quad u_2^2=u_1^3=u_c,\quad u_2^3=u_d,\quad u_3^1=u_3^2=u_3^3=u_e .
$$

- 沒有 $C^0$ 限制：9 個自由度 $u_1^1,u_2^1,u_3^1,u_1^2,u_2^2,u_3^2,u_1^3,u_2^3,u_3^3$，得 3 組 $3\times3$ 方程式。
- 有 $C^0$ 限制：同一個位置只能有一個值，只剩 **5 個自由度** $u_a,u_b,u_c,u_d,u_e$（[▶ 1:43:10](https://youtu.be/DASrP2T7yE0?t=6190)）。

**Local 與 global 編號**（[▶ 1:44:11](https://youtu.be/DASrP2T7yE0?t=6251)）【口頭】三個頂點對每個元素都編 1、2、3（local）；整體的 5 個自由度編 a–e（global）。寫程式時要清楚掌握每個 local 節點對應哪個 global 編號（例：第二個元素的第三點對應 e），通常開一塊記憶體記錄這個對應。

**對 5 個自由度偏微 = 0**，得 $5\times5$ 矩陣方程式（[▶ 1:45:16](https://youtu.be/DASrP2T7yE0?t=6316)）：

- **$u_a\left(=u_1^1\right)$**：只出現在 $\Omega_1$，其他元素微分為 0；得到的就是「不考慮連續性時，$\Omega_1$ 的 $3\times3$ 方程式的第一道」：
$$
0=\left\{a_{11}^1u_1^1+a_{12}^1u_2^1+a_{13}^1u_3^1-b_1^1\right\}.
$$
- **$u_d\left(=u_2^3\right)$**（[▶ 1:47:51](https://youtu.be/DASrP2T7yE0?t=6471)）：只在 $\Omega_3$，是 $\Omega_3$ 的第二道：
$$
0=\left\{a_{21}^3u_1^3+a_{22}^3u_2^3+a_{23}^3u_3^3-b_2^3\right\}.
$$
- **$u_b\left(=u_2^1=u_1^2\right)$**（[▶ 1:48:53](https://youtu.be/DASrP2T7yE0?t=6533)）：出現在 $\Omega_1$、$\Omega_2$；兩個其實是同一個自由度，要耦合起來：$\Omega_1$ 的第二道**加上** $\Omega_2$ 的第一道等於 0：
$$
0=\left\{a_{21}^1u_1^1+a_{22}^1u_2^1+a_{23}^1u_3^1-b_2^1\right\}+\left\{a_{11}^2u_1^2+a_{12}^2u_2^2+a_{13}^2u_3^2-b_1^2\right\}.
$$
- **$u_c\left(=u_2^2=u_1^3\right)$**（[▶ 1:50:58](https://youtu.be/DASrP2T7yE0?t=6658)）：$\Omega_2$ 的第二道＋$\Omega_3$ 的第一道。
- **$u_e\left(=u_3^1=u_3^2=u_3^3\right)$**：三個元素都有，三個元素的第三道加起來等於 0。

**組裝**（[▶ 1:52:33](https://youtu.be/DASrP2T7yE0?t=6753)，講義 pp. 18–19）：上標 1、2、3 的部分各自就是不考慮連續性時的**元素（局部）矩陣方程式**。考慮連續性後，依 local→global 對應組合成 $5\times5$：

| 元素 | local 1, 2, 3 → global | 放進第幾列、第幾欄 |
|---|---|---|
| $\Omega_1$ | a, b, e | 1, 2, 5 |
| $\Omega_2$ | b, c, e | 2, 3, 5 |
| $\Omega_3$ | c, d, e | 3, 4, 5 |

$\mathbf b$ 向量也一樣組合。講義 p. 19 把它寫成三個 $5\times5$ 矩陣（各自只在對應的列、欄有元素矩陣的值，其餘為 0）相加。這種依 global／local 對應把所有元素矩陣組成一個大矩陣的方式，叫 **stiffness summation**（[▶ 1:55:40](https://youtu.be/DASrP2T7yE0?t=6940)）。

解 global 矩陣方程式得 $u_a..u_e$——就是讓 $I$ 最小的 5 個值；再依對應關係 assign 回 9 個 local 自由度，每個元素就能各自擬合（[▶ 1:56:12](https://youtu.be/DASrP2T7yE0?t=6972)）。

### 5.7 老師的程式：spectral element method

[▶ 1:56:43](https://youtu.be/DASrP2T7yE0?t=7003)（講義 pp. 19–20，Example – 2D Poisson Solver）【口頭】老師自己寫的程式算出的流場：二維、上下對稱（中線是對稱線），流體從窄截面流進、在 step 處截面突然變大，形成**回流區**；藍線是流線。求流線要解 **Poisson equation**：

$$
\nabla^2P=\frac{\partial^2P}{\partial x^2}+\frac{\partial^2P}{\partial y^2}=f\left(x,y,t\right).
$$

- 方法是 **spectral element method**，也算有限元素法的一種，用比較高階的展開函數（[▶ 1:57:14](https://youtu.be/DASrP2T7yE0?t=7034)）。
- 實線切出的每個長方形是一個元素。step 附近流場複雜，元素切小（解析度高）；下游流場 smooth，元素切大。
- 每個元素選 $11\times11=121$ 個點（$x$、$y$ 方向各 0 到 10）；求解時有很多積分要算，所以點選的是**高斯積分法的節點**（[▶ 1:58:16](https://youtu.be/DASrP2T7yE0?t=7096)）。
- 點是網格狀分布，二維展開函數可以看成兩個一維 Lagrange 函數相乘（講義 p. 20）：
$$
h_i^k\left(x\right)\equiv\prod_{\substack{m=0\\m\ne i}}^N\frac{x-x_m^k}{x_i^k-x_m^k},\qquad
h_j^k\left(y\right)\equiv\prod_{\substack{m=0\\m\ne j}}^N\frac{y-y_m^k}{y_j^k-y_m^k},
$$
$$
P\left(x,y,t\right)=\sum_{k=1}^{K}{}^{'}\sum_{i=0}^N\sum_{j=0}^NP_{ij}^kh_i^k\left(x\right)h_j^k\left(y\right),\qquad
f\left(x,y,t\right)=\sum_{k=1}^{K}{}^{'}\sum_{i=0}^N\sum_{j=0}^Nf_{ij}^kh_i^k\left(x\right)h_j^k\left(y\right),
$$
其中 $\left\{x_i^k\right\}_{i=0}^N$、$\left\{y_j^k\right\}_{j=0}^N$ 是 Gauss quadrature integration nodes。

> ⚠️ 待確認：講義 p. 20 的 $\sum_{k=1}^K$ 右上方有一撇（$\sum'$），課堂沒有解釋它的意思。

【口頭】透過這樣的高階展開函數，才能算出比較準確的流場。

---

## 6. 全課總結

[▶ 1:59:18](https://youtu.be/DASrP2T7yE0?t=7158)（講義 p. 20，Numerical Analysis）

- **挑戰人類結合數學及物理知識的能力**：很多物理問題的 governing equation 太難，無法手推答案，只好設計數值方法讓電腦找近似解。要小心考慮物理系統的特徵，設計符合這個特徵的數值方法。
- **激發人類的創造力與邏輯思考**（[▶ 2:00:19](https://youtu.be/DASrP2T7yE0?t=7219)）。
- **數位化儀器的秘密武器**：實驗室的量測儀器都數位化了，背後用到很多數值分析的方法。
- **提供經濟的設計分析工具**：以前有概念就要做 prototype、進實驗室測試，成本很高；有好的軟體可以先計算評估，不好的淘汰，好的才做 prototype（[▶ 2:00:51](https://youtu.be/DASrP2T7yE0?t=7251)）。
- **數值誤差**：truncation error & rounding error（[▶ 2:01:21](https://youtu.be/DASrP2T7yE0?t=7281)）。
- **數值現象**：numerical diffusion & dispersion。【口頭】看到一個現象，要有能力判斷它是物理系統本來就有的，還是數值誤差造成的；若兩者都有，數值誤差是加強還是減弱物理現象，最好也能掌握。
- **穩定性、準確性、效率**（[▶ 2:02:25](https://youtu.be/DASrP2T7yE0?t=7345)）：
  1. 穩定 = 不發散。大自然的問題多半不發散，電腦給你發散的答案通常是錯的。
  2. 不發散不代表答案對，還要準確性達到可以接受的程度。
  3. 能穩定給出準確答案後，再問要算多久——效率越高、計算量越少越好。

  設計數值方法時三者都必須考慮。

---

## 7. 一頁速查表

| 項目 | 公式 | 關鍵一步 |
|---|---|---|
| Global 展開 | $u\approx u_n=\sum_{j=0}^nc_j\left(t\right)\varphi_j\left(x\right)$ | 時間相依只能放在係數 |
| 代入 PDE | $\sum\dot c_j\varphi_j\overset{?}{=}L\left(\sum c_j\varphi_j\right)+f$ | LHS $\in\Phi_n$，RHS 不一定 |
| Best approx. | $\min\lVert\text{LHS}-\text{RHS}\rVert$ | 理想但很少用 |
| Collocation | 在 $x_i$（$i=0..n$）上 LHS ＝ RHS | $n+1$ 道耦合一階 ODE |
| Galerkin | 兩邊乘 $\omega\varphi_i$ 積分；$A\dot{\mathbf c}=B\mathbf c+\mathbf r$ | $a_{ij}=\int\omega\varphi_i\varphi_j$，$b_{ij}=\int\omega\varphi_iL\varphi_j$，$r_i=\int\omega\varphi_if$ |
| 正交時 | $\alpha_i\dot c_i=\sum_jb_{ij}c_j+r_i$ | 時間項 decoupled |
| I.C. | 同 PDE 的方法求 $c_j\left(0\right)$ | collocation／Galerkin 都是矩陣方程式 |
| BC (a) | 每個 $B\varphi_j=0$ ⇒ $Bu_n=0$ | $B$ 線性 |
| BC (b) Tau | 加 $\sum c_jB\varphi_j=0$，丟掉同數量的 ODE | 從 $j=n$（最高階）丟起 |
| 熱邊界層 | $\Theta_t=\Theta_{xx}$，$\Theta\left(x,0\right)=0$，$\Theta\left(\pm1,t\right)=1$ | 偶數階 Chebyshev $T_{2j}$ |
| Collocation 點 | $x_i=\cos\left(2\left(n-i\right)\pi/\left(4n\right)\right)$，$i=0..n$ | $T_{4n}$ 的波峰，含端點 |
| Galerkin＋自帶 BC | $\Theta_n=1+\sum_{j=1}^nc_j\left(T_{2j}-T_0\right)$ | $a_{ij}=\pi\left(i\ne j\right),\ 3\pi/2\left(i=j\right)$，非對角 |
| 準確度 | 誤差隨 $n$ 指數下降（spectral accuracy） | 解越光滑，級數收斂越快 |
| FEM 變分 | $I=\iint\left\{\frac12\left(pu_x^2+qu_y^2-ru^2\right)+fu\right\}$ | 對應 $\left(pu_x\right)_x+\left(qu_y\right)_y+ru=f$ |
| 元素矩陣 | $a_{ij}^k=\iint_{\Omega_k}\left(p\varphi_{i,x}^k\varphi_{j,x}^k+q\varphi_{i,y}^k\varphi_{j,y}^k-r\varphi_i^k\varphi_j^k\right)$，$b_i^k=-\iint_{\Omega_k}f\varphi_i^k$ | 只有 $k=m$ 那塊含 $c_i^m$ |
| 連續性 | $A^k$ singular ⇒ 加 $C^0$：共同點上值相同 | 自由度 9 → 5 |
| Lagrange 展開 | $\varphi_i^k\left(x_j^k,y_j^k\right)=\delta_{ij}$ ⇒ $c_i^k=u_i^k$ | 係數 ＝ 節點值 |
| Stiffness summation | 依 local→global 編號把元素矩陣加進大矩陣 | 共用節點的方程式相加 |
| 全課 | 穩定性、準確性、效率 | — |

---

## 8. 與前面集數的連結

| 本集觀念 | 前面在哪裡 |
|---|---|
| 展開函數、正交、加權最佳近似、變分法 | 第 10 集 |
| Global vs piecewise、Lagrange 內插、cubic spline | 第 03 集 |
| 解 PDE 化成的聯立一階 ODE（time marching） | 第 06、07 集 |
| Spectral accuracy、高斯積分節點 | 第 05 集 |
| 解 $A\mathbf c=\mathbf b$、組裝後的大矩陣 | 第 04 集 |
| 熱擴散方程、numerical diffusion／dispersion | 第 08、09 集 |

本集是本課最後一集，沒有後續集數。

---

## 附：本集一句話總結

> **用近似理論解 PDE，就是把解寫成「時間係數 × 空間展開函數」，再用 collocation（在節點上相等）或 Galerkin（乘 $\omega\varphi_i$ 後積分相等）把 PDE 變成一組一階 ODE 去 time marching，邊界條件靠展開函數自帶或 Tau method 處理；把區間切成元素各自擬合就是有限元素法，但必須加上 $C^0$ 連續要求，用 stiffness summation 把元素矩陣組成一個大矩陣來解。**

---

## ⚠️ 待確認清單

1. [▶ 00:00](https://youtu.be/DASrP2T7yE0?t=0) 字幕「Williamians multiplyало」：依講義 9.4 標題推測為「approximation theory」，未能確定。
2. 講義 p. 20 $\sum_{k=1}^K$ 上的一撇（$\sum'$）意思課堂未解釋。

---

*筆記依據黃美嬌教授「數值分析」（臺大開放式課程 110S101）CH9 Approximation Theory (II) 錄影逐字稿（whisper large-v3-turbo，2:03:40）與講義 `11_講義_CH9 Approximation Theory (II).pdf` 整理。*
