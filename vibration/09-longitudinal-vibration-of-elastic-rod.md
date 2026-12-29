---
course: 振動・波動論（京都大學全學共通科目，2012 前期，前川覺）
episode: 9
lecture: 第 9 回講義
date: 2012-06-15
video: https://youtu.be/aU9IokKA4Go
notes: 無指定課本；章節依影片說明欄（§4 連続体の振動、§4.1 一次元弾性体（棒）の振動）
---

# 第 9 集 · 第 9 回：連續體的振動——一維彈性棒的縱振動 [▶ 影片](https://youtu.be/aU9IokKA4Go)

← 上一集：[08](08-one-dimensional-spring-chain.md) ｜ [總目錄](README.md) ｜ 下一集：[10](10-string-vibration-and-initial-conditions.md) →

> **課程**：振動・波動論（Vibration and Wave Theory），京都大學全學共通科目，2012 年度前期 — 第 9 集
> **講者**：前川覺（人間・環境學研究科 教授）
> **來源**：YouTube 錄影逐字稿（1:34:04，whisper large-v3-turbo 轉錄；本集沒有 YouTube 字幕）＋ 板書影格核對
> **標記說明**：
> - `【口頭】` 講者口頭補充
> - `【課堂討論】` 講者問、學生答
> - `⚠️ 逐字稿缺字` 轉錄聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：「弾性体」聽成「断正体／断生体／男性体」、「弾性率」聽成「男性率」、「変位」聽成「変異」、「偏微分」聽成「変微分／辺微分／顕微分」、「角振動数」聽成「各振動数」、「二乗」聽成「次乗／事情」、「負」聽成「封／風」、「任意定数」聽成「2定数」、「固定端／自由端／開放端」聽成「固定単／自由単／開放単」、「$q$」聽成「9」、「$\rho$ 分の $E$」聽成「ローブンのE／ロー分のe」、「$\sum$」聽成「3メンション」、「横向け」聽成「項向け」、「アボガドロ数」聽成「アボガドロス号」。以下正文依板書與物理脈絡還原。

> 從一顆一顆的粒子走到**連續體**。對象是最簡單的一維彈性體：一根棒，沿長度方向振動（縱波）。由廣義的 Hooke 定律 $F = E\frac{S}{L}\Delta L$ 出發，取棒中一小段 $\Delta x$ 列運動方程式，讓 $\Delta x \to 0$，得到**線性偏微分方程式** $\partial^2u/\partial t^2 = \left(E/\rho\right)\partial^2u/\partial x^2$。用**變數分離法** $u = a\left(x\right)f\left(t\right)$ 拆成兩個單振動型的常微分方程式，解是 $A\cos\left(kx + \phi\right)\cos\left(\omega t + \alpha\right)$，其中 $k = \sqrt{\rho/E}\,\omega$、$k = 2\pi/\lambda$。**邊界條件**決定 $k$ 與 $\phi$：兩端固定得 $\sin\left(p\pi x/L\right)$，兩端自由得 $\cos\left(p\pi x/L\right)$，兩者的角振動數都是 $\omega_p = \frac{p\pi}{L}\sqrt{E/\rho}$。一般的振動是這**無限多個**基準振動的疊加；剩下的 $A_p$、$\alpha_p$ 由初始條件決定（下一回）。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. §4 連續體的振動：從粒子到連續體](#1-4-連續體的振動從粒子到連續體)
- [2. §4.1 一維彈性體（棒）](#2-41-一維彈性體棒)
  - [2.1 為什麼叫「一維」、什麼是彈性體](#21-為什麼叫一維什麼是彈性體)
  - [2.2 力與截面積、長度的關係](#22-力與截面積長度的關係)
  - [2.3 Young 率與應力](#23-young-率與應力)
- [3. 彈性體的縱振動：建立運動方程式](#3-彈性體的縱振動建立運動方程式)
  - [3.1 微小部分的位移](#31-微小部分的位移)
  - [3.2 $x$ 點的應力](#32-x-點的應力)
  - [3.3 $\Delta x$ 部分的運動方程式](#33-delta-x-部分的運動方程式)
  - [3.4 偏微分方程式](#34-偏微分方程式)
- [4. 用變數分離法解偏微分方程式](#4-用變數分離法解偏微分方程式)
  - [4.1 假設解是乘積](#41-假設解是乘積)
  - [4.2 時間部分](#42-時間部分)
  - [4.3 為什麼 $q$ 取負](#43-為什麼-q-取負)
  - [4.4 空間部分](#44-空間部分)
  - [4.5 合起來](#45-合起來)
  - [4.6 $k$ 的意義：波長](#46-k-的意義波長)
  - [4.7 哪個常數由什麼決定](#47-哪個常數由什麼決定)
- [5. 邊界條件 (1)：兩端固定](#5-邊界條件-1兩端固定)
  - [5.1 求 $\phi$、$k$、$\omega$](#51-求-phikomega)
  - [5.2 $p$ 取自然數就夠](#52-p-取自然數就夠)
  - [5.3 解的和也是解](#53-解的和也是解)
- [6. 兩端固定的振動圖形](#6-兩端固定的振動圖形)
  - [6.1 基本振動與倍振動](#61-基本振動與倍振動)
  - [6.2 一般的振動](#62-一般的振動)
  - [6.3 $\omega_p$ 與 $p$ 成正比](#63-omega_p-與-p-成正比)
- [7. 邊界條件 (2)：兩端自由（開放）](#7-邊界條件-2兩端自由開放)
  - [7.1 自由端 = 應力為 0](#71-自由端--應力為-0)
  - [7.2 求 $\phi$、$k$、$\omega$](#72-求-phikomega)
  - [7.3 基準振動與一般解](#73-基準振動與一般解)
  - [7.4 振動圖形](#74-振動圖形)
- [8. 一頁速查表](#8-一頁速查表)
- [9. 與後續集數的連結](#9-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 說明欄章節 |
|---|---|---|
| 從粒子系到連續體 | [▶ 00:00](https://youtu.be/aU9IokKA4Go?t=0) | §4 連続体の振動 |
| 彈性體、Hooke 定律、Young 率 | [▶ 02:45](https://youtu.be/aU9IokKA4Go?t=165) | §4.1 一次元弾性体（棒）の振動 |
| 應力、棒的運動方程式 | [▶ 15:40](https://youtu.be/aU9IokKA4Go?t=940) | 弾性体の縦振動 |
| 用變數分離法解偏微分方程式 | [▶ 32:22](https://youtu.be/aU9IokKA4Go?t=1942) | 変数分離法による解法 |
| 兩端固定的邊界條件 | [▶ 54:33](https://youtu.be/aU9IokKA4Go?t=3273) | (1) 境界条件が両端固定の場合 |
| 兩端固定的振動圖形 | [▶ 1:10:58](https://youtu.be/aU9IokKA4Go?t=4258) | 両端固定の場合の振動のグラフ |
| 兩端自由的邊界條件 | [▶ 1:22:29](https://youtu.be/aU9IokKA4Go?t=4949) | (2) 境界条件が両端自由（開放）の場合 |
| 兩端自由的振動圖形 | [▶ 1:30:33](https://youtu.be/aU9IokKA4Go?t=5433) | 両端自由（開放）の場合の振動のグラフ |

---

## 1. §4 連續體的振動：從粒子到連續體

[▶ 00:00](https://youtu.be/aU9IokKA4Go?t=0)

- 到上一回為止，處理的是一顆一顆獨立的振動子，用彈簧連起來。
- 身邊的東西，例如桌子這樣的固體、弦，則是**連續的物體**，也會振動。
- 微觀地看，固體是原子、分子互相作用而聚在一起。各原子待在穩定點，相互作用用彈簧近似 → 很多粒子用彈簧相連。
- 宏觀地看，可以當作**連續體（連続体，continuum）**。

**可以預期的事**（[▶ 02:00](https://youtu.be/aU9IokKA4Go?t=120)）：粒子數多達 Avogadro 數，自由度可說是**無限大**。所以一般的振動，應該是**無限多個基準振動的疊加**。

---

## 2. §4.1 一維彈性體（棒）

### 2.1 為什麼叫「一維」、什麼是彈性體

[▶ 02:45](https://youtu.be/aU9IokKA4Go?t=165)

取一根棒，截面積 $S$、長度 $L$。它其實是三維物體，但假設：

- 只沿**長度方向**振動。
- 同一個截面上的所有點，位移都相同。

這樣只要用長度方向的一個座標就能描述，所以是「一維」。振動方向和位置的方向相同，是**縱波（縦波，longitudinal wave）**。

**彈性體（弾性体，elastic body）**（[▶ 05:00](https://youtu.be/aU9IokKA4Go?t=300)）：加力會變形，除去力就恢復原狀的物體。

- 這裡考慮均勻的物質，力與變形量成正比（廣義的 Hooke 定律）。
- 不考慮阻尼，也不考慮強制振動。
- `【口頭】` 力太大會裂開、或像黏土那樣除去力也不恢復，就不是彈性體。

### 2.2 力與截面積、長度的關係

[▶ 06:30](https://youtu.be/aU9IokKA4Go?t=390)

用力 $F$ 拉棒，伸長 $\Delta L$。力越大伸長越多，所以 $F \propto \Delta L$。比例係數和 $S$、$L$ 有什麼關係？

`【課堂討論】` 老師請學生用想像實驗回答：

- **截面積 $S$**（[▶ 08:00](https://youtu.be/aU9IokKA4Go?t=480)）：學生起初答「成反比」。老師引導：$L$ 相同、要得到相同的 $\Delta L$，截面積變 2 倍，力也要 2 倍 → **與 $S$ 成正比**。
- **長度 $L$**（[▶ 09:30](https://youtu.be/aU9IokKA4Go?t=570)）：截面積不變，長度變 2 倍。要得到同樣的 $\Delta L$，兩半各伸長 $\Delta L/2$ 就夠，力只要一半 → **與 $L$ 成反比**。

（拉長時截面積其實會略為縮小，但位移很小，這裡忽略。）

> ⚠️ 逐字稿缺字：[▶ 11:00](https://youtu.be/aU9IokKA4Go?t=660) 與 [▶ 12:00](https://youtu.be/aU9IokKA4Go?t=720) 轉錄成「2分のL伸びて」；全長要伸長的是 $\Delta L$，所以應是每一半伸長「2 分の $\Delta L$」。

### 2.3 Young 率與應力

[▶ 12:30](https://youtu.be/aU9IokKA4Go?t=750)

再放進一個比例常數 $E$：

$$
F = E\frac{S}{L}\Delta L
$$

$E$ 叫**彈性率（弾性率，elastic modulus）**，固體的情況也叫 **Young 率（ヤング率，Young's modulus）**。

力除以面積，在氣體是壓力，在固體叫**應力（応力，stress）**：

$$
\frac{F}{S} = E\frac{\Delta L}{L}
$$

這就是均勻物質版的 Hooke 定律。

**力會傳遍整根棒**（[▶ 14:00](https://youtu.be/aU9IokKA4Go?t=840)）：在端點施力 $F$，棒內每一個截面的兩側都以大小 $F$、方向相反的力互拉，互相平衡。

---

## 3. 彈性體的縱振動：建立運動方程式

### 3.1 微小部分的位移

[▶ 15:40](https://youtu.be/aU9IokKA4Go?t=940)

想知道棒上 $x$ 點怎麼動，就取 $x$ 附近的一小段。棒的密度 $\rho$、彈性率 $E$、截面積 $S$；位移很小，粗細視為不變。

| | 左端 | 右端 |
|---|---|---|
| 自然狀態 | $x$ | $x + \Delta x$ |
| 位移 | $u\left(x, t\right)$ | $u\left(x + \Delta x, t\right)$ |
| 變形狀態 | $x + u\left(x, t\right)$ | $x + \Delta x + u\left(x + \Delta x, t\right)$ |

$u\left(x, t\right)$ 是「自然狀態時在 $x$ 的那一點，在時刻 $t$ 的位移」。

### 3.2 $x$ 點的應力

[▶ 19:30](https://youtu.be/aU9IokKA4Go?t=1170)

把 2.3 的式子用在這一小段上：

- 原長 $L$ → $\Delta x$
- 伸長 $\Delta L$ → 兩端位移的差 $u\left(x + \Delta x, t\right) - u\left(x, t\right)$

$$
\frac{F\left(x, t\right)}{S} = E\,\frac{u\left(x + \Delta x, t\right) - u\left(x, t\right)}{\Delta x}
$$

讓 $\Delta x \to 0$。`【課堂討論】`（[▶ 23:00](https://youtu.be/aU9IokKA4Go?t=1380)）老師問這在數學上怎麼寫；學生回答後，老師確認：這正是**微分的定義**。因為變數有 $x$ 和 $t$ 兩個，只動 $x$，所以是**偏微分**：

$$
\frac{F\left(x, t\right)}{S} = E\frac{\partial u\left(x, t\right)}{\partial x}
$$

### 3.3 $\Delta x$ 部分的運動方程式

[▶ 24:00](https://youtu.be/aU9IokKA4Go?t=1440)

**質量 × 加速度**：質量 = 密度 × 體積 = $\rho S\Delta x$；加速度 = 位移對時間的二階偏微分。

**力**：右端往右拉 $F\left(x + \Delta x, t\right)$，左端往左拉 $F\left(x, t\right)$。

$$
\rho S\Delta x\frac{\partial^2u\left(x, t\right)}{\partial t^2} = F\left(x + \Delta x, t\right) - F\left(x, t\right)
$$

右邊代入 $F = SE\,\partial u/\partial x$，再乘上 $\Delta x/\Delta x = 1$（[▶ 27:00](https://youtu.be/aU9IokKA4Go?t=1620)）：

$$
\text{右邊} = SE\,\frac{\dfrac{\partial u\left(x + \Delta x, t\right)}{\partial x} - \dfrac{\partial u\left(x, t\right)}{\partial x}}{\Delta x}\,\Delta x
\xrightarrow{\ \Delta x \to 0\ }
SE\,\Delta x\,\frac{\partial^2u\left(x, t\right)}{\partial x^2}
$$

分式又是微分的定義，只是這次被微分的函數是 $\partial u/\partial x$，所以變成二階偏微分。

### 3.4 偏微分方程式

[▶ 30:00](https://youtu.be/aU9IokKA4Go?t=1800)

兩邊消去 $S\Delta x$，除以 $\rho$：

$$
\frac{\partial^2u\left(x, t\right)}{\partial t^2} = \frac{E}{\rho}\frac{\partial^2u\left(x, t\right)}{\partial x^2}
\tag{1}
$$

- 含有偏微分，所以是**偏微分方程式（偏微分方程式，partial differential equation）**。
- 只有二階偏微分的一次項（沒有它的平方，也沒有不同階微分的乘積），所以是**線性**的。

想知道棒怎麼振動，就是要求出 $u\left(x, t\right)$ 的具體函數形 → 解 (1)。

---

## 4. 用變數分離法解偏微分方程式

[▶ 32:22](https://youtu.be/aU9IokKA4Go?t=1942)

### 4.1 假設解是乘積

(1) 有兩個獨立變數 $x$、$t$，左邊對時間微分，右邊對空間微分。假設解是「只含 $x$ 的函數」乘「只含 $t$ 的函數」：

$$
u\left(x, t\right) = a\left(x\right)f\left(t\right)
$$

這叫**變數分離法（変数分離法，separation of variables）**。

`【口頭】`（[▶ 33:30](https://youtu.be/aU9IokKA4Go?t=2010)、[▶ 34:30](https://youtu.be/aU9IokKA4Go?t=2070)）這個假設不是唯一的可能，自然界中也有不是這種形式的解。但這種形式的解非常有意義，所以先求它。

代入 (1)（[▶ 35:30](https://youtu.be/aU9IokKA4Go?t=2130)）。對 $t$ 微分時 $a\left(x\right)$ 是常數；對 $x$ 微分時 $f\left(t\right)$ 是常數；各自只剩一個變數，所以偏微分變成常微分：

$$
a\left(x\right)\frac{d^2f\left(t\right)}{dt^2} = \frac{E}{\rho}f\left(t\right)\frac{d^2a\left(x\right)}{dx^2}
$$

兩邊除以 $a\left(x\right)f\left(t\right)$：

$$
\underbrace{\frac{1}{f\left(t\right)}\frac{d^2f\left(t\right)}{dt^2}}_{\text{只含 } t}
= \underbrace{\frac{E}{\rho}\frac{1}{a\left(x\right)}\frac{d^2a\left(x\right)}{dx^2}}_{\text{只含 } x}
= q\ \text{（常數）}
$$

**為什麼是常數**（[▶ 37:30](https://youtu.be/aU9IokKA4Go?t=2250)）：$x$ 和 $t$ 互相獨立，可以各自隨意變動。左邊只跟 $t$ 有關、右邊只跟 $x$ 有關，卻永遠相等——只有兩邊都是常數才可能。

### 4.2 時間部分

[▶ 38:30](https://youtu.be/aU9IokKA4Go?t=2310)

$$
\frac{d^2f}{dt^2} - qf = 0
$$

令 $q = -\omega^2$（即 $q$ 為負）：

$$
\frac{d^2f\left(t\right)}{dt^2} = -\omega^2f\left(t\right)
$$

和單振動 $\dfrac{d^2x}{dt^2} = -\omega^2x$ 完全相同，解是

$$
f\left(t\right) = c\cos\left(\omega t + \alpha\right)
$$

$\omega$ 就是**角振動數**。

### 4.3 為什麼 $q$ 取負

[▶ 41:30](https://youtu.be/aU9IokKA4Go?t=2490)

若 $q > 0$，$\dfrac{d^2f}{dt^2} = qf$ 的解是

$$
f\left(t\right) = ce^{-\sqrt{q}\,t}
$$

（微分兩次，$-\sqrt{q}$ 出來兩次，正好是 $q$。）它隨時間衰減，最後消失；而 $q < 0$ 的餘弦會一直持續。所以物理上先不考慮 $q > 0$。

> 以下**不是逐字稿內容**，是依微分方程式推論的：$q > 0$ 時還有另一個解 $e^{+\sqrt{q}\,t}$（隨時間發散），老師沒有提。更完整的理由在邊界條件：$q > 0$ 時空間部分是 $a'' = \kappa^2a$（$\kappa = \sqrt{\rho q/E}$），解為 $a = C_1e^{\kappa x} + C_2e^{-\kappa x}$。兩端固定時，$a\left(0\right) = 0$ 給 $C_2 = -C_1$，$a\left(L\right) = 0$ 再給 $C_1\left(e^{\kappa L} - e^{-\kappa L}\right) = 0$，即 $C_1 = 0$，沒有非零解。兩端自由時，$a'\left(0\right) = 0$ 給 $C_1 = C_2$，$a'\left(L\right) = 0$ 同樣給 $C_1 = 0$。

### 4.4 空間部分

[▶ 43:30](https://youtu.be/aU9IokKA4Go?t=2610)

$q = -\omega^2$ 代入右半的等式：

$$
\frac{d^2a\left(x\right)}{dx^2} = -\frac{\rho\omega^2}{E}a\left(x\right)
$$

$\rho$、$\omega$、$E$ 都是正的常數，令

$$
k = \sqrt{\frac{\rho}{E}}\,\omega
$$

則

$$
\frac{d^2a\left(x\right)}{dx^2} = -k^2a\left(x\right)
\quad \Longrightarrow \quad
a\left(x\right) = a\cos\left(kx + \phi\right)
\tag{2}
$$

又是單振動的形式，只是變數從 $t$ 換成 $x$。寫成正弦或餘弦都可以，差別只在相位 $\phi$ 的取法。（右邊的 $a$ 是任意常數。）

> **符號**：板書的空間相位字形像 $\psi$，老師口頭念「ファイ」；本筆記寫成 $\phi$。

### 4.5 合起來

[▶ 46:30](https://youtu.be/aU9IokKA4Go?t=2790)

兩個任意常數的積 $ac$ 還是任意常數，改寫為 $A$：

$$
u\left(x, t\right) = \underbrace{A\cos\left(kx + \phi\right)}_{\text{空間的變化}}\ \underbrace{\cos\left(\omega t + \alpha\right)}_{\text{時間的變化}}
\tag{3}
$$

空間上、時間上都是三角函數，整體是兩者的乘積。

### 4.6 $k$ 的意義：波長

[▶ 49:30](https://youtu.be/aU9IokKA4Go?t=2970)

$\omega$ 表示時間上的週期性；$k$ 表示**空間上的週期性**。**波長（波長，wavelength）$\lambda$** 是把 $x$ 移動後，圖形和原來完全一樣的最小距離：

$$
\cos\left(k\left(x + \lambda\right) + \phi\right) = \cos\left(kx + \phi\right)
$$

多出來的相位 $k\lambda$ 要等於 $2\pi$：

$$
k\lambda = 2\pi
\quad \Longrightarrow \quad
\lambda = \frac{2\pi}{k}, \qquad k = \frac{2\pi}{\lambda}
$$

### 4.7 哪個常數由什麼決定

[▶ 52:00](https://youtu.be/aU9IokKA4Go?t=3120)

(3) 裡的 $A, k, \phi, \omega, \alpha$ 都還沒決定：

| 常數 | 由什麼決定 |
|---|---|
| $k$、$\phi$ | **邊界條件**（兩端的狀況） |
| $\omega$ | $k$ 決定後，由 $\omega = \sqrt{E/\rho}\,k$ 得到 |
| $A$、$\alpha$ | **初始條件**（$t = 0$ 時怎麼開始） |

---

## 5. 邊界條件 (1)：兩端固定

### 5.1 求 $\phi$、$k$、$\omega$

[▶ 54:33](https://youtu.be/aU9IokKA4Go?t=3273)

棒的兩端固定不動：任何時刻

$$
u\left(0, t\right) = 0, \qquad u\left(L, t\right) = 0
$$

`【口頭】` 兩端固定怎麼還能振動？可以想成抓住棒中間某處，硬推一下再放開。

代入 (3)，要對所有 $t$ 成立（[▶ 57:00](https://youtu.be/aU9IokKA4Go?t=3420)）：

- $x = 0$：$\cos\phi = 0$ ⇒ $\phi = \dfrac{\pi}{2}$
- $x = L$：$\cos\left(kL + \phi\right) = 0$；代入 $\phi = \dfrac{\pi}{2}$ 得 $\sin kL = 0$ ⇒ $kL = p\pi$（$p$ 為整數）

所以

$$
k = \frac{p\pi}{L}, \qquad \omega = \sqrt{\frac{E}{\rho}}\,k = \frac{p\pi}{L}\sqrt{\frac{E}{\rho}}
$$

（[▶ 59:00](https://youtu.be/aU9IokKA4Go?t=3540) 老師在這裡一度把 $E$ 與 $\rho$ 寫反，隨即更正。）

代回 (3)。$\cos\left(kx + \pi/2\right) = -\sin kx$，負號併入任意常數 $A$（[▶ 1:00:30](https://youtu.be/aU9IokKA4Go?t=3630)）：

$$
u\left(x, t\right) = A\sin\left(\frac{p\pi}{L}x\right)\cos\left(\frac{p\pi}{L}\sqrt{\frac{E}{\rho}}\,t + \alpha\right)
$$

$A$、$\alpha$ 仍是任意常數，由初始條件決定；尤其是求 $A$ 的方法很重要，之後再講。

### 5.2 $p$ 取自然數就夠

[▶ 1:02:00](https://youtu.be/aU9IokKA4Go?t=3720)

- $p = 0$：$\sin 0 = 0$，$u = 0$，完全沒有位移，沒有意義 → 排除。
- $p < 0$：正弦只多一個負號，選 $A$ 時吸收掉；餘弦裡的負號，由 $\cos\left(-\theta\right) = \cos\theta$ 和重選 $\alpha$ 吸收 → 已包含在 $p > 0$ 裡。

所以 $p = 1, 2, 3, \ldots, \infty$。每個 $p$ 各給一個解，$A$、$\alpha$ 也可以各自不同，加上下標：

$$
u_p\left(x, t\right) = A_p\sin\left(\frac{p\pi}{L}x\right)\cos\left(\frac{p\pi}{L}\sqrt{\frac{E}{\rho}}\,t + \alpha_p\right)
$$

### 5.3 解的和也是解

[▶ 1:05:00](https://youtu.be/aU9IokKA4Go?t=3900)

(1) 是**線性**的：若 $f\left(x, t\right)$、$g\left(x, t\right)$ 是解，$af + bg$ 也是解。因為代入後可以拆開：

$$
\frac{\partial^2\left(af + bg\right)}{\partial t^2}
= a\frac{\partial^2f}{\partial t^2} + b\frac{\partial^2g}{\partial t^2}
= \frac{E}{\rho}\left(a\frac{\partial^2f}{\partial x^2} + b\frac{\partial^2g}{\partial x^2}\right)
= \frac{E}{\rho}\frac{\partial^2\left(af + bg\right)}{\partial x^2}
$$

所以把全部的 $u_p$ 加起來（[▶ 1:07:00](https://youtu.be/aU9IokKA4Go?t=4020)）：

$$
u\left(x, t\right) = \sum_{p=1}^{\infty}A_p\sin\left(\frac{p\pi}{L}x\right)\cos\left(\frac{p\pi}{L}\sqrt{\frac{E}{\rho}}\,t + \alpha_p\right)
\tag{4}
$$

- **數學上**：線性偏微分方程式的解的和，還是解。
- **物理上**：**一般的振動是基準振動的疊加（重ね合わせ）**。

波長由 $\dfrac{p\pi}{L}\lambda = 2\pi$ 得

$$
\lambda_p = \frac{2L}{p}
$$

（板書起初寫成 $2\pi/p$，[▶ 1:12:00](https://youtu.be/aU9IokKA4Go?t=4320) 更正為 $2L/p$。）

---

## 6. 兩端固定的振動圖形

[▶ 1:10:58](https://youtu.be/aU9IokKA4Go?t=4258)

位移 $u$ 實際上沿著棒的方向，不好畫，所以**改畫在縱軸**。只看空間部分 $a_p\left(x\right) = A_p\sin\left(p\pi x/L\right)$，想成某一瞬間、或振幅最大時的樣子。

### 6.1 基本振動與倍振動

| $p$ | 名稱 | 空間部分 | 波長 | 角振動數 | 中間不動的點 |
|---|---|---|---|---|---|
| 1 | **基本振動（基本振動）** | $A_1\sin\dfrac{\pi x}{L}$ | $2L$ | $\omega_1 = \dfrac{\pi}{L}\sqrt{\dfrac{E}{\rho}}$ | 無 |
| 2 | **倍振動（倍振動）** | $A_2\sin\dfrac{2\pi x}{L}$ | $L$ | $\omega_2 = 2\omega_1$ | $\dfrac{L}{2}$ |
| 3 | 倍振動 | $A_3\sin\dfrac{3\pi x}{L}$ | $\dfrac{2L}{3}$ | $\omega_3 = 3\omega_1$ | $\dfrac{L}{3}, \dfrac{2L}{3}$ |

$p = 2$ 以後都叫倍振動。

**$p = 1$ 的實際運動**（[▶ 1:15:30](https://youtu.be/aU9IokKA4Go?t=4530)）：整根棒同時往同一個方向動；中間動得最大，越靠端點越小，端點不動。以 $\omega_1$ 來回振動。

### 6.2 一般的振動

[▶ 1:19:00](https://youtu.be/aU9IokKA4Go?t=4740)

現實的振動，畫出來是很複雜的形狀。(4) 說的是：再複雜的形狀，都是這些漂亮的正弦波**加起來**的。

`【口頭】` 高中課本只畫漂亮的波，容易以為現實的波就長那樣；其實現實的波很複雜，只是能用漂亮的波的和來表示。

### 6.3 $\omega_p$ 與 $p$ 成正比

[▶ 1:20:30](https://youtu.be/aU9IokKA4Go?t=4830)

$$
\omega_p = \frac{p\pi}{L}\sqrt{\frac{E}{\rho}} = p\,\omega_1
$$

以 $p$ 為橫軸、$\omega_p$ 為縱軸，各點排在一條直線上。$p$ 越大，不只波形變細，振動也越快。

> 以下**不是逐字稿內容**，是依第 8 回的結果推論的：把第 8 回的彈簧鏈取粒子間距 $l \to 0$，就會得到這回的棒。一小段長 $l$ 的棒，相當於彈簧常數 $k_{\text{彈簧}} = ES/l$（由 2.3）、質量 $m = \rho Sl$，所以 $\sqrt{k_{\text{彈簧}}/m} = \frac{1}{l}\sqrt{E/\rho}$。再用 $L = \left(N + 1\right)l$ 與小角度的 $\sin\theta \approx \theta$：
>
> $$
> \omega_p = 2\sqrt{\frac{k_{\text{彈簧}}}{m}}\,\sin\frac{p\pi}{2\left(N + 1\right)}
> \approx \frac{2}{l}\sqrt{\frac{E}{\rho}}\cdot\frac{p\pi l}{2L}
> = \frac{p\pi}{L}\sqrt{\frac{E}{\rho}}
> $$
>
> 和這回的結果一致。彈簧鏈的 $\omega_p$ 對 $p$ 是正弦曲線，連續體則變成直線。

---

## 7. 邊界條件 (2)：兩端自由（開放）

### 7.1 自由端 = 應力為 0

[▶ 1:22:29](https://youtu.be/aU9IokKA4Go?t=4949)

**自由端（自由端，free end）**，也叫**開放端**：棒的兩端可以自由移動。`【口頭】` 想像用線把棒吊起來，再敲一下。

兩端沒有東西拉它，所以**應力為 0**。由 3.2，應力 = $E\,\partial u/\partial x$，因此任何時刻

$$
\left.\frac{\partial u\left(x, t\right)}{\partial x}\right|_{x=0} = 0, \qquad
\left.\frac{\partial u\left(x, t\right)}{\partial x}\right|_{x=L} = 0
$$

### 7.2 求 $\phi$、$k$、$\omega$

[▶ 1:24:30](https://youtu.be/aU9IokKA4Go?t=5070)

把 (3) 對 $x$ 微分：

$$
\frac{\partial u}{\partial x} = -Ak\sin\left(kx + \phi\right)\cos\left(\omega t + \alpha\right)
$$

- $x = 0$：$k\sin\phi = 0$ ⇒ $\phi = 0$
- $x = L$：$k\sin\left(kL + \phi\right) = 0$；代入 $\phi = 0$ 得 $\sin kL = 0$ ⇒ $kL = p\pi$

$$
k = \frac{p\pi}{L}, \qquad \omega = \sqrt{\frac{E}{\rho}}\,k = \frac{p\pi}{L}\sqrt{\frac{E}{\rho}}
$$

**$k$ 和 $\omega$ 與兩端固定時完全相同**，不同的只有 $\phi$。

### 7.3 基準振動與一般解

[▶ 1:26:30](https://youtu.be/aU9IokKA4Go?t=5190)

$\phi = 0$，所以空間部分保持餘弦：

$$
u_p\left(x, t\right) = A_p\cos\left(\frac{p\pi}{L}x\right)\cos\left(\frac{p\pi}{L}\sqrt{\frac{E}{\rho}}\,t + \alpha_p\right), \qquad p = 1, 2, 3, \ldots
$$

老師說 $p$ 的討論和兩端固定時一樣：0 沒有意義，負的由正的代表。

> 以下**不是逐字稿內容**，是依 (1) 推論的：兩端自由時，$p = 0$ 排除的理由其實和兩端固定時不同。$\cos 0 = 1$，$u$ 不是 0，而是與 $x$ 無關的常數：整根棒一起平移，沒有伸縮。它的 $\omega = 0$，不是振動，所以討論振動時可以不計。

和也是解；一般的振動仍是基準振動的疊加（[▶ 1:29:00](https://youtu.be/aU9IokKA4Go?t=5340)）：

$$
u\left(x, t\right) = \sum_{p=1}^{\infty}A_p\cos\left(\frac{p\pi}{L}x\right)\cos\left(\frac{p\pi}{L}\sqrt{\frac{E}{\rho}}\,t + \alpha_p\right)
\tag{5}
$$

和 (4) 相比，只有空間部分的 $\sin$ 變成 $\cos$。

### 7.4 振動圖形

[▶ 1:30:33](https://youtu.be/aU9IokKA4Go?t=5433)

| $p$ | 空間部分 | 角振動數 | 不動的點 |
|---|---|---|---|
| 1 | $A_1\cos\dfrac{\pi x}{L}$ | $\omega_1 = \dfrac{\pi}{L}\sqrt{\dfrac{E}{\rho}}$ | $\dfrac{L}{2}$ |
| 2 | $A_2\cos\dfrac{2\pi x}{L}$ | $\omega_2 = 2\omega_1$ | $\dfrac{L}{4}, \dfrac{3L}{4}$ |
| 3 | $A_3\cos\dfrac{3\pi x}{L}$ | $\omega_3 = 3\omega_1$ | $\dfrac{L}{6}, \dfrac{L}{2}, \dfrac{5L}{6}$ |

- 兩端沒有應力，所以**兩端振動得最大**，和兩端固定相反。
- $p = 1$：正中央不動，左右兩半往相反方向動。
- 一般的波仍是這些波的疊加。

`【口頭】`（[▶ 1:33:30](https://youtu.be/aU9IokKA4Go?t=5610)）發演習問題，下週 10:30 前交；物理一定要自己動手解才會有實力。

---

## 8. 一頁速查表

**Hooke 定律（棒）**：

$$
F = E\frac{S}{L}\Delta L, \qquad \text{應力}\ \frac{F}{S} = E\frac{\Delta L}{L} \ \longrightarrow\ E\frac{\partial u}{\partial x}
$$

**運動方程式**：

$$
\frac{\partial^2u}{\partial t^2} = \frac{E}{\rho}\frac{\partial^2u}{\partial x^2}
$$

關鍵一步：$\rho S\Delta x\,\partial^2u/\partial t^2 = F\left(x + \Delta x\right) - F\left(x\right)$，代入 $F = SE\,\partial u/\partial x$，乘 $\Delta x/\Delta x$，令 $\Delta x \to 0$。

**變數分離**：$u = a\left(x\right)f\left(t\right)$ ⇒ 只含 $t$ 的式子 = 只含 $x$ 的式子 ⇒ 兩邊都是常數 $-\omega^2$。

$$
u = A\cos\left(kx + \phi\right)\cos\left(\omega t + \alpha\right), \qquad \omega = \sqrt{\frac{E}{\rho}}\,k, \qquad k = \frac{2\pi}{\lambda}
$$

**邊界條件**：

| | 兩端固定 | 兩端自由（開放） |
|---|---|---|
| 條件 | $u = 0$（$x = 0, L$） | 應力 0：$\partial u/\partial x = 0$（$x = 0, L$） |
| $\phi$ | $\pi/2$ | $0$ |
| 空間部分 | $\sin\left(p\pi x/L\right)$ | $\cos\left(p\pi x/L\right)$ |
| 端點 | 不動 | 動得最大 |
| $k_p$、$\lambda_p$ | $p\pi/L$、$2L/p$ | 相同 |
| $\omega_p$ | $\dfrac{p\pi}{L}\sqrt{\dfrac{E}{\rho}} = p\,\omega_1$ | 相同 |

兩者的關鍵一步都是 $\sin kL = 0$ ⇒ $kL = p\pi$，$p = 1, 2, 3, \ldots$

**一般解**：線性 ⇒ 所有 $u_p$ 的和。$A_p$、$\alpha_p$ 由初始條件決定。

---

## 9. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 取微小部分、$\Delta x \to 0$ 得偏微分方程式 | 第 10 回弦的橫振動（同樣的方程式，$E \to T$、$\rho \to \sigma$） |
| 兩端固定的一般解 (4) | 第 10 回直接套用在弦上 |
| 由初始條件決定 $A_p$、$\alpha_p$ | 第 10 回 §4.3 → 第 11 回 Fourier 級數 |
| 不是變數分離形式的解 | 第 12 回 d'Alembert 解 |
| $\omega$ 與 $k$ 成正比 | 第 13 回分散 |

---

## 附：本集一句話總結

> **把棒切成小段列運動方程式，得到 $\partial^2u/\partial t^2 = \left(E/\rho\right)\partial^2u/\partial x^2$；變數分離後空間、時間各是一個單振動，邊界條件只准 $k = p\pi/L$，於是棒的任何振動都是無限多個 $\omega_p = p\,\omega_1$ 的基準振動的疊加——兩端固定是正弦，兩端自由是餘弦。**

---

*筆記依據前川覺「振動・波動論」第 9 回講義錄影逐字稿（whisper large-v3-turbo 轉錄，1:34:04）整理，公式與圖形以板書影格核對。*
