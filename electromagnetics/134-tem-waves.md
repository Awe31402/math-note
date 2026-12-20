---
course: 電磁學（三）（中興大學物理系）
episode: 134
lecture: 電磁學（三）12-1 關於 TEM 型的行波
date: 2021-12-17（YouTube 上傳日）
video: https://youtu.be/Lz3NhiUPcgg
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §9.5.1（p. 427，TEM 不存在的證明與註腳 24）、§9.5.3（pp. 431–432，Eqs. 9.193–9.197）、Prob. 9.28（p. 431）、Prob. 9.32（p. 432）（PDF pp. 446、450–451）
---

# 第 134 集 · 電磁學（三）12-1：關於 TEM 型的行波——中空波導管內 TEM 不存在的兩種證明（反證法用 Ampère 定律、直接證明用 Laplace 方程的極值性質）、同軸電纜為何可以（二重連通區域）、TEM 無色散無截止頻率、同心圓同軸電纜借用靜電／靜磁解、驗證邊界條件 [▶ 影片](https://youtu.be/Lz3NhiUPcgg)

← 上一集：[133（波導管內的能量損耗（續））](133-energy-loss-in-waveguides-2.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[135（同軸電纜和共振腔）](135-coaxial-cable-and-resonant-cavities.md) →

> **課程**：電磁學（三）（Electromagnetism III），國立中興大學物理學系 — 第 134 集
> **講者**：中興大學物理系教授（依第 52 集 `28:20`、第 65 集 `55:00`、第 102 集 `16:06`、第 106 集 `35:25` 與第 112 集 `46:37` 字幕推定為林立教授，待確認，見第 1 集）
> **來源**：YouTube 錄影逐字稿（59:32，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §9.5（SI 單位制）
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：**靜音／板書時段的幻覺字幕**——`33:43` 句尾至 `38:41`（「优优独播剧场…／感谢观看」反覆）、`43:25`–`45:24`（「用agi拌均勻／搖 конце醃檬 切成／中文字幕志愿者 杨栋梁」）、`51:22`（「谢谢大家」）。這些時段講者在寫板書或等學生提問，沒有內容可還原。其餘：「TEM」→ TEN／T1M／T1按摩／ITEM／ATEM；「TE₀₀」→ T100模；「反證法」→ 反正法；「磁荷」→ 磁壳／此刻；「靜場」→ 进场；「時變場」→ 实变场／石变场；「橫截面」→ 横界面／横结面／横接面；「理想導體」→ 理想道体／理想高体；「材質」→ 裁局；「單連通」→ 单联通／单连同；「無自由源」→ 无自由元／无自由原；「環場積分」→ 环场G（推定）；「內積」→ 内极；「面積元」→ 面积源；「膜」→ 模；「良導體」→ 量导体／量刀体／两导体；「同軸電纜」→ 铜轴电缆／同舟电缆／重周见来／同轴垫了；「二重連通區域」→ 二重连同曲；「電磁行波」→ 电磁行播／电磁性波／电磁型波；「簡諧振盪」→ 减斜震荡（推定）；「偏微」→ 偏为／片尾／偏维／偏围；「那一項」→ 内向；「電場」→ 电厂；「純量函數」→ 存量函数；「$\nabla_T^2$」→ 到三角T的平方；「旋度」→ 旋渡；「$\phi\left(x, y\right)$」→ C of x y／V of xy／Phe of x y；「恆等於」→ 横等于／很等于；「通通」→ 重重；「波導管」→ 波刀罐／波道管；「矩形」→ 举行；「管壁」→ 管B／管闭；「課」→ 科；「相速率」→ 上速率；「$\omega$」→ Omida；「色散」→ 射散；「推導」→ 推到；「規則」→ 规子；「回復」→ 回复；「線電荷密度」→ 限电荷密度；「靜磁」→ 静词／进词；「圓柱對稱」→ 原度对称；「$\phi$ 方向」→ V方向／费方向；「$\epsilon$」→ y；「乘回去」→ 称回去；「未知待解」→ 未知代解；「常數」→ 长出；「實部」→ 十步；「這一項」→ 证券（推定）；「徑向」→ 镜像方向。

> 終於討論 **TEM 型**單頻電磁行波。先證明**中空軸線型波導管內 TEM 不存在**，兩種方法：① **反證法**：$E_z = B_z = 0$ ⇒ 磁力線只能在橫截面內自行閉合；理想導體管壁要求 $B_\perp = 0$，磁力線不能鑽進牆壁再出來，只能在單連通的中空區域內閉合；對這條磁力線用無自由源的 Ampère–Maxwell 定律，左側環場積分不為零，右側 $\propto\int E_z\,da$ 也不能為零，與 $E_z = 0$ 矛盾。② **直接證明**（講者認為比較好：數學清楚、物理圖像更清楚）：TEM 的八個分量式中，式 1、5 說 $\vec{E}_T$ 在二維橫截面散度、旋度都是零 ⇒ $\vec{E}_T = -\nabla_T\phi$、$\nabla_T^2\phi = 0$；Laplace 方程的極值只出現在邊界；理想導體 $\vec{E}_\parallel = 0$ ⇒ $\phi$ 沿邊界是常數 ⇒ 極大值 = 極小值 ⇒ $\phi$ 是常數函數 ⇒ $\vec{E} = 0$、$\vec{B} = 0$。於是第 127 集的 TE₀₀（= TEM）不存在，論證完成。兩種證明都說明**同軸電纜**為何可以：可傳播區域是**二重連通**的，內外兩圈邊界可以是不同常數。三個**思考問題**：管壁是良導體時論證卡住，是否代表可以有 TEM？由散度、旋度為零能否直接套 Helmholtz 定理得 $\vec{E}_T = 0$？推導中要 $E_y \ne 0$ 才能消去，若 $E_y = 0$ 怎麼辦？式 3、7 合併得 $k_z^2 = \omega^2\epsilon\mu$，**TEM 相速率 $= 1/\sqrt{\epsilon\mu}$ 與 $\omega$ 無關：沒有色散、沒有截止頻率**。同心圓同軸電纜（內徑 $a$、外徑 $b$）：式 1、5 與 2、8 在數學形式上分別像無源靜電與靜磁方程，取巧借用線電荷與穩恆線電流的解：$\vec{E}_T = \frac{\lambda}{2\pi\epsilon s}\vec{e}_s$、$\vec{B}_T = \frac{\mu I}{2\pi s}\vec{e}_\phi$；$\lambda$、$I$ 換成未知常數 $A$、$A'$，兩者的關聯要從式 3、4、6、7 得出。要養成好習慣驗證 Maxwell 方程與邊界條件——$\vec{E}$ 沿徑向、$\vec{B}$ 沿 $\phi$ 方向，邊界條件「無聊地」以零等於零成立。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 證明一：反證法](#1-證明一反證法)
- [2. 為什麼同軸電纜可以（反證法版）](#2-為什麼同軸電纜可以反證法版)
- [3. 證明二：從 Maxwell 方程直接證明](#3-證明二從-maxwell-方程直接證明)
- [4. 思考問題；同軸電纜（直接證明版）](#4-思考問題同軸電纜直接證明版)
- [5. TEM 沒有色散、沒有截止頻率](#5-tem-沒有色散沒有截止頻率)
- [6. 同心圓同軸電纜：借用靜電、靜磁的解](#6-同心圓同軸電纜借用靜電靜磁的解)
- [7. 完整解與驗證](#7-完整解與驗證)
- [8. 一頁速查表](#8-一頁速查表)
- [9. 與後續集數的連結](#9-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本（Griffiths 4th Ed.） |
|---|---|---|
| 反證法 | [▶ 00:00](https://youtu.be/Lz3NhiUPcgg?t=0) | —（課本只用直接證明） |
| 直接證明 | [▶ 10:47](https://youtu.be/Lz3NhiUPcgg?t=647) | §9.5.1（p. 427） |
| TE₀₀ 論證完成 | [▶ 23:43](https://youtu.be/Lz3NhiUPcgg?t=1423) | Prob. 9.28（p. 431） |
| 無色散、無截止 | [▶ 30:09](https://youtu.be/Lz3NhiUPcgg?t=1809) | Eq. 9.193（p. 431） |
| 同軸電纜的解 | [▶ 39:11](https://youtu.be/Lz3NhiUPcgg?t=2351) | Eqs. 9.194–9.197（pp. 431–432）、Prob. 9.32 |

---

## 1. 證明一：反證法

[▶ 00:00](https://youtu.be/Lz3NhiUPcgg?t=0)

前面預告了好幾次，現在證明：**中空軸線型波導管內，TEM 型行波不存在**。先介紹反證法（[▶ 00:31](https://youtu.be/Lz3NhiUPcgg?t=31)）。

**Step 1：假設存在**（[▶ 00:31](https://youtu.be/Lz3NhiUPcgg?t=31)–[▶ 01:31](https://youtu.be/Lz3NhiUPcgg?t=91)）：TEM ⇒ $E_z = B_z = 0$；橫向場不可以都是零（否則什麼都沒有）。看磁力線：自然界到目前沒找到磁荷，磁高斯定律 $\nabla\cdot\vec{B} = 0$ 不管靜場、時變場都成立，磁力線一定是封閉曲線。$B_z = 0$，所以磁力線只能在橫向平面（$xy$ 平面）中自行閉合。

**Step 2：理想導體管壁**（[▶ 01:31](https://youtu.be/Lz3NhiUPcgg?t=91)–[▶ 03:02](https://youtu.be/Lz3NhiUPcgg?t=182)）：中空 ⇒ 橫截面是單連通區域。本來磁力線可以跑進管壁裡再出來閉合；但管壁是理想導體，$B_\perp = 0$ 在壁面上處處成立，這種情形不會發生。所以磁力線必定在橫截面內、在這個單連通區域裡自行閉合。把這條磁力線叫 $L$，它包住的面叫 $S$，$\partial S = L$。

**Step 3：Ampère–Maxwell 定律**（[▶ 03:33](https://youtu.be/Lz3NhiUPcgg?t=213)–[▶ 05:09](https://youtu.be/Lz3NhiUPcgg?t=309)）：無自由源（$\vec{J}_f = 0$）的積分形式：

$$
\oint_L\vec{B}\cdot d\vec{r} = \epsilon\mu\frac{d}{dt}\int_S\vec{E}\cdot d\vec{a} = -i\omega\epsilon\mu\int_SE_z\,da
$$

$L$ 在橫截面內，$d\vec{r}$ 垂直 $z$ 軸；$d\vec{a}$ 的法線方向是 $z$，內積挑出 $E_z$。左側剛好沿磁力線積分，當然不是零；所以右側也不能為零，$E_z$ 不可能是零函數——與 $E_z = 0$ 的假設**矛盾**。所以 TEM 模在中空軸線型波導管內不存在。

**思考問題一**（[▶ 05:40](https://youtu.be/Lz3NhiUPcgg?t=340)–[▶ 07:43](https://youtu.be/Lz3NhiUPcgg?t=463)）：論證中只要有一個條件不對就會卡住。$B_\perp = 0$ 來自管壁是理想導體；但理想導體在真實世界不存在，管壁總是良導體，嚴格來說這個邊界條件不存在，論證只能到那裡為止。這是否代表**管壁是良導體的中空波導管裡可以有 TEM 模**？請回去想。

---

## 2. 為什麼同軸電纜可以（反證法版）

[▶ 07:43](https://youtu.be/Lz3NhiUPcgg?t=463)

接下來要介紹的同軸電纜可以傳輸 TEM 行波。為什麼？再檢討反證法（[▶ 07:43](https://youtu.be/Lz3NhiUPcgg?t=463)–[▶ 10:47](https://youtu.be/Lz3NhiUPcgg?t=647)）：
- 剛才的論證沒要求橫截面是長方形或正圓，任意形狀都行。同軸電纜的橫截面：中間是軸所占的區域，外面是管壁，都回到理想導體。可以傳播電磁行波的區域是**二重連通區域**。
- 讓磁力線 $L$ 繞著中間的軸，它包住的面 $S$ 包含中間那一塊。同樣論證得出 $\int_SE_z\,da \ne 0$——但現在可以讓**中間軸那一塊**的 $E_z$ 不為零，而在二重連通的傳播區域中 $E_z$ 仍然是零。不會矛盾，論證走得下去。
- 所以同軸電纜的奧秘在中間那條纜線：可以在它裡面玩花樣，支持二重連通區域中的 TEM 模。

> 以下**不是逐字稿內容**，是依 Ampère–Maxwell 定律推論的補充：完整的式子是 $\oint\vec{B}\cdot d\vec{r} = \mu I_{\text{enc}} + \epsilon\mu\frac{d}{dt}\int E_z\,da$；中心導體帶有沿 $z$ 方向的傳導電流 $I$，左側不為零由它負責，傳播區域的 $E_z$ 就可以是零。

---

## 3. 證明二：從 Maxwell 方程直接證明

[▶ 10:47](https://youtu.be/Lz3NhiUPcgg?t=647)

【口頭】講者認為這個方法比較好：一是數學過程清楚，二是同樣能提供很清楚的物理圖像，說不定更清楚（[▶ 10:47](https://youtu.be/Lz3NhiUPcgg?t=647)）。

**設定**（[▶ 11:19](https://youtu.be/Lz3NhiUPcgg?t=679)–[▶ 12:54](https://youtu.be/Lz3NhiUPcgg?t=774)）：

$$
\vec{E} = \vec{E}_T\left(x, y\right)e^{i\left(k_zz - \omega t\right)},\qquad \vec{B} = \vec{B}_T\left(x, y\right)e^{i\left(k_zz - \omega t\right)},\qquad E_z = B_z = 0
$$

每個 $\partial_z$ 偏微下來一個 $ik_z$，每個 $\partial_t$ 下來一個 $-i\omega$；$E_z$、$B_z$ 是零函數，對它們不管怎麼偏微都恆為零。

**八個分量式**（[▶ 12:54](https://youtu.be/Lz3NhiUPcgg?t=774)–[▶ 16:30](https://youtu.be/Lz3NhiUPcgg?t=990)）：無自由源的四個 Maxwell 方程（編號要記下來，下個黑板講同軸電纜還要用）：

| 編號 | 來源 | 式子 |
|---|---|---|
| 1 | Gauss | $\partial_xE_x + \partial_yE_y = 0$ |
| 2 | 磁 Gauss | $\partial_xB_x + \partial_yB_y = 0$ |
| 3 | Faraday $x$ | $-ik_zE_y = i\omega B_x$ |
| 4 | Faraday $y$ | $ik_zE_x = i\omega B_y$ |
| 5 | Faraday $z$ | $\partial_xE_y - \partial_yE_x = 0$ |
| 6 | Ampère $x$ | $-ik_zB_y = -i\omega\epsilon\mu E_x$ |
| 7 | Ampère $y$ | $ik_zB_x = -i\omega\epsilon\mu E_y$ |
| 8 | Ampère $z$ | $\partial_xB_y - \partial_yB_x = 0$ |

**變成二維問題**（[▶ 16:30](https://youtu.be/Lz3NhiUPcgg?t=990)–[▶ 18:02](https://youtu.be/Lz3NhiUPcgg?t=1082)）：推導中 $e^{i\left(k_zz - \omega t\right)}$ 因子都消掉，只剩 $\vec{E}_T\left(x, y\right)$、$\vec{B}_T\left(x, y\right)$ 的各分量——數學上已是二維（橫截面）的問題。

**Step 1：$\vec{E}_T$ 是梯度**（[▶ 18:02](https://youtu.be/Lz3NhiUPcgg?t=1082)–[▶ 18:32](https://youtu.be/Lz3NhiUPcgg?t=1112)）：式 1 說二維向量場 $\vec{E}_T$ 的散度是零，式 5 說它的旋度是零。旋度為零 ⇒

$$
\vec{E}_T = -\nabla_T\phi\left(x, y\right)
$$

代回散度為零：

$$
\nabla_T^2\phi = \frac{\partial^2\phi}{\partial x^2} + \frac{\partial^2\phi}{\partial y^2} = 0
$$

**Step 2：Laplace 方程的極值**（[▶ 18:32](https://youtu.be/Lz3NhiUPcgg?t=1112)–[▶ 19:35](https://youtu.be/Lz3NhiUPcgg?t=1175)）：管你一維、二維、三維，Laplace 方程的解的極大值、極小值都一定出現在邊界上。中空波導管橫截面是單連通區域，邊界就是外面那一圈 $L$。

**Step 3：邊界上是常數**（[▶ 19:35](https://youtu.be/Lz3NhiUPcgg?t=1175)–[▶ 21:40](https://youtu.be/Lz3NhiUPcgg?t=1300)）：理想導體管壁 $\vec{E}_\parallel = 0$。$\vec{e}_\parallel$ 是平行邊界（切線方向）的單位向量：

$$
\vec{E}_T\cdot\vec{e}_\parallel = -\vec{e}_\parallel\cdot\nabla_T\phi = -\frac{\partial\phi}{\partial l} = 0\quad\text{在 } L \text{ 上}
$$

意思是沿邊界走，$\phi$ 的值恆定不動（負號沒作用）：$\phi$ 在邊界上是常數。

**Step 4：$\phi$ 是常數函數**（[▶ 21:40](https://youtu.be/Lz3NhiUPcgg?t=1300)–[▶ 23:43](https://youtu.be/Lz3NhiUPcgg?t=1423)）：極大值、極小值都在邊界上，而邊界上 $\phi$ 是同一個常數 ⇒ 極大值 = 極小值 ⇒ $\phi$ 只能是常數函數 ⇒ $\vec{E}_T = -\nabla_T\phi = 0$ 處處成立。本來 $E_z = 0$，所以電場整個恆為零。代回式 3、4（或 6、7），$\vec{B}_T = 0$；本來 $B_z = 0$，所以磁場也是零。通通是零——中空軸線型波導管內 TEM 模不存在。

**TE₀₀ 論證完成**（[▶ 23:43](https://youtu.be/Lz3NhiUPcgg?t=1423)–[▶ 24:46](https://youtu.be/Lz3NhiUPcgg?t=1486)）：第 127 集依 Griffiths Prob. 9.28 的提示，論證長方形橫截面的 TE₀₀ 模其實就是 TEM 模；現在用兩種方法證明 TEM 不存在，所以 TE₀₀ 也不存在，整個證明完成。

【課本補充】Griffiths §9.5.1（p. 427）用的就是這個直接證明：$\tilde{\vec{E}}_0$ 散度、旋度為零 ⇒ 是滿足 Laplace 方程之純量勢的梯度；邊界條件要求表面是等勢面，而 Laplace 方程沒有局部極值（§3.1.4），所以勢處處為常數。課本並指出：這只適用於完全中空的管子——若中間再放一條導體，它表面的電勢不必和外壁相同，就可能有非平凡的勢（§9.5.3）。

---

## 4. 思考問題；同軸電纜（直接證明版）

[▶ 24:46](https://youtu.be/Lz3NhiUPcgg?t=1486)

**思考問題一（重提）**（[▶ 24:46](https://youtu.be/Lz3NhiUPcgg?t=1486)–[▶ 25:51](https://youtu.be/Lz3NhiUPcgg?t=1551)）：管壁只能是良導體，沒有 $\vec{E}_\parallel = 0$ 這個邊界條件，證明在 Step 3 停下來走不下去。是否代表良導體管壁的中空波導管其實可以支持 TEM 模？

**思考問題二（更嚴重）**（[▶ 25:51](https://youtu.be/Lz3NhiUPcgg?t=1551)–[▶ 26:55](https://youtu.be/Lz3NhiUPcgg?t=1615)）：電磁學（一）用力強調過要非常重視 **Helmholtz 定理**——它是我們的靠山；但也強調過不可以盲目套用。證明到一半得出二維橫截面中 $\vec{E}_T$ 的散度、旋度都是零——可不可以直接套 Helmholtz 定理得出 $\vec{E}_T = 0$？仔細想。

> 以下**不是逐字稿內容**，是依 Helmholtz 定理的條件推論的提示：Helmholtz 定理要由散度、旋度唯一決定向量場，需要場在無窮遠處足夠快地趨於零（或在有界區域上另給邊界上的法向／切向分量）。橫截面是**有界**區域，光有「散度 = 旋度 = 0」不夠，必須再用邊界條件——正是 Step 3 的 $\vec{E}_\parallel = 0$。同軸電纜就是反例：散度、旋度都是零，$\vec{E}_T$ 卻不為零。

**同軸電纜**（[▶ 26:55](https://youtu.be/Lz3NhiUPcgg?t=1615)–[▶ 29:36](https://youtu.be/Lz3NhiUPcgg?t=1776)）：橫截面形狀暫時任意，中間一條纜線、外面是理想導體牆壁，傳播區域是二重連通區域，邊界有兩段：外圈與內圈。$\phi$ 在邊界上是常數——但可以**在外圈是一個常數、在內圈是另一個常數**，兩者不相等，一個是極大值、一個是極小值。所以 $\phi$ 在傳播區域中不是常數函數，$\vec{E}_T = -\nabla_T\phi \ne 0$，$\vec{B}_T$ 也可以不為零。懂得這個證明，一方面懂得為什麼中空波導管不能支持 TEM，另一方面懂得為什麼同軸電纜可以。

---

## 5. TEM 沒有色散、沒有截止頻率

[▶ 30:09](https://youtu.be/Lz3NhiUPcgg?t=1809)

**Step 1**（[▶ 30:09](https://youtu.be/Lz3NhiUPcgg?t=1809)–[▶ 31:09](https://youtu.be/Lz3NhiUPcgg?t=1869)）：拿式 3 和式 7 合在一起看。式 7：$B_x = -\frac{\omega\epsilon\mu}{k_z}E_y$；代入式 3：

$$
-k_zE_y = \omega B_x = -\frac{\omega^2\epsilon\mu}{k_z}E_y\quad\Rightarrow\quad k_z^2 = \omega^2\epsilon\mu\quad\left(E_y \ne 0\right)
$$

**Step 2**（[▶ 31:09](https://youtu.be/Lz3NhiUPcgg?t=1869)–[▶ 32:11](https://youtu.be/Lz3NhiUPcgg?t=1931)）：兩邊開根號取正根：

$$
\boxed{v_p = \frac{\omega}{k_z} = \frac{1}{\sqrt{\epsilon\mu}}}
$$

與 $\omega$ 無關，所以同軸電纜中的 TEM 行波**沒有色散**，和 TE、TM 模都不一樣。$\omega$ 越來越低，$k_z$ 仍然是實數，看不到任何截止頻率的跡象，所以也**沒有截止頻率**。TEM 一旦存在，蠻特殊的。

**思考問題三**（[▶ 32:11](https://youtu.be/Lz3NhiUPcgg?t=1931)–[▶ 32:42](https://youtu.be/Lz3NhiUPcgg?t=1962)）：推導要依賴 $E_y \ne 0$ 才能消去；如果 $E_y = 0$ 怎麼辦？「頭腦清醒的話這不是問題。」

> 以下**不是逐字稿內容**，是推論的提示：若 $E_y = 0$，則必有 $E_x \ne 0$（否則 $\vec{E}_T = 0$），改用式 4、6 合併：$B_y = \frac{k_z}{\omega}E_x$、$k_zB_y = \omega\epsilon\mu E_x$ ⇒ 同樣得 $k_z^2 = \omega^2\epsilon\mu$。

【課本補充】Griffiths Eq. 9.193（p. 431）：同軸傳輸線的 TEM 模 $k = \omega/c$（真空），以速度 $c$ 傳播、無色散；Eq. 9.194：$cB_y = E_x$、$cB_x = -E_y$，$\vec{E}$ 與 $\vec{B}$ 互相垂直。課本註腳 24（p. 427）提到 TEM 時 $k = \omega/c$ 使 Eq. 9.180 的分母為零而不定，必須回到 Eq. 9.179。

---

## 6. 同心圓同軸電纜：借用靜電、靜磁的解

[▶ 39:11](https://youtu.be/Lz3NhiUPcgg?t=2351)

要真的得到表達式，橫截面必須規則（任意形狀很難）：**兩個同心正圓**，內徑 $a$、外徑 $b$（[▶ 32:42](https://youtu.be/Lz3NhiUPcgg?t=1962)、[▶ 39:11](https://youtu.be/Lz3NhiUPcgg?t=2351)）。可傳播區域是二重連通的環形區域 $a < s < b$，沿 $z$ 仍考慮無窮長（[▶ 39:42](https://youtu.be/Lz3NhiUPcgg?t=2382)、[▶ 40:13](https://youtu.be/Lz3NhiUPcgg?t=2413)）。

**取巧：數學形式上的對比**（[▶ 40:43](https://youtu.be/Lz3NhiUPcgg?t=2443)–[▶ 42:52](https://youtu.be/Lz3NhiUPcgg?t=2572)）：拿電的式 1、5 和磁的式 2、8 來看。講者非常強調「在數學上」：現在的任務是解數學方程式，只要數學上正確就行，暫時不管物理。
- 單看這四式，$\vec{E}_T$ 與 $\vec{B}_T$ 在數學上斷開、沒有關聯。物理上時變場的 $\vec{E}$、$\vec{B}$ 怎麼會沒關聯？式 3、4、6、7 明明白白告訴我們有關聯——先暫時不看那四式。
- 在數學形式上，$\vec{E}_T$ 滿足的式 1、5 像**無源靜電方程**，$\vec{B}_T$ 滿足的式 2、8 像**無源靜磁方程**（二維）。

**電的部分**（[▶ 45:54](https://youtu.be/Lz3NhiUPcgg?t=2754)–[▶ 48:32](https://youtu.be/Lz3NhiUPcgg?t=2912)）：假想沿 $z$ 軸均勻擺放線電荷密度 $\lambda$ 的靜電荷，求這個區域中的靜電場——有高度圓柱對稱，很好解：

$$
\vec{E}_T = \frac{\lambda}{2\pi\epsilon s}\vec{e}_s,\qquad a < s < b,\quad s = \sqrt{x^2 + y^2}
$$

圓柱對稱所以沒有 $\phi$；沿 $z$ 平移不變。

**磁的部分**（[▶ 48:32](https://youtu.be/Lz3NhiUPcgg?t=2912)–[▶ 49:32](https://youtu.be/Lz3NhiUPcgg?t=2972)）：另一個靜磁問題：沿 $z$ 軸通強度 $I$ 的穩恆線電流，高度圓柱對稱，方向與 $I$ 依右手定則：

$$
\vec{B}_T = \frac{\mu I}{2\pi s}\vec{e}_\phi
$$

這就是同軸電纜 TEM 模電場、磁場的橫向部分——純粹做數學形式上的對應，發現它們分別等於具有高度圓柱對稱的一個靜電問題和一個靜磁問題（[▶ 49:32](https://youtu.be/Lz3NhiUPcgg?t=2972)–[▶ 50:40](https://youtu.be/Lz3NhiUPcgg?t=3040)）。

---

## 7. 完整解與驗證

[▶ 51:52](https://youtu.be/Lz3NhiUPcgg?t=3112)

**完整解**（[▶ 51:52](https://youtu.be/Lz3NhiUPcgg?t=3112)–[▶ 54:28](https://youtu.be/Lz3NhiUPcgg?t=3268)）：把 $e^{i\left(k_zz - \omega t\right)}$ 乘回去。「等一等，剛才的 $\lambda$、$I$ 怎麼還在？」那是從靜電、靜磁問題借用過來還沒擦乾淨的；物理上現在不是靜電靜磁問題。$\lambda$、$I$ 應該看成未知待解的常數（看起來應由初始條件決定），改寫成 $A$、$A'$，分母的 $2\pi\epsilon$、$\frac{\mu}{2\pi}$ 也可以吸收進去：

$$
\vec{E} = \frac{A}{s}e^{i\left(k_zz - \omega t\right)}\vec{e}_s,\qquad
\vec{B} = \frac{A'}{s}e^{i\left(k_zz - \omega t\right)}\vec{e}_\phi
$$

最後的物理場是整個取實部。

**$A$ 與 $A'$ 有沒有關係？**（[▶ 54:28](https://youtu.be/Lz3NhiUPcgg?t=3268)–[▶ 55:30](https://youtu.be/Lz3NhiUPcgg?t=3330)）：如果真的是靜電、靜磁問題，電與磁斷開，各是一個問題，$A$、$A'$ 可以不相關。但物理上是同軸電纜中 TEM 模的解，電場與磁場怎麼可能沒有關聯？關聯在暫時沒看的式 3、4、6、7——Faraday 定律和無源 Ampère 定律告訴你電與磁要有關聯，$A$ 與 $A'$ 的關係要從那邊得到。

> 以下**不是逐字稿內容**，是依式 4（$k_zE_x = \omega B_y$，推廣為 $k_zE_s = \omega B_\phi$）與 $k_z = \omega\sqrt{\epsilon\mu}$ 推論的：$A' = \sqrt{\epsilon\mu}\,A = A/v_p$。真空中即 Griffiths Eq. 9.196 的 $\vec{B}_0 = \frac{A}{cs}\vec{e}_\phi$。

**驗證 Maxwell 方程**（[▶ 56:03](https://youtu.be/Lz3NhiUPcgg?t=3363)–[▶ 57:07](https://youtu.be/Lz3NhiUPcgg?t=3427)）：養成好習慣——取巧的過程中萬一出差錯怎麼辦？取實部得到的物理場一定要滿足四個 Maxwell 方程，帶回去驗證。

**驗證邊界條件**（[▶ 57:07](https://youtu.be/Lz3NhiUPcgg?t=3427)–[▶ 59:11](https://youtu.be/Lz3NhiUPcgg?t=3551)）：同軸電纜的材質仍是理想導體，邊界條件要對：
- $\vec{E}_\parallel = 0$：$E_z \equiv 0$ 沒問題；$\vec{E}_T$ 沿**徑向**，垂直界面，沒有 $E_\phi$ 分量，平行界面的分量自動為零。
- $B_\perp = 0$：$\vec{B}$ 沿 $\phi$ 方向，在界面上處處平行界面；沒有徑向（垂直界面）分量。

兩條邊界條件都「很無聊地」以零等於零成立。還沒講完，時間超過，下課休息十分鐘。

【課本補充】Griffiths §9.5.3（pp. 431–432）：Eq. 9.195 正是二維無源靜電、靜磁方程，圓柱對稱解直接借用無限長線電荷與直線電流（Eq. 9.196），取實部得 Eq. 9.197：$\vec{E} = \frac{A\cos\left(kz - \omega t\right)}{s}\vec{e}_s$、$\vec{B} = \frac{A\cos\left(kz - \omega t\right)}{cs}\vec{e}_\phi$。Prob. 9.32 要求直接驗證 Eq. 9.197 滿足 Maxwell 方程與邊界條件，並求內導體上的電荷密度 $\lambda\left(z, t\right)$ 與電流 $I\left(z, t\right)$。

---

## 8. 一頁速查表

| 項目 | 公式 | 關鍵一步 |
|---|---|---|
| 反證法 | $\oint_L\vec{B}\cdot d\vec{r} = -i\omega\epsilon\mu\int_SE_z\,da \ne 0$ | 磁力線只能在單連通中空區閉合 |
| 直接證明 | $\vec{E}_T = -\nabla_T\phi$，$\nabla_T^2\phi = 0$ | 式 1、5：散度 = 旋度 = 0 |
| 邊界 | $\partial\phi/\partial l = 0$ 在 $L$ 上 | $\vec{E}_\parallel = 0$ |
| 結論 | $\phi$ = 常數 ⇒ $\vec{E} = \vec{B} = 0$ | Laplace 解極值在邊界 |
| TE₀₀ | = TEM ⇒ 不存在 | Prob. 9.28 |
| 同軸電纜 | 內、外邊界可為不同常數 | 二重連通 |
| 色散關係 | $k_z^2 = \omega^2\epsilon\mu$，$v_p = 1/\sqrt{\epsilon\mu}$ | 式 3、7 合併 |
| 性質 | 無色散、無截止頻率 | $v_p$ 與 $\omega$ 無關 |
| 同心圓解 | $\vec{E} = \frac{A}{s}\vec{e}_s$，$\vec{B} = \frac{A'}{s}\vec{e}_\phi$ | 借用線電荷、線電流 |
| $A$、$A'$ | 由式 3、4、6、7 關聯 | （推論）$A' = \sqrt{\epsilon\mu}A$ |
| 邊界條件 | 自動滿足（零等於零） | $\vec{E}$ 徑向、$\vec{B}$ 沿 $\phi$ |

---

## 9. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 同軸電纜 TEM 模的後續（$A$、$A'$ 的關係、功率等） | 第 135 集（同軸電纜和共振腔） |
| 共振腔 | 第 135 集起 |

---

## 附：本集一句話總結

> **中空波導管內 TEM 不存在：反證法用磁力線只能在單連通中空區閉合配合 Ampère–Maxwell 定律得 $E_z \ne 0$ 的矛盾，直接證明用 $\vec{E}_T = -\nabla_T\phi$、$\nabla_T^2\phi = 0$ 與理想導體邊界使 $\phi$ 為常數；同軸電纜的傳播區是二重連通的，內外邊界可以是不同常數，因此支持 TEM，且 $k_z = \omega\sqrt{\epsilon\mu}$ 無色散、無截止頻率；同心圓同軸電纜的場可借用線電荷與線電流的解：$\vec{E} \propto \frac{1}{s}\vec{e}_s$、$\vec{B} \propto \frac{1}{s}\vec{e}_\phi$，自動滿足邊界條件。**

---

## ⚠️ 待確認清單

（本集無待確認項。講者姓名見第 001 集。）

---

*筆記依據中興大學物理系「電磁學（三）」12-1 錄影逐字稿（whisper large-v3-turbo，59:32）與課本 Griffiths Introduction to Electrodynamics 4th Ed. §9.5 整理。*
