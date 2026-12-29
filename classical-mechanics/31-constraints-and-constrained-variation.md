---
course: 理論力學（一）（中興大學物理系，林立）
episode: 31
lecture: 10-3（限制條件）
date: —
video: https://youtu.be/UJN-4a01scQ
notes: 課本 `Thornton & Marion` Ch. 6 §6.6 (pp. 219–221)
---

# 第 31 集 · 10-3：限制條件 [▶ 影片](https://youtu.be/UJN-4a01scQ)

← 上一集：[30](30-functional-of-several-functions.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[32](32-undetermined-multipliers-and-constraints.md) →

> **課程**：理論力學（一）（Classical Mechanics I），國立中興大學物理系 — 第 31 集
> **講者**：林立教授
> **來源**：YouTube 錄影逐字稿（44:51，whisper large-v3-turbo）＋ 黑板影格核對 ＋ 課本 `Thornton & Marion`（5th ed.）§6.6, pp. 219–221
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「泛函」聽成「泛韓／氾韓／散喊／算盤／上函」、「$N$ 元泛函」聽成「恩源泛韓／單元泛函／N人泛韓／恩怨上函」、「求極值」聽成「求其之／求極之／奇質／尋找及時」、「限制條件」聽成「現實條件」、「約束條件」聽成「約數條件」、「$N - M$」聽成「m 減 m／n 減 n／大N-大N」、「$N - 1$」聽成「N-D」、「$M$ 個」聽成「第五個／第N個」、「代數形式」聽成「概述形式」、「$\eta$」聽成「ε／heta」、「$g_1$」聽成「GE／起1／基1／體積」、「$g_M$」聽成「GN／g n」、「$c_1$」聽成「CE」、「$L$ 不定乘子（Lagrange 不定乘子）」聽成「L不定層子」、「連鎖律」聽成「連鎖率」、「合寫」聽成「和寫／和諧」、「前置作業」聽成「前句作業」、「擦掉」聽成「插掉／藏調」、「依樣畫葫蘆」聽成「一樣化胡蘿」等。11:00–13:05、16:35–17:25、21:40–24:05、31:45–32:10、34:10–35:05、39:25–41:05 為擦寫黑板空檔，字幕出現雜訊，略過。以下正文依黑板影格還原，不再逐處標註。

> 上一集推導 $N$ 元泛函的 $N$ 條 Euler 方程，前提是 $N$ 個函數彼此完全獨立。這一集進入**有限制條件（約束條件）**的情況：當 $N$ 個函數之間多出 $M$ 條關聯式，真正的自由度降為 $N - M$，原本的 $N$ 條 Euler 方程立刻失效。我們先介紹直接消元的「方法一」，再完成「方法二（Lagrange 不定乘子法）」的全部前置作業——把「在限制範圍內做變分」翻譯成 $M$ 條變分微分式。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 有限制條件的多元泛函問題](#1-有限制條件的多元泛函問題)
  - [1.1 自由度與限制條件的兩種形式](#11-自由度與限制條件的兩種形式)
  - [1.2 為什麼原本的 $N$ 條 Euler 方程失效](#12-為什麼原本的-n-條-euler-方程失效)
- [2. 什麼是在限制範圍之內做變分](#2-什麼是在限制範圍之內做變分)
- [3. 方法一：直接消去非獨立函數](#3-方法一直接消去非獨立函數)
- [4. 方法二的前置作業：展開限制條件的變分式](#4-方法二的前置作業展開限制條件的變分式)
- [5. 本章課本習題清單](#5-本章課本習題清單)
- [6. 一頁速查表](#6-一頁速查表)
- [7. 與後續集數的連結](#7-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本（Thornton & Marion 5th ed.） |
|---|---|---|
| 問題設定：$N$ 元泛函、$M$ 個限制條件與真正自由度 $N - M$ | [▶ 00:00](https://youtu.be/UJN-4a01scQ?t=0) | §6.6, Eqs. (6.58)–(6.62) (p. 219) |
| 什麼是「在限制範圍之內做變分」：推出 $\left.\frac{dg_k}{d\alpha}\right\rvert_{\alpha=0} = 0$ | [▶ 13:10](https://youtu.be/UJN-4a01scQ?t=790) | §6.6, Eq. (6.63) (p. 219) |
| 方法一：直接利用限制條件消去 $M$ 個函數 | [▶ 24:11](https://youtu.be/UJN-4a01scQ?t=1451) | 【口頭】 |
| 方法二前置作業：用連鎖律展開 $M$ 條 $\left.\frac{dg_k}{d\alpha}\right\rvert_{\alpha=0} = 0$ | [▶ 30:21](https://youtu.be/UJN-4a01scQ?t=1821) | §6.6, Eqs. (6.63)–(6.65), (6.71) (pp. 219–221) |

> 符號對照：課堂把 $N$ 個函數記為 $y_1, \dots, y_N$、$M$ 個限制條件記為 $g_1, \dots, g_M$（角標 $k = 1, \dots, M$），並從一開始就把 $g_k$ 寫成可含一階導數 $y_1', \dots, y_N'$ 的較一般形式；課本 §6.6（p. 221）則把函數數目記為 $m$（$i = 1, \dots, m$）、限制條件數目記為 $n$（$j = 1, \dots, n$），先針對不含導數的 $g_j\left\{y_i; x\right\} = 0$ 推導，再補充微分形式 Eq. (6.71)。

---

## 1. 有限制條件的多元泛函問題

### 1.1 自由度與限制條件的兩種形式

[▶ 00:00](https://youtu.be/UJN-4a01scQ?t=0)

承接[第 30 集](30-functional-of-several-functions.md)，考慮一個 $N$ 元積分型泛函：

$$
F\left[y_1\left(x\right), \dots, y_N\left(x\right)\right] = \int_a^b dx\,f\left(y_1\left(x\right), y_1'\left(x\right), \dots, y_N\left(x\right), y_N'\left(x\right)\right)
$$

（$f$ 亦可顯含 $x$。）上一集沒有任何限制，所以 $N$ 個函數彼此獨立，真正的自由度就是 $N$。

現在加上 **$M$ 個限制條件**（大陸教科書譯作**約束條件**，constraints）：
- $M$ 的範圍取 $M = 1, 2, \dots, N - 1$：
  - 不取 $M = 0$（否則回到上一集無限制的情況）；
  - 不取 $M = N$（否則自由度被壓成 $0$，沒有變化空間）。
- **真正的自由度（true degrees of freedom）**為：

$$
\text{真正的自由度} = N - M \qquad \left(= 1, \dots, N - 1\right)
$$

**限制條件的兩種常見形式**（對所有 $a \le x \le b$ 成立）[▶ 03:40](https://youtu.be/UJN-4a01scQ?t=220)：

1. **較簡單的形式**（只牽涉函數本身，一般基礎力學問題多屬此類）：
   $$
   \begin{cases}
   g_1\left(y_1, \dots, y_N\right) = 0 \\
   \vdots \\
   g_M\left(y_1, \dots, y_N\right) = 0
   \end{cases}
   \qquad \left(a \le x \le b\right)
   $$
2. **較複雜的形式**（同時牽涉函數本身與一階導數 $y_1', \dots, y_N'$）：
   $$
   \begin{cases}
   g_1\left(y_1, y_1', \dots, y_N, y_N'\right) = 0 \\
   \vdots \\
   g_M\left(y_1, y_1', \dots, y_N, y_N'\right) = 0
   \end{cases}
   \qquad \left(a \le x \le b\right)
   $$

（註：第一種顯然是第二種的特例——只要把 $\partial g_k / \partial y_i' = 0$ 代入即可。因此老師決定直接針對**較複雜的第二種形式**推導，簡單情況自然被包含在內！）

> **【口頭】為什麼等號右邊可以一律寫成 $0$？** [▶ 05:48](https://youtu.be/UJN-4a01scQ?t=348)
> 很多書本會把限制條件寫成 $g_1 = c_1, \dots, g_M = c_M$（右邊是常數）。這和右邊寫 $0$ 完全是同一回事：只要把常數 $c_k$ 移到左邊變成 $g_k - c_k = 0$，再把整個左邊重新命名成新的 $g_k$，就回到 $g_k = 0$ 的標準形式。

---

### 1.2 為什麼原本的 N 條 Euler 方程失效

[▶ 07:54](https://youtu.be/UJN-4a01scQ?t=474)

有了這 $M$ 個限制條件之後，問題變成：**在 $M$ 個限制條件的聯合限制範圍之內，尋找使 $F\left[y_1, \dots, y_N\right]$ 取極值的函數組。**

因此，千萬不能糊裡糊塗直接套用上一集的結論！回顧上一集最後一步：

$$
\int_a^b dx\sum_{i=1}^{N}\eta_i\left(x\right)\left(\frac{\partial f}{\partial y_i} - \frac{d}{dx}\frac{\partial f}{\partial y_i'}\right) = 0
$$

之所以能從這個總和為零推出「每一個括號各自等於零」（$N$ 條 Euler 方程），靠的是 $\eta_1, \dots, \eta_N$ **互相獨立且任意**。現在既然多了 $M$ 個限制條件，真正自由度是 $N - M$ 而不是 $N$，$\eta_1, \dots, \eta_N$ 彼此**不再獨立**，因此無法各自令括號為零，必須另尋處理方法！

---

## 2. 什麼是在限制範圍之內做變分

[▶ 13:10](https://youtu.be/UJN-4a01scQ?t=790)

即便有限制條件，我們仍然可以不失一般性地令 $y_1\left(x\right), \dots, y_N\left(x\right)$ 就是**限制範圍內的極值函數組**（即 $F\left[y_1, \dots, y_N\right] = \text{極值}$）。

什麼叫做「**在做變分時尊重這 $M$ 個限制條件（在限制範圍之內做變分）**」？用數學語句寫出來非常明確：

1. 極值函數組本身必須滿足全部 $M$ 個限制條件：
   $$
   g_k\left(y_1, y_1', \dots, y_N, y_N'\right) = 0, \qquad k = 1, \dots, M
   $$
2. 變分後的新函數組 $y_i + \alpha\eta_i$（與其導數 $y_i' + \alpha\eta_i'$）也**必須對任意可調參數 $\alpha$ 都滿足完全相同的 $M$ 個限制條件**：
   $$
   g_k\left(y_1 + \alpha\eta_1,\, y_1' + \alpha\eta_1',\, \dots,\, y_N + \alpha\eta_N,\, y_N' + \alpha\eta_N'\right) = 0, \qquad k = 1, \dots, M \quad \left(-\infty < \alpha < +\infty\right)
   $$

（當 $\alpha = 0$ 時自然退回第 1 式。）

**推出微分形式的條件** [▶ 15:46](https://youtu.be/UJN-4a01scQ?t=946)：

先看第一個限制條件 $g_1$。把第 2 式左邊減去第 1 式左邊，等於右邊 $0 - 0 = 0$：

$$
g_1\left(y_1 + \alpha\eta_1, \dots, y_N' + \alpha\eta_N'\right) - g_1\left(y_1, \dots, y_N'\right) = 0
$$

取 $\alpha \to 0$（記無窮小增量為 $d\alpha$），左邊就是微分 $\left.\dfrac{dg_1}{d\alpha}\right|_{\alpha=0}\,d\alpha = 0$。因 $d\alpha \ne 0$，必有：

$$
\left.\frac{dg_1}{d\alpha}\right|_{\alpha=0} = 0
$$

完全一樣的道理套用到每一個限制條件 $g_2, \dots, g_M$，得到 $M$ 條條件：

$$
\left.\frac{dg_1}{d\alpha}\right|_{\alpha=0} = 0,\qquad \left.\frac{dg_2}{d\alpha}\right|_{\alpha=0} = 0,\qquad \dots,\qquad \left.\frac{dg_M}{d\alpha}\right|_{\alpha=0} = 0
$$

---

## 3. 方法一：直接消去非獨立函數

[▶ 24:11](https://youtu.be/UJN-4a01scQ?t=1451) 【口頭】

老師提醒：剛剛寫出 $\left.\frac{dg_k}{d\alpha}\right|_{\alpha=0} = 0$ 其實是**方法二的前置作業**；在此之前，應該先認識一個最直覺、最簡單的**方法一**。

**方法一的步驟**：
1. 既然總共有 $N$ 個函數、$M$ 個限制條件，真正的獨立函數只有 $N - M$ 個。不失一般性，令前面 $N - M$ 個 $y_1\left(x\right), \dots, y_{N-M}\left(x\right)$ 為**真正獨立的函數**，後面 $M$ 個 $y_{N-M+1}\left(x\right), \dots, y_N\left(x\right)$ 為**非獨立函數**。
2. **假設這 $M$ 個限制條件的代數形式不複雜**，我們就可以直接把後面 $M$ 個非獨立函數用前面 $N - M$ 個獨立函數表出來。
3. 代回泛函 $F\left[y_1, \dots, y_N\right]$ 並整理，消去非獨立函數，使泛函改寫成只含 $N - M$ 個真正獨立函數的無限制泛函：
   $$
   F\left[y_1, \dots, y_N\right] \longrightarrow F\left[y_1, \dots, y_{N-M}\right]
   $$
4. 回到[第 30 集](30-functional-of-several-functions.md)的無限制多元泛函求極值（只需把 $N$ 換成 $N - M$），立刻寫出 $N - M$ 條彼此獨立的 Euler 方程：
   $$
   \frac{\partial f}{\partial y_i\left(x\right)} - \frac{d}{dx}\frac{\partial f}{\partial\left(\dfrac{dy_i\left(x\right)}{dx}\right)} = 0, \qquad i = 1, 2, \dots, N - M,\quad a \le x \le b
   $$
   （注意：這裡的 $f$ 是代入限制條件、消去後 $M$ 個函數之後重新整理過的被積函數。）
5. 解出 $y_1, \dots, y_{N-M}$ 後，再代回限制條件，即可求出其餘的 $y_{N-M+1}, \dots, y_N$。

**方法一的侷限** [▶ 28:19](https://youtu.be/UJN-4a01scQ?t=1699)：
- 方法一雖然簡單，但前提是「$M$ 個限制條件的代數形式不太複雜、真的解得出來」。如果限制條件形式很複雜（或甚至含導數而無法積分消元），方法一就會「看得到吃不到」。
- 此外，老師賣了個關子（本集說「先不偷跑」）：即使在方法一能用的場合，物理上仍然有重要理由需要學比較繁雜的方法二（原因將在[第 32 集](32-undetermined-multipliers-and-constraints.md)揭曉：當需要求出**限制力**時，就需要方法二的不定乘子）。

---

## 4. 方法二的前置作業：展開限制條件的變分式

[▶ 30:21](https://youtu.be/UJN-4a01scQ?t=1821)

**方法二**不消元，而是利用 **Lagrange 不定乘子**（老師口頭與板書簡稱 **$L$ 不定乘子**，Lagrange undetermined multiplier）直接處理 $M$ 個限制條件。本節先完成方法二的前置作業：把第 2 節得到的 $\left.\dfrac{dg_k}{d\alpha}\right|_{\alpha=0} = 0$ 具體展開。

先詳細展開第一個限制條件 $g_1\left(y_1 + \alpha\eta_1,\, y_1' + \alpha\eta_1',\, \dots,\, y_N + \alpha\eta_N,\, y_N' + \alpha\eta_N'\right)$ [▶ 33:17](https://youtu.be/UJN-4a01scQ?t=1997)：

$g_1$ 透過每一個 $y_i + \alpha\eta_i$ 以及 $y_i' + \alpha\eta_i'$ 與 $\alpha$ 有關，因此套用多元連鎖律（chain rule）：

$$
\begin{aligned}
\left.\frac{dg_1}{d\alpha}\right|_{\alpha=0}
&= \left.\sum_{i=1}^{N}\left[
  \frac{\partial g_1}{\partial\left(y_i + \alpha\eta_i\right)}\,\frac{d\left(y_i + \alpha\eta_i\right)}{d\alpha}
  + \frac{\partial g_1}{\partial\left(y_i' + \alpha\eta_i'\right)}\,\frac{d\left(y_i' + \alpha\eta_i'\right)}{d\alpha}
\right]\right|_{\alpha=0} \\
&= \left.\sum_{i=1}^{N}\left[
  \eta_i\left(x\right)\frac{\partial g_1}{\partial\left(y_i + \alpha\eta_i\right)}
  + \frac{d\eta_i\left(x\right)}{dx}\,\frac{\partial g_1}{\partial\left(y_i' + \alpha\eta_i'\right)}
\right]\right|_{\alpha=0}
\end{aligned}
$$

所有對 $\alpha$ 的微分都做完了，現在代入 $\alpha = 0$ [▶ 37:03](https://youtu.be/UJN-4a01scQ?t=2223)：

$$
0 = \left.\frac{dg_1}{d\alpha}\right|_{\alpha=0}
= \sum_{i=1}^{N}\left[
  \eta_i\left(x\right)\frac{\partial g_1}{\partial y_i\left(x\right)}
  + \frac{d\eta_i\left(x\right)}{dx}\,\frac{\partial g_1}{\partial\left(\dfrac{dy_i\left(x\right)}{dx}\right)}
\right]
$$

對 $g_2, \dots, g_M$ 全部依樣畫葫蘆，把 $M$ 條式子合寫成一條帶指標 $k$ 的總式（對區間內所有 $a \le x \le b$ 成立）[▶ 41:22](https://youtu.be/UJN-4a01scQ?t=2482)：

$$
\boxed{0 = \left.\frac{dg_k}{d\alpha}\right|_{\alpha=0} = \sum_{i=1}^{N}\left[
  \eta_i\left(x\right)\frac{\partial g_k}{\partial y_i\left(x\right)}
  + \frac{d\eta_i\left(x\right)}{dx}\,\frac{\partial g_k}{\partial\left(\dfrac{dy_i\left(x\right)}{dx}\right)}
\right], \qquad k = 1, 2, \dots, M, \quad a \le x \le b}
$$

到此，方法二的前置作業全部完成。下集（第 32 集，11-1）將接著把這 $M$ 條式子各自乘上 Lagrange 不定乘子 $\lambda_k\left(x\right)$，與 $\left.\dfrac{dF}{d\alpha}\right|_{\alpha=0} = 0$ 結合，推導出有限制條件的廣義 Euler 方程。

> **【課本補充】**（`Thornton & Marion` §6.6, Eqs. (6.60)–(6.65) & (6.71), pp. 219–221）：
> 1. 課本先針對不含導數的兩變數情況 $g\left(y, z; x\right) = 0$ 展開 Eq. (6.63)：$dg = \left(\dfrac{\partial g}{\partial y}\dfrac{\partial y}{\partial \alpha} + \dfrac{\partial g}{\partial z}\dfrac{\partial z}{\partial \alpha}\right)d\alpha = 0$，即 $\dfrac{\partial g}{\partial y}\eta_1\left(x\right) + \dfrac{\partial g}{\partial z}\eta_2\left(x\right) = 0$（Eq. (6.65)），正好是上面總式在 $N = 2, M = 1$ 且 $\dfrac{\partial g}{\partial y_i'} = 0$ 時的特例。
> 2. 課本在 Eq. (6.71)（p. 221）指出，上述限制條件也常寫成微分形式 $\sum_i \dfrac{\partial g_j}{\partial y_i}\,dy_i = 0$（此式即 $dg_j = 0$，可積分回代數式 $g_j = \text{常數}$，與 Eq. (6.70) 等價）；至於一般形式 $\sum_i A_{ji}\,dy_i = 0$（係數 $A_{ji}$ 未必是某個函數 $g_j$ 的偏導數）則可能無法積分為代數式，對應第七章將討論的非完整限制（nonholonomic constraints）。

---

## 5. 本章課本習題清單

[▶ 43:20](https://youtu.be/UJN-4a01scQ?t=2600)（取自黑板右下角抄錄之課本第六章習題題號）

> `Thornton & Marion` Ch. 6 習題：**6-2、6-3、6-4、6-7、6-8、6-10、6-11、6-14、6-15、6-17**。

---

## 6. 一頁速查表

| 概念 / 步驟 | 核心式子或結論 | 關鍵要點 |
|---|---|---|
| 問題設定 | $N$ 個函數 $y_1, \dots, y_N$，$M$ 個限制條件 $g_k = 0$（$1 \le M \le N - 1$） | 真正自由度 $= N - M$；等號右邊為常數 $c_k$ 可移項吸收進 $g_k$ |
| 為什麼原 Euler 方程失效 | $\int_a^b dx\sum_{i=1}^N \eta_i\left(\frac{\partial f}{\partial y_i} - \frac{d}{dx}\frac{\partial f}{\partial y_i'}\right) = 0$ | $\eta_1, \dots, \eta_N$ 不再互相獨立，不能令各項括號各自為零 |
| 限制範圍內的變分 | $g_k\left(y_1 + \alpha\eta_1, \dots, y_N' + \alpha\eta_N'\right) = 0$（$\forall\alpha$） | 與 $g_k\left(y_1, \dots, y_N'\right) = 0$ 相減並取 $\alpha \to 0 \implies \left.\frac{dg_k}{d\alpha}\right\rvert_{\alpha=0} = 0$ |
| **方法一**（消元法） | 用 $M$ 條限制消去 $M$ 個函數，得 $N - M$ 條無限制 Euler 方程 | 最簡單，但要求限制條件代數形式足夠簡單解得出來 |
| **方法二前置作業**（準備用 $L$ 不定乘子） | $\sum_{i=1}^N \left[\eta_i\frac{\partial g_k}{\partial y_i} + \frac{d\eta_i}{dx}\frac{\partial g_k}{\partial y_i'}\right] = 0$（$k = 1, \dots, M$） | 含 $y_i'$ 的一般情形；無 $y_i'$ 的簡單情形是 $\frac{\partial g_k}{\partial y_i'} = 0$ 的特例 |

---

## 7. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 方法二前置作業：$\left.\frac{dg_k}{d\alpha}\right\rvert_{\alpha=0} = 0$（$k = 1, \dots, M$） | 第 32 集（11-1）正式引入 Lagrange 不定乘子 $\lambda_k\left(x\right)$，將這 $M$ 條式子併入 $\left.\frac{dF}{d\alpha}\right\rvert_{\alpha=0} = 0$ 推出帶乘子的 Euler 方程 |
| 真正自由度 $N - M$ 與限制條件的計數 | 第 33 集（11-2）「到底有多少個限制條件」深入討論完整／非完整限制與自由度判別 |
| 方法一（消元選廣義座標）vs. 方法二（不定乘子） | 第 34 集起（Ch. 7 分析力學）對應兩種處理約束系統的策略：直接選取 $N - M$ 個獨立廣義座標（消去約束力），或保留冗餘座標並用 Lagrange 乘子求約束力 |

---

## 附：本集一句話總結

> **在 $M$ 個限制條件下，$N$ 元泛函的真正自由度降為 $N - M$、變分 $\eta_i$ 不再獨立；除了代數簡單時直接消元的「方法一」，一般須把「變分尊重限制」展開成 $M$ 條 $\left.\dfrac{dg_k}{d\alpha}\right|_{\alpha=0} = 0$，作為下集引入 Lagrange 不定乘子的起點。**

---

*筆記依據林立教授「理論力學（一）」10-3 錄影逐字稿（whisper large-v3-turbo，44:51）、黑板影格核對與課本 `Thornton & Marion`（5th ed.）§6.6 整理。*
