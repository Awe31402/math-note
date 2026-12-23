---
course: 理論力學（一）（中興大學物理系，林立）
episode: 40
lecture: 13-3（拉氏力學例題六七）
date: —
video: https://youtu.be/AUE_-h1LcMY
notes: 課本 `Thornton & Marion` Ch. 7 §7.4 Example 7.5 (pp. 242–243)、Example 7.7 (pp. 245–247)
---

# 第 40 集 · 13-3：拉氏力學例題六七 [▶ 影片](https://youtu.be/AUE_-h1LcMY)

← 上一集：[39](39-spherical-pendulum-and-accelerating-pendulum.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[41](41-lagrangian-examples-rolling-disk-and-wedge.md) →

> **課程**：理論力學（一）（Classical Mechanics I），國立中興大學物理系 — 第 40 集
> **講者**：林立教授
> **來源**：YouTube 錄影逐字稿（44:43，whisper large-v3-turbo）＋ 黑板影格核對 ＋ 課本 `Thornton & Marion`（5th ed.）§7.4 Examples 7.5, 7.7, pp. 242–247
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「拉氏力學」聽成「拉斯力學／拉勢力學」、「支點」聽成「居點／區點／肢體」、「單擺」聽成「幹板／單板／單白」、「擺繩」聽成「板生」、「鉛直」聽成「牽直／牽制」、「逆時針」聽成「反直針」、「耗散」聽成「好散」、「慣性系」聽成「冠性系／外星式」、「動能項」聽成「重能像」、「位能（勢能）」聽成「視能／弒能」、「顯含時間」聽成「顯含數／顯函數」、「保守系統」聽成「高速系統」、「哈密頓力學」聽成「康律症力學」、「非慣性效應」聽成「非冠性效率」、「載珠弦」聽成「如弦」、「質點」聽成「指點／值點」、「非線性」聽成「非信心」、「例題」聽成「立體」、「做功」聽成「做工」、「負功」聽成「復工」、「靜摩擦力」聽成「近摩擦力」、「EL 方程」聽成「Oil-LaGrange／Olelegrand」、「$\dot\phi$」聽成「P dot／Phe dot」、「$\phi$」聽成「V／非」等。12:29–17:21、23:56–27:21、31:38–36:41、39:48–42:11 是寫黑板的空檔，字幕為雜訊，略過。以下正文依黑板影格還原，不再逐處標註。

> 這集做兩題，共同點是：**有外在機具強迫系統的一部分做等角速率轉動**。被強迫的那個量是已知的，所以不算自由度，兩題都只剩**一個**自由度。做法都是先寫直角坐標，再代進動能。

---

## 目錄

- [0. 這堂課怎麼進行](#0-這堂課怎麼進行)
- [1. 例題六：支點在圓上轉動的單擺](#1-例題六支點在圓上轉動的單擺)
  - [1.1 列式](#11-列式)
  - [1.2 運動方程](#12-運動方程)
- [2. 例題七：轉動的拋物線載珠弦](#2-例題七轉動的拋物線載珠弦)
  - [2.1 數自由度](#21-數自由度)
  - [2.2 列式](#22-列式)
  - [2.3 運動方程](#23-運動方程)
- [3. 例題八預告：純滾動和摩擦力](#3-例題八預告純滾動和摩擦力)
- [4. 一頁速查表](#4-一頁速查表)
- [5. 與後續集數的連結](#5-與後續集數的連結)

---

## 0. 這堂課怎麼進行

| 步驟 | 影片 | 對應課本（Thornton & Marion 5th ed.） |
|---|---|---|
| 例題六：支點在圓上轉動的單擺 | [▶ 00:00](https://youtu.be/AUE_-h1LcMY?t=0) | Example 7.5, Eqs. (7.32)–(7.35) (pp. 242–243) |
| 例題七：轉動的拋物線載珠弦 | [▶ 17:21](https://youtu.be/AUE_-h1LcMY?t=1041) | Example 7.7, Eqs. (7.43)–(7.50) (pp. 245–247) |
| 例題八預告：純滾動和摩擦力 | [▶ 42:11](https://youtu.be/AUE_-h1LcMY?t=2531) | 【口頭】 |

---

## 1. 例題六：支點在圓上轉動的單擺

### 1.1 列式

[▶ 00:00](https://youtu.be/AUE_-h1LcMY?t=0)

**題目**：鉛直面上有一個固定的圓，半徑 $a$。外在機具強迫單擺的支點沿著圓周，以等角速率 $\omega$ 逆時針轉動。擺長 $l$ 固定，擺錘質量 $m$，假設無耗散。

**原點放哪裡？** EL 方程和牛頓第二運動定律一樣，只能用在**慣性系**。支點在做圓周運動，所以不能拿支點當原點。原點要放在**圓心**，它相對於地面不動。

$x$ 軸水平向右，$y$ 軸**鉛直向上**，$\theta$ 是擺繩和鉛直向下方向的夾角：

$$
\begin{cases}
x = a\cos\omega t + l\sin\theta \\
y = a\sin\omega t - l\cos\theta
\end{cases}
\quad\Longrightarrow\quad
\begin{cases}
\dot x = -a\omega\sin\omega t + l\dot\theta\cos\theta \\
\dot y = a\omega\cos\omega t + l\dot\theta\sin\theta
\end{cases}
$$

**動能**：平方相加，交叉項用差角公式合併，

$$
\begin{aligned}
KE &= \frac{1}{2}m\left[a^2\omega^2 + l^2\dot\theta^2 + 2al\omega\dot\theta\left(\sin\theta\cos\omega t - \cos\theta\sin\omega t\right)\right] \\
&= \frac{1}{2}m\left[a^2\omega^2 + l^2\dot\theta^2 + 2al\omega\dot\theta\sin\left(\theta - \omega t\right)\right]
\end{aligned}
$$

**位能**：$y$ 軸向上，所以 $U = mgy$，前面沒有負號。

$$
\boxed{L = \frac{1}{2}m\left[a^2\omega^2 + l^2\dot\theta^2 + 2al\omega\dot\theta\sin\left(\theta - \omega t\right)\right] - mg\left(a\sin\omega t - l\cos\theta\right)}
$$

**$L$ 顯含時間 $t$**（[▶ 05:13](https://youtu.be/AUE_-h1LcMY?t=313)）：$L = L\left(\theta, \dot\theta; t\right)$。老師說這是**非保守系統，能量不守恆**，因為外在機具要維持支點等速率轉動，會送能量進來。$L$ 顯含 $t$ 和能量不守恆為什麼有關，等講到哈密頓力學會看得很清楚。

### 1.2 運動方程

[▶ 06:45](https://youtu.be/AUE_-h1LcMY?t=405)

支點的運動是外面給定的，不影響自由度，所以真正的自由度只有 $\theta$ 一個。

先算 $\frac{\partial L}{\partial\dot\theta}$，再對時間微分。小心第二項的 $\sin\left(\theta - \omega t\right)$ 也隨時間變，要用連鎖律：

$$
\frac{\partial L}{\partial\dot\theta} = ml^2\dot\theta + mal\omega\sin\left(\theta - \omega t\right)
$$

$$
\frac{d}{dt}\frac{\partial L}{\partial\dot\theta} = ml^2\ddot\theta + mal\omega\left(\dot\theta - \omega\right)\cos\left(\theta - \omega t\right)
$$

再算對 $\theta$ 的偏微分，動能和位能都有貢獻：

$$
\frac{\partial L}{\partial\theta} = mal\omega\dot\theta\cos\left(\theta - \omega t\right) - mgl\sin\theta
$$

兩式相減，$mal\omega\dot\theta\cos\left(\theta - \omega t\right)$ 剛好消掉：

$$
\boxed{ml^2\ddot\theta - mal\omega^2\cos\left(\theta - \omega t\right) + mgl\sin\theta = 0}
$$

- **檢查特例**：$\omega = 0$ 時中間那項消失，回到普通單擺。
- **中間那項**是**非慣性效應項**，因為支點在做等角速率圓周運動。有了它，方程就不好解。

這題的重點只在把運動方程寫出來，課堂沒有求解。

> 【課本補充】課本 Example 7.5 的結果是 Eq. (7.35) $\ddot\theta = \dfrac{\omega^2a}{b}\cos\left(\theta - \omega t\right) - \dfrac{g}{b}\sin\theta$，課本的 $b$ 就是課堂的 $l$，兩者相同。

---

## 2. 例題七：轉動的拋物線載珠弦

### 2.1 數自由度

[▶ 17:21](https://youtu.be/AUE_-h1LcMY?t=1041)

**題目**：一條鋼線彎成拋物線 $z = cs^2$（$c$ 是正的常數，$s = \sqrt{x^2 + y^2}$），頂點在原點，開口向上。外在機具強迫它繞鉛直的 $z$ 軸以等角速率 $\omega$ 轉動。質量 $m$ 的質點只能在鋼線上運動，假設無耗散。求運動方程。

用圓柱坐標 $\left(s, \phi, z\right)$ 和方法一，先數真正的自由度：

| 步驟 | 原因 | 剩下的自由度 |
|---|---|---|
| 空間中的一個質點 | $s$、$\phi$、$z$ | 3 |
| 去掉 $z$ | 質點在鋼線上，$z = cs^2$ | 2 |
| 去掉 $\phi$ | 鋼線被強迫轉動，$\dot\phi = \omega$ | **1**（只剩 $s$） |

【口頭】第二步容易漏掉。表面上看是兩個自由度，但 $\phi$ 早就被外在機具決定了。

由 $\dot\phi = \omega$ 得 $\phi\left(t\right) = \phi\left(0\right) + \omega t$。把 $x$、$y$ 軸轉到適當的方向，就能取 $\phi\left(0\right) = 0$，不失一般性。

### 2.2 列式

[▶ 27:21](https://youtu.be/AUE_-h1LcMY?t=1641)

沒有把握直接寫動能時，就先規規矩矩寫直角坐標：

$$
\begin{cases}
x = s\cos\omega t \\
y = s\sin\omega t \\
z = cs^2
\end{cases}
\quad\Longrightarrow\quad
\begin{cases}
\dot x = \dot s\cos\omega t - \omega s\sin\omega t \\
\dot y = \dot s\sin\omega t + \omega s\cos\omega t \\
\dot z = 2cs\dot s
\end{cases}
$$

平方相加，$\dot x^2 + \dot y^2$ 的交叉項互相抵消：

$$
KE = \frac{1}{2}m\left(\dot s^2 + s^2\omega^2 + 4c^2s^2\dot s^2\right), \qquad U = mgz = mgcs^2
$$

$$
\boxed{L = \frac{1}{2}m\left(\dot s^2 + s^2\omega^2 + 4c^2s^2\dot s^2\right) - mgcs^2}
$$

### 2.3 運動方程

[▶ 37:46](https://youtu.be/AUE_-h1LcMY?t=2266)

$$
\frac{\partial L}{\partial\dot s} = m\dot s + 4mc^2s^2\dot s
$$

對時間微分時，$s^2$ 和 $\dot s$ 都會變，所以第二項分成兩項：

$$
\frac{d}{dt}\frac{\partial L}{\partial\dot s} = m\ddot s + 4mc^2s^2\ddot s + 8mc^2s\dot s^2
$$

$$
\frac{\partial L}{\partial s} = ms\omega^2 + 4mc^2s\dot s^2 - 2mgcs
$$

相減時，$8 - 4 = 4$，所以 $\dot s^2$ 項沒有完全消掉：

$$
m\ddot s + 4mc^2s^2\ddot s + 4mc^2s\dot s^2 - ms\omega^2 + 2mgcs = 0
$$

除以 $m$ 並整理：

$$
\boxed{\left(1 + 4c^2s^2\right)\ddot s = s\left(\omega^2 - 2gc\right) - 4c^2s\dot s^2}
$$

> **板書更正**：黑板最後一行的右邊多寫了一項 $-4c^2s^2\ddot s$（板書的點看起來像 $\dot s$）。這一項已經移到左邊、併進 $\left(1 + 4c^2s^2\right)\ddot s$，不該再出現一次。上面的式子由黑板的倒數第二式推出，也和課本 Eq. (7.49) 相同（老師已於[第 41 集第 1 節](41-lagrangian-examples-rolling-disk-and-wedge.md#1-更正第-40-集例題七的板書)正式更正）。

這是高度**非線性**的方程，課堂不求解；老師說這屬於非線性物理導論的內容。

> 【課本補充】課本 Example 7.7（$r$ 就是課堂的 $s$）多問一句：質點要在半徑 $R$ 的圓上穩穩地轉，$c$ 要多大？令 $s = R$、$\dot s = \ddot s = 0$，得到 $R\left(2gc - \omega^2\right) = 0$，所以
> $$c = \frac{\omega^2}{2g}$$
> 課本提醒：要**先**求出運動方程，**再**代 $s = R$；一開始就在 $L$ 裡代入是錯的。

---

## 3. 例題八預告：純滾動和摩擦力

[▶ 42:11](https://youtu.be/AUE_-h1LcMY?t=2531)

**題目**：質量均勻分布的圓盤（或圓柱、圓球），沿著固定在地面的斜面向下**純滾動**。

純滾動一定要有**靜摩擦力**。接觸點在每個瞬間都沒有相對滑動，所以靜摩擦力**不做功**。

問題來了：摩擦力不是保守力，拉氏力學照道理描述不了它。以前的說法是，先寫出 EL 方程，再用人為的方式把非保守力加進去。但不是所有摩擦力都這樣處理，要分兩類：

- **做負功**的摩擦力。
- **不做功**的摩擦力。

兩類的處理方式不同，這是下一週的重點。

---

## 4. 一頁速查表

| 概念 / 主題 | 核心公式或結論 | 關鍵推導 / 物理意義 |
|---|---|---|
| 原點的選法 | 放在慣性系裡不動的點 | EL 方程只能用在慣性系，不能用轉動的支點 |
| 被強迫的運動 | 不算自由度 | $\phi = \omega t$ 是已知函數 |
| 例題六的 $L$ | $\frac{1}{2}m\left[a^2\omega^2 + l^2\dot\theta^2 + 2al\omega\dot\theta\sin\left(\theta - \omega t\right)\right] - mg\left(a\sin\omega t - l\cos\theta\right)$ | 先寫 $x$、$y$，再用差角公式合併 |
| 例題六的方程 | $ml^2\ddot\theta - mal\omega^2\cos\left(\theta - \omega t\right) + mgl\sin\theta = 0$ | $\omega = 0$ 回到單擺 |
| $L$ 顯含 $t$ | 例題六能量不守恆 | 外在機具送能量進來 |
| 例題七的 $L$ | $\frac{1}{2}m\left(\dot s^2 + s^2\omega^2 + 4c^2s^2\dot s^2\right) - mgcs^2$ | 用 $z = cs^2$、$\dot\phi = \omega$ 消到只剩 $s$ |
| 例題七的方程 | $\left(1 + 4c^2s^2\right)\ddot s = s\left(\omega^2 - 2gc\right) - 4c^2s\dot s^2$ | 對 $4mc^2s^2\dot s$ 微分要用乘法律 |
| 摩擦力 | 分做負功和不做功兩類 | 純滾動的靜摩擦力不做功 |

---

## 5. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 例題八：圓盤在斜面上純滾動，兩類摩擦力 | 老師說下一週開始講 |
| $L$ 顯含 $t$ 時，能量守不守恆 | 之後的哈密頓力學 |

---

## 附：本集一句話總結

> **外在機具強迫的運動是已知的，不算自由度；先在慣性系裡寫出直角坐標，再代進動能和位能，運動方程就能一步一步算出來。**

---

*筆記依據林立教授「理論力學（一）」13-3 錄影逐字稿（whisper large-v3-turbo，44:43）、黑板影格與 `Thornton & Marion`（5th ed.）§7.4 整理。*
