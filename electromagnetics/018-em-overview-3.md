---
course: 電磁學（一）（中興大學物理系）
episode: 18
lecture: 電磁學（一）6-3 電磁學概論（三之三）
date: 2020-10-12（YouTube 上傳日）
video: https://youtu.be/FvwnPzUWK2w
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. Advertisement（pp. xiv–xv）、§1.5.1、§1.5.3（pp. 45–46, 50）、§1.6.1（pp. 52–53）、§7.3.3（p. 338）（PDF pp. 15–16, 64–65, 69, 71–72, 357）
---

# 第 18 集 · 電磁學（一）6-3：電磁學概論（三）——高斯定律是初始條件、古典電磁學的地位、補充 $4\pi\delta^3$ 的推導 [▶ 影片](https://youtu.be/FvwnPzUWK2w)

← 上一集：[017（電磁學概論三之二）](017-electromagnetism-overview-2.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[019（靜電學的理論基礎三之一）](019-electrostatics-foundations-1.md) →

> **課程**：電磁學（一）（Electromagnetism I），國立中興大學物理學系 — 第 18 集
> **講者**：中興大學物理系教授（姓名待確認，見第 001 集待確認清單）
> **來源**：YouTube 錄影逐字稿（50:11，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. Advertisement、§1.5、§1.6.1、§7.3.3
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【Q&A】` 學生主動提問與回答
> - `【課堂討論】` 講者問、學生答
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：「Maxwell 方程」→ Nextwell／NATIO／material function／Metrofunker 方程、「安培定律」→ 安肥定律、「偏微」→ 篇尾／篇围／片围／偏为分、「行為良好、順序可顛倒」→ 行為良好順序編造、「局域電荷守恆」→ 定義性的電荷手動定律、「初始條件」→ 诸诗条件、「磁高斯定律」→ 词高斯净率／词高词净率、「公理、基本公設」→ 公里／基本公社／基本公升、「靜場」→ 進場／近場、「時變場」→ 實變場／石變場、「微分形式」→ 回分形式、「庫侖定律」→ 呼伦静电定律、「磁荷」→ 磁盒、「Ulm」→ 乌姆、「一手打造」→ 调大量、「場論」→ 常論、「質點動力學」→ 止點／直點動力學、「場動力學」→ 敞動力學、「微觀世界」→ 围观世界、「門檻」→ 门盘、「愛因斯坦」→ 安因斯坦／安一山、「相對論」→ 相对队、「一步之遙」→ 一步之要／一步只要／一步只有、「量子物理課」→ 量子部里科、「自旋」→ 次学、「Dirac」→ D-Rock、「薛丁格」→ 薛丁德、「場點、源點」→ 长点、原点（下文依上下文區分「原點」與「源點」）、「直角座標系」→ 取角度標系／执照座标系、「草寫的 $\mathscr{r}$」→ 槽寫的R／曹写的2／潮写的2、「$\mathscr{r}$」→ 2、「新的原點」→ 心的圓點、「平移」→ 評移、「散度」→ 閃度、「趨近」→ 取近、「零正」→ 临正、「$4\pi$」→ 四拍、「發散到無窮大」→ 发现到正无权大、「性質」→ 性体、「實數」→ 正式數、「筆誤」→ 笔物／比误、「習題課」→ 习提克、「教學影片」→ 教训影片、「5-2」→ 5G2、「梯度」→ t度、「糾正」→ 就这样／跟着、「位階」→ 位阶。`14:47–16:17`、`29:18–31:03`、`37:22–38:32`、`43:07–44:24`、`47:38–48:24` 為板書空檔的 whisper 靜音幻覺字幕（「中文字幕志愿者」「笨蛋」「詞曲 李宗盛」等），正文略過。

> 這一集把電磁學概論收尾。先從數學觀點說明：在法拉第定律、修正後的安培定律與局域電荷守恆之下，**高斯定律和磁高斯定律只是兩條運動方程的初始條件**。接著講**古典電磁學的重大特色**：五個方程在古典電磁學中是**公理**（由大量實驗歸納、不能從更高原則推出），對靜場和時變場都成立；而且古典電磁學的「古典」**只是非量子，不是非相對論**——它自動、確切地合乎特殊相對論。老師用一張表說明各門物理理論的地位：古典電磁學離「最正確的理論」只差量子化一步（得到 QED）。最後補充第 014 集的推導：$\nabla\cdot\left(\vec{e}_{\mathscr{r}}/\mathscr{r}^2\right) = 4\pi\delta^3$ 的積分法其實不需要半徑趨近 0，並強調「有 Delta 函數的性質 ≠ 就是 Delta 函數」的邏輯順序；也更正了第 015 集 Helmholtz 定理板書的兩個筆誤。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 高斯定律與磁高斯定律是初始條件](#1-高斯定律與磁高斯定律是初始條件)
  - [1.1 高斯定律](#11-高斯定律)
  - [1.2 磁高斯定律](#12-磁高斯定律)
- [2. 古典電磁學的重大特色](#2-古典電磁學的重大特色)
  - [2.1 五個方程是公理](#21-五個方程是公理)
  - [2.2 對所有情況都成立](#22-對所有情況都成立)
  - [2.3 「古典」只是非量子，不是非相對論](#23-古典只是非量子不是非相對論)
- [3. 古典電磁學在理論物理中的地位](#3-古典電磁學在理論物理中的地位)
- [4. 補充第 014 集：散度等於 4π δ³ 的推導](#4-補充第-014-集散度等於-4π-δ³-的推導)
  - [4.1 那串等式只在特殊情況成立](#41-那串等式只在特殊情況成立)
  - [4.2 用相對位置向量看問題](#42-用相對位置向量看問題)
  - [4.3 積分法：半徑不必趨近 0](#43-積分法半徑不必趨近-0)
  - [4.4 邏輯順序：有這個性質不一定就是 Delta 函數](#44-邏輯順序有這個性質不一定就是-delta-函數)
- [5. 更正第 014–015 集的筆誤與口誤](#5-更正第-014015-集的筆誤與口誤)
- [6. 一頁速查表](#6-一頁速查表)
- [7. 與後續集數的連結](#7-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本（Griffiths 4th Ed.） |
|---|---|---|
| 高斯定律、磁高斯定律是初始條件 | [▶ 00:00](https://youtu.be/FvwnPzUWK2w?t=0) | — |
| 古典電磁學的重大特色：公理、普遍成立、自動合乎相對論 | [▶ 05:17](https://youtu.be/FvwnPzUWK2w?t=317) | Advertisement（p. xiv）、§7.3.3（p. 338） |
| 古典電磁學在理論物理中的地位（表格） | [▶ 14:09](https://youtu.be/FvwnPzUWK2w?t=849) | Advertisement「Four Realms of Mechanics」「Four Kinds of Forces」（pp. xiv–xv） |
| 補充第 014 集：$\nabla\cdot\left(\vec{e}_{\mathscr{r}}/\mathscr{r}^2\right) = 4\pi\delta^3$ | [▶ 28:45](https://youtu.be/FvwnPzUWK2w?t=1725) | §1.5.1、§1.5.3（pp. 45–46, 50） |
| 更正第 015 集 Helmholtz 定理板書 | [▶ 46:36](https://youtu.be/FvwnPzUWK2w?t=2796) | §1.6.1（pp. 52–53） |

---

## 1. 高斯定律與磁高斯定律是初始條件

[▶ 00:00](https://youtu.be/FvwnPzUWK2w?t=0)

第 016 集說過：四個 Maxwell 方程中，(iii) 法拉第定律和 (iv) 修正後的安培定律有對時間的偏微分，本質上是運動方程；另外兩條「從數學觀點看，會變成這兩個運動方程的初始條件」。現在來看為什麼。先暫時忘掉物理，純從數學看。

### 1.1 高斯定律

[▶ 00:30](https://youtu.be/FvwnPzUWK2w?t=30)

考慮 $\nabla\cdot\vec{E} - \dfrac{\rho}{\epsilon_0}$ 對時間的一次偏微分。場行為良好，偏微順序可以交換：

$$
\frac{\partial}{\partial t}\left(\nabla\cdot\vec{E} - \frac{\rho}{\epsilon_0}\right) = \nabla\cdot\frac{\partial\vec{E}}{\partial t} - \frac{1}{\epsilon_0}\frac{\partial\rho}{\partial t}
$$

1. 代入 (iv) 修正後的安培定律（運動方程）：$\dfrac{\partial\vec{E}}{\partial t} = \dfrac{1}{\mu_0\epsilon_0}\nabla\times\vec{B} - \dfrac{1}{\epsilon_0}\vec{J}$（[▶ 01:00](https://youtu.be/FvwnPzUWK2w?t=60)）。
2. 取散度：第一項 $\nabla\cdot\left(\nabla\times\vec{B}\right) = 0$（恆等式 (4)）；$\mu_0$ 消掉，剩 $-\dfrac{1}{\epsilon_0}\nabla\cdot\vec{J}$。
3. 合起來是 $-\dfrac{1}{\epsilon_0}\left(\nabla\cdot\vec{J} + \dfrac{\partial\rho}{\partial t}\right)$，括號裡正是第 017 集剛推導出的**局域電荷守恆定律**，等於 0。

$$
\frac{\partial}{\partial t}\left(\nabla\cdot\vec{E} - \frac{\rho}{\epsilon_0}\right) = 0
$$

**解讀**（[▶ 01:32](https://youtu.be/FvwnPzUWK2w?t=92)）：

- $\nabla\cdot\vec{E}$ 和 $\rho$ 一般都是 $\vec{r}$、$t$ 的函數，所以 $f\left(\vec{r}, t\right) \equiv \nabla\cdot\vec{E} - \rho/\epsilon_0$ 本來也是。
- 但它對 $t$ 的偏微分是 0，所以它**只是 $\vec{r}$ 的函數**：空間分佈不隨時間改變，永遠等於 $t = 0$ 的初始值（[▶ 02:03](https://youtu.be/FvwnPzUWK2w?t=123)）。
- 初始值是多少？高斯定律本身告訴我們：$t = 0$ 時 $f = 0$（[▶ 02:33](https://youtu.be/FvwnPzUWK2w?t=153)）。

所以從數學觀點，**高斯定律提供的是一個初始條件**：只要 $t = 0$ 時成立，(iv) 和電荷守恆會保證它以後永遠成立。

### 1.2 磁高斯定律

[▶ 03:09](https://youtu.be/FvwnPzUWK2w?t=189)

同樣考慮 $\nabla\cdot\vec{B}$，一般是 $\vec{r}$、$t$ 的函數。

> 以下**不是逐字稿內容**，是依老師的思路補完的一步（逐字稿只說「我證明出來的這個是 0」）：
> $$
> \frac{\partial}{\partial t}\left(\nabla\cdot\vec{B}\right) = \nabla\cdot\frac{\partial\vec{B}}{\partial t} = \nabla\cdot\left(-\nabla\times\vec{E}\right) = 0
> $$
> 用到 (iii) 法拉第定律與恆等式 (4)。

所以 $g\left(\vec{r}, t\right) \equiv \nabla\cdot\vec{B}$ 不是 $t$ 的函數，空間分佈不隨時間改變，等於 $t = 0$ 的初始值（[▶ 04:12](https://youtu.be/FvwnPzUWK2w?t=252)）。磁高斯定律本身告訴我們初始值是 0（[▶ 04:45](https://youtu.be/FvwnPzUWK2w?t=285)）。所以**磁高斯定律也是一種初始條件**。

---

## 2. 古典電磁學的重大特色

[▶ 05:17](https://youtu.be/FvwnPzUWK2w?t=317)

古典電磁學是古典物理的一個分支，是在**古典物理範圍內**成立的一門物理學。

### 2.1 五個方程是公理

[▶ 05:49](https://youtu.be/FvwnPzUWK2w?t=349)

> 在古典物理範圍內，四個 Maxwell 方程在古典電磁學中的地位是**公理**。

- **公理**是什麼？講難聽一點就是**假設**。但不是亂假設，而是由很多很多實驗數據歸納總結出來的定律（[▶ 06:23](https://youtu.be/FvwnPzUWK2w?t=383)）。
- 意思是：在古典電磁學範圍內，它們**沒辦法從一個更高的原則推導出來**。只能先接受它們，然後從它們出發，推導出古典物理範圍內所有的電磁現象（[▶ 06:54](https://youtu.be/FvwnPzUWK2w?t=414)）。
- **Lorentz 力方程也一樣**：由大量實驗數據歸納出的經驗定律，也是公理，不能從更高原則推出（[▶ 07:26](https://youtu.be/FvwnPzUWK2w?t=446)、[▶ 07:56](https://youtu.be/FvwnPzUWK2w?t=476)）。

這五個方程作為古典電磁學的理論基礎，位階最高，是**基本公設**。【口頭】「你如果不接受它們，意思就是說我不接受古典電磁學，那拉倒了。要拉倒就拉倒。但是如果你要接受古典電磁學，你別無選擇，必須接受它們。」（[▶ 08:27](https://youtu.be/FvwnPzUWK2w?t=507)）

所以老師寫 Maxwell 方程時，特別把括號裡的 $\left(\vec{r}, t\right)$ 統統顯性寫出來。

### 2.2 對所有情況都成立

[▶ 08:59](https://youtu.be/FvwnPzUWK2w?t=539)

四個 Maxwell 方程在古典電磁學範圍內**任意情況下都成立**，不管是靜場還是時變場。

- 大一普物第一次學高斯定律（微分或積分形式），通常是在講靜電學的時候。老師不希望那樣的講解給大家一個錯誤印象，以為高斯定律只適用於靜電（[▶ 09:29](https://youtu.be/FvwnPzUWK2w?t=569)）。
- **庫侖定律只適用於靜電**，但**高斯定律適用於所有情況**，包括時變場。
- 磁高斯定律：到目前為止自然界找不到磁荷，所以磁場不管靜態或時變，散度一律是 0（[▶ 09:59](https://youtu.be/FvwnPzUWK2w?t=599)）。
- 法拉第定律、修正後的安培定律當然也適用於包括時變場在內的所有情況。

但的確是**在古典物理範圍內**才對；超出古典物理範圍，古典電磁學的理論基礎要被修正（[▶ 10:31](https://youtu.be/FvwnPzUWK2w?t=631)）。

【課本補充】Griffiths §7.3.3（p. 338）稱 Maxwell 方程加上力的定律（Eq. (7.41)）「概括了古典電動力學的全部理論內容」。

### 2.3 「古典」只是非量子，不是非相對論

[▶ 10:31](https://youtu.be/FvwnPzUWK2w?t=631)

一般講「古典」，是和「近代物理」的「近代」相對。近代物理有兩大支柱：**量子物理**和**相對論**。

【口頭】順便講愛因斯坦（[▶ 11:02](https://youtu.be/FvwnPzUWK2w?t=662)）：相對論的部分幾乎是他一個人打造的。老師說他西元 1879 年生於德國慕尼黑附近的小鎮 Ulm，母語是德語，一開始是德國籍，後來才變美國籍。他姓 Einstein、名 Albert；Einstein 是德文，Ein 是「一」，Stein 是「石頭」（相當於英文 stone），所以 Einstein 就是「一塊石頭」（[▶ 11:32](https://youtu.be/FvwnPzUWK2w?t=692)、[▶ 12:03](https://youtu.be/FvwnPzUWK2w?t=723)）。

照道理，古典物理的「古典」應該**既是非量子、又是非相對論**（[▶ 12:33](https://youtu.be/FvwnPzUWK2w?t=753)）。但古典電磁學的「古典」非常特別：

> **古典電磁學的「古典」僅僅只是非量子，不是非相對論。**（[▶ 13:07](https://youtu.be/FvwnPzUWK2w?t=787)）
> 四個 Maxwell 方程加上 Lorentz 力方程，**自動合乎愛因斯坦的特殊相對論**——不是近似地合乎，而是確切、毫不含糊地合乎。

這可以證明，老師會在特殊相對論的課裡證明，電磁學課講不到那麼後面（[▶ 13:39](https://youtu.be/FvwnPzUWK2w?t=819)）。這和古典力學、古典流體力學等的「古典」不一樣。

【課本補充】Griffiths Advertisement（p. xiv）也說：電動力學能以獨特的簡潔延伸到其他三個領域，而且「在大多數方面自動與特殊相對論相容」，歷史上正是它促成了相對論。

---

## 3. 古典電磁學在理論物理中的地位

[▶ 14:09](https://youtu.be/FvwnPzUWK2w?t=849)

老師用一張表說明各門物理（理論力學的古典力學、本課的古典電磁學、大三的量子力學⋯⋯）在整個理論物理中的地位（[▶ 16:47](https://youtu.be/FvwnPzUWK2w?t=1007)）。

`⚠️ 待確認`：逐字稿沒唸出表格的確切排版。下表依老師口述的三個「門檻」整理。

**三個門檻**（[▶ 19:21](https://youtu.be/FvwnPzUWK2w?t=1161)、[▶ 19:55](https://youtu.be/FvwnPzUWK2w?t=1195)）：

1. 非相對論 → 相對論
2. 非量子 → 量子
3. 質點動力學 → 場動力學

**最正確的理論**（到西元 2020 年為止）三個門檻都要跨過（[▶ 17:18](https://youtu.be/FvwnPzUWK2w?t=1038)、[▶ 17:48](https://youtu.be/FvwnPzUWK2w?t=1068)）：

- 要**量子化**：要能描述微觀世界，微觀世界中量子效應不能忽略。
- 要**合乎特殊相對論**：微觀世界中粒子速度可能接近光速，需要相對論修正。
- 要是**場動力學**而不是質點動力學（由於某些原因）。

| 理論 | 相對論？ | 量子？ | 場？ | 離最正確的理論 |
|---|---|---|---|---|
| 古典力學（牛頓第二定律） | ✗ | ✗ | ✗（質點） | 三道門檻，很遙遠（[▶ 19:21](https://youtu.be/FvwnPzUWK2w?t=1161)） |
| 相對論力學（理論力學課本最後一章）（[▶ 18:50](https://youtu.be/FvwnPzUWK2w?t=1130)） | ✓ | ✗ | ✗ | 兩道 |
| 非相對論量子力學（薛丁格方程）（[▶ 25:37](https://youtu.be/FvwnPzUWK2w?t=1537)） | ✗ | ✓ | ✗ | 兩道 |
| 相對論量子力學（Dirac 方程）（[▶ 26:37](https://youtu.be/FvwnPzUWK2w?t=1597)） | ✓ | ✓ | ✗ | 一道 |
| **古典電磁學** | ✓（自動合乎） | ✗ | ✓ | **一道：量子化**（[▶ 20:28](https://youtu.be/FvwnPzUWK2w?t=1228)） |
| 廣義相對論（[▶ 23:02](https://youtu.be/FvwnPzUWK2w?t=1382)） | ✓ | ✗ | ✓ | 一道：量子化，至今沒做出來 |
| QED、QCD、電弱理論 | ✓ | ✓ | ✓ | 0：目前最正確的理論 |

**各理論的說明**：

- **古典電磁學**：一出現就已經是場動力學，又自動合乎特殊相對論，先天上跨過兩道門檻，只差量子化（[▶ 20:28](https://youtu.be/FvwnPzUWK2w?t=1228)）。把電場和磁場量子化做起來不簡單，牽涉到規範選取的問題，但經過一番曲折做出來了，得到**量子電動力學（Quantum Electrodynamics, QED）**（[▶ 20:58](https://youtu.be/FvwnPzUWK2w?t=1258)）。
- 描述**強作用力**的最正確理論：**量子色動力學（Quantum Chromodynamics, QCD）**（[▶ 21:30](https://youtu.be/FvwnPzUWK2w?t=1290)）。
- 物理學家用最正確的理論架構描述**弱作用力**時，發現可以順便把電磁作用力包含進來，這個理論把 QED 也吃進來了，叫**電弱理論（Electroweak Theory）**，1979 年得諾貝爾物理獎（[▶ 22:00](https://youtu.be/FvwnPzUWK2w?t=1320)、[▶ 22:31](https://youtu.be/FvwnPzUWK2w?t=1351)）。
- **廣義相對論**：首先是一個場論，自動合乎特殊相對論（廢話，是愛因斯坦本人在提出特殊相對論 11 年後做的），是描述**萬有引力場**的理論（[▶ 23:35](https://youtu.be/FvwnPzUWK2w?t=1415)）。【口頭】「如果你們肯深思熟慮，高中一看到牛頓萬有引力定律的公式，就知道這個定律有問題，要被修正。」它也只差量子化，但萬有引力場的量子化很難，到今天還沒做出來（[▶ 24:07](https://youtu.be/FvwnPzUWK2w?t=1447)、[▶ 24:37](https://youtu.be/FvwnPzUWK2w?t=1477)）。「對理論物理有興趣的話，這個東西還可以繼續做，諾貝爾物理獎等著各位。」
- **相對論力學**：學了特殊相對論就知道怎麼修正牛頓第二定律，沒有問題（[▶ 25:07](https://youtu.be/FvwnPzUWK2w?t=1507)）。
- **量子力學**分兩種（[▶ 25:07](https://youtu.be/FvwnPzUWK2w?t=1507)）：運動方程是**薛丁格方程**的是非相對論性量子力學，離最正確的理論還差兩步，不如電磁學（[▶ 26:07](https://youtu.be/FvwnPzUWK2w?t=1567)）。英國理論物理學家 Dirac 寫下描述自旋 1/2 費米子、合乎特殊相對論的量子力學，方程叫 **Dirac 方程**，只差一步（[▶ 26:37](https://youtu.be/FvwnPzUWK2w?t=1597)）。要分清楚講「薛丁格方程」和講「Dirac 方程」各是什麼意思（[▶ 27:08](https://youtu.be/FvwnPzUWK2w?t=1628)）。

**「到目前為止」**（[▶ 27:41](https://youtu.be/FvwnPzUWK2w?t=1661)）：老師講話很小心。這張表是到目前為止的理論物理結構；500 年、1000 年、5000 年後應該不會是這樣。人類的好奇心無止境，雖然目前物理學的進展好像遇到高原期，但物理學應該還會不斷進步（[▶ 28:12](https://youtu.be/FvwnPzUWK2w?t=1692)）。

【課本補充】Griffiths Advertisement（pp. xiv–xv）的「Four Realms of Mechanics」用 2×2 表格（古典力學／量子力學／特殊相對論／量子場論）講類似的分類；「Four Kinds of Forces」列出強、電磁、弱、重力四種基本力，並提到重力有古典（牛頓）與相對論（廣義相對論）理論，但還沒有令人滿意的量子理論。

---

## 4. 補充第 014 集：散度等於 4π δ³ 的推導

[▶ 28:45](https://youtu.be/FvwnPzUWK2w?t=1725)

上週（第 [014](014-three-dimensional-delta-function.md) 集，5-2 後段）證明

$$
\nabla\cdot\left(\frac{\vec{e}_{\mathscr{r}}}{\mathscr{r}^2}\right) = 4\pi\,\delta^3\left(\vec{r} - \vec{r}\,'\right)
$$

時間不夠，講得有點簡略，今天再複習一下（[▶ 29:18](https://youtu.be/FvwnPzUWK2w?t=1758)）。$\vec{r}\,'$ 是源點，$\vec{r}$ 是場點，$\vec{\mathscr{r}} = \vec{r} - \vec{r}\,'$ 是相對位置向量（[▶ 31:03](https://youtu.be/FvwnPzUWK2w?t=1863)）。

### 4.1 那串等式只在特殊情況成立

[▶ 31:36](https://youtu.be/FvwnPzUWK2w?t=1896)

被取散度的向量場有一個重大特色：$\vec{r}$ 和 $\vec{r}\,'$ **永遠以相減的形式一起出現**。在直角座標中，散度是 $x$ 分量對 $x$ 偏微 + $y$ 分量對 $y$ 偏微 + $z$ 分量對 $z$ 偏微；而各分量裡的 $x, y, z$ 和 $x', y', z'$ 都以 $x - x'$、$y - y'$、$z - z'$ 的形式出現，所以有第 014 集那一串等式（[▶ 32:08](https://youtu.be/FvwnPzUWK2w?t=1928)）。

【Q&A】又有學生在習題課問到為什麼會有這些等式（[▶ 32:39](https://youtu.be/FvwnPzUWK2w?t=1959)）。老師強調：**這些等式不是一般情況下都成立**，只在「被取散度的東西裡 $\vec{r}$ 與 $\vec{r}\,'$ 總是以相減形式一起出現」這個特殊情況才成立。

### 4.2 用相對位置向量看問題

[▶ 33:12](https://youtu.be/FvwnPzUWK2w?t=1992)

上週可能過分強調 $\nabla = -\nabla'$ 那個等式，有點忽略了另一個等式（[▶ 33:43](https://youtu.be/FvwnPzUWK2w?t=2023)）：

- 圖中 $x - x'$、$y - y'$、$z - z'$ 正是**草寫 $\vec{\mathscr{r}}$ 的 $x$、$y$、$z$ 分量**。
- 所以對 $x, y, z$ 偏微，也等於對 $\vec{\mathscr{r}}$ 的三個分量偏微：$\nabla$ 可以看成對 $\mathscr{r}_x, \mathscr{r}_y, \mathscr{r}_z$ 取偏微分（[▶ 35:51](https://youtu.be/FvwnPzUWK2w?t=2151)）。

$$
\nabla\cdot\left(\frac{\vec{e}_{\mathscr{r}}}{\mathscr{r}^2}\right) = -\nabla'\cdot\left(\frac{\vec{e}_{\mathscr{r}}}{\mathscr{r}^2}\right) = \nabla_{\mathscr{r}}\cdot\left(\frac{\vec{e}_{\mathscr{r}}}{\mathscr{r}^2}\right)
$$

（$\nabla_{\mathscr{r}}$ 是本筆記的記號，表示對 $\vec{\mathscr{r}}$ 的分量偏微。）

**用 $\vec{\mathscr{r}}$ 看問題，數學上等價於上次把原點平移到 $\vec{r}\,'$**（[▶ 34:15](https://youtu.be/FvwnPzUWK2w?t=2055)）：平移後，$\vec{\mathscr{r}}$ 就相當於新座標系中的 $\vec{r}$。上次平移後把 $\vec{\mathscr{r}}$ 改寫成 $\vec{r}$，老師擔心引起誤會，**這次規規矩矩不改符號，繼續用草寫的 $\mathscr{r}$**（[▶ 34:47](https://youtu.be/FvwnPzUWK2w?t=2087)）。

接著改用以 $\vec{r}\,'$ 為原點（紅色座標系）的球座標（[▶ 35:19](https://youtu.be/FvwnPzUWK2w?t=2119)）。向量場在這個座標系中只有 $\mathscr{r}$ 分量 $1/\mathscr{r}^2$，所以

$$
\nabla\cdot\left(\frac{\vec{e}_{\mathscr{r}}}{\mathscr{r}^2}\right) = \frac{1}{\mathscr{r}^2}\frac{\partial}{\partial\mathscr{r}}\left(\mathscr{r}^2\cdot\frac{1}{\mathscr{r}^2}\right) = 0
$$

（[▶ 36:21](https://youtu.be/FvwnPzUWK2w?t=2181)）。但球座標散度公式先天上 $\mathscr{r}^2$ 在分母，$\theta$、$\phi$ 偏微前面也有 $\mathscr{r}$ 在分母，所以**只能用在 $\vec{\mathscr{r}} \neq \vec{0}$**（[▶ 36:51](https://youtu.be/FvwnPzUWK2w?t=2211)）。$\vec{\mathscr{r}} = \vec{0}$ 那一點要用積分法另外算。

### 4.3 積分法：半徑不必趨近 0

[▶ 39:04](https://youtu.be/FvwnPzUWK2w?t=2344)

現在已知散度在 $\mathscr{r} \neq 0$ 處通通是 0，只差 $\mathscr{r} = 0$ 那一點。用積分法：對以新原點（$\mathscr{r} = 0$）為中心、半徑 $R > 0$ 的正圓球區域 $\Omega_R$ 做體積分。

> **修正上次的講法**（[▶ 39:35](https://youtu.be/FvwnPzUWK2w?t=2375)）：上次以 $\varepsilon$ 為半徑再讓 $\varepsilon\to 0^+$，**其實不必**。隨便一個 $R > 0$ 都可以，不用趨近 0。

**左邊（體積分）**（[▶ 40:07](https://youtu.be/FvwnPzUWK2w?t=2407)）：散度在非原點處通通是 0，所以積分範圍內只有 $\mathscr{r} = 0$ 那一點有貢獻。積分值 = 那一點的體積 × 散度在那一點的值（[▶ 40:37](https://youtu.be/FvwnPzUWK2w?t=2437)）：

$$
\int_{\Omega_R}\nabla\cdot\left(\frac{\vec{e}_{\mathscr{r}}}{\mathscr{r}^2}\right)d^3\mathscr{r} = \left(0^+\right)^3\times\left[\nabla\cdot\left(\frac{\vec{e}_{\mathscr{r}}}{\mathscr{r}^2}\right)\right]_{\mathscr{r} = 0}
$$

**右邊（散度定理）**（[▶ 41:07](https://youtu.be/FvwnPzUWK2w?t=2467)）：變成球面 $S_R$ 上的面積分。在球面上 $\mathscr{r} = R$ 是常數，$d\vec{A} = R^2\sin\theta\,d\theta\,d\phi\,\vec{e}_{\mathscr{r}}$，$R^2$ 和 $1/R^2$ 消掉（所以不需要 $R\to 0^+$），$\vec{e}_{\mathscr{r}}\cdot\vec{e}_{\mathscr{r}} = 1$，積分得 $4\pi$（[▶ 42:07](https://youtu.be/FvwnPzUWK2w?t=2527)）：

$$
\oint_{S_R}\frac{\vec{e}_{\mathscr{r}}}{\mathscr{r}^2}\cdot d\vec{A} = \int_0^{2\pi}\!\!\int_0^{\pi}\frac{1}{R^2}R^2\sin\theta\,d\theta\,d\phi = 4\pi
$$

**比較**（[▶ 42:37](https://youtu.be/FvwnPzUWK2w?t=2557)）：$\left(0^+\right)^3\times\left(\text{原點的散度}\right) = 4\pi$，一個有限的正數。

- 原點的散度不可能是 0：$0\times\left(0^+\right)^3 = 0$。
- 也不可能是有限正數：有限正數 $\times\left(0^+\right)^3 = 0$。
- 只有**發散到正無窮大**的東西乘上 $\left(0^+\right)^3$ 才可能是正數。

所以：$\nabla\cdot\left(\vec{e}_{\mathscr{r}}/\mathscr{r}^2\right)$ 在 $\vec{r} \neq \vec{r}\,'$ 處為 0，在 $\vec{r} = \vec{r}\,'$ 處發散到 $+\infty$（[▶ 44:24](https://youtu.be/FvwnPzUWK2w?t=2664)）。什麼樣的函數有這種性質？一定是 Delta 函數，前面再乘一個不等於 0 的正數。

### 4.4 邏輯順序：有這個性質不一定就是 Delta 函數

[▶ 44:24](https://youtu.be/FvwnPzUWK2w?t=2664)

> **注意邏輯順序**（[▶ 44:56](https://youtu.be/FvwnPzUWK2w?t=2696)）
> - **若**函數是 $\delta^3\left(\vec{r} - \vec{r}\,'\right)$，**則**它在 $\vec{r} \neq \vec{r}\,'$ 處為 0、在 $\vec{r} = \vec{r}\,'$ 處發散到無窮大。✓
> - **反過來**，若一個函數有這個性質，它一定是 $\delta^3\left(\vec{r} - \vec{r}\,'\right)$ 嗎？**小心！**

$2\delta^3$、$3\delta^3$、$\frac{1}{2}\delta^3$、甚至 $10^{-100}\delta^3$ 都有這個性質（[▶ 45:36](https://youtu.be/FvwnPzUWK2w?t=2736)）。所以知道一個函數有這個性質，不要立刻下結論說它等於 Delta 函數，前面可能乘了一個不等於 1 的正實數 $c$（[▶ 46:06](https://youtu.be/FvwnPzUWK2w?t=2766)）：

$$
\nabla\cdot\left(\frac{\vec{e}_{\mathscr{r}}}{\mathscr{r}^2}\right) = c\,\delta^3\left(\vec{r} - \vec{r}\,'\right),\qquad c > 0
$$

$c$ 到底是多少？只能用剛才的散度定理積分法判斷（[▶ 46:36](https://youtu.be/FvwnPzUWK2w?t=2796)）：兩邊對 $\Omega_R$ 積分，左邊 $4\pi$，右邊 $c\int_{\Omega_R}\delta^3 d^3\mathscr{r} = c$，所以 $c = 4\pi$，不等於 1。這樣才得到結論。

---

## 5. 更正第 014–015 集的筆誤與口誤

[▶ 46:36](https://youtu.be/FvwnPzUWK2w?t=2796)

**Helmholtz 定理板書的筆誤**（[▶ 47:06](https://youtu.be/FvwnPzUWK2w?t=2826)）：上週講 Helmholtz 定理時（老師先說是電磁學一 5-3 前 7 分鐘，後又說 5-2 前 7 分鐘；Helmholtz 定理在第 [015](015-helmholtz-theorem.md) 集，即 5-3），黑板上寫下的一個等式有筆誤。

【課堂討論】老師要學生找出筆誤在哪裡（[▶ 48:24](https://youtu.be/FvwnPzUWK2w?t=2904)），學生答出：

1. **$C$ 上面少了箭頭**：$\vec{C}$ 是 $\vec{F}$ 的旋度，是**向量場**，應該有箭頭（[▶ 48:56](https://youtu.be/FvwnPzUWK2w?t=2936)）。
2. **積分變數少了一撇**：應該是對 $\vec{r}\,'$ 積分，不是對 $\vec{r}$ 積分（[▶ 49:26](https://youtu.be/FvwnPzUWK2w?t=2966)）。「不要小看那一撇，有的時候那一撇很重要。」

`⚠️ 待確認`：逐字稿沒唸出有筆誤的是哪一個等式；依第 015 集內容，應是 Helmholtz 定理中向量勢 $\vec{A}\left(\vec{r}\right) = \dfrac{1}{4\pi}\displaystyle\int\dfrac{\vec{C}\left(\vec{r}\,'\right)}{\mathscr{r}}d^3 r'$ 這類含 $\vec{C}$ 對 $\vec{r}\,'$ 積分的式子。

**口誤**（[▶ 49:26](https://youtu.be/FvwnPzUWK2w?t=2966)）：老師在 5-2（第 014 集）講課時，把「純量場的**梯度**」說成「純量場的**散度**」，還講了兩次，沒有人指正（[▶ 49:57](https://youtu.be/FvwnPzUWK2w?t=2997)）。（純量場沒有散度，見第 010 集 §4.2。）

【口頭】「不好意思，超過五分鐘，今天講到這。」

---

## 6. 一頁速查表

### 高斯定律、磁高斯定律是初始條件

| 量 | 對 $t$ 偏微 | 用到 | 結論 |
|---|---|---|---|
| $f = \nabla\cdot\vec{E} - \rho/\epsilon_0$ | $-\frac{1}{\epsilon_0}\left(\nabla\cdot\vec{J} + \partial_t\rho\right) = 0$ | (iv) 安培定律、恆等式 (4)、局域電荷守恆 | $f$ 不隨時間變；$t = 0$ 為 0 ⇒ 永遠為 0 |
| $g = \nabla\cdot\vec{B}$ | $\nabla\cdot\left(-\nabla\times\vec{E}\right) = 0$ | (iii) 法拉第定律、恆等式 (4) | $g$ 不隨時間變；$t = 0$ 為 0 ⇒ 永遠為 0 |

### 古典電磁學的特色

| 特色 | 內容 |
|---|---|
| 公理 | Maxwell 四式 + Lorentz 力：實驗歸納、不能從更高原則推出、位階最高 |
| 普遍成立 | 靜場、時變場都成立（高斯定律 ≠ 庫侖定律：後者只限靜電）；限古典物理範圍 |
| 「古典」 | 只是非量子；自動、確切地合乎特殊相對論 |
| 地位 | 已是場論 + 相對論 → 只差量子化 → QED |

### $4\pi\delta^3$ 推導要點

| 步驟 | 關鍵 |
|---|---|
| 等式成立條件 | 只在 $\vec{r}$、$\vec{r}\,'$ 以相減形式出現時：$\nabla = -\nabla' = \nabla_{\mathscr{r}}$ |
| $\vec{\mathscr{r}} \neq \vec{0}$ | 球座標散度 = 0 |
| 積分法 | 任意半徑 $R > 0$（不必 $\to 0$）：左 $= \left(0^+\right)^3\times$ 原點值，右 $= 4\pi$ ⇒ 原點值發散 |
| 邏輯 | 有「0 / 發散」性質 ⇒ $c\,\delta^3$，不是直接 $\delta^3$；積分定出 $c = 4\pi$ |

---

## 7. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 高斯定律對所有情況成立；庫侖定律只限靜電 | 靜電學的理論基礎（第 019 集起） |
| $\nabla\cdot\left(\vec{e}_{\mathscr{r}}/\mathscr{r}^2\right) = 4\pi\delta^3$、$\nabla = -\nabla'$ 只在相減形式下成立 | 由庫侖定律推導高斯定律微分形式（第 019–021 集） |
| 古典電磁學自動合乎特殊相對論 | 電磁學（二）／特殊相對論課（Griffiths Ch. 12） |

---

## 附：本集一句話總結

> **高斯定律和磁高斯定律只是兩條運動方程的初始條件；五個方程是古典電磁學的公理，對所有情況成立，而且自動合乎相對論、只差量子化一步就是 QED；$\nabla\cdot\left(\vec{e}_{\mathscr{r}}/\mathscr{r}^2\right)$ 的積分法不必讓半徑趨近 0，而且要靠積分才能定出 Delta 函數前面的 $4\pi$。**

---

## ⚠️ 待確認清單

1. [▶ 14:09](https://youtu.be/FvwnPzUWK2w?t=849)–[▶ 27:08](https://youtu.be/FvwnPzUWK2w?t=1628) 理論物理地位表格的確切排版逐字稿沒唸出；筆記依口述的三個門檻整理成表。
2. [▶ 47:06](https://youtu.be/FvwnPzUWK2w?t=2826) 第 015 集 Helmholtz 定理板書有筆誤的是哪一個等式，逐字稿沒唸出；筆記推定為含 $\vec{C}\left(\vec{r}\,'\right)$ 對 $\vec{r}\,'$ 積分的向量勢式子。

---

*筆記依據中興大學物理系「電磁學（一）」6-3 錄影逐字稿（whisper large-v3-turbo，50:11）與課本 Griffiths Introduction to Electrodynamics 4th Ed. Advertisement、§1.5.1、§1.5.3、§1.6.1、§7.3.3 整理。*
