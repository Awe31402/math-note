---
course: 電磁學（一）（中興大學物理系）
episode: 14
lecture: 電磁學（一）5-2 數學工具（三維 Delta 函數）
date: 2020-10-06（YouTube 上傳日）
video: https://youtu.be/ydrUAIVcGd4
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §1.1.4（p. 9）、§1.5.1（pp. 45–46）、§1.5.3（pp. 50–51）（PDF pp. 28, 64–65, 69–70）
---

# 第 14 集 · 電磁學（一）5-2：Delta 恆等式的理解方式、三維 Delta 函數與 $\nabla\cdot\left(\vec{e}_{\mathscr{r}}/\mathscr{r}^2\right) = 4\pi\delta^3$ [▶ 影片](https://youtu.be/ydrUAIVcGd4)

← 上一集：[013（Delta 函數的性質）](013-dirac-delta-properties.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[015（Helmholtz 定理）](015-helmholtz-theorem.md) →

> **課程**：電磁學（一）（Electromagnetism I），國立中興大學物理學系 — 第 14 集
> **講者**：中興大學物理系教授（姓名待確認，見第 001 集待確認清單）
> **來源**：YouTube 錄影逐字稿（56:01，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §1.1.4、§1.5.1、§1.5.3
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：「Delta 函數」→ 尿查函數／調查函數／叼塔函數／雕塔函數、「恆等式」→ 橫等式／恒等是、「微分」→ 維分／為分、「越變越差」→ 越變越長、「乘上」→ 向上成、「性質」→ 性值、「一維」→ 低微、「$\vec{r} = \vec{r}_0$」→ 2等於220／R等於R20、「$\varepsilon$」→ Y、「$0\times\infty$」→ 凌層上無窮大、「相乘」→ 相成、「抵消下來」→ 冲下来、「函數」→ 喊處、「源點」→ 圓點／遠點（與「原點」同音，下文依上下文區分）、「場點」→ 長點、「電場」→ 電廠、「草寫的」→ 曹寫的、「$\nabla$ 算符」→ 道三角算符／倒三角算幅、「直角座標」→ 直角度標／指教做標系、「$x'$」→ x' / X'、「負號」→ 貨號、「新的原點」→ 心的圓點、「球座標系」→ 求做標系、「散度」→ 散步、「$\phi$」→ 費／V／C／P、「$4\pi$」→ 四拍／四排、「糾正」→ 跟正、「專心聽講」→ 转心停讲、「散度定理」→ 散度定力／散度定乎、「$\pi$」→ 磐、「體積分」→ 體積分。`19:44–22:14`、`29:05` 一句、`33:38–35:29`、`42:45–44:03`、`46:06–47:54` 為板書空檔的 whisper 靜音幻覺字幕（「黃金河」「豬肉」「蛋白」「中文字幕志愿者」等），正文略過。

> 這一集先補充兩條處理 Delta 函數的原則：括號裡是什麼就拿什麼當新自變數；**Delta 函數的恆等式一律要放進積分裡理解**，因為積分只會讓函數變好、微分只會讓函數變差。接著定義**三維 Delta 函數** $\delta^3\left(\vec{r} - \vec{r}_0\right) = \delta\left(x - x_0\right)\delta\left(y - y_0\right)\delta\left(z - z_0\right)$，講它的兩個性質，並留一個思考題：為什麼「$0\times\left(+\infty\right)^2$」在這裡等於 0？最後是本集重點：用**場點、源點、相對位置向量**的記號，證明靜電學最重要的恆等式之一 $\nabla\cdot\left(\vec{e}_{\mathscr{r}}/\mathscr{r}^2\right) = 4\pi\delta^3\left(\vec{r} - \vec{r}\,'\right)$。天真地用球座標散度公式算會得到「處處為 0」，但這公式在原點不能用；改用散度定理對小球積分，得到 $4\pi$，才知道原點處藏著一個 Delta 函數。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 複習：處理 Delta 函數的兩條原則](#1-複習處理-delta-函數的兩條原則)
  - [1.1 括號裡是什麼就拿什麼當自變數](#11-括號裡是什麼就拿什麼當自變數)
  - [1.2 Delta 恆等式要放進積分裡理解](#12-delta-恆等式要放進積分裡理解)
- [2. 三維 Delta 函數](#2-三維-delta-函數)
  - [2.1 定義](#21-定義)
  - [2.2 性質 1：函數值與「其他」的意思](#22-性質-1函數值與其他的意思)
  - [2.3 思考題：為什麼 0 乘上無窮大的平方是 0](#23-思考題為什麼-0-乘上無窮大的平方是-0)
  - [2.4 性質 2：篩選性質](#24-性質-2篩選性質)
- [3. 重要恆等式：向量場 e_r/r² 的散度](#3-重要恆等式向量場-e_rr²-的散度)
  - [3.1 場點、源點、相對位置向量](#31-場點源點相對位置向量)
  - [3.2 只看相對位置：∇ 換成 −∇′、平移原點](#32-只看相對位置-換成-平移原點)
  - [3.3 天真算法：球座標散度公式得到 0](#33-天真算法球座標散度公式得到-0)
  - [3.4 哪裡出錯：公式在原點不能用](#34-哪裡出錯公式在原點不能用)
  - [3.5 正確算法：散度定理對小球積分](#35-正確算法散度定理對小球積分)
- [4. 一頁速查表](#4-一頁速查表)
- [5. 與後續集數的連結](#5-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本（Griffiths 4th Ed.） |
|---|---|---|
| 複習：變數變換、Delta 恆等式在積分內理解 | [▶ 00:00](https://youtu.be/ydrUAIVcGd4?t=0) | §1.5.2 Eq. (1.91)、(1.93)（pp. 47–48） |
| 三維 Delta 函數：定義、性質 1、2、思考題 | [▶ 05:18](https://youtu.be/ydrUAIVcGd4?t=318) | §1.5.3 Eq. (1.96)–(1.98)（p. 50） |
| 場點、源點、相對位置向量 | [▶ 22:44](https://youtu.be/ydrUAIVcGd4?t=1364) | §1.1.4 Eq. (1.23)（p. 9） |
| 證明 $\nabla\cdot\left(\vec{e}_{\mathscr{r}}/\mathscr{r}^2\right) = 4\pi\delta^3\left(\vec{\mathscr{r}}\right)$ | [▶ 28:35](https://youtu.be/ydrUAIVcGd4?t=1715) | §1.5.1 Eq. (1.83)–(1.85)（pp. 45–46）；§1.5.3 Eq. (1.99)–(1.100)（p. 50） |

---

## 1. 複習：處理 Delta 函數的兩條原則

### 1.1 括號裡是什麼就拿什麼當自變數

[▶ 00:00](https://youtu.be/ydrUAIVcGd4?t=0)

一維 Delta 函數的定義和主要性質已經在第 012–013 集講完。萬一遇到的 Delta 函數括號裡不是 $x - x_0$ 而是別的東西，怎麼辦？

- 一樣把括號裡的東西看成一個 $x$ 的函數 $f\left(x\right)$，所以它是性質 5 的特例（[▶ 00:33](https://youtu.be/ydrUAIVcGd4?t=33)）。
- **一貫的原則**：以 Delta 函數括號內的那個東西作為**新的自變數**。先做這個恰當的自變數變換，把舊的 $x$ 換成新的 $z$，形式上就又回到 $\delta\left(z - 0\right)$，可以套已知的性質（[▶ 01:04](https://youtu.be/ydrUAIVcGd4?t=64)）。
- 括號裡的東西很簡單時，不換也沒關係。

（詳細例子見第 [013](013-dirac-delta-properties.md) 集原則二。）

### 1.2 Delta 恆等式要放進積分裡理解

[▶ 01:34](https://youtu.be/ydrUAIVcGd4?t=94)

Delta 函數是很奇怪的函數：

- 它是唯一一個理論物理學家搞出來、最後被數學界接受的數學工具。
- 畫圖就知道它不連續，而且是**無窮大的跳躍不連續**；在不連續點上連一次都不可微分（[▶ 02:04](https://youtu.be/ydrUAIVcGd4?t=124)）。

所以遇到 Delta 函數的恆等式，**必須在積分式之內理解**。為什麼？

> **微分與積分對函數性質的影響**（[▶ 02:37](https://youtu.be/ydrUAIVcGd4?t=157)）
> - **微分**只可能讓函數性質**變差**，頂多持平。例：可微分函數微分一次可能變成不可微分，再微分一次可能變成不連續。
> - **積分**正好相反，只可能讓函數性質**變好**，頂多持平（[▶ 03:11](https://youtu.be/ydrUAIVcGd4?t=191)）。例：不連續函數積分後可能變成連續函數；連續但不可微分的函數積分後可能變成一次可微分（[▶ 03:44](https://youtu.be/ydrUAIVcGd4?t=224)）。

積分能把 Delta 函數的性質變好一點，變得容易檢查。所以以後遇到 Delta 函數的恆等式，總是要**自動在等號兩邊乘上任意函數、在任意積分範圍內對舊自變數積分**，兩邊積出來的值相等，才算成立（[▶ 04:16](https://youtu.be/ydrUAIVcGd4?t=256)）。

**性質 3 也能寫成恆等式**（[▶ 04:46](https://youtu.be/ydrUAIVcGd4?t=286)）：原本的性質 3 是「$\int_a^b f\left(x\right)\delta\left(x - x_0\right)dx = f\left(x_0\right)$（範圍包含 $x_0$），否則為 0」。老師說它也可以改寫成 Delta 函數恆等式的形式，請大家想想為什麼（[▶ 05:18](https://youtu.be/ydrUAIVcGd4?t=318)）。

> 以下**不是逐字稿內容**，是依 Griffiths Eq. (1.91) 推論的板書內容與理由：
> $$
> f\left(x\right)\delta\left(x - x_0\right) = f\left(x_0\right)\delta\left(x - x_0\right)
> $$
> 理由：兩邊乘上任意函數 $g\left(x\right)$、在任意 $\left[a, b\right]$ 積分。左邊依性質 3（把 $f g$ 當成被篩選的函數）得 $f\left(x_0\right)g\left(x_0\right)$；右邊 $f\left(x_0\right)$ 是常數，提出來後再用性質 3 也得 $f\left(x_0\right)g\left(x_0\right)$。範圍不含 $x_0$ 時兩邊都是 0。所以兩邊在積分意義下相等。

---

## 2. 三維 Delta 函數

[▶ 05:18](https://youtu.be/ydrUAIVcGd4?t=318)

電磁學中用得最廣的是**三維** Delta 函數；一維、二維偶爾用到。

### 2.1 定義

[▶ 05:48](https://youtu.be/ydrUAIVcGd4?t=348)

> **三維 Delta 函數（直角座標）**
> $$
> \delta^3\left(\vec{r} - \vec{r}_0\right) \equiv \delta\left(x - x_0\right)\,\delta\left(y - y_0\right)\,\delta\left(z - z_0\right)
> $$
> 其中 $\vec{r} = x\vec{e}_x + y\vec{e}_y + z\vec{e}_z$，$\vec{r}_0 = x_0\vec{e}_x + y_0\vec{e}_y + z_0\vec{e}_z$（[▶ 06:50](https://youtu.be/ydrUAIVcGd4?t=410)）。

- 右邊三個都是一維 Delta 函數，自變數分別是三維直角座標的 $x$、$y$、$z$。一維的定義和性質講清楚了，三個一乘就可以用來定義原本還不知道是什麼的三維 Delta 函數（[▶ 07:20](https://youtu.be/ydrUAIVcGd4?t=440)）。
- **上標 3**：有些書或老師會寫 $\delta^3$ 強調三維。老師認為不寫也不會誤會，因為括號裡是向量；但如果常遇到二維 Delta 函數（也是這樣寫），怕搞混就寫上（[▶ 06:19](https://youtu.be/ydrUAIVcGd4?t=379)）。【口頭】「符號越寫越複雜，到最後把自己搞死。」

### 2.2 性質 1：函數值與「其他」的意思

[▶ 07:52](https://youtu.be/ydrUAIVcGd4?t=472)

> **性質 1**
> $$
> \delta^3\left(\vec{r} - \vec{r}_0\right) =
> \begin{cases}
> \left(+\infty\right)^3, & \vec{r} = \vec{r}_0\\
> 0, & \text{其他}
> \end{cases}
> $$

- **為什麼寫 $\left(+\infty\right)^3$**：這個正無窮大是三個正無窮大相乘。當然 $\left(+\infty\right)^3$ 還是正無窮大，但為了觀念清楚，三次方最好留著，告訴你它是怎麼來的、是什麼樣的正無窮大（[▶ 08:22](https://youtu.be/ydrUAIVcGd4?t=502)）。
- 正無窮大有很多種：$\infty$、$\infty^2$、$\infty^3$、$\infty^{10}$、$\log\infty$、$e^{\infty}$ 都不一樣。不要全用 $\infty$ 表示，免得纏在一起。

**「其他」是什麼**（[▶ 09:58](https://youtu.be/ydrUAIVcGd4?t=598)、[▶ 11:17](https://youtu.be/ydrUAIVcGd4?t=677)）：顧名思義，只要不是 $\vec{r} = \vec{r}_0$ 就是其他。所以其他包含各種可能：

| 類別 | 條件 | 依定義代入 |
|---|---|---|
| 其他第一類 | $x \neq x_0$ 且 $y \neq y_0$ 且 $z \neq z_0$ | $0\cdot 0\cdot 0 = 0^3 = 0$，當然是 0（[▶ 12:18](https://youtu.be/ydrUAIVcGd4?t=738)） |
| 其他第二類 | $x \neq x_0$ 但 $y = y_0$ 且 $z = z_0$ | $0\cdot\left(+\infty\right)\cdot\left(+\infty\right) = 0\cdot\left(+\infty\right)^2$（[▶ 12:52](https://youtu.be/ydrUAIVcGd4?t=772)） |
| ⋯ | 其他組合 | ⋯ |

### 2.3 思考題：為什麼 0 乘上無窮大的平方是 0

[▶ 13:22](https://youtu.be/ydrUAIVcGd4?t=802)

大一微積分學極限時應該學過（[▶ 13:52](https://youtu.be/ydrUAIVcGd4?t=832)）：

- $0\times\left(\text{有限數}\right) = 0$；$\left(\text{有限數}\right)/\left(\pm\infty\right) = 0$。
- $\left(\text{有限數}\right)\times\left(\pm\infty\right)$ 仍發散到 $\pm\infty$；有限數為正時正負號不變，為負時顛倒（[▶ 14:24](https://youtu.be/ydrUAIVcGd4?t=864)）。
- **$0\times\left(\pm\infty\right)$ 是未定式**（[▶ 14:55](https://youtu.be/ydrUAIVcGd4?t=895)）。為什麼未定？因為根本不知道那個 0 是怎麼來的、那個無窮大是怎麼來的。言下之意：如果知道它們各自怎麼來，這個乘積就應該能算出來。

> **思考題**（[▶ 15:26](https://youtu.be/ydrUAIVcGd4?t=926)、[▶ 18:31](https://youtu.be/ydrUAIVcGd4?t=1111)）：其他第二類裡，$0\times\left(+\infty\right)^2$——無窮大是平方、0 只有一次方，「無窮大比 0 多一個，怎麼還搞不過 0？」為什麼它等於 0，而不是正無窮大？不是要你算，是看你觀念正不正確。

【口頭】老師說「我剛才講課設計得不好，已經把答案洩露出去了，回去想想看」（[▶ 15:57](https://youtu.be/ydrUAIVcGd4?t=957)）。

> 以下**不是逐字稿內容**，是依第 012 集 Delta 函數定義與本集 1.2 節推論的一種答法：
> 1. **這個 0 是「真的 0」，不是「趨近 0」**。$x \neq x_0$ 時，只要 $\varepsilon$ 小到 $\varepsilon < \left|x - x_0\right|$，$\delta_\varepsilon\left(x - x_0\right)$ 就**恰好等於 0**（第 012 集的方塊外函數值永遠是 0）。所以取極限前，乘積就已經是 $0\times\dfrac{1}{\varepsilon^2} = 0$，取極限還是 0。未定式只發生在「0」本身是一個趨近 0 的量時；這裡知道 0 是怎麼來的，就不是未定式。
> 2. **放進積分裡看也一樣**（1.2 節原則）：對 $\left(x, y, z\right)$ 積分時，$x \neq x_0$ 那一整片區域的 $x$ 積分 $\int\delta\left(x - x_0\right)dx$ 只要不含 $x_0$ 就是 0，不管 $y$、$z$ 的因子多大，乘起來都是 0。
>
> 「答案洩露」可能指老師剛才強調的「0 是怎麼來的、無窮大是怎麼來的」那句話。

### 2.4 性質 2：篩選性質

[▶ 08:55](https://youtu.be/ydrUAIVcGd4?t=535)

> **性質 2**（依 Griffiths Eq. (1.98) 寫出，逐字稿未唸出板書）
> $$
> \int_{\Omega} f\left(\vec{r}\right)\delta^3\left(\vec{r} - \vec{r}_0\right)d^3 r =
> \begin{cases}
> f\left(\vec{r}_0\right), & \vec{r}_0 \in \Omega\text{（內部）}\\
> 0, & \vec{r}_0 \notin \Omega
> \end{cases}
> $$
> $f$ 在 $\vec{r}_0$ 連續。

- **證明**：根據三維 Delta 函數的定義，加上一維 Delta 函數的性質 3（$x$、$y$、$z$ 各用一次）（[▶ 09:28](https://youtu.be/ydrUAIVcGd4?t=568)）。
- **寫成恆等式**（[▶ 16:58](https://youtu.be/ydrUAIVcGd4?t=1018)）：和一維性質 3 一樣，性質 2 也可以改寫成三維 Delta 函數的恆等式。不管一維、二維還是三維，**只要是 Delta 函數的恆等式，一律看成在積分裡面才成立**（[▶ 17:28](https://youtu.be/ydrUAIVcGd4?t=1048)）。懂一維性質 3 為什麼能寫成恆等式，這裡也就懂了：兩邊做積分，看會不會相等（[▶ 17:59](https://youtu.be/ydrUAIVcGd4?t=1079)）。

> 以下**不是逐字稿內容**，是依 1.2 節推論的恆等式形式：$f\left(\vec{r}\right)\delta^3\left(\vec{r} - \vec{r}_0\right) = f\left(\vec{r}_0\right)\delta^3\left(\vec{r} - \vec{r}_0\right)$。特別地，取 $f = 1$ 得 $\int_{\Omega}\delta^3\left(\vec{r} - \vec{r}_0\right)d^3 r = 1$（$\vec{r}_0$ 在 $\Omega$ 內），這在 3.5 節會用到。

`⚠️ 待確認`：性質 2 與它的恆等式形式，逐字稿都沒唸出板書，上面依 Griffiths 與一維性質 3 寫出。

【課本補充】Griffiths §1.5.3（p. 50）Eq. (1.96)–(1.98)：$\delta^3\left(\vec{r}\right) = \delta\left(x\right)\delta\left(y\right)\delta\left(z\right)$，全空間積分 $\int\delta^3\left(\vec{r}\right)d\tau = 1$，以及 $\int f\left(\vec{r}\right)\delta^3\left(\vec{r} - \vec{a}\right)d\tau = f\left(\vec{a}\right)$。

---

## 3. 重要恆等式：向量場 e_r/r² 的散度

[▶ 22:44](https://youtu.be/ydrUAIVcGd4?t=1364)

這件事至關重要：雖然是數學，但是為了電磁學（尤其是靜電學）的應用而講。要證明：

$$
\nabla\cdot\left[\frac{\left(x - x'\right)\vec{e}_x + \left(y - y'\right)\vec{e}_y + \left(z - z'\right)\vec{e}_z}{\left|\vec{r} - \vec{r}\,'\right|^3}\right] = 4\pi\,\delta^3\left(\vec{r} - \vec{r}\,'\right)
$$

被取散度的是一個向量場：$x$ 分量是 $\dfrac{x - x'}{\left|\vec{r} - \vec{r}\,'\right|^3}$，$y$、$z$ 分量同理（[▶ 23:17](https://youtu.be/ydrUAIVcGd4?t=1397)）。右邊就是剛講完的三維 Delta 函數（[▶ 23:49](https://youtu.be/ydrUAIVcGd4?t=1429)）。

### 3.1 場點、源點、相對位置向量

[▶ 24:21](https://youtu.be/ydrUAIVcGd4?t=1461)

這個向量場可以改寫成更好的形式。課本引入了一個非常好的符號，能幫我們釐清觀念。課本裡有三個位置向量，寫的時候小心不要搞混（[▶ 24:51](https://youtu.be/ydrUAIVcGd4?t=1491)）：

| 名稱 | 符號 | 意思 |
|---|---|---|
| **場點**（field point）的位置向量 | $\vec{r}$ | 電磁學的焦點是電場和磁場。要測量空間中某一點的場值，就把探測器擺在那裡；那個點的位置向量（[▶ 25:23](https://youtu.be/ydrUAIVcGd4?t=1523)） |
| **源點**（source point）的位置向量 | $\vec{r}\,'$ | 場是由「源」產生的：電荷、電流產生電場和磁場。電荷所在的點叫源點，它相對於事先選好的慣性系原點的位置向量（[▶ 25:56](https://youtu.be/ydrUAIVcGd4?t=1556)、[▶ 26:26](https://youtu.be/ydrUAIVcGd4?t=1586)） |
| **場相對於源**的位置向量 | $\vec{\mathscr{r}} \equiv \vec{r} - \vec{r}\,'$ | 課本用**草寫的 r**。基於**空間平移對稱**（空間平移不變性），真正重要的不是 $\vec{r}$ 和 $\vec{r}\,'$ 本身，而是它（[▶ 26:59](https://youtu.be/ydrUAIVcGd4?t=1619)） |

以後講解靜電學、靜磁學等種種問題，都會遇到場點、源點和相對位置向量（[▶ 27:31](https://youtu.be/ydrUAIVcGd4?t=1651)）。

用這個記號，$\mathscr{r} = \left|\vec{\mathscr{r}}\right|$ 是**相對距離**，$\vec{e}_{\mathscr{r}} = \vec{\mathscr{r}}/\mathscr{r}$ 是沿 $\vec{\mathscr{r}}$ 方向的單位向量（[▶ 28:04](https://youtu.be/ydrUAIVcGd4?t=1684)）。向量場可以寫成：

$$
\frac{\vec{r} - \vec{r}\,'}{\left|\vec{r} - \vec{r}\,'\right|^3} = \frac{\vec{\mathscr{r}}}{\mathscr{r}^3} = \frac{\vec{e}_{\mathscr{r}}}{\mathscr{r}^2}
\qquad\Longrightarrow\qquad
\nabla\cdot\left(\frac{\vec{e}_{\mathscr{r}}}{\mathscr{r}^2}\right) = 4\pi\,\delta^3\left(\vec{\mathscr{r}}\right)
$$

【課本補充】Griffiths §1.1.4（p. 9）Eq. (1.23) 定義 separation vector $\vec{\mathscr{r}} \equiv \vec{r} - \vec{r}\,'$：從源點指向場點。

### 3.2 只看相對位置：∇ 換成 −∇′、平移原點

[▶ 28:35](https://youtu.be/ydrUAIVcGd4?t=1715)

先在直角座標中看。$\nabla = \vec{e}_x\dfrac{\partial}{\partial x} + \vec{e}_y\dfrac{\partial}{\partial y} + \vec{e}_z\dfrac{\partial}{\partial z}$，對場點座標偏微分。被取散度的向量場寫成直角座標分量（[▶ 29:39](https://youtu.be/ydrUAIVcGd4?t=1779)）：

$$
\frac{\left(x - x'\right)\vec{e}_x + \left(y - y'\right)\vec{e}_y + \left(z - z'\right)\vec{e}_z}{\left[\left(x - x'\right)^2 + \left(y - y'\right)^2 + \left(z - z'\right)^2\right]^{3/2}}
$$

分母：先開根號（$1/2$ 次方）得相對距離，再三次方，合起來是 $3/2$ 次方（[▶ 30:09](https://youtu.be/ydrUAIVcGd4?t=1809)）。

**特色**：$x$ 和 $x'$、$y$ 和 $y'$、$z$ 和 $z'$ 通通以**成對相減**的形式出現（[▶ 30:42](https://youtu.be/ydrUAIVcGd4?t=1842)）。所以對 $x$ 偏微和對 $x'$ 偏微只差一個負號（[▶ 31:42](https://youtu.be/ydrUAIVcGd4?t=1902)）：

$$
\frac{\partial}{\partial x}g\left(x - x'\right) = -\frac{\partial}{\partial x'}g\left(x - x'\right)
\quad\Longrightarrow\quad
\nabla\cdot\left(\frac{\vec{e}_{\mathscr{r}}}{\mathscr{r}^2}\right) = -\nabla'\cdot\left(\frac{\vec{e}_{\mathscr{r}}}{\mathscr{r}^2}\right)
$$

其中 $\nabla' = \vec{e}_x\dfrac{\partial}{\partial x'} + \vec{e}_y\dfrac{\partial}{\partial y'} + \vec{e}_z\dfrac{\partial}{\partial z'}$ 對源點座標偏微。

補充（第 [018](018-em-overview-3.md) 集 [▶ 31:36](https://youtu.be/FvwnPzUWK2w?t=1896) 老師回頭複習這段）：這串等式**只在** $\vec{r}$ 與 $\vec{r}\,'$ 永遠以相減形式出現時才成立，不是一般情況都成立。除了 $\nabla = -\nabla'$，老師更強調另一個等式：對 $x, y, z$ 偏微也等於對**相對位置向量 $\vec{\mathscr{r}}$ 的三個分量** $\mathscr{r}_x = x - x'$、$\mathscr{r}_y$、$\mathscr{r}_z$ 偏微，即 $\nabla\cdot\left(\vec{e}_{\mathscr{r}}/\mathscr{r}^2\right) = -\nabla'\cdot\left(\vec{e}_{\mathscr{r}}/\mathscr{r}^2\right) = \nabla_{\mathscr{r}}\cdot\left(\vec{e}_{\mathscr{r}}/\mathscr{r}^2\right)$。用 $\vec{\mathscr{r}}$ 看問題，數學上就等於把原點平移到 $\vec{r}\,'$；老師也說平移後最好繼續用草寫 $\mathscr{r}$，不要改寫成 $r$，免得誤會。

**平移原點**（[▶ 32:36](https://youtu.be/ydrUAIVcGd4?t=1956)、[▶ 35:29](https://youtu.be/ydrUAIVcGd4?t=2129)）：基於這個特色（空間平移不變），計算時可以**暫時把座標原點平移到 $\vec{r}\,'$**。新原點在 $\vec{r}\,'$，等同於 $\vec{r}\,' = \vec{0}$。式子簡化成驗證：

$$
\nabla\cdot\left(\frac{\vec{e}_r}{r^2}\right) \stackrel{?}{=} 4\pi\,\delta^3\left(\vec{r}\right)
$$

### 3.3 天真算法：球座標散度公式得到 0

[▶ 36:03](https://youtu.be/ydrUAIVcGd4?t=2163)

以新原點（$\vec{r}\,'$）為基準，$\vec{e}_r/r^2$ 是**球對稱**的向量場。取散度時當然要配合球對稱，選以新原點為中心的**球座標系**（$r$、$\theta$、$\phi$），不選直角座標（[▶ 36:35](https://youtu.be/ydrUAIVcGd4?t=2195)）。

套球座標散度公式（第 007 集）（[▶ 37:06](https://youtu.be/ydrUAIVcGd4?t=2226)）：

$$
\nabla\cdot\vec{V} = \frac{1}{r^2}\frac{\partial}{\partial r}\left(r^2 V_r\right) + \frac{1}{r\sin\theta}\frac{\partial}{\partial\theta}\left(\sin\theta\,V_\theta\right) + \frac{1}{r\sin\theta}\frac{\partial V_\phi}{\partial\phi}
$$

$\vec{e}_r/r^2$ 的三個球座標分量（[▶ 37:37](https://youtu.be/ydrUAIVcGd4?t=2257)）：

- $V_r = 1/r^2$：$\vec{e}_r$ 已經是 $r$ 方向單位向量，$1/r^2$ 直接就是 $r$ 分量（[▶ 38:09](https://youtu.be/ydrUAIVcGd4?t=2289)）。
- $V_\theta = V_\phi = 0$：看不到 $\vec{e}_\theta$、$\vec{e}_\phi$，那些分量恆為 0，偏微分還是 0（[▶ 38:39](https://youtu.be/ydrUAIVcGd4?t=2319)）。

只剩第一項：

$$
\nabla\cdot\left(\frac{\vec{e}_r}{r^2}\right) = \frac{1}{r^2}\frac{\partial}{\partial r}\left(r^2\cdot\frac{1}{r^2}\right) = \frac{1}{r^2}\frac{\partial}{\partial r}\left(1\right) = 0
$$

常數對 $r$ 偏微是 0（[▶ 39:39](https://youtu.be/ydrUAIVcGd4?t=2379)）。【口頭】老師板書兩度寫錯（漏了平方），「沒有人糾正，你們沒有專心聽講」（[▶ 39:09](https://youtu.be/ydrUAIVcGd4?t=2349)）。

**習題**：不信邪的話，回去用直角座標算，並不太麻煩（[▶ 40:11](https://youtu.be/ydrUAIVcGd4?t=2411)）。

### 3.4 哪裡出錯：公式在原點不能用

[▶ 40:11](https://youtu.be/ydrUAIVcGd4?t=2411)

算出來**恆等於 0**，不是我們要的。如果要證的式子真的成立，右邊應該是：$r = 0$ 時 $4\pi\left(+\infty\right)^3$，其他為 0（[▶ 40:42](https://youtu.be/ydrUAIVcGd4?t=2442)）。剛才哪裡不夠仔細？

> **關鍵**（[▶ 41:12](https://youtu.be/ydrUAIVcGd4?t=2472)）：球座標散度公式裡，$r^2$ 先天就出現在**分母**（$r$ 一次方出現在分子）。不只散度，球座標的旋度、梯度公式裡 $r$ 也會跑到分母（[▶ 41:43](https://youtu.be/ydrUAIVcGd4?t=2503)）。所以這些公式**對 $r = 0$ 不適用**，只能用在 $r \neq 0$。

剛才大剌剌地用球座標散度公式得到 0，這個結論**只適用於 $r \neq 0$**。$r = 0$ 是新原點（$\vec{r}\,'$），不能用這個方法算（[▶ 42:15](https://youtu.be/ydrUAIVcGd4?t=2535)）。

**向量場本身在源點就發散**（[▶ 44:03](https://youtu.be/ydrUAIVcGd4?t=2643)）：不管看原來的形式 $\vec{\mathscr{r}}/\mathscr{r}^3$ 還是平移後的 $\vec{r}/r^3$，分母三次方、分子一次方，大小是 $1/r^2$，在 $\vec{r} = \vec{r}\,'$（平移後 $r = 0$）發散（[▶ 44:34](https://youtu.be/ydrUAIVcGd4?t=2674)、[▶ 45:06](https://youtu.be/ydrUAIVcGd4?t=2706)）。所以預期兩件事：

1. 散度的球座標表達式先天上不能用在 $r = 0$。
2. 由於這個向量場本身的特色，預期它在 $r = 0$ 的散度**會發散**（[▶ 45:36](https://youtu.be/ydrUAIVcGd4?t=2736)）。

所以 $r = 0$ 處的散度**要改用積分方法處理**（[▶ 46:06](https://youtu.be/ydrUAIVcGd4?t=2766)）。

### 3.5 正確算法：散度定理對小球積分

[▶ 47:54](https://youtu.be/ydrUAIVcGd4?t=2874)

把散度拿來做體積分。範圍是以新原點為中心、半徑 $\varepsilon$ 的正圓球體 $\Omega_\varepsilon$，$\varepsilon\to 0^+$（$\varepsilon$ 不趨近 0 也可以）。用散度定理（第 010 集）變成球體表面 $S_\varepsilon$（半徑 $\varepsilon$ 的球面）上的面積分（[▶ 48:25](https://youtu.be/ydrUAIVcGd4?t=2905)、[▶ 48:57](https://youtu.be/ydrUAIVcGd4?t=2937)）：

$$
\int_{\Omega_\varepsilon}\nabla\cdot\left(\frac{\vec{e}_r}{r^2}\right)d^3 r = \oint_{S_\varepsilon}\frac{\vec{e}_r}{r^2}\cdot d\vec{A}
$$

**面積元**（[▶ 49:27](https://youtu.be/ydrUAIVcGd4?t=2967)、[▶ 51:30](https://youtu.be/ydrUAIVcGd4?t=3090)）：$d\vec{A}$ 取外法線方向，沿 $\vec{e}_r$。大小是 $\theta$ 方向的 $d\vec{r}^{\left(\theta\right)}$ 和 $\phi$ 方向的 $d\vec{r}^{\left(\phi\right)}$ 外積取絕對值（第 006 集）：

$$
d\vec{A} = d\vec{r}^{\left(\theta\right)}\times d\vec{r}^{\left(\phi\right)} = \left(r\,d\theta\,\vec{e}_\theta\right)\times\left(r\sin\theta\,d\phi\,\vec{e}_\phi\right) = r^2\sin\theta\,d\theta\,d\phi\;\vec{e}_r
$$

（$h_\theta = r$，$h_\phi = r\sin\theta$，$\vec{e}_\theta\times\vec{e}_\phi = \vec{e}_r$。）【口頭】老師板書先寫錯成 $dr\,d\theta$，「奇怪，怎麼沒有人糾正我的錯誤」（[▶ 51:30](https://youtu.be/ydrUAIVcGd4?t=3090)）。

**計算**（[▶ 49:57](https://youtu.be/ydrUAIVcGd4?t=2997)、[▶ 51:00](https://youtu.be/ydrUAIVcGd4?t=3060)）：

- $\vec{e}_r\cdot\vec{e}_r = 1$。
- 在 $S_\varepsilon$ 上 $r$ 剛好是半徑 $\varepsilon$，是常數；$\dfrac{1}{\varepsilon^2}$ 和 $\varepsilon^2$ 統統消掉。
- 剩下 $\theta$ 從 0 積到 $\pi$、$\phi$ 從 0 積到 $2\pi$（[▶ 52:31](https://youtu.be/ydrUAIVcGd4?t=3151)）：

$$
\oint_{S_\varepsilon}\frac{\vec{e}_r}{r^2}\cdot d\vec{A} = \int_0^{2\pi}\!\!\int_0^{\pi}\frac{1}{\varepsilon^2}\,\varepsilon^2\sin\theta\,d\theta\,d\phi = 4\pi \neq 0
$$

**結論**（[▶ 53:03](https://youtu.be/ydrUAIVcGd4?t=3183)）：

- 如果糊里糊塗以為所有點上散度都是 0，這個積分應該是 0。但散度定理算出來是非零的正數 $4\pi$。
- 回頭反省就知道：散度為 0 的結論只能用在 $r \neq 0$。$r = 0$ 那一點的散度**一定不是 0**，而且是**發散的數**（[▶ 53:33](https://youtu.be/ydrUAIVcGd4?t=3213)）。
- 為什麼一定發散？只有一點不為 0、但是有限的數，積分出來還是 0；要積出非零的值，必須在那一點發散（[▶ 54:05](https://youtu.be/ydrUAIVcGd4?t=3245)）。
- 右邊果然應該是 $4\pi\delta^3\left(\vec{r}\right)$：它對 $\Omega_\varepsilon$ 積分得 $4\pi\times 1 = 4\pi$，兩邊才相等（[▶ 54:41](https://youtu.be/ydrUAIVcGd4?t=3281)）。

$$
\nabla\cdot\left(\frac{\vec{e}_r}{r^2}\right) = 4\pi\,\delta^3\left(\vec{r}\right)
$$

**平移回去**（[▶ 54:41](https://youtu.be/ydrUAIVcGd4?t=3281)、[▶ 55:13](https://youtu.be/ydrUAIVcGd4?t=3313)）：上式是為了計算方便把原點移到 $\vec{r}\,'$ 的結果。原來的原點不在那裡，$\vec{r}\,'$ 不一定是 0。基於空間平移對稱，正確答案是：

$$
\boxed{\;\nabla\cdot\left(\frac{\vec{e}_{\mathscr{r}}}{\mathscr{r}^2}\right) = \nabla\cdot\left[\frac{\vec{r} - \vec{r}\,'}{\left|\vec{r} - \vec{r}\,'\right|^3}\right] = 4\pi\,\delta^3\left(\vec{r} - \vec{r}\,'\right)\;}
$$

這在靜電學裡有很重要的應用（[▶ 55:44](https://youtu.be/ydrUAIVcGd4?t=3344)）。

> 以下**不是逐字稿內容**，是依 3.5 節推論的補充：嚴格來說，要確認右邊是 $4\pi\delta^3$，要對**任意**區域 $\Omega$ 檢查（1.2 節原則）。$\Omega$ 不含原點時，散度處處為 0（3.3 節），積分是 0，$4\pi\delta^3$ 積分也是 0；$\Omega$ 含原點時，把 $\Omega$ 拆成小球 $\Omega_\varepsilon$ 和剩下的部分，剩下部分積分為 0，小球給 $4\pi$，和 $4\pi\int_{\Omega}\delta^3 d^3 r = 4\pi$ 一致。

【課本補充】Griffiths §1.5.1（pp. 45–46）用同一個例子引出 Delta 函數：Eq. (1.84) 直接算得 $\nabla\cdot\vec{v} = 0$，Eq. (1.85) 用半徑 $R$ 的球面算面積分得 $4\pi$，稱之為「悖論」；§1.5.3（p. 50）Eq. (1.99)–(1.100) 給出 $\nabla\cdot\left(\hat{r}/r^2\right) = 4\pi\delta^3\left(\vec{r}\right)$ 與 $\nabla\cdot\left(\hat{\mathscr{r}}/\mathscr{r}^2\right) = 4\pi\delta^3\left(\vec{\mathscr{r}}\right)$，並指出這裡的微分是對場點 $\vec{r}$，$\vec{r}\,'$ 保持固定。

---

## 4. 一頁速查表

### Delta 函數的處理原則

| 原則 | 內容 |
|---|---|
| 變數變換 | 括號裡的東西當新自變數，化回 $\delta\left(z\right)$ |
| 積分內理解 | Delta 恆等式兩邊乘任意函數、在任意範圍積分，相等才算成立。理由：積分只會讓函數變好，微分只會讓函數變差 |
| 性質 3 的恆等式形式 | $f\left(x\right)\delta\left(x - x_0\right) = f\left(x_0\right)\delta\left(x - x_0\right)$ |

### 三維 Delta 函數

| 項目 | 內容 |
|---|---|
| 定義 | $\delta^3\left(\vec{r} - \vec{r}_0\right) \equiv \delta\left(x - x_0\right)\delta\left(y - y_0\right)\delta\left(z - z_0\right)$ |
| 性質 1 | $\vec{r} = \vec{r}_0$：$\left(+\infty\right)^3$（保留三次方）；其他：0 |
| 其他第二類 | $x \neq x_0$、$y = y_0$、$z = z_0$：$0\cdot\left(+\infty\right)^2 = 0$（思考題：這個 0 是「真的 0」） |
| 性質 2 | $\int_{\Omega}f\left(\vec{r}\right)\delta^3\left(\vec{r} - \vec{r}_0\right)d^3 r = f\left(\vec{r}_0\right)$（$\vec{r}_0 \in \Omega$）或 0；由定義 + 一維性質 3 證 |

### $\nabla\cdot\left(\vec{e}_{\mathscr{r}}/\mathscr{r}^2\right) = 4\pi\delta^3\left(\vec{\mathscr{r}}\right)$

| 步驟 | 關鍵 |
|---|---|
| 記號 | 場點 $\vec{r}$、源點 $\vec{r}\,'$、相對位置 $\vec{\mathscr{r}} = \vec{r} - \vec{r}\,'$ |
| 簡化 | $x - x'$ 成對出現 → $\nabla = -\nabla'$ 作用其上；平移原點到 $\vec{r}\,'$ |
| $r \neq 0$ | 球座標：$\frac{1}{r^2}\partial_r\left(r^2\cdot\frac{1}{r^2}\right) = 0$ |
| $r = 0$ | 公式分母有 $r^2$，不能用；場本身在此發散 |
| 積分法 | 散度定理對半徑 $\varepsilon$ 小球：$\oint\frac{1}{\varepsilon^2}\varepsilon^2\sin\theta\,d\theta\,d\phi = 4\pi$ → 原點散度必發散 → $= 4\pi\delta^3$ |

---

## 5. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| $\nabla\cdot\left(\vec{e}_{\mathscr{r}}/\mathscr{r}^2\right) = 4\pi\delta^3\left(\vec{\mathscr{r}}\right)$ | 第 015 集（Helmholtz 定理）；庫侖定律 → 高斯定律微分形式 $\nabla\cdot\vec{E} = \rho/\epsilon_0$（第 019–021 集） |
| 場點、源點、相對位置向量 $\vec{\mathscr{r}}$ | 庫侖定律、電場的積分式（第 016 集起）；Biot–Savart 定律（第 060 集起） |
| 三維 Delta 函數 | 點電荷的電荷密度 $\rho\left(\vec{r}\right) = q\,\delta^3\left(\vec{r} - \vec{r}\,'\right)$；$\nabla^2\left(1/\mathscr{r}\right) = -4\pi\delta^3\left(\vec{\mathscr{r}}\right)$（電位的 Poisson 方程） |

---

## 附：本集一句話總結

> **Delta 恆等式一律放進積分裡看；$\vec{e}_{\mathscr{r}}/\mathscr{r}^2$ 的散度在源點以外處處為 0，但散度定理對任何包住源點的小球都給出 $4\pi$，所以源點藏著一個 $4\pi\delta^3\left(\vec{r} - \vec{r}\,'\right)$。**

---

## ⚠️ 待確認清單

1. [▶ 08:55](https://youtu.be/ydrUAIVcGd4?t=535)、[▶ 16:58](https://youtu.be/ydrUAIVcGd4?t=1018) 三維 Delta 函數的性質 2 及其恆等式形式，逐字稿沒唸出板書；筆記依 Griffiths Eq. (1.98) 與一維性質 3 寫出。

---

*筆記依據中興大學物理系「電磁學（一）」5-2 錄影逐字稿（whisper large-v3-turbo，56:01）與課本 Griffiths Introduction to Electrodynamics 4th Ed. §1.1.4、§1.5.1、§1.5.3 整理。*
