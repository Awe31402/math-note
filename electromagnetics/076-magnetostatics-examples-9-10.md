---
course: 電磁學（二）（中興大學物理系）
episode: 76
lecture: 電磁學（二）9-3 靜磁學的例題九十
date: 2021-04-30（YouTube 上傳日）
video: https://youtu.be/LKhikjXRSWM
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §5.3.3 Example 5.10（pp. 238–239，Eq. 5.60）、§5.4.1 Example 5.12（pp. 247–248，Eqs. 5.71–5.73）（PDF pp. 257–258, 266–267）
---

# 第 76 集 · 電磁學（二）9-3：靜磁學的例題九十——甜甜圈螺線管（左右配對、B 只有 φ 分量、五個安培迴路）、無限長螺線管的磁向量位（數學形式的對照）[▶ 影片](https://youtu.be/LKhikjXRSWM)

← 上一集：[075（靜磁學的例題八九）](075-magnetostatics-examples-8-9.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[077（靜磁學的例題十一）](077-magnetostatics-example-11.md) →

> **課程**：電磁學（二）（Electromagnetism II），國立中興大學物理學系 — 第 76 集
> **講者**：中興大學物理系教授（依第 52 集 `28:20` 與第 65 集 `55:00` 字幕推定為林立教授，待確認，見第 1 集）
> **來源**：YouTube 錄影逐字稿（59:53，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §5.3–5.4（SI 單位制）
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【Q&A】` 學生主動提問與回答
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：「例題九」→ 立體9、「例題十、十一」→ 立题10、立题11、「匆促」→ 衝促、「$\vec{r} - \vec{r}\,'$」→ R间R'、「源點」→ 远点／圆点／原点、「$\phi$」→ V／C／非／费（「$\phi$ 方向」→ V方向／C方向；「$B_\phi$」→ 比非／比费／比C／比V）、「徑向」→ 近向、「俯看圖」→ 腐看图／鸟看图、「$\vec{e}_s$」→ ES、「$xz$ 平面」→ VX平面、「$\vec{r}\,'_{\text{右}}$」→ R'6、「甜甜圈螺線管」→ 全田圈螺线管／田田圈螺线管、「靜磁場」→ 净磁场／进磁场／禁词场、「畢奧—沙伐定律」→ BioSava／Biosava、「場點」→ 长点／场面、「存活」→ 重夺／存过、「選取」→ 选举、「中心 $z$ 軸」→ 圆锡Z轴、「圓柱座標系」→ 极座／三维元柱做标系、「講錯」→ 讲分头、「散度公式」→ 散度共识、「靜磁學」→ 进词学／禁词学、「選成」→ 选程式、「整號右邊」→ 整号右边（等號右邊）、「代數和」→ 代数核、「通有」→ 通游、「磁向量位」→ 磁像量式／雌相量式／词相量实／词向量式／词向亮出、「無限長」→ 无线长／無線上、「習題」→ 写题、「螺線管」→ 螺线观、「插掉」（不明，略）、「抱歉，忙中有錯」→ 盲中有錯、「環場積分」→ 还场机基础／还场机、「說得太對了」→ 講得太罪了、「期中考」→ 其中考、「連續」→ 连日、「小抄」→ 小超。`06:02–08:32`、`12:21`、`14:50–16:20`、`32:17–36:02`、`38:35–40:25` 前後為擦黑板、下課空檔的 whisper 靜音幻覺字幕，正文略過。

> **例題九**（Griffiths Ex. 5.10）接續第 075 集：甜甜圈（環形）螺線管。開頭先修正上節課末尾：左、右源點的差別在 **$y$ 分量**，不是 $x$ 分量（學生下課指出）。接著把畢奧—沙伐定律裡相對 $xz$ 平面左右對稱的源點兩兩配對：$d\vec{r}\,'$ 只有 $s$、$z$ 分量（沒有切線分量），而左右兩點的 $\vec{e}_{s'}$ 在 $y$ 分量差一個負號，外積相加後 $x$、$z$ 分量抵消，只有 $y$ 分量存活。老師一度說 $B_y$ 是常數，後來更正（學生指出漏了 $\cos\phi'$）：它是 $x$、$z$ 的函數。因為這是「先選場點、再選 $x$ 軸讓場點落在 $xz$ 平面」的特殊座標下的結論，換到任何場點都一樣，所以 $\vec{B} = B_\phi\left(s, z\right)\vec{e}_\phi$，散度為零——散度資訊到手。再用五個圓形安培迴路：甜甜圈上方、下方、中間的洞、整個包在外面（每一圈電流正反各穿過一次，代數和為零）的 $B = 0$；在線圈裡面的 $\vec{B} = \frac{\mu_0 NI}{2\pi s}\vec{e}_\phi$。**例題十**（Griffiths Ex. 5.12）：無限長理想螺線管的**磁向量位**。$\vec{A} = \frac{\mu_0}{4\pi}\int\frac{\vec{J}}{\mathscr{r}}$ 不適用（電流延伸到無窮遠）；可以用湊的，但課本的巧妙方法是**數學形式的對照**：要求 $\nabla\cdot\vec{A} = 0$，則 $\left(\nabla\times\vec{A} = \vec{B},\ \nabla\cdot\vec{A} = 0\right)$ 與 $\left(\nabla\times\vec{B} = \mu_0\vec{J},\ \nabla\cdot\vec{B} = 0\right)$ 形式一模一樣。虛擬一根半徑 $a$、均勻體電流的粗導線，用安培定律解出它的 $\vec{B}$，再對照回來：$\vec{A}_{\text{內}} = \frac{\mu_0 nI}{2}s\,\vec{e}_\phi$、$\vec{A}_{\text{外}} = \frac{\mu_0 nIa^2}{2s}\vec{e}_\phi$。過程中老師當場更正兩次（內部的 $s$ 次方、方向是 $\vec{e}_\phi$ 不是 $\vec{e}_z$）。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 例題九：甜甜圈螺線管](#1-例題九甜甜圈螺線管)
  - [1.1 修正：左右源點差在 y 分量](#11-修正左右源點差在-y-分量)
  - [1.2 左右配對：只有 y 分量存活](#12-左右配對只有-y-分量存活)
  - [1.3 推廣：B 只有 φ 分量](#13-推廣b-只有-φ-分量)
  - [1.4 五個安培迴路](#14-五個安培迴路)
- [2. 例題十：無限長螺線管的磁向量位](#2-例題十無限長螺線管的磁向量位)
  - [2.1 為什麼不能直接用積分式；可以用湊的](#21-為什麼不能直接用積分式可以用湊的)
  - [2.2 數學形式的對照](#22-數學形式的對照)
  - [2.3 解虛擬問題、對照回來](#23-解虛擬問題對照回來)
- [3. 一頁速查表](#3-一頁速查表)
- [4. 與後續集數的連結](#4-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本（Griffiths 4th Ed.） |
|---|---|---|
| 例題九：修正與左右配對 | [▶ 00:00](https://youtu.be/LKhikjXRSWM?t=0) | Ex. 5.10（pp. 238–239） |
| 例題九：$B_\phi\left(s, z\right)$ 與安培迴路 | [▶ 16:50](https://youtu.be/LKhikjXRSWM?t=1010) | Eq. (5.60)（p. 239） |
| 例題十：磁向量位 | [▶ 36:32](https://youtu.be/LKhikjXRSWM?t=2192) | Ex. 5.12 Eqs. (5.71)–(5.73)（p. 247） |

---

## 1. 例題九：甜甜圈螺線管

[▶ 00:00](https://youtu.be/LKhikjXRSWM?t=0)

設定見第 075 集 §2：環形螺線管總共緊密繞 $N$ 圈，每圈通穩恆電流 $I$；以中心軸（$z$ 軸）向外輻射切開的每個橫截面形狀相同（形狀任意）。先選任一場點，再選 $x$ 軸方向，使場點落在 $xz$ 平面：$\vec{r} = \left(x, 0, z\right)$。

### 1.1 修正：左右源點差在 y 分量

[▶ 00:00](https://youtu.be/LKhikjXRSWM?t=0)

【Q&A】學生下課注意到上節課最末尾寫錯了：「我又是糊裡糊塗，大概是太匆促了，沒有仔細看。」看從上往下俯看的圖，$\vec{r}\,'_{\text{左}}$ 和 $\vec{r}\,'_{\text{右}}$ 的差別**不是在 $x$ 分量，而是在 $y$ 分量**，差一個負號（[▶ 00:00](https://youtu.be/LKhikjXRSWM?t=0)–[▶ 01:00](https://youtu.be/LKhikjXRSWM?t=60)）：

$$
\vec{r}\,'_{\text{左/右}} = \left(s'\cos\phi', \pm s'\sin\phi', z'\right)
$$

有差的地方老師都用紅筆標出來。$\vec{r} - \vec{r}\,'_{\text{右}}$ 和 $\vec{r} - \vec{r}\,'_{\text{左}}$ 的長度一樣：負號不影響長度（一個是 $0$ 減去它，一個是 $0$ 減去負的它）。所以兩項一起考慮時，分母的絕對值三次方一樣，作為共同因子提出去（[▶ 01:32](https://youtu.be/LKhikjXRSWM?t=92)、[▶ 05:20](https://youtu.be/LKhikjXRSWM?t=320)）。

### 1.2 左右配對：只有 y 分量存活

[▶ 02:02](https://youtu.be/LKhikjXRSWM?t=122)

**$d\vec{r}\,'$ 的方向**（[▶ 02:02](https://youtu.be/LKhikjXRSWM?t=122)–[▶ 03:41](https://youtu.be/LKhikjXRSWM?t=221)）：$d\vec{r}\,'$ 是源點向量在積分過程中的微變化量，$Id\vec{r}\,'$ 是電流元。積左源點、右源點時，$\vec{r}\,'$ 的變化一定限制在那一圈線圈所在的（過 $z$ 軸的）半平面裡，不會跑出去。所以在三維圓柱座標系裡，$d\vec{r}\,'$ **只有 $z$ 方向和 $s$（徑向）方向的分量，沒有 $\phi$（切線）方向的分量**。「這一點很重要。」

**注意**（[▶ 03:41](https://youtu.be/LKhikjXRSWM?t=221)–[▶ 04:46](https://youtu.be/LKhikjXRSWM?t=286)）：左源點的 $\vec{e}_{s'}$ 和右源點的 $\vec{e}_{s'}$ 是**兩個不同的** $\vec{e}_s$。投影到直角座標，它們的差別又是 $y$ 分量差一個符號：

$$
\vec{e}_{s',\text{左/右}} = \left(\cos\phi', \pm\sin\phi', 0\right)
$$

其他係數因為左右對稱一模一樣。

**外積相加**（[▶ 09:02](https://youtu.be/LKhikjXRSWM?t=542)–[▶ 11:34](https://youtu.be/LKhikjXRSWM?t=694)）：$Id\vec{r}\,'_{\text{左/右}}$、$\vec{r} - \vec{r}\,'_{\text{左/右}}$ 都有了，分母相同提出去，算兩個外積再相加。因為那些負號，**$x$ 分量抵消、$z$ 分量抵消、$y$ 分量加在一起沒有抵消**。「太棒了。」任何兩個左右對稱的項目加在一起都只有 $y$ 分量存活，所以總的靜磁場在這個場點上只有 $y$ 分量。

> 以下**不是逐字稿內容**，是依上面設定推論的驗算：令 $d\vec{r}\,'_{\text{左/右}} = \left(a\cos\phi', \pm a\sin\phi', c\right)$（$a, c$ 為徑向、$z$ 向的微量），$\vec{r} - \vec{r}\,'_{\text{左/右}} = \left(x - s'\cos\phi', \mp s'\sin\phi', z - z'\right)$。外積的 $x$ 分量 $= \pm a\sin\phi'\left(z - z'\right) \pm c\,s'\sin\phi'$，$z$ 分量 $= \mp a s'\sin\phi'\cos\phi' \mp a\sin\phi'\left(x - s'\cos\phi'\right)$，兩者都帶 $\pm$，相加抵消；$y$ 分量 $= c\left(x - s'\cos\phi'\right) - a\cos\phi'\left(z - z'\right)$，左右相同，加倍存活。

### 1.3 推廣：B 只有 φ 分量

[▶ 12:51](https://youtu.be/LKhikjXRSWM?t=771)

**更正：$B_y$ 不是常數**（[▶ 12:51](https://youtu.be/LKhikjXRSWM?t=771)–[▶ 19:23](https://youtu.be/LKhikjXRSWM?t=1163)）：老師一開始說存活的 $y$ 分量跟場點座標無關，所以是常數；後來「等等等等，剛才又講太快了」，更正為 **$B_y$ 是場點 $x$、$z$ 座標的函數**，「所以這個常數要拿掉」。

【Q&A】學生指出板書的括號裡漏了一個 $\cos\phi'$（應該是 $x - s'\cos\phi'$，不是 $\sin\phi'$）。「你說的對。」（[▶ 18:23](https://youtu.be/LKhikjXRSWM?t=1103)、[▶ 18:53](https://youtu.be/LKhikjXRSWM?t=1133)）

**從特殊座標推廣**（[▶ 17:52](https://youtu.be/LKhikjXRSWM?t=1072)–[▶ 21:29](https://youtu.be/LKhikjXRSWM?t=1289)）：「只有 $y$ 分量存活」是在**非常特殊的座標軸選取**之下得到的：先選場點，再馬上選 $x$ 軸方向，使場點落在 $xz$ 平面。場點換到別處，一樣先選場點、再選 $x$ 軸，同樣的論證——每一個場點上都只有那個方向的分量存活。那個方向在圓柱座標裡就是 **$\phi$ 方向**：

$$
\vec{B} = B_\phi\,\vec{e}_\phi
$$

**$B_\phi$ 是誰的函數**（[▶ 21:29](https://youtu.be/LKhikjXRSWM?t=1289)–[▶ 23:00](https://youtu.be/LKhikjXRSWM?t=1380)）：一般來講是 $s, \phi, z$ 的函數。但回到論證過程：只要場點到 $z$ 軸的垂直距離（和高度）不變，論證出來的強度就沒有變化。所以 $B_\phi$ 跟角度 $\phi$ 無關：

$$
\vec{B} = B_\phi\left(s, z\right)\vec{e}_\phi
$$

「這個才是正確的結論。」

**散度資訊出來了**（[▶ 23:00](https://youtu.be/LKhikjXRSWM?t=1380)、[▶ 23:33](https://youtu.be/LKhikjXRSWM?t=1413)）：代入圓柱座標系中向量場的散度公式，這樣的 $\vec{B}$ 散度為零。散度資訊進來了，再用安培定律積分形式輸入旋度資訊，就可以把靜磁場解出來。整個問題有軸對稱，解出來的靜磁場也有軸對稱，很合理（[▶ 24:24](https://youtu.be/LKhikjXRSWM?t=1464)）。

> 以下**不是逐字稿內容**，是依散度公式推論的驗算：$\nabla\cdot\vec{B} = \frac{1}{s}\frac{\partial\left(sB_s\right)}{\partial s} + \frac{1}{s}\frac{\partial B_\phi}{\partial\phi} + \frac{\partial B_z}{\partial z} = 0 + \frac{1}{s}\frac{\partial B_\phi\left(s, z\right)}{\partial\phi} + 0 = 0$。

【課本補充】Griffiths Ex. 5.10（p. 238）用同一個配對：因為 $\sin\phi'$ 變號，$\vec{r}\,'$ 與 $\vec{r}\,''$ 的 $\hat{x}$、$\hat{z}$ 貢獻抵消，只剩 $\hat{y}$；「所以一般而言場指向 $\hat{\phi}$ 方向」。「既然知道場是環向的，求大小就簡單得可笑了。」

### 1.4 五個安培迴路

[▶ 24:55](https://youtu.be/LKhikjXRSWM?t=1495)

封閉迴路 $L$ 選在**和 $xy$ 平面平行的平面**裡，形狀是正圓，圓心在 $z$ 軸穿過的那一點，半徑 $s$、高度 $z$（[▶ 24:55](https://youtu.be/LKhikjXRSWM?t=1495)–[▶ 26:27](https://youtu.be/LKhikjXRSWM?t=1587)）。左邊一律是

$$
\oint_L\vec{B}\cdot d\vec{l} = \int_0^{2\pi}B_\phi\left(s, z\right)\vec{e}_\phi\cdot\vec{e}_\phi\,s\,d\phi = 2\pi s\,B_\phi\left(s, z\right)
$$

| 迴路 | 位置 | 通過以 $L$ 為邊界之面的電流 | 結果 |
|---|---|---|---|
| 一 | 甜甜圈外面的上方 | 0 | $B_\phi = 0$ |
| 二 | 甜甜圈外面的下方 | 0 | $B_\phi = 0$ |
| 三 | 和甜甜圈同高、在中間的洞裡 | 0（電流都不通過） | $B_\phi = 0$ |
| 四 | 整個包在甜甜圈外面的大圓 | 每一圈電流**正反各穿過一次**，代數和 0 | $B_\phi = 0$ |
| 五 | 在線圈**裡面** | 每一圈都**同方向穿過一次**，共 $NI$ | $2\pi sB_\phi = \mu_0 NI$ |

（[▶ 26:57](https://youtu.be/LKhikjXRSWM?t=1617)–[▶ 30:39](https://youtu.be/LKhikjXRSWM?t=1839)。老師中途把第四、第五搞混：「我又搞昏頭了，剛才是第四……第五才是通過裡面的。」）

> **例題九答案**（[▶ 30:39](https://youtu.be/LKhikjXRSWM?t=1839)–[▶ 31:47](https://youtu.be/LKhikjXRSWM?t=1907)）：總共繞 $N$ 圈、每圈通穩恆電流 $I$ 的理想甜甜圈螺線管，
> $$
> \vec{B}\left(\vec{r}\right) = \begin{cases}\dfrac{\mu_0 NI}{2\pi s}\vec{e}_\phi, & \text{線圈裡面}\\[2mm] \vec{0}, & \text{線圈外面任何一點}\end{cases}
> $$

【課本補充】Griffiths Eq. (5.60)（p. 239）結果相同，$N$ 是總匝數。

---

## 2. 例題十：無限長螺線管的磁向量位

[▶ 36:32](https://youtu.be/LKhikjXRSWM?t=2192)

例題十、十一都牽涉到**磁向量位**。例題十是課本第五章「好像是第 12 個例題」：求無限長理想螺線管的磁向量位。

### 2.1 為什麼不能直接用積分式；可以用湊的

[▶ 36:32](https://youtu.be/LKhikjXRSWM?t=2192)

- 無限長理想螺線管的情況下，$\vec{A}\left(\vec{r}\right) = \frac{\mu_0}{4\pi}\int\frac{\vec{J}\left(\vec{r}\,'\right)}{\mathscr{r}}d^3 r'$ **不適用**，講過為什麼。
- 沒關係，可以直接從 $\nabla\times\vec{A} = \vec{B}$ 求解。如果不複雜，「說不定隨便三兩下就湊出來了」，至少可以湊出兩三個。
- 再次強調：引入磁向量位**唯一重要的任務是它的旋度要對**，要等於給定的磁場。散度等不等於零在理論上不重要；技術層面上也許有關係（散度為零的 $\vec{A}$ 方程式簡化一些）。湊的時候先不必要求散度為零，湊出一個以後，要散度為零再做恰當的變換（規範變換）就可以了（[▶ 37:04](https://youtu.be/LKhikjXRSWM?t=2224)–[▶ 38:04](https://youtu.be/LKhikjXRSWM?t=2284)）。
- 湊的方法交給大家當習題，「湊個一兩個應該沒問題」。這裡介紹的是課本那個很巧妙的方法（[▶ 40:55](https://youtu.be/LKhikjXRSWM?t=2455)）。

> 以下**不是逐字稿內容**，是依第 2.1 節推論的補充：積分式不適用，是因為電流延伸到無窮遠，積分發散（Griffiths 也這麼說）。湊的例子：管內 $\vec{B} = B\vec{e}_z$，取 $\vec{A} = -By\,\vec{e}_x$ 或 $\vec{A} = Bx\,\vec{e}_y$，旋度都是 $B\vec{e}_z$；兩者平均 $\frac{B}{2}\left(-y, x, 0\right) = \frac{B}{2}s\,\vec{e}_\phi$ 正好散度為零，和 §2.3 的管內結果一致。

### 2.2 數學形式的對照

[▶ 40:55](https://youtu.be/LKhikjXRSWM?t=2455)

**數學形式的對照**以前講過好多次。對照過程中可以暫時忘掉物理，因為求解方程式的過程主要是數學（[▶ 40:55](https://youtu.be/LKhikjXRSWM?t=2455)、[▶ 41:29](https://youtu.be/LKhikjXRSWM?t=2489)）。

- 我們的問題：已知 $\vec{B}$，求 $\vec{A}$，滿足 $\nabla\times\vec{A} = \vec{B}$。
- 靜磁場滿足：靜磁情況下的安培定律 $\nabla\times\vec{B} = \mu_0\vec{J}$，以及 $\nabla\cdot\vec{B} = 0$（磁場都散度為零，靜磁場當然不例外）（[▶ 42:01](https://youtu.be/LKhikjXRSWM?t=2521)）。
- 為了對照，**技術性地要求 $\nabla\cdot\vec{A} = 0$**。理論上 $\vec{A}$ 散度是不是零不重要，但這個巧妙方法需要（[▶ 42:32](https://youtu.be/LKhikjXRSWM?t=2552)、[▶ 43:02](https://youtu.be/LKhikjXRSWM?t=2582)）。

$$
\left\{\begin{aligned}\nabla\times\vec{A} &= \vec{B}\\ \nabla\cdot\vec{A} &= 0\end{aligned}\right.
\qquad\longleftrightarrow\qquad
\left\{\begin{aligned}\nabla\times\vec{B} &= \mu_0\vec{J}\\ \nabla\cdot\vec{B} &= 0\end{aligned}\right.
$$

數學形式一模一樣：**第一組的 $\vec{A}$ 相當於第二組的 $\vec{B}$，第一組的 $\vec{B}$ 相當於第二組的 $\mu_0\vec{J}$**（[▶ 43:32](https://youtu.be/LKhikjXRSWM?t=2612)–[▶ 44:32](https://youtu.be/LKhikjXRSWM?t=2672)）。

**虛擬問題**（[▶ 45:05](https://youtu.be/LKhikjXRSWM?t=2705)–[▶ 47:09](https://youtu.be/LKhikjXRSWM?t=2829)）：我們的螺線管（半徑 $a$）解出來的 $\vec{B}$：外面是 0，裡面是 $\mu_0 nI\vec{e}_z$（第 075 集）。對照之下，虛擬一個問題：同樣半徑 $a$ 的無限長圓柱區域裡，$\mu_0\vec{J}$ **均勻、沿 $z$ 方向**，外面 $\mu_0\vec{J} = \vec{0}$——一根均勻通電的粗導線。「數學形式上的對應連方向都要對。」（[▶ 51:46](https://youtu.be/LKhikjXRSWM?t=3106)）

### 2.3 解虛擬問題、對照回來

[▶ 47:09](https://youtu.be/LKhikjXRSWM?t=2829)

**解虛擬問題**：前置作業交給各位（論證 $\vec{B}$ 長什麼樣），再代安培定律積分形式（以 $z$ 軸為圓心、半徑 $s$ 的圓）（[▶ 47:09](https://youtu.be/LKhikjXRSWM?t=2829)–[▶ 49:03](https://youtu.be/LKhikjXRSWM?t=2943)、[▶ 53:19](https://youtu.be/LKhikjXRSWM?t=3199)–[▶ 55:27](https://youtu.be/LKhikjXRSWM?t=3327)）：

- 外面（$s > a$）：$2\pi sB = \mu_0 J\pi a^2$ ⇒ $B_{\text{虛擬}} = \dfrac{\mu_0 Ja^2}{2s}$。
- 裡面（$s < a$）：內部總電流是面積乘上 $J$，即 $J\pi s^2$：$2\pi sB = \mu_0 J\pi s^2$ ⇒ $B_{\text{虛擬}} = \dfrac{\mu_0 Js}{2}$。

$$
\vec{B}_{\text{虛擬}} = \begin{cases}\dfrac{\mu_0 Ja^2}{2s}\vec{e}_\phi, & s > a\\[2mm] \dfrac{\mu_0 Js}{2}\vec{e}_\phi, & s < a\end{cases}
$$

**兩次當場更正**：

1. 內部一開始寫成分母有 $s$——「對不起，這邊是 $s$ 的平方，所以消掉剩下一次方……$s^2$ 跟 $s$ 顛倒」，$s$ 在分子不在分母。【Q&A】「還好你問了一個問題提醒我。你雖然不是指出我的錯誤，但是提醒我。」（[▶ 53:19](https://youtu.be/LKhikjXRSWM?t=3199)–[▶ 55:57](https://youtu.be/LKhikjXRSWM?t=3357)）
2. 方向一開始寫成 $\vec{e}_z$。【Q&A】學生指出：「你講得太對了，我又犯了一個該死的錯誤，當然是 $\phi$ 方向。」虛擬問題裡用安培環場積分，磁場當然是 $\phi$ 方向；$\vec{A}$ 和 $\vec{B}$ 同方向「那就奇怪了」。「還好有學生提醒我趕快更正，免得下個禮拜再更正，太丟臉。」（[▶ 57:00](https://youtu.be/LKhikjXRSWM?t=3420)–[▶ 59:25](https://youtu.be/LKhikjXRSWM?t=3565)）

**對照回來**（[▶ 49:03](https://youtu.be/LKhikjXRSWM?t=2943)–[▶ 50:36](https://youtu.be/LKhikjXRSWM?t=3036)）：虛擬問題的 $\vec{B}$ 對應我們問題的 $\vec{A}$，虛擬問題的 $\mu_0 J$ 對應我們問題的 $B = \mu_0 nI$：

> **例題十答案**：無限長理想螺線管（半徑 $a$、每單位長度 $n$ 圈、電流 $I$）的磁向量位
> $$
> \vec{A}\left(\vec{r}\right) = \begin{cases}\dfrac{\mu_0 nI}{2}s\,\vec{e}_\phi, & s < a\\[2mm] \dfrac{\mu_0 nIa^2}{2s}\vec{e}_\phi, & s > a\end{cases}
> $$

- 不是用湊的。直接湊的話，不太容易湊出一個散度為零的；這樣對照出來的，是從散度為零的 $\vec{B}$ 直接對應過來，所以這個 $\vec{A}$ **散度也應該是零**，「不相信回去驗證一下」（[▶ 51:06](https://youtu.be/LKhikjXRSWM?t=3066)）。
- 整理（[▶ 58:22](https://youtu.be/LKhikjXRSWM?t=3502)–[▶ 59:25](https://youtu.be/LKhikjXRSWM?t=3565)）：兩組方程式數學形式一一對應 → 先求解虛擬問題（前置作業論證，再用安培環場積分）→ 用數學形式的對照直接回來。「今天超過時間了，這個例題算講完了，所有的錯誤都更正，很好。」

【課本補充】Griffiths Ex. 5.12（p. 247）用的是**積分形式**的對照：$\oint\vec{A}\cdot d\vec{l} = \int\left(\nabla\times\vec{A}\right)\cdot d\vec{a} = \int\vec{B}\cdot d\vec{a} = \Phi$（Eq. 5.71），和安培定律積分形式 $\oint\vec{B}\cdot d\vec{l} = \mu_0 I_{\text{enc}}$ 是同一個方程，只是 $\vec{B} \to \vec{A}$、$\mu_0 I_{\text{enc}} \to \Phi$（磁通量）。課本也把它類比成「均勻通電的粗導線」，得 Eqs. (5.72)–(5.73)，和上面相同；並說「如果有疑慮就檢查：$\nabla\times\vec{A} = \vec{B}$ 嗎？$\nabla\cdot\vec{A} = 0$ 嗎？」老師用的是**微分形式**的對照（加上 $\nabla\cdot\vec{A} = 0$ 才完整對應）。

---

## 3. 一頁速查表

| 項目 | 結果 | 關鍵一步 |
|---|---|---|
| 例題九：配對 | 只有 $y$ 分量存活 | $d\vec{r}\,'$ 無切線分量；左右 $\vec{e}_{s'}$ 的 $y$ 分量反號 |
| 例題九：推廣 | $\vec{B} = B_\phi\left(s, z\right)\vec{e}_\phi$，$\nabla\cdot\vec{B} = 0$ | 先選場點再選 $x$ 軸；換場點論證相同 |
| 例題九：答案 | 線圈內 $\frac{\mu_0 NI}{2\pi s}\vec{e}_\phi$，外 $\vec{0}$ | 五個圓形迴路；包住全體者電流正反各一次 |
| 例題十：方法 | $\left(\vec{A}, \vec{B}\right) \leftrightarrow \left(\vec{B}, \mu_0\vec{J}\right)$ | 技術性要求 $\nabla\cdot\vec{A} = 0$ |
| 例題十：虛擬 | 粗導線 $B_{\text{內}} = \frac{\mu_0 Js}{2}$，$B_{\text{外}} = \frac{\mu_0 Ja^2}{2s}$，方向 $\vec{e}_\phi$ | 安培定律積分形式 |
| 例題十：答案 | $\vec{A}_{\text{內}} = \frac{\mu_0 nI}{2}s\,\vec{e}_\phi$，$\vec{A}_{\text{外}} = \frac{\mu_0 nIa^2}{2s}\vec{e}_\phi$ | $\mu_0 J \to \mu_0 nI$ |

---

## 4. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 磁向量位的例題 | 第 077 集（例題十一） |
| 數學形式的對照 | 後續求解技巧 |

---

## 附：本集一句話總結

> **甜甜圈螺線管靠左右配對（$d\vec{r}\,'$ 無切線分量、$\vec{e}_{s'}$ 的 $y$ 分量反號）證得 $\vec{B} = B_\phi\left(s, z\right)\vec{e}_\phi$，再用圓形安培迴路得線圈內 $\frac{\mu_0 NI}{2\pi s}$、線圈外 0；無限長螺線管的磁向量位則把 $\left(\nabla\times\vec{A} = \vec{B}, \nabla\cdot\vec{A} = 0\right)$ 對照成均勻粗導線的 $\left(\nabla\times\vec{B} = \mu_0\vec{J}, \nabla\cdot\vec{B} = 0\right)$，直接讀出 $\vec{A}_{\text{內}} = \frac{\mu_0 nI}{2}s\,\vec{e}_\phi$、$\vec{A}_{\text{外}} = \frac{\mu_0 nIa^2}{2s}\vec{e}_\phi$。**

---

## ⚠️ 待確認清單

（本集無待確認項。講者姓名見第 001 集。）

---

*筆記依據中興大學物理系「電磁學（二）」9-3 錄影逐字稿（whisper large-v3-turbo，59:53）與課本 Griffiths Introduction to Electrodynamics 4th Ed. §5.3.3 Example 5.10、§5.4.1 Example 5.12 整理。*
