---
course: 電磁學（一）（中興大學物理系）
episode: 13
lecture: 電磁學（一）5-1 數學工具（Delta 函數的性質）
date: 2020-10-06（YouTube 上傳日）
video: https://youtu.be/tNbYDRPcoAk
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §1.5.2（課本 pp. 46–50；PDF pp. 65–69）
---

# 第 13 集 · 電磁學（一）5-1：一維 Dirac Delta 函數的篩選、縮放與複合函數性質 [▶ 影片](https://youtu.be/tNbYDRPcoAk)

← 上一集：[012（偏微分公式續和 Delta 函數）](012-product-rule-8-and-delta-function.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[014（三維 Delta 函數）](014-three-dimensional-delta-function.md) →

> **課程**：電磁學（一）（Electromagnetism I），國立中興大學物理學系 — 第 13 集
> **講者**：中興大學物理系教授（姓名見第 1 集待確認）
> **來源**：YouTube 錄影逐字稿（57:27，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §1.5.2（課本 pp. 46–50；PDF pp. 65–69）
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課堂討論】` 講者提問、學生回答或糾正板書
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「Delta 函數」常聽成「表法／交換／聊天／調塔／調查函數」，「$\delta_\varepsilon$ 與 $\varepsilon$」常聽成「Delta Y／ΔY／y」（依第 12 集 `35:58`、`38:12` 確認課堂實為 $\varepsilon$），「$0^+$」聽成「臨正／零正」，「正無窮大」聽成「重度成大／重重大／正乎成長／正五重大」，「中間值定理」聽成「中間指定」，「恆等式」聽成「橫等式／很等式」，「零點」聽成「0 點」，「取絕對值」聽成「取決對值／決決對值」，「負負得正」聽成「負不得正」，「自變數」聽成「次變數／詞變數／字面數」，「拋物線」聽成「拋物線」，「雙重負號」相關口語亦依前後文還原。板書安靜書寫空檔（`28:37–30:07`、`35:55`、`38:49–39:49`、`43:38`、`50:22–50:52`）的字幕組字樣與廣告詞為 whisper 靜音幻覺，正文一律略過。

> 這一集完整證明一維 **Dirac Delta 函數**的三大關鍵性質（性質三、四、五），並反覆強調兩個貫穿整個廣義函數操作的核心原則：① **任何含 $\delta$ 函數的恆等式，一律必須在任意積分區間內理解與驗證**；② **遇到複合自變數 $\delta\left(g\left(x\right)\right)$ 時，永遠做變數變換 $z = g\left(x\right)$ 化歸回標準的 $\delta\left(z\right)$**。課堂依序嚴格證出**篩選性質**（性質三）、**線性縮放與偶函數性質**（性質四）、以拋物線分段變數變換示範**性質 4.5：$\delta\left(x^2 - 1\right)$**，最終水到渠成導出一般複合函數公式 **$\delta\left(f\left(x\right)\right) = \sum_i \frac{\delta\left(x - x_i\right)}{\left|f'\left(x_i\right)\right|}$**（性質五）並驗證其統一性。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 性質三：篩選性質的嚴格證明](#1-性質三篩選性質的嚴格證明)
- [2. 處理 $\delta$ 函數恆等式的兩大核心原則](#2-處理-delta-函數恆等式的兩大核心原則)
  - [2.1 原則一：含 $\delta$ 函數的恆等式一律在「任意積分區間內」成立](#21-原則一含-delta-函數的恆等式一律在任意積分區間內成立)
  - [2.2 原則二：遇到複合自變數永遠令 $z = \text{括號內函數}$](#22-原則二遇到複合自變數永遠令-z--括號內函數)
- [3. 性質四：線性縮放 $\delta\left(k\left(x - x_0\right)\right)$ 與偶函數性質](#3-性質四線性縮放-deltaleftkleftx---x_0rightright-與偶函數性質)
  - [3.1 分 $k > 0$ 與 $k < 0$ 的變數變換證明](#31-分-k--0-與-k--0-的變數變換證明)
  - [3.2 嚴謹性提醒與偶函數特例 $\delta\left(-x\right) = \delta\left(x\right)$](#32-嚴謹性提醒與偶函數特例-deltaleft-xright--deltax)
- [4. 性質 4.5（暖身例題）：$\delta\left(x^2 - 1\right) = \frac{1}{2}\delta\left(x + 1\right) + \frac{1}{2}\delta\left(x - 1\right)$](#4-性質-45暖身例題deltaleftx2---1right--frac12deltaleftx--1right--frac12deltaleftx---1right)
- [5. 性質五：一般複合函數 $\delta\left(f\left(x\right)\right)$ 展開式](#5-性質五一般複合函數-deltaleftfleftxrightright-展開式)
- [6. 一頁速查表](#6-一頁速查表)
- [7. 與後續集數的連結](#7-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本（Griffiths 4th Ed.） |
|---|---|---|
| 性質三：篩選性質 $\int_a^b f\left(x\right)\delta\left(x-x_0\right)dx$ 證明 | [▶ 00:00](https://youtu.be/tNbYDRPcoAk?t=0) | §1.5.2 Eqs. 1.88–1.92（pp. 47–48） |
| 含 $\delta$ 函數恆等式的意義與變數變換 $z = g\left(x\right)$ 原則 | [▶ 05:38](https://youtu.be/tNbYDRPcoAk?t=338) | §1.5.2 Eq. 1.93（pp. 48–49） |
| 性質四：$\delta\left(k\left(x-x_0\right)\right) = \frac{1}{\left|k\right|}\delta\left(x-x_0\right)$ 與偶函數特例 | [▶ 14:32](https://youtu.be/tNbYDRPcoAk?t=872) | §1.5.2 Eq. 1.94（p. 49） |
| 性質 4.5：$\delta\left(x^2 - 1\right)$ 分段變數變換完整證明 | [▶ 28:07](https://youtu.be/tNbYDRPcoAk?t=1687) | 課本未列（課堂進階鋪墊） |
| 性質五：一般式 $\delta\left(f\left(x\right)\right) = \sum_i \frac{1}{\left|f'\left(x_i\right)\right|}\delta\left(x - x_i\right)$ | [▶ 50:22](https://youtu.be/tNbYDRPcoAk?t=3022) | 課本未列（物理數學核心公式） |

---

## 1. 性質三：篩選性質的嚴格證明

[▶ 00:00](https://youtu.be/tNbYDRPcoAk?t=0)

承接上一集（第 12 集）一維 Dirac Delta 函數的極限定義：
$$
\delta\left(x - x_0\right) \equiv \lim_{\varepsilon \to 0^+} \delta_\varepsilon\left(x - x_0\right)
$$
其中近似矩形脈衝函數 $\delta_\varepsilon\left(x - x_0\right)$ 在區間 $\left[x_0,\ x_0 + \varepsilon\right]$（寬度 $\varepsilon > 0$）內高度為 $1/\varepsilon$、其餘處為 $0$，隨著 $\varepsilon \to 0^+$，區間縮窄至單一點 $x_0$、高度發散至 $+\infty$，但曲線下面積始終維持為 $1$。

> **性質三（篩選性質，包含性質二 $f\left(x\right) = 1$ 為特例）**：設 $f\left(x\right)$ 為行為良好（連續、不發散）的函數，則：
> $$
> \int_a^b f\left(x\right)\delta\left(x - x_0\right)\,dx =
> \begin{cases}
> f\left(x_0\right), & \text{若積分區間包含 } x_0\ \left(a < x_0 < b\right) \\
> 0, & \text{若積分區間不包含 } x_0
> \end{cases}
> $$
> （其中 $a$ 可為 $-\infty$，$b$ 可為 $+\infty$。）

### 證明（以 $a < x_0 < b$ 為例）

[▶ 01:02](https://youtu.be/tNbYDRPcoAk?t=62)

1. 代入定義，將極限移至積分外（[▶ 02:33](https://youtu.be/tNbYDRPcoAk?t=153)）：
   $$
   \int_a^b f\left(x\right)\delta\left(x - x_0\right)\,dx = \lim_{\varepsilon \to 0^+} \int_a^b f\left(x\right)\delta_\varepsilon\left(x - x_0\right)\,dx
   $$
2. **縮減有效積分區間**：
   - 在 $x < x_0$ 的區段 $\left[a, x_0\right]$，$\delta_\varepsilon\left(x - x_0\right) = 0$，又因 $f\left(x\right)$ 連續不發散，$0 \times f\left(x\right) = 0$，該段積分為 $0$。
   - 在 $x > x_0 + \varepsilon$ 的區段，積分同理為 $0$。（即使原本 $b$ 非常靠近 $x_0$，只要 $b > x_0$，當 $\varepsilon \to 0^+$ 終究會有 $x_0 + \varepsilon < b$。）
   - 因此有效積分區間縮為 $\left[x_0,\ x_0 + \varepsilon\right]$，區間內 $\delta_\varepsilon\left(x - x_0\right) = \dfrac{1}{\varepsilon}$ 與 $x$ 無關，可提出積分號外：
     $$
     = \lim_{\varepsilon \to 0^+} \frac{1}{\varepsilon}\int_{x_0}^{x_0 + \varepsilon} f\left(x\right)\,dx
     $$
3. **取極限 $\varepsilon \to 0^+$**（[▶ 04:05](https://youtu.be/tNbYDRPcoAk?t=245)）：
   - 雖然未知 $f\left(x\right)$ 的具體函數形式，但在 $\varepsilon \to 0^+$ 的極限下，積分區間寬度為無窮小 $\varepsilon$，區間內所有點收縮至單一點 $x_0$，積分值即寬 $\times$ 高 $= \varepsilon \cdot f\left(x_0\right)$（嚴格而言亦可由連續函數之中間值／積分中值定理保證）：
     $$
     = \lim_{\varepsilon \to 0^+} \frac{1}{\varepsilon}\cdot \left[\varepsilon \cdot f\left(x_0\right)\right] = f\left(x_0\right) \qquad \square
     $$
- 若積分區間 $\left[a, b\right]$ 不包含 $x_0$，則當 $\varepsilon$ 足夠小時整個區間內 $\delta_\varepsilon\left(x - x_0\right) \equiv 0$，積分顯然為 $0$。

---

## 2. 處理 $\delta$ 函數恆等式的兩大核心原則

[▶ 05:38](https://youtu.be/tNbYDRPcoAk?t=338)

### 2.1 原則一：含 $\delta$ 函數的恆等式一律在「任意積分區間內」成立

凡是牽涉到 $\delta$ 函數的恆等式（例如 $D_1\left(x\right) = D_2\left(x\right)$），不能只拿單點數值比較（因為在奇異點兩邊都是 $+\infty$），**一律必須理解為在任意相同的積分區間 $\left[a, b\right]$ 下，等號兩邊對 $x$ 積分的值完全相等**（Griffiths §1.5.2 Eq. 1.93 亦同，更一般還會乘上任意平滑測試函數 $g\left(x\right)$）：

$$
\int_a^b D_1\left(x\right)\,dx = \int_a^b D_2\left(x\right)\,dx \qquad \left(\text{對任意 } a, b\right)
$$

### 2.2 原則二：遇到複合自變數永遠令 $z = \text{括號內函數}$

[▶ 07:15](https://youtu.be/tNbYDRPcoAk?t=435)

前面只定義過 $\delta\left(x - x_0\right)$；接下來將遇到 $\delta\left(k\left(x - x_0\right)\right)$、$\delta\left(x^2 - 1\right)$、$\delta\left(x^3 + 2\right)$ 甚至 $\delta\left(\sin x\right)$、$\delta\left(\tan x\right)$、$\delta\left(f\left(x\right)\right)$。

**一貫不變的處理鐵律**（[▶ 08:16](https://youtu.be/tNbYDRPcoAk?t=496)）：
1. 做自變數變換，令新的自變數 **$z \equiv \text{括號內的整個函數 } g\left(x\right)$**。
2. 於是原式化為熟悉的 $\delta\left(z\right) = \delta\left(z - 0\right) = \lim_{\varepsilon\to 0^+}\delta_\varepsilon\left(z\right)$，並完全以 $z$ 為自變數來套用 $\delta$ 函數的已知定義與性質。
3. **立即推論**（[▶ 11:57](https://youtu.be/tNbYDRPcoAk?t=717)）：因為 $\delta\left(z\right)$ 只在 $z = 0$ 發散至 $+\infty$、其餘處為 $0$，所以 $\delta\left(g\left(x\right)\right)$ 僅在**使括號內 $g\left(x\right) = 0$ 的那些 $x$（零點）**處發散至 $+\infty$，在所有 $g\left(x\right) \neq 0$ 的點上皆為 $0$！

---

## 3. 性質四：線性縮放 $\delta\left(k\left(x - x_0\right)\right)$ 與偶函數性質

[▶ 14:32](https://youtu.be/tNbYDRPcoAk?t=872)

> **性質四**：對任意非零實數 $k \neq 0$（$k = 0$ 時括號內恆為 $0$，$\delta\left(0\right)$ 處處發散無定義），
> $$
> \delta\left(k\left(x - x_0\right)\right) = \frac{1}{\left|k\right|}\delta\left(x - x_0\right)
> $$

### 3.1 分 $k > 0$ 與 $k < 0$ 的變數變換證明

[▶ 17:07](https://youtu.be/tNbYDRPcoAk?t=1027)

以最普通的積分區間 $\left(-\infty, +\infty\right)$ 為例，驗證左右兩邊對 $x$ 積分相等：

- **等號右邊積分**（[▶ 19:38](https://youtu.be/tNbYDRPcoAk?t=1178)）：因 $k \neq 0 \implies \left|k\right| > 0$，常數提出積分號：
  $$
  \int_{-\infty}^{+\infty} \frac{1}{\left|k\right|}\delta\left(x - x_0\right)\,dx = \frac{1}{\left|k\right|} \cdot 1 = \frac{1}{\left|k\right|}
  $$

- **等號左邊積分**：依原則二令 $z = k\left(x - x_0\right)$，則 $dz = k\,dx \implies dx = \dfrac{1}{k}\,dz$。依 $k$ 的正負號分兩種情況：
  1. **$k > 0$**（直線斜率為正，[▶ 18:38](https://youtu.be/tNbYDRPcoAk?t=1118)）：
     當 $x: -\infty \to +\infty$，新變數 $z$ 同向由 $-\infty \to +\infty$：
     $$
     \int_{-\infty}^{+\infty} \delta\left(k\left(x - x_0\right)\right)\,dx = \int_{-\infty}^{+\infty} \delta\left(z\right)\,\frac{dz}{k} = \frac{1}{k}\cdot 1 = \frac{1}{k} = \frac{1}{\left|k\right|}
     $$
  2. **$k < 0$**（直線斜率為負，[▶ 20:40](https://youtu.be/tNbYDRPcoAk?t=1240)）：
     當 $x: -\infty \to +\infty$，新變數 $z = k\left(x - x_0\right)$ **反向**由 $+\infty \to -\infty$！因此須顛倒上下限並補上一個負號：
     $$
     \int_{-\infty}^{+\infty} \delta\left(k\left(x - x_0\right)\right)\,dx = \int_{+\infty}^{-\infty} \delta\left(z\right)\,\frac{dz}{k} = -\frac{1}{k}\int_{-\infty}^{+\infty} \delta\left(z\right)\,dz = -\frac{1}{k}
     $$
     由於 $k < 0$，$-1/k > 0$ 剛好就是 $\dfrac{1}{\left|k\right|}$！

兩種情況下左右兩邊積分皆為 $\dfrac{1}{\left|k\right|}$，恆等式成立。$\square$

### 3.2 嚴謹性提醒與偶函數特例 $\delta\left(-x\right) = \delta\left(x\right)$

- **嚴謹性提醒**（[▶ 23:54](https://youtu.be/tNbYDRPcoAk?t=1434)）：課堂只示範了 $\left(-\infty, +\infty\right)$ 這一種積分區間；嚴格而言須對所有任意區間 $\left[a, b\right]$（包含或不含 $x_0$）逐一驗證左右積分相等，剩餘「無窮多減一個」區間留給同學自行檢驗。
- **重要特例（偶函數性質）**（[▶ 27:07](https://youtu.be/tNbYDRPcoAk?t=1627)）：
  - 取 $k = -1$：$\delta\left(-\left(x - x_0\right)\right) = \delta\left(x_0 - x\right) = \delta\left(x - x_0\right)$；
  - 再取 $x_0 = 0$：
    $$
    \delta\left(-x\right) = \delta\left(x\right)
    $$
    故一維 Dirac Delta 函數是一個**偶函數（even function）**。

---

## 4. 性質 4.5（暖身例題）：$\delta\left(x^2 - 1\right) = \frac{1}{2}\delta\left(x + 1\right) + \frac{1}{2}\delta\left(x - 1\right)$

[▶ 28:07](https://youtu.be/tNbYDRPcoAk?t=1687)

為鋪墊性質五，老師先完整示範括號內為二次函數的例題（戲稱「性質 4.5」）：

$$
\delta\left(x^2 - 1\right) = \frac{1}{2}\delta\left(x + 1\right) + \frac{1}{2}\delta\left(x - 1\right)
$$

同樣以區間 $\left(-\infty, +\infty\right)$ 驗證左右兩邊對 $x$ 積分相等：

1. **等號右邊積分**（[▶ 36:57](https://youtu.be/tNbYDRPcoAk?t=2217)）：
   $\left(-\infty, +\infty\right)$ 同時包含 $x = -1$ 與 $x = +1$ 兩點，直接套性質二／三：
   $$
   \int_{-\infty}^{+\infty} \left[\frac{1}{2}\delta\left(x + 1\right) + \frac{1}{2}\delta\left(x - 1\right)\right]dx = \frac{1}{2}\left(1\right) + \frac{1}{2}\left(1\right) = 1
   $$

2. **等號左邊積分（關鍵：拋物線非單調，必須分段變換！）**（[▶ 32:10](https://youtu.be/tNbYDRPcoAk?t=1930)、[▶ 40:49](https://youtu.be/tNbYDRPcoAk?t=2449)）：
   - 依原則二令 $z = x^2 - 1$（開口向上的拋物線），則 $dz = 2x\,dx \implies dx = \dfrac{dz}{2x}$。
   - 反解 $x = \pm\sqrt{z + 1}$ 時，必須將 $x$ 的積分路徑依頂點 $x = 0$（對應 $z$ 的最小值 $-1$）拆成兩段：
     - **第一段（$x: -\infty \to 0$，此段 $x \le 0$）**：$z$ 由 $+\infty$ 遞減至 $-1$，故取負根 $x = -\sqrt{z + 1}$，得 $dx = -\dfrac{dz}{2\sqrt{z + 1}}$。
     - **第二段（$x: 0 \to +\infty$，此段 $x \ge 0$）**：$z$ 由 $-1$ 遞增至 $+\infty$，故取正根 $x = +\sqrt{z + 1}$，得 $dx = +\dfrac{dz}{2\sqrt{z + 1}}$。
   - 代入左邊積分：
     $$
     \begin{aligned}
     \int_{-\infty}^{+\infty} \delta\left(x^2 - 1\right)\,dx
     &= \int_{+\infty}^{-1} \delta\left(z\right)\left(-\frac{dz}{2\sqrt{z + 1}}\right) + \int_{-1}^{+\infty} \delta\left(z\right)\left(+\frac{dz}{2\sqrt{z + 1}}\right)
     \end{aligned}
     $$
   - 將第一段積分的上下限顛倒為 $\int_{-1}^{+\infty}$，產生的負號剛好與裡面的負號**負負得正抵消**（[▶ 45:39](https://youtu.be/tNbYDRPcoAk?t=2739)）！兩段積分變得完全相同，相加消去係數 $2$：
     $$
     = 2 \int_{-1}^{+\infty} \frac{1}{2\sqrt{z + 1}}\,\delta\left(z\right)\,dz = \int_{-1}^{+\infty} \frac{1}{\sqrt{z + 1}}\,\delta\left(z - 0\right)\,dz
     $$
   - 最後套用性質三（將 $1/\sqrt{z+1}$ 視為 $f\left(z\right)$，積分區間 $\left[-1, +\infty\right)$ 包含 $z = 0$）：
     $$
     = \left.\frac{1}{\sqrt{z + 1}}\right|_{z=0} = \frac{1}{\sqrt{0 + 1}} = 1
     $$
   左右皆為 $1$，驗證成功！（剩餘無窮多個任意積分區間留作連假練習。）$\square$

> 【課堂討論】[▶ 44:38](https://youtu.be/tNbYDRPcoAk?t=2678) 老師推導時自行發現黑板上第一段下限誤寫成 $-\infty$（應為 $+\infty$），同時有位專心聽講的同學糾正分母漏寫了係數 $2$，老師給予加分並立即補回 $\dfrac{1}{2\sqrt{z+1}}$。

---

## 5. 性質五：一般複合函數 $\delta\left(f\left(x\right)\right)$ 展開式

[▶ 50:22](https://youtu.be/tNbYDRPcoAk?t=3022)

綜合性質四與性質 4.5 的推導機制，直接得出物理中最萬用的一維 $\delta$ 函數複合公式：

> **性質五（一般複合函數展開式）**
> 設可微函數 $f\left(x\right)$ 的所有實數單零點為 $x_1, x_2, \dots$（滿足 $f\left(x_i\right) = 0$ 且導數 $f'\left(x_i\right) \neq 0$），則：
> $$
> \delta\left(f\left(x\right)\right) = \sum_{i} \frac{1}{\left|f'\left(x_i\right)\right|}\,\delta\left(x - x_i\right)
> $$

### 三個關鍵結構的物理與數學來源（[▶ 52:55](https://youtu.be/tNbYDRPcoAk?t=3175)）

1. **為什麼對所有零點 $x_i$ 求和？** 令 $z = f\left(x\right)$，$\delta\left(z\right)$ 只在 $z = 0$（即 $f\left(x\right) = 0$ 的每一個零點 $x_i$）處有貢獻，因此 $f\left(x\right)$ 有幾個零點，展開式就有幾項。
2. **分母的 $f'\left(x_i\right)$ 從哪裡來？** 來自變數變換 $dz = f'\left(x\right)dx \implies dx = \dfrac{dz}{f'\left(x\right)}$，在零點 $x = x_i$ 處取值。
3. **為什麼一定要加絕對值 $\left|f'\left(x_i\right)\right|$？** 若在某零點處導數 $f'\left(x_i\right) < 0$，表示 $z = f\left(x\right)$ 在該零點附近是遞減的，變數變換後新變數 $z$ 的積分方向顛倒；把上下限翻正會多出一個負號，剛好把負的 $f'\left(x_i\right)$ 翻正為 $\left|f'\left(x_i\right)\right|$！

### 特例回驗（[▶ 54:29](https://youtu.be/tNbYDRPcoAk?t=3269)）

- **驗證性質四**：取 $f\left(x\right) = k\left(x - x_0\right)\ \left(k \neq 0\right)$。僅有單一零點 $x_1 = x_0$，導數 $f'\left(x_0\right) = k$，代入性質五立即得 $\dfrac{1}{\left|k\right|}\delta\left(x - x_0\right)$。
- **驗證性質 4.5**：取 $f\left(x\right) = x^2 - 1$。有兩零點 $x_1 = -1,\ x_2 = +1$，導數 $f'\left(x\right) = 2x$，在兩零點處分別為 $\left|f'\left(-1\right)\right| = \left|-2\right| = 2$ 與 $\left|f'\left(+1\right)\right| = \left|+2\right| = 2$，代入性質五立即得 $\dfrac{1}{2}\delta\left(x + 1\right) + \dfrac{1}{2}\delta\left(x - 1\right)$。

---

## 6. 一頁速查表

| 性質 | 公式 | 推導關鍵一步 |
|---|---|---|
| **矩形極限定義** | $\delta\left(x-x_0\right) \equiv \lim_{\varepsilon\to 0^+}\delta_\varepsilon\left(x-x_0\right)$（在 $\left[x_0, x_0+\varepsilon\right]$ 上高 $1/\varepsilon$） | 寬 $\to 0^+$、高 $\to +\infty$、面積恆為 $1$ |
| **性質三（篩選性）** | $\displaystyle\int_a^b f\left(x\right)\delta\left(x-x_0\right)dx = f\left(x_0\right)$（若 $x_0\in\left(a,b\right)$；否則 $0$） | 縮減積分區間至 $\left[x_0, x_0+\varepsilon\right]$，$\lim_{\varepsilon\to 0^+}\frac{1}{\varepsilon}\left[\varepsilon\,f\left(x_0\right)\right] = f\left(x_0\right)$ |
| **性質四（線性縮放）** | $\delta\left(k\left(x-x_0\right)\right) = \dfrac{1}{\left|k\right|}\delta\left(x-x_0\right)\ \left(k\neq 0\right)$ | 令 $z = k\left(x-x_0\right)$；當 $k<0$ 時 $z$ 上下限顛倒出負號，得 $-1/k = 1/\left|k\right|$ |
| **偶函數特例** | $\delta\left(-x\right) = \delta\left(x\right)$；$\delta\left(x_0 - x\right) = \delta\left(x - x_0\right)$ | 性質四取 $k = -1$ |
| **性質五（複合函數）** | $\delta\left(f\left(x\right)\right) = \displaystyle\sum_{f\left(x_i\right)=0} \dfrac{1}{\left|f'\left(x_i\right)\right|}\delta\left(x - x_i\right)$ | 令 $z = f\left(x\right)$ 分段變換；$f'\left(x_i\right)<0$ 時翻正上下限使負號抵消，故取絕對值 |
| **驗證鐵律** | 含 $\delta$ 恆等式皆須在**任意區間 $\left[a,b\right]$ 的積分內**驗證相等 | 單點比較 $\infty = \infty$ 無意義 |

---

## 7. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 一維 $\delta$ 函數的篩選性與變數變換技巧 | 第 014 集（5-2 三維 Dirac Delta 函數 $\delta^3\left(\vec{r}-\vec{r}_0\right)$ 及其球座標／圓柱座標表示式） |
| 複合函數 $\delta\left(f\left(x\right)\right)$ 展開式 | 點電荷、面電荷、線電荷密度的數學表達（靜電學第 019–024 集），以及運動點電荷的推遲勢（Liénard-Wiechert 勢，第 149 集） |

---

## 附：本集一句話總結

> **處理任何含 Dirac Delta 函數的恆等式，只要守住「在任意積分內比較」與「令 $z = f\left(x\right)$ 變數變換（斜率為負時翻正上下限自動產生絕對值）」兩大原則，從篩選性、偶函數到一般複合展開 $\delta\left(f\left(x\right)\right) = \sum_i \frac{\delta\left(x-x_i\right)}{\left|f'\left(x_i\right)\right|}$ 皆能一以貫之。**

---

*筆記依據中興大學物理系「電磁學（一）」5-1 錄影逐字稿（whisper large-v3-turbo，57:27）與課本 Griffiths Introduction to Electrodynamics 4th Ed. §1.5.2 整理。*
