---
course: 理論力學（一）（中興大學物理系，林立）
episode: 19
lecture: 6-3（一維簡諧振子之驅迫振盪，續）
date: —
video: https://youtu.be/suBQCs6o0IA
notes: 課本 `Thornton & Marion` Ch. 3 §§3.6, 3.8 (pp. 119, 126–129)；複數值表示法、非週期外力 Fourier／Laplace 變換路線與一週期平均輸入功率推導為課堂核心
---

# 第 19 集 · 6-3：驅迫振盪的複數值表示法、一般外力展開與一週期平均功率 [▶ 影片](https://youtu.be/suBQCs6o0IA)

← 上一集：[18 一維簡諧振子之驅迫振盪](18-driven-oscillation-of-harmonic-oscillator.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[20](20-resonance.md) →

> **課程**：理論力學（一）（Classical Mechanics I），國立中興大學物理系 — 第 19 集
> **講者**：林立教授
> **來源**：YouTube 錄影逐字稿（49:19，whisper large-v3-turbo）＋ 黑板影格核對 ＋ 課本 `Thornton & Marion`（5th ed.）§§3.6, 3.8
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課堂討論】` 講者問、學生答
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「複數值表示法」聽成「複数表示／複述證釋放」、「實部／虛部」聽成「實步／石布／虛步／dimensionary part」、「相位差」聽成「上位差／相偉差／向位差」、「$\phi$」聽成「V／C／B」、「齊次／非齊次」聽成「其次／非其次」、「線性疊加」聽成「線性結張／線性連渣」、「傅立葉級數／變換」聽成「負列極數／複利液變換／弧力頁變換」、「拉普拉斯變換」聽成「朗普拉斯變換／Noblast 變換」、「$\tilde{A}\left(\omega\right)$」聽成「A Theta of Omega」、「暫態／穩態」聽成「戰態／穩太」、「被積函數」聽成「貝積函數」、「積化和差／和差化積」聽成「激化核差／核差化激」、「做功／正功／負功」聽成「做工／正公／負公」。以下正文皆已依黑板影格還原，不再逐處標註。另外 `27:17–28:46`、`33:15–34:34` 與 `42:40–44:13` 為擦黑板與停頓空檔，字幕出現雜訊幻覺，略過。

> 這一集承接上一集未完的複數值表示法，完整推導單頻簡諧外力下的穩態特解（迅速還原與課本完全相同的振幅與相位差 $\phi$），接著系統性展示如何憑藉**非齊次線性疊加性**一路將解法推廣到**多頻疊加（含 $\sin\omega t$ 的虛部解法）、任意週期外力（Fourier 級數）、非週期外力（Fourier 變換）以及無 Fourier 變換之外力（Laplace 變換）**；後半段回到單頻驅迫振盪的能量平衡，推導外力在穩態下**一個驅迫週期 $T = 2\pi/\omega$ 內的時間平均輸入功率 $\overline{P_{\text{外}}}$**，確認正功平均大於零以彌補阻尼耗散，為下一集《共振》鋪路。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 複數值表示法求解單頻驅迫特解](#1-複數值表示法求解單頻驅迫特解)
  - [1.1 合法使用的兩項前提條件](#11-合法使用的兩項前提條件)
  - [1.2 代入複數猜解與取實部還原](#12-代入複數猜解與取實部還原)
- [2. 一般外力驅迫的推廣路線（線性疊加性）](#2-一般外力驅迫的推廣路線線性疊加性)
  - [2.1 多頻簡諧外力與正弦外力（兩種解法）](#21-多頻簡諧外力與正弦外力兩種解法)
  - [2.2 任意週期外力：Fourier 級數展開](#22-任意週期外力fourier-級數展開)
  - [2.3 任意非週期外力：Fourier 變換與 Laplace 變換](#23-任意非週期外力fourier-變換與-laplace-變換)
- [3. 驅迫振盪的能量平衡與一週期時間平均功率](#3-驅迫振盪的能量平衡與一週期時間平均功率)
  - [3.1 能量方程與外力瞬時功率](#31-能量方程與外力瞬時功率)
  - [3.2 一個驅迫週期的時間平均計算](#32-一個驅迫週期的時間平均計算)
- [4. 一頁速查表](#4-一頁速查表)
- [5. 與後續集數的連結](#5-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本（Thornton & Marion 5th ed.） |
|---|---|---|
| 複數值表示法前提條件與完整推導特解 $x_{\text{特}}\left(t\right)$ | [▶ 00:00](https://youtu.be/suBQCs6o0IA?t=0) | 課堂補充（對照 §3.6 Eq. (3.60), p. 119） |
| 多頻外力疊加、正弦外力（相位移動法 vs. 虛部法） | [▶ 08:53](https://youtu.be/suBQCs6o0IA?t=533) | §3.8 疊加概念 |
| 任意週期外力（Fourier 級數）與非週期外力（Fourier／Laplace 變換） | [▶ 15:09](https://youtu.be/suBQCs6o0IA?t=909) | §3.8 (pp. 126–129)（Fourier 級數）＋課堂補充 |
| 驅迫振盪能量方程與外力瞬時做功功率 | [▶ 31:00](https://youtu.be/suBQCs6o0IA?t=1860) | 課堂補充 |
| 穩態下一個驅迫週期 $2\pi/\omega$ 的時間平均功率 $\overline{P_{\text{外}}}$ | [▶ 37:15](https://youtu.be/suBQCs6o0IA?t=2235) | 課堂補充（為第 20 集共振鋪路） |

---

## 1. 複數值表示法求解單頻驅迫特解

[▶ 00:00](https://youtu.be/suBQCs6o0IA?t=0)

### 1.1 合法使用的兩項前提條件

上一集已將實數方程 $\ddot{x} + 2\beta\dot{x} + \omega_0^2 x = A_0\cos\omega t$ 視為複數方程 $\ddot{z} + 2\beta\dot{z} + \omega_0^2 z = A_0 e^{-i\omega t}$ 的實部（$x\left(t\right) = \operatorname{Re}\,z\left(t\right)$）。老師再次強調此撇步**不可盲目亂用**，之所以在此合法，全賴兩項前提同時成立：

1. **取實部與時間微分可交換順序**：$\frac{d}{dt}\left(\operatorname{Re}\,z\right) = \operatorname{Re}\left(\frac{dz}{dt}\right)$、$\frac{d^2}{dt^2}\left(\operatorname{Re}\,z\right) = \operatorname{Re}\left(\frac{d^2z}{dt^2}\right)$；
2. **所有係數皆為實數**：$2\beta, \omega_0^2, A_0 \in \mathbb{R}$，故先取實部再乘實數常數，與先乘實數常數再取實部完全等價。

只要兩項條件成立，便可將「取實部」推遲到最後一步，先解複數方程。

### 1.2 代入複數猜解與取實部還原

[▶ 03:08](https://youtu.be/suBQCs6o0IA?t=188)

因等號右邊含 $e^{-i\omega t}$，對 $t$ 微分一次帶下 $-i\omega$、微分兩次帶下 $\left(-i\omega\right)^2 = -\omega^2$，故設複數猜解（**允許振幅 $z_0$ 取複數值**，相位差便自動藏在 $z_0$ 的幅角中）：

$$
z\left(t\right) = z_0 e^{-i\omega t}
$$

代入 $\ddot{z} + 2\beta\dot{z} + \omega_0^2 z = A_0 e^{-i\omega t}$：

$$
\left(-\omega^2 - i\,2\omega\beta + \omega_0^2\right)z_0 e^{-i\omega t} = A_0 e^{-i\omega t}
$$

消去恆不為零的 $e^{-i\omega t}$，立得複數振幅 $z_0$：

$$
z_0 = \frac{A_0}{\left(\omega_0^2 - \omega^2\right) - i\,2\omega\beta}
$$

將分母複數寫成極式（提出模長 $\sqrt{\left(\omega_0^2 - \omega^2\right)^2 + 4\omega^2\beta^2}$，[▶ 05:45](https://youtu.be/suBQCs6o0IA?t=345)）：

$$
\begin{aligned}
\left(\omega_0^2 - \omega^2\right) + i\left(-2\omega\beta\right)
&= \sqrt{\left(\omega_0^2 - \omega^2\right)^2 + 4\omega^2\beta^2}\left(\frac{\omega_0^2 - \omega^2}{\sqrt{\cdots}} - i\frac{2\omega\beta}{\sqrt{\cdots}}\right) \\
&= \sqrt{\left(\omega_0^2 - \omega^2\right)^2 + 4\omega^2\beta^2}\left(\cos\phi - i\sin\phi\right) \\
&= \sqrt{\left(\omega_0^2 - \omega^2\right)^2 + 4\omega^2\beta^2}\,e^{-i\phi}
\end{aligned}
$$

其中 $\cos\phi = \frac{\omega_0^2 - \omega^2}{\sqrt{\left(\omega_0^2 - \omega^2\right)^2 + 4\omega^2\beta^2}}$、$\sin\phi = \frac{2\omega\beta}{\sqrt{\left(\omega_0^2 - \omega^2\right)^2 + 4\omega^2\beta^2}}$（即 $\tan\phi = \frac{2\omega\beta}{\omega_0^2 - \omega^2}$）。把分母的 $e^{-i\phi}$ 翻到分子變 $e^{+i\phi}$：

$$
z_0 = \frac{A_0}{\sqrt{\left(\omega_0^2 - \omega^2\right)^2 + 4\omega^2\beta^2}}\,e^{i\phi}
\quad\Longrightarrow\quad
z\left(t\right) = z_0 e^{-i\omega t} = \frac{A_0}{\sqrt{\left(\omega_0^2 - \omega^2\right)^2 + 4\omega^2\beta^2}}\,e^{-i\left(\omega t - \phi\right)}
$$

最後取實部，還原穩態特解（[▶ 07:05](https://youtu.be/suBQCs6o0IA?t=425)）：

$$
\boxed{x_{\text{特}}\left(t\right) = \operatorname{Re}\,z\left(t\right) = \frac{A_0}{\sqrt{\left(\omega_0^2 - \omega^2\right)^2 + 4\omega^2\beta^2}}\cos\left(\omega t - \phi\right)}
$$

條條大路通羅馬，答案與上一集實數猜解法完全一致，但過程簡潔許多！（【課堂討論】[▶ 07:51](https://youtu.be/suBQCs6o0IA?t=471) 老師在黑板抄寫指數時被同學當場抓到一處漏寫 $\omega$，老師立刻修正並稱讚同學專心。）

---

## 2. 一般外力驅迫的推廣路線（線性疊加性）

[▶ 08:53](https://youtu.be/suBQCs6o0IA?t=533)

充分發揮**非齊次二階線性常微分方程的線性疊加原理**，可將上述單頻解法一層一層推廣到極廣泛的外力形式：

### 2.1 多頻簡諧外力與正弦外力（兩種解法）

考慮含兩個不同頻率的外力：

$$
\ddot{x} + 2\beta\dot{x} + \omega_0^2 x = A_1\cos\omega_1 t + A_2\sin\omega_2 t
$$

拆成兩條獨立方程分別求出特解 $x_{\text{特},1}\left(t\right)$ 與 $x_{\text{特},2}\left(t\right)$，總特解即為兩者之和 $x_{\text{特}} = x_{\text{特},1} + x_{\text{特},2}$（通解再加上齊次通解；若只關心穩態則不須理會暫態齊次解）。

【課堂討論】對於正弦項 $A_2\sin\omega_2 t$，有**兩種解法**（老師留給同學驗證兩者給出完全相同的答案，[▶ 12:04](https://youtu.be/suBQCs6o0IA?t=724)）：
1. **相位平移法**：同學指出 $\sin$ 落後 $\cos$ 九十度，故改寫 $\sin\omega_2 t = \cos\left(\omega_2 t - \frac{\pi}{2}\right) = \cos\left(\frac{\pi}{2} - \omega_2 t\right)$ 直接套用餘弦結果。
2. **複數虛部法**：利用 $\sin\omega_2 t = -\operatorname{Im}\left(e^{-i\omega_2 t}\right)$，改設 $x\left(t\right) = \operatorname{Im}\,z\left(t\right)$（取虛部同樣與時間微分及實係數乘法可交換！），解 $\ddot{z} + 2\beta\dot{z} + \omega_0^2 z = -A_2 e^{-i\omega_2 t}$ 後於最後一步取虛部即可。

### 2.2 任意週期外力：Fourier 級數展開

[▶ 15:09](https://youtu.be/suBQCs6o0IA?t=909)

若 $A\left(t\right) = \frac{F\left(t\right)}{m}$ 不是單純幾個簡諧外力，而是任意**週期為 $T$ 的週期函數**：

【課堂討論】利用物理數學學過的 **Fourier 級數定理**將 $A\left(t\right)$ 展開成無窮多個 $\cos$ 與 $\sin$ 的線性疊加：

$$
A\left(t\right) = a_0 + \sum_{n=1}^{+\infty}\left[a_n\cos\left(\frac{2n\pi}{T}t\right) + b_n\sin\left(\frac{2n\pi}{T}t\right)\right]
$$

- 每個 $n \ge 1$ 的餘弦與正弦項皆用 2.1 節的方法求特解後逐項疊加；
- 對於常數項 $\ddot{x} + 2\beta\dot{x} + \omega_0^2 x = a_0$（[▶ 18:18](https://youtu.be/suBQCs6o0IA?t=1098)）：可視為 $\omega = 0$ 的 $\cos\left(0\cdot t\right)$，或者更直接——用肉眼就能讀出一個常數特解：
  $$
  x_{\text{特},0} = \frac{a_0}{\omega_0^2}
  $$
  （直接代回方程，$\dot{x} = \ddot{x} = 0$，左邊即 $\omega_0^2\left(a_0/\omega_0^2\right) = a_0$！）

### 2.3 任意非週期外力：Fourier 變換與 Laplace 變換

[▶ 19:50](https://youtu.be/suBQCs6o0IA?t=1190)

若 $A\left(t\right)$ 甚至**不是週期函數**（非週期外力）：

1. **Fourier 變換（當 $A\left(t\right)$ 的 Fourier 變換存在時）**：
   - 把非週期函數看成「週期 $T \to +\infty$ 的週期函數」，Fourier 級數在極限下轉化為 **Fourier 變換式**：
     $$
     A\left(t\right) = \frac{1}{\sqrt{2\pi}}\int_{-\infty}^{+\infty} d\omega\,\tilde{A}\left(\omega\right) e^{-i\omega t}
     $$
   - 「積分就是連續求和」：等號右邊本質上仍是所有不同角頻率 $\omega$ 的簡諧驅迫力 $e^{-i\omega t}$ 以權重 $\frac{1}{\sqrt{2\pi}}\tilde{A}\left(\omega\right)d\omega$ 做的線性疊加！針對每個 $\omega$ 求出特解後再對 $\omega$ 積分疊加即得總特解。
2. **Laplace 變換（當 $A\left(t\right)$ 的 Fourier 變換不存在時）**（[▶ 25:14](https://youtu.be/suBQCs6o0IA?t=1514)）：
   - 【口頭】並非所有函數都存在 Fourier 變換（例如不衰減或指數增長之外力）；**Laplace 變換**正是為了克服 Fourier 變換的這項限制而發展的工具（將於《物理數學二》學習）。

---

## 3. 驅迫振盪的能量平衡與一週期時間平均功率

[▶ 31:00](https://youtu.be/suBQCs6o0IA?t=1860)

### 3.1 能量方程與外力瞬時功率

回到單頻簡諧外力驅迫方程 $\ddot{x} + 2\beta\dot{x} + \omega_0^2 x = A_0\cos\omega t$（其中 $mA_0 = F_0$；【課堂討論】[▶ 32:22](https://youtu.be/suBQCs6o0IA?t=1942) 同學提醒黑板右邊乘上 $m\dot{x}$ 時漏寫 $m$，老師當場補上）。兩邊同乘 $m\dot{x}$ 並整理：

$$
\frac{d}{dt}\left(\frac{1}{2}m\dot{x}^2 + \frac{1}{2}m\omega_0^2 x^2\right) = -\underbrace{2m\beta}_{\alpha}\dot{x}^2 + F_0\cos\omega t\cdot\dot{x}
$$

- 第一項 $-\alpha\dot{x}^2 \le 0$：阻尼持續耗散能量；
- 第二項 $P_{\text{外}}\left(t\right) \equiv F_0\cos\omega t\cdot\dot{x}$：外在驅迫力對振子做功的**瞬時功率**（提醒：一維速度 $\dot{x}$ 可正可負，是向量不是速率）。

考慮 $t$ 足夠大（暫態解完全消失，僅剩穩態解 $x_{\text{特}}\left(t\right)$）的情形（[▶ 35:40](https://youtu.be/suBQCs6o0IA?t=2140)）：先對穩態解微分求速度：

$$
\dot{x}_{\text{特}}\left(t\right) = \frac{d}{dt}\left[\frac{A_0}{\sqrt{\left(\omega_0^2 - \omega^2\right)^2 + 4\omega^2\beta^2}}\cos\left(\omega t - \phi\right)\right] = -\frac{A_0 \omega}{\sqrt{\left(\omega_0^2 - \omega^2\right)^2 + 4\omega^2\beta^2}}\sin\left(\omega t - \phi\right)
$$

代入瞬時功率：

$$
P_{\text{外}}\left(t\right) = F_0\cos\omega t\cdot\dot{x}_{\text{特}}\left(t\right) = -\frac{F_0 A_0 \omega}{\sqrt{\left(\omega_0^2 - \omega^2\right)^2 + 4\omega^2\beta^2}}\cos\omega t\,\sin\left(\omega t - \phi\right)
$$

由於 $\cos\omega t\,\sin\left(\omega t - \phi\right)$ 隨時間時正時負，外力在一週期內有時做正功、有時做負功，因此我們必須計算**一個驅迫週期的時間平均功率**。

### 3.2 一個驅迫週期的時間平均計算

[▶ 37:15](https://youtu.be/suBQCs6o0IA?t=2235)

- **平均所取的週期**：在穩態下振子完全跟隨外力頻率 $\omega$ 振盪，故週期為外力週期 $T = \frac{2\pi}{\omega}$（**不是** $\frac{2\pi}{\omega_0}$！）。
- **時間平均記號**（老師習慣在上方畫一橫 $\overline{\;\cdot\;}$）：因被積函數是週期為 $\frac{2\pi}{\omega}$ 的週期函數，對任意起始時刻 $t_0$ 取一個完整週期的積分值皆相同：

$$
\overline{P_{\text{外}}} = \overline{F_0\cos\omega t\cdot\dot{x}_{\text{特}}} = \frac{1}{\frac{2\pi}{\omega}}\int_{t_0}^{t_0 + \frac{2\pi}{\omega}} dt\,F_0\cos\omega t\cdot\dot{x}_{\text{特}}\left(t\right)
$$

提出常數並用差角公式展開 $\sin\left(\omega t - \phi\right) = \sin\omega t\cos\phi - \cos\omega t\sin\phi$（[▶ 44:14](https://youtu.be/suBQCs6o0IA?t=2654)；另一條直接把 $\cos\omega t\sin\left(\omega t - \phi\right)$ 積化和差的路徑留作課後練習）：

$$
\overline{P_{\text{外}}} = -\frac{F_0 A_0 \omega}{\frac{2\pi}{\omega}\sqrt{\left(\omega_0^2 - \omega^2\right)^2 + 4\omega^2\beta^2}}\left[\cos\phi\int_{t_0}^{t_0+\frac{2\pi}{\omega}} \cos\omega t\sin\omega t\,dt - \sin\phi\int_{t_0}^{t_0+\frac{2\pi}{\omega}} \cos^2\omega t\,dt\right]
$$

分別計算括號內兩個定積分（[▶ 45:54](https://youtu.be/suBQCs6o0IA?t=2754)）：
1. **第一項積分 $= 0$**：$\cos\omega t\sin\omega t = \frac{1}{2}\sin 2\omega t$，在完整週期 $\frac{2\pi}{\omega}$（恰為兩個倍頻週期）內正負完全抵消，積分為 $0$。
2. **第二項積分 $= \frac{1}{2}\cdot\frac{2\pi}{\omega}$**：用半角公式 $\cos^2\omega t = \frac{1 + \cos 2\omega t}{2}$，其中 $\cos 2\omega t$ 在完整週期積分為 $0$，僅剩常數 $\frac{1}{2}$ 乘上區間長度 $\frac{2\pi}{\omega}$。

將兩結果代回，外部負號與第二項負號負負得正，且 $\frac{2\pi}{\omega}$ 分子分母消去，得到穩態下外力的**一週期平均輸入功率**（[▶ 47:26](https://youtu.be/suBQCs6o0IA?t=2846)）：

$$
\boxed{\overline{P_{\text{外}}} = \frac{F_0 A_0 \omega\,\sin\phi}{2\sqrt{\left(\omega_0^2 - \omega^2\right)^2 + 4\omega^2\beta^2}}}
$$

- **正負判定與物理意義**：因相位差滿足 $0 < \phi < \pi$，故 $\sin\phi > 0$，保證 **$\overline{P_{\text{外}}} > 0$**！雖然外力瞬時功率時正時負，但正功部分多於負功部分，一個週期平均下來淨輸入正功率，恰好彌補阻尼的耗散損失，使穩態振幅得以恆定維持。

> 以下**不是逐字稿內容**，是代入 $\sin\phi = \frac{2\omega\beta}{\sqrt{\left(\omega_0^2 - \omega^2\right)^2 + 4\omega^2\beta^2}}$ 與 $F_0 = mA_0$ 的自洽檢驗：
> $$
> \overline{P_{\text{外}}} = \frac{m A_0^2 \omega^2 \beta}{\left(\omega_0^2 - \omega^2\right)^2 + 4\omega^2\beta^2} = 2m\beta\,\overline{\dot{x}_{\text{特}}^2} = \overline{\alpha\dot{x}_{\text{特}}^2}
> $$
> 一個週期內外力的平均輸入功率，精確等於阻尼的平均耗散功率（這正與下一集計算一週期平均動能與能量共振息息相關）。

---

## 4. 一頁速查表

| 概念 / 公式 | 表達式或結論 | 關鍵推導 / 物理意義 |
|---|---|---|
| 複數表示法前提 | 取實部與 $\frac{d}{dt}$ 可交換 ＋ 方程係數皆為實數 | 不滿足前提（例如取平方算能量）不可直接套用 |
| 複數振幅與特解 | $z_0 = \frac{A_0}{\left(\omega_0^2-\omega^2\right) - i\,2\omega\beta} = \frac{A_0}{\sqrt{\left(\omega_0^2-\omega^2\right)^2 + 4\omega^2\beta^2}}e^{i\phi}$ | $x_{\text{特}} = \operatorname{Re}\left(z_0 e^{-i\omega t}\right) = \frac{A_0}{\sqrt{\cdots}}\cos\left(\omega t - \phi\right)$ |
| 正弦外力 $A_2\sin\omega_2 t$ | 改寫 $\cos\left(\omega_2 t - \frac{\pi}{2}\right)$ 或用 $-\operatorname{Im}\left(e^{-i\omega_2 t}\right)$ | 設 $x = \operatorname{Im}\,z$ 同樣滿足線性交換條件 |
| 一般外力升級路線 | 多頻疊加 $\to$ 週期（Fourier 級數）$\to$ 非週期（Fourier 變換 $\to$ Laplace 變換） | 全程仰賴非齊次線性微分方程的線性疊加性；常數項 $a_0$ 特解為 $a_0/\omega_0^2$ |
| 穩態平均輸入功率 | $\overline{P_{\text{外}}} = \frac{F_0 A_0 \omega\,\sin\phi}{2\sqrt{\left(\omega_0^2 - \omega^2\right)^2 + 4\omega^2\beta^2}} > 0$ | 對驅迫週期 $\frac{2\pi}{\omega}$ 平均；$\overline{\cos\omega t\sin\omega t} = 0$、$\overline{\cos^2\omega t} = \frac{1}{2}$ |

---

## 5. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 穩態振幅與一週期平均量計算技巧 | [第 20 集](20-resonance.md)（7-1）及第 21–22 集（7-2、7-3）：勢能共振、動能共振、品質因子 $Q$ 與共振應用 |
| 非週期外力疊加（Fourier 變換／疊加原理） | 第 23–25 集（8-1 ~ 8-3）：台階／脈衝外力、任意驅迫力與格林函數 |

---

## 附：本集一句話總結

> **在線性與實係數前提下，複數猜解 $z = z_0 e^{-i\omega t}$ 一舉簡化驅迫特解推導，並透過線性疊加結合 Fourier 級數／變換與 Laplace 變換涵蓋任意外力；而在穩態下，單頻外力於一個週期 $2\pi/\omega$ 的平均輸入功率 $\overline{P_{\text{外}}} = \frac{F_0 A_0 \omega\sin\phi}{2\sqrt{\left(\omega_0^2-\omega^2\right)^2+4\omega^2\beta^2}} > 0$ 恰與阻尼耗散平衡。**

---

*筆記依據林立教授「理論力學（一）」6-3 錄影逐字稿（whisper large-v3-turbo，49:19）、黑板影格與 `Thornton & Marion`（5th ed.）§§3.6, 3.8 整理。*
