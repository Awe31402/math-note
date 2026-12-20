---
course: 電磁學（一）（中興大學物理系）
episode: 35
lecture: 電磁學（一）12-2 Poisson 含 Laplace 方程的定解唯一性定理
date: 2020-12-01（YouTube 上傳日）
video: https://youtu.be/k0UttecLf1c
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §3.1.5–3.1.6（pp. 119–123，Example 3.1，Eqs. 3.7–3.8）、§2.5.2 Example 2.10（pp. 100–101）（PDF pp. 119–120, 138–142）
---

# 第 35 集 · 電磁學（一）12-2：邊界條件互洽性、Poisson／Laplace 方程第一與第二唯一性定理及空腔導體外部場嚴格證明 [▶ 影片](https://youtu.be/k0UttecLf1c)

← 上一集：[034（Poisson 方程與 Laplace 方程的解的性質）](034-poisson-laplace-solution-properties.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[036（導體的屏蔽效應）](036-conductor-shielding-effect.md) →

> **課程**：電磁學（一）（Electromagnetism I），國立中興大學物理學系 — 第 35 集
> **講者**：中興大學物理系教授（姓名見第 1 集待確認）
> **來源**：YouTube 錄影逐字稿（53:15，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §3.1.5–3.1.6（SI 單位制）
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 常見聽錯包括「Poisson」→ 火頌／可頌／剖頌／普宋／口頌／破送／Bosone、「Dirichlet」→ directly／DirectLite、「Neumann」→ Norma／挪一挽／Noeumann／挪一莽／浪營網／諾尼瑪、「混合型」→ 會合行、「互洽」→ 互差／互恰、「$\psi\left(\vec{r}\right)$」→ PuC／普C／普世／pc、「$\phi\left(\vec{r}\right)$」→ phi／大V／fee／P／B、「$g\left(\vec{r}\right)$」→ 基要法／GαR、「反證法」→ 反正法、「唯一性定理」→ 微信定律／第一維一、「附加常數」→ 附加場所／負加常數、「外法線」→ 外發現、「梯度」→ T度／批度、「$\epsilon_0$」→ Y0、「球對稱」→ 球隊層。板書安靜空檔（`07:00–07:58`、`12:50–13:44`、`22:20–24:23`、`25:45–26:52`、`41:55–42:31`）的雜訊與字幕組字樣為 whisper 靜音幻覺，正文略過。

> 這一集建立靜電學第三章最核心的理論支柱——**Poisson 方程（含特例 Laplace 方程）定解的唯一性定理**：開篇先強調唯一性成立的前提是**邊界條件必須自洽／互洽**，特別以格林第一公式證明 Neumann 邊界條件須滿足全域積分相容式 $\oiint_{\partial\Omega} g\,dA = \iiint_\Omega h\,d^3r$（在靜電學中正好就是高斯定律積分形式）；接著以反證法（取兩解之差 $\phi = \psi_1 - \psi_2$）先後證明**第一唯一性定理**（Dirichlet 型，藉 Laplace 極值必在邊界證出嚴格唯一 $\psi_1 = \psi_2$）與**第二唯一性定理**（Neumann 型，藉格林第一公式證出 $\nabla\phi = \vec{0}$，故 $\psi$ 唯一至差一附加常數 $C$、電場 $\vec{E} = -\nabla V$ 嚴格唯一）；最後立刻兌現唯一性定理的威力，回頭徹底解決第 30 集留下的**任意空腔導體球（三個任意）外部球對稱靜電場**難題，並推廣至多空腔、多點電荷的任意組合。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 唯一性定理的前提：邊界條件的互洽性（Consistency）](#1-唯一性定理的前提邊界條件的互洽性consistency)
  - [1.1 Dirichlet 型邊界條件的互洽要求](#11-dirichlet-型邊界條件的互洽要求)
  - [1.2 Neumann 型邊界條件的積分相容條件（與高斯定律的等價性）](#12-neumann-型邊界條件的積分相容條件與高斯定律的等價性)
- [2. 第一唯一性定理（Dirichlet 型邊界條件）](#2-第一唯一性定理dirichlet-型邊界條件)
- [3. 第二唯一性定理（Neumann 型邊界條件）與第三類思考題](#3-第二唯一性定理neumann-型邊界條件與第三類思考題)
  - [3.1 以格林第一公式證明 $\nabla\psi$ 唯一、$\psi$ 差一常數](#31-以格林第一公式證明-nablapsi-唯一psi-差一常數)
  - [3.2 靜電學中的物理解讀與混合型邊界條件思考題](#32-靜電學中的物理解讀與混合型邊界條件思考題)
- [4. 立即應用：嚴格證明第 30 集「三個任意」空腔導體的外部球對稱場](#4-立即應用嚴格證明第-30-集三個任意空腔導體的外部球對稱場)
- [5. 一頁速查表](#5-一頁速查表)
- [6. 與後續集數的連結](#6-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本（Griffiths 4th Ed.） |
|---|---|---|
| 定解概念與 Dirichlet / Neumann 邊界條件的互洽性（格林第一公式＝高斯定律） | [▶ 00:00](https://youtu.be/k0UttecLf1c?t=0) | §3.1.5（pp. 119–120） |
| 第一唯一性定理（Dirichlet 邊界條件）之反證法證明 | [▶ 13:44](https://youtu.be/k0UttecLf1c?t=824) | §3.1.5（pp. 120–121） |
| 第二唯一性定理（Neumann 邊界條件）之格林第一公式證明與靜電詮釋 | [▶ 24:23](https://youtu.be/k0UttecLf1c?t=1463) | §3.1.5–3.1.6（pp. 121–123） |
| 混合型邊界條件思考題；唯一性定理的威力 | [▶ 38:38](https://youtu.be/k0UttecLf1c?t=2318) | §3.1.5（p. 120） |
| 回解第 30 集空腔導體「三個任意」難題與多空腔推廣 | [▶ 42:31](https://youtu.be/k0UttecLf1c?t=2551) | §2.5.2 Ex. 2.10（pp. 100–101）、§3.1.6 |

---

## 1. 唯一性定理的前提：邊界條件的互洽性（Consistency）

[▶ 00:00](https://youtu.be/k0UttecLf1c?t=0)

承接第 34 集所建立的 **Poisson 方程**（當 $h\left(\vec{r}\right) \equiv 0$ 時退化為 **Laplace 方程**）：
$$
\nabla^2 \psi\left(\vec{r}\right) = h\left(\vec{r}\right), \qquad \vec{r} \in \Omega
$$
其中 $h\left(\vec{r}\right)$ 為給定已知函數，$\psi\left(\vec{r}\right)$ 為未知待解函數；所有特解中**同時滿足邊界條件**者稱為**定解**。

- **首要前提**：在談論「定解是否唯一」之前，邊界條件絕不可隨便亂給，必須**自洽／互洽（self-consistent）**——若邊界條件彼此矛盾或與方程式矛盾，整個問題根本不成立，更談不上唯一性。

### 1.1 Dirichlet 型邊界條件的互洽要求

[▶ 02:08](https://youtu.be/k0UttecLf1c?t=128)

- **Dirichlet 型邊界條件**：給定待解函數在整個邊界 $\partial\Omega$ 上每一點的函數值 $\left.\psi\left(\vec{r}\right)\right|_{\partial\Omega} = f\left(\vec{r}\right)$。
- **不互洽反例**：在靜電學問題（$\psi = V$）中，若邊界 $\partial\Omega$（或其一部分）屬於已達靜電平衡的**導體表面**，則該處必為**等靜電勢面**；此時若給定的邊界值 $f\left(\vec{r}\right)$ 在導體表面上隨位置變來變去，便直接自相矛盾。

### 1.2 Neumann 型邊界條件的積分相容條件（與高斯定律的等價性）

[▶ 03:42](https://youtu.be/k0UttecLf1c?t=222)

- **Neumann 型邊界條件**：給定待解函數沿邊界外法線方向的方向導數 $\left.\dfrac{\partial\psi}{\partial n}\right|_{\partial\Omega} = g\left(\vec{r}\right)$。
- **為何 Neumann 條件不能亂給？（由格林第一公式導出全域限制）**：
  回顧第 34 集證明的**格林第一公式（Green's first identity）**：
  $$
  \iiint_\Omega \left[u\left(\nabla^2 v\right) + \left(\nabla u\right)\cdot\left(\nabla v\right)\right] d^3r = \oiint_{\partial\Omega} u\left(\nabla v\right)\cdot d\vec{A}
  $$
  令 $u\left(\vec{r}\right) \equiv 1$（常數函數，無限次可偏導且 $\nabla u \equiv \vec{0}$），並令 $v\left(\vec{r}\right) = \psi\left(\vec{r}\right)$ 代入：
  - 左側第二項因 $\nabla u = \vec{0}$ 消失，僅剩 $\iiint_\Omega \nabla^2\psi\,d^3r = \iiint_\Omega h\left(\vec{r}\right) d^3r$。
  - 右側因 $\left(\nabla\psi\right)\cdot d\vec{A} = \dfrac{\partial\psi}{\partial n}\,dA = g\left(\vec{r}\right)dA$，故得**必成立的相容條件**：
    $$
    \oiint_{\partial\Omega} g\left(\vec{r}\right) dA = \iiint_\Omega h\left(\vec{r}\right) d^3r
    $$
  因為 $h\left(\vec{r}\right)$ 事先給定已知，右側數值已固定；若隨意給定 $g\left(\vec{r}\right)$ 使等式不成立，問題即「自打嘴巴」、無解可言！
- **靜電學中的物理意義**（[▶ 10:05](https://youtu.be/k0UttecLf1c?t=605)）：
  代入靜電學對應關係 $\psi\left(\vec{r}\right) = V\left(\vec{r}\right)$、$h\left(\vec{r}\right) = -\dfrac{\rho\left(\vec{r}\right)}{\epsilon_0}$ 與 $\nabla V = -\vec{E}$：
  $$
  \oiint_{\partial\Omega} \left(-\vec{E}\right)\cdot d\vec{A} = \iiint_\Omega \left(-\frac{\rho}{\epsilon_0}\right) d^3r \iff \oiint_{\partial\Omega} \vec{E}\cdot d\vec{A} = \frac{1}{\epsilon_0}\iiint_\Omega \rho\left(\vec{r}\right) d^3r
  $$
  這條相容條件**正是靜電學的高斯定律積分形式**！若亂給 Neumann 邊界條件，等於直接違反高斯定律。

---

## 2. 第一唯一性定理（Dirichlet 型邊界條件）

[▶ 13:44](https://youtu.be/k0UttecLf1c?t=824)

- **定理敘述**：在給定已知 $h\left(\vec{r}\right)$（於 $\Omega$ 內）與互洽的 **Dirichlet 型邊界條件** $\left.\psi\left(\vec{r}\right)\right|_{\partial\Omega} = f\left(\vec{r}\right)$ 下，Poisson 方程（含 Laplace 方程）$\nabla^2\psi = h$ 的定解**嚴格唯一**。
- **證明（反證法）**：
  1. 假設存在兩個定解 $\psi_1\left(\vec{r}\right)$ 與 $\psi_2\left(\vec{r}\right)$，皆滿足：
     $$
     \begin{cases}
     \nabla^2\psi_1 = h, & \left.\psi_1\right|_{\partial\Omega} = f \\
     \nabla^2\psi_2 = h, & \left.\psi_2\right|_{\partial\Omega} = f
     \end{cases}
     $$
  2. 定義兩定解之差（純數學輔助函數，此時暫時不管其物理意義）：
     $$
     \phi\left(\vec{r}\right) \equiv \psi_1\left(\vec{r}\right) - \psi_2\left(\vec{r}\right)
     $$
  3. **驗證 $\phi$ 滿足 Laplace 方程**：由拉普拉斯算符 $\nabla^2$ 的線性性質，
     $$
     \nabla^2\phi = \nabla^2\psi_1 - \nabla^2\psi_2 = h\left(\vec{r}\right) - h\left(\vec{r}\right) = 0 \qquad \left(\vec{r} \in \Omega\right)
     $$
  4. **驗證 $\phi$ 的邊界值**（[▶ 19:01](https://youtu.be/k0UttecLf1c?t=1141)）：在邊界 $\partial\Omega$ 的每一點上，
     $$
     \left.\phi\right|_{\partial\Omega} = \left.\psi_1\right|_{\partial\Omega} - \left.\psi_2\right|_{\partial\Omega} = f - f = 0
     $$
  5. **套用 Laplace 方程的極值性質**（見第 34 集）：
     - 因為 $\phi$ 滿足 Laplace 方程，其極大值與極小值**必定出現在邊界 $\partial\Omega$ 上**。
     - 但 $\phi$ 在整個邊界 $\partial\Omega$ 上恆為 $0$，意味著 $\max\phi = 0$ 且 $\min\phi = 0$。
     - 極大值與極小值同為 $0$ 的函數毫無變動空間，被迫只能是零函數：
       $$
       \phi\left(\vec{r}\right) \equiv 0 \quad \forall \vec{r} \in \Omega \implies \psi_1\left(\vec{r}\right) \equiv \psi_2\left(\vec{r}\right)
       $$
     得證！

---

## 3. 第二唯一性定理（Neumann 型邊界條件）與第三類思考題

### 3.1 以格林第一公式證明 $\nabla\psi$ 唯一、$\psi$ 差一常數

[▶ 24:23](https://youtu.be/k0UttecLf1c?t=1463)

- **定理敘述**：在給定已知 $h\left(\vec{r}\right)$（於 $\Omega$ 內）與互洽的 **Neumann 型邊界條件** $\left.\dfrac{\partial\psi}{\partial n}\right|_{\partial\Omega} = g\left(\vec{r}\right)$ 下，Poisson 方程（含 Laplace 方程）的任何兩個定解 $\psi_1, \psi_2$ 至多相差一個未知常數 $C$（亦即**梯度 $\nabla\psi$ 嚴格唯一**）。
- **證明（反證法＋格林第一公式）**（[▶ 26:52](https://youtu.be/k0UttecLf1c?t=1612)）：
  1. 假設 $\psi_1, \psi_2$ 均為定解，定義 $\phi\left(\vec{r}\right) \equiv \psi_1\left(\vec{r}\right) - \psi_2\left(\vec{r}\right)$，則：
     $$
     \nabla^2\phi = h - h = 0 \quad \left(\vec{r} \in \Omega\right), \qquad \left.\frac{\partial\phi}{\partial n}\right|_{\partial\Omega} = g - g = 0
     $$
  2. 在**格林第一公式**中取 $u = v = \phi$：
     $$
     \iiint_\Omega \left[\phi\left(\nabla^2\phi\right) + \left|\nabla\phi\right|^2\right] d^3r = \oiint_{\partial\Omega} \phi\left(\nabla\phi\right)\cdot d\vec{A} = \oiint_{\partial\Omega} \phi\,\frac{\partial\phi}{\partial n}\,dA
     $$
  3. 逐項代入已知條件：
     - 左側第一項因 $\nabla^2\phi = 0$ 歸零。
     - 右側面積分因 $\left.\dfrac{\partial\phi}{\partial n}\right|_{\partial\Omega} = 0$ 歸零。
     故簡化為：
     $$
     \iiint_\Omega \left|\nabla\phi\left(\vec{r}\right)\right|^2 d^3r = 0
     $$
  4. 因為被積函數 $\left|\nabla\phi\right|^2 \ge 0$ 處處非負，一群非負實數相加（積分）等於 $0$，唯有每一點都嚴格等於 $0$：
     $$
     \left|\nabla\phi\left(\vec{r}\right)\right|^2 \equiv 0 \implies \nabla\phi\left(\vec{r}\right) \equiv \vec{0} \implies \phi\left(\vec{r}\right) = C \quad \left(\text{未知常數}\right)
     $$
  5. 至此所有 Neumann 條件已用盡，無法證明 $C = 0$，因此結論為：
     $$
     \psi_1\left(\vec{r}\right) - \psi_2\left(\vec{r}\right) = C, \qquad \nabla\psi_1\left(\vec{r}\right) = \nabla\psi_2\left(\vec{r}\right)
     $$
     講者笑稱第二唯一性在最原始的 $\psi$ 層次上「打了一點點折扣」，真正的嚴格唯一體現在**取梯度 $\nabla\psi$ 之後**。

### 3.2 靜電學中的物理解讀與混合型邊界條件思考題

[▶ 34:43](https://youtu.be/k0UttecLf1c?t=2083)

- **為何「打折」在靜電學裡完全天經地義？**
  - Neumann 邊界條件在邊界上給定的不是靜電勢 $V$ 本身，而是 $\dfrac{\partial V}{\partial n} = -\vec{n}\cdot\vec{E}$（實質上就是**靜電場的法向分量**）。
  - 因此唯一性自然只鎖定到 $\nabla V$（即**靜電場 $\vec{E} = -\nabla V$ 嚴格唯一**），而靜電勢 $V$ 留下一未知附加常數 $C$。
  - 這毫不令人意外：靜電勢的絕對數值本就沒有物理意義、先天就帶有任意附加常數，真正關鍵的物理量**靜電場 $\vec{E}$ 已經嚴格唯一**！

- **課後思考題（第三唯一性定理：混合型邊界條件）**（[▶ 38:38](https://youtu.be/k0UttecLf1c?t=2318)）：
  > 若邊界條件屬於第三類**混合型（mixed）**（邊界一部分給 Dirichlet、其餘部分給 Neumann），Poisson／Laplace 方程的定解會唯一到什麼程度？
  - 以下**不是逐字稿內容**，是依格林第一公式推論的：
    設邊界拆為 $\partial\Omega = S_D \cup S_N$（其中 $S_D$ 非空，給定 $\psi$；$S_N$ 給定 $\partial\psi/\partial n$）。對差函數 $\phi = \psi_1 - \psi_2$ 仍有 $\nabla^2\phi = 0$，且在 $S_D$ 上 $\phi = 0$、在 $S_N$ 上 $\partial\phi/\partial n = 0$，故格林第一公式右側邊界積分 $\oiint_{\partial\Omega} \phi\frac{\partial\phi}{\partial n}\,dA = \iint_{S_D} 0\cdot\frac{\partial\phi}{\partial n}\,dA + \iint_{S_N} \phi\cdot 0\,dA = 0$。於是同樣得 $\nabla\phi \equiv \vec{0} \implies \phi = C$；再因非空的 $S_D$ 上滿足 $\phi = 0$，迫使常數 $C = 0$。因此混合型邊界條件下，**$\psi$ 本身即嚴格唯一**（不差常數）！

---

## 4. 立即應用：嚴格證明第 30 集「三個任意」空腔導體的外部球對稱場

[▶ 41:42](https://youtu.be/k0UttecLf1c?t=2502)

講者拋出問題：「證明定解唯一到底對解靜電學有什麼好處？」——答案**立刻兌現**：回頭徹底解決第 30 集（Griffiths Example 2.10）留下來無法證明的難題！

- **回顧兩種情況（兩個半徑同為 $R$ 的原電中性正圓球形導體）**：
  - **情況一（高度球對稱）**：同心球形空腔，球心放一點電荷 $+q$（$q > 0$）。內壁感應 $-q$、外表面推去 $+q$，由球對稱知球外靜電場為球對稱場 $\vec{E} = \dfrac{q}{4\pi\epsilon_0 r^2}\vec{e}_r$。
  - **情況二（「三個任意」破壞對稱）**：空腔**形狀任意**、**位置任意**、$+q$ 在空腔內的**擺放地點任意**。原球對稱徹底破壞，先前無法論證為何球外電場仍與情況一完全相同。

- **以唯一性定理嚴格證明**（[▶ 46:10](https://youtu.be/k0UttecLf1c?t=2770)）：
  1. **主觀選取求解區域 $\Omega$**：取兩球座標原點於各自球心，令 $\Omega$ 為**導體球外部的整個區域**（$r > R$，一路延伸至無窮遠），球內部暫且不管！
  2. **檢查方程式**：在情況一與情況二中，點電荷 $+q$ 都在空腔內，所有感應電荷 $-q, +q$ 都在導體表面，故在整個外部區域 $\Omega$ 內**處處 $\rho = 0$**，兩者都滿足完全相同的 **Laplace 方程** $\nabla^2 V = 0$。
  3. **檢查邊界條件**：兩者達靜電平衡後，各自的外球面 $r = R$ 均為**等靜電勢面**（且無窮遠 $V = 0$），在邊界 $\partial\Omega$ 上滿足同樣形式的 Dirichlet 邊界條件。
  4. **套用第一唯一性定理**：既然情況一與情況二在 $\Omega$ 內滿足完全相同的基本方程與邊界條件，則兩者在球外 $\Omega$ 的靜電勢 $V\left(\vec{r}\right)$（從而負梯度靜電場 $\vec{E} = -\nabla V$）必定一模一樣——故情況二球外靜電場**嚴格呈球對稱分布**！
  - `【課本補充】` Griffiths §3.1.6（pp. 121–123）將「已知各導體總電量（此處外表面淨電量 $+q$）與各導體各自等勢（不必預先知道其具體電勢常數值）」的情況獨立列為課本版的**導體第二唯一性定理（Second Uniqueness Theorem）**：對差場 $\vec{E}_3 = \vec{E}_1 - \vec{E}_2$ 應用 $\nabla\cdot\left(V_3\vec{E}_3\right) = -\left|\vec{E}_3\right|^2$ 與散度定理，並將常數 $V_3$ 提出每個導體表面積分外配 $\oiint \vec{E}_3\cdot d\vec{A} = 0$，即證得 $\vec{E}_3 \equiv \vec{0}$。此論證可補齊「外球面電勢常數 $V_0$ 事先是否必相等」的嚴格細節。

- **驚人的任意多空腔推廣**（[▶ 50:50](https://youtu.be/k0UttecLf1c?t=3050)）：
  只要空腔（不論挖幾個、形狀與位置多任意）內部所有電荷的**代數總和仍為 $+q$**，球外靜電場**絲毫不變**，始終維持與情況一完全相同的球對稱場！課堂舉例如下：
  - 單一任意空腔內放 $+2q$ 與 $-q$；或放 $+3q, -4q, +2q$（總和皆 $+q$）。
  - 挖**兩個**任意空腔：其一放 $+2q$、另一放 $-q$；或其一放 $\left(+4q, -2q\right)$、另一放 $-q$。
  - 挖**三個**任意空腔：分別放 $+3q, +2q, -4q$；或分別放 $+3q$、$+2q$、$\left(+3q, -7q\right)$（總和 $3+2+3-7 = +1q$）。

---

## 5. 一頁速查表

| 項目 | 公式 / 結論 | 備註 |
|---|---|---|
| 邊界條件互洽前提（Dirichlet） | 導體表面處須給定常數 $V$ | 不互洽則問題本身不成立 |
| 邊界條件互洽前提（Neumann） | $\oiint_{\partial\Omega} g\,dA = \iiint_\Omega h\,d^3r$ | 格林第一公式取 $u\equiv 1$；靜電學中即高斯定律積分式 |
| 第一唯一性定理（Dirichlet） | $\nabla^2\psi = h,\ \left.\psi\right|_{\partial\Omega} = f \implies \psi$ **嚴格唯一** | 差函數 $\phi$ 滿足 Laplace 且 $\left.\phi\right|_{\partial\Omega}=0 \implies$ 極值皆 $0 \implies \phi\equiv 0$ |
| 第二唯一性定理（Neumann） | $\nabla^2\psi = h,\ \left.\frac{\partial\psi}{\partial n}\right|_{\partial\Omega} = g \implies \nabla\psi$ **唯一**，$\psi_1-\psi_2 = C$ | 格林第一公式取 $u=v=\phi \implies \iiint\left|\nabla\phi\right|^2 d^3r = 0$ |
| 靜電學解讀（第二唯一性） | $\vec{E} = -\nabla V$ 嚴格唯一；$V$ 差一附加常數 $C$ | 靜電勢零點本就任意，物理場已唯一 |
| 空腔導體球外部場（Ex. 2.10） | 不論空腔數目、形狀、位置與電荷分布，只要內部總電量為 $+q$，球外場恆為球對稱 $\dfrac{q}{4\pi\epsilon_0 r^2}\vec{e}_r$ | 唯一性定理於外部區 $\Omega = \left\{r>R\right\}$ 直接得證 |

---

## 6. 與後續集數的連結

- **導體的屏蔽效應（第 36 集）**：本集下課前講者預告下節將再拋出一道思考題並系統闡述**導體的靜電屏蔽效應**（內對外屏蔽、外對內屏蔽與接地與否的差別）。
- **變數分離求解 Laplace 方程與虛像法（第 37–49 集）**：唯一性定理賦予「只要湊出（或猜出、或以虛像電荷構造出）一個滿足 PDE 與全部邊界條件的解，它就是唯一正解」的合法通行證——這正是後續變數分離法與第 49 集虛像法的理論基石。
