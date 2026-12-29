---
course: 理論力學（一）（中興大學物理系，林立）
episode: 4
lecture: 1-3（數學工具：一般座標系）
date: —
video: https://youtu.be/cLHt_k0Y3l4
notes: 課本 `Thornton & Marion` Ch. 1 §1.12 (pp. 25–28)；一般座標系的度規與線性獨立為課堂補充
---

# 第 4 集 · 1-3：向量的三重積與一般的三維座標系 [▶ 影片](https://youtu.be/cLHt_k0Y3l4)

← 上一集：[03](03-orthogonal-matrix-and-vector-algebra.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[05](05-general-orthogonal-coordinates.md) →

> **課程**：理論力學（一）（Classical Mechanics I），國立中興大學物理系 — 第 4 集
> **講者**：林立教授
> **來源**：YouTube 錄影逐字稿（44:50，whisper large-v3-turbo）＋ 黑板影格核對 ＋ 課本 `Thornton & Marion`（5th ed.）§1.12, pp. 25–28
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「三重積」聽成「三重計／三重機／三重基」、「外積」聽成「外機／YG」、「內積」聽成「內機」、「sine」聽成「sign／散／三」、「鈍角」聽成「頓角」、「實數」聽成「時數」、「度規」聽成「度歸」、「充要條件」聽成「沖要／沖藥／中要條件」、「維數」聽成「為數」、「$D$ 維」聽成「低維」、「零解」聽成「靈解」、「若且唯若」聽成「弱且為弱」、「$\Delta\vec{r}$」聽成「Delta2」、「$h_1$」聽成「he」。以下正文依黑板影格還原，不再逐處標註。18:17–19:26 是換黑板的空檔，字幕為雜訊，略過。

> 這一集分兩半。前半收完向量代數的最後一個主題：三個向量的**三重積** $\left[\vec{A}\,\vec{B}\,\vec{C}\right]$，先用行列式做代數證明，再用平行六面體的體積看幾何意義。後半進入**一般的三維座標系** $\left(q_1, q_2, q_3\right)$：怎麼找出每一點的座標軸方向、什麼是度規 $h_i$，以及三個變數有資格當座標系的充要條件。這個條件用到線性獨立，所以最後複習線性獨立、維數、基底。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 三重積的代數性質](#1-三重積的代數性質)
  - [1.1 定義與行列式](#11-定義與行列式)
  - [1.2 循環不變](#12-循環不變)
  - [1.3 反循環出負號](#13-反循環出負號)
  - [1.4 點與叉可以互換](#14-點與叉可以互換)
- [2. 三重積的幾何意義](#2-三重積的幾何意義)
  - [2.1 底面積](#21-底面積)
  - [2.2 平行六面體的體積](#22-平行六面體的體積)
  - [2.3 為什麼要加絕對值](#23-為什麼要加絕對值)
  - [2.4 從幾何看循環不變](#24-從幾何看循環不變)
- [3. 一般的三維座標系](#3-一般的三維座標系)
  - [3.1 位置向量是座標的函數](#31-位置向量是座標的函數)
  - [3.2 什麼叫做 q1 軸](#32-什麼叫做-q1-軸)
  - [3.3 用偏微分找出軸的方向](#33-用偏微分找出軸的方向)
  - [3.4 單位向量與度規](#34-單位向量與度規)
- [4. 能成為座標系的充要條件](#4-能成為座標系的充要條件)
- [5. 複習：線性獨立、維數與基底](#5-複習線性獨立維數與基底)
  - [5.1 線性獨立的定義](#51-線性獨立的定義)
  - [5.2 線性相關與唯一這兩個字](#52-線性相關與唯一這兩個字)
  - [5.3 空間的維數](#53-空間的維數)
  - [5.4 基底與完備性](#54-基底與完備性)
- [6. 一頁速查表](#6-一頁速查表)
- [7. 與後續集數的連結](#7-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本（Thornton & Marion 5th ed.） |
|---|---|---|
| 三重積的代數性質 | [▶ 00:00](https://youtu.be/cLHt_k0Y3l4?t=0) | §1.12 Example 1.6 (pp. 26–27)、Eq. (1.81) (p. 28) |
| 三重積的幾何意義 | [▶ 06:44](https://youtu.be/cLHt_k0Y3l4?t=404) | §1.12 Figure 1-14 (p. 26) 只談平行四邊形面積 |
| 一般的三維座標系與度規 | [▶ 19:26](https://youtu.be/cLHt_k0Y3l4?t=1166) | 【口頭】§1.14 (p. 31) 明說不討論一般曲線座標系 |
| 座標系的充要條件 | [▶ 32:37](https://youtu.be/cLHt_k0Y3l4?t=1957) | 【口頭】 |
| 線性獨立、維數、基底 | [▶ 36:30](https://youtu.be/cLHt_k0Y3l4?t=2190) | 【口頭】 |

---

## 1. 三重積的代數性質

[▶ 00:00](https://youtu.be/cLHt_k0Y3l4?t=0)

### 1.1 定義與行列式

三個向量的**三重積（triple product）**定義為

$$
\left[\vec{A}\,\vec{B}\,\vec{C}\right] \equiv \vec{A}\cdot\vec{B}\times\vec{C}
$$

這裡不必加括號：一定是先做外積 $\vec{B}\times\vec{C}$，再和 $\vec{A}$ 做內積。如果先做 $\vec{A}\cdot\vec{B}$，得到的是一個數，數和向量不能做外積。

代入直角座標分量。外積的三個分量是

$$
\vec{B}\times\vec{C} = \left(B_2C_3 - B_3C_2\right)\vec{e}_1 + \left(B_3C_1 - B_1C_3\right)\vec{e}_2 + \left(B_1C_2 - B_2C_1\right)\vec{e}_3
$$

再和 $\vec{A}$ 內積：

$$
\vec{A}\cdot\vec{B}\times\vec{C} = A_1\left(B_2C_3 - B_3C_2\right) + A_2\left(B_3C_1 - B_1C_3\right) + A_3\left(B_1C_2 - B_2C_1\right)
$$

這正是一個三階行列式沿第一列展開：

$$
\left[\vec{A}\,\vec{B}\,\vec{C}\right] = \begin{vmatrix} A_1 & A_2 & A_3 \\ B_1 & B_2 & B_3 \\ C_1 & C_2 & C_3 \end{vmatrix} = \begin{vmatrix} A_1 & B_1 & C_1 \\ A_2 & B_2 & C_2 \\ A_3 & B_3 & C_3 \end{vmatrix}
$$

第二個等號是因為行列式中列與行的地位平等（轉置後值不變）。以下只用列來講。

### 1.2 循環不變

[▶ 01:01](https://youtu.be/cLHt_k0Y3l4?t=61)

行列式任意兩列交換會多一個負號。**循環變化**等於交換兩次，所以值不變：

$$
\begin{vmatrix} A_1 & A_2 & A_3 \\ B_1 & B_2 & B_3 \\ C_1 & C_2 & C_3 \end{vmatrix} = \begin{vmatrix} B_1 & B_2 & B_3 \\ C_1 & C_2 & C_3 \\ A_1 & A_2 & A_3 \end{vmatrix} = \begin{vmatrix} C_1 & C_2 & C_3 \\ A_1 & A_2 & A_3 \\ B_1 & B_2 & B_3 \end{vmatrix}
$$

把每個行列式依定義翻譯回三重積：

$$
\vec{A}\cdot\vec{B}\times\vec{C} = \vec{B}\cdot\vec{C}\times\vec{A} = \vec{C}\cdot\vec{A}\times\vec{B}
$$

也就是 $\left[\vec{A}\,\vec{B}\,\vec{C}\right] = \left[\vec{B}\,\vec{C}\,\vec{A}\right] = \left[\vec{C}\,\vec{A}\,\vec{B}\right]$。（課本 Eq. (1.81), p. 28 列出同一式，未附證明。）

### 1.3 反循環出負號

[▶ 02:32](https://youtu.be/cLHt_k0Y3l4?t=152)

外積顛倒順序會多一個負號，$\vec{B}\times\vec{C} = -\vec{C}\times\vec{B}$（也等於行列式中 $B$、$C$ 兩列交換），所以

$$
\vec{A}\cdot\vec{B}\times\vec{C} = -\vec{A}\cdot\vec{C}\times\vec{B}
$$

負號先放著，後面的 $\vec{A}\cdot\vec{C}\times\vec{B}$ 就是 $\left[\vec{A}\,\vec{C}\,\vec{B}\right]$，可以再循環：

$$
\vec{A}\cdot\vec{B}\times\vec{C} = -\vec{A}\cdot\vec{C}\times\vec{B} = -\vec{C}\cdot\vec{B}\times\vec{A} = -\vec{B}\cdot\vec{A}\times\vec{C}
$$

### 1.4 點與叉可以互換

[▶ 03:34](https://youtu.be/cLHt_k0Y3l4?t=214)

從 1.2 知道 $\vec{A}\cdot\vec{B}\times\vec{C} = \vec{C}\cdot\left(\vec{A}\times\vec{B}\right)$。內積可以顛倒順序，所以右邊等於 $\left(\vec{A}\times\vec{B}\right)\cdot\vec{C}$：

$$
\left[\vec{A}\,\vec{B}\,\vec{C}\right] = \vec{A}\cdot\vec{B}\times\vec{C} = \vec{A}\times\vec{B}\cdot\vec{C}
$$

【口頭】這解釋了為什麼符號 $\left[\vec{A}\,\vec{B}\,\vec{C}\right]$ 中間什麼都不寫。三個向量之間有兩個空格，一格填「$\cdot$」、一格填「$\times$」；**哪一格填哪一個都一樣**，只要三個向量的順序不變。（課本在 Example 1.6 (pp. 26–27) 用 $\varepsilon_{ijk}$ 證明同一件事。）

---

## 2. 三重積的幾何意義

[▶ 06:44](https://youtu.be/cLHt_k0Y3l4?t=404)

### 2.1 底面積

設 $\vec{B}$、$\vec{C}$ 不共線，夾角為 $\theta$。外積 $\vec{B}\times\vec{C}$ 的方向與兩者都垂直，長度是

$$
\left|\vec{B}\times\vec{C}\right| = \left|\vec{B}\right|\left|\vec{C}\right|\sin\theta
$$

以 $\vec{B}$ 為底，$\left|\vec{C}\right|\sin\theta$ 剛好是高。所以 $\left|\vec{B}\times\vec{C}\right|$ 就是以 $\vec{B}$、$\vec{C}$ 為兩邊的**平行四邊形面積**。

### 2.2 平行六面體的體積

[▶ 08:20](https://youtu.be/cLHt_k0Y3l4?t=500)

設 $\vec{A}$、$\vec{B}$、$\vec{C}$ 不共平面（共平面時行列式為零，這和線性相關有關）。以它們為三個邊，可以張成一個平行六面體。令 $\alpha$ 是 $\vec{A}$ 與底面（$\vec{B}$、$\vec{C}$ 所在平面）的夾角，則高為 $\left|\vec{A}\right|\sin\alpha$：

$$
\text{體積} = \text{高}\cdot\left|\vec{B}\times\vec{C}\right| = \left|\vec{A}\right|\sin\alpha\,\left|\vec{B}\times\vec{C}\right|
$$

【口頭】老師一開始口誤說成 $\cos\alpha$，隨即更正為 $\sin\alpha$；黑板寫的是 $\sin\alpha$。

另一方面，$\vec{B}\times\vec{C}$ 垂直底面。若它和 $\vec{A}$ 在底面的同一側，兩者夾角是 $\frac{\pi}{2} - \alpha$，於是

$$
\vec{A}\cdot\vec{B}\times\vec{C} = \left|\vec{A}\right|\left|\vec{B}\times\vec{C}\right|\cos\left(\frac{\pi}{2} - \alpha\right) = \left|\vec{A}\right|\left|\vec{B}\times\vec{C}\right|\sin\alpha = \text{體積}
$$

### 2.3 為什麼要加絕對值

[▶ 12:36](https://youtu.be/cLHt_k0Y3l4?t=756)

如果把圖中的 $\vec{B}$、$\vec{C}$ 對調，$\vec{B}\times\vec{C}$ 就反向，和 $\vec{A}$ 的夾角變成鈍角，內積是負的。但體積是幾何量，不能是負的。所以一般的說法要加絕對值：

$$
\left|\left[\vec{A}\,\vec{B}\,\vec{C}\right]\right| = \text{以 } \vec{A},\vec{B},\vec{C} \text{ 為三邊的平行六面體體積}
$$

### 2.4 從幾何看循環不變

[▶ 14:10](https://youtu.be/cLHt_k0Y3l4?t=850)

【口頭】老師拿一個矩形體（平行六面體的特例）當道具，三個邊共用一個頂點，分別是 $\vec{A}$、$\vec{B}$、$\vec{C}$：

| 擺法 | 底面由誰張成 | 高 |
|---|---|---|
| 第一種 | $\vec{B}$、$\vec{C}$ | $\vec{A}$ |
| 第二種 | $\vec{A}$、$\vec{B}$ | $\vec{C}$ |
| 第三種 | $\vec{C}$、$\vec{A}$ | $\vec{B}$ |

同一個東西換個面擺，體積不會變，所以三重積可以循環。至於反循環的負號，老師直接用外積顛倒順序差一個負號來解釋。

【口頭】這個體積的觀點，之後講曲線正交座標系的體積元時會用到。

---

## 3. 一般的三維座標系

[▶ 19:26](https://youtu.be/cLHt_k0Y3l4?t=1166)

這裡說的「一般」包含直線座標系與曲線座標系，直角座標系是其中的特例。

### 3.1 位置向量是座標的函數

三維空間的自由度是 3，要指定一個點就要給三個實數，叫做 $\left(q_1, q_2, q_3\right)$。

選好原點當基準後，每個點有兩種描述：一個位置向量 $\vec{r}$，以及一組座標值 $\left(q_1, q_2, q_3\right)$。兩者對應同一個點，所以位置向量是座標的函數：

$$
\vec{r} = \vec{r}\left(q_1, q_2, q_3\right)
$$

這是一個三元的**向量函數**：它有三個分量，每個分量都是 $q_1, q_2, q_3$ 的函數。

### 3.2 什麼叫做 q1 軸

[▶ 21:32](https://youtu.be/cLHt_k0Y3l4?t=1292)

【口頭】覺得抽象時，先回到直角座標系想：沿著 $x$ 軸（或平行 $x$ 軸的線）走，$y$、$z$ 不變，只有 $x$ 在變。推廣到一般座標系：

> **$q_1$ 軸（或與 $q_1$ 軸平行的線）**：沿此方向走，$q_2, q_3$ 值不變，$q_1$ 值改變。

$q_2$ 軸、$q_3$ 軸依此類推。在曲線座標系中，這些線是曲線。

> 注意：老師一開始講反了，說成「$q_2, q_3$ 變、$q_1$ 不變」並寫上黑板（[▶ 23:35](https://youtu.be/cLHt_k0Y3l4?t=1415)）；在 [▶ 26:12](https://youtu.be/cLHt_k0Y3l4?t=1572) 自己發現並改正。以上寫的是改正後的版本。

### 3.3 用偏微分找出軸的方向

[▶ 27:13](https://youtu.be/cLHt_k0Y3l4?t=1633)

在通過某一點、與 $q_1$ 軸平行的曲線上，取兩個很靠近的點。它們的 $q_2, q_3$ 相同，$q_1$ 差了 $\Delta q_1$。兩個位置向量相減：

$$
\Delta\vec{r} = \vec{r}\left(q_1 + \Delta q_1, q_2, q_3\right) - \vec{r}\left(q_1, q_2, q_3\right) = \left.\frac{\partial\vec{r}}{\partial q_1}\right|_{q_2, q_3}\Delta q_1
$$

（最後一個等號在 $\Delta q_1 \to 0$ 時成立。）$\Delta\vec{r}$ 沿著這條曲線的切線方向，而 $\Delta q_1$ 只是一個數，所以

> **$\left.\dfrac{\partial\vec{r}}{\partial q_1}\right|_{q_2, q_3}$ 的方向，就是該點 $q_1$ 軸的方向（曲線的切線方向）。**

這個方法對空間中的每一點都能用。

### 3.4 單位向量與度規

[▶ 29:49](https://youtu.be/cLHt_k0Y3l4?t=1789)

$\frac{\partial\vec{r}}{\partial q_1}$ 的長度不一定是 1。把它拆成「長度 × 單位向量」：

$$
\left.\frac{\partial\vec{r}}{\partial q_1}\right|_{q_2, q_3} = h_1\,\vec{e}_{q_1}, \qquad
\left.\frac{\partial\vec{r}}{\partial q_2}\right|_{q_3, q_1} = h_2\,\vec{e}_{q_2}, \qquad
\left.\frac{\partial\vec{r}}{\partial q_3}\right|_{q_1, q_2} = h_3\,\vec{e}_{q_3}
$$

- $\vec{e}_{q_i}$：第 $i$ 個方向的單位向量，只負責標記方向。
- $h_i$：第 $i$ 個方向上的**度規**，幾何意義就是那個偏微分向量的長度：

$$
h_i = \left|\frac{\partial\vec{r}}{\partial q_i}\right|
$$

直角座標系是最簡單的檢查：$\vec{r} = x_1\vec{e}_1 + x_2\vec{e}_2 + x_3\vec{e}_3$，所以 $\frac{\partial\vec{r}}{\partial x_i} = \vec{e}_i$，三個 $h_i$ 都是 1。（這個檢查不是逐字稿內容，是依上面的定義直接算出來的。）

---

## 4. 能成為座標系的充要條件

[▶ 32:37](https://youtu.be/cLHt_k0Y3l4?t=1957)

$q_1, q_2, q_3$ 是我們自己選的，選得不好就不能當座標系。黑板上的條件是：

> **$\left(q_1, q_2, q_3\right)$ 能成為三維空間中之座標系的充要條件**：
> $$
> \frac{\partial\vec{r}}{\partial q_1}, \qquad \frac{\partial\vec{r}}{\partial q_2}, \qquad \frac{\partial\vec{r}}{\partial q_3}
> $$
> 三個向量在空間中**任意點上**均為線性獨立。

老師把「為什麼」留給學生回去想，本集沒有證明。

> 以下**不是逐字稿內容**，是依本集第 1、2、5 節推論的：三個向量線性獨立，等於它們不共平面，也等於三重積不為零：
> $$
> \left[\frac{\partial\vec{r}}{\partial q_1}\;\frac{\partial\vec{r}}{\partial q_2}\;\frac{\partial\vec{r}}{\partial q_3}\right] \ne 0
> $$
> 直覺是：三個座標各動一點點，要能走到四面八方。如果三個方向擠在同一個平面上，就有方向走不到，座標就描述不了那附近的所有點。

---

## 5. 複習：線性獨立、維數與基底

[▶ 36:30](https://youtu.be/cLHt_k0Y3l4?t=2190)

【口頭】老師在電磁學課講過這部分，這裡只簡短複習，但強調「太重要了，要複習得滾瓜爛熟」。

### 5.1 線性獨立的定義

> $N$ 個向量 $\vec{A}_1, \ldots, \vec{A}_N$ 為**線性獨立（linearly independent）**，若且唯若
> $$
> c_1\vec{A}_1 + c_2\vec{A}_2 + \cdots + c_N\vec{A}_N = 0
> $$
> 一式之**唯一**解為 $c_1 = c_2 = \cdots = c_N = 0$（零解）。

$N$ 不一定是 3，可以是 1、2、4，也可以非常大，因為也能談抽象的高維空間。

### 5.2 線性相關與唯一這兩個字

[▶ 39:11](https://youtu.be/cLHt_k0Y3l4?t=2351)

不是線性獨立，就是**線性相關（linearly dependent）**。

定義裡最關鍵的詞是「**唯一**」。把所有 $c_i$ 都設成 0，上式一定成立，所以零解永遠存在。真正的差別是：

| | 零解存在嗎 | 還有別的解嗎 |
|---|---|---|
| 線性獨立 | 存在 | 沒有，零解是唯一解 |
| 線性相關 | 存在 | 有非零解 |

「非零解」是指 $c_1, \ldots, c_N$ 之中**至少有一個不為零**，不必全部不為零。

### 5.3 空間的維數

[▶ 41:45](https://youtu.be/cLHt_k0Y3l4?t=2505)

> 一個空間中，同時最多只能找到 $D$ 個線性獨立的向量，則稱該空間的**維數（dimension）**為 $D$。

例子：我們所在的空間最多同時找到 3 個線性獨立的向量，所以是三維。又例如已知某空間是 8 維，隨便拿 9 個向量，保證線性相關；否則就和維數的定義矛盾。

### 5.4 基底與完備性

[▶ 42:50](https://youtu.be/cLHt_k0Y3l4?t=2570)

> 在 $D$ 維空間中，任意一組 $D$ 個線性獨立的向量，稱為這個空間的一組**基底（basis）**。

**基底的完備性（completeness）**：空間中任何一個向量，一定可以寫成基底的線性組合，而且寫法是唯一的。

> 以下證明**不是逐字稿內容**，是依上面的定義推論的。設基底為 $\vec{A}_1, \ldots, \vec{A}_D$，$\vec{V}$ 是任一向量。
>
> - **寫得出來**：$\vec{V}, \vec{A}_1, \ldots, \vec{A}_D$ 共 $D+1$ 個向量，依維數定義必線性相關，所以有不全為零的係數使 $c_0\vec{V} + c_1\vec{A}_1 + \cdots + c_D\vec{A}_D = 0$。若 $c_0 = 0$，則其餘係數不全為零，和基底線性獨立矛盾。所以 $c_0 \ne 0$，兩邊除以 $c_0$ 就把 $\vec{V}$ 寫成線性組合。
> - **寫法唯一**：若 $\vec{V} = \sum_i a_i\vec{A}_i = \sum_i b_i\vec{A}_i$，相減得 $\sum_i\left(a_i - b_i\right)\vec{A}_i = 0$。基底線性獨立，所以每個 $a_i = b_i$。

---

## 6. 一頁速查表

| 概念 / 主題 | 核心公式或結論 | 關鍵推導 / 物理意義 |
|---|---|---|
| 三重積 | $\left[\vec{A}\,\vec{B}\,\vec{C}\right] \equiv \vec{A}\cdot\vec{B}\times\vec{C}$ | 代入分量就是以 $\vec{A},\vec{B},\vec{C}$ 為三列的行列式 |
| 循環不變 | $\left[\vec{A}\,\vec{B}\,\vec{C}\right] = \left[\vec{B}\,\vec{C}\,\vec{A}\right] = \left[\vec{C}\,\vec{A}\,\vec{B}\right]$ | 循環等於兩列交換兩次，負號抵消 |
| 反循環 | $\left[\vec{A}\,\vec{B}\,\vec{C}\right] = -\left[\vec{A}\,\vec{C}\,\vec{B}\right]$ | 外積顛倒順序出負號 |
| 點叉互換 | $\vec{A}\cdot\vec{B}\times\vec{C} = \vec{A}\times\vec{B}\cdot\vec{C}$ | 循環一次，再用內積可交換 |
| 幾何意義 | $\lvert\left[\vec{A}\,\vec{B}\,\vec{C}\right]\rvert$ = 平行六面體體積 | 底面積 $\lvert\vec{B}\times\vec{C}\rvert$ 乘高 $\lvert\vec{A}\rvert\sin\alpha$ |
| $q_1$ 軸方向 | $\frac{\partial\vec{r}}{\partial q_1}$（固定 $q_2, q_3$） | 沿 $q_1$ 軸走只有 $q_1$ 在變 |
| 度規 | $h_i = \lvert\frac{\partial\vec{r}}{\partial q_i}\rvert$，$\frac{\partial\vec{r}}{\partial q_i} = h_i\vec{e}_{q_i}$ | 把偏微分向量拆成長度乘單位向量 |
| 座標系充要條件 | 三個 $\frac{\partial\vec{r}}{\partial q_i}$ 在任意點線性獨立 | 三個方向不能擠在同一平面 |
| 線性獨立 | $\sum_i c_i\vec{A}_i = 0$ 只有零解 | 關鍵是「唯一」；零解本來就一定存在 |
| 維數 | 最多同時有 $D$ 個線性獨立向量 | $D+1$ 個向量必線性相關 |
| 基底 | $D$ 維空間中 $D$ 個線性獨立向量 | 任何向量都能唯一寫成基底的線性組合 |

---

## 7. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 度規 $h_i$ 與單位向量 $\vec{e}_{q_i}$ | 第 05 集（2-1）：一般正交座標系 |
| 三重積等於體積 | 【口頭】老師預告：曲線正交座標系的體積元 |
| 座標軸方向由 $\frac{\partial\vec{r}}{\partial q_i}$ 決定 | 第 06 集（2-2）：平面極座標 |
| 行列式與循環、反循環的正負號 | 第 07 集（2-3）：$\varepsilon_{ijk}$ 符號 |

---

## 附：本集一句話總結

> **三重積就是行列式，也就是（帶正負號的）平行六面體體積；而一般座標系的軸方向由 $\frac{\partial\vec{r}}{\partial q_i} = h_i\,\vec{e}_{q_i}$ 給出，三個變數能當座標系，若且唯若這三個向量在每一點都線性獨立。**

---

*筆記依據林立教授「理論力學（一）」1-3 錄影逐字稿（whisper large-v3-turbo，44:50）、黑板影格與 `Thornton & Marion`（5th ed.）§1.12 整理。*
