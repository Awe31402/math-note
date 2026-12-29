---
course: 理論力學（二）（中興大學物理系，林立）
episode: 62
lecture: 5-3（二粒子打靶彈性碰撞，續）
date: —
video: https://youtu.be/bC5hsr2tedw
notes: 課本 `Thornton & Marion` Ch. 9 §9.6 (pp. 347–352)
---

# 第 62 集 · 5-3：二粒子打靶彈性碰撞（續） [▶ 影片](https://youtu.be/bC5hsr2tedw)

← 上一集：[61](61-graphical-analysis-of-elastic-collisions.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[63](63-elastic-collision-energy-relations.md) →

> **課程**：理論力學（二）（Classical Mechanics II），國立中興大學物理系 — 第 62 集
> **講者**：林立教授
> **來源**：YouTube 錄影逐字稿（50:24，whisper large-v3-turbo）＋ 黑板影格核對 ＋ 課本 `Thornton & Marion`（5th ed.）§9.6, pp. 347–352
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「$\psi$」聽成「普系／普希／普C／PuC／PoC／2C／乎」、「$\psi_{\max}$」聽成「普希max／Pussimax」、「$\zeta$」聽成「Z／θ」、「$\tan\psi$」聽成「tanginpc／tangin plus c」、「$\frac{\pi}{2}$」聽成「二分之拍」、「靶」聽成「拔／把」、「打靶」聽成「達法／達把／打板」、「質心系」聽成「直行系」、「象限」聽成「向線／項線／上線」、「正實數」聽成「證實數／正式數」、「極大值」聽成「奇大值」、「彈性碰撞」聽成「彈性痛狀／彈形通裝」、「守恆」聽成「手橫」、「正交」聽成「正要」、「散射截面」聽成「散射界面」等。以下正文依黑板影格還原，不再逐處標註。

> 打靶彈性碰撞裡，實驗室系的散射角 $\psi$ 和質心系的散射角 $\theta$ 的關係是 $\tan\psi = \frac{\sin\theta}{\cos\theta + \frac{m_1}{m_2}}$。**子彈較輕**：一對一，可以反彈。**子彈較重**：二對一，$\psi$ 有最大值，不會反彈。**一樣重**：碰撞後兩個粒子的方向**互相垂直**。

---

## 目錄

- [0. 這堂課怎麼進行](#0-這堂課怎麼進行)
- [1. 情況二的最大散射角](#1-情況二的最大散射角)
- [2. 兩個散射角的代數關係](#2-兩個散射角的代數關係)
- [3. 從代數式看對應關係](#3-從代數式看對應關係)
  - [3.1 分兩步走](#31-分兩步走)
  - [3.2 情況一：子彈較輕](#32-情況一子彈較輕)
  - [3.3 情況二：子彈較重](#33-情況二子彈較重)
- [4. 情況三：一樣重](#4-情況三一樣重)
  - [4.1 圖解法](#41-圖解法)
  - [4.2 代數法](#42-代數法)
- [5. 一頁速查表](#5-一頁速查表)
- [6. 與後續集數的連結](#6-與後續集數的連結)

---

## 0. 這堂課怎麼進行

| 步驟 | 影片 | 對應課本（Thornton & Marion 5th ed.） |
|---|---|---|
| 情況二的 $\psi_{\max}$、二對一 | [▶ 00:00](https://youtu.be/bC5hsr2tedw?t=0) | Fig. 9-11 (b) (p. 348)、Example 9.6 (p. 352) |
| 推導 $\theta$ 和 $\psi$ 的關係 | [▶ 07:40](https://youtu.be/bC5hsr2tedw?t=460) | Eqs. (9.66)–(9.69) (pp. 349–350) |
| 用函數圖形分析 | [▶ 20:46](https://youtu.be/bC5hsr2tedw?t=1246) | 課本沒有 |
| $m_1 = m_2$，圖解法 | [▶ 38:55](https://youtu.be/bC5hsr2tedw?t=2335) | Eqs. (9.71)–(9.75) (pp. 350–351) |
| $m_1 = m_2$，代數法 | [▶ 46:29](https://youtu.be/bC5hsr2tedw?t=2789) | 課本沒有 |

> **符號**（同[第 60 集](60-two-particle-elastic-collision.md)）：有一撇 $'$ 是質心系。子彈的散射角：質心系是 $\theta$，實驗室系是 $\psi$。靶的散射角：質心系是 $\pi - \theta$，實驗室系是 $\zeta$。

---

## 1. 情況二的最大散射角

[▶ 00:00](https://youtu.be/bC5hsr2tedw?t=0)

**情況二**：$m_1 > m_2$，子彈比靶重。上一集的圖解法是：以質心為圓心，用 $\lvert\vec v_{1f}{}'\rvert$ 當半徑畫圓，再加上 $\vec V_{CM}$。現在 $\lvert\vec V_{CM}\rvert$ 比半徑長，所以 $\vec V_{CM}$ 的起點在**圓外**。

從圖上看到兩件事：

1. **$\psi$ 有最大值。** 當 $\vec v_{1f}$ 和圓**相切**時，$\psi$ 最大。$\psi_{\max} < \frac{\pi}{2}$，所以子彈**不可能反彈**。
2. **二對一。** 同一個 $\psi$ 方向的直線，會和圓交於兩點，也就是對應**兩個**不同的 $\theta$。

相切時，$\vec v_{1f}$ 和半徑 $\vec v_{1f}{}'$ 互相垂直。直角三角形的**斜邊**是 $\vec V_{CM}$，$\psi_{\max}$ 的**對邊**是 $\vec v_{1f}{}'$，所以：

$$
\boxed{\sin\psi_{\max} = \frac{\lvert\vec v_{1f}{}'\rvert}{\lvert\vec V_{CM}\rvert} = \frac{m_2}{m_1}}
$$

> **黑板更正**：黑板寫的是 $\psi_{\max} = \tan^{-1}\left(\frac{\lvert\vec v_{1f}{}'\rvert}{\lvert\vec V_{CM}\rvert}\right)$，老師口頭也說 Arctangent。但直角在切點，$\vec V_{CM}$ 是**斜邊**，不是鄰邊，所以應該是 $\sin^{-1}$。課本 Eqs. (9.76)–(9.77) (p. 352) 也是 $\psi_{\max} = \sin^{-1}\left(\frac{m_2}{m_1}\right)$。「$\psi_{\max}$ 比 $90°$ 小」的結論不受影響。老師在[第 64 集](64-elastic-collision-energy-relations-application.md#3-正負號怎麼選)的黑板上已改寫成 $\sin^{-1}$。

---

## 2. 兩個散射角的代數關係

[▶ 07:40](https://youtu.be/bC5hsr2tedw?t=460)

理論計算用 $\theta$ 比較方便，但實驗量到的是 $\psi$，所以需要兩者的關係式。

把 $\vec v_{1f} = \vec v_{1f}{}' + \vec V_{CM}$ 分成垂直和平行於入射方向的兩個分量：

$$
\begin{cases}
\lvert\vec v_{1f}\rvert\sin\psi = \lvert\vec v_{1f}{}'\rvert\sin\theta \\
\lvert\vec v_{1f}\rvert\cos\psi = \lvert\vec v_{1f}{}'\rvert\cos\theta + \lvert\vec V_{CM}\rvert
\end{cases}
$$

不管 $\theta$ 比 $\frac{\pi}{2}$ 大還是小，這兩式都成立。兩式相除：

$$
\tan\psi = \frac{\lvert\vec v_{1f}{}'\rvert\sin\theta}{\lvert\vec v_{1f}{}'\rvert\cos\theta + \lvert\vec V_{CM}\rvert} = \frac{\sin\theta}{\cos\theta + \frac{\lvert\vec V_{CM}\rvert}{\lvert\vec v_{1f}{}'\rvert}}
$$

再換掉分母裡的比值：

1. 打靶：$\lvert\vec V_{CM}\rvert = \lvert\vec v_{2i}{}'\rvert$。
2. 彈性：$\lvert\vec v_{1f}{}'\rvert = \lvert\vec v_{1i}{}'\rvert$。
3. 質心系裡，速率和質量成反比：$\frac{\lvert\vec v_{2i}{}'\rvert}{\lvert\vec v_{1i}{}'\rvert} = \frac{m_1}{m_2}$。

$$
\boxed{\tan\psi = \frac{\sin\theta}{\cos\theta + \frac{m_1}{m_2}}}
$$

對情況二，這兩個分量式一樣成立，所以得到**同一個公式**。

---

## 3. 從代數式看對應關係

### 3.1 分兩步走

[▶ 20:46](https://youtu.be/bC5hsr2tedw?t=1246)

圖解法一眼就能看出一對一或二對一，代數式卻不明顯。老師的做法是分成兩步：

$$
\theta \longrightarrow x \equiv \frac{\sin\theta}{\cos\theta + \frac{m_1}{m_2}} \longrightarrow \psi = \tan^{-1}x
$$

**第二步**對兩種情況都一樣。因為 $0 \le \psi \le \pi$，所以要這樣取值：

| $x$ | $\psi$ |
|---|---|
| 從 $0$ 增加到 $+\infty$ | 從 $0$ 增加到 $\frac{\pi}{2}$ |
| 從 $-\infty$ 增加到 $0$ | 從 $\frac{\pi}{2}$ 增加到 $\pi$ |

兩種情況的差別在**第一步**。

### 3.2 情況一：子彈較輕

[▶ 22:21](https://youtu.be/bC5hsr2tedw?t=1341)

$m_1 < m_2$，所以 $0 < \frac{m_1}{m_2} < 1$。當 $\theta$ 到了第二象限，分母會在某一點變成 **0**：

$$
\cos\theta = -\frac{m_1}{m_2}
$$

| $\theta$ | $x$ | $\psi$ |
|---|---|---|
| 從 $0$ 到 $\cos^{-1}\left(-\frac{m_1}{m_2}\right)$ | 從 $0$ 到 $+\infty$ | 從 $0$ 到 $\frac{\pi}{2}$ |
| 從 $\cos^{-1}\left(-\frac{m_1}{m_2}\right)$ 到 $\pi$ | 從 $-\infty$ 到 $0$ | 從 $\frac{\pi}{2}$ 到 $\pi$ |

$\theta$ 從 $0$ 走到 $\pi$，$\psi$ 也一路從 $0$ 增加到 $\pi$。所以是**一對一**，而且子彈可以反彈（$\psi > \frac{\pi}{2}$）。

### 3.3 情況二：子彈較重

[▶ 30:22](https://youtu.be/bC5hsr2tedw?t=1822)

$m_1 > m_2$，所以 $\frac{m_1}{m_2} > 1$，分母**永遠是正的**，不會發散。分子 $\sin\theta$ 先增加、再減少，所以：

- $x$ 從 $0$ 增加到最大值，再回到 $0$。
- $\psi$ 也從 $0$ 增加到 $\psi_{\max}$，再回到 $0$。
- $x$ 是有限的，所以 $\psi_{\max} < \frac{\pi}{2}$，**不會反彈**。
- 同一個 $x$ 對應**兩個** $\theta$，所以是**二對一**。只有 $\psi_{\max}$ 對應唯一的 $\theta$。

**習題**：$x$ 對 $\theta$ 的曲線不是左右對稱，最高點偏哪一邊？

> 以下**不是逐字稿內容**，是把 $x$ 對 $\theta$ 微分推論的：
> $$\frac{dx}{d\theta} = \frac{\cos\theta\left(\cos\theta + \frac{m_1}{m_2}\right) + \sin^2\theta}{\left(\cos\theta + \frac{m_1}{m_2}\right)^2} = \frac{1 + \frac{m_1}{m_2}\cos\theta}{\left(\cos\theta + \frac{m_1}{m_2}\right)^2} = 0 \quad\Longrightarrow\quad \cos\theta = -\frac{m_2}{m_1}$$
> $\cos\theta$ 是負的，所以 $\theta > \frac{\pi}{2}$，最高點偏**右邊**。代回去，$x_{\max} = \frac{m_2}{\sqrt{m_1^2 - m_2^2}}$，也就是 $\sin\psi_{\max} = \frac{m_2}{m_1}$，和第 1 節相同。

---

## 4. 情況三：一樣重

### 4.1 圖解法

[▶ 38:55](https://youtu.be/bC5hsr2tedw?t=2335)

$m_1 = m_2$ 時，這些長度全部相等：

$$
\lvert\vec V_{CM}\rvert = \lvert\vec v_{2i}{}'\rvert = \lvert\vec v_{1i}{}'\rvert = \lvert\vec v_{1f}{}'\rvert = \lvert\vec v_{2f}{}'\rvert = \text{圓的半徑}
$$

所以圖上有**兩個等腰三角形**：

1. $\vec V_{CM}$、$\vec v_{1f}{}'$、$\vec v_{1f}$：兩個底角都是 $\psi$，外角是 $\theta$，所以 $\theta = 2\psi$。
2. $\vec V_{CM}$、$\vec v_{2f}{}'$、$\vec v_{2f}$：兩個底角都是 $\zeta$，外角是 $\pi - \theta$，所以 $\pi - \theta = 2\zeta$。

$$
\psi = \frac{\theta}{2}, \qquad \zeta = \frac{\pi - \theta}{2} \quad\Longrightarrow\quad \boxed{\psi + \zeta = \frac{\pi}{2}}
$$

碰撞後，**子彈和靶的運動方向互相垂直**。

### 4.2 代數法

[▶ 46:29](https://youtu.be/bC5hsr2tedw?t=2789)

$m_1 = m_2$，把質量消掉：

$$
\begin{cases}
\vec v_{1i} + \vec v_{2i} = \vec v_{1f} + \vec v_{2f} & \text{(i) 動量守恆} \\
\lvert\vec v_{1i}\rvert^2 + \lvert\vec v_{2i}\rvert^2 = \lvert\vec v_{1f}\rvert^2 + \lvert\vec v_{2f}\rvert^2 & \text{(ii) 動能守恆}
\end{cases}
$$

(i) 的兩邊各自和自己取內積，再減去 (ii)，除以 2：

$$
\vec v_{1f}\cdot\vec v_{2f} = \vec v_{1i}\cdot\vec v_{2i}
$$

打靶時 $\vec v_{2i} = \vec 0$，所以：

$$
\boxed{\vec v_{1f}\cdot\vec v_{2f} = 0}
$$

內積是零，方向就互相垂直。

**三個條件都要有**：彈性、質量相等、**打靶**。

> 老師一開始說「不需要打靶也成立」，推到最後一步發現需要 $\vec v_{2i} = \vec 0$，當場更正：**必須是打靶**。

> 以下**不是逐字稿內容**，是依上面的內積式推論的：正面對撞（$\theta = \pi$）時，子彈停下來，$\vec v_{1f} = \vec 0$，靶以原來的速度飛出去。這時內積也是零，但子彈沒有方向，所以不能說「互相垂直」。

> 【課本補充】這個結果只在非相對論的情形成立 (p. 351 註腳)。另外，$m_1 \ll m_2$ 時，$\psi \approx \theta$，Eq. (9.70) (p. 350)。

---

## 5. 一頁速查表

| 概念 / 主題 | 核心公式或結論 | 關鍵推導 / 物理意義 |
|---|---|---|
| $\psi$ 和 $\theta$ 的關係 | $\tan\psi = \frac{\sin\theta}{\cos\theta + \frac{m_1}{m_2}}$ | 兩個分量式相除 |
| 情況一 $m_1 < m_2$ | 一對一，$0 \le \psi \le \pi$ | 分母會變成 0，可以反彈 |
| 情況二 $m_1 > m_2$ | 二對一，$0 \le \psi \le \psi_{\max}$ | 分母永遠是正的，不會反彈 |
| 最大散射角 | $\sin\psi_{\max} = \frac{m_2}{m_1}$ | $\vec v_{1f}$ 和圓相切，$\vec V_{CM}$ 是斜邊 |
| 情況三 $m_1 = m_2$ | $\psi = \frac{\theta}{2}$，$\zeta = \frac{\pi - \theta}{2}$ | 兩個等腰三角形 |
| 一樣重的打靶彈性碰撞 | $\psi + \zeta = \frac{\pi}{2}$ | $\vec v_{1f}\cdot\vec v_{2f} = \vec v_{1i}\cdot\vec v_{2i} = 0$ |

---

## 6. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| $\psi$ 和 $\theta$ 的關係 | 老師預告的散射截面、微分散射截面：在實驗室系和質心系之間轉換 |
| 二粒子打靶彈性碰撞 | [第 63 集（6-1）](63-elastic-collision-energy-relations.md)：二粒子打靶彈性碰撞之應用（動能公式推導） |

---

## 附：本集一句話總結

> **$\tan\psi = \frac{\sin\theta}{\cos\theta + \frac{m_1}{m_2}}$：子彈輕，可以反彈；子彈重，角度有上限；一樣重，碰完互相垂直。**

---

*筆記依據林立教授「理論力學（二）」5-3 錄影逐字稿（whisper large-v3-turbo，50:24）、黑板影格與 `Thornton & Marion`（5th ed.）§9.6 整理。*
