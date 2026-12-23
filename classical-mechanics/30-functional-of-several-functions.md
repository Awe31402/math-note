---
course: 理論力學（一）（中興大學物理系，林立）
episode: 30
lecture: 10-2（多元泛函的求極值）
date: —
video: https://youtu.be/NEnJy0jA658
notes: 課本 `Thornton & Marion` Ch. 6 §§6.4–6.5 (pp. 217–219)
---

# 第 30 集 · 10-2：多元泛函的求極值 [▶ 影片](https://youtu.be/NEnJy0jA658)

← 上一集：[29](29-cycloid-and-geodesics.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[31](31-constraints-and-constrained-variation.md) →

> **課程**：理論力學（一）（Classical Mechanics I），國立中興大學物理系 — 第 30 集
> **講者**：林立教授
> **來源**：YouTube 錄影逐字稿（52:26，whisper large-v3-turbo）＋ 黑板影格核對 ＋ 課本 `Thornton & Marion`（5th ed.）§§6.4–6.5, pp. 217–219
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【Q&A】` 學生主動提問與回答
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「測地線」聽成「測定線／側地現場／側地線」、「Euler 方程」聽成「歐爾爾方程／Oiler 方程」、「大圓線」聽成「大雲線」、「倒數關係」聽成「到處關係」、「$\csc$」聽成「cosac／cosecond」、「$\cot$」聽成「cotech／cotensin」、「$\sin^{-1}$」聽成「oxine／Arxine／Axine」、「和差化積」聽成「和插化機／核差化基」、「積分常數」聽成「複雜常數」、「經度、緯度」聽成「精度／近度、緯度」、「過原點」聽成「過遠點／過圓點」、「正圓球」聽成「正元球」、「泛函」聽成「散寒／犯函／大汉」、「求極值」聽成「求其之／求及時／求疾之」、「數目字」聽成「注目之間」、「泰勒展開」聽成「台勒展開」、「把戲」聽成「把式」、「基準點」聽成「基本點」、「分部積分」聽成「分布積分」、「面積項」聽成「面積上／密基上」、「有言在先」聽成「有鹽在先」、「$\eta$」聽成「ε／heta」等。17:37–22:42、36:33–37:51、39:48–41:18、43:54–45:59、48:14–51:10 是寫黑板的空檔，字幕為雜訊，略過。以下正文依黑板影格還原，不再逐處標註。

> 前半段把**測地線**算完：球面上兩點間最短的路線，就是「通過這兩點和球心的平面」切出來的**大圓**。後半段把泛函推廣到**輸入 $N$ 個函數**。結果很簡單：每個函數各有一條自己的 Euler 方程。

---

## 目錄

- [0. 這堂課怎麼進行](#0-這堂課怎麼進行)
- [1. 球面上的測地線（續）](#1-球面上的測地線續)
  - [1.1 積分](#11-積分)
  - [1.2 看出這是什麼曲線](#12-看出這是什麼曲線)
  - [1.3 怎麼找最短航線](#13-怎麼找最短航線)
- [2. N 元泛函的求極值](#2-n-元泛函的求極值)
  - [2.1 什麼是 N 元泛函](#21-什麼是-n-元泛函)
  - [2.2 變分與參數化](#22-變分與參數化)
  - [2.3 為什麼一個參數就夠](#23-為什麼一個參數就夠)
  - [2.4 推導 Euler 方程](#24-推導-euler-方程)
- [3. 一頁速查表](#3-一頁速查表)
- [4. 與後續集數的連結](#4-與後續集數的連結)

---

## 0. 這堂課怎麼進行

| 步驟 | 影片 | 對應課本（Thornton & Marion 5th ed.） |
|---|---|---|
| 測地線：積分 | [▶ 00:00](https://youtu.be/NEnJy0jA658?t=0) | Eqs. (6.44)–(6.48) (pp. 217–218) |
| 測地線：大圓 | [▶ 07:59](https://youtu.be/NEnJy0jA658?t=479) | Eqs. (6.49)–(6.52) (p. 218) |
| $N$ 元泛函 | [▶ 22:42](https://youtu.be/NEnJy0jA658?t=1362) | Eqs. (6.53)–(6.55) (p. 218) |
| $N$ 條 Euler 方程 | [▶ 41:18](https://youtu.be/NEnJy0jA658?t=2478) | Eqs. (6.56)–(6.57) (p. 219) |

---

## 1. 球面上的測地線（續）

### 1.1 積分

[▶ 00:00](https://youtu.be/NEnJy0jA658?t=0)

**測地線（geodesic）**：曲面上兩點之間最短的曲線。上一集用 Euler 方程的第二種形式，對球面得到（$a$ 是常數）：

$$
\sin^2\theta = a\sqrt{\left(\frac{d\theta}{d\phi}\right)^2 + \sin^2\theta}
$$

**第一步**：平方後解出 $\frac{d\theta}{d\phi}$。

$$
\sin^4\theta = a^2\left[\left(\frac{d\theta}{d\phi}\right)^2 + \sin^2\theta\right] \quad\Longrightarrow\quad \frac{d\theta}{d\phi} = \frac{\sin^2\theta}{a}\sqrt{1 - \frac{a^2}{\sin^2\theta}}
$$

開根號沒有寫 $\pm$，因為 $a$ 是正是負還不知道，正負號已經**吸收到 $a$ 裡**。

**第二步**：反過來把 $\phi$ 看成 $\theta$ 的函數。反函數的微分是倒數：

$$
\frac{d\phi}{d\theta} = \frac{a\csc^2\theta}{\sqrt{1 - a^2\csc^2\theta}}
$$

用 $\csc^2\theta = 1 + \cot^2\theta$，再把 $1 - a^2$ 提出來：

$$
\frac{d\phi}{d\theta} = \frac{a}{\sqrt{1 - a^2}}\cdot\frac{\csc^2\theta}{\sqrt{1 - \left(\dfrac{a}{\sqrt{1-a^2}}\cot\theta\right)^2}}
$$

> 以下**不是逐字稿內容**，是依第一式推論的：老師問「憑什麼敢寫 $1 - a^2$，也就是 $\left|a\right| < 1$？」由第一式，$\left|a\right| = \dfrac{\sin^2\theta}{\sqrt{\left(d\theta/d\phi\right)^2 + \sin^2\theta}} \le \sin\theta \le 1$。等於 $1$ 只發生在 $\theta = \frac{\pi}{2}$ 的赤道，赤道本身就是大圓。

**第三步**：變數變換。令

$$
z \equiv \frac{a}{\sqrt{1-a^2}}\cot\theta, \qquad dz = -\frac{a}{\sqrt{1-a^2}}\csc^2\theta\,d\theta
$$

$$
\phi = -\int\frac{dz}{\sqrt{1 - z^2}} + \alpha = -\sin^{-1}z + \alpha
$$

$\alpha$ 是積分常數。記 $\beta \equiv \dfrac{\sqrt{1-a^2}}{a}$，得到

$$
\sin\left(\phi - \alpha\right) = -\frac{\cot\theta}{\beta}
$$

> 【課本補充】課本 Eq. (6.48) 寫 $\cot\theta = \beta\sin\left(\phi - \alpha\right)$，和課堂差一個負號。$a$ 的正負本來就還沒決定，所以 $\beta$ 可正可負，兩種寫法描述同一組曲線。

### 1.2 看出這是什麼曲線

[▶ 05:53](https://youtu.be/NEnJy0jA658?t=353)

把左邊用差角公式展開，兩邊乘上 $\sin\theta$，再移項：

$$
\cos\alpha\sin\theta\sin\phi - \sin\alpha\sin\theta\cos\phi + \frac{1}{\beta}\cos\theta = 0
$$

**自由度檢查**：球面有兩個自由度（$\theta$、$\phi$）。上式是一個限制條件，$2 - 1 = 1$，剛好剩下一條曲線。

這條曲線長什麼樣子？兩邊再乘上 $r$，就出現直角坐標 $x = r\sin\theta\cos\phi$、$y = r\sin\theta\sin\phi$、$z = r\cos\theta$（這個 $z$ 是坐標，不是 1.1 節的變數）：

$$
\boxed{Ax + By + Cz = 0, \qquad A = -\sin\alpha, \quad B = \cos\alpha, \quad C = \frac{1}{\beta}}
$$

這是**通過原點的平面**，法線方向是 $\left(A, B, C\right)$，原點就是球心。

我們要的是球面上的曲線，所以再加上 $r = R$。平面切過球面，切出來的一圈就是**大圓**。

### 1.3 怎麼找最短航線

[▶ 14:27](https://youtu.be/NEnJy0jA658?t=867)

例如從哥本哈根飛到北京：
1. 找三個點：哥本哈根、北京、地球的球心。
2. 這三個點決定一個平面。
3. 平面和地球表面相交的線，就是最短航線。

【口頭】在平面地圖上，這條航線看起來是彎的，像在繞遠路，其實它才是最短的。

> 【課本補充】課本 p. 218 提醒：大圓同時是兩點間「直線」距離的**極大和極小**。同一個大圓有兩段弧，短的那段才是最短路徑。

---

## 2. N 元泛函的求極值

### 2.1 什麼是 N 元泛函

[▶ 22:42](https://youtu.be/NEnJy0jA658?t=1362)

以前的泛函，只輸入**一個**函數。分析力學常常需要輸入 **$N$ 個**函數，才會得到一個數字：

$$
F\left[y_1\left(x\right), \ldots, y_N\left(x\right)\right] = \int_a^bdx\,f\left(y_1, y_1', \ldots, y_N, y_N'\right) \quad\text{或}\quad \int_a^bdx\,f\left(y_1, y_1', \ldots, y_N, y_N', x\right)
$$

$N$ 可以很大，甚至到 $10^{23}$。老師說，觀念和單元泛函（[第 27 集](27-functional-extrema-and-variation.md)）完全一樣，只是寫起來比較長。

### 2.2 變分與參數化

[▶ 27:58](https://youtu.be/NEnJy0jA658?t=1678)

令 $y_1, \ldots, y_N$ 就是讓 $F$ 取極值的**極值函數組**。以它為基準，每個函數都稍微變一變，端點不動：

$$
y_i\left(x\right) \longrightarrow y_i\left(x\right) + \delta y_i\left(x\right), \qquad \delta y_i\left(a\right) = \delta y_i\left(b\right) = 0, \qquad i = 1, \ldots, N
$$

這 $N$ 個函數**互相獨立**，所以 $N$ 個變化也互相獨立。

### 2.3 為什麼一個參數就夠

[▶ 31:52](https://youtu.be/NEnJy0jA658?t=1912)

照道理，每個函數該有自己的參數：$\delta y_i = \alpha_i\,\eta_i\left(x\right)$，總共 $N$ 個 $\alpha_i$。但是可以玩一個把戲，提出共同的 $\alpha \ne 0$：

$$
\delta y_i = \alpha_i\,\eta_i\left(x\right) = \alpha\underbrace{\left[\frac{\alpha_i}{\alpha}\,\eta_i\left(x\right)\right]}_{\text{重新命名為新的 }\eta_i\left(x\right)} = \alpha\,\eta_i\left(x\right)
$$

$\eta_i$ 本來就是任意的，乘上一個數之後仍然任意。所以**只用一個 $\alpha$ 就夠**，$N$ 個變化的獨立性完全沒有損失。

### 2.4 推導 Euler 方程

[▶ 37:51](https://youtu.be/NEnJy0jA658?t=2271)

代入後，積分做完只剩下 $\alpha$，所以 $F = F\left(\alpha\right)$，在 $\alpha = 0$ 取極值：

$$
\left.\frac{dF\left(\alpha\right)}{d\alpha}\right|_{\alpha=0} = 0
$$

**第一步**：微分移進積分，用連鎖律。和以前唯一的差別，是每個 $i$ 都要微分，所以多了求和：

$$
\left.\int_a^bdx\sum_{i=1}^N\left[\eta_i\frac{\partial f}{\partial\left(y_i + \alpha\eta_i\right)} + \frac{d\eta_i}{dx}\frac{\partial f}{\partial\left(y_i' + \alpha\eta_i'\right)}\right]\right|_{\alpha=0} = 0
$$

**第二步**：微分都做完了，才令 $\alpha = 0$：

$$
\int_a^bdx\sum_{i=1}^N\left[\eta_i\frac{\partial f}{\partial y_i} + \frac{d\eta_i}{dx}\frac{\partial f}{\partial y_i'}\right] = 0
$$

**第三步**：第二項做分部積分。因為 $\eta_i\left(a\right) = \eta_i\left(b\right) = 0$，邊界項（老師稱為「面積項」）是零：

$$
\int_a^bdx\sum_{i=1}^N\eta_i\left(x\right)\left(\frac{\partial f}{\partial y_i} - \frac{d}{dx}\frac{\partial f}{\partial y_i'}\right) = 0
$$

**第四步**（[▶ 51:10](https://youtu.be/NEnJy0jA658?t=3070)）：$\eta_1, \ldots, \eta_N$ **互相獨立而且任意**，所以每個 $\eta_i$ 乘的括號都要是零：

$$
\boxed{\frac{\partial f}{\partial y_i} - \frac{d}{dx}\frac{\partial f}{\partial y_i'} = 0, \qquad i = 1, 2, \ldots, N}
$$

這就是 $N$ 元泛函的 **Euler 方程**：$N$ 個函數，$N$ 條方程。

> 以下**不是逐字稿內容**，是補充第四步的理由：先取 $\eta_2 = \cdots = \eta_N = 0$，只留 $\eta_1$，就回到單元泛函的情況，得到第一條。其他各條同理。如果 $\eta_i$ **不互相獨立**（例如有限制條件），這一步就不能用。

【Q&A】[▶ 46:29](https://youtu.be/NEnJy0jA658?t=2789) 同學問：黑板上 $\alpha$ 右邊的是 $y$ 還是 $\eta$？老師說是 $\eta$，因為寫太快看起來很像，並當場重寫清楚。

---

## 3. 一頁速查表

| 概念 / 主題 | 核心公式或結論 | 關鍵推導 / 物理意義 |
|---|---|---|
| 球面測地線 | $\sin\left(\phi - \alpha\right) = -\frac{\cot\theta}{\beta}$，$\beta = \frac{\sqrt{1-a^2}}{a}$ | 令 $z = \frac{a}{\sqrt{1-a^2}}\cot\theta$ 後積分 |
| 幾何意義 | $Ax + By + Cz = 0$ 和 $r = R$ | 過球心的平面切球面，得到大圓 |
| 最短航線 | 兩點加球心決定平面 | 取大圓上較短的那段弧 |
| $N$ 元泛函 | $F = \int_a^bdx\,f\left(y_1, y_1', \ldots, y_N, y_N', x\right)$ | 輸入 $N$ 個函數，輸出一個數字 |
| 參數化 | $\delta y_i = \alpha\,\eta_i\left(x\right)$，只要一個 $\alpha$ | $\frac{\alpha_i}{\alpha}\eta_i$ 重新命名為 $\eta_i$ |
| $N$ 條 Euler 方程 | $\frac{\partial f}{\partial y_i} - \frac{d}{dx}\frac{\partial f}{\partial y_i'} = 0$ | 各 $\eta_i$ 互相獨立、任意 |

---

## 4. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 各 $\eta_i$ 互相獨立 | 第 31–33 集（10-3 ~ 11-2）：有限制條件時怎麼辦 |
| $N$ 元泛函的 Euler 方程 | 第 34 集起（11-3）：分析力學 |

---

## 附：本集一句話總結

> **球面上的最短路線是過球心的平面切出的大圓；泛函輸入 $N$ 個互相獨立的函數時，每個函數各自滿足一條 Euler 方程。**

---

*筆記依據林立教授「理論力學（一）」10-2 錄影逐字稿（whisper large-v3-turbo，52:26）、黑板影格與 `Thornton & Marion`（5th ed.）§§6.4–6.5 整理。*
