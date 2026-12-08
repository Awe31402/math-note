---
course: 高等微積分（臺大數學系，101 學年度）
episode: 40
lecture: 單元 40
date: 待補
video: https://youtu.be/WqvDy0udZ7w
notes: 講義 `38_講義_再談導數(1).pdf`（第十章）§10.4 Remark（螞蟻不是最短路徑）、§10.6 例（$f_{xy}\ne f_{yx}$）與作用素 $D$、§10.7 可微分函數（定理 10-8、例 1、例 2、定理 10-9）、§10.8 A Taylor 展式（定理 10-10 加權平均值定理、二階與三階展開）pp. 8–20
---

# 第 40 集 · 單元 40：可微分函數與 Taylor 展式 [▶ 影片](https://youtu.be/WqvDy0udZ7w)

← 上一集：[39](39-gradient-and-its-meaning.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[41](41-derivatives-and-extrema.md) →

> **課程**：高等微積分（Advanced Calculus），臺大數學系，NTU OCW 101 學年度 — 第 40 集
> **講者**：陳金次教授
> **來源**：YouTube 錄影逐字稿（1:38:06，whisper large-v3-turbo）＋ 講義 `38_講義_再談導數(1).pdf` pp. 8–20
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【Q&A】` 學生提問與回答
> - `【講義補充】` 講義有、課堂沒講
> - `⚠️ 逐字稿缺字` 字幕聽錯；寫出原字幕和修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：「捷徑」照用，「小蟲」聽成「小松」，「人為稀幻」不明（應是「人為地削平」之類），「Holmboe」聽成「HOMOE」，「Abel」聽成「阿伯／RBL」，「可微分」聽成「可為分／可維分／可違分／可憐的」，「偏導數」聽成「偏倒數／篇老數」，「極座標」聽成「採集作標／極坐標」，「切平面」照用，「Cauchy 不等式」聽成「虛化字不等字／需要值不等」，「Komatsu 估計」聽成「コマーズ估計／KOMAZU」，「習題」聽成「席題」，「Taylor 展式」聽成「泰勒展示／胎樂展示」，「加權平均值定理」聽成「加權平均日定／價格平均值定理」，「integration by parts」聽成「In the Grim by Pop／Integrant by part」，「剩餘項」聽成「勝率項／勝域項」，「微積分基本定理」聽成「維均基本定理／微基因基本定理」，「連續」聽成「黏區」。以下一律用正確的字。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 螞蟻的路徑為什麼不是捷徑](#1-螞蟻的路徑為什麼不是捷徑)
- [2. $f_{xy}\ne f_{yx}$ 的典型例子](#2-f_xyne-f_yx-的典型例子)
- [3. 高階偏導數與作用素 $D$](#3-高階偏導數與作用素-d)
- [4. 二變數的可微分](#4-二變數的可微分)
- [5. 定理 10-8：偏導數連續 ⇒ 可微分](#5-定理-10-8偏導數連續--可微分)
- [6. 例：可微分與不可微分](#6-例可微分與不可微分)
- [7. 加權平均值定理](#7-加權平均值定理)
- [8. Taylor 展式的證明](#8-taylor-展式的證明)
- [9. 一頁速查表](#9-一頁速查表)
- [10. 與後續集數的連結](#10-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 講義 |
|---|---|---|
| 螞蟻不是捷徑 | [▶ 00:30](https://youtu.be/WqvDy0udZ7w?t=30) | §10.4 Remark |
| $f_{xy}\ne f_{yx}$ | [▶ 11:53](https://youtu.be/WqvDy0udZ7w?t=713) | §10.6 例 |
| 作用素 $D$ | [▶ 21:43](https://youtu.be/WqvDy0udZ7w?t=1303) | §10.6 |
| 可微分 | [▶ 26:46](https://youtu.be/WqvDy0udZ7w?t=1606) | §10.7 |
| 定理 10-8 | [▶ 40:59](https://youtu.be/WqvDy0udZ7w?t=2459) | 定理 10-8 |
| 例 | [▶ 53:36](https://youtu.be/WqvDy0udZ7w?t=3216) | 例 1、2 |
| 加權平均值定理 | [▶ 1:09:28](https://youtu.be/WqvDy0udZ7w?t=4168) | 定理 10-10 |
| Taylor | [▶ 1:19:31](https://youtu.be/WqvDy0udZ7w?t=4771) | §10.8 A |

---

## 1. 螞蟻的路徑為什麼不是捷徑

[▶ 00:30](https://youtu.be/WqvDy0udZ7w?t=30)

【口頭】上次的路徑不是捷徑，很多同學很有感覺、來反應。小蟲處處覺得自己在走捷徑，整個來講卻不是——就跟人生一樣：很多人處處求 maxima，不懂吃虧的哲學。

**圓柱面的例子** [▶ 01:04](https://youtu.be/WqvDy0udZ7w?t=64)：上半圓柱面上，小蟲在 $P$，處處走最陡的方向會先爬到頂線上的 $Q$。把頂線附近稍微削低一點、讓它仍是 smooth 曲面（有一個緩坡上來），小蟲到了 $Q$ 附近會再順著梯度沿頂線走。但把圓柱面攤平，$P$ 到終點的直線才是真正的捷徑。小蟲沒有 global view，時時刻刻最佳化，整個來講不一定最佳。 [▶ 03:51](https://youtu.be/WqvDy0udZ7w?t=231)

【Q&A】[▶ 05:06](https://youtu.be/WqvDy0udZ7w?t=306) 學生問終點 $Q$ 是不是應該在 $P$ 的正上方、要怎麼攤平。老師：削的時候只削一點點，不要削到那條線；或者把 $Q_2$ 附近拉高一點點，讓它是平滑的，小蟲沿梯度慢慢走，這條路一定比攤平後的直線長。 [▶ 06:14](https://youtu.be/WqvDy0udZ7w?t=374)

【口頭】[▶ 08:08](https://youtu.be/WqvDy0udZ7w?t=488) 汲汲營營的人生，終究不一定占到便宜——「千算萬算，不如天一劃」。很多同學對數學很有 feeling，這最重要。Abel 16 歲以前平平凡凡，Holmboe 給他拍手就拍出他的激情。$\mathbb R^4$ 立方體 16 個頂點的網路問題，有想法要告訴我，沒有 1000 元但有小禮物。 [▶ 09:42](https://youtu.be/WqvDy0udZ7w?t=582)

> ⚠️ 逐字稿缺字：[▶ 10:54](https://youtu.be/WqvDy0udZ7w?t=654) 「連接是六個頂點」→ $\mathbb R^4$ 立方體有 **16** 個頂點（講義寫 16）。

---

## 2. $f_{xy}\ne f_{yx}$ 的典型例子

[▶ 11:53](https://youtu.be/WqvDy0udZ7w?t=713)

上次：$f_x,f_y,f_{xy}$ 連續 ⇒ $f_{yx}=f_{xy}$。今天舉兩者不相等的例子：
$$
f(x,y)=\begin{cases}\dfrac{xy(x^2-y^2)}{x^2+y^2},&(x,y)\ne(0,0)\\0,&(x,y)=(0,0)\end{cases}
$$

**連續** [▶ 13:23](https://youtu.be/WqvDy0udZ7w?t=803)：分母 $x^2+y^2=r^2$ 處處不為 0（原點以外）；分子四次、分母二次，「看起來四次會吃掉二次，但也不一定」。用極座標 $x=r\cos\theta$，$y=r\sin\theta$：
$$
f=r^2\cos\theta\sin\theta\cos2\theta=\frac{r^2}4\sin4\theta,\qquad|f|\le\frac{r^2}4\to0=f(0,0).
$$

【口頭】[▶ 16:19](https://youtu.be/WqvDy0udZ7w?t=979) 很多同學先在別的地方求導、再令 $x=0$ 代進去——不能這樣做，除非偏導數連續才能 pass limit。規規矩矩按定義做，很快。

**計算** [▶ 16:49](https://youtu.be/WqvDy0udZ7w?t=1009)：

1. $f_x(0,0)=\lim_{x\to0}\frac{f(x,0)-f(0,0)}x=0$；同理 $f_y(0,0)=0$。
2. $f_x(0,y)=\lim_{x\to0}\frac{f(x,y)-f(0,y)}x=\lim_{x\to0}\frac{y(x^2-y^2)}{x^2+y^2}=-y$。 [▶ 18:40](https://youtu.be/WqvDy0udZ7w?t=1120)
3. $f_{xy}(0,0)=\lim_{y\to0}\frac{f_x(0,y)-f_x(0,0)}y=\lim\frac{-y}y=-1$。 [▶ 19:14](https://youtu.be/WqvDy0udZ7w?t=1154)
4. $f(x,y)=-f(y,x)$（$x,y$ 對調差一個負號）⇒ $f_{yx}(0,0)=1$。 [▶ 19:58](https://youtu.be/WqvDy0udZ7w?t=1198)

所以 $f_{xy}(0,0)=-1\ne1=f_{yx}(0,0)$；表示 $f_x,f_y,f_{xy}$ 不可能在原點都連續。 [▶ 21:10](https://youtu.be/WqvDy0udZ7w?t=1270)

---

## 3. 高階偏導數與作用素 $D$

[▶ 21:43](https://youtu.be/WqvDy0udZ7w?t=1303)

$f$ 夠好時（$C^n$），偏導順序可以調動：二階有 $f_{xx}$，$f_{xy}=f_{yx}$，$f_{yy}$；三階 $f_{xxy}=f_{xyx}=f_{yxx}$ 等等，按 $x$、$y$ 各出現幾次分群。 [▶ 22:47](https://youtu.be/WqvDy0udZ7w?t=1367)

引進作用素 $D=\frac\partial{\partial x}+\frac\partial{\partial y}$： [▶ 24:31](https://youtu.be/WqvDy0udZ7w?t=1471)
$$
D^2f=\left(\frac\partial{\partial x}+\frac\partial{\partial y}\right)^2f=f_{xx}+2f_{xy}+f_{yy},\qquad D^3f=f_{xxx}+3f_{xxy}+3f_{xyy}+f_{yyy},
$$
係數和二項式定理相應。講 Taylor 展式時再回過頭來用。 [▶ 25:44](https://youtu.be/WqvDy0udZ7w?t=1544)

【講義補充】$f\in C^n$ 時 $D^nf=\sum_{i=0}^n\binom ni\left(\frac\partial{\partial x}\right)^{n-i}\left(\frac\partial{\partial y}\right)^if$；$n$ 個變數 $D=\sum D_i$，$D^mf=(D_1+\cdots+D_n)^mf$。

---

## 4. 二變數的可微分

[▶ 26:46](https://youtu.be/WqvDy0udZ7w?t=1606)

**一維複習** [▶ 27:17](https://youtu.be/WqvDy0udZ7w?t=1637)：$f(x+\Delta x)=f(x)+f'(x)\Delta x+\varepsilon\Delta x$，$\varepsilon\to0$——稱 $f$ 在 $x$ 可微分。一維可導 ⇔ 可微分。 [▶ 29:09](https://youtu.be/WqvDy0udZ7w?t=1749)

【口頭】[▶ 30:21](https://youtu.be/WqvDy0udZ7w?t=1821) 到二維這兩個觀念就分道揚鑣了：二維談的是方向導數，而方向導數全部存在、相等，函數都可能不連續——方向導數和函數的連續性、平滑性沒有關係。

圖示 [▶ 31:02](https://youtu.be/WqvDy0udZ7w?t=1862)：$\Delta f$ 是曲線的位差，$df=f'(x)\Delta x$ 是切線上的位差，$\varepsilon\Delta x=\Delta f-df$。可微分就是 $\Delta f$ 很接近 $df$——函數和切線很貼切。

**定義（二變數可微分）** [▶ 33:46](https://youtu.be/WqvDy0udZ7w?t=2026)：$f$ 在 $(x,y)$ 可微分，若
$$
f(x+\Delta x,y+\Delta y)=f(x,y)+f_x(x,y)\Delta x+f_y(x,y)\Delta y+\varepsilon\sqrt{(\Delta x)^2+(\Delta y)^2},\qquad\varepsilon\to0\text{ 當 }\Delta x,\Delta y\to0 .
$$
- $\Delta f=f(x+\Delta x,y+\Delta y)-f(x,y)$：**曲面**的位差；
- $df=f_x\Delta x+f_y\Delta y$：**切平面**上的位差。 [▶ 36:02](https://youtu.be/WqvDy0udZ7w?t=2162)

可微分 ⇔ 函數和切平面很貼切。 [▶ 39:45](https://youtu.be/WqvDy0udZ7w?t=2385)

【講義補充】仙人掌頂點：沿稜看，水平面是唯一選擇；沿溝看，平面和曲面雖接近卻不「貼切」，「好像貌合神離的夫妻」——這種點就不可微分。若存在 $L=a+b\Delta x+c\Delta y$ 使上式成立，則 $a=f$、$b=f_x$、$c=f_y$。

---

## 5. 定理 10-8：偏導數連續 ⇒ 可微分

[▶ 40:59](https://youtu.be/WqvDy0udZ7w?t=2459)

**定理 10-8**：$f_x,f_y$ 在 $(x,y)$ 附近連續 ⇒ $f$ 在 $(x,y)$ 可微分。

**證明** [▶ 42:45](https://youtu.be/WqvDy0udZ7w?t=2565)：

1. 減一項補一項，兩次均值定理：
$$
\begin{aligned}
f(x+\Delta x,y+\Delta y)-f(x,y)&=\left[f(x+\Delta x,y+\Delta y)-f(x,y+\Delta y)\right]+\left[f(x,y+\Delta y)-f(x,y)\right]\\
&=f_x(\xi,y+\Delta y)\Delta x+f_y(x,\eta)\Delta y,
\end{aligned}
$$
   $\xi$ 介於 $x,x+\Delta x$，$\eta$ 介於 $y,y+\Delta y$。 [▶ 44:35](https://youtu.be/WqvDy0udZ7w?t=2675)
2. 強行寫成 $f_x\Delta x+f_y\Delta y+\varepsilon_1\Delta x+\varepsilon_2\Delta y$， [▶ 45:37](https://youtu.be/WqvDy0udZ7w?t=2737)
$$
\varepsilon_1=f_x(\xi,y+\Delta y)-f_x(x,y),\qquad\varepsilon_2=f_y(x,\eta)-f_y(x,y).
$$
3. $\Delta x,\Delta y\to0$ 時 $(\xi,y+\Delta y)\to(x,y)$、$(x,\eta)\to(x,y)$；$f_x,f_y$ 連續 ⇒ $\varepsilon_1,\varepsilon_2\to0$。 [▶ 47:34](https://youtu.be/WqvDy0udZ7w?t=2854)
4. 令 $\varepsilon=\frac{\varepsilon_1\Delta x+\varepsilon_2\Delta y}{\sqrt{(\Delta x)^2+(\Delta y)^2}}$。Cauchy 不等式（$\left(\frac{\Delta x}{\sqrt\cdot}\right)^2+\left(\frac{\Delta y}{\sqrt\cdot}\right)^2=1$）： [▶ 50:25](https://youtu.be/WqvDy0udZ7w?t=3025)
$$
|\varepsilon|\le\sqrt{\varepsilon_1^2+\varepsilon_2^2}\le\sqrt2\max(|\varepsilon_1|,|\varepsilon_2|)\to0 .\qquad\square
$$

【口頭】[▶ 49:54](https://youtu.be/WqvDy0udZ7w?t=2994) 很多書用 $\varepsilon_1\Delta x+\varepsilon_2\Delta y$（$\varepsilon_1,\varepsilon_2\to0$）定義可微分，這和上面的定義等價。

【口頭】[▶ 52:13](https://youtu.be/WqvDy0udZ7w?t=3133) 方向導數存在和平滑性沒有關係，甚至可以不連續。偏導數連續 ⇒ 切平面存在，函數和切平面就有一維導數那種關係——各個方向都很貼切。

【講義補充】定理 10-8 只是充分條件：$f(x,y)=x^2\sin\frac1x$（$x\ne0$）、$0$（$x=0$）在原點可微分，但 $f_x$ 在原點不連續。$n$ 變數：$f(\mathbf x+\mathbf h)=f(\mathbf x)+\nabla f(\mathbf x)\cdot\mathbf h+\varepsilon|\mathbf h|$；定理 10-9：一階偏導數連續 ⇒ 可微分。

---

## 6. 例：可微分與不可微分

[▶ 53:36](https://youtu.be/WqvDy0udZ7w?t=3216)

【口頭】剛才的例子 $f_{xy}\ne f_{yx}$，表示二階偏導數不漂亮；但可微分只跟**一階**有關（切平面），跟二階無關。可以用定理 10-8 檢查一階偏導數是否連續，但連續才能下結論，不連續也不能說什麼——直接從定義下手才是正道。 [▶ 54:08](https://youtu.be/WqvDy0udZ7w?t=3248)

**例 1** [▶ 58:04](https://youtu.be/WqvDy0udZ7w?t=3484)：$f=\frac{xy(x^2-y^2)}{x^2+y^2}$ 在原點可微分嗎？$f(0,0)=f_x(0,0)=f_y(0,0)=0$，要問
$$
\varepsilon=\frac{xy(x^2-y^2)}{(x^2+y^2)^{3/2}}\to0\ ?
$$
極座標：分母 $r^3$、分子 $r^4$，「四次方吃定了三次方」⇒ $\varepsilon=r\cos\theta\sin\theta(\cos^2\theta-\sin^2\theta)$，$|\varepsilon|\le r\to0$ ⇒ **可微分**。 [▶ 1:00:02](https://youtu.be/WqvDy0udZ7w?t=3602)

**例 2** [▶ 1:01:39](https://youtu.be/WqvDy0udZ7w?t=3699)：改成 $f=\frac{xy(x+y)}{x^2+y^2}$（分子三次）。連續（三次對二次）；$f_x(0,0)=f_y(0,0)=0$。 [▶ 1:04:23](https://youtu.be/WqvDy0udZ7w?t=3863)
$$
\varepsilon=\frac{xy(x+y)}{(x^2+y^2)^{3/2}}=\cos\theta\sin\theta(\cos\theta+\sin\theta).
$$
$r$ 消掉了，沿不同方向 $\theta$ 進來得到不同的定值，不趨近 0 ⇒ **不可微分**。 [▶ 1:06:01](https://youtu.be/WqvDy0udZ7w?t=3961)

【講義補充】直覺：沿 $x$ 軸、$y$ 軸 $f\equiv0$，切線水平；若可微分，切平面必是水平面。但沿 $y=x$，$f=x$，斜率 1，不貼切了。

【口頭】[▶ 1:07:56](https://youtu.be/WqvDy0udZ7w?t=4076) 高中講的「可微分」其實都是可導；單變數兩者等價，所以通常不分。多變數的可微分是曲面和切平面很貼切——$\Delta f$ 和 $df$ 的差相對於 $\sqrt{\Delta x^2+\Delta y^2}$ 趨近 0；和方向導數沒有關係；一階偏導數連續就可微分，要記住。

【口頭】[▶ 55:40](https://youtu.be/WqvDy0udZ7w?t=3340) 習題量很多，只剩禮拜四中午可以討論；寒假作業比較有問題、寫法要嚴謹的，寫在講義上。Komatsu 估計很多同學問，提示裡的不等式方向倒過來了，已更正。

---

## 7. 加權平均值定理

[▶ 1:09:28](https://youtu.be/WqvDy0udZ7w?t=4168)

【口頭】你們在微積分都學過 Taylor 展式，為什麼可以這樣展開？用到加權平均值定理。

**積分型均值定理** [▶ 1:10:31](https://youtu.be/WqvDy0udZ7w?t=4231)：$f$ 在 $[a,b]$ 連續 ⇒ $\frac1{b-a}\int_a^bf(x)dx=f(c)$。

**定理 10-10（加權平均值定理）** [▶ 1:12:01](https://youtu.be/WqvDy0udZ7w?t=4321)：$f$ 在 $[a,b]$ 連續，$g\ge0$ 在 $[a,b]$ Riemann 可積 ⇒ $\exists c\in(a,b)$，
$$
\int_a^bf(x)g(x)\,dx=f(c)\int_a^bg(x)\,dx .
$$

**證明** [▶ 1:13:22](https://youtu.be/WqvDy0udZ7w?t=4402)：

1. 令 $\alpha(x)=\frac{g(x)}{\int_a^bg}$，$\int_a^b\alpha=1$（權）。要證 $\int_a^bf\alpha=f(c)$：$\alpha$ 對 $f$ 的加權平均等於某點的函數值。
2. $f$ 連續 ⇒ 取最大值 $M$、最小值 $m$。$\alpha\ge0$ ⇒ [▶ 1:16:49](https://youtu.be/WqvDy0udZ7w?t=4609)
$$
m=m\int\alpha\le\int f\alpha\le M\int\alpha=M .
$$
3. 中間值定理 ⇒ $\exists c$，$f(c)=\int f\alpha$。 $\square$ [▶ 1:17:52](https://youtu.be/WqvDy0udZ7w?t=4672)

【口頭】[▶ 1:18:58](https://youtu.be/WqvDy0udZ7w?t=4738) $g\ge0$ 用在第 2 步：如果 $g$ 有負的，把最大值放進去不等式就變了。

【講義補充】$\int g=0$ 時定理顯然成立。

---

## 8. Taylor 展式的證明

[▶ 1:19:31](https://youtu.be/WqvDy0udZ7w?t=4771)

**Taylor 展式** [▶ 1:22:43](https://youtu.be/WqvDy0udZ7w?t=4963)：
$$
f(b)=f(a)+f'(a)(b-a)+\frac{f''(a)}{2!}(b-a)^2+\cdots+\frac{f^{(n-1)}(a)}{(n-1)!}(b-a)^{n-1}+R_n,\qquad R_n=\frac{f^{(n)}(c)}{n!}(b-a)^n .
$$
$n=1$ 就是均值定理 $f(b)=f(a)+f'(c)(b-a)$。 [▶ 1:20:01](https://youtu.be/WqvDy0udZ7w?t=4801)

【口頭】[▶ 1:24:02](https://youtu.be/WqvDy0udZ7w?t=5042) 根據我對你們的判斷，大概都還給老師了。Taylor 展式很重要，不厭其煩，看它為什麼成立。

**二階展開**（$f\in C^2$）[▶ 1:24:35](https://youtu.be/WqvDy0udZ7w?t=5075)：

1. 微積分基本定理：$f(b)-f(a)=\int_a^bf'(x)dx$。
2. 直接分部積分 $=f'(x)x\big|_a^b-\int x\,df'$，會跑出不想要的 $f'(b)$。 [▶ 1:25:36](https://youtu.be/WqvDy0udZ7w?t=5136) 要讓 $b$ 代進去等於 0：把 $dx$ 寫成 $-d(b-x)$。 [▶ 1:26:49](https://youtu.be/WqvDy0udZ7w?t=5209)
3. 分部積分： [▶ 1:27:26](https://youtu.be/WqvDy0udZ7w?t=5246)
$$
f(b)-f(a)=-\int_a^bf'(x)\,d(b-x)=-f'(x)(b-x)\Big|_a^b+\int_a^b(b-x)f''(x)\,dx=f'(a)(b-a)+R_2 .
$$
4. $R_2=\int_a^b(b-x)f''(x)dx$；$g(x)=b-x\ge0$，加權平均值定理： [▶ 1:28:35](https://youtu.be/WqvDy0udZ7w?t=5315)
$$
R_2=f''(c)\int_a^b(b-x)\,dx=\frac{f''(c)}2(b-a)^2 .
$$

【Q&A】[▶ 1:30:12](https://youtu.be/WqvDy0udZ7w?t=5412) 學生問積分上下限要不要變。老師：我沒有令 $u=b-x$，$x$ 沒有變；如果令 $u$，上下限才會變。

**三階展開**（$f\in C^3$）[▶ 1:33:14](https://youtu.be/WqvDy0udZ7w?t=5594)：
$$
R_2=\int_a^b(b-x)f''(x)dx=-\frac12\int_a^bf''(x)\,d(b-x)^2=\frac{f''(a)}2(b-a)^2+\frac12\int_a^b(b-x)^2f'''(x)\,dx .
$$
$R_3=\frac12\int_a^b(b-x)^2f'''(x)dx$，$g=(b-x)^2\ge0$ ⇒ $R_3=\frac{f'''(c)}{2}\cdot\frac{(b-a)^3}3=\frac{f'''(c)}{3!}(b-a)^3$。一直做到 $n$ 階。 [▶ 1:36:17](https://youtu.be/WqvDy0udZ7w?t=5777)

【口頭】[▶ 1:36:50](https://youtu.be/WqvDy0udZ7w?t=5810) 記住：**Taylor 展式 = 微積分基本定理 + 分部積分 + 加權平均值定理**，在那邊一直輾轉做。會忘掉是因為讀的時候深度不夠、彼此之間沒有聯繫。Taylor 展式就是微積分基本定理的另一種表現。

> ⚠️ 逐字稿缺字：[▶ 1:35:12](https://youtu.be/WqvDy0udZ7w?t=5712) 老師板書三階時漏了平方，學生指出（「這方式怪怪的」），老師：「平方，對。」

---

## 9. 一頁速查表

- **$f_{xy}\ne f_{yx}$**：$\frac{xy(x^2-y^2)}{x^2+y^2}$，$f_x(0,y)=-y$ ⇒ $f_{xy}(0,0)=-1$；$f(x,y)=-f(y,x)$ ⇒ $f_{yx}(0,0)=1$。
- **作用素**：$D^n f=\left(\partial_x+\partial_y\right)^nf$，二項式係數。
- **可微分**：$f(x+\Delta x,y+\Delta y)=f+f_x\Delta x+f_y\Delta y+\varepsilon\sqrt{\Delta x^2+\Delta y^2}$，$\varepsilon\to0$；曲面與切平面貼切。和方向導數無關。
- **定理 10-8**：$f_x,f_y$ 連續 ⇒ 可微分。關鍵：減一項補一項、兩次均值定理，$\varepsilon_1,\varepsilon_2\to0$，Cauchy 不等式 $|\varepsilon|\le\sqrt{\varepsilon_1^2+\varepsilon_2^2}$。只是充分條件。
- **檢驗可微分**：$\varepsilon=\frac{f-f_x x-f_y y}{r}$ 用極座標；分子四次可微，分子三次得 $\cos\theta\sin\theta(\cos\theta+\sin\theta)$ 不可微。
- **加權平均值定理**：$g\ge0$ ⇒ $\int fg=f(c)\int g$（最大最小 + 中間值定理）。
- **Taylor**：$f(b)-f(a)=-\int f'\,d(b-x)$，分部積分；$R_{n}=\frac1{(n-1)!}\int_a^b(b-x)^{n-1}f^{(n)}dx=\frac{f^{(n)}(c)}{n!}(b-a)^n$。

---

## 10. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 多變數 Taylor 展式、極值的二階判別 | 第 41 集 |
| Lagrange 乘子法 | 第 42 集 |
| Riemann 積分的嚴格理論 | 第 43 集起 |

---

## 附：本集一句話總結

> **$\frac{xy(x^2-y^2)}{x^2+y^2}$ 在原點 $f_{xy}=-1\ne1=f_{yx}$，卻仍可微分——因為可微分只看曲面和切平面貼不貼切（一階），偏導數連續就保證可微；分子換成三次就不可微了。最後，Taylor 展式不過是微積分基本定理反覆分部積分，再用加權平均值定理收拾剩餘項。**

---

## ⚠️ 待確認清單

1. 上課日期：逐字稿和講義都沒寫。

---

*筆記依據陳金次教授「高等微積分」單元 40 錄影逐字稿（whisper large-v3-turbo，1:38:06）與講義 `38_講義_再談導數(1).pdf` 整理。*
