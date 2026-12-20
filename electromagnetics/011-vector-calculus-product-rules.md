---
course: 電磁學（一）（中興大學物理系）
episode: 11
lecture: 電磁學（一）4-2 數學工具（純量場向量場的偏微分公式）
date: 2020-09-29（YouTube 上傳日）
video: https://youtu.be/uLaKsuIGCeE
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §1.2.6–1.2.7（課本 pp. 20–24；PDF pp. 39–43）
---

# 第 11 集 · 電磁學（一）4-2：向量微分恆等式與 $\nabla$ 算符雙重身分推導法 [▶ 影片](https://youtu.be/uLaKsuIGCeE)

← 上一集：[010（散度旋度定理）](010-divergence-and-curl-theorems.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[012（偏微分公式續和 Delta 函數）](012-product-rule-8-and-delta-function.md) →

> **課程**：電磁學（一）（Electromagnetism I），國立中興大學物理學系 — 第 11 集
> **講者**：中興大學物理系教授（姓名見第 1 集待確認）
> **來源**：YouTube 錄影逐字稿（54:46，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §1.2.6–1.2.7（課本 pp. 20–24；PDF pp. 39–43）
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「恆等式」常聽成「橫等式／橫梗式」，「旋度」聽成「旋渡」，「偏微」聽成「篇圍／片維／偏尾」，「倒三角算符」聽成「高三角／道三角算幅」，「外積」聽成「Y 基／外機／換機」，「線性算子」聽成「線性算數／線性偽微分算」，「直角座標系」聽成「學校做標誌／執照作標信／寫角做標系」，「Laplace 算符」聽成「大 plus 算」，「迷信課本」聽成「明信課本」。板書安靜書寫空檔（`08:02–10:32`、`21:50–22:50`、`29:00`、`34:13–34:43`、`42:46–44:16`、`48:36–49:36`、`50:36`）出現的字幕組字樣與廣告詞為 whisper 靜音幻覺，正文一律略過。

> 這一集系統推導電磁學最常用的十個純量場與向量場偏微分恆等式（前兩個已在第 10 集結尾快速帶過，第 8 個留待第 12 集）：前半段在直角座標系中俐落證出第 **3–6** 條（$\nabla\times\left(\nabla f\right)=\vec{0}$、$\nabla\cdot\left(\nabla\times\vec{A}\right)=0$、$\nabla\cdot\left(f\vec{A}\right)$、$\nabla\times\left(f\vec{A}\right)$）；中段深入剖析 **$\nabla$ 算符的雙重身分**（向量場特性＋向右偏微算子特性），建立「分拆下標 $\nabla_A, \nabla_B$＋不動者置左、被微者置右」的**合法捷徑推導法**；後半段以此一舉證出第 **7、9、10** 條（含**向量場 Laplacian $\nabla^2\vec{A}$ 僅能於直角座標拆成三分量**的警告），並在結尾拋出第 10 條的「第二等價式」作為中秋節思考題。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 直角座標直接推導：恆等式 (3)–(6)](#1-直角座標直接推導恆等式-36)
  - [1.1 (3) 梯度的旋度恆為零：$\nabla \times \left(\nabla f\right) = \vec{0}$](#11-3-梯度的旋度恆為零nabla-times-leftnabla-fright--vec0)
  - [1.2 (4) 旋度的散度恆為零：$\nabla \cdot \left(\nabla \times \vec{A}\right) = 0$](#12-4-旋度的散度恆為零nabla-cdot-leftnabla-times-vecaright--0)
  - [1.3 (5) 純量乘向量之散度：$\nabla \cdot \left(f\vec{A}\right)$](#13-5-純量乘向量之散度nabla-cdot-leftfvecaright)
  - [1.4 (6) 純量乘向量之旋度：$\nabla \times \left(f\vec{A}\right)$](#14-6-純量乘向量之旋度nabla-times-leftfvecaright)
- [2. 核心方法論：$\nabla$ 算符的雙重身分與下標捷徑法](#2-核心方法論nabla-算符的雙重身分與下標捷徑法)
  - [2.1 兩重身分與不可交換陷阱](#21-兩重身分與不可交換陷阱)
  - [2.2 乘積下標分拆規則（$\nabla_A, \nabla_B$）](#22-乘積下標分拆規則nabla_a-nabla_b)
- [3. 恆等式 (7)：$\nabla \times \left(\nabla \times \vec{A}\right)$ 與向量場的 Laplacian](#3-恆等式-7nabla-times-leftnabla-times-vecaright-與向量場的-laplacian)
  - [3.1 以 BAC-CAB 捷徑推導 (7)](#31-以-bac-cab-捷徑推導-7)
  - [3.2 向量場的 Laplacian $\nabla^2\vec{A}$（限直角座標分量式！）](#32-向量場的-laplacian-nabla2veca限直角座標分量式)
- [4. 恆等式 (9)：叉積的旋度 $\nabla \times \left(\vec{A} \times \vec{B}\right)$](#4-恆等式-9叉積的旋度-nabla-times-leftveca-times-vecbright)
- [5. 恆等式 (10)：叉積的散度 $\nabla \cdot \left(\vec{A} \times \vec{B}\right)$ 與中秋節思考題](#5-恆等式-10叉積的散度-nabla-cdot-leftveca-times-vecbright-與中秋節思考題)
- [6. 一頁速查表](#6-一頁速查表)
- [7. 與後續集數的連結](#7-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本（Griffiths 4th Ed.） |
|---|---|---|
| 恆等式 (3)–(4)：$\nabla\times\left(\nabla f\right)=\vec{0}$ 與 $\nabla\cdot\left(\nabla\times\vec{A}\right)=0$ | [▶ 00:00](https://youtu.be/uLaKsuIGCeE?t=0) | §1.2.7 Eqs. 1.44–1.46（pp. 22–23） |
| 恆等式 (5)–(6)：$\nabla\cdot\left(f\vec{A}\right)$ 與 $\nabla\times\left(f\vec{A}\right)$ | [▶ 02:10](https://youtu.be/uLaKsuIGCeE?t=130) | §1.2.6 (iii), (v)（p. 21） |
| $\nabla$ 算符的雙重身分、不可交換性與下標分拆法 | [▶ 11:02](https://youtu.be/uLaKsuIGCeE?t=662) | §1.2.3, §1.2.6（pp. 16, 20–21） |
| 恆等式 (7)：$\nabla\times\left(\nabla\times\vec{A}\right)$ 與向量場 $\nabla^2\vec{A}$ | [▶ 23:20](https://youtu.be/uLaKsuIGCeE?t=1400) | §1.2.7 Eq. 1.47（pp. 23–24） |
| 恆等式 (9)：$\nabla\times\left(\vec{A}\times\vec{B}\right)$（(8) 留待第 12 集） | [▶ 35:13](https://youtu.be/uLaKsuIGCeE?t=2113) | §1.2.6 (vi)（p. 21） |
| 恆等式 (10)：$\nabla\cdot\left(\vec{A}\times\vec{B}\right)$ 與第二等價表達式挑戰題 | [▶ 44:46](https://youtu.be/uLaKsuIGCeE?t=2686) | §1.2.6 (iv)（p. 21） |

---

## 1. 直角座標直接推導：恆等式 (3)–(6)

[▶ 00:00](https://youtu.be/uLaKsuIGCeE?t=0)

老師規劃證明十條常用偏微分恆等式：前兩條最簡單（已在第 10 集結尾於直角座標中三兩下完成），(3)–(6) 直接在直角座標中規規矩矩推導，(7)–(10) 則使用「投機取巧但完全正確」的 $\nabla$ 算符雙重身分捷徑法。

### 1.1 (3) 梯度的旋度恆為零：$\nabla \times \left(\nabla f\right) = \vec{0}$

[▶ 00:00](https://youtu.be/uLaKsuIGCeE?t=0)

- **觀念強調**：等號右邊的 $\vec{0}$ 是**零向量場**（觀念上應帶箭頭）。
- **直角座標證明**：將 $\nabla f = \left(\dfrac{\partial f}{\partial x}, \dfrac{\partial f}{\partial y}, \dfrac{\partial f}{\partial z}\right)$ 代入旋度行列式，看 $x$ 分量：
  $$
  \left[\nabla \times \left(\nabla f\right)\right]_x = \frac{\partial}{\partial y}\left(\frac{\partial f}{\partial z}\right) - \frac{\partial}{\partial z}\left(\frac{\partial f}{\partial y}\right) = \frac{\partial^2 f}{\partial y\,\partial z} - \frac{\partial^2 f}{\partial z\,\partial y} = 0
  $$
- **前提**：假設物理中遇到的函數皆為**行為良好（well-behaved）的函數**，二階混合偏微分的順序可以互換，故 $x$ 分量相消為 $0$；$y, z$ 分量同理皆為 $0$，得 $\nabla\times\left(\nabla f\right) = \vec{0}$。$\square$

### 1.2 (4) 旋度的散度恆為零：$\nabla \cdot \left(\nabla \times \vec{A}\right) = 0$

[▶ 01:06](https://youtu.be/uLaKsuIGCeE?t=66)

- **觀念強調**：等號右邊的 $0$ 是**零純量場**。
- **直角座標證明**：展開 $\nabla\cdot\left(\nabla\times\vec{A}\right) = \dfrac{\partial}{\partial x}\left(\nabla\times\vec{A}\right)_x + \dfrac{\partial}{\partial y}\left(\nabla\times\vec{A}\right)_y + \dfrac{\partial}{\partial z}\left(\nabla\times\vec{A}\right)_z$：
  $$
  \begin{aligned}
  \nabla \cdot \left(\nabla \times \vec{A}\right)
  &= \frac{\partial}{\partial x}\left(\frac{\partial A_z}{\partial y} - \frac{\partial A_y}{\partial z}\right) + \frac{\partial}{\partial y}\left(\frac{\partial A_x}{\partial z} - \frac{\partial A_z}{\partial x}\right) + \frac{\partial}{\partial z}\left(\frac{\partial A_y}{\partial x} - \frac{\partial A_x}{\partial y}\right) \\
  &= \left(\frac{\partial^2 A_z}{\partial x\,\partial y} - \frac{\partial^2 A_z}{\partial y\,\partial x}\right) + \left(\frac{\partial^2 A_x}{\partial y\,\partial z} - \frac{\partial^2 A_x}{\partial z\,\partial y}\right) + \left(\frac{\partial^2 A_y}{\partial z\,\partial x} - \frac{\partial^2 A_y}{\partial x\,\partial z}\right) = 0
  \end{aligned}
  $$
  同樣假設 $\vec{A}$ 各分量行為良好、混合偏微順序可交換，六項兩兩相消為 $0$。$\square$

### 1.3 (5) 純量乘向量之散度：$\nabla \cdot \left(f\vec{A}\right)$

[▶ 02:10](https://youtu.be/uLaKsuIGCeE?t=130)

$$
\nabla \cdot \left(f\vec{A}\right) = \left(\nabla f\right)\cdot\vec{A} + f\left(\nabla\cdot\vec{A}\right)
$$

- **直角座標證明**：乘積 $f\vec{A}$ 的三分量為 $\left(f A_x,\ f A_y,\ f A_z\right)$，套散度公式並用偏微分乘積律拆成 6 項：
  $$
  \begin{aligned}
  \nabla \cdot \left(f\vec{A}\right)
  &= \frac{\partial\left(f A_x\right)}{\partial x} + \frac{\partial\left(f A_y\right)}{\partial y} + \frac{\partial\left(f A_z\right)}{\partial z} \\
  &= \left(\frac{\partial f}{\partial x}A_x + \frac{\partial f}{\partial y}A_y + \frac{\partial f}{\partial z}A_z\right) + f\left(\frac{\partial A_x}{\partial x} + \frac{\partial A_y}{\partial y} + \frac{\partial A_z}{\partial z}\right) \\
  &= \left(\nabla f\right)\cdot\vec{A} + f\left(\nabla\cdot\vec{A}\right) \qquad \square
  \end{aligned}
  $$

### 1.4 (6) 純量乘向量之旋度：$\nabla \times \left(f\vec{A}\right)$

[▶ 04:18](https://youtu.be/uLaKsuIGCeE?t=258)

$$
\nabla \times \left(f\vec{A}\right) = f\left(\nabla\times\vec{A}\right) + \left(\nabla f\right)\times\vec{A} = f\left(\nabla\times\vec{A}\right) - \vec{A}\times\left(\nabla f\right)
$$

- **直角座標證明（以 $x$ 分量為例，$y, z$ 分量同理）**：
  $$
  \begin{aligned}
  \left[\nabla \times \left(f\vec{A}\right)\right]_x
  &= \frac{\partial\left(f A_z\right)}{\partial y} - \frac{\partial\left(f A_y\right)}{\partial z} \\
  &= \left(f\frac{\partial A_z}{\partial y} + \frac{\partial f}{\partial y}A_z\right) - \left(f\frac{\partial A_y}{\partial z} + \frac{\partial f}{\partial z}A_y\right) \\
  &= f\left(\frac{\partial A_z}{\partial y} - \frac{\partial A_y}{\partial z}\right) + \left(\frac{\partial f}{\partial y}A_z - \frac{\partial f}{\partial z}A_y\right) \\
  &= f\left(\nabla\times\vec{A}\right)_x + \left[\left(\nabla f\right)\times\vec{A}\right]_x
  \end{aligned}
  $$
- **【口頭】寫法小技巧**（[▶ 06:55](https://youtu.be/uLaKsuIGCeE?t=415)）：若怕把 $\left(\nabla f\right)\times\vec{A}$ 的括號漏掉引起「$\nabla$ 是否也作用到 $\vec{A}$」的誤會，可利用外積反交換律改寫成 $-\vec{A}\times\left(\nabla f\right)$（這也是 Griffiths §1.2.6 (v) 的標準寫法）。

---

## 2. 核心方法論：$\nabla$ 算符的雙重身分與下標捷徑法

[▶ 11:02](https://youtu.be/uLaKsuIGCeE?t=662)

為了不靠繁瑣的直角座標展開硬算 (7)–(10)，必須徹底看清 $\nabla$ 算符（在直角座標下為 $\vec{e}_x\frac{\partial}{\partial x} + \vec{e}_y\frac{\partial}{\partial y} + \vec{e}_z\frac{\partial}{\partial z}$）的**雙重身分**：

### 2.1 兩重身分與不可交換陷阱

1. **第一重身分（向量場）**：在內積、外積、三重積等向量代數規則上，表現得與普通向量場 $\vec{C}$ 完全相同。
2. **第二重身分（一次線性偏微分算子，向右作用）**：它的三個分量不是單純的函數，而是會**向右對後面的場取一次偏微分**的算子。

**第二重身分造成的重大陷阱（對比普通向量場 $\vec{C}$）**（[▶ 13:10](https://youtu.be/uLaKsuIGCeE?t=790)）：
- 普通向量場滿足 $\vec{C}\cdot\vec{A} = \vec{A}\cdot\vec{C}$，但對 $\nabla$ 算符：
  $$
  \nabla \cdot \vec{A} \neq \vec{A} \cdot \nabla
  $$
  - $\nabla\cdot\vec{A}$ 是 $\nabla$ 作用在 $\vec{A}$ 上所得的純量場（散度）；
  - $\vec{A}\cdot\nabla = A_x\dfrac{\partial}{\partial x} + A_y\dfrac{\partial}{\partial y} + A_z\dfrac{\partial}{\partial z}$ 則是一個**純量微分算符**，並未對 $\vec{A}$ 微分，而是等著向右作用在最終放於其右側的「虛擬對象」身上！
- 同理，普通向量場滿足 $\vec{C}\times\vec{A} = -\vec{A}\times\vec{C}$，但對 $\nabla$ 算符：
  $$
  \nabla \times \vec{A} \neq -\vec{A} \times \nabla
  $$
  （後者同樣沒有對 $\vec{A}$ 偏微，而是等著向右作用！）
- 同理，對乘積結構亦有 $\nabla\left(\vec{A}\cdot\vec{B}\right) \neq \left(\vec{A}\cdot\vec{B}\right)\nabla$（[▶ 19:56](https://youtu.be/uLaKsuIGCeE?t=1196)）。

### 2.2 乘積下標分拆規則（$\nabla_A, \nabla_B$）

[▶ 17:22](https://youtu.be/uLaKsuIGCeE?t=1042)

因為偏微分遵守乘積律 $\frac{\partial\left(f A\right)}{\partial x} = \frac{\partial f}{\partial x}A + f\frac{\partial A}{\partial x}$，當 $\nabla$ 作用在兩個場（純量或向量皆可）的乘積結構上時，必拆成兩項：

$$
\nabla\left(AB\right) = \nabla_A\left(AB\right) + \nabla_B\left(AB\right)
$$

- **右下角標的意義**：$\nabla_A$ 提醒自己「這一項的偏微**只作用在 $A$ 身上**（視 $B$ 為常數）」；$\nabla_B$ 提醒自己「這一項的偏微**只作用在 $B$ 身上**（視 $A$ 為常數）」。
- **合法捷徑法的操作步驟**：
  1. 先將 $\nabla$ 分拆成 $\nabla_A + \nabla_B$；
  2. 針對每一項，套用普通向量場 $\vec{C}$ 的向量代數恆等式（如 BAC-CAB 或純量三重積）；
  3. 調整乘積順序，務必讓**不被偏微的場擺在 $\nabla$ 左邊、被偏微的場擺在 $\nabla$ 右邊**；
  4. 確認無誤後即可安全移除角標，還原為標準向量微分恆等式！

---

## 3. 恆等式 (7)：$\nabla \times \left(\nabla \times \vec{A}\right)$ 與向量場的 Laplacian

[▶ 23:20](https://youtu.be/uLaKsuIGCeE?t=1400)

### 3.1 以 BAC-CAB 捷徑推導 (7)

對照第 2 集證明的向量三重積（BAC-CAB）恆等式：
$$
\vec{C} \times \left(\vec{C} \times \vec{A}\right) = \vec{C}\left(\vec{C}\cdot\vec{A}\right) - \left(\vec{C}\cdot\vec{C}\right)\vec{A}
$$
- 若 $\vec{C}$ 是普通向量場，右邊每一項裡的順序（如把 $\left(\vec{C}\cdot\vec{A}\right)$ 擺左或擺右、把 $\vec{A}$ 寫在 $\left(\vec{C}\cdot\vec{C}\right)$ 左邊）都可以隨便調換。
- 但當兩個 $\vec{C}$ 換成兩個 $\nabla$ 算符時，原式 $\nabla \times \left(\nabla \times \vec{A}\right)$ 中**兩個 $\nabla$ 一開始全都在 $\vec{A}$ 的左邊**（代表都要向右作用在 $\vec{A}$ 身上，且最右邊沒有別的東西）。
- 因此對照右邊時，**兩個 $\nabla$ 從頭到尾都必須維持在 $\vec{A}$ 的左邊**（不可寫成 $\left(\nabla\cdot\vec{A}\right)\nabla$ 或 $\vec{A}\nabla^2$！）：
  $$
  \nabla \times \left(\nabla \times \vec{A}\right) = \nabla\left(\nabla\cdot\vec{A}\right) - \left(\nabla\cdot\nabla\right)\vec{A} = \nabla\left(\nabla\cdot\vec{A}\right) - \nabla^2\vec{A}
  $$

### 3.2 向量場的 Laplacian $\nabla^2\vec{A}$（限直角座標分量式！）

[▶ 28:00](https://youtu.be/uLaKsuIGCeE?t=1680)

前面（第 9 集）只定義過 Laplacian 作用在**純量場** $\nabla^2 T$；這裡首次遇到 Laplacian 作用在**向量場** $\nabla^2\vec{A}$。

- **在直角座標系中**（[▶ 30:02](https://youtu.be/uLaKsuIGCeE?t=1802)）：
  展開 $\nabla^2\vec{A} = \left(\dfrac{\partial^2}{\partial x^2} + \dfrac{\partial^2}{\partial y^2} + \dfrac{\partial^2}{\partial z^2}\right)\left(A_x\vec{e}_x + A_y\vec{e}_y + A_z\vec{e}_z\right)$。
  以第一項 $\dfrac{\partial}{\partial x}\left(A_x\vec{e}_x\right)$ 為例，由乘積律：
  $$
  \frac{\partial}{\partial x}\left(A_x\vec{e}_x\right) = \frac{\partial A_x}{\partial x}\vec{e}_x + A_x\underbrace{\frac{\partial \vec{e}_x}{\partial x}}_{\vec{0}} = \frac{\partial A_x}{\partial x}\vec{e}_x
  $$
  因為**直角座標單位向量 $\vec{e}_x, \vec{e}_y, \vec{e}_z$ 是常向量，對所有座標的偏微皆為 $\vec{0}$**，再偏微一次亦然！因此 $\nabla^2$ 可直接穿過單位向量，各自作用在三個純量分量上：
  $$
  \nabla^2\vec{A} = \left(\nabla^2 A_x\right)\vec{e}_x + \left(\nabla^2 A_y\right)\vec{e}_y + \left(\nabla^2 A_z\right)\vec{e}_z \qquad \text{（僅限直角座標系！）}
  $$
- **重大警告**（[▶ 28:00](https://youtu.be/uLaKsuIGCeE?t=1680)）：上述「對三個分量分別取純量 Laplacian」的公式**只能在直角座標系使用**！在球座標、圓柱座標、橢圓／拋物／雙曲座標等一切曲線座標系中**完全不能用**（因為曲線座標單位向量的偏微分不為零！）。
  - 【課本補充】Griffiths §1.2.7（pp. 23–24）指出，在曲線座標系中正是反向利用恆等式 (7) 來定義向量場的 Laplacian：$\nabla^2\vec{A} \equiv \nabla\left(\nabla\cdot\vec{A}\right) - \nabla\times\left(\nabla\times\vec{A}\right)$。

---

## 4. 恆等式 (9)：叉積的旋度 $\nabla \times \left(\vec{A} \times \vec{B}\right)$

[▶ 35:13](https://youtu.be/uLaKsuIGCeE?t=2113)

（註：恆等式 (8) $\nabla\left(\vec{A}\cdot\vec{B}\right)$ 留待下節第 12 集推導。）

1. **對照普通向量場的 BAC-CAB 公式**：
   $$
   \vec{C} \times \left(\vec{A} \times \vec{B}\right) = \left(\vec{C}\cdot\vec{B}\right)\vec{A} - \left(\vec{C}\cdot\vec{A}\right)\vec{B}
   $$
2. **將 $\nabla$ 依第二重身分分拆為 $\nabla_A + \nabla_B$**（[▶ 36:38](https://youtu.be/uLaKsuIGCeE?t=2198)）：
   $$
   \nabla \times \left(\vec{A} \times \vec{B}\right) = \nabla_A \times \left(\vec{A} \times \vec{B}\right) + \nabla_B \times \left(\vec{A} \times \vec{B}\right)
   $$
3. **分別調整順序（不動者置左、被微者置右）**：
   - **第一項 $\nabla_A \times \left(\vec{A} \times \vec{B}\right)$**（只微 $\vec{A}$，故 $\vec{B}$ 擺在 $\nabla_A$ 左邊、$\vec{A}$ 擺在右邊，[▶ 38:12](https://youtu.be/uLaKsuIGCeE?t=2292)）：
     改寫 BAC-CAB 為 $\left(\vec{B}\cdot\vec{C}\right)\vec{A} - \vec{B}\left(\vec{C}\cdot\vec{A}\right)$，代換 $\vec{C} \to \nabla_A$ 得：
     $$
     \nabla_A \times \left(\vec{A} \times \vec{B}\right) = \left(\vec{B}\cdot\nabla_A\right)\vec{A} - \vec{B}\left(\nabla_A\cdot\vec{A}\right)
     $$
   - **第二項 $\nabla_B \times \left(\vec{A} \times \vec{B}\right)$**（只微 $\vec{B}$，故 $\vec{A}$ 擺在 $\nabla_B$ 左邊、$\vec{B}$ 擺在右邊，[▶ 39:44](https://youtu.be/uLaKsuIGCeE?t=2384)）：
     改寫 BAC-CAB 為 $\vec{A}\left(\vec{C}\cdot\vec{B}\right) - \left(\vec{A}\cdot\vec{C}\right)\vec{B}$，代換 $\vec{C} \to \nabla_B$ 得：
     $$
     \nabla_B \times \left(\vec{A} \times \vec{B}\right) = \vec{A}\left(\nabla_B\cdot\vec{B}\right) - \left(\vec{A}\cdot\nabla_B\right)\vec{B}
     $$
4. **合併並安全移除下標**（每項中不被微的向量都已在 $\nabla$ 左邊，移除角標毫無歧義，[▶ 41:15](https://youtu.be/uLaKsuIGCeE?t=2475)）：
   $$
   \nabla \times \left(\vec{A} \times \vec{B}\right) = \left(\vec{B}\cdot\nabla\right)\vec{A} - \vec{B}\left(\nabla\cdot\vec{A}\right) + \vec{A}\left(\nabla\cdot\vec{B}\right) - \left(\vec{A}\cdot\nabla\right)\vec{B}
   $$

---

## 5. 恆等式 (10)：叉積的散度 $\nabla \cdot \left(\vec{A} \times \vec{B}\right)$ 與中秋節思考題

[▶ 44:46](https://youtu.be/uLaKsuIGCeE?t=2686)

### 標準推導

1. **分拆為 $\nabla_A + \nabla_B$**：
   $$
   \nabla \cdot \left(\vec{A} \times \vec{B}\right) = \nabla_A \cdot \left(\vec{A} \times \vec{B}\right) + \nabla_B \cdot \left(\vec{A} \times \vec{B}\right)
   $$
2. **對照純量三重積 $\vec{C}\cdot\left(\vec{A}\times\vec{B}\right)$ 的循環不變與反對稱性**：
   - **第一項（只微 $\vec{A}$，需 $\vec{B}$ 在左、$\vec{A}$ 在右）**：利用循環排列 $\vec{C}\cdot\left(\vec{A}\times\vec{B}\right) = \vec{B}\cdot\left(\vec{C}\times\vec{A}\right)$，得 $\vec{B}\cdot\left(\nabla_A\times\vec{A}\right)$。
   - **第二項（只微 $\vec{B}$，需 $\vec{A}$ 在左、$\vec{B}$ 在右）**：先循環成 $\vec{A}\cdot\left(\vec{B}\times\vec{C}\right)$，再顛倒外積補負號成 $-\vec{A}\cdot\left(\vec{C}\times\vec{B}\right)$，得 $-\vec{A}\cdot\left(\nabla_B\times\vec{B}\right)$。
3. **合併並移除下標**（[▶ 47:24](https://youtu.be/uLaKsuIGCeE?t=2844)）：
   $$
   \nabla \cdot \left(\vec{A} \times \vec{B}\right) = \vec{B}\cdot\left(\nabla\times\vec{A}\right) - \vec{A}\cdot\left(\nabla\times\vec{B}\right)
   $$

### 課堂反問與中秋節挑戰題：「不要迷信課本！」

[▶ 50:06](https://youtu.be/uLaKsuIGCeE?t=3006)

老師主動拋出一個極具啟發性的疑問：剛才在比照純量三重積時，我們也可以改用**點叉互換性**（第 2 集性質二）：
- 對第一項（$\vec{B}$ 在左、$\vec{A}$ 在右）：$\vec{B}\cdot\left(\vec{C}\times\vec{A}\right) = \left(\vec{B}\times\vec{C}\right)\cdot\vec{A} \longrightarrow \left(\vec{B}\times\nabla\right)\cdot\vec{A}$。
- 對第二項（$\vec{A}$ 在左、$\vec{B}$ 在右）：$-\vec{A}\cdot\left(\vec{C}\times\vec{B}\right) = -\left(\vec{A}\times\vec{C}\right)\cdot\vec{B} \longrightarrow -\left(\vec{A}\times\nabla\right)\cdot\vec{B}$。

於是似乎還能推出第二個怪異表達式：
$$
\nabla \cdot \left(\vec{A} \times \vec{B}\right) \stackrel{?}{=} \left(\vec{B}\times\nabla\right)\cdot\vec{A} - \left(\vec{A}\times\nabla\right)\cdot\vec{B}
$$
**老師直接揭曉答案**（[▶ 53:48](https://youtu.be/uLaKsuIGCeE?t=3228)）：**不要迷信課本！這兩個表達式都對！**（只是課本通常只列出第一個。）並留作中秋節練習：請在直角座標系中規規矩矩展開，直接驗證 $\left(\vec{B}\times\nabla\right)\cdot\vec{A} = \vec{B}\cdot\left(\nabla\times\vec{A}\right)$（以及第二項亦然）！

> 以下**不是逐字稿內容**，是在直角座標中對老師中秋節練習的快速驗證（驗證 $B_x$ 相關項，其餘循環類推）：
> - $\left(\vec{B}\times\nabla\right) = \left(B_y\partial_z - B_z\partial_y\right)\vec{e}_x + \left(B_z\partial_x - B_x\partial_z\right)\vec{e}_y + \left(B_x\partial_y - B_y\partial_x\right)\vec{e}_z$。
> - 與 $\vec{A}$ 點積得：
>   $$
>   \left(\vec{B}\times\nabla\right)\cdot\vec{A} = \left(B_y\partial_z - B_z\partial_y\right)A_x + \left(B_z\partial_x - B_x\partial_z\right)A_y + \left(B_x\partial_y - B_y\partial_x\right)A_z
>   $$
> - 重新按 $B_x, B_y, B_z$ 分組：
>   $$
>   = B_x\left(\frac{\partial A_z}{\partial y} - \frac{\partial A_y}{\partial z}\right) + B_y\left(\frac{\partial A_x}{\partial z} - \frac{\partial A_z}{\partial x}\right) + B_z\left(\frac{\partial A_y}{\partial x} - \frac{\partial A_x}{\partial y}\right) = \vec{B}\cdot\left(\nabla\times\vec{A}\right)
>   $$
> 兩式完全恆等！

---

## 6. 一頁速查表

### 本集證明的向量微分恆等式（編號依課堂順序）

| 編號 | 恆等式 | 證明核心技巧 |
|---|---|---|
| **(3)** | $\nabla \times \left(\nabla f\right) = \vec{0}$ | 直角座標旋度展開＋混合偏微順序可互換 |
| **(4)** | $\nabla \cdot \left(\nabla \times \vec{A}\right) = 0$ | 直角座標散度展開，六項混合偏微兩兩相消 |
| **(5)** | $\nabla \cdot \left(f\vec{A}\right) = \left(\nabla f\right)\cdot\vec{A} + f\left(\nabla\cdot\vec{A}\right)$ | 直角座標乘積律拆成 6 項再 3+3 分組 |
| **(6)** | $\nabla \times \left(f\vec{A}\right) = f\left(\nabla\times\vec{A}\right) + \left(\nabla f\right)\times\vec{A} = f\left(\nabla\times\vec{A}\right) - \vec{A}\times\left(\nabla f\right)$ | 直角座標 $x$ 分量展開＋反交換律防歧義 |
| **(7)** | $\nabla \times \left(\nabla \times \vec{A}\right) = \nabla\left(\nabla\cdot\vec{A}\right) - \nabla^2\vec{A}$ | BAC-CAB 捷徑法：兩個 $\nabla$ 皆須維持在 $\vec{A}$ 左側；注意 $\nabla^2\vec{A} = \sum\left(\nabla^2 A_i\right)\vec{e}_i$ **限直角座標** |
| **(9)** | $\nabla \times \left(\vec{A} \times \vec{B}\right) = \left(\vec{B}\cdot\nabla\right)\vec{A} - \vec{B}\left(\nabla\cdot\vec{A}\right) + \vec{A}\left(\nabla\cdot\vec{B}\right) - \left(\vec{A}\cdot\nabla\right)\vec{B}$ | $\nabla_A + \nabla_B$ 分拆＋BAC-CAB（不動者置左、被微者置右） |
| **(10)** | $\nabla \cdot \left(\vec{A} \times \vec{B}\right) = \vec{B}\cdot\left(\nabla\times\vec{A}\right) - \vec{A}\cdot\left(\nabla\times\vec{B}\right) = \left(\vec{B}\times\nabla\right)\cdot\vec{A} - \left(\vec{A}\times\nabla\right)\cdot\vec{B}$ | $\nabla_A + \nabla_B$ 分拆＋純量三重積循環排列／點叉互換 |

---

## 7. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 剩餘的恆等式 (8) $\nabla\left(\vec{A}\cdot\vec{B}\right)$ | 第 012 集（4-3 偏微分公式續和 Delta 函數開頭） |
| (3) $\nabla\times\left(\nabla f\right) = \vec{0}$ 與 (4) $\nabla\cdot\left(\nabla\times\vec{A}\right) = 0$ | 第 015 集（Helmholtz 定理）、靜電勢 $\vec{E}=-\nabla V$（第 019 集）、磁向量勢 $\vec{B}=\nabla\times\vec{A}$（第 068 集） |
| (7) $\nabla\times\left(\nabla\times\vec{A}\right) = \nabla\left(\nabla\cdot\vec{A}\right) - \nabla^2\vec{A}$ | 第 105 集（由馬克士威方程推導無源區電磁波波動方程 $\nabla^2\vec{E} = \mu_0\epsilon_0 \partial_t^2 \vec{E}$） |
| (10) $\nabla\cdot\left(\vec{A}\times\vec{B}\right)$ | 第 102 集（由 $\nabla\cdot\left(\vec{E}\times\vec{B}\right)$ 推導坡印廷定理與電磁場能量守恆） |

---

## 附：本集一句話總結

> **掌握 $\nabla$ 算符「既是向量、又是向右偏微算子」的雙重身分，透過 $\nabla_A, \nabla_B$ 分拆與「不動者置左、被微者置右」的鐵律，就能把複雜的高階向量微分恆等式化約為熟悉的 BAC-CAB 與純量三重積代數。**

---

*筆記依據中興大學物理系「電磁學（一）」4-2 錄影逐字稿（whisper large-v3-turbo，54:46）與課本 Griffiths Introduction to Electrodynamics 4th Ed. §1.2.6–1.2.7 整理。*
