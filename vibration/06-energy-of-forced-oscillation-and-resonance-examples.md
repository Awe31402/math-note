---
course: 振動・波動論（京都大學全學共通科目，2012 前期，前川覺）
episode: 6
lecture: 第 6 回講義
date: 2012-05-25
video: https://youtu.be/QSNfrC6rwpk
notes: 第 6 回講義資料 PDF「共鳴現象の例と応用：核磁気共鳴」（§2.3）；章節依影片說明欄
---

# 第 6 集 · 第 6 回：強制振動的能量、能量共振與應用（微波爐、NMR、MRI） [▶ 影片](https://youtu.be/QSNfrC6rwpk)

← 上一集：[05](05-lcr-circuit-and-complex-impedance.md) ｜ [總目錄](README.md) ｜ 下一集：[07](07-coupled-oscillation-and-normal-modes.md) →

> **課程**：振動・波動論（Vibration and Wave Theory），京都大學全學共通科目，2012 年度前期 — 第 6 集
> **講者**：前川覺（人間・環境學研究科 教授）
> **來源**：YouTube 錄影逐字稿（1:36:12，YouTube 日語自動字幕）＋ 第 6 回講義資料 PDF（NMR 部分）
> **標記說明**：
> - `【口頭】` 講者口頭補充
> - `【課堂討論】` 講者問、學生答
> - `【講義補充】` 第 6 回講義資料 PDF 有、課堂口頭沒念出來或省略
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：「振動子系」聽成「振動死刑／振動士系」、「過渡的」聽成「過的」、「定常解」聽成「定常会」、「近傍」聽成「金棒」、「近似」聽成「金字／金時」、「半値半幅」聽成「半ピークの半分」、「半値全幅」聽成「半全幅」、「共振」聽成「強心」、「接頭辞」聽成「セト時」、「核磁気共鳴」聽成「核力共鳴」、「磁気モーメント」聽成「時期モーメント／磁毛綿」、「角運動量」聽成「核運動量」、「歳差運動」聽成「採算運動」、「陽子」聽成「用紙／容子」、「テスラ」聽成「テラー」、「X 線 CT」聽成「XSCT／X10CT」、「ぎっくり腰」聽成「ぎっくり越し」、「金線」聽成「金銭」。以下正文依物理脈絡還原。

> 這一集從**能量**的觀點看有阻力的強制振動的定常狀態。振動系統的總能量隨 $\cos^2$ 變動，時間平均為 $\frac{1}{4}m\left(\omega_0^2 + \omega^2\right)A^2$；一週期內阻力做的功是 $-2\pi m\gamma\omega A^2$、外力做的功是 $+2\pi m\gamma\omega A^2$——外力注入的能量全被阻力帶走，系統本身保持一定的平均能量。換成單位時間（**功率**）$P\left(\omega\right) = \dfrac{F^2\gamma\omega^2}{m\left[\left(\omega_0^2 - \omega^2\right)^2 + 4\gamma^2\omega^2\right]}$，它的峰**正好在固有振動數 $\omega_0$**、峰值 $F^2/\left(4m\gamma\right)$、半值半寬 $= \gamma$——這就是**能量共振（共鳴）**，量峰寬就能量出阻力。後半講共鳴的應用：單擺群、汽車、收音機、**微波爐**（2.45 GHz 對應水分子的轉動）、以及講者自己研究用的**核磁共振 NMR** 和醫院的 **MRI**。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 複習：阻尼強制振動的解](#1-複習阻尼強制振動的解)
- [2. §2.3 定常狀態的能量](#2-23-定常狀態的能量)
  - [2.1 振動系統的總能量](#21-振動系統的總能量)
  - [2.2 時間平均能量](#22-時間平均能量)
  - [2.3 阻力在一週期內做的功](#23-阻力在一週期內做的功)
  - [2.4 外力在一週期內做的功](#24-外力在一週期內做的功)
  - [2.5 定常狀態的能量流](#25-定常狀態的能量流)
- [3. 外力的功率 = 吸收能量](#3-外力的功率--吸收能量)
  - [3.1 功率的式子](#31-功率的式子)
  - [3.2 頻率依賴：峰在 $\omega_0$](#32-頻率依賴峰在-omega_0)
  - [3.3 共振點附近的近似與半值寬](#33-共振點附近的近似與半值寬)
  - [3.4 圖形與阻力的影響](#34-圖形與阻力的影響)
- [4. (3) 共鳴的例子](#4-3-共鳴的例子)
  - [4.1 單擺群、地震、汽車、收音機](#41-單擺群地震汽車收音機)
  - [4.2 插曲：SI 詞頭](#42-插曲si-詞頭)
  - [4.3 微波爐](#43-微波爐)
  - [4.4 核磁共振（NMR）](#44-核磁共振nmr)
  - [4.5 MRI](#45-mri)
- [5. 事務聯絡](#5-事務聯絡)
- [6. 一頁速查表](#6-一頁速查表)
- [7. 與後續集數的連結](#7-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 說明欄章節 |
|---|---|---|
| 複習、振動系統的總能量 | [▶ 00:00](https://youtu.be/QSNfrC6rwpk?t=0) | §2.3 |
| 時間平均能量 | [▶ 14:01](https://youtu.be/QSNfrC6rwpk?t=841) | 時間平均エネルギー |
| 阻力、外力在一週期內做的功 | [▶ 16:52](https://youtu.be/QSNfrC6rwpk?t=1012) | 抵抗力／外力が1周期にする仕事 |
| 定常狀態的能量流 | [▶ 30:30](https://youtu.be/QSNfrC6rwpk?t=1830) | 定常状態におけるエネルギーの流れ |
| 外力的功率與吸收能量的頻率依賴 | [▶ 36:07](https://youtu.be/QSNfrC6rwpk?t=2167) | 外力の仕事率 |
| 共鳴的例子、微波爐 | [▶ 55:54](https://youtu.be/QSNfrC6rwpk?t=3354) | (3) 共鳴の例 |
| NMR、MRI | [▶ 1:14:45](https://youtu.be/QSNfrC6rwpk?t=4485) | NMR（PPT 映像） |
| 事務聯絡 | [▶ 1:33:54](https://youtu.be/QSNfrC6rwpk?t=5634) | OCW 紹介と演習問題 No.1 |

---

## 1. 複習：阻尼強制振動的解

[▶ 02:30](https://youtu.be/QSNfrC6rwpk?t=150)

模型：質量 $m$、固有振動數 $\omega_0 = \sqrt{k/m}$、阻力 $-2m\gamma\dot{x}$、外力 $F\cos\omega t$（$\omega$ 不一定等於 $\omega_0$）：

$$
m\ddot{x} + 2m\gamma\dot{x} + m\omega_0^2 x = F\cos\omega t
$$

一般解（第 4 回）：

$$
x = f\left(t\right) + A\cos\left(\omega t - \delta\right)
$$

- $f\left(t\right)$：齊次方程式的一般解（廣義阻尼振動），**過渡的**，會衰減消失。
- $A\cos\left(\omega t - \delta\right)$：特解，**定常解**，永遠持續；$A$、$\delta$ 不含任意常數：

$$
A = \frac{F/m}{\sqrt{\left(\omega_0^2 - \omega^2\right)^2 + 4\gamma^2\omega^2}}, \qquad \tan\delta = \frac{2\gamma\omega}{\omega_0^2 - \omega^2}
$$

這回只看**定常狀態**（實用上與物理上都重要），也就是 $x = A\cos\left(\omega t - \delta\right)$。

---

## 2. §2.3 定常狀態的能量

### 2.1 振動系統的總能量

[▶ 10:30](https://youtu.be/QSNfrC6rwpk?t=630)

力學總能量 = 動能 + 位能，$k = m\omega_0^2$：

$$
E = \frac{1}{2}m\dot{x}^2 + \frac{1}{2}m\omega_0^2 x^2
$$

代入 $x = A\cos\left(\omega t - \delta\right)$：

$$
E = \frac{1}{2}m\omega^2A^2\sin^2\left(\omega t - \delta\right) + \frac{1}{2}m\omega_0^2A^2\cos^2\left(\omega t - \delta\right)
$$

注意動能那一項是**外力的 $\omega$**（微分帶出來的），位能那一項是 $\omega_0$。用 $\sin^2 = 1 - \cos^2$ 整理成「常數 + $\cos^2$」：

$$
E = \frac{1}{2}m\omega^2A^2 + \frac{1}{2}m\left(\omega_0^2 - \omega^2\right)A^2\cos^2\left(\omega t - \delta\right)
$$

$\omega \ne \omega_0$ 時總能量**隨時間變動**（單振動時是常數）。

### 2.2 時間平均能量

[▶ 14:01](https://youtu.be/QSNfrC6rwpk?t=841)

週期運動，對一週期積分再除以 $T$。常數項不變；$\cos^2$ 一週期的積分是 $T/2$（第 2 回的面積論證），所以平均是 $\frac{1}{2}$：

$$
\langle E \rangle = \frac{1}{2}m\omega^2A^2 + \frac{1}{4}m\left(\omega_0^2 - \omega^2\right)A^2 = \frac{1}{4}m\left(\omega_0^2 + \omega^2\right)A^2
$$

### 2.3 阻力在一週期內做的功

[▶ 16:52](https://youtu.be/QSNfrC6rwpk?t=1012)

有阻力 → 可以預期能量在流失。功 = 力 × 微小位移，沿路徑積分；把對 $x$ 的積分換成對時間的積分（$dx = \dot{x}\,dt$）：

$$
W_R = \int_{x\left(0\right)}^{x\left(T\right)}\left(-2m\gamma\frac{dx}{dt}\right)dx = -2m\gamma\int_0^T\left(\frac{dx}{dt}\right)^2dt
$$

代入 $\dot{x} = -A\omega\sin\left(\omega t - \delta\right)$：

$$
W_R = -2m\gamma\omega^2A^2\int_0^T\sin^2\left(\omega t - \delta\right)dt = -2m\gamma\omega^2A^2\cdot\frac{T}{2}
$$

$T = 2\pi/\omega$，所以 $\omega^2 \cdot \frac{T}{2} = \omega^2 \cdot \frac{\pi}{\omega} = \pi\omega$：

$$
W_R = -2\pi m\gamma\omega A^2
$$

$m$、$\gamma$、$\omega$、$A^2$ 都是正的，前面有負號 → **負的**。阻力做負功 = 從振動系統看，能量**流出去**。

### 2.4 外力在一週期內做的功

[▶ 22:01](https://youtu.be/QSNfrC6rwpk?t=1321)

$$
W_F = \int_0^T F\cos\omega t\,\frac{dx}{dt}\,dt = -FA\omega\int_0^T\cos\omega t\,\sin\left(\omega t - \delta\right)dt
$$

（老師板書時漏了 $\cos\omega t$，當場補上。）

展開 $\sin\left(\omega t - \delta\right) = \sin\omega t\cos\delta - \cos\omega t\sin\delta$：

$$
\int_0^T\cos\omega t\,\sin\left(\omega t - \delta\right)dt = \cos\delta\int_0^T\cos\omega t\sin\omega t\,dt - \sin\delta\int_0^T\cos^2\omega t\,dt
$$

- $\cos\omega t\sin\omega t$ 是**奇函數**型的東西，一週期內上下對稱跨過時間軸 → 積分為 0。
- $\cos^2$ 一週期積分 $= T/2$。

$$
W_F = -FA\omega\left(-\sin\delta\cdot\frac{T}{2}\right) = FA\omega\cdot\frac{\pi}{\omega}\sin\delta = \pi FA\sin\delta
$$

**求 $\sin\delta$**（[▶ 27:30](https://youtu.be/QSNfrC6rwpk?t=1650)）：由 $\tan\delta$，

$$
\sin\delta = \frac{2\gamma\omega}{\sqrt{\left(\omega_0^2 - \omega^2\right)^2 + 4\gamma^2\omega^2}}
$$

和 $A$ 的式子比較，$\sin\delta = \dfrac{2\gamma\omega\,mA}{F}$。代入：

$$
W_F = \pi FA\cdot\frac{2m\gamma\omega A}{F} = 2\pi m\gamma\omega A^2
$$

**正的**——外力推著振動系統，當然是注入能量。而且大小和阻力做的功**相同、符號相反**。

### 2.5 定常狀態的能量流

[▶ 30:30](https://youtu.be/QSNfrC6rwpk?t=1830)

| | 一週期的能量 |
|---|---|
| 外力注入 | $+2\pi m\gamma\omega A^2$ |
| 阻力帶走 | $-2\pi m\gamma\omega A^2$ |
| 振動系統的平均能量 | $\frac{1}{4}m\left(\omega_0^2 + \omega^2\right)A^2$（保持不變） |

> 定常狀態下，外力注入的能量全部經由阻力流出，振動系統本身維持一定的平均能量。

注入的能量 $2\pi m\gamma\omega A^2$ 不只和外力振幅 $F$ 有關（$A \propto F$），**還依賴外力的角頻率 $\omega$**（$A$ 本身依賴 $\omega$）。同樣振幅的外力，頻率不同，注入的能量就不同。從能量的觀點看，收音機能只吸收某一台的能量，就是因為吸收能量依賴頻率。

---

## 3. 外力的功率 = 吸收能量

[▶ 36:07](https://youtu.be/QSNfrC6rwpk?t=2167)

改變 $\omega$ 時週期也會變，所以「每一週期」不是好的比較基準，要看**單位時間**的能量。

### 3.1 功率的式子

**外力的功率（仕事率，power）** $P$ = 外力在單位時間做的功 = 振動系統在單位時間**吸收的能量**：

$$
P = \frac{W_F}{T} = 2\pi m\gamma\omega A^2\cdot\frac{\omega}{2\pi} = m\gamma\omega^2A^2
$$

代入 $A$：

$$
P\left(\omega\right) = \frac{F^2\gamma\omega^2}{m\left[\left(\omega_0^2 - \omega^2\right)^2 + 4\gamma^2\omega^2\right]}
$$

`【口頭】` 這個式子的 $\omega$ 依賴是前半學期課程最有趣的高潮。

### 3.2 頻率依賴：峰在 $\omega_0$

[▶ 40:30](https://youtu.be/QSNfrC6rwpk?t=2430)

- $\omega \to 0$：分子 $\to 0$，分母 $\to \omega_0^4$ → $P \to 0$。
- $\omega \to \infty$：分子 $\sim \omega^2$，分母 $\sim \omega^4$，分母增加得快 → $P \to 0$。
- 中間應該有峰。分母的 $\left(\omega_0^2 - \omega^2\right)^2$ 在 $\omega = \omega_0$ 時為 0，此時 $\omega^2$ 上下約掉、成為常數，正好是**最大值**：

$$
P_{\max} = P\left(\omega_0\right) = \frac{F^2\gamma\omega_0^2}{m\cdot 4\gamma^2\omega_0^2} = \frac{F^2}{4m\gamma}
$$

> 吸收能量的峰**正好在固有振動數 $\omega_0$**。（對照：第 4 回振幅 $A$ 的峰在 $\sqrt{\omega_0^2 - 2\gamma^2}$，稍微偏左。）

### 3.3 共振點附近的近似與半值寬

[▶ 43:30](https://youtu.be/QSNfrC6rwpk?t=2610)

因式分解 $\omega_0^2 - \omega^2 = \left(\omega_0 + \omega\right)\left(\omega_0 - \omega\right)$：

$$
P = \frac{F^2\gamma\omega^2}{m\left[\left(\omega_0 + \omega\right)^2\left(\omega_0 - \omega\right)^2 + 4\gamma^2\omega^2\right]}
$$

在 $\omega_0$ **附近**，$\omega_0 + \omega \approx 2\omega$，於是 $\left(\omega_0 + \omega\right)^2 \approx 4\omega^2$，$\omega^2$ 全部約掉：

$$
P \approx \frac{F^2\gamma}{4m\left[\left(\omega - \omega_0\right)^2 + \gamma^2\right]}
$$

在 $\omega = \omega_0 \pm \gamma$：

$$
P\left(\omega_0 \pm \gamma\right) \approx \frac{F^2\gamma}{4m\cdot 2\gamma^2} = \frac{F^2}{8m\gamma} = \frac{1}{2}P_{\max}
$$

- 高度降到峰值一半的位置，距離峰 $\gamma$ → **半值半寬（半値半幅，half width at half maximum）$= \gamma$**。
- 也有人用**半值全寬（半値全幅）$= 2\gamma$**。

**實驗意義**（[▶ 52:00](https://youtu.be/QSNfrC6rwpk?t=3120)）：若能實驗量出「改變外力頻率時吸收多少能量」的曲線，從半值寬就能**量出阻力參數 $\gamma$**——不管阻力來自摩擦、空氣阻力還是彈簧的內部摩擦。

### 3.4 圖形與阻力的影響

[▶ 47:55](https://youtu.be/QSNfrC6rwpk?t=2875)

$P\left(\omega\right)$ 從 0 出發，在 $\omega_0$ 取峰值 $F^2/\left(4m\gamma\right)$，在 $\omega_0 \pm \gamma$ 降到一半，再趨近 0。

- $\gamma$ 變小（阻力小）：峰位置**仍在 $\omega_0$**，峰變高（$\propto 1/\gamma$）、變窄（寬 $\propto \gamma$）。
- $\gamma \to 0$（理想振動子）：寬度 0、高度無限大，幾乎是 **delta 函數**——能量只在固有振動數集中地被吸收。

這個現象叫**能量共振**，也叫**共鳴（共鳴，resonance）**。

---

## 4. (3) 共鳴的例子

### 4.1 單擺群、地震、汽車、收音機

[▶ 55:54](https://youtu.be/QSNfrC6rwpk?t=3354)

`【口頭】`

- **單擺群**：天花板吊著很多不同長度的單擺（固有振動數 $\sqrt{g/L}$ 各不相同）。天花板被地震搖動時，固有振動數接近地震頻率的那一個會劇烈擺動——地震來時不是所有東西都一樣搖。
- **汽車**：和引擎振動頻率一致的部位會劇烈振動。
- **收音機**：同調電路的固有振動數 $1/\sqrt{LC}$ 和某電台頻率一致時，那個電台的電磁波能量被大量吸收。這裡的 $\gamma$ 對應電路的電阻（實際上只有導線電阻）；電阻越小峰越尖，越能只選出那一台、不混入其他台的雜音。例如用電阻很小的**金線**會更尖銳（但很貴）。

### 4.2 插曲：SI 詞頭

[▶ 1:03:30](https://youtu.be/QSNfrC6rwpk?t=3810)

`【課堂討論】` 老師一邊問學生一邊寫：

| 倍數 | 詞頭 | | 倍數 | 詞頭 |
|---|---|---|---|---|
| $10^3$ | k（kilo） | | $10^{-3}$ | m（milli） |
| $10^6$ | M（mega） | | $10^{-6}$ | μ（micro） |
| $10^9$ | G（giga） | | $10^{-9}$ | n（nano） |
| $10^{12}$ | T（tera） | | $10^{-12}$ | p（pico） |
| | | | $10^{-15}$ | f（femto） |

- tera：攜帶式硬碟的 1 TB（記憶元件記錄 0 或 1）。
- pico：電容器的電容常用（pF）。femto：物理上用光觀測非常短的時間現象（ps、fs）。
- `【口頭】` 物理學家習慣加詞頭表示數量級，甚至會把 3000 日圓說成「3 k 圓」。

### 4.3 微波爐

[▶ 1:01:18](https://youtu.be/QSNfrC6rwpk?t=3678)

`【口頭】`

**問題**：微波爐為什麼能在短時間內讓食物從裡到外大致均勻地變熱、表面不會焦，而且盤子通常不會變燙？它既不是熱傳導，也不是熱輻射。

**答案**：利用共鳴。

- 照射 **2.45 GHz**（$2.45 \times 10^9$ Hz，微波）的電磁波，和收音機、電視的電波一樣只是電磁波，但頻率必須是 2.45 GHz。
- 水分子 H₂O 中電荷分布不均（H 側略帶正、O 側略帶負），所以電磁波可以透過電的相互作用（Coulomb 力）搖動它。
- **2.45 GHz 是水分子轉動的頻率**（水分子在物質中轉動的固有振動數）→ 選擇性地發生共鳴，能量被吸收。
- 被搖動的水分子和周圍的原子分子有相互作用 = **摩擦**，振動能變成熱，溫度上升。
- 所以**有水**才是關鍵：陶瓷盤子裡沒有水分子，不會被加熱（只會因為食物熱了而稍微傳熱）。

**安全**：微波爐門沒關就不能啟動。否則電磁波外洩，而人體約 60% 是水，體內的水分子會被加熱，非常危險。

**故事**（[▶ 1:12:00](https://youtu.be/QSNfrC6rwpk?t=4320)）：微波爐最早在美國發明、販賣，因為方便迅速普及。有位老太太在雨天看到愛貓淋得濕透回家，想趕快幫牠弄乾，就把貓放進微波爐……貓當然死了。老太太以「說明書沒寫不能放貓」為由控告廠商。此後美國和日本都制定了 **PL 法（Product Liability，製造物責任法）**：廠商必須採取讓消費者安全使用的對策，並充分說明危險。老師說微波爐在這個意義上也是「劃時代」的裝置。

### 4.4 核磁共振（NMR）

[▶ 1:14:45](https://youtu.be/QSNfrC6rwpk?t=4485)

`【口頭】` 醫院拍人體斷層影像的 **MRI**，是對體內水分子中**氫原子核（質子）**照射電磁波、使其共鳴。這種對原子核引起磁性共鳴的現象叫**核磁共振（核磁気共鳴，Nuclear Magnetic Resonance, NMR）**。老師自己的研究就是把物質冷到接近絕對零度、壓制熱運動，觀察物質固有相互作用造成的磁性現象，用的就是 NMR。這部分老師用 PowerPoint 講。

**歷史與應用**（[▶ 1:17:00](https://youtu.be/QSNfrC6rwpk?t=4620)）：

- 約 60 年前，二戰期間雷達等電磁波技術進步，才發現對原子核照射電磁波會發生共鳴。
- 和 NMR 有關的研究得過大約 3–4 個諾貝爾獎（物理學、醫學等）。
- 現在物理理解已相當充分，主要用於應用：以原子核為**探針**，在原子核位置取得**微觀、局部**的資訊——物質內部的磁性、電子狀態。用於物性物理、化學、生物、醫學、心理學（說話、看東西、動手時腦的哪個部位活化），以及醫療的 MRI。

**原理**（[▶ 1:20:00](https://youtu.be/QSNfrC6rwpk?t=4800)）：

- 原子核和質量、電荷一樣，具有叫**自旋（spin）**的**角運動量**（古典圖像：自轉）。
- 同時具有**磁矩（磁気モーメント）**——可以想成一個有 N 極、S 極的微小磁鐵。電子也有。原子、分子整體也可以看成一個（向量合成後的）磁鐵。
- 那我們的身體是磁鐵嗎？微觀上有磁性，但各原子的磁鐵方向雜亂（熱運動讓它們瞬間方向各異、時間上也一直在動），N、S 互相抵消，所以人體不是永久磁鐵。
- 降低溫度，熱運動平息，相互作用變得重要；若相互作用讓它們全部朝同一方向排列，內部的 N、S 首尾相消，只在兩端留下 N 極和 S 極 → 這就是**永久磁鐵**。

**Larmor 進動**（[▶ 1:23:30](https://youtu.be/QSNfrC6rwpk?t=5010)）：磁矩 $\boldsymbol{\mu}$ 在磁場 $\boldsymbol{H}$ 中的古典運動方程式是

$$
\frac{d\boldsymbol{\mu}}{dt} = \gamma\,\boldsymbol{\mu} \times \boldsymbol{H}
$$

（這裡的 $\gamma$ 是**磁旋比**，和前面的阻力 $\gamma$ 無關；每種原子核有自己的值。）

- 外積 ⇒ $d\boldsymbol{\mu}/dt$ 同時垂直於 $\boldsymbol{\mu}$ 和 $\boldsymbol{H}$。
- 若磁場朝上，微小磁鐵就繞著磁場轉圈（像陀螺的**進動**）——叫 **Larmor 進動（ラーモア歳差運動）**。
- 解這個方程式，進動的角振動數是

$$
\omega = \gamma H
$$

$H$ 是磁場強度。

老師指著投影片說「質子是這個值、銅原子核是這個值」，沒有念出數字。`【講義補充】` 講義第 2 頁：頻率 $\nu = \dfrac{\gamma H}{2\pi}$，每 1 特斯拉

| 原子核 | $\gamma/2\pi$ |
|---|---|
| ¹H（質子） | 42.6 MHz/T |
| ⁶³Cu | 11.3 MHz/T |

講義也註明：這和重力場中陀螺的進動一樣（角動量與重力）。

- 從外部照射**頻率等於進動頻率**的電磁波 → 共鳴，原子核吸收能量。例如 1 T 的磁場下，對質子照射 42.6 MHz 的電磁波就會共鳴吸收。
- 量子力學的說明在投影片的下一頁，老師省略。`【講義補充】` 講義第 3 頁的量子力學圖像：自旋 $I = \frac{1}{2}$ 的原子核在磁場中分裂成能量較高的一個狀態和能量較低的一個狀態，能量差和磁場成正比，$\Delta E = \dfrac{h}{2\pi}\gamma H$（$h$ 是 Planck 常數）。入射能量 $h\nu$ 等於 $\Delta E$ 的電磁波時，原子核被激發、吸收能量，所以共鳴條件是 $\nu = \dfrac{\gamma H}{2\pi}$——和古典的 Larmor 頻率相同。

**用來觀測物質內部**（[▶ 1:27:00](https://youtu.be/QSNfrC6rwpk?t=5220)）：作用在原子核上的磁場不只是外加磁場，還有原子、電子在物質內部產生的**內部磁場**。掃描電磁波頻率，看在哪個頻率能量突然被吸收，就知道那個原子核位置的磁場有多強 → 得知物質內部的狀態。

### 4.5 MRI

[▶ 1:28:00](https://youtu.be/QSNfrC6rwpk?t=5280)

**先看 X 光**：X 光被骨頭大量吸收、被肉吸收較少，底片上就出現濃淡 → X 光照片。但從某些方向照，骨頭重疊，只看到一個峰。從**很多方向**照、再合成推回原本的結構 → **X 光 CT（Computed Tomography）**：病人躺著，X 光源和偵測器相對、一起旋轉拍很多張。拍越多張越細，但 X 光對人體有害，不宜照太多。

**MRI**（[▶ 1:30:30](https://youtu.be/QSNfrC6rwpk?t=5430)）：

- 用電磁波和磁場，在適當頻率下對人體沒有影響。（頻率不對就不行——用微波爐的頻率會把人加熱。）
- 讓磁場強度**沿某個方向逐漸變化**（磁場梯度）。照射頻率 $\omega$ 的電磁波時，只有磁場剛好滿足 $\omega = \gamma H$ 的那一片會共鳴。吸收的能量多寡反映那裡有多少水 → 得到濃淡分布。
- 掃描頻率、改變梯度方向，再用 CT 的方式合成 → 斷層影像。
- 裝置：病人躺在**超導磁鐵**產生的強磁場中，再用**輔助線圈**加上任意方向的磁場梯度（例如從頭到腳逐漸變弱）。因為梯度方向可以任意改，所以**任意方向的斷面**都拍得到，例如腦的縱切面。
- 老師展示同一位閃到腰（椎間盤突出）患者的 X 光 CT 與 MRI：軟骨從脊椎突出、壓迫神經。X 光 CT 上軟骨拍不清楚，MRI 上看得很清楚。

---

## 5. 事務聯絡

[▶ 1:33:54](https://youtu.be/QSNfrC6rwpk?t=5634)

`【口頭】`

- 課程從第 1 回起都有錄影並在網路上公開（京大 OCW → 全學共通科目 → 物理 → 振動波動論 前川），複習很方便。YouTube 也有，但只會跳出單回、清單不好找。老師笑說自己以為講的是標準語，看了才發現京都腔很重。
- 物理不自己做習題就不會有實力。發**演習問題 No.1**，下週交。

---

## 6. 一頁速查表

**定常狀態** $x = A\cos\left(\omega t - \delta\right)$，$A = \dfrac{F/m}{\sqrt{\left(\omega_0^2 - \omega^2\right)^2 + 4\gamma^2\omega^2}}$，$\sin\delta = \dfrac{2m\gamma\omega A}{F}$。

**能量**

| 量 | 式子 | 關鍵一步 |
|---|---|---|
| 總能量 | $E = \frac{1}{2}m\omega^2A^2 + \frac{1}{2}m\left(\omega_0^2 - \omega^2\right)A^2\cos^2\left(\omega t - \delta\right)$ | $\sin^2 = 1 - \cos^2$ |
| 平均能量 | $\langle E \rangle = \frac{1}{4}m\left(\omega_0^2 + \omega^2\right)A^2$ | $\langle\cos^2\rangle = \frac{1}{2}$ |
| 阻力一週期的功 | $W_R = -2\pi m\gamma\omega A^2$ | $-2m\gamma\int_0^T\dot{x}^2dt$，$\int\sin^2 = T/2$ |
| 外力一週期的功 | $W_F = \pi FA\sin\delta = +2\pi m\gamma\omega A^2$ | $\int\cos\sin = 0$，$\int\cos^2 = T/2$ |

定常狀態：外力注入 = 阻力流出。

**功率（吸收能量）**

$$
P = m\gamma\omega^2A^2 = \frac{F^2\gamma\omega^2}{m\left[\left(\omega_0^2 - \omega^2\right)^2 + 4\gamma^2\omega^2\right]}
\approx \frac{F^2\gamma}{4m\left[\left(\omega - \omega_0\right)^2 + \gamma^2\right]}\ \left(\omega \approx \omega_0\right)
$$

- 峰在 $\omega_0$（不偏移），$P_{\max} = F^2/\left(4m\gamma\right)$。
- 半值半寬 $= \gamma$，半值全寬 $= 2\gamma$ → 由峰寬可量出阻力。
- $\gamma \to 0$：趨近 delta 函數。

**應用**：收音機（電阻小 → 選擇性好）、微波爐（2.45 GHz ↔ 水分子轉動）、NMR（Larmor 進動 $\omega = \gamma H$）、MRI（磁場梯度 + 共鳴 + CT 合成）。

---

## 7. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 一週期積分 $\int\cos\sin = 0$、$\int\cos^2 = T/2$ | 第 11 回 Fourier 係數（三角函數的正交性） |
| 共振曲線的寬度 $\propto \gamma$ | 第 14 回音階、弦的共鳴 |
| 外力 → 能量注入 | 第 12 回波動攜帶能量（電磁波） |

---

## 附：本集一句話總結

> **定常狀態下外力注入的能量全由阻力帶走；單位時間吸收的能量 $P\left(\omega\right)$ 的峰正好在固有振動數 $\omega_0$、半值半寬等於阻力參數 $\gamma$——這個能量共振讓收音機能選台、微波爐能只加熱水、NMR 和 MRI 能看見原子核和人體內部。**

---

*筆記依據前川覺「振動・波動論」第 6 回講義錄影逐字稿（YouTube 日語自動字幕，1:36:12）與第 6 回講義資料 PDF 整理。板書影格因 YouTube 存取限制本次未核對。*
