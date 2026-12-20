---
course: 電磁學（一）（中興大學物理系）
episode: 21
lecture: 電磁學（一）7-3 靜電學的理論基礎（三之三）
date: 2020-10-20（YouTube 上傳日）
video: https://youtu.be/MLvX97BFLus
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §2.2.2, §2.2.4（pp. 70–71, 77）、§2.3.1–2.3.4（pp. 78–87）（PDF pp. 89–90, 96–106）
---

# 第 21 集 · 電磁學（一）7-3：靜電學理論基礎（三）——表述三↔四互轉、靜電勢、Poisson 方程與六大表述總整理 [▶ 影片](https://youtu.be/MLvX97BFLus)

← 上一集：[020（靜電學的理論基礎三之二）](020-electrostatics-foundations-2.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[022（靜電學的例題一二三）](022-electrostatics-examples-1-2-3.md) →

> **課程**：電磁學（一）（Electromagnetism I），國立中興大學物理學系 — 第 21 集
> **講者**：中興大學物理系教授（姓名見第 1 集待確認）
> **來源**：YouTube 錄影逐字稿（48:03，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §2.2–2.3（SI 單位制）
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課堂討論】` 講者提問、學生回答或糾正板書
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 在開頭 `00:00–00:30` 夾雜英文幻覺亂碼（依語境為承接上集表述四第一條兩種等價形式之複習）；其餘常見聽錯包括「$\epsilon_0$」→ Y0／1 分 0、「$\rho$」→ Row／Raw、「$\vec{F}_e$」→ F1、「$\vec{E}$」→ 1、「$0^+$」→ 臨正／零正、「負梯度」→ 負極度／復體度／負體度、「Helmholtz 定理」→ Helm Host／Helm Post／Helm Hosting、「Poisson 方程」→ Poson／口送方程、「Laplace 方程」→ 那 plus 方程、「$1/r$」→ 二分之一、「壁報（海報）」→ 幣報。板書安靜空檔（`13:25–14:25`、`21:01–21:31`、`35:35–36:05`）的字幕組字樣與廣告詞為 whisper 靜音幻覺，正文略過。

> 這一集為「靜電學理論基礎的六種等價表述」畫下精彩句點：先完整證明**表述三（積分形式）與表述四（微分形式）如何互相轉換**（微分轉積分直接套散度／旋度定理；積分轉微分則抓住區域 $\Omega$ 與曲面 $S$ 的「任意性」將其縮至單點）；接著引入靜電勢 $V$ 給出**表述五（靜電勢積分式）**，對比「由表述二直接提 $-\nabla$」與「由表述四套 **Helmholtz 定理**」兩種推導法，並深入檢討 Helmholtz 定理的無窮遠衰減前提（點出切合實際有限分布、無限帶電平面反例與 $1/r$ 輻射場的臨界例外）；隨後合併高斯定律與 $\vec{E} = -\nabla V$ 得出**表述六（Poisson／Laplace 方程）**；最後總整理全部六種表述，揭示「線性疊加原則」如何藏身於各式的線性算子之中。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 開場複習與更正（第 18、20 集）](#1-開場複習與更正第-1820-集)
- [2. 表述三（積分形式）$\Longleftrightarrow$ 表述四（微分形式）互相轉換](#2-表述三積分形式Longleftrightarrow-表述四微分形式互相轉換)
  - [2.1 表述四 $\longrightarrow$ 表述三（微分轉積分）](#21-表述四-longrightarrow-表述三微分轉積分)
  - [2.2 表述三 $\longrightarrow$ 表述四（積分轉微分：抓住「任意性」）](#22-表述三-longrightarrow-表述四積分轉微分抓住任意性)
- [3. 「第五種表述」：靜電勢 $V\left(\vec{r}\right)$ 與兩種推導法](#3-第五種表述靜電勢-vleftrright-與兩種推導法)
  - [3.1 表述五的內容與物理意義](#31-表述五的內容與物理意義)
  - [3.2 推導法一（次佳）：由表述二提取 $-\nabla$](#32-推導法一次佳由表述二提取--nabla)
  - [3.3 推導法二（最佳）：由表述四套用 Helmholtz 定理](#33-推導法二最佳由表述四套用-helmholtz-定理)
  - [3.4 關鍵檢討：Helmholtz 定理前提條件的適用與例外（有限分布、無限平面、輻射場）](#34-關鍵檢討helmholtz-定理前提條件的適用與例外有限分布無限平面輻射場)
- [4. 「第六種表述」：線性偏微分方程（Poisson 方程與 Laplace 方程）](#4-第六種表述線性偏微分方程poisson-方程與-laplace-方程)
- [5. 靜電學理論基礎六種表述總整理與線性疊加原則的去向](#5-靜電學理論基礎六種表述總整理與線性疊加原則的去向)
- [6. 一頁速查表](#6-一頁速查表)
- [7. 與後續集數的連結](#7-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本（Griffiths 4th Ed.） |
|---|---|---|
| 複習表述四第一條等價形式、更正 6-3 板書漏散度 | [▶ 00:00](https://youtu.be/MLvX97BFLus?t=0) | §2.2.2（p. 71） |
| 表述三（積分）$\leftrightarrow$ 表述四（微分）互相推導 | [▶ 01:35](https://youtu.be/MLvX97BFLus?t=95) | §2.2.2, §2.2.4（pp. 70–71, 77） |
| 第五種表述（靜電勢 $V$）：敘述與表述二推導法 | [▶ 12:35](https://youtu.be/MLvX97BFLus?t=755) | §2.3.1, §2.3.4（pp. 78–80, 84–85） |
| 由表述四＋Helmholtz 定理推導第五種表述與前提檢討 | [▶ 19:51](https://youtu.be/MLvX97BFLus?t=1191) | §1.6.1–1.6.2, §2.3 |
| 第六種表述：Poisson 方程與 Laplace 方程 | [▶ 35:00](https://youtu.be/MLvX97BFLus?t=2100) | §2.3.3（pp. 83–84，Eqs. 2.24–2.25） |
| 六種等價表述總整理與線性疊加原則之隱含位置 | [▶ 42:16](https://youtu.be/MLvX97BFLus?t=2536) | §2.3.5 Fig. 2.35 概念對照（p. 87） |

---

## 1. 開場複習與更正（第 18、20 集）

[▶ 00:00](https://youtu.be/MLvX97BFLus?t=0)

- 回顧上一集（第 20 集 §4.4）表述四第一條高斯定律微分形式對積分區域取 $\Omega$（分段形式）與擴大至全空間（處處 $\rho\left(\vec{r}\right)/\epsilon_0$）兩種結果完全等價，請同學細想其一致性。
- 更正教學影片 6-3（第 18 集）結尾幾分鐘黑板漏寫了散度算符 $\nabla\cdot$。
- 提醒：上一集寫表述三與表述四時忘了把靜電力公式 $\vec{F}_e = q\vec{E}\left(\vec{r}\right)$ 掛在下面，請同學一併補齊。

---

## 2. 表述三（積分形式）$\Longleftrightarrow$ 表述四（微分形式）互相轉換

[▶ 01:35](https://youtu.be/MLvX97BFLus?t=95)

上集是由表述二分別出發導出表述三與表述四；其實表述三（積分形式）與表述四（微分形式）之間可以直接雙向互轉。

### 2.1 表述四 $\longrightarrow$ 表述三（微分轉積分）

[▶ 02:35](https://youtu.be/MLvX97BFLus?t=155)

1. **高斯定律**：對 $\nabla\cdot\vec{E} = \dfrac{\rho}{\epsilon_0}$ 兩邊在任意三維區域 $\Omega$ 上做體積分，左邊直接套**散度定理**：
   $$
   \iiint_\Omega \left(\nabla\cdot\vec{E}\right)d^3r = \oiint_{\partial\Omega} \vec{E}\cdot d\vec{A} = \frac{1}{\epsilon_0}\iiint_\Omega \rho\left(\vec{r}\right)d^3r = \frac{Q_\Omega}{\epsilon_0}
   $$
2. **無旋條件**：對 $\nabla\times\vec{E} = \vec{0}$ 兩邊在任意曲面 $S$（邊界封閉曲線 $L = \partial S$）上做面積分，左邊直接套**旋度定理**：
   $$
   \iint_S \left(\nabla\times\vec{E}\right)\cdot d\vec{A} = \oint_{L = \partial S} \vec{E}\cdot d\vec{r} = 0
   $$

### 2.2 表述三 $\longrightarrow$ 表述四（積分轉微分：抓住「任意性」）

[▶ 04:43](https://youtu.be/MLvX97BFLus?t=283)

反向轉換的核心訣竅，是抓住積分形式中「**區域 $\Omega$ 與封閉曲線 $L$（及曲面 $S$）皆為完全任意**」的性質：

1. **由積分高斯定律推微分高斯定律**：
   - 先將左邊用散度定理換成體積分：$\iiint_\Omega \left(\nabla\cdot\vec{E}\right)d^3r = \dfrac{1}{\epsilon_0}\iiint_\Omega \rho\left(\vec{r}\right)d^3r$。
   - 因為 $\Omega$ 的位置、形狀與體積完全任意，將其體積不斷縮小至無窮小 $\left(0^+\right)^3$，小到只包含空間中某任意單一點 $\vec{r}$：
     $$
     \left[\nabla\cdot\vec{E}\left(\vec{r}\right)\right]\cdot\left(0^+\right)^3 = \frac{1}{\epsilon_0}\rho\left(\vec{r}\right)\cdot\left(0^+\right)^3
     $$
   - 兩邊消去 $\left(0^+\right)^3$，即得對全空間任意點 $\vec{r}$ 成立的 $\nabla\cdot\vec{E}\left(\vec{r}\right) = \dfrac{\rho\left(\vec{r}\right)}{\epsilon_0}$。
2. **由保守場環路積分推無旋條件**（[▶ 08:25](https://youtu.be/MLvX97BFLus?t=505)）：
   - 先將 $\oint_L \vec{E}\cdot d\vec{r} = 0$ 用旋度定理換成面積分：$\iint_S \left(\nabla\times\vec{E}\right)\cdot d\vec{A} = 0$（其中 $L = \partial S$）。
   - 因 $L$ 任意故 $S$ 亦完全任意，將 $S$ 縮至無窮小面積 $\left(0^+\right)^2$ 只含任意單一點 $\vec{r}$，且**法線方向 $d\vec{A}$ 的方向也任意**：
     - 令 $d\vec{A}$ 沿 $x$ 方向 $\implies \left(\nabla\times\vec{E}\right)_x\cdot\left(0^+\right)^2 = 0 \implies \left(\nabla\times\vec{E}\right)_x = 0$；
     - 同理令 $d\vec{A}$ 沿 $y, z$ 方向 $\implies \left(\nabla\times\vec{E}\right)_y = 0,\ \left(\nabla\times\vec{E}\right)_z = 0$。
   - 三分量皆為零，故對全空間任意點 $\vec{r}$ 皆有 $\nabla\times\vec{E}\left(\vec{r}\right) = \vec{0}$。$\square$

---

## 3. 「第五種表述」：靜電勢 $V\left(\vec{r}\right)$ 與兩種推導法

[▶ 12:35](https://youtu.be/MLvX97BFLus?t=755)

從表述一到表述六，形式越來越抽象。

### 3.1 表述五的內容與物理意義

[▶ 14:55](https://youtu.be/MLvX97BFLus?t=895)

**第五種表述**（共三條式子，引入純量場——**靜電勢（electrostatic potential）$V\left(\vec{r}\right)$**）：

$$
V\left(\vec{r}\right) = \frac{1}{4\pi\epsilon_0}\iiint \frac{\rho\left(\vec{r}'\right)}{\left|\vec{r} - \vec{r}'\right|}\,d^3 r', \qquad \vec{E}\left(\vec{r}\right) = -\nabla V\left(\vec{r}\right), \qquad \vec{F}_e\left(\vec{r}\right) = q\vec{E}\left(\vec{r}\right)
$$

（註：$\vec{F}_e\left(\vec{r}\right) = q\vec{E}\left(\vec{r}\right) = -\nabla\left[qV\left(\vec{r}\right)\right]$，直接呼應力學中保守力等於勢能的負梯度；這裡 $q$ 與 $\vec{r}$ 無關故可移入 $\nabla$ 內。另老師於第 [024](024-electrostatics-examples-6-7-8-9.md) 集 `11:38` 補充：靜電勢 $V\left(\vec{r}\right)$ 本來可加上一個任意附加常數 $+C$，常取無窮遠 $V=0$ 令 $C=0$。）

### 3.2 推導法一（次佳）：由表述二提取 $-\nabla$

[▶ 17:46](https://youtu.be/MLvX97BFLus?t=1066)

從表述二的連續電場式出發，利用第 15 集已用過的恆等式 $\dfrac{\vec{r} - \vec{r}'}{\left|\vec{r} - \vec{r}'\right|^3} = -\nabla\left(\dfrac{1}{\left|\vec{r} - \vec{r}'\right|}\right)$（其中 $\nabla$ 對場點 $\vec{r}$ 偏微，與積分變數 $\vec{r}'$ 無關，可直接移至積分號外）：

$$
\vec{E}\left(\vec{r}\right) = \frac{1}{4\pi\epsilon_0}\iiint \rho\left(\vec{r}'\right)\left[-\nabla\left(\frac{1}{\left|\vec{r} - \vec{r}'\right|}\right)\right]d^3r' = -\nabla\left[\frac{1}{4\pi\epsilon_0}\iiint \frac{\rho\left(\vec{r}'\right)}{\left|\vec{r} - \vec{r}'\right|}\,d^3r'\right] = -\nabla V\left(\vec{r}\right)
$$

括號內即為 $V\left(\vec{r}\right)$！

### 3.3 推導法二（最佳）：由表述四套用 Helmholtz 定理

[▶ 19:51](https://youtu.be/MLvX97BFLus?t=1191)

老師最推崇從**表述四（微分形式）＋第 15 集 Helmholtz 定理**出發：
1. 由表述四已知：$\nabla\cdot\vec{E} = \dfrac{\rho}{\epsilon_0}$ 且 $\nabla\times\vec{E} = \vec{0}$。
2. 代入 Helmholtz 定理 $\vec{E} = \nabla\times\vec{A} + \nabla T$：
   - 向量勢項中分子出現 $\nabla'\times\vec{E} = \vec{0}$，故整個旋度項 $\nabla\times\vec{A} \equiv \vec{0}$ 消失！
   - 只剩純量勢梯度項 $\vec{E} = \nabla T$，其中
     $$
     T\left(\vec{r}\right) = -\frac{1}{4\pi}\iiint \frac{\nabla'\cdot\vec{E}\left(\vec{r}'\right)}{\left|\vec{r} - \vec{r}'\right|}\,d^3r' = -\frac{1}{4\pi\epsilon_0}\iiint \frac{\rho\left(\vec{r}'\right)}{\left|\vec{r} - \vec{r}'\right|}\,d^3r' \equiv -V\left(\vec{r}\right)
     $$
3. 刻意抽出負號定義 $V\left(\vec{r}\right) \equiv -T\left(\vec{r}\right)$，立刻同時得到 $\vec{E} = -\nabla V$ 與 $V\left(\vec{r}\right)$ 的積分公式！

### 3.4 關鍵檢討：Helmholtz 定理前提條件的適用與例外（有限分布、無限平面、輻射場）

[▶ 24:39](https://youtu.be/MLvX97BFLus?t=1479)

【口頭】老師語重心長地提醒：「**幾乎沒有哪一個數學理論是包山包海、在所有情況下都成立的——大概只有詐騙集團才會說他的理論包山包海！**」套用 Helmholtz 定理前必須嚴肅檢查無窮遠邊界條件 $\left|\vec{E}\right| \sim 1/r^{1+\Delta}\ \left(\Delta > 0\right)$：

1. **切合實際的靜電／靜磁問題（成立 ✅）**：
   - 任何切合實際的靜電問題，其**靜電荷分布的空間範圍必定有限**（靜磁問題亦然，穩恆電流分布空間範圍有限）$\implies$ 在 $r \to +\infty$ 處場強衰減夠快（至少 $1/r^2$），完全滿足 Helmholtz 定理前提！
2. **不切實際的理想靜電問題（不必然成立 ⚠️）**：
   - 例如高中常見的「**無限大均勻帶電平面**」（電荷一路鋪滿整個 $xy$ 平面延伸至宇宙邊緣之外），在現實中根本做不出來，其電場在無窮遠處不為零，**違反 Helmholtz 定理前提**（這類問題日後用高斯定律或對稱性處理，不能盲套無窮遠零電位積分式）。
3. **【前瞻】時變場中的關鍵例外——電磁輻射場（臨界 $\Delta = 0$ ⚠️）**（[▶ 31:23](https://youtu.be/MLvX97BFLus?t=1883)）：
   - 在電磁學（三）的電磁輻射中，**完美無衰減的輻射電場與輻射磁場**在 $r \to +\infty$ 時大小僅以 **$1/r$** 衰減，剛好卡在 $\Delta = 0$ 的邊界（違反 $\Delta > 0$！），故不可隨便套用 Helmholtz 定理；唯有在現實介質或系統存在額外衰減使衰減快於 $1/r$ 時，才重新滿足前提條件。

---

## 4. 「第六種表述」：線性偏微分方程（Poisson 方程與 Laplace 方程）

[▶ 35:00](https://youtu.be/MLvX97BFLus?t=2100)

本表述對應課本第三章（Ch. 3）的核心工具。合併**表述四的第一條** $\nabla\cdot\vec{E} = \dfrac{\rho}{\epsilon_0}$ 與**表述五的關係式** $\vec{E} = -\nabla V$：

$$
\nabla\cdot\left(-\nabla V\right) = \frac{\rho}{\epsilon_0} \quad \Longrightarrow \quad -\nabla^2 V\left(\vec{r}\right) = \frac{\rho\left(\vec{r}\right)}{\epsilon_0} \quad \Longrightarrow \quad \nabla^2 V\left(\vec{r}\right) = -\frac{\rho\left(\vec{r}\right)}{\epsilon_0}
$$

**第六種表述**（線性偏微分方程形式，三條式子）：
1. **Poisson 方程（Poisson's Equation）**：
   $$
   \nabla^2 V\left(\vec{r}\right) = -\frac{\rho\left(\vec{r}\right)}{\epsilon_0}
   $$
   - **特例**：若感興趣的空間區域內處處無靜電荷（$\rho\left(\vec{r}\right) \equiv 0$），退化為物理與數學中極為重要的 **Laplace 方程（Laplace's Equation）**：
     $$
     \nabla^2 V\left(\vec{r}\right) = 0
     $$
2. $\vec{E}\left(\vec{r}\right) = -\nabla V\left(\vec{r}\right)$；
3. $\vec{F}_e\left(\vec{r}\right) = q\vec{E}\left(\vec{r}\right)$。

- **核心觀念檢查（有沒有把 $\nabla\times\vec{E} = \vec{0}$ 弄丟？）**（[▶ 38:08](https://youtu.be/MLvX97BFLus?t=2288)）：
  - 依 Helmholtz 定理，若只知散度而丟掉旋度，對電場的掌握就少掉一半、無法唯一決定電場。
  - **這裡沒有弄丟！**因為一旦寫出 $\vec{E} = -\nabla V$，由恆等式 (3) $\nabla\times\left(\nabla V\right) \equiv \vec{0}$，就已經自動把 $\nabla\times\vec{E} = \vec{0}$ **完整隱含在內**！

---

## 5. 靜電學理論基礎六種表述總整理與線性疊加原則的去向

[▶ 42:16](https://youtu.be/MLvX97BFLus?t=2536)

> 【課堂討論】[▶ 42:49](https://youtu.be/MLvX97BFLus?t=2569) 老師拉出總整理海報時，同學立刻指出表述二最下面的分母漏畫了絕對值符號，老師當場補上並稱讚專心聽講。

### 六種等價表述全景圖

| 表述 | 核心方程（另搭配 $\vec{F}_e = q\vec{E}$） | 線性疊加原則藏在哪裡？ |
|---|---|---|
| **一、力＋疊加（最原始）** | $\vec{F}_{12} = \dfrac{1}{4\pi\epsilon_0}\dfrac{q_1 q_2}{r_{12}^2}\vec{e}_{12}$ ＋ **顯式**線性疊加原則 | 顯式寫出（獨立公理，不可拿掉） |
| **二、電場積分式** | $\vec{E}\left(\vec{r}\right) = \dfrac{1}{4\pi\epsilon_0}\displaystyle\iiint \rho\left(\vec{r}'\right)\frac{\vec{\mathscr{r}}}{\mathscr{r}^3}\,d^3r'$（離散為 $\sum$） | 隱藏在**求和 $\sum$ 與積分 $\iiint$**（線性運算） |
| **三、積分形式** | $\displaystyle\oiint_{\partial\Omega}\vec{E}\cdot d\vec{A} = \frac{Q_\Omega}{\epsilon_0}$，$\displaystyle\oint_L \vec{E}\cdot d\vec{r} = 0$ | 隱藏在**面積分與線積分**（線性運算） |
| **四、微分形式** | $\nabla\cdot\vec{E} = \dfrac{\rho}{\epsilon_0}$，$\nabla\times\vec{E} = \vec{0}$ | 隱藏在**散度 $\nabla\cdot$ 與旋度 $\nabla\times$**（線性運算子） |
| **五、靜電勢積分式** | $V\left(\vec{r}\right) = \dfrac{1}{4\pi\epsilon_0}\displaystyle\iiint \frac{\rho\left(\vec{r}'\right)}{\left|\vec{r}-\vec{r}'\right|}\,d^3r'$，$\vec{E} = -\nabla V$ | 隱藏在**積分與負梯度 $-\nabla$**（線性運算） |
| **六、線性偏微分方程** | $\nabla^2 V = -\dfrac{\rho}{\epsilon_0}$（無源時 $\nabla^2 V = 0$），$\vec{E} = -\nabla V$ | 隱藏在 **Laplacian $\nabla^2$ 與 $-\nabla$**（線性運算子） |

- **總結**：六種表述在切合實際的靜電問題中彼此邏輯等價，由淺入深、從具體到抽象；從表述二到表述六雖不再明文寫出「線性疊加原則」，但它從未消失，而是始終深嵌在每一個線性算子之中。

---

## 6. 一頁速查表

- **三 $\leftrightarrow$ 四互轉關鍵**：
  - 微分 $\to$ 積分：直接體／面積分＋散度／旋度定理。
  - 積分 $\to$ 微分：套散度／旋度定理後，利用 $\Omega$、$S$（及法線方向）的**任意性**縮至無窮小單點消去 $\left(0^+\right)^3$ 或 $\left(0^+\right)^2$。
- **四 $\to$ 五（Helmholtz 路徑）**：$\nabla\times\vec{E}=\vec{0}$ 消去向量勢項，$\nabla\cdot\vec{E}=\rho/\epsilon_0$ 直接給出 $V\left(\vec{r}\right) = \frac{1}{4\pi\epsilon_0}\iiint \frac{\rho\left(\vec{r}'\right)}{\left|\vec{r}-\vec{r}'\right|}d^3r'$ 與 $\vec{E} = -\nabla V$（限電荷分布有限等滿足 $\left|\vec{E}\right|\sim 1/r^{1+\Delta}$ 之問題）。
- **四＋五 $\to$ 六**：$\nabla\cdot\left(-\nabla V\right) = \rho/\epsilon_0 \implies \nabla^2 V = -\rho/\epsilon_0$（Poisson 方程，已由 $\vec{E}=-\nabla V$ 自動隱含 $\nabla\times\vec{E}=\vec{0}$）；無電荷區退化為 $\nabla^2 V = 0$（Laplace 方程）。

---

## 7. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 表述二、三、五（積分與高斯定律）的實戰運用 | 第 022–024 集（8-1～8-3 靜電學九大經典例題，含體／面／線電荷密度） |
| 表述六：Poisson 方程與 Laplace 方程 | 第 034–045 集（12-1～15-3 解的性質、唯一性定理、分離變數法與勒讓得多項式） |
| 無衰減輻射場 $\sim 1/r$（$\Delta = 0$）違反 Helmholtz 邊界條件 | 第 142–154 集（電磁學三：電偶極、磁偶極與點電荷輻射場） |

---

## 附：本集一句話總結

> **靜電學的六種表述從庫侖力一路昇華至靜電勢與 Poisson／Laplace 方程，彼此透過微積分基本定理與 Helmholtz 定理環環相扣，而線性疊加原則始終以各種線性運算子的姿態貫穿其中。**

---

*筆記依據中興大學物理系「電磁學（一）」7-3 錄影逐字稿（whisper large-v3-turbo，48:03）與課本 Griffiths Introduction to Electrodynamics 4th Ed. §2.2–2.3 整理。*
