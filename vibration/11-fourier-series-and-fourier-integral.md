---
course: 振動・波動論（京都大學全學共通科目，2012 前期，前川覺）
episode: 11
lecture: 第 11 回講義
date: 2012-06-29
video: https://youtu.be/s00gVq9p6F4
notes: 無指定課本；章節依影片說明欄（§4.4 フーリエ級数の一般論）
---

# 第 11 集 · 第 11 回：Fourier 級數的一般論、複數指數表示、Fourier 積分 [▶ 影片](https://youtu.be/s00gVq9p6F4)

← 上一集：[10](10-string-vibration-and-initial-conditions.md) ｜ [總目錄](README.md) ｜ 下一集：[12](12-wave-equation-dalembert-sine-wave-reflection.md) →

> **課程**：振動・波動論（Vibration and Wave Theory），京都大學全學共通科目，2012 年度前期 — 第 11 集
> **講者**：前川覺（人間・環境學研究科 教授）
> **來源**：YouTube 錄影逐字稿（1:31:10，YouTube 日語自動字幕）
> **標記說明**：
> - `【口頭】` 講者口頭補充
> - `【課堂討論】` 講者問、學生答
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：「Fourier 級数」聽成「風給数／不利級数／フリエ」、「Fourier 係数」聽成「風エ係数／風利ケース」、「Fourier 積分」聽成「風席フリエ／風への積分」、「任意の」聽成「2位の」、「奇関数」聽成「期間／機関数」、「偶関数」聽成「偶間関数」、「加法定理」聽成「過法り」、「Kronecker のデルタ」聽成「黒ネッカ」、「$\sum$」聽成「3面」、「直流成分」聽成「食成分」、「波長」聽成「8」、「矩形」聽成「区形」、「出欠」聽成「出血」、「試験」聽成「資源」、「京大」聽成「兄大／兄弟」、「自由端」正確。以下正文依數學脈絡還原。

> 上一回把弦的初始形狀展開成正弦函數的和。這回把它一般化成純數學的 **Fourier 級數**：定義在 $[-\pi, \pi]$ 的任意連續函數可以寫成 $\frac{a_0}{2} + \sum\left(a_n\cos nx + b_n\sin nx\right)$，係數由「乘上 $\cos nx$ 或 $\sin nx$ 再積分」求得，關鍵是三角函數的正交性。圖像上：$a_0/2$ 是平均值（直流成分），其餘是在 0 附近振動的交流成分，用波長 $2\pi/n$ 越來越短的偶函數 $\cos$ 與奇函數 $\sin$ 加權相加——物理上就是**分解成基準振動**。接著改寫成**複數指數形式** $f = \sum_{n=-\infty}^{\infty}\alpha_ne^{inx}$，再把區間從 $[-\pi, \pi]$ 拉長到 $[-L, L]$，最後令 $L \to \infty$，求和變成積分，得到 **Fourier 積分公式**。最後老師談到 Fourier 展開的用途（找出股價、車流的週期性），並宣布這是他退休前最後一年的課。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. (1) Fourier 級數展開](#1-1-fourier-級數展開)
  - [1.1 結論先寫](#11-結論先寫)
  - [1.2 $a_0$ 的證明](#12-a_0-的證明)
  - [1.3 $a_n$ 的證明（正交性）](#13-a_n-的證明正交性)
  - [1.4 $b_n$](#14-b_n)
- [2. Fourier 級數展開的意義](#2-fourier-級數展開的意義)
  - [2.1 $a_0$：平均值 = 直流成分](#21-a_0平均值--直流成分)
  - [2.2 $\cos nx$、$\sin nx$：波長越來越短的偶／奇函數](#22-cos-nxsin-nx波長越來越短的偶奇函數)
- [3. (2) Fourier 展開的複數指數表示](#3-2-fourier-展開的複數指數表示)
- [4. 事務聯絡](#4-事務聯絡)
- [5. (3) $f\left(x\right)$ 定義在 $-L \le x \le L$ 的情形](#5-3-fleftxright-定義在--l-le-x-le-l-的情形)
- [6. (4) Fourier 積分](#6-4-fourier-積分)
- [7. Fourier 展開的意義與應用](#7-fourier-展開的意義與應用)
- [8. 演習問題 No.3 的部分解說](#8-演習問題-no3-的部分解說)
- [9. 一頁速查表](#9-一頁速查表)
- [10. 與後續集數的連結](#10-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 說明欄章節 |
|---|---|---|
| Fourier 級數展開（結論） | [▶ 00:00](https://youtu.be/s00gVq9p6F4?t=0) | (1) フーリエ級数展開 |
| Fourier 係數的證明 | [▶ 08:42](https://youtu.be/s00gVq9p6F4?t=522) | フーリエ係数の表式の証明 |
| Fourier 級數展開的意義 | [▶ 24:20](https://youtu.be/s00gVq9p6F4?t=1460) | フーリエ級数展開の意味 |
| 複數指數表示 | [▶ 41:56](https://youtu.be/s00gVq9p6F4?t=2516) | (2) 複素指数関数表示 |
| 事務聯絡 | [▶ 52:02](https://youtu.be/s00gVq9p6F4?t=3122) | 連絡事項 |
| $[-L, L]$ 的情形；補上 $\alpha_n$ | [▶ 59:05](https://youtu.be/s00gVq9p6F4?t=3545) | (3)、(2 続き) |
| Fourier 積分 | [▶ 1:09:30](https://youtu.be/s00gVq9p6F4?t=4170) | (4) フーリエ積分 |
| 意義與應用；演習問題 No.3 | [▶ 1:19:08](https://youtu.be/s00gVq9p6F4?t=4748) | 意味と応用、レポート No.3 |

---

## 1. (1) Fourier 級數展開

[▶ 00:00](https://youtu.be/s00gVq9p6F4?t=0)

上一回：把弦的初始形狀（三角形）展開成正弦函數，求出展開係數，然後各成分做單振動。捏端點、或用二次函數形狀都可以——都是在求展開係數。數學上這就是 **Fourier 級數展開**。

### 1.1 結論先寫

[▶ 06:30](https://youtu.be/s00gVq9p6F4?t=390)

定義在 $-\pi \le x \le \pi$ 的**任意連續函數** $f\left(x\right)$ 可以展開成

$$
f\left(x\right) = \frac{a_0}{2} + \sum_{n=1}^{\infty}\left(a_n\cos nx + b_n\sin nx\right)
$$

展開係數 $a_n$、$b_n$ 叫 **Fourier 成分**或 **Fourier 係數**：

$$
a_0 = \frac{1}{\pi}\int_{-\pi}^{\pi}f\left(x\right)dx, \qquad
a_n = \frac{1}{\pi}\int_{-\pi}^{\pi}f\left(x\right)\cos nx\,dx, \qquad
b_n = \frac{1}{\pi}\int_{-\pi}^{\pi}f\left(x\right)\sin nx\,dx
$$

這是上一回弦振動做法的一般化。下面驗證：若 $f$ 能這樣展開，係數就是這些式子。

### 1.2 $a_0$ 的證明

[▶ 08:42](https://youtu.be/s00gVq9p6F4?t=522)

把展開式兩邊從 $-\pi$ 到 $\pi$ 積分：

$$
\int_{-\pi}^{\pi}f\,dx = \frac{a_0}{2}\int_{-\pi}^{\pi}dx + \sum_{n=1}^{\infty}\left[a_n\int_{-\pi}^{\pi}\cos nx\,dx + b_n\int_{-\pi}^{\pi}\sin nx\,dx\right]
$$

- $n \ge 1$（不為 0），$\int_{-\pi}^{\pi}\cos nx\,dx = \left[\frac{1}{n}\sin nx\right]_{-\pi}^{\pi} = 0$（$\sin\left(\pm n\pi\right) = 0$）。
- $\sin nx$ 是**奇函數**，從 $-\pi$ 到 $\pi$ 積分不用算就是 0。
- 只剩第一項：$\frac{a_0}{2}\cdot 2\pi = a_0\pi$。

$$
a_0 = \frac{1}{\pi}\int_{-\pi}^{\pi}f\left(x\right)dx
$$

### 1.3 $a_n$ 的證明（正交性）

[▶ 11:30](https://youtu.be/s00gVq9p6F4?t=690)

兩邊乘 $\cos nx$ 再積分。展開式裡的求和指標和這個 $n$ 無關，為了區別改名為 $m$：

$$
\int_{-\pi}^{\pi}f\cos nx\,dx = \frac{a_0}{2}\int_{-\pi}^{\pi}\cos nx\,dx + \sum_{m=1}^{\infty}a_m\int_{-\pi}^{\pi}\cos mx\cos nx\,dx + \sum_{m=1}^{\infty}b_m\int_{-\pi}^{\pi}\sin mx\cos nx\,dx
$$

- 第一項：$n \ge 1$，積分為 0。
- 第三項：$\sin$（奇）× $\cos$（偶）= 奇函數，從 $-\pi$ 到 $\pi$ 積分為 0。
- 第二項：偶 × 偶 = 偶函數，不一定為 0，要算。

**積化和差**：

$$
\int_{-\pi}^{\pi}\cos mx\cos nx\,dx = \frac{1}{2}\int_{-\pi}^{\pi}\left[\cos\left(m + n\right)x + \cos\left(m - n\right)x\right]dx
$$

- **$m \ne n$**：$\dfrac{1}{2}\left[\dfrac{\sin\left(m + n\right)x}{m + n} + \dfrac{\sin\left(m - n\right)x}{m - n}\right]_{-\pi}^{\pi} = 0$（$m \pm n$ 是整數）。
- **$m = n$**（上一回提醒過：不能除以 $m - n = 0$）：$\dfrac{1}{2}\int_{-\pi}^{\pi}\left(\cos 2nx + 1\right)dx = \pi$。

用 Kronecker delta 合起來：

$$
\int_{-\pi}^{\pi}\cos mx\cos nx\,dx = \pi\,\delta_{mn}
$$

所以

$$
\int_{-\pi}^{\pi}f\cos nx\,dx = \sum_{m=1}^{\infty}a_m\pi\delta_{mn} = a_n\pi
$$

$m$ 跑過所有值，但只有 $m = n$ 那一項留下：

$$
a_n = \frac{1}{\pi}\int_{-\pi}^{\pi}f\left(x\right)\cos nx\,dx
$$

### 1.4 $b_n$

[▶ 21:00](https://youtu.be/s00gVq9p6F4?t=1260)

兩邊乘 $\sin nx$ 再積分。$\cos mx\sin nx$ 是奇函數 → 0；$\sin mx\sin nx$ 是奇 × 奇 = 偶函數，同樣計算（老師說自己確認）得 $\int_{-\pi}^{\pi}\sin mx\sin nx\,dx = \pi\delta_{mn}$。所以

$$
b_n = \frac{1}{\pi}\int_{-\pi}^{\pi}f\left(x\right)\sin nx\,dx
$$

---

## 2. Fourier 級數展開的意義

[▶ 24:20](https://youtu.be/s00gVq9p6F4?t=1460)

### 2.1 $a_0$：平均值 = 直流成分

[▶ 25:00](https://youtu.be/s00gVq9p6F4?t=1500)

- $\int_{-\pi}^{\pi}f\,dx$ 是 $f$ 底下的面積（考慮正負）。
- 高度 $\frac{a_0}{2}$、寬 $2\pi$ 的長方形面積 = $a_0\pi$ = 那個積分。
- 所以 $\frac{a_0}{2}$ 就是把 $f$ 的面積**換成等面積長方形**時的高度 = $f$ 的平均值。

扣掉這個常數後，剩下的 $f - \frac{a_0}{2}$ 積分為 0，只剩在 0 附近振動的成分。

**類比電流**（[▶ 29:30](https://youtu.be/s00gVq9p6F4?t=1770)）：電壓對時間固定 = **直流**；在 0 附近振動 = **交流**。直流成分上再疊交流成分的電壓也存在。$\frac{a_0}{2}$ 相當於直流成分（整個區域固定的值），其餘在 0 附近振動的交流成分，用 $\sin$、$\cos$ 展開。

### 2.2 $\cos nx$、$\sin nx$：波長越來越短的偶／奇函數

[▶ 32:00](https://youtu.be/s00gVq9p6F4?t=1920)

**波長**：$x$ 前進 $\lambda$ 時 $\cos nx$ 回到原值，相位前進 $2\pi$：

$$
n\lambda = 2\pi \quad \Longrightarrow \quad \lambda = \frac{2\pi}{n}
$$

$n = 1, 2, 3, \ldots$ 越大，**波長越短**、波越細。

老師在 $[-\pi, \pi]$ 上畫了：

- $\cos x$、$\cos 2x$、$\cos 3x$：**偶函數**，越來越細。
- $\sin x$、$\sin 2x$、$\sin 3x$：**奇函數**，越來越細。

這些圖的高度都是 1；前面的 $a_n$、$b_n$ 就是改變高度，表示**第 $n$ 個波含多少**。

> Fourier 級數展開 = 用偶函數的週期函數（$\cos$）和奇函數的週期函數（$\sin$）**加權相加**來表示函數。

上一回的三角形就是這樣：先用一個半波近似，再一點點加減更細的波修正。數學上只是這些式子，**物理上就是分解成基準振動**。

---

## 3. (2) Fourier 展開的複數指數表示

[▶ 41:56](https://youtu.be/s00gVq9p6F4?t=2516)

用

$$
\cos nx = \frac{1}{2}\left(e^{inx} + e^{-inx}\right), \qquad \sin nx = \frac{1}{2i}\left(e^{inx} - e^{-inx}\right)
$$

代入展開式並整理：

$$
f\left(x\right) = \frac{a_0}{2} + \sum_{n=1}^{\infty}\left[\frac{a_n - ib_n}{2}e^{inx} + \frac{a_n + ib_n}{2}e^{-inx}\right]
$$

（$\frac{b_n}{2i} = -\frac{ib_n}{2}$。）

**定義**（[▶ 45:30](https://youtu.be/s00gVq9p6F4?t=2730)）：

$$
\alpha_0 = \frac{a_0}{2}, \qquad \alpha_n = \frac{a_n - ib_n}{2}
$$

**$\alpha_{-n}$ 是什麼**：照定義 $\alpha_{-n} = \frac{1}{2}\left(a_{-n} - ib_{-n}\right)$。用係數公式把 $n$ 換成 $-n$：

- $a_{-n} = \frac{1}{\pi}\int f\cos\left(-nx\right)dx = a_n$（$\cos$ 是偶函數）
- $b_{-n} = \frac{1}{\pi}\int f\sin\left(-nx\right)dx = -b_n$（$\sin$ 是奇函數）

所以

$$
\alpha_{-n} = \frac{a_n + ib_n}{2}
$$

正好是 $e^{-inx}$ 的係數。於是

$$
f\left(x\right) = \alpha_0 + \sum_{n=1}^{\infty}\left(\alpha_ne^{inx} + \alpha_{-n}e^{-inx}\right) = \sum_{n=-\infty}^{\infty}\alpha_ne^{inx}
$$

（$n = 0$ 時 $e^0 = 1$，得到 $\alpha_0$；$n$ 為負也包含在內。）

- $f$ 是實函數，但展開用的是複數；而且 **$\alpha_n$ 是複數**（含 $i$）。
- 用指數函數改寫後，非常簡潔。

**$\alpha_n$ 的公式**（[▶ 1:03:14](https://youtu.be/s00gVq9p6F4?t=3794)，老師講到 (3) 才發現忘了講，回頭補上）：代入 $a_n$、$b_n$：

$$
\alpha_n = \frac{1}{2\pi}\int_{-\pi}^{\pi}f\left(x\right)\left(\cos nx - i\sin nx\right)dx = \frac{1}{2\pi}\int_{-\pi}^{\pi}f\left(x\right)e^{-inx}dx
$$

> 係數 = 原函數乘上 $e^{-inx}$ 再積分。

---

## 4. 事務聯絡

[▶ 52:02](https://youtu.be/s00gVq9p6F4?t=3122)

`【口頭】`

- 點名（和成績無關，只是想知道出席情況）。上到第 10–11 回還來的人很認真，寫名字就當作「一定合格」的決心書；不要幫沒來的朋友代簽。過去有人名單上有名字、報告三次全交卻還是不及格，老師很失落。
- 有人在報告意見欄要求發答案——每次截止日都有發，沒拿到的人自己注意。有人要考古題——**演習問題就是考古題**，考試會出這種程度的題目，考前務必複習。
- 期末考 **8 月 3 日**。
- 老師**明年春天退休**，今年是最後一次上這門課。想著「明年再修」的人，明年老師已經不在了，請今年就過。7 月還有 3–4 次課，後期沒有課，等於是在京大的最終講義。復習可以用京大 OCW 的錄影。

---

## 5. (3) $f\left(x\right)$ 定義在 $-L \le x \le L$ 的情形

[▶ 59:05](https://youtu.be/s00gVq9p6F4?t=3545)

$[-\pi, \pi]$ 的限制很麻煩，想把區域擴大，最後擴到 $-\infty$ 到 $\infty$（只在某區間有定義的函數，外面就當作 0）。

先考慮 $f$ 定義在 $[-L, L]$。把它拉伸 $\pi/L$ 倍：令

$$
z = \frac{\pi}{L}x
$$

$x$ 從 $-L$ 到 $L$ 時 $z$ 從 $-\pi$ 到 $\pi$，所以把 $f\left(x\right) = f\left(\frac{L}{\pi}z\right)$ 看成 $z$ 的函數，就能套用 (2)：

$$
\alpha_n = \frac{1}{2\pi}\int_{-\pi}^{\pi}f\left(\frac{L}{\pi}z\right)e^{-inz}dz
$$

換回 $x$：$z = \frac{\pi}{L}x$，$dz = \frac{\pi}{L}dx$，

$$
\alpha_n = \frac{1}{2L}\int_{-L}^{L}f\left(x\right)e^{-i\frac{n\pi}{L}x}dx, \qquad
f\left(x\right) = \sum_{n=-\infty}^{\infty}\alpha_ne^{i\frac{n\pi}{L}x}
$$

---

## 6. (4) Fourier 積分

[▶ 1:09:30](https://youtu.be/s00gVq9p6F4?t=4170)

讓 $L \to \infty$。

**改寫**：令

$$
k_n = \frac{n\pi}{L}, \qquad g\left(k_n\right) = \frac{L}{\pi}\alpha_n = \frac{1}{2\pi}\int_{-L}^{L}f\left(x\right)e^{-ik_nx}dx
$$

級數變成

$$
f\left(x\right) = \sum_{n=-\infty}^{\infty}\alpha_ne^{ik_nx} = \sum_{n=-\infty}^{\infty}g\left(k_n\right)e^{ik_nx}\frac{\pi}{L}
$$

**$\pi/L$ 是什麼**（[▶ 1:14:00](https://youtu.be/s00gVq9p6F4?t=4440)）：$k_{n+1} - k_n = \pi/L$，就是相鄰 $k$ 的**間隔** $\Delta k$：

$$
f\left(x\right) = \sum_{n=-\infty}^{\infty}g\left(k_n\right)e^{ik_nx}\,\Delta k
$$

**$L \to \infty$**：$\Delta k \to 0$，$k$ 的間隔縮緊。「函數值 × 間隔」全部加起來，正是**積分的定義**（用長方形分割求面積）。所以

$$
f\left(x\right) = \int_{-\infty}^{\infty}g\left(k\right)e^{ikx}dk, \qquad
g\left(k\right) = \frac{1}{2\pi}\int_{-\infty}^{\infty}f\left(x\right)e^{-ikx}dx
$$

這組式子叫 **Fourier 積分公式（フーリエ積分公式）**。

`【口頭】` 數學課或進了學部後，會遇到用 Fourier 變換、Fourier 積分大量計算。它們的源頭都是最初的 $\sin$、$\cos$ 展開：$e^{ikx}$ 對應 $\sin$、$\cos$，把原函數用**週期函數**展開（從求和變成積分）。

---

## 7. Fourier 展開的意義與應用

[▶ 1:19:08](https://youtu.be/s00gVq9p6F4?t=4748)

`【口頭】` 用週期函數展開不只用在振動波動：

- **股價、匯率**：把時間變化的圖做 Fourier 展開，就是在分析其中含有哪些**週期性**。可以某種程度預測未來；兩個現象若有相同週期，可能彼此相關。
- **高速公路車流量**：每小時量一次、量十年，做 Fourier 展開，就看得到年週期、月週期、日週期。

> Fourier 展開的意義：**找出現象中隱含的週期性**。

---

## 8. 演習問題 No.3 的部分解說

[▶ 1:21:56](https://youtu.be/s00gVq9p6F4?t=4916)

報告 No.3 是非常重要的問題（連續體基準振動的展開），也是考古題。

**題目（ハ）**：長 $L$ 的棒，右端（$x = L$）固定在牆上，左端（$x = 0$）自由。從左側施力，把左端壓縮微小長度 $b$，在 $t = 0$ 時突然撤掉力。以位移為縱軸畫出初始位移 $u_0\left(x\right)$，並寫出函數形式。——之後要用固定端 + 自由端的條件求振動狀態。這一小題做不出來，後面都做不了，靠的是物理直覺。

- $x = 0$：位移 $b$。
- $x = L$：牆，完全不伸縮，位移 0。
- 中間呢？

`【課堂討論】` 老師點了一位學生回答，再讓全班舉手投票四個選項：(1) 上凸、(2) 下凸、(3) 直線、(4) 彎一次。選 2 的 0 人，選 3 的最多，選 4 的 3–5 人。老師說答案是 **(3) 直線**：棒是完全均勻的，壓縮在各處均勻分配。

$$
u_0\left(x\right) = b\left(1 - \frac{x}{L}\right)
$$

（老師只說「直線、這端 $b$、那端 0」；上式是依此寫出的。）

---

## 9. 一頁速查表

**Fourier 級數**（$-\pi \le x \le \pi$）

$$
f = \frac{a_0}{2} + \sum_{n=1}^{\infty}\left(a_n\cos nx + b_n\sin nx\right), \quad
a_n = \frac{1}{\pi}\int_{-\pi}^{\pi}f\cos nx\,dx\ \left(n \ge 0\right), \quad
b_n = \frac{1}{\pi}\int_{-\pi}^{\pi}f\sin nx\,dx
$$

關鍵一步（正交性）：$\int_{-\pi}^{\pi}\cos mx\cos nx\,dx = \int_{-\pi}^{\pi}\sin mx\sin nx\,dx = \pi\delta_{mn}$，$\int_{-\pi}^{\pi}\sin mx\cos nx\,dx = 0$（奇函數）。

**意義**：$a_0/2$ = 平均（直流）；$\cos nx$（偶）、$\sin nx$（奇）的波長 $2\pi/n$；係數 = 各基準振動的權重。

**複數形式**

$$
f = \sum_{n=-\infty}^{\infty}\alpha_ne^{inx}, \qquad \alpha_n = \frac{1}{2\pi}\int_{-\pi}^{\pi}f\,e^{-inx}dx, \qquad \alpha_n = \frac{a_n - ib_n}{2},\ \alpha_{-n} = \frac{a_n + ib_n}{2}
$$

**區間 $[-L, L]$**（$z = \pi x/L$）

$$
f = \sum_{n}\alpha_ne^{in\pi x/L}, \qquad \alpha_n = \frac{1}{2L}\int_{-L}^{L}f\,e^{-in\pi x/L}dx
$$

**Fourier 積分**（$k_n = n\pi/L$，$g = \frac{L}{\pi}\alpha_n$，$\Delta k = \pi/L \to 0$）

$$
f\left(x\right) = \int_{-\infty}^{\infty}g\left(k\right)e^{ikx}dk, \qquad g\left(k\right) = \frac{1}{2\pi}\int_{-\infty}^{\infty}f\left(x\right)e^{-ikx}dx
$$

---

## 10. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| $e^{ikx}$ 的疊加 | 第 12 回正弦波 $e^{i\left(kx - \omega t\right)}$；第 13 回平面波 |
| Fourier 積分（連續的 $k$） | 第 13–14 回波的重疊、波包 |
| 找出週期性 | 第 14 回拍（兩個頻率的重疊） |

---

## 附：本集一句話總結

> **任何函數都能寫成「平均值 + 波長越來越短的 $\cos$、$\sin$ 加權和」，權重由正交性一乘一積分求得；改寫成 $\sum\alpha_ne^{inx}$、再讓區間無限長，求和就變成 Fourier 積分——物理上它就是把現象分解成基準振動、找出其中的週期性。**

---

*筆記依據前川覺「振動・波動論」第 11 回講義錄影逐字稿（YouTube 日語自動字幕，1:31:10）整理。板書影格因 YouTube 存取限制本次未核對。*
