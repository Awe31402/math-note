---
course: 振動・波動論（京都大學全學共通科目，2012 前期，前川覺）
episode: 10
lecture: 第 10 回講義
date: 2012-06-22
video: https://youtu.be/RTuN8ctXTHE
notes: 無指定課本；章節依影片說明欄（§4.2 弦の振動、§4.3 初期条件）
---

# 第 10 集 · 第 10 回：弦的振動、各種連續體的波動方程式、用初始條件決定振幅 [▶ 影片](https://youtu.be/RTuN8ctXTHE)

← 上一集：[09](09-longitudinal-vibration-of-elastic-rod.md)（待轉錄） ｜ [總目錄](README.md) ｜ 下一集：[11](11-fourier-series-and-fourier-integral.md) →

> **課程**：振動・波動論（Vibration and Wave Theory），京都大學全學共通科目，2012 年度前期 — 第 10 集
> **講者**：前川覺（人間・環境學研究科 教授）
> **來源**：YouTube 錄影逐字稿（1:38:59，YouTube 日語自動字幕）
> **標記說明**：
> - `【口頭】` 講者口頭補充
> - `【課堂討論】` 講者問、學生答
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：「弦」聽成「現／元／原」、「張力」聽成「重力」、「弾性体」聽成「男性体」、「ヤング率」聽成「ヤグ率」、「偏微分」聽成「変微分／返微分」、「近似」聽成「禁止」、「$\sigma$（線密度）」聽成「シ／シグマ」、「$\theta$」聽成「シ／ス」、「$\sum$」聽成「3メンション」、「気体」聽成「期待」、「空気中」聽成「地中」、「$\kappa$」聽成「カパ／カッパ」、「重ね合わせの原理」正確、「Fourier 級数」聽成「風級数／風流級数／不利級数」、「Kronecker のデルタ」聽成「クロネカ」、「調弦」聽成「長言」、「ド・ソ・ミ」聽成「銅・相・ミ」、「音色」聽成「根々／粘度」。以下正文依物理脈絡還原。

> 這一集推導**弦的橫振動**方程式 $\partial^2y/\partial t^2 = \left(T/\sigma\right)\partial^2y/\partial x^2$，指出它和上一回的彈性棒縱振動、空氣的密度波**數學上完全相同**（只是常數不同），所以上一回兩端固定的解可以直接套用：$y = \sum_p A_p\sin\left(p\pi x/L\right)\cos\left(\omega_pt + \alpha_p\right)$。接著用**初始條件**（初位置、初速度）決定剩下的常數：初速為 0 ⇒ $\alpha_p = 0$；振幅 $A_k$ 則要把初始形狀展開成正弦函數的和——兩邊乘 $\sin kx$ 積分，利用正交性（Kronecker delta），得 $A_k = \frac{2}{L}\int_0^L y_0\left(x\right)\sin kx\,dx$，這就是 **Fourier 級數**。最後算「捏起弦的正中央再放開」：只含奇數倍音，強度 $1, \frac{1}{9}, \frac{1}{25}, \ldots$；各倍音振動速度不同，所以三角形不會保持；捏的位置不同，倍音成分不同，音色就不同。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. §4.2 弦的振動](#1-42-弦的振動)
  - [1.1 設定](#11-設定)
  - [1.2 微小部分受的力](#12-微小部分受的力)
  - [1.3 小角度近似與偏微分](#13-小角度近似與偏微分)
  - [1.4 弦的運動方程式](#14-弦的運動方程式)
- [2. 各種連續體的振動方程式：數學上完全相同](#2-各種連續體的振動方程式數學上完全相同)
  - [2.1 彈性棒、弦、氣體](#21-彈性棒弦氣體)
  - [2.2 線性 ⇒ 重疊原理](#22-線性--重疊原理)
- [3. 兩端固定的解](#3-兩端固定的解)
- [4. §4.3 初始條件](#4-43-初始條件)
  - [4.1 初位置與初速度](#41-初位置與初速度)
  - [4.2 決定相位常數：初速 0 ⇒ $\alpha_k = 0$](#42-決定相位常數初速-0--alpha_k--0)
  - [4.3 決定振幅：把初始形狀展開成正弦](#43-決定振幅把初始形狀展開成正弦)
  - [4.4 正交性的積分（以及「哪裡錯了」）](#44-正交性的積分以及哪裡錯了)
  - [4.5 振幅的公式](#45-振幅的公式)
- [5. 具體例：捏起弦的正中央](#5-具體例捏起弦的正中央)
  - [5.1 初始形狀與振幅](#51-初始形狀與振幅)
  - [5.2 展開的意義](#52-展開的意義)
  - [5.3 之後的運動](#53-之後的運動)
  - [5.4 形狀會崩、聲音不純：倍音與音色](#54-形狀會崩聲音不純倍音與音色)
- [6. 一頁速查表](#6-一頁速查表)
- [7. 與後續集數的連結](#7-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 說明欄章節 |
|---|---|---|
| 弦的運動方程式 | [▶ 00:00](https://youtu.be/RTuN8ctXTHE?t=0) | §4.2 弦の振動 |
| 各種連續體的運動方程式 | [▶ 14:20](https://youtu.be/RTuN8ctXTHE?t=860) | 各種連続体の振動の運動方程式 |
| 兩端固定的解 | [▶ 24:30](https://youtu.be/RTuN8ctXTHE?t=1470) | 両端固定の連続体の振動の解 |
| 初始條件、相位常數 | [▶ 34:56](https://youtu.be/RTuN8ctXTHE?t=2096) | §4.3 初期条件、位相定数の決定 |
| 振幅的決定 | [▶ 42:25](https://youtu.be/RTuN8ctXTHE?t=2545) | 振巾の決定 |
| 具體例 | [▶ 1:02:20](https://youtu.be/RTuN8ctXTHE?t=3740) | 振巾の決定の具体例 |
| 給定初始條件的解與基準振動 | [▶ 1:21:14](https://youtu.be/RTuN8ctXTHE?t=4874) | 初期条件を与えた連続体の振動の解 |

---

## 1. §4.2 弦的振動

[▶ 00:00](https://youtu.be/RTuN8ctXTHE?t=0)

上一回是一維彈性體（棒）的縱波，這回是**弦**——吉他、小提琴的弦，很好想像。

### 1.1 設定

[▶ 01:00](https://youtu.be/RTuN8ctXTHE?t=60)

- 弦兩端固定，穩定時是一直線。取這條線為 $x$ 軸。
- 位置 $x$ 處、時刻 $t$ 的**橫向**位移：$y\left(x, t\right)$。
- 弦被拉緊，任何截面都被兩側以**張力 $T$** 拉著。
- 單位長度的質量叫**線密度（線密度）$\sigma$**。

### 1.2 微小部分受的力

[▶ 03:00](https://youtu.be/RTuN8ctXTHE?t=180)

和上一回的棒一樣，考慮一小段 $x$ 到 $x + \delta x$，列它的運動方程式，再讓 $\delta x \to 0$ 得到偏微分方程式。

- 這一小段兩端各被張力 $T$ 沿**切線方向**拉：左端向左下、右端向右上（以圖為例）。
- 考慮橫波，只需看 **$y$ 方向的力**。
- 左端切線與 $x$ 軸的夾角 $\theta$，右端 $\theta'$。

$$
F_y = T\sin\theta' - T\sin\theta
$$

### 1.3 小角度近似與偏微分

[▶ 07:30](https://youtu.be/RTuN8ctXTHE?t=450)

- 只考慮**微小位移**：拉直時 $\theta = \theta' = 0$，稍微偏一點時它們都很小。
- 小角度時 $\cos\theta \approx 1$，所以 $\sin\theta \approx \tan\theta$。

$$
F_y \approx T\left(\tan\theta' - \tan\theta\right)
$$

- $\tan$ 就是切線的**斜率** = 微係數：

$$
\tan\theta' = \frac{\partial y}{\partial x}\left(x + \delta x, t\right), \qquad \tan\theta = \frac{\partial y}{\partial x}\left(x, t\right)
$$

所以（乘上 $\delta x/\delta x = 1$）

$$
F_y = T\,\frac{\dfrac{\partial y}{\partial x}\left(x + \delta x, t\right) - \dfrac{\partial y}{\partial x}\left(x, t\right)}{\delta x}\,\delta x
\xrightarrow{\ \delta x \to 0\ }
T\frac{\partial^2y}{\partial x^2}\,\delta x
$$

分式部分正是函數 $\partial y/\partial x$ 的微分定義，所以再微分一次。

### 1.4 弦的運動方程式

[▶ 12:00](https://youtu.be/RTuN8ctXTHE?t=720)

這一小段的質量 = $\sigma\,\delta x$，$y$ 方向加速度 = $\partial^2y/\partial t^2$：

$$
\sigma\,\delta x\,\frac{\partial^2y}{\partial t^2} = T\frac{\partial^2y}{\partial x^2}\,\delta x
$$

兩邊消去 $\delta x$：

$$
\frac{\partial^2y}{\partial t^2} = \frac{T}{\sigma}\frac{\partial^2y}{\partial x^2}
$$

---

## 2. 各種連續體的振動方程式：數學上完全相同

### 2.1 彈性棒、弦、氣體

[▶ 14:20](https://youtu.be/RTuN8ctXTHE?t=860)

| 連續體 | 變動的量 | 方程式 | 常數 |
|---|---|---|---|
| 一維彈性體（棒）的縱振動（第 9 回） | 穩定位置的位移 $u\left(x, t\right)$ | $\dfrac{\partial^2u}{\partial t^2} = \dfrac{E}{\rho}\dfrac{\partial^2u}{\partial x^2}$ | $E$：Young 率（彈性率），$\rho$：密度 |
| 弦的橫振動 | 橫向位移 $y\left(x, t\right)$ | $\dfrac{\partial^2y}{\partial t^2} = \dfrac{T}{\sigma}\dfrac{\partial^2y}{\partial x^2}$ | $T$：張力，$\sigma$：線密度 |
| 氣體（聲音） | 密度的變動部分 $\rho'\left(x, t\right)$ | $\dfrac{\partial^2\rho'}{\partial t^2} = \dfrac{1}{\kappa\rho_0}\dfrac{\partial^2\rho'}{\partial x^2}$ | $\kappa$：壓縮率，$\rho_0$：平均密度 |

- 物理內容不同，但都是「變動量對時間的二階偏導數 = 常數 × 對 $x$ 的二階偏導數」→ **數學上完全相同**。
- 上一回求過的一般解，把 $u \to y$、$E \to T$、$\rho \to \sigma$ 就是這回的解，不必重算。所以這門課把振動、波動**統一地**學：數學表現相同，就有相同的性質。

**氣體**（[▶ 17:30](https://youtu.be/RTuN8ctXTHE?t=1050)）`【口頭】`：長笛、尺八讓**空氣**振動；我說話傳到你們耳朵，是空氣密度的變動使鼓膜振動。

- 密度 = $\rho_0$（不振動時的平均密度，與位置、時間無關）+ 微小變動 $\rho'\left(x, t\right)$。$\rho'$ 對應棒的 $u$、弦的 $y$。
- 列運動方程式解出來（這回不做）就是上表的形式。
- **壓縮率（圧縮率）**：加壓時體積變化多少。依體積大小而異，所以取每單位體積；加壓時體積減少，為使它為正加負號：

$$
\kappa = -\frac{1}{V}\frac{dV}{dP}
$$

用熱力學關係也可寫成 $\kappa = \dfrac{1}{\rho}\dfrac{d\rho}{dP}$。

### 2.2 線性 ⇒ 重疊原理

[▶ 21:30](https://youtu.be/RTuN8ctXTHE?t=1290)

這些都是**線性偏微分方程式**（只含二階偏導數的一次式）。所以若 $f$、$g$ 是解，$af + bg$ 也是解。物理上就是**重疊原理（重ね合わせの原理，superposition principle）**成立。

---

## 3. 兩端固定的解

[▶ 24:30](https://youtu.be/RTuN8ctXTHE?t=1470)

由上一回（棒、固定端）的結果改寫：

$$
y\left(x, t\right) = \sum_k A_k\sin kx\,\cos\left(\omega_kt + \alpha_k\right)
\tag{1}
$$

$$
\omega_k = \sqrt{\frac{T}{\sigma}}\,k, \qquad k = \frac{p\pi}{L}, \quad p = 1, 2, 3, \ldots
\tag{2, 3}
$$

即

$$
y\left(x, t\right) = \sum_{p=1}^{\infty}A_p\sin\frac{p\pi x}{L}\cos\left(\frac{p\pi}{L}\sqrt{\frac{T}{\sigma}}\,t + \alpha_p\right), \qquad \lambda_p = \frac{2L}{p}
$$

**意義**（[▶ 27:00](https://youtu.be/RTuN8ctXTHE?t=1620)）：

- $\cos\left(\omega_kt + \alpha_k\right)$：**時間變動**，角振動數 $\omega_k$、初相位 $\alpha_k$。
- $\sin kx$：**空間變動**。
- $A_k$：**振幅**。
- $p = 1$：$\lambda = 2L$，弦上是半個波，$\omega_1 = \dfrac{\pi}{L}\sqrt{\dfrac{T}{\sigma}}$。
- $p = 2$：$\lambda = L$，一個完整的波（兩端固定），$\omega_2 = 2\omega_1$。
- 每一個都是漂亮的正弦形 = 一個基準振動；$p = 1$ 到 $\infty$，**無限多個**基準振動。兩端固定、看起來很複雜的波，都是它們的和。

**還沒決定的常數**（[▶ 30:30](https://youtu.be/RTuN8ctXTHE?t=1830)）：$A_p$、$\alpha_p$ 仍是一般解裡的任意常數。由**初始條件**決定，這就是今天的主題。

- $\alpha_p$：$t = 0$ 時變成 $\cos\alpha_p$，只是決定一個常數，不太有趣。
- $A_p$：**非常重要也很有趣**。它是振幅，但換個角度看，它是**重疊的權重**——任意振動是基準振動的和，每個基準振動以多少比重加進去。（就像二粒子系：看起來複雜的振動，是同相與反相兩個基準振動各以什麼比重混合。）

---

## 4. §4.3 初始條件

[▶ 34:56](https://youtu.be/RTuN8ctXTHE?t=2096)

### 4.1 初位置與初速度

二階偏微分方程式，要給兩個條件：

- **初位置**：$y\left(x, 0\right) = y_0\left(x\right)$
- **初速度**：$v\left(x, 0\right) = \dfrac{\partial y}{\partial t}\left(x, 0\right) = v_0\left(x\right)$

（不一定要 $t = 0$，知道某時刻的位置與速度就行。）$y_0$、$v_0$ 是依物理狀況給的函數。

**想像的情境**（[▶ 37:30](https://youtu.be/RTuN8ctXTHE?t=2250)）：捏住弦的某一點往上拉，然後**靜靜放開**。拉起時的形狀就是 $y_0\left(x\right)$；靜靜放開 = 初速 0。（吉他用撥的話，就是在那個位置給了初速度。）

### 4.2 決定相位常數：初速 0 ⇒ $\alpha_k = 0$

[▶ 38:58](https://youtu.be/RTuN8ctXTHE?t=2338)

把 (1) 對 $t$ 微分：

$$
v\left(x, t\right) = \frac{\partial y}{\partial t} = -\sum_kA_k\omega_k\sin kx\,\sin\left(\omega_kt + \alpha_k\right)
$$

初速為 0：$v_0\left(x\right) = 0$。$t = 0$ 時要對**所有** $x$ 都為 0，所以

$$
\sin\alpha_k = 0 \quad \Longrightarrow \quad \alpha_k = 0
\tag{4}
$$

（$\alpha_k = \pi, 2\pi, \ldots$ 也可以，但只是讓 $\cos$ 變號，相當於 $A_k$ 變號；$A_k$ 還沒決定，所以取 0 為代表即可。）

### 4.3 決定振幅：把初始形狀展開成正弦

[▶ 42:25](https://youtu.be/RTuN8ctXTHE?t=2545)

把 (1)、(4) 用在 $t = 0$：$\cos 0 = 1$，

$$
y_0\left(x\right) = \sum_kA_k\sin kx
\tag{5}
$$

**意義**：給一個函數（初始形狀，可以是任意形狀；弦不會斷，所以是連續函數），把它表示成**很多正弦函數的和**，求重疊的係數 $A_k$。這正是 **Fourier 級數展開（フーリエ級数展開，Fourier series expansion）**。

`【口頭】` 數學課學 Fourier 級數只看算式，很難想像它在做什麼。老師要用弦的問題說明它的物理圖像。這是非常重要的想法。

### 4.4 正交性的積分（以及「哪裡錯了」）

[▶ 48:30](https://youtu.be/RTuN8ctXTHE?t=2910)

把 (5) 右邊的求和指標改名為 $k'$（只是名字），兩邊乘 $\sin kx$（這次不帶撇號），在弦的範圍 $0$ 到 $L$ 積分：

$$
\int_0^Ly_0\left(x\right)\sin kx\,dx = \sum_{k'}A_{k'}\int_0^L\sin k'x\,\sin kx\,dx
\tag{6}
$$

令右邊的積分為

$$
I = \int_0^L\sin k'x\,\sin kx\,dx
$$

用積化和差：

$$
I = \frac{1}{2}\int_0^L\left[\cos\left(k' - k\right)x - \cos\left(k' + k\right)x\right]dx
= \frac{1}{2}\left[\frac{\sin\left(k' - k\right)x}{k' - k} - \frac{\sin\left(k' + k\right)x}{k' + k}\right]_0^L
$$

由 (3)，$k$、$k'$ 都是 $\pi/L$ 的整數倍，所以 $\left(k' \pm k\right)L$ 是 $\pi$ 的整數倍，$\sin$ 為 0 → $I = 0$。

`【課堂討論】`（[▶ 53:30](https://youtu.be/RTuN8ctXTHE?t=3210)）老師問：這個計算其實錯了，哪裡錯？學生答：**$k = k'$ 的時候**。

- 計算中除以 $k' - k$，$k = k'$ 時是除以 0，不能這樣算。上面的結果只在 $k \ne k'$ 時成立。
- 而 $k = k'$ 的情形其實才是**最重要的**。

**$k = k'$**（[▶ 55:30](https://youtu.be/RTuN8ctXTHE?t=3330)）：回到積化和差那一步，$\cos 0 = 1$：

$$
I = \frac{1}{2}\int_0^L\left(1 - \cos 2kx\right)dx = \frac{L}{2}
$$

（$\cos 2kx$ 在 $0$ 到 $L$ 積分為 0。）

合起來：

$$
I = \int_0^L\sin k'x\,\sin kx\,dx = \frac{L}{2}\,\delta_{kk'}
$$

**Kronecker delta（クロネッカーのデルタ）**：

$$
\delta_{kk'} = \begin{cases}1 & k = k' \\ 0 & k \ne k'\end{cases}
$$

### 4.5 振幅的公式

[▶ 58:00](https://youtu.be/RTuN8ctXTHE?t=3480)

代回 (6)：

$$
\int_0^Ly_0\left(x\right)\sin kx\,dx = \sum_{k'}A_{k'}\frac{L}{2}\delta_{kk'} = \frac{L}{2}A_k
$$

$k'$ 跑過所有值，但 Kronecker delta 只在 $k' = k$ 時是 1、其他都是 0，所以和只剩一項：

$$
A_k = \frac{2}{L}\int_0^Ly_0\left(x\right)\sin kx\,dx
\tag{7}
$$

> 想把給定的連續函數 $y_0\left(x\right)$ 用正弦展開，就把 $y_0$ 乘上 $\sin kx$ 再積分，得到展開係數 $A_k$。

---

## 5. 具體例：捏起弦的正中央

[▶ 1:02:20](https://youtu.be/RTuN8ctXTHE?t=3740)

### 5.1 初始形狀與振幅

初始條件：兩端固定、長 $L$ 的弦，把**正中央 $x = L/2$** 拉高 $a$，靜靜放開（吉他撥弦的情境）。

`【口頭】` 想一想：放開之後，弦會**保持這個三角形**振動嗎？若弦調成 Do，捏正中央放開，真的只發出 Do 嗎？捏靠近端點的地方呢？形狀會怎麼變？——求出 $A_k$ 就知道重疊的情形，也就知道時間變化。

**初始形狀**（[▶ 1:06:00](https://youtu.be/RTuN8ctXTHE?t=3960)）：通過原點、斜率 $2a/L$；右半通過 $x = L$、斜率 $-2a/L$：

$$
y_0\left(x\right) = \begin{cases}\dfrac{2a}{L}x & 0 \le x \le \dfrac{L}{2} \\[2mm] \dfrac{2a}{L}\left(L - x\right) & \dfrac{L}{2} \le x \le L\end{cases}
$$

**代入 (7)**，分兩段積分：

$$
A_k = \frac{2}{L}\cdot\frac{2a}{L}\left[\int_0^{L/2}x\sin kx\,dx + \int_{L/2}^{L}\left(L - x\right)\sin kx\,dx\right]
$$

部分積分（老師只寫了中間步驟）：

$$
\int_0^{L/2}x\sin kx\,dx = \left[-\frac{x\cos kx}{k} + \frac{\sin kx}{k^2}\right]_0^{L/2}, \qquad
\int_{L/2}^{L}\left(L - x\right)\sin kx\,dx = \left[-\frac{\left(L - x\right)\cos kx}{k} - \frac{\sin kx}{k^2}\right]_{L/2}^{L}
$$

兩個 $\cos$ 項在 $x = L/2$ 處互相抵消；$\sin kL = 0$。剩下

$$
A_k = \frac{4a}{L^2}\cdot\frac{2}{k^2}\sin\frac{kL}{2} = \frac{8a}{k^2L^2}\sin\frac{kL}{2}
$$

代入 $k = p\pi/L$：

$$
A_p = \frac{8a}{\pi^2p^2}\sin\frac{p\pi}{2}
\tag{8}
$$

### 5.2 展開的意義

[▶ 1:12:00](https://youtu.be/RTuN8ctXTHE?t=4320)

$$
y_0\left(x\right) = \frac{8a}{\pi^2}\sum_{p=1}^{\infty}\frac{1}{p^2}\sin\frac{p\pi}{2}\sin\frac{p\pi x}{L}
$$

逐項：

- $p = 1$：$\sin\frac{\pi}{2} = 1$ → $\sin\dfrac{\pi x}{L}$
- $p = 2$：$\sin\pi = 0$ → 0
- $p = 3$：$\frac{1}{9}\sin\frac{3\pi}{2} = -\frac{1}{9}$ → $-\dfrac{1}{9}\sin\dfrac{3\pi x}{L}$
- $p = 4$：0
- $p = 5$：$\frac{1}{25}\sin\frac{5\pi}{2} = \frac{1}{25}$ → $+\dfrac{1}{25}\sin\dfrac{5\pi x}{L}$

$$
y_0\left(x\right) = \frac{8a}{\pi^2}\left(\sin\frac{\pi x}{L} - \frac{1}{9}\sin\frac{3\pi x}{L} + \frac{1}{25}\sin\frac{5\pi x}{L} - \cdots\right)
$$

**圖像**（[▶ 1:17:30](https://youtu.be/RTuN8ctXTHE?t=4650)）：

- 第 1 項：一個半波（在 $x = L/2$ 高度最大），已經**大致近似**三角形。
- 但中間還不夠高、兩側太高 → 第 2 項（$p = 3$，帶負號，高度 $\frac{1}{9}$）讓中間加高、兩側壓低。
- 還不夠 → $p = 5$（高度 $\frac{1}{25}$）再細修……
- 係數越來越小，一點一點修正，用漂亮的三角函數**加出**由直線構成的三角形。

每個三角函數就是一個**基準振動**。所以：給定的初始形狀 = 這些基準振動的重疊。

### 5.3 之後的運動

[▶ 1:21:14](https://youtu.be/RTuN8ctXTHE?t=4874)

把 (4)、(8) 代入 (1)：

$$
y\left(x, t\right) = \sum_{p=1}^{\infty}\frac{8a}{\pi^2p^2}\sin\frac{p\pi}{2}\sin\frac{p\pi x}{L}\cos\left(\frac{p\pi}{L}\sqrt{\frac{T}{\sigma}}\,t\right)
$$

- $\cos\left(\omega_pt\right)$：時間振動，$\omega_p = \dfrac{p\pi}{L}\sqrt{\dfrac{T}{\sigma}} = p\,\omega_1$。
- $\sin\dfrac{p\pi x}{L}$：空間形狀，波長 $2L/p$。
- $\dfrac{8a}{\pi^2p^2}\sin\dfrac{p\pi}{2}$：振幅 = 重疊的權重。

逐項（[▶ 1:26:41](https://youtu.be/RTuN8ctXTHE?t=5201)）：

$$
y = \frac{8a}{\pi^2}\left[\sin\frac{\pi x}{L}\cos\omega_1t - \frac{1}{9}\sin\frac{3\pi x}{L}\cos 3\omega_1t + \frac{1}{25}\sin\frac{5\pi x}{L}\cos 5\omega_1t - \cdots\right]
$$

這就是把運動分解成基準振動：半波以 $\omega_1$、1.5 波以 $3\omega_1$、2.5 波以 $5\omega_1$ 振動……

### 5.4 形狀會崩、聲音不純：倍音與音色

[▶ 1:32:00](https://youtu.be/RTuN8ctXTHE?t=5520)

**形狀不會保持**：初始的三角形由這些成分組成，各成分保持自己的形狀振動，但**頻率都不同**：波長最長的最慢，$p = 3$ 快 3 倍，$p = 5$ 快 5 倍。最大的成分擺到最下方時，$p = 3$ 那一項已經換到別的相位，三角形就崩了。高次項振得越來越快，三角形**絕對無法保持**。

**橫軸取 $p$ 的頻譜**（[▶ 1:33:00](https://youtu.be/RTuN8ctXTHE?t=5580)）：$p = 1, 3, 5, 7, \ldots$ 有成分，強度（略去 $a$）$1, \frac{1}{9}, \frac{1}{25}, \ldots$；偶數 $p$ 為 0。$p$ 對應 $\omega_p = p\omega_1$。

⚠️ 逐字稿缺字：字幕把 $p = 5$ 的強度念成「1/5」，依 (8) 應為 $\frac{1}{25}$。

**聲音**（[▶ 1:35:00](https://youtu.be/RTuN8ctXTHE?t=5700)）`【口頭】`：

- 弦調成 Do，基音（$p = 1$）就是 Do。
- 高一個八度的 Do（2 倍頻率，$p = 2$）**不含**。
- 含 3 倍頻率 → 高八度的 **Sol**，強度 $\frac{1}{9}$；5 倍頻率 → **Mi**，強度 $\frac{1}{25}$；還有 7 倍……
- 所以捏正中央放開，**不是純粹的 Do**。

**捏別的位置**（[▶ 1:36:30](https://youtu.be/RTuN8ctXTHE?t=5790)）：初始形狀 $y_0$ 不同，展開出來的成分就不同。捏中央以外的地方，主要成分仍在，但偶數倍等其他倍音也會出現。

- 這些高頻成分含不含、含多少，人聽起來就是**音色**的微妙差異，也是演奏好壞的差別。
- 撥弦的位置、初速度（今天是 0）都會改變成分的混合方式，音色就會變。

`【口頭】` 超時了。今天收報告，發回答案。

---

## 6. 一頁速查表

**弦**：$\sigma\,\delta x\,\ddot{y} = T\left(\tan\theta' - \tan\theta\right) \to T\,y''\,\delta x$（小角度 $\sin\theta \approx \tan\theta$）

$$
\frac{\partial^2y}{\partial t^2} = \frac{T}{\sigma}\frac{\partial^2y}{\partial x^2}
$$

**同形的方程式**：棒 $E/\rho$、弦 $T/\sigma$、氣體 $1/\left(\kappa\rho_0\right)$（$\kappa = -\frac{1}{V}\frac{dV}{dP}$）。線性 ⇒ 重疊原理。

**兩端固定**

$$
y = \sum_{p=1}^{\infty}A_p\sin\frac{p\pi x}{L}\cos\left(\omega_pt + \alpha_p\right), \qquad \omega_p = \frac{p\pi}{L}\sqrt{\frac{T}{\sigma}}, \qquad \lambda_p = \frac{2L}{p}
$$

**初始條件**

- 初速 0 ⇒ $\alpha_p = 0$。
- 正交性：$\int_0^L\sin k'x\sin kx\,dx = \frac{L}{2}\delta_{kk'}$（關鍵：$k = k'$ 要另外算，不能除以 0）。
- $A_k = \dfrac{2}{L}\int_0^Ly_0\left(x\right)\sin kx\,dx$（Fourier 正弦級數）。

**捏中央拉高 $a$**

$$
A_p = \frac{8a}{\pi^2p^2}\sin\frac{p\pi}{2}, \qquad y_0 = \frac{8a}{\pi^2}\left(\sin\frac{\pi x}{L} - \frac{1}{9}\sin\frac{3\pi x}{L} + \frac{1}{25}\sin\frac{5\pi x}{L} - \cdots\right)
$$

只有奇數倍音；各倍音以 $p\omega_1$ 振動 ⇒ 形狀不保持；倍音成分決定音色。

---

## 7. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 正弦展開與正交性 | 第 11 回 Fourier 級數的一般論（$\sin$、$\cos$、複數形式） |
| 波動方程式 $\partial_t^2y = v^2\partial_x^2y$ | 第 12 回波動方程式的 d'Alembert 解 |
| $\sqrt{T/\sigma}$ | 第 12 回會看到這是波速 |
| 倍音與音色 | 第 14 回音階 |

---

## 附：本集一句話總結

> **弦、棒、空氣的振動都滿足同一個波動方程式；兩端固定時解是無限多個基準振動 $\sin\left(p\pi x/L\right)\cos\omega_pt$ 的和，各自的權重由初始形狀的 Fourier 正弦展開 $A_k = \frac{2}{L}\int_0^Ly_0\sin kx\,dx$ 決定——捏弦正中央只含奇數倍音，這些倍音的混合就是音色。**

---

*筆記依據前川覺「振動・波動論」第 10 回講義錄影逐字稿（YouTube 日語自動字幕，1:38:59）整理。板書影格因 YouTube 存取限制本次未核對。*
