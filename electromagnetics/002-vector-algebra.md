---
course: 電磁學（一）（中興大學物理系）
episode: 2
lecture: 電磁學（一）1-2 數學工具（向量代數）
date: 2020-09-08（YouTube 上傳日）
video: https://youtu.be/6eSaSVZy4Bk
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §1.1.2–1.1.3（課本 pp. 4–8；PDF pp. 23–27）
---

# 第 2 集 · 電磁學（一）1-2：向量三重積、向量正交拆解與純量三重積 [▶ 影片](https://youtu.be/6eSaSVZy4Bk)

← 上一集：[001（向量的線性獨立與基底）](001-linear-independence-and-basis.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[003（位置向量和場的概念）](003-triple-product-geometry-position-vector-and-fields.md) →

> **課程**：電磁學（一）（Electromagnetism I），國立中興大學物理學系 — 第 2 集
> **講者**：中興大學物理系教授（姓名見第 1 集待確認）
> **來源**：YouTube 錄影逐字稿（45:29，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §1.1.2–1.1.3（課本 pp. 4–8；PDF pp. 23–27）
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「外積／叉乘」常聽成「YT／插程」，「三重積」聽成「三重機／三重犀／三層雞／三重七」，「恆等式」聽成「橫等式／同等式」，「線性」聽成「線滿」，「共線」聽成「共線化」，「非零向量」聽成「非靈向量」，「純量／數目字」聽成「負母字」，「方括號」聽成「方瓜符號」，「逗點」聽成「痘点」，「幾何觀點」聽成「啟合的觀點」，「$\vec{e}_1, \vec{e}_2, \vec{e}_3$」常聽成「11 / E1 / E2 / 一二」。板書安靜書寫空檔（如 `05:15–06:45`、`17:22–18:52`、`26:57`、`29:49`、`30:49–31:49` 出現的字幕組文字與食物亂碼）為 whisper 靜音幻覺，正文一律略過並還原正確數學術語。

> 這一集承接第 1 集的基底定理，深入講解兩個在電磁學推導中極為頻繁出現的向量代數恆等式：首先利用「二維基底展開＋與 $\vec{A}$ 取內積＋特例定係數」完整證明**向量三重積恆等式（BAC-CAB 公式）**，並立即應用它將空間中任意向量 $\vec{V}$ 精確拆解為**平行與垂直於某非零向量 $\vec{A}$ 的兩個分量**；後半段則從三階行列式的代數性質出發，嚴格推導**純量三重積**的循環不變性與點叉互換性，正式引入無歧義的簡寫記號 $\left[\vec{A}\,\vec{B}\,\vec{C}\right]$。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 空間維數補充與三維單位向量純代數習題](#1-空間維數補充與三維單位向量純代數習題)
- [2. 向量三重積恆等式（BAC-CAB 公式）的完整證明](#2-向量三重積恆等式bac-cab-公式的完整證明)
  - [2.1 Step 1：先排除平凡退化情況](#21-step-1先排除平凡退化情況)
  - [2.2 Step 2：由幾何垂直關係與第 1 集基底定理設展開式](#22-step-2由幾何垂直關係與第-1-集基底定理設展開式)
  - [2.3 Step 3：兩邊與 $\vec{A}$ 取內積求係數比值](#23-step-3兩邊與-veca-取內積求係數比值)
  - [2.4 Step 4：以特例定出比例常數 $k = 1$（附 $\vec{e}_1,\vec{e}_2,\vec{e}_3$ 新記號）](#24-step-4以特例定出比例常數-k--1附-vece_1vece_2vece_3-新記號)
- [3. 應用：將任意向量 $\vec{V}$ 拆解為平行與垂直於 $\vec{A}$ 的分量](#3-應用將任意向量-vecv-拆解為平行與垂直於-veca-的分量)
  - [3.1 單位向量標記方向與平行分量（投影）](#31-單位向量標記方向與平行分量投影)
  - [3.2 利用向量三重積寫出垂直分量](#32-利用向量三重積寫出垂直分量)
- [4. 純量三重積的代數性質與正式記號](#4-純量三重積的代數性質與正式記號)
  - [4.1 為何括號可以省略？](#41-為何括號可以省略)
  - [4.2 三階行列式表示與兩大代數不變性](#42-三階行列式表示與兩大代數不變性)
  - [4.3 正式簡寫記號 $\left[\vec{A}\,\vec{B}\,\vec{C}\right]$](#43-正式簡寫記號-leftveca-vecb-veccright)
- [5. 一頁速查表](#5-一頁速查表)
- [6. 與後續集數的連結](#6-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本（Griffiths 4th Ed.） |
|---|---|---|
| 空間維數補充與純代數單位向量習題 | [▶ 00:00](https://youtu.be/6eSaSVZy4Bk?t=0) | §1.1.1–1.1.2（背景複習） |
| 向量三重積恆等式（BAC-CAB）完整證明 | [▶ 02:38](https://youtu.be/6eSaSVZy4Bk?t=158) | §1.1.3 (ii)（p. 8，Eq. 1.17） |
| 座標軸與單位向量新記號（$x_1,x_2,x_3$ 與 $\vec{e}_1,\vec{e}_2,\vec{e}_3$） | [▶ 14:21](https://youtu.be/6eSaSVZy4Bk?t=861) | §1.1.2 記號對照（p. 4） |
| 應用：將向量 $\vec{V}$ 沿非零向量 $\vec{A}$ 做平行與垂直拆解 | [▶ 19:22](https://youtu.be/6eSaSVZy4Bk?t=1162) | 課本未單獨成節（課堂應用） |
| 純量三重積：省略括號、三階行列式與兩大代數性質 | [▶ 30:19](https://youtu.be/6eSaSVZy4Bk?t=1819) | §1.1.3 (i)（pp. 7–8，Eq. 1.15–1.16） |
| 純量三重積正式記號 $\left[\vec{A}\,\vec{B}\,\vec{C}\right]$ | [▶ 43:09](https://youtu.be/6eSaSVZy4Bk?t=2589) | 課堂記號補充 |

---

## 1. 空間維數補充與三維單位向量純代數習題

[▶ 00:00](https://youtu.be/6eSaSVZy4Bk?t=0)

- **【口頭】抽象空間的維數**：老師補充強調，「空間」並非純幾何概念，而是可在代數上嚴格定義的抽象結構，因此空間維數 $D$ 可以是任意正整數（$10$ 維、$100$ 維、$10^4$ 維，甚至 $6 \times 10^{23}$ 維）。不過本門課研究的是三維空間中的電磁現象，因此之後的應用通常固定取 $D = 3$。
- **提醒**：高中學過的向量加減、純量乘、內積、外積（中國大陸教材稱「叉乘」）本課不再重頭複習。

### 課堂習題（純代數證明）

[▶ 01:32](https://youtu.be/6eSaSVZy4Bk?t=92)

> **題目**：已知 $\vec{a}, \vec{b}, \vec{c}$ 是三維空間中的三個**單位向量**（$\left|\vec{a}\right| = \left|\vec{b}\right| = \left|\vec{c}\right| = 1$），且滿足
> $$
> \vec{a} \times \vec{b} = \vec{c}
> $$
> 請利用**純代數法**（不准畫圖）證明：
> $$
> \vec{b} \times \vec{c} = \vec{a}, \qquad \vec{c} \times \vec{a} = \vec{b}
> $$

> 以下**不是逐字稿內容**，是依外積定義與本節向量三重積公式推論的純代數解答：
> 1. 由 $\vec{a} \times \vec{b} = \vec{c}$ 兩邊取長度，得 $\left|\vec{a}\right|\left|\vec{b}\right|\sin\theta = \left|\vec{c}\right|$。因三者皆為單位向量，故 $\sin\theta = 1$，於是 $\cos\theta = 0$，即 $\vec{a} \cdot \vec{b} = 0$。
> 2. 將 $\vec{c} = \vec{a} \times \vec{b}$ 代入 $\vec{b} \times \vec{c}$，套用第 2 節證明的向量三重積恆等式：
>    $$
>    \vec{b} \times \vec{c} = \vec{b} \times \left(\vec{a} \times \vec{b}\right) = \left(\vec{b}\cdot\vec{b}\right)\vec{a} - \left(\vec{b}\cdot\vec{a}\right)\vec{b} = 1\cdot\vec{a} - 0\cdot\vec{b} = \vec{a}
>    $$
> 3. 同理，將 $\vec{c} = \vec{a} \times \vec{b}$ 代入 $\vec{c} \times \vec{a} = -\vec{a} \times \left(\vec{a} \times \vec{b}\right)$：
>    $$
>    \vec{c} \times \vec{a} = -\left[\left(\vec{a}\cdot\vec{b}\right)\vec{a} - \left(\vec{a}\cdot\vec{a}\right)\vec{b}\right] = -\left(0 - 1\cdot\vec{b}\right) = \vec{b}
>    $$

---

## 2. 向量三重積恆等式（BAC-CAB 公式）的完整證明

[▶ 02:38](https://youtu.be/6eSaSVZy4Bk?t=158)

要證明的向量代數恆等式為**向量三重積（vector triple product）**公式（Griffiths §1.1.3 Eq. 1.17，俗稱「BAC-CAB rule」）：

$$
\vec{A} \times \left(\vec{B} \times \vec{C}\right) = \left(\vec{A} \cdot \vec{C}\right)\vec{B} - \left(\vec{A} \cdot \vec{B}\right)\vec{C}
$$

### 2.1 Step 1：先排除平凡退化情況

[▶ 02:38](https://youtu.be/6eSaSVZy4Bk?t=158)

在正式推導之前，先檢驗兩種顯然成立的退化情形並將其排除在後續討論之外：
1. **任一向量為零向量**：只要 $\vec{A}, \vec{B}, \vec{C}$ 中至少有一個是 $\vec{0}$，等號左右兩邊皆直接等於 $\vec{0}$，恆等式成立。
2. **$\vec{B}$ 與 $\vec{C}$ 共線（正平行或反平行）**：即存在實數 $c$ 使得 $\vec{B} = c\vec{C}$。此時：
   - 左邊：$\vec{B} \times \vec{C} = \left(c\vec{C}\right) \times \vec{C} = \vec{0}$，故左邊為 $\vec{0}$。
   - 右邊：$\left(\vec{A}\cdot\vec{C}\right)\left(c\vec{C}\right) - \left(\vec{A}\cdot c\vec{C}\right)\vec{C} = c\left(\vec{A}\cdot\vec{C}\right)\vec{C} - c\left(\vec{A}\cdot\vec{C}\right)\vec{C} = \vec{0}$，左右仍相等。

因此以下只需證明：**$\vec{A}, \vec{B}, \vec{C}$ 皆非零向量，且 $\vec{B}$ 與 $\vec{C}$ 不共線**的一般情形。

### 2.2 Step 2：由幾何垂直關係與第 1 集基底定理設展開式

[▶ 04:13](https://youtu.be/6eSaSVZy4Bk?t=253)

1. 因為 $\vec{B}$ 與 $\vec{C}$ 皆非零且不共線，兩者決定三維空間中**唯一一個二維平面**（可視為黑板所在平面），且 $\left\{\vec{B}, \vec{C}\right\}$ 構成這個二維平面的**一組基底**。
2. 看方向（[▶ 07:16](https://youtu.be/6eSaSVZy4Bk?t=436)）：
   - 依外積定義與右手定則，$\vec{B} \times \vec{C}$ 垂直於 $\vec{B}, \vec{C}$ 所在平面（垂直穿出黑板）。
   - 將 $\left(\vec{B} \times \vec{C}\right)$ 視為一個整體向量，再做外積 $\vec{A} \times \left(\vec{B} \times \vec{C}\right)$，結果必垂直於 $\left(\vec{B} \times \vec{C}\right)$，也就是**重新落回 $\vec{B}, \vec{C}$ 所決定的原平面內**！
3. 立刻應用第 1 集的**基底核心定理**（[▶ 08:48](https://youtu.be/6eSaSVZy4Bk?t=528)）：既然 $\vec{A} \times \left(\vec{B} \times \vec{C}\right)$ 位於該二維平面中，且 $\left\{\vec{B}, \vec{C}\right\}$ 為該平面的一組基底，則必存在唯一一對實數係數 $\beta, \gamma$ 使得：
   $$
   \vec{A} \times \left(\vec{B} \times \vec{C}\right) = \beta \vec{B} + \gamma \vec{C}
   $$

### 2.3 Step 3：兩邊與 $\vec{A}$ 取內積求係數比值

[▶ 09:50](https://youtu.be/6eSaSVZy4Bk?t=590)

將上式等號左右兩邊同時與 $\vec{A}$ 取內積：

$$
\vec{A} \cdot \left[\vec{A} \times \left(\vec{B} \times \vec{C}\right)\right] = \beta \left(\vec{A} \cdot \vec{B}\right) + \gamma \left(\vec{A} \cdot \vec{C}\right)
$$

- 由外積定義，向量 $\vec{A} \times \left(\vec{B} \times \vec{C}\right)$ 必然同時垂直於 $\vec{A}$，因此左邊與 $\vec{A}$ 的內積為 $0$：
  $$
  0 = \beta \left(\vec{A} \cdot \vec{B}\right) + \gamma \left(\vec{A} \cdot \vec{C}\right)
  $$
- 雖然此式還不足以單獨決定 $\beta$ 與 $\gamma$，但已決定了兩者的**比值**（[▶ 10:56](https://youtu.be/6eSaSVZy4Bk?t=656)）：
  $$
  \beta : \gamma = \left(\vec{A} \cdot \vec{C}\right) : \left(-\vec{A} \cdot \vec{B}\right)
  $$
- 因此可引入共同比例常數 $k$，寫作 $\beta = k\left(\vec{A}\cdot\vec{C}\right)$、$\gamma = -k\left(\vec{A}\cdot\vec{B}\right)$，代回得：
  $$
  \vec{A} \times \left(\vec{B} \times \vec{C}\right) = k\left(\vec{A}\cdot\vec{C}\right)\vec{B} - k\left(\vec{A}\cdot\vec{B}\right)\vec{C}
  $$

### 2.4 Step 4：以特例定出比例常數 $k = 1$（附 $\vec{e}_1,\vec{e}_2,\vec{e}_3$ 新記號）

[▶ 12:43](https://youtu.be/6eSaSVZy4Bk?t=763)

#### 課堂新記號說明（[▶ 14:21](https://youtu.be/6eSaSVZy4Bk?t=861)）
老師宣布為了之後寫式子（例如指標求和與行列式）方便，直角座標系的 $x, y, z$ 軸有時會改記為 **$x_1, x_2, x_3$ 軸**；對應地，單位向量 $\vec{e}_x, \vec{e}_y, \vec{e}_z$ 會同步改記為 **$\vec{e}_1, \vec{e}_2, \vec{e}_3$**。兩種記號課程中會交替使用。

#### 代入特例求 $k$
由於待證的式子是對任意向量都成立的恆等式，老師選取一組便於心算的特例來決定常數 $k$（[▶ 13:50](https://youtu.be/6eSaSVZy4Bk?t=830)）：

$$
\vec{A} = \vec{e}_1,\qquad \vec{B} = \vec{e}_1,\qquad \vec{C} = \vec{e}_2
$$

- **等號左邊**（[▶ 15:21](https://youtu.be/6eSaSVZy4Bk?t=921)）：
  $$
  \vec{e}_1 \times \left(\vec{e}_1 \times \vec{e}_2\right) = \vec{e}_1 \times \vec{e}_3 = -\vec{e}_2
  $$
  （因 $\vec{e}_3 \times \vec{e}_1 = \vec{e}_2$，交換順序得負號。）
- **等號右邊**（[▶ 15:51](https://youtu.be/6eSaSVZy4Bk?t=951)）：
  $$
  k\left(\vec{e}_1 \cdot \vec{e}_2\right)\vec{e}_1 - k\left(\vec{e}_1 \cdot \vec{e}_1\right)\vec{e}_2 = k\left(0\right)\vec{e}_1 - k\left(1\right)\vec{e}_2 = -k\vec{e}_2
  $$
- 比較左右兩邊 $-\vec{e}_2 = -k\vec{e}_2$，立刻得 **$k = 1$**。

代回即完成向量三重積恆等式的推導：
$$
\vec{A} \times \left(\vec{B} \times \vec{C}\right) = \left(\vec{A}\cdot\vec{C}\right)\vec{B} - \left(\vec{A}\cdot\vec{B}\right)\vec{C} \qquad \square
$$

> 【課本補充】Griffiths §1.1.3（p. 8）提醒：向量外積**不滿足結合律**，即 $\left(\vec{A} \times \vec{B}\right) \times \vec{C} \neq \vec{A} \times \left(\vec{B} \times \vec{C}\right)$；對前者套用外積反交換律可得 $\left(\vec{A} \times \vec{B}\right) \times \vec{C} = -\vec{C} \times \left(\vec{A} \times \vec{B}\right) = \left(\vec{A}\cdot\vec{C}\right)\vec{B} - \left(\vec{B}\cdot\vec{C}\right)\vec{A}$。

---

## 3. 應用：將任意向量 $\vec{V}$ 拆解為平行與垂直於 $\vec{A}$ 的分量

[▶ 19:22](https://youtu.be/6eSaSVZy4Bk?t=1162)

這是一個看似淺顯、但在電磁學推導中極為實用的技巧：**給定三維空間中任一個非零向量 $\vec{A}$ 作為參考方向，空間中任何一個向量 $\vec{V}$ 都可以拆解成「平行於 $\vec{A}$ 的分量向量 $\vec{V}_\parallel$」加上「垂直於 $\vec{A}$ 的分量向量 $\vec{V}_\perp$」之和**：

$$
\vec{V} = \vec{V}_\parallel + \vec{V}_\perp
$$

### 3.1 單位向量標記方向與平行分量（投影）

[▶ 20:25](https://youtu.be/6eSaSVZy4Bk?t=1225)

1. **為何 $\vec{A}$ 必須是非零向量？** 零向量的方向沒有定義，無法指出特定方向。只有當 $\vec{A} \neq \vec{0}$ 時，其長度 $\left|\vec{A}\right| > 0$，才可以合法除以 $\left|\vec{A}\right|$ 寫出恆等式：
   $$
   \vec{A} = \left|\vec{A}\right| \frac{\vec{A}}{\left|\vec{A}\right|} = \left|\vec{A}\right|\vec{e}_A
   $$
   其中沿著 $\vec{A}$ 方向的單位向量（依本課固定記號，右下角標示方向）為：
   $$
   \vec{e}_A \equiv \frac{\vec{A}}{\left|\vec{A}\right|}
   $$
   單位向量最重要的功用就是**標記方向**。

2. **平行分量 $\vec{V}_\parallel$**（[▶ 24:13](https://youtu.be/6eSaSVZy4Bk?t=1453)）：
   - 先將 $\vec{V}$ 與 $\vec{e}_A$ 取內積，得到 $\vec{V}$ 在 $\vec{A}$ 方向上的純量投影 $\left(\vec{e}_A \cdot \vec{V}\right)$。
   - **符號提醒**（[▶ 24:43](https://youtu.be/6eSaSVZy4Bk?t=1483)）：純量投影 $\vec{e}_A \cdot \vec{V}$ **可正、可負、可為零**，對應三種情形：
     - 夾角為銳角 → 正投影（$> 0$）；
     - 夾角為鈍角 → 負投影（$< 0$）；
     - 夾角為直角 → 零投影（$= 0$）。
   - 將此純量乘上單位向量 $\vec{e}_A$ 即變回向量：
     $$
     \vec{V}_\parallel = \left(\vec{e}_A \cdot \vec{V}\right)\vec{e}_A
     $$

### 3.2 利用向量三重積寫出垂直分量

[▶ 26:17](https://youtu.be/6eSaSVZy4Bk?t=1577)

由 $\vec{V} = \vec{V}_\parallel + \vec{V}_\perp$，直接移項得 $\vec{V}_\perp = \vec{V} - \vec{V}_\parallel = \vec{V} - \left(\vec{e}_A \cdot \vec{V}\right)\vec{e}_A$。接著老師施展一個巧妙的代數變形（[▶ 27:27](https://youtu.be/6eSaSVZy4Bk?t=1647)）：

1. 把第一項的 $\vec{V}$ 故意寫成 $1 \cdot \vec{V}$，再把 $1$ 改寫成單位向量與自身的內積 $\vec{e}_A \cdot \vec{e}_A = \left|\vec{e}_A\right|^2 = 1$：
   $$
   \vec{V}_\perp = \left(\vec{e}_A \cdot \vec{e}_A\right)\vec{V} - \left(\vec{e}_A \cdot \vec{V}\right)\vec{e}_A
   $$
2. 逆向套用第 2 節證明的向量三重積恆等式 $\vec{A}\times\left(\vec{B}\times\vec{C}\right) = \left(\vec{A}\cdot\vec{C}\right)\vec{B} - \left(\vec{A}\cdot\vec{B}\right)\vec{C}$：
   - 令公式中的 $\left(\vec{A}, \vec{B}, \vec{C}\right) = \left(\vec{e}_A, \vec{V}, \vec{e}_A\right)$，直接得：
     $$
     \vec{V}_\perp = \vec{e}_A \times \left(\vec{V} \times \vec{e}_A\right)
     $$
   - 若把括號內寫成 $\vec{e}_A \times \vec{V}$，則需補上一個負號（老師在 [▶ 28:35](https://youtu.be/6eSaSVZy4Bk?t=1715) 特別提醒「這會差一個負號」）：
     $$
     \vec{V}_\perp = -\vec{e}_A \times \left(\vec{e}_A \times \vec{V}\right)
     $$

3. **完整正交拆解公式**（[▶ 29:09](https://youtu.be/6eSaSVZy4Bk?t=1749)）：
   - 以單位向量 $\vec{e}_A$ 表示：
     $$
     \vec{V} = \left(\vec{e}_A \cdot \vec{V}\right)\vec{e}_A + \vec{e}_A \times \left(\vec{V} \times \vec{e}_A\right) = \left(\vec{e}_A \cdot \vec{V}\right)\vec{e}_A - \vec{e}_A \times \left(\vec{e}_A \times \vec{V}\right)
     $$
   - 若直接以原非零向量 $\vec{A}$ 表示（代入 $\vec{e}_A = \vec{A}/\left|\vec{A}\right|$）：
     $$
     \vec{V} = \frac{\left(\vec{A}\cdot\vec{V}\right)\vec{A}}{\left|\vec{A}\right|^2} + \frac{\vec{A} \times \left(\vec{V} \times \vec{A}\right)}{\left|\vec{A}\right|^2} = \frac{\left(\vec{A}\cdot\vec{V}\right)\vec{A}}{\left|\vec{A}\right|^2} - \frac{\vec{A} \times \left(\vec{A} \times \vec{V}\right)}{\left|\vec{A}\right|^2}
     $$

---

## 4. 純量三重積的代數性質與正式記號

[▶ 30:19](https://youtu.be/6eSaSVZy4Bk?t=1819)

接下來進入第二個重要向量代數式——三個向量的**純量三重積（scalar triple product）** $\vec{A} \cdot \left(\vec{B} \times \vec{C}\right)$。本節先從純代數出發，下一集再從幾何觀點探討其體積意義。

### 4.1 為何括號可以省略？

[▶ 32:19](https://youtu.be/6eSaSVZy4Bk?t=1939)

數學式中的括號用來規定「括號內先算、括號外後算」。原本寫 $\vec{A} \cdot \left(\vec{B} \times \vec{C}\right)$ 意思是先算外積再算內積；若把括號拿掉寫成 $\vec{A} \cdot \vec{B} \times \vec{C}$，會不會產生歧義？

**答案是不會**：假設有人想先算內積 $\vec{A} \cdot \vec{B}$，算完會得到一個純量數字，而**純量根本不能跟向量 $\vec{C}$ 取外積**（無定義）。因此運算順序唯一可能就是「先算外積、再算內積」，括號完全可以省略：

$$
\vec{A} \cdot \left(\vec{B} \times \vec{C}\right) \equiv \vec{A} \cdot \vec{B} \times \vec{C}
$$

### 4.2 三階行列式表示與兩大代數不變性

[▶ 34:26](https://youtu.be/6eSaSVZy4Bk?t=2066)

在直角座標系下，將三個向量寫成分量形式 $\vec{A} = \left(A_1, A_2, A_3\right)$、$\vec{B} = \left(B_1, B_2, B_3\right)$、$\vec{C} = \left(C_1, C_2, C_3\right)$，則純量三重積等於三階行列式（又因行列式轉置不變、行與列地位平等，兩種寫法相等）：

$$
\vec{A} \cdot \vec{B} \times \vec{C} = \begin{vmatrix} A_1 & A_2 & A_3 \\ B_1 & B_2 & B_3 \\ C_1 & C_2 & C_3 \end{vmatrix} = \begin{vmatrix} A_1 & B_1 & C_1 \\ A_2 & B_2 & C_2 \\ A_3 & B_3 & C_3 \end{vmatrix}
$$

運用高中學過的三階行列式性質，立刻推出兩類核心恆等式：

1. **行列式交換任兩列差一負號；三列循環排列（cyclic permutation）數值與正負號皆不變**（[▶ 35:58](https://youtu.be/6eSaSVZy4Bk?t=2158)）：
   - 將第一列移至最下（做一次循環排列，相當於做兩次兩列對調，$\left(-1\right)^2 = +1$）：
     $$
     \begin{vmatrix} A_1 & A_2 & A_3 \\ B_1 & B_2 & B_3 \\ C_1 & C_2 & C_3 \end{vmatrix}
     = \begin{vmatrix} B_1 & B_2 & B_3 \\ C_1 & C_2 & C_3 \\ A_1 & A_2 & A_3 \end{vmatrix}
     = \begin{vmatrix} C_1 & C_2 & C_3 \\ A_1 & A_2 & A_3 \\ B_1 & B_2 & B_3 \end{vmatrix}
     $$
   - 轉回向量形式，即得**性質一（循環不變性）**（[▶ 38:32](https://youtu.be/6eSaSVZy4Bk?t=2312)）：
     $$
     \vec{A} \cdot \vec{B} \times \vec{C} = \vec{B} \cdot \vec{C} \times \vec{A} = \vec{C} \cdot \vec{A} \times \vec{B}
     $$
   - 若僅交換兩列（例如交換 $\vec{B}$ 與 $\vec{C}$），則出一個負號：
     $$
     \vec{A} \cdot \vec{B} \times \vec{C} = -\vec{A} \cdot \vec{C} \times \vec{B}
     $$
     （與外積交換順序差一負號 $\vec{B}\times\vec{C} = -\vec{C}\times\vec{B}$ 完全吻合！）

2. **點積與叉積位置互換不變**（[▶ 40:35](https://youtu.be/6eSaSVZy4Bk?t=2435)）：
   - 取剛得到的循環等式 $\vec{A} \cdot \vec{B} \times \vec{C} = \vec{C} \cdot \left(\vec{A} \times \vec{B}\right)$。
   - 把 $\left(\vec{A} \times \vec{B}\right)$ 視為一個整體向量，利用**內積的交換律**將它與 $\vec{C}$ 交換順序：
     $$
     \vec{C} \cdot \left(\vec{A} \times \vec{B}\right) = \left(\vec{A} \times \vec{B}\right) \cdot \vec{C} = \vec{A} \times \vec{B} \cdot \vec{C}
     $$
   - 串連首尾即得**性質二（點叉互換性）**：
     $$
     \vec{A} \cdot \vec{B} \times \vec{C} = \vec{A} \times \vec{B} \cdot \vec{C}
     $$

**單憑代數推導的兩類總結**（[▶ 42:08](https://youtu.be/6eSaSVZy4Bk?t=2528)）：
- **規則一**：固定「$\cdot$」與「$\times$」的位置，將 $\vec{A}, \vec{B}, \vec{C}$ **循環排列**，數值與正負號皆不變。
- **規則二**：固定 $\vec{A}, \vec{B}, \vec{C}$ 的順序，將「$\cdot$」與「$\times$」的位置**互換**，數值與正負號皆不變。

### 4.3 正式簡寫記號 $\left[\vec{A}\,\vec{B}\,\vec{C}\right]$

[▶ 43:09](https://youtu.be/6eSaSVZy4Bk?t=2589)

正因為規則二保證了「點」和「叉」無論誰放前、誰放後結果都一模一樣，純量三重積有一套正式且簡潔的方括號記號（**中間不加逗點，也不寫點和叉**）：

$$
\left[\vec{A}\,\vec{B}\,\vec{C}\right] \equiv \vec{A} \cdot \vec{B} \times \vec{C} = \vec{A} \times \vec{B} \cdot \vec{C}
$$

結合規則一（循環排列不變），亦立刻滿足：

$$
\left[\vec{A}\,\vec{B}\,\vec{C}\right] = \left[\vec{B}\,\vec{C}\,\vec{A}\right] = \left[\vec{C}\,\vec{A}\,\vec{B}\right]
$$

而任意交換其中兩個向量的順序則變號（例如 $\left[\vec{A}\,\vec{C}\,\vec{B}\right] = -\left[\vec{A}\,\vec{B}\,\vec{C}\right]$）。老師預告下節課將改從**幾何觀點**重新審視並詮釋這些性質。

---

## 5. 一頁速查表

| 公式／性質 | 數學式 | 推導關鍵一步 |
|---|---|---|
| **向量三重積（BAC-CAB）** | $\vec{A}\times\left(\vec{B}\times\vec{C}\right) = \left(\vec{A}\cdot\vec{C}\right)\vec{B} - \left(\vec{A}\cdot\vec{B}\right)\vec{C}$ | 排除平凡情形後，由雙重垂直知結果落回 $\text{span}\left\{\vec{B},\vec{C}\right\}$ → 寫成 $\beta\vec{B}+\gamma\vec{C}$ → 與 $\vec{A}$ 點積定出 $\beta:\gamma = \vec{A}\cdot\vec{C}:-\vec{A}\cdot\vec{B}$ → 代特例 $\left(\vec{e}_1,\vec{e}_1,\vec{e}_2\right)$ 定出 $k=1$ |
| **向量沿非零 $\vec{A}$ 之正交拆解** | $\vec{V} = \left(\vec{e}_A\cdot\vec{V}\right)\vec{e}_A + \vec{e}_A\times\left(\vec{V}\times\vec{e}_A\right)$（其中 $\vec{e}_A = \vec{A}/\left|\vec{A}\right|$） | $\vec{V}_\perp = \left(\vec{e}_A\cdot\vec{e}_A\right)\vec{V} - \left(\vec{e}_A\cdot\vec{V}\right)\vec{e}_A$，逆套 BAC-CAB（若寫成 $\vec{e}_A\times\left(\vec{e}_A\times\vec{V}\right)$ 須加負號） |
| **純量三重積行列式** | $\left[\vec{A}\,\vec{B}\,\vec{C}\right] = \vec{A}\cdot\vec{B}\times\vec{C} = \det\left(\vec{A},\vec{B},\vec{C}\right)$ | 括號可省（因先內積得純量無法再外積） |
| **純量三重積兩大不變性** | ① 循環排列不變：$\left[\vec{A}\,\vec{B}\,\vec{C}\right]=\left[\vec{B}\,\vec{C}\,\vec{A}\right]=\left[\vec{C}\,\vec{A}\,\vec{B}\right]$<br>② 點叉互換不變：$\vec{A}\cdot\vec{B}\times\vec{C}=\vec{A}\times\vec{B}\cdot\vec{C}$ | ① 行列式三列循環置換（二次對調）；② 結合循環不變與內積交換律 $\vec{C}\cdot\left(\vec{A}\times\vec{B}\right)=\left(\vec{A}\times\vec{B}\right)\cdot\vec{C}$ |
| **直角座標替代記號** | $x,y,z \leftrightarrow x_1,x_2,x_3$；$\vec{e}_x,\vec{e}_y,\vec{e}_z \leftrightarrow \vec{e}_1,\vec{e}_2,\vec{e}_3$ | 方便寫指標求和與行列式 |

---

## 6. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 純量三重積 $\left[\vec{A}\,\vec{B}\,\vec{C}\right]$ 的幾何意義（平行六面體體積） | 第 003 集（1-3 位置向量與場的概念開頭）、第 004–006 集（一般曲線座標系的體積元 $d\tau$） |
| 向量三重積（BAC-CAB）與正交拆解 | 第 011–012 集（向量場偏微分乘積公式，如 $\nabla\times\left(\nabla\times\vec{A}\right)$）、第 065–066 集（點電荷在電磁場中的運動）、第 106–108 集（平面電磁波橫波條件與坡印廷向量） |
| 指標記號 $\vec{e}_1, \vec{e}_2, \vec{e}_3$ | 後續曲線座標系、張量與電磁場動量流（第 103–104 集）推導 |

---

## 附：本集一句話總結

> **向量三重積（BAC-CAB）可由二維基底展開與正交性嚴格證出並用來將任意向量正交拆解，而純量三重積憑三階行列式的循環不變與點叉互換性質得以無歧義地簡記為 $\left[\vec{A}\,\vec{B}\,\vec{C}\right]$。**

---

*筆記依據中興大學物理系「電磁學（一）」1-2 錄影逐字稿（whisper large-v3-turbo，45:29）與課本 Griffiths Introduction to Electrodynamics 4th Ed. §1.1.2–1.1.3 整理。*
