---
course: 電磁學（一）（中興大學物理系）
episode: 37
lecture: 電磁學（一）13-1 求解 Laplace 方程之例題一
date: 2020-12-07（YouTube 上傳日）
video: https://youtu.be/otOXm7rkxFU
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §3.3.1 Example 3.3（pp. 130–132，Eqs. 3.20–3.23，Fig. 3.17）（PDF pp. 149–151）
---

# 第 37 集 · 電磁學（一）13-1：格林第二公式定解積分式補遺、有限區切勿盲套 Helmholtz 定理與分離變數法例題一（Griffiths Ex. 3.3） [▶ 影片](https://youtu.be/otOXm7rkxFU)

← 上一集：[036（導體的屏蔽效應）](036-conductor-shielding-effect.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[038（求解 Laplace 方程之例題一續）](038-laplace-equation-example-1-continued.md) →

> **課程**：電磁學（一）（Electromagnetism I），國立中興大學物理學系 — 第 37 集
> **講者**：中興大學物理系教授（姓名見第 1 集待確認）
> **來源**：YouTube 錄影逐字稿（56:07，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §3.3.1 Example 3.3（SI 單位制）
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 常見聽錯包括「$\varepsilon$（小球半徑）」→ Y／y／1比較／義不止、「$\Omega_\varepsilon, S_\varepsilon$」→ OmegaY／SY、「$\psi\left(\vec{r}\right)$」→ 普C／普斯／PoC／4c、「外法線」→ 外發線／Y發現、「草寫的 $\mathscr{r}$」→ 曹寫的R、「徑向」→ 進向、「Helmholtz」→ Helm-Holtz／Helm-Holstein／後期定理、「Dirichlet／Neumann」→ Directly／Norma／挪一瑪、「Fourier 變換」→ 複利液變換、「矩形體」→ 舉行體／取行體、「平移不變」→ 平易不變、「猜解」→ 拆解、「$\epsilon_0$」→ y0。板書安靜空檔（`19:15–20:48`、`22:45–24:08`、`29:00–33:26`、`41:45–44:05`、`48:30–49:17`）的雜訊與字幕組字樣為 whisper 靜音幻覺，正文略過。

> 這一集分成兩大段：前半段先為第 36 集末 30 分鐘的**格林第二公式推導 Poisson／Laplace 方程定解一般表達式**做系統補遺（補上「二階偏導連續」的前提、為何必須挖除半徑 $\varepsilon \to 0^+$ 小球 $\Omega_\varepsilon$、並把內球面 $S_\varepsilon$ 積分中「三個負號化為一個負號」與極限下只剩 $\vec{r}=\vec{r}'$ 一點講徹底），隨即對比警告**在有限／半無限區域 $\Omega$ 中切勿盲目套用全空間 Helmholtz 公式**（否則會漏掉邊界面積分而誤以為 $\rho=0 \implies \vec{E}=\vec{0}$）；後半段正式開啟第三章的**分離變數法（separation of variables）**，介紹物理三大線性偏微分方程與「先找對稱性降維、再依幾何選座標系」兩大鐵則，完成課本 **Example 3.3**（兩半無限接地金屬板＋絕緣端帶）的幾何建模、平移降維與變數分離方程推導。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 補遺與複習：以格林第二公式推導 Poisson／Laplace 方程定解的一般表達式](#1-補遺與複習以格林第二公式推導-poissonlaplace-方程定解的一般表達式)
  - [1.1 格林公式的二階偏導連續前提與挖除奇異小球 $\Omega_\varepsilon$](#11-格林公式的二階偏導連續前提與挖除奇異小球-omega_varepsilon)
  - [1.2 詳解內球面 $S_\varepsilon$ 積分的三個負號與 $\varepsilon \to 0^+$ 極限](#12-詳解內球面-s_varepsilon-積分的三個負號與-varepsilon-to-0-極限)
  - [1.3 定解通式與 Laplace 方程（$h = 0$）的物理啟示](#13-定解通式與-laplace-方程h--0的物理啟示)
- [2. 重要警示：為何不可在有限區域盲套全空間 Helmholtz 定理？](#2-重要警示為何不可在有限區域盲套全空間-helmholtz-定理)
- [3. 分離變數法導論與例題一（Griffiths Example 3.3）建模](#3-分離變數法導論與例題一griffiths-example-33建模)
  - [3.1 物理三大線性偏微分方程與分離變數法簡介](#31-物理三大線性偏微分方程與分離變數法簡介)
  - [3.2 例題一幾何設定、對稱性降維與座標系選擇](#32-例題一幾何設定對稱性降維與座標系選擇)
  - [3.3 代入變數分離猜解 $V\left(x,y\right) = X\left(x\right)Y\left(y\right)$](#33-代入變數分離猜解-vleftxyright--xleftxrightyleftyright)
- [4. 一頁速查表](#4-一頁速查表)
- [5. 與後續集數的連結](#5-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本（Griffiths 4th Ed.） |
|---|---|---|
| 補遺第 36 集末：格林第二公式前提（二階偏導連續）、挖球 $\Omega - \Omega_\varepsilon$ 與 $S_\varepsilon$ 積分詳算 | [▶ 00:00](https://youtu.be/otOXm7rkxFU?t=0) | —（格林公式定解積分表現） |
| 警示：有限區 $\Omega$ 不可盲套全空間 Helmholtz 公式（邊界面積分不可丟） | [▶ 20:48](https://youtu.be/otOXm7rkxFU?t=1248) | §1.6、§3.1（邊界項對比） |
| 例題一（兩半無限接地平行金屬板＋絕緣帶）幾何與邊界條件；物理三大線性 PDE | [▶ 33:26](https://youtu.be/otOXm7rkxFU?t=2006) | §3.3.1 Example 3.3（pp. 130–131） |
| 對稱性降維（$z$ 平移不變）、選直角座標與分離變數猜解推導 | [▶ 44:05](https://youtu.be/otOXm7rkxFU?t=2645) | §3.3.1 Eqs. 3.20–3.23（pp. 131–132） |

---

## 1. 補遺與複習：以格林第二公式推導 Poisson／Laplace 方程定解的一般表達式

[▶ 00:00](https://youtu.be/otOXm7rkxFU?t=0)

### 1.1 格林公式的二階偏導連續前提與挖除奇異小球 $\Omega_\varepsilon$

- **補上前集遺漏的重要前提**（[▶ 01:03](https://youtu.be/otOXm7rkxFU?t=63)）：
  格林第二公式
  $$
  \iiint_{\Omega} \left[u\left(\nabla^2 v\right) - v\left(\nabla^2 u\right)\right] d^3r = \oiint_{\partial\Omega} \left(u\nabla v - v\nabla u\right)\cdot d\vec{A}
  $$
  成立的條件不僅要求 $u\left(\vec{r}\right), v\left(\vec{r}\right)$ 在 $\Omega$ 內至少二次可偏導，**其所有二階偏導數（包含 $\nabla^2 u, \nabla^2 v$）亦必須在積分區域內處處連續**。
- **為何套用時必須「挖球」？**（[▶ 02:05](https://youtu.be/otOXm7rkxFU?t=125)）：
  令 $u\left(\vec{r}\right) = \psi\left(\vec{r}\right)$（滿足 $\nabla^2\psi = h\left(\vec{r}\right)$），$v\left(\vec{r}\right) = -\dfrac{1}{4\pi\left|\vec{r} - \vec{r}'\right|}$（其中 $\vec{r}' \in \Omega$ 為任意固定點，記號與第 36 集一致）。
  由第一章三維 $\delta$ 函數（第 14 集）知：
  $$
  \nabla^2\left(-\frac{1}{4\pi\left|\vec{r} - \vec{r}'\right|}\right) = \delta^3\left(\vec{r} - \vec{r}'\right)
  $$
  在 $\vec{r} = \vec{r}'$ 這一點上，$\nabla^2 v$ 不連續（發散）！
  為讓格林第二公式嚴格適用，必須將 $\Omega$ 挖去以 $\vec{r}'$ 為球心、半徑 $\varepsilon \to 0^+$ 的正圓小球 $\Omega_\varepsilon$，改在區域 $\Omega - \Omega_\varepsilon$ 上套用格林第二公式（在此區域內處處 $\nabla^2 v = 0$）。
- **邊界與外法線方向**（[▶ 05:18](https://youtu.be/otOXm7rkxFU?t=318)）：
  $\Omega - \Omega_\varepsilon$ 的總邊界由外表面 $\partial\Omega$ 與內球面 $S_\varepsilon$（$S$ 取自 sphere）組成。因格林公式來自散度定理，面積元 $d\vec{A} = \vec{n}\,dA$ 中的單位法向量 $\vec{n}$ 恆指離積分區域 $\Omega - \Omega_\varepsilon$——因此在內球面 $S_\varepsilon$ 上，$\vec{n}$ **指向球心 $\vec{r}'$**！

### 1.2 詳解內球面 $S_\varepsilon$ 積分的三個負號與 $\varepsilon \to 0^+$ 極限

[▶ 07:26](https://youtu.be/otOXm7rkxFU?t=446)

套用後，在內球面 $S_\varepsilon$ 上出現兩項面積分（含 $-v\nabla u$ 與 $+u\nabla v$）：
$$
\oiint_{S_\varepsilon} \left[\frac{1}{4\pi\left|\vec{r} - \vec{r}'\right|}\nabla\psi\left(\vec{r}\right) - \psi\left(\vec{r}\right)\nabla\left(\frac{1}{4\pi\left|\vec{r} - \vec{r}'\right|}\right)\right]\cdot\vec{n}\,dA
$$
- **第一項**：當 $\varepsilon \to 0^+$ 時，$\frac{1}{\varepsilon}\cdot\left(\text{球面積 } 4\pi\varepsilon^2\right) \sim \varepsilon \to 0$（第 36 集已講清）。
- **第二項的完整推導（補遺重點）**（[▶ 08:27](https://youtu.be/otOXm7rkxFU?t=507)）：
  $$
  I_2 \equiv \lim_{\varepsilon \to 0^+} \left[-\frac{1}{4\pi}\oiint_{S_\varepsilon} \psi\left(\vec{r}\right)\,\vec{n}\cdot\nabla\left(\frac{1}{\left|\vec{r} - \vec{r}'\right|}\right) dA\right]
  $$
  1. **注意積分變數與極限意義**：$\vec{r}'$ 是固定球心，積分變數是走遍球面 $S_\varepsilon$ 的 $\vec{r}$。當半徑 $\varepsilon \to 0^+$ 時，整個球面 $S_\varepsilon$ 縮成只含球心 $\vec{r}'$ 一點，故 $\psi\left(\vec{r}\right) \to \psi\left(\vec{r}'\right)$。
  2. **三個負號化為一個負號**（[▶ 11:34](https://youtu.be/otOXm7rkxFU?t=694)）：
     - **負號 1**：式前原有的 $-\dfrac{1}{4\pi}$。
     - **負號 2**：令分離向量 $\vec{\mathscr{r}} \equiv \vec{r} - \vec{r}'$（以球心 $\vec{r}'$ 向外輻射的徑向向量，單位向量 $\vec{e}_{\mathscr{r}}$），對 $\vec{r}$ 取梯度得
       $$
       \nabla\left(\frac{1}{\left|\vec{r} - \vec{r}'\right|}\right) = -\frac{1}{\left|\vec{r} - \vec{r}'\right|^2}\vec{e}_{\mathscr{r}}
       $$
     - **負號 3**：在 $S_\varepsilon$ 每一點上，$\vec{e}_{\mathscr{r}}$ 徑向向外，而 $\Omega - \Omega_\varepsilon$ 的外法線 $\vec{n}$ 指向球心，兩者處處反向，故 $\vec{n}\cdot\vec{e}_{\mathscr{r}} = -1$。
     三個負號相乘留下一個負號！
  3. **球面積分消去 $\varepsilon^2$ 與 $4\pi$**（[▶ 13:40](https://youtu.be/otOXm7rkxFU?t=820)）：
     在 $S_\varepsilon$ 上 $\left|\vec{r} - \vec{r}'\right| = \varepsilon$，$dA = \varepsilon^2\,d\left(\cos\theta\right)d\phi$，角度積分得 $4\pi$：
     $$
     I_2 = \lim_{\varepsilon \to 0^+} \left[-\frac{1}{4\pi}\oiint_{S_\varepsilon} \psi\left(\vec{r}\right)\frac{1}{\varepsilon^2}\,\varepsilon^2\,d\left(\cos\theta\right)d\phi\right] = -\psi\left(\vec{r}'\right)
     $$

### 1.3 定解通式與 Laplace 方程（$h = 0$）的物理啟示

[▶ 15:47](https://youtu.be/otOXm7rkxFU?t=947)

將 $I_2 = -\psi\left(\vec{r}'\right)$ 移項，並將場點與源點的撇號對調回慣例（場點 $\vec{r}$、積分源點 $\vec{r}'$），即得 **Poisson 方程定解的一般表達式**：
$$
\psi\left(\vec{r}\right) = -\frac{1}{4\pi}\iiint_{\Omega} \frac{h\left(\vec{r}'\right)}{\left|\vec{r} - \vec{r}'\right|} d^3r' + \frac{1}{4\pi}\oiint_{\partial\Omega} \left[\frac{1}{\left|\vec{r} - \vec{r}'\right|}\frac{\partial\psi\left(\vec{r}'\right)}{\partial n'} - \psi\left(\vec{r}'\right)\frac{\partial}{\partial n'}\left(\frac{1}{\left|\vec{r} - \vec{r}'\right|}\right)\right] dA'
$$
- Dirichlet 邊界條件（$\psi$）與 Neumann 邊界條件（$\partial\psi/\partial n'$）皆透過 $\partial\Omega$ 面積分進入定解。
- **特例：Laplace 方程（$h \equiv 0$）**（[▶ 16:49](https://youtu.be/otOXm7rkxFU?t=1009)）：
  體積分消失，但仍留有兩項邊界面積分：
  $$
  \psi\left(\vec{r}\right) = \frac{1}{4\pi}\oiint_{\partial\Omega} \left[\frac{1}{\left|\vec{r} - \vec{r}'\right|}\frac{\partial\psi\left(\vec{r}'\right)}{\partial n'} - \psi\left(\vec{r}'\right)\frac{\partial}{\partial n'}\left(\frac{1}{\left|\vec{r} - \vec{r}'\right|}\right)\right] dA'
  $$
  **物理意義**：即使感興趣的區域 $\Omega$ 內部處處無電荷（$\rho = 0$），只要邊界 $\partial\Omega$ 上有電勢或電荷，區域內部依然有非零的靜電勢 $V\left(\vec{r}\right)$ 與靜電場 $\vec{E} = -\nabla V$！

---

## 2. 重要警示：為何不可在有限區域盲套全空間 Helmholtz 定理？

[▶ 20:48](https://youtu.be/otOXm7rkxFU?t=1248)

- **常見迷思**：在第三章的 Laplace 問題中，$\Omega$ 內處處 $\rho = 0$，於是 $\nabla\cdot\vec{E} = 0$ 且 $\nabla\times\vec{E} = \vec{0}$。若盲目代入全空間 Helmholtz 定理公式（見第 15 集），會得出 $\vec{E} = \vec{0}$——那第三章幹嘛還要解七個例題？
- **癥結所在**（[▶ 25:39](https://youtu.be/otOXm7rkxFU?t=1539)）：
  - 全空間 Helmholtz 定理的最終公式之所以只剩散度與旋度的體積分，是因為在推導倒數第二、三步時，把**兩個邊界面積分**送到無窮遠並利用衰減條件消掉了。
  - 然而接下來幾乎所有例題的區域 $\Omega$ 都是**有限或半無限區域**，邊界 $\partial\Omega$ 不在無窮遠，那兩個邊界面積分**不會消失**（完全呼應 1.3 節 Laplace 方程中殘留的兩項 $\partial\Omega$ 邊界積分）！邊界上的電荷透過表面項在無電荷的 $\Omega$ 內建立非零靜電場。

---

## 3. 分離變數法導論與例題一（Griffiths Example 3.3）建模

### 3.1 物理三大線性偏微分方程與分離變數法簡介

[▶ 39:21](https://youtu.be/otOXm7rkxFU?t=2361)

`【口頭】` 物理學最常遇到的三大類線性偏微分方程（銜接物理數學二）：

| 類別 | 方程 | 是否含時間 $\partial/\partial t$ | 物理屬性 |
|---|---|---|---|
| 第一大類 | **Poisson 方程**（含特例 **Laplace 方程**） | 否 | **狀態方程**（描述某物理量的空間分布） |
| 第二大類 | **波動方程（wave equation）** | 是 | **運動方程** |
| 第三大類 | **擴散方程（diffusion equation）** | 是 | **運動方程** |

- 求解線性 PDE 的常用工具包括 Fourier 變換、Laplace 變換、格林函數法與**分離變數法（separation of variables）**；其中分離變數法最普遍好用，前提是方程具**變數可分離性**（拉普拉斯算符 $\nabla^2$ 在三維直角、球、圓柱座標系下皆可分離）。

### 3.2 例題一幾何設定、對稱性降維與座標系選擇

[▶ 33:26](https://youtu.be/otOXm7rkxFU?t=2006)、[▶ 44:05](https://youtu.be/otOXm7rkxFU?t=2645)

- **題目設定（Griffiths Example 3.3, pp. 131–132）**：
  - 兩塊相互平行、皆已接地的**半無限**金屬板平行於 $xz$ 平面：下板位於 $y = 0$，上板位於 $y = a$。
  - 左端 $x = 0$ 處有一條沿 $z$ 方向全無限延伸的**絕緣帶狀板**（把兩金屬板在 $x=0$ 處隔開；兩金屬板各自接地、透過地球同為 $V=0$），其上給定已知靜電勢分布 $V_0\left(y\right)$。
  - 感興趣的無電荷空間區域 $\Omega$：
    $$
    \Omega = \left\{\left(x, y, z\right) \mid 0 < x < +\infty,\ 0 < y < a,\ -\infty < z < +\infty\right\}
    $$
  - 基本方程：$\nabla^2 V = 0$（處處無電荷）。
  - 互洽的 Dirichlet 邊界條件（兩金屬板達靜電平衡且接地，恆為常數 $0$）：
    1. $V\left(x, 0, z\right) = 0$
    2. $V\left(x, a, z\right) = 0$
    3. $V\left(0, y, z\right) = V_0\left(y\right)$
- **動手解題前的兩大鐵則**（[▶ 44:05](https://youtu.be/otOXm7rkxFU?t=2645)）：
  1. **優先善用對稱性降維**：整個區域與邊界條件沿 $z$ 方向完全**平移不變（translational invariance）**，故 $V$ 與 $z$ 無關：$V\left(x, y, z\right) = V\left(x, y\right)$（物理上是三維問題，數學上直接簡化為二維！）。
  2. **尊重 $\Omega$ 的幾何形狀選座標系**：$\Omega$ 是半無限矩形體，故選用二維**直角座標系 $\left(x, y\right)$** 表達拉普拉斯算符：
     $$
     \frac{\partial^2 V}{\partial x^2} + \frac{\partial^2 V}{\partial y^2} = 0
     $$
     邊界條件同步簡化為 $V\left(x, 0\right) = 0$、$V\left(x, a\right) = 0$、$V\left(0, y\right) = V_0\left(y\right)$。

### 3.3 代入變數分離猜解 $V\left(x,y\right) = X\left(x\right)Y\left(y\right)$

[▶ 50:50](https://youtu.be/otOXm7rkxFU?t=3050)

- **變數分離猜解（ansatz）**：嘗試將未知函數寫成單變數函數的乘積：
  $$
  V\left(x, y\right) = X\left(x\right) Y\left(y\right)
  $$
- **代回二維 Laplace 方程**：
  $\dfrac{\partial^2}{\partial x^2}$ 只作用於 $X\left(x\right)$、$\dfrac{\partial^2}{\partial y^2}$ 只作用於 $Y\left(y\right)$，偏導數立即降格為常導數：
  $$
  Y\left(y\right)\frac{d^2 X\left(x\right)}{dx^2} + X\left(x\right)\frac{d^2 Y\left(y\right)}{dy^2} = 0
  $$
- **兩側同除以 $X\left(x\right)Y\left(y\right)$**：
  $$
  \frac{1}{X\left(x\right)}\frac{d^2 X\left(x\right)}{dx^2} + \frac{1}{Y\left(y\right)}\frac{d^2 Y\left(y\right)}{dy^2} = 0
  $$
  第一項只依賴 $x$、第二項只依賴 $y$，成功達成**變數分離**！
- 【口頭】如何知道一個 PDE 能否變數分離？一靠經驗（後見之明），二靠**嘗試錯誤（trial and error）**——直接代入乘積猜解檢驗是否能徹底分離變數即可。下節續解此方程！

---

## 4. 一頁速查表

| 項目 | 公式 / 結論 | 備註 |
|---|---|---|
| 格林第二公式前提 | $u, v$ 須二次可偏導且**所有二階偏導皆連續** | 套用 $\frac{1}{4\pi\left|\vec{r}-\vec{r}'\right|}$ 時須挖除小球 $\Omega_\varepsilon$ |
| 內球面 $S_\varepsilon$ 積分極限 | $-\frac{1}{4\pi}\oiint_{S_\varepsilon}\psi\nabla\left(\frac{1}{\mathscr{r}}\right)\cdot\vec{n}\,dA \xrightarrow{\varepsilon\to 0^+} -\psi\left(\vec{r}'\right)$ | 式前負號、梯度負號、$\vec{n}\cdot\vec{e}_{\mathscr{r}}=-1$ 三負得一負 |
| Poisson 定解積分通式 | $\psi\left(\vec{r}\right) = -\frac{1}{4\pi}\iiint_\Omega\frac{h\left(\vec{r}'\right)}{\mathscr{r}}d^3r' + \frac{1}{4\pi}\oiint_{\partial\Omega}\left[\frac{1}{\mathscr{r}}\frac{\partial\psi}{\partial n'} - \psi\frac{\partial}{\partial n'}\left(\frac{1}{\mathscr{r}}\right)\right]dA'$ | $h=0$（Laplace）時由邊界面積分決定場 |
| 有限區 Helmholtz 警示 | $\Omega$ 非全空間時，Helmholtz 定理的兩個邊界面積分不可丟 | $\rho=0$ 不代表 $\vec{E}=\vec{0}$ |
| 分離變數兩大鐵則 | ① 先用對稱性降維（$z$ 平移不變 $\to$ 2D）；② 依 $\Omega$ 幾何選座標系（矩形 $\to$ 直角座標） | 例題一：$\frac{1}{X}\frac{d^2 X}{dx^2} + \frac{1}{Y}\frac{d^2 Y}{dy^2} = 0$ |

---

## 5. 與後續集數的連結

- **例題一續解（第 38 集）**：下節將直接從 $\frac{1}{X}\frac{d^2 X}{dx^2} + \frac{1}{Y}\frac{d^2 Y}{dy^2} = 0$ 出發，論證兩項必為互為相反數的分離常數 $\pm k^2$，篩選符合 $x\to+\infty$ 與 $y=0, a$ 邊界條件的本徵函數，並以線性疊加＋正交性（Fourier 技巧）求出完整級數解。
- **例題二至七（第 39–44 集）**：將依序推廣至直角座標進階例題、球座標系變數分離與勒讓得多項式（Legendre polynomials）。
