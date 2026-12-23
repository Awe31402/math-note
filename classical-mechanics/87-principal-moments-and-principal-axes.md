---
course: 理論力學（二）（中興大學物理系，林立）
episode: 87
lecture: 13-2（轉動慣量的主值與主軸）
date: —
video: https://youtu.be/NPg_8I7myfM
notes: 課本 `Thornton & Marion` Ch. 11 §11.7, Eqs. (11.55)–(11.63) (pp. 433–434)
---

# 第 87 集 · 13-2：轉動慣量的主值與主軸 [▶ 影片](https://youtu.be/NPg_8I7myfM)

← 上一集：[86](86-rigid-body-review-and-principal-axes-intro.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[88](88-principal-moments-and-principal-axes-continued.md) →

> **課程**：理論力學（二）（Classical Mechanics II），國立中興大學物理系 — 第 87 集
> **講者**：林立教授
> **來源**：YouTube 錄影逐字稿（54:35，whisper large-v3-turbo）＋ 黑板影格核對 ＋ 課本 `Thornton & Marion`（5th ed.）§11.7, Eqs. (11.55)–(11.63), pp. 433–434
> **標記說明**：
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「剛體」聽成「鋼體／鋼鐵」、「轉動慣量」聽成「轉動貫量／光量」、「二階張量」聽成「二節賬量／二屆張量」、「歸一正交」聽成「皈依正交」、「轉置」聽成「轉質／轉制」、「逆」聽成「Ni／N」、「么正方陣（unitary）」聽成「腰正方陣／妖正方正」、「正交方陣」聽成「正交方正」、「投機取巧」聽成「投機取潮／投機取草／偷雞取巧」、「啞指標」聽成「啞巴」、「$\hat e_1, \hat e_2, \hat e_3$」聽成「11, 12, 13」、「$\lambda_{ij}$」聽成「Lambda IJ」等。老師板書未發言時段的字幕為雜訊，沒有使用。以下正文依黑板影格還原，不再逐處標註。

> 要把轉動慣量張量 $\overleftrightarrow{I}$ 對角化（找到主軸），必須先弄清楚：當我們把體座標系的直角座標軸**旋轉**成另一組座標軸時，同一個向量 $\vec A$ 與同一個二階張量 $\overleftrightarrow{I}$ 的分量矩陣之間究竟有什麼關聯？這一集用**三種不同方法**完整推導出向量變換式 $A' = \lambda A$ 與二階張量變換式 $I' = \lambda\,I\,\lambda^T$（等價於 $I = \lambda^T I' \lambda$）。

---

## 目錄

- [0. 這堂課怎麼進行](#0-這堂課怎麼進行)
- [1. 問題動機：兩組轉動後的直角座標系](#1-問題動機兩組轉動後的直角座標系)
- [2. 定義旋轉矩陣元素與兩組基底的關聯](#2-定義旋轉矩陣元素與兩組基底的關聯)
- [3. 方法一：正規求和指標推導法](#3-方法一正規求和指標推導法)
- [4. 方法二：以向量為元素的矩陣速解法](#4-方法二以向量為元素的矩陣速解法)
- [5. 方法三：利用物理公式與正交矩陣快速推導](#5-方法三利用物理公式與正交矩陣快速推導)
- [6. 一頁速查表](#6-一頁速查表)
- [7. 與後續集數的連結](#7-與後續集數的連結)

---

## 0. 這堂課怎麼進行

| 步驟 | 影片 | 對應課本（Thornton & Marion 5th ed.） |
|---|---|---|
| 問題動機：同一張量在不同直角座標系有不同方陣 | [▶ 00:00](https://youtu.be/NPg_8I7myfM?t=0) | §11.7 (p. 433) |
| 定義 $\lambda_{ij} \equiv \hat e_i{}'\cdot\hat e_j$ 與兩組基底展開式 | [▶ 08:55](https://youtu.be/NPg_8I7myfM?t=535) | §1.5, §11.7 (p. 433) |
| 方法一（正規指標法）：推導 $A' = \lambda A$ | [▶ 20:43](https://youtu.be/NPg_8I7myfM?t=1243) | §11.7 註腳 (p. 434) |
| 方法一（正規指標法）：推導 $I' = \lambda I \lambda^T$ | [▶ 26:33](https://youtu.be/NPg_8I7myfM?t=1593) | Eqs. (11.59), (11.61)–(11.63) (pp. 433–434) |
| 方法二（投機取巧矩陣法）：重推 $A'$ 與 $I'$ | [▶ 37:02](https://youtu.be/NPg_8I7myfM?t=2222) | 課本沒有 |
| 方法三（由 $\vec L = \overleftrightarrow{I}\cdot\vec\omega$ 與 $\lambda^{-1} = \lambda^T$）：推導 $I = \lambda^T I' \lambda$ | [▶ 47:48](https://youtu.be/NPg_8I7myfM?t=2868) | 類似 Eqs. (11.54a)–(11.59) (p. 433) |

> **符號特別提醒（同第 86、88 集）**：這一集裡的「有一撇 $'$」（黃色座標系）與「沒有一撇」（白色座標系）代表**兩組相差一個旋轉的直角座標系**（兩組都固定在剛體上），**不是**慣性系與轉動系的區別！

---

## 1. 問題動機：兩組轉動後的直角座標系

[▶ 00:00](https://youtu.be/NPg_8I7myfM?t=0)

任何一個二階張量（包括剛體的轉動慣量 $\overleftrightarrow{I}$、流體力學裡的應力張量等）都獨立於座標系存在；但寫成某組直角座標系的分量時，會是一個 $3\times 3$ 方陣。

設有兩組共原點的直角座標系：
- **白色座標系**（無撇）：歸一正交基底 $\left(\hat e_1, \hat e_2, \hat e_3\right)$；
- **黃色座標系**（有撇）：由白色座標系繞某軸旋轉某角度而得，歸一正交基底 $\left(\hat e_1{}', \hat e_2{}', \hat e_3{}'\right)$。

同一個向量 $\vec A$ 與同一個二階張量 $\overleftrightarrow{I}$ 在兩組座標系中的分量不同，但絕不是「亂七八糟的不一樣」，而是**有所關聯的不一樣**——這個關聯完全決定於兩組座標系之間的旋轉關係。

---

## 2. 定義旋轉矩陣元素與兩組基底的關聯

[▶ 08:55](https://youtu.be/NPg_8I7myfM?t=535)

任意向量 $\vec A$ 皆可分別對兩組歸一正交基底展開：

$$
\vec A = \sum_{i=1}^3 A_i\,\hat e_i = \sum_{i=1}^3 \left(\hat e_i\cdot\vec A\right)\hat e_i, \qquad \vec A = \sum_{j=1}^3 A'_j\,\hat e_j{}' = \sum_{j=1}^3 \left(\hat e_j{}'\cdot\vec A\right)\hat e_j{}'
$$

由於 $\hat e_i$ 本身也是向量，可直接令 $\vec A = \hat e_i$ 代入第二式（同理可令 $\vec A = \hat e_i{}'$ 代入第一式），得到兩組基底的互換式：

$$
\hat e_i = \sum_{j=1}^3 \left(\hat e_j{}'\cdot\hat e_i\right)\hat e_j{}', \qquad \hat e_i{}' = \sum_{j=1}^3 \left(\hat e_j\cdot\hat e_i{}'\right)\hat e_j
$$

### 定義方向餘弦（旋轉矩陣元素）$\lambda_{ij}$

[▶ 14:05](https://youtu.be/NPg_8I7myfM?t=845)

$$
\boxed{\lambda_{ij} \equiv \hat e_i{}'\cdot\hat e_j \qquad \left(i, j = 1, 2, 3\right)}
$$

> **務必看清角標順序**：左邊指標 $i$ 屬於**有一撇**的 $\hat e_i{}'$，右邊指標 $j$ 屬於**沒有一撇**的 $\hat e_j$。順序弄反會在後續推導中差一個轉置！

因為兩組軸都是我們自己選定與轉過去的，這 9 個方向餘弦 $\lambda_{ij} = \cos\theta_{i'j}$ 全部已知。代回基底展開式，即得兩組座標系的核心關聯式（代表 $i = 1, 2, 3$ 三條等式）：

$$
\boxed{\hat e_i = \sum_{j=1}^3 \lambda_{ji}\,\hat e_j{}' \qquad \left(i = 1, 2, 3\right)}
$$

---

## 3. 方法一：正規求和指標推導法

### 3.1 向量的分量變換式

[▶ 20:43](https://youtu.be/NPg_8I7myfM?t=1243)

把 $\hat e_i = \sum_{j=1}^3 \lambda_{ji}\,\hat e_j{}'$ 代入 $\vec A = \sum_i A_i\hat e_i$，交換求和順序並把純量相乘順序調換：

$$
\vec A = \sum_{i=1}^3 A_i \left(\sum_{j=1}^3 \lambda_{ji}\,\hat e_j{}'\right) = \sum_{j=1}^3 \left(\sum_{i=1}^3 \lambda_{ji} A_i\right)\hat e_j{}'
$$

另一方面，$\vec A = \sum_{j=1}^3 A'_j\,\hat e_j{}'$。由於 $\left\{\hat e_j{}'\right\}$ 為歸一正交基底，對應係數必相等：

$$
\boxed{A'_j = \sum_{i=1}^3 \lambda_{ji} A_i \qquad \left(j = 1, 2, 3\right)}
$$

寫成 $3\times 1$ 行矩陣乘法（對應課本 p. 434 註腳的 $T'_a = \sum_i \lambda_{ai}T_i$）：

$$
\begin{pmatrix}A'_1 \\ A'_2 \\ A'_3\end{pmatrix} = \begin{pmatrix}\lambda_{11} & \lambda_{12} & \lambda_{13} \\ \lambda_{21} & \lambda_{22} & \lambda_{23} \\ \lambda_{31} & \lambda_{32} & \lambda_{33}\end{pmatrix}\begin{pmatrix}A_1 \\ A_2 \\ A_3\end{pmatrix} \qquad \text{簡記為 } A' = \lambda A
$$

### 3.2 二階張量的分量變換式

[▶ 26:33](https://youtu.be/NPg_8I7myfM?t=1593)

用並向量（dyad）展開同一個二階張量 $\overleftrightarrow{I}$：

$$
\overleftrightarrow{I} = \sum_{i,j} I_{ij}\,\hat e_i\hat e_j = \sum_{l,k} I'_{lk}\,\hat e_l{}'\hat e_k{}'
$$

將 $\hat e_i = \sum_l \lambda_{li}\,\hat e_l{}'$ 與 $\hat e_j = \sum_k \lambda_{kj}\,\hat e_k{}'$（注意兩個獨立求和改用不同啞指標 $l, k$，避免與 $i, j$ 衝突）代入左式，並交換求和順序（注意並向量 $\hat e_l{}'\hat e_k{}'$ 的先後順序**不可顛倒**）：

$$
\overleftrightarrow{I} = \sum_{i,j} I_{ij} \left(\sum_l \lambda_{li}\,\hat e_l{}'\right)\left(\sum_k \lambda_{kj}\,\hat e_k{}'\right) = \sum_{l,k} \left(\sum_{i,j} \lambda_{li}\,I_{ij}\,\lambda_{kj}\right)\hat e_l{}'\hat e_k{}'
$$

比較二階張量基底 $\left\{\hat e_l{}'\hat e_k{}'\right\}$ 的對應係數，得 9 條分量變換式（課本 Eq. (11.59), p. 433；任意階張量的一般式為 Eq. (11.60), p. 434）：

$$
\boxed{I'_{lk} = \sum_{i,j} \lambda_{li}\,I_{ij}\,\lambda_{kj} \qquad \left(l, k = 1, 2, 3\right)}
$$

為了改寫成矩陣相乘，觀察第二個因子 $\lambda_{kj}$ 的指標位置——對 $j$ 求和需要 $j$ 在左邊，利用轉置矩陣定義 $\lambda_{kj} = \left(\lambda^T\right)_{jk}$ 改寫：

$$
I'_{lk} = \sum_{i,j} \lambda_{li}\,I_{ij}\,\left(\lambda^T\right)_{jk}
$$

這正好是三個 $3\times 3$ 方陣依序相乘的第 $\left(l, k\right)$ 元（課本 Eqs. (11.61)–(11.63), p. 434）：

$$
\boxed{I' = \lambda\,I\,\lambda^T}
$$

展開為明確矩陣形式：

$$
\begin{pmatrix}I'_{11} & I'_{12} & I'_{13} \\ I'_{21} & I'_{22} & I'_{23} \\ I'_{31} & I'_{32} & I'_{33}\end{pmatrix} = \begin{pmatrix}\lambda_{11} & \lambda_{12} & \lambda_{13} \\ \lambda_{21} & \lambda_{22} & \lambda_{23} \\ \lambda_{31} & \lambda_{32} & \lambda_{33}\end{pmatrix}\begin{pmatrix}I_{11} & I_{12} & I_{13} \\ I_{21} & I_{22} & I_{23} \\ I_{31} & I_{32} & I_{33}\end{pmatrix}\begin{pmatrix}\lambda_{11} & \lambda_{21} & \lambda_{31} \\ \lambda_{12} & \lambda_{22} & \lambda_{32} \\ \lambda_{13} & \lambda_{23} & \lambda_{33}\end{pmatrix}
$$

---

## 4. 方法二：以向量為元素的矩陣速解法

[▶ 37:02](https://youtu.be/NPg_8I7myfM?t=2222)

老師先提醒方法一（求和指標法）是必須會的基本功；接著示範一個醒目但「較不正規（投機取巧）」的速解法（笑稱考試若被其他老師扣分不要來找他，但它完全忠實反映前面的求和結構，結果必然正確）。

把三個單位向量直接排成 $1\times 3$ 列矩陣 $\begin{pmatrix}\hat e_1 & \hat e_2 & \hat e_3\end{pmatrix}$，則基底關係 $\hat e_i = \sum_j \lambda_{ji}\hat e_j{}'$ 可一次寫成：

$$
\begin{pmatrix}\hat e_1 & \hat e_2 & \hat e_3\end{pmatrix} = \begin{pmatrix}\hat e_1{}' & \hat e_2{}' & \hat e_3{}'\end{pmatrix}\lambda
$$

兩邊取轉置（利用 $\left(XY\right)^T = Y^T X^T$）得行矩陣關係：

$$
\begin{pmatrix}\hat e_1 \\ \hat e_2 \\ \hat e_3\end{pmatrix} = \lambda^T\begin{pmatrix}\hat e_1{}' \\ \hat e_2{}' \\ \hat e_3{}'\end{pmatrix}
$$

1. **對向量 $\vec A$**：

   $$
   \vec A = \begin{pmatrix}\hat e_1 & \hat e_2 & \hat e_3\end{pmatrix}\begin{pmatrix}A_1 \\ A_2 \\ A_3\end{pmatrix} = \begin{pmatrix}\hat e_1{}' & \hat e_2{}' & \hat e_3{}'\end{pmatrix}\lambda\begin{pmatrix}A_1 \\ A_2 \\ A_3\end{pmatrix} = \begin{pmatrix}\hat e_1{}' & \hat e_2{}' & \hat e_3{}'\end{pmatrix}\begin{pmatrix}A'_1 \\ A'_2 \\ A'_3\end{pmatrix}
   $$

   立刻對照出 $A' = \lambda A$。

2. **對二階張量 $\overleftrightarrow{I}$** [▶ 43:45](https://youtu.be/NPg_8I7myfM?t=2625)：

   $$
   \overleftrightarrow{I} = \begin{pmatrix}\hat e_1 & \hat e_2 & \hat e_3\end{pmatrix} I \begin{pmatrix}\hat e_1 \\ \hat e_2 \\ \hat e_3\end{pmatrix} = \begin{pmatrix}\hat e_1{}' & \hat e_2{}' & \hat e_3{}'\end{pmatrix} \left(\lambda\,I\,\lambda^T\right) \begin{pmatrix}\hat e_1{}' \\ \hat e_2{}' \\ \hat e_3{}'\end{pmatrix} = \begin{pmatrix}\hat e_1{}' & \hat e_2{}' & \hat e_3{}'\end{pmatrix} I' \begin{pmatrix}\hat e_1{}' \\ \hat e_2{}' \\ \hat e_3{}'\end{pmatrix}
   $$

   一眼就看出右邊的 $\lambda^T$，立刻對照出 $I' = \lambda\,I\,\lambda^T$！

---

## 5. 方法三：利用物理公式與正交矩陣快速推導

[▶ 47:48](https://youtu.be/NPg_8I7myfM?t=2868)

第三種方法「最偷懶，但觀念必須非常清楚、推論完全合法」（與課本 Eqs. (11.54a)–(11.59), p. 433 採用的推導路線類似；課本以反變換代入直接解出 $I'$）：

1. 在白色座標系中，$\vec L = \overleftrightarrow{I}\cdot\vec\omega$ 寫成矩陣式為 $L = I\omega$；在黃色座標系中，同一個物理關係寫成 $L' = I'\omega'$。
2. $\vec L$ 與 $\vec\omega$ 都是向量，直接套用向量的變換公式：

   $$
   L' = \lambda L, \qquad \omega' = \lambda\omega
   $$

3. 代入 $L' = I'\omega'$：

   $$
   \lambda L = I'\lambda\omega
   $$

4. **關鍵性質**：老師提醒同學回顧理論力學（一）第 1 章的習題——$\lambda$ 是三階**正交方陣（orthogonal matrix）**（即三階么正方陣 unitary matrix 元素全取實數時的特例），先天可逆且滿足

   $$
   \lambda^{-1} = \lambda^T
   $$

5. 在 $\lambda L = I'\lambda\omega$ 兩邊從左側同乘 $\lambda^{-1}$：

   $$
   L = \lambda^{-1} I' \lambda\,\omega = \left(\lambda^T I' \lambda\right)\omega
   $$

   與 $L = I\omega$ 對照，立即得：

   $$
   \boxed{I = \lambda^T I' \lambda}
   $$

6. **核對等價性** [▶ 53:28](https://youtu.be/NPg_8I7myfM?t=3208)：在 $I = \lambda^T I' \lambda$ 左側乘 $\lambda$、右側乘 $\lambda^T$，利用 $\lambda\lambda^T = \mathbf{1}$，立刻還原為 $I' = \lambda\,I\,\lambda^T$，與前兩種方法完全一致！

---

## 6. 一頁速查表

| 概念 / 主題 | 核心公式或結論 | 關鍵推導 / 物理意義 |
|---|---|---|
| 旋轉矩陣元素 | $\lambda_{ij} \equiv \hat e_i{}'\cdot\hat e_j$ | 左指標為有撇軸、右指標為無撇軸；$\hat e_i = \sum_j\lambda_{ji}\hat e_j{}'$ |
| 正交矩陣性質 | $\lambda^{-1} = \lambda^T$ | 三階么正方陣的實數特例，$\lambda^T\lambda = \lambda\lambda^T = \mathbf{1}$ |
| 向量變換 | $A'_j = \sum_i \lambda_{ji} A_i$（$A' = \lambda A$） | 兩組基底對同一向量 $\vec A$ 展開比較係數 |
| 二階張量變換 | $I'_{lk} = \sum_{i,j}\lambda_{li} I_{ij}\lambda_{kj}$（$I' = \lambda I \lambda^T$） | 利用 $\lambda_{kj} = \left(\lambda^T\right)_{jk}$ 轉為矩陣連乘；等價於 $I = \lambda^T I'\lambda$ |
| 三種推導法 | 指標法／向量矩陣法／$L = I\omega$ 法 | 指標法最正規；$L = I\omega$ 法最精簡，類似課本 Eqs. (11.54a)–(11.59) (p. 433) |

---

## 7. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| $A' = \lambda A$ 與 $I' = \lambda I \lambda^T$ | 第 88 集：以此定義純量、向量與各階張量，並證明「對角化 $I$ 等價於將座標軸轉至主軸」 |
| $\lambda^T = \lambda^{-1}$ 的證明 | 第 88 集 §3 給出檢驗提示；第 89 集用以證明均勻正立方體對質心在任意旋轉下皆保持對角化 |

---

## 附：本集一句話總結

> **定義方向餘弦 $\lambda_{ij} = \hat e_i{}'\cdot\hat e_j$（正交方陣 $\lambda^T = \lambda^{-1}$）後，旋轉座標軸時向量按 $A' = \lambda A$ 變換，二階轉動慣量張量則按 $I' = \lambda\,I\,\lambda^T$ 變換。**

---

*筆記依據林立教授「理論力學（二）」13-2 錄影逐字稿（whisper large-v3-turbo，54:35）、黑板影格與 `Thornton & Marion`（5th ed.）§11.7 整理。*
