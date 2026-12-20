---
course: 電磁學（三）（中興大學物理系）
episode: 140
lecture: 電磁學（三）14-1 羅侖茲規範（續）
date: 2022-01-06（YouTube 上傳日）
video: https://youtu.be/O-PgnX5FMU8
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §10.1.3（pp. 440–442，Eqs. 10.8–10.16）、Prob. 10.6（p. 442）（PDF pp. 459–461）
---

# 第 140 集 · 電磁學（三）14-1：Lorenz 規範（續）——實數表示回歸、Lorenz 規範的存在性與可維持性（Griffiths Prob. 10.6 的證明、從 Maxwell 方程出發的宏觀論證、沿時間軸一小步一小步的分析）、無源區中 Lorenz 規範可再簡化為 $\phi = 0$、$\nabla\cdot\vec{A} = 0$、Coulomb 規範與它的缺點 [▶ 影片](https://youtu.be/O-PgnX5FMU8)

← 上一集：[139（Lorenz 規範）](139-lorenz-gauge.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[141（電磁勢的推遲解）](141-retarded-potentials.md) →

> **課程**：電磁學（三）（Electromagnetism III），國立中興大學物理學系 — 第 140 集
> **講者**：中興大學物理系教授（依第 52 集 `28:20`、第 65 集 `55:00`、第 102 集 `16:06`、第 106 集 `35:25` 與第 112 集 `46:37` 字幕推定為林立教授，待確認，見第 1 集）
> **來源**：YouTube 錄影逐字稿（1:05:20，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §10.1.3（SI 單位制）
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課堂討論】` 學生指正、講者回應
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：**靜音／板書時段的幻覺字幕**——`22:22` 句尾至 `24:52`（「是的／1.2」）、`30:32` 句尾至 `32:05`、`33:41` 句尾至 `34:29`、`36:33` 句尾至 `37:26`、`43:20` 句尾至 `45:03`（「以上で終わります」）、`46:35`–`48:05`（「打者 打за热」）、`54:57` 句尾至 `56:42`。這些時段講者在寫板書，沒有內容可還原；第 3 節 $L$、$F$ 的定義與第 4 節的推導，板書式子字幕只念了一部分，依前後文補出並標明。其餘：「複數表示」→ 複数表示；「實數表示」→ 时数表示；「Lorenz 規範」→ 罗伦兹规范／罗伦茨规范／罗伦斯规范／洛伦子规范／洛伦兹规范；「$\phi$」→ C／V／P／Z／fee；「電磁勢」→ 电磁式／电词／电子；「我明白地說」→ 王明特说了（推定）；「$\psi$」→ PoC／PuC／普C／Pose；「生成」→ 形成；「任意的時刻」→ 任意的提成力（推定）；「有源」→ 有缘；「方程」→ 方向（`07:53`）；「偷懶」→ 偷懒不行（推定「偷懶不寫」）；「Lorentz 力方程」→ 罗伦兹利方程；「Maxwell 方程」→ Maxwell function／Mexwell方程／natural function／Nexual Function；「公理式假設」同前；「協變性」→ 写变性；「正負號」→ 政府号；「偏微分」→ 片维分／偏维分／偏尾；「千錘百鍊」→ 千锤百亮；「這門課」→ 正门课；「點」→ 池（推定）；「變數」→ 辩书；「涼快去」→ 两贯去了；「$x, y, z, t$」→ SYZT；「向量」→ 向亮；「$\partial_t$」→ partial partial器；「$\epsilon_0$」→ Y0；「分之」→ 分居；「$\vec{E}$」→ 一；「規範選取」→ 规范全取；「無源區」→ 无缘区／无人区；「$\chi$」→ Kind of／Ki（推定為規範函數，與前文 $\psi$ 同）；「刻意」→ 特意；「撇」→ 片；「順序」→ 顺势；「推導」→ 吹道；「因果律」→ 因果率；「輔助場」→ 辅助常；「Coulomb 規範」→ 库伦规范／库轮规范；「阿彌陀佛」→ 奥弥陀佛。

> 先提醒：第 137 集（13-1）解完共振腔後，**複數表示告一段落**；從第 138 集（13-2）起講電磁勢、電磁輻射，回到**實數表示**。接著交代 Lorenz 規範的兩個問題：**存在性**（一定選得到嗎？）與**可維持性**（初始時刻選定後，時間演化下去還留在 Lorenz 規範嗎？）——若答案是否定的，上週兩堂課白講，而且「選定規範」也失去意義。① 依 Griffiths Prob. 10.6：若 $f \equiv \nabla\cdot\vec{A} + \frac{1}{c^2}\partial_t\phi \ne 0$，解有源波動方程 $\square\psi = -f$（Green 函數法必有解），用 $\psi$ 生成規範變換，新電磁勢就對任意 $\vec{r}$、任意 $t$ 滿足 Lorenz 條件——存在，且因對任意 $t$ 成立，可維持。② 宏觀觀點：Maxwell 方程是公理式假設，對任意時空點成立；由它推出的電磁勢運動方程也是；Lorenz 條件與 $\square\vec{A} = -\mu_0\vec{J}$、$\square\phi = -\rho/\epsilon_0$ 互相支持（後者只推出 Lorenz 量是恆定常數，要在初始時刻取為零）。③ 講者去年的考題：沿時間軸一小步一小步看——定義 $L$、$F$，$t_0$ 時 $L = 0$、$\partial_tL = 0$，泰勒展開推到 $t_0 + dt$、$t_0 + 2dt$……一路維持。「阿彌陀佛，上個禮拜沒有白講。」**無源區**中，因剩餘規範自由度，Lorenz 條件可再簡化為 $\phi' = 0$、$\nabla\cdot\vec{A}' = 0$（選 $\partial_t\chi = \phi$）。最後簡介 **Coulomb 規範** $\nabla\cdot\vec{A} = 0$：嚴重警告——不要和無源區的簡化 Lorenz 條件搞混；它的 $\phi$ 滿足 Poisson 方程，解是瞬時的，引發破壞因果律的疑慮（但 $\phi$ 只是輔助場，$\vec{E}$、$\vec{B}$ 不違反就好），$\vec{A}$ 的方程也怪怪的——所以「第二常用」遠比 Lorenz 規範不常用。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 實數表示回歸；兩個問題](#1-實數表示回歸兩個問題)
- [2. 證明一：Griffiths Prob. 10.6](#2-證明一griffiths-prob-106)
- [3. 宏觀觀點：從 Maxwell 方程出發](#3-宏觀觀點從-maxwell-方程出發)
- [4. 證明二：沿時間軸一小步一小步](#4-證明二沿時間軸一小步一小步)
- [5. 無源區中 Lorenz 規範的簡化](#5-無源區中-lorenz-規範的簡化)
- [6. Coulomb 規範與它的缺點](#6-coulomb-規範與它的缺點)
- [7. 一頁速查表](#7-一頁速查表)
- [8. 與後續集數的連結](#8-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本（Griffiths 4th Ed.） |
|---|---|---|
| 兩個問題 | [▶ 00:32](https://youtu.be/O-PgnX5FMU8?t=32) | — |
| Prob. 10.6 的證明 | [▶ 03:38](https://youtu.be/O-PgnX5FMU8?t=218) | Prob. 10.6（p. 442） |
| 宏觀觀點 | [▶ 11:40](https://youtu.be/O-PgnX5FMU8?t=700) | Eqs. 10.4–10.5、10.16（pp. 437、442） |
| 一小步一小步 | [▶ 21:52](https://youtu.be/O-PgnX5FMU8?t=1312) | — |
| 無源區簡化 | [▶ 42:49](https://youtu.be/O-PgnX5FMU8?t=2569) | — |
| Coulomb 規範 | [▶ 54:26](https://youtu.be/O-PgnX5FMU8?t=3266) | Eqs. 10.8–10.11（pp. 440–441） |

---

## 1. 實數表示回歸；兩個問題

[▶ 00:00](https://youtu.be/O-PgnX5FMU8?t=0)

**提醒**（[▶ 00:00](https://youtu.be/O-PgnX5FMU8?t=0)、[▶ 00:32](https://youtu.be/O-PgnX5FMU8?t=32)）：上週忘了提醒——到第 13 週第一堂（影片 13-1，第 137 集）把共振腔解決後，**複數表示告一段落**；從 13-2（第 138 集）講電磁勢開始，**回到實數表示**。

**兩個問題**（[▶ 00:32](https://youtu.be/O-PgnX5FMU8?t=32)–[▶ 03:38](https://youtu.be/O-PgnX5FMU8?t=218)）：
1. **存在性**（重要）：是否一定能選到 Lorenz 規範？若不存在，上週兩堂課白講。
2. **可維持性**：在初始時刻 $t = t_0$ 選定 Lorenz 規範後，沿時間軸演化下來，$\vec{A}$、$\phi$ 是否仍停留在 Lorenz 規範中？若時間演化讓它們變到別的規範，所謂「選定規範」還有什麼意義？

從合理的觀點想，答案應該都是肯定的；兩個問題應該一起解決。這門課講電磁波、電磁輻射要用電磁勢時，選的規範一概是 Lorenz 規範，對其他規範沒有興趣——雖然存在性問題對任何規範都應探討確認。論證其實蠻容易，而且兩個問題一併解決。

---

## 2. 證明一：Griffiths Prob. 10.6

[▶ 03:38](https://youtu.be/O-PgnX5FMU8?t=218)

課本第十章第六題：若所選的 $\vec{A}$、$\phi$ 不是 Lorenz 規範，一定可以用一個恰當的、行為良好的 $\psi\left(x, y, z, t\right)$ 生成規範變換，變到 Lorenz 規範。

**Step 1：不在 Lorenz 規範**（[▶ 04:12](https://youtu.be/O-PgnX5FMU8?t=252)–[▶ 04:43](https://youtu.be/O-PgnX5FMU8?t=283)）：

$$
\nabla\cdot\vec{A} + \frac{1}{c^2}\frac{\partial\phi}{\partial t} = f\left(x, y, z, t\right) \ne 0
$$

上週定義 Lorenz 規範時，右側的零是**零函數**，不是數字零；$f$ 是非零函數就不在 Lorenz 規範。

**Step 2：解有源波動方程**（[▶ 04:43](https://youtu.be/O-PgnX5FMU8?t=283)–[▶ 06:14](https://youtu.be/O-PgnX5FMU8?t=374)）：一定找得到行為良好的 $\psi$ 滿足

$$
\square\psi = \nabla^2\psi - \frac{1}{c^2}\frac{\partial^2\psi}{\partial t^2} = -f\left(x, y, z, t\right)
$$

數學形式上是有源波動方程，一定有解：無源波動方程用行波法解，有源波動方程最好的解法是 **Green 函數法**。方程對任意 $x, y, z, t$ 成立，解出的 $\psi$ 當然也是 $x, y, z, t$ 的函數。

**Step 3：規範變換**（[▶ 06:14](https://youtu.be/O-PgnX5FMU8?t=374)–[▶ 08:24](https://youtu.be/O-PgnX5FMU8?t=504)）：用 $\psi$ 生成規範變換 $\vec{A}' = \vec{A} + \nabla\psi$、$\phi' = \phi - \partial_t\psi$，代入：

$$
\nabla\cdot\vec{A}' + \frac{1}{c^2}\frac{\partial\phi'}{\partial t}
= \underbrace{\nabla\cdot\vec{A} + \frac{1}{c^2}\frac{\partial\phi}{\partial t}}_{= f} + \underbrace{\nabla^2\psi - \frac{1}{c^2}\frac{\partial^2\psi}{\partial t^2}}_{= \square\psi = -f} = 0
$$

這個 0 是零函數。

**Step 4：結論**（[▶ 08:24](https://youtu.be/O-PgnX5FMU8?t=504)–[▶ 11:09](https://youtu.be/O-PgnX5FMU8?t=669)）：$\psi$ 滿足的是有源波動方程，解得出來、存在，所以新電磁勢 $\vec{A}'$、$\phi'$ 對任意空間點、任意時刻都滿足 Lorenz 規範——**Lorenz 規範存在**；又因為對任意 $t$ 都成立，沿時間軸演化下去**可以維持**。初始時刻選定 Lorenz 規範後，接下來都在 Lorenz 規範中。

【課本補充】Griffiths Prob. 10.6（p. 442）：第五章已說明總能選到散度為零的向量勢（Coulomb 規範）；證明假設會解有源波動方程（Eq. 10.16），總能選到 $\nabla\cdot\vec{A} = -\mu_0\epsilon_0\,\partial V/\partial t$。並問：總能選 $V = 0$ 嗎？$\vec{A} = 0$ 呢？

---

## 3. 宏觀觀點：從 Maxwell 方程出發

[▶ 11:40](https://youtu.be/O-PgnX5FMU8?t=700)

如果還不放心，從比較寬廣的觀點——整個古典電磁學——再看一次（[▶ 11:09](https://youtu.be/O-PgnX5FMU8?t=669)–[▶ 12:11](https://youtu.be/O-PgnX5FMU8?t=731)）。

**理論基礎**（[▶ 11:40](https://youtu.be/O-PgnX5FMU8?t=700)–[▶ 12:42](https://youtu.be/O-PgnX5FMU8?t=762)）：古典電磁學的理論基礎是四個 Maxwell 方程（Lorentz 力方程在這個問題裡不重要），當然對任意空間點、任意時刻都成立，否則怎麼叫理論基礎？怎麼知道？答案：實驗結果。在古典電磁學範圍內，Maxwell 方程的地位是**公理式假設**，沒辦法從更高的原則推導。

**一路推下來**（[▶ 12:42](https://youtu.be/O-PgnX5FMU8?t=762)–[▶ 15:41](https://youtu.be/O-PgnX5FMU8?t=941)）：
- 由 Maxwell 方程推出 $\vec{E}$、$\vec{B}$ 的運動方程——有源波動方程（電磁學（一）第六週電磁學概論推導過），也對任意時空點成立。
- 由兩個無源 Maxwell 方程引入電磁勢 $\vec{E} = -\nabla\phi - \partial_t\vec{A}$、$\vec{B} = \nabla\times\vec{A}$，也對任意時空點成立。
- 由此得 $\vec{A}$、$\phi$ 的運動方程（第 139 集；講者寫時還看了一下小抄確認正負號）：

$$
\square\vec{A} - \nabla\left(\nabla\cdot\vec{A} + \frac{1}{c^2}\frac{\partial\phi}{\partial t}\right) = -\mu_0\vec{J},\qquad
\square\phi + \frac{\partial}{\partial t}\left(\nabla\cdot\vec{A} + \frac{1}{c^2}\frac{\partial\phi}{\partial t}\right) = -\frac{\rho}{\epsilon_0}
$$

**方向一：Lorenz 條件 ⇒ 標準波動方程**（[▶ 15:41](https://youtu.be/O-PgnX5FMU8?t=941)–[▶ 17:12](https://youtu.be/O-PgnX5FMU8?t=1032)）：選定 Lorenz 規範，括號那個 $x, y, z, t$ 的函數對任意時空點都是零——零函數也是常數函數，取梯度、對 $t$ 偏微都是零，於是

$$
\square\vec{A} = -\mu_0\vec{J},\qquad \square\phi = -\frac{\rho}{\epsilon_0}
$$

非常漂亮簡單的標準有源波動方程。【口頭】下學期特殊相對論會看到這兩個方程以及 Lorenz 條件本身都具有 **Lorentz 協變性**，一切都非常漂亮、非常有物理意義——這就是為什麼這麼喜歡、這麼常用 Lorenz 規範。

**方向二：標準波動方程 ⇒ Lorenz 條件（路程稍微迂迴）**（[▶ 17:42](https://youtu.be/O-PgnX5FMU8?t=1062)–[▶ 18:43](https://youtu.be/O-PgnX5FMU8?t=1123)）：反過來把 $\square\vec{A} = -\mu_0\vec{J}$、$\square\phi = -\rho/\epsilon_0$ 當成要求代入一般運動方程，得到括號那個量的梯度是零函數、對 $t$ 偏微也是零函數——所以它等於某個**恆定常數**，但常數是否為零不知道。還要進一步要求初始時刻讓那個常數等於零；既然恆定，以後任意時刻也都是零，才得到 Lorenz 規範。

**互相支持**（[▶ 18:43](https://youtu.be/O-PgnX5FMU8?t=1123)–[▶ 20:18](https://youtu.be/O-PgnX5FMU8?t=1218)）：從理論基礎一路走下來一分為二：Lorenz 條件和兩條標準波動方程會互相支持——其中一個成立，另一個就成立（後者再加上初始時刻常數取零）。Maxwell 方程到目前千錘百鍊、被驗證過，所以 Lorenz 規範當然存在，而且只要初始時刻選定，就可以順著時間演化維持下去。

---

## 4. 證明二：沿時間軸一小步一小步

[▶ 21:52](https://youtu.be/O-PgnX5FMU8?t=1312)

【口頭】這是講者去年教這門課時出的考題：若在 $t = t_0$ 選擇了 Lorenz 規範，證明接下來所有時刻 $\vec{A}$、$\phi$ 仍停留在 Lorenz 規範中。細看時間演化，若也沒問題，那就都沒問題了（[▶ 21:52](https://youtu.be/O-PgnX5FMU8?t=1312)）。

**Step 1：符號**（[▶ 25:22](https://youtu.be/O-PgnX5FMU8?t=1522)–[▶ 26:54](https://youtu.be/O-PgnX5FMU8?t=1614)）：還沒選定規範，先定義

$$
L\left(t\right) \equiv \nabla\cdot\vec{A} + \frac{1}{c^2}\frac{\partial\phi}{\partial t}
$$

它是 $x, y, z, t$ 的函數；但探討重點是沿時間軸的演化，所以把空間座標凍結在任意一個特定點上（暫時失去變數身份），只寫成 $L\left(t\right)$。再定義一個量 $F\left(t\right)$（同理只寫 $t$）。

**Step 2：$\partial_tL$ 與 $F$ 的關係**（[▶ 26:54](https://youtu.be/O-PgnX5FMU8?t=1614)–[▶ 30:32](https://youtu.be/O-PgnX5FMU8?t=1832)）：對 $t$ 偏微分（不打擾 $x, y, z$）。由 $\vec{E} = -\nabla\phi - \partial_t\vec{A}$ 得 $\partial_t\vec{A} = -\vec{E} - \nabla\phi$；$\vec{A}$ 行為良好，偏微分順序可交換，再取散度、用 Gauss 定律 $\nabla\cdot\vec{E} = \rho/\epsilon_0$：

$$
\frac{\partial L}{\partial t} = \nabla\cdot\frac{\partial\vec{A}}{\partial t} + \frac{1}{c^2}\frac{\partial^2\phi}{\partial t^2} = -\frac{\rho}{\epsilon_0} - \nabla^2\phi + \frac{1}{c^2}\frac{\partial^2\phi}{\partial t^2}
$$

【課堂討論】（[▶ 27:56](https://youtu.be/O-PgnX5FMU8?t=1676)–[▶ 29:27](https://youtu.be/O-PgnX5FMU8?t=1767)）講者第一次寫時漏了取散度、正負號也寫錯，「等等等等，胡說八道」；學生指正後更正：「沒錯，你講的對……我剛才寫錯了，很好。」

這三個式子（$L$、$F$ 的定義與 $\partial_tL$、$F$ 的關係）都還沒選取規範，與規範選取無關。

> 以下**不是逐字稿內容**，是依上式推論的 $F$ 的定義（板書未念出）：取 $F \equiv \square\phi + \frac{\rho}{\epsilon_0}$，上式即 $\frac{\partial L}{\partial t} = -F$，和講者「$\partial_tL$ 等於負號、括號裡面的東西」的口述一致。

**Step 3：$t = t_0$**（[▶ 32:35](https://youtu.be/O-PgnX5FMU8?t=1955)–[▶ 36:03](https://youtu.be/O-PgnX5FMU8?t=2163)）：在 $t_0$ 選定 Lorenz 規範——只說對**任意空間點**、在**初始時刻** $L\left(t_0\right) = 0$，還沒說其他時刻。於是：
- $L\left(t_0\right) = 0$；
- $\left.\frac{\partial L}{\partial t}\right|_{t_0} = -F\left(t_0\right) = 0$；
- 另有一個等式「它等於它等於零」交給學生當習題驗證。其中要用到：$L\left(\vec{r}, t_0\right)$ 對任意空間點都是零，所以在 $t_0$ 它不是 $x, y, z$ 的函數，取梯度、散度都是零。

**Step 4：下一瞬間**（[▶ 36:03](https://youtu.be/O-PgnX5FMU8?t=2163)–[▶ 39:32](https://youtu.be/O-PgnX5FMU8?t=2372)）：$t = t_0 + \Delta t$，$\Delta t \to 0^+$ 變成 $dt$。對任意空間點：

$$
L\left(t_0 + dt\right) = L\left(t_0\right) + \left.\frac{\partial L}{\partial t}\right|_{t_0}dt = 0
$$

所以 $t_0 + dt$ 時 Lorenz 條件仍成立。同樣 $F\left(t_0 + dt\right) = F\left(t_0\right) + \left.\frac{\partial F}{\partial t}\right|_{t_0}dt$，交給學生計算發現也是零——「這個為什麼等於零要小心點，稍微有一個地方要小心。」

**Step 5：一路走下去**（[▶ 39:32](https://youtu.be/O-PgnX5FMU8?t=2372)–[▶ 41:18](https://youtu.be/O-PgnX5FMU8?t=2478)）：再從 $t_0 + dt$ 走到 $t_0 + 2dt$，情形和第一小步一模一樣；繼續論證下去。所以 Lorenz 規範一旦在初始時刻對任意空間點選定，沿時間軸演化下去任意時刻都是 Lorenz 規範——可以維持。

> 以下**不是逐字稿內容**，是推論的補充（關於講者說「要小心」的地方）：Maxwell 方程本身並不決定 $L$ 的時間演化——$\partial_tL = -F$ 只是恆等式，$F$ 取決於電磁勢怎麼隨時間演化（這正是規範自由度）。$F\left(t_0\right) = 0$ 與 $\partial_tF = 0$ 要成立，需要電磁勢按 Lorenz 規範的運動方程 $\square\phi = -\rho/\epsilon_0$（及 $\square\vec{A} = -\mu_0\vec{J}$）演化——這和第 3 節「方向二」的論證是同一件事：在這個演化下 $L$ 是恆定的，初始為零就永遠為零。

【口頭】「阿彌陀佛，上個禮拜講的 Lorenz 規範講了那麼多，沒有白講。」對 Coulomb 或其他規範也可以做類似分析，答案都是肯定的，但都需要做分析（[▶ 41:18](https://youtu.be/O-PgnX5FMU8?t=2478)–[▶ 42:49](https://youtu.be/O-PgnX5FMU8?t=2569)）。

---

## 5. 無源區中 Lorenz 規範的簡化

[▶ 42:49](https://youtu.be/O-PgnX5FMU8?t=2569)

這門課中有關 Lorenz 規範的最後一個問題：上週說過，選定 Lorenz 規範後其實還沒真正定下來，內部還可以玩規範變換的遊戲（第 139 集）。現在證明：**在無源區中，Lorenz 條件可以經由規範變換進一步簡化**（[▶ 42:49](https://youtu.be/O-PgnX5FMU8?t=2569)–[▶ 43:20](https://youtu.be/O-PgnX5FMU8?t=2600)）。

**命題**（[▶ 45:33](https://youtu.be/O-PgnX5FMU8?t=2733)–[▶ 46:35](https://youtu.be/O-PgnX5FMU8?t=2795)）：無源區（$\rho = 0$、$\vec{J} = 0$）中，對任意屬於無源區的 $\vec{r}$ 與任意時刻，Lorenz 條件 $\nabla\cdot\vec{A} + \frac{1}{c^2}\partial_t\phi = 0$ 可進一步簡化為

$$
\phi = 0,\qquad \nabla\cdot\vec{A} = 0
$$

**Step 1：無源區的方程**（[▶ 48:35](https://youtu.be/O-PgnX5FMU8?t=2915)–[▶ 49:05](https://youtu.be/O-PgnX5FMU8?t=2945)）：先選定 Lorenz 規範（管你有源區、無源區）。無源區中右側都是零：

$$
\square\vec{A} = 0,\qquad \square\phi = 0
$$

其中 $\square\phi = 0$ 很重要，證明要依賴它。

**Step 2：剩餘自由度**（[▶ 49:05](https://youtu.be/O-PgnX5FMU8?t=2945)–[▶ 51:17](https://youtu.be/O-PgnX5FMU8?t=3077)）：在 Lorenz 規範中做規範變換，生成函數 $\chi$ 要滿足 $\square\chi = 0$（第 139 集）。兩邊對 $t$ 偏微一次（右邊零函數偏微後還是零；行為良好，$\square$ 與 $\partial_t$ 順序可交換）：

$$
\square\left(\frac{\partial\chi}{\partial t}\right) = 0
$$

所以在無源區中，$\partial_t\chi$ 和純量勢 $\phi$ 滿足**相同的方程**。

**Step 3：刻意選取**（[▶ 51:17](https://youtu.be/O-PgnX5FMU8?t=3077)–[▶ 52:52](https://youtu.be/O-PgnX5FMU8?t=3172)）：可以刻意選取——沒有人強迫你一定要這樣選，但你可以這麼選：

$$
\frac{\partial\chi}{\partial t} = \phi
\quad\Rightarrow\quad
\phi' = \phi - \frac{\partial\chi}{\partial t} \equiv 0\quad\left(\text{無源區}\right)
$$

**Step 4：散度也為零**（[▶ 52:52](https://youtu.be/O-PgnX5FMU8?t=3172)–[▶ 54:26](https://youtu.be/O-PgnX5FMU8?t=3266)）：仍在 Lorenz 規範中，$\nabla\cdot\vec{A}' + \frac{1}{c^2}\partial_t\phi' = 0$；而 $\phi'$ 是零函數，所以 $\nabla\cdot\vec{A}' = 0$（無源區）。證畢：如果你願意，無源區中的 Lorenz 規範可簡化為 $\phi' = 0$ 與 $\nabla\cdot\vec{A}' = 0$。

> 以下**不是逐字稿內容**，是推論的補充：由 $\partial_t\chi = \phi$ 得 $\chi = \int^t\phi\,dt'$ 加上一個與 $t$ 無關的函數 $g\left(\vec{r}\right)$；要讓 $\chi$ 本身也滿足 $\square\chi = 0$，需 $\square\chi$（它與 $t$ 無關，因 $\partial_t\square\chi = \square\phi = 0$）為零，可藉選擇 $g\left(\vec{r}\right)$ 解 $\nabla^2g = -\left.\square\chi\right|_{g = 0}$ 達成。

---

## 6. Coulomb 規範與它的缺點

[▶ 54:26](https://youtu.be/O-PgnX5FMU8?t=3266)

占用五分鐘介紹**第二常用的規範：Coulomb 規範**——不過這個「第二常用」遠比第一常用要不常用得多，有原因的（[▶ 54:26](https://youtu.be/O-PgnX5FMU8?t=3266)、[▶ 54:57](https://youtu.be/O-PgnX5FMU8?t=3297)）。

**定義與嚴重警告**（[▶ 57:12](https://youtu.be/O-PgnX5FMU8?t=3432)–[▶ 59:44](https://youtu.be/O-PgnX5FMU8?t=3584)）：

$$
\nabla\cdot\vec{A} = 0
$$

小心不要犯糊塗：不要一看到 $\nabla\cdot\vec{A} = 0$ 就說是 Coulomb 規範。和剛講完的無源區 Lorenz 條件有兩個差別：
1. Coulomb 條件不限無源區，空間中任何點（有源無源）、任意時刻都適用；無源區 Lorenz 條件只適用無源區。
2. 無源區 Lorenz 條件還多一個 $\phi = 0$，Coulomb 規範沒有。

Coulomb 規範一樣要檢查存在、初始選定後可維持——交給學生，時間關係跳過。

**運動方程**（[▶ 59:44](https://youtu.be/O-PgnX5FMU8?t=3584)）：大家去推導 Coulomb 規範中 $\vec{A}$、$\phi$ 的運動方程：

$$
\nabla^2\phi = -\frac{\rho}{\epsilon_0},\qquad
\square\vec{A} = -\mu_0\vec{J} + \frac{1}{c^2}\nabla\frac{\partial\phi}{\partial t}
$$

【口頭】**缺點一：乍看令人困惑**（[▶ 1:00:16](https://youtu.be/O-PgnX5FMU8?t=3616)–[▶ 1:02:21](https://youtu.be/O-PgnX5FMU8?t=3741)）（「我不知道其他物理學家怎麼看，但對我來講是有缺點」）：第一式數學上可解——暫時把 $t$ 當參數放一邊，假想是靜電學問題：

$$
\phi\left(\vec{r}, t\right) = \frac{1}{4\pi\epsilon_0}\int\frac{\rho\left(\vec{r}', t\right)}{\left|\vec{r} - \vec{r}'\right|}d\tau'
$$

可是現在是在為電磁輻射做準備，怎麼會是靜電問題？積分裡的 $t$ 和左邊的 $t$ 是同一個特定時刻（相對實驗室參考系），會引發**破壞因果律的疑慮**——講電磁勢的推遲解時會進一步強調。請放心：這是純量勢的解，純量勢、向量勢是輔助場，不是物理量；它們的表達式破壞因果律沒關係，$\vec{E}$、$\vec{B}$ 不破壞就行。但表面上這樣，對講者來講終究是缺點。

【口頭】**缺點二：$\vec{A}$ 的方程怪怪的**（[▶ 1:02:51](https://youtu.be/O-PgnX5FMU8?t=3771)–[▶ 1:03:52](https://youtu.be/O-PgnX5FMU8?t=3832)）：$\square\vec{A}$ 那項蠻好，但因為是 Coulomb 規範多出 $\frac{1}{c^2}\nabla\partial_t\phi$ 那一項，長相怪怪的、不好解。將來有機會再講怎麼對付；這門課不會用到 Coulomb 規範。這些缺點就是它遠不如 Lorenz 規範常用的原因。

**再提醒**（[▶ 1:03:52](https://youtu.be/O-PgnX5FMU8?t=3832)–[▶ 1:04:54](https://youtu.be/O-PgnX5FMU8?t=3894)）：任何規範（包括 Coulomb、Lorenz）都有存在性與可維持性兩個問題；答案是肯定的（否則初始時刻選定 Coulomb 規範後維持不住，選它有什麼意義？），但要做具體分析，比照本集 Lorenz 規範的分析辦理。

【課本補充】Griffiths §10.1.3（pp. 440–441）：Coulomb 規範 $\nabla\cdot\vec{A} = 0$（Eq. 10.8），$\nabla^2V = -\rho/\epsilon_0$（Eq. 10.9）的解 Eq. 10.10 是瞬時的；課本指出 $V$ 本身不是物理量，可測量的 $\vec{E}$ 牽涉 $\vec{A}$ 的變化，並說 $\vec{A}$ 的方程 Eq. 10.11 在此規範中特別難解。Lorenz 規範 Eqs. 10.12–10.16 使 $V$、$\vec{A}$ 處於平等地位（同一個 d'Alembert 算符），之後課本只用 Lorenz 規範。

---

## 7. 一頁速查表

| 項目 | 公式 | 關鍵一步 |
|---|---|---|
| 表示法 | 第 138 集起回到實數表示 | 第 137 集後複數表示告一段落 |
| 存在性（Prob. 10.6） | $\square\psi = -f$，$f = \nabla\cdot\vec{A} + \frac{1}{c^2}\partial_t\phi$ | 有源波動方程必有解（Green 函數法） |
| 可維持性 | 新勢對任意 $t$ 滿足 Lorenz 條件 | 零是零函數 |
| 互相支持 | Lorenz 條件 ⇔ $\square\vec{A} = -\mu_0\vec{J}$、$\square\phi = -\rho/\epsilon_0$ | 反向需初始常數取零 |
| 一小步分析 | $\partial_tL = -F$，$L\left(t_0 + dt\right) = L\left(t_0\right) + \partial_tL\,dt$ | $L\left(t_0\right) = 0 = F\left(t_0\right)$ |
| 剩餘自由度 | $\square\chi = 0$ ⇒ $\square\partial_t\chi = 0$ | 與無源區 $\phi$ 同方程 |
| 無源區簡化 | $\phi' = 0$，$\nabla\cdot\vec{A}' = 0$ | 選 $\partial_t\chi = \phi$ |
| Coulomb 規範 | $\nabla\cdot\vec{A} = 0$（全空間） | 不要和無源區 Lorenz 搞混 |
| Coulomb 的 $\phi$ | $\phi = \frac{1}{4\pi\epsilon_0}\int\frac{\rho\left(\vec{r}', t\right)}{\left|\vec{r} - \vec{r}'\right|}d\tau'$ | 瞬時；輔助場不違反因果律無妨 |
| Coulomb 的 $\vec{A}$ | $\square\vec{A} = -\mu_0\vec{J} + \frac{1}{c^2}\nabla\partial_t\phi$ | 多一項，不好解 |

---

## 8. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| Lorenz 規範的有源波動方程與 Green 函數法 | 第 141 集（電磁勢的推遲解） |
| 因果律疑慮、推遲解 | 第 141 集起 |
| Lorentz 協變性 | 下學期特殊相對論 |

---

## 附：本集一句話總結

> **Lorenz 規範一定存在且可維持：解 $\square\psi = -\left(\nabla\cdot\vec{A} + \frac{1}{c^2}\partial_t\phi\right)$ 生成規範變換就使新勢對任意時空點滿足 Lorenz 條件，從 Maxwell 方程出發 Lorenz 條件與標準波動方程互相支持，沿時間軸一小步一小步也一路維持；無源區中利用剩餘自由度可再簡化為 $\phi = 0$、$\nabla\cdot\vec{A} = 0$（但這不是 Coulomb 規範），而 Coulomb 規範 $\nabla\cdot\vec{A} = 0$ 的瞬時純量勢與怪異的向量勢方程使它遠不如 Lorenz 規範常用。**

---

## ⚠️ 待確認清單

（本集無待確認項。講者姓名見第 001 集。另註：講者於 [第 141 集](141-retarded-potentials.md) 開場 `00:00–01:01` 訂正本集無源區簡化羅倫茲規範推導中，$\chi\left(\vec{r},t\right)$ 不定偏積分之積分啞變數應寫作 $t'$ 而非 $t$。）

---

*筆記依據中興大學物理系「電磁學（三）」14-1 錄影逐字稿（whisper large-v3-turbo，1:05:20）與課本 Griffiths Introduction to Electrodynamics 4th Ed. §10.1.3 整理。*
