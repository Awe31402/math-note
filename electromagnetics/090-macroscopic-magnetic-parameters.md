---
course: 電磁學（二）（中興大學物理系）
episode: 90
lecture: 電磁學（二）13-2（後半）描述磁性的宏觀參數
date: 2021-05-27（YouTube 上傳日）
video: https://youtu.be/h5JKJ3aoR-c
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §6.4.1 Eqs. (6.28)–(6.33)、Table 6.1（pp. 284–286）（PDF pp. 303–305）
---

# 第 90 集 · 電磁學（二）13-2（後半）：描述磁性的宏觀參數——磁化率 χ_M、磁導率 μ、相對磁導率 μ_r，八種介質組合，最簡單介質內部的比例關係 [▶ 影片](https://youtu.be/h5JKJ3aoR-c)

← 上一集：[089（磁輔助場）](089-auxiliary-magnetic-field-h.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[091（最一般的靜磁學方程）](091-general-magnetostatic-equations-in-media.md) →

> **課程**：電磁學（二）（Electromagnetism II），國立中興大學物理學系 — 第 90 集
> **講者**：中興大學物理系教授（依第 52 集 `28:20` 與第 65 集 `55:00` 字幕推定為林立教授，待確認，見第 1 集）
> **來源**：YouTube 錄影逐字稿（12:20，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §6.4.1（SI 單位制）
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：「接著上一個黑板」→ 接著上於黑板、「$\chi_M$」→ Ki M／KiM／KIM／开M、「$\chi_e$」→ Ki E、「傾向」→ 倾性、「磁化率」→ 词化率／词画率、「各向異性／同性」→ 各项异性／各项同性／各相同性、「純量函數」→ 纯数函数、「反磁」→ 反词、「順磁」→ 顺词、「反電」→ 反变、「外加磁場」→ BY／外加词上、「張量」→ 张亮、「不在話下」→ 不在画像／不在画下、「$\mu$」→ mul、「磁導率」→ 词道率／词导律／磁导律、「$\mu_0$」→ muling、「$\mu_r$」→ mul2／μ2、「二階」→ 二节、「量綱」→ 量刚／两刚、「比值」→ 笔值、「$1 + \chi_M$」→ E加KiM、「界面」→ 介面。整集無靜音幻覺字幕。

> 接上一集引入的磁輔助場 $\vec{H}$，介紹描述介質磁性的三個宏觀參數。**磁化率** $\chi_M$：$\vec{M} = \chi_M\vec{H}$（對照電的極化率 $\chi_e$）。非線性 ⇒ $\chi_M$ 是 $\vec{H}$（從而 $\vec{B}_{\text{total}}$）的函數；非均勻 ⇒ 是 $x, y, z$ 的函數；各向異性 ⇒ 是二階張量（三階方陣），$\vec{M}$ 與 $\vec{H}$、$\vec{B}_{\text{total}}$ 方向可能不一致——「這種材料才有意思」。各向同性時以 $\chi_M$ 的正負區分**順磁**、**反磁**。三種性質排列組合 $2^3 = 8$ 種，最複雜的是非線性＋非均勻＋各向異性。再定義**磁導率** $\mu = \mu_0\left(1 + \chi_M\right)$（張量時 $1$ 推廣為單位二階張量；$\mu_0$ 是把真空當成最簡單介質的磁導率）與**相對磁導率** $\mu_r = \mu/\mu_0$（真空為 1）。最重要的是第一個，「把握住 $\chi_M$，另外兩個不在話下」。最簡單的介質（線性、均勻、各向同性）內部：$\frac{\vec{B}_{\text{total}}}{\mu_0} : \vec{H} : \vec{M} = \left(1 + \chi_M\right) : 1 : \chi_M$；反磁時 $\vec{M}$ 與另兩者反平行；若內部處處無傳導電流，則 $\vec{J}_M = \vec{0}$，磁化電流只能跑到表面。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 磁化率 χ_M](#1-磁化率-χ_m)
- [2. 順磁與反磁：χ_M 的正負](#2-順磁與反磁χ_m-的正負)
- [3. 八種組合；複雜的材料才有用](#3-八種組合複雜的材料才有用)
- [4. 磁導率與相對磁導率](#4-磁導率與相對磁導率)
- [5. 最簡單介質的內部](#5-最簡單介質的內部)
- [6. 一頁速查表](#6-一頁速查表)
- [7. 與後續集數的連結](#7-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本（Griffiths 4th Ed.） |
|---|---|---|
| 磁化率、順磁反磁 | [▶ 00:00](https://youtu.be/h5JKJ3aoR-c?t=0) | Eq. (6.29)、Table 6.1（p. 285） |
| 八種組合 | [▶ 04:04](https://youtu.be/h5JKJ3aoR-c?t=244) | — |
| 磁導率、相對磁導率 | [▶ 05:38](https://youtu.be/h5JKJ3aoR-c?t=338) | Eqs. (6.30)–(6.32)（p. 285） |
| 最簡單介質內部 | [▶ 08:13](https://youtu.be/h5JKJ3aoR-c?t=493) | Eq. (6.33)（p. 286） |

---

## 1. 磁化率 χ_M

[▶ 00:00](https://youtu.be/h5JKJ3aoR-c?t=0)

接著上一個黑板（第 089 集引入 $\vec{H}$），介紹描述介質磁性的三個宏觀參數。先定義**磁化率**（magnetic susceptibility）$\chi_M$，下標 $M$ 代表磁化的傾向；當初講絕緣介質電性時的極化率是 $\chi_e$（$e$ 代表 electric）（[▶ 00:00](https://youtu.be/h5JKJ3aoR-c?t=0)）：

$$
\vec{M} = \chi_M\vec{H}
$$

再次強調，根據 $\vec{H}$ 的定義 $\vec{H} = \frac{\vec{B}}{\mu_0} - \vec{M}$，裡面的 $\vec{B}$ 是 **$\vec{B}_{\text{total}}$**（[▶ 01:00](https://youtu.be/h5JKJ3aoR-c?t=60)）。

介質可能簡單、可能複雜（[▶ 00:30](https://youtu.be/h5JKJ3aoR-c?t=30)–[▶ 02:33](https://youtu.be/h5JKJ3aoR-c?t=153)）：

| 性質 | 對 $\chi_M$ 的影響 |
|---|---|
| **非線性** | $\chi_M$ 是 $\vec{H}$ 的函數，從而是 $\vec{B}_{\text{total}}$ 的函數；線性則與 $\vec{H}$、$\vec{B}_{\text{total}}$ 無關 |
| **空間非均勻** | $\chi_M$ 是空間座標 $x, y, z$ 的函數；均勻則不是 |
| **各向異性** | $\chi_M$ 不是純數，是**二階張量**；在直角座標寫成分量是三階方陣 |

各向異性時，$\vec{M}$ 的方向和 $\vec{H}$ 的方向很可能不一致，從而 $\vec{M}$ 和 $\vec{B}_{\text{total}}$ 的方向也不一致——「這種材料才有意思」。各向同性時 $\chi_M$ 是純數；但如果是非線性或非均勻，它不是純數常數，而是純量函數。

> 以下**不是逐字稿內容**，是依張量定義推論的寫法：各向異性時 $M_i = \sum_{j}\left(\chi_M\right)_{ij}H_j$（$i, j = x, y, z$），即
> $$
> \begin{pmatrix}M_x\\ M_y\\ M_z\end{pmatrix} = \begin{pmatrix}\chi_{xx} & \chi_{xy} & \chi_{xz}\\ \chi_{yx} & \chi_{yy} & \chi_{yz}\\ \chi_{zx} & \chi_{zy} & \chi_{zz}\end{pmatrix}\begin{pmatrix}H_x\\ H_y\\ H_z\end{pmatrix}
> $$

【課本補充】Griffiths Eqs. (6.28)–(6.29)（p. 285）：為了和電的情形（Eq. 4.30）記號一致，「應該」寫成 $\vec{M} = \frac{1}{\mu_0}\chi_m\vec{B}$（課本標「incorrect!」），但慣例用 $\vec{H}$ 寫成 $\vec{M} = \chi_m\vec{H}$。$\chi_m$ 無因次，順磁為正、反磁為負，典型值約 $10^{-5}$。服從 Eq. (6.29) 的材料叫線性介質。

---

## 2. 順磁與反磁：χ_M 的正負

[▶ 02:33](https://youtu.be/h5JKJ3aoR-c?t=153)

由於有順磁和反磁（電的部分有順電——就是極化——但沒有反電，第 082 集），磁的部分比較複雜。對各向同性的情況：**順磁與反磁就從 $\chi_M$ 的正負來區分**（[▶ 02:33](https://youtu.be/h5JKJ3aoR-c?t=153)–[▶ 03:34](https://youtu.be/h5JKJ3aoR-c?t=214)）。

為什麼合理？$\chi_M$ 是 $\vec{M}$ 與 $\vec{H}$ 的比例常數，而 $\vec{H}$ 和外加磁場 $\vec{B}_{\text{外}}$ 有非常密切的關係（接下來細講）。反磁是加了外加磁場後，感應磁化出來的 $\vec{M}$ 和外加磁場反方向——所以比例常數是負的。

| | $\chi_M$ | $\vec{M}$ 相對外加磁場 |
|---|---|---|
| 順磁 | $> 0$ | 同向 |
| 反磁 | $< 0$ | 反向 |

【課本補充】Griffiths Table 6.1（p. 285）列出典型值：反磁如鉍 $-1.7\times10^{-4}$、金 $-3.4\times10^{-5}$、銅 $-9.7\times10^{-6}$、水 $-9.0\times10^{-6}$；順磁如氧氣 $1.7\times10^{-6}$、鋁 $2.2\times10^{-5}$、鉑 $2.7\times10^{-4}$、液態氧 $3.9\times10^{-3}$、釓 $4.8\times10^{-1}$。

---

## 3. 八種組合；複雜的材料才有用

[▶ 04:04](https://youtu.be/h5JKJ3aoR-c?t=244)

線性／非線性、均勻／非均勻、各向同性／各向異性，排列組合 $2^3 = 8$ 種（[▶ 04:04](https://youtu.be/h5JKJ3aoR-c?t=244)–[▶ 05:06](https://youtu.be/h5JKJ3aoR-c?t=306)）。

- **最複雜**：非線性＋非均勻＋各向異性。$\chi_M$ 是二階張量，在某個直角座標系有九個分量排成三階方陣，而且每個元素本身既跟 $\vec{H}$ 有關、又跟 $x, y, z$ 有關。數學形式最複雜。

【口頭】「但是我說過了，這種材料才有意思，我們才能夠把它拿來製作一些東西替人類服務。越是簡單的材料，數學越簡單，越沒有替人類服務的價值。」只要不是各向同性，$\vec{B}_{\text{total}}$ 和 $\vec{M}$ 的方向就會不一致（[▶ 04:35](https://youtu.be/h5JKJ3aoR-c?t=275)、[▶ 05:06](https://youtu.be/h5JKJ3aoR-c?t=306)）。

---

## 4. 磁導率與相對磁導率

[▶ 05:38](https://youtu.be/h5JKJ3aoR-c?t=338)

三個參數中 $\chi_M$ 最重要，「把握住它，接下來兩個不在話下」（[▶ 05:06](https://youtu.be/h5JKJ3aoR-c?t=306)、[▶ 05:38](https://youtu.be/h5JKJ3aoR-c?t=338)）。很簡單的推導：

$$
\vec{B}_{\text{total}} = \mu_0\left(\vec{H} + \vec{M}\right) = \mu_0\left(1 + \chi_M\right)\vec{H} \equiv \mu\vec{H}
$$

**磁導率**（permeability）（[▶ 06:38](https://youtu.be/h5JKJ3aoR-c?t=398)）：

$$
\mu \equiv \mu_0\left(1 + \chi_M\right)
$$

如果 $\chi_M$ 是二階張量，這裡的 $1$ 要推廣為**單位二階張量**：在任何直角座標系中，它的分量寫成三階方陣一定是三階單位方陣（[▶ 05:38](https://youtu.be/h5JKJ3aoR-c?t=338)、[▶ 06:08](https://youtu.be/h5JKJ3aoR-c?t=368)）：$\mu = \mu_0\left(\mathbb{1} + \chi_M\right)$。

**什麼是 $\mu_0$**（[▶ 06:38](https://youtu.be/h5JKJ3aoR-c?t=398)、[▶ 07:11](https://youtu.be/h5JKJ3aoR-c?t=431)）：把真空也看成一種介質。古典物理裡真空是什麼都沒有的純空間，是最簡單的介質；$\mu_0$ 就是**真空的磁導率**。

**相對磁導率**（relative permeability）（[▶ 07:11](https://youtu.be/h5JKJ3aoR-c?t=431)–[▶ 08:13](https://youtu.be/h5JKJ3aoR-c?t=493)）：下標 $r$ 是 relative 的字首。

$$
\mu_r \equiv \frac{\mu}{\mu_0} = 1 + \chi_M\qquad\left(\text{張量時 } \mu_r = \mathbb{1} + \chi_M\right)
$$

相對於誰？相對於真空。真空相對於它自己，$\mu_r = 1$。$\chi_M$ 複雜，$\mu$、$\mu_r$ 跟著複雜；$\chi_M$ 簡單，它們也跟著簡單。

【課本補充】Griffiths Eqs. (6.30)–(6.32)（p. 285）：線性介質 $\vec{B} = \mu_0\left(1 + \chi_m\right)\vec{H} = \mu\vec{H}$，$\mu \equiv \mu_0\left(1 + \chi_m\right)$；真空沒有物質可磁化，$\chi_m = 0$，磁導率就是 $\mu_0$，所以叫自由空間的磁導率。

---

## 5. 最簡單介質的內部

[▶ 08:13](https://youtu.be/h5JKJ3aoR-c?t=493)

另一個極端，**最簡單的介質**：線性、空間均勻、空間各向同性。$\chi_M$、$\mu$、$\mu_r$ 都是純數常數，「簡單得不得了」（[▶ 08:13](https://youtu.be/h5JKJ3aoR-c?t=493)、[▶ 08:43](https://youtu.be/h5JKJ3aoR-c?t=523)）。

在這種介質的**內部**（用詞非常小心，因為接下來有機會講表面、界面上的事情），三個量成比例（[▶ 09:13](https://youtu.be/h5JKJ3aoR-c?t=553)–[▶ 10:14](https://youtu.be/h5JKJ3aoR-c?t=614)）：

$$
\frac{\vec{B}_{\text{total}}}{\mu_0} : \vec{H} : \vec{M} = \left(1 + \chi_M\right) : 1 : \chi_M
$$

- 為什麼故意把 $\vec{B}_{\text{total}}$ 除以 $\mu_0$？讓三個量的**量綱相同**：$\frac{\vec{B}_{\text{total}}}{\mu_0}$ 取旋度是 $\vec{J}_{\text{total}}$，$\vec{H}$ 取旋度是 $\vec{J}_f$，$\vec{M}$ 取旋度是 $\vec{J}_M$，量綱相同；這樣比例常數和單位的選取無關。
- 方向相同的意思可能是正平行、也可能是反平行（[▶ 10:14](https://youtu.be/h5JKJ3aoR-c?t=614)、[▶ 10:45](https://youtu.be/h5JKJ3aoR-c?t=645)）：反磁時 $\chi_M < 0$，但反磁效應很微弱，$\chi_M$ 是絕對值很小的負值，$1 + \chi_M$ 仍然是正的。所以反磁時 **$\vec{M}$ 和另兩者反平行**。

**萬一內部處處無傳導電流**（[▶ 10:45](https://youtu.be/h5JKJ3aoR-c?t=645)–[▶ 11:47](https://youtu.be/h5JKJ3aoR-c?t=707)）：「我不曉得為什麼會這樣子，但萬一是這個樣子的話」，$\vec{J}_f = \vec{0}$，則內部 $\vec{J}_M = \vec{0}$。被磁化了一定有磁化電流，跑到哪裡去了？**只能跑到表面**，就是 $\vec{K}_M$。

> 以下**不是逐字稿內容**，是依上面的比例關係推論的：取旋度（$\chi_M$ 為常數可以提出），$\vec{J}_{\text{total}} : \vec{J}_f : \vec{J}_M = \left(1 + \chi_M\right) : 1 : \chi_M$，特別是 $\vec{J}_M = \nabla\times\left(\chi_M\vec{H}\right) = \chi_M\vec{J}_f$。所以 $\vec{J}_f = \vec{0}$ 就推出 $\vec{J}_M = \vec{0}$。

【課本補充】Griffiths Eq. (6.33)（p. 286）：均勻線性材料中 $\vec{J}_b = \nabla\times\vec{M} = \nabla\times\left(\chi_m\vec{H}\right) = \chi_m\vec{J}_f$；除非真的有自由電流流過材料，所有束縛電流都在表面。（課本的 $\vec{J}_b$ 就是老師的 $\vec{J}_M$。）

「主要把握第一個，介質的磁化率；把握住 $\chi_M$，另外兩個不在話下。這節課講到這裡。」（[▶ 11:47](https://youtu.be/h5JKJ3aoR-c?t=707)）

---

## 6. 一頁速查表

| 項目 | 結果 | 關鍵一步 |
|---|---|---|
| 磁化率 | $\vec{M} = \chi_M\vec{H}$ | $\vec{H} = \vec{B}_{\text{total}}/\mu_0 - \vec{M}$ |
| 複雜度 | 非線性：$\chi_M\left(\vec{H}\right)$；非均勻：$\chi_M\left(x, y, z\right)$；各向異性：二階張量 | $2^3 = 8$ 種組合 |
| 順磁／反磁 | $\chi_M > 0$ ／ $\chi_M < 0$（各向同性） | $\vec{M}$ 與外加場同向／反向 |
| 磁導率 | $\mu = \mu_0\left(1 + \chi_M\right)$，$\vec{B}_{\text{total}} = \mu\vec{H}$ | 張量時 $1 \to$ 單位二階張量 |
| 相對磁導率 | $\mu_r = \mu/\mu_0 = 1 + \chi_M$，真空 $= 1$ | 相對於真空 |
| 最簡單介質內部 | $\frac{\vec{B}_{\text{total}}}{\mu_0} : \vec{H} : \vec{M} = \left(1 + \chi_M\right) : 1 : \chi_M$ | 除以 $\mu_0$ 使量綱相同 |
| 無傳導電流 | $\vec{J}_M = \vec{0}$，磁化電流只在表面 | $\vec{J}_M = \chi_M\vec{J}_f$ |

---

## 7. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 最一般的靜磁學方程 | 第 091 集 |
| 介質中界面上的連接條件 | 第 092 集 |
| 均勻磁化球、例題 | 第 093 集起 |

---

## 附：本集一句話總結

> **描述介質磁性的三個宏觀參數是磁化率 $\vec{M} = \chi_M\vec{H}$（正為順磁、負為反磁，複雜介質中可為依 $\vec{H}$ 與位置變化的二階張量）、磁導率 $\mu = \mu_0\left(1 + \chi_M\right)$ 與相對磁導率 $\mu_r = 1 + \chi_M$；最簡單介質內部 $\frac{\vec{B}}{\mu_0} : \vec{H} : \vec{M} = \left(1 + \chi_M\right) : 1 : \chi_M$，無傳導電流時磁化電流只在表面。**

---

## ⚠️ 待確認清單

（本集無待確認項。講者姓名見第 001 集。）

---

*筆記依據中興大學物理系「電磁學（二）」13-2（後半）錄影逐字稿（whisper large-v3-turbo，12:20）與課本 Griffiths Introduction to Electrodynamics 4th Ed. §6.4.1 整理。*
