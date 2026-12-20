---
course: 電磁學（一）（中興大學物理系）
episode: 25
lecture: 電磁學（一）9-1 電偶極
date: 2020-11-03（YouTube 上傳日）
video: https://youtu.be/bTV-llZQ6CE
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §3.4.2（p. 154）、§3.4.4（pp. 158–159，Eqs. 3.102–3.103）、Problem 3.36（p. 160）（PDF pp. 173, 177–179）
---

# 第 25 集 · 電磁學（一）9-1：真實電偶極的遠場泰勒展開、理想電偶極與座標無關通式 [▶ 影片](https://youtu.be/bTV-llZQ6CE)

← 上一集：[024（靜電學的例題六七八九）](024-electrostatics-examples-6-7-8-9.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[026（靜電荷分布的靜電勢能）](026-electrostatic-energy-1.md) →

> **課程**：電磁學（一）（Electromagnetism I），國立中興大學物理學系 — 第 25 集
> **講者**：中興大學物理系教授（姓名見第 1 集待確認）
> **來源**：YouTube 錄影逐字稿（57:38，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §3.4.2、§3.4.4（SI 單位制）
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 在開頭 `00:00` 出現雜訊「默德昌…」為靜音幻覺；其餘常見聽錯包括「電偶極」→ 電偶旗／電污級／電郵級／電奧機、「間距 $d$」→ 小低／小弟／小滴、「無量綱」→ 無量鋼、「領先非零項」→ 領弦的非領向／飛靈向、「奇次方」→ 七次方、「近似」→ 禁詞／近視、「埃（angstrom）」→ 奧斯坦、「點粒子」→ 點例子、「各向同性」→ 各項同性、「草寫 $\mathscr{r}$」→ 槽寫／曹寫的 R、「幾何法」→ 起合法。板書安靜空檔（`22:45–23:45`、`32:12–32:42`、`36:37`、`44:19–44:49`、`47:14–48:14`）的字幕組字樣為 whisper 靜音幻覺，正文略過。

> 這一集完整建構電磁學極為核心的基本模型——**電偶極（electric dipole）**：先由一對 $\pm q$ 點電荷出發寫出精確靜電勢；接著針對**遠處（$d/r \ll 1$）**示範細膩的二項式泰勒展開（點出二次與三次小參數的多重來源、奇次相加偶次相消規律，以及截斷近似與實驗靈敏度的關係），取負梯度得遠處近似電場；隨後透過 $q\to\infty,\ d\to 0^+,\ qd = p$ 定義**理想電偶極（有方向性的點粒子）**，證明上述近似對理想電偶極成為**全空間嚴格精確解**；最後用「$2\cos\theta = 3\cos\theta - \cos\theta$」的巧變，將位於原點指向 $+z$ 的特例逐步推廣為**任意方向、任意位置 $\vec{r}'$ 的座標無關通式**。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 真實電偶極的定義與精確靜電勢](#1-真實電偶極的定義與精確靜電勢)
- [2. 遠處（$d/r \ll 1$）的泰勒展開與近似靜電勢／靜電場](#2-遠處dr-ll-1的泰勒展開與近似靜電勢靜電場)
  - [2.1 無量綱小參數 $d/r$ 與二項式展開（高階項的多重來源）](#21-無量綱小參數-dr-與二項式展開高階項的多重來源)
  - [2.2 奇偶相消規律、近似的物理意義與球座標負梯度](#22-奇偶相消規律近似的物理意義與球座標負梯度)
- [3. 理想電偶極（Ideal Electric Dipole）：有方向性的點粒子](#3-理想電偶極ideal-electric-dipole有方向性的點粒子)
- [4. 推廣至任意方向、任意位置的座標無關最一般公式](#4-推廣至任意方向任意位置的座標無關最一般公式)
  - [4.1 靜電勢 $V\left(\vec{r}\right)$ 的兩步推廣](#41-靜電勢-vleftrright-的兩步推廣)
  - [4.2 靜電場 $\vec{E}\left(\vec{r}\right)$ 的巧變與兩步推廣](#42-靜電場-veceleftrright-的巧變與兩步推廣)
- [5. 一頁速查表](#5-一頁速查表)
- [6. 與後續集數的連結](#6-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本（Griffiths 4th Ed.） |
|---|---|---|
| 電偶極定義（$\vec{p} = q\vec{d}$）與精確靜電勢 | [▶ 00:00](https://youtu.be/bTV-llZQ6CE?t=0) | §3.4.2（p. 154） |
| 遠處（$d/r \ll 1$）泰勒展開、多重來源分析與奇偶抵消 | [▶ 04:33](https://youtu.be/bTV-llZQ6CE?t=273) | §3.4.1–3.4.2（pp. 151–155） |
| 近似截斷的物理觀念與球座標負梯度求 $\vec{E}$ | [▶ 26:45](https://youtu.be/bTV-llZQ6CE?t=1605)、[▶ 48:44](https://youtu.be/bTV-llZQ6CE?t=2924) | §3.4.4 Eq. 3.103（p. 158） |
| 理想電偶極定義（$q\to\infty,\ d\to 0^+,\ qd=p$）與精確解 | [▶ 35:47](https://youtu.be/bTV-llZQ6CE?t=2147) | §3.4.4 Fig. 3.37（p. 159） |
| 推廣至任意方向與任意位置的座標無關通式 | [▶ 50:18](https://youtu.be/bTV-llZQ6CE?t=3018) | Problem 3.36（p. 160） |

---

## 1. 真實電偶極的定義與精確靜電勢

[▶ 00:00](https://youtu.be/bTV-llZQ6CE?t=0)

- **定義**：由兩個帶電量相等、符號相反的點電荷 $+q$ 與 $-q$（$q > 0$）相隔一小段距離 $d$ 組成。
- **電偶極矩（electric dipole moment）** 是一個向量，方向規定為**由負電荷指向正電荷**（單位向量 $\vec{e}_d$），大小為 $p = qd$：
  $$
  \vec{p} \equiv qd\,\vec{e}_d = q\vec{d}
  $$
- **先取特殊幾何配置便於計算**：將電偶極中心置於原點、方向沿 $+z$ 軸（$+q$ 位於 $+\frac{d}{2}\vec{e}_z$，$-q$ 位於 $-\frac{d}{2}\vec{e}_z$，故 $\vec{p} = qd\,\vec{e}_z$）。
- **用三維 $\delta$ 函數寫體電荷密度**（[▶ 03:01](https://youtu.be/bTV-llZQ6CE?t=181)）：
  $$
  \rho\left(\vec{r}'\right) = q\,\delta^3\left(\vec{r}' - \frac{d}{2}\vec{e}_z\right) - q\,\delta^3\left(\vec{r}' + \frac{d}{2}\vec{e}_z\right)
  $$
- **先算純量靜電勢 $V$ 再取負梯度（方法五較簡便）**（取無窮遠 $V = 0$，附加常數 $C = 0$）：
  $$
  V\left(\vec{r}\right) = \frac{q}{4\pi\epsilon_0}\left(\frac{1}{\left|\vec{r} - \frac{d}{2}\vec{e}_z\right|} - \frac{1}{\left|\vec{r} + \frac{d}{2}\vec{e}_z\right|}\right)
  $$
  精確靜電場為 $\vec{E} = -\nabla V$，到此無法進一步化簡；更有物理意義的是探討**遠處**的近似行為。

---

## 2. 遠處（$d/r \ll 1$）的泰勒展開與近似靜電勢／靜電場

[▶ 04:33](https://youtu.be/bTV-llZQ6CE?t=273)

### 2.1 無量綱小參數 $d/r$ 與二項式展開（高階項的多重來源）

- **什麼是「遠處」？** 場點到原點距離 $r \equiv \left|\vec{r}\right|$ 遠大於偶極間距 $d$，寫成無量綱比值更佳：
  $$
  \frac{d}{r} \ll 1
  $$
  【口頭】無量綱量的數值與公分、公尺、英吋、公里或光年等單位選擇完全無關。
- 同樣切記**先對純量 $V$ 做近似，再取負梯度得近似 $\vec{E}$**（避免直接對向量做近似的繁瑣）。
- **寫成球座標變數 $\left(r, \theta\right)$**（[▶ 08:13](https://youtu.be/bTV-llZQ6CE?t=493)）：
  - 注意本問題因電偶極有指向性，破壞球對稱，僅具繞 $z$ 軸的**圓柱（軸）對稱**（故與 $\phi$ 無關），但採用球座標變數 $\left(r, \theta\right)$ 表達遠場最為方便。
  - 利用 $\left|\vec{v}\right| = \left(\vec{v}\cdot\vec{v}\right)^{1/2}$ 及 $\vec{e}_z\cdot\vec{r} = r\cos\theta$，提出 $r^2$：
    $$
    \frac{1}{\left|\vec{r} \mp \frac{d}{2}\vec{e}_z\right|} = \left(r^2 \mp r d\cos\theta + \frac{d^2}{4}\right)^{-1/2} = \frac{1}{r}\left[1 + \left(\mp\frac{d}{r}\cos\theta + \frac{d^2}{4r^2}\right)\right]^{-1/2}
    $$
- **套用二項式泰勒展開**（[▶ 11:49](https://youtu.be/bTV-llZQ6CE?t=709)）：
  $$
  \left(1 + x\right)^\alpha = 1 + \alpha x + \frac{\alpha\left(\alpha - 1\right)}{2!}x^2 + \frac{\alpha\left(\alpha - 1\right)\left(\alpha - 2\right)}{3!}x^3 + \cdots
  $$
  代入 $\alpha = -\dfrac{1}{2}$ 與 $x = \mp\dfrac{d}{r}\cos\theta + \dfrac{d^2}{4r^2}$：
  $$
  \left(1 + x\right)^{-1/2} = 1 - \frac{1}{2}\left(\mp\frac{d}{r}\cos\theta + \frac{d^2}{4r^2}\right) + \frac{\left(-\frac{1}{2}\right)\left(-\frac{3}{2}\right)}{2!}\left(\mp\frac{d}{r}\cos\theta + \frac{d^2}{4r^2}\right)^2 + \cdots
  $$
- **重要細心點（按小參數 $d/r$ 的冪次整理時的高階多重來源）**（[▶ 13:56](https://youtu.be/bTV-llZQ6CE?t=836)）：
  由於 $x$ 內部同時包含 $\left(d/r\right)^1$ 與 $\left(d/r\right)^2$：
  - $\left(d/r\right)^0$ 與 $\left(d/r\right)^1$ 各只有 **1 個來源**（分別為常數 $1$ 與泰勒一階項的 $\pm\frac{1}{2}\frac{d}{r}\cos\theta$）；
  - $\left(d/r\right)^2$ 來自 **2 個來源**（泰勒一階項的 $-\frac{1}{8}\frac{d^2}{r^2}$ 加上二階項的 $+\frac{3}{8}\frac{d^2}{r^2}\cos^2\theta$）；
  - $\left(d/r\right)^3$ 同樣來自 **2 個來源**（二階項交叉項加上三階項）！切勿漏項。

### 2.2 奇偶相消規律、近似的物理意義與球座標負梯度

[▶ 20:03](https://youtu.be/bTV-llZQ6CE?t=1203)

1. **兩項相減**：將取減號項（$+q$）減去取加號項（$-q$）：
   - **所有偶次方項（$\left(d/r\right)^0, \left(d/r\right)^2, \left(d/r\right)^4, \dots$）因正負相同而全數相消！**
   - **所有奇次方項（$\left(d/r\right)^1, \left(d/r\right)^3, \left(d/r\right)^5, \dots$）因符號相反（正減負）而加倍相加！**
   - 乘回最前面抽出的 $1/r$，得嚴格展開式（[▶ 24:41](https://youtu.be/bTV-llZQ6CE?t=1481)）：
     $$
     V\left(\vec{r}\right) = \frac{q}{4\pi\epsilon_0}\left[\frac{d\cos\theta}{r^2} + \mathcal{O}\left(\frac{d^3}{r^4}\right)\right]
     $$
     領先的非零項為 $\dfrac{qd\cos\theta}{4\pi\epsilon_0 r^2} = \dfrac{p\cos\theta}{4\pi\epsilon_0 r^2}$，下一個非零修正項為 $\mathcal{O}\left(d^3/r^4\right)$ 階。

2. **【口頭】泰勒展開與「做近似」的物理準則**（[▶ 26:45](https://youtu.be/bTV-llZQ6CE?t=1605)）：
   - 保留無窮多項的泰勒級數是**嚴格等號**；所謂「做近似」，是依小參數低冪次到高冪次排列後，**依實驗儀器的靈敏度（或理論精度需求）在某一階截斷**，捨棄儀器根本測不到的高階小項。
   - 取最粗略近似（僅保留領先非零項）：
     $$
     V\left(\vec{r}\right) \approx \frac{p\cos\theta}{4\pi\epsilon_0 r^2}
     $$

3. **取球座標負梯度得遠處近似電場**（[▶ 33:42](https://youtu.be/bTV-llZQ6CE?t=2022)、並於 [▶ 48:44](https://youtu.be/bTV-llZQ6CE?t=2924) 修正 $E_\theta$ 分母為 $r^3$）：
   因軸對稱 $\partial V / \partial\phi = 0$，僅剩 $r$ 與 $\theta$ 分量：
   $$
   E_r = -\frac{\partial V}{\partial r} \approx \frac{2p\cos\theta}{4\pi\epsilon_0 r^3}, \qquad E_\theta = -\frac{1}{r}\frac{\partial V}{\partial \theta} \approx \frac{p\sin\theta}{4\pi\epsilon_0 r^3}, \qquad E_\phi = 0
   $$
   合併寫成：
   $$
   \vec{E}\left(\vec{r}\right) \approx \frac{p}{4\pi\epsilon_0 r^3}\left(2\cos\theta\,\vec{e}_r + \sin\theta\,\vec{e}_\theta\right)
   $$
   （老師於 `49:14` 自抓板書 $E_\theta$ 原漏寫成 $1/r^2$，補回 $1/r^3$ 並提醒兩項量綱必須相同才能相加！）

---

## 3. 理想電偶極（Ideal Electric Dipole）：有方向性的點粒子

[▶ 35:47](https://youtu.be/bTV-llZQ6CE?t=2147)

如同熱力學中的「理想氣體」，**理想電偶極（ideal / pure electric dipole）**是真實世界中不存在的理論虛擬模型：

- **嚴格極限定義**：
  $$
  q \to +\infty, \qquad d \to 0^+, \qquad \text{同時維持 } p \equiv qd = \text{有限正常數}
  $$
  （真實世界分子級電偶極的 $d$ 雖可小至數個埃［$\text{Å}$］、肉眼不可見，但終究是有限正數，不等於 $0^+$。）
- **獨特物理本質**（[▶ 39:42](https://youtu.be/bTV-llZQ6CE?t=2382)）：
  - 理想電偶極是一個**具有方向性的點粒子**！
  - 對比**點電荷**：點電荷也是點粒子，但**沒有方向性**（電力線各向同性均勻輻射）；理想電偶極則保留了偶極方向 $\vec{p}$，電力線呈**軸對稱**分布。
- **全空間精確解**（[▶ 45:49](https://youtu.be/bTV-llZQ6CE?t=2749)）：
  在 $d \to 0^+,\ qd = p$ 極限下，遠場展開中的所有高階項（$\propto q d^3 = p d^2 \to 0$ 等）**嚴格歸零**！因此對位於原點、指向 $+z$ 的理想電偶極而言，下列式子在**全空間任意點（包含很靠近原點的點，不限遠處！）皆為嚴格等式**：
  $$
  V\left(\vec{r}\right) = \frac{p\cos\theta}{4\pi\epsilon_0 r^2}, \qquad \vec{E}\left(\vec{r}\right) = \frac{p}{4\pi\epsilon_0 r^3}\left(2\cos\theta\,\vec{e}_r + \sin\theta\,\vec{e}_\theta\right)
  $$

---

## 4. 推廣至任意方向、任意位置的座標無關最一般公式

[▶ 50:18](https://youtu.be/bTV-llZQ6CE?t=3018)

上面兩式依賴兩個特殊假設：① 理想電偶極位在**原點**；② 方向剛好沿 **$+z$ 軸**。以下分兩步徹底解除這兩個限制：

### 4.1 靜電勢 $V\left(\vec{r}\right)$ 的兩步推廣

1. **仍位原點，但方向 $\vec{p}$ 任意**：辨認出原本的 $\theta$ 其實是場點單位向量 $\vec{e}_r$ 與 $\vec{p}$ 之間的夾角，即 $p\cos\theta = \vec{p}\cdot\vec{e}_r$：
   $$
   V\left(\vec{r}\right) = \frac{\vec{p}\cdot\vec{e}_r}{4\pi\epsilon_0 r^2}
   $$
2. **位置也推廣至任意源點 $\vec{r}'$**：原式中的 $r$ 其實是場點 $\vec{r}$ 到偶極位置 $\vec{r}'$ 的相對距離 $\mathscr{r} \equiv \left|\vec{r} - \vec{r}'\right|$，$\vec{e}_r$ 則是相對位置單位向量 $\vec{e}_{\mathscr{r}} \equiv \vec{\mathscr{r}} / \mathscr{r}$，故最一般形式為：
   $$
   V\left(\vec{r}\right) = \frac{\vec{p}\cdot\vec{e}_{\mathscr{r}}}{4\pi\epsilon_0 \mathscr{r}^2} = \frac{\vec{p}\cdot\vec{\mathscr{r}}}{4\pi\epsilon_0 \mathscr{r}^3}
   $$

### 4.2 靜電場 $\vec{E}\left(\vec{r}\right)$ 的巧變與兩步推廣

[▶ 53:55](https://youtu.be/bTV-llZQ6CE?t=3235)

1. **關鍵代數巧變（把 $2$ 寫成 $3 - 1$）**：
   將原點 $+z$ 方向的電場拆項重組：
   $$
   2\cos\theta\,\vec{e}_r + \sin\theta\,\vec{e}_\theta = 3\cos\theta\,\vec{e}_r - \left(\cos\theta\,\vec{e}_r - \sin\theta\,\vec{e}_\theta\right)
   $$
   無論從純代數（球座標轉換矩陣）或幾何投影皆可立見：
   $$
   \cos\theta\,\vec{e}_r - \sin\theta\,\vec{e}_\theta = \vec{e}_z
   $$
   因此原點 $+z$ 方向公式化為：
   $$
   \vec{E}\left(\vec{r}\right) = \frac{1}{4\pi\epsilon_0 r^3}\left(3p\cos\theta\,\vec{e}_r - p\vec{e}_z\right)
   $$
2. **推廣至任意方向 $\vec{p}$（仍位原點）**：辨認 $p\cos\theta = \vec{p}\cdot\vec{e}_r$ 與 $p\vec{e}_z = \vec{p}$：
   $$
   \vec{E}\left(\vec{r}\right) = \frac{1}{4\pi\epsilon_0 r^3}\left[3\left(\vec{p}\cdot\vec{e}_r\right)\vec{e}_r - \vec{p}\right]
   $$
3. **推廣至任意位置 $\vec{r}'$（最一般、座標無關通式）**（[▶ 56:00](https://youtu.be/bTV-llZQ6CE?t=3360)）：將 $r \to \mathscr{r},\ \vec{e}_r \to \vec{e}_{\mathscr{r}}$：
   $$
   \vec{E}\left(\vec{r}\right) = \frac{1}{4\pi\epsilon_0 \mathscr{r}^3}\left[3\left(\vec{p}\cdot\vec{e}_{\mathscr{r}}\right)\vec{e}_{\mathscr{r}} - \vec{p}\right]
   $$

---

## 5. 一頁速查表

| 項目 | 公式（SI 制） | 推導關鍵一步 |
|---|---|---|
| **電偶極矩** | $\vec{p} = q\vec{d}$（由 $-q$ 指向 $+q$） | 理想電偶極：$q\to\infty,\ d\to 0^+,\ qd = p$ 有限 |
| **原點 $+z$ 方向（遠場近似／理想精確）** | $V = \dfrac{p\cos\theta}{4\pi\epsilon_0 r^2}$<br>$\vec{E} = \dfrac{p}{4\pi\epsilon_0 r^3}\left(2\cos\theta\,\vec{e}_r + \sin\theta\,\vec{e}_\theta\right)$ | 對 $V$ 按 $d/r \ll 1$ 做二項式展開，偶次相消、奇次加倍；取球座標 $-\nabla V$（$E \propto 1/r^3$） |
| **最一般座標無關通式（任意 $\vec{p}$、任意位置 $\vec{r}'$）** | $V\left(\vec{r}\right) = \dfrac{\vec{p}\cdot\vec{e}_{\mathscr{r}}}{4\pi\epsilon_0 \mathscr{r}^2}$<br>$\vec{E}\left(\vec{r}\right) = \dfrac{1}{4\pi\epsilon_0 \mathscr{r}^3}\left[3\left(\vec{p}\cdot\vec{e}_{\mathscr{r}}\right)\vec{e}_{\mathscr{r}} - \vec{p}\right]$ | 令 $2\cos\theta\,\vec{e}_r + \sin\theta\,\vec{e}_\theta = 3\cos\theta\,\vec{e}_r - \vec{e}_z$，再把 $p\cos\theta \to \vec{p}\cdot\vec{e}_{\mathscr{r}}$、$r \to \mathscr{r}$ |

---

## 6. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 遠場依 $d/r$ 做泰勒展開（領先項 $\propto 1/r^2$）與電偶極矩 $\vec{p}$ | 第 046–048 集（16-1～16-3 一般靜電勢的多極展開：單極、偶極、四極） |
| 座標無關電偶極勢 $V = \dfrac{\vec{p}\cdot\vec{e}_{\mathscr{r}}}{4\pi\epsilon_0\mathscr{r}^2}$ | 第 050–052 集（電磁學二 1-1～1-3：絕緣介質極化、電偶極受力與力矩、極化物質之靜電勢） |
| 理想電偶極場形（$1/r^3$ 靜場）與時變輻射場（$1/r$）對比 | 第 142–145 集（電磁學三：電偶極輻射） |

---

## 附：本集一句話總結

> **真實電偶極在遠處的靜電勢展開中偶次項全消、奇次項倍增，取 $q\to\infty,\ d\to 0^+$ 的理想電偶極極限即得全空間精確的座標無關公式 $V = \frac{\vec{p}\cdot\vec{e}_{\mathscr{r}}}{4\pi\epsilon_0\mathscr{r}^2}$ 與 $\vec{E} = \frac{1}{4\pi\epsilon_0\mathscr{r}^3}\left[3\left(\vec{p}\cdot\vec{e}_{\mathscr{r}}\right)\vec{e}_{\mathscr{r}} - \vec{p}\right]$。**

---

*筆記依據中興大學物理系「電磁學（一）」9-1 錄影逐字稿（whisper large-v3-turbo，57:38）與課本 Griffiths Introduction to Electrodynamics 4th Ed. §3.4.2、§3.4.4 整理。*
