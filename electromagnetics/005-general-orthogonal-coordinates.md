---
course: 電磁學（一）（中興大學物理系）
episode: 5
lecture: 電磁學（一）2-2 數學工具（三維空間一般正交座標系）
date: 2020-09-15（YouTube 上傳日）
video: https://youtu.be/ALOo42Q4AIg
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §1.4.1（pp. 38–42）與 Appendix A §A.2（pp. 575–576）（PDF pp. 57–61, 594–595）
---

# 第 5 集 · 電磁學（一）2-2：一般正交座標系、線面體積元與球座標（看圖法） [▶ 影片](https://youtu.be/ALOo42Q4AIg)

← 上一集：[004（三維空間一般座標系）](004-general-curvilinear-coordinates-and-scale-factors.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[006（三維空間正交座標系續）](006-spherical-algebraic-method-cylindrical-and-jacobian.md) →

> **課程**：電磁學（一）（Electromagnetism I），國立中興大學物理學系 — 第 5 集
> **講者**：中興大學物理系教授（姓名見第 1 集待確認）
> **來源**：YouTube 錄影逐字稿（50:36，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §1.4.1（pp. 38–42）與 Appendix A §A.2（pp. 575–576）
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【Q&A】` 學生主動提問與回答
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「度規（scale factor）」常聽成「度歸／度位」，「正交座標系」聽成「證交／正教／正招座標系」，「球座標系／圓柱座標系」聽成「求／援助坐標系」，「線段元／面積元／體積元」聽成「線段源／線段圓／面積圓／面積遠／體積圓」，「法線方向」聽成「發現方向／髮線方向」，「純量場」聽成「存量場／重量」，「常向量」聽成「長相量／長相兩」，「歸一正交」聽成「皈依正教／皈依證交」，「$\vec{e}_{q_1}, \vec{e}_{q_2}, \vec{e}_{q_3}$」聽成「EQ1 / EQE / EQD」，「$d\vec{r}^{\left(1\right)}$」聽成「d 2 1 / DRE / DR1」，「$d\vec{A}^{\left(1\right)}, d\vec{A}^{\left(3\right)}$」聽成「DAE / 比A3」，「$dV$」聽成「devolume」，「取絕對值」聽成「取決對峙」，「$\theta, \phi$」聽成「F 角度／C／P／非」，「$\sin\theta$」聽成「3 Theta / 3 P 法」，「徑向」聽成「鏡像」，「子午線」聽成「子五線」，「經度」聽成「精度」。板書安靜書寫空檔（`09:30–10:30`、`15:36–16:06`、`23:49–25:19`、`33:54–34:54`、`40:11–42:41`）的字幕組文字為 whisper 靜音幻覺，正文一律略過。

> 這一集把上一集的「三維空間一般座標系」進一步收斂為電磁學最常使用的**三維空間一般正交座標系（general orthogonal curvilinear coordinates）**：先回應下課提問重申度規 $h_i$ 作為**純量場**的意義，列出一般正交右手座標系的充要條件；接著從最原始的**線段元 $d\vec{r}$**出發，利用外積與純量三重積逐步建立**面積元 $d\vec{A}^{\left(i\right)}$** 與**體積元 $dV$**（說明右手性為何能省去絕對值）；最後落地到兩個實例——**直角座標系**（驗證 $h_x = h_y = h_z = 1$ 與常向量單位基底），以及用**幾何看圖法**逐一求出**球座標系**的度規 $h_r = 1,\ h_\theta = r,\ h_\phi = r\sin\theta$。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 開場複習：度規 $h_1$ 的幾何意義與純量場本質](#1-開場複習度規-h_1-的幾何意義與純量場本質)
- [2. 三維空間一般正交座標系與右手性充要條件](#2-三維空間一般正交座標系與右手性充要條件)
- [3. 一般正交座標系中的線段元、面積元與體積元](#3-一般正交座標系中的線段元面積元與體積元)
  - [3.1 線段元（Line Element）$d\vec{r}$](#31-線段元line-elementdvecr)
  - [3.2 面積元（Area Element）$d\vec{A}^{\left(1\right)}, d\vec{A}^{\left(2\right)}, d\vec{A}^{\left(3\right)}$](#32-面積元area-elementdveca-1-dveca-2-dveca-3)
  - [3.3 體積元（Volume Element）$dV$ 與右手性的角色](#33-體積元volume-elementdv-與右手性的角色)
- [4. 實例一：三維直角座標系（Cartesian Coordinates）](#4-實例一三維直角座標系cartesian-coordinates)
- [5. 實例二：三維球座標系（Spherical Coordinates）——看圖法求度規](#5-實例二三維球座標系spherical-coordinates看圖法求度規)
  - [5.1 座標定義與直角座標轉換關係](#51-座標定義與直角座標轉換關係)
  - [5.2 看圖法求三個方向的度規 $h_r, h_\theta, h_\phi$](#52-看圖法求三個方向的度規-h_r-h_theta-h_phi)
- [6. 一頁速查表](#6-一頁速查表)
- [7. 與後續集數的連結](#7-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本（Griffiths 4th Ed.） |
|---|---|---|
| 回應提問：重申度規 $h_1$ 的幾何意義 | [▶ 00:00](https://youtu.be/ALOo42Q4AIg?t=0) | Appendix A §A.2（p. 575） |
| 一般正交座標系與右手性歸一正交基底條件 | [▶ 03:04](https://youtu.be/ALOo42Q4AIg?t=184) | Appendix A §A.2（p. 575） |
| 一般正交座標系的線段元 $d\vec{r}$ | [▶ 10:30](https://youtu.be/ALOo42Q4AIg?t=630) | Appendix A Eq. A.1（p. 575） |
| 一般正交座標系的面積元 $d\vec{A}^{\left(1\right)}, d\vec{A}^{\left(2\right)}, d\vec{A}^{\left(3\right)}$ | [▶ 13:36](https://youtu.be/ALOo42Q4AIg?t=816) | §1.4.1–1.4.2 面積元公式對照（pp. 40, 44） |
| 一般正交座標系的體積元 $dV$ 與右手性 | [▶ 25:19](https://youtu.be/ALOo42Q4AIg?t=1519) | §1.4.1–1.4.2 體積元對照（pp. 40, 44） |
| 實例一：三維直角座標系（度規與常單位向量） | [▶ 34:54](https://youtu.be/ALOo42Q4AIg?t=2094) | Appendix A Table A.1（p. 576） |
| 實例二：三維球座標系（看圖法求 $h_r, h_\theta, h_\phi$） | [▶ 39:37](https://youtu.be/ALOo42Q4AIg?t=2377) | §1.4.1（pp. 38–40，Fig. 1.36、Eq. 1.62） |

---

## 1. 開場複習：度規 $h_1$ 的幾何意義與純量場本質

[▶ 00:00](https://youtu.be/ALOo42Q4AIg?t=0)

【Q&A】下課時仍有同學詢問第一個座標方向上的**度規（scale factor / metric factor）** $h_1$ 的物理與幾何意義，老師於開場重新用圖強調一次：

- 想像在空間某點 $\left(q_1, q_2, q_3\right)$ 出發，固定 $q_2, q_3$ 不變，只讓 $q_1$ 增加無窮小量 $dq_1$（$q_1 \to q_1 + dq_1$），走到一個無限靠近原點的新點。
- 這兩個無限靠近的點連成的無窮小位移向量，記作 **$d\vec{r}^{\left(1\right)}$**（右上角標 `1` 代表沿第一個座標方向移動）。
- **$h_1$ 的定義**：$d\vec{r}^{\left(1\right)}$ 的實際空間長度未必剛好等於座標變化量 $dq_1$（例如若 $q_i$ 是角度，連因次都不是長度），而是差一個正實數比例因子：
  $$
  \left|d\vec{r}^{\left(1\right)}\right| = h_1\, dq_1 \qquad \left(h_1 > 0\right)
  $$
  同理，三個座標方向的無窮小位移向量分別寫作：
  $$
  d\vec{r}^{\left(1\right)} = h_1\, dq_1\, \vec{e}_{q_1},\qquad d\vec{r}^{\left(2\right)} = h_2\, dq_2\, \vec{e}_{q_2},\qquad d\vec{r}^{\left(3\right)} = h_3\, dq_3\, \vec{e}_{q_3}
  $$
- **核心觀念**（[▶ 02:34](https://youtu.be/ALOo42Q4AIg?t=154)）：$h_1, h_2, h_3$ 不但未必等於 $1$，而且在空間中不同位置通常會改變，因此**度規是純量場（scalar fields）** $h_i = h_i\left(q_1, q_2, q_3\right)$，而不是單純的常數。

> 【課本補充】Griffiths Appendix A §A.2（p. 575，Eq. A.1）將廣義座標寫作 $\left(u, v, w\right)$，將三個度規記作 $\left(f, g, h\right)$，並把線段元寫成 $d\mathbf{l} = f\,du\,\hat{u} + g\,dv\,\hat{v} + h\,dw\,\hat{w}$。本課程統一記作 $\left(q_1, q_2, q_3\right)$ 與 $\left(h_1, h_2, h_3\right)$。

---

## 2. 三維空間一般正交座標系與右手性充要條件

[▶ 03:04](https://youtu.be/ALOo42Q4AIg?t=184)

從本節開始，我們將討論範圍聚焦在電磁學最常用的**三維空間一般正交座標系（general orthogonal coordinate systems）**。「一般」代表不限於直角座標系，除了直角座標系外，還包含**球座標系（spherical coordinates）**、**圓柱座標系（cylindrical coordinates）**，以及其他如雙曲線座標系等（本課重點講直角、球、圓柱三種）。

### 充要條件（[▶ 04:38](https://youtu.be/ALOo42Q4AIg?t=278)）

一組座標 $\left(q_1, q_2, q_3\right)$ 要成為合法的三維一般正交座標系，在空間每一點必須滿足：

1. **三方向位移皆非零**：$h_1 \neq 0,\ h_2 \neq 0,\ h_3 \neq 0$。
   - 理由：若某個 $h_i = 0$，對應位移變成零向量 $\vec{0}$；由第 1 集習題可知，含零向量的向量組必線性相關，無法構成三維空間的基底。
2. **三方向單位向量兩兩正交**：因為長度已被抽出到 $h_1, h_2, h_3$ 中，$\vec{e}_{q_1}, \vec{e}_{q_2}, \vec{e}_{q_3}$ 天然是長度為 $1$ 的單位向量；再加上正交條件即成為**歸一正交基底**：
   $$
   \vec{e}_{q_i} \cdot \vec{e}_{q_j} = \delta_{ij} \qquad \left(i, j \in \{1, 2, 3\}\right)
   $$
3. **右手性慣例（Right-Handed Convention）**（[▶ 06:10](https://youtu.be/ALOo42Q4AIg?t=370)）：
   - 習慣上要求 $\left(1, 2, 3\right)$ 順序遵守右手定則：
     $$
     \vec{e}_{q_1} \times \vec{e}_{q_2} = \vec{e}_{q_3}
     $$
   - 呼應第 2 集的純代數習題：一旦三個單位向量滿足上式，無須畫圖即可純代數推出其餘兩個循環關係：
     $$
     \vec{e}_{q_2} \times \vec{e}_{q_3} = \vec{e}_{q_1}, \qquad \vec{e}_{q_3} \times \vec{e}_{q_1} = \vec{e}_{q_2}
     $$

老師重申（[▶ 07:42](https://youtu.be/ALOo42Q4AIg?t=462)）：基底在定義上並不要求正交歸一，我們之所以選用**右手歸一正交基底** $\left\{\vec{e}_{q_1}, \vec{e}_{q_2}, \vec{e}_{q_3}\right\}$，完全是為了讓電磁學中的向量運算、面積元與體積元極為簡便。

---

## 3. 一般正交座標系中的線段元、面積元與體積元

[▶ 10:30](https://youtu.be/ALOo42Q4AIg?t=630)

這三個微元構成嚴謹的建構階層（[▶ 26:25](https://youtu.be/ALOo42Q4AIg?t=1585)）：**最原始的材料是三個正交方向上的線段元** $d\vec{r}^{\left(1\right)}, d\vec{r}^{\left(2\right)}, d\vec{r}^{\left(3\right)}$；任意兩個線段元外積出**面積元**；面積元作為底面再與第三個線段元取純量三重積，即得**體積元**。

### 3.1 線段元（Line Element）$d\vec{r}$

[▶ 11:02](https://youtu.be/ALOo42Q4AIg?t=662)

- **用途**：做向量場沿曲線的**線積分（line integral）**時，將曲線無限細分後，相鄰兩點間的無窮小位移向量就是線段元 $d\vec{r}$。
- **表達式**：由多變數全微分與 $h_i$ 的定義直接寫出：
  $$
  d\vec{r} = \frac{\partial \vec{r}}{\partial q_1}\,dq_1 + \frac{\partial \vec{r}}{\partial q_2}\,dq_2 + \frac{\partial \vec{r}}{\partial q_3}\,dq_3 = d\vec{r}^{\left(1\right)} + d\vec{r}^{\left(2\right)} + d\vec{r}^{\left(3\right)} = h_1\,dq_1\,\vec{e}_{q_1} + h_2\,dq_2\,\vec{e}_{q_2} + h_3\,dq_3\,\vec{e}_{q_3}
  $$
- **備註**（[▶ 12:35](https://youtu.be/ALOo42Q4AIg?t=755)）：
  1. 此線段元展開式其實**並未用到正交條件**，在一般（非正交）座標系中也同樣成立。
  2. 呼應第 3 集觀念：$d\vec{r}$ 在建立座標系之前就已獨立存在，建立座標系只是幫它寫出方便計算的展開式。

### 3.2 面積元（Area Element）$d\vec{A}^{\left(1\right)}, d\vec{A}^{\left(2\right)}, d\vec{A}^{\left(3\right)}$

[▶ 13:36](https://youtu.be/ALOo42Q4AIg?t=816)

- **用途與方向性**：日後寫高斯定律等定理時要做電場的**面積分（surface integral）**，須將曲面虛擬分割為無窮多塊無窮小的面積元。由於面積分需要看通量穿越方向，**面積元是一個向量**（不是純量）：
  - 大小 $=$ 該無窮小面塊的面積；
  - 方向 $=$ 垂直於該面的**法線方向（normal direction）**。

考慮三類分別平躺在座標面上的面積元（右上角數字標示其法線所沿的座標軸）：

1. **以 $d\vec{A}^{\left(3\right)}$ 為例**（[▶ 18:08](https://youtu.be/ALOo42Q4AIg?t=1088)）：
   - 平躺在 $q_1\text{–}q_2$ 座標面內，法線方向沿 $+\vec{e}_{q_3}$。
   - 它的兩條正交邊剛好就是線段元 $d\vec{r}^{\left(1\right)} = h_1\,dq_1\,\vec{e}_{q_1}$ 與 $d\vec{r}^{\left(2\right)} = h_2\,dq_2\,\vec{e}_{q_2}$，因此長乘寬得面積大小 $h_1 h_2\,dq_1\,dq_2$，再乘上法線單位向量 $\vec{e}_{q_3}$。
   - **直接用外積寫出**（[▶ 21:17](https://youtu.be/ALOo42Q4AIg?t=1277)）：與第 3 集算純量平行四邊形面積時須取絕對值不同，這裡**故意不取絕對值**，直接取外積就會**同時得到正確的大小與右手系法線方向**：
     $$
     d\vec{A}^{\left(3\right)} = d\vec{r}^{\left(1\right)} \times d\vec{r}^{\left(2\right)} = h_1 h_2\, dq_1\, dq_2\, \left(\vec{e}_{q_1} \times \vec{e}_{q_2}\right) = h_1 h_2\, dq_1\, dq_2\, \vec{e}_{q_3}
     $$

2. **依右手性循環排列類推另兩個面積元**（[▶ 22:49](https://youtu.be/ALOo42Q4AIg?t=1369)）：
   - 平躺在 $q_2\text{–}q_3$ 面、法線沿 $+\vec{e}_{q_1}$：
     $$
     d\vec{A}^{\left(1\right)} = d\vec{r}^{\left(2\right)} \times d\vec{r}^{\left(3\right)} = h_2 h_3\, dq_2\, dq_3\, \vec{e}_{q_1}
     $$
   - 平躺在 $q_3\text{–}q_1$ 面、法線沿 $+\vec{e}_{q_2}$：
     $$
     d\vec{A}^{\left(2\right)} = d\vec{r}^{\left(3\right)} \times d\vec{r}^{\left(1\right)} = h_3 h_1\, dq_3\, dq_1\, \vec{e}_{q_2}
     $$

> 【Q&A】[▶ 32:26](https://youtu.be/ALOo42Q4AIg?t=1946) 同學發問指出黑板圖中畫的 $+q_2$ 法線箭頭方向畫反了（畫成 $-q_2$ 方向），老師確認後笑稱「我是故意測驗你們有沒有專心聽講」，隨即改正為 $+q_2$ 方向。

### 3.3 體積元（Volume Element）$dV$ 與右手性的角色

[▶ 25:19](https://youtu.be/ALOo42Q4AIg?t=1519)

- **性質**：體積元是**正純量**（無方向性，且必須大於零）。
- **推導**（[▶ 28:37](https://youtu.be/ALOo42Q4AIg?t=1717)）：三個線段元 $d\vec{r}^{\left(1\right)}, d\vec{r}^{\left(2\right)}, d\vec{r}^{\left(3\right)}$ 撐開一個無窮小的平行六面體（正交系中即無窮小長方體）。由第 2、3 集的純量三重積幾何意義，其體積為：
  $$
  dV = \left|\left[d\vec{r}^{\left(1\right)}\, d\vec{r}^{\left(2\right)}\, d\vec{r}^{\left(3\right)}\right]\right| = \left|d\vec{r}^{\left(1\right)} \cdot \left(d\vec{r}^{\left(2\right)} \times d\vec{r}^{\left(3\right)}\right)\right| = \left|d\vec{r}^{\left(1\right)} \cdot d\vec{A}^{\left(1\right)}\right|
  $$
  代入各線段元表達式：
  $$
  dV = h_1 h_2 h_3\, dq_1\, dq_2\, dq_3 \left|\vec{e}_{q_1} \cdot \left(\vec{e}_{q_2} \times \vec{e}_{q_3}\right)\right|
  $$
- **為何可以大膽拿掉絕對值？**（[▶ 30:16](https://youtu.be/ALOo42Q4AIg?t=1816)）：
  - 原則上為保證體積為正數，三重積**本來一定要加絕對值**。
  - 但因為我們一開始就約定採用**右手性**正交座標系，$\vec{e}_{q_2} \times \vec{e}_{q_3} = +\vec{e}_{q_1}$，故三重積 $\vec{e}_{q_1} \cdot \left(\vec{e}_{q_2} \times \vec{e}_{q_3}\right) = +1 > 0$（若是左手系則會算出 $-1$，那就非保留絕對值不可！）。
  - 因此在右手正交座標系下，體積元簡潔地寫為：
    $$
    dV = h_1 h_2 h_3\, dq_1\, dq_2\, dq_3
    $$
    （【課本補充】Griffiths 為了避免與電位 $V$ 混淆，全書統一以 $d\tau$ 表示體積元。）

---

## 4. 實例一：三維直角座標系（Cartesian Coordinates）

[▶ 34:54](https://youtu.be/ALOo42Q4AIg?t=2094)

最簡單、最直觀的正交座標系：
- **座標**：$\left(q_1, q_2, q_3\right) = \left(x, y, z\right)$，有時亦寫作 $\left(x_1, x_2, x_3\right)$。
- **度規**：
  $$
  h_x = h_y = h_z = 1
  $$
  - **觀念強調**（[▶ 35:25](https://youtu.be/ALOo42Q4AIg?t=2125)）：就觀念而言，$h_x, h_y, h_z$ 先天上仍然是**純量場**（$x, y, z$ 的函數），只不過它們剛好是處處等於 $1$ 的**常純量場（常數函數）**。
  - **依定義驗證 $h_x = 1$**（[▶ 38:36](https://youtu.be/ALOo42Q4AIg?t=2316)）：固定 $y, z$，讓 $x \to x + dx$，沿 $x$ 軸走出的實際長度剛好就是 $1 \cdot dx$，故依 $\left|d\vec{r}^{\left(x\right)}\right| = h_x\, dx$ 立刻確認 $h_x = 1$（$h_y, h_z$ 同理）。
- **單位向量**：$\vec{e}_{q_1} = \vec{e}_x$（或 $\vec{e}_1$）、$\vec{e}_{q_2} = \vec{e}_y$（或 $\vec{e}_2$）、$\vec{e}_{q_3} = \vec{e}_z$（或 $\vec{e}_3$）。
  - 它們全是**常向量（constant vectors）**——在空間中每一點長度都是 $1$ 且方向完全固定，因此對任何座標的偏微分皆為零向量：
    $$
    \frac{\partial \vec{e}_x}{\partial x} = \frac{\partial \vec{e}_x}{\partial y} = \frac{\partial \vec{e}_x}{\partial z} = \vec{0}, \qquad \text{（對 }\vec{e}_y, \vec{e}_z\text{ 亦然）}
    $$
    （老師強調這是直角座標系獨有的極大便利；到了球、圓柱座標系，單位向量方向會隨空間點改變，偏微分就不再是零！）

> 【Q&A】[▶ 37:27](https://youtu.be/ALOo42Q4AIg?t=2247) 同學反映黑板上 $\vec{e}_x, \vec{e}_y, \vec{e}_z$ 的右下角標字太小看不清楚，老師將角標改寫得更大些。

---

## 5. 實例二：三維球座標系（Spherical Coordinates）——看圖法求度規

[▶ 39:37](https://youtu.be/ALOo42Q4AIg?t=2377)

### 5.1 座標定義與直角座標轉換關係

[▶ 43:11](https://youtu.be/ALOo42Q4AIg?t=2591)

老師指出，我們是從最樸素的三維直角座標系出發，來定義三維球座標系 $\left(q_1, q_2, q_3\right) = \left(r, \theta, \phi\right)$：
- $q_1 = r$：空間點到原點的距離（無方向）；
- $q_2 = \theta$：第一個方位角（極角，類比地球緯度，自 $+z$ 軸／北極向下量起）；
- $q_3 = \phi$：第二個方位角（方位角，類比地球經度，在赤道 $xy$ 平面內自 $+x$ 軸量起）。

**正反轉換關係**（與 Griffiths §1.4.1 Eq. 1.62 一致）：
- 由直角座標定義球座標：
  $$
  r = \sqrt{x^2 + y^2 + z^2}, \qquad \theta = \arccos\left(\frac{z}{\sqrt{x^2 + y^2 + z^2}}\right), \qquad \phi = \arctan\left(\frac{y}{x}\right)
  $$
- 反解出直角座標（以球座標表示）：
  $$
  x = r\sin\theta\cos\phi, \qquad y = r\sin\theta\sin\phi, \qquad z = r\cos\theta
  $$

### 5.2 看圖法求三個方向的度規 $h_r, h_\theta, h_\phi$

[▶ 44:48](https://youtu.be/ALOo42Q4AIg?t=2688)

本集先用**看圖法（幾何法）**逐一求三個方向的度規與單位向量方向（下集再教嚴謹的**代數法**）：

1. **第一方向（$r$ 方向：固定 $\theta, \phi$，令 $r \to r + dr$）**（[▶ 45:18](https://youtu.be/ALOo42Q4AIg?t=2718)）：
   - 方向固定沿徑向（radial）向外，對應單位向量記為 $\vec{e}_r$。
   - 由圖直接讀出位移線段長度就是 $dr = 1 \cdot dr$。
   - 比較 $\left|d\vec{r}^{\left(1\right)}\right| = h_r\, dr$，得：
     $$
     h_r = 1
     $$

2. **第二方向（$\theta$ 方向：固定 $r, \phi$，令 $\theta \to \theta + d\theta$）**（[▶ 46:49](https://youtu.be/ALOo42Q4AIg?t=2809)）：
   - 距離 $r$ 不變代表點留在**同一個半徑為 $r$ 的球面上**；經度 $\phi$ 不變代表沿著**同一條子午線**從高緯度往低緯度微幅移動。
   - 位移向量 $d\vec{r}^{\left(2\right)}$ 的方向沿該子午線的**切線方向**，記為 $\vec{e}_\theta$。
   - 移動軌跡是半徑 $r$、圓心角 $d\theta$ 的無窮小圓弧，弧長 $= \text{半徑} \times \text{夾角} = r\, d\theta$。
   - 比較 $\left|d\vec{r}^{\left(2\right)}\right| = h_\theta\, d\theta$，得：
     $$
     h_\theta = r
     $$

3. **第三方向（$\phi$ 方向：固定 $r, \theta$，令 $\phi \to \phi + d\phi$）**（[▶ 49:24](https://youtu.be/ALOo42Q4AIg?t=2964)）：
   - 距離 $r$ 不變且緯度 $\theta$ 不變，點在球面上繞著**平行於赤道（$xy$ 平面）的緯線圓周**移動，方向沿圓周切線 $\vec{e}_\phi$。
   - 該圓周的半徑（點到 $z$ 軸的垂直距離）為 $r\sin\theta$，因此無窮小弧長 $= \left(r\sin\theta\right) d\phi$。
   - 比較 $\left|d\vec{r}^{\left(3\right)}\right| = h_\phi\, d\phi$，得：
     $$
     h_\phi = r\sin\theta
     $$

（老師預告休息五分鐘後，下節課 `006` 改用純代數法重新推導球座標系的度規與單位向量。）

---

## 6. 一頁速查表

### 一般右手正交座標系 $\left(q_1, q_2, q_3\right)$ 通式

| 微元 | 表達式 | 推導關鍵一步 |
|---|---|---|
| **單軸線段元** | $d\vec{r}^{\left(i\right)} = h_i\, dq_i\, \vec{e}_{q_i}$ | 定義度規 $h_i = \left|d\vec{r}^{\left(i\right)}\right| / dq_i > 0$（為純量場） |
| **總線段元** | $d\vec{r} = h_1\,dq_1\,\vec{e}_{q_1} + h_2\,dq_2\,\vec{e}_{q_2} + h_3\,dq_3\,\vec{e}_{q_3}$ | 多變數全微分（未必正交亦成立） |
| **面積元（向量）** | $d\vec{A}^{\left(1\right)} = h_2 h_3\,dq_2\,dq_3\,\vec{e}_{q_1}$<br>$d\vec{A}^{\left(2\right)} = h_3 h_1\,dq_3\,dq_1\,\vec{e}_{q_2}$<br>$d\vec{A}^{\left(3\right)} = h_1 h_2\,dq_1\,dq_2\,\vec{e}_{q_3}$ | 兩正交線段元直接外積（不取絕對值以保留法線方向），並利用右手循環 $\vec{e}_{q_1}\times\vec{e}_{q_2}=\vec{e}_{q_3}$ |
| **體積元（正純量）** | $dV = h_1 h_2 h_3\, dq_1\, dq_2\, dq_3$ | $dV = \left|\left[d\vec{r}^{\left(1\right)}\,d\vec{r}^{\left(2\right)}\,d\vec{r}^{\left(3\right)}\right]\right|$；因右手系 $\left[\vec{e}_{q_1}\,\vec{e}_{q_2}\,\vec{e}_{q_3}\right] = +1$ 故可去絕對值 |

### 常見正交座標系度規對照

| 座標系 | $\left(q_1, q_2, q_3\right)$ | $\left(h_1, h_2, h_3\right)$ | 單位向量偏微分 |
|---|---|---|---|
| **直角座標** | $\left(x, y, z\right)$ | $\left(1,\ 1,\ 1\right)$ | 全為常向量，$\partial \vec{e}_i / \partial x_j = \vec{0}$ |
| **球座標** | $\left(r, \theta, \phi\right)$ | $\left(1,\ r,\ r\sin\theta\right)$ | 方向隨位置改變，偏微分不為零（下集代數法推導） |

---

## 7. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 球座標度規 $h_r=1, h_\theta=r, h_\phi=r\sin\theta$（看圖法） | 第 006 集（2-3 正交座標系續：改用代數法驗證、推導 $\vec{e}_r, \vec{e}_\theta, \vec{e}_\phi$ 與圓柱座標系） |
| 一般正交座標系線段元、面積元、體積元 | 第 007–008 集（一般正交座標系下梯度、散度、旋度的通式推導）、第 009–010 集（向量場積分與高斯／史托克斯定理） |
| 球座標面積元 $r^2\sin\theta\,d\theta\,d\phi\,\vec{e}_r$ 與體積元 $r^2\sin\theta\,dr\,d\theta\,d\phi$ | 靜電學球對稱高斯定律（第 022–024 集）、球座標分離變數與多極展開（第 040–048 集）、輻射場總功率積分（第 142–154 集） |

---

## 附：本集一句話總結

> **在右手歸一正交座標系中，三個度規純量場 $\left(h_1, h_2, h_3\right)$ 與局部單位基底 $\left\{\vec{e}_{q_1}, \vec{e}_{q_2}, \vec{e}_{q_3}\right\}$ 透過線段元、外積與三重積統一決定了所有線、面、體積元，並可用幾何弧長立即讀出球座標的 $\left(1, r, r\sin\theta\right)$。**

---

*筆記依據中興大學物理系「電磁學（一）」2-2 錄影逐字稿（whisper large-v3-turbo，50:36）與課本 Griffiths Introduction to Electrodynamics 4th Ed. §1.4.1、Appendix A §A.2 整理。*
