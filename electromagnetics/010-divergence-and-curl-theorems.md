---
course: 電磁學（一）（中興大學物理系）
episode: 10
lecture: 電磁學（一）4-1 數學工具（散度旋度定理）
date: 2020-09-29（YouTube 上傳日）
video: https://youtu.be/rgthegBqveo
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §1.3.4（p. 31）、§1.3.5（p. 34）、§1.2.6–1.2.7（pp. 20–24）、Appendix A.4–A.5（pp. 577–580）（PDF pp. 50, 53, 39–43, 596–599）
---

# 第 10 集 · 電磁學（一）4-1：旋度定義的修正、散度定理、旋度定理與十個向量恆等式 [▶ 影片](https://youtu.be/rgthegBqveo)

← 上一集：[009（純向量場的積分）](009-vector-field-integrals.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[011（純量場向量場的偏微分公式）](011-vector-calculus-product-rules.md) →

> **課程**：電磁學（一）（Electromagnetism I），國立中興大學物理學系 — 第 10 集
> **講者**：中興大學物理系教授（姓名待確認，見第 001 集待確認清單）
> **來源**：YouTube 錄影逐字稿（53:08，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §1.3.4–1.3.5、§1.2.6–1.2.7、Appendix A.4–A.5（課本 pp. 20–24, 31–36, 577–580；PDF pp. 39–43, 50–55, 596–599）
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【Q&A】` 學生主動提問與回答
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：whisper 將本集常見術語聽錯如下——「向量場」→ 上量場／上量長、「散度」→ 閃度／散渡、「旋度」→ 旋路／旋渡／懸渡／懸度、「面積元」→ 面積源／面積圓、「體積元」→ 體積人／體積圓、「線積分」→ 限積分、「教學影片」→ 碑板／教程、「抵消」→ 一条掉／两两相超／兩兩相燒、「不太通順」→ 不胜通顺、「$d\vec{A}$」→ 比A、「$\vec{e}_{q_1}$」→ EQE、「偏微分」→ 偏为分／片位分、「封閉曲面」→ 风景区面、「恆等式」→ 横等／橫整／橫項式、「微積分基本定理」→ 維基分基本定理／違積分基本定理、「微分跟積分互為反運算」→ 違分跟積分互違反運算、「表達式」→ 表達師／表達詩／運算師、「梯度定理」→ 低度定理／反度定理（13:54、18:37 兩處）、「臨（零）正」→ 临正、「梯度」→ 弃度、「純量場」→ 存量場／纯亮场、「外積」→ 外機／外景、「算符」→ 算幅／钻符、「拉普拉斯（Laplace）算符」→ 拉帕斯算符、「直角座標系」→ 指教坐標系／举举的在直角作标系、「球座標系／圓柱座標系」→ 求坐標系／援助坐標系、「偷雞取巧」→ 偷機取巧／脱机取潮、「習題」→ 喜庭、「推導」→ 追悼、「耐著性子」→ 耐着性质、「打瞌睡」→ 打课睡、「物理系」→ 物理器、「旁觀者」→ 從關人／周到尾。另外 `31:31`、`33:59–39:52`、`47:03–47:53` 為板書空檔的 whisper 靜音幻覺字幕（多語亂碼、「醬汁」「中文字幕志愿者」等），正文略過。

> 這一集先修正第 008 集旋度定義的寫法：分母要寫成**面積元向量的第 1 分量** $dA_1$，這樣「$d\vec{A}$ 改取 $-\vec{e}_{q_1}$ 方向，結果不變」的第二個負號就很清楚。接著證明**散度定理**與**旋度定理**（Stokes 定理）：把區域虛擬地分割成無限多個無限小的體積元（面積元），套散度（旋度）定義，相鄰共用面（邊）上的積分因方向相反而**兩兩相消**，只剩最外面的邊界。老師也說明散度定理只是**微積分基本定理的推廣**。最後列出下週要證明的**十個向量恆等式**，以及哪些表達式根本沒有定義。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 修正：旋度定義的分母與分量記號](#1-修正旋度定義的分母與分量記號)
- [2. 散度定理](#2-散度定理)
  - [2.1 定理內容](#21-定理內容)
  - [2.2 證明：無限細分、兩兩相消](#22-證明無限細分兩兩相消)
  - [2.3 散度定理是微積分基本定理的推廣](#23-散度定理是微積分基本定理的推廣)
- [3. 旋度定理（Stokes 定理）](#3-旋度定理stokes-定理)
  - [3.1 定理內容](#31-定理內容)
  - [3.2 證明：面積元的邊界線積分兩兩相消](#32-證明面積元的邊界線積分兩兩相消)
- [4. 預告：十個向量恆等式](#4-預告十個向量恆等式)
  - [4.1 十個恆等式](#41-十個恆等式)
  - [4.2 沒有定義的表達式](#42-沒有定義的表達式)
  - [4.3 證明計畫與「只能用在直角座標」的提醒](#43-證明計畫與只能用在直角座標的提醒)
- [5. 一頁速查表](#5-一頁速查表)
- [6. 與後續集數的連結](#6-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本（Griffiths 4th Ed.） |
|---|---|---|
| 修正第 008 集旋度定義的寫法；分量記號 | [▶ 00:00](https://youtu.be/rgthegBqveo?t=0) | — |
| 散度定理與證明 | [▶ 03:35](https://youtu.be/rgthegBqveo?t=215) | §1.3.4 Eq. (1.56)（p. 31）；App. A.4 |
| 散度定理是微積分基本定理的推廣 | [▶ 13:54](https://youtu.be/rgthegBqveo?t=834) | §1.3.2（p. 29） |
| 旋度定理與證明 | [▶ 19:07](https://youtu.be/rgthegBqveo?t=1147) | §1.3.5 Eq. (1.57)（p. 34）；App. A.5 |
| 十個向量恆等式（預告）、沒有定義的表達式 | [▶ 30:49](https://youtu.be/rgthegBqveo?t=1849) | §1.2.6 product rules（p. 21）、§1.2.7（p. 22） |

---

## 1. 修正：旋度定義的分母與分量記號

[▶ 00:00](https://youtu.be/rgthegBqveo?t=0)

【Q&A】第 008 集（約 18–20 分鐘處）定義旋度第 1 分量時，有學生下課來問（第 009 集開頭老師也回答過）：把 $q_2 q_3$ 平面裡那個小面積元的方向，從 $+\vec{e}_{q_1}$ 改成 $-\vec{e}_{q_1}$，得到的 $\left(\nabla\times\vec{V}\right)_1$ 會不會差一個負號（[▶ 00:31](https://youtu.be/rgthegBqveo?t=31)）？

**答案：不會**（[▶ 01:01](https://youtu.be/rgthegBqveo?t=61)）。

- 面積元方向反過來，依右手定則，線積分方向也反過來，**分子**出一個負號。
- 還有**第二個負號**，從**分母**出來，兩個負號抵消（[▶ 01:31](https://youtu.be/rgthegBqveo?t=91)）。

老師發現原本板書的寫法讓「分母出負號」這件事太隱晦，句子也不通順，所以擦掉重寫（[▶ 02:02](https://youtu.be/rgthegBqveo?t=122)）：

> **修正後的旋度第 1 分量定義**
> $$
> \left(\nabla\times\vec{V}\right)_1 \equiv \frac{\displaystyle\oint_{\partial\left(dA\right)}\vec{V}\cdot d\vec{r}}{dA_1}
> $$
> 分母是面積元**向量** $d\vec{A}$ 的**第 1 分量** $dA_1$（[▶ 02:32](https://youtu.be/rgthegBqveo?t=152)）：
> - $d\vec{A}$ 取沿 $+\vec{e}_{q_1}$ 方向：$dA_1 = +dA$；
> - $d\vec{A}$ 取沿 $-\vec{e}_{q_1}$ 方向：$dA_1 = -dA$，負號就出在這裡。
>
> 其中 $dA = h_2 h_3\,dq_2\,dq_3$ 是面積大小。

（第 009 集開頭的同一個 Q&A 見 [009](009-vector-field-integrals.md)。）

**分量記號**（[▶ 03:04](https://youtu.be/rgthegBqveo?t=184)）：也有學生問到老師的記號。

- 「$\vec{V}$ 的第 1 分量」指的是純量 $V_1$（老師板書寫成向量或向量場加下標／括號 1）。
- 如果要講 $V_1\,\vec{e}_{q_1}$，老師稱為「$\vec{V}$ 的**第 1 分量向量**」（[▶ 03:35](https://youtu.be/rgthegBqveo?t=215)）。用詞很小心。

---

## 2. 散度定理

[▶ 03:35](https://youtu.be/rgthegBqveo?t=215)

### 2.1 定理內容

散度的定義裡，$\nabla$ 的三個分量都只對 $\vec{r}$ 的三個分量取偏微分，和 $t$ 無關。所以講 $\vec{V}\left(\vec{r}, t\right)$ 的散度定理時，**從頭到尾把時刻 $t$ 固定不動**，讓它暫時當旁觀者（[▶ 04:09](https://youtu.be/rgthegBqveo?t=249)）。

> **散度定理（divergence theorem）**（[▶ 04:39](https://youtu.be/rgthegBqveo?t=279)）
> $$
> \int_{\Omega}\left(\nabla\cdot\vec{V}\right)d^3 r = \oint_{S = \partial\Omega}\vec{V}\cdot d\vec{A}
> $$
> - $\Omega$：空間中任何一個區域；$S = \partial\Omega$：包住它的封閉曲面。
> - $d^3 r$ 就是以前寫的 $dV$，強調它是**三維**的小體積元，所以左邊本質上是三重積分。
> - **前提**：$\vec{V}$ 的三個分量是行為良好的函數，至少一次可偏微分，通常是多次可偏微分（[▶ 05:09](https://youtu.be/rgthegBqveo?t=309)）。

### 2.2 證明：無限細分、兩兩相消

[▶ 05:39](https://youtu.be/rgthegBqveo?t=339)

1. **虛擬分割**：在腦袋裡把 $\Omega$ 做無限細微的分割，切成無窮多塊體積是 $0^+$ 立方的小矩形體（小體積元）。$\Omega$ 就變成這些無限小體積元的疊加（[▶ 06:09](https://youtu.be/rgthegBqveo?t=369)）：
   $$
   \int_{\Omega}\left(\nabla\cdot\vec{V}\right)d^3 r = \sum_{k}\int_{dV_k}\left(\nabla\cdot\vec{V}\right)d^3 r
   $$
   依積分的定義，求和符號可以拿到積分外面（[▶ 06:39](https://youtu.be/rgthegBqveo?t=399)）。
2. **套散度定義**：每一項已經是對一個無限小體積元的體積分，積分符號可以不寫。由散度的定義（第 007 集）（[▶ 07:09](https://youtu.be/rgthegBqveo?t=429)）：
   $$
   \left(\nabla\cdot\vec{V}\right)dV_k = \oint_{\partial\left(dV_k\right)}\vec{V}\cdot d\vec{A}
   $$
   無限小矩形體的表面仍是六個面，每面面積是 $0^+$ 平方；它小到只包含一個點（[▶ 07:40](https://youtu.be/rgthegBqveo?t=460)）。
3. **加總**：依積分的定義，所有小體積元表面的面積分加起來，就是「在所有那些面加總起來的面上」做面積分（[▶ 08:41](https://youtu.be/rgthegBqveo?t=521)）：
   $$
   \int_{\Omega}\left(\nabla\cdot\vec{V}\right)d^3 r = \sum_{k}\oint_{\partial\left(dV_k\right)}\vec{V}\cdot d\vec{A}
   $$
4. **兩兩相消**（[▶ 09:12](https://youtu.be/rgthegBqveo?t=552)）：看 $\Omega$ 中間的一個小體積元（圖上黃色），上下左右前後各有一個鄰居，共六個，緊緊靠在一起（老師為了清楚故意畫得分開一點，[▶ 09:45](https://youtu.be/rgthegBqveo?t=585)）。
   - 套散度定義時，$d\vec{A}$ 取**外法線方向**（[▶ 10:17](https://youtu.be/rgthegBqveo?t=617)）。
   - 相鄰兩個體積元**共用的那個面**，對兩者來說外法線方向**兩兩相反**，但 $dA$ 大小一樣（[▶ 10:48](https://youtu.be/rgthegBqveo?t=648)）。
   - 所以共用面上的兩個面積分大小一樣、正負號相反，**兩兩相消**（[▶ 11:21](https://youtu.be/rgthegBqveo?t=681)）。
5. **只剩邊界**（[▶ 11:51](https://youtu.be/rgthegBqveo?t=711)）：兩兩相消只發生在 $\Omega$ **內部**相鄰體積元的共用面上。如果某個體積元的某一面已經是 $\Omega$ 本身的邊界，旁邊沒有鄰居，那個面積分就沒有東西把它消掉，會保留下來（[▶ 12:22](https://youtu.be/rgthegBqveo?t=742)）。所以最後只剩 $\partial\Omega$ 上的面積分（[▶ 12:52](https://youtu.be/rgthegBqveo?t=772)）：
   $$
   \int_{\Omega}\left(\nabla\cdot\vec{V}\right)d^3 r = \oint_{\partial\Omega}\vec{V}\cdot d\vec{A} \qquad \square
   $$

證明過程中時間變數一直固定不動，所以**散度定理對靜場、時變場都適用**（[▶ 13:22](https://youtu.be/rgthegBqveo?t=802)）。

【課本補充】Griffiths 4th Ed. Appendix A.4（pp. 577–579）用同樣的「切成無限小塊、內部面兩兩相消」論證散度定理（Fig. A.3）；正文 §1.3.4 Eq. (1.56)（p. 31）寫成 $\int_{\mathcal{V}}\left(\nabla\cdot\vec{v}\right)d\tau = \oint_{\mathcal{S}}\vec{v}\cdot d\vec{a}$，課本稱為「散度的基本定理」，也叫 Gauss 定理或 Green 定理。

### 2.3 散度定理是微積分基本定理的推廣

[▶ 13:54](https://youtu.be/rgthegBqveo?t=834)

上週（第 009 集）講完梯度定理時說過，它只是大一微積分「微積分基本定理」的簡單推廣（從單變數推廣到三變數）。散度定理**也是**微積分基本定理的推廣（[▶ 14:25](https://youtu.be/rgthegBqveo?t=865)）。

為了解說方便，讓 $\Omega$ 是一個**有限大小的矩形體**，就能放心用直角座標（[▶ 14:57](https://youtu.be/rgthegBqveo?t=897)）。$\partial\Omega$ 是它的六個矩形面（[▶ 15:28](https://youtu.be/rgthegBqveo?t=928)）：

$$
\int_{\Omega}\left(\frac{\partial V_x}{\partial x} + \frac{\partial V_y}{\partial y} + \frac{\partial V_z}{\partial z}\right)dx\,dy\,dz = \oint_{\partial\Omega}\vec{V}\cdot d\vec{A}\quad\left(\text{右邊寫開有六項}\right)
$$

右邊六項中，兩項的 $d\vec{A}$ 沿 $\pm\vec{e}_x$，兩項沿 $\pm\vec{e}_y$，兩項沿 $\pm\vec{e}_z$（[▶ 15:59](https://youtu.be/rgthegBqveo?t=959)）。單挑左邊的 $\partial V_x/\partial x$ 那一項和右邊 $d\vec{A}$ 沿 $\pm\vec{e}_x$ 的兩項來比（[▶ 16:33](https://youtu.be/rgthegBqveo?t=993)）：

- 兩邊都有 $dy$、$dz$ 的積分，先不看。
- 右邊：$d\vec{A}$ 沿 $\pm\vec{e}_x$，因為正交，內積只把 $V_x$ 挑出來（[▶ 17:04](https://youtu.be/rgthegBqveo?t=1024)）。
- 左邊：$\partial V_x/\partial x$ 是 $y$、$z$ 固定不動時對 $x$ 的偏微分（[▶ 17:34](https://youtu.be/rgthegBqveo?t=1054)）。
- 於是就是「**微分和積分互為反運算**」，也就是微積分基本定理；積分從 $a$ 到 $b$ 得「上限減下限」（[▶ 18:05](https://youtu.be/rgthegBqveo?t=1085)）。

老師只做粗略解釋，細節（把右邊「上限減下限」的式子完整寫出來）請大家回去自己分析。結論：散度定理是微積分基本定理的推廣，而且推得更遠——不但從單變數推到三變數，還推到**向量場**（三個分量，每個分量都是三變數函數；$t$ 不管）（[▶ 18:37](https://youtu.be/rgthegBqveo?t=1117)）。

> 以下**不是逐字稿內容**，是依上面的思路補完的細節：設 $\Omega = \left[a_1, b_1\right]\times\left[a_2, b_2\right]\times\left[a_3, b_3\right]$。
> $$
> \int_{a_3}^{b_3}\!\!\int_{a_2}^{b_2}\!\left[\int_{a_1}^{b_1}\frac{\partial V_x}{\partial x}dx\right]dy\,dz = \int_{a_3}^{b_3}\!\!\int_{a_2}^{b_2}\left[V_x\left(b_1, y, z\right) - V_x\left(a_1, y, z\right)\right]dy\,dz
> $$
> 右邊在 $x = b_1$ 的面上 $d\vec{A} = +dy\,dz\,\vec{e}_x$，給出 $+V_x\left(b_1, y, z\right)$；在 $x = a_1$ 的面上外法線朝 $-\vec{e}_x$，$d\vec{A} = -dy\,dz\,\vec{e}_x$，給出 $-V_x\left(a_1, y, z\right)$。兩邊完全相同，「上限減下限」正是兩個對面的面積分。$y$、$z$ 兩項同理。

**旋度定理**也是微積分基本定理的推廣；怎麼推廣，完全留給大家自己找（[▶ 19:07](https://youtu.be/rgthegBqveo?t=1147)；[▶ 30:19](https://youtu.be/rgthegBqveo?t=1819) 再次提到，當成簡單習題）。

---

## 3. 旋度定理（Stokes 定理）

[▶ 19:38](https://youtu.be/rgthegBqveo?t=1178)

### 3.1 定理內容

一樣，從頭到尾時間變數 $t$ 被暫時固定不動。

> **旋度定理（curl theorem / Stokes' theorem）**
> $$
> \int_{S}\left(\nabla\times\vec{V}\right)\cdot d\vec{A} = \oint_{L = \partial S}\vec{V}\cdot d\vec{r}
> $$
> - $S$：任何一個面，可以是平面，也可以是彎彎曲曲的曲面（[▶ 20:10](https://youtu.be/rgthegBqveo?t=1210)）；$L = \partial S$：它的邊界（封閉曲線）。
> - **方向**：$d\vec{A}$ 的方向和線積分的方向由**右手定則**連繫（[▶ 20:42](https://youtu.be/rgthegBqveo?t=1242)）。例如黑板上 $S$ 的邊界箭頭是逆時針，$S$ 的方向就指出黑板。
> - 兩邊的「$\cdot$」都是內積：$\nabla\times\vec{V}$ 是一個新的向量場，再和 $d\vec{A}$ 內積（[▶ 29:44](https://youtu.be/rgthegBqveo?t=1784)）。
> - **前提**：$\vec{V}$ 的三個分量行為夠好，至少一次可偏微分，最好多次可偏微分（[▶ 29:14](https://youtu.be/rgthegBqveo?t=1754)）。

### 3.2 證明：面積元的邊界線積分兩兩相消

[▶ 21:14](https://youtu.be/rgthegBqveo?t=1274)

1. **虛擬分割**：把 $S$（平面或曲面都行）做無限細微的分割，切成無窮多塊面積是 $0^+$ 平方的小面積元；每塊只包含一個點（[▶ 21:48](https://youtu.be/rgthegBqveo?t=1308)）。左邊是面積分（本質上是二重積分），但不管幾重積分，依積分的定義，求和符號可以寫到外面（[▶ 22:20](https://youtu.be/rgthegBqveo?t=1340)）：
   $$
   \int_{S}\left(\nabla\times\vec{V}\right)\cdot d\vec{A} = \sum_{k}\left(\nabla\times\vec{V}\right)\cdot d\vec{A}_k
   $$
2. **套旋度定義**（[▶ 22:56](https://youtu.be/rgthegBqveo?t=1376)）：老師只定義了第 1 分量；我們選的一般正交座標系是右手性的，1、2、3 循環排列，第 2、3 分量照樣做（[▶ 23:27](https://youtu.be/rgthegBqveo?t=1407)）。由定義（含第 1 節的修正），每一項變成小面積元邊界上的線積分：
   $$
   \left(\nabla\times\vec{V}\right)\cdot d\vec{A}_k = \oint_{\partial\left(dA_k\right)}\vec{V}\cdot d\vec{r}
   $$
3. **加總**：線積分本質上是單重積分，求和符號一樣可以放進去，變成「一個又一個小面積元的邊界加總起來的那條線」上的線積分（[▶ 24:33](https://youtu.be/rgthegBqveo?t=1473)）。
4. **兩兩相消**（[▶ 25:06](https://youtu.be/rgthegBqveo?t=1506)）：看 $S$ 內部的一個小面積元。它在面上，所以沒有前後，只有上下左右各一個鄰居，緊緊靠在一起（[▶ 25:39](https://youtu.be/rgthegBqveo?t=1539)）。
   - 相鄰兩塊共用一條邊（[▶ 26:11](https://youtu.be/rgthegBqveo?t=1571)）。
   - 所有小面積元的 $d\vec{A}$ 都和 $S$ 同方向，依右手定則定出的線積分方向，在共用邊上**兩兩正好相反**（[▶ 26:41](https://youtu.be/rgthegBqveo?t=1601)）；$d\vec{r}$ 的長度一樣（就是同一段）（[▶ 27:11](https://youtu.be/rgthegBqveo?t=1631)）。
   - 所以共用邊上的線積分大小相同、正負相反，**兩兩抵消**（[▶ 27:41](https://youtu.be/rgthegBqveo?t=1661)）。
5. **只剩外圈**（[▶ 28:11](https://youtu.be/rgthegBqveo?t=1691)）：靠近 $S$ 邊界的小面積元，外側沒有鄰居，那一段線積分沒被消掉。兩兩相消只消掉內部，外面那一圈通通保留，就是 $L$，方向就是原本的箭頭方向（[▶ 28:43](https://youtu.be/rgthegBqveo?t=1723)）：
   $$
   \int_{S}\left(\nabla\times\vec{V}\right)\cdot d\vec{A} = \oint_{L}\vec{V}\cdot d\vec{r} \qquad \square
   $$

【課本補充】Griffiths 4th Ed. §1.3.5 Eq. (1.57)（p. 34）寫成 $\int_{\mathcal{S}}\left(\nabla\times\vec{v}\right)\cdot d\vec{a} = \oint_{\mathcal{P}}\vec{v}\cdot d\vec{l}$，稱為 Stokes 定理；Appendix A.5（pp. 579–580）用同樣的「小迴路、內部邊兩兩相消」論證。課本還強調一個推論：對同一條邊界，$\int\left(\nabla\times\vec{v}\right)\cdot d\vec{a}$ 和選哪個曲面無關（本集沒講）。

---

## 4. 預告：十個向量恆等式

[▶ 30:49](https://youtu.be/rgthegBqveo?t=1849)

接下來要講**純量場和向量場的偏微分公式**（下一集 011 正式證明）。

- 記號（[▶ 32:28](https://youtu.be/rgthegBqveo?t=1948)）：$f, g$ 上面沒有箭頭，是兩個純量場；$\vec{A}, \vec{B}$ 是兩個向量場，都是 $x, y, z, t$ 的函數。
- 公式都只牽涉 $\nabla$ 向右作用（取梯度、散度或旋度），只對 $x, y, z$ 偏微分，所以一樣**把時間 $t$ 凍結**（[▶ 32:59](https://youtu.be/rgthegBqveo?t=1979)）。

### 4.1 十個恆等式

[▶ 40:22](https://youtu.be/rgthegBqveo?t=2422)

`⚠️ 待確認`：黑板上的十個式子逐字稿沒有唸出，只有口頭描述。下表依老師的描述寫出，每一條都和描述吻合，也和 Griffiths 4th Ed. §1.2.6–1.2.7 的公式一致，但板書的確切寫法需看影片確認。

| # | 恆等式 | 老師的說明 |
|---|---|---|
| 1 | $\nabla\left(\dfrac{1}{f}\right) = -\dfrac{1}{f^2}\nabla f$ | $1/f$ 還是純量場；前面有負號（[▶ 40:53](https://youtu.be/rgthegBqveo?t=2453)）。超級簡單，證明從略 |
| 2 | $\nabla\left(fg\right) = f\,\nabla g + g\,\nabla f$ | 純量場乘純量場還是純量場。超級簡單，證明從略（[▶ 41:23](https://youtu.be/rgthegBqveo?t=2483)） |
| 3 | $\nabla\times\left(\nabla f\right) = \vec{0}$ | 梯度的旋度為零；這個「零」是**零向量場**，不是數字 0 |
| 4 | $\nabla\cdot\left(\nabla\times\vec{A}\right) = 0$ | 旋度的散度為零；這個「零」是**零純量場**：所有點、任何時刻數值都是 0（[▶ 41:53](https://youtu.be/rgthegBqveo?t=2513)） |
| 5 | $\nabla\cdot\left(f\vec{A}\right) = f\left(\nabla\cdot\vec{A}\right) + \vec{A}\cdot\left(\nabla f\right)$ | 右邊應是純量場（[▶ 42:24](https://youtu.be/rgthegBqveo?t=2544)） |
| 6 | $\nabla\times\left(f\vec{A}\right) = f\left(\nabla\times\vec{A}\right) - \vec{A}\times\left(\nabla f\right)$ | 含負號的那項可改寫成 $\left(\nabla f\right)\times\vec{A}$，負號變正號（[▶ 43:28](https://youtu.be/rgthegBqveo?t=2608)） |
| 7 | $\nabla\times\left(\nabla\times\vec{A}\right) = \nabla\left(\nabla\cdot\vec{A}\right) - \nabla^2\vec{A}$ | 旋度可以一直取下去；散度、梯度不能（[▶ 44:29](https://youtu.be/rgthegBqveo?t=2669)） |
| 8 | $\nabla\left(\vec{A}\cdot\vec{B}\right) = \vec{A}\times\left(\nabla\times\vec{B}\right) + \vec{B}\times\left(\nabla\times\vec{A}\right) + \left(\vec{A}\cdot\nabla\right)\vec{B} + \left(\vec{B}\cdot\nabla\right)\vec{A}$ | 看起來很恐怖（[▶ 44:59](https://youtu.be/rgthegBqveo?t=2699)） |
| 9 | $\nabla\times\left(\vec{A}\times\vec{B}\right) = \left(\vec{B}\cdot\nabla\right)\vec{A} - \left(\vec{A}\cdot\nabla\right)\vec{B} + \vec{A}\left(\nabla\cdot\vec{B}\right) - \vec{B}\left(\nabla\cdot\vec{A}\right)$ | 左邊一項，右邊四項，「是不是自找麻煩」（[▶ 45:29](https://youtu.be/rgthegBqveo?t=2729)） |
| 10 | $\nabla\cdot\left(\vec{A}\times\vec{B}\right) = \vec{B}\cdot\left(\nabla\times\vec{A}\right) - \vec{A}\cdot\left(\nabla\times\vec{B}\right)$ | 結果是純量場（[▶ 45:59](https://youtu.be/rgthegBqveo?t=2759)） |

**寫法提醒：加括號免得被追問**（[▶ 42:56](https://youtu.be/rgthegBqveo?t=2576)）：

- 兩個向量場的內積順序可以顛倒，所以第 5 式的 $\vec{A}\cdot\left(\nabla f\right)$ 也能寫成 $\left(\nabla f\right)\cdot\vec{A}$，甚至 $\nabla f\cdot\vec{A}$。
- 但寫成 $\nabla f\cdot\vec{A}$ 時，可能有人問：$\nabla$ 向右作用，會不會也作用到 $\vec{A}$ 身上？答案是**沒有**。加個括號 $\left(\nabla f\right)\cdot\vec{A}$ 就沒有疑慮；最不會被追問的寫法是 $\vec{A}\cdot\left(\nabla f\right)$（[▶ 43:28](https://youtu.be/rgthegBqveo?t=2608)）。
- 第 6 式的 $\left(\nabla f\right)\times\vec{A}$、第 10 式也一樣（[▶ 43:58](https://youtu.be/rgthegBqveo?t=2638)、[▶ 46:32](https://youtu.be/rgthegBqveo?t=2792)）。

【課本補充】Griffiths 4th Ed. §1.2.6（p. 21）的六條 product rules (i)–(vi) 就是本課的 2、8、5、10、6、9；§1.2.7（pp. 22–24）的 Eq. (1.44)、(1.46)、(1.47) 就是本課的 3、4、7。課本 Problem 1.21–1.23 要讀者證明它們（(ii)、(vi) 標「For masochists only」）。

### 4.2 沒有定義的表達式

[▶ 46:32](https://youtu.be/rgthegBqveo?t=2792)

有些運算根本沒有定義（[▶ 48:23](https://youtu.be/rgthegBqveo?t=2903)）。純量場**只能取梯度**，沒有旋度、沒有散度。所以下面這些都**沒有定義**：

- $\nabla\times\left(fg\right)$、$\nabla\cdot\left(fg\right)$：兩個純量場相乘還是純量場（[▶ 48:53](https://youtu.be/rgthegBqveo?t=2933)）。
- $\nabla\times\left(\vec{A}\cdot\vec{B}\right)$：內積得到純量場。
- $\nabla\times\left(\nabla\cdot\vec{A}\right)$：散度得到純量場。
- $\nabla\times\left(\nabla^2 f\right)$：上次講的 Laplace 算符作用在純量場上，得到新的純量場（[▶ 49:27](https://youtu.be/rgthegBqveo?t=2967)）。

老師說可能還有別的，講課遇到時會提醒。

### 4.3 證明計畫與「只能用在直角座標」的提醒

[▶ 49:27](https://youtu.be/rgthegBqveo?t=2967)

- **1、2**：超級簡單，證明從略。
- **3–6**：比較簡單，會規規矩矩在**直角座標系**中推導（[▶ 50:00](https://youtu.be/rgthegBqveo?t=3000)）。
- **7**：沒那麼難，為了省時間可能用「偷雞取巧」的方法證。
- **8、9、10**：很可怕（10 還好，8、9 很可怕）（[▶ 50:30](https://youtu.be/rgthegBqveo?t=3030)）。

**8、9 只能用在直角座標**（[▶ 50:30](https://youtu.be/rgthegBqveo?t=3030)）：老師要先把話講清楚——8、9 的右邊出現了「這種表達式」（`⚠️ 待確認`：逐字稿沒唸出，依上表應是 $\left(\vec{A}\cdot\nabla\right)\vec{B}$ 這類）。老師說：這種東西在其他座標系（包括球座標、圓柱座標）都沒辦法定義，所以這兩個恆等式**只能用在直角座標系**（[▶ 51:02](https://youtu.be/rgthegBqveo?t=3062)）。

> 以下**不是逐字稿內容**，是依第 006–008 集內容推論的補充說明：在曲線座標中，$\vec{e}_{q_i}$ 是非均勻向量場，對座標偏微不為零（第 006 集）。所以如果把 $\left(\vec{A}\cdot\nabla\right)\vec{B}$ 照直角座標那樣「逐分量」理解成 $\sum_j \left(\vec{A}\cdot\nabla B_j\right)\vec{e}_{q_j}$，在球、圓柱座標中就會漏掉單位向量被微分的項，不成立。這應該就是老師說「只能用在直角座標」的原因。Griffiths Problem 1.22 也是要讀者用**直角座標分量**寫出 $\left(\vec{A}\cdot\nabla\right)\vec{B}$ 的意思。

**證明方式**（[▶ 51:35](https://youtu.be/rgthegBqveo?t=3095)）：8、9、10 既然是恆等式，就能耐著性子在直角座標中規規矩矩推導，但過程十分冗長，**交給大家當習題**。課堂上會用「偷雞取巧、但正確」的方法證明（[▶ 52:07](https://youtu.be/rgthegBqveo?t=3127)）——我們是物理系，關鍵在正不正確。

【口頭】[▶ 51:35](https://youtu.be/rgthegBqveo?t=3095) 祝大家中秋節愉快，不要烤肉，把烤肉的時間省下來做習題。要有耐性：老師推薦去看蔡明亮的電影，從頭到尾不打瞌睡（[▶ 52:37](https://youtu.be/rgthegBqveo?t=3157)）。下課休息 8 分鐘。

---

## 5. 一頁速查表

### 兩個積分定理（$t$ 凍結；靜場、時變場都適用）

| 定理 | 式子 | 證明關鍵一步 |
|---|---|---|
| 散度定理 | $\displaystyle\int_{\Omega}\left(\nabla\cdot\vec{V}\right)d^3 r = \oint_{\partial\Omega}\vec{V}\cdot d\vec{A}$ | 切成無限小體積元，每塊套散度定義；內部共用面外法線相反 → 兩兩相消，只剩 $\partial\Omega$ |
| 旋度定理（Stokes） | $\displaystyle\int_{S}\left(\nabla\times\vec{V}\right)\cdot d\vec{A} = \oint_{\partial S}\vec{V}\cdot d\vec{r}$（方向由右手定則連繫） | 切成無限小面積元，每塊套旋度定義；內部共用邊線積分方向相反 → 兩兩相消，只剩外圈 |
| 與微積分基本定理 | 散度定理是 $\int_a^b f'\,dx = f\left(b\right) - f\left(a\right)$ 推廣到三變數、向量場 | 矩形體中 $\int\partial_x V_x\,dx$ = 對面 $x = b_1$ 與 $x = a_1$ 的通量差 |

### 旋度定義（修正版）

$\left(\nabla\times\vec{V}\right)_1 \equiv \dfrac{\oint_{\partial\left(dA\right)}\vec{V}\cdot d\vec{r}}{dA_1}$，$dA_1 = \pm dA$ 依 $d\vec{A}$ 沿 $\pm\vec{e}_{q_1}$。面積元反向時分子、分母各出一個負號，結果不變。

### 十個恆等式（板書待確認，見 4.1）

| 類別 | 恆等式 |
|---|---|
| 梯度 | $\nabla\left(1/f\right) = -\nabla f / f^2$；$\nabla\left(fg\right) = f\nabla g + g\nabla f$；$\nabla\left(\vec{A}\cdot\vec{B}\right) = \vec{A}\times\left(\nabla\times\vec{B}\right) + \vec{B}\times\left(\nabla\times\vec{A}\right) + \left(\vec{A}\cdot\nabla\right)\vec{B} + \left(\vec{B}\cdot\nabla\right)\vec{A}$ |
| 散度 | $\nabla\cdot\left(f\vec{A}\right) = f\nabla\cdot\vec{A} + \vec{A}\cdot\left(\nabla f\right)$；$\nabla\cdot\left(\vec{A}\times\vec{B}\right) = \vec{B}\cdot\left(\nabla\times\vec{A}\right) - \vec{A}\cdot\left(\nabla\times\vec{B}\right)$；$\nabla\cdot\left(\nabla\times\vec{A}\right) = 0$ |
| 旋度 | $\nabla\times\left(f\vec{A}\right) = f\nabla\times\vec{A} - \vec{A}\times\left(\nabla f\right)$；$\nabla\times\left(\vec{A}\times\vec{B}\right) = \left(\vec{B}\cdot\nabla\right)\vec{A} - \left(\vec{A}\cdot\nabla\right)\vec{B} + \vec{A}\left(\nabla\cdot\vec{B}\right) - \vec{B}\left(\nabla\cdot\vec{A}\right)$；$\nabla\times\left(\nabla f\right) = \vec{0}$；$\nabla\times\left(\nabla\times\vec{A}\right) = \nabla\left(\nabla\cdot\vec{A}\right) - \nabla^2\vec{A}$ |
| 沒有定義 | 純量場的旋度、散度：$\nabla\times\left(fg\right)$、$\nabla\times\left(\vec{A}\cdot\vec{B}\right)$、$\nabla\times\left(\nabla\cdot\vec{A}\right)$、$\nabla\times\left(\nabla^2 f\right)$ |

---

## 6. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 十個向量恆等式 | 第 011–012 集（逐條證明） |
| 散度定理 | 第 014 集（$\nabla\cdot\left(\vec{e}_r/r^2\right)$ 與三維 Delta 函數）；第 019–021 集（高斯定律積分形式 ↔ 微分形式） |
| 旋度定理 | 第 015 集（Helmholtz 定理）；第 067–070 集（安培定律積分形式 ↔ 微分形式）；第 099–100 集（法拉第感應定律） |
| $\nabla\times\left(\nabla f\right) = \vec{0}$、$\nabla\cdot\left(\nabla\times\vec{A}\right) = 0$ | 靜電場可寫成 $-\nabla V$（第 019 集起）；$\nabla\cdot\vec{B} = 0$ 與向量勢 $\vec{B} = \nabla\times\vec{A}$（第 078–081 集） |

---

## 附：本集一句話總結

> **散度定理和旋度定理的證明是同一招：把區域切成無限小塊，每塊套散度（旋度）的定義，內部共用的面（邊）因方向相反兩兩相消，只剩最外面的邊界——它們都是微積分基本定理的推廣。**

---

## ⚠️ 待確認清單

1. [▶ 40:22](https://youtu.be/rgthegBqveo?t=2422) 十個向量恆等式的板書逐字稿沒有唸出，筆記依口頭描述與 Griffiths §1.2.6–1.2.7 寫出；第 8、9 式中「只能用在直角座標」的「這種表達式」（[▶ 50:30](https://youtu.be/rgthegBqveo?t=3030)）推定為 $\left(\vec{A}\cdot\nabla\right)\vec{B}$。需看板書確認。

---

*筆記依據中興大學物理系「電磁學（一）」4-1 錄影逐字稿（whisper large-v3-turbo，53:08）與課本 Griffiths Introduction to Electrodynamics 4th Ed. §1.2.6–1.2.7、§1.3.4–1.3.5、Appendix A.4–A.5 整理。*
