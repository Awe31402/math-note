---
course: 數值分析（臺大機械系，黃美嬌；臺大開放式課程 110S101）
episode: 6
lecture: CH7 Ordinary Differential Equation (I)
date: 未標示（OCW 110S101 錄影）
video: https://youtu.be/XF5fbYyml2M
notes: 講義 `6_講義_CH7 Ordinary Differential Equation (I).pdf` pp. 1–16
---

# 第 6 集 · CH7：常微分方程式的初始值問題（I） [▶ 影片](https://youtu.be/XF5fbYyml2M)

← 上一集：[05](05-differentiation-and-integration.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[07](07-ordinary-differential-equation-2.md) →

> **課程**：數值分析（Numerical Analysis），臺大機械工程學系，臺大開放式課程 110S101 — 第 6 集
> **講者**：黃美嬌教授
> **來源**：YouTube 錄影逐字稿（1:40:18，whisper large-v3-turbo）＋ 講義 `6_講義_CH7 Ordinary Differential Equation (I).pdf` pp. 1–16
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【講義補充】` 講義有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：whisper 把「常微分」聽成「常為分／常委分／長微分／長尾分／常規分」，「偏微分」聽成「片微分」，「偏微」聽成「偏為／偏維／編維」，「微分」聽成「尾分／為分／維分」，「常微」聽成「常圍／常為」，「工數」聽成「公訴」，「未知數」聽成「位置數」，「聯立」聽成「聯力／連力／聯粒」，「近似值」聽成「近視值」，「泰勒級數」聽成「泰勒急速／胎勒急速／態熱極數」，「truncation error」聽成「tuncation all／tuncation L」，「rounding error」聽成「Rounding L／Rounding Allo／Runding Arrow」，「ill-posed」聽成「ear pose」，「$\kappa$」聽成「CAPA」，「有限大／上限」聽成「有線大／上線」，「實數」聽成「時數」，「chain rule」聽成「圈錄／Train Rule」，「Euler method」聽成「Oil Maser／OILER MESER／OEURMESOR」，「Crank-Nicolson」聽成「Clank Nicholson／Kranco-Nikason／Granco Nicholson」，「leap-frog」聽成「LipflugMaser／Lipflag」，「Runge-Kutta」聽成「Rongin-Kuta／Rongjin-Kuta／Round-Gin Kuta」，「Heun's method」聽成「Hughes Meso」，「四階」聽成「世界」，「Adams-Bashforth」聽成「Aden Space Force」，「Adams-Moulton」聽成「Adams Mountain」，「梯形」聽成「T 形／T 型」，「時間積分法」聽成「時間基本法」，「照抄」聽成「造超」，「初猜值」聽成「出差值」，「$u_1$」聽成「UE」。以下正文一律依講義還原，不再逐處標註。

> 這一集開始用前兩章的數值微分、數值積分來解**常微分方程式（ODE）的初始值問題**：$y'=f\left(t,y\right)$、$y\left(a\right)=y_a$。先檢查問題是不是 **well-posed**；接著把時間軸離散化，問題變成「已知 $y_0,\dots,y_n$，求 $y_{n+1}$」，並把方法分成**顯性／隱性**、**單步／多步**。方法依序是：**Taylor method**（含 forward Euler）、**backward Euler**、**Crank-Nicolson**、**leap-frog**、**Runge-Kutta**（二、三、四階）、**Adams-Bashforth**、**Adams-Moulton**、**predictor-corrector**，再整理成一般的多步法公式。最後說明**聯立 ODE** 寫成向量就和一道方程式同樣處理，**高階 ODE** 用降階技巧變成聯立一階 ODE。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 問題設定：初始值問題](#1-問題設定初始值問題)
- [2. Well-posed 與兩個充分條件](#2-well-posed-與兩個充分條件)
- [3. 離散化與方法分類](#3-離散化與方法分類)
- [4. Taylor method](#4-taylor-method)
  - [4.1 公式](#41-公式)
  - [4.2 怎麼求 y 的高階導數：對時間的常微](#42-怎麼求-y-的高階導數對時間的常微)
  - [4.3 每步誤差與累積誤差](#43-每步誤差與累積誤差)
  - [4.4 ODE 的「迭代」和求根的迭代不一樣](#44-ode-的迭代和求根的迭代不一樣)
- [5. Forward 與 Backward Euler](#5-forward-與-backward-euler)
- [6. 用數值積分的眼光看：Crank-Nicolson 與 leap-frog](#6-用數值積分的眼光看crank-nicolson-與-leap-frog)
  - [6.1 積分形式](#61-積分形式)
  - [6.2 Crank-Nicolson（梯形法）](#62-crank-nicolson梯形法)
  - [6.3 Leap-frog（中點長方形法）](#63-leap-frog中點長方形法)
  - [6.4 多步法的起步問題；準確性、效率、穩定性](#64-多步法的起步問題準確性效率穩定性)
- [7. Runge-Kutta methods](#7-runge-kutta-methods)
  - [7.1 二階 RK 的想法](#71-二階-rk-的想法)
  - [7.2 推導：兩個 Taylor 展開逐項比對](#72-推導兩個-taylor-展開逐項比對)
  - [7.3 三個常見的二階 RK](#73-三個常見的二階-rk)
  - [7.4 三階與四階 RK](#74-三階與四階-rk)
- [8. Adams-Bashforth methods](#8-adams-bashforth-methods)
- [9. Adams-Moulton methods](#9-adams-moulton-methods)
- [10. 穩定性與 Predictor-Corrector](#10-穩定性與-predictor-corrector)
- [11. 一般的多步法](#11-一般的多步法)
- [12. 聯立 ODE](#12-聯立-ode)
- [13. 高階 ODE：降階技巧](#13-高階-ode降階技巧)
- [14. 一頁速查表](#14-一頁速查表)
- [15. 與後續集數的連結](#15-與後續集數的連結)
- [附：本集一句話總結](#附本集一句話總結)
- [⚠️ 待確認清單](#️-待確認清單)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 講義 |
|---|---|---|
| 問題設定、為什麼要數值解 | [▶ 00:00](https://youtu.be/XF5fbYyml2M?t=0) | p. 1 |
| Well-posed 定義與充分條件 | [▶ 02:05](https://youtu.be/XF5fbYyml2M?t=125) | pp. 1–2 |
| 離散化、顯性／隱性、單步／多步 | [▶ 07:47](https://youtu.be/XF5fbYyml2M?t=467) | pp. 2–3 |
| Taylor method、常微的展開、累積誤差 | [▶ 13:32](https://youtu.be/XF5fbYyml2M?t=812) | pp. 3–5 |
| Forward／Backward Euler | [▶ 28:20](https://youtu.be/XF5fbYyml2M?t=1700) | pp. 5–6 |
| 積分觀點、Crank-Nicolson、leap-frog | [▶ 33:05](https://youtu.be/XF5fbYyml2M?t=1985) | pp. 6–7 |
| Runge-Kutta（二、三、四階） | [▶ 43:55](https://youtu.be/XF5fbYyml2M?t=2635) | pp. 7–10 |
| Adams-Bashforth | [▶ 1:06:30](https://youtu.be/XF5fbYyml2M?t=3990) | pp. 10–11 |
| Adams-Moulton | [▶ 1:13:44](https://youtu.be/XF5fbYyml2M?t=4424) | pp. 12–13 |
| 穩定性、Predictor-Corrector | [▶ 1:18:52](https://youtu.be/XF5fbYyml2M?t=4732) | p. 13 |
| 一般多步法總結 | [▶ 1:23:01](https://youtu.be/XF5fbYyml2M?t=4981) | p. 14 |
| 聯立 ODE | [▶ 1:27:43](https://youtu.be/XF5fbYyml2M?t=5263) | pp. 15–16 |
| 高階 ODE 降階 | [▶ 1:34:33](https://youtu.be/XF5fbYyml2M?t=5673) | p. 16 |

> 註：講義每頁印兩張投影片，頁碼以 PDF 頁碼（頁尾數字）為準。

---

## 1. 問題設定：初始值問題

[▶ 00:00](https://youtu.be/XF5fbYyml2M?t=0)（講義 p. 1）學完數值微分和數值積分，就可以開始設計數值方法解常微分方程式和偏微分方程式。先從**初始條件**的常微分方程式開始：

$$
\text{GIVEN: }\ \frac{dy}{dt}=y'\left(t\right)=f\left(t,y\right),\quad y\left(a\right)=y_a;\qquad
\text{FIND: }\ y\left(t\right),\ a<t\le b .
$$

$f$ 一般可以同時是時間 $t$ 和 $y$ 本身的函數。

【口頭】[▶ 01:01](https://youtu.be/XF5fbYyml2M?t=61) 若 ODE 是線性的，工程數學教的技巧通常不難求出解；若 $f$ 是**非線性**的，工數的方法通常求不出真正的解。而且從數值分析的角度看，不管是一道還是聯立、線性還是非線性、一階還是高階，**方法都只有一種**——學一種就能解各式各樣的 ODE，這是數值方法優越的地方。

---

## 2. Well-posed 與兩個充分條件

[▶ 02:05](https://youtu.be/XF5fbYyml2M?t=125)（講義 p. 1）解之前先檢查問題是不是 **well-posed**：解對擾動是否很敏感。【口頭】數值世界有無法避免的 rounding error；若問題對誤差很敏感（ill-posed），電腦算出的解可能「失之毫釐，差之千里」，可靠度大大降低。

**兩個 rounding error 來源**（[▶ 03:06](https://youtu.be/XF5fbYyml2M?t=186)）：

1. 計算 $f$ 時得到的是帶 rounding error 的值，記為 $f+\delta\left(t\right)$；
2. 初始值 $y_a$ 不一定是 machine number，電腦用的是最接近的 machine number，帶誤差 $\varepsilon_0$。

電腦實際解的是**擾動系統**，解記為 $z\left(t\right)$：

$$
\frac{dz}{dt}=f\left(t,z\right)+\delta\left(t\right),\quad a<t\le b;\qquad z\left(a\right)=y_a+\varepsilon_0 .
$$

問題：$z\left(t\right)\approx y\left(t\right)$ 嗎？需要兩件事（[▶ 04:10](https://youtu.be/XF5fbYyml2M?t=250)）：

1. **唯一性**：原問題有唯一解 $y\left(t\right)$。【口頭】沒有解，數值怎麼求都求不到；解不唯一，數值解在誤差影響下可能收斂到不是你想要的那一個。
2. **Well-posed**（[▶ 04:40](https://youtu.be/XF5fbYyml2M?t=280)）：對任意 $\varepsilon>0$，存在 $\kappa\left(\varepsilon\right)>0$，使得只要 $\left|\varepsilon_0\right|<\varepsilon$，且 $\delta\left(t\right)\in C^0\left[a,b\right]$、$\left|\delta\left(t\right)\right|<\varepsilon$，擾動問題就有唯一解 $z\left(t\right)$，且
$$
\left|z\left(t\right)-y\left(t\right)\right|<\kappa\left(\varepsilon\right)\,\varepsilon,\qquad a<t\le b .
$$
白話：輸入的誤差小於 $\varepsilon$，解的誤差就能被 $\kappa\varepsilon$ 管住。

**兩個充分條件**（[▶ 05:42](https://youtu.be/XF5fbYyml2M?t=342)，講義 p. 2），任一個成立就是 well-posed：

1. **Lipschitz condition**：$\left|f\left(t,y_2\right)-f\left(t,y_1\right)\right|\le L\left|y_2-y_1\right|$。
   - 【口頭】固定時間，畫 $f$ 對 $y$ 的曲線；曲線上**任兩點連線的斜率**有上限 $L$，不是無窮大。（講義寫名稱 Lipschitz condition，課堂未說名稱。）
2. $f\in C^0\left[a,b\right]$ 且 $\left|\partial f/\partial y\right|\le L$（某個 $L>0$）。
   - 【口頭】曲線上**任一點的切線斜率**都有限。

【口頭】[▶ 07:12](https://youtu.be/XF5fbYyml2M?t=432) 這兩個都只是**充分條件**：不滿足時不一定不是 well-posed。從工程角度，直接設計數值方法跑跑看，求得出來就 OK、求不出來就不 OK，可能是更快的確認方式。

---

## 3. 離散化與方法分類

[▶ 07:47](https://youtu.be/XF5fbYyml2M?t=467)（講義 pp. 2–3）數值世界是離散的。在 $\left[a,b\right]$ 切出時間點 $t_0=a,t_1,t_2,\dots$，數值方法給出 $y_n\approx y\left(t_n\right)$。一開始只知道 $y_0=y_a$ 和函數 $f$。因為是時間軸，必須**循序**求：用 $y_0$ 求 $y_1$；用 $y_0,y_1$ 求 $y_2$……

$$
\text{GIVEN: }\ y_0,y_1,\dots,y_n;\qquad\text{FIND: }\ y_{n+1}.
$$

每個方法就是提供一個**差分公式**，把已知的 $y$ 值和 $f$ 代進去，求出新的未知數 $y_{n+1}$。

**分類一：顯性 vs 隱性**（[▶ 10:57](https://youtu.be/XF5fbYyml2M?t=657)）

- **Explicit**：$y_{n+1}=F\left(y_0,y_1,\dots,y_n\right)$。右邊全是已知，代進去直接算出 $y_{n+1}$。
- **Implicit**：$y_{n+1}=F\left(y_0,\dots,y_n,y_{n+1}\right)$。右邊也含未知的 $y_{n+1}$。方程式裡還是只有一個未知數，但不能直接代入：$f$ 線性時移項就好；$f$ 非線性時要用**求根方法**（第 02 集）求 $y_{n+1}$，比較麻煩。

**分類二：單步 vs 多步**（[▶ 12:31](https://youtu.be/XF5fbYyml2M?t=751)）

- **One-step**：只用 $y_n$（可能再加 $y_{n+1}$）：$y_{n+1}=F\left(y_n\right)$ 或 $F\left(y_n,y_{n+1}\right)$。
- **Multi-step**：用兩個以上已知的 $y$：$y_{n+1}=F\left(y_{n-m+1},\dots,y_n\right)$ 或再加 $y_{n+1}$。用 $y_{n-1},y_n$ 是兩步，用 $y_{n-2},y_{n-1},y_n$ 是三步。

兩種分類互相獨立：步數只看用了先前幾個 $y$，和顯性或隱性無關。

---

## 4. Taylor method

### 4.1 公式

[▶ 13:32](https://youtu.be/XF5fbYyml2M?t=812)（講義 p. 3）**顯性、單步**。令 $dt=t_{n+1}-t_n$。$dt$ 不太大時，把 $y$ 對 $t_n$ 做 Taylor 展開：

$$
y_{n+1}=y\left(t_n+dt\right)=y\left(t_n\right)+dt\,y'\left(t_n\right)+\frac12dt^2y''\left(t_n\right)+\cdots+\frac{1}{k!}dt^ky^{\left(k\right)}\left(t_n\right)+O\left(dt^{k+1}\right).
$$

若能算出右邊各階導數，就用前面各項的和當 $y_{n+1}$ 的近似值，剩下的是 truncation error。這叫 **Taylor method of order $k$**。

### 4.2 怎麼求 y 的高階導數：對時間的常微

[▶ 15:37](https://youtu.be/XF5fbYyml2M?t=937)（講義 p. 4）

$$
y\left(t_n\right)=y_n,\qquad
y'\left(t_n\right)=f\left(t_n,y_n\right)\equiv f_n,
$$
$$
y''\left(t_n\right)=\left(\frac{df}{dt}\right)_{t=t_n,\,y=y_n}\equiv f_n',\qquad
y'''\left(t_n\right)=\left(\frac{d^2f}{dt^2}\right)_{t=t_n,\,y=y_n}\equiv f_n'' .
$$

（記號：$f'$ 是 $f$ 對時間的**常微**。）

**要注意：是常微不是偏微**（[▶ 17:08](https://youtu.be/XF5fbYyml2M?t=1028)）。$f=f\left(t,y\left(t\right)\right)$ 是雙變數函數；時間變動時 $y$ 也跟著變。若固定 $y$ 不動，做的是偏微。常微要把兩個變數造成的變化量加起來（chain rule）：

$$
\frac{df}{dt}=\frac{\partial f}{\partial t}+\frac{dy}{dt}\cdot\frac{\partial f}{\partial y}
=\left(\frac{\partial}{\partial t}+f\frac{\partial}{\partial y}\right)f\left(t,y\right).
$$

（第二步用 $dy/dt=f$。）所以「對時間常微」是運算子 $\frac{\partial}{\partial t}+f\frac{\partial}{\partial y}$。

**二次常微**（[▶ 19:41](https://youtu.be/XF5fbYyml2M?t=1181)）：運算子作用兩次。

$$
\frac{d^2f}{dt^2}=\left(\frac{\partial}{\partial t}+f\frac{\partial}{\partial y}\right)\left(\frac{\partial}{\partial t}+f\frac{\partial}{\partial y}\right)f
=\left(\frac{\partial^2}{\partial t^2}+\frac{\partial}{\partial t}\left(f\frac{\partial}{\partial y}\right)+\left(f\frac{\partial}{\partial y}\right)\frac{\partial}{\partial t}+f\frac{\partial}{\partial y}\left(f\frac{\partial}{\partial y}\right)\right)f .
$$

【口頭】展開時注意：**在微分後面的東西在微分裡面，在微分前面的東西在微分外面**。第二、四項要再用 chain rule 拆開（[▶ 21:12](https://youtu.be/XF5fbYyml2M?t=1272)）：

- $\frac{\partial}{\partial t}\left(f\frac{\partial f}{\partial y}\right)=\frac{\partial f}{\partial t}\frac{\partial f}{\partial y}+f\frac{\partial^2f}{\partial t\partial y}$；
- $f\frac{\partial}{\partial y}\left(f\frac{\partial f}{\partial y}\right)=f\left(\frac{\partial f}{\partial y}\right)^2+f^2\frac{\partial^2f}{\partial y^2}$。

第三項 $f\frac{\partial^2f}{\partial y\partial t}$ 和第一個拆出來的 $f\frac{\partial^2f}{\partial t\partial y}$ 合併成兩倍，共五項：

$$
\frac{d^2f}{dt^2}=\frac{\partial^2f}{\partial t^2}+\frac{\partial f}{\partial t}\cdot\frac{\partial f}{\partial y}+2f\cdot\frac{\partial^2f}{\partial t\partial y}+f\left(\frac{\partial f}{\partial y}\right)^2+f^2\frac{\partial^2f}{\partial y^2}.
$$

看起來複雜，但 $f$ 是題目給的，各個偏微都可以手動推出，代入 $t_n,y_n$ 就得到值。三階以上依此類推，越來越複雜。

### 4.3 每步誤差與累積誤差

[▶ 23:46](https://youtu.be/XF5fbYyml2M?t=1426)（講義 p. 5）

- **每一步**（$t_n\to t_{n+1}$）的 truncation error：$O\left(dt^{k+1}\right)$。
- **累積**：$y_1$ 帶一份誤差；$y_2$ 用了有誤差的 $y_1$，再多一份，共兩份；$y_3$ 三份……從 $0$ 積到 $T$ 共走 $T/dt$ 步：
$$
\frac{T}{dt}\cdot O\left(dt^{k+1}\right)\sim O\left(T\cdot dt^k\right).
$$

累積誤差和 $dt^k$ 成正比、也和**總模擬時間 $T$** 成正比，這叫 **$k$ 階**的時間積分法。

### 4.4 ODE 的「迭代」和求根的迭代不一樣

【口頭】[▶ 25:47](https://youtu.be/XF5fbYyml2M?t=1547)

- 求根、解矩陣的迭代：目標只有一個，猜不準就修正再猜，直到誤差小於容忍度。
- 時間積分的迭代：每次算出的 $y_1,y_2,y_3,\dots$ **都是要用的答案**。有誤差的 $y_1$ 拿去算 $y_2$，再加上公式本身的 truncation error，誤差越積越多。

所以**積分越久，答案越不準**。不能以為有了數值積分法就可以「積分 forever」；到了一個程度，就不能信任電腦給的答案了。

---

## 5. Forward 與 Backward Euler

**Forward Euler method**（[▶ 28:20](https://youtu.be/XF5fbYyml2M?t=1700)，講義 p. 5）：Taylor method 最常用的是**一階**（$k=1$），只展開到一次微分項。二階以上很少用，因為那些微分太難算、太複雜。

$$
y_{n+1}\approx y_n+dt\cdot f\left(t_n,y_n\right).
$$

- 一階、顯性、單步；累積誤差 $O\left(T\cdot dt\right)$。
- 完全不用手推 $f$ 的偏微，最簡單；但準確性不好。【口頭】只想快速得到參考值可以用；在乎準確性就不建議。

**從數值微分的角度看**（[▶ 29:53](https://youtu.be/XF5fbYyml2M?t=1793)）：移項成 $\left(y_{n+1}-y_n\right)/dt=f\left(t_n,y_n\right)=y'\left(t_n\right)$，就是用 **forward difference**（第 05 集）近似 $t_n$ 的一次微分。

**Backward Euler method**（[▶ 30:55](https://youtu.be/XF5fbYyml2M?t=1855)，講義 p. 6）：改在 $t_{n+1}$ 用 **backward difference**：

$$
y'\left(t_{n+1}\right)=f\left(t_{n+1},y_{n+1}\right)\approx\frac{y_{n+1}-y_n}{dt}
\ \Longrightarrow\
y_{n+1}\approx y_n+dt\cdot f\left(t_{n+1},y_{n+1}\right).
$$

- 右邊含未知的 $y_{n+1}$，$f$ 一般非線性，要用求根法 ⇒ **隱性**；只用 $y_n$ ⇒ **單步**。
- 誤差（[▶ 32:32](https://youtu.be/XF5fbYyml2M?t=1952)）：backward difference 的微分近似是一階誤差 $O\left(dt\right)$；兩邊乘 $dt$ 後每步誤差 $O\left(dt^2\right)$；累積 $O\left(T\cdot dt\right)$，**一階**。

---

## 6. 用數值積分的眼光看：Crank-Nicolson 與 leap-frog

### 6.1 積分形式

[▶ 33:05](https://youtu.be/XF5fbYyml2M?t=1985)（講義 p. 6）$y'=f$ 兩邊從 $t_n$ 積到 $t_{n+1}$：

$$
\text{exact: }\ y_{n+1}=y\left(t_n+dt\right)=y_n+\int_{t_n}^{t_{n+1}}f\left(t,y\left(t\right)\right)dt .
$$

把 $f$ 看成 $t$ 的單變數函數（$y$ 也是 $t$ 的函數），積分就是 $f$ 曲線在小區間 $\left[t_n,t_{n+1}\right]$ 下的面積：

- 以**左端點** $f_n$ 為高的長方形：面積 $dt\cdot f\left(t_n,y_n\right)$ ⇒ **forward Euler**。
- 以**右端點** $f_{n+1}$ 為高的長方形：面積 $dt\cdot f\left(t_{n+1},y_{n+1}\right)$ ⇒ **backward Euler**。

【口頭】依此類推，前面教的所有數值積分法都可以拿來解 ODE。

### 6.2 Crank-Nicolson（梯形法）

[▶ 35:35](https://youtu.be/XF5fbYyml2M?t=2135)（講義 p. 7）左右端點連線，用**梯形**面積（上底加下底乘高除以 2）：

$$
y_{n+1}\approx y_n+\frac{dt}{2}\left(f\left(t_n,y_n\right)+f\left(t_{n+1},y_{n+1}\right)\right).
$$

- 第 05 集證過梯形法（和長方形中點法）從 $a$ 積到 $b$ 的總誤差是二階；這裡從 $0$ 積到 $T$ 也一樣：累積誤差 $O\left(T\cdot dt^2\right)$。
- 右邊只有 $y_n$ 和 $y_{n+1}$ ⇒ 單步；含 $y_{n+1}$ ⇒ 隱性。
- 結論：**二階、隱性、單步**。（講義拼成「Crank-Nilcoson」，應為 Crank-Nicolson。）

### 6.3 Leap-frog（中點長方形法）

[▶ 37:43](https://youtu.be/XF5fbYyml2M?t=2263)（講義 p. 7）長方形（中點）法也是二階。它要兩個小區間一組、寬度相同：$t_{n+1}-t_n=t_n-t_{n-1}=dt$。以中間點 $f_n$ 為高、寬 $2dt$，從 $t_{n-1}$ 積到 $t_{n+1}$：

$$
y_{n+1}\approx y_{n-1}+2dt\,f\left(t_n,y_n\right).
$$

- 右邊沒有 $y_{n+1}$ ⇒ **顯性**；要用 $y_{n-1}$ 和 $y_n$ ⇒ **兩步**；累積誤差 $O\left(T\cdot dt^2\right)$。
- 名稱由來（[▶ 38:43](https://youtu.be/XF5fbYyml2M?t=2323)）：從 $y_{n-1}$ 跳過一步到 $y_{n+1}$——$y_0\to y_2$、$y_1\to y_3$、$y_2\to y_4$，像青蛙跳。
- 數值微分角度（[▶ 43:22](https://youtu.be/XF5fbYyml2M?t=2602)）：$y'\left(t_n\right)=f\left(t_n,y_n\right)\approx\left(y_{n+1}-y_{n-1}\right)/\left(2dt\right)$，就是 **central difference**。

### 6.4 多步法的起步問題；準確性、效率、穩定性

**起步問題**（[▶ 39:13](https://youtu.be/XF5fbYyml2M?t=2353)）：多步法比單步法多一個麻煩。一開始手上只有 $y_0$，沒辦法用 leap-frog 跳出 $y_1$。所以前幾步要**另外用單步法**求：leap-frog 先用單步法求 $y_1$，之後才能 $y_0,y_1\to y_2$……三步法則要先用別的方法（例如 Crank-Nicolson）求 $y_1,y_2$。

【口頭】[▶ 40:47](https://youtu.be/XF5fbYyml2M?t=2447) 學生會想：那何不一路用單步法就好？因為到目前只談了**準確性**，數值方法還要考慮：

1. **計算效率**：很準但每步要算很多，未必喜歡。
2. **穩定性**（更嚴重）：方法對 rounding error 控制得好不好。控制不好，rounding error 很快就爆掉，再準、再有效率都沒用。
   - 回想第 01 集的例子：一模一樣的差分公式，兩種寫法的程式，一個算出可接受的答案，一個發散，因為 rounding error 倍數成長。
   - 時間積分是有誤差的 $y$ 一直代入算下一個，誤差不斷累積，方法設計不好時累積速度非常驚人。

同時考慮準確性、效率、穩定性時，常常要**搭配不只一種方法**，而不是一個方法算到底。效率和穩定性後面陸續介紹。

---

## 7. Runge-Kutta methods

### 7.1 二階 RK 的想法

[▶ 43:55](https://youtu.be/XF5fbYyml2M?t=2635)（講義 p. 7）非常 popular 的方法，**顯性、單步**，有二、三、四、五階……推導流程都雷同，以二階為例。

$$
k_1\equiv dt\cdot f\left(t_n,y_n\right),\qquad
k_2\equiv dt\cdot f\left(t_n+\beta dt,\ y_n+\alpha k_1\right),\qquad
y_{n+1}\approx y_n+\gamma_1k_1+\gamma_2k_2 .
$$

【口頭】[▶ 44:28](https://youtu.be/XF5fbYyml2M?t=2668) $k_1$、$k_2$ 都是在估算 $\left[t_n,t_{n+1}\right]$ 間 $f$ 曲線下的面積：

- $k_1$：以左端點為高的長方形，就是 forward Euler，一階，不夠準。
- $k_2$：在中間某個時間 $t_n+\beta dt$（可預期 $0\le\beta\le1$），$y$ 也用 $\alpha k_1$ 修正 $y_n$，以那裡的 $f$ 為高算另一個長方形面積。
- 兩個都可能不夠準，再用類似 **Richardson 外插**（第 05 集）的想法做線性組合，希望得到更準的修正量。

共 4 個自由度 $\alpha,\beta,\gamma_1,\gamma_2$，要選得讓 $y_{n+1}$ 有二階準確性：累積誤差 $O\left(T\cdot dt^2\right)$，也就是**每步誤差要到 $O\left(dt^3\right)$**。

### 7.2 推導：兩個 Taylor 展開逐項比對

**數值公式的展開**（[▶ 47:37](https://youtu.be/XF5fbYyml2M?t=2857)，講義 pp. 7–8）。$dt$ 很小，$k_1=dt\,f_n$ 也是 $O\left(dt\right)$。把 $k_2$ 對 $\left(t_n,y_n\right)$ 做**雙變數** Taylor 展開：

$$
k_2=dt\left(f_n+\left(\beta dt\right)\frac{\partial f_n}{\partial t}+\left(\alpha k_1\right)\frac{\partial f_n}{\partial y}+O\left(dt^2\right)\right)
=dt\left(f_n+\left(\beta dt\right)\frac{\partial f_n}{\partial t}+\left(\alpha dt\,f_n\right)\frac{\partial f_n}{\partial y}+O\left(dt^2\right)\right),
$$

其中（講義 P.S.，推三階時才用得到）

$$
O\left(dt^2\right)=\frac12\left(\beta dt\right)^2\frac{\partial^2f_n}{\partial t^2}+\left(\beta dt\right)\left(\alpha k_1\right)\frac{\partial^2f_n}{\partial t\partial y}+\frac12\left(\alpha k_1\right)^2\frac{\partial^2f_n}{\partial y^2}+O\left(dt^3\right).
$$

代入（[▶ 49:43](https://youtu.be/XF5fbYyml2M?t=2983)）：

$$
\text{RHS}=y_n+\left(\gamma_1+\gamma_2\right)dt\,f_n+\left(\beta\gamma_2\right)dt^2\frac{\partial f_n}{\partial t}+\left(\alpha\gamma_2\right)dt^2f_n\frac{\partial f_n}{\partial y}+O\left(dt^3\right).
$$

**真解的展開**（[▶ 51:18](https://youtu.be/XF5fbYyml2M?t=3078)）：$y$ 對 $t_n$ 做（單變數）Taylor 展開，二次微分用 4.2 節的常微：

$$
y_{n+1}=y_n+dt\,f_n+\frac12dt^2\frac{df_n}{dt}+O\left(dt^3\right)
=y_n+dt\,f_n+\frac12dt^2\left(\frac{\partial f_n}{\partial t}+f_n\frac{\partial f_n}{\partial y}\right)+O\left(dt^3\right).
$$

**比對**（[▶ 53:28](https://youtu.be/XF5fbYyml2M?t=3208)）：數值公式要拿來近似 $y_{n+1}$，兩個展開就要接近；$dt$ 很小，低階項比較重要，所以低階項要**一一 match**：

| 項 | 數值公式 | 真解 | 條件 |
|---|---|---|---|
| $dt\,f_n$ | $\gamma_1+\gamma_2$ | $1$ | $\gamma_1+\gamma_2=1$ |
| $dt^2\,\partial f_n/\partial t$ | $\beta\gamma_2$ | $1/2$ | $\beta\gamma_2=1/2$ |
| $dt^2\,f_n\,\partial f_n/\partial y$ | $\alpha\gamma_2$ | $1/2$ | $\alpha\gamma_2=1/2$ |

$$
\boxed{\ \gamma_1+\gamma_2=1,\qquad\alpha\gamma_2=\beta\gamma_2=\frac12\ }
$$

滿足時兩個展開從 $dt^3$ 才開始不同：每步誤差 $O\left(dt^3\right)$，累積 $O\left(T\cdot dt^2\right)$，**二階**。

**用法**（[▶ 55:34](https://youtu.be/XF5fbYyml2M?t=3334)）：4 個參數、3 個限制，所以**有無窮多種二階 RK**。先選好參數，每步算 $k_1$（代 $t_n,y_n$），再算 $k_2$（代 $t_n+\beta dt$、$y_n+\alpha k_1$），組合出 $y_{n+1}$，重複。

**每步誤差**（[▶ 57:38](https://youtu.be/XF5fbYyml2M?t=3458)，講義 p. 8）：

$$
\text{truncation error}\sim dt^3\left\{\frac14\left(\frac23-\alpha\right)\left(\frac{\partial}{\partial t}+f\frac{\partial}{\partial y}\right)^2f+\frac16\frac{\partial f}{\partial y}\left(\frac{\partial}{\partial t}+f\frac{\partial}{\partial y}\right)f\right\}.
$$

有人建議用多出來的自由度選 $\alpha=2/3$，讓第一項變 0。【口頭】這樣不一定真的比較準：兩項相加，絕對值大小要看正負號；只是不知道實際值時，「能少一項是一項」。

### 7.3 三個常見的二階 RK

[▶ 58:38](https://youtu.be/XF5fbYyml2M?t=3518)（講義 p. 9）$y_{n+1}\approx y_n+\gamma_1\,dt\,f\left(t_n,y_n\right)+\gamma_2\,dt\,f\left(t_n+\beta dt,\ y_n+\alpha k_1\right)$：

1. **Midpoint method**：$\gamma_1=0$、$\gamma_2=1$、$\alpha=\beta=1/2$。
$$
y_{n+1}=y_n+dt\,f\left(t_n+\frac{dt}{2},\ y_n+\frac{dt}{2}f_n\right).
$$
【口頭】像長方形（中點）積分法：以 $t_{n+1/2}$ 的 $f$ 為高。但第二個變數應該代 $y_{n+1/2}$，這個不知道，就用 $y_n+\frac{dt}{2}f_n$ 近似。

2. **$\gamma_1=\gamma_2=1/2$、$\alpha=\beta=1$**（[▶ 59:40](https://youtu.be/XF5fbYyml2M?t=3580)）：
$$
y_{n+1}=y_n+\frac{dt}{2}f_n+\frac{dt}{2}f\left(t_n+dt,\ y_n+dt\,f_n\right).
$$
課堂稱 **modified Euler method**；講義 p. 9 寫 **midpoint Euler method**（兩邊名稱不同，照錄）。
【口頭】像梯形法：本來下底要代 $y_{n+1}$，那就是隱性的 Crank-Nicolson；改用 forward Euler 先估 $y_{n+1}\approx y_n+dt\,f_n$ 再代進梯形公式，就變成**顯性**、仍是二階。是 forward Euler 加梯形法觀念的組合。

3. **Heun's method**：$\gamma_1=1/4$、$\gamma_2=3/4$、$\alpha=\beta=2/3$（就是上面「選 $\alpha=2/3$」那個）。
$$
y_{n+1}=y_n+\frac{dt}{4}f_n+\frac{3dt}{4}f\left(t_n+\frac{2dt}{3},\ y_n+\frac{2dt}{3}f_n\right).
$$

**RK 的優缺點**（[▶ 1:01:15](https://youtu.be/XF5fbYyml2M?t=3675)）：單步、顯性、用起來方便，想要幾階都能推。缺點是**計算量變大**：前面很多方法每步只算一次 $f$，二階 RK 要算 $k_1,k_2$ 兩次，計算量加倍；三階要三次。想要準確又方便的單步顯性法，代價就是計算量。

### 7.4 三階與四階 RK

**三階 RK**（[▶ 1:02:50](https://youtu.be/XF5fbYyml2M?t=3770)，講義 p. 9）：

$$
\begin{aligned}
k_1&=dt\cdot f\left(t_n,y_n\right),\\
k_2&=dt\cdot f\left(t_n+\beta_1dt,\ y_n+\alpha_1k_1\right),\\
k_3&=dt\cdot f\left(t_n+\beta_2dt,\ y_n+\alpha_2k_1+\alpha_3k_2\right),\\
y_{n+1}&\approx y_n+\gamma_1k_1+\gamma_2k_2+\gamma_3k_3 .
\end{aligned}
$$

想法：先用低階方法估 $y$ 的近似值，再加以修正。共 **8 個參數**；和真解的 Taylor 展開比對，要每步誤差到 $O\left(dt^4\right)$ 需 **6 個限制條件**。累積 $O\left(T\cdot dt^3\right)$。8 個自由度 6 個限制，三階 RK 也有很多種。

**四階 RK**（[▶ 1:04:57](https://youtu.be/XF5fbYyml2M?t=3897)，講義 p. 10）：介紹**最常用**的一個。

$$
\begin{aligned}
k_1&=dt\cdot f\left(t_n,y_n\right),\\
k_2&=dt\cdot f\left(t_n+\frac{dt}{2},\ y_n+\frac{k_1}{2}\right),\\
k_3&=dt\cdot f\left(t_n+\frac{dt}{2},\ y_n+\frac{k_2}{2}\right),\\
k_4&=dt\cdot f\left(t_n+dt,\ y_n+k_3\right),\\
y_{n+1}&\approx y_n+\frac16\left(k_1+2k_2+2k_3+k_4\right)+O\left(dt^5\right).
\end{aligned}
$$

- $k_1$ 修正 $y_n$ 得中間時間點的近似值 → $k_2$；$k_2$ 再修正 $y_n$ 得中間點的近似值 → $k_3$；$k_3$ 修正 $y_n$ 得 $t_{n+1}$ 的近似值 → $k_4$。
- 每步誤差 $O\left(dt^5\right)$，累積 $O\left(T\cdot dt^4\right)$：**四階、單步、顯性**。
- 每步要算 4 次 $f$，計算量超多。「有得必有失」。

---

## 8. Adams-Bashforth methods

[▶ 1:06:30](https://youtu.be/XF5fbYyml2M?t=3990)（講義 p. 10）簡稱 **AB 方法**，**多步、顯性**。$m$ 階的 AB 用前面 $m$ 個點（$y_n,\dots,y_{n-m+1}$）。令 $f_j\equiv f\left(t_j,y_j\right)$，用這 $m$ 個 $f$ 的線性組合當高度、乘寬度 $dt$ 估面積：

$$
y_{n+1}\approx y_n+dt\sum_{j=0}^{m-1}b_jf_{n-j}+O\left(dt^{m+1}\right)
=y_n+dt\left(b_0f_n+b_1f_{n-1}+\cdots+b_{m-1}f_{n-m+1}\right)+O\left(dt^{m+1}\right).
$$

每步誤差 $O\left(dt^{m+1}\right)$，累積 $O\left(dt^m\right)$，$m$ 階。

**決定係數**：和 RK 一樣，把右邊做 Taylor 展開，與 $y_{n+1}$ 真正的展開逐項比對到 $dt^m$。【口頭】這裡比較容易，因為只要做**單變數**（對 $t$ 的常微）展開。

**例：三階 AB**（[▶ 1:09:04](https://youtu.be/XF5fbYyml2M?t=4144)，講義 p. 11）$y_{n+1}\approx y_n+dt\left(b_0f_n+b_1f_{n-1}+b_2f_{n-2}\right)$。

把 $f$ 看成 $t$ 的單變數函數（$y$ 是 $t$ 的函數已考慮進去），$'$ 是對時間的常微。$f_n$ 照抄；$f_{n-1}$ 偏移 $-dt$、$f_{n-2}$ 偏移 $-2dt$：

$$
\begin{aligned}
f_{n-1}&=f_n-dt\,f_n'+\frac12dt^2f_n''-\frac16dt^3f_n'''+O\left(dt^4\right),\\
f_{n-2}&=f_n-2dt\,f_n'+2dt^2f_n''-\frac43dt^3f_n'''+O\left(dt^4\right).
\end{aligned}
$$

整理（[▶ 1:11:08](https://youtu.be/XF5fbYyml2M?t=4268)）：

$$
\text{RHS}=y_n+\left(b_0+b_1+b_2\right)dt\,f_n+\left(-b_1-2b_2\right)dt^2f_n'+\frac{b_1+4b_2}{2}dt^3f_n''+O\left(dt^4\right).
$$

（$dt^3f'''$ 那項乘外面的 $dt$ 變 $dt^4$，併入誤差。）真解：

$$
y_{n+1}=y_n+dt\,f_n+\frac12dt^2f_n'+\frac16dt^3f_n''+O\left(dt^4\right).
$$

比對：

$$
\begin{cases}
b_0+b_1+b_2=1\\
-b_1-2b_2=\dfrac12\\
b_1+4b_2=\dfrac13
\end{cases}
\quad\Longrightarrow\quad
b_0=\frac{23}{12},\quad b_1=-\frac{16}{12},\quad b_2=\frac{5}{12}.
$$

> 以下**不是逐字稿內容**，是依上面三式手算的驗算：第二式得 $b_1=-\frac12-2b_2$，代入第三式 $-\frac12+2b_2=\frac13$，$b_2=\frac{5}{12}$；$b_1=-\frac12-\frac{10}{12}=-\frac{16}{12}$；$b_0=1+\frac{16}{12}-\frac{5}{12}=\frac{23}{12}$。

$$
\boxed{\ y_{n+1}\approx y_n+\frac{dt}{12}\left(23f_n-16f_{n-1}+5f_{n-2}\right)\ }
$$

**Adams-Bashforth three-step method**，累積誤差 $O\left(T\cdot dt^3\right)$。其他階依此類推。

---

## 9. Adams-Moulton methods

[▶ 1:13:44](https://youtu.be/XF5fbYyml2M?t=4424)（講義 p. 12）簡稱 **AM 方法**，和 AB 很像但是**隱性**：多用了 $f_{n+1}$，係數記為 $b_{-1}$：

$$
y_{n+1}\approx y_n+dt\sum_{j=-1}^{m-1}b_jf_{n-j}+O\left(dt^{m+2}\right)
=y_n+dt\left(b_{-1}f_{n+1}+b_0f_n+b_1f_{n-1}+\cdots+b_{m-1}f_{n-m+1}\right)+O\left(dt^{m+2}\right).
$$

多了自由度 $b_{-1}$ ⇒ 可多滿足一道限制 ⇒ 用同樣 $m$ 步，準確性**高一階**（order $m+1$）。反過來，同樣要三階，AM 可以**少用一個前面的點**。

**例：三階 AM**（[▶ 1:15:17](https://youtu.be/XF5fbYyml2M?t=4517)，講義 pp. 12–13）只用 $n$、$n-1$，加上 $n+1$：$y_{n+1}\approx y_n+dt\left(b_{-1}f_{n+1}+b_0f_n+b_1f_{n-1}\right)$。

$$
\begin{aligned}
f_{n+1}&=f_n+dt\,f_n'+\frac12dt^2f_n''+\frac16dt^3f_n'''+O\left(dt^4\right),\\
f_{n-1}&=f_n-dt\,f_n'+\frac12dt^2f_n''-\frac16dt^3f_n'''+O\left(dt^4\right),
\end{aligned}
$$
$$
\text{RHS}=y_n+\left(b_{-1}+b_0+b_1\right)dt\,f_n+\left(b_{-1}-b_1\right)dt^2f_n'+\frac{b_{-1}+b_1}{2}dt^3f_n''+O\left(dt^4\right).
$$

和真解比對（[▶ 1:17:22](https://youtu.be/XF5fbYyml2M?t=4642)）：

$$
\begin{cases}
b_{-1}+b_0+b_1=1\\
b_{-1}-b_1=\dfrac12\\
b_{-1}+b_1=\dfrac13
\end{cases}
\quad\Longrightarrow\quad
b_{-1}=\frac{5}{12},\quad b_0=\frac{8}{12},\quad b_1=-\frac{1}{12}.
$$

$$
\boxed{\ y_{n+1}\approx y_n+\frac{dt}{12}\left(5f_{n+1}+8f_n-f_{n-1}\right)\ }
$$

**Adams-Moulton two-step method**：右邊 $f_{n+1}=f\left(t_{n+1},y_{n+1}\right)$ 含未知數 ⇒ 隱性；**兩步**但**三階**；累積誤差 $O\left(T\cdot dt^3\right)$。

---

## 10. 穩定性與 Predictor-Corrector

**顯性 vs 隱性的穩定性**（[▶ 1:18:52](https://youtu.be/XF5fbYyml2M?t=4732)）【口頭】：

- 隱性方法一般對 rounding error 控制得比較好，比較不會爆掉。
- 顯性方法很方便，公式算一算就有答案，但穩定性較差，容易爆掉。

所以把 truncation error 和 rounding error 都考慮進來，不一定顯性好用、也不一定隱性好用。

**Predictor-corrector method**（[▶ 1:19:56](https://youtu.be/XF5fbYyml2M?t=4796)，講義 p. 13）：想保有顯性的方便，又想要隱性的穩定，分兩步：

1. **PREDICTOR**：用顯性方法（例如 $m$ 步 AB）先估 $y_{n+1}^*$：
$$
y_{n+1}^*=y_n+dt\sum_{j=0}^{m-1}b_jf_{n-j}+O\left(dt^{m+1}\right).
$$
不能直接拿它做下一次迭代（顯性不穩定，迭代到最後 rounding error 可能大到無法接受）。
2. **CORRECTOR**：用隱性方法（例如 $m$ 步 AM）的公式修正，把右邊未知數的位置代入預測值：
$$
y_{n+1}=y_n+dt\left(b_{-1}f_{n+1}^*+\sum_{j=0}^{m-1}b_jf_{n-j}\right)+O\left(dt^{m+2}\right),\qquad f_{n+1}^*=f\left(t_{n+1},y_{n+1}^*\right).
$$
隱性公式代入的全是已知值，就變成顯性計算。這個 $y_{n+1}$ 才是這一步的結果。

- 講義：累積誤差 $O\left(T\cdot dt^{m+1}\right)$。
- **優點**：從頭到尾都是顯性；用隱性公式校正過，可期待穩定性改善。
- **缺點**（[▶ 1:22:29](https://youtu.be/XF5fbYyml2M?t=4949)）：顯性、隱性公式各算一次，計算量一定比單用顯性多。和單用隱性比：隱性在 $f$ 高度非線性時要用求根法，計算量取決於 $f$ 多複雜、求根收斂多快；收斂不夠快時隱性很花計算，predictor-corrector 可能還少一點。
- 【口頭】這裡用 AB、AM 只是舉例，不是只能用這兩種。

---

## 11. 一般的多步法

[▶ 1:23:01](https://youtu.be/XF5fbYyml2M?t=4981)（講義 p. 14）總結：已有 $y_0,\dots,y_n$（也就有 $f_0,\dots,f_n$），用它們的適當線性組合近似 $y_{n+1}$。最一般的公式（[▶ 1:25:08](https://youtu.be/XF5fbYyml2M?t=5108)）：

$$
y_{n+1}\approx a_0y_n+a_1y_{n-1}+\cdots+a_{m-1}y_{n-m+1}+dt\left(b_{-1}f_{n+1}+b_0f_n+b_1f_{n-1}+\cdots+b_{m-1}f_{n-m+1}\right),
$$

希望等於（expected）

$$
y_n+dt\,f_n+\frac12dt^2f_n'+\frac16dt^3f_n''+\cdots .
$$

> 註：講義 p. 14 兩張投影片的 expected 式寫成 $y_n+dt\,f_n'+\frac12dt^2f_n''+\frac16dt^3f_n'''+\cdots$（已轉圖確認）。依本集記號 $f'=df/dt=y''$，應為 $y_n+dt\,f_n+\frac12dt^2f_n'+\cdots$（與 pp. 11、12 的真解展開一致），講義各項多了一撇。

- $b_{-1}=0$：explicit；$b_{-1}\ne0$：implicit。
- AB／AM：$a_0=1$、其他 $a_j=0$（$j\ge1$）。
- 係數求法：右邊每個 $y$、$f$ 都對 $t_n$ 做 Taylor 展開，和 $y_{n+1}$ 真正的展開比對，低階項盡量 match，誤差從高階項開始。

**自由度與最高準確性**（[▶ 1:26:41](https://youtu.be/XF5fbYyml2M?t=5201)）：

| | 自由度 | 可 match 到 | 每步誤差 | 最高階數 |
|---|---|---|---|---|
| Explicit | $m$ 個 $a$ ＋ $m$ 個 $b$ ＝ $2m$ | $dt^{2m-1}$ | $dt^{2m}$ | $2m-1$ |
| Implicit | $2m+1$（多 $b_{-1}$） | $dt^{2m}$ | $dt^{2m+1}$ | $2m$ |

（$2m$ 個自由度滿足 $2m$ 個條件：$dt^0,dt^1,\dots,dt^{2m-1}$ 項。）

---

## 12. 聯立 ODE

[▶ 1:27:43](https://youtu.be/XF5fbYyml2M?t=5263)（講義 p. 15）【口頭】不管是一道還是多道、一階還是高階，對數值方法而言問題都一樣，處理方法也一樣。

$N$ 道聯立、$N$ 個未知函數 $u_1,\dots,u_N$：

$$
\frac{du_i}{dt}=f_i\left(t,u_1,u_2,\dots,u_N\right),\quad i=1,\dots,N;\qquad u_i\left(0\right)=\alpha_i .
$$

**寫成向量**（[▶ 1:28:46](https://youtu.be/XF5fbYyml2M?t=5326)）：令 $U\equiv\left(u_1,\dots,u_N\right)^T$、$F\equiv\left(f_1,\dots,f_N\right)^T$：

$$
\frac{dU}{dt}=F\left(t,U\right),\qquad U\left(0\right)=\left(\alpha_1,\alpha_2,\dots,\alpha_N\right)^T .
$$

看起來就像一道（向量的）一階 ODE。前面所有方法都能套用：把 $y$ 換成 $U$、$f$ 換成 $F$。

**例：三階 AM**（[▶ 1:30:52](https://youtu.be/XF5fbYyml2M?t=5452)，講義 pp. 15–16）：

$$
U^{n+1}\approx U^n+\frac{dt}{12}\left(5F^{n+1}+8F^n-F^{n-1}\right),
$$

其中 $F^n$ 的第 $i$ 個分量是 $f_i\left(t_n,u_1^n,u_2^n,\dots,u_N^n\right)$：$t$ 代 $t_n$，所有 $u$ 代 $t_n$ 時的值。

【口頭】[▶ 1:33:00](https://youtu.be/XF5fbYyml2M?t=5580) 這是隱性方法，$F^{n+1}$ 裡 $u_1,\dots,u_N$ 在新時間點的值都不知道，而且 couple 在一起：等於要**聯立求根** $N$ 道方程式；$F$ 非線性就是 $N$ 道非線性聯立方程式，比較麻煩。選**顯性**方法就沒有這個麻煩。

---

## 13. 高階 ODE：降階技巧

[▶ 1:34:33](https://youtu.be/XF5fbYyml2M?t=5673)（講義 p. 16）一道 $m$ 階 ODE，把最高階微分寫在左邊，其他移到右邊（右邊可線性或非線性）：

$$
\frac{d^my}{dt^m}=f\left(t,y,\frac{dy}{dt},\frac{d^2y}{dt^2},\dots,\frac{d^{m-1}y}{dt^{m-1}}\right),
$$

初始值問題要搭配 $m$ 個初始條件：

$$
y\left(0\right)=\alpha_1,\quad\frac{dy}{dt}\left(0\right)=\alpha_2,\quad\frac{d^2y}{dt^2}\left(0\right)=\alpha_3,\quad\dots,\quad\frac{d^{m-1}y}{dt^{m-1}}\left(0\right)=\alpha_m .
$$

**降階**（[▶ 1:36:05](https://youtu.be/XF5fbYyml2M?t=5765)）：定義

$$
u_1\left(t\right)\equiv y\left(t\right),\quad
u_2\left(t\right)\equiv\frac{du_1}{dt}=\frac{dy}{dt},\quad
u_3\left(t\right)\equiv\frac{du_2}{dt}=\frac{d^2y}{dt^2},\quad\dots,\quad
u_m\left(t\right)\equiv\frac{du_{m-1}}{dt}=\frac{d^{m-1}y}{dt^{m-1}} .
$$

則（前 $m-1$ 道來自定義，最後一道 $u_m'=y^{\left(m\right)}=f$）：

$$
\frac{du_1}{dt}=u_2,\quad\frac{du_2}{dt}=u_3,\quad\dots,\quad\frac{du_{m-1}}{dt}=u_m,\quad\frac{du_m}{dt}=f\left(t,u_1,u_2,\dots,u_m\right),
$$
$$
u_1\left(0\right)=\alpha_1,\quad u_2\left(0\right)=\alpha_2,\quad\dots,\quad u_m\left(0\right)=\alpha_m .
$$

一道 $m$ 階 ODE 變成 $m$ 道一階 ODE 的聯立方程組，就是第 12 節的特例（[▶ 1:39:12](https://youtu.be/XF5fbYyml2M?t=5952)）：$f_1=u_2,\ f_2=u_3,\dots,f_{m-1}=u_m,\ f_m=f$。解法直接套用。

---

## 14. 一頁速查表

### 基本觀念

| 項目 | 內容 | 關鍵一步 |
|---|---|---|
| 問題 | $y'=f\left(t,y\right)$，$y\left(a\right)=y_a$；已知 $y_0..y_n$ 求 $y_{n+1}$ | — |
| Well-posed 充分條件 | Lipschitz $\lvert f\left(t,y_2\right)-f\left(t,y_1\right)\rvert \le L\lvert y_2-y_1\rvert $，或 $\lvert \partial f/\partial y\rvert \le L$ | 只是充分條件 |
| 顯性／隱性 | 右邊有沒有 $y_{n+1}$；隱性要求根 | — |
| 單步／多步 | 用了幾個先前的 $y$ | 多步法前幾步要用別的方法起步 |
| 常微運算子 | $\dfrac{d}{dt}=\dfrac{\partial}{\partial t}+f\dfrac{\partial}{\partial y}$ | $dy/dt=f$ |
| 誤差累積 | 每步 $O\left(dt^{k+1}\right)$ ⇒ 累積 $O\left(T\cdot dt^k\right)$，$k$ 階 | 共 $T/dt$ 步；積分越久越不準 |

### 方法總表

| 方法 | 公式 | 類型 | 累積誤差 |
|---|---|---|---|
| Forward Euler | $y_{n+1}=y_n+dt\,f\left(t_n,y_n\right)$ | 顯、單 | $O\left(T\,dt\right)$ |
| Backward Euler | $y_{n+1}=y_n+dt\,f\left(t_{n+1},y_{n+1}\right)$ | 隱、單 | $O\left(T\,dt\right)$ |
| Crank-Nicolson | $y_{n+1}=y_n+\frac{dt}{2}\left(f_n+f_{n+1}\right)$ | 隱、單 | $O\left(T\,dt^2\right)$ |
| Leap-frog | $y_{n+1}=y_{n-1}+2dt\,f_n$ | 顯、兩步 | $O\left(T\,dt^2\right)$ |
| RK2 | $k_1=dt\,f\left(t_n,y_n\right)$，$k_2=dt\,f\left(t_n+\beta dt,y_n+\alpha k_1\right)$，$y_{n+1}=y_n+\gamma_1k_1+\gamma_2k_2$；$\gamma_1+\gamma_2=1$，$\alpha\gamma_2=\beta\gamma_2=\frac12$ | 顯、單 | $O\left(T\,dt^2\right)$ |
| RK4 | $y_{n+1}=y_n+\frac16\left(k_1+2k_2+2k_3+k_4\right)$ | 顯、單 | $O\left(T\,dt^4\right)$ |
| AB3 | $y_{n+1}=y_n+\frac{dt}{12}\left(23f_n-16f_{n-1}+5f_{n-2}\right)$ | 顯、三步 | $O\left(T\,dt^3\right)$ |
| AM3 | $y_{n+1}=y_n+\frac{dt}{12}\left(5f_{n+1}+8f_n-f_{n-1}\right)$ | 隱、兩步 | $O\left(T\,dt^3\right)$ |
| Predictor-corrector | AB 預測 $y^*_{n+1}$，代進 AM 的 $f_{n+1}$ | 顯 | $O\left(T\,dt^{m+1}\right)$ |

- 二階 RK 三例：midpoint（$\gamma_1=0,\gamma_2=1,\alpha=\beta=\frac12$）、modified／midpoint Euler（$\gamma_1=\gamma_2=\frac12,\alpha=\beta=1$）、Heun（$\gamma_1=\frac14,\gamma_2=\frac34,\alpha=\beta=\frac23$）。
- 推導 RK、AB、AM 都是同一招：數值公式的 Taylor 展開 vs 真解 $y_{n+1}=y_n+dt\,f_n+\frac12dt^2f_n'+\frac16dt^3f_n''+\cdots$，低階項逐項 match。
- 一般多步法最高階數：顯性 $2m-1$、隱性 $2m$（自由度 $2m$、$2m+1$）。
- 聯立：$y\to U$、$f\to F$；高階：$u_1=y,\ u_{i+1}=u_i'$ 降階成聯立一階。

---

## 15. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 穩定性（「效率與穩定性後面陸續介紹」） | [第 07 集](07-ordinary-differential-equation-2.md) §1–§9 穩定性分析（測試題 $y'=\lambda y$、$\lambda dt$ 平面） |
| 初始值問題 → 其他條件的 ODE | [第 07 集](07-ordinary-differential-equation-2.md) §10–§12 邊界值問題（shooting method、有限差分法） |
| 時間積分法、顯性／隱性 | [第 08 集](08-partial-differential-equation-1.md) §6.2、[第 09 集](09-partial-differential-equation-2.md) §2.2 PDE 半離散後套用各時間推進法的穩定區域 |
| 隱性法要求根、聯立隱性要聯立求根 | 承接第 02 集求根法、第 04 集解聯立方程式 |
| Forward／backward／central difference、梯形與中點長方形積分、Richardson 外插 | 承接第 05 集 |

---

## 附：本集一句話總結

> **解 ODE 初始值問題就是在時間軸上一步步由已知的 $y_0..y_n$ 推出 $y_{n+1}$：用數值微分或數值積分的眼光可以得到 Euler、Crank-Nicolson、leap-frog，用「數值公式與真解的 Taylor 展開逐項比對」可以推出 Runge-Kutta、Adams-Bashforth、Adams-Moulton 的係數；每步誤差 $O\left(dt^{k+1}\right)$ 會累積成 $O\left(T\cdot dt^k\right)$，而選方法時除了準確性還要顧效率與穩定性，聯立與高階 ODE 則化成向量一階 ODE 用同樣的方法解。**

---

## ⚠️ 待確認清單

（目前沒有待確認項目。）

---

*筆記依據黃美嬌教授「數值分析」（臺大開放式課程 110S101）CH7 Ordinary Differential Equation (I) 錄影逐字稿（whisper large-v3-turbo，1:40:18）與講義 `6_講義_CH7 Ordinary Differential Equation (I).pdf` 整理。*
