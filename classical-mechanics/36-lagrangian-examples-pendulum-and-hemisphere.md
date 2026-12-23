---
course: 理論力學（一）（中興大學物理系，林立）
episode: 36
lecture: 12-2（拉氏力學例題一二）
date: —
video: https://youtu.be/ITQNGBnAsRw
notes: 課本 `Thornton & Marion` Ch. 7 §§7.3, 7.5 (pp. 235–236, 248–254)
---

# 第 36 集 · 12-2：拉氏力學例題一二 [▶ 影片](https://youtu.be/ITQNGBnAsRw)

← 上一集：[35](35-analytical-vs-newtonian-mechanics.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[37](37-lagrangian-example-inverted-cone.md) →

> **課程**：理論力學（一）（Classical Mechanics I），國立中興大學物理系 — 第 36 集
> **講者**：林立教授
> **來源**：YouTube 錄影逐字稿（52:14，whisper large-v3-turbo）＋ 黑板影格核對 ＋ 課本 `Thornton & Marion`（5th ed.）§7.3 Example 7.2, pp. 235–236；§7.5 Example 7.10, pp. 248–254
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「慣性系」聽成「冠性系／冠軍系」、「動能」聽成「重能／困難度」、「位能（勢能）」聽成「適能／棄能」、「拉氏量」聽成「拉適量／拉施量／拉射量」、「拉氏力學」聽成「拉斯利學／拉斯力學」、「不定乘子」聽成「不定層次／固定層次／規定層次」、「$\tilde L$（L tilde）」聽成「L-Tweetle／L 推頭／L 推出」、「守恆量」聽成「手衡量／守門量／存量」、「單擺」聽成「單白／百層」、「擺繩」聽成「百神」、「張力」聽成「張立」、「鉛直」聽成「肩肥／先直／天直／牽直」、「簡諧振子」聽成「簡介陣子／減血震子」、「等時性」聽成「等實性」、「逐點」聽成「不同做」、「粒子」聽成「例子」、「自轉公轉」聽成「次轉攻准」、「$0^+$」聽成「零正／臨正」等。14:13–18:39、23:45–25:46、32:00–36:09、37:11–39:47、42:24–45:46、46:16–48:28 是寫黑板的空檔，字幕為雜訊，略過。以下正文依黑板影格還原，不再逐處標註。

> 這一集把拉氏力學變成一套**固定步驟**，再用兩題示範。重點是**不定乘子 $\lambda$ 有物理意義**：單擺的 $\lambda$ 對應繩子的**張力**，半圓軌道的 $\lambda$ 就是**正向力**。正向力變成零的地方，就是粒子脫離軌道的位置。

---

## 目錄

- [0. 這堂課怎麼進行](#0-這堂課怎麼進行)
- [1. 解題的五個步驟](#1-解題的五個步驟)
- [2. 例題一：單擺](#2-例題一單擺)
  - [2.1 方法一：求運動方程](#21-方法一求運動方程)
  - [2.2 方法二：求張力](#22-方法二求張力)
  - [2.3 不定乘子和張力的關係](#23-不定乘子和張力的關係)
- [3. 例題二：從半圓軌道滑落](#3-例題二從半圓軌道滑落)
  - [3.1 列式](#31-列式)
  - [3.2 用守恆量求解](#32-用守恆量求解)
  - [3.3 在哪裡脫離](#33-在哪裡脫離)
- [4. 一頁速查表](#4-一頁速查表)
- [5. 與後續集數的連結](#5-與後續集數的連結)

---

## 0. 這堂課怎麼進行

| 步驟 | 影片 | 對應課本（Thornton & Marion 5th ed.） |
|---|---|---|
| 解題步驟 | [▶ 00:00](https://youtu.be/ITQNGBnAsRw?t=0) | 【口頭】 |
| 例題一：單擺，方法一 | [▶ 08:52](https://youtu.be/ITQNGBnAsRw?t=532) | Example 7.2 (pp. 235–236) |
| 例題一：單擺，方法二 | [▶ 19:36](https://youtu.be/ITQNGBnAsRw?t=1176) | Eqs. (7.65)–(7.66) (pp. 249–250) |
| 例題二：半圓軌道 | [▶ 36:09](https://youtu.be/ITQNGBnAsRw?t=2169) | Example 7.10 (pp. 252–254) |

---

## 1. 解題的五個步驟

[▶ 00:00](https://youtu.be/ITQNGBnAsRw?t=0)

| 步驟 | 做什麼 | 提醒 |
|---|---|---|
| ① | 選一個**慣性系** | 地表附近的小範圍問題，通常用地面 |
| ② | 選坐標系和原點，得到一組廣義坐標 | 尊重問題的**對稱性**：球對稱用球坐標，圓柱對稱用圓柱坐標 |
| ②½ | 有限制條件時，選方法一或方法二 | 見[第 32 集](32-undetermined-multipliers-and-constraints.md) |
| ③ | 寫下 $L = KE - U$ | 動能不能寫錯。沒把握就先用**直角坐標**寫，再轉換 |
| ③½ | 用方法二時，換成 $\tilde L = L + \sum_k\lambda_kg_k$ | 每組限制條件配一組不定乘子 |
| ④ | 寫出 Euler–Lagrange 方程 | 非保守力放不進 $L$，等方程出來後，再加到「力」的那幾項 |
| ⑤ | 解方程 | 有**守恆量**就盡量用 |

【口頭】
- 拉氏力學的特色只到第 ④ 步。第 ⑤ 步和牛頓力學一樣，都是解二階常微分方程。
- **怎麼事先知道有守恆量？** 先看有沒有**對稱性**。守恆量通常伴隨著對稱性出現。

---

## 2. 例題一：單擺

### 2.1 方法一：求運動方程

[▶ 08:52](https://youtu.be/ITQNGBnAsRw?t=532)

**設定**：擺長 $l$ 固定，擺錘質量 $m$，忽略空氣阻力、摩擦和擺繩質量。原點在支點，$x$ 軸水平向右，$y$ 軸**鉛直向下**，$\theta$ 是擺繩和鉛直線的夾角。

擺長固定，所以只要用 $\theta$ 一個坐標：

$$
KE = \frac{1}{2}ml^2\dot\theta^2, \qquad U = -mgy = -mgl\cos\theta
$$

$$
L = KE - U = \frac{1}{2}ml^2\dot\theta^2 + mgl\cos\theta
$$

代入 $\frac{d}{dt}\frac{\partial L}{\partial\dot\theta} - \frac{\partial L}{\partial\theta} = 0$：

$$
ml^2\ddot\theta + mgl\sin\theta = 0 \quad\Longrightarrow\quad \boxed{\ddot\theta = -\frac{g}{l}\sin\theta}
$$

**小振幅**（$\sin\theta \approx \theta$）時是簡諧振盪：

$$
\ddot\theta \approx -\frac{g}{l}\theta, \qquad \omega = \sqrt{\frac{g}{l}}, \qquad \text{週期} = \frac{2\pi}{\omega} = 2\pi\sqrt{\frac{l}{g}}
$$

週期和振幅無關，這就是單擺的**等時性**。

### 2.2 方法二：求張力

[▶ 19:36](https://youtu.be/ITQNGBnAsRw?t=1176)

上面的做法看不到繩子的張力。想知道張力，就要用方法二：先把 $x$、$y$ 都當成變數，再加上限制條件

$$
g\left(x, y\right) = x^2 + y^2 - l^2 = 0
$$

它對**每一個時刻 $t$** 都要成立，所以是**一組**限制條件（見[第 33 集](33-how-many-constraints.md)），要配一組不定乘子 $\lambda\left(t\right)$。老師先說成「只有一個」，後來自己更正。

$$
\tilde L = L + \lambda\left(t\right)g = \frac{1}{2}m\left(\dot x^2 + \dot y^2\right) + mgy + \lambda\left(t\right)\left(x^2 + y^2 - l^2\right)
$$

對 $x$、$y$ 各寫一條 Euler–Lagrange 方程，再加上限制條件：

$$
\begin{cases}
m\ddot x = 2\lambda x \\
m\ddot y = mg + 2\lambda y \\
x^2 + y^2 = l^2
\end{cases}
$$

三個未知函數 $x\left(t\right)$、$y\left(t\right)$、$\lambda\left(t\right)$，三條方程式，剛好夠解。

### 2.3 不定乘子和張力的關係

[▶ 26:49](https://youtu.be/ITQNGBnAsRw?t=1609)

不用解，直接和牛頓第二定律比較。設張力大小是 $T$，方向沿著繩子指向支點，而 $\sin\theta = \frac{x}{l}$、$\cos\theta = \frac{y}{l}$：

$$
\begin{cases}
m\ddot x = -T\sin\theta = -T\dfrac{x}{l} \\
m\ddot y = mg - T\cos\theta = mg - T\dfrac{y}{l}
\end{cases}
$$

和 2.2 節的方程一項一項比：

$$
2\lambda = -\frac{T}{l} \quad\Longrightarrow\quad \boxed{\lambda = -\frac{T}{2l}}
$$

$\lambda$ 不剛好等於張力，但是和張力成正比。負號表示張力的方向和坐標軸的正向相反。

**為什麼多了 $2l$？** 因為限制條件寫成 $x^2 + y^2 - l^2 = 0$。老師留了練習：改寫成 $\sqrt{x^2 + y^2} - l = 0$ 再做一次。

> 以下**不是逐字稿內容**，是老師留的練習的解答。取 $g = \sqrt{x^2+y^2} - l$，則 $\dfrac{\partial g}{\partial x} = \dfrac{x}{l}$、$\dfrac{\partial g}{\partial y} = \dfrac{y}{l}$（已代入 $\sqrt{x^2+y^2} = l$），得到
> $$m\ddot x = \lambda\frac{x}{l}, \qquad m\ddot y = mg + \lambda\frac{y}{l}$$
> 比較後 $\lambda = -T$，大小**剛好就是張力**。

> 【課本補充】課本 Eq. (7.66) 給出一般規則：真正對應到限制力的是 $Q_j = \sum_k\lambda_k\dfrac{\partial f_k}{\partial q_j}$（課本的 $f_k$ 就是課堂的 $g_k$），叫做**廣義限制力**。限制條件的寫法不同，$\lambda$ 會變，但 $Q_j$ 不變。以單擺來說，兩種寫法都得到 $Q_x = -T\dfrac{x}{l}$。

---

## 3. 例題二：從半圓軌道滑落

### 3.1 列式

[▶ 36:09](https://youtu.be/ITQNGBnAsRw?t=2169)

**題目**：質量 $m$ 的粒子，從半徑 $R$ 的光滑半圓軌道**最高點**由靜止滑下。它在哪裡脫離軌道？

**想法**：脫離的瞬間，軌道給粒子的**正向力變成零**。要知道正向力，所以用方法二。

用平面極坐標，原點在圓心，$\theta$ 從鉛直向上量起。粒子到原點的距離先當作變數 $s$，再加上限制條件：

$$
KE = \frac{1}{2}m\left(\dot s^2 + s^2\dot\theta^2\right), \qquad U = mgs\cos\theta, \qquad g\left(s\right) = s - R = 0
$$

$$
\tilde L = \frac{1}{2}m\left(\dot s^2 + s^2\dot\theta^2\right) - mgs\cos\theta + \lambda\left(t\right)\left(s - R\right)
$$

對 $s$、$\theta$ 的方程，加上限制條件：

$$
\begin{cases}
ms\dot\theta^2 - mg\cos\theta - m\ddot s + \lambda = 0 & \left(1\right) \\
mgs\sin\theta - \dfrac{d}{dt}\left(ms^2\dot\theta\right) = 0 & \left(2\right) \\
s - R = 0 & \left(3\right)
\end{cases}
$$

（黑板把第 (2) 式的 $ms^2\dot\theta$ 誤寫成 $ms\dot\theta^2$，老師在[第 38 集](38-lagrangian-examples-cone-and-spherical-pendulum.md)開頭更正，這裡直接寫正確的式子。）

第 (3) 式最好用：$s = R$，所以 $\dot s = \ddot s = 0$。代入前兩式：

$$
\lambda = mg\cos\theta - mR\dot\theta^2, \qquad mR^2\ddot\theta = mgR\sin\theta
$$

【口頭】最高點是**不穩定平衡點**。嚴格來說，初速度如果真的是零，粒子不會滑下來，所以要給它一個向右的 $0^+$，計算時再把它當成零。

### 3.2 用守恆量求解

[▶ 48:28](https://youtu.be/ITQNGBnAsRw?t=2908)

第二式兩邊同乘 $\dot\theta$，兩邊都變成全微分：

$$
\frac{d}{dt}\left(\frac{1}{2}mR^2\dot\theta^2\right) = \frac{d}{dt}\left(-mgR\cos\theta\right)
$$

所以有一個守恆量，它就是**總能量**，等於初始值（$\theta = 0$、$\dot\theta = 0$）：

$$
\frac{1}{2}mR^2\dot\theta^2 + mgR\cos\theta = mgR \quad\Longrightarrow\quad mR\dot\theta^2 = 2mg\left(1 - \cos\theta\right)
$$

代回第一式：

$$
\lambda = mg\cos\theta - 2mg\left(1 - \cos\theta\right) \quad\Longrightarrow\quad \boxed{\lambda = 3mg\cos\theta - 2mg}
$$

### 3.3 在哪裡脫離

[▶ 50:32](https://youtu.be/ITQNGBnAsRw?t=3032)

**$\lambda$ 是什麼？** 還沒脫離時，粒子做圓周運動。向心力是重力的徑向分量，減去向外的正向力 $N$：

$$
mg\cos\theta - N = mR\dot\theta^2
$$

和 $\lambda = mg\cos\theta - mR\dot\theta^2$ 比較，得到 $\lambda = N$，就是**正向力**。

- 在最高點，$\theta = 0$，$\lambda = mg$。
- $\theta$ 越大，$\lambda$ 越小。
- $\lambda = 0$ 的時候，粒子脫離軌道：

$$
\boxed{\cos\theta = \frac{2}{3}, \qquad \theta \approx 48.2^\circ}
$$

（老師說到「$\lambda = 0$ 就是脫離的位置」，這個角度是把它代入上式算出來的，和質量、半徑都無關。）

> 【課本補充】這就是課本 Example 7.10 (pp. 252–254)，課本用 $r$、$a$ 表示課堂的 $s$、$R$。課本求 $\dot\theta^2$ 的寫法是 $\ddot\theta = \dot\theta\dfrac{d\dot\theta}{d\theta}$，再對 $\theta$ 積分，和同乘 $\dot\theta$ 是同一件事。

---

## 4. 一頁速查表

| 概念 / 主題 | 核心公式或結論 | 關鍵推導 / 物理意義 |
|---|---|---|
| 解題步驟 | 慣性系 → 坐標 → $L$ → 方程 → 求解 | 動能沒把握就先用直角坐標寫 |
| 單擺 | $\ddot\theta = -\frac{g}{l}\sin\theta$ | $L = \frac{1}{2}ml^2\dot\theta^2 + mgl\cos\theta$ |
| 小振幅週期 | $2\pi\sqrt{\frac{l}{g}}$ | $\sin\theta \approx \theta$，等時性 |
| 單擺的不定乘子 | $\lambda = -\frac{T}{2l}$ | $g = x^2 + y^2 - l^2$，和牛二律逐項比較 |
| 限制條件換寫法 | $g = \sqrt{x^2+y^2} - l$ 時 $\lambda = -T$ | 限制力是 $\lambda\frac{\partial g}{\partial q_j}$，不隨寫法改變 |
| 半圓軌道的不定乘子 | $\lambda = 3mg\cos\theta - 2mg$ | 就是正向力，用能量守恆消去 $\dot\theta^2$ |
| 脫離位置 | $\cos\theta = \frac{2}{3}$，$\theta \approx 48.2^\circ$ | 正向力 $\lambda = 0$ |

---

## 5. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 五個解題步驟 | 第 37 集（12-3）：拉氏力學例題三 |
| 守恆量伴隨對稱性 | 第 46 集（15-3）：對稱性與守恆律 |

---

## 附：本集一句話總結

> **拉氏力學有固定步驟；想知道限制力時，就把限制條件配上不定乘子，$\lambda$ 會告訴你張力或正向力，正向力變成零就是脫離的位置。**

---

*筆記依據林立教授「理論力學（一）」12-2 錄影逐字稿（whisper large-v3-turbo，52:14）、黑板影格與 `Thornton & Marion`（5th ed.）§7.3、§7.5 整理。*
