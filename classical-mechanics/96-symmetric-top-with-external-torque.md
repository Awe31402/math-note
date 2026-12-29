---
course: 理論力學（二）（中興大學物理系，林立）
episode: 96
lecture: 16-1（受外力矩的軸對稱剛體之運動）
date: —
video: https://youtu.be/WSOiBVaNg94
notes: 課本 `Thornton & Marion` Ch. 11 §11.10 (pp. 450–453)、§11.11 (pp. 454–457)
---

# 第 96 集 · 16-1：受外力矩的軸對稱剛體之運動 [▶ 影片](https://youtu.be/WSOiBVaNg94)

← 上一集：[95](95-force-free-symmetric-top-rerecorded.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[97](97-symmetric-top-with-external-torque-continued.md) →

> **課程**：理論力學（二）（Classical Mechanics II），國立中興大學物理系 — 第 96 集
> **講者**：林立教授
> **來源**：YouTube 錄影逐字稿（59:58，whisper large-v3-turbo）＋ 黑板影格核對 ＋ 課本 `Thornton & Marion`（5th ed.）§11.10、§11.11
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「剛體」聽成「鋼體／鋼鐵／剛起」、「力矩」聽成「力去／例句／力一句」、「質心」聽成「直心／直行」、「守恆量」聽成「手衡量／首恒量／手工量」、「拉氏量」聽成「拉式量／拉實量」、「Euler 角」聽成「Oiler 角／Oiler 腳」、「$\phi$」聽成「C／P／Δ」、「$\psi$」聽成「Pux／普希／普C」、「位能」聽成「適能／勢能」、「共軛動量」聽成「共恶動量／共和動量」、「有心力」聽成「聯心力」、「$\mathcal{E}$」聽成「Y／用Y」等。老師寫黑板、不說話的時段，字幕是雜訊，沒有使用。以下正文依黑板影格還原，不再逐處標註。

> 先補上例二漏講的條件：$\vec\omega\cdot\vec L_{\text{內}}$ 是常數，所以三個夾角都固定。再講**例三**：底端固定在地面的**陀螺**，受重力的力矩。用拉氏力學找到三個守恆量 $P_\phi$、$P_\psi$、$E$，把問題變成只剩一個變數 $\theta$ 的一維問題，用**有效位能**來看。

---

## 目錄

- [0. 這堂課怎麼進行](#0-這堂課怎麼進行)
- [1. 補講例二：為什麼夾角都固定](#1-補講例二為什麼夾角都固定)
- [2. 例三：底端固定的陀螺](#2-例三底端固定的陀螺)
- [3. 外力矩從哪裡來](#3-外力矩從哪裡來)
- [4. 拉氏量](#4-拉氏量)
- [5. 運動方程與兩個守恆量](#5-運動方程與兩個守恆量)
- [6. 為什麼看不到底端的力](#6-為什麼看不到底端的力)
- [7. 第三個守恆量：總能量](#7-第三個守恆量總能量)
- [8. 有效位能](#8-有效位能)
- [9. 一頁速查表](#9-一頁速查表)
- [10. 與後續集數的連結](#10-與後續集數的連結)

---

## 0. 這堂課怎麼進行

| 步驟 | 影片 | 對應課本（Thornton & Marion 5th ed.） |
|---|---|---|
| 補講例二 | [▶ 00:00](https://youtu.be/WSOiBVaNg94?t=0) | §11.10 (pp. 450–453) |
| 例三的設定 | [▶ 09:48](https://youtu.be/WSOiBVaNg94?t=588) | §11.11、Fig. 11-15 (p. 454) |
| 外力矩 | [▶ 13:52](https://youtu.be/WSOiBVaNg94?t=832) | p. 455 |
| 拉氏量 | [▶ 17:04](https://youtu.be/WSOiBVaNg94?t=1024) | Eqs. (11.149)–(11.152) (p. 455) |
| 兩個守恆量 | [▶ 34:23](https://youtu.be/WSOiBVaNg94?t=2063) | Eqs. (11.153)–(11.154) (p. 455) |
| 底端的力 | [▶ 39:38](https://youtu.be/WSOiBVaNg94?t=2378) | — |
| 總能量 | [▶ 47:23](https://youtu.be/WSOiBVaNg94?t=2843) | Eqs. (11.155)–(11.158) (p. 456) |
| 有效位能 | [▶ 56:38](https://youtu.be/WSOiBVaNg94?t=3398) | Eqs. (11.160)–(11.163)、Fig. 11-16 (pp. 456–457) |

> **符號**：有 $'$ 的是慣性系，沒有的是體參考系。$\phi, \theta, \psi$ 是三個 Euler 角。**這一集例三的點都是 $\left(\frac{d}{dt}\right)_f$**，相對於慣性系，和第 94 集不同。

---

## 1. 補講例二：為什麼夾角都固定

[▶ 00:00](https://youtu.be/WSOiBVaNg94?t=0)

例二是不受外力矩的軸對稱剛體。設：

- $\alpha$：$\vec\omega$ 和 $x_3$ 軸的夾角。
- $\theta$：$\vec L_{\text{內}}$ 和 $x_3$ 軸的夾角。

已經知道兩件事：

1. $\vec\omega$ 繞 $x_3$ 軸進動，所以 $\alpha$ 是常數。
2. $\vec L_{\text{內}}$、$\vec\omega$、$\hat e_3$ 共平面。

**只有這兩件事，還不能說 $\theta$ 是常數。** 老師上次漏講了第三個條件：

$$
\boxed{\vec\omega\cdot\vec L_{\text{內}} = \text{常數} \quad\Longrightarrow\quad \lvert\theta - \alpha\rvert = \text{常數}}
$$

（$\vec\omega$ 和 $\vec L_{\text{內}}$ 的大小都不變，所以內積不變，夾角就不變。）

**為什麼內積是常數？** 因為

$$
KE_{\text{內}} = \frac{1}{2}\,\vec\omega\cdot\overleftrightarrow{I}\cdot\vec\omega = \frac{1}{2}\,\vec\omega\cdot\vec L_{\text{內}}
$$

所以只要證明**內動能守恆**。分兩種情況 [▶ 03:33](https://youtu.be/WSOiBVaNg94?t=213)：

| 情況 | 總能量 | 內位能 $U$ | 質心動能 | 內動能 |
|---|---|---|---|---|
| 完全不受外力 | 守恆 | 守恆（剛體） | 守恆（動量守恆） | **守恆** |
| 受外力，但相對於質心的力矩是零 | 不守恆 | 守恆（剛體） | 不守恆 | **仍守恆** |

> 以下**不是逐字稿內容**，是依剛體的功率公式推論的：老師說第二種情況「可以證明」，沒有寫過程。外力矩對剛體轉動做功的功率是 $\frac{d}{dt}KE_{\text{內}} = \vec\tau_{\text{外}}\cdot\vec\omega$。力矩是零，內動能就不變。

**結論**：$\alpha$ 固定，$\lvert\theta - \alpha\rvert$ 固定，三者又共平面，所以 $\theta$ 也固定。

| 情況（$\omega_{30} > 0$） | 角度 | $\vec\omega$ 繞 $x_3$ 軸的進動方向（**體座標系**） |
|---|---|---|
| $I > I_3$ | $\theta > \alpha$ | 順時針 |
| $I < I_3$ | $\theta < \alpha$ | 逆時針 |

> 【口頭】課本用兩個圓錐做純滾動來描述，老師說那是對的，但太麻煩。他的講法是：想像一個**平面**，上面固定著 $\vec L_{\text{內}}$、$\vec\omega$、$x_3$ 軸。$\vec L_{\text{內}}$ 不動，整個平面像**旋轉門**一樣繞著它轉。

> 以下**不是逐字稿內容**，是依 $\vec\omega = \dot{\vec\phi} + \dot{\vec\psi}$ 與課本 Eq. (11.148) (p. 454) 推論的（**旋轉門的方向要小心**）：老師把上表的方向直接當成旋轉門的方向。但上表是在**體座標系**裡看到的。在**慣性系（質心系）**裡，旋轉門繞 $\vec L_{\text{內}}$ 的角速度是
>
> $$
> \dot\phi = \frac{\left\lvert\vec L_{\text{內}}\right\rvert}{I} > 0
> $$
>
> 所以從 $\vec L_{\text{內}}$ 的箭頭端往下看，**兩種情況都是逆時針**。兩個座標系看到的方向可以不同，因為剛體自己也在轉。數值積分也得到同樣的結果。

> 【口頭】[▶ 08:46](https://youtu.be/WSOiBVaNg94?t=526) 有軸對稱，才有這些簡單的結果。沒有軸對稱，就算不受外力矩，運動也很複雜。

---

## 2. 例三：底端固定的陀螺

[▶ 09:48](https://youtu.be/WSOiBVaNg94?t=588)

題目：軸對稱剛體，底端固定在地面的 $O$ 點，受重力。可以想成陀螺。

- $x_3$ 軸是對稱軸，$I_1 = I_2 \equiv I \neq I_3$。
- $h$ 是質心到 $O$ 點的距離，$M$ 是總質量。
- 地面參考系當作慣性系。

**體參考系的原點選在 $O$ 點，不是質心。可以嗎？** 可以。$O$ 點到剛體每一點的距離都不變，所以剛體相對於 $O$ 點只有轉動。

$O$ 點也是慣性系的原點，所以 $\vec R = 0$，$\vec r_\alpha{}' = \vec r_\alpha$，而且

$$
\left(\frac{d\vec r_\alpha{}'}{dt}\right)_f = \left(\frac{d\vec r_\alpha}{dt}\right)_r + \vec\omega\times\vec r_\alpha = \vec\omega\times\vec r_\alpha
$$

（剛體的 $\left(\frac{d\vec r_\alpha}{dt}\right)_r = 0$。）因此

$$
KE' = \frac{1}{2}\,\vec\omega\cdot\overleftrightarrow{I}\cdot\vec\omega, \qquad \vec L' = \overleftrightarrow{I}\cdot\vec\omega
$$

> **注意**：這裡的 $\overleftrightarrow{I}$ 是**相對於 $O$ 點**的轉動慣量。角動量是 $\vec L'$，不是 $\vec L_{\text{內}}$，因為原點不是質心。

---

## 3. 外力矩從哪裡來

[▶ 13:52](https://youtu.be/WSOiBVaNg94?t=832)

重力作用在重心。地表附近重力場均勻，重心就是質心。所以重力 $M\vec g$ 作用在質心上，相對於 $O$ 點有力矩，方向是 $\dot{\vec\theta}$ 的方向（右手定則）。

**老師的問題** [▶ 16:02](https://youtu.be/WSOiBVaNg94?t=962)：改成相對於質心，還有外力矩嗎？重力通過質心，沒有力矩。但是別忘了 $O$ 點，那裡也有作用力。

> 以下**不是逐字稿內容**，是依老師的提示推論的：一般來說**有**。地面在 $O$ 點對陀螺的作用力，通常不通過質心，所以相對於質心有力矩。

---

## 4. 拉氏量

[▶ 17:04](https://youtu.be/WSOiBVaNg94?t=1024)

用體參考系的主軸座標系寫分量：

$$
L = KE' - U = \sum_{i=1}^{3}\frac{1}{2}I_i\omega_i^2 - Mgh\cos\theta
$$

由 $\vec\omega = \dot{\vec\psi} + \dot{\vec\theta} + \dot{\vec\phi}$，得到分量（見[第 92 集](92-euler-angles-supplement.md)，課本 Eq. (11.102)）：

$$
\begin{aligned}
\omega_1 &= \dot\phi\sin\theta\sin\psi + \dot\theta\cos\psi \\
\omega_2 &= \dot\phi\sin\theta\cos\psi - \dot\theta\sin\psi \\
\omega_3 &= \dot\phi\cos\theta + \dot\psi
\end{aligned}
$$

前兩個平方相加，交叉項消掉：

$$
\omega_1^2 + \omega_2^2 = \dot\phi^2\sin^2\theta + \dot\theta^2
$$

所以

$$
\boxed{L = \frac{1}{2}I\left(\dot\phi^2\sin^2\theta + \dot\theta^2\right) + \frac{1}{2}I_3\left(\dot\phi\cos\theta + \dot\psi\right)^2 - Mgh\cos\theta}
$$

> **為什麼點一定要是 $\left(\frac{d}{dt}\right)_f$？** [▶ 23:19](https://youtu.be/WSOiBVaNg94?t=1399) Euler–Lagrange 方程等價於牛頓第二運動定律，只能用在慣性系。三個 Euler 角本來就是從慣性系轉到體座標系的角度，它們的變化率正好是相對於慣性系的，所以可以用。

---

## 5. 運動方程與兩個守恆量

[▶ 34:23](https://youtu.be/WSOiBVaNg94?t=2063)

廣義座標是 $\theta, \phi, \psi$。

**$\theta$ 的方程式**：

$$
I\ddot\theta - Mgh\sin\theta - I\dot\phi^2\sin\theta\cos\theta + I_3\left(\dot\phi\cos\theta + \dot\psi\right)\dot\phi\sin\theta = 0
$$

這個很複雜，要靠守恆量幫忙。

**$\phi$ 和 $\psi$**：$L$ 裡面沒有 $\phi$，也沒有 $\psi$，只有它們的變化率。所以 $\frac{\partial L}{\partial\phi} = \frac{\partial L}{\partial\psi} = 0$，兩個共軛動量守恆：

$$
\boxed{\begin{aligned}
P_\phi &\equiv \frac{\partial L}{\partial\dot\phi} = \left(I\sin^2\theta + I_3\cos^2\theta\right)\dot\phi + I_3\dot\psi\cos\theta = \text{常數} \\
P_\psi &\equiv \frac{\partial L}{\partial\dot\psi} = I_3\left(\dot\phi\cos\theta + \dot\psi\right) = \text{常數}
\end{aligned}}
$$

> 【課本補充】(p. 455) 這兩個是角動量沿 $x_3{}'$ 軸（鉛直軸）和 $x_3$ 軸（對稱軸）的分量。重力的力矩沿著節線，和這兩個軸都垂直，所以這兩個分量不變。

---

## 6. 為什麼看不到底端的力

[▶ 39:38](https://youtu.be/WSOiBVaNg94?t=2378)

【口頭】$O$ 點一定有作用力，可能還有摩擦力。摩擦力不是保守力，拉氏力學本來只處理保守力。為什麼還能用？

因為 $O$ 點**不動**，那裡的力**不做功**。就像球在斜面上純滾動，摩擦力不做功，所以能量照樣守恆，拉氏力學照樣能用。

---

## 7. 第三個守恆量：總能量

[▶ 47:23](https://youtu.be/WSOiBVaNg94?t=2843)

**先反解 $\dot\phi$ 和 $\dot\psi$**。$P_\psi\cos\theta = I_3\dot\phi\cos^2\theta + I_3\dot\psi\cos\theta$，所以 $P_\phi - P_\psi\cos\theta = I\sin^2\theta\,\dot\phi$：

$$
\dot\phi = \frac{P_\phi - P_\psi\cos\theta}{I\sin^2\theta}, \qquad
\dot\psi = \frac{P_\psi}{I_3} - \frac{P_\phi - P_\psi\cos\theta}{I\sin^2\theta}\cos\theta
$$

> **黑板筆誤**：黑板上 $\dot\psi$ 的第一項寫成 $\frac{P_\psi}{I}$，應該是 $\frac{P_\psi}{I_3}$。由 $P_\psi = I_3\left(\dot\phi\cos\theta + \dot\psi\right)$ 移項就得到，課本 Eq. (11.157) (p. 456) 也是 $I_3$。

**再寫哈密頓量**：

$$
\begin{aligned}
H &\equiv \dot\theta P_\theta + \dot\phi P_\phi + \dot\psi P_\psi - L \\
&= \frac{1}{2}I\dot\theta^2 + \frac{1}{2}I\dot\phi^2\sin^2\theta + \frac{1}{2}I_3\left(\dot\phi\cos\theta + \dot\psi\right)^2 + Mgh\cos\theta \\
&= \frac{1}{2}I\dot\theta^2 + \frac{\left(P_\phi - P_\psi\cos\theta\right)^2}{2I\sin^2\theta} + \frac{P_\psi^2}{2I_3} + Mgh\cos\theta
\end{aligned}
$$

> **黑板筆誤**：中間代入 $L$ 時，黑板寫成 $\frac{1}{2}I\left(\dot\phi^2\sin^2\theta + \dot\phi^2\right)$，第二個應該是 $\dot\theta^2$。最後的結果是對的。

> 真正的哈密頓力學，要把 $\dot\theta$ 也換成 $P_\theta$。這裡只是要找守恆量，所以不換。

**為什麼守恆**：

$$
\frac{dH}{dt} = \frac{\partial H}{\partial t} = -\frac{\partial L}{\partial t} = 0
$$

$L$ 裡面沒有直接出現 $t$，所以 $H$ 守恆。在這裡 $H$ 就是總能量 $E$。

---

## 8. 有效位能

[▶ 56:38](https://youtu.be/WSOiBVaNg94?t=3398)

$\frac{P_\psi^2}{2I_3}$ 本身是常數，把它移走：

$$
\mathcal{E} \equiv E - \frac{P_\psi^2}{2I_3} = \text{常數}
$$

$$
\boxed{\frac{1}{2}I\dot\theta^2 + U_{\text{eff}}\left(\theta\right) = \mathcal{E}, \qquad
U_{\text{eff}}\left(\theta\right) = Mgh\cos\theta + \frac{\left(P_\phi - P_\psi\cos\theta\right)^2}{2I\sin^2\theta}}
$$

- 第一項是真正的位能。
- 第二項來自另外兩種轉動，類似離心效應。

現在**只剩一個變數** $\theta$，就是對稱軸的傾斜角，範圍 $0$ 到 $\pi$。這和行星問題用的方法一樣。

老師畫了 $U_{\text{eff}}$ 的示意圖：兩端高、中間低。接下來要看 $\mathcal{E}$ 在不同高度時，傾斜角怎麼變。這留到下一節課。

> 【課本補充】一般的 $\mathcal{E}$，$\theta$ 會在兩個極限 $\theta_1$ 和 $\theta_2$ 之間來回。$\mathcal{E}$ 剛好等於最低點時，$\theta$ 固定不變（Fig. 11-16，pp. 457–458）。課本的 $\mathcal{E}$ 寫成 $E'$，$U_{\text{eff}}$ 寫成 $V\left(\theta\right)$。

---

## 9. 一頁速查表

| 概念 / 主題 | 核心公式或結論 | 關鍵推導 / 物理意義 |
|---|---|---|
| 例二漏講的條件 | $\vec\omega\cdot\vec L_{\text{內}} = 2KE_{\text{內}} = \text{常數}$ | 內動能守恆，所以夾角固定 |
| 原點可以選 $O$ 點 | $\vec R = 0$，$\vec r_\alpha{}' = \vec r_\alpha$ | 剛體相對於 $O$ 點只有轉動 |
| 拉氏量 | $\frac{1}{2}I\left(\dot\phi^2\sin^2\theta + \dot\theta^2\right) + \frac{1}{2}I_3\left(\dot\phi\cos\theta + \dot\psi\right)^2 - Mgh\cos\theta$ | $\omega_1^2 + \omega_2^2$ 的交叉項消掉 |
| 守恆量一、二 | $P_\phi$、$P_\psi$ | $L$ 不含 $\phi$、$\psi$ |
| 守恆量三 | $H = E$ | $L$ 不直接含 $t$；$O$ 點的力不做功 |
| 有效位能 | $U_{\text{eff}} = Mgh\cos\theta + \frac{\left(P_\phi - P_\psi\cos\theta\right)^2}{2I\sin^2\theta}$ | 只剩變數 $\theta$ |

---

## 10. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 用 $U_{\text{eff}}$ 看傾斜角的變化 | 第 97 集：受外力矩的軸對稱剛體之運動（續） |

---

## 附：本集一句話總結

> **陀螺有三個守恆量，用它們把三個角的問題變成一個角 $\theta$ 的問題，再看有效位能就好。**

---

*筆記依據林立教授「理論力學（二）」16-1 錄影逐字稿（whisper large-v3-turbo，59:58）、黑板影格與 `Thornton & Marion`（5th ed.）§11.10、§11.11 整理。*
