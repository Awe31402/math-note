---
course: 理論力學（一）（中興大學物理系，林立）
episode: 38
lecture: 13-1（拉氏力學例題三四）
date: —
video: https://youtu.be/r6dmCU2wCPs
notes: 課本 `Thornton & Marion` Ch. 7 §7.4 Example 7.4 (pp. 240–242)
---

# 第 38 集 · 13-1：拉氏力學例題三四 [▶ 影片](https://youtu.be/r6dmCU2wCPs)

← 上一集：[37](37-lagrangian-example-inverted-cone.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[39](39-spherical-pendulum-and-accelerating-pendulum.md) →

> **課程**：理論力學（一）（Classical Mechanics I），國立中興大學物理系 — 第 38 集
> **講者**：林立教授
> **來源**：YouTube 錄影逐字稿（59:58，whisper large-v3-turbo）＋ 黑板影格核對 ＋ 課本 `Thornton & Marion`（5th ed.）§7.4 Example 7.4, pp. 240–242
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課堂討論】` 講者問、學生答
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「守恆量」聽成「手衡量／手橫量／手同量／手棚量／受恆量」、「倒置的圓錐」聽成「導致的圓錐」、「不定乘子」聽成「不定層子」、「鉛直」聽成「牽直／千直」、「質點」聽成「值點／直點／指點」、「位能（勢能）」聽成「適能」、「量綱」聽成「量剛／量缸／量高／兩號」、「拉氏量」聽成「拉適量／拉攝像／拉數量」、「球面擺」聽成「球面板／球面白」、「傅科擺」聽成「復刻板」、「擺錘」聽成「擺垂」、「擺繩」聽成「百繩」、「球對稱」聽成「求對稱」、「銳角」聽成「ray 角」、「慣性系」聽成「關係」、「$\dot\phi$」聽成「C dot／V 道／非道／3 dot」、「$\cot\alpha$」聽成「Cotangin／cosl」、「習題」聽成「系統／細題／習其」、「張力」聽成「張立／团圈」、「變號」聽成「變好」等。21:32–23:32、25:04–28:01、30:37–36:18、43:53–44:53、46:00–49:20、52:27–54:42、57:52–59:22 是寫黑板的空檔，字幕為雜訊，略過。以下正文依黑板影格還原，不再逐處標註。

> 前半段把**倒置圓錐**這題做完，並說明不定乘子 $\lambda$ 和正向力的關係：差一個負號或一個因子不用太計較，因為限制條件有無窮多種寫法。後半段開始**球面擺**。兩題的骨架一樣：先找**兩個守恆量**，再用它們分析運動。

---

## 目錄

- [0. 這堂課怎麼進行](#0-這堂課怎麼進行)
- [1. 例題三，方法二收尾](#1-例題三方法二收尾)
  - [1.1 複習](#11-複習)
  - [1.2 定量求解](#12-定量求解)
  - [1.3 不定乘子和正向力](#13-不定乘子和正向力)
- [2. 例題三，方法一](#2-例題三方法一)
- [3. 例題四：球面擺](#3-例題四球面擺)
  - [3.1 列式](#31-列式)
  - [3.2 第一個守恆量](#32-第一個守恆量)
  - [3.3 第二個守恆量](#33-第二個守恆量)
- [4. 一頁速查表](#4-一頁速查表)
- [5. 與後續集數的連結](#5-與後續集數的連結)

---

## 0. 這堂課怎麼進行

| 步驟 | 影片 | 對應課本（Thornton & Marion 5th ed.） |
|---|---|---|
| 更正第 36 集例題二的板書 | [▶ 00:00](https://youtu.be/r6dmCU2wCPs?t=0) | — |
| 倒置圓錐：方法二收尾 | [▶ 01:37](https://youtu.be/r6dmCU2wCPs?t=97) | 【口頭】 |
| 不定乘子和正向力 | [▶ 08:24](https://youtu.be/r6dmCU2wCPs?t=504) | 【口頭】 |
| 倒置圓錐：方法一 | [▶ 16:55](https://youtu.be/r6dmCU2wCPs?t=1015) | Example 7.4, Eqs. (7.26)–(7.31) (pp. 240–242) |
| 球面擺 | [▶ 36:18](https://youtu.be/r6dmCU2wCPs?t=2178) | 【口頭】 |

**更正**：[第 36 集](36-lagrangian-examples-pendulum-and-hemisphere.md)例題二（半圓軌道）的第二條方程，黑板寫成 $\frac{d}{dt}\left(ms\dot\theta^2\right)$，正確是 $\frac{d}{dt}\left(ms^2\dot\theta\right)$，因為它來自 $\frac{\partial\tilde L}{\partial\dot\theta}$。第 36 集的筆記已經寫成正確的式子。

---

## 1. 例題三，方法二收尾

### 1.1 複習

[▶ 01:37](https://youtu.be/r6dmCU2wCPs?t=97)

**題目**：質量 $m$ 的質點在光滑的倒置圓錐面上運動，圓錐的半頂角是 $\alpha$。用圓柱坐標 $\left(s, \phi, z\right)$，限制條件是 $s - z\tan\alpha = 0$。

上一集用方法二得到三個結果：

$$
\lambda = -mg\sin\alpha\cos\alpha - \frac{\ell_0^2}{ms^3}\cos^2\alpha
$$

$$
\ell_0 = ms^2\dot\phi = \text{常數}, \qquad \frac{1}{2}m\dot s^2 + U_{\text{eff}}\left(s\right) = E = \text{常數}
$$

$$
U_{\text{eff}}\left(s\right) = \frac{\ell_0^2}{2ms^2}\sin^2\alpha + mgs\sin\alpha\cos\alpha
$$

**定性分析**（$\ell_0 \ne 0$）：
- $U_{\text{eff}}$ 的曲線像一個碗，所以 $s$ 在 $s_{\min}$ 和 $s_{\max}$ 之間來回，$z$ 也跟著上下來回。
- $\ell_0$ 是常數，所以 $\dot\phi$ **不變號**：質點繞 $z$ 軸打圈的方向始終一樣。

> 以下**不是逐字稿內容**，是老師留的習題（$\ell_0 = 0$ 時怎麼運動？），依上面的式子推論：$\dot\phi = 0$，質點不打圈，只沿著圓錐面上的一條直線運動。$U_{\text{eff}} = mgs\sin\alpha\cos\alpha$ 變成斜直線，碗的左壁不見了，所以沒有 $s_{\min}$，質點最後會滑到圓錐的頂點。

### 1.2 定量求解

[▶ 04:11](https://youtu.be/r6dmCU2wCPs?t=251)

由第二個守恆量解出 $\dot s$，再分離變數：

$$
\dot s = \pm\sqrt{\frac{2}{m}\left[E - U_{\text{eff}}\left(s\right)\right]} \quad\Longrightarrow\quad dt = \pm\frac{ds}{\sqrt{\frac{2}{m}\left[E - U_{\text{eff}}\left(s\right)\right]}}
$$

原則上（積分不一定好做）可以一路算到底：

1. 積分得到 $t\left(s\right)$，反過來就是 $s\left(t\right)$。
2. 限制條件給出 $z\left(t\right) = s\left(t\right)\cot\alpha$。
3. $\dot\phi = \dfrac{\ell_0}{ms^2}$，積分得到 $\phi\left(t\right)$。
4. 把 $s\left(t\right)$ 代入 $\lambda$ 的式子，得到限制力。

**思考問題**（[▶ 07:18](https://youtu.be/r6dmCU2wCPs?t=438)）：上一集得到 $m\ddot s - \dfrac{\ell_0^2}{ms^3} - \lambda = 0$ 之後，為什麼不直接乘上 $\dot s$ 找守恆量，而要先辛苦求出 $\lambda$？老師沒有給答案，只說答案已經寫在黑板上。

> 以下**不是逐字稿內容**，是依 $\lambda$ 的式子推論的：$\lambda$ **不是常數**，它會隨 $s$ 改變。所以 $\lambda\dot s$ 不等於 $\frac{d}{dt}\left(\lambda s\right)$，不能直接寫成全微分。要先把 $\lambda$ 寫成 $s$ 的函數，才積得出來。

### 1.3 不定乘子和正向力

[▶ 08:24](https://youtu.be/r6dmCU2wCPs?t=504)

比較鉛直方向的兩條方程。正向力 $N$ 垂直於圓錐面，鉛直向上的分量是 $N\sin\alpha$：

$$
\begin{cases}
\text{牛頓力學：} & m\ddot z = -mg + N\sin\alpha \\
\text{拉氏力學：} & m\ddot z = -mg - \lambda\tan\alpha
\end{cases}
\quad\Longrightarrow\quad \boxed{\lambda = -N\cos\alpha}
$$

$\lambda$ 不剛好等於正向力，差一個負號和一個因子。老師說**不要太計較**，因為限制條件有很多種寫法：

| 限制條件的寫法 | 對應的 $\lambda$ |
|---|---|
| $s - z\tan\alpha = 0$（上一集用的） | $-N\cos\alpha$ |
| $z\tan\alpha - s = 0$ | $+N\cos\alpha$ |
| $s\cot\alpha - z = 0$ | $-N\sin\alpha$ |
| $z - s\cot\alpha = 0$ | $+N\sin\alpha$ |
| $s\cos\alpha - z\sin\alpha = 0$ | $-N$ |
| $z\sin\alpha - s\cos\alpha = 0$ | $+N$，**剛好就是正向力** |

（表中的寫法是課堂列的；右欄除了第一列和最後一列，是依「$\lambda\frac{\partial g}{\partial z} = N\sin\alpha$」算出來的。）

每一項再同乘一個不為零的常數，就又是一種寫法，所以有**無窮多種**。

【課堂討論】老師寫最後一種時，$\sin\alpha$ 和 $\cos\alpha$ 寫反了，被同學發現，老師笑說是故意寫錯的。

**但是量綱要注意**（[▶ 14:43](https://youtu.be/r6dmCU2wCPs?t=883)）：$\lambda g$ 要加到 $L$ 上，所以量綱是能量。
- 限制條件 $g$ 的量綱是**長度**時，$\lambda$ 的量綱才是**力**。
- 寫成 $s^2 - z^2\tan^2\alpha = 0$ 也對，但 $\lambda$ 的量綱就不是力了。
- 這就是第 36 集單擺得到 $\lambda = -\frac{T}{2l}$ 的原因：當時用的是 $x^2 + y^2 - l^2 = 0$。

---

## 2. 例題三，方法一

[▶ 16:55](https://youtu.be/r6dmCU2wCPs?t=1015)

**做法**：一開始就用限制條件 $z = s\cot\alpha$ 消去 $z$，只剩兩個真正的自由度 $s$、$\phi$。因為 $1 + \cot^2\alpha = \csc^2\alpha$，

$$
L = \frac{1}{2}m\left(\dot s^2\csc^2\alpha + s^2\dot\phi^2\right) - mgs\cot\alpha
$$

**第一個守恆量**：$L$ 裡沒有 $\phi$，所以 $\frac{\partial L}{\partial\phi} = 0$，

$$
\frac{\partial L}{\partial\dot\phi} = ms^2\dot\phi = \text{常數} \equiv \ell_0
$$

【口頭】**用量綱認出它是什麼**：$L$ 是能量，$\dot\phi$ 是「時間分之一」，相除得到能量 × 時間，就是**角動量**的量綱。它是質點繞 $z$ 軸的角動量。

**第二個守恆量**：$s$ 的方程是

$$
m\ddot s\csc^2\alpha - ms\dot\phi^2 + mg\cot\alpha = 0
$$

用 $\dot\phi = \frac{\ell_0}{ms^2}$ 代入，再同乘 $\sin^2\alpha$：

$$
m\ddot s - \frac{\ell_0^2}{ms^3}\sin^2\alpha + mg\sin\alpha\cos\alpha = 0
$$

兩邊同乘 $\dot s$，變成全微分：

$$
\frac{d}{dt}\left(\frac{1}{2}m\dot s^2 + \frac{\ell_0^2}{2ms^2}\sin^2\alpha + mgs\sin\alpha\cos\alpha\right) = 0
$$

括號就是守恆量 $E$，和方法二完全一樣。之後的定性、定量分析也都相同。

老師提醒，$E$ 的量綱是能量，但**未必是總能量**。

> 以下**不是逐字稿內容**，是依上面的式子推論的：真正的總能量是 $\frac{1}{2}m\left(\dot s^2\csc^2\alpha + s^2\dot\phi^2\right) + mgs\cot\alpha$，乘上 $\sin^2\alpha$ 剛好就是 $E$。所以 $E = \sin^2\alpha \times \text{總能量}$，兩者只差一個常數倍，都守恆。

> 【課本補充】課本 Example 7.4 用的就是方法一，$r$、$\theta$ 對應課堂的 $s$、$\phi$。課本 Eq. (7.31) $\ddot r - r\dot\theta^2\sin^2\alpha + g\sin\alpha\cos\alpha = 0$ 就是上面 $s$ 的方程。課本說 §8.10 會再詳細討論這個運動。

---

## 3. 例題四：球面擺

### 3.1 列式

[▶ 36:18](https://youtu.be/r6dmCU2wCPs?t=2178)

**球面擺（spherical pendulum）**：擺錘不限制在一個鉛直面內，可以在以支點為球心、擺長 $l$ 為半徑的下半球面上到處走。科學館裡的傅科擺就是球面擺。

這裡忽略摩擦、空氣阻力和地球自轉，所以是保守系統。不求張力，所以用**方法一**，直接令擺長 $l$ 是常數。

**坐標**：原點在支點，$z$ 軸向上，用球坐標。注意 $\theta$ 的選法：
- 標準的球坐標，$\theta$ 從 $+z$ 軸量起，在這裡會是鈍角。
- 為了方便，這裡的 $\theta$ 從**鉛直向下**量起，是**銳角**。

真正的自由度有兩個，$\theta$ 和 $\phi$：

$$
KE = \frac{1}{2}m\left(l^2\dot\theta^2 + l^2\sin^2\theta\,\dot\phi^2\right), \qquad U = -mgl\cos\theta
$$

$$
\boxed{L = \frac{1}{2}ml^2\left(\dot\theta^2 + \sin^2\theta\,\dot\phi^2\right) + mgl\cos\theta}
$$

【口頭】黑板第一次寫漏了 $l$，老師說一檢查量綱就能發現。

### 3.2 第一個守恆量

[▶ 41:39](https://youtu.be/r6dmCU2wCPs?t=2499)

$L$ 裡沒有 $\phi$，因為整個問題對 $z$ 軸有**軸對稱**。所以

$$
\boxed{\frac{\partial L}{\partial\dot\phi} = ml^2\sin^2\theta\,\dot\phi = \text{常數} \equiv \ell_0}
$$

它是擺錘繞 $z$ 軸的角動量。和圓錐那題一樣，$\dot\phi$ **不變號**：
- 繞 $z$ 軸的轉動方向，從頭到尾不會改變。
- 和 $z$ 軸的夾角 $\theta$ 則可以來回變化。

### 3.3 第二個守恆量

[▶ 49:20](https://youtu.be/r6dmCU2wCPs?t=2960)

$\theta$ 的方程，兩個微分是

$$
\frac{\partial L}{\partial\dot\theta} = ml^2\dot\theta, \qquad \frac{\partial L}{\partial\theta} = ml^2\sin\theta\cos\theta\,\dot\phi^2 - mgl\sin\theta
$$

所以

$$
ml^2\ddot\theta - ml^2\sin\theta\cos\theta\,\dot\phi^2 + mgl\sin\theta = 0
$$

用 $\dot\phi = \dfrac{\ell_0}{ml^2\sin^2\theta}$ 消去 $\dot\phi$：

$$
ml^2\ddot\theta - \frac{\ell_0^2\cos\theta}{ml^2\sin^3\theta} + mgl\sin\theta = 0
$$

兩邊同乘 $\dot\theta$，每一項都變成全微分：

| 原來的項 × $\dot\theta$ | 等於 |
|---|---|
| $ml^2\dot\theta\ddot\theta$ | $\frac{d}{dt}\left(\frac{1}{2}ml^2\dot\theta^2\right)$ |
| $-\frac{\ell_0^2\cos\theta}{ml^2\sin^3\theta}\dot\theta$ | $\frac{d}{dt}\left(\frac{\ell_0^2}{2ml^2\sin^2\theta}\right)$ |
| $mgl\sin\theta\,\dot\theta$ | $\frac{d}{dt}\left(-mgl\cos\theta\right)$ |

【口頭】不確定時，就從右邊微分回去驗證。老師就是這樣確認分母的 $2$ 要保留。

所以第二個守恆量是

$$
\boxed{\frac{1}{2}ml^2\dot\theta^2 + \frac{\ell_0^2}{2ml^2\sin^2\theta} - mgl\cos\theta = \text{常數}}
$$

> 以下**不是逐字稿內容**，是依上面的式子推論的：把 $\ell_0$ 換回 $\dot\phi$，中間那項就是 $\frac{1}{2}ml^2\sin^2\theta\,\dot\phi^2$。所以這個守恆量剛好等於 $KE + U$，這一次**真的是總能量**，和圓錐那題差一個常數倍的情況不同。

課堂到這裡下課，定性分析留到下一集。

---

## 4. 一頁速查表

| 概念 / 主題 | 核心公式或結論 | 關鍵推導 / 物理意義 |
|---|---|---|
| 圓錐，方法一的 $L$ | $\frac{1}{2}m\left(\dot s^2\csc^2\alpha + s^2\dot\phi^2\right) - mgs\cot\alpha$ | 用 $z = s\cot\alpha$ 消去 $z$ |
| 圓錐，兩個守恆量 | $\ell_0 = ms^2\dot\phi$，$E = \frac{1}{2}m\dot s^2 + U_{\text{eff}}\left(s\right)$ | $L$ 沒有 $\phi$；$s$ 的方程同乘 $\dot s$ |
| 圓錐的有效位能 | $\frac{\ell_0^2}{2ms^2}\sin^2\alpha + mgs\sin\alpha\cos\alpha$ | $\ell_0 \ne 0$ 時 $s$ 在兩個值之間來回 |
| 定量求解 | $dt = \pm\frac{ds}{\sqrt{\frac{2}{m}\left[E - U_{\text{eff}}\right]}}$ | 積分得 $s\left(t\right)$，再得 $z$、$\phi$、$\lambda$ |
| $\lambda$ 和正向力 | $\lambda = -N\cos\alpha$（$g = s - z\tan\alpha$） | 比較 $z$ 方向的方程 |
| $\lambda$ 的量綱 | $g$ 是長度時，$\lambda$ 才是力 | $\lambda g$ 的量綱是能量 |
| 球面擺的 $L$ | $\frac{1}{2}ml^2\left(\dot\theta^2 + \sin^2\theta\,\dot\phi^2\right) + mgl\cos\theta$ | $\theta$ 從鉛直向下量起 |
| 球面擺，兩個守恆量 | $\ell_0 = ml^2\sin^2\theta\,\dot\phi$，$\frac{1}{2}ml^2\dot\theta^2 + \frac{\ell_0^2}{2ml^2\sin^2\theta} - mgl\cos\theta$ | 軸對稱；$\theta$ 的方程同乘 $\dot\theta$ |

---

## 5. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 球面擺的兩個守恆量 | 第 39 集（13-2）：球面擺的定性分析 |
| 坐標不出現在 $L$ 裡，就有守恆量 | 第 46 集（15-3）：對稱性與守恆律 |

---

## 附：本集一句話總結

> **先看 $L$ 裡缺哪個坐標，得到第一個守恆量；再把另一條方程同乘速度，得到第二個守恆量；有了這兩個，倒置圓錐和球面擺的運動就都能分析。**

---

*筆記依據林立教授「理論力學（一）」13-1 錄影逐字稿（whisper large-v3-turbo，59:58）、黑板影格與 `Thornton & Marion`（5th ed.）§7.4 整理。*
