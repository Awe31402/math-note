---
course: 電磁學（二）（中興大學物理系）
episode: 81
lecture: 電磁學（二）11-2 磁向量勢的多極展開(續)
date: 2021-05-14（YouTube 上傳日）
video: https://youtu.be/9Endk94Pffo
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §5.4.3（pp. 253–255，Eqs. 5.85–5.89，Problem 5.34）
---

# 第 81 集 · 電磁學（二）11-2：磁偶極矩定義與曲面無關性證明、理想磁偶極、各階散度思考題與磁偶極磁場 [▶ 影片](https://youtu.be/9Endk94Pffo)

← 上一集：[080（磁向量勢的多極展開）](080-multipole-expansion-of-vector-potential.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[082（磁偶極在外加均勻靜磁場中之受力和受力矩）](082-magnetic-dipole-force-and-torque.md) →

> **課程**：電磁學（二）（Electromagnetism II），國立中興大學物理學系 — 第 81 集
> **講者**：中興大學物理系教授（依第 52 集 `28:20` 與第 65 集 `55:00` 字幕推定為林立教授，待確認，見第 1 集）
> **來源**：YouTube 錄影逐字稿（51:10，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §5.4.3（SI 單位制）

---

## 本集概要

1. **磁偶極矩 $\vec{m} \equiv I\int_S d\vec{a}'$ 的幾何意義**：強調 $\int_S d\vec{a}'$ 是帶方向微面元的**向量和**（非純量曲面面積！），對任意三維非共面封閉載流迴路 $L$ 皆適用，僅在平面迴路配平面 $S$ 時大小才恰為面積（回歸普通物理 $\vec{m} = I A\vec{n}$）。
2. **嚴格證明「向量面積分與曲面 $S$ 之選取無關」**：由散度定理出發，透過「兩次刻意選取」（先取 $\vec{V} = T\vec{C}$，再取 $T \equiv 1$）證得任意封閉曲面 $\oint_{\partial\Omega} d\vec{a} = \vec{0}$，進而證明共享同一封閉邊界 $L$ 的任意兩曲面滿足 $\int_S d\vec{a} = \int_{S'} d\vec{a}$，徹底消除 $\vec{m}$ 定義中的選面疑慮。
3. **理想磁偶極（Ideal Magnetic Dipole）的定義與精確向量勢**：令電流 $I \to +\infty$、迴路尺度 $\sqrt{\left|\int_S d\vec{a}\right|} \to 0^+$ 而保持乘積 $m$ 恆定，定義出「有方向性的點」；區分有限迴路的遠場近似與理想磁偶極之精確式（含平移至任意點 $\vec{r}_0$ 的形式）。
4. **深刻思考題（多極展開各階散度為何各自為零？）**：留作練習驗證 $\nabla\cdot\vec{A}_{\mathrm{dip}} = 0$，並引導思考為何從 $\nabla\cdot\vec{A} = 0$ 出發所展開的每一階（磁單極、磁偶極、磁四極…）竟**各自**散度為零。
5. **磁偶極磁場 $\vec{B}_{\mathrm{dip}}$（無座標形式，Griffiths Problem 5.34）**：對 $\vec{A}_{\mathrm{dip}}$ 取旋度（提醒 $\nabla\cdot\left(\frac{\vec{e}_r}{r^2}\right) = 4\pi\,\delta^3\left(\vec{r}\right)$ 僅於 $\vec{r}\neq\vec{0}$ 時為零），導得 $\vec{B}_{\mathrm{dip}}\left(\vec{r}\right) = \frac{\mu_0}{4\pi r^3}\left[3\left(\vec{m}\cdot\vec{e}_r\right)\vec{e}_r - \vec{m}\right]$。

---

## 1. 磁偶極矩 $\vec{m}$ 的定義、幾何意義與曲面無關性

[▶ 00:00](https://youtu.be/9Endk94Pffo?t=0) 對應 Griffiths §5.4.3 Eqs. (5.85)–(5.86)（p. 253）。

### 1.1 由磁偶極項定義磁偶極矩 $\vec{m}$

承第 80 集結果，磁單極項恆為零（$\oint d\vec{r}' = \vec{0}$），磁向量勢多極展開的首個非零項（領先項）為**磁偶極項**（磁四極項因過於繁雜略過）：

$$\vec{A}_{\mathrm{dip}}\left(\vec{r}\right) = \frac{\mu_0}{4\pi}\frac{\vec{m} \times \vec{e}_r}{r^2}, \qquad \vec{m} \equiv I \int_S d\vec{a}'$$

- **量綱**：$\left[\vec{m}\right] = \text{電流}\times\text{面積}$（$\mathrm{A\cdot m^2}$）。
- **幾何警示（向量和 $\neq$ 曲面面積）** [▶ 01:37](https://youtu.be/9Endk94Pffo?t=97)：
  - 封閉載流迴路 $L$ 可在三維空間任意彎繞（未必共面），$S$ 為任意以 $L$ 為邊界的曲面，微面元 $d\vec{a}'$ 之方向與 $L$ 電流方向由**右手定則**聯繫。
  - $\int_S d\vec{a}'$ 是無窮多個有向微面元的**向量和**，其大小 $\left|\int_S d\vec{a}'\right|$ 一般**不等於**曲面 $S$ 的純量面積 $\int_S da'$（例如以平面圓周 $L$ 為邊界往下凹陷的曲面，其曲面面積大於圓面積，但向量面積分大小仍只等於平面圓面積！）。
  - **最簡單特例（平面迴路配平面 $S$）** [▶ 06:50](https://youtu.be/9Endk94Pffo?t=410)：所有 $d\vec{a}'$ 同向，向量和大小恰為平面面積 $A$，回歸普通物理之 $\vec{m} = I A \vec{n}$。

### 1.2 嚴格證明：$\int_S d\vec{a}$ 與曲面 $S$ 的選取無關

[▶ 14:02](https://youtu.be/9Endk94Pffo?t=842) 以同一封閉迴路 $L$ 為邊界的曲面有無窮多個，為何 $\vec{m} = I\int_S d\vec{a}$ 不依賴 $S$ 的選取？

1. **從散度定理出發（兩次刻意構造）**：
   對任意行為良好的向量場 $\vec{V}\left(\vec{r}\right)$ 與任意空間區域 $\Omega$（封閉邊界 $\partial\Omega$，外法線方向）：
   $$\int_\Omega \left(\nabla\cdot\vec{V}\right) d^3 r = \oint_{\partial\Omega} \vec{V}\cdot d\vec{a}$$
   - **第一次刻意**：取 $\vec{V}\left(\vec{r}\right) = T\left(\vec{r}\right)\vec{C}$，其中 $\vec{C}$ 為任意常向量場、$T\left(\vec{r}\right)$ 為任意行為良好純量場。因 $\nabla\cdot\left(T\vec{C}\right) = \left(\nabla T\right)\cdot\vec{C}$，將常向量 $\vec{C}$ 提出積分外：
     $$\vec{C}\cdot\int_\Omega \left(\nabla T\right) d^3 r = \vec{C}\cdot\oint_{\partial\Omega} T\,d\vec{a}$$
     令 $\vec{C}$ 依序取 $\vec{e}_x, \vec{e}_y, \vec{e}_z$，得向量恆等式 $\int_\Omega \left(\nabla T\right) d^3 r = \oint_{\partial\Omega} T\,d\vec{a}$。
   - **第二次刻意**：取 $T\left(\vec{r}\right) \equiv 1$（常數純量場，故 $\nabla T \equiv \vec{0}$），立得對**任意封閉曲面** $\partial\Omega$ 皆有：
     $$\oint_{\partial\Omega} d\vec{a} = \vec{0}$$

2. **合併兩張共邊界曲面 $S$ 與 $S'$** [▶ 19:45](https://youtu.be/9Endk94Pffo?t=1185)：
   設 $S$（向上凸）與 $S'$（向下凹）共享封閉邊界 $L$，兩者合起來圍成一封閉曲面 $\partial\Omega = S \cup S'$。依外法線方向套用上式：
   $$\int_{S,\,\text{外}} d\vec{a} + \int_{S',\,\text{外}} d\vec{a} = \vec{0} \implies \int_{S,\,\text{外}} d\vec{a} = -\int_{S',\,\text{外}} d\vec{a}$$
   將 $S'$ 的法向量翻轉回與 $L$ 遵循相同右手定則的方向（消去負號），即證得：
   $$\int_S d\vec{a} = \int_{S'} d\vec{a} \qquad \left(\partial S = \partial S' = L\right)$$

因此 $\vec{m}$ 的定義完全合理且與 $S$ 無關，計算時可任選最方便的曲面！

---

## 2. 理想磁偶極（Ideal Magnetic Dipole）的定義與精確表達式

[▶ 28:31](https://youtu.be/9Endk94Pffo?t=1711)

- **理想磁偶極定義**（類比理想電偶極）：將有限載流迴路取極限：
  $$I \to +\infty, \qquad \sqrt{\left|\int_S d\vec{a}\right|} \to 0^+, \qquad \text{同時保持 } m \equiv I\left|\int_S d\vec{a}\right| = \text{常數}$$
  所得之極限對象為一個「**有方向性的點**」。
- **近似 vs. 精確之辨析**：
  - 對空間有限區域內的**真實（有限大）載流迴路**：$\vec{A}\left(\vec{r}\right) \approx \frac{\mu_0}{4\pi}\frac{\vec{m}\times\vec{e}_r}{r^2}$ 為遠場近似（誤差來自被略去之磁四極項 $\sim \frac{1}{r^3}$）；
  - 對置於原點的**理想磁偶極**：$\vec{A}\left(\vec{r}\right) = \frac{\mu_0}{4\pi}\frac{\vec{m}\times\vec{e}_r}{r^2}$ 在空間除原點外處處為**精確等式**；
  - 若理想磁偶極位於任意點 $\vec{r}_0$（記 $\vec{\mathscr{r}} \equiv \vec{r} - \vec{r}_0$），由空間平移不變性得精確式：
    $$\vec{A}\left(\vec{r}\right) = \frac{\mu_0}{4\pi}\frac{\vec{m}\times\vec{e}_{\mathscr{r}}}{\mathscr{r}^2}$$

---

## 3. 課堂練習與深刻思考題：多極展開各階散度為何各自為零？

[▶ 37:14](https://youtu.be/9Endk94Pffo?t=2234)
1. **練習**：直接驗證 $\nabla\cdot\vec{A}_{\mathrm{dip}} = 0$。
2. **思考題**：我們是從散度為零的 $\vec{A}\left(\vec{r}\right) = \frac{\mu_0}{4\pi}\int\frac{\vec{J}}{\mathscr{r}}\,d^3 r'$ 出發做多極展開：
   $$\vec{A} = \vec{A}_{\mathrm{mono}} + \vec{A}_{\mathrm{dip}} + \vec{A}_{\mathrm{quad}} + \vec{A}_{\mathrm{oct}} + \cdots$$
   照理說 $\nabla\cdot\vec{A} = 0$ 只能保證各階散度的**總和**為零，為何實際上每一階（$\nabla\cdot\vec{A}_{\mathrm{dip}} = 0$、$\nabla\cdot\vec{A}_{\mathrm{quad}} = 0$、…）竟**各自單獨等於零**？（台下學生答「各項彼此獨立」，講者肯定方向正確並鼓勵同學把數學道理講清楚！）

> 以下**不是逐字稿內容**，是依冪級數線性獨立性補記的嚴格理由：第 $\ell$ 階多極勢 $\vec{A}_{\left(\ell\right)} \propto \frac{1}{r^{\ell+1}}$，取散度後 $\nabla\cdot\vec{A}_{\left(\ell\right)} \propto \frac{1}{r^{\ell+2}}$。由於不同冪次 $\left\{r^{-3}, r^{-4}, r^{-5}, \ldots\right\}$ 對任意大 $r$ 為線性獨立函數，級數和恆為零必然迫使每一階冪次的係數各自恆為零！

---

## 4. 磁偶極磁場 $\vec{B}_{\mathrm{dip}}\left(\vec{r}\right)$（Griffiths Problem 5.34）

[▶ 41:52](https://youtu.be/9Endk94Pffo?t=2512) 對應 Griffiths Problem 5.34 Eq. (5.89)（p. 255）。對 $\vec{A}_{\mathrm{dip}}\left(\vec{r}\right) = \frac{\mu_0}{4\pi}\left(\vec{m}\times\frac{\vec{e}_r}{r^2}\right)$ 取旋度：

1. **套用外積旋度乘積法則（四項消去兩項）**：
   強調 $\vec{m}$ 是一個**常向量**（非向量場，與 $x, y, z$ 無關），故 $\left(\frac{\vec{e}_r}{r^2}\cdot\nabla\right)\vec{m} = \vec{0}$ 與 $\nabla\cdot\vec{m} = 0$，剩餘兩項：
   $$\vec{B}_{\mathrm{dip}}\left(\vec{r}\right) = \frac{\mu_0}{4\pi}\left[\vec{m}\left(\nabla\cdot\frac{\vec{e}_r}{r^2}\right) - \left(\vec{m}\cdot\nabla\right)\left(\frac{\vec{e}_r}{r^2}\right)\right]$$
2. **檢視第一項（期中考考點提醒！）** [▶ 43:28](https://youtu.be/9Endk94Pffo?t=2608)：
   $\nabla\cdot\left(\frac{\vec{e}_r}{r^2}\right) = 4\pi\,\delta^3\left(\vec{r}\right)$，並非處處為零（在原點奇異發散），僅在 **$\vec{r} \neq \vec{0}$**（遠場或理想磁偶極之原點以外區域）時為零！
3. **計算第二項（於直角座標系展開，留作練習）** [▶ 45:03](https://youtu.be/9Endk94Pffo?t=2703)：
   寫成 $-\left(m_x\frac{\partial}{\partial x} + m_y\frac{\partial}{\partial y} + m_z\frac{\partial}{\partial z}\right)\left(\frac{\vec{r}}{r^3}\right) = \frac{3\left(\vec{m}\cdot\vec{e}_r\right)\vec{e}_r - \vec{m}}{r^3}$。

因此，在 $\vec{r} \neq \vec{0}$ 處：
$$\vec{B}_{\mathrm{dip}}\left(\vec{r}\right) = \frac{\mu_0}{4\pi r^3}\left[3\left(\vec{m}\cdot\vec{e}_r\right)\vec{e}_r - \vec{m}\right]$$

若理想磁偶極位於任意點 $\vec{r}_0$（$\vec{\mathscr{r}} = \vec{r} - \vec{r}_0 \neq \vec{0}$），由空間平移不變性得精確磁場：
$$\vec{B}_{\mathrm{dip}}\left(\vec{r}\right) = \frac{\mu_0}{4\pi \mathscr{r}^3}\left[3\left(\vec{m}\cdot\vec{e}_{\mathscr{r}}\right)\vec{e}_{\mathscr{r}} - \vec{m}\right]$$

（下集將交代為何在物質磁性中僅取至磁偶極項即已足夠，並討論磁偶極在外加均勻靜磁場中之受力與受力矩。）

---

## 本集重點小結

| 主題 | 核心公式 / 結論 | 關鍵要點 |
| :--- | :--- | :--- |
| 磁偶極矩定義 | $\vec{m} \equiv I\int_S d\vec{a}$ | 向量和（非純量面積）；藉 $\oint_{\partial\Omega} d\vec{a} = \vec{0}$ 證與選面 $S$ 無關 |
| 理想磁偶極勢 | $\vec{A}\left(\vec{r}\right) = \frac{\mu_0}{4\pi}\frac{\vec{m}\times\vec{e}_{\mathscr{r}}}{\mathscr{r}^2}$（$\vec{r}\neq\vec{r}_0$ 精確） | $I\to\infty$、$\sqrt{\left|\int d\vec{a}\right|}\to 0^+$、乘積 $m$ 固定 |
| 各階散度思考題 | $\nabla\cdot\vec{A}_{\mathrm{dip}} = 0$（乃至每一階各自為零） | 源於不同 $1/r$ 冪次之線性獨立性 |
| 磁偶極磁場 | $\vec{B}_{\mathrm{dip}}\left(\vec{r}\right) = \frac{\mu_0}{4\pi\mathscr{r}^3}\left[3\left(\vec{m}\cdot\vec{e}_{\mathscr{r}}\right)\vec{e}_{\mathscr{r}} - \vec{m}\right]$ | $\vec{r}\neq\vec{r}_0$ 時略去 $4\pi\,\delta^3$ 奇異項；第二項於直角座標展開計算 |
