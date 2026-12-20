---
course: 電磁學（三）（中興大學物理系）
episode: 124
lecture: 電磁學（三）8-3 波導管內單頻電磁行波的一般式
date: 2021-11-23（YouTube 上傳日）
video: https://youtu.be/IA9-APO6q4k
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §9.5.1（pp. 426–427，Eqs. 9.176–9.181）、註腳 24（PDF pp. 445–446）
---

# 第 124 集 · 電磁學（三）8-3：波導管內單頻電磁行波的一般式——二維 Helmholtz 方程與 $k_T^2 > 0$、代入行波因子的六條方程、用縱向場表示橫向場、真正的自由度是二、TM 型與 TE 型、驗證無源高斯定律 [▶ 影片](https://youtu.be/IA9-APO6q4k)

← 上一集：[123（波導管中的橫向場與縱向場）](123-transverse-and-longitudinal-fields-in-waveguides.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[125（TM 型與 TE 型行波的一般求解過程）](125-tm-te-waveguide-general-procedure.md) →

> **課程**：電磁學（三）（Electromagnetism III），國立中興大學物理學系 — 第 124 集
> **講者**：中興大學物理系教授（依第 52 集 `28:20`、第 65 集 `55:00`、第 102 集 `16:06`、第 106 集 `35:25` 與第 112 集 `46:37` 字幕推定為林立教授，待確認，見第 1 集）
> **來源**：YouTube 錄影逐字稿（48:02，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §9.5.1（SI 單位制）
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：**靜音／板書時段的幻覺字幕**——`00:00` 開頭「馬克頒的導演」、`11:04` 句尾「谢谢大家」至 `12:46`、`15:39`–`16:39`（「按摩」）、`18:44` 句尾至 `19:30`、`22:24`–`24:24`（「没关系／不是 我／上班的指標」）、`28:34` 句尾至 `30:17`（「3 4 5 7 8 4 5 15 4 15 16」）、`33:59` 句尾至 `37:30`（「揉開 ads 蘿蔔」）。這些時段講者在寫板書，`18:44`–`20:00` 的 $\vec{E}_T$ 結果與 `22:24`–`24:54` 的 $\vec{B}_T$ 推導板書都沒有念出。其餘：「Maxwell 方程」→ Mathrael方程／Maxwell Function；「解」→ 解號／解放；「無源」→ 無緣（多處）；「介質」→ 解值／戒指；「波動方程」→ 波動光；「單頻」→ 單體／单平；「時間變化」→ 時間點化；「帶下來」→ 區帶下來；「$\epsilon\mu$」→ y 公斤／yμ；「Helmholtz」→ helm host／Helm Hose／Hand-Holtz；「複習」→ 討習；「維數」→ 為數；「$T$」→ 大題；「簡諧振盪」→ 簡協震盪；「振盪解」→ 正當解；「正實數」→ 正式數／正正数；「$z$ 分量」→ C分量；「$\vec{k}$ 這傢伙」→ 这个加坡；「複數值向量」→ 负数值向量；「電磁行波」→ 電磁形波／電磁心波；「良導體」→ 兩導體；「管壁」→ 管閉；「衰減一點掉了」→ 摔一點掉了；「軸線」→ 柔線；「時變」→ 十變；「縱向」→ 中向／通常（28:03）；「上節課」→ 上捷克／尚捷克；「函數關係」→ 函處關係；「$\vec{E}_T$」→ e7／E7；「$\vec{B}_T$」→ dt／B7／pt；「式子」→ 世子；「無源的安培定律」→ 無人的安培境遇；「小抄」→ 小超；「電場」→ 电厂／電廠；「算符」→ 酸酥／算幅；「推導」→ 推荡；「這兩個傢伙」→ 這兩個乍波；「決定」→ 绝尽／绝境；「寫成…的表達式」→ 卸成…的調達式；「$E_z$、$B_z$」→ EC、BC／kc（指 $k_z$）；「自由度」→ 自由柱；「線性獨立解是」→ 線性獨立解釋；「TM」→ TN型；「TE」→ T1型；「存活」→ 存貨／成活；「簡化」→ 減化；「電磁學理論」→ 電子學理論；「非線性力學導論」→ 非線性力學道論；「七葷八素」→ 七分八分；「共振腔」→ 供电枪；「黑板」→ 基板；「括號」→ 刮号／挂号；「三重積」→ 三重机；「乘上」→ 存上／多成；「拆分」→ 充分（推定）；「哇哇呼」→ 挖挖虎（口語）；「磁荷」→ 此刻。

> 接續第 123 集。暫不管邊界條件，看方程一步步演化：無源 Maxwell 方程 → 波動方程 → 單頻得三維 Helmholtz 方程 → 沿 $z$ 的行波因子 $e^{ik_zz}$ 代入得**二維 Helmholtz 方程** $\left(\nabla_T^2 + k_T^2\right)\left(\vec{E}, \vec{B}\right) = \vec{0}$，$k_T^2 = k^2 - k_z^2$。$\vec{k}$ 不一定沿軸線（可能灌歪了），但必須是實數值向量才不衰減，所以 $k_T^2 > 0$；管內傳播不准有損耗，唯一的損耗只能在碰到（良導體）管壁時發生。把 $\frac{\partial}{\partial z} \to ik_z$ 代入第 123 集的分解式，得六條方程（1、2-1、2-2、3、4-1、4-2）。**後見之明**：橫向場可以用縱向場表示——由 4-1 與 2-2 消去 $\vec{B}_T$ 得 $\vec{E}_T$，由 2-1 與 4-2 消去 $\vec{E}_T$ 得 $\vec{B}_T$，都只含 $E_z$、$B_z$；所以六個分量中**真正的自由度只有二**，物理上選縱向分量 $E_z$、$B_z$ 最方便。兩個線性獨立解最方便選成 **TM 型**（$B_z = 0$）與 **TE 型**（$E_z = 0$）；電磁學是線性的，可不失一般性地分開考慮——「老天爺賞我們一碗飯吃」。最後養成好習慣：$\vec{E}_T$、$\vec{B}_T$ 只用了 2-1、2-2、4-1、4-2，所以要回頭驗證 1（高斯定律）與 3（磁高斯定律）；$\nabla\cdot\vec{E} = 0$ 正好化成二維 Helmholtz 方程而成立，$\nabla\cdot\vec{B} = 0$ 留作習題。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 從 Maxwell 方程到二維 Helmholtz 方程](#1-從-maxwell-方程到二維-helmholtz-方程)
- [2. 代入行波因子的六條方程](#2-代入行波因子的六條方程)
- [3. 用縱向場表示橫向場](#3-用縱向場表示橫向場)
- [4. 真正的自由度是二；TM 型與 TE 型](#4-真正的自由度是二tm-型與-te-型)
- [5. 好習慣：驗證兩條高斯定律](#5-好習慣驗證兩條高斯定律)
- [6. 一頁速查表](#6-一頁速查表)
- [7. 與後續集數的連結](#7-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本（Griffiths 4th Ed.） |
|---|---|---|
| 二維 Helmholtz、$k_T^2 > 0$ | [▶ 00:00](https://youtu.be/IA9-APO6q4k?t=0) | Eq. 9.176（p. 425） |
| 六條方程 | [▶ 07:52](https://youtu.be/IA9-APO6q4k?t=472) | Eq. 9.179（p. 426） |
| 橫向場用縱向場表示 | [▶ 13:16](https://youtu.be/IA9-APO6q4k?t=796) | Eq. 9.180（p. 426） |
| TM、TE | [▶ 31:20](https://youtu.be/IA9-APO6q4k?t=1880) | p. 427 |
| 驗證高斯定律 | [▶ 40:10](https://youtu.be/IA9-APO6q4k?t=2410) | Eq. 9.181（p. 427）的推導方式 |

---

## 1. 從 Maxwell 方程到二維 Helmholtz 方程

[▶ 00:00](https://youtu.be/IA9-APO6q4k?t=0)

**整理**（[▶ 00:00](https://youtu.be/IA9-APO6q4k?t=0)–[▶ 01:41](https://youtu.be/IA9-APO6q4k?t=101)）：先暫時不管邊界條件，看方程怎麼一步步演化。再次強調：我們要的是滿足 Maxwell 方程的解。
1. 由無源（介質內則無自由源）Maxwell 方程出發，得電場、磁場的波動方程；
2. 單頻，時間部分 $e^{-i\omega t}$：$\frac{\partial}{\partial t}$ 帶下 $-i\omega$，兩次帶下 $-\omega^2$，得三維 **Helmholtz 方程**
$$
\left(\nabla^2 + k^2\right)\begin{pmatrix}\vec{E}\\ \vec{B}\end{pmatrix} = \vec{0},\qquad k^2 = \omega^2\epsilon\mu,\quad k > 0
$$

**行波因子降維**（[▶ 01:41](https://youtu.be/IA9-APO6q4k?t=101)–[▶ 03:11](https://youtu.be/IA9-APO6q4k?t=191)）：波導管內不是三維全無限空間，而是三分之一全無限、三分之二全有限，要沿軸線 $z$ 方向的行波解，所以 $z$ 的函數部分取 $e^{ik_zz}$。代入，$\nabla^2 = \nabla_T^2 + \frac{\partial^2}{\partial z^2}$（第 123 集），得只剩兩維空間的 Helmholtz 方程：

$$
\left(\nabla_T^2 + k_T^2\right)\begin{pmatrix}\vec{E}\left(\vec{r}_T\right)\\ \vec{B}\left(\vec{r}_T\right)\end{pmatrix} = \vec{0},\qquad k_T^2 \equiv k^2 - k_z^2
$$

**維數一個一個減少**（[▶ 06:50](https://youtu.be/IA9-APO6q4k?t=410)–[▶ 07:52](https://youtu.be/IA9-APO6q4k?t=472)）：本來三維空間加一維時間共四個維度；時變的部分先搞定，再搞定 $z$ 的部分，剩下橫向平面中的 $x$、$y$ 兩個維度。

**為什麼 $k_T^2 > 0$**（[▶ 03:11](https://youtu.be/IA9-APO6q4k?t=191)–[▶ 06:20](https://youtu.be/IA9-APO6q4k?t=380)）：
- 沿 $z$ 方向是簡諧振盪形式的傳播；橫向部分也應是振盪解，不可以有衰減。
- 整個 $\vec{k} = k_x\vec{e}_x + k_y\vec{e}_y + k_z\vec{e}_z$，一般 $k_x$、$k_y$ 不為零——我們希望電磁行波沿軸線傳播，但灌進來的方向可能灌歪了，所以 $\vec{k}$ 不一定沿 $z$。
- 但 $\vec{k}$ 不可以變成複數值向量：一有虛部就會衰減。前提是 $k_x$、$k_y$、$k_z$ 都是實數，所以 $k_T^2 = k_x^2 + k_y^2 = k^2 - k_z^2 > 0$。
- 電磁行波在管內傳播**不可以有損耗**；唯一可能的損耗是碰到管壁——管壁畢竟是良導體不是理想導體，會跑進去一點點，那點能量對管內電磁波就損失掉了。絕不允許還沒碰到管壁就衰減，所以管內只能放絕緣介質或真空，不准放導電介質。

---

## 2. 代入行波因子的六條方程

[▶ 07:52](https://youtu.be/IA9-APO6q4k?t=472)

上節課把法拉第定律、無源安培定律分解成縱向與橫向部分（縱向等於縱向、橫向等於橫向），橫向式又有另一種寫法（第 123 集）。現在所有分量對 $z$ 的函數關係是 $e^{ik_zz}$，所以每個 $\frac{\partial}{\partial z}$ 帶下 $ik_z$，「我直接改」（[▶ 08:24](https://youtu.be/IA9-APO6q4k?t=504)–[▶ 10:33](https://youtu.be/IA9-APO6q4k?t=633)）。得六個式子並編號（[▶ 10:33](https://youtu.be/IA9-APO6q4k?t=633)、[▶ 11:04](https://youtu.be/IA9-APO6q4k?t=664)）：

$$
\begin{aligned}
&\text{(1)}\quad \nabla_T\cdot\vec{E}_T + ik_zE_z = 0 \\
&\text{(2-1)}\quad ik_z\,\vec{e}_L\times\vec{E}_T - \vec{e}_L\times\nabla_TE_z = i\omega\vec{B}_T \\
&\text{(2-2)}\quad -ik_z\vec{E}_T + \nabla_TE_z = i\omega\,\vec{e}_L\times\vec{B}_T \\
&\text{(3)}\quad \nabla_T\cdot\vec{B}_T + ik_zB_z = 0 \\
&\text{(4-1)}\quad ik_z\,\vec{e}_L\times\vec{B}_T - \vec{e}_L\times\nabla_TB_z = -i\omega\epsilon\mu\vec{E}_T \\
&\text{(4-2)}\quad -ik_z\vec{B}_T + \nabla_TB_z = -i\omega\epsilon\mu\,\vec{e}_L\times\vec{E}_T
\end{aligned}
$$

（1、3 來自無源的高斯定律與磁高斯定律〔[▶ 41:50](https://youtu.be/IA9-APO6q4k?t=2510)〕；2-1、2-2 來自法拉第定律的橫向部分及其改寫；4-1、4-2 來自無源安培定律的橫向部分及其改寫。編號與各式的對應依講者後面的用法〔2-2 與 4-1 消 $\vec{B}_T$、2-1 與 4-2 消 $\vec{E}_T$〕整理，板書未念出。）

講者說上節課詳細講了法拉第定律那三個式子的推導，會了就會處理無源安培定律，所以這邊講得快。

---

## 3. 用縱向場表示橫向場

[▶ 13:16](https://youtu.be/IA9-APO6q4k?t=796)

**為什麼要分解**（[▶ 13:16](https://youtu.be/IA9-APO6q4k?t=796)、[▶ 13:49](https://youtu.be/IA9-APO6q4k?t=829)）：花時間把 $\vec{E}$、$\vec{B}$、$\nabla$ 拆成縱向與橫向，因為後見之明：**橫向場可以用縱向場來表示**。

**Step 1：求 $\vec{E}_T$**（[▶ 17:09](https://youtu.be/IA9-APO6q4k?t=1029)–[▶ 21:02](https://youtu.be/IA9-APO6q4k?t=1262)）：比對 (4-1) 與 (2-2)，可以「很輕鬆愉快地」消掉 $\vec{B}_T$ 那一項：(4-1) 兩側乘 $\omega$、(2-2) 兩側乘 $k_z$，兩式的 $i\omega k_z\,\vec{e}_L\times\vec{B}_T$ 互相抵消。$\omega^2\epsilon\mu = k^2$，左側只剩 $\vec{E}_T$，右側只剩 $E_z$、$B_z$：

$$
i\left(k^2 - k_z^2\right)\vec{E}_T = -k_z\nabla_TE_z + \omega\,\vec{e}_L\times\nabla_TB_z
$$

$$
\boxed{\vec{E}_T = \frac{i}{k^2 - k_z^2}\left(k_z\nabla_TE_z - \omega\,\vec{e}_L\times\nabla_TB_z\right)}
$$

（$-i$ 除過去，分母的 $i$ 翻上分子變號。）注意不可以把零除在分母：$k^2 - k_z^2 = 0$ 時這式不適用，所以「我有言在先」$k^2 > k_z^2$。「我做成功第一件事了」：一旦知道 $E_z$、$B_z$，$\vec{E}_T$ 就被這個式子決定，一點自由度都沒有。

**Step 2：求 $\vec{B}_T$**（[▶ 24:54](https://youtu.be/IA9-APO6q4k?t=1494)–[▶ 27:02](https://youtu.be/IA9-APO6q4k?t=1622)）：看 (2-1) 與 (4-2)，可輕鬆消掉 $\vec{E}_T$ 那一項：(2-1) 兩側乘 $\omega\epsilon\mu$、(4-2) 兩側乘 $k_z$，相減：

$$
-i\left(k^2 - k_z^2\right)\vec{B}_T = k_z\nabla_TB_z + \omega\epsilon\mu\,\vec{e}_L\times\nabla_TE_z
$$

$$
\boxed{\vec{B}_T = \frac{i}{k^2 - k_z^2}\left(k_z\nabla_TB_z + \omega\epsilon\mu\,\vec{e}_L\times\nabla_TE_z\right)}
$$

（講者口述的負號處理：被減的那式帶負號，負負得正。上兩個框式的正負號依 (1)–(4-2) 重推並與 Griffiths Eq. 9.180 核對；板書在幻覺字幕時段未念出。）

【課本補充】Griffiths Eq. 9.180（p. 426）用直角分量寫出同樣結果，例如 $E_x = \frac{i}{\left(\omega/c\right)^2 - k^2}\left(k\frac{\partial E_z}{\partial x} + \omega\frac{\partial B_z}{\partial y}\right)$、$B_x = \frac{i}{\left(\omega/c\right)^2 - k^2}\left(k\frac{\partial B_z}{\partial x} - \frac{\omega}{c^2}\frac{\partial E_z}{\partial y}\right)$（課本的 $k$ 是本課的 $k_z$，真空 $\epsilon\mu = 1/c^2$）。展開 $\vec{e}_L\times\nabla_TB_z = \frac{\partial B_z}{\partial x}\vec{e}_y - \frac{\partial B_z}{\partial y}\vec{e}_x$ 即可對上。

---

## 4. 真正的自由度是二；TM 型與 TE 型

[▶ 13:49](https://youtu.be/IA9-APO6q4k?t=829)

**自由度**（[▶ 13:49](https://youtu.be/IA9-APO6q4k?t=829)–[▶ 14:52](https://youtu.be/IA9-APO6q4k?t=892)、[▶ 27:02](https://youtu.be/IA9-APO6q4k?t=1622)–[▶ 28:34](https://youtu.be/IA9-APO6q4k?t=1714)）：電場三個分量、磁場三個分量，共六個；但 $E_z$、$B_z$ 一旦任意決定，$\vec{E}_T$、$\vec{B}_T$（各兩個分量，共四個）就被決定。所以**真正的自由度只有二**。
- 純數學上，六個分量要挑哪兩個當獨立的，其實隨便。
- 對我們的物理問題（沿軸線 $z$ 方向、即縱向傳播的單頻電磁行波），選電場與磁場的**縱向分量**當獨立分量最方便。

**兩個線性獨立解**（[▶ 30:47](https://youtu.be/IA9-APO6q4k?t=1847)–[▶ 32:25](https://youtu.be/IA9-APO6q4k?t=1945)）：兩個真正的自由度，所以只有兩個線性獨立解；選哪兩個也可任意，但操作起來最方便的是：
- 第一個：$E_z \ne 0$、$B_z = 0$；
- 第二個：相反，$E_z = 0$、$B_z \ne 0$。

**命名**（[▶ 32:25](https://youtu.be/IA9-APO6q4k?t=1945)、[▶ 32:56](https://youtu.be/IA9-APO6q4k?t=1976)）：
- **TM 型**（transverse magnetic）：磁場部分是橫向的，即 $B_z = 0$——第一個解。
- **TE 型**（transverse electric）：電場部分是橫向的，即 $E_z = 0$——第二個解。

**線性疊加**（[▶ 32:56](https://youtu.be/IA9-APO6q4k?t=1976)、[▶ 33:29](https://youtu.be/IA9-APO6q4k?t=2009)）：實際情況一般是兩者的某種線性疊加；但電磁學理論是線性的，疊加後的性質等於疊加前個別性質加在一起，所以可以不失一般性地單獨考慮 TM 或 TE。【口頭】「老天爺賞我們一碗飯吃，電磁學的理論是線性的，還好，所以相對容易研究。你們不相信的話，去修非線性力學導論的課試試看，非線性系統把你們弄得七葷八素。」

**各自簡化**（[▶ 38:38](https://youtu.be/IA9-APO6q4k?t=2318)–[▶ 39:40](https://youtu.be/IA9-APO6q4k?t=2380)）：TM 型 $B_z = 0$，$\vec{E}_T$、$\vec{B}_T$ 表達式右側只剩 $E_z$ 那項存活；TE 型 $E_z = 0$，只剩 $B_z$ 那項：

$$
\text{TM：}\ \vec{E}_T = \frac{ik_z}{k_T^2}\nabla_TE_z,\quad \vec{B}_T = \frac{i\omega\epsilon\mu}{k_T^2}\vec{e}_L\times\nabla_TE_z;
\qquad
\text{TE：}\ \vec{E}_T = -\frac{i\omega}{k_T^2}\vec{e}_L\times\nabla_TB_z,\quad \vec{B}_T = \frac{ik_z}{k_T^2}\nabla_TB_z
$$

（這組式子是把 $B_z = 0$ 或 $E_z = 0$ 代入框式的推論結果。）

**$k^2 - k_z^2 = 0$ 怎麼辦**（[▶ 39:40](https://youtu.be/IA9-APO6q4k?t=2380)、[▶ 40:10](https://youtu.be/IA9-APO6q4k?t=2410)）：$\vec{B}_T$ 分母又出現 $k^2 - k_z^2$；萬一剛好等於零該怎麼處理是一個問題。現在一律假設 $k^2 - k_z^2 > 0$，「這個問題咱們先不要苦惱」。

【課本補充】Griffiths p. 427：$E_z = 0$ 叫 TE 波、$B_z = 0$ 叫 TM 波；兩者都為零叫 TEM 波，並在正文證明 TEM 波不能存在於中空波導管中。註腳 24 指出 TEM 波 $k = \omega/c$，Eq. 9.180 變成不定式 $0/0$——正是本課 $k_T^2 = 0$ 的情形。

---

## 5. 好習慣：驗證兩條高斯定律

[▶ 40:10](https://youtu.be/IA9-APO6q4k?t=2410)

**為什麼要驗證**（[▶ 40:10](https://youtu.be/IA9-APO6q4k?t=2410)–[▶ 42:50](https://youtu.be/IA9-APO6q4k?t=2570)）：【口頭】一定要養成好習慣：任何電磁學問題——波導管、下面要講的共振腔、再下面的電磁輻射、以前講過的靜電靜磁——我們要的都是 Maxwell 方程的解。$\vec{E}_T$、$\vec{B}_T$ 的推導只用了 2-1、2-2、4-1、4-2，1 和 3（無源高斯定律、磁高斯定律）好像沒用到，所以要代進去檢查。用一般情況（TM 與 TE 的線性組合，右側兩項都存活）。

**驗證 $\nabla\cdot\vec{E} = 0$**（[▶ 42:50](https://youtu.be/IA9-APO6q4k?t=2570)–[▶ 46:56](https://youtu.be/IA9-APO6q4k?t=2816)）：寫開成橫向部分加縱向部分，縱向部分 $\frac{\partial}{\partial z}$ 帶下 $ik_z$，橫向部分代 $\vec{E}_T$ 的表達式（常數拿出去）：

$$
\nabla\cdot\vec{E} = \left[\frac{i}{k_T^2}\left(k_z\nabla_T^2E_z - \omega\,\nabla_T\cdot\left(\vec{e}_L\times\nabla_TB_z\right)\right) + ik_zE_z\right]e^{i\left(k_zz - \omega t\right)}
$$

- $\nabla_T\cdot\left(\vec{e}_L\times\nabla_TB_z\right)$ 是三重積，有兩個向量（$\nabla_T$ 兩次）一樣，所以是零。
- 剩下兩項：第二項故意在分母、分子各乘 $k^2 - k_z^2$，提出共同因子：
$$
\nabla\cdot\vec{E} = \frac{ik_z}{k_T^2}\left(\nabla_T^2 + k_T^2\right)E_z\,e^{i\left(k_zz - \omega t\right)} = 0
$$

括號裡正是二維 Helmholtz 方程，等於零——「有沒有注意到，所以這個等式是對的」。

**習題**（[▶ 46:56](https://youtu.be/IA9-APO6q4k?t=2816)）：驗證 $\nabla\cdot\vec{B} = 0$。「那個非得是零不可，管你有源無源，因為自然界中找不到磁荷。」

> 以下**不是逐字稿內容**，是習題的推論答案：$\nabla\cdot\vec{B} = \frac{i}{k_T^2}\left(k_z\nabla_T^2B_z + \omega\epsilon\mu\,\nabla_T\cdot\left(\vec{e}_L\times\nabla_TE_z\right)\right) + ik_zB_z = \frac{ik_z}{k_T^2}\left(\nabla_T^2 + k_T^2\right)B_z = 0$，同樣由三重積為零與 $B_z$ 的二維 Helmholtz 方程得到。

**下週預告**（[▶ 47:26](https://youtu.be/IA9-APO6q4k?t=2846)）：今天把 TM 型、TE 型介紹出來；下週分別整理 TM、TE 的情況，再介紹求解的一般性系統化過程，然後才真正求解。

---

## 6. 一頁速查表

| 項目 | 公式 | 關鍵一步 |
|---|---|---|
| 二維 Helmholtz | $\left(\nabla_T^2 + k_T^2\right)\left(\vec{E}, \vec{B}\right) = \vec{0}$，$k_T^2 = k^2 - k_z^2$ | 行波因子 $e^{ik_zz}$ |
| 不衰減條件 | $k_T^2 > 0$（$\vec{k}$ 實數值） | 損耗只能在管壁 |
| $\vec{E}_T$ | $\frac{i}{k_T^2}\left(k_z\nabla_TE_z - \omega\,\vec{e}_L\times\nabla_TB_z\right)$ | (4-1)$\times\omega$ 與 (2-2)$\times k_z$ 消 $\vec{B}_T$ |
| $\vec{B}_T$ | $\frac{i}{k_T^2}\left(k_z\nabla_TB_z + \omega\epsilon\mu\,\vec{e}_L\times\nabla_TE_z\right)$ | (2-1)$\times\omega\epsilon\mu$ 與 (4-2)$\times k_z$ 消 $\vec{E}_T$ |
| 自由度 | 6 個分量中只有 2 個真正自由 | 選 $E_z$、$B_z$ 最方便 |
| TM | $B_z = 0$，$E_z \ne 0$ | 磁場全在橫向 |
| TE | $E_z = 0$，$B_z \ne 0$ | 電場全在橫向 |
| 驗證 | $\nabla\cdot\vec{E} = \frac{ik_z}{k_T^2}\left(\nabla_T^2 + k_T^2\right)E_z = 0$ | 三重積為零＋二維 Helmholtz |

---

## 7. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| TM、TE 分別整理；系統化求解 | 下週（第 125 集起） |
| $k_T^2 = 0$（TEM）的處理 | 待講（Griffiths p. 427 正文：中空波導管不能有 TEM 波） |
| 邊界條件 $\vec{E}_\parallel = 0$、$B_\perp = 0$ | 代入長方形、圓形橫截面求解（第 122 集設定） |

---

## 附：本集一句話總結

> **把行波因子 $e^{ik_zz}$ 代入縱橫分解後的 Maxwell 方程，得二維 Helmholtz 方程與六條方程；由它們消去可把 $\vec{E}_T$、$\vec{B}_T$ 完全寫成 $E_z$、$B_z$ 的表達式（需 $k_T^2 > 0$），所以真正的自由度只有二，兩個線性獨立解選為 TM（$B_z = 0$）與 TE（$E_z = 0$），並回頭驗證高斯定律確實成立。**

---

## ⚠️ 待確認清單

（本集無待確認項。講者姓名見第 001 集。）

---

*筆記依據中興大學物理系「電磁學（三）」8-3 錄影逐字稿（whisper large-v3-turbo，48:02）與課本 Griffiths Introduction to Electrodynamics 4th Ed. §9.5.1 整理。*
