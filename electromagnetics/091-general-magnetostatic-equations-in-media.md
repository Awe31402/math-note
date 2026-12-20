---
course: 電磁學（二）（中興大學物理系）
episode: 91
lecture: 電磁學（二）13-3(前半) 最一般的靜磁學方程
date: 2021-05-27（YouTube 上傳日）
video: https://youtu.be/8gOFQghWlHU
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §6.3.1–§6.3.2（pp. 279–284）、§6.4.1（p. 285）
---

# 第 91 集 · 電磁學（二）13-3(前半)：最一般的靜磁學方程式（老天爺觀點 vs. 人類觀點、任意介質與真空普適性）[▶ 影片](https://youtu.be/8gOFQghWlHU)

← 上一集：[090（描述磁性的宏觀參數）](090-macroscopic-magnetic-parameters.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[092（界面上的連接條件）](092-magnetic-boundary-conditions-in-media.md) →

> **課程**：電磁學（二）（Electromagnetism II），國立中興大學物理學系 — 第 91 集
> **講者**：中興大學物理系教授（依第 52 集 `28:20` 與第 65 集 `55:00` 字幕推定為林立教授，待確認，見第 1 集）
> **來源**：YouTube 錄影逐字稿（09:11，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §6.3–§6.4（SI 單位制）

---

## 本集概要

1. **「最一般」靜磁學方程式的定義**：在靜場前提下，同時適用於真空背景與**任意介質**（無論線性／非線性、均勻／非均勻、各向同性／各向異性）的微分方程組。
2. **兩種等價表述（老天爺觀點 vs. 人類觀點）**：
   - **老天爺的觀點**（不區分傳導與磁化電流）：$\nabla\cdot\vec{B} = 0$、$\nabla\times\vec{B} = \mu_0\vec{J}_{\mathrm{total}}$；
   - **人類的觀點**（實務拆解 $\vec{J}_{\mathrm{total}} = \vec{J}_f + \vec{J}_M$ 並引入磁輔助場 $\vec{H} \equiv \frac{1}{\mu_0}\vec{B} - \vec{M}$）：$\nabla\times\vec{H} = \vec{J}_f$ 配 $\nabla\cdot\vec{B} = 0$（或等價寫成 $\nabla\cdot\vec{H} = -\nabla\cdot\vec{M}$，通常維持 $\nabla\cdot\vec{B} = 0$）。
3. **普適性檢驗（含任意介質與真空特例）**：推導過程完全未假設介質為線性、均勻或各向同性，故適用於**所有介質**；且將真空視為最特殊最簡單的介質（$\chi_m = 0$、$\mu = \mu_0$、$\mu_r = 1$、$\vec{M} = \vec{0}$、$\vec{J}_M = \vec{0}$、$\vec{B} = \mu_0\vec{H}$、$\nabla\cdot\vec{H} = 0$），該方程組亦完美退化適用於真空背景。

---

## 1. 最一般靜磁學方程式的兩種表述

[▶ 00:00](https://youtu.be/8gOFQghWlHU?t=0) 對應第四章第 57 集「最一般的靜電學方程」，在靜場限制下，最一般的靜磁學微分方程組有兩種等價寫法：

| 觀點 | 靜磁學方程組（微分形式） | 物理立場與特點 |
| :--- | :--- | :--- |
| **老天爺的觀點** | $\nabla\cdot\vec{B} = 0$，$\nabla\times\vec{B} = \mu_0\vec{J}_{\mathrm{total}}$ | 電荷／電流不分傳導或磁化，$\vec{B} = \vec{B}_{\mathrm{total}} = \vec{B}_{\text{外}} + \vec{B}_M$（註：$\nabla\cdot\vec{B} = 0$ 在時變場亦成立） |
| **人類的觀點** | $\nabla\times\vec{H} = \vec{J}_f$，$\nabla\cdot\vec{B} = 0$（或 $\nabla\cdot\vec{H} = -\nabla\cdot\vec{M}$） | 依操作便利將 $\vec{J}_{\mathrm{total}} = \vec{J}_f + \vec{J}_M$（$\vec{J}_M = \nabla\times\vec{M}$）改寫，使右側僅留可控傳導電流 $\vec{J}_f$；第二式通常直接沿用 $\nabla\cdot\vec{B} = 0$ |

---

## 2. 普適性檢驗：任意介質與真空特例

[▶ 03:40](https://youtu.be/8gOFQghWlHU?t=220) 為何人類觀點的方程組（$\nabla\times\vec{H} = \vec{J}_f$、$\nabla\cdot\vec{B} = 0$）也具備「最一般」的地位？

1. **適用於所有介質（不限最簡單介質）**：
   檢視由 $\nabla\times\vec{B} = \mu_0\vec{J}_{\mathrm{total}}$ 轉換為 $\nabla\times\vec{H} = \vec{J}_f$ 的每一步：僅用到 $\vec{J}_{\mathrm{total}} = \vec{J}_f + \vec{J}_M$、$\vec{J}_M = \nabla\times\vec{M}$ 與定義 $\vec{H} \equiv \frac{1}{\mu_0}\vec{B} - \vec{M}$，**完全未依賴**介質是否線性、均勻或各向同性！因此對任意介質（包含非線性、非均勻、各向異性，乃至鐵磁體）皆嚴格成立。
2. **適用於真空背景（最簡單之特例介質）** [▶ 05:15](https://youtu.be/8gOFQghWlHU?t=315)：
   將真空視為任意介質中最簡單的特例，其巨觀磁性參數與物理特性為：
   $$\chi_m = 0, \qquad \mu = \mu_0, \qquad \mu_r = 1$$
   真空不會被磁化（亦不會被極化），故處處 $\vec{M} = \vec{0}$、$\vec{J}_M = \vec{0}$、$\vec{J}_{\mathrm{total}} = \vec{J}_f$、$\vec{B} = \mu_0\vec{H}$、且 $\nabla\cdot\vec{H} = 0$。代入人類觀點方程組完全無縫還原真空靜磁學方程式！

（接續之介質交界面連接條件將於 [第 92 集（13-3 後半）](092-magnetic-boundary-conditions-in-media.md) 講解。）

---

## 本集重點小結

| 主題 | 核心公式 / 結論 | 關鍵要點 |
| :--- | :--- | :--- |
| 最一般靜磁方程（老天爺） | $\nabla\cdot\vec{B} = 0$，$\nabla\times\vec{B} = \mu_0\vec{J}_{\mathrm{total}}$ | 不分電流來源；$\nabla\cdot\vec{B} = 0$ 對時變場亦成立 |
| 最一般靜磁方程（人類） | $\nabla\times\vec{H} = \vec{J}_f$，$\nabla\cdot\vec{B} = 0$ | 推導未假設線性／均勻／各向同性，適用任意介質與真空（$\chi_m = 0, \mu_r = 1$） |
