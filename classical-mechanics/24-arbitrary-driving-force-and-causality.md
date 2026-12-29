---
course: 理論力學（一）（中興大學物理系，林立）
episode: 24
lecture: 8-2（任意的外在驅迫力與因果律）
date: —
video: https://youtu.be/jUBVzfoE7DE
notes: 課本 `Thornton & Marion` Ch. 3 §3.9 (pp. 133–136)
---

# 第 24 集 · 8-2：任意的外在驅迫力與因果律 [▶ 影片](https://youtu.be/jUBVzfoE7DE)

← 上一集：[23](23-step-and-impulse-forcing-response.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[25](25-greens-function-and-chapter-3-wrapup.md) →

> **課程**：理論力學（一）（Classical Mechanics I），國立中興大學物理系 — 第 24 集
> **講者**：林立教授
> **來源**：YouTube 錄影逐字稿（52:46，whisper large-v3-turbo）＋ 黑板影格核對 ＋ 課本 `Thornton & Marion`（5th ed.）§3.9, pp. 133–136
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【Q&A】` 學生主動提問與回答
> - `【課堂討論】` 講者問、學生答
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「因果律」聽成「因果率／英國律／英國語」、「脈衝力」聽成「脥充力／慢充力／邁出」、「零次方項」聽成「零次方向」、「領先項」聽成「領弦上／領先上」、「忽略」聽成「互裂」、「$\Delta t$」聽成「ΔT／表塔T／Delta-7」、「$0^+$」聽成「臨正／林鄭」、「$t$」聽成「7／漆／T」、「可線性疊加性」聽成「可限性截加性／可信給達性／可殼性」、「通關密語」聽成「通關命語」、「外在驅迫力」聽成「外債區破例／去破例」、「特解」聽成「測解／特點」、「暫態解」聽成「戰態解」、「初始條件」聽成「出事指／輸時期／出示條件」、「複數表示法」聽成「負數表示法」、「Fourier」聽成「負利業／負利液」、「縱軸」聽成「中軸」、「公設」聽成「公社」、「Einstein」聽成「安西產／I-SAN」、「近似」聽成「近視／階級」等。00:00、06:35–09:58、17:45–19:57、28:50–31:21、36:08–38:02 是寫黑板或雜音的空檔，字幕為雜訊，略過。以下正文依黑板影格還原，不再逐處標註。

> 任何外力都可以切成一條一條很窄的**脈衝**。先算出一個脈衝造成的運動，再把所有脈衝的結果加起來，就得到答案。加的時候只能加**過去**的脈衝，因為未來的力不會影響現在。這就是**因果律**，它藏在積分的上限裡。

---

## 目錄

- [0. 這堂課怎麼進行](#0-這堂課怎麼進行)
- [1. 很窄的脈衝造成的運動](#1-很窄的脈衝造成的運動)
- [2. 把外力切成許多脈衝](#2-把外力切成許多脈衝)
- [3. 加起來：注意因果律](#3-加起來注意因果律)
- [4. 取極限，得到答案](#4-取極限得到答案)
- [5. 討論](#5-討論)
- [6. 一頁速查表](#6-一頁速查表)
- [7. 與後續集數的連結](#7-與後續集數的連結)

---

## 0. 這堂課怎麼進行

要解的方程，外力 $F\left(t\right)$ 是**任意的**：

$$
\ddot{x} + 2\beta\dot{x} + \omega_0^2x = \frac{F\left(t\right)}{m} \equiv a\left(t\right)
$$

整個解法分四步。第一、二步在上一集做完；第四步提前到第三步之前做，計算會簡單很多。

| 步驟 | 影片 | 對應課本（Thornton & Marion 5th ed.） |
|---|---|---|
| 第一步：台階型外力 | 上一集 | Eq. (3.105) (p. 131) |
| 第二步：寬度 $\Delta t$ 的脈衝 | 上一集 | Eq. (3.108) (p. 132) |
| 第四步（提前）：取 $\Delta t \to 0^+$ | [▶ 00:00](https://youtu.be/jUBVzfoE7DE?t=0) | Eqs. (3.109)–(3.110) (pp. 133–134) |
| 第三步：把所有脈衝加起來 | [▶ 09:58](https://youtu.be/jUBVzfoE7DE?t=598) | Eqs. (3.111)–(3.115) (pp. 134–135) |
| 檢查與討論 | [▶ 39:44](https://youtu.be/jUBVzfoE7DE?t=2384) | p. 136 |

> 符號對照：課堂的脈衝寬度 $\Delta t$，在課本是 $\tau$。這一集都假設次阻尼，$\omega_1 = \sqrt{\omega_0^2 - \beta^2}$。

---

## 1. 很窄的脈衝造成的運動

[▶ 00:00](https://youtu.be/jUBVzfoE7DE?t=0)

脈衝高度 $a$，從 $t_0$ 開始，寬度 $\Delta t$。上一集得到脈衝結束後（$t > t_0 + \Delta t$）的解。用和角公式拆開後是

$$
\begin{aligned}
x\left(t\right) = \frac{a}{\omega_0^2}e^{-\beta\left(t-t_0\right)}\Big\{ & e^{\beta\Delta t}\left[\cos\omega_1\Delta t\cos\omega_1\left(t-t_0\right) + \sin\omega_1\Delta t\sin\omega_1\left(t-t_0\right)\right] - \cos\omega_1\left(t-t_0\right) \\
& + \frac{\beta}{\omega_1}e^{\beta\Delta t}\left[\cos\omega_1\Delta t\sin\omega_1\left(t-t_0\right) - \sin\omega_1\Delta t\cos\omega_1\left(t-t_0\right)\right] - \frac{\beta}{\omega_1}\sin\omega_1\left(t-t_0\right)\Big\}
\end{aligned}
$$

$\Delta t$ 很小，所以展開：

$$
e^{\beta\Delta t} = 1 + \beta\Delta t + \cdots, \qquad \cos\omega_1\Delta t = 1 - \frac{1}{2!}\omega_1^2\Delta t^2 + \cdots, \qquad \sin\omega_1\Delta t = \omega_1\Delta t - \cdots
$$

**零次方項**：全部消掉。

$$
\cos\omega_1\left(t-t_0\right) - \cos\omega_1\left(t-t_0\right) + \frac{\beta}{\omega_1}\sin\omega_1\left(t-t_0\right) - \frac{\beta}{\omega_1}\sin\omega_1\left(t-t_0\right) = 0
$$

**一次方項**：有四項，兩個 $\cos$ 項互相抵消，兩個 $\sin$ 項留下來。

$$
\beta\Delta t\cos\omega_1\left(t-t_0\right) + \omega_1\Delta t\sin\omega_1\left(t-t_0\right) + \frac{\beta}{\omega_1}\left[\beta\Delta t\sin\omega_1\left(t-t_0\right) - \omega_1\Delta t\cos\omega_1\left(t-t_0\right)\right] = \left(\omega_1 + \frac{\beta^2}{\omega_1}\right)\Delta t\sin\omega_1\left(t-t_0\right)
$$

一次方項沒有消掉，所以二次以上可以忽略。再用 $\omega_1^2 + \beta^2 = \omega_0^2$，括號就是 $\frac{\omega_0^2}{\omega_1}$，和前面的 $\frac{1}{\omega_0^2}$ 消掉：

$$
\boxed{x\left(t\right) = \begin{cases} 0 & t < t_0 \\ \dfrac{a\,\Delta t}{\omega_1}e^{-\beta\left(t-t_0\right)}\sin\omega_1\left(t-t_0\right) + O\left(\Delta t^2\right) & t > t_0 \end{cases}}
$$

因為 $\Delta t \to 0^+$，「脈衝正在作用」的那一段不見了，只剩「之前」和「之後」兩段。

【Q&A】[▶ 13:35](https://youtu.be/jUBVzfoE7DE?t=815) 同學問：脈衝結束後就沒有力了，為什麼解在後面還有值？老師回答：因為**慣性**。推東西一秒鐘再放手，它不會立刻停下來，會繼續動，直到摩擦力讓它停下來。

> 【課本補充】課本 p. 133 令 $b = a\Delta t$ 固定、讓 $a \to \infty$，得到「尖峰」型的力。這種力通常叫 **delta 函數（delta function）**。

---

## 2. 把外力切成許多脈衝

[▶ 09:58](https://youtu.be/jUBVzfoE7DE?t=598)

把 $a\left(t\right)$ 的曲線沿時間軸等分，每一份寬度 $\Delta t = t_n - t_{n-1}$。每一份就是一個脈衝：

$$
I_n\left(t\right) = \begin{cases} 0 & t < t_{n-1} \\ a\left(t_n\right) & t_{n-1} < t < t_n \\ 0 & t > t_n \end{cases}
$$

$$
a\left(t\right) = \lim_{\Delta t \to 0^+}\sum_{n=-\infty}^{+\infty}I_n\left(t\right)
$$

- $\Delta t$ 還沒趨近於零時，這是近似；取了極限，就是**嚴格相等**。
- $\Delta t \to 0^+$ 時，脈衝高度寫 $a\left(t_n\right)$ 或 $a\left(t\right)$ 都可以，誤差趨近於零。

> 課本 p. 135 把第 $n$ 個脈衝放在 $t_n < t < t_{n+1}$，課堂放在 $t_{n-1} < t < t_n$。取極限後沒有差別。

---

## 3. 加起來：注意因果律

[▶ 19:57](https://youtu.be/jUBVzfoE7DE?t=1197)

方程是線性的，所以每個脈衝 $I_n$ 造成的解 $x_n$ 可以相加。老師說這是「通關密語」：**充分利用解的可線性疊加性**。

但是**不能全部加起來**。問 $x\left(100\right)$ 是多少時，在 $t = 101$、$102$ 才作用的脈衝還沒發生，不可能影響 $t = 100$ 的位置。

> **因果律（causality）**：因會影響果，果不會影響因。只有時刻 $t$ **之前**的脈衝，才會影響 $x\left(t\right)$。

所以只加到第 $N$ 個，$t_N \le t$：

$$
x\left(t\right) = \sum_{n=-\infty}^{N}x_n\left(t\right), \qquad t_N \le t
$$

> **老師後來的更正**（[第 26 集](26-concept-of-functional.md) [▶ 00:00](https://youtu.be/UMOpUzD6kZw?t=0)）：其實加到 $+\infty$ 也可以，因為 $t < t_n$ 時 $x_n\left(t\right) = 0$，後面的項自動是零。因果律已經包含在 $x_n$ 裡，答案不變。

【口頭】老師說，科學要成立有三個支柱：規律性、客觀性、因果律，缺一不可。所以「回到過去」的電影把因果關係弄顛倒了。

【口頭】古典力學和狹義相對論都講因果律，差別在影響傳得多快：

| | 古典力學 | 狹義相對論 |
|---|---|---|
| 影響傳播的速率 | 沒有上限 | 上限是光速 $c$ |
| 哪些過去的事會影響現在 | 全部 | 光速來得及到達的才會 |
| 時間 | 絕對 | 不絕對 |
| 光速 | 不恆定 | 恆定 |

時間的絕對性和光速的恆定性互斥，只能選一個。

---

## 4. 取極限，得到答案

[▶ 31:21](https://youtu.be/jUBVzfoE7DE?t=1881)

代入第 1 節的結果，把 $t_0$ 換成 $t_n$、$a$ 換成 $a\left(t_n\right)$：

$$
x\left(t\right) = \lim_{\Delta t \to 0^+}\sum_{n=-\infty}^{N}\left[\Delta t\,\frac{a\left(t_n\right)}{\omega_1}e^{-\beta\left(t-t_n\right)}\sin\omega_1\left(t-t_n\right) + O\left(\Delta t^2\right)\right], \qquad t_N \le t
$$

取極限時，$\Delta t \to dt'$、$t_n \to t'$，求和變成積分，$O\left(\Delta t^2\right)$ 趨近於零：

$$
\boxed{x\left(t\right) = \int_{-\infty}^{t}dt'\,\frac{a\left(t'\right)}{\omega_1}e^{-\beta\left(t-t'\right)}\sin\omega_1\left(t-t'\right)}
$$

**兩個時間不要搞混**：
- $t$：你要問的時刻。問 $x\left(100\right)$，就把所有的 $t$ 換成 $100$，包括積分上限。
- $t'$：力作用的時刻，會被積分積掉，所以要用不同的符號。

**因果律藏在積分上限 $t$ 裡**：只積到現在，不積未來。

> 以下**不是逐字稿內容**，是補充 $O\left(\Delta t^2\right)$ 為什麼可以丟掉：固定的時間長度裡，脈衝的個數和 $\frac{1}{\Delta t}$ 成正比，每個的誤差是 $\Delta t^2$，加起來的誤差和 $\Delta t$ 成正比，所以趨近於零。

> 【課本補充】課本 p. 136 把這個方法叫做 **Green 函數法（Green's method）**，並把答案寫成 Eqs. (3.116)–(3.118)：
>
> $$
> G\left(t, t'\right) = \begin{cases} \dfrac{1}{m\omega_1}e^{-\beta\left(t-t'\right)}\sin\omega_1\left(t-t'\right) & t \ge t' \\ 0 & t < t' \end{cases} \qquad x\left(t\right) = \int_{-\infty}^{t}F\left(t'\right)G\left(t, t'\right)dt'
> $$
>
> 課本也提醒：這個答案只適用於振子**一開始靜止在平衡點**的情況。

---

## 5. 討論

**檢查答案合不合理**（[▶ 39:44](https://youtu.be/jUBVzfoE7DE?t=2384)）：如果力在 $t_0$ 之前都是零，$x\left(t\right)$ 在 $t < t_0$ 時也應該是零。老師請學生回去檢查。

> 以下**不是逐字稿內容**，是依答案推論的：積分只用到 $t' \le t$。當 $t < t_0$ 時，這些 $t'$ 全都小於 $t_0$，所以 $a\left(t'\right) = 0$，積分等於零，合理。

**三種解法**（[▶ 41:50](https://youtu.be/jUBVzfoE7DE?t=2510)）：

| 外力 | 方法 |
|---|---|
| $\cos\omega t$、$\sin\omega t$ | 直接求特解 |
| 週期函數 | Fourier 級數，再相加 |
| 非週期函數 | Fourier 變換；不存在時用其他變換 |
| 任意函數 | 這一集的脈衝法 |

【Q&A】[▶ 43:57](https://youtu.be/jUBVzfoE7DE?t=2637) 同學懷疑這個方法比較不準。老師回答：有限的 $\Delta t$ 才是近似，取了極限以後是積分的定義，**沒有近似**。

【Q&A】[▶ 45:35](https://youtu.be/jUBVzfoE7DE?t=2735) 同學問：如果一次方項也消掉，再看二次方項，積分不就變成零了？老師回答：對，但一次方項本來就不應該是零，檢查出來也果然不是零。

【課堂討論】[▶ 49:16](https://youtu.be/jUBVzfoE7DE?t=2956) 老師問：以前解 $F_0\cos\omega t$ 時，從頭到尾沒有用到因果律。那個答案對嗎？把 $a\left(t'\right) = \frac{F_0}{m}\cos\omega t'$ 代進這一集的公式，會得到一樣的結果嗎？

同學回答：以前只求特解，把暫態解丟掉，所以沒有管初始條件。老師認為很可能就是這個原因：這一集有用到初始條件（受力之前什麼都沒有），所以必須講因果律。討論到這裡下課。

> 以下**不是逐字稿內容**，是把 $a\left(t'\right) = A_0\cos\omega t'$ 代入的驗算（$A_0 = \frac{F_0}{m}$，$\beta > 0$）。令 $s = t - t'$，用複數表示法：
>
> $$
> x\left(t\right) = \operatorname{Re}\left[A_0e^{-i\omega t}\int_0^{\infty}ds\,\frac{\sin\omega_1s}{\omega_1}e^{-\left(\beta - i\omega\right)s}\right] = \operatorname{Re}\left[\frac{A_0e^{-i\omega t}}{\left(\beta - i\omega\right)^2 + \omega_1^2}\right] = \operatorname{Re}\left[\frac{A_0e^{-i\omega t}}{\omega_0^2 - \omega^2 - 2i\omega\beta}\right]
> $$
>
> 這正是[第 19 集](19-complex-method-fourier-driving-and-average-power.md)的穩定解，所以**結果一樣**。力從無窮久以前就開始作用，暫態解早已衰減完，只剩穩定解。

---

## 6. 一頁速查表

| 概念 / 主題 | 核心公式或結論 | 關鍵推導 / 物理意義 |
|---|---|---|
| 窄脈衝的解 | $\frac{a\Delta t}{\omega_1}e^{-\beta\left(t-t_0\right)}\sin\omega_1\left(t-t_0\right)$，$t > t_0$ | 零次方項消掉，留一次方項 |
| 係數化簡 | $\omega_1 + \frac{\beta^2}{\omega_1} = \frac{\omega_0^2}{\omega_1}$ | $\omega_1^2 + \beta^2 = \omega_0^2$ |
| 切成脈衝 | $a\left(t\right) = \lim_{\Delta t \to 0^+}\sum_n I_n\left(t\right)$ | 和積分的定義相同 |
| 因果律 | 只加 $t_N \le t$ 的脈衝 | 未來的力不影響現在 |
| 任意外力的解 | $x\left(t\right) = \int_{-\infty}^{t}dt'\,\frac{a\left(t'\right)}{\omega_1}e^{-\beta\left(t-t'\right)}\sin\omega_1\left(t-t'\right)$ | 線性疊加後取極限，沒有近似 |
| 適用條件 | 次阻尼；受力前靜止在平衡點 | 初始條件已經包含在內 |

---

## 7. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 脈衝造成的運動，對外力積分得到解 | 第 25 集（8-3）：格林函數 |

---

## 附：本集一句話總結

> **把任意外力切成無限多個窄脈衝，把過去每個脈衝造成的運動加起來，就得到嚴格的解；積分只積到現在的時刻 $t$，因為未來的力不會影響現在。**

---

*筆記依據林立教授「理論力學（一）」8-2 錄影逐字稿（whisper large-v3-turbo，52:46）、黑板影格與 `Thornton & Marion`（5th ed.）§3.9 整理。*
