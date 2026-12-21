---
course: 數值分析（臺大機械系，黃美嬌；臺大開放式課程 110S101）
episode: 10
lecture: CH9 Approximation Theory (I)
date: 未標示（OCW 110S101 錄影）
video: https://youtu.be/OqSeNz0ND3E
notes: 講義 `10_講義_CH9 Approximation Theory (I).pdf` pp. 1–11
---

# 第 10 集 · CH9：近似理論（I）——曲線擬合、展開函數與 ODE 的應用 [▶ 影片](https://youtu.be/OqSeNz0ND3E)

← 上一集：[09](09-partial-differential-equation-2.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[11](11-approximation-theory-2.md) →

> **課程**：數值分析（Numerical Analysis），臺大機械工程學系，臺大開放式課程 110S101 — 第 10 集
> **講者**：黃美嬌教授
> **來源**：YouTube 錄影逐字稿（1:12:04，whisper large-v3-turbo）＋ 講義 `10_講義_CH9 Approximation Theory (I).pdf` pp. 1–11
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【講義補充】` 講義有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：whisper 把「Finite Difference／Element／Volume Method」聽成「Biline …」，「spectral method」聽成「Special Method／平譜法／評圖法」，「spline」聽成「sprite」，「error bar」聽成「L bar」，「斜率／截距」聽成「寫率／拮據」，「誤差平方和 $E$」聽成「稱之為是 1」，「chain rule」聽成「圈入／Train Rule」，「聯立」聽成「聯利／連利」，「正交」聽成「證交」，「weighting function」聽成「Whiting function」，「orthogonal／orthonormal」聽成「osogono／osonomo」，「Fourier 級數」聽成「負利液級數」，「正弦／餘弦」聽成「正選／逾選」，「奇函數」聽成「G 函數」，「$\varphi$ 函數」聽成「費函數／非函數／P 函數」，「Chebyshev」聽成「trop-trop／Tropchev／chop-chop」，「Legendre」聽成「Legender／Legendal」，「求解」聽成「球結／球節」，「未知」聽成「位置」，「耦合」聽成「偶合」，「decoupled」聽成「decapo」，「非對角線」聽成「背對角線」，「常微分」聽成「長尾分／常為分」，「微積分」聽成「維基分」，「副程式」聽成「負程式」，「中括號」聽成「中關號」，「照抄」聽成「造超／造鈔」，「投影片」聽成「頭影片」，「近似」聽成「近視」，「恆為正」聽成「很為正」，「第 $j$」聽成「DJ」。片尾「字幕志願者 楊茜茜」是 whisper 幻覺，不是課堂內容。以下正文一律依講義還原，不再逐處標註。

> 到目前為止，微分、積分、ODE、PDE 用的都是**有限差分法**。這一章入門性地介紹另一大類方法的共同觀念——**近似理論（Approximation Theory）**（講義標題附註 Spectral Methods）：選一組**線性獨立**的**展開函數**，用它們的線性組合當近似解，再依某個目標（例如最小平方誤差）決定係數。本集內容：曲線擬合與最小平方直線、近似理論三步驟、線性獨立、正交與 orthonormal、加權最佳近似（正交時矩陣變對角）、三組常用展開函數（Fourier、Chebyshev、Legendre），以及用**變分法**把一個二階線性 ODE 邊界值問題變成**最小值問題**，再化成矩陣方程式 $A\mathbf c=\mathbf b$。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 為什麼要學近似理論](#1-為什麼要學近似理論)
- [2. 曲線擬合（Curve Fitting）](#2-曲線擬合curve-fitting)
  - [2.1 不一定要通過資料點](#21-不一定要通過資料點)
  - [2.2 兩步驟：選函數形式、最小化誤差](#22-兩步驟選函數形式最小化誤差)
  - [2.3 例：最小平方直線](#23-例最小平方直線)
- [3. 近似理論的三個步驟](#3-近似理論的三個步驟)
- [4. 線性獨立](#4-線性獨立)
- [5. 正交與 orthonormal](#5-正交與-orthonormal)
- [6. 加權最佳近似](#6-加權最佳近似)
  - [6.1 一般情形：n+1 階矩陣方程式](#61-一般情形n1-階矩陣方程式)
  - [6.2 正交時：矩陣變對角](#62-正交時矩陣變對角)
- [7. 常用的展開函數](#7-常用的展開函數)
- [8. 應用到 ODE：問題與變分法](#8-應用到-ode問題與變分法)
- [9. 應用到 ODE：近似法求最小值](#9-應用到-ode近似法求最小值)
  - [9.1 選滿足邊界條件的展開函數](#91-選滿足邊界條件的展開函數)
  - [9.2 集合 Φn 與收斂的想法](#92-集合-φn-與收斂的想法)
  - [9.3 推導矩陣方程式](#93-推導矩陣方程式)
  - [9.4 程式怎麼寫；人腦與電腦的分工](#94-程式怎麼寫人腦與電腦的分工)
- [10. 一頁速查表](#10-一頁速查表)
- [11. 與後續集數的連結](#11-與後續集數的連結)
- [附：本集一句話總結](#附本集一句話總結)
- [⚠️ 待確認清單](#️-待確認清單)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 講義 |
|---|---|---|
| 為什麼要學近似理論、本章大綱 | [▶ 00:00](https://youtu.be/OqSeNz0ND3E?t=0) | p. 1 |
| 曲線擬合、最小平方法 | [▶ 02:06](https://youtu.be/OqSeNz0ND3E?t=126) | p. 2 |
| 最小平方直線 | [▶ 07:47](https://youtu.be/OqSeNz0ND3E?t=467) | p. 3 |
| 近似理論三步驟、展開函數、completeness | [▶ 12:24](https://youtu.be/OqSeNz0ND3E?t=744) | p. 4 |
| 線性獨立 | [▶ 18:37](https://youtu.be/OqSeNz0ND3E?t=1117) | p. 4 |
| 正交、orthonormal | [▶ 23:15](https://youtu.be/OqSeNz0ND3E?t=1395) | p. 5 |
| 加權最佳近似、矩陣方程式、正交化簡 | [▶ 26:23](https://youtu.be/OqSeNz0ND3E?t=1583) | pp. 5–6 |
| 常用展開函數 | [▶ 35:43](https://youtu.be/OqSeNz0ND3E?t=2143) | p. 7 |
| ODE 問題與變分法 | [▶ 40:48](https://youtu.be/OqSeNz0ND3E?t=2448) | p. 8 |
| 近似法、集合 $\Phi_n$ | [▶ 46:59](https://youtu.be/OqSeNz0ND3E?t=2819) | pp. 9–10 |
| 推導 $A\mathbf c=\mathbf b$、寫程式 | [▶ 56:46](https://youtu.be/OqSeNz0ND3E?t=3406) | pp. 10–11 |

> 註：講義每頁印兩張投影片，頁碼以 PDF 頁碼（頁尾數字）為準。講義 p. 1 列出全章大綱 9.1–9.6；本集講到 **9.3 Application to ODEs**，9.4 以後（PDE 的 global／local approximation、Galerkin 與 collocation、初始與邊界條件）在下一集。

---

## 1. 為什麼要學近似理論

[▶ 00:00](https://youtu.be/OqSeNz0ND3E?t=0)【口頭】到目前為止，微分、積分、ODE、PDE 介紹的數值方法其實只有一類：**有限差分法（Finite Difference Method）**。數學家還開發了很多別的方法，例如**有限元素法（Finite Element Method）**、**有限容積法（Finite Volume Method）**、**頻譜法（Spectral Method）**。本課定位是入門課，這一章只做入門性的介紹，讓同學有概念；有興趣或需要的話，要去修進階課，例如專講有限元素法的課，或講熱流科學應用的計算流體力學（CFD, Computational Fluid Dynamics）。

這一章的方法可以統稱為**近似理論（Approximation Theory）**，有限元素法、頻譜法都可以歸在這一類。章節安排（[▶ 01:35](https://youtu.be/OqSeNz0ND3E?t=95)，講義 p. 1）：先說什麼是近似理論，再介紹幾個常用的展開函數，然後用簡單例題說明怎麼應用到 ODE 和 PDE。

---

## 2. 曲線擬合（Curve Fitting）

### 2.1 不一定要通過資料點

[▶ 02:06](https://youtu.be/OqSeNz0ND3E?t=126)（講義 p. 2）近似理論用得最多的是**曲線擬合**：

$$
\text{GIVEN: }\left(x_i,y_i\right),\ i=1,2,\dots,N;\qquad
\text{FIND: 最能近似未知函數 }y=f\left(x\right)\text{ 的函數（不一定通過資料點）}.
$$

【口頭】[▶ 03:09](https://youtu.be/OqSeNz0ND3E?t=189) 內插那一章（第 03 集）也面對過同樣的問題：用通過 $N$ 點的唯一 $N-1$ 次多項式，或分段的 cubic spline、tension spline、rational spline 等，要求函數、一次微分、二次微分連續。這些內插方法的共同點是**一定要通過量測點**，但很多時候這不是我們想要的（[▶ 04:10](https://youtu.be/OqSeNz0ND3E?t=250)）：

- 量測有量測誤差、數值計算有數值誤差，資料點本身帶誤差，真正的函數未必通過它們。
- 更多時候會重複量測，同一個位置量很多次，求平均、畫 error bar，手上一大堆分散在一個區域裡的資料。

這時不想找通過所有點的曲線，而是想找一條**大致抓住整群資料變化趨勢**的曲線，抓得越準越好——所謂的**最佳近似**。

### 2.2 兩步驟：選函數形式、最小化誤差

[▶ 05:14](https://youtu.be/OqSeNz0ND3E?t=314)（講義 p. 2）

1. **STEP 1**：觀察資料的變化趨勢像什麼函數（三角函數、多項式、指數、高斯函數……；不像常見函數就要選一個比較複雜的），選定函數形式 $y=f\left(x;a,b,c,\dots\right)$，其中 $a,b,c,\dots$ 是可調的自由參數。
2. **STEP 2**：用某種方式最佳化擬合。最常用的是**最小平方誤差**（[▶ 06:15](https://youtu.be/OqSeNz0ND3E?t=375)）：
$$
E\equiv\sum_{i=1}^N\left(y_i-f\left(x_i;a,b,c,\dots\right)\right)^2=E\left(a,b,c,\dots\right).
$$
讓 $E$ 最小的那組參數就是最佳參數。由微積分，要找一組 $\left\{a,b,c,\dots\right\}$ 使
$$
\frac{\partial E}{\partial a}=0,\qquad\frac{\partial E}{\partial b}=0,\qquad\frac{\partial E}{\partial c}=0,\ \dots
$$
解這組聯立方程式求出參數，代回 $f$ 就得到擬合曲線。

### 2.3 例：最小平方直線

[▶ 07:47](https://youtu.be/OqSeNz0ND3E?t=467)（講義 p. 3）已知 $y$ 和 $x$ 近似線性（可能是從資料趨勢觀察出來，也可能是從物理機制判斷出來），只是不知道斜率、截距。假設 $y=ax+b$：

$$
E\equiv\sum_{i=1}^N\left(y_i-ax_i-b\right)^2=E\left(a,b\right).
$$

（$x_i,y_i$ 是量測值，$E$ 只是 $a,b$ 的函數。）summation 和微分可以對調，用 chain rule（[▶ 09:21](https://youtu.be/OqSeNz0ND3E?t=561)）：

$$
\frac{\partial E}{\partial a}=0=\sum_{i=1}^N2\left(y_i-ax_i-b\right)\left(-x_i\right),\qquad
\frac{\partial E}{\partial b}=0=\sum_{i=1}^N2\left(y_i-ax_i-b\right)\left(-1\right).
$$

$a,b$ 和 $i$ 無關，可以移到 summation 外面（[▶ 10:22](https://youtu.be/OqSeNz0ND3E?t=622)）：

$$
0=-\sum_{i=1}^Nx_iy_i+a\sum_{i=1}^Nx_i^2+b\sum_{i=1}^Nx_i,\qquad
0=-\sum_{i=1}^Ny_i+a\sum_{i=1}^Nx_i+b\underbrace{\sum_{i=1}^N1}_{=N}.
$$

這是 $a,b$ 的二元一次聯立方程式，各個 summation 都是已知的，解出：

$$
a=\frac{N\left(\sum x_iy_i\right)-\left(\sum x_i\right)\left(\sum y_i\right)}{N\left(\sum x_i^2\right)-\left(\sum x_i\right)^2},\qquad
b=\frac{\left(\sum x_i^2\right)\left(\sum y_i\right)-\left(\sum x_iy_i\right)\left(\sum x_i\right)}{N\left(\sum x_i^2\right)-\left(\sum x_i\right)^2}.
$$

> 以下**不是逐字稿內容**，是依上面兩式用 Cramer 法則的驗算：係數行列式 $\left(\sum x_i^2\right)N-\left(\sum x_i\right)^2$；$a$ 的分子把第一欄換成右邊 $\left(\sum x_iy_i,\ \sum y_i\right)$ 得 $N\sum x_iy_i-\sum x_i\sum y_i$；$b$ 的分子把第二欄換掉得 $\sum x_i^2\sum y_i-\sum x_i\sum x_iy_i$，與講義一致。

【口頭】[▶ 12:24](https://youtu.be/OqSeNz0ND3E?t=744) 最佳線性擬合在科學界、工程界用得非常廣泛，可以說是近似理論最具代表性的例子。

---

## 3. 近似理論的三個步驟

[▶ 12:55](https://youtu.be/OqSeNz0ND3E?t=775)（講義 p. 4）把線性擬合推廣到任意函數。給定某個函數 $f\left(x\right)$ 和區間 $\left[a,b\right]$：

1. **STEP 1**：選一組適當的**線性獨立**函數 $\left\{\varphi_i\left(x\right)\right\}$（一組 10 個，這 10 個要線性獨立；20 個，20 個也要線性獨立）。
2. **STEP 2**：用它們的**線性組合**近似 $f$：
$$
f\left(x\right)\approx S\left(x\right)=\sum_{i=0}^nc_i\varphi_i\left(x\right),
$$
期待 $n\to\infty$ 時收斂到真正的 $f\left(x\right)$。
3. **STEP 3**：調整參數 $\left\{c_i\right\}$，讓 $S\left(x\right)$ 是**最佳**的近似。

**為什麼 $f$ 已知還要找近似？**（[▶ 14:25](https://youtu.be/OqSeNz0ND3E?t=865)）現在只是介紹觀念。應用時通常**不知道** $f$，只知道它要滿足的 ODE 或 PDE，這時只能找一個近似函數當 ODE／PDE 的近似解。

**展開函數（expansion function）**（[▶ 14:57](https://youtu.be/OqSeNz0ND3E?t=897)）：STEP 1 選的 $\varphi_i$。選擇時除了線性獨立，**更重要的是 complete（完整）**（[▶ 15:29](https://youtu.be/OqSeNz0ND3E?t=929)）：函數的向量空間常是無窮維，$n$ 可以到無窮大；完整的一組函數，$n\to\infty$ 的無窮級數有機會收斂到 ODE／PDE 的真解。數值上只能做到有限的 $n$，所以 $S$ 是近似解。

**呼應直線擬合**（[▶ 17:34](https://youtu.be/OqSeNz0ND3E?t=1054)）：那組函數只有兩個——常數多項式 $1$ 和一次多項式 $x$，線性組合是 $ax+b$。STEP 3 怎樣叫「最佳」要依應用定義目標函數，例如那裡的目標是誤差平方和最小。

---

## 4. 線性獨立

[▶ 18:37](https://youtu.be/OqSeNz0ND3E?t=1117)（講義 p. 4）

**定義**：函數集合 $\left\{\varphi_0\left(x\right),\varphi_1\left(x\right),\dots,\varphi_n\left(x\right)\right\}$ 在 $\left[a,b\right]$ 上**線性獨立**，若只要

$$
c_0\varphi_0\left(x\right)+c_1\varphi_1\left(x\right)+\cdots+c_n\varphi_n\left(x\right)=0\qquad\text{for }c_i\in\mathbb R\text{ and all }x\in\left[a,b\right],
$$

就必定 $c_0=c_1=\cdots=c_n=0$。

白話（[▶ 19:39](https://youtu.be/OqSeNz0ND3E?t=1179)）：想找一組係數讓線性組合剛好是**零函數**。全部係數為 0 一定是解；**除此之外找不到**不全為 0 的係數，就是線性獨立。反過來，找得到不全為 0 的係數，就是**線性相依（linearly dependent）**。

**線性相依的意義**（[▶ 20:40](https://youtu.be/OqSeNz0ND3E?t=1240)）：至少有一個函數可以由其他函數線性組合出來。例如 $c_0\ne0$：

$$
\varphi_0=-\frac{c_1}{c_0}\varphi_1-\frac{c_2}{c_0}\varphi_2-\cdots-\frac{c_n}{c_0}\varphi_n .
$$

【口頭】兩點強調（[▶ 22:12](https://youtu.be/OqSeNz0ND3E?t=1332)）：

1. 獨立不獨立是**一整組**的事，不是兩兩之間或其中三個、四個。
2. 一組函數裡只要有一個是**零函數**，這組一定線性相依：零函數乘任何非零係數還是 0，就找得到不全為 0 的係數。

---

## 5. 正交與 orthonormal

[▶ 23:15](https://youtu.be/OqSeNz0ND3E?t=1395)（講義 p. 5）為了後續數學處理方便，常希望選出的展開函數**兩兩正交**。

**定義（Orthogonal）**：$\left\{\varphi_0,\varphi_1,\dots,\varphi_n\right\}$ 在 $\left[a,b\right]$ 上對權重函數（weighting function）$\omega\left(x\right)$ 正交，若

$$
\int_a^b\omega\left(x\right)\varphi_i\left(x\right)\varphi_j\left(x\right)dx=
\begin{cases}0&\text{if }i\ne j\\ \alpha_i\ne0&\text{if }i=j\end{cases}
=\alpha_i\delta_{ij},
$$

其中 $\omega\left(x\right)\ge0$ 對所有 $x\in\left[a,b\right]$，但 $\omega$ 不在 $\left[a,b\right]$ 的任何子區間上恆為 0（後一條是【講義補充】）。$\delta_{ij}$：$i\ne j$ 為 0、$i=j$ 為 1。

例（[▶ 24:46](https://youtu.be/OqSeNz0ND3E?t=1486)）：$\omega=1$ 時 Legendre 多項式在 $\left[-1,1\right]$ 兩兩正交；$\omega=1/\sqrt{1-x^2}$ 時 Chebyshev 多項式在 $\left[-1,1\right]$ 兩兩正交。

**定義（Ortho-normal）**（[▶ 25:18](https://youtu.be/OqSeNz0ND3E?t=1518)）：正交且 $\alpha_i=1$。把各 $\varphi_i$ 乘上適當倍數，讓 $i=j$ 的積分不多不少剛好是 1，等於做了一個常規化（normalize）。

---

## 6. 加權最佳近似

### 6.1 一般情形：n+1 階矩陣方程式

[▶ 26:23](https://youtu.be/OqSeNz0ND3E?t=1583)（講義 p. 5）$f\left(x\right)\approx S\left(x\right)=\sum_{i=0}^nc_i\varphi_i\left(x\right)$。定義 **$\omega$-weighted error**：

$$
E\equiv\int_a^b\omega\left(x\right)\left(f\left(x\right)-S\left(x\right)\right)^2dx
=\int_a^b\omega\left(x\right)\left(f\left(x\right)-\sum_{i=0}^nc_i\varphi_i\left(x\right)\right)^2dx .
$$

【口頭】有時對某些位置特別在意，就把那裡的權重放大；不在意的地方權重放低。這相當於在 $\omega$ 的權重下算 $a$ 到 $b$ 的誤差平方和。

**最佳近似**：讓 $E$ 最小的 $\left\{c_i\right\}$：

$$
\frac{\partial E}{\partial c_j}=0\quad\text{for all }j=0,1,2,\dots,n,
$$

$n+1$ 道方程式解 $n+1$ 個未知數。

**推導**（[▶ 27:55](https://youtu.be/OqSeNz0ND3E?t=1675)，講義 p. 6）：$x$ 的積分和 $c_j$ 的微分無關，順序對調；$\omega$ 和 $f$ 與 $c_j$ 無關；summation 裡 $c_i$ 彼此獨立，$\partial c_i/\partial c_j$ 只有 $i=j$ 時為 1，所以對 $c_j$ 微分只剩 $-\varphi_j$：

$$
\begin{aligned}
0=\frac{\partial E}{\partial c_j}
&=\int_a^b\omega\left(x\right)\,2\left(f\left(x\right)-\sum_{i=0}^nc_i\varphi_i\left(x\right)\right)\left(-\varphi_j\left(x\right)\right)dx\\
&=-2\left\{\int_a^b\omega\left(x\right)f\left(x\right)\varphi_j\left(x\right)dx-\sum_{i=0}^nc_i\int_a^b\omega\left(x\right)\varphi_i\left(x\right)\varphi_j\left(x\right)dx\right\}.
\end{aligned}
$$

（第二個等號：summation 和積分對調，$c_i$ 與 $x$ 無關移到積分外。）大括號為 0：

$$
\boxed{\ \sum_{i=0}^nc_i\int_a^b\omega\left(x\right)\varphi_i\left(x\right)\varphi_j\left(x\right)dx=\int_a^b\omega\left(x\right)f\left(x\right)\varphi_j\left(x\right)dx,\qquad j=0,1,\dots,n\ }
$$

**矩陣形式**（[▶ 31:36](https://youtu.be/OqSeNz0ND3E?t=1896)）：令 $a_{ij}=\int_a^b\omega\varphi_i\varphi_jdx$（$i,j=0..n$）、$b_j=\int_a^b\omega f\varphi_jdx$，這是 $\left(n+1\right)\times\left(n+1\right)$ 的線性系統 $A\mathbf c=\mathbf b$。

**一定有解嗎？**（[▶ 32:38](https://youtu.be/OqSeNz0ND3E?t=1958)）只要 $\left\{\varphi_i\right\}$ 線性獨立（L.I.），$A$ 就是 non-singular，解存在且唯一。解出 $\mathbf c$ 代回線性組合，就是讓加權誤差平方和最小的最佳近似函數。

### 6.2 正交時：矩陣變對角

[▶ 33:39](https://youtu.be/OqSeNz0ND3E?t=2019)（講義 p. 6）解矩陣方程式計算量不少，因為方程式是**耦合**的。若展開函數正交（**不是必要條件**，講義：with orthogonality (not necessary)），$a_{ij}=\alpha_i\delta_{ij}$，$A$ 是**對角矩陣**，非對角線全為 0，$n+1$ 道方程式 **decoupled**：

$$
\sum_{i=0}^nc_i\alpha_i\delta_{ij}=\int_a^b\omega f\varphi_jdx
\ \Longrightarrow\
\alpha_jc_j=\int_a^b\omega f\varphi_jdx
$$

（summation 裡只剩 $i=j$ 那一項。）所以

$$
\boxed{\ c_j=\frac{\displaystyle\int_a^b\omega\left(x\right)f\left(x\right)\varphi_j\left(x\right)dx}{\alpha_j}
=\frac{\displaystyle\int_a^b\omega\left(x\right)f\left(x\right)\varphi_j\left(x\right)dx}{\displaystyle\int_a^b\omega\left(x\right)\varphi_j\left(x\right)\varphi_j\left(x\right)dx}\ }
$$

正交的展開函數在數學上簡化非常多。

---

## 7. 常用的展開函數

[▶ 35:43](https://youtu.be/OqSeNz0ND3E?t=2143)（講義 p. 7）三組都是正交的。

**(i) Fourier series**：$\left[a,b\right]=\left[-\pi,\pi\right]$，$\omega\left(x\right)=1$：

$$
\varphi_0\left(x\right)=1,\qquad\varphi_k\left(x\right)=\cos\left(kx\right),\qquad\varphi_{k+n}\left(x\right)=\sin\left(kx\right),\qquad k=1,2,\dots,n,
$$
$$
\int_{-\pi}^{\pi}\varphi_k^2\left(x\right)dx=\begin{cases}2\pi&\text{if }k=0\\ \pi&\text{if }k\ge1\end{cases}.
$$

- 【口頭】要近似的是**偶函數**，只用 cos 就好；是**奇函數**，只用 sin；一般函數兩者都要。wave number 最大到 $n$ 時，共 $2n+1$ 個展開函數。
- $k=0$ 是常數 1，從 $-\pi$ 積到 $\pi$ 得 $2\pi$；cos² 或 sin² 積分得 $\pi$。
- 工程上（[▶ 37:44](https://youtu.be/OqSeNz0ND3E?t=2264)）常直接用複數形式，同時包含正弦、餘弦成分：
$$
\varphi_k\left(x\right)=\exp\left(\sqrt{-1}\,kx\right),\qquad k=0,1,2,\dots,n .
$$

**(ii) Chebyshev polynomials**（[▶ 38:15](https://youtu.be/OqSeNz0ND3E?t=2295)）：$\left[a,b\right]=\left[-1,1\right]$，$\omega\left(x\right)=1/\sqrt{1-x^2}$（靠近 $\pm1$ 兩個邊界權重大，特別在意邊界、希望那裡算得最準）：

$$
\varphi_k\left(x\right)=T_k\left(x\right)=\cos\left(k\cos^{-1}x\right),\quad k=0,1,\dots,n;\qquad
\int_{-1}^{1}\frac{T_k^2\left(x\right)}{\sqrt{1-x^2}}dx=\begin{cases}\pi&\text{for }k=0\\ \pi/2&\text{for }k\ge1\end{cases}.
$$

**(iii) Legendre polynomials**（[▶ 39:16](https://youtu.be/OqSeNz0ND3E?t=2356)）：$\left[a,b\right]=\left[-1,1\right]$，$\omega\left(x\right)=1$（沒有特別偏重哪裡）：

$$
\varphi_k\left(x\right)=L_k\left(x\right),\quad k=0,1,\dots,n;\qquad\int_{-1}^{1}L_k^2\left(x\right)dx=\frac{2}{2k+1}.
$$

【口頭】[▶ 40:18](https://youtu.be/OqSeNz0ND3E?t=2418) 三組都正交，數學處理佔很大優勢。理論上 $k$ 可以延伸到無窮大，形成連續函數（$C^\infty$）的完整基底：任意連續函數都可以用它們的線性組合組合出來。

---

## 8. 應用到 ODE：問題與變分法

[▶ 40:48](https://youtu.be/OqSeNz0ND3E?t=2448)（講義 p. 8）用一個很簡單的例子說明這個想法怎麼應用。**二階線性 ODE**，未知函數 $y=y\left(x\right)$：

$$
-\frac{d}{dx}\left(p\left(x\right)\frac{dy}{dx}\right)+q\left(x\right)y=f\left(x\right),\qquad0\le x\le1,\qquad y\left(0\right)=y\left(1\right)=0
$$

（homogeneous 邊界條件。）$p,q,f$ 是題目給的。

**唯一解的充分條件**（[▶ 41:54](https://youtu.be/OqSeNz0ND3E?t=2514)）：$p\left(x\right)\in C^1\left[0,1\right]$（本身與一次微分連續），$q,f\in C^0\left[0,1\right]$，且存在 $\delta>0$ 使 $p\left(x\right)\ge\delta$、$q\left(x\right)\ge0$（$0\le x\le1$）。

**變分法（Principle of Variation）**（[▶ 42:25](https://youtu.be/OqSeNz0ND3E?t=2545)）：【口頭】變分法是一個數學技巧，本課不教，直接接受它推導出的結果。

唯一解就是這樣的函數：

- 屬於 $C^2\left[0,1\right]$（函數、一次、二次微分都連續），
- 滿足邊界條件，
- 並且讓下面的積分**最小**：
$$
I\left(u\left(x\right)\right)\equiv\int_0^1\left\{p\left(x\right)\left(\frac{du}{dx}\right)^2+q\left(x\right)u^2\left(x\right)-2f\left(x\right)u\left(x\right)\right\}dx .
$$

白話（[▶ 43:57](https://youtu.be/OqSeNz0ND3E?t=2637)）：先把 $C^2$ 裡滿足邊界條件的函數全部挑出來，形成一個集合（講義圖中的藍色大集合）。從中任取一個函數 $u$ 代進積分算出 $I$——$I$ 是「函數的函數」，代不同的 $u$ 得不同的值。變分法說：**讓 $I$ 最小的那個 $u$，剛好滿足那道二階線性 ODE**；它又來自滿足邊界條件的集合，而解是唯一的，所以它就是我們要的解。

結論（[▶ 46:28](https://youtu.be/OqSeNz0ND3E?t=2788)）：透過變分法，把「解 ODE 邊界值問題」變成「在集合裡找讓 $I$ 最小的函數」的**最小值問題**。

> 以下**不是逐字稿內容**，是依微積分推論的驗證（課堂明說不教變分法）：在 $u$ 上加一個小擾動 $\epsilon v$（$v\left(0\right)=v\left(1\right)=0$），$I$ 對 $\epsilon$ 的一階變化是 $2\int_0^1\left(pu'v'+quv-fv\right)dx$。對第一項分部積分，邊界項因 $v\left(0\right)=v\left(1\right)=0$ 消失，得 $2\int_0^1v\left\{-\left(pu'\right)'+qu-f\right\}dx$。對所有 $v$ 都為 0，就得到原 ODE $-\left(pu'\right)'+qu=f$。

---

## 9. 應用到 ODE：近似法求最小值

### 9.1 選滿足邊界條件的展開函數

[▶ 46:59](https://youtu.be/OqSeNz0ND3E?t=2819)（講義 p. 9，標題「Approximation Theory ~ ONE IDEA」）

**第一步**：選一組線性獨立函數 $\left\{\varphi_k\left(x\right)\right\}_{k=0}^n$（例如正弦餘弦、Chebyshev、Legendre）。這是自己選的，選定後就已知。

**附帶條件**（[▶ 47:31](https://youtu.be/OqSeNz0ND3E?t=2851)）：可以要求每一個都滿足 homogeneous 邊界條件：

$$
\varphi_k\left(0\right)=\varphi_k\left(1\right)=0 .
$$

【口頭】這個條件**不是必要的**，是設計方法時可以選擇的，各有優缺點。這裡只是選它做例子；後面應用到 PDE 會介紹更多例子，有時滿足、有時不滿足，到時觀念會更清楚。

### 9.2 集合 Φn 與收斂的想法

[▶ 49:04](https://youtu.be/OqSeNz0ND3E?t=2944)（講義 pp. 9–10）定義 $\Phi_n$：這組展開函數 span 出來的所有函數：

$$
\Phi_n\equiv\left\{y_n\left(x\right)\ \mid\ y_n\left(x\right)=\sum_{k=0}^nc_k\varphi_k\left(x\right)\right\}.
$$

從 $\Phi_n$ 挑一個函數近似真解：

$$
y\left(x\right)\approx y_n\left(x\right)=\sum_{k=0}^nc_k\varphi_k\left(x\right)\in\Phi_n .
$$

挑哪一個最好 ⇔ 哪一組係數 $c$ 最好。

**邊界條件自動滿足**（[▶ 51:08](https://youtu.be/OqSeNz0ND3E?t=3068)）：

$$
y_n\left(0\right)=\sum_{k=0}^nc_k\varphi_k\left(0\right)=0,\qquad y_n\left(1\right)=\sum_{k=0}^nc_k\varphi_k\left(1\right)=0 .
$$

- **優點**（[▶ 52:08](https://youtu.be/OqSeNz0ND3E?t=3128)）：後面求 $c$ 時不必擔心邊界條件，係數怎麼選都滿足。
- **缺點**：選 $\varphi_k$ 時多了限制，挑選可能變困難。

**集合關係**（[▶ 53:08](https://youtu.be/OqSeNz0ND3E?t=3188)）：真解 $y\in C^2\left[0,1\right]$ 且滿足 BC；$y_n\in\Phi_n\subseteq C^2\left[0,1\right]$ 且滿足 BC。所以 $\Phi_n$ 是藍色大集合的子集合（講義圖中的黃色集合）。

- $n$ 從 $n_1$ 提高到 $n_2>n_1$：展開函數越多，組合出的函數越多，$\Phi_{n_2}$ 比 $\Phi_{n_1}$ 大。
- $n\to\infty$：$\Phi_n$ 趨近藍色大集合。

**哪個 $y_n$ 最好？**（[▶ 54:41](https://youtu.be/OqSeNz0ND3E?t=3281)，講義 p. 10）真解是藍色集合裡讓 $I$ 最小的函數；數值上只能在黃色集合 $\Phi_n$ 裡找，依此類推，就找**在 $\Phi_n$ 裡讓 $I$ 最小**的那一個。

- **Convergence**：$y_n\to y\left(x\right)$ as $n\to\infty$——$n\to\infty$ 時黃色集合等於藍色集合，找到的就是真解。
- 數值上 $n$ 有限，黃色集合較小；找到的有機會是真解，但不保證，一般是近似解。

### 9.3 推導矩陣方程式

[▶ 56:46](https://youtu.be/OqSeNz0ND3E?t=3406)（講義 pp. 10–11）把 $u=\sum c_k\varphi_k$ 代進 $I$。summation 和微分對調，$c_k$ 是常數，$du/dx=\sum_kc_k\varphi_k'$（$'$ 是對 $x$ 微分）：

$$
I\left(u\left(x\right)\in\Phi_n\right)=I\left(\sum_{k=0}^nc_k\varphi_k\left(x\right)\right)
=\int_0^1\left\{p\left(x\right)\left(\sum_{k=0}^nc_k\varphi_k'\left(x\right)\right)^2+q\left(x\right)\left(\sum_{k=0}^nc_k\varphi_k\left(x\right)\right)^2-2f\left(x\right)\left(\sum_{k=0}^nc_k\varphi_k\left(x\right)\right)\right\}dx .
$$

$p,q,f$ 是題目給的，$\varphi_k$ 和 $\varphi_k'$ 是自己選的、已知，唯一還沒決定的是 $n+1$ 個獨立係數 $c_k$。所以 $I$ 可以看成 $c_0,\dots,c_n$ 的函數（[▶ 59:24](https://youtu.be/OqSeNz0ND3E?t=3564)）。

**MINIMIZATION**：

$$
\frac{\partial I}{\partial c_j}=0,\qquad j=0,1,2,\dots,n .
$$

**逐項微分**（[▶ 1:00:28](https://youtu.be/OqSeNz0ND3E?t=3628)）：積分和微分對調。$c_k$ 彼此獨立，$\partial c_k/\partial c_j=\delta_{kj}$，所以 $\frac{\partial}{\partial c_j}\sum_kc_k\varphi_k'=\varphi_j'$、$\frac{\partial}{\partial c_j}\sum_kc_k\varphi_k=\varphi_j$。用 chain rule：

- 第一項：$p\cdot2\left(\sum_kc_k\varphi_k'\right)\varphi_j'$；
- 第二項（[▶ 1:02:03](https://youtu.be/OqSeNz0ND3E?t=3723)）：$q\cdot2\left(\sum_kc_k\varphi_k\right)\varphi_j$；
- 第三項：$-2f\varphi_j$。

$$
0=\frac{\partial I}{\partial c_j}=\int_0^1\left\{2p\left(x\right)\varphi_j'\left(x\right)\left(\sum_{k=0}^nc_k\varphi_k'\left(x\right)\right)+2q\left(x\right)\varphi_j\left(x\right)\left(\sum_{k=0}^nc_k\varphi_k\left(x\right)\right)-2f\left(x\right)\varphi_j\left(x\right)\right\}dx .
$$

**整理**（[▶ 1:03:05](https://youtu.be/OqSeNz0ND3E?t=3785)）：前兩項的 summation 和積分對調、$c_k$ 移到積分外並合併；第三項照抄、分開寫：

$$
0=2\sum_{k=0}^nc_k\underbrace{\int_0^1\left\{p\left(x\right)\varphi_j'\left(x\right)\varphi_k'\left(x\right)+q\left(x\right)\varphi_j\left(x\right)\varphi_k\left(x\right)\right\}dx}_{a_{jk}}-2\underbrace{\int_0^1f\left(x\right)\varphi_j\left(x\right)dx}_{b_j}.
$$

- **$a_{jk}$**（[▶ 1:05:37](https://youtu.be/OqSeNz0ND3E?t=3937)）：中括號裡全是已知函數，可以積分。能手算就手算；$\varphi$ 有正交關係可能更好算；一般情形不太手推，設計數值積分求值即可。$j,k=0..n$，共 $\left(n+1\right)\times\left(n+1\right)$ 個，形成矩陣 $A$。
- **對稱**（[▶ 1:07:08](https://youtu.be/OqSeNz0ND3E?t=4028)）：$j,k$ 對調，$\varphi_1'\varphi_2'$ 和 $\varphi_2'\varphi_1'$ 一樣，積分值也一樣：$a_{kj}=a_{jk}$，$A$ 是**對稱矩陣**。
- **$b_j$**（[▶ 1:07:39](https://youtu.be/OqSeNz0ND3E?t=4059)）：$f$ 給定、$\varphi_j$ 選定，用數值積分算；$n+1$ 個，形成向量 $\mathbf b$。

兩倍約掉（[▶ 1:08:11](https://youtu.be/OqSeNz0ND3E?t=4091)）：

$$
\boxed{\ \sum_{k=0}^na_{jk}c_k=b_j,\qquad j=0,1,2,\dots,n\qquad\left(A\mathbf c=\mathbf b\right)\ }
$$

講義：**Solving ODE becomes solving matrix (algebraic) equations.** 解出 $c_k$ 代回線性組合，$y_n$ 就是近似解。

【口頭】[▶ 1:09:16](https://youtu.be/OqSeNz0ND3E?t=4156) 原本要解 ODE；透過變分法變成最小值問題；再用近似理論，推導到最後變成解一個代數方程式（矩陣方程式）。

> 以下**不是逐字稿內容**，是依 $a_{jk}$ 的形式與第 04 集推論的：對任意非零 $\mathbf c$，$\mathbf c^TA\mathbf c=\int_0^1\left\{p\left(\sum_kc_k\varphi_k'\right)^2+q\left(\sum_kc_k\varphi_k\right)^2\right\}dx$。因 $p\ge\delta>0$、$q\ge0$，且若 $\sum_kc_k\varphi_k'\equiv0$，則 $\sum_kc_k\varphi_k$ 是常數，又在 $x=0$ 為 0，所以恆為 0，與線性獨立矛盾；因此這個值 $>0$。所以 $A$ 是**對稱正定**矩陣，第 04 集的 Cholesky 分解和 Conjugate Gradient 都可以用。

### 9.4 程式怎麼寫；人腦與電腦的分工

[▶ 1:09:46](https://youtu.be/OqSeNz0ND3E?t=4186)【口頭】

1. 寫一個**數值積分副程式**，算出 $A$ 的所有元素和 $\mathbf b$ 的所有分量（這個例子 $A$ 剛好對稱）。
2. 寫一個**解矩陣方程式的副程式**（[▶ 1:10:19](https://youtu.be/OqSeNz0ND3E?t=4219)）：給它 $A$、$\mathbf b$，用第 04 集的方法求 $\mathbf c$，例如 LU decomposition、高斯消去法、迭代法、conjugate gradient method 等。

> ⚠️ 待確認：[▶ 1:10:19](https://youtu.be/OqSeNz0ND3E?t=4219) 字幕在「迭代的方法」後舉例「copy measure」，依第 04 集內容推測是 Jacobi method，未能確定。

**分工**（[▶ 1:10:50](https://youtu.be/OqSeNz0ND3E?t=4250)）：電腦只是照指令做數值積分、解矩陣方程式，不了解為什麼。為什麼要做這些積分、為什麼矩陣和 $\mathbf b$ 長這樣、算出來的 $\mathbf c$ 要拿去和 $\varphi_k$ 組合成 ODE 的近似解——這些都由**人腦**決定。

---

## 10. 一頁速查表

| 項目 | 公式 | 關鍵一步 |
|---|---|---|
| 最小平方 | $E=\sum_i\left(y_i-f\left(x_i;a,b,\dots\right)\right)^2$，$\partial E/\partial a=\partial E/\partial b=\cdots=0$ | 不必通過資料點 |
| 最小平方直線 | $a=\dfrac{N\sum x_iy_i-\sum x_i\sum y_i}{N\sum x_i^2-\left(\sum x_i\right)^2}$，$b=\dfrac{\sum x_i^2\sum y_i-\sum x_iy_i\sum x_i}{N\sum x_i^2-\left(\sum x_i\right)^2}$ | $a,b$ 的二元一次聯立 |
| 近似理論 | $f\approx S=\sum_{i=0}^nc_i\varphi_i$ | 選 L.I.＋complete 的 $\varphi_i$；調 $c_i$ |
| 線性獨立 | $\sum c_i\varphi_i\equiv0\Rightarrow$ 全部 $c_i=0$ | 整組的性質；含零函數必相依 |
| 正交 | $\int_a^b\omega\varphi_i\varphi_jdx=\alpha_i\delta_{ij}$ | orthonormal：$\alpha_i=1$ |
| 加權最佳近似 | $\sum_ic_i\int\omega\varphi_i\varphi_j=\int\omega f\varphi_j$ | $\partial E/\partial c_j=0$；L.I. ⇒ 唯一解 |
| 正交時 | $c_j=\int\omega f\varphi_j\big/\int\omega\varphi_j^2$ | 矩陣變對角，decoupled |
| Fourier | $\left[-\pi,\pi\right]$，$\omega=1$；$\int\varphi_k^2=2\pi\left(k=0\right),\ \pi\left(k\ge1\right)$ | 偶函數只用 cos，奇函數只用 sin |
| Chebyshev | $\left[-1,1\right]$，$\omega=1/\sqrt{1-x^2}$，$T_k=\cos\left(k\cos^{-1}x\right)$；$\pi\left(k=0\right),\ \pi/2\left(k\ge1\right)$ | 重視邊界 |
| Legendre | $\left[-1,1\right]$，$\omega=1$；$\int L_k^2=2/\left(2k+1\right)$ | — |
| ODE 變分 | $-\left(py'\right)'+qy=f$，$y\left(0\right)=y\left(1\right)=0$ ⇔ 最小化 $I\left(u\right)=\int_0^1\left(pu'^2+qu^2-2fu\right)dx$ | 唯一解條件：$p\ge\delta>0$、$q\ge0$ |
| 近似解 | $y_n=\sum c_k\varphi_k$，$\varphi_k\left(0\right)=\varphi_k\left(1\right)=0$；$\sum_ka_{jk}c_k=b_j$ | $a_{jk}=\int_0^1\left(p\varphi_j'\varphi_k'+q\varphi_j\varphi_k\right)dx=a_{kj}$，$b_j=\int_0^1f\varphi_jdx$ |

---

## 11. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 近似理論應用到 PDE（global／local approximation、Galerkin 與 collocation、初始與邊界條件） | [第 11 集](11-approximation-theory-2.md) §2–§5 |
| 展開函數「滿足或不滿足邊界條件」各有優缺點 | [第 11 集](11-approximation-theory-2.md) §3.2、§4.3、§4.5（Tau method vs 展開函數自帶 BC） |
| 數值積分求 $a_{jk}$、$b_j$；Chebyshev／Legendre 與加權高斯積分 | 承接第 05 集 |
| 解 $A\mathbf c=\mathbf b$（LU、高斯消去、迭代、CG） | 承接第 04 集 |
| 不必通過資料點 vs 內插 | 承接第 03 集 |

---

## 附：本集一句話總結

> **近似理論用一組線性獨立且完整的展開函數 $\varphi_k$ 的線性組合當近似解，再依目標（加權最小平方誤差、或變分法給的積分 $I$ 最小）對各係數偏微等於 0，得到 $\left(n+1\right)$ 階矩陣方程式 $A\mathbf c=\mathbf b$；展開函數正交時矩陣變對角、係數可直接寫出，而 ODE 邊界值問題經變分法變成最小值問題後，也就變成解一個對稱的矩陣方程式。**

---

## ⚠️ 待確認清單

1. [▶ 1:10:19](https://youtu.be/OqSeNz0ND3E?t=4219) 字幕「copy measure」是哪個迭代法：依第 04 集推測為 Jacobi method，未能確定。

---

*筆記依據黃美嬌教授「數值分析」（臺大開放式課程 110S101）CH9 Approximation Theory (I) 錄影逐字稿（whisper large-v3-turbo，1:12:04）與講義 `10_講義_CH9 Approximation Theory (I).pdf` 整理。*
