---
course: 高等微積分（臺大數學系，101 學年度）
episode: 38
lecture: 單元 38
date: 待補
video: https://youtu.be/zsw1RD9xd8c
notes: 講義 `38_講義_再談導數(1).pdf`（第十章 再談導數及相關問題）§10.1 單變數函數的導數（定理 10-1、例 1、例 2、定理 10-2）、§10.2 Fundamental Lemma of Differentiation、§10.3 Chain Rule（定理 10-3）、§10.4 A–D 偏導數、方向導數、梯度、二變數 Chain Rule（定理 10-4）pp. 1–8
---

# 第 38 集 · 單元 38：再談導數、Chain Rule、方向導數 [▶ 影片](https://youtu.be/zsw1RD9xd8c)

← 上一集：[37](37-optics-and-extremum-problems.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[39](39-gradient-and-its-meaning.md) →

> **課程**：高等微積分（Advanced Calculus），臺大數學系，NTU OCW 101 學年度 — 第 38 集（第十章第一講）
> **講者**：陳金次教授
> **來源**：YouTube 錄影逐字稿（1:38:29，whisper large-v3-turbo；開頭約 2 分半無講課內容）＋ 講義 `38_講義_再談導數(1).pdf` pp. 1–8
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【課堂討論】` 講者問、學生答
> - `【講義補充】` 講義有、課堂沒講
> - `⚠️ 逐字稿缺字` 字幕聽錯；寫出原字幕和修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：「導數」聽成「導術／老數」，「均值定理」聽成「君子定義／均質定理」，「中間值定理」聽成「中均值定理」，「割線」聽成「割線」照用，「斜率」聽成「學歷／寫率」，「chain rule（連鎖律）」聽成「潛入／遷入」，「Fundamental Lemma of Differentiation」聽成「Fondamental Name／Fundamental of Durantia／例碼」，「differential（微分）」聽成「Durential」，「偏導數」聽成「拼導數」，「方向導數」聽成「風向導處」，「gradient（梯度）」照用，「初微」聽成「粗圍／出為／促維」，「高微」聽成「高維」，「極座標」聽成「脊坐標」，「習題」聽成「C題」，「微分方程」聽成「微音方針」，「黏起來」等口語照用。以下一律用正確的字。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 可導 ⇒ 連續；端點的導數](#1-可導--連續端點的導數)
- [2. 導數存在不一定連續](#2-導數存在不一定連續)
- [3. 導函數的中間值定理](#3-導函數的中間值定理)
- [4. Chain Rule：初微證明的瑕疵](#4-chain-rule初微證明的瑕疵)
- [5. Fundamental Lemma of Differentiation 與 Chain Rule](#5-fundamental-lemma-of-differentiation-與-chain-rule)
- [6. 微分 $df$ 與位差 $\Delta f$](#6-微分-df-與位差-delta-f)
- [7. 偏導數與方向導數](#7-偏導數與方向導數)
- [8. 方向導數都存在也不一定連續](#8-方向導數都存在也不一定連續)
- [9. 二變數 Chain Rule](#9-二變數-chain-rule)
- [10. 梯度的意義（預告）](#10-梯度的意義預告)
- [11. 一頁速查表](#11-一頁速查表)
- [12. 與後續集數的連結](#12-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 講義 |
|---|---|---|
| 可導 ⇒ 連續 | [▶ 02:30](https://youtu.be/zsw1RD9xd8c?t=150) | 定理 10-1 |
| $x^2\sin\frac1x$ | [▶ 07:01](https://youtu.be/zsw1RD9xd8c?t=421) | 例 1 |
| 導函數中間值定理 | [▶ 11:41](https://youtu.be/zsw1RD9xd8c?t=701) | 例 2、定理 10-2 |
| Chain Rule | [▶ 36:06](https://youtu.be/zsw1RD9xd8c?t=2166) | §10.2–10.3 |
| 微分 | [▶ 51:30](https://youtu.be/zsw1RD9xd8c?t=3090) | 定義 10-1 |
| 偏導數、方向導數 | [▶ 58:01](https://youtu.be/zsw1RD9xd8c?t=3481) | §10.4 A、B |
| 反例 | [▶ 1:08:23](https://youtu.be/zsw1RD9xd8c?t=4103) | — |
| 二變數 Chain Rule | [▶ 1:17:50](https://youtu.be/zsw1RD9xd8c?t=4670) | 定理 10-4 |

---

## 1. 可導 ⇒ 連續；端點的導數

[▶ 02:30](https://youtu.be/zsw1RD9xd8c?t=150)

**定理 10-1**：$f$ 在 $x$ 可導 ⇒ $f$ 在 $x$ 連續。

證：$\lim_{\Delta x\to0}\frac{\Delta f}{\Delta x}=f'(x)$ 存在，分母 $\to0$，分子也要 $\to0$：$\lim_{\Delta x\to0}f(x+\Delta x)=f(x)$。 $\square$ [▶ 03:30](https://youtu.be/zsw1RD9xd8c?t=210)

- $f'(x)$ 對所有 $x\in(a,b)$ 存在，稱 $f$ 在 $(a,b)$ 可導。 [▶ 04:44](https://youtu.be/zsw1RD9xd8c?t=284)
- 端點 [▶ 05:16](https://youtu.be/zsw1RD9xd8c?t=316)：$f'(a)=\lim_{x\to a^+}\frac{f(x)-f(a)}{x-a}$，$f'(b)=\lim_{x\to b^-}\frac{f(x)-f(b)}{x-b}$；在 $(a,b)$ 可導且這兩個存在，稱 $f$ 在 $[a,b]$ 可導。

---

## 2. 導數存在不一定連續

[▶ 07:01](https://youtu.be/zsw1RD9xd8c?t=421)

【口頭】以前問學過初微的同學導數有什麼性質，有人說「導數存在，那個導數要連續」——大錯特錯。

**例 1** [▶ 07:33](https://youtu.be/zsw1RD9xd8c?t=453)：
$$
f(x)=\begin{cases}x^2\sin\frac1x,&x\ne0\\0,&x=0\end{cases}
$$
夾在兩條拋物線 $\pm x^2$ 之間震盪；兩拋物線在原點相切、切線水平，所以導數應該存在。

- $x\ne0$：$f'(x)=2x\sin\frac1x-\cos\frac1x$；$2x\sin\frac1x\to0$，$\cos\frac1x$ 在 $\pm1$ 之間擺盪 ⇒ $\lim_{x\to0}f'(x)$ 不存在。 [▶ 09:11](https://youtu.be/zsw1RD9xd8c?t=551)
- $x=0$：$f'(0)=\lim\frac{f(x)-0}{x}=\lim x\sin\frac1x=0$。 [▶ 10:34](https://youtu.be/zsw1RD9xd8c?t=634)

所以 $f'$ 在 0 不連續。

---

## 3. 導函數的中間值定理

[▶ 11:41](https://youtu.be/zsw1RD9xd8c?t=701)

【口頭】連續函數有中間值定理、最大最小值定理、均勻連續定理。$f'$ 不一定連續，可是 $f'$ 有中間值定理。 [▶ 12:13](https://youtu.be/zsw1RD9xd8c?t=733)

**定理 10-2** [▶ 13:50](https://youtu.be/zsw1RD9xd8c?t=830)：$f$ 在 $[a,b]$ 可導，$m$ 介於 $f'(a)$、$f'(b)$ 之間，則 $\exists c\in(a,b)$，$f'(c)=m$。

【課堂討論】[▶ 13:20](https://youtu.be/zsw1RD9xd8c?t=800) 學生提醒老師板書寫錯；老師：「對對對，謝謝。」

**例 2（用來說明證法）** [▶ 15:32](https://youtu.be/zsw1RD9xd8c?t=932)：$f$ 在 $[0,1]$ 可導，$f'(0)=0$，$f'(1)=1$ ⇒ $\exists c\in(0,1)$，$f'(c)=\frac12$。

1. $f'$ 未必連續，連續函數的中間值定理派不上用場。好在有**均值定理**：$g$ 在 $[a,b]$ 連續、$(a,b)$ 可導 ⇒ $\exists c$，$g'(c)=\frac{g(b)-g(a)}{b-a}$。 [▶ 16:51](https://youtu.be/zsw1RD9xd8c?t=1011)
2. 只要找到 $x_1,x_2\in[0,1]$ 使割線斜率 $\frac{f(x_2)-f(x_1)}{x_2-x_1}=\frac12$，均值定理就給出 $c$。把問題推給均值定理。 [▶ 20:10](https://youtu.be/zsw1RD9xd8c?t=1210)
3. **讓割線連續地轉** [▶ 22:53](https://youtu.be/zsw1RD9xd8c?t=1373)：$O=(0,f(0))$，$A=(1,f(1))$。曲線在 $O$ 的切線水平、在 $A$ 的斜率是 1。
   - 固定 $O$，讓 $P$ 從 $O$ 沿曲線跑到 $A$：割線 $OP$ 的斜率從 $0$（$P\to O$ 時是切線斜率）連續變到 $m_{OA}$。 [▶ 25:44](https://youtu.be/zsw1RD9xd8c?t=1544)
   - 然後固定 $A$，讓 $Q$ 從 $O$ 跑到 $A$：割線 $QA$ 的斜率從 $m_{OA}$ 連續變到 $1$。 [▶ 28:02](https://youtu.be/zsw1RD9xd8c?t=1682)
4. 分情形 [▶ 33:10](https://youtu.be/zsw1RD9xd8c?t=1990)：
   - $m_{OA}=\frac12$：OK。
   - $m_{OA}>\frac12$：第一段從 0 連續變到 $m_{OA}$，中間經過 $\frac12$ ⇒ $\exists P$，$m_{OP}=\frac12$。
   - $m_{OA}<\frac12$：第二段從 $m_{OA}$ 連續變到 1 ⇒ $\exists Q$，$m_{QA}=\frac12$。 $\square$ [▶ 34:43](https://youtu.be/zsw1RD9xd8c?t=2083)

【講義補充】寫成函數：$\varphi_1(x)=\frac{f(x)-f(0)}{x}$（$\varphi_1(0)=f'(0)=0$），$\varphi_2(x)=\frac{f(1)-f(x)}{1-x}$（$\varphi_2(1)=f'(1)=1$），兩者在 $[0,1]$ 連續，用連續函數的中間值定理。

---

## 4. Chain Rule：初微證明的瑕疵

[▶ 36:06](https://youtu.be/zsw1RD9xd8c?t=2166)

**定理 10-3**：$g$ 在 $x$ 可導，$f$ 在 $g(x)$ 可導 ⇒ $f(g(x))$ 在 $x$ 可導，且
$$
\left(f(g(x))\right)'=f'(g(x))\cdot g'(x).
$$

【課堂討論】[▶ 36:36](https://youtu.be/zsw1RD9xd8c?t=2196) 老師問：記不記得初微怎麼證？

**初微的證法** [▶ 38:44](https://youtu.be/zsw1RD9xd8c?t=2324)：
$$
\lim_{y\to x}\frac{f(g(y))-f(g(x))}{y-x}=\lim_{y\to x}\frac{f(g(y))-f(g(x))}{g(y)-g(x)}\cdot\frac{g(y)-g(x)}{y-x}=f'(g(x))\cdot g'(x).
$$
（$g$ 可導 ⇒ 連續 ⇒ $g(y)\to g(x)$。）

**瑕疵** [▶ 41:19](https://youtu.be/zsw1RD9xd8c?t=2479)：$y\ne x$，但 $g(y)$ 可能等於 $g(x)$（像 $x^2\sin\frac1x$ 那樣震盪），分母為 0。【口頭】初微大概就這樣交代過去；高微要把囫圇吞棗的地方講清楚。

---

## 5. Fundamental Lemma of Differentiation 與 Chain Rule

[▶ 42:34](https://youtu.be/zsw1RD9xd8c?t=2554)

**Fundamental Lemma of Differentiation** [▶ 43:13](https://youtu.be/zsw1RD9xd8c?t=2593)：令 $\varepsilon=\frac{f(x+\Delta x)-f(x)}{\Delta x}-f'(x)$。$f'(x)$ 存在 ⇔ $\varepsilon\to0$（$\Delta x\to0$），且
$$
f(x+\Delta x)=f(x)+f'(x)\Delta x+\varepsilon\Delta x,\qquad\varepsilon\to0\text{ 當 }\Delta x\to0 .
$$

【口頭】[▶ 45:05](https://youtu.be/zsw1RD9xd8c?t=2705) 就是把定義乘過去，這麼簡單。但凡叫 fundamental 的東西都要特別注意：非常基本，又很 powerful。

**Chain Rule 的證明（避開除法）** [▶ 47:07](https://youtu.be/zsw1RD9xd8c?t=2827)：令 $\Delta g=g(x+\Delta x)-g(x)$。

1. 對 $f$ 在 $g(x)$ 用 Fundamental Lemma：
$$
f(g(x+\Delta x))-f(g(x))=f(g(x)+\Delta g)-f(g(x))=f'(g(x))\Delta g+\varepsilon\Delta g,\quad\varepsilon\to0\text{ 當 }\Delta g\to0 .
$$
2. 兩邊除以 $\Delta x$（不會等於 0）： [▶ 48:51](https://youtu.be/zsw1RD9xd8c?t=2931)
$$
\frac{f(g(x+\Delta x))-f(g(x))}{\Delta x}=f'(g(x))\cdot\frac{\Delta g}{\Delta x}+\varepsilon\cdot\frac{\Delta g}{\Delta x}.
$$
3. $\Delta x\to0$：$\frac{\Delta g}{\Delta x}\to g'(x)$（有窮）；$\Delta g\to0$ ⇒ $\varepsilon\to0$。所以第二項消失，極限 $=f'(g(x))g'(x)$。 $\square$ [▶ 49:57](https://youtu.be/zsw1RD9xd8c?t=2997)

【口頭】[▶ 51:00](https://youtu.be/zsw1RD9xd8c?t=3060) 好像變魔術：$f'(g(x))$ 一步到位，剩下的留給 $\varepsilon$ 處理，避開了麻煩。

> 以下**不是逐字稿內容**，是依講義式子推論的補充：講義寫「$\varepsilon\to0$ 當 $\Delta g\to0$」；若 $\Delta g=0$，$\varepsilon$ 沒有定義，但那時 $\varepsilon\Delta g=0$，可令 $\varepsilon=0$，式子照樣成立。這一點課堂和講義都沒提。

---

## 6. 微分 $df$ 與位差 $\Delta f$

[▶ 51:30](https://youtu.be/zsw1RD9xd8c?t=3090)

【口頭】初微說可導就叫可微分，其實微分（differential）和導數（derivative）是兩回事。

**定義 10-1（可微分）** [▶ 52:00](https://youtu.be/zsw1RD9xd8c?t=3120)：$f(x+\Delta x)=f(x)+f'(x)\Delta x+\varepsilon\Delta x$，$\varepsilon\to0$。在 $\mathbb R^1$ 裡，可導和可微分是一回事。 [▶ 52:30](https://youtu.be/zsw1RD9xd8c?t=3150)

**圖示** [▶ 53:46](https://youtu.be/zsw1RD9xd8c?t=3226)：

- $\Delta f=f(x+\Delta x)-f(x)$：函數的位差；
- $df(x,\Delta x)=f'(x)\Delta x$：沿**切線**的增量，稱為 $f$ 的**微分**。
- $\Delta f-df=\varepsilon\Delta x$，比 $\Delta x$ 更快趨近 0。 [▶ 57:07](https://youtu.be/zsw1RD9xd8c?t=3427)

【講義補充】$f(x)+f'(x)\Delta x$ 是過 $x$ 的線性函數（切線），$\varepsilon\to0$ 表示 $f$ 在 $x$ 附近和它很貼切。反過來若 $f(x+\Delta x)=a+b\Delta x+\varepsilon\Delta x$，則 $a=f(x)$、$b=f'(x)$。對多變數函數，可微分表示和切平面很貼切，和偏導數存在有天壤之別。

---

## 7. 偏導數與方向導數

[▶ 58:01](https://youtu.be/zsw1RD9xd8c?t=3481)

**偏導數** [▶ 58:35](https://youtu.be/zsw1RD9xd8c?t=3515)：
$$
f_x(x,y)=\lim_{\Delta x\to0}\frac{f(x+\Delta x,y)-f(x,y)}{\Delta x},\qquad f_y(x,y)=\lim_{\Delta y\to0}\frac{f(x,y+\Delta y)-f(x,y)}{\Delta y}.
$$
幾何：固定 $y$，在曲面 $S$ 上截出一條曲線，$f_x$ 是它的切線斜率。 [▶ 1:00:09](https://youtu.be/zsw1RD9xd8c?t=3609)

**方向導數** [▶ 1:01:17](https://youtu.be/zsw1RD9xd8c?t=3677)：$u=(u_1,u_2)$ 為**單位向量**，$L_u=\{(x,y)+t(u_1,u_2)\}$。因為 $|u|=1$，$t$ 就是距離（$u$ 不是單位向量就不是距離了）。 [▶ 1:04:27](https://youtu.be/zsw1RD9xd8c?t=3867)
$$
D_uf(\mathbf x)=\lim_{t\to0}\frac{f(\mathbf x+t\mathbf u)-f(\mathbf x)}t,\qquad\mathbf x=(x,y).
$$
幾何：過 $L_u$ 的鉛直平面截曲面得曲線 $\Gamma$，$D_uf$ 是 $\Gamma$ 在該點的切線斜率。 [▶ 1:06:16](https://youtu.be/zsw1RD9xd8c?t=3976)

【口頭】[▶ 1:07:19](https://youtu.be/zsw1RD9xd8c?t=4039) 寫成 $\mathbf x$ 是為了將來推到 $n$ 維。初微算過很多例子，這裡不再舉。

---

## 8. 方向導數都存在也不一定連續

[▶ 1:08:23](https://youtu.be/zsw1RD9xd8c?t=4103)

【口頭】初微裡可導一定連續。那一個函數任何方向的方向導數都存在，要求它連續應該不過分吧？錯了。

**反例** [▶ 1:10:17](https://youtu.be/zsw1RD9xd8c?t=4217)：$\Gamma$ 是過原點的圓 $x^2+(y-1)^2=1$。定義
$$
f(x,y)=\begin{cases}1,&(x,y)\in\Gamma-\{(0,0)\}\\0,&\text{其他（含原點）}\end{cases}
$$

- 【口頭】想像空間中一個線圈，在原點缺了一個口，其他都在地板上。 [▶ 1:11:47](https://youtu.be/zsw1RD9xd8c?t=4307)
- 過原點任意畫一條直線 $L_u$，它和圓只交於原點以外的**一點** $P$；在原點附近 $f$ 沿 $L_u$ 都是 0 ⇒ $D_uf(0,0)=0$，$\forall u$。 [▶ 1:15:04](https://youtu.be/zsw1RD9xd8c?t=4504)
- 但沿著圓周趨近原點，$f=1\to1\ne f(0,0)=0$ ⇒ 不連續。 [▶ 1:12:49](https://youtu.be/zsw1RD9xd8c?t=4369)

所以「方向導數都存在且相等」推不出連續——方向導數和連續是兩碼子事。 [▶ 1:17:16](https://youtu.be/zsw1RD9xd8c?t=4636)

> ⚠️ 逐字稿缺字：[▶ 1:10:47](https://youtu.be/zsw1RD9xd8c?t=4247) 老師先寫單位圓 $x^2+y^2=1$，[▶ 1:13:58](https://youtu.be/zsw1RD9xd8c?t=4438) 更正：「這個要過原點，應該是 $x^2+(y-1)^2=1$」。

---

## 9. 二變數 Chain Rule

[▶ 1:17:50](https://youtu.be/zsw1RD9xd8c?t=4670)

【口頭】本來想先介紹 gradient，但要先講 chain rule，才能導出 gradient 的意義。

**定理 10-4** [▶ 1:19:02](https://youtu.be/zsw1RD9xd8c?t=4742)：$x=x(t)$，$y=y(t)$，$h(t)=f(x(t),y(t))$，則
$$
h'(t)=f_x(x(t),y(t))\,x'(t)+f_y(x(t),y(t))\,y'(t),\qquad\text{即}\quad\frac{df}{dt}=\frac{\partial f}{\partial x}\frac{dx}{dt}+\frac{\partial f}{\partial y}\frac{dy}{dt}.
$$

**證明（均值定理）** [▶ 1:21:12](https://youtu.be/zsw1RD9xd8c?t=4872)：

1. 減一項再補一項：
$$
h(t+\Delta t)-h(t)=\left[f(x(t+\Delta t),y(t+\Delta t))-f(x(t),y(t+\Delta t))\right]+\left[f(x(t),y(t+\Delta t))-f(x(t),y(t))\right].
$$
2. 第一個括號只在 $x$ 方向有位差，均值定理 ⇒ $f_x(\xi,y(t+\Delta t))\left[x(t+\Delta t)-x(t)\right]$；第二個只在 $y$ 方向有位差 ⇒ $f_y(x(t),\eta)\left[y(t+\Delta t)-y(t)\right]$。$\xi$ 介於 $x(t),x(t+\Delta t)$，$\eta$ 介於 $y(t),y(t+\Delta t)$。 [▶ 1:23:10](https://youtu.be/zsw1RD9xd8c?t=4990)
3. 要用均值定理：$f$ 在附近 $N_\delta(x,y)$ 連續、偏導數存在。 [▶ 1:25:50](https://youtu.be/zsw1RD9xd8c?t=5150)
4. 更進一步要求 **$f_x,f_y$ 在附近連續**：$\Delta t\to0$ 時 $(\xi,y(t+\Delta t))\to(x(t),y(t))$ ⇒ $f_x(\xi,\cdot)\to f_x(x(t),y(t))$；同理 $f_y$。 [▶ 1:28:42](https://youtu.be/zsw1RD9xd8c?t=5322)
5. 除以 $\Delta t$ 取極限即得。 $\square$ [▶ 1:30:56](https://youtu.be/zsw1RD9xd8c?t=5456)

**座標變換** [▶ 1:32:49](https://youtu.be/zsw1RD9xd8c?t=5569)：$x=x(u,v)$，$y=y(u,v)$（例如直角座標換極座標），$f=f(x(u,v),y(u,v))$：
$$
\frac{\partial f}{\partial u}=\frac{\partial f}{\partial x}\frac{\partial x}{\partial u}+\frac{\partial f}{\partial y}\frac{\partial y}{\partial u},\qquad\frac{\partial f}{\partial v}=\frac{\partial f}{\partial x}\frac{\partial x}{\partial v}+\frac{\partial f}{\partial y}\frac{\partial y}{\partial v}.
$$

---

## 10. 梯度的意義（預告）

[▶ 1:36:17](https://youtu.be/zsw1RD9xd8c?t=5777)

**梯度** $\nabla f(x,y)=(f_x,f_y)$。 [▶ 1:18:26](https://youtu.be/zsw1RD9xd8c?t=4706)

【口頭】有人學了高微，問他 gradient 是什麼，他說就是 $(f_x,f_y)$——是這樣定義沒錯，但為什麼要這樣定義？內涵是什麼？要記住兩件事：

1. **gradient 永遠指向最陡峭的方向**（爬山最陡的那個方向）；
2. **gradient 和等高線垂直**。

習題有一題：螞蟻在橢球上爬，處處走最陡峭的方向，求路徑——令 $(x'(t),y'(t))=\lambda\nabla f$，變成微分方程，解出來就好。下次再談。 [▶ 1:37:26](https://youtu.be/zsw1RD9xd8c?t=5846)

【講義補充】§10.4 C：由切平面上的向量 $e_{1,T}=(1,0,f_x)$、$e_{2,T}=(0,1,f_y)$、$u_T=(u_1,u_2,D_uf)$，得 $D_uf=\nabla f\cdot u=|\nabla f|\cos\theta\le|\nabla f|$，等號 ⇔ $u$ 與 $\nabla f$ 同向。例：$z=101-x^2-4y^2$ 上螞蟻從 $(1,5,0)$ 登頂，$(x',y')=k\nabla z=k(-2x,-8y)$ ⇒ $\frac{y'}y=4\frac{x'}x$ ⇒ 路徑 $y=5x^4$；但它不是最短路徑（$y=5x$ 對應的路徑更短）：「汲汲營營的人生，只看到眼前的利益，終究未必占到便宜。」

---

## 11. 一頁速查表

- **可導 ⇒ 連續**；**導數存在 ⇏ 導函數連續**：$x^2\sin\frac1x$，$f'(0)=0$，$f'(x)=2x\sin\frac1x-\cos\frac1x$ 無極限。
- **導函數中間值定理**（Darboux）：割線 $OP$ 斜率從 $f'(0)$ 連續變到 $m_{OA}$，割線 $QA$ 從 $m_{OA}$ 變到 $f'(1)$；找到斜率 $m$ 的割線再用均值定理。
- **Fundamental Lemma**：$f(x+\Delta x)=f(x)+f'(x)\Delta x+\varepsilon\Delta x$，$\varepsilon\to0$。
- **Chain Rule**：$f(g+\Delta g)-f(g)=f'(g)\Delta g+\varepsilon\Delta g$，除以 $\Delta x$（不是除以 $\Delta g$）。
- **微分**：$df=f'(x)\Delta x$（切線增量），$\Delta f-df=\varepsilon\Delta x$。$\mathbb R^1$ 可導 ⇔ 可微。
- **方向導數**：$D_uf=\lim\frac{f(\mathbf x+t\mathbf u)-f(\mathbf x)}t$，$|u|=1$。各方向都存在 ⇏ 連續（過原點的圓上取 1）。
- **二變數 Chain Rule**：減一項補一項 + 均值定理，需 $f_x,f_y$ 連續：$h'=f_xx'+f_yy'$。
- **梯度**：指向最陡；垂直等高線；$D_uf=\nabla f\cdot u$。

---

## 12. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 梯度的意義、螞蟻路徑、$\nabla f$ 垂直等高線 | 第 39 集 |
| 多變數可微分（切平面）、定理 10-9 | 第 39–40 集 |
| 均值定理的推廣、Taylor、極值 | 第 40–42 集 |

---

## 附：本集一句話總結

> **可導一定連續，但導函數不一定連續（$x^2\sin\frac1x$），卻仍有中間值定理；用「$f(x+\Delta x)=f(x)+f'(x)\Delta x+\varepsilon\Delta x$」這個 Fundamental Lemma 可以避開初微 chain rule 除以零的瑕疵；到了二變數，方向導數全都存在也不保證連續，而偏導數連續才撐得起二變數 chain rule。**

---

## ⚠️ 待確認清單

1. 上課日期：逐字稿和講義都沒寫。

---

*筆記依據陳金次教授「高等微積分」單元 38 錄影逐字稿（whisper large-v3-turbo，1:38:29）與講義 `38_講義_再談導數(1).pdf` 整理。*
