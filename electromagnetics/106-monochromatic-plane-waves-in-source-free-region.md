---
course: 電磁學（三）（中興大學物理系）
episode: 106
lecture: 電磁學（三）2-3 無源區中的單頻平面電磁行波
date: 2021-10-08（YouTube 上傳日）
video: https://youtu.be/MugdgYiXlyY
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §9.2.1–9.2.3（pp. 393–400，Eqs. 9.44–9.63）（PDF pp. 412–419）
---

# 第 106 集 · 電磁學（三）2-3：無源區中的單頻平面電磁行波——Helmholtz 方程、橫波條件與「第三個式子」的標準求解步驟、平面波與均勻平面波、波向量、縱向與橫向、k̂、E₀、B₀ 構成右手系 [▶ 影片](https://youtu.be/MugdgYiXlyY)

← 上一集：[105（無源區中的電磁波方程）](105-wave-equation-in-source-free-region.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[107（無源區中的單頻平面電磁行波（續））](107-monochromatic-plane-waves-properties.md) →

> **課程**：電磁學（三）（Electromagnetism III），國立中興大學物理學系 — 第 106 集
> **講者**：中興大學物理系教授（依第 52 集 `28:20` 與第 65 集 `55:00` 字幕推定為林立教授，待確認，見第 1 集）。另：本集 `35:25` 字幕講者自稱「我林立說」（字幕作「我伶俐说」）。
> **來源**：YouTube 錄影逐字稿（35:37，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §9.2（SI 單位制）
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：「單頻」→ 單瓶／单平／单凭／單屏；「行波」→ 形波；「猜解」→ 猜解（正確）；「複數值」→ 負數值／复数题；「糾纏（交織）在一起」→ 缴获在一起（推定）；「取實部」→ 取十步／取实步；「物理場」→ 物理厂；「對 $t$ 的偏微分」→ 对7的篇围／片尾／篇尾／偏尾；「負負得正」→ 负负得症；「Helmholtz」→ Helm-Holtz／Helm Hose；「物理跟數學家」→ 物理跟数学相；「解法」→ 解放；「法拉第定律」→ 法拉第净率；「磁」→ 词；「橫波條件」→ 恒波条件／复杂条件（06:14）；「電場」→ 电厂；「垫的部分」→ 電的部分；「清潔溜溜」→ 清洁溜溜（「三兩下就清潔溜溜」）；「等相位面」→ 等向位面；「橢球面」→ 妥球面；「傅立葉定理」→ 复利液定理／弗利亦定理；「$\vec{E}_0$」→ 一零向量／一灵向量／110／10；「常向量」→ 长向量；「行進方向」→ 行径方向；「$\xi$（ksi）」→ 可C／克c／casi／可思／可思议／κ；「$\tilde{k}$（$k$ 戴帽）」→ K推特／K推头（「推透眉毛」＝「那個眉毛」）；「縱向、橫向」→ 中向、横向（講者玩笑：不是戰國時代的「縱橫家」）；「$\vec{B}_0$」→ 低0／B10；「介質」→ 界之中；「相位角」→ 相位教／向位角／相对像；「高斯定律」→ 高次定律／磁高四定律；「無源」→ 无原／无缘；「倒三角算符」→ 道三角算幅；「消掉」→ 肖酵；「$\frac{1}{c}$」→ 四分之一（29:10）；「向量外積的性質」→ 尚量外积的兴趣；「直角座標系」→ 指角做表现；「同理（亦然）」→ 一人／毅然；「Poynting 向量」→ 拖引擎向量／pointing向量；「抽乱不显」→（「均勻兩個字就省略不寫了」）；「習題」→ 洗题；「我林立」→ 我伶俐；「下課」→ 沙克。整集無靜音幻覺字幕。

> 接續第 105 集的猜解：要的是**單頻行波解**。代入波動方程，時間部分 $e^{-i\omega t}$ 消掉，得到只牽涉空間的 **Helmholtz 方程** $\left(\nabla^2 + k^2\right)\vec{E}\left(\vec{r}\right) = \vec{0}$，$k = \omega/c > 0$；但真正要的是 Maxwell 方程的解，所以還要**橫波條件**（無源高斯定律）與**第三個式子**（法拉第定律給 $\vec{B} = -\frac{i}{\omega}\nabla\times\vec{E}$，安培定律給反方向）。電、磁的方程數學形式一模一樣，只要解一次。**標準步驟**：解電（或磁）的 Helmholtz 方程 → 檢查橫波條件、不滿足的扔掉（增根）→ 代第三個式子得另一半（自動滿足其餘方程，留作習題）→ 取實部。**平面波**：等相位面是平面；空間部分 $\vec{E}_0e^{i\vec{k}\cdot\vec{r}}$，$\vec{k}$ 是**波向量**；$\vec{E}_0$ 是常向量時稱**均勻**平面波（以後省略「均勻」）。靠理論線性與傅立葉定理，只考慮單頻均匀平面行波不失一般性。取 $\vec{k} = k\vec{e}_\xi$，引入縱向（$\xi$）與橫向（$\nabla_T^2$），$\vec{E}_0$、$\vec{B}_0$ 仍要允許是複數（為了將來描述導體中電、磁的相對相位角）。無源高斯定律給 $\vec{k}\cdot\vec{E}_0 = 0$——電磁波是**橫波**；法拉第定律給 $\vec{B}_0 = \frac{k}{\omega}\vec{e}_\xi\times\vec{E}_0$：$\vec{B}_0 \perp \vec{E}_0$，$\left|\vec{B}_0\right| = \left|\vec{E}_0\right|/c$，$\left(\hat{k}, \vec{E}_0, \vec{B}_0\right)$ 構成右手系。Poynting 向量沿 $\hat{k}$——能量傳播方向就是波傳播方向；但計算時要小心（想想看）。習題：算能量密度、動量密度、Poynting 向量，檢查 $S = c^2g$、$S = uc$；「不准先偷看答案」。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 單頻行波：Helmholtz 方程與第三個式子](#1-單頻行波helmholtz-方程與第三個式子)
- [2. 標準求解步驟](#2-標準求解步驟)
- [3. 平面波、均勻平面波與波向量](#3-平面波均勻平面波與波向量)
- [4. 縱向與橫向；複數振幅](#4-縱向與橫向複數振幅)
- [5. 橫波條件與 B₀：右手系](#5-橫波條件與-b₀右手系)
- [6. Poynting 向量與習題](#6-poynting-向量與習題)
- [7. 一頁速查表](#7-一頁速查表)
- [8. 與後續集數的連結](#8-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本（Griffiths 4th Ed.） |
|---|---|---|
| Helmholtz 方程、第三個式子 | [▶ 00:00](https://youtu.be/MugdgYiXlyY?t=0) | §9.2.1（p. 393） |
| 標準求解步驟 | [▶ 09:17](https://youtu.be/MugdgYiXlyY?t=557) | — |
| 平面波、波向量 | [▶ 09:47](https://youtu.be/MugdgYiXlyY?t=587) | Eqs. 9.48–9.49（p. 397） |
| 縱向、橫向、複數振幅 | [▶ 14:32](https://youtu.be/MugdgYiXlyY?t=872) | — |
| 橫波條件、$\vec{B}_0$、右手系 | [▶ 25:03](https://youtu.be/MugdgYiXlyY?t=1503) | Eqs. 9.44–9.52（pp. 395–398） |
| Poynting 向量、習題 | [▶ 31:17](https://youtu.be/MugdgYiXlyY?t=1877) | §9.2.3（pp. 398–400） |

---

## 1. 單頻行波：Helmholtz 方程與第三個式子

[▶ 00:00](https://youtu.be/MugdgYiXlyY?t=0)

**猜解形式**（[▶ 00:00](https://youtu.be/MugdgYiXlyY?t=0)–[▶ 01:01](https://youtu.be/MugdgYiXlyY?t=61)）：上個黑板（第 105 集）寫的是單頻電磁波的**猜解形式**。進一步要求不但單頻、而且是**行波**：上個黑板最右邊的分析很快發現，要行波，空間部分必須取**複數值**，而且取了複數值後要讓空間座標和時間座標交織在一起；取實部得到物理場後才是行波。所以允許電、磁的空間部分取複數值：

$$
\vec{E}\left(\vec{r}, t\right) = \vec{E}\left(\vec{r}\right)e^{-i\omega t},\qquad \vec{B}\left(\vec{r}, t\right) = \vec{B}\left(\vec{r}\right)e^{-i\omega t}
$$

**Step 1：代入波動方程**（[▶ 01:01](https://youtu.be/MugdgYiXlyY?t=61)–[▶ 02:34](https://youtu.be/MugdgYiXlyY?t=154)）：對 $t$ 偏微兩次，每次下來一個 $-i\omega$，$\left(-i\omega\right)^2 = -\omega^2$，負負得正：

$$
\nabla^2\vec{E} - \frac{1}{c^2}\frac{\partial^2\vec{E}}{\partial t^2} = \vec{0}
\quad\Rightarrow\quad
\left[\nabla^2\vec{E}\left(\vec{r}\right) + \frac{\omega^2}{c^2}\vec{E}\left(\vec{r}\right)\right]e^{-i\omega t} = \vec{0}
$$

$\frac{\omega^2}{c^2}$ 開根號是 $\frac{\omega}{c} = \omega\sqrt{\epsilon_0\mu_0}$，定義成 $k$，取 $k > 0$。右側為零，把 $e^{-i\omega t}$ 消掉，只剩空間部分：

$$
\nabla^2\vec{E}\left(\vec{r}\right) + k^2\vec{E}\left(\vec{r}\right) = \vec{0},\qquad
\nabla^2\vec{B}\left(\vec{r}\right) + k^2\vec{B}\left(\vec{r}\right) = \vec{0},\qquad k \equiv \frac{\omega}{c}
$$

單頻時，時間部分就是 $e^{-i\omega t}$ 這麼簡單（$i = \sqrt{-1}$），真正要注意的是空間部分。這兩個方程不管電的、磁的，都統稱 **Helmholtz 方程**——就是 Helmholtz 定理的那個 Helmholtz，「非常優秀的物理和數學家」（[▶ 02:34](https://youtu.be/MugdgYiXlyY?t=154)、[▶ 03:07](https://youtu.be/MugdgYiXlyY?t=187)）。

**Step 2：還要滿足 Maxwell 方程**（[▶ 03:07](https://youtu.be/MugdgYiXlyY?t=187)–[▶ 05:13](https://youtu.be/MugdgYiXlyY?t=313)）：再次強調，真正要的是滿足 Maxwell 方程的解（第 105 集的「增根」警訊）。電的部分除了 Helmholtz 方程，還要滿足

- **無源高斯定律** $\nabla\cdot\vec{E}\left(\vec{r}\right) = 0$——這是**橫波條件**（現在還看不清楚為什麼，將來會明白）；
- **法拉第定律**：$\nabla\times\vec{E} = -\frac{\partial\vec{B}}{\partial t}$，代入猜解形式，對 $t$ 偏微下來一個 $-i\omega$，消掉 $e^{-i\omega t}$，$i\omega$ 除過來、$i$ 搬上來正變負：
$$
\nabla\times\vec{E}\left(\vec{r}\right) = i\omega\vec{B}\left(\vec{r}\right)\quad\Rightarrow\quad\vec{B}\left(\vec{r}\right) = -\frac{i}{\omega}\nabla\times\vec{E}\left(\vec{r}\right)
$$

磁的部分亦然：Helmholtz 方程、橫波條件 $\nabla\cdot\vec{B}\left(\vec{r}\right) = 0$，以及**安培定律**（無源）代入猜解形式：

$$
\nabla\times\vec{B} = \frac{1}{c^2}\frac{\partial\vec{E}}{\partial t}\quad\Rightarrow\quad\vec{E}\left(\vec{r}\right) = \frac{ic^2}{\omega}\nabla\times\vec{B}\left(\vec{r}\right)
$$

（後兩式字幕未念出完整形式，依同樣步驟寫出。）

**只要解一次**（[▶ 05:43](https://youtu.be/MugdgYiXlyY?t=343)–[▶ 07:15](https://youtu.be/MugdgYiXlyY?t=435)）：電的部分方程的數學形式和磁的部分一模一樣，會解電的就會解磁的。表面上要解兩次，「哪有那麼笨」——解一次，另一個用套的。更何況連套都不必：電的部分解出來、檢查橫波條件、再代第三個式子，磁的部分就出來了。

**會不會有疑慮？**（[▶ 07:15](https://youtu.be/MugdgYiXlyY?t=435)–[▶ 08:47](https://youtu.be/MugdgYiXlyY?t=527)）：這樣得出的磁的部分，會滿足磁的 Helmholtz 方程嗎？會滿足橫波條件嗎？代進安培定律那個式子，能得回原來電場的空間部分嗎？**習題**：請學生驗證——「一點都不複雜，三兩下就清潔溜溜」。

> 以下**不是逐字稿內容**，是依向量恆等式推論的驗證：設 $\vec{E}$ 滿足 $\nabla^2\vec{E} + k^2\vec{E} = \vec{0}$ 與 $\nabla\cdot\vec{E} = 0$，令 $\vec{B} = -\frac{i}{\omega}\nabla\times\vec{E}$。
> 1. $\nabla\cdot\vec{B} = -\frac{i}{\omega}\nabla\cdot\left(\nabla\times\vec{E}\right) = 0$。
> 2. 旋度與 Laplace 算符可交換：$\nabla^2\vec{B} + k^2\vec{B} = -\frac{i}{\omega}\nabla\times\left(\nabla^2\vec{E} + k^2\vec{E}\right) = \vec{0}$。
> 3. $\frac{ic^2}{\omega}\nabla\times\vec{B} = \frac{c^2}{\omega^2}\nabla\times\left(\nabla\times\vec{E}\right) = \frac{c^2}{\omega^2}\left[\nabla\left(\nabla\cdot\vec{E}\right) - \nabla^2\vec{E}\right] = \frac{c^2}{\omega^2}k^2\vec{E} = \vec{E}$。

---

## 2. 標準求解步驟

[▶ 08:47](https://youtu.be/MugdgYiXlyY?t=527)

標準的、系統化的一步一步求解步驟（[▶ 08:47](https://youtu.be/MugdgYiXlyY?t=527)、[▶ 09:17](https://youtu.be/MugdgYiXlyY?t=557)）：

1. 由電的 Helmholtz 方程入手，或由磁的入手，二選一。
2. 解出來後，**檢查橫波條件**是否滿足；不滿足的解要扔掉——那是**增根**的部分。
3. 把滿足橫波條件的解代入**第三個式子**，得到另外一半（先解電得磁，先解磁得電）；它自動滿足其餘方程。
4. 不要忘記：物理量要**取實部**。

一般習慣都著重講電的部分，解出來後再代第三個式子得磁的部分（[▶ 19:19](https://youtu.be/MugdgYiXlyY?t=1159)）。

---

## 3. 平面波、均勻平面波與波向量

[▶ 09:47](https://youtu.be/MugdgYiXlyY?t=587)

不只滿足於單頻，還要**單頻平面電磁行波**（[▶ 09:47](https://youtu.be/MugdgYiXlyY?t=587)）。

**定義**（[▶ 10:17](https://youtu.be/MugdgYiXlyY?t=617)、[▶ 10:49](https://youtu.be/MugdgYiXlyY?t=649)）：在任一特定時刻，波的某一個波前（等相位面）的形狀是平面的，叫**平面波**；是球面的，叫**球面波**；當然還有橢球面等等，不在話下。

**單頻平面行波的空間部分**（[▶ 10:49](https://youtu.be/MugdgYiXlyY?t=649)–[▶ 11:51](https://youtu.be/MugdgYiXlyY?t=711)）：

$$
\vec{E}\left(\vec{r}\right) = \vec{E}_0e^{i\vec{k}\cdot\vec{r}}
$$

$\vec{k}$ 的方向就是波的行進方向，以後稱為**波向量**（wave vector）。球面行波長什麼樣，以後遇到再說。

**均勻**（[▶ 11:51](https://youtu.be/MugdgYiXlyY?t=711)–[▶ 12:55](https://youtu.be/MugdgYiXlyY?t=775)）：嚴格說，$\vec{E}_0$ 仍可以是空間座標的函數，平面波還不見得很簡單。$\vec{E}_0$ 進一步是**常向量**時，叫**單頻均勻平面行波**。名詞越來越繁複，以後講課偷懶會省略「均勻」二字，但請大家有默契：要的是均勻的行波解，$\vec{E}_0$ 不再是 $\left(x, y, z\right)$ 的函數，否則不必要地複雜。

**仍然沒有失去一般性**（[▶ 12:55](https://youtu.be/MugdgYiXlyY?t=775)–[▶ 14:32](https://youtu.be/MugdgYiXlyY?t=872)）：

- 一方面，電磁學理論是線性的，可線性疊加——「老天爺給我們一碗飯吃」。
- 另一方面，**傅立葉定理**在背後保護我們：真實世界的電磁波既不是單頻也不是平面波，但任意電磁波都可以寫成各種不同頻率、各種不同行進方向的單頻均勻平面行波的恰當線性組合（要用積分式來寫）。

---

## 4. 縱向與橫向；複數振幅

[▶ 14:32](https://youtu.be/MugdgYiXlyY?t=872)

**選方向**（[▶ 14:32](https://youtu.be/MugdgYiXlyY?t=872)–[▶ 15:33](https://youtu.be/MugdgYiXlyY?t=933)）：令單頻均勻平面行波的行進方向是 $\xi$ 方向（將來在空間取直角座標時，很可能把它取成 $z$ 軸）：

$$
\vec{k} = \tilde{k}\vec{e}_\xi,\qquad \tilde{k} > 0
$$

$\tilde{k} < 0$ 的話行進方向是 $-\xi$；但 $\pm\xi$ 地位平等，懂得正方向就懂得負方向，所以只考慮正方向。

**代入 Helmholtz 方程**（[▶ 15:33](https://youtu.be/MugdgYiXlyY?t=933)–[▶ 17:12](https://youtu.be/MugdgYiXlyY?t=1032)）：$\vec{E}\left(\vec{r}\right) = \vec{E}_0e^{i\tilde{k}\xi}$，$\xi = \vec{r}\cdot\vec{e}_\xi$，所以 $\vec{E}\left(\vec{r}\right)$ 只是 $\xi$ 的函數。Laplace 算符本來對直角座標三個分量偏微，現在只剩對 $\xi$ 偏微兩次那一項（另外兩個是和 $\xi$ 軸垂直平面裡的變數，偏微為零），偏微變全微：

$$
\frac{d^2}{d\xi^2}\left(\vec{E}_0e^{i\tilde{k}\xi}\right) + k^2\vec{E}_0e^{i\tilde{k}\xi} = \left(k^2 - \tilde{k}^2\right)\vec{E}_0e^{i\tilde{k}\xi} = \vec{0}
\quad\Rightarrow\quad\tilde{k} = k = \frac{\omega}{c}
$$

$\tilde{k}$ 就是前面定義的 $k$，「眉毛」可以拿掉。

**縱向與橫向**（[▶ 17:43](https://youtu.be/MugdgYiXlyY?t=1063)–[▶ 18:46](https://youtu.be/MugdgYiXlyY?t=1126)）：以後用**縱向**（行波傳播的方向，即 $\vec{k}$ 的方向）和**橫向**（和 $\vec{k}$ 垂直的方向）這兩個名詞。【口頭】「大家不要誤會，我不是在講戰國時代的縱橫家，這不是歷史課，也不是中國思想史。」橫波條件應該是：$\vec{E}_0$ 的方向垂直於 $\vec{k}$ 的方向；磁的部分 $\vec{B}_0$ 也要在橫向平面裡、和 $\vec{k}$ 垂直（板書少寫了一個向量符號，當場補上）。

**完整寫法**（[▶ 19:50](https://youtu.be/MugdgYiXlyY?t=1190)）：

$$
\vec{E}\left(\vec{r}, t\right) = \vec{E}_0e^{i\left(k\xi - \omega t\right)},\qquad \vec{B}\left(\vec{r}, t\right) = \vec{B}_0e^{i\left(k\xi - \omega t\right)}
$$

**$\vec{E}_0$、$\vec{B}_0$ 仍要允許取複數值**（[▶ 20:20](https://youtu.be/MugdgYiXlyY?t=1220)–[▶ 22:22](https://youtu.be/MugdgYiXlyY?t=1342)）：上個黑板忘了強調，趕快補。現在講的是真空；線性均勻各向同性介質請學生自行推導。將來講電磁波在**導體**中傳播時會看到：單頻平面行波在導體中，電場和磁場有**相對的相位角**。如果 $\vec{E}_0$、$\vec{B}_0$ 都取實數值，取實部後電、磁的相位角一模一樣，沒有相對相位角；為了能描述它，至少要有一個允許取複數值。取實部這個動作很簡單、很機械化，留在最後一步做。

**橫向 Laplace 算符**（[▶ 22:22](https://youtu.be/MugdgYiXlyY?t=1342)–[▶ 24:32](https://youtu.be/MugdgYiXlyY?t=1472)）：引入符號（$T$ 是 transverse，橫向）

$$
\nabla^2 = \underbrace{\frac{\partial^2}{\partial x^2} + \frac{\partial^2}{\partial y^2}}_{\nabla_T^2} + \frac{\partial^2}{\partial z^2}
$$

（$\xi$ 軸取成 $z$ 軸，$x$、$y$ 在橫向平面裡。）均勻平面波的 $\vec{E}_0$ 不是空間座標的函數，$\nabla_T^2$ 作用為零，被偏微的只有 $e^{ik\xi}$，偏微變全微，磁的部分亦然——就是上面的結果。

---

## 5. 橫波條件與 B₀：右手系

[▶ 25:03](https://youtu.be/MugdgYiXlyY?t=1503)

**Step 1：無源高斯定律**（[▶ 25:03](https://youtu.be/MugdgYiXlyY?t=1503)–[▶ 27:04](https://youtu.be/MugdgYiXlyY?t=1624)）：倒三角算符也分橫向部分和縱向部分（對 $\xi$ 偏微）。取散度時 $\vec{E}_0$ 是常向量，橫向偏微為零，只有對 $\xi$ 的一次偏微有作用，拿下一個 $ik$：

$$
\nabla\cdot\left(\vec{E}_0e^{ik\xi}\right) = ik\,\vec{e}_\xi\cdot\vec{E}_0\,e^{ik\xi} = 0
\quad\Rightarrow\quad
\vec{k}\cdot\vec{E}_0 = 0
$$

電場的方向要和波向量垂直——這就是電場的**橫波條件**。磁的部分用磁高斯定律，同理 $\vec{k}\cdot\vec{B}_0 = 0$。所以**電磁波是橫波**。

**Step 2：第三個式子**（[▶ 27:34](https://youtu.be/MugdgYiXlyY?t=1654)–[▶ 28:40](https://youtu.be/MugdgYiXlyY?t=1720)）：來自法拉第定律的變形。取旋度時同樣只有對 $\xi$ 的偏微有作用，帶下 $ik$，$i\cdot\left(-i\right) = 1$：

$$
\vec{B}\left(\vec{r}\right) = -\frac{i}{\omega}\nabla\times\left(\vec{E}_0e^{ik\xi}\right) = \frac{k}{\omega}\vec{e}_\xi\times\vec{E}_0\,e^{ik\xi}
\quad\Rightarrow\quad
\vec{B}_0 = \frac{k}{\omega}\vec{e}_\xi\times\vec{E}_0 = \frac{1}{\omega}\vec{k}\times\vec{E}_0
$$

**Step 3：讀出幾何**（[▶ 28:40](https://youtu.be/MugdgYiXlyY?t=1720)–[▶ 30:45](https://youtu.be/MugdgYiXlyY?t=1845)）：

- 外積性質：$\vec{B}_0$ 和 $\vec{e}_\xi$（即 $\vec{k}$）正交，也和 $\vec{E}_0$ 正交。
- 大小：$\left|\vec{B}_0\right| = \frac{k}{\omega}\left|\vec{E}_0\right| = \frac{1}{c}\left|\vec{E}_0\right|$。
- 電、磁固然都是橫向（都跟 $\vec{k}$ 垂直），這個式子進一步告訴我們：它們跑到橫向平面裡以後**仍然互相垂直**。
- $\vec{k}$、$\vec{E}_0$、$\vec{B}_0$ 不但兩兩垂直，而且按 $\left(\hat{k}, \vec{E}_0, \vec{B}_0\right)$ 的順序排列，構成一個**右手性的直角座標系**。物理場要把整個括號取實部。

【課本補充】Griffiths Eqs. 9.44–9.46（p. 395）用分量寫出同樣的結論（$\tilde{E}_{0z} = \tilde{B}_{0z} = 0$；$\tilde{\vec{B}}_0 = \frac{k}{\omega}\hat{z}\times\tilde{\vec{E}}_0$），Eq. 9.47：$B_0 = \frac{k}{\omega}E_0 = \frac{1}{c}E_0$；Eqs. 9.49–9.52 推廣到任意傳播方向 $\hat{k}$：$\tilde{\vec{B}} = \frac{1}{c}\hat{k}\times\tilde{\vec{E}}$。

---

## 6. Poynting 向量與習題

[▶ 31:17](https://youtu.be/MugdgYiXlyY?t=1877)

**整理**（[▶ 31:17](https://youtu.be/MugdgYiXlyY?t=1877)、[▶ 32:49](https://youtu.be/MugdgYiXlyY?t=1969)）：很大的無源區（不管邊界）、真空中的單頻均勻平面行波解：代入波動方程 → 單頻拆解得 Helmholtz 方程 → 平面波的空間部分 → 橫波條件 → $\vec{B}_0$ 與 $\vec{E}_0$ 正交、$\left(\hat{k}, \vec{E}_0, \vec{B}_0\right)$ 右手系、$\left|\vec{B}_0\right| = \left|\vec{E}_0\right|/c$（量綱也是這個樣子）。

**Poynting 向量**（[▶ 31:17](https://youtu.be/MugdgYiXlyY?t=1877)–[▶ 32:49](https://youtu.be/MugdgYiXlyY?t=1969)）：還可以進一步算 Poynting 向量。

- **方向**：$\vec{E}\times\vec{B}$ 的方向。電場、磁場的方向取實部之前和之後都一樣，不受影響，所以可以直接從 $\vec{E}_0\times\vec{B}_0$ 看：**Poynting 向量的方向和 $\vec{k}$ 一致**。很合理：單頻均勻平面行波傳播的方向，就是能量傳播的方向。
- **計算時要不要小心？什麼地方要小心？想想看**——「答案已經寫在這兒了」。

> 以下**不是逐字稿內容**，是依第 105 集「複數表示法的注意事項」推論的：Poynting 向量是 $\vec{E}$ 和 $\vec{B}$ 的乘積（非線性），必須**先取實部再相乘**，不能用複數場相乘後再取實部。例如 $\vec{E}_0 = E_0e^{i\delta}\vec{e}_x$（$E_0$ 實數）、沿 $z$ 傳播：
> $$
> \vec{E} = E_0\cos\left(kz - \omega t + \delta\right)\vec{e}_x,\quad \vec{B} = \frac{E_0}{c}\cos\left(kz - \omega t + \delta\right)\vec{e}_y,\quad
> \vec{S} = \frac{1}{\mu_0}\vec{E}\times\vec{B} = c\epsilon_0E_0^2\cos^2\left(kz - \omega t + \delta\right)\vec{e}_z
> $$

**習題**（[▶ 33:21](https://youtu.be/MugdgYiXlyY?t=2001)–[▶ 34:23](https://youtu.be/MugdgYiXlyY?t=2063)）：在很大的無源區中，對單頻均勻平面電磁行波計算**能量密度、動量密度、Poynting 向量**（及其大小），檢查 Poynting 向量大小和 $g$ 的關係、和 $u$ 的關係是不是前面講的（第 104 集 $S = c^2g$、$S = uc$）；計算過程要注意什麼問題？下週（第三週）一開始會列出結果做整理複習，再進入下一個子題：**單頻均勻平面電磁行波在兩個絕緣介質交界面上的入反折射**。

> 以下**不是逐字稿內容**，是依上例推論的答案（與 Griffiths Eqs. 9.54–9.63 一致）：$B^2 = E^2/c^2 = \mu_0\epsilon_0E^2$，所以電、磁能量密度相等，
> $$
> u = \epsilon_0E_0^2\cos^2\left(kz - \omega t + \delta\right),\qquad \vec{S} = cu\,\vec{e}_z,\qquad \vec{g} = \frac{\vec{S}}{c^2} = \frac{u}{c}\vec{e}_z
> $$
> 對時間平均（$\left\langle\cos^2\right\rangle = \frac{1}{2}$）：$\left\langle u\right\rangle = \frac{1}{2}\epsilon_0E_0^2$，$\left\langle\vec{S}\right\rangle = \frac{1}{2}c\epsilon_0E_0^2\vec{e}_z$，$\left\langle\vec{g}\right\rangle = \frac{1}{2c}\epsilon_0E_0^2\vec{e}_z$。

【口頭】**不准先偷看答案**（[▶ 34:23](https://youtu.be/MugdgYiXlyY?t=2063)–[▶ 35:25](https://youtu.be/MugdgYiXlyY?t=2125)）：學生要用功，回去立刻做習題；不要偷懶等第三週的影片發布後先偷看答案再回來做——「你如果那樣子做的話，你會被天打雷劈。我林立說你會被天打雷劈，你就會被天打雷劈。」

---

## 7. 一頁速查表

| 項目 | 公式 | 關鍵一步 |
|---|---|---|
| 單頻猜解 | $\vec{E}\left(\vec{r}, t\right) = \vec{E}\left(\vec{r}\right)e^{-i\omega t}$ | 行波要求空間部分為複數 |
| Helmholtz 方程 | $\left(\nabla^2 + k^2\right)\vec{E}\left(\vec{r}\right) = \vec{0}$，$k = \omega/c$ | $\partial_t \to -i\omega$ |
| 第三個式子 | $\vec{B} = -\frac{i}{\omega}\nabla\times\vec{E}$；$\vec{E} = \frac{ic^2}{\omega}\nabla\times\vec{B}$ | 法拉第、安培 |
| 標準步驟 | 解一半 → 橫波條件篩增根 → 第三式得另一半 → 取實部 | 另一半自動滿足其餘方程 |
| 均勻平面波 | $\vec{E}\left(\vec{r}\right) = \vec{E}_0e^{i\vec{k}\cdot\vec{r}}$，$\vec{E}_0$ 常（複）向量 | 線性＋傅立葉 ⇒ 不失一般性 |
| 色散關係 | $\left|\vec{k}\right| = \omega/c$ | 只剩 $d^2/d\xi^2$ |
| 橫波條件 | $\vec{k}\cdot\vec{E}_0 = \vec{k}\cdot\vec{B}_0 = 0$ | 無源高斯定律 |
| $\vec{B}_0$ | $\vec{B}_0 = \frac{1}{\omega}\vec{k}\times\vec{E}_0$，$\left|\vec{B}_0\right| = \left|\vec{E}_0\right|/c$ | $\nabla \to i\vec{k}$ |
| 幾何 | $\left(\hat{k}, \vec{E}_0, \vec{B}_0\right)$ 右手直角系 | |
| Poynting 向量 | 沿 $\hat{k}$；先取實部再相乘 | 乘積非線性 |

---

## 8. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| $u$、$\vec{g}$、$\vec{S}$ 的整理（習題答案） | 第 107 集開頭 |
| 兩絕緣介質交界面的入反折射 | 第 107 集之後 |
| 複數振幅、電磁相對相位角 | 電磁波在導體中的傳播 |
| $\vec{E}_0$ 的方向 | 第 108 集（電磁波的偏振） |

---

## 附：本集一句話總結

> **單頻猜解把波動方程化成 Helmholtz 方程，配合橫波條件篩掉增根、再用法拉第定律從電場得到磁場；對均勻平面波 $\vec{E}_0e^{i\left(\vec{k}\cdot\vec{r} - \omega t\right)}$，得 $\left|\vec{k}\right| = \omega/c$、$\vec{k}\cdot\vec{E}_0 = 0$、$\vec{B}_0 = \vec{k}\times\vec{E}_0/\omega$——電磁波是橫波，$\left(\hat{k}, \vec{E}_0, \vec{B}_0\right)$ 成右手系，能量沿 $\hat{k}$ 傳播。**

---

## ⚠️ 待確認清單

（本集無待確認項。講者姓名見第 001 集；本集 `35:25` 字幕講者自稱「我林立說」，可作佐證。）

---

*筆記依據中興大學物理系「電磁學（三）」2-3 錄影逐字稿（whisper large-v3-turbo，35:37）與課本 Griffiths Introduction to Electrodynamics 4th Ed. §9.2 整理。*
