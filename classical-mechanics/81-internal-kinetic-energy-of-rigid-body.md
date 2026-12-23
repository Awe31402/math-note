---
course: 理論力學（二）（中興大學物理系，林立）
episode: 81
lecture: 11-3（剛體的內動能）
date: —
video: https://youtu.be/6yTdGICIapY
notes: 課本 `Thornton & Marion` Ch. 11 §§11.2–11.3, Eqs. (11.4)–(11.13a) (pp. 415–417)
---

# 第 81 集 · 11-3：剛體的內動能 [▶ 影片](https://youtu.be/6yTdGICIapY)

← 上一集：[80](80-rigid-body-definition-and-properties.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[82](82-internal-angular-momentum-of-rigid-body.md) →

> **課程**：理論力學（二）（Classical Mechanics II），國立中興大學物理系 — 第 81 集
> **講者**：林立教授
> **來源**：YouTube 錄影逐字稿（62:23，whisper large-v3-turbo）＋ 黑板影格核對 ＋ 課本 `Thornton & Marion`（5th ed.）§§11.2–11.3, Eqs. (11.4)–(11.13a), pp. 415–417
> **標記說明**：
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「剛體」聽成「鋼體」、「質心」聽成「直心／指形／執行／巨星」、「轉動慣量」聽成「轉動貫量／冠量／萬量」、「點粒子」聽成「點例子」、「第 $\alpha$ 個」聽成「Dα個」、「一撇」聽成「一片／一匹」、「啞指標」聽成「亞指標／亞巴」、「Kronecker delta」聽成「Chronica Delta / 跨人口Delta」、「二階張量」聽成「二節張量／二截這樣的量」、「$KE'$」聽成「K1一片／KEEP」、「三重積」聽成「三重級／三重机」等。老師板書未發言時段的字幕為雜訊，沒有使用。以下正文依黑板影格還原，不再逐處標註。

> 這一集正式展開剛體運動學的核心推導：利用剛體在體參考系中「$\left(\frac{d\vec r_\alpha}{dt}\right)_r = 0$」的特性，將總動能拆解為三項；接著說明為何要把體參考系原點選在**質心**（消去交叉項，使兩項分別對應質心動能與**內動能** $KE_{\text{內}}$）；最後將 $KE_{\text{內}}$ 展開成體座標系分量式，透過 Kronecker delta 技巧正式推導出**轉動慣量張量（inertia tensor）** $I_{ij}$ 的表達式。

---

## 目錄

- [0. 這堂課怎麼進行](#0-這堂課怎麼進行)
- [1. 複習：體參考系與固定系的微分轉換](#1-複習體參考系與固定系的微分轉換)
- [2. 剛體的總動能拆解與為何將原點設在質心](#2-剛體的總動能拆解與為何將原點設在質心)
- [3. 內動能的向量化簡](#3-內動能的向量化簡)
- [4. 展開為體座標系分量式與啞指標技巧](#4-展開為體座標系分量式與啞指標技巧)
- [5. 推導出轉動慣量張量與三種等價寫法](#5-推導出轉動慣量張量與三種等價寫法)
- [6. 一頁速查表](#6-一頁速查表)
- [7. 與後續集數的連結](#7-與後續集數的連結)

---

## 0. 這堂課怎麼進行

| 步驟 | 影片 | 對應課本（Thornton & Marion 5th ed.） |
|---|---|---|
| 複習剛體統一角速度與體參考系概念 | [▶ 00:00](https://youtu.be/6yTdGICIapY?t=0) | §11.1–11.2 (pp. 412–415) |
| 複習固定系與轉動系的時間微分公式 | [▶ 03:08](https://youtu.be/6yTdGICIapY?t=188) | §10.2, §11.2, Eq. (11.4) (p. 415) |
| 剛體粒子速度公式與總動能展開 | [▶ 10:51](https://youtu.be/6yTdGICIapY?t=651) | Eq. (11.5) (p. 416) |
| 原點設在質心的兩大好處：$KE' = KE_{CM} + KE_{\text{內}}$ | [▶ 21:00](https://youtu.be/6yTdGICIapY?t=1260) | Eqs. (11.6a)–(11.6b) (p. 416) |
| 內動能向量恆等式化簡 | [▶ 32:28](https://youtu.be/6yTdGICIapY?t=1948) | Eq. (11.7) (p. 416) |
| 強調向量獨立於座標系，代入體座標系分量 | [▶ 39:55](https://youtu.be/6yTdGICIapY?t=2395) | Eq. (11.8) (p. 416) |
| 引入 Kronecker delta 合併為雙重求和 | [▶ 52:20](https://youtu.be/6yTdGICIapY?t=3140) | Eq. (11.9) (p. 417) |
| 定義轉動慣量分量 $I_{ij}$ 與矩陣／張量記法 | [▶ 59:42](https://youtu.be/6yTdGICIapY?t=3582) | Eqs. (11.10)–(11.13a) (p. 417) |

> **符號約定（遵循課本）**：有一撇 $'$ 表示相對於**固定參考系**（慣性系，下標 $f$）；沒有一撇表示相對於**剛體體參考系**（轉動參考系，下標 $r$）。$\alpha$ 為組成剛體的點粒子編號（質量 $m_\alpha$），$i, j, k \in \{1, 2, 3\}$ 為三維直角座標的分量指標。課本動能記為 $T$，黑板記為 $KE$。

---

## 1. 複習：體參考系與固定系的微分轉換

[▶ 00:00](https://youtu.be/6yTdGICIapY?t=0)

上一集證明了剛體所有粒子具有**統一角速度** $\vec\omega$，且換剛體上任一點當參考點時 $\vec\omega$ 皆相同。由此自然引出**體參考系（body frame）**：

- 體參考系像雙胞胎一樣「黏在剛體上」，剛體怎麼平移與轉動，體參考系的座標軸就跟著怎麼平移與轉動。
- 一般剛體都會相對於慣性系轉動，所以體參考系本質上就是第 10 章的**轉動參考系**（高度的非慣性系）。

設 $\vec R$ 為固定參考系（慣性系）原點指向體參考系原點的位置向量，剛體中第 $\alpha$ 個點粒子相對於固定系與體參考系的位置向量分別為 $\vec r_\alpha{}'$ 與 $\vec r_\alpha$（滿足 $\vec r_\alpha{}' = \vec R + \vec r_\alpha$）。直接套用第 10 章推導過的轉換公式 [▶ 04:41](https://youtu.be/6yTdGICIapY?t=281)：

1. **對位置向量**：

   $$
   \left(\frac{d\vec r_\alpha{}'}{dt}\right)_f = \left(\frac{d\vec R}{dt}\right)_f + \left(\frac{d\vec r_\alpha}{dt}\right)_r + \vec\omega\times\vec r_\alpha
   $$

2. **對任意非位置向量 $\vec Q$**：

   $$
   \left(\frac{d\vec Q}{dt}\right)_f = \left(\frac{d\vec Q}{dt}\right)_r + \vec\omega\times\vec Q
   $$

3. **特例 $\vec Q = \vec\omega$**：因 $\vec\omega\times\vec\omega = \vec 0$，故 $\left(\frac{d\vec\omega}{dt}\right)_f = \left(\frac{d\vec\omega}{dt}\right)_r$，日後直接寫 $\dot{\vec\omega}$ 而不必區分相對於哪個參考系 [▶ 06:16](https://youtu.be/6yTdGICIapY?t=376)。

---

## 2. 剛體的總動能拆解與為何將原點設在質心

[▶ 10:51](https://youtu.be/6yTdGICIapY?t=651)

### 2.1 剛體的速度簡化公式

因為是**剛體**，第 $\alpha$ 個點粒子與體參考系原點都固定在剛體上，彼此之間沒有相對運動，因此

$$
\left(\frac{d\vec r_\alpha}{dt}\right)_r = \vec 0
$$

於是第 $\alpha$ 個粒子相對於慣性系的速度 $\vec V_{\alpha f} \equiv \left(\frac{d\vec r_\alpha{}'}{dt}\right)_f$ 簡化為（課本 Eq. (11.4), p. 415）：

$$
\boxed{\vec V_{\alpha f} = \left(\dot{\vec R}\right)_f + \vec\omega\times\vec r_\alpha}
$$

老師強調：這一式**只對剛體適用**；若是一般會形變的點粒子系統，$\left(\frac{d\vec r_\alpha}{dt}\right)_r$ 不可省略 [▶ 16:11](https://youtu.be/6yTdGICIapY?t=971)。

### 2.2 展開總動能（原點尚未指定）

剛體相對於慣性系的總動能 $KE'$ 為所有粒子動能之和：

$$
KE' = \sum_\alpha \frac{1}{2} m_\alpha \left\lvert\vec V_{\alpha f}\right\rvert^2 = \sum_\alpha \frac{1}{2} m_\alpha \left[\left(\dot{\vec R}\right)_f + \vec\omega\times\vec r_\alpha\right]\cdot\left[\left(\dot{\vec R}\right)_f + \vec\omega\times\vec r_\alpha\right]
$$

展開內積（兩個平方項與兩個相同的交叉項合併消去 $\frac{1}{2}$），令剛體總質量 $M \equiv \sum_\alpha m_\alpha$，得（課本 Eq. (11.5), p. 416）[▶ 19:57](https://youtu.be/6yTdGICIapY?t=1197)：

$$
KE' = \frac{1}{2} M \left\lvert\left(\dot{\vec R}\right)_f\right\rvert^2 + \frac{1}{2}\sum_\alpha m_\alpha \left\lvert\vec\omega\times\vec r_\alpha\right\rvert^2 + \sum_\alpha m_\alpha \left(\dot{\vec R}\right)_f\cdot\left(\vec\omega\times\vec r_\alpha\right)
$$

### 2.3 與一般點粒子系統對照：為何原點設在質心？

[▶ 21:00](https://youtu.be/6yTdGICIapY?t=1260)

回顧理論力學（一）第 2 章對任意點粒子系統的結論：總動能恆等於「質心動能 $+$ 內動能（相對於質心的動能總和）」：

$$
KE' = KE_{CM} + KE_{\text{內}}, \qquad KE_{CM} = \frac{1}{2} M V_{CM}^2
$$

若體參考系的原點任意選取（不在質心上），上面展開式有**三項**，第一項不是 $KE_{CM}$，第二、三項的物理意義也不明朗。

現在**將體參考系的原點選在剛體的質心上** [▶ 25:41](https://youtu.be/6yTdGICIapY?t=1541)：

1. $\left(\dot{\vec R}\right)_f = \vec V_{CM}$，第一項立刻成為質心動能 $KE_{CM} = \frac{1}{2} M V_{CM}^2$。
2. 觀察第三項（交叉項），把與 $\alpha$ 無關的 $\left(\dot{\vec R}\right)_f$ 與 $\vec\omega$ 提出求和號外：

   $$
   \sum_\alpha m_\alpha \left(\dot{\vec R}\right)_f\cdot\left(\vec\omega\times\vec r_\alpha\right) = \left(\dot{\vec R}\right)_f\cdot\left[\vec\omega\times\left(\sum_\alpha m_\alpha\vec r_\alpha\right)\right]
   $$

   依質心定義，相對於質心的位置向量滿足 $\sum_\alpha m_\alpha\vec r_\alpha = \vec 0$，因此**交叉項恆為零**！
3. 剩餘的第二項物理意義也隨即明確——它必定就是**內動能（internal / rotational kinetic energy）**（課本 Eqs. (11.6a)–(11.6b), p. 416）：

$$
\boxed{KE' = \underbrace{\frac{1}{2} M V_{CM}^2}_{KE_{CM}} + \underbrace{\frac{1}{2}\sum_\alpha m_\alpha \left\lvert\vec\omega\times\vec r_\alpha\right\rvert^2}_{KE_{\text{內}}}}
$$

老師總結將體參考系原點設於質心的**兩大好處**：
1. 簡化數學表達式（交叉項消失）；
2. 每一項的物理意義都非常清楚。

---

## 3. 內動能的向量化簡

[▶ 32:28](https://youtu.be/6yTdGICIapY?t=1948)

此後把重心放在 $KE_{\text{內}}$，準備從中引出轉動慣量。

把 $\left\lvert\vec\omega\times\vec r_\alpha\right\rvert^2$ 寫成自己與自己的內積：

$$
\left\lvert\vec\omega\times\vec r_\alpha\right\rvert^2 = \left(\vec\omega\times\vec r_\alpha\right)\cdot\left(\vec\omega\times\vec r_\alpha\right)
$$

將第二個括號視為單一向量，運用純量三重積「點積與叉積可互換」的性質 $\left(\vec A\times\vec B\right)\cdot\vec C = \vec A\cdot\left(\vec B\times\vec C\right)$，再套用向量三重積展開公式 $\vec B\times\left(\vec A\times\vec B\right) = \vec A\lvert\vec B\rvert^2 - \vec B\left(\vec A\cdot\vec B\right)$ [▶ 35:28](https://youtu.be/6yTdGICIapY?t=2128)：

$$
\begin{aligned}
\left(\vec\omega\times\vec r_\alpha\right)\cdot\left(\vec\omega\times\vec r_\alpha\right) &= \vec\omega\cdot\left[\vec r_\alpha\times\left(\vec\omega\times\vec r_\alpha\right)\right] \\
&= \vec\omega\cdot\left[\vec\omega\left\lvert\vec r_\alpha\right\rvert^2 - \vec r_\alpha\left(\vec\omega\cdot\vec r_\alpha\right)\right] \\
&= \left\lvert\vec\omega\right\rvert^2\left\lvert\vec r_\alpha\right\rvert^2 - \left(\vec\omega\cdot\vec r_\alpha\right)^2
\end{aligned}
$$

（老師推完後笑說，其實從定義看 $\lvert\vec\omega\times\vec r_\alpha\rvert^2 = \omega^2 r_\alpha^2 \sin^2\theta = \omega^2 r_\alpha^2\left(1 - \cos^2\theta\right)$ 馬上就看出來了，不用繞一圈三重積 [▶ 37:57](https://youtu.be/6yTdGICIapY?t=2277)。）

於是內動能可寫為（課本 Eq. (11.7), p. 416）：

$$
\boxed{KE_{\text{內}} = \frac{1}{2}\sum_\alpha m_\alpha \left[\left\lvert\vec\omega\right\rvert^2\left\lvert\vec r_\alpha\right\rvert^2 - \left(\vec\omega\cdot\vec r_\alpha\right)^2\right]}
$$

---

## 4. 展開為體座標系分量式與啞指標技巧

[▶ 39:55](https://youtu.be/6yTdGICIapY?t=2395)

### 4.1 向量獨立於座標系，但可選座標系展開

老師再次強調一個極重要的觀念：$\vec\omega$ 與 $\vec r_\alpha$ 一旦定義清楚，就**獨立於任何座標系而存在**；但同時，當需要計算或化簡時，我們可以自由選擇一個有幫助的座標系，把向量寫成分量式——兩件事並不衝突。

出於後見之明（把分量放在體座標系下計算最有幫助），我們將 $\vec\omega$ 與 $\vec r_\alpha$ 用**體參考系的直角座標分量**表示（沒有一撇）：

$$
\vec\omega = \left(\omega_1, \omega_2, \omega_3\right), \qquad \vec r_\alpha = \left(x_{\alpha 1}, x_{\alpha 2}, x_{\alpha 3}\right)
$$

代入各個純量（課本 Eq. (11.8), p. 416）[▶ 46:59](https://youtu.be/6yTdGICIapY?t=2819)：

- $\left\lvert\vec\omega\right\rvert^2 = \sum_{i=1}^3 \omega_i^2$
- $\left\lvert\vec r_\alpha\right\rvert^2 = \sum_{j=1}^3 x_{\alpha j}^2$
- $\left(\vec\omega\cdot\vec r_\alpha\right)^2 = \left(\sum_{i=1}^3 \omega_i x_{\alpha i}\right)^2 = \left(\sum_{i=1}^3 \omega_i x_{\alpha i}\right)\left(\sum_{j=1}^3 \omega_j x_{\alpha j}\right) = \sum_{i,j} \omega_i \omega_j x_{\alpha i} x_{\alpha j}$

> **注意啞指標（dummy index）的規則** [▶ 47:59](https://youtu.be/6yTdGICIapY?t=2879)：把平方拆成兩個求和相乘時，兩個獨立求和**絕不能用同一個指標**，必須改寫為 $i$ 與 $j$；而求和指標只是「啞巴」，改名字不會改變式子的值。

### 4.2 用 Kronecker delta 把第一項也改寫成對 $i, j$ 的雙重求和

[▶ 52:20](https://youtu.be/6yTdGICIapY?t=3140)

目前括號裡的第二項已經是對 $i, j$ 的雙重求和，且含有 $\omega_i \omega_j$；為了把第一項也配成同樣形式，使用一個「後見之明」的恆等式（引進 Kronecker delta $\delta_{ij}$）：

$$
\sum_i \omega_i^2 = \sum_{i,j} \delta_{ij}\,\omega_i\omega_j
$$

因為 $i, j$ 都已被佔用，原本第一項裡的 $\left\lvert\vec r_\alpha\right\rvert^2 = \sum_j x_{\alpha j}^2$ 要把啞指標改名為 $k$，即 $\sum_k x_{\alpha k}^2$。於是 [▶ 54:24](https://youtu.be/6yTdGICIapY?t=3264)：

$$
KE_{\text{內}} = \frac{1}{2}\sum_\alpha m_\alpha \left[\left(\sum_{i,j} \delta_{ij}\,\omega_i\omega_j\right)\left(\sum_k x_{\alpha k}^2\right) - \sum_{i,j} \omega_i\omega_j\,x_{\alpha i}x_{\alpha j}\right]
$$

兩項現在有共同的對 $i, j$ 的雙重求和、共同的 $\omega_i$ 與共同的 $\omega_j$。將 $\sum_{i,j}$ 與 $\sum_\alpha$ 交換順序，把 $\omega_i$ 提到最左邊、$\omega_j$ 搬到最右邊（課本 Eq. (11.9), p. 417）：

$$
KE_{\text{內}} = \frac{1}{2}\sum_{i,j} \omega_i \left[\sum_\alpha m_\alpha \left(\delta_{ij}\sum_k x_{\alpha k}^2 - x_{\alpha i}x_{\alpha j}\right)\right] \omega_j
$$

再把 $\sum_\alpha$ 拆開（$\delta_{ij}$ 與 $\alpha$ 無關可提出求和外），並將 $\sum_k x_{\alpha k}^2$ 寫回 $\left\lvert\vec r_\alpha\right\rvert^2$ [▶ 59:42](https://youtu.be/6yTdGICIapY?t=3582)：

$$
KE_{\text{內}} = \frac{1}{2}\sum_{i,j} \omega_i \left(\delta_{ij}\sum_\alpha m_\alpha \left\lvert\vec r_\alpha\right\rvert^2 - \sum_\alpha m_\alpha x_{\alpha i}x_{\alpha j}\right) \omega_j
$$

---

## 5. 推導出轉動慣量張量與三種等價寫法

[▶ 59:42](https://youtu.be/6yTdGICIapY?t=3582)

將上式中間括號內的量定義為**轉動慣量張量（inertia tensor）**相對於剛體體座標系的第 $ij$ 個分量（課本 Eq. (11.10), p. 417）：

$$
\boxed{I_{ij} \equiv \sum_\alpha m_\alpha \left(\delta_{ij}\sum_k x_{\alpha k}^2 - x_{\alpha i}x_{\alpha j}\right) = \delta_{ij}\sum_\alpha m_\alpha \left\lvert\vec r_\alpha\right\rvert^2 - \sum_\alpha m_\alpha x_{\alpha i}x_{\alpha j}}
$$

由於 $i, j \in \{1, 2, 3\}$，它共有 $3^2 = 9$ 個分量：
- 純量只有 $3^0 = 1$ 個分量，向量只有 $3^1 = 3$ 個分量；
- 轉動慣量有 $3^2 = 9$ 個分量，是一個**二階張量（second-rank tensor）**，記作帶雙箭頭的 $\overleftrightarrow{I}$，代表它具有雙重方向性 [▶ 1:01:18](https://youtu.be/6yTdGICIapY?t=3678)。

在此定義下，剛體的內動能可以寫成三種等價形式（分量式、矩陣式、張量式；對應課本 Eqs. (11.11) 與 (11.13a), p. 417）：

$$
\begin{aligned}
KE_{\text{內}} &= \frac{1}{2}\sum_{i,j} \omega_i I_{ij} \omega_j \\
&= \frac{1}{2}\begin{pmatrix}\omega_1 & \omega_2 & \omega_3\end{pmatrix}\begin{pmatrix}I_{11} & I_{12} & I_{13} \\ I_{21} & I_{22} & I_{23} \\ I_{31} & I_{32} & I_{33}\end{pmatrix}\begin{pmatrix}\omega_1 \\ \omega_2 \\ \omega_3\end{pmatrix} \\
&\equiv \frac{1}{2}\,\vec\omega\cdot\overleftrightarrow{I}\cdot\vec\omega
\end{aligned}
$$

> 【課本補充】把 $I_{ij}$ 的 9 個分量明確展開，就是課本 Eq. (11.13a) (p. 417) 的 $3\times 3$ 陣列：對角元如 $I_{11} = \sum_\alpha m_\alpha\left(x_{\alpha 2}^2 + x_{\alpha 3}^2\right)$（對 $x_1$ 軸的轉動慣量），非對角元如 $I_{12} = -\sum_\alpha m_\alpha x_{\alpha 1} x_{\alpha 2}$（慣性積，product of inertia）。當剛體繞單一固定軸轉動時，上式退化為普物熟悉的 $T_{\text{rot}} = \frac{1}{2}I\omega^2$（課本 Eq. (11.12), p. 417）。

---

## 6. 一頁速查表

| 概念 / 主題 | 核心公式或結論 | 關鍵推導 / 物理意義 |
|---|---|---|
| 剛體粒子速度 | $\vec V_{\alpha f} = \left(\dot{\vec R}\right)_f + \vec\omega\times\vec r_\alpha$ | 剛體在體參考系中靜止，$\left(\frac{d\vec r_\alpha}{dt}\right)_r = \vec 0$ |
| 總動能拆解 | $KE' = \frac{1}{2}M V_{CM}^2 + \frac{1}{2}\sum_\alpha m_\alpha\lvert\vec\omega\times\vec r_\alpha\rvert^2$ | 體參考系原點設在質心 $\Rightarrow \sum_\alpha m_\alpha\vec r_\alpha = \vec 0$，消去交叉項 |
| 內動能向量式 | $KE_{\text{內}} = \frac{1}{2}\sum_\alpha m_\alpha\left[\lvert\vec\omega\rvert^2\lvert\vec r_\alpha\rvert^2 - \left(\vec\omega\cdot\vec r_\alpha\right)^2\right]$ | $\sin^2\theta = 1 - \cos^2\theta$（或三重積展開） |
| 轉動慣量張量分量 | $I_{ij} = \sum_\alpha m_\alpha\left(\delta_{ij}\lvert\vec r_\alpha\rvert^2 - x_{\alpha i}x_{\alpha j}\right)$ | 用 $\sum_i \omega_i^2 = \sum_{i,j}\delta_{ij}\omega_i\omega_j$ 合併雙重求和；共 $3^2 = 9$ 個分量 |
| 內動能張量／矩陣式 | $KE_{\text{內}} = \frac{1}{2}\sum_{i,j}\omega_i I_{ij}\omega_j = \frac{1}{2}\,\vec\omega\cdot\overleftrightarrow{I}\cdot\vec\omega$ | 二階張量 $\overleftrightarrow{I}$ 在體座標系中表示成 $3\times 3$ 實對稱矩陣 |

---

## 7. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 二階張量 $\overleftrightarrow{I}$ 與 $\frac{1}{2}\vec\omega\cdot\overleftrightarrow{I}\cdot\vec\omega$ | 第 82 集：正式引入並向量（dyad）與張量內積規則，並開始推導剛體的**內角動量** $\vec L_{\text{內}}$ |
| 轉動慣量分量 $I_{ij}$ 的計算式 | 第 83 集：證明 $\vec L_{\text{內}} = \overleftrightarrow{I}\cdot\vec\omega$；第 85 集：實際計算各種幾何形狀剛體的 $I_{ij}$ |

---

## 附：本集一句話總結

> **把體參考系原點選在剛體質心，總動能就能乾淨拆成質心動能加內動能；再將內動能展開成體座標系分量，便自然推導出具有 9 個分量的二階轉動慣量張量 $\overleftrightarrow{I}$。**

---

*筆記依據林立教授「理論力學（二）」11-3 錄影逐字稿（whisper large-v3-turbo，62:23）、黑板影格與 `Thornton & Marion`（5th ed.）§§11.2–11.3 整理。*
