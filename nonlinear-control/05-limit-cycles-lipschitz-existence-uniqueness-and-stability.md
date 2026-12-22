---
course: 非線性控制系統（陽明交大機械系，程登湖，106 學年度）
episode: 5
lecture: Lec05（第二週 2/2）
date: 2017/9/20（Week 2，日期見錄影螢幕右下角）
video: https://youtu.be/eQ1CLYPhtAw
notes: 課本 `Khalil` 3rd ed. §2.4（pp. 54–58）、§3.1（pp. 88–91）、§4.1（pp. 112–113）
---

# 第 5 集 · 第二週 (2/2)：極限環、Lipschitz 條件、解的存在唯一性與穩定性定義 [▶ 影片](https://youtu.be/eQ1CLYPhtAw)

← 上一集：[04](04-nonlinear-controllability-and-lie-brackets.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[06](06-reachable-set-linearization-and-observability.md) →

> **課程**：非線性控制系統（Nonlinear Control Systems），國立陽明交通大學（原交通大學 106 學年度）機械工程學系 — 第 5 集
> **講者**：程登湖教授
> **來源**：YouTube 錄影逐字稿（58:36，whisper large-v3-turbo，英語為主）＋ 影片投影片／黑板畫面核對 ＋ 課本 `Khalil` 3rd ed. §2.4、§3.1、§4.1
> **標記說明**：
> - `【口頭】` 講者口頭補充，投影片沒有
> - `【課堂討論】` 講者提問、學生回答
> - `【課本補充】` 指定課本 Khalil 3rd ed. 有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「controllability」聽成「variability」，「full rank」聽成「four-rank／flowing」，「Lipschitz」聽成「Lipschitz-Gerrard's／lipperturous／libsuous／Dipschel's／libschews」，「locally Lipschitz」聽成「Noclery ratios」，「asymptotically stable」聽成「as syntactically stable／syntagric stable」，「equilibrium point」聽成「equivalent point／ground point／grand point」，「continuously differentiable」聽成「continually differentiable」，「Van der Pol 的 $\varepsilon$」聽成「epsilon point」。以下正文均已依投影片與黑板還原。

> 這一集先補完可控性必要條件中 **span** 的意思，再為後面的穩定性理論打地基：什麼是**極限環**；函數有多「平滑」（$C^0$、可微、$C^1$、**Lipschitz**）；ODE 的解**存不存在、唯不唯一**；最後給出平衡點**穩定、不穩定、漸近穩定**的 $\varepsilon$–$\delta$ 定義。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 複習：可控性與 span](#1-複習可控性與-span)
- [2. 極限環（Limit Cycle）](#2-極限環limit-cycle)
  - [2.1 週期軌道的定義與簡諧運動](#21-週期軌道的定義與簡諧運動)
  - [2.2 Van der Pol 振盪器：穩定與不穩定的極限環](#22-van-der-pol-振盪器穩定與不穩定的極限環)
- [3. 函數的平滑程度](#3-函數的平滑程度)
  - [3.1 連續（$C^0$）](#31-連續c0)
  - [3.2 可微（Differentiable）](#32-可微differentiable)
  - [3.3 連續可微（$C^1$）](#33-連續可微c1)
  - [3.4 可微但不是 $C^1$ 的例子](#34-可微但不是-c1-的例子)
  - [3.5 $C^k$ 與平滑函數](#35-ck-與平滑函數)
- [4. Lipschitz 條件](#4-lipschitz-條件)
  - [4.1 定義：斜率有上界](#41-定義斜率有上界)
  - [4.2 三個例子](#42-三個例子)
  - [4.3 包含關係](#43-包含關係)
- [5. ODE 解的存在性與唯一性](#5-ode-解的存在性與唯一性)
  - [5.1 為什麼控制要關心這件事？](#51-為什麼控制要關心這件事)
  - [5.2 存在性（Theorem 1）](#52-存在性theorem-1)
  - [5.3 唯一性（Theorem 2）](#53-唯一性theorem-2)
  - [5.4 例題：$\dot{x} = \sqrt{x}$ 有不只一個解](#54-例題dotx--sqrtx-有不只一個解)
  - [5.5 例題：$y' = 2y/x$](#55-例題y--2yx)
- [6. 鄰域與穩定性的定義](#6-鄰域與穩定性的定義)
  - [6.1 鄰域（Neighborhood）](#61-鄰域neighborhood)
  - [6.2 穩定、不穩定、漸近穩定](#62-穩定不穩定漸近穩定)
- [7. 一頁速查表](#7-一頁速查表)
- [8. 與後續集數的連結](#8-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本 |
|---|---|---|
| 複習非線性可控性、span 與必要條件 | [▶ 00:00](https://youtu.be/eQ1CLYPhtAw?t=0) | 接續第 04 集 |
| 極限環、Van der Pol 振盪器 | [▶ 10:25](https://youtu.be/eQ1CLYPhtAw?t=625) | `Khalil` §2.4（pp. 54–58） |
| 連續、可微、連續可微 | [▶ 13:40](https://youtu.be/eQ1CLYPhtAw?t=820) | — |
| Lipschitz 條件 | [▶ 27:10](https://youtu.be/eQ1CLYPhtAw?t=1630) | `Khalil` §3.1（pp. 88–91） |
| 解的存在性與唯一性 | [▶ 33:35](https://youtu.be/eQ1CLYPhtAw?t=2015) | `Khalil` §3.1（pp. 88–90） |
| 鄰域；穩定、不穩定、漸近穩定 | [▶ 51:29](https://youtu.be/eQ1CLYPhtAw?t=3089) | `Khalil` §4.1（pp. 112–113） |

---

## 1. 複習：可控性與 span

[▶ 00:00](https://youtu.be/eQ1CLYPhtAw?t=0) 線性系統檢查 $C = \left[B\ \vert\ AB\ \vert\ A^2B\ \vert\ \cdots\right]$，非線性系統改成檢查由 $\left[f, g\right]$、$\left[f, \left[f, g\right]\right]$、$\left[g, \left[f, g\right]\right]$ 等 Lie bracket 排成的矩陣，兩者都看是否滿秩。

【口頭】例如 $B = \left[0\ 0\ 1\right]^T$、$AB = \left[0\ 1\ 0\right]^T$：輸入一開始只影響第三個狀態，下一個時間步透過 $A$ 傳到第二個狀態，影響力隨時間往外傳。

**必要條件**（[▶ 03:30](https://youtu.be/eQ1CLYPhtAw?t=210)）：$\left[f, g\right] \notin \mathrm{span}\left\{f, g\right\}$。這裡說明 span 是什麼。

> **Span**：一組向量的所有線性組合。
> $$
> \mathrm{span}\left\{x_1, x_2\right\} = \left\{\alpha x_1 + \beta x_2 : \alpha, \beta \in \mathbb{R}\right\}
> $$

- **二維例子**：$x_1 = \left[1, 0\right]$、$x_2 = \left[1, 1\right]$。例如 $x_3 = 2x_1 + 3x_2$ 就在 span 裡。這兩個向量的 span 是整個平面。
- **三維例子**：$f = \left[1, 0, 0\right]$、$g = \left[0, 1, 0\right]$，span 是 $xy$ 平面。$h = \left[0, 0, 1\right]$ **不在**這個 span 裡。

**為什麼是必要條件？**（[▶ 08:10](https://youtu.be/eQ1CLYPhtAw?t=490)）如果 $\left[f, g\right]$ 還是落在 $xy$ 平面，那麼不管怎麼組合，都離不開這個平面，$z$ 方向的狀態就永遠控制不到。

---

## 2. 極限環（Limit Cycle）

### 2.1 週期軌道的定義與簡諧運動

[▶ 10:40](https://youtu.be/eQ1CLYPhtAw?t=640) 投影片把極限環描述為「週期性的封閉軌道」（a periodic and closed orbit）：

$$
x\left(t + T\right) = x\left(t\right),\quad \forall t > 0,\ \text{對某個 } T > 0
$$

$T$ 是週期：每過 $T$ 秒，狀態就回到原處。在相平面上，軌跡是一個封閉的圈。

投影片例子是簡諧運動 $x = \cos\left(\omega t + x_0\right)$，週期 $T = 2\pi\sqrt{\dfrac{m}{k}}$。

> 以下**不是逐字稿內容**，是依公式推論的：投影片的動態寫成 $\ddot{x} = -kx$，但要得到 $T = 2\pi\sqrt{m/k}$，應該是 $m\ddot{x} = -kx$（即 $\omega = \sqrt{k/m}$）。

> 【課本補充】**來源對照**：依 `Khalil` §2.4（p. 55、p. 58），簡諧振盪器有一整片連續的封閉軌道，**振幅由初始條件決定**，並不叫極限環；**極限環專指孤立的週期軌道**（isolated periodic orbit），例如下面的 Van der Pol。老師隨後也說極限環的振幅通常與初始條件無關（[▶ 11:40](https://youtu.be/eQ1CLYPhtAw?t=700)），與課本一致。

### 2.2 Van der Pol 振盪器：穩定與不穩定的極限環

[▶ 12:00](https://youtu.be/eQ1CLYPhtAw?t=720) 投影片（取自 `Khalil` Example 2.6、Fig. 2.19，p. 57）：

$$
\begin{cases}
\dot{x}_1 = x_2 \\
\dot{x}_2 = -x_1 + \varepsilon\left(1 - x_1^2\right)x_2
\end{cases}
\qquad \text{(a) } \varepsilon = 0.2,\quad \text{(b) } \varepsilon = 1.0
$$

- 從軌道**外面**出發，會往內收到軌道上。
- 從軌道**裡面**出發，會往外擴到軌道上。
- 兩個 $\varepsilon$ 的軌道形狀不同，但都是**穩定的極限環**。

**不穩定的極限環**（[▶ 13:02](https://youtu.be/eQ1CLYPhtAw?t=782)）：投影片把第二式的符號反過來，

$$
\dot{x}_2 = -x_1 - \varepsilon\left(1 - x_1^2\right)x_2
$$

這時從軌道外出發會發散，從軌道內出發會收斂到原點，軌跡都**離開**這個軌道。【口頭】雖然有些初始條件會收斂，但有些會發散，所以不能說它穩定。

> **「穩定」在這裡有兩種對象，要分清楚。** 以下**不是逐字稿內容**，是依課本定義整理的：老師說極限環「穩定但不是漸近穩定」（[▶ 11:57](https://youtu.be/eQ1CLYPhtAw?t=717)），意思是狀態留在軌道上、不會停在一點。課本說的穩定極限環，是指附近的軌跡都趨近**那個軌道**（`Khalil` p. 58）；而第 6 節的定義談的是**平衡點**。以 $\varepsilon > 0$ 的 Van der Pol 來說，軌道是穩定的極限環，但原點這個平衡點其實**不穩定**，因為靠近原點的軌跡都會往外跑。

---

## 3. 函數的平滑程度

[▶ 13:40](https://youtu.be/eQ1CLYPhtAw?t=820) **為什麼要談函數？** 線性系統 $\dot{x} = -ax$ 解得出 $x\left(t\right) = ce^{-at}$；非線性系統例如 $\dot{x} = -x^3 + \sin\left(x\right) + \cdots$，解通常寫不出來。這時至少要能從右端的函數判斷：**解存在嗎？唯一嗎？** 答案取決於函數有多平滑。

### 3.1 連續（$C^0$）

[▶ 14:45](https://youtu.be/eQ1CLYPhtAw?t=885) 投影片定義：

$$
\left\|x_1 - x_2\right\| < \delta \implies \left\|f\left(x_1\right) - f\left(x_2\right)\right\| < \varepsilon
$$

白話：$x$ 靠得很近，函數值也要靠得很近，**不能跳**。

> 以下**不是逐字稿內容**，是補上完整的量詞：對**每一個** $\varepsilon > 0$，都**找得到**一個 $\delta > 0$ 使上式成立。是先給 $\varepsilon$、再找 $\delta$，不是兩個任意正數。

**反例**：

$$
f\left(x\right) = \begin{cases} 0, & x < 0 \\ 1, & x \ge 0 \end{cases}
$$

$f\left(0^-\right) = 0$、$f\left(0^+\right) = 1$，在 $x = 0$ 跳了一下，所以不連續。

### 3.2 可微（Differentiable）

[▶ 15:50](https://youtu.be/eQ1CLYPhtAw?t=950) 若極限

$$
f'\left(x\right) = \lim_{h \to 0}\frac{f\left(x + h\right) - f\left(x\right)}{h}
$$

**存在**，則 $f$ 在 $x$ 可微。極限存在等價於**左右極限相等**：

$$
\lim_{h \to 0^+}\frac{f\left(x + h\right) - f\left(x\right)}{h} = \lim_{h \to 0^-}\frac{f\left(x + h\right) - f\left(x\right)}{h}
$$

**例子**（[▶ 18:00](https://youtu.be/eQ1CLYPhtAw?t=1080)）：$x < 0$ 時 $f = 0$，$x \ge 0$ 時 $f = x$。在 $x = 0$：

- 右極限：$\dfrac{f\left(h\right) - f\left(0\right)}{h} = \dfrac{h}{h} = 1$
- 左極限：$\dfrac{f\left(h\right) - f\left(0\right)}{h} = \dfrac{0}{h} = 0$

$1 \ne 0$，所以在 $x = 0$ **不可微**，但它是**連續**的。

**可微 $\Rightarrow$ 連續，反過來不成立。**

> ⚠️ 逐字稿缺字：[▶ 21:14](https://youtu.be/eQ1CLYPhtAw?t=1274) 字幕寫「Continuous, that means it's differentiable. But differentiable means it's continuous.」，前半句與例子矛盾。老師接著說可微必定連續、「but now vice versa」，應為「but **not** vice versa」。

### 3.3 連續可微（$C^1$）

[▶ 21:40](https://youtu.be/eQ1CLYPhtAw?t=1300) 要滿足兩件事：

1. $f'\left(x\right)$ **存在**（可微）；
2. $f'\left(x\right)$ 本身是**連續**函數。

例如 $e^x$、$\sin x$ 都是 $C^1$。3.2 節的例子在 $x = 0$ 連導數都沒有，所以不是 $C^1$。

### 3.4 可微但不是 $C^1$ 的例子

[▶ 24:40](https://youtu.be/eQ1CLYPhtAw?t=1480) 投影片：

$$
f\left(x\right) = \begin{cases} x^2\sin\left(\dfrac{1}{x}\right), & x \ne 0 \\[6pt] 0, & x = 0 \end{cases}
\qquad
f'\left(x\right) = \begin{cases} -\cos\left(\dfrac{1}{x}\right) + 2x\sin\left(\dfrac{1}{x}\right), & x \ne 0 \\[6pt] 0, & x = 0 \end{cases}
$$

**$x \ne 0$ 時**：用乘法律與鏈鎖律，

$$
f'\left(x\right) = 2x\sin\left(\frac{1}{x}\right) + x^2\cos\left(\frac{1}{x}\right)\cdot\left(-\frac{1}{x^2}\right) = 2x\sin\left(\frac{1}{x}\right) - \cos\left(\frac{1}{x}\right)
$$

**$x = 0$ 時**：以下這一步**不是逐字稿內容**，是由導數定義補上的（投影片直接寫結果 $0$）：

$$
f'\left(0\right) = \lim_{h \to 0}\frac{h^2\sin\left(1/h\right) - 0}{h} = \lim_{h \to 0} h\sin\left(\frac{1}{h}\right) = 0
\qquad \left(\text{因為 } \left|h\sin\left(1/h\right)\right| \le \left|h\right|\right)
$$

所以 $f$ 處處可微。

**$f'$ 在 $0$ 連續嗎？** 當 $x \to 0$：

- $2x\sin\left(1/x\right) \to 0$，沒問題；
- $-\cos\left(1/x\right)$ 一直在 $-1$ 和 $1$ 之間來回跳，**極限不存在**。

$f'$ 不會趨近 $f'\left(0\right) = 0$，所以 $f'$ 不連續，$f$ **可微但不是 $C^1$**。

### 3.5 $C^k$ 與平滑函數

[▶ 50:30](https://youtu.be/eQ1CLYPhtAw?t=3030)

| 記號 | 意思 |
|---|---|
| $C^0$ | 連續 |
| $C^1$ | 一階導數存在且連續 |
| $C^k$ | $f', f'', \dots, f^{\left(k\right)}$ 都存在且連續 |
| $C^\infty$ | 任意階導數都存在，稱為**平滑函數（smooth function）**，如 $e^x$、$\sin x$、$\cos x$ |

> 老師在 [▶ 24:20](https://youtu.be/eQ1CLYPhtAw?t=1460) 把 $C^0$ 說成「連續但不可微」。以下**不是逐字稿內容**，是依定義釐清：$C^0$ 只要求連續，可不可微都可以，所以 $C^1$ 函數也都是 $C^0$ 函數。

---

## 4. Lipschitz 條件

### 4.1 定義：斜率有上界

[▶ 27:10](https://youtu.be/eQ1CLYPhtAw?t=1630)

> **定義**：函數 $f: X \to Y$ 稱為 **Lipschitz 連續**，如果存在實數 $L \ge 0$，使得對所有 $x_1, x_2 \in X$（$x_1 \ne x_2$），
> $$
> \frac{\left\|f\left(x_1\right) - f\left(x_2\right)\right\|}{\left\|x_1 - x_2\right\|} \le L
> $$

**意義**：左邊是任兩點連線的斜率大小，$L$ 就是**斜率的上界**。只要斜率不會衝到無限大，就是 Lipschitz。

### 4.2 三個例子

[▶ 28:20](https://youtu.be/eQ1CLYPhtAw?t=1700)

| 函數 | 導數 | 是 Lipschitz 嗎？ | 說明了什麼 |
|---|---|---|---|
| $f\left(x\right) = \lvert x \rvert$ | $x > 0$ 為 $1$，$x < 0$ 為 $-1$，$x = 0$ 不存在 | **是**（$L = 1$） | Lipschitz **不保證**可微 |
| $f\left(x\right) = \sqrt{x}$ | $\dfrac{1}{2\sqrt{x}} \to \infty$（$x \to 0^+$） | **不是**（在 $0$ 附近無限陡） | 連續**不保證** Lipschitz |
| $f\left(x\right) = \sin\left(\dfrac{1}{x}\right)$ | $-\dfrac{1}{x^2}\cos\left(\dfrac{1}{x}\right)$，$x \to 0$ 時無界 | **不是** | 在 $x = 0$ 沒有定義，值在 $-1$ 與 $1$ 間越振越快 |

$\lvert x \rvert$ 為什麼是 Lipschitz？由反三角不等式 $\bigl|\,\lvert x_1 \rvert - \lvert x_2 \rvert\,\bigr| \le \lvert x_1 - x_2 \rvert$，取 $L = 1$ 即可。

【口頭】一般的機械系統不會長得這麼奇怪，舉這些特例是為了幫助理解定義。

> 投影片寫 $\sqrt{x}$ 在 $x = 0$ 不可微是「since $\sqrt{x}$ is not defined」。以下**不是逐字稿內容**，是更正：$\sqrt{0} = 0$ 有定義；沒有定義的是**導數** $\dfrac{1}{2\sqrt{x}}$ 在 $x = 0$ 的值。

### 4.3 包含關係

[▶ 33:15](https://youtu.be/eQ1CLYPhtAw?t=1995) 老師的結論：Lipschitz 不保證可微，可微也不保證 Lipschitz，但 **$C^1$ 保證 Lipschitz**。

> 【課本補充】`Khalil` §3.1（pp. 89–91）把話說得更精確：
> - **局部 Lipschitz（locally Lipschitz）**：每一點都有一個鄰域，在裡面滿足 Lipschitz 條件（各處的 $L$ 可以不同）。
> - **全域 Lipschitz（globally Lipschitz）**：在整個 $\mathbb{R}^n$ 用同一個 $L$ 就成立。
> - **Lemma 3.2**：$C^1$ $\Rightarrow$ **局部** Lipschitz。
> - **Lemma 3.3**：$C^1$ 函數要全域 Lipschitz，若且唯若 $\partial f/\partial x$ 在 $\mathbb{R}^n$ 上一致有界。
>
> 所以 $C^1$ 只保證「局部」。例如 $f\left(x\right) = x^2$ 是 $C^1$，但斜率 $2x$ 沒有上界，不是全域 Lipschitz。

整理成一條鏈：

$$
C^1 \implies \text{局部 Lipschitz} \implies C^0
$$

兩個箭頭反過來都不成立，反例分別是 $\left|x\right|$ 與 $\sqrt{x}$。

---

## 5. ODE 解的存在性與唯一性

### 5.1 為什麼控制要關心這件事？

[▶ 33:35](https://youtu.be/eQ1CLYPhtAw?t=2015)

- 非線性 ODE 通常解不出來，但仍然可以設計控制器，並證明「不管從哪裡出發，最後都會到平衡點」。中間怎麼走不知道，但至少要確定**解存在**，最好還**唯一**。
- 若有好幾個解，給了同樣的控制和初始條件，機器人卻可能走不同的路。這時必須證明**每一個**解都穩定，非常麻煩（[▶ 47:03](https://youtu.be/eQ1CLYPhtAw?t=2823)）。
- 控制器會改變右端的函數（[▶ 45:55](https://youtu.be/eQ1CLYPhtAw?t=2755)）。黑板例子：開迴路 $\dot{x} = -x + 5 + u$，代入 $u = -x - 5$，閉迴路變成 $\dot{x} = -2x$。所以要檢查的是**閉迴路**的 $F\left(x\right)$。【口頭】投稿到好的期刊時，審查者會問這件事。

考慮

$$
\dot{x} = F\left(x\right),\qquad x\left(t_0\right) = x_0
$$

### 5.2 存在性（Theorem 1）

[▶ 36:04](https://youtu.be/eQ1CLYPhtAw?t=2164)

> **Theorem 1（存在性）**：若 $F\left(x\right)$ 在包含 $x_0$ 的某個區域 $R \triangleq \left\{x : x_0 - \delta < x < x_0 + \delta\right\}$ 內**連續**，則**存在**一個解（至少在 $t_0$ 附近的一小段時間）。

> 投影片寫解「$x = f\left(x\right)$ is defined in $x_0 - \delta_1 < x < x_0 + \delta_1$」。以下**不是逐字稿內容**，是更正：解是**時間**的函數 $x\left(t\right)$，定理保證的是在 $t_0$ 附近的一段**時間**內存在。課堂附的補充講義用的是 $y' = F\left(x, y\right)$，自變數是 $x$，投影片應是由此改寫而混用了符號。課本 `Khalil` Theorem 3.1（pp. 88–89）的寫法是在 $\left[t_0, t_0 + \delta\right]$ 上。

**例子：$\dot{x} = \mathrm{sgn}\left(x\right)$**（[▶ 38:17](https://youtu.be/eQ1CLYPhtAw?t=2297)）

- $x\left(0\right) = 0$：$F$ 在 $0$ 不連續，定理條件不成立。老師說這時沒有解。
- $x\left(0\right) = 1$：把 $R$ 取在右半邊，$F = 1$ 連續，所以有解。

> 以下**不是逐字稿內容**，是推論的：定理是**充分條件**，不連續只表示「不保證有解」。以 $x\left(0\right) = 0$ 來說，若定義 $\mathrm{sgn}\left(0\right) = 0$，則 $x\left(t\right) \equiv 0$ 就是一個解，而 $x\left(t\right) = t$ 在 $t > 0$ 也滿足方程式。有沒有解，要看 $\mathrm{sgn}\left(0\right)$ 怎麼定義，以及採用哪一種「解」的定義。

### 5.3 唯一性（Theorem 2）

[▶ 44:20](https://youtu.be/eQ1CLYPhtAw?t=2660)

> **Theorem 2（唯一性）**：若 $F\left(x\right)$ **和** $\dfrac{\partial F}{\partial x}$ 在 $R$ 上都**連續**（也就是 $F$ 是 $C^1$），則解在 $t_0$ 附近存在且**唯一**。

> 【課本補充】投影片在條件旁註「i.e., $F\left(x\right)$ is Lipschitz」。兩者不完全相同：$C^1$ 比 Lipschitz 更強。`Khalil` Theorem 3.1（pp. 88–89）只要求**局部 Lipschitz** 就能保證解存在且唯一，所以像 $\dot{x} = \left|x\right|$ 這種不是 $C^1$、但是 Lipschitz 的系統，解也是唯一的。

| $F$ 的性質 | 保證什麼 |
|---|---|
| 連續 | 解**存在**（可能不只一個） |
| 局部 Lipschitz（或更強的 $C^1$） | 解**存在且唯一** |

### 5.4 例題：$\dot{x} = \sqrt{x}$ 有不只一個解

[▶ 41:15](https://youtu.be/eQ1CLYPhtAw?t=2475) 考慮 $\dot{x} = \sqrt{x}$、$x\left(0\right) = 0$。

**解 1**：$x\left(t\right) = 0$。左邊 $\dot{x} = 0$，右邊 $\sqrt{0} = 0$。✓

**解 2**：$x\left(t\right) = \dfrac{t^2}{4}$（$t \ge 0$）。

$$
\dot{x} = \frac{2t}{4} = \frac{t}{2},\qquad \sqrt{x} = \sqrt{\frac{t^2}{4}} = \frac{t}{2} \quad ✓
$$

兩個都滿足方程式，也都從 $0$ 出發。**解存在，但不唯一。**

**原因**（投影片）：$F\left(x\right) = \sqrt{x}$ 在 $x = 0$ 附近不是 Lipschitz，因為 $F'\left(x\right) = \dfrac{1}{2\sqrt{x}} \to \infty$。

> **來源對照**：老師在 [▶ 40:20](https://youtu.be/eQ1CLYPhtAw?t=2420) 先說 $\sqrt{x}$ 在 $0$ 沒有定義、所以無解，黑板也寫「not defined at $x = 0$」；接著投影片給出上面兩個解。以**投影片的兩個解為準**（代入即可驗證）。

> 以下**不是逐字稿內容**，是推論的：其實有**無限多個**解。對任何 $c \ge 0$，先在 $0$ 停留到 $t = c$ 再出發：
> $$
> x\left(t\right) = \begin{cases} 0, & 0 \le t \le c \\ \dfrac{\left(t - c\right)^2}{4}, & t > c \end{cases}
> $$
> 都滿足方程式。

### 5.5 例題：$y' = 2y/x$

[▶ 47:50](https://youtu.be/eQ1CLYPhtAw?t=2870) 老師用補充講義的 Example 5 說明。這裡自變數是 $x$、未知函數是 $y$：

$$
y' = \frac{2y}{x},\quad y\left(x_0\right) = y_0,\qquad F\left(x, y\right) = \frac{2y}{x},\quad \frac{\partial F}{\partial y} = \frac{2}{x}
$$

$F$ 與 $\partial F/\partial y$ 在 $x \ne 0$ 時都連續，所以講義的結論是：

| 初始條件 | 結果 |
|---|---|
| $x_0 \ne 0$ | 在 $x_0$ 附近有**唯一**解 |
| $x_0 = 0,\ y_0 \ne 0$ | **沒有**解 |
| $\left(x_0, y_0\right) = \left(0, 0\right)$ | **無限多**個解 |

> 以下**不是逐字稿內容**，是補算的：分離變數 $\dfrac{dy}{y} = \dfrac{2\,dx}{x}$，得 $y = Cx^2$。所有曲線都通過原點，所以從 $\left(0, 0\right)$ 出發有無限多條；而 $x = 0$ 時 $y$ 必為 $0$，所以 $y_0 \ne 0$ 沒有解。

> 老師口頭說從 $0$ 出發會有許多解，這對應表中的 $\left(0, 0\right)$ 那一列；$y_0 \ne 0$ 時則是無解。

---

## 6. 鄰域與穩定性的定義

### 6.1 鄰域（Neighborhood）

[▶ 51:29](https://youtu.be/eQ1CLYPhtAw?t=3089)

> 點 $p \in X$ 的**鄰域** $N_r\left(p\right) \subset X$，是所有滿足 $d\left(p, q\right) < r$ 的點 $q \in X$ 所成的集合。

也就是以 $p$ 為圓心、$r$ 為半徑的圓盤內部。「附近」就是「距離小於 $r$」。

### 6.2 穩定、不穩定、漸近穩定

[▶ 53:47](https://youtu.be/eQ1CLYPhtAw?t=3227) 考慮自治系統 $\dot{x} = f\left(x\right)$，$f: D \to \mathbb{R}^n$ 為**局部 Lipschitz**，$x_e = 0$ 是平衡點，即 $f\left(x_e\right) = 0$。

| 名稱 | 投影片的條件 | 白話 |
|---|---|---|
| **穩定（stable）** | $\exists\,\delta > 0$，$\lVert x\left(0\right) - x_e \rVert < \delta \Rightarrow \lVert x\left(t\right) - x_e \rVert < \varepsilon,\ \forall t$ | 出發得夠近，就**永遠待在附近** |
| **不穩定（unstable）** | 不是穩定 | 再怎麼靠近出發，都可能跑遠 |
| **漸近穩定（asymptotically stable）** | $\exists\,\delta > 0$，$\lVert x\left(0\right) - x_e \rVert < \delta \Rightarrow \lim_{t \to \infty}\lVert x\left(t\right) - x_e \rVert = 0$ | 不只待在附近，最後還**回到平衡點** |

**$\delta$ 和 $\varepsilon$ 的角色**：$\delta$ 管**出發點**離平衡點多近，$\varepsilon$ 管**之後**可以離多遠。

> 【課本補充】`Khalil` Definition 4.1（p. 112）比投影片多兩個重點：
> 1. **穩定**是「對**每一個** $\varepsilon > 0$，都存在 $\delta = \delta\left(\varepsilon\right) > 0$」。像挑戰遊戲：對方先開出任意小的 $\varepsilon$，你都要找得到對應的 $\delta$。
> 2. **漸近穩定 = 穩定 + 收斂**。只有收斂還不夠，必須先是穩定的。

**例子**：

- 【口頭】老師用在圓形軌道上打轉、不發散也不停下的情形，說明「穩定但不是漸近穩定」（[▶ 57:21](https://youtu.be/eQ1CLYPhtAw?t=3441)），並以極限環為例。
- 【課本補充】`Khalil`（p. 113）用單擺說明：無摩擦時，下垂點附近是封閉軌道，**穩定但非漸近穩定**；有摩擦時軌跡會螺旋收回，**漸近穩定**；倒立點 $\left(\pi, 0\right)$ **不穩定**。

> 以下**不是逐字稿內容**，是依課本定義釐清：「穩定但非漸近穩定」的標準例子是**中心點**（如無摩擦單擺、簡諧振盪器），因為軌道可以任意靠近平衡點。Van der Pol 的極限環不適合當這個例子：從原點附近出發，會被推到半徑約為 $2$ 的軌道上，$\varepsilon$ 取得比軌道小就辦不到，所以原點不穩定（見 2.2 節的說明）。

---

## 7. 一頁速查表

### 函數的平滑程度

| 性質 | 條件 | 關鍵一步／反例 |
|---|---|---|
| 連續 $C^0$ | 對每個 $\varepsilon$ 找得到 $\delta$ | 階梯函數在 $0$ 跳躍，不連續 |
| 可微 | $\lim_{h \to 0}\dfrac{f\left(x+h\right) - f\left(x\right)}{h}$ 存在 | 檢查左右極限是否相等 |
| 連續可微 $C^1$ | $f'$ 存在且連續 | $x^2\sin\left(1/x\right)$ 可微但不是 $C^1$：$\cos\left(1/x\right)$ 在 $0$ 沒有極限 |
| Lipschitz | $\lVert f\left(x_1\right) - f\left(x_2\right) \rVert \le L\lVert x_1 - x_2 \rVert$ | 斜率有上界；$\lvert x \rvert$ 是，$\sqrt{x}$ 不是 |
| 關係 | $C^1 \Rightarrow$ 局部 Lipschitz $\Rightarrow C^0$ | 反向的反例：$\lvert x \rvert$、$\sqrt{x}$ |

### 解的存在與唯一

| 條件（$\dot{x} = F\left(x\right)$，在 $x_0$ 附近） | 結論 | 例子 |
|---|---|---|
| $F$ 連續 | 解存在 | $\dot{x} = \sqrt{x},\ x\left(0\right) = 0$：$0$ 與 $t^2/4$ 都是解 |
| $F$ 局部 Lipschitz 或 $C^1$ | 解存在且唯一 | 檢查的是**閉迴路**的 $F$ |

### 週期與穩定

| 概念 | 條件 | 關鍵一步 |
|---|---|---|
| 週期軌道 | $x\left(t + T\right) = x\left(t\right)$ | 相平面上是封閉曲線 |
| 極限環 | **孤立**的週期軌道 | 振幅與初始條件無關；簡諧運動不算 |
| 穩定 | $\lVert x\left(0\right) - x_e \rVert < \delta \Rightarrow \lVert x\left(t\right) - x_e \rVert < \varepsilon$ | 先給任意 $\varepsilon$，再找 $\delta$ |
| 漸近穩定 | 穩定，且 $x\left(t\right) \to x_e$ | 兩個條件缺一不可 |

---

## 8. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 穩定、漸近穩定的定義 | 第 06–08 集（第三至四週）：Lyapunov 定理 |
| 鄰域、局部與全域 | 第 08 集（第四週）：Global／Semi-Global／Local Stability |
| 局部 Lipschitz 的前提 | 第 06–11 集：各個穩定性定理的假設 |

---

## 附：本集一句話總結

> **右端函數夠平滑（局部 Lipschitz），ODE 的解才保證存在又唯一；有了這個前提，才能問「從平衡點附近出發，會不會一直待在附近（穩定）、最後會不會回來（漸近穩定）」。**

---

*筆記依據程登湖教授「非線性控制系統」Lec05 第二週 (2/2) 錄影逐字稿（whisper large-v3-turbo，58:36）、影片投影片／黑板畫面與課本 `Khalil` 3rd ed. §2.4、§3.1、§4.1 整理。*
