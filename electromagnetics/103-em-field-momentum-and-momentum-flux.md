---
course: 電磁學（三）（中興大學物理系）
episode: 103
lecture: 電磁學（三）1-3 電磁場的動量和動量流
date: 2021-09-29（YouTube 上傳日）
video: https://youtu.be/A5xwlE6zNow
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §8.2.2–§8.2.3（pp. 362–367，Eqs. 8.13–8.30，電磁場動量密度與麥克斯韋應力張量／動量流）（PDF pp. 381–386）
---

# 第 103 集 · 電磁學（三）1-3：電磁場的動量和動量流（羅倫茲力密度展開、並向量與二階張量運算、電磁動量流張量與雙重方向性）[▶ 影片](https://youtu.be/A5xwlE6zNow)

← 上一集：[102（電磁場的能量和能量流）](102-em-field-energy-and-energy-flux.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[104（電磁場的動量和動量流（續））](104-em-field-momentum-and-momentum-flux-continued.md) →

> **課程**：電磁學（三）（Electromagnetism III），國立中興大學物理學系 — 第 103 集
> **講者**：中興大學物理系教授（依第 52 集 `28:20` 與第 65 集 `55:00` 字幕推定為林立教授，待確認，見第 1 集）
> **來源**：YouTube 錄影逐字稿（41:14，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §8.2.2–§8.2.3（SI 單位制）
> **標記說明**：
> - `【口頭】` 講者口頭補充（波粒二象性、空間平移不變、譯名選擇）
> - `【課本補充】` 與課本 Griffiths 麥克斯韋應力張量正負號約定對照
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；正文已依上下文與物理意義修正

> ⚠️ 逐字稿缺字（整集通用）：「動量流」→ 动流（講者開玩笑還沒聽過人簡稱動流）、「二階張量」→ 二届丈量／二阶涨量／二层张量、「空間平移不變」→ 空间平易不变、「基本公設」→ 基本公社、「衝量」→ 充量、「羅倫茲力密度 $\vec{f}_L$」→ 罗伦之力密度 小FL、「磁荷」→ 词核、「法拉第定律」→ 法拉基定律、「並向量」→ 病向量（反對大陸稱「並矢」→ 病史）、「克羅內克 $\delta_{ij}$」→ Chronica delta／Chronic Delta、「啞指標」→ 哑巴、「亥姆霍茲方程」→ Helmholtz方程、「$\varepsilon_0$」→ Y0／一字笼零。

---

## 本集概要

延續上節課能量與能量流（坡印亭定理）的推導架構，本集由「**空間平移不變（基本公設）$\implies$ 孤立系統動量守恆**」出發，推導電磁場中的**動量密度**與**動量流二階張量**：
1. **觀念鋪墊**：電磁場儲存動量看似違反古典「動量屬於粒子」的直觀，但光電效應與康普敦散射已證實電磁波具粒子性（光子），故電磁場攜帶動量完全自然。
2. **羅倫茲力密度 $\vec{f}_L$ 的場量化**：將 $\vec{f}_L = \rho\vec{E} + \vec{J}\times\vec{B}$ 藉麥克斯韋方程組（補入零項 $\frac{1}{\mu_0}\left(\nabla\cdot\vec{B}\right)\vec{B}$ 使電、磁對稱）完全化為場的表達式，分離出動量密度時間變化項 $-\frac{\partial}{\partial t}\left[\varepsilon_0\left(\vec{E}\times\vec{B}\right)\right]$ 與剩餘四個電／磁對稱空間導數項。
3. **向量展開與二階張量工具**：以直角座標分量 $1, 2, 3$ 證明 $\left(\nabla\times\vec{E}\right)\times\vec{E} = \left(\vec{E}\cdot\nabla\right)\vec{E} - \frac{1}{2}\nabla\left(\vec{E}\cdot\vec{E}\right)$；從零引入**並向量（dyadic）**、**二階張量（rank-2 tensor）**、內積、散度及單位二階張量 $\overleftrightarrow{I}$。
4. **電磁場動量守恆式與雙重方向性**：將四項收攏為二階張量之散度，藉張量散度定理導出「電磁場動量減少率 ＝ 傳給電荷的羅倫茲力 ＋ 流出邊界的電磁動量流」，並從物理上點破為何能量流是一階向量（單重方向性），而動量流必須是二階張量（**雙重方向性**：流動方向 $\times$ 被帶走動量之分量方向）。

---

## 1. 觀念出發點：空間平移不變、全宇宙動量守恆與羅倫茲力密度

[▶ 00:00](https://youtu.be/A5xwlE6zNow?t=0)

- 【口頭】**電磁場為何能攜帶動量？** 動量在古典物理中常與粒子綁定，但近代物理的光電效應（愛因斯坦光量子理論）與康普敦散射實驗已證實電磁波同時具有粒子性（光子），因此電磁場內儲存動量與動量流毫無疑問。
- **理論出發點** [▶ 01:37](https://youtu.be/A5xwlE6zNow?t=97), [▶ 09:18](https://youtu.be/A5xwlE6zNow?t=558)：
  - **空間平移不變（基本公設）**：將座標原點選在臺中或臺北，不影響觀察同一物理現象所得的規律；此基本公設無法證明但極為合理，由此可推得**孤立系統動量守恆（全宇宙動量守恆）**。
  - 因此，電磁場系統在 $\Delta t$ 時段內傳給外界電荷的衝量 $\vec{F}_L\,\Delta t$，理應等於電磁場系統動量變化量的負值 $-\Delta\vec{P}_{\mathrm{EM}}$；兩側除以 $\Delta t$ 並取 $\Delta t \to 0^+$ 極限，預期應得：
    $$\vec{F}_L = -\frac{d\vec{P}_{\mathrm{EM}}}{dt}$$
- **首度引入「羅倫茲力密度 $\vec{f}_L$」** [▶ 02:39](https://youtu.be/A5xwlE6zNow?t=159)：
  - 如上節課般將點電荷想像成彌漫於有限範圍的電荷密度分佈 $\rho$，積分區域 $\Omega$ 略大於電荷分佈範圍（多補入 $\rho = 0$ 的區域不影響積分值）；
  - 定義**羅倫茲力密度（Lorentz force density）**：
    $$\vec{f}_L \equiv \rho\left(\vec{E} + \vec{v}\times\vec{B}\right) = \rho\vec{E} + \vec{J}\times\vec{B}, \qquad \vec{F}_L = \int_\Omega \vec{f}_L\,d^3 r$$

---

## 2. 將羅倫茲力密度化為純場量表達式

[▶ 04:43](https://youtu.be/A5xwlE6zNow?t=283)

以下先在**真空背景**推導（在最簡單介質中自動將 $\varepsilon_0 \to \varepsilon,\; \mu_0 \to \mu$ 即可）。暫先聚焦被積函數 $\vec{f}_L$：

1. **消去源 $\rho, \vec{J}$**：代入時變場高斯定律 $\rho = \varepsilon_0\nabla\cdot\vec{E}$ 與修正安培定律 $\vec{J} = \frac{1}{\mu_0}\nabla\times\vec{B} - \varepsilon_0\frac{\partial\vec{E}}{\partial t}$：
   $$\vec{f}_L = \varepsilon_0\left(\nabla\cdot\vec{E}\right)\vec{E} + \frac{1}{\mu_0}\left(\nabla\times\vec{B}\right)\times\vec{B} - \varepsilon_0\frac{\partial\vec{E}}{\partial t}\times\vec{B}$$
2. **兩招「後見之明」整理成電、磁對稱形式** [▶ 05:45](https://youtu.be/A5xwlE6zNow?t=345)：
   - 硬生生補入一個零項 $+\frac{1}{\mu_0}\left(\nabla\cdot\vec{B}\right)\vec{B} = \vec{0}$（因磁高斯定律於時變場仍成立），湊出與電項對稱的磁項；
   - 將 $-\varepsilon_0\frac{\partial\vec{E}}{\partial t}\times\vec{B}$ 改寫並代入法拉第定律 $\frac{\partial\vec{B}}{\partial t} = -\nabla\times\vec{E}$，再將外積順序翻轉使正負號與磁項一致 [▶ 08:16](https://youtu.be/A5xwlE6zNow?t=496)：
     $$-\varepsilon_0\frac{\partial\vec{E}}{\partial t}\times\vec{B} = -\varepsilon_0\frac{\partial}{\partial t}\left(\vec{E}\times\vec{B}\right) + \varepsilon_0\vec{E}\times\frac{\partial\vec{B}}{\partial t} = -\frac{\partial}{\partial t}\left[\varepsilon_0\left(\vec{E}\times\vec{B}\right)\right] + \varepsilon_0\left(\nabla\times\vec{E}\right)\times\vec{E}$$
3. **彙整五項** [▶ 07:16](https://youtu.be/A5xwlE6zNow?t=436)：
   $$\vec{f}_L = -\frac{\partial}{\partial t}\left[\varepsilon_0\left(\vec{E}\times\vec{B}\right)\right] + \underbrace{\varepsilon_0\left[\left(\nabla\cdot\vec{E}\right)\vec{E} + \left(\nabla\times\vec{E}\right)\times\vec{E}\right]}_{\text{電的部分（兩項）}} + \underbrace{\frac{1}{\mu_0}\left[\left(\nabla\cdot\vec{B}\right)\vec{B} + \left(\nabla\times\vec{B}\right)\times\vec{B}\right]}_{\text{磁的部分（兩項）}}$$
   - 第一項對 $\Omega$ 體積分後即為 $-\frac{d}{dt}\int_\Omega \varepsilon_0\left(\vec{E}\times\vec{B}\right)d^3 r$（電磁場儲存動量之時間變化率負值）；
   - 多出來的四項（電兩項、磁兩項，形式完全對稱）依全宇宙動量守恆必須重新詮釋——它們正是**電磁動量流（二階張量）**！

---

## 3. 處理電、磁對稱項與引入並向量／二階張量

因電、磁兩部分結構完全對稱，以下只對**電的部分**展開推導，磁的部分完全比照辦理。

### 3.1 證明 $\left(\nabla\times\vec{E}\right)\times\vec{E} = \left(\vec{E}\cdot\nabla\right)\vec{E} - \frac{1}{2}\nabla\left(\vec{E}\cdot\vec{E}\right)$

[▶ 10:22](https://youtu.be/A5xwlE6zNow?t=622) 採用直角座標下標 $1, 2, 3$（便於使用求和記號），先看第 1 分量：
$$\left[\left(\nabla\times\vec{E}\right)\times\vec{E}\right]_1 = \left(\frac{\partial E_1}{\partial x_3} - \frac{\partial E_3}{\partial x_1}\right)E_3 - \left(\frac{\partial E_2}{\partial x_1} - \frac{\partial E_1}{\partial x_2}\right)E_2 = \left(E_2\frac{\partial E_1}{\partial x_2} + E_3\frac{\partial E_1}{\partial x_3}\right) - \left(E_2\frac{\partial E_2}{\partial x_1} + E_3\frac{\partial E_3}{\partial x_1}\right)$$
- 加一項再減同一項 $\pm E_1\frac{\partial E_1}{\partial x_1}$（講者於 [▶ 12:56](https://youtu.be/A5xwlE6zNow?t=776) 當場更正板書分量下標筆誤），合併得：
  $$\left[\left(\nabla\times\vec{E}\right)\times\vec{E}\right]_1 = \left(\vec{E}\cdot\nabla\right)E_1 - \frac{1}{2}\frac{\partial}{\partial x_1}\left(\vec{E}\cdot\vec{E}\right)$$
- 推廣至三個分量（留意 $\nabla\left(\vec{E}\cdot\vec{E}\right)$ 是對純量場取**梯度**，且算符 $\left(\vec{E}\cdot\nabla\right)\vec{E}$ 僅適用於直角座標系）[▶ 14:58](https://youtu.be/A5xwlE6zNow?t=898)：
  $$\left(\nabla\times\vec{E}\right)\times\vec{E} = \left(\vec{E}\cdot\nabla\right)\vec{E} - \frac{1}{2}\nabla\left(\left|\vec{E}\right|^2\right)$$

### 3.2 合併 $\left(\nabla\cdot\vec{E}\right)\vec{E} + \left(\vec{E}\cdot\nabla\right)\vec{E}$

[▶ 16:00](https://youtu.be/A5xwlE6zNow?t=960) 利用直角座標單位基向量為常向量（$\frac{\partial\vec{e}_i}{\partial x_j} = \vec{0}$），將前兩項寫成雙重求和（避免重覆指標，改用 $i, j$）：
$$\left(\nabla\cdot\vec{E}\right)\vec{E} + \left(\vec{E}\cdot\nabla\right)\vec{E} = \sum_{i=1}^3\sum_{j=1}^3 \left(\frac{\partial E_j}{\partial x_j}E_i + E_j\frac{\partial E_i}{\partial x_j}\right)\vec{e}_i = \sum_{i=1}^3\sum_{j=1}^3 \frac{\partial}{\partial x_j}\left(E_j E_i\right)\vec{e}_i$$

### 3.3 並向量（Dyadic）與二階張量（Rank-2 Tensor）速成

[▶ 20:08](https://youtu.be/A5xwlE6zNow?t=1208)

- **並向量（dyadic）**：將兩個向量 $\vec{V}, \vec{W}$ 並排書寫成 $\vec{V}\vec{W}$，中間既不放點（$\cdot$）也不放叉（$\times$），構成第三種向量乘法（滿足對向量加法之分配律）：
  $$\vec{V}\vec{W} = \sum_{i=1}^3\sum_{j=1}^3 V_i W_j\,\vec{e}_i\vec{e}_j$$
  - 【口頭】講者說明大陸教科書稱之為「並矢」（因稱向量為矢量），但因個人不喜歡諧音聯想，本課程一律稱「**並向量**」。
- **張量階數直觀判別** [▶ 24:43](https://youtu.be/A5xwlE6zNow?t=1483)：
  - **零階張量（純量）**：描述分量需要 $0$ 個下標；
  - **一階張量（向量）**：描述分量需要 $1$ 個下標（$3\times 1$ 行矩陣）；
  - **二階張量（$\overleftrightarrow{T} = \sum_{i,j} T_{ij}\,\vec{e}_i\vec{e}_j$）**：描述分量需要 $2$ 個下標（$3\times 3$ 方陣，共 9 個分量；如各向異性介質之 $\chi_e, \varepsilon$）；並向量 $\vec{V}\vec{W}$ 屬特殊的二階張量；
  - **三階／$n$ 階張量**：依此類推需 $3$ 個／$n$ 個下標。
- **運算規則** [▶ 27:20](https://youtu.be/A5xwlE6zNow?t=1640)：
  1. **加法**：唯有**同階張量**相加才有意義（對應分量相加）；
  2. **一階與二階張量內積**：不換順序，內積作用於相鄰基向量（如 $\vec{e}_i\cdot\vec{e}_j = \delta_{ij}$），結果得一新向量（一階張量）：
     $$\vec{A}\cdot\overleftrightarrow{T} = \sum_{i,j,k} A_i T_{jk}\left(\vec{e}_i\cdot\vec{e}_j\right)\vec{e}_k = \sum_{j,k} A_j T_{jk}\,\vec{e}_k$$
     - **跨集勘誤註（見[第 104 集](104-em-field-momentum-and-momentum-flux-continued.md) 開場修正）**：講者於本集 `28:00–29:30` 口誤將上式展開說成「總共 9 項、6 項為零、3 項存活」，下節課開場已更正為：3 個分量與 9 個分量相乘展開**總共 $3\times 9 = 27$ 項，其中 18 項為零、9 項存活**（即上式對 $j, k \in \{1, 2, 3\}$ 之 9 項和）。
  3. **二階張量場取散度（$\nabla\cdot\overleftrightarrow{T}$）** [▶ 29:56](https://youtu.be/A5xwlE6zNow?t=1796)：因直角座標基向量偏微為零，
     $$\nabla\cdot\overleftrightarrow{T} = \left(\sum_k \vec{e}_k\frac{\partial}{\partial x_k}\right)\cdot\left(\sum_{i,j} T_{ij}\,\vec{e}_i\vec{e}_j\right) = \sum_{i,j} \frac{\partial T_{ij}}{\partial x_i}\vec{e}_j$$
  4. **驗證並向量 $\vec{E}\vec{E}$ 之散度** [▶ 31:30](https://youtu.be/A5xwlE6zNow?t=1890)：利用克羅內克符號 $\delta_{ij}$ 與啞指標更名，立得：
     $$\nabla\cdot\left(\vec{E}\vec{E}\right) = \sum_{i,j}\frac{\partial}{\partial x_j}\left(E_j E_i\right)\vec{e}_i = \left(\nabla\cdot\vec{E}\right)\vec{E} + \left(\vec{E}\cdot\nabla\right)\vec{E}$$
  5. **引入單位二階張量 $\overleftrightarrow{I}$ 收納梯度項** [▶ 35:06](https://youtu.be/A5xwlE6zNow?t=2106)：定義單位二階張量
     $$\overleftrightarrow{I} \equiv \vec{e}_1\vec{e}_1 + \vec{e}_2\vec{e}_2 + \vec{e}_3\vec{e}_3 \qquad \left(\text{分量為 } 3\times 3 \text{ 單位矩陣 } \delta_{ij}\right)$$
     則純量場之梯度可改寫為二階張量場之散度（留給學生自行驗算）：
     $$\nabla\left(\frac{1}{2}\left|\vec{E}\right|^2\right) = \nabla\cdot\left(\frac{1}{2}\left|\vec{E}\right|^2\overleftrightarrow{I}\right), \qquad \nabla\left(\frac{1}{2}\left|\vec{B}\right|^2\right) = \nabla\cdot\left(\frac{1}{2}\left|\vec{B}\right|^2\overleftrightarrow{I}\right)$$

---

## 4. 電磁場動量守恆方程與動量流的「雙重方向性」

[▶ 34:06](https://youtu.be/A5xwlE6zNow?t=2046)

### 4.1 定義電磁動量流二階張量 $\overleftrightarrow{T}$ 與張量散度定理

將上述結果代回 $\vec{F}_L = \int_\Omega \vec{f}_L\,d^3 r$，移項並將負號搬入括號內（使原本帶負號的 $-\frac{1}{2}\left|\vec{E}\right|^2\overleftrightarrow{I}$ 與 $-\frac{1}{2}\left|\vec{B}\right|^2\overleftrightarrow{I}$ 負負得正）[▶ 34:36](https://youtu.be/A5xwlE6zNow?t=2076)，定義**電磁動量流二階張量** $\overleftrightarrow{T}$：

$$\overleftrightarrow{T} \equiv -\varepsilon_0\vec{E}\vec{E} - \frac{1}{\mu_0}\vec{B}\vec{B} + \frac{1}{2}\left(\varepsilon_0\left|\vec{E}\right|^2 + \frac{1}{\mu_0}\left|\vec{B}\right|^2\right)\overleftrightarrow{I}$$

再對 $\int_\Omega \nabla\cdot\overleftrightarrow{T}\,d^3 r$ 套用**二階張量場之散度定理**（證明過程與一階向量場散度定理完全相同，留給學生當習題複習）[▶ 37:10](https://youtu.be/A5xwlE6zNow?t=2230)，最終得到電磁場動量守恆式：

$$-\frac{d}{dt}\int_\Omega \varepsilon_0\left(\vec{E}\times\vec{B}\right)d^3 r = \vec{F}_L + \oint_{\partial\Omega} d\vec{a}\cdot\overleftrightarrow{T}$$

- **物理詮釋** [▶ 38:13](https://youtu.be/A5xwlE6zNow?t=2293)：區域 $\Omega$ 內電磁場儲存動量（動量密度 $\vec{g} = \varepsilon_0\vec{E}\times\vec{B}$）隨時間的**減少率**，恰好等於**傳遞給帶電粒子的羅倫茲力（單位時間衝量）$\vec{F}_L$** 加上**由邊界面 $\partial\Omega$ 流出區域的電磁動量流 $\oint_{\partial\Omega} d\vec{a}\cdot\overleftrightarrow{T}$**！
- 【課本補充】**與 Griffiths 麥克斯韋應力張量之正負號對照**：課本 Griffiths Eq. (8.17)（p. 363）定義的麥克斯韋應力張量為 $T^{\text{Griffiths}}_{ij} = \varepsilon_0\left(E_i E_j - \frac{1}{2}\delta_{ij}E^2\right) + \frac{1}{\mu_0}\left(B_i B_j - \frac{1}{2}\delta_{ij}B^2\right)$，其整體正負號與本集定義的「向外動量流張量 $\overleftrightarrow{T}$」恰好相反（即本集之 $\overleftrightarrow{T} = -\overleftrightarrow{T}_{\text{Griffiths}}$，與 Griffiths Eq. 8.27/8.30 所述「動量流為 $-\overleftrightarrow{T}_{\text{Griffiths}}$」完全一致）。

### 4.2 為什麼動量流必須是二階張量？——雙重方向性！

[▶ 38:43](https://youtu.be/A5xwlE6zNow?t=2323)

- **能量流（坡印亭向量 $\vec{S}$）是向量（一階張量）**：流動本身有方向性，但被流動帶走的「能量」是純量（無方向性）$\implies$ 僅具**單重方向性**。
- **動量流（$\overleftrightarrow{T}$）是二階張量**：流動本身有方向性，而被流動帶走的「動量」本身也是向量、同樣有方向性 $\implies$ 具備**雙重方向性**！
  - 例如沿 $x$ 方向流出的動量流，被它帶走的動量可以是動量的 $x$ 分量、$y$ 分量或 $z$ 分量；流動方向（3 種）$\times$ 動量分量方向（3 種）排列組合恰有 **$3\times 3 = 9$ 種可能**，這正是二階張量有 9 個分量的物理本質！

（註：下週一開課（第 104 集）將續講本題剩餘細節與總整理，隨後進入無源區電磁場波動方程與亥姆霍茲方程。）

---

## ⚠️ 待確認清單

（本集無待確認項。講者姓名見第 001 集。）

---

*筆記依據中興大學物理系「電磁學（三）」1-3 錄影逐字稿（whisper large-v3-turbo，41:14）與課本 Griffiths Introduction to Electrodynamics 4th Ed. §8.2.2–§8.2.3 整理。*
