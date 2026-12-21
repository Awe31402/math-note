---
course: 數值分析（臺大機械系，黃美嬌；臺大開放式課程 110S101）
episode: 7
lecture: CH7 Ordinary Differential Equation (II)
date: 未標示（OCW 110S101 錄影）
video: https://youtu.be/S9BIb3KdWZk
notes: 講義 `7_講義_CH7 Ordinary Differential Equation (II).pdf` pp. 1–11
---

# 第 7 集 · CH7：常微分方程式（II）——數值穩定性與邊界值問題 [▶ 影片](https://youtu.be/S9BIb3KdWZk)

← 上一集：[06](06-ordinary-differential-equation-1.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[08](08-partial-differential-equation-1.md) →

> **課程**：數值分析（Numerical Analysis），臺大機械工程學系，臺大開放式課程 110S101 — 第 7 集
> **講者**：黃美嬌教授
> **來源**：YouTube 錄影逐字稿（1:18:31，whisper large-v3-turbo）＋ 講義 `7_講義_CH7 Ordinary Differential Equation (II).pdf` pp. 1–11
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【講義補充】` 講義有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：本集最要緊的一處是 whisper 把「**複數**」聽成「**負數**」（例如「λ in general 來講它是一個負數，是一個 complex number」、「這 n 個 eigenvalue in general 來講當然也是負數的」），依講義 $\lambda\in\mathbb C$ 一律還原為「複數」。其他：「實部／虛部」聽成「十步／實步／虛步」，「測試例」聽成「測試力」，「special case」聽成「spatial case」，「$\rho$」聽成「Low／ロ」，「$\sin\theta$」聽成「Σθ」，「倒數」聽成「導數」，「圓心」聽成「圓星／圓形／原型」，「單位圓」聽成「單位員／單位元」，「收斂」聽成「收散／修煉」，「括號」聽成「關號」，「$1+$」聽成「E 加」，「fl」聽成「Apple L／FL」，「physical instability」聽成「fiscal instability」，「governing equation」聽成「government equation」，「差分方程式」聽成「超分／插分方程式」，「數值方法」聽成「素質方法」，「求解／求根」聽成「囚結／囚根」，「常係數」聽成「長細數」，「$U$ 向量」聽成「優向量」，「eigenvalue」聽成「ItemValue」，「斜率」聽成「邪律／寫率」，「猜」聽成「拆／踩」，「初猜值」聽成「出差值」，「secant method」聽成「second measure」，「trial and error」聽成「try narrow」，「$g$ 函數」聽成「記函數」，「$u_1$」聽成「UE」，「有限差分法」聽成「有線差分法」，「近似解」聽成「近視節」，「truncation error」聽成「tuncation elo／Trumpation L」，「rounding error」聽成「Rounding Elo／Rounding Arrow」，「Euler／Crank-Nicolson／leap-frog／Runge-Kutta」的誤聽同第 06 集。以下正文一律依講義還原，不再逐處標註。

> 上一集只談**準確性**（truncation error）。這一集談另一半：電腦解差分方程式時產生的 **rounding error** 會不會在迭代中爆掉，也就是**數值穩定性**。用最簡單的測試題 $y'=\lambda y$（$\lambda$ 是複數），在 $\lambda dt$ 平面上畫出 forward Euler、backward Euler、Crank-Nicolson、leap-frog、Runge-Kutta 各自的**穩定區域**，並和真解比較；再用 backward Euler 說明「收斂不代表對」——Taylor 級數的**收斂半徑**才是 truncation error 分析有意義的範圍。最後談聯立方程式的穩定性，以及**邊界值問題**的兩種解法：**shooting method**（配 secant 求根）和**有限差分法**。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. Truncation error vs rounding error：穩定性問題](#1-truncation-error-vs-rounding-error穩定性問題)
- [2. 測試題 y′ = λy 與 λdt 平面](#2-測試題-y--λy-與-λdt-平面)
- [3. Forward Euler 的穩定性](#3-forward-euler-的穩定性)
  - [3.1 Rounding error 和解的放大倍數相同](#31-rounding-error-和解的放大倍數相同)
  - [3.2 數值不穩定 vs 物理不穩定](#32-數值不穩定-vs-物理不穩定)
  - [3.3 穩定區域：以 (−1, 0) 為圓心的單位圓](#33-穩定區域以-1-0-為圓心的單位圓)
- [4. Backward Euler 的穩定性](#4-backward-euler-的穩定性)
  - [4.1 穩定區域：以 (1, 0) 為圓心的單位圓外部](#41-穩定區域以-1-0-為圓心的單位圓外部)
  - [4.2 收斂的答案也可能是錯的](#42-收斂的答案也可能是錯的)
  - [4.3 原因：Taylor 級數的收斂半徑](#43-原因taylor-級數的收斂半徑)
  - [4.4 六個區域逐一檢查](#44-六個區域逐一檢查)
- [5. Crank-Nicolson 的穩定性](#5-crank-nicolson-的穩定性)
- [6. Leap-frog 的穩定性](#6-leap-frog-的穩定性)
- [7. Runge-Kutta 的穩定性](#7-runge-kutta-的穩定性)
- [8. 小結：隱性 vs 顯性](#8-小結隱性-vs-顯性)
- [9. 聯立方程式的穩定性](#9-聯立方程式的穩定性)
- [10. 邊界值問題](#10-邊界值問題)
- [11. Shooting method](#11-shooting-method)
  - [11.1 把邊界值問題變成初始值問題](#111-把邊界值問題變成初始值問題)
  - [11.2 怎麼重猜：變成求根問題（secant method）](#112-怎麼重猜變成求根問題secant-method)
- [12. 有限差分法](#12-有限差分法)
- [13. 本章心得](#13-本章心得)
- [14. 一頁速查表](#14-一頁速查表)
- [15. 與後續集數的連結](#15-與後續集數的連結)
- [附：本集一句話總結](#附本集一句話總結)
- [⚠️ 待確認清單](#️-待確認清單)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 講義 |
|---|---|---|
| Truncation vs rounding error、穩定性問題 | [▶ 00:00](https://youtu.be/S9BIb3KdWZk?t=0) | — |
| 測試題 $y'=\lambda y$、$\lambda dt$ 平面 | [▶ 03:36](https://youtu.be/S9BIb3KdWZk?t=216) | p. 1 |
| Forward Euler 穩定性 | [▶ 08:43](https://youtu.be/S9BIb3KdWZk?t=523) | pp. 1–2 |
| Backward Euler 穩定性、收斂半徑、六區域 | [▶ 19:57](https://youtu.be/S9BIb3KdWZk?t=1197) | pp. 2–6 |
| Crank-Nicolson 穩定性 | [▶ 39:59](https://youtu.be/S9BIb3KdWZk?t=2399) | p. 6 |
| Leap-frog 穩定性 | [▶ 42:32](https://youtu.be/S9BIb3KdWZk?t=2552) | p. 7 |
| Runge-Kutta 穩定性與證明 | [▶ 49:18](https://youtu.be/S9BIb3KdWZk?t=2958) | pp. 7–8 |
| 小結、聯立方程式 | [▶ 55:28](https://youtu.be/S9BIb3KdWZk?t=3328) | pp. 8–9 |
| 邊界值問題、shooting method | [▶ 58:36](https://youtu.be/S9BIb3KdWZk?t=3516) | pp. 9–10 |
| 有限差分法 | [▶ 1:11:35](https://youtu.be/S9BIb3KdWZk?t=4295) | p. 11 |
| 本章心得 | [▶ 1:15:49](https://youtu.be/S9BIb3KdWZk?t=4549) | — |

> 註：講義每頁印兩張投影片，頁碼以 PDF 頁碼（頁尾數字）為準。

---

## 1. Truncation error vs rounding error：穩定性問題

[▶ 00:00](https://youtu.be/S9BIb3KdWZk?t=0)【口頭】前面介紹 ODE 數值方法時只談了準確性，嚴格說只談了 **truncation error**：用只有加減乘除的**差分公式**代替微分，兩者之間的誤差。推導時我們掌握的是「差分方程式的答案」和「微分方程式的答案」差多少。

但差分公式要丟進電腦迭代，電腦計算又會產生新的誤差 **rounding error**：電腦算的是差分方程式的答案，但又算不準。所以最後拿到的答案和最一開始想要的微分方程式答案之間：

$$
\underbrace{\text{ODE 真解}\ \xrightarrow{\ \text{truncation error}\ }\ \text{差分方程式真解}}_{\text{準確性}}\ \xrightarrow{\ \text{rounding error}\ }\ \text{電腦算出的答案}.
$$

這一集談後面那段。這個誤差控制不好，可以**遠大於** truncation error，讓電腦迭代出完完全全錯誤的答案——這就是數值方法的**穩定性**問題。

【口頭】[▶ 02:33](https://youtu.be/S9BIb3KdWZk?t=153) 穩定性分析其實蠻困難的。本課只用一個很簡單的例題說明穩定性是怎麼回事，和分析的基本方法。實際的 PDE、ODE 很複雜，會遇到額外的數學困難，要 case by case 解決，不在本課範圍。

---

## 2. 測試題 y′ = λy 與 λdt 平面

[▶ 03:36](https://youtu.be/S9BIb3KdWZk?t=216)（講義 p. 1）前面的 $f$ 可以是任意函數。談穩定性時看一個特例（special case）：$f$ 正比於 $y$：

$$
y'\left(t\right)=f\left(t,y\right)=\lambda y\left(t\right),\qquad y\left(0\right)=y_0,\qquad
\lambda=\lambda_r+i\lambda_i\in\mathbb C\quad\left(i=\sqrt{-1}\right).
$$

**真解**（[▶ 04:37](https://youtu.be/S9BIb3KdWZk?t=277)）：

$$
y\left(t\right)=y_0\exp\left(\lambda t\right)=y_0\exp\left(\lambda_rt\right)\left(\cos\left(\lambda_it\right)+i\sin\left(\lambda_it\right)\right).
$$

- $\lambda_r>0$：$\left|y\right|$ 隨時間越來越大，$t\to\infty$ 時發散。
- $\lambda_r=0$：大小不變。
- $\lambda_r<0$：大小越來越小，趨近 0。
- 虛部讓它以**振盪**方式趨近 0 或發散，週期 $2\pi/\lambda_i$。

講義：$\lambda_r\le0$ 時，$y\left(t\right)$ 對所有 $t\ge0$ 有界（不發散）。

**$\lambda dt$ 平面**（[▶ 06:39](https://youtu.be/S9BIb3KdWZk?t=399)）：橫軸 $\lambda_rdt$、縱軸 $\lambda_idt$。$\lambda$ 是題目給的；$dt$ 是使用者切網格時自己決定的。

- 真解：$\lambda dt$ 落在**左半平面**（實部 $\le0$）不發散，右半平面發散。
- 接下來對每個數值方法，找出它的差分方程式「發散／不發散」的區域，和真解比較。最理想的是：真解發散時數值解也發散、真解收斂時數值解也收斂。

【口頭】[▶ 08:13](https://youtu.be/S9BIb3KdWZk?t=493) 差分方程式和 ODE 只差 truncation error（$dt^2$、$dt^3$、$dt^4$……），看起來兩者應該一致。真的會如此嗎？答案是不會，因為現在多了 rounding error。

---

## 3. Forward Euler 的穩定性

### 3.1 Rounding error 和解的放大倍數相同

[▶ 08:43](https://youtu.be/S9BIb3KdWZk?t=523)（講義 p. 1）forward Euler 用左端點為高的長方形近似面積（單步、顯性、一階）。測試題 $f_n=\lambda y_n$：

$$
y_{n+1}=y_n+dt\,f_n=y_n+dt\,\lambda y_n=\left(1+\lambda dt\right)y_n .
$$

每迭代一次就乘一次 $\left(1+\lambda dt\right)$。

**Rounding error 怎麼變化**（[▶ 10:14](https://youtu.be/S9BIb3KdWZk?t=614)）：$fl\left(y_n\right)$ 表示電腦裡最接近 $y_n$ 的 machine number。暫時**忽略** $1+\lambda dt$ 本身的 rounding error，只看隱含在 $y_n,y_{n+1},\dots$ 裡的 rounding error 隨迭代怎麼變：

$$
fl\left(y_{n+1}\right)=\left(1+\lambda dt\right)fl\left(y_n\right).
$$

令 $fl\left(y_n\right)=y_n+e_n$，$e_n$ 是 round-off error。代入：

$$
y_{n+1}+e_{n+1}=\left(1+\lambda dt\right)\left(y_n+e_n\right).
$$

減掉差分方程式 $y_{n+1}=\left(1+\lambda dt\right)y_n$（[▶ 12:47](https://youtu.be/S9BIb3KdWZk?t=767)）：

$$
e_{n+1}=\left(1+\lambda dt\right)e_n\quad\Longrightarrow\quad e_n=\left(1+\lambda dt\right)^ne_0\to\infty\ \text{ if }\ \left|1+\lambda dt\right|>1 .
$$

**Rounding error 的變化趨勢和差分方程式解的變化趨勢一模一樣**——因為測試題是線性的。所以以下直接討論「差分方程式的解是否發散」，結論同時適用於 rounding error。

另一個角度，差分方程式的解是

$$
y_n=\left(1+\lambda dt\right)^ny_0\to\infty\ \text{ if }\ \left|1+\lambda dt\right|>1,\ \text{ even if }\ \lambda_r\le0 .
$$

### 3.2 數值不穩定 vs 物理不穩定

[▶ 14:17](https://youtu.be/S9BIb3KdWZk?t=857)

- **Numerical instability**：差分方程式的解發散（等同 rounding error 發散）。
- **Physical instability**：ODE 真解發散（$\lambda_r>0$）。若 ODE 是某個物理現象的 governing equation，真解發散代表物理現象本身發散。

兩者發散的條件**未必相同**。講義：forward Euler 在 $\lambda_r\le0$ 時也可能發散，是 numerical instability instead of physical instability。

### 3.3 穩定區域：以 (−1, 0) 為圓心的單位圓

[▶ 15:48](https://youtu.be/S9BIb3KdWZk?t=948)（講義 p. 2）穩定條件 $\left|1+\lambda dt\right|\le1$，分實部虛部：

$$
\left(1+\lambda_rdt\right)^2+\left(\lambda_idt\right)^2\le1 .
$$

在 $\lambda dt$ 平面上，是**以 $\left(-1,0\right)$ 為圓心、半徑 1 的圓的內部**。

- 真解只要在左半平面就不發散；但 forward Euler 即使在左半平面，只要不在這個圓裡，差分方程式就發散、rounding error 也發散，給的答案完全錯誤。
- 一個數值方法要能用，起碼要收斂。所以 forward Euler 只能在這個圓裡面用。

**這是對 $dt$ 的限制**（[▶ 17:22](https://youtu.be/S9BIb3KdWZk?t=1042)）：$\lambda$ 是題目給的；$dt$ 調大可能跑出圓外，調小可能跑進圓裡。講義：a limitation on the magnitude of $dt$ besides the consideration of accuracy（準確性之外，對 $dt$ 大小的另一個限制）。

**例：$\lambda$ 是純虛數**（[▶ 18:25](https://youtu.be/S9BIb3KdWZk?t=1105)）：$dt$ 是實數，$\lambda dt$ 永遠是純虛數、永遠在 $y$ 軸上，不管 $dt$ 多小都進不了圓——程式怎麼跑都發散，是 useless 的。

【口頭】[▶ 19:26](https://youtu.be/S9BIb3KdWZk?t=1166) 這裡只談「會不會發散」，不談準不準。準確性能控制的只有 truncation error（設計方法時讓它越小越好）。rounding error 只要求不發散；不發散但究竟多大不容易評估，通常都是 acceptable 的。

---

## 4. Backward Euler 的穩定性

### 4.1 穩定區域：以 (1, 0) 為圓心的單位圓外部

[▶ 19:57](https://youtu.be/S9BIb3KdWZk?t=1197)（講義 p. 2）隱性方法，用右端點為高的長方形：

$$
y_{n+1}=y_n+dt\,f_{n+1}=y_n+dt\,\lambda y_{n+1}
\ \Longrightarrow\
\left(1-\lambda dt\right)y_{n+1}=y_n
\ \Longrightarrow\
y_{n+1}=\left(1-\lambda dt\right)^{-1}y_n,\quad y_n=\left(1-\lambda dt\right)^{-n}y_0 .
$$

不發散 ⇔ $\left|\left(1-\lambda dt\right)^{-1}\right|\le1$ ⇔ $\left|1-\lambda dt\right|\ge1$：

$$
\left(1-\lambda_rdt\right)^2+\left(\lambda_idt\right)^2\ge1,
$$

**以 $\left(1,0\right)$ 為圓心、半徑 1 的圓的外部**都穩定。

**值得深思的地方**（[▶ 22:29](https://youtu.be/S9BIb3KdWZk?t=1349)）：

1. 穩定範圍比 forward Euler **大非常多**（一個是小圓內，一個是小圓外的整個平面）。隱性方法對 rounding error 的控制通常優於顯性方法。
2. 左半平面全部收斂，和真解一致（準不準是另一回事，至少收斂）。

### 4.2 收斂的答案也可能是錯的

[▶ 23:32](https://youtu.be/S9BIb3KdWZk?t=1412) 右半平面很有趣：真解在右半平面**全部發散**；backward Euler 在圓內發散（和真解一樣），但在**圓外收斂**。所以在右半平面圓外，真解發散、數值解卻收斂——這個收斂的答案反而是錯的，而且和發散的真解比，絕對誤差當然是發散的，完全不能接受。

講義：Inconsistent with the exact solution when $\lambda_rdt>0$ and $\left|1-\lambda dt\right|\ge1$！

【口頭】這就是一直強調的：**收斂不收斂（穩定不穩定）是一回事，準不準又是另一回事**，數值方法裡要分開探討。電腦給一個收斂的答案時不能高興得太早。

【口頭】[▶ 25:07](https://youtu.be/S9BIb3KdWZk?t=1507) 幸好大自然和大多數工業應用中，系統一般不會發散（大自然一定有 damping），所以設計、測試數值方法時，目標還是希望得到收斂的答案。

### 4.3 原因：Taylor 級數的收斂半徑

[▶ 25:38](https://youtu.be/S9BIb3KdWZk?t=1538)（講義 pp. 2–3）為什麼真解和數值解的收斂發散情形可以差那麼大？回頭反省設計數值方法時疏忽了什麼。

令 $z\equiv\lambda dt$（複數）。backward Euler 裡出現 $\left(1-z\right)^{-1}$。前面求 truncation error 的做法是：把差分公式做 Taylor 展開，和 $y_{n+1}$ 真正的 Taylor 展開比對，低階項 match，剩下的 leading order term 就是 truncation error。

**這個做法有個限制**（[▶ 27:14](https://youtu.be/S9BIb3KdWZk?t=1634)）：Taylor 級數不一定收斂，它有**收斂半徑**。指數、正弦、餘弦的收斂半徑是無窮大（微積分教過）；但 $\frac{1}{1-z}$ 對 $z=0$（$dt\to0$）展開，只在 $\left|z\right|<1$ 時才收斂、而且才收斂到 $\frac{1}{1-z}$。設計數值方法時，這個收斂半徑通常被忽略了，其實它是很重要的關鍵。

**兩個級數**（[▶ 28:44](https://youtu.be/S9BIb3KdWZk?t=1724)，講義 p. 3）：$y'=\lambda y$ 的真解 $y\left(t\right)=y\left(0\right)e^{\lambda t}$，從 $t_n$ 到 $t_{n+1}$：

$$
\left(1\right)\quad y_{n+1}=e^{\lambda dt}y_n=e^zy_n,\qquad e^z=1+z+\frac{1}{2!}z^2+\frac{1}{3!}z^3+\cdots\quad\text{for }\left|z\right|<\infty ;
$$
$$
\left(2\right)\quad y_{n+1}=\frac{y_n}{1-\lambda dt}=\frac{y_n}{1-z},\qquad\frac{1}{1-z}=1+z+z^2+\cdots\quad\text{for }\left|z\right|<1 .
$$

前兩項 $1$、$z$ 一樣，從 $z^2$（$dt^2$）開始不同：每步誤差 $dt^2$、累積 $dt$，一階——這就是前面說的。但 $\frac{1}{1-z}$ 的級數有收斂半徑 1，**只有在 $\left|z\right|<1$ 時，「前兩項 match」才有意義**；超過收斂半徑，級數根本不收斂，match 第一、二項完全沒有意義。

**兩個圓**（[▶ 30:47](https://youtu.be/S9BIb3KdWZk?t=1847)）：

- 左圓 $\left|z\right|<1$（以原點為圓心）：級數收斂，**truncation error 有控制好**（一階準確性有意義）。
- 右圓 $\left|1-z\right|<1$（以 $\left(1,0\right)$ 為圓心）：backward Euler 發散，**rounding error 控制不好**；右圓外面 rounding error 控制得好。

兩個誤差都控制好：**左圓內且右圓外**（講義圖中的黃色區域）。

### 4.4 六個區域逐一檢查

[▶ 32:48](https://youtu.be/S9BIb3KdWZk?t=1968)（講義 pp. 3–6）把平面分成六區，實際計算兩個級數的部分和（從第 1 項加到第 $N$ 項）收斂到哪裡，以及迭代 $n$ 次後真解、數值解、兩者之差（絕對誤差）的變化。

講義總覽：Regions I, II, V: truncation errors under control；Regions I, III: rounding errors out of control。

> 以下各區的位置描述**不是逐字稿原句**，是依課堂口述的顏色分區（「紅色是第一區、虛線右邊黃色是第二區、虛線左邊黃色是第五區、綠色是第三區、虛線右邊白色是第四區、左邊白色是第六區」）與上面兩個圓推論的。級數收斂值 $>1$ 表示每步放大（發散），$<1$ 表示每步縮小（收斂）。

| 區 | 位置（推論） | 真解級數 $e^z$ | 數值級數 $\frac{1}{1-z}$ | Rounding error | 結果 |
|---|---|---|---|---|---|
| I（紅） | 兩圓交集 | 收斂到 $>1$ | 收斂到 $>1$ | 發散 | truncation 好，但 rounding 失控，最後仍錯 |
| II（黃，右半） | 左圓內、右圓外、右半平面 | 收斂到 $>1$ | 收斂到 $<1$ | 收斂 | 兩個誤差都控制好，卻真解發散、數值解收斂 |
| III（綠） | 右圓內、左圓外 | 收斂到 $>1$ | 不收斂 | 發散 | 都失控 |
| IV（白，右半） | 兩圓外、右半平面 | 收斂到 $>1$ | 不收斂 | 收斂 | truncation 失控 |
| V（黃，左半） | 左圓內、左半平面 | 收斂到 $<1$ | 收斂到 $<1$ | 收斂 | **唯一可接受** |
| VI（白，左半） | 左圓外、左半平面 | 收斂到 $<1$ | 不收斂 | 收斂 | 看似都收斂，其實 truncation 失控 |

逐區說明：

- **第一區**（[▶ 33:18](https://youtu.be/S9BIb3KdWZk?t=1998)）：兩個級數都收斂，收斂值很接近（差一階的 truncation error）。但 rounding error 隨迭代越來越大，$n$ 很大時誤差發散；truncation error 控制得再好，答案還是錯。
- **第二區**（[▶ 34:51](https://youtu.be/S9BIb3KdWZk?t=2091)）：直覺應該沒問題，結果真解發散、數值解收斂，誤差非常大。原因：兩個級數都收斂，差異確實在 $dt^2$ 項，但**很不巧剛好在 1 附近**——真解略大於 1、數值解略小於 1；略大於 1 的發散、略小於 1 的收斂，整個答案就不對了。
- **第三區**（[▶ 36:25](https://youtu.be/S9BIb3KdWZk?t=2185)）：半對數圖上真解、數值解都發散，但兩者之差也發散，rounding error 失控。兩個都發散不代表數值答案正確。
- **第四區**（[▶ 37:27](https://youtu.be/S9BIb3KdWZk?t=2247)）：真解的 $e^z$ 級數不管 $z$ 多少一定收斂；$\frac{1}{1-z}$ 在圓外不收斂，match 前兩項沒有意義，無法期待數值答案接近真解。
- **第六區**（[▶ 38:28](https://youtu.be/S9BIb3KdWZk?t=2308)）：真解、數值解都趨近 0，看似可以接受，實際仍不是——數值級數根本不收斂，truncation error 完全不是預期的一階。
- **第五區**（[▶ 38:58](https://youtu.be/S9BIb3KdWZk?t=2338)）：兩個級數都收斂，收斂值都小於 1，都趨近 0。大概是**唯一**可以接受的數值解。

【口頭】[▶ 39:29](https://youtu.be/S9BIb3KdWZk?t=2369) 電腦給發散的解不代表一定錯，給收斂的解也不代表一定對，這裡面還要有很多**人腦的判斷**，才能得到真正可以接受的數值答案。

---

## 5. Crank-Nicolson 的穩定性

[▶ 39:59](https://youtu.be/S9BIb3KdWZk?t=2399)（講義 p. 6）梯形法：

$$
y_{n+1}=y_n+\frac12dt\left(f_n+f_{n+1}\right)=y_n+\frac12\lambda dt\left(y_n+y_{n+1}\right).
$$

$y_n$ 項併在一起、$y_{n+1}$ 項併在一起：

$$
y_{n+1}=\frac{1+\frac{\lambda dt}{2}}{1-\frac{\lambda dt}{2}}\,y_n,\qquad
y_n=\left(\frac{1+\frac{\lambda dt}{2}}{1-\frac{\lambda dt}{2}}\right)^ny_0 .
$$

不發散 ⇔ 括號大小 $\le1$ ⇔ 分子大小 $\le$ 分母大小：

$$
\left|1+\frac{\lambda dt}{2}\right|\le\left|1-\frac{\lambda dt}{2}\right|
\iff
\left(1+\frac{\lambda_rdt}{2}\right)^2+\left(\frac{\lambda_idt}{2}\right)^2\le\left(1-\frac{\lambda_rdt}{2}\right)^2+\left(\frac{\lambda_idt}{2}\right)^2 .
$$

虛部兩邊約掉；實部展開，$1$ 和平方項也約掉，剩下交叉項（[▶ 42:01](https://youtu.be/S9BIb3KdWZk?t=2521)）：$2\cdot\frac{\lambda_rdt}{2}\le-2\cdot\frac{\lambda_rdt}{2}$，即

$$
\boxed{\ \lambda_rdt\le0\ }
$$

**整個左半平面都穩定**，和 ODE 真解的穩定性**完完全全吻合**。Crank-Nicolson 也是隱性方法，穩定性相當不錯。

---

## 6. Leap-frog 的穩定性

[▶ 43:05](https://youtu.be/S9BIb3KdWZk?t=2585)（講義 p. 7）中間差分法／長方形積分法：

$$
y_{n+1}=y_{n-1}+2dt\,f_n=y_{n-1}+2\lambda dt\,y_n .
$$

這是**二階線性差分方程式**（要先知道 $y_{n-1}$、$y_n$ 才能算 $y_{n+1}$）。

**一般解**（[▶ 44:08](https://youtu.be/S9BIb3KdWZk?t=2648)）：令 $y_n=\rho^n$ 代入，全部除以 $\rho^{n-1}$：

$$
\rho^2-2\lambda dt\,\rho-1=0\quad\Longrightarrow\quad\rho_{1,2}=\lambda dt\pm\sqrt{\lambda^2dt^2+1},
$$
$$
y_n=C_1\rho_1^n+C_2\rho_2^n,
$$

$C_1,C_2$ 由數列的初始條件決定。$n$ 增加時，只要 $\rho_1,\rho_2$ 有一個大小 $>1$，$y_n$ 就發散。所以穩定 ⇔ $\left|\rho_{1,2}\right|\le1$。

**用根與係數的關係判斷**（[▶ 46:08](https://youtu.be/S9BIb3KdWZk?t=2768)）：從公式解不太看得出來（$\lambda$ 是複數），改用根與係數：

1. 兩根相乘 $=-1$：$\rho_1\rho_2=-1$ ⇒ $\left|\rho_1\right|\left|\rho_2\right|=1$。一個小於 1，另一個就大於 1。要兩個都 $\le1$、乘積又是 1 ⇒ **兩個大小都等於 1**：stable if $\left|\rho_{1,2}\right|=1$。
2. 寫 $\rho_1=\exp\left(i\theta\right)=\cos\theta+i\sin\theta$；則 $\rho_2=-1/\rho_1=-\exp\left(-i\theta\right)=-\cos\theta+i\sin\theta$。
3. 兩根相加 $=2\lambda dt$（[▶ 47:43](https://youtu.be/S9BIb3KdWZk?t=2863)）：$\rho_1+\rho_2=2i\sin\theta$（cos 約掉），所以
$$
\lambda dt=i\sin\theta .
$$

$\lambda dt$ 必須是**純虛數**；$\theta$ 隨 $dt$ 改變，但 $\sin\theta$ 介於 $\pm1$：

$$
\boxed{\ \text{stable if }\ \lambda_rdt=0\ \text{ and }\ \left|\lambda_idt\right|\le1\ }
$$

穩定範圍只是 **$y$ 軸上從 $-1$ 到 $1$ 的一小段線段**（長度 2）。【口頭】再一次驗證顯性方法的穩定性真的不太好。

---

## 7. Runge-Kutta 的穩定性

[▶ 49:18](https://youtu.be/S9BIb3KdWZk?t=2958)（講義 p. 7）先給結果：**只要是二階 RK，不管四個係數怎麼選，穩定性都一樣**。

$$
\text{2nd: }\left|1+\lambda dt+\frac12\left(\lambda dt\right)^2\right|\le1,
$$
$$
\text{3rd: }\left|1+\lambda dt+\frac12\left(\lambda dt\right)^2+\frac16\left(\lambda dt\right)^3\right|\le1,
$$
$$
\text{4th: }\left|1+\lambda dt+\frac12\left(\lambda dt\right)^2+\frac16\left(\lambda dt\right)^3+\frac{1}{24}\left(\lambda dt\right)^4\right|\le1 .
$$

（講義把 4th 印成「4nd」。）

**穩定區域圖**（[▶ 49:48](https://youtu.be/S9BIb3KdWZk?t=2988)）：灰色是二階、藍色封閉曲線內（含灰色）是三階、最外面黃色曲線內是四階。課堂標出的數值：

| | 與實軸交點 | 與虛軸 |
|---|---|---|
| RK2 | $-2$ | 相切於 0 |
| RK3 | 約 $-2.51$ | 約 $\pm1.73$ |
| RK4 | 約 $-2.78$ | 約 $\pm2.828$ |

【口頭】[▶ 51:21](https://youtu.be/S9BIb3KdWZk?t=3081) RK 很特別：**越高階越穩定**——truncation error 越小，rounding error 也控制得越好。不過計算量越多。

**證明（二階）**（[▶ 51:51](https://youtu.be/S9BIb3KdWZk?t=3111)，講義 p. 8）。$f=\lambda y$，和 $t$ 無關：

$$
k_1=dt\cdot f_n=dt\cdot\lambda y_n,
$$
$$
k_2=dt\cdot f\left(t_n+\beta dt,\ y_n+\alpha k_1\right)=dt\cdot\lambda\left(y_n+\alpha k_1\right)=\lambda dt\left(y_n+\alpha\lambda dt\,y_n\right),
$$
$$
y_{n+1}=y_n+\gamma_1k_1+\gamma_2k_2=y_n+\gamma_1\lambda dt\,y_n+\gamma_2\lambda dt\left(y_n+\alpha\lambda dt\,y_n\right)
=\left(1+\left(\gamma_1+\gamma_2\right)\lambda dt+\alpha\gamma_2\left(\lambda dt\right)^2\right)y_n .
$$

二階 RK 必須滿足 $\gamma_1+\gamma_2=1$、$\alpha\gamma_2=\beta\gamma_2=\frac12$（第 06 集），所以（[▶ 54:27](https://youtu.be/S9BIb3KdWZk?t=3267)）

$$
y_{n+1}=\left\{1+\lambda dt+\frac12\left(\lambda dt\right)^2\right\}y_n .
$$

大括號就是放大因子，與係數的選擇無關。穩定 ⇔ $\left|1+\lambda dt+\frac12\left(\lambda dt\right)^2\right|\le1$。∎ 三、四階依此類推，留作練習。

---

## 8. 小結：隱性 vs 顯性

[▶ 55:28](https://youtu.be/S9BIb3KdWZk?t=3328)（講義 p. 8）

| | 穩定性 | $dt$ | 實作 |
|---|---|---|---|
| Implicit | 較穩定，穩定範圍大 | 可選較大，很快往前積分 | 麻煩（可能要求根才得到 $y_{n+1}$） |
| Explicit | 較不穩定，穩定範圍小 | 要選較小，一步步慢慢走，計算量較多 | 容易，直接套公式 |

---

## 9. 聯立方程式的穩定性

[▶ 56:29](https://youtu.be/S9BIb3KdWZk?t=3389)（講義 p. 9）一道方程式的測試題是 $y'=\lambda y$；聯立方程式的測試題是

$$
\frac{dU}{dt}=AU\qquad\text{vs}\qquad y'=\lambda y,
$$

$A$ 是**常係數**（與時間無關）的複數矩陣，相當於 $\lambda$ 是常數；但 $A$ 的元素都可以是複數。

**判斷**（[▶ 57:34](https://youtu.be/S9BIb3KdWZk?t=3454)）：$A$ 是 $N\times N$，有 $N$ 個（一般為複數的）eigenvalue $\left\{\lambda_k\right\}_{k=1}^N$。各乘 $dt$，在 $\lambda dt$ 平面上得到 $N$ 個點：

$$
\text{stable if all }\ \lambda_kdt\in\text{stable region}.
$$

例：leap-frog 的穩定範圍只在 $y$ 軸 $\left[-1,1\right]$ 上；用它解聯立方程式，所有 eigenvalue 乘 $dt$ 後的 $N$ 個點都要落在那條線段上才行。

---

## 10. 邊界值問題

[▶ 58:36](https://youtu.be/S9BIb3KdWZk?t=3516)（講義 p. 9）initial value 的 ODE 講完了。最後談 **boundary value problem**，只舉一個簡單例子，介紹兩種方法：**shooting method** 和**有限差分法**。

$$
y''=g\left(x,y,y'\right),\quad a\le x\le b;\qquad y\left(a\right)=\alpha,\quad y\left(b\right)=\beta .
$$

$y$ 是 $x$ 的函數；$g$ 是 $x$、$y$、$y'$ 的函數。

---

## 11. Shooting method

### 11.1 把邊界值問題變成初始值問題

[▶ 59:39](https://youtu.be/S9BIb3KdWZk?t=3579)（講義 p. 10）想法（老師說「是一個創意」）：設法把邊界值問題換成**初始值問題**，就能用本章前面所有方法。

二階 ODE 當初始值問題需要兩個初始條件：$y\left(a\right)=\alpha$ 已知；$y'\left(a\right)$ 不知道，就**先猜一個值** $t$。降階（第 06 集）：

$$
u_1\left(x\right)\equiv y\left(x\right),\qquad
\frac{du_1}{dx}=u_2,\qquad
\frac{du_2}{dx}=g\left(x,u_1,u_2\right),\qquad
u_1\left(a\right)=\alpha,\quad u_2\left(a\right)=t .
$$

- **STEP 1**：猜 $y'\left(a\right)=t$，用任一合用的數值方法從 $x=a$ 一路積分到 $x=b$，得到 $y\left(b\right)$。
- **STEP 2**（[▶ 1:03:19](https://youtu.be/S9BIb3KdWZk?t=3799)）：檢查相對誤差
$$
\frac{\left|y\left(b\right)-\beta\right|}{\left|\beta\right|}\le\varepsilon\ ?
$$
滿足就說 $y\left(b\right)=\beta$，這個初始值問題的解就是要的 $y$；不滿足就重猜 $y'\left(a\right)$，重新積分、再檢查，直到滿足。

**名稱由來**（[▶ 1:04:20](https://youtu.be/S9BIb3KdWZk?t=3860)）：像發射大炮。在 $x=a$、高度 $\alpha$ 架炮台，調整發射角度（$y'$ 就是斜率），看炮彈飛到 $x=b$ 時高度是不是剛好 $\beta$。角度太高，到 $x=b$ 時高於 $\beta$；太低就低於 $\beta$；調得剛好才落在 $\beta$。

### 11.2 怎麼重猜：變成求根問題（secant method）

[▶ 1:05:21](https://youtu.be/S9BIb3KdWZk?t=3921)【口頭】數值方法是一門藝術，不要 trial and error，總要設計一套合理的邏輯，按部就班越猜越準，再用程式語言告訴電腦去迭代。

**關鍵觀察**（[▶ 1:06:23](https://youtu.be/S9BIb3KdWZk?t=3983)）：積分出來的 $y\left(b\right)$ 一定和一開始猜的 $t$ 有關：$y\left(b\right)=y_b\left(t\right)$。定義

$$
f\left(t\right)\equiv y_b\left(t\right)-\beta .
$$

要找讓 $y\left(b\right)=\beta$ 的 $t$，就是找 $f\left(t\right)=0$ 的根——用**求根方法**（第 02 集），任何一個都可以套用，這裡以 **secant method** 為例（[▶ 1:07:56](https://youtu.be/S9BIb3KdWZk?t=4076)）：

- **STEP 1**：取兩個初猜值 $y'\left(a\right)=t_0$、$y'\left(a\right)=t_1$，各做一次初始值問題的積分到 $x=b$。
- **STEP 2**：第 $i$ 次猜 $t_i$，積分得 $y_b\left(t_i\right)=u_1\left(b,t_i\right)$（$y$ 就是 $u_1$）。若
$$
\frac{\left|y_b\left(t_i\right)-\beta\right|}{\left|\beta\right|}=\frac{\left|u_1\left(b,t_i\right)-\beta\right|}{\left|\beta\right|}>\varepsilon,
$$
就用 secant（兩點連線和 $x$ 軸的交點）求下一個猜測（[▶ 1:09:32](https://youtu.be/S9BIb3KdWZk?t=4172)）：
$$
t_{i+1}=t_i-\frac{f\left(t_i\right)\left(t_i-t_{i-1}\right)}{f\left(t_i\right)-f\left(t_{i-1}\right)}
=t_i-\frac{\left(y_b\left(t_i\right)-\beta\right)\left(t_i-t_{i-1}\right)}{y_b\left(t_i\right)-y_b\left(t_{i-1}\right)}
=t_i-\frac{\left(u_1\left(b,t_i\right)-\beta\right)\left(t_i-t_{i-1}\right)}{u_1\left(b,t_i\right)-u_1\left(b,t_{i-1}\right)} .
$$
（分母的兩個 $-\beta$ 約掉。）

式中 $t_i,t_{i-1}$ 是猜過的斜率，$u_1\left(b,t_i\right)$、$u_1\left(b,t_{i-1}\right)$ 是用那兩個斜率積分到 $x=b$ 得到的值，全部已知。若滿足容忍度，$t_i$ 就是答案。

---

## 12. 有限差分法

[▶ 1:11:35](https://youtu.be/S9BIb3KdWZk?t=4295)（講義 p. 11）先切網格：最簡單取等間隔 $h$，$x_0=a$、$x_N=b$。要求 ODE 在每個網格點 $x_i$ 成立：

$$
y''\left(x_i\right)=g\left(x_i,y\left(x_i\right),y'\left(x_i\right)\right).
$$

用第 05 集的 **central difference** 近似二次、一次微分（[▶ 1:12:40](https://youtu.be/S9BIb3KdWZk?t=4360)），truncation error 都是 $O\left(h^2\right)$：

$$
\frac{y_{i+1}-2y_i+y_{i-1}}{h^2}\approx g\left(x_i,\ y_i,\ \frac{y_{i+1}-y_{i-1}}{2h}\right),\qquad i=1,2,\dots,N-1 .
$$

微分不見了，只剩加減乘除。

**方程式與未知數個數**（[▶ 1:14:46](https://youtu.be/S9BIb3KdWZk?t=4486)）：

- 內部 $N-1$ 個點，各寫一道 ⇒ $N-1$ 道差分方程式。
- 邊界 $y_0=\alpha$、$y_N=\beta$ 已知；未知數 $y_1,\dots,y_{N-1}$ 共 $N-1$ 個。
- 要**聯立求解**這 $N-1$ 道方程式（講義：implicit equations for $y_i$；root-searching for multi-variable system）。
  - $g$ **線性**：移項後是 $\left(N-1\right)\times\left(N-1\right)$ 的矩陣方程式（第 04 集）。
  - $g$ **非線性**：抱歉，要解 $N-1$ 道聯立方程式的求根問題。

**【講義補充】線性情形的具體形式**（講義 p. 11）：$g\left(x,y,y'\right)=p\left(x\right)y'+q\left(x\right)y+r\left(x\right)$。

$$
\frac{y_{i+1}-2y_i+y_{i-1}}{h^2}\approx p\left(x_i\right)\cdot\frac{y_{i+1}-y_{i-1}}{2h}+q\left(x_i\right)y_i+r\left(x_i\right),
$$

整理成

$$
\left(\frac{1}{h^2}+\frac{p_i}{2h}\right)y_{i-1}-\left(\frac{2}{h^2}+q_i\right)y_i+\left(\frac{1}{h^2}-\frac{p_i}{2h}\right)y_{i+1}=r_i .
$$

講義把它和邊界條件 $y_0=\alpha$、$y_N=\beta$（矩陣第一列、最後一列只有對角線為 1）寫成 $\left(N+1\right)\times\left(N+1\right)$ 的**三對角**矩陣方程式：

$$
\begin{pmatrix}
1&0&0&\cdots&0\\
\frac{1}{h^2}+\frac{p_1}{2h}&-\left(\frac{2}{h^2}+q_1\right)&\frac{1}{h^2}-\frac{p_1}{2h}&\cdots&0\\
\vdots&\ddots&\ddots&\ddots&\vdots\\
0&\cdots&\frac{1}{h^2}+\frac{p_{N-1}}{2h}&-\left(\frac{2}{h^2}+q_{N-1}\right)&\frac{1}{h^2}-\frac{p_{N-1}}{2h}\\
0&\cdots&0&0&1
\end{pmatrix}
\begin{pmatrix}y_0\\y_1\\\vdots\\y_{N-1}\\y_N\end{pmatrix}
=
\begin{pmatrix}\alpha\\r_1\\\vdots\\r_{N-1}\\\beta\end{pmatrix}.
$$

---

## 13. 本章心得

[▶ 1:15:49](https://youtu.be/S9BIb3KdWZk?t=4549)【口頭】

1. 我們並不是真的去解 ODE，而是分析推導出一個**差分方程式**；分析過程讓我們知道它的答案和 ODE 的答案很接近，兩者之差是 **truncation error**，設計時要清楚掌握它多大。
2. 即使有了差分方程式，電腦算它的答案時還是算不準，會給帶 **rounding error** 的答案。所以最後的答案和最初想要的 ODE 答案之間，差了 truncation error 和 rounding error，兩者都是用數值方法必須面對的。
3. [▶ 1:17:22](https://youtu.be/S9BIb3KdWZk?t=4642) ODE 的真正答案只有一個，但數值方法可以有很多很多個，得到不同的近似解，帶有不同的誤差（一階、二階、三階……）。**真解只有一個，近似解可以有無窮多個**，任何人都可以設計自己的數值方法——這是數值世界比較不一樣的地方。

---

## 14. 一頁速查表

### 穩定性（測試題 $y'=\lambda y$，$z=\lambda dt$）

| 方法 | 放大因子 $y_{n+1}/y_n$ | 穩定區域 | 關鍵一步 |
|---|---|---|---|
| 真解 | $e^z$ | $\lambda_r\le0$（左半平面） | — |
| Forward Euler | $1+z$ | $\lvert 1+z\rvert\le1$：圓心 $\left(-1,0\right)$ 半徑 1 的圓內 | $e_{n+1}=\left(1+z\right)e_n$，rounding error 與解同倍數 |
| Backward Euler | $\left(1-z\right)^{-1}$ | $\lvert 1-z\rvert\ge1$：圓心 $\left(1,0\right)$ 單位圓外 | 右半平面圓外：數值收斂但真解發散 |
| Crank-Nicolson | $\dfrac{1+z/2}{1-z/2}$ | $\lambda_rdt\le0$ | 分子 $\le$ 分母，只剩交叉項 |
| Leap-frog | $\rho^2-2z\rho-1=0$ | $\lambda_rdt=0$，$\lvert \lambda_idt\rvert\le1$ | $\rho_1\rho_2=-1$ ⇒ $\lvert \rho\rvert=1$；$\rho_1+\rho_2=2i\sin\theta$ |
| RK2／3／4 | $\sum_{j=0}^{p}z^j/j!$，$p=2,3,4$ | 實軸到 $-2$／$-2.51$／$-2.78$ | RK2：代入 $\gamma_1+\gamma_2=1$、$\alpha\gamma_2=\frac12$ |
| 聯立 $U'=AU$ | — | 所有 $\lambda_kdt$ 都在穩定區域內 | $\lambda_k$ 是 $A$ 的 eigenvalue |

- Numerical instability（差分解／rounding error 發散）≠ physical instability（真解發散）。
- 穩定性是準確性以外對 $dt$ 的限制；收斂不等於準確。
- Backward Euler 的一階準確性只在 $\lvert z\rvert<1$（$\frac{1}{1-z}$ 的收斂半徑）內有意義；兩誤差都可控：$\lvert z\rvert<1$ 且 $\lvert 1-z\rvert\ge1$。
- 隱性：穩定、$dt$ 可大、難實作；顯性：不穩定、$dt$ 要小、易實作。RK 越高階越穩定。

### 邊界值問題 $y''=g\left(x,y,y'\right)$，$y\left(a\right)=\alpha$，$y\left(b\right)=\beta$

| 方法 | 做法 | 關鍵一步 |
|---|---|---|
| Shooting | 猜 $y'\left(a\right)=t$，解初始值問題到 $x=b$，比 $y\left(b\right)$ 與 $\beta$ | $f\left(t\right)=y_b\left(t\right)-\beta=0$ 求根；secant：$t_{i+1}=t_i-\dfrac{\left(u_1\left(b,t_i\right)-\beta\right)\left(t_i-t_{i-1}\right)}{u_1\left(b,t_i\right)-u_1\left(b,t_{i-1}\right)}$ |
| 有限差分 | 每個內點寫 central difference，$O\left(h^2\right)$ | $N-1$ 道方程式、$N-1$ 個未知數；線性 → 三對角矩陣，非線性 → 聯立求根 |

---

## 15. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 穩定性分析（放大因子、$\lambda dt$ 平面）、顯性 vs 隱性 | [第 08 集](08-partial-differential-equation-1.md) §6.2、[第 09 集](09-partial-differential-equation-2.md) §2.2 PDE 半離散後的 $\lambda\Delta t$ 對照本集穩定區域（熱擴散負實軸、波動方程虛軸） |
| 有限差分法解邊界值問題、三對角矩陣 | [第 08 集](08-partial-differential-equation-1.md) §3 橢圓型 PDE 的有限差分；承接第 04 集解矩陣方程式 |
| 用 secant 等求根法重猜斜率；聯立非線性求根 | 承接第 02 集 |
| 降階技巧、各 ODE 方法 | 承接第 06 集 |

---

## 附：本集一句話總結

> **數值解和真解之間除了 truncation error 還有 rounding error：用測試題 $y'=\lambda y$ 可知 rounding error 和差分解以同一個放大因子成長，因此每個方法在 $\lambda dt$ 平面上都有自己的穩定區域（forward Euler 是小圓內、backward Euler 是小圓外、Crank-Nicolson 正好是左半平面、leap-frog 只剩虛軸一小段、RK 越高階越大），而「收斂」不等於「準確」，Taylor 展開的收斂半徑決定了準確性分析是否有意義；邊界值問題則可用 shooting method（猜斜率＋求根）或有限差分法（化成聯立方程式）解。**

---

## ⚠️ 待確認清單

（目前沒有待確認項目。）

---

*筆記依據黃美嬌教授「數值分析」（臺大開放式課程 110S101）CH7 Ordinary Differential Equation (II) 錄影逐字稿（whisper large-v3-turbo，1:18:31）與講義 `7_講義_CH7 Ordinary Differential Equation (II).pdf` 整理。*
