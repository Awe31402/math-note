---
course: 電磁學（一）（中興大學物理系）
episode: 44
lecture: 電磁學（一）15-2 求解Laplace方程之例題七
date: 2020-12-21（YouTube 上傳日）
video: https://youtu.be/LZ-zbLFOl3g
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §3.3.2 Example 3.8 Eq. (3.76)、Example 3.9（pp. 147–149，Eqs. 3.78–3.87）、Problem 3.21、§2.3.5 Eq. (2.36)（PDF pp. 166–168）
---

# 第 44 集 · 電磁學（一）15-2：求解 Laplace 方程之例題七——帶電金屬球放進均勻場（習題 3.21）、球面給定面電荷的絕緣球 [▶ 影片](https://youtu.be/LZ-zbLFOl3g)

← 上一集：[043（求解 Laplace 方程之例題六）](043-laplace-equation-example-6.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[045（函數與向量）](045-functions-and-vectors.md) →

> **課程**：電磁學（一）（Electromagnetism I），國立中興大學物理學系 — 第 44 集
> **講者**：中興大學物理系教授（姓名待確認，見第 001 集待確認清單）
> **來源**：YouTube 錄影逐字稿（54:25，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §3.3.2（SI 單位制）
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【Q&A】` 學生主動提問與回答
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：「例題」→ 第題／立体／习体／力题／DT6／定題、「擦掉」→ 插好、「帶總電量為 $Q$ 的」→ 带总电量为大QG、「半徑是」→ 淡进式／半径式、「正圓」→ 正原／正缘／证源／正元、「求解」→ 是球解／球姐／球減／求檢、「先求解 Laplace 方程」→ 先球解 利用丘杰拉plus方程、「取負梯度」→ 在指负极度／拟取副低度／去复提度／取附体度、「電中性」→ 电动性、「靜電位」→ 静电式／静电是／进电式、「靜電場」→ 静电厂／静电上／静电草（指場時）、「靜電荷」→ 静电草（指電荷時）／静电课／静电盒、「軸對稱」→ 轴对层、「邊界條件」→ 边界巢间、「電位」→ 境界、「球心」→ 球芯、「$1/r$」→ 二分之一、「項」→ 像／向、「勒讓得多項式」→ 勒讓德多上去／勒让的多项是／Gerrand多像是、「一組基底」→ 一柱基底、「對應項係數」→ 对应向西书／对应像系数／对应上系数、「$-E_0$」→ 负的10、「無窮大」→ 无重大／乌充大、「一票子」→ 一票次、「附加常數」→ 复杂常数、「常數」→ 长度／长数、「導體」→ 刀器、「達到靜電平衡」→ 达到进电平衡、「成立」→ 乘立、「盲目地套用 Helmholtz 定理」→ 盲目的待用 让我们后次定义、「三維空間」→ 三倍空间、「旋度」→ 旋渡、「絕緣體」→ 绝缘体、「$\sigma\left(\theta\right)$」→ Sigma of Theta、「給定已知」→ 给定以G、「$z$ 軸」→ Z转、「$\phi$ 角度」→ 非角度、「為止」→ 为例、「極限」→ 基金、「發散」→ 发现、「係數」→ 习数、「$\epsilon_0$」→ Y0／1y0、「面電荷密度」→ 面电和密度、「連續」→ 连去、「放在一起看不可」→ 飞在一起看不可、「變數」→ 变速、「徑向」→ 镜像、「$r$」→ 1 2／P2／小王、「偏微」→ 偏尾／片维、「等號左側」→ 整号左侧、「負號」→ 封号、「可逐項偏微」→ 可逐上片维、「動到」→ 打角到、「再加」→ 杂志、「怎麼求」→ 怎么抽、「待解」→ 但解、「$1$」→ 正义、「決定、指定」→ 举定／制定、「$R^{2\ell+1}$」→ 大R2的2L加1次方／2L加一次方块。`00:00` 開頭兩句與 `19:36`、`20:06`（「把魚切成大小的肉」等）、`18:06–19:06`、`25:37` 句尾–`26:35`、`32:34` 句尾–`34:40`、`40:29–40:59`、`43:54–44:24`、`49:44` 句中、`54:03` 句尾為板書空檔的 whisper 靜音幻覺字幕，正文略過。

> 這一集先做課本 **Problem 3.21**：把**帶總電量 $Q$** 的金屬球放進均勻靜電場。和例題六（第 043 集，電中性）唯一的差別在無窮遠的邊界條件多了一項 $\frac{Q}{4\pi\epsilon_0 r}$——它雖然趨近 0，**也要保留它的形式**。結果是在例題六的解上多一個點電荷項，$Q = 0$ 就回到例題六。接著回答學生的問題：**區域內沒有電荷，為什麼有電場？**因為邊界上有電荷；這正是不能盲目套用 Helmholtz 定理的原因。最後是**例題七**（Griffiths Example 3.9）：絕緣球面上給定面電荷 $\sigma\left(\theta\right)$，球內外都沒有電荷。**分兩次求解**：球內只剩 $A_\ell$，球外只剩 $B_\ell$；再用球面上的**兩個連接條件**——電位連續得 $B_\ell = A_\ell R^{2\ell + 1}$，電場垂直分量跳 $\sigma/\epsilon_0$ 得 $A_\ell = \frac{1}{2\epsilon_0 R^{\ell - 1}}\int_{-1}^{1}\sigma P_\ell\,d\left(\cos\theta\right)$。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 習題 3.21：帶電金屬球放進均勻場](#1-習題-321帶電金屬球放進均勻場)
  - [1.1 和例題六的差別](#11-和例題六的差別)
  - [1.2 無窮遠的邊界條件](#12-無窮遠的邊界條件)
  - [1.3 金屬球面的邊界條件](#13-金屬球面的邊界條件)
- [2. 學生問題：沒有電荷，為什麼有電場](#2-學生問題沒有電荷為什麼有電場)
- [3. 例題七：球面給定面電荷的絕緣球](#3-例題七球面給定面電荷的絕緣球)
  - [3.1 題目與兩個區域](#31-題目與兩個區域)
  - [3.2 球內、球外分別化簡](#32-球內球外分別化簡)
  - [3.3 連接條件一：電位連續](#33-連接條件一電位連續)
  - [3.4 連接條件二：電場垂直分量的跳躍](#34-連接條件二電場垂直分量的跳躍)
  - [3.5 用正交性求 A，寫出定解](#35-用正交性求-a寫出定解)
- [4. 一頁速查表](#4-一頁速查表)
- [5. 與後續集數的連結](#5-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本（Griffiths 4th Ed.） |
|---|---|---|
| 習題 3.21 | [▶ 00:00](https://youtu.be/LZ-zbLFOl3g?t=0) | Problem 3.21；Ex. 3.8 Eq. (3.76) |
| 學生問題：沒電荷卻有電場 | [▶ 15:18](https://youtu.be/LZ-zbLFOl3g?t=918) | — |
| 例題七 | [▶ 20:45](https://youtu.be/LZ-zbLFOl3g?t=1245) | Example 3.9 Eqs. (3.78)–(3.84)（pp. 147–148） |

---

## 1. 習題 3.21：帶電金屬球放進均勻場

[▶ 00:00](https://youtu.be/LZ-zbLFOl3g?t=0)

趕快來看課本第三章第 21 個習題，跟例題六非常相似。和原題不一樣的地方用黃色粉筆寫，一樣的地方都沒擦。

> **Problem 3.21**：將一個**帶總電量 $Q$**、半徑 $R$ 的正圓金屬球，放進原本充滿全空間的均勻靜電場 $\vec{E}_0 = E_0\vec{e}_z$ 中。達到靜電平衡，球外處處無電荷。求球外的靜電位、靜電場——先解 Laplace 方程得靜電位，再取負梯度得靜電場（[▶ 00:32](https://youtu.be/LZ-zbLFOl3g?t=32)）。

### 1.1 和例題六的差別

[▶ 01:02](https://youtu.be/LZ-zbLFOl3g?t=62)

- 唯一的區別：例題六的金屬球是**電中性**；現在一開始就帶總電量 $Q$。
- 把 $Q$ 設成 0 就回到例題六。所以「上一節課講完的例題六，反而是這個習題在 $Q = 0$ 情況下的特例」。
- 其餘一樣：球外沒有靜電荷，滿足 Laplace 方程；$\Omega$ 在球外，原點設在球心；邊界有兩個：**球面**和**遠在天邊的那一圈**（[▶ 01:35](https://youtu.be/LZ-zbLFOl3g?t=95)）。
- 達到靜電平衡時，$Q$ 的那些電荷也會被感應，在球面上跑來跑去，跑到平衡的位置。$Q > 0$ 時最後正電荷比負電荷多，$Q < 0$ 時負的比正的多（[▶ 02:05](https://youtu.be/LZ-zbLFOl3g?t=125)、[▶ 02:36](https://youtu.be/LZ-zbLFOl3g?t=156)）。

【口頭】「外面的電力線我這裡偷懶，還是畫著上一個題目的情況，但事實上要稍微改一改。怎麼改？把它解出來以後你就知道。」（[▶ 03:07](https://youtu.be/LZ-zbLFOl3g?t=187)）

仍然有軸對稱，一般解同例題六：$V = \sum_\ell\left(A_\ell r^\ell + B_\ell r^{-\left(\ell + 1\right)}\right)P_\ell\left(\cos\theta\right)$（[▶ 03:07](https://youtu.be/LZ-zbLFOl3g?t=187)）。

### 1.2 無窮遠的邊界條件

[▶ 03:39](https://youtu.be/LZ-zbLFOl3g?t=219)

**遠在天邊那一圈的邊界條件有一個地方不一樣**：

- 例題六的金屬球一開始是電中性，被均勻場感應出等量正負電荷，在無窮遠的人看來仍是電中性的球——相當於電量為 0 的點電荷，在無窮遠產生的電場當然沒有（[▶ 04:09](https://youtu.be/LZ-zbLFOl3g?t=249)、[▶ 04:40](https://youtu.be/LZ-zbLFOl3g?t=280)）。
- 現在金屬球一開始帶總電量 $Q$。電荷一樣會被感應（正的往前推、負的往後吸），但整個球在無窮遠那一圈看起來**像一個帶電量 $Q$ 的點電荷**（[▶ 05:13](https://youtu.be/LZ-zbLFOl3g?t=313)）。

所以預期（[▶ 05:46](https://youtu.be/LZ-zbLFOl3g?t=346)–[▶ 07:25](https://youtu.be/LZ-zbLFOl3g?t=445)）：

$$
V\left(r, \theta\right) \xrightarrow{r\to\infty} -E_0 r\cos\theta + \frac{Q}{4\pi\epsilon_0 r} + C
$$

- 第一項：原本就有的均勻靜電場對應的靜電位。
- 第二項（紅筆寫的差別）：位在球心、電量 $Q$ 的點電荷在無窮遠應有的電位。
- $C$：任意常數。

> **小撇步：保留趨向於零的項**（[▶ 06:18](https://youtu.be/LZ-zbLFOl3g?t=378)、[▶ 06:51](https://youtu.be/LZ-zbLFOl3g?t=411)）：$\frac{Q}{4\pi\epsilon_0 r}$ 在 $r \to \infty$ 時會掉到 0，但「不要一看到它趨向於零就把它扔掉」。它**怎麼樣趨向於零的那種形式**也要保留下來；保留了形式，就控制住了它。（第 043 集是「保留並控制發散的形式」，這裡是趨向零的版本。）

**比較係數**（[▶ 07:56](https://youtu.be/LZ-zbLFOl3g?t=476)–[▶ 09:31](https://youtu.be/LZ-zbLFOl3g?t=571)）：所有 $P_\ell\left(\cos\theta\right)$ 合在一起是完備的、是一組基底，所以等式兩邊對應項係數相等。$-E_0 r\cos\theta = -E_0 r P_1$，常數是 $C\cdot P_0$：

| 項 | 結果 |
|---|---|
| $P_0$：$A_0$ | $A_0 = C$ |
| $P_1$：$A_1 r$ | $A_1 = -E_0$ |
| $r^2, r^3, \dots$ | 無窮遠處沒有這些項，$A_2 = A_3 = \cdots = 0$ |
| $1/r$ 項：$B_0$ | $B_0 = \dfrac{Q}{4\pi\epsilon_0}$（**相較例題六多出來的結果**） |
| $B_1, B_2, \dots$ | 在無窮遠都掉到 0，暫時不知道 |

**注意**：這裡**沒有任何可以任意選取的附加常數**——$Q$ 是一開始給定的數據（[▶ 10:01](https://youtu.be/LZ-zbLFOl3g?t=601)）。

### 1.3 金屬球面的邊界條件

[▶ 10:01](https://youtu.be/LZ-zbLFOl3g?t=601)

金屬是導體，達到靜電平衡整個導體等靜電位，包括球面：$V\left(R, \theta\right) = V_0$（等靜電位的值任意）（[▶ 10:31](https://youtu.be/LZ-zbLFOl3g?t=631)）。代入 $r = R$：

$$
C - E_0 R\,P_1 + \frac{Q}{4\pi\epsilon_0 R} + \sum_{\ell\ge 1}\frac{B_\ell}{R^{\ell + 1}}P_\ell = V_0\,P_0
$$

勒讓得多項式是一組基底、線性獨立，對應項係數相等（[▶ 11:04](https://youtu.be/LZ-zbLFOl3g?t=664)–[▶ 13:41](https://youtu.be/LZ-zbLFOl3g?t=821)）：

- **$P_0$**：$C + \dfrac{Q}{4\pi\epsilon_0 R} = V_0$。「表面上看我又弄出兩個可以任意選取的常數。不對，不可能，**只有一個自由度**，怎麼可能有兩個？」果然這個等式把兩個自由度殺成只剩一個：你把 $C$ 選成 0，$V_0$ 就必須是 $\dfrac{Q}{4\pi\epsilon_0 R}$（[▶ 12:36](https://youtu.be/LZ-zbLFOl3g?t=756)）。
- **$P_1$**：$-E_0 R + \dfrac{B_1}{R^2} = 0$ ⇒ $B_1 = E_0 R^3$。
- **$P_2, P_3, \dots$**：右邊根本沒有這些項，$B_2 = B_3 = \cdots = 0$。

> **習題 3.21 的結果**（[▶ 14:12](https://youtu.be/LZ-zbLFOl3g?t=852)）
> $$
> V\left(r, \theta\right) = C - E_0\left(r - \frac{R^3}{r^2}\right)\cos\theta + \frac{Q}{4\pi\epsilon_0 r}
> $$
> 跟例題六不一樣的地方就是 $\frac{Q}{4\pi\epsilon_0 r}$ 這一項。

電場「就代負梯度進去，這個我們就不囉嗦了」，大家回去自己算。算完把 $Q = 0$ 代進去，應該要得回例題六的結果（[▶ 14:47](https://youtu.be/LZ-zbLFOl3g?t=887)、[▶ 15:18](https://youtu.be/LZ-zbLFOl3g?t=918)）。

> 以下**不是逐字稿內容**，是依上式取負梯度推論的結果：
> $$
> \vec{E} = E_0\left(1 + \frac{2R^3}{r^3}\right)\cos\theta\,\vec{e}_r - E_0\left(1 - \frac{R^3}{r^3}\right)\sin\theta\,\vec{e}_\theta + \frac{Q}{4\pi\epsilon_0 r^2}\vec{e}_r
> $$
> 球面上 $\sigma = \epsilon_0 E_r\big|_{r=R} = 3\epsilon_0 E_0\cos\theta + \dfrac{Q}{4\pi R^2}$：例題六的感應電荷，再加上均勻分佈的 $Q$。這就是電力線「要稍微改一改」的地方。

【課本補充】Griffiths Ex. 3.8 Eq. (3.76) 是 $Q = 0$ 的情形 $V = -E_0\left(r - \frac{R^3}{r^2}\right)\cos\theta$（取 $C = 0$）。Problem 3.21 原文還要求「清楚說明你把電位零點設在哪裡」——對應本集 $C$ 和 $V_0$ 只有一個自由度的討論。

---

## 2. 學生問題：沒有電荷，為什麼有電場

[▶ 15:18](https://youtu.be/LZ-zbLFOl3g?t=918)

【Q&A】學生問：例題一、二、三，上週的例題四、五，上一節課的例題六，以及這個習題，有興趣的空間範圍之內都沒有靜電荷，**那為什麼有靜電場？**（[▶ 15:52](https://youtu.be/LZ-zbLFOl3g?t=952)）

老師：「很簡單。那個空間範圍的**邊界上有靜電荷**，那些靜電荷會產生靜電場，使得空間裡面雖然處處沒有靜電荷，但是會有靜電場。」（[▶ 15:52](https://youtu.be/LZ-zbLFOl3g?t=952)、[▶ 16:25](https://youtu.be/LZ-zbLFOl3g?t=985)）

**要跟以前強調的一件事連在一起想**（[▶ 16:25](https://youtu.be/LZ-zbLFOl3g?t=985)–[▶ 17:29](https://youtu.be/LZ-zbLFOl3g?t=1049)；第 015、034、037 集）：

- 例題一到六，區域內靜電荷都是 0，靜電位滿足 Laplace 方程；靜電場的散度是 0，旋度本來也是 0。
- 如果**盲目地套用 Helmholtz 定理**：散度、旋度都是 0，靜電場應該處處等於 0？
- 不能盲目套用。因為我們遇到的空間範圍**很少是整個無限的三維空間**，而是有邊界的，邊界上有靜電荷。

---

## 3. 例題七：球面給定面電荷的絕緣球

[▶ 20:45](https://youtu.be/LZ-zbLFOl3g?t=1245)

### 3.1 題目與兩個區域

> **例題七**：已知一個半徑 $R$ 的正圓**絕緣體**球（絕緣體就無所謂感應了），表面上擺放著電荷，面電荷密度 $\sigma\left(\theta\right)$ 給定已知。只有球面上有電荷，球的內和外處處無電荷。求球內、球外的 $V\left(\vec{r}\right)$ 和 $\vec{E}\left(\vec{r}\right)$（[▶ 20:45](https://youtu.be/LZ-zbLFOl3g?t=1245)、[▶ 21:17](https://youtu.be/LZ-zbLFOl3g?t=1277)）。

座標原點放在球心（[▶ 21:47](https://youtu.be/LZ-zbLFOl3g?t=1307)）。兩個區域（[▶ 22:20](https://youtu.be/LZ-zbLFOl3g?t=1340)、[▶ 22:52](https://youtu.be/LZ-zbLFOl3g?t=1372)）：

| | 範圍 | 邊界 |
|---|---|---|
| $\Omega_1$（球內） | $\left|\vec{r}\right| \le R$ | 只有球面 |
| $\Omega_2$（球外） | $\left|\vec{r}\right| \ge R$ | 球面 + 遠在天邊的那一圈 |

兩個區域都沒有靜電荷，都滿足 Laplace 方程。問題**分兩次求解**：一次解球內，一次解球外（[▶ 23:26](https://youtu.be/LZ-zbLFOl3g?t=1406)）。

給定的 $\sigma\left(\theta\right)$ 跟 $\phi$ 無關，**仍然有軸對稱**，一般解同前（[▶ 23:59](https://youtu.be/LZ-zbLFOl3g?t=1439)、[▶ 24:31](https://youtu.be/LZ-zbLFOl3g?t=1471)）。

【口頭】「此問題**切合實際**。」七個例題裡只有例題六不切合實際，其他都很切合實際。所以遠在天邊那一圈的邊界條件又回到：$r \to \infty$ 時 $V$ 趨近一個常數，可以選成 0（[▶ 24:31](https://youtu.be/LZ-zbLFOl3g?t=1471)–[▶ 25:37](https://youtu.be/LZ-zbLFOl3g?t=1537)）。

### 3.2 球內、球外分別化簡

[▶ 27:05](https://youtu.be/LZ-zbLFOl3g?t=1625)

- **球內**：牽涉到 $r = 0$，原點 $V$ 不可以發散，所有 $B_\ell = 0$（同例題四，第 042 集 §2.2）。
- **球外**（[▶ 30:39](https://youtu.be/LZ-zbLFOl3g?t=1839)–[▶ 31:46](https://youtu.be/LZ-zbLFOl3g?t=1906)）：$r \to \infty$ 時 $V \to C$，取 $C = 0$。$A_0$ 是常數項，應該等於 $C$，所以 $A_0 = 0$；$A_1 r$、$A_2 r^2$、…… 在無窮遠都發散，不行。所有 $A_\ell = 0$（同例題五）。

$$
V^{\text{內}}\left(r, \theta\right) = \sum_{\ell=0}^{\infty}A_\ell r^\ell P_\ell\left(\cos\theta\right),\qquad V^{\text{外}}\left(r, \theta\right) = \sum_{\ell=0}^{\infty}\frac{B_\ell}{r^{\ell + 1}}P_\ell\left(\cos\theta\right)
$$

「很整齊：球內只剩下 $A$ 系列，球外只剩下 $B$ 系列。」（[▶ 31:46](https://youtu.be/LZ-zbLFOl3g?t=1906)）（老師補寫右上角的「內」「外」標記，[▶ 35:10](https://youtu.be/LZ-zbLFOl3g?t=2110)。）

**球面上是連接條件**（[▶ 27:05](https://youtu.be/LZ-zbLFOl3g?t=1625)、[▶ 30:08](https://youtu.be/LZ-zbLFOl3g?t=1808)）：球面的邊界條件事實上是**連接條件**，因為它連接到球外。先把球內、球外的表達式分別搞定；看連接條件時就「非放在一起看不可了，沒辦法分開了」。

### 3.3 連接條件一：電位連續

[▶ 27:36](https://youtu.be/LZ-zbLFOl3g?t=1656)

再次強調：靜電位本身必須處處連續，因為物理量不會發散（第 038 集 §6）。所以在球面上，「廢話，當然也要連續」（[▶ 35:40](https://youtu.be/LZ-zbLFOl3g?t=2140)）：

$$
V^{\text{內}}\left(R, \theta\right) = V^{\text{外}}\left(R, \theta\right)\ \Longrightarrow\ \sum_\ell A_\ell R^\ell P_\ell = \sum_\ell\frac{B_\ell}{R^{\ell + 1}}P_\ell
$$

$P_\ell$ 線性獨立，對應項係數相等（[▶ 36:10](https://youtu.be/LZ-zbLFOl3g?t=2170)）：

$$
B_\ell = A_\ell R^{2\ell + 1}
$$

$B$ 系列通通表示成 $A$ 系列的函數。只剩 $A$ 系列還沒決定——因為還有一個連接條件沒用：球面上擺放的面電荷 $\sigma\left(\theta\right)$（[▶ 36:41](https://youtu.be/LZ-zbLFOl3g?t=2201)）。

### 3.4 連接條件二：電場垂直分量的跳躍

[▶ 37:14](https://youtu.be/LZ-zbLFOl3g?t=2234)

第二章最後面的界面連接條件在這裡派上用場（第 028 集）。注意這不是金屬球，**無所謂靜電平衡**，沒有「導體內靜電場為零」這回事（[▶ 28:37](https://youtu.be/LZ-zbLFOl3g?t=1717)、[▶ 29:08](https://youtu.be/LZ-zbLFOl3g?t=1748)）。靜電場的垂直分量不連續：

$$
E_\perp^{\text{外}} - E_\perp^{\text{內}} = \frac{\sigma}{\epsilon_0}
$$

**哪個分量垂直於界面？**（[▶ 37:56](https://youtu.be/LZ-zbLFOl3g?t=2276)–[▶ 39:29](https://youtu.be/LZ-zbLFOl3g?t=2369)）原點設在球心，界面是球面，垂直於界面的就是**徑向**分量 $E_r$。球座標取負梯度：$E_r = -\dfrac{\partial V}{\partial r}$，$E_\theta = -\dfrac{1}{r}\dfrac{\partial V}{\partial\theta}$ 是平行分量；$\phi$ 方向因為軸對稱沒有作用。所以：

$$
-\frac{\partial V^{\text{外}}}{\partial r}\bigg|_{r=R} + \frac{\partial V^{\text{內}}}{\partial r}\bigg|_{r=R} = \frac{\sigma\left(\theta\right)}{\epsilon_0}
$$

**計算**（[▶ 41:29](https://youtu.be/LZ-zbLFOl3g?t=2489)–[▶ 43:07](https://youtu.be/LZ-zbLFOl3g?t=2587)）：假設可以逐項偏微（條件有配合）。

- 外：$V^{\text{外}} = \sum A_\ell R^{2\ell + 1}r^{-\left(\ell + 1\right)}P_\ell$，$\dfrac{\partial V^{\text{外}}}{\partial r}\Big|_{R} = -\sum\left(\ell + 1\right)A_\ell R^{\ell - 1}P_\ell$。偏微沒有動到 $\theta$ 的部分，$P_\ell$ 還掛著。
- 內：$\dfrac{\partial V^{\text{內}}}{\partial r}\Big|_{R} = \sum\ell A_\ell R^{\ell - 1}P_\ell$。$\ell = 0$ 那項是 0，等同從 $\ell = 1$ 開始加。

負負得正，加在一起（[▶ 45:26](https://youtu.be/LZ-zbLFOl3g?t=2726)–[▶ 47:00](https://youtu.be/LZ-zbLFOl3g?t=2820)）；$\ell = 0$ 那項先單獨提出來（$B_0 = A_0 R$，所以是 $A_0/R$）：

$$
\frac{\sigma\left(\theta\right)}{\epsilon_0} = \frac{A_0}{R} + \sum_{\ell=1}^{\infty}\left(2\ell + 1\right)A_\ell R^{\ell - 1}P_\ell\left(\cos\theta\right) = \sum_{\ell=0}^{\infty}\left(2\ell + 1\right)A_\ell R^{\ell - 1}P_\ell\left(\cos\theta\right)
$$

（$\left(\ell + 1\right) + \ell = 2\ell + 1$；$R^{2\ell + 1}$ 和 $R^{\ell + 2}$ 消掉剩 $R^{\ell - 1}$。）

### 3.5 用正交性求 A，寫出定解

[▶ 47:30](https://youtu.be/LZ-zbLFOl3g?t=2850)

利用兩件事（[▶ 47:30](https://youtu.be/LZ-zbLFOl3g?t=2850)、[▶ 48:00](https://youtu.be/LZ-zbLFOl3g?t=2880)）：勒讓得多項式兩兩正交；以及約定 $P_\ell\left(1\right) = 1$ 決定了 $\int P_\ell^2$ 的值：

$$
\int_{-1}^{1}P_\ell\left(x\right)P_{\ell'}\left(x\right)dx = \frac{2}{2\ell + 1}\delta_{\ell\ell'}
$$

兩邊乘 $P_{\ell'}\left(\cos\theta\right)$（$\ell'$ 我來指定）、對 $\cos\theta$ 積分。左邊 $\sigma$ 給定已知，積分原則上可以做（[▶ 48:32](https://youtu.be/LZ-zbLFOl3g?t=2912)、[▶ 49:04](https://youtu.be/LZ-zbLFOl3g?t=2944)）：

- **選 $\ell' = 0$**：$P_0 = 1$，$\dfrac{1}{\epsilon_0}\displaystyle\int_{-1}^{1}\sigma\,d\left(\cos\theta\right) = \frac{2A_0}{R}$，所以 $A_0 = \dfrac{R}{2\epsilon_0}\displaystyle\int_{-1}^{1}\sigma\,d\left(\cos\theta\right)$（[▶ 50:23](https://youtu.be/LZ-zbLFOl3g?t=3023)、[▶ 51:03](https://youtu.be/LZ-zbLFOl3g?t=3063)）。
- **選 $\ell' \ge 1$**：常數項的積分是 0，只有 $\ell = \ell'$ 存活，$2\ell + 1$ 和 $\frac{2}{2\ell + 1}$ 消掉（[▶ 51:36](https://youtu.be/LZ-zbLFOl3g?t=3096)）：

> **例題七的定解**（[▶ 52:27](https://youtu.be/LZ-zbLFOl3g?t=3147)–[▶ 54:03](https://youtu.be/LZ-zbLFOl3g?t=3243)）
> $$
> A_\ell = \frac{1}{2\epsilon_0 R^{\ell - 1}}\int_{-1}^{1}\sigma\left(\theta\right)P_\ell\left(\cos\theta\right)d\left(\cos\theta\right)\qquad \left(\ell = 0, 1, 2, \dots\right)
> $$
> $$
> V^{\text{內}} = \sum_{\ell=0}^{\infty}A_\ell r^\ell P_\ell\left(\cos\theta\right)\ \left(r \le R\right),\qquad V^{\text{外}} = \sum_{\ell=0}^{\infty}\frac{A_\ell R^{2\ell + 1}}{r^{\ell + 1}}P_\ell\left(\cos\theta\right)\ \left(r \ge R\right)
> $$
> 取負梯度就得到球內、球外的靜電場。（$\ell = 0$ 的式子和一般式一致，老師分開寫。）

「不好意思，這個課時間超過了，下課休息。」

【課本補充】Griffiths Example 3.9（pp. 147–149）同一題：Eq. (3.81) $B_l = A_l R^{2l + 1}$；Eq. (3.82) 用的是 Eq. (2.36) $\dfrac{\partial V_{\text{out}}}{\partial r} - \dfrac{\partial V_{\text{in}}}{\partial r} = -\dfrac{1}{\epsilon_0}\sigma_0$；Eq. (3.84) $A_l = \dfrac{1}{2\epsilon_0 R^{l - 1}}\displaystyle\int_0^\pi\sigma_0\left(\theta\right)P_l\left(\cos\theta\right)\sin\theta\,d\theta$，與本集一致。課本並算了 $\sigma_0 = k\cos\theta$ 的特例：只有 $A_1 = \dfrac{k}{3\epsilon_0}$，球內 $V = \dfrac{k}{3\epsilon_0}r\cos\theta$（均勻場）、球外 $V = \dfrac{kR^3}{3\epsilon_0}\dfrac{\cos\theta}{r^2}$（Eqs. (3.85)–(3.87)）；取 $k = 3\epsilon_0 E_0$ 就是例題六的感應電荷，球內場 $-E_0\vec{e}_z$ 剛好抵消外場（第 043 集 §4）。

---

## 4. 一頁速查表

### 習題 3.21

| 項目 | 內容 | 關鍵一步 |
|---|---|---|
| 無窮遠 | $V \to -E_0 r\cos\theta + \frac{Q}{4\pi\epsilon_0 r} + C$ | 遠看像點電荷 $Q$；**保留趨向零的項的形式** |
| 係數 | $A_0 = C$，$A_1 = -E_0$，$B_0 = \frac{Q}{4\pi\epsilon_0}$，$B_1 = E_0 R^3$，其餘 0 | $P_\ell$ 是基底，對應項係數相等 |
| 自由度 | $V_0 = C + \frac{Q}{4\pi\epsilon_0 R}$ | 兩個常數只有一個自由 |
| 結果 | $V = C - E_0\left(r - \frac{R^3}{r^2}\right)\cos\theta + \frac{Q}{4\pi\epsilon_0 r}$ | $Q = 0$ 回到例題六 |

### 例題七（Griffiths Ex. 3.9）

| 步驟 | 結果 | 關鍵一步 |
|---|---|---|
| 球內 | $\sum A_\ell r^\ell P_\ell$ | 原點不發散 |
| 球外 | $\sum B_\ell r^{-\left(\ell + 1\right)}P_\ell$ | 無窮遠 $V \to 0$ |
| 連接條件一 | $B_\ell = A_\ell R^{2\ell + 1}$ | 電位連續 |
| 連接條件二 | $\sum\left(2\ell + 1\right)A_\ell R^{\ell - 1}P_\ell = \sigma/\epsilon_0$ | $E_r^{\text{外}} - E_r^{\text{內}} = \sigma/\epsilon_0$，$E_r = -\partial_r V$ |
| 係數 | $A_\ell = \frac{1}{2\epsilon_0 R^{\ell - 1}}\int_{-1}^{1}\sigma P_\ell\,d\left(\cos\theta\right)$ | 正交性 + $\int P_\ell^2 = \frac{2}{2\ell + 1}$ |

| 觀念 | 內容 |
|---|---|
| 沒電荷卻有電場 | 電荷在區域的邊界上；有界區域不能盲套 Helmholtz 定理 |

---

## 5. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 完備性、基底、對應項係數相等 | 第 045 集（15-3 函數與向量） |
| 球外 $\sum B_\ell r^{-\left(\ell + 1\right)}P_\ell$、點電荷項 | 之後的多極展開 |

---

## 附：本集一句話總結

> **帶電 $Q$ 的金屬球放進均勻場，只要在無窮遠的邊界條件多保留一項 $\frac{Q}{4\pi\epsilon_0 r}$，答案就是例題六再加點電荷電位；絕緣球面給定 $\sigma\left(\theta\right)$ 時，球內留 $A_\ell$、球外留 $B_\ell$，用「電位連續」得 $B_\ell = A_\ell R^{2\ell + 1}$，用「$E_r$ 跳 $\sigma/\epsilon_0$」加正交性得 $A_\ell = \frac{1}{2\epsilon_0 R^{\ell - 1}}\int\sigma P_\ell\,d\left(\cos\theta\right)$。**

---

## ⚠️ 待確認清單

（本集無待確認項。）

---

*筆記依據中興大學物理系「電磁學（一）」15-2 錄影逐字稿（whisper large-v3-turbo，54:25）與課本 Griffiths Introduction to Electrodynamics 4th Ed. §3.3.2 Examples 3.8–3.9、Problem 3.21 整理。*
