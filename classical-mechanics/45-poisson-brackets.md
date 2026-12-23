---
course: 理論力學（一）（中興大學物理系，林立）
episode: 45
lecture: 15-2（波松括號）
date: —
video: https://youtu.be/sLdEorwDFog
notes: 課本 `Thornton & Marion` Ch. 7 習題 7-30 (p. 284)（波松括號課堂補充）
---

# 第 45 集 · 15-2：波松括號 [▶ 影片](https://youtu.be/sLdEorwDFog)

← 上一集：[44](44-hamiltonian-mechanics-examples.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[46](46-symmetry-and-conservation-laws.md) →

> **課程**：理論力學（一）（Classical Mechanics I），國立中興大學物理系 — 第 45 集
> **講者**：林立教授
> **來源**：YouTube 錄影逐字稿（49:37，whisper large-v3-turbo）＋ 黑板影格核對
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本正文未詳述
> - `【Q&A】` 學生提問與講者回答
> - `【課堂討論】` 講者提問、學生回答
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「波松括號（Poisson bracket）」聽成「破松關號／Posongua號／破松課／火松關號／口衝關號／佛聰瓜／口頌括號／普松關號」、「雅可比恆等式（Jacobi identity）」聽成「亞科比恆德的序號／亞科米」、「$\delta_{ij}$（Kronecker delta）」聽成「Chronic Delta／跨尼克 delta／Kronin-KΔ」、「廣義動量／共軛動量」聽成「廣義重量／共惡重量／共額動量」、「慣性系」聽成「關心系／慣行器」、「顯函數」聽成「顯寒數／限函數／選函數」、「古典力學」聽成「毒碘力學」、「不定乘子」聽成「不進程子／不定層子」、「正則變換」聽成「正則變換方法」、「循環坐標」聽成「循環坐標」、「路徑積分」聽成「入境積分」、「費曼」聽成「你們／費曼」、「狄拉克（Dirac）」聽成「迪瓦克」、「楊振寧」聽成「楊振明」、「靜摩擦力」聽成「近摩擦力」、「不做功／做負功」聽成「不做工／做復工」、「純滾動」聽成「吞滾動」、「$\arctan$」聽成「orctanj／arcten」、「$\sec^2 x$」聽成「second x 平方」、「反函數」聽成「反應下」、「兩兩等價」聽成「涼涼等價」、「邏輯結構」聽成「裸體結構」等。以下正文依黑板影格還原，不再逐處標註。

> 這一集先補完哈密頓力學第三個例題（等加速車廂中的單擺，展示共軛動量 $p_\theta$ 與 $H$ 顯含時間），接著引進哈密頓力學的重要數學工具——**波松括號（Poisson bracket）**及其五大性質，再深入回答一個最關鍵的大哉問：**既然拉氏力學常常比較簡單，為什麼物理學非要有哈密頓力學不可？** 課末補上兩個精彩的思考收尾：純滾動靜摩擦力「看似做負功」的佯謬，以及反三角函數微分的簡潔推導。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 哈密頓力學例題三：等加速車廂中的單擺](#1-哈密頓力學例題三等加速車廂中的單擺)
- [2. 波松括號的定義與五大性質](#2-波松括號的定義與五大性質)
  - [2.1 基本力學量與波松括號定義](#21-基本力學量與波松括號定義)
  - [2.2 性質一至三：反對稱性與雅可比恆等式](#22-性質一至三反對稱性與雅可比恆等式)
  - [2.3 性質四：任意物理量的時間演化規律](#23-性質四任意物理量的時間演化規律)
  - [2.4 性質五：基本波松括號的證明](#24-性質五基本波松括號的證明)
- [3. 為什麼有了拉氏力學還要有哈密頓力學](#3-為什麼有了拉氏力學還要有哈密頓力學)
  - [3.1 古典力學理由：正則變換求解運動方程](#31-古典力學理由正則變換求解運動方程)
  - [3.2 量子力學理由：量子化的必經之路](#32-量子力學理由量子化的必經之路)
- [4. 兩則思考題與數學補充](#4-兩則思考題與數學補充)
  - [4.1 純滾動靜摩擦力真的在做負功嗎](#41-純滾動靜摩擦力真的在做負功嗎)
  - [4.2 函數與反函數的微分關係](#42-函數與反函數的微分關係)
- [5. 本集黑板抄錄的第七章習題](#5-本集黑板抄錄的第七章習題)
- [6. 一頁速查表](#6-一頁速查表)
- [7. 與後續集數的連結](#7-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 備註 |
|---|---|---|
| 哈密頓力學例題三：等加速車廂中的單擺（$p_\theta$ 與 $H$ 顯含 $t$） | [▶ 00:00](https://youtu.be/sLdEorwDFog?t=0) | 接續[第 39 集](39-spherical-pendulum-and-accelerating-pendulum.md)例題五 |
| 波松括號的定義與五大性質（含 $\frac{df}{dt} = \left\{f, H\right\} + \frac{\partial f}{\partial t}$ 與 $\left\{q_i, p_j\right\} = \delta_{ij}$ 證明） | [▶ 04:10](https://youtu.be/sLdEorwDFog?t=250) | 【口頭】；課本習題 7-30 (p. 284，課本用方括號 $\left[g, h\right]$) |
| Q&A：為什麼有了拉氏力學還要有哈密頓力學（正則變換＋量子化） | [▶ 21:23](https://youtu.be/sLdEorwDFog?t=1283) | 【Q&A】＋ 【口頭】 |
| 思考題：純滾動靜摩擦力 $\lambda\dot x < 0$ 佯謬、限制力是否為保守力 | [▶ 39:12](https://youtu.be/sLdEorwDFog?t=2352) | 【課堂討論】＋ 【口頭】 |
| 數學補充：反函數微分與 $\arctan, \arcsin, \arccos$ 的導數 | [▶ 46:18](https://youtu.be/sLdEorwDFog?t=2778) | 【口頭】 |

---

## 1. 哈密頓力學例題三：等加速車廂中的單擺

[▶ 00:00](https://youtu.be/sLdEorwDFog?t=0)

回顧[第 39 集](39-spherical-pendulum-and-accelerating-pendulum.md)拉氏力學的例題五（相對於地面向右以等加速度 $a$ 運動的車廂內平面單擺，方法一，只有一個自由度 $\theta$）。在地面慣性系下，拉氏量為：

$$
L\left(\theta, \dot\theta;\, t\right) = \frac{1}{2}m\left(a^2t^2 + l^2\dot\theta^2 + 2lat\dot\theta\cos\theta\right) + mgl\cos\theta
$$

1. **求共軛動量 $p_\theta$ 與反解 $\dot\theta$**：
   $$
   p_\theta \equiv \frac{\partial L}{\partial\dot\theta} = ml^2\dot\theta + mlat\cos\theta
   \quad\Longrightarrow\quad
   \dot\theta = \frac{p_\theta - mlat\cos\theta}{ml^2}
   $$
   這裡首次具體看到：**當 $L$ 顯含時間 $t$ 時，廣義動量 $p_\theta$ 也會顯含時間 $t$**！
2. **計算哈密頓量 $H \equiv \dot\theta p_\theta - L$** [▶ 02:38](https://youtu.be/sLdEorwDFog?t=158)：
   把 $\dot\theta = \dfrac{p_\theta - mlat\cos\theta}{ml^2}$ 全部代換進去整理，得：
   $$
   \boxed{H\left(\theta, p_\theta;\, t\right) = \frac{\left(p_\theta - mlat\cos\theta\right)^2}{2ml^2} - mgl\cos\theta - \frac{1}{2}ma^2t^2}
   $$
3. **驗證能量不守恆**：$H$ 顯含時間 $t$，故 $\dfrac{dH}{dt} = \dfrac{\partial H}{\partial t} = -\dfrac{\partial L}{\partial t} \neq 0$。

> 以下**不是逐字稿內容**，是補上老師留的代數整理與驗證步驟：記 $A \equiv p_\theta - mlat\cos\theta$，則 $\dot\theta = \dfrac{A}{ml^2}$、$p_\theta = A + mlat\cos\theta$。展開
> $$\dot\theta p_\theta - L = \left(\frac{A^2}{ml^2} + \frac{A\,at\cos\theta}{l}\right) - \left(\frac{1}{2}ma^2t^2 + \frac{A^2}{2ml^2} + \frac{A\,at\cos\theta}{l} + mgl\cos\theta\right) = \frac{A^2}{2ml^2} - mgl\cos\theta - \frac{1}{2}ma^2t^2$$
> 交叉項 $\dfrac{A\,at\cos\theta}{l}$ 恰好消去！再驗證偏導數：
> $$\frac{\partial H}{\partial t} = \frac{2A\left(-mla\cos\theta\right)}{2ml^2} - ma^2t = -mla\dot\theta\cos\theta - ma^2t = -\frac{\partial L}{\partial t}$$
> 與[第 42 集](42-hamiltonian-mechanics.md)的定理完全吻合。

---

## 2. 波松括號的定義與五大性質

### 2.1 基本力學量與波松括號定義

[▶ 04:10](https://youtu.be/sLdEorwDFog?t=250) 【口頭】

在哈密頓力學的架構下：
- **基本力學量**：$N$ 個**真正獨立自由度**的廣義坐標 $q_1, \dots, q_N$ 與對應的共軛動量 $p_1, \dots, p_N$（物理量又稱**可測量量** observable，凡可測量者皆屬之）。
- **其他物理量**：如哈密頓量 $H$、角動量等，都是基本力學量的函數，寫作 $f\left(q, p\right)$ 或 $f\left(q, p; t\right)$（若有時變外場則顯含 $t$）。

**定義：波松括號（Poisson bracket）**：給定任意兩個物理量 $f\left(q, p; t\right)$ 與 $g\left(q, p; t\right)$，其波松括號定義為：

$$
\boxed{\left\{f, g\right\} \equiv \sum_{i=1}^{N}\left(\frac{\partial f}{\partial q_i}\frac{\partial g}{\partial p_i} - \frac{\partial g}{\partial q_i}\frac{\partial f}{\partial p_i}\right)}
$$

（註：有些書為避免與量子力學的「反對易括號」$\left\{A, B\right\}_+$ 混淆，會在右下角加標 $\left\{f, g\right\}_{\text{PB}}$；本課為古典力學，省略下標以求簡潔。此外，上式求和的 $\left(q_i, p_i\right)$ 必須是**真正獨立的自由度**。）

---

### 2.2 性質一至三：反對稱性與雅可比恆等式

[▶ 08:23](https://youtu.be/sLdEorwDFog?t=503)

由定義立刻看出前三個代數性質：

1. **自我括號為零**：
   $$\left\{f, f\right\} = 0$$
2. **反對稱性（antisymmetry）**：
   $$\left\{g, f\right\} = -\left\{f, g\right\}$$
3. **雅可比恆等式（Jacobi identity）**：對任意三個物理量 $f, g, h$（注意 $\left\{f, g\right\}$ 算完仍是 $q, p$ 的函數，因此可繼續與 $h$ 做波松括號），依循環次序相加恆為零：
   $$\left\{\left\{f, g\right\}, h\right\} + \left\{\left\{g, h\right\}, f\right\} + \left\{\left\{h, f\right\}, g\right\} = 0$$
   （【口頭】發音小插曲：老師提醒 Jacobi 應依歐陸唸法唸作「雅可比」，如同德文 Johann 唸「約翰」而非英文 John；並笑說直接硬展開驗證雅可比恆等式是「磨練耐心的第二種方法」。）

---

### 2.3 性質四：任意物理量的時間演化規律

[▶ 11:34](https://youtu.be/sLdEorwDFog?t=694)

4. **時間演化方程**：對任意物理量 $f\left(q_i, p_i; t\right)$：
   $$
   \boxed{\frac{df}{dt} = \left\{f, H\right\} + \frac{\partial f}{\partial t}}
   $$

**證明**：用多元連鎖律展開 $\dfrac{df}{dt}$，再代入哈密頓方程 $\dot q_i = \dfrac{\partial H}{\partial p_i}$、$\dot p_i = -\dfrac{\partial H}{\partial q_i}$：

$$
\begin{aligned}
\frac{df}{dt}
&= \sum_{i=1}^{N}\left(\dot q_i\frac{\partial f}{\partial q_i} + \dot p_i\frac{\partial f}{\partial p_i}\right) + \frac{\partial f}{\partial t} \\
&= \sum_{i=1}^{N}\left(\frac{\partial f}{\partial q_i}\frac{\partial H}{\partial p_i} - \frac{\partial H}{\partial q_i}\frac{\partial f}{\partial p_i}\right) + \frac{\partial f}{\partial t} \\
&= \left\{f, H\right\} + \frac{\partial f}{\partial t} \qquad\blacksquare
\end{aligned}
$$

**三個重要特例** [▶ 14:14](https://youtu.be/sLdEorwDFog?t=854)：
- 取 $f = q_i$（不顯含 $t$）$\implies \dot q_i = \left\{q_i, H\right\}$；
- 取 $f = p_i$（不顯含 $t$）$\implies \dot p_i = \left\{p_i, H\right\}$；
  （哈密頓正則方程被波松括號寫成完全對稱的形式！）
- 取 $f = H \implies \dfrac{dH}{dt} = \underbrace{\left\{H, H\right\}}_{=\,0} + \dfrac{\partial H}{\partial t} = \dfrac{\partial H}{\partial t}$（性質一直接重證[第 42 集](42-hamiltonian-mechanics.md)的重要結論！）。

---

### 2.4 性質五：基本波松括號的證明

[▶ 14:44](https://youtu.be/sLdEorwDFog?t=884)

5. **基本力學量之間的波松括號**：
   $$
   \boxed{\left\{q_i, p_j\right\} = \delta_{ij}, \qquad \left\{q_i, q_j\right\} = 0, \qquad \left\{p_i, p_j\right\} = 0}
   $$

**詳細證明 $\left\{q_i, p_j\right\} = \delta_{ij}$**：
先把波松括號定義裡的求和啞指標換成 $l$（避免與外面的自由指標 $i, j$ 撞名！）：

$$
\left\{q_i, p_j\right\} = \sum_{l=1}^{N}\left(
  \underbrace{\frac{\partial q_i}{\partial q_l}}_{\delta_{il}}
  \underbrace{\frac{\partial p_j}{\partial p_l}}_{\delta_{jl}}
  -
  \underbrace{\frac{\partial p_j}{\partial q_l}}_{=\,0}
  \underbrace{\frac{\partial q_i}{\partial p_l}}_{=\,0}
\right)
$$

因為 $q_1, \dots, q_N$ 與 $p_1, \dots, p_N$ 是 $2N$ 個**相互獨立的真正自由度**，所以 $\dfrac{\partial p_j}{\partial q_l} = 0$、$\dfrac{\partial q_i}{\partial p_l} = 0$，且 $\dfrac{\partial q_i}{\partial q_l} = \delta_{il}$、$\dfrac{\partial p_j}{\partial p_l} = \delta_{jl}$。於是：

$$
\left\{q_i, p_j\right\} = \sum_{l=1}^{N}\delta_{il}\delta_{jl} = \delta_{ji} = \delta_{ij} \qquad\blacksquare
$$

（【Q&A】[▶ 19:52](https://youtu.be/sLdEorwDFog?t=1192)：有同學請老師重講 $\sum_l \delta_{il}\delta_{jl}$ 為什麼等於 $\delta_{ji}$——老師說明求和指標 $l$ 從 $1$ 跑到 $N$ 時，只有 $l = i$ 那一項 $\delta_{il} = 1$ 存活，其餘全為 $0$，所以整條和只剩 $1 \cdot \delta_{ji} = \delta_{ji} = \delta_{ij}$。）

---

## 3. 為什麼有了拉氏力學還要有哈密頓力學

[▶ 21:23](https://youtu.be/sLdEorwDFog?t=1283) 【Q&A】＋ 【口頭】

剛下課時有同學問了一個非常切中要害的問題：剛才做球面擺等例題時，感覺**拉氏力學比哈密頓力學簡單**，那我們為什麼還需要第三套——哈密頓力學？老師分**古典力學**與**量子力學**兩個層面給出極為深刻的回答：

### 3.1 古典力學理由：正則變換求解運動方程

[▶ 22:56](https://youtu.be/sLdEorwDFog?t=1376)

比較三套古典力學面對複雜約束問題的分工：
1. **牛頓力學**：面對有限制條件的問題，因事先不知限制力長相，連運動方程都寫不完整，遑論求解；
2. **拉氏力學**：靠不定乘子把運動方程**完整寫出來**了——但寫出來常常是極度複雜的非線性方程（例如旋轉拋物線載珠弦），**不會解還是死在半路上**！
3. **哈密頓力學**：優勢在於**系統化求解運動方程的能力**！透過研究所力學會學到的**正則變換（canonical transformation）** $\left(q, p\right) \to \left(\bar q, \bar p\right)$，想辦法把原本的基本力學量換成一組新變數，讓所有新坐標盡可能都變成**循環坐標**，一口氣製造出 $N$ 個守恆量把方程解開！

---

### 3.2 量子力學理由：量子化的必經之路

[▶ 29:18](https://youtu.be/sLdEorwDFog?t=1758)

在古典力學裡，沒有哈密頓力學只是「過得不太舒服」；但在量子力學裡，老師直言：**「沒有哈密頓力學，你就死掉了！」**
- 要研究量子力學，第一步必須完成**量子化（quantization）**——把古典物理系統提升為量子物理系統。
- 量子力學誕生近百年來，**標準的系統化量子化方法（量子力學基本公設）是建立在哈密頓力學架構上的**（透過基本力學量與波松括號對應量子算符與對易關係）。
- 在**拉氏力學**上也可以量子化：那是鬼才物理學家**費曼（Feynman）**獨創的**路徑積分（path integral）**，當年提出時連頂尖物理學家都看傻眼，直到後來從哈密頓架構的標準量子化反推出路徑積分才完全確認其正確性。
- 至於**牛頓力學**，直到今天我們**依然不知道怎麼直接從牛頓力學做量子化**！老師推測（【口頭】）：雖然三套古典力學數學上兩兩等價，但**邏輯結構的核心觀念不同**——牛頓力學以「力與慣性質量」為核心，而分析力學（拉氏與哈密頓）以「**能量**」為核心，恰好與量子力學的邏輯結構契合。

---

## 4. 兩則思考題與數學補充

### 4.1 純滾動靜摩擦力真的在做負功嗎

[▶ 39:12](https://youtu.be/sLdEorwDFog?t=2352) 【課堂討論】

老師突然拋出一個檢驗大家有沒有認真複習的「炸彈」：回頭看[第 41 集](41-lagrangian-examples-rolling-disk-and-wedge.md)固定斜面純滾動（例題八）的方法二第一式：

$$
M\ddot x - Mg\sin\alpha = \lambda \qquad \left(\text{已解得 }\lambda = -\frac{\beta}{1 + \beta}\,Mg\sin\alpha < 0\right)
$$

兩邊同乘 $\dot x$（往下滾時 $\dot x > 0$）：

$$
\frac{d}{dt}\left(\frac{1}{2}M\dot x^2 - Mgx\sin\alpha\right) = \lambda\dot x < 0
$$

**佯謬**：等號右邊 $\lambda\dot x < 0$，這不就像靜摩擦力 $\lambda$ 正在**做負功**嗎？那我們先前說「純滾動時靜摩擦力不做功、機械能守恆」還對嗎？

有同學當場敏銳指出：**「還有另一條式子（轉動方程）——是不是會抵消？」** 老師微笑留給大家回去完整驗證！

> 以下**不是逐字稿內容**，是依第 41 集例題八完整方程組推論的：那位同學**完全答對**！
> - 第 (1) 式（質心平動）乘以 $\dot x$：$\dfrac{d}{dt}\left(\dfrac{1}{2}M\dot x^2 - Mgx\sin\alpha\right) = \lambda\dot x < 0$（靜摩擦力對**質心平動能量**做負功）；
> - 第 (2) 式（繞質心轉動）$\beta MR^2\ddot\theta = -\lambda R$ 乘以 $\dot\theta$：$\dfrac{d}{dt}\left(\dfrac{1}{2}\beta MR^2\dot\theta^2\right) = -\lambda R\dot\theta > 0$（靜摩擦力矩對**轉動內動能**做正功！）；
> - 兩式相加，並代入純滾動條件 $\dot x = R\dot\theta$：
>   $$\frac{d}{dt}\left(\frac{1}{2}M\dot x^2 + \frac{1}{2}\beta MR^2\dot\theta^2 - Mgx\sin\alpha\right) = \lambda\left(\dot x - R\dot\theta\right) = 0$$
> 原來靜摩擦力**沒有耗散總能量**，而是扮演「能量轉換器」的角色：把質心平動動能無損耗地轉移給轉動內動能，兩者做功精確抵消！

（【口頭】[▶ 44:11](https://youtu.be/sLdEorwDFog?t=2651)：老師順帶留了另一個思考題——靜摩擦力顯然是非保守力，但前面例題中的**張力**、**正向力**在這些問題裡都不做功，因此「做功是否與路徑無關」的檢驗展現不出來，它們究竟算保守力還是非保守力，值得進一步思考。）

---

### 4.2 函數與反函數的微分關係

[▶ 46:18](https://youtu.be/sLdEorwDFog?t=2778) 【口頭】

最後幾分鐘，老師補講一個前幾週一直想講的小技巧：**如何不死背反三角函數的微分公式**。

設 $y = y\left(x\right)$ 與反函數 $x = x\left(y\right)$ 皆可微。因可微必連續，$\Delta x \to 0 \iff \Delta y \to 0$，故：

$$
\frac{dy}{dx} \equiv \lim_{\Delta x \to 0}\frac{\Delta y}{\Delta x}
= \frac{1}{\displaystyle\lim_{\Delta x \to 0}\frac{\Delta x}{\Delta y}}
= \frac{1}{\displaystyle\lim_{\Delta y \to 0}\frac{\Delta x}{\Delta y}}
= \frac{1}{\dfrac{dx}{dy}}
$$

**應用例：推導 $\dfrac{d}{dx}\tan^{-1}x$**：
令 $y = \tan x \iff x = \tan^{-1}y$，已知 $\dfrac{dy}{dx} = \sec^2 x = 1 + \tan^2 x = 1 + y^2$，取倒數立刻得：

$$
\frac{d\left(\tan^{-1}y\right)}{dy} = \frac{dx}{dy} = \frac{1}{1 + y^2}
\quad\Longrightarrow\quad
\boxed{\frac{d\left(\tan^{-1}x\right)}{dx} = \frac{1}{1 + x^2}}
$$

**課後小練習**：用同樣方法推導 $\dfrac{d\left(\sin^{-1}x\right)}{dx} = +\dfrac{1}{\sqrt{1 - x^2}}$ 與 $\dfrac{d\left(\cos^{-1}x\right)}{dx} = -\dfrac{1}{\sqrt{1 - x^2}}$，並思考開根號時**為什麼單取正號（或負號）而不是 $\pm$**？

> 以下**不是逐字稿內容**，是依反三角函數主值區間推論的：
> - $y = \sin^{-1}x$ 的主值定義域使 $x = \sin y$ 取在 $y \in \left[-\dfrac{\pi}{2}, \dfrac{\pi}{2}\right]$，在此區間 $\cos y \ge 0$，故 $\dfrac{dx}{dy} = \cos y = +\sqrt{1 - \sin^2 y} = +\sqrt{1 - x^2}$，倒數單取正號；
> - $y = \cos^{-1}x$ 取在 $y \in \left[0, \pi\right]$，在此區間 $\sin y \ge 0$，故 $\dfrac{dx}{dy} = -\sin y = -\sqrt{1 - \cos^2 y} = -\sqrt{1 - x^2}$，倒數單取負號！

---

## 5. 本集黑板抄錄的第七章習題

[▶ 49:00](https://youtu.be/sLdEorwDFog?t=2940)（取自黑板最右側抄錄，接續第 42 集）

> `Thornton & Marion` Ch. 7 習題（續）：**7.28、7.30、7.38、7.41**。

---

## 6. 一頁速查表

| 概念 / 性質 | 公式 / 結論 | 關鍵推導 / 物理意義 |
|---|---|---|
| 波松括號定義 | $\left\{f, g\right\} \equiv \sum_{i=1}^N \left(\frac{\partial f}{\partial q_i}\frac{\partial g}{\partial p_i} - \frac{\partial g}{\partial q_i}\frac{\partial f}{\partial p_i}\right)$ | $\left(q_i, p_i\right)$ 須為真正獨立自由度 |
| 性質一、二（反對稱） | $\left\{f, f\right\} = 0$，$\left\{g, f\right\} = -\left\{f, g\right\}$ | 直接由定義看出 |
| 性質三（雅可比恆等式） | $\left\{\left\{f, g\right\}, h\right\} + \left\{\left\{g, h\right\}, f\right\} + \left\{\left\{h, f\right\}, g\right\} = 0$ | 循環置換相加為零 |
| 性質四（時間演化） | $\dfrac{df}{dt} = \left\{f, H\right\} + \dfrac{\partial f}{\partial t}$ | 連鎖律代入哈密頓方程；特例：$\dot q_i = \left\{q_i, H\right\}$、$\dot p_i = \left\{p_i, H\right\}$、$\frac{dH}{dt} = \frac{\partial H}{\partial t}$ |
| 性質五（基本波松括號） | $\left\{q_i, p_j\right\} = \delta_{ij}$，$\left\{q_i, q_j\right\} = \left\{p_i, p_j\right\} = 0$ | $\sum_l \delta_{il}\delta_{jl} = \delta_{ji} = \delta_{ij}$ |
| 為何要哈密頓力學 | 古典：**正則變換**解方程；量子：**標準量子化**的基石 | 路徑積分（費曼）是拉氏架構量子化；牛頓力學至今不知如何直接量子化 |
| 純滾動靜摩擦力做功 | $\lambda\dot x < 0$（平動）與 $-\lambda R\dot\theta > 0$（轉動）抵消 | 總功 $\lambda\left(\dot x - R\dot\theta\right) = 0$，能量轉移而不耗散 |
| 反函數微分 | $\dfrac{dy}{dx} = \dfrac{1}{dx/dy}$ | 由可微必連續推出 $\dfrac{d}{dx}\tan^{-1}x = \dfrac{1}{1+x^2}$ |

---

## 7. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 物理量時間演化 $\frac{df}{dt} = \left\{f, H\right\} + \frac{\partial f}{\partial t}$（守恆條件：$\left\{f, H\right\} = 0$） | 第 46 集（15-3）：對稱性與守恆律（理論力學（一）壓軸總結） |
| 哈密頓力學與基本波松括號 $\left\{q_i, p_j\right\} = \delta_{ij}$ | 量子力學正則量子化 $\left\{q_i, p_j\right\} \to \frac{1}{i\hbar}\left[\hat q_i, \hat p_j\right]$ 與海森堡運動方程 |

---

## 附：本集一句話總結

> **波松括號把哈密頓力學中任意物理量的演化濃縮成 $\dfrac{df}{dt} = \left\{f, H\right\} + \dfrac{\partial f}{\partial t}$ 與 $\left\{q_i, p_j\right\} = \delta_{ij}$；它不只透過正則變換提升古典解題威力，更是銜接量子力學標準量子化不可或缺的橋樑。**

---

*筆記依據林立教授「理論力學（一）」15-2 錄影逐字稿（whisper large-v3-turbo，49:37）與黑板影格核對整理。*
