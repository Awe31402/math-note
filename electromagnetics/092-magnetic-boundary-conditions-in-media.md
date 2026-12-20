---
course: 電磁學（二）（中興大學物理系）
episode: 92
lecture: 電磁學（二）13-3（後半）界面上的連接條件
date: 2021-05-27（YouTube 上傳日）
video: https://youtu.be/es3c5cBaZo0
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §6.3.3 Eqs. (6.24)–(6.27)（p. 284）（PDF p. 303）
---

# 第 92 集 · 電磁學（二）13-3（後半）：介質背景中界面上的連接條件——B⊥ 連續、H∥ 跳 K_f × n，為什麼用 H 而不用 B [▶ 影片](https://youtu.be/es3c5cBaZo0)

← 上一集：[091（最一般的靜磁學方程）](091-general-magnetostatic-equations-in-media.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[093（均勻磁化球）](093-uniformly-magnetized-sphere.md) →

> **課程**：電磁學（二）（Electromagnetism II），國立中興大學物理學系 — 第 92 集
> **講者**：中興大學物理系教授（依第 52 集 `28:20` 與第 65 集 `55:00` 字幕推定為林立教授，待確認，見第 1 集）
> **來源**：YouTube 錄影逐字稿（11:24，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §6.3.3（SI 單位制）
> **標記說明**：
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：「真空」→ 正空、「靜磁場」→ 近磁场、「介質」→ 界值、「$\vec{B}_{\text{外}}$」→ By、「靜磁情況」→ 进此情况、「跳變」→ 变识、「磁化」→ 词画、「單位向量」→ 单位上量、「指向」→ 直向、「選取」→ 选区／绳持、「逼近」→ 必经、「取 $P$ 點的值」→ 去P点的值、「習題」→ 系题、「磁向量位」→ 词向量式、「$P$ 點處」→ 提点出、「出第六章的習題」→ 选第六章的习题、「均勻磁化球」→ 均匀词画球。整集無靜音幻覺字幕。

> 這節課剩下的時間，很快介紹**任意介質背景**中界面上的連接條件（細節和數學推導過程前面講過，第 079 集）。特選座標：$z$ 軸由介質 2 指向介質 1、垂直界面，$x$ 軸沿**傳導面電流** $\vec{K}_f$。磁高斯定律用在跨越界面的圓柱盒上：$B_{\text{total}}$ 的垂直分量連續（第一式）。改頭換面的安培定律 $\oint\vec{H}\cdot d\vec{l} = I_{f,\text{enc}}$ 用在兩種跨越界面的迴路上：$H_x$ 連續（第二式）、$H_y$ 跳 $-K_f$（第三式）。為什麼不用 $\nabla\times\vec{B} = \mu_0\vec{J}_{\text{total}}$？因為 $\vec{J}_{\text{total}}$ 含事先無法掌控、無法測量的磁化電流。第二、三式乘上 $\vec{e}_x$、$\vec{e}_y$ 相加，用 $\vec{e}_y = \vec{e}_z\times\vec{e}_x$，得座標無關形式 $\vec{H}_{1\parallel} - \vec{H}_{2\parallel} = \vec{K}_f\times\vec{n}$。適用於任意介質（推導中沒用到介質的任何性質）。習題：用磁向量位重新表述，但「不要妄想把 $\vec{H}$ 寫成什麼東西的 curl」。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 設定](#1-設定)
- [2. 垂直分量：B_total 連續](#2-垂直分量b_total-連續)
- [3. 平行分量：為什麼用 H](#3-平行分量為什麼用-h)
- [4. 改寫成不依賴座標軸](#4-改寫成不依賴座標軸)
- [5. 習題與補充](#5-習題與補充)
- [6. 一頁速查表](#6-一頁速查表)
- [7. 與後續集數的連結](#7-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本（Griffiths 4th Ed.） |
|---|---|---|
| 設定、垂直分量 | [▶ 00:00](https://youtu.be/es3c5cBaZo0?t=0) | Eq. (6.26)（p. 284） |
| 平行分量（$\vec{H}$） | [▶ 02:35](https://youtu.be/es3c5cBaZo0?t=155) | Eq. (6.25)（p. 284） |
| 座標無關形式 | [▶ 04:39](https://youtu.be/es3c5cBaZo0?t=279) | Eqs. (6.25)、(6.27) |
| 習題、$\vec{H}_\perp + \vec{M}_\perp$ | [▶ 09:24](https://youtu.be/es3c5cBaZo0?t=564) | Eq. (6.24) |

---

## 1. 設定

[▶ 00:00](https://youtu.be/es3c5cBaZo0?t=0)

現在是**介質背景，而且是任意介質背景**。界面一側是區域 2、另一側是區域 1：可能其中一個是介質、一個是真空，或兩個都是介質；界面可能是曲面，不一定是平面。要探討靜磁場與磁輔助場在界面上每一點的連接條件（[▶ 00:00](https://youtu.be/es3c5cBaZo0?t=0)、[▶ 00:30](https://youtu.be/es3c5cBaZo0?t=30)）。

對界面上有興趣的點 $P$，取通過 $P$、和界面在 $P$ 相切的面。界面上很可能有**傳導面電流** $\vec{K}_f$ 在流，也可能有磁化面電流。特殊的座標軸選取（[▶ 01:02](https://youtu.be/es3c5cBaZo0?t=62)、[▶ 01:33](https://youtu.be/es3c5cBaZo0?t=93)）：

- $z$ 軸：在 $P$ 點垂直界面，**由介質 2 指向介質 1**；
- $x$ 軸：沿 $\vec{K}_f$ 的方向；
- $y$ 軸隨之決定。

---

## 2. 垂直分量：B_total 連續

[▶ 01:33](https://youtu.be/es3c5cBaZo0?t=93)

把**磁高斯定律**的積分形式 $\oint\vec{B}\cdot d\vec{a} = 0$ 巧妙地用在跨越界面、包含 $P$ 點的圓柱體區域上（[▶ 01:33](https://youtu.be/es3c5cBaZo0?t=93)、[▶ 02:04](https://youtu.be/es3c5cBaZo0?t=124)）：

$$
\text{第一式：}\quad B_{1z}\left(P\right) = B_{2z}\left(P\right)\qquad\text{即}\qquad B_{1\perp}\left(P\right) = B_{2\perp}\left(P\right)
$$

強調這裡的 $\vec{B}$ 是 $\vec{B}_{\text{total}} = \vec{B}_{\text{外}} + \vec{B}_M$。

---

## 3. 平行分量：為什麼用 H

[▶ 02:35](https://youtu.be/es3c5cBaZo0?t=155)

把靜磁情況下**改頭換面的安培定律**（第 089 集）

$$
\nabla\times\vec{H} = \vec{J}_f\qquad\Longleftrightarrow\qquad\oint_L\vec{H}\cdot d\vec{l} = \int_S\vec{J}_f\cdot d\vec{a}
$$

的積分形式巧妙地用在跨越界面、包含 $P$ 點的封閉迴路 $L$，以及以 $L$ 為邊界的面 $S$ 上（[▶ 02:35](https://youtu.be/es3c5cBaZo0?t=155)–[▶ 04:39](https://youtu.be/es3c5cBaZo0?t=279)）：

- **迴路一**：在 $xz$ 平面跨越界面（$y$ 軸垂直黑板指出來），沒有傳導電流穿過：

$$
\text{第二式：}\quad H_{1x}\left(P\right) = H_{2x}\left(P\right)
$$

- **迴路二**：在 $yz$ 平面跨越界面（$x$ 軸垂直黑板指進去，$\vec{K}_f$ 沿 $+x$）：

$$
\text{第三式：}\quad H_{1y}\left(P\right) - H_{2y}\left(P\right) = -K_f
$$

**為什麼不用 $\nabla\times\vec{B} = \mu_0\vec{J}_{\text{total}}$？**（[▶ 03:07](https://youtu.be/es3c5cBaZo0?t=187)、[▶ 03:37](https://youtu.be/es3c5cBaZo0?t=217)）那裡的 $\vec{J}$ 是 $\vec{J}_{\text{total}}$，包含磁化的部分 $\vec{J}_M$。它**事先沒辦法控制、沒辦法測量、沒辦法預測**。放在等式右邊，得出的連接條件就會包含沒辦法掌控的 $\vec{J}_M$ 或 $\vec{K}_M$，用起來不方便。所以改用 $\vec{H}$ 的式子，讓等式右邊是事先可以掌控、調控、測量的傳導電流 $\vec{J}_f$。

---

## 4. 改寫成不依賴座標軸

[▶ 04:39](https://youtu.be/es3c5cBaZo0?t=279)

第二、三式依賴很特殊的座標軸選取，希望改寫成與座標軸無關（[▶ 04:39](https://youtu.be/es3c5cBaZo0?t=279)–[▶ 07:17](https://youtu.be/es3c5cBaZo0?t=437)）：

- 第一式：要知道 $z$ 方向就是垂直界面的方向。
- 第二式兩邊乘上 $\vec{e}_x$，第三式兩邊乘上 $\vec{e}_y$，相加。$x$ 分量加 $y$ 分量就是平行於界面的分量：

$$
\vec{H}_{1\parallel} - \vec{H}_{2\parallel} = -K_f\vec{e}_y
$$

- 用 $\vec{e}_y = \vec{e}_z\times\vec{e}_x$，以及在這個特殊座標下 $\vec{K}_f = K_f\vec{e}_x$：

$$
-K_f\vec{e}_y = -K_f\left(\vec{e}_z\times\vec{e}_x\right) = \left(K_f\vec{e}_x\right)\times\vec{e}_z = \vec{K}_f\times\vec{e}_z
$$

- $\vec{e}_z$ 其實就是在 $P$ 點垂直界面、**由區域 2 指向區域 1** 的單位向量 $\vec{n}$。

> **介質背景中界面上的連接條件**（[▶ 08:23](https://youtu.be/es3c5cBaZo0?t=503)、[▶ 08:53](https://youtu.be/es3c5cBaZo0?t=533)）
> $$
> \text{(1)}\quad B_{1\perp}\left(P\right) = B_{2\perp}\left(P\right)\qquad\left(\vec{B} = \vec{B}_{\text{total}}\right)
> $$
> $$
> \text{(2)}\quad \vec{H}_{1\parallel}\left(P\right) - \vec{H}_{2\parallel}\left(P\right) = \vec{K}_f\left(P\right)\times\vec{n}
> $$
> 下標 1、2 表示從區域 1、區域 2 出發無限逼近 $P$ 點；$\vec{K}_f$ 取 $P$ 點的值；$\vec{n}$ 由區域 2 指向區域 1。**適用於任意介質**：推導過程中根本沒用到介質是線性、非線性、均勻、非均勻、各向同性、各向異性。

**用 $\vec{B}$ 的平行分量也可以**（[▶ 07:17](https://youtu.be/es3c5cBaZo0?t=437)、[▶ 07:48](https://youtu.be/es3c5cBaZo0?t=468)）：用 $\nabla\times\vec{B} = \mu_0\vec{J}_{\text{total}}$ 的積分形式，配合上面兩式，會得回前面講過的（第 079 集）

$$
\vec{B}_1\left(P\right) - \vec{B}_2\left(P\right) = \mu_0\left(\vec{K}\times\vec{n}\right)
$$

道理上仍然有這個連接條件，但這裡的 $\vec{K}$ 是 $\vec{K}_{\text{total}}$，包含做實驗的人事先無法調控、無法測量的 $\vec{K}_M$，實際操作上不方便。

【課本補充】Griffiths §6.3.3（p. 284）：Eq. (6.23) $\nabla\cdot\vec{H} = -\nabla\cdot\vec{M}$ 給出 $H^\perp_{\text{above}} - H^\perp_{\text{below}} = -\left(M^\perp_{\text{above}} - M^\perp_{\text{below}}\right)$（Eq. 6.24）；$\nabla\times\vec{H} = \vec{J}_f$ 給出 $\vec{H}^\parallel_{\text{above}} - \vec{H}^\parallel_{\text{below}} = \vec{K}_f\times\hat{n}$（Eq. 6.25）。對照 $B^\perp$ 連續（Eq. 6.26）與 $\vec{B}^\parallel_{\text{above}} - \vec{B}^\parallel_{\text{below}} = \mu_0\left(\vec{K}\times\hat{n}\right)$（Eq. 6.27）。在磁化材料存在時，課本說有時前者（$\vec{H}$ 的形式）比較有用。

---

## 5. 習題與補充

[▶ 09:24](https://youtu.be/es3c5cBaZo0?t=564)

**習題**（[▶ 09:24](https://youtu.be/es3c5cBaZo0?t=564)）：非常簡單——請把這兩個連接條件用**磁向量位**重新表述。「小心一點，**不要妄想把 $\vec{H}$ 寫成什麼東西的 curl**，不要這樣子妄想。」

> 以下**不是逐字稿內容**，是依第 089 集推論的提示：$\nabla\cdot\vec{H} = -\nabla\cdot\vec{M}$ 一般不為零，所以 $\vec{H}$ 一般不能寫成某個向量場的旋度；有磁向量位的是 $\vec{B}_{\text{total}} = \nabla\times\vec{A}_{\text{total}}$。改寫時應從 $\vec{B}_{\text{total}}$ 與 $\vec{H} = \frac{1}{\mu_0}\nabla\times\vec{A}_{\text{total}} - \vec{M}$ 出發。

**補充：第一式的另一種寫法**（[▶ 09:57](https://youtu.be/es3c5cBaZo0?t=597)、[▶ 10:27](https://youtu.be/es3c5cBaZo0?t=627)）：$\vec{B}_{\text{total}} = \mu_0\left(\vec{H} + \vec{M}\right)$，所以 $B_{\text{total}}$ 的垂直分量在界面上連續，也可以寫成

$$
H_{1\perp} + M_{1\perp} = H_{2\perp} + M_{2\perp}\qquad\text{（在界面 } P \text{ 點處）}
$$

（這正是 Griffiths Eq. 6.24 的形式。）

**接下來**（[▶ 10:27](https://youtu.be/es3c5cBaZo0?t=627)、[▶ 11:02](https://youtu.be/es3c5cBaZo0?t=662)）：這個禮拜還不急著出第六章的習題。下個禮拜先講**均勻磁化球**，再舉一兩個例題，之後才勾一些第六章的習題。「今天的上課就上到這兒為止。」

---

## 6. 一頁速查表

| 項目 | 結果 | 關鍵一步 |
|---|---|---|
| 垂直分量 | $B_{1\perp} = B_{2\perp}$（$\vec{B}_{\text{total}}$），即 $H_\perp + M_\perp$ 連續 | 磁高斯定律＋跨界面圓柱盒 |
| 平行分量 | $\vec{H}_{1\parallel} - \vec{H}_{2\parallel} = \vec{K}_f\times\vec{n}$ | $\oint\vec{H}\cdot d\vec{l} = I_{f,\text{enc}}$；$-K_f\vec{e}_y = \vec{K}_f\times\vec{e}_z$ |
| 為什麼用 $\vec{H}$ | 右邊只有可控、可測的 $\vec{K}_f$ | $\vec{J}_{\text{total}}$ 含無法掌控的 $\vec{J}_M$ |
| $\vec{B}$ 的平行分量 | $\vec{B}_1 - \vec{B}_2 = \mu_0\vec{K}_{\text{total}}\times\vec{n}$ | 道理上成立、實際不方便 |
| 適用範圍 | 任意介質 | 推導未用到介質性質 |

---

## 7. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 均勻磁化球 | 第 093 集 |
| 介質中的連接條件 | 第六章例題、習題 |

---

## 附：本集一句話總結

> **任意介質背景中，界面上 $\vec{B}_{\text{total}}$ 的垂直分量連續，$\vec{H}$ 的平行分量跳 $\vec{K}_f\times\vec{n}$；用 $\vec{H}$ 而不用 $\vec{B}$，是因為右邊只剩事先可掌控、可測量的傳導面電流。**

---

## ⚠️ 待確認清單

（本集無待確認項。講者姓名見第 001 集。）

---

*筆記依據中興大學物理系「電磁學（二）」13-3（後半）錄影逐字稿（whisper large-v3-turbo，11:24）與課本 Griffiths Introduction to Electrodynamics 4th Ed. §6.3.3 整理。*
