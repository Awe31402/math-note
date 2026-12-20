---
course: 電磁學（二）（中興大學物理系）
episode: 80
lecture: 電磁學（二）11-1 磁向量勢的多極展開
date: 2021-05-14（YouTube 上傳日）
video: https://youtu.be/50sNalsjTkk
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §5.4.2 Eqs. (5.76)–(5.78)（p. 251）、§5.4.3 Eqs. (5.79)–(5.86)（pp. 252–253）（PDF pp. 270–272）
---

# 第 80 集 · 電磁學（二）11-1：磁向量勢的多極展開——A 的界面連接條件寫成座標無關形式、多極展開的設定與數量級、磁單極項為零、磁偶極項與磁偶極矩 [▶ 影片](https://youtu.be/50sNalsjTkk)

← 上一集：[079（界面上的連接條件）](079-magnetostatic-boundary-conditions.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[081（磁向量勢的多極展開（續））](081-multipole-expansion-of-vector-potential-2.md) →

> **課程**：電磁學（二）（Electromagnetism II），國立中興大學物理學系 — 第 80 集
> **講者**：中興大學物理系教授（依第 52 集 `28:20` 與第 65 集 `55:00` 字幕推定為林立教授，待確認，見第 1 集）
> **來源**：YouTube 錄影逐字稿（1:05:19，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §5.4.2–5.4.3（SI 單位制）
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：「界面」→ 介面、「各點」→ 個點、「第零式」→ D0式、「偏導」→ 加坡／偏为分、「連續」→ 连试、「第二式、第三式」→ 第二试／第三试／第三个试词、「磁向量位」→ 词像量式／磁像量式／词效量式／雌相量式／磁效量式、「座標軸」→ 坐标九、「$\vec{e}_y$」→ 以弯、「$\vec{e}_z$」→ 以Z、「這麼寫」→ 这么感谢／该写成、「選取」→ 选举、「$\xi$」→ 可c／CaC／cassi、「$\frac{\partial}{\partial n}$」→ Pascial Pascial N、「推導」→ 推道、「罗马字 I」→ 罗马字1、「靜磁學」→ 近磁学、「靜磁場」→ 进磁场／禁磁场、「議題」→ 词题、「穩恆電流」→ 吻恒电流／温恒电流／稳横、「場點」→ 场面／长点／场景、「近似」→ 禁磁（「近似的表達式」→ 禁磁的表达式）、「泰勒展開」→ 泰勒展盘／Teller展开、「原點」→ 圆点、「源點」→ 远点／圆点／原点、「線電流」→ 限电流／起电流、「有限範圍」→ 有线范围、「磁向量位的多極展開」→ 静电式的多极展开（28:37，口誤或聽錯）、「冪次」→ 密次、「後見之明」→ 后见诗之名、「磁偶極項」→ 词偶迹象／慈偶级／磁偶级像／此偶几项、「磁單極項」→ 慈丹级上／此单几项、「磁荷」→ 慈赫／磁合／磁赫、「磁四極」→ 磁色级、「一票子」→ 一票子（一大串）、「常數」→ 长数、「大括號」→ 花瓜糊／花瓜湖／花瓜壶、「量綱」→ 量刚、「上限」→ 上线、「monopole」→ mono、「dipole」→ dipo／diple、「旋度定理（Stokes 定理）」→ 玄渡定理、「常向量」→ 长向量场／长向量长、「純量場」→ 存量场、「互換」→ 护掉、「順序」→ 顺势、「恆等式」→ 横等式／横的式子、「梯度」→ T度、「領先項」→ 領銜相、「常向量」→ 長算量、「磁偶極」→ 词欧极。`09:26`、`14:12–16:42`、`25:05` 句末、`25:41–26:11`、`30:31–31:01`、`34:23–35:53`、`41:09` 句末、`42:07–42:37`、`47:58–50:28`、`52:30` 句末、`53:24–56:29`（含 `54:54` 的亂碼句）、`1:00:06`、`1:02:06–1:02:36` 前後為擦黑板空檔的 whisper 靜音幻覺字幕，正文略過。

> 前半收掉第 079 集的「小尾巴」：在特選座標下，用 $\nabla\cdot\vec{A} = 0$ 補上 $\partial A_z/\partial z$ 連續，三式分別乘上 $\vec{e}_z, \vec{e}_y, \vec{e}_x$ 相加，得 $\left.\frac{\partial\vec{A}}{\partial z}\right|_1 - \left.\frac{\partial\vec{A}}{\partial z}\right|_2 = -\mu_0\vec{K}$；再把 $z$ 換成「由 2 指向 1 的法向座標 $n$」、$x, y$ 換成「平行於界面的任一方向座標 $\xi$」，得到不依賴座標軸的三式（第 0、I、II 式）。後半進入**磁向量位的多極展開**：有限區域（大小 $l$）裡的穩恆電流，在遠處（$r \gg l$）產生的 $\vec{A}$；原點選在區域裡，真正的小參數是 $r'/r \lesssim l/r$。【口頭】什麼是好的理論物理學家：懂得做好的近似。改成封閉迴路的線電流後，$\frac{1}{\left|\vec{r} - \vec{r}\,'\right|}$ 的泰勒展開和靜電一模一樣；先估數量級 $\frac{\mu_0 I}{4\pi}\frac{l}{r}\left[1, \frac{l}{r}, \left(\frac{l}{r}\right)^2, \ldots\right]$。**磁單極項** $\oint d\vec{r}\,' = \vec{0}$（封閉路徑末點就是起點；源裡沒有磁荷）；所以至少要算到**磁偶極項**。用 Stokes 定理證明恆等式 $\oint\left(\vec{e}_r\cdot\vec{r}\,'\right)d\vec{r}\,' = \int d\vec{a}\,'\times\vec{e}_r$，得 $\vec{A}_{\text{dip}} = \frac{\mu_0}{4\pi}\frac{\vec{m}\times\vec{e}_r}{r^2}$，$\vec{m} \equiv I\int d\vec{a}\,'$。$\vec{m}$ 為什麼叫磁偶極矩，下一集講。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. A 的界面連接條件：座標無關形式](#1-a-的界面連接條件座標無關形式)
  - [1.1 用散度為零補上一式](#11-用散度為零補上一式)
  - [1.2 三式合成一個向量式](#12-三式合成一個向量式)
  - [1.3 改寫成不依賴座標軸](#13-改寫成不依賴座標軸)
- [2. 多極展開的設定](#2-多極展開的設定)
- [3. 泰勒展開與數量級](#3-泰勒展開與數量級)
- [4. 磁單極項為零](#4-磁單極項為零)
- [5. 磁偶極項](#5-磁偶極項)
  - [5.1 恆等式：線積分化成面積分](#51-恆等式線積分化成面積分)
  - [5.2 磁偶極矩](#52-磁偶極矩)
- [6. 一頁速查表](#6-一頁速查表)
- [7. 與後續集數的連結](#7-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本（Griffiths 4th Ed.） |
|---|---|---|
| $\vec{A}$ 的連接條件座標無關化 | [▶ 00:00](https://youtu.be/50sNalsjTkk?t=0) | Eqs. (5.76)–(5.78)（p. 251） |
| 多極展開設定、數量級 | [▶ 18:12](https://youtu.be/50sNalsjTkk?t=1092) | Eqs. (5.79)–(5.80)（p. 252） |
| 磁單極項為零 | [▶ 43:07](https://youtu.be/50sNalsjTkk?t=2587) | Eq. (5.82)（p. 253） |
| 磁偶極項、恆等式 | [▶ 50:58](https://youtu.be/50sNalsjTkk?t=3058) | Eqs. (5.83)–(5.86)（p. 253） |

---

## 1. A 的界面連接條件：座標無關形式

[▶ 00:00](https://youtu.be/50sNalsjTkk?t=0)

**回顧**（第 079 集）：特選座標系——界面上一點 $P$，$z$ 軸垂直界面由區域 2 指向區域 1，$x$ 軸沿面電流 $\vec{K}$ 方向。已得：

- 第零式：$\vec{A}_1\left(P\right) = \vec{A}_2\left(P\right)$（$\vec{A}$ 處處連續）；
- 第一式：$\frac{\partial\vec{A}}{\partial x}$、$\frac{\partial\vec{A}}{\partial y}$ 在界面上連續——寫開來是**六個偏導**，每一個都連續，「這個要搞清楚，很重要」；
- 第二式：$\frac{\partial A_y}{\partial z}$ 連續；
- 第三式：$\left.\frac{\partial A_x}{\partial z}\right|_1 - \left.\frac{\partial A_x}{\partial z}\right|_2 = -\mu_0 K$。

講到這裡其實已經用磁向量位改寫完了，只是不太滿意：尤其第一、二、三式依賴非常特殊的座標軸方向選取。第零式本身已經和座標軸無關，第一式很容易改寫，主要處理第二、三式（[▶ 00:31](https://youtu.be/50sNalsjTkk?t=31)–[▶ 01:35](https://youtu.be/50sNalsjTkk?t=95)）。

### 1.1 用散度為零補上一式

[▶ 02:07](https://youtu.be/50sNalsjTkk?t=127)

再講一次：引入磁向量位唯一重要的任務是旋度要對，理論上散度是不是零不在乎；但好幾個例子已經看到，散度為零的 $\vec{A}$ 在技術層面上有它的優越性。所以**選一個散度為零的 $\vec{A}$**：

$$
\nabla\cdot\vec{A} = 0\quad\Rightarrow\quad\frac{\partial A_z}{\partial z} = -\frac{\partial A_x}{\partial x} - \frac{\partial A_y}{\partial y}
$$

根據第一式，右邊兩項在界面上連續，所以對散度為零的 $\vec{A}$ 來說，**$\frac{\partial A_z}{\partial z}$ 在界面上也連續**（[▶ 02:40](https://youtu.be/50sNalsjTkk?t=160)）。

### 1.2 三式合成一個向量式

[▶ 03:12](https://youtu.be/50sNalsjTkk?t=192)

把三個式子寫成「區域 1 減區域 2」：

$$
\left.\frac{\partial A_z}{\partial z}\right|_1 - \left.\frac{\partial A_z}{\partial z}\right|_2 = 0,\qquad
\left.\frac{\partial A_y}{\partial z}\right|_1 - \left.\frac{\partial A_y}{\partial z}\right|_2 = 0,\qquad
\left.\frac{\partial A_x}{\partial z}\right|_1 - \left.\frac{\partial A_x}{\partial z}\right|_2 = -\mu_0 K
$$

**Step 1**：第一式兩邊乘上 $\vec{e}_z$，第二式乘上 $\vec{e}_y$，第三式乘上 $\vec{e}_x$（$0$ 乘上單位向量還是 $0$）（[▶ 03:12](https://youtu.be/50sNalsjTkk?t=192)–[▶ 04:14](https://youtu.be/50sNalsjTkk?t=254)）。

**Step 2**：第三式右邊 $-\mu_0 K\vec{e}_x$：在這個特殊座標下 $x$ 軸就沿 $\vec{K}$ 的方向，所以 $K\vec{e}_x$ 就是 $\vec{K}$ 本身。

**Step 3**：三式左加左、右加右（[▶ 04:46](https://youtu.be/50sNalsjTkk?t=286)–[▶ 05:48](https://youtu.be/50sNalsjTkk?t=348)）。用到 $\frac{\partial\vec{e}_x}{\partial z} = \frac{\partial\vec{e}_y}{\partial z} = \frac{\partial\vec{e}_z}{\partial z} = \vec{0}$——**直角座標系的重大特色**——才能把單位向量拿進偏導裡：

$$
\left.\frac{\partial\vec{A}}{\partial z}\right|_1 - \left.\frac{\partial\vec{A}}{\partial z}\right|_2 = -\mu_0\vec{K}
$$

原來的第二、三式，配合 $\nabla\cdot\vec{A} = 0$，合成這一個式子。

### 1.3 改寫成不依賴座標軸

[▶ 06:18](https://youtu.be/50sNalsjTkk?t=378)

仔細想：$z$ 方向是**垂直於界面**的方向；$x$、$y$ 是**平行於界面**的兩個相互正交的方向，$\frac{\partial}{\partial x}$、$\frac{\partial}{\partial y}$ 就是沿這兩個方向對座標變數取偏微分（[▶ 06:18](https://youtu.be/50sNalsjTkk?t=378)、[▶ 06:49](https://youtu.be/50sNalsjTkk?t=409)）。

- 第一式改寫：$\frac{\partial\vec{A}}{\partial\xi}$ 在界面上連續，其中 **$\xi$ 為平行於界面之任一方向上的座標變數**——平行於界面的任何一個方向都可以取一條 $\xi$ 軸，$\xi = 0, 1, 2, 3, \ldots$，就如同選了一條 $x$ 軸一樣（[▶ 07:22](https://youtu.be/50sNalsjTkk?t=442)–[▶ 08:29](https://youtu.be/50sNalsjTkk?t=509)）。
- 上面的合成式不寫 $\frac{\partial}{\partial z}$，寫成 $\frac{\partial}{\partial n}$：**$n$ 是垂直於界面、而且由區域 2 指向區域 1 的方向上的座標變數**（[▶ 08:29](https://youtu.be/50sNalsjTkk?t=509)、[▶ 09:56](https://youtu.be/50sNalsjTkk?t=596)）。

重新畫圖時不畫座標軸了，因為方向可以任意，只在乎「平行於界面」還是「垂直於界面」，以及垂直的話由哪一區指向哪一區。$\xi$ 有「任一」這個字眼；$n$ 沒有，但一定由 2 指向 1——**方向弄錯，式子會差一個負號**（[▶ 10:59](https://youtu.be/50sNalsjTkk?t=659)–[▶ 12:51](https://youtu.be/50sNalsjTkk?t=771)）。

> **靜磁學界面上的連接條件**（[▶ 12:51](https://youtu.be/50sNalsjTkk?t=771)、[▶ 17:12](https://youtu.be/50sNalsjTkk?t=1032)–[▶ 18:12](https://youtu.be/50sNalsjTkk?t=1092)）
>
> 用靜磁場表述（第 079 集，$\vec{n}$ 為由區域 2 指向區域 1 的單位法向量）：
> $$
> \vec{B}_1\left(P\right) - \vec{B}_2\left(P\right) = \mu_0\left(\vec{K}\times\vec{n}\right)
> $$
> 用磁向量位表述（$\vec{A}$ 為**散度為零**的磁向量位）：
> $$
> \text{第 0 式：}\ \vec{A}_1\left(P\right) = \vec{A}_2\left(P\right);\qquad
> \text{第 I 式：}\ \left.\frac{\partial\vec{A}}{\partial\xi}\right|_1 = \left.\frac{\partial\vec{A}}{\partial\xi}\right|_2;\qquad
> \text{第 II 式：}\ \left.\frac{\partial\vec{A}}{\partial n}\right|_1 - \left.\frac{\partial\vec{A}}{\partial n}\right|_2 = -\mu_0\vec{K}
> $$
> 「不要忘記現在的 $\vec{A}$ 是這個 $\vec{A}$」——推導第 II 式時用到了 $\nabla\cdot\vec{A} = 0$。

【課本補充】Griffiths Eqs. (5.76)–(5.78)（p. 251）：$\vec{A}_{\text{above}} = \vec{A}_{\text{below}}$（$\nabla\cdot\vec{A} = 0$ 保證法向分量連續；$\oint\vec{A}\cdot d\vec{l} = \Phi$ 對厚度趨於零的迴路為零，保證切向分量連續），以及 $\frac{\partial\vec{A}_{\text{above}}}{\partial n} - \frac{\partial\vec{A}_{\text{below}}}{\partial n} = -\mu_0\vec{K}$。課本沒有寫出第 I 式（切向偏導連續），老師把它明確列出。

---

## 2. 多極展開的設定

[▶ 18:12](https://youtu.be/50sNalsjTkk?t=1092)

靜電學有靜電位的多極展開，靜磁學也有**磁向量位的多極展開**（multipole expansion）（[▶ 18:12](https://youtu.be/50sNalsjTkk?t=1092)–[▶ 19:48](https://youtu.be/50sNalsjTkk?t=1188)）：

- **問題**：空間某一有限範圍內有穩恆電流分佈，近似計算它在遠處場點產生的靜磁場。直接算靜磁場可能比較難，所以先算磁向量位的近似表達式，再取旋度。所以**不是靜磁場本身的多極展開，而是磁向量位的多極展開**。
- 有限區域的體積大約 $l^3$，$l$ 是那塊區域每個方向上長度的數量級。

**小參數**（[▶ 19:48](https://youtu.be/50sNalsjTkk?t=1188)–[▶ 23:00](https://youtu.be/50sNalsjTkk?t=1380)）：為了做泰勒展開需要小參數。原點通常選在有穩恆電流的有限區域**之內**（選在附近也可以，選在裡面最好）。

- 「遠處」：場點到原點的距離 $r$，大體上就是場點到這一坨電流的距離，$l/r \ll 1$。
- 積分過程中，源點向量 $\vec{r}\,'$ 的長度和方向都變來變去，但長度大體上不會跑出 $l$ 的範圍：$r' \lesssim l$。
- 所以積分過程中真正遇到的小參數是 $\frac{r'}{r}$，它的上限是 $\frac{l}{r} \ll 1$。情況跟上學期靜電位的多極展開一模一樣。

【口頭】**什麼是好的理論物理學家**（[▶ 23:31](https://youtu.be/50sNalsjTkk?t=1411)–[▶ 24:33](https://youtu.be/50sNalsjTkk?t=1473)）：好的理論物理學家是**懂得如何做好的近似**的物理學家。絕對不是把複雜的問題拿過來一點近似都不做、硬算出一個複雜到誰也看不出是什麼的結果。他能做好的近似，是因為先具有好的物理直觀，能從複雜的物理現象中挑出哪個因素最重要、哪個第二重要、哪個第三重要……有了這樣的洞見，才開始做近似。所有的近似在數學上基本上都是泰勒展開：第零階包含他認為最重要的物理，第一階包含第二重要的物理，依此類推。

---

## 3. 泰勒展開與數量級

[▶ 26:41](https://youtu.be/50sNalsjTkk?t=1601)

**出發點**（[▶ 26:41](https://youtu.be/50sNalsjTkk?t=1601)–[▶ 29:42](https://youtu.be/50sNalsjTkk?t=1782)）：電流分佈在有限範圍內，Helmholtz 定理一定成立，所以

$$
\vec{A}\left(\vec{r}\right) = \frac{\mu_0}{4\pi}\int\frac{\vec{J}\left(\vec{r}\,'\right)}{\left|\vec{r} - \vec{r}\,'\right|}d^3r'
$$

一定可以用（得到的是散度為零的 $\vec{A}$）。老師先寫成對區域 $\Omega$ 的體積分，隨即更正：「我不應該這樣子講」——考慮的是**封閉導線中的穩恆線電流**，導線在有限範圍內彎來彎去形成封閉迴路 $L$，所以積分符號要寫成封閉路徑的圈圈。線電流的特色：$I$ 的方向和 $d\vec{r}\,'$ 的方向永遠一致，向量可以掛在 $d\vec{r}\,'$ 上；穩恆電流 $I$ 是常數，拿出來：

$$
\vec{A}\left(\vec{r}\right) = \frac{\mu_0 I}{4\pi}\oint_L\frac{d\vec{r}\,'}{\left|\vec{r} - \vec{r}\,'\right|}
$$

**泰勒展開**（[▶ 31:31](https://youtu.be/50sNalsjTkk?t=1891)–[▶ 33:06](https://youtu.be/50sNalsjTkk?t=1986)）：令 $\alpha$ 為 $\vec{r}$ 與 $\vec{r}\,'$ 的夾角，

$$
\frac{1}{\left|\vec{r} - \vec{r}\,'\right|} = \frac{1}{\sqrt{r^2 - 2rr'\cos\alpha + r'^2}} = \frac{1}{r}\left[1 - 2\frac{r'}{r}\cos\alpha + \left(\frac{r'}{r}\right)^2\right]^{-1/2}
$$

先姑且把 $-2\frac{r'}{r}\cos\alpha + \left(\frac{r'}{r}\right)^2$ 看成小參數做泰勒展開；但要細細計較的小參數是 $\frac{r'}{r}$，裡面有它的一次方和平方，所以展開後還要細心整理，**按照 $\frac{r'}{r}$ 的冪次重新排列**。上學期講過，今天講快一點。

【課本補充】Griffiths Eqs. (5.79)–(5.80)（p. 252）：整理結果正是 Legendre 多項式
$$
\frac{1}{\left|\vec{r} - \vec{r}\,'\right|} = \frac{1}{r}\sum_{n=0}^{\infty}\left(\frac{r'}{r}\right)^n P_n\left(\cos\alpha\right),\qquad
\vec{A}\left(\vec{r}\right) = \frac{\mu_0 I}{4\pi}\sum_{n=0}^{\infty}\frac{1}{r^{n+1}}\oint\left(r'\right)^n P_n\left(\cos\alpha\right)d\vec{r}\,'
$$

**後見之明**（[▶ 33:06](https://youtu.be/50sNalsjTkk?t=1986)、[▶ 33:38](https://youtu.be/50sNalsjTkk?t=2018)）：靜電位展開得到電單極項（電荷項）、電偶極項、電四極項、電八極項……；磁向量位展開應該得到磁單極項（磁荷項）、磁偶極項、磁四極項、磁八極項……。磁四極項的表達式已經蠻複雜，所以接下來只講到磁偶極項；為什麼可以只講到這裡，將來再回頭解釋。

**數量級**（[▶ 36:23](https://youtu.be/50sNalsjTkk?t=2183)–[▶ 41:09](https://youtu.be/50sNalsjTkk?t=2469)）：

- 積分前的真正小參數是 $\frac{r'}{r}$；積分後要把 $r'$ 的上限放進來，認定是 $\frac{l}{r}$。積分過程中 $r$ 是常數可以拿出來，$\alpha$ 和 $r'$ 才變來變去（$r'$ 大體上在 $0$ 和 $l$ 之間）。
- 按冪次排列：$0$ 次方是 $1$，$1$ 次方是 $\frac{l}{r}$，平方有兩項，都是 $\left(\frac{l}{r}\right)^2$，每高一階多乘一個小參數，一階比一階小。
- 設定要求的精確度，自己決定取到哪一階。無窮多項全加起來是確切的；只取到某一項就是近似，誤差的數量級就是下一階的大小。
- 大括號裡每一項都要做 $\oint d\vec{r}\,'$ 的積分，積完會貢獻一個長度量綱，也以 $l$ 體現。積分外分母有 $r$、分子有 $I$：

$$
\left|\vec{A}\right| \sim \frac{\mu_0 I}{4\pi}\,\frac{l}{r}\left[1 + \frac{l}{r} + \left(\frac{l}{r}\right)^2 + \cdots\right]\quad\text{（各階的數量級）}
$$

---

## 4. 磁單極項為零

[▶ 43:07](https://youtu.be/50sNalsjTkk?t=2587)

拆開來一項一項積（[▶ 43:07](https://youtu.be/50sNalsjTkk?t=2587)–[▶ 45:13](https://youtu.be/50sNalsjTkk?t=2713)）：

$$
\vec{A}\left(\vec{r}\right) = \underbrace{\frac{\mu_0 I}{4\pi r}\oint d\vec{r}\,'}_{\text{monopole}} + \underbrace{\frac{\mu_0 I}{4\pi r^2}\oint r'\cos\alpha\,d\vec{r}\,'}_{\text{dipole}} + \underbrace{\frac{\mu_0 I}{4\pi r^3}\oint\left(r'\right)^2\frac{3\cos^2\alpha - 1}{2}d\vec{r}\,'}_{\text{quadrupole}} + \cdots
$$

（老師把展開式中的 $\frac{1}{2}$ 拿出去，寫成 $\frac{1}{r^2}$、$\frac{1}{r^3}$ 的形式；第三項「有言在先，已經有點複雜了，先不要管」。）

**預期**：第零次方項是磁單極項，也就是磁荷項，應該等於零。「這個話要講客氣一點：到目前為止，自然界中還沒有找到磁荷。」更何況這裡根本沒有考慮磁荷——一開始說源是穩恆電流，進一步說是封閉迴路裡的線電流，言下之意源的部分沒有磁荷（[▶ 43:39](https://youtu.be/50sNalsjTkk?t=2619)、[▶ 44:12](https://youtu.be/50sNalsjTkk?t=2652)）。

**直接看為什麼是零**（[▶ 45:13](https://youtu.be/50sNalsjTkk?t=2713)–[▶ 46:45](https://youtu.be/50sNalsjTkk?t=2805)）：$\int d\vec{r}\,'$ 直接積出來是上限減下限。現在是封閉路徑的積分——**封閉路徑的重大特色：末尾點就是初始點**，一減變成零：

$$
\oint_L d\vec{r}\,' = \vec{0}
$$

這和電的情形不一樣（電單極項是總電荷，一般不為零）。小參數展開的最低階領先項等於零，所以近似**無論如何要取到第二項（一階項）**；萬一不幸這項也是零，就被迫要處理下一項。還好這一項通常不是零（[▶ 46:45](https://youtu.be/50sNalsjTkk?t=2805)、[▶ 47:16](https://youtu.be/50sNalsjTkk?t=2836)）。

【課本補充】Griffiths Eq. (5.82)（p. 253）：磁單極項永遠為零，因為積分只是繞封閉迴路一圈的總向量位移。這反映自然界沒有磁單極——這個假設包含在 $\nabla\cdot\vec{B} = 0$ 裡，而整個磁向量位理論都建立在它之上。

---

## 5. 磁偶極項

[▶ 50:58](https://youtu.be/50sNalsjTkk?t=3058)

專心看磁偶極項（[▶ 51:29](https://youtu.be/50sNalsjTkk?t=3089)）：$\cos\alpha$ 是場點方向單位向量和源點方向單位向量的內積，$r'\vec{e}_{r'} = \vec{r}\,'$，所以

$$
\vec{A}_{\text{dip}}\left(\vec{r}\right) = \frac{\mu_0 I}{4\pi r^2}\oint_L r'\cos\alpha\,d\vec{r}\,' = \frac{\mu_0 I}{4\pi r^2}\oint_L\left(\vec{e}_r\cdot\vec{r}\,'\right)d\vec{r}\,'
$$

要證明：這個繞封閉路徑 $L$ 的線積分，可以寫成以 $L$ 為邊界的某個面 $S$ 上的面積分（[▶ 52:00](https://youtu.be/50sNalsjTkk?t=3120)）。

### 5.1 恆等式：線積分化成面積分

[▶ 56:29](https://youtu.be/50sNalsjTkk?t=3389)

**Step 1：旋度定理**（Stokes 定理）對任何行為良好的向量場 $\vec{V}$：$\oint_L\vec{V}\cdot d\vec{l} = \int_S\left(\nabla\times\vec{V}\right)\cdot d\vec{a}$。

**Step 2**：令 $\vec{V} = \vec{C}\,T$，$\vec{C}$ 是**常向量**，$T$ 是行為良好的純量場。$\nabla\times\left(T\vec{C}\right) = T\left(\nabla\times\vec{C}\right) + \nabla T\times\vec{C} = \nabla T\times\vec{C}$（$\nabla\times\vec{C} = \vec{0}$）（[▶ 57:03](https://youtu.be/50sNalsjTkk?t=3423)）：

$$
\vec{C}\cdot\oint_L T\,d\vec{l} = \int_S\left(\nabla T\times\vec{C}\right)\cdot d\vec{a}
$$

左邊的 $\vec{C}$ 是常向量，拿到積分外。

**Step 3**：右邊先把外積順序顛倒（多一個負號），再互換點和叉的位置（三個向量的純量三重積，順序沒變，值不變），負號就不見了（[▶ 57:35](https://youtu.be/50sNalsjTkk?t=3455)–[▶ 58:49](https://youtu.be/50sNalsjTkk?t=3529)）：

$$
\left(\nabla T\times\vec{C}\right)\cdot d\vec{a} = -\left(\vec{C}\times\nabla T\right)\cdot d\vec{a} = -\vec{C}\cdot\left(\nabla T\times d\vec{a}\right) = \vec{C}\cdot\left(d\vec{a}\times\nabla T\right)
$$

$\vec{C}$ 拿到積分外：$\vec{C}\cdot\oint_L T\,d\vec{l} = \vec{C}\cdot\int_S d\vec{a}\times\nabla T$。

**Step 4**：$\vec{C}$ 是任意常向量，可以是 $\vec{e}_x$、$\vec{e}_y$、$\vec{e}_z$，所以（[▶ 58:49](https://youtu.be/50sNalsjTkk?t=3529)、[▶ 59:24](https://youtu.be/50sNalsjTkk?t=3564)）

$$
\oint_L T\,d\vec{l} = \int_S d\vec{a}\times\nabla T
$$

**Step 5**：令純量場 $T\left(\vec{r}\,'\right) = \vec{e}_r\cdot\vec{r}\,'$（作為 $\vec{r}\,'$ 的函數；場點 $\vec{r}$ 在積分過程中固定，$\vec{e}_r$ 是常向量）。很快算出它對 $\vec{r}\,'$ 三個分量取梯度，結果就是 $\vec{e}_r$ 本身：$\nabla' T = \vec{e}_r$。代進去（[▶ 1:01:06](https://youtu.be/50sNalsjTkk?t=3666)、[▶ 1:01:36](https://youtu.be/50sNalsjTkk?t=3696)）：

$$
\boxed{\oint_L\left(\vec{e}_r\cdot\vec{r}\,'\right)d\vec{r}\,' = \int_S d\vec{a}\,'\times\vec{e}_r = -\vec{e}_r\times\int_S d\vec{a}\,'}
$$

【課本補充】Griffiths Eq. (5.84)（p. 253）就是這個式子，引用 Prob. 1.62(e) 的 Eq. (1.108)（$\oint\left(\vec{c}\cdot\vec{r}\right)d\vec{l} = \vec{a}\times\vec{c}$，$\vec{a} = \int d\vec{a}$ 為向量面積）並取 $\vec{c} = \vec{e}_r$。

### 5.2 磁偶極矩

[▶ 1:03:06](https://youtu.be/50sNalsjTkk?t=3786)

終於：磁向量位多極展開的領先項（磁單極項）等於零，所以必須走到泰勒展開的一階項。經由恆等式，磁偶極項（[▶ 1:03:39](https://youtu.be/50sNalsjTkk?t=3819)–[▶ 1:04:41](https://youtu.be/50sNalsjTkk?t=3881)）：

$$
\vec{A}_{\text{dip}}\left(\vec{r}\right) = \frac{\mu_0}{4\pi r^2}\left(I\int_S d\vec{a}\,'\right)\times\vec{e}_r
$$

（故意把 $I$ 和 $\int d\vec{a}\,'$ 寫在一起。）這個積分仍是對源點做的，積分過程中場點向量的長度、方向都不變，$\vec{e}_r$ 是常向量，所以積分範圍到 $d\vec{a}\,'$ 為止。定義

$$
\vec{m} \equiv I\int_S d\vec{a}\,'\qquad\Rightarrow\qquad
\boxed{\vec{A}_{\text{dip}}\left(\vec{r}\right) = \frac{\mu_0}{4\pi}\frac{\vec{m}\times\vec{e}_r}{r^2}}
$$

$\vec{m}$ 定義為**磁偶極矩**（magnetic dipole moment）。為什麼這樣定義、和大一普通物理學過的磁偶極有什麼關聯？「因為時間的關係，這節課超過了一些時間，我們先暫時在這裡打住，下節課從這裡接著講。」

【課本補充】Griffiths Eqs. (5.85)–(5.86)（p. 253）：$\vec{m} \equiv I\int d\vec{a} = I\vec{a}$，$\vec{a}$ 是迴路的「向量面積」；迴路是平面時，$\vec{a}$ 就是圍成的普通面積，方向由右手定則決定（四指沿電流方向）。

---

## 6. 一頁速查表

| 項目 | 結果 | 關鍵一步 |
|---|---|---|
| $\partial A_z/\partial z$ 連續 | 對散度為零的 $\vec{A}$ 成立 | $\frac{\partial A_z}{\partial z} = -\frac{\partial A_x}{\partial x} - \frac{\partial A_y}{\partial y}$ |
| 合成式 | $\left.\frac{\partial\vec{A}}{\partial z}\right|_1 - \left.\frac{\partial\vec{A}}{\partial z}\right|_2 = -\mu_0\vec{K}$ | 三式乘 $\vec{e}_z, \vec{e}_y, \vec{e}_x$ 相加；直角座標單位向量為常向量 |
| 連接條件（$\vec{A}$） | 第 0 式 $\vec{A}$ 連續；第 I 式 $\partial\vec{A}/\partial\xi$ 連續；第 II 式 $\partial\vec{A}/\partial n$ 跳 $-\mu_0\vec{K}$ | $n$ 由 2 指向 1，弄反差負號 |
| 小參數 | $r'/r \lesssim l/r \ll 1$ | 原點選在電流區域內 |
| 數量級 | $\frac{\mu_0 I}{4\pi}\frac{l}{r}\left(\frac{l}{r}\right)^n$ | $\oint d\vec{r}\,'$ 貢獻長度 $\sim l$ |
| 磁單極項 | $\vec{0}$ | $\oint d\vec{r}\,' = \vec{0}$：末點就是起點 |
| 恆等式 | $\oint\left(\vec{e}_r\cdot\vec{r}\,'\right)d\vec{r}\,' = -\vec{e}_r\times\int d\vec{a}\,'$ | Stokes 定理代 $\vec{V} = \vec{C}T$，$T = \vec{e}_r\cdot\vec{r}\,'$ |
| 磁偶極項 | $\vec{A}_{\text{dip}} = \frac{\mu_0}{4\pi}\frac{\vec{m}\times\vec{e}_r}{r^2}$，$\vec{m} = I\int d\vec{a}\,'$ | 恆等式代入 |

---

## 7. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| $\vec{m}$ 為什麼叫磁偶極矩；$\vec{B}_{\text{dip}}$ | 第 081 集 |
| 為什麼只需講到磁偶極項 | 後續（老師說將來再解釋） |
| 第 078 集旋轉球殼外的場像磁偶極 | 第 081 集起 |

---

## 附：本集一句話總結

> **對散度為零的 $\vec{A}$，界面連接條件寫成座標無關的三式（$\vec{A}$ 連續、切向偏導 $\partial\vec{A}/\partial\xi$ 連續、法向偏導 $\partial\vec{A}/\partial n$ 跳 $-\mu_0\vec{K}$）；有限封閉迴路電流的磁向量位以 $r'/r$ 做多極展開，磁單極項因 $\oint d\vec{r}\,' = \vec{0}$ 消失，領先的磁偶極項經 Stokes 定理化為 $\vec{A}_{\text{dip}} = \frac{\mu_0}{4\pi}\frac{\vec{m}\times\vec{e}_r}{r^2}$，$\vec{m} = I\int d\vec{a}\,'$。**

---

## ⚠️ 待確認清單

（本集無待確認項。講者姓名見第 001 集。）

---

*筆記依據中興大學物理系「電磁學（二）」11-1 錄影逐字稿（whisper large-v3-turbo，1:05:19）與課本 Griffiths Introduction to Electrodynamics 4th Ed. §5.4.2–5.4.3 整理。*
