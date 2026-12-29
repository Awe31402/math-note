---
course: 振動・波動論（京都大學全學共通科目，2012 前期，前川覺）
episode: 5
lecture: 第 5 回講義
date: 2012-05-18
video: https://youtu.be/zkTf1eNkvXM
notes: 無指定課本；章節依影片說明欄（§2.2 d) LCR 回路と複素インピーダンス、共振の応用例）
---

# 第 5 集 · 第 5 回：LCR 電路與複數阻抗、共振的應用（收音機的調諧） [▶ 影片](https://youtu.be/zkTf1eNkvXM)

← 上一集：[04](04-damped-forced-oscillation-and-resonance.md) ｜ [總目錄](README.md) ｜ 下一集：[06](06-energy-of-forced-oscillation-and-resonance-examples.md) →

> **課程**：振動・波動論（Vibration and Wave Theory），京都大學全學共通科目，2012 年度前期 — 第 5 集
> **講者**：前川覺（人間・環境學研究科 教授）
> **來源**：YouTube 錄影逐字稿（1:32:29，YouTube 日語自動字幕）
> **標記說明**：
> - `【口頭】` 講者口頭補充
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：本集字幕品質特別差。「コイル」聽成「ホイール／鯉いる／ぽいる」、「インダクタンス」被講者口誤或字幕寫成「リアクタンス」、「Kirchhoff」聽成「着る日オフ／気リフト付」、「電荷」聽成「天下／殿下／田感」、「電圧」聽成「田月／電卓」、「誘電体」聽成「舌全体」、「非同次」聽成「姫当時／ヒーロー時」、「特解」聽成「撮っ界／国会」、「定常解」正確、「過渡的」聽成「加藤的」、「実部」聽成「二粒／9分」、「虚部」聽成「胸部／挙部」、「有理化」聽成「ウリ科／有利か」、「位相」聽成「磯／一層／衣装／偽装」、「$\delta$」聽成「でルター／出ると」、「振幅変調」聽成「投資8振幅変調」、「搬送波」聽成「搬送物」、「同調回路」聽成「同町」、「選局」聽成「選曲／選挙」。以下正文依電路理論還原，符號照板書習慣（電流 $I$、複數量加波浪號 $\tilde{\ }$）。

> 這一集把上一回的強制振動搬到電路上：LCR 串聯電路加交流電動勢 $V_0\cos\omega t$。用 Kirchhoff 定律列出電流的二階非齊次線性方程式，和力學的阻尼強制振動數學上完全同形；只求物理上重要的定常解（特解），得到 $I = I_0\cos\left(\omega t - \delta\right)$。接著發現解的形式就像 Ohm 定律：電流振幅 = 電壓振幅 ÷ **阻抗** $Z$，由此引入**複數阻抗**——電阻 $R$、線圈 $i\omega L$、電容器 $1/\left(i\omega C\right)$，串聯相加、並聯倒數相加，不必解微分方程式就能分析交流電路。最後看阻抗與相位對頻率的依賴：在 $\omega_0 = 1/\sqrt{LC}$ 時阻抗最小（$= R$）、相位差為 0、電流最大（共振）；應用是收音機用 LC 同調電路**選台**，順帶介紹 AM 與 FM。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 複習：LC 與 LCR 電路](#1-複習lc-與-lcr-電路)
- [2. 加交流電動勢的 LCR 電路](#2-加交流電動勢的-lcr-電路)
  - [2.1 各元件的電壓（先定方向）](#21-各元件的電壓先定方向)
  - [2.2 Kirchhoff 定律與電流的微分方程式](#22-kirchhoff-定律與電流的微分方程式)
- [3. 特解（定常解）](#3-特解定常解)
  - [3.1 複數化](#31-複數化)
  - [3.2 求複數電流振幅並寫成極座標形式](#32-求複數電流振幅並寫成極座標形式)
- [4. 複數阻抗：用 Ohm 定律分析交流電路](#4-複數阻抗用-ohm-定律分析交流電路)
  - [4.1 阻抗](#41-阻抗)
  - [4.2 各元件的複數阻抗](#42-各元件的複數阻抗)
  - [4.3 相位差 = 複數阻抗的角度](#43-相位差--複數阻抗的角度)
  - [4.4 並聯電路](#44-並聯電路)
- [5. 定常解的物理特徵](#5-定常解的物理特徵)
  - [5.1 (1) 電流的時間變化與相位](#51-1-電流的時間變化與相位)
  - [5.2 (2) 阻抗與相位的頻率依賴](#52-2-阻抗與相位的頻率依賴)
- [6. 共振的應用：收音機的選台](#6-共振的應用收音機的選台)
- [7. 一頁速查表](#7-一頁速查表)
- [8. 與後續集數的連結](#8-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 說明欄章節 |
|---|---|---|
| LC、LCR 電路複習 | [▶ 00:00](https://youtu.be/zkTf1eNkvXM?t=0) | d) LCR 回路と複素インピーダンス |
| 加交流電動勢的方程式 | [▶ 09:02](https://youtu.be/zkTf1eNkvXM?t=542) | LCR 回路に交流起電力を加えた場合の方程式 |
| 電流的非齊次二階方程式與特解 | [▶ 21:35](https://youtu.be/zkTf1eNkvXM?t=1295) | 特解 |
| 特解的物理意義、複數阻抗 | [▶ 42:57](https://youtu.be/zkTf1eNkvXM?t=2577) | 特解の物理的意味 |
| 串聯／並聯電路的複數阻抗 | [▶ 53:46](https://youtu.be/zkTf1eNkvXM?t=3226) | 直列・並列回路の解析 |
| 電流的時間變化；阻抗與相位的頻率依賴 | [▶ 1:00:10](https://youtu.be/zkTf1eNkvXM?t=3610) | 特解の物理的特徴 (1)(2) |
| 共振的應用（收音機） | [▶ 1:18:58](https://youtu.be/zkTf1eNkvXM?t=4738) | 共振の応用例 |

---

## 1. 複習：LC 與 LCR 電路

[▶ 01:30](https://youtu.be/zkTf1eNkvXM?t=90)

`【口頭】` 振動不只在力學系統，電路中也有，而且是日常生活中大量利用的技術。數學上和上一回的力學系統完全相同，可以當成複習。

- **LC 電路**：線圈（電感 $L$）和電容器（電容 $C$）串聯 → 單振動，固有振動數 $\omega_0 = 1/\sqrt{LC}$（第 3 回）。
- **LCR 電路**：再串一個電阻 $R$ → 電阻產生 Joule 熱，電能變成熱能流失 → **阻尼振動**。依電阻大小，也分成狹義阻尼振動（$R$ 小）、臨界阻尼、過阻尼（$R$ 大）三種。
- 這回處理：LCR 電路**加上交流電動勢**——交流電動勢相當於力學的外力，就是電路版的「有阻力的強制振動」。

---

## 2. 加交流電動勢的 LCR 電路

[▶ 06:00](https://youtu.be/zkTf1eNkvXM?t=360)

電路：交流電動勢 $V = V_0\cos\omega t$、線圈 $L$、電容器 $C$、電阻 $R$ 串聯。

### 2.1 各元件的電壓（先定方向）

[▶ 09:02](https://youtu.be/zkTf1eNkvXM?t=542)

`【口頭】` 交流電流方向會變，但分析時要**先暫定正方向**；反向流動就當作負值。

定義電流 $I$ 的正方向後：

- **線圈**（[▶ 10:00](https://youtu.be/zkTf1eNkvXM?t=600)）：電流隨時間變化時產生和 $dI/dt$ 成正比的**逆電動勢**，阻礙電流，大小 $L\,dI/dt$。
  - 直流時電流不變，逆電動勢為 0，線圈就像一條導線。
  - `【口頭】` 第 1 回的小考有含線圈和電容器的直流電路——那裡線圈就當導線，就是要確認大家知不知道這點。
- **電容器**（[▶ 12:00](https://youtu.be/zkTf1eNkvXM?t=720)）：$Q = CV$，所以 $V_C = Q/C$。
  - 實物是兩片薄膜夾著**介電質**（為了增加面積捲起來），中間不導電 → **直流不能通過**（小考裡電容器那一段就當斷路）。
  - 交流時電荷的正負反覆改變，電荷增減就構成通過電容器的電流 → **交流可以通過**。
- **電阻**（[▶ 14:30](https://youtu.be/zkTf1eNkvXM?t=870)）：Ohm 定律 $V_R = RI$。

### 2.2 Kirchhoff 定律與電流的微分方程式

[▶ 15:30](https://youtu.be/zkTf1eNkvXM?t=930)

從一點出發繞一圈，注意各電壓的正負，回到原點總和為 0。電源電壓與電流方向一致為正，三個元件的電壓都和繞行方向相反：

$$
V_0\cos\omega t - L\frac{dI}{dt} - \frac{Q}{C} - RI = 0
$$

會隨時間變化的是 $I$ 和 $Q$（$V_0$、$\omega$、$L$、$C$、$R$ 都是常數）。

**$Q$ 與 $I$ 的關係**（[▶ 17:30](https://youtu.be/zkTf1eNkvXM?t=1050)）：電流 = 單位時間通過某截面的電荷量。這次 $+Q$ 那一側的電荷**增加**時電流方向和定義一致，所以

$$
I = +\frac{dQ}{dt}
$$

（第 3 回的 LC 電路因為方向定義不同而有負號。）

整個式子對 $t$ 微分一次，把 $dQ/dt$ 換成 $I$，整理（[▶ 19:30](https://youtu.be/zkTf1eNkvXM?t=1170)）：

$$
L\frac{d^2I}{dt^2} + R\frac{dI}{dt} + \frac{1}{C}I = -\omega V_0\sin\omega t
$$

- 電流 $I$ 的二階、一階、零階導數，加上和 $I$ 無關的已知函數 → **非齊次二階線性微分方程式**。
- 和上一回力學的方程式數學上完全同等（$x \to I$，係數形式略不同），解法相同。

---

## 3. 特解（定常解）

[▶ 25:00](https://youtu.be/zkTf1eNkvXM?t=1500)

照上一回的三步驟：

1. 齊次方程式（右邊 = 0）的一般解：阻尼振動，時間一久就消失（**過渡解**）。老師說這部分當成習題自己解。
2. 非齊次方程式的特解：永遠持續的**定常解**。
3. 一般解 = 兩者之和。

物理上想知道的是電路接好、經過足夠長時間後的狀態，所以這回只求**特解 = 定常解**。

### 3.1 複數化

[▶ 22:30](https://youtu.be/zkTf1eNkvXM?t=1350)

把 $I$ 換成複數函數 $\tilde{I}$。右邊要找一個實部等於 $-\omega V_0\sin\omega t$ 的指數形式：

$$
\mathrm{Re}\left(i\omega V_0e^{i\omega t}\right) = \mathrm{Re}\left[i\omega V_0\left(\cos\omega t + i\sin\omega t\right)\right] = -\omega V_0\sin\omega t
$$

所以

$$
L\frac{d^2\tilde{I}}{dt^2} + R\frac{d\tilde{I}}{dt} + \frac{1}{C}\tilde{I} = i\omega V_0e^{i\omega t}
$$

### 3.2 求複數電流振幅並寫成極座標形式

[▶ 29:08](https://youtu.be/zkTf1eNkvXM?t=1748)

假設特解 $\tilde{I} = \tilde{I}_0e^{i\omega t}$（$\tilde{I}_0$ 是複數）。代入：

$$
\tilde{I}_0\left(-\omega^2L + i\omega R + \frac{1}{C}\right)e^{i\omega t} = i\omega V_0e^{i\omega t}
$$

消去 $e^{i\omega t}$，分子分母同除以 $i\omega$ 整理成之後很重要的形式：

$$
\tilde{I}_0 = \frac{i\omega V_0}{-\omega^2L + i\omega R + \dfrac{1}{C}} = \frac{V_0}{R + i\left(\omega L - \dfrac{1}{\omega C}\right)}
$$

**有理化**：

$$
\tilde{I}_0 = \frac{R\,V_0}{R^2 + \left(\omega L - \dfrac{1}{\omega C}\right)^2} - i\,\frac{\left(\omega L - \dfrac{1}{\omega C}\right)V_0}{R^2 + \left(\omega L - \dfrac{1}{\omega C}\right)^2}
$$

**極座標形式**（[▶ 33:30](https://youtu.be/zkTf1eNkvXM?t=2010)）：和力學時一樣，寫成 $\tilde{I}_0 = I_0e^{-i\delta} = I_0\cos\delta - iI_0\sin\delta$，在複數平面上 $I_0$ 是長度、$\delta$ 是角度：

$$
I_0 = \lvert\tilde{I}_0\rvert = \frac{V_0}{\sqrt{R^2 + \left(\omega L - \dfrac{1}{\omega C}\right)^2}}, \qquad \tan\delta = \frac{\omega L - \dfrac{1}{\omega C}}{R}
$$

$I_0$、$\delta$ 由 $V_0$、$R$、$L$、$C$、$\omega$ 唯一決定，不是任意常數。

**取實部**（[▶ 39:30](https://youtu.be/zkTf1eNkvXM?t=2370)）：$\tilde{I} = I_0e^{i\left(\omega t - \delta\right)}$，

$$
I = \frac{V_0}{\sqrt{R^2 + \left(\omega L - \dfrac{1}{\omega C}\right)^2}}\cos\left(\omega t - \delta\right)
$$

這就是特解 = 定常解，以 $\cos\omega t$ 無限持續振動。

---

## 4. 複數阻抗：用 Ohm 定律分析交流電路

[▶ 42:57](https://youtu.be/zkTf1eNkvXM?t=2577)

`【口頭】` L、C、R 是交流電路最基本的元件（另外還有電晶體、FET、TTL 等）。光是一個串聯電路就要解這麼長的微分方程式太麻煩了。重新看結果，其實有個簡單的看法：**交流電路可以像直流電路一樣處理**。

只要求出電流，元件電壓、電荷（積分）、逆電動勢都能求出，所以電流是本質。直流電路用 Ohm 定律：電流 = 電壓 ÷ 電阻。

### 4.1 阻抗

[▶ 46:00](https://youtu.be/zkTf1eNkvXM?t=2760)

比較結果和外加電壓 $V_0\cos\omega t$：

- 分子 $V_0\cos\left(\omega t - \delta\right)$ 和電壓形式相同，只是**相位偏了 $\delta$**。
- 分母相當於「電阻」：若沒有 $\omega L - 1/\left(\omega C\right)$ 那一項，就是 $\sqrt{R^2} = R$。

這個交流電路的「電阻份量」叫**阻抗（インピーダンス，impedance）**：

$$
Z = \sqrt{R^2 + \left(\omega L - \frac{1}{\omega C}\right)^2}, \qquad I = \frac{V_0}{Z}\cos\left(\omega t - \delta\right)
$$

同樣地，複數電流振幅 $\tilde{I}_0 = V_0/\tilde{Z}$，分母就是用複數表示的電阻，叫**複數阻抗（複素インピーダンス，complex impedance）**：

$$
\tilde{Z} = R + i\left(\omega L - \frac{1}{\omega C}\right) = R + i\omega L + \frac{1}{i\omega C}
$$

（$-\dfrac{i}{\omega C} = \dfrac{1}{i\omega C}$。）阻抗 $Z = \lvert\tilde{Z}\rvert$ 是複數阻抗的大小。

> 求出複數阻抗 → 取大小得阻抗 → 套 Ohm 定律得電流振幅。

### 4.2 各元件的複數阻抗

[▶ 50:30](https://youtu.be/zkTf1eNkvXM?t=3030)

| 元件 | 複數阻抗 |
|---|---|
| 電阻 $R$ | $R$ |
| 線圈 $L$ | $i\omega L$ |
| 電容器 $C$ | $\dfrac{1}{i\omega C}$ |

這個電路是**串聯**，所以複數阻抗直接相加，正好得到 $R + i\omega L + 1/\left(i\omega C\right)$。

### 4.3 相位差 = 複數阻抗的角度

[▶ 54:00](https://youtu.be/zkTf1eNkvXM?t=3240)

在複數平面上畫 $\tilde{Z}$：實部 $R$、虛部 $\omega L - 1/\left(\omega C\right)$。它和實軸的夾角 $\theta$ 滿足

$$
\tan\theta = \frac{\omega L - 1/\left(\omega C\right)}{R} = \tan\delta
$$

所以**複數阻抗的角度就是相位差 $\delta$**。

> 結論：不必一一解微分方程式。把元件換成複數阻抗就能用 Ohm 定律，相位差由複數平面上的角度得到。

### 4.4 並聯電路

[▶ 56:37](https://youtu.be/zkTf1eNkvXM?t=3397)

若交流電源接上 $R$、$L$、$C$ **並聯**：照 Kirchhoff 定律要分流 $I_1 + I_2 + I_3 = I$、各支路電壓相同，再列微分方程式慢慢解（當成習題也可以）。用複數阻抗就簡單得多：並聯的合成阻抗是倒數相加，

$$
\frac{1}{\tilde{Z}} = \frac{1}{R} + \frac{1}{i\omega L} + \frac{1}{1/\left(i\omega C\right)} = \frac{1}{R} + \frac{1}{i\omega L} + i\omega C
$$

求出 $\tilde{Z}$ 的實部與虛部，在複數平面上求大小與角度，套 Ohm 定律就得到 $\cos\left(\omega t - \delta\right)$ 形式的電流。

> 和直流電路的差別只有一點：**電阻份量用複數**。

---

## 5. 定常解的物理特徵

[▶ 1:00:10](https://youtu.be/zkTf1eNkvXM?t=3610)

### 5.1 (1) 電流的時間變化與相位

[▶ 1:00:30](https://youtu.be/zkTf1eNkvXM?t=3630)

上圖：電壓 $V = V_0\cos\omega t$；下圖：電流 $I = I_0\cos\left(\omega t - \delta\right)$，相位偏 $\delta$。

- $\delta > 0$：電壓已經到峰值時電流還沒到，要稍晚才到 → **相位落後**。
- $\delta < 0$：電流比電壓早到峰值 → **相位超前**。

### 5.2 (2) 阻抗與相位的頻率依賴

[▶ 1:05:56](https://youtu.be/zkTf1eNkvXM?t=3956)

**阻抗 $Z\left(\omega\right) = \sqrt{R^2 + \left(\omega L - 1/\left(\omega C\right)\right)^2}$**：

- $\omega \to 0$：$1/\left(\omega C\right) \to \infty$，平方後 $Z \to \infty$。
- $\omega \to \infty$：$\omega L \to \infty$，$Z \to \infty$。
- $\omega = \omega_0 = 1/\sqrt{LC}$：$\omega L - 1/\left(\omega C\right) = 0$，$Z$ 取**最小值 $R$**。

$Z$ 最小 ⇒ 電流振幅最大。交流電動勢的頻率等於固有振動數時，電路裡流最大的電流 → **共振**。

**相位 $\delta\left(\omega\right)$**（[▶ 1:09:30](https://youtu.be/zkTf1eNkvXM?t=4170)）：$\tan\delta$ 在 $\delta = \pm\pi/2$ 發散。

- $\omega \to 0$：$\tan\delta \to -\infty$ ⇒ $\delta \to -\pi/2$。
- $\omega = \omega_0$：$\tan\delta = 0$ ⇒ $\delta = 0$。
- $\omega \to \infty$：$\tan\delta \to +\infty$ ⇒ $\delta \to +\pi/2$。

所以 $\delta$ 從 $-\pi/2$ 單調增加到 $+\pi/2$，在 $\omega_0$ 通過 0。

**共振時**（[▶ 1:12:30](https://youtu.be/zkTf1eNkvXM?t=4350)）：$Z = R$、$\delta = 0$，

$$
I = \frac{V_0}{R}\cos\omega t
$$

沒有相位差，電阻只剩實電阻——就像 Ohm 定律本身，**線圈和電容器好像不存在**，看起來和直流電路一樣。電流最大，這和上一回的共振是同一個現象：用相當於固有振動數的頻率從外面驅動。

- $\omega < \omega_0$：$\delta < 0$，電流**相位超前**。
- $\omega > \omega_0$：$\delta > 0$，電流**相位落後**。

**兩端的物理意義**（[▶ 1:16:30](https://youtu.be/zkTf1eNkvXM?t=4590)）：

- **低頻側**：$\omega = 0$ 就是直流。電容器的阻抗 $1/\left(i\omega C\right)$ 發散——頻率越低，電容器越不讓交流通過；直流時完全斷開。
- **高頻側**：線圈的阻抗 $i\omega L$ 增大——頻率很高時線圈產生很大的逆電動勢 $L\,dI/dt$，交流很難通過；頻率為 0 時線圈只是導線。

---

## 6. 共振的應用：收音機的選台

[▶ 1:18:58](https://youtu.be/zkTf1eNkvXM?t=4738)

`【口頭】` 天空中有很多電台（NHK、朝日放送……）的電波，收音機卻能只挑出一個台來聽——用的就是這個電路。

**AM 與 FM**（[▶ 1:20:00](https://youtu.be/zkTf1eNkvXM?t=4800)）：

- FM 音質較好；但在山區 FM 很快就收不到，AM 離發射天線遠也比較收得到。AM 雖然音質差但仍在使用，就是因為覆蓋範圍廣。
- **AM**（Amplitude Modulation，**振幅調變**）；**FM**（Frequency Modulation，**頻率調變**）。

**各電台的頻率**（[▶ 1:22:00](https://youtu.be/zkTf1eNkvXM?t=4920)）：

| 電台 | 頻率 |
|---|---|
| NHK 京都第一放送（AM） | 621 kHz |
| 朝日放送（AM） | 1008 kHz |
| KBS 京都（AM） | 1143 kHz |
| NHK FM | 88.1 MHz |
| FM 大阪 | 85.1 MHz |

⚠️ 逐字稿缺字：朝日放送字幕為「81戦8khz」、NHK FM 為「80888.1」，依上下文還原為 1008 kHz、88.1 MHz。

- AM 廣播用約 500–1600 kHz，FM 廣播用約 76–90 MHz（MHz 是 kHz 的一千倍）。頻帶由國家分配，船舶、警察等也各有頻帶。
- 分配給電台的這個頻率叫**載波（搬送波，carrier wave）**。

**把聲音放上載波**（[▶ 1:24:30](https://youtu.be/zkTf1eNkvXM?t=5070)）：

- 人耳聽得到的聲音約 **20 Hz–20 kHz**；麥克風把空氣振動變成電壓變動。比載波頻率小好幾個數量級。
- **AM**：讓載波的**振幅**隨聲音訊號變化（載波被包在聲音波形的包絡線裡）。
- **FM**：讓載波（約 80 MHz）的**頻率**在 ±(20 Hz–20 kHz) 範圍內隨聲音微幅變化。

**收音機怎麼選台**（[▶ 1:27:30](https://youtu.be/zkTf1eNkvXM?t=5250)）：

1. 天線收到所有電台的電波（頻率 $\omega_1, \omega_2, \omega_3, \ldots$，有強有弱）。
2. 天線接一個線圈，旁邊另一個線圈和它耦合（像變壓器），感應出同樣頻率的電動勢。
3. 第二個線圈接一個**可變電容器**，構成 LC 電路。轉選台旋鈕（現在是按鈕，實質上也是分段切換電容）就改變 $C$，即改變固有振動數 $1/\sqrt{LC}$。
4. 固有振動數和某電台的載波一致 → 對那個頻率阻抗極小、電流變大；其他頻率阻抗大、不會變大。
5. 選出來的微弱訊號再送進電晶體放大，最後推動喇叭。

這個電路叫**同調電路（同調回路，tuning circuit）**或**共振電路（共振回路）**，就是所謂的「調諧（tuning）」。這裡的電阻只有導線本身，非常小，所以共振峰很尖、選擇性好。

---

## 7. 一頁速查表

**電路方程式**（串聯，$V = V_0\cos\omega t$，$I = dQ/dt$）

$$
V_0\cos\omega t - L\dot{I} - \frac{Q}{C} - RI = 0 \quad \Longrightarrow \quad L\ddot{I} + R\dot{I} + \frac{I}{C} = -\omega V_0\sin\omega t
$$

**定常解**

- 右邊 $\to i\omega V_0e^{i\omega t}$，假設 $\tilde{I} = \tilde{I}_0e^{i\omega t}$。
- $\tilde{I}_0 = \dfrac{V_0}{R + i\left(\omega L - \frac{1}{\omega C}\right)} = I_0e^{-i\delta}$。

$$
I = \frac{V_0}{Z}\cos\left(\omega t - \delta\right), \qquad Z = \sqrt{R^2 + \left(\omega L - \frac{1}{\omega C}\right)^2}, \qquad \tan\delta = \frac{\omega L - \frac{1}{\omega C}}{R}
$$

**複數阻抗**

| 元件 | $\tilde{Z}$ |
|---|---|
| $R$ | $R$ |
| $L$ | $i\omega L$ |
| $C$ | $1/\left(i\omega C\right)$ |

- 串聯：$\tilde{Z} = \sum \tilde{Z}_k$；並聯：$1/\tilde{Z} = \sum 1/\tilde{Z}_k$。
- 電流振幅 $= V_0/\lvert\tilde{Z}\rvert$，相位差 $\delta = \arg\tilde{Z}$。

**頻率依賴**

| | $\omega \to 0$ | $\omega = \omega_0 = 1/\sqrt{LC}$ | $\omega \to \infty$ |
|---|---|---|---|
| $Z$ | $\infty$（電容器擋住） | 最小 $R$ | $\infty$（線圈擋住） |
| $\delta$ | $-\pi/2$（電流超前） | $0$ | $+\pi/2$（電流落後） |
| $I_0$ | $0$ | 最大 $V_0/R$ | $0$ |

**應用**：可變電容器改變 $1/\sqrt{LC}$ = 選台（同調電路）；AM = 振幅調變，FM = 頻率調變。

---

## 8. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 共振時電流最大 | 第 6 回吸收能量的頻率依賴（共振曲線） |
| 電阻消耗能量（Joule 熱） | 第 6 回阻力在一週期內做的功、能量流 |
| 共振的應用 | 第 6 回微波爐、NMR |
| 複數振幅的極座標化 | 第 11 回 Fourier 級數的複數表示 |

---

## 附：本集一句話總結

> **交流電路只要把 $R$、$L$、$C$ 換成複數阻抗 $R$、$i\omega L$、$1/\left(i\omega C\right)$，就能像直流電路一樣用 Ohm 定律，相位差就是複數阻抗的角度；LCR 串聯電路在 $\omega_0 = 1/\sqrt{LC}$ 時阻抗最小、電流最大，收音機就是用這個共振來選台。**

---

*筆記依據前川覺「振動・波動論」第 5 回講義錄影逐字稿（YouTube 日語自動字幕，1:32:29）整理。板書影格因 YouTube 存取限制本次未核對。*
