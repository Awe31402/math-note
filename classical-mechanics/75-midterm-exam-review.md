---
course: 理論力學（二）（中興大學物理系，林立）
episode: 75
lecture: 10-1（檢討期中考）
date: —
video: https://youtu.be/ARTQxUBP1M0
notes: 習題／期中考檢討課；對應課本 `Thornton & Marion` Ch. 8–9
---

# 第 75 集 · 10-1：檢討期中考 [▶ 影片](https://youtu.be/ARTQxUBP1M0)

← 上一集：[74](74-equation-of-motion-near-earth-surface-continued.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[76](76-coriolis-force-effects.md) →

> **課程**：理論力學（二）（Classical Mechanics II），國立中興大學物理系 — 第 75 集
> **講者**：林立教授
> **來源**：YouTube 錄影逐字稿（73:23，whisper large-v3-turbo）＋ 黑板影格核對 ＋ 課本 `Thornton & Marion`（5th ed.）Ch. 8–9
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「質心」聽成「直心」、「聯心力」聽成「連心力」、「常向量」聽成「長相量／長向量」、「$\varepsilon$（離心率／回復係數）」聽成「Y／ipsal／Ipsl」、「$r_{\min}$」聽成「r面／R mean」、「$E$」聽成「1／一」、「古典折返點」聽成「古典折翻點」、「雙曲線」聽成「雙矩線」、「$\psi$」聽成「Puxi／PuC／普C／普希／普世」、「打靶」聽成「打把」、「拉塞福散射」聽成「拉塞浮散射」、「投機取巧」聽成「抽機取巧」等。09:20–10:40、11:30–12:10、20:00–21:10、25:20–26:00、27:30–28:45、36:15–37:30、38:15–38:50、40:45–41:20、43:40–44:10、46:30–47:05、58:00–59:05、1:00:50–1:01:30 為擦寫黑板空檔，字幕出現雜訊，略過。以下正文依黑板影格還原，不再逐處標註。

> 本集為期中考檢討課，共講解**六道考題**：第 1–4 題涵蓋第八章二粒子聯心力問題（角動量守恆觀念辨析、排斥型反平方力軌道雙解法、等面積定律與第三定律適用場合辨析、由初態判定軌道形狀），第 5–6 題涵蓋第九章二粒子散射（回復係數 $\varepsilon = \frac{1}{2}$ 的非彈性打靶反彈條件、吸引型拉塞福散射）。

---

## 目錄

- [0. 這堂課怎麼進行](#0-這堂課怎麼進行)
- [1. 第一題：孤立二粒子系統總角動量拆解的兩個觀念問題](#1-第一題孤立二粒子系統總角動量拆解的兩個觀念問題)
- [2. 第二題：排斥型反平方聯心力的軌道方程（兩種解法）](#2-第二題排斥型反平方聯心力的軌道方程兩種解法)
- [3. 第三題：替小華解惑——等面積定律與第三定律的適用場合](#3-第三題替小華解惑等面積定律與第三定律的適用場合)
- [4. 第四題：由初態判定萬有引力下的軌道形狀](#4-第四題由初態判定萬有引力下的軌道形狀)
- [5. 第五題：二粒子打靶非彈性碰撞的反彈條件](#5-第五題二粒子打靶非彈性碰撞的反彈條件)
- [6. 第六題：吸引型拉塞福散射](#6-第六題吸引型拉塞福散射)

---

## 0. 這堂課怎麼進行

| 題號 | 影片時間 | 考點歸屬 | 核心結論 |
|---|---|---|---|
| 第 1 題 | [▶ 00:00](https://youtu.be/ARTQxUBP1M0?t=0) | Ch. 8 角動量守恆 | $\vec V\left(0\right)t \times \vec V\left(0\right) = \vec 0$；$\frac{d\vec L}{dt} = \vec\tau_{\text{外}}$ 已隱含內力沿連線 |
| 第 2 題 | [▶ 10:42](https://youtu.be/ARTQxUBP1M0?t=642) | Ch. 8 排斥型反平方力 | $\frac{r_3}{r} = -1 + \varepsilon\cos\theta$，$\varepsilon = \sqrt{1 + \frac{2El^2}{\mu k^2}} > 1$（雙曲線） |
| 第 3 題 | [▶ 37:31](https://youtu.be/ARTQxUBP1M0?t=2251) | Ch. 8 兩定律適用場合 | 第二定律比同一行星不同位置；第三定律比同恆星系不同行星 |
| 第 4 題 | [▶ 47:06](https://youtu.be/ARTQxUBP1M0?t=2826) | Ch. 8 初態定軌道 | 正圓 $V_0 = \sqrt{\frac{k}{\mu r\left(0\right)}}$；(2) $\varepsilon = \frac{3}{4}$ 橢圓；(3) $\varepsilon = \frac{\sqrt{3}}{2}$ 橢圓 |
| 第 5 題 | [▶ 57:06](https://youtu.be/ARTQxUBP1M0?t=3426) | Ch. 9 非彈性打靶（$\varepsilon = \frac{1}{2}$） | $\frac{m_1}{m_2} > \frac{1}{2}$ 二對一絕不反彈；$\frac{m_1}{m_2} < \frac{1}{2}$ 一對一可能反彈 |
| 第 6 題 | [▶ 1:07:32](https://youtu.be/ARTQxUBP1M0?t=4052) | Ch. 9 吸引型拉塞福散射 | $E > 0$ 雙曲線；結果只含 $k^2$，故 $\sigma'\left(\theta'\right)$ 與 $\sigma_{\text{tot}} = +\infty$ 和排斥型完全相同 |

---

## 1. 第一題：孤立二粒子系統總角動量拆解的兩個觀念問題

[▶ 00:00](https://youtu.be/ARTQxUBP1M0?t=0)

### 題目

在慣性系中，二粒子聯心力孤立系統的總角動量可拆解為兩項：

$$
\vec L = M\vec R_{CM}\times\dot{\vec R}_{CM} + \mu\vec r\times\dot{\vec r}
$$

1. 當質心做非零等速運動（$\dot{\vec R}_{CM} = \vec V\left(0\right) \neq \vec 0$）時，位置向量 $\vec R_{CM}\left(t\right)$ 明顯隨時間 $t$ 變化，如何從直觀上直接看出 $M\vec R_{CM}\times\dot{\vec R}_{CM}$ 仍是常向量？
2. 證明第二項 $\mu\vec r\times\dot{\vec r}$ 為常向量有兩種論證：① 直接微分得 $\vec r\times\vec F_{12} = \vec 0$（明顯用到內力沿連線方向）；② 由孤立系統 $\frac{d\vec L}{dt} = \vec 0$ 減去第一項導數為零得證（表面上似乎沒用到內力沿連線）。兩者之間有無矛盾？

### 解法

1. **第一小題**：因孤立系統質心等速運動，$\dot{\vec R}_{CM} = \vec V\left(0\right) = \text{常向量}$，積分得 $\vec R_{CM}\left(t\right) = \vec V\left(0\right)t + \vec R_{CM}\left(0\right)$。代入展開：
   $$
   M\vec R_{CM}\left(t\right)\times\dot{\vec R}_{CM} = M\underbrace{\left(\vec V\left(0\right)t \times \vec V\left(0\right)\right)}_{=\,\vec 0} + M\vec R_{CM}\left(0\right)\times\vec V\left(0\right) = \text{常向量}
   $$
   含時間 $t$ 的項因自身外積為零而自動消掉，只剩下常向量的外積！

2. **第二小題**：**完全沒有矛盾！** 論證 ② 所使用的總角動量定理 $\dfrac{d\vec L}{dt} = \vec\tau_{\text{外}}$（孤立系統 $\vec\tau_{\text{外}} = \vec 0$），在理論力學（一）第二章推導質點系角動量定理時，**早就已經用到了「所有成對內力皆沿兩質點連線方向」**（牛頓第三定律強形式）來消去內力矩。因此這個條件已隱含在 $\frac{d\vec L}{dt} = \vec 0$ 裡。

---

## 2. 第二題：排斥型反平方聯心力的軌道方程（兩種解法）

[▶ 10:42](https://youtu.be/ARTQxUBP1M0?t=642)

### 題目

在折合質量系中，質點受**排斥型**反平方聯心力 $F\left(r\right) = +\dfrac{k}{r^2}$（$k > 0$，$U\left(r\right) = +\dfrac{k}{r}$）作用，且 $l \neq 0$。求其運動軌跡並判定曲線形狀。

### 解法一：解二階微分軌道方程

[▶ 12:11](https://youtu.be/ARTQxUBP1M0?t=731)

將 $F\left(r\right) = +\dfrac{k}{r^2}$ 代入微分軌道方程（要求 $l \neq 0$）：

$$
\frac{d^2}{d\theta^2}\left(\frac{1}{r}\right) + \frac{1}{r} = -\frac{\mu r^2}{l^2}\left(\frac{k}{r^2}\right) = -\frac{\mu k}{l^2}
$$

（與吸引型僅差等號右側一個負號！）將常數移至左側併入微分得 $\frac{d^2}{d\theta^2}\left(\frac{1}{r} + \frac{\mu k}{l^2}\right) + \left(\frac{1}{r} + \frac{\mu k}{l^2}\right) = 0$，轉動座標軸令初相位 $\theta_0 = 0$ 後，化為

$$
\frac{r_3}{r} = -1 + \varepsilon\cos\theta, \qquad r_3 \equiv \frac{l^2}{\mu k} > 0
$$

**由有效位能決定 $\varepsilon$**[▶ 15:25](https://youtu.be/ARTQxUBP1M0?t=925)：
因 $U_{\text{eff}}\left(r\right) = \dfrac{k}{r} + \dfrac{l^2}{2\mu r^2} > 0$ 恆正且單調遞減，總能量必有 $E > 0$，僅存在一個內側折返點 $r_{\min}$。解 $U_{\text{eff}}\left(r_{\min}\right) = E$ 的 $\frac{1}{r_{\min}}$ 二次方程（因 $\frac{1}{r_{\min}} > 0$ 只取正根）：

$$
\frac{1}{r_{\min}} = \frac{\mu k}{l^2}\left(-1 + \sqrt{1 + \frac{2El^2}{\mu k^2}}\right)
$$

另一方面，設 $\varepsilon > 0$（若 $\varepsilon < 0$ 僅差轉 $180^\circ$），軌道方程在 $\theta = 0$ 處達到 $r$ 最小值：$\dfrac{1}{r_{\min}} = \dfrac{\mu k}{l^2}\left(-1 + \varepsilon\right)$。兩式對照立刻解出：

$$
\boxed{\varepsilon = \sqrt{1 + \frac{2El^2}{\mu k^2}} > 1 \quad\Longrightarrow\quad \frac{l^2/\left(\mu k\right)}{r} = -1 + \sqrt{1 + \frac{2El^2}{\mu k^2}}\,\cos\theta}
$$

因 $\varepsilon > 1$，僅部分 $\theta$ 區間滿足 $-1 + \varepsilon\cos\theta > 0$（有角度禁區與漸近線），故軌跡為**雙曲線**。

### 解法二：直接積分求軌道

[▶ 26:01](https://youtu.be/ARTQxUBP1M0?t=1561)

從能量與角動量守恆導出的積分式出發：

$$
\theta + C = \pm\int\frac{\frac{l}{r'^2}\,dr'}{\sqrt{2\mu\left(E - \frac{k}{r'} - \frac{l^2}{2\mu r'^2}\right)}}
$$

1. 做變數變換 $x = \dfrac{1}{r'}$，$dx = -\dfrac{dr'}{r'^2}$，整理根號內並對 $x$ 配方：
   $$
   \frac{2\mu E}{l^2} - \frac{2\mu k}{l^2}x - x^2 = \underbrace{\left(\frac{2\mu E}{l^2} + \frac{\mu^2 k^2}{l^4}\right)}_{\equiv\,\alpha^2 > 0} - \left(x + \frac{\mu k}{l^2}\right)^2
   $$
2. 再令 $z = \dfrac{1}{\alpha}\left(x + \dfrac{\mu k}{l^2}\right)$，積分立化為 $\int\dfrac{dz}{\sqrt{1 - z^2}} = -\cos^{-1}z$。
3. 轉動座標軸消去積分常數 $C$ 後整理，即回到完全相同的雙曲線方程 $\dfrac{1}{\alpha}\left(\dfrac{1}{r} + \dfrac{\mu k}{l^2}\right) = \cos\theta$（其中 $\alpha\frac{l^2}{\mu k} = \sqrt{1 + \frac{2El^2}{\mu k^2}} = \varepsilon > 1$）。

---

## 3. 第三題：替小華解惑——等面積定律與第三定律的適用場合

[▶ 37:31](https://youtu.be/ARTQxUBP1M0?t=2251)

### 題目

某恆星系統中有兩顆等質量行星，繞恆星公轉的橢圓軌道**半長軸相同**（$a_1 = a_2$）、**半短軸一長一短**（$b_1 \neq b_2$）。依克卜勒第三定律兩者週期必相等（$T_1 = T_2$）；但小華套用等面積定律，覺得較扁（較小）的軌道距離恆星較近、跑得較快且周長較短，故週期應該較短。如何替小華解惑？

### 解法

關鍵在於**兩個定律各自適用的對象不同**：

1. **等面積定律（第二定律）**：$\dfrac{dA}{dt} = \dfrac{l}{2\mu} = \text{常數}$，只適用於**同一顆特定行星**在公轉過程中不同位置的比較（它的 $l$ 與 $\mu$ 固定）。
   - 小華錯把不同行星的 $\frac{dA}{dt}$ 當成相等！兩顆行星雖等質量（$\mu_1 = \mu_2$），但半短軸不同代表角動量不同（$l_1 \neq l_2$），因此 $\left(\dfrac{dA}{dt}\right)_1 = \dfrac{l_1}{2\mu} \neq \dfrac{l_2}{2\mu} = \left(\dfrac{dA}{dt}\right)_2$——內側較扁的橢圓面積小，但掃面積速率也較小，相除後週期 $T = \frac{\pi ab}{l/\left(2\mu\right)}$ 恰好相等！
2. **順帶提醒第三定律的適用場合**[▶ 44:13](https://youtu.be/ARTQxUBP1M0?t=2653)：$a_1^3 / a_2^3 = T_1^2 / T_2^2$ 是用於比較**同一恆星系統內的不同行星**。不可拿單一正圓軌道套用角動量守恆 $l = \mu R^2\left(\frac{2\pi}{T}\right) = \text{常數}$ 而誤以為 $R^2 \propto T$（因為不同半徑的圓軌道對應不同的 $l$！）。

---

## 4. 第四題：由初態判定萬有引力下的軌道形狀

[▶ 47:06](https://youtu.be/ARTQxUBP1M0?t=2826)

### 題目

折合質量系中，行星受吸引型反平方力 $F\left(r\right) = -\dfrac{k}{r^2}$（$k > 0$）作用，初始距離為 $\lvert\vec r\left(0\right)\rvert = r\left(0\right)$。
1. 若初速度 $\vec V \perp \vec r\left(0\right)$，求維持**正圓軌道**所需的速率 $V_0$。
2. 若方向仍垂直 $\vec r\left(0\right)$，但初速率改為 $\lvert\vec V\rvert = \dfrac{1}{2}V_0$，判定軌道形狀。
3. 若初速率仍為 $V_0$，但 $\vec V$ 與 $\vec r\left(0\right)$ 夾角改為 $30^\circ$（非正交），判定軌道形狀。

### 解法

1. **第一小題（兩種做法）**[▶ 47:39](https://youtu.be/ARTQxUBP1M0?t=2859)：
   - **向心力公式**：$\dfrac{\mu V_0^2}{r\left(0\right)} = \dfrac{k}{r\left(0\right)^2} \implies \boxed{V_0 = \sqrt{\frac{k}{\mu r\left(0\right)}}}$。
   - **正圓總能量公式**：$E = -\dfrac{k}{2r\left(0\right)} = \dfrac{1}{2}\mu V_0^2 - \dfrac{k}{r\left(0\right)} \implies \dfrac{1}{2}\mu V_0^2 = \dfrac{k}{2r\left(0\right)} \implies V_0 = \sqrt{\dfrac{k}{\mu r\left(0\right)}}$。
   > **黑板漏字**：影片 48:10–49:30 黑板上寫出 $V_0$ 時兩處皆漏寫了根號（寫成 $\frac{k}{\mu r\left(0\right)}$，實際上是 $V_0^2$）；正確速率應為 $V_0 = \sqrt{\dfrac{k}{\mu r\left(0\right)}}$。

2. **第二小題（$\lvert\vec V\rvert = \frac{1}{2}V_0$，垂直）**[▶ 49:41](https://youtu.be/ARTQxUBP1M0?t=2981)：
   - **核心觀念**：此問題為平面運動，只有 2 個自由度；初態一旦給定，兩個守恆量 $E$ 與 $l$ 隨即鎖死，軌道唯一決定！
   - **正規法**：算出 $E$ 與 $l$ $\to$ 畫出 $U_{\text{eff}}\left(r\right)$ 曲線並求極小值 $U_{\text{eff},\min} = -\frac{\mu k^2}{2l^2}$ $\to$ 檢驗得 $U_{\text{eff},\min} < E < 0$ $\implies$ **橢圓軌道**。
   - **捷徑法（算偏心率 $\varepsilon$）**：
     $$
     E = \frac{1}{2}\mu\left(\frac{V_0}{2}\right)^2 - \frac{k}{r\left(0\right)} = -\frac{7k}{8r\left(0\right)}, \qquad l = \mu r\left(0\right)\frac{V_0}{2} \implies l^2 = \frac{1}{4}\mu k r\left(0\right)
     $$
     $$
     \varepsilon = \sqrt{1 + \frac{2El^2}{\mu k^2}} = \sqrt{1 - \frac{7}{16}} = \sqrt{\frac{9}{16}} = \boxed{\frac{3}{4}} \in \left(0, 1\right) \implies \text{橢圓軌道}
     $$

3. **第三小題（$\lvert\vec V\rvert = V_0$，夾角 $30^\circ$）**[▶ 55:03](https://youtu.be/ARTQxUBP1M0?t=3303)：
   $$
   E = \frac{1}{2}\mu V_0^2 - \frac{k}{r\left(0\right)} = -\frac{k}{2r\left(0\right)}, \qquad l = \mu r\left(0\right)V_0\sin 30^\circ = \frac{1}{2}\mu r\left(0\right)V_0 \implies l^2 = \frac{1}{4}\mu k r\left(0\right)
   $$
   $$
   \varepsilon = \sqrt{1 + \frac{2El^2}{\mu k^2}} = \sqrt{1 - \frac{1}{4}} = \boxed{\frac{\sqrt{3}}{2}} \in \left(0, 1\right) \implies \text{偏心率較大的橢圓軌道}
   $$

---

## 5. 第五題：二粒子打靶非彈性碰撞的反彈條件

[▶ 57:06](https://youtu.be/ARTQxUBP1M0?t=3426)

### 題目

考慮二粒子打靶**非彈性碰撞**，給定回復係數 $\varepsilon = \dfrac{1}{2}$。分析在各種質量比 $m_1 / m_2$ 下，實驗室散射角 $\psi$ 與質心系散射角 $\theta'$ 是一對一還是二對一對應？子彈是否有可能被靶反彈？

### 解法

由回復係數定義、打靶條件（$\lvert\vec v_{2i}{}'\rvert = \lvert\vec V_{CM}\rvert$）與質心系動量守恆（$\frac{\lvert\vec v_{2i}{}'\rvert}{\lvert\vec v_{1i}{}'\rvert} = \frac{m_1}{m_2}$）：

$$
\frac{\lvert\vec v_{1f}{}'\rvert}{\lvert\vec v_{1i}{}'\rvert} = \varepsilon
\quad\Longrightarrow\quad
\frac{\lvert\vec V_{CM}\rvert}{\lvert\vec v_{1f}{}'\rvert} = \frac{\lvert\vec v_{2i}{}'\rvert}{\varepsilon\lvert\vec v_{1i}{}'\rvert} = \frac{m_1}{\varepsilon m_2}
$$

（代數對應式亦為 $\tan\psi = \dfrac{\sin\theta'}{\cos\theta' + \dfrac{m_1}{\varepsilon m_2}}$。）用圖解法比較 $\lvert\vec V_{CM}\rvert$ 與速度圓半徑 $\lvert\vec v_{1f}{}'\rvert$，臨界點從彈性碰撞的 $m_1 = m_2$ 移動到 **$m_1 = \varepsilon m_2 = \dfrac{1}{2}m_2$**：

| 質量範圍 | 圓半徑與 $\lvert\vec V_{CM}\rvert$ 比較 | $\psi \leftrightarrow \theta'$ 對應 | 子彈能否反彈 |
|---|---|---|---|
| $m_1 > \dfrac{1}{2}m_2$（即 $\dfrac{m_1}{m_2} > \varepsilon$） | $\lvert\vec V_{CM}\rvert > \lvert\vec v_{1f}{}'\rvert$（尾端在圓外） | **二對一** | **絕不可能反彈**（即使 $\frac{1}{2}m_2 < m_1 < m_2$ 子彈較輕亦然！） |
| $m_1 < \dfrac{1}{2}m_2$（即 $\dfrac{m_1}{m_2} < \varepsilon$） | $\lvert\vec V_{CM}\rvert < \lvert\vec v_{1f}{}'\rvert$（尾端在圓內） | **一對一** | **有可能反彈**（非一定反彈） |

---

## 6. 第六題：吸引型拉塞福散射

[▶ 1:07:32](https://youtu.be/ARTQxUBP1M0?t=4052)

### 題目

課堂上推導的是排斥型拉塞福散射（$U\left(r\right) = \frac{k}{r}, k > 0$）。若改為異性電荷的**吸引型拉塞福散射**（$k < 0$），求折合質量系中的微分散射截面 $\sigma'\left(\theta'\right)$ 與總散射截面 $\sigma_{\text{tot}}$。

### 解法

1. **軌道與能量條件**：吸引型有效位能 $U_{\text{eff}}\left(r\right) = -\frac{\lvert k\rvert}{r} + \frac{l^2}{2\mu r^2}$ 雖有束縛能井，但因本題是**散射過程**（粒子從無窮遠入射並回到無窮遠），總能量必有 $E > 0$，軌道為彎向力心（焦點）的開放**雙曲線**。
2. **前半段對稱角度**[▶ 1:09:35](https://youtu.be/ARTQxUBP1M0?t=4175)：軌道仍以最近點 $r = r_{\min}$ 所在射線為對稱軸。由幾何對稱性，設最近點極角為 $\Theta_0$，則 $\Theta_0 + \left(\Theta_0 + \theta'\right) = \pi \implies \Theta_0 = \dfrac{\pi - \theta'}{2}$，因此前半段極角變化量（積分式等號左側）為
   $$
   \pi - \Theta_0 = \pi - \frac{\pi - \theta'}{2} = \frac{\pi + \theta'}{2}
   $$
   > 以下**不是逐字稿內容**，是依三角餘弦關係推論的：與排斥型的 $\frac{\pi - \theta'}{2}$ 相比，取餘弦得 $\cos\left(\frac{\pi + \theta'}{2}\right) = -\sin\frac{\theta'}{2}$，正好匹配右側分子的負值 $k = -\lvert k\rvert < 0$。
3. **右側積分與最終結論**[▶ 1:11:55](https://youtu.be/ARTQxUBP1M0?t=4315)：檢視排斥型拉塞福散射的整個積分推導過程，從頭到尾皆**未依賴 $k > 0$**，且最終公式只出現 **$k^2$**（與 $k$ 正負無關）！因此吸引型與排斥型的結果完全相同：
   $$
   \boxed{b = \frac{\lvert k\rvert}{2K_0'}\cot\frac{\theta'}{2}, \qquad \sigma'\left(\theta'\right) = \frac{k^2}{16K_0'^2}\frac{1}{\sin^4\left(\theta'/2\right)}, \qquad \sigma_{\text{tot}} = +\infty}
   $$

---

*筆記依據林立教授「理論力學（二）」10-1 期中考檢討錄影逐字稿（whisper large-v3-turbo，73:23）與黑板影格整理。*
