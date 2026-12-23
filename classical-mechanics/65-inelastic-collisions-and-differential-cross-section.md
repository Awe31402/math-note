---
course: 理論力學（二）（中興大學物理系，林立）
episode: 65
lecture: 6-3（二粒子打靶彈性碰撞之微分散射截面）
date: —
video: https://youtu.be/0GEkzEsb7RQ
notes: 課本 `Thornton & Marion` Ch. 9 §9.8 (pp. 358–359)、§9.9 (pp. 363–364)
---

# 第 65 集 · 6-3：二粒子打靶彈性碰撞之微分散射截面 [▶ 影片](https://youtu.be/0GEkzEsb7RQ)

← 上一集：[64](64-elastic-collision-energy-relations-application.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[66](66-cross-sections-in-reduced-mass-and-cm-frames.md) →

> **課程**：理論力學（二）（Classical Mechanics II），國立中興大學物理系 — 第 65 集
> **講者**：林立教授
> **來源**：YouTube 錄影逐字稿（54:19，whisper large-v3-turbo）＋ 黑板影格核對 ＋ 課本 `Thornton & Marion`（5th ed.）§§9.8–9.9, pp. 358–359, 363–364
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「回復係數 $\varepsilon$」聽成「回復西數 Y／EPSOM」、「打靶」聽成「打把／打法／打板」、「靶粒子」聽成「把粒子／拔粒子」、「質心系」聽成「直行系／執行系」、「散射截面」聽成「散射界面／散射減面／散射結面／散射解面」、「撞擊參數 $b$」聽成「撞擊參數小B」、「立體角 $\psi, \phi$」聽成「PuSe／普西／普C／Pi／vi」、「量綱」聽成「量剛／量高」、「不生不滅」聽成「不生不滅」、「勢能」聽成「續能」、「初／末速度」聽成「粗／more速度」等。06:15–09:46、15:10–19:48、28:20–30:50、43:35–44:23 為擦寫黑板空檔，字幕出現雜訊，略過。以下正文依黑板影格還原，不再逐處標註。

> 上半場簡短介紹**二粒子非彈性碰撞**：引進**回復係數** $\varepsilon$（末態與初態相對速率之比），證明在質心系裡各粒子的末速率恰好縮放為初速率的 $\varepsilon$ 倍，並將圖解法直接推廣至非彈性打靶碰撞。下半場正式切入第九章後半最核心的物理量——**微分散射截面（differential scattering cross section）**與**總散射截面（total scattering cross section）**：先精確定義**撞擊參數 $b$**、**散射角**與**入射強度 $I$**，再從虛擬無窮大平面上的**粒子數守恆**直觀引出 $d\sigma \equiv \frac{dN}{I}$ 並驗證其量綱為「面積」。

---

## 目錄

- [0. 這堂課怎麼進行](#0-這堂課怎麼進行)
- [1. 二粒子非彈性碰撞簡介](#1-二粒子非彈性碰撞簡介)
  - [1.1 回復係數的定義與質心系關係](#11-回復係數的定義與質心系關係)
  - [1.2 非彈性打靶碰撞的圖解法](#12-非彈性打靶碰撞的圖解法)
- [2. 散射截面的三個前置定義](#2-散射截面的三個前置定義)
  - [2.1 撞擊參數與散射角](#21-撞擊參數與散射角)
  - [2.2 入射強度與其量綱](#22-入射強度與其量綱)
- [3. 微分散射截面與總散射截面的定義](#3-微分散射截面與總散射截面的定義)
  - [3.1 虛擬無窮大平面上的粒子數守恆](#31-虛擬無窮大平面上的粒子數守恆)
  - [3.2 微分散射截面的定義、量綱與幾何圖像](#32-微分散射截面的定義量綱與幾何圖像)
  - [3.3 總散射截面](#33-總散射截面)
- [4. 一頁速查表](#4-一頁速查表)
- [5. 與後續集數的連結](#5-與後續集數的連結)

---

## 0. 這堂課怎麼進行

| 階段 | 影片時間 | 核心內容 | 對應課本（Thornton & Marion 5th ed.） |
|---|---|---|---|
| 非彈性碰撞與回復係數 $\varepsilon$ | [▶ 00:00](https://youtu.be/0GEkzEsb7RQ?t=0) | 定義 $\varepsilon \equiv \frac{\lvert\vec v_{1f} - \vec v_{2f}\rvert}{\lvert\vec v_{1i} - \vec v_{2i}\rvert}$，推得 $\frac{\lvert\vec v_{1f}{}'\rvert}{\lvert\vec v_{1i}{}'\rvert} = \frac{\lvert\vec v_{2f}{}'\rvert}{\lvert\vec v_{2i}{}'\rvert} = \varepsilon$ | §9.8 Eq. (9.104) (p. 359) |
| 非彈性打靶碰撞圖解法 | [▶ 09:46](https://youtu.be/0GEkzEsb7RQ?t=586) | 速度圓半徑改為 $\varepsilon\lvert\vec v_{1i}{}'\rvert$；$\varepsilon$ 與 $\theta$ 皆須給定或由動力學求 | 課本沒有 |
| 撞擊參數 $b$ 與散射角 | [▶ 19:48](https://youtu.be/0GEkzEsb7RQ?t=1188) | 強調 $t \to -\infty$ 入射直線與 $t \to +\infty$ 出射直線；定義 $b$ 與 $\psi$（或 $\theta$） | §9.9 Fig. 9-20 (p. 363) |
| 入射強度 $I$ 與粒子數守恆 | [▶ 30:52](https://youtu.be/0GEkzEsb7RQ?t=1852) | 定義 $I$（量綱 $T^{-1}L^{-2}$）；均勻粒子束射向虛擬面積 $A$：$IA = N_0 + \sum_i dN_i$ | §9.9 (p. 363) |
| 微分散射截面 $d\sigma$ 與總截面 $\sigma$ | [▶ 45:58](https://youtu.be/0GEkzEsb7RQ?t=2758) | 定義 $d\sigma\left(\psi, \phi\right) \equiv \frac{1}{I}\,dN\left(\psi, \phi\right)$（量綱為面積）與總散射截面 $\sigma = \sum_i d\sigma_i$ | §9.9 Eqs. (9.116)–(9.117b) (p. 364) |

> **符號提醒**：
> - 本集 §1 的 $\varepsilon$ 是**回復係數**（不是橢圓離心率！）。
> - 本集 §3 的 $\phi$ 是三維立體角中的方位角（不是第 60 集的質心系靶反衝角）。

---

## 1. 二粒子非彈性碰撞簡介

### 1.1 回復係數的定義與質心系關係

[▶ 00:00](https://youtu.be/0GEkzEsb7RQ?t=0)

凡不符合彈性碰撞條件的過程皆屬非彈性碰撞，種類繁多。本節只考慮最單純的一類非彈性碰撞：**碰撞前後粒子數目皆為 $2$、粒子種類也不變**，僅因內在狀態／位能不守恆導致動能不守恆（仍分打靶與對撞）。

定義**回復係數（coefficient of restitution）** $\varepsilon$ 為**末態相對速率**與**初態相對速率**的比值（對應課本 §9.8 Eq. (9.104), p. 359）：

$$
\boxed{\varepsilon \equiv \frac{\lvert\vec v_{1f} - \vec v_{2f}\rvert}{\lvert\vec v_{1i} - \vec v_{2i}\rvert}}
$$

因為轉換到質心系只是每個速度同減去常向量 $\vec V_{CM}$，相對速度不變，故在質心系裡形式完全相同：

$$
\varepsilon = \frac{\lvert\vec v_{1f}{}' - \vec v_{2f}{}'\rvert}{\lvert\vec v_{1i}{}' - \vec v_{2i}{}'\rvert}
$$

即使是非彈性碰撞，孤立系統的**動量守恆**依然成立，因此在質心系仍有 $\vec v_{2i}{}' = -\dfrac{m_1}{m_2}\vec v_{1i}{}'$ 與 $\vec v_{2f}{}' = -\dfrac{m_1}{m_2}\vec v_{1f}{}'$。代入上式（分子分母同消公因子 $1 + \frac{m_1}{m_2}$），立得 [▶ 03:08](https://youtu.be/0GEkzEsb7RQ?t=188)：

$$
\boxed{\frac{\lvert\vec v_{1f}{}'\rvert}{\lvert\vec v_{1i}{}'\rvert} = \frac{\lvert\vec v_{2f}{}'\rvert}{\lvert\vec v_{2i}{}'\rvert} = \varepsilon}
$$

依 $\varepsilon$ 的數值立刻分類：

| 回復係數 $\varepsilon$ | 碰撞類型 | 動能變化 |
|---|---|---|
| $\varepsilon = 1$ | **彈性碰撞**（廣義非彈性碰撞的特例） | 動能守恆 |
| $0 \le \varepsilon < 1$ | **非彈性碰撞**（吸能；$\varepsilon = 0$ 為完全非彈性） | 動能減少 |
| $\varepsilon > 1$ | **非彈性碰撞**（放能，如炸彈爆炸） | 動能增加 |

> 【課本補充】課本 §9.8 Eq. (9.103) (p. 359) 另以 $Q$ 值描述能量變化：$Q + \frac{1}{2}m_1 u_1^2 + \frac{1}{2}m_2 u_2^2 = \frac{1}{2}m_1 v_1^2 + \frac{1}{2}m_2 v_2^2$，其中 $Q = 0$ 為彈性、$Q > 0$ 為放能（exoergic，對應 $\varepsilon > 1$）、$Q < 0$ 為吸能（endoergic，對應 $0 \le \varepsilon < 1$）。

---

### 1.2 非彈性打靶碰撞的圖解法

[▶ 09:46](https://youtu.be/0GEkzEsb7RQ?t=586)

因為動量守恆與質心速度 $\vec V_{CM} = \dfrac{m_1}{m_1 + m_2}\vec v_{1i}$ 與碰撞是否彈性無關，[第 61 集](61-graphical-analysis-of-elastic-collisions.md)的圖解法**幾乎原封不動適用**，只差一步：

1. 在質心系中，以質心為圓心。
2. 在碰撞平面內，以 **$\lvert\vec v_{1f}{}'\rvert = \varepsilon\lvert\vec v_{1i}{}'\rvert$** 為半徑畫圓（不再等於 $\lvert\vec v_{1i}{}'\rvert$！）。
   - **重要差異**：單憑守恆律不只無法定出散射角 $\theta$，也**無法定出回復係數 $\varepsilon$**，故 $\varepsilon$ 必須由實驗量測或動力學事先給定。
3. 選定（假定）一個散射角 $\theta$ 定出 $\vec v_{1f}{}'$，立刻由動量守恆定出 $\vec v_{2f}{}' = -\dfrac{m_1}{m_2}\vec v_{1f}{}'$。
4. 各自加上 $\vec V_{CM}$ 返回實驗室系：$\vec v_{1f} = \vec v_{1f}{}' + \vec V_{CM}$、$\vec v_{2f} = \vec v_{2f}{}' + \vec V_{CM}$，即讀出實驗室角 $\psi, \zeta$。

老師將非彈性打靶碰撞依 $m_1 < m_2$、$m_1 > m_2$、$m_1 = m_2$ 的詳細分析留作練習題 [▶ 13:57](https://youtu.be/0GEkzEsb7RQ?t=837)。

---

## 2. 散射截面的三個前置定義

[▶ 19:48](https://youtu.be/0GEkzEsb7RQ?t=1188)

接下來進入第九章最重要的核心物理量——**散射截面（scattering cross section）**與**微分散射截面（differential scattering cross section）**。老師說明：此物理量原則上可定義於任何二粒子碰撞（含對撞與非彈性），但初次介紹為了讓觀念清晰，先限定在**二粒子打靶彈性碰撞**中定義（因「散射」與「碰撞」同義，習慣稱散射截面）。

### 2.1 撞擊參數與散射角

[▶ 21:20](https://youtu.be/0GEkzEsb7RQ?t=1280)

令碰撞發生於 $t = 0$ 附近：

1. **撞擊參數（impact parameter）$b$**（課本 §9.9 Fig. 9-20, p. 363）：
   在**實驗室參考系**中、於 **$t \to -\infty$** 時刻（遠在碰撞之前，兩粒子相距甚遠而皆為自由粒子，子彈沿一直線——**入射直線**——前進），**靜止靶粒子到入射直線的垂直距離**即為撞擊參數 $b$。
   - 等價說法：過靶畫一條與入射直線平行的直線，兩平行線之間的垂直距離就是 $b$。
   - **務必在 $t \to -\infty$ 找直線**：當 $t$ 接近 $0$ 時子彈已受靶的作用力偏折，路徑不再是直線！

2. **入射粒子的散射角（scattering angle）**[▶ 22:50](https://youtu.be/0GEkzEsb7RQ?t=1370)：
   在 **$t \to +\infty$** 時刻（遠在碰撞之後，粒子再度成為自由粒子，沿一條出射直線前進），**出射直線與入射直線的夾角**。
   - 此操作在實驗室參考系進行得 $\psi$；在質心系進行則得 $\theta$。

---

### 2.2 入射強度與其量綱

[▶ 30:52](https://youtu.be/0GEkzEsb7RQ?t=1852)

> **定義（入射強度，intensity，$I$）**：在實驗室參考系中，**每單位時間內**，通過某個與入射方向垂直的虛擬平面的**每單位面積**的子彈粒子數。

檢查量綱（此處 $I$ 是粒子束通量密度，不是電磁學的電流；粒子數無量綱）[▶ 32:56](https://youtu.be/0GEkzEsb7RQ?t=1976)：

$$
\boxed{\operatorname{dim}\left(I\right) = \frac{1}{\text{時間}\times\text{面積}} = T^{-1}L^{-2}}
$$

---

## 3. 微分散射截面與總散射截面的定義

### 3.1 虛擬無窮大平面上的粒子數守恆

[▶ 34:01](https://youtu.be/0GEkzEsb7RQ?t=2041)

為了直觀引進微分散射截面，老師建構一個**虛擬思想實驗**：
- 取一個垂直於入射方向、向四周無限延伸的虛擬平面，其面積記為 $A$（名義上是 $\left(+\infty\right)^2$，先用符號 $A$ 掌握）。
- 假想沿入射方向，以**均勻分布的強度 $I$** 持續射入子彈粒子束。則每單位時間（$\Delta t = 1$）射向整個平面的總子彈粒子數為 $I\cdot A$（量綱：$T^{-1}L^{-2}\cdot L^2 = T^{-1}$，即單位時間粒子數）。

因為是**彈性碰撞**，子彈粒子**不生不滅**（種類與數目守恆）。追蹤這 $I\cdot A$ 個入射粒子與靶作用後的命運，可分成兩大類 [▶ 40:29](https://youtu.be/0GEkzEsb7RQ?t=2429)：
1. **未被散射**：若有粒子因撞擊參數 $b$ 太大、距離靶太遠而完全沒受到交互作用力，直直飛過，設每單位時間有 $N_0$ 個（注意：$N_0 \ge 0$；若作用力延伸至無窮遠讓所有粒子都多少被偏折，則 $N_0 = 0$）。
2. **被散射至各個方向**：每單位時間被散射至立體角方向 $\left(\psi_1, \phi_1\right)$ 附近的粒子數記為 $dN_1\left(\psi_1, \phi_1\right)$，散射至 $\left(\psi_2, \phi_2\right)$ 附近記為 $dN_2\left(\psi_2, \phi_2\right)$，依此類推。

由**粒子數守恆**，單位時間入射總數必等於所有命運的粒子數加總：

$$
I\cdot A = N_0 + dN_1\left(\psi_1, \phi_1\right) + dN_2\left(\psi_2, \phi_2\right) + \cdots = N_0 + \sum_i dN_i\left(\psi_i, \phi_i\right)
$$

---

### 3.2 微分散射截面的定義、量綱與幾何圖像

[▶ 45:58](https://youtu.be/0GEkzEsb7RQ?t=2758)

將上式中的每一項散射粒子數改寫成 $dN_i \equiv I\cdot d\sigma_i$，即定義方向 $\left(\psi, \phi\right)$ 上的**微分散射截面（differential scattering cross section）** $d\sigma\left(\psi, \phi\right)$：

$$
\boxed{d\sigma\left(\psi, \phi\right) \equiv \frac{1}{I}\,dN\left(\psi, \phi\right)}
$$

其中 $dN\left(\psi, \phi\right)$ 是**單位時間內**被散射到立體角方向 $\left(\psi, \phi\right)$ 處的粒子數。代入粒子數守恆式得

$$
I\cdot A = N_0 + I\sum_i d\sigma_i
$$

**量綱檢查——為何叫做截「面」？**[▶ 47:10](https://youtu.be/0GEkzEsb7RQ?t=2830)

$$
\operatorname{dim}\left(d\sigma\right) = \frac{\operatorname{dim}\left(dN\right)}{\operatorname{dim}\left(I\right)} = \frac{T^{-1}}{T^{-1}L^{-2}} = \boxed{L^2\text{（面積）}}
$$

**幾何直觀圖像**[▶ 49:52](https://youtu.be/0GEkzEsb7RQ?t=2992)：在面積為 $A$ 的虛擬入射平面上，**$d\sigma_i$ 正代表其中一小塊有效面積**——凡是穿過這塊小面積 $d\sigma_i$ 的入射子彈（每單位時間共有 $I\cdot d\sigma_i$ 個），最終就會被靶散射到立體角 $\left(\psi_i, \phi_i\right)$ 的方向上！

> 【課本補充】課本 `Thornton & Marion` §9.9 Eqs. (9.116)–(9.117b) (p. 364) 進一步把 $d\sigma$ 除以立體角元 $d\Omega$（質心系為 $d\Omega'$），將**每單位立體角的散射截面** $\sigma\left(\theta\right) \equiv \dfrac{d\sigma}{d\Omega'} = \dfrac{1}{I}\dfrac{dN}{d\Omega'}$ 稱為 differential scattering cross section（故 $d\sigma = \sigma\left(\theta\right)d\Omega' = \frac{dN}{I}$）。因立體角（球面度 steradian）無量綱，兩者量綱同為面積 $L^2$；後續第 66–68 集將明確把 $d\Omega$ 寫出並聯繫撞擊參數 $b$。

---

### 3.3 總散射截面

[▶ 52:50](https://youtu.be/0GEkzEsb7RQ?t=3170)

把所有「有被散射」的各方向微分散射截面全部加總（對應單位時間內被散射的總粒子數 $N \equiv \sum_i dN_i$），即得**總散射截面（total scattering cross section，常簡稱散射截面）** $\sigma$：

$$
\boxed{\sigma \equiv \sum_i d\sigma_i = \frac{N}{I}}
$$

粒子數守恆式隨之化為極為簡潔的最終形式：

$$
I\cdot A = N_0 + I\cdot\sigma
$$

（幾何上，$\sigma$ 就是虛擬平面上「所有會讓入射子彈被靶偏折」的總有效截面積！）

---

## 4. 一頁速查表

| 項目 | 核心公式或結論 | 關鍵推導 / 物理意義 |
|---|---|---|
| 回復係數 $\varepsilon$ | $\varepsilon \equiv \dfrac{\lvert\vec v_{1f} - \vec v_{2f}\rvert}{\lvert\vec v_{1i} - \vec v_{2i}\rvert} = \dfrac{\lvert\vec v_{1f}{}'\rvert}{\lvert\vec v_{1i}{}'\rvert} = \dfrac{\lvert\vec v_{2f}{}'\rvert}{\lvert\vec v_{2i}{}'\rvert}$ | $\varepsilon = 1$ 彈性；$0 \le \varepsilon < 1$ 減能；$\varepsilon > 1$ 增能 |
| 非彈性打靶圖解法 | 速度圓半徑改為 $\varepsilon\lvert\vec v_{1i}{}'\rvert$ | 守恆律既不定 $\theta$ 也不定 $\varepsilon$，皆須給定 |
| 撞擊參數 $b$ | $t \to -\infty$ 時靶到入射直線的垂直距離 | 必須在自由粒子直線區（$t \to -\infty$）定義 |
| 入射強度 $I$ | 單位時間通過垂直入射面之單位面積粒子數 | $\operatorname{dim}\left(I\right) = T^{-1}L^{-2}$ |
| 粒子數守恆 | $IA = N_0 + \sum_i dN_i = N_0 + I\sum_i d\sigma_i = N_0 + I\sigma$ | 彈性碰撞粒子不生不滅；$N_0 \ge 0$ 為未散射數 |
| 微分散射截面與總截面 | $d\sigma\left(\psi, \phi\right) \equiv \dfrac{1}{I}\,dN\left(\psi, \phi\right)$，$\sigma \equiv \sum_i d\sigma_i = \dfrac{N}{I}$ | 量綱為**面積** $L^2$；代表入射面上的有效靶面積 |

---

## 5. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 撞擊參數 $b$、入射強度 $I$ 與微分散射截面 $d\sigma$ | [第 66 集（7-1）](66-cross-sections-in-reduced-mass-and-cm-frames.md)：折合質量系與質心系之散射截面（引入 $d\Omega$ 與不同參考系間的換算） |
| $d\sigma$ 與總散射截面 $\sigma$ | 第 67–68 集（7-2、7-3）：微分散射截面之計算（硬球散射、長程力 vs 短程力）與第 69–70 集拉塞福散射 |

---

## 附：本集一句話總結

> **非彈性碰撞的回復係數 $\varepsilon$ 在質心系裡正好是末初速率比（圖解法僅將圓半徑縮放 $\varepsilon$ 倍）；而散射截面的本質，則是從彈性碰撞的粒子數守恆 $IA = N_0 + I\sum d\sigma_i$ 中抽離出量綱為「面積」的有效靶面積 $d\sigma = dN/I$。**

---

*筆記依據林立教授「理論力學（二）」6-3 錄影逐字稿（whisper large-v3-turbo，54:19）、黑板影格核對與課本 `Thornton & Marion`（5th ed.）§§9.8–9.9 整理。*
