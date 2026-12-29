---
course: 理論力學（二）（中興大學物理系，林立）
episode: 48
lecture: 1-2（折合質量與折合質量系）
date: —
video: https://youtu.be/Q4NmrqUOq-M
notes: 課本 `Thornton & Marion` Ch. 8 §8.2 (pp. 287–289)
---

# 第 48 集 · 1-2：折合質量與折合質量系 [▶ 影片](https://youtu.be/Q4NmrqUOq-M)

← 上一集：[47](47-two-body-central-force-problem.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[49](49-keplers-second-law-equal-areas.md) →

> **課程**：理論力學（二）（Classical Mechanics II），國立中興大學物理系 — 第 48 集
> **講者**：林立教授
> **來源**：YouTube 錄影逐字稿（45:11，whisper large-v3-turbo）＋ 黑板影格核對 ＋ 課本 `Thornton & Marion`（5th ed.）§8.2, pp. 287–289
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「拉氏量」聽成「拉施量／拉斯亮／拉數量」、「去耦合」聽成「去偶核／去偶喝」、「質心」聽成「直心／執行」、「$\vec{R}_{CM}$」聽成「RCM／RCN／2CM／R,C,N」、「小 $r$」聽成「小二／小王」、「$\dot{\vec{R}}$」聽成「R.」、「交叉項」聽成「次項／交叉向」、「量綱」聽成「量剛」、「動能項」聽成「動能向／動能效」、「位能（勢能）」聽成「視能／弒能／續能」、「負梯度」聽成「負極度／腐蹄度／-T度」、「$m_1$」聽成「Me／按一」、「假想力」聽成「加想力／甲相比／加上 0」、「粒子」聽成「例子」、「多體問題」聽成「多題問題」、「等價」聽成「等下」、「慣性系」聽成「冠性系／惯性性」、「聯心力」聽成「联系力」、「EL 方程」聽成「Oil Lagrange」、「北伐」聽成「北法」等。以下正文依黑板影格還原，不再逐處標註。

> 兩個粒子互相吸引或排斥時，$\vec{r}_1$ 和 $\vec{r}_2$ 纏在一起，不好解。換成**質心位置** $\vec{R}_{CM}$ 和**相對位置** $\vec{r}$，兩者就完全分開，變成**兩個單粒子問題**。第一個是自由粒子，不用解；第二個的質量要換成**折合質量** $\mu$。代價是要站在 $m_2$ 上看 $m_1$，那不是慣性系，而 $\mu$ 剛好把這個效應補回來。

---

## 目錄

- [0. 這堂課怎麼進行](#0-這堂課怎麼進行)
- [1. 換變數，去耦合](#1-換變數去耦合)
  - [1.1 計算](#11-計算)
  - [1.2 去耦合有什麼好處](#12-去耦合有什麼好處)
- [2. 兩個虛擬粒子](#2-兩個虛擬粒子)
- [3. 第二個粒子的運動方程](#3-第二個粒子的運動方程)
- [4. 折合質量系](#4-折合質量系)
  - [4.1 這不是慣性系](#41-這不是慣性系)
  - [4.2 兩種處理方法](#42-兩種處理方法)
- [5. 困難度守恆定律](#5-困難度守恆定律)
- [6. 一頁速查表](#6-一頁速查表)
- [7. 與後續集數的連結](#7-與後續集數的連結)

---

## 0. 這堂課怎麼進行

| 步驟 | 影片 | 對應課本（Thornton & Marion 5th ed.） |
|---|---|---|
| 換變數，去耦合 | [▶ 00:00](https://youtu.be/Q4NmrqUOq-M?t=0) | §8.2, Eqs. (8.1)–(8.5) (p. 288) |
| 兩個虛擬粒子 | [▶ 10:25](https://youtu.be/Q4NmrqUOq-M?t=625) | §8.2 (pp. 288–289) |
| 第二個粒子的運動方程 | [▶ 21:30](https://youtu.be/Q4NmrqUOq-M?t=1290) | 【口頭】 |
| 折合質量系 | [▶ 28:53](https://youtu.be/Q4NmrqUOq-M?t=1733) | 【口頭】 |
| 困難度守恆定律 | [▶ 39:19](https://youtu.be/Q4NmrqUOq-M?t=2359) | 【口頭】 |

---

## 1. 換變數，去耦合

### 1.1 計算

[▶ 00:00](https://youtu.be/Q4NmrqUOq-M?t=0)

**出發點**（上一集的結果）：孤立的二粒子系統，受聯心力，

$$
L = \frac{1}{2}m_1\lvert\dot{\vec{r}}_1\rvert^2 + \frac{1}{2}m_2\lvert\dot{\vec{r}}_2\rvert^2 - U\left(\lvert\vec{r}_1 - \vec{r}_2\rvert\right)
$$

**新變數**：質心位置和相對位置，

$$
\vec{R}_{CM} = \frac{m_1\vec{r}_1 + m_2\vec{r}_2}{m_1 + m_2}, \qquad \vec{r} = \vec{r}_1 - \vec{r}_2
$$

反過來解：

$$
\vec{r}_1 = \vec{R}_{CM} + \frac{m_2}{m_1 + m_2}\vec{r}, \qquad \vec{r}_2 = \vec{R}_{CM} - \frac{m_1}{m_1 + m_2}\vec{r}
$$

**代入動能**。向量長度的平方，等於它和自己的內積，所以每一個平方展開成三項：

$$
\begin{aligned}
\frac{1}{2}m_1\lvert\dot{\vec{r}}_1\rvert^2 &= \frac{1}{2}m_1\lvert\dot{\vec{R}}_{CM}\rvert^2 + \frac{1}{2}m_1\left(\frac{m_2}{m_1 + m_2}\right)^2\lvert\dot{\vec{r}}\rvert^2 + \frac{m_1m_2}{m_1 + m_2}\dot{\vec{R}}_{CM}\cdot\dot{\vec{r}} \\
\frac{1}{2}m_2\lvert\dot{\vec{r}}_2\rvert^2 &= \frac{1}{2}m_2\lvert\dot{\vec{R}}_{CM}\rvert^2 + \frac{1}{2}m_2\left(\frac{m_1}{m_1 + m_2}\right)^2\lvert\dot{\vec{r}}\rvert^2 - \frac{m_1m_2}{m_1 + m_2}\dot{\vec{R}}_{CM}\cdot\dot{\vec{r}}
\end{aligned}
$$

相加時，**兩個交叉項剛好抵消**。$\lvert\dot{\vec{r}}\rvert^2$ 的係數化簡成

$$
\frac{m_1m_2^2 + m_1^2m_2}{\left(m_1 + m_2\right)^2} = \frac{m_1m_2\left(m_2 + m_1\right)}{\left(m_1 + m_2\right)^2} = \frac{m_1m_2}{m_1 + m_2}
$$

所以

$$
\boxed{L = \frac{1}{2}M\lvert\dot{\vec{R}}_{CM}\rvert^2 + \frac{1}{2}\mu\lvert\dot{\vec{r}}\rvert^2 - U\left(\lvert\vec{r}\rvert\right)}
$$

$$
M \equiv m_1 + m_2, \qquad \boxed{\mu \equiv \frac{m_1m_2}{m_1 + m_2}}
$$

第一項只有 $\vec{R}_{CM}$，後兩項只有 $\vec{r}$，兩組變數完全**分離**，這就是**去耦合**。整個過程**沒有做任何近似**。

> 【課本補充】課本的做法比較快：直接把原點放在質心，$\vec{R} = 0$，一開始就把質心的運動丟掉，得到 $L = \frac{1}{2}\mu\lvert\dot{\vec{r}}\rvert^2 - U\left(r\right)$，Eq. (8.4)。

### 1.2 去耦合有什麼好處

[▶ 06:17](https://youtu.be/Q4NmrqUOq-M?t=377)

六條 EL 方程裡，三條只有 $\vec{R}_{CM}$，三條只有 $\vec{r}$，**互不相干**。數學上等於把一個二粒子問題，變成**兩個單粒子問題**，可以分開解。

【口頭】多體問題也是同樣的道理。就算有 $10^{23}$ 個粒子，只要找到好的變數變換、真的能去耦合，就只是 $10^{23}$ 個單粒子問題，會解一個就會解全部。只是在技術上，這樣的變換沒那麼好找。

---

## 2. 兩個虛擬粒子

[▶ 10:25](https://youtu.be/Q4NmrqUOq-M?t=625)

$\mu$ 的量綱是質量的平方除以質量，就是**質量**。所以 $L$ 可以看成兩個粒子的拉氏量相加：

$$
L = L_{CM} + \ell, \qquad L_{CM} = \frac{1}{2}M\lvert\dot{\vec{R}}_{CM}\rvert^2, \qquad \ell = \frac{1}{2}\mu\lvert\dot{\vec{r}}\rvert^2 - U\left(\lvert\vec{r}\rvert\right)
$$

（黑板把第二個拉氏量寫成小寫的 $l$，這裡寫成 $\ell$。）

| | 第一個虛擬粒子 | 第二個虛擬粒子 |
|---|---|---|
| 質量 | $M = m_1 + m_2$ | $\mu = \frac{m_1m_2}{m_1 + m_2}$ |
| 位置 | 質心 $\vec{R}_{CM}$ | $\vec{r}$，也就是**從 $m_2$ 看到的** $m_1$ 的位置 |
| 位能 | 沒有 | $U\left(\lvert\vec{r}\rvert\right)$ |
| 運動 | **自由粒子**，等速直線運動 | 受力，要認真求解 |

第一個粒子**不用解**：它做等速直線運動，速度的大小和方向由初始條件給定。所以只剩**一個**單粒子問題。

兩個都是**虛擬**的粒子。真正的粒子只有 $m_1$ 和 $m_2$。

---

## 3. 第二個粒子的運動方程

[▶ 21:30](https://youtu.be/Q4NmrqUOq-M?t=1290)

設 $\vec{r} = x\,\vec{e}_x + y\,\vec{e}_y + z\,\vec{e}_z$。$x$ 分量的 EL 方程是

$$
\frac{d}{dt}\frac{\partial\ell}{\partial\dot x} - \frac{\partial\ell}{\partial x} = 0 \quad\Longrightarrow\quad \frac{d}{dt}\left(\mu\dot x\right) + \frac{\partial U}{\partial x} = 0
$$

$y$、$z$ 分量同理。三條合成向量式，因為 $\mu$ 是常數：

$$
\mu\ddot{\vec{r}} = -\nabla U\left(\lvert\vec{r}\rvert\right)
$$

**右邊的力是什麼？** 因為 $\vec{r} = \vec{r}_1 - \vec{r}_2$，對 $\vec{r}$ 的分量偏微分，和對 $\vec{r}_1$ 的分量偏微分一樣（對 $\vec{r}_2$ 則差一個負號）。所以

$$
-\nabla U\left(\lvert\vec{r}\rvert\right) = -\nabla_1U\left(\lvert\vec{r}_1 - \vec{r}_2\rvert\right) = \vec{F}_{12}
$$

就是 $m_1$ 受到 $m_2$ 的力，是**真的力**：

$$
\boxed{\mu\ddot{\vec{r}} = \vec{F}_{12}}
$$

---

## 4. 折合質量系

### 4.1 這不是慣性系

[▶ 28:53](https://youtu.be/Q4NmrqUOq-M?t=1733)

$\ddot{\vec{r}}$ 是 $m_1$ **相對於 $m_2$** 的加速度。觀察者像雙胞胎一樣黏在 $m_2$ 上，$m_2$ 怎麼動，他就跟著怎麼動。

$m_2$ 也受力，也在加速，所以這個參考系**不是慣性系**。因此他**不會**看到 $m_1\ddot{\vec{r}} = \vec{F}_{12}$。

### 4.2 兩種處理方法

[▶ 31:29](https://youtu.be/Q4NmrqUOq-M?t=1889)

在非慣性系裡，要繼續用「$F = ma$」的形式，有兩種方法：

| | 力 | 質量 | 方程 |
|---|---|---|---|
| **方法一**（高中、大一學的） | 真的力 + **假想力** | 真的質量 $m_1$ | $m_1\ddot{\vec{r}} = \vec{F}_{12} + \text{假想力}$ |
| **方法二** | 只有真的力 | 換成**折合質量** $\mu$ | $\mu\ddot{\vec{r}} = \vec{F}_{12}$ |

- **折合質量（reduced mass）**：$\mu = \dfrac{m_1m_2}{m_1 + m_2}$，完整的說法是「$m_1$ 的折合質量」。
- **折合質量系**：黏在 $m_2$ 上、把 $m_1$ 換成 $\mu$ 的這個參考系。

> 以下**不是逐字稿內容**，是依牛頓第二、第三運動定律推論的，用來確認兩種方法等價。
>
> $m_2$ 的加速度是 $\vec{a}_2 = \frac{\vec{F}_{21}}{m_2} = -\frac{\vec{F}_{12}}{m_2}$，所以方法一的假想力是 $-m_1\vec{a}_2 = \frac{m_1}{m_2}\vec{F}_{12}$。代入方法一：
> $$m_1\ddot{\vec{r}} = \vec{F}_{12} + \frac{m_1}{m_2}\vec{F}_{12} = \frac{m_1 + m_2}{m_2}\vec{F}_{12} \quad\Longrightarrow\quad \frac{m_1m_2}{m_1 + m_2}\ddot{\vec{r}} = \vec{F}_{12}$$
> 剛好就是方法二。
>
> 另外 $\frac{1}{\mu} = \frac{1}{m_1} + \frac{1}{m_2}$，所以 $\mu$ 比 $m_1$、$m_2$ 都小。如果 $m_2$ 比 $m_1$ 重很多（例如太陽和行星），$\mu \approx m_1$，這時 $m_2$ 幾乎不動，黏在它上面的參考系就很接近慣性系。

---

## 5. 困難度守恆定律

[▶ 39:19](https://youtu.be/Q4NmrqUOq-M?t=2359) 【口頭】

去耦合讓問題變簡單，但**真正的困難還在**：$\mu\ddot{\vec{r}} = \vec{F}_{12}$ 還是要解，聯心力的形式也可能很複雜。老師開玩笑叫它「困難度守恆定律」。

整個流程是**迂迴前進**：

1. 想求 $\vec{r}_1\left(t\right)$、$\vec{r}_2\left(t\right)$，直接解有困難，因為耦合。
2. 換成 $\vec{R}_{CM}$ 和 $\vec{r}$。
3. $\vec{R}_{CM}$ 是自由粒子，擱在一邊。
4. **努力解** $\vec{r}\left(t\right)$。
5. 用 1.1 的式子換回 $\vec{r}_1\left(t\right)$、$\vec{r}_2\left(t\right)$。

老師用打仗比喻：直接攻城很難，就繞路進攻，但繞路時軍隊不能鬆懈，否則一樣會中埋伏。他舉的例子是南宋孝宗的北伐，兩個主帥不和，最後大敗。

---

## 6. 一頁速查表

| 概念 / 主題 | 核心公式或結論 | 關鍵推導 / 物理意義 |
|---|---|---|
| 新變數 | $\vec{R}_{CM} = \frac{m_1\vec{r}_1 + m_2\vec{r}_2}{m_1 + m_2}$，$\vec{r} = \vec{r}_1 - \vec{r}_2$ | 質心位置和相對位置 |
| 換回來 | $\vec{r}_1 = \vec{R}_{CM} + \frac{m_2}{M}\vec{r}$，$\vec{r}_2 = \vec{R}_{CM} - \frac{m_1}{M}\vec{r}$ | 質量大的離質心近 |
| 去耦合的 $L$ | $\frac{1}{2}M\lvert\dot{\vec{R}}_{CM}\rvert^2 + \frac{1}{2}\mu\lvert\dot{\vec{r}}\rvert^2 - U\left(\lvert\vec{r}\rvert\right)$ | 兩個交叉項正負抵消，沒有近似 |
| 折合質量 | $\mu = \frac{m_1m_2}{m_1 + m_2}$ | 質量的量綱 |
| 質心 | 等速直線運動 | $U$ 裡沒有 $\vec{R}_{CM}$，是自由粒子 |
| 相對運動 | $\mu\ddot{\vec{r}} = \vec{F}_{12}$ | 對 $\vec{r}$ 和對 $\vec{r}_1$ 偏微分相同 |
| 折合質量系 | 不加假想力，改把 $m_1$ 換成 $\mu$ | 觀察者黏在 $m_2$ 上，不是慣性系 |

---

## 7. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 只剩一個單粒子問題 $\mu\ddot{\vec{r}} = \vec{F}_{12}$ | 第 49 集（1-3）：行星運動的等面積定律 |
| 求解 $\vec{r}\left(t\right)$ | 第 50 集（2-1）：二粒子聯心力問題的求解方法 |
| 恰當的變數變換可以去耦合 | 老師在第 47 集說，第 12 章的小振幅振盪也是同樣的任務 |

---

## 附：本集一句話總結

> **把兩個粒子換成「質心」和「相對位置」，二粒子問題就拆成一個自由粒子，加上一個質量為 $\mu$ 的單粒子；真正要解的只有 $\mu\ddot{\vec{r}} = \vec{F}_{12}$。**

---

*筆記依據林立教授「理論力學（二）」1-2 錄影逐字稿（whisper large-v3-turbo，45:11）、黑板影格與 `Thornton & Marion`（5th ed.）§8.2 整理。*
