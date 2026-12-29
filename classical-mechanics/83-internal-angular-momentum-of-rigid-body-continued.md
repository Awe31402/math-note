---
course: 理論力學（二）（中興大學物理系，林立）
episode: 83
lecture: 12-2（剛體的內角動量，續）
date: —
video: https://youtu.be/196qyvkp42o
notes: 課本 `Thornton & Marion` Ch. 11 §11.4, Eqs. (11.19)–(11.22b) (pp. 420–422)
---

# 第 83 集 · 12-2：剛體的內角動量（續） [▶ 影片](https://youtu.be/196qyvkp42o)

← 上一集：[82](82-internal-angular-momentum-of-rigid-body.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[84](84-consistency-check-of-internal-angular-momentum.md) →

> **課程**：理論力學（二）（Classical Mechanics II），國立中興大學物理系 — 第 83 集
> **講者**：林立教授
> **來源**：YouTube 錄影逐字稿（21:41，whisper large-v3-turbo）＋ 黑板影格核對 ＋ 課本 `Thornton & Marion`（5th ed.）§11.4, Eqs. (11.19)–(11.22b), pp. 420–422
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「剛體」聽成「鋼體」、「轉動慣量」聽成「轉動貫量／灌量／萬量」、「實對稱」聽成「十對稱」、「實數」聽成「十數」、「Hermitian（厄米特）」聽成「厄密特／厄米特」、「對角化」聽成「對焦化」、「質心」聽成「直心」、「平移」聽成「平易」、「快慢」聽成「快難」、「Kronecker delta」聽成「Chronical Delta」、「$I_{ij}$」聽成「IJ／IIJ」等。老師板書未發言時段的字幕為雜訊，沒有使用。以下正文依黑板影格還原，不再逐處標註。

> 這一集接續第 82 集未完的推導：用 Kronecker delta 技巧把內角動量的第 $i$ 個分量 $L_i$ 整理成 $L_i = \sum_{j=1}^3 I_{ij}\omega_j$，確認出現的正是同一個二階**轉動慣量張量** $\overleftrightarrow{I}$，得到不依賴座標系的 $\vec L_{\text{內}} = \overleftrightarrow{I}\cdot\vec\omega$。最後點出剛體運動複雜的關鍵原因：**一般而言，$\vec L_{\text{內}}$ 與 $\vec\omega$ 不在同一個方向上**。

---

## 目錄

- [0. 這堂課怎麼進行](#0-這堂課怎麼進行)
- [1. 接續上集：由分量式湊出轉動慣量張量](#1-接續上集由分量式湊出轉動慣量張量)
- [2. 三種等價寫法與並向量內積驗算](#2-三種等價寫法與並向量內積驗算)
- [3. 實對稱矩陣必可對角化](#3-實對稱矩陣必可對角化)
- [4. 核心物理結論：內角動量與角速度一般不同向](#4-核心物理結論內角動量與角速度一般不同向)
- [5. 一頁速查表](#5-一頁速查表)
- [6. 與後續集數的連結](#6-與後續集數的連結)

---

## 0. 這堂課怎麼進行

| 步驟 | 影片 | 對應課本（Thornton & Marion 5th ed.） |
|---|---|---|
| 複習上集內角動量分量式 $L_i$ | [▶ 00:00](https://youtu.be/196qyvkp42o?t=0) | Eq. (11.19) (p. 420) |
| 用 Kronecker delta 推導 $L_i = \sum_{j=1}^3 I_{ij}\omega_j$ | [▶ 07:30](https://youtu.be/196qyvkp42o?t=450) | Eq. (11.20a) (p. 420) |
| 核對 $I_{ij}$ 與內動能推導結果完全一致 | [▶ 10:06](https://youtu.be/196qyvkp42o?t=606) | Eq. (11.10) (p. 417) |
| 分量式、矩陣式、無座標式 $\vec L_{\text{內}} = \overleftrightarrow{I}\cdot\vec\omega$ | [▶ 13:13](https://youtu.be/196qyvkp42o?t=793) | Eqs. (11.20b)–(11.22b) (pp. 420–422) |
| 實對稱方陣為 Hermitian 特例、必可對角化 | [▶ 16:50](https://youtu.be/196qyvkp42o?t=1010) | §11.5 (p. 424) |
| 強調一般而言 $\vec L_{\text{內}}$ 與 $\vec\omega$ 不同向 | [▶ 19:02](https://youtu.be/196qyvkp42o?t=1142) | §11.4 (pp. 420–421) |

---

## 1. 接續上集：由分量式湊出轉動慣量張量

[▶ 00:00](https://youtu.be/196qyvkp42o?t=0)

第 82 集將內角動量 $\vec L_{\text{內}}$ 展開成體座標系基底 $\hat e_i$ 的形式，停在：

$$
\vec L_{\text{內}} = \sum_{i=1}^3 \left[\sum_\alpha m_\alpha \left(\omega_i \sum_k x_{\alpha k}^2 - x_{\alpha i}\sum_j \omega_j x_{\alpha j}\right)\right] \hat e_i
$$

括號裡乘上 $\hat e_i$ 的係數，就是 $\vec L_{\text{內}}$ 在體座標系的第 $i$ 個分量，簡記為 $L_i$（暫時省略「內」字）[▶ 02:52](https://youtu.be/196qyvkp42o?t=172)：

$$
L_i = \sum_\alpha m_\alpha \left(\omega_i \sum_k x_{\alpha k}^2 - \sum_j x_{\alpha i} x_{\alpha j}\omega_j\right)
$$

### 逐步化簡（與內動能相同的 Kronecker delta 技巧）

[▶ 07:30](https://youtu.be/196qyvkp42o?t=450)

1. **改寫第一項的 $\omega_i$**：第一項裡 $\omega_i$ 還沒有對 $j$ 求和，故意利用恆等式 $\omega_i = \sum_j \delta_{ij}\omega_j$ 寫進來：

   $$
   L_i = \sum_\alpha m_\alpha \left(\sum_j \delta_{ij}\sum_k x_{\alpha k}^2\,\omega_j - \sum_j x_{\alpha i}x_{\alpha j}\omega_j\right)
   $$

2. **合併對 $j$ 的求和並提出共同因子 $\omega_j$**：

   $$
   L_i = \sum_\alpha m_\alpha \sum_j \left(\delta_{ij}\sum_k x_{\alpha k}^2 - x_{\alpha i}x_{\alpha j}\right)\omega_j
   $$

3. **交換求和順序（先對 $\alpha$、再對 $j$）**：

   $$
   L_i = \sum_{j=1}^3 \left[\sum_\alpha m_\alpha \left(\delta_{ij}\sum_k x_{\alpha k}^2 - x_{\alpha i}x_{\alpha j}\right)\right]\omega_j
   $$

### 核對 $I_{ij}$ 的一致性

[▶ 10:06](https://youtu.be/196qyvkp42o?t=606)

中括號裡的係數定義為 $I_{ij}$：

$$
I_{ij} \equiv \sum_\alpha m_\alpha \left(\delta_{ij}\sum_k x_{\alpha k}^2 - x_{\alpha i}x_{\alpha j}\right) = \sum_\alpha m_\alpha \left(\delta_{ij}\left\lvert\vec r_\alpha\right\rvert^2 - x_{\alpha i}x_{\alpha j}\right) \qquad \left(i, j = 1, 2, 3\right)
$$

與第 81 集從**內動能**推導出來的轉動慣量張量分量**完全一模一樣**！剛體的轉動慣量同時出現在內動能與內角動量中，而且表達式完全一致（課本 Eq. (11.20a), p. 420）：

$$
\boxed{L_i = \sum_{j=1}^3 I_{ij}\omega_j \qquad \left(i = 1, 2, 3\right)}
$$

---

## 2. 三種等價寫法與並向量內積驗算

[▶ 13:13](https://youtu.be/196qyvkp42o?t=793)

上面的分量式代表 3 個方程（$i = 1, 2, 3$），合寫成**矩陣乘法**與**不依賴座標系的張量內積**，共有三種等價寫法：

1. **分量式**：

   $$
   L_i = \sum_{j=1}^3 I_{ij}\omega_j \qquad \left(i = 1, 2, 3\right)
   $$

2. **矩陣式（體座標系）**：

   $$
   \begin{pmatrix}L_1 \\ L_2 \\ L_3\end{pmatrix} = \begin{pmatrix}I_{11} & I_{12} & I_{13} \\ I_{21} & I_{22} & I_{23} \\ I_{31} & I_{32} & I_{33}\end{pmatrix}\begin{pmatrix}\omega_1 \\ \omega_2 \\ \omega_3\end{pmatrix}
   $$

3. **無座標張量式**（課本 Eq. (11.20b), p. 420）：

   $$
   \boxed{\vec L_{\text{內}} = \overleftrightarrow{I}\cdot\vec\omega}
   $$

**並向量內積驗算** [▶ 15:18](https://youtu.be/196qyvkp42o?t=918)：將 $\overleftrightarrow{I} = \sum_i\sum_j I_{ij}\,\hat e_i\hat e_j$ 與 $\vec\omega = \sum_k \omega_k\hat e_k$ 代入，依「靠近誰就和誰取內積」規則（右邊的 $\hat e_j$ 與 $\vec\omega$ 取內積）：

$$
\overleftrightarrow{I}\cdot\vec\omega = \sum_{i,j} I_{ij}\,\hat e_i\left(\hat e_j\cdot\vec\omega\right) = \sum_i \left(\sum_j I_{ij}\omega_j\right)\hat e_i
$$

比較等式兩邊 $\vec L_{\text{內}} = \sum_i L_i\hat e_i$ 的各基底分量，立刻得到 $L_i = \sum_j I_{ij}\omega_j$。

黑板上同時在 $\vec L_{\text{內}} = \overleftrightarrow{I}\cdot\vec\omega$ 下方附記了內動能與內角動量的直接關係（課本 Eqs. (11.22a)–(11.22b), pp. 421–422）：

$$
KE_{\text{內}} = \frac{1}{2}\,\vec\omega\cdot\overleftrightarrow{I}\cdot\vec\omega = \frac{1}{2}\,\vec\omega\cdot\vec L_{\text{內}}
$$

> （註：黑板最右側另留有「習題 11.1, 11.2, 11.12, 11.13」字樣，本集影片未口頭提及。）

---

## 3. 實對稱矩陣必可對角化

[▶ 16:50](https://youtu.be/196qyvkp42o?t=1010)

由 $I_{ij}$ 的定義顯然可見 $I_{ij} = I_{ji}$，且所有元素皆為實數，因此它對應的 $3\times 3$ 矩陣是**實對稱方陣（real symmetric matrix）**：

- 實對稱方陣是 **Hermitian（厄米特）方陣**的特例（當 Hermitian 方陣的所有元素皆取實數時，共軛轉置就退化為轉置）。
- 數學上可以證明：任意 $n$ 階 Hermitian 方陣一定能夠被**對角化（diagonalizable）**，因此任意 $n$ 階實對稱方陣也一定可以被對角化。
- 【口頭】老師說明此定理的證明需較多線性代數背景，本課不展開，有興趣的同學可參考老師《物理數學（四）》教學影片中「十三之幾」的部分 [▶ 17:22](https://youtu.be/196qyvkp42o?t=1042)。
- **為什麼關心可對角化？** 一旦對角化，9 個分量中有 6 個變成 0，只剩對角線 3 個非零元素，將大幅簡化剛體運動的分析。

---

## 4. 核心物理結論：內角動量與角速度一般不同向

[▶ 19:02](https://youtu.be/196qyvkp42o?t=1142)

老師在黑板上用紅字特別框出剛體運動最關鍵、也最反直覺的特徵：

> **注意：一般而言，$\vec L_{\text{內}}$ 和 $\vec\omega$ 不在同一個方向上！**

- 當我們肉眼觀察一個剛體相對於質心轉動時，感覺到的「瞬間轉軸方向」是 **$\vec\omega$ 的方向**，而不是 $\vec L_{\text{內}}$ 的方向。
- 因為 $\vec L_{\text{內}} = \overleftrightarrow{I}\cdot\vec\omega$ 中間夾了一個二階張量 $\overleftrightarrow{I}$（而非純量），除非 $\overleftrightarrow{I}$ 具有高度對稱性（或 $\vec\omega$ 恰好沿著特定主軸），否則矩陣乘上向量後方向會被偏轉，使得 $\vec L_{\text{內}}$ 與 $\vec\omega$ **不平行**。
- 這正是剛體運動比一般點粒子與普物定軸轉動複雜許多的核心原因之一。

> 【課本補充】課本 §11.4 (p. 421, Fig. 11-4) 用兩個質量點固定在無質量輕桿兩端、繞傾斜軸旋轉的啞鈴例子，具體展示了 $\vec L$ 與 $\vec\omega$ 夾角不為零、$\vec L$ 隨轉動而繞 $\vec\omega$ 畫圓錐的現象。

---

## 5. 一頁速查表

| 概念 / 主題 | 核心公式或結論 | 關鍵推導 / 物理意義 |
|---|---|---|
| 內角動量分量式 | $L_i = \sum_{j=1}^3 I_{ij}\omega_j$ | 用 $\omega_i = \sum_j\delta_{ij}\omega_j$ 合併，出現同一個 $I_{ij}$ |
| 內角動量張量式 | $\vec L_{\text{內}} = \overleftrightarrow{I}\cdot\vec\omega$ | 不依賴座標系；以並向量內積展開即還原分量式 |
| 內動能與內角動量關係 | $KE_{\text{內}} = \frac{1}{2}\,\vec\omega\cdot\vec L_{\text{內}}$ | 將 $\vec L_{\text{內}} = \overleftrightarrow{I}\cdot\vec\omega$ 代入 $\frac{1}{2}\vec\omega\cdot\overleftrightarrow{I}\cdot\vec\omega$ |
| 實對稱性與對角化 | $I_{ij} = I_{ji} \in \mathbb{R}$ | Hermitian 方陣特例，必可對角化，9 個分量可化簡為 3 個 |
| 方向關係 | 一般而言 $\vec L_{\text{內}} \nparallel \vec\omega$ | 瞬間轉軸方向是 $\vec\omega$；二階張量 $\overleftrightarrow{I}$ 作用會改變向量方向 |

---

## 6. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 結尾提及「上面一個問題」（自洽性檢驗） | 第 84 集（12-2.5 補充說明）：驗證 $\left(\frac{d\vec L_{\text{內}}}{dt}\right)_f = \left(\frac{d\vec L_{\text{內}}}{dt}\right)_r + \vec\omega\times\vec L_{\text{內}}$ |
| 轉動慣量張量分量 $I_{ij}$ | 第 85 集：實際計算均勻正立方體與平面單擺的轉動慣量矩陣 |
| 實對稱方陣必可對角化 | 第 86–89 集：正式引入轉動慣量的**主值**與**主軸**，並教如何求主值與主軸方向 |

---

## 附：本集一句話總結

> **剛體的內角動量滿足 $\vec L_{\text{內}} = \overleftrightarrow{I}\cdot\vec\omega$，所出現的正是同一個實對稱轉動慣量張量 $\overleftrightarrow{I}$；也正因它是張量而非純量，一般情況下 $\vec L_{\text{內}}$ 與轉軸方向 $\vec\omega$ 並不平行。**

---

*筆記依據林立教授「理論力學（二）」12-2 錄影逐字稿（whisper large-v3-turbo，21:41）、黑板影格與 `Thornton & Marion`（5th ed.）§11.4 整理。*
