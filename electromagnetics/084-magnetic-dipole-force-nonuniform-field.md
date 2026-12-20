---
course: 電磁學（二）（中興大學物理系）
episode: 84
lecture: 電磁學（二）12-1（後半）磁偶極在外加非均勻靜磁場中的受力
date: 2021-05-20（YouTube 上傳日）
video: https://youtu.be/LEBvWdQuQSs
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §6.1.2 Eqs. (6.2)–(6.3)（p. 268）、Problem 6.4（p. 270，Fig. 6.8）（PDF pp. 287, 289）
---

# 第 84 集 · 電磁學（二）12-1（後半）：磁偶極在外加非均勻靜磁場中的受力——邊長 ε 的正方形迴路、泰勒展開、F ≈ ∇(m·B)、理想磁偶極的嚴格結果與位能 U = −m·B [▶ 影片](https://youtu.be/LEBvWdQuQSs)

← 上一集：[083（磁偶極在外加均勻靜磁場中的受力矩）](083-magnetic-dipole-torque-arbitrary-loop.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[085（反磁現象）](085-diamagnetism.md) →

> **課程**：電磁學（二）（Electromagnetism II），國立中興大學物理學系 — 第 84 集
> **講者**：中興大學物理系教授（依第 52 集 `28:20` 與第 65 集 `55:00` 字幕推定為林立教授，待確認，見第 1 集）
> **來源**：YouTube 錄影逐字稿（22:20，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §6.1.2（SI 單位制）
> **標記說明**：
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：「靜磁場」→ 競磁場／禁磁场／进词场／近磁场／进瓷场／近似厂、「力矩」→ 受力距、「磁偶極」→ 词偶其／词偶级／磁偶级／瓷偶旗／磁氧气／慈偶级／词后题、「通有」→ 通由／同有、「$\varepsilon$」→ Y／y／IPS／ε／1比斯隆（字幕常把 $\varepsilon$ 聽成「Y」，例如「每個邊的邊長 Y」「$Y$ 趨近於零」）、「微觀尺度」→ 围观尺度、「零的極限」→ 临正的极限、「埃」→ ohmstrang、「積到」→ 击到／G到、「畫蛇添足」→ 画舌天竺／画舌天主、「零階項」→ 临接项／零接向、「被積函數」→ 倍积函数、「Taylor」→ Tiler、「偏微」→ 偏尾／偏为、「磁荷」→ 磁合、「時變」→ 识变、「負負得正」→ 负负得证、「算符」→ 算幅、「向量場」→ 向量差、「純量場」→ 纯量厂、「負梯度」→ 副梯柱、「函數」→ 汉数、「寫不下」→ 太假写不下、「誤差項」→ 故差项。整集無靜音幻覺字幕。

> 接第 083 集的受力矩，這半堂講磁偶極在外加**非均勻**靜磁場中的受力。情況複雜，所以又考慮簡單情況：**邊長 $\varepsilon$ 的正方形迴路**通穩恆電流 $I$，平躺在 $yz$ 平面、一個頂點在原點；$\varepsilon$ 很短（可能是微觀尺度），預備取 $\varepsilon \to 0^+$。外加靜磁場方向任意、行為良好但非均勻。四段各自積分：$d\vec{r}$ 的正負號藏在 $dz$、$dy$ 裡（「不要畫蛇添足多加負號」）；第 1、2 段對 $\varepsilon$ 做泰勒展開，零階項分別和第 3、4 段抵消，剩下一階項；積分近似為「被積函數乘上區間寬度 $\varepsilon$」，誤差掃進 $O\left(\varepsilon^3\right)$。算外積、再用 $\nabla\cdot\vec{B} = 0$，得 $\vec{F} \approx m\nabla B_x = \nabla\left(\vec{m}\cdot\vec{B}\right)$（$\vec{m} = I\varepsilon^2\vec{e}_x$）。寫成 $\vec{F} = -\nabla U$，$U = -\vec{m}\cdot\vec{B}$；理想磁偶極（$\varepsilon \to 0^+$、$I \to \infty$、$I\varepsilon^2 = m$）則嚴格成立，在磁偶極所在點 $\vec{r}_0$ 取值。位能最低是 $\vec{m}$ 與 $\vec{B}$ 正平行。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 設定：邊長 ε 的正方形迴路](#1-設定邊長-ε-的正方形迴路)
- [2. 四段的受力](#2-四段的受力)
- [3. 相加：零階項抵消](#3-相加零階項抵消)
- [4. 積分近似與外積](#4-積分近似與外積)
- [5. 用散度為零整理：F ≈ ∇(m·B)](#5-用散度為零整理f--mb)
- [6. 位能、理想磁偶極與總整理](#6-位能理想磁偶極與總整理)
- [7. 一頁速查表](#7-一頁速查表)
- [8. 與後續集數的連結](#8-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本（Griffiths 4th Ed.） |
|---|---|---|
| 正方形迴路設定 | [▶ 00:00](https://youtu.be/LEBvWdQuQSs?t=0) | Prob. 6.4、Fig. 6.8（p. 270） |
| 四段受力、泰勒展開 | [▶ 02:06](https://youtu.be/LEBvWdQuQSs?t=126) | Prob. 6.4 |
| $\vec{F} \approx \nabla\left(\vec{m}\cdot\vec{B}\right)$ | [▶ 12:55](https://youtu.be/LEBvWdQuQSs?t=775) | Eq. (6.3)（p. 268） |
| 位能、理想磁偶極、整理 | [▶ 18:10](https://youtu.be/LEBvWdQuQSs?t=1090) | — |

---

## 1. 設定：邊長 ε 的正方形迴路

[▶ 00:00](https://youtu.be/LEBvWdQuQSs?t=0)

剛才（第 083 集）講完磁偶極在外加均勻靜磁場中的受力矩，現在看外加**非均勻**靜磁場中的**受力**。情況比較複雜，所以又回頭考慮比較簡單的情況（[▶ 00:00](https://youtu.be/LEBvWdQuQSs?t=0)–[▶ 01:35](https://youtu.be/LEBvWdQuQSs?t=95)）：

- 磁偶極是**正方形**封閉迴路，通穩恆電流 $I$，每邊邊長 $\varepsilon$。一用 $\varepsilon$ 這個符號，言下之意邊長很短，短到可能就是微觀尺度；而且還預備取 $\varepsilon \to 0^+$ 的極限。
- 正方形**平躺在 $yz$ 平面**，四個頂點：$\left(0, 0, 0\right)$、$\left(0, \varepsilon, 0\right)$、$\left(0, 0, \varepsilon\right)$、$\left(0, \varepsilon, \varepsilon\right)$。
- 外加非均勻靜磁場 $\vec{B}\left(\vec{r}\right)$：方向任意；除了行為良好之外，怎麼個非均勻法也任意。

四段編號與方向（封閉迴路的方向就是穩恆電流的方向）：

| 段 | 從 → 到 | 固定的座標 | 變的座標 |
|---|---|---|---|
| 1 | $\left(0, \varepsilon, 0\right) \to \left(0, \varepsilon, \varepsilon\right)$ | $x = 0$、$y = \varepsilon$ | $z: 0 \to \varepsilon$ |
| 2 | $\left(0, \varepsilon, \varepsilon\right) \to \left(0, 0, \varepsilon\right)$ | $x = 0$、$z = \varepsilon$ | $y: \varepsilon \to 0$ |
| 3 | $\left(0, 0, \varepsilon\right) \to \left(0, 0, 0\right)$ | $x = 0$、$y = 0$ | $z: \varepsilon \to 0$ |
| 4 | $\left(0, 0, 0\right) \to \left(0, \varepsilon, 0\right)$ | $x = 0$、$z = 0$ | $y: 0 \to \varepsilon$ |

用右手定則，這個電流方向對應的磁偶極沿 **$+x$ 方向**（[▶ 17:39](https://youtu.be/LEBvWdQuQSs?t=1059)）。總磁力 $\vec{F} = \vec{F}_1 + \vec{F}_2 + \vec{F}_3 + \vec{F}_4$（[▶ 02:06](https://youtu.be/LEBvWdQuQSs?t=126)）。

---

## 2. 四段的受力

[▶ 02:36](https://youtu.be/LEBvWdQuQSs?t=156)

**第 1 段**（[▶ 02:36](https://youtu.be/LEBvWdQuQSs?t=156)–[▶ 05:39](https://youtu.be/LEBvWdQuQSs?t=339)）：$d\vec{r}$ 沿箭頭方向，指向 $+z$：$d\vec{r} = dz\,\vec{e}_z$。積分從 $z = 0$ 積到 $\varepsilon$，$dz > 0$，$d\vec{r}$ 與 $\vec{e}_z$ 正平行。積分過程中 $\vec{B}$ 的方向可能會變；它是 $x, y, z$ 的函數，沿這一段 $z$ 從 $0$ 變到 $\varepsilon$，$y$ 恆為 $\varepsilon$，$x$ 恆為 $0$：

$$
\vec{F}_1 = I\int_0^\varepsilon dz\,\vec{e}_z\times\vec{B}\left(0, \varepsilon, z\right)
$$

後見之明：$\varepsilon$ 是非常短的長度尺度（一百個、十個埃），是小參數，所以對 $y = \varepsilon$ 做泰勒展開：

$$
\vec{B}\left(0, \varepsilon, z\right) = \vec{B}\left(0, 0, z\right) + \varepsilon\left.\frac{\partial\vec{B}}{\partial y}\right|_{\left(0, 0, z\right)} + O\left(\varepsilon^2\right)
$$

貢獻磁偶極的是一次方項；平方項以上是誤差項（高階項）。

**第 2 段**（[▶ 05:39](https://youtu.be/LEBvWdQuQSs?t=339)–[▶ 08:17](https://youtu.be/LEBvWdQuQSs?t=497)）：$d\vec{r}$ 指向 $-y$，和 $\vec{e}_y$ 反方向。但 $d\vec{r}$ 要寫成

$$
d\vec{r} = dy\,\vec{e}_y
$$

「千萬不要畫蛇添足在這邊加一個負號，加了負號反而錯了。」因為第二段對 $y$ 積分時，$y$ 是從比較正的數積到 $0$，所以 $dy < 0$——反方向的負號**隱藏在 $dy$ 裡面**。這一段 $z$ 恆為 $\varepsilon$、$x$ 恆為 $0$，$y$ 在變：

$$
\vec{F}_2 = I\int_\varepsilon^0 dy\,\vec{e}_y\times\vec{B}\left(0, y, \varepsilon\right),\qquad
\vec{B}\left(0, y, \varepsilon\right) = \vec{B}\left(0, y, 0\right) + \varepsilon\left.\frac{\partial\vec{B}}{\partial z}\right|_{\left(0, y, 0\right)} + O\left(\varepsilon^2\right)
$$

**第 3、4 段**（[▶ 08:17](https://youtu.be/LEBvWdQuQSs?t=497)–[▶ 09:19](https://youtu.be/LEBvWdQuQSs?t=559)）：不再細講。第 3 段對 $z$ 從比較正的數積到 $0$，$dz < 0$，反方向的負號一樣藏在 $dz$ 裡。第 3、4 段的 $\vec{B}$ 裡沒有 $\varepsilon$，不做泰勒展開：

$$
\vec{F}_3 = I\int_\varepsilon^0 dz\,\vec{e}_z\times\vec{B}\left(0, 0, z\right),\qquad
\vec{F}_4 = I\int_0^\varepsilon dy\,\vec{e}_y\times\vec{B}\left(0, y, 0\right)
$$

---

## 3. 相加：零階項抵消

[▶ 09:19](https://youtu.be/LEBvWdQuQSs?t=559)

（[▶ 09:19](https://youtu.be/LEBvWdQuQSs?t=559)–[▶ 10:54](https://youtu.be/LEBvWdQuQSs?t=654)）

- $\vec{F}_1$ 展開的零階項對 $z$ 從 $0$ 積到 $\varepsilon$；$\vec{F}_3$ 對 $z$ 從 $\varepsilon$ 積到 $0$，被積函數相同——一加剛好抵消。
- 同理 $\vec{F}_2$ 展開的零階項和 $\vec{F}_4$ 抵消。
- 四項兩兩相消，只剩 $\vec{F}_1$、$\vec{F}_2$ 的泰勒展開一階項。$\vec{F}_2$ 那一項本來寫成正號、對 $y$ 從 $\varepsilon$ 積到 $0$，改成負號、從 $0$ 積到 $\varepsilon$：

$$
\vec{F} = I\varepsilon\int_0^\varepsilon dz\,\vec{e}_z\times\left.\frac{\partial\vec{B}}{\partial y}\right|_{\left(0, 0, z\right)} - I\varepsilon\int_0^\varepsilon dy\,\vec{e}_y\times\left.\frac{\partial\vec{B}}{\partial z}\right|_{\left(0, y, 0\right)} + \text{高階項}
$$

---

## 4. 積分近似與外積

[▶ 10:54](https://youtu.be/LEBvWdQuQSs?t=654)

**積分為什麼可以做？**（[▶ 10:54](https://youtu.be/LEBvWdQuQSs?t=654)–[▶ 12:55](https://youtu.be/LEBvWdQuQSs?t=775)）沒有告訴你 $\vec{B}$ 長什麼樣子，除了行為良好之外。「我們來取巧」：$\varepsilon$ 是非常非常短的長度尺度，整個想法是以 $\varepsilon$ 為小參數展開，所以積分就等於**被積函數直接乘上積分區間的寬度 $\varepsilon$**。這樣造成的誤差，對積分本身是 $\varepsilon^2$ 的數量級，再乘上前面的 $\varepsilon$，就是 $\varepsilon^3$——**誤差都掃到高階項**：

$$
\vec{F} = I\varepsilon^2\left[\vec{e}_z\times\frac{\partial\vec{B}}{\partial y} - \vec{e}_y\times\frac{\partial\vec{B}}{\partial z}\right]_{\left(0, 0, 0\right)} + O\left(\varepsilon^3\right)
$$

**外積**（[▶ 12:55](https://youtu.be/LEBvWdQuQSs?t=775)–[▶ 14:30](https://youtu.be/LEBvWdQuQSs?t=870)）：$\vec{B} = B_x\vec{e}_x + B_y\vec{e}_y + B_z\vec{e}_z$ 對 $y$（或 $z$）偏微時，用到**直角座標系的重大特色**——三個單位向量偏微都是零，只偏微到分量。

$$
\vec{e}_z\times\frac{\partial\vec{B}}{\partial y} = -\frac{\partial B_y}{\partial y}\vec{e}_x + \frac{\partial B_x}{\partial y}\vec{e}_y,\qquad
\vec{e}_y\times\frac{\partial\vec{B}}{\partial z} = \frac{\partial B_z}{\partial z}\vec{e}_x - \frac{\partial B_x}{\partial z}\vec{e}_z
$$

（$\vec{e}_z\times\vec{e}_y = -\vec{e}_x$，$\vec{e}_z\times\vec{e}_x = \vec{e}_y$；$\vec{e}_y\times\vec{e}_z = \vec{e}_x$，$\vec{e}_y\times\vec{e}_x = -\vec{e}_z$。老師板書一度把 $\vec{e}_z$ 寫錯，「負負得正，這邊是 $\vec{e}_z$，不好意思我寫錯」，當場更正（[▶ 15:31](https://youtu.be/LEBvWdQuQSs?t=931)、[▶ 16:03](https://youtu.be/LEBvWdQuQSs?t=963)）。）

兩個 $\varepsilon$ 湊在一起變成 $\varepsilon^2$：**$I\varepsilon^2$ 就是這個邊長 $\varepsilon$ 的小正方形迴路對應的磁偶極強度** $m$（[▶ 14:30](https://youtu.be/LEBvWdQuQSs?t=870)）。

---

## 5. 用散度為零整理：F ≈ ∇(m·B)

[▶ 14:30](https://youtu.be/LEBvWdQuQSs?t=870)

合起來：

$$
\vec{F} = m\left[\left(-\frac{\partial B_y}{\partial y} - \frac{\partial B_z}{\partial z}\right)\vec{e}_x + \frac{\partial B_x}{\partial y}\vec{e}_y + \frac{\partial B_x}{\partial z}\vec{e}_z\right] + O\left(\varepsilon^3\right)
$$

同樣是 $x$ 分量，有 $\frac{\partial B_y}{\partial y}$、$\frac{\partial B_z}{\partial z}$ 兩項，都帶負號。**磁場不管是靜磁還是時變，散度一律為零**，因為自然界中還沒有找到磁荷（[▶ 15:01](https://youtu.be/LEBvWdQuQSs?t=901)）：

$$
-\frac{\partial B_y}{\partial y} - \frac{\partial B_z}{\partial z} = \frac{\partial B_x}{\partial x}
$$

於是三項都是對 $B_x$ 偏微（[▶ 16:03](https://youtu.be/LEBvWdQuQSs?t=963)–[▶ 17:06](https://youtu.be/LEBvWdQuQSs?t=1026)）：

$$
\vec{F} = m\left(\frac{\partial B_x}{\partial x}\vec{e}_x + \frac{\partial B_x}{\partial y}\vec{e}_y + \frac{\partial B_x}{\partial z}\vec{e}_z\right) + O\left(\varepsilon^3\right) \approx m\nabla B_x = \nabla\left(mB_x\right)
$$

$\varepsilon$ 很小，誤差很小，高階項忽略。$m$ 能拿進梯度裡，因為 $\vec{m}$ **不是向量場而是向量**，不是 $x, y, z$ 的函數，等於常數（[▶ 17:06](https://youtu.be/LEBvWdQuQSs?t=1026)）。

**不依賴座標軸方向**（[▶ 17:39](https://youtu.be/LEBvWdQuQSs?t=1059)–[▶ 18:10](https://youtu.be/LEBvWdQuQSs?t=1090)）：正方形平躺在 $yz$ 平面，右手定則定出的磁偶極沿 $x$ 方向，$\vec{m} = I\varepsilon^2\vec{e}_x$，這是非常特殊的方向選取。一般情況下要理解到 $mB_x$ 其實是 $\vec{m}\cdot\vec{B}\left(\vec{r}\right)$，所以

$$
\vec{F} \approx \nabla\left(\vec{m}\cdot\vec{B}\right)
$$

【課本補充】Griffiths Eq. (6.3)（p. 268）：無窮小迴路的受力 $\vec{F} = \nabla\left(\vec{m}\cdot\vec{B}\right)$。Prob. 6.4（p. 270）正是要讀者用這個方法推導：假設磁偶極是邊長 $\varepsilon$ 的無窮小正方形（不是的話就切成許多正方形），依 Fig. 6.8 選軸，沿四段計算 $\vec{F} = I\oint d\vec{l}\times\vec{B}$，並把 $\vec{B}$ 做泰勒展開，例如右邊那段 $\vec{B}\left(0, \varepsilon, z\right) \cong \vec{B}\left(0, 0, z\right) + \varepsilon\left.\frac{\partial\vec{B}}{\partial y}\right|_{\left(0, 0, z\right)}$。課本也舉例（Eq. 6.2、Figs. 6.3–6.4）：半徑 $R$ 的圓環懸在短螺線管的「邊緣場」區域，$\vec{B}$ 有徑向分量，圓環受淨向下的力 $F = 2\pi IRB\cos\theta$。

---

## 6. 位能、理想磁偶極與總整理

[▶ 18:10](https://youtu.be/LEBvWdQuQSs?t=1090)

**寫成負梯度**（[▶ 18:10](https://youtu.be/LEBvWdQuQSs?t=1090)、[▶ 18:43](https://youtu.be/LEBvWdQuQSs?t=1123)）：答案已經出來，不過故意加兩個負號，把受力寫成一個純量場的負梯度，那個純量場可以看成**位能**：

$$
\vec{F} \approx -\nabla U,\qquad U = -\vec{m}\cdot\vec{B}
$$

**理想磁偶極**（[▶ 19:16](https://youtu.be/LEBvWdQuQSs?t=1156)–[▶ 20:52](https://youtu.be/LEBvWdQuQSs?t=1252)）：真的取 $\varepsilon \to 0^+$（不只是很小）、$I \to +\infty$，而 $I\varepsilon^2 = m$ 保持常數。取這個極限，誤差項趨近於零，所以理想磁偶極的受力**確切**等於 $\nabla\left(\vec{m}\cdot\vec{B}\right)$——取完梯度後要代 $\vec{r} = \vec{0}$，因為那是這個特殊情況中理想磁偶極所在的位置。理想磁偶極為什麼一定要在原點？位在其他點 $\vec{r}_0$ 也可以：

$$
\vec{F} = \left.\nabla\left(\vec{m}\cdot\vec{B}\right)\right|_{\vec{r} = \vec{r}_0}
$$

**位能最低**（[▶ 20:52](https://youtu.be/LEBvWdQuQSs?t=1252)、[▶ 21:22](https://youtu.be/LEBvWdQuQSs?t=1282)）：$U = -\vec{m}\cdot\vec{B}$ 的最低值是 **$\vec{m}$ 與 $\vec{B}$ 正平行**的狀態。由此也看得出，小磁偶極在外加磁場中會傾向走向和外加磁場正平行的狀態。

**複習**（[▶ 21:22](https://youtu.be/LEBvWdQuQSs?t=1282)、[▶ 21:52](https://youtu.be/LEBvWdQuQSs?t=1312)）：

| 外加靜磁場 | 真實（小小的）磁偶極 | 理想磁偶極 |
|---|---|---|
| 均勻 | $\vec{F} = \vec{0}$，$\vec{\tau} = \vec{m}\times\vec{B}$（確切） | 同左（確切） |
| 非均勻 | $\vec{F} \approx \nabla\left(\vec{m}\cdot\vec{B}\right)$ | $\vec{F} = \left.\nabla\left(\vec{m}\cdot\vec{B}\right)\right|_{\vec{r}_0}$（確切） |

「這節課講到這兒為止，下節課跟大家介紹反磁現象。」

> 以下**不是逐字稿內容**，是依本集與第 4 章類比推論的補充：電偶極在非均勻電場中的受力是 $\vec{F} = \left(\vec{p}\cdot\nabla\right)\vec{E}$（Griffiths Eq. 4.5），形式和 $\nabla\left(\vec{m}\cdot\vec{B}\right)$ 不同。兩者的差別是 $\nabla\left(\vec{m}\cdot\vec{B}\right) = \left(\vec{m}\cdot\nabla\right)\vec{B} + \vec{m}\times\left(\nabla\times\vec{B}\right)$；在磁偶極所在處沒有電流（$\nabla\times\vec{B} = \vec{0}$）時兩種寫法相同。

---

## 7. 一頁速查表

| 項目 | 結果 | 關鍵一步 |
|---|---|---|
| $d\vec{r}$ 的寫法 | 第 2 段 $d\vec{r} = dy\,\vec{e}_y$（$dy < 0$） | 反向的負號藏在 $dy$，不要畫蛇添足 |
| 零階項 | 第 1、3 段，第 2、4 段兩兩抵消 | 同一被積函數、積分方向相反 |
| 積分近似 | $\int_0^\varepsilon f \approx \varepsilon f\left(0\right)$ | 誤差掃進 $O\left(\varepsilon^3\right)$ |
| 磁偶極 | $\vec{m} = I\varepsilon^2\vec{e}_x$ | 兩個 $\varepsilon$ 湊成面積 |
| 受力 | $\vec{F} \approx m\nabla B_x = \nabla\left(\vec{m}\cdot\vec{B}\right)$ | $\nabla\cdot\vec{B} = 0$：$-\partial_y B_y - \partial_z B_z = \partial_x B_x$ |
| 位能 | $U = -\vec{m}\cdot\vec{B}$，最低時 $\vec{m} \parallel \vec{B}$ | $\vec{F} = -\nabla U$ |
| 理想磁偶極 | 確切 $\vec{F} = \left.\nabla\left(\vec{m}\cdot\vec{B}\right)\right|_{\vec{r}_0}$ | $\varepsilon \to 0^+$、$I \to \infty$、$I\varepsilon^2 = m$ |

---

## 8. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 反磁現象 | 第 085 集 |
| 理想磁偶極近似 | 第六章：被磁化介質的磁向量位、束縛電流 |

---

## 附：本集一句話總結

> **邊長 $\varepsilon$ 的正方形迴路在非均勻靜磁場中，四段受力的零階項兩兩抵消，一階項經「被積函數乘寬度」與 $\nabla\cdot\vec{B} = 0$ 整理成 $\vec{F} \approx \nabla\left(\vec{m}\cdot\vec{B}\right) = -\nabla U$，$U = -\vec{m}\cdot\vec{B}$；理想磁偶極（$\varepsilon \to 0^+$、$I\varepsilon^2 = m$）則確切成立。**

---

## ⚠️ 待確認清單

（本集無待確認項。講者姓名見第 001 集。）

---

*筆記依據中興大學物理系「電磁學（二）」12-1（後半）錄影逐字稿（whisper large-v3-turbo，22:20）與課本 Griffiths Introduction to Electrodynamics 4th Ed. §6.1.2 整理。*
