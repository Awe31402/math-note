---
course: 電磁學（一）（中興大學物理系）
episode: 16
lecture: 電磁學（一）6-1 電磁學概論（三之一）
date: 2020-10-12（YouTube 上傳日）
video: https://youtu.be/sFXavmqShZw
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. Advertisement（pp. xiv–xviii）、§7.3.3–7.3.4（pp. 337–339）、§9.2.1（pp. 393–394）（PDF pp. 15–19, 356–358, 412–413）
---

# 第 16 集 · 電磁學（一）6-1：電磁學概論（一）——Maxwell 方程的寫法與線性、定解、Helmholtz 觀點、電磁波方程 [▶ 影片](https://youtu.be/sFXavmqShZw)

← 上一集：[015（Helmholtz 定理）](015-helmholtz-theorem.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[017（電磁學概論三之二）](017-electromagnetism-overview-2.md) →

> **課程**：電磁學（一）（Electromagnetism I），國立中興大學物理學系 — 第 16 集
> **講者**：中興大學物理系教授（姓名待確認，見第 001 集待確認清單）
> **來源**：YouTube 錄影逐字稿（52:01，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. Advertisement、§7.3.3–7.3.4、§9.2.1
> **單位制**：**SI 制**（方程中出現 $\epsilon_0$、$\mu_0$，且 $\epsilon_0\mu_0 = 1/c^2$），與 Griffiths 相同。
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【Q&A】` 學生主動提問與回答
> - `【課堂討論】` 講者問、學生答
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：「源」→ 圓／原／缘、「場」→ 厂／長、「電場」→ 電廠／電脑、「電磁學」→ 電詞學／電子學、「概論」→ 代論、「Lorentz 力」→ 罗伦之力／罗伦兹利／Lawrence Force、「Maxwell 方程」→ max real／Experial／natural／maximal／Mexico／max law 方程、「磁荷」→ 磁鶴／磁壳／磁赫、「恆等於」→ 亨等於／很等於／横等于、「法拉第定律」→ 法拉基定律／法拉基金率／法拉第净率、「冷次定律」→ 冷次定律、「電動勢」→ 電動式／電動序、「磁場的項」→ 市場的項、「微分形式」→ 唯分形式、「非齊次」→ 非其次、「線性疊加」→ 線性疊加／现行叠加、「方程組」→ 方程主、「實數」→ 式數、「附加條件」→ 複雜條件／复加条件、「附加常數」→ 复加常数、「常微分方程」→ 长微分方程／常卫尊方程、「特解」→ 特質、「舉一反百」→ 举一反一百／去一番一千、「花括號」→ 花刮胡刮、「Helmholtz」→ Helmhost／Helm-Holstein／helm host、「唯一決定」→ 位移決定、「位移電流」→ 位移电流、「偏微」→ 偏尾／片尾／篇围／片位、「旋度」→ 旋渡、「$\epsilon_0$」→ Y0、「趴手趴手梯」→ $\partial/\partial t$、「磁高斯定律」→ 词高四定律、「波動方程」→ 活動方程、「無源區域」→ 无缘区域、「物理意義」→ 物理液、「靜磁／靜電」→ 禁磁／禁电／禁词／静次、「時變」→ 十變、「特色」→ 侧色、「聚」→ 锯、「若且唯若」→ 若且为若、「附帶」→ 负担的、「字題」→ 子題。`43:48–44:18`、`45:57–47:27` 為板書空檔的 whisper 幻覺字幕（數字串、「中文字幕——YK」「用的洗水」等），正文略過。

> 電磁學概論要從整體的觀點介紹電磁學。這一集講前幾個子題：古典電磁學的理論基礎是**四個 Maxwell 方程 + Lorentz 力**；源（$\rho$、$\vec{J}$）透過 Maxwell 方程產生場（$\vec{E}$、$\vec{B}$），場再透過 Lorentz 力影響源。老師強調物理學家寫方程的習慣：**場的項寫左邊、源的項寫右邊**，並說明磁荷不存在讓兩條方程右邊為 0。接著：Maxwell 方程組是**非齊次線性**的，解可以線性疊加；用 $dy/dx = x$ 的例子講清楚**通解、特解、定解**；從 **Helmholtz 定理**直觀看出 Maxwell 方程定解唯一；從法拉第定律和修正後的安培定律推出 $\vec{E}$、$\vec{B}$ 的**波動方程**，證明電磁波存在、以光速傳播。最後說明法拉第定律的副產品：**靜電和靜磁要嘛同時存在、要嘛同時不存在**。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 電磁學概論的子題](#1-電磁學概論的子題)
- [2. 電磁學的理論基礎：五個方程式](#2-電磁學的理論基礎五個方程式)
  - [2.1 四個 Maxwell 方程與 Lorentz 力](#21-四個-maxwell-方程與-lorentz-力)
  - [2.2 源產生場、場影響源](#22-源產生場場影響源)
  - [2.3 物理學家的寫法：場在左、源在右](#23-物理學家的寫法場在左源在右)
  - [2.4 法拉第定律與冷次定律](#24-法拉第定律與冷次定律)
- [3. Maxwell 方程組是非齊次線性的：解可線性疊加](#3-maxwell-方程組是非齊次線性的解可線性疊加)
- [4. 通解、特解、定解](#4-通解特解定解)
- [5. 從 Helmholtz 定理看 Maxwell 方程定解唯一](#5-從-helmholtz-定理看-maxwell-方程定解唯一)
- [6. 從 Maxwell 方程推導電磁波方程](#6-從-maxwell-方程推導電磁波方程)
  - [6.1 先分組：哪兩條是運動方程](#61-先分組哪兩條是運動方程)
  - [6.2 電場的波動方程](#62-電場的波動方程)
  - [6.3 磁場的波動方程](#63-磁場的波動方程)
  - [6.4 兩層物理意義：電磁輻射與無源波動](#64-兩層物理意義電磁輻射與無源波動)
  - [6.5 波速是光速](#65-波速是光速)
- [7. 法拉第定律的副產品：靜電與靜磁同時存在](#7-法拉第定律的副產品靜電與靜磁同時存在)
- [8. 一頁速查表](#8-一頁速查表)
- [9. 與後續集數的連結](#9-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本（Griffiths 4th Ed.） |
|---|---|---|
| 電磁學概論的子題 | [▶ 00:00](https://youtu.be/sFXavmqShZw?t=0) | Advertisement（pp. xiv–xviii） |
| 理論基礎：Maxwell 方程 + Lorentz 力；場左源右 | [▶ 01:53](https://youtu.be/sFXavmqShZw?t=113) | §7.3.3 Eq. (7.40)–(7.41)、(7.43)（pp. 337–338） |
| 非齊次線性、解的線性疊加 | [▶ 13:35](https://youtu.be/sFXavmqShZw?t=815) | — |
| 通解、特解、定解 | [▶ 17:48](https://youtu.be/sFXavmqShZw?t=1068) | — |
| Helmholtz 定理看定解唯一 | [▶ 27:12](https://youtu.be/sFXavmqShZw?t=1632) | §1.6.1、Appendix B |
| 推導 $\vec{E}$、$\vec{B}$ 的波動方程；波速 = 光速 | [▶ 29:17](https://youtu.be/sFXavmqShZw?t=1757) | §9.2.1 Eq. (9.40)–(9.42)（pp. 393–394） |
| 法拉第定律：靜電 ⇔ 靜磁 | [▶ 47:27](https://youtu.be/sFXavmqShZw?t=2847) | — |

---

## 1. 電磁學概論的子題

[▶ 00:00](https://youtu.be/sFXavmqShZw?t=0)

希望學生一開始先對電磁學有總體性的認識。「電磁學概論」要講的子題（[▶ 00:31](https://youtu.be/sFXavmqShZw?t=31)、[▶ 01:03](https://youtu.be/sFXavmqShZw?t=63)）：

1. 電磁學的理論基礎
2. 電磁學的方程式（主要是 Maxwell 方程）是線性的，因此解可以線性疊加
3. Maxwell 方程的定解唯一存在
4. 從 Helmholtz 定理看 Maxwell 方程（用 4 看 3）
5. 從 Maxwell 方程推導電場、磁場的波動方程，證實電磁波存在
6. 從 Maxwell 方程推導電荷守恆定律
7. Maxwell 方程中電與磁只有部分對稱，為什麼
8. 古典電磁學的重大特色（第 001 集提過）

本集講到第 5 項，以及法拉第定律的一個副產品（第 7 節）；第 6 項之後留到下一集。

---

## 2. 電磁學的理論基礎：五個方程式

### 2.1 四個 Maxwell 方程與 Lorentz 力

[▶ 01:53](https://youtu.be/sFXavmqShZw?t=113)

古典電磁學的理論基礎是**五個方程式**：四個 Maxwell 方程，加上第五個 **Lorentz 力**方程。

`⚠️ 待確認`：逐字稿沒唸出板書的確切寫法。下面依老師的口頭描述（SI 制、場在左源在右、Lorentz 力右下角加 L）寫出，與 Griffiths Eq. (7.43)、(7.41) 一致。

> **Maxwell 方程（微分形式，物理學家寫法）**
> $$
> \begin{aligned}
> &\text{(i) 高斯定律} && \nabla\cdot\vec{E} = \frac{\rho}{\epsilon_0}\\
> &\text{(ii) 磁高斯定律} && \nabla\cdot\vec{B} = 0\\
> &\text{(iii) 法拉第定律} && \nabla\times\vec{E} + \frac{\partial\vec{B}}{\partial t} = \vec{0}\\
> &\text{(iv) 修正後的安培定律} && \nabla\times\vec{B} - \mu_0\epsilon_0\frac{\partial\vec{E}}{\partial t} = \mu_0\vec{J}
> \end{aligned}
> $$
> 其中 $\vec{E} = \vec{E}\left(\vec{r}, t\right)$、$\vec{B} = \vec{B}\left(\vec{r}, t\right)$、$\rho = \rho\left(\vec{r}, t\right)$、$\vec{J} = \vec{J}\left(\vec{r}, t\right)$。
>
> **Lorentz 力**
> $$
> \vec{F}_L = q\left[\vec{E}\left(\vec{r}\left(t\right), t\right) + \vec{v}\left(t\right)\times\vec{B}\left(\vec{r}\left(t\right), t\right)\right]
> $$
> $\vec{r}\left(t\right)$ 是 $t$ 時刻點電荷 $q$ 所在的位置，$\vec{v}\left(t\right)$ 是它的速度。

**注意**（[▶ 02:23](https://youtu.be/sFXavmqShZw?t=143)）：「$\vec{r}$ 是 $\vec{r}\left(t\right)$、$t$ 時刻 $q$ 所在的位置」這兩條解釋**只適用於第五個 Lorentz 力方程**，不適用於前四個 Maxwell 方程。前四個方程裡根本沒有 $q$；那裡的 $\vec{r}$ 是空間中任意一點（場點）。

四個 Maxwell 方程加一個 Lorentz 力方程，合在一起足以描述、解釋、分析**所有古典電磁現象**（[▶ 02:54](https://youtu.be/sFXavmqShZw?t=174)）。

### 2.2 源產生場、場影響源

[▶ 02:54](https://youtu.be/sFXavmqShZw?t=174)

古典電磁現象表面上花花綠綠，真正分析起來只有**兩大類**：

| 問題 | 誰來回答 |
|---|---|
| **源**（電荷密度、電流密度的空間分佈）如何產生**場**（電場、磁場） | 四個 Maxwell 方程合在一起（[▶ 03:27](https://youtu.be/sFXavmqShZw?t=207)） |
| **場**如何回過頭來影響**源**（電荷、電流） | Lorentz 力方程 $\vec{F}_L$（[▶ 04:02](https://youtu.be/sFXavmqShZw?t=242)） |

源與場就是**因與果**，或者說**輸入與輸出**（[▶ 04:38](https://youtu.be/sFXavmqShZw?t=278)）。

課堂上主要用的是四個 Maxwell 方程，用到 Lorentz 力的場合不多，所以注意力的焦點放在 Maxwell 方程（[▶ 05:09](https://youtu.be/sFXavmqShZw?t=309)）。

### 2.3 物理學家的寫法：場在左、源在右

[▶ 05:42](https://youtu.be/sFXavmqShZw?t=342)

- **數學家**：$A = B$ 也可以寫成 $B = A$，誰在左誰在右無所謂。
- **物理學家**：方程式是用來描述物理現象的，所以會講究誰該寫左邊、誰該寫右邊（[▶ 06:12](https://youtu.be/sFXavmqShZw?t=372)）。習慣是**場的項寫在左邊，源的項寫在右邊**（[▶ 06:47](https://youtu.be/sFXavmqShZw?t=407)）。

逐條看（[▶ 06:47](https://youtu.be/sFXavmqShZw?t=407)–[▶ 09:20](https://youtu.be/sFXavmqShZw?t=560)）：

| 方程 | 左邊（場） | 右邊（源） |
|---|---|---|
| (i) 高斯定律 | 電場 | 電荷密度 $\rho/\epsilon_0$ |
| (ii) 磁高斯定律 | 磁場 | 0：**自然界找不到磁荷**，磁荷密度恆為 0。如果有磁荷，這裡就要寫磁荷密度（[▶ 07:18](https://youtu.be/sFXavmqShZw?t=438)） |
| (iii) 法拉第定律 | 電場、磁場 | 0：沒有磁荷，連帶也**沒有磁流**（磁荷的流動）。如果有磁荷，這裡要寫磁流的項（[▶ 07:48](https://youtu.be/sFXavmqShZw?t=468)、[▶ 08:19](https://youtu.be/sFXavmqShZw?t=499)） |
| (iv) 修正後的安培定律 | 磁場、電場（Maxwell 加上的位移電流項） | 電流密度：電流就是電荷的流動，自然界有電荷就有電流（[▶ 08:50](https://youtu.be/sFXavmqShZw?t=530)） |

這樣寫，整個方程呈現的是：**某種物理機制作用在場上 = 源**（[▶ 11:31](https://youtu.be/sFXavmqShZw?t=691)）。

- (i)：取散度作用在電場上 = 源（電荷）（[▶ 12:02](https://youtu.be/sFXavmqShZw?t=722)）。
- (ii)：取散度作用在磁場上 = 磁荷的項，恆為 0。
- (iii)：取旋度、對時間偏微分，作用在場上 = 磁流的項，恆為 0。
- (iv)：取旋度、對時間偏微分，作用在場上 = 電流（[▶ 12:33](https://youtu.be/sFXavmqShZw?t=753)）。

【課本補充】Griffiths §7.3.3（p. 338）Eq. (7.43) 也把 Maxwell 方程寫成場在左、源在右的形式，並說這樣寫強調「所有電磁場最終都來自電荷和電流」：Maxwell 方程告訴你電荷如何產生場，力的定律告訴你場如何影響電荷——和老師的「源產生場、場影響源」完全一致。§7.3.4（p. 338）討論若有磁荷 $\rho_m$、磁流 $\vec{J}_m$ 時 Maxwell 方程的對稱形式（Eq. (7.44)）。

### 2.4 法拉第定律與冷次定律

[▶ 09:20](https://youtu.be/sFXavmqShZw?t=560)

有些人喜歡把法拉第定律寫成 $\nabla\times\vec{E} = -\dfrac{\partial\vec{B}}{\partial t}$。照物理學家的習慣，這不太合適：$\partial\vec{B}/\partial t$ 講的是磁場，是**場的項**，應該寫左邊（[▶ 09:50](https://youtu.be/sFXavmqShZw?t=590)）。

但這樣寫有一個好處：**凸顯那個負號**。這個負號就是高中物理學的**冷次定律**：

- 冷次定律是**定性**的：磁通量的變化會感應出電動勢，電動勢的方向是沿著**阻止磁通量進一步變化**的方向（[▶ 10:27](https://youtu.be/sFXavmqShZw?t=627)）。它只牽涉這個負號，沒講磁通量變化多大會產生多大的電動勢。
- 法拉第定律既講到負號，也有**定量**的正確描述（[▶ 10:59](https://youtu.be/sFXavmqShZw?t=659)）。

所以照物理學家的喜好，$\partial\vec{B}/\partial t$ 這項還是寫在左邊。

---

## 3. Maxwell 方程組是非齊次線性的：解可線性疊加

[▶ 13:35](https://youtu.be/sFXavmqShZw?t=815)

仔細看四個 Maxwell 方程：作用在場上的物理機制，不管是取散度、取旋度、還是對時間取一次偏微分，**通通是線性的**，數學上都可以用線性算符表示。所以四個 Maxwell 方程**都是線性方程**。

**齊次與非齊次**（[▶ 14:07](https://youtu.be/sFXavmqShZw?t=847)）：

- 單獨看：(i)、(iv) 右邊不等於 0，是**非齊次**線性；(ii)、(iii) 右邊恆為 0（沒有磁荷、磁流），是**齊次**線性。
- 把四個看成一組（**Maxwell 方程組**）：只要有一個是非齊次的，整組就是非齊次的（[▶ 14:40](https://youtu.be/sFXavmqShZw?t=880)）。所以 Maxwell 方程組是**非齊次線性方程組**。

只要是線性方程，解就有可線性疊加性；非齊次的有非齊次版本的疊加性（[▶ 15:12](https://youtu.be/sFXavmqShZw?t=912)）：

> **Maxwell 方程組解的線性疊加**（[▶ 15:43](https://youtu.be/sFXavmqShZw?t=943)）
> 若源 $\left(\rho_1, \vec{J}_1\right)$ 解出 $\left(\vec{E}_1, \vec{B}_1\right)$，且源 $\left(\rho_2, \vec{J}_2\right)$ 解出 $\left(\vec{E}_2, \vec{B}_2\right)$，則源
> $$
> \rho = c_1\rho_1 + c_2\rho_2,\qquad \vec{J} = c_1\vec{J}_1 + c_2\vec{J}_2
> $$
> 解出（[▶ 16:13](https://youtu.be/sFXavmqShZw?t=973)）
> $$
> \vec{E} = c_1\vec{E}_1 + c_2\vec{E}_2,\qquad \vec{B} = c_1\vec{B}_1 + c_2\vec{B}_2
> $$
> $c_1$、$c_2$ 是任意兩個實數**常數**：既不是 $\vec{r}$ 的函數，也不是 $t$ 的函數（[▶ 17:15](https://youtu.be/sFXavmqShZw?t=1035)）。

**證明**：超級簡單，把 $\vec{E}$、$\vec{B}$ 直接代回原方程組驗證（[▶ 16:43](https://youtu.be/sFXavmqShZw?t=1003)）。

> 以下**不是逐字稿內容**，是驗證的一個例子：以 (iv) 為例，
> $$
> \nabla\times\left(c_1\vec{B}_1 + c_2\vec{B}_2\right) - \mu_0\epsilon_0\frac{\partial}{\partial t}\left(c_1\vec{E}_1 + c_2\vec{E}_2\right) = c_1\left(\mu_0\vec{J}_1\right) + c_2\left(\mu_0\vec{J}_2\right) = \mu_0\vec{J}
> $$
> 用到旋度、偏微分是線性算符，且 $c_1$、$c_2$ 是常數，可以提出來。其他三條同理；(ii)、(iii) 右邊是 $c_1\cdot 0 + c_2\cdot 0 = 0$。

---

## 4. 通解、特解、定解

[▶ 17:48](https://youtu.be/sFXavmqShZw?t=1068)

可以證明 Maxwell 方程組的**定解唯一存在**。要講定解，得同時講**通解**和**特解**。這三個名詞指的都是微分方程（常微分、偏微分方程或方程組）的解（[▶ 18:19](https://youtu.be/sFXavmqShZw?t=1099)）。用一個很簡單的常微分方程來說明，請大家「舉一反百」。

**例子**（[▶ 18:50](https://youtu.be/sFXavmqShZw?t=1130)）：$y = y\left(x\right)$ 是待解函數，

$$
\frac{dy}{dx} = x,\qquad \text{附加條件：}\; y\left(0\right) = 1
$$

**附加條件**（[▶ 19:25](https://youtu.be/sFXavmqShZw?t=1165)）：

- 如果 $x$ 的物理意義是空間座標，附加條件就是**邊界條件**。
- 如果 $x$ 其實是時間（習慣上改用 $t$，但誰規定時間一定要用 $t$），附加條件就是**初始條件**（[▶ 19:55](https://youtu.be/sFXavmqShZw?t=1195)）。
- 兩者總稱**附加條件**。

先不管附加條件，解方程得（[▶ 20:26](https://youtu.be/sFXavmqShZw?t=1226)）：

$$
y\left(x\right) = \frac{1}{2}x^2 + c,\qquad c \in \mathbb{R}\text{ 任意}
$$

> **三個定義**
> - **特解**：代入任何一個特定的 $c$ 值得到的解（[▶ 20:56](https://youtu.be/sFXavmqShZw?t=1256)）。例如 $c = 0, 1, 2, \sqrt{2}, 3, -5, -\sqrt{5}, \pi, \ldots$ 各給一個特解，共有無窮多個（[▶ 21:27](https://youtu.be/sFXavmqShZw?t=1287)）。
> - **通解**：**所有特解所組成的集合**（[▶ 21:58](https://youtu.be/sFXavmqShZw?t=1318)）。通解在概念上是一個集合，所以應寫成
>   $$
>   \left\{\, y\left(x\right) = \frac{1}{2}x^2 + c \;\middle|\; c \in \mathbb{R}\,\right\}
>   $$
> - **定解**：所有特解中，**同時又滿足附加條件**的解（[▶ 22:34](https://youtu.be/sFXavmqShZw?t=1354)、[▶ 23:05](https://youtu.be/sFXavmqShZw?t=1385)）。

**定解可能不存在、也可能不唯一**（[▶ 23:05](https://youtu.be/sFXavmqShZw?t=1385)）：微分方程各式各樣，有些長得很奇怪，尤其附加條件亂給時，定解可能不存在；有時定解存在但不唯一——同時滿足附加條件的特解可能有 2 個、3 個、10 個、100 個，甚至無窮多個（[▶ 23:37](https://youtu.be/sFXavmqShZw?t=1417)）。

本例很「不奇怪」：代入 $y\left(0\right) = 1$ 得 $c = 1$，定解是

$$
y\left(x\right) = \frac{1}{2}x^2 + 1
$$

只有這一個，定解唯一（[▶ 24:08](https://youtu.be/sFXavmqShZw?t=1448)）。一般看起來很平常的微分方程，定解應該都是唯一的（[▶ 24:38](https://youtu.be/sFXavmqShZw?t=1478)）。

**Maxwell 方程組的附加條件**（[▶ 25:08](https://youtu.be/sFXavmqShZw?t=1508)）：Maxwell 方程組有對空間的偏微分，也有對時間的一次偏微分，所以本質上是**運動方程組**（[▶ 25:40](https://youtu.be/sFXavmqShZw?t=1540)）。從物理觀點，它的附加條件有兩類：**邊界條件**和**初始條件**（[▶ 26:10](https://youtu.be/sFXavmqShZw?t=1570)）。

可以證明 Maxwell 方程組的定解唯一存在。時間關係先跳過證明；如果第三節課還有時間會回來證。這個證明對講解靜電學不是那麼重要（[▶ 26:41](https://youtu.be/sFXavmqShZw?t=1601)）。

---

## 5. 從 Helmholtz 定理看 Maxwell 方程定解唯一

[▶ 27:12](https://youtu.be/sFXavmqShZw?t=1632)

數學上的證明不一定有感覺，所以從**直觀**的觀點，用 Helmholtz 定理（第 015 集）來看：

| 場 | 散度由誰告訴 | 旋度由誰告訴 | 結論 |
|---|---|---|---|
| 電場 $\vec{E}$ | (i) 高斯定律（[▶ 27:43](https://youtu.be/sFXavmqShZw?t=1663)） | (iii) 法拉第定律 | 再配合附加條件，依 Helmholtz 定理，$\vec{E}$ 被唯一決定 |
| 磁場 $\vec{B}$ | (ii) 磁高斯定律（[▶ 28:14](https://youtu.be/sFXavmqShZw?t=1694)） | (iv) 修正後的安培定律 | 再配合附加條件，$\vec{B}$ 被唯一決定 |

所以從 Helmholtz 定理看，直觀上很清楚為什麼 Maxwell 方程組的定解唯一存在（[▶ 28:47](https://youtu.be/sFXavmqShZw?t=1727)）。

老師再次強調：Helmholtz 定理在電磁學中是很重要的數學定理，幫助我們掌握電場和磁場，是**求解電磁學問題的靠山**（[▶ 29:17](https://youtu.be/sFXavmqShZw?t=1757)）。

---

## 6. 從 Maxwell 方程推導電磁波方程

[▶ 29:17](https://youtu.be/sFXavmqShZw?t=1757)

從 Maxwell 方程組推導電磁波的方程，證明電磁波存在。推導過程中可以體認到，**Maxwell 對安培定律的修正有多關鍵**：少了位移電流項，就推不出電磁波方程（[▶ 29:49](https://youtu.be/sFXavmqShZw?t=1789)）。所謂電磁波方程，就是電場和磁場的波動方程。

### 6.1 先分組：哪兩條是運動方程

[▶ 30:21](https://youtu.be/sFXavmqShZw?t=1821)

推導前先冷靜觀察。依有沒有對時間 $t$ 偏微分，四個方程分成兩組：

| 小組 | 方程 | 性質 |
|---|---|---|
| 第一組 | (i) 高斯定律、(ii) 磁高斯定律 | 沒有 $\partial/\partial t$ |
| 第二組 | (iii) 法拉第定律、(iv) 修正後的安培定律 | 有 $\partial/\partial t$，本質上是**運動方程**（[▶ 30:52](https://youtu.be/sFXavmqShZw?t=1852)）。安培定律沒被 Maxwell 修正前沒有 $\partial/\partial t$ |

從數學觀點，第一組可以看成第二組運動方程的**初始條件**（[▶ 31:22](https://youtu.be/sFXavmqShZw?t=1882)）。

電磁波方程是運動方程，所以要從第二組著手（[▶ 31:52](https://youtu.be/sFXavmqShZw?t=1912)）。

### 6.2 電場的波動方程

[▶ 31:52](https://youtu.be/sFXavmqShZw?t=1912)

從法拉第定律出發，兩邊同時取旋度（[▶ 32:24](https://youtu.be/sFXavmqShZw?t=1944)）：

$$
\nabla\times\left(\nabla\times\vec{E}\right) + \nabla\times\frac{\partial\vec{B}}{\partial t} = \vec{0}
$$

1. **第一項**：用恆等式 (7)（第 011 集），$\nabla\times\left(\nabla\times\vec{E}\right) = \nabla\left(\nabla\cdot\vec{E}\right) - \nabla^2\vec{E}$；再用高斯定律 $\nabla\cdot\vec{E} = \rho/\epsilon_0$ 代入（[▶ 32:54](https://youtu.be/sFXavmqShZw?t=1974)）。
2. **第二項**：物理問題中的電場、磁場行為良好（可無限多次偏微分），偏微分順序可以顛倒，先取旋度再對 $t$ 偏微：$\nabla\times\dfrac{\partial\vec{B}}{\partial t} = \dfrac{\partial}{\partial t}\left(\nabla\times\vec{B}\right)$。
3. 用修正後的安培定律 $\nabla\times\vec{B} = \mu_0\vec{J} + \mu_0\epsilon_0\dfrac{\partial\vec{E}}{\partial t}$ 代入（[▶ 33:26](https://youtu.be/sFXavmqShZw?t=2006)）。**Maxwell 的修正項就在這裡**——如果沒有修正，會怎麼樣？（老師留給大家想）
4. 再對 $t$ 偏微：$\mu_0\epsilon_0$ 是常數，偏微作用不到它們，得 $\mu_0\epsilon_0\,\partial^2\vec{E}/\partial t^2$（[▶ 33:56](https://youtu.be/sFXavmqShZw?t=2036)）。

整理後，場的項放左邊、源的項放右邊：

> **電場的波動方程**
> $$
> \left(\nabla^2 - \mu_0\epsilon_0\frac{\partial^2}{\partial t^2}\right)\vec{E} = \frac{1}{\epsilon_0}\nabla\rho + \mu_0\frac{\partial\vec{J}}{\partial t}
> $$

- 本來應寫成 $\nabla^2\vec{E} - \mu_0\epsilon_0\dfrac{\partial^2\vec{E}}{\partial t^2}$；最好改成上面的寫法，好處是**凸顯有一個線性算符作用在電場上**（[▶ 34:27](https://youtu.be/sFXavmqShZw?t=2067)）。這也是物理學家寫方程的習慣。
- 右邊 $\nabla\rho$ 和 $\partial\vec{J}/\partial t$ 是源的項（[▶ 34:57](https://youtu.be/sFXavmqShZw?t=2097)）。

> 以下**不是逐字稿內容**，是把正負號整理一遍的推導（老師板書時曾請學生幫忙檢查正負號，[▶ 34:57](https://youtu.be/sFXavmqShZw?t=2097)）：
> $$
> \nabla\left(\frac{\rho}{\epsilon_0}\right) - \nabla^2\vec{E} + \frac{\partial}{\partial t}\left(\mu_0\vec{J} + \mu_0\epsilon_0\frac{\partial\vec{E}}{\partial t}\right) = \vec{0}
> \;\Longrightarrow\;
> \nabla^2\vec{E} - \mu_0\epsilon_0\frac{\partial^2\vec{E}}{\partial t^2} = \frac{1}{\epsilon_0}\nabla\rho + \mu_0\frac{\partial\vec{J}}{\partial t}
> $$

【Q&A】板書右邊有一個正負號寫錯，下課時被學生挑出來。老師在下一集（[017](017-electromagnetism-overview-2.md)）開頭用紅筆把原本的負號更正為**正號**，和上式一致。

### 6.3 磁場的波動方程

[▶ 35:28](https://youtu.be/sFXavmqShZw?t=2128)

從另一條有 $\partial/\partial t$ 的方程——修正後的安培定律出發，兩邊同時取旋度，過程和電場一樣（[▶ 36:01](https://youtu.be/sFXavmqShZw?t=2161)）：

$$
\nabla\times\left(\nabla\times\vec{B}\right) - \mu_0\epsilon_0\frac{\partial}{\partial t}\left(\nabla\times\vec{E}\right) = \mu_0\nabla\times\vec{J}
$$

1. $\nabla\times\left(\nabla\times\vec{B}\right) = \nabla\left(\nabla\cdot\vec{B}\right) - \nabla^2\vec{B}$，而磁高斯定律 $\nabla\cdot\vec{B} = 0$，只剩 $-\nabla^2\vec{B}$（[▶ 36:31](https://youtu.be/sFXavmqShZw?t=2191)）。
2. 偏微順序顛倒後，用法拉第定律 $\nabla\times\vec{E} = -\partial\vec{B}/\partial t$，再對 $t$ 偏微一次。
3. $\mu_0\nabla\times\vec{J}$ 是源的項，永遠放右邊。

【課堂討論】老師在移項時故意問正負號對不對（[▶ 37:03](https://youtu.be/sFXavmqShZw?t=2223)），學生檢查出一個負號。老師：「檢查到就大聲糾正，對自己要有信心……其實是有專心聽講，可是就是缺乏自信，沒關係，自信心慢慢培養。」（[▶ 37:34](https://youtu.be/sFXavmqShZw?t=2254)、[▶ 38:07](https://youtu.be/sFXavmqShZw?t=2287)）本來左邊是「負號、正號」，把總的負號搬到右邊，變成「正號、負號」：

> **磁場的波動方程**
> $$
> \left(\nabla^2 - \mu_0\epsilon_0\frac{\partial^2}{\partial t^2}\right)\vec{B} = -\mu_0\nabla\times\vec{J}
> $$

> 以下**不是逐字稿內容**，是正負號的整理：$-\nabla^2\vec{B} - \mu_0\epsilon_0\dfrac{\partial}{\partial t}\left(-\dfrac{\partial\vec{B}}{\partial t}\right) = \mu_0\nabla\times\vec{J}$，即 $-\nabla^2\vec{B} + \mu_0\epsilon_0\dfrac{\partial^2\vec{B}}{\partial t^2} = \mu_0\nabla\times\vec{J}$；兩邊乘 $-1$ 得上式。

### 6.4 兩層物理意義：電磁輻射與無源波動

[▶ 38:37](https://youtu.be/sFXavmqShZw?t=2317)

兩個波動方程的右邊都牽涉到源：電場方程牽涉 $\rho$ 和 $\vec{J}$，磁場方程只牽涉 $\vec{J}$（[▶ 39:07](https://youtu.be/sFXavmqShZw?t=2347)）。

**第一層意義：電磁輻射**（[▶ 39:38](https://youtu.be/sFXavmqShZw?t=2378)、[▶ 40:09](https://youtu.be/sFXavmqShZw?t=2409)）。嚴格來說，這兩個方程首先談的是**源如何產生場**：物理機制（線性的）在左邊，所以解可以線性疊加（非齊次線性）。所以它們本質上是**電磁輻射的方程式**：電場和磁場如何由源激發出來。

**第二層意義：波動**（[▶ 40:42](https://youtu.be/sFXavmqShZw?t=2442)）。老師畫圖：廣大的三維空間中，某一部分有源 $\rho$、$\vec{J}$。源經由某種機制產生電場和磁場，方程左邊告訴你，場會向四面八方傳播（[▶ 41:16](https://youtu.be/sFXavmqShZw?t=2476)）。終於傳播到 $\rho = 0$、$\vec{J} = \vec{0}$ 的**無源區域**，方程蛻變為右邊恆為 0：

> **無源的波動方程**（[▶ 41:46](https://youtu.be/sFXavmqShZw?t=2506)）
> $$
> \left(\nabla^2 - \mu_0\epsilon_0\frac{\partial^2}{\partial t^2}\right)\vec{E} = \vec{0},\qquad
> \left(\nabla^2 - \mu_0\epsilon_0\frac{\partial^2}{\partial t^2}\right)\vec{B} = \vec{0}
> $$

這時物理意義只剩下**電場和磁場如何傳播**，是單單純純的波動方程（[▶ 42:46](https://youtu.be/sFXavmqShZw?t=2566)、[▶ 43:18](https://youtu.be/sFXavmqShZw?t=2598)）。

### 6.5 波速是光速

[▶ 44:48](https://youtu.be/sFXavmqShZw?t=2688)

推導中用到大一下普通物理學過的等式（[▶ 45:19](https://youtu.be/sFXavmqShZw?t=2719)）：

$$
\epsilon_0\mu_0 = \frac{1}{c^2}
$$

所以順便證明了：**電磁波在真空中的傳播速度是光速**。

> 以下**不是逐字稿內容**，是補充說明：一維波動方程 $\dfrac{\partial^2 f}{\partial x^2} - \dfrac{1}{v^2}\dfrac{\partial^2 f}{\partial t^2} = 0$ 的波速是 $v$。比較係數，$\dfrac{1}{v^2} = \mu_0\epsilon_0$，所以 $v = \dfrac{1}{\sqrt{\mu_0\epsilon_0}} = c$。

【課本補充】Griffiths §9.2.1（pp. 393–394）Eq. (9.40)–(9.42) 由真空中無源的 Maxwell 方程推出 $\nabla^2\vec{E} = \mu_0\epsilon_0\,\partial^2\vec{E}/\partial t^2$、$\nabla^2\vec{B} = \mu_0\epsilon_0\,\partial^2\vec{B}/\partial t^2$，波速 $v = 1/\sqrt{\epsilon_0\mu_0} = 3.00\times 10^8$ m/s。課本只推無源情形；本課先推有源版本，再退化到無源。

下一個子題是從 Maxwell 方程組推導電荷守恆定律（[▶ 45:19](https://youtu.be/sFXavmqShZw?t=2719)），但先談另一個很重要的問題。

---

## 7. 法拉第定律的副產品：靜電與靜磁同時存在

[▶ 47:27](https://youtu.be/sFXavmqShZw?t=2847)

法拉第定律本來是**磁感應定律**：告訴我們磁場如何感應出電場；積分形式則是磁通量的變化如何感應出電動勢。但它也能附帶告訴我們別的事情（[▶ 47:58](https://youtu.be/sFXavmqShZw?t=2878)）。

**靜磁 ⇒ 靜電**：

- **靜磁**：磁場的空間分佈不隨時間改變，$\partial\vec{B}/\partial t = \vec{0}$（[▶ 48:29](https://youtu.be/sFXavmqShZw?t=2909)）。
- 法拉第定律立刻給 $\nabla\times\vec{E} = \vec{0}$。電場的旋度為 0，這就是**靜電場**。

**靜電 ⇒ 靜磁**（[▶ 48:59](https://youtu.be/sFXavmqShZw?t=2939)）：

- 靜電場的重大特色是旋度為 0。直觀上：靜電場由**相對靜止的點電荷**產生，用電力線來想，電力線的分佈一定是**聚散形態**——從正電荷向四面八方發散，向負電荷集中（[▶ 49:35](https://youtu.be/sFXavmqShZw?t=2975)）。所以只有散度、沒有旋度（[▶ 50:05](https://youtu.be/sFXavmqShZw?t=3005)）。
- $\nabla\times\vec{E} = \vec{0}$ 代入法拉第定律，得 $\partial\vec{B}/\partial t = \vec{0}$，就是靜磁（[▶ 50:36](https://youtu.be/sFXavmqShZw?t=3036)）。

> **結論**（[▶ 51:08](https://youtu.be/sFXavmqShZw?t=3068)）
> $$
> \text{靜電} \iff \text{靜磁}
> $$
> 靜電和靜磁情況**要嘛同時存在，要嘛同時不存在**。換句話說，如果電場部分是時變的，磁場部分必定也是時變的，不用再問。

---

## 8. 一頁速查表

### 理論基礎（SI 制）

| 方程 | 式子（場左、源右） | 角色 |
|---|---|---|
| (i) 高斯定律 | $\nabla\cdot\vec{E} = \rho/\epsilon_0$ | 告訴 $\vec{E}$ 的散度 |
| (ii) 磁高斯定律 | $\nabla\cdot\vec{B} = 0$（無磁荷） | 告訴 $\vec{B}$ 的散度 |
| (iii) 法拉第定律 | $\nabla\times\vec{E} + \partial\vec{B}/\partial t = \vec{0}$（無磁流） | 告訴 $\vec{E}$ 的旋度；運動方程 |
| (iv) 修正後安培定律 | $\nabla\times\vec{B} - \mu_0\epsilon_0\,\partial\vec{E}/\partial t = \mu_0\vec{J}$ | 告訴 $\vec{B}$ 的旋度；運動方程 |
| Lorentz 力 | $\vec{F}_L = q\left[\vec{E} + \vec{v}\times\vec{B}\right]$（在 $q$ 的位置 $\vec{r}\left(t\right)$） | 場影響源 |

### 解的性質

| 項目 | 內容 | 關鍵 |
|---|---|---|
| 線性 | 非齊次線性方程組；源 $c_1\left(\rho_1, \vec{J}_1\right) + c_2\left(\rho_2, \vec{J}_2\right)$ → 場 $c_1\left(\vec{E}_1, \vec{B}_1\right) + c_2\left(\vec{E}_2, \vec{B}_2\right)$ | 散度、旋度、$\partial_t$ 都是線性算符；$c_1, c_2$ 為常數 |
| 特解／通解／定解 | 特解：一個特定 $c$；通解：所有特解的**集合**；定解：滿足附加條件的特解 | $dy/dx = x$，$y\left(0\right) = 1$ → 定解 $y = x^2/2 + 1$ |
| 定解唯一 | (i)(iii) 給 $\vec{E}$ 的散度、旋度；(ii)(iv) 給 $\vec{B}$ 的散度、旋度 | Helmholtz 定理 + 附加條件（邊界、初始） |

### 波動方程

| 場 | 方程 | 推導關鍵一步 |
|---|---|---|
| $\vec{E}$ | $\left(\nabla^2 - \mu_0\epsilon_0\partial_t^2\right)\vec{E} = \frac{1}{\epsilon_0}\nabla\rho + \mu_0\partial_t\vec{J}$ | 法拉第定律取旋度，用恆等式 (7)、高斯定律、修正後安培定律 |
| $\vec{B}$ | $\left(\nabla^2 - \mu_0\epsilon_0\partial_t^2\right)\vec{B} = -\mu_0\nabla\times\vec{J}$ | 安培定律取旋度，用恆等式 (7)、$\nabla\cdot\vec{B} = 0$、法拉第定律 |
| 無源區 | 右邊 = $\vec{0}$；波速 $1/\sqrt{\mu_0\epsilon_0} = c$ | 沒有位移電流項就推不出來 |

### 法拉第定律副產品

$\partial\vec{B}/\partial t = \vec{0} \iff \nabla\times\vec{E} = \vec{0}$：靜電與靜磁同時存在或同時不存在。

---

## 9. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 電荷守恆定律、電與磁的部分對稱、古典電磁學的特色 | 第 017–018 集（電磁學概論三之二、三之三） |
| 靜電：$\nabla\times\vec{E} = \vec{0}$、$\nabla\cdot\vec{E} = \rho/\epsilon_0$ | 靜電學（第 019 集起） |
| 解的線性疊加 | 庫侖定律的疊加原理、連續電荷分佈的電場積分 |
| 定解唯一 | 靜電學的唯一性定理（Griffiths §3.1.5–3.1.6）、鏡像法 |
| 電磁波方程 | 電磁波（電磁學（二）、Griffiths Ch. 9） |

---

## 附：本集一句話總結

> **四個 Maxwell 方程（源產生場）加 Lorentz 力（場影響源）是古典電磁學的全部基礎；它們是非齊次線性的，解可以疊加、定解唯一（Helmholtz 定理），對兩條運動方程取旋度就推出以光速傳播的電磁波。**

---

## ⚠️ 待確認清單

1. [▶ 01:53](https://youtu.be/sFXavmqShZw?t=113) 四個 Maxwell 方程與 Lorentz 力的板書寫法逐字稿沒唸出；筆記依口頭描述（SI 制、場左源右、Lorentz 力加下標 L）與 Griffiths Eq. (7.41)、(7.43) 寫出。

---

*筆記依據中興大學物理系「電磁學（一）」6-1 錄影逐字稿（whisper large-v3-turbo，52:01）與課本 Griffiths Introduction to Electrodynamics 4th Ed. Advertisement、§7.3.3–7.3.4、§9.2.1 整理。*
