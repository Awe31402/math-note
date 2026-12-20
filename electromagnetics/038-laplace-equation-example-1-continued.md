---
course: 電磁學（一）（中興大學物理系）
episode: 38
lecture: 電磁學（一）13-2 求解Laplace方程之例題一(續)
date: 2020-12-07（YouTube 上傳日）
video: https://youtu.be/rqd8DevKibk
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §3.3.1 Example 3.3（pp. 131–135，Eqs. 3.24–3.38，Figs. 3.18–3.19）、§2.3.5 Eq. (2.34)（p. 89）（PDF pp. 150–154, 108）
---

# 第 38 集 · 電磁學（一）13-2：求解 Laplace 方程之例題一（續）——分離常數的正負、四個邊界條件、正交性求係數 [▶ 影片](https://youtu.be/rqd8DevKibk)

← 上一集：[037（求解 Laplace 方程之例題一）](037-laplace-equation-example-1.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[039（求解 Laplace 方程之例題二三）](039-laplace-equation-examples-2-3.md) →

> **課程**：電磁學（一）（Electromagnetism I），國立中興大學物理學系 — 第 38 集
> **講者**：中興大學物理系教授（姓名待確認，見第 001 集待確認清單）
> **來源**：YouTube 錄影逐字稿（52:34，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §3.3.1（SI 單位制）
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課堂討論】` 講者問、學生答
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：「自變數」→ 字变数、「可分離」→ 可分定、「Laplace 方程」→ L plus 方程／la plus方程／Lapart的方程／Lavras方程、「Poisson 方程」→ Posun方程、「取值」→ 取之／取局／曲级、「未知待解」→ 未知代解／为之代解／未知代谢、「正實數」→ 正式数／证实数、「雙曲函數」→ 双区函数、「$\sinh ky$、$\cosh ky$」→ singe of k1、cosh of k1、「$e^{\pm ky}$」→ exponential正负k1、「可線性疊加」→ 和线性叠加／克线性叠加、「金屬板」→ 金服板、「零函數」→ 零盘数、「$Y$ 的身上」→ 大Y的旋程、「解是」→ 解释／减、「乘上自己」→ 乘上达字、「兩次微分」→ 两次为分、「接地」→ 接停、「正號」→ 净号、「齊次線性」→ 其次线性、「無窮大」→ 无重大、「趨近」→ 区近、「那一項」→ 内向、「無關宏旨」→ 无关红指、「求解」→ 囚解、「連接條件」→ 连接桥间、「講」→ 涨、「勢能」→ 续能、「負梯度」→ 附体度／复提度、「連續」→ 连去、「靜電場」→ 静电厂、「靜電位」→ 静电式／静電是／静电室、「面電荷密度」→ 面电和密度、「物理數學」→ 物数、「三角函數」→ 三函数、「積化和差」→ 激化核差、「正交性」→ 证交性、「正整數」→ 正整处、「$\pi$」→ 块、「邊界條件」→ 编辑条件、「耳聽八方」那句是老師自己改口成「眼觀八方」。`39:21` 句尾–`41:46` 為擦黑板空檔的 whisper 靜音幻覺字幕（「謝謝觀看」「中文字幕提供」），正文略過。

> 這一集接續第 037 集的 **Griffiths Example 3.3**（兩塊接地半無限金屬板，左端絕緣帶給定 $V_0\left(y\right)$）。變數分離後，先論證**兩邊都只能等於同一個常數 $C$**；再一個一個試 $C < 0$、$C = 0$、$C > 0$——前兩種代入上下金屬板的邊界條件後只剩零函數，**第三個邊界條件無法滿足**，所以只能 $C = k^2 > 0$，得到 $Y \propto \sin\left(m\pi y/a\right)$。老師補上漏講的**第四個邊界條件**（$x \to \infty$ 時 $V \to 0$），用它丟掉暴漲的 $e^{kx}$。利用 Laplace 方程**齊次線性**，把所有 $m$ 的解疊加；最後用 $\sin$ 函數的**兩兩正交**，求出係數 $F_n = \frac{2}{a}\int_0^a V_0\left(y\right)\sin\left(n\pi y/a\right)dy$。中間插入兩個補充：**定解唯一**對求解的好處（可以猜、可以驗算），以及第二章漏講的**靜電位處處連續**。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 兩邊都只能是同一個常數](#1-兩邊都只能是同一個常數)
- [2. 判斷分離常數的正負](#2-判斷分離常數的正負)
  - [2.1 情況一：C 小於 0](#21-情況一c-小於-0)
  - [2.2 情況二：C 等於 0](#22-情況二c-等於-0)
  - [2.3 情況三：C 大於 0](#23-情況三c-大於-0)
- [3. 第四個邊界條件與 X 的部分](#3-第四個邊界條件與-x-的部分)
- [4. 線性疊加得一般解](#4-線性疊加得一般解)
- [5. 定解唯一對求解的好處](#5-定解唯一對求解的好處)
- [6. 補充：靜電位必須處處連續](#6-補充靜電位必須處處連續)
- [7. 第三個邊界條件：用正交性求係數](#7-第三個邊界條件用正交性求係數)
- [8. 例題一的求解流程回顧](#8-例題一的求解流程回顧)
- [9. 一頁速查表](#9-一頁速查表)
- [10. 與後續集數的連結](#10-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本（Griffiths 4th Ed.） |
|---|---|---|
| 兩邊等於同一常數 | [▶ 00:00](https://youtu.be/rqd8DevKibk?t=0) | Eqs. (3.24)–(3.25)（p. 132） |
| 判斷 $C$ 的正負 | [▶ 03:44](https://youtu.be/rqd8DevKibk?t=224) | Eq. (3.26)（p. 132） |
| 第四個邊界條件 | [▶ 20:01](https://youtu.be/rqd8DevKibk?t=1201) | Eqs. (3.27)–(3.29)（pp. 132–133） |
| 線性疊加 | [▶ 26:16](https://youtu.be/rqd8DevKibk?t=1576) | Eq. (3.30)（p. 133） |
| 定解唯一的好處 | [▶ 28:18](https://youtu.be/rqd8DevKibk?t=1698) | §3.1.5（p. 120） |
| 靜電位處處連續 | [▶ 32:19](https://youtu.be/rqd8DevKibk?t=1939) | Eq. (2.34)（p. 89） |
| 正交性求係數 | [▶ 36:39](https://youtu.be/rqd8DevKibk?t=2199) | Eqs. (3.31)–(3.34)（pp. 133–134） |

**問題回顧**（第 037 集 §3.2）：$\Omega = \left\{0 \le x < \infty,\ 0 \le y \le a\right\}$（$z$ 方向平移不變，已降為二維），

$$
\frac{\partial^2 V}{\partial x^2} + \frac{\partial^2 V}{\partial y^2} = 0,\qquad
\begin{cases}
\text{(1)}\ V\left(x, 0\right) = 0 \\
\text{(2)}\ V\left(x, a\right) = 0 \\
\text{(3)}\ V\left(0, y\right) = V_0\left(y\right)
\end{cases}
$$

代入 $V\left(x, y\right) = X\left(x\right)Y\left(y\right)$ 後得到 $\dfrac{1}{X}\dfrac{d^2 X}{dx^2} + \dfrac{1}{Y}\dfrac{d^2 Y}{dy^2} = 0$。

---

## 1. 兩邊都只能是同一個常數

[▶ 00:00](https://youtu.be/rqd8DevKibk?t=0)

故意把其中一項搬到等號右邊，出一個負號（[▶ 00:00](https://youtu.be/rqd8DevKibk?t=0)、[▶ 00:30](https://youtu.be/rqd8DevKibk?t=30)）：

$$
\frac{1}{X\left(x\right)}\frac{d^2 X}{dx^2} = -\frac{1}{Y\left(y\right)}\frac{d^2 Y}{dy^2}
$$

- 等號左邊只是 $x$ 的函數，右邊只是 $y$ 的函數（那個負號一點影響都沒有）。$x$ 和 $y$ 兩個自變數**分離**開了。
- 沒經驗、不知道可不可分離也沒關係：**嘗試錯誤**。做到這一步確認真的分開了，就是可分離（[▶ 01:02](https://youtu.be/rqd8DevKibk?t=62)）。
- 每一步都是數學等式等過來的，所以這個式子**等價於**原來的 Laplace 方程，在 $\Omega$ 的每一點都要成立（[▶ 01:33](https://youtu.be/rqd8DevKibk?t=93)、[▶ 02:06](https://youtu.be/rqd8DevKibk?t=126)）。

**論證**（[▶ 02:06](https://youtu.be/rqd8DevKibk?t=126)–[▶ 03:44](https://youtu.be/rqd8DevKibk?t=224)）：

- $x$ 和 $y$ 是**相互獨立**的自變數，各自可以在允許範圍內（$x \ge 0$，$0 \le y \le a$）任意取值，而且「這個任意還是相互獨立的任意」。
- 在這種情況下等式還要總是成立，唯一的可能：左邊作為 $x$ 的函數只能是**常數函數**，右邊作為 $y$ 的函數也只能是常數函數，而且**兩個常數相等**。

$$
\frac{1}{X}\frac{d^2 X}{dx^2} = C,\qquad -\frac{1}{Y}\frac{d^2 Y}{dy^2} = C
$$

$C$ 等於多少，還沒代邊界條件，暫時不知道。但可以先判斷它**大於、等於還是小於 0**（[▶ 03:44](https://youtu.be/rqd8DevKibk?t=224)）。

【課本補充】Griffiths Eqs. (3.24)–(3.25)（p. 132）寫成 $f\left(x\right) + g\left(y\right) = 0$ ⇒ $f = C_1$、$g = C_2$、$C_1 + C_2 = 0$，同樣的論證。

---

## 2. 判斷分離常數的正負

[▶ 04:15](https://youtu.be/rqd8DevKibk?t=255)

先看 $Y$ 的方程，把 $-Y$ 乘過去：

$$
\frac{d^2 Y}{dy^2} = -C\,Y
$$

很熟悉的常微分方程：未知函數對 $y$ 的兩次微分，等於一個常數乘上它自己（[▶ 04:46](https://youtu.be/rqd8DevKibk?t=286)）。

**先處理上下金屬板的邊界條件 (1)(2)**（[▶ 06:19](https://youtu.be/rqd8DevKibk?t=379)–[▶ 07:52](https://youtu.be/rqd8DevKibk?t=472)）：

$$
X\left(x\right)Y\left(0\right) = 0,\qquad X\left(x\right)Y\left(a\right) = 0\qquad \text{對任意 } x
$$

$x$ 是任意的，所以**等於 0 的任務落在 $Y$ 身上**：$Y\left(0\right) = Y\left(a\right) = 0$。

### 2.1 情況一：C 小於 0

[▶ 04:46](https://youtu.be/rqd8DevKibk?t=286)

$-C$ 是正實數，一定能寫成另一個正實數的平方：$-C = k^2$，$k > 0$。

$$
\frac{d^2 Y}{dy^2} = k^2 Y\ \Longrightarrow\ Y\left(y\right) = Ae^{ky} + Be^{-ky}
$$

- 解可以是 $e^{\pm ky}$，也可以是雙曲函數 $\sinh ky$、$\cosh ky$；用 $e^{\pm ky}$ 寫比較方便（[▶ 05:16](https://youtu.be/rqd8DevKibk?t=316)）。
- 這個常微分方程是線性的，兩個線性獨立解的線性疊加就是一般解，$A$、$B$ 是待定常數（[▶ 05:46](https://youtu.be/rqd8DevKibk?t=346)）。

**Step 1**：$Y\left(0\right) = 0$ ⇒ $A + B = 0$，$A = -B$（[▶ 07:52](https://youtu.be/rqd8DevKibk?t=472)）。

**Step 2**：$Y\left(a\right) = 0$ ⇒ $A\left(e^{ka} - e^{-ka}\right) = 0$。$ka > 0$，括號不為 0，所以 $A = B = 0$（[▶ 08:23](https://youtu.be/rqd8DevKibk?t=503)）。

**Step 3**：$Y$ 變成零函數，$V = XY$ 也是零函數。零函數**有可能**是正確的解，但**還有第三個邊界條件要滿足**（[▶ 08:56](https://youtu.be/rqd8DevKibk?t=536)）。$V_0\left(y\right)$ 一般不是零函數，滿足不了。

> 所以 $C$ **不可以是負的實數**（[▶ 09:26](https://youtu.be/rqd8DevKibk?t=566)）。

### 2.2 情況二：C 等於 0

[▶ 09:57](https://youtu.be/rqd8DevKibk?t=597)

$$
\frac{d^2 Y}{dy^2} = 0\ \Longrightarrow\ Y\left(y\right) = Ay + B
$$

- $Y\left(0\right) = 0$ ⇒ $B = 0$。（老師先說成「$A + B = 0$」，立刻更正：「不不對，第一個 $y = 0$ 代進去立刻變成 $B = 0$，抱歉。」）（[▶ 10:59](https://youtu.be/rqd8DevKibk?t=659)）
- $Y\left(a\right) = 0$ ⇒ $Aa = 0$ ⇒ $A = 0$。
- 又是零函數。還是老問題：第三個邊界條件給定的 $V_0\left(y\right)$ 不是零函數，「搞不好是 $\sin y$ 或者 $y^2$ 什麼的，隨便」，沒辦法接受（[▶ 11:29](https://youtu.be/rqd8DevKibk?t=689)）。

> $C$ 也**不可以是 0**。只剩正的。如果正的還不行，那就**無解**——「我們再次強調有可能無解，你的邊界條件亂給的話就會是無解」（[▶ 11:59](https://youtu.be/rqd8DevKibk?t=719)）。

### 2.3 情況三：C 大於 0

[▶ 12:29](https://youtu.be/rqd8DevKibk?t=749)

$C = k^2$，$k > 0$：

$$
\frac{d^2 Y}{dy^2} = -k^2 Y\ \Longrightarrow\ Y\left(y\right) = A\cos ky + B\sin ky
$$

> **兩種極端，一定要很熟悉**（[▶ 13:00](https://youtu.be/rqd8DevKibk?t=780)、[▶ 13:31](https://youtu.be/rqd8DevKibk?t=811)）：
> - $Y'' = +k^2 Y$：解是 $e^{\pm ky}$，**暴漲或衰減**，沒有振盪。
> - $Y'' = -k^2 Y$：解是 $\cos$、$\sin$，**振盪**，在 $\pm 1$ 之間，「既不會爆炸也不會衰減」。

**Step 1**：$Y\left(0\right) = 0$：$\cos 0 = 1$、$\sin 0 = 0$，得 $A = 0$（[▶ 14:33](https://youtu.be/rqd8DevKibk?t=873)、[▶ 15:04](https://youtu.be/rqd8DevKibk?t=904)）。

**Step 2**：$B$ 不可以再是 0，否則又是零函數（[▶ 15:04](https://youtu.be/rqd8DevKibk?t=904)、[▶ 15:34](https://youtu.be/rqd8DevKibk?t=934)）。

**Step 3**：$Y\left(a\right) = 0$ ⇒ $B\sin ka = 0$，$B \ne 0$ ⇒ $\sin ka = 0$ ⇒ $ka = m\pi$（[▶ 15:34](https://youtu.be/rqd8DevKibk?t=934)）。

**Step 4**：$m$ 本來可以是 $0, \pm 1, \pm 2, \dots$。但「有言在先」：寫 $C = k^2$ 時說好 $k > 0$，而 $a$（兩板間距）$> 0$，所以 $m$ 不可以是 0，也不可以是負的（[▶ 16:06](https://youtu.be/rqd8DevKibk?t=966)）：

$$
k = \frac{m\pi}{a},\qquad m = 1, 2, 3, \dots
$$

「這下子太好了」：代入上下金屬板的邊界條件後**沒有得到零函數**，$B$ 可以不是 0，滿足第三個邊界條件有希望（[▶ 16:36](https://youtu.be/rqd8DevKibk?t=996)、[▶ 17:06](https://youtu.be/rqd8DevKibk?t=1026)）。

> $C$ 不能小於 0、不能等於 0，**可以大於 0**。

---

## 3. 第四個邊界條件與 X 的部分

[▶ 18:26](https://youtu.be/rqd8DevKibk?t=1106)

$C = k^2$，所以 $X$ 的方程是 $\dfrac{d^2 X}{dx^2} = k^2 X$，解是暴漲或衰減（[▶ 18:58](https://youtu.be/rqd8DevKibk?t=1138)）：

$$
X\left(x\right) = De^{kx} + Fe^{-kx}
$$

（老師本想用 $C$、$D$，「等等等等，用 $D$ 跟 $F$，不要跟這個 $C$ 搞混」。）（[▶ 19:30](https://youtu.be/rqd8DevKibk?t=1170)）

**補上漏講的第四個邊界條件**（[▶ 20:01](https://youtu.be/rqd8DevKibk?t=1201)–[▶ 21:02](https://youtu.be/rqd8DevKibk?t=1262)）：$\Omega$ 在 $y$ 方向介於 0 到 $a$，在 $x$ 方向沿正 $x$ 軸一直走下去是**半無限**，在 $z$ 方向是全無限。所以應該還有：

$$
\text{(4)}\ V\left(x, y\right) \to 0\quad \text{當 } x \to +\infty
$$

「應該要多給這個邊界條件，剛才忘了講。」

**代入 (4)**（[▶ 21:36](https://youtu.be/rqd8DevKibk?t=1296)–[▶ 24:43](https://youtu.be/rqd8DevKibk?t=1483)）：

- $Y$ 前面的係數 $B$ 可以乘進去、被 $D$、$F$ 吸收（反正還沒解出來），所以不寫：$V = \left(De^{kx} + Fe^{-kx}\right)\sin ky$。
- 對任意 $0 < y < a$，$x \to +\infty$ 時 $V$ 要掉到 0。**掉到 0 的任務落在 $X$ 身上**（[▶ 23:42](https://youtu.be/rqd8DevKibk?t=1422)）。
- $k > 0$，$e^{kx}$ 會暴漲；$e^{-kx}$ 會指數型衰減到 0。所以 **$D = 0$**（[▶ 24:13](https://youtu.be/rqd8DevKibk?t=1453)）。
- $F$ 就不能是 0，否則又是零函數，第三個邊界條件滿足不了。

【口頭】老師把 $x$ 寫成別的字母又改正：「這個是 $x$，寫錯了都不講，是沒有專心聽嗎？」（[▶ 22:41](https://youtu.be/rqd8DevKibk?t=1361)）

所以對某一個正整數 $m$（[▶ 25:13](https://youtu.be/rqd8DevKibk?t=1513)、[▶ 25:44](https://youtu.be/rqd8DevKibk?t=1544)）：

$$
V\left(x, y\right) = F e^{-m\pi x/a}\sin\left(\frac{m\pi y}{a}\right)
$$

【課本補充】Griffiths Eqs. (3.26)–(3.29)（pp. 132–133）說「一般必須檢查所有可能」，但直接取 $C_1 = k^2 > 0$，事後才解釋理由（p. 133）：$X$ 若是振盪就無法在無窮遠趨近 0，$Y$ 若是指數就無法在 0 和 $a$ 都為 0。註腳 8 說明 $k < 0$ 只是常數重排，$k = 0$ 本例不需要（見 Prob. 3.54）。邊界條件也列了四條，(iv) 就是 $x \to \infty$ 時 $V \to 0$。

---

## 4. 線性疊加得一般解

[▶ 26:16](https://youtu.be/rqd8DevKibk?t=1576)

上面只是**某一個特定 $m$** 的解。Laplace 方程在數學上是**齊次線性**，解可線性疊加，所以一般解是所有可能 $m$（$1, 2, 3, \dots$）的解的疊加（[▶ 26:47](https://youtu.be/rqd8DevKibk?t=1607)、[▶ 27:17](https://youtu.be/rqd8DevKibk?t=1637)）：

$$
V\left(x, y\right) = \sum_{m=1}^{\infty}F_m\,e^{-m\pi x/a}\sin\left(\frac{m\pi y}{a}\right)
$$

係數右下角寫 $m$，表示是第 $m$ 項的係數（[▶ 27:47](https://youtu.be/rqd8DevKibk?t=1667)）。

【課堂討論】老師把係數寫成 $D_m$，學生指出應該是 $F$（前面 $D = 0$ 了）。老師：「哦不不對對對，好好好很好，有專心聽講。不過這個無關宏旨，你知道為什麼嗎？因為我可以說我在這一步把那個 $F$ 重新命名為我的 $D$ 了。」（[▶ 28:18](https://youtu.be/rqd8DevKibk?t=1698)）本筆記統一用 $F_m$。

**代邊界條件的順序**（[▶ 28:48](https://youtu.be/rqd8DevKibk?t=1728)、[▶ 29:18](https://youtu.be/rqd8DevKibk?t=1758)）：一共四個邊界條件，最先代 (1)(2)，然後 (4)，最後才是 (3)。「我怎麼知道要按照這個順序？那就是經驗，你要有經驗。」

---

## 5. 定解唯一對求解的好處

[▶ 29:18](https://youtu.be/rqd8DevKibk?t=1758)

「定解唯一存在，大家有沒有回去想過，到底對我們求解問題有什麼好處？」（第 035 集）

1. **驗算**（[▶ 29:48](https://youtu.be/rqd8DevKibk?t=1788)、[▶ 30:18](https://youtu.be/rqd8DevKibk?t=1818)）：求解過程中有什麼疑問，解出來後代回去，檢驗是否滿足方程和所有邊界條件。如果是，它就是定解；唯一存在的性質可以解除疑惑。
2. **可以猜**（[▶ 30:48](https://youtu.be/rqd8DevKibk?t=1848)、[▶ 31:18](https://youtu.be/rqd8DevKibk?t=1878)）：Laplace 方程也好、Poisson 方程也好，任意微分方程也好，只要定解唯一存在，**猜對了就是它**。情況比較簡單時可以猜，省掉很多求解的過程。

【口頭】「但是抱歉，這個例題沒辦法猜，我認為你猜不到，因為第三個邊界條件的 $V_0\left(y\right)$ 到底是什麼樣的函數，我還沒有給你。」（[▶ 31:49](https://youtu.be/rqd8DevKibk?t=1909)）

---

## 6. 補充：靜電位必須處處連續

[▶ 32:19](https://youtu.be/rqd8DevKibk?t=1939)

老師在第二章講**界面上的連接條件**（第 028 集）時，「有一個連接條件應該要講，我又漏講，趕快補充」（[▶ 32:19](https://youtu.be/rqd8DevKibk?t=1939)、[▶ 32:52](https://youtu.be/rqd8DevKibk?t=1972)）：

> 靜電位 $V\left(\vec{r}\right)$、靜電勢能 $U\left(\vec{r}\right)$，乃至於任意保守力所對應的勢能函數 $U\left(\vec{r}\right)$，本身**必須是處處連續的函數**（[▶ 33:31](https://youtu.be/rqd8DevKibk?t=2011)、[▶ 34:01](https://youtu.be/rqd8DevKibk?t=2041)）。
> （靜電位和靜電勢能只差一個電荷的比值。）

**為什麼？因為物理量不會發散**（[▶ 34:01](https://youtu.be/rqd8DevKibk?t=2041)–[▶ 35:06](https://youtu.be/rqd8DevKibk?t=2106)）：

- 靜電場是靜電位的負梯度；保守力是對應勢能函數的負梯度。
- 靜電場是物理量，強度不會發散；保守力可以用彈簧秤測量，強度也不會發散。
- 萬一勢能函數在某些點不連續，在那些點取負梯度，得到的向量場強度可能發散。所以勢能函數本身必須處處連續。

**放回第 028 集的脈絡**（[▶ 35:38](https://youtu.be/rqd8DevKibk?t=2138)、[▶ 36:09](https://youtu.be/rqd8DevKibk?t=2169)）：先講靜電場在界面上的連接條件——垂直分量一般可能不連續（界面上有面電荷密度時），平行分量必定連續；再用 $\vec{E} = -\nabla V$ 改用靜電位來寫。那裡應該要補充：**靜電位本身必須處處連續**。「那邊我忘了講，很不好意思。」

【課本補充】Griffiths §2.3.5 Eq. (2.34)（p. 89）："The potential, meanwhile, is continuous across any boundary"，理由是 $V_{\text{above}} - V_{\text{below}} = -\int_a^b\vec{E}\cdot d\vec{l}$，路徑長度趨近 0 時積分趨近 0。

---

## 7. 第三個邊界條件：用正交性求係數

[▶ 36:39](https://youtu.be/rqd8DevKibk?t=2199)

**Step 1：代入 (3)**：$x = 0$，$e^{0} = 1$（[▶ 36:39](https://youtu.be/rqd8DevKibk?t=2199)）：

$$
\sum_{m=1}^{\infty}F_m\sin\left(\frac{m\pi y}{a}\right) = V_0\left(y\right)
$$

$V_0$ 給定已知，$F_1, F_2, F_3, \dots$ 未知待解。能把它們全部解出來，就得到定解——應該是唯一存在的定解（[▶ 37:10](https://youtu.be/rqd8DevKibk?t=2230)）。

**Step 2：正交性**（[▶ 37:42](https://youtu.be/rqd8DevKibk?t=2262)）：利用這一組 $\sin\left(m\pi y/a\right)$（$m = 1, 2, 3, \dots$）**兩兩相互正交**的性質。「我不確定你們現在物數課有沒有講到，有可能是在物數二才會講到。」

$$
\int_0^a\sin\left(\frac{m\pi y}{a}\right)\sin\left(\frac{n\pi y}{a}\right)dy = 0,\qquad m \ne n,\ m, n \text{ 為正整數}
$$

證明很簡單，用三角函數積化和差（[▶ 42:16](https://youtu.be/rqd8DevKibk?t=2536)–[▶ 43:20](https://youtu.be/rqd8DevKibk?t=2600)）：

$$
\sin\alpha\sin\beta = \frac{1}{2}\left[\cos\left(\alpha - \beta\right) - \cos\left(\alpha + \beta\right)\right]
$$

$\frac{1}{2}$ 拿出來，兩個積分 $\int_0^a\cos\left(\frac{\left(m \mp n\right)\pi y}{a}\right)dy$ 各自等於 0（$m \mp n$ 是非零整數，積分出 $\sin$ 在 $0$ 和 $\left(m \mp n\right)\pi$ 都是 0），相減還是 0。

**Step 3：乘上 $\sin\left(n\pi y/a\right)$，從 0 積到 $a$**（[▶ 43:52](https://youtu.be/rqd8DevKibk?t=2632)–[▶ 45:25](https://youtu.be/rqd8DevKibk?t=2725)）：

$$
\int_0^a V_0\left(y\right)\sin\left(\frac{n\pi y}{a}\right)dy = \sum_{m=1}^{\infty}F_m\int_0^a\sin\left(\frac{m\pi y}{a}\right)\sin\left(\frac{n\pi y}{a}\right)dy
$$

- $n$ 是**我選定**的某個正整數，隨便選。
- 左邊 $V_0$ 給定已知，積分原則上可以做，「做出來等於多少，我知道」（[▶ 44:22](https://youtu.be/rqd8DevKibk?t=2662)）。
- 右邊：**在一定的條件之下**，求和與積分的順序可以交換。這裡有比較複雜的數學問題，還沒學到物理數學二，先跳過（[▶ 44:54](https://youtu.be/rqd8DevKibk?t=2694)）。$F_m$ 不是 $y$ 的函數，拿到積分外。

**Step 4：只剩 $m = n$ 一項**（[▶ 45:58](https://youtu.be/rqd8DevKibk?t=2758)–[▶ 47:04](https://youtu.be/rqd8DevKibk?t=2824)）：例如選 $n = 3$，求和裡 $m$ 可以是 1, 2, 3, 4, …，但因為正交性，$m \ne 3$ 的積分通通是 0，只有 $m = 3$ 那一項存活。一般地，只剩 $m = n$：

$$
F_n\int_0^a\sin^2\left(\frac{n\pi y}{a}\right)dy = F_n\int_0^a\frac{1}{2}\left[1 - \cos\left(\frac{2n\pi y}{a}\right)\right]dy = \frac{a}{2}F_n
$$

用半角公式，第一項積出 $\frac{a}{2}$，第二項積分是 0（「大家回去做」）（[▶ 47:34](https://youtu.be/rqd8DevKibk?t=2854)）。

**Step 5：係數**（[▶ 48:06](https://youtu.be/rqd8DevKibk?t=2886)）：

$$
F_n = \frac{2}{a}\int_0^a V_0\left(y\right)\sin\left(\frac{n\pi y}{a}\right)dy
$$

$V_0\left(y\right)$ 給定已知，這是定積分，積出來是一個數字。

> **例題一的定解**（[▶ 48:55](https://youtu.be/rqd8DevKibk?t=2935)、[▶ 49:28](https://youtu.be/rqd8DevKibk?t=2968)）
> $$
> V\left(x, y\right) = \sum_{m=1}^{\infty}F_m\,e^{-m\pi x/a}\sin\left(\frac{m\pi y}{a}\right),\qquad F_m = \frac{2}{a}\int_0^a V_0\left(y\right)\sin\left(\frac{m\pi y}{a}\right)dy
> $$
> 既滿足 Laplace 方程，又滿足四個邊界條件（「對不起不是三個，是四個」，[▶ 38:47](https://youtu.be/rqd8DevKibk?t=2327)）——應該是唯一存在的定解。

**養成好習慣**：得到定解後**代回去驗證**：是否滿足 Laplace 方程，是否滿足第一、二、三、四個邊界條件（[▶ 49:28](https://youtu.be/rqd8DevKibk?t=2968)）。

【課本補充】Griffiths Eqs. (3.31)–(3.34)（pp. 133–134）把這個方法叫 **Fourier's trick**，並指出 Eq. (3.31) 的級數就是 Fourier 正弦級數，Dirichlet 定理保證幾乎任何 $V_0\left(y\right)$ 都能這樣展開。課本接著算 $V_0\left(y\right) = V_0$（常數）的特例：$C_n = 4V_0/\left(n\pi\right)$（$n$ 奇數），偶數項為 0（Eqs. (3.35)–(3.36)），Fig. 3.18 畫出前幾項加起來逼近常數的情形，Fig. 3.19 畫出電位圖；還有閉合形式 Eq. (3.37)。最後 Eq. (3.38) 一般化為**完備性**（completeness）與**正交性**（orthogonality）兩個性質。

---

## 8. 例題一的求解流程回顧

[▶ 49:59](https://youtu.be/rqd8DevKibk?t=2999)

1. **先不要急著埋頭苦幹**，「先眼觀六路、耳聽八方——等等，那個耳朵實在是不需要用到，就是眼觀八方」（[▶ 49:59](https://youtu.be/rqd8DevKibk?t=2999)）。看清楚問題有沒有**對稱性**。
2. 有對稱性就趕快利用它簡化問題：例題一沿 $z$ 方向平移不變，數學上從三維降為二維，少掉一個變數，輕鬆很多（[▶ 50:30](https://youtu.be/rqd8DevKibk?t=3030)）。
3. 用**分離變數法**。不知道變數可不可分離，就**嘗試錯誤**；「不要害怕，因為有定解唯一性定理在背後保護我」（[▶ 51:00](https://youtu.be/rqd8DevKibk?t=3060)）。
4. 得到分離形式後，**先代簡單的邊界條件**；再利用 Laplace 方程**齊次線性**、解可線性疊加，得到比較一般的解（[▶ 51:31](https://youtu.be/rqd8DevKibk?t=3091)）。
5. 最後對付**最難對付的那個邊界條件**，求出定解（[▶ 52:01](https://youtu.be/rqd8DevKibk?t=3121)）。
6. **代回去驗證**：是否滿足 Laplace 方程和所有邊界條件。

---

## 9. 一頁速查表

| 步驟 | 結果 | 關鍵一步 |
|---|---|---|
| 分離 | $\dfrac{X''}{X} = -\dfrac{Y''}{Y} = C$ | $x$、$y$ 相互獨立任意取值 → 兩邊只能是同一常數 |
| $C < 0$ | $Y = Ae^{ky} + Be^{-ky}$ → $A = B = 0$ | 零函數滿足不了邊界條件 (3) |
| $C = 0$ | $Y = Ay + B$ → $A = B = 0$ | 同上 |
| $C = k^2 > 0$ | $Y = B\sin ky$，$k = m\pi/a$，$m = 1, 2, \dots$ | $Y\left(0\right) = 0$ ⇒ $A = 0$；$Y\left(a\right) = 0$ ⇒ $\sin ka = 0$；$k > 0$ ⇒ $m > 0$ |
| 邊界條件 (4) | $X = Fe^{-kx}$ | $e^{kx}$ 暴漲 ⇒ $D = 0$ |
| 疊加 | $V = \sum F_m e^{-m\pi x/a}\sin\left(m\pi y/a\right)$ | 齊次線性 |
| 正交性 | $\int_0^a\sin\frac{m\pi y}{a}\sin\frac{n\pi y}{a}dy = \frac{a}{2}\delta_{mn}$ | 積化和差；半角公式 |
| 係數 | $F_n = \frac{2}{a}\int_0^a V_0\left(y\right)\sin\left(n\pi y/a\right)dy$ | 乘 $\sin\left(n\pi y/a\right)$ 積分，只剩 $m = n$ |

| 觀念 | 內容 |
|---|---|
| $Y'' = +k^2 Y$ vs $Y'' = -k^2 Y$ | 暴漲／衰減 vs 振盪 |
| 定解唯一的好處 | 可驗算、可以猜（猜對了就是它） |
| 勢能函數處處連續 | 否則負梯度（物理量）在不連續點發散 |

---

## 10. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 分離常數判正負、正交性求係數 | 第 039 集（13-3 求解 Laplace 方程之例題二三） |
| 完備性、Fourier 級數 | 物理數學二；之後的球座標 Legendre 多項式展開 |

---

## 附：本集一句話總結

> **變數分離後兩邊只能等於同一常數 $C$；試 $C < 0$、$= 0$ 都只得到零函數、滿足不了左端的邊界條件，所以 $C = k^2 > 0$、$k = m\pi/a$；用 $x \to \infty$ 時 $V \to 0$ 丟掉暴漲項、線性疊加所有 $m$，最後靠 $\sin$ 的兩兩正交求出係數 $F_n = \frac{2}{a}\int_0^a V_0\sin\left(n\pi y/a\right)dy$。**

---

## ⚠️ 待確認清單

（本集無待確認項。）

---

*筆記依據中興大學物理系「電磁學（一）」13-2 錄影逐字稿（whisper large-v3-turbo，52:34）與課本 Griffiths Introduction to Electrodynamics 4th Ed. §3.3.1 Example 3.3、§2.3.5 整理。*
