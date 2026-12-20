---
course: 電磁學（二）（中興大學物理系）
episode: 57
lecture: 電磁學（二）3-2 最一般的靜電學方程
date: 2021-03-11（YouTube 上傳日）
video: https://youtu.be/EzCoRRw9ENM
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §4.3.2（pp. 183–184）、§4.4.1（pp. 185–187，Eqs. 4.30–4.34）（PDF pp. 202–206）
---

# 第 57 集 · 電磁學（二）3-2：各向異性張量本徵主軸、八類介質與最一般靜電學方程，以及「最簡單介質在邊界處 $\nabla\times\vec{D}\neq\vec{0}$」警示 [▶ 影片](https://youtu.be/EzCoRRw9ENM)

← 上一集：[056（描述介質電性的宏觀參數）](056-macroscopic-parameters-of-dielectrics.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[058（最簡單的介質之性質）](058-simplest-dielectric-properties.md) →

> **課程**：電磁學（二）（Electromagnetism II），國立中興大學物理學系 — 第 57 集
> **講者**：中興大學物理系教授（依第 52 集 `28:20` 字幕推定為林立教授，待確認，見第 1 集）
> **來源**：YouTube 錄影逐字稿（51:37，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §4.3.2、§4.4.1（SI 單位制）
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 常見聽錯包括「各向同性／各向異性」→ 各項同性／各項異性／各向中心、「電極化率 $\chi_e$」→ 開義／開一／開1／開機／Ki1、「介電常數 $\epsilon, \epsilon_r$」→ Y／YR／Y2／yr、「實對稱方陣」→ 十對稱方陣／三接十對稱方正、「本徵值／本徵向量」→ 本徵值／本質、「二階張量」→ 二階照亮／二階帳量／二階長的、「單位二階張量」→ 單位二階賬量、「電位移向量場 $\vec{D}$」→ 大低／大地／大滴／大梯、「$\rho_f, \rho_b$」→ Role 3／Row Free／Rule B、「旋度」→ 旋渡／神度、「界（交界）面」→ 見面、「物理數學四」→ 物理數學4。板書安靜空檔（`18:10–18:53`、`32:00–33:48`、`37:15–40:58`、`47:09`）的雜訊與字幕組字樣為 whisper 靜音幻覺，正文略過。

> 這一集徹底梳理介質靜電學的宏觀理論架構：（1）承接第 56 集的電極化率二階張量 $\overleftrightarrow{\chi}_e$，引入**實對稱方陣必有三個實本徵值與三個兩兩正交本徵主軸**定理，並完整分類「線性／非線性 $\times$ 均勻／非均勻 $\times$ 各向同性／各向異性」共 **8 種介質組合**（附帶三年前的「線性均勻各向異性介質中 $\nabla\times\vec{P}$ 是否必為零」考古題與單位二階張量 $\overleftrightarrow{1}$）；（2）區分**最一般的靜電學方程**（兩種等價寫法：$\nabla\cdot\vec{E}=\rho_{\text{total}}/\epsilon_0$ 或 $\nabla\cdot\vec{D}=\rho_f$，皆配 $\nabla\times\vec{E}=\vec{0}$，無條件適用於真空與**任意**介質）與**僅適用於最簡單介質（線性均勻各向同性）內部**的特化方程（$\nabla\cdot\vec{E}=\rho_f/\epsilon$、$\nabla\times\vec{D}=\vec{0}$）；（3）壓軸重申極易踩雷的陷阱：即使是最簡單介質，在**介質與真空的交界面 $\partial\Omega$ 上**因 $\vec{P}$ 不連續跳躍，**$\nabla\times\vec{P}\neq\vec{0}$ 且 $\nabla\times\vec{D}\neq\vec{0}$**，務必養成「分段標明適用區域（$\vec{r}\in\Omega$ vs. $\vec{r}\notin\Omega$）」的寫作習慣！

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 各向異性張量 $\overleftrightarrow{\chi}_e$ 之本徵主軸與八類介質組合](#1-各向異性張量-overleftrightarrowchi_e-之本徵主軸與八類介質組合)
  - [1.1 實對稱方陣的本徵值與正交本徵方向](#11-實對稱方陣的本徵值與正交本徵方向)
  - [1.2 介質電性的 $2^3 = 8$ 種排列組合、考古題與單位二階張量 $\overleftrightarrow{1}$](#12-介質電性的-23--8-種排列組合考古題與單位二階張量-overleftrightarrow1)
- [2. 最一般的靜電學方程（兩種等價寫法）vs. 最簡單介質特例](#2-最一般的靜電學方程兩種等價寫法vs-最簡單介質特例)
- [3. 關鍵邊界警示：最簡單介質在邊界 $\partial\Omega$ 上 $\nabla\times\vec{D} \neq \vec{0}$](#3-關鍵邊界警示最簡單介質在邊界-partialomega-上-nablatimesvecd-neq-vec0)
- [4. 一頁速查表](#4-一頁速查表)
- [5. 與後續集數的連結](#5-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本（Griffiths 4th Ed.） |
|---|---|---|
| 各向異性 $\overleftrightarrow{\chi}_e$、實對稱方陣之實本徵值與正交主軸 | [▶ 00:00](https://youtu.be/EzCoRRw9ENM?t=0) | §4.1.2 Eq. 4.3（p. 169 類比） |
| 8 類介質組合檢視 $\nabla\times\vec{P}$、三年前考古題與單位二階張量 $\overleftrightarrow{1}$ | [▶ 06:51](https://youtu.be/EzCoRRw9ENM?t=411) | §4.4.1 Eqs. 4.30–4.34（pp. 185–186） |
| 最一般靜電學方程（兩種寫法皆適用真空與一切介質）vs. 最簡單介質方程 | [▶ 18:23](https://youtu.be/EzCoRRw9ENM?t=1103) | §4.3.1–4.3.2, §4.4.1 |
| 最簡單介質內部 $\nabla\times\vec{D} = \vec{0}$ 但介面 $\partial\Omega$ 不為零；分段寫法好習慣 | [▶ 40:58](https://youtu.be/EzCoRRw9ENM?t=2458) | §4.3.2–4.3.3（pp. 184–185） |

---

## 1. 各向異性張量 $\overleftrightarrow{\chi}_e$ 之本徵主軸與八類介質組合

### 1.1 實對稱方陣的本徵值與正交本徵方向

[▶ 00:00](https://youtu.be/EzCoRRw9ENM?t=0)

- 在一般**各向異性（anisotropic）**介質中，電極化率 $\overleftrightarrow{\chi}_e$ 是二階張量（$3\times 3$ 實方陣，九個分量未必對角化、可全不為零），因此一般而言 $\vec{P} = \epsilon_0\overleftrightarrow{\chi}_e\vec{E}$ 的方向與 $\vec{E}$ **不一致**。
- **何時 $\vec{P}$ 與 $\vec{E}$ 仍同方向？** 當 $\vec{E}$ 恰好指向方陣 $\chi_e$ 的某一個**本徵向量（eigenvector）**方向時，$\overleftrightarrow{\chi}_e\vec{E} = \lambda\vec{E}$，即 $\vec{P} = \epsilon_0\lambda\vec{E}$！
- **實對稱方陣定理**（[▶ 02:36](https://youtu.be/EzCoRRw9ENM?t=156)，證明見講者《物理數學四》）：
  對任何 $N \ge 2$，一個 $N\times N$ 的**實對稱方陣（real symmetric matrix）**必滿足：
  1. 恰有 $N$ 個**實數**本徵值（此處 $N = 3$：$\lambda_1, \lambda_2, \lambda_3 \in \mathbb{R}$，未必彼此相等）。
  2. 對應有 $N$ 個**兩兩相互正交的本徵方向**（物理上稱主軸，principal axes）。
  - 當 $\vec{E}$ 沿第 $k$ 個主軸時，$\vec{P} \parallel \vec{E}$ 且比例係數為 $\epsilon_0\lambda_k$（$\lambda_k$ 越大代表該軸越容易極化）；若 $\vec{E}$ 不沿任何主軸，則 $\vec{P}$ 與 $\vec{E}$ 必不同向。

### 1.2 介質電性的 $2^3 = 8$ 種排列組合、考古題與單位二階張量 $\overleftrightarrow{1}$

[▶ 06:51](https://youtu.be/EzCoRRw9ENM?t=411)

絕緣介質電性有三組獨立性質：
- **線性（linear）** vs. **非線性（nonlinear）**：$\chi_e$ 是否依賴總電場 $\vec{E}$；
- **均勻（homogeneous）** vs. **非均勻（inhomogeneous）**：$\chi_e$ 是否依賴空間座標 $\left(x, y, z\right)$；
- **各向同性（isotropic）** vs. **各向異性（anisotropic）**：$\chi_e$ 是純數還是二階張量。

三者排列組合共有 **$2^3 = 8$ 種可能**：

| 類型範例 | $\chi_e$ 的數學形態 | $\nabla\times\vec{P}$ 與 $\nabla\times\vec{D}$ 行為 |
|---|---|---|
| **最簡單**：線性＋均勻＋各向同性 | 純常數（不依賴 $\vec{E}$ 或 $\vec{r}$，非張量） | 介質內部 $\nabla\times\vec{P} = \epsilon_0\chi_e\left(\nabla\times\vec{E}\right) = \vec{0} \implies \nabla\times\vec{D} = \vec{0}$ |
| **最複雜**：非線性＋非均勻＋各向異性 | 二階張量函數 $\overleftrightarrow{\chi}_e\left(\vec{E}\left(\vec{r}\right), \vec{r}\right)$ | $\nabla\times\vec{P} \neq \vec{0}$，$\nabla\times\vec{D} \neq \vec{0}$ |
| 中間例 A：線性＋各向同性＋**非均勻** | 純量空間函數 $\chi_e\left(\vec{r}\right)$ | $\nabla\times\left(\epsilon_0\chi_e\vec{E}\right) = \epsilon_0\left(\nabla\chi_e\right)\times\vec{E} \neq \vec{0}$（一般不為零） |
| 中間例 B：線性＋均勻＋**各向異性** | 常數二階張量（9 個純常數元素） | 見下方**三年前考古題** |

- **三年前考古題**（[▶ 12:37](https://youtu.be/EzCoRRw9ENM?t=757)）：
  > 若介質為**線性、均勻、但各向異性**（$\overleftrightarrow{\chi}_e$ 的九個分量皆為常數），請分析 $\nabla\times\vec{P}$ 是否必定為 $\vec{0}$？
  - 以下**不是逐字稿內容**，是依向量微積分推論的：
    **不一定為零！** 舉具體反例：設對角張量 $\chi_{xx} \neq \chi_{yy}$，取滿足 $\nabla\times\vec{E} = \vec{0}$ 的非均勻靜電場 $\vec{E} = -\nabla\left(-xy\right) = y\vec{e}_x + x\vec{e}_y$，則 $\vec{P} = \epsilon_0\left(\chi_{xx} y\,\vec{e}_x + \chi_{yy} x\,\vec{e}_y\right)$，其旋度 $z$ 分量為 $\left(\nabla\times\vec{P}\right)_z = \epsilon_0\left(\chi_{yy} - \chi_{xx}\right) \neq 0$！故單純各向異性即足以破壞 $\nabla\times\vec{P} = \vec{0}$。

- **各向異性時的單位二階張量 $\overleftrightarrow{1}$**（[▶ 15:40](https://youtu.be/EzCoRRw9ENM?t=940)）：
  由於 $\epsilon = \epsilon_0\left(1 + \chi_e\right)$ 與 $\epsilon_r = \epsilon/\epsilon_0 = 1 + \chi_e$，當 $\overleftrightarrow{\chi}_e$ 為二階張量時，式中的純數 $1$ 必須改寫為**單位二階張量 $\overleftrightarrow{1}$**（對應 $3\times 3$ 單位矩陣 $I_3 = \operatorname{diag}\left(1, 1, 1\right)$）：
  $$
  \overleftrightarrow{\epsilon} = \epsilon_0\left(\overleftrightarrow{1} + \overleftrightarrow{\chi}_e\right), \qquad \overleftrightarrow{\epsilon}_r = \overleftrightarrow{1} + \overleftrightarrow{\chi}_e
  $$
  因此掌握 $\chi_e$ 即同時掌握 $\epsilon$ 與 $\epsilon_r$ 三個宏觀參數。

---

## 2. 最一般的靜電學方程（兩種等價寫法）vs. 最簡單介質特例

[▶ 18:23](https://youtu.be/EzCoRRw9ENM?t=1103)

「最一般」指在靜場範圍內**無條件適用於真空以及一切介質（不論線性／非線性、均勻／非均勻、各向同性／各向異性）**。

| 層級 | 適用範圍 | 方程組 |
|---|---|---|
| **最一般靜電學方程（寫法一）** | 真空＋**任意介質**（老天爺觀點） | $\nabla\cdot\vec{E} = \dfrac{\rho_{\text{total}}}{\epsilon_0} = \dfrac{\rho_f + \rho_b}{\epsilon_0}$，$\quad \nabla\times\vec{E} = \vec{0}$ |
| **最一般靜電學方程（寫法二）** | 真空＋**任意介質**（人類可控源觀點） | $\nabla\cdot\vec{D} = \rho_f$，$\quad \nabla\times\vec{E} = \vec{0}$（其中 $\vec{D} \equiv \epsilon_0\vec{E} + \vec{P}$） |
| **最簡單介質特化方程** | **僅限**線性均勻各向同性介質**內部**（含真空） | $\nabla\cdot\vec{E} = \dfrac{\rho_f}{\epsilon},\ \nabla\times\vec{E} = \vec{0}$ **或** $\nabla\cdot\vec{D} = \rho_f,\ \nabla\times\vec{D} = \vec{0}$ |

- **為何寫法二（含 $\vec{D}$）同樣適用於任意介質與真空？**（[▶ 24:39](https://youtu.be/EzCoRRw9ENM?t=1479)）：
  1. 從寫法一推導寫法二只用到 $\rho_b = -\nabla\cdot\vec{P}$ 與定義 $\vec{D} \equiv \epsilon_0\vec{E} + \vec{P}$，全程**完全沒有依賴**介質線性、均勻或各向同性！
  2. **真空是最無聊的介質**：在真空中處處 $\vec{P} \equiv \vec{0}$、$\chi_e = 0$、$\rho_b = 0$、$\rho_f = \rho_{\text{total}}$、$\epsilon = \epsilon_0$、$\vec{D} = \epsilon_0\vec{E}$，寫法二自動還原為真空靜電學方程！

---

## 3. 關鍵邊界警示：最簡單介質在邊界 $\partial\Omega$ 上 $\nabla\times\vec{D} \neq \vec{0}$

[▶ 40:58](https://youtu.be/EzCoRRw9ENM?t=2458)

設有一塊有限大小的**最簡單（線性、均勻、各向同性）**介質佔據空間區域 $\Omega$，外部為真空。
- **在介質內部（$\vec{r} \in \Omega$）**：$\epsilon$ 為純常數 $\implies \nabla\times\vec{P} = \vec{0}$ 且 $\nabla\times\vec{D} = \epsilon\left(\nabla\times\vec{E}\right) = \vec{0}$。
- **在外部真空（$\vec{r} \notin \Omega$）**：$\vec{P} \equiv \vec{0}$、$\vec{D} = \epsilon_0\vec{E} \implies \nabla\times\vec{P} = \vec{0}$ 且 $\nabla\times\vec{D} = \vec{0}$。
- **切忌宣稱「全空間 $\nabla\times\vec{D} = \vec{0}$」——在交界面 $\partial\Omega$ 上必出事！**（[▶ 43:31](https://youtu.be/EzCoRRw9ENM?t=2611)）：
  跨越介質表面 $\partial\Omega$ 時，$\vec{P}$ 從非零跳躍歸零（$\epsilon$ 從 $\epsilon$ 跳至 $\epsilon_0$），故在表面 $\partial\Omega$ 上 **$\nabla\times\vec{P} \neq \vec{0}$（甚至常發散）**，連帶導致 **$\nabla\times\vec{D} \neq \vec{0}$**！（即使 $\vec{P}$ 在表層平滑過渡到零，過渡區內 $\nabla\times\vec{P}$ 一般仍不為零。）
- **觀念最正確、絕不會騙到自己的寫法**（[▶ 47:39](https://youtu.be/EzCoRRw9ENM?t=2859)）：
  永遠**分段寫清楚適用空間區域**，才不會忘記邊界跳躍：
  $$
  \vec{P}\left(\vec{r}\right) = \begin{cases} \epsilon_0\chi_e\vec{E}\left(\vec{r}\right) & \left(\vec{r} \in \Omega\right) \\ \vec{0} & \left(\vec{r} \notin \Omega\right) \end{cases}, \qquad
  \vec{D}\left(\vec{r}\right) = \begin{cases} \epsilon\vec{E}\left(\vec{r}\right) & \left(\vec{r} \in \Omega\right) \\ \epsilon_0\vec{E}\left(\vec{r}\right) & \left(\vec{r} \notin \Omega\right) \end{cases}
  $$

---

## 4. 一頁速查表

| 項目 | 公式 / 結論 | 備註 |
|---|---|---|
| 實對稱張量 $\overleftrightarrow{\chi}_e$ | 必有 3 個實本徵值 $\lambda_1,\lambda_2,\lambda_3$ 與 3 個正交主軸 | 沿主軸 $\vec{P}\parallel\vec{E}$；各向異性須用 $\overleftrightarrow{\epsilon}=\epsilon_0\left(\overleftrightarrow{1}+\overleftrightarrow{\chi}_e\right)$ |
| 最一般靜電學方程（兩式等價） | ① $\nabla\cdot\vec{E}=\rho_{\text{total}}/\epsilon_0,\ \nabla\times\vec{E}=\vec{0}$；② $\nabla\cdot\vec{D}=\rho_f,\ \nabla\times\vec{E}=\vec{0}$ | 適用真空與**所有 8 類介質** |
| 最簡單介質（內部） | $\vec{D} = \epsilon\vec{E}$（純常數 $\epsilon$）$\implies \nabla\cdot\vec{D}=\rho_f,\ \nabla\times\vec{D}=\vec{0}$ | 僅限線性＋均勻＋各向同性介質**內部** |
| 邊界 $\partial\Omega$ 鐵律 | 跨越 $\partial\Omega$ 時 $\vec{P}$ 不連續 $\implies \nabla\times\vec{P}\neq\vec{0},\ \nabla\times\vec{D}\neq\vec{0}$ | 養成依 $\vec{r}\in\Omega$ 與 $\vec{r}\notin\Omega$ 分段書寫習慣 |

---

## 5. 與後續集數的連結

- **最簡單介質的性質（第 58 集）**：本集建立了「線性、均勻、各向同性介質」的第一條核心性質（內部 $\nabla\times\vec{D} = \vec{0}$）；下一集將繼續推導其餘關鍵性質（例如內部 $\rho_b = -\frac{\chi_e}{1+\chi_e}\rho_f$、填滿全空間時電場降為真空的 $1/\epsilon_r$ 倍等）以及例題演練！
- **介質界面連接條件（第 59 集）**：因邊界處 $\nabla\times\vec{D} \neq \vec{0}$ 且有面電荷，第 59 集將推導跨越不同介質界面時 $\vec{D}_\perp$ 與 $\vec{E}_\parallel$ 的連接條件。
