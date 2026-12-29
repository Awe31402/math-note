---
course: 理論力學（二）（中興大學物理系，林立）
episode: 88
lecture: 13-3（轉動慣量的主值與主軸）
date: —
video: https://youtu.be/xtLxrmAGpeo
notes: 課本 `Thornton & Marion` Ch. 11 §11.5 (pp. 424–425)、§11.7 (pp. 433–439)
---

# 第 88 集 · 13-3：轉動慣量的主值與主軸 [▶ 影片](https://youtu.be/xtLxrmAGpeo)

← 上一集：[87](87-principal-moments-and-principal-axes.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[89](89-solving-principal-moments-and-axes.md) →

> **課程**：理論力學（二）（Classical Mechanics II），國立中興大學物理系 — 第 88 集
> **講者**：林立教授
> **來源**：YouTube 錄影逐字稿（45:46，whisper large-v3-turbo）＋ 黑板影格核對 ＋ 課本 `Thornton & Marion`（5th ed.）§11.5, §11.7
> **標記說明**：
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「剛體」聽成「鋼體」、「轉置」聽成「轉質／轉制」、「逆」聽成「你／Ni／寧」、「正交方陣」聽成「證交方針／正交方正」、「主值」聽成「主織／主直／主持」、「純量」聽成「純亮／存量」、「二階張量」聽成「二節章量」、「實對稱」聽成「十對稱／時對稱」、「實數」聽成「十數／時數」、「複數解」聽成「負數解」、「冪次」聽成「密次」、「常數項」聽成「常數上」、「線性代數」聽成「線性怠數」、「$\hat e_1{}'$」聽成「11'」等。以下正文依黑板影格還原，不再逐處標註。

> 這一集先給純量、向量、張量**嚴格的定義**：看它們在**座標軸轉動**時怎麼變。然後說明，把轉動慣量對角化，就等於把座標軸轉到主軸上，而且**保證做得到**。實際的做法是：先解三個本徵值，得到**主值**；再代回去解本徵向量，得到**主軸**。

---

## 目錄

- [0. 這堂課怎麼進行](#0-這堂課怎麼進行)
- [1. 複習：分量怎麼轉換](#1-複習分量怎麼轉換)
- [2. 純量、向量、張量的嚴格定義](#2-純量向量張量的嚴格定義)
- [3. 為什麼轉換矩陣是正交方陣](#3-為什麼轉換矩陣是正交方陣)
- [4. 對角化就是轉動座標軸](#4-對角化就是轉動座標軸)
- [5. 實際怎麼做](#5-實際怎麼做)
- [6. 老師的思考問題](#6-老師的思考問題)
- [7. 一頁速查表](#7-一頁速查表)
- [8. 與後續集數的連結](#8-與後續集數的連結)

---

## 0. 這堂課怎麼進行

| 步驟 | 影片 | 對應課本（Thornton & Marion 5th ed.） |
|---|---|---|
| 複習：分量怎麼轉換 | [▶ 00:00](https://youtu.be/xtLxrmAGpeo?t=0) | §11.7, Eqs. (11.55)–(11.62) (pp. 433–434) |
| 純量、向量、張量的定義 | [▶ 03:39](https://youtu.be/xtLxrmAGpeo?t=219) | Eq. (11.60) 與註腳 (p. 434) |
| 轉換矩陣是正交方陣 | [▶ 17:53](https://youtu.be/xtLxrmAGpeo?t=1073) | — |
| 對角化就是轉動座標軸 | [▶ 22:07](https://youtu.be/xtLxrmAGpeo?t=1327) | §11.7 (pp. 435–436) |
| 實際怎麼做 | [▶ 34:05](https://youtu.be/xtLxrmAGpeo?t=2045) | §11.5, Eqs. (11.38)–(11.39) (p. 425) |
| 思考問題 | [▶ 41:23](https://youtu.be/xtLxrmAGpeo?t=2483) | §11.5 (p. 425) |

> **符號**：這一集的一撇 $'$ 是**轉動後的另一組體座標系**，不是慣性系。第 5 節的 $\lambda$ 是本徵值，和第 1 節的轉換矩陣 $\lambda$ 是不同的東西，老師用了同一個字母。

---

## 1. 複習：分量怎麼轉換

[▶ 00:00](https://youtu.be/xtLxrmAGpeo?t=0)

原來的座標系是 $\left(\hat e_1, \hat e_2, \hat e_3\right)$，轉一轉，變成 $\left(\hat e_1{}', \hat e_2{}', \hat e_3{}'\right)$。定義

$$
\lambda_{ij} \equiv \hat e_i{}'\cdot\hat e_j, \qquad \lambda^T = \lambda^{-1} \quad\text{（正交方陣）}
$$

同一個向量、同一個二階張量，在兩組座標系的分量關係是：

$$
\boxed{\begin{aligned}
\begin{pmatrix}A_1' \\ A_2' \\ A_3'\end{pmatrix} &= \lambda\begin{pmatrix}A_1 \\ A_2 \\ A_3\end{pmatrix} & \text{或}\quad \begin{pmatrix}A_1 \\ A_2 \\ A_3\end{pmatrix} &= \lambda^T\begin{pmatrix}A_1' \\ A_2' \\ A_3'\end{pmatrix} \\
I' &= \lambda\,I\,\lambda^T & \text{或}\quad I &= \lambda^T\,I'\,\lambda
\end{aligned}}
$$

> **注意角標的順序** [▶ 22:37](https://youtu.be/xtLxrmAGpeo?t=1357)：$\lambda_{ij}$ 的左邊角標是有一撇的，右邊是沒有一撇的。如果弄反了，你的 $\lambda$ 會變成別人的 $\lambda^T$。

---

## 2. 純量、向量、張量的嚴格定義

[▶ 03:39](https://youtu.be/xtLxrmAGpeo?t=219)

中學的說法是：純量只有大小，向量有大小也有方向。這是對的，但是不夠嚴格。大學的定義，要看**座標軸轉動**時分量怎麼變：

| 量 | 階數 | 角標數 | 分量數 | 座標軸轉動時 |
|---|---|---|---|---|
| 純量 | 0 | 0 | 1 | $S' = S$（不變） |
| 向量 | 1 | 1 | 3 | $A_i' = \sum_j\lambda_{ij}A_j$ |
| 二階張量 | 2 | 2 | 9 | $I_{ij}' = \sum_{k,l}\lambda_{ik}\lambda_{jl}I_{kl}$ |
| 三階張量 | 3 | 3 | 27 | $T_{ijk}' = \sum_{\alpha,\beta,\gamma}\lambda_{i\alpha}\lambda_{j\beta}\lambda_{k\gamma}T_{\alpha\beta\gamma}$ |

規律很簡單：**有幾個角標，就乘幾個** $\lambda$。更高階可以自己推廣。

> **只有一個數字，不代表就是純量** [▶ 08:23](https://youtu.be/xtLxrmAGpeo?t=503)。例如，把向量的第二個分量 $A_2$ 單獨拿出來，它是一個數字。但是座標軸一轉，它就會變，所以 $A_2$ **不是純量**。

**老師出的兩個習題**（證明純量不變）：

1. 內動能 [▶ 06:20](https://youtu.be/xtLxrmAGpeo?t=380)：證明 $KE'_{\text{內}} = KE_{\text{內}}$。
2. 內積 [▶ 17:21](https://youtu.be/xtLxrmAGpeo?t=1041)：證明 $\sum_iA_i'B_i' = \sum_iA_iB_i$。

> 以下**不是逐字稿內容**，是依第 1 節的公式推論的解答。用行矩陣 $A' = \lambda A$，而且 $\lambda^T\lambda = 1$：
>
> $$
> A'^TB' = \left(\lambda A\right)^T\left(\lambda B\right) = A^T\lambda^T\lambda B = A^TB
> $$
>
> $$
> \omega'^TI'\omega' = \left(\lambda\omega\right)^T\left(\lambda I\lambda^T\right)\left(\lambda\omega\right) = \omega^T\left(\lambda^T\lambda\right)I\left(\lambda^T\lambda\right)\omega = \omega^TI\omega
> $$
>
> 第二式兩邊乘 $\frac12$，就是內動能不變。

---

## 3. 為什麼轉換矩陣是正交方陣

[▶ 17:53](https://youtu.be/xtLxrmAGpeo?t=1073)

$$
\lambda = \begin{pmatrix}\hat e_1{}'\cdot\hat e_1 & \hat e_1{}'\cdot\hat e_2 & \hat e_1{}'\cdot\hat e_3 \\ \hat e_2{}'\cdot\hat e_1 & \hat e_2{}'\cdot\hat e_2 & \hat e_2{}'\cdot\hat e_3 \\ \hat e_3{}'\cdot\hat e_1 & \hat e_3{}'\cdot\hat e_2 & \hat e_3{}'\cdot\hat e_3\end{pmatrix}
$$

老師的提示：看它的**直行**。第 1 行就是 $\hat e_1$ 在有一撇座標系裡的三個分量，第 2 行是 $\hat e_2$ 的，第 3 行是 $\hat e_3$ 的。橫列請大家自己看。然後用內積的分量式，證明 $\lambda^T\lambda = 1$ 和 $\lambda\lambda^T = 1$。

> 以下**不是逐字稿內容**，是依老師的提示推論的：
>
> - 第 $i$ 行是 $\hat e_i$ 在有一撇座標系的分量，所以 $\left(\lambda^T\lambda\right)_{ij} = \sum_k\lambda_{ki}\lambda_{kj} = \hat e_i\cdot\hat e_j = \delta_{ij}$。
> - 第 $i$ 列是 $\hat e_i{}'$ 在沒有一撇座標系的分量，所以 $\left(\lambda\lambda^T\right)_{ij} = \sum_k\lambda_{ik}\lambda_{jk} = \hat e_i{}'\cdot\hat e_j{}' = \delta_{ij}$。
>
> 所以 $\lambda^T = \lambda^{-1}$。

---

## 4. 對角化就是轉動座標軸

[▶ 22:07](https://youtu.be/xtLxrmAGpeo?t=1327)

$$
\boxed{\text{把 } I \text{ 對角化} \iff \text{做一個恰當的座標軸轉動，使 } I' = \lambda I\lambda^T = \begin{pmatrix}I_1 & 0 & 0 \\ 0 & I_2 & 0 \\ 0 & 0 & I_3\end{pmatrix}}
$$

**保證找得到這樣的轉動嗎？** 可以保證 [▶ 25:15](https://youtu.be/xtLxrmAGpeo?t=1515)。因為 $I$ 是三階**實對稱**方陣，是 Hermitian 方陣的特例，而 Hermitian 方陣一定可以對角化。證明在老師的「物理數學（四）」影片裡，這裡不證。

所以，任何剛體的主軸**一定存在**。

| 名詞 | 意思 |
|---|---|
| 主值 $I_1, I_2, I_3$ | 對角化後的三個對角元素，都是 $\geq 0$ 的實數 |
| 主軸 | 使 $I$ 變成對角的三個座標軸 |

**可以直接猜主軸嗎？** [▶ 33:03](https://youtu.be/xtLxrmAGpeo?t=1983) 形狀很規則時可以，例如正立方體、圓柱、陀螺、圓球。形狀不規則時很難猜，就要用下一節的方法。

---

## 5. 實際怎麼做

[▶ 34:05](https://youtu.be/xtLxrmAGpeo?t=2045)

**第 1 步：寫出本徵值方程式。** 找一個方向 $\left(a, b, c\right)$，使得

$$
\begin{pmatrix}I_{11} & I_{12} & I_{13} \\ I_{21} & I_{22} & I_{23} \\ I_{31} & I_{32} & I_{33}\end{pmatrix}\begin{pmatrix}a \\ b \\ c\end{pmatrix} = \lambda\begin{pmatrix}a \\ b \\ c\end{pmatrix}
$$

移項：

$$
\begin{pmatrix}I_{11} - \lambda & I_{12} & I_{13} \\ I_{21} & I_{22} - \lambda & I_{23} \\ I_{31} & I_{32} & I_{33} - \lambda\end{pmatrix}\begin{pmatrix}a \\ b \\ c\end{pmatrix} = 0
$$

**第 2 步：解主值。** 本徵向量不能全部是零。有非零解的充要條件，是行列式等於零：

$$
\boxed{\begin{vmatrix}I_{11} - \lambda & I_{12} & I_{13} \\ I_{21} & I_{22} - \lambda & I_{23} \\ I_{31} & I_{32} & I_{33} - \lambda\end{vmatrix} = 0}
$$

展開後是 $\lambda$ 的三次方程式：

$$
-\lambda^3 + \left(\operatorname{tr}I\right)\lambda^2 + \left(\cdots\right)\lambda + \det I = 0
$$

$\operatorname{tr}I$ 是對角元素的和，$\det I$ 是行列式。三次方程式有三個解。因為 $I$ 是實對稱而且半正定，三個解都是 $\geq 0$ 的實數。它們就是主值：

$$
\lambda_1, \lambda_2, \lambda_3 = I_1, I_2, I_3
$$

**第 3 步：解主軸。** 把每個主值代回去。例如 $\lambda = I_1$，解 $\left(a_1, b_1, c_1\right)$：

$$
\begin{aligned}
\left(I_{11} - I_1\right)a_1 + I_{12}b_1 + I_{13}c_1 &= 0 \\
I_{21}a_1 + \left(I_{22} - I_1\right)b_1 + I_{23}c_1 &= 0 \\
I_{31}a_1 + I_{32}b_1 + \left(I_{33} - I_1\right)c_1 &= 0
\end{aligned}
$$

這組方程式只能決定**比值** $a_1 : b_1 : c_1$。這樣就夠了，因為比值決定了方向，也就是主軸的方向。$I_2$、$I_3$ 也一樣做。

不同主值的主軸，**互相正交**。

> 【課本補充】互相正交的證明在 §11.7 (pp. 438–439)。

---

## 6. 老師的思考問題

[▶ 41:23](https://youtu.be/xtLxrmAGpeo?t=2483)

從一個角度看，只能得到比值很合理：如果 $\left(1, -1, 3\right)$ 是解，兩邊乘 2，$\left(2, -2, 6\right)$ 也是解。

> **問**：但是有**三個**方程式，解**三個**未知數，自由度是 $3 - 3 = 0$，應該可以唯一決定。為什麼不行？

這一集老師沒有給答案，請大家回去想。

**老師在第 89 集的回答** [▶ 12:52](https://youtu.be/oRrIL4P4lFI?t=772)：三個方程式裡，有一個是「假的」。在 89 的正立方體例題裡，第三個方程式可以由前兩個相加得到，沒有給新的限制。真正的限制只有兩個，自由度是 $3 - 2 = 1$，所以只能得到比值。

老師接著追問：**為什麼**剛好會少一個？

> 以下**不是逐字稿內容**，是依第 2 步的條件推論的：
>
> 因為我們選的 $\lambda$，剛好讓行列式等於零。行列式等於零，就表示至少有一個方程式可以由其他方程式組合出來。
>
> 如果三個方程式真的獨立，行列式就不是零，唯一的解是 $a = b = c = 0$，沒有用。

---

## 7. 一頁速查表

| 概念 / 主題 | 核心公式或結論 | 關鍵推導 / 物理意義 |
|---|---|---|
| 轉換矩陣 | $\lambda_{ij} = \hat e_i{}'\cdot\hat e_j$，$\lambda^T = \lambda^{-1}$ | 行和列都是互相正交的單位向量 |
| 向量的轉換 | $A' = \lambda A$ | 一個角標，一個 $\lambda$ |
| 二階張量的轉換 | $I' = \lambda I\lambda^T$ | 兩個角標，兩個 $\lambda$ |
| 純量 | 座標軸轉動時不變 | 向量的一個分量不是純量 |
| 對角化 | 把座標軸轉到主軸上 | $I$ 是實對稱，一定做得到 |
| 主值 | $\det\left(I - \lambda\,1\right) = 0$ 的三個解 | 要有非零的本徵向量 |
| 主軸 | 主值代回去，解 $a : b : c$ | 只能得到比值，因為方程式不獨立 |

---

## 8. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 解主值和主軸的步驟 | 第 89 集：舉例求解 |
| 主軸 | 以後的運動方程會大大簡化 |

---

## 附：本集一句話總結

> **先解行列式得到三個主值，再代回去得到三個主軸；把座標軸轉到主軸上，轉動慣量就對角化了。**

---

*筆記依據林立教授「理論力學（二）」13-3 錄影逐字稿（whisper large-v3-turbo，45:46）、黑板影格與 `Thornton & Marion`（5th ed.）§11.5、§11.7 整理。*
