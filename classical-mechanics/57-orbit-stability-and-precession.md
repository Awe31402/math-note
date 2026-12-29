---
course: 理論力學（二）（中興大學物理系，林立）
episode: 57
lecture: 4-1（軌道的穩定性與進動）
date: —
video: https://youtu.be/_WLAe78PXMk
notes: 課本 `Thornton & Marion` Ch. 8 §§8.9–8.10 (pp. 312–319)
---

# 第 57 集 · 4-1：軌道的穩定性與進動 [▶ 影片](https://youtu.be/_WLAe78PXMk)

← 上一集：[56](56-keplers-third-law-and-closed-orbits.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[58](58-orbital-precession.md) →

> **課程**：理論力學（二）（Classical Mechanics II），國立中興大學物理系 — 第 57 集
> **講者**：林立教授
> **來源**：YouTube 錄影逐字稿（52:40，whisper large-v3-turbo）＋ 黑板影格核對 ＋ 課本 `Thornton & Marion`（5th ed.）§§8.9–8.10, pp. 312–319
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「徑向」聽成「鏡向」、「折合質量 $\mu$」聽成「折合質量」、「守恆量」聽成「手棚量」、「泰勒展開」聽成「Tiler展開／態勞展開／太多展開」、「正圓」聽成「正元／正緣」、「橢圓」聽成「左圓」、「偏心率」聽成「偏心率」、「微擾／含時微擾論」聽成「圍繞／韓石圍繞論」、「迭代法」聽成「迭代方法」、「二階常微分方程」聽成「二階長圍跟方程」、「$u_0$」聽成「幽靈／二零分之一」、「數量級」聽成「數量級」、「冪次」聽成「密次」、「量綱」聽成「量剛」、「振幅」聽成「正伏」等。03:45–04:48、06:00–07:13、14:00–16:38、20:45–21:31、24:15–25:23、27:30–28:15、30:55–31:38、33:25–36:05、40:45–42:04、44:35–45:38、47:55–49:30 為擦寫黑板空檔，字幕出現雜訊，略過。以下正文依黑板影格還原，不再逐處標註。

> 本集涵蓋兩個重要主題。上半場用微擾泰勒展開推導一般吸引型聯心力 $F\left(r\right) = -k/r^n$ 下**正圓軌道的穩定條件**，得出簡潔判準 **$n < 3$**（因此反平方萬有引力 $n = 2$ 的正圓軌道穩定）。下半場轉入**橢圓軌道的進動（precession）**：在微分軌道方程右邊加入小參數微擾項 $+\delta u^2$，並系統介紹將非線性方程逐階線性化的**迭代法（微擾泰勒展開）**，將等號兩邊依 $\delta$ 的冪次整理完畢，為下一集正式解出進動角做好準備。

---

## 目錄

- [0. 這堂課怎麼進行](#0-這堂課怎麼進行)
- [1. 正圓軌道的穩定性](#1-正圓軌道的穩定性)
  - [1.1 微擾設定與線性化運動方程](#11-微擾設定與線性化運動方程)
  - [1.2 穩定性判準與反冪次力結果](#12-穩定性判準與反冪次力結果)
  - [1.3 太陽系橢圓軌道的穩定性說明](#13-太陽系橢圓軌道的穩定性說明)
- [2. 橢圓軌道的進動：建立微擾軌道方程](#2-橢圓軌道的進動建立微擾軌道方程)
- [3. 迭代法（微擾展開）的數學架構](#3-迭代法微擾展開的數學架構)
  - [3.1 逐階展開試解](#31-逐階展開試解)
  - [3.2 代入方程並依小參數冪次整理](#32-代入方程並依小參數冪次整理)
- [4. 一頁速查表](#4-一頁速查表)
- [5. 與後續集數的連結](#5-與後續集數的連結)

---

## 0. 這堂課怎麼進行

| 階段 | 影片時間 | 核心內容 | 對應課本（Thornton & Marion 5th ed.） |
|---|---|---|---|
| 正圓軌道微擾與線性化 | [▶ 00:00](https://youtu.be/_WLAe78PXMk?t=0) | $F\left(r\right) = -\mu g\left(r\right)$，設 $r = \bar r + x$ 做一階泰勒展開，導出 $\ddot x + \omega_0^2 x \simeq 0$ | §8.10 Eqs. (8.80)–(8.91) (pp. 317–318) |
| 穩定判準與 $n < 3$ | [▶ 10:15](https://youtu.be/_WLAe78PXMk?t=615) | 判斷係數正負（振盪 vs 指數暴漲），代入 $F = -k/r^n$ 得 $n < 3$ | §8.10 Eqs. (8.92a)–(8.95) (p. 319) |
| 橢圓軌道進動與微擾模型 | [▶ 21:31](https://youtu.be/_WLAe78PXMk?t=1291) | 模擬其他行星微擾：$\frac{d^2 u}{d\theta^2} + u = \frac{1}{\alpha} + \delta u^2$（非線性） | §8.9 Eqs. (8.61)–(8.64) (pp. 312–314) |
| 迭代法（微擾展開）設定 | [▶ 31:38](https://youtu.be/_WLAe78PXMk?t=1898) | 設 $u = u_0 + u_1 + u_2 + \cdots$（量級 $1, \delta, \delta^2, \cdots$），代入並按 $\delta^0, \delta^1, \delta^2, \delta^3$ 歸類 | §8.9 Eqs. (8.65)–(8.66) (p. 314) |

> **符號對照**：
> - 本集上半場沿用第 52–53 集的 **$\bar r$** 表示正圓軌道半徑（課本 §8.10 記為 $\rho$），改以 **$x$** 表示徑向微小偏離（取代上集結尾口頭提到的 $\varepsilon$，避免與離心率混淆）。
> - 下半場引進課本符號 **$u \equiv \dfrac{1}{r}$** 與 **$\alpha \equiv \dfrac{l^2}{Gm^2 M}$**（即先前的 $r_3$ 在 $\mu \simeq m$ 下的寫法），並以 **$\delta$** 表示微小正微擾參數。

---

## 1. 正圓軌道的穩定性

### 1.1 微擾設定與線性化運動方程

[▶ 00:00](https://youtu.be/_WLAe78PXMk?t=0)

延續[第 56 集 §4](56-keplers-third-law-and-closed-orbits.md#4-什麼是穩定)的穩定性概念：對處於正圓軌道的系統施加一個微小干擾使其稍微偏離，立刻移除干擾後，觀察偏離量是回到原處附近振盪（**穩定**），還是越偏越遠（**不穩定**）。

考慮一般吸引型反冪次聯心力（$k > 0$，$n$ 可為任意實數），並把負號與折合質量 $\mu$ 提出，定義正值函數 $g\left(r\right)$（對應課本 Eq. (8.80), p. 317）：

$$
F\left(r\right) = -\frac{k}{r^n} \equiv -\mu g\left(r\right) \quad\Longrightarrow\quad g\left(r\right) = \frac{k}{\mu r^n} > 0
$$

將 $F\left(r\right) = -\mu g\left(r\right)$ 代入徑向運動方程 $\mu\ddot r - \dfrac{l^2}{\mu r^3} = F\left(r\right)$（正圓軌道必有 $l \neq 0$），兩邊消去 $\mu$（對應課本 Eq. (8.82)）：

$$
\ddot r - \frac{l^2}{\mu^2 r^3} = -g\left(r\right)
$$

原本的正圓軌道位於有效位能極值點 $r = \bar r = \text{常數}$（老師口頭沿用先前反平方力的習慣說成「極小值」；嚴格來說此處尚未假設穩定，當 $n > 3$ 時正圓軌道位於極大點，以下推導只需極值條件 $\left.\frac{dU_{\text{eff}}}{dr}\right|_{\bar r} = 0$）。現在加上微小徑向偏離 $x\left(t\right)$（$\lvert x\rvert \ll \bar r$）：

$$
r\left(t\right) = \bar r + x\left(t\right) \quad\Longrightarrow\quad \ddot r = \ddot x
$$

代入徑向方程，並把分母的 $\bar r^3$ 提出準備展開（對應課本 Eq. (8.83), p. 318）：

$$
\ddot x - \frac{l^2}{\mu^2 \bar r^3}\left(1 + \frac{x}{\bar r}\right)^{-3} = -g\left(\bar r + x\right)
$$

以 $x$（或 $x/\bar r$）為小參數做**泰勒展開（Taylor expansion）**，先保留到一次項、忽略 $O\left(x^2\right)$ 及更高次項 [▶ 04:48](https://youtu.be/_WLAe78PXMk?t=288)：

$$
\left(1 + \frac{x}{\bar r}\right)^{-3} = 1 - \frac{3x}{\bar r} + \cdots, \qquad g\left(\bar r + x\right) = g\left(\bar r\right) + \left.\frac{dg\left(r\right)}{dr}\right|_{r=\bar r}x + \cdots
$$

代回整理（對應課本 Eq. (8.86)）：

$$
\ddot x - \frac{l^2}{\mu^2 \bar r^3} + \frac{3l^2}{\mu^2 \bar r^4}\,x \simeq -g\left(\bar r\right) - \left.\frac{dg\left(r\right)}{dr}\right|_{r=\bar r}x
$$

**常數項互相消去**[▶ 07:44](https://youtu.be/_WLAe78PXMk?t=464)：因為 $r = \bar r$ 是正圓軌道所在位置（有效位能極值點 $\left.\frac{dU_{\text{eff}}}{dr}\right|_{\bar r} = 0$，即未受干擾時 $\ddot r = 0$），必定滿足（課本 Eq. (8.87)）：

$$
\frac{l^2}{\mu^2 \bar r^3} = g\left(\bar r\right)
$$

消去兩邊常數項，並把 $\dfrac{l^2}{\mu^2\bar r^4}$ 換寫成 $\dfrac{g\left(\bar r\right)}{\bar r}$，即得微小偏離 $x\left(t\right)$ 的**線性化運動方程**（課本 Eq. (8.88), p. 318）：

$$
\boxed{\ddot x + \left[\frac{3l^2}{\mu^2 \bar r^4} + \left.\frac{dg\left(r\right)}{dr}\right|_{r=\bar r}\right]x \simeq 0 \quad\Longleftrightarrow\quad \ddot x + \left[\frac{3g\left(\bar r\right)}{\bar r} + \left.\frac{dg\left(r\right)}{dr}\right|_{r=\bar r}\right]x \simeq 0}
$$

---

### 1.2 穩定性判準與反冪次力結果

[▶ 09:40](https://youtu.be/_WLAe78PXMk?t=580)

中括號內是在 $r = \bar r$ 處求值的**常數**，記為 $C \equiv \dfrac{3g\left(\bar r\right)}{\bar r} + \left.\dfrac{dg\left(r\right)}{dr}\right|_{r=\bar r}$，其正負決定了軌道的命運：

| 係數 $C$ 的正負 | 近似方程 | 解的形式 | 物理行為與穩定性 |
|---|---|---|---|
| $C > 0$（令 $C = \omega_0^2$） | $\ddot x + \omega_0^2 x = 0$ | $x\left(t\right) = A\cos\omega_0 t + B\sin\omega_0 t$ | 在 $\bar r$ 附近作有限小振盪（若有耗散則逐漸回穩）$\implies$ **穩定** |
| $C < 0$（令 $C = -\omega_0^2$） | $\ddot x - \omega_0^2 x = 0$ | $x\left(t\right) = A e^{+\omega_0 t} + B e^{-\omega_0 t}$ | 一般情況下 $A \neq 0$，偏離隨時間**指數暴漲** $\implies$ **不穩定** |
| $C = 0$ | $\ddot x \simeq 0$ | 一階展開不足以判定 | 必須將泰勒展開做到 $x^2$（高階項）才能判定 |

> 【口頭】[▶ 12:15](https://youtu.be/_WLAe78PXMk?t=735) 老師笑稱：在 $C < 0$ 的情形中，除非「走狗屎運」讓初始條件恰巧使 $A = 0$（只剩 $e^{-\omega_0 t}$ 收斂項），否則只要有任何微小的 $A \neq 0$，指數暴漲項立刻主導，軌道必然不穩定。

因此**正圓軌道穩定的充分條件**是 $C > 0$。因為 $g\left(\bar r\right) > 0$，兩邊同除以 $g\left(\bar r\right)$ 得一般吸引型聯心力的穩定判準（課本 Eqs. (8.92b)–(8.93), p. 319）：

$$
\boxed{\frac{3}{\bar r} + \frac{\left.\dfrac{dg\left(r\right)}{dr}\right|_{r=\bar r}}{g\left(\bar r\right)} > 0 \quad\Longleftrightarrow\quad \frac{3}{\bar r} + \frac{F'\left(\bar r\right)}{F\left(\bar r\right)} > 0}
$$

代入反冪次吸引力 $F\left(r\right) = -\dfrac{k}{r^n}$（$k > 0$），即 $g\left(r\right) = \dfrac{k}{\mu r^n}$ 與 $g'\left(r\right) = -n\dfrac{k}{\mu r^{n+1}}$（上下消去 $\mu$）[▶ 16:38](https://youtu.be/_WLAe78PXMk?t=998)：

$$
\frac{3}{\bar r} + \frac{-n\dfrac{k}{\bar r^{n+1}}}{\dfrac{k}{\bar r^n}} > 0
\quad\Longrightarrow\quad
\left(3 - n\right)\frac{1}{\bar r} > 0
\quad\Longrightarrow\quad
\boxed{n < 3}
$$

（因 $\bar r > 0$，嚴格小於 $3$，不含等號；$n = 3$ 屬 $C = 0$ 臨界情形，需展開至高階項。）

> 【課本補充】課本 §8.10 (pp. 316–317, Eqs. (8.73)–(8.79)) 先從有效位能二階微分 $\left.\frac{\partial^2 V}{\partial r^2}\right|_{\rho} > 0$ 得出同樣的 $n < 3$ 條件，再用本節的 $g\left(r\right)$ 線性化微擾法（Eqs. (8.80)–(8.95)）額外求出徑向小振盪頻率 $\omega_0 = \sqrt{\frac{3g\left(\rho\right)}{\rho} + g'\left(\rho\right)}$，並指出 $n = 3$ 的進一步檢驗留作習題 8-22。

---

### 1.3 太陽系橢圓軌道的穩定性說明

[▶ 17:39](https://youtu.be/_WLAe78PXMk?t=1059)

- 萬有引力是反平方吸引力（$n = 2$），滿足 $n = 2 < 3$，故行星繞恆星公轉的**正圓軌道是穩定的**。
- 【口頭】至於實際觀測到的都是**橢圓軌道**：嚴格計算橢圓軌道的穩定性在數學上複雜許多；不過太陽系八大行星的橢圓偏心率 $\varepsilon$ 都很小（軌道非常接近正圓），因此直覺上可合理推測這些橢圓軌道同樣穩定。老師並補充：這裡的穩定性概念，與普通物理靜力學的穩定／不穩定平衡、以及熱統計物理的平衡態穩定性完全相同。

---

## 2. 橢圓軌道的進動：建立微擾軌道方程

[▶ 21:31](https://youtu.be/_WLAe78PXMk?t=1291)

實際太陽系（或任何恆星系統、人造衛星系統）中，行星除了受太陽萬有引力 $-\dfrac{GmM}{r^2}$ 吸引，還會受到**其他七大行星、小行星、彗星與塵埃**的微小引力干擾，導致橢圓軌道的長軸緩慢旋轉——即**進動（precession）**現象。

先回顧只考慮太陽吸引力的微分軌道方程（$l \neq 0$，且因太陽質量 $M \gg m$，近似取 $\mu \simeq m$）[▶ 25:23](https://youtu.be/_WLAe78PXMk?t=1523)：

$$
\frac{d^2}{d\theta^2}\left(\frac{1}{r}\right) + \frac{1}{r} = -\frac{\mu r^2}{l^2}\left(-\frac{GmM}{r^2}\right) \simeq \frac{Gm^2 M}{l^2} \equiv \frac{1}{\alpha}
$$

其中定義長度常數（對應課本 Eq. (8.63), p. 313）：

$$
\frac{1}{\alpha} \equiv \frac{Gm^2 M}{l^2}
$$

> 以下**不是逐字稿內容**，是依老師要求驗證 $\alpha$ 的量綱（[▶ 42:50](https://youtu.be/_WLAe78PXMk?t=2570)）：
> 由 $GmM = k$（量綱 $ML^3T^{-2}$）、$[l] = ML^2T^{-1}$，得
> $$\left[\alpha\right] = \frac{\left[l^2\right]}{\left[m\right]\left[GmM\right]} = \frac{M^2L^4T^{-2}}{M \cdot ML^3T^{-2}} = L$$
> 因此 $\frac{1}{\alpha}$ 與 $\frac{1}{r}$ 同為長度倒數（$L^{-1}$），量綱完全一致。

老師省去冗長的物理建模過程，直接給出加入其他星體微小干擾後的模擬項 $+\delta\cdot\dfrac{1}{r^2}$（其中 $\delta$ 是**很小的正參數**）[▶ 28:15](https://youtu.be/_WLAe78PXMk?t=1695)。引進變數 $u \equiv \dfrac{1}{r}$，得到含微擾的軌道方程（課本 Eq. (8.64), p. 314）：

$$
\boxed{\frac{d^2 u}{d\theta^2} + u = \frac{1}{\alpha} + \delta u^2 \qquad \left(u \equiv \frac{1}{r},\quad 0 < \delta \ll \alpha\right)}
$$

> 【課本補充】課本 §8.9 (pp. 312–313, Eqs. (8.62)–(8.63)) 指出：水星近日點每世紀進動約 $574''$，其中其他行星的牛頓微擾貢獻約 $531''$，餘下牛頓力學無法解釋的 $43''$/世紀則來自**廣義相對論（general relativity）**對引力定律的 $1/r^4$ 修正——正是廣義相對論直接給出上述方程中的 $+\delta u^2$ 項，其係數為 $\delta \equiv \dfrac{3GM}{c^2}$（注意 $\left[\frac{GM}{c^2}\right] = L$，故 $\delta u^2$ 量綱與 $u$ 同為 $L^{-1}$）。本集課堂則將 $+\delta u^2$ 當作模擬其他行星干擾的微擾模型，以示範求解進動的微擾計算技巧。

---

## 3. 迭代法（微擾展開）的數學架構

### 3.1 逐階展開試解

[▶ 31:38](https://youtu.be/_WLAe78PXMk?t=1898)

多出 $+\delta u^2$ 後，原本容易求解的線性常微分方程變成了**非線性二階常微分方程**，直接求精確解非常困難且沒必要。因為 $\delta$ 是小參數，老師採用**迭代法（iterative method）**——並再三強調：**迭代法（以及未來量子力學的含時微擾論）在數學本質上就是以小參數 $\delta$ 展開的泰勒展開式（微擾展開）**！

若 $\delta = 0$，精確解就是我們已解出的克卜勒橢圓軌道：

$$
u_0\left(\theta\right) \equiv \frac{1}{r_0\left(\theta\right)} = \frac{1}{\alpha}\left(1 + \varepsilon\cos\theta\right)
$$

當 $\delta \neq 0$ 但很小時，猜想精確解 $u\left(\theta\right)$ 可依 $\delta$ 的冪次逐階修正展開 [▶ 36:36](https://youtu.be/_WLAe78PXMk?t=2196)：

$$
\boxed{u\left(\theta\right) = u_0 + u_1 + u_2 + \cdots \qquad \left(\text{即 } \frac{1}{r} = \frac{1}{r_0} + \frac{1}{r_1} + \frac{1}{r_2} + \cdots\right)}
$$

各項的**數量級（order of magnitude）**逐階遞減：

| 修正項 | 數量級 | 意義 |
|---|---|---|
| $u_0 \equiv \dfrac{1}{r_0} = \dfrac{1}{\alpha}\left(1 + \varepsilon\cos\theta\right)$ | $O\left(\delta^0\right) = O\left(1\right)$ | 零階解（無微擾的克卜勒橢圓） |
| $u_1 \equiv \dfrac{1}{r_1}$ | $O\left(\delta^1\right)$ | 一階小量修正（後見之明：本題算到此階即足夠看出進動） |
| $u_2 \equiv \dfrac{1}{r_2}$ | $O\left(\delta^2\right)$ | 二階小量修正（需要更高精度時才計算） |

---

### 3.2 代入方程並依小參數冪次整理

[▶ 42:04](https://youtu.be/_WLAe78PXMk?t=2524)

將試解 $u = u_0 + u_1 + u_2 + \cdots$ 代入 $\dfrac{d^2 u}{d\theta^2} + u = \dfrac{1}{\alpha} + \delta u^2$：

**等號左側**直接依 $\delta$ 的冪次分組排列：

$$
\text{LHS} = \underbrace{\left(\frac{d^2 u_0}{d\theta^2} + u_0\right)}_{O\left(\delta^0\right)} + \underbrace{\left(\frac{d^2 u_1}{d\theta^2} + u_1\right)}_{O\left(\delta^1\right)} + \underbrace{\left(\frac{d^2 u_2}{d\theta^2} + u_2\right)}_{O\left(\delta^2\right)} + \cdots
$$

**等號右側**先提出 $u_0^2$，把小量比值 $\dfrac{u_1}{u_0} = O\left(\delta^1\right)$、$\dfrac{u_2}{u_0} = O\left(\delta^2\right)$ 展開（[▶ 47:00](https://youtu.be/_WLAe78PXMk?t=2820)）：

$$
\begin{aligned}
\text{RHS} &= \frac{1}{\alpha} + \delta\left(u_0 + u_1 + u_2 + \cdots\right)^2 \\
&= \frac{1}{\alpha} + \delta u_0^2\left(1 + \frac{u_1}{u_0} + \frac{u_2}{u_0} + \cdots\right)^2 \\
&= \frac{1}{\alpha} + \delta u_0^2\left(1 + 2\frac{u_1}{u_0} + 2\frac{u_2}{u_0} + \frac{u_1^2}{u_0^2} + \cdots\right) \\
&= \underbrace{\frac{1}{\alpha}}_{O\left(\delta^0\right)} + \underbrace{\delta u_0^2}_{O\left(\delta^1\right)} + \underbrace{2\delta u_0 u_1}_{O\left(\delta^2\right)} + \underbrace{\left(2\delta u_0 u_2 + \delta u_1^2\right)}_{O\left(\delta^3\right)} + \cdots
\end{aligned}
$$

> 【口頭】[▶ 49:45](https://youtu.be/_WLAe78PXMk?t=2985) 老師笑說整理這些級數需要耐心：「去看蔡明亮的電影，讓自己從頭到尾不要打瞌睡，你的耐心就很好了！」同時提醒展開時**每一階都不可漏項**（可檢查：$O\left(\delta^2\right)$ 只有 $2\delta u_0 u_1$，$O\left(\delta^3\right)$ 恰有 $2\delta u_0 u_2$ 與 $\delta u_1^2$ 兩項，確實無遺漏）。

**逐階對應求解原則**[▶ 51:50](https://youtu.be/_WLAe78PXMk?t=3110)：讓等號左、右兩側**同冪次 $\delta^k$ 的項各自相等**，就把一條非線性方程拆成一連串可逐層求解的**線性**方程：

$$
\begin{aligned}
O\left(\delta^0\right):&\quad \frac{d^2 u_0}{d\theta^2} + u_0 = \frac{1}{\alpha} \qquad\text{（已知解：} u_0 = \frac{1}{\alpha}\left(1 + \varepsilon\cos\theta\right)\text{）} \\
O\left(\delta^1\right):&\quad \frac{d^2 u_1}{d\theta^2} + u_1 = \delta u_0^2 \qquad\text{（下一集求解此一階修正方程！）} \\
O\left(\delta^2\right):&\quad \frac{d^2 u_2}{d\theta^2} + u_2 = 2\delta u_0 u_1
\end{aligned}
$$

這套結構是下一集算出橢圓軌道進動角的起點。

---

## 4. 一頁速查表

| 項目 | 核心公式或結論 | 關鍵推導 / 物理意義 |
|---|---|---|
| 正圓軌道微擾設定 | $F\left(r\right) = -\mu g\left(r\right)$，$r = \bar r + x$（$\lvert x\rvert \ll \bar r$） | 未微擾平衡條件 $\dfrac{l^2}{\mu^2\bar r^3} = g\left(\bar r\right)$ 消去常數項 |
| 線性化偏離方程 | $\ddot x + \left[\dfrac{3g\left(\bar r\right)}{\bar r} + \left.\dfrac{dg}{dr}\right\rvert_{\bar r}\right]x \simeq 0$ | 係數 $> 0$ 振盪（穩定）；$< 0$ 指數暴漲（不穩定）；$= 0$ 須展開至高階 |
| 一般穩定判準 | $\dfrac{3}{\bar r} + \dfrac{g'\left(\bar r\right)}{g\left(\bar r\right)} > 0 \iff \dfrac{3}{\bar r} + \dfrac{F'\left(\bar r\right)}{F\left(\bar r\right)} > 0$ | 由 $g\left(\bar r\right) > 0$ 同除而得 |
| 反冪次力穩定條件 | $F\left(r\right) = -\dfrac{k}{r^n} \implies \left(3 - n\right)\dfrac{1}{\bar r} > 0 \implies n < 3$ | 萬有引力 $n = 2 < 3$，正圓軌道穩定 |
| 含微擾軌道方程 | $\dfrac{d^2 u}{d\theta^2} + u = \dfrac{1}{\alpha} + \delta u^2$（$u \equiv \dfrac{1}{r},\ \dfrac{1}{\alpha} \equiv \dfrac{Gm^2M}{l^2}$） | 非線性；課本 §8.9 對應廣義相對論 $\delta = \frac{3GM}{c^2}$ |
| 迭代法（微擾展開） | $u = u_0 + u_1 + u_2 + \cdots$（量級 $1, \delta, \delta^2, \cdots$） | 依 $\delta^0, \delta^1, \delta^2$ 逐階對應：$\frac{d^2 u_1}{d\theta^2} + u_1 = \delta u_0^2$ |

---

## 5. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 一階微擾方程 $\dfrac{d^2 u_1}{d\theta^2} + u_1 = \delta u_0^2$ | [第 58 集（4-2）](58-orbital-precession.md)：正式求解特解 $u_1$，找出長期項（secular term）並導出橢圓軌道的進動角 $\Delta \simeq \frac{2\pi\delta}{\alpha}$ |
| 泰勒展開／微擾法思想 | 第 73–78 集（地表運動與柯氏力微擾展開）、以及未來量子力學微擾論 |

---

## 附：本集一句話總結

> **在正圓軌道半徑 $\bar r$ 附近做一階泰勒展開，得出反冪次吸引力 $F = -k/r^n$ 的穩定判準為 $n < 3$；而面對造成橢圓進動的非線性微擾軌道方程 $\frac{d^2 u}{d\theta^2} + u = \frac{1}{\alpha} + \delta u^2$，則以小參數 $\delta$ 的迭代展開將其拆為逐階線性方程，下一集即可解出進動角。**

---

*筆記依據林立教授「理論力學（二）」4-1 錄影逐字稿（whisper large-v3-turbo，52:40）、黑板影格核對與課本 `Thornton & Marion`（5th ed.）§§8.9–8.10 整理。*
