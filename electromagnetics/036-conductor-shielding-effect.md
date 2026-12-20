---
course: 電磁學（一）（中興大學物理系）
episode: 36
lecture: 電磁學（一）12-3 導體的屏蔽效應
date: 2020-12-01（YouTube 上傳日）
video: https://youtu.be/10co6o_xSqA
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §2.5.2 Example 2.10、Fig. 2.47（pp. 100–102）、§3.1.6（pp. 121–123）、Eq. (1.102)（PDF pp. 119–121, 140–142）
---

# 第 36 集 · 電磁學（一）12-3：導體的屏蔽效應——兩種屏蔽、遠在天邊的邊界、Poisson 方程定解的一般表達式 [▶ 影片](https://youtu.be/10co6o_xSqA)

← 上一集：[035（Poisson 含 Laplace 方程的定解唯一性定理）](035-poisson-laplace-uniqueness-theorems.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[037（求解 Laplace 方程之例題一）](037-laplace-equation-example-1.md) →

> **課程**：電磁學（一）（Electromagnetism I），國立中興大學物理學系 — 第 36 集
> **講者**：中興大學物理系教授（姓名待確認，見第 001 集待確認清單）
> **來源**：YouTube 錄影逐字稿（51:13，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §2.5.2、§3.1.6（SI 單位制）
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課堂討論】` 講者問、學生答
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：「靜電位」→ 静电式／静電是、「靜電場」→ 静电厂／靜電廠、「靜電荷」→ 静电和、「高斯球面」→ 高丝球面、「面積分」→ 几分、「球對稱」→ 球对胜／球队层、「庫侖」→ 破轮、「人住」→ 人柱、「Poisson 方程」→ Person方程／迫送方程／科宋方程／普松方程／普宋方程／Posone方程／投送方程／破頌方程、「Laplace」→ 拉华斯、「呈」→ 程、「常數函數」→ 长数函数、「取值是常數值」→ 曲值是长复值、「解是」→ 解释、「負梯度」→ 负地度、「點電荷」→ 正丘、「效應」→ 哨印、「零正」→ 临正、「$\varepsilon$」→ Y／イプストン／x弱、「$\Omega^\varepsilon$」→ OmegaY、「正圓球」→ 正元球、「$\psi$」→ 普系／普C／PuC／pc、「純量函數、純量場」→ 存量含數、存量炒、「$\nabla^2$」→ 贝拉帕斯算符、「徑向」→ 镜像、「外法線」→ 外发现、「單位向量」→ 单倍上量、「草寫的 $\mathscr{r}$」→ 潮写的R、「立體角積分」→ 立体角积分基调／立体脚积分、「$4\pi$」→ 四盘／四拍／4%、「$\frac{1}{4\pi}$」→ 4 1%／1%、「粗疏」→ 粗书、「場點」→ 长点、「源點」→ 原点／远点、「源產生場」→ 原会产生长、「Dirichlet」→ Dirithely、「Neumann」→ Normand。`17:42–22:12`（含 `18:43`「豬身 壓住」）、`26:25–26:55`、`31:07`、`34:51–38:16`（含 `35:21`「中文字幕 李宗盛」、`36:21` 一句亂碼）為板書空檔的 whisper 靜音幻覺字幕，正文略過。

> 這一集先用第 035 集剛證完的唯一性定理，收尾「三個任意」空腔導體的問題，並留一道思考題。接著講**導體在靜電平衡後的兩種屏蔽效應**：**第一種**是導體把**裡面**的細節屏蔽掉，外面的人只看得到總電量（**不完全**屏蔽）；**第二種**是空腔裡沒有電荷時，導體把**外面**的情況**完全**屏蔽掉——用 Laplace 方程「極值只在邊界」一步證出空腔內 $\vec{E} = \vec{0}$。老師再故意提出一個「矛盾」：導體外部也滿足 Laplace 方程、邊界也等電位，那外面不是也沒電場了嗎？關鍵是外部區域的邊界還有**遠在天邊的那一圈**（$V = 0$）。下半節用**格林第二公式**，挖掉一個小球，推導 **Poisson 方程（含 Laplace 方程）定解的一般表達式**：源產生的體積分，加上邊界上 $\psi$（Dirichlet）和 $\partial\psi/\partial n$（Neumann）的兩項面積分。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 收尾「三個任意」與一道思考題](#1-收尾三個任意與一道思考題)
- [2. 第一種屏蔽效應：裡面被屏蔽（不完全）](#2-第一種屏蔽效應裡面被屏蔽不完全)
- [3. 第二種屏蔽效應：外面被完全屏蔽](#3-第二種屏蔽效應外面被完全屏蔽)
- [4. 老師的「問題」：遠在天邊的那一圈](#4-老師的問題遠在天邊的那一圈)
- [5. Poisson 方程定解的一般表達式](#5-poisson-方程定解的一般表達式)
  - [5.1 挖掉一個小球，套格林第二公式](#51-挖掉一個小球套格林第二公式)
  - [5.2 等號左邊](#52-等號左邊)
  - [5.3 小球面上的兩項](#53-小球面上的兩項)
  - [5.4 整理，換回習慣的記號](#54-整理換回習慣的記號)
- [6. 一頁速查表](#6-一頁速查表)
- [7. 與後續集數的連結](#7-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本（Griffiths 4th Ed.） |
|---|---|---|
| 收尾「三個任意」、思考題 | [▶ 00:00](https://youtu.be/10co6o_xSqA?t=0) | Example 2.10（pp. 100–101）、§3.1.6（pp. 121–123） |
| 第一種屏蔽效應 | [▶ 01:04](https://youtu.be/10co6o_xSqA?t=64) | Example 2.10（p. 101） |
| 第二種屏蔽效應 | [▶ 03:48](https://youtu.be/10co6o_xSqA?t=228) | p. 101、Fig. 2.47（p. 102） |
| 遠在天邊的那一圈 | [▶ 11:03](https://youtu.be/10co6o_xSqA?t=663) | — |
| 定解的一般表達式 | [▶ 22:12](https://youtu.be/10co6o_xSqA?t=1332) | Eq. (1.102)（課本正文沒有這個推導） |

---

## 1. 收尾「三個任意」與一道思考題

[▶ 00:00](https://youtu.be/10co6o_xSqA?t=0)

上一節講到：能不能用剛證完的 Poisson／Laplace 方程**定解唯一性定理**，論證第二章後面那個當初論證不下去、被「三個任意」卡住的問題（第 030 集；第 035 集 §4）？現在用唯一性定理可以證明。

> **思考題**（[▶ 00:32](https://youtu.be/10co6o_xSqA?t=32)）：當初寫的是，情況一和情況二都滿足 Laplace 方程，而且邊界條件一模一樣。有沒有可能：情況二雖然也是 Laplace 方程，但導體表面的**等靜電位值跟情況一不一樣**？如果這樣，外面的靜電場還會是球對稱、還會跟情況一一樣嗎？
> 老師說：「這個思考問題太簡單了，我絕對不會給任何提示，一給提示答案就出來了。」（[▶ 01:04](https://youtu.be/10co6o_xSqA?t=64)）

> 以下**不是逐字稿內容**，是依唯一性定理和高斯定律推論的答案：
> - 設情況二的球面電位是 $V_0'$，無窮遠 $V = 0$。外部區域的 Dirichlet 問題，解 $V = V_0' R / r$ 滿足 Laplace 方程和兩個邊界條件；由唯一性定理，它就是唯一解。所以外面**還是球對稱**，但 $\vec{E} = \dfrac{V_0' R}{r^2}\vec{e}_r$，大小是情況一的 $V_0'/V_0$ 倍，**不一樣**。
> - 但對外面的高斯球面積分，得到裡面的總電量 $4\pi\epsilon_0 R V_0'$。兩種情況裡面的總電量都是 $+q$，所以 $V_0' = V_0 = \dfrac{q}{4\pi\epsilon_0 R}$：**電位值其實不可能不一樣**。
> - 這正是 Griffiths §3.1.6（pp. 121–123）**第二唯一性定理**的情況：不知道導體的電位值，只知道每個導體的總電量，電場仍然唯一。

---

## 2. 第一種屏蔽效應：裡面被屏蔽（不完全）

[▶ 01:04](https://youtu.be/10co6o_xSqA?t=64)

這就是導體在達到靜電平衡之後的**屏蔽效應**（shielding）的應用。第一種：導體把**裡面**的情況屏蔽掉，外面的人看不清裡面的細節（[▶ 01:44](https://youtu.be/10co6o_xSqA?t=104)）：

- 裡面挖了一個空腔，放 $+q$？
- 一個空腔，放 $+2q$ 和 $-q$？
- 兩個空腔，一個放 $+2q$、一個放 $-q$？
- 兩個空腔，一個放 $+3q$ 和 $+q$、另一個放 $-3q$？
- 挖了三個空腔？……（[▶ 02:15](https://youtu.be/10co6o_xSqA?t=135)）

外面的人看不見，因為被屏蔽掉了。

**但不是完全的屏蔽**（[▶ 02:46](https://youtu.be/10co6o_xSqA?t=166)）：有一件事瞞不過外面的人——**裡面的總靜電荷量是 $+q$**。外面的人有儀器，可以測量一個高斯球面上每一點的靜電場，做面積分，就知道裡面總電量是多少（[▶ 03:17](https://youtu.be/10co6o_xSqA?t=197)）。除此之外，細節通通看不到。

【口頭】「我們當然是不准那個外面的人闖進來，他如果闖進來的話，裡面怎麼一回事他都知道。」所以這叫**絕大部分的屏蔽**，畢竟不是完全的屏蔽（[▶ 03:48](https://youtu.be/10co6o_xSqA?t=228)）。

【課本補充】Griffiths Example 2.10（p. 101）："The conductor conceals from us all information concerning the nature of the cavity, revealing only the total charge it contains."

---

## 3. 第二種屏蔽效應：外面被完全屏蔽

[▶ 03:48](https://youtu.be/10co6o_xSqA?t=228)

反過來的情況。導體**任意形狀**，裡面挖空——也許就是一棟房子，裡面是房間，住著人（[▶ 04:18](https://youtu.be/10co6o_xSqA?t=258)）。人住的區域最好保持**電中性**，所以空腔裡**沒有電荷**。

| | 情況一 | 情況二 |
|---|---|---|
| 導體 | 一開始電中性，任意形狀，挖空住人 | 同一個導體 |
| 外面 | 什麼都沒有，「風平浪靜、風和日麗」（[▶ 04:49](https://youtu.be/10co6o_xSqA?t=289)） | 放一個 $+Q$ 點電荷，「搞不好很大，幾百庫侖，嚇死人」（[▶ 05:19](https://youtu.be/10co6o_xSqA?t=319)） |

情況二：負電荷被感應、吸到靠近 $+Q$ 的那邊，正電荷被排到另一邊。**電荷絕不可能出現在內表面（空腔壁）上**——上次論證過，有好幾種方法可以排除（第 029、030 集）（[▶ 05:19](https://youtu.be/10co6o_xSqA?t=319)、[▶ 05:51](https://youtu.be/10co6o_xSqA?t=351)）。

**用 Laplace 方程證明**（[▶ 05:51](https://youtu.be/10co6o_xSqA?t=351)）：

**Step 1：選區域**：$\Omega$ = 人住的那塊區域（空腔）。$\partial\Omega$ = 空腔的表面。

**Step 2：方程**：空腔內處處沒有靜電荷，$V$ 滿足的不是 Poisson 方程，是 **Laplace 方程**（[▶ 06:58](https://youtu.be/10co6o_xSqA?t=418)）。

**Step 3：邊界**：達到靜電平衡後整個導體等靜電位，包括空腔表面（[▶ 06:23](https://youtu.be/10co6o_xSqA?t=383)）。所以 $V\big|_{\partial\Omega} = V_0$（常數）。

**Step 4：極值**：Laplace 方程的解，極大值、極小值都出現在邊界上（第 034 集 §5）。邊界上處處是 $V_0$，所以**極大值 = 極小值 = $V_0$**（[▶ 07:28](https://youtu.be/10co6o_xSqA?t=448)）。

**Step 5：結論**：$V$ 是常數函數，取負梯度 $\vec{E} = -\nabla V = \vec{0}$。**空腔裡處處沒有靜電場**，那個人不會受到任何傷害。

外面風和日麗也好，下大雷雨也好，裡面都一樣，什麼事都沒有（[▶ 07:58](https://youtu.be/10co6o_xSqA?t=478)）。

> **第二種屏蔽效應**（[▶ 08:28](https://youtu.be/10co6o_xSqA?t=508)）：**外部的情況完全被屏蔽掉**。住在房間裡的人，根本搞不清楚外面是什麼都沒有，還是有一個大 $Q$。這是**完全**的屏蔽——「加上完全兩個字強調一下」。

老師複習一次（[▶ 09:29](https://youtu.be/10co6o_xSqA?t=569)–[▶ 10:32](https://youtu.be/10co6o_xSqA?t=632)）：內部 $\rho = 0$ → Laplace 方程；邊界等電位 → 極大 = 極小 → 常數 → $\vec{E} = \vec{0}$。

【課本補充】Griffiths p. 101、Fig. 2.47（p. 102）用另一種論證：空腔內若有電場線，必從腔壁正電荷出發、終止於腔壁負電荷；把它接上一段在導體內（$\vec{E} = \vec{0}$）的路徑成閉合迴路，$\oint\vec{E}\cdot d\vec{l} > 0$，違反 $\nabla\times\vec{E} = \vec{0}$。課本也舉了雷雨中坐在金屬車裡比較安全、以及接地的法拉第籠（Faraday cage）屏蔽雜散電場，「實際上連雞籠鐵絲網通常都夠用」。

---

## 4. 老師的「問題」：遠在天邊的那一圈

[▶ 09:29](https://youtu.be/10co6o_xSqA?t=569)

「又沒有問題？那又沒有問題，我又有問題，問題好多。」「問題有點嚴重，沒有想到，怎麼都不問。」（[▶ 11:03](https://youtu.be/10co6o_xSqA?t=663)）

**回到第一種屏蔽效應**（[▶ 11:34](https://youtu.be/10co6o_xSqA?t=694)）：

- 有興趣的區域是**導體外部**：$\Omega = \left\{\left|\vec{r}\right| \ge R\right\}$，$R$ 是導體球半徑。
- 外部處處沒有靜電荷，$V$ 也滿足 **Laplace 方程**（[▶ 12:04](https://youtu.be/10co6o_xSqA?t=724)）。
- 導體達到靜電平衡，整個導體等靜電位，外表面當然也是等靜電位 $V_0$。
- 情況一高度球對稱，外面的靜電場是球對稱分佈（[▶ 12:34](https://youtu.be/10co6o_xSqA?t=754)）。

**「矛盾」**（[▶ 13:04](https://youtu.be/10co6o_xSqA?t=784)、[▶ 15:06](https://youtu.be/10co6o_xSqA?t=906)）：用剛才第二種屏蔽的同一套論證——Laplace 方程、邊界等電位 → 極大 = 極小 = $V_0$ → $V$ 是常數 → 外面靜電場是零？那外面怎麼會有靜電場呢？「怎麼搞的？」「我有一個地方故意不講，看你們會不會把它補上去。」（[▶ 13:34](https://youtu.be/10co6o_xSqA?t=814)）

【口頭】「不好意思，這個已經被我畫成像雞蛋，還是從畫裡面太醜。」（[▶ 14:05](https://youtu.be/10co6o_xSqA?t=845)）

【課堂討論】老師問「還有哪一圈？你盡量講」，學生回答後，老師接著說：「**遠在天邊的那一圈**，這個就是關鍵，我剛才故意不講，看看你們會不會想到。」（[▶ 16:07](https://youtu.be/10co6o_xSqA?t=967)）

**解答**（[▶ 16:07](https://youtu.be/10co6o_xSqA?t=967)、[▶ 16:37](https://youtu.be/10co6o_xSqA?t=997)）：外部區域的邊界有**兩部分**：

$$
\partial\Omega = \left\{\left|\vec{r}\right| = R\right\}\ \cup\ \left\{\left|\vec{r}\right| \to \infty\right\},\qquad V\big|_{r = R} = V_0,\qquad V\big|_{r\to\infty} = 0
$$

所以**沒有說極大值跟極小值相等**，取負梯度不會等於 0（[▶ 17:12](https://youtu.be/10co6o_xSqA?t=1032)）。「好險。」

> 要體認到：外面那個區域的邊界，**還有遠在天邊的那一圈**。體認到這個就沒有問題。

> 以下**不是逐字稿內容**，是依本集論證推論的對照：
> - 空腔（第二種屏蔽）：$\partial\Omega$ 只有空腔壁一個面，全部等電位 → $\vec{E} = \vec{0}$。
> - 導體外部（第一種屏蔽）：$\partial\Omega$ 有兩個面，電位 $V_0$ 和 $0$ 不同 → 有電場，極大在球面（$q > 0$）、極小在無窮遠。解是 $V = V_0 R / r$。

---

## 5. Poisson 方程定解的一般表達式

[▶ 22:12](https://youtu.be/10co6o_xSqA?t=1332)

接下來介紹 Poisson 方程（包含 Laplace 方程作為特例）定解的**一般表達式**。推導的起點是格林公式（第 034 集 §6）。（老師先說「格林第一公式」，套用時在 [▶ 27:57](https://youtu.be/10co6o_xSqA?t=1677) 更正：「這是**格林第二公式**，我剛剛講錯了，抱歉抱歉。」）

**符號**：$\psi$ 是滿足 $\nabla^2\psi = h$ 的純量函數（$h \equiv 0$ 就是 Laplace 方程）（[▶ 25:20](https://youtu.be/10co6o_xSqA?t=1520)）。

### 5.1 挖掉一個小球，套格林第二公式

[▶ 22:44](https://youtu.be/10co6o_xSqA?t=1364)

**Step 1：改積分區域**：把格林公式的體積分區域從 $\Omega$ 改成 $\Omega - \Omega^\varepsilon$。$\Omega^\varepsilon$ 是以 $\vec{r}\,'$ 為中心、$\varepsilon \to 0^+$ 為半徑的正圓球區域（[▶ 23:14](https://youtu.be/10co6o_xSqA?t=1394)）。新區域的邊界是 $\partial\Omega + S^\varepsilon$。

- $\varepsilon \to 0^+$ 的極限下，被挖掉的只是 $\vec{r}\,'$ 一個點（[▶ 23:46](https://youtu.be/10co6o_xSqA?t=1426)、[▶ 24:16](https://youtu.be/10co6o_xSqA?t=1456)）。

**Step 2：選 $u$、$v$**（[▶ 25:20](https://youtu.be/10co6o_xSqA?t=1520)）：

$$
u = \psi\left(\vec{r}\right),\qquad v = -\frac{1}{4\pi\left|\vec{r} - \vec{r}\,'\right|}
$$

這個 $v$ 以前遇過，被 Laplace 算符作用後得到 Delta 函數（第 018 集；Griffiths Eq. (1.102) $\nabla^2\left(1/\mathscr{r}\right) = -4\pi\delta^3\left(\vec{\mathscr{r}}\right)$）：

$$
\nabla^2 v = \delta^3\left(\vec{r} - \vec{r}\,'\right)
$$

**Step 3：代入格林第二公式**（$\vec{n}$ 是 $\Omega - \Omega^\varepsilon$ 的外法線）（[▶ 27:25](https://youtu.be/10co6o_xSqA?t=1645)–[▶ 28:29](https://youtu.be/10co6o_xSqA?t=1709)）：

$$
\iiint_{\Omega - \Omega^\varepsilon}\left[\psi\,\delta^3\left(\vec{r} - \vec{r}\,'\right) - v\,h\left(\vec{r}\right)\right]d^3 r = \oiint_{\partial\Omega + S^\varepsilon}\left(\psi\frac{\partial v}{\partial n} - v\frac{\partial\psi}{\partial n}\right)dA
$$

這裡 $\nabla^2 u = \nabla^2\psi = h$，因為 $\psi$ 滿足 Poisson 方程。

### 5.2 等號左邊

[▶ 28:29](https://youtu.be/10co6o_xSqA?t=1709)

- **第一項是 0**（[▶ 29:03](https://youtu.be/10co6o_xSqA?t=1743)）：被積分掉的變數是 $\vec{r}$，積分區域 $\Omega - \Omega^\varepsilon$ 剛好把 $\vec{r}\,'$ 挖掉了，不包含 $\vec{r} = \vec{r}\,'$ 那一點，所以乘上 Delta 函數的積分是 0。「小心哦，這一項是零哦。」
- 只剩第二項，負負得正（[▶ 29:33](https://youtu.be/10co6o_xSqA?t=1773)）：

$$
\text{左邊} = \frac{1}{4\pi}\iiint_{\Omega - \Omega^\varepsilon}\frac{h\left(\vec{r}\right)}{\left|\vec{r} - \vec{r}\,'\right|}d^3 r
$$

### 5.3 小球面上的兩項

[▶ 30:05](https://youtu.be/10co6o_xSqA?t=1805)

等號右邊拆成 $\partial\Omega$ 上的面積分（先留著）和 $S^\varepsilon$ 上的面積分。「我腦袋瓜裡面永遠掛著一件事情：將來要取 $\varepsilon \to 0^+$ 的極限。」（[▶ 30:37](https://youtu.be/10co6o_xSqA?t=1837)）

在 $S^\varepsilon$ 上積分，$\vec{r}$ 變來變去，但 $\left|\vec{r} - \vec{r}\,'\right|$ **恆等於 $\varepsilon$** 不變（[▶ 32:08](https://youtu.be/10co6o_xSqA?t=1928)）。

**(a) $-v\,\partial\psi/\partial n$ 這一項 → 0**（[▶ 32:41](https://youtu.be/10co6o_xSqA?t=1961)–[▶ 34:12](https://youtu.be/10co6o_xSqA?t=2052)）：

$$
-\oiint_{S^\varepsilon}v\frac{\partial\psi}{\partial n}dA = \frac{1}{4\pi\varepsilon}\oiint_{S^\varepsilon}\frac{\partial\psi}{\partial n}dA
$$

- $\partial\psi/\partial n$ 應該是有限的。【口頭】如果 $\psi$ 真的是靜電位，它和物理量密切相關，負梯度就是靜電場，不應該發散（[▶ 32:41](https://youtu.be/10co6o_xSqA?t=1961)）。
- 估計數量級：$dA$ 跟半徑平方成正比，貢獻 $\varepsilon^2$；前面貢獻 $1/\varepsilon$。整項 $\sim\varepsilon$（[▶ 33:11](https://youtu.be/10co6o_xSqA?t=1991)、[▶ 33:41](https://youtu.be/10co6o_xSqA?t=2021)）。
- $\varepsilon \to 0^+$ 時這一項趨近 0。

老師在 [▶ 38:46](https://youtu.be/10co6o_xSqA?t=2326)–[▶ 39:54](https://youtu.be/10co6o_xSqA?t=2394) 回頭把板書重寫清楚：$S^\varepsilon$ 上有兩項，要分開寫，「我剛才寫得太含混」。

**(b) $\psi\,\partial v/\partial n$ 這一項 → $-\psi\left(\vec{r}\,'\right)$**（[▶ 39:54](https://youtu.be/10co6o_xSqA?t=2394)–[▶ 42:58](https://youtu.be/10co6o_xSqA?t=2578)）：

- $\dfrac{\partial v}{\partial n} = \vec{n}\cdot\nabla v$。$v$ 只跟距離 $\mathscr{r} = \left|\vec{r} - \vec{r}\,'\right|$ 有關，取梯度只管**徑向**分量：
$$
\nabla v = \frac{1}{4\pi\mathscr{r}^2}\vec{e}_{\mathscr{r}}
$$
- **$\vec{n}$ 的方向**（[▶ 40:55](https://youtu.be/10co6o_xSqA?t=2455)、[▶ 41:25](https://youtu.be/10co6o_xSqA?t=2485)）：$\vec{n}$ 是區域 $\Omega - \Omega^\varepsilon$（斜線區域）的外法線，因為是用**這個區域**的體積分代散度定理化成面積分。在 $S^\varepsilon$ 上，外法線**指向球心**，跟徑向正好相反，$\vec{n}\cdot\vec{e}_{\mathscr{r}} = -1$。
- 所以 $\dfrac{\partial v}{\partial n} = -\dfrac{1}{4\pi\varepsilon^2}$。面積元 $dA = \varepsilon^2 d\Omega_{\text{立體角}}$，$\varepsilon^2$ 剛好消掉；立體角積分出 $4\pi$，跟 $\dfrac{1}{4\pi}$ 消掉（[▶ 41:56](https://youtu.be/10co6o_xSqA?t=2516)、[▶ 42:28](https://youtu.be/10co6o_xSqA?t=2548)）：
$$
\oiint_{S^\varepsilon}\psi\frac{\partial v}{\partial n}dA = -\frac{1}{4\pi}\oiint\psi\,d\Omega_{\text{立體角}} \xrightarrow{\varepsilon\to 0^+} -\psi\left(\vec{r}\,'\right)
$$
- 「其實 $\varepsilon$ 跟 $\varepsilon$ 剛好消掉，所以也用不著取什麼極限。」（[▶ 42:28](https://youtu.be/10co6o_xSqA?t=2548)）

**更正**（[▶ 47:12](https://youtu.be/10co6o_xSqA?t=2832)–[▶ 48:51](https://youtu.be/10co6o_xSqA?t=2931)）：老師一開始寫成 $\psi\left(\vec{r}\right)$，下課前回頭更正：球面縮到 $\vec{r}\,'$ 那一點，得到的是 **$\psi$ 在 $\vec{r} = \vec{r}\,'$ 那一點的值**，「不好意思，這邊是 $\vec{r}\,'$，抱歉」。「我弄得太粗疏了，這個講完就下課，因為有點超過時間了。」

> 以下**不是逐字稿內容**，是補充說明：嚴格說，$\varepsilon$ 在面積分本身裡消掉了，但 $\frac{1}{4\pi}\oiint\psi\,d\Omega_{\text{立體角}}$ 是 $\psi$ 在半徑 $\varepsilon$ 球面上的平均，要 $\varepsilon \to 0^+$ 才等於 $\psi\left(\vec{r}\,'\right)$（$\psi$ 連續）。

### 5.4 整理，換回習慣的記號

[▶ 42:58](https://youtu.be/10co6o_xSqA?t=2578)

把各項放回去（[▶ 43:29](https://youtu.be/10co6o_xSqA?t=2609)、[▶ 43:59](https://youtu.be/10co6o_xSqA?t=2639)）；$\varepsilon \to 0^+$ 時 $\Omega - \Omega^\varepsilon$ 只挖掉一點，等同於 $\Omega$：

$$
\frac{1}{4\pi}\iiint_\Omega\frac{h\left(\vec{r}\right)}{\left|\vec{r} - \vec{r}\,'\right|}d^3 r = \oiint_{\partial\Omega}\left(\psi\frac{\partial v}{\partial n} - v\frac{\partial\psi}{\partial n}\right)dA + 0 - \psi\left(\vec{r}\,'\right)
$$

故意把 $\psi\left(\vec{r}\,'\right)$ 搬到等號左邊——它就是**未知待解、要求解的東西**（[▶ 44:34](https://youtu.be/10co6o_xSqA?t=2674)、[▶ 45:05](https://youtu.be/10co6o_xSqA?t=2705)）。

**換回習慣的記號**（[▶ 46:40](https://youtu.be/10co6o_xSqA?t=2800)、[▶ 48:51](https://youtu.be/10co6o_xSqA?t=2931)–[▶ 49:23](https://youtu.be/10co6o_xSqA?t=2963)）：這個式子裡**場點**用 $\vec{r}\,'$、**源點**用 $\vec{r}$，跟以前的符號正好顛倒。顛倒回去，場點用 $\vec{r}$、源點用 $\vec{r}\,'$（對 $\vec{r}\,'$ 積分），「看起來才比較習慣」：

> **Poisson 方程（含 Laplace 方程）定解的一般表達式**（[▶ 45:35](https://youtu.be/10co6o_xSqA?t=2735)、[▶ 46:06](https://youtu.be/10co6o_xSqA?t=2766)）
> $$
> \psi\left(\vec{r}\right) = -\frac{1}{4\pi}\iiint_\Omega\frac{h\left(\vec{r}\,'\right)}{\left|\vec{r} - \vec{r}\,'\right|}d^3 r' + \frac{1}{4\pi}\oiint_{\partial\Omega}\left[\frac{1}{\left|\vec{r} - \vec{r}\,'\right|}\frac{\partial\psi\left(\vec{r}\,'\right)}{\partial n'} - \psi\left(\vec{r}\,'\right)\frac{\partial}{\partial n'}\frac{1}{\left|\vec{r} - \vec{r}\,'\right|}\right]dA'
> $$
> $\vec{n}$ 是 $\partial\Omega$ 的外法線，$\partial/\partial n'$ 對源點 $\vec{r}\,'$ 取。

**看看合不合理**（[▶ 49:54](https://youtu.be/10co6o_xSqA?t=2994)、[▶ 50:24](https://youtu.be/10co6o_xSqA?t=3024)）：

- 第一項：**源產生場**，在 $\Omega$ 區域中積分。
- 邊界上的 $\psi$：就是 **Dirichlet** 邊界條件要告訴我的。
- 邊界上的 $\partial\psi/\partial n$：就是 **Neumann** 邊界條件要給我的。
- 「如果有了源，給定邊界上的值，定解就這樣子出來。這是定解最一般的表達式。」（[▶ 50:55](https://youtu.be/10co6o_xSqA?t=3055)）

> 以下**不是逐字稿內容**，是依記號代換推論的檢查：靜電學中 $h = -\rho/\epsilon_0$，第一項變成 $\dfrac{1}{4\pi\epsilon_0}\displaystyle\iiint_\Omega\frac{\rho\left(\vec{r}\,'\right)}{\left|\vec{r} - \vec{r}\,'\right|}d^3 r'$，正是表述五（第 034 集 §1）。$\Omega$ 是全空間、無窮遠處 $V$ 夠快趨近 0 時，邊界項消失，就回到表述五。

> 以下**不是逐字稿內容**，是依第 035 集唯一性定理推論的提醒：這個式子同時用到邊界上的 $\psi$ 和 $\partial\psi/\partial n$。但由唯一性定理，只給其中一個（Dirichlet 或 Neumann）定解就已經確定，兩個不能隨意同時指定。所以它是定解滿足的**恆等式**，還不是直接可用的解法；要真正用來求解，通常還要再換掉 $v$（之後的格林函數方法）。

---

## 6. 一頁速查表

### 兩種屏蔽效應

| | 第一種 | 第二種 |
|---|---|---|
| 屏蔽掉什麼 | 空腔**裡面**的細節 | 導體**外面**的情況 |
| 完全嗎 | 不完全：外面量得到裡面**總電量**（高斯定律） | **完全**：空腔內 $\vec{E} = \vec{0}$ |
| 區域 $\Omega$ | 導體外部 $r \ge R$ | 空腔（無電荷） |
| 邊界 | 球面 $V_0$ **加上無窮遠 $V = 0$** | 空腔壁，全部 $V_0$ |
| 關鍵一步 | 唯一性定理：外部場只由總電量決定 | Laplace 方程極值在邊界 → 極大 = 極小 → $V$ 常數 |

### 定解的一般表達式

| 步驟 | 關鍵 |
|---|---|
| 區域 | $\Omega - \Omega^\varepsilon$，挖掉以源點為心、半徑 $\varepsilon \to 0^+$ 的小球 |
| 格林第二公式 | $u = \psi$，$v = -\dfrac{1}{4\pi\left|\vec{r} - \vec{r}\,'\right|}$，$\nabla^2 v = \delta^3$ |
| Delta 項 | 積分區域挖掉了那一點 → 0 |
| $S^\varepsilon$ 上 $v\,\partial_n\psi$ | $\sim\dfrac{1}{\varepsilon}\cdot\varepsilon^2 \to 0$ |
| $S^\varepsilon$ 上 $\psi\,\partial_n v$ | $\vec{n}$ 指向球心，$\varepsilon^2$ 消掉、$4\pi$ 消掉 → $-\psi\left(\vec{r}\,'\right)$ |
| 結果 | $\psi\left(\vec{r}\right) = -\dfrac{1}{4\pi}\displaystyle\iiint_\Omega\frac{h}{\mathscr{r}}d^3 r' + \frac{1}{4\pi}\oiint_{\partial\Omega}\left[\frac{1}{\mathscr{r}}\frac{\partial\psi}{\partial n'} - \psi\frac{\partial}{\partial n'}\frac{1}{\mathscr{r}}\right]dA'$ |

---

## 7. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 屏蔽效應、邊界含無窮遠 | 第三章求解 Laplace 方程的例題（第 037 集起：13-1 求解 Laplace 方程之例題一） |
| 定解的一般表達式 | 之後的格林函數、鏡像法 |

---

## 附：本集一句話總結

> **導體能把空腔裡的細節藏起來（但藏不住總電量），也能把外面的一切完全擋在空腔外（Laplace 方程 + 邊界等電位 ⇒ $\vec{E} = \vec{0}$）；判斷時別忘了外部區域還有遠在天邊的那一圈邊界。最後，用格林第二公式挖掉一個小球，得到 Poisson 方程定解的一般表達式：源的體積分加上邊界上 Dirichlet、Neumann 兩項。**

---

## ⚠️ 待確認清單

1. [▶ 16:07](https://youtu.be/10co6o_xSqA?t=967) 學生的回答沒有收音，逐字稿只有老師的「你盡量講」「什麼叫做沒辦法」；學生是否直接答出「無窮遠」，無法確定。

---

*筆記依據中興大學物理系「電磁學（一）」12-3 錄影逐字稿（whisper large-v3-turbo，51:13）與課本 Griffiths Introduction to Electrodynamics 4th Ed. §2.5.2、§3.1.6 整理。*
