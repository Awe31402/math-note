---
course: 理論力學（一）（中興大學物理系，林立）
episode: 16
lecture: 5-3（補充說明與三個習題）
date: —
video: https://youtu.be/M0YEEg5UCdk
notes: 課本 `Thornton & Marion` Ch. 2 Problems 2-2, 2-13, 2-53 (pp. 90–92, 97)
---

# 第 16 集 · 5-3：補充說明與三個習題 [▶ 影片](https://youtu.be/M0YEEg5UCdk)

← 上一集：[15](15-systems-of-particles-internal-ke-and-angular-momentum.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[17](17-damped-harmonic-oscillator-natural-oscillations.md) →

> **課程**：理論力學（一）（Classical Mechanics I），國立中興大學物理系 — 第 16 集
> **講者**：林立教授
> **來源**：YouTube 錄影逐字稿（46:12，whisper large-v3-turbo）＋ 黑板影格核對 ＋ 課本 `Thornton & Marion`（5th ed.）Ch. 2 Problems, pp. 90–92, 97
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「點粒子系統」聽成「貶利子系統／典歷史系統」、「質心系」聽成「執行器／直清系／直行系／執心系」、「慣性系」聽成「冠性系／慣性器」、「時變率」聽成「識變率」、「剛體的體坐標系」聽成「鋼體的體做標系」、「引力」聽成「隱蔽」、「重力加速度」聽成「中力加速度」、「均勻、函數」聽成「均勻、凡數／含度／含數」、「常數」聽成「常駐／長度／負加場」、「互為反運算」聽成「互微散運算／互違反運算」、「取巧」聽成「取少」、「偏積分」聽成「偏G分」、「阻滯力」聽成「組制力／組宁」、「連鎖律」聽成「點鎖率」、「$\text{Tan}^{-1}$」聽成「Aptension／arch tangent」、「$\frac{\pi}{2}$」聽成「2分之拍」、「球坐標系」聽成「球墮表形」、「鉛直」聽成「牽直」等。09:55–11:36、14:09–15:55、21:54–22:24、28:12–30:53 是寫黑板的空檔，字幕為雜訊，略過。以下正文依黑板影格還原，不再逐處標註。

> 前半段補充兩件事：上一集推導內動能、內角動量時的時間微分，在質心系和慣性系取都一樣；以及重心的定義，引力場均勻時重心就是質心。後半段解三個第二章的習題：**2-53(a)** 由保守力找勢能（兩種方法）、**2-13** 在阻滯力下能跑多遠、**2-2** 被限制在球面上運動的質點。

---

## 目錄

- [0. 這堂課怎麼進行](#0-這堂課怎麼進行)
- [1. 補充一：在哪個參考系取時間微分](#1-補充一在哪個參考系取時間微分)
- [2. 補充二：重心](#2-補充二重心)
- [3. 習題 2-53(a)：由保守力找勢能](#3-習題-2-53a由保守力找勢能)
  - [3.1 方法一：線積分，自己挑路徑](#31-方法一線積分自己挑路徑)
  - [3.2 方法二：解三個偏微分方程](#32-方法二解三個偏微分方程)
- [4. 習題 2-13：阻滯力下的位移](#4-習題-2-13阻滯力下的位移)
  - [4.1 比較辛苦的路](#41-比較辛苦的路)
  - [4.2 比較聰明的路](#42-比較聰明的路)
- [5. 習題 2-2：限制在球面上的運動](#5-習題-2-2限制在球面上的運動)
- [6. 一頁速查表](#6-一頁速查表)
- [7. 與後續集數的連結](#7-與後續集數的連結)

---

## 0. 這堂課怎麼進行

| 步驟 | 影片 | 對應課本（Thornton & Marion 5th ed.） |
|---|---|---|
| 補充一：質心系的時間微分 | [▶ 00:00](https://youtu.be/M0YEEg5UCdk?t=0) | 第 10 章的內容，理論力學（二）才會講 |
| 補充二：重心 | [▶ 05:07](https://youtu.be/M0YEEg5UCdk?t=307) | 【口頭】 |
| 習題 2-53(a) | [▶ 07:10](https://youtu.be/M0YEEg5UCdk?t=430) | Problem 2-53 (p. 97) |
| 習題 2-13 | [▶ 30:53](https://youtu.be/M0YEEg5UCdk?t=1853) | Problem 2-13 (pp. 91–92) |
| 習題 2-2 | [▶ 38:04](https://youtu.be/M0YEEg5UCdk?t=2284) | Problem 2-2 (p. 90) |

---

## 1. 補充一：在哪個參考系取時間微分

[▶ 00:00](https://youtu.be/M0YEEg5UCdk?t=0)

【口頭】這段是講給已經看過理論力學（二）影片的人聽的，初學者看不懂沒關係，可以先跳過。

推導內動能和內角動量的變化率時，用到了 $\dot{\vec{r}}_\alpha{}'$。它其實是**在質心系裡**取的時間微分 $\left(\frac{d\vec{r}_\alpha{}'}{dt}\right)_{\text{CM}}$。但可以證明，它等於在慣性系（下標 $f$，fixed）裡取的：

$$
\left(\frac{d\vec{r}_\alpha{}'}{dt}\right)_{\text{CM}} = \left(\frac{d\vec{r}_\alpha{}'}{dt}\right)_f
$$

原因是三種參考系的關係不同：

$$
\text{慣性系} \;\xleftrightarrow{\ \text{純平移}\ }\; \text{質心系} \;\xleftrightarrow{\ \text{純轉動}\ }\; \text{剛體的體坐標系（轉動參考系）}
$$

- **質心系**：原點在質心，跟著質心平移（可以有加速度），但**不轉動**。坐標軸方向不變，所以微分結果和慣性系一樣。
- **體坐標系**：原點也在質心，但**跟著剛體一起轉**，所以微分會多一項：

$$
\left(\frac{d\vec{r}_\alpha{}'}{dt}\right)_f = \left(\frac{d\vec{r}_\alpha{}'}{dt}\right)_{\text{rot}} + \vec{\omega}\times\vec{r}_\alpha{}'
$$

---

## 2. 補充二：重心

[▶ 05:07](https://youtu.be/M0YEEg5UCdk?t=307)

**重心（center of gravity, CG）**，大陸教科書稱「引力中心」。它的位置 $\vec{R}_{\text{CG}}$ 由下式定義：

$$
\vec{R}_{\text{CG}}\times M\vec{g}_{\text{CG}} \equiv \sum_\alpha\vec{r}_\alpha\times m_\alpha\vec{g}_\alpha
$$

$\vec{g}_\alpha$ 是第 $\alpha$ 個點粒子所在位置的重力加速度，$\vec{g}_{\text{CG}}$ 是重心所在位置的重力加速度。要加下標，是因為一般情況下引力場可能不均勻。

意思是：把全部重量集中在重心，產生的力矩和實際的總重力力矩一樣。

> **老師留的習題**：若引力場均勻，則 $\vec{R}_{\text{CG}} = \vec{R}_{\text{CM}}$。

所以在地表附近，引力場幾乎均勻，重心和質心一律看成同一點。

> 以下**不是逐字稿內容**，是依上面的定義推論的。均勻時每個 $\vec{g}_\alpha$ 都等於同一個 $\vec{g}$，可以提出來：
> $$
> \sum_\alpha\vec{r}_\alpha\times m_\alpha\vec{g} = \left(\sum_\alpha m_\alpha\vec{r}_\alpha\right)\times\vec{g} = \vec{R}_{\text{CM}}\times M\vec{g}
> $$
> 和定義比較，得到 $\left(\vec{R}_{\text{CG}} - \vec{R}_{\text{CM}}\right)\times\vec{g} = \vec{0}$。要求物體不管怎麼擺（$\vec{g}$ 相對於物體的方向任意）都成立，就得到 $\vec{R}_{\text{CG}} = \vec{R}_{\text{CM}}$。

---

## 3. 習題 2-53(a)：由保守力找勢能

[▶ 07:10](https://youtu.be/M0YEEg5UCdk?t=430)

> **題目**：$a, b, c$ 為常數，已知
> $$
> \vec{F} = \left(ayz + bx + c\right)\vec{e}_x + \left(axz + bz\right)\vec{e}_y + \left(axy + by\right)\vec{e}_z
> $$
> 判斷 $\vec{F}$ 是否為保守力。若是，找出它的勢能 $U\left(\vec{r}\right)$。

**先驗證是保守力**：檢查 $\vec{\nabla}\times\vec{F} = \vec{0}$。老師說很簡單，請學生自己算，並透露這題三個小題都是保守力。

> 以下**不是逐字稿內容**，是依旋度的定義補上的計算：
> $$
> \begin{aligned}
> \frac{\partial F_z}{\partial y} - \frac{\partial F_y}{\partial z} &= \left(ax + b\right) - \left(ax + b\right) = 0 \\
> \frac{\partial F_x}{\partial z} - \frac{\partial F_z}{\partial x} &= ay - ay = 0 \\
> \frac{\partial F_y}{\partial x} - \frac{\partial F_x}{\partial y} &= az - az = 0
> \end{aligned}
> $$

### 3.1 方法一：線積分，自己挑路徑

[▶ 08:11](https://youtu.be/M0YEEg5UCdk?t=491)

取原點為參考點：

$$
U\left(\vec{r}\right) = U\left(0\right) - \int_{0}^{\vec{r}} d\vec{r}'\cdot\vec{F}\left(\vec{r}'\right)
$$

$U\left(0\right)$ 可以任意選，所以勢能的絕對數值沒有物理意義。把內積寫開，有三個積分，分別對 $x'$、$y'$、$z'$。

**常見的錯誤**：對 $x'$ 積分時，直接把 $y'$ 和 $z'$ 當成常數。一般來說不行，因為沿著路徑走，$y'$ 和 $z'$ 也會跟著變。

**但這題可以合法地取巧**：已經知道 $\vec{F}$ 是保守力，積分和路徑無關，所以可以挑一條最好算的路徑，用三段直線接起來：

$$
\left(0, 0, 0\right) \to \left(x, 0, 0\right) \to \left(x, y, 0\right) \to \left(x, y, z\right)
$$

| 路段 | 變動的 | 固定的 | $-\int d\vec{r}'\cdot\vec{F}$ |
|---|---|---|---|
| 第一段 | $x'$ 從 $0$ 到 $x$ | $y' = 0$，$z' = 0$ | $-\int_0^x\left(bx' + c\right)dx' = -\frac{1}{2}bx^2 - cx$ |
| 第二段 | $y'$ 從 $0$ 到 $y$ | $x' = x$，$z' = 0$ | $0$ |
| 第三段 | $z'$ 從 $0$ 到 $z$ | $x' = x$，$y' = y$ | $-\int_0^z\left(axy + by\right)dz' = -axyz - byz$ |

加起來：

$$
\boxed{U\left(\vec{r}\right) = -\frac{1}{2}bx^2 - cx - axyz - byz + U\left(0\right)}
$$

### 3.2 方法二：解三個偏微分方程

[▶ 20:40](https://youtu.be/M0YEEg5UCdk?t=1240)

把 $\vec{F} = -\vec{\nabla}U$ 寫成三個分量：

$$
\frac{\partial U}{\partial x} = -ayz - bx - c, \qquad \frac{\partial U}{\partial y} = -axz - bz, \qquad \frac{\partial U}{\partial z} = -axy - by
$$

【口頭】微分的反運算是積分，那偏微分的反運算就叫「偏積分」。老師說這個名詞是他自己發明的。

**第一步，用第三式**。對 $z$ 偏積分，過程中 $x$、$y$ 暫時固定：

$$
U = -axyz - byz + h\left(x, y\right)
$$

積分「常數」$h$ 其實是 $x$ 和 $y$ 的函數。因為 $x$、$y$ 固定在不同的數值，$h$ 的值就可能不同。

**第二步，用第二式**。把上式對 $y$ 偏微分，再和第二式比較：

$$
-axz - bz + \frac{\partial h}{\partial y} = -axz - bz \;\Longrightarrow\; \frac{\partial h}{\partial y} = 0
$$

所以 $h$ 和 $y$ 無關，只是 $x$ 的函數，$h = h\left(x\right)$。

**第三步，用第一式**。對 $x$ 偏微分，再比較：

$$
-ayz + \frac{dh}{dx} = -ayz - bx - c \;\Longrightarrow\; h\left(x\right) = -\frac{1}{2}bx^2 - cx + \text{常數}
$$

代回去，答案和方法一完全相同。

---

## 4. 習題 2-13：阻滯力下的位移

[▶ 30:53](https://youtu.be/M0YEEg5UCdk?t=1853)

> **題目**：質量 $m$ 的質點受到阻滯力 $-mk\left(\dot{x}^3 + a^2\dot{x}\right)$，$k > 0$、$a > 0$ 為常數。證明不管初速多大，從 $t = 0$ 到 $t \to +\infty$，位移的大小都不會超過 $\dfrac{\pi}{2ka}$。

題目沒提重力，老師推測是水平方向的運動。運動方程：

$$
m\ddot{x} = -mk\left(\dot{x}^3 + a^2\dot{x}\right)
$$

### 4.1 比較辛苦的路

[▶ 32:24](https://youtu.be/M0YEEg5UCdk?t=1944)

直接把 $\ddot{x} = \frac{d\dot{x}}{dt}$ 分離變數，用部分分式拆開：

$$
\frac{d\dot{x}}{\dot{x}^3 + a^2\dot{x}} = \frac{1}{a^2}\left(\frac{1}{\dot{x}} - \frac{\dot{x}}{\dot{x}^2 + a^2}\right)d\dot{x} = -k\,dt
$$

兩邊積分，再取指數：

$$
\sqrt{\frac{1 + \dfrac{a^2}{\dot{x}\left(0\right)^2}}{1 + \dfrac{a^2}{\dot{x}\left(t\right)^2}}} = e^{-ka^2t}
$$

這條路有兩個麻煩：
- $\dot{x}\left(0\right)$ 在分母，只適用於 $\dot{x}\left(0\right) \ne 0$。老師請學生自己想 $\dot{x}\left(0\right) = 0$ 時怎麼辦。
- 還要解出 $\dot{x}\left(t\right)$，再積分一次才有位移，很辛苦。

> 以下**不是逐字稿內容**，是依運動方程推論的：若 $\dot{x}\left(0\right) = 0$，則阻滯力是零，加速度也是零，質點一直靜止。位移是零，結論自動成立。

### 4.2 比較聰明的路

[▶ 34:28](https://youtu.be/M0YEEg5UCdk?t=2068)

題目問的是位移，和時間無關。所以用連鎖律把 $t$ 換成 $x$：

$$
\ddot{x} = \frac{d\dot{x}}{dt} = \frac{dx}{dt}\frac{d\dot{x}}{dx} = \dot{x}\frac{d\dot{x}}{dx}
$$

代入運動方程，$m$ 和一個 $\dot{x}$ 消掉：

$$
\frac{d\dot{x}}{dx} = -k\left(\dot{x}^2 + a^2\right) \;\Longrightarrow\; \frac{d\dot{x}}{a^2 + \dot{x}^2} = -k\,dx
$$

從 $0$ 積到 $t$，左邊是反正切函數：

$$
\frac{1}{a}\left[\tan^{-1}\left(\frac{\dot{x}\left(t\right)}{a}\right) - \tan^{-1}\left(\frac{\dot{x}\left(0\right)}{a}\right)\right] = -k\left[x\left(t\right) - x\left(0\right)\right] = -k\,\Delta x\left(t\right)
$$

$\Delta x$ 可正可負，所以取絕對值：

$$
\left|\Delta x\left(t\right)\right| = \frac{1}{ka}\left|\tan^{-1}\left(\frac{\dot{x}\left(t\right)}{a}\right) - \tan^{-1}\left(\frac{\dot{x}\left(0\right)}{a}\right)\right| \le \frac{\pi}{2ka}
$$

證明完畢，而且對任何 $t$ 都成立。

> 以下**不是逐字稿內容**，是補上最後一個不等號的理由。單看反正切的範圍 $\left(-\frac{\pi}{2}, \frac{\pi}{2}\right)$，兩個相減最多可以接近 $\pi$，不是 $\frac{\pi}{2}$。能得到 $\frac{\pi}{2}$，是因為阻滯力只會讓質點變慢，不會讓它反向，$\dot{x}\left(t\right)$ 和 $\dot{x}\left(0\right)$ **同號**。兩個反正切值就都在 $\left[0, \frac{\pi}{2}\right)$ 內，或都在 $\left(-\frac{\pi}{2}, 0\right]$ 內，相差小於 $\frac{\pi}{2}$。

---

## 5. 習題 2-2：限制在球面上的運動

[▶ 38:04](https://youtu.be/M0YEEg5UCdk?t=2284)

> **題目**：質量 $m$ 的質點受到外力 $\vec{F}\left(\theta, \phi\right)$，被限制在半徑為 $R$ 的球面上運動，寫出它的運動方程。

時間不夠，老師只講了做法。

**想法**：相對於慣性系，$m\ddot{\vec{r}} = \vec{F}$，其中 $\vec{F}$ 是**總力**。只要算出左邊的 $m\ddot{\vec{r}}$，就知道 $\vec{F}$ 是什麼。課本沒有管有沒有重力，我們也不用管。

**第一步**：用球坐標。質點永遠在球面上，$\vec{r} = R\,\vec{e}_r$，$R$ 是常數，所以

$$
\dot{\vec{r}} = R\,\dot{\vec{e}}_r, \qquad \ddot{\vec{r}} = R\,\ddot{\vec{e}}_r
$$

**第二步**：把 $\vec{e}_r$ 用直角坐標的單位向量表示。由 $\frac{\partial\vec{r}}{\partial r} = h_r\vec{e}_r$，且 $h_r = 1$：

$$
\vec{e}_r = \sin\theta\cos\phi\,\vec{e}_x + \sin\theta\sin\phi\,\vec{e}_y + \cos\theta\,\vec{e}_z
$$

**第三步**：對時間微分。$\vec{e}_x, \vec{e}_y, \vec{e}_z$ 是常向量，只需要微分 $\theta$ 和 $\phi$：

$$
\begin{aligned}
\dot{\vec{e}}_r &= \dot{\theta}\left(\cos\theta\cos\phi\,\vec{e}_x + \cos\theta\sin\phi\,\vec{e}_y - \sin\theta\,\vec{e}_z\right) - \dot{\phi}\left(\sin\theta\sin\phi\,\vec{e}_x - \sin\theta\cos\phi\,\vec{e}_y\right) \\
&= \dot{\theta}\,\vec{e}_\theta + \dot{\phi}\sin\theta\,\vec{e}_\phi
\end{aligned}
$$

第一個括號剛好是 $\vec{e}_\theta$；第二個提出 $\sin\theta$ 之後剛好是 $\vec{e}_\phi$。

**第四步**：同樣的方法再微分一次，得到 $\ddot{\vec{e}}_r$，代入 $\vec{F} = mR\,\ddot{\vec{e}}_r$ 就完成了。這一步留給學生。

【口頭】算出來的 $\vec{F}$ 一定有一個沿著 $-\vec{e}_r$ 的分量，也就是**向心力**。沒有它，質點就不會乖乖留在球面上。

> 以下**不是逐字稿內容**，是依第四步算出的結果。用到 $\dot{\vec{e}}_\theta = -\dot{\theta}\,\vec{e}_r + \dot{\phi}\cos\theta\,\vec{e}_\phi$ 與 $\dot{\vec{e}}_\phi = -\dot{\phi}\sin\theta\,\vec{e}_r - \dot{\phi}\cos\theta\,\vec{e}_\theta$：
> $$
> \vec{F} = mR\left[-\left(\dot{\theta}^2 + \dot{\phi}^2\sin^2\theta\right)\vec{e}_r + \left(\ddot{\theta} - \dot{\phi}^2\sin\theta\cos\theta\right)\vec{e}_\theta + \left(\ddot{\phi}\sin\theta + 2\dot{\theta}\dot{\phi}\cos\theta\right)\vec{e}_\phi\right]
> $$
> $\vec{e}_r$ 的係數永遠不是正的，正好符合老師說的向心力。

---

## 6. 一頁速查表

| 概念 / 主題 | 核心公式或結論 | 關鍵推導 / 物理意義 |
|---|---|---|
| 質心系的時間微分 | $\left(\frac{d\vec{r}_\alpha{}'}{dt}\right)_{\text{CM}} = \left(\frac{d\vec{r}_\alpha{}'}{dt}\right)_f$ | 質心系只平移、不轉動 |
| 重心 | $\vec{R}_{\text{CG}}\times M\vec{g}_{\text{CG}} \equiv \sum_\alpha\vec{r}_\alpha\times m_\alpha\vec{g}_\alpha$ | 引力場均勻時和質心重合 |
| 由 $\vec{F}$ 找 $U$，方法一 | $U\left(\vec{r}\right) = U\left(0\right) - \int_0^{\vec{r}}d\vec{r}'\cdot\vec{F}$ | 先確認保守，再挑三段直線當路徑 |
| 由 $\vec{F}$ 找 $U$，方法二 | 解 $\frac{\partial U}{\partial x_i} = -F_i$ | 偏積分的「常數」是其他變數的函數 |
| 只問位移、不問時間 | $\ddot{x} = \dot{x}\frac{d\dot{x}}{dx}$ | 用連鎖律把 $t$ 換成 $x$ |
| 習題 2-13 | $\lvert\Delta x\rvert \le \frac{\pi}{2ka}$ | 反正切函數有上限，且速度不變號 |
| 球面上的運動 | $\vec{F} = mR\,\ddot{\vec{e}}_r$ | 一定有指向球心的分量 |
| $\vec{e}_r$ 的時間微分 | $\dot{\vec{e}}_r = \dot{\theta}\,\vec{e}_\theta + \dot{\phi}\sin\theta\,\vec{e}_\phi$ | 先換成直角坐標的單位向量再微分 |

---

## 7. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 慣性系、質心系、體坐標系的差別 | 理論力學（二）：轉動參考系與剛體運動 |
| 由勢能看平衡點附近的運動 | 第 17 集（6-1）：一維簡諧振子之自然振盪 |

---

## 附：本集一句話總結

> **要由保守力找勢能，可以挑好算的路徑做線積分，也可以一步步偏積分；題目只問位移時，用 $\ddot{x} = \dot{x}\frac{d\dot{x}}{dx}$ 把時間換掉，常常比硬解快得多。**

---

*筆記依據林立教授「理論力學（一）」5-3 錄影逐字稿（whisper large-v3-turbo，46:12）、黑板影格與 `Thornton & Marion`（5th ed.）Ch. 2 Problems 2-2, 2-13, 2-53 整理。*
