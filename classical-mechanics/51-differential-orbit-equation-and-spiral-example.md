---
course: 理論力學（二）（中興大學物理系，林立）
episode: 51
lecture: 2-2（二粒子聯心力問題的求解方法（續））
date: —
video: https://youtu.be/FAWbq6U5naQ
notes: 課本 `Thornton & Marion` Ch. 8 §8.4, Examples 8.1–8.3 (pp. 292–295)
---

# 第 51 集 · 2-2：二粒子聯心力問題的求解方法（續） [▶ 影片](https://youtu.be/FAWbq6U5naQ)

← 上一集：[50](50-solving-two-body-central-force.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[52](52-keplers-first-law-orbit-types.md) →

> **課程**：理論力學（二）（Classical Mechanics II），國立中興大學物理系 — 第 51 集
> **講者**：林立教授
> **來源**：YouTube 錄影逐字稿（46:40，whisper large-v3-turbo）＋ 黑板影格核對 ＋ 課本 `Thornton & Marion`（5th ed.）§8.4, Examples 8.1–8.3, pp. 292–295
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【Q&A】` 學生提問與講者回答
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「$u \equiv \frac{1}{r}$」聽成「小U定義成1分之1／二分之一」、「$U_{\text{eff}}$」聽成「you're effective」、「聯心力」聽成「联系力」、「$\dot\theta$」聽成「θ.」、「$\ddot r$」聽成「R對7的兩次權為分」、「EL 方程」聽成「Oiler Lagrange方程」、「二階常微分方程」聽成「二階長維分方程式」、「軌道／軌跡」聽成「回機／圍道／郭吉」、「$\ln$」聽成「log」、「排斥」聽成「台式」、「無窮遠」聽成「五重圓」、「離心力項」聽成「離心立項」、「$r$」聽成「2／二」等。02:35–04:45、07:20–09:40、12:50–15:45、19:55–21:15、26:50–28:30、34:15–34:55、40:05–40:50、42:10–43:45 為擦寫黑板空檔，字幕出現雜訊，略過。以下正文依黑板影格還原，不再逐處標註。

> 上一集從能量守恆導出的軌道積分公式含有「根號在分母」，往往並不好算。這一集改由**徑向運動方程**出發，透過關鍵代換 $u \equiv \dfrac{1}{r}$ 推出非常順手的**微分軌道方程**（Binet 方程）；接著連做課本第八章最前面三個連貫例題（對數螺線軌道 $r = ke^{a\theta}$），示範如何反求聯心力 $F\left(r\right) \propto -1/r^3$、解出 $\theta\left(t\right)$ 與 $r\left(t\right)$，並解開「明明是吸引力，為何粒子竟能跑到無窮遠」的精彩謎團（$E = 0$）！

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 推導微分軌道方程](#1-推導微分軌道方程)
  - [1.1 為什麼需要另一種軌道方程](#11-為什麼需要另一種軌道方程)
  - [1.2 變數變換 $u = 1/r$ 與完整推導](#12-變數變換-u--1r-與完整推導)
  - [1.3 微分軌道方程的兩種用法](#13-微分軌道方程的兩種用法)
- [2. 課本例題：對數螺線軌道](#2-課本例題對數螺線軌道)
  - [2.1 先畫出軌道形狀與廣義角](#21-先畫出軌道形狀與廣義角)
  - [2.2 反求聯心力、位能與等效位能](#22-反求聯心力位能與等效位能)
  - [2.3 求解角度與半徑隨時間的變化](#23-求解角度與半徑隨時間的變化)
  - [2.4 計算總能量：解開吸引型力為何能到無窮遠](#24-計算總能量解開吸引型力為何能到無窮遠)
- [3. 一頁速查表](#3-一頁速查表)
- [4. 與後續集數的連結](#4-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本（Thornton & Marion 5th ed.） |
|---|---|---|
| 由徑向方程與 $u \equiv 1/r$ 推導微分軌道方程 | [▶ 00:00](https://youtu.be/FAWbq6U5naQ?t=0) | §8.4, Eqs. (8.18)–(8.21) (pp. 292–293) |
| 例題（一）：由對數螺線 $r = ke^{a\theta}$ 反求聯心力 $F\left(r\right)$ 與 $U_{\text{eff}}\left(r\right)$ | [▶ 19:32](https://youtu.be/FAWbq6U5naQ?t=1172) | Example 8.1, Eq. (8.22) (p. 293) |
| 例題（二）：求 $\theta\left(t\right)$ 與 $r\left(t\right)$（含 Q&A：方向與吸斥判定） | [▶ 34:59](https://youtu.be/FAWbq6U5naQ?t=2099) | Example 8.2, Eqs. (8.23)–(8.26) (pp. 293–294) |
| 例題（三）：算總能量 $E = 0$ 與 $U_{\text{eff}}\left(r\right)$ 圖像驗證 | [▶ 41:51](https://youtu.be/FAWbq6U5naQ?t=2511) | Example 8.3, Eqs. (8.27)–(8.29) (pp. 294–295) |

> 符號對照：延續[第 50 集](50-solving-two-body-central-force.md)，$E$ 為相對系統總能量（內能）、$l = \mu r^2\dot\theta$ 為帶正負號的角動量、$U_{\text{eff}}\left(r\right)$ 為等效位能。課本 Examples 8.1–8.3 把軌道參數記為 $r = ke^{\alpha\theta}$，課堂記為 $r = ke^{a\theta}$。

---

## 1. 推導微分軌道方程

### 1.1 為什麼需要另一種軌道方程

[▶ 00:00](https://youtu.be/FAWbq6U5naQ?t=0)

[第 50 集](50-solving-two-body-central-force.md)最後由能量守恆推出的直接軌道積分式

$$
\theta\left(r\right) = \pm\int\frac{\frac{l}{\mu r^2}\,dr}{\sqrt{\frac{2}{\mu}\left[E - U_{\text{eff}}\left(r\right)\right]}}
$$

有一個實際缺點：被積函數裡 $U_{\text{eff}}\left(r\right)$ 藏在**分母的根號內**，常常並不好積分。因此這節改走另一條路，直接由**徑向運動方程**（第一個 EL 方程）推導出一條極好用的**二階微分軌道方程**。

---

### 1.2 變數變換 u = 1/r 與完整推導

[▶ 04:48](https://youtu.be/FAWbq6U5naQ?t=288)

**出發點**：折合質量系平面極坐標下的徑向運動方程，以及角動量守恆（以下假設 **$l \neq 0$**，可正可負，如此 $l$ 才能放在分母；$l = 0$ 時為一維徑向直線運動）：

$$
\mu\left(\ddot r - r\dot\theta^2\right) = -\frac{\partial U}{\partial r} = F\left(r\right), \qquad \dot\theta = \frac{l}{\mu r^2}
$$

**關鍵變數變換（後見之明）**：引入新應變數

$$
u \equiv \frac{1}{r} \qquad \left(r = \frac{1}{u}\right)
$$

**Step 1：計算 $\dfrac{du}{d\theta}$ 與 $\dot r$ 的關係** [▶ 06:21](https://youtu.be/FAWbq6U5naQ?t=381)

利用連鎖律 $\dfrac{d}{d\theta} = \dfrac{dt}{d\theta}\dfrac{d}{dt} = \dfrac{1}{\dot\theta}\dfrac{d}{dt}$：

$$
\frac{du}{d\theta} = \frac{d}{d\theta}\left(\frac{1}{r}\right) = \frac{1}{\dot\theta}\frac{d}{dt}\left(\frac{1}{r}\right)
= \frac{\mu r^2}{l}\left(-\frac{\dot r}{r^2}\right) = -\frac{\mu}{l}\,\dot r
$$

**Step 2：再對 $\theta$ 微分一次，把 $\ddot r$ 換成 $\dfrac{d^2 u}{d\theta^2}$** [▶ 10:15](https://youtu.be/FAWbq6U5naQ?t=615)

因 $\mu, l$ 皆為常數，再套用一次連鎖律：

$$
\frac{d^2 u}{d\theta^2} = -\frac{\mu}{l}\frac{d\dot r}{d\theta} = -\frac{\mu}{l}\frac{1}{\dot\theta}\frac{d\dot r}{dt}
= -\frac{\mu}{l}\left(\frac{\mu r^2}{l}\right)\ddot r = -\frac{\mu^2 r^2}{l^2}\,\ddot r
$$

反解 $\ddot r$，並將 $1/r^2$ 改寫為 $u^2$：

$$
\ddot r = -\frac{l^2}{\mu^2 r^2}\frac{d^2 u}{d\theta^2} = -\frac{l^2}{\mu^2}\,u^2\frac{d^2 u}{d\theta^2}
$$

**Step 3：把 $r\dot\theta^2$ 也換成 $u$** [▶ 11:51](https://youtu.be/FAWbq6U5naQ?t=711)

$$
r\dot\theta^2 = r\left(\frac{l}{\mu r^2}\right)^2 = \frac{l^2}{\mu^2 r^3} = \frac{l^2}{\mu^2}\,u^3
$$

**Step 4：代回徑向運動方程並化簡** [▶ 15:49](https://youtu.be/FAWbq6U5naQ?t=949)

$$
\mu\left(-\frac{l^2}{\mu^2}\,u^2\frac{d^2 u}{d\theta^2} - \frac{l^2}{\mu^2}\,u^3\right) = F\left(r\right)
\quad\Longrightarrow\quad
-\frac{l^2}{\mu}\,u^2\frac{d^2 u}{d\theta^2} - \frac{l^2}{\mu}\,u^3 = F\left(\frac{1}{u}\right)
$$

兩邊同除以 $-\dfrac{l^2}{\mu}u^2$，即得**微分軌道方程**（課本 Eqs. (8.20)–(8.21), p. 293）：

$$
\boxed{\frac{d^2 u}{d\theta^2} + u = -\frac{\mu}{l^2 u^2}\,F\left(\frac{1}{u}\right), \qquad u \equiv \frac{1}{r}}
$$

或直接寫回 $r$：

$$
\boxed{\frac{d^2}{d\theta^2}\left(\frac{1}{r}\right) + \frac{1}{r} = -\frac{\mu r^2}{l^2}\,F\left(r\right)}
$$

---

### 1.3 微分軌道方程的兩種用法

[▶ 17:55](https://youtu.be/FAWbq6U5naQ?t=1075)

這條二階常微分方程有兩種強大用法：
1. **順著用**：已知聯心力 $F\left(r\right)$（例如萬有引力 $F\left(r\right) = -k/r^2$），代入右邊解二階常微分方程，直接求出軌道 $r\left(\theta\right)$（下集用來證明克卜勒第一定律！）。
2. **反著用**：已知軌道形狀 $r\left(\theta\right)$，直接對 $1/r$ 求兩次導數代入左邊，**不用積分**就立刻算出是哪一種聯心力 $F\left(r\right)$ 造成這種軌道！

---

## 2. 課本例題：對數螺線軌道

### 2.1 先畫出軌道形狀與廣義角

[▶ 21:17](https://youtu.be/FAWbq6U5naQ?t=1277)

**題目**（`Thornton & Marion` Examples 8.1–8.3, pp. 293–295）：已知某聯心力場中的質點軌道為**對數螺線（logarithmic spiral）**：

$$
r\left(\theta\right) = k e^{a\theta} \qquad \left(k > 0,\ a\text{ 為常數；以下取 }a > 0\text{ 畫圖}\right)
$$

這裡的 $\theta \in \left(-\infty, +\infty\right)$ 是**廣義角**（不限於 $\left[0, 2\pi\right]$）：逆時針多繞一圈 $\theta$ 就加 $2\pi$，順時針多繞一圈就減 $2\pi$。
- $\theta = 0$ 時，$r = k$；
- 逆時針轉（$\theta \to +\infty$）：$r = ke^{a\theta}$ 指數暴漲趨近 $+\infty$，是一條迅速向外擴張的**無限軌道**；
- 順時針轉（$\theta \to -\infty$）：$r = ke^{a\theta} \to 0^+$，不斷繞圈向內螺旋逼近原點。
因此 $r$ 既無上限也無下限，可橫跨 $\left(0, +\infty\right)$！

---

### 2.2 反求聯心力、位能與等效位能

[▶ 28:32](https://youtu.be/FAWbq6U5naQ?t=1712)

由 $r = ke^{a\theta}$ 得 $\dfrac{1}{r} = \dfrac{1}{k}e^{-a\theta}$。求兩次對 $\theta$ 的導數：

$$
\frac{d}{d\theta}\left(\frac{1}{r}\right) = -\frac{a}{k}e^{-a\theta}, \qquad
\frac{d^2}{d\theta^2}\left(\frac{1}{r}\right) = \frac{\left(-a\right)^2}{k}e^{-a\theta} = \frac{a^2}{k}e^{-a\theta}
$$

代入微分軌道方程反解 $F\left(r\right)$（並用 $e^{-a\theta} = \dfrac{k}{r}$ 換回 $r$）：

$$
F\left(r\right) = -\frac{l^2}{\mu r^2}\left[\frac{d^2}{d\theta^2}\left(\frac{1}{r}\right) + \frac{1}{r}\right]
= -\frac{l^2}{\mu r^2}\left(\frac{a^2 + 1}{k}e^{-a\theta}\right)
= -\frac{l^2}{\mu r^2}\left(\frac{a^2 + 1}{k}\cdot\frac{k}{r}\right)
$$

$$
\boxed{F\left(r\right) = -\frac{l^2\left(1 + a^2\right)}{\mu r^3} < 0}
$$

（註：老師起初在板書上暫時漏了前面的負號，於 [▶ 30:38](https://youtu.be/FAWbq6U5naQ?t=1838) 立刻察覺並補回！）這是一個**吸引型的反三次方聯心力**（attractive inverse-cube central force）。

由 $F\left(r\right) = -\dfrac{dU}{dr}$（取無窮遠位能為零 $U\left(\infty\right) = 0$）積分求位能 $U\left(r\right)$，再加上離心位能項得等效位能 $U_{\text{eff}}\left(r\right)$ [▶ 31:45](https://youtu.be/FAWbq6U5naQ?t=1905)：

$$
U\left(r\right) = -\int F\left(r\right)dr = -\frac{l^2\left(1 + a^2\right)}{2\mu r^2}
$$

$$
\boxed{U_{\text{eff}}\left(r\right) = U\left(r\right) + \frac{l^2}{2\mu r^2} = -\frac{l^2\left(1 + a^2\right)}{2\mu r^2} + \frac{l^2}{2\mu r^2} = -\frac{l^2 a^2}{2\mu r^2} < 0}
$$

> **【Q&A】光看軌道方程，怎麼知道運動方向與受力是吸引還是排斥？** [▶ 34:59](https://youtu.be/FAWbq6U5naQ?t=2099)
> - **同學問**：如果只有軌道幾何方程 $r = ke^{a\theta}$，怎麼知道粒子是順時針還是逆時針走？又怎麼確定力是吸引還是排斥？
> - **老師答**：
>   1. **繞行方向**：無法光從軌道幾何得知，必須由初始條件決定的角動量 $l$ 之正負來決定（$l > 0 \implies \dot\theta > 0$ 逆時針向外；$l < 0 \implies \dot\theta < 0$ 順時針向內）。
>   2. **吸引或排斥**：看上面算出的 $F\left(r\right) = -\dfrac{l^2\left(1 + a^2\right)}{\mu r^3}$——因為出現的是 **$l^2 > 0$**，不管 $l > 0$ 還是 $l < 0$，$F\left(r\right)$ **永遠是負的**，所以確定是**吸引型**聯心力！

---

### 2.3 求解角度與半徑隨時間的變化

[▶ 39:09](https://youtu.be/FAWbq6U5naQ?t=2349)

利用角動量守恆 $\dot\theta = \dfrac{l}{\mu r^2}$ 並代入已知軌道 $r = ke^{a\theta}$：

$$
\frac{d\theta}{dt} = \frac{l}{\mu k^2 e^{2a\theta}} \quad\Longrightarrow\quad e^{2a\theta}\,d\theta = \frac{l}{\mu k^2}\,dt
$$

兩邊分別從 $t = 0$（對應 $\theta\left(0\right)$）積分到時刻 $t$（對應 $\theta\left(t\right)$）[▶ 40:51](https://youtu.be/FAWbq6U5naQ?t=2451)：

$$
\frac{1}{2a}\left[e^{2a\theta\left(t\right)} - e^{2a\theta\left(0\right)}\right] = \frac{l}{\mu k^2}\,t
\quad\Longrightarrow\quad
e^{2a\theta\left(t\right)} = \frac{2al}{\mu k^2}\,t + C, \qquad C \equiv e^{2a\theta\left(0\right)}
$$

兩邊取自然對數得 $\theta\left(t\right)$，代回 $r\left(t\right) = ke^{a\theta\left(t\right)} = k\sqrt{e^{2a\theta\left(t\right)}}$ 得 $r\left(t\right)$（對應課本 Eqs. (8.25)–(8.26), p. 294）：

$$
\boxed{\theta\left(t\right) = \frac{1}{2a}\ln\left(\frac{2al}{\mu k^2}\,t + C\right), \qquad r\left(t\right) = k\sqrt{\frac{2al}{\mu k^2}\,t + C} = \sqrt{\frac{2al}{\mu}\,t + k^2 C}}
$$

---

### 2.4 計算總能量：解開吸引型力為何能到無窮遠

[▶ 41:51](https://youtu.be/FAWbq6U5naQ?t=2511)

先前同學與老師都有個疑惑：既然 $F\left(r\right) < 0$ 是**吸引型**聯心力，為什麼這條螺線軌道竟然能讓粒子逃逸到 $r \to +\infty$？答案藏在總能量 $E$ 裡！

先用連鎖律算 $\dot r$（利用 $r = ke^{a\theta}$ 與 $\dot\theta = \dfrac{l}{\mu r^2}$）[▶ 43:49](https://youtu.be/FAWbq6U5naQ?t=2629)：

$$
\dot r = \frac{d}{dt}\left(ke^{a\theta}\right) = a\dot\theta\underbrace{\left(ke^{a\theta}\right)}_{=\,r} = a\left(\frac{l}{\mu r^2}\right)r = \frac{al}{\mu r}
$$

代入總能量公式 $E = \dfrac{1}{2}\mu\dot r^2 + U_{\text{eff}}\left(r\right)$：

$$
E = \frac{1}{2}\mu\left(\frac{al}{\mu r}\right)^2 + \frac{l^2}{2\mu r^2} - \frac{l^2\left(1 + a^2\right)}{2\mu r^2}
= \frac{l^2 a^2}{2\mu r^2} - \frac{l^2 a^2}{2\mu r^2}
= \boxed{0}
$$

**豁然開朗！** [▶ 45:52](https://youtu.be/FAWbq6U5naQ?t=2752)
畫出 $U_{\text{eff}}\left(r\right) = -\dfrac{l^2 a^2}{2\mu r^2}$ 的曲線：整條曲線全落在橫軸（$E = 0$）下方，在 $r \to 0^+$ 時掉向 $-\infty$，在 $r \to +\infty$ 時由下方趨近 $0$。
- 若總能量 $E < 0$，粒子確實會被綁住、跑不到無窮遠；
- 但這條對數螺線的總能量恰巧是 **$E = 0$**（正好踩在水平漸近線上，處處滿足 $E > U_{\text{eff}}\left(r\right)$），因此沒有轉折點，質點既能螺旋掉進原點（$l < 0$），也能一路螺旋逃逸到無窮遠（$l > 0$）！

---

## 3. 一頁速查表

| 項目 | 核心公式 | 關鍵推導 / 意義 |
|---|---|---|
| 變數代換 | $u \equiv \dfrac{1}{r}$ | $\dfrac{du}{d\theta} = -\dfrac{\mu}{l}\dot r$，$\ddot r = -\dfrac{l^2}{\mu^2}u^2\dfrac{d^2 u}{d\theta^2}$（要求 $l \neq 0$） |
| **微分軌道方程** | $\dfrac{d^2 u}{d\theta^2} + u = -\dfrac{\mu}{l^2 u^2}F\left(\dfrac{1}{u}\right)$ 或 $\dfrac{d^2}{d\theta^2}\left(\dfrac{1}{r}\right) + \dfrac{1}{r} = -\dfrac{\mu r^2}{l^2}F\left(r\right)$ | 順用：給 $F\left(r\right)$ 解軌道；反用：給軌道 $r\left(\theta\right)$ 直接微分求 $F\left(r\right)$ |
| 對數螺線軌道（Ex 8.1） | $r = ke^{a\theta} \implies F\left(r\right) = -\dfrac{l^2\left(1 + a^2\right)}{\mu r^3}$ | 吸引型反三次方聯心力（因 $l^2 > 0$，與繞行方向無關） |
| 等效位能 | $U\left(r\right) = -\dfrac{l^2\left(1+a^2\right)}{2\mu r^2}$，$U_{\text{eff}}\left(r\right) = -\dfrac{l^2 a^2}{2\mu r^2} < 0$ | 無轉折點（當 $E = 0$） |
| 時間演化（Ex 8.2） | $\theta\left(t\right) = \dfrac{1}{2a}\ln\left(\dfrac{2al}{\mu k^2}t + C\right)$，$r\left(t\right) = \sqrt{\dfrac{2al}{\mu}t + k^2 C}$ | 代入 $\dot\theta = \frac{l}{\mu r^2}$ 直接分離變數積分，$C = e^{2a\theta\left(0\right)}$ |
| 總能量（Ex 8.3） | $E = \frac{1}{2}\mu\left(\frac{al}{\mu r}\right)^2 - \frac{l^2 a^2}{2\mu r^2} = 0$ | 解開「吸引力卻能逃逸至無窮遠」的謎團 |

---

## 4. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 微分軌道方程 $\dfrac{d^2 u}{d\theta^2} + u = -\dfrac{\mu}{l^2 u^2}F\left(\dfrac{1}{u}\right)$ | [第 52 集（2-3）](52-keplers-first-law-orbit-types.md)、第 54 集（3-1）：整理為求解聯心力問題的三個武器之一，代入萬有引力 $F\left(r\right) = -k/r^2$ 推出克卜勒第一定律（橢圓軌道） |
| 有效位能與軌道穩定性、開放／封閉軌道 | 第 56–58 集（3-3 ～ 4-2）：軌道封閉性、穩定性與軌道進動 |

---

## 附：本集一句話總結

> **引進 $u \equiv 1/r$ 把徑向運動方程化為二階微分軌道方程 $\dfrac{d^2 u}{d\theta^2} + u = -\dfrac{\mu}{l^2 u^2}F\left(\dfrac{1}{u}\right)$，不只順解軌道更輕鬆，反過來也能直接微分求出對數螺線背後的反三次方吸引力，並算出其總能量恰好為 $E = 0$。**

---

*筆記依據林立教授「理論力學（二）」2-2 錄影逐字稿（whisper large-v3-turbo，46:40）、黑板影格核對與課本 `Thornton & Marion`（5th ed.）§8.4 整理。*
