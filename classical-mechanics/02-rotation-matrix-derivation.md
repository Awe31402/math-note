---
course: 理論力學（一）（中興大學物理系，林立）
episode: 2
lecture: 1-1.5（數學工具：座標系的轉動，1-1 的後半段）
date: —
video: https://youtu.be/nWZl4m1aZP4
notes: 課本 `Thornton & Marion` Ch. 1 §§1.3–1.6 (pp. 3–13)
---

# 第 2 集 · 1-1.5：轉動前後向量分量的轉換式（正規推導） [▶ 影片](https://youtu.be/nWZl4m1aZP4)

← 上一集：[01 課程總覽與三維直角座標系的轉動](01-course-overview-and-cartesian-rotation.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[03](03-orthogonal-matrix-and-vector-algebra.md) →

> **課程**：理論力學（一）（Classical Mechanics I），國立中興大學物理系 — 第 2 集
> **講者**：林立教授
> **來源**：YouTube 錄影逐字稿（25:16，whisper large-v3-turbo）＋ 黑板影格核對 ＋ 課本 `Thornton & Marion`（5th ed.）§§1.3–1.6, pp. 3–13
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「$\vec{e}_1, \vec{e}_2, \vec{e}_3$」聽成「11、12、13」、「實數」聽成「時數」、「經度」聽成「金度」、「90 度減」聽成「90 度漸」、「$\phi$」聽成「P／PHI」、「推導」聽成「推倒」、「對 $i$ 求和」聽成「對哀求和」、「對 $j$ 求和」聽成「對接求和」、「啞指標」聽成「哑巴／牙齒標」、「基底」聽成「基地」、「對應項」聽成「對應向」、「或」聽成「禍」。以下正文依黑板影格還原，不再逐處標註。

> 第 1-1 集錄到 27 分 30 秒時攝影機當機，這一集是事後補錄的後半段，順序在 1-1 之後、1-2 之前。內容只有一件事：**同一個向量 $\vec{A}$ 在轉動前後的分量有什麼關聯？** 做法是先找出新舊單位向量的關聯，定義九個數 $\lambda_{ij} = \vec{e}_i{}'\cdot\vec{e}_j$，再用求和符號推出 $A_j' = \sum_{i}\lambda_{ji}A_i$，最後改寫成矩陣式。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 複習：要找的是什麼](#1-複習要找的是什麼)
  - [1.1 同一個向量的兩種寫法](#11-同一個向量的兩種寫法)
  - [1.2 轉動有三個自由度](#12-轉動有三個自由度)
- [2. 新舊單位向量的關聯](#2-新舊單位向量的關聯)
  - [2.1 讓 A 等於單位向量](#21-讓-a-等於單位向量)
  - [2.2 定義九個 λ](#22-定義九個-λ)
- [3. 推導分量的轉換式](#3-推導分量的轉換式)
- [4. 改寫成矩陣式](#4-改寫成矩陣式)
- [5. 兩個留給學生的思考題](#5-兩個留給學生的思考題)
- [6. 一頁速查表](#6-一頁速查表)
- [7. 與後續集數的連結](#7-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本（Thornton & Marion 5th ed.） |
|---|---|---|
| 複習與轉動的自由度 | [▶ 01:38](https://youtu.be/nWZl4m1aZP4?t=98) | §1.3 (p. 3) |
| 新舊單位向量的關聯、$\lambda_{ij}$ 的定義 | [▶ 07:22](https://youtu.be/nWZl4m1aZP4?t=442) | §1.3 Eq. (1.3) (p. 3) |
| 用求和符號推導 $A_j' = \sum_i\lambda_{ji}A_i$ | [▶ 15:33](https://youtu.be/nWZl4m1aZP4?t=933) | §1.3 Eq. (1.7) (p. 4) |
| 矩陣式與反過來的式子 | [▶ 20:21](https://youtu.be/nWZl4m1aZP4?t=1221) | §1.5 Eq. (1.18) (p. 9) |
| 思考題：可逆嗎？自由度為什麼是 3？ | [▶ 23:02](https://youtu.be/nWZl4m1aZP4?t=1382) | §1.4 (pp. 7–8)、§1.6 (pp. 12–13) |

---

## 1. 複習：要找的是什麼

[▶ 01:38](https://youtu.be/nWZl4m1aZP4?t=98)

### 1.1 同一個向量的兩種寫法

白色的直角座標系（舊系）任意轉動後，變成黃色的直角座標系（新系，加一撇）。任意一個向量 $\vec{A}$ 在兩個座標系中都能寫成分量式：

$$
\vec{A} = A_1\vec{e}_1 + A_2\vec{e}_2 + A_3\vec{e}_3 = A_1'\vec{e}_1{}' + A_2'\vec{e}_2{}' + A_3'\vec{e}_3{}'
$$

其中 $A_i = \vec{e}_i\cdot\vec{A}$，$A_i' = \vec{e}_i{}'\cdot\vec{A}$（$i = 1, 2, 3$）。把分量代回去：

$$
\vec{A} = \left(\vec{e}_1\cdot\vec{A}\right)\vec{e}_1 + \left(\vec{e}_2\cdot\vec{A}\right)\vec{e}_2 + \left(\vec{e}_3\cdot\vec{A}\right)\vec{e}_3 = \left(\vec{e}_1{}'\cdot\vec{A}\right)\vec{e}_1{}' + \left(\vec{e}_2{}'\cdot\vec{A}\right)\vec{e}_2{}' + \left(\vec{e}_3{}'\cdot\vec{A}\right)\vec{e}_3{}'
$$

中間的等號成立，是因為兩邊是**同一個向量**。老師在黑板上用紅色箭頭標出這些等號：沒有它們，後面全都推不下去。

目標是找出 $\left(A_1, A_2, A_3\right)$ 與 $\left(A_1', A_2', A_3'\right)$ 的關聯。這個關聯**只可能來自**新舊兩個座標系之間的關聯。

### 1.2 轉動有三個自由度

[▶ 04:11](https://youtu.be/nWZl4m1aZP4?t=251)

怎麼轉是我們自己決定的，要給三個實數：

1. **轉軸的方向**：2 個自由度，可以用球座標的兩個角 $\theta$、$\phi$ 標記。
2. **繞轉軸轉多少角度**：1 個自由度。

【口頭】$\theta$、$\phi$ 有很直觀的意義。把地球想成正圓球，原點放在地心，$z$ 軸指向北極，那麼 $\theta$ 就是「90 度減北緯度數」，$\phi$ 就是經度。

既然三個數都能用數學寫下來，兩個座標系的關聯一定也有數學式。

---

## 2. 新舊單位向量的關聯

[▶ 07:22](https://youtu.be/nWZl4m1aZP4?t=442)

### 2.1 讓 A 等於單位向量

關鍵：1.1 的式子對**任意**向量都成立。所以可以讓 $\vec{A}$ 依序等於 $\vec{e}_1$、$\vec{e}_2$、$\vec{e}_3$。

**先套第一個等號（舊系）**。因為 $\vec{e}_i\cdot\vec{e}_j = \delta_{ij}$：

$$
\vec{e}_1 = \left(\vec{e}_1\cdot\vec{e}_1\right)\vec{e}_1 + \left(\vec{e}_2\cdot\vec{e}_1\right)\vec{e}_2 + \left(\vec{e}_3\cdot\vec{e}_1\right)\vec{e}_3 = \vec{e}_1
$$

另外兩式同理，得到 $\vec{e}_2 = \vec{e}_2$、$\vec{e}_3 = \vec{e}_3$。黑板評語：「**正確！但無聊，沒用！**」

**再套第二個等號（新系）**：

$$
\begin{aligned}
\vec{e}_1 &= \left(\vec{e}_1{}'\cdot\vec{e}_1\right)\vec{e}_1{}' + \left(\vec{e}_2{}'\cdot\vec{e}_1\right)\vec{e}_2{}' + \left(\vec{e}_3{}'\cdot\vec{e}_1\right)\vec{e}_3{}' \\
\vec{e}_2 &= \left(\vec{e}_1{}'\cdot\vec{e}_2\right)\vec{e}_1{}' + \left(\vec{e}_2{}'\cdot\vec{e}_2\right)\vec{e}_2{}' + \left(\vec{e}_3{}'\cdot\vec{e}_2\right)\vec{e}_3{}' \\
\vec{e}_3 &= \left(\vec{e}_1{}'\cdot\vec{e}_3\right)\vec{e}_1{}' + \left(\vec{e}_2{}'\cdot\vec{e}_3\right)\vec{e}_2{}' + \left(\vec{e}_3{}'\cdot\vec{e}_3\right)\vec{e}_3{}'
\end{aligned}
$$

這次就有用了。$\vec{e}_1{}'$ 和 $\vec{e}_1$ 的夾角不一定是 0，內積不一定是 1；$\vec{e}_2{}'$ 和 $\vec{e}_1$ 的夾角不一定是 90 度，內積不一定是 0。這三式把每個舊單位向量寫成新單位向量的線性組合，**正是我們要的新舊座標系關聯**。

### 2.2 定義九個 λ

[▶ 12:01](https://youtu.be/nWZl4m1aZP4?t=721)

用求和符號把三式合寫成一式：

$$
\vec{e}_i = \sum_{j=1}^3 \left(\vec{e}_j{}'\cdot\vec{e}_i\right)\vec{e}_j{}' = \sum_{j=1}^3 \lambda_{ji}\,\vec{e}_j{}', \qquad i = 1, 2, 3
$$

其中定義

$$
\lambda_{ij} \equiv \vec{e}_i{}'\cdot\vec{e}_j, \qquad i, j = 1, 2, 3
$$

- **左邊的指標**屬於有一撇的（新系），之後當作方陣的**列**指標。
- **右邊的指標**屬於沒有一撇的（舊系），之後當作方陣的**行**指標。
- 兩個都是單位向量，所以 $\lambda_{ij}$ 就是**兩者夾角的餘弦**，是介於 $-1$ 到 $1$ 的實數。

$\lambda_{ij}$ 共有九個，可以排成一個三階方陣。

> 【課本補充】`Thornton & Marion` §1.3 Eq. (1.3) (p. 3) 直接定義 $\lambda_{ij} \equiv \cos\left(x_i', x_j\right)$，和這裡相同；並稱 $\lambda_{ij}$ 為 $x_i'$ 軸相對於 $x_j$ 軸的方向餘弦，稱整個方陣為轉換矩陣或**旋轉矩陣（rotation matrix）**(p. 4)。

---

## 3. 推導分量的轉換式

[▶ 15:33](https://youtu.be/nWZl4m1aZP4?t=933)

【口頭】這裡用純代數、求和符號的「正規方法」，過程稍微繁瑣，但老師認為這是物理系大學部學生最起碼要有的代數能力。下一集 1-2 會用比較快的方法重推一次。

**Step 1：代入 $\vec{e}_i$ 的展開式。**

$$
\vec{A} = \sum_{i=1}^3 A_i\vec{e}_i = \sum_{i=1}^3 A_i\sum_{j=1}^3\lambda_{ji}\,\vec{e}_j{}'
$$

**Step 2：交換求和順序。** 數的加法、乘法滿足交換律、結合律、分配律，所以兩個有限求和可以對調：

$$
\sum_{i=1}^3 A_i\sum_{j=1}^3\lambda_{ji}\,\vec{e}_j{}' = \sum_{j=1}^3\sum_{i=1}^3 A_i\lambda_{ji}\,\vec{e}_j{}' = \sum_{j=1}^3\left(\sum_{i=1}^3\lambda_{ji}A_i\right)\vec{e}_j{}'
$$

對 $i$ 求和時 $\vec{e}_j{}'$ 與 $i$ 無關，所以可以提到括號外。

**Step 3：把另一邊的指標改名。** $\vec{A}$ 也等於新系的分量式。被求和掉的指標是**啞指標（dummy index）**，改名不影響結果，所以把 $i$ 改成 $j$：

$$
\vec{A} = \sum_{i=1}^3 A_i'\vec{e}_i{}' = \sum_{j=1}^3 A_j'\vec{e}_j{}'
$$

**Step 4：比較係數。** 兩個結果都等於 $\vec{A}$：

$$
\sum_{j=1}^3 A_j'\,\vec{e}_j{}' = \sum_{j=1}^3\left(\sum_{i=1}^3\lambda_{ji}A_i\right)\vec{e}_j{}'
$$

$\vec{e}_1{}', \vec{e}_2{}', \vec{e}_3{}'$ **線性獨立**，所以對應項的係數必須相等：

$$
A_j' = \sum_{i=1}^3\lambda_{ji}A_i, \qquad j = 1, 2, 3
$$

【口頭】這一步真正用到的是線性獨立，正交與否已經不重要。

這就是要找的關聯，而且果然由描述新舊座標系關聯的 $\lambda_{ji}$ 決定。

---

## 4. 改寫成矩陣式

[▶ 20:21](https://youtu.be/nWZl4m1aZP4?t=1221)

$\sum_i\lambda_{ji}A_i$ 是「第 $j$ 列乘上行矩陣」，正是矩陣乘法：

$$
\begin{pmatrix} A_1' \\ A_2' \\ A_3' \end{pmatrix} = \begin{pmatrix} \lambda_{11} & \lambda_{12} & \lambda_{13} \\ \lambda_{21} & \lambda_{22} & \lambda_{23} \\ \lambda_{31} & \lambda_{32} & \lambda_{33} \end{pmatrix} \begin{pmatrix} A_1 \\ A_2 \\ A_3 \end{pmatrix}
$$

等號兩邊同時從左邊乘上逆方陣，就反過來用新分量表示舊分量（[▶ 21:59](https://youtu.be/nWZl4m1aZP4?t=1319)）：

$$
\begin{pmatrix} A_1 \\ A_2 \\ A_3 \end{pmatrix} = \begin{pmatrix} \lambda_{11} & \lambda_{12} & \lambda_{13} \\ \lambda_{21} & \lambda_{22} & \lambda_{23} \\ \lambda_{31} & \lambda_{32} & \lambda_{33} \end{pmatrix}^{-1} \begin{pmatrix} A_1' \\ A_2' \\ A_3' \end{pmatrix}
$$

> 注意：黑板上這一式的左邊原本多寫了一撇，老師在 [▶ 22:32](https://youtu.be/nWZl4m1aZP4?t=1352) 發現並擦掉。以上是改正後的版本。

---

## 5. 兩個留給學生的思考題

[▶ 23:02](https://youtu.be/nWZl4m1aZP4?t=1382)

課堂只提出問題，沒有給答案：

1. **可逆嗎？** 第二個矩陣式要成立，逆方陣必須存在。怎麼知道它存在？
2. **自由度為什麼是 3？** $\lambda$ 有九個數，表面上有 9 個自由度。但它代表三維轉動，真正的自由度應該是 3。怎麼看出來？

> 以下**不是逐字稿內容**，是依課本 §1.4 (pp. 7–8)、§1.6 (pp. 12–13) 與本集的式子推論的。
>
> 把 $\vec{e}_i = \sum_k\lambda_{ki}\,\vec{e}_k{}'$ 代入 $\vec{e}_i\cdot\vec{e}_j = \delta_{ij}$，並用 $\vec{e}_k{}'\cdot\vec{e}_l{}' = \delta_{kl}$：
> $$
> \delta_{ij} = \sum_{k=1}^3\sum_{l=1}^3\lambda_{ki}\lambda_{lj}\,\delta_{kl} = \sum_{k=1}^3\lambda_{ki}\lambda_{kj}
> $$
> 這是課本的正交條件 Eq. (1.15)，寫成矩陣就是 $\lambda^{t}\lambda = 1$。
>
> - **第 1 題**：對 $\lambda^{t}\lambda = 1$ 取行列式，得 $\left(\det\lambda\right)^2 = 1$，所以 $\det\lambda \ne 0$，$\lambda$ 可逆。而且 $\lambda^{-1} = \lambda^{t}$，也就是把列與行對調（課本 Eq. (1.28), p. 13）。
> - **第 2 題**：正交條件對 $i$、$j$ 對稱，所以獨立的式子只有 6 條：$i = j$ 有 3 條，$i \ne j$ 有 3 條。自由度是 $9 - 6 = 3$。

---

## 6. 一頁速查表

| 概念 / 主題 | 核心公式或結論 | 關鍵推導 / 物理意義 |
|---|---|---|
| 出發點 | $\sum_i A_i\vec{e}_i = \vec{A} = \sum_i A_i'\vec{e}_i{}'$ | 同一個向量，兩種寫法 |
| 轉動的自由度 | $2 + 1 = 3$ | 轉軸方向 2 個，轉角 1 個 |
| $\lambda_{ij}$ 的定義 | $\lambda_{ij} \equiv \vec{e}_i{}'\cdot\vec{e}_j$ | 左指標新系、右指標舊系；值是夾角餘弦 |
| 單位向量的關聯 | $\vec{e}_i = \sum_j\lambda_{ji}\,\vec{e}_j{}'$ | 在 $\vec{A}$ 的新系展開式中令 $\vec{A} = \vec{e}_i$ |
| 分量的轉換 | $A_j' = \sum_i\lambda_{ji}A_i$ | 代入、換求和順序、改啞指標，再用線性獨立比係數 |
| 矩陣式 | $A' = \lambda A$ | 左指標是列，右指標是行 |
| 反過來 | $A = \lambda^{-1}A'$ | 需要 $\lambda$ 可逆（課堂留作思考題） |
| 正交條件（課本） | $\lambda^{t}\lambda = 1$，$\lambda^{-1} = \lambda^{t}$ | 6 條獨立限制，自由度 $9 - 6 = 3$ |

---

## 7. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| $A_j' = \sum_i\lambda_{ji}A_i$ 的正規推導 | 第 03 集（1-2）：老師預告用更快的方法重推一次 |
| 線性獨立、比較係數 | [第 04 集](04-triple-product-and-general-coordinates.md) 第 5 節：線性獨立與基底的定義 |
| 轉動的三個自由度 | 第 90–91 集（理論力學(二) 14-2、14-3）：三個歐拉角 |

---

## 附：本集一句話總結

> **新舊座標系的關聯全部裝在九個夾角餘弦 $\lambda_{ij} = \vec{e}_i{}'\cdot\vec{e}_j$ 裡；把它代進「同一個向量、兩種寫法」，再用線性獨立比較係數，就得到 $A_j' = \sum_i\lambda_{ji}A_i$，也就是一個矩陣乘法。**

---

*筆記依據林立教授「理論力學（一）」1-1.5 錄影逐字稿（whisper large-v3-turbo，25:16）、黑板影格與 `Thornton & Marion`（5th ed.）§§1.3–1.6 整理。*
