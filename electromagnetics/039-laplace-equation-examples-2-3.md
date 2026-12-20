---
course: 電磁學（一）（中興大學物理系）
episode: 39
lecture: 電磁學（一）13-3 求解 Laplace 方程之例題二、三
date: 2020-12-07（YouTube 上傳日）
video: https://youtu.be/T0PHdo0Xsyk
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §3.3.1 Example 3.4（pp. 136–138，Eqs. 3.40–3.42，Figs. 3.20–3.21）、Example 3.5（pp. 138–139，Eqs. 3.43–3.44，Fig. 3.22）（PDF pp. 155–158）
---

# 第 39 集 · 電磁學（一）13-3：分離變數法例題二（左右對稱矩形管，Griffiths Ex. 3.4）與三維例題三之兩次分離（Griffiths Ex. 3.5） [▶ 影片](https://youtu.be/T0PHdo0Xsyk)

← 上一集：[038（求解 Laplace 方程之例題一續）](038-laplace-equation-example-1-continued.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[040（例題三與球座標系中的變數分離）](040-example-3-spherical-separation.md) →

> **課程**：電磁學（一）（Electromagnetism I），國立中興大學物理學系 — 第 39 集
> **講者**：中興大學物理系教授（姓名見第 1 集待確認）
> **來源**：YouTube 錄影逐字稿（48:29，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §3.3.1 Examples 3.4–3.5（SI 單位制）
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 常見聽錯包括「偶函數」→ 偶含數／偶寒處／O函數、「$\cosh$」→ Cauch／擴許／call數／扣許、「$\tilde{B}_m$（B 眉毛／B tilde）」→ b treto／B 推頭／比N推特、「積化和差」→ 激化核差、「奇數」→ 基數、「全有界」→ 全部都有介紹、「平移不變」→ 平移不變、「矩形體」→ 繼續層体、「偏微／常微」→ 纖維／純維、「$C_1$」→ 第一、「$\frac{a}{2}$」→ 1A／1分之1A、「$V_0$」→ B0／b引、「$\pi$」→ 塊／拍／盤。板書安靜空檔（`12:50–13:45`、`25:56–26:56`、`29:50–32:46`、`39:30–40:23`）的雜訊與字幕組字樣為 whisper 靜音幻覺，正文略過。

> 這一集推進直角座標分離變數法的兩道關鍵進階例題：先完整求解**例題二（Griffiths Example 3.4）**——兩端皆有界（$x\in\left[-b, b\right]$、$y\in\left[0, a\right]$、$z$ 全無限）的矩形管，示範如何除了 $z$ 方向平移不變外，進一步善用 **$x \leftrightarrow -x$ 左右對稱性**迫使 $X\left(x\right)$ 為偶函數 $\cosh\left(kx\right)$，再以 $\tilde{B}_m \equiv B_m\cosh\left(m\pi b/a\right)$ 代換結合 $\sin$ 正交性求得只含奇數項 $2\ell-1$ 的完整級數解；接著開啟真正無法降維的**三維例題三（Griffiths Example 3.5）**（半無限長矩形金屬管），示範對三個獨立自變數 $\left(x, y, z\right)$ 進行**兩次連續分離變數**，將三維 Laplace PDE 拆解為三道獨立常微分方程與一條分離常數約束 $C_1 + C_2 = C_3$（僅兩個真正自由度）。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 例題二（Griffiths Example 3.4）：左右對稱矩形管](#1-例題二griffiths-example-34左右對稱矩形管)
  - [1.1 幾何設定、$V_0=0$ 唯一性檢驗與雙重對稱性](#11-幾何設定v_00-唯一性檢驗與雙重對稱性)
  - [1.2 分離常數符號篩選、偶函數 $\cosh$ 與線性疊加](#12-分離常數符號篩選偶函數-cosh-與線性疊加)
  - [1.3 $\tilde{B}_m$ 代換與 $\sin$ 正交性求解係數](#13-tildeb_m-代換與-sin-正交性求解係數)
- [2. 例題三（Griffiths Example 3.5）：真正三維問題的兩次分離變數](#2-例題三griffiths-example-35真正三維問題的兩次分離變數)
  - [2.1 幾何與六個邊界條件](#21-幾何與六個邊界條件)
  - [2.2 第一次分離（拆出 $Z$）與第二次分離（拆開 $X, Y$）](#22-第一次分離拆出-z與第二次分離拆開-x-y)
- [3. 一頁速查表](#3-一頁速查表)
- [4. 與後續集數的連結](#4-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本（Griffiths 4th Ed.） |
|---|---|---|
| 例題二幾何與四個邊界條件；$z$ 平移不變＋$x\leftrightarrow -x$ 左右對稱（偶函數） | [▶ 00:00](https://youtu.be/T0PHdo0Xsyk?t=0) | §3.3.1 Ex. 3.4（pp. 136–137） |
| 分離常數篩選 $C = k^2 > 0$、$\cosh$ 偶函數與疊加級數 | [▶ 06:14](https://youtu.be/T0PHdo0Xsyk?t=374) | §3.3.1 Eq. 3.41（p. 137） |
| 定義 $\tilde{B}_m$、$\sin$ 正交性積分求奇數項係數與完整定解 | [▶ 13:45](https://youtu.be/T0PHdo0Xsyk?t=825) | §3.3.1 Eq. 3.42（pp. 137–138） |
| 推薦習題 3.13–3.16；開啟三維例題三與兩次分離變數（$C_1 + C_2 = C_3$） | [▶ 28:48](https://youtu.be/T0PHdo0Xsyk?t=1728) | §3.3.1 Ex. 3.5（pp. 138–139） |

---

## 1. 例題二（Griffiths Example 3.4）：左右對稱矩形管

[▶ 00:00](https://youtu.be/T0PHdo0Xsyk?t=0)

### 1.1 幾何設定、$V_0=0$ 唯一性檢驗與雙重對稱性

- **空間區域 $\Omega$**：
  - 上下兩塊平行於 $xz$ 平面、各自接地的金屬板，位於 $y = 0$ 與 $y = a$（$y \in \left(0, a\right)$）。
  - 左右兩側在 $x = -b$ 與 $x = +b$（總寬 $2b$，$x$ 方向**全有界**）各放一條沿 $z$ 方向無限長的帶狀絕緣板，保持常數靜電勢 $V_0 \neq 0$。
  - $z$ 方向全無限（$z \in \left(-\infty, +\infty\right)$）。
- **四個 Dirichlet 邊界條件**：
  1. $V\left(x, 0, z\right) = 0$
  2. $V\left(x, a, z\right) = 0$
  3. $V\left(-b, y, z\right) = V_0$
  4. $V\left(+b, y, z\right) = V_0$
- **思考熱身（若 $V_0 = 0$）**（[▶ 02:03](https://youtu.be/T0PHdo0Xsyk?t=123)）：
  若四面邊界全為 $0$，因 Laplace 方程極值必在邊界（最大最小皆 $0$）且有唯一性定理護航，立刻猜出唯一正解 $V \equiv 0$。本題取 $V_0 \neq 0$。
- **動手前先抓出兩個對稱性**（[▶ 04:09](https://youtu.be/T0PHdo0Xsyk?t=249)）：
  1. **沿 $z$ 方向平移不變**：$V\left(x, y, z\right) = V\left(x, y\right)$，數學上立刻降為二維問題。
  2. **$x \to -x$ 左右對稱性**：左右兩板位在 $x = \pm b$ 且邊界電勢同為 $V_0$，故 $V\left(x, y\right)$ 必為 **$x$ 的偶函數**：
     $$
     V\left(-x, y\right) = V\left(x, y\right) \implies X\left(-x\right) = X\left(x\right)
     $$

### 1.2 分離常數符號篩選、偶函數 $\cosh$ 與線性疊加

[▶ 06:14](https://youtu.be/T0PHdo0Xsyk?t=374)

- 依 $\Omega$ 的矩形幾何取二維直角座標，代入分離猜解 $V\left(x, y\right) = X\left(x\right)Y\left(y\right)$ 得
  $$
  \frac{1}{X\left(x\right)}\frac{d^2 X\left(x\right)}{dx^2} = -\frac{1}{Y\left(y\right)}\frac{d^2 Y\left(y\right)}{dy^2} = C
  $$
  （因 $x \in \left[-b, b\right]$ 與 $y \in \left[0, a\right]$ 相互獨立任意取值，左右兩側必同為同一常數 $C$。）
- **討論常數 $C$ 的三種可能**：
  - 若 $C < 0$（設 $C = -k^2$）：$Y'' = k^2 Y \implies Y\left(y\right) = A e^{ky} + B e^{-ky}$；代入上下接地條件 $Y\left(0\right) = Y\left(a\right) = 0$ 得 $A = B = 0 \implies V \equiv 0$，無法滿足左右板 $V_0 \neq 0$，排除。
  - 若 $C = 0$：$Y\left(y\right) = Ay + B$；同理代入 $Y\left(0\right) = Y\left(a\right) = 0$ 得 $Y \equiv 0$，排除。
  - **故必取 $C > 0$**，令 $C = k^2$（$k > 0$）：
    - **$Y\left(y\right)$ 部分**：$Y'' = -k^2 Y$ 配合 $Y\left(0\right) = Y\left(a\right) = 0$（詳見例題一），得
      $$
      Y\left(y\right) = B\sin\left(ky\right), \qquad k = \frac{m\pi}{a} \quad \left(m = 1, 2, 3, \dots\right)
      $$
    - **$X\left(x\right)$ 部分**（[▶ 09:52](https://youtu.be/T0PHdo0Xsyk?t=592)）：$X'' = k^2 X$ 之通解為
      $$
      X\left(x\right) = D e^{kx} + F e^{-kx}
      $$
      （本題 $x$ 有界於 $\left[-b, b\right]$，不可像例題一那樣直接丟掉 $e^{kx}$！）
      改套用**偶函數對稱性** $X\left(-x\right) = X\left(x\right)$，迫使 $D = F$：
      $$
      X\left(x\right) = D\left(e^{kx} + e^{-kx}\right) = 2D\cosh\left(kx\right)
      $$
- **吸收常數並線性疊加**（[▶ 10:52](https://youtu.be/T0PHdo0Xsyk?t=652)）：
  將 $2D$ 併入 $B$；因 Laplace 方程是**齊次線性偏微分方程**，各個 $m$ 對應的特解皆可線性疊加構成一般解：
  $$
  V\left(x, y\right) = \sum_{m=1}^{\infty} B_m \cosh\left(\frac{m\pi}{a}x\right)\sin\left(\frac{m\pi}{a}y\right)
  $$

### 1.3 $\tilde{B}_m$ 代換與 $\sin$ 正交性求解係數

[▶ 13:45](https://youtu.be/T0PHdo0Xsyk?t=825)

1. **代入左右邊界條件 $x = \pm b$**：因 $\cosh$ 是偶函數，代入 $+b$ 與 $-b$ 得到**同一條方程**：
   $$
   \sum_{m=1}^{\infty} \underbrace{B_m \cosh\left(\frac{m\pi b}{a}\right)}_{\equiv\,\tilde{B}_m} \sin\left(\frac{m\pi}{a}y\right) = V_0
   $$
   講者把數值常數 $B_m\cosh\left(\frac{m\pi b}{a}\right)$ 暫且簡記為 $\tilde{B}_m$（口頭稱「$B$ 眉毛／$B$ tilde」）。
2. **利用 $\sin$ 函數族的正交性**：兩側同乘 $\sin\left(\dfrac{n\pi}{a}y\right)$（$n \in \mathbb{Z}^+$）並對 $y \in \left[0, a\right]$ 積分（假設條件配合可交換求和與積分順序，細節屬物數二／三範圍）：
   - **含級數一側**：由正交性 $\int_0^a \sin\left(\frac{n\pi}{a}y\right)\sin\left(\frac{m\pi}{a}y\right) dy = \dfrac{a}{2}\delta_{mn}$，無窮和僅存活 $m = n$ 一項：
     $$
     \sum_{m=1}^{\infty} \tilde{B}_m \int_0^a \sin\left(\frac{n\pi}{a}y\right)\sin\left(\frac{m\pi}{a}y\right) dy = \frac{a}{2}\tilde{B}_n
     $$
   - **常數 $V_0$ 一側**（[▶ 20:10](https://youtu.be/T0PHdo0Xsyk?t=1210)）：
     $$
     V_0\int_0^a \sin\left(\frac{n\pi}{a}y\right) dy = -\frac{a V_0}{n\pi}\left[\cos\left(\frac{n\pi}{a}y\right)\right]_0^a = -\frac{a V_0}{n\pi}\left[\left(-1\right)^n - 1\right]
     $$
     - 當 $n$ 為偶數：$\left(-1\right)^n - 1 = 0 \implies \tilde{B}_n = 0$。
     - 當 $n = 2\ell - 1$（$\ell = 1, 2, 3, \dots$）為奇數：$\left(-1\right)^n - 1 = -2$，故此側等於 $\dfrac{2a V_0}{\left(2\ell - 1\right)\pi}$。
3. **解出係數與最終定解**（[▶ 22:45](https://youtu.be/T0PHdo0Xsyk?t=1365)）：
   $$
   \frac{a}{2}\tilde{B}_{2\ell - 1} = \frac{2a V_0}{\left(2\ell - 1\right)\pi} \implies \tilde{B}_{2\ell - 1} = \frac{4V_0}{\left(2\ell - 1\right)\pi} \implies B_{2\ell - 1} = \frac{4V_0}{\left(2\ell - 1\right)\pi\cosh\left(\frac{\left(2\ell - 1\right)\pi b}{a}\right)}
   $$
   代回級數即得完整定解（Griffiths Eq. 3.42）：
   $$
   V\left(x, y\right) = \frac{4V_0}{\pi}\sum_{\ell=1}^{\infty} \frac{1}{2\ell - 1}\frac{\cosh\left(\frac{\left(2\ell - 1\right)\pi}{a}x\right)}{\cosh\left(\frac{\left(2\ell - 1\right)\pi}{a}b\right)}\sin\left(\frac{\left(2\ell - 1\right)\pi}{a}y\right)
   $$

- **習題進度提示**（[▶ 28:48](https://youtu.be/T0PHdo0Xsyk?t=1728)）：講完例題一、二後可演練課本 **Problems 3.13、3.14**；下週講完例題三後可演練 **Problems 3.15、3.16**。

---

## 2. 例題三（Griffiths Example 3.5）：真正三維問題的兩次分離變數

[▶ 33:18](https://youtu.be/T0PHdo0Xsyk?t=1998)

### 2.1 幾何與六個邊界條件

- **空間區域 $\Omega$**：由五個平面包圍而成的半無限矩形長管：
  $$
  \Omega = \left\{\left(x, y, z\right) \mid 0 < x < +\infty,\ 0 < y < a,\ 0 < z < b\right\}
  $$
  $x$ 方向半無限，$y, z$ 方向皆全有界——**沿任何座標軸都不再具有平移不變性**，是名副其實的三維 Laplace 問題！
- **六個 Dirichlet 邊界條件**：
  1. 下、上面：$V\left(x, 0, z\right) = 0$，$V\left(x, a, z\right) = 0$
  2. 後、前面：$V\left(x, y, 0\right) = 0$，$V\left(x, y, b\right) = 0$
  3. 無窮遠端：$\lim_{x \to +\infty} V\left(x, y, z\right) = 0$
  4. 左端面：$V\left(0, y, z\right) = V_0\left(y, z\right)$（給定已知二元函數）

### 2.2 第一次分離（拆出 $Z$）與第二次分離（拆開 $X, Y$）

[▶ 37:01](https://youtu.be/T0PHdo0Xsyk?t=2221)

尊重 $\Omega$ 的矩形體形狀，選用三維直角座標系，代入三變數分離猜解 $V\left(x, y, z\right) = X\left(x\right)Y\left(y\right)Z\left(z\right)$，兩側同除以 $XYZ$：
$$
\frac{1}{X\left(x\right)}\frac{d^2 X\left(x\right)}{dx^2} + \frac{1}{Y\left(y\right)}\frac{d^2 Y\left(y\right)}{dy^2} + \frac{1}{Z\left(z\right)}\frac{d^2 Z\left(z\right)}{dz^2} = 0
$$

1. **第一次分離（把 $z$ 與 $x, y$ 拆開）**（[▶ 40:54](https://youtu.be/T0PHdo0Xsyk?t=2454)）：
   將 $Z$ 項移到右側：
   $$
   \frac{1}{X}\frac{d^2 X}{dx^2} + \frac{1}{Y}\frac{d^2 Y}{dy^2} = -\frac{1}{Z}\frac{d^2 Z}{dz^2}
   $$
   左側僅為 $\left(x, y\right)$ 的函數，右側僅為 $z$ 的函數，而 $x, y, z$ 三個自變數相互獨立任意取值，故兩側必同為同一常數 $C_3$：
   $$
   \frac{d^2 Z}{dz^2} = -C_3 Z, \qquad \frac{1}{X}\frac{d^2 X}{dx^2} + \frac{1}{Y}\frac{d^2 Y}{dy^2} = C_3
   $$

2. **第二次分離（把 $x$ 與 $y$ 拆開）**（[▶ 43:36](https://youtu.be/T0PHdo0Xsyk?t=2616)）：
   將 $Y$ 項移至右側：
   $$
   \frac{1}{X}\frac{d^2 X}{dx^2} = C_3 - \frac{1}{Y}\frac{d^2 Y}{dy^2}
   $$
   左側僅為 $x$ 的函數、右側僅為 $y$ 的函數，且 $x, y$ 獨立任意取值，故兩側必同為同一常數 $C_1$；再令 $C_2 \equiv C_3 - C_1$，即完全拆成**三條常微分方程與一條代數約束**：
   $$
   \frac{d^2 X}{dx^2} = C_1 X, \qquad \frac{d^2 Y}{dy^2} = C_2 Y, \qquad \frac{d^2 Z}{dz^2} = -C_3 Z, \qquad \text{其中 } C_1 + C_2 = C_3
   $$
   - **關鍵提醒（自由度計算）**（[▶ 47:18](https://youtu.be/T0PHdo0Xsyk?t=2838)）：三個分離常數 $\left(C_1, C_2, C_3\right)$ 受 $C_1 + C_2 = C_3$ 限制，實際僅有**兩個真正自由度**。下週（第 40 集）將先依有界邊界解出 $Y$ 與 $Z$（定下 $C_2, C_3$），$C_1$ 隨即自動決定！

---

## 3. 一頁速查表

| 項目 | 公式 / 結論 | 備註 |
|---|---|---|
| 例題二對稱性 | $z$ 平移不變 $\to$ 2D；$x\leftrightarrow -x$ 左右對稱 $\to X\left(x\right) \propto \cosh\left(kx\right)$ | 切勿丟棄 $e^{kx}$，改用偶函數合併為 $\cosh$ |
| 例題二完整定解（Ex. 3.4） | $V\left(x, y\right) = \dfrac{4V_0}{\pi}\sum_{\ell=1}^{\infty}\dfrac{1}{2\ell-1}\dfrac{\cosh\left(\frac{\left(2\ell-1\right)\pi x}{a}\right)}{\cosh\left(\frac{\left(2\ell-1\right)\pi b}{a}\right)}\sin\left(\frac{\left(2\ell-1\right)\pi y}{a}\right)$ | 僅奇數項 $n=2\ell-1$ 存活 |
| 例題三兩次分離（Ex. 3.5） | $X'' = C_1 X$，$Y'' = C_2 Y$，$Z'' = -C_3 Z$ | 約束 $C_1 + C_2 = C_3$（僅 2 個獨立自由度） |
| 課本對應習題 | 例題一、二 $\to$ Prob. 3.13, 3.14；例題三 $\to$ Prob. 3.15, 3.16 | — |

---

## 4. 與後續集數的連結

- **例題三續解與球座標系變數分離（第 40 集）**：下週將接續由 $Y, Z$ 的齊次邊界條件定出雙重傅立葉正弦級數（含 $e^{-\gamma_{mn} x}$ 衰減項）完成例題三，並旋即切換幾何形狀，進入**球座標系下的 Laplace 方程變數分離**與第 41 集的**勒讓得多項式（Legendre polynomials）**。
