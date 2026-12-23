---
course: 理論力學（一）（中興大學物理系，林立）
episode: 44
lecture: 15-1（哈密頓力學例題）
date: —
video: https://youtu.be/NPAKyStT-lM
notes: 課本 `Thornton & Marion` Ch. 7 §7.10 (pp. 265–271)，Example 7.12 (pp. 270–271)
---

# 第 44 集 · 15-1：哈密頓力學例題 [▶ 影片](https://youtu.be/NPAKyStT-lM)

← 上一集：[43](43-hamiltonian-vs-newtonian-mechanics.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[45](45-poisson-brackets.md) →

> **課程**：理論力學（一）（Classical Mechanics I），國立中興大學物理系 — 第 44 集
> **講者**：林立教授
> **來源**：YouTube 錄影逐字稿（58:31，whisper large-v3-turbo）＋ 黑板影格核對 ＋ 課本 `Thornton & Marion`（5th ed.）§7.10
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「拉氏力學」聽成「達世历史／拉斯利學／拉社異學」、「哈密頓量」聽成「它命頓量／它逆頓量」、「哈密頓力學」聽成「哈密頓歷史／領域／哈密尊理學／康帝對日序」、「守恆量」聽成「手同量／手衡量／手棚量／手紅量／首篷量／守分率」、「共軛動量」聽成「共惡動量／共和重量」、「不定乘子」聽成「不定乘詞」、「習題」聽成「喜劇／洗洗／細題／集體／系列」、「例題」聽成「立體／力體／理題」、「單擺」聽成「單板」、「球面擺」聽成「球面板」、「擺長」聽成「百常」、「張力」聽成「双力／張令」、「顯函數」聽成「顯寒數／顯然數／限量數」、「量綱」聽成「量剛／量鋼」、「來回振盪」聽成「來回正道」、「$p_\phi$」聽成「PV／Pc／P P」、「$\dot\phi$」聽成「C dot／V dot／P dot」等。22:00–28:07、32:21–33:52、38:20–39:15、47:07–48:07 是寫黑板的空檔，字幕為雜訊，略過。以下正文依黑板影格還原，不再逐處標註。

> 先公布第 42 集習題的答案：有限制條件、用方法二時，哈密頓方程長什麼樣子。再用哈密頓力學重做兩題：**平面單擺**（方法二）和**球面擺**（方法一）。結果必須和拉氏力學一樣，連守恆量的數目也一樣，因為**正確答案只有一個**。

---

## 目錄

- [0. 這堂課怎麼進行](#0-這堂課怎麼進行)
- [1. 有限制條件的哈密頓方程](#1-有限制條件的哈密頓方程)
  - [1.1 方程組](#11-方程組)
  - [1.2 留給大家的問題](#12-留給大家的問題)
- [2. 例題一：平面單擺，方法二](#2-例題一平面單擺方法二)
  - [2.1 先用拉氏力學](#21-先用拉氏力學)
  - [2.2 換成哈密頓力學](#22-換成哈密頓力學)
- [3. 例題二：球面擺，方法一](#3-例題二球面擺方法一)
  - [3.1 寫出哈密頓量](#31-寫出哈密頓量)
  - [3.2 循環坐標與第一個守恆量](#32-循環坐標與第一個守恆量)
  - [3.3 第二個守恆量](#33-第二個守恆量)
  - [3.4 定性分析](#34-定性分析)
  - [3.5 定量求解](#35-定量求解)
- [4. 一頁速查表](#4-一頁速查表)
- [5. 與後續集數的連結](#5-與後續集數的連結)

---

## 0. 這堂課怎麼進行

| 步驟 | 影片 | 對應課本（Thornton & Marion 5th ed.） |
|---|---|---|
| 有限制條件的哈密頓方程 | [▶ 00:00](https://youtu.be/NPAKyStT-lM?t=0) | 【口頭】 |
| 例題一：平面單擺，方法二 | [▶ 08:16](https://youtu.be/NPAKyStT-lM?t=496) | 【口頭】 |
| 例題二：球面擺，方法一 | [▶ 28:07](https://youtu.be/NPAKyStT-lM?t=1687) | Example 7.12, Eqs. (7.180)–(7.181) (pp. 270–271) |

---

## 1. 有限制條件的哈密頓方程

### 1.1 方程組

[▶ 00:33](https://youtu.be/NPAKyStT-lM?t=33)

這是[第 42 集](42-hamiltonian-mechanics.md#6-有限制條件時怎麼辦)留的習題。有 $N$ 個廣義坐標、$N$ 個共軛動量，和 $M$ 組**只和坐標有關**的限制條件 $g_k\left(q_1, \dots, q_N\right) = 0$。用方法二得到

$$
\boxed{
\begin{cases}
\dot q_i = \dfrac{\partial H}{\partial p_i} \\[6pt]
\dot p_i = -\dfrac{\partial H}{\partial q_i} + \displaystyle\sum_{k=1}^{M}\lambda_k\frac{\partial g_k}{\partial q_i} \\[6pt]
g_k = 0
\end{cases}
}
$$

只有 $\dot p_i$ 那一組多了一項。

**數一數**：方程有 $N + N + M = 2N + M$ 個。未知函數 $q_i\left(t\right)$、$p_i\left(t\right)$、$\lambda_k\left(t\right)$ 也是 $2N + M$ 個，剛好可解。

【口頭】限制條件本身也是方程的一部分，而且通常**最好用**，要多加利用。

### 1.2 留給大家的問題

[▶ 03:37](https://youtu.be/NPAKyStT-lM?t=217)

第 42 集證明過 $\frac{dH}{dt} = \frac{\partial H}{\partial t}$，但那是沒有 $\lambda_k$ 的情況。現在多了一項，等式**還成立嗎**？老師列出三種限制條件，要大家自己想：

1. $g_k\left(q\right) = 0$：一般的情況。
2. $g_k\left(q, p\right) = 0$：拉氏力學裡的限制條件含有速度，換成動量後就是這種。
3. $g_k\left(q, p; t\right) = 0$：連時間都顯含，很少見。老師說課本第 7 章的習題 7-41 好像就是這種。

老師的提示：每一組限制條件 $g_k = 0$ 對 $t_1 \le t \le t_2$ 的**所有時刻**都成立。

> 【課本補充】習題 7-41（p. 286）是擺長以固定速率縮短的單擺，$\frac{db}{dt} = -\alpha$。擺長是時間的已知函數，所以限制條件顯含 $t$。

> 以下**不是逐字稿內容**，是依老師的提示推論的。
>
> **情況 1**：用連鎖律，代入 1.1 的方程，
> $$\frac{dH}{dt} = \sum_i\dot q_i\left(-\dot p_i + \sum_k\lambda_k\frac{\partial g_k}{\partial q_i}\right) + \sum_i\dot p_i\dot q_i + \frac{\partial H}{\partial t} = \sum_k\lambda_k\sum_i\frac{\partial g_k}{\partial q_i}\dot q_i + \frac{\partial H}{\partial t}$$
> 而 $\sum_i\frac{\partial g_k}{\partial q_i}\dot q_i = \frac{dg_k}{dt}$。$g_k$ 一直是零，所以 $\frac{dg_k}{dt} = 0$。**等式仍然成立**。
>
> **情況 2**：第 42 集推論過，這時 $\dot q_i$ 也多一項 $-\sum_k\lambda_k\frac{\partial g_k}{\partial p_i}$。同樣計算，多出來的是
> $$\sum_k\lambda_k\sum_i\left(\frac{\partial g_k}{\partial q_i}\dot q_i + \frac{\partial g_k}{\partial p_i}\dot p_i\right) = \sum_k\lambda_k\frac{dg_k}{dt} = 0$$
> **等式仍然成立**。
>
> **情況 3**：$g_k$ 顯含時間時，$\frac{dg_k}{dt} = 0$ 裡還有 $\frac{\partial g_k}{\partial t}$ 這一項，所以上面那個和等於 $-\frac{\partial g_k}{\partial t}$，得到
> $$\frac{dH}{dt} = \frac{\partial H}{\partial t} - \sum_k\lambda_k\frac{\partial g_k}{\partial t}$$
> **一般不成立**。物理上，限制力會做功，例如慢慢把擺繩拉短。

---

## 2. 例題一：平面單擺，方法二

### 2.1 先用拉氏力學

[▶ 08:16](https://youtu.be/NPAKyStT-lM?t=496)

這是拉氏力學的例題一。用方法二，所以擺長先當成變數 $s$，限制條件是 $s - l = 0$：

$$
L = \frac{1}{2}m\left(\dot s^2 + s^2\dot\theta^2\right) + mgs\cos\theta, \qquad \tilde L = L + \lambda\left(s - l\right)
$$

EL 方程和限制條件：

$$
\begin{cases}
m\ddot s - ms\dot\theta^2 - mg\cos\theta - \lambda = 0 \\
\dfrac{d}{dt}\left(ms^2\dot\theta\right) + mgs\sin\theta = 0 \\
s = l
\end{cases}
$$

由 $s = l$ 得 $\dot s = \ddot s = 0$，代入後變成

$$
\begin{cases}
ml\dot\theta^2 + mg\cos\theta + \lambda = 0 \\
ml^2\ddot\theta + mgl\sin\theta = 0
\end{cases}
$$

- **第一式**：擺錘做圓周運動，向心力來自張力和重力的分量。所以 $-\lambda$ 就是**擺繩的張力**。
- **第二式**同乘 $\dot\theta$，得到唯一的守恆量：

$$
\frac{1}{2}ml^2\dot\theta^2 - mgl\cos\theta = \text{常數} \equiv E
$$

由它解出 $\dot\theta$（往外擺是正，擺回來是負，兩個號都要留），積分得 $\theta\left(t\right)$，再代回第一式得 $\lambda\left(t\right)$。所以擺動時張力**會隨時間變**。

【口頭】這裡**沒有**用小角度近似，擺幅很大也可以用。

### 2.2 換成哈密頓力學

[▶ 14:21](https://youtu.be/NPAKyStT-lM?t=861)

**第 1 步：定義共軛動量，再反過來解出速度**。

$$
\begin{cases}
p_s \equiv \dfrac{\partial L}{\partial\dot s} = m\dot s \\[6pt]
p_\theta \equiv \dfrac{\partial L}{\partial\dot\theta} = ms^2\dot\theta
\end{cases}
\quad\Longrightarrow\quad
\begin{cases}
\dot s = \dfrac{p_s}{m} \\[6pt]
\dot\theta = \dfrac{p_\theta}{ms^2}
\end{cases}
$$

**第 2 步：寫出 $H$**，所有的速度都換成動量：

$$
H = \dot sp_s + \dot\theta p_\theta - L = \boxed{\frac{1}{2m}\left(p_s^2 + \frac{p_\theta^2}{s^2}\right) - mgs\cos\theta}
$$

第一項是動能，第二項是位能，所以 $H = KE + U$，就是總能量。

**第 3 步：哈密頓方程**。只有一組限制條件 $g = s - l$，所以不用求和：

$$
\begin{cases}
\dot s = \dfrac{\partial H}{\partial p_s} = \dfrac{p_s}{m} \\[6pt]
\dot\theta = \dfrac{\partial H}{\partial p_\theta} = \dfrac{p_\theta}{ms^2} \\[6pt]
\dot p_s = -\dfrac{\partial H}{\partial s} + \lambda\dfrac{\partial g}{\partial s} = \dfrac{p_\theta^2}{ms^3} + mg\cos\theta + \lambda \\[6pt]
\dot p_\theta = -\dfrac{\partial H}{\partial\theta} = -mgs\sin\theta \\[6pt]
s = l
\end{cases}
$$

五個方程，解 $s$、$\theta$、$p_s$、$p_\theta$、$\lambda$ 五個函數。

**第 4 步：利用 $s = l$**。$\dot s = 0$，所以 $p_s = 0$，$\dot p_s = 0$：

$$
0 = \frac{p_\theta^2}{ml^3} + mg\cos\theta + \lambda, \qquad \dot p_\theta = -mgl\sin\theta
$$

**第 5 步：找守恆量**。第二式同乘 $\dot\theta = \frac{p_\theta}{ml^2}$：

$$
\frac{p_\theta}{ml^2}\dot p_\theta + mgl\sin\theta\,\dot\theta = 0 \quad\Longrightarrow\quad \boxed{\frac{d}{dt}\left(\frac{p_\theta^2}{2ml^2} - mgl\cos\theta\right) = 0}
$$

【口頭】**正確答案只有一個**。用拉氏、哈密頓或牛頓力學，運動方程要等價，守恆量的**數目和內容**也要一樣。老師要大家回去驗證。

> 以下**不是逐字稿內容**，是依上面的式子驗證的：代入 $p_\theta = ml^2\dot\theta$，
> - 第 4 步的兩式變成 $0 = ml\dot\theta^2 + mg\cos\theta + \lambda$ 和 $ml^2\ddot\theta = -mgl\sin\theta$，和 2.1 完全相同。
> - 第 5 步的守恆量變成 $\frac{1}{2}ml^2\dot\theta^2 - mgl\cos\theta$，也和 2.1 相同。

---

## 3. 例題二：球面擺，方法一

### 3.1 寫出哈密頓量

[▶ 28:07](https://youtu.be/NPAKyStT-lM?t=1687)

這是拉氏力學的例題四（[第 38 集](38-lagrangian-examples-cone-and-spherical-pendulum.md#3-例題四球面擺)）。用方法一，擺長 $l$ 一開始就是常數，只有 $\theta$ 和 $\phi$ 兩個自由度：

$$
L = \frac{1}{2}ml^2\left(\dot\theta^2 + \sin^2\theta\,\dot\phi^2\right) + mgl\cos\theta
$$

$$
\begin{cases}
p_\theta \equiv \dfrac{\partial L}{\partial\dot\theta} = ml^2\dot\theta \\[6pt]
p_\phi \equiv \dfrac{\partial L}{\partial\dot\phi} = ml^2\sin^2\theta\,\dot\phi
\end{cases}
\quad\Longrightarrow\quad
\begin{cases}
\dot\theta = \dfrac{p_\theta}{ml^2} \\[6pt]
\dot\phi = \dfrac{p_\phi}{ml^2\sin^2\theta}
\end{cases}
$$

$\theta$ 和 $\phi$ 是角度，沒有量綱，所以 $p_\theta$、$p_\phi$ 的量綱是**角動量**，不是一般的動量。

代入 $H = \dot\theta p_\theta + \dot\phi p_\phi - L$：

$$
\boxed{H = \frac{p_\theta^2}{2ml^2} + \frac{p_\phi^2}{2ml^2\sin^2\theta} - mgl\cos\theta = KE + U}
$$

$H$ 不顯含時間，所以 $\frac{dH}{dt} = \frac{\partial H}{\partial t} = 0$，**能量守恆**。

【口頭】其實不用等到寫出 $H$ 才知道。$L$ 不顯含時間，$\frac{\partial L}{\partial t} = 0$，在拉氏力學裡就看得出來。

> 【課本補充】課本 Example 7.12 用哈密頓方法做同一題，擺長記成 $b$，得到相同的 $H$ 和四個方程。

### 3.2 循環坐標與第一個守恆量

[▶ 35:15](https://youtu.be/NPAKyStT-lM?t=2115)

四個哈密頓方程裡，前兩個只是重複速度和動量的關係。重點是後兩個，先看第四個：

$$
\dot p_\phi = -\frac{\partial H}{\partial\phi} = 0 \quad\Longrightarrow\quad \boxed{p_\phi = \text{常數} = p_\phi\left(0\right)}
$$

因為 $H$ 裡沒有出現 $\phi$。

**循環坐標（cyclic coordinate）**：不出現在 $H$ 裡的廣義坐標。它對應的共軛動量一定是**守恆量**。

### 3.3 第二個守恆量

[▶ 39:15](https://youtu.be/NPAKyStT-lM?t=2355)

看第三個方程，小心正負號：

$$
\dot p_\theta = -\frac{\partial H}{\partial\theta} = \frac{p_\phi^2\cos\theta}{ml^2\sin^3\theta} - mgl\sin\theta
$$

把 $p_\phi$ 寫成常數 $p_\phi\left(0\right)$，全部移到左邊，再同乘 $\dot\theta$：

$$
\frac{p_\theta}{ml^2}\dot p_\theta - \frac{p_\phi^2\left(0\right)}{ml^2\sin^3\theta}\cos\theta\,\dot\theta + mgl\sin\theta\,\dot\theta = 0
$$

【口頭】**技巧**：第一項的 $\dot\theta$ 換成 $\frac{p_\theta}{ml^2}$，後兩項的 $\dot\theta$ **留著不換**。這樣三項才都能寫成全微分：

$$
\frac{d}{dt}\left(\frac{p_\theta^2}{2ml^2}\right) + \frac{d}{dt}\left(\frac{p_\phi^2\left(0\right)}{2ml^2\sin^2\theta}\right) - \frac{d}{dt}\left(mgl\cos\theta\right) = 0
$$

$$
\boxed{\frac{p_\theta^2}{2ml^2} + \underbrace{\frac{p_\phi^2\left(0\right)}{2ml^2\sin^2\theta} - mgl\cos\theta}_{U_{\text{eff}}\left(\theta\right)} = \text{常數} \equiv E}
$$

這就是 $H$ 本身。老師留的練習：把 $p_\theta$、$p_\phi$ 換回 $\dot\theta$、$\dot\phi$，確認和拉氏力學的第二個守恆量相同。

> 以下**不是逐字稿內容**，是依第 38 集的結果驗證的：第 38 集的 $\ell_0 = ml^2\sin^2\theta\,\dot\phi$ 就是這裡的 $p_\phi$。代入 $p_\theta = ml^2\dot\theta$，得到 $\frac{1}{2}ml^2\dot\theta^2 + \frac{\ell_0^2}{2ml^2\sin^2\theta} - mgl\cos\theta$，和第 38 集 3.3 節相同。

### 3.4 定性分析

[▶ 48:07](https://youtu.be/NPAKyStT-lM?t=2887)

$$
\frac{p_\theta^2}{2ml^2} = E - U_{\text{eff}}\left(\theta\right) \ge 0
$$

$p_\phi\left(0\right) \ne 0$ 時，$U_{\text{eff}}$ 是碗狀的曲線，所以：

- **$\theta$ 的運動**：在 $\theta_{\min}$ 和 $\theta_{\max}$ 之間來回擺動。
- **$\phi$ 的運動**：$\dot\phi = \dfrac{\partial H}{\partial p_\phi} = \dfrac{p_\phi}{ml^2\sin^2\theta}$，分母永遠是正的，所以 $\dot\phi$ **不變號**，擺錘一直往同一個方向繞。方向由 $p_\phi$ 的正負決定。
- **快慢**：$\theta$ 小時轉得快，$\theta$ 大時轉得慢。

和[第 39 集](39-spherical-pendulum-and-accelerating-pendulum.md)用拉氏力學分析的結果一樣。

$p_\phi\left(0\right) = 0$ 的情況，老師留給大家自己分析。

> 以下**不是逐字稿內容**，是依上面的式子推論的：$p_\phi = 0$ 時 $\dot\phi = 0$，擺錘不繞圈，只在一個固定的鉛直面內擺動。這就是例題一的**平面單擺**。這時 $U_{\text{eff}} = -mgl\cos\theta$，最低點在 $\theta = 0$，沒有 $\theta_{\min}$ 的限制。

### 3.5 定量求解

[▶ 51:48](https://youtu.be/NPAKyStT-lM?t=3108)

從 $p_\theta$ 的方程出發。右邊只是 $\theta$ 的函數，簡寫成 $f\left(\theta\right)$：

$$
\frac{dp_\theta}{dt} = f\left(\theta\right), \qquad f\left(\theta\right) \equiv \frac{p_\phi^2\left(0\right)\cos\theta}{ml^2\sin^3\theta} - mgl\sin\theta
$$

（$f$ 是筆記加的符號，黑板寫成 $\left(\cdots\right)\left(\theta\right)$。）

**第 1 步：用連鎖律把 $t$ 換成 $\theta$**。

$$
\frac{dp_\theta}{dt} = \frac{dp_\theta}{d\theta}\dot\theta = \frac{p_\theta}{ml^2}\frac{dp_\theta}{d\theta} = \frac{1}{2ml^2}\frac{d}{d\theta}\left(p_\theta^2\right)
$$

**第 2 步：對 $\theta$ 積分**，得到 $p_\theta\left(\theta\right)$。

$$
\frac{d}{d\theta}\left(p_\theta^2\right) = 2ml^2f\left(\theta\right) \quad\Longrightarrow\quad p_\theta^2 = 2ml^2\int f\left(\theta\right)d\theta
$$

**第 3 步：再積分一次**。$\dot\theta = \frac{p_\theta\left(\theta\right)}{ml^2}$ 的右邊是 $\theta$ 的函數，積分得到 $t\left(\theta\right)$，反過來就是 $\theta\left(t\right)$。

積分不一定好做，但原則上可以做。

---

## 4. 一頁速查表

| 概念 / 主題 | 核心公式或結論 | 關鍵推導 / 物理意義 |
|---|---|---|
| 有限制條件的哈密頓方程 | $\dot p_i = -\frac{\partial H}{\partial q_i} + \sum_k\lambda_k\frac{\partial g_k}{\partial q_i}$，$\dot q_i$ 不變 | $g_k$ 只和坐標有關；$2N + M$ 個方程 |
| 做題步驟 | $L \to p \to$ 反解 $\dot q \to H \to$ 哈密頓方程 $\to$ 守恆量 | $H$ 裡不能留 $\dot q$ |
| 平面單擺的 $H$ | $\frac{1}{2m}\left(p_s^2 + \frac{p_\theta^2}{s^2}\right) - mgs\cos\theta$ | 方法二，$s$ 先當變數 |
| 單擺的張力 | $-\lambda = \frac{p_\theta^2}{ml^3} + mg\cos\theta$ | 由 $\dot p_s = 0$ |
| 單擺的守恆量 | $\frac{p_\theta^2}{2ml^2} - mgl\cos\theta$ | $\dot p_\theta$ 的方程同乘 $\dot\theta$ |
| 球面擺的 $H$ | $\frac{p_\theta^2}{2ml^2} + \frac{p_\phi^2}{2ml^2\sin^2\theta} - mgl\cos\theta$ | $H = KE + U$ |
| 循環坐標 | $H$ 裡沒有 $q_i$，則 $p_i$ 守恆 | $\dot p_i = -\frac{\partial H}{\partial q_i} = 0$ |
| 定量求解的技巧 | $\frac{dp_\theta}{dt} = \frac{1}{2ml^2}\frac{d}{d\theta}\left(p_\theta^2\right)$ | 連鎖律加上 $\dot\theta = \frac{p_\theta}{ml^2}$ |

---

## 5. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 循環坐標對應守恆的動量 | 第 46 集（15-3）：對稱性與守恆律 |
| 有效位能的定性分析 | 理論力學（二）的第 8 章，聯心力運動 |

---

## 附：本集一句話總結

> **哈密頓力學的做法是：由 $L$ 定義動量，寫出只含坐標和動量的 $H$，再列哈密頓方程；$H$ 裡缺哪個坐標，它的動量就守恆；答案一定和拉氏力學相同。**

---

*筆記依據林立教授「理論力學（一）」15-1 錄影逐字稿（whisper large-v3-turbo，58:31）、黑板影格與 `Thornton & Marion`（5th ed.）§7.10 整理。*
