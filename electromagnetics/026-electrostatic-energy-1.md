---
course: 電磁學（一）（中興大學物理系）
episode: 26
lecture: 電磁學（一）9-2 靜電荷分布的靜電勢能
date: 2020-11-03（YouTube 上傳日）
video: https://youtu.be/Bb8iI-qQKOQ
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §2.4.1–2.4.2（pp. 91–93，Eqs. 2.38–2.42）（PDF pp. 110–112）
---

# 第 26 集 · 電磁學（一）9-2：靜電荷分布的靜電勢能——精心設計的做功過程、無限緩慢的虛擬搬運、前兩步的功 [▶ 影片](https://youtu.be/Bb8iI-qQKOQ)

← 上一集：[025（電偶極）](025-electric-dipole.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[027（靜電荷分布的靜電勢能續）](027-electrostatic-potential-energy-2.md) →

> **課程**：電磁學（一）（Electromagnetism I），國立中興大學物理學系 — 第 26 集
> **講者**：中興大學物理系教授（姓名待確認，見第 001 集待確認清單）
> **來源**：YouTube 錄影逐字稿（50:59，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §2.4（SI 單位制）
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課堂討論】` 講者問、學生答
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：「靜電荷分布」→ 靜電和分布／靜電核分布、「密度函數」→ 密度反數、「能量守恆」→ 能量走横／能量守同、「負功」→ 复工、「功」→ 工／攻、「勢能」→ 視能／續能、「外力」→ 利用、「焦耳」→ 胶儿、「第 $i$ 個」→ DI個、「功能定理」→ 功能定理（功–動能定理）、「力」→ 粒、「物理意義」→ 物理液／物理第一、「靜電力」→ 進電力／停電力／静点力、「打散」→ 打算、「無窮大」→ 無窮打、「庫侖靜電定律」→ 庫倫靜電定義／酷仁静电定律、「初末態」→ 出莫態／出没態、「末態」→ 莫態、「就定位」→ 旧定位、「點電荷」→ 點點和／简介后（「第一個點電荷」）、「靜電場」→ 進場、「零正（$0^+$）」→ 临正、「王寶釧」→ 王宝川、「憑嘴巴」→ 平嘴巴、「$\epsilon_0$」→ Y0、「徑向」→ 近向、「球座標系」→ 求作表系、「草寫的 $\mathscr{r}$」→ 槽写的R、「$d\vec{r}$」→ D2／第二、「$\vec{r} - \vec{r}_1$」→ 2減21、「寫得有點擠」→ 写得有点起。`12:56–16:21`、`27:15–29:45` 為板書空檔的 whisper 靜音幻覺字幕（「中文字幕——YK」「請不吝點贊 訂閱 轉發」等），正文略過。

> 這一集問：**組合成一個靜電荷分佈，需要多少能量？**那就是它的**靜電勢能**。工具只有全宇宙能量守恆：外界對系統做的功 = 動能變化 + 勢能變化。單靠它分不出多少落在勢能上，所以要**精心設計做功過程**：外力只推第 $i$ 個點電荷，且時時刻刻和它受到的總靜電力**等大反向**，於是淨力為 0、動能不變，外力做的功全部變成勢能。靜電力是保守力，所以做功與過程無關，可以選最方便的過程：**一次只搬一個點電荷，無限緩慢地搬**（為了維持靜電狀態）。要花無窮長的時間？沒關係，這是**虛擬的理論分析**，不是真的做實驗。最後算出第一步 $W_1 = 0$、第二步 $W_2 = \dfrac{q_1 q_2}{4\pi\epsilon_0\left|\vec{r}_2 - \vec{r}_1\right|}$，第三步下節課講。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 靜電勢能的物理意義](#1-靜電勢能的物理意義)
- [2. 全宇宙能量守恆不夠用](#2-全宇宙能量守恆不夠用)
- [3. 精心設計做功過程：排除動能的干擾](#3-精心設計做功過程排除動能的干擾)
- [4. 保守力：做功只與初末態有關](#4-保守力做功只與初末態有關)
- [5. 一次搬一個，無限緩慢地搬](#5-一次搬一個無限緩慢地搬)
  - [5.1 搬運會動，動了就不是靜電](#51-搬運會動動了就不是靜電)
  - [5.2 要搬無窮長的時間？虛擬的理論分析](#52-要搬無窮長的時間虛擬的理論分析)
- [6. 分 N 步算總功](#6-分-n-步算總功)
- [7. 第一步：搬 q₁](#7-第一步搬-q₁)
- [8. 第二步：搬 q₂](#8-第二步搬-q₂)
- [9. 一頁速查表](#9-一頁速查表)
- [10. 與後續集數的連結](#10-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本（Griffiths 4th Ed.） |
|---|---|---|
| 靜電勢能 = 組合靜電荷分佈所需的能量 | [▶ 00:00](https://youtu.be/Bb8iI-qQKOQ?t=0) | §2.4.2（p. 92） |
| 全宇宙能量守恆；精心設計做功過程使 $\Delta K = 0$ | [▶ 01:32](https://youtu.be/Bb8iI-qQKOQ?t=92) | §2.4.1（pp. 91–92） |
| 保守力；一次搬一個、無限緩慢、虛擬分析 | [▶ 16:21](https://youtu.be/Bb8iI-qQKOQ?t=981) | §2.4.1–2.4.2 |
| 分 N 步；第一步 $W_1 = 0$；第二步 $W_2$ | [▶ 29:45](https://youtu.be/Bb8iI-qQKOQ?t=1785) | §2.4.2 Eq. (2.40)（p. 93） |

**記號**（本筆記自訂，板書寫法逐字稿聽不清）：$\vec{F}_{\text{ext}}$ 外界施加的力，$W_{\text{ext}}$ 外界做的功；$\vec{F}_i$ 第 $i$ 個點電荷受到其他 $N - 1$ 個點電荷的總靜電力。

---

## 1. 靜電勢能的物理意義

[▶ 00:00](https://youtu.be/Bb8iI-qQKOQ?t=0)

> **靜電勢能的物理意義**：組合成某一個靜電荷分佈所需要的能量。

靜電荷分佈可能是：

- **離散分佈**：$N$ 個點電荷，$q_1$ 處在位置 $\vec{r}_1$、$q_2$ 處在 $\vec{r}_2$、……、$q_N$ 處在 $\vec{r}_N$（[▶ 00:31](https://youtu.be/Bb8iI-qQKOQ?t=31)）。
- **連續分佈**：直接用靜電荷密度函數 $\rho\left(\vec{r}\right)$ 描述（[▶ 01:02](https://youtu.be/Bb8iI-qQKOQ?t=62)）。

從什麼狀態組合起來？從**全然打散**的狀態（[▶ 01:32](https://youtu.be/Bb8iI-qQKOQ?t=92)）。

---

## 2. 全宇宙能量守恆不夠用

[▶ 01:32](https://youtu.be/Bb8iI-qQKOQ?t=92)

探討的原則仍然不外乎**能量守恆定律**：全宇宙能量守恆。

- 要研究的是電荷系統，人為地把它畫出來。凡是不屬於它的部分就是**外界**：外界 = 整個宇宙減掉系統。一般外界遠遠大於系統（[▶ 02:02](https://youtu.be/Bb8iI-qQKOQ?t=122)）。
- 全宇宙能量守恆的意思：**外界對系統做的功 = 系統能量的變化**。做正功，系統能量升高那麼多；做負功，減少那麼多（[▶ 02:33](https://youtu.be/Bb8iI-qQKOQ?t=153)）。
- 系統的能量有兩大部分：動能 + 勢能（[▶ 03:04](https://youtu.be/Bb8iI-qQKOQ?t=184)）：

$$
W_{\text{ext}} = \int\vec{F}_{\text{ext}}\cdot d\vec{r} = \Delta E = \Delta K + \Delta U
$$

**問題**（[▶ 03:34](https://youtu.be/Bb8iI-qQKOQ?t=214)）：只用全宇宙能量守恆，而對做功的過程一無所知，話只能講到這裡為止。外界做的功有多少落在動能、多少落在勢能，不知道。例如外界做正功 10 焦耳，有多少焦耳變成動能的增加？不知道（[▶ 04:06](https://youtu.be/Bb8iI-qQKOQ?t=246)）。

現在有興趣的是點電荷系統的**勢能**（靜電勢能），所以必須**排除來自動能的干擾**：想辦法讓做功過程中 $\Delta K = 0$，$W_{\text{ext}}$ 就完全反映在 $\Delta U$ 上（[▶ 05:09](https://youtu.be/Bb8iI-qQKOQ?t=309)、[▶ 05:40](https://youtu.be/Bb8iI-qQKOQ?t=340)）。

---

## 3. 精心設計做功過程：排除動能的干擾

[▶ 06:11](https://youtu.be/Bb8iI-qQKOQ?t=371)

要做到這一點，必須進一步講究外界對系統做功過程的細節，**精心設計**一個做功過程（[▶ 06:41](https://youtu.be/Bb8iI-qQKOQ?t=401)）：

1. 系統有 $N$ 個點電荷 $q_1, q_2, \ldots, q_N$。
2. 外界的力 $\vec{F}_{\text{ext}}$ **只作用在第 $i$ 個點電荷身上**，推動它；其他點電荷用別的方法（不管什麼方法）**暫時固定不動**（[▶ 07:12](https://youtu.be/Bb8iI-qQKOQ?t=432)）。
3. 整個做功過程**時時刻刻**保持 $\vec{F}_{\text{ext}}$ 和第 $i$ 個點電荷受到其他 $N - 1$ 個點電荷的總靜電力 $\vec{F}_i$ **大小相等、方向相反**（[▶ 07:44](https://youtu.be/Bb8iI-qQKOQ?t=464)、[▶ 08:14](https://youtu.be/Bb8iI-qQKOQ?t=494)）：

$$
\vec{F}_{\text{ext}} = -\vec{F}_i
$$

**結果**（[▶ 08:45](https://youtu.be/Bb8iI-qQKOQ?t=525)）：

- 第 $i$ 個點電荷身上的總力時時刻刻是 0。它的**功–動能定理**本來是「動能變化 = 總力做的功」，現在右邊是 0，所以**動能不變**（[▶ 09:20](https://youtu.be/Bb8iI-qQKOQ?t=560)、[▶ 09:51](https://youtu.be/Bb8iI-qQKOQ?t=591)）。
- 其他 $N - 1$ 個被固定住，動能也是 0，不會變。
- 整個系統 $\Delta K = 0$（[▶ 10:22](https://youtu.be/Bb8iI-qQKOQ?t=622)）。

於是

$$
W_{\text{ext}} = \Delta U = \int\vec{F}_{\text{ext}}\cdot d\vec{r}_i = -\int\vec{F}_i\cdot d\vec{r}_i
$$

（推動的是第 $i$ 個點電荷，所以 $d\vec{r} = d\vec{r}_i$。）這樣就能探討點電荷系統勢能的性質和物理意義（[▶ 10:52](https://youtu.be/Bb8iI-qQKOQ?t=652)）。

**轉成微分式**（[▶ 11:24](https://youtu.be/Bb8iI-qQKOQ?t=684)）：勢能對第 $i$ 個點電荷位置向量 $\vec{r}_i$ 的三個分量取偏微分，加上負號，就得到第 $i$ 個點電荷受到其他 $N - 1$ 個點電荷的總靜電力：

$$
\vec{F}_i = -\nabla_i U,\qquad \nabla_i \equiv \vec{e}_x\frac{\partial}{\partial x_i} + \vec{e}_y\frac{\partial}{\partial y_i} + \vec{e}_z\frac{\partial}{\partial z_i}
$$

**要問的問題**（[▶ 11:55](https://youtu.be/Bb8iI-qQKOQ?t=715)）：把點電荷系統從 $N$ 個點電荷**整個打散**的狀態，組合成 $q_1$ 在 $\vec{r}_1$、……、$q_N$ 在 $\vec{r}_N$ 的狀態，需要多少能量？

- **打散**：任何兩個點電荷之間的距離都是正無窮大（[▶ 12:26](https://youtu.be/Bb8iI-qQKOQ?t=746)）。
- 在打散狀態，根據庫侖靜電定律，任何兩個點電荷之間的靜電力都是 0（[▶ 12:56](https://youtu.be/Bb8iI-qQKOQ?t=776)）。

---

## 4. 保守力：做功只與初末態有關

[▶ 16:21](https://youtu.be/Bb8iI-qQKOQ?t=981)

所需要的能量，就是做功過程中外界做的總功（[▶ 16:21](https://youtu.be/Bb8iI-qQKOQ?t=981)）。整個做功過程每一步都做到 $\vec{F}_{\text{ext}} = -\vec{F}_i$（[▶ 16:53](https://youtu.be/Bb8iI-qQKOQ?t=1013)）。

- **靜電力是保守力**（講過）。保守力做功與過程無關。
- $N - 1$ 個點電荷對第 $i$ 個點電荷的靜電力，依線性疊加原則，等於個別點電荷的靜電力之和；每一個都是保守力，加在一起還是保守力，加一個負號還是保守力（[▶ 17:25](https://youtu.be/Bb8iI-qQKOQ?t=1045)）。
- 所以 $\vec{F}_{\text{ext}}$ 也跟著是保守力，$W_{\text{ext}}$ **與過程無關，只與初末態有關**（[▶ 17:58](https://youtu.be/Bb8iI-qQKOQ?t=1078)）。

| 狀態 | 內容 |
|---|---|
| 初態 | 打散：任何兩個點電荷距離都是無窮遠 |
| 末態 | $q_1$ 位於 $\vec{r}_1$、$q_2$ 位於 $\vec{r}_2$、……、$q_N$ 位於 $\vec{r}_N$ |

【口頭】「太棒了。」做功量與過程無關，所以計算時可以**合法合理地投機取巧**：選一條對計算做功量最方便的過程（[▶ 18:59](https://youtu.be/Bb8iI-qQKOQ?t=1139)）。

---

## 5. 一次搬一個，無限緩慢地搬

[▶ 19:29](https://youtu.be/Bb8iI-qQKOQ?t=1169)

選取的過程：$N$ 個點電荷**按照順序一個一個搬運，一次只搬一個**。第一次把 $q_1$ 搬到就定位（$q_1$ 搬到 $\vec{r}_1$），接著把 $q_2$ 搬到就定位，……，第 $N$ 次把 $q_N$ 搬到就定位（[▶ 19:29](https://youtu.be/Bb8iI-qQKOQ?t=1169)）。

### 5.1 搬運會動，動了就不是靜電

[▶ 20:01](https://youtu.be/Bb8iI-qQKOQ?t=1201)

有一個問題要先解決：

- 被搬運的東西在搬運過程中要動。一動就**不是靜電情況**（[▶ 20:32](https://youtu.be/Bb8iI-qQKOQ?t=1232)）。
- 不是靜電情況，它受到的是電力，但不是靜電力。電力不見得是保守力：離開靜電情況後 $\nabla\times\vec{E} = -\partial\vec{B}/\partial t \neq \vec{0}$，不是保守力（[▶ 21:02](https://youtu.be/Bb8iI-qQKOQ?t=1262)）。
- 那剛才講了半天「是保守力、做功與過程無關」，不是自相矛盾嗎（[▶ 21:32](https://youtu.be/Bb8iI-qQKOQ?t=1292)）？

【口頭】老師板書一度把「靜電狀態」寫成「保守」，當場更正：「剛才寫的那個保守兩個字，我也不曉得怎麼會寫成那個樣子……是作為電荷系統處在靜電狀態。」（[▶ 22:04](https://youtu.be/Bb8iI-qQKOQ?t=1324)）

**妥協**（[▶ 22:37](https://youtu.be/Bb8iI-qQKOQ?t=1357)）：只能**無限緩慢**地搬運。搬運速度的大小是 $0^+$。

- 每個點電荷被搬運時，時時刻刻速度大小都是 $0^+$：這是**準靜電**（quasi-static）。$0^+$ 讓它等於 0，就是靜電（[▶ 23:07](https://youtu.be/Bb8iI-qQKOQ?t=1387)）。
- 一方面有搬運，另一方面系統處在靜電狀態。

### 5.2 要搬無窮長的時間？虛擬的理論分析

[▶ 23:07](https://youtu.be/Bb8iI-qQKOQ?t=1387)

新問題：第一個點電荷什麼時候能搬完？

- 一開始是打散狀態，第一個點電荷遠在天邊，被搬運的距離已經是無窮遠。速度有限的話，需要的時間已經是無窮長（[▶ 23:37](https://youtu.be/Bb8iI-qQKOQ?t=1417)）。
- 現在又要求無限緩慢，速度 $0^+$、距離無窮大，要花無限長的時間。「比宇宙的年齡還要長」（[▶ 24:07](https://youtu.be/Bb8iI-qQKOQ?t=1447)）。

【口頭】「比王寶釧等待薛平貴的過程還要長，那個才 18 年，那算什麼。」（[▶ 24:38](https://youtu.be/Bb8iI-qQKOQ?t=1478)）

**答案**（[▶ 24:38](https://youtu.be/Bb8iI-qQKOQ?t=1478)、[▶ 25:12](https://youtu.be/Bb8iI-qQKOQ?t=1512)）：

> 這是**虛擬**的事情，不是真的要做實驗，是在做**理論分析**。巧妙運用虛擬的本領，精心設想一個無限緩慢進行的做功過程。真的實驗要花無窮長時間才能做完，誰等你？但因為是虛擬的理論分析，無限緩慢的搬運沒有關係（[▶ 25:42](https://youtu.be/Bb8iI-qQKOQ?t=1542)）。

理論分析的目的，是了解電荷系統勢能的性質和物理意義：要證明它的物理意義就是「把點電荷系統從打散狀態組合成各點電荷就定位的狀態所需要的能量」（[▶ 26:13](https://youtu.be/Bb8iI-qQKOQ?t=1573)、[▶ 26:43](https://youtu.be/Bb8iI-qQKOQ?t=1603)）。

【課本補充】Griffiths §2.4.1（p. 91）同樣要求外力「恰好抵消電力」地緩慢推動試驗電荷（以免加速、多出動能），得 Eq. (2.38) $W = Q\left[V\left(\vec{b}\right) - V\left(\vec{a}\right)\right]$；從無窮遠搬來則是 Eq. (2.39) $W = QV\left(\vec{r}\right)$。

---

## 6. 分 N 步算總功

[▶ 29:45](https://youtu.be/Bb8iI-qQKOQ?t=1785)

一步只搬一個點電荷，無限緩慢地搬，每一步搬運過程中外力時時刻刻等於負的那個點電荷受到的總靜電力（[▶ 29:45](https://youtu.be/Bb8iI-qQKOQ?t=1785)）：

| 第 $k$ 步 | 搬運 | 外力 |
|---|---|---|
| 1 | $q_1$ 從無窮遠（全然打散）無限緩慢搬到 $\vec{r}_1$ | $\vec{F}_{\text{ext},1} = -\vec{F}_1$ |
| 2 | $q_2$ 從無窮遠搬到 $\vec{r}_2$（[▶ 30:15](https://youtu.be/Bb8iI-qQKOQ?t=1815)） | $\vec{F}_{\text{ext},2} = -\vec{F}_2$ |
| ⋮ | ⋮ | ⋮ |
| $N$ | $q_N$ 從無窮遠搬到 $\vec{r}_N$（[▶ 30:48](https://youtu.be/Bb8iI-qQKOQ?t=1848)） | $\vec{F}_{\text{ext},N} = -\vec{F}_N$ |

總功拆成 $N$ 步的總和（[▶ 31:22](https://youtu.be/Bb8iI-qQKOQ?t=1882)）：

$$
W_{\text{ext}} = W_{\text{ext},1} + W_{\text{ext},2} + W_{\text{ext},3} + \cdots + W_{\text{ext},N} = \Delta U
$$

**$\Delta U$ 是什麼**（[▶ 32:28](https://youtu.be/Bb8iI-qQKOQ?t=1948)）：數學符號 $\Delta$ 是變化量，末態減初態：

$$
\Delta U = U\left(\text{末態：}q_1\text{ 在 }\vec{r}_1, \ldots, q_N\text{ 在 }\vec{r}_N\right) - U\left(\text{初態：打散}\right)
$$

任何勢能函數的**絕對數值沒有物理意義，只有變化量才有**（第 [024](024-electrostatics-examples-6-7-8-9.md) 集 §2）。所以可以把初態（打散）的靜電勢能選成 0，公式寫起來比較簡潔（[▶ 33:37](https://youtu.be/Bb8iI-qQKOQ?t=2017)）：

$$
U\left(\text{打散}\right) \equiv 0\ \Longrightarrow\ U = W_{\text{ext}}
$$

每一步的計算原則都一樣，老師只示範前三步；懂了前三步，第四步到第 $N$ 步都懂（[▶ 34:12](https://youtu.be/Bb8iI-qQKOQ?t=2052)）。本集講完前兩步。

---

## 7. 第一步：搬 q₁

[▶ 34:43](https://youtu.be/Bb8iI-qQKOQ?t=2083)

- **初態**：打散。
- **末態**：$q_1$ 在 $\vec{r}_1$，其他（$q_2$ 到 $q_N$）仍然打散：兩兩相距正無窮遠，和 $q_1$ 也相距正無窮遠，因為它們都遠在天邊（[▶ 35:19](https://youtu.be/Bb8iI-qQKOQ?t=2119)）。
- **過程**：把 $q_1$ 從無窮遠搬到就定位，$\vec{F}_{\text{ext},1} = -\vec{F}_1$（[▶ 35:52](https://youtu.be/Bb8iI-qQKOQ?t=2152)）。

【課堂討論】（[▶ 36:24](https://youtu.be/Bb8iI-qQKOQ?t=2184)）老師問：整個搬運過程中，$q_1$ 受到其他 $N - 1$ 個點電荷的靜電力總和是多少？學生答：**零**。「很好。」（[▶ 36:54](https://youtu.be/Bb8iI-qQKOQ?t=2214)）

$$
\vec{F}_1 = \vec{0}\ \Longrightarrow\ \vec{F}_{\text{ext},1} = \vec{0}\ \Longrightarrow\ W_{\text{ext},1} = 0
$$

整個搬運過程根本不需要做功。

---

## 8. 第二步：搬 q₂

[▶ 38:08](https://youtu.be/Bb8iI-qQKOQ?t=2288)

- **初態**：第一步搬完後的末態——$q_1$ 已就定位，其他打散。
- **末態**：$q_1$ 在 $\vec{r}_1$、$q_2$ 在 $\vec{r}_2$，其他 $N - 2$ 個仍然打散（[▶ 39:41](https://youtu.be/Bb8iI-qQKOQ?t=2381)）。
- **過程**：$\vec{F}_{\text{ext},2} = -\vec{F}_2$。

**$q_1$ 怎麼固定住？**（[▶ 39:08](https://youtu.be/Bb8iI-qQKOQ?t=2348)）不要擔心，因為不是真的做實驗，是虛擬的理論分析。

【口頭】「理論分析的時候，虛擬的時候只要出一張嘴巴，那個被固定住了就行了，做實驗的人去煩惱……事實上不是出一張嘴巴，你們要動腦筋的，不能只憑嘴巴。」（[▶ 39:08](https://youtu.be/Bb8iI-qQKOQ?t=2348)、[▶ 39:41](https://youtu.be/Bb8iI-qQKOQ?t=2381)）

### Step 1：$q_2$ 受到的總靜電力

[▶ 40:17](https://youtu.be/Bb8iI-qQKOQ?t=2417)

第二步整個過程中，$q_3, q_4, \ldots, q_N$ 仍然遠在天邊，和 $q_1$、$q_2$ 都相距無窮遠，根據庫侖靜電定律，它們對 $q_2$ 的靜電力通通是 0（[▶ 40:47](https://youtu.be/Bb8iI-qQKOQ?t=2447)）。所以 $\vec{F}_2$ 只有來自 $q_1$ 的靜電力：

$$
\vec{F}_2 = \vec{F}_{21} = \frac{1}{4\pi\epsilon_0}\frac{q_2 q_1\left(\vec{r} - \vec{r}_1\right)}{\left|\vec{r} - \vec{r}_1\right|^3}
$$

$\vec{r}$ 是搬運過程中 $q_2$ 所在的位置：從無窮遠走走走，最後到 $\vec{r}_2$（[▶ 41:49](https://youtu.be/Bb8iI-qQKOQ?t=2509)）。

$$
W_{\text{ext},2} = \int_{\infty}^{\vec{r}_2}\left(-\vec{F}_{21}\right)\cdot d\vec{r} = -\frac{q_2 q_1}{4\pi\epsilon_0}\int_{\infty}^{\vec{r}_2}\frac{\vec{r} - \vec{r}_1}{\left|\vec{r} - \vec{r}_1\right|^3}\cdot d\vec{r}
$$

$q_2$、$q_1$、$4\pi\epsilon_0$ 都是常數，拿出來（[▶ 42:26](https://youtu.be/Bb8iI-qQKOQ?t=2546)）。

### Step 2：選最方便的路徑

[▶ 43:31](https://youtu.be/Bb8iI-qQKOQ?t=2611)

$\vec{F}_{\text{ext},2} = -\vec{F}_2$ 是保守力，做功與過程無關，所以精心選一條最方便計算 $W_{\text{ext},2}$ 的路徑（[▶ 44:01](https://youtu.be/Bb8iI-qQKOQ?t=2641)）：

- 以 $q_1$ 所在的點為新的中心點，向 $q_2$ 的末位置 $\vec{r}_2$ 發出一條射線，無限延伸到無窮遠——那就是 $q_2$ 在初態的位置。
- $q_2$ 沿著這條射線**反方向**，從無窮遠搬到 $\vec{r}_2$（[▶ 44:31](https://youtu.be/Bb8iI-qQKOQ?t=2671)）。

### Step 3：換成以 q₁ 為原點的球座標

[▶ 45:32](https://youtu.be/Bb8iI-qQKOQ?t=2732)

- 把原點搬到 $q_1$ 所在的點，一切以它為原點看問題，建立三維球座標系。$\vec{e}_{\mathscr{r}}$ 是向外的徑向方向（[▶ 46:02](https://youtu.be/Bb8iI-qQKOQ?t=2762)）。
- 積分過程中 $d\vec{r}$ 是向心方向的小箭頭（[▶ 46:33](https://youtu.be/Bb8iI-qQKOQ?t=2793)）。
- 積分過程中 $\vec{r}_1$ 不變，所以 $d\vec{r} = d\left(\vec{r} - \vec{r}_1\right)$。
- $\vec{r} - \vec{r}_1$ 是相對 $q_1$ 所在點的相對位置向量，用草寫的 $\vec{\mathscr{r}}$ 取代（[▶ 47:03](https://youtu.be/Bb8iI-qQKOQ?t=2823)、[▶ 47:33](https://youtu.be/Bb8iI-qQKOQ?t=2853)）：

$$
\vec{\mathscr{r}} = \vec{r} - \vec{r}_1 = \mathscr{r}\,\vec{e}_{\mathscr{r}},\qquad d\vec{r} = d\vec{\mathscr{r}} = d\mathscr{r}\,\vec{e}_{\mathscr{r}}
$$

- 積分下限是無窮遠，上限是 $\left|\vec{r}_2 - \vec{r}_1\right|$（[▶ 48:04](https://youtu.be/Bb8iI-qQKOQ?t=2884)、[▶ 48:34](https://youtu.be/Bb8iI-qQKOQ?t=2914)）。

**方向對不對？**（[▶ 49:08](https://youtu.be/Bb8iI-qQKOQ?t=2948)）$d\vec{r}$ 是向心，和 $\vec{e}_{\mathscr{r}}$ 反方向。但在積分式裡，下限 $\infty$、上限 $\left|\vec{r}_2 - \vec{r}_1\right|$，積分過程中 $d\mathscr{r}$ 是**負**的，所以 $d\mathscr{r}\,\vec{e}_{\mathscr{r}}$ 和 $\vec{e}_{\mathscr{r}}$ 反方向，沒有錯。

### Step 4：積分

[▶ 49:40](https://youtu.be/Bb8iI-qQKOQ?t=2980)

$\vec{e}_{\mathscr{r}}\cdot\vec{e}_{\mathscr{r}} = 1$：

$$
W_{\text{ext},2} = -\frac{q_1 q_2}{4\pi\epsilon_0}\int_{\infty}^{\left|\vec{r}_2 - \vec{r}_1\right|}\frac{\vec{e}_{\mathscr{r}}\cdot\vec{e}_{\mathscr{r}}}{\mathscr{r}^2}d\mathscr{r} = -\frac{q_1 q_2}{4\pi\epsilon_0}\left[-\frac{1}{\mathscr{r}}\right]_{\infty}^{\left|\vec{r}_2 - \vec{r}_1\right|}
$$

負負得正，上限減下限；下限 $1/\infty = 0$（[▶ 50:10](https://youtu.be/Bb8iI-qQKOQ?t=3010)）：

> **第二步的功**
> $$
> W_{\text{ext},2} = \frac{1}{4\pi\epsilon_0}\frac{q_1 q_2}{\left|\vec{r}_2 - \vec{r}_1\right|}
> $$

**目前結果**（[▶ 50:10](https://youtu.be/Bb8iI-qQKOQ?t=3010)）：$W_{\text{ext},1} = 0$，$W_{\text{ext},2} = \dfrac{1}{4\pi\epsilon_0}\dfrac{q_1 q_2}{\left|\vec{r}_2 - \vec{r}_1\right|}$。第二步花時間講清楚了，第三步下節課接著講，「那就簡單了」（[▶ 50:41](https://youtu.be/Bb8iI-qQKOQ?t=3041)）。

【課本補充】Griffiths §2.4.2（pp. 92–93）用同樣「一個一個從無窮遠搬來」的方式：第一個 $W_1 = 0$；第二個 $W_2 = q_2 V_1\left(\vec{r}_2\right) = \dfrac{1}{4\pi\epsilon_0}q_2\left(\dfrac{q_1}{\mathscr{r}_{12}}\right)$；接著得 Eq. (2.40) $W = \dfrac{1}{4\pi\epsilon_0}\displaystyle\sum_{i=1}^{n}\sum_{j>i}\frac{q_i q_j}{\mathscr{r}_{ij}}$、Eq. (2.41)（雙重求和乘 $\frac{1}{2}$）、Eq. (2.42) $W = \frac{1}{2}\sum q_i V\left(\vec{r}_i\right)$。課本直接用 $W = QV$（Eq. (2.39)），老師則明確選了徑向路徑把線積分做出來。

---

## 9. 一頁速查表

| 觀念 | 內容 | 關鍵一步 |
|---|---|---|
| 靜電勢能的物理意義 | 從全然打散組合成該靜電荷分佈所需的能量 | 取 $U\left(\text{打散}\right) = 0$ |
| 全宇宙能量守恆 | $W_{\text{ext}} = \Delta K + \Delta U$ | 單靠它分不出 $\Delta K$、$\Delta U$ 各多少 |
| 精心設計的做功過程 | 外力只推第 $i$ 個，其他固定；$\vec{F}_{\text{ext}} = -\vec{F}_i$ | 淨力 0 → 功–動能定理 → $\Delta K = 0$ → $W_{\text{ext}} = \Delta U$ |
| 微分式 | $\vec{F}_i = -\nabla_i U$ | $\Delta U = -\int\vec{F}_i\cdot d\vec{r}_i$ |
| 保守力 | 靜電力疊加、加負號仍是保守力 | 做功只與初末態有關 → 可選最方便的過程 |
| 準靜電 | 無限緩慢搬運（速度 $0^+$） | 動了就不是靜電、電力不保守；$0^+$ → 靜電 |
| 無窮長時間 | 虛擬的理論分析，不是實驗 | — |
| 第一步 | $W_{\text{ext},1} = 0$ | 其他電荷都在無窮遠，$\vec{F}_1 = \vec{0}$ |
| 第二步 | $W_{\text{ext},2} = \dfrac{1}{4\pi\epsilon_0}\dfrac{q_1 q_2}{\left|\vec{r}_2 - \vec{r}_1\right|}$ | 只有 $q_1$ 的力；以 $q_1$ 為原點，沿徑向射線從 $\infty$ 搬入；$d\vec{r} = d\mathscr{r}\,\vec{e}_{\mathscr{r}}$，$d\mathscr{r} < 0$ |

---

## 10. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 第三步到第 $N$ 步、總靜電勢能公式（雙重求和） | 第 027 集（9-3 靜電荷分布的靜電勢能續） |
| 連續分佈的靜電勢能、以電場表示的能量 | 第 027 集起（Griffiths §2.4.3） |
| 準靜電、無限緩慢的虛擬過程 | 之後的電容、導體能量 |

---

## 附：本集一句話總結

> **靜電勢能是組合靜電荷分佈所需的能量；為了排除動能干擾，讓外力時時刻刻抵消總靜電力、一次搬一個、無限緩慢地（虛擬地）從無窮遠搬來，保守力讓做功只看初末態——第一步不用做功，第二步做功 $\dfrac{q_1 q_2}{4\pi\epsilon_0\left|\vec{r}_2 - \vec{r}_1\right|}$。**

---

## ⚠️ 待確認清單

（無）

---

*筆記依據中興大學物理系「電磁學（一）」9-2 錄影逐字稿（whisper large-v3-turbo，50:59）與課本 Griffiths Introduction to Electrodynamics 4th Ed. §2.4.1–2.4.2 整理。*
