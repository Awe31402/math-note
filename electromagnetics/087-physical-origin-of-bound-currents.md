---
course: 電磁學（二）（中興大學物理系）
episode: 87
lecture: 電磁學（二）12-3(後半) 磁化電流的物理來源
date: 2021-05-20（YouTube 上傳日）
video: https://youtu.be/QC8yLsR_rmM
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §6.2.2（pp. 277–279，Figs. 6.15–6.18）
---

# 第 87 集 · 電磁學（二）12-3(後半)：磁化面電流 $\vec{K}_M = \vec{M}\times\vec{n}$ 與磁化體電流 $\vec{J}_M = \nabla\times\vec{M}$ 的物理來源與思考題 [▶ 影片](https://youtu.be/QC8yLsR_rmM)

← 上一集：[086（磁化物質所產生的磁向量勢）](086-vector-potential-of-magnetized-object.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[088（回答兩個老問題）](088-answering-two-old-questions.md) →

> **課程**：電磁學（二）（Electromagnetism II），國立中興大學物理學系 — 第 87 集
> **講者**：中興大學物理系教授（依第 52 集 `28:20` 與第 65 集 `55:00` 字幕推定為林立教授，待確認，見第 1 集）
> **來源**：YouTube 錄影逐字稿（28:46，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §6.2.2（SI 單位制）

---

## 本集概要

1. **磁化面電流 $\vec{K}_M = \vec{M}\times\vec{n}$ 的物理來源**：以一塊均勻磁化（$\vec{M}$ 垂直薄片面）的薄磁化板為模型，呈現內部相鄰微電流迴路於共用邊兩兩抵消而無淨電流、唯有外邊界一圈未被抵消；比對單個小迴路磁偶極矩 $m = I a$ 與 $m = \left|\vec{M}\right|\left(a t\right)$ 得 $I = \left|\vec{M}\right| t \implies K_M = \frac{I}{t} = \left|\vec{M}\right|$ 且方向恰合 $\vec{M}\times\vec{n}$，確認不僅是數學模型、在物理上實有其事，且推廣至非均勻磁化仍成立。
2. **磁化體電流 $\vec{J}_M = \nabla\times\vec{M}$ 的物理來源**：
   - 先建立預備觀念：將介質內部細分為體積 $\Delta x\Delta y\Delta z \to \left(0^+\right)^3$ 的微立方體，每個微立方體表面的面電流對整體介質而言即構成**體電流**；由右手定則對應知 $J_{Mx}$ 來自各微元之 $M_z$ 與 $M_y$ 分量；
   - 取相鄰三個微立方體（1 號在 $\left(x,y,z\right)$、2 號在 $\left(x,y+\Delta y,z\right)$、3 號在 $\left(x,y,z+\Delta z\right)$），分別於 1–2 共用面計得 $\frac{\partial M_z}{\partial y}$、於 1–3 共用面計得 $-\frac{\partial M_y}{\partial z}$，相加即得 $J_{Mx} = \frac{\partial M_z}{\partial y} - \frac{\partial M_y}{\partial z} = \left(\nabla\times\vec{M}\right)_x$，舉一反二得 $\vec{J}_M = \nabla\times\vec{M}$。
3. **課末自問思考題（「我有沒有在作弊／湊答案？」）**：敏銳指出 3 號的 $M_z$、2 號的 $M_y$、以及 1 號左側 4 號微元的 $M_z$ 似乎也都會在各自表面貢獻沿 $x$ 方向之面電流——為何上述推導只挑 1–2 與 1–3 兩個共用面來算？究竟是嚴謹無誤還是作弊湊答案？（將於第 88 集正式解答！）

---

## 1. 磁化面電流密度 $\vec{K}_M = \vec{M}\times\vec{n}$ 的物理來源

[▶ 00:00](https://youtu.be/QC8yLsR_rmM?t=0) 對應 Griffiths §6.2.2（pp. 277–278，Figs. 6.15–6.17）。承第 86 集推得之數學表達式（角標 $M$ 表 *Magnetized*），本集證明磁化面電流 $\vec{K}_M$ 與磁化體電流 $\vec{J}_M$ 並非僅是數學模型，而在物理上**真有其事**。

### 1.1 薄片均勻磁化模型

- 考慮一塊厚度極薄（厚度為 $t$）的準二維磁化薄片，內部被**均勻磁化**（$\vec{M}$ 為常向量，方向沿厚度方向、垂直於寬闊表面）。（課堂思考題：為何從此看似極特殊的均勻薄片推出的結果仍具一般性？）
- 在薄片內部，整齊排列著無數同向流動的微觀電流小迴路（對應同向排列的原子磁偶極）：
  - **內部兩兩抵消**：任意兩個相鄰小迴路在共用邊上的電流強度相等、方向相反，故內部無淨電流；
  - **邊界未被抵消**：最外圍一圈小迴路緊貼側表面的那一邊沒有鄰居可抵消，彙總為環繞整個側表面的淨面電流！

### 1.2 定量核對大小與方向

[▶ 05:11](https://youtu.be/QC8yLsR_rmM?t=311) 設每個小迴路截面積為 $a$、厚度為 $t$、環流電流為 $I$：
1. 由單個小迴路磁偶極矩定義：$m = I a$；
2. 由磁化強度定義（單位體積磁偶極矩）：$m = \left|\vec{M}\right|\left(a t\right)$。

兩式相等立刻得出側邊淨電流 $I = \left|\vec{M}\right| t$。除以寬度（厚度 $t$）得面電流密度大小：
$$\left|\vec{K}_M\right| = \frac{I}{t} = \left|\vec{M}\right|$$
配合側表面外法線單位向量 $\vec{n}$，右手定則核對方向完全吻合：
$$\vec{K}_M = \vec{M} \times \vec{n}$$
對一般**非均勻**磁化 $\vec{M}\left(\vec{r}\right)$，於局部表面微元同樣成立，故物理來源完全吻合。

---

## 2. 磁化體電流密度 $\vec{J}_M = \nabla\times\vec{M}$ 的物理來源

[▶ 09:26](https://youtu.be/QC8yLsR_rmM?t=566) 對應 Griffiths §6.2.2（pp. 278–279，Fig. 6.18）。

### 2.1 預備觀念：微體積元表面電流即整體之體電流

- 將磁化介質內部虛擬細分為無窮多塊體積 $\Delta V = \Delta x\,\Delta y\,\Delta z \to \left(0^+\right)^3$ 的微立方體。對單一微立方體而言，因體積無窮小（只含一點）只能談其六個表面上的面電流 $\vec{K}_M = \vec{M}\times\vec{n}$；但因這些微立方體位於介質**內部**，其表面電流對整塊介質而言正是**體電流**！
- 由右手定則（大拇指沿 $\vec{M}$ 分量，四指繞行即表面 $\vec{K}_M$ 方向）建立分量對應表：
  - $M_x \longrightarrow$ 產生 $y, z$ 方向面電流；
  - $M_y \longrightarrow$ 產生 $z, x$ 方向面電流；
  - $M_z \longrightarrow$ 產生 $x, y$ 方向面電流。
- 因此，欲求介質內部某點之體電流 $x$ 分量 **$J_{Mx}$**，須關注微立方體的 **$M_z$ 與 $M_y$** 兩分量（$J_{My}, J_{Mz}$ 依舉一反二類推）。

### 2.2 相鄰三微立方體之定量計算

[▶ 16:11](https://youtu.be/QC8yLsR_rmM?t=971) 取出三個相鄰微立方體：
- **1 號**：中心位於 $\left(x, y, z\right)$；
- **2 號**：中心位於 $\left(x, y + \Delta y, z\right)$（沿 $+y$ 平移 $\Delta y$）；
- **3 號**：中心位於 $\left(x, y, z + \Delta z\right)$（沿 $+z$ 平移 $\Delta z$）。

計算點 $\left(x, y, z\right)$ 處 $J_{Mx}$ 的兩個來源：

1. **來源一（1 號右面與 2 號左面之共用面，由 $M_z$ 貢獻）** [▶ 18:12](https://youtu.be/QC8yLsR_rmM?t=1092)：
   - 1 號 $M_z$ 在其右面貢獻沿 $-x$ 之面電流（$-M_z\left(x,y,z\right)$）；2 號 $M_z$ 在其左面貢獻沿 $+x$ 之面電流（$+M_z\left(x,y+\Delta y,z\right)$）；（註：口述中曾短暫正負口誤，實際總式為 $M_z\left(x, y + \Delta y, z\right) - M_z\left(x, y, z\right)$。）
   - 泰勒展開（$\Delta y \to 0^+$，略去高階項）得共用面淨面電流：
     $$K_{Mx}^{\left(1\right)} = M_z\left(x, y + \Delta y, z\right) - M_z\left(x, y, z\right) \approx \frac{\partial M_z}{\partial y}\Delta y$$
   - 乘以共用面高度 $\Delta z$ 得淨電流 $I_{Mx}^{\left(1\right)} = \frac{\partial M_z}{\partial y}\Delta y\,\Delta z$，再除以垂直於 $x$ 方向之截面積 $\Delta y\,\Delta z$：
     $$J_{Mx}^{\left(1\right)} = \frac{I_{Mx}^{\left(1\right)}}{\Delta y\,\Delta z} = \frac{\partial M_z}{\partial y}$$

2. **來源二（1 號上面與 3 號下面之共用面，由 $M_y$ 貢獻）** [▶ 20:51](https://youtu.be/QC8yLsR_rmM?t=1251)：
   - 1 號 $M_y$ 在其上面貢獻沿 $+x$ 之面電流（$+M_y\left(x,y,z\right)$）；3 號 $M_y$ 在其下面貢獻沿 $-x$ 之面電流（$-M_y\left(x,y,z+\Delta z\right)$）：
     $$K_{Mx}^{\left(2\right)} = M_y\left(x, y, z\right) - M_y\left(x, y, z + \Delta z\right) \approx -\frac{\partial M_y}{\partial z}\Delta z$$
   - 乘以寬度 $\Delta y$ 得 $I_{Mx}^{\left(2\right)} = -\frac{\partial M_y}{\partial z}\Delta y\,\Delta z$，除以截面積 $\Delta y\,\Delta z$：
     $$J_{Mx}^{\left(2\right)} = -\frac{\partial M_y}{\partial z}$$

3. **合併兩來源**：
   $$J_{Mx} = J_{Mx}^{\left(1\right)} + J_{Mx}^{\left(2\right)} = \frac{\partial M_z}{\partial y} - \frac{\partial M_y}{\partial z} = \left(\nabla \times \vec{M}\right)_x$$
   同理推得 $y, z$ 分量，即證實物理來源確為：
   $$\vec{J}_M = \nabla \times \vec{M}$$

---

## 3. 課末思考題：「我有沒有在作弊／湊答案？」

[▶ 22:54](https://youtu.be/QC8yLsR_rmM?t=1374) 講者提出一個極為犀利的自我質疑留待學生思考：
- 除了上述「1–2 共用面的 $M_z$」與「1–3 共用面的 $M_y$」之外，3 號微元的 $M_z$、2 號微元的 $M_y$、以及 1 號左側（4 號微元）與 1 號左面之間的共用面，明明**也都會貢獻沿 $x$ 方向的 $K_{Mx}$**！
- 為何上述推導只挑這兩個共用面來算，對其他幾個表面隻字不提？究竟是為了湊出 $\nabla\times\vec{M}$ 而「作弊」，還是另有嚴格道理（例如不能重複計算或應對應單一截面積元 $\Delta y\,\Delta z$）？

（此思考題留待學生自行思索；下一集 [第 88 集](088-answering-two-old-questions.md) 則將接續回答介質內部的「理想 vs. 真實」與「連續 vs. 離散」兩個老問題。）

---

## 本集重點小結

| 主題 | 核心公式 / 結論 | 關鍵要點 |
| :--- | :--- | :--- |
| 磁化面電流來源 | $\vec{K}_M = \vec{M}\times\vec{n}$ | 薄片內部相鄰微電流環抵消，僅外邊界殘留 $I = \left|\vec{M}\right| t \implies K_M = \left|\vec{M}\right|$ |
| 磁化體電流來源 | $\vec{J}_M = \nabla\times\vec{M}$ | 非均勻磁化下相鄰微立方體共用面電流無法抵消：$J_{Mx} = \frac{\partial M_z}{\partial y} - \frac{\partial M_y}{\partial z}$ |
| 課末思考題 | 推導是否遺漏 3 號 $M_z$、2 號 $M_y$、4 號等相鄰共用面？ | 留待第 88 集正式揭曉解答 |
