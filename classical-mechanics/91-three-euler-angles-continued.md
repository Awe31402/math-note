---
course: 理論力學（二）（中興大學物理系，林立）
episode: 91
lecture: 14-3（三個歐拉角，續）
date: —
video: https://youtu.be/aF0dCtxcbRs
notes: 課本 `Thornton & Marion` Ch. 11 §11.8, Eqs. (11.98)–(11.102) (pp. 442–443)
---

# 第 91 集 · 14-3：三個歐拉角（續） [▶ 影片](https://youtu.be/aF0dCtxcbRs)

← 上一集：[90](90-three-euler-angles.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[92](92-euler-angles-supplement.md) →

> **課程**：理論力學（二）（Classical Mechanics II），國立中興大學物理系 — 第 91 集
> **講者**：林立教授
> **來源**：YouTube 錄影逐字稿（61:01，whisper large-v3-turbo）＋ 黑板影格核對 ＋ 課本 `Thornton & Marion`（5th ed.）§11.8, Eqs. (11.98)–(11.102), pp. 442–443
> **標記說明**：
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「Euler 角」聽成「OILER 角／OEA 角／Oyola 轉」、「剛體」聽成「鋼體」、「質心」聽成「直心／直行性」、「正交方陣」聽成「證招方針／正召方針／正照方陣」、「么正方陣（unitary）」聽成「邀證方針／腰正方正」、「窮盡」聽成「重進」、「對易（交換）」聽成「對異／對應／對比」、「$\phi$」聽成「V／非／P／F」、「$\psi$」聽成「PuC／PoC／普西」、「$\theta$」聽成「θ」、「時變率」聽成「識變率／十辨率」、「例行公事」聽成「例行公式／異形公式」、「積化和差」聽成「激化核差」等。老師畫三維幾何圖與寫黑板未發言的時段字幕為雜訊，沒有使用。以下正文依黑板影格還原，不再逐處標註。

> 這一集為剛體運動學收尾，完整解決三個 Euler 角的三大後續問題：(1) 用三維幾何證明三個 Euler 角按順序轉動確實能**窮盡任意三維空間轉動**；(2) 用泰勒展開證明**有限角度不同軸轉動不可對易，但無限小角度轉動一律可以對易**；(3) 藉此得到 $\vec\omega = \dot{\vec\psi} + \dot{\vec\theta} + \dot{\vec\phi}$，並將剛體角速度 $\vec\omega$ 在體座標系的三個分量 $\left(\omega_1, \omega_2, \omega_3\right)$ 全部用 Euler 角 $\left(\phi, \theta, \psi\right)$ 與其時變率表示出來。

---

## 目錄

- [0. 這堂課怎麼進行](#0-這堂課怎麼進行)
- [1. 邏輯檢驗：三個 Euler 角能窮盡所有三維轉動嗎？](#1-邏輯檢驗三個-euler-角能窮盡所有三維轉動嗎)
- [2. 三個 Euler 角與剛體三個轉動自由度的對應](#2-三個-euler-角與剛體三個轉動自由度的對應)
- [3. 有限轉動與無限小轉動的對易性證明](#3-有限轉動與無限小轉動的對易性證明)
- [4. 剛體角速度與 Euler 角的關係](#4-剛體角速度與-euler-角的關係)
- [5. 展開角速度在體座標系的分量式](#5-展開角速度在體座標系的分量式)
- [6. 一頁速查表](#6-一頁速查表)
- [7. 與後續集數的連結](#7-與後續集數的連結)

---

## 0. 這堂課怎麼進行

| 步驟 | 影片 | 對應課本（Thornton & Marion 5th ed.） |
|---|---|---|
| 正交方陣乘積仍為正交方陣；「若 $P$ 則 $Q$」與「若 $Q$ 則 $P$」 | [▶ 00:00](https://youtu.be/aF0dCtxcbRs?t=0) | Eq. (11.98) (p. 442) |
| 三維幾何證明：任意白系到紅系皆可用三轉達成 | [▶ 04:42](https://youtu.be/aF0dCtxcbRs?t=282) | Fig. 11-9 (p. 441) |
| 三個 Euler 角對應剛體轉動的三個自由度 | [▶ 14:20](https://youtu.be/aF0dCtxcbRs?t=860) | §11.8 (p. 441) |
| 證明：同軸有限轉動可對易；任意軸無限小轉動一律可對易 | [▶ 23:51](https://youtu.be/aF0dCtxcbRs?t=1431) | 課本直接取結論 (p. 442) |
| 定義各轉瞬間角速度並推導 $\vec\omega = \dot{\vec\psi} + \dot{\vec\theta} + \dot{\vec\phi}$ | [▶ 36:23](https://youtu.be/aF0dCtxcbRs?t=2183) | Eq. (11.100) (p. 442) |
| 幾何投影求出體座標系分量 $\omega_1, \omega_2, \omega_3$ | [▶ 58:41](https://youtu.be/aF0dCtxcbRs?t=3521) | Eqs. (11.101a)–(11.102) (p. 443) |

---

## 1. 邏輯檢驗：三個 Euler 角能窮盡所有三維轉動嗎？

[▶ 00:00](https://youtu.be/aF0dCtxcbRs?t=0)

先補充一個正交／么正方陣的群性質（留作簡單習題給同學證明）：**若干個同階么正方陣相乘仍為么正方陣**，因此其特例——三個三階正交方陣的乘積 $\lambda = \lambda_\psi\lambda_\theta\lambda_\phi$——也必定是一個三階正交方陣，代表某一個三維空間轉動。

老師指出這裡有一個「若 $P$ 則 $Q$」與「若 $Q$ 則 $P$」的邏輯區別：
- **已確認**：三個 Euler 角依序轉動 $\implies$ 必定是一個三維空間轉動。
- **尚未回答**：給定**任意**初始白系 $\left(x_1{}', x_2{}', x_3{}'\right)$ 與**任意**目標紅系 $\left(x_1, x_2, x_3\right)$（即使有挑戰者故意隨便擺一個紅系），是否**一定**存在一組 $\left(\phi, \theta, \psi\right)$ 能把白系轉到紅系？

### 三維幾何構造證明（最關鍵的是第二轉！）

[▶ 04:42](https://youtu.be/aF0dCtxcbRs?t=282)

老師用黑板上的三維幾何圖直接構造出 $\phi, \theta, \psi$：

1. **核心是第二轉（$\theta$）**：第二轉的任務是把白系的 $x_3{}'$ 軸直接轉到紅系的目標軸 $x_3$。一旦 $x_3{}'$ 成功轉到 $x_3$，剩下的兩對軸（$\left(x_1{}''', x_2{}'''\right)$ 與 $\left(x_1, x_2\right)$）必然落在同一個與 $x_3$ 垂直的平面（綠色圓盤）內，此時**第三轉（$\psi$）只是例行公事**，直接在盤面內轉齊即可！
2. **第二轉如何確保能完成？靠第一轉（$\phi$）對準轉軸！**
   - 初始的 $x_3{}'$ 與挑戰者給定的目標 $x_3$ 兩條射線決定了一個唯一的平面（即第二轉的轉動平面）。
   - 垂直於該平面的法線方向（落在白系 $x_1{}'$-$x_2{}'$ 平面內），就是第二轉必須使用的轉軸 $x_1{}''$ 的方向。
   - 既知原本的 $x_1{}'$ 與目標轉軸 $x_1{}''$，兩者夾角立刻唯一決定第一轉的轉角 $\phi$！
3. 於是按序執行第一轉 $\phi$（對準 $x_1{}''$）、第二轉 $\theta$（把 $x_3{}'$ 轉到 $x_3$）、第三轉 $\psi$（在綠盤內對齊 $x_1, x_2$），必能將任意白系轉到任意紅系。故三個 Euler 角確實**窮盡所有三維直角座標系轉動**。

---

## 2. 三個 Euler 角與剛體三個轉動自由度的對應

[▶ 14:20](https://youtu.be/aF0dCtxcbRs?t=860)

紅系將來就是黏在剛體上的體座標系（原點通常在質心），白系則是慣性系（或質心系）。剛體的轉動有 3 個自由度，正好與三個 Euler 角一一對應：

- 將紅系的 $x_3$ 軸對應到剛體的特定參考軸（例如軸對稱剛體的對稱軸）：
  - **第二個角 $\theta$**：即三維球座標系的第一個方位角（極角），描述 $x_3$ 軸與 $x_3{}'$ 軸的夾角；
  - **第一個角 $\phi$**：對應三維球座標系的第二個方位角（與 $x_3$ 軸在 $x_1{}'$-$x_2{}'$ 平面上的方位有關），與 $\theta$ 共同決定 $x_3$ 軸在空間中的指向（2 個自由度）；
  - **第三個角 $\psi$**：描述剛體繞著自己的 $x_3$ 軸轉了多少角度（第 3 個自由度）。

---

## 3. 有限轉動與無限小轉動的對易性證明

[▶ 23:51](https://youtu.be/aF0dCtxcbRs?t=1431)

在把三個 Euler 角的變化率合成為總角速度 $\vec\omega$ 之前，先建立兩條關鍵定理：

### 3.1 有限角度轉動：不同軸不可對易，同軸可對易

- **不同軸（例如繞 $x_1$ 軸轉 $\alpha$ 與繞 $x_3$ 軸轉 $\beta$）**：兩旋轉矩陣相乘順序顛倒會得到不同結果（留給同學自行乘開驗證）。
- **同一軸（例如皆繞 $x_3$ 軸，先轉 $\alpha$ 再轉 $\beta$）**：

  $$
  \begin{pmatrix}\cos\beta & \sin\beta & 0 \\ -\sin\beta & \cos\beta & 0 \\ 0 & 0 & 1\end{pmatrix}\begin{pmatrix}\cos\alpha & \sin\alpha & 0 \\ -\sin\alpha & \cos\alpha & 0 \\ 0 & 0 & 1\end{pmatrix} = \begin{pmatrix}\cos\left(\alpha + \beta\right) & \sin\left(\alpha + \beta\right) & 0 \\ -\sin\left(\alpha + \beta\right) & \cos\left(\alpha + \beta\right) & 0 \\ 0 & 0 & 1\end{pmatrix}
  $$

  結果只依賴 $\alpha + \beta = \beta + \alpha$，因此同軸轉動可以對易。

### 3.2 無限小角度轉動：無論轉軸是否相同，一律可以對易！

[▶ 28:01](https://youtu.be/aF0dCtxcbRs?t=1681)

考慮兩個**不同軸**（繞 $x_1$ 軸與繞 $x_3$ 軸）的**無限小轉動**，轉角 $\alpha, \beta$ 皆為一階無限小量。做泰勒展開只保留到一次方（$\cos\alpha \approx 1$、$\sin\alpha \approx \alpha$，忽略二次方以上小量）：

$$
\lambda_{x_1}\left(\alpha\right) \approx \begin{pmatrix}1 & 0 & 0 \\ 0 & 1 & \alpha \\ 0 & -\alpha & 1\end{pmatrix} = \mathbf{1} + \alpha \begin{pmatrix}0 & 0 & 0 \\ 0 & 0 & 1 \\ 0 & -1 & 0\end{pmatrix}
$$

$$
\lambda_{x_3}\left(\beta\right) \approx \begin{pmatrix}1 & \beta & 0 \\ -\beta & 1 & 0 \\ 0 & 0 & 1\end{pmatrix} = \mathbf{1} + \beta \begin{pmatrix}0 & 1 & 0 \\ -1 & 0 & 0 \\ 0 & 0 & 0\end{pmatrix}
$$

將兩矩陣相乘，因 $\alpha\beta$ 為二階小量可忽略，且單位矩陣 $\mathbf{1}$ 乘任意矩陣得其本身：

$$
\lambda_{x_1}\left(\alpha\right)\lambda_{x_3}\left(\beta\right) \approx \mathbf{1} + \alpha \begin{pmatrix}0 & 0 & 0 \\ 0 & 0 & 1 \\ 0 & -1 & 0\end{pmatrix} + \beta \begin{pmatrix}0 & 1 & 0 \\ -1 & 0 & 0 \\ 0 & 0 & 0\end{pmatrix} + \underbrace{O\left(\alpha\beta\right)}_{\to\,0}
$$

矩陣**加法**滿足交換律，因此顛倒順序計算 $\lambda_{x_3}\left(\beta\right)\lambda_{x_1}\left(\alpha\right)$ 會得到**完全相同的結果**！這從數學上證明：**三維空間的無限小角度轉動，不管轉軸方向一不一樣，施行順序一律可以對易**。

---

## 4. 剛體角速度與 Euler 角的關係

[▶ 36:23](https://youtu.be/aF0dCtxcbRs?t=2183)

為每一轉定義其瞬間角速度向量（方向皆由右手定則決定，課本 Eq. (11.100), p. 442）：

- **第一轉**：$\dot{\vec\phi} \equiv \dot\phi\,\hat e_\phi$（沿 $x_3{}'$ 軸），其中 $\dot\phi = \lim_{\Delta t\to 0}\frac{\Delta\phi}{\Delta t}$；
- **第二轉**：$\dot{\vec\theta} \equiv \dot\theta\,\hat e_\theta$（沿 $x_1{}''$ 軸，即節線）；
- **第三轉**：$\dot{\vec\psi} \equiv \dot\psi\,\hat e_\psi$（沿 $x_3{}''' = x_3$ 軸）。

在極短時間 $\Delta t \to 0$ 內，三轉的轉角 $\Delta\phi, \Delta\theta, \Delta\psi$ 都是無限小角度，因此三旋轉矩陣連乘展開至一階時，三個變化項呈現**線性疊加**（與順序無關）；除以 $\Delta t$ 取極限後，剛體的總轉動角速度向量就是三個角速度向量的直接相加：

$$
\boxed{\vec\omega = \dot{\vec\psi} + \dot{\vec\theta} + \dot{\vec\phi}}
$$

> **補註（見下一集詳細補充）**：老師因下課時間將近，最後這段講得較快；[第 92 集（14-4 補充說明）](92-euler-angles-supplement.md) 特別重頭補講了三個細節：(1) 這裡所有的點 $\dot{}$ 都是相對於**慣性系**的時間微分（§1）；(2) $\dot{\vec\phi}$ 的幾何投影細節（§3）；(3) 用向量微元算符嚴格證明為何 $\vec\omega = \dot{\vec\psi} + \dot{\vec\theta} + \dot{\vec\phi}$ 且三轉為共時分析（§§5–6）。

---

## 5. 展開角速度在體座標系的分量式

[▶ 58:41](https://youtu.be/aF0dCtxcbRs?t=3521)

為了接下來的剛體動力學（須在體座標系下計算 $\vec L_{\text{內}} = \overleftrightarrow{I}\cdot\vec\omega$），把 $\dot{\vec\psi}, \dot{\vec\theta}, \dot{\vec\phi}$ 分別投影到紅色**體座標系**基底 $\left(\hat e_1, \hat e_2, \hat e_3\right)$ 上（課本 Eqs. (11.101a)–(11.101c), p. 443）：

1. **第三轉 $\dot{\vec\psi}$（最簡單）**：轉軸就是體座標系的 $x_3$ 軸：

   $$
   \dot\psi_1 = 0, \qquad \dot\psi_2 = 0, \qquad \dot\psi_3 = \dot\psi
   $$

2. **第二轉 $\dot{\vec\theta}$**：轉軸 $x_1{}''$ 落在 $\hat e_1$-$\hat e_2$ 平面內（與 $\hat e_3$ 正交），且從 $x_1{}''$ 逆時針轉 $\psi$ 即得 $x_1$ 軸（故 $x_1{}''$ 與 $+x_1$ 夾角為 $\psi$、在 $-x_2$ 側）：

   $$
   \dot\theta_1 = \dot\theta\cos\psi, \qquad \dot\theta_2 = -\dot\theta\sin\psi, \qquad \dot\theta_3 = 0
   $$

3. **第一轉 $\dot{\vec\phi}$（最需要空間幾何）**：轉軸是白系的 $x_3{}'$ 軸，它與 $x_3$ 軸夾角為 $\theta$，且 **$x_3{}'$ 軸在 $\hat e_1$-$\hat e_2$ 平面上的投影正好沿 $x_2{}'''$ 軸**（長度 $\dot\phi\sin\theta$）。再將 $x_2{}'''$ 軸投影到由其逆時針轉過 $\psi$ 的 $\left(x_1, x_2\right)$ 軸上：

   $$
   \dot\phi_1 = \dot\phi\sin\theta\sin\psi, \qquad \dot\phi_2 = \dot\phi\sin\theta\cos\psi, \qquad \dot\phi_3 = \dot\phi\cos\theta
   $$

將三者對應分量相加，即得剛體角速度在體座標系下的 Euler 角表達式（課本 Eq. (11.102), p. 443）：

$$
\boxed{\begin{aligned}
\omega_1 &= \dot\phi\sin\theta\sin\psi + \dot\theta\cos\psi \\
\omega_2 &= \dot\phi\sin\theta\cos\psi - \dot\theta\sin\psi \\
\omega_3 &= \dot\phi\cos\theta + \dot\psi
\end{aligned}}
$$

---

## 6. 一頁速查表

| 概念 / 主題 | 核心公式或結論 | 關鍵推導 / 物理意義 |
|---|---|---|
| 正交矩陣乘積 | $\lambda = \lambda_\psi\lambda_\theta\lambda_\phi$ 仍為正交方陣 | 么正／正交方陣對乘法封閉 |
| 窮盡所有三維轉動 | 任意白系 $\to$ 任意紅系必存在 $\left(\phi, \theta, \psi\right)$ | 由 $x_3{}'$ 與 $x_3$ 平面法線定出第二轉轉軸 $x_1{}''$，再定第一轉 $\phi$ |
| 有限轉動對易性 | 不同軸不可對易；同軸可對易 | 同軸相乘角度直接相加 $\alpha + \beta$ |
| 無限小轉動對易性 | 任意軸一律可對易 | 展開至一階 $\mathbf{1} + \alpha M_1 + \beta M_3$，忽略 $O\left(\alpha\beta\right)$ |
| 總角速度向量 | $\vec\omega = \dot{\vec\psi} + \dot{\vec\theta} + \dot{\vec\phi}$ | 無限小轉角線性疊加，除以 $\Delta t$ 取極限 |
| 體座標系分量式 | $\omega_1 = \dot\phi\sin\theta\sin\psi + \dot\theta\cos\psi$<br>$\omega_2 = \dot\phi\sin\theta\cos\psi - \dot\theta\sin\psi$<br>$\omega_3 = \dot\phi\cos\theta + \dot\psi$ | $\dot{\vec\psi} \parallel x_3$，$\dot{\vec\theta} \parallel x_1{}''$，$\dot{\vec\phi}$ 在 $x_1$-$x_2$ 面投影沿 $x_2{}'''$ |

---

## 7. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| $\vec\omega = \dot{\vec\psi} + \dot{\vec\theta} + \dot{\vec\phi}$ 與投影細節 | 第 92 集（14-4 補充說明）：補齊相對於慣性系、幾何投影與向量算符證明 |
| $\omega_1, \omega_2, \omega_3$ 的 Euler 角公式 | 第 96–97 集：拉格朗日法求解受重力力矩的軸對稱陀螺運動 |
| 剛體運動學全部完結 | 第 93 集正式進入**剛體動力學** |

---

## 附：本集一句話總結

> **三個 Euler 角能窮盡任意三維空間轉動；因為無限小轉動一律可對易，總角速度直接等於 $\vec\omega = \dot{\vec\psi} + \dot{\vec\theta} + \dot{\vec\phi}$，投影到體座標系即得動力學必備的 $\omega_1, \omega_2, \omega_3$ 公式。**

---

*筆記依據林立教授「理論力學（二）」14-3 錄影逐字稿（whisper large-v3-turbo，61:01）、黑板影格與 `Thornton & Marion`（5th ed.）§11.8 整理。*
