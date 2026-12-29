---
course: 理論力學（二）（中興大學物理系，林立）
episode: 63
lecture: 6-1（二粒子打靶彈性碰撞之應用）
date: —
video: https://youtu.be/01P2nfFFW4Q
notes: 課本 `Thornton & Marion` Ch. 9 §9.6 (p. 351)、§9.7 (pp. 352–354)
---

# 第 63 集 · 6-1：二粒子打靶彈性碰撞之應用 [▶ 影片](https://youtu.be/01P2nfFFW4Q)

← 上一集：[62](62-target-elastic-collision-continued.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[64](64-elastic-collision-energy-relations-application.md) →

> **課程**：理論力學（二）（Classical Mechanics II），國立中興大學物理系 — 第 63 集
> **講者**：林立教授
> **來源**：YouTube 錄影逐字稿（51:47，whisper large-v3-turbo）＋ 黑板影格核對 ＋ 課本 `Thornton & Marion`（5th ed.）§§9.6–9.7, pp. 351–354
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「靶粒子」聽成「把粒子」、「打靶」聽成「打把」、「質心系」聽成「直行系／執行系／直星系／執行器」、「初態／末態」聽成「出態／莫泰／墨泰」、「初動能／末動能」聽成「出動能／莫動能／磨動能」、「$\zeta$」聽成「θ／Z／普斯一／普性」、「$\psi$」聽成「普C／PoC／ωc」、「$\vec v_{1i}, \vec v_{1f}$」聽成「VEI、VEF」、「$\tan\psi$」聽成「Tangent to C」、「量綱」聽成「量剛」、「半角公式」聽成「半角公式」等。04:15–11:10、14:35–16:39、18:20–21:30、25:30–26:55、28:00–30:20、32:30–33:20、34:30–36:14、38:00–41:05、43:45–45:00、47:15–48:45 為擦寫黑板空檔，字幕出現雜訊，略過。以下正文依黑板影格還原，不再逐處標註。

> 本集先補完**靶粒子的實驗室反衝角** $\zeta = \frac{\pi - \theta}{2}$（證明靶在任何質量比下都不會往後「反彈」，$0 \le \zeta \le \frac{\pi}{2}$），再系統推導二粒子打靶彈性碰撞應用所需的一系列**動能關係式**：從初態與末態的質心系內動能 $KE_i', KE_{1f}', KE_{2f}'$，一路攻克冗長的向量內積代數，導出實驗室系子彈末動能 $KE_{1f}\left(\theta\right)$ 以及完全由實驗室觀測量表達的靶粒子末動能 $KE_{2f}\left(\zeta\right) = \frac{4m_1 m_2}{\left(m_1 + m_2\right)^2}\cos^2\zeta \cdot KE_i$。

---

## 目錄

- [0. 這堂課怎麼進行](#0-這堂課怎麼進行)
- [1. 靶粒子的實驗室反衝角](#1-靶粒子的實驗室反衝角)
- [2. 初態與末態的質心系動能公式](#2-初態與末態的質心系動能公式)
  - [2.1 初態總動能與內動能](#21-初態總動能與內動能)
  - [2.2 末態總動能與質心系各粒子末動能](#22-末態總動能與質心系各粒子末動能)
- [3. 實驗室系的末態動能公式](#3-實驗室系的末態動能公式)
  - [3.1 子彈末動能的完整推導](#31-子彈末動能的完整推導)
  - [3.2 靶粒子末動能與實驗預測](#32-靶粒子末動能與實驗預測)
- [4. 一頁速查表](#4-一頁速查表)
- [5. 與後續集數的連結](#5-與後續集數的連結)

---

## 0. 這堂課怎麼進行

| 階段 | 影片時間 | 核心內容 | 對應課本（Thornton & Marion 5th ed.） |
|---|---|---|---|
| 靶粒子散射角 $\zeta$ 與 $\theta$ | [▶ 00:00](https://youtu.be/01P2nfFFW4Q?t=0) | 由等腰三角形得 $\zeta = \frac{\pi}{2} - \frac{\theta}{2} \in \left[0, \frac{\pi}{2}\right]$，靶絕不反彈 | §9.6 Eq. (9.74) (p. 351) |
| 打靶碰撞應用與初態動能 | [▶ 02:40](https://youtu.be/01P2nfFFW4Q?t=160) | 物理應用背景（對撞 vs 打靶）；$KE_i' = \frac{1}{2}\mu\lvert\vec v_{\text{相對}}\rvert^2 = \frac{m_2}{m_1+m_2}KE_i$ | §9.7 Eqs. (9.78)–(9.79) (p. 352) |
| 質心系各粒子末動能 | [▶ 16:39](https://youtu.be/01P2nfFFW4Q?t=999) | $KE_{1f}' = \left(\frac{m_2}{m_1+m_2}\right)^2 KE_i$、$KE_{2f}' = \frac{m_1 m_2}{\left(m_1+m_2\right)^2} KE_i$（量綱檢驗） | §9.7 Eqs. (9.80)–(9.81) (p. 353) |
| 實驗室系子彈末動能 $KE_{1f}$ | [▶ 24:28](https://youtu.be/01P2nfFFW4Q?t=1468) | 由 $\vec v_{1f}{}' = \vec v_{1f} - \vec V_{CM}$ 平方展開並消去 $\psi$，得 $KE_{1f}\left(\theta\right)$ | §9.7 Eqs. (9.82)–(9.87a) (pp. 353–354) |
| 實驗室系靶末動能 $KE_{2f}$ | [▶ 48:45](https://youtu.be/01P2nfFFW4Q?t=2925) | $KE_{2f} = KE_i - KE_{1f}$，半角公式換成 $\zeta$，得實驗室可用預測式 | §9.7 Eq. (9.88) (p. 354) |

> **符號對照**：沿用[第 60 集](60-two-particle-elastic-collision.md)速度與角度符號（實驗室系子彈散射角 $\psi$、靶反衝角 $\zeta$；質心系散射角 $\theta$ 與 $\pi - \theta$）。動能記為 $KE$（課本記為 $T$）：$KE_i$（初態實驗室總動能，課本 $T_0$）、$KE_i'$（初態質心系總動能／內動能，課本 $T_0'$）、$KE_{1f}, KE_{2f}$（末態實驗室動能，課本 $T_1, T_2$）、$KE_{1f}', KE_{2f}'$（末態質心系動能，課本 $T_1', T_2'$）。

---

## 1. 靶粒子的實驗室反衝角

[▶ 00:00](https://youtu.be/01P2nfFFW4Q?t=0)

前兩集聚焦於子彈粒子的散射角 $\psi$ 與 $\theta$ 的關係，現在補齊**靶粒子**在實驗室系中的反衝角 $\zeta$ 與質心系角度 $\pi - \theta$ 的關係（注意此推導對**任意質量比 $m_1, m_2$ 皆成立**，不限 $m_1 = m_2$！）：

1. 因為是**彈性碰撞**，質心系靶的末速率等於初速率：$\lvert\vec v_{2f}{}'\rvert = \lvert\vec v_{2i}{}'\rvert$；
2. 因為是**打靶碰撞**（$\vec v_{2i} = \vec 0$），$\lvert\vec v_{2i}{}'\rvert = \lvert\vec V_{CM}\rvert$。

因此 $\lvert\vec v_{2f}{}'\rvert = \lvert\vec V_{CM}\rvert$，向量三角形 $\vec v_{2f} = \vec v_{2f}{}' + \vec V_{CM}$ **永遠是一個等腰三角形**！兩底角皆為 $\zeta$，外角為 $\pi - \theta$：

$$
\zeta + \zeta = \pi - \theta \quad\Longrightarrow\quad \boxed{\zeta = \frac{\pi}{2} - \frac{\theta}{2}}
$$

因為質心系散射角滿足 $0 \le \theta \le \pi$，代入即得

$$
\boxed{0 \le \zeta \le \frac{\pi}{2}}
$$

**物理結論**：在實驗室參考系中，靜止的靶粒子被撞之後，其飛出方向永遠不會超過 $90^\circ$——也就是**靶粒子絕不會往子彈來的方向「反彈」**（對應課本 Eq. (9.74), p. 351）。

> **黑板符號筆誤註記**：影片 00:50–02:30 第一塊黑板上，老師一時將靶的實驗室反衝角誤寫成 $\psi$（與子彈散射角同字），但 02:40 口頭已說回「$\zeta$」，且本集最後一塊黑板（50:21）也正確使用 $\zeta$；本筆記統一記為 $\zeta$ 以與第 60–62 集保持一致。

---

## 2. 初態與末態的質心系動能公式

> 【口頭】[▶ 02:40](https://youtu.be/01P2nfFFW4Q?t=160) 進入應用前老師重申：粒子碰撞實驗是物理學探索基本粒子與交互作用力的核心（甚至唯一）手段。現代因加速技術成熟，為追求能量經濟性多採**對撞實驗**；早年技術有限則以**打靶實驗**為主。以下推導打靶彈性碰撞的動能關係式。

### 2.1 初態總動能與內動能

[▶ 11:13](https://youtu.be/01P2nfFFW4Q?t=673)

在初態（$t \to -\infty$），因為是打靶（$\vec v_{2i} = \vec 0$），實驗室系的系統初始總動能全由子彈提供（課本 Eq. (9.78), p. 352）：

$$
KE_i = KE_{1i} = \frac{1}{2}m_1\lvert\vec v_{1i}\rvert^2
$$

在**質心系**中，系統初始總動能 $KE_i'$ 即為系統的**內動能**。代入打靶質心速度 $\vec V_{CM} = \dfrac{m_1}{m_1 + m_2}\vec v_{1i}$ 及兩粒子質心系初速度 $\vec v_{1i}{}' = \dfrac{m_2}{m_1 + m_2}\vec v_{1i}$、$\vec v_{2i}{}' = -\dfrac{m_1}{m_1 + m_2}\vec v_{1i}$：

$$
\begin{aligned}
KE_i' &= \frac{1}{2}m_1\lvert\vec v_{1i}{}'\rvert^2 + \frac{1}{2}m_2\lvert\vec v_{2i}{}'\rvert^2 \\
&= \frac{1}{2}m_1\left(\frac{m_2}{m_1 + m_2}\right)^2\lvert\vec v_{1i}\rvert^2 + \frac{1}{2}m_2\left(\frac{m_1}{m_1 + m_2}\right)^2\lvert\vec v_{1i}\rvert^2 \\
&= \frac{1}{2}\frac{m_1 m_2}{m_1 + m_2}\lvert\vec v_{1i}\rvert^2 = \frac{1}{2}\mu\lvert\vec v_{\text{相對}}\rvert^2
\end{aligned}
$$

（在折合質量系裡原點固定於 $m_2$，相對初速 $\vec v_{\text{相對}} = \vec v_{1i} - \vec v_{2i} = \vec v_{1i}$，完全自洽！）將上式改以 $KE_i = \frac{1}{2}m_1\lvert\vec v_{1i}\rvert^2$ 表達（課本 Eq. (9.79), p. 352）：

$$
\boxed{KE_i' = \frac{m_2}{m_1 + m_2}\,KE_i < KE_i}
$$

**理當如此**：系統總動能等於「質心動能 $+$ 內動能」，內動能 $KE_i'$ 必然小於實驗室總動能 $KE_i$，差額 $\dfrac{m_1}{m_1 + m_2}KE_i = \dfrac{1}{2}\left(m_1 + m_2\right)\lvert\vec V_{CM}\rvert^2$ 正是質心的動能。

---

### 2.2 末態總動能與質心系各粒子末動能

[▶ 16:39](https://youtu.be/01P2nfFFW4Q?t=999)

在末態（$t \to +\infty$），因屬**彈性碰撞**且孤立系統質心動能守恆，實驗室總動能與質心系總動能（內動能）各自守恆：

$$
KE_f = KE_i, \qquad KE_f' = KE_i' = \frac{m_2}{m_1 + m_2}\,KE_i
$$

接著分別計算質心系中**子彈**與**靶粒子**各自的末動能（利用彈性條件 $\lvert\vec v_{1f}{}'\rvert = \lvert\vec v_{1i}{}'\rvert$、$\lvert\vec v_{2f}{}'\rvert = \lvert\vec v_{2i}{}'\rvert$，對應課本 Eqs. (9.80)–(9.81), p. 353）[▶ 21:36](https://youtu.be/01P2nfFFW4Q?t=1296)：

- **子彈（質心系末動能）**：
  $$
  KE_{1f}' = \frac{1}{2}m_1\lvert\vec v_{1f}{}'\rvert^2 = \frac{1}{2}m_1\lvert\vec v_{1i}{}'\rvert^2 = \frac{1}{2}m_1\left(\frac{m_2}{m_1 + m_2}\right)^2\lvert\vec v_{1i}\rvert^2 = \boxed{\left(\frac{m_2}{m_1 + m_2}\right)^2 KE_i}
  $$

- **靶粒子（質心系末動能）**：
  $$
  KE_{2f}' = \frac{1}{2}m_2\lvert\vec v_{2f}{}'\rvert^2 = \frac{1}{2}m_2\lvert\vec v_{2i}{}'\rvert^2 = \frac{1}{2}m_2\left(\frac{m_1}{m_1 + m_2}\right)^2\lvert\vec v_{1i}\rvert^2 = \boxed{\frac{m_1 m_2}{\left(m_1 + m_2\right)^2}\,KE_i}
  $$

> **量綱驗算示範**[▶ 23:13](https://youtu.be/01P2nfFFW4Q?t=1393)：黑板寫到 $KE_{2f}'$ 最後一行時，老師一度把分母漏寫平方成 $\frac{m_1 m_2}{m_1 + m_2}KE_i$，隨即用**量綱檢查**一眼抓包（分母沒平方會多出一個質量量綱 $M$），立刻補上平方 $\left(m_1 + m_2\right)^2$！也可順手驗算兩者相加：$KE_{1f}' + KE_{2f}' = \frac{m_2\left(m_2 + m_1\right)}{\left(m_1 + m_2\right)^2}KE_i = \frac{m_2}{m_1 + m_2}KE_i = KE_f'$，絲毫不差。

---

## 3. 實驗室系的末態動能公式

### 3.1 子彈末動能的完整推導

[▶ 24:28](https://youtu.be/01P2nfFFW4Q?t=1468)

實驗儀器架設在實驗室參考系中，因此最終必須把子彈與靶的末動能換回**實驗室參考系**。

**第一步：建立 $\lvert\vec v_{1f}\rvert^2$ 與 $\psi$ 的餘弦關係**[▶ 26:56](https://youtu.be/01P2nfFFW4Q?t=1616)

從速度變換 $\vec v_{1f}{}' = \vec v_{1f} - \vec V_{CM}$ 出發（而非用 $\vec v_{1f} = \vec v_{1f}{}' + \vec V_{CM}$ 直接平方，後見之明這樣展開成 $\psi$ 較方便），兩邊取自身內積：

$$
\lvert\vec v_{1f}{}'\rvert^2 = \left(\vec v_{1f} - \vec V_{CM}\right)\cdot\left(\vec v_{1f} - \vec V_{CM}\right) = \lvert\vec v_{1f}\rvert^2 + \lvert\vec V_{CM}\rvert^2 - 2\vec v_{1f}\cdot\vec V_{CM}
$$

移項解出 $\lvert\vec v_{1f}\rvert^2$，並代入 $\vec v_{1f}\cdot\vec V_{CM} = \lvert\vec v_{1f}\rvert\lvert\vec V_{CM}\rvert\cos\psi$：

$$
\lvert\vec v_{1f}\rvert^2 = \lvert\vec v_{1f}{}'\rvert^2 - \lvert\vec V_{CM}\rvert^2 + 2\lvert\vec v_{1f}\rvert\lvert\vec V_{CM}\rvert\cos\psi
$$

代入 $KE_{1f} = \dfrac{1}{2}m_1\lvert\vec v_{1f}\rvert^2 = \dfrac{\lvert\vec v_{1f}\rvert^2}{\lvert\vec v_{1i}\rvert^2}\,KE_i$（對應課本 Eqs. (9.82)–(9.83), p. 353）[▶ 36:14](https://youtu.be/01P2nfFFW4Q?t=2174)：

$$
KE_{1f} = KE_i\left[\frac{\lvert\vec v_{1f}{}'\rvert^2}{\lvert\vec v_{1i}\rvert^2} - \frac{\lvert\vec V_{CM}\rvert^2}{\lvert\vec v_{1i}\rvert^2} + 2\frac{\lvert\vec v_{1f}\rvert\lvert\vec V_{CM}\rvert}{\lvert\vec v_{1i}\rvert^2}\cos\psi\right]
$$

前兩項直接代入速率比值 $\dfrac{\lvert\vec v_{1f}{}'\rvert}{\lvert\vec v_{1i}\rvert} = \dfrac{m_2}{m_1 + m_2}$、$\dfrac{\lvert\vec V_{CM}\rvert}{\lvert\vec v_{1i}\rvert} = \dfrac{m_1}{m_1 + m_2}$（課本 Eq. (9.84)）：

$$
\frac{\lvert\vec v_{1f}{}'\rvert^2}{\lvert\vec v_{1i}\rvert^2} - \frac{\lvert\vec V_{CM}\rvert^2}{\lvert\vec v_{1i}\rvert^2} = \frac{m_2^2 - m_1^2}{\left(m_1 + m_2\right)^2}
$$

**第二步：化簡第三項（消去 $\lvert\vec v_{1f}\rvert$ 與 $\psi$）**[▶ 41:07](https://youtu.be/01P2nfFFW4Q?t=2467)

利用[第 62 集](62-target-elastic-collision-continued.md)由幾何三角形得到的兩個關係式：
1. $\lvert\vec v_{1f}\rvert\sin\psi = \lvert\vec v_{1f}{}'\rvert\sin\theta \implies \lvert\vec v_{1f}\rvert = \lvert\vec v_{1f}{}'\rvert\dfrac{\sin\theta}{\sin\psi}$；
2. $\tan\psi = \dfrac{\sin\theta}{\cos\theta + \frac{m_1}{m_2}} \implies \dfrac{\sin\theta}{\tan\psi} = \cos\theta + \dfrac{m_1}{m_2}$。

代入第三項（課本 Eqs. (9.85)–(9.86), p. 353）：

$$
\frac{\lvert\vec v_{1f}\rvert\lvert\vec V_{CM}\rvert}{\lvert\vec v_{1i}\rvert^2}\cos\psi
= \frac{\lvert\vec v_{1f}{}'\rvert\lvert\vec V_{CM}\rvert}{\lvert\vec v_{1i}\rvert^2}\cdot\frac{\sin\theta\cos\psi}{\sin\psi}
= \frac{m_1 m_2}{\left(m_1 + m_2\right)^2}\cdot\frac{\sin\theta}{\tan\psi}
= \frac{m_1 m_2}{\left(m_1 + m_2\right)^2}\left(\cos\theta + \frac{m_1}{m_2}\right)
$$

**第三步：合併整理**[▶ 45:01](https://youtu.be/01P2nfFFW4Q?t=2701)

代回 $KE_{1f}$ 並提出公因式 $\dfrac{1}{\left(m_1 + m_2\right)^2}$：

$$
\begin{aligned}
KE_{1f} &= \frac{KE_i}{\left(m_1 + m_2\right)^2}\left[m_2^2 - m_1^2 + 2m_1 m_2\left(\frac{m_1}{m_2} + \cos\theta\right)\right] \\
&= \frac{KE_i}{\left(m_1 + m_2\right)^2}\left[m_1^2 + m_2^2 + 2m_1 m_2\cos\theta\right] \\
&= \frac{KE_i}{\left(m_1 + m_2\right)^2}\left[\left(m_1 + m_2\right)^2 - 2m_1 m_2\left(1 - \cos\theta\right)\right]
\end{aligned}
$$

即得（對應課本 Eq. (9.87a), p. 354）：

$$
\boxed{KE_{1f} = \left[1 - \frac{2m_1 m_2}{\left(m_1 + m_2\right)^2}\left(1 - \cos\theta\right)\right]KE_i}
$$

檢驗合理性：括號內明顯小於等於 $1$（碰撞後子彈把部分動能交給靶，$KE_{1f} \le KE_i$）。不過老師提醒：**這個式子目前還不夠實用**，因為裡面仍留著質心系散射角 $\theta$，尚未完全改寫成實驗室觀測量 $\psi$（此部分留待下一集完成）。

---

### 3.2 靶粒子末動能與實驗預測

[▶ 48:45](https://youtu.be/01P2nfFFW4Q?t=2925)

求靶粒子在實驗室系的末動能 $KE_{2f}$ 則極為順手！利用**彈性碰撞**的實驗室動能守恆 $KE_f = KE_i$（非彈性碰撞不能這麼做）：

$$
KE_{2f} = KE_f - KE_{1f} = KE_i - KE_{1f} = \frac{2m_1 m_2}{\left(m_1 + m_2\right)^2}\left(1 - \cos\theta\right)KE_i
$$

利用三角半角公式 $1 - \cos\theta = 2\sin^2\left(\dfrac{\theta}{2}\right)$，再代入第 1 節的 $\zeta = \dfrac{\pi}{2} - \dfrac{\theta}{2}$（故 $\sin\left(\dfrac{\theta}{2}\right) = \cos\zeta$），即得（對應課本 Eq. (9.88), p. 354）：

$$
\boxed{KE_{2f} = \frac{4m_1 m_2}{\left(m_1 + m_2\right)^2}\sin^2\left(\frac{\theta}{2}\right)KE_i = \frac{4m_1 m_2}{\left(m_1 + m_2\right)^2}\cos^2\zeta \cdot KE_i \qquad \left(0 \le \zeta \le \frac{\pi}{2}\right)}
$$

**立即可用於實驗預測**[▶ 50:40](https://youtu.be/01P2nfFFW4Q?t=3040)：此式中的所有物理量——入射總動能 $KE_i$、靶反衝角 $\zeta$、質量 $m_1, m_2$——**全都是實驗室參考系可直接設定或量測的量**！因此只要量得靶的反衝角 $\zeta$，就能直接預測（或反推驗證）靶粒子帶走的動能 $KE_{2f}$。

---

## 4. 一頁速查表

| 項目 | 核心公式或結論 | 關鍵推導 / 物理意義 |
|---|---|---|
| 靶粒子實驗室反衝角 | $\zeta = \dfrac{\pi}{2} - \dfrac{\theta}{2} \in \left[0, \dfrac{\pi}{2}\right]$ | $\lvert\vec v_{2f}{}'\rvert = \lvert\vec V_{CM}\rvert$ 構成等腰三角形；靶絕不反彈 |
| 初態質心系內動能 | $KE_i' = \dfrac{1}{2}\mu\lvert\vec v_{\text{相對}}\rvert^2 = \dfrac{m_2}{m_1 + m_2}\,KE_i$ | 總動能 $=$ 質心動能 $+$ 內動能，故 $KE_i' < KE_i$ |
| 質心系末動能 | $KE_{1f}' = \left(\dfrac{m_2}{m_1 + m_2}\right)^2 KE_i$，$KE_{2f}' = \dfrac{m_1 m_2}{\left(m_1 + m_2\right)^2}\,KE_i$ | 彈性碰撞質心速率不變；兩者之和等於 $KE_i'$ |
| 實驗室系子彈末動能（含 $\theta$） | $KE_{1f} = \left[1 - \dfrac{2m_1 m_2}{\left(m_1 + m_2\right)^2}\left(1 - \cos\theta\right)\right]KE_i$ | 由 $\lvert\vec v_{1f}{}'\rvert^2 = \lvert\vec v_{1f} - \vec V_{CM}\rvert^2$ 與 $\tan\psi$ 化簡 |
| 實驗室系靶末動能（全 LAB 量） | $KE_{2f} = \dfrac{4m_1 m_2}{\left(m_1 + m_2\right)^2}\cos^2\zeta \cdot KE_i$ | $KE_i - KE_{1f}$ 配合半角公式與 $\sin\left(\frac{\theta}{2}\right) = \cos\zeta$ |

---

## 5. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 將 $KE_{1f}\left(\theta\right)$ 改寫成只含實驗室角 $\psi$ 的公式 | [第 64 集（6-2）](64-elastic-collision-energy-relations-application.md)：二粒子打靶彈性碰撞之應用（續）——推導 $KE_{1f}\left(\psi\right)$、分析未知靶成分的實驗應用與非彈性碰撞簡介 |
| 碰撞動力學與角度轉換 | 第 65–66 集（6-3、7-1）：微分散射截面 |

---

## 附：本集一句話總結

> **在二粒子打靶彈性碰撞中，等腰三角形保證靶的反衝角永不超過 $90^\circ$（$\zeta = \frac{\pi - \theta}{2}$）；透過質心系與實驗室系的速度轉換，可將子彈與靶的末動能全面寫成初動能 $KE_i$ 的比例，其中靶動能 $KE_{2f} = \frac{4m_1 m_2}{\left(m_1 + m_2\right)^2}\cos^2\zeta \cdot KE_i$ 已能直接對照實驗室量測。**

---

*筆記依據林立教授「理論力學（二）」6-1 錄影逐字稿（whisper large-v3-turbo，51:47）、黑板影格核對與課本 `Thornton & Marion`（5th ed.）§§9.6–9.7 整理。*
