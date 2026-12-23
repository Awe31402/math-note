---
course: 理論力學（一）（中興大學物理系，林立）
episode: 23
lecture: 8-1（台階型與脈衝型外力）
date: —
video: https://youtu.be/h_Sf0yyq688
notes: 課本 `Thornton & Marion` Ch. 3 §3.9 Eqs. (3.96)–(3.109) (pp. 129–133)
---

# 第 23 集 · 8-1：台階型與脈衝型外力下的次阻尼簡諧振子 [▶ 影片](https://youtu.be/h_Sf0yyq688)

← 上一集：[22 共振的應用](22-applications-of-resonance.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[24](24-arbitrary-driving-force-and-causality.md) →

> **課程**：理論力學（一）（Classical Mechanics I），國立中興大學物理系 — 第 23 集
> **講者**：林立教授
> **來源**：YouTube 錄影逐字稿（56:08，whisper large-v3-turbo）＋ 黑板影格核對 ＋ 課本 `Thornton & Marion`（5th ed.）§3.9, pp. 129–133
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「簡諧振子」聽成「剪辭證子／簡諧認定／解析震子／剪血症子」、「次阻尼」聽成「自助您／次主因／次主名」、「線性疊加」聽成「現性別加／欠性閉嘎／現性變加」、「脈衝」聽成「慢充／邁充」、「台階」聽成「上台階／下台階」、「$\theta\left(t - t_0\right)$」聽成「theta of t-70」、「$\Delta t$」聽成「吊塔T／標卡地／表達T」、「$0^+$」聽成「零正／臨正／林鄭／聯合／靈症」、「暫態解」聽成「戰臺體／站態解」、「齊次／非齊次」聽成「其次／非其詞」、「時間平移不變」聽成「時間平易不變」、「定解」聽成「定節」、「泰勒展開式」聽成「態度展開式／太陽展開」、「和差化積」聽成「核查化極／核x化基」。以下正文皆已依黑板影格還原，不再逐處標註。另外 `20:37–21:31`、`23:10–24:53`、`26:50–29:21`、`31:33–34:53`、`37:40–39:35`、`40:40–42:31`、`47:15–48:13` 與 `50:15–53:02` 為擦黑板與抄寫長式的空檔，字幕出現雜訊幻覺，略過。

> 進入第三章《一維簡諧振子》的壓軸主題：**在次阻尼條件下，不用 Fourier 變換或 Laplace 變換，如何靠「時域上的脈衝拆解＋線性疊加」直接求出任意外力 $a\left(t\right)$ 的精確響應**（這條路線最後會導出極為重要的**格林函數**）。本集完成三步走路線的前兩步：先定義單位台階函數 $\theta\left(t - t_0\right)$ 並求得台階型外力 $a\,\theta\left(t - t_0\right)$ 的完整分段定解；再利用「單一脈衝 $=$ 上台階 $+$ 錯位下台階」的線性疊加直接寫出脈衝外力的三段定解，發現穩態常數項完全消去、只剩衰減項；最後提前展開窄脈衝極限（$\Delta t \to 0^+$）的三角差角與泰勒級數，為下一集推導脈衝響應與任意外力積分做好準備。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 總體策略：任意外力 $\to$ 脈衝 $\to$ 台階（三步走）](#1-總體策略任意外力-to-脈衝-to-台階三步走)
  - [1.1 單位台階函數](#11-單位台階函數)
- [2. 第一步：台階型外力的定解](#2-第一步台階型外力的定解)
  - [2.1 靜止初始條件與時間平移通解](#21-靜止初始條件與時間平移通解)
  - [2.2 求解係數 $A_1, A_2$ 與完整分段定解](#22-求解係數-a_1-a_2-與完整分段定解)
- [3. 第二步：單一脈衝外力的三段定解](#3-第二步單一脈衝外力的三段定解)
- [4. 提前取窄脈衝極限的整理與泰勒展開](#4-提前取窄脈衝極限的整理與泰勒展開)
  - [4.1 穩態項相消與三角差角整理](#41-穩態項相消與三角差角整理)
  - [4.2 代入小量 $\Delta t$ 的泰勒展開式（下集續整）](#42-代入小量-delta-t-的泰勒展開式下集續整)
- [5. 一頁速查表](#5-一頁速查表)
- [6. 與後續集數的連結](#6-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本（Thornton & Marion 5th ed.） |
|---|---|---|
| 任意外力拆成窄脈衝 $\to$ 台階之三步走與 $\theta\left(t - t_0\right)$ | [▶ 00:00](https://youtu.be/h_Sf0yyq688?t=0) | §3.9 Eqs. (3.96)–(3.101), Fig. 3-21 (pp. 129–131) |
| 第一步：台階型外力 $a\,\theta\left(t - t_0\right)$ 的通解與係數 $A_1, A_2$ | [▶ 07:59](https://youtu.be/h_Sf0yyq688?t=479) | §3.9 Eqs. (3.102)–(3.105) (p. 131) |
| 第二步：單一脈衝外力（寬度 $\Delta t$、高度 $a$）的三段定解 | [▶ 29:22](https://youtu.be/h_Sf0yyq688?t=1762) | §3.9 Eq. (3.108) (p. 132) |
| 提前做 $\Delta t \to 0^+$：穩態項相消、差角展開與泰勒展開 | [▶ 39:36](https://youtu.be/h_Sf0yyq688?t=2376) | §3.9 Eq. (3.109) (p. 133) |

> 符號對照：課本 §3.9 將高度為 $a$ 的台階函數記為 $H\left(t_0\right)$、脈衝寬度記為 $\tau = t_1 - t_0$；林立教授課堂以 $\theta\left(t - t_0\right)$ 表示**單位高度**的台階函數（故外力寫成 $a\,\theta\left(t - t_0\right)$），脈衝寬度記為 $\Delta t$。

---

## 1. 總體策略：任意外力 $\to$ 脈衝 $\to$ 台階（三步走）

[▶ 00:00](https://youtu.be/h_Sf0yyq688?t=0)

考慮**次阻尼**（$0 < \beta < \omega_0$，特別是可發生共振的區間）一維簡諧振子在**任意**外在驅迫力 $a\left(t\right) \equiv \frac{F\left(t\right)}{m}$ 下的運動方程：

$$
\ddot{x} + 2\beta\dot{x} + \omega_0^2 x = a\left(t\right)
$$

有別於第 19 集介紹的 Fourier 級數／變換與 Laplace 變換，本講走一條同樣**充分利用非齊次線性疊加性**、最終引出**格林函數（Green's function）**的新路線：

1. **積分分割直覺**：把任意曲線 $a\left(t\right)$ 像黎曼積分那樣細分為許多寬度為 $\Delta t$ 的長方形窄**脈衝（impulse）**之疊加（最後取 $\Delta t \to 0^+$ 極限）；
2. **脈衝拆成兩階梯**：單一個在 $\left[t_0, t_0 + \Delta t\right]$ 內高度為 $a$ 的脈衝，恰好等於「在 $t_0$ 上升 $+a$ 的**上台階**」加上「在 $t_0 + \Delta t$ 下降 $-a$ 的**下台階**」；
3. **三步走（或四步走）**：
   - **第一步**：先求單一上台階 $a\,\theta\left(t - t_0\right)$ 的定解；
   - **第二步**：由線性疊加直接拼出寬度 $\Delta t$ 單一脈衝的定解；
   - **第三步**：把各窄脈衝的解疊加起來並取 $\Delta t \to 0^+$ 極限，得任意外力 $a\left(t\right)$ 之解。

### 1.1 單位台階函數

[▶ 05:17](https://youtu.be/h_Sf0yyq688?t=317)

固定參數 $t_0$，定義單位台階函數（Heaviside step function）$\theta\left(t - t_0\right)$ 為：

$$
\theta\left(t - t_0\right) \equiv \begin{cases}
0, & t < t_0, \\
1, & t > t_0.
\end{cases}
$$

（課堂留簡單練習：驗證 $\frac{d}{dt}\theta\left(t - t_0\right) = \delta\left(t - t_0\right)$，與 Dirac delta 函數相連。）

---

## 2. 第一步：台階型外力的定解

[▶ 07:59](https://youtu.be/h_Sf0yyq688?t=479)

### 2.1 靜止初始條件與時間平移通解

求解方程 $\ddot{x} + 2\beta\dot{x} + \omega_0^2 x = a\,\theta\left(t - t_0\right)$。為純粹觀察振子對外來刺激的「反應（response）」，設定**在刺激到達（$t = t_0$）之前系統完全靜止於原點**：

$$
x\left(t\right) = 0 \quad \left(t < t_0\right) \quad\Longrightarrow\quad \text{在 } t = t_0 \text{ 處的初始條件：}\; x\left(t_0\right) = 0, \quad \dot{x}\left(t_0\right) = 0
$$

【口頭】為何這裡**不把暫態解扔掉**？（[▶ 10:34](https://youtu.be/h_Sf0yyq688?t=634)）因為有限寬度脈衝外力並不持續驅動，暫態反應正是我們要追蹤的核心行為！

對於 $t > t_0$，方程即 $\ddot{x} + 2\beta\dot{x} + \omega_0^2 x = a$（常數）：
- **齊次通解**：因為現在初始時刻是 $t_0$（而非 $0$），依**時間平移不變性**，把次阻尼通解中的 $t$ 全部改寫為 $t - t_0$（係數改記為 $A_1, A_2$，$\omega_1 = \sqrt{\omega_0^2 - \beta^2} > 0$）；
- **常數特解**：肉眼直接讀出 $x_{\text{特}} = \frac{a}{\omega_0^2}$。

故 $t > t_0$ 的通解為（`Thornton & Marion` Eq. (3.103), p. 131）：

$$
x\left(t\right) = e^{-\beta\left(t - t_0\right)}\left[A_1\cos\omega_1\left(t - t_0\right) + A_2\sin\omega_1\left(t - t_0\right)\right] + \frac{a}{\omega_0^2} \qquad \left(t > t_0\right)
$$

### 2.2 求解係數 $A_1, A_2$ 與完整分段定解

[▶ 14:50](https://youtu.be/h_Sf0yyq688?t=890)

1. **代入第一初始條件 $x\left(t_0\right) = 0$**：
   $$
   0 = e^0\left(A_1\cdot 1 + A_2\cdot 0\right) + \frac{a}{\omega_0^2} \quad\Longrightarrow\quad A_1 = -\frac{a}{\omega_0^2}
   $$
2. **先對 $x\left(t\right)$ 求一次導數**（常數特解微分為 $0$，[▶ 15:50](https://youtu.be/h_Sf0yyq688?t=950)）：
   $$
   \begin{aligned}
   \dot{x}\left(t\right)
   &= e^{-\beta\left(t - t_0\right)}\Big\{\left[-\beta\cos\omega_1\left(t - t_0\right) - \omega_1\sin\omega_1\left(t - t_0\right)\right]A_1 \\
   &\qquad\qquad\qquad + \left[-\beta\sin\omega_1\left(t - t_0\right) + \omega_1\cos\omega_1\left(t - t_0\right)\right]A_2\Big\}
   \end{aligned}
   $$
3. **代入第二初始條件 $\dot{x}\left(t_0\right) = 0$**：
   $$
   0 = -\beta A_1 + \omega_1 A_2 \quad\Longrightarrow\quad A_2 = \frac{\beta}{\omega_1}A_1 = -\frac{a\beta}{\omega_0^2\omega_1}
   $$

代入 $A_1, A_2$ 並提出公因數 $\frac{a}{\omega_0^2}$，補上 $t < t_0$ 的區間，得台階型外力的**完整定解**（[▶ 24:54](https://youtu.be/h_Sf0yyq688?t=1494)；`Thornton & Marion` Eq. (3.105), p. 131）：

$$
\boxed{x\left(t\right) = \begin{cases}
0, & t < t_0, \\[6pt]
\dfrac{a}{\omega_0^2}\left[1 - e^{-\beta\left(t - t_0\right)}\cos\omega_1\left(t - t_0\right) - \dfrac{\beta}{\omega_1}e^{-\beta\left(t - t_0\right)}\sin\omega_1\left(t - t_0\right)\right], & t > t_0.
\end{cases}}
$$

（註：$t \to +\infty$ 時衰減項消失，振子最終平衡位置移至 $x = \frac{a}{\omega_0^2} = \frac{F_0}{k}$，完全合乎虎克定律。）

---

## 3. 第二步：單一脈衝外力的三段定解

[▶ 29:22](https://youtu.be/h_Sf0yyq688?t=1762)

考慮在 $\left[t_0, t_0 + \Delta t\right]$ 之間高度為 $a$、其餘時刻為 $0$ 的單一脈衝外力：

$$
a_{\text{脈衝}}\left(t\right) = a\,\theta\left(t - t_0\right) + \left(-a\right)\theta\left(t - t_0 - \Delta t\right)
$$

由非齊次線性疊加性，定解即為兩個台階定解之和 $x\left(t\right) = x_1\left(t\right) + x_2\left(t\right)$——其中 $x_2\left(t\right)$ 只需把第一步公式裡的 **$a \to -a$**、**$t_0 \to t_0 + \Delta t$** 即可直接套用！

特別小心**時間分段**（[▶ 35:54](https://youtu.be/h_Sf0yyq688?t=2154)）：必須拆成三段才完整（`Thornton & Marion` Eq. (3.108), p. 132）：

$$
x\left(t\right) = \begin{cases}
0, & t < t_0, \\[6pt]
x_1\left(t\right), & t_0 < t < t_0 + \Delta t \text{（下台階尚未到達）}, \\[6pt]
\dfrac{a}{\omega_0^2}\left[1 - e^{-\beta\left(t - t_0\right)}\cos\omega_1\left(t - t_0\right) - \dfrac{\beta}{\omega_1}e^{-\beta\left(t - t_0\right)}\sin\omega_1\left(t - t_0\right)\right] & \\
\quad - \dfrac{a}{\omega_0^2}\left[1 - e^{-\beta\left(t - t_0 - \Delta t\right)}\cos\omega_1\left(t - t_0 - \Delta t\right) - \dfrac{\beta}{\omega_1}e^{-\beta\left(t - t_0 - \Delta t\right)}\sin\omega_1\left(t - t_0 - \Delta t\right)\right], & t > t_0 + \Delta t.
\end{cases}
$$

---

## 4. 提前取窄脈衝極限的整理與泰勒展開

[▶ 39:36](https://youtu.be/h_Sf0yyq688?t=2376)

憑後見之明調整步驟順序：若把「取窄脈衝極限 $\Delta t \to 0^+$」**提前到第三步疊加之前**先做完，能大幅簡化後續代數計算！以下專注看脈衝結束後（$t > t_0 + \Delta t$）的表達式。

### 4.1 穩態項相消與三角差角整理

[▶ 43:02](https://youtu.be/h_Sf0yyq688?t=2582)

1. **常數穩態項抵消**：$+\frac{a}{\omega_0^2}$ 與 $-\frac{a}{\omega_0^2}$ 正負完全相消！剩下來的**全部都是帶 $e^{-\beta\left(t-t_0\right)}$ 的衰減項**——物理上極為合理：單一脈衝作用完就結束了，無法像週期驅迫力那樣持續供能，振子最終必然衰減回原點。
2. **分離 $\Delta t$ 因子並用差角公式展開**：將 $e^{-\beta\left(t - t_0 - \Delta t\right)} = e^{-\beta\left(t - t_0\right)}e^{+\beta\Delta t}$ 拆開、把公因數 $\frac{a}{\omega_0^2}e^{-\beta\left(t - t_0\right)}$ 提出最外層，並利用
   - $\cos\omega_1\left(t - t_0 - \Delta t\right) = \cos\omega_1\left(t - t_0\right)\cos\omega_1\Delta t + \sin\omega_1\left(t - t_0\right)\sin\omega_1\Delta t$
   - $\sin\omega_1\left(t - t_0 - \Delta t\right) = \sin\omega_1\left(t - t_0\right)\cos\omega_1\Delta t - \cos\omega_1\left(t - t_0\right)\sin\omega_1\Delta t$

整理得（注意第二組帶負號減去後變正號，[▶ 48:14](https://youtu.be/h_Sf0yyq688?t=2894)；`Thornton & Marion` Eq. (3.109), p. 133）：

$$
\begin{aligned}
x\left(t\right) = \frac{a}{\omega_0^2}e^{-\beta\left(t - t_0\right)}\bigg\{
&e^{\beta\Delta t}\left[\cos\omega_1\left(t - t_0\right)\cos\omega_1\Delta t + \sin\omega_1\left(t - t_0\right)\sin\omega_1\Delta t\right] - \cos\omega_1\left(t - t_0\right) \\
&+ \frac{\beta}{\omega_1}e^{\beta\Delta t}\left[\sin\omega_1\left(t - t_0\right)\cos\omega_1\Delta t - \cos\omega_1\left(t - t_0\right)\sin\omega_1\Delta t\right] - \frac{\beta}{\omega_1}\sin\omega_1\left(t - t_0\right)\bigg\}
\end{aligned}
$$

### 4.2 代入小量 $\Delta t$ 的泰勒展開式（下集續整）

[▶ 53:03](https://youtu.be/h_Sf0yyq688?t=3183)

將所有含小量 $\Delta t$ 的函數作泰勒展開（保留至 $\Delta t^1$ 或 $\Delta t^2$ 階）：

$$
e^{\beta\Delta t} = 1 + \beta\Delta t + \cdots, \qquad
\cos\omega_1\Delta t = 1 - \frac{1}{2!}\omega_1^2\Delta t^2 + \cdots, \qquad
\sin\omega_1\Delta t = \omega_1\Delta t - \cdots
$$

代回 4.1 式並準備依 $\Delta t^0, \Delta t^1, \Delta t^2, \ldots$ 冪次整理（[▶ 54:33](https://youtu.be/h_Sf0yyq688?t=3273)）：
- 老師預告：展開後 **$\Delta t^0$ 項會全部抵消為 $0$**，而 **$\Delta t^1$ 項將存活**，成為窄脈衝（面積 $a\,\Delta t$）的主導響應！具體乘開整理與任意外力積分接續於下一集（8-2）。

---

## 5. 一頁速查表

| 概念 / 步驟 | 核心公式 | 關鍵推導 / 物理意義 |
|---|---|---|
| 單位台階函數 | $\theta\left(t - t_0\right) = 0$（$t < t_0$），$1$（$t > t_0$） | $\frac{d}{dt}\theta\left(t - t_0\right) = \delta\left(t - t_0\right)$ |
| 台階外力定解（$t > t_0$） | $\frac{a}{\omega_0^2}\left[1 - e^{-\beta\left(t-t_0\right)}\cos\omega_1\left(t-t_0\right) - \frac{\beta}{\omega_1}e^{-\beta\left(t-t_0\right)}\sin\omega_1\left(t-t_0\right)\right]$ | 時間平移 $t \to t - t_0$ ＋ 特解 $\frac{a}{\omega_0^2}$ ＋ 靜止初條件 $x\left(t_0\right) = \dot{x}\left(t_0\right) = 0$ |
| 脈衝拆解 | $a_{\text{脈衝}}\left(t\right) = a\,\theta\left(t - t_0\right) - a\,\theta\left(t - t_0 - \Delta t\right)$ | 上台階＋錯位 $\Delta t$ 之下台階；分 $t < t_0$、$t_0 < t < t_0+\Delta t$、$t > t_0+\Delta t$ 三段 |
| 脈衝後穩態項相消 | $+\frac{a}{\omega_0^2} - \frac{a}{\omega_0^2} = 0$ | 脈衝作用完畢後僅剩衰減項，振子終歸平衡原點 |
| 窄脈衝展開準備 | 拆出 $e^{\beta\Delta t}$、差角展開 $\cos/\sin\omega_1\left(t-t_0-\Delta t\right)$ 並泰勒展開 | $\Delta t^0$ 歸零，$\Delta t^1$ 存活（見第 24 集） |

---

## 6. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 窄脈衝響應的 $\Delta t^1$ 存活項與脈衝疊加積分 | 第 24 集（8-2）：完成窄脈衝極限、推出任意驅迫力之積分公式與因果律 |
| 單位窄脈衝（Dirac delta）的系統響應 | 第 25 集（8-3）：正式定義並運用格林函數 $G\left(t, t'\right)$ |

---

## 附：本集一句話總結

> **憑藉非齊次線性疊加性，任意驅迫外力可逐層化歸為「窄脈衝疊加 $\to$ 上下台階相減 $\to$ 單一台階定解」；在求得脈衝後穩態項完全抵消的衰減解並完成三角與泰勒展開後，只差最後一步整理 $\Delta t^1$ 項便能直通任意外力響應與格林函數。**

---

*筆記依據林立教授「理論力學（一）」8-1 錄影逐字稿（whisper large-v3-turbo，56:08）、黑板影格與 `Thornton & Marion`（5th ed.）§3.9 整理。*
