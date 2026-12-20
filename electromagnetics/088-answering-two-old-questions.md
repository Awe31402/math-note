---
course: 電磁學（二）（中興大學物理系）
episode: 88
lecture: 電磁學（二）13-1 回答兩個老問題
date: 2021-05-27（YouTube 上傳日）
video: https://youtu.be/9RyWFkdllxA
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §6.2.3 Problem 6.11（p. 279）、Problem 5.59 Eq. (5.93)（p. 263）、Problem 1.61(b)（p. 56）（PDF pp. 298, 282, 75）
---

# 第 88 集 · 電磁學（二）13-1：回答兩個老問題——修正上週兩處失誤、B_M 與 B_total 的區別、理想磁偶極與連續分佈為何可用、球內平均磁場 2μ₀m/(4πL³) [▶ 影片](https://youtu.be/9RyWFkdllxA)

← 上一集：[087（磁化電流的物理來源）](087-physical-origin-of-bound-currents.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[089（磁輔助場）](089-auxiliary-magnetic-field-h.md) →

> **課程**：電磁學（二）（Electromagnetism II），國立中興大學物理學系 — 第 88 集
> **講者**：中興大學物理系教授（依第 52 集 `28:20` 與第 65 集 `55:00` 字幕推定為林立教授，待確認，見第 1 集）
> **來源**：YouTube 錄影逐字稿（40:05，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §6.2.3、Prob. 5.59（SI 單位制）
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：「$\varepsilon$」→ Y／y（「邊長是 Y」「Y 的三次方」）、「微觀尺度」→ 围观尺度、「零的極限」→ 临正的极限、「磁偶極」→ 词偶级／瓷偶级／词后期／词误解／呲呕机／词欧极／重磁奥基／总词偶记集、「靜磁場」→ 进磁场／禁磁场／近似长、「微積分」→ 维基分、「誤差」→ 误常、「$\xi$」→ 可c、「這招」→ 渣乎、「被積函數」→ 背积的函数、「當場改」→ 刚常改、「取值」→ 取之、「失誤」→ 事物、「子題」→ 字题、「靜電場」→ 静电厂、「磁化介質」→ 磁化鉴石、「畢奧—沙伐定律」→ BioSafa／Biosava／比奥萨法定律、「磁向量位」→ 磁像量式、「外加」→ Y家／Y（「$\vec{B}_{\text{外}}$」→ BY；「$\vec{A}_{\text{外}}$」→ A1／AY）、「$\vec{B}_{\text{total}}$」→ B1（20:00 附近）、「絕緣介質」→ 绝缘戒指／戒指、「$\nabla\times\vec{M}$」→ Crow M／CurlM、「$\vec{M}\times\vec{n}$」→ 大M crossM、「磁化」→ 瓷化、「埃」→ Omstrang、「場點」→ 长点／人点、「源點」→ 圆点／远点／原点（字幕常把「場點」說成「原點」，依上下文判斷）、「宏觀短、微觀長」（正確）、「不自洽」→ 不辞强、「假微觀」→ 甲围观、「退而求其次」→ 推而求其次、「與細節無關」（正確）、「盡情地」→ 尽此地、「習題」→ 细题、「硬套」→ 印套、「恆等式」→ 横等式、「體積分」→ 提积分、「三維球座標」→ 三雷球坐标系、「$\phi$」→ C／P、「$2\pi$」→ 2开／二盘、「分部積分」→ 分布积分、「上限」→ 上线、「絕對值」→ 决对值、「向量」→ 上量、「$\frac{4}{3}\pi$」→ 三分之四排、「負負得正」→ 复复得正、「正圓球體」→ 正云球体／任元球体、「線電流」→ 限电流、「$d\vec{r}\,'$」→ D2'。整集無靜音幻覺字幕。

> 本集先修正上週（第 084 集，影片 12-1 後半約 `10:33–13:20`）兩處失誤：$\varepsilon$ 拿到積分外之後誤差應是 $O\left(\varepsilon^3\right)$；近似積分「寬度乘被積函數」時要在 $z = 0$（或 $y = 0$）取值，不能還留著積分變數。接著回答第四章就遇過的**兩個老問題**：被磁化介質裡的小磁偶極其實是**真實**磁偶極、而且是**離散**分佈，為什麼可以用**理想**磁偶極的磁向量位、用**連續**分佈的積分式？先釐清概念：要算的是磁化電流 $\vec{J}_M = \nabla\times\vec{M}$、$\vec{K}_M = \vec{M}\times\vec{n}$ 產生的 $\vec{A}_M$、$\vec{B}_M$，不是 $\vec{A}_{\text{total}}$、$\vec{B}_{\text{total}}$。老問題老辦法：場點在介質外，兩個近似都過關；場點在介質內，以場點為中心挖一個半徑 $L$（宏觀短、微觀長）的小球 $\Omega_L$，球外部分過關，球內部分退回畢奧—沙伐定律，算假微觀層面的空間平均。Griffiths Prob. 5.59 的結果 $\langle\vec{B}_M\rangle = \frac{\mu_0}{4\pi}\frac{2\vec{m}}{L^3}$ **只和球內總磁偶極有關、與細節無關**，所以兩個近似都可以用。後半黑板完整證明這個結果：$\vec{B} = \nabla\times\vec{A}$、體積分化面積分、交換積分順序、先做場點的面積分 $\oint\frac{d\vec{a}}{\left|\vec{r} - \vec{r}\,'\right|} = \frac{4\pi}{3}\vec{r}\,'$，最後把體電流改寫成封閉迴路的線電流，用 $\oint\vec{r}\,'\times d\vec{r}\,' = 2\int d\vec{a}\,'$ 得 $2\vec{m}$。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 修正上週兩處失誤](#1-修正上週兩處失誤)
- [2. 先囉嗦一下：B_M 不是 B_total](#2-先囉嗦一下b_m-不是-b_total)
- [3. 兩個老問題](#3-兩個老問題)
- [4. 老問題老辦法](#4-老問題老辦法)
  - [4.1 場點在介質外](#41-場點在介質外)
  - [4.2 場點在介質內：挖一個小球](#42-場點在介質內挖一個小球)
  - [4.3 與細節無關](#43-與細節無關)
- [5. 證明：球內電流的平均磁場](#5-證明球內電流的平均磁場)
- [6. 一頁速查表](#6-一頁速查表)
- [7. 與後續集數的連結](#7-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本（Griffiths 4th Ed.） |
|---|---|---|
| 修正第 084 集 | [▶ 00:00](https://youtu.be/9RyWFkdllxA?t=0) | Prob. 6.4（p. 270） |
| $\vec{B}_M$ 與 $\vec{B}_{\text{total}}$ | [▶ 07:45](https://youtu.be/9RyWFkdllxA?t=465) | §6.3.1（p. 279） |
| 兩個老問題 | [▶ 11:23](https://youtu.be/9RyWFkdllxA?t=683) | §6.2.3、Prob. 6.11（p. 279） |
| 球內平均磁場的證明 | [▶ 25:00](https://youtu.be/9RyWFkdllxA?t=1500) | Prob. 5.59 Eq. (5.93)（p. 263） |

---

## 1. 修正上週兩處失誤

[▶ 00:00](https://youtu.be/9RyWFkdllxA?t=0)

修正上週第一堂課後半（影片 12-1 後半，約 `10:33`–`13:20`，第 084 集 §3–§4）：邊長 $\varepsilon$ 的小正方形迴路在外加非均勻靜磁場中的受力。四段受力相加後，泰勒展開的零階項都消掉，只剩兩個一階項，$\varepsilon$ 已經移到積分符號外（[▶ 00:00](https://youtu.be/9RyWFkdllxA?t=0)–[▶ 01:35](https://youtu.be/9RyWFkdllxA?t=95)）。

**失誤一：誤差的階數**（[▶ 01:35](https://youtu.be/9RyWFkdllxA?t=95)–[▶ 02:37](https://youtu.be/9RyWFkdllxA?t=157)）：當時在積分外寫誤差項 $O\left(\varepsilon^2\right)$。「$\varepsilon^2$」那句話是指**積分式裡面**以 $\varepsilon$ 為小參數的泰勒展開；拿到積分外之後，誤差項還要再經過一次從 $0$ 到 $\varepsilon$ 的積分，多一個 $\varepsilon$。所以應寫 **$O\left(\varepsilon^3\right)$**。

**失誤二：取值點**（[▶ 03:07](https://youtu.be/9RyWFkdllxA?t=187)–[▶ 06:41](https://youtu.be/9RyWFkdllxA?t=401)）：那兩個積分原則上不能做（沒告訴你 $\vec{B}$ 長什麼樣），但取巧：大一微積分的基本道理——$f\left(x\right)$ 行為良好，從 $0$ 積到 $\varepsilon$（或從 $x_0$ 到 $x_0 + \varepsilon$），$\varepsilon$ 很小時，曲線下的面積非常接近一個長方形：

$$
\int_0^\varepsilon f\left(x\right)dx = \varepsilon f\left(0\right) + O\left(\varepsilon^2\right) = \varepsilon f\left(\xi\right) + O\left(\varepsilon^2\right),\qquad 0 \le \xi \le \varepsilon
$$

這個道理也可以用以 $\varepsilon$ 為小參數的泰勒展開來理解。對 $z$ 積分完，**不可能還留著變數 $z$**——上週那裡還寫著 $z$，「細心的學生應該知道又是失誤」，應在 $z = 0$ 取值；第二個積分同理應在 $y = 0$ 取值。「奇怪，我下一個等式都寫成取零了，這個失誤我自己竟然沒注意到。」之後的等式都對。

---

## 2. 先囉嗦一下：B_M 不是 B_total

[▶ 07:11](https://youtu.be/9RyWFkdllxA?t=431)

**老問題的背景**（[▶ 07:11](https://youtu.be/9RyWFkdllxA?t=431)–[▶ 08:18](https://youtu.be/9RyWFkdllxA?t=498)）：第四章講絕緣介質被外加靜電場極化，極化出束縛體電荷、束縛面電荷，它們又在空間各點產生靜電場——那時就遇到這兩個問題。現在第二次遇到老朋友：一塊絕緣介質被磁化，內部有**磁化體電流**、表面有**磁化面電流**，它們畢竟是電流，透過畢奧—沙伐定律在空間各點產生靜磁場。直接計算比較麻煩，退而求其次先算磁向量位，再取旋度。

**概念**（[▶ 08:18](https://youtu.be/9RyWFkdllxA?t=498)–[▶ 11:23](https://youtu.be/9RyWFkdllxA?t=683)）：介質要被磁化，總要有東西把它磁化——那是**外加靜磁場** $\vec{B}_{\text{外}}$。被磁化後的電流「從老天爺的觀點來看，電流就是電流」，又產生靜磁場，為了區別，右下角寫 $M$（magnetized）：

$$
\vec{B}_{\text{total}} = \vec{B}_{\text{外}} + \vec{B}_M,\qquad
\vec{A}_{\text{total}} = \vec{A}_{\text{外}} + \vec{A}_M,\qquad
\nabla\times\vec{A}_{\text{外}} = \vec{B}_{\text{外}},\quad \nabla\times\vec{A}_M = \vec{B}_M
$$

現在的問題是磁化電流產生的磁向量位——**是 $\vec{A}_M$，不是 $\vec{A}_{\text{total}}$**；取旋度得到的是 **$\vec{B}_M$，不是 $\vec{B}_{\text{total}}$**。「觀念上要清楚」，在恰當的時間點還會更詳細解說。

---

## 3. 兩個老問題

[▶ 11:23](https://youtu.be/9RyWFkdllxA?t=683)

回顧上週（第 087 集）：推導出磁化體電流 $\vec{J}_M = \nabla\times\vec{M}$、磁化面電流 $\vec{K}_M = \vec{M}\times\vec{n}$，並解說兩者各有物理來源，真有其事，不只是數學模型。推導的出發點是理想磁偶極的磁向量位疊加成的積分式（用的是散度為零的磁向量位）（[▶ 11:23](https://youtu.be/9RyWFkdllxA?t=683)、[▶ 11:53](https://youtu.be/9RyWFkdllxA?t=713)）：

$$
\vec{A}_M\left(\vec{r}\right) = \frac{\mu_0}{4\pi}\int_\Omega\frac{\vec{M}\left(\vec{r}\,'\right)\times\left(\vec{r} - \vec{r}\,'\right)}{\left|\vec{r} - \vec{r}\,'\right|^3}d^3r'
$$

**老問題一**（[▶ 12:23](https://youtu.be/9RyWFkdllxA?t=743)）：介質被磁化後，一個一個的小磁偶極排列大體整齊（可以對抗溫度效應），宏觀上呈現總磁偶極，才能定義磁化強度向量 $\vec{M}$。但那些小磁偶極照理是**真實**磁偶極，尺度是微觀的（也許十個、一百個埃），畢竟不是理想磁偶極。憑什麼用理想磁偶極的確切表達式作出發點？

**老問題二**（[▶ 12:54](https://youtu.be/9RyWFkdllxA?t=774)、[▶ 13:24](https://youtu.be/9RyWFkdllxA?t=804)）：寫的是積分式，表示**連續**分佈；但從微觀層面考量，那些小磁偶極當然是**離散**分佈。憑什麼想像成連續分佈、用積分式？

---

## 4. 老問題老辦法

[▶ 13:24](https://youtu.be/9RyWFkdllxA?t=804)

設每個小真實磁偶極的尺度為 $\ell$，相鄰兩個小磁偶極中心點的距離為 $d$，介質佔據的區域為 $\Omega$（故意畫成四方形，任意形狀也可以）。

### 4.1 場點在介質外

[▶ 13:56](https://youtu.be/9RyWFkdllxA?t=836)

$\vec{r} \notin \Omega$ 時（[▶ 13:56](https://youtu.be/9RyWFkdllxA?t=836)–[▶ 15:29](https://youtu.be/9RyWFkdllxA?t=929)）：

$$
\left|\vec{r} - \vec{r}\,'\right| \gg \ell,\qquad \left|\vec{r} - \vec{r}\,'\right| \gg d
$$

第一個不等式讓真實磁偶極可以良好地近似為理想磁偶極；第二個讓離散分佈可以良好地近似為連續分佈。所以場點在介質外時，那個式子過關。當然是近似——這門課講古典電磁學，沒有量子化，我們說的微觀都是**假微觀**，本來就已經是近似。

### 4.2 場點在介質內：挖一個小球

[▶ 15:29](https://youtu.be/9RyWFkdllxA?t=929)

場點在介質內部時，老辦法（[▶ 15:59](https://youtu.be/9RyWFkdllxA?t=959)–[▶ 18:34](https://youtu.be/9RyWFkdllxA?t=1114)）：以場點為中心、恰當的長度尺度 $L$ 為半徑，畫一個小正圓球體區域 $\Omega_L$。$L$ **宏觀短、微觀長**，所以 $\Omega_L$ 裡大體上包含十萬、一百萬、一千萬乃至一億個小真實磁偶極。積分一分為二：

$$
\vec{A}_M\left(\vec{r}\right) = \frac{\mu_0}{4\pi}\int_{\Omega - \Omega_L}\left(\cdots\right)d^3r' + \frac{\mu_0}{4\pi}\int_{\Omega_L}\left(\cdots\right)d^3r'
$$

- 第一項：源點在介質內但不在 $\Omega_L$ 裡，兩個不等式仍然成立，過關。
- **第二項才是唯一的問題**：源點在 $\Omega_L$ 裡，場點到源點的距離 $\le L$，再也不會遠大於 $\ell$、遠大於 $d$，讓近似成立的兩個不等式都不成立了。

**退回畢奧—沙伐定律**（[▶ 19:08](https://youtu.be/9RyWFkdllxA?t=1148)–[▶ 21:20](https://youtu.be/9RyWFkdllxA?t=1280)）：承認有問題，就退一步，規規矩矩用畢奧—沙伐定律計算場點在 $\Omega_L$ 裡時的 $\vec{B}_M$。

【口頭】**提醒**（上次和上上次好像沒有提醒）：畢奧—沙伐定律的電流必須是**穩恆電流**，否則不自洽（證明過）。這裡的 $\vec{J}$ 是 $\vec{J}_M = \nabla\times\vec{M}$，「大家應該回去思考：$\vec{J}_M$ 是穩恆電流嗎？」（答案見 §5 末。）

「但是假微觀這件事情救了我們」：應該計算的其實是**假微觀層面**的 $\vec{B}_M$，也就是 $\vec{B}_M$ 在小球 $\Omega_L$ 裡的空間平均 $\langle\vec{B}_M\rangle$。

### 4.3 與細節無關

[▶ 21:20](https://youtu.be/9RyWFkdllxA?t=1280)

這可以算得出來（課本第五章第 59 題，下一個黑板詳細解說，先接受結果）（[▶ 21:20](https://youtu.be/9RyWFkdllxA?t=1280)–[▶ 24:28](https://youtu.be/9RyWFkdllxA?t=1468)）：

$$
\langle\vec{B}_M\rangle = \frac{\mu_0}{4\pi}\frac{2\vec{m}}{L^3}
$$

其中 $\vec{m}$ 是 $\Omega_L$ 裡的**總磁偶極**。「又來了，又來了，又來了：**與細節無關**。」什麼是細節？兩件事：

1. $\Omega_L$ 裡的磁偶極到底是理想的還是真實的；
2. 它們的分佈究竟是連續的還是離散的。

原本斤斤計較這些細節，才引發兩個老問題；現在發現 $\vec{A}_M$ 第二項（只在 $\Omega_L$ 裡積分）對 $\langle\vec{B}_M\rangle$ 的貢獻跟裡面的細節無關，**只要總磁偶極正確就行了**。言下之意：明明是真實的小磁偶極，可以近似成理想的；明明是離散分佈，可以近似成連續的。

> **結論**（[▶ 24:28](https://youtu.be/9RyWFkdllxA?t=1468)）：不管場點在介質外還是介質內，因為是假微觀，通通可以使用理想磁偶極的確切表達式，並把它們當成連續分佈。

【課本補充】Griffiths §6.2.3（p. 279）：物質內部真正的微觀磁場在點與點、瞬間與瞬間之間劇烈起伏；我們說物質中的「磁場」是指宏觀場——在包含許多原子的區域上的平均（$\vec{M}$ 也在同樣意義下被「抹平」）。Prob. 6.11：§6.2.1 從完美磁偶極的位勢出發，但實際上是物理磁偶極；請用 §4.2.3 的方法證明仍得到正確的宏觀場——正是本集的論證。

---

## 5. 證明：球內電流的平均磁場

[▶ 25:00](https://youtu.be/9RyWFkdllxA?t=1500)

> **要證明**（Griffiths Prob. 5.59(a)，Eq. 5.93）：半徑 $L$ 的球內的穩恆電流，在球內產生的靜磁場的空間平均為 $\langle\vec{B}_M\rangle = \frac{\mu_0}{4\pi}\frac{2\vec{m}}{L^3}$，$\vec{m}$ 為球內總磁偶極。

**Step 1：空間平均**（[▶ 25:00](https://youtu.be/9RyWFkdllxA?t=1500)、[▶ 25:36](https://youtu.be/9RyWFkdllxA?t=1536)）：在 $\Omega_L$ 裡積分、除以體積：

$$
\langle\vec{B}_M\rangle = \frac{1}{\frac{4}{3}\pi L^3}\int_{\Omega_L}\vec{B}_M\left(\vec{r}\right)d^3r
$$

聰明一點，不要直接硬套 $\vec{B}_M$ 的畢奧—沙伐定律（比較麻煩），而是寫 $\vec{B}_M = \nabla\times\vec{A}_M$，再套散度為零的公式。

**Step 2：體積分化面積分**（[▶ 26:13](https://youtu.be/9RyWFkdllxA?t=1573)–[▶ 27:51](https://youtu.be/9RyWFkdllxA?t=1671)）：用上次證明過的恆等式（**不是散度定理**）：

$$
\int_{\Omega_L}\left(\nabla\times\vec{A}_M\right)d^3r = -\oint_{\partial\Omega_L}\vec{A}_M\times d\vec{a}
$$

觀念上：這裡的 $\vec{r}$ 是**場點**，空間平均是對場點積分。化成面積分後，場點就在球面上，$\left|\vec{r}\right| = L$。

【課本補充】老師說這個恆等式出現在 Griffiths 第一章「第 62 題的 (b) 小題」；4th Ed. 中它是 **Prob. 1.61(b)**（p. 56）：$\int_V\left(\nabla\times\vec{v}\right)d\tau = -\oint_S\vec{v}\times d\vec{a}$（提示：在散度定理中把 $\vec{v}$ 換成 $\vec{v}\times\vec{c}$）。Prob. 1.62 是向量面積，§5 Step 6 會用到。

**Step 3：代入 $\vec{A}_M$**（[▶ 27:51](https://youtu.be/9RyWFkdllxA?t=1671)、[▶ 28:28](https://youtu.be/9RyWFkdllxA?t=1708)）：外積順序顛倒出一個負號，再代入散度為零的 $\vec{A}_M = \frac{\mu_0}{4\pi}\int_{\Omega_L}\frac{\vec{J}_M\left(\vec{r}\,'\right)}{\left|\vec{r} - \vec{r}\,'\right|}d^3r'$（帶撇的是源點，不帶撇的是場點）：

$$
\langle\vec{B}_M\rangle = \frac{3}{4\pi L^3}\oint_{\partial\Omega_L}d\vec{a}\times\vec{A}_M = \frac{3}{4\pi L^3}\cdot\frac{\mu_0}{4\pi}\oint_{\partial\Omega_L}d\vec{a}\times\int_{\Omega_L}\frac{\vec{J}_M\left(\vec{r}\,'\right)}{\left|\vec{r} - \vec{r}\,'\right|}d^3r'
$$

**Step 4：交換積分順序**（[▶ 28:59](https://youtu.be/9RyWFkdllxA?t=1739)–[▶ 30:00](https://youtu.be/9RyWFkdllxA?t=1800)）：本來先做源點的體積分、再做場點的面積分；積分結果收斂，積分順序（求和順序）可以顛倒。先做場點在球面上的面積分，這時**源點 $\vec{r}\,'$ 暫時固定**，是常向量：

$$
\langle\vec{B}_M\rangle = \frac{3\mu_0}{16\pi^2L^3}\int_{\Omega_L}\left[\oint_{\partial\Omega_L}\frac{d\vec{a}}{\left|\vec{r} - \vec{r}\,'\right|}\right]\times\vec{J}_M\left(\vec{r}\,'\right)d^3r'
$$

**Step 5：先做的面積分**（[▶ 30:00](https://youtu.be/9RyWFkdllxA?t=1800)–[▶ 35:07](https://youtu.be/9RyWFkdllxA?t=2107)）：小技巧——原點在 $\Omega_L$ 的球心；做這個積分時，暫時把 **$z$ 軸選在源點向量 $\vec{r}\,'$ 的方向**。$d\vec{a} = L^2\sin\theta\,d\theta\,d\phi\,\vec{e}_r$（外法線就是三維球座標的 $\vec{e}_r$），$\left|\vec{r} - \vec{r}\,'\right| = \sqrt{L^2 + r'^2 - 2Lr'\cos\theta}$。

- 先做 $\phi$ 積分：分母和 $\phi$ 無關；$\vec{e}_r$ 的 $x$、$y$ 分量含 $\cos\phi$、$\sin\phi$，從 $0$ 積到 $2\pi$ 都是零，**只有 $z$ 分量存活**，$\phi$ 積分出 $2\pi$。
- 令 $x \equiv \cos\theta$（這個 $x$ 不是 $xyz$ 的 $x$，小心）：

$$
\oint\frac{d\vec{a}}{\left|\vec{r} - \vec{r}\,'\right|} = 2\pi L^2\vec{e}_z\int_{-1}^{1}\frac{x\,dx}{\sqrt{L^2 + r'^2 - 2Lr'x}}
$$

- 兩種做法：分部積分（integration by parts），或在分子湊一湊（減一項加一項，「加一個零進去，什麼都沒做」）拆成兩個會做的積分。老師用後者（同第 077–078 集例題十一的積分）。上限 $x = 1$、下限 $x = -1$ 一減；$x = 1$ 時根號裡是 $\left(L - r'\right)^2$，取絕對值要寫成 $L - r'$（源點在球內，$r' < L$）。整理得

$$
\oint\frac{d\vec{a}}{\left|\vec{r} - \vec{r}\,'\right|} = 2\pi L^2\cdot\frac{2r'}{3L^2}\vec{e}_z = \frac{4\pi}{3}r'\vec{e}_z
$$

- 這是在 $z$ 軸沿 $\vec{r}\,'$ 的特殊選取下的結果；仔細一想，$r'\vec{e}_z$ 其實就是 $\vec{r}\,'$，不依賴座標軸方向的寫法：

$$
\oint_{\partial\Omega_L}\frac{d\vec{a}}{\left|\vec{r} - \vec{r}\,'\right|} = \frac{4\pi}{3}\vec{r}\,'
$$

【課本補充】Griffiths Prob. 5.59 的提示正是：寫 $\vec{B} = \nabla\times\vec{A}$、用 Prob. 1.61(b)、代入 Eq. (5.65)，**先做面積分**並證明 $\oint\frac{1}{\mathscr{r}}d\vec{a} = \frac{4}{3}\pi\vec{r}$（Fig. 5.65）。

**Step 6：整理**（[▶ 35:07](https://youtu.be/9RyWFkdllxA?t=2107)、[▶ 35:38](https://youtu.be/9RyWFkdllxA?t=2138)）：$\frac{4}{3}\pi$ 消掉；外積方向反過來再出一個負號，負負得正：

$$
\langle\vec{B}_M\rangle = \frac{\mu_0}{4\pi L^3}\int_{\Omega_L}\vec{r}\,'\times\vec{J}_M\left(\vec{r}\,'\right)d^3r'
$$

要證明 $\int\vec{r}\,'\times\vec{J}_M\,d^3r' = 2\vec{m}$（[▶ 36:08](https://youtu.be/9RyWFkdllxA?t=2168)–[▶ 39:49](https://youtu.be/9RyWFkdllxA?t=2389)）：

- 想像磁化體電流在一根很窄的小管子裡流動，小管子在 $\Omega_L$ 裡繞來繞去，形成很複雜的**封閉迴路** $L$（這個 $L$ 是腳標，不是半徑）。
- 體電流換成線電流：體積元 $d^3r' = da'_\perp\left|d\vec{r}\,'\right|$（垂直 $\vec{J}_M$ 的截面積乘上沿 $\vec{J}_M$ 方向的長度）；$\vec{J}_M\,da'_\perp$ 結合成線電流 $I_M$，方向和 $d\vec{r}\,'$ 一致，箭頭擺到 $d\vec{r}\,'$ 上：$\vec{J}_M\,d^3r' \to I_M\,d\vec{r}\,'$。
- **$\vec{J}_M$ 是穩恆電流**：因為它的散度為零（「上次推導出來的那個結果，大家自己去想」）。所以 $I_M$ 是常數，拿出去：

$$
\int_{\Omega_L}\vec{r}\,'\times\vec{J}_M\,d^3r' = I_M\oint_L\vec{r}\,'\times d\vec{r}\,' = I_M\cdot 2\int d\vec{a}\,' = 2\vec{m}
$$

（上次證明過 $\frac{1}{2}\oint\vec{r}\,'\times d\vec{r}\,'$ 就是 $\int d\vec{a}\,'$；$I_M\int d\vec{a}\,'$ 就是 $\Omega_L$ 裡的總磁偶極 $\vec{m}$。）

$$
\boxed{\langle\vec{B}_M\rangle = \frac{\mu_0}{4\pi}\frac{2\vec{m}}{L^3}}
$$

「所以證明出來了。今天第一節課上到這裡為止。」

> 以下**不是逐字稿內容**，是依上文推論的補充：
> - $\vec{J}_M$ 為什麼散度為零：$\nabla\cdot\vec{J}_M = \nabla\cdot\left(\nabla\times\vec{M}\right) = 0$（旋度的散度恆為零），所以滿足穩恆電流條件。
> - 對照靜電：球內電荷在球內產生的平均電場是 $\langle\vec{E}\rangle = -\frac{1}{4\pi\epsilon_0}\frac{\vec{p}}{R^3}$（Griffiths Eq. 3.105，第 054 集）。磁的是 $+2\vec{m}$、電的是 $-\vec{p}$——係數和正負號都不同，但同樣「只和總偶極矩有關」。Prob. 5.59 原文也要讀者對照這個結果。

---

## 6. 一頁速查表

| 項目 | 結果 | 關鍵一步 |
|---|---|---|
| 修正一（084） | 積分外的誤差是 $O\left(\varepsilon^3\right)$ | 積分內 $O\left(\varepsilon^2\right)$ 再積一次多一個 $\varepsilon$ |
| 修正二（084） | 在 $z = 0$、$y = 0$ 取值 | $\int_0^\varepsilon f = \varepsilon f\left(0\right) + O\left(\varepsilon^2\right)$ |
| 概念 | 要算的是 $\vec{A}_M$、$\vec{B}_M$ | $\vec{B}_{\text{total}} = \vec{B}_{\text{外}} + \vec{B}_M$ |
| 場點在外 | 兩個近似過關 | $\left|\vec{r} - \vec{r}\,'\right| \gg \ell, d$ |
| 場點在內 | 挖小球 $\Omega_L$；球內部分取假微觀平均 | $L$：宏觀短、微觀長 |
| 球內平均場 | $\langle\vec{B}_M\rangle = \frac{\mu_0}{4\pi}\frac{2\vec{m}}{L^3}$，與細節無關 | $\oint\frac{d\vec{a}}{\left|\vec{r} - \vec{r}\,'\right|} = \frac{4\pi}{3}\vec{r}\,'$；$\oint\vec{r}\,'\times d\vec{r}\,' = 2\int d\vec{a}\,'$ |

---

## 7. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| $\vec{B}_M$ 與 $\vec{B}_{\text{total}}$ 的區別（「恰當的時間點再詳細解說」） | 第 089 集起：磁輔助場 $\vec{H}$ |
| 假微觀平均 | 第六章宏觀參數、連接條件 |

---

## 附：本集一句話總結

> **被磁化介質裡的小磁偶極明明是真實、離散的，卻可以用理想磁偶極的連續積分式，因為場點在外時兩個不等式成立，場點在內時挖出的小球對假微觀平均場的貢獻 $\langle\vec{B}_M\rangle = \frac{\mu_0}{4\pi}\frac{2\vec{m}}{L^3}$ 只依賴總磁偶極、與細節無關。**

---

## ⚠️ 待確認清單

（本集無待確認項。講者姓名見第 001 集。）

---

*筆記依據中興大學物理系「電磁學（二）」13-1 錄影逐字稿（whisper large-v3-turbo，40:05）與課本 Griffiths Introduction to Electrodynamics 4th Ed. §6.2.3、Prob. 5.59 整理。*
