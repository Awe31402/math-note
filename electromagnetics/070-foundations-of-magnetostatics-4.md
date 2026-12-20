---
course: 電磁學（二）（中興大學物理系）
episode: 70
lecture: 電磁學（二）7-3 靜磁學的理論基礎(完續)
date: 2021-04-15（YouTube 上傳日）
video: https://youtu.be/osLb5FniLz8
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §5.4.1（pp. 243–245）、Problem 5.31（p. 253）
---

# 第 70 集 · 電磁學（二）7-3：磁向量勢存在性證明（亥姆霍茲定理 vs. Problem 5.31 連湊帶解）、第五種說法與收斂性邏輯辨析 [▶ 影片](https://youtu.be/osLb5FniLz8)

← 上一集：[069（靜磁學的理論基礎(再續)）](069-foundations-of-magnetostatics-3.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[071（靜磁學的例題一二）](071-magnetostatics-examples-1-2.md) →

> **課程**：電磁學（二）（Electromagnetism II），國立中興大學物理學系 — 第 70 集
> **講者**：中興大學物理系教授（依第 52 集 `28:20` 與第 65 集 `55:00` 字幕推定為林立教授，待確認，見第 1 集）
> **來源**：YouTube 錄影逐字稿（58:40，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §5.4.1、Problem 5.31（SI 單位制）

---

## 本集概要

1. **為何 $\nabla\cdot\vec{B} = 0 \implies \exists\vec{A}$ 使 $\vec{B} = \nabla\times\vec{A}$？（路徑一：亥姆霍茲定理與第五種說法）**：當 $\left|\vec{B}\right|$ 於無窮遠以夠快速度衰減至零時，直接套用亥姆霍茲定理簡化式即同時證得存在性並導出**靜磁學理論基礎第五種說法** $\vec{A}\left(\vec{r}\right) = \frac{\mu_0}{4\pi}\int \frac{\vec{J}\left(\vec{r}'\right)}{\mathscr{r}}\,d^3 r' + \nabla\chi\left(\vec{r}\right)$。
2. **繞過亥姆霍茲定理的直接構造證明（路徑二：Griffiths Problem 5.31）**：當無窮遠衰減條件不成立（全空間未衰減或關心區域為有限區 $\Omega$）時，不求散度為零、只求「卑微地找到第一個 $\vec{A}$」，採「三次令零＋偏積分」連湊帶解（並在關鍵一步用到 $\nabla\cdot\vec{F} = 0$），嚴格構造出特解 $\vec{A}\left(x, y, z\right)$；同時順帶補足上學期靜電勢 $V$ 存在性之對照說明。
3. **邏輯學與收斂速度辨析**：嚴格區分「若 $P$ 則 $Q$」不等價於「若非 $P$ 則非 $Q$」（而等價於「若非 $Q$ 則非 $P$」）；指出當無窮遠快速衰減條件不成立時，靠經驗嘗試錯誤發現 $\frac{1}{\mathscr{r}^2}$ 核的畢奧—沙伐定律（與庫侖定律）通常仍可用，但 $\frac{1}{\mathscr{r}}$ 核的磁向量勢（與靜電勢）積分式通常會發散而失效。

---

## 1. 路徑一：無窮遠快速衰減時之亥姆霍茲定理與第五種說法

[▶ 00:00](https://youtu.be/osLb5FniLz8?t=0) 回答第 69 集的關鍵問題：為何只要 $\nabla\cdot\vec{B} = 0$（時變場亦同），就必定存在磁向量勢 $\vec{A}$ 使得 $\vec{B} = \nabla\times\vec{A}$？

### 1.1 前提成立時（$\left|\vec{B}\left(\vec{r}\right)\right|$ 於 $\left|\vec{r}\right|\to\infty$ 足夠快趨近於零）

在此前提下，亥姆霍茲定理推導過程中的兩項無窮遠面積分皆歸零，簡化式成立：
$$\vec{B}\left(\vec{r}\right) = -\nabla\left(\frac{1}{4\pi}\int \frac{\nabla'\cdot\vec{B}\left(\vec{r}'\right)}{\mathscr{r}}\,d^3 r'\right) + \nabla\times\left(\frac{1}{4\pi}\int \frac{\nabla'\times\vec{B}\left(\vec{r}'\right)}{\mathscr{r}}\,d^3 r'\right)$$

代入 $\nabla'\cdot\vec{B} = 0$（消去第一項）與靜磁安培定律 $\nabla'\times\vec{B} = \mu_0\vec{J}\left(\vec{r}'\right)$：
$$\vec{B}\left(\vec{r}\right) = \nabla\times\left(\frac{\mu_0}{4\pi}\int \frac{\vec{J}\left(\vec{r}'\right)}{\mathscr{r}}\,d^3 r'\right)$$

這不僅直接證明了 $\vec{A}$ 的存在性，更順手給出了**靜磁學理論基礎第五種說法**（納入規範自由度 $\nabla\chi$，積分與算符線性性同樣隱含疊加原理）：
$$\begin{cases} \vec{A}\left(\vec{r}\right) = \dfrac{\mu_0}{4\pi}\displaystyle\int \frac{\vec{J}\left(\vec{r}'\right)}{\mathscr{r}}\,d^3 r' + \nabla\chi\left(\vec{r}\right) \\[10pt] \vec{B}\left(\vec{r}\right) = \nabla\times\vec{A}\left(\vec{r}\right) \end{cases}$$

### 1.2 前提不成立的兩種情況

[▶ 05:08](https://youtu.be/osLb5FniLz8?t=308) 不可盲目套用亥姆霍茲簡化式，因為前提可能在兩種情況下不成立：
1. 關心全三維空間，但 $\left|\vec{B}\right|$ 在無窮遠未掉到零（如均勻磁場、無限長直導線等）；
2. 關心的空間區域 $\Omega$ 為**有限區域**（此時亥姆霍茲定理倒數第二式「含兩項邊界面積分的四項式」其實仍適用，但形式過於繁複）。

為繞過亥姆霍茲定理的限制，我們改採直接構造法！

---

## 2. 路徑二：直接構造證明（Griffiths Problem 5.31）

[▶ 09:48](https://youtu.be/osLb5FniLz8?t=588) 純數學問題（對應 Griffiths Problem 5.31，p. 253）：給定任意滿足 $\nabla\cdot\vec{F} = 0$ 的向量場 $\vec{F}\left(\vec{r}\right)$，試直接構造出至少**一個**向量場 $\vec{A}\left(\vec{r}\right)$ 滿足 $\nabla\times\vec{A} = \vec{F}$。

- **「卑微目標」策略**：只需「連湊帶解」造出**第一個**旋度正確的 $\vec{A}$（完全不在乎其散度！），一旦得到第一個 $\vec{A}$，便可藉 $\vec{A}' = \vec{A} + \nabla\chi$ 衍生出無窮多個其他解（含散度為零之解）。

將 $\nabla\times\vec{A} = \vec{F}$ 展開為直角座標三個分量式：
$$\begin{cases} \dfrac{\partial A_z}{\partial y} - \dfrac{\partial A_y}{\partial z} = F_x & \text{(1)} \\[8pt] \dfrac{\partial A_x}{\partial z} - \dfrac{\partial A_z}{\partial x} = F_y & \text{(2)} \\[8pt] \dfrac{\partial A_y}{\partial x} - \dfrac{\partial A_x}{\partial y} = F_z & \text{(3)} \end{cases}$$

### 2.1 連湊帶解四步驟

1. **第一次湊：令 $A_x\left(x, y, z\right) \equiv 0$** [▶ 13:54](https://youtu.be/osLb5FniLz8?t=834)：
   式 (2)、(3) 立即簡化為 $\frac{\partial A_z}{\partial x} = -F_y$ 與 $\frac{\partial A_y}{\partial x} = F_z$。
   對兩式關於 $x'$ 做定偏積分（暫時固定 $y, z$，由 $x' = 0$ 積至 $x$）：
   $$A_y\left(x, y, z\right) = A_y\left(0, y, z\right) + \int_0^x F_z\left(x', y, z\right) dx'$$
   $$A_z\left(x, y, z\right) = A_z\left(0, y, z\right) - \int_0^x F_y\left(x', y, z\right) dx'$$

2. **第二次湊：令 $A_y\left(0, y, z\right) \equiv 0$** [▶ 23:04](https://youtu.be/osLb5FniLz8?t=1384)：
   此時 $A_y\left(x, y, z\right) = \int_0^x F_z\left(x', y, z\right) dx'$ 已完全確定！

3. **代回式 (1) 並關鍵套用無散條件 $\nabla\cdot\vec{F} = 0$** [▶ 27:15](https://youtu.be/osLb5FniLz8?t=1635)：
   將 $A_y, A_z$ 代入 $\frac{\partial A_z}{\partial y} - \frac{\partial A_y}{\partial z} = F_x$，並交換 $y, z$ 偏導與 $x'$ 積分順序：
   $$\frac{\partial A_z\left(0, y, z\right)}{\partial y} - \int_0^x \left[\frac{\partial F_y\left(x', y, z\right)}{\partial y} + \frac{\partial F_z\left(x', y, z\right)}{\partial z}\right] dx' = F_x\left(x, y, z\right)$$
   由已知條件 $\nabla\cdot\vec{F} = \frac{\partial F_x}{\partial x'} + \frac{\partial F_y}{\partial y} + \frac{\partial F_z}{\partial z} = 0$，括號內兩項之和恰好等於 $-\frac{\partial F_x\left(x', y, z\right)}{\partial x'}$！負負得正並積出上下限：
   $$\frac{\partial A_z\left(0, y, z\right)}{\partial y} + \int_0^x \frac{\partial F_x\left(x', y, z\right)}{\partial x'}\,dx' = \frac{\partial A_z\left(0, y, z\right)}{\partial y} + F_x\left(x, y, z\right) - F_x\left(0, y, z\right) = F_x\left(x, y, z\right)$$
   兩側 $F_x\left(x, y, z\right)$ 完美消去，留下：
   $$\frac{\partial A_z\left(0, y, z\right)}{\partial y} = F_x\left(0, y, z\right)$$

4. **第三次湊：對 $y'$ 偏積分並令 $A_z\left(0, 0, z\right) \equiv 0$** [▶ 35:01](https://youtu.be/osLb5FniLz8?t=2101)：
   $$A_z\left(0, y, z\right) = \int_0^y F_x\left(0, y', z\right) dy'$$

於是成功構造出滿足 $\nabla\times\vec{A} = \vec{F}$ 的顯式特解：
$$\begin{cases} A_x\left(x, y, z\right) = 0 \\[4pt] A_y\left(x, y, z\right) = \displaystyle\int_0^x F_z\left(x', y, z\right) dx' \\[10pt] A_z\left(x, y, z\right) = \displaystyle\int_0^y F_x\left(0, y', z\right) dy' - \int_0^x F_y\left(x', y, z\right) dx' \end{cases}$$

### 2.2 順補上學期靜電勢 $V$ 存在性對照

[▶ 44:12](https://youtu.be/osLb5FniLz8?t=2652) 對靜電場 $\nabla\times\vec{E} = \vec{0} \implies \exists V$ 使 $\vec{E} = -\nabla V$ 完全平行：
- 若 $\left|\vec{E}\right|$ 在無窮遠足夠快掉到零 $\implies$ 直接走亥姆霍茲定理簡化式並順得 $V\left(\vec{r}\right) = \frac{1}{4\pi\epsilon_0}\int \frac{\rho\left(\vec{r}'\right)}{\mathscr{r}}\,d^3 r'$；
- 若無此條件 $\implies$ 直接由給定的 $\vec{E} = -\nabla V$ 積分求解（更簡單，連「湊」都不用！）。

---

## 3. 邏輯學提醒與積分式收斂性對比

[▶ 47:57](https://youtu.be/osLb5FniLz8?t=2877) 令命題：
- $P$：磁場強度 $\left|\vec{B}\left(\vec{r}\right)\right|$ 在 $\left|\vec{r}\right|\to\infty$ 時以夠快速度衰減至零；
- $Q$：第五種說法的體積分式 $\vec{A}\left(\vec{r}\right) = \frac{\mu_0}{4\pi}\int \frac{\vec{J}\left(\vec{r}'\right)}{\mathscr{r}}\,d^3 r'$ 成立。

1. **邏輯分辨**：我們已證明「**若 $P$ 則 $Q$**」（等價於逆否命題「**若非 $Q$ 則非 $P$**」），但**並未**證明「若非 $P$ 則非 $Q$」！因此當 $P$ 不成立時，邏輯上並無定理禁止 $Q$ 成立，須靠「嘗試錯誤」檢驗。
2. **經驗結論與收斂速度剖析** [▶ 53:38](https://youtu.be/osLb5FniLz8?t=3218)：

| 領域 | 場量積分式（核 $\propto \frac{1}{\mathscr{r}^2}$） | 勢場積分式（核 $\propto \frac{1}{\mathscr{r}}$） | 無窮遠未夠快衰減時之經驗表現 |
| :--- | :--- | :--- | :--- |
| **靜磁學** | 畢奧—沙伐定律 $\frac{\mu_0}{4\pi}\int \frac{\vec{J}\times\vec{e}_{\mathscr{r}}}{\mathscr{r}^2}\,d^3 r'$ | $\vec{A}\left(\vec{r}\right) = \frac{\mu_0}{4\pi}\int \frac{\vec{J}}{\mathscr{r}}\,d^3 r'$ | 畢奧—沙伐收斂快、通常仍可用；$\vec{A}$ 積分式收斂慢、通常**發散失效** |
| **靜電學** | 庫侖定律 $\frac{1}{4\pi\epsilon_0}\int \frac{\rho\,\vec{e}_{\mathscr{r}}}{\mathscr{r}^2}\,d^3 r'$ | $V\left(\vec{r}\right) = \frac{1}{4\pi\epsilon_0}\int \frac{\rho}{\mathscr{r}}\,d^3 r'$ | 庫侖定律收斂快、通常仍可用；$V$ 積分式收斂慢、通常**發散失效** |

---

## 本集重點小結

| 主題 | 核心公式 / 結論 | 關鍵要點 |
| :--- | :--- | :--- |
| 說法五：磁向量勢積分式 | $\vec{A}\left(\vec{r}\right) = \frac{\mu_0}{4\pi}\int \frac{\vec{J}\left(\vec{r}'\right)}{\mathscr{r}}\,d^3 r' + \nabla\chi$，$\vec{B} = \nabla\times\vec{A}$ | 源於無窮遠快速衰減條件下之亥姆霍茲定理 |
| 一般存在性證明（Prob. 5.31） | 令 $A_x = 0$、$A_y\left(0,y,z\right) = 0$、$A_z\left(0,0,z\right) = 0$ 構造出特解 | 繞過亥姆霍茲定理；關鍵在 $\nabla\cdot\vec{F} = 0$ 使 $F_x\left(x,y,z\right)$ 相消 |
| 邏輯與收斂性 | 「若 $P$ 則 $Q$」$\not\equiv$「若非 $P$ 則非 $Q$」 | 勢場核 $\frac{1}{\mathscr{r}}$ 比場量核 $\frac{1}{\mathscr{r}^2}$ 收斂慢，無窮源時勢場積分通常發散 |
