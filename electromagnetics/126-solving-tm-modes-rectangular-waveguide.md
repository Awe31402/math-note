---
course: 電磁學（三）（中興大學物理系）
episode: 126
lecture: 電磁學（三）9-2 求解 TM 型行波
date: 2021-12-04（YouTube 上傳日）
video: https://youtu.be/SJm05IT8Px8
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §9.5.2（pp. 428–429，Eqs. 9.182–9.186）、Prob. 9.28（p. 431）、Prob. 9.31（p. 431）（PDF pp. 447–448、450）
---

# 第 126 集 · 電磁學（三）9-2：求解 TM 型行波——長方形橫截面的分離變數法、分離常數必須為負、TM 主邊界條件定出 $k_x = m\pi/a$、$k_y = n\pi/b$、$m, n$ 只取正整數、橫向場的計算、驗證其餘邊界條件、最低模 TM₁₁、TE 型開頭（$m, n$ 可能為零） [▶ 影片](https://youtu.be/SJm05IT8Px8)

← 上一集：[125（TM 型與 TE 型行波的一般求解過程）](125-tm-te-waveguide-general-procedure.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[127（求解 TE 型行波）](127-solving-te-modes-rectangular-waveguide.md) →

> **課程**：電磁學（三）（Electromagnetism III），國立中興大學物理學系 — 第 126 集
> **講者**：中興大學物理系教授（依第 52 集 `28:20`、第 65 集 `55:00`、第 102 集 `16:06`、第 106 集 `35:25` 與第 112 集 `46:37` 字幕推定為林立教授，待確認，見第 1 集）
> **來源**：YouTube 錄影逐字稿（58:37，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §9.5.2（SI 單位制）
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課堂討論】` 學生指正、講者回應
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：**靜音／板書時段的幻覺字幕**——`10:34` 句尾至 `11:28`、`13:02` 句尾至 `13:51`、`21:30`–`22:30`（「不如把手放在一起 就好／真正」）、`25:22`–`25:52`、`30:10`、`34:15`–`36:15`（「嗯／對」與片尾語）、`43:55`–`45:42`（「煮成冰濃成」）、`47:33`–`49:03`、`51:23`–`51:53`（「导致焦糖／餅乾淨」）、`58:08` 句尾「麻煩了」。這些時段講者在寫板書或等學生提問，沒有內容可還原。其餘：「平面極座標」→ 平面级坐标；「電磁行波」→ 电磁形波／电磁型波；「求解」→ 球检／球简／球解；「拆解」→ 拆检；「Helmholtz」→ Helm Post／Helm host／Helm Hose／HMOS；「除以 $XY$」→ 图上XY（推定）；「解」→ 减；「指數」→ extonational；「零解」→ 0减；「TM／TE 型」→ TN型／T1型／七一型／T1行；「正實數」→ 正式數；「實數」→ 时数；「振盪解」→ 正当解；「待解」→ 代解；「初始條件」同前；「橫截面」→ 横界面／横接面；「邊長」→ 边场；「$E_z$」→ EC／EZ／DZ（37:37）；「$C_1$」→ CE；「存活」→ 成果；「$\pi$」→ 拍／块；「正整數」→ 正识；「取正整數」→ 持正整数；「等於」→ 效于（19:48）；「小抄」→ 小超；「偏微」→ 偏为／片尾／偏尾分；「外積」→ 外机；「$\vec{e}_z\times\vec{e}_y$」→ EZ cross EY；「$\epsilon\mu$」→ Yμ；「$\sin\frac{m\pi}{a}x$」→ sinNπ除以AX（32:12，推定為 $m$）；「方程」→ 房层；「單頻電磁行波解」→ 单屏电磁型波解；「TM₁₁」→ T11；「$m = 1$」→ M等于E；「TM₁₁ 模」→ TEE模；「解出 $E_z$ 來」→ 解除EZ来；「求解」→ 交接（47:03）；「算符」→ 算幅；「邊界條件」→ 边界桥件；「一項」→ 内向；「一串系列」→ 一串子系列。

> 第 125 集介紹了 TM、TE 的求解三部曲；本集真正求解。**第一部曲**：橫截面長方形（邊長 $a$、$b$，原點在角上），在平面直角座標用**分離變數法**解二維 Helmholtz 方程 $W\left(x, y\right) = X\left(x\right)Y\left(y\right)$。兩邊分別只是 $x$、$y$ 的函數，所以都等於同一個常數 $c_x$；後見之明，$c_x$ 不可以是正的（否則是指數暴漲／衰減，代邊界條件只得零解），寫成 $-k_x^2$，同理 $-k_y^2$，得振盪解。四個常數由邊界條件決定，其中一個應由初始條件（灌進波導管頭端時的條件）決定。**TM 型**（$W = E_z$）：解出 $E_z$ 後立刻跳到第三部曲——$E_z$ 本身就平行管壁，所以主邊界條件 $E_z = 0$ 在四面牆上成立；$x = 0$ 給 $C_1 = 0$，$x = a$ 給 $\sin k_xa = 0$ ⇒ $k_x = \frac{m\pi}{a}$；$m = 0$ 得零解不要，$m$ 為負整數得線性相關解沒興趣，所以 $m = 1, 2, 3, \ldots$；同理 $k_y = \frac{n\pi}{b}$。$E_z = A_3\sin\frac{m\pi x}{a}\sin\frac{n\pi y}{b}$，$A_3$ 由初始條件決定。回到第二部曲算 $\vec{E}_T$、$\vec{B}_T$（$k_T^2 = \left(\frac{m\pi}{a}\right)^2 + \left(\frac{n\pi}{b}\right)^2$），再驗證其餘邊界條件 $\vec{E}_\parallel = 0$、$B_\perp = 0$ 都成立。最低的 TM 模是 **TM₁₁**（「最低」的真正意思要等講截止頻率）。**TE 型開頭**（$W = B_z$）：主邊界條件 $\frac{\partial B_z}{\partial n} = 0$ 給出 $B_z \propto \cos\frac{m\pi x}{a}\cos\frac{n\pi y}{b}$；$m = 0$ 或 $n = 0$ 不會得零解而是常數函數，好像可以，暫時保留——TE 和 TM 有一點區別。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 第一部曲：分離變數法解二維 Helmholtz 方程](#1-第一部曲分離變數法解二維-helmholtz-方程)
- [2. TM 型：主邊界條件定出 kₓ、kᵧ](#2-tm-型主邊界條件定出-kₓkᵧ)
- [3. TM 型：橫向場](#3-tm-型橫向場)
- [4. TM 型：驗證其餘邊界條件；最低模 TM₁₁](#4-tm-型驗證其餘邊界條件最低模-tm₁₁)
- [5. TE 型開頭：m、n 可能為零](#5-te-型開頭mn-可能為零)
- [6. 一頁速查表](#6-一頁速查表)
- [7. 與後續集數的連結](#7-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本（Griffiths 4th Ed.） |
|---|---|---|
| 分離變數法 | [▶ 00:00](https://youtu.be/SJm05IT8Px8?t=0) | Eqs. 9.182–9.183（p. 428） |
| TM 主邊界條件 | [▶ 09:32](https://youtu.be/SJm05IT8Px8?t=572) | Prob. 9.31（p. 431） |
| TM 橫向場 | [▶ 26:22](https://youtu.be/SJm05IT8Px8?t=1582) | Eq. 9.180（p. 426） |
| 驗證、TM₁₁ | [▶ 36:45](https://youtu.be/SJm05IT8Px8?t=2205) | Prob. 9.31 |
| TE 開頭 | [▶ 46:12](https://youtu.be/SJm05IT8Px8?t=2772) | Eqs. 9.184–9.186（pp. 428–429）、Prob. 9.28 |

---

## 1. 第一部曲：分離變數法解二維 Helmholtz 方程

[▶ 00:00](https://youtu.be/SJm05IT8Px8?t=0)

**方程與座標**（[▶ 00:00](https://youtu.be/SJm05IT8Px8?t=0)–[▶ 01:36](https://youtu.be/SJm05IT8Px8?t=96)）：TM 型、TE 型求解的標準化三部曲，第一部曲是解二維 Helmholtz 方程（第 125 集以 $W$ 統一代表縱向場：TM 取 $W = E_z$，TE 取 $W = B_z$）：

$$
\left(\nabla_T^2 + k_T^2\right)W\left(\vec{r}_T\right) = 0
$$

橫截面是規則形狀時求解方法非常簡單：長方形（含正方形）用直角座標；正圓形把 $z$ 軸選成通過圓心，用平面極座標。兩種情況都可以用**分離變數法**。先講長方形：黑板平面是橫截面，$z$ 軸在一個角上、垂直黑板指出來，電磁行波沿這個方向在中空軸線型波導管中傳播。

**Step 1：分離**（[▶ 01:36](https://youtu.be/SJm05IT8Px8?t=96)–[▶ 03:11](https://youtu.be/SJm05IT8Px8?t=191)）：令 $W\left(x, y\right) = X\left(x\right)Y\left(y\right)$，代回：

$$
X''Y + XY'' + k_T^2XY = 0
$$

等式右側是零，兩側同除以 $XY$，故意把兩項搬到右側：

$$
\frac{X''}{X} = -\frac{Y''}{Y} - k_T^2
$$

【課堂討論】（[▶ 02:07](https://youtu.be/SJm05IT8Px8?t=127)、[▶ 02:38](https://youtu.be/SJm05IT8Px8?t=158)）學生指出板書少寫一個 $Y$：「對，很好，這邊少寫一個 $Y$。」

**Step 2：兩邊都是常數**（[▶ 03:11](https://youtu.be/SJm05IT8Px8?t=191)–[▶ 04:11](https://youtu.be/SJm05IT8Px8?t=251)）：左側只是 $x$ 的函數，右側（含常數項）只是 $y$ 的函數；$x$、$y$ 是兩個獨立自變數，可以相互獨立地任意取值，而等式永遠成立——唯一的可能是左側是 $x$ 的常數函數、右側是 $y$ 的常數函數，而且數值相等，叫 $c_x$：

$$
\frac{X''}{X} = c_x,\qquad -\frac{Y''}{Y} - k_T^2 = c_x
$$

**Step 3：$c_x$ 的正負**（[▶ 04:11](https://youtu.be/SJm05IT8Px8?t=251)–[▶ 06:17](https://youtu.be/SJm05IT8Px8?t=377)）：後見之明，$c_x$ 不可以是正的——那樣解是 $e^{\pm\sqrt{c_x}x}$，一個暴漲、一個衰減；$x$ 的取值範圍有限，它不會暴漲也不會衰減，而且（電磁學（一）講過）這種解代邊界條件只會得到零解。「我們不要零解，零解代表什麼都沒有；我在解 TM 型、TE 型，裡面有東西在傳播。」所以 $c_x \le 0$；$c_x = 0$ 能不能，以後遇到特定情況再討論（第 2 節會回答）。$c_x < 0$ 的負實數可寫成負號乘一個實數的平方，不失一般性取 $k_x > 0$：

$$
X'' + k_x^2X = 0
$$

**Step 4：$y$ 的部分**（[▶ 06:17](https://youtu.be/SJm05IT8Px8?t=377)–[▶ 07:20](https://youtu.be/SJm05IT8Px8?t=440)）：同理 $Y'' + \left(k_T^2 - k_x^2\right)Y = 0$；若 $k_T^2 - k_x^2$ 是負數，負負得正又得指數解，代邊界條件也得零解。所以 $k_T^2 - k_x^2 > 0$，寫成 $k_y^2$，取 $k_y > 0$：

$$
Y'' + k_y^2Y = 0,\qquad k_T^2 = k_x^2 + k_y^2
$$

**Step 5：通解**（[▶ 07:20](https://youtu.be/SJm05IT8Px8?t=440)–[▶ 08:59](https://youtu.be/SJm05IT8Px8?t=539)）：$x$、$y$ 部分都是振盪解——不管 TE 型還是 TM 型，波導管內的電磁行波在橫向平面也是振盪型的：

$$
W\left(x, y\right) = \left(C_1\cos k_xx + D_1\sin k_xx\right)\left(C_2\cos k_yy + D_2\sin k_yy\right)
$$

$C_1$、$D_1$、$C_2$、$D_2$ 四個待解常數由邊界條件決定；不過其中一個應由**初始條件**決定——把 TM 或 TE 型電磁行波灌進波導管頭端的時刻叫初始時刻，灌進去的條件叫初始條件。

【課本補充】Griffiths Eqs. 9.182–9.183（p. 428）同樣以 $-k_x^2$、$-k_y^2$ 為分離常數，並得 $-k_x^2 - k_y^2 + \left(\omega/c\right)^2 - k^2 = 0$（課本的 $k$ 是本課的 $k_z$）。

---

## 2. TM 型：主邊界條件定出 kₓ、kᵧ

[▶ 09:32](https://youtu.be/SJm05IT8Px8?t=572)

**跳到第三部曲**（[▶ 09:32](https://youtu.be/SJm05IT8Px8?t=572)–[▶ 13:02](https://youtu.be/SJm05IT8Px8?t=782)）：TM 型 $W = E_z$。解出來後仔細一看：$E_z$ 本身就是**平行於管壁**的電場分量；管壁是理想導體，所以在管壁上要為零——主邊界條件：

$$
E_z\left(0, y\right) = E_z\left(a, y\right) = 0\ \left(\text{任意 } y\right),\qquad
E_z\left(x, 0\right) = E_z\left(x, b\right) = 0\ \left(\text{任意 } x\right)
$$

（$x = 0$、$x = a$、$y = 0$、$y = b$ 是四面牆。）

**Step 1：$x = 0$**（[▶ 14:21](https://youtu.be/SJm05IT8Px8?t=861)、[▶ 14:55](https://youtu.be/SJm05IT8Px8?t=895)）：$\cos 0 = 1$、$\sin 0 = 0$，得 $C_1\left(\cdots y\text{ 的部分}\right) = 0$ 對任意 $0 < y < b$ 成立，所以 $C_1 = 0$。

**Step 2：$x = a$**（[▶ 15:25](https://youtu.be/SJm05IT8Px8?t=925)–[▶ 16:28](https://youtu.be/SJm05IT8Px8?t=988)）：剩 $D_1\sin k_xa\left(\cdots\right) = 0$。兩個可能：$D_1 = 0$ 或 $\sin k_xa = 0$。若 $D_1$ 也是零，$E_z$ 變成零函數，代入 $\vec{E}_T$、$\vec{B}_T$ 的式子也跟著是零——「啥都沒有了，又變成零解，我不要啊」。所以

$$
\sin k_xa = 0 \quad\Rightarrow\quad k_xa = m\pi,\quad m = 0, \pm 1, \pm 2, \ldots
$$

**Step 3：篩選 $m$**（[▶ 17:00](https://youtu.be/SJm05IT8Px8?t=1020)–[▶ 19:48](https://youtu.be/SJm05IT8Px8?t=1188)）：
- $m = 0$ ⇒ $k_x = 0$（$a > 0$）⇒ $\sin k_xx = 0$，整個又變成零。所以 $m \ne 0$。
- $m = 1$ 與 $m = -1$ 代進去只差一個負號，得的不是線性獨立解，是線性相關解；所以負整數那一系列沒興趣。
- 所以 $m = 1, 2, 3, \ldots$，$k_x = \frac{m\pi}{a}$，分離常數 $c_x = -\frac{m^2\pi^2}{a^2} < 0$。

**Step 4：$y = 0$、$y = b$**（[▶ 19:48](https://youtu.be/SJm05IT8Px8?t=1188)–[▶ 20:52](https://youtu.be/SJm05IT8Px8?t=1252)）：論證一模一樣：$C_2 = 0$、$D_2 \ne 0$，$k_yb = n\pi$，$n$ 不能是 0、負整數給線性相關解，所以 $n = 1, 2, 3, \ldots$，$k_y = \frac{n\pi}{b}$。

**Step 5：TM 的 $E_z$**（[▶ 23:00](https://youtu.be/SJm05IT8Px8?t=1380)–[▶ 24:33](https://youtu.be/SJm05IT8Px8?t=1473)）：兩個不為零的常數乘在一起，用一個新常數 $A_3$ 表示（講者「照我的小抄」取名）：

$$
\boxed{E_z = A_3\sin\frac{m\pi x}{a}\sin\frac{n\pi y}{b}\,e^{i\left(k_zz - \omega t\right)},\qquad m, n = 1, 2, 3, \ldots}
$$

$A_3$ 不可以是零（否則整個是零函數），看起來要由初始條件代進去才能得出。$m$、$n$ 若取零就是零函數，不要。所以剛才 $c_x$ 能不能等於零的答案有了：對 TM 型，**$c_x$ 不可以等於零**。

---

## 3. TM 型：橫向場

[▶ 26:22](https://youtu.be/SJm05IT8Px8?t=1582)

第一部曲解出 $E_z$ → 跳到第三部曲代主邊界條件、弄出未知係數 → 回到第二部曲代公式（第 124 集）（[▶ 26:22](https://youtu.be/SJm05IT8Px8?t=1582)–[▶ 27:22](https://youtu.be/SJm05IT8Px8?t=1642)）：

$$
\vec{E}_T = \frac{ik_z}{k_T^2}\nabla_TE_z,\qquad \vec{B}_T = \frac{i\omega\epsilon\mu}{k_T^2}\,\vec{e}_z\times\nabla_TE_z,\qquad
k_T^2 = k^2 - k_z^2 = \left(\frac{m\pi}{a}\right)^2 + \left(\frac{n\pi}{b}\right)^2
$$

**電場**（[▶ 27:22](https://youtu.be/SJm05IT8Px8?t=1642)–[▶ 28:59](https://youtu.be/SJm05IT8Px8?t=1739)）：直角座標中 $\nabla_T = \vec{e}_x\partial_x + \vec{e}_y\partial_y$，心算即得（仍在複數表示式裡）：

$$
E_x = \frac{ik_zA_3}{k_T^2}\frac{m\pi}{a}\cos\frac{m\pi x}{a}\sin\frac{n\pi y}{b},\qquad
E_y = \frac{ik_zA_3}{k_T^2}\frac{n\pi}{b}\sin\frac{m\pi x}{a}\cos\frac{n\pi y}{b}
$$

（共同因子 $e^{i\left(k_zz - \omega t\right)}$ 省略，下同。）對 $x$ 偏微時第一個 $\sin$ 變 $\cos$，第二個沒被打擾。

**習題**（[▶ 28:59](https://youtu.be/SJm05IT8Px8?t=1739)、[▶ 29:30](https://youtu.be/SJm05IT8Px8?t=1770)）：驗證 $\nabla\cdot\vec{E} = 0$；驗證 $E_x$、$E_y$ 也滿足 Helmholtz 方程。

**磁場**（[▶ 30:40](https://youtu.be/SJm05IT8Px8?t=1840)–[▶ 33:12](https://youtu.be/SJm05IT8Px8?t=1992)）：稍稍複雜一點——先取橫向梯度，再讓 $\vec{e}_z$ 在左邊和它取外積，仍可心算：$\vec{e}_z\times\vec{e}_y = -\vec{e}_x$（多一個負號）、$\vec{e}_z\times\vec{e}_x = +\vec{e}_y$：

$$
B_x = -\frac{i\omega\epsilon\mu A_3}{k_T^2}\frac{n\pi}{b}\sin\frac{m\pi x}{a}\cos\frac{n\pi y}{b},\qquad
B_y = \frac{i\omega\epsilon\mu A_3}{k_T^2}\frac{m\pi}{a}\cos\frac{m\pi x}{a}\sin\frac{n\pi y}{b},\qquad B_z = 0
$$

$k_T^2 = \left(\frac{m^2}{a^2} + \frac{n^2}{b^2}\right)\pi^2 > 0$，才能放在分母。

**習題**（[▶ 33:43](https://youtu.be/SJm05IT8Px8?t=2023)）：養成好習慣，檢查磁高斯定律是否滿足（「不被滿足那就完蛋了」），以及 $B_x$、$B_y$ 各自滿足 Helmholtz 方程。

> 以下**不是逐字稿內容**，是兩條散度習題的推論驗算：
> - $\nabla\cdot\vec{E} = \partial_xE_x + \partial_yE_y + ik_zE_z = -\frac{ik_z}{k_T^2}\left[\left(\frac{m\pi}{a}\right)^2 + \left(\frac{n\pi}{b}\right)^2\right]E_z + ik_zE_z = -ik_zE_z + ik_zE_z = 0$。
> - $\nabla\cdot\vec{B} = \partial_xB_x + \partial_yB_y = \frac{i\omega\epsilon\mu A_3}{k_T^2}\frac{m\pi}{a}\frac{n\pi}{b}\left(-\cos\cdot\cos + \cos\cdot\cos\right) = 0$。

---

## 4. TM 型：驗證其餘邊界條件；最低模 TM₁₁

[▶ 36:45](https://youtu.be/SJm05IT8Px8?t=2205)

**TM 模與最低模**（[▶ 36:45](https://youtu.be/SJm05IT8Px8?t=2205)–[▶ 38:20](https://youtu.be/SJm05IT8Px8?t=2300)）：TM 型單頻電磁行波解，不同的 $\left(m, n\right)$ 組合是不同的 TM 模式（mode），記為 TM$_{mn}$；$m$、$n$ 都不可以為零，其中任何一個為零都不行。所以最低的 TM 模是 $m = n = 1$，即 **TM₁₁**。
- 「最低」是什麼意思？還沒講波導管內電磁行波的**截止頻率**觀念，現在講不清楚；姑且想成數目字最小。將來講截止頻率時再進一步說明。

**驗證其餘邊界條件**（[▶ 38:20](https://youtu.be/SJm05IT8Px8?t=2300)–[▶ 43:02](https://youtu.be/SJm05IT8Px8?t=2582)）：還剩一點小尾巴，很重要。$E_z$ 的邊界條件已經用掉了（得到兩個係數，另兩個乘成 $A_3$）。其餘的：

| 分量 | 對哪兩面平行／垂直 | 要求 | 檢查 |
|---|---|---|---|
| $E_x$ | 平行於下面 $y = 0$、上面 $y = b$ | $E_x\left(x, 0\right) = E_x\left(x, b\right) = 0$ | 含 $\sin\frac{n\pi y}{b}$ ✓ |
| $E_y$ | 平行於左面 $x = 0$、右面 $x = a$ | $E_y\left(0, y\right) = E_y\left(a, y\right) = 0$ | 含 $\sin\frac{m\pi x}{a}$ ✓ |
| $B_x$ | 垂直於左面、右面 | $B_x\left(0, y\right) = B_x\left(a, y\right) = 0$ | 含 $\sin\frac{m\pi x}{a}$ ✓ |
| $B_y$ | 垂直於下面、上面 | $B_y\left(x, 0\right) = B_y\left(x, b\right) = 0$ | 含 $\sin\frac{n\pi y}{b}$ ✓ |

「這樣子才通通檢驗完畢，一切都正常、一切都正確。」TM 型的問題解完了。

【課本補充】Griffiths Prob. 9.31（p. 431）要求讀者自行推出長方形波導管的 TM 理論：縱向電場、截止頻率、波速與群速，以及最低 TM 截止頻率與最低 TE 截止頻率之比。

---

## 5. TE 型開頭：m、n 可能為零

[▶ 46:12](https://youtu.be/SJm05IT8Px8?t=2772)

**設定**（[▶ 46:12](https://youtu.be/SJm05IT8Px8?t=2772)、[▶ 47:03](https://youtu.be/SJm05IT8Px8?t=2823)）：TE 型 $B_z \ne 0$、$E_z = 0$，$W = B_z\left(x, y\right)$，分離變數得同樣的通解。立刻跳過第二部曲，到第三部曲代邊界條件——TE 型稍微麻煩一點，沒辦法。

**主邊界條件**（[▶ 49:33](https://youtu.be/SJm05IT8Px8?t=2973)–[▶ 50:39](https://youtu.be/SJm05IT8Px8?t=3039)）：形式稍微複雜：

$$
\left.\frac{\partial B_z}{\partial n}\right|_{\text{管壁}} \equiv \left.\vec{n}\cdot\nabla_TB_z\right|_{\text{管壁}} = 0
$$

$\vec{n}$ 是垂直管壁、指出去的單位向量。長方形橫截面：右牆 $\vec{n} = \vec{e}_x$、左牆 $-\vec{e}_x$、上牆 $\vec{e}_y$、下牆 $-\vec{e}_y$；右側是零，所以負號沒影響。

**Step 1：$\vec{n} = \pm\vec{e}_x$ 那一組**（[▶ 52:23](https://youtu.be/SJm05IT8Px8?t=3143)–[▶ 54:33](https://youtu.be/SJm05IT8Px8?t=3273)）：內積挑出 $\nabla_T$ 的 $x$ 分量，對 $x$ 偏微只動到第一個括號：

$$
\left.\frac{\partial B_z}{\partial x}\right|_{x = 0} = 0 \Rightarrow D_1k_x = 0 \Rightarrow D_1 = 0\ \left(k_x \ne 0\text{ 時}\right)
$$

只剩 $C_1\cos k_xx\left(\cdots\right)$。

**Step 2：$x = a$**（[▶ 54:33](https://youtu.be/SJm05IT8Px8?t=3273)–[▶ 56:06](https://youtu.be/SJm05IT8Px8?t=3366)）：$-C_1k_x\sin k_xa\left(\cdots\right) = 0$；$D_1$ 已為零，$C_1$ 不可以再是零，所以 $\sin k_xa = 0$，$k_xa = m\pi$。
- **$m = 0$ 可不可以？** $k_x = 0$ 時 $\cos k_xx$ 不會變成零函數，而是**常數函數 1**——看起來好像可以，先暫時保留，到時候還要特別討論。
- $m$ 為負整數那一串和正整數得線性相關解，拿掉。所以 $m = 0$（暫時保留）、$1, 2, 3, \ldots$

**Step 3：$\vec{n} = \pm\vec{e}_y$ 那一組**（[▶ 56:06](https://youtu.be/SJm05IT8Px8?t=3366)–[▶ 58:08](https://youtu.be/SJm05IT8Px8?t=3488)）：請大家自己做：$D_2 = 0$，$C_2 \ne 0$，$k_y = \frac{n\pi}{b}$，$n$ 同樣可以是零。所以

$$
B_z = C_1C_2\cos\frac{m\pi x}{a}\cos\frac{n\pi y}{b}\,e^{i\left(k_zz - \omega t\right)}
$$

$m$、$n$ 就算都是零，也不會給出零解，而是常數函數解——「好像可以哦」。$m = 0$、$n = 0$ 這兩個可能性都暫時保留。**TE 模和 TM 模有一點區別。**下課。

【課本補充】Griffiths Eqs. 9.184–9.186（pp. 428–429）：$k_x = m\pi/a$（$m = 0, 1, 2, \ldots$）、$k_y = n\pi/b$（$n = 0, 1, 2, \ldots$），$B_z = B_0\cos\left(m\pi x/a\right)\cos\left(n\pi y/b\right)$，稱 TE$_{mn}$ 模；習慣上第一個下標配較長的邊（設 $a \ge b$），且**至少一個下標不為零**——見 Prob. 9.28「證明長方形波導管中不能有 TE₀₀ 模」。

---

## 6. 一頁速查表

| 項目 | 公式 | 關鍵一步 |
|---|---|---|
| 分離變數 | $W = X\left(x\right)Y\left(y\right)$，$X'' + k_x^2X = 0$，$Y'' + k_y^2Y = 0$ | 兩邊分別只依賴 $x$、$y$ ⇒ 常數 |
| 分離常數 | $c_x = -k_x^2 < 0$ | 正的 ⇒ 指數解 ⇒ 零解 |
| 色散關係 | $k_T^2 = k^2 - k_z^2 = k_x^2 + k_y^2$ | |
| TM 主邊界條件 | $E_z = 0$（四面牆） | $E_z$ 平行管壁 |
| TM 的 $k_x$、$k_y$ | $\frac{m\pi}{a}$、$\frac{n\pi}{b}$，$m, n = 1, 2, \ldots$ | 0 給零解；負的線性相關 |
| TM 的 $E_z$ | $A_3\sin\frac{m\pi x}{a}\sin\frac{n\pi y}{b}$ | $A_3$ 由初始條件 |
| TM 的 $\vec{E}_T$ | $\frac{ik_z}{k_T^2}\nabla_TE_z$ | 心算 |
| TM 的 $\vec{B}_T$ | $\frac{i\omega\epsilon\mu}{k_T^2}\vec{e}_z\times\nabla_TE_z$ | $\vec{e}_z\times\vec{e}_y = -\vec{e}_x$ |
| 其餘邊界條件 | $E_x$、$B_y$ 含 $\sin\frac{n\pi y}{b}$；$E_y$、$B_x$ 含 $\sin\frac{m\pi x}{a}$ | 自動滿足 |
| 最低 TM 模 | TM₁₁ | 「最低」待截止頻率說明 |
| TE 主邊界條件 | $\frac{\partial B_z}{\partial n} = 0$ | |
| TE 的 $B_z$ | $\cos\frac{m\pi x}{a}\cos\frac{n\pi y}{b}$，$m, n = 0$ 暫時保留 | $\cos 0 = 1$ 不是零函數 |

---

## 7. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| TE 型的 $\vec{E}_T$、$\vec{B}_T$；$m = 0$ 或 $n = 0$ 的特殊討論 | 第 127 集（求解 TE 型行波） |
| 「最低」模、截止頻率 | 之後講截止頻率時 |
| 正圓形橫截面（極座標分離變數） | 待講 |

---

## 附：本集一句話總結

> **長方形波導管中，以分離變數法解二維 Helmholtz 方程（分離常數必為負，得振盪解），TM 型的主邊界條件 $E_z = 0$ 定出 $k_x = \frac{m\pi}{a}$、$k_y = \frac{n\pi}{b}$（$m, n$ 為正整數），$E_z = A_3\sin\frac{m\pi x}{a}\sin\frac{n\pi y}{b}$，橫向場由公式心算並自動滿足其餘邊界條件，最低模為 TM₁₁；TE 型則得 $B_z \propto \cos\frac{m\pi x}{a}\cos\frac{n\pi y}{b}$，$m$、$n$ 可能為零，暫時保留。**

---

## ⚠️ 待確認清單

（本集無待確認項。講者姓名見第 001 集。）

---

*筆記依據中興大學物理系「電磁學（三）」9-2 錄影逐字稿（whisper large-v3-turbo，58:37）與課本 Griffiths Introduction to Electrodynamics 4th Ed. §9.5.2 整理。*
