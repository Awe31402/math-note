---
course: 理論力學（二）（中興大學物理系，林立）
episode: 86
lecture: 13-1（剛體性質的複習與補充）
date: —
video: https://youtu.be/AlaeNx5xl-A
notes: 課本 `Thornton & Marion` Ch. 11 §11.4–11.5 (pp. 419–426)
---

# 第 86 集 · 13-1：剛體性質的複習與補充 [▶ 影片](https://youtu.be/AlaeNx5xl-A)

← 上一集：[85](85-inertia-tensor-of-rigid-body.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[87](87-principal-moments-and-principal-axes.md) →

> **課程**：理論力學（二）（Classical Mechanics II），國立中興大學物理系 — 第 86 集
> **講者**：林立教授
> **來源**：YouTube 錄影逐字稿（51:45，whisper large-v3-turbo）＋ 黑板影格核對 ＋ 課本 `Thornton & Marion`（5th ed.）§11.4–11.5, pp. 419–426
> **標記說明**：
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「剛體」聽成「鋼體／剛提」、「質心」聽成「直心／直性／直星／指星／執行」、「單擺」聽成「單板」、「主值」聽成「儲持／主持／主直」、「例題」聽成「立體」、「轉動慣量」聽成「轉動貫量」、「三重積」聽成「三重機」、「複數」聽成「負數」、「輻角」聽成「浮角／幅角／辅角」、「實對稱」聽成「十對稱」、「實數」聽成「十數」、「鉛錘」聽成「牽錘」、「Hermitian」聽成「厄米特」、「Euler 角」聽成「Oiler 角」等。以下正文依黑板影格還原，不再逐處標註。

> 這一集先回答上次的思考問題：體參考系的原點**不在質心**，還能用 $\vec L = \overleftrightarrow{I}\cdot\vec\omega$ 嗎？答案是**一般不行，但有例外**，例如繞著固定點轉動。接著補充證明：換參考點，角速度 $\vec\omega$ 不變。最後開始新主題：轉動慣量的**主值**與**主軸**。

---

## 目錄

- [0. 這堂課怎麼進行](#0-這堂課怎麼進行)
- [1. 上次的思考問題](#1-上次的思考問題)
- [2. 什麼時候可以例外](#2-什麼時候可以例外)
- [3. 用在單擺上](#3-用在單擺上)
- [4. 質心和其他點當原點](#4-質心和其他點當原點)
- [5. 證明：換參考點，角速度不變](#5-證明換參考點角速度不變)
- [6. 主值與主軸是什麼](#6-主值與主軸是什麼)
- [7. 一頁速查表](#7-一頁速查表)
- [8. 與後續集數的連結](#8-與後續集數的連結)

---

## 0. 這堂課怎麼進行

| 步驟 | 影片 | 對應課本（Thornton & Marion 5th ed.） |
|---|---|---|
| 上次的思考問題 | [▶ 00:31](https://youtu.be/AlaeNx5xl-A?t=31) | §11.4 (p. 420) |
| 什麼時候可以例外 | [▶ 09:02](https://youtu.be/AlaeNx5xl-A?t=542) | §11.4 (p. 420) |
| 用在單擺上 | [▶ 14:58](https://youtu.be/AlaeNx5xl-A?t=898) | 類似 Example 11.4 (pp. 422–424) |
| 質心和其他點當原點 | [▶ 25:32](https://youtu.be/AlaeNx5xl-A?t=1532) | — |
| 換參考點，角速度不變 | [▶ 30:55](https://youtu.be/AlaeNx5xl-A?t=1855) | — |
| 主值與主軸 | [▶ 44:15](https://youtu.be/AlaeNx5xl-A?t=2655) | §11.5 (pp. 424–425) |

> **符號**：有一撇 $'$ 是慣性系；$\vec R$ 是體參考系原點在慣性系的位置。**例外**：第 6 節的 $I'_{ij}$，那一撇是指**另一組體座標系**，不是慣性系。

---

## 1. 上次的思考問題

[▶ 00:31](https://youtu.be/AlaeNx5xl-A?t=31)

上次的例題是平面單擺：忽略擺繩的質量，剛體只剩一個點粒子，就是擺錘，質量 $m$，擺長 $l$。體參考系的原點設在**天花板的支點**，不是質心，甚至在剛體的外面。

> **問**：這樣還有 $\vec L = \overleftrightarrow{I}\cdot\vec\omega$ 嗎？如果沒有，算 $\overleftrightarrow{I}$ 還有意義嗎？

**一般來說，沒有。** 原點不在質心時，$\sum_\alpha m_\alpha\vec r_\alpha \neq 0$，所以總角動量 $\vec L'$ 的四項不能簡化，也拆不成 $\vec L_{CM} + \vec L_{\text{內}}$（見[第 82 集](82-internal-angular-momentum-of-rigid-body.md#4-總角動量的拆解)）。

**但是有例外。** 在某些特殊情況下，$\vec L = \overleftrightarrow{I}\cdot\vec\omega$ 還是成立。只是這時的 $\vec L$ **不會是** $\vec L_{\text{內}}$，因為參考點不是質心。

---

## 2. 什麼時候可以例外

[▶ 09:02](https://youtu.be/AlaeNx5xl-A?t=542)

> **條件**：在某個瞬間，剛體相對於「那個點」是在做**轉動**，也就是剛體各點到「那個點」的距離不變。

為什麼看距離？轉動時 $\frac{d\vec r}{dt} = \vec\omega\times\vec r$，兩邊和 $\vec r$ 取內積：

$$
\vec r\cdot\frac{d\vec r}{dt} = \frac{d}{dt}\left(\frac12\lvert\vec r\rvert^2\right) = \vec r\cdot\left(\vec\omega\times\vec r\right) = 0 \quad\Longrightarrow\quad \lvert\vec r\rvert = \text{常數}
$$

這時可以想像把剛體**擴大**，讓「那個點」也黏在剛體上，跟著一起動。所以它有資格當體參考系的原點。

---

## 3. 用在單擺上

[▶ 14:58](https://youtu.be/AlaeNx5xl-A?t=898)

擺錘到支點的距離永遠是 $l$，所以支點有資格當原點。這題還有一個特色：體參考系和慣性系的**原點重合** [▶ 19:16](https://youtu.be/AlaeNx5xl-A?t=1156)：

$$
\vec R = 0, \qquad \left(\dot{\vec R}\right)_f = 0 \quad\Longrightarrow\quad \vec r_\alpha{}' = \vec r_\alpha
$$

所以總角動量是

$$
\vec L' = \sum_\alpha m_\alpha\vec r_\alpha\times\left(\frac{d\vec r_\alpha}{dt}\right)_f = \sum_\alpha m_\alpha\vec r_\alpha\times\left[\underbrace{\left(\frac{d\vec r_\alpha}{dt}\right)_{rot}}_{0} + \vec\omega\times\vec r_\alpha\right]
$$

接下來的推導和以前完全一樣：

$$
\boxed{\vec L' = \sum_\alpha m_\alpha\vec r_\alpha\times\left(\vec\omega\times\vec r_\alpha\right) = \overleftrightarrow{I}\cdot\vec\omega}
$$

所以上次先算 $\overleftrightarrow{I}$ 是有意義的。注意左邊是總角動量 $\vec L'$，不是 $\vec L_{\text{內}}$。

> 以下**不是逐字稿內容**，是依 $\vec L'$ 的四項推論的。兩件事要分開看：
>
> - **只要**剛體繞那個點轉動，$\sum_\alpha m_\alpha\vec r_\alpha\times\left(\vec\omega\times\vec r_\alpha\right) = \overleftrightarrow{I}\cdot\vec\omega$ 就成立。這是「相對於那個點」的角動量。
> - 要讓它等於**慣性系的總角動量** $\vec L'$，那個點還要**固定不動**，而且就是慣性系的原點，像單擺的支點這樣。

> 【課本補充】課本的說法是：剛體有固定點時，原點選那個固定點；沒有固定點時，原點選質心 (p. 420)。

---

## 4. 質心和其他點當原點

[▶ 25:32](https://youtu.be/AlaeNx5xl-A?t=1532)

剛體任何兩點的距離 $\lvert\vec r_i - \vec r_j\rvert$ 都不變，所以

- **質心**總是可以當原點。就算質心在剛體外面，例如圓環，它還是跟著剛體一起動。選質心還有很大的好處：$\vec L'$ 可以簡化。以後分析剛體，原點都選質心。
- **剛體上的任何一點**也有資格當原點。剛體相對於這一點，也總是在做轉動。只是 $\vec L'$ 不能簡化。

---

## 5. 證明：換參考點，角速度不變

[▶ 30:55](https://youtu.be/AlaeNx5xl-A?t=1855)

> **性質**：剛體相對於質心的角速度是 $\vec\omega$，那麼同一瞬間，相對於剛體上任何其他點的角速度也是 $\vec\omega$。

這就是第 80 集的性質三，那裡用[向量證明](80-rigid-body-definition-and-properties.md#6-證明性質三換參考點也一樣)。這一集改用**複數**證明。

把轉動平面當成複數平面，原點放在質心 $CM$。在很短的 $\Delta t$ 裡，剛體轉了 $\Delta\theta$。距離不變，輻角都增加 $\Delta\theta$：

| 點 | 原來 | $\Delta t$ 之後 |
|---|---|---|
| 剛體上某一點 | $re^{i\alpha}$ | $re^{i\left(\alpha + \Delta\theta\right)}$ |
| 新的參考點 $O$ | $\rho e^{i\beta}$ | $\rho e^{i\left(\beta + \Delta\theta\right)}$ |

相對於 $O$ 的位置，是兩個相減：

$$
re^{i\alpha} - \rho e^{i\beta} \quad\longrightarrow\quad re^{i\left(\alpha + \Delta\theta\right)} - \rho e^{i\left(\beta + \Delta\theta\right)}
$$

$$
\boxed{= \left(re^{i\alpha} - \rho e^{i\beta}\right)e^{i\Delta\theta}}
$$

乘上 $e^{i\Delta\theta}$，就是長度不變，輻角增加 $\Delta\theta$。所以相對於 $O$，也是轉了同樣的 $\Delta\theta$，角速度 $\lim_{\Delta t\to0}\frac{\Delta\theta}{\Delta t}$ 相同，方向也相同。

---

## 6. 主值與主軸是什麼

[▶ 44:15](https://youtu.be/AlaeNx5xl-A?t=2655)

轉動慣量 $\overleftrightarrow{I}$ 獨立於座標系。選了一組體座標系，才寫成三階方陣：

$$
\overleftrightarrow{I} \ \longrightarrow\ \begin{pmatrix}I_{11} & I_{12} & I_{13} \\ I_{21} & I_{22} & I_{23} \\ I_{31} & I_{32} & I_{33}\end{pmatrix}, \qquad I_{ij} = \sum_\alpha m_\alpha\left(\delta_{ij}\sum_kx_{\alpha k}^2 - x_{\alpha i}x_{\alpha j}\right)
$$

**它一定可以對角化。** 每個元素都是實數，而且 $I_{ij} = I_{ji}$，所以是**實對稱方陣**，也就是 Hermitian 方陣的特例。Hermitian 方陣有這些性質：

- 本徵值都是實數。
- 不同本徵值的本徵向量互相正交。
- 所有本徵向量合起來是完備的，所以一定可以對角化。

**換一組座標系，數值會變。** 把座標軸轉一下，同一個 $\overleftrightarrow{I}$ 的分量變成 $I'_{ij}$。我們希望找到一組座標軸，讓方陣剛好是對角的：

$$
\boxed{\begin{pmatrix}I'_{11} & I'_{12} & I'_{13} \\ I'_{21} & I'_{22} & I'_{23} \\ I'_{31} & I'_{32} & I'_{33}\end{pmatrix} = \begin{pmatrix}I_1 & 0 & 0 \\ 0 & I_2 & 0 \\ 0 & 0 & I_3\end{pmatrix}}
$$

| 名詞 | 意思 |
|---|---|
| **主值**（principal moments of inertia） | 對角線上的 $I_1, I_2, I_3$，也就是三個本徵值。都是實數，而且 $\geq 0$ |
| **主軸**（principal axes） | 讓方陣變成對角的那一組座標軸 |

**好處**：九個分量只剩下三個，以後的運動方程會簡單很多。

> 【課本補充】用主軸當座標軸，$L_i = I_i\omega_i$，$T_{rot} = \frac12\sum_iI_i\omega_i^2$，Eqs. (11.34)–(11.35) (p. 424)。

---

## 7. 一頁速查表

| 概念 / 主題 | 核心公式或結論 | 關鍵推導 / 物理意義 |
|---|---|---|
| 原點不在質心 | 一般拆不成 $\vec L_{CM} + \vec L_{\text{內}}$ | $\sum_\alpha m_\alpha\vec r_\alpha \neq 0$ |
| 例外的條件 | 剛體繞那個點轉動 | 各點到那個點的距離不變 |
| 單擺 | $\vec L' = \overleftrightarrow{I}\cdot\vec\omega$ | 支點不動，$\vec R = 0$ |
| 換參考點 | $\vec\omega$ 不變 | 提出共同的 $e^{i\Delta\theta}$ |
| 可以對角化 | $\overleftrightarrow{I}$ 是實對稱方陣 | Hermitian 方陣的特例 |
| 主值、主軸 | 對角元素 $I_1,I_2,I_3$，和對應的座標軸 | 九個分量變成三個 |

---

## 8. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 主值與主軸 | 第 87、88 集：轉動慣量的主值與主軸 |
| 實際計算主值和主軸 | 第 89 集：求解轉動慣量之主值和主軸方向 |

---

## 附：本集一句話總結

> **原點最好選質心；有固定點時，也可以選固定點。再把座標軸轉到主軸上，轉動慣量就只剩三個數字。**

---

*筆記依據林立教授「理論力學（二）」13-1 錄影逐字稿（whisper large-v3-turbo，51:45）、黑板影格與 `Thornton & Marion`（5th ed.）§11.4–11.5 整理。*
