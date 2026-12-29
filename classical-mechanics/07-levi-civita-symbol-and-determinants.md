---
course: 理論力學（一）（中興大學物理系，林立）
episode: 7
lecture: 2-3（數學工具：$\varepsilon_{ijk}$ 符號）
date: —
video: https://youtu.be/WrTTSWObg78
notes: 課本 `Thornton & Marion` Ch. 1 §§1.4, 1.12 (pp. 7, 25–28)；$N$ 階置換符號 $\varepsilon_{i_1 \cdots i_N}$ 與 $N$ 階行列式定義為課堂補充
---

# 第 7 集 · 2-3：$\varepsilon_{ijk}$ 置換符號、行列式與 $N$ 階推廣 [▶ 影片](https://youtu.be/WrTTSWObg78)

← 上一集：[06](06-plane-polar-coordinates-and-angular-velocity.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[08](08-newtonian-mechanics-overview.md) →

> **課程**：理論力學（一）（Classical Mechanics I），國立中興大學物理系 — 第 7 集
> **講者**：林立教授
> **來源**：YouTube 錄影逐字稿（44:51，whisper large-v3-turbo）＋ 黑板影格核對 ＋ 課本 `Thornton & Marion`（5th ed.）§§1.4, 1.12, pp. 7, 25–28
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「$\varepsilon_{ijk}$」聽成「Yijk／YJK／YIJK／一層ijk」、「Kronecker delta」聽成「Chronica delta」、「方陣」聽成「方針／方正」、「外積」聽成「YG／外機」、「費米子」聽成「廢尼子」、「重排／奇重排／偶重排」聽成「重牌／蟲排／雞重排／G跟O／O或G重排」、「對換」聽成「兌換」、「階乘」聽成「階層」、「恆等式」聽成「橫等式」、「質點」聽成「指點」、「維數」聽成「為數」、「習題」聽成「洗题／細題」。以下正文皆已依黑板影格與課本還原，不再逐處標註。另外 `21:40–22:10`、`30:35–32:04` 為擦黑板與停頓空檔，字幕出現雜訊幻覺，略過。

> 這一集是第一章數學工具的壓軸：先完整定義三指標置換符號（Levi-Civita symbol）$\varepsilon_{ijk}$ 並驗證其「對換任二指標變號」的普適性質；接著示範 $\varepsilon_{ijk}$ 的兩大核心應用——**三階方陣行列式的代數定義**與**三維向量外積的分量表達式**（並點出外積只在三維空間才能定義，而行列式則適用任意維度）；隨後以「為何高中畫斜線法在四階方陣會失敗」為動機，將 $\varepsilon$ 符號正式推廣至 $N$ 個指標 $\varepsilon_{i_1 i_2 \cdots i_N}$、講解**偶重排與奇重排**的判定與 $N$ 階行列式的嚴格定義；最後複習 Kronecker delta $\delta_{ij}$ 並留出三個 $\varepsilon_{ijk}$ 恆等式練習與本章課本習題。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 三指標符號 $\varepsilon_{ijk}$ 的定義與對換性質](#1-三指標符號-varepsilon_ijk-的定義與對換性質)
  - [1.1 定義與 27 個取值的分布](#11-定義與-27-個取值的分布)
  - [1.2 性質：對換任意兩個足標必出負號](#12-性質對換任意兩個足標必出負號)
- [2. $\varepsilon_{ijk}$ 的應用：三階行列式與向量外積](#2-varepsilon_ijk-的應用三階行列式與向量外積)
  - [2.1 應用一：三階方陣行列式的正式代數定義](#21-應用一三階方陣行列式的正式代數定義)
  - [2.2 應用二：三維向量外積的分量公式](#22-應用二三維向量外積的分量公式)
  - [2.3 為何行列式比外積更具一般性？](#23-為何行列式比外積更具一般性)
- [3. 為何要推廣到 $N$ 個指標？從四階畫斜線法的失敗談起](#3-為何要推廣到-n-個指標從四階畫斜線法的失敗談起)
- [4. 一般 $N$ 階符號 $\varepsilon_{i_1 i_2 \cdots i_N}$ 與 $N$ 階行列式](#4-一般-n-階符號-varepsilon_i_1-i_2-cdots-i_n-與-n-階行列式)
  - [4.1 重排（置換，Permutation）與奇偶性](#41-重排置換permutation與奇偶性)
  - [4.2 $\varepsilon_{i_1 i_2 \cdots i_N}$ 與 $N$ 階方陣行列式的正式定義](#42-varepsilon_i_1-i_2-cdots-i_n-與-n-階方陣行列式的正式定義)
- [5. Kronecker Delta 複習與 $\varepsilon_{ijk}$ 課堂練習題](#5-kronecker-delta-複習與-varepsilon_ijk-課堂練習題)
- [6. 一頁速查表](#6-一頁速查表)
- [7. 與後續集數的連結](#7-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本（Thornton & Marion 5th ed.） |
|---|---|---|
| $\varepsilon_{ijk}$ 的定義、27 個取值與對換變號性質 | [▶ 00:00](https://youtu.be/WrTTSWObg78?t=0) | §1.12 Eq. (1.67) (p. 25) |
| 應用一：用 $\varepsilon_{ijk}$ 定義三階方陣行列式 | [▶ 07:14](https://youtu.be/WrTTSWObg78?t=434) | 課堂系統補充 |
| 應用二：用 $\varepsilon_{ijk}$ 寫向量外積 $\left(\vec{A}\times\vec{B}\right)_i$ | [▶ 12:50](https://youtu.be/WrTTSWObg78?t=770) | §1.12 Eqs. (1.66), (1.68) (p. 25) |
| 四階方陣畫斜線法為何失敗、為何外積僅限三維空間 | [▶ 18:30](https://youtu.be/WrTTSWObg78?t=1110) | 【口頭】推廣動機 |
| 重排（permutation）奇偶性、$\varepsilon_{i_1 \cdots i_N}$ 與 $N$ 階行列式 | [▶ 32:05](https://youtu.be/WrTTSWObg78?t=1925) | 課堂推廣補充 |
| 複習 $\delta_{ij}$、三個 $\varepsilon_{ijk}$ 練習式與第一章習題列表 | [▶ 41:31](https://youtu.be/WrTTSWObg78?t=2491) | §1.4 Eq. (1.14) (p. 7)、Ch. 1 Problems |

---

## 1. 三指標符號 $\varepsilon_{ijk}$ 的定義與對換性質

[▶ 00:00](https://youtu.be/WrTTSWObg78?t=0)

### 1.1 定義與 27 個取值的分布

[▶ 01:00](https://youtu.be/WrTTSWObg78?t=60)

$\varepsilon_{ijk}$ 是一個純數學符號（課本稱 **permutation symbol** 或 **Levi-Civita density**），三個足標 $i, j, k$ 各自可取 $1, 2, 3$，因此依排列組合共有 $3^3 = 27$ 個符號，其定義如下：

$$
\varepsilon_{ijk} \equiv \begin{cases}
+1, & \text{當 } \left(i, j, k\right) = \left(1, 2, 3\right) \text{ 或其循環排列，} \\
-1, & \text{當 } \left(i, j, k\right) = \left(1, 3, 2\right) \text{ 或其循環排列，} \\
0, & \text{其他。}
\end{cases} \qquad \left(i, j, k = 1, 2, 3\right)
$$

展開 27 個取值的完整分布：
- **等於 $+1$（3 個）**：$\varepsilon_{123} = \varepsilon_{231} = \varepsilon_{312} = +1$；
- **等於 $-1$（3 個）**：$\varepsilon_{132} = \varepsilon_{321} = \varepsilon_{213} = -1$；
- **等於 $0$（其餘 21 個）**：只要 $i, j, k$ 中有**任兩個（或三個）足標取值相同**，一律為 $0$，例如 $\varepsilon_{111} = \varepsilon_{112} = \varepsilon_{121} = \cdots = \varepsilon_{332} = \varepsilon_{333} = 0$。

換言之，只有當 $i, j, k$ **兩兩不相等**時 $\varepsilon_{ijk}$ 才不為零——符合條件的共有 $3! = 6$ 個，其中一半為 $+1$、一半為 $-1$。

### 1.2 性質：對換任意兩個足標必出負號

[▶ 04:06](https://youtu.be/WrTTSWObg78?t=246)

由上述定義直接檢驗可得核心反對稱性質：

> **對換 $\varepsilon_{ijk}$ 的任意兩個足標，其值必多出一個負號：**
> $$
> \varepsilon_{jik} = -\varepsilon_{ijk}, \qquad \varepsilon_{ikj} = -\varepsilon_{ijk}, \qquad \varepsilon_{kji} = -\varepsilon_{ijk}
> $$

- **非零情況驗算**：
  - $\left(1, 2, 3\right)$ 對換前二碼 $\to \left(2, 1, 3\right)$：由 $+1$ 變 $-1$；
  - $\left(2, 3, 1\right)$ 對換前、尾碼 $\to \left(1, 3, 2\right)$：由 $+1$ 變 $-1$；
  - $\left(3, 1, 2\right)$ 對換前二碼 $\to \left(1, 3, 2\right)$：由 $+1$ 變 $-1$。
- **為零情況同樣適用**（[▶ 05:06](https://youtu.be/WrTTSWObg78?t=306)）：例如 $\varepsilon_{331} = 0$，對換第 1 與第 3 足標得 $\varepsilon_{133} = 0 = -0$，依然滿足「對換任二足標出負號」！因此這條性質**對全部 27 個 $\varepsilon_{ijk}$ 普遍成立**。

---

## 2. $\varepsilon_{ijk}$ 的應用：三階行列式與向量外積

[▶ 07:14](https://youtu.be/WrTTSWObg78?t=434)

「對換任二指標變號、任二指標相同為零」這兩條性質，立刻讓人聯想到**三階方陣的行列式**（對調任兩列變號、任兩列相同則行列式為零）。老師指出 $\varepsilon_{ijk}$ 至少有三大物理與數學用途（第三個為量子物理中三個全同不可區分費米子系統的波函數，留待大三量子物理，本課先聚焦前兩個）：

### 2.1 應用一：三階方陣行列式的正式代數定義

[▶ 08:21](https://youtu.be/WrTTSWObg78?t=501)

對三階方陣 $A = \left(A_{ij}\right)$，其行列式記為 $\det\!\left(A\right)$ 或 $\left|A\right|$。高中教的是「向右下畫斜線取正號、向左下畫斜線取負號」的記憶法：

$$
\left|A\right| = \begin{vmatrix} A_{11} & A_{12} & A_{13} \\ A_{21} & A_{22} & A_{23} \\ A_{31} & A_{32} & A_{33} \end{vmatrix} = \left(A_{11}A_{22}A_{33} + A_{12}A_{23}A_{31} + A_{13}A_{21}A_{32}\right) - \left(A_{13}A_{22}A_{31} + A_{11}A_{23}A_{32} + A_{12}A_{21}A_{33}\right)
$$

而數學上**三階方陣行列式的正式代數定義**正是透過 $\varepsilon_{ijk}$ 寫出（[▶ 11:17](https://youtu.be/WrTTSWObg78?t=677)）：

$$
\begin{vmatrix} A_{11} & A_{12} & A_{13} \\ A_{21} & A_{22} & A_{23} \\ A_{31} & A_{32} & A_{33} \end{vmatrix} \equiv \sum_{i=1}^3 \sum_{j=1}^3 \sum_{k=1}^3 \varepsilon_{ijk}\,A_{1i} A_{2j} A_{3k}
$$

- 三重求和表面上有 $3^3 = 27$ 項，但因凡有重複足標處 $\varepsilon_{ijk} = 0$，實際存活的正好只有 $3! = 6$ 項：
  - $\varepsilon_{ijk} = +1$ 的 3 項對應三條右下斜線；
  - $\varepsilon_{ijk} = -1$ 的 3 項對應三條左下斜線。
- 老師請同學課後自行逐項展開驗證。

### 2.2 應用二：三維向量外積的分量公式

[▶ 12:50](https://youtu.be/WrTTSWObg78?t=770)

在上一集（2-2）講到瞬時轉動時遇到 $\vec{v} = \vec{\omega} \times \vec{r}$ 這樣的外積。一般地，兩向量 $\vec{A}, \vec{B}$ 的外積 $\vec{A} \times \vec{B}$ 在直角座標系 $\left(1, 2, 3\right)$ 下的第 $1$ 分量為 $A_2 B_3 - A_3 B_2$。

透過填入係數 $\varepsilon_{123} = +1$、$\varepsilon_{132} = -1$，再加上一大堆取值為 $0$ 的 $\varepsilon_{1jk} A_j B_k$ 項（加上 $0$ 不改變原值）：

$$
\begin{aligned}
\left(\vec{A} \times \vec{B}\right)_1 &= A_2 B_3 - A_3 B_2 \\
&= \varepsilon_{123} A_2 B_3 + \varepsilon_{132} A_3 B_2 + \underbrace{\varepsilon_{111} A_1 B_1 + \varepsilon_{121} A_2 B_1 + \varepsilon_{122} A_2 B_2 + \cdots}_{= 0} \\
&= \sum_{j=1}^3 \sum_{k=1}^3 \varepsilon_{1jk} A_j B_k
\end{aligned}
$$

一般化到第 $i$ 個分量（$i = 1, 2, 3$），即得 `Thornton & Marion` §1.12 Eq. (1.66) (p. 25)：

$$
\left(\vec{A} \times \vec{B}\right)_i = \sum_{j=1}^3 \sum_{k=1}^3 \varepsilon_{ijk} A_j B_k, \qquad i = 1, 2, 3
$$

（課堂請同學自行代入 $i = 2$ 核對 $A_3 B_1 - A_1 B_3$、代入 $i = 3$ 核對 $A_1 B_2 - A_2 B_1$。）

### 2.3 為何行列式比外積更具一般性？

[▶ 27:20](https://youtu.be/WrTTSWObg78?t=1640)

【口頭】在理論物理中，為了求解問題方便，我們經常建構肉眼看不見的高維抽象空間（4 維、10 維、甚至統計力學中的 $6 \times 10^{23}$ 維相空間）：

- **向量外積 $\vec{A} \times \vec{B}$ 是一種非常狹窄的運算，只能在三維空間中定義**（在 2 維、4 維、$10^{23}$ 維空間中都無法定義兩個向量的外積）；
- **方陣行列式則適用於任意正整數維度 $N \ge 2$**，因此接下來推廣 $\varepsilon$ 符號的焦點是 $N$ 階行列式。

---

## 3. 為何要推廣到 $N$ 個指標？從四階畫斜線法的失敗談起

[▶ 18:30](https://youtu.be/WrTTSWObg78?t=1110)

若只算三階行列式，高中畫斜線法確實比寫三重求和快；為什麼還要學 $\varepsilon$ 符號的定義？

1. **二階行列式（$N = 2$）**：畫兩條對角斜線恰好各連 2 項，不需轉彎；用兩指標 $\varepsilon_{ij}$（$\varepsilon_{12} = +1, \varepsilon_{21} = -1, \varepsilon_{11} = \varepsilon_{22} = 0$）寫成 $\sum_{i=1}^2 \sum_{j=1}^2 \varepsilon_{ij} A_{1i} A_{2j} = A_{11}A_{22} - A_{12}A_{21}$，剛好吻合。
2. **四階行列式（$N = 4$）畫斜線法直接失敗！**（[▶ 20:19](https://youtu.be/WrTTSWObg78?t=1219)–[▶ 26:19](https://youtu.be/WrTTSWObg78?t=1579)）
   - 若照三階的規則在 $4 \times 4$ 方陣上畫右下 4 條斜線（正）與左下 4 條斜線（負），總共只會湊出 $4 + 4 = 8$ 項！
   - 可是四階行列式依降階展開共有 $4! = 24$ 項，畫斜線法整整漏掉 16 項，答案是錯的（老師請同學用降階法自行驗算）。
   - **結論**：畫斜線的遊戲**只適用於 $2 \times 2$ 與 $3 \times 3$ 方陣**；一旦到了 $N = 4, 5, \dots, 10^{23}$ 階方陣，就必須依靠推廣到 $N$ 個足標的 $\varepsilon$ 符號來給出統一定義。

---

## 4. 一般 $N$ 階符號 $\varepsilon_{i_1 i_2 \cdots i_N}$ 與 $N$ 階行列式

[▶ 32:05](https://youtu.be/WrTTSWObg78?t=1925)

### 4.1 重排（置換，Permutation）與奇偶性

[▶ 33:38](https://youtu.be/WrTTSWObg78?t=2018)

對於 $N \ge 4$，不能再用「循環排列」來區分正負號（因為循環只涵蓋一小部分排列，例如 $N = 4$ 時循環只有 4 種，但全部排列共有 $4! = 24$ 種）。必須改用**重排（permutation，大陸教科書譯為「置換」）的奇偶性**：

- **基準排列**：把 $1, 2, \ldots, N$ 依從小到大順序排成 $\left(1, 2, \ldots, N\right)$，將其重新排列稱為一個**重排**（不重排也算一種廣義重排），總數共有 $N!$ 種。
- **奇重排與偶重排的判定**（[▶ 36:46](https://youtu.be/WrTTSWObg78?t=2206)）：任何一個從 $\left(1, 2, \ldots, N\right)$ 出發的重排，都一定能透過**若干次「兩兩數字對換」**達成。
  - 若所需兩兩對換的次數為**偶數** $\implies$ **偶重排（even permutation）**；
  - 若所需兩兩對換的次數為**奇數** $\implies$ **奇重排（odd permutation）**。
- **黑板示範（以 $N = 4$，基準 $\left(1, 2, 3, 4\right)$ 為例）**：
  - $\left(1, 2, 3, 4\right) \xrightarrow{0\text{ 次對換}} \left(1, 2, 3, 4\right)$：對換 $0$ 次（偶數）$\implies$ 偶重排；
  - $\left(1, 2, 3, 4\right) \xrightarrow{1\text{ 次（}4 \leftrightarrow 1\text{）}} \left(4, 2, 3, 1\right)$：對換 $1$ 次（奇數）$\implies$ 奇重排；
  - $\left(1, 2, 3, 4\right) \xrightarrow{4 \leftrightarrow 1} \left(4, 2, 3, 1\right) \xrightarrow{3 \leftrightarrow 1} \left(4, 2, 1, 3\right)$：對換 $2$ 次（偶數）$\implies$ 偶重排。
- **數量平分**（[▶ 38:57](https://youtu.be/WrTTSWObg78?t=2337)）：因為 $N \ge 2$，故 $N!$ 必為偶數，且在全部 $N!$ 種重排之中，**恰好一半（$N!/2$）為偶重排、一半（$N!/2$）為奇重排**。

### 4.2 $\varepsilon_{i_1 i_2 \cdots i_N}$ 與 $N$ 階方陣行列式的正式定義

[▶ 32:36](https://youtu.be/WrTTSWObg78?t=1956) 與 [▶ 39:28](https://youtu.be/WrTTSWObg78?t=2368)

對任意整數 $N \ge 2$，定義 $N$ 個足標的置換符號 $\varepsilon_{i_1 i_2 \cdots i_N}$（每個足標取值 $1, 2, \ldots, N$）：

$$
\varepsilon_{i_1 i_2 \cdots i_N} \equiv \begin{cases}
+1, & \text{當 } \left(i_1, i_2, \ldots, i_N\right) \text{ 為 } \left(1, 2, \ldots, N\right) \text{ 之偶重排（置換），} \\
-1, & \text{當 } \left(i_1, i_2, \ldots, i_N\right) \text{ 為 } \left(1, 2, \ldots, N\right) \text{ 之奇重排（置換），} \\
0, & \text{其他（任兩足標取值相同）。}
\end{cases}
$$

據此，任意 **$N$ 階方陣行列式的正式定義**為：

$$
\begin{vmatrix}
A_{11} & \cdots & A_{1N} \\
\vdots & \ddots & \vdots \\
A_{N1} & \cdots & A_{NN}
\end{vmatrix}
\equiv \sum_{i_1=1}^N \cdots \sum_{i_N=1}^N \varepsilon_{i_1 i_2 \cdots i_N}\,A_{1 i_1} A_{2 i_2} \cdots A_{N i_N}
$$

展開後共有 $N!$ 個非零項：其中 $N!/2$ 項取正號（偶重排）、$N!/2$ 項取負號（奇重排）。

---

## 5. Kronecker Delta 複習與 $\varepsilon_{ijk}$ 課堂練習題

[▶ 41:31](https://youtu.be/WrTTSWObg78?t=2491)

回到本課程處理的三維現實空間（$N = 3$），老師先複習 **Kronecker delta** $\delta_{ij}$ 的定義（[▶ 42:58](https://youtu.be/WrTTSWObg78?t=2578)；註：老師口頭唸時曾短暫口誤顛倒 $0$ 與 $1$，隨即當場改正，黑板寫法完全正確）：

$$
\delta_{ij} = \begin{cases}
1, & i = j, \\
0, & i \ne j.
\end{cases}
$$

黑板上列出三個讓同學自行計算／驗證的 $\varepsilon_{ijk}$ 求和式（前兩題為老師自出練習，第三題為課本習題）：

1. $\displaystyle \sum_{i=1}^3 \sum_{j=1}^3 \sum_{k=1}^3 \varepsilon_{ijk} = \text{？}$
2. $\displaystyle \sum_{i=1}^3 \sum_{j=1}^3 \sum_{k=1}^3 \varepsilon_{ijk}^2 = \text{？}$
3. $\displaystyle \sum_{i=1}^3 \sum_{j=1}^3 \sum_{k=1}^3 \delta_{ij}\,\varepsilon_{ijk} = 0$

> 以下三題答案與驗證**不是逐字稿內容**，是依本集定義直接推論的：
> 1. 非零的 $6$ 項中 $3$ 個為 $+1$、$3$ 個為 $-1$，正負相消，故 $\sum_{i,j,k} \varepsilon_{ijk} = 3\left(+1\right) + 3\left(-1\right) = 0$。
> 2. 非零的 $6$ 項平方後皆為 $\left(\pm 1\right)^2 = 1$，故 $\sum_{i,j,k} \varepsilon_{ijk}^2 = 6$。
> 3. 只有 $i = j$ 時 $\delta_{ij} = 1$，但當 $i = j$ 時有兩個足標重複，必有 $\varepsilon_{iik} = 0$，因此每一項皆為 $0$，總和為 $0$。

**本集黑板右側勾選之第一章課本習題**（[▶ 44:02](https://youtu.be/WrTTSWObg78?t=2642)）：`Thornton & Marion` Ch. 1 Problems **1.15, 1.20, 1.21, 1.22, 1.26, 1.29**。

> 【課本補充】`Thornton & Marion` §1.12 Eq. (1.78) (p. 28，對應習題 1.22) 另給出極常用的縮併恆等式 $\sum_{k=1}^3 \varepsilon_{ijk}\varepsilon_{lmk} = \delta_{il}\delta_{jm} - \delta_{im}\delta_{jl}$，並用於 Example 1.7 推導 $\left(\vec{A}\times\vec{B}\right)\cdot\left(\vec{C}\times\vec{D}\right)$；本集課堂未展開該式。

---

## 6. 一頁速查表

| 概念 / 公式 | 表達式 | 關鍵推導 / 物理與數學意義 |
|---|---|---|
| 三指標置換符號 $\varepsilon_{ijk}$ | 循環 $\left(123, 231, 312\right) \to +1$；反循環 $\left(132, 321, 213\right) \to -1$；有重複 $\to 0$ | 共 $3^3 = 27$ 個取值，僅 $3! = 6$ 個非零；對換任二足標必變號（含 $0 = -0$） |
| 三階行列式 | $\det\!\left(A\right) \equiv \sum_{i,j,k=1}^3 \varepsilon_{ijk} A_{1i} A_{2j} A_{3k}$ | $6$ 個存活項正好對應高中 $3$ 正 $3$ 負斜線 |
| 三維向量外積分量 | $\left(\vec{A}\times\vec{B}\right)_i = \sum_{j,k=1}^3 \varepsilon_{ijk} A_j B_k$ | 僅適用於三維空間；高維空間無法定義二向量外積 |
| $N$ 階符號 $\varepsilon_{i_1 \cdots i_N}$ | 偶重排 $+1$、奇重排 $-1$、有重複足標 $0$（$N \ge 2$） | 依自 $\left(1,\ldots,N\right)$ 出發的兩兩對換次數奇偶判定；偶奇各占 $N!/2$ |
| $N$ 階行列式 | $\det\!\left(A\right) \equiv \sum_{i_1,\ldots,i_N=1}^N \varepsilon_{i_1\cdots i_N} A_{1i_1}\cdots A_{Ni_N}$ | 畫斜線法在 $N \ge 4$ 失敗（$4\times 4$ 僅得 $8$ 項，缺 $16$ 項），須用本定義 |
| Kronecker delta | $\delta_{ij} = 1$（$i=j$），$0$（$i \ne j$） | 結合反對稱性立得 $\sum_{i,j,k} \delta_{ij}\varepsilon_{ijk} = 0$ |

---

## 7. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 第一章數學工具全數收官（轉動、向量代數、正交座標系、$\varepsilon_{ijk}$） | 第 08 集（3-1）：正式進入第二章牛頓力學概說 |
| $\left(\vec{A}\times\vec{B}\right)_i = \sum_{j,k} \varepsilon_{ijk} A_j B_k$ 與 $\delta_{ij}$ | 理論力學（二）11-2 ~ 14-1：剛體角動量 $\vec{L} = \mathbf{I}\vec{\omega}$ 與轉動慣量張量分量推導 |
| $N$ 階行列式與對稱／反對稱概念 | 第 98 集（16-3 小振幅振盪）簡正頻率久期行列式；以及大三量子物理全同費米子 Slater 行列式波函數 |

---

## 附：本集一句話總結

> **置換符號 $\varepsilon_{ijk}$ 以「對換任二足標變號、足標重複為零」的簡潔規則，統一了三維向量外積與三階行列式；進一步依重排奇偶性推廣為 $\varepsilon_{i_1 \cdots i_N}$，便給出任意 $N$ 階方陣行列式的嚴格代數定義。**

---

*筆記依據林立教授「理論力學（一）」2-3 錄影逐字稿（whisper large-v3-turbo，44:51）、黑板影格與 `Thornton & Marion`（5th ed.）§§1.4, 1.12 整理。*
