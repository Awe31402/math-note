---
course: 振動・波動論（京都大學全學共通科目，2012 前期，前川覺）
episode: 4
lecture: 第 4 回講義
date: 2012-05-11
video: https://youtu.be/2w2bKXkLR8Q
notes: 無指定課本；章節依影片說明欄（§2.2 抵抗のある強制振動 a)–c)）
---

# 第 4 集 · 第 4 回：有阻力的強制振動——非齊次方程式、定常狀態與振幅共振 [▶ 影片](https://youtu.be/2w2bKXkLR8Q)

← 上一集：[03](03-pendulum-lc-circuit-and-damped-oscillation.md) ｜ [總目錄](README.md) ｜ 下一集：[05](05-lcr-circuit-and-complex-impedance.md) →

> **課程**：振動・波動論（Vibration and Wave Theory），京都大學全學共通科目，2012 年度前期 — 第 4 集
> **講者**：前川覺（人間・環境學研究科 教授）
> **來源**：YouTube 錄影逐字稿（1:25:00，YouTube 日語自動字幕）
> **注意**：播放清單上這部排在第 3 位，但它是第 4 回（2012-05-11）。
> **標記說明**：
> - `【口頭】` 講者口頭補充
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：「非同次」聽成「非同時／非同士／非土地」、「同次」聽成「同時」、「特解」聽成「特会／共特会」、「一般解」聽成「一般会／一般回」、「$\phi(t)$」聽成「5のT／5」、「有理化」聽成「有利化」、「$\delta$」聽成「デタ／デルタ」、「過渡的」聽成「過的」、「定常状態」聽成「正常状態」、「振幅共振」聽成「新福強心」、「微係数」聽成「微ケース」、「固有振動数」有時聽成「保有振動数」。以下正文依物理脈絡還原。

> 這一集在阻尼振動上再加一個週期性外力 $F\cos\omega t$。先講**非齊次線性微分方程式**的一般解法：齊次方程式的一般解 + 非齊次方程式的一個特解。齊次解就是上一回的阻尼振動；特解用複數函數 $z = Ce^{i\omega t}$ 求出，得到 $A\cos\left(\omega t - \delta\right)$，振幅 $A$ 和相位延遲 $\delta$ 都由模型參數決定、與初始條件無關。長時間後齊次解衰減消失（**過渡狀態**），只剩以**外力頻率**振動的特解（**定常狀態**）。最後分析定常振幅 $A\left(\omega\right)$ 對外力角頻率的依賴：阻力小時在 $\omega = \sqrt{\omega_0^2 - 2\gamma^2}$ 出現峰值，阻力越小峰越高、越靠近 $\omega_0$，無阻力時發散——這就是**振幅共振**，並以地震與大樓、汽車後照鏡、音叉共鳴為例。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 導入：外力加在振動系統上](#1-導入外力加在振動系統上)
- [2. 模型與運動方程式](#2-模型與運動方程式)
- [3. a) 非齊次微分方程式的一般解法](#3-a-非齊次微分方程式的一般解法)
  - [3.1 齊次與非齊次](#31-齊次與非齊次)
  - [3.2 三個步驟](#32-三個步驟)
- [4. 解阻尼強制振動](#4-解阻尼強制振動)
  - [4.1 Step 1：齊次方程式的一般解 = 阻尼振動](#41-step-1齊次方程式的一般解--阻尼振動)
  - [4.2 Step 2：用複數函數求特解](#42-step-2用複數函數求特解)
  - [4.3 把 $C$ 寫成極座標形式：振幅 $A$ 與相位差 $\delta$](#43-把-c-寫成極座標形式振幅-a-與相位差-delta)
  - [4.4 Step 3：一般解](#44-step-3一般解)
- [5. b) 解的性質：過渡狀態與定常狀態](#5-b-解的性質過渡狀態與定常狀態)
- [6. c) 定常狀態的振幅與角頻率的關係](#6-c-定常狀態的振幅與角頻率的關係)
  - [6.1 先看極端情形](#61-先看極端情形)
  - [6.2 微分求增減](#62-微分求增減)
  - [6.3 圖形與阻力的影響：振幅共振](#63-圖形與阻力的影響振幅共振)
  - [6.4 例子：地震、汽車、聲音](#64-例子地震汽車聲音)
- [7. 一頁速查表](#7-一頁速查表)
- [8. 與後續集數的連結](#8-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 說明欄章節 |
|---|---|---|
| 有阻力的強制振動：模型與運動方程式 | [▶ 00:00](https://youtu.be/2w2bKXkLR8Q?t=0) | §2.2 |
| 非齊次方程式的一般解法 | [▶ 09:49](https://youtu.be/2w2bKXkLR8Q?t=589) | a) |
| 齊次解、特解（複數指數表示）、一般解 | [▶ 17:47](https://youtu.be/2w2bKXkLR8Q?t=1067) | (i)(ii)(iii) |
| 解的性質與圖形 | [▶ 40:16](https://youtu.be/2w2bKXkLR8Q?t=2416) | 減衰強制振動の解の性質 |
| 定常振幅的角頻率依賴與圖形 | [▶ 58:06](https://youtu.be/2w2bKXkLR8Q?t=3486) | c) |
| 阻力對共振峰的影響 | [▶ 1:17:12](https://youtu.be/2w2bKXkLR8Q?t=4632) | 振幅の抵抗力依存性 |

---

## 1. 導入：外力加在振動系統上

[▶ 00:00](https://youtu.be/2w2bKXkLR8Q?t=0)

`【口頭】` 上一回看了速度阻力造成的衰減。這回看振動系統**受到外力**時怎麼回應：

- **鞦韆**：小孩不動會衰減，大人從後面推就能持續。
- **地震與大樓**：高樓有自己的固有振動數，地震再從外部搖它，會發生什麼？大樓不倒的條件是什麼？——這對建築系的學生也很重要。

---

## 2. 模型與運動方程式

[▶ 03:06](https://youtu.be/2w2bKXkLR8Q?t=186)

仍用水平彈簧：彈簧常數 $k$、質量 $m$、位移 $x$。

- 沒有外力也沒有阻力時，以**固有振動數** $\omega_0 = \sqrt{k/m}$ 振動。
- 阻力 $R = -\Gamma\dfrac{dx}{dt} = -2m\gamma\dfrac{dx}{dt}$（上一回的設定）。
- 新加的**週期性外力**：

$$
X = F\cos\omega t
$$

$F$ 是外力的振幅，$\omega$ 是外力的角頻率。

> **注意**：外力的 $\omega$ **不一定等於**固有振動數 $\omega_0$。地震的頻率通常和大樓的固有頻率不同；推鞦韆通常用相同週期推。兩種情況都有可能。

**運動方程式**（質量 × 加速度 = 所有的力）：

$$
m\frac{d^2x}{dt^2} = -kx - 2m\gamma\frac{dx}{dt} + F\cos\omega t
$$

用 $k = m\omega_0^2$，除以 $m$：

$$
\frac{d^2x}{dt^2} + 2\gamma\frac{dx}{dt} + \omega_0^2 x = \frac{F}{m}\cos\omega t
$$

和上一回的差別：右邊多了外力項（上一回右邊是 0）。

---

## 3. a) 非齊次微分方程式的一般解法

[▶ 09:49](https://youtu.be/2w2bKXkLR8Q?t=589)

### 3.1 齊次與非齊次

二階的一般形：

$$
\frac{d^2x}{dt^2} + P\left(t\right)\frac{dx}{dt} + Q\left(t\right)x = R\left(t\right)
$$

$P\left(t\right)$、$Q\left(t\right)$、$R\left(t\right)$ 是形式已知的函數（係數也可以是 $t$ 的函數）。

- $R\left(t\right) = 0$：**齊次方程式（同次方程式，homogeneous equation）**。
- $R\left(t\right) \ne 0$：**非齊次方程式（非同次方程式，inhomogeneous equation）**。

### 3.2 三個步驟

[▶ 12:00](https://youtu.be/2w2bKXkLR8Q?t=720)

1. **Step 1**：把 $R\left(t\right)$ 換成 0，求**齊次方程式的一般解** $f\left(t\right)$。二階 → 含 2 個任意常數（由初始條件決定）。
2. **Step 2**：求**非齊次方程式的一個特解（特解，particular solution）** $\phi\left(t\right)$——任何一個滿足原方程式的解都可以，不含任意常數。
3. **Step 3**：非齊次方程式的一般解是兩者的和：

$$
x\left(t\right) = f\left(t\right) + \phi\left(t\right)
$$

**為什麼 $f + \phi$ 是解**（[▶ 15:30](https://youtu.be/2w2bKXkLR8Q?t=930)）：方程式是線性的，把 $x = f + \phi$ 代入左邊，可以拆成「只有 $f$ 的部分」+「只有 $\phi$ 的部分」。$f$ 滿足齊次方程式 → 那部分是 0；$\phi$ 是非齊次的解 → 那部分是 $R\left(t\right)$。總和 $= R\left(t\right)$。

**為什麼是一般解**：$f$ 已經含 2 個任意常數，所以 $f + \phi$ 也含 2 個，對二階方程式來說就是一般解。

---

## 4. 解阻尼強制振動

### 4.1 Step 1：齊次方程式的一般解 = 阻尼振動

[▶ 17:47](https://youtu.be/2w2bKXkLR8Q?t=1067)

右邊為 0 的方程式就是上一回的阻尼振動，已經解過。依 $\omega_0^2 - \gamma^2$ 的正負分三種：

| 情形 | $f\left(t\right)$ |
|---|---|
| $\gamma < \omega_0$（狹義阻尼振動） | $Ae^{-\gamma t}\cos\left(\sqrt{\omega_0^2 - \gamma^2}\,t - \alpha\right)$ |
| $\gamma = \omega_0$（臨界阻尼） | $\left(Ct + D\right)e^{-\gamma t}$ |
| $\gamma > \omega_0$（過阻尼） | $a_1e^{-\lambda_1 t} + a_2e^{-\lambda_2 t}$ |

### 4.2 Step 2：用複數函數求特解

[▶ 20:31](https://youtu.be/2w2bKXkLR8Q?t=1231)

特解的求法是這回的新內容。線性方程式照樣用**複數函數 + 指數函數**：

$$
\frac{d^2z}{dt^2} + 2\gamma\frac{dz}{dt} + \omega_0^2 z = \frac{F}{m}e^{i\omega t}, \qquad x = \mathrm{Re}\,z
$$

**右邊怎麼換**（[▶ 22:00](https://youtu.be/2w2bKXkLR8Q?t=1320)）：

- 留著 $\frac{F}{m}\cos\omega t$ 不行：取虛部時右邊會變 0；而且為了用指數形式解，也需要指數形。
- $e^{i\omega t} = \cos\omega t + i\sin\omega t$，實部就是 $\cos\omega t$，所以 $\cos\omega t \to e^{i\omega t}$。
- 若外力是 $\sin\omega t$：$\mathrm{Re}\left(-ie^{i\omega t}\right) = \sin\omega t$，所以換成 $-ie^{i\omega t}$。

**猜解的形式**（[▶ 25:00](https://youtu.be/2w2bKXkLR8Q?t=1500)）：指數函數微分後仍是指數函數，只是把指數上的係數拉下來。右邊有 $e^{i\omega t}$，所以猜

$$
z = Ce^{i\omega t}
$$

注意 $C$ 是**複數**。

**代入**：每微分一次多一個 $i\omega$：

$$
C\left(-\omega^2 + 2i\gamma\omega + \omega_0^2\right)e^{i\omega t} = \frac{F}{m}e^{i\omega t}
$$

兩邊消去 $e^{i\omega t}$（$\omega$ 是外力給定的，只有 $C$ 未定）：

$$
C = \frac{F/m}{\omega_0^2 - \omega^2 + 2i\gamma\omega}
$$

**有理化**（分子分母同乘 $\omega_0^2 - \omega^2 - 2i\gamma\omega$）：

$$
C = \frac{\left(\omega_0^2 - \omega^2\right)\dfrac{F}{m}}{\left(\omega_0^2 - \omega^2\right)^2 + 4\gamma^2\omega^2} - i\,\frac{2\gamma\omega\,\dfrac{F}{m}}{\left(\omega_0^2 - \omega^2\right)^2 + 4\gamma^2\omega^2}
$$

### 4.3 把 $C$ 寫成極座標形式：振幅 $A$ 與相位差 $\delta$

[▶ 30:05](https://youtu.be/2w2bKXkLR8Q?t=1805)

直接用實部虛部乘上 $e^{i\omega t} = \cos\omega t + i\sin\omega t$ 再取實部會很亂。改把 $C$ 寫成指數形式，指數相乘 = 指數相加，取實部就很簡單。

虛部是負的，所以目標形式是

$$
C = Ae^{-i\delta} = A\cos\delta - iA\sin\delta
$$

在複數平面上：$A$ 是 $C$ 的長度（$A = \lvert C \rvert$），$\delta$ 是角度。比較實部、虛部：

$$
A\cos\delta = \frac{\left(\omega_0^2 - \omega^2\right)F/m}{\left(\omega_0^2 - \omega^2\right)^2 + 4\gamma^2\omega^2}, \qquad A\sin\delta = \frac{2\gamma\omega\,F/m}{\left(\omega_0^2 - \omega^2\right)^2 + 4\gamma^2\omega^2}
$$

所以（$A$ = $\sqrt{\text{實部}^2 + \text{虛部}^2}$；$\tan\delta$ = 虛部大小 / 實部，分母相同約掉）：

$$
A = \frac{F/m}{\sqrt{\left(\omega_0^2 - \omega^2\right)^2 + 4\gamma^2\omega^2}}, \qquad \tan\delta = \frac{2\gamma\omega}{\omega_0^2 - \omega^2}
$$

⚠️ 逐字稿缺字：$\tan\delta$ 的式子字幕念得很亂（「オ0のom0の22-OMの2のえ2GOMと」），上式依 $C$ 的實部與虛部之比還原。

> $A$、$\delta$ 由固有振動數 $\omega_0$、外力角頻率 $\omega$、阻力 $\gamma$、外力振幅 $F$、質量 $m$ 決定——模型給定時就完全確定，**不是任意常數**。

於是

$$
z = Ae^{-i\delta}e^{i\omega t} = Ae^{i\left(\omega t - \delta\right)}
$$

取實部，得到**特解**：

$$
\phi\left(t\right) = A\cos\left(\omega t - \delta\right)
$$

### 4.4 Step 3：一般解

[▶ 39:15](https://youtu.be/2w2bKXkLR8Q?t=2355)

$$
x\left(t\right) = f\left(t\right) + A\cos\left(\omega t - \delta\right)
$$

$f\left(t\right)$ 是 4.1 的阻尼振動（含 2 個任意常數）。數學上到此解完。

---

## 5. b) 解的性質：過渡狀態與定常狀態

[▶ 40:16](https://youtu.be/2w2bKXkLR8Q?t=2416)

**第一項 $f\left(t\right)$**：三種情形都含有因子 $e^{-\gamma t}$。時間比阻力的倒數 $1/\gamma$ 長得多時，$e^{-\gamma t} \to 0$ → **時間一久就消失**。

**第二項 $A\cos\left(\omega t - \delta\right)$**（[▶ 43:30](https://youtu.be/2w2bKXkLR8Q?t=2610)）：

1. 以**外力的角頻率 $\omega$** 振動（不是固有振動數）。
2. $A$、$\delta$ 不含任意常數 → **與初始條件無關**。這是一大特徵。
3. **永遠持續**：只要外力一直加著，它就一直存在。

所以第二項才是重要的；第一項只是一開始的過渡現象。

**圖**（[▶ 46:27](https://youtu.be/2w2bKXkLR8Q?t=2787)）：老師在黑板上畫了四條對齊的曲線：

1. 外力 $X = F\cos\omega t$（例如「這樣的地震來了」）。
2. $f\left(t\right)$：以狹義阻尼振動為例，以接近 $\omega_0$ 的頻率 $\sqrt{\omega_0^2 - \gamma^2}$ 振動、在 $e^{-\gamma t}$ 包絡線內衰減到 0。
3. $A\cos\left(\omega t - \delta\right)$：和外力同週期，但**相位落後 $\delta$**——外力最大的時刻，振動稍晚才達到最大。
4. 實際的解 $x = f + A\cos\left(\omega t - \delta\right)$（紅色）：一開始疊著阻尼振動，時間夠久後變成以外力頻率 $\omega$ 的振動。

**名稱**（[▶ 55:00](https://youtu.be/2w2bKXkLR8Q?t=3300)）：

- 阻尼振動還殘留的區域（大約 $t \lesssim 1/\gamma$）：**過渡狀態（過渡的状態，transient state）**。
- $t \gg 1/\gamma$，同樣的狀態週期性地持續：**定常狀態（定常状態，steady state）**。

> 開始加外力時會殘留一段阻尼振動；時間夠久後，運動由外力支配，以外力頻率持續振動，**和固有振動數無關**。外力最大時振動卻稍晚才最大，這個相位差 $\delta$ 是因為有阻力。

---

## 6. c) 定常狀態的振幅與角頻率的關係

[▶ 58:06](https://youtu.be/2w2bKXkLR8Q?t=3486)

$$
A\left(\omega\right) = \frac{F/m}{\sqrt{\left(\omega_0^2 - \omega^2\right)^2 + 4\gamma^2\omega^2}}
$$

- $A \propto F$：外力越大振幅越大，這是常識。
- **$A$ 依賴外力的角頻率 $\omega$**——這是非常重要的特徵，技術上到處都在利用（下一回講應用）。

### 6.1 先看極端情形

[▶ 59:00](https://youtu.be/2w2bKXkLR8Q?t=3540)

- **無阻力**（$\gamma = 0$）且 $\omega = \omega_0$：分母為 0 → $A = \infty$。用固有振動數去搖，振幅發散。
- $\omega$ **非常大**：分母越來越大 → $A \to 0$。頻率越高振幅越小。

### 6.2 微分求增減

[▶ 1:02:10](https://youtu.be/2w2bKXkLR8Q?t=3730)

函數形式複雜，只看特徵：求 $dA/d\omega$ 看增減。令 $D\left(\omega\right) = \left(\omega_0^2 - \omega^2\right)^2 + 4\gamma^2\omega^2$，$A = \frac{F}{m}D^{-1/2}$。（老師說中間計算自己做，只給結果。）

$$
\frac{dD}{d\omega} = 2\left(\omega_0^2 - \omega^2\right)\left(-2\omega\right) + 8\gamma^2\omega = -4\omega\left(\omega_0^2 - 2\gamma^2 - \omega^2\right)
$$

$$
\frac{dA}{d\omega} = -\frac{1}{2}\frac{F}{m}D^{-3/2}\frac{dD}{d\omega} = \frac{2\omega\left(\omega_0^2 - 2\gamma^2 - \omega^2\right)F/m}{\left[\left(\omega_0^2 - \omega^2\right)^2 + 4\gamma^2\omega^2\right]^{3/2}}
$$

要看 $\omega_0^2 - 2\gamma^2$ 的正負（能不能開根號）。

**情形 1：$\omega_0^2 - 2\gamma^2 > 0$，即 $\omega_0 > \sqrt{2}\gamma$（阻力小）**（[▶ 1:04:30](https://youtu.be/2w2bKXkLR8Q?t=3870)）

因式分解：

$$
\frac{dA}{d\omega} = \frac{2\omega\left(\sqrt{\omega_0^2 - 2\gamma^2} + \omega\right)\left(\sqrt{\omega_0^2 - 2\gamma^2} - \omega\right)F/m}{\left[\left(\omega_0^2 - \omega^2\right)^2 + 4\gamma^2\omega^2\right]^{3/2}}
$$

$\omega$ 是外力角頻率，只看 $\omega \ge 0$。$dA/d\omega = 0$ 在 $\omega = 0$ 與 $\omega = \sqrt{\omega_0^2 - 2\gamma^2}$。

| $\omega$ | $0$ | $\cdots$ | $\sqrt{\omega_0^2 - 2\gamma^2}$ | $\cdots$ | $\infty$ |
|---|---|---|---|---|---|
| $dA/d\omega$ | $0$ | $+$ | $0$ | $-$ | |
| $A$ | $\dfrac{F}{m\omega_0^2}$ | 增 | $\dfrac{F}{2m\gamma\sqrt{\omega_0^2 - \gamma^2}}$ | 減 | $0$ |

峰值的計算：$\omega^2 = \omega_0^2 - 2\gamma^2$ 時 $\omega_0^2 - \omega^2 = 2\gamma^2$，

$$
D = 4\gamma^4 + 4\gamma^2\left(\omega_0^2 - 2\gamma^2\right) = 4\gamma^2\left(\omega_0^2 - \gamma^2\right)
\quad \Longrightarrow \quad
A_{\max} = \frac{F}{2m\gamma\sqrt{\omega_0^2 - \gamma^2}}
$$

**情形 2：$\omega_0^2 - 2\gamma^2 \le 0$，即 $\omega_0 \le \sqrt{2}\gamma$（阻力大）**（[▶ 1:10:30](https://youtu.be/2w2bKXkLR8Q?t=4230)）

$$
\frac{dA}{d\omega} = -\frac{2\omega\left[\omega^2 + \left(2\gamma^2 - \omega_0^2\right)\right]F/m}{\left[\cdots\right]^{3/2}} \le 0
$$

方括號內為正，前面有負號 → **單調遞減**。

### 6.3 圖形與阻力的影響：振幅共振

[▶ 1:12:20](https://youtu.be/2w2bKXkLR8Q?t=4340)

兩種情形都從 $\omega = 0$、$A = F/\left(m\omega_0^2\right)$、**斜率 0（水平）**出發，$\omega \to \infty$ 時 $A \to 0$。

- **阻力大**（$\omega_0 \le \sqrt{2}\gamma$）：一路遞減，沒什麼趣味。非常難動的彈簧，用什麼頻率推都推不大。
- **阻力小**（$\omega_0 > \sqrt{2}\gamma$）：先增加，在 $\omega = \sqrt{\omega_0^2 - 2\gamma^2}$ 取得峰值，再遞減。峰的位置比 $\omega_0$ **稍微偏左**。

**改變阻力**（[▶ 1:17:12](https://youtu.be/2w2bKXkLR8Q?t=4632)）：

- $\gamma$ 變小 → 峰的位置向 $\omega_0$ 靠近（往右移），峰值 $A_{\max}$ 增大（分母有 $\gamma$）。
- $\gamma$ 變大 → 峰往左移、變低。
- $\gamma = 0$（完全無阻力）→ 峰的位置 = $\omega_0$，峰值 $\to \infty$（發散）。

**為什麼無阻力會發散**：有阻力時能量在阻力那裡損失；無阻力時能量不損失，外力卻一直供給能量，振幅就不斷變大。

這種在某頻率出現峰值的現象叫**振幅共振（振幅共振，amplitude resonance）**。

### 6.4 例子：地震、汽車、聲音

[▶ 1:20:30](https://youtu.be/2w2bKXkLR8Q?t=4830)

`【口頭】`

- **地震**：頻率和大樓固有振動數不同的地震搖得不太厲害；**接近固有振動數**的地震會讓大樓劇烈搖晃，最可怕。
- **汽車**：主要振動源是引擎。從後照鏡的角度看，它是被引擎的外力強制振動。後照鏡也有固有振動數；兩者相近就會劇烈振動，相差很遠就不太晃。所以設計汽車時，要避免任何部位的固有振動數接近引擎的振動數，否則到那個轉速就會劇烈振動——吵、也容易壞。
- **聲音**：兩個同音高的發聲體，敲響其中一個，聲波經空氣傳過去，對另一個施加強制振動；固有振動數相同就會跟著響，音高不同就不會。
- **微波爐**也利用這個現象，之後從能量的觀點再談。

---

## 7. 一頁速查表

**運動方程式**

$$
\ddot{x} + 2\gamma\dot{x} + \omega_0^2 x = \frac{F}{m}\cos\omega t
$$

**非齊次方程式的一般解** = 齊次一般解（含 2 個任意常數）+ 一個特解。關鍵一步：線性 ⇒ 代入可拆成 $f$ 部分（= 0）與 $\phi$ 部分（$= R$）。

**特解（複數法）**

1. $\cos\omega t \to e^{i\omega t}$（$\sin\omega t \to -ie^{i\omega t}$），猜 $z = Ce^{i\omega t}$。
2. $C = \dfrac{F/m}{\omega_0^2 - \omega^2 + 2i\gamma\omega} = Ae^{-i\delta}$。
3. $\phi = \mathrm{Re}\left[Ae^{i\left(\omega t - \delta\right)}\right] = A\cos\left(\omega t - \delta\right)$。

$$
A = \frac{F/m}{\sqrt{\left(\omega_0^2 - \omega^2\right)^2 + 4\gamma^2\omega^2}}, \qquad \tan\delta = \frac{2\gamma\omega}{\omega_0^2 - \omega^2}
$$

**解的性質**

- 齊次解含 $e^{-\gamma t}$ → $t \gg 1/\gamma$ 後消失（過渡狀態）。
- 特解：外力頻率 $\omega$、與初始條件無關、永遠持續（定常狀態）、相位落後 $\delta$。

**振幅的角頻率依賴**

$$
\frac{dA}{d\omega} = \frac{2\omega\left(\omega_0^2 - 2\gamma^2 - \omega^2\right)F/m}{\left[\left(\omega_0^2 - \omega^2\right)^2 + 4\gamma^2\omega^2\right]^{3/2}}
$$

| | 阻力小 $\omega_0 > \sqrt{2}\gamma$ | 阻力大 $\omega_0 \le \sqrt{2}\gamma$ |
|---|---|---|
| $A\left(0\right)$ | $F/\left(m\omega_0^2\right)$，斜率 0 | 同左 |
| 形狀 | 在 $\omega_r = \sqrt{\omega_0^2 - 2\gamma^2}$ 有峰 | 單調遞減 |
| 峰值 | $A_{\max} = \dfrac{F}{2m\gamma\sqrt{\omega_0^2 - \gamma^2}}$ | — |

$\gamma \to 0$：$\omega_r \to \omega_0$、$A_{\max} \to \infty$（振幅共振）。

---

## 8. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 非齊次方程式 = 齊次 + 特解 | 第 5 回 LCR 電路加交流電動勢（同形方程式） |
| $C = Ae^{-i\delta}$ 的極座標化 | 第 5 回複數阻抗、電流與電壓的相位差 |
| 振幅共振 | 第 5 回共振的應用；第 6 回吸收能量的頻率依賴、微波爐、NMR |
| 定常狀態 | 第 6 回定常狀態下的能量流 |

---

## 附：本集一句話總結

> **有阻力的強制振動 = 會消失的阻尼振動（過渡）+ 以外力頻率永遠持續的 $A\cos\left(\omega t - \delta\right)$（定常）；定常振幅 $A\left(\omega\right)$ 在阻力小時於 $\sqrt{\omega_0^2 - 2\gamma^2}$ 出現峰值，阻力越小峰越高越尖，這就是共振。**

---

*筆記依據前川覺「振動・波動論」第 4 回講義錄影逐字稿（YouTube 日語自動字幕，1:25:00）整理。板書影格因 YouTube 存取限制本次未核對。*
