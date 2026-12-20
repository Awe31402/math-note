---
course: 電磁學（一）（中興大學物理系）
episode: 40
lecture: 電磁學（一）14-1 例題三與球座標系中的變數分離
date: 2020-12-14（YouTube 上傳日）
video: https://youtu.be/6vRaHqaKRV4
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §3.3.1 Example 3.5（pp. 138–140，Eqs. 3.45–3.52）、Problems 3.15–3.16（pp. 140–141）、§3.3.2（pp. 141–142，Eqs. 3.53–3.57）（PDF pp. 157–161）
---

# 第 40 集 · 電磁學（一）14-1：例題三（半無限長矩形金屬管）解完、球座標系中 Laplace 方程的兩步變數分離 [▶ 影片](https://youtu.be/6vRaHqaKRV4)

← 上一集：[039（求解 Laplace 方程之例題二三）](039-laplace-equation-examples-2-3.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[041（勒讓得多項式）](041-legendre-polynomials.md) →

> **課程**：電磁學（一）（Electromagnetism I），國立中興大學物理學系 — 第 40 集
> **講者**：中興大學物理系教授（姓名待確認，見第 001 集待確認清單）
> **來源**：YouTube 錄影逐字稿（56:37，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §3.3.1–3.3.2（SI 單位制）
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課堂討論】` 講者問、學生答
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：「例題三」→ 立體三、「例題一、二」→ 立體一、立體二、「靜電位」→ 静电式、「$z$」→ G／D、「分離常數」→ 位居的常数／位置常数、「解是」→ 解释、「零函數」→ 0反數、「有言在先」→ 有延在先、「正整數」→ 正总数／正乘数／正等数／正整处、「正實數」→ 正时数／正式数／正书数、「$y$ 方向」→ 乖方向、「$e^{\pm}$」→ extonential正負、「趨近」→ 区近、「負無窮大」→ 更无穷大（應為正無窮大）、「長得是」→ 仗的是、「齊次線性」→ 其次线性、「線性疊加」→ 线型叠加、「待求」→ 代求、「正交」→ 正招／正教／证交、「一票係數」→ 一票词、「取值」→ 曲直、「被積函數」→ 背积的函数／贝基的函数、「四個 sin」→ 四个三、「積化和差公式」→ 激化核差的共识／计划核查的公式、「半角公式」→ 半找公式／小故事、「Kronecker delta」→ Chronica Δ／Chronic delta、「無窮大」→ 任务穷大、「$B_{11}$」→ D E E／BEE、「定解」→ 定点／定件／境界／证解、「$\pi$」→ 盘／拍、「面電荷密度」→ 面电和密度、「球座標系」→ 求作标系／求做标系、「漲的樣子」→ 涨的样子、「括弧」→ 花瓜糊、「$\theta$、$\phi$」→ theta跟 phi／θ跟P、「相乘」→ 相成、「偏微」→ 片尾／偏围、「常微」→ 纯维／全微、「$\Phi$」→ 大P／大C／大V、「$r$」→ 小二／小2、「那一項」→ 内向、「搬到」→ 斑道、「互不相干」→ 互不相担、「改寫」→ 剖寫、「純值」→ 许值、「變數」→ 变速、「Laplace 方程」→ Laplace function、「$C_1$」→ ce／CE。`16:04`、`16:45`、`20:41`、`21:11` 句首、`26:18` 句尾–`27:42`、`30:34`、`32:04` 句尾–`34:17`、`38:04`、`42:45`、`43:15` 為擦黑板空檔的 whisper 靜音幻覺字幕（亂碼、「中文字幕志願者」「請不吝點贊」等），正文略過。

> 這一集先把第 039 集的**例題三**（Griffiths Example 3.5，$x$ 半無限、$y$、$z$ 有界的矩形金屬管）解完：$Y$、$Z$ 方向各自排除 $C \ge 0$（或 $C \le 0$）得到 $\sin$，$X$ 方向的分離常數**不自由**，由約束決定為 $\pi^2\left(m^2/a^2 + n^2/b^2\right)$，再用 $x\to\infty$ 丟掉暴漲項；兩個指標 $m$、$n$ 雙重線性疊加後，用 $y$、$z$ 兩組 $\sin$ 各自的正交性（寫成 Kronecker delta）求出 $B_{mn} = \frac{4}{ab}\iint V_0\sin\sin\,dy\,dz$。留一個習題（例題一兩塊金屬板上的面電荷密度）並推薦課本 Problems 3.15、3.16。下半節為例題四到七做準備：**在球座標系中嘗試錯誤**，代入 $V = R\left(r\right)\Theta\left(\theta\right)\Phi\left(\phi\right)$，先「清理」掉不乾淨的地方，**第一步**把 $\phi$ 分出去（常數 $C_3$），**第二步**再把 $r$ 和 $\theta$ 分開（常數 $C_1$）——球座標中 Laplace 方程仍然變數可分離。兩個常數的正負留到下一集。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 例題三：Y、Z 方向](#1-例題三yz-方向)
- [2. 例題三：X 方向與第五個邊界條件](#2-例題三x-方向與第五個邊界條件)
- [3. 雙重線性疊加](#3-雙重線性疊加)
- [4. 第六個邊界條件：兩組正交性求係數](#4-第六個邊界條件兩組正交性求係數)
- [5. 習題與課本推薦習題](#5-習題與課本推薦習題)
- [6. 球座標系中的變數分離](#6-球座標系中的變數分離)
  - [6.1 代入猜解形式](#61-代入猜解形式)
  - [6.2 第一步分離：把 φ 分出去](#62-第一步分離把-φ-分出去)
  - [6.3 第二步分離：把 r 和 θ 分開](#63-第二步分離把-r-和-θ-分開)
- [7. 一頁速查表](#7-一頁速查表)
- [8. 與後續集數的連結](#8-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本（Griffiths 4th Ed.） |
|---|---|---|
| 例題三複習；$Y$、$Z$ 方向 | [▶ 00:00](https://youtu.be/6vRaHqaKRV4?t=0) | Ex. 3.5 Eqs. (3.45)–(3.46)（p. 139） |
| $X$ 方向、第五個邊界條件 | [▶ 07:11](https://youtu.be/6vRaHqaKRV4?t=431) | Eq. (3.47)（p. 139） |
| 雙重線性疊加 | [▶ 09:21](https://youtu.be/6vRaHqaKRV4?t=561) | Eq. (3.48)（p. 139） |
| 兩組正交性求係數 | [▶ 11:56](https://youtu.be/6vRaHqaKRV4?t=716) | Eqs. (3.49)–(3.50)（pp. 139–140） |
| 習題、推薦 Problems 3.15–3.16 | [▶ 31:04](https://youtu.be/6vRaHqaKRV4?t=1864) | pp. 140–141 |
| 球座標系中的變數分離 | [▶ 34:47](https://youtu.be/6vRaHqaKRV4?t=2087) | §3.3.2 Eqs. (3.53)–(3.57)（pp. 141–142） |

**例題三回顧**（第 039 集 §2）：$\Omega = \left\{0 \le x < \infty,\ 0 \le y \le a,\ 0 \le z \le b\right\}$，「真真正正的三維問題，在數學上也是」（[▶ 00:00](https://youtu.be/6vRaHqaKRV4?t=0)）。六個邊界條件：

$$
\begin{cases}
\text{(1)(2)}\ V\left(x, 0, z\right) = V\left(x, a, z\right) = 0 & \text{（上、下面）} \\
\text{(3)(4)}\ V\left(x, y, 0\right) = V\left(x, y, b\right) = 0 & \text{（前、後面）} \\
\text{(5)}\ V \to 0\ \text{當}\ x \to +\infty \\
\text{(6)}\ V\left(0, y, z\right) = V_0\left(y, z\right)
\end{cases}
$$

代入 $V = X\left(x\right)Y\left(y\right)Z\left(z\right)$ 後，上次得到（[▶ 01:03](https://youtu.be/6vRaHqaKRV4?t=63)）：

$$
\frac{d^2 X}{dx^2} = C_1 X,\qquad \frac{d^2 Y}{dy^2} = C_2 Y,\qquad \frac{d^2 Z}{dz^2} = -C_3 Z,\qquad C_1 + C_2 = C_3
$$

當初先得到 $C_3 - C_1$，再把它重新命名為 $C_2$，所以有這個條件（[▶ 01:34](https://youtu.be/6vRaHqaKRV4?t=94)）。

---

## 1. 例題三：Y、Z 方向

[▶ 01:34](https://youtu.be/6vRaHqaKRV4?t=94)

「後見之明我知道，先對付這兩個會比較簡單。」

### Y 方向

**Step 1：$C_2 > 0$ 不行**（[▶ 02:04](https://youtu.be/6vRaHqaKRV4?t=124)–[▶ 03:38](https://youtu.be/6vRaHqaKRV4?t=218)）：等號右邊沒有負號，解是 $e^{\pm}$，一個暴漲一個衰減。

- 邊界條件 (1)(2)：$V$ 在 $y = 0$、$y = a$ 要等於 0，$x$、$z$ 任意，所以**等於 0 的任務落在 $Y$ 身上**：$Y\left(0\right) = Y\left(a\right) = 0$。
- 跟例題一一模一樣（第 038 集 §2.1）：兩個係數通通等於 0，$Y$ 是零函數，$V$ 也是零函數，**第六個邊界條件**（$V_0$ 給定是非零函數）滿足不了。

**Step 2：$C_2 = 0$ 也不行**（[▶ 03:38](https://youtu.be/6vRaHqaKRV4?t=218)、[▶ 04:08](https://youtu.be/6vRaHqaKRV4?t=248)）：同理，代入兩個邊界條件一樣得到零函數。「這個地方我們講快一點，因為例題一的部分我們都已經看到。」

**Step 3：$C_2 < 0$**（[▶ 04:08](https://youtu.be/6vRaHqaKRV4?t=248)–[▶ 05:39](https://youtu.be/6vRaHqaKRV4?t=339)）：把負號拉出來，$C_2 = -k_2^2$，$k_2 > 0$。

$$
Y\left(y\right) = A\cos k_2 y + B\sin k_2 y
$$

- $Y\left(0\right) = 0$ ⇒ $A = 0$；$B$ 再等於 0 又是零函數，所以 $B \ne 0$。
- $Y\left(a\right) = 0$ ⇒ $\sin k_2 a = 0$ ⇒ $k_2 a = m\pi$。（老師板書把 $a$ 寫成 $y$，立刻改正。）
- 有言在先 $k_2 > 0$，所以 $m$ 只能是正整數：

$$
k_2 = \frac{m\pi}{a},\qquad m = 1, 2, 3, \dots
$$

### Z 方向

[▶ 05:39](https://youtu.be/6vRaHqaKRV4?t=339)

$Z$ 的方程已經有一個**顯性的負號**拉出來，所以 $C_3$ 不可以小於 0、不可以等於 0，只能 $C_3 = k_3^2 > 0$，$k_3 > 0$（[▶ 06:10](https://youtu.be/6vRaHqaKRV4?t=370)）。跟 $Y$ 方向一樣：

$$
Z\left(z\right) \propto \sin k_3 z,\qquad k_3 b = n\pi,\qquad k_3 = \frac{n\pi}{b},\qquad n = 1, 2, 3, \dots
$$

（「這個 $B$ 不是左邊那個 $B$」——各方向的係數各自重新來過。）（[▶ 06:10](https://youtu.be/6vRaHqaKRV4?t=370)、[▶ 06:41](https://youtu.be/6vRaHqaKRV4?t=401)）

---

## 2. 例題三：X 方向與第五個邊界條件

[▶ 07:11](https://youtu.be/6vRaHqaKRV4?t=431)

$Y$、$Z$ 方向解出來，$C_2$、$C_3$ 也跟著解出來了。**$C_1$ 不自由**，它等於 $C_3 - C_2$：

$$
C_1 = C_3 - C_2 = k_3^2 + k_2^2 = \pi^2\left(\frac{m^2}{a^2} + \frac{n^2}{b^2}\right) > 0
$$

$X$ 滿足的方程右邊是正實數、沒有負號，解是暴漲或衰減（[▶ 07:43](https://youtu.be/6vRaHqaKRV4?t=463)）：

$$
X\left(x\right) = Ae^{\kappa_{mn}x} + Be^{-\kappa_{mn}x},\qquad \kappa_{mn} \equiv \pi\sqrt{\frac{m^2}{a^2} + \frac{n^2}{b^2}}
$$

（$\kappa_{mn}$ 是本筆記為了簡寫取的名字，老師直接寫整個根號。）

**第五個邊界條件**（[▶ 07:43](https://youtu.be/6vRaHqaKRV4?t=463)–[▶ 08:45](https://youtu.be/6vRaHqaKRV4?t=525)）：$x \to +\infty$ 時 $V \to 0$，$y$、$z$ 任意，所以掉到 0 的任務落在 $X$ 身上。正實數開根號還是正實數，$e^{-\kappa x}$ 衰減到 0 很好；$e^{+\kappa x}$ 暴漲不可以存在，**$A = 0$**。

至此 $X$、$Y$、$Z$ 都解出來，各自滿足第一到第五個邊界條件（[▶ 09:21](https://youtu.be/6vRaHqaKRV4?t=561)）。

---

## 3. 雙重線性疊加

[▶ 09:21](https://youtu.be/6vRaHqaKRV4?t=561)

$X$、$Y$、$Z$ 各自有一個待定係數，三個乘在一起重新命名為 $B$：

$$
V_{mn}\left(x, y, z\right) = B\,e^{-\kappa_{mn}x}\sin\left(\frac{m\pi y}{a}\right)\sin\left(\frac{n\pi z}{b}\right)
$$

- 這只是**某一組特定的 $m$、$n$** 的解，還不是最一般的解。「如果你手勤快一點，應該在 $V$ 的右下角標記 $m$、$n$，提醒你自己。」（[▶ 09:51](https://youtu.be/6vRaHqaKRV4?t=591)、[▶ 10:23](https://youtu.be/6vRaHqaKRV4?t=623)）
- Laplace 方程是**齊次線性**，解可線性疊加，一般解是所有 $m$、所有 $n$ 的疊加（[▶ 10:53](https://youtu.be/6vRaHqaKRV4?t=653)）：

$$
V\left(x, y, z\right) = \sum_{m=1}^{\infty}\sum_{n=1}^{\infty}B_{mn}\,e^{-\kappa_{mn}x}\sin\left(\frac{m\pi y}{a}\right)\sin\left(\frac{n\pi z}{b}\right)
$$

【口頭】「大家如果好奇的話，可以假裝自己忘掉要做這件事，誤把 $V_{mn}$ 當成你的 $V$，再去看第六個邊界條件：滿足不了。所以必須要得到一般解。」（[▶ 11:24](https://youtu.be/6vRaHqaKRV4?t=684)）

---

## 4. 第六個邊界條件：兩組正交性求係數

[▶ 11:56](https://youtu.be/6vRaHqaKRV4?t=716)

**Step 1：代入 (6)**：$x = 0$，$e^{0} = 1$，「乘上 1 等於沒有乘」：

$$
V_0\left(y, z\right) = \sum_{m=1}^{\infty}\sum_{n=1}^{\infty}B_{mn}\sin\left(\frac{m\pi y}{a}\right)\sin\left(\frac{n\pi z}{b}\right)
$$

$V_0$ 給定已知，$B_{11}, B_{12}, B_{21}, B_{22}, B_{13}, \dots$「這一票係數」待求（[▶ 12:26](https://youtu.be/6vRaHqaKRV4?t=746)–[▶ 13:31](https://youtu.be/6vRaHqaKRV4?t=811)）。$y$ 方向一組 $\sin$ 兩兩正交，$z$ 方向另一組 $\sin$ 兩兩正交，分別利用。

**Step 2：兩邊乘 $\sin\left(\frac{\ell\pi y}{a}\right)\sin\left(\frac{k\pi z}{b}\right)$，對 $z$ 從 0 積到 $b$、對 $y$ 從 0 積到 $a$**（[▶ 14:02](https://youtu.be/6vRaHqaKRV4?t=842)–[▶ 15:04](https://youtu.be/6vRaHqaKRV4?t=904)）：$\ell$、$k$ 是**我任意指定**的正整數，「比如說 $\ell = 6$、$k = 3$，或 $\ell = 1$、$k = 4$，隨便」。

- **左邊**：$V_0$ 給定已知，原則上可以做（函數複雜不好做是另一回事，「我不管」），做出來是一個數目字（[▶ 18:28](https://youtu.be/6vRaHqaKRV4?t=1108)、[▶ 18:58](https://youtu.be/6vRaHqaKRV4?t=1138)）。
- **右邊**：假設有足夠的條件配合，求和與積分順序可以顛倒；$B_{mn}$ 跟 $y$、$z$ 無關，拿到積分外（[▶ 17:57](https://youtu.be/6vRaHqaKRV4?t=1077)）。

**Step 3：雙重積分拆成兩個單積分**（[▶ 18:58](https://youtu.be/6vRaHqaKRV4?t=1138)–[▶ 21:41](https://youtu.be/6vRaHqaKRV4?t=1301)）：數學上是雙重積分，但很幸運，被積函數是**四個 $\sin$ 相乘**，兩個是 $y$ 的函數、兩個是 $z$ 的函數，$y$ 和 $z$ 分離開來，所以兩個積分可以分別做：

$$
\sum_{m, n}B_{mn}\left[\int_0^a\sin\frac{m\pi y}{a}\sin\frac{\ell\pi y}{a}dy\right]\left[\int_0^b\sin\frac{n\pi z}{b}\sin\frac{k\pi z}{b}dz\right]
$$

**Step 4：正交性，寫成 Kronecker delta**（[▶ 21:41](https://youtu.be/6vRaHqaKRV4?t=1301)–[▶ 24:17](https://youtu.be/6vRaHqaKRV4?t=1457)）：「$y$ 的函數的 $\sin$ 積分你會處理，$z$ 的函數的 $\sin$ 積分你難道不會處理嗎？」

$$
\int_0^a\sin\frac{m\pi y}{a}\sin\frac{\ell\pi y}{a}dy = \frac{a}{2}\delta_{\ell m},\qquad \int_0^b\sin\frac{n\pi z}{b}\sin\frac{k\pi z}{b}dz = \frac{b}{2}\delta_{kn}
$$

- $\ell \ne m$：積化和差，兩個 $\cos$ 積分都是 0。$\ell = m$：$\sin^2$ 用半角公式，積出 $\frac{a}{2}$（第 038 集 §7）（[▶ 22:44](https://youtu.be/6vRaHqaKRV4?t=1364)、[▶ 23:15](https://youtu.be/6vRaHqaKRV4?t=1395)）。
- Kronecker delta：下標相等時是 1，否則是 0（[▶ 24:48](https://youtu.be/6vRaHqaKRV4?t=1488)）。

**Step 5：兩個 delta 各吃掉一個求和**（[▶ 24:17](https://youtu.be/6vRaHqaKRV4?t=1457)–[▶ 25:18](https://youtu.be/6vRaHqaKRV4?t=1518)）：

$$
\sum_{m=1}^{\infty}\sum_{n=1}^{\infty}B_{mn}\frac{a}{2}\frac{b}{2}\delta_{\ell m}\delta_{kn} = \frac{ab}{4}B_{\ell k}
$$

> **例題三的定解**（[▶ 28:12](https://youtu.be/6vRaHqaKRV4?t=1692)）
> $$
> V\left(x, y, z\right) = \sum_{m=1}^{\infty}\sum_{n=1}^{\infty}B_{mn}\,e^{-\pi\sqrt{\left(m/a\right)^2 + \left(n/b\right)^2}\,x}\sin\left(\frac{m\pi y}{a}\right)\sin\left(\frac{n\pi z}{b}\right)
> $$
> $$
> B_{mn} = \frac{4}{ab}\int_0^a\int_0^b V_0\left(y, z\right)\sin\left(\frac{m\pi y}{a}\right)\sin\left(\frac{n\pi z}{b}\right)dz\,dy
> $$
> 既滿足 Laplace 方程，又滿足六個邊界條件。

要 $B_{11}$ 就選 $\ell = 1$、$k = 1$；要 $B_{23}$ 就選 $\ell = 2$、$k = 3$——所有係數都算得出來（[▶ 25:18](https://youtu.be/6vRaHqaKRV4?t=1518)–[▶ 28:45](https://youtu.be/6vRaHqaKRV4?t=1725)）。

【課堂討論】老師要大家養成好習慣、代回去檢驗時，學生指出指數裡少了一個 $\pi$。老師：「對對對，我少一個 $\pi$，很好，有專心聽講。」把 $\pi$ 寫在根號外頭，「所以就沒有平方了，這樣就對了」（[▶ 28:45](https://youtu.be/6vRaHqaKRV4?t=1725)–[▶ 29:54](https://youtu.be/6vRaHqaKRV4?t=1794)）。

**養成好習慣**：得到定解還不放心，就代回去看是否滿足前面五個邊界條件，「這個檢驗並不難」（[▶ 29:54](https://youtu.be/6vRaHqaKRV4?t=1794)）。

【課本補充】Griffiths Ex. 3.5 Eqs. (3.45)–(3.50)（pp. 139–140）用 $k$、$l$ 命名分離常數，$X'' = \left(k^2 + l^2\right)X$，指標的角色是 $n$ 對 $y$、$m$ 對 $z$（與課堂相反），結果相同。課本再算 $V_0$ 為常數的特例：$C_{n,m} = \dfrac{16V_0}{\pi^2 nm}$（$n$、$m$ 都是奇數），其餘為 0（Eqs. (3.51)–(3.52)）。

---

## 5. 習題與課本推薦習題

[▶ 31:04](https://youtu.be/6vRaHqaKRV4?t=1864)

> **習題**（[▶ 31:34](https://youtu.be/6vRaHqaKRV4?t=1894)）：上個禮拜的例題一（第 037–038 集）相對簡單，數學上是二維問題。請計算那**兩塊接地金屬板上的面電荷密度**。「想想看怎麼算。」

> 以下**不是逐字稿內容**，是依導體表面電場（第 032 集 §2）推論的提示：導體表面 $\vec{E} = \frac{\sigma}{\epsilon_0}\vec{n}$（$\vec{n}$ 指向導體外），所以 $\sigma = \epsilon_0\vec{E}\cdot\vec{n} = -\epsilon_0\dfrac{\partial V}{\partial n}$。下板 $y = 0$ 外法線（指向 $\Omega$）是 $+\vec{e}_y$：$\sigma = -\epsilon_0\dfrac{\partial V}{\partial y}\Big|_{y=0}$；上板 $y = a$ 是 $-\vec{e}_y$：$\sigma = +\epsilon_0\dfrac{\partial V}{\partial y}\Big|_{y=a}$。代入第 038 集的級數逐項微分即可。

講完例題三，課本第三章的 **Problems 3.15、3.16** 就可以做（[▶ 31:34](https://youtu.be/6vRaHqaKRV4?t=1894)）。

【課本補充】Problem 3.15（p. 140）是沿 $z$ 軸全無限的矩形管，$y = 0$、$y = a$、$x = 0$ 三面接地，$x = b$ 那面給定 $V_0\left(y\right)$，求管內電位（及 $V_0$ 為常數的特例）。Problem 3.16（p. 141）是邊長 $a$ 的立方盒，五片金屬板焊在一起接地，頂板絕緣、維持常數電位 $V_0$，求盒內電位，並用數值檢查盒中心的值。

---

## 6. 球座標系中的變數分離

[▶ 34:47](https://youtu.be/6vRaHqaKRV4?t=2087)

接下來要講第四到第七個例題，都是**球座標系**中的問題，牽涉到球座標系中的變數分離，所以先介紹（[▶ 35:18](https://youtu.be/6vRaHqaKRV4?t=2118)）。

還是那句話：怎麼知道球座標系中變數可分離？有經驗就知道；沒經驗沒關係，**嘗試錯誤**。「接下來我的這個推導，可以把它看成是一種嘗試錯誤。試成功了，那就是可以嘛。」（[▶ 35:49](https://youtu.be/6vRaHqaKRV4?t=2149)）

### 6.1 代入猜解形式

[▶ 35:49](https://youtu.be/6vRaHqaKRV4?t=2149)

球座標系中的 Laplace 算符比較複雜（紅色括弧裡那塊）：

$$
\nabla^2 V = \frac{1}{r^2}\frac{\partial}{\partial r}\left(r^2\frac{\partial V}{\partial r}\right) + \frac{1}{r^2\sin\theta}\frac{\partial}{\partial\theta}\left(\sin\theta\frac{\partial V}{\partial\theta}\right) + \frac{1}{r^2\sin^2\theta}\frac{\partial^2 V}{\partial\phi^2} = 0
$$

現在是球座標系，$V$ 不寫成 $V\left(x, y, z\right)$，而寫成 $V\left(r, \theta, \phi\right)$。代入三變數可分離的猜解形式（[▶ 36:22](https://youtu.be/6vRaHqaKRV4?t=2182)）：

$$
V\left(r, \theta, \phi\right) = R\left(r\right)\Theta\left(\theta\right)\Phi\left(\phi\right)
$$

- 第一項對 $r$ 偏微，只會作用在 $R$ 身上；第二項對 $\theta$ 偏微，只作用在 $\Theta$ 身上；第三項對 $\phi$（第二個方位角）兩次偏微，只作用在 $\Phi$ 身上。**偏微變常微**（[▶ 36:53](https://youtu.be/6vRaHqaKRV4?t=2213)–[▶ 39:20](https://youtu.be/6vRaHqaKRV4?t=2360)）：

$$
\frac{\Theta\Phi}{r^2}\frac{d}{dr}\left(r^2\frac{dR}{dr}\right) + \frac{R\Phi}{r^2\sin\theta}\frac{d}{d\theta}\left(\sin\theta\frac{d\Theta}{d\theta}\right) + \frac{R\Theta}{r^2\sin^2\theta}\frac{d^2\Phi}{d\phi^2} = 0
$$

「你如果真的有經驗，在這邊應該已經看得出來是變數可分離了；看不出來沒關係，多做幾次就有經驗了。」（[▶ 39:50](https://youtu.be/6vRaHqaKRV4?t=2390)）

**同除以 $R\Theta\Phi$**（[▶ 39:50](https://youtu.be/6vRaHqaKRV4?t=2390)–[▶ 41:39](https://youtu.be/6vRaHqaKRV4?t=2499)）：右邊還是 0；左邊每一項消掉兩個、分母多掛一個：

$$
\frac{1}{r^2 R}\frac{d}{dr}\left(r^2\frac{dR}{dr}\right) + \frac{1}{r^2\sin\theta\,\Theta}\frac{d}{d\theta}\left(\sin\theta\frac{d\Theta}{d\theta}\right) + \frac{1}{r^2\sin^2\theta\,\Phi}\frac{d^2\Phi}{d\phi^2} = 0
$$

看得出變數可分離嗎？有些地方**不太乾淨**：第二項希望只跟 $\theta$ 有關，卻掛了 $r^2$；第三項希望只跟 $\phi$ 有關，卻掛了 $r$ 又掛了 $\theta$。「但這只是不乾淨而已，清理了以後就變乾淨了。」（[▶ 41:39](https://youtu.be/6vRaHqaKRV4?t=2499)、[▶ 42:12](https://youtu.be/6vRaHqaKRV4?t=2532)）

### 6.2 第一步分離：把 φ 分出去

[▶ 43:45](https://youtu.be/6vRaHqaKRV4?t=2625)

「我的經驗是**先對付 $\phi$ 的那一項**。」它的分母還掛了 $r^2$ 和 $\sin^2\theta$，所以整個式子兩邊同乘 $r^2\sin^2\theta$（[▶ 44:15](https://youtu.be/6vRaHqaKRV4?t=2655)、[▶ 44:47](https://youtu.be/6vRaHqaKRV4?t=2687)）：

$$
\frac{\sin^2\theta}{R}\frac{d}{dr}\left(r^2\frac{dR}{dr}\right) + \frac{\sin\theta}{\Theta}\frac{d}{d\theta}\left(\sin\theta\frac{d\Theta}{d\theta}\right) + \frac{1}{\Phi}\frac{d^2\Phi}{d\phi^2} = 0
$$

第三項清理得乾乾淨淨。把它搬到等號右邊（[▶ 45:19](https://youtu.be/6vRaHqaKRV4?t=2719)）：

$$
\underbrace{\frac{\sin^2\theta}{R}\frac{d}{dr}\left(r^2\frac{dR}{dr}\right) + \frac{\sin\theta}{\Theta}\frac{d}{d\theta}\left(\sin\theta\frac{d\Theta}{d\theta}\right)}_{\text{只是 } r, \theta \text{ 的函數}} = \underbrace{-\frac{1}{\Phi}\frac{d^2\Phi}{d\phi^2}}_{\text{只是 } \phi \text{ 的函數}}
$$

$r$、$\theta$、$\phi$ 是三個獨立自變數，各自在取值範圍內任意取值，而且「各自的任意互不相干」（[▶ 45:49](https://youtu.be/6vRaHqaKRV4?t=2749)–[▶ 46:51](https://youtu.be/6vRaHqaKRV4?t=2811)）。等式要總是成立，唯一的可能：左邊是 $r$、$\theta$ 的常數函數，右邊是 $\phi$ 的常數函數，兩個常數還要相等。這個常數叫 **$C_3$**（[▶ 47:24](https://youtu.be/6vRaHqaKRV4?t=2844)）：

$$
\frac{d^2\Phi}{d\phi^2} = -C_3\,\Phi
$$
$$
\frac{\sin^2\theta}{R}\frac{d}{dr}\left(r^2\frac{dR}{dr}\right) + \frac{\sin\theta}{\Theta}\frac{d}{d\theta}\left(\sin\theta\frac{d\Theta}{d\theta}\right) = C_3
$$

「我是不是成功地把 $\phi$ 先分開來？這個叫做**第一步分離**。」（[▶ 48:29](https://youtu.be/6vRaHqaKRV4?t=2909)、[▶ 49:02](https://youtu.be/6vRaHqaKRV4?t=2942)）

### 6.3 第二步分離：把 r 和 θ 分開

[▶ 49:02](https://youtu.be/6vRaHqaKRV4?t=2942)

剩下的式子只牽涉 $r$ 和 $\theta$，還可以進一步分離——**第二步分離**。希望第一項只是 $r$ 的函數、第二項只是 $\theta$ 的函數，但第一項掛了 $\sin^2\theta$，不太乾淨（[▶ 49:32](https://youtu.be/6vRaHqaKRV4?t=2972)）。

**清理**：「現在有經驗了。」兩邊同除以 $\sin^2\theta$（[▶ 50:02](https://youtu.be/6vRaHqaKRV4?t=3002)）：

$$
\frac{1}{R}\frac{d}{dr}\left(r^2\frac{dR}{dr}\right) + \frac{1}{\sin\theta\,\Theta}\frac{d}{d\theta}\left(\sin\theta\frac{d\Theta}{d\theta}\right) = \frac{C_3}{\sin^2\theta}
$$

第一項只是 $r$ 的函數，第二項只跟 $\theta$ 有關。右邊的常數除以 $\sin^2\theta$，本來是常數項、現在是 $\theta$ 的函數，沒關係，把 $\theta$ 的部分一起搬到右邊（[▶ 51:17](https://youtu.be/6vRaHqaKRV4?t=3077)、[▶ 51:48](https://youtu.be/6vRaHqaKRV4?t=3108)）：

$$
\underbrace{\frac{1}{R}\frac{d}{dr}\left(r^2\frac{dR}{dr}\right)}_{\text{只是 } r \text{ 的函數}} = \underbrace{-\frac{1}{\sin\theta\,\Theta}\frac{d}{d\theta}\left(\sin\theta\frac{d\Theta}{d\theta}\right) + \frac{C_3}{\sin^2\theta}}_{\text{只是 } \theta \text{ 的函數}}
$$

> 「這些等式都是從 Laplace 方程出發、代變數可分離的猜解形式所得到的，所以在數學上的地位等同於 Laplace 方程。這點請注意，所以要很尊敬它們。」（[▶ 52:20](https://youtu.be/6vRaHqaKRV4?t=3140)）

$r$ 和 $\theta$ 相互獨立任意取值，同樣的論證：兩邊只能等於同一個常數，叫 **$C_1$**（[▶ 52:50](https://youtu.be/6vRaHqaKRV4?t=3170)–[▶ 53:50](https://youtu.be/6vRaHqaKRV4?t=3230)）：

$$
\frac{d}{dr}\left(r^2\frac{dR}{dr}\right) = C_1 R
$$
$$
\frac{1}{\sin\theta}\frac{d}{d\theta}\left(\sin\theta\frac{d\Theta}{d\theta}\right) - \frac{C_3}{\sin^2\theta}\Theta = -C_1\Theta
$$

**結論**（[▶ 54:44](https://youtu.be/6vRaHqaKRV4?t=3284)、[▶ 55:16](https://youtu.be/6vRaHqaKRV4?t=3316)）：第一步把 $\phi$ 分出去，第二步把 $r$ 和 $\theta$ 分開。兩步做完，$r$、$\theta$、$\phi$ 都分離開來——**嘗試錯誤成功**，球座標系中 Laplace 方程**仍然是變數可分離的**。

> **球座標系中的三條常微分方程**
> $$
> \frac{d^2\Phi}{d\phi^2} = -C_3\Phi,\qquad \frac{d}{dr}\left(r^2\frac{dR}{dr}\right) = C_1 R,\qquad \frac{1}{\sin\theta}\frac{d}{d\theta}\left(\sin\theta\frac{d\Theta}{d\theta}\right) + \left(C_1 - \frac{C_3}{\sin^2\theta}\right)\Theta = 0
> $$

接下來要探討：第一次分離得到的 $C_3$、第二次分離得到的 $C_1$，到底等於 0、小於 0 還是大於 0？「時間到了，下課休息，下節課接著講。」（[▶ 56:17](https://youtu.be/6vRaHqaKRV4?t=3377)）

【課本補充】Griffiths §3.3.2（pp. 141–142）一開始就**假設方位角對稱**（azimuthal symmetry，$V$ 與 $\phi$ 無關），所以只做一步分離 $V = R\left(r\right)\Theta\left(\theta\right)$（Eqs. (3.54)–(3.56)），並直接把分離常數寫成 $l\left(l + 1\right)$（Eq. (3.57)），「理由稍後就會明白」。對照本集：方位角對稱相當於 $C_3 = 0$，而 $C_1 = l\left(l + 1\right)$。

---

## 7. 一頁速查表

### 例題三（Griffiths Ex. 3.5）

| 步驟 | 結果 | 關鍵一步 |
|---|---|---|
| $Y$ 方向 | $\sin\left(m\pi y/a\right)$，$C_2 = -\left(m\pi/a\right)^2$ | $C_2 \ge 0$ → 零函數，滿足不了 (6) |
| $Z$ 方向 | $\sin\left(n\pi z/b\right)$，$C_3 = \left(n\pi/b\right)^2$ | 方程已有顯性負號 → $C_3 > 0$ |
| $X$ 方向 | $e^{-\kappa_{mn}x}$，$\kappa_{mn} = \pi\sqrt{\left(m/a\right)^2 + \left(n/b\right)^2}$ | $C_1 = C_3 - C_2$ 不自由；(5) 丟掉 $e^{+\kappa x}$ |
| 疊加 | $\sum_m\sum_n B_{mn}e^{-\kappa_{mn}x}\sin\frac{m\pi y}{a}\sin\frac{n\pi z}{b}$ | 齊次線性；兩個指標 |
| 係數 | $B_{mn} = \frac{4}{ab}\iint V_0\sin\frac{m\pi y}{a}\sin\frac{n\pi z}{b}dy\,dz$ | 四個 $\sin$ 相乘 → 拆成兩個單積分；$\frac{a}{2}\delta_{\ell m}\cdot\frac{b}{2}\delta_{kn}$ |

### 球座標系兩步分離

| 步驟 | 清理 | 結果 |
|---|---|---|
| 代入 $V = R\Theta\Phi$，除以 $R\Theta\Phi$ | — | 第二、三項不乾淨 |
| 第一步：分出 $\phi$ | 乘 $r^2\sin^2\theta$ | $\Phi'' = -C_3\Phi$ |
| 第二步：分開 $r$、$\theta$ | 除以 $\sin^2\theta$ | $\left(r^2R'\right)' = C_1 R$；$\frac{1}{\sin\theta}\left(\sin\theta\,\Theta'\right)' + \left(C_1 - \frac{C_3}{\sin^2\theta}\right)\Theta = 0$ |

---

## 8. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| $C_3$、$C_1$ 的正負；$\Theta$ 方程 | 第 041 集（14-2 勒讓得多項式） |
| 球座標變數分離 | 例題四到七（球座標系中的問題） |
| 導體表面 $\sigma = -\epsilon_0\partial V/\partial n$ | 本集習題；之後的感應電荷計算 |

---

## 附：本集一句話總結

> **例題三：$Y$、$Z$ 兩方向各給出 $\sin$ 和量子化的 $k$，$X$ 方向的常數由約束決定、只留衰減項，雙重疊加後用兩組 $\sin$ 的正交性求出 $B_{mn} = \frac{4}{ab}\iint V_0\sin\sin$；球座標系中，先乘 $r^2\sin^2\theta$ 分出 $\phi$、再除以 $\sin^2\theta$ 分開 $r$ 和 $\theta$，Laplace 方程仍然變數可分離。**

---

## ⚠️ 待確認清單

（本集無待確認項。）

---

*筆記依據中興大學物理系「電磁學（一）」14-1 錄影逐字稿（whisper large-v3-turbo，56:37）與課本 Griffiths Introduction to Electrodynamics 4th Ed. §3.3.1 Example 3.5、§3.3.2 整理。*
