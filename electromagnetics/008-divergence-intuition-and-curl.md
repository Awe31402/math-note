---
course: 電磁學（一）（中興大學物理系）
episode: 8
lecture: 電磁學（一）3-2 數學工具（旋度）
date: 2020-09-22（YouTube 上傳日）
video: https://youtu.be/LbZMp4jWo4g
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §1.2.4–1.2.5（pp. 17–20）、§1.4.1 Eq. (1.72)、Appendix A.5（p. 579）（PDF pp. 36–39, 598）
---

# 第 8 集 · 電磁學（一）3-2：散度的直觀意義、旋度的定義與一般正交座標式 [▶ 影片](https://youtu.be/LbZMp4jWo4g)

← 上一集：[007（梯度、散度）](007-gradient-and-divergence.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[009（純向量場的積分）](009-vector-field-integrals.md) →

> **課程**：電磁學（一）（Electromagnetism I），國立中興大學物理學系 — 第 8 集
> **講者**：中興大學物理系教授（姓名待確認，見第 001 集待確認清單）
> **來源**：YouTube 錄影逐字稿（52:17，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §1.2.4–1.2.5、§1.4.1、Appendix A.5（課本 pp. 17–20, 42, 579；PDF pp. 36–39, 61, 598）
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【Q&A】` 學生主動提問與回答
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將本集常見術語聽錯如下——「旋度」→ 旋渡／懸度／懸渡／閃度、「散度」→ 散故、「聚（攏）」→ 锯／距、「外法線」→ 外发线、「一致」→ 移去、「抵消」→ 调到、「梯度」→ 几度／T度、「gradient T」→ grade局／gradeiki／歸問、「線段元」→ 線轉因緣、「純量場」→ 存量上／重量桶、「向量場」→ 上量長／向量上、「面積元」→ 面積圓、「體積元」→ 體積圓／devolume、「法線方向」→ 发现方向、「平行」→ 飞着、「箭頭」→ 鏈頭、「右手定則」→ 右手定格、「比讚」→ 筆站、「兩兩相互正交」→ 兩兩相互分照／相互证照、「直角座標系」→ 指角特標系／三維空間值叫做標記、「一般正交座標系」→ 一般證交／證招坐標系、「線積分」→ 限积分、「偏微分知識」→ 偏微分极是、「函數」→ 函处、「推導」→ 推到／推道、「$\mathrm{curl}\,\vec{V}$」→ 克尔比、「$\sin\theta$」→ 散碎法、「圓柱座標系」→ 原部作標示、「直觀意義」→ 直观地理／直觀景和意義／直觀地義、「大江東去浪淘盡，千古風流人物」→ 大江东齿浪淘气 就是这样 千古风流人。另外 `13:11–17:41`、`28:56–29:26`、`33:14–33:44`、`36:47–39:39`、`43:57–45:57` 為板書空檔的 whisper 靜音幻覺字幕（「中文字幕 李宗盛」「放冰箱」「Thunder后餐」「炒香 蘑菇」「鱼湯 酒」等），正文略過。

> 這一集先講完上一集的**散度直觀意義**：把任何向量場想成某時刻流體的速度場，散度就是「散開的程度」，有正散（往外散）、負散（往內聚）、零散。接著補充學生下課的提問：梯度和散度都是**場**。正課定義**旋度**：它的第 1 分量是「繞著一個法線沿 $\vec{e}_{q_1}$ 的無限小面積元邊界做線積分，再除以面積」。用右手定則定方向，四段線積分上下、左右兩兩**不會抵消**（因為取值位置差了 $dq_3$、$dq_2$），導出一般正交座標系的旋度公式，再套到直角座標（行列式）和球座標。最後講**旋度的直觀意義**：旋轉的程度，正負代表轉向，也有零旋轉。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 散度的直觀意義](#1-散度的直觀意義)
  - [1.1 把向量場想成流體的速度場](#11-把向量場想成流體的速度場)
  - [1.2 正散、負散、零散](#12-正散負散零散)
- [2. 補充：梯度和散度都是場](#2-補充梯度和散度都是場)
- [3. 旋度的定義](#3-旋度的定義)
  - [3.1 旋度是向量場；先定義第 1 分量](#31-旋度是向量場先定義第-1-分量)
  - [3.2 面積元與線積分方向（右手定則）](#32-面積元與線積分方向右手定則)
- [4. 一般正交座標系中旋度的推導](#4-一般正交座標系中旋度的推導)
  - [4.1 上、下兩段](#41-上下兩段)
  - [4.2 左、右兩段](#42-左右兩段)
  - [4.3 旋度的一般正交座標式](#43-旋度的一般正交座標式)
- [5. 直角座標與球座標的旋度](#5-直角座標與球座標的旋度)
- [6. 旋度的直觀意義](#6-旋度的直觀意義)
- [7. 一頁速查表](#7-一頁速查表)
- [8. 與後續集數的連結](#8-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本（Griffiths 4th Ed.） |
|---|---|---|
| 散度的直觀意義：正散、負散、零散 | [▶ 00:00](https://youtu.be/LbZMp4jWo4g?t=0) | §1.2.4（p. 17）Fig. 1.18 |
| 補充：梯度、散度都是場 | [▶ 09:37](https://youtu.be/LbZMp4jWo4g?t=577) | — |
| 旋度的定義（第 1 分量）、右手定則 | [▶ 18:11](https://youtu.be/LbZMp4jWo4g?t=1091) | App. A.5（p. 579） |
| 四段線積分、一般正交座標系的旋度公式 | [▶ 23:28](https://youtu.be/LbZMp4jWo4g?t=1408) | App. A.5（p. 579） |
| 直角座標（行列式）、球座標的旋度 | [▶ 40:09](https://youtu.be/LbZMp4jWo4g?t=2409) | §1.2.5 Eq. (1.41)（p. 18）；§1.4.1 Eq. (1.72) |
| 旋度的直觀意義：正旋、負旋、零旋 | [▶ 47:00](https://youtu.be/LbZMp4jWo4g?t=2820) | §1.2.5（p. 19）Fig. 1.19 |

---

## 1. 散度的直觀意義

[▶ 00:00](https://youtu.be/LbZMp4jWo4g?t=0)

上一集講完散度的定義、一般正交座標系的式子，以及球座標中整理過的式子。接下來解說散度的直觀意義。

### 1.1 把向量場想成流體的速度場

[▶ 00:31](https://youtu.be/LbZMp4jWo4g?t=31)

- 【口頭】「散度」的「散」要念**四聲**（ㄙㄢˋ），是動詞：發散、散開（[▶ 00:31](https://youtu.be/LbZMp4jWo4g?t=31)）。
- 這門課的 $\vec{V}$ 通常指電場或磁場（也可能是電流場等）（[▶ 01:02](https://youtu.be/LbZMp4jWo4g?t=62)）。
- 「散」是動詞，要從直觀掌握散度，必須遷就這個動詞：**不管 $\vec{V}$ 是什麼，一律把它想像成某個流體在某個特定時刻的速度場**（[▶ 01:32](https://youtu.be/LbZMp4jWo4g?t=92)）。這樣才能準確掌握散度的直觀意義。

### 1.2 正散、負散、零散

**正散**（[▶ 02:04](https://youtu.be/LbZMp4jWo4g?t=124)）：某時刻的 $\vec{V}$ 從一個中心點向四面八方指出去。想成流體，各流體分子好像以這點為中心向四面八方散開。

用散度的定義（第 007 集）$\nabla\cdot\vec{V} \equiv \dfrac{\oint_{\partial\left(dV\right)}\vec{V}\cdot d\vec{A}}{dV}$ 來看（[▶ 03:05](https://youtu.be/LbZMp4jWo4g?t=185)）：

1. 把 $dV$ 選成包住中心點的小區域（圖上黃色）。$dV$ 不是 $\Delta V$，是無限小的體積元，小到最後只包含一個點，就是那個中心點。
2. 分子是 $dV$ 邊界那個封閉曲面上的面積分。$d\vec{A}$ 有方向，是**外法線方向**（[▶ 04:05](https://youtu.be/LbZMp4jWo4g?t=245)）。
3. 外法線方向和 $\vec{V}$ 的方向處處一致，每一點的內積都是正的，加起來更是正的；除以正的 $dV$ 還是正的。所以該點 $\nabla\cdot\vec{V} > 0$。

散度是**散開的程度**，有程度可言：$10 > 5 > 3 > 1 > 0 > -1 > \cdots$，所以還有負的（[▶ 04:37](https://youtu.be/LbZMp4jWo4g?t=277)）。

**負散**（[▶ 05:36](https://youtu.be/LbZMp4jWo4g?t=336)）：把所有箭頭反向。想成流體，就是匆匆往中心點**聚攏**。日常語言叫「聚」，數學語言叫**負的散**（[▶ 06:07](https://youtu.be/LbZMp4jWo4g?t=367)）。同樣取只包含中心點的無限小 $dV$ 來算，得 $\nabla\cdot\vec{V} < 0$（[▶ 06:38](https://youtu.be/LbZMp4jWo4g?t=398)）。越正，越往外散開；越負，越往中心聚攏（[▶ 07:09](https://youtu.be/LbZMp4jWo4g?t=429)）。

**零散**（[▶ 08:01](https://youtu.be/LbZMp4jWo4g?t=481)）：例如 $\vec{V}$ 全部往同一個方向、同樣大小（老師笑說「大江東去，浪淘盡，千古風流人物」）。對中心點來說，有往外散的、也有往內聚的，正負抵消（[▶ 08:31](https://youtu.be/LbZMp4jWo4g?t=511)）：

- 取一個小方塊 $dV$，只有上下兩面的面積分有貢獻，其他面為零（[▶ 09:03](https://youtu.be/LbZMp4jWo4g?t=543)）。
- 上面那面的外法線和 $\vec{V}$ 同向（正），下面那面的外法線和 $\vec{V}$ 反向（負），一正一負抵消，$\nabla\cdot\vec{V} = 0$。

**總結**（[▶ 09:37](https://youtu.be/LbZMp4jWo4g?t=577)）：散度的直觀意義是「散開的程度」，這是**廣義的散**：正散（散開）、負散（聚攏）、零散都叫散。

【課本補充】Griffiths 4th Ed. §1.2.4（p. 17）用池塘水面撒木屑來說明：散開是正散度（source，「水龍頭」），聚攏是負散度（sink，「排水口」）；Fig. 1.18 的三個圖就是第 003 集提到的那三張。

---

## 2. 補充：梯度和散度都是場

[▶ 09:37](https://youtu.be/LbZMp4jWo4g?t=577)

【Q&A】剛才下課有學生來問問題，老師據此補充（[▶ 10:08](https://youtu.be/LbZMp4jWo4g?t=608)）：

- **梯度**：純量場 $T$ 的梯度定義是 $dT \equiv \nabla T\cdot d\vec{r}$。$d\vec{r}$ 是無限短的位移向量（也可以叫無限短的線段元），短到只包含一個點，所以算出來的是**那一點**上的 $\nabla T$（[▶ 10:38](https://youtu.be/LbZMp4jWo4g?t=638)）。那一點可以是空間中任何一點，每一點都有一個 $\nabla T$。所以**純量場取梯度後得到一個向量場**，不只是一個向量（[▶ 11:09](https://youtu.be/LbZMp4jWo4g?t=669)）。
- **散度**同理（[▶ 11:40](https://youtu.be/LbZMp4jWo4g?t=700)）：$dV$ 小到只包含一個點，算出來是那一點的 $\nabla\cdot\vec{V}$；每一點都有一個散度的數字，所以**向量場取散度後得到一個純量場**（[▶ 12:10](https://youtu.be/LbZMp4jWo4g?t=730)）。

---

## 3. 旋度的定義

[▶ 18:11](https://youtu.be/LbZMp4jWo4g?t=1091)

### 3.1 旋度是向量場；先定義第 1 分量

向量場 $\vec{V}$（在某個特定時刻 $t$）的**旋度（curl）**記為 $\nabla\times\vec{V}$，符號確實是向量外積的寫法（[▶ 18:11](https://youtu.be/LbZMp4jWo4g?t=1091)）。

- 散度把向量場變成純量場；**旋度把向量場變成另一個向量場**（[▶ 18:42](https://youtu.be/LbZMp4jWo4g?t=1122)）。所以旋度有第 1、2、3 分量可言，定義稍微麻煩一點。
- 老師只示範**第 1 分量**的定義；1、2、3 循環排列形成右手性正交座標系，所以第 2、3 分量請舉一反三（[▶ 19:14](https://youtu.be/LbZMp4jWo4g?t=1154)）。

> **定義（旋度的第 1 分量）**
> $$
> \left(\nabla\times\vec{V}\right)_1 \equiv \frac{\displaystyle\oint_{\partial\left(dA\right)}\vec{V}\cdot d\vec{r}}{dA}
> $$
> 分母 $dA$ 是一個**和 $q_2 q_3$ 平面平行**（說不定就是 $q_2 q_3$ 平面本身）的無限小面積元；分子是沿它的邊界（封閉曲線）做的線積分。

$dA$ 的大小是 $0^+$ 的平方，小到最後只包含一個點，所以定義出來的是**那一點**的旋度；每一點都能這樣定義，所以旋度本身是向量場（[▶ 19:46](https://youtu.be/LbZMp4jWo4g?t=1186)）。

### 3.2 面積元與線積分方向（右手定則）

[▶ 20:17](https://youtu.be/LbZMp4jWo4g?t=1217)

**面積元**（圖上白色小方塊）：

- 面積元本來是向量，它的法線方向在第 1 方向，也就是面本身和 $\vec{e}_{q_1}$ 垂直（圖上紅色箭頭）。
- 大小是兩邊長相乘（[▶ 20:50](https://youtu.be/LbZMp4jWo4g?t=1250)）：第 2 邊長 $h_2\,dq_2$，第 3 邊長 $h_3\,dq_3$，所以 $dA = h_2 h_3\,dq_2\,dq_3$。
- 左下角的點座標是 $\left(q_1, q_2, q_3\right)$，右上角的點是 $\left(q_1, q_2 + dq_2, q_3 + dq_3\right)$（[▶ 21:24](https://youtu.be/LbZMp4jWo4g?t=1284)）。

**分子**（[▶ 21:54](https://youtu.be/LbZMp4jWo4g?t=1314)）：封閉曲線上的線積分。其實每段都無限短，完全不需要真的積分，但上下左右共四段要加起來，所以還是寫積分符號。

**方向：右手定則**（[▶ 22:25](https://youtu.be/LbZMp4jWo4g?t=1345)）：右手比一個「讚」的手勢，大拇指指向 $d\vec{A}$ 的方向，四根手指彎的方向就是線積分的方向（[▶ 22:57](https://youtu.be/LbZMp4jWo4g?t=1377)）。圖中 $d\vec{A}$ 指出黑板，所以線積分繞逆時針：下 → 右 → 上 → 左。

---

## 4. 一般正交座標系中旋度的推導

[▶ 23:28](https://youtu.be/LbZMp4jWo4g?t=1408)

把 $\vec{V} = V_1\vec{e}_{q_1} + V_2\vec{e}_{q_2} + V_3\vec{e}_{q_3}$ 代入四段的 $d\vec{r}\cdot\vec{V}$。因為 $\vec{e}_{q_1}, \vec{e}_{q_2}, \vec{e}_{q_3}$ 兩兩正交，內積只會把和 $d\vec{r}$ 同方向的分量「挑出來」（[▶ 23:59](https://youtu.be/LbZMp4jWo4g?t=1439)）。

### 4.1 上、下兩段

**下段**（[▶ 23:28](https://youtu.be/LbZMp4jWo4g?t=1408)）：$d\vec{r} = h_2\,dq_2\,\vec{e}_{q_2}$，在 $q_3$ 處取值：

$$
d\vec{r}\cdot\vec{V} = \left.h_2 V_2\right|_{q_3}dq_2
$$

**上段**（[▶ 24:31](https://youtu.be/LbZMp4jWo4g?t=1471)）：長度一樣是 $h_2\,dq_2$，方向往左，是 $-\vec{e}_{q_2}$（[▶ 25:03](https://youtu.be/LbZMp4jWo4g?t=1503)）：

$$
d\vec{r}\cdot\vec{V} = -\left.h_2 V_2\right|_{q_3 + dq_3}dq_2
$$

**陷阱**（[▶ 26:06](https://youtu.be/LbZMp4jWo4g?t=1566)）：如果以為上下一正一負直接抵消、左右也抵消，分子就是零，推出「所有向量場的旋度都是零」，那是胡說八道。要小心：**上下兩段所在位置的 $q_3$ 值不一樣**，上段在 $q_3 + dq_3$，下段在 $q_3$（[▶ 26:38](https://youtu.be/LbZMp4jWo4g?t=1598)）。所以：

$$
\text{上} + \text{下} = dq_2\left[\left.h_2 V_2\right|_{q_3} - \left.h_2 V_2\right|_{q_3 + dq_3}\right] = -\frac{\partial\left(h_2 V_2\right)}{\partial q_3}dq_3\,dq_2
$$

$h_2$、$V_2$ 都是 $q_1, q_2, q_3$ 的函數（$h_2$ 是純量場），乘起來**看成一體**一起偏微（[▶ 27:08](https://youtu.be/LbZMp4jWo4g?t=1628)）。由偏微分知識，兩點取值相減就是偏導數乘上 $dq_3$（[▶ 27:39](https://youtu.be/LbZMp4jWo4g?t=1659)），沒有消掉。

### 4.2 左、右兩段

[▶ 29:56](https://youtu.be/LbZMp4jWo4g?t=1796)

**左段**：方向沿 $-\vec{e}_{q_3}$，在 $q_2$ 處；**右段**：沿 $+\vec{e}_{q_3}$，在 $q_2 + dq_2$ 處。正交使 $\vec{V}$ 只有 $V_3$ 存活（[▶ 30:27](https://youtu.be/LbZMp4jWo4g?t=1827)）：

$$
\text{左} = -\left.h_3 V_3\right|_{q_2}dq_3, \qquad \text{右} = \left.h_3 V_3\right|_{q_2 + dq_2}dq_3
$$

同樣，左右兩段的 $q_2$ 值差了 $dq_2$，所以不會消掉（[▶ 30:57](https://youtu.be/LbZMp4jWo4g?t=1857)）：

$$
\text{左} + \text{右} = dq_3\left[\left.h_3 V_3\right|_{q_2 + dq_2} - \left.h_3 V_3\right|_{q_2}\right] = \frac{\partial\left(h_3 V_3\right)}{\partial q_2}dq_2\,dq_3
$$

（$h_3 V_3$ 一樣看成一個整體來偏微，[▶ 31:29](https://youtu.be/LbZMp4jWo4g?t=1889)。）

### 4.3 旋度的一般正交座標式

[▶ 34:14](https://youtu.be/LbZMp4jWo4g?t=2054)

分子 $=$ 四段相加，分母 $= h_2 h_3\,dq_2\,dq_3$，相除時 $dq_2\,dq_3$ 消掉（[▶ 35:14](https://youtu.be/LbZMp4jWo4g?t=2114)；老師一開始漏寫分母的 $h_2 h_3$，隨即補上）：

$$
\left(\nabla\times\vec{V}\right)_1 = \frac{1}{h_2 h_3}\left[\frac{\partial\left(h_3 V_3\right)}{\partial q_2} - \frac{\partial\left(h_2 V_2\right)}{\partial q_3}\right]
$$

第 2 分量考慮平躺在 3-1 平面的小面積元，第 3 分量考慮平躺在 1-2 平面的小面積元（[▶ 35:44](https://youtu.be/LbZMp4jWo4g?t=2144)）；1、2、3 循環排列即得（[▶ 36:14](https://youtu.be/LbZMp4jWo4g?t=2174)）：

$$
\left(\nabla\times\vec{V}\right)_2 = \frac{1}{h_3 h_1}\left[\frac{\partial\left(h_1 V_1\right)}{\partial q_3} - \frac{\partial\left(h_3 V_3\right)}{\partial q_1}\right], \qquad \left(\nabla\times\vec{V}\right)_3 = \frac{1}{h_1 h_2}\left[\frac{\partial\left(h_2 V_2\right)}{\partial q_1} - \frac{\partial\left(h_1 V_1\right)}{\partial q_2}\right]
$$

覺得用循環排列不保險，就把第 2、3 分量當成習題，照上面的示範自己推一次（[▶ 40:40](https://youtu.be/LbZMp4jWo4g?t=2440)）。

【課本補充】Griffiths 4th Ed. Appendix A.5（p. 579）也是用「沿無限小迴路的線積分」在一般正交座標 $\left(u, v, w\right)$ 中推導旋度，課本的 $f, g, h$ 就是本課的 $h_1, h_2, h_3$。

---

## 5. 直角座標與球座標的旋度

[▶ 40:09](https://youtu.be/LbZMp4jWo4g?t=2409)

**直角座標**（[▶ 41:10](https://youtu.be/LbZMp4jWo4g?t=2470)）：$h_1 = h_2 = h_3 = 1$，式子非常簡單，大家可能學過：

$$
\nabla\times\vec{V} = \left(\frac{\partial V_z}{\partial y} - \frac{\partial V_y}{\partial z}\right)\vec{e}_x + \left(\frac{\partial V_x}{\partial z} - \frac{\partial V_z}{\partial x}\right)\vec{e}_y + \left(\frac{\partial V_y}{\partial x} - \frac{\partial V_x}{\partial y}\right)\vec{e}_z
$$

實際計算時比較好的做法，是**故意寫成行列式**的形式，可以很快掌握：

$$
\nabla\times\vec{V} = \begin{vmatrix} \vec{e}_x & \vec{e}_y & \vec{e}_z \\[1mm] \dfrac{\partial}{\partial x} & \dfrac{\partial}{\partial y} & \dfrac{\partial}{\partial z} \\[2mm] V_x & V_y & V_z \end{vmatrix}
$$

（和 Griffiths 4th Ed. §1.2.5 Eq. (1.41) 相同。）

**球座標**（[▶ 41:43](https://youtu.be/LbZMp4jWo4g?t=2503)）：不能這樣寫成簡單的行列式，比較麻煩。把 $h_r = 1,\ h_\theta = r,\ h_\phi = r\sin\theta$ 直接套 4.3 的公式：

$$
\left(\nabla\times\vec{V}\right)_r = \frac{1}{r^2\sin\theta}\left[\frac{\partial\left(r\sin\theta\,V_\phi\right)}{\partial\theta} - \frac{\partial\left(r V_\theta\right)}{\partial\phi}\right]
$$

$$
\left(\nabla\times\vec{V}\right)_\theta = \frac{1}{r\sin\theta}\left[\frac{\partial V_r}{\partial\phi} - \frac{\partial\left(r\sin\theta\,V_\phi\right)}{\partial r}\right], \qquad \left(\nabla\times\vec{V}\right)_\phi = \frac{1}{r}\left[\frac{\partial\left(r V_\theta\right)}{\partial r} - \frac{\partial V_r}{\partial\theta}\right]
$$

套完公式**還可以再整理**，就像上一集球座標散度的處理（[▶ 42:13](https://youtu.be/LbZMp4jWo4g?t=2533)）：例如第 $r$ 分量，對 $\theta$ 偏微時 $r$ 是常數，可以拿出去和 $r^2$ 消掉；對 $\phi$ 偏微時 $r$ 也可以拿出去。第 $\theta$ 分量裡 $\sin\theta$ 對 $r$ 偏微時是常數，也可以拿出去（[▶ 43:15](https://youtu.be/LbZMp4jWo4g?t=2595)）。

【口頭】[▶ 46:27](https://youtu.be/LbZMp4jWo4g?t=2787) 板書有一處寫錯，被學生挑出來了（老師稱讚「很好」）。請大家回去自己整理，再和課本最後面給的答案比對，看看還有沒有錯。圓柱座標也留給大家做（[▶ 43:15](https://youtu.be/LbZMp4jWo4g?t=2595)）。

> 以下**不是逐字稿內容**，是依上面的套公式結果整理的式子，並和 Griffiths 4th Ed. §1.4.1 Eq. (1.72)（課本封底內頁也有）比對一致：
> $$
> \nabla\times\vec{V} = \frac{1}{r\sin\theta}\left[\frac{\partial}{\partial\theta}\left(\sin\theta\,V_\phi\right) - \frac{\partial V_\theta}{\partial\phi}\right]\vec{e}_r + \frac{1}{r}\left[\frac{1}{\sin\theta}\frac{\partial V_r}{\partial\phi} - \frac{\partial}{\partial r}\left(r V_\phi\right)\right]\vec{e}_\theta + \frac{1}{r}\left[\frac{\partial}{\partial r}\left(r V_\theta\right) - \frac{\partial V_r}{\partial\theta}\right]\vec{e}_\phi
> $$
> 圓柱座標（$h_s = 1,\ h_\phi = s,\ h_z = 1$）套同一公式，得 Griffiths Eq. (1.81)：
> $$
> \nabla\times\vec{V} = \left[\frac{1}{s}\frac{\partial V_z}{\partial\phi} - \frac{\partial V_\phi}{\partial z}\right]\vec{e}_s + \left[\frac{\partial V_s}{\partial z} - \frac{\partial V_z}{\partial s}\right]\vec{e}_\phi + \frac{1}{s}\left[\frac{\partial}{\partial s}\left(s V_\phi\right) - \frac{\partial V_s}{\partial\phi}\right]\vec{e}_z
> $$

---

## 6. 旋度的直觀意義

[▶ 47:00](https://youtu.be/LbZMp4jWo4g?t=2820)

「旋」也是動詞：旋轉。要取得旋度的直觀意義，一樣**不管向量場是什麼，把它想像成某個流體在某個特定時刻的速度場**（[▶ 47:32](https://youtu.be/LbZMp4jWo4g?t=2852)）。

**正旋**：某時刻 $\vec{V}$ 長得像繞著一個中心點打轉（從觀察方向看是逆時針）。旋度的定義為什麼能捕捉到「流體有沒有在打轉」（[▶ 48:02](https://youtu.be/LbZMp4jWo4g?t=2882)）？

1. 以這點為中心，取一個小小的 $d\vec{A}$；外面那一圈是它的邊界（[▶ 49:04](https://youtu.be/LbZMp4jWo4g?t=2944)）。
2. 沿邊界做線積分，每一點上 $\vec{V}$ 的方向都和 $d\vec{r}$ 一致，內積通通是正的，加起來是正的。
3. 所以旋度的這個分量是正的：**正旋轉**（[▶ 49:37](https://youtu.be/LbZMp4jWo4g?t=2977)）。

**負旋**：把所有箭頭反向，就是負旋轉。正旋、負旋都是旋轉。

旋度是**旋轉的程度**，也是廣義的（[▶ 50:09](https://youtu.be/LbZMp4jWo4g?t=3009)）：

- **正負**代表旋轉方向不同（相對於 $d\vec{A}$ 的方向，逆時針或順時針）；
- **絕對值**代表轉得厲害不厲害。

**零旋**（[▶ 50:42](https://youtu.be/LbZMp4jWo4g?t=3042)）：例如全部往同一方向走，哪有打圈圈？旋度為零。上節課講散度時畫的「從中心向外散開」的圖，**有散度，但沒有在打轉，旋度是零**（[▶ 51:12](https://youtu.be/LbZMp4jWo4g?t=3072)）。

【口頭】[▶ 51:44](https://youtu.be/LbZMp4jWo4g?t=3104) 旋度某一分量為什麼這樣定義？絕對有道理：應該是長期觀察後得到結論，再把結論凝結在定義式中。「先觀察、再得到結論」的順序，和（教學上先給定義的）邏輯順序正好顛倒。下課休息 8 分鐘。

【課本補充】Griffiths 4th Ed. §1.2.5（p. 19）也用「繞著某點打轉」說明旋度，Fig. 1.19 是兩個打轉的向量場；並建議想像在旋渦裡放一個小槳輪（paddlewheel），會轉就表示旋度不為零。

---

## 7. 一頁速查表

### 直觀意義（把 $\vec{V}$ 想成某時刻流體的速度場）

| 運算 | 意義 | 正 | 負 | 零 |
|---|---|---|---|---|
| 散度 $\nabla\cdot\vec{V}$ | 散開的程度 | 往外散開 | 往內聚攏 | 例：均勻流（上下面通量抵消） |
| 旋度 $\nabla\times\vec{V}$ 某分量 | 繞該方向旋轉的程度 | 依右手定則逆時針 | 順時針 | 例：均勻流、從中心向外散開的場 |

### 定義（凍結 $t$，皆為「場」）

| 運算 | 定義 | 結果 |
|---|---|---|
| 梯度 | $dT \equiv \nabla T\cdot d\vec{r}$ | 純量場 → 向量場 |
| 散度 | $\nabla\cdot\vec{V} \equiv \dfrac{\oint_{\partial\left(dV\right)}\vec{V}\cdot d\vec{A}}{dV}$ | 向量場 → 純量場 |
| 旋度第 1 分量 | $\left(\nabla\times\vec{V}\right)_1 \equiv \dfrac{\oint_{\partial\left(dA\right)}\vec{V}\cdot d\vec{r}}{dA}$，$d\vec{A} \parallel \vec{e}_{q_1}$，方向用右手定則 | 向量場 → 向量場 |

### 一般正交座標系的旋度

$$
\left(\nabla\times\vec{V}\right)_1 = \frac{1}{h_2 h_3}\left[\frac{\partial\left(h_3 V_3\right)}{\partial q_2} - \frac{\partial\left(h_2 V_2\right)}{\partial q_3}\right] \quad \left(\text{2、3 分量：1→2→3→1 循環}\right)
$$

**關鍵一步**：對邊（上下、左右）方向相反，但取值位置差了 $dq_3$（或 $dq_2$），相減得偏導數，**不會抵消**；$h_i V_i$ 要看成一體偏微（$h_i$ 是純量場）。

| 座標系 | 旋度 |
|---|---|
| 直角 | 行列式 $\begin{vmatrix} \vec{e}_x & \vec{e}_y & \vec{e}_z \\ \partial_x & \partial_y & \partial_z \\ V_x & V_y & V_z \end{vmatrix}$ |
| 球 | 套公式後再整理（見第 5 節，和 Griffiths Eq. 1.72 一致） |

---

## 8. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 旋度定義：無限小迴路線積分 ÷ 面積 | 第 010 集（旋度定理／Stokes 定理：小迴路拼成大曲面） |
| 散度定義、正負零散的直觀 | 第 010 集（散度定理）；第 019 集起（$\nabla\cdot\vec{E} = \rho/\epsilon_0$：電荷是電場的「源」） |
| 從中心散開的場「有散度、無旋度」 | 第 015 集（Helmholtz 定理：用散度和旋度決定向量場）；靜電場 $\nabla\times\vec{E} = 0$（第 019–021 集） |
| 繞圈的場「有旋度」 | 第 067–070 集（靜磁學：$\nabla\times\vec{B} = \mu_0\vec{J}$） |
| 一般正交座標式中 $h_i V_i$ 綁在一起偏微 | 第 011–012 集（純量場、向量場的偏微分公式） |

---

## 附：本集一句話總結

> **把向量場想成流體的速度場，散度是散開的程度、旋度是旋轉的程度，兩者都可正可負可為零；旋度第 1 分量定義為繞 $\vec{e}_{q_1}$ 方向小面積元邊界的線積分除以面積，對邊取值位置差一個 $dq$ 而不抵消，導出 $\left(\nabla\times\vec{V}\right)_1 = \frac{1}{h_2 h_3}\left[\partial_{q_2}\left(h_3 V_3\right) - \partial_{q_3}\left(h_2 V_2\right)\right]$。**

---

*筆記依據中興大學物理系「電磁學（一）」3-2 錄影逐字稿（whisper large-v3-turbo，52:17）與課本 Griffiths Introduction to Electrodynamics 4th Ed. §1.2.4–1.2.5、§1.4.1、Appendix A.5 整理。*
