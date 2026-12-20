---
course: 電磁學（三）（中興大學物理系）
episode: 101
lecture: 電磁學（三）1-1 開場白
date: 2021-09-28（YouTube 上傳日）
video: https://youtu.be/P-zd_CfvJmo
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §7.3.3–§7.3.6（pp. 337–345，最一般麥克斯韋方程組、物質中之麥克斯韋方程與邊界條件）（PDF pp. 356–364）與麥克斯韋方程組定解唯一性定理
---

# 第 101 集 · 電磁學（三）1-1：開場白（學期大綱、最一般麥克斯韋方程組、介質方程、時變界面連接條件、內在聯繫與定解唯一性定理）[▶ 影片](https://youtu.be/P-zd_CfvJmo)

← 上一集：[100（感應互感與自感）](100-mutual-and-self-inductance.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[102（電磁場的能量和能量流）](102-em-field-energy-and-energy-flux.md) →

> **課程**：電磁學（三）（Electromagnetism III），國立中興大學物理學系 — 第 101 集
> **講者**：中興大學物理系教授（依第 52 集 `28:20` 與第 65 集 `55:00` 字幕推定為林立教授，待確認，見第 1 集）
> **來源**：YouTube 錄影逐字稿（1:08:59，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §7.3.3–§7.3.6（SI 單位制）
> **標記說明**：
> - `【口頭】` 講者口頭補充、記號約定、QED 與學習心法說明
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；正文已依上下文與物理意義修正

> ⚠️ 逐字稿缺字（整集通用）：「單頻平面電磁波」→ 单屏／单平平面电磁波、「偏振」→ 偏正、「司乃耳定律（Snell's law）」→ snare定律、「布魯斯特角（Brewster's angle）」→ Bruce的角、「良導體」→ 量导体、「共振腔」→ 共振枪、「駐波選頻」→ 助波选拼、「時變場」→ 十变／实变／识变、「介質」→ 戒指／界值、「$\varepsilon_0$」→ Y0、「$\chi_e, \chi_m$」→ 开E／开M／Ki1／KiN、「電導率 $\sigma_c$」→ 电导律 SigmaC、「導磁」→ 导词、「磁荷」→ 词贺／磁合、「複變函數論」→ 负变函数论、「亞佛加厥常數」→ 亚佛加绝常数、「反證法」→ 反正法、「共軛複數」→ 共二负数。

---

## 本集概要

本集為《電磁學（三）》開學第一堂課的總綱與理論基礎總整理：
1. **學期課程大綱**：由電磁場能量／動量守恆定律出發，依序講授無源區電磁波與偏振、絕緣介質界面入反折射與全反射、導體中之傳播與向導體入射、電磁波與物質交互作用、波導管與共振腔，最後三分之一至四分之一學期進入有源區之電磁輻射。
2. **最一般電磁學規律（三大支柱）**：系統整理時變場下之（一）**麥克斯韋方程組**（老天爺觀點 vs. 人類觀點，皆同時適用於真空與任意介質）、（二）**介質方程**（正式引入名詞並以 $\sigma_c$ 區分電導率與面電荷密度 $\sigma$）、（三）**時變場界面連接條件**（形式與靜場相同，但須強調對界面上**任意點、任意時刻 $t$** 皆成立，且說明 $\frac{\partial\vec{B}}{\partial t}$ 與 $\frac{\partial\vec{D}}{\partial t}$ 因不發散而不影響推導）。
3. **麥克斯韋方程組的內在聯繫**：最根本的分類是「動力學方程（法拉第＋安培，含 $\frac{\partial}{\partial t}$ 且反號相互制約）」與「初始／補充條件（兩條高斯定律，一旦 $t = 0$ 成立則往後恆成立）」。
4. **麥克斯韋方程組定解唯一性定理**：首度補上完整證明——在區域 $\Omega$ 給定源分佈、邊界條件與**初始條件**，以反證法搭配半正定能量型積分 $\int_\Omega \frac{1}{2}\left(\varepsilon_0\left|\vec{V}\right|^2 + \frac{1}{\mu_0}\left|\vec{W}\right|^2\right)d^3 r$ 證得定解唯一。

---

## 1. 《電磁學（三）》學期課程大綱

[▶ 00:00](https://youtu.be/P-zd_CfvJmo?t=0)

本學期主軸為**電磁波（electromagnetic waves）**，依序涵蓋：
1. **電磁場守恆律**：能量與能量流（第 102 集）、動量與動量流（第 103–104 集）。
2. **無源區電磁波與偏振**：無源區電／磁場波動方程、無限大三維真空中的單頻平面電磁行波、偏振定義（直線偏振、左旋與右旋圓偏振）。
3. **絕緣介質界面之入反折射**：反射定律與折射定律（司乃耳定律，Snell's law）、布魯斯特角（Brewster's angle）、全反射。
4. **導體與物質交互作用**：電磁波在導體中的傳播（比絕緣介質更複雜）、自絕緣／真空向導體表面入反折射、良導體與理想導體極限及理想導體表面邊界條件、電磁波與物質之極化交互作用。
5. **波導管與共振腔**：波導管（引導電磁波傳播）、共振腔（利用駐波原理選頻）。
6. **電磁輻射（有源區，約佔最後 $1/3\text{–}1/4$ 學期）**：一般電磁輻射公式、電偶極輻射、磁偶極輻射、點電荷輻射。

---

## 2. 最一般的電磁學規律（三大支柱）

[▶ 04:08](https://youtu.be/P-zd_CfvJmo?t=248) 進入時變場後，規律才真正達到「最一般」，分為三小部分介紹。

### 2.1 最一般的麥克斯韋方程組（微分形式）

[▶ 05:09](https://youtu.be/P-zd_CfvJmo?t=309) 所有場量與源量皆為 $\left(\vec{r}, t\right)$ 的顯函數。以下兩種寫法**皆同時適用於真空與任意介質背景**（不限線性／非線性、均勻／非均勻、各向同性／各向異性）：

1. **老天爺的觀點（不區分電荷與電流種類）** [▶ 05:39](https://youtu.be/P-zd_CfvJmo?t=339)：
   $$\nabla\cdot\vec{E} = \frac{\rho}{\varepsilon_0}, \qquad \nabla\cdot\vec{B} = 0, \qquad \nabla\times\vec{E} = -\frac{\partial\vec{B}}{\partial t}, \qquad \nabla\times\vec{B} - \mu_0\varepsilon_0\frac{\partial\vec{E}}{\partial t} = \mu_0\vec{J}$$
   用於任意介質時，只需認知到源為總量：
   $$\rho = \rho_{\mathrm{tot}} = \rho_f + \rho_b, \qquad \vec{J} = \vec{J}_{\mathrm{tot}} = \vec{J}_f + \vec{J}_b + \vec{J}_M$$
   其中 $\rho_b = -\nabla\cdot\vec{P}$、時變極化束縛電流 $\vec{J}_b = \frac{\partial\vec{P}}{\partial t}$（靜電時為 $\vec{0}$，時變場非零！）、磁化電流 $\vec{J}_M = \nabla\times\vec{M}$。
2. **人類／物理學家的觀點（可控放右側，不可控藏入 $\vec{D}, \vec{H}$）** [▶ 08:47](https://youtu.be/P-zd_CfvJmo?t=527)：
   代入 $\vec{D} \equiv \varepsilon_0\vec{E} + \vec{P}$（電位移向量場）與 $\vec{H} \equiv \frac{1}{\mu_0}\vec{B} - \vec{M}$（磁輔助場）：
   $$\nabla\cdot\vec{D} = \rho_f, \qquad \nabla\cdot\vec{B} = 0, \qquad \nabla\times\vec{E} = -\frac{\partial\vec{B}}{\partial t}, \qquad \nabla\times\vec{H} - \frac{\partial\vec{D}}{\partial t} = \vec{J}_f$$
   - 亦完全適用於真空背景：視真空為「最無聊、最簡單的介質」，其 $\vec{P} \equiv \vec{0}$、$\vec{M} \equiv \vec{0}$，故 $\vec{D} = \varepsilon_0\vec{E}$、$\vec{H} = \frac{1}{\mu_0}\vec{B}$，其中 $\varepsilon_0, \mu_0$ 即真空的電／磁性質純常數。

### 2.2 介質方程（Constitutive Relations）

[▶ 13:54](https://youtu.be/P-zd_CfvJmo?t=834) 正式引入「**介質方程**」一名詞，用以在宏觀層面描述介質的電性與磁性：

$$\vec{P} = \varepsilon_0\chi_e\vec{E}, \qquad \vec{M} = \chi_m\vec{H}, \qquad \vec{J}_f = \sigma_c\vec{E} \;\text{（歐姆定律）}$$

- 【口頭】**符號區分（$\sigma_c$ vs. $\sigma$）** [▶ 17:59](https://youtu.be/P-zd_CfvJmo?t=1079)：因字母不敷使用，電導率（conductivity）仍用希臘字母 $\sigma$，但右下角加小寫 $c$（conductor / conducting）記為 **$\sigma_c$**，以與面電荷密度 $\sigma$（總面電荷密度 $\sigma_{\mathrm{tot}}$、自由面電荷密度 $\sigma_f$）明確區隔。
- **一般依賴性與時間無關性** [▶ 15:27](https://youtu.be/P-zd_CfvJmo?t=927)：
  - 各向異性時 $\chi_e, \chi_m, \sigma_c$ 為二階張量（三維中為 $3\times 3$ 方陣）；非線性時為場（$\vec{E}$ 或 $\vec{H}$）之函數；非均勻時為空間座標 $\left(x, y, z\right)$ 之函數；
  - **重要**：即便在時變場下，$\chi_e, \chi_m, \sigma_c$ 仍**不顯含時間 $t$**（材質本身電／磁性不會隨時間變動，除非實驗中途燒毀爆炸等極端特例）。
- **歐姆定律通用性與複數性質預告** [▶ 20:34](https://youtu.be/P-zd_CfvJmo?t=1234)：
  - 絕緣體視為 $\sigma_c = 0$，故 $\vec{J}_f = \sigma_c\vec{E}$ 對導體與絕緣體皆通用；
  - 預告後續講導體中電磁波時，導體除 $\sigma_c > 0$ 外，其 $\chi_e$ 與 $\varepsilon$ 將取**複數（具虛部）**；但因自然界迄今尚未找到磁荷與磁流，所有介質皆不導磁，故 $\chi_m$ 恆取實數（虛部為零）。
- **鐵磁物質備註** [▶ 22:39](https://youtu.be/P-zd_CfvJmo?t=1359)：鐵磁現象需量子物理且具有「記憶」（取決於磁化歷程）；若硬要套用 $\vec{M} = \chi_m\vec{H}$，必須在數學上放寬函數定義允許**多值函數**（本學期仍不討論鐵磁）。

### 2.3 時變場中界面上的連接條件

[▶ 25:46](https://youtu.be/P-zd_CfvJmo?t=1546) 若兩介質交界面為曲面，則針對界面上所考察的點取其**切平面**處理（下標 $1, 2$ 分指兩側介質，$\vec{n}$ 由區域 2 指向區域 1）。

由四條麥克斯韋方程之積分形式巧妙施於界面，得：
1. $D_{1\perp} - D_{2\perp} = \sigma_f$
2. $B_{1\perp} - B_{2\perp} = 0$
3. $\vec{E}_{1\parallel} - \vec{E}_{2\parallel} = \vec{0}$
4. $\vec{H}_{1\parallel} - \vec{H}_{2\parallel} = \vec{K}_f\times\vec{n}$，或等價改寫為（4' 式，留作習題推導）：$\vec{n}\times\left(\vec{H}_1 - \vec{H}_2\right) = \vec{K}_f$

- **為何時變場多了 $-\frac{\partial\vec{B}}{\partial t}$ 與 $\frac{\partial\vec{D}}{\partial t}$，連接條件形式卻完全不變？** [▶ 31:32](https://youtu.be/P-zd_CfvJmo?t=1892)：
  - $\vec{B}$ 與 $\frac{\partial\vec{B}}{\partial t}$ 均為可測物理量，強度不可發散；同理，$\vec{D}$ 雖是輔助場，但依上學期期末考觀念題同樣不可發散，故 $\frac{\partial\vec{D}}{\partial t}$ 亦不發散；
  - 跨越界面取細長矩形迴路，將垂直邊寬度縮至趨近零時，迴路所圍面積趨於零，「趨近於零 $\times$ 不發散的有限量 $\to 0$」，故兩時間導數項在連接條件推導中皆不起作用！
- **時變場最關鍵補述** [▶ 29:23](https://youtu.be/P-zd_CfvJmo?t=1763)：這四條連接條件不僅適用於界面上**任意一點**，而且適用於**任意時刻 $t$**（後續推導反射與司乃耳折射定律的關鍵依據）。

### 2.4 理論架構分層、QED 與瞬時積分提醒

[▶ 38:14](https://youtu.be/P-zd_CfvJmo?t=2294)

- **完整理論基礎（共 12 條）**：
  - **真正具動力學意義（5 條）**：4 個麥克斯韋方程 ＋ 1 個羅倫茲力方程；
  - **補充輔助條件（7 條）**：3 個介質方程 ＋ 4 個界面連接條件（但連接條件源自麥克斯韋方程，邏輯地位極為尊貴，等同於麥克斯韋方程！）。
- 【口頭】**古典假微觀 vs. QED** [▶ 40:18](https://youtu.be/P-zd_CfvJmo?t=2418)：古典電磁學屬「假微觀」；真微觀正確理論為**量子電動力學（Quantum Electrodynamics, QED，1965 年諾貝爾物理獎，如費曼）**。原則上可由 QED 推導介質參數，但宏觀物體含亞佛加厥常數數量級的粒子，沒有電腦算得動，實務上須仰賴實驗物理學家量測並歸納出 $\chi_e, \chi_m, \sigma_c$。
- **瞬時積分提醒** [▶ 43:23](https://youtu.be/P-zd_CfvJmo?t=2603)：麥克斯韋方程組積分形式中的六個積分全皆為**瞬時積分**——積分變數 $\vec{r}$ 遍歷空間區域或曲面，而時間 $t$ 固定於實驗室慣性系之同一特定時刻（如 $\oint_{\partial\Omega}\vec{E}\left(\vec{r}, t\right)\cdot d\vec{a} = \frac{1}{\varepsilon_0}\int_\Omega \rho\left(\vec{r}, t\right)d^3 r = \frac{Q_\Omega\left(t\right)}{\varepsilon_0}$）。

---

## 3. 特例：最簡單介質中的麥克斯韋方程

[▶ 45:26](https://youtu.be/P-zd_CfvJmo?t=2726)

在**最簡單的介質**（線性、均勻、各向同性，包含真空）中，$\chi_e, \chi_m, \varepsilon, \mu, \varepsilon_r, \mu_r$ 皆為純常數，故 $\vec{D} = \varepsilon\vec{E}$、$\vec{B} = \mu\vec{H}$，麥克斯韋方程組簡化為：
$$\nabla\cdot\vec{E} = \frac{\rho_f}{\varepsilon}, \qquad \nabla\cdot\vec{B} = 0, \qquad \nabla\times\vec{E} = -\frac{\partial\vec{B}}{\partial t}, \qquad \nabla\times\vec{B} - \mu\varepsilon\frac{\partial\vec{E}}{\partial t} = \mu\vec{J}_f$$

---

## 4. 麥克斯韋方程組的內在聯繫：運動方程與初始條件

[▶ 47:33](https://youtu.be/P-zd_CfvJmo?t=2853)

1. **「有源／無源」分類並非最根本**：第 2、3 式無源僅因自然界尚未找到磁荷與磁流；若假設存在磁荷，四式皆有源。
2. **最根本的分類——是否含 $\frac{\partial}{\partial t}$** [▶ 49:38](https://youtu.be/P-zd_CfvJmo?t=2978)：
   - **真正動力學（運動方程）**：第 3 式（法拉第定律）與第 4 式（安培定律）皆含 $\frac{\partial}{\partial t}$ 且同時出現電與磁，使電與磁**互相激盪**，同時因兩者正負號相反，又**相互制約**，不致無限發散增長。
   - **初始／補充條件**：第 1 式（高斯定律）與第 2 式（磁高斯定律）不含時間導數，可視為後兩式的初始條件！
     - 驗證（以磁高斯定律為例）[▶ 51:43](https://youtu.be/P-zd_CfvJmo?t=3103)：對法拉第定律取散度，因物理量行為良好可交換偏微分順序：
       $$\nabla\cdot\left(\nabla\times\vec{E}\right) = 0 = -\nabla\cdot\left(\frac{\partial\vec{B}}{\partial t}\right) = -\frac{\partial}{\partial t}\left(\nabla\cdot\vec{B}\right)$$
       故 $\nabla\cdot\vec{B}$ 與時間無關；只要初始時刻 $t = 0$ 滿足 $\nabla\cdot\vec{B} = 0$，往後任意時刻皆自動成立！
     - 同理，對安培定律取散度並配合電荷守恆 $\nabla\cdot\vec{J} + \frac{\partial\rho}{\partial t} = 0$，得 $\frac{\partial}{\partial t}\left(\nabla\cdot\vec{E} - \frac{\rho}{\varepsilon_0}\right) = 0$，故高斯定律亦為安培定律的初始／補充條件！

---

## 5. 麥克斯韋方程組定解唯一性定理

[▶ 53:47](https://youtu.be/P-zd_CfvJmo?t=3227)

### 5.1 定解問題設定

在空間區域 $\Omega$ 內已知：
1. **源分佈**：區域 $\Omega$ 內處處已知 $\rho\left(\vec{r}, t\right)$ 與 $\vec{J}\left(\vec{r}, t\right)$；
2. **邊界條件**：邊界 $\partial\Omega$ 上處處已知 $\vec{E}\left(\vec{r}, t\right)$ 與 $\vec{B}\left(\vec{r}, t\right)$（對所有 $t$）；
3. **初始條件**（因麥克斯韋方程本質為運動方程，較靜場帕松／拉普拉斯方程多出此項）：在 $t = 0$ 時，區域 $\Omega$ 內處處已知 $\vec{E}\left(\vec{r}, 0\right)$ 與 $\vec{B}\left(\vec{r}, 0\right)$。

同時滿足麥克斯韋方程組、上述邊界條件與初始條件之解稱為**定解**。

### 5.2 反證法證明

[▶ 55:19](https://youtu.be/P-zd_CfvJmo?t=3319)

1. **假設存在兩組定解** $\left(\vec{E}_1, \vec{B}_1\right)$ 與 $\left(\vec{E}_2, \vec{B}_2\right)$，定義差值場：
   $$\vec{V}\left(\vec{r}, t\right) \equiv \vec{E}_1 - \vec{E}_2, \qquad \vec{W}\left(\vec{r}, t\right) \equiv \vec{B}_1 - \vec{B}_2$$
   因麥克斯韋方程組為**線性**，差值場滿足齊次（無源）方程：
   $$\nabla\cdot\vec{V} = 0, \qquad \nabla\cdot\vec{W} = 0, \qquad \nabla\times\vec{V} = -\frac{\partial\vec{W}}{\partial t}, \qquad \nabla\times\vec{W} = \mu_0\varepsilon_0\frac{\partial\vec{V}}{\partial t}$$
   且在邊界 $\partial\Omega$ 上恆有 $\vec{V} = \vec{0},\; \vec{W} = \vec{0}$，在初始時刻 $t = 0$ 於 $\Omega$ 內亦恆有 $\vec{V} = \vec{0},\; \vec{W} = \vec{0}$。
2. **構造能量型半正定積分並對時間微分** [▶ 58:58](https://youtu.be/P-zd_CfvJmo?t=3538)：
   $$\frac{d}{dt}\int_\Omega \frac{1}{2}\left(\varepsilon_0\left|\vec{V}\right|^2 + \frac{1}{\mu_0}\left|\vec{W}\right|^2\right)d^3 r = \int_\Omega \left(\varepsilon_0\vec{V}\cdot\frac{\partial\vec{V}}{\partial t} + \frac{1}{\mu_0}\vec{W}\cdot\frac{\partial\vec{W}}{\partial t}\right)d^3 r$$
   代入兩條旋度方程 $\frac{\partial\vec{V}}{\partial t} = \frac{1}{\mu_0\varepsilon_0}\nabla\times\vec{W}$ 與 $\frac{\partial\vec{W}}{\partial t} = -\nabla\times\vec{V}$，再運用向量微積分乘積規則 $\nabla\cdot\left(\vec{V}\times\vec{W}\right) = \vec{W}\cdot\left(\nabla\times\vec{V}\right) - \vec{V}\cdot\left(\nabla\times\vec{W}\right)$ 與散度定理 [▶ 1:01:35](https://youtu.be/P-zd_CfvJmo?t=3695)：
   $$= \frac{1}{\mu_0}\int_\Omega \left[\vec{V}\cdot\left(\nabla\times\vec{W}\right) - \vec{W}\cdot\left(\nabla\times\vec{V}\right)\right]d^3 r = -\frac{1}{\mu_0}\int_\Omega \nabla\cdot\left(\vec{V}\times\vec{W}\right)d^3 r = -\frac{1}{\mu_0}\oint_{\partial\Omega}\left(\vec{V}\times\vec{W}\right)\cdot d\vec{a} = 0$$
   （因邊界 $\partial\Omega$ 上處處 $\vec{V} = \vec{W} = \vec{0}$！）
3. **利用初始條件與半正定性質** [▶ 1:03:07](https://youtu.be/P-zd_CfvJmo?t=3787)：
   - 該積分對時間微分為零，故為與時間無關的常數；代入 $t = 0$ 之零初始條件，知此常數精確等於 $0$：
     $$\int_\Omega \frac{1}{2}\left(\varepsilon_0\left|\vec{V}\left(\vec{r}, t\right)\right|^2 + \frac{1}{\mu_0}\left|\vec{W}\left(\vec{r}, t\right)\right|^2\right)d^3 r = 0 \qquad \left(\forall\,t\right)$$
   - 因 $\varepsilon_0, \mu_0 > 0$ 且 $\left|\vec{V}\right|^2 \ge 0,\; \left|\vec{W}\right|^2 \ge 0$（**半正定**），一大堆半正定數之和為零，必使每一項處處恆為零：
     $$\vec{V}\left(\vec{r}, t\right) \equiv \vec{0}, \qquad \vec{W}\left(\vec{r}, t\right) \equiv \vec{0} \implies \vec{E}_1 \equiv \vec{E}_2,\;\; \vec{B}_1 \equiv \vec{B}_2$$
   定解唯一性得證！

> 【口頭】**全系列三次唯一性定理之共通心法** [▶ 1:06:17](https://youtu.be/P-zd_CfvJmo?t=3977)：從電磁學（一）靜電帕松／拉普拉斯唯一性、電磁學（二）靜磁唯一性，到此處麥克斯韋方程組唯一性，核心套路一律是**「反證法 ＋ 構造半正定之和（實數平方或複數 $z^* z = \left|z\right|^2 \ge 0$）等於零」**！

---

## ⚠️ 待確認清單

（本集無待確認項。講者姓名見第 001 集。）

---

*筆記依據中興大學物理系「電磁學（三）」1-1 錄影逐字稿（whisper large-v3-turbo，1:08:59）與課本 Griffiths Introduction to Electrodynamics 4th Ed. §7.3.3–§7.3.6 整理。*
