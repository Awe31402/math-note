---
course: 電磁學（一）（中興大學物理系）
episode: 17
lecture: 電磁學（一）6-2 電磁學概論（三之二）
date: 2020-10-12（YouTube 上傳日）
video: https://youtu.be/9-SMxEA9prc
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §5.1.3 Eq. 5.29（p. 219）、§7.3.3–7.3.4（pp. 337–342）、§8.1.1（p. 356）（PDF pp. 238, 356–361, 375）
---

# 第 17 集 · 電磁學（一）6-2：靜場退化、局域電荷守恆、對稱性與假想磁荷 [▶ 影片](https://youtu.be/9-SMxEA9prc)

← 上一集：[016（電磁學概論三之一）](016-em-overview-maxwell-equations-and-wave-equation.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[018（電磁學概論三之三）](018-em-overview-3.md) →

> **課程**：電磁學（一）（Electromagnetism I），國立中興大學物理學系 — 第 17 集
> **講者**：中興大學物理系教授（姓名見第 1 集待確認）
> **來源**：YouTube 錄影逐字稿（54:17，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §5.1.3、§7.3.3–7.3.4、§8.1.1（**SI 國際單位制**，與課本一致）
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【Q&A】` 學生主動提問與回答
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「電荷守恆」常聽成「電荷首層／手通／建克守恒」，「靜磁」聽成「鏡磁／禁磁／禁詞／進磁／淨磁」，「靜電」聽成「禁電／進電」，「磁荷」聽成「詞赫／磁鶴／此刻／詞單集」，「$\epsilon_0$」聽成「Y0」，「$\rho$」聽成「row／Rho」，「$\vec{J}$」聽成「Ga」，「$\vec{E}$」聽成「1」，「法拉第」聽成「法拉地」，「安培定律」聽成「暗鐵定律」，「全域」聽成「痊癒」，「局域／定域」聽成「定御」，「因果律」聽成「英國律」，「時變場」聽成「十變場」，「旋度」聽成「旋渡」，「迷信」聽成「明顯」，「各向同性」聽成「各項同性」，「規範轉換不變」聽成「規範轉換不變」，「不完全對稱」聽成「部分對象／不完全對抗／不完全對照」。板書空檔（`49:24`）的字幕組字樣為 whisper 靜音幻覺，正文略過。

> 這一集延續電磁學概論，從馬克士威方程組（**SI 單位制**）挖掘出四個極具物理深度的結構性內涵：首先看靜電與靜磁同時成立時四條方程如何**退化為看似斷開的兩組**（並拋出「靜電與靜磁是否真的毫無關聯？」的深思問題）；接著由兩條有源方程嚴格推導**局域電荷守恆定律（連續性方程）**，透過「科學三要素（規律性、客觀性、因果律）」對比全域與局域守恆，並鳥瞰**物理學四大守恆定律與背後對稱性（時間平移、空間平移、空間轉動、規範轉換）**；最後由連續性方程引出**穩恆電流 $\nabla\cdot\vec{J} = 0$**，並探討馬克士威方程的不完全對稱與**假想磁荷／磁流**的係數思考題。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 開場更正：第 16 集波動方程推導之正負號](#1-開場更正第-16-集波動方程推導之正負號)
- [2. 靜電與靜磁同時存在：馬克士威方程的退化與思考題](#2-靜電與靜磁同時存在馬克士威方程的退化與思考題)
- [3. 局域電荷守恆定律（連續性方程）](#3-局域電荷守恆定律連續性方程)
  - [3.1 由馬克士威方程組推導微分形式](#31-由馬克士威方程組推導微分形式)
  - [3.2 全域 vs 局域守恆，以及科學三要素（規律、客觀、因果）](#32-全域-vs-局域守恆以及科學三要素規律客觀因果)
  - [3.3 積分形式與因果律詮釋](#33-積分形式與因果律詮釋)
- [4. 物理學四大守恆定律與背後的對稱性／不變性](#4-物理學四大守恆定律與背後的對稱性不變性)
- [5. 副產品：穩恆電流（Steady Current）$\nabla\cdot\vec{J} = 0$](#5-副產品穩恆電流steady-currentnabla-cdotvecj--0)
- [6. 馬克士威方程的不完全對稱與假想磁荷思考題](#6-馬克士威方程的不完全對稱與假想磁荷思考題)
- [7. 一頁速查表](#7-一頁速查表)
- [8. 與後續集數的連結](#8-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本（Griffiths 4th Ed.） |
|---|---|---|
| 更正第 16 集波動方程推導之正負號 | [▶ 00:00](https://youtu.be/9-SMxEA9prc?t=0) | §9.2.1 預覽 |
| 靜電靜磁同時存在與馬克士威方程退化（附思考題） | [▶ 02:15](https://youtu.be/9-SMxEA9prc?t=135) | §7.3.3（p. 337）靜場特例 |
| 由馬克士威方程推導局域電荷守恆（連續性方程） | [▶ 09:35](https://youtu.be/9-SMxEA9prc?t=575) | §5.1.3 Eq. 5.29、§8.1.1（pp. 219, 356） |
| 全域 vs 局域守恆、科學三要素與積分形式因果詮釋 | [▶ 12:10](https://youtu.be/9-SMxEA9prc?t=730) | 課堂物理哲學延伸 |
| 物理學四大守恆定律與對應對稱性／不變性 | [▶ 28:43](https://youtu.be/9-SMxEA9prc?t=1723) | 課堂理論物理總覽（諾特定理精神） |
| 局域守恆的副產品：穩恆電流 $\nabla\cdot\vec{J} = 0$ | [▶ 39:55](https://youtu.be/9-SMxEA9prc?t=2395) | §5.1.3（p. 219） |
| 馬克士威方程不完全對稱與假想磁荷／磁流思考題 | [▶ 48:18](https://youtu.be/9-SMxEA9prc?t=2898) | §7.3.4（pp. 341–342） |

---

## 1. 開場更正：第 16 集波動方程推導之正負號

[▶ 00:00](https://youtu.be/9-SMxEA9prc?t=0)

【Q&A】下課時有同學立刻指出上一節（第 16 集，6-1）在推導電場有源波動方程的某一步正負號寫反（原寫負號），老師於開場用紅筆更正為正號，並順帶逐項核對磁場波動方程中含 $\mu_0\nabla\times\vec{J}$ 項的負號無誤。

---

## 2. 靜電與靜磁同時存在：馬克士威方程的退化與思考題

[▶ 02:15](https://youtu.be/9-SMxEA9prc?t=135)

承第 16 集由法拉第定律得出的附帶結論：**靜電與靜磁要嘛同時存在，要嘛同時不存在**（因為靜磁條件 $\partial\vec{B}/\partial t = \vec{0}$ 與靜電條件 $\nabla\times\vec{E} = \vec{0}$、$\partial\vec{E}/\partial t = \vec{0}$ 互相綁定）。

當系統處於靜電且靜磁的**靜場（static）**狀態時（$\rho, \vec{E}, \vec{B}, \vec{J}$ 不再是時間 $t$ 的顯函數，$\partial\vec{E}/\partial t = \vec{0}$ 且 $\partial\vec{B}/\partial t = \vec{0}$），四條馬克士威方程組（SI 制）退化為：

- **靜電學方程組**（純粹只含電量與電場）：
  $$
  \nabla\cdot\vec{E} = \frac{\rho}{\epsilon_0}, \qquad \nabla\times\vec{E} = \vec{0}
  $$
  （直觀上，靜電場電力線只表現聚散形態、沒有打轉成分，故旋度為零。）
- **靜磁學方程組**（純粹只含電流與磁場）：
  $$
  \nabla\cdot\vec{B} = 0, \qquad \nabla\times\vec{B} = \mu_0\vec{J}
  $$
  （因自然界尚未發現磁荷，磁場散度永遠為零；位移電流項 $\mu_0\epsilon_0\partial\vec{E}/\partial t$ 歸零。）

### 表面斷開 vs 深層思考題（[▶ 05:20](https://youtu.be/9-SMxEA9prc?t=320)）

- 在**時變場**中，法拉第定律與馬克士威修正安培定律把 $\vec{E}$ 與 $\vec{B}$ 緊密糾纏在一起。
- 但在**靜場**中，退化後的兩組方程看起來涇渭分明、完全斷開——只做靜電實驗的人感受不到靜磁，只做靜磁實驗的人也感受不到靜電。
- **課堂深度思考題**（[▶ 07:29](https://youtu.be/9-SMxEA9prc?t=449)）：在靜電且靜磁的情況下，電跟磁之間**真的沒有關聯嗎？**老師明言「**還是有關聯的**」，要同學回去深思關聯究竟藏在哪裡。

> 以下**不是逐字稿內容**，是依本課前後脈絡推論的兩個層次解答：
> 1. **本集第 5 節層次（源的關聯）**：靜磁場的源頭 $\vec{J}$ 本質上是電荷的流動，且透過連續性方程 $\nabla\cdot\vec{J} = -\partial\rho/\partial t$ 與靜電條件 $\partial\rho/\partial t = 0$ 互相制約（故靜電與靜磁必同時存在）。
> 2. **狹義相對論層次（第 155–156 集）**：電場與磁場實為同一個電磁場張量 $F^{\mu\nu}$ 的不同分量。在某一慣性系中觀測到的純靜電場（或純靜磁場），換到另一個等速運動的慣性系來看，就會同時轉化出磁場（與電場），因此靜電與靜磁本質上仍是統一的電磁場。

---

## 3. 局域電荷守恆定律（連續性方程）

[▶ 09:35](https://youtu.be/9-SMxEA9prc?t=575)

### 3.1 由馬克士威方程組推導微分形式

四條馬克士威方程按等號右邊是否有「源（$\rho, \vec{J}$）」可分為無源組與有源組。欲推導電荷守恆，自然從兩條**有源方程**出發：

1. 取**高斯定律** $\nabla\cdot\vec{E} = \dfrac{\rho}{\epsilon_0}$，等號兩邊對時間 $t$ 取一次偏微；因 $\vec{E}$ 行為良好，對時間與空間的偏微順序可交換：
   $$
   \nabla\cdot\left(\frac{\partial\vec{E}}{\partial t}\right) = \frac{1}{\epsilon_0}\frac{\partial\rho}{\partial t}
   $$
2. 由**馬克士威修正安培定律** $\nabla\times\vec{B} = \mu_0\vec{J} + \mu_0\epsilon_0\dfrac{\partial\vec{E}}{\partial t}$ 解出 $\dfrac{\partial\vec{E}}{\partial t}$：
   $$
   \frac{\partial\vec{E}}{\partial t} = \frac{1}{\mu_0\epsilon_0}\left(\nabla\times\vec{B}\right) - \frac{1}{\epsilon_0}\vec{J}
   $$
3. 代入第 1 步左邊，利用恆等式 (4) $\nabla\cdot\left(\nabla\times\vec{B}\right) \equiv 0$（第 11 集已證）：
   $$
   \frac{1}{\mu_0\epsilon_0}\underbrace{\nabla\cdot\left(\nabla\times\vec{B}\right)}_{0} - \frac{1}{\epsilon_0}\nabla\cdot\vec{J} = \frac{1}{\epsilon_0}\frac{\partial\rho}{\partial t}
   $$
4. 兩邊消去 $\dfrac{1}{\epsilon_0}$，即得**局域電荷守恆定律（local conservation of charge，又稱連續性方程 continuity equation）**（[▶ 11:08](https://youtu.be/9-SMxEA9prc?t=668)）：
   $$
   \frac{\partial\rho}{\partial t} + \nabla\cdot\vec{J} = 0 \qquad \Longleftrightarrow \qquad \frac{\partial\rho}{\partial t} = -\nabla\cdot\vec{J}
   $$
   （其中負號至關重要！）

### 3.2 全域 vs 局域守恆，以及科學三要素（規律、客觀、因果）

[▶ 12:10](https://youtu.be/9-SMxEA9prc?t=730)

- **全域電荷守恆（Global Conservation of Charge）**：僅聲稱「整個宇宙的總電荷代數和（正負相抵）不隨時間改變」。
  - **致命缺陷**：若只有全域守恆，無法排除「時刻 $t$ 時宇宙左邊有 $+10$ 單位電荷、右邊為 $0$，下一瞬間 $t + 0^+$ 左邊 $+10$ 莫名其妙消失、右邊莫名其妙多出 $+10$」的瞬移怪象——總和雖維持 $+10$，卻嚴重**違反因果律**！
- **【口頭】任何科學（包括物理學）成立的三大要素**（[▶ 14:46](https://youtu.be/9-SMxEA9prc?t=886)，缺一物理學就垮掉）：
  1. **規律性**：相信自然界種種現象背後有規律可循（否則全世界物理系可以直接關門）。
  2. **客觀性**：針對特定物理現象分析所得的正確結論只有一個，是客觀存在，不是公說公有理。
  3. **因果律（Causality）**：所有物理定律皆以「因（源／輸入）→ 物理機制（黑盒子）→ 果（場／輸出）」呈現（例如馬克士威方程把場寫左邊、源寫右邊），且**因發生的時刻必在果之前，不可對調**（老師以「回到父母結婚前幹掉其中一人」的悖論說明不可妄想時間旅行）。

### 3.3 積分形式與因果律詮釋

[▶ 21:02](https://youtu.be/9-SMxEA9prc?t=1262)

將微分式 $\dfrac{\partial\rho}{\partial t} = -\nabla\cdot\vec{J}$ 兩邊對空間中**任意區域 $\Omega$**（可大可小，甚至小到單一點；封閉邊界面記作 $\partial\Omega$，面積元 $d\vec{A}$ 取**外法線方向**）做體積分：
- 左邊：$\partial/\partial t$ 提出體積分外變全微分 $\dfrac{d}{dt}\iiint_\Omega \rho\,dV = \dfrac{dQ_\Omega}{dt}$（$Q_\Omega$ 為區域 $\Omega$ 內的總電荷代數和）。
- 右邊：對 $-\iiint_\Omega \left(\nabla\cdot\vec{J}\right)dV$ 套用散度定理（第 10 集），得：

$$
\frac{dQ_\Omega}{dt} = -\oiint_{\partial\Omega} \vec{J}\cdot d\vec{A}
$$

- **因果律詮釋**（[▶ 24:38](https://youtu.be/9-SMxEA9prc?t=1478)）：等號右邊是**因**、左邊是**果**！
  - 若區域 $\Omega$ 內總電荷隨時間增加（$\dfrac{dQ_\Omega}{dt} > 0$），由於右邊有**負號**，必然要求 $\oiint_{\partial\Omega} \vec{J}\cdot d\vec{A} < 0$。
  - 因 $d\vec{A}$ 指向**外法線**，內積為負代表電流密度 $\vec{J}$ 整體指向區域**內部**——亦即必須實實在在有電流「流進」$\Omega$ 把正電荷帶進去，裡面的電荷才能增加！徹底排除了無電流卻瞬移的荒謬現象。
- **【口頭】哲學註記**（[▶ 25:09](https://youtu.be/9-SMxEA9prc?t=1509)）：**規律（定律）與限制是一體的兩面**——因為有守恆定律限制，自然界不能想怎樣就怎樣。

---

## 4. 物理學四大守恆定律與背後的對稱性／不變性

[▶ 28:43](https://youtu.be/9-SMxEA9prc?t=1723)

物理學家對守恆定律深信不疑，絕非宗教迷信，而是因為**每一條守恆定律背後，都有一個更根本的對稱性（symmetry）或不變性（invariance）在支撐**（在物理術語中，「對稱性」與「不變性」為同義詞，數學上由理論力學的諾特定理連結）：

| 最重要的四大守恆定律 | 背後支撐的對稱性／不變性 | 物理直覺說明 |
|---|---|---|
| **能量守恆定律** | **時間平移不變性**（時間均勻性） | 把時間原點 $t=0$ 設在上午 9 點或下午 3 點，物理規律完全不變 |
| **動量守恆定律** | **空間平移不變性**（空間均勻性） | 把座標原點設在台中或台北，物理結論完全不變 |
| **角動量守恆定律** | **空間轉動不變性**（空間各向同性） | 把 $+x$ 軸指向台北或台南（各方向地位平等），物理結論完全不變 |
| **局域電荷守恆定律** | **規範轉換不變性（Gauge Invariance）** | 較為隱晦，到電磁學（三）引入電磁勢與規範變換（第 138 集）才會詳談 |

- 【口頭】[▶ 38:22](https://youtu.be/9-SMxEA9prc?t=2302) 老師補充個人觀點：前三條時空對稱性對能量、動量、角動量守恆的信念支撐力道極強（幾乎不可動搖）；相較之下，他個人覺得規範轉換不變性給人的直覺支撐力道稍微弱一點，但仍是馬克士威體系的核心對稱性。

---

## 5. 副產品：穩恆電流（Steady Current）$\nabla\cdot\vec{J} = 0$

[▶ 39:55](https://youtu.be/9-SMxEA9prc?t=2395)

局域電荷守恆定律除了保證因果律外，還有一個與法拉第定律呼應的重要副產品：
- 靜電場的來源是「空間分布不隨時間變化的電荷密度」，數學表述即 $\dfrac{\partial\rho}{\partial t} = 0$。
- 代入連續性方程 $\dfrac{\partial\rho}{\partial t} + \nabla\cdot\vec{J} = 0$，立刻得到等價條件：
  $$
  \frac{\partial\rho}{\partial t} = 0 \quad \Longleftrightarrow \quad \nabla\cdot\vec{J} = 0
  $$
- **穩恆電流（Steady Current）的定義與物理圖像**（[▶ 44:09](https://youtu.be/9-SMxEA9prc?t=2649)）：
  - 一般流動的電荷（例如單獨一個正在移動的點電荷）會改變電荷的空間分布，**不是**穩恆電流，產生的也不是靜磁場。
  - 唯有在**空間中任意一點、任何時刻，流入該點的正電荷量與流出該點的正電荷量剛好完全抵消**，使得「一方面有電流在持續流動，另一方面電荷密度的空間分布完全不隨時間改變」，才稱為**穩恆電流**！
  - 穩恆電流正是產生**靜磁場**的源頭，而其最精準的數學表述就是：
    $$
    \nabla\cdot\vec{J} = 0
    $$

---

## 6. 馬克士威方程的不完全對稱與假想磁荷思考題

[▶ 48:18](https://youtu.be/9-SMxEA9prc?t=2898)

對比四條馬克士威方程，電與磁呈現**不完全對稱**：
- 高斯定律右邊有電荷密度 $\rho/\epsilon_0$，磁高斯定律右邊卻為 $0$；
- 安培定律右邊有電流密度 $\mu_0\vec{J}$，法拉第定律右邊卻為 $\vec{0}$。

**原因**：自然界中至今從未發現**磁荷（magnetic charge，多數書籍稱「磁單極」magnetic monopole，老師偏好稱「磁荷」）**；但迄今也**沒有任何物理理論禁止磁荷存在**。

**課堂思考題**（[▶ 52:00](https://youtu.be/9-SMxEA9prc?t=3120)）：假設自然界真的存在磁荷（空間密度 $\rho_m$），磁荷流動即形成**磁流密度向量 $\vec{J}_m$**。若磁高斯定律寫為：
$$
\nabla\cdot\vec{B} = \mu_0\rho_m
$$
則法拉第定律補上磁流項後：
$$
\nabla\times\vec{E} + \frac{\partial\vec{B}}{\partial t} = \left(?\right)\vec{J}_m
$$
請問問號處的係數應該是多少（例如 $\pm 1,\ \pm\mu_0,\ \pm\epsilon_0,\ \pm\frac{1}{\mu_0},\ \pm\frac{1}{\epsilon_0}$ 等）？

> 以下**不是逐字稿內容**，是依磁荷局域守恆與對照 Griffiths §7.3.4（p. 341 Eq. 7.44）推論的解答：
> 令問號係數為 $\alpha$，將 $\nabla\times\vec{E} + \dfrac{\partial\vec{B}}{\partial t} = \alpha\vec{J}_m$ 兩邊取散度。利用 $\nabla\cdot\left(\nabla\times\vec{E}\right) = 0$ 並代入 $\nabla\cdot\vec{B} = \mu_0\rho_m$：
> $$
> \mu_0\frac{\partial\rho_m}{\partial t} = \alpha\left(\nabla\cdot\vec{J}_m\right)
> $$
> 欲使磁荷同樣滿足局域磁荷守恆定律 $\dfrac{\partial\rho_m}{\partial t} + \nabla\cdot\vec{J}_m = 0$（即 $\dfrac{\partial\rho_m}{\partial t} = -\nabla\cdot\vec{J}_m$），必須唯一取 **$\alpha = -\mu_0$**！因此對稱化後的法拉第定律為 $\nabla\times\vec{E} = -\mu_0\vec{J}_m - \dfrac{\partial\vec{B}}{\partial t}$（完全吻合 Griffiths Eq. 7.44）。

---

## 7. 一頁速查表

| 主題 | 核心公式（SI 單位制） | 推導關鍵一步／物理意義 |
|---|---|---|
| **靜場退化方程組** | 靜電：$\nabla\cdot\vec{E}=\rho/\epsilon_0,\ \nabla\times\vec{E}=\vec{0}$<br>靜磁：$\nabla\cdot\vec{B}=0,\ \nabla\times\vec{B}=\mu_0\vec{J}$ | $\partial\vec{E}/\partial t=\partial\vec{B}/\partial t=\vec{0}$；表面斷開但透過連續性方程（與相對論）仍有深層關聯 |
| **局域電荷守恆（微分式）** | $\dfrac{\partial\rho}{\partial t} + \nabla\cdot\vec{J} = 0$ | 對高斯定律取 $\partial_t$，代入修正安培定律，用 $\nabla\cdot\left(\nabla\times\vec{B}\right)=0$ 消去磁場 |
| **局域電荷守恆（積分式）** | $\dfrac{dQ_\Omega}{dt} = -\displaystyle\oiint_{\partial\Omega}\vec{J}\cdot d\vec{A}$ | 體積分＋散度定理；右因左果，電荷增加必由流入電流造成（符合因果律） |
| **四大守恆與對稱性** | 能量↔時間平移；動量↔空間平移；角動量↔空間轉動；電荷↔規範轉換 | 守恆定律皆由不變性支撐，非宗教迷信 |
| **穩恆電流條件** | $\nabla\cdot\vec{J} = 0 \iff \dfrac{\partial\rho}{\partial t} = 0$ | 空間每點每刻進出電荷完全抵消，產生靜磁場 |

---

## 8. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 靜電退化方程組 $\nabla\cdot\vec{E}=\rho/\epsilon_0,\ \nabla\times\vec{E}=\vec{0}$ | 第 019–021 集（靜電學的理論基礎，搭配 Helmholtz 定理全面展開靜電學） |
| 穩恆電流條件 $\nabla\cdot\vec{J} = 0$ 與靜磁方程組 | 第 067–070 集（電磁學二：靜磁學的理論基礎） |
| 規範轉換不變性（電荷守恆背後的對稱性） | 第 138–140 集（電磁學三：電磁勢、規範變換與羅倫茲規範） |
| 靜電與靜磁的深層關聯 | 第 155–156 集（電磁學四：羅倫茲協變性與電磁場變換性質） |

---

## 附：本集一句話總結

> **由有源馬克士威方程組推出的局域電荷守恆 $\partial_t\rho + \nabla\cdot\vec{J} = 0$ 不僅把電荷守恆釘死在嚴格的因果律上，其背後更連結著規範轉換不變性，並在靜場極限下直接界定了產生靜磁場的穩恆電流條件 $\nabla\cdot\vec{J} = 0$。**

---

*筆記依據中興大學物理系「電磁學（一）」6-2 錄影逐字稿（whisper large-v3-turbo，54:17）與課本 Griffiths Introduction to Electrodynamics 4th Ed. §5.1.3、§7.3.3–7.3.4、§8.1.1 整理。*
