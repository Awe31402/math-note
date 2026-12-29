---
course: 理論力學（二）（中興大學物理系，林立）
episode: 61
lecture: 5-2（二粒子打靶彈性碰撞之圖解分析）
date: —
video: https://youtu.be/X76yD-uQ63Y
notes: 課本 `Thornton & Marion` Ch. 9 §9.6 (pp. 348–352, Figs. 9-11, 9-14, Example 9.6)
---

# 第 61 集 · 5-2：二粒子打靶彈性碰撞之圖解分析 [▶ 影片](https://youtu.be/X76yD-uQ63Y)

← 上一集：[60](60-two-particle-elastic-collision.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[62](62-target-elastic-collision-continued.md) →

> **課程**：理論力學（二）（Classical Mechanics II），國立中興大學物理系 — 第 61 集
> **講者**：林立教授
> **來源**：YouTube 錄影逐字稿（48:06，whisper large-v3-turbo）＋ 黑板影格核對 ＋ 課本 `Thornton & Marion`（5th ed.）§9.6, pp. 348–352
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「質心系」聽成「直行系／執行系／直星系／直信系」、「打靶」聽成「打把／打榜／打板」、「對撞」聽成「對狀」、「聯心力」聽成「聯繫力／連心力」、「圖解法」聽成「圖結法／注解法」、「守恆律」聽成「手橫率／守恒率」、「常向量」聽成「長向量」、「$\psi$」聽成「普C／PuC／PoSy／PUSH／Pussy」、「$\zeta$」聽成「Zeta」、「$\vec v_{1i}{}', \vec v_{1f}{}'$」聽成「VEI'、VEF'、BEF'」、「$\vec v_{2f}$」聽成「BRF」、「尖端點」聽成「尖端點」、「相切」聽成「相切」等。04:35–09:45、12:25–15:59、29:00–30:04、31:45–33:20、40:00–40:43、41:50–42:52 為擦寫黑板空檔，字幕出現雜訊，略過。以下正文依黑板影格還原，不再逐處標註。

> 延續[第 60 集](60-two-particle-elastic-collision.md)「在質心系裡，彈性碰撞不改變各粒子的速率、只改變方向」的核心結論，本集正式展開**二粒子打靶彈性碰撞的圖解分析**。只需在碰撞平面上以質心為圓心、$\lvert\vec v_{1f}{}'\rvert$ 為半徑畫一個圓，再把質心速度 $\vec V_{CM}$ 加回實驗室系，就能一眼看穿質量比造成的截然不同物理結果：子彈比靶輕（$m_1 < m_2$）時 $\psi$ 與 $\theta$ 一對一對應且子彈可能反彈；子彈比靶重（$m_1 > m_2$）時則存在最大散射角 $\psi_{\max} < 90^\circ$，子彈絕不會被反彈回來。

---

## 目錄

- [0. 這堂課怎麼進行](#0-這堂課怎麼進行)
- [1. 彈性碰撞特徵、守恆律限制與軸對稱](#1-彈性碰撞特徵守恆律限制與軸對稱)
- [2. 二粒子打靶彈性碰撞的圖解法四步驟](#2-二粒子打靶彈性碰撞的圖解法四步驟)
  - [2.1 已知條件與質心系速率關係](#21-已知條件與質心系速率關係)
  - [2.2 圖解法四步驟與向量作圖](#22-圖解法四步驟與向量作圖)
- [3. 依質量比分類討論](#3-依質量比分類討論)
  - [3.1 情況一：子彈比靶輕](#31-情況一子彈比靶輕)
  - [3.2 情況二：子彈比靶重](#32-情況二子彈比靶重)
- [4. 一頁速查表](#4-一頁速查表)
- [5. 與後續集數的連結](#5-與後續集數的連結)

---

## 0. 這堂課怎麼進行

| 階段 | 影片時間 | 核心內容 | 對應課本（Thornton & Marion 5th ed.） |
|---|---|---|---|
| 複習、守恆律限制與軸對稱 | [▶ 00:00](https://youtu.be/X76yD-uQ63Y?t=0) | 質心系最直觀特徵（速率不變）；守恆律無法定出 $\theta$；聯心力的入射軸對稱 | §9.6 (pp. 346, 349) |
| 圖解法前提與四步驟 | [▶ 09:50](https://youtu.be/X76yD-uQ63Y?t=590) | 計算 $\vec V_{CM}$ 與 $\vec v_{2i}{}' = -\vec V_{CM}$；以質心為圓心畫圓，選點再加回 $\vec V_{CM}$ | §9.6 Eqs. (9.62)–(9.65b) (p. 349) |
| 情況一：$m_1 < m_2$ | [▶ 30:04](https://youtu.be/X76yD-uQ63Y?t=1804) | $\lvert\vec V_{CM}\rvert < \lvert\vec v_{1f}{}'\rvert$；$\psi: 0 \to \pi$；$\theta \leftrightarrow \psi$ 一對一；可能反彈 | §9.6 Fig. 9-11a, Eq. (9.68) (pp. 348, 350) |
| 情況二：$m_1 > m_2$ | [▶ 40:43](https://youtu.be/X76yD-uQ63Y?t=2443) | $\lvert\vec V_{CM}\rvert > \lvert\vec v_{1f}{}'\rvert$；相切給出 $\psi_{\max} < \frac{\pi}{2}$；絕不反彈 | §9.6 Fig. 9-11b, Fig. 9-14, Example 9.6 (pp. 348, 352) |

> **符號沿用[第 60 集](60-two-particle-elastic-collision.md)**：子彈質量 $m_1$、靶質量 $m_2$；無撇為實驗室系（$\vec v_{1i}, \vec v_{2i} = \vec 0, \vec v_{1f}, \vec v_{2f}$，散射角 $\psi$ 與反衝角 $\zeta$），有撇為質心系（$\vec v_{1i}{}', \vec v_{2i}{}', \vec v_{1f}{}', \vec v_{2f}{}'$，散射角 $\theta$ 與 $\pi - \theta$）；質心速度 $\vec V_{CM}$。

---

## 1. 彈性碰撞特徵、守恆律限制與軸對稱

[▶ 00:00](https://youtu.be/X76yD-uQ63Y?t=0)

老師開頭再次用紅字強調[第 60 集](60-two-particle-elastic-collision.md)的核心結論：**彈性碰撞最直觀的主要特徵，唯有進入質心系才看得最清楚**——參與碰撞的每個粒子在碰撞前後速率都不變（$\lvert\vec v_{1f}{}'\rvert = \lvert\vec v_{1i}{}'\rvert$、$\lvert\vec v_{2f}{}'\rvert = \lvert\vec v_{2i}{}'\rvert$），僅速度方向偏轉角度 $\theta$；相對地，非彈性碰撞在質心系裡速率一定會改變（變小，或如炸彈爆炸般變大）。

接著點出兩個關鍵物理補充：

1. **守恆律的極限**[▶ 02:05](https://youtu.be/X76yD-uQ63Y?t=125)：單憑動量與能量守恆律，**無法決定質心系散射角 $\theta$ 究竟是多少**。守恆律不含動力學機制（還沒給出兩粒子之間的交互作用力 $\vec F$、也沒解 $\vec F = m\vec a$）；但即便如此，守恆律配合圖解法已能給出極強的運動學限制。
2. **入射軸對稱（axial symmetry）**[▶ 03:15](https://youtu.be/X76yD-uQ63Y?t=195)：在三維空間裡，除了散射角 $\theta$ 之外，還存在繞入射方向旋轉的方位角。但只要造成碰撞的交互作用力是**聯心力（central force）**，整個散射問題繞入射線具有**軸對稱性**，該方位角無關緊要，因此我們只需在單一**碰撞平面（collision plane）**上畫圖分析即可。

---

## 2. 二粒子打靶彈性碰撞的圖解法四步驟

### 2.1 已知條件與質心系速率關係

[▶ 09:50](https://youtu.be/X76yD-uQ63Y?t=590)

在**打靶彈性碰撞**中，事先給定已知的實驗條件為：$m_1$、$m_2$、子彈初速 $\vec v_{1i}$、靜止靶 $\vec v_{2i} = \vec 0$（注意：無論實驗室系是否為打靶，轉換到質心系永遠是對撞）。

由質心速度定義與孤立系統動量守恆，質心速度是**已知的常向量**（課本 Eq. (9.62), p. 349）：

$$
\boxed{\vec V_{CM} \equiv \frac{m_1\vec v_{1i} + m_2\vec v_{2i}}{m_1 + m_2} = \frac{m_1\vec v_{1f} + m_2\vec v_{2f}}{m_1 + m_2} = \frac{m_1}{m_1 + m_2}\vec v_{1i} = \text{常向量}}
$$

兩粒子在質心系中的初速度為（課本 Eq. (9.63)）：

$$
\begin{cases}
\vec v_{1i}{}' \equiv \vec v_{1i} - \vec V_{CM} = \dfrac{m_2}{m_1 + m_2}\vec v_{1i} \\[6pt]
\vec v_{2i}{}' \equiv \vec v_{2i} - \vec V_{CM} = -\vec V_{CM}
\end{cases}
$$

因為是**彈性碰撞**，末態速率等於初態速率（課本 Eqs. (9.64)–(9.65b)）：

$$
\boxed{\lvert\vec v_{1f}{}'\rvert = \lvert\vec v_{1i}{}'\rvert = \frac{m_2}{m_1 + m_2}\lvert\vec v_{1i}\rvert, \qquad \lvert\vec v_{2f}{}'\rvert = \lvert\vec v_{2i}{}'\rvert = \lvert\vec V_{CM}\rvert = \frac{m_1}{m_1 + m_2}\lvert\vec v_{1i}\rvert}
$$

這組式子立刻給出決定後續所有幾何性質的核心比值（課本 Eq. (9.68), p. 350）：

$$
\boxed{\frac{\lvert\vec V_{CM}\rvert}{\lvert\vec v_{1f}{}'\rvert} = \frac{\lvert\vec v_{2f}{}'\rvert}{\lvert\vec v_{1f}{}'\rvert} = \frac{m_1}{m_2}}
$$

---

### 2.2 圖解法四步驟與向量作圖

[▶ 15:59](https://youtu.be/X76yD-uQ63Y?t=959)

由於 $\lvert\vec v_{1f}{}'\rvert$ 與 $\vec V_{CM}$ 都已完全確定，圖解分析按以下四步進行（示範圖見 [▶ 19:51](https://youtu.be/X76yD-uQ63Y?t=1191)）：

1. **選定圓心**：在質心系中，取**質心（質心系原點）**作為接下來要畫的圓的圓心。
2. **畫質心系速度圓**：在碰撞平面上，以已知大小 $\lvert\vec v_{1f}{}'\rvert = \lvert\vec v_{1i}{}'\rvert$ 為半徑畫一個圓。**圓周上任意一點**都可能是子彈質心系末速度向量 $\vec v_{1f}{}'$ 的尖端點（因單憑守恆律無法決定具體角度 $\theta$）。
3. **假定一組 $\theta$ 定出質心系末速度**：在圓周上任選（假定）一個尖端點（等同於選定一個質心系散射角 $\theta$），向量 $\vec v_{1f}{}'$ 即確定；立刻沿其反方向、依質量反比（$\vec v_{2f}{}' = -\frac{m_1}{m_2}\vec v_{1f}{}'$）畫出靶粒子的質心系末速度 $\vec v_{2f}{}'$。
4. **加回 $\vec V_{CM}$ 返回實驗室系**：實驗是在實驗室參考系中量測數據，故把已知常向量 $\vec V_{CM}$ 加回去：
   $$
   \boxed{\vec v_{1f} = \vec v_{1f}{}' + \vec V_{CM}, \qquad \vec v_{2f} = \vec v_{2f}{}' + \vec V_{CM}}
   $$
   作圖技巧：把 $\vec V_{CM}$ 畫在入射方向水平線上、**箭頭指向圓心**；再從 $\vec V_{CM}$ 的**尾端**分別連向 $\vec v_{1f}{}'$ 與 $\vec v_{2f}{}'$ 的尖端，即直接得到實驗室系末速度 $\vec v_{1f}$、$\vec v_{2f}$，以及實驗室系散射角 $\psi$ 與靶反衝角 $\zeta$！

---

## 3. 依質量比分類討論

[▶ 30:04](https://youtu.be/X76yD-uQ63Y?t=1804)

由於 $\vec V_{CM}$ 的尾端究竟落在速度圓的**內部、圓周上、還是外部**，完全取決於 $\lvert\vec V_{CM}\rvert$ 與圓半徑 $\lvert\vec v_{1f}{}'\rvert$ 的大小比較——亦即質量比 $m_1 / m_2$——必須分為三種情況討論：$m_1 < m_2$、$m_1 > m_2$、$m_1 = m_2$。本集先完成前兩種情況（情況三留待下一集）。

### 3.1 情況一：子彈比靶輕

[▶ 30:37](https://youtu.be/X76yD-uQ63Y?t=1837)

> 【口頭】老師附註：「子彈比靶輕」是日常生活的口語說法，嚴格物理術語應講「子彈質量小於靶的質量」（質量並非重量）。

當 $m_1 < m_2$ 時，由質心系動量守恆及彈性碰撞得

$$
\lvert\vec v_{1i}{}'\rvert > \lvert\vec v_{2i}{}'\rvert = \lvert\vec V_{CM}\rvert
\quad\Longrightarrow\quad
\lvert\vec v_{1f}{}'\rvert > \lvert\vec v_{2f}{}'\rvert = \lvert\vec V_{CM}\rvert
$$

即 **$\lvert\vec V_{CM}\rvert < \text{圓半徑}$**，$\vec V_{CM}$ 的尾端落在**速度圓的內部**（對應課本 Fig. 9-11a, p. 348）。

讓質心系散射角 $\theta$ 掃過所有可能角度（$0 \to \pi$），觀察從 $\vec V_{CM}$ 尾端射向圓周的向量 $\vec v_{1f}$ 與水平線的夾角 $\psi$，立得三大結論 [▶ 34:58](https://youtu.be/X76yD-uQ63Y?t=2098)：

1. **角度範圍**：當 $\theta: 0 \to \pi$ 時，實驗室散射角同樣掃滿全範圍 **$\psi: 0 \to \pi$**。
2. **可能反彈**：存在 $\dfrac{\pi}{2} < \psi \le \pi$ 的角度區域，代表在實驗室系中**子彈有可能被靶反彈回來**！（符合直覺：輕球撞重球可能彈回。）
   > **課堂即時勘誤**[▶ 47:20](https://youtu.be/X76yD-uQ63Y?t=2840)：老師在寫情況一時，黑板最下方括號裡一度誤寫成「可能有 $\frac{\pi}{2} < \theta < \pi$」，在講到情況二結尾時自行發現並當場訂正：反彈看的是實驗室角，應為「$\frac{\pi}{2} < \psi \le \pi$」。
3. **一對一對應（$\theta \stackrel{1\text{-}1}{\longleftrightarrow} \psi$）**：每一個 $\theta$ 對應唯一的 $\psi$，反過來每一個實驗室散射角 $\psi$ 也對應唯一的質心系散射角 $\theta$（預告：下一個情況會出現二對一對應！）。

---

### 3.2 情況二：子彈比靶重

[▶ 40:43](https://youtu.be/X76yD-uQ63Y?t=2443)

當 $m_1 > m_2$（「子彈比靶重」）時，不等號反轉：

$$
\lvert\vec v_{1i}{}'\rvert < \lvert\vec v_{2i}{}'\rvert = \lvert\vec V_{CM}\rvert
\quad\Longrightarrow\quad
\lvert\vec v_{1f}{}'\rvert < \lvert\vec v_{2f}{}'\rvert = \lvert\vec V_{CM}\rvert
$$

即 **$\lvert\vec V_{CM}\rvert > \text{圓半徑}$**，$\vec V_{CM}$ 的尾端落在**速度圓的外部**（對應課本 Fig. 9-11b, p. 348 與 Fig. 9-14, p. 352；同時畫靶時注意 $\lvert\vec v_{2f}{}'\rvert > \lvert\vec v_{1f}{}'\rvert$，故 $\vec v_{2f}{}'$ 會伸出圓周之外）。

再次讓質心系散射角 $\theta$ 從 $0$ 掃到 $\pi$，從圓外的 $\vec V_{CM}$ 尾端射向圓周的向量 $\vec v_{1f}$ 呈現截然不同的行為 [▶ 44:58](https://youtu.be/X76yD-uQ63Y?t=2698)：

1. **存在最大實驗室散射角 $\psi_{\max}$**：$\psi$ 從 $0$ 增加，直到 $\vec v_{1f}$ 與速度圓**相切**（切點處 $\vec v_{1f} \perp \vec v_{1f}{}'$ 成直角）達到極大值 $\psi_{\max}$，之後隨 $\theta$ 繼續增大到 $\pi$，$\psi$ 反而折返減小回 $0$！
2. **不可能反彈**：由幾何圖一眼看出
   $$
   \psi_{\max} < \frac{\pi}{2}
   $$
   因此實驗室散射角**連 $90^\circ$ 都到不了**，**子彈絕無可能被靶反彈回來**（符合直覺：重球撞靜止輕球只會繼續向前偏折，不可能倒彈回去）。

> 【課本補充】老師在 46:29 請同學思考 $\psi_{\max}$ 的大小。由課本 Example 9.6, Eqs. (9.76)–(9.77) 與 Fig. 9-14 (p. 352)，在相切的直角三角形中，斜邊為 $\lvert\vec V_{CM}\rvert$、對邊為圓半徑 $\lvert\vec v_{1f}{}'\rvert$，因此
> $$\boxed{\sin\psi_{\max} = \frac{\lvert\vec v_{1f}{}'\rvert}{\lvert\vec V_{CM}\rvert} = \frac{m_2}{m_1} \quad\Longrightarrow\quad \psi_{\max} = \sin^{-1}\left(\frac{m_2}{m_1}\right) < \frac{\pi}{2}}$$
> 且當 $0 < \psi < \psi_{\max}$ 時，由圓外射出的射線會與圓周相交於**兩個點**，對應兩個不同的質心系散射角 $\theta$（即二對一對應，詳見下一集）。

---

## 4. 一頁速查表

| 項目 | 核心公式或結論 | 關鍵推導 / 物理意義 |
|---|---|---|
| 打靶質心速度 | $\vec V_{CM} = \dfrac{m_1}{m_1 + m_2}\vec v_{1i} = \text{常向量}$ | $\vec v_{2i} = \vec 0$；系統孤立故 $\vec V_{CM}$ 守恆 |
| 質心系速率與半徑比 | $\lvert\vec v_{1f}{}'\rvert = \dfrac{m_2}{m_1 + m_2}\lvert\vec v_{1i}\rvert$，$\lvert\vec v_{2f}{}'\rvert = \lvert\vec V_{CM}\rvert$ | $\dfrac{\lvert\vec V_{CM}\rvert}{\lvert\vec v_{1f}{}'\rvert} = \dfrac{m_1}{m_2}$ 決定圖解圓心與尾端位置 |
| 圖解法四步驟 | ① 圓心取質心 ② 半徑 $\lvert\vec v_{1f}{}'\rvert$ 畫圓 ③ 選 $\theta$ 定 $\vec v_{1f}{}', \vec v_{2f}{}'$ ④ 加 $\vec V_{CM}$ 回實驗室系 | 守恆律不定 $\theta$；聯心力有軸對稱故取碰撞平面 |
| 情況一：$m_1 < m_2$ | $\lvert\vec V_{CM}\rvert < \lvert\vec v_{1f}{}'\rvert$（尾端在圓內） | $\psi \in \left[0, \pi\right]$，$\theta \leftrightarrow \psi$ 一對一，**可能反彈**（$\psi > \frac{\pi}{2}$） |
| 情況二：$m_1 > m_2$ | $\lvert\vec V_{CM}\rvert > \lvert\vec v_{1f}{}'\rvert$（尾端在圓外） | $0 \le \psi \le \psi_{\max} = \sin^{-1}\left(\frac{m_2}{m_1}\right) < \frac{\pi}{2}$，**絕不反彈** |

---

## 5. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 情況二（$m_1 > m_2$）的 $\psi_{\max}$ 與二對一對應、情況三（$m_1 = m_2$） | [第 62 集（5-3）](62-target-elastic-collision-continued.md)：二粒子打靶彈性碰撞（續）——推導 $\tan\psi$、$\psi_{\max}$、$m_1 = m_2$ 時 $\psi + \zeta = 90^\circ$ 與能量關係 |
| 質心系與實驗室系散射角轉換 $\theta \leftrightarrow \psi$ | 第 65–66 集（6-3、7-1）：微分散射截面在質心系與實驗室系間的轉換 |

---

## 附：本集一句話總結

> **以質心為圓心、$\lvert\vec v_{1f}{}'\rvert$ 為半徑畫速度圓，再疊加 $\vec V_{CM}$ 返回實驗室系，只需比較 $\lvert\vec V_{CM}\rvert / \lvert\vec v_{1f}{}'\rvert = m_1/m_2$ 與 $1$ 的大小，就能直觀看出輕打重（$m_1 < m_2$）時角度一對一且可反彈，而重打輕（$m_1 > m_2$）時存在相切最大角 $\psi_{\max} < 90^\circ$、絕不反彈。**

---

*筆記依據林立教授「理論力學（二）」5-2 錄影逐字稿（whisper large-v3-turbo，48:06）、黑板影格核對與課本 `Thornton & Marion`（5th ed.）§9.6 整理。*
