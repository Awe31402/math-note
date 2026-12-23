---
course: 理論力學（二）（中興大學物理系，林立）
episode: 66
lecture: 7-1（折合質量系與質心系之散射截面）
date: —
video: https://youtu.be/CBhsv4zXz8s
notes: 課本 `Thornton & Marion` Ch. 9 §9.9 (pp. 363–364)
---

# 第 66 集 · 7-1：折合質量系與質心系之散射截面 [▶ 影片](https://youtu.be/CBhsv4zXz8s)

← 上一集：[65](65-inelastic-collisions-and-differential-cross-section.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[67](67-computing-differential-cross-section.md) →

> **課程**：理論力學（二）（Classical Mechanics II），國立中興大學物理系 — 第 66 集
> **講者**：林立教授
> **來源**：YouTube 錄影逐字稿（57:34，whisper large-v3-turbo）＋ 黑板影格核對 ＋ 課本 `Thornton & Marion`（5th ed.）§9.9, pp. 363–364
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「散射截面」聽成「散射結面／散射界面／散射減面」、「微分」聽成「微粉」、「靶」聽成「把／拔」、「打靶」聽成「打把／打法／達法」、「質心系」聽成「直星系／直行系／執行系」、「折合質量系」聽成「遮合質量系」、「實驗室參考系」聽成「學院式參考系」、「$\psi$」聽成「puxi／PuC／普西」、「$\phi$」聽成「fe／V／Pi／F」、「$\zeta$」聽成「Z」、「時段」聽成「十段」、「量綱」聽成「量剛／量鋼」、「守恆」聽成「手橫」、「$D$ 維」聽成「低維／第一維」、「維數減一」聽成「為數減一／三件一」、「$\frac{\pi}{2}$、$2\pi$、$4\pi$」聽成「二分之拍、二拍、四拍」、「正實數」聽成「正時數／正式數／認識數」等。以下正文依黑板影格還原，不再逐處標註。

> 本集先把上一集的**微分散射截面**重講一遍，並修正符號。粒子數守恆可以看成**面積守恆**：$A = A_0 + \sigma$。接著講什麼是**立體角**。最後把同樣的定義搬到**折合質量系**和**質心系**。

---

## 目錄

- [0. 這堂課怎麼進行](#0-這堂課怎麼進行)
- [1. 實驗室系的散射截面](#1-實驗室系的散射截面)
  - [1.1 粒子數守恆](#11-粒子數守恆)
  - [1.2 兩個定義](#12-兩個定義)
  - [1.3 面積守恆](#13-面積守恆)
- [2. 什麼是立體角](#2-什麼是立體角)
- [3. 折合質量系的散射截面](#3-折合質量系的散射截面)
- [4. 質心系的散射截面](#4-質心系的散射截面)
- [5. 一頁速查表](#5-一頁速查表)
- [6. 與後續集數的連結](#6-與後續集數的連結)

---

## 0. 這堂課怎麼進行

| 步驟 | 影片 | 對應課本（Thornton & Marion 5th ed.） |
|---|---|---|
| 複習並修正微分散射截面 | [▶ 00:00](https://youtu.be/CBhsv4zXz8s?t=0) | §9.9 (pp. 363–364) |
| 面積守恆 | [▶ 14:04](https://youtu.be/CBhsv4zXz8s?t=844) | 課本沒有 |
| 角度與立體角 | [▶ 20:47](https://youtu.be/CBhsv4zXz8s?t=1247) | 課本沒有 |
| 折合質量系 | [▶ 37:09](https://youtu.be/CBhsv4zXz8s?t=2229) | 課本沒有分開講 |
| 質心系 | [▶ 50:18](https://youtu.be/CBhsv4zXz8s?t=3018) | Eqs. (9.116)–(9.117) (p. 364) |

> **⚠️ 注意符號改了**：從這一集開始，**有一撇 $'$ 是折合質量系**，**下標 $CM$ 是質心系**。[第 60 集](60-two-particle-elastic-collision.md)到第 65 集，有一撇是質心系。

| 量 | 實驗室系 | 折合質量系 | 質心系 |
|---|---|---|---|
| 散射方向 | $\left(\psi, \phi\right)$ | $\left(\theta', \phi'\right)$ | $\left(\theta_{CM}, \phi_{CM}\right)$ |
| 時段 | $T$ | $T'$ | $T_{CM}$ |
| 入射強度 | $I$ | $I'$ | $I_{CM}$ |
| 微分散射截面 | $d\sigma$ | $d\sigma'$ | $d\sigma_{CM}$ |

---

## 1. 實驗室系的散射截面

### 1.1 粒子數守恆

[▶ 00:00](https://youtu.be/CBhsv4zXz8s?t=0)

**設定**（和[上一集](65-inelastic-collisions-and-differential-cross-section.md)相同）：

- 想像一個和入射方向**垂直**的平面，向四面無限延伸，面積是 $A = +\infty$。先保留 $A$ 這個符號。
- 在 $\Delta t = T$ 這段時間內，子彈以強度 $I$ **均勻入射**，在時間上和空間上都均勻。

上一集取的是單位時間，這一集改成**一段時間 $T$**。所以入射的子彈總數是 $TIA$。

彈性碰撞的粒子不生不滅，每一顆都追蹤得到：

$$
\boxed{TIA = TN_0 + T\,dn\left(\psi_1, \phi_1\right) + T\,dn\left(\psi_2, \phi_2\right) + \cdots}
$$

- $N_0$：每單位時間**沒有被散射**、直直飛過去的子彈數。
- $dn\left(\psi, \phi\right)$：每單位時間被散射到 $\left(\psi, \phi\right)$ 方向、大小 $d\Omega$ 的立體角裡的子彈數。

**修正上一集的符號**：散射角改寫成 $\psi$（實驗室系），$dn$ 右下角多餘的下標拿掉。

### 1.2 兩個定義

[▶ 10:25](https://youtu.be/CBhsv4zXz8s?t=625)

> **定義（微分散射截面，differential scattering cross section）**：
> $$d\sigma\left(\psi, \phi\right) \equiv \frac{1}{I}\,dn\left(\psi, \phi\right)$$
> 也寫成 $d\sigma \equiv \sigma\left(\psi, \phi\right)d\Omega$。

> **定義（總散射截面，total scattering cross section）**：把所有方向加起來。方向是連續變化的，所以要用**積分**（$\psi$ 從 $0$ 到 $\pi$，$\phi$ 從 $0$ 到 $2\pi$）：
> $$\sigma \equiv \int d\sigma$$

> 【課本補充】課本 Eqs. (9.116)–(9.117) (p. 364) 說的 differential scattering cross section，是指**除以立體角**之後的 $\sigma\left(\theta\right) = \frac{d\sigma}{d\Omega'}$，也就是黑板上的 $\sigma\left(\psi, \phi\right)$ 這一類的量。老師說的「微分散射截面」是 $d\sigma$ 本身。讀題目時要看清楚是哪一個。

### 1.3 面積守恆

[▶ 14:04](https://youtu.be/CBhsv4zXz8s?t=844)

把定義 $dn = I\,d\sigma$ 代入粒子數守恆：

$$
TIA = TN_0 + TI\int d\sigma = T\left(N_0 + I\sigma\right)
$$

兩邊除以 $TI$，並且令 $A_0 \equiv \frac{N_0}{I}$：

$$
\boxed{A = A_0 + \sigma}
$$

> **黑板漏字**：黑板最後一行寫成 $T\left(N_0 + \sigma\right)$，漏了 $I$，應該是 $T\left(N_0 + I\sigma\right)$。上一行和最後的結果 $A = A_0 + \sigma$ 都是對的。

這可以叫做**面積守恆**。每一顆子彈都會通過平面上的某一點，所以可以把平面依子彈的命運**分區**：

| 面積 | 通過這裡的子彈會怎樣 |
|---|---|
| $A_0$ | 沒有被散射，直直飛過去 |
| $\sigma$ | 有被散射 |
| $d\sigma\left(\psi, \phi\right)$，是 $\sigma$ 的一小部分 | 被散射到 $\left(\psi, \phi\right)$ 方向 |

**思考題**：非彈性碰撞也能定義散射截面嗎？[▶ 18:15](https://youtu.be/CBhsv4zXz8s?t=1095) 老師說**可以**，高能物理的課本裡常常出現，但定義會有一點不同，請大家想想怎麼定義。

> 以下**不是逐字稿內容**，是依 $d\sigma$ 的定義推論的：可以改成數「發生某一種反應的次數」。例如 $e^- + e^+ \to \gamma + \gamma$，子彈消失了，不能再追蹤子彈，但仍然可以數每單位時間發生了幾次反應，再除以 $I$，得到這一種反應的截面。每一種反應各有自己的截面，全部加起來才是總截面。

---

## 2. 什麼是立體角

[▶ 23:18](https://youtu.be/CBhsv4zXz8s?t=1398)

**先看角度。** 以頂點為圓心，用任意半徑 $R$ 畫圓，角的兩邊會截出一段圓弧：

$$
\phi \equiv \frac{\text{圓弧長度}}{R}
$$

角度和 $R$ 選多大**無關**，因為圓弧長度和 $R$ 成正比，比例常數會消掉。

**再看立體角（solid angle）。** 從一點出發的不是兩條線，而是一圈曲面，形狀可以彎彎曲曲，不一定是圓錐。以頂點為球心，用任意半徑 $R$ 畫球面，曲面會截出一塊面積：

$$
\boxed{\Omega \equiv \frac{\text{截出的球面面積}}{R^2}}
$$

同樣和 $R$ 無關，因為面積和 $R^2$ 成正比。

**推廣到 $D$ 維**：

$$
\Omega \equiv \frac{\text{超面積}}{R^{D-1}}
$$

| 空間 | 分母 | 整圈的大小 |
|---|---|---|
| 平面，$D = 2$ | $R$ | $\frac{2\pi R}{R} = 2\pi$ |
| 三維空間，$D = 3$ | $R^2$ | $\frac{4\pi R^2}{R^2} = 4\pi$ |
| $D$ 維空間 | $R^{D-1}$ | 要用積分算 |

【口頭】$10^{23}$ 維這種空間，在統計物理會用到。

---

## 3. 折合質量系的散射截面

[▶ 37:09](https://youtu.be/CBhsv4zXz8s?t=2229)

**為什麼要換參考系？** 直接在實驗室系計算散射截面不方便。後面會先在折合質量系計算，再轉回來。

**折合質量系的特色**：觀察者和靶黏在一起，所以**靶從頭到尾都不動**。

| | 實驗室系 | 折合質量系 |
|---|---|---|
| 碰撞前的靶 | 不動 | 不動 |
| 碰撞後的靶 | 被打走，散射角是 $\zeta$ | **還是不動** |

其他都和實驗室系一樣，每個量加一撇：

$$
T'I'A' = T'N_0' + T'\,dn'\left(\theta_1', \phi_1'\right) + \cdots
$$

$$
\boxed{d\sigma'\left(\theta', \phi'\right) \equiv \frac{1}{I'}\,dn'\left(\theta', \phi'\right), \qquad \sigma' \equiv \int d\sigma'}
$$

---

## 4. 質心系的散射截面

[▶ 50:18](https://youtu.be/CBhsv4zXz8s?t=3018)

**質心系的特色**：沒有打靶了，子彈和靶**互相靠近**，在**碰撞點**附近碰撞。

$t \to -\infty$ 時，兩個粒子都是自由粒子，各走一條直線。這兩條直線互相平行，之間的垂直距離就是質心系的**撞擊參數**。

定義的方法也一樣，每個量加下標 $CM$：

$$
T_{CM}I_{CM}A_{CM} = T_{CM}N_{0CM} + T_{CM}\,dn_{CM}\left(\theta_{1CM}, \phi_{1CM}\right) + \cdots
$$

$$
\boxed{d\sigma_{CM}\left(\theta_{CM}, \phi_{CM}\right) \equiv \frac{1}{I_{CM}}\,dn_{CM}\left(\theta_{CM}, \phi_{CM}\right), \qquad \sigma_{CM} \equiv \int d\sigma_{CM}}
$$

面積守恆也成立：

$$
A_{CM} = \frac{N_{0CM}}{I_{CM}} + \sigma_{CM}
$$

現在有**三個**微分散射截面、三個總散射截面。它們之間的關係，下一節課再講。

---

## 5. 一頁速查表

| 概念 / 主題 | 核心公式或結論 | 關鍵推導 / 物理意義 |
|---|---|---|
| 粒子數守恆 | $TIA = TN_0 + T\sum dn$ | 彈性碰撞，粒子不生不滅 |
| 微分散射截面 | $d\sigma\left(\psi, \phi\right) \equiv \frac{1}{I}\,dn\left(\psi, \phi\right)$ | 被散射到這個方向的子彈，所通過的面積 |
| 總散射截面 | $\sigma \equiv \int d\sigma$ | 所有被散射的子彈，所通過的面積 |
| 面積守恆 | $A = A_0 + \sigma$，$A_0 = \frac{N_0}{I}$ | 粒子數守恆除以 $TI$ |
| 角度 | $\frac{\text{圓弧長度}}{R}$，一圈 $2\pi$ | 和 $R$ 無關 |
| 立體角 | $\frac{\text{球面面積}}{R^2}$，整個空間 $4\pi$ | 和 $R$ 無關 |
| 折合質量系 | $d\sigma' \equiv \frac{1}{I'}\,dn'$ | 靶永遠不動 |
| 質心系 | $d\sigma_{CM} \equiv \frac{1}{I_{CM}}\,dn_{CM}$ | 子彈和靶互相靠近 |

---

## 6. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 三個參考系的 $d\sigma$、$\sigma$ | [第 67 集（7-2）](67-computing-differential-cross-section.md)：它們之間的關係 |
| 折合質量系的 $d\sigma'$ | [第 67 集（7-2）](67-computing-differential-cross-section.md)、第 68 集（7-3）：微分散射截面之計算 |

---

## 附：本集一句話總結

> **微分散射截面是一塊面積：通過這塊面積的子彈，會被散射到指定的方向；三個參考系的定義方法都一樣。**

---

*筆記依據林立教授「理論力學（二）」7-1 錄影逐字稿（whisper large-v3-turbo，57:34）、黑板影格與 `Thornton & Marion`（5th ed.）§9.9 整理。*
