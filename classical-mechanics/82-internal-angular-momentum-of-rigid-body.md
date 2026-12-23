---
course: 理論力學（二）（中興大學物理系，林立）
episode: 82
lecture: 12-1（剛體的內角動量）
date: —
video: https://youtu.be/jJGuhtqF2tA
notes: 課本 `Thornton & Marion` Ch. 11 §11.3–11.4 (pp. 415–420)
---

# 第 82 集 · 12-1：剛體的內角動量 [▶ 影片](https://youtu.be/jJGuhtqF2tA)

← 上一集：[81](81-internal-kinetic-energy-of-rigid-body.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[83](83-internal-angular-momentum-of-rigid-body-continued.md) →

> **課程**：理論力學（二）（Classical Mechanics II），國立中興大學物理系 — 第 82 集
> **講者**：林立教授
> **來源**：YouTube 錄影逐字稿（52:57，whisper large-v3-turbo）＋ 黑板影格核對 ＋ 課本 `Thornton & Marion`（5th ed.）§11.3–11.4, pp. 415–420
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「剛體」聽成「鋼體」、「質心」聽成「直心／執心／執行」、「轉動慣量」聽成「轉動貫量／灌量／冠量」、「並向量」聽成「病向量」、「並矢」聽成「病史」、「假想力」聽成「可視力／加上力」、「非慣性系」聽成「飛冠性性」、「純量」聽成「存量／純亮」、「$\hat e_1,\hat e_2,\hat e_3$」聽成「11、12、13」、「基底向量」聽成「基地向量」、「磁化」聽成「詞化」、「Kronecker delta」聽成「Chronica Delta」、「角動量」聽成「腳動量」等。老師寫黑板、不說話的時段，字幕是雜訊，沒有使用。以下正文依黑板影格還原，不再逐處標註。

> 這一集先複習內動能，說明**轉動慣量** $\overleftrightarrow{I}$ 是一個**二階張量**，並教它怎麼和向量取內積。接著推導總角動量：體參考系的原點設在質心時，$\vec L' = \vec L_{CM} + \vec L_{\text{內}}$。最後開始把內角動量 $\vec L_{\text{內}}$ 寫成分量，下一集完成。

---

## 目錄

- [0. 這堂課怎麼進行](#0-這堂課怎麼進行)
- [1. 複習：內動能](#1-複習內動能)
- [2. 二階張量和並向量](#2-二階張量和並向量)
- [3. 不依賴座標系，又可以寫成分量](#3-不依賴座標系又可以寫成分量)
- [4. 總角動量的拆解](#4-總角動量的拆解)
- [5. 內角動量的分量式](#5-內角動量的分量式)
- [6. 一頁速查表](#6-一頁速查表)
- [7. 與後續集數的連結](#7-與後續集數的連結)

---

## 0. 這堂課怎麼進行

| 步驟 | 影片 | 對應課本（Thornton & Marion 5th ed.） |
|---|---|---|
| 複習：內動能 | [▶ 00:00](https://youtu.be/jJGuhtqF2tA?t=0) | Eqs. (11.6)–(11.11) (pp. 416–417) |
| 二階張量和並向量 | [▶ 10:17](https://youtu.be/jJGuhtqF2tA?t=617) | 課本只用分量式 |
| 不依賴座標系 | [▶ 20:00](https://youtu.be/jJGuhtqF2tA?t=1200) | — |
| 總角動量的拆解 | [▶ 32:30](https://youtu.be/jJGuhtqF2tA?t=1950) | Eq. (11.4) (p. 415) |
| 內角動量的分量式 | [▶ 43:23](https://youtu.be/jJGuhtqF2tA?t=2603) | Eqs. (11.17)–(11.19) (p. 420) |

> **符號**（同課本）：有一撇 $'$ 是相對於慣性系，沒有一撇是相對於體參考系。$\alpha$ 是粒子的編號，$i$、$j$、$k$ 是分量的編號。$\hat e_1,\hat e_2,\hat e_3$ 是**體座標系**的單位向量。黑板的 $KE$ 是動能，課本寫 $T$。

---

## 1. 複習：內動能

[▶ 00:00](https://youtu.be/jJGuhtqF2tA?t=0)

把體參考系的原點設在質心，總動能就拆成兩項：

$$
KE' = KE_{CM} + KE_{\text{內}}
$$

質心的平移沒什麼好研究的，我們關心的是相對於質心的轉動，也就是**內動能**：

$$
\begin{aligned}
KE_{\text{內}} &= \sum_\alpha\frac12m_\alpha\left\lvert\vec\omega\times\vec r_\alpha\right\rvert^2 && \text{（1）不依賴座標系} \\
&= \frac12\sum_{i,j}\omega_iI_{ij}\omega_j && \text{（2）分量式} \\
&= \frac12\begin{pmatrix}\omega_1 & \omega_2 & \omega_3\end{pmatrix}\begin{pmatrix}I_{11} & I_{12} & I_{13} \\ I_{21} & I_{22} & I_{23} \\ I_{31} & I_{32} & I_{33}\end{pmatrix}\begin{pmatrix}\omega_1 \\ \omega_2 \\ \omega_3\end{pmatrix} && \text{（3）矩陣式} \\
&= \frac12\,\vec\omega\cdot\overleftrightarrow{I}\cdot\vec\omega && \text{（4）又不依賴座標系}
\end{aligned}
$$

其中 $\vec\omega = \sum_i\omega_i\hat e_i$，$\vec r_\alpha = \sum_ix_{\alpha i}\hat e_i$，而**轉動慣量**的第 $ij$ 個分量是

$$
\boxed{I_{ij} = \sum_\alpha m_\alpha\left(\delta_{ij}\sum_kx_{\alpha k}^2 - x_{\alpha i}x_{\alpha j}\right) = \sum_\alpha m_\alpha\left(\delta_{ij}\left\lvert\vec r_\alpha\right\rvert^2 - x_{\alpha i}x_{\alpha j}\right)}
$$

$\delta_{ij}$ 是 Kronecker delta：$i = j$ 時是 1，$i \neq j$ 時是 0。

黑板上還寫了：$I_{ij} = I_{ji}$，所以這個方陣是**實對稱**的，一定可以對角化；而且 $I_{ii} \geq 0$。

> **老師留的問題** [▶ 06:41](https://youtu.be/jJGuhtqF2tA?t=401)：體參考系是「高度的非慣性系」，會多出很多假想力。為什麼還要自找麻煩，用它來分析剛體？老師說，先把問題留在腦袋裡，後面會慢慢看到。
>
> 以下**不是逐字稿內容**，是依 $I_{ij}$ 的公式推論的：在體座標系裡，每個粒子的 $x_{\alpha i}$ 都不變，所以 $I_{ij}$ 是**常數**。換成慣性系，$x_{\alpha i}$ 會隨時間變，$I_{ij}$ 也就會變，很難算。

---

## 2. 二階張量和並向量

[▶ 10:17](https://youtu.be/jJGuhtqF2tA?t=617)

「幾階」就是有「幾重方向性」：

| 量 | 階數 | 三維空間的分量數 |
|---|---|---|
| 純量 | 0 | $3^0 = 1$ |
| 向量 | 1 | $3^1 = 3$ |
| 轉動慣量 | 2 | $3^2 = 9$ |

二階張量的符號是雙箭頭 $\overleftrightarrow{I}$，表示有兩個方向性。

【口頭】其他會遇到張量的地方 [▶ 03:36](https://youtu.be/jJGuhtqF2tA?t=216)：非各向同性介質的介電常數和磁性、電磁波的動量流密度、流體力學，都有二階張量。廣義相對論的時空曲率是四階張量。

**並向量（dyad）** [▶ 11:49](https://youtu.be/jJGuhtqF2tA?t=709)：把兩個向量直接並排，寫成 $\vec A\vec B$，中間沒有點，也沒有叉。這樣就做出一個二階張量。

用九個並向量 $\hat e_i\hat e_j$ 當基底，轉動慣量寫成

$$
\overleftrightarrow{I} = I_{11}\,\hat e_1\hat e_1 + I_{12}\,\hat e_1\hat e_2 + \cdots + I_{33}\,\hat e_3\hat e_3 = \sum_{i,j}I_{ij}\,\hat e_i\hat e_j
$$

**和向量取內積的規則** [▶ 13:23](https://youtu.be/jJGuhtqF2tA?t=803)：靠近誰，就和誰取內積。

$$
\boxed{\left(\vec A\vec B\right)\cdot\vec C = \vec A\left(\vec B\cdot\vec C\right), \qquad \vec D\cdot\left(\vec A\vec B\right) = \left(\vec D\cdot\vec A\right)\vec B}
$$

結果都是向量。

**驗證（4）等於（2）。** 老師請大家自己算一次。先算右邊的內積，用 $\hat e_j\cdot\hat e_k = \delta_{jk}$：

$$
\overleftrightarrow{I}\cdot\vec\omega = \sum_{i,j}I_{ij}\,\hat e_i\left(\hat e_j\cdot\vec\omega\right) = \sum_{i,j}I_{ij}\,\omega_j\,\hat e_i
$$

再和左邊的 $\vec\omega$ 取內積：

$$
\vec\omega\cdot\overleftrightarrow{I}\cdot\vec\omega = \sum_{i,j}I_{ij}\,\omega_j\left(\vec\omega\cdot\hat e_i\right) = \sum_{i,j}\omega_iI_{ij}\omega_j
$$

乘上 $\frac12$，就是（2）。

---

## 3. 不依賴座標系，又可以寫成分量

[▶ 20:00](https://youtu.be/jJGuhtqF2tA?t=1200)

老師一再強調的觀念：

> 純量、向量、二階張量，一旦定義清楚，就**獨立於座標系而存在**。但是有必要時，又可以寫成**任何一個座標系的分量式**。兩件事不衝突。

例子：兩個向量的內積 [▶ 26:43](https://youtu.be/jJGuhtqF2tA?t=1603)。

$$
\vec A\cdot\vec B \equiv \underbrace{\lvert\vec A\rvert\lvert\vec B\rvert\cos\theta}_{\text{不依賴座標系}} = \underbrace{A_1B_1 + A_2B_2 + A_3B_3}_{\text{某個直角座標系的分量式}}
$$

內動能也一樣：第 1 節的（1）和（4）不依賴座標系，（2）和（3）是體座標系的分量式。

---

## 4. 總角動量的拆解

[▶ 32:30](https://youtu.be/jJGuhtqF2tA?t=1950)

剛體相對於慣性系的總角動量：

$$
\vec L' = \sum_\alpha\vec r_\alpha{}'\times\vec p_\alpha{}' = \sum_\alpha\vec r_\alpha{}'\times m_\alpha\vec V_{\alpha f}
$$

**第 1 步：代入位置和速度。** 位置是 $\vec r_\alpha{}' = \vec R + \vec r_\alpha$，速度用第 10 章的公式：

$$
\vec V_{\alpha f} = \left(\dot{\vec R}\right)_f + \underbrace{\left(\frac{d\vec r_\alpha}{dt}\right)_{rot}}_{=\,0\text{（剛體）}} + \vec\omega\times\vec r_\alpha
$$

中間那項是零，因為剛體的粒子在體參考系裡不會動。

**第 2 步：展開成四項。**

$$
\begin{aligned}
\vec L' ={}& \sum_\alpha\vec R\times m_\alpha\left(\dot{\vec R}\right)_f + \left(\sum_\alpha m_\alpha\vec r_\alpha\right)\times\left(\dot{\vec R}\right)_f \\
&+ \vec R\times\left[\vec\omega\times\left(\sum_\alpha m_\alpha\vec r_\alpha\right)\right] + \sum_\alpha\vec r_\alpha\times m_\alpha\left(\vec\omega\times\vec r_\alpha\right)
\end{aligned}
$$

**第 3 步：把體參考系的原點設在質心。** 根據質心的定義：

$$
\sum_\alpha m_\alpha\vec r_\alpha = 0
$$

所以中間兩項都是零。剩下的兩項，物理意義很清楚。用 $M = \sum_\alpha m_\alpha$：

$$
\boxed{\vec L' = \underbrace{M\vec R_{CM}\times\vec V_{CM}}_{\vec L_{CM}} + \underbrace{\sum_\alpha\vec r_\alpha\times m_\alpha\left(\vec\omega\times\vec r_\alpha\right)}_{\vec L_{\text{內}}}}
$$

| 項 | 意義 |
|---|---|
| $\vec L_{CM}$ | 把質心當成一個點粒子，它相對於慣性系的角動量 |
| $\vec L_{\text{內}}$ | 所有粒子相對於質心的角動量總和 |

【口頭】「內角動量」是老師自己取的名字，和「內動能」對應。

> $\vec L_{\text{內}}$ 裡好像沒有速度？其實有：$\vec\omega\times\vec r_\alpha$ 就是第 $\alpha$ 個粒子相對於質心的**速度** [▶ 43:23](https://youtu.be/jJGuhtqF2tA?t=2603)。

> 【課本補充】課本說，參考點 $O$ 有兩種重要的選法：剛體上有固定點時，選那個固定點；沒有固定點時，選質心 (p. 420)。

---

## 5. 內角動量的分量式

[▶ 44:59](https://youtu.be/jJGuhtqF2tA?t=2699)

從現在起不管 $\vec L_{CM}$，只看 $\vec L_{\text{內}}$。

**第 1 步：展開三重外積。** 用 $\vec A\times\left(\vec B\times\vec A\right) = \vec B\lvert\vec A\rvert^2 - \vec A\left(\vec A\cdot\vec B\right)$：

$$
\vec L_{\text{內}} = \sum_\alpha m_\alpha\left[\vec\omega\left\lvert\vec r_\alpha\right\rvert^2 - \vec r_\alpha\left(\vec\omega\cdot\vec r_\alpha\right)\right]
$$

這一式還不依賴座標系，就是課本 Eq. (11.18) (p. 420)。

**第 2 步：代入體座標系的分量。**

$$
\vec L_{\text{內}} = \sum_\alpha m_\alpha\left[\sum_jx_{\alpha j}^2\sum_i\omega_i\hat e_i - \sum_j\omega_jx_{\alpha j}\sum_ix_{\alpha i}\hat e_i\right]
$$

**第 3 步：提出共同的 $\hat e_i$，把對 $i$ 的求和移到最外面。**

$$
\boxed{\vec L_{\text{內}} = \sum_i\left[\sum_\alpha m_\alpha\left(\omega_i\sum_jx_{\alpha j}^2 - x_{\alpha i}\sum_j\omega_jx_{\alpha j}\right)\right]\hat e_i}
$$

這一堂講到這裡下課。

> 【課本補充】課本的下一步，是用 $\omega_i = \sum_j\delta_{ij}\omega_j$ 把兩項合併，得到 $L_i = \sum_jI_{ij}\omega_j$，也就是 $\vec L = \overleftrightarrow{I}\cdot\vec\omega$，Eq. (11.20) (p. 420)。

---

## 6. 一頁速查表

| 概念 / 主題 | 核心公式或結論 | 關鍵推導 / 物理意義 |
|---|---|---|
| 內動能 | $KE_{\text{內}} = \frac12\,\vec\omega\cdot\overleftrightarrow{I}\cdot\vec\omega$ | $= \frac12\sum_{i,j}\omega_iI_{ij}\omega_j$ |
| 轉動慣量 | $I_{ij} = \sum_\alpha m_\alpha\left(\delta_{ij}\left\lvert\vec r_\alpha\right\rvert^2 - x_{\alpha i}x_{\alpha j}\right)$ | 二階張量，九個分量，實對稱 |
| 並向量 | $\overleftrightarrow{I} = \sum_{i,j}I_{ij}\,\hat e_i\hat e_j$ | 兩個向量並排，沒有點也沒有叉 |
| 並向量的內積 | $\left(\vec A\vec B\right)\cdot\vec C = \vec A\left(\vec B\cdot\vec C\right)$ | 靠近誰就和誰內積 |
| 總角動量 | $\vec L' = \vec L_{CM} + \vec L_{\text{內}}$ | 原點設在質心，$\sum_\alpha m_\alpha\vec r_\alpha = 0$ |
| 內角動量 | $\vec L_{\text{內}} = \sum_\alpha m_\alpha\left[\vec\omega\left\lvert\vec r_\alpha\right\rvert^2 - \vec r_\alpha\left(\vec\omega\cdot\vec r_\alpha\right)\right]$ | 三重外積公式 |

---

## 7. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 內角動量的分量式 | 第 83 集：剛體的內角動量（續） |
| 轉動慣量 $\overleftrightarrow{I}$ | 第 85 集：剛體的轉動慣量 |

---

## 附：本集一句話總結

> **原點設在質心，剛體的角動量就乾淨地拆成兩份：質心的，和相對於質心轉動的；後面這一份，也要用轉動慣量來寫。**

---

*筆記依據林立教授「理論力學（二）」12-1 錄影逐字稿（whisper large-v3-turbo，52:57）、黑板影格與 `Thornton & Marion`（5th ed.）§11.3–11.4 整理。*
