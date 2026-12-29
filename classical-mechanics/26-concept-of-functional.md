---
course: 理論力學（一）（中興大學物理系，林立）
episode: 26
lecture: 9-1（泛函的概念）
date: —
video: https://youtu.be/UMOpUzD6kZw
notes: 課本 `Thornton & Marion` Ch. 6 §§6.1–6.2 (pp. 207–208)
---

# 第 26 集 · 9-1：泛函的概念 [▶ 影片](https://youtu.be/UMOpUzD6kZw)

← 上一集：[25](25-greens-function-and-chapter-3-wrapup.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[27](27-functional-extrema-and-variation.md) →

> **課程**：理論力學（一）（Classical Mechanics I），國立中興大學物理系 — 第 26 集
> **講者**：林立教授
> **來源**：YouTube 錄影逐字稿（55:22，whisper large-v3-turbo）＋ 黑板影格核對 ＋ 課本 `Thornton & Marion`（5th ed.）§§6.1–6.2, pp. 207–208
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「泛函」聽成「范韓／泛寒／犯法／半排／范團」、「函數」聽成「韓數／寒數」、「黑盒子」聽成「黑核子／配合」、「自變數／應變數」聽成「次變數／字變書／硬變數」、「Euler 方程」聽成「Oiler 方程」、「拋物線」聽成「拋路線」、「數目字」聽成「數目次」、「脈衝型」聽成「慢充型／脈中力」、「因果律」聽成「因果率」、「簡諧振子」聽成「野鮮症子」、「線性疊加」聽成「線型疊加」、「常微分方程」聽成「長為方」、「求和」聽成「酬核／抽合」、「$N$ 元函數」聽成「恩人函數／恩人寒」、「$N \to +\infty$」聽成「恩趨近於政務重大／眾無窮大」、「$0^+$」聽成「零正／林鄭」、「雙行道」聽成「雙形道」、「奴才」聽成「農才」、「第 $x$ 個」聽成「dx 個」、「第 $a + 0^+$ 個」聽成「dA 加零個」等。15:34–16:37、25:34–26:04、44:21–45:29、47:07–48:40、53:26–54:26 是寫黑板的空檔，字幕為雜訊，略過。以下正文依黑板影格還原，不再逐處標註。

> 從這一集開始準備**分析力學**的數學工具：**變分法**。第一步是認識**泛函**：函數是「輸入數字，輸出數字」；泛函是「輸入**一整個函數**，輸出數字」。泛函不是全新的東西，它就是變數有無窮多個的多元函數。

---

## 目錄

- [0. 這堂課怎麼進行](#0-這堂課怎麼進行)
- [1. 更正第 24 集](#1-更正第-24-集)
- [2. 接下來要學什麼](#2-接下來要學什麼)
- [3. 什麼是泛函](#3-什麼是泛函)
  - [3.1 定義](#31-定義)
  - [3.2 三個例子](#32-三個例子)
  - [3.3 這門課只用積分型的泛函](#33-這門課只用積分型的泛函)
- [4. 泛函就是無窮多元的函數](#4-泛函就是無窮多元的函數)
  - [4.1 從多元函數走到泛函](#41-從多元函數走到泛函)
  - [4.2 從泛函走回多元函數](#42-從泛函走回多元函數)
- [5. 為什麼被積函數不是泛函](#5-為什麼被積函數不是泛函)
- [6. 一頁速查表](#6-一頁速查表)
- [7. 與後續集數的連結](#7-與後續集數的連結)

---

## 0. 這堂課怎麼進行

| 步驟 | 影片 | 對應課本（Thornton & Marion 5th ed.） |
|---|---|---|
| 更正第 24 集 | [▶ 00:00](https://youtu.be/UMOpUzD6kZw?t=0) | 【口頭】 |
| 第六章要學什麼 | [▶ 03:33](https://youtu.be/UMOpUzD6kZw?t=213) | §6.1 (p. 207) |
| 泛函的定義和例子 | [▶ 06:07](https://youtu.be/UMOpUzD6kZw?t=367) | Eq. (6.1) (p. 207) |
| 泛函就是無窮多元的函數 | [▶ 24:30](https://youtu.be/UMOpUzD6kZw?t=1470) | 【口頭】 |
| 被積函數不是泛函 | [▶ 45:29](https://youtu.be/UMOpUzD6kZw?t=2729) | 【口頭】 |

> 符號對照：課堂的泛函是 $F$，在課本是 $J$；課堂的積分上下限 $a$、$b$，在課本是 $x_1$、$x_2$。

---

## 1. 更正第 24 集

[▶ 00:00](https://youtu.be/UMOpUzD6kZw?t=0)

[第 24 集](24-arbitrary-driving-force-and-causality.md)把許多脈衝的解加起來時，老師說只能加到 $t_N \le t$，不能加到 $+\infty$。這裡更正：**加到 $+\infty$ 也可以**。

因為單一脈衝的解已經包含因果律，脈衝作用之前就是零：

$$
x_n\left(t\right) = \begin{cases} 0 & t < t_n \\ \Delta t\,\dfrac{a\left(t_n\right)}{\omega_1}e^{-\beta\left(t-t_n\right)}\sin\omega_1\left(t-t_n\right) & t > t_n \end{cases}
$$

設 $t = t_N$，把求和分成兩段，後面那段自動是零：

$$
x\left(t\right) = \sum_{n=-\infty}^{+\infty}x_n\left(t\right) = \sum_{n=-\infty}^{N}x_n\left(t\right) + \underbrace{\sum_{n=N+1}^{+\infty}x_n\left(t\right)}_{=\,0} = \sum_{n=-\infty}^{N}x_n\left(t\right)
$$

取 $\Delta t \to 0^+$ 後，得到的積分和第 24 集完全相同，**答案不變**。

---

## 2. 接下來要學什麼

[▶ 03:33](https://youtu.be/UMOpUzD6kZw?t=213)

這門課的重頭戲是課本第七章**分析力學**。它需要的數學工具是第六章的**變分法（calculus of variations）**，別的課可能學不到，所以要先講。

變分法分四個部分：
1. 泛函的概念（這一集）
2. 泛函的求極值問題，會引入函數的**變分**
3. Euler 方程
4. 有限制條件的求極值問題

【口頭】老師說，第六章和第七章是一定要通過的一大關。

---

## 3. 什麼是泛函

### 3.1 定義

[▶ 06:07](https://youtu.be/UMOpUzD6kZw?t=367)

把它們都想成黑盒子：

| | 輸入 | 輸出 | 寫法 |
|---|---|---|---|
| 函數（function） | 一個數字 $x$ | 一個數字 $y$ | $y = y\left(x\right)$ |
| **泛函（functional）** | 一整個函數 $y\left(x\right)$ | 一個數字 $F$ | $F = F\left[y\left(x\right)\right]$ |

所以說，**泛函是「函數的函數」**。只要能把函數對應到數字，就是泛函。

### 3.2 三個例子

[▶ 08:44](https://youtu.be/UMOpUzD6kZw?t=524)

| 輸入的 $y\left(x\right)$ | 例一：$\int_0^1dx\,y^2$ | 例二：$\int_0^1dx\left(\frac{dy}{dx}\right)^3$ | 例三：$\int_0^1dx\left[\frac{1}{2}\left(\frac{dy}{dx}\right)^2 - \frac{3}{2}y^2\right]$ |
|---|---|---|---|
| $1$ | $1$ | $0$ | $-\frac{3}{2}$ |
| $x$ | $\frac{1}{3}$ | $1$ | $\frac{1}{2} - \frac{1}{2} = 0$ |
| $x^2$ | $\frac{1}{5}$ | $2$ | $\frac{11}{30}$ |

每輸入一個函數，就得到一個數字，所以三個都是泛函。老師請學生自己試 $e^x$、$\sin x$、$\tan x$。

> 以下**不是逐字稿內容**，是重新計算的更正：例三輸入 $x^2$ 時，黑板和口頭的答案是 $\frac{1}{30}$，這是算錯了，應該是 $\frac{11}{30}$：
>
> $$
> \int_0^1dx\left[\frac{1}{2}\left(2x\right)^2 - \frac{3}{2}x^4\right] = \frac{2}{3} - \frac{3}{10} = \frac{20}{30} - \frac{9}{30} = \frac{11}{30}
> $$
>
> 老師把 $\frac{2}{3}$ 通分成 $\frac{10}{30}$，所以差了 $\frac{10}{30}$。不影響這裡要講的觀念。

### 3.3 這門課只用積分型的泛函

[▶ 16:37](https://youtu.be/UMOpUzD6kZw?t=997)

泛函有很多種，但分析力學只會用到**透過積分**得到數字的這一種：

$$
F = \int_a^bdx\,f\left(y\left(x\right), y'\left(x\right)\right) \quad\text{或}\quad F = \int_a^bdx\,f\left(y\left(x\right), y'\left(x\right), x\right)
$$

- 一撇代表對 $x$ 微分：$y' \equiv \frac{dy}{dx}$。
- 三個例子裡的 $f$ 分別是 $y^2$、$y'^3$、$\frac{1}{2}y'^2 - \frac{3}{2}y^2$。
- **大寫 $F$ 是泛函，小寫 $f$ 是函數**，不要搞混。原因見第 5 節。

【口頭】先偷跑：到了分析力學，$x$ 會換成**時間 $t$**，上下限就是初始時刻和末尾時刻，微分的一撇會改寫成一點。

> 【課本補充】課本 p. 208 的註腳說，$J$ 是函數概念的推廣，稱為泛函，在這裡其實是積分型的泛函。

---

## 4. 泛函就是無窮多元的函數

[▶ 24:30](https://youtu.be/UMOpUzD6kZw?t=1470)

老師說，大家其實早就見過泛函：它就是 **$N$ 元函數，取 $N \to +\infty$**。

### 4.1 從多元函數走到泛函

[▶ 28:11](https://youtu.be/UMOpUzD6kZw?t=1691)

下面每一步都**只改寫法，沒有改變實質**。老師強調要「解放思想」，不要被符號束縛。

| 步驟 | 寫法 |
|---|---|
| 起點：$N$ 元函數 | $f\left(x_1, x_2, \ldots, x_N\right)$ |
| 改名字 | $F\left[y_1, y_2, \ldots, y_N\right]$ |
| 角標寫進括號 | $F\left[y\left(1\right), y\left(2\right), \ldots, y\left(N\right)\right]$ |
| 簡寫 | $F\left[y\left(i\right);\ i = 1, \ldots, N\right]$ |
| $i$ 改叫 $x$ | $F\left[y\left(x\right);\ x = 1, \ldots, N\right]$ |
| 每個標號乘 $\frac{b-a}{N}$ | $F\left[y\left(x\right);\ x = 1\cdot\frac{b-a}{N},\ \ldots,\ N\cdot\frac{b-a}{N}\right]$ |
| 每個標號加 $a$ | $F\left[y\left(x\right);\ x = a + 1\cdot\frac{b-a}{N},\ \ldots,\ a + N\cdot\frac{b-a}{N}\right]$ |

最後兩步最關鍵：只是把「第 1 個、第 2 個……」換成很拗口的名字，變數還是那 $N$ 個。最後一個標號剛好是 $a + N\cdot\frac{b-a}{N} = b$。

接著取 $N \to +\infty$，標號就填滿了 $a$ 到 $b$：

$$
\boxed{F\left[y\left(x\right);\ a < x \le b\right] = \text{泛函}}
$$

### 4.2 從泛函走回多元函數

[▶ 38:58](https://youtu.be/UMOpUzD6kZw?t=2338)

這條路是**雙行道**。往回走的關鍵，是換一個角度看 $y\left(x\right)$：

- 平常看：$x$ 是自變數，$y$ 是應變數。
- 換個看法：$x$ 是**角標**，$y\left(x\right)$ 就是 $y_x$，也就是「**第 $x$ 個變數**」。

平常數「第幾個」都用正整數，但數學上沒有規定一定要這樣。「第 $\sqrt{2}$ 個」、「第 $\pi$ 個」、「第 $e$ 個」也可以。於是：

$$
y\left(a + 0^+\right) = \text{第 } a + 0^+ \text{ 個變數}, \quad y\left(a + 2\cdot0^+\right) = \text{第 } a + 2\cdot0^+ \text{ 個變數}, \quad \ldots, \quad y\left(b\right) = \text{第 } b \text{ 個變數}
$$

所以泛函 $F\left[y\left(x\right)\right]$ 就是有無窮多個變數的函數。

---

## 5. 為什麼被積函數不是泛函

[▶ 45:29](https://youtu.be/UMOpUzD6kZw?t=2729)

$F = \int_a^bdx\,f\left(y\left(x\right), y'\left(x\right)\right)$ 裡的小寫 $f$ 看起來也是「函數的函數」，為什麼不是泛函？

關鍵：**積分就是求和**。把它一項一項寫開：

$$
\begin{aligned}
F = {} & dx\,f\left(y\left(a\right), y'\left(a\right)\right) + dx\,f\left(y\left(a+0^+\right), y'\left(a+0^+\right)\right) + dx\,f\left(y\left(a+2\cdot0^+\right), y'\left(a+2\cdot0^+\right)\right) + \cdots \\
& + dx\,f\left(y\left(b-0^+\right), y'\left(b-0^+\right)\right) + dx\,f\left(y\left(b\right), y'\left(b\right)\right)
\end{aligned}
$$

看第一項：$y\left(a\right)$ 是**一個數字**，$y'\left(a\right)$ 是**另一個數字**。$f$ 只吃兩個數字，吐出一個數字，所以它是**二元函數**，不是泛函。

會被騙，是因為 $f\left(y\left(x\right), y'\left(x\right)\right)$ 裡寫了 $x$。但這個 $x$ 會被積分積掉，在每一項裡都是固定的值，不是在輸入整個函數。覺得混亂時，就把積分寫開來看。

---

## 6. 一頁速查表

| 概念 / 主題 | 核心公式或結論 | 關鍵推導 / 物理意義 |
|---|---|---|
| 函數 | 數字 $\to$ 數字 | $y = y\left(x\right)$ |
| 泛函 | 整個函數 $\to$ 數字 | $F = F\left[y\left(x\right)\right]$ |
| 這門課的泛函 | $F = \int_a^bdx\,f\left(y, y', x\right)$ | 分析力學只用積分型 |
| 泛函和多元函數 | 泛函 $=$ $N$ 元函數取 $N \to +\infty$ | 把 $x$ 看成角標，$y\left(x\right)$ 是第 $x$ 個變數 |
| 被積函數 $f$ | 是多元函數，不是泛函 | 把積分寫開，每一項只輸入數字 |
| 更正第 24 集 | 求和可以加到 $+\infty$ | $t < t_n$ 時 $x_n = 0$，後面自動是零 |

---

## 7. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 泛函是無窮多元的函數 | 第 27 集（9-2）：泛函的求極值（變分） |
| $F = \int_a^bdx\,f\left(y, y', x\right)$ | 第 28 集（9-3）：Euler 方程的應用 |

---

## 附：本集一句話總結

> **泛函就是輸入一整個函數、輸出一個數字的機器；把 $x$ 看成角標，$y\left(x\right)$ 就是第 $x$ 個變數，泛函就是有無窮多個變數的函數。**

---

*筆記依據林立教授「理論力學（一）」9-1 錄影逐字稿（whisper large-v3-turbo，55:22）、黑板影格與 `Thornton & Marion`（5th ed.）§§6.1–6.2 整理。*
