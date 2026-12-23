---
course: 理論力學（二）（中興大學物理系，林立）
episode: 85
lecture: 12-3（剛體的轉動慣量）
date: —
video: https://youtu.be/_A4YgikbgRY
notes: 課本 `Thornton & Marion` Ch. 11 §11.3, Eqs. (11.14)–(11.15), Example 11.3, Fig. 11-3 (pp. 418–419)
---

# 第 85 集 · 12-3：剛體的轉動慣量 [▶ 影片](https://youtu.be/_A4YgikbgRY)

← 上一集：[84](84-consistency-check-of-internal-angular-momentum.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[86](86-rigid-body-review-and-principal-axes-intro.md) →

> **課程**：理論力學（二）（Classical Mechanics II），國立中興大學物理系 — 第 85 集
> **講者**：林立教授
> **來源**：YouTube 錄影逐字稿（50:58，whisper large-v3-turbo）＋ 黑板影格核對 ＋ 課本 `Thornton & Marion`（5th ed.）§11.3, Eqs. (11.14)–(11.15), Example 11.3, Fig. 11-3, pp. 418–419
> **標記說明**：
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「剛體」聽成「鋼體」、「轉動慣量」聽成「轉動貫量／灌量／萬量」、「質心」聽成「直心／指形／紙心」、「$\rho$」聽成「Rho / row / roll」、「單擺／平面擺」聽成「單板／平面板」、「例題」聽成「立體／立体」、「啞指標」聽成「亞巴／亞八」、「奇函數」聽成「積函數」、「實對稱」聽成「十對稱」、「二階張量」聽成「二屆張量／二界丈量」、「投機取巧」聽成「投機取消」、「$I_{11}$」聽成「IEE／I1」等。老師板書未發言時段的字幕為雜訊，沒有使用。以下正文依黑板影格還原，不再逐處標註。

> 這一集透過三個具體例題示範如何計算剛體的轉動慣量張量 $\overleftrightarrow{I}$：(1) **均勻正立方體，原點在頂角**（非對角）；(2) **均勻正立方體，原點在質心**（自然對角化，引出「主軸」概念）；(3) **無質量細繩平面單擺，原點在支點**（7 個分量為零，解釋為何高中與普物看不出轉動慣量是張量）。最後留下關鍵思考問題：單擺原點不在質心，為何還能寫 $\vec L = \overleftrightarrow{I}\cdot\vec\omega$？

---

## 目錄

- [0. 這堂課怎麼進行](#0-這堂課怎麼進行)
- [1. 連續質量分布的轉動慣量積分式](#1-連續質量分布的轉動慣量積分式)
- [2. 例題一：均勻正立方體（原點在頂角）](#2-例題一均勻正立方體原點在頂角)
- [3. 例題二：均勻正立方體（原點在質心）與主軸初探](#3-例題二均勻正立方體原點在質心與主軸初探)
- [4. 例題三：平面單擺（原點在天花板支點）](#4-例題三平面單擺原點在天花板支點)
- [5. 為何普物常讓人誤以為轉動慣量是純量？](#5-為何普物常讓人誤以為轉動慣量是純量)
- [6. 結尾思考問題](#6-結尾思考問題)
- [7. 一頁速查表](#7-一頁速查表)
- [8. 與後續集數的連結](#8-與後續集數的連結)

---

## 0. 這堂課怎麼進行

| 步驟 | 影片 | 對應課本（Thornton & Marion 5th ed.） |
|---|---|---|
| 離散求和轉連續體積分式 | [▶ 00:00](https://youtu.be/_A4YgikbgRY?t=0) | Eq. (11.15) (p. 418) |
| 例題一：均勻正立方體（原點在頂角） | [▶ 01:04](https://youtu.be/_A4YgikbgRY?t=64) | Example 11.3, Fig. 11-3 (pp. 418–419) |
| 例題二：均勻正立方體（原點在質心） | [▶ 12:37](https://youtu.be/_A4YgikbgRY?t=757) | 課本後段改用平行軸定理處理 |
| 物理不依賴座標系 $\Rightarrow$ 選好座標系與主軸概念 | [▶ 25:10](https://youtu.be/_A4YgikbgRY?t=1510) | §11.5 (p. 424) |
| 例題三：平面單擺（原點在支點） | [▶ 32:30](https://youtu.be/_A4YgikbgRY?t=1950) | 類似 Example 11.4 (pp. 422–424)，課本多一個桿中點的質點 $m_2$ |
| 比較「純對角」與「單位矩陣倍數」，解釋普物印象 | [▶ 42:20](https://youtu.be/_A4YgikbgRY?t=2540) | — |
| 思考問題：原點不在質心為何還能用 $\vec L = \overleftrightarrow{I}\cdot\vec\omega$？ | [▶ 48:00](https://youtu.be/_A4YgikbgRY?t=2880) | 見第 86 集解答 |

---

## 1. 連續質量分布的轉動慣量積分式

[▶ 02:37](https://youtu.be/_A4YgikbgRY?t=157)

對於由離散點粒子組成的剛體，轉動慣量分量為：

$$
I_{ij} = \sum_\alpha m_\alpha \left(\delta_{ij}\sum_k x_{\alpha k}^2 - x_{\alpha i}x_{\alpha j}\right)
$$

若剛體的質量是**連續分布**（質量密度 $\rho\left(\vec r\right)$），將其虛擬地無限細分成體積趨近於 $0^+$ 的微小立方塊 $d^3 r = dx_1\,dx_2\,dx_3$，每小塊質量 $dm = \rho\,d^3 r$，求和即轉為體積分（課本 Eq. (11.15), p. 418）：

$$
\boxed{I_{ij} = \iiint_V \rho\left(\vec r\right)\left(\delta_{ij}\sum_k x_k^2 - x_i x_j\right) dx_1\,dx_2\,dx_3}
$$

---

## 2. 例題一：均勻正立方體（原點在頂角）

[▶ 01:04](https://youtu.be/_A4YgikbgRY?t=64)

考慮一個邊長為 $b$、質量密度 $\rho = \text{常數}$ 的均勻正立方體（總質量 $M = \rho b^3$）。故意將體座標系原點 $O$ 放在**其中一個頂角**（而非質心），三條相鄰邊分別沿著 $x_1, x_2, x_3$ 正軸，故積分範圍為 $0 \le x_1, x_2, x_3 \le b$（對應課本 Example 11.3, Fig. 11-3, pp. 418–419）。

### 計算對角元 $I_{11}$

$i = j = 1$ 時，$\delta_{11} = 1$，$\left(x_1^2 + x_2^2 + x_3^2\right) - x_1^2 = x_2^2 + x_3^2$：

$$
\begin{aligned}
I_{11} &= \rho \int_0^b dx_1 \int_0^b dx_2 \int_0^b dx_3 \left(x_2^2 + x_3^2\right) \\
&= \rho \left[\left(\int_0^b dx_1\right)\left(\int_0^b x_2^2\,dx_2\right)\left(\int_0^b dx_3\right) + \left(\int_0^b dx_1\right)\left(\int_0^b dx_2\right)\left(\int_0^b x_3^2\,dx_3\right)\right] \\
&= \rho \left(b\cdot\frac{b^3}{3}\cdot b + b\cdot b\cdot\frac{b^3}{3}\right) = \frac{2}{3}\rho b^5 = \frac{2}{3} M b^2
\end{aligned}
$$

由正立方體三個座標軸的地位完全平等（對稱性），無需重複計算：

$$
I_{11} = I_{22} = I_{33} = \frac{2}{3} M b^2
$$

### 計算非對角元 $I_{12}$

[▶ 08:21](https://youtu.be/_A4YgikbgRY?t=501)

$i = 1, j = 2$ 時，$\delta_{12} = 0$，被積函數僅剩 $-x_1 x_2$：

$$
I_{12} = -\rho \left(\int_0^b x_1\,dx_1\right)\left(\int_0^b x_2\,dx_2\right)\left(\int_0^b dx_3\right) = -\rho\cdot\frac{b^2}{2}\cdot\frac{b^2}{2}\cdot b = -\frac{1}{4}\rho b^5 = -\frac{1}{4} M b^2
$$

（檢查量綱：$\rho b^5 = \left(\rho b^3\right)b^2 = M b^2$，為「質量 $\times$ 長度平方」，正確。）

由實對稱性（$I_{ij} = I_{ji}$）及三個軸的對稱性，六個非對角元全相等：

$$
I_{12} = I_{21} = I_{13} = I_{31} = I_{23} = I_{32} = -\frac{1}{4} M b^2
$$

### 結果矩陣

$$
\boxed{\overleftrightarrow{I} \ \longrightarrow\ M b^2 \begin{pmatrix}\frac{2}{3} & -\frac{1}{4} & -\frac{1}{4} \\ -\frac{1}{4} & \frac{2}{3} & -\frac{1}{4} \\ -\frac{1}{4} & -\frac{1}{4} & \frac{2}{3}\end{pmatrix}}
$$

---

## 3. 例題二：均勻正立方體（原點在質心）與主軸初探

[▶ 12:37](https://youtu.be/_A4YgikbgRY?t=757)

現在將同一個均勻正立方體的體座標系原點移到**質心**（立方體幾何中心 $\left(\frac{b}{2}, \frac{b}{2}, \frac{b}{2}\right)$），三個座標軸仍分別垂直穿過三個面的中心。此時積分上下限變為：

$$
-\frac{b}{2} \le x_1, x_2, x_3 \le \frac{b}{2}
$$

（老師提到其中涉及的平行軸定理之後再說。）

### 計算對角元 $I_{11}$

[▶ 15:28](https://youtu.be/_A4YgikbgRY?t=928)

與例題一相同，$I_{11} = \rho \int_{-b/2}^{b/2} dx_1 \int_{-b/2}^{b/2} dx_2 \int_{-b/2}^{b/2} dx_3 \left(x_2^2 + x_3^2\right)$。因為 $x_2, x_3$ 是積分啞指標，兩項積分值完全相等，可算一項再乘以 $2$：

$$
I_{11} = 2\rho \left(\int_{-b/2}^{b/2} dx_1\right)\left(\int_{-b/2}^{b/2} x_2^2\,dx_2\right)\left(\int_{-b/2}^{b/2} dx_3\right)
$$

（老師一開始漏寫 $\rho$ 造成量綱不對，隨即自行更正補回 [▶ 17:02](https://youtu.be/_A4YgikbgRY?t=1022)。）

黑板寫出的算式結果為 $I_{11} = I_{22} = I_{33} = \frac{1}{3}\rho b^5 = \frac{1}{3} M b^2$。

> 以下**不是逐字稿內容**，是依微積分與平行軸定理驗算推論的（**板書算術勘誤**）：
>
> 精確計算 $\int_{-b/2}^{b/2} x_2^2\,dx_2$ 得：
> $$
> \left.\frac{x_2^3}{3}\right\rvert_{-b/2}^{b/2} = \frac{1}{3}\left[\left(\frac{b}{2}\right)^3 - \left(-\frac{b}{2}\right)^3\right] = \frac{1}{3}\cdot\frac{2b^3}{8} = \frac{b^3}{12}
> $$
> 代回乘上 $2\rho b^2$ 應得：
> $$
> I_{11} = 2\rho\cdot b \cdot \frac{b^3}{12}\cdot b = \frac{1}{6}\rho b^5 = \frac{1}{6} M b^2
> $$
> 亦可用平行軸定理從例題一（頂角原點）交叉驗算：頂角與質心到 $x_1$ 軸的垂直距離平方為 $\left(\frac{b}{2}\right)^2 + \left(\frac{b}{2}\right)^2 = \frac{1}{2}b^2$，故 $I_{11}^{\text{CM}} = I_{11}^{\text{頂角}} - M\left(\frac{1}{2}b^2\right) = \left(\frac{2}{3} - \frac{1}{2}\right) M b^2 = \frac{1}{6} M b^2$。黑板計算該步少除了因子 $2$，寫成 $\frac{1}{3} M b^2$；但本例要說明的「對角化與三軸相等」性質完全不受此係數影響。

### 計算非對角元 $I_{12}$

[▶ 19:35](https://youtu.be/_A4YgikbgRY?t=1175)

$$
I_{12} = -\rho \left(\int_{-b/2}^{b/2} x_1\,dx_1\right)\left(\int_{-b/2}^{b/2} x_2\,dx_2\right)\left(\int_{-b/2}^{b/2} dx_3\right) = 0
$$

因為積分區間 $\left[-\frac{b}{2}, \frac{b}{2}\right]$ 對原點對稱，而被積函數 $x_1$（以及 $x_2$）皆為**奇函數**，積分為 $0$（「一個 $0$ 就把整個殺掉了，兩個 $0$ 更不得了」）。

由對稱性，六個非對角元全為零：$I_{12} = I_{21} = I_{13} = I_{31} = I_{23} = I_{32} = 0$。

### 結果矩陣（已對角化）

$$
\boxed{\overleftrightarrow{I} \ \longrightarrow\ M b^2 \begin{pmatrix}\frac{1}{6} & 0 & 0 \\ 0 & \frac{1}{6} & 0 \\ 0 & 0 & \frac{1}{6}\end{pmatrix} \qquad \text{（黑板板書為 } \frac{1}{3} M b^2\text{）}}
$$

### 由此引出的重要觀念：主軸與主軸座標系

[▶ 25:10](https://youtu.be/_A4YgikbgRY?t=1510)

- 物理定律具有客觀實在性，分析剛體運動的最終物理結論**不依賴座標系的選取**。
- 既然怎麼選座標系結論都一樣，我們當然要「合法地投機取巧」：選一組讓 $\overleftrightarrow{I}$ 有**最多零元素**的座標系，簡化數學式子、降低計算出錯的機率。
- 讓 $3\times 3$ 轉動慣量方陣成為**對角矩陣**（6 個非對角元全為 0）的那組體座標系，稱為**主軸座標系（principal-axis coordinate system）**，其三個座標軸方向即為該剛體的**主軸（principal axes）**。對均勻正立方體而言，通過質心且分別垂直三個面的三條軸就是主軸。

---

## 4. 例題三：平面單擺（原點在天花板支點）

[▶ 32:30](https://youtu.be/_A4YgikbgRY?t=1950)

考慮最簡單的剛體特例：**平面單擺**（擺長 $l$，忽略擺繩質量，將擺錘視為質量 $m$ 的單一質點；忽略地球自轉）。

- **體座標系設定**（故意將原點 $O$ 選在**天花板的懸掛支點**，不是質心！）：
  - $\hat e_1$：沿著擺繩由支點 $O$ 指向擺錘（隨擺錘一起擺動），故擺錘位置為 $\left(x_1, x_2, x_3\right) = \left(l, 0, 0\right)$。
  - $\hat e_2$：在擺動鉛直面內與 $\hat e_1$ 垂直（亦隨擺錘一起擺動）。
  - $\hat e_3 = \hat e_1\times\hat e_2$：垂直黑板平面指出來（方向恆不變）。
- 由於剛體只由**一個質點**組成，公式中對 $\alpha$ 的求和只剩一項，直接寫為 $I_{ij} = m\left(\delta_{ij} r^2 - x_i x_j\right)$：
  - $I_{11} = m\left(x_2^2 + x_3^2\right) = 0$
  - $I_{22} = m\left(x_1^2 + x_3^2\right) = m l^2$
  - $I_{33} = m\left(x_1^2 + x_2^2\right) = m l^2$
  - 非對角元 $I_{12} = -m x_1 x_2 = 0$，$I_{23} = -m x_2 x_3 = 0$，$I_{13} = -m x_1 x_3 = 0$。

因此轉動慣量矩陣高達 **7 個元素為零**：

$$
\boxed{\overleftrightarrow{I} \ \longrightarrow\ \begin{pmatrix}0 & 0 & 0 \\ 0 & m l^2 & 0 \\ 0 & 0 & m l^2\end{pmatrix}}
$$

在平面擺動過程中，角速度永遠沿 $\hat e_3$ 方向（$\vec\omega = \pm\omega\hat e_3$，即 $\omega_1 = \omega_2 = 0$）。代入 $\vec L = \overleftrightarrow{I}\cdot\vec\omega$：

$$
\begin{pmatrix}L_1 \\ L_2 \\ L_3\end{pmatrix} = \begin{pmatrix}0 & 0 & 0 \\ 0 & m l^2 & 0 \\ 0 & 0 & m l^2\end{pmatrix}\begin{pmatrix}0 \\ 0 \\ \omega_3\end{pmatrix} = \begin{pmatrix}0 \\ 0 \\ m l^2 \omega_3\end{pmatrix}
$$

即 $L_1 = L_2 = 0$，$L_3 = m l^2 \omega_3$，角動量與角速度完全同方向，看起來跟純量乘向量毫無差別！

---

## 5. 為何普物常讓人誤以為轉動慣量是純量？

[▶ 42:20](https://youtu.be/_A4YgikbgRY?t=2540)

老師對比例題二與例題三，歸納出三種層次的對角矩陣，說明為何高中物理與大一普物從來沒有讓學生感覺到「轉動慣量其實是二階張量」：

| 情況 | 轉動慣量矩陣形態 | $\vec L$ 與 $\vec\omega$ 是否平行？ | 是否顯現二階張量特性？ |
|---|---|---|---|
| **一般對角化**（三主值不相等） | $\operatorname{diag}\left(1, 2, 2.5\right)$ | 只有當 $\vec\omega$ 恰好沿某主軸時平行；**任意方向轉動時不平行** | **會顯現**（方向偏折） |
| **高度對稱／徹底對角化**（例題二均勻正立方體對質心） | $c \begin{pmatrix}1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1\end{pmatrix}$（單位矩陣倍數） | **任何方向的 $\vec\omega$ 都與 $\vec L$ 平行** | 隱藏起來，表現如純量 |
| **特殊轉軸配合**（例題三單擺與普物定軸轉動） | $\operatorname{diag}\left(0, ml^2, ml^2\right)$ 且 $\vec\omega = \omega_3\hat e_3$ | 該特定轉軸下平行 | 隱藏起來，表現如純量 |

---

## 6. 結尾思考問題

[▶ 48:00](https://youtu.be/_A4YgikbgRY?t=2880)

> **老師留給同學的思考題**：我們先前推導 $\vec L_{\text{內}} = \overleftrightarrow{I}\cdot\vec\omega$ 時，前提是把**體參考系的原點設在剛體的質心**，總角動量的四項中才會有兩項為零、乾淨拆成 $\vec L_{CM} + \vec L_{\text{內}}$。但在例題三（平面單擺）裡，體參考系的原點設在天花板支點、**不是質心**，已經違反了當初的前提條件——那我憑什麼在這裡還可以寫出 $\vec L = \overleftrightarrow{I}\cdot\vec\omega$？

此問題由老師在下一集完整解答（見[第 86 集 §1–§3](86-rigid-body-review-and-principal-axes-intro.md#1-上次的思考問題)：支點為固定點且與慣性系原點重合，$\vec R = \vec 0$、$\dot{\vec R}_f = \vec 0$，故慣性系總角動量直接滿足 $\vec L' = \overleftrightarrow{I}\cdot\vec\omega$）。

---

## 7. 一頁速查表

| 概念 / 主題 | 核心公式或結論 | 關鍵推導 / 物理意義 |
|---|---|---|
| 連續體轉動慣量 | $I_{ij} = \iiint_V \rho\left(\delta_{ij}\sum_k x_k^2 - x_i x_j\right) d^3 r$ | 將離散點粒子求和轉為體積分 |
| 均勻立方體（頂角為原點） | $I_{ii} = \frac{2}{3}Mb^2$，$I_{ij} = -\frac{1}{4}Mb^2$（$i\neq j$） | 三軸地位平等，非對角元不為零 |
| 均勻立方體（質心為原點） | $I_{ii} = \frac{1}{6}Mb^2$（黑板誤算為 $\frac{1}{3}Mb^2$），$I_{ij} = 0$（$i\neq j$） | 對稱區間奇函數積分為 $0$；已對角化且正比於單位方陣 |
| 平面單擺（支點為原點） | $\overleftrightarrow{I} = \operatorname{diag}\left(0, ml^2, ml^2\right)$ | 單一質點 $\left(l, 0, 0\right)$；$\vec\omega = \omega_3\hat e_3 \Rightarrow L_3 = ml^2\omega_3$ |
| 主軸座標系 | 使 $\overleftrightarrow{I}$ 為對角矩陣的體座標系 | 物理結論不依賴座標系，選主軸可大幅簡化計算 |

---

## 8. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 結尾思考問題（原點不在質心） | 第 86 集 §§1–3：以固定點條件正式回答並釐清 $\vec L'$ 與 $\vec L_{\text{內}}$ 的差別 |
| 主軸與主軸座標系 | 第 86–89 集：正式定義主值與主軸，推導座標旋轉變換並求解任意剛體的主值與主軸方向 |

---

## 附：本集一句話總結

> **同一塊均勻正立方體，原點放頂角會有六個非對角元，移到質心並沿對稱軸就自動對角化；而單擺等高對稱特例，正是普物讓人誤以為轉動慣量只是純量的原因。**

---

*筆記依據林立教授「理論力學（二）」12-3 錄影逐字稿（whisper large-v3-turbo，50:58）、黑板影格與 `Thornton & Marion`（5th ed.）§11.3 整理。*
