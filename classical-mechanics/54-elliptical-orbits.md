---
course: 理論力學（二）（中興大學物理系，林立）
episode: 54
lecture: 3-1（行星運動的橢圓軌道）
date: —
video: https://youtu.be/_vf2h6Poka8
notes: 課本 `Thornton & Marion` Ch. 8 §8.7 (pp. 300–302)
---

# 第 54 集 · 3-1：行星運動的橢圓軌道 [▶ 影片](https://youtu.be/_vf2h6Poka8)

← 上一集：[53](53-keplers-first-law-second-half.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[55](55-conic-sections-in-the-plane.md) →

> **課程**：理論力學（二）（Classical Mechanics II），國立中興大學物理系 — 第 54 集
> **講者**：林立教授
> **來源**：YouTube 錄影逐字稿（50:50，whisper large-v3-turbo）＋ 黑板影格核對 ＋ 課本 `Thornton & Marion`（5th ed.）§8.7, pp. 300–302
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「反平方吸引型」聽成「反平方西隱形」、「守恆」聽成「手橫」、「$\frac{1}{r}$」聽成「二分之一／1分之1」、「$r_1$、$r_2$、$r_3$」聽成「21、22、R3／23」、「微分」聽成「為分」、「和差化積」聽成「激化核差」、「sin」聽成「3」、「未知常數」聽成「位置常數」、「折返點」聽成「折翻點」、「離心率」聽成「零心率」、「$\varepsilon$」聽成「Y／1次龍」、「正圓」聽成「正元」、「$E$」聽成「1／一」、「第二象限」聽成「第二向線／第二項線」、「極大值」聽成「幾大值／積大值」、「$2\pi$、$\pi$」聽成「2拍、拍」、「$\frac{3\pi}{2}$」聽成「2分之3拍」等。以下正文依黑板影格還原，不再逐處標註。

> 這一集**證明行星軌道是橢圓**。把反平方引力代入軌道方程，變成簡諧運動的方程，馬上解出 $\frac{r_3}{r} = 1 + \varepsilon\cos\theta$，太陽在其中一個焦點。再用上次的折返點求出離心率 $\varepsilon$，最後求出半長軸 $a$ 和半短軸 $b$。

---

## 目錄

- [0. 這堂課怎麼進行](#0-這堂課怎麼進行)
- [1. 解軌道方程](#1-解軌道方程)
  - [1.1 代入反平方引力](#11-代入反平方引力)
  - [1.2 求解](#12-求解)
- [2. 決定常數 A](#2-決定常數-a)
- [3. 畫出軌道](#3-畫出軌道)
- [4. 半長軸](#4-半長軸)
- [5. 半短軸](#5-半短軸)
- [6. 一頁速查表](#6-一頁速查表)
- [7. 與後續集數的連結](#7-與後續集數的連結)

---

## 0. 這堂課怎麼進行

| 步驟 | 影片 | 對應課本（Thornton & Marion 5th ed.） |
|---|---|---|
| 解軌道方程 | [▶ 00:00](https://youtu.be/_vf2h6Poka8?t=0) | §8.7, Eqs. (8.38)–(8.41) (p. 300)，課本用積分 |
| 用折返點決定常數，離心率 | [▶ 14:54](https://youtu.be/_vf2h6Poka8?t=894) | Eq. (8.40) (p. 300) |
| 畫出軌道 | [▶ 32:42](https://youtu.be/_vf2h6Poka8?t=1962) | Fig. 8-9 (p. 302) |
| 半長軸 | [▶ 36:45](https://youtu.be/_vf2h6Poka8?t=2205) | Eq. (8.42) (p. 301) |
| 半短軸 | [▶ 38:25](https://youtu.be/_vf2h6Poka8?t=2305) | Eq. (8.43) (p. 301) |

---

## 1. 解軌道方程

### 1.1 代入反平方引力

[▶ 00:30](https://youtu.be/_vf2h6Poka8?t=30)

這一集考慮**被束縛**的情形：

$$
0 > E \ge -\frac{\mu k^2}{2l^2}, \qquad l \ne 0
$$

也就是[第 52 集](52-keplers-first-law-orbit-types.md)的情形 ①（橢圓）和 ②（正圓）。

> 老師從這一集起，口頭的編號和第 52 集**相反**：第一種是雙曲線、第二種是拋物線、第三種是橢圓、第四種是正圓。筆記一律用第 52 集的 ①–④。

【口頭】$l = 0$ 時沒有轉動，粒子只在通過原點的直線上運動，要回到最初的方程另外分析。

由 $U = -\frac{k}{r}$（$k > 0$）得

$$
F\left(r\right) = -\frac{dU}{dr} = -\frac{k}{r^2}
$$

代入[第 51 集](51-differential-orbit-equation-and-spiral-example.md)的軌道方程：

$$
\frac{d^2}{d\theta^2}\left(\frac{1}{r}\right) + \frac{1}{r} = -\frac{\mu r^2}{l^2}F\left(r\right) = \frac{\mu k}{l^2}
$$

**$r^2$ 剛好消掉，右邊變成常數**。所以反平方力特別好解。

### 1.2 求解

[▶ 02:32](https://youtu.be/_vf2h6Poka8?t=152)

常數的微分是 0，所以可以把右邊的常數移進微分裡：

$$
\frac{d^2}{d\theta^2}\left(\frac{1}{r} - \frac{\mu k}{l^2}\right) + \left(\frac{1}{r} - \frac{\mu k}{l^2}\right) = 0
$$

把括號看成新的變數，這就是簡諧運動的方程，解是 cos 和 sin 的組合：

$$
\frac{1}{r} - \frac{\mu k}{l^2} = A\cos\theta + B\sin\theta
$$

**合成一個 cos**。提出 $\sqrt{A^2 + B^2}$：

$$
A\cos\theta + B\sin\theta = \sqrt{A^2 + B^2}\left(\underbrace{\frac{A}{\sqrt{A^2 + B^2}}}_{\cos\theta_0}\cos\theta + \underbrace{\frac{B}{\sqrt{A^2 + B^2}}}_{\sin\theta_0}\sin\theta\right) = \sqrt{A^2 + B^2}\cos\left(\theta - \theta_0\right)
$$

兩個係數的平方和是 1，所以一定可以寫成某個角的 cos 和 sin。

**去掉 $\theta_0$**：把座標軸轉一個適當的角度，就能讓 $\theta_0 = 0$。

所以 $\frac{1}{r} = \frac{\mu k}{l^2} + \left(\text{常數}\right)\cos\theta$。兩邊除以 $\frac{\mu k}{l^2}$，把新的常數重新叫做 $A$：

$$
\boxed{\frac{r_3}{r} = 1 + A\cos\theta, \qquad r_3 \equiv \frac{l^2}{\mu k} > 0}
$$

這就是**軌道方程**。$r_3$ 的量綱是長度，老師請大家自己驗證。它就是第 52 集的極小點 $\bar r$。

> 以下**不是逐字稿內容**，是依定義驗證 $r_3$ 的量綱：$l$ 是 $\left[ML^2T^{-1}\right]$；$k = -Ur$ 是能量乘長度，$\left[ML^3T^{-2}\right]$。
> $$\frac{\left[l^2\right]}{\left[\mu k\right]} = \frac{M^2L^4T^{-2}}{M\cdot ML^3T^{-2}} = L$$

---

## 2. 決定常數 A

[▶ 15:25](https://youtu.be/_vf2h6Poka8?t=925)

先假設 $A > 0$。

- **$\theta = 0$**：$\cos\theta = 1$，右邊最大，所以 $r$ **最小**，就是折返點 $r_1$。
- **$\theta = \pi$**：$\cos\theta = -1$，右邊最小，所以 $r$ **最大**，就是折返點 $r_2$。因為 $r$ 不能是負的，必須 $1 - A > 0$。

第 52 集已經求出兩個折返點，所以

$$
\begin{aligned}
\theta = 0: \quad \frac{1}{r_1} &= \frac{1 + A}{r_3} = \frac{\mu}{l^2}\left(k + \sqrt{k^2 + \frac{2El^2}{\mu}}\right) \\
\theta = \pi: \quad \frac{1}{r_2} &= \frac{1 - A}{r_3} = \frac{\mu}{l^2}\left(k - \sqrt{k^2 + \frac{2El^2}{\mu}}\right)
\end{aligned}
$$

**相減**（相加會把 $A$ 消掉）：

$$
\frac{2A}{r_3} = \frac{2\mu}{l^2}\sqrt{k^2 + \frac{2El^2}{\mu}} \quad\Longrightarrow\quad A = \frac{1}{k}\sqrt{k^2 + \frac{2El^2}{\mu}} = \sqrt{1 + \frac{2El^2}{\mu k^2}}
$$

確實不是負的，和一開始的假設一致。這個 $A$ 就是橢圓的**離心率**（偏心率，eccentricity），改寫成 $\varepsilon$：

$$
\boxed{\frac{r_3}{r} = 1 + \varepsilon\cos\theta, \qquad r_3 = \frac{l^2}{\mu k}, \qquad \varepsilon = \sqrt{1 + \frac{2El^2}{\mu k^2}} = \sqrt{1 - \frac{2\lvert E\rvert l^2}{\mu k^2}}}
$$

因為 $E < 0$，根號裡小於 1，所以

$$
0 \le \varepsilon < 1
$$

$\varepsilon = 0$ 時 $E$ 剛好是極小值，$r = r_3$ 是常數，也就是**半徑 $r_3$ 的正圓**。

> 【課本補充】課本把 $r_3$ 記成 $\alpha$，寫成 $\frac{\alpha}{r} = 1 + \varepsilon\cos\theta$，Eq. (8.41)；$2\alpha$ 叫做**正焦弦**（latus rectum）。$r$ 最小的點叫近日點（perihelion），最大的點叫遠日點（aphelion）。課本是直接積分 Eq. (8.38) 得到同樣的結果；老師覺得解微分方程比較容易，把積分留作習題。

---

## 3. 畫出軌道

[▶ 32:42](https://youtu.be/_vf2h6Poka8?t=1962)

代入幾個角度：

| $\theta$ | $r$ | |
|---|---|---|
| $0$ | $\frac{r_3}{1 + \varepsilon}$ | 最小 |
| $\frac{\pi}{2}$ | $r_3$ | |
| $\pi$ | $\frac{r_3}{1 - \varepsilon}$ | 最大 |
| $\frac{3\pi}{2}$ | $r_3$ | |

- 圖形**上下對稱**（$\cos\theta$ 對 $x$ 軸對稱）。
- 但對 $y$ 軸**左右不對稱**，因為原點（太陽）不在中心，而在橢圓**右邊的焦點**。中心在兩個焦點的正中間。

【口頭】大家比較熟的橢圓方程是 $\frac{x^2}{a^2} + \frac{y^2}{b^2} = 1$。把 $r = \sqrt{x^2 + y^2}$ 和 $\cos\theta = \frac{x}{r}$ 代入軌道方程，就能換成 $x$、$y$ 的形式，看出它是橢圓。

> 以下**不是逐字稿內容**，是依老師說的代法推導的（$0 \le \varepsilon < 1$）。
>
> $r_3 = r + \varepsilon r\cos\theta = r + \varepsilon x$，所以 $r = r_3 - \varepsilon x$。兩邊平方：
> $$x^2 + y^2 = r_3^2 - 2\varepsilon r_3x + \varepsilon^2x^2 \quad\Longrightarrow\quad \left(1 - \varepsilon^2\right)x^2 + 2\varepsilon r_3x + y^2 = r_3^2$$
> 令 $a = \frac{r_3}{1 - \varepsilon^2}$，配方：
> $$\left(1 - \varepsilon^2\right)\left(x + \varepsilon a\right)^2 + y^2 = r_3^2 + \frac{\varepsilon^2r_3^2}{1 - \varepsilon^2} = \frac{r_3^2}{1 - \varepsilon^2}$$
> $$\frac{\left(x + \varepsilon a\right)^2}{a^2} + \frac{y^2}{b^2} = 1, \qquad b = \frac{r_3}{\sqrt{1 - \varepsilon^2}}$$
> 是中心在 $\left(-\varepsilon a, 0\right)$ 的橢圓。$a^2 - b^2 = \varepsilon^2a^2$，所以焦點離中心 $\varepsilon a$，右邊的焦點剛好是原點。$a$、$b$ 也和第 4、5 節一致。

---

## 4. 半長軸

[▶ 36:45](https://youtu.be/_vf2h6Poka8?t=2205)

長軸就是最小的 $r$ 加最大的 $r$：

$$
2a = r_1 + r_2 = \frac{r_3}{1 + \varepsilon} + \frac{r_3}{1 - \varepsilon} = \frac{2r_3}{1 - \varepsilon^2}
$$

$$
\boxed{a = \frac{r_3}{1 - \varepsilon^2} \ge r_3}
$$

（正圓時等號成立。）

---

## 5. 半短軸

[▶ 38:25](https://youtu.be/_vf2h6Poka8?t=2305)

**想法**：軌道上一點離 $x$ 軸的高度是 $r\sin\theta$。半短軸 $b$ 就是這個高度的**最大值**。

所以要找

$$
\left.\frac{d}{d\theta}\left(r\sin\theta\right)\right|_{\theta = \theta_{\max}} = 0
$$

**小心陷阱**：不能只對 $\sin\theta$ 微分，得到 $r\cos\theta_{\max} = 0$、$\theta_{\max} = \frac{\pi}{2}$。因為 **$r$ 也是 $\theta$ 的函數**。

正確做法是先代入 $r = \frac{r_3}{1 + \varepsilon\cos\theta}$：

$$
\frac{d}{d\theta}\left(\frac{r_3\sin\theta}{1 + \varepsilon\cos\theta}\right) = r_3\frac{\cos\theta\left(1 + \varepsilon\cos\theta\right) + \varepsilon\sin^2\theta}{\left(1 + \varepsilon\cos\theta\right)^2} = r_3\frac{\cos\theta + \varepsilon}{\left(1 + \varepsilon\cos\theta\right)^2} = 0
$$

$$
\boxed{\cos\theta_{\max} = -\varepsilon}
$$

cos 是負的（或 0），所以上面的端點在**第二象限**，和圖相符；第三象限的是下面的端點。

取第二象限，$\sin\theta_{\max} = \sqrt{1 - \varepsilon^2}$：

$$
b = r\sin\theta_{\max} = \frac{r_3}{1 + \varepsilon\cos\theta_{\max}}\sin\theta_{\max} = \frac{r_3}{1 - \varepsilon^2}\sqrt{1 - \varepsilon^2} = a\sqrt{1 - \varepsilon^2}
$$

$$
\boxed{b = a\sqrt{1 - \varepsilon^2} = \frac{r_3}{\sqrt{1 - \varepsilon^2}} \le a}
$$

> 【課本補充】代入 $r_3$ 和 $\varepsilon$，課本 Eqs. (8.42)–(8.43) 得到
> $$a = \frac{k}{2\lvert E\rvert}, \qquad b = \frac{l}{\sqrt{2\mu\lvert E\rvert}}$$
> 半長軸**只由能量決定**，半短軸和能量、角動量都有關（這裡 $l$ 取大小）。

---

## 6. 一頁速查表

| 概念 / 主題 | 核心公式或結論 | 關鍵推導 / 物理意義 |
|---|---|---|
| 要解的方程 | $\frac{d^2}{d\theta^2}\frac{1}{r} + \frac{1}{r} = \frac{\mu k}{l^2}$ | 反平方力讓 $r^2$ 消掉 |
| 解法 | 把常數移進微分裡 | 變成簡諧運動的方程 |
| 軌道方程 | $\frac{r_3}{r} = 1 + \varepsilon\cos\theta$ | 轉動座標軸，使 $\theta_0 = 0$ |
| 長度常數 | $r_3 = \frac{l^2}{\mu k}$ | 就是 $\bar r$；正圓的半徑 |
| 離心率 | $\varepsilon = \sqrt{1 + \frac{2El^2}{\mu k^2}}$ | $\frac{1}{r_1}$ 減 $\frac{1}{r_2}$ |
| 最近、最遠 | $r_1 = \frac{r_3}{1 + \varepsilon}$，$r_2 = \frac{r_3}{1 - \varepsilon}$ | $\theta = 0$ 和 $\pi$ |
| 太陽的位置 | 橢圓的一個焦點 | 就是原點 |
| 半長軸 | $a = \frac{r_3}{1 - \varepsilon^2}$ | $2a = r_1 + r_2$ |
| 半短軸 | $b = a\sqrt{1 - \varepsilon^2}$ | $r\sin\theta$ 的最大值，$\cos\theta_{\max} = -\varepsilon$ |

---

## 7. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 軌道方程的形狀 | [第 55 集（3-2）](55-conic-sections-in-the-plane.md)：關於平面中的二次曲線 |
| $a$、$b$ 的關係 | [第 56 集（3-3）](56-keplers-third-law-and-closed-orbits.md)：第三定律與軌道的封閉性 |

---

## 附：本集一句話總結

> **反平方引力代入軌道方程後，解就是 $\frac{r_3}{r} = 1 + \varepsilon\cos\theta$；當 $E < 0$ 時 $0 \le \varepsilon < 1$，軌道是橢圓（或正圓），太陽在一個焦點上。**

---

*筆記依據林立教授「理論力學（二）」3-1 錄影逐字稿（whisper large-v3-turbo，50:50）、黑板影格與 `Thornton & Marion`（5th ed.）§8.7 整理。*
