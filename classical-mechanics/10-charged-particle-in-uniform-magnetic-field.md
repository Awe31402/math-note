---
course: 理論力學（一）（中興大學物理系，林立）
episode: 10
lecture: 3-3（求解力學問題舉例，續）
date: —
video: https://youtu.be/b0Aex2XGzrc
notes: 課本 `Thornton & Marion` Ch. 2 §2.4 Example 2.10 (pp. 73–76)
---

# 第 10 集 · 3-3：點電荷在均勻靜磁場中的運動 [▶ 影片](https://youtu.be/b0Aex2XGzrc)

← 上一集：[09](09-solving-mechanics-problems-examples-1.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[11](11-conservative-forces-and-potential-energy.md) →

> **課程**：理論力學（一）（Classical Mechanics I），國立中興大學物理系 — 第 10 集
> **講者**：林立教授
> **來源**：YouTube 錄影逐字稿（53:04，whisper large-v3-turbo）＋ 黑板影格核對 ＋ 課本 `Thornton & Marion`（5th ed.）§2.4 Example 2.10, pp. 73–76
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【Q&A】` 學生主動提問與回答
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「均勻靜磁場」聽成「均勻進磁場／近磁場」、「帶電量」聽成「代電量」、「耦合」聽成「偶合／偶核」、「聯立」聽成「連歷／連離」、「待解」聽成「代解」、「做功」聽成「做工」、「簡諧」聽成「減歇」、「質子」聽成「直子」、「複數平面」聽成「負數平面」、「實部、虛部」聽成「十步、虛步」、「$\tilde{x}$」聽成「X推頭／xtittle」、「Euler」聽成「OEUL」、「$\dot{x}$」聽成「x.」、「對應項」聽成「對應向」等。11:19–13:54、25:45–26:45、41:24–43:23 是寫黑板的空檔，字幕為雜訊，略過。以下正文依黑板影格還原，不再逐處標註。

> 整集只解一題（例三）：帶電量 $q$、質量 $m$ 的點電荷，在外加均勻靜磁場 $\vec{B} = B\,\vec{e}_z$ 中怎麼動？先用「同乘 $\dot{\vec{r}}$」看出磁力不做功、動能守恆，再把 $x$、$y$ 兩個**互相耦合**的方程式去耦合，解出速度與位置。結果是：沿磁場方向等速，垂直磁場的平面上等速率繞圈，合起來是螺線。最後用複數平面判斷繞圈的方向。

---

## 目錄

- [0. 這堂課怎麼進行](#0-這堂課怎麼進行)
- [1. 題目與運動方程](#1-題目與運動方程)
- [2. 先看守恆量：磁力不做功](#2-先看守恆量磁力不做功)
- [3. 解方程式](#3-解方程式)
  - [3.1 拆成三個分量](#31-拆成三個分量)
  - [3.2 去耦合](#32-去耦合)
  - [3.3 解出速度](#33-解出速度)
  - [3.4 四個係數只有兩個獨立](#34-四個係數只有兩個獨立)
  - [3.5 再積分一次得到位置](#35-再積分一次得到位置)
- [4. 軌跡是圓](#4-軌跡是圓)
- [5. 用複數平面看轉動方向](#5-用複數平面看轉動方向)
- [6. 一頁速查表](#6-一頁速查表)
- [7. 與後續集數的連結](#7-與後續集數的連結)

---

## 0. 這堂課怎麼進行

| 步驟 | 影片 | 對應課本（Thornton & Marion 5th ed.） |
|---|---|---|
| 題目與運動方程 | [▶ 00:00](https://youtu.be/b0Aex2XGzrc?t=0) | Example 2.10 (pp. 73–74) |
| 動能守恆與輻射阻尼 | [▶ 04:45](https://youtu.be/b0Aex2XGzrc?t=285) | 【口頭】(p. 76 只提到磁力不能加速粒子) |
| 去耦合、解出速度與位置 | [▶ 13:54](https://youtu.be/b0Aex2XGzrc?t=834) | Eqs. (2.73)–(2.78) (pp. 74–75) |
| 軌跡是圓、半徑 | [▶ 39:18](https://youtu.be/b0Aex2XGzrc?t=2358) | Eq. (2.79) (p. 76) |
| 轉動方向 | [▶ 47:01](https://youtu.be/b0Aex2XGzrc?t=2821) | 【口頭】 |

【口頭】上一集的例二剩下的求解步驟，老師留給學生當習題，這一集直接從例三開始。

【口頭】黑板右側列出第二章習題：2-1、2-2、2-12、2-13、2-22。

> 【課本補充】課本把磁場取在 $y$ 方向，參數記為 $\alpha = \frac{qB_0}{m}$，並只取特殊的初始條件 $\dot{x}\left(0\right) = 0$。課堂把磁場取在 $z$ 方向，參數記為 $\omega$，初始條件是一般的。

---

## 1. 題目與運動方程

[▶ 00:00](https://youtu.be/b0Aex2XGzrc?t=0)

> **例三**：帶電量為 $q$（可正可負）、質量為 $m$ 之點電荷，在外加均勻靜磁場 $\vec{B} = B\,\vec{e}_z$（$B > 0$）中之運動（忽略重力）。

- **「外加」的意思是忽略回饋**。產生磁場的那些電荷會影響這個點電荷，點電荷照理也會反過來影響它們。但只有一個點電荷，回饋很小，所以忽略。
- 沒有外加電場，所以沒有電力，只剩磁力。【口頭】磁力公式在電磁學裡推不出來，當成經驗定律接受。
- 【Q&A】[▶ 02:41](https://youtu.be/b0Aex2XGzrc?t=161) 學生問黑板上 $q$ 旁邊的符號。老師答：$q$ 可以大於 0，也可以小於 0，可能是質子，也可能是電子。

運動方程：

$$
m\ddot{\vec{r}} = \vec{F}_M = q\,\dot{\vec{r}}\times\vec{B}
$$

---

## 2. 先看守恆量：磁力不做功

[▶ 04:45](https://youtu.be/b0Aex2XGzrc?t=285)

先不急著解。兩邊同時和 $\dot{\vec{r}}$ 做內積：

$$
m\,\dot{\vec{r}}\cdot\ddot{\vec{r}} = q\,\dot{\vec{r}}\cdot\dot{\vec{r}}\times\vec{B} = 0
$$

右邊是三重積，其中兩個向量相同，所以是零。左邊是動能的時間微分：

$$
\frac{d}{dt}\left(\frac{1}{2}m\left|\dot{\vec{r}}\right|^2\right) = 0
$$

所以**動能守恆，磁力不做功**。原因：磁力時時刻刻垂直於速度，每一刻的功率都是零。

**嚴格來說這個方程式少了一項**（[▶ 07:00](https://youtu.be/b0Aex2XGzrc?t=420)）【口頭】：

- 圓周運動必有加速度，而有加速度的點電荷會發出電磁輻射，把能量帶走，動能應該越來越少。
- 所以右邊應該再加一項**輻射阻尼力**。
- 當點電荷的速率遠低於光速時，這一項小到可以忽略。以下都做這個假設，動能是**近似**守恆。

---

## 3. 解方程式

### 3.1 拆成三個分量

[▶ 13:54](https://youtu.be/b0Aex2XGzrc?t=834)

用 $\vec{e}_x\times\vec{e}_z = -\vec{e}_y$、$\vec{e}_y\times\vec{e}_z = \vec{e}_x$、$\vec{e}_z\times\vec{e}_z = 0$：

$$
m\ddot{x} = q\dot{y}B, \qquad m\ddot{y} = -q\dot{x}B, \qquad m\ddot{z} = 0
$$

**$z$ 方向**馬上解完：$\ddot{z} = 0$，所以 $\dot{z}\left(t\right) = \dot{z}\left(0\right)$ 是常數，沿磁場方向是**等速運動**。

**$x$、$y$ 方向**：定義

$$
\omega \equiv \frac{qB}{m}
$$

$\omega$ 和 $q$ 同號，**可正可負**，後面要小心。方程式變成

$$
\ddot{x} = \omega\dot{y}, \qquad \ddot{y} = -\omega\dot{x}
$$

### 3.2 去耦合

[▶ 16:28](https://youtu.be/b0Aex2XGzrc?t=988)

$x$ 的方程式裡有 $y$，$y$ 的方程式裡有 $x$，這叫**耦合（coupling）**，必須去耦合。

【口頭】一般的做法是做變數變換，用 $x$、$y$ 的某種聰明的線性組合當新變數。但這一題很簡單，直接再微分一次就行。

第一式對 $t$ 微分，再代入第二式；第二式對 $t$ 微分，再代入第一式：

$$
\dddot{x} = \omega\ddot{y} = -\omega^2\dot{x}, \qquad \dddot{y} = -\omega\ddot{x} = -\omega^2\dot{y}
$$

現在各自只含一個未知數，等於兩個一維問題。

### 3.3 解出速度

[▶ 20:03](https://youtu.be/b0Aex2XGzrc?t=1203)

把 $\dot{x}$、$\dot{y}$ 當成未知函數：

$$
\frac{d^2}{dt^2}\dot{x} = -\omega^2\dot{x}, \qquad \frac{d^2}{dt^2}\dot{y} = -\omega^2\dot{y}
$$

一般解是正弦與餘弦的線性組合：

$$
\dot{x}\left(t\right) = C\cos\omega t + D\sin\omega t, \qquad \dot{y}\left(t\right) = A\cos\omega t + G\sin\omega t
$$

【口頭】物理中有兩類二階線性常微分方程，一定要很熟：

| 方程式 | 一般解 | 性質 |
|---|---|---|
| $\ddot{f} = -\omega^2 f$ | $\cos\omega t$ 與 $\sin\omega t$ 的線性組合 | 簡諧振盪，不暴漲也不衰減 |
| $\ddot{f} = +\omega^2 f$ | $e^{\omega t}$ 與 $e^{-\omega t}$ 的線性組合 | 暴漲或衰減，不振盪 |

### 3.4 四個係數只有兩個獨立

[▶ 24:41](https://youtu.be/b0Aex2XGzrc?t=1481)

$\dot{x}$、$\dot{y}$ 本來就有關聯，所以 $A, C, D, G$ 不會全部獨立。代回 $\ddot{x} = \omega\dot{y}$：

$$
-\omega C\sin\omega t + \omega D\cos\omega t = \omega A\cos\omega t + \omega G\sin\omega t
$$

$\cos\omega t$ 與 $\sin\omega t$ 作為時間的函數是**線性獨立**的，所以對應項係數相等：

$$
G = -C, \qquad A = D
$$

【口頭】改代第二式 $\ddot{y} = -\omega\dot{x}$ 會得到一模一樣的關係，不會有新資訊。

所以 $\dot{x} = C\cos\omega t + D\sin\omega t$，$\dot{y} = D\cos\omega t - C\sin\omega t$。令 $t = 0$，就看出係數的物理意義是初始速度（[▶ 35:38](https://youtu.be/b0Aex2XGzrc?t=2138)）：$C = \dot{x}\left(0\right)$，$D = \dot{y}\left(0\right)$。

$$
\boxed{\begin{aligned}
\dot{x}\left(t\right) &= \dot{x}\left(0\right)\cos\omega t + \dot{y}\left(0\right)\sin\omega t \\
\dot{y}\left(t\right) &= \dot{y}\left(0\right)\cos\omega t - \dot{x}\left(0\right)\sin\omega t
\end{aligned}}
$$

**檢查**（[▶ 31:25](https://youtu.be/b0Aex2XGzrc?t=1885)）：$xy$ 平面的動能 $\frac{1}{2}m\left(\dot{x}^2 + \dot{y}^2\right)$ 應該守恆。平方相加時交叉項抵消，得到 $\dot{x}^2 + \dot{y}^2 = \dot{x}\left(0\right)^2 + \dot{y}\left(0\right)^2$，確實是常數。【口頭】老師要求學生用心算就要看得出來。

### 3.5 再積分一次得到位置

[▶ 32:57](https://youtu.be/b0Aex2XGzrc?t=1977)

從 $0$ 積到 $t$（定積分，上限減下限）：

$$
\begin{aligned}
x\left(t\right) - x\left(0\right) &= \frac{\dot{x}\left(0\right)}{\omega}\sin\omega t - \frac{\dot{y}\left(0\right)}{\omega}\left(\cos\omega t - 1\right) \\
y\left(t\right) - y\left(0\right) &= \frac{\dot{y}\left(0\right)}{\omega}\sin\omega t + \frac{\dot{x}\left(0\right)}{\omega}\left(\cos\omega t - 1\right)
\end{aligned}
$$

把常數項都搬到左邊，讓右邊只剩 $\sin\omega t$ 與 $\cos\omega t$：

$$
\begin{aligned}
x\left(t\right) - x\left(0\right) - \frac{\dot{y}\left(0\right)}{\omega} &= \frac{\dot{x}\left(0\right)}{\omega}\sin\omega t - \frac{\dot{y}\left(0\right)}{\omega}\cos\omega t \\
y\left(t\right) - y\left(0\right) + \frac{\dot{x}\left(0\right)}{\omega} &= \frac{\dot{y}\left(0\right)}{\omega}\sin\omega t + \frac{\dot{x}\left(0\right)}{\omega}\cos\omega t
\end{aligned}
$$

---

## 4. 軌跡是圓

[▶ 39:18](https://youtu.be/b0Aex2XGzrc?t=2358)

要看軌跡，就把 $t$ 消掉。兩式平方相加，交叉項抵消，再用 $\sin^2 + \cos^2 = 1$：

$$
\left(x\left(t\right) - x\left(0\right) - \frac{\dot{y}\left(0\right)}{\omega}\right)^2 + \left(y\left(t\right) - y\left(0\right) + \frac{\dot{x}\left(0\right)}{\omega}\right)^2 = \left(\frac{1}{\left|\omega\right|}\sqrt{\dot{x}\left(0\right)^2 + \dot{y}\left(0\right)^2}\right)^2
$$

這是一個圓：

- **圓心**：$\left(x\left(0\right) + \dfrac{\dot{y}\left(0\right)}{\omega},\; y\left(0\right) - \dfrac{\dot{x}\left(0\right)}{\omega}\right)$
- **半徑**：

$$
R = \frac{\left|\vec{v}_\perp\left(0\right)\right|}{\left|\omega\right|} = \frac{m\left|\vec{v}_\perp\left(0\right)\right|}{\left|q\right|B}
$$

其中 $\vec{v}_\perp\left(0\right)$ 是垂直磁場方向的初速度。

【口頭】合不合理？磁力線會「束縛」點電荷，不讓它在 $xy$ 平面上跑遠。$B$ 越大或 $\left|q\right|$ 越大，磁力越強，束縛越緊，圈就越小。

$xy$ 平面上等速率繞圈，$z$ 方向等速前進，合起來是**螺線（helix）**。

---

## 5. 用複數平面看轉動方向

[▶ 47:01](https://youtu.be/b0Aex2XGzrc?t=2821)

最後一個問題：順時針還是逆時針？老師說方法不只一種，這裡介紹他認為最好的：借用複數平面。

以圓心為原點，定義

$$
\tilde{x}\left(t\right) \equiv x\left(t\right) - x\left(0\right) - \frac{\dot{y}\left(0\right)}{\omega}, \qquad \tilde{y}\left(t\right) \equiv y\left(t\right) - y\left(0\right) + \frac{\dot{x}\left(0\right)}{\omega}
$$

把兩個座標合成一個複數，橫軸是實部，縱軸是虛部：

$$
\eta\left(t\right) \equiv \tilde{x}\left(t\right) + i\,\tilde{y}\left(t\right), \qquad i = \sqrt{-1}
$$

代入 3.5 的結果，把 $\dot{x}\left(0\right)$ 與 $\dot{y}\left(0\right)$ 的項分開：

$$
\eta\left(t\right) = \frac{\dot{x}\left(0\right)}{\omega}\left(\sin\omega t + i\cos\omega t\right) + \frac{\dot{y}\left(0\right)}{\omega}\left(-\cos\omega t + i\sin\omega t\right)
$$

第一個括號提出 $i$，第二個括號提出 $-1$，裡面都變成 $\cos\omega t - i\sin\omega t$。由 **Euler 公式**，這就是 $e^{-i\omega t}$：

$$
\eta\left(t\right) = \left[i\,\frac{\dot{x}\left(0\right)}{\omega} - \frac{\dot{y}\left(0\right)}{\omega}\right]e^{-i\omega t}
$$

中括號是固定的複數。隨著時間增加，只有相位角 $-\omega t$ 在變：

| 電荷 | $\omega$ | 相位角 $-\omega t$ | 轉動方向 |
|---|---|---|---|
| $q > 0$ | 正 | 變小 | **順時針** |
| $q < 0$ | 負 | 變大 | **逆時針** |

這是從 $+z$ 方向往下看（磁場指向自己）的方向。$q < 0$ 的情況老師請學生自己做，但有說出答案。

---

## 6. 一頁速查表

| 概念 / 主題 | 核心公式或結論 | 關鍵推導 / 物理意義 |
|---|---|---|
| 運動方程 | $m\ddot{\vec{r}} = q\,\dot{\vec{r}}\times\vec{B}$ | 忽略重力、回饋與輻射阻尼 |
| 磁力不做功 | $\frac{1}{2}m\lvert\dot{\vec{r}}\rvert^2$ 守恆 | 同乘 $\dot{\vec{r}}$，三重積有兩個向量相同 |
| 參數 | $\omega = \frac{qB}{m}$ | 和 $q$ 同號，可正可負 |
| 去耦合 | $\dddot{x} = -\omega^2\dot{x}$，$\dddot{y} = -\omega^2\dot{y}$ | 再微分一次，互相代入 |
| 係數的關係 | $G = -C$，$A = D$ | $\cos\omega t$、$\sin\omega t$ 線性獨立，比係數 |
| 平行磁場方向 | $\dot{z}\left(t\right) = \dot{z}\left(0\right)$ | 等速 |
| 垂直磁場方向 | 等速率圓周運動，$R = \frac{m\lvert\vec{v}_\perp\left(0\right)\rvert}{\lvert q\rvert B}$ | 平方相加消去 $t$ |
| 轉動方向 | $\eta\left(t\right) = \eta\left(0\right)e^{-i\omega t}$ | $q > 0$ 順時針，$q < 0$ 逆時針（磁場指向自己） |

---

## 7. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 同乘速度找守恆量 | 第 11–13 集（4-1 ~ 4-3）：保守力與勢能 |
| $\ddot{f} = -\omega^2 f$ 的解 | 第 17–19 集（6-1 ~ 6-3）：一維簡諧振子 |
| Euler 公式與複數平面 | 【口頭】老師說下週繼續講；第 18 集起用複數值表示法解驅迫振盪 |

---

## 附：本集一句話總結

> **磁力永遠垂直於速度，所以不做功；耦合的 $x$、$y$ 方程式再微分一次就能去耦合，解出來是沿磁場等速、垂直磁場繞圈的螺線，半徑 $\frac{m v_\perp}{\left|q\right|B}$，正電荷在磁場指向自己時順時針轉。**

---

*筆記依據林立教授「理論力學（一）」3-3 錄影逐字稿（whisper large-v3-turbo，53:04）、黑板影格與 `Thornton & Marion`（5th ed.）§2.4 Example 2.10 整理。*
