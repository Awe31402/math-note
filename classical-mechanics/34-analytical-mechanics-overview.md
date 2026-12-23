---
course: 理論力學（一）（中興大學物理系，林立）
episode: 34
lecture: 11-3（分析力學概說）
date: —
video: https://youtu.be/udMHWw4DpCw
notes: 課本 `Thornton & Marion` Ch. 6 §6.6 (pp. 222–224)、Ch. 7 §§7.1–7.3 (pp. 228–234)
---

# 第 34 集 · 11-3：分析力學概說 [▶ 影片](https://youtu.be/udMHWw4DpCw)

← 上一集：[33](33-how-many-constraints.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[35](35-analytical-vs-newtonian-mechanics.md) →

> **課程**：理論力學（一）（Classical Mechanics I），國立中興大學物理系 — 第 34 集
> **講者**：林立教授
> **來源**：YouTube 錄影逐字稿（40:25，whisper large-v3-turbo）＋ 黑板影格核對 ＋ 課本 `Thornton & Marion`（5th ed.）§6.6, pp. 222–224；§§7.1–7.3, pp. 228–234
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「基本公設」聽成「基本公社」、「牛二律」聽成「牛二綠」、「拉氏量／拉氏力學」聽成「拉式量／拉射量／拉勢量」、「哈密頓原則」聽成「哈密隊原則」、「Euler–Lagrange 方程」聽成「Oil-Legrant／Ouillard-Lagrange 方程」、「量綱」聽成「量剛／亮剛／量缸」、「廣義坐標」聽成「廣泥坐標」、「第 $l$ 個」聽成「DL」、「慣性系」聽成「慣性期／慣性器」、「角動量」聽成「搅動量」、「顯函數」聽成「線函數／顯悍數」、「正交」聽成「證交」、「泰勒」聽成「菜樂／態勒」、「等價」聽成「等下／等降／等仗」、「時間平移」聽成「時間頻率」、「負梯度」聽成「負貼度」、「泛函」聽成「泛含／范涵」、「$0^+$」聽成「零正／林鄭」、「無窮多」聽成「無從多」、「$\eta$」聽成「ε／θ」、「動能」聽成「重能」等。10:17–15:17 是寫黑板的空檔，字幕為雜訊，略過。以下正文依黑板影格還原，不再逐處標註。

> 前半段把上一集推導錯的地方改正：積分型的限制條件，方法一和方法二得到**同一條方程**。後半段進入**分析力學**：從一個基本公設 $\delta^{\left(1\right)}S = 0$ 出發，配上 $L = KE - U$，就得到和牛頓第二定律等價的 **Euler–Lagrange 方程**。

---

## 目錄

- [0. 這堂課怎麼進行](#0-這堂課怎麼進行)
- [1. 更正上一集：方法一](#1-更正上一集方法一)
- [2. 分析力學的基本公設](#2-分析力學的基本公設)
  - [2.1 哈密頓原則](#21-哈密頓原則)
  - [2.2 為什麼是減號](#22-為什麼是減號)
  - [2.3 量綱](#23-量綱)
- [3. 和變分法對照](#3-和變分法對照)
  - [3.1 對照表](#31-對照表)
  - [3.2 廣義坐標和廣義速度](#32-廣義坐標和廣義速度)
  - [3.3 有沒有顯含時間](#33-有沒有顯含時間)
- [4. Euler–Lagrange 方程](#4-eulerlagrange-方程)
- [5. 一頁速查表](#5-一頁速查表)
- [6. 與後續集數的連結](#6-與後續集數的連結)

---

## 0. 這堂課怎麼進行

| 步驟 | 影片 | 對應課本（Thornton & Marion 5th ed.） |
|---|---|---|
| 更正上一集的方法一 | [▶ 00:00](https://youtu.be/udMHWw4DpCw?t=0) | Eqs. (6.75)–(6.78) (p. 222) |
| 基本公設、作用量、拉氏量 | [▶ 15:17](https://youtu.be/udMHWw4DpCw?t=917) | §7.2, Eqs. (7.1)–(7.3) (pp. 229–231) |
| 廣義坐標、廣義速度 | [▶ 26:21](https://youtu.be/udMHWw4DpCw?t=1581) | §7.3 (pp. 233–234) |
| Euler–Lagrange 方程和牛二律 | [▶ 34:49](https://youtu.be/udMHWw4DpCw?t=2089) | Eq. (7.4) (p. 231) |

---

## 1. 更正上一集：方法一

[▶ 00:00](https://youtu.be/udMHWw4DpCw?t=0)

**題目**（課本第六章最後一個例題）：繩長固定是 $l$，兩端在 $x$ 軸上。繩子是什麼形狀時，和 $x$ 軸圍出的面積 $A$ 是極值？

限制條件是一個**積分**，所以真的只有**一個**限制條件。上一集用方法二（不定乘子 $\lambda$ 是一個**常數**）做完，但方法一最後推導出錯，這一集重做。

為了寫得短，記

$$
E\left(x\right) \equiv \frac{\partial f}{\partial y} - \frac{d}{dx}\frac{\partial f}{\partial y'}, \qquad G\left(x\right) \equiv \frac{\partial g}{\partial y} - \frac{d}{dx}\frac{\partial g}{\partial y'}
$$

（$E$、$G$ 是這份筆記的簡寫，黑板上是全部寫開的。）極值條件和限制條件分別是

$$
\int_a^bdx\,E\left(x\right)\eta\left(x\right) = 0, \qquad \int_a^bdx\,G\left(x\right)\eta\left(x\right) = 0
$$

**第一步**：積分就是求和。所有的 $\eta\left(x\right)$ 裡有一個不獨立，用限制條件把 $\eta\left(a\right)$ 用其他的表示：

$$
\eta\left(a\right) = -\frac{1}{G\left(a\right)}\left[G\left(a+0^+\right)\eta\left(a+0^+\right) + \cdots + G\left(b\right)\eta\left(b\right)\right]
$$

**第二步**：代入極值條件，再寫回積分：

$$
\underbrace{-\frac{E\left(a\right)}{G\left(a\right)}}_{\equiv\,\lambda}\int_{a+0^+}^bdx\,G\left(x\right)\eta\left(x\right) + \int_{a+0^+}^bdx\,E\left(x\right)\eta\left(x\right) = 0
$$

前面的係數只和 $x = a$ 這一點有關，所以是一個**數字**，叫它 $\lambda$。

**第三步**：$\lambda$ 是常數，可以放進積分裡，兩項合併：

$$
\int_{a+0^+}^bdx\left(\frac{\partial\tilde f}{\partial y} - \frac{d}{dx}\frac{\partial\tilde f}{\partial y'}\right)\eta\left(x\right) = 0, \qquad \tilde f \equiv f + \lambda g
$$

**第四步**：剩下的 $\eta\left(x\right)$ 都是獨立的，所以

$$
\boxed{\frac{\partial\tilde f}{\partial y} - \frac{d}{dx}\frac{\partial\tilde f}{\partial y'} = 0, \qquad a + 0^+ \le x \le b}
$$

和方法二的結果相同。老師說，條條大路通羅馬，正確答案只有一個。

方法二的範圍是 $a \le x \le b$，這裡少了 $x = a$ 一點。老師的說法是把 $0^+$ 當成 $0$。

> 以下**不是逐字稿內容**，是依上面的式子推論的，補上兩個細節：
> - **$x = a$ 那一點也成立**：由 $\lambda = -\frac{E\left(a\right)}{G\left(a\right)}$，直接得到 $E\left(a\right) + \lambda G\left(a\right) = 0$，正好就是同一條方程在 $x = a$ 的樣子。
> - **挑哪一點**：因為端點固定，$\eta\left(a\right) = \eta\left(b\right) = 0$，嚴格來說要挑一個**區間內部**的點 $x_0$（而且 $G\left(x_0\right) \ne 0$）當作不獨立的那一個。推導的每一步都一樣，只要把 $a$ 換成 $x_0$。

【口頭】老師強調，這一題的重點是**數清楚自由度**：無窮多個自由度減去一個限制條件，真正的自由度當然不是零。求解過程請看課本。

> 【課本補充】課本 Example 6.6 (pp. 222–224) 把端點放在 $x = \pm a$，解出半徑 $\lambda$ 的圓弧；課本再讓端點 $a$ 也由題目決定，最大面積就是**半圓**，$a = \frac{\ell}{\pi}$（$\ell$ 是繩長）。

---

## 2. 分析力學的基本公設

### 2.1 哈密頓原則

[▶ 15:17](https://youtu.be/udMHWw4DpCw?t=917)

**基本公設**（postulate）就是不能被推導的出發點。分析力學的基本公設是

$$
\boxed{\left.\delta^{\left(1\right)}S\right|_{\text{正確的解}} = 0}
$$

意思是：以**正確的解**為中心做泰勒展開，$S$ 的一階變化是零，也就是 $S$ 取極值。這叫做**哈密頓原則（Hamilton's principle）**，也叫**最小作用量原理**。

其中

$$
S \equiv \int_{t_1}^{t_2}dt\,L\left(q_l\left(t\right), \dot q_l\left(t\right)\right) \quad\text{或}\quad \int_{t_1}^{t_2}dt\,L\left(q_l\left(t\right), \dot q_l\left(t\right), t\right), \qquad \boxed{L \equiv KE - U}
$$

- $S$：**作用量（action）**。
- $L$：**拉氏量（Lagrangian）**，等於總動能減去總位能。

「正確的解」就是滿足牛頓第二定律 $\frac{d\vec{p}}{dt} = \vec{F}$ 的解。牛頓第二定律只能用在**慣性系**，所以分析力學也一樣。

> 【課本補充】名字叫「最小」，但課本 p. 231 說，這個原理只要求**極值**，不一定是最小值；不過在力學的重要應用裡，幾乎都是最小值。

### 2.2 為什麼是減號

[▶ 19:29](https://youtu.be/udMHWw4DpCw?t=1169)

老師說，邏輯其實是**倒過來**的：
1. 我們已經知道牛頓第二定律是對的（速率遠小於光速時）。
2. 所以要**湊**出一個 $L$，讓 $\delta^{\left(1\right)}S = 0$ 給出牛頓第二定律。
3. 湊出來就是 $KE - U$。寫成加號（總能量）會得到錯的答案。

【口頭】「就是在湊答案」，所以這一套對老師來說沒有那麼神聖。

> 【課本補充】課本 p. 229 也說，這類方法是事後得到的（a posteriori），並沒有給出新的物理理論；它的價值是用一個簡單的公設，把許多個別的理論統一起來，也能用到牛頓方程以外的領域，例如**場**。

### 2.3 量綱

[▶ 22:39](https://youtu.be/udMHWw4DpCw?t=1359)

| 量 | 量綱 | 提醒 |
|---|---|---|
| 拉氏量 $L$ | 能量 | 但**不是**總能量 |
| 作用量 $S$ | 能量 × 時間 | 和**角動量**的量綱相同 |

---

## 3. 和變分法對照

### 3.1 對照表

[▶ 23:45](https://youtu.be/udMHWw4DpCw?t=1425)

第六章的數學可以直接搬過來用（先看沒有限制條件的情況）：

| 第六章：變分法 | 第七章：分析力學 |
|---|---|
| 泛函 $F$ | 作用量 $S$ |
| 被積函數 $f$ | 拉氏量 $L$ |
| 自變數 $x$，從 $a$ 到 $b$ | 時間 $t$，從 $t_1$ 到 $t_2$ |
| 函數 $y_l\left(x\right)$ | 廣義坐標 $q_l\left(t\right)$ |
| $y_l' = \frac{dy_l}{dx}$ | 廣義速度 $\dot q_l = \frac{dq_l}{dt}$ |
| Euler 方程 | Euler–Lagrange 方程 |

有限制條件的對照，老師留給大家自己練習。

### 3.2 廣義坐標和廣義速度

[▶ 26:21](https://youtu.be/udMHWw4DpCw?t=1581)

- **坐標**：只要合在一起能唯一描述點的位置，都可以叫坐標。
- **廣義坐標（generalized coordinate）** $q_l$：量綱**不一定是長度**。例如球坐標的 $\theta$、$\phi$ 是角度，沒有量綱。
- **廣義速度（generalized velocity）** $\dot q_l$：廣義坐標對時間的變化率。例如 $\dot\theta$ 的量綱是「時間分之一」，和角頻率一樣。

> 【課本補充】課本 p. 233 說，廣義坐標的量綱甚至可以是能量或長度平方。如果廣義坐標的個數等於真正的自由度，而且不受限制條件約束，就叫做**合適的（proper）**一組廣義坐標。

### 3.3 有沒有顯含時間

[▶ 30:41](https://youtu.be/udMHWw4DpCw?t=1841)

在數學上，$f$ 有沒有顯含 $x$，決定能不能用 Euler 方程的第二種形式。在物理上，意義更大（老師先預告，之後才證明）：

| 拉氏量 | 系統 | 能量 |
|---|---|---|
| $L\left(q_l, \dot q_l\right)$，不顯含 $t$ | 保守系統，有時間平移不變性 | 守恆 |
| $L\left(q_l, \dot q_l, t\right)$，顯含 $t$ | 非保守系統 | 不守恆 |

---

## 4. Euler–Lagrange 方程

[▶ 34:49](https://youtu.be/udMHWw4DpCw?t=2089)

照對照表直接套用：

$$
\boxed{\frac{\partial L}{\partial q_l} - \frac{d}{dt}\frac{\partial L}{\partial\dot q_l} = 0, \qquad l = 1, \ldots, N, \qquad t_1 \le t \le t_2}
$$

**驗證它等價於牛頓第二定律**（[▶ 36:26](https://youtu.be/udMHWw4DpCw?t=2186)）：一個質點在三維空間運動，只受保守力。用直角坐標，$q_1 = x$、$q_2 = y$、$q_3 = z$，所以 $N = 3$：

$$
L = \frac{1}{2}m\left(\dot x^2 + \dot y^2 + \dot z^2\right) - U\left(x, y, z\right)
$$

看 $x$ 分量，先算兩個偏微分：

$$
\frac{\partial L}{\partial x} = -\frac{\partial U}{\partial x}, \qquad \frac{\partial L}{\partial\dot x} = m\dot x
$$

代入方程：

$$
-\frac{\partial U}{\partial x} - \frac{d}{dt}\left(m\dot x\right) = 0 \quad\Longrightarrow\quad \frac{dp_x}{dt} = -\frac{\partial U}{\partial x} = F_x
$$

這就是牛頓第二定律的 $x$ 分量，$y$、$z$ 分量也一樣。這裡看得出減號的作用：$L = KE - U$ 的減號，剛好給出 $F_x = -\frac{\partial U}{\partial x}$ 的負號。

- 這裡假設 $U$ 和速度無關。老師說，這門課不考慮 $U$ 和速度有關的情況。
- $\dot x$ 的一點是**相對於慣性系**的時間微分，課本第十章寫成 $\left(\frac{d}{dt}\right)_{\text{fixed}}$。

> 【課本補充】課本 p. 232 用一維諧振子示範：$L = \frac{1}{2}m\dot x^2 - \frac{1}{2}kx^2$，得到 $m\ddot x + kx = 0$。單擺可以直接用角度 $\theta$ 當坐標：$L = \frac{1}{2}m\ell^2\dot\theta^2 - mg\ell\left(1 - \cos\theta\right)$，得到 $\ddot\theta + \frac{g}{\ell}\sin\theta = 0$，過程中完全沒有用到力。

---

## 5. 一頁速查表

| 概念 / 主題 | 核心公式或結論 | 關鍵推導 / 物理意義 |
|---|---|---|
| 積分型限制條件，方法一 | $\tilde f = f + \lambda g$，$\lambda = -\frac{E\left(a\right)}{G\left(a\right)}$ 是常數 | 把一個不獨立的 $\eta$ 用其他的表示，結果同方法二 |
| 基本公設 | $\left.\delta^{\left(1\right)}S\right\rvert_{\text{正確的解}} = 0$ | 哈密頓原則、最小作用量原理 |
| 作用量 | $S = \int_{t_1}^{t_2}dt\,L$ | 量綱和角動量相同 |
| 拉氏量 | $L = KE - U$ | 減號是為了得到牛頓第二定律 |
| 廣義坐標、廣義速度 | $q_l\left(t\right)$、$\dot q_l\left(t\right)$ | 量綱不一定是長度、速度 |
| Euler–Lagrange 方程 | $\frac{\partial L}{\partial q_l} - \frac{d}{dt}\frac{\partial L}{\partial\dot q_l} = 0$ | Euler 方程換成 $f \to L$、$x \to t$、$y_l \to q_l$ |
| 等價於牛二律 | $\frac{dp_x}{dt} = -\frac{\partial U}{\partial x}$ | 直角坐標、保守力、慣性系 |

---

## 6. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 和牛頓力學等價 | 第 35 集（12-1）：分析力學和牛頓力學的對比 |
| Euler–Lagrange 方程 | 第 36 集起（12-2）：拉氏力學例題 |
| $L$ 不顯含時間，能量守恆 | 第 46 集（15-3）：對稱性與守恆律 |

---

## 附：本集一句話總結

> **分析力學只有一個基本公設：正確的運動讓作用量 $S = \int dt\,\left(KE - U\right)$ 取極值；套用變分法，就得到和牛頓第二定律等價的 Euler–Lagrange 方程。**

---

*筆記依據林立教授「理論力學（一）」11-3 錄影逐字稿（whisper large-v3-turbo，40:25）、黑板影格與 `Thornton & Marion`（5th ed.）§6.6、§§7.1–7.3 整理。*
