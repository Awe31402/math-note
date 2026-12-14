---
course: 時頻分析與小波轉換（臺大電機系，丁建均）
episode: 15
lecture: 10/18-3（第六週第三節）
date: 10/18
video: https://youtu.be/7RE4QMlglyA
notes: 講義 `TFW5.pdf`（V. Wigner Distribution Function）pp. 168–174（複習 pp. 168–169，主講 pp. 170–174；參照 pp. 147, 150–151；筆跡檔 `TFW_Write3.pdf` pp. 168–174）；`TFW4.pdf` 附錄七 p. 139
---

# 第 15 集 · 10/18-3：加窗韋格納分布與交叉項消除條件分析 [▶ 影片](https://youtu.be/7RE4QMlglyA)

← 上一集：[14](14-wdf-properties-and-windowed-wdf.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[16](16-cohens-class-and-ambiguity-function.md) →

> **課程**：時頻分析與小波轉換（Time-Frequency Analysis and Wavelet Transform），臺大電機系 — 第 15 集
> **講者**：丁建均教授
> **來源**：YouTube 錄影逐字稿（30:01，whisper large-v3-turbo）＋ 講義 `TFW5.pdf` pp. 168–174（參照 pp. 147, 150–151）、`TFW_Write3.pdf` pp. 168–174、`TFW4.pdf` 附錄七 p. 139
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【課堂討論】` 講者提問、學生回答
> - `【講義補充】` 講義或筆跡檔有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「韋格納分布（Wigner distribution）」常聽成「維格納／維格拉分部／委嘱納／韋根納／每個納分布」，「window」聽成「無力道／windle／路營／Viddle／widow／Windows」，「cross-term」聽成「Costent／cosm／歐斯特／Costed／口齒噌／Colstein／投石特／Costurn／COSET／Coseturn／Cost-TEN／Costum」，「auto-term」聽成「歐托特／AutoTone／autosted／奧特特／奧托腾／AUTO TURN／歐頭可能／頭疼」，「Dirac delta function」聽成「β算群／delete和data班群／United Data班群／the data function／絕對的data／等類的data發行／Delete Data Bank／correct function」，「impulse」聽成「impose／lifers／inperse／PERS／e-plus／一格子／影刻式翻群」，「scaling」聽成「scanning」，「$\tau$」聽成「韜／套／TOW／抛／搖／TOP／桃園」，「summation」聽成「散面群／閃眉取」，「auto-correlation function」聽成「Cost-Coalition發群／Auto-Condition-Fundure／Otocoration發學」，「cosine function」聽成「口塞版群／CosFunch／Dosite Function／口塞安全」，「component」聽成「Cobonet／commoder」，「Fourier transform」聽成「負列轉換／複裂轉換／複利的轉發」，「時頻分布／時頻分析」聽成「4P分布／時評分布／時評分析」。以下正文一律依講義還原為正確術語，不再逐處標註。

> 這一集承接上集結尾介紹的**加窗韋格納分布（Windowed WDF / Pseudo Wigner-Ville Distribution）**，聚焦回答一個核心疑問：**為什麼在自相關函數乘上視窗 $w\left(\tau\right)$，在某些情形下可以消除交叉項（cross-term），在另一些情形下卻無能為力？**老師以雙脈衝訊號 $x\left(t\right) = \delta\left(t - t_1\right) + \delta\left(t - t_2\right)$ 進行完整推導，證明在 $\tau$ 軸上 **auto-term 永遠重合於 $\tau = 0$，而 cross-term 則重合於 $\tau = \pm\left(t_2 - t_1\right)$**——這不僅解釋了交叉項為何總出現在兩成分中點 $t = \frac{t_1 + t_2}{2}$，更精準給出加窗除交叉項的條件 $B < t_2 - t_1$，以及三大無法消除交叉項的限制（成分間距過近、視窗過窄會破壞有限寬度 auto-term、無限寬且時間重疊的 $\cos\left(2\pi t\right)$ 訊號），順勢鋪墊第六章 Cohen's Class 分布的動機。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 開場回顧：加窗韋格納分布的兩大優點與核心疑問](#1-開場回顧加窗韋格納分布的兩大優點與核心疑問)
- [2. 雙脈衝模型與訊號自相關函數的化簡](#2-雙脈衝模型與訊號自相關函數的化簡)
  - [2.1 模型設定：雙 Dirac Delta 訊號](#21-模型設定雙-dirac-delta-訊號)
  - [2.2 複習 Dirac Delta 函數的縮放性質（Scaling Property）](#22-複習-dirac-delta-函數的縮放性質scaling-property)
  - [2.3 代入 WDF 定義與 $\tau$ 軸上的脈衝位置](#23-代入-wdf-定義與-tau-軸上的脈衝位置)
- [3. 兩組脈衝對齊的三種非零情形](#3-兩組脈衝對齊的三種非零情形)
  - [3.1 Case 1：第二項右邊對齊第一項左邊（$t = t_1$）](#31-case-1第二項右邊對齊第一項左邊t--t_1)
  - [3.2 Case 2：第二項左邊對齊第一項右邊（$t = t_2$）](#32-case-2第二項左邊對齊第一項右邊t--t_2)
  - [3.3 Case 3：左右同時對齊（$t = \frac{t_1 + t_2}{2}$）](#33-case-3左右同時對齊t--fract_1--t_22)
- [4. Auto-Term 與 Cross-Term 的辨識及其在 $\tau$ 軸上的分離特性](#4-auto-term-與-cross-term-的辨識及其在-tau-軸上的分離特性)
  - [4.1 為何交叉項總是出現在兩成分正中間？](#41-為何交叉項總是出現在兩成分正中間)
  - [4.2 關鍵洞察：Auto-Term 落於 $\tau = 0$，Cross-Term 落於 $\tau \ne 0$](#42-關鍵洞察auto-term-落於-tau--0cross-term-落於-tau-ne-0)
- [5. 加窗 $w\left(\tau\right)$ 消除交叉項的原理與充分條件](#5-加窗-wlefttauright-消除交叉項的原理與充分條件)
- [6. Windowed WDF 的三大限制：為何無法消除所有交叉項？](#6-windowed-wdf-的三大限制為何無法消除所有交叉項)
  - [6.1 限制一：兩成分在時間上靠得太近（$t_2 - t_1 \le B$）](#61-限制一兩成分在時間上靠得太近t_2---t_1-le-b)
  - [6.2 限制二：不能無限縮小 $B$——會破壞有限寬度訊號的 Auto-Term](#62-限制二不能無限縮小-b會破壞有限寬度訊號的-auto-term)
  - [6.3 限制三：無限寬且時間重疊的多成分訊號——以 $\cos\left(2\pi t\right)$ 為例](#63-限制三無限寬且時間重疊的多成分訊號以-cosleft2pi-tright-為例)
  - [6.4 本章總結與下章預告](#64-本章總結與下章預告)
- [7. 一頁速查表](#7-一頁速查表)
- [8. 與後續集數的連結](#8-與後續集數的連結)

---

## 0. 這堂課要做什麼

> 註：錄影年份的舊版講義頁碼與現行新版講義有固定偏移——課堂口頭報的 **p. 119** 對應現行 `TFW4.pdf` 附錄七 **p. 139**；**pp. 128, 130** 對應 `TFW5.pdf` **pp. 147, 151**；**pp. 148, 150** 對應 `TFW5.pdf` **pp. 170, 172**（因第五章中段較舊版新增了 2 頁性質推導）。下表與正文一律標示現行講義頁碼，並於關鍵處括號註明課堂舊頁碼。

| 主題 | 影片 | 講義 |
|---|---|---|
| 回顧 Windowed WDF 定義、有限求和與兩大優點 | [▶ 00:00](https://youtu.be/7RE4QMlglyA?t=0) | `TFW5.pdf` pp. 168–169（參照 pp. 147, 151） |
| 雙脈衝模型 $x\left(t\right) = \delta\left(t - t_1\right) + \delta\left(t - t_2\right)$ 與 delta 縮放性質化簡 | [▶ 02:05](https://youtu.be/7RE4QMlglyA?t=125) | `TFW5.pdf` pp. 170–171；`TFW4.pdf` p. 139 公式 (2) |
| 兩組脈衝在 $\tau$ 軸對齊的三種非零情形 | [▶ 07:25](https://youtu.be/7RE4QMlglyA?t=445) | `TFW5.pdf` p. 172；`TFW_Write3.pdf` p. 172 |
| 辨識 Auto-Term / Cross-Term 與兩者在 $\tau$ 軸的位置分離 | [▶ 14:55](https://youtu.be/7RE4QMlglyA?t=895) | `TFW5.pdf` p. 172（參照 pp. 147, 150）；`TFW_Write3.pdf` p. 172 |
| 乘上視窗 $w\left(\tau\right)$ 消除 Cross-Term 的原理與條件 $B < t_2 - t_1$ | [▶ 19:54](https://youtu.be/7RE4QMlglyA?t=1194) | `TFW5.pdf` pp. 173–174 |
| Windowed WDF 無法消除交叉項的三大限制與 $\cos\left(2\pi t\right)$ 剖析 | [▶ 23:31](https://youtu.be/7RE4QMlglyA?t=1411) | `TFW5.pdf` pp. 147, 170, 174；`TFW_Write3.pdf` pp. 170, 174 |

---

## 1. 開場回顧：加窗韋格納分布的兩大優點與核心疑問

[▶ 00:00](https://youtu.be/7RE4QMlglyA?t=0)

回顧上集（`TFW5.pdf` pp. 168–169），原始的韋格納分布函數（Wigner Distribution Function, WDF）在數位計算上最大的障礙，在於它**沒有視窗（window）**：若輸入訊號 $x\left(t\right)$ 的時間寬度是無限寬的（非時限訊號，如 $\cos\left(2\pi t\right)$ 或常振幅複指數訊號），不論連續積分或離散求和都必須從 $-\infty$ 算到 $+\infty$，根本無法在電腦上直接實作。

為此，我們引入**加窗韋格納分布（Windowed WDF）**——又稱**偽韋格納分布（pseudo Wigner-Ville distribution）**——在被積函數乘上一個實數、時間有限（real and time-limited）的遮罩函數（window / mask function）$w\left(\tau\right)$：

$$
W_x\left(t, f\right) = \int_{-\infty}^{\infty} w\left(\tau\right)\, x\!\left(t + \frac{\tau}{2}\right) x^*\!\left(t - \frac{\tau}{2}\right) e^{-j2\pi\tau f}\,d\tau
$$

[▶ 00:30](https://youtu.be/7RE4QMlglyA?t=30) 假設視窗滿足 $w\left(\tau\right) = 0$ for $\left|\tau\right| > B$（其中 $B > 0$）。在離散實作中令 $\tau' = \tau/2 = p\Delta_t$ 並設定：

$$
Q = \frac{B}{2\Delta_t}
$$

求和範圍便立刻從 $p \in \left(-\infty, +\infty\right)$ 縮減為有限區間 $p \in \left[-Q, Q\right]$：

$$
W_x\left(n\Delta_t, m\Delta_f\right) = 2\sum_{p=-Q}^{Q} w\left(2p\Delta_t\right)\, x\!\left(\left(n + p\right)\Delta_t\right) x^*\!\left(\left(n - p\right)\Delta_t\right) e^{-j4\pi mp\Delta_t\Delta_f}\,\Delta_t
$$

由此可見，加上視窗 $w\left(\tau\right)$ 帶來兩項優點（[▶ 01:00](https://youtu.be/7RE4QMlglyA?t=60)）：

1. **減少運算時間（reduce the computation time）**，並使非時限訊號（如 $\cos$ 函數或無限長複指數訊號）得以實際計算。這一點相當直觀。
2. **在某些情形下可以消除交叉項（may reduce the cross-term problem）**。

[▶ 01:33](https://youtu.be/7RE4QMlglyA?t=93) 然而第二點並不直觀，容易讓人產生兩個疑問：
- 視窗 $w\left(\tau\right)$ 跟交叉項（cross-term）之間到底有什麼關係？為什麼加窗除了加速計算之外，還能消除 cross-term？
- 既然可以消除，為什麼又**不是所有情形**都能消除？例如先前展示的 `TFW5.pdf` p. 147（課堂報舊版 p. 128，$\cos\left(2\pi t\right)$）與 p. 151（舊版 p. 130，三次相位複指數訊號），明明都已經是用 Windowed WDF 算出來的，卻依然存在明顯的 cross-term 問題。

以下我們透過一個簡潔而具代表性的數學模型，徹底解答這兩個問題。

---

## 2. 雙脈衝模型與訊號自相關函數的化簡

[▶ 02:05](https://youtu.be/7RE4QMlglyA?t=125) 對應講義 `TFW5.pdf` pp. 170–171（課堂報舊版 p. 148）。

### 2.1 模型設定：雙 Dirac Delta 訊號

考慮一個由兩個不同時刻的單位脈衝——**狄拉克 $\delta$ 函數（Dirac delta function）**——所組成的雙成分訊號：

$$
x\left(t\right) = \delta\left(t - t_1\right) + \delta\left(t - t_2\right)
$$

其中不妨假設 $t_1 < t_2$。

- **理想結果**（`TFW5.pdf` p. 171）：因為訊號只在 $t = t_1$ 與 $t = t_2$ 兩個時刻有能量，理想的時頻分布應該滿足：
  $$
  W_x\left(t, f\right) = 0 \qquad \text{for } t \ne t_1,\, t_2
  $$

[▶ 02:47](https://youtu.be/7RE4QMlglyA?t=167) 先檢驗**沒有加上視窗**（即 $w\left(\tau\right) = 1$）時的原始 WDF。由於 $\delta$ 函數為實數函數，取共軛不變（$x^*\left(t - \tau/2\right) = x\left(t - \tau/2\right)$），直接代入 WDF 定義得：

$$
\begin{aligned}
W_x\left(t, f\right)
&= \int_{-\infty}^{\infty} x\!\left(t + \frac{\tau}{2}\right) x^*\!\left(t - \frac{\tau}{2}\right) e^{-j2\pi \tau f}\,d\tau \\
&= \int_{-\infty}^{\infty} \left[\delta\!\left(t + \frac{\tau}{2} - t_1\right) + \delta\!\left(t + \frac{\tau}{2} - t_2\right)\right] \left[\delta\!\left(t - \frac{\tau}{2} - t_1\right) + \delta\!\left(t - \frac{\tau}{2} - t_2\right)\right] e^{-j2\pi \tau f}\,d\tau
\end{aligned}
$$

雖然可以把兩個中括號直接乘開成四項來計算，但為了更清楚看見各脈衝在積分變數 $\tau$ 軸上的幾何位置，我們先用 Dirac delta 函數的縮放性質將 $\tau$ 的係數化為 $+1$。

### 2.2 複習 Dirac Delta 函數的縮放性質（Scaling Property）

[▶ 03:18](https://youtu.be/7RE4QMlglyA?t=198) 對應講義 `TFW4.pdf` 附錄七 p. 139 公式 (2)（課堂報舊版 p. 119）：

$$
\delta\left(t\right) = \left|a\right| \delta\left(at\right) \qquad \left(a \ne 0\right)
$$

【口頭】[▶ 03:48](https://youtu.be/7RE4QMlglyA?t=228) **幾何直覺**：
- 將 $\delta\left(t\right)$ 視為寬度極窄（在 $\left[-\Delta, \Delta\right]$ 內非零、面積為 $1$）的矩形脈衝取極限。
- 若 $\left|a\right| > 1$，把自變數 $t$ 換成 $at$，脈衝在時間軸上的支撐區間會壓縮為 $\left[-\Delta/\left|a\right|,\, \Delta/\left|a\right|\right]$（寬度縮為原來的 $\dfrac{1}{\left|a\right|}$ 倍）。
- 在不改高度的情況下，矩形面積也跟著縮成 $\dfrac{1}{\left|a\right|}$；因此若要還原成總積分等於 $1$ 的標準單位脈衝 $\delta\left(t\right)$，就必須在外面乘上 $\left|a\right|$ 倍的高度（即 $\delta\left(t\right) = \left|a\right| \delta\left(at\right)$，等價於 $\delta\left(at\right) = \dfrac{1}{\left|a\right|} \delta\left(t\right)$）。

### 2.3 代入 WDF 定義與 $\tau$ 軸上的脈衝位置

[▶ 04:50](https://youtu.be/7RE4QMlglyA?t=290) 將縮放性質分別套用到兩個中括號上（目的是讓每個 $\delta$ 函數內 $\tau$ 的係數都變成 $+1$）：

1. **第一個中括號（取 $a = 2$）**：將引數全部乘以 $2$，外面提出 $\left|2\right| = 2$：
   $$
   \delta\!\left(t + \frac{\tau}{2} - t_k\right) = \left|2\right|\, \delta\!\left(\tau + 2t - 2t_k\right) = 2\,\delta\!\left(\tau + 2t - 2t_k\right), \qquad k \in \left\{1, 2\right\}
   $$
2. **第二個中括號（取 $a = -2$）**：先乘以 $2$ 會得到 $\left(-\tau + 2t - 2t_k\right)$，為讓 $\tau$ 係數為正，再乘上 $-1$（等價於一次取 $a = -2$），外面提出 $\left|-2\right| = 2$（[▶ 05:23](https://youtu.be/7RE4QMlglyA?t=323)）：
   $$
   \delta\!\left(t - \frac{\tau}{2} - t_k\right) = \left|-2\right|\, \delta\!\left(\tau - 2t + 2t_k\right) = 2\,\delta\!\left(\tau - 2t + 2t_k\right), \qquad k \in \left\{1, 2\right\}
   $$

兩組常數相乘得 $\left|2\right| \cdot \left|-2\right| = 4$，於是 WDF 化簡為（`TFW5.pdf` p. 171）：

$$
W_x\left(t, f\right) = 4\int_{-\infty}^{\infty} \underbrace{\left[\delta\!\left(\tau + 2t - 2t_1\right) + \delta\!\left(\tau + 2t - 2t_2\right)\right]}_{\text{第一項}} \underbrace{\left[\delta\!\left(\tau - 2t + 2t_1\right) + \delta\!\left(\tau - 2t + 2t_2\right)\right]}_{\text{第二項}} e^{-j2\pi\tau f}\,d\tau
$$

[▶ 06:24](https://youtu.be/7RE4QMlglyA?t=384) 因為此時做傅立葉轉換的積分變數是 **$\tau$**，我們以 **$\tau$ 為橫軸**（將 $t$ 暫視為給定參數），分別找出「第一項」與「第二項」各自兩個脈衝的位置（令 $\delta$ 內部引數等於 $0$）：

- **第一項** $\delta\!\left(\tau + 2t - 2t_1\right) + \delta\!\left(\tau + 2t - 2t_2\right)$：
  - 左脈衝：$\tau + 2t - 2t_1 = 0 \implies \tau = 2t_1 - 2t$
  - 右脈衝：$\tau + 2t - 2t_2 = 0 \implies \tau = 2t_2 - 2t$
  （由於 $t_1 < t_2$，故 $2t_1 - 2t < 2t_2 - 2t$。）
- **第二項** $\delta\!\left(\tau - 2t + 2t_1\right) + \delta\!\left(\tau - 2t + 2t_2\right)$：
  - 左脈衝：$\tau - 2t + 2t_2 = 0 \implies \tau = 2t - 2t_2$
  - 右脈衝：$\tau - 2t + 2t_1 = 0 \implies \tau = 2t - 2t_1$
  （由於 $t_1 < t_2$，故 $2t - 2t_2 < 2t - 2t_1$。）

> ⚠️ 逐字稿缺字：[▶ 06:24](https://youtu.be/7RE4QMlglyA?t=384)–[▶ 06:54](https://youtu.be/7RE4QMlglyA?t=414) 字幕將第一項兩個脈衝位置誤聽為「$\tau = 2t_1 - 2t_2$」與「$\tau = 2t_2 - 2t_1$」，緊接著於 [▶ 07:10](https://youtu.be/7RE4QMlglyA?t=430) 還原為正確的 $2t_1 - 2t$ 與 $2t_2 - 2t$（核對 `TFW5.pdf` p. 171 確認無誤）。

觀察兩組雙脈衝在 $\tau$ 軸上的間距，可發現兩者皆為：

$$
\left(2t_2 - 2t\right) - \left(2t_1 - 2t\right) = 2\left(t_2 - t_1\right), \qquad \left(2t - 2t_1\right) - \left(2t - 2t_2\right) = 2\left(t_2 - t_1\right)
$$

兩組脈衝的間距**完全相同**，且當 $t$ 變動時，第一項往左移、第二項往右移（彼此反向滑動）。

---

## 3. 兩組脈衝對齊的三種非零情形

[▶ 07:25](https://youtu.be/7RE4QMlglyA?t=445) 對應講義 `TFW5.pdf` p. 172（課堂報舊版 p. 150）與筆跡檔 `TFW_Write3.pdf` p. 172。

第一項與第二項在 $\tau$ 軸上各只有兩個無窮窄的脈衝，其餘位置皆為 $0$。因此，只要這兩組脈衝的位置**沒有對齊（重合）**，兩項相乘在所有 $\tau$ 處都等於 $0$，整個積分結果 $W_x\left(t, f\right)$ 也就等於 $0$。

因為兩組脈衝的間距同為 $2\left(t_2 - t_1\right)$，兩項相乘不為 $0$ 僅有**三種對齊情形**：
1. 第二項的**右邊**與第一項的**左邊**對齊；
2. 第二項的**左邊**與第一項的**右邊**對齊；
3. **左邊對左邊、右邊對右邊**同時對齊。

（從代數來看，兩組各 2 個脈衝共有 $2 \times 2 = 4$ 種配對等式，但第 3 類的兩對脈衝給出同一個 $t$ 值，故恰好只有這 3 種非零時刻。）以下逐一求解對應的時刻 $t$ 與重合的 $\tau$ 座標。

### 3.1 Case 1：第二項右邊對齊第一項左邊（$t = t_1$）

[▶ 08:32](https://youtu.be/7RE4QMlglyA?t=512) 令第一項左脈衝與第二項右脈衝重合：

$$
2t_1 - 2t = 2t - 2t_1 \implies 4t = 4t_1 \implies t = t_1
$$

將 $t = t_1$ 代回兩組脈衝在 $\tau$ 軸上的座標（[▶ 09:36](https://youtu.be/7RE4QMlglyA?t=576)）：
- **第一項**：位於 $\tau = 0$ 與 $\tau = 2t_2 - 2t_1$；
- **第二項**：位於 $\tau = 2t_1 - 2t_2$ 與 $\tau = 0$。

因此，在 $t = t_1$ 時，兩項恰好在 **$\tau = 0$** 處重合。從物理直覺看，原訊號本來就在 $t = t_1$ 有一個脈衝，在此時刻輸出非零完全合理（[▶ 10:06](https://youtu.be/7RE4QMlglyA?t=606)）。

### 3.2 Case 2：第二項左邊對齊第一項右邊（$t = t_2$）

[▶ 10:38](https://youtu.be/7RE4QMlglyA?t=638) 令第一項右脈衝與第二項左脈衝重合：

$$
2t_2 - 2t = 2t - 2t_2 \implies 4t = 4t_2 \implies t = t_2
$$

將 $t = t_2$ 代回兩組脈衝在 $\tau$ 軸上的座標（[▶ 11:17](https://youtu.be/7RE4QMlglyA?t=677)）：
- **第一項**：位於 $\tau = 2t_1 - 2t_2$ 與 $\tau = 0$；
- **第二項**：位於 $\tau = 0$ 與 $\tau = 2t_2 - 2t_1$。

同樣地，在 $t = t_2$ 時，兩項恰好在 **$\tau = 0$** 處重合。

### 3.3 Case 3：左右同時對齊（$t = \frac{t_1 + t_2}{2}$）

[▶ 11:48](https://youtu.be/7RE4QMlglyA?t=708) 令第一項左脈衝與第二項左脈衝重合：

$$
2t_1 - 2t = 2t - 2t_2 \implies 4t = 2t_1 + 2t_2 \implies t = \frac{t_1 + t_2}{2}
$$

[▶ 12:48](https://youtu.be/7RE4QMlglyA?t=768) 驗證右脈衝對齊條件：

$$
2t_2 - 2t = 2t - 2t_1 \implies 4t = 2\left(t_1 + t_2\right) \implies t = \frac{t_1 + t_2}{2}
$$

結果完全一致！因此在 $t = \dfrac{t_1 + t_2}{2}$ 時，左右兩對脈衝會**同時對齊**。

[▶ 13:20](https://youtu.be/7RE4QMlglyA?t=800) 將 $t = \dfrac{t_1 + t_2}{2}$ 代回 $\tau$ 軸座標：
- **左側重合位置**：
  $$
  \tau = 2t - 2t_2 = \left(t_1 + t_2\right) - 2t_2 = t_1 - t_2 \quad \left(\text{亦等於 } 2t_1 - 2t = t_1 - t_2\right)
  $$
- **右側重合位置**：
  $$
  \tau = 2t - 2t_1 = \left(t_1 + t_2\right) - 2t_1 = t_2 - t_1 \quad \left(\text{亦等於 } 2t_2 - 2t = t_2 - t_1\right)
  $$

綜合三種情形（[▶ 14:24](https://youtu.be/7RE4QMlglyA?t=864)）：只有當 $t \in \left\{t_1,\, t_2,\, \dfrac{t_1 + t_2}{2}\right\}$ 時，兩組脈衝才會對齊而使 $W_x\left(t, f\right) \ne 0$；在其他任何時刻 $t$，WDF 皆為 $0$。

| 情形 | 對應時刻 $t$ | 第一項脈衝位置（$\tau$ 軸） | 第二項脈衝位置（$\tau$ 軸） | 兩項重合位置（自相關函數非零處） |
|---|---|---|---|---|
| **Case 1** | $t = t_1$ | $0,\; 2t_2 - 2t_1$ | $2t_1 - 2t_2,\; 0$ | **$\tau = 0$** |
| **Case 2** | $t = t_2$ | $2t_1 - 2t_2,\; 0$ | $0,\; 2t_2 - 2t_1$ | **$\tau = 0$** |
| **Case 3** | $t = \dfrac{t_1 + t_2}{2}$ | $t_1 - t_2,\; t_2 - t_1$ | $t_1 - t_2,\; t_2 - t_1$ | **$\tau = t_1 - t_2$ 與 $\tau = t_2 - t_1$**（$\ne 0$） |

---

## 4. Auto-Term 與 Cross-Term 的辨識及其在 $\tau$ 軸上的分離特性

[▶ 14:55](https://youtu.be/7RE4QMlglyA?t=895)

【課堂討論】老師詢問同學：上述三種 $W_x\left(t, f\right) \ne 0$ 的情形中，哪些是 **auto-term（自項）**、哪些是 **cross-term（交叉項）**？

> ⚠️ 待確認：[▶ 14:55](https://youtu.be/7RE4QMlglyA?t=895)–[▶ 15:40](https://youtu.be/7RE4QMlglyA?t=940) 學生口頭回答離麥克風較遠，whisper 未能收錄學生原句，隨後由老師於 [▶ 15:40](https://youtu.be/7RE4QMlglyA?t=940) 確認並完整解釋分類結果。

### 4.1 為何交叉項總是出現在兩成分正中間？

[▶ 15:40](https://youtu.be/7RE4QMlglyA?t=940) 依據原訊號 $x\left(t\right) = \delta\left(t - t_1\right) + \delta\left(t - t_2\right)$ 的能量分布（對應 `TFW_Write3.pdf` p. 172 左側紅字標註）：

- **$t = t_1$（Case 1）與 $t = t_2$（Case 2）**：原訊號在這兩個時刻確實有能量，WDF 在此出現非零值是合理的真實訊號成分，即 **auto-term**。
- **$t = \dfrac{t_1 + t_2}{2}$（Case 3）**：原訊號在這個時刻完全沒有任何東西，卻因為兩組移位脈衝同時重合而冒出非零輸出，這正是虛假的 **cross-term**！

[▶ 16:41](https://youtu.be/7RE4QMlglyA?t=1001) 這組推導同時給出了直觀的數學解釋：**為什麼 WDF 的 cross-term 總是發生在兩個 auto-term 的正中間？**因為兩個成分的位置分別是 $t_1$ 與 $t_2$，其交叉項恰好落在兩者的算術平均位置 $t = \dfrac{t_1 + t_2}{2}$。回顧第五章先前的模擬實例（如 `TFW5.pdf` p. 147 的 $\cos\left(2\pi t\right)$、p. 150 的雙線性 chirp 訊號等，[▶ 17:13](https://youtu.be/7RE4QMlglyA?t=1033)），每一組交叉項無一例外都出現在兩個真實成分之間的中點。

### 4.2 關鍵洞察：Auto-Term 落於 $\tau = 0$，Cross-Term 落於 $\tau \ne 0$

[▶ 17:48](https://youtu.be/7RE4QMlglyA?t=1068) 因為 WDF 是對訊號自相關函數（signal auto-correlation function）$C_x\left(t, \tau\right) = x\!\left(t + \frac{\tau}{2}\right) x^*\!\left(t - \frac{\tau}{2}\right)$ **沿著 $\tau$ 軸做傅立葉轉換**，我們把目光聚焦到 $\tau$ 軸上非零重合點的位置差異：

- **Auto-term（$t = t_1$ 或 $t = t_2$）**：訊號自相關函數不為 $0$ 的位置都在 **$\tau = 0$**（在所有 $\tau \ne 0$ 處，兩項中必有一項為 $0$，相乘為 $0$）。
- **Cross-term（$t = \dfrac{t_1 + t_2}{2}$）**：訊號自相關函數不為 $0$ 的位置**不在 $\tau = 0$**，而是在 **$\tau = t_1 - t_2$** 與 **$\tau = t_2 - t_1$**（距離原點 $\left|\tau\right| = t_2 - t_1 > 0$）。

> ⚠️ 逐字稿缺字：[▶ 18:52](https://youtu.be/7RE4QMlglyA?t=1132)–[▶ 19:54](https://youtu.be/7RE4QMlglyA?t=1194) 字幕將「在其他地方，這兩個相乘都會為零」誤聽成「都會不為力」，又將「$\tau = t_2 - t_1$ 或 $\tau = t_1 - t_2$」誤聽成「搖腿 $t_1$ 減掉 $t_1$ 或是搖腿 $t_1$ 減掉 $t_2$」；此外老師於 [▶ 18:52](https://youtu.be/7RE4QMlglyA?t=1132) 一度口誤說成 cross-correlation function，隨即於 [▶ 19:54](https://youtu.be/7RE4QMlglyA?t=1194) 修正回訊號自相關函數（auto-correlation function）。

這個觀察就是突破口：**在 $\tau$ 軸上，auto-term 與 cross-term 的位置是分開的！**

---

## 5. 加窗 $w\left(\tau\right)$ 消除交叉項的原理與充分條件

[▶ 19:54](https://youtu.be/7RE4QMlglyA?t=1194) 對應講義 `TFW5.pdf` pp. 173–174。

【課堂討論】[▶ 20:25](https://youtu.be/7RE4QMlglyA?t=1225) 老師提問：既然 auto-term 與 cross-term 在自相關函數 $\tau$ 軸上不為 $0$ 的位置不同，而 WDF 是針對該自相關函數沿 $\tau$ 軸做傅立葉轉換，我們可以用什麼方法**保留 auto-term、去除 cross-term**？

同學回答：乘上一個 **window（視窗函數）**，讓這個視窗**在 $\tau = 0$ 附近有值、在遠離 $\tau = 0$ 的地方設為 $0$**！老師讚許答得很好，並記下同學學號加分（[▶ 22:45](https://youtu.be/7RE4QMlglyA?t=1365)）。

> ⚠️ 逐字稿缺字：[▶ 20:56](https://youtu.be/7RE4QMlglyA?t=1256) 字幕漏字將同學與老師的意思壓縮誤記為「在 $\tau$ 靠近於零的地方我們就設它等於零」（與原意相反）；實際應為「在 $\tau = 0$ 附近有值（$\left|\tau\right| \le B$），在遠離零的地方（$\left|\tau\right| > B$）設為 $0$」。另 [▶ 21:56](https://youtu.be/7RE4QMlglyA?t=1316) 第二句「AUTO TURN 的影響是不是我們就可以有效的消除了」應為「**cross-term** 的影響就可以有效消除」，且 [▶ 22:26](https://youtu.be/7RE4QMlglyA?t=1346)「Ototurn 經常會發生在桃園的地方、Colstein 經常會發生在桃園的地方」應分別為「$\tau = 0$ 的地方」與「$\tau \ne 0$ 的地方」。

[▶ 21:26](https://youtu.be/7RE4QMlglyA?t=1286) 具體而言，在自相關函數乘上一個實數遮罩函數 $w\left(\tau\right)$，滿足：

$$
w\left(\tau\right) = 0 \qquad \text{for } \left|\tau\right| > B \quad \left(B > 0\right)
$$

代入雙脈衝訊號 $x\left(t\right) = \delta\left(t - t_1\right) + \delta\left(t - t_2\right)$ 的加窗 WDF：

$$
\begin{aligned}
W_x\left(t, f\right)
&= \int_{-\infty}^{\infty} w\left(\tau\right)\, x\!\left(t + \frac{\tau}{2}\right) x^*\!\left(t - \frac{\tau}{2}\right) e^{-j2\pi \tau f}\,d\tau \\
&= 4\int_{-\infty}^{\infty} w\left(\tau\right)\left[\delta\!\left(\tau + 2t - 2t_1\right) + \delta\!\left(\tau + 2t - 2t_2\right)\right]\left[\delta\!\left(\tau - 2t + 2t_1\right) + \delta\!\left(\tau - 2t + 2t_2\right)\right] e^{-j2\pi \tau f}\,d\tau
\end{aligned}
$$

> 【講義補充】`TFW5.pdf` p. 173 第二行展開式漏印了前面來自縮放性質的常數係數 $4$（參照 p. 171），此筆誤不影響各項歸零或保留的區域判斷。

[▶ 22:58](https://youtu.be/7RE4QMlglyA?t=1378) **消除交叉項的條件**：只要選取的視窗半寬 $B$ 夠窄，滿足：

$$
B < t_2 - t_1 \qquad \left(\text{一般寫作 } B < \left|t_2 - t_1\right|\right)
$$

對照 `TFW5.pdf` p. 174 圖示（在 $\tau$ 軸上以兩條虛線標示視窗支撐區間 $\left[-B, B\right]$）：

- **Case (1) $t = t_1$ 與 Case (2) $t = t_2$（auto-term）**：兩項重合於 $\tau = 0$，恰好位於 $\left[-B, B\right]$ 之內 $\implies$ 乘上 $w\left(\tau\right)$ 後**完整保留**。
- **Case (3) $t = \dfrac{t_1 + t_2}{2}$（cross-term）**：兩項重合於 $\tau = t_1 - t_2 < -B$ 與 $\tau = t_2 - t_1 > B$，全數落在 $\left[-B, B\right]$ 之外（該處 $w\left(\tau\right) = 0$） $\implies$ 乘上 $w\left(\tau\right)$ 後**完全被歸零消除**！

**原理解答總結**（[▶ 21:56](https://youtu.be/7RE4QMlglyA?t=1316)–[▶ 22:26](https://youtu.be/7RE4QMlglyA?t=1346)）：
> 對訊號自相關函數 $C_x\left(t, \tau\right)$ 而言，**auto-term 集中在 $\tau = 0$ 附近**，而 **cross-term 落在 $\tau \ne 0$ 之處**，且其偏離原點的距離正好由兩個成分之間的時間間隔 $\left|t_2 - t_1\right|$ 決定。因此，乘上一個集中在 $\tau = 0$ 附近的窄視窗 $w\left(\tau\right)$，在 $B < \left|t_2 - t_1\right|$ 時便能精準保留 auto-term 並濾除 cross-term。

---

## 6. Windowed WDF 的三大限制：為何無法消除所有交叉項？

[▶ 23:31](https://youtu.be/7RE4QMlglyA?t=1411)

雖然 Windowed WDF 在上述雙脈衝模型中成功消除了交叉項，但實務上它**絕非萬靈丹**，存在三個根本限制。

### 6.1 限制一：兩成分在時間上靠得太近（$t_2 - t_1 \le B$）

[▶ 23:31](https://youtu.be/7RE4QMlglyA?t=1411) 消除 cross-term 的條件嚴格要求 $B < t_2 - t_1$。如果訊號中兩個成分在時間上彼此靠得很近，使得兩者距離不超過視窗半寬：

$$
t_2 - t_1 \le B
$$

那麼在 $t = \dfrac{t_1 + t_2}{2}$ 時，交叉項的兩個重合點 $\tau = \pm\left(t_2 - t_1\right)$ 依然落在視窗非零區間 $\left[-B, B\right]$ 之內，乘上 $w\left(\tau\right)$ 後仍然無法消除 cross-term（[▶ 28:28](https://youtu.be/7RE4QMlglyA?t=1708)）。

### 6.2 限制二：不能無限縮小 $B$——會破壞有限寬度訊號的 Auto-Term

【口頭】[▶ 24:02](https://youtu.be/7RE4QMlglyA?t=1442) 對應筆跡檔 `TFW_Write3.pdf` pp. 170, 174 紅筆補圖。

直覺上或許會問：「既然要求 $B < t_2 - t_1$，那我把視窗半寬 $B$ 設得極小，不就可以消除更多 cross-term 了嗎？」

答案是不行，因為**視窗取得太小會破壞 auto-term**：

- 前面推導所用的模型是兩個寬度「無限窄」的理想 Dirac delta 函數，因此 auto-term 只佔據單一點 $\tau = 0$。
- 但實務上訊號處理遇到的成分幾乎都不會像 $\delta$ 函數那樣無限窄，而是**具有一定的有限時間寬度**（如 `TFW_Write3.pdf` p. 170 在 $t_1, t_2$ 周圍以紅筆繪出的鐘形有限寬度波形）。
- 反映在 $\tau$ 軸上（見 `TFW_Write3.pdf` p. 174 Case (1) 紅筆曲線），auto-term 在 $\tau = 0$ 附近同樣會展開成一個有限寬度的波包；而 Case (3) 在 $\tau = \pm\left(t_2 - t_1\right)$ 的 cross-term 也會跟著展寬。
- [▶ 26:55](https://youtu.be/7RE4QMlglyA?t=1615) 如果單一成分自身的寬度比視窗全寬 $2B$ 還要大，過窄的視窗 $w\left(\tau\right)$ 就會把 $\tau = 0$ 附近超出 $\left[-B, B\right]$ 的部分硬生生截斷，直接**破壞原本的 auto-term**！（同時 Case (3) 中展寬的 cross-term 尾端也容易滲入 $\left[-B, B\right]$ 之內，更難完全濾除。）

> ⚠️ 逐字稿缺字：[▶ 27:25](https://youtu.be/7RE4QMlglyA?t=1645)–[▶ 27:57](https://youtu.be/7RE4QMlglyA?t=1677) 字幕將「第二種情形，就是說它們的 distance（成分間距）比那個 window 的寬度（半寬 $B$）還要窄的話，在這種情形的話，那我們還是沒有辦法去除 cross-term 這個問題」誤聽為「業種機器的……他們的 details 比那個 window 的寬度還要窄的話，在這裡按做機器……去除 cos 這個位置」，此處已依 [▶ 28:28](https://youtu.be/7RE4QMlglyA?t=1708) 老師緊接著的完整重述還原。

### 6.3 限制三：無限寬且時間重疊的多成分訊號——以 $\cos\left(2\pi t\right)$ 為例

【口頭】[▶ 25:41](https://youtu.be/7RE4QMlglyA?t=1541) & [▶ 28:58](https://youtu.be/7RE4QMlglyA?t=1738) 回頭徹底解答開場的疑問：為什麼 `TFW5.pdf` p. 147（課堂報舊版 p. 128）的餘弦訊號即使用了 Windowed WDF，在 $f = 0$ 處依然有嚴重的 cross-term？

將餘弦訊號拆成兩個複指數成分：

$$
x\left(t\right) = \cos\left(2\pi t\right) = \frac{1}{2}\left(e^{j2\pi t} + e^{-j2\pi t}\right)
$$

檢驗這兩個成分的兩項幾何特徵：

1. **個別成分的時間寬度都是無限寬**：不論 $t$ 有多大，$\left|e^{\pm j2\pi t}\right| = 1$ 恆成立，兩個成分都從 $t = -\infty$ 延伸至 $t = +\infty$（遠大於任何有限視窗寬度 $2B$）。
2. **兩成分在時間上的距離為 $0$**：雖然這兩個成分在**頻率上**分得很開（一個位於 $f = +1\text{ Hz}$，一個位於 $f = -1\text{ Hz}$），但在**時間上**兩者完全重疊、沒有任何時間間隔（$\Delta t = 0$）！

由於 Windowed WDF 只在時間差變數 $\tau$ 上乘以視窗 $w\left(\tau\right)$，它**只能依賴兩成分在時間上的分離距離 $\left|t_2 - t_1\right|$** 來區分 auto-term 與 cross-term。當兩個成分在時間上毫無距離（只在頻率上分開）時，乘上 $w\left(\tau\right)$ 根本無從下手，因此無論怎麼調整視窗都無法解決 $\cos\left(2\pi t\right)$ 的 cross-term 問題。

### 6.4 本章總結與下章預告

[▶ 29:31](https://youtu.be/7RE4QMlglyA?t=1771)

- **結論**：加窗韋格納分布（Windowed WDF）可以減少運算量、使非時限訊號可實作，並能解決**部分**（成分時間寬度有限且彼此時間距離大於 $B$ 的）cross-term 問題，但無法解決所有情形的 cross-term 問題（例如 $\cos\left(2\pi t\right)$）。
- **下章預告**：為了更全面地解決 cross-term 問題（包含時間重疊、頻率分離的成分），接下來進入第六章（`TFW6.pdf`），系統介紹一系列新的時頻分布方法（首推 **Cohen's Class 分布**與**模糊函數 Ambiguity Function**）。

> 【講義補充】`TFW5.pdf` pp. 175–176 另有「附錄八：研究所學習新知識把握的要點」（從 Concepts、Comparison、Advantages/Why、Disadvantages/Why、Applications、Innovations 六個面向精讀論文與章節），本集課堂未講。

---

## 7. 一頁速查表

### 雙脈衝模型分析速查（`TFW5.pdf` pp. 170–174）

| 項目 | 公式／結論 | 推導／物理意義的關鍵一步 |
|---|---|---|
| **Dirac Delta 縮放性質**（`TFW4.pdf` p. 139 公式 2） | $\delta\left(t\right) = \left|a\right|\delta\left(at\right)$ | $t \to at$ 使寬度縮為 $1/\left|a\right|$ 倍，故高度須乘 $\left|a\right|$ 維持面積為 $1$ |
| **模型訊號與自相關化簡** | $x\left(t\right) = \delta\left(t - t_1\right) + \delta\left(t - t_2\right)$<br>$W_x = 4\displaystyle\int \left[\delta\left(\tau+2t-2t_1\right)+\delta\left(\tau+2t-2t_2\right)\right]\left[\delta\left(\tau-2t+2t_1\right)+\delta\left(\tau-2t+2t_2\right)\right] e^{-j2\pi\tau f}\,d\tau$ | 第一項取 $a = 2$、第二項取 $a = -2$，常數提出 $\left|2\right|\left|-2\right| = 4$，令 $\tau$ 係數皆為 $+1$ |
| **$\tau$ 軸脈衝位置**（設 $t_1 < t_2$） | 第一項：$2t_1 - 2t,\; 2t_2 - 2t$<br>第二項：$2t - 2t_2,\; 2t - 2t_1$ | 兩組脈衝間距皆為 $2\left(t_2 - t_1\right)$，隨 $t$ 反向平移，僅 3 個時刻發生重合 |
| **Auto-Term（Case 1 & 2）** | $t = t_1$ 或 $t = t_2$ $\implies$ 重合於 **$\tau = 0$** | $2t_k - 2t = 2t - 2t_k \implies t = t_k$；對應原訊號真實能量位置 |
| **Cross-Term（Case 3）** | $t = \dfrac{t_1 + t_2}{2}$ $\implies$ 重合於 **$\tau = \pm\left(t_2 - t_1\right)$** | $2t_1 - 2t = 2t - 2t_2 \implies t = \dfrac{t_1 + t_2}{2}$；左右同時對齊，解釋交叉項為何總在兩成分正中間 |
| **Windowed WDF 除交叉項條件** | $w\left(\tau\right) = 0\ \left(\left|\tau\right| > B\right)$ 且 **$B < \left|t_2 - t_1\right|$** | $\tau = 0 \in \left[-B, B\right]$（保留 auto-term），$\tau = \pm\left(t_2 - t_1\right) \notin \left[-B, B\right]$（濾除 cross-term） |

### Windowed WDF 適用與失效條件對照

| 訊號條件 | Windowed WDF 效果 | 原因 |
|---|---|---|
| 成分時間寬度極窄，且時間間距 $\left|t_2 - t_1\right| > B$ | **成功消除 cross-term**，保留 auto-term | Cross-term 落於 $\left|\tau\right| = \left|t_2 - t_1\right| > B$ 被 $w\left(\tau\right)$ 歸零 |
| 成分時間間距過近（$\left|t_2 - t_1\right| \le B$） | **無法消除 cross-term** | Cross-term 仍落於 $\left[-B, B\right]$ 之內 |
| 成分自身寬度大於視窗全寬 $2B$（視窗設太窄） | **破壞 auto-term** | $\tau = 0$ 附近的有限寬度自相關主體超出 $\left[-B, B\right]$ 而被截斷 |
| 無限寬且時間重疊、僅頻率分離（如 $\cos\left(2\pi t\right)$） | **無法消除 cross-term** | 兩成分時間寬度無限且時間間距 $\Delta t = 0$，僅靠 $\tau$ 軸視窗無法分離 |

---

## 8. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| Auto-term 靠原點、Cross-term 遠離原點的分離思維 | 第 16 集（`TFW6.pdf` pp. 178–185）推廣至二維**模糊函數（Ambiguity Function）**平面 $\left(\tau, \eta\right)$：同時利用時間差 $\tau$ 與頻率差 $\eta$ 分離 auto-term 與 cross-term |
| Windowed WDF 無法處理「時間重疊、頻率分離」（如 $\cos\left(2\pi t\right)$）的限制 | 第 16–17 集（`TFW6.pdf` VI-A, VI-B）引入 **Cohen's Class 分布**的二維低通遮罩 $\Phi\left(\tau, \eta\right)$，並證明 Windowed WDF 只是 $\Phi\left(\tau, \eta\right) = w\left(\tau\right)$（僅對 $\tau$ 低通、對 $\eta$ 全通）的特例 |
| 視窗半寬 $B$ 在「壓制 cross-term」與「保留 auto-term 清晰度」之間的權衡 | 第 17–18 集（`TFW6.pdf`、`TFW7.pdf`）探討各種核函數（如 Choi-Williams、Cone-Shape）與 Gabor-Wigner Transform 的設計權衡 |

---

## 附：本集一句話總結

> **在訊號自相關函數的 $\tau$ 軸上，auto-term 集中在 $\tau = 0$ 附近而 cross-term 偏移至兩成分時間間距 $\tau = \pm\left(t_2 - t_1\right)$ 處；因此加窗韋格納分布（Windowed WDF）能在 $B < \left|t_2 - t_1\right|$ 時濾除時間分離的交叉項，卻受限於視窗過窄會破壞有限寬度 auto-term，且完全無法消除像 $\cos\left(2\pi t\right)$ 這類時間重疊、僅頻率分離訊號的交叉項。**

---

## ⚠️ 待確認清單

1. [▶ 14:55](https://youtu.be/7RE4QMlglyA?t=895) 老師詢問三種非零情形中哪些是 auto-term、哪些是 cross-term 時，學生口頭回答因離麥克風過遠未被 whisper 收錄（`14:55–15:40` 缺漏學生原句）；數學結論已由老師於 `15:40` 明確確認（$t_1, t_2$ 為 auto-term、$\frac{t_1 + t_2}{2}$ 為 cross-term），若需還原學生原話再回聽影片確認。

---

*筆記依據丁建均教授「時頻分析與小波轉換」10/18-3 錄影逐字稿（whisper large-v3-turbo，30:01）與講義 `TFW5.pdf`、`TFW_Write3.pdf`、`TFW4.pdf` 整理。*
