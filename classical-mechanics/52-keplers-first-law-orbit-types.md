---
course: 理論力學（二）（中興大學物理系，林立）
episode: 52
lecture: 2-3（行星運動第一定律：軌道的四種情形）
date: —
video: https://youtu.be/AmcbXhs3PP8
notes: 課本 `Thornton & Marion` Ch. 8 §§8.6–8.7 (pp. 296–302)
---

# 第 52 集 · 2-3：行星運動第一定律 [▶ 影片](https://youtu.be/AmcbXhs3PP8)

← 上一集：[51](51-differential-orbit-equation-and-spiral-example.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[53](53-keplers-first-law-second-half.md) →

> **課程**：理論力學（二）（Classical Mechanics II），國立中興大學物理系 — 第 52 集
> **講者**：林立教授
> **來源**：YouTube 錄影逐字稿（50:40，whisper large-v3-turbo）＋ 黑板影格核對 ＋ 課本 `Thornton & Marion`（5th ed.）§§8.6–8.7, pp. 296–302
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字：**26:45 以後的字幕很破碎**，很多句子聽不出來，所以第 3、4 節的算式以**黑板影格**為準，字幕只用來核對順序和大意。原因是影片從 26 分鐘起聲音損壞；老師在[第 53 集](53-keplers-first-law-second-half.md)重新補錄了這一段。
>
> 其他常見的聽錯：「聯心力」聽成「联系力／形成力」、「克卜勒」聽成「科普勒／克布勒」、「守恆量」聽成「手橫量／手橫亮」、「二階」聽成「二肩」、「彗星」聽成「會星」、「$\frac{1}{r}$ 形式」聽成「二分之一的形式」、「$r_0$、$\bar r$、$r_1$、$r_2$」聽成「20、二八／R8、21、22」、「$E$」聽成「1／一」、「極小值」聽成「奇效率」、「折返點」聽成「折番點」、「負的」聽成「負責」、「純虛數」聽成「純粹是續書」、「拋物線」聽成「拋物限位／破远轨」、「雙曲線」聽成「雙區縣位／双区轨高」。以下正文不再逐處標註。

> 把萬有引力 $U = -\frac{k}{r}$ 代進來。還沒解方程，只看 $U_{\text{eff}}$ 的圖和兩個折返點，就能分出**四種軌道**：正圓、橢圓、拋物線、雙曲線。由**總能量 $E$** 決定是哪一種。這一集先做分類，軌道真的是這些曲線，之後才證明。

---

## 目錄

- [0. 這堂課怎麼進行](#0-這堂課怎麼進行)
- [1. 吸引力不一定能束縛住粒子](#1-吸引力不一定能束縛住粒子)
- [2. 整理：手上的三個武器](#2-整理手上的三個武器)
- [3. 萬有引力的等效位能](#3-萬有引力的等效位能)
  - [3.1 四個特殊位置](#31-四個特殊位置)
  - [3.2 折返點](#32-折返點)
- [4. 四種情形](#4-四種情形)
- [5. 一頁速查表](#5-一頁速查表)
- [6. 與後續集數的連結](#6-與後續集數的連結)

---

## 0. 這堂課怎麼進行

| 步驟 | 影片 | 對應課本（Thornton & Marion 5th ed.） |
|---|---|---|
| 例題收尾：吸引力不一定束縛 | [▶ 00:00](https://youtu.be/AmcbXhs3PP8?t=0) | Example 8.3 (pp. 294–295) |
| 整理求解方法 | [▶ 10:16](https://youtu.be/AmcbXhs3PP8?t=616) | §§8.3–8.4 (pp. 289–293) |
| 萬有引力的 $U_{\text{eff}}$，四個特殊位置 | [▶ 19:36](https://youtu.be/AmcbXhs3PP8?t=1176) | §8.6, Eq. (8.37), Figs. 8-5, 8-6 (pp. 297–298) |
| 折返點 | [▶ 33:03](https://youtu.be/AmcbXhs3PP8?t=1983) | §8.5, Eq. (8.30) (p. 295) |
| 四種情形 | [▶ 40:36](https://youtu.be/AmcbXhs3PP8?t=2436) | §8.7 (pp. 300–301) |

> **符號**：沿用[第 50 集](50-solving-two-body-central-force.md)的 $E$、$l$、$U_{\text{eff}}$。本集設 $l \ne 0$。

---

## 1. 吸引力不一定能束縛住粒子

[▶ 00:00](https://youtu.be/AmcbXhs3PP8?t=0)

上一集的例題（螺線軌道）裡，力是**吸引**的，粒子卻能跑到無窮遠。原因是總能量

$$
E = 0 = U_{\text{eff}}\left(r \to \infty\right)
$$

剛好夠它走到無窮遠。

所以**吸引力只負責吸引，不保證束縛**。會不會被束縛，要看初始條件給的**總能量**。

---

## 2. 整理：手上的三個武器

[▶ 10:16](https://youtu.be/AmcbXhs3PP8?t=616)

本來有兩條運動方程。第二條（$\theta$ 方程）已經改寫成第一個守恆量，所以手上有**兩個守恆量和一條運動方程**：

| 武器 | 式子 | 用處 |
|---|---|---|
| **角動量守恆** | $\mu r^2\dot\theta = l$ | 等面積定律；已知軌道 $r\left(\theta\right)$ 時，用 $dt = \frac{\mu r^2}{l}d\theta$ 把對 $t$ 的積分換成對 $\theta$ |
| **能量守恆** | $\frac{1}{2}\mu\dot r^2 + U_{\text{eff}}\left(r\right) = E$ | **畫圖做定性分析**；用 $dt = \pm\frac{dr}{\sqrt{\frac{2}{\mu}\left(E - U_{\text{eff}}\right)}}$ 求 $r\left(t\right)$；用連鎖律求軌道 |
| **徑向運動方程** | $\frac{d^2}{d\theta^2}\frac{1}{r} + \frac{1}{r} = -\frac{\mu r^2}{l^2}F\left(r\right)$ | 已知力求軌道；或反過來，已知軌道求力 |

要證明行星軌道是橢圓，老師選**第三個**，因為不用算有根號的積分，最方便。

> 黑板在這張整理表裡，第三式的分母寫成 $l$，少了平方。正確的是 $l^2$，見[第 51 集](51-differential-orbit-equation-and-spiral-example.md)的推導和課本 Eq. (8.20)。

---

## 3. 萬有引力的等效位能

[▶ 19:36](https://youtu.be/AmcbXhs3PP8?t=1176)

兩個粒子是太陽和行星，原點選在太陽。太陽比任何行星都重很多，所以 $\mu$ 很接近行星的質量。

萬有引力的位能，和對應的等效位能是

$$
U\left(r\right) = -\frac{k}{r}\ \left(k > 0\right), \qquad \boxed{U_{\text{eff}}\left(r\right) = -\frac{k}{r} + \frac{l^2}{2\mu r^2}}
$$

解方程之前，**先畫圖**。曲線的樣子是：$r$ 很小時，離心項贏，往上衝到 $+\infty$；$r$ 很大時，引力項贏，從下方趨近 0；中間有一個最低點。

### 3.1 四個特殊位置

[▶ 22:44](https://youtu.be/AmcbXhs3PP8?t=1364)

| 位置 | 定義 |
|---|---|
| $r_0$ | $U_{\text{eff}} = 0$ |
| $\bar r$ | $U_{\text{eff}}$ 的極小點 |
| $r_1$ | $U_{\text{eff}} = E$，較小的折返點 |
| $r_2$ | $U_{\text{eff}} = E$，較大的折返點 |

**$r_0$**：

$$
-\frac{k}{r_0} + \frac{l^2}{2\mu r_0^2} = 0 \quad\Longrightarrow\quad \boxed{r_0 = \frac{l^2}{2\mu k}}
$$

**$\bar r$**：一次微分等於 0，

$$
\left.\frac{dU_{\text{eff}}}{dr}\right|_{\bar r} = \frac{k}{\bar r^2} - \frac{l^2}{\mu\bar r^3} = 0 \quad\Longrightarrow\quad \boxed{\bar r = \frac{l^2}{\mu k}} = 2r_0
$$

> 黑板這一步的分母寫成 $2\mu\bar r^3$，多了一個 2。老師在第 53 集（補錄）更正：微分後 2 要消掉。這裡直接寫正確的式子。

因為 $k > 0$，兩個都是正的，**一定存在**。一次微分為 0 只是極值的條件，嚴格來說還要看二次微分；老師直接從圖判斷它是極小。

**極小值**：把 $\bar r$ 代回去，

$$
\boxed{U_{\text{eff}}\left(\bar r\right) = -\frac{\mu k^2}{l^2} + \frac{\mu k^2}{2l^2} = -\frac{\mu k^2}{2l^2}}
$$

> 以下**不是逐字稿內容**，是依二次微分推論的：
> $$\left.\frac{d^2U_{\text{eff}}}{dr^2}\right|_{\bar r} = -\frac{2k}{\bar r^3} + \frac{3l^2}{\mu\bar r^4} = \frac{1}{\bar r^3}\left(-2k + \frac{3l^2}{\mu\bar r}\right) = \frac{k}{\bar r^3} > 0$$
> 所以真的是極小。

### 3.2 折返點

[▶ 33:03](https://youtu.be/AmcbXhs3PP8?t=1983)

在折返點 $U_{\text{eff}} = E$。這是 $\frac{1}{r}$ 的一元二次方程：

$$
\frac{l^2}{2\mu}\left(\frac{1}{r}\right)^2 - k\left(\frac{1}{r}\right) - E = 0
$$

用公式解，$\frac{1}{r_1}$ 取正號，$\frac{1}{r_2}$ 取負號（$r_1$ 比較小，倒數就比較大）：

$$
\frac{1}{r_{1,2}} = \frac{k \pm \sqrt{k^2 + \frac{2El^2}{\mu}}}{l^2/\mu}
$$

提出 $k$：

$$
\boxed{\frac{1}{r_{1,2}} = \frac{\mu k}{l^2}\left(1 \pm \sqrt{1 + \frac{2El^2}{\mu k^2}}\right)}
$$

**根號裡不會是負的**，因為總能量一定不低於 $U_{\text{eff}}$ 的極小值：

$$
E \ge -\frac{\mu k^2}{2l^2} \quad\Longrightarrow\quad 1 + \frac{2El^2}{\mu k^2} \ge 0
$$

但 $\frac{1}{r_2}$ 取的是負號，**可能算出負的**。$r$ 不能是負的，所以那時 $r_2$ **不存在**，粒子沒有被束縛。

---

## 4. 四種情形

[▶ 40:36](https://youtu.be/AmcbXhs3PP8?t=2436)

**① $-\frac{\mu k^2}{2l^2} < E < 0$：橢圓**。$E$ 是負的，寫成 $E = -\lvert E\rvert$ 比較不會弄錯：

$$
\frac{1}{r_{1,2}} = \frac{\mu k}{l^2}\left(1 \pm \sqrt{1 - \frac{2\lvert E\rvert l^2}{\mu k^2}}\right)
$$

根號小於 1，所以兩個都是正的，**$r_1$ 和 $r_2$ 都存在**，粒子在兩者之間運動。

**② $E = -\frac{\mu k^2}{2l^2}$：正圓**。根號剛好是 0：

$$
\frac{1}{r_1} = \frac{1}{r_2} = \frac{\mu k}{l^2} = \frac{1}{\bar r}
$$

兩個折返點合成一個，$r$ 不變。

**③ $E = 0$：拋物線**。根號剛好是 1：

$$
\frac{1}{r_1} = \frac{2\mu k}{l^2} = \frac{1}{r_0}, \qquad \frac{1}{r_2} = 0 \quad\Longrightarrow\quad r_2 \to \infty
$$

**④ $E > 0$：雙曲線**。根號大於 1：

$$
\frac{1}{r_1} = \frac{\mu k}{l^2}\left(1 + \sqrt{1 + \frac{2El^2}{\mu k^2}}\right) > \frac{2\mu k}{l^2}, \qquad \frac{1}{r_2} < 0
$$

$r_2$ **不存在**，只有 $r_1$，而且 $r_1 < r_0$。

| 情形 | 總能量 | $r_1$ | $r_2$ | 軌道 | 範圍 |
|---|---|---|---|---|---|
| ② | $E = -\frac{\mu k^2}{2l^2}$ | $\bar r$ | $\bar r$ | 正圓 | 有限 |
| ① | $-\frac{\mu k^2}{2l^2} < E < 0$ | $r_0 < r_1 < \bar r$ | $r_2 > \bar r$ | 橢圓 | 有限 |
| ③ | $E = 0$ | $r_0$ | $\infty$ | 拋物線 | 開放 |
| ④ | $E > 0$ | $r_1 < r_0$ | 不存在 | 雙曲線 | 開放 |

【口頭】把 $E$ 從最低點慢慢調高：$r_1$ 由 $\bar r$ 往 $r_0$ 靠近，$r_2$ 越來越大。$E$ 到 0 時，$r_2$ 跑到無窮遠，軌道就打開了。

【口頭】彗星也一樣。哈雷彗星約 76 年回來一次，軌道是離心率很大的橢圓；沒有被束縛的彗星，只會拜訪太陽系一次。

> 這一集只證明了**運動範圍**。軌道的形狀真的是橢圓、拋物線、雙曲線，老師說之後才證明。

> 【課本補充】課本定義**離心率**（eccentricity）$\varepsilon \equiv \sqrt{1 + \frac{2El^2}{\mu k^2}}$，Eq. (8.40)，正是上面的根號。所以四種情形依序是 $0 < \varepsilon < 1$、$\varepsilon = 0$、$\varepsilon = 1$、$\varepsilon > 1$ (p. 301)。

---

## 5. 一頁速查表

| 概念 / 主題 | 核心公式或結論 | 關鍵推導 / 物理意義 |
|---|---|---|
| 會不會束縛 | 看總能量 $E$ | 吸引力不保證束縛 |
| 等效位能 | $U_{\text{eff}} = -\frac{k}{r} + \frac{l^2}{2\mu r^2}$ | 近處離心項贏，遠處引力項贏 |
| 零點 | $r_0 = \frac{l^2}{2\mu k}$ | $U_{\text{eff}} = 0$ |
| 極小點 | $\bar r = \frac{l^2}{\mu k} = 2r_0$ | 一次微分為 0 |
| 極小值 | $-\frac{\mu k^2}{2l^2}$ | $E$ 不能比它低 |
| 折返點 | $\frac{1}{r_{1,2}} = \frac{\mu k}{l^2}\left(1 \pm \sqrt{1 + \frac{2El^2}{\mu k^2}}\right)$ | $U_{\text{eff}} = E$ 是 $\frac{1}{r}$ 的二次方程 |
| $E < 0$ | 正圓或橢圓，有限 | $\frac{1}{r_2} > 0$ |
| $E = 0$ | 拋物線，開放 | $\frac{1}{r_2} = 0$ |
| $E > 0$ | 雙曲線，開放 | $\frac{1}{r_2} < 0$，$r_2$ 不存在 |

---

## 6. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 後半段補錄、兩處黑板勘誤與課尾思考題 | [第 53 集（2-3.5）](53-keplers-first-law-second-half.md)：行星運動第一定律（後半段，音訊補錄） |
| 用徑向運動方程求軌道、橢圓軌道和折返點 $r_1$、$r_2$ | [第 54 集（3-1）](54-elliptical-orbits.md)：行星運動的橢圓軌道 |
| 四種曲線 | 第 55 集（3-2）：關於平面中的二次曲線 |

---

## 附：本集一句話總結

> **萬有引力下，總能量決定軌道：$E < 0$ 被束縛，是正圓或橢圓；$E = 0$ 是拋物線；$E > 0$ 是雙曲線，粒子會跑到無窮遠。**

---

*筆記依據林立教授「理論力學（二）」2-3 錄影逐字稿（whisper large-v3-turbo，50:40）、黑板影格與 `Thornton & Marion`（5th ed.）§§8.6–8.7 整理。*
