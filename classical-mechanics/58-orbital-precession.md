---
course: 理論力學（二）（中興大學物理系，林立）
episode: 58
lecture: 4-2（軌道的進動）
date: —
video: https://youtu.be/q2ngfAG5X8U
notes: 課本 `Thornton & Marion` Ch. 8 §8.8 (pp. 305–306)、§8.9 (pp. 312–316)
---

# 第 58 集 · 4-2：軌道的進動 [▶ 影片](https://youtu.be/q2ngfAG5X8U)

← 上一集：[57](57-orbit-stability-and-precession.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[59](59-spacecraft-flight-and-scattering-intro.md) →

> **課程**：理論力學（二）（Classical Mechanics II），國立中興大學物理系 — 第 58 集
> **講者**：林立教授
> **來源**：YouTube 錄影逐字稿（52:38，whisper large-v3-turbo）＋ 黑板影格核對 ＋ 課本 `Thornton & Marion`（5th ed.）§8.8, pp. 305–306；§8.9, pp. 312–316
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「進動現象」聽成「近動／進洞／進動線上」、「冪次」聽成「密次」、「$u_0$」聽成「幽靈」、「$u_1$」聽成「UE」、「$\varepsilon$」聽成「Y／1⁵y」、「未知待解」聽成「未知代解」、「數學」聽成「復學」、「橢圓」聽成「拖遠／火源／左辺」、「歲差」聽成「碎差」、「剛體」聽成「鋼體」、「泰勒展開」聽成「太樂／態度展開」、「$2\pi$」聽成「二拍」、「反時針」聽成「反式真」、「重力場」聽成「重立場」、「重力紅位移」聽成「眾力紅卫儀」、「質點」聽成「指點」、「近似」聽成「禁止」、「萬有引力」聽成「彎游引力」等。以下正文依黑板影格還原，不再逐處標註。

> 行星的橢圓軌道會**慢慢轉動**，叫做**進動**。做法是在軌道方程裡加一個很小的項 $\delta u^2$，再用**迭代法**一階一階地解。解到一階就會出現 $\theta\sin\theta$，它不是週期函數，所以軌道每轉一圈就多偏一個小角度 $\frac{2\pi\delta}{\alpha}$。最後 10 分鐘開始講太空船去火星。

---

## 目錄

- [0. 這堂課怎麼進行](#0-這堂課怎麼進行)
- [1. 迭代法：一階一階地解](#1-迭代法一階一階地解)
- [2. 求解一階修正](#2-求解一階修正)
- [3. 為什麼會進動](#3-為什麼會進動)
  - [3.1 什麼是進動](#31-什麼是進動)
  - [3.2 抓住關鍵項](#32-抓住關鍵項)
  - [3.3 每圈多轉的角度](#33-每圈多轉的角度)
- [4. 進動的原因與廣義相對論](#4-進動的原因與廣義相對論)
- [5. 應用：從地球發射太空船到火星](#5-應用從地球發射太空船到火星)
- [6. 一頁速查表](#6-一頁速查表)
- [7. 與後續集數的連結](#7-與後續集數的連結)

---

## 0. 這堂課怎麼進行

| 步驟 | 影片 | 對應課本（Thornton & Marion 5th ed.） |
|---|---|---|
| 迭代法的步驟 | [▶ 00:00](https://youtu.be/q2ngfAG5X8U?t=0) | §8.9, Eqs. (8.64)–(8.65) (p. 314) |
| 求解一階修正 $u_1$ | [▶ 06:54](https://youtu.be/q2ngfAG5X8U?t=414) | Eqs. (8.66)–(8.68) (p. 314) |
| 什麼是進動 | [▶ 21:23](https://youtu.be/q2ngfAG5X8U?t=1283) | §8.9 (p. 312) |
| 關鍵項，每圈多轉的角度 | [▶ 27:11](https://youtu.be/q2ngfAG5X8U?t=1631) | Eqs. (8.69)–(8.72a) (p. 315) |
| 廣義相對論 | [▶ 36:48](https://youtu.be/q2ngfAG5X8U?t=2208) | §8.9 (pp. 312–316) |
| 太空船到火星 | [▶ 43:23](https://youtu.be/q2ngfAG5X8U?t=2603) | §8.8 (pp. 305–306) |

> **符號**：$u \equiv \frac{1}{r}$；$\frac{1}{\alpha} \equiv \frac{\mu k}{l^2}$，所以 $\alpha$ 就是[第 54 集](54-elliptical-orbits.md)的 $r_3$；$\varepsilon$ 是離心率；$\delta$ 是很小的正參數。

---

## 1. 迭代法：一階一階地解

[▶ 00:00](https://youtu.be/q2ngfAG5X8U?t=0)

上一集加了小干擾之後，軌道方程變成

$$
\frac{d^2u}{d\theta^2} + u = \frac{1}{\alpha} + \delta u^2
$$

把解寫成 $u = u_0 + u_1 + u_2 + \cdots$，其中 $u_n$ 的大小是 $\delta^n$ 的層級。代進去後，**兩邊同一個冪次要相等**：

$$
\begin{aligned}
O\left(\delta^0\right): \quad & \frac{d^2u_0}{d\theta^2} + u_0 = \frac{1}{\alpha} \\
O\left(\delta^1\right): \quad & \frac{d^2u_1}{d\theta^2} + u_1 = \delta u_0^2 \\
O\left(\delta^2\right): \quad & \frac{d^2u_2}{d\theta^2} + u_2 = 2\delta u_0u_1
\end{aligned}
$$

**從低階往高階解**。每一條的右邊只用到前面已經解出來的東西，所以每次只有一個未知函數：

1. 零階：就是原來的橢圓，$u_0 = \frac{1}{\alpha}\left(1 + \varepsilon\cos\theta\right)$。
2. 一階：代入 $u_0$，解 $u_1$。
3. 二階：代入 $u_0$、$u_1$，解 $u_2$。以此類推。

這就是**迭代法**，數學上就是泰勒展開。要定性解釋進動，做到**一階就夠了**。

---

## 2. 求解一階修正

[▶ 06:54](https://youtu.be/q2ngfAG5X8U?t=414)

代入 $u_0$，並用 $\cos^2\theta = \frac{1 + \cos2\theta}{2}$：

$$
\frac{d^2u_1}{d\theta^2} + u_1 = \frac{\delta}{\alpha^2}\left(1 + \varepsilon\cos\theta\right)^2 = \underbrace{\frac{\delta}{\alpha^2}\left(1 + \frac{\varepsilon^2}{2}\right)}_{①} + \underbrace{\frac{\delta\varepsilon^2}{2\alpha^2}\cos2\theta}_{②} + \underbrace{\frac{2\delta\varepsilon}{\alpha^2}\cos\theta}_{③}
$$

對右邊每一項，各猜 $u_1$ 裡的一項。

**① 常數項**：常數微分是 0，所以直接放同樣的常數 $\frac{\delta}{\alpha^2}\left(1 + \frac{\varepsilon^2}{2}\right)$。

**② $\cos2\theta$ 項**：猜 $B\cos2\theta$。

$$
-4B\cos2\theta + B\cos2\theta = -3B\cos2\theta = \frac{\delta\varepsilon^2}{2\alpha^2}\cos2\theta \quad\Longrightarrow\quad B = -\frac{\delta\varepsilon^2}{6\alpha^2}
$$

**③ $\cos\theta$ 項**：先猜 $A\cos\theta$，**失敗**：

$$
-A\cos\theta + A\cos\theta = 0 \ne \frac{2\delta\varepsilon}{\alpha^2}\cos\theta
$$

改猜 $C\,\theta\sin\theta$：

$$
\begin{aligned}
\frac{d^2}{d\theta^2}\left(C\theta\sin\theta\right) + C\theta\sin\theta &= \frac{d}{d\theta}\left[C\left(\sin\theta + \theta\cos\theta\right)\right] + C\theta\sin\theta \\
&= C\cos\theta + C\cos\theta - C\theta\sin\theta + C\theta\sin\theta \\
&= 2C\cos\theta
\end{aligned}
$$

$\theta\sin\theta$ 剛好消掉，得到 $C = \frac{\delta\varepsilon}{\alpha^2}$。

【口頭】怎麼會想到這樣猜？靠經驗，也就是不斷試錯。

合起來：

$$
\boxed{u_1 = \frac{\delta}{\alpha^2}\left(1 + \frac{\varepsilon^2}{2}\right) + \frac{\delta\varepsilon}{\alpha^2}\theta\sin\theta - \frac{\delta\varepsilon^2}{6\alpha^2}\cos2\theta}
$$

老師請大家養成習慣，把解代回方程驗算一次。

---

## 3. 為什麼會進動

### 3.1 什麼是進動

[▶ 21:23](https://youtu.be/q2ngfAG5X8U?t=1283)

沒有干擾時，橢圓軌道自我封閉，每一圈都走同一條路。

有**進動**時，行星一面公轉，橢圓的長軸和短軸的**方向也慢慢在轉**。實際上轉得非常慢，黑板的圖是故意畫得很誇張。

【口頭】地球軌道的進動會讓春分點慢慢移動，這是**歲差**的來源之一。另一個來源是地球自轉軸的方向也在變，留到第 11 章剛體轉動。

> 【課本補充】課本把這兩件事分開算：近日點的進動，是在歲差**之外另外加上**的。歲差大約是每世紀 $5025.6$ 角秒，比水星近日點的 $574$ 角秒大得多 (p. 312 註腳)。

### 3.2 抓住關鍵項

[▶ 24:30](https://youtu.be/q2ngfAG5X8U?t=1470)

看 $u_0 + u_1$ 的每一項：

- 常數和 $\cos2\theta$ 都是 $\theta$ 的**週期函數**，轉一圈就回到原來的值，**不會**造成進動。
- **$\theta\sin\theta$ 不是週期函數**，前面的 $\theta$ 會一直變大。造成進動的就是它。

所以只留下原來的橢圓和關鍵項：

$$
u \approx \frac{1}{\alpha}\left[1 + \varepsilon\cos\theta + \varepsilon\frac{\delta}{\alpha}\theta\sin\theta\right]
$$

這可以合成一個 cos。因為 $\delta$ 很小，$\cos\left(\frac{\delta}{\alpha}\theta\right) \approx 1$，$\sin\left(\frac{\delta}{\alpha}\theta\right) \approx \frac{\delta}{\alpha}\theta$，誤差分別是 $\delta^2$ 和 $\delta^3$ 的層級：

$$
\cos\left(\theta - \frac{\delta}{\alpha}\theta\right) = \cos\theta\cos\left(\frac{\delta}{\alpha}\theta\right) + \sin\theta\sin\left(\frac{\delta}{\alpha}\theta\right) \approx \cos\theta + \frac{\delta}{\alpha}\theta\sin\theta
$$

$$
\boxed{\frac{1}{r} \approx \frac{1}{\alpha}\left[1 + \varepsilon\cos\left(\theta - \frac{\delta}{\alpha}\theta\right)\right]}
$$

### 3.3 每圈多轉的角度

[▶ 34:14](https://youtu.be/q2ngfAG5X8U?t=2054)

- $t = 0$：設 $\theta = 0$，$\frac{1}{r}$ 最大，$r$ 最小，也就是在**近日點**。
- $t = T$（過了一個週期）：$r$ 回到最小，cos 裡面要剛好是 $2\pi$：

$$
\theta - \frac{\delta}{\alpha}\theta = 2\pi \quad\Longrightarrow\quad \theta = \frac{2\pi}{1 - \frac{\delta}{\alpha}} \approx 2\pi\left(1 + \frac{\delta}{\alpha}\right) = 2\pi + \frac{2\pi\delta}{\alpha}
$$

所以再回到近日點時，不是轉 $2\pi$，而是**多轉了一點**：

$$
\boxed{\Delta = \frac{2\pi\delta}{\alpha}}
$$

因為 $\delta > 0$，進動的方向**和公轉的方向相同**（黑板上是反時針）。

---

## 4. 進動的原因與廣義相對論

[▶ 36:48](https://youtu.be/q2ngfAG5X8U?t=2208)

老師的說法是：$\delta u^2$ 模擬**其他行星**的干擾。

- **定性**：牛頓力學就能解釋，為什麼會進動、往哪個方向進動。
- **定量**：數值和觀測不符，尤其是**水星**。要加上愛因斯坦**廣義相對論**的修正（弱重力場的一階修正）才會符合。

【口頭】廣義相對論的驗證並不多，常見的有：

1. 水星軌道的進動。
2. 遠方恆星的光經過太陽旁邊時會偏折，在日全食時觀測到。
3. 重力紅位移。

> **課堂與課本說法不同**：課本裡的 $\delta u^2$ **不是**其他行星的干擾，而是**廣義相對論**對重力的修正，$\delta = \frac{3GM}{c^2}$，Eqs. (8.62)–(8.63) (p. 313)。兩邊的數學完全一樣，只是 $\delta$ 的來源不同。

> 【課本補充】水星近日點的進動（§8.9, pp. 312–316）：
> - 觀測到的大約是每世紀 $574$ 角秒。
> - 用牛頓力學計算其他行星的影響，大約有 $531$ 角秒。
> - 剩下的 $43$ 角秒，牛頓力學解釋不了，廣義相對論算出 $43.03$ 角秒，幾乎完全符合。
> - 相對論造成的每圈進動是 $\Delta \approx \frac{6\pi GM}{ac^2\left(1 - \varepsilon^2\right)}$，Eq. (8.72c)。$a$ 越小、$\varepsilon$ 越大就越明顯，所以水星最適合用來驗證。

---

## 5. 應用：從地球發射太空船到火星

[▶ 43:23](https://youtu.be/q2ngfAG5X8U?t=2603)

真正的計算要用很複雜的電腦程式。課堂做了四個近似：

1. 只考慮太空船和**太陽**之間的引力。（最粗糙的一個：實際上最花錢的，就是脫離地球的引力。）
2. 太陽、地球、火星、太空船都當成**質點**。
3. 地球和火星的公轉軌道都是**正圓**，半徑是 $r_1$ 和 $r_2$。（還不錯，兩者的離心率都不大。）
4. 忽略地球和火星的**自轉**。（實際上會利用自轉：在低緯度，向東發射。）

**軌道**：太空船只受太陽的引力，就像另一顆行星，走**半個橢圓**。出發時的地球和抵達時的火星，剛好在太陽的**兩側**，三點連成一直線。所以橢圓的長軸是 $r_1 + r_2$：

$$
\boxed{a = \frac{r_1 + r_2}{2}}
$$

> 老師不確定這種位置是不是叫「衝」。以下**不是逐字稿內容**，是依天文學名詞的定義補充的：從地球看，外行星和太陽在**相反**方向叫**衝**，這時地球在太陽和火星中間；火星在太陽另一側叫**合**。而且這裡是**出發時**的地球和**抵達時**的火星，不是同一時刻，所以兩個名詞都不適用。

> 【課本補充】這種最省能量的半橢圓轉移軌道，叫做**霍曼轉移**（Hohmann transfer），要點火兩次 (p. 305)。

接下來**只從能量**來看，要提供太空船多少能量。

**（一）發射前**：太空船停在地球上，跟著地球一起繞太陽公轉。設地球公轉的速率是 $v_i$，太空船的質量是 $m$：

$$
E_i = \frac{1}{2}mv_i^2 - \frac{k}{r_1}
$$

位能裡的距離是 $r_1$，因為太空船還在地球上。

老師留的思考題：這裡沒有考慮**角動量**，會不會有影響？

發射需要多少能量，下一集繼續。

---

## 6. 一頁速查表

| 概念 / 主題 | 核心公式或結論 | 關鍵推導 / 物理意義 |
|---|---|---|
| 加了干擾的方程 | $\frac{d^2u}{d\theta^2} + u = \frac{1}{\alpha} + \delta u^2$ | $\frac{1}{\alpha} = \frac{\mu k}{l^2}$ |
| 迭代法 | 兩邊同一個 $\delta$ 冪次相等 | 從低階往高階，每次只有一個未知 |
| 一階方程 | $\frac{d^2u_1}{d\theta^2} + u_1 = \delta u_0^2$ | 右邊已知 |
| $\cos\theta$ 項的解 | $C\theta\sin\theta$，$C = \frac{\delta\varepsilon}{\alpha^2}$ | 猜 $\cos\theta$ 會變成 0 |
| 關鍵項 | $\theta\sin\theta$ | 不是週期函數 |
| 進動的軌道 | $\frac{1}{r} \approx \frac{1}{\alpha}\left[1 + \varepsilon\cos\left(\theta - \frac{\delta}{\alpha}\theta\right)\right]$ | 忽略 $\delta^2$ 以上 |
| 每圈進動 | $\Delta = \frac{2\pi\delta}{\alpha}$ | $\theta - \frac{\delta}{\alpha}\theta = 2\pi$ |
| 水星 | 要用廣義相對論才能定量符合 | 剩下每世紀 43 角秒 |
| 到火星的軌道 | $a = \frac{r_1 + r_2}{2}$ | 只受太陽引力，走半個橢圓 |
| 發射前的能量 | $E_i = \frac{1}{2}mv_i^2 - \frac{k}{r_1}$ | 跟著地球公轉 |

---

## 7. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 半長軸 $a$ 和發射前的能量 $E_i$ | [第 59 集（4-3）](59-spacecraft-flight-and-scattering-intro.md)：太空船的飛行 |
| 地球自轉軸的進動 | 老師說留到第 11 章剛體轉動 |

---

## 附：本集一句話總結

> **小干擾 $\delta u^2$ 在一階解裡產生 $\theta\sin\theta$，讓橢圓軌道每圈多轉 $\frac{2\pi\delta}{\alpha}$，這就是進動；水星的數值要用廣義相對論才對得上。**

---

*筆記依據林立教授「理論力學（二）」4-2 錄影逐字稿（whisper large-v3-turbo，52:38）、黑板影格與 `Thornton & Marion`（5th ed.）§§8.8–8.9 整理。*
