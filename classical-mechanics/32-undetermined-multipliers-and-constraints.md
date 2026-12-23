---
course: 理論力學（一）（中興大學物理系，林立）
episode: 32
lecture: 11-1（不定乘子與限制條件）
date: —
video: https://youtu.be/55QEQjb-pEk
notes: 課本 `Thornton & Marion` Ch. 6 §6.6 (pp. 219–221)
---

# 第 32 集 · 11-1：不定乘子與限制條件 [▶ 影片](https://youtu.be/55QEQjb-pEk)

← 上一集：[31](31-constraints-and-constrained-variation.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[33](33-how-many-constraints.md) →

> **課程**：理論力學（一）（Classical Mechanics I），國立中興大學物理系 — 第 32 集
> **講者**：林立教授
> **來源**：YouTube 錄影逐字稿（58:44，whisper large-v3-turbo）＋ 黑板影格核對 ＋ 課本 `Thornton & Marion`（5th ed.）§6.6, pp. 219–221
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【Q&A】` 學生主動提問與回答
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「不定乘子」聽成「固定層次／不定層次／不定乘指／不定層質」、「泛函」聽成「泛韓／暫含／散函／大韓」、「求極值」聽成「囚籍／求其質／求其之」、「第 $k$ 個」聽成「DK」、「$M$ 個」聽成「大人／大L／大N」、「$\tilde f$（f tilde）」聽成「Ftrito／F 推頭／F 推特／F-Tritle」、「大有講究」聽成「大有拯救」、「分部積分」聽成「分布基層」、「面積項」聽成「面積上」、「待解」聽成「代謝／代解／在解」、「Euler 方程」聽成「Ouler／boiler／玩偶」、「測地線」聽成「測底線／測定線」、「混合式」聽成「滾合／合適」、「力學」聽成「歷學」等。24:21–28:12、34:25–35:25、42:53–43:23、46:19–48:26、52:14–55:14 是寫黑板的空檔，字幕為雜訊，略過。以下正文依黑板影格還原，不再逐處標註。

> 有限制條件時，各個變分不再互相獨立，Euler 方程不能直接用。解法是**加上一個聰明的零**：每個限制條件配一個**不定乘子** $\lambda_k\left(x\right)$，把 $f$ 換成 $\tilde f = f + \sum_k\lambda_kg_k$，Euler 方程就又能用了。

---

## 目錄

- [0. 這堂課怎麼進行](#0-這堂課怎麼進行)
- [1. 問題在哪裡](#1-問題在哪裡)
- [2. 方法二：不定乘子](#2-方法二不定乘子)
  - [2.1 做一個聰明的零](#21-做一個聰明的零)
  - [2.2 把零加進去](#22-把零加進去)
  - [2.3 兩步讓所有括號為零](#23-兩步讓所有括號為零)
  - [2.4 結果](#24-結果)
- [3. 方法一和方法二怎麼選](#3-方法一和方法二怎麼選)
- [4. 方法三：混合式](#4-方法三混合式)
- [5. 例題：用方法二重做測地線](#5-例題用方法二重做測地線)
- [6. 一頁速查表](#6-一頁速查表)
- [7. 與後續集數的連結](#7-與後續集數的連結)

---

## 0. 這堂課怎麼進行

| 步驟 | 影片 | 對應課本（Thornton & Marion 5th ed.） |
|---|---|---|
| 複習：有限制條件的變分 | [▶ 00:00](https://youtu.be/55QEQjb-pEk?t=0) | §6.6 (p. 219) |
| 不定乘子的推導 | [▶ 03:47](https://youtu.be/55QEQjb-pEk?t=227) | Eqs. (6.60)–(6.68) (pp. 219–220) |
| 結果，和方法一比較 | [▶ 28:42](https://youtu.be/55QEQjb-pEk?t=1722) | Eqs. (6.69)–(6.70) (p. 221) |
| 方法三 | [▶ 41:38](https://youtu.be/55QEQjb-pEk?t=2498) | 【口頭】 |
| 例題：測地線 | [▶ 45:20](https://youtu.be/55QEQjb-pEk?t=2720) | Eqs. (6.58)–(6.59) (p. 219) |

---

## 1. 問題在哪裡

[▶ 00:00](https://youtu.be/55QEQjb-pEk?t=0)

$N$ 元泛函，受到 $M$ 個限制條件（constraint）：

$$
F = \int_a^bdx\,f\left(y_l, y_l'\right), \qquad g_k\left(y_l, y_l'\right) = 0, \qquad l = 1, \ldots, N, \quad k = 1, \ldots, M
$$

這裡 $g_k\left(y_l, y_l'\right)$ 是簡寫，意思是 $g_k$ 可以和所有的 $y_1, \ldots, y_N$ 以及它們的微分有關。

做變分 $y_l \to y_l + \alpha\eta_l$ 時，**變了之後仍然要遵守限制條件**，對任意 $\alpha$ 都要成立：

$$
g_k\left(y_l + \alpha\eta_l,\ y_l' + \alpha\eta_l'\right) = 0
$$

照[第 30 集](30-functional-of-several-functions.md)的推導，仍然得到

$$
\left.\frac{dF}{d\alpha}\right|_{\alpha=0} = \int_a^bdx\sum_{l=1}^N\left(\frac{\partial f}{\partial y_l} - \frac{d}{dx}\frac{\partial f}{\partial y_l'}\right)\eta_l\left(x\right) = 0
$$

但是真正的自由度只有 $N - M$ 個，$\eta_1, \ldots, \eta_N$ **不是互相獨立的**。所以**不能**說每個括號都是零。

---

## 2. 方法二：不定乘子

### 2.1 做一個聰明的零

[▶ 03:47](https://youtu.be/55QEQjb-pEk?t=227)

任何數加上零都不變。老師說，要加的這個零「大有講究」，一步一步做出來：

1. 變分後的限制條件是零：$g_k = 0$。
2. 乘上一個不會發散的函數 $\lambda_k\left(x\right)$，還是零：$\lambda_kg_k = 0$。
3. 對 $k$ 加起來，再對 $x$ 積分，還是零。
4. 不管 $\alpha$ 是多少，結果都是零。所以對 $\alpha$ 微分，還是零：

$$
\left.\frac{d}{d\alpha}\int_a^bdx\sum_{k=1}^M\lambda_k\left(x\right)g_k\left(y_l + \alpha\eta_l,\ y_l' + \alpha\eta_l'\right)\right|_{\alpha=0} = 0
$$

$\lambda_k\left(x\right)$ 叫做**不定乘子（undetermined multiplier）**，每個限制條件配一個。

- **「不定」的意思**：只要不發散，它是什麼函數都可以，乘上零都是零。
- **它和變分無關**：變的是 $y_l$，所以 $\lambda_k$ 裡面沒有 $\alpha$。
- **它是我們手上的自由度**：$M$ 個 $\lambda_k$ 讓我們多了 $M$ 個可以自己選的自由度。這是整個方法的關鍵。

### 2.2 把零加進去

[▶ 11:33](https://youtu.be/55QEQjb-pEk?t=693)

把這個零加到 $\left.\frac{dF}{d\alpha}\right|_{\alpha=0}$ 上，兩個積分合併：

$$
0 = \left.\frac{d}{d\alpha}\int_a^bdx\,\tilde f\,\right|_{\alpha=0}, \qquad \boxed{\tilde f \equiv f + \sum_{k=1}^M\lambda_k\left(x\right)g_k}
$$

接下來和沒有限制條件時一樣：連鎖律，令 $\alpha = 0$，再做分部積分，邊界項為零。$\lambda_k$ 不含 $\alpha$，所以連鎖律不會多出 $\lambda_k$ 的項。得到

$$
\int_a^bdx\sum_{l=1}^N\left(\frac{\partial\tilde f}{\partial y_l} - \frac{d}{dx}\frac{\partial\tilde f}{\partial y_l'}\right)\eta_l\left(x\right) = 0
$$

看起來和第 1 節一樣，差別是 $f$ 換成了 $\tilde f$，裡面有 $M$ 個可以自己選的 $\lambda_k$。

### 2.3 兩步讓所有括號為零

[▶ 18:54](https://youtu.be/55QEQjb-pEk?t=1134)

不失一般性，令前 $N - M$ 個 $\eta_l$ 是獨立的，後 $M$ 個不獨立。

| 步驟 | 哪些括號 | 為什麼是零 |
|---|---|---|
| 第一步 | 後 $M$ 個（不獨立的） | **我們選** $\lambda_1, \ldots, \lambda_M$，讓它們變成零 |
| 第二步 | 前 $N - M$ 個（獨立的） | 剩下的 $\eta_l$ 互相獨立、任意，所以括號**必須**是零 |

合起來，$N$ 個括號全部是零。

### 2.4 結果

[▶ 28:42](https://youtu.be/55QEQjb-pEk?t=1722)

$$
\boxed{\frac{\partial\tilde f}{\partial y_l} - \frac{d}{dx}\frac{\partial\tilde f}{\partial y_l'} = 0 \quad \left(l = 1, \ldots, N\right), \qquad g_k = 0 \quad \left(k = 1, \ldots, M\right)}
$$

仍然叫做 **Euler 方程**，但裡面是 $\tilde f$。$M$ 個限制條件不能漏掉。

**數一數夠不夠解**：
- 未知函數：$y_1, \ldots, y_N$ 和 $\lambda_1, \ldots, \lambda_M$，共 $N + M$ 個。
- 方程式：$N$ 條 Euler 方程和 $M$ 個限制條件，也是 $N + M$ 條。數目剛好。

> 【課本補充】課本 Eq. (6.69) 考慮的限制條件是 $g_j\left\{y_i; x\right\} = 0$，不含 $y'$，所以寫成
> $$\frac{\partial f}{\partial y_i} - \frac{d}{dx}\frac{\partial f}{\partial y_i'} + \sum_j\lambda_j\left(x\right)\frac{\partial g_j}{\partial y_i} = 0$$
> 把 $\tilde f$ 代入課堂的式子，因為 $\frac{\partial g_j}{\partial y_i'} = 0$，得到的就是這一條。另外，課本用 $m$ 表示函數的個數、$n$ 表示限制條件的個數，和課堂的大寫 $N$、$M$ 剛好相反。

---

## 3. 方法一和方法二怎麼選

[▶ 32:25](https://youtu.be/55QEQjb-pEk?t=1945)

**方法一**（上一集）：先用 $M$ 個限制條件消去 $M$ 個不獨立的函數，只剩 $N - M$ 個獨立的函數，再用普通的 Euler 方程。

| | 方法一：先消去 | 方法二：不定乘子 |
|---|---|---|
| 未知函數 | $N - M$ 個 | $N + M$ 個 |
| 方程式 | $N - M$ 條 | $N + M$ 條 |
| 例：$N = 10$、$M = 9$ | **1 條** | **19 條** |
| 用的函數 | 整理過的 $f$ | $\tilde f = f + \sum_k\lambda_kg_k$ |

（黑板上方法一的式子一度也寫成 $\tilde f$，老師當場更正為 $f$。）

方法一簡單很多，為什麼還要學方法二？[▶ 39:33](https://youtu.be/55QEQjb-pEk?t=2373)

- 在分析力學裡，**不定乘子有物理意義**：它和造成限制條件的**限制力（constraint force）**有關。
- 方法一從頭到尾沒有出現 $\lambda_k$，所以看不到限制力。
- **想知道限制力，就用方法二；不想知道，就用方法一。**

---

## 4. 方法三：混合式

[▶ 41:38](https://youtu.be/55QEQjb-pEk?t=2498)

【Q&A】同學問：如果只想知道其中某一個限制條件的限制力，可以其他的都用方法一，只有這一個用方法二嗎？老師說完全正確，這就是**方法三**：

1. 不關心限制力的限制條件，拿來消去不獨立的函數。
2. 關心限制力的限制條件，各配一個不定乘子。

---

## 5. 例題：用方法二重做測地線

[▶ 45:20](https://youtu.be/55QEQjb-pEk?t=2720)

**設定**：[第 29 集](29-cycloid-and-geodesics.md)和[第 30 集](30-functional-of-several-functions.md)一開始就代入 $r = R$，那是方法一。現在改成先不代入，把 $r - R = 0$ 當作限制條件，用 $\phi$ 當自變數：

$$
l = \int d\phi\underbrace{\sqrt{\left(\frac{dr}{d\phi}\right)^2 + r^2\left(\frac{d\theta}{d\phi}\right)^2 + r^2\sin^2\theta}}_{f}, \qquad g = r - R = 0
$$

未知函數是 $r\left(\phi\right)$、$\theta\left(\phi\right)$，所以 $N = 2$、$M = 1$，真正的自由度是 $1$。

$$
\tilde f = f + \lambda\left(\phi\right)\left(r - R\right)
$$

**三條方程式**，三個未知函數 $r$、$\theta$、$\lambda$：

$$
\frac{r\left(\frac{d\theta}{d\phi}\right)^2 + r\sin^2\theta}{f} + \lambda - \frac{d}{d\phi}\left(\frac{\frac{dr}{d\phi}}{f}\right) = 0
$$

$$
\frac{r^2\sin\theta\cos\theta}{f} - \frac{d}{d\phi}\left(\frac{r^2\frac{d\theta}{d\phi}}{f}\right) = 0
$$

$$
r - R = 0
$$

**怎麼解**（[▶ 55:45](https://youtu.be/55QEQjb-pEk?t=3345)）：第三式最好用，代進前兩式，$r = R$、$\frac{dr}{d\phi} = 0$。
- **第二式**：變回方法一的方程，接著照第 30 集做，得到大圓。
- **第一式**：可以解出 $\lambda\left(\phi\right)$。

> 以下**不是逐字稿內容**，是把老師說的步驟代進去算的。令 $w \equiv \sqrt{\left(\frac{d\theta}{d\phi}\right)^2 + \sin^2\theta}$，則 $f = Rw$。
> - 第二式除以 $R$：$\dfrac{\sin\theta\cos\theta}{w} - \dfrac{d}{d\phi}\left(\dfrac{1}{w}\dfrac{d\theta}{d\phi}\right) = 0$，和第 29 集的方程相同。
> - 第一式：$\dfrac{Rw^2}{Rw} + \lambda - 0 = 0$，所以 $\lambda = -w = -\sqrt{\left(\dfrac{d\theta}{d\phi}\right)^2 + \sin^2\theta}$。

【口頭】測地線不是力學問題，所以這裡的 $\lambda$ 看不出有什麼物理意義，這題只是示範做法。（老師結尾有幾次口誤說成「方法一」，依上下文是方法二。）

---

## 6. 一頁速查表

| 概念 / 主題 | 核心公式或結論 | 關鍵推導 / 物理意義 |
|---|---|---|
| 困難 | $\eta_1, \ldots, \eta_N$ 不獨立，自由度是 $N - M$ | 變分後仍要滿足 $g_k = 0$ |
| 聰明的零 | $\sum_k\lambda_k\left(x\right)g_k = 0$ | 對任意 $\alpha$ 都是零，微分後也是零 |
| 不定乘子 | 每個限制條件配一個 $\lambda_k\left(x\right)$ | 帶來 $M$ 個可以自己選的自由度 |
| 新的被積函數 | $\tilde f = f + \sum_k\lambda_kg_k$ | 把零合併進積分 |
| 方法二的結果 | $\frac{\partial\tilde f}{\partial y_l} - \frac{d}{dx}\frac{\partial\tilde f}{\partial y_l'} = 0$，加上 $g_k = 0$ | 先選 $\lambda_k$ 弄掉 $M$ 個括號，其餘靠獨立性 |
| 方法一 | $N - M$ 條方程式 | 最簡單，但看不到限制力 |
| 方法二 | $N + M$ 條方程式 | 可以求出限制力 |
| 方法三 | 兩種混用 | 只替關心的限制條件配 $\lambda_k$ |

---

## 7. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 限制條件的個數 $M$ | 第 33 集（11-2）：到底有多少個限制條件 |
| 方法一與方法二 | 第 34 集起（11-3）：分析力學；不定乘子對應到限制力 |

---

## 附：本集一句話總結

> **有限制條件時，替每個限制條件配一個不定乘子，把 $f$ 換成 $\tilde f = f + \sum_k\lambda_kg_k$，Euler 方程就能照用；想知道限制力時，就要走這條路。**

---

*筆記依據林立教授「理論力學（一）」11-1 錄影逐字稿（whisper large-v3-turbo，58:44）、黑板影格與 `Thornton & Marion`（5th ed.）§6.6 整理。*
