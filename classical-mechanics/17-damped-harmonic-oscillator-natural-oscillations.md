---
course: 理論力學（一）（中興大學物理系，林立）
episode: 17
lecture: 6-1（一維簡諧振子之自然振盪）
date: —
video: https://youtu.be/0SVEybCctn4
notes: 課本 `Thornton & Marion` Ch. 3 §§3.1–3.2, 3.5 (pp. 99–101, 109–111)；Euler 公式推導所有三角恆等式為課堂補充
---

# 第 17 集 · 6-1：一維簡諧振子之自然振盪（阻尼三態與 Euler 公式妙用） [▶ 影片](https://youtu.be/0SVEybCctn4)

← 上一集：[16 補充說明與三個習題](16-supplements-and-three-problems.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[18](18-driven-oscillation-of-harmonic-oscillator.md) →

> **課程**：理論力學（一）（Classical Mechanics I），國立中興大學物理系 — 第 17 集
> **講者**：林立教授
> **來源**：YouTube 錄影逐字稿（56:41，whisper large-v3-turbo）＋ 黑板影格核對 ＋ 課本 `Thornton & Marion`（5th ed.）§§3.1–3.2, 3.5, pp. 99–101, 109–111
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【Q&A】` 學生主動提問與回答
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「一維簡諧振子」聽成「依偎剪邪正子／一維解邪證詞／伊北簡介騙子」、「自然振盪／驅迫振盪」聽成「自然正當／驅破症狀」、「齊次／非齊次」聽成「其次／非其次」、「阻尼／過阻尼／臨界阻尼／次阻尼」聽成「組迷／過阻瀰／靈界主名／零件主義／若阻尼／次數0」、「Wronskian」聽成「rounskine」、「實數／虛數／共軛複數」聽成「十數／複數／共惡負數／共和複數」、「量綱」聽成「量鋼」、「Euler 公式」聽成「Oiler／Ouler 公式」、「積化和差／和差化積」聽成「基化核差／核差化基」、「二項式係數 $C^3_k$」聽成「三取k／三曲二」、「衰減」聽成「衰竭／篩檢」。以下正文皆已依黑板影格還原，不再逐處標註。另外 `23:15–24:38`、`27:15–28:57`、`33:00–35:49` 與 `48:50–49:26` 為擦黑板或停頓空檔，字幕出現雜訊幻覺，略過。

> 正式進入課本第三章《一維簡諧振子》。本集先從穩定平衡點附近的泰勒展開解釋為何簡諧振盪遍布自然界，再寫出含線性阻尼與外力的標準二階線性常微分方程 $\ddot{x} + 2\beta\dot{x} + \omega_0^2 x = 0 \text{ 或 } A_{\text{外}}\left(t\right)$、複習齊次／非齊次線性疊加性並以「同乘 $\dot{x}$」確認阻尼的能量耗散。主體透過特徵方程 $\lambda^2 + 2\beta\lambda + \omega_0^2 = 0$ 完整解出**自然振盪（齊次解）的三種阻尼狀態**：過阻尼（$\beta > \omega_0$）、臨界阻尼（$\beta = \omega_0$）與次阻尼（$0 \le \beta < \omega_0$），示範如何要求 $C_2 = C_1^*$ 還原古典實數解（並穿插用 Euler 公式秒推全部三角恆等式的實用技巧），最後統整阻尼的兩大物理效應：**製造衰減、殺掉振盪**。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 為何自然界到處都是簡諧振盪？](#1-為何自然界到處都是簡諧振盪)
- [2. 一維簡諧振子的運動方程、線性疊加與能量耗散](#2-一維簡諧振子的運動方程線性疊加與能量耗散)
  - [2.1 自然振盪（齊次）與驅迫振盪（非齊次）](#21-自然振盪齊次與驅迫振盪非齊次)
  - [2.2 線性疊加原理與函數的線性獨立](#22-線性疊加原理與函數的線性獨立)
  - [2.3 檢驗阻尼造成的能量耗散](#23-檢驗阻尼造成的能量耗散)
- [3. 自然振盪求解：特徵方程與三種阻尼狀態](#3-自然振盪求解特徵方程與三種阻尼狀態)
  - [3.1 情況一：過阻尼（Overdamping）](#31-情況一過阻尼overdamping)
  - [3.2 情況二：臨界阻尼（Critical Damping）](#32-情況二臨界阻尼critical-damping)
  - [3.3 情況三：次阻尼（Underdamping）與實數解還原](#33-情況三次阻尼underdamping與實數解還原)
- [4. 課堂補充：用 Euler 公式免背所有三角恆等式](#4-課堂補充用-euler-公式免背所有三角恆等式)
- [5. 總結比較：阻尼的兩大物理效應](#5-總結比較阻尼的兩大物理效應)
- [6. 一頁速查表](#6-一頁速查表)
- [7. 與後續集數的連結](#7-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本（Thornton & Marion 5th ed.） |
|---|---|---|
| 穩定平衡點小振幅泰勒展開 $\Rightarrow$ 簡諧振盪 | [▶ 00:00](https://youtu.be/0SVEybCctn4?t=0) | §3.2 (pp. 100–101) |
| 運動方程 $\ddot{x} + 2\beta\dot{x} + \omega_0^2 x = 0 / A_{\text{外}}\left(t\right)$ 與線性疊加 | [▶ 03:41](https://youtu.be/0SVEybCctn4?t=221) | §§3.2, 3.5 Eqs. (3.34)–(3.35) (pp. 100, 109) |
| 同乘 $\dot{x}$ 檢驗阻尼能量耗散 | [▶ 11:28](https://youtu.be/0SVEybCctn4?t=688) | §3.5 p. 111（文字敘述） |
| 特徵方程與情況一（過阻尼）、情況二（臨界阻尼） | [▶ 15:46](https://youtu.be/0SVEybCctn4?t=946) | §3.5 Eqs. (3.36)–(3.37) (pp. 109–110) |
| 情況三（次阻尼）：共軛複係數還原實數通解 | [▶ 26:44](https://youtu.be/0SVEybCctn4?t=1604) | §3.5 Eqs. (3.38)–(3.40) (pp. 109–110) |
| Euler 公式推導和角、積化和差、倍角與半角公式 | [▶ 39:30](https://youtu.be/0SVEybCctn4?t=2370) | 【口頭】數學技巧補充 |
| 三種阻尼狀態總比較：製造衰減、殺掉振盪 | [▶ 51:34](https://youtu.be/0SVEybCctn4?t=3094) | §3.5 Fig. 3-6 (p. 110) |

---

## 1. 為何自然界到處都是簡諧振盪？

[▶ 00:00](https://youtu.be/0SVEybCctn4?t=0)

任何一個質點在保守力勢能 $U\left(x\right)$（行為良好、可無限次微分）的**穩定平衡點 $x_0$ 附近做小振幅運動**時，都會近似成一維簡諧振盪！

將 $U\left(x\right)$ 在穩定平衡點 $x_0$ 處作泰勒展開：

$$
U\left(x\right) = U\left(x_0\right) + \underbrace{\left.\frac{dU}{dx}\right|_{x=x_0}}_{= 0}\left(x - x_0\right) + \frac{1}{2!}\underbrace{\left.\frac{d^2U}{dx^2}\right|_{x=x_0}}_{> 0}\left(x - x_0\right)^2 + \cdots
$$

1. $x_0$ 為平衡點 $\implies U'\left(x_0\right) = 0$；穩定平衡點（一般情形）$\implies k \equiv U''\left(x_0\right) > 0$。
2. 小振幅運動時 $\left|x - x_0\right|$ 極小，三階以上高階項可忽略。
3. 勢能絕對值無物理意義，令 $U\left(x_0\right) = 0$；再將 $x$ 軸原點平移至 $x_0$，得近似勢能 $U\left(x\right) \approx \frac{1}{2}kx^2$（其中 $k > 0$）。

代入牛頓第二定律 $m\ddot{x} = -\frac{dU}{dx} = -kx$，兩邊除以 $m$：

$$
\ddot{x} = -\frac{k}{m}x = -\left(\sqrt{\frac{k}{m}}\right)^2 x
$$

解為 $x\left(t\right) = A\cos\omega_0 t + B\sin\omega_0 t$，立即看清這個正數 $k = U''\left(x_0\right)$ 的物理意義：

$$
\omega_0 \equiv \sqrt{\frac{k}{m}} > 0 \quad\Longleftrightarrow\quad k = m\omega_0^2
$$

其中 $\omega_0$ 稱為該振子的**自然振盪角頻率（natural angular frequency）**。這正是簡諧振盪在物理學中無所不在的根本原因。

---

## 2. 一維簡諧振子的運動方程、線性疊加與能量耗散

### 2.1 自然振盪（齊次）與驅迫振盪（非齊次）

[▶ 03:41](https://youtu.be/0SVEybCctn4?t=221)

考慮一般的一維簡諧振子，除回復力 $-kx$（$k = m\omega_0^2 > 0$）外，還受到與速度一次方成正比、方向相反的線性阻尼力 $-\alpha\dot{x}$（$\alpha \ge 0$），以及可能存在的外加驅迫力 $F_{\text{外}}\left(t\right)$：

$$
m\ddot{x} = -kx - \alpha\dot{x} \quad \left(+ F_{\text{外}}\left(t\right)\right)
$$

兩邊除以 $m$ 並移項整理為標準形：

$$
\ddot{x} + 2\beta\dot{x} + \omega_0^2 x = \begin{cases}
0 & \text{（無外力：自然振盪，齊次線性二階常微分方程）} \\
A_{\text{外}}\left(t\right) \equiv \dfrac{1}{m}F_{\text{外}}\left(t\right) & \text{（有外力：驅迫振盪，非齊次線性二階常微分方程）}
\end{cases}
$$

其中參數定義為（**量綱檢查**，[▶ 37:23](https://youtu.be/0SVEybCctn4?t=2243)：$\omega_0$ 與 $\beta$ 的量綱皆為 $\left[\text{時間}\right]^{-1}$）：

$$
\beta \equiv \frac{\alpha}{2m} \ge 0 \quad\text{（阻尼係數）}, \qquad \omega_0 \equiv \sqrt{\frac{k}{m}} > 0 \quad\text{（自然振盪角頻率）}
$$

> 【課本補充】`Thornton & Marion` §3.5 Eqs. (3.34)–(3.35) (p. 109) 把阻力係數記為 $b$（即 $-b\dot{x}$、$\beta = b/\left(2m\right)$），林立教授記為 $\alpha$（$\beta = \alpha/\left(2m\right)$），兩者定義的 $\beta$ 完全相同。

### 2.2 線性疊加原理與函數的線性獨立

[▶ 09:55](https://youtu.be/0SVEybCctn4?t=595) 與 [▶ 13:02](https://youtu.be/0SVEybCctn4?t=782)

1. **齊次方程的線性疊加性**：若 $x_1\left(t\right), x_2\left(t\right)$ 均為齊次方程之解，則對任意實常數 $c_1, c_2$，$c_1 x_1\left(t\right) + c_2 x_2\left(t\right)$ 亦為解。
2. **非齊次方程的線性疊加性**：若 $x_1\left(t\right)$ 為對應外力 $A_1\left(t\right)$ 之解、$x_2\left(t\right)$ 為對應外力 $A_2\left(t\right)$ 之解，則 $c_1 x_1\left(t\right) + c_2 x_2\left(t\right)$ 為對應外力 $c_1 A_1\left(t\right) + c_2 A_2\left(t\right)$ 之解（直接代回原方程即可驗證）。
3. **為何「線性獨立」這個向量概念能用在函數上？**（[▶ 14:06](https://youtu.be/0SVEybCctn4?t=846)）【口頭】三維向量可排成 $3 \times 1$ 行矩陣，$N$ 維向量可排成 $N \times 1$ 行矩陣；一個連續函數可看成把每個自變數點上的函數值排成的「$\infty \times 1$ 行矩陣」，因此函數空間本質上就是無窮維向量空間（物理數學一以 **Wronskian** 判別兩函數是否線性獨立）。二階齊次線性 ODE 的通解就是兩個線性獨立解的線性組合。

### 2.3 檢驗阻尼造成的能量耗散

[▶ 11:28](https://youtu.be/0SVEybCctn4?t=688)

先對無外力方程 $m\ddot{x} + \alpha\dot{x} + kx = 0$（即 $\ddot{x} + 2\beta\dot{x} + \omega_0^2 x = 0$ 乘回 $m$）兩邊同乘 $\dot{x}$：

$$
m\dot{x}\ddot{x} + kx\dot{x} = -\alpha\dot{x}^2 \quad\Longrightarrow\quad \frac{d}{dt}\left(\frac{1}{2}m\dot{x}^2 + \frac{1}{2}kx^2\right) = -\alpha\dot{x}^2 \le 0
$$

- 此處採用忽略施力者動能的近似能量守恆表述；只要有阻尼（$\alpha > 0$），總機械能隨時間耗散（轉為熱能，全宇宙總能量依然守恆）；
- 僅在無阻尼特例（$\alpha = 0 \Leftrightarrow \beta = 0$）時機械能嚴格守恆。

---

## 3. 自然振盪求解：特徵方程與三種阻尼狀態

[▶ 15:46](https://youtu.be/0SVEybCctn4?t=946)

對齊次方程 $\ddot{x} + 2\beta\dot{x} + \omega_0^2 x = 0$ 代入指數猜解 $x\left(t\right) = e^{\lambda t}$：

$$
\left(\lambda^2 + 2\beta\lambda + \omega_0^2\right)e^{\lambda t} = 0
$$

因 $e^{\lambda t} \ne 0$，得特徵方程 $\lambda^2 + 2\beta\lambda + \omega_0^2 = 0$，由公式解得兩根：

$$
\lambda = \frac{-2\beta \pm \sqrt{4\beta^2 - 4\omega_0^2}}{2} = -\beta \pm \sqrt{\beta^2 - \omega_0^2}
$$

依 $\beta$ 與 $\omega_0$ 的大小關係分成三種情況：

### 3.1 情況一：過阻尼（Overdamping）

[▶ 16:47](https://youtu.be/0SVEybCctn4?t=1007)（註：老師起初在黑板寫「強阻尼」，於 [▶ 52:34](https://youtu.be/0SVEybCctn4?t=3154) 更正為「**過阻尼**」，「強阻尼」專指 $\beta \gg \omega_0$。）

條件：$\beta > \omega_0 > 0$。根號內 $\beta^2 - \omega_0^2 > 0$，得到**兩個相異負實根**（因 $\sqrt{\beta^2 - \omega_0^2} < \beta$，故 $-\beta + \sqrt{\beta^2 - \omega_0^2}$ 仍嚴格小於 $0$，絕不會暴漲！）。通解為：

$$
x\left(t\right) = C_1\,e^{-\beta t}\,e^{+\sqrt{\beta^2 - \omega_0^2}\,t} + C_2\,e^{-\beta t}\,e^{-\sqrt{\beta^2 - \omega_0^2}\,t}
$$

其中實常數 $C_1, C_2$ 由初始位置 $x\left(0\right)$ 與初始速度 $\dot{x}\left(0\right)$ 唯一決定。
- **長時間行為**：兩項皆為純指數衰減，完全沒有振盪；當 $t$ 足夠大（且 $C_1 \ne 0$）時，衰減較慢的第一項主導，最終 $x\left(t\right) \to 0$。
- 【Q&A】[▶ 21:40](https://youtu.be/0SVEybCctn4?t=1300) 同學問：若初速度為正且很大，過阻尼一開始 $x\left(t\right)$ 不是仍會往正向增加一小段嗎？老師回答：這裡說的「純衰減」是指 $t \to \infty$ 時振幅大小 $\left|x\left(t\right)\right| \to 0$ 且不反覆來回振盪，不論初始正負偏移方向。

### 3.2 情況二：臨界阻尼（Critical Damping）

[▶ 24:39](https://youtu.be/0SVEybCctn4?t=1479)

條件：$\beta = \omega_0 > 0$。特徵方程出現**二重根** $\lambda = -\beta = -\omega_0$，第一個線性獨立解為 $e^{-\omega_0 t}$；由物理數學一（降階法）知第二個線性獨立解為 $t\,e^{-\omega_0 t}$，通解為：

$$
x\left(t\right) = \left(C_1 + C_2 t\right)e^{-\beta t} = \left(C_1 + C_2 t\right)e^{-\omega_0 t}
$$

- **運動特徵**：無振盪，最終由指數項主導衰減回零；【口頭】課堂黑板註記「若 $C_2 \ne 0$，則 $\left|x\left(t\right)\right|$ 會先上升再下降」（老師形容為「振盪被殺掉後留下一點點屍體遺跡」）。

> 以下**不是逐字稿內容**，是依導數嚴格補充的條件：$\dot{x}\left(t\right) = \left(C_2 - \omega_0 C_1 - \omega_0 C_2 t\right)e^{-\omega_0 t}$。因此僅 $C_2 \ne 0$ 並不保證先升後降——設 $x\left(0\right) = C_1 > 0$，必須滿足 $C_2 > \omega_0 C_1$（即初速 $\dot{x}\left(0\right) > 0$ 往外）才會先上升再下降；例如自靜止釋放時 $\dot{x}\left(0\right) = 0 \implies C_2 = \omega_0 C_1 \ne 0$，此時 $x\left(t\right)$ 單調遞減。

### 3.3 情況三：次阻尼（Underdamping）與實數解還原

[▶ 26:44](https://youtu.be/0SVEybCctn4?t=1604) 與 [▶ 35:50](https://youtu.be/0SVEybCctn4?t=2150)（註：老師起初口誤稱「弱阻尼」，於 [▶ 29:29](https://youtu.be/0SVEybCctn4?t=1769) 更正為「**次阻尼**」，「弱阻尼」專指 $\beta \ll \omega_0$。）

條件：$0 \le \beta < \omega_0$。根號內為負，特徵根為一對**共軛複數根**：

$$
\lambda = -\beta \pm i\sqrt{\omega_0^2 - \beta^2} = -\beta \pm i\omega_1, \qquad \text{其中 } \omega_1 \equiv \sqrt{\omega_0^2 - \beta^2} \le \omega_0 \text{（}\beta > 0\text{ 時嚴格小於 }\omega_0\text{）}
$$

形式通解為：

$$
x\left(t\right) = e^{-\beta t}\left(C_1\,e^{+i\omega_1 t} + C_2\,e^{-i\omega_1 t}\right)
$$

**關鍵處理：如何確保古典位移 $x\left(t\right)$ 是實數值函數？**（[▶ 31:05](https://youtu.be/0SVEybCctn4?t=1865)）
- 先允許 $C_1, C_2$ 取複數值；
- 因為 $e^{+i\omega_1 t}$ 與 $e^{-i\omega_1 t}$ 互為共軛複數，只要令 **$C_2 = C_1^*$**（互為共軛複數），整個第一項與第二項便互為共軛複數，兩者相加必等於第一項實部的 $2$ 倍，保證 $x\left(t\right) \in \mathbb{R}$！

設 $C_1 = C_R + i C_I$、$C_2 = C_R - i C_I$（$C_R, C_I \in \mathbb{R}$），套用 Euler 公式 $e^{\pm i\omega_1 t} = \cos\omega_1 t \pm i\sin\omega_1 t$ 展開：

$$
\begin{aligned}
x\left(t\right)
&= e^{-\beta t}\left[\left(C_R + i C_I\right)\left(\cos\omega_1 t + i\sin\omega_1 t\right) + \left(C_R - i C_I\right)\left(\cos\omega_1 t - i\sin\omega_1 t\right)\right] \\
&= 2\,e^{-\beta t}\left(C_R\cos\omega_1 t - C_I\sin\omega_1 t\right)
\end{aligned}
$$

虛部精準相消！由於 $C_R, C_I$ 尚未由初始條件解出，可直接把常數 $2$ 與負號吸收進待定實常數中並重新命名為 $C_1, C_2 \in \mathbb{R}$（[▶ 38:26](https://youtu.be/0SVEybCctn4?t=2306)、[▶ 51:34](https://youtu.be/0SVEybCctn4?t=3094)）：

$$
\boxed{x\left(t\right) = e^{-\beta t}\left(C_1\cos\omega_1 t + C_2\sin\omega_1 t\right), \qquad \omega_1 \equiv \sqrt{\omega_0^2 - \beta^2}}
$$

（對應 `Thornton & Marion` §3.5 Eq. (3.40), p. 110 的振幅相位寫法 $x\left(t\right) = A e^{-\beta t}\cos\left(\omega_1 t - \delta\right)$。）

---

## 4. 課堂補充：用 Euler 公式免背所有三角恆等式

[▶ 39:30](https://youtu.be/0SVEybCctn4?t=2370)

【口頭】趁著推導次阻尼用到 Euler 公式 $e^{i\theta} = \cos\theta + i\sin\theta$，老師示範如何從這一條公式當場推出所有中學三角函數恆等式，考試完全不必死背：

1. **和角與差角公式**：展開 $e^{i\left(\alpha+\beta\right)} = e^{i\alpha}e^{i\beta}$：
   $$
   \cos\left(\alpha+\beta\right) + i\sin\left(\alpha+\beta\right)
   = \left(\cos\alpha\cos\beta - \sin\alpha\sin\beta\right) + i\left(\sin\alpha\cos\beta + \cos\alpha\sin\beta\right)
   $$
   比較實部與虛部立得 $\cos\left(\alpha+\beta\right)$ 與 $\sin\left(\alpha+\beta\right)$；再以 $-\beta$ 取代 $\beta$（利用 $\cos$ 偶函數、$\sin$ 奇函數）即得差角公式。
2. **積化和差公式**（[▶ 43:30](https://youtu.be/0SVEybCctn4?t=2610)）：把 $\cos\left(\alpha+\beta\right)$ 與 $\cos\left(\alpha-\beta\right)$ 兩式相加除以 $2$ 得 $\cos\alpha\cos\beta = \frac{1}{2}\left[\cos\left(\alpha+\beta\right)+\cos\left(\alpha-\beta\right)\right]$；下式減上式除以 $2$ 得 $\sin\alpha\sin\beta = \frac{1}{2}\left[\cos\left(\alpha-\beta\right)-\cos\left(\alpha+\beta\right)\right]$。
3. **二倍角與半角公式**（[▶ 45:04](https://youtu.be/0SVEybCctn4?t=2704)）：在和角公式中令 $\beta = \alpha$ 得 $\sin 2\alpha = 2\sin\alpha\cos\alpha$ 與 $\cos 2\alpha = \cos^2\alpha - \sin^2\alpha = 1 - 2\sin^2\alpha = 2\cos^2\alpha - 1$；反解即得半角公式 $\cos^2\alpha = \frac{1}{2}\left(1 + \cos 2\alpha\right)$。
4. **三倍角與 $n$ 倍角公式**（[▶ 46:34](https://youtu.be/0SVEybCctn4?t=2794)）：利用 $e^{in\alpha} = \left(e^{i\alpha}\right)^n = \left(\cos\alpha + i\sin\alpha\right)^n$ 搭配二項式展開（$n = 3$ 係數 $1, 3, 3, 1$；$n = 4$ 係數 $1, 4, 6, 4, 1$；$n = 5$ 係數 $1, 5, 10, 10, 5, 1$），比較實部與虛部即可瞬間寫出任意倍角公式。

---

## 5. 總結比較：阻尼的兩大物理效應

[▶ 51:34](https://youtu.be/0SVEybCctn4?t=3094)

把阻尼係數 $\beta$ 從 $0$ 連續調大（$\beta = 0 \to \text{次阻尼} \to \omega_0\text{ 臨界} \to \text{過阻尼}$），清楚展現阻尼的兩大核心物理效應：

1. **製造衰減（必然發生）**：只要 $\beta > 0$，通解一律帶衰減因子 $e^{-\beta t}$（在過阻尼時兩根皆負實根），振幅最終趨近於零。
2. **殺掉振盪（由弱變強，在 $\beta = \omega_0$ 完全殺死）**：
   - **無阻尼（$\beta = 0$）**：以自然角頻率 $\omega_0$ 永恆簡諧振盪；
   - **次阻尼（$0 < \beta < \omega_0$）**：阻尼想殺掉振盪但力道還不夠，只能把振盪角頻率壓低為 $\omega_1 = \sqrt{\omega_0^2 - \beta^2} < \omega_0$，呈現**一面振盪、一面指數衰減**；
   - **臨界阻尼（$\beta = \omega_0$）**：角頻率降至 $\omega_1 = 0$，阻尼**剛剛好足以殺掉振盪**（不再來回振盪，視初始條件因 $t\,e^{-\omega_0 t}$ 項可能先微升再下降）；
   - **過阻尼（$\beta > \omega_0$）**：振盪徹底消失，一路純衰減回平衡點。

---

## 6. 一頁速查表

| 概念 / 狀態 | 條件與公式 | 關鍵推導 / 物理特徵 |
|---|---|---|
| 簡諧振盪普適性 | $U\left(x\right) \approx \frac{1}{2}U''\left(x_0\right)\left(x - x_0\right)^2$，$k = m\omega_0^2$ | 任何勢能在穩定平衡點附近小振幅展開之二階項 |
| 標準運動方程 | $\ddot{x} + 2\beta\dot{x} + \omega_0^2 x = 0 \text{ 或 } A_{\text{外}}\left(t\right)$ | $\beta = \alpha/\left(2m\right) \ge 0$、$\omega_0 = \sqrt{k/m} > 0$（量綱皆 $\text{T}^{-1}$） |
| 阻尼能量耗散 | $\frac{d}{dt}\left(\frac{1}{2}m\dot{x}^2 + \frac{1}{2}kx^2\right) = -\alpha\dot{x}^2 \le 0$ | 運動方程同乘 $\dot{x}$ 湊全微分 |
| 特徵方程與兩根 | $\lambda^2 + 2\beta\lambda + \omega_0^2 = 0 \Rightarrow \lambda = -\beta \pm \sqrt{\beta^2 - \omega_0^2}$ | 代入猜解 $x\left(t\right) = e^{\lambda t}$ |
| 過阻尼（Overdamping） | $\beta > \omega_0$：$x = e^{-\beta t}\left(C_1 e^{\sqrt{\beta^2-\omega_0^2}t} + C_2 e^{-\sqrt{\beta^2-\omega_0^2}t}\right)$ | 兩相異負實根；無振盪、純衰減 |
| 臨界阻尼（Critical） | $\beta = \omega_0$：$x = \left(C_1 + C_2 t\right)e^{-\omega_0 t}$ | 二重負實根；剛好殺掉振盪（視初始條件可能先微升後降） |
| 次阻尼（Underdamping） | $0 \le \beta < \omega_0$：$x = e^{-\beta t}\left(C_1\cos\omega_1 t + C_2\sin\omega_1 t\right)$ | 共軛複根令 $C_2 = C_1^*$ 還原實數解；$\omega_1 = \sqrt{\omega_0^2 - \beta^2} \le \omega_0$，邊振盪邊衰減 |

---

## 7. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 齊次通解（自然振盪）＋非齊次線性疊加 | 第 18–19 集（6-2、6-3）：加上週期外力 $A_{\text{外}}\left(t\right)$，以**複數值表示法**解驅迫振盪 |
| Euler 公式 $e^{i\omega t}$ 的複數操作 | 第 18–22 集（6-2 ~ 7-3）：複數值表示法、穩態振幅、共振與品質因子 $Q$ |
| 穩定平衡點小振幅展開 $\omega_0 = \sqrt{U''\left(x_0\right)/m}$ | 第 98 集（理論力學二 16-3）：多自由度系統的小振幅振盪（簡正模） |

---

## 附：本集一句話總結

> **任何穩定平衡點附近的小振幅運動皆近似為簡諧振盪；含線性阻尼的自然振盪由特徵根 $\lambda = -\beta \pm \sqrt{\beta^2 - \omega_0^2}$ 分為次阻尼（頻率降為 $\omega_1 = \sqrt{\omega_0^2-\beta^2}$ 且邊振盪邊衰減）、臨界阻尼與過阻尼三態，具體展現阻尼「製造衰減、殺掉振盪」的兩大效應。**

---

*筆記依據林立教授「理論力學（一）」6-1 錄影逐字稿（whisper large-v3-turbo，56:41）、黑板影格與 `Thornton & Marion`（5th ed.）§§3.1–3.2, 3.5 整理。*
