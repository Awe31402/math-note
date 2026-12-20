---
course: 電磁學（二）（中興大學物理系）
episode: 79
lecture: 電磁學（二）10-3 界面上的連接條件
date: 2021-05-07（YouTube 上傳日）
video: https://youtu.be/s4f_OgOsvy4
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §5.4.2（pp. 250–251，Eqs. 5.74–5.78）
---

# 第 79 集 · 電磁學（二）10-3：靜磁學唯一性定理收尾、靜磁場與磁向量勢於界面上的連接條件 [▶ 影片](https://youtu.be/s4f_OgOsvy4)

← 上一集：[078（靜磁學的鐵三角關係式）](078-magnetostatics-triangle-and-uniqueness.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[080（磁向量勢的多極展開）](080-multipole-expansion-of-vector-potential.md) →

> **課程**：電磁學（二）（Electromagnetism II），國立中興大學物理學系 — 第 79 集
> **講者**：中興大學物理系教授（依第 52 集 `28:20` 與第 65 集 `55:00` 字幕推定為林立教授，待確認，見第 1 集）
> **來源**：YouTube 錄影逐字稿（51:22，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §5.4.2（SI 單位制）

---

## 本集概要

1. **靜磁學唯一性定理收尾（承第 78 集）**：將向量恆等式套用於差值場 $\vec{Q} = \vec{A}_1 - \vec{A}_2$ 與 $\vec{Y} = \vec{B}_1 - \vec{B}_2 = \nabla\times\vec{Q}$，由邊界條件令邊界面積分為零並用 $\nabla\times\vec{Y} = \vec{0}$，得出半正定體積分 $\int_\Omega \left|\vec{Y}\right|^2 d^3 r = 0 \implies \vec{B}_1 \equiv \vec{B}_2$，完成定解唯一性證明。
2. **靜磁場 $\vec{B}$ 在交界面上的連接條件**：
   - 於界面任一點 $P$ 取局部切平面與特選直角座標系（$+z$ 由區域 $2$ 指向區域 $1$，$+x$ 沿面電流 $\vec{K}$ 方向）；
   - 由磁高斯定律柱盒法（先令 $h \to 0^+$，再令底面積 $\to 0^+$）得法向分量連續：$B_{z1}\left(P\right) = B_{z2}\left(P\right)$；
   - **對比靜電學的關鍵差異**：面電荷無方向性，而**面電流 $\vec{K}$ 是有方向的向量**，故平行於界面的 $x, y$ 兩分量**不可等同處理**——沿 $\vec{K}$ 方向連續（$B_{x1} = B_{x2}$），垂直 $\vec{K}$ 方向跳變（$B_{y1} - B_{y2} = -\mu_0 K$）；
   - 合成為**不依賴座標軸選取的向量式**：$\vec{B}_1\left(P\right) - \vec{B}_2\left(P\right) = \mu_0\left(\vec{K}\times\vec{n}\right) = -\mu_0\left(\vec{n}\times\vec{K}\right)$。
3. **磁向量勢 $\vec{A}$ 在交界面上的連接條件**：
   - **第零式**：因物理量 $\vec{B} = \nabla\times\vec{A}$ 不可發散，$\vec{A}$ 本身在全空間含交界面必處處連續（$\vec{A}_1\left(P\right) = \vec{A}_2\left(P\right)$）；
   - **嚴格證明切向偏導連續**：補全課本略過之細節，由 $\vec{A}$ 在界面各點連續直接差商取極限證明 $\frac{\partial\vec{A}}{\partial x}$ 與 $\frac{\partial\vec{A}}{\partial y}$ 於界面連續（各自涵蓋三個分量共六式！）；
   - 將三條 $\vec{B}$ 的連接條件改寫為 $\vec{A}$：發現 $B_z$ 連續已自動隱含無須重寫，$B_x$ 連續推出 $\frac{\partial A_y}{\partial z}$ 連續，$B_y$ 跳變推出 $\frac{\partial A_x}{\partial z}|_{1P} - \frac{\partial A_x}{\partial z}|_{2P} = -\mu_0 K$（如何進一步改寫為座標無關形式留作思考題，待第 80 集揭曉！）。

---

## 1. 靜磁學唯一性定理收尾（承第 78 集）

[▶ 00:00](https://youtu.be/s4f_OgOsvy4?t=0) 接續第 78 集結尾之反證法證明：令差值場 $\vec{Q} \equiv \vec{A}_1 - \vec{A}_2$、$\vec{Y} \equiv \vec{B}_1 - \vec{B}_2 = \nabla\times\vec{Q}$（且因兩組定解對應相同 $\vec{J}$，故 $\nabla\times\vec{Y} = \vec{0}$）。

將向量散度恆等式 $\oint_{\partial\Omega} \left[\vec{U}\times\left(\nabla\times\vec{V}\right)\right]\cdot d\vec{a} = \int_\Omega \left[\left(\nabla\times\vec{U}\right)\cdot\left(\nabla\times\vec{V}\right) - \vec{U}\cdot\nabla\times\left(\nabla\times\vec{V}\right)\right] d^3 r$ 中取 $\vec{U} = \vec{V} = \vec{Q}$：
$$\oint_{\partial\Omega} \left(\vec{Q} \times \vec{Y}\right)\cdot d\vec{a} = \int_\Omega \left[\left|\vec{Y}\right|^2 - \vec{Q}\cdot\left(\nabla\times\vec{Y}\right)\right] d^3 r$$

- **左側面積分為零**：依給定邊界條件，於 $\partial\Omega$ 上 $\vec{Q}$ 或 $\vec{Y}$（其切向分量）為零，故面積分 $= 0$；
- **右側第二項為零**：因 $\nabla\times\vec{Y} = \vec{0}$。

因此得：
$$0 = \int_\Omega \left|\vec{Y}\left(\vec{r}\right)\right|^2 d^3 r \ge 0$$
因被積函數處處非負（半正定），唯一可能是 $\vec{Y}\left(\vec{r}\right) \equiv \vec{0} \implies \vec{B}_1\left(\vec{r}\right) = \vec{B}_2\left(\vec{r}\right)$（$\forall\vec{r}\in\Omega$），靜磁場定解唯一性證畢！

---

## 2. 靜磁場 $\vec{B}$ 在交界面上的連接條件

[▶ 02:36](https://youtu.be/s4f_OgOsvy4?t=156) 對應 Griffiths §5.4.2（pp. 250–251，Eqs. 5.74–5.76）。

### 2.1 局部切平面與特選直角座標系

考慮任意真實或虛擬交界面（可為曲面），聚焦於界面上任一點 $P$，作過 $P$ 點的切平面，並先選取一組便於分析的**特殊右手直角座標系**：
- 原點置於 $P$ 點；
- $+z$ 軸垂直於切平面，方向由區域 $2$ 指向區域 $1$（故切平面即 $xy$ 平面）；
- 設通過 $P$ 點的面電流密度為 $\vec{K}$，特選 **$+x$ 軸沿 $\vec{K}$ 的方向**（即 $\vec{K} = K\vec{e}_x$），$y$ 軸依右手定則決定。

### 2.2 垂直分量（法向分量 $B_z$）

[▶ 06:33](https://youtu.be/s4f_OgOsvy4?t=393) 套用磁高斯定律積分形式 $\oint_{\partial\Omega}\vec{B}\cdot d\vec{a} = 0$（對時變場亦成立）於跨越界面、包含 $P$ 點、高 $h$、底面積 $\Delta a$ 的扁平圓柱盒：
- **取極限順序不可顛倒**：**先令 $h \to 0^+$**（因物理量 $\vec{B}$ 不發散，腰部側面積分為零），**再令 $\Delta a \to 0^+$**，得：
  $$B_{z1}\left(P\right) - B_{z2}\left(P\right) = 0 \implies B_{z1}\left(P\right) = B_{z2}\left(P\right) \tag{1}$$
  即靜磁場垂直於界面的分量在交界面上**永遠連續**。

### 2.3 平行分量（$B_x$ 與 $B_y$ 須分開處理！）

[▶ 10:14](https://youtu.be/s4f_OgOsvy4?t=614) **與靜電學的核心對比**：靜電交界面上分布的面電荷 $\sigma$ 是純量、無方向性，故切向兩分量 $E_x, E_y$ 等同處理；但靜磁交界面上的**面電流 $\vec{K} = K\vec{e}_x$ 是有方向的向量**，故平行於界面的兩個分量 $B_x$（平行 $\vec{K}$）與 $B_y$（垂直 $\vec{K}$）**必須分開討論**！

1. **平行於 $\vec{K}$ 的分量（$B_x$）** [▶ 14:12](https://youtu.be/s4f_OgOsvy4?t=852)：
   於 $xz$ 平面內取跨接界面、高 $h$、長 $\ell$ 的矩形安培迴路 $L$。先令 $h \to 0^+$、再令 $\ell \to 0^+$；因面電流 $\vec{K} \parallel \vec{e}_x$ 與此矩形面平行，穿過迴路之電流 $I_S = 0$，故：
   $$\left[B_{x1}\left(P\right) - B_{x2}\left(P\right)\right]\ell = 0 \implies B_{x1}\left(P\right) = B_{x2}\left(P\right) \tag{2}$$
2. **垂直於 $\vec{K}$ 的分量（$B_y$）** [▶ 18:05](https://youtu.be/s4f_OgOsvy4?t=1085)：
   於 $yz$ 平面內取跨接界面、高 $h$、長 $\ell$ 的矩形安培迴路 $L$（在區域 $1$ 沿 $+y$、區域 $2$ 沿 $-y$；右手定則知面法向量指向 $-x$，而 $\vec{K}$ 沿 $+x$ 流入紙內，故 $I_S = -K\ell$！）。先令 $h \to 0^+$、再令 $\ell \to 0^+$：
   $$\left[B_{y1}\left(P\right) - B_{y2}\left(P\right)\right]\ell = -\mu_0 K\ell \implies B_{y1}\left(P\right) - B_{y2}\left(P\right) = -\mu_0 K \tag{3}$$

### 2.4 合併為座標無關的向量表達式

[▶ 22:00](https://youtu.be/s4f_OgOsvy4?t=1320) 將式 (1)、(2)、(3) 兩邊分別乘以 $\vec{e}_z, \vec{e}_x, \vec{e}_y$ 後相加：
- 式 (3) 右側利用 $\vec{e}_y = \vec{e}_z \times \vec{e}_x$ 寫成 $-\mu_0 K\vec{e}_y = -\mu_0\left(\vec{e}_z \times K\vec{e}_x\right) = -\mu_0\left(\vec{e}_z \times \vec{K}\right)$；
- 左側三式相加即為 $\vec{B}_1\left(P\right) - \vec{B}_2\left(P\right)$；
- 將特選座標中的 $\vec{e}_z$ 還原為座標無關之界面單位法向量 $\vec{n}$（由區域 $2$ 指向區域 $1$），即得：
  $$\vec{B}_1\left(P\right) - \vec{B}_2\left(P\right) = -\mu_0\left(\vec{n} \times \vec{K}\right) = \mu_0\left(\vec{K} \times \vec{n}\right)$$
  （對應 Griffiths Eq. 5.76！）

---

## 3. 磁向量勢 $\vec{A}$ 在交界面上的連接條件

[▶ 27:39](https://youtu.be/s4f_OgOsvy4?t=1659) 對應 Griffiths Eqs. (5.77)–(5.78)（p. 251）。

### 3.1 第零式：$\vec{A}$ 本身處處連續，且自動保證切向偏導連續

1. **第零式（基本條件）** [▶ 30:31](https://youtu.be/s4f_OgOsvy4?t=1831)：因物理量 $\vec{B} = \nabla\times\vec{A}$ 不可發散，若 $\vec{A}$ 在任一點不連續則取旋度將發散，故 $\vec{A}$ 在全空間包含交界面必處處連續：
   $$\vec{A}_1\left(P\right) = \vec{A}_2\left(P\right) \tag{0}$$
2. **嚴格證明切向偏導 $\frac{\partial\vec{A}}{\partial x}$ 與 $\frac{\partial\vec{A}}{\partial y}$ 於界面連續（課本未詳證的關鍵細節！）** [▶ 32:02](https://youtu.be/s4f_OgOsvy4?t=1922)：
   回到前述特選座標系（界面在 $z = 0$）。取界面上相距 $\Delta x$ 的兩鄰近點 $\left(x, y, 0\right)$ 與 $\left(x + \Delta x, y, 0\right)$，由第零式連續性有：
   $$\vec{A}\left(x, y, 0^+\right) = \vec{A}\left(x, y, 0^-\right), \qquad \vec{A}\left(x + \Delta x, y, 0^+\right) = \vec{A}\left(x + \Delta x, y, 0^-\right)$$
   下式減上式、同除以 $\Delta x$ 再令 $\Delta x \to 0$，立得：
   $$\left.\frac{\partial\vec{A}}{\partial x}\right|_{1P} = \left.\frac{\partial\vec{A}}{\partial x}\right|_{2P}, \qquad \text{同理} \quad \left.\frac{\partial\vec{A}}{\partial y}\right|_{1P} = \left.\frac{\partial\vec{A}}{\partial y}\right|_{2P}$$
   因直角基向量 $\vec{e}_x, \vec{e}_y, \vec{e}_z$ 為常向量，上述兩向量式意即 $A_x, A_y, A_z$ 三分量對 $x$ 與對 $y$ 的全部六個切向偏導在界面上皆連續！

### 3.2 將 $\vec{B}$ 的三條連接條件翻譯為 $\vec{A}$ 的偏導條件

[▶ 41:08](https://youtu.be/s4f_OgOsvy4?t=2468)

1. **$B_z$ 連續 $\implies$ 自動隱含，無須重寫**：
   $$B_z = \frac{\partial A_y}{\partial x} - \frac{\partial A_x}{\partial y}$$
   因右側兩切向偏導皆已由第零式保證連續，故 $B_{z1} = B_{z2}$ 自動成立！
2. **$B_x$ 連續 $\implies$ $\frac{\partial A_y}{\partial z}$ 連續** [▶ 43:58](https://youtu.be/s4f_OgOsvy4?t=2638)：
   $$B_x = \frac{\partial A_z}{\partial y} - \frac{\partial A_y}{\partial z}$$
   其中 $\frac{\partial A_z}{\partial y}$ 已保證連續，故 $B_{x1} = B_{x2}$ 等價於：
   $$\left.\frac{\partial A_y}{\partial z}\right|_{1P} = \left.\frac{\partial A_y}{\partial z}\right|_{2P}$$
3. **$B_y$ 不連續 $\implies$ $\frac{\partial A_x}{\partial z}$ 跳變 $-\mu_0 K$** [▶ 46:54](https://youtu.be/s4f_OgOsvy4?t=2814)：
   $$B_y = \frac{\partial A_x}{\partial z} - \frac{\partial A_z}{\partial x}$$
   其中 $\frac{\partial A_z}{\partial x}$ 在兩側相減消去，故 $B_{y1} - B_{y2} = -\mu_0 K$ 等價於：
   $$\left.\frac{\partial A_x}{\partial z}\right|_{1P} - \left.\frac{\partial A_x}{\partial z}\right|_{2P} = -\mu_0 K$$

### 3.3 課末整理與思考題

[▶ 48:48](https://youtu.be/s4f_OgOsvy4?t=2928) 在特選座標系下，以磁向量勢表述的連接條件歸納為五條：
- 第零式：$\vec{A}_1\left(P\right) = \vec{A}_2\left(P\right)$；
- 第一式：$\frac{\partial\vec{A}}{\partial x}$ 連續、$\frac{\partial\vec{A}}{\partial y}$ 連續；
- 第二式：$\frac{\partial A_y}{\partial z}$ 連續；
- 第三式：$\left.\frac{\partial A_x}{\partial z}\right|_{1P} - \left.\frac{\partial A_x}{\partial z}\right|_{2P} = -\mu_0 K$。

**思考題（待第 80 集續講）**：上述五式仍依賴特殊座標軸選取（且尚未決定 $\frac{\partial A_z}{\partial z}$ 的連續性——須引入 $\nabla\cdot\vec{A} = 0$！），如何將它們改寫為不依賴座標軸選取的簡潔向量表達式（Griffiths Eq. 5.78：$\frac{\partial\vec{A}_1}{\partial n} - \frac{\partial\vec{A}_2}{\partial n} = -\mu_0\vec{K}$）？

---

## 本集重點小結

| 主題 | 核心公式 / 結論 | 關鍵要點 |
| :--- | :--- | :--- |
| 靜磁唯一性收尾 | $0 = \int_\Omega \left|\vec{B}_1 - \vec{B}_2\right|^2 d^3 r \implies \vec{B}_1 = \vec{B}_2$ | 靠邊界條件令面積分為零、$\nabla\times\vec{Y} = \vec{0}$ 消去第二項 |
| $\vec{B}$ 交界面連接條件 | $\vec{B}_1 - \vec{B}_2 = -\mu_0\left(\vec{n}\times\vec{K}\right) = \mu_0\left(\vec{K}\times\vec{n}\right)$ | 法向 $B_z$ 與平行 $\vec{K}$ 之 $B_x$ 連續；垂直 $\vec{K}$ 之 $B_y$ 跳變 $-\mu_0 K$ |
| $\vec{A}$ 交界面連接條件 | $\vec{A}_1 = \vec{A}_2 \implies \frac{\partial\vec{A}}{\partial x}, \frac{\partial\vec{A}}{\partial y}$ 連續；$\frac{\partial A_y}{\partial z}$ 連續；$\Delta\frac{\partial A_x}{\partial z} = -\mu_0 K$ | 轉為座標無關式（含 $\nabla\cdot\vec{A}=0$ 處理 $\frac{\partial A_z}{\partial z}$）待第 80 集完成 |
