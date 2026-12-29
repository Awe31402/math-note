---
course: 理論力學（一）（中興大學物理系，林立）
episode: 3
lecture: 1-2（數學工具：向量代數）
date: —
video: https://youtu.be/kNVb_l6K7Vg
notes: 課本 `Thornton & Marion` Ch. 1 §§1.4–1.7, 1.12 (pp. 7–20, 25–28)；向量正交分解與幾何證法為課堂補充
---

# 第 3 集 · 1-2：旋轉矩陣的正交性與向量代數（雙重外積、正交分解、三重積定義） [▶ 影片](https://youtu.be/kNVb_l6K7Vg)

← 上一集：[02](02-rotation-matrix-derivation.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[04](04-triple-product-and-general-coordinates.md) →

> **課程**：理論力學（一）（Classical Mechanics I），國立中興大學物理系 — 第 3 集
> **講者**：林立教授
> **來源**：YouTube 錄影逐字稿（56:16，whisper large-v3-turbo）＋ 黑板影格核對 ＋ 課本 `Thornton & Marion`（5th ed.）§§1.4–1.7, 1.12, pp. 7–20, 25–28
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「轉置」聽成「轉質／轉制／轉值」、「方陣」聽成「方針／方正」、「單位方陣」聽成「單位方針」、「正交方陣」聽成「正教方陣」、「列矩陣」聽成「列舉陣」、「基底」聽成「基地」、「$\vec{e}_1, \vec{e}_2, \vec{e}_3$」聽成「11、12、13／E1、E2、E3」、「$\vec{e}_1{}'\cdot\vec{e}_1$」聽成「11'e1」、「共線」聽成「貢獻」、「恆等式」聽成「橫等式／很等式」、「三重積」聽成「三重機／三重計」、「外積」聽成「外籍／外機」、「內積」聽成「內機」、「鈍角」聽成「頓角」、「若且唯若」聽成「弱且微弱」、「林立老師」聽成「靈力老師」。以下正文皆已依黑板影格與課本還原，不再逐處標註。另外 `06:22–07:20`、`08:50–10:35`、`29:10–30:10`、`34:24–35:45`、`40:20–42:10` 與 `51:50–52:30` 為擦黑板或停頓空檔，字幕出現雜訊幻覺，略過。

> 這一集先收尾「三維直角座標系的轉動」：給出把基底向量塞進列矩陣的非正規捷徑推導，接著透過「兩向量內積與座標系無關」直觀證明轉換矩陣 $\boldsymbol{\lambda}$ 是**正交方陣**（$\boldsymbol{\lambda}^{-1} = \boldsymbol{\lambda}^T$、$\det\boldsymbol{\lambda} = +1$）並提出 $9 - 6 = 3$ 的自由度思考題。後半段正式進入**向量代數**：用純幾何與線性組合（不靠座標分量硬展開）嚴格證明雙重外積恆等式 $\vec{A}\times\left(\vec{B}\times\vec{C}\right) = \left(\vec{A}\cdot\vec{C}\right)\vec{B} - \left(\vec{A}\cdot\vec{B}\right)\vec{C}$，再由此推導任意向量沿指定方向的**正交分解與合成**公式，最後引入**向量三重積** $\left[\vec{A}\,\vec{B}\,\vec{C}\right]$ 的定義與無須加括號的理由。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 座標轉動轉換式的非正規矩陣捷徑](#1-座標轉動轉換式的非正規矩陣捷徑)
- [2. 轉換矩陣的正交性、可逆性與行列式](#2-轉換矩陣的正交性可逆性與行列式)
  - [2.1 內積不變性：看懂正交條件的關鍵訓練](#21-內積不變性看懂正交條件的關鍵訓練)
  - [2.2 驗證對角項為 1、非對角項為 0](#22-驗證對角項為-1非對角項為-0)
  - [2.3 可逆性、行列式值與自由度習題](#23-可逆性行列式值與自由度習題)
- [3. 雙重外積恆等式的巧妙證明](#3-雙重外積恆等式的巧妙證明)
  - [3.1 先排除兩類退化特例](#31-先排除兩類退化特例)
  - [3.2 一般情況三步完證](#32-一般情況三步完證)
- [4. 向量的正交分解與合成](#4-向量的正交分解與合成)
  - [4.1 平行分量與投影量](#41-平行分量與投影量)
  - [4.2 垂直分量的雙重外積推導](#42-垂直分量的雙重外積推導)
  - [4.3 分解與合成的雙向觀點](#43-分解與合成的雙向觀點)
- [5. 三個向量的三重積（定義與基本等式）](#5-三個向量的三重積定義與基本等式)
- [6. 一頁速查表](#6-一頁速查表)
- [7. 與後續集數的連結](#7-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本（Thornton & Marion 5th ed.） |
|---|---|---|
| 座標轉動公式的非正規列矩陣捷徑推導 | [▶ 00:00](https://youtu.be/kNVb_l6K7Vg?t=0) | §1.5 (pp. 9–10)（課堂捷徑法） |
| 證明 $\boldsymbol{\lambda}^T\boldsymbol{\lambda} = \mathbf{I}$（內積不變性觀點） | [▶ 05:45](https://youtu.be/kNVb_l6K7Vg?t=345) | §1.4 Eqs. (1.13)–(1.15) (pp. 7–8)、§1.6 (pp. 12–13) |
| $\det\boldsymbol{\lambda} = \pm 1$（純轉動取 $+1$）與 9 變 3 自由度習題 | [▶ 20:29](https://youtu.be/kNVb_l6K7Vg?t=1229) | §1.7 (pp. 17–20) |
| 雙重外積恆等式 $\vec{A}\times\left(\vec{B}\times\vec{C}\right)$ 幾何證明 | [▶ 27:44](https://youtu.be/kNVb_l6K7Vg?t=1664) | §1.12 Eq. (1.77), (1.82) (pp. 27–28) |
| 向量的正交分解與合成 $\vec{A} = \vec{A}_\parallel + \vec{A}_\perp$ | [▶ 42:14](https://youtu.be/kNVb_l6K7Vg?t=2534) | 課堂補充 |
| 向量三重積 $\left[\vec{A}\,\vec{B}\,\vec{C}\right]$ 定義與無括號說明 | [▶ 52:34](https://youtu.be/kNVb_l6K7Vg?t=3154) | §1.12 Eq. (1.81) (p. 28) |

---

## 1. 座標轉動轉換式的非正規矩陣捷徑

[▶ 00:00](https://youtu.be/kNVb_l6K7Vg?t=0)

上一集（第 02 集）用求和符號正規推導出分量轉換式 $A_j' = \sum_{i=1}^3 \lambda_{ji} A_i$（其中 $\lambda_{ij} \equiv \vec{e}_i{}' \cdot \vec{e}_j$）。本集開場老師先示範一個**更快但不正規**的矩陣寫法：

把同一向量 $\vec{A}$ 在舊系與新系的展開式，借用矩陣乘法形式寫成「$1 \times 3$ 基底列矩陣 × $3 \times 1$ 分量行矩陣」：

$$
\vec{A} = \begin{pmatrix} \vec{e}_1 & \vec{e}_2 & \vec{e}_3 \end{pmatrix} \begin{pmatrix} A_1 \\ A_2 \\ A_3 \end{pmatrix} = \begin{pmatrix} \vec{e}_1{}' & \vec{e}_2{}' & \vec{e}_3{}' \end{pmatrix} \begin{pmatrix} A_1' \\ A_2' \\ A_3' \end{pmatrix}
$$

【口頭】為何說這個推導**不正規**？因為線性代數定義的矩陣元素必須是純量數字，而這裡竟把三個單位向量塞進 $1 \times 3$ 列矩陣中。老師提醒：正規的求和符號推導務必學會，考試若拿這種不正規寫法被其他老師扣分，不能拿「林立老師教的」去申訴。

另一方面，上一集得到的新舊基底關聯 $\vec{e}_i = \sum_{j=1}^3 \lambda_{ji} \vec{e}_j{}'$（注意求和指標 $j$ 在 $\lambda_{ji}$ 的**左邊**），寫成這套矩陣記號正好是：

$$
\begin{pmatrix} \vec{e}_1 & \vec{e}_2 & \vec{e}_3 \end{pmatrix} = \begin{pmatrix} \vec{e}_1{}' & \vec{e}_2{}' & \vec{e}_3{}' \end{pmatrix} \begin{pmatrix} \lambda_{11} & \lambda_{12} & \lambda_{13} \\ \lambda_{21} & \lambda_{22} & \lambda_{23} \\ \lambda_{31} & \lambda_{32} & \lambda_{33} \end{pmatrix}
$$

把上式代入第一個等式左邊（[▶ 03:10](https://youtu.be/kNVb_l6K7Vg?t=190)）：

$$
\begin{pmatrix} \vec{e}_1{}' & \vec{e}_2{}' & \vec{e}_3{}' \end{pmatrix} \begin{pmatrix} \lambda_{11} & \lambda_{12} & \lambda_{13} \\ \lambda_{21} & \lambda_{22} & \lambda_{23} \\ \lambda_{31} & \lambda_{32} & \lambda_{33} \end{pmatrix} \begin{pmatrix} A_1 \\ A_2 \\ A_3 \end{pmatrix} = \begin{pmatrix} \vec{e}_1{}' & \vec{e}_2{}' & \vec{e}_3{}' \end{pmatrix} \begin{pmatrix} A_1' \\ A_2' \\ A_3' \end{pmatrix}
$$

由於 $\left\{\vec{e}_1{}', \vec{e}_2{}', \vec{e}_3{}'\right\}$ 是一組基底（展開係數唯一），比較兩邊右乘的行矩陣，瞬間重得轉換矩陣關係：

$$
\begin{pmatrix} A_1' \\ A_2' \\ A_3' \end{pmatrix} = \begin{pmatrix} \lambda_{11} & \lambda_{12} & \lambda_{13} \\ \lambda_{21} & \lambda_{22} & \lambda_{23} \\ \lambda_{31} & \lambda_{32} & \lambda_{33} \end{pmatrix} \begin{pmatrix} A_1 \\ A_2 \\ A_3 \end{pmatrix}
$$

---

## 2. 轉換矩陣的正交性、可逆性與行列式

[▶ 05:45](https://youtu.be/kNVb_l6K7Vg?t=345)

將上述 $3 \times 3$ 轉換方陣記為 $\boldsymbol{\lambda}$。老師指出：凡受過三維幾何訓練者，都能看出 $\boldsymbol{\lambda}$ 不但可逆，而且**它的逆矩陣就是它的轉置矩陣（transpose）** $\boldsymbol{\lambda}^{-1} = \boldsymbol{\lambda}^T$，即：

$$
\boldsymbol{\lambda}^T \boldsymbol{\lambda} = \mathbf{I} = \begin{pmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{pmatrix}, \qquad \boldsymbol{\lambda}\boldsymbol{\lambda}^T = \mathbf{I}
$$

### 2.1 內積不變性：看懂正交條件的關鍵訓練

[▶ 10:39](https://youtu.be/kNVb_l6K7Vg?t=639)

展開 $\boldsymbol{\lambda}^T \boldsymbol{\lambda} = \mathbf{I}$：

$$
\begin{pmatrix} \lambda_{11} & \lambda_{21} & \lambda_{31} \\ \lambda_{12} & \lambda_{22} & \lambda_{32} \\ \lambda_{13} & \lambda_{23} & \lambda_{33} \end{pmatrix}
\begin{pmatrix} \lambda_{11} & \lambda_{12} & \lambda_{13} \\ \lambda_{21} & \lambda_{22} & \lambda_{23} \\ \lambda_{31} & \lambda_{32} & \lambda_{33} \end{pmatrix}
= \begin{pmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{pmatrix}
$$

把定義 $\lambda_{ij} = \vec{e}_i{}' \cdot \vec{e}_j$（**左指標帶撇、右指標不帶撇**）代回第 $\left(1, 1\right)$ 與第 $\left(1, 2\right)$ 個元素，分別得到：
- 第 $\left(1, 1\right)$ 項：$\lambda_{11}^2 + \lambda_{21}^2 + \lambda_{31}^2 = \left(\vec{e}_1{}' \cdot \vec{e}_1\right)^2 + \left(\vec{e}_2{}' \cdot \vec{e}_1\right)^2 + \left(\vec{e}_3{}' \cdot \vec{e}_1\right)^2$；
- 第 $\left(1, 2\right)$ 項：$\lambda_{11}\lambda_{12} + \lambda_{21}\lambda_{22} + \lambda_{31}\lambda_{32} = \left(\vec{e}_1{}'\cdot\vec{e}_1\right)\left(\vec{e}_1{}'\cdot\vec{e}_2\right) + \left(\vec{e}_2{}'\cdot\vec{e}_1\right)\left(\vec{e}_2{}'\cdot\vec{e}_2\right) + \left(\vec{e}_3{}'\cdot\vec{e}_1\right)\left(\vec{e}_3{}'\cdot\vec{e}_2\right)$。

為什麼這兩長串必然分別等於 $1$ 與 $0$？其實只需最基本的**向量內積觀念**（[▶ 13:44](https://youtu.be/kNVb_l6K7Vg?t=824)）：

對任意兩個向量 $\vec{A}, \vec{B}$，其內積原始定義為 $\left|\vec{A}\right|\left|\vec{B}\right|\cos\theta$（與選哪一組直角座標系無關），因此無論在舊系或新系下展開分量都相等：

$$
\vec{A} \cdot \vec{B} = A_1 B_1 + A_2 B_2 + A_3 B_3 = A_1' B_1' + A_2' B_2' + A_3' B_3'
$$

將 $A_i = \vec{e}_i \cdot \vec{A}$、$A_i' = \vec{e}_i{}' \cdot \vec{A}$（$\vec{B}$ 同理）代入，立即得到極有用的恆等式（[▶ 16:52](https://youtu.be/kNVb_l6K7Vg?t=1012)）：

$$
\vec{A} \cdot \vec{B} = \sum_{i=1}^3 \left(\vec{e}_i \cdot \vec{A}\right)\left(\vec{e}_i \cdot \vec{B}\right) = \sum_{k=1}^3 \left(\vec{e}_k{}' \cdot \vec{A}\right)\left(\vec{e}_k{}' \cdot \vec{B}\right)
$$

### 2.2 驗證對角項為 1、非對角項為 0

[▶ 17:23](https://youtu.be/kNVb_l6K7Vg?t=1043)

把上式當成模板，直接代入特定向量即可秒殺：

1. **驗證第 $\left(1, 1\right)$ 項**：令 $\vec{A} = \vec{e}_1$、$\vec{B} = \vec{e}_1$，則：
   $$
   \left(\vec{e}_1{}' \cdot \vec{e}_1\right)^2 + \left(\vec{e}_2{}' \cdot \vec{e}_1\right)^2 + \left(\vec{e}_3{}' \cdot \vec{e}_1\right)^2 = \vec{e}_1 \cdot \vec{e}_1 = 1
   $$
2. **驗證第 $\left(1, 2\right)$ 項**：令 $\vec{A} = \vec{e}_1$、$\vec{B} = \vec{e}_2$，則：
   $$
   \left(\vec{e}_1{}'\cdot\vec{e}_1\right)\left(\vec{e}_1{}'\cdot\vec{e}_2\right) + \left(\vec{e}_2{}'\cdot\vec{e}_1\right)\left(\vec{e}_2{}'\cdot\vec{e}_2\right) + \left(\vec{e}_3{}'\cdot\vec{e}_1\right)\left(\vec{e}_3{}'\cdot\vec{e}_2\right) = \vec{e}_1 \cdot \vec{e}_2 = 0
   $$

其餘 $7$ 個元素（以及 $\boldsymbol{\lambda}\boldsymbol{\lambda}^T = \mathbf{I}$ 的全部 $9$ 個元素，只需把新舊角色對調）皆可如法炮製，留給同學自行檢驗（[▶ 19:57](https://youtu.be/kNVb_l6K7Vg?t=1197)）。

因此我們證實：由九個 $\lambda_{ij}$ 構成的三階方陣 $\boldsymbol{\lambda}$ 是一個**三階正交方陣（orthogonal matrix）**，滿足 $\boldsymbol{\lambda}^{-1} = \boldsymbol{\lambda}^T$，且反轉換直接寫為：

$$
\begin{pmatrix} A_1 \\ A_2 \\ A_3 \end{pmatrix} = \boldsymbol{\lambda}^{-1} \begin{pmatrix} A_1' \\ A_2' \\ A_3' \end{pmatrix} = \boldsymbol{\lambda}^T \begin{pmatrix} A_1' \\ A_2' \\ A_3' \end{pmatrix}
$$

### 2.3 可逆性、行列式值與自由度習題

[▶ 20:29](https://youtu.be/kNVb_l6K7Vg?t=1229)

1. **行列式（determinant）必為 $\pm 1$**：對 $\boldsymbol{\lambda}\boldsymbol{\lambda}^T = \mathbf{I}$ 兩邊取行列式，利用方陣乘積行列式等於各自行列式乘積、轉置不改變行列式（$\det\boldsymbol{\lambda}^T = \det\boldsymbol{\lambda}$）以及 $\det\mathbf{I} = 1$：
   $$
   \det\!\left(\boldsymbol{\lambda}\boldsymbol{\lambda}^T\right) = \left(\det\boldsymbol{\lambda}\right)\left(\det\boldsymbol{\lambda}^T\right) = \left(\det\boldsymbol{\lambda}\right)^2 = 1 \implies \det\boldsymbol{\lambda} = \pm 1
   $$
   首先這立刻保證 $\det\boldsymbol{\lambda} \ne 0$（必定可逆）。進一步，老師預告：對於連續純轉動，可以證明 $\det\boldsymbol{\lambda}$ 不會是 $-1$，**只可能是 $+1$**（詳細證明留待後續）。
   > 【課本補充】`Thornton & Marion` §1.7 (pp. 17–20) 指出：$\det\boldsymbol{\lambda} = +1$ 對應**真轉動（proper rotation）**，保持右手系；$\det\boldsymbol{\lambda} = -1$ 對應含反演／鏡射的**非真轉動（improper rotation）**，會把右手系變成左手系。
2. **自由度思考題（課後習題）**（[▶ 24:07](https://youtu.be/kNVb_l6K7Vg?t=1447)）：
   - $\boldsymbol{\lambda}$ 是 $3 \times 3$ 方陣，表面上有 $9$ 個分量；
   - 但它描述三維空間純轉動，真實自由度只有 $3$（選定轉軸方向需 $2$ 個自由度——對應球座標的兩個方位角——加上轉動角度 $1$ 個自由度）；
   - $9 - 3 = 6$：這 **6 個限制條件**從哪裡來？（留作課後習題；【課本補充】`Thornton & Marion` §1.4 Eq. (1.15), pp. 7–8 給出答案：正交條件 $\sum_i \lambda_{ij}\lambda_{ik} = \delta_{jk}$ 因對 $j, k$ 對稱，在 $9$ 條等式中共有 $3$ 條對角線條件與 $3$ 條獨立非對角線條件，合計正好 $6$ 條限制條件。）

---

## 3. 雙重外積恆等式的巧妙證明

[▶ 27:44](https://youtu.be/kNVb_l6K7Vg?t=1664)

正式進入**向量代數**單元。首先證明物理上極為常用的**雙重外積（vector triple product / BAC-CAB）恆等式**：

$$
\vec{A} \times \left(\vec{B} \times \vec{C}\right) = \left(\vec{A} \cdot \vec{C}\right)\vec{B} - \left(\vec{A} \cdot \vec{B}\right)\vec{C}
$$

【口頭】最笨但最牢靠的證法是把 $\vec{A}, \vec{B}, \vec{C}$ 全部展開成直角座標三個分量硬算；課堂上老師展示一種**完全正規、不依賴分量硬算**的巧妙幾何證法（考試使用完全正規，若被扣分可直接申訴！）。

### 3.1 先排除兩類退化特例

[▶ 30:13](https://youtu.be/kNVb_l6K7Vg?t=1813)

1. **特例一**：若 $\vec{A}, \vec{B}, \vec{C}$ 之中任一為零向量 $\vec{0}$，則等號兩邊皆為 $\vec{0}$，恆等式顯然成立。
2. **特例二**：若 $\vec{A}, \vec{B}, \vec{C}$ 均非零，但 $\vec{B}, \vec{C}$ **共線**（即存在非零實數 $\gamma$ 使 $\vec{B} = \gamma\vec{C}$，$\gamma > 0$ 同向、$\gamma < 0$ 反向），則：
   - 左邊：$\vec{B} \times \vec{C} = \vec{0} \implies \vec{A} \times \left(\vec{B} \times \vec{C}\right) = \vec{0}$；
   - 右邊：$\left(\vec{A}\cdot\vec{C}\right)\left(\gamma\vec{C}\right) - \left(\vec{A}\cdot\gamma\vec{C}\right)\vec{C} = \gamma\left(\vec{A}\cdot\vec{C}\right)\vec{C} - \gamma\left(\vec{A}\cdot\vec{C}\right)\vec{C} = \vec{0}$。
   等號兩邊皆為 $\vec{0}$，恆等式亦成立。

### 3.2 一般情況三步完證

[▶ 31:46](https://youtu.be/kNVb_l6K7Vg?t=1906)

排除上述兩種特例後，以下只須考慮 **$\vec{A}, \vec{B}, \vec{C}$ 均非零，且 $\vec{B}, \vec{C}$ 不共線**的情況：

- **Step 1：利用幾何垂直關係寫成 $\vec{B}, \vec{C}$ 的線性組合**（[▶ 32:18](https://youtu.be/kNVb_l6K7Vg?t=1938)）
  - 因為 $\vec{B}, \vec{C}$ 非零且不共線，兩者唯一決定一個平面（想像為黑板平面），且 $\left\{\vec{B}, \vec{C}\right\}$ 構成該平面上的一組基底。
  - 外積 $\vec{B} \times \vec{C}$ 同時垂直於 $\vec{B}$ 與 $\vec{C}$，因此垂直於黑板平面（指向紙外或紙內）。
  - 接著取外積 $\vec{A} \times \left(\vec{B} \times \vec{C}\right)$，依外積定義結果必須垂直於 $\vec{B} \times \vec{C}$——也就是垂直於黑板法線，因而**落回 $\vec{B}, \vec{C}$ 所在的黑板平面內**！
  - 既然落在 $\vec{B}, \vec{C}$ 所張成的平面內，必存在實數係數 $\beta, \gamma$ 使其寫成兩者的線性組合：
    $$
    \vec{A} \times \left(\vec{B} \times \vec{C}\right) = \beta \vec{B} + \gamma \vec{C}
    $$

- **Step 2：兩邊與 $\vec{A}$ 內積，定出 $\beta : \gamma$ 的比值**（[▶ 35:46](https://youtu.be/kNVb_l6K7Vg?t=2146)）
  - 上式兩邊同時與 $\vec{A}$ 取內積：
    $$
    \vec{A} \cdot \left[\vec{A} \times \left(\vec{B} \times \vec{C}\right)\right] = \beta\left(\vec{A} \cdot \vec{B}\right) + \gamma\left(\vec{A} \cdot \vec{C}\right)
    $$
  - 因為 $\vec{A} \times \left(\vec{B} \times \vec{C}\right)$ 必然垂直於 $\vec{A}$，左邊內積恆為 $0$，得：
    $$
    \beta\left(\vec{A} \cdot \vec{B}\right) + \gamma\left(\vec{A} \cdot \vec{C}\right) = 0 \implies \beta : \gamma = \left(\vec{A} \cdot \vec{C}\right) : -\left(\vec{A} \cdot \vec{B}\right)
    $$
  - 引入待定比例常數 $c$（注意大小寫區分：小寫 $c$ 為純量常數，大寫 $\vec{C}$ 為向量）：
    $$
    \beta = c\left(\vec{A} \cdot \vec{C}\right), \qquad \gamma = -c\left(\vec{A} \cdot \vec{B}\right)
    $$
    代回 Step 1 得：
    $$
    \vec{A} \times \left(\vec{B} \times \vec{C}\right) = c\left[\left(\vec{A} \cdot \vec{C}\right)\vec{B} - \left(\vec{A} \cdot \vec{B}\right)\vec{C}\right]
    $$

- **Step 3：代入一組特定正交單位向量，定出 $c = 1$**（[▶ 37:17](https://youtu.be/kNVb_l6K7Vg?t=2237)）
  - 既然這個向量代數恆等式對任意 $\vec{A}, \vec{B}, \vec{C}$ 都必須成立，對我們刻意挑選的**特殊情況**也必然成立。
  - 在任一右手直角座標系中，取 $\vec{A} = \vec{e}_1$、$\vec{B} = \vec{e}_2$、$\vec{C} = \vec{e}_1$（驗證滿足 $\vec{B}, \vec{C}$ 不共線）：
    - 等號左邊：$\vec{e}_1 \times \left(\vec{e}_2 \times \vec{e}_1\right) = \vec{e}_1 \times \left(-\vec{e}_3\right) = -\left(\vec{e}_1 \times \vec{e}_3\right) = -\left(-\vec{e}_2\right) = \vec{e}_2$；
    - 等號右邊：$c\left[\left(\vec{e}_1 \cdot \vec{e}_1\right)\vec{e}_2 - \left(\vec{e}_1 \cdot \vec{e}_2\right)\vec{e}_1\right] = c\left[1\cdot\vec{e}_2 - 0\cdot\vec{e}_1\right] = c\vec{e}_2$。
  - 比較兩邊立即得 $c = 1$，恆等式完證：
    $$
    \vec{A} \times \left(\vec{B} \times \vec{C}\right) = \left(\vec{A} \cdot \vec{C}\right)\vec{B} - \left(\vec{A} \cdot \vec{B}\right)\vec{C}
    $$

> 以下**不是逐字稿內容**，是依嚴格線性代數補齊課堂證法的兩個細節：
> 1. **Step 2 的退化情形**：若 $\vec{A}\cdot\vec{B} = \vec{A}\cdot\vec{C} = 0$，比值 $\beta:\gamma$ 無定義；但此時 $\vec{A}$ 同時垂直於 $\vec{B}, \vec{C}$，故 $\vec{A} \parallel \left(\vec{B}\times\vec{C}\right)$，等號左邊 $\vec{A}\times\left(\vec{B}\times\vec{C}\right) = \vec{0}$，右邊亦為 $\vec{0}$，恆等式直接成立。
> 2. **Step 3 的常數前提**：用單一特例 $\left(\vec{e}_1, \vec{e}_2, \vec{e}_1\right)$ 定出 $c = 1$，暗含了「$c$ 是與 $\vec{A}, \vec{B}, \vec{C}$ 無關的普適常數」這個前提（課堂逐字稿直接將 $c$ 視為常數，未另證其與三個向量無關）；若要完全嚴格地補齊此步，可透過多重線性性與旋轉不變性，或直接以直角座標分量展開驗證。

---

## 4. 向量的正交分解與合成

[▶ 42:14](https://youtu.be/kNVb_l6K7Vg?t=2534)

一個簡單但極為實用的幾何與物理操作：給定空間中任意向量 $\vec{A}$ 以及一個**事先指定的方向**（以該方向上的單位向量 $\vec{e}$ 標記），將 $\vec{A}$ 拆解為**平行於 $\vec{e}$ 的分量向量 $\vec{A}_\parallel$** 與**垂直於 $\vec{e}$ 的分量向量 $\vec{A}_\perp$** 之和：

$$
\vec{A} = \vec{A}_\parallel + \vec{A}_\perp
$$

### 4.1 平行分量與投影量

[▶ 45:20](https://youtu.be/kNVb_l6K7Vg?t=2720)

再次強調單位向量 $\vec{e}$ 的核心功能是標記方向。幾何上的「投影」正對應向量內積：

- **投影量（scalar projection）**：$\vec{e} \cdot \vec{A}$ 是一個**純量數字**，可正、可負、也可為零：
  - $\vec{A}$ 與 $\vec{e}$ 夾銳角 $\implies \vec{e} \cdot \vec{A} > 0$（正投影）；
  - $\vec{A}$ 與 $\vec{e}$ 夾鈍角 $\implies \vec{e} \cdot \vec{A} < 0$（負投影）；
  - $\vec{A} \perp \vec{e} \implies \vec{e} \cdot \vec{A} = 0$（零投影）。
- **平行分量向量（vector projection）**：將投影量乘上單位向量 $\vec{e}$，得到沿指定方向的向量：

$$
\vec{A}_\parallel = \left(\vec{e} \cdot \vec{A}\right)\vec{e}
$$

### 4.2 垂直分量的雙重外積推導

[▶ 47:50](https://youtu.be/kNVb_l6K7Vg?t=2870)

垂直分量自然是原向量減去平行分量：$\vec{A}_\perp = \vec{A} - \vec{A}_\parallel = \vec{A} - \left(\vec{e} \cdot \vec{A}\right)\vec{e}$。巧妙利用「$1 = \vec{e} \cdot \vec{e}$」把第一項改寫，再逆用第 3 節剛證完的雙重外積恆等式：

$$
\begin{aligned}
\vec{A}_\perp &= \vec{A} - \left(\vec{e} \cdot \vec{A}\right)\vec{e} \\
&= 1 \cdot \vec{A} - \left(\vec{e} \cdot \vec{A}\right)\vec{e} \\
&= \left(\vec{e} \cdot \vec{e}\right)\vec{A} - \left(\vec{e} \cdot \vec{A}\right)\vec{e} \\
&= \vec{e} \times \left(\vec{A} \times \vec{e}\right) \\
&= \left(\vec{e} \times \vec{A}\right) \times \vec{e}
\end{aligned}
$$

（最後一步驗證：將外層與內層兩次外積順序同時對調，兩次負號相乘為正：$\vec{e} \times \left(\vec{A} \times \vec{e}\right) = -\left(\vec{A} \times \vec{e}\right) \times \vec{e} = +\left(\vec{e} \times \vec{A}\right) \times \vec{e}$。）

因此，三維空間中任意向量沿單位向量 $\vec{e}$ 方向的**正交分解與合成公式**為：

$$
\vec{A} = \vec{A}_\parallel + \vec{A}_\perp = \left(\vec{e} \cdot \vec{A}\right)\vec{e} + \left(\vec{e} \times \vec{A}\right) \times \vec{e} = \left(\vec{e} \cdot \vec{A}\right)\vec{e} + \vec{e} \times \left(\vec{A} \times \vec{e}\right)
$$

### 4.3 分解與合成的雙向觀點

[▶ 50:04](https://youtu.be/kNVb_l6K7Vg?t=3004)

【口頭】數學等式在邏輯上永遠是「若且唯若」的雙行道：
- **從左往右看**：把一個向量 $\vec{A}$ **分解**為互相正交的 $\vec{A}_\parallel$ 與 $\vec{A}_\perp$；
- **從右往左看**：把一組平行與垂直分量**合成**回原向量 $\vec{A}$。

---

## 5. 三個向量的三重積（定義與基本等式）

[▶ 52:34](https://youtu.be/kNVb_l6K7Vg?t=3154)

本集最後引入**三個向量的三重積（scalar triple product）**，並預告它的一大物理應用：推導三維空間中任意曲線正交座標系的**體積元**表達式（已見第 05 集 2-1）。

- **符號與定義**：三個向量 $\vec{A}, \vec{B}, \vec{C}$ 的三重積記為 $\left[\vec{A}\,\vec{B}\,\vec{C}\right]$（括號內三向量之間無逗號、無點叉，純為約定記號），定義為：

$$
\left[\vec{A}\,\vec{B}\,\vec{C}\right] \equiv \vec{A} \cdot \vec{B} \times \vec{C}
$$

- **為什麼定義式右邊不需要加括號 $\vec{A} \cdot \left(\vec{B} \times \vec{C}\right)$？**（[▶ 54:12](https://youtu.be/kNVb_l6K7Vg?t=3252)）
  - 若強行先算內積 $\left(\vec{A} \cdot \vec{B}\right)$，結果會變成一個純量數字，而純量與向量 $\vec{C}$ 之間**沒有外積定義**；
  - 因此運算順序只有唯一合法的一種：**先作外積 $\vec{B} \times \vec{C}$，再與 $\vec{A}$ 取內積**。既不可能產生歧義，括號便可省略。
- **由內積交換律與外積反交換律直接推出的等式**（[▶ 55:16](https://youtu.be/kNVb_l6K7Vg?t=3316)）：

$$
\left[\vec{A}\,\vec{B}\,\vec{C}\right] \equiv \vec{A} \cdot \vec{B} \times \vec{C} = \vec{B} \times \vec{C} \cdot \vec{A} = -\vec{A} \cdot \vec{C} \times \vec{B} = -\vec{C} \times \vec{B} \cdot \vec{A}
$$

（三重積的行列式展開、循環不變性與平行六面體體積幾何意義，接續於下一集 **第 04 集 1-3**。）

---

## 6. 一頁速查表

| 概念 / 公式 | 表達式 | 關鍵推導 / 物理意義 |
|---|---|---|
| 旋轉矩陣正交性 | $\boldsymbol{\lambda}^T \boldsymbol{\lambda} = \boldsymbol{\lambda}\boldsymbol{\lambda}^T = \mathbf{I}$，$\boldsymbol{\lambda}^{-1} = \boldsymbol{\lambda}^T$ | 由內積不變性 $\sum_k \left(\vec{e}_k{}'\cdot\vec{A}\right)\left(\vec{e}_k{}'\cdot\vec{B}\right) = \vec{A}\cdot\vec{B}$ 代入 $\vec{e}_i, \vec{e}_j$ 得出 |
| 旋轉矩陣行列式與自由度 | $\det\boldsymbol{\lambda} = +1$（純轉動）；自由度 $9 - 6 = 3$ | $\left(\det\boldsymbol{\lambda}\right)^2 = 1$；正交條件對稱矩陣給出 $6$ 條獨立限制 |
| 雙重外積（BAC-CAB） | $\vec{A} \times \left(\vec{B} \times \vec{C}\right) = \left(\vec{A} \cdot \vec{C}\right)\vec{B} - \left(\vec{A} \cdot \vec{B}\right)\vec{C}$ | 落回 $\vec{B}, \vec{C}$ 平面寫成 $\beta\vec{B}+\gamma\vec{C}$ → 與 $\vec{A}$ 內積為 $0$ 定比值 → 代特例 $\left(\vec{e}_1,\vec{e}_2,\vec{e}_1\right)$ 定 $c=1$ |
| 向量正交分解與合成 | $\vec{A} = \left(\vec{e}\cdot\vec{A}\right)\vec{e} + \left(\vec{e}\times\vec{A}\right)\times\vec{e}$ | 利用 $1 = \vec{e}\cdot\vec{e}$ 與雙重外積公式推出 $\vec{A}_\perp = \vec{e}\times\left(\vec{A}\times\vec{e}\right) = \left(\vec{e}\times\vec{A}\right)\times\vec{e}$ |
| 向量三重積定義 | $\left[\vec{A}\,\vec{B}\,\vec{C}\right] \equiv \vec{A} \cdot \vec{B} \times \vec{C}$ | 純量不能作外積，故必先外積再內積，無須括號 |

---

## 7. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 三重積定義 $\left[\vec{A}\,\vec{B}\,\vec{C}\right] \equiv \vec{A}\cdot\vec{B}\times\vec{C}$ | 第 04 集（1-3）：三重積的行列式、循環性質與平行六面體體積；第 05 集（2-1）：推導一般正交座標系體積元 |
| 正交旋轉矩陣 $\boldsymbol{\lambda}^T\boldsymbol{\lambda} = \mathbf{I}$ 與 $\det\boldsymbol{\lambda} = +1$ | 理論力學（二）13-2 ~ 14-3：剛體轉動慣量張量對角化（主軸變換）與歐拉角旋轉矩陣 |
| 雙重外積與正交分解 $\vec{A}_\perp = \left(\vec{e}\times\vec{A}\right)\times\vec{e}$ | 理論力學（二）8-3 ~ 11-1：轉動參考系離心力 $-\vec{\omega}\times\left(\vec{\omega}\times\vec{r}\right)$ 與剛體角動量推導 |

---

## 附：本集一句話總結

> **座標系純轉動的轉換矩陣因內積不變性必為正交方陣（$\boldsymbol{\lambda}^{-1} = \boldsymbol{\lambda}^T$），而以幾何線性組合證得的雙重外積公式不僅一舉給出任意向量的正交分解 $\vec{A} = \left(\vec{e}\cdot\vec{A}\right)\vec{e} + \left(\vec{e}\times\vec{A}\right)\times\vec{e}$，也為後續三重積與曲線座標體積元奠定代數工具。**

---

*筆記依據林立教授「理論力學（一）」1-2 錄影逐字稿（whisper large-v3-turbo，56:16）、黑板影格與 `Thornton & Marion`（5th ed.）§§1.4–1.7, 1.12 整理。*
