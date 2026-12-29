---
course: 理論力學（二）（中興大學物理系，林立）
episode: 50
lecture: 2-1（二粒子聯心力問題的求解方法）
date: —
video: https://youtu.be/CP3Jj373Xhc
notes: 課本 `Thornton & Marion` Ch. 8 §§8.3–8.6 (pp. 289–299)
---

# 第 50 集 · 2-1：二粒子聯心力問題的求解方法 [▶ 影片](https://youtu.be/CP3Jj373Xhc)

← 上一集：[49](49-keplers-second-law-equal-areas.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[51](51-differential-orbit-equation-and-spiral-example.md) →

> **課程**：理論力學（二）（Classical Mechanics II），國立中興大學物理系 — 第 50 集
> **講者**：林立教授
> **來源**：YouTube 錄影逐字稿（51:35，whisper large-v3-turbo）＋ 黑板影格核對 ＋ 課本 `Thornton & Marion`（5th ed.）§§8.3–8.6, pp. 289–299
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「拉氏量」聽成「拉施量／拉勢量／拉式量」、「拉氏力學」聽成「拉施利學／拉斯利學」、「EL 方程」聽成「Oiella-Lagrange」、「守恆量」聽成「手棚量／手橫量／手鋒量／手衡量／首弘让」、「質心動量」聽成「直行動量」、「聯心力」聽成「连心力／联系力／弦心力」、「質點」聽成「指點／值點」、「徑向」聽成「鏡向／靜向／近上」、「折合質量 $\mu$」聽成「mue／1u」、「非慣性系」聽成「非冠信息」、「離心力項」聽成「離心立項」、「$m_1$」聽成「ME」、「位能（勢能）」聽成「弒能／續能」、「$E$」聽成「1／一」、「$r$」聽成「二／小2」、「全微分」聽成「權威分」、「初始值」聽成「初勢值／出數值」、「不變號」聽成「不變好」、「消掉 $t$」聽成「把梯給削掉」、「量綱」聽成「量剛」等。以下正文依黑板影格還原，不再逐處標註。

> 上兩集把問題化成一個質量為 $\mu$ 的粒子。這一集講怎麼解它。關鍵是**兩個守恆量**：**角動量** $l$ 和**總能量** $E$。有了它們，不解方程就能先看出運動範圍；要真的解，也只剩下做積分。

---

## 目錄

- [0. 這堂課怎麼進行](#0-這堂課怎麼進行)
- [1. 補充：直接證明角動量守恆](#1-補充直接證明角動量守恆)
- [2. 運動方程](#2-運動方程)
- [3. 兩個守恆量](#3-兩個守恆量)
  - [3.1 徑向方程與離心力](#31-徑向方程與離心力)
  - [3.2 總能量](#32-總能量)
- [4. 角動量守恆有什麼用](#4-角動量守恆有什麼用)
- [5. 能量守恆有什麼用（一）：先看出運動範圍](#5-能量守恆有什麼用一先看出運動範圍)
  - [5.1 等效位能](#51-等效位能)
  - [5.2 看圖分析](#52-看圖分析)
- [6. 能量守恆有什麼用（二）：解方程](#6-能量守恆有什麼用二解方程)
  - [6.1 求 r 和 θ 隨時間的變化](#61-求-r-和-θ-隨時間的變化)
  - [6.2 直接求軌道](#62-直接求軌道)
- [7. 一頁速查表](#7-一頁速查表)
- [8. 與後續集數的連結](#8-與後續集數的連結)

---

## 0. 這堂課怎麼進行

| 步驟 | 影片 | 對應課本（Thornton & Marion 5th ed.） |
|---|---|---|
| 複習，直接證明角動量守恆 | [▶ 00:00](https://youtu.be/CP3Jj373Xhc?t=0) | §8.3, Eq. (8.6) (p. 289) |
| 運動方程 | [▶ 04:19](https://youtu.be/CP3Jj373Xhc?t=259) | §8.3, Eqs. (8.7)–(8.10)；§8.4, Eq. (8.18) (pp. 289–292) |
| 徑向方程、離心力、總能量 | [▶ 09:24](https://youtu.be/CP3Jj373Xhc?t=564) | §8.3, Eq. (8.14)；§8.6 (pp. 291, 296–297) |
| 角動量守恆的用處 | [▶ 20:47](https://youtu.be/CP3Jj373Xhc?t=1247) | §8.4 (p. 291) |
| 等效位能，看圖分析 | [▶ 25:34](https://youtu.be/CP3Jj373Xhc?t=1534) | §8.6, Eq. (8.34), Fig. 8-6 (pp. 297–299) |
| 積分求解，軌道方程 | [▶ 41:32](https://youtu.be/CP3Jj373Xhc?t=2492) | §8.4, Eqs. (8.15)–(8.17) (p. 291) |

> **符號**：$L$ 是拉氏量；$l$ 是**角動量的大小（帶正負號）**，和黑板、課本相同。[第 48 集](48-reduced-mass.md)用 $\ell$ 代表第二個虛擬粒子的拉氏量，本集直接寫成 $L$。老師寫的等效位能 $U_{\text{eff}}$，課本寫成 $V\left(r\right)$。
>
> 本集的「總能量」$E$ 是質量為 $\mu$ 的粒子的總能量，已經不含質心動能，也就是[第 49 集](49-keplers-second-law-equal-areas.md)說的**內能**。

---

## 1. 補充：直接證明角動量守恆

[▶ 01:03](https://youtu.be/CP3Jj373Xhc?t=63)

上一集由「總角動量守恆」減去「質心角動量守恆」，得到 $\mu\vec{r}\times\dot{\vec{r}}$ 守恆。這裡有更直接的方法，就是對時間微分：

$$
\frac{d}{dt}\left(\mu\vec{r}\times\dot{\vec{r}}\right) = \underbrace{\mu\dot{\vec{r}}\times\dot{\vec{r}}}_{= 0} + \vec{r}\times\mu\ddot{\vec{r}} = \vec{r}\times\vec{F}_{12} = 0
$$

第一項是向量和自己外積，等於 0。第二項用到 $\mu\ddot{\vec{r}} = \vec{F}_{12}$；聯心力沿著 $\vec{r}$ 的方向，所以外積也是 0。

角動量是**向量**，守恆就表示**方向也不變**，所以運動永遠在同一個平面上，三維問題變成**平面問題**。

---

## 2. 運動方程

[▶ 04:19](https://youtu.be/CP3Jj373Xhc?t=259)

在折合質量系裡，原點是 $m_2$，粒子的質量是 $\mu$。因為是聯心力，選**平面極座標** $\left(r, \theta\right)$：

$$
L = \frac{1}{2}\mu\left(\dot r^2 + r^2\dot\theta^2\right) - U\left(r\right)
$$

這裡先不指定 $U\left(r\right)$ 的形式。EL 方程有兩條。

**$\theta$ 方程**：$L$ 裡沒有 $\theta$，所以 $\frac{\partial L}{\partial\dot\theta}$ 守恆：

$$
\boxed{\mu r^2\dot\theta = l = \text{初始值}}
$$

這就是角動量，也就是上一集等面積定律的來源。

**$r$ 方程**：

$$
\mu\ddot r - \mu r\dot\theta^2 + \frac{\partial U}{\partial r} = 0
$$

---

## 3. 兩個守恆量

### 3.1 徑向方程與離心力

[▶ 09:24](https://youtu.be/CP3Jj373Xhc?t=564)

解題時先找守恆量，再用它來簡化方程。把 $\dot\theta = \frac{l}{\mu r^2}$ 代入：

$$
\mu r\dot\theta^2 = \mu r\cdot\frac{l^2}{\mu^2r^4} = \frac{l^2}{\mu r^3}
$$

$$
\boxed{\mu\ddot r - \frac{l^2}{\mu r^3} = -\frac{\partial U}{\partial r} = F\left(r\right)}
$$

$F\left(r\right)$ 是聯心力的徑向分量：正的是排斥，負的是吸引。現在方程裡**只剩 $r$**。

**多出來的 $\frac{l^2}{\mu r^3}$ 是離心力**。只看 $r$ 方向，等於觀察者不但黏在 $m_2$ 上，還跟著粒子一起**轉動**。轉動又帶來新的非慣性效應，就是離心力。

### 3.2 總能量

[▶ 14:31](https://youtu.be/CP3Jj373Xhc?t=871)

用上學期的技巧：徑向方程乘上 $\dot r$，

$$
\mu\dot r\ddot r - \frac{l^2}{\mu r^3}\dot r + \dot r\frac{\partial U}{\partial r} = 0
$$

每一項都是對時間的全微分（$U$ 不顯含 $t$）：

$$
\frac{d}{dt}\left(\frac{1}{2}\mu\dot r^2\right) + \frac{d}{dt}\left(\frac{l^2}{2\mu r^2}\right) + \frac{dU}{dt} = 0
$$

所以三項的和守恆：

$$
\boxed{\frac{1}{2}\mu\dot r^2 + \frac{l^2}{2\mu r^2} + U\left(r\right) = E = \text{初始值}}
$$

這就是**總能量**。中間那一項其實是**切線方向的動能**：

$$
\frac{l^2}{2\mu r^2} = \frac{\left(\mu r^2\dot\theta\right)^2}{2\mu r^2} = \frac{1}{2}\mu r^2\dot\theta^2
$$

---

## 4. 角動量守恆有什麼用

[▶ 20:47](https://youtu.be/CP3Jj373Xhc?t=1247)

$$
\dot\theta = \frac{l}{\mu r^2}
$$

1. **等面積定律**（上一集）。
2. **$\dot\theta$ 不變號**。分母永遠是正的，所以 $\dot\theta$ 的正負和 $l$ 相同。粒子只會一直逆時針轉，或一直順時針轉，**不會中途回頭**。但 $\dot\theta$ 的大小會變：$r$ 大時轉得慢，$r$ 小時轉得快。
3. **積分時換變數**：

$$
dt = \frac{\mu r^2}{l}\,d\theta \quad\Longrightarrow\quad \int\left(\cdots\right)dt = \int\left(\cdots\right)\frac{\mu r^2}{l}\,d\theta
$$

如果被積函數只跟 $r$ 有關，又從別處知道軌道 $r = r\left(\theta\right)$，就算不知道 $r\left(t\right)$，也能做這個積分。

---

## 5. 能量守恆有什麼用（一）：先看出運動範圍

### 5.1 等效位能

[▶ 26:08](https://youtu.be/CP3Jj373Xhc?t=1568)

把只跟 $r$ 有關的兩項合起來，叫做**等效位能**（effective potential）：

$$
\boxed{U_{\text{eff}}\left(r\right) \equiv U\left(r\right) + \frac{l^2}{2\mu r^2}}
$$

能量守恆就變成

$$
\frac{1}{2}\mu\dot r^2 = E - U_{\text{eff}}\left(r\right) \ge 0
$$

左邊不可能是負的，所以粒子只能出現在 **$E \ge U_{\text{eff}}\left(r\right)$** 的地方。等號成立時 $\dot r = 0$。

只要知道 $U\left(r\right)$ 和初始條件（給出 $l$ 和 $E$），**不用解方程**，就能先做定性或半定量的分析。

### 5.2 看圖分析

[▶ 31:59](https://youtu.be/CP3Jj373Xhc?t=1919)

畫出 $U_{\text{eff}}\left(r\right)$ 曲線（只有 $r \ge 0$ 有意義），再畫一條高度為 $E$ 的水平線。水平線在曲線**上方**的區域，才是粒子能去的地方。

| $U_{\text{eff}}$ 與 $E$ | 允許的 $r$ | 運動 |
|---|---|---|
| 曲線一路下降，與 $E$ 交於一點 $r_1$ | $r \ge r_1$ | **無限**：不會進入半徑 $r_1$ 的圓內，可以跑到無窮遠 |
| 曲線有極小點，$E$ 與它交於兩點 | $r_{\min} \le r \le r_{\max}$ | **有限**：被關在兩個圓之間的環形區域 |
| $E$ 剛好等於極小值 | 只有一個 $r$ | **正圓軌道** |

- 三種情況都要再加上 $\dot\theta$ 不變號的限制。
- 正圓軌道的 $r$ 不變，所以 $\dot\theta = \frac{l}{\mu r^2}$ 也不變，是**等速率圓周運動**。
- 有極小點的曲線，在講行星運動第一定律時會真的遇到。

> 【課本補充】萬有引力 $U = -\frac{k}{r}$ 時，$U_{\text{eff}} = -\frac{k}{r} + \frac{l^2}{2\mu r^2}$，就有極小點，見 Fig. 8-5、8-6 (p. 298)。$E \ge 0$ 是無限的運動，$E$ 在極小值和 0 之間是有限的運動，$E$ 等於極小值是圓。$\dot r = 0$ 的位置叫做**轉折點**（turning point）。

---

## 6. 能量守恆有什麼用（二）：解方程

### 6.1 求 r 和 θ 隨時間的變化

[▶ 42:06](https://youtu.be/CP3Jj373Xhc?t=2526)

由能量守恆解出 $\dot r$：

$$
\dot r = \frac{dr}{dt} = \pm\sqrt{\frac{2}{\mu}\left[E - U_{\text{eff}}\left(r\right)\right]}
$$

**正負號不能丟**。$r$ 正在變大時取正，$r$ 正在變小時取負。要先看運動過程，再**分段處理**。

移項後積分：

$$
\boxed{\int dt = \pm\int\frac{dr}{\sqrt{\frac{2}{\mu}\left[E - U_{\text{eff}}\left(r\right)\right]}}}
$$

步驟是：

1. 做積分，得到 $t = t\left(r\right)$。
2. 反過來，得到 $r = r\left(t\right)$。
3. 代入 $\mu r^2\left(t\right)\dot\theta\left(t\right) = l$，得到 $\dot\theta\left(t\right)$。
4. 再積分一次，得到 $\theta\left(t\right)$。

積分可能很難算，但**原則上**問題已經解完了。

### 6.2 直接求軌道

[▶ 45:46](https://youtu.be/CP3Jj373Xhc?t=2746)

**軌道方程** $r = r\left(\theta\right)$ 有兩種求法。

**方法一**：先求出 $r\left(t\right)$ 和 $\theta\left(t\right)$，再消去 $t$。

**方法二**（只要軌道時，建議用這個）：用連鎖律，一開始就消去 $t$。

$$
\frac{dr}{dt} = \frac{dr}{d\theta}\frac{d\theta}{dt} = \frac{l}{\mu r^2}\frac{dr}{d\theta}
$$

所以

$$
\frac{dr}{d\theta} = \pm\frac{\mu r^2}{l}\sqrt{\frac{2}{\mu}\left[E - U_{\text{eff}}\left(r\right)\right]}
$$

$$
\boxed{d\theta = \pm\frac{\frac{l}{\mu r^2}\,dr}{\sqrt{\frac{2}{\mu}\left[E - U_{\text{eff}}\left(r\right)\right]}}}
$$

積分得到 $\theta = \theta\left(r\right)$，這已經是軌道方程；習慣上再反過來寫成 $r = r\left(\theta\right)$。

> 【課本補充】課本 Eq. (8.17) 寫成 $\theta\left(r\right) = \int\frac{\pm\left(l/r^2\right)dr}{\sqrt{2\mu\left(E - U - \frac{l^2}{2\mu r^2}\right)}}$，分子分母同乘 $\mu$，就和上式相同。

---

## 7. 一頁速查表

| 概念 / 主題 | 核心公式或結論 | 關鍵推導 / 物理意義 |
|---|---|---|
| 平面運動 | $\mu\vec{r}\times\dot{\vec{r}}$ 守恆 | 聯心力沿著 $\vec{r}$，$\vec{r}\times\vec{F}_{12} = 0$ |
| 拉氏量 | $L = \frac{1}{2}\mu\left(\dot r^2 + r^2\dot\theta^2\right) - U\left(r\right)$ | 平面極座標，原點在 $m_2$ |
| 第一個守恆量 | $\mu r^2\dot\theta = l$ | $L$ 不含 $\theta$ |
| 徑向方程 | $\mu\ddot r - \frac{l^2}{\mu r^3} = F\left(r\right)$ | 代入 $\dot\theta = \frac{l}{\mu r^2}$；多出離心力 |
| 第二個守恆量 | $\frac{1}{2}\mu\dot r^2 + \frac{l^2}{2\mu r^2} + U = E$ | 徑向方程乘上 $\dot r$，湊成全微分 |
| $\dot\theta$ 不變號 | 正負和 $l$ 相同 | $\mu r^2 > 0$ |
| 等效位能 | $U_{\text{eff}} = U + \frac{l^2}{2\mu r^2}$ | 多的一項是切線方向的動能 |
| 允許的範圍 | $E \ge U_{\text{eff}}\left(r\right)$ | $\frac{1}{2}\mu\dot r^2 \ge 0$ |
| 圓軌道 | $E$ 等於 $U_{\text{eff}}$ 的極小值 | $r$ 不變，$\dot\theta$ 也不變 |
| 隨時間的解 | $dt = \pm\frac{dr}{\sqrt{\frac{2}{\mu}\left[E - U_{\text{eff}}\right]}}$ | 從能量守恆解出 $\dot r$ |
| 軌道 | $d\theta = \pm\frac{\left(l/\mu r^2\right)dr}{\sqrt{\frac{2}{\mu}\left[E - U_{\text{eff}}\right]}}$ | 連鎖律 $\dot r = \frac{l}{\mu r^2}\frac{dr}{d\theta}$ |

---

## 8. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 求解方法 | [第 51 集（2-2）](51-differential-orbit-equation-and-spiral-example.md)：二粒子聯心力問題的求解方法（續） |
| 軌道方程的積分、有極小點的 $U_{\text{eff}}$ | 第 52 集（2-3）起：行星運動第一定律 |

---

## 附：本集一句話總結

> **聯心力問題有兩個守恆量：角動量 $l$ 讓方程只剩 $r$，總能量 $E$ 讓你先用 $U_{\text{eff}}$ 看出運動範圍，再用一次積分求出軌道。**

---

*筆記依據林立教授「理論力學（二）」2-1 錄影逐字稿（whisper large-v3-turbo，51:35）、黑板影格與 `Thornton & Marion`（5th ed.）§§8.3–8.6 整理。*
