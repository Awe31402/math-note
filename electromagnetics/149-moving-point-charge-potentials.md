---
course: 電磁學（三）
episode: 149
lecture: 17-1 運動的點電荷的電磁勢
date: 2022-01-24
video: https://www.youtube.com/watch?v=g_XArdNDy4o
notes: 149-moving-point-charge-potentials.md
---

← 上一集（待補） ｜ [總目錄](PROGRESS.md) ｜ 下一集（待補） →

# 第 149 集：17-1 運動的點電荷的電磁勢

- **影片**：[中興大學物理系 電磁學(三)17-1運動的點電荷的電磁勢](https://www.youtube.com/watch?v=g_XArdNDy4o)（片長 `58:11`，上傳日期 `2022-01-24`）
- **講者**：中興大學物理系教授（依第 52 集 `28:20`、第 65 集 `55:00`、第 102 集 `16:06`、第 106 集 `35:25` 與第 112 集 `46:37` 字幕推定為林立教授，待確認，見第 1 集）
- **對應教材**：Griffiths, *Introduction to Electrodynamics*, 4th Ed., §10.3.1（pp. 451–455，李納－維謝爾推遲勢 Liénard–Wiechert potentials，Eqs. 10.46）
- **主要內容**：剖析羅倫茲規範推遲積分因不同源點對應不同時刻而產生的幾何變形因子；比較點電荷輻射與偶極輻射的根本差異（僅剩單一長度尺度 $\mathscr{R}$，缺乏小參數，故須作精確計算）；利用三維 $\delta$ 函數之**雅可比行列式（Jacobian）**精確展開 $3\times 3$ 行列式（六項 $O\left(1/c^3\right)$ 與六項 $O\left(1/c^2\right)$ 全數對銷！），嚴謹導出任意運動點電荷的**李納－維謝爾純量勢 $\phi$ 與向量勢 $\vec{A}$**（$\vec{A} = \frac{\vec{v}\left(t_r\right)}{c^2}\phi$），並以微小體積元電荷雲的直觀圖示闡明分母因子 $\left(1 - \frac{\vec{e}_{\mathscr{R}}\cdot\vec{v}}{c}\right)^{-1}$ 的伸長／收縮物理意義。

> [!NOTE]
> **⚠️ 逐字稿缺字／板書靜默說明**：本集有多段抄寫 $3\times 3$ 雅可比矩陣與整理最終結果空檔出現 Whisper 靜默幻覺（如 `26:10–27:40`、`30:54–31:54`、`33:24–33:54`、`42:24–45:24`、`50:12–51:12` 之「中文字幕提供」「請不吝點讚訂閱」「以上で終わります」「謝謝觀看」等）。講者於各段均逐項核對（含 `39:31` 自糾展開 $O\left(1/c^2\right)$ 項正負號後與負項全數對銷，以及 `48:32` 補齊向量箭頭），推導鏈條與 Griffiths Eq. 10.46 完全一致。

---

## 一、推遲積分變形效應與點電荷輻射的計算特點

### 1.1 推遲積分為何不等於總電荷 $Q$？

[▶ 00:00](https://youtu.be/g_XArdNDy4o?t=0) 開場先對比庫侖規範的瞬時積分與羅倫茲規範的推遲積分：
- 若對同一時刻 $t$ 作空間積分，顯然 $\int \rho\left(\vec{r}', t\right)\,d^3r' = Q$；
- 但在羅倫茲規範中，被積函數是 $\rho\left(\vec{r}',\,t - \frac{\left|\vec{r}-\vec{r}'\right|}{c}\right)$，**不同的源點 $\vec{r}'$ 取的是不同時刻的電荷密度**！因此即使拿掉分母 $\left|\vec{r}-\vec{r}'\right|$，純粹積分 $\int \rho\left(\vec{r}', t'\right)\,d^3r'$ 也不會等於總電荷 $Q$，而是多出一個沿瞬時速度方向的**伸長或收縮（變形／扭曲）因子**。

### 1.2 點電荷輻射 vs. 電／磁偶極輻射

[▶ 12:35](https://youtu.be/g_XArdNDy4o?t=755) 重要觀念對照：
- **電偶極與磁偶極輻射**：具三個特徵長度（源線度 $s$ 或 $a$、單頻波長 $\lambda \sim c/\omega$、觀測距離 $r$），因此在遠區有現成小參數，可在計算中途一路做泰勒展開、隨手丟棄高階項；
- **任意運動的點電荷**：既無空間尺度（體積為零），也未必作單頻振盪（可等速或任意加速運動），**三個特徵長度只剩下相對距離 $\mathscr{R}$ 一個**！找不到小參數可作中途泰勒展開，因此接下來必須全程進行**精確計算**（講者預告這是本課程推導最冗長的一段，需保持耐心）。

---

## 二、點電荷的推遲 $\delta$ 函數與三維雅可比行列式

### 2.1 唯一解 $\vec{r}'_0 = \vec{w}\left(t_r\right)$ 與三維 $\delta$ 函數變數變換

[▶ 04:39](https://youtu.be/g_XArdNDy4o?t=279)–[▶ 11:21](https://youtu.be/g_XArdNDy4o?t=681) 設帶電量 $q$ 之點電荷運動軌跡為已知函數 $\vec{w}\left(t\right)$，其體電荷密度為 $\rho\left(\vec{r}',t'\right) = q\,\delta^{(3)}\left(\vec{r}' - \vec{w}\left(t'\right)\right)$，代入羅倫茲規範推遲純量勢：

$$\phi\left(\vec{r},t\right) = \frac{q}{4\pi\varepsilon_0}\int \frac{\delta^{(3)}\left(\vec{r}' - \vec{w}\left(t'\right)\right)}{\left|\vec{r} - \vec{r}'\right|}\,d^3r', \qquad t' \equiv t - \frac{\left|\vec{r} - \vec{r}'\right|}{c}$$

- **千萬不可誤認 $\vec{w}\left(t'\right)$ 為常向量！** 因為 $t'$ 含有 $\vec{r}'$，故 $\vec{F}\left(\vec{r}'\right) \equiv \vec{r}' - \vec{w}\left(t'\right)$ 是 $\vec{r}'$ 的複雜函數。
- 承第 148 集（以反證法與擴張光球圖解法證明）：$\vec{F}\left(\vec{r}'\right) = \vec{0}$ 在任意 $\left(\vec{r}, t\right)$ 下**必定存在唯一解** $\vec{r}'_0 = \vec{w}\left(t_r\right)$，其中**推遲時刻** $t_r$ 唯一滿足（通常是高度非線性甚至超越的）方程式：
  $$t_r = t - \frac{\left|\vec{r} - \vec{w}\left(t_r\right)\right|}{c}$$
- 類比一維 $\delta$ 函數性質 $\delta\left(f\left(x\right)\right) = \dfrac{\delta\left(x - x_0\right)}{\left|f'\left(x_0\right)\right|}$，三維 $\delta$ 函數在唯一零點 $\vec{r}'_0 = \vec{w}\left(t_r\right)$ 處須除以 $3\times 3$ **雅可比行列式**（Jacobian determinant）的絕對值：
  $$\delta^{(3)}\left(\vec{r}' - \vec{w}\left(t'\right)\right) = \frac{1}{\left|\det\left(\dfrac{\partial F_i}{\partial x'_j}\right)\right|_{t'=t_r}}\,\delta^{(3)}\left(\vec{r}' - \vec{w}\left(t_r\right)\right)$$

（`17:46` 講者嚴格區分記號：積分完成前使用變數 $t' = t - \frac{\left|\vec{r}-\vec{r}'\right|}{c}$，積分完成後在唯一解 $\vec{r}' = \vec{w}\left(t_r\right)$ 取值才寫作 $t_r$。）

### 2.2 精確計算 $3\times 3$ 雅可比矩陣與行列式

[▶ 19:21](https://youtu.be/g_XArdNDy4o?t=1161)–[▶ 29:36](https://youtu.be/g_XArdNDy4o?t=1776) 令 $\vec{F}\left(\vec{r}'\right) = \vec{r}' - \vec{w}\left(t'\right)$，先算 $\dfrac{\partial t'}{\partial x'_j}$：由 $\left|\vec{r} - \vec{r}'\right| = \sqrt{\left(x - x'\right)^2 + \left(y - y'\right)^2 + \left(z - z'\right)^2}$ 得

$$\frac{\partial t'}{\partial x'_j} = -\frac{1}{c}\frac{\partial}{\partial x'_j}\left|\vec{r} - \vec{r}'\right| = +\frac{1}{c}\frac{x_j - x'_j}{\left|\vec{r} - \vec{r}'\right|} = +\frac{1}{c}\left(\vec{e}_{\mathscr{R}}\right)_j$$

其中 $\vec{e}_{\mathscr{R}} = \dfrac{\vec{r} - \vec{r}'}{\left|\vec{r} - \vec{r}'\right|}$。套用連鎖律（記瞬時速度 $\vec{v}\left(t'\right) = \dfrac{d\vec{w}}{dt'}$）：
- **對角元素**（以 $i = j = 1$ 示範）：$\dfrac{\partial F_x}{\partial x'} = 1 - \dfrac{\partial w_x}{\partial t'}\dfrac{\partial t'}{\partial x'} = 1 - \dfrac{1}{c}v_x e_{\mathscr{R},x}$；
- **非對角元素**（以 $i = 1, j = 2$ 示範）：$\dfrac{\partial F_x}{\partial y'} = 0 - \dfrac{\partial w_x}{\partial t'}\dfrac{\partial t'}{\partial y'} = -\dfrac{1}{c}v_x e_{\mathscr{R},y}$。

合寫出完整 $3\times 3$ 雅可比行列式（於 $t' = t_r$ 取值，此時 $\vec{\mathscr{R}} = \vec{r} - \vec{w}\left(t_r\right)$）：

$$\det\left(\frac{\partial F_i}{\partial x'_j}\right) = \begin{vmatrix} 1 - \dfrac{v_x e_{\mathscr{R},x}}{c} & -\dfrac{v_x e_{\mathscr{R},y}}{c} & -\dfrac{v_x e_{\mathscr{R},z}}{c} \\ -\dfrac{v_y e_{\mathscr{R},x}}{c} & 1 - \dfrac{v_y e_{\mathscr{R},y}}{c} & -\dfrac{v_y e_{\mathscr{R},z}}{c} \\ -\dfrac{v_z e_{\mathscr{R},x}}{c} & -\dfrac{v_z e_{\mathscr{R},y}}{c} & 1 - \dfrac{v_z e_{\mathscr{R},z}}{c} \end{vmatrix}$$

[▶ 32:24](https://youtu.be/g_XArdNDy4o?t=1944)–[▶ 41:31](https://youtu.be/g_XArdNDy4o?t=2491) 將三階行列式六項完全展開（`39:31` 講者自糾一處 $O\left(1/c^2\right)$ 展開筆誤）：
- 6 個 $O\left(1/c^3\right)$ 項（3 正 3 負）**完全對銷為零**；
- 6 個 $O\left(1/c^2\right)$ 項（3 正 3 負）**完全對銷為零**；
- 最終僅存 $1$ 與三個一次項之和：

$$\det\left(\frac{\partial F_i}{\partial x'_j}\right)\Big|_{t'=t_r} = 1 - \frac{1}{c}\left(v_x e_{\mathscr{R},x} + v_y e_{\mathscr{R},y} + v_z e_{\mathscr{R},z}\right) = 1 - \frac{\vec{e}_{\mathscr{R}}\cdot\vec{v}\left(t_r\right)}{c}$$

由於點電荷恆作次光速運動（$\left|\vec{v}\right| < c$），此行列式恆為**嚴格正實數**（絕不為零），絕對值可直接拿掉。

---

## 三、李納－維謝爾電磁勢與伸長／收縮因子的物理圖像

### 3.1 運動點電荷的純量勢 $\phi$ 與向量勢 $\vec{A}$

[▶ 45:54](https://youtu.be/g_XArdNDy4o?t=2754) 代入完成 $\delta^{(3)}\left(\vec{r}' - \vec{w}\left(t_r\right)\right)$ 體積分；對向量勢 $\vec{A}$，因 $\vec{J}\left(\vec{r}',t'\right) = \rho\left(\vec{r}',t'\right)\vec{v}\left(t'\right)$，完全比照辦理即得羅倫茲規範下的**李納－維謝爾勢**（Liénard–Wiechert potentials，Griffiths Eqs. 10.46）：

$$\phi\left(\vec{r},t\right) = \frac{q}{4\pi\varepsilon_0}\frac{1}{\left(1 - \dfrac{\vec{e}_{\mathscr{R}}\cdot\vec{v}\left(t_r\right)}{c}\right)\mathscr{R}}, \qquad \vec{A}\left(\vec{r},t\right) = \frac{\mu_0 q}{4\pi}\frac{\vec{v}\left(t_r\right)}{\left(1 - \dfrac{\vec{e}_{\mathscr{R}}\cdot\vec{v}\left(t_r\right)}{c}\right)\mathscr{R}} = \frac{\vec{v}\left(t_r\right)}{c^2}\phi\left(\vec{r},t\right)$$

其中所有源端量皆於**推遲時刻 $t_r$** 取值：

$$\vec{\mathscr{R}} = \vec{r} - \vec{w}\left(t_r\right), \qquad \mathscr{R} = \left|\vec{\mathscr{R}}\right|, \qquad \vec{e}_{\mathscr{R}} = \frac{\vec{\mathscr{R}}}{\mathscr{R}}, \qquad t_r = t - \frac{\mathscr{R}}{c}$$

### 3.2 變形因子 $\left(1 - \frac{\vec{e}_{\mathscr{R}}\cdot\vec{v}}{c}\right)^{-1}$ 的直觀幾何詮釋

[▶ 51:42](https://youtu.be/g_XArdNDy4o?t=3102)–[▶ 57:01](https://youtu.be/g_XArdNDy4o?t=3421) 把點電荷想像成一小團具微小體積的電荷雲，在 $t_r$ 瞬間以速度 $\vec{v}$ 運動，觀測者在 $t$ 時刻於場點 $\vec{r}$ 同時收到來自該電荷雲頭端與尾端的電磁訊號：
- **當點電荷朝向場點逼近**（$\vec{v}$ 與 $\vec{e}_{\mathscr{R}}$ 夾銳角，$\vec{e}_{\mathscr{R}}\cdot\vec{v} > 0$）：較遠的尾端必須在更早時刻發出訊號，才能與較近的頭端訊號在 $t$ 時刻同時抵達場點；在這段時間差內頭端又往前跑了一小段，故觀測者「看到」的表觀電荷長度沿 $\vec{v}$ 方向**伸長**，因子 $\left(1 - \frac{\vec{e}_{\mathscr{R}}\cdot\vec{v}}{c}\right)^{-1} > 1$（勢增強）。
- **當點電荷背離場點遠去**（$\vec{v}$ 與 $\vec{e}_{\mathscr{R}}$ 夾鈍角，$\vec{e}_{\mathscr{R}}\cdot\vec{v} < 0$）：同理表觀電荷長度沿 $\vec{v}$ 方向**收縮**，因子 $\left(1 - \frac{\vec{e}_{\mathscr{R}}\cdot\vec{v}}{c}\right)^{-1} < 1$（勢減弱）。

---

## 四、本集重點總整理

| 主題 | 公式與重點 |
| :--- | :--- |
| 推遲時刻方程式 | $t_r = t - \dfrac{\left|\vec{r} - \vec{w}\left(t_r\right)\right|}{c}$（唯一解 $\vec{r}'_0 = \vec{w}\left(t_r\right)$） |
| $3\times 3$ 雅可比行列式 | $\det\left(\delta_{ij} - \dfrac{v_i e_{\mathscr{R},j}}{c}\right) = 1 - \dfrac{\vec{e}_{\mathscr{R}}\cdot\vec{v}\left(t_r\right)}{c} > 0$（所有 $1/c^2, 1/c^3$ 項精確對銷） |
| 李納－維謝爾勢 | $\phi\left(\vec{r},t\right) = \dfrac{q}{4\pi\varepsilon_0}\dfrac{1}{\left(1 - \frac{\vec{e}_{\mathscr{R}}\cdot\vec{v}}{c}\right)\mathscr{R}}$，$\vec{A}\left(\vec{r},t\right) = \dfrac{\vec{v}\left(t_r\right)}{c^2}\phi\left(\vec{r},t\right)$ |
| 幾何變形效應 | 逼近（銳角）表觀伸長、因子 $> 1$；遠離（鈍角）表觀收縮、因子 $< 1$ |

---

## 五、待確認事項

無（本集所有雅可比行列式展開、符號與物理詮釋均與逐字稿及 Griffiths §10.3.1 Eq. 10.46 完全一致；待第 148 與 150 集完稿後將補齊前後集導覽列連結）。

---

← 上一集（待補） ｜ [總目錄](PROGRESS.md) ｜ 下一集（待補） →
