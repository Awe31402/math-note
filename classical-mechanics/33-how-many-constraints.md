---
course: 理論力學（一）（中興大學物理系，林立）
episode: 33
lecture: 11-2（到底有多少個限制條件）
date: —
video: https://youtu.be/XuIjNcfoOF0
notes: 課本 `Thornton & Marion` Ch. 6 §6.6 Example 6.6 (pp. 222–224)
---

# 第 33 集 · 11-2：到底有多少個限制條件 [▶ 影片](https://youtu.be/XuIjNcfoOF0)

← 上一集：[32](32-undetermined-multipliers-and-constraints.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[34](34-analytical-mechanics-overview.md) →

> **課程**：理論力學（一）（Classical Mechanics I），國立中興大學物理系 — 第 33 集
> **講者**：林立教授
> **來源**：YouTube 錄影逐字稿（54:51，whisper large-v3-turbo）＋ 黑板影格核對 ＋ 課本 `Thornton & Marion`（5th ed.）§6.6 Example 6.6, pp. 222–224
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課堂討論】` 講者提問、學生回答
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「泛函」聽成「算含／泛韓／散寒／泛寒」、「求極值」聽成「求集之／求疾之」、「限制條件」聽成「現場條件／限時條件／現實條件／限區條件」、「不定乘子」聽成「不定層次／固定層次／不定層子／規定層次／不定成」、「$\tilde f$（f tilde）」聽成「F 推特／F 推頭／Ftl／Ftretile」、「Euler 方程」聽成「OEA方程／歐勒方程」、「個（單位）」聽成「各」、「無窮多」聽成「無重多／無存多／無從多／無雄多」、「$0^+$」聽成「零正／零證」、「如假包換」聽成「乳甲包換」、「分部積分」聽成「分佈積分」、「邊界項」聽成「面積上」、「分母」聽成「父母」、「$\eta$」聽成「ε」、「彈簧」聽成「殘皇」、「條條大路通羅馬」聽成「潮潮大陸飛羅馬」等。08:35–10:05、19:35–23:20、29:50–33:20、37:15–39:35、43:05–45:20、47:15–49:15、50:35–51:40 為擦寫黑板空檔，字幕出現雜訊，略過。以下正文依黑板影格還原，不再逐處標註。

> 新版課本第六章最後一題（定長繩子圍最大面積——等周問題）丟出了一個令人大吃一驚的佯謬：如果照前兩集「單元泛函 $N = 1$、一個限制條件 $M = 1$」來數，真正自由度竟然變成 $1 - 1 = 0$！這一集徹底釐清**「逐點限制條件（一組 $=$ 無窮多個）」與「積分型限制條件（真正只有一個）」**的根本差別，說明為什麼前者要配一個**函數** $\lambda_k\left(x\right)$、後者只需配一個**常數** $\lambda$。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 課本最後一題引發的自由度佯謬](#1-課本最後一題引發的自由度佯謬)
  - [1.1 題目：定長繩子圍最大面積](#11-題目定長繩子圍最大面積)
  - [1.2 荒唐的算數：為什麼會算出 1 減 1 等於 0](#12-荒唐的算數為什麼會算出-1-減-1-等於-0)
- [2. 徹底釐清：「組」與「個」的差別](#2-徹底釐清組與個的差別)
  - [2.1 上兩集的逐點限制條件其實是 M 組（無窮多個）](#21-上兩集的逐點限制條件其實是-m-組無窮多個)
  - [2.2 繩長積分限制才是真正的 1 個，真正自由度是無窮大減 1](#22-繩長積分限制才是真正的-1-個真正自由度是無窮大減-1)
- [3. 用方法二（常數不定乘子）解積分型限制問題](#3-用方法二常數不定乘子解積分型限制問題)
  - [3.1 為什麼這裡的不定乘子是常數而非函數](#31-為什麼這裡的不定乘子是常數而非函數)
  - [3.2 展開求和、選出乘子並數算未知數與方程式](#32-展開求和選出乘子並數算未知數與方程式)
- [4. 用方法一（直接消元）處理同一問題](#4-用方法一直接消元處理同一問題)
- [5. 一頁速查表](#5-一頁速查表)
- [6. 與後續集數的連結](#6-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本（Thornton & Marion 5th ed.） |
|---|---|---|
| 新版課本最後一題（定長繩子圍面積）與自由度 $1 - 1 = 0$ 佯謬 | [▶ 00:00](https://youtu.be/XuIjNcfoOF0?t=0) | §6.6 Example 6.6, Eqs. (6.75)–(6.77) (pp. 222–223) |
| 重新檢討「到底有多少個限制條件」：組 vs. 個（$\infty - 1$） | [▶ 08:18](https://youtu.be/XuIjNcfoOF0?t=498) | 【口頭】 |
| 方法二：單一常數不定乘子 $\lambda$ 的完整推導與自由度總帳 | [▶ 23:22](https://youtu.be/XuIjNcfoOF0?t=1402) | §6.6 Example 6.6, Eqs. (6.78)–(6.85) (pp. 223–224) |
| 方法一：直接消去一個非獨立變分（含板書筆誤勘誤） | [▶ 42:41](https://youtu.be/XuIjNcfoOF0?t=2561) | 【口頭】 |

> 符號對照：課堂把繩子兩端固定在 $x$ 軸上的 $\left(a, 0\right)$ 與 $\left(b, 0\right)$（須滿足 $b - a < l$），目標面積記為 $A = \int_a^b dx\,y\left(x\right)$；課本 Example 6.6（p. 223）則把端點對稱地設在 $\left(-a, 0\right)$ 與 $\left(a, 0\right)$，目標面積記為 $J = \int_{-a}^{a} y\,dx$，最後以半圓情況 $\ell = \pi a$ 說明。

---

## 1. 課本最後一題引發的自由度佯謬

### 1.1 題目：定長繩子圍最大面積

[▶ 00:00](https://youtu.be/XuIjNcfoOF0?t=0)

老師說，照理講完[第 32 集](32-undetermined-multipliers-and-constraints.md)後第六章就可以結束，但新版課本第六章最後多了一個例題（Example 6.6，經典的**等周問題 / Dido 問題**），迫使我們必須正面釐清一個關鍵觀念：**到底有多少個限制條件？**

**題目敘述** [▶ 01:07](https://youtu.be/XuIjNcfoOF0?t=67)：
- 有一根不可伸縮、長度固定為 $l$ 的繩子，平躺在 $xy$ 平面上，兩端分別固定在 $x$ 軸上的 $\left(a, 0\right)$ 與 $\left(b, 0\right)$（顯然題目必須滿足 $b - a < l$，否則繩子連拉直都接不上）。
- 問：繩子 $y\left(x\right)$ 應該擺成什麼形狀，才能使它與 $x$ 軸所圍出的面積 $A$ 取極值（顯然是極大值）？

寫出目標泛函與限制條件 [▶ 02:39](https://youtu.be/XuIjNcfoOF0?t=159)：

$$
A\left[y\left(x\right)\right] = \int_a^b dx\,y\left(x\right) \qquad \left(f = y\left(x\right)\right)
$$

限制條件為繩長固定等於 $l$：

$$
l = \int ds = \int_a^b \sqrt{dx^2 + dy^2} = \int_a^b dx\sqrt{1 + \left(\frac{dy}{dx}\right)^2}
\quad\Longrightarrow\quad
\int_a^b dx\sqrt{1 + \left(\frac{dy}{dx}\right)^2} - l = 0
$$

---

### 1.2 荒唐的算數：為什麼會算出 1 減 1 等於 0

[▶ 03:39](https://youtu.be/XuIjNcfoOF0?t=219) 【課堂討論】

老師讓全班照前兩集的計數習慣來數這題的自由度：
- **幾元泛函**？只有一個函數 $y\left(x\right) \implies$ 單元泛函，$N = 1$（原本自由度 $= 1$）。
- **幾個限制條件**？只有一條繩長固定 $\implies M = 1$。
- **真正的自由度**？$N - M = 1 - 1 = 0$！

**荒謬之處** [▶ 04:39](https://youtu.be/XuIjNcfoOF0?t=279)：
- 真正的自由度等於 $0$，意味著系統完全無法調整、只能取單一固定值，根本無所謂求極值！
- 但這個問題的繩子顯然可以隨意彎成不同形狀，圍出來的面積 $A$ 也會跟著改變，真正自由度怎麼可能是 $0$？
- 有同學試圖猜測「限制長度並沒有真正限制到形狀」，老師追問：繩子不能伸縮，確實有一個實實在在的限制條件呀！顯然是先前「數自由度與限制條件」的觀念裡藏著一個沒分清楚的漏洞。

---

## 2. 徹底釐清：「組」與「個」的差別

### 2.1 上兩集的逐點限制條件其實是 M 組（無窮多個）

[▶ 10:07](https://youtu.be/XuIjNcfoOF0?t=607)

把上兩集（[第 31 集](31-constraints-and-constrained-variation.md)、[第 32 集](32-undetermined-multipliers-and-constraints.md)）的限制條件，和本集例題的限制條件並排對比，關鍵區別立刻浮現：

- **上兩集的限制條件**（**沒有**對 $x$ 積分，要求在區間上**每一個 $x$** 都成立）：
  $$
  g_k\left(y_1\left(x\right), y_1'\left(x\right), \dots, y_N\left(x\right), y_N'\left(x\right)\right) = 0, \qquad k = 1, \dots, M, \quad \forall\,a \le x \le b
  $$
- **本集例題的限制條件**（**有**對 $x$ 積分，把整條區間加總成單一數值等式）：
  $$
  \int_a^b dx\,\underbrace{\left(\sqrt{1 + \left(\frac{dy}{dx}\right)^2} - \frac{l}{b - a}\right)}_{g\left(y,\,y'\right)} = 0
  $$
  （把常數 $l$ 寫成 $\int_a^b dx\,\dfrac{l}{b - a}$，即可併入同一個積分號內寫成 $\int_a^b dx\,g\left(y, y'\right) = 0$。）

**重新用「組」和「個」來點算** [▶ 12:47](https://youtu.be/XuIjNcfoOF0?t=767)：

回想[第 26 集](26-concept-of-functional.md)的核心觀念：**$x$ 是連續角標**，從 $a,\, a + 0^+,\, a + 2\cdot 0^+,\, \dots,\, b - 0^+,\, b$ 共有 $+\infty$ 個點！
- 在上兩集裡，光是第一條 $g_1\left(x\right) = 0$（$a \le x \le b$），在 $x = a$ 是一個條件、在 $x = a + 0^+$ 是第二個條件、……、在 $x = b$ 又是一個條件——它根本不是「$1$ 個」限制條件，而是 **$1$ 組（$= +\infty$ 個）限制條件**！因此 $g_1, \dots, g_M$ 嚴格來說應該稱為 **$M$ 組限制條件**（共 $M \times \left(+\infty\right)$ 個）。
- 同理，一個函數 $y_1\left(x\right)$ 本身也包含 $y_1\left(a\right), y_1\left(a + 0^+\right), \dots, y_1\left(b\right)$ 共 $1$ 組（$= +\infty$ 個）自由度！所以 $N$ 元泛函原本有 **$N$ 組（$= N \times \left(+\infty\right)$ 個）自由度**。
- 上兩集之所以「誤打誤撞」算出 $N - M$ 沒出事，是因為兩邊的單位剛好都是「**組**」：$N$ 組自由度減去 $M$ 組限制條件，剩下 $N - M$ 組真正的自由度（$= \left(N - M\right) \times \left(+\infty\right)$ 個）！

---

### 2.2 繩長積分限制才是真正的 1 個，真正自由度是無窮大減 1

[▶ 17:00](https://youtu.be/XuIjNcfoOF0?t=1020)

現在回頭重算本集繩子圍面積問題的自由度，把單位全部換成「**個**」：
- **原本自由度**：$y\left(x\right)$ 在 $x = a, a+0^+, \dots, b$ 上取值 $\implies$ **$1$ 組 $= 1 \times \left(+\infty\right)$ 個**自由度。
- **限制條件數目**：$\int_a^b dx\,g\left(y, y'\right) = 0$ 已經對所有 $x$ 求和（積分）成**單一條數值等式** $\implies$ 如假包換的 **$1$ 個**限制條件！
- **真正的自由度**：

$$
\text{真正自由度} = \left(+\infty\right) - 1 \neq 0
$$

佯謬徹底解除！先前算出 $1 - 1 = 0$，犯的是「把 $1$ **組**減掉 $1$ **個**」的單位混用錯誤！

---

## 3. 用方法二（常數不定乘子）解積分型限制問題

### 3.1 為什麼這裡的不定乘子是常數而非函數

[▶ 23:22](https://youtu.be/XuIjNcfoOF0?t=1402)

[第 32 集](32-undetermined-multipliers-and-constraints.md)的口訣**完全沒有錯**：**「每一個限制條件配對一個不定乘子」**！
- 在逐點限制 $g_k\left(x\right) = 0$（$a \le x \le b$）中，第 $k$ 組限制條件其實包含 $+\infty$ 個限制條件（每個 $x$ 一個），所以它配對的是**一組**（$+\infty$ 個）不定乘子——$\lambda_k\left(a\right), \lambda_k\left(a+0^+\right), \dots, \lambda_k\left(b\right)$，合起來就是一個**函數 $\lambda_k\left(x\right)$**！
- 在本集的積分型限制 $\int_a^b dx\,g\left(y, y'\right) = 0$ 中，如假包換**只有 $1$ 個限制條件**，所以它只需配對 **$1$ 個不定乘子——一個常數 $\lambda$（不是 $x$ 的函數）**！

現在照方法二把「大有講究的零」加進 $\left.\dfrac{dA\left(\alpha\right)}{d\alpha}\right|_{\alpha=0} = 0$ [▶ 27:26](https://youtu.be/XuIjNcfoOF0?t=1646)：

因為變分後的路徑 $y\left(x\right) + \alpha\eta\left(x\right)$ 對任意 $\alpha$ 都必須維持繩長不變，故 $\int_a^b dx\,g\left(y + \alpha\eta, y' + \alpha\eta'\right) = 0$ 對所有 $\alpha$ 恆成立。乘上常數 $\lambda$、再對 $\alpha$ 微分取 $\alpha = 0$ 仍為 $0$：

$$
\begin{aligned}
0 &= \left.\frac{d}{d\alpha}\int_a^b dx\,f\left(y + \alpha\eta, y' + \alpha\eta'\right)\right|_{\alpha=0}
   + \left.\frac{d}{d\alpha}\left[\lambda\int_a^b dx\,g\left(y + \alpha\eta, y' + \alpha\eta'\right)\right]\right|_{\alpha=0} \\
  &= \left.\frac{d}{d\alpha}\int_a^b dx\,\underbrace{\left(f + \lambda g\right)}_{\equiv\,\tilde f}\right|_{\alpha=0}
\end{aligned}
$$

（因 $\lambda$ 是常數，可直接拉進積分號內；且變分不牽動 $\lambda$，故 $\lambda$ 不含 $\alpha$。）

與先前完全相同的連鎖律與分部積分（端點 $\eta\left(a\right) = \eta\left(b\right) = 0$ 使邊界項歸零）得出 [▶ 33:23](https://youtu.be/XuIjNcfoOF0?t=2003)：

$$
0 = \int_a^b dx\left[\frac{\partial\tilde f}{\partial y\left(x\right)} - \frac{d}{dx}\left(\frac{\partial\tilde f}{\partial\left(\dfrac{dy\left(x\right)}{dx}\right)}\right)\right]\eta\left(x\right), \qquad \tilde f \equiv f + \lambda g
$$

---

### 3.2 展開求和、選出乘子並數算未知數與方程式

[▶ 34:30](https://youtu.be/XuIjNcfoOF0?t=2070)

把上面的積分視為對連續點 $x = a, a+0^+, \dots, b$ 的求和展開：

$$
0 = dx\left\{ \left(\cdots\right)_{x=a}\eta\left(a\right) + \left(\cdots\right)_{x=a+0^+}\eta\left(a+0^+\right) + \cdots + \left(\cdots\right)_{x=b}\eta\left(b\right) \right\}
$$

（註：嚴格來說端點已有 $\eta\left(a\right) = \eta\left(b\right) = 0$，此處「第一項」可理解為區間內部任取一點 $x_0 \in \left(a, b\right)$。）

現在跟第 32 集一模一樣地分兩步消括號：
1. 這 $+\infty$ 個 $\eta\left(x\right)$ 受到 $1$ 個積分限制，所以有 **$1$ 個不獨立**、其餘 **$+\infty - 1$ 個真正獨立**。
2. 我們手裡剛好握有一張王牌——**$1$ 個可自由選取的常數 $\lambda$**！我們選定 $\lambda$，讓第一個括號等於 $0$。
3. 剩下的 $+\infty - 1$ 個 $\eta\left(x\right)$ 彼此真正獨立且任意，故它們前面的括號也**各自必須等於 $0$**！

合起來，得到**最終方程式** [▶ 39:36](https://youtu.be/XuIjNcfoOF0?t=2376)：

$$
\boxed{\frac{\partial\tilde f}{\partial y\left(x\right)} - \frac{d}{dx}\left(\frac{\partial\tilde f}{\partial\left(\dfrac{dy\left(x\right)}{dx}\right)}\right) = 0 \quad \left(a \le x \le b\right), \qquad \int_a^b dx\,g\left(y\left(x\right), \frac{dy\left(x\right)}{dx}\right) = 0}
$$

其中 $\tilde f \equiv f + \lambda g$（$\lambda$ 為常數）。

**數算總帳** [▶ 40:06](https://youtu.be/XuIjNcfoOF0?t=2406)：
- **未知待解的數**：$y\left(a\right), y\left(a+0^+\right), \dots, y\left(b\right)$（共 $+\infty$ 個）加上常數 $\lambda$（$1$ 個），總計 **$+\infty + 1$ 個**。
- **方程式**：Euler 方程在每個 $x \in \left[a, b\right]$ 各一條（共 $+\infty$ 條）加上積分限制條件本身（$1$ 條），總計 **$+\infty + 1$ 條**。數目剛好匹配！

> **【課本補充】把 Example 6.6 解完（`Thornton & Marion` pp. 223–224, Eqs. (6.79)–(6.85)）**：
> 老師跳過具體代數求解，請大家自己看課本。將 $f = y$ 與 $g = \sqrt{1 + y'^2} - \dfrac{l}{b - a}$ 代入 $\tilde f = f + \lambda g$（常數項 $-\dfrac{\lambda l}{b-a}$ 對偏微分無貢獻）：
> $$\frac{\partial\tilde f}{\partial y} = 1, \qquad \frac{\partial\tilde f}{\partial y'} = \frac{\lambda y'}{\sqrt{1 + y'^2}}$$
> 代入 Euler 方程得 $1 - \dfrac{d}{dx}\left(\dfrac{\lambda y'}{\sqrt{1 + y'^2}}\right) = 0$，直接對 $x$ 積分一次：
> $$\frac{\lambda y'}{\sqrt{1 + y'^2}} = x - C_1 \quad\Longrightarrow\quad dy = \frac{\pm\left(x - C_1\right)dx}{\sqrt{\lambda^2 - \left(x - C_1\right)^2}}$$
> 再積分一次得 $y = \mp\sqrt{\lambda^2 - \left(x - C_1\right)^2} + C_2$，整理成：
> $$\left(x - C_1\right)^2 + \left(y - C_2\right)^2 = \lambda^2$$
> 也就是**半徑為 $\left|\lambda\right|$ 的圓弧**！課本對稱設定端點為 $\left(-a, 0\right)$ 與 $\left(a, 0\right)$、$l = \pi a$ 時，圍出最大面積的形狀就是半圓（$C_1 = C_2 = 0$，半徑 $a = \lambda = l/\pi$）。

---

## 4. 用方法一（直接消元）處理同一問題

[▶ 42:41](https://youtu.be/XuIjNcfoOF0?t=2561) 【口頭】

老師在最後十多分鐘示範：既然只有 $1$ 個限制條件，能不能也用「方法一」（不引入 $\lambda$，直接消去 $1$ 個不獨立的變分）？

**前兩步（展開限制條件的變分並消去 1 個 $\eta$）** [▶ 45:22](https://youtu.be/XuIjNcfoOF0?t=2722)：

為簡潔，記兩個 Euler 算子為 $E_f\left(x\right) \equiv \dfrac{\partial f}{\partial y} - \dfrac{d}{dx}\dfrac{\partial f}{\partial y'}$ 與 $E_g\left(x\right) \equiv \dfrac{\partial g}{\partial y} - \dfrac{d}{dx}\dfrac{\partial g}{\partial y'}$。
1. 由限制條件 $\left.\dfrac{d}{d\alpha}\int_a^b dx\,g\right|_{\alpha=0} = 0$ 做分部積分後展開成求和：
   $$dx\left\{E_g\left(a\right)\eta\left(a\right) + E_g\left(a+0^+\right)\eta\left(a+0^+\right) + \cdots + E_g\left(b\right)\eta\left(b\right)\right\} = 0$$
2. 把其中 $1$ 個不獨立的變分（板書寫 $\eta\left(a\right)$）用其餘 $+\infty - 1$ 個獨立變分表出來 [▶ 49:19](https://youtu.be/XuIjNcfoOF0?t=2959)：
   $$\eta\left(a\right) = -\frac{1}{E_g\left(a\right)}\left\{E_g\left(a+0^+\right)\eta\left(a+0^+\right) + \cdots + E_g\left(b\right)\eta\left(b\right)\right\}$$
3. 接著把上式代入目標泛函的變分式 $\left.\dfrac{dA}{d\alpha}\right|_{\alpha=0} = dx\left\{E_f\left(a\right)\eta\left(a\right) + E_f\left(a+0^+\right)\eta\left(a+0^+\right) + \cdots + E_f\left(b\right)\eta\left(b\right)\right\} = 0$。

> **板書勘誤說明（老師已於[第 34 集第 1 節](34-analytical-mechanics-overview.md#1-更正上一集方法一)正式更正）**（[▶ 51:13](https://youtu.be/XuIjNcfoOF0?t=3073)–[▶ 54:45](https://youtu.be/XuIjNcfoOF0?t=3285)）：
> 課堂最後因時間緊迫，老師在代入 $\eta\left(a\right)$ 整理係數時漏乘了 $E_f\left(a\right)$ 與分子相減項，黑板最後寫成了 $\dfrac{\frac{\partial f}{\partial y} - \frac{d}{dx}\frac{\partial f}{\partial y'}}{\left(\cdots\right)} = 0 \implies \dfrac{\partial f}{\partial y} - \dfrac{d}{dx}\dfrac{\partial f}{\partial y'} = 0$（$a + 0^+ \le x \le b$）。此式若直接套用於本題 $f = y$ 會得出 $1 = 0$ 的矛盾，老師於[第 34 集開頭](34-analytical-mechanics-overview.md#1-更正上一集方法一)親自重新推導更正，確認方法一與方法二所得完全一致。
>
> 以下**不是本集逐字稿內容**，是依上述第 2、3 步正確代回展開並結合第 34 集更正所整理的推論（且改取區間內部任一點 $x_0 \in \left(a, b\right)$ 作為被消去的點，避開原本已固定為 $0$ 的端點 $\eta\left(a\right) = 0$）：
> 把 $\eta\left(x_0\right) = -\dfrac{1}{E_g\left(x_0\right)}\sum_{x \ne x_0} E_g\left(x\right)\eta\left(x\right)$ 完整代回 $\sum_x E_f\left(x\right)\eta\left(x\right) = 0$，得：
> $$\sum_{x \ne x_0}\left[E_f\left(x\right) - \frac{E_f\left(x_0\right)}{E_g\left(x_0\right)}\,E_g\left(x\right)\right]\eta\left(x\right) = 0$$
> 由於其餘 $\eta\left(x\right)$（$x \ne x_0$）互相獨立且任意，每個中括號必為 $0$。注意比值 $-\dfrac{E_f\left(x_0\right)}{E_g\left(x_0\right)}$ 只在固定點 $x_0$ 取值，與變數 $x$ 無關，記這個常數為 $\lambda \equiv -\dfrac{E_f\left(x_0\right)}{E_g\left(x_0\right)}$，則對區間內所有 $x$（包含 $x = x_0$ 本身自動滿足）都有：
> $$E_f\left(x\right) + \lambda E_g\left(x\right) = 0 \quad\Longleftrightarrow\quad \frac{\partial\left(f + \lambda g\right)}{\partial y} - \frac{d}{dx}\frac{\partial\left(f + \lambda g\right)}{\partial y'} = 0$$
> 這就精確驗證了「條條大路通羅馬」：**方法一與方法二所得結果完全一致**，而且還自然揭示了常數 $\lambda$ 的數值正是 $-E_f\left(x_0\right)/E_g\left(x_0\right)$！

---

## 5. 一頁速查表

### 逐點限制 vs. 積分型限制總對照

| 比較項目 | 逐點限制（第 31–32 集） | 積分型限制（本集，等周問題） |
|---|---|---|
| 數學形式 | $g_k\left(y_1, y_1', \dots, y_N, y_N'\right) = 0$（$\forall\,a \le x \le b$，$k = 1, \dots, M$） | $\int_a^b dx\,g\left(y, y'\right) = 0$（共 $1$ 條積分等式） |
| 原本自由度 | $N$ **組** $= N \times \left(+\infty\right)$ **個** | $1$ **組** $= 1 \times \left(+\infty\right)$ **個** |
| 限制條件數目 | $M$ **組** $= M \times \left(+\infty\right)$ **個** | 如假包換的 **$1$ 個** |
| 真正自由度 | $N - M$ **組** $= \left(N - M\right)\times\left(+\infty\right)$ **個** | $+\infty - 1$ **個**（絕不是 $1 - 1 = 0$！） |
| 不定乘子形式 | $M$ 組（$M$ 個**函數** $\lambda_k\left(x\right)$） | **$1$ 個常數** $\lambda$ |
| 輔助被積函數 $\tilde f$ | $\tilde f = f + \sum_{k=1}^M \lambda_k\left(x\right) g_k$ | $\tilde f = f + \lambda g$ |
| 未知數 vs. 方程式 | $N + M$ 組對 $N + M$ 組 | $\left(+\infty + 1\right)$ 個對 $\left(+\infty + 1\right)$ 條 |

---

## 6. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 第六章變分法工具全部收尾（Euler 方程、第二種形式、多元泛函、逐點與積分型限制條件） | 第 34 集（11-3）正式進入課本第七章**分析力學概說**，將上述所有變分工具套用到 Hamilton 原理與拉氏力學 |
| 區分「逐點限制（每時刻一條，如 $f\left(q_1, \dots, q_n, t\right) = 0$）」與「整體積分限制」 | 第七章處理力學約束時，機械約束在每一個時刻 $t$ 都成立，因此對應的 Lagrange 不定乘子是時間的函數 $\lambda_k\left(t\right)$（與隨時間變化的廣義約束力成正比） |

---

## 附：本集一句話總結

> **數算自由度絕不能把「組（$+\infty$ 個）」和「個」混減：逐點限制 $g_k\left(x\right) = 0$ 其實是一組無窮多個條件，故配函數乘子 $\lambda_k\left(x\right)$；積分限制 $\int_a^b g\,dx = 0$ 才是真正的單一條件，真正自由度是 $+\infty - 1$，故只需配一個常數乘子 $\lambda$。**

---

*筆記依據林立教授「理論力學（一）」11-2 錄影逐字稿（whisper large-v3-turbo，54:51）、黑板影格核對與課本 `Thornton & Marion`（5th ed.）§6.6 Example 6.6 整理。*
