---
course: 電磁學（二）（中興大學物理系）
episode: 55
lecture: 電磁學（二）2-3 例題二與電位移向量場
date: 2021-03-05（YouTube 上傳日）
video: https://youtu.be/IwsT0hftBRs
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §4.2.1 Example 4.2（pp. 174–176，Eqs. 4.14–4.16）、§7.3.5（極化電流 $\vec{J}_p = \partial\vec{P}/\partial t$）、§4.3.1–4.3.2（pp. 181–184，Eqs. 4.20–4.23）（PDF pp. 193–195, 200–203）
---

# 第 55 集 · 電磁學（二）2-3：均勻極化球（例題二）、極化電流 $\vec{J}_b = \partial_t\vec{P}$ 與電位移向量場 $\vec{D}$ 及其旋度警示 [▶ 影片](https://youtu.be/IwsT0hftBRs)

← 上一集：[054（極化介質之靜電勢表示式中之問題與例題一）](054-polarized-potential-issues-example-1.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[056（描述介質電性的宏觀參數）](056-macroscopic-parameters-of-dielectrics.md) →

> **課程**：電磁學（二）（Electromagnetism II），國立中興大學物理學系 — 第 55 集
> **講者**：中興大學物理系教授（依第 52 集 `28:20` 字幕推定為林立教授，待確認，見第 1 集）
> **來源**：YouTube 錄影逐字稿（49:48，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §4.2.1 Ex. 4.2、§4.3.1–4.3.2（SI 單位制）
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 常見聽錯包括「極化強度向量 $\vec{P}$」→ 大批／大P、「電位移向量場 $\vec{D}$」→ 大低／電位儀向量場、「常向量場」→ 長相量場／程向量程、「$\vec{e}_r$」→ 1 2、「$\sigma_b, \rho_b$」→ Cmobb／SIGMA-B／Rubb／Role B／Robin／RowV、「$\rho_f$」→ Raw F／Rho F、「$\epsilon_0$」→ Y0、「極化電流 $\vec{J}_b$」→ JB、「全微／偏微」→ 權維／偏維、「旋度」→ 旋渡、「因果律」→ 因果率、「假微觀」→ 假圍觀、「時變場」→ 石片場、「將錯就錯」→ 將錯就錯、「電中性」→ 電容器（`00:00` 處指驗證上題電中性）。板書空檔（`17:50–18:28`、`26:15–29:36`）的雜訊與字幕組字樣為 whisper 靜音幻覺，正文略過。

> 這一集推進三大核心主題：（1）完成**例題二：均勻極化球（Griffiths Example 4.2）**，算出 $\rho_b = 0, \sigma_b = P\cos\theta$ 並直接套用電磁學（一）例題七特例，立刻得出球內均勻反場 $\vec{E}_b = -\frac{\vec{P}}{3\epsilon_0}$ 與球外純偶極場，同時打預防針點出 $\vec{P}$ 跨球面不連續導致 $\nabla\cdot\vec{P}$ 在表面發散（即面電荷的極限本質）；（2）預先跳出靜電、藉束縛電荷局域守恆與物理直覺導出未來電磁學（三）會用到的**極化電流 $\vec{J}_b = \frac{\partial\vec{P}}{\partial t}$**（特別點破等散度數學上容許額外旋度項、須靠物理排除）；（3）正式引入介質靜電學的輔助場——**電位移向量場 $\vec{D} \equiv \epsilon_0\vec{E} + \vec{P}$**，將不可控的 $\rho_b$ 塞回左側以得 $\nabla\cdot\vec{D} = \rho_f$，並在結尾鄭重警示：**千萬不可把 $\nabla\times\vec{E}=\vec{0}$ 誤改寫成 $\nabla\times\vec{D}=\vec{0}$**（因 $\nabla\times\vec{D} = \nabla\times\vec{P}$ 一般不為零）！

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 例題二（Griffiths Example 4.2）：均勻極化球與介面散度發散解析](#1-例題二griffiths-example-42均勻極化球與介面散度發散解析)
  - [1.1 束縛電荷計算與直接套用電磁學（一）例題七特例](#11-束縛電荷計算與直接套用電磁學一例題七特例)
  - [1.2 觀念預防針：為何球面處 $\rho_b = -\nabla\cdot\vec{P}$ 發散？](#12-觀念預防針為何球面處-rho_b---nablacdotvecp-發散)
- [2. 預告（非靜電插曲）：極化電流 $\vec{J}_b = \dfrac{\partial\vec{P}}{\partial t}$ 的數學與物理推導](#2-預告非靜電插曲極化電流-vecj_b--dfracpartialvecppartial-t-的數學與物理推導)
- [3. 電位移向量場 $\vec{D}\left(\vec{r}\right)$ 與介質中靜電學基本方程](#3-電位移向量場-vecdleftrright-與介質中靜電學基本方程)
  - [3.1 為何引入輔助場 $\vec{D}$？「自由電荷」名稱的誤導性](#31-為何引入輔助場-vecd自由電荷名稱的誤導性)
  - [3.2 $\vec{D} \equiv \epsilon_0\vec{E} + \vec{P}$ 的定義與關鍵警示：$\nabla\times\vec{D} = \nabla\times\vec{P} \neq \vec{0}$](#32-vecd-equiv-epsilon_0vece--vecp-的定義與關鍵警示nablatimesvecd--nablatimesvecp-neq-vec0)
- [4. 一頁速查表](#4-一頁速查表)
- [5. 與後續集數的連結](#5-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本（Griffiths 4th Ed.） |
|---|---|---|
| 例題二：均勻極化球求 $\rho_b, \sigma_b, V_b, \vec{E}_b$，以及介面 $\nabla\cdot\vec{P}$ 發散與扁圓柱擠壓詮釋 | [▶ 00:00](https://youtu.be/IwsT0hftBRs?t=0) | §4.2.1 Ex. 4.2（pp. 174–176） |
| 非靜電插曲：由束縛電荷局域守恆與物理論證推導極化電流 $\vec{J}_b = \partial\vec{P}/\partial t$ | [▶ 14:56](https://youtu.be/IwsT0hftBRs?t=896) | §7.3.5（極化電流伏筆） |
| 引入輔助場 $\vec{D} \equiv \epsilon_0\vec{E} + \vec{P}$ 的動機、自由電荷定義與 $\nabla\cdot\vec{D} = \rho_f$ | [▶ 29:36](https://youtu.be/IwsT0hftBRs?t=1776) | §4.3.1（pp. 181–182） |
| 核心觀念警示：絕不可漏掉 $\nabla\times\vec{E} = \vec{0}$，亦不可誤寫 $\nabla\times\vec{D} = \vec{0}$ | [▶ 46:08](https://youtu.be/IwsT0hftBRs?t=2768) | §4.3.2（pp. 183–184） |

---

## 1. 例題二（Griffiths Example 4.2）：均勻極化球與介面散度發散解析

[▶ 00:00](https://youtu.be/IwsT0hftBRs?t=0)

### 1.1 束縛電荷計算與直接套用電磁學（一）例題七特例

- **題目設定**：半徑為 $R$ 的正圓球形絕緣介質，原點置於球心，選 $+z$ 軸沿極化方向，已知極化強度向量為**均勻極化**：
  $$
  \vec{P}\left(\vec{r}\right) = \begin{cases} P\vec{e}_z & \left(r < R\text{，球內，} P > 0 \text{ 為常數}\right) \\ \vec{0} & \left(r > R\text{，球外真空}\right) \end{cases}
  $$
  求此均勻極化球自身在球內外產生的靜電勢 $V_b$ 與靜電場 $\vec{E}_b$。
- **求束縛電荷密度**（[▶ 02:34](https://youtu.be/IwsT0hftBRs?t=154)）：
  - **束縛體電荷密度**：球內 $\vec{P}$ 為常向量場、球外真空 $\vec{P} \equiv \vec{0}$，故球內與球外皆有
    $$
    \rho_b = -\nabla\cdot\vec{P} = 0
    $$
  - **束縛面電荷密度**：球面外法線單位向量為 $\vec{n} = \vec{e}_r$，故
    $$
    \sigma_b = \vec{P}\cdot\vec{n} = \left(P\vec{e}_z\right)\cdot\vec{e}_r = P\cos\theta
    $$
- **直接套用電磁學（一）第 44–45 集例題七特例（$\sigma = k\cos\theta$，令 $k = P$）**（[▶ 04:08](https://youtu.be/IwsT0hftBRs?t=248)）：
  因球內外皆無體電荷（$\rho_b = 0$），$V_b$ 在球內外皆滿足 Laplace 方程且球面有 $\sigma_b = P\cos\theta$，直接讀出結果（Griffiths Eqs. 4.14–4.16）：
  - **球內（$r \le R$）**：
    $$
    V_b\left(r, \theta\right) = \frac{P}{3\epsilon_0} r\cos\theta = \frac{P}{3\epsilon_0} z \implies \vec{E}_b\left(\vec{r}\right) = -\nabla V_b = -\frac{P}{3\epsilon_0}\vec{e}_z = -\frac{1}{3\epsilon_0}\vec{P}
    $$
    **特色**：球內為**處處均勻、方向與 $\vec{P}$ 相反**的靜電場！
  - **球外（$r \ge R$）**：
    $$
    V_b\left(r, \theta\right) = \frac{P R^3}{3\epsilon_0 r^2}\cos\theta = \frac{1}{4\pi\epsilon_0}\frac{\vec{p}\cdot\vec{e}_r}{r^2}, \qquad \vec{p} = \frac{4}{3}\pi R^3\vec{P}
    $$
    與位於球心的理想電偶極場精確相同！

### 1.2 觀念預防針：為何球面處 $\rho_b = -\nabla\cdot\vec{P}$ 發散？

[▶ 08:41](https://youtu.be/IwsT0hftBRs?t=521)

- **嚴格說來，均勻極化球的 $\vec{P}$ 在全空間不是常向量場**：它只在球內、球外各自是常數，而在跨越球面 $r = R$ 時發生**不連續跳躍**（從 $P\vec{e}_z$ 驟降為 $\vec{0}$）。
- 因此在球面 $r = R$ 上，$\nabla\cdot\vec{P}$ 其實**發散**，對應的體電荷密度 $\rho_b = -\nabla\cdot\vec{P}$ 也在球面上發散！
- **物理意義**：將高度 $h$、底面積 $A$、含固定電量 $Q$ 的矮圓柱向界面壓扁（$h \to 0^+$，不許電荷流出），體電荷密度 $\rho = \dfrac{Q}{Ah} \to \infty$ 發散，正對應到界面上有限值的面電荷密度 $\sigma_b = \dfrac{Q}{A}$！

---

## 2. 預告（非靜電插曲）：極化電流 $\vec{J}_b = \dfrac{\partial\vec{P}}{\partial t}$ 的數學與物理推導

[▶ 14:56](https://youtu.be/IwsT0hftBRs?t=896)

一塊絕緣介質在**被極化的過程中**（暫時脫離靜電、屬於時變場過程），無論分子伸長或轉動，正負束縛電荷都會發生移動，形成**極化電流（polarization current）$\vec{J}_b$**（將於《電磁學（三）》用到，此處先行推導）。

1. **對束縛電荷套用局域電荷守恆定律**（[▶ 18:28](https://youtu.be/IwsT0hftBRs?t=1108)）：
   在介質內部任取一體積區域 $\Omega$（外法線 $d\vec{A}$），由因果律（流入量＝內部增加率）：
   $$
   \frac{d}{dt}\iiint_\Omega \rho_b\,d^3r = -\oiint_{\partial\Omega} \vec{J}_b\cdot d\vec{A}
   $$
2. **代入 $\rho_b = -\nabla\cdot\vec{P}$ 並用散度定理**：
   將全導數 $d/dt$ 移入積分變成偏導數 $\partial/\partial t$（行為良好故可與空間散度 $\nabla\cdot$ 交換次序）：
   $$
   -\iiint_\Omega \nabla\cdot\left(\frac{\partial\vec{P}}{\partial t}\right) d^3r = -\iiint_\Omega \left(\nabla\cdot\vec{J}_b\right) d^3r
   $$
3. **由 $\Omega$ 的任意性（可縮至一點）得等散度式**：
   $$
   \nabla\cdot\vec{J}_b = \nabla\cdot\left(\frac{\partial\vec{P}}{\partial t}\right)
   $$
4. **數學嚴謹性與物理排除額外旋度項**（[▶ 22:46](https://youtu.be/IwsT0hftBRs?t=1366)）：
   - 嚴格數學上，兩向量場散度相等**只能推出它們至多差一個任意旋度場**：
     $$
     \vec{J}_b = \frac{\partial\vec{P}}{\partial t} + \nabla\times\vec{G}
     $$
   - **物理論證**：設 $\vec{P}$ 方向不變、大小隨時間增強（$\partial\vec{P}/\partial t$ 沿 $+\vec{P}$），微觀上代表正電荷沿 $+\vec{P}$ 移動、負電荷沿 $-\vec{P}$ 移動（等價正電流沿 $+\vec{P}$），這股純極化電流直接與 $\partial\vec{P}/\partial t$ 相符，物理上不存在無中生有的額外旋度項（$\nabla\times\vec{G} = \vec{0}$）。故得：
     $$
     \vec{J}_b = \frac{\partial\vec{P}}{\partial t}
     $$

---

## 3. 電位移向量場 $\vec{D}\left(\vec{r}\right)$ 與介質中靜電學基本方程

[▶ 29:36](https://youtu.be/IwsT0hftBRs?t=1776)

### 3.1 為何引入輔助場 $\vec{D}$？「自由電荷」名稱的誤導性

- **老天爺眼中電荷無分貴賤**：高斯定律微分形式 $\nabla\cdot\vec{E} = \dfrac{\rho_{\text{total}}}{\epsilon_0}$ 永遠正確。
- **人為劃分** $\rho_{\text{total}} = \rho_f + \rho_b$：
  - **自由電荷密度 $\rho_f$**：`【口頭】` 講者特別指出「free charge（自由電荷）」這名稱其實很具誤導性——它們正是實驗者或理論分析者**可以控制、擺弄、事先給定已知**的電荷（根本「不自由」！），只是因「可控電荷」唸起來太長而將錯就錯。
  - **束縛電荷密度 $\rho_b$**：由未知總電場與介質電性共同決定，**無法事先給定已知、無法直接控制**。
- **物理學家寫方程的偏好**：不只喜歡「**場（未知輸出）在左、源（因與輸入）在右**」，更希望等號右側的源**全部都是事先可控已知的量**！原式 $\nabla\cdot\vec{E} = \frac{1}{\epsilon_0}\left(\rho_f + \rho_b\right)$ 雖完全正確，但右邊混著未知的 $\rho_b$，實務操作極不方便。

### 3.2 $\vec{D} \equiv \epsilon_0\vec{E} + \vec{P}$ 的定義與關鍵警示：$\nabla\times\vec{D} = \nabla\times\vec{P} \neq \vec{0}$

[▶ 38:28](https://youtu.be/IwsT0hftBRs?t=2308)

1. **把不可控的 $\rho_b = -\nabla\cdot\vec{P}$ 移回左側**：
   $$
   \nabla\cdot\left(\epsilon_0\vec{E}\right) = \rho_f - \nabla\cdot\vec{P} \implies \nabla\cdot\left(\epsilon_0\vec{E} + \vec{P}\right) = \rho_f
   $$
2. **定義輔助場——電位移向量場（electric displacement）**（Griffiths Eqs. 4.21–4.22）：
   $$
   \vec{D}\left(\vec{r}\right) \equiv \epsilon_0\vec{E}\left(\vec{r}\right) + \vec{P}\left(\vec{r}\right)
   $$
   （$\vec{D}$ 是方便計算的工具型輔助場，真正具備直接物理意義的仍是 $\vec{E}$ 與 $V$。）
   於是介質中的高斯定律改寫為右側僅剩可控自由電荷的簡潔形式：
   $$
   \nabla\cdot\vec{D} = \rho_f
   $$
3. **極端重要的觀念警示（Helmholtz 定理視角）**（[▶ 46:08](https://youtu.be/IwsT0hftBRs?t=2768)）：
   - 介質中的靜電學仍然是靜電學，**完整理論基礎必由兩式組成**，絕不可漏掉旋度方程：
     $$
     \nabla\cdot\vec{D} = \rho_f, \qquad \nabla\times\vec{E} = \vec{0}
     $$
   - **絕對禁止把第二式誤寫成 $\nabla\times\vec{D} = \vec{0}$！**
     驗證如下：
     $$
     \nabla\times\vec{D} = \epsilon_0\underbrace{\left(\nabla\times\vec{E}\right)}_{=\,\vec{0}} + \nabla\times\vec{P} = \nabla\times\vec{P}
     $$
     我們雖然知道 $\nabla\cdot\vec{P} = -\rho_b$，但**極化強度向量 $\vec{P}$ 的旋度 $\nabla\times\vec{P}$ 一般不為零**！因此 $\nabla\times\vec{D}$ 通常不為零（亦不可直接為 $\vec{D}$ 定義純量勢）。

---

## 4. 一頁速查表

| 項目 | 公式 / 結論 | 備註 |
|---|---|---|
| 均勻極化球（Ex. 4.2） | $\rho_b = 0$，$\sigma_b = P\cos\theta$；球內 $\vec{E}_b = -\dfrac{\vec{P}}{3\epsilon_0}$，球外為 $\vec{p} = \frac{4}{3}\pi R^3\vec{P}$ 偶極場 | 直接套用電磁學（一）例題七特例 |
| 介面 $\rho_b$ 發散 | 跨球面 $\vec{P}$ 不連續跳躍 $\implies \nabla\cdot\vec{P}$ 在表面發散 | 有限 $\sigma_b$ 壓扁極限（$h\to 0^+$）的必然表現 |
| 極化電流（非靜電） | $\vec{J}_b = \dfrac{\partial\vec{P}}{\partial t}$ | 束縛電荷守恆＋物理排除額外 $\nabla\times\vec{G}$ |
| 電位移向量場定義 | $\vec{D} \equiv \epsilon_0\vec{E} + \vec{P}$ | 輔助場，將未知 $\rho_b$ 併入左側 |
| 介質靜電學兩大微分方程 | $\nabla\cdot\vec{D} = \rho_f$ 與 $\nabla\times\vec{E} = \vec{0}$ | **切記 $\nabla\times\vec{D} = \nabla\times\vec{P}$ 一般 $\neq \vec{0}$！** |

---

## 5. 與後續集數的連結

- **描述介質電性的宏觀參數（第 56 集）**：本集將未知 $\rho_b$ 藏進 $\vec{D} = \epsilon_0\vec{E} + \vec{P}$ 後，方程出現兩個未知場（$\vec{D}$ 與 $\vec{E}$），仍缺「本構關係（constitutive relation）」連結 $\vec{P}$ 與 $\vec{E}$！下一集將正式介紹線性、均勻、各向同性介質的宏觀電性參數（極化率 $\chi_e$、介電常數 $\epsilon$ 與相對介電常數 $\epsilon_r$）。
- **極化電流的正式回歸（電磁學（三））**：本集插曲推導的 $\vec{J}_b = \partial_t\vec{P}$ 將在電磁學（三）推導介質中的完整 Maxwell 方程組（含修正安培定律 $\nabla\times\vec{H} - \partial_t\vec{D} = \vec{J}_f$）時派上大用場！
