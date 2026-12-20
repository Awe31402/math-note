---
course: 電磁學（一）（中興大學物理系）
episode: 28
lecture: 電磁學（一）10-1 界面上的連接條件
date: 2020-11-17（YouTube 上傳日）
video: https://youtu.be/D-sgvZ1dn0Q
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §2.3.5（pp. 88–90，Eqs. 2.31–2.33）、Example 2.9 與 Problem 2.34（p. 95）（PDF pp. 107–109, 114）
---

# 第 28 集 · 電磁學（一）10-1：界面上的連接條件——更正第 025 集、兩個習題、乾電池與兩種打散、靜電場垂直與平行分量的連接條件 [▶ 影片](https://youtu.be/D-sgvZ1dn0Q)

← 上一集：[027（靜電荷分布的靜電勢能續）](027-electrostatic-potential-energy-2.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[029（導體的性質）](029-properties-of-conductors.md) →

> **課程**：電磁學（一）（Electromagnetism I），國立中興大學物理學系 — 第 28 集
> **講者**：中興大學物理系教授（姓名待確認，見第 001 集待確認清單）
> **來源**：YouTube 錄影逐字稿（56:35，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §2.3.5、§2.4（SI 單位制）
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：「泰勒展開」→ 態勒展開、「括號」→ 挖號、「絕對值」→ 绝对区、「9-1」→ 9G 1、「電偶極」→ 电偶棋、「負梯度」→ 副梯柱／复梯度、「$-\vec{e}_z$」→ Food Easy、「負號」→ 符号、「電路機」→ 電偶極、「無限」→ 无线、「正圓球殼」→ 正元球壳、「殼」→ 核、「微分形式」→ 维分形式、「$\epsilon_0$」→ Y0／1分0、「旋度」→ 旋渠、「收尾」→ 截住掉、「靜電荷」→ 静电课、「焦耳」→ 胶儿／交二／脚尔／娇儿、「負號」→ 负报、「打散」→ 打算、「就定位」→ 旧定位、「點電荷」→ 点点和／点变和、「正功」→ 正宫、「乾電池」→ 干键石／单电池、「小蜜蜂麥克風」→ 蓝达麦克风、「抽屜」→ 抽氣、「連續」→ 連式、「半徑」→ 弹径、「實心」→ 实心、「體電荷密度」→ 体贱和密度、「$U$」→ 大优化、「式子」→ 诗词、「$\frac{3}{20}$」→ 二十分之三、「不等式」→ 不等時、「主題」→ 此題、「靜電場」→ 鏡面場／靜電廠、「介質」→ 戒指、「假使」→ 设施、「交界面」→ 胶界面、「向量場」→ 上量场、「二維」→ 两回、「高度 $h$」→ 小N區、「面積 $A$」→ 大V、「代數和」→ 代數核、「零正」→ 临正／临阵、「$\vec{E}$」→ 1、「$\vec{E}_2$」→ 12／E2-、「上緣」→ 上元、「外法線」→ 外发线、「順序」→ 顺势、「面電荷密度」→ 面电和密度、「長是 $l$」→ 尝试小L、「取值」→ 去置、「垂直」→ 推直。`20:38–22:31`、`25:36–26:06`、`28:39–30:07`、`43:02–43:58` 為板書空檔的 whisper 靜音幻覺字幕（「谢谢观看」、一長串數字等），正文略過。

> 這一集先處理三件小事：**更正第 025 集**（泰勒展開的次方符號、理想電偶極電場的一個 $-\vec{e}_z$），出**兩個習題**（用 Delta 函數寫電荷密度並驗證高斯定律；兩種方法算球殼與實心球的靜電勢能），並收尾靜電勢能：**乾電池**就是把能量存進「就定位」狀態，以及離散和連續的「打散」為什麼不一樣。接著進入本集主題——**靜電場在界面上某一點的連接條件**。在 P 點取切平面，把高斯定律積分形式「巧妙地」用在橫跨界面的扁圓柱上，得**垂直分量**的連接條件 $E_{2\perp} - E_{1\perp} = \sigma/\epsilon_0$；把 $\oint\vec{E}\cdot d\vec{r} = 0$ 用在橫跨界面的小長方形迴路上，得**平行分量**一定連續 $\vec{E}_{1\parallel} = \vec{E}_{2\parallel}$。兩次都要**先取高度 $\to 0^+$，再取面積（長度）$\to 0^+$**，順序不可以顛倒。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 開場更正第 025 集](#1-開場更正第-025-集)
- [2. 習題一：用 Delta 函數寫電荷密度](#2-習題一用-delta-函數寫電荷密度)
- [3. 靜電勢能的小尾巴](#3-靜電勢能的小尾巴)
  - [3.1 束縛態與乾電池](#31-束縛態與乾電池)
  - [3.2 離散的打散與連續的打散不一樣](#32-離散的打散與連續的打散不一樣)
  - [3.3 習題二：球殼與實心球的靜電勢能](#33-習題二球殼與實心球的靜電勢能)
- [4. 界面上的連接條件：設定](#4-界面上的連接條件設定)
- [5. 垂直分量的連接條件](#5-垂直分量的連接條件)
- [6. 平行分量的連接條件](#6-平行分量的連接條件)
- [7. 一頁速查表](#7-一頁速查表)
- [8. 與後續集數的連結](#8-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本（Griffiths 4th Ed.） |
|---|---|---|
| 更正第 025 集（9-1） | [▶ 00:00](https://youtu.be/D-sgvZ1dn0Q?t=0) | — |
| 習題一：用 $\delta$ 寫 $\rho$，驗證 $\nabla\cdot\vec{E} = \rho/\epsilon_0$、$\nabla\times\vec{E} = \vec{0}$ | [▶ 02:33](https://youtu.be/D-sgvZ1dn0Q?t=153) | — |
| 靜電勢能收尾：束縛態、乾電池、兩種打散 | [▶ 04:35](https://youtu.be/D-sgvZ1dn0Q?t=275) | §2.4.4（pp. 96–98） |
| 習題二：球殼與實心球的 $U$ | [▶ 15:59](https://youtu.be/D-sgvZ1dn0Q?t=959) | Example 2.9、Problem 2.34（p. 95） |
| 界面上的連接條件：設定 | [▶ 22:31](https://youtu.be/D-sgvZ1dn0Q?t=1351) | §2.3.5（p. 88） |
| 垂直分量：扁圓柱高斯面 | [▶ 30:07](https://youtu.be/D-sgvZ1dn0Q?t=1807) | Eq. (2.31)（p. 89） |
| 平行分量：小長方形迴路 | [▶ 43:58](https://youtu.be/D-sgvZ1dn0Q?t=2638) | Eq. (2.32)–(2.33)（p. 89） |

---

## 1. 開場更正第 025 集

[▶ 00:00](https://youtu.be/D-sgvZ1dn0Q?t=0)

教學影片 9-1（第 [025](025-electric-dipole.md) 集）有兩處要修正：

1. **泰勒展開的次方符號**（9-1 約 11:40–12:00）：講真實電偶極遠處的近似靜電位時，做 $\left(1 + x\right)^{\square}$ 的泰勒展開（$x$ 是小參數）。當時次方是用小 $r$ 代表，不好：會和 $\dfrac{1}{r}$ 的 $r$（位置向量的絕對值，距離）搞混。改成別的符號，例如方塊 $\square$；在我們的例子裡 $\square = -\dfrac{1}{2}$（[▶ 00:30](https://youtu.be/D-sgvZ1dn0Q?t=30)、[▶ 01:01](https://youtu.be/D-sgvZ1dn0Q?t=61)）。
2. **理想電偶極電場的符號**（9-1 約 50–54 分鐘，那天上課超時）：理想電偶極在空間中任何一點（不一定是遠處）的靜電位取負梯度得靜電場時，有一部分應該是 $-\vec{e}_z$，課堂上寫成 $+\vec{e}_z$；連帶下一個表達式也要改成負號。好幾個學生已經指出來（[▶ 01:32](https://youtu.be/D-sgvZ1dn0Q?t=92)、[▶ 02:02](https://youtu.be/D-sgvZ1dn0Q?t=122)）。

（第 025 集筆記 §4 已寫成更正後的 $\vec{E} = \dfrac{1}{4\pi\epsilon_0 r^3}\left(3p\cos\theta\,\vec{e}_r - p\,\vec{e}_z\right)$，泰勒展開的次方也已用 $\alpha$ 表示。）

> **思考題**（[▶ 02:02](https://youtu.be/D-sgvZ1dn0Q?t=122)）：前面那個 $V_{\text{理想}}$ 的表達式不需要修正。為什麼這些表達式是理想電偶極在空間中**任何一點**（不一定是遠處）所產生靜電位和靜電場的**確切**表達式？

> 以下**不是逐字稿內容**，是依第 025 集的定義推論的答法：真實電偶極的展開中，被丟掉的高階項正比於 $\left(d/r\right)^n$（$n \geq 1$）乘上 $qd = p$。理想電偶極是 $d\to 0^+$、$q\to\infty$、$p = qd$ 固定的極限：對任何 $r > 0$，$d/r\to 0$，高階項全部嚴格為 0。所以「遠處近似」在理想電偶極變成「處處確切」（$r = 0$ 除外）。

---

## 2. 習題一：用 Delta 函數寫電荷密度

[▶ 02:33](https://youtu.be/D-sgvZ1dn0Q?t=153)

這個習題應該在前面就給，忘了給，趕快補（[▶ 02:33](https://youtu.be/D-sgvZ1dn0Q?t=153)）。講靜電學例題時至少講過三種情況：

1. 無限長直線，均勻布滿靜電荷，線電荷密度 $\lambda$；
2. 無限延伸的平面（例如 $xy$ 平面），面電荷密度 $\sigma$；
3. 半徑 $R$ 的正圓球殼，殼上面電荷密度 $\sigma$（[▶ 03:03](https://youtu.be/D-sgvZ1dn0Q?t=183)）。

> **習題**（考驗對 Delta 函數有多熟悉、能不能運用）（[▶ 03:33](https://youtu.be/D-sgvZ1dn0Q?t=213)、[▶ 04:05](https://youtu.be/D-sgvZ1dn0Q?t=245)）：
> 1. 寫下這三種情況中靜電荷密度 $\rho\left(\vec{r}\right)$ 的空間分佈表達式——勢必要用到 Delta 函數。
> 2. 驗證例題中用兩三種方法求出的靜電場，是否滿足高斯定律微分形式 $\nabla\cdot\vec{E} = \rho/\epsilon_0$（$\rho$ 用第 1 小題寫出的）。
> 3. 驗證它是不是真的靜電場：$\nabla\times\vec{E} = \vec{0}$。

> 以下**不是逐字稿內容**，是依第 013、014 集的 Delta 函數性質推論的參考答案：
>
> | 情況 | $\rho\left(\vec{r}\right)$ | 驗證 $\nabla\cdot\vec{E}$ 的關鍵一步 |
> |---|---|---|
> | 平面 | $\sigma\,\delta\left(z\right)$ | $\vec{E} = \dfrac{\sigma}{2\epsilon_0}\mathrm{sgn}\left(z\right)\vec{e}_z$，$\dfrac{d}{dz}\mathrm{sgn}\left(z\right) = 2\delta\left(z\right)$ ⇒ $\nabla\cdot\vec{E} = \dfrac{\sigma\,\delta\left(z\right)}{\epsilon_0}$ |
> | 球殼 | $\sigma\,\delta\left(r - R\right)$ | $\vec{E} = \dfrac{Q}{4\pi\epsilon_0 r^2}\Theta\left(r - R\right)\vec{e}_r$，$\dfrac{1}{r^2}\dfrac{d}{dr}\left(r^2 E_r\right) = \dfrac{Q\,\delta\left(r - R\right)}{4\pi\epsilon_0 R^2} = \dfrac{\sigma\,\delta\left(r - R\right)}{\epsilon_0}$ |
> | 直線（$z$ 軸） | $\lambda\,\delta\left(x\right)\delta\left(y\right) = \dfrac{\lambda\,\delta\left(s\right)}{2\pi s}$ | $\vec{E} = \dfrac{\lambda}{2\pi\epsilon_0 s}\vec{e}_s$；$s \neq 0$ 時散度為 0，在 $z$ 軸上是二維版的 $\nabla\cdot\left(\vec{e}_s/s\right) = 2\pi\delta\left(x\right)\delta\left(y\right)$ |
>
> （$\Theta$ 是步階函數。）三個電場都只有沿對稱方向、只依賴一個座標的分量，旋度為 0。

---

## 3. 靜電勢能的小尾巴

[▶ 04:35](https://youtu.be/D-sgvZ1dn0Q?t=275)

上次（第 [027](027-electrostatic-potential-energy-2.md) 集）講靜電荷分佈的靜電勢能還有一些小尾巴，尤其是它的意義。

### 3.1 束縛態與乾電池

[▶ 04:35](https://youtu.be/D-sgvZ1dn0Q?t=275)

**例一（複習）**：離散情況，$U\left(\text{就定位}\right) - U\left(\text{打散}\right) = -10\ \text{J}$（[▶ 05:06](https://youtu.be/D-sgvZ1dn0Q?t=306)）。

- 負號帶來困擾的話，顛倒過來：$U\left(\text{打散}\right) - U\left(\text{就定位}\right) = +10\ \text{J}$（[▶ 05:38](https://youtu.be/D-sgvZ1dn0Q?t=338)）。
- 從打散走到就定位叫**組合**；反過來就是**打散**。顛倒後，就定位變成初態、打散變成末態：外界要把它打散，必須**輸入正能量**（[▶ 06:09](https://youtu.be/D-sgvZ1dn0Q?t=369)）。
- 所以這個狀態是**束縛態**：喜歡合在一起，不喜歡分開；外界要把它分開必須輸入正能量（[▶ 06:41](https://youtu.be/D-sgvZ1dn0Q?t=401)）。

**例二**：$U\left(\text{就定位}\right) - U\left(\text{打散}\right) = +10\ \text{J}$（[▶ 07:11](https://youtu.be/D-sgvZ1dn0Q?t=431)）。

- 打散是初態、就定位是末態（老師一度說反，「我怎麼這樣子精神顛倒」，馬上更正）。從初態到末態是組合，要輸入正能量。
- 能量守恆：外界辛辛苦苦做的正功 10 焦耳，**儲存**在各點電荷就定位的狀態中，不會不翼而飛（[▶ 07:41](https://youtu.be/D-sgvZ1dn0Q?t=461)、[▶ 08:13](https://youtu.be/D-sgvZ1dn0Q?t=493)）。目的是等將來需要時把它拿出來。
- 為什麼能量不會走開？將來怎麼釋放？**條件配合得恰當**（[▶ 08:43](https://youtu.be/D-sgvZ1dn0Q?t=523)）。

【口頭】**乾電池**（[▶ 08:43](https://youtu.be/D-sgvZ1dn0Q?t=523)–[▶ 13:27](https://youtu.be/D-sgvZ1dn0Q?t=807)）：

- 製作乾電池的原理，說穿了就是從打散的狀態走到就定位的狀態（[▶ 09:13](https://youtu.be/D-sgvZ1dn0Q?t=553)）。真正製作很複雜，要顧及許多技術性問題，無非是希望提高效率；提高能量使用的效率也牽涉到很深刻的**熱力學第二定律**，但這門課不負責講（[▶ 09:45](https://youtu.be/D-sgvZ1dn0Q?t=585)）。
- 手機充電、所有需要充電的電器，背後的道理都是這個（[▶ 10:17](https://youtu.be/D-sgvZ1dn0Q?t=617)）。
- 日常說「電池裡面的電」，物理學的用語是**能量**（[▶ 10:48](https://youtu.be/D-sgvZ1dn0Q?t=648)）。
- 做好還沒用，能量為什麼不會釋放？條件沒有配合：沒接在電流回路上，電荷跑不出來（[▶ 11:18](https://youtu.be/D-sgvZ1dn0Q?t=678)）。把正負極接在電流回路上，條件配合恰當，能量就釋放出來（[▶ 11:52](https://youtu.be/D-sgvZ1dn0Q?t=712)）。
- 乾電池放在抽屜裡一兩三年，會「漏電」略有損失：空氣有一點點導電性，不是百分之百絕緣（[▶ 12:25](https://youtu.be/D-sgvZ1dn0Q?t=745)）。所以真空包裝有好處；但大賣場的乾電池從來不做真空包裝——經濟考量，為了那一點點能量損失花大筆錢，不划算（[▶ 12:56](https://youtu.be/D-sgvZ1dn0Q?t=776)）。

### 3.2 離散的打散與連續的打散不一樣

[▶ 13:27](https://youtu.be/D-sgvZ1dn0Q?t=807)

**板書更正**（[▶ 13:57](https://youtu.be/D-sgvZ1dn0Q?t=837)）：連續情況不應該寫成離散的 $q_1$ 在 $\vec{r}_1$……，要直接寫 $\rho\left(\vec{r}\right)$。

上次從連續情況的某一個表達式（$\frac{\epsilon_0}{2}\int\left|\vec{E}\right|^2$）看出：

| 情況 | $U\left(\text{就定位}\right) - U\left(\text{打散}\right)$ |
|---|---|
| 離散 | 可能大於 0，也可能小於 0 |
| 連續 | 永遠大於（等於）0 |

**為什麼不同**（[▶ 14:27](https://youtu.be/D-sgvZ1dn0Q?t=867)）：兩種情況的「打散」是**不一樣的打散**。

- **離散的打散**：只是各點電荷兩兩之間距離正無窮遠，**每個點電荷本身保持完好**，沒有被打散。
- **連續的打散**：連每個點電荷本身也要打散——**徹底的打散**（[▶ 14:58](https://youtu.be/D-sgvZ1dn0Q?t=898)）。

所以兩者的 $U\left(\text{打散}\right)$ 不一樣：把一個選成 0，另一個就不是 0，小心（[▶ 15:28](https://youtu.be/D-sgvZ1dn0Q?t=928)）。離散情況的 $U\left(\text{打散}\right)$ 相對較高，減下去可能變負；連續情況的 $U\left(\text{打散}\right)$ 不只相對低，而且**相當低**，一減總是大於 0（[▶ 15:59](https://youtu.be/D-sgvZ1dn0Q?t=959)）。

> 以下**不是逐字稿內容**，是補充說明：把一個點電荷 $q$ 本身「組合」起來（例如當成半徑 $a\to 0$ 的小帶電球）需要的能量 $\propto q^2/a\to\infty$，這就是點電荷的「自能」（self-energy）。離散公式沒有算這部分，連續公式算進去了，所以連續的打散狀態比離散的打散狀態低了無窮多。Griffiths §2.4.4（pp. 96–98）也討論了這個「離散公式可負、連續公式恆正」的差別。

### 3.3 習題二：球殼與實心球的靜電勢能

[▶ 15:59](https://youtu.be/D-sgvZ1dn0Q?t=959)

這個習題其實也是課本的習題（老師記得是第 43 或 44 題；對應 Griffiths 4th Ed. Example 2.9 與 Problem 2.34），只是要求略有不同。課本要求用三個表達式；老師客氣一點，用**兩個表達式**（表達式 1、2），暫時不管 $\frac{1}{2}\iiint\rho V\,d^3 r$ 那一個（[▶ 16:33](https://youtu.be/D-sgvZ1dn0Q?t=993)）。上次就是用其中一個（絕對值平方，半正定）得出 $\geq 0$ 的結論（[▶ 17:03](https://youtu.be/D-sgvZ1dn0Q?t=1023)）。

`⚠️ 待確認`：逐字稿沒唸出「表達式 1」是哪一式。依第 027 集推測是雙重積分式 $U = \dfrac{1}{8\pi\epsilon_0}\iiint\iiint\dfrac{\rho\left(\vec{r}\right)\rho\left(\vec{r}\,'\right)}{\left|\vec{r} - \vec{r}\,'\right|}d^3 r\,d^3 r'$；「表達式 2」是 $U = \dfrac{\epsilon_0}{2}\iiint_{\text{全空間}}\left|\vec{E}\right|^2 d^3 r$。

> **習題第一部分**（[▶ 17:03](https://youtu.be/D-sgvZ1dn0Q?t=1023)–[▶ 18:36](https://youtu.be/D-sgvZ1dn0Q?t=1116)）：用兩種方法計算
> - 半徑 $R$ 的正圓球殼，總電量 $Q$ 均勻分佈在殼面上，$\sigma = \dfrac{Q}{4\pi R^2}$；
> - 半徑 $R$ 的實心正圓球，總電量 $Q$ 均勻分佈在球體內，$\rho = \dfrac{Q}{\frac{4}{3}\pi R^3}$。
>
> 正確答案只有一個，兩種方法要算出一樣的結果。係數會分別算出 $\dfrac{1}{8}$ 和 $\dfrac{3}{20}$。
>
> **習題第二部分**（[▶ 18:36](https://youtu.be/D-sgvZ1dn0Q?t=1116)、[▶ 19:07](https://youtu.be/D-sgvZ1dn0Q?t=1147)）：**不做積分**，想想用哪一個表達式比較方便，判斷出球殼的 $U$ 相對較低、實心球的 $U$ 相對較高（都大於 0）。算出來也一樣：$\dfrac{3}{20} > \dfrac{1}{8}$。

> 以下**不是逐字稿內容**，是依表達式 2 推論的答案：
> $$
> U_{\text{球殼}} = \frac{1}{8}\cdot\frac{Q^2}{\pi\epsilon_0 R} = \frac{Q^2}{8\pi\epsilon_0 R},\qquad U_{\text{實心球}} = \frac{3}{20}\cdot\frac{Q^2}{\pi\epsilon_0 R} = \frac{3Q^2}{20\pi\epsilon_0 R}
> $$
> 不做積分的判斷：用 $U = \frac{\epsilon_0}{2}\int\left|\vec{E}\right|^2$。由球殼定理，兩者在球外（$r > R$）的電場完全一樣；球內，球殼的 $\vec{E} = \vec{0}$，實心球的 $\vec{E} \neq \vec{0}$。被積函數非負，所以實心球多了一塊正的貢獻，$U_{\text{實心球}} > U_{\text{球殼}}$。

**偷跑一句**（[▶ 19:37](https://youtu.be/D-sgvZ1dn0Q?t=1177)）：這個結果告訴我們，導體在趨向於**靜電平衡**的過程中，如果上面有多餘的電荷（原來不是電中性），多餘的電荷會傾向於走到**導體的表面**。現在可能還聽不懂——還沒講導體的性質，「靜電平衡」也是第一次出現——先記下來，講到導體時再回頭講（[▶ 20:08](https://youtu.be/D-sgvZ1dn0Q?t=1208)）。

【課本補充】Griffiths Example 2.9（p. 95）用 $\frac{1}{2}\int\sigma V\,da$ 與 $\frac{\epsilon_0}{2}\int E^2 d\tau$ 兩種方法得球殼 $W = \dfrac{1}{8\pi\epsilon_0}\dfrac{q^2}{R}$；Problem 2.34 要求用 Eq. (2.43)、(2.45)、(2.44) 三種方法算實心球。

---

## 4. 界面上的連接條件：設定

[▶ 22:31](https://youtu.be/D-sgvZ1dn0Q?t=1351)

靜電荷分佈靜電勢能的小尾巴結束，進入今天的主題：**靜電場在界面上某一個特定點上的連接條件**（[▶ 20:38](https://youtu.be/D-sgvZ1dn0Q?t=1238)）。

**真空背景**：一直講到課本第三章都還是真空背景；第四章才在絕緣介質裡面（[▶ 22:31](https://youtu.be/D-sgvZ1dn0Q?t=1351)、[▶ 23:04](https://youtu.be/D-sgvZ1dn0Q?t=1384)）。

**界面**：

- 可以是真實的界面，也可以是全憑腦袋虛擬出來的界面。
- 形狀可以是平面，也可以是曲面。
- 界面上某一點 P，緊挨著 P 的這邊叫**第一個區域**，那邊叫**第二個區域**。緊挨著 P 在區域 1 中的點，和在區域 2 中的點，這兩點上靜電場之間的關係，就叫靜電場在界面這一點上的**連接條件**（[▶ 23:34](https://youtu.be/D-sgvZ1dn0Q?t=1414)、[▶ 24:04](https://youtu.be/D-sgvZ1dn0Q?t=1444)）。
- **曲面的話**：討論的是 P 這一點，所以立刻取通過 P 點、和曲面相切的**切平面**，接下來就談這個平面（[▶ 24:34](https://youtu.be/D-sgvZ1dn0Q?t=1474)）。不要因為畫的是平面，就以為界面真的是平面（[▶ 26:36](https://youtu.be/D-sgvZ1dn0Q?t=1596)）。

**座標與分量**（[▶ 26:36](https://youtu.be/D-sgvZ1dn0Q?t=1596)、[▶ 27:06](https://youtu.be/D-sgvZ1dn0Q?t=1626)）：

- 原點選在 P 點；垂直切平面、**從區域 1 指向區域 2** 的方向取為 $+z$ 軸，$x$、$y$ 軸在平面裡。單位法向量記為 $\vec{n}$（$= \vec{e}_z$）。
- 靜電場垂直於平面的分量：$E_\perp = E_z$。
- 靜電場平行於平面的分量：**有兩個**，$E_x$ 和 $E_y$——平面是二維的，不是只有一個分量（[▶ 27:37](https://youtu.be/D-sgvZ1dn0Q?t=1657)）。
- 連接條件就是：緊挨著 P 點下面和上面兩點，靜電場平行分量之間的關係和垂直分量之間的關係（[▶ 28:07](https://youtu.be/D-sgvZ1dn0Q?t=1687)）。

垂直分量比較好處理，先處理垂直分量（[▶ 28:39](https://youtu.be/D-sgvZ1dn0Q?t=1719)）。

---

## 5. 垂直分量的連接條件

[▶ 30:07](https://youtu.be/D-sgvZ1dn0Q?t=1807)

要懂得把**高斯定律的積分形式**「巧妙地」用在界面的 P 點上。現在可以看到高斯定律積分形式的用處之一了（[▶ 30:07](https://youtu.be/D-sgvZ1dn0Q?t=1807)）。

### Step 1：選扁圓柱

[▶ 30:37](https://youtu.be/D-sgvZ1dn0Q?t=1837)

- 高斯定律的空間區域 $\Omega$ 選成**圓柱體**，**上下對稱**地橫跨在界面上：高度 $h$，$h/2$ 在區域 2，$h/2$ 在區域 1（[▶ 31:10](https://youtu.be/D-sgvZ1dn0Q?t=1870)）。
- 上下兩個圓面的面積都是 $A$。
- 表面分成三部分：上圓面、下圓面、側面（圓桶）（[▶ 31:40](https://youtu.be/D-sgvZ1dn0Q?t=1900)）。

$$
\iint_{\text{上}}\vec{E}\cdot d\vec{A} + \iint_{\text{下}}\vec{E}\cdot d\vec{A} + \iint_{\text{側}}\vec{E}\cdot d\vec{A} = \frac{Q_{\Omega}}{\epsilon_0}
$$

$Q_\Omega$ 是被圓柱體包在內的電荷代數和（[▶ 32:10](https://youtu.be/D-sgvZ1dn0Q?t=1930)）。

### Step 2：先取 h → 0⁺

[▶ 32:40](https://youtu.be/D-sgvZ1dn0Q?t=1960)

> **巧妙的一部分**：先取 $h\to 0^+$ 的極限。接下來還要取第二個極限，**順序不可以顛倒**，顛倒就會錯（[▶ 33:11](https://youtu.be/D-sgvZ1dn0Q?t=1991)）。

- $h\to 0^+$ 的同時，圓柱體對稱橫跨區域 1、2 這件事不變。上下兩個圓面分別從上面和下面向 P 點所在的面逼近，圓柱體變成扁扁的（[▶ 33:41](https://youtu.be/D-sgvZ1dn0Q?t=2021)）。
- **側面的面積分 $\to 0$**（[▶ 34:12](https://youtu.be/D-sgvZ1dn0Q?t=2052)）：大體上等於側面上的靜電場乘上側面總面積 $2\pi a h$（$a$ 是圓的半徑）。$h\to 0^+$ 使側面積 $\to 0^+$；靜電場是物理量，不會發散。不會發散的量乘上趨近 $0^+$ 的面積，趨近於 0（[▶ 34:44](https://youtu.be/D-sgvZ1dn0Q?t=2084)）。
- **上圓面**：從上面無限靠近界面，所以取的是區域 2 中、緊挨著界面的 $\vec{E}_2$（[▶ 35:15](https://youtu.be/D-sgvZ1dn0Q?t=2115)、[▶ 35:46](https://youtu.be/D-sgvZ1dn0Q?t=2146)）。
- **下圓面**：從下往上無限逼近，取的是區域 1 中緊挨著界面的 $\vec{E}_1$（[▶ 36:16](https://youtu.be/D-sgvZ1dn0Q?t=2176)）。
- $d\vec{A}$ 是相對 $\Omega$ 的**外法線**方向：上圓面 $d\vec{A} = \vec{n}\,dA$，下圓面 $d\vec{A} = -\vec{n}\,dA$（[▶ 36:46](https://youtu.be/D-sgvZ1dn0Q?t=2206)、[▶ 37:16](https://youtu.be/D-sgvZ1dn0Q?t=2236)）。

$$
\iint_{\text{上}}\vec{n}\cdot\vec{E}_2\Big|_{\text{界面}}dA + \iint_{\text{下}}\left(-\vec{n}\right)\cdot\vec{E}_1\Big|_{\text{界面}}dA = \frac{Q_\Omega}{\epsilon_0}
$$

### Step 3：再取 A → 0⁺

[▶ 37:46](https://youtu.be/D-sgvZ1dn0Q?t=2266)

上下圓面的面積 $A$ 同時一起趨近 $0^+$（[▶ 38:17](https://youtu.be/D-sgvZ1dn0Q?t=2297)）：

- 等號左邊：$A\,\vec{n}\cdot\vec{E}_2 - A\,\vec{n}\cdot\vec{E}_1$（在 P 點取值）。
- 等號右邊：取了兩個極限後，圓柱體體積變成 $0^+$ 的三次方，中間**只包含 P 點**（[▶ 38:47](https://youtu.be/D-sgvZ1dn0Q?t=2327)、[▶ 39:18](https://youtu.be/D-sgvZ1dn0Q?t=2358)）。區域 1、2 裡有沒有電荷已經無關緊要；真正關聯到 $Q_\Omega$ 的只有 P 點上的**面電荷密度**乘上面積：$Q_\Omega = \sigma_{\text{P}}A$（[▶ 39:50](https://youtu.be/D-sgvZ1dn0Q?t=2390)、[▶ 40:20](https://youtu.be/D-sgvZ1dn0Q?t=2420)）。

左右兩邊都有一個趨近 $0^+$ 的 $A$，消掉（[▶ 40:52](https://youtu.be/D-sgvZ1dn0Q?t=2452)）：

$$
\vec{n}\cdot\vec{E}_2\Big|_{\text{P}} - \vec{n}\cdot\vec{E}_1\Big|_{\text{P}} = \frac{\sigma_{\text{P}}}{\epsilon_0}
$$

$\vec{E}$ 和 $\vec{n}$ 的內積就是 $\vec{E}$ 沿 $\vec{n}$ 方向的分量，即垂直分量（[▶ 41:24](https://youtu.be/D-sgvZ1dn0Q?t=2484)）：

> **垂直分量的連接條件**
> $$
> E_{2\perp}\left(\text{P}\right) - E_{1\perp}\left(\text{P}\right) = \frac{\sigma_{\text{P}}}{\epsilon_0}
> $$
> - P 點上 $\sigma = 0$：垂直分量**連續**。
> - P 點上 $\sigma \neq 0$：垂直分量**不連續**，而且怎麼個不連續法也得出來了（[▶ 42:29](https://youtu.be/D-sgvZ1dn0Q?t=2549)）。

【課本補充】Griffiths §2.3.5 Eq. (2.31)（p. 89）$E^{\perp}_{\text{above}} - E^{\perp}_{\text{below}} = \dfrac{\sigma}{\epsilon_0}$，用的就是這個「wafer-thin Gaussian pillbox」。

---

## 6. 平行分量的連接條件

[▶ 43:58](https://youtu.be/D-sgvZ1dn0Q?t=2638)

如果對靜電學理論基礎把握得還不錯，就可以猜到怎麼玩（[▶ 44:29](https://youtu.be/D-sgvZ1dn0Q?t=2669)）：靜電學理論基礎第二條 $\nabla\times\vec{E} = \vec{0}$，轉換成積分式

$$
\oint_L\vec{E}\cdot d\vec{r} = 0
$$

（法拉第定律在靜電情況下的積分形式），巧妙地用在界面的 P 點上。

### Step 1：選小長方形迴路（x 分量）

[▶ 45:00](https://youtu.be/D-sgvZ1dn0Q?t=2700)

- 界面是二維的，有 $x$、$y$ 兩個分量。先考慮 $x$ 分量：$x$ 軸沿黑板向右，$z$ 軸向上，$y$ 軸垂直黑板指進去（[▶ 45:00](https://youtu.be/D-sgvZ1dn0Q?t=2700)、[▶ 45:31](https://youtu.be/D-sgvZ1dn0Q?t=2731)）。
- 封閉曲線 $L$ 取成**長方形**，所在的面在 $xz$ 平面裡（和 $y$ 軸垂直）。上下橫跨區域 1、2，左右對稱，對稱地包住 P 點（[▶ 46:02](https://youtu.be/D-sgvZ1dn0Q?t=2762)）。
- 寬（垂直界面）是 $h$，長（平行界面）是 $l$（[▶ 47:04](https://youtu.be/D-sgvZ1dn0Q?t=2824)）。上邊沿 $-x$、下邊沿 $+x$ 方向繞行。
- 線積分拆成上、下、左、右四段（[▶ 46:33](https://youtu.be/D-sgvZ1dn0Q?t=2793)）。

### Step 2：先取 h → 0⁺

[▶ 47:04](https://youtu.be/D-sgvZ1dn0Q?t=2824)

還是那句話：接下來還要取 $l\to 0^+$，**順序不可以顛倒**（[▶ 47:34](https://youtu.be/D-sgvZ1dn0Q?t=2854)）。

- $h\to 0^+$ 的同時，長方形對稱橫跨區域 1、2 不變。上邊從上往下、下邊從下往上向界面逼近（[▶ 48:04](https://youtu.be/D-sgvZ1dn0Q?t=2884)）。
- **左右兩段 $\to 0$**：線段長度 $\to 0^+$，靜電場不會發散，乘起來趨近 0（[▶ 48:34](https://youtu.be/D-sgvZ1dn0Q?t=2914)）。
- 上下兩條線緊緊夾住界面，「是一條線，但又不是一條線」（[▶ 49:37](https://youtu.be/D-sgvZ1dn0Q?t=2977)）：上段取區域 2 緊挨界面的 $\vec{E}_2$，下段取區域 1 緊挨界面的 $\vec{E}_1$。
- 上段 $d\vec{r} = -dl\,\vec{e}_x$，下段 $d\vec{r} = +dl\,\vec{e}_x$（[▶ 50:08](https://youtu.be/D-sgvZ1dn0Q?t=3008)、[▶ 50:44](https://youtu.be/D-sgvZ1dn0Q?t=3044)）。

$$
\int_{\text{上}}\left(-dl\,\vec{e}_x\right)\cdot\vec{E}_2\Big|_{\text{界面}} + \int_{\text{下}}\left(dl\,\vec{e}_x\right)\cdot\vec{E}_1\Big|_{\text{界面}} = 0
$$

### Step 3：再取 l → 0⁺

[▶ 51:15](https://youtu.be/D-sgvZ1dn0Q?t=3075)

保持長方形對 P 點左右對稱，左右兩段同時向 P 點逼近，變成無限小的迴路，中間只包含 P 點（[▶ 51:45](https://youtu.be/D-sgvZ1dn0Q?t=3105)）：

$$
-l\,E_{2x}\left(\text{P}\right) + l\,E_{1x}\left(\text{P}\right) = 0
$$

（上段 $d\vec{r}$ 和 $\vec{e}_x$ 反方向，所以有負號；內積把 $x$ 分量挑出來。）$l$ 和 $l$ 消掉（[▶ 52:47](https://youtu.be/D-sgvZ1dn0Q?t=3167)）：

$$
-E_{2x}\left(\text{P}\right) + E_{1x}\left(\text{P}\right) = 0
$$

### Step 4：y 分量

[▶ 53:18](https://youtu.be/D-sgvZ1dn0Q?t=3198)

轉一個方向：原來的軸變成 $y$ 軸，$x$ 軸垂直黑板指出來。同樣再玩一遍（[▶ 53:49](https://youtu.be/D-sgvZ1dn0Q?t=3229)）：

$$
E_{2y}\left(\text{P}\right) - E_{1y}\left(\text{P}\right) = 0
$$

`⚠️ 課堂板書的正負號`：老師在黑板最右邊寫 $y$ 分量時寫成「$+E_{2y} - E_{1y} = 0$」，和 $x$ 分量的「$-E_{2x} + E_{1x} = 0$」正負號相反。下課有學生指出：照同樣的推導，直接得到的應該和 $x$ 分量一樣是「$-E_{2y} + E_{1y} = 0$」。因為等號右邊是 0，兩種寫法都對；老師在第 029 集開頭（[▶ 00:32](https://youtu.be/t_R7mWHghdE?t=32)，見第 029 集筆記）特別說明並更正。

> **平行分量的連接條件**（[▶ 54:25](https://youtu.be/D-sgvZ1dn0Q?t=3265)）
> $$
> \vec{E}_{1\parallel}\left(\text{P}\right) = \vec{E}_{2\parallel}\left(\text{P}\right)
> $$
> $x$、$y$ 兩個平行分量合在一起寫：**平行分量無論如何一定連續**。垂直分量是否連續，要看界面上有沒有面電荷。

### Step 5：總結與提醒

[▶ 54:55](https://youtu.be/D-sgvZ1dn0Q?t=3295)

- 連接條件分成垂直於界面的分量和平行於界面的分量，分開考量。
- 黑板最左邊的圖畫成直線（平面），但真正的界面不一定是平面：討論曲面上哪一點，就畫那一點的切面來討論（[▶ 55:25](https://youtu.be/D-sgvZ1dn0Q?t=3325)、[▶ 55:56](https://youtu.be/D-sgvZ1dn0Q?t=3356)）。
- 用的是高斯定律積分形式，以及法拉第定律在靜電情況下的積分形式。「可以見識到高斯定律積分形式的用處了嗎？」

【課本補充】Griffiths §2.3.5 Eq. (2.32)（p. 89）$\vec{E}^{\parallel}_{\text{above}} = \vec{E}^{\parallel}_{\text{below}}$，合併成 Eq. (2.33) $\vec{E}_{\text{above}} - \vec{E}_{\text{below}} = \dfrac{\sigma}{\epsilon_0}\hat{n}$。課本另有靜電位的連接條件：Eq. (2.34) $V_{\text{above}} = V_{\text{below}}$、Eq. (2.36) $\dfrac{\partial V_{\text{above}}}{\partial n} - \dfrac{\partial V_{\text{below}}}{\partial n} = -\dfrac{\sigma}{\epsilon_0}$（p. 90），本集未講。

---

## 7. 一頁速查表

### 連接條件（真空背景，$\vec{n}$ 從區域 1 指向區域 2）

| 分量 | 連接條件 | 推導的關鍵一步 |
|---|---|---|
| 垂直 | $E_{2\perp} - E_{1\perp} = \dfrac{\sigma}{\epsilon_0}$ | 高斯定律用在對稱橫跨界面的扁圓柱：先 $h\to 0^+$（側面通量 → 0），再 $A\to 0^+$（$Q_\Omega = \sigma A$），消去 $A$ |
| 平行（$x$、$y$） | $\vec{E}_{1\parallel} = \vec{E}_{2\parallel}$ | $\oint\vec{E}\cdot d\vec{r} = 0$ 用在對稱橫跨界面的長方形：先 $h\to 0^+$（左右兩段 → 0），再 $l\to 0^+$，消去 $l$ |
| 合併 | $\vec{E}_2 - \vec{E}_1 = \dfrac{\sigma}{\epsilon_0}\vec{n}$ | — |

**兩個極限的順序不可以顛倒**：先讓高度 → 0，再讓面積（長度）→ 0。
**曲面**：在 P 點取切平面。

### 其他

| 項目 | 內容 |
|---|---|
| 第 025 集更正 | 泰勒展開次方改用 $\square$（$= -\frac{1}{2}$）；理想電偶極電場的一項是 $-\vec{e}_z$ |
| 兩種打散 | 離散：點電荷本身完好；連續：徹底打散（含自能）→ 連續的 $U\left(\text{打散}\right)$ 低得多 |
| 球殼 vs 實心球 | $U = \frac{1}{8}\frac{Q^2}{\pi\epsilon_0 R}$ vs $\frac{3}{20}\frac{Q^2}{\pi\epsilon_0 R}$；用 $\frac{\epsilon_0}{2}\int E^2$ 不積分即可判斷（球外相同、球殼內 $E = 0$） |

---

## 8. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| $y$ 分量板書正負號的更正；連接條件的複習 | 第 029 集開頭 |
| 多餘電荷走到導體表面、靜電平衡 | 第 029 集（10-2 導體的性質） |
| 有介質時的連接條件 | 第四章（介質中的靜電學） |

---

## 附：本集一句話總結

> **把高斯定律積分形式用在橫跨界面的扁圓柱、把 $\oint\vec{E}\cdot d\vec{r} = 0$ 用在橫跨界面的小長方形，先壓扁再縮小，就得到靜電場的連接條件：垂直分量跳 $\sigma/\epsilon_0$，平行分量一定連續。**

---

## ⚠️ 待確認清單

1. [▶ 16:33](https://youtu.be/D-sgvZ1dn0Q?t=993) 習題二的「表達式 1、2」是黑板上的哪兩式，逐字稿沒唸出；依第 027 集推測為雙重積分式與 $\frac{\epsilon_0}{2}\int\left|\vec{E}\right|^2$（老師明說不管 $\frac{1}{2}\int\rho V$）。

---

*筆記依據中興大學物理系「電磁學（一）」10-1 錄影逐字稿（whisper large-v3-turbo，56:35）與課本 Griffiths Introduction to Electrodynamics 4th Ed. §2.3.5、§2.4 整理。*
