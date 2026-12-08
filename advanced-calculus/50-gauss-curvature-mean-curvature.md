---
course: 高等微積分（臺大數學系，101 學年度）
episode: 50
lecture: 單元 50
date: 待補
video: https://youtu.be/qCVr7thVxfE
notes: 講義 `49_講義_曲面面積、形上觀微積分基本定理(1).pdf`（第十二章）§12.2 曲線曲率（參數型、定理 12-1）、§12.3 曲面曲率（a 高斯曲率、b 均曲率、Theorema Egregium、Liebmann、Hopf、Wente）、§12.4 散度的定義與散度定理的形上觀 pp. 3–12
---

# 第 50 集 · 單元 50：高斯曲率與均曲率 [▶ 影片](https://youtu.be/qCVr7thVxfE)

← 上一集：[49](49-surface-area-metaphysical-ftc.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[51](51-divergence-theorem.md) →

> **課程**：高等微積分（Advanced Calculus），臺大數學系，NTU OCW 101 學年度 — 第 50 集
> **講者**：陳金次教授
> **來源**：YouTube 錄影逐字稿（1:38:16，whisper large-v3-turbo）＋ 講義 `49_講義_曲面面積、形上觀微積分基本定理(1).pdf` pp. 3–12
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【Q&A】` 學生提問與回答
> - `【講義補充】` 講義有、課堂沒講
> - `⚠️ 逐字稿缺字` 字幕聽錯；寫出原字幕和修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：「宮本武藏」聽成「公本武藏」，「曲率」聽成「區率／趨率／距離／舉例／高知群」，「Gauss」聽成「高速／高式／高次／高枝／高資」，「微分幾何」聽成「維文幾何／無音集合／微緣集合」，「扭率」照用，「法向量」聽成「法項／髮向量／滑向量」，「弧長」聽成「浮層／弧常」，「立體角」聽成「立體甲／一滴腳」，「Gauss map」聽成「GaussetMap」，「均曲率」聽成「經濟率／均取率／金舉例」，「Euler formula」聽成「歐越的公式／O1的公式／OE的Formula」，「保距變換」聽成「寶具變換」，「Theorema Egregium」聽成「Siorima of Agrism／Sherimau Egg」，「浮力原理」聽成「狐狸原理」，「內蘊」聽成「內運」，「外爍」聽成「外塑」，「變色龍」聽成「變色濃／變形蟲」，「肥皂水」聽成「灰燒水／灰灶泡沫／回照泡沫」，「Hopf」聽成「Hoff」，「genus」聽成「基納」，「Alexandrov」聽成「Alexandre」，「Wente」聽成「Wendy／Wenty」，「Toledo」聽成「Tolito／Tolido」，「Birkhoff」聽成「Burghob」，「蘇秦」聽成「書琴」，「散度（divergence）」聽成「滲度／divogin」，「淨流量」聽成「靜流量」。逐字稿中「优优独播剧场」是字幕雜訊，略去。以下一律用正確的字。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 感覺在邏輯之先](#1-感覺在邏輯之先)
- [2. 參數型曲率](#2-參數型曲率)
- [3. 高斯曲率](#3-高斯曲率)
- [4. 例：輪胎與旋轉拋物面](#4-例輪胎與旋轉拋物面)
- [5. 圓柱、圓錐與 Theorema Egregium](#5-圓柱圓錐與-theorema-egregium)
- [6. 均曲率](#6-均曲率)
- [7. 最小曲面與常均曲率曲面的故事](#7-最小曲面與常均曲率曲面的故事)
- [8. 散度與散度定理的形上觀](#8-散度與散度定理的形上觀)
- [9. 一頁速查表](#9-一頁速查表)
- [10. 與後續集數的連結](#10-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 講義 |
|---|---|---|
| 感覺在邏輯之先 | [▶ 01:00](https://youtu.be/qCVr7thVxfE?t=60) | §12.1 |
| 參數型曲率 | [▶ 04:42](https://youtu.be/qCVr7thVxfE?t=282) | §12.2 (b) |
| 高斯曲率 | [▶ 08:47](https://youtu.be/qCVr7thVxfE?t=527) | §12.3 (a) |
| 例 | [▶ 22:25](https://youtu.be/qCVr7thVxfE?t=1345) | — |
| Theorema Egregium | [▶ 44:25](https://youtu.be/qCVr7thVxfE?t=2665) | §12.3 |
| 均曲率 | [▶ 51:55](https://youtu.be/qCVr7thVxfE?t=3115) | §12.3 (b) |
| 最小曲面、Hopf | [▶ 1:12:55](https://youtu.be/qCVr7thVxfE?t=4375) | §12.3 |
| 散度 | [▶ 1:30:59](https://youtu.be/qCVr7thVxfE?t=5459) | §12.4 |

---

## 1. 感覺在邏輯之先

[▶ 01:00](https://youtu.be/qCVr7thVxfE?t=60)

【口頭】這一章不是很嚴謹，是對數學的體會與感覺；這種感覺不是邏輯，但在邏輯之先——你怎麼知道要寫這個定理、去證明它？是心裡感覺這件事應該對。人文歷史也是：對歷史很了解的人能感覺時代的大方向。老師舉電影裡宮本武藏走到轉角就感覺到埋伏、先出劍的情節，說明功夫出神入化就有那種感覺；這種能力靠平常思考培養，習題就是在訓練它，同學說很累，表示很用功。 [▶ 02:36](https://youtu.be/qCVr7thVxfE?t=156)

---

## 2. 參數型曲率

[▶ 03:10](https://youtu.be/qCVr7thVxfE?t=190)

複習：$\kappa=\frac{d\theta}{ds}$（切向或法向的角度對弧長微分），$\int_\gamma\kappa\,ds=\theta$ 在 $\gamma$ 上的變量——形上觀 FTC。函數型 $\kappa=\frac{f''}{(1+f'^2)^{3/2}}$。

**參數型** $\gamma:(x(t),y(t))$ [▶ 04:42](https://youtu.be/qCVr7thVxfE?t=282)：切向量 $(x',y')$，$\theta=\tan^{-1}\frac{y'}{x'}$，$s(t)=\int_a^t\sqrt{x'^2+y'^2}\,d\tau$。
$$
\frac{d\theta}{dt}=\frac{x'y''-y'x''}{x'^2+y'^2},\qquad\frac{ds}{dt}=\sqrt{x'^2+y'^2}\quad\Rightarrow\quad\kappa=\frac{x'y''-y'x''}{(x'^2+y'^2)^{3/2}} .
$$
[▶ 07:38](https://youtu.be/qCVr7thVxfE?t=458)

【口頭】空間曲線除了曲率還有扭率（torsion），微分幾何會談，這裡不談。 [▶ 08:10](https://youtu.be/qCVr7thVxfE?t=490)

【講義補充】定理 12-1 的證明：$\int_\gamma\kappa\,ds=\int_\gamma\frac{d\theta}{ds}ds=\int_a^b\theta'(t)\,dt=\theta(b)-\theta(a)$。例 1：$y=x^2$，$0\le x\le1$，$\int\kappa\,ds=\tan^{-1}2$；例 2：Descartes 葉形線第一象限部分，$\int\kappa\,ds=\frac{3\pi}2$。

---

## 3. 高斯曲率

[▶ 08:47](https://youtu.be/qCVr7thVxfE?t=527)

**平面曲線的回顧** [▶ 09:47](https://youtu.be/qCVr7thVxfE?t=587)：在 $P$ 附近取小弧 $\Delta s$，上面有很多單位法向量；把它們平移到單位圓心，在圓周上掃出一段弧，弧長就是角度變量 $\Delta\theta$。$\kappa(P)=\lim_{\Delta s\to P}\frac{\Delta\theta}{\Delta s}$。 [▶ 11:52](https://youtu.be/qCVr7thVxfE?t=712)

**Gauss 把它搬到曲面上** [▶ 12:27](https://youtu.be/qCVr7thVxfE?t=747)：在 $P$ 附近取一小塊 $\Delta S$，上面每點的單位法向量平移到單位球心，在球面上掃出一塊 $\Delta A$（法向量所張的**立體角**）。這個映射叫 **Gauss map**。 [▶ 16:23](https://youtu.be/qCVr7thVxfE?t=983)
$$
K(P)=\lim_{\Delta S\to P}\frac{\Delta A}{\Delta S}\qquad(\text{Gauss 曲率}).
$$
[▶ 18:01](https://youtu.be/qCVr7thVxfE?t=1081)

【Q&A】[▶ 15:02](https://youtu.be/qCVr7thVxfE?t=902) 學生問記號「$\Delta s\to0$」和「$\Delta s\to P$」是否一樣。老師：一樣的東西，寫法不同；趨近 0 是講長度，趨近 $P$ 是講集合縮成 $P$。這裡記號不是很好：$\Delta S$ 同時代表集合和它的面積。 [▶ 15:33](https://youtu.be/qCVr7thVxfE?t=933)

**形上觀** [▶ 19:58](https://youtu.be/qCVr7thVxfE?t=1198)：$K=\frac{dA}{dS}$（立體角對面元微分），所以
$$
\iint_SK\,dS=A(S)=\text{法向量在 }S\text{ 上所張的立體角}.
$$
[▶ 21:25](https://youtu.be/qCVr7thVxfE?t=1285)

**函數型公式**（微分幾何會推導）[▶ 27:06](https://youtu.be/qCVr7thVxfE?t=1626)：$z=f(x,y)$，
$$
K=\frac{f_{xx}f_{yy}-f_{xy}^2}{\left(1+f_x^2+f_y^2\right)^2}.
$$

---

## 4. 例：輪胎與旋轉拋物面

[▶ 22:25](https://youtu.be/qCVr7thVxfE?t=1345)

**輪胎外圈** [▶ 22:55](https://youtu.be/qCVr7thVxfE?t=1375)：半徑 $b$ 的半圓 $\gamma$（距軸 $a$）繞軸旋轉得到輪胎外半圈 $S$。不必算 $K$：$\gamma$ 上的法向量從北極沿經線轉到南極，旋轉一圈就把整個球面蓋住 ⇒
$$
\iint_SK\,dS=4\pi .
$$
[▶ 26:16](https://youtu.be/qCVr7thVxfE?t=1576)

**旋轉拋物面** [▶ 28:08](https://youtu.be/qCVr7thVxfE?t=1688)：$z=1-x^2-y^2$，$x^2+y^2\le1$。

1. **形上觀**：Gauss map 的像是球冠。邊界上（$xz$ 平面看）$z'=-2x$，在 $x=1$ 處 $z'=-2$，切向 $(1,-2)/\sqrt5$，朝上法向 $\mathbf n=(2,0,1)/\sqrt5$。 [▶ 31:55](https://youtu.be/qCVr7thVxfE?t=1915) 所以像是單位球面上 $z\ge\frac1{\sqrt5}$ 的部分。球冠面積 = $2\pi\times$高（習題：兩平行平面截球面的面積只和間距有關）： [▶ 34:04](https://youtu.be/qCVr7thVxfE?t=2044)
$$
\iint_SK\,dS=2\pi\left(1-\frac1{\sqrt5}\right).
$$
2. **用公式驗證** [▶ 36:51](https://youtu.be/qCVr7thVxfE?t=2211)：$z_x=-2x$、$z_y=-2y$、$z_{xx}=z_{yy}=-2$、$z_{xy}=0$ ⇒ $K=\frac4{(1+4x^2+4y^2)^2}$；$dS=\sqrt{1+4x^2+4y^2}\,dx\,dy$。 [▶ 39:48](https://youtu.be/qCVr7thVxfE?t=2388)
$$
\iint_SK\,dS=\int_0^{2\pi}\!\!\int_0^1\frac{4r}{(1+4r^2)^{3/2}}\,dr\,d\theta=2\pi\left[-\frac1{\sqrt{1+4r^2}}\right]_0^1=2\pi\left(1-\frac1{\sqrt5}\right).
$$
   【口頭】[▶ 43:44](https://youtu.be/qCVr7thVxfE?t=2624) 形上觀雖然不是證明，但觀得很正確。

> ⚠️ 逐字稿缺字：[▶ 35:09](https://youtu.be/qCVr7thVxfE?t=2109)–[▶ 35:41](https://youtu.be/qCVr7thVxfE?t=2141) 老師算球冠面積時口誤又更正，字幕有一長串亂碼；[▶ 41:28](https://youtu.be/qCVr7thVxfE?t=2488)–[▶ 43:12](https://youtu.be/qCVr7thVxfE?t=2592) 計算中係數 $2$、$\pi$ 一度算錯，學生提醒「要平方」。上面是整理後的結果。

---

## 5. 圓柱、圓錐與 Theorema Egregium

[▶ 44:25](https://youtu.be/qCVr7thVxfE?t=2665)

**一張紙** [▶ 44:59](https://youtu.be/qCVr7thVxfE?t=2699)：平面的法向量只有一個方向，Gauss map 是一點 ⇒ $K=0$。把紙彎成圓柱：同一條母線上法向量都一樣，Gauss map 是一段大圓弧，面積 0 ⇒ $K=0$。 [▶ 46:09](https://youtu.be/qCVr7thVxfE?t=2769)

**圓錐** [▶ 46:39](https://youtu.be/qCVr7thVxfE?t=2799)：母線 $AB$ 上法向量都一樣，Gauss map 是一點；繞一圈是一個小圓弧 ⇒ 立體角 0 ⇒ $K=0$。

【口頭】[▶ 49:14](https://youtu.be/qCVr7thVxfE?t=2954) 圓柱、圓錐在 Gauss 的眼光下都是 0；不但如此，這張紙你怎麼扭、怎麼凹，Gauss 曲率都是 0。

**Theorema Egregium** [▶ 49:44](https://youtu.be/qCVr7thVxfE?t=2984)：在**保距變換**（任意兩點的測地距離不變）下，Gauss 曲率不變。Gauss 很得意，稱它為 *Theorema Egregium*（意思是「國王的定理」）。【口頭】阿基米德想通浮力原理時從浴缸跳出來大喊 Eureka；Gauss 沒有跑到街上，只是很得意地這樣命名。 [▶ 50:45](https://youtu.be/qCVr7thVxfE?t=3045)

所以 Gauss 曲率不足以描寫曲面的彎曲，需要另一個伴：**均曲率**。 [▶ 51:16](https://youtu.be/qCVr7thVxfE?t=3076)

---

## 6. 均曲率

[▶ 51:55](https://youtu.be/qCVr7thVxfE?t=3115)

**定義** [▶ 52:55](https://youtu.be/qCVr7thVxfE?t=3175)：過 $P$ 的法向量 $\mathbf n$，取一個包含 $\mathbf n$ 的平面 $E$，$E\cap S$ 是一條平面曲線 $\gamma$，可以算曲率。把 $\mathbf n$ 當門軸、$E$ 當一扇門，開到角度 $\theta$（$0\le\theta\le\pi$）就有曲線 $\gamma_\theta$ 和曲率 $\kappa(\theta)$。 [▶ 54:34](https://youtu.be/qCVr7thVxfE?t=3274)
$$
\kappa_1=\max_\theta\kappa(\theta),\qquad\kappa_2=\min_\theta\kappa(\theta),\qquad H(P)=\frac{\kappa_1+\kappa_2}2\ (\text{均曲率}).
$$
[▶ 56:06](https://youtu.be/qCVr7thVxfE?t=3366)

**微分幾何的結果**（大家了解就好）[▶ 57:17](https://youtu.be/qCVr7thVxfE?t=3437)：

1. $K=\kappa_1\kappa_2$。
2. 最彎與最不彎的兩個方向**永遠垂直**：$|\theta_1-\theta_2|=\frac\pi2$。 [▶ 57:49](https://youtu.be/qCVr7thVxfE?t=3469)
3. **Euler formula**：以 $\kappa_1$ 方向為 $\theta=0$， [▶ 59:42](https://youtu.be/qCVr7thVxfE?t=3582)
$$
\kappa(\theta)=\kappa_1\cos^2\theta+\kappa_2\sin^2\theta .
$$
4. 函數型 $z=f(x,y)$（$f\in C^2$）[▶ 1:03:00](https://youtu.be/qCVr7thVxfE?t=3780)：
$$
H=\frac12\cdot\frac{(1+f_y^2)f_{xx}-2f_xf_yf_{xy}+(1+f_x^2)f_{yy}}{(1+f_x^2+f_y^2)^{3/2}} .
$$

所以 $K$、$H$ 知道 ⇒ $\kappa_1,\kappa_2$ 知道 ⇒ 由 Euler formula，任何方向的曲率都知道：**$K$ 與 $H$ 是曲面的兩大要素**。 [▶ 1:01:00](https://youtu.be/qCVr7thVxfE?t=3660)

> ⚠️ 逐字稿缺字：[▶ 58:36](https://youtu.be/qCVr7thVxfE?t=3516) 老師更正記號：$\max$、$\min$ 取的是 $\kappa_\theta$（曲線 $\gamma_\theta$ 的曲率），不是 $\gamma_\theta$。[▶ 1:03:43](https://youtu.be/qCVr7thVxfE?t=3823) 字幕的 $H$ 公式不全，依講義補。

【Q&A】[▶ 1:07:02](https://youtu.be/qCVr7thVxfE?t=4022) 學生問：Gauss 曲率可以是負的嗎？$\Delta A$ 是面積怎麼會負？老師：看 $A$ 怎麼量。凸的曲面 Gauss map 是一塊；馬鞍面的法向量方向對調，對應的面積就冠上負號——像曲線曲率也有正負（順時、逆時）。不詳談。 [▶ 1:08:21](https://youtu.be/qCVr7thVxfE?t=4101)

**內蘊與外爍** [▶ 1:09:22](https://youtu.be/qCVr7thVxfE?t=4162)：保距變換下 $K$ 不變，$H$ 會變。$K$ 是曲面**內蘊**的性質；$H$ 隨擺放的環境而變，是**外爍**的。【講義補充】像變色龍，走到哪裡都是同一隻（$K$），顏色隨環境改變（$H$）。

【口頭】[▶ 1:12:25](https://youtu.be/qCVr7thVxfE?t=4345) 研究幾何大多處理 Gauss 曲率；物理上的曲面問題常常跟均曲率有關。

---

## 7. 最小曲面與常均曲率曲面的故事

[▶ 1:12:55](https://youtu.be/qCVr7thVxfE?t=4375)

**最小曲面** [▶ 1:12:55](https://youtu.be/qCVr7thVxfE?t=4375)：線圈放進肥皂水再拿出來，掛著一張曲面。線圈不太奇怪時它是以線圈為邊界、面積最小的曲面；線圈奇怪時可能有好幾個解，「最小」就沒意思了。數學上改用 **$H\equiv0$** 定義最小曲面。 [▶ 1:14:40](https://youtu.be/qCVr7thVxfE?t=4480) 線圈不太奇怪（例如曲面投影到 $xy$ 平面可寫成函數）時，它確實是面積最小。

**微分幾何的故事** [▶ 1:15:42](https://youtu.be/qCVr7thVxfE?t=4542)：

1. $S$ compact、smooth，$K\equiv1$ ⇒ $S$ 是單位球？是（1899，Liebmann）。 [▶ 1:16:12](https://youtu.be/qCVr7thVxfE?t=4572)
2. 換成 $H\equiv1$，$S$ 是球嗎？這就難了——**Hopf conjecture**。 [▶ 1:17:27](https://youtu.be/qCVr7thVxfE?t=4647)
   - Hopf（1952）：若 $S$ 與球同胚（genus 0，不像輪胎有洞），對。 [▶ 1:18:30](https://youtu.be/qCVr7thVxfE?t=4710)
   - Alexandrov（1956）：若曲面不自我相交，對。【口頭】所以吸管吹出來的泡泡一定是球，吹不出圓柱形的泡泡。 [▶ 1:19:30](https://youtu.be/qCVr7thVxfE?t=4770)
   - 一般情形（允許有洞、允許自我相交）：1985 年 Wente 回答 **No**。 [▶ 1:22:12](https://youtu.be/qCVr7thVxfE?t=4932)

【講義補充】講義寫明：Hopf 於 **1952** 年證明 $S$ 與球同構時定理成立；Alexandrov 於 **1956** 年證明 $S$ 不自相交時成立；Wente 1985 年給出一般情形的反例。

【口頭】[▶ 1:22:55](https://youtu.be/qCVr7thVxfE?t=4975) Wente 解決之前沒人認識他，在 Toledo 這所鄉下學校任教（老師說大概在 Indiana 或 Michigan），是 Birkhoff 的學生。在美國不 publish 就沒有成績，他長年投入這個問題沒有發表。老師 1978 年在 Stanford 讀書時遇過他來訪，系裡安排他和研究生擠在一起，還有人閒言閒語；指導教授說「他們不知道 Wente 的實力」。1985 年他解決了問題，到處受邀演講，但仍是非常 nice、平和、不炫耀的人。 [▶ 1:29:53](https://youtu.be/qCVr7thVxfE?t=5393)

【口頭】[▶ 1:25:35](https://youtu.be/qCVr7thVxfE?t=5135) 老師由此談「人情冷暖、世態炎涼」：小時候被老師踢、蘇秦落魄時嫂嫂不煮飯而顯貴後畢恭畢敬，勸同學不要因人窮困而瞧不起人、不因人富貴而趨附，善待身邊的人；不要追逐金錢，夠用就好，生命要有價值。

---

## 8. 散度與散度定理的形上觀

[▶ 1:30:59](https://youtu.be/qCVr7thVxfE?t=5459)

**淨流量** [▶ 1:31:31](https://youtu.be/qCVr7thVxfE?t=5491)：向量場 $\mathbf V$，$\Omega\subset\mathbb R^3$ 邊界 smooth，$\mathbf n$ 為朝外單位法向量。$\mathbf V\cdot\mathbf n$ 是 $\mathbf V$ 在 $\mathbf n$ 方向的投影，乘上小面元 $dS$ 是從 $dS$ 流出的量；
$$
\iint_{\partial\Omega}\mathbf V\cdot\mathbf n\,dS
$$
是 $\mathbf V$ 從 $\Omega$ 流出的淨流量。 [▶ 1:32:55](https://youtu.be/qCVr7thVxfE?t=5575)

**散度** [▶ 1:34:07](https://youtu.be/qCVr7thVxfE?t=5647)：$P$ 附近取適當領域 $D$，
$$
\operatorname{div}\mathbf V(P)=\lim_{D\to P}\frac{1}{\mathrm{Vol}(D)}\iint_{\partial D}\mathbf V\cdot\mathbf n\,dS
$$
（淨流量除以體積取極限）——**淨流量對體積微分得到散度**。 [▶ 1:35:24](https://youtu.be/qCVr7thVxfE?t=5724)

**形上觀** [▶ 1:35:55](https://youtu.be/qCVr7thVxfE?t=5755)：把體元乘過去、積分要還原成淨流量 ⇒ 這裡應該有一個定理——**散度定理**：
$$
\iiint_\Omega\operatorname{div}\mathbf V\,dV=\iint_{\partial\Omega}\mathbf V\cdot\mathbf n\,dS .
$$
下次用直角座標證明。 [▶ 1:37:41](https://youtu.be/qCVr7thVxfE?t=5861)

---

## 9. 一頁速查表

- **參數型曲率**：$\kappa=\frac{x'y''-y'x''}{(x'^2+y'^2)^{3/2}}$；$\int_\gamma\kappa\,ds=\Delta\theta$。
- **Gauss 曲率**：$K=\lim\frac{\Delta A}{\Delta S}=\frac{dA}{dS}$（Gauss map 立體角對面元微分）⇒ $\iint_SK\,dS$ = Gauss map 的像的面積。函數型 $K=\frac{f_{xx}f_{yy}-f_{xy}^2}{(1+f_x^2+f_y^2)^2}$。
- **例**：輪胎外圈 $4\pi$；$z=1-x^2-y^2$ 為 $2\pi(1-\frac1{\sqrt5})$（球冠面積 $2\pi h$）。
- **Theorema Egregium**：保距變換下 $K$ 不變（平面、圓柱、圓錐都是 0）。
- **均曲率**：$H=\frac{\kappa_1+\kappa_2}2$，$K=\kappa_1\kappa_2$，主方向垂直，Euler：$\kappa(\theta)=\kappa_1\cos^2\theta+\kappa_2\sin^2\theta$。$K$ 內蘊、$H$ 外爍。
- **最小曲面**：$H\equiv0$。$K\equiv1$ ⇒ 球（Liebmann 1899）；$H\equiv1$：genus 0（Hopf）或不自交（Alexandrov）⇒ 球；一般不成立（Wente 1985）。
- **散度**：$\operatorname{div}\mathbf V=\lim\frac{\text{淨流量}}{\text{體積}}$ ⇒ $\iiint\operatorname{div}\mathbf V=\iint\mathbf V\cdot\mathbf n\,dS$。

---

## 10. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 散度定理的證明與應用 | 第 51 集 |
| 旋度、Stokes 定理（形上觀） | 第 52–53 集 |
| 封閉曲線 $\oint\kappa\,ds=2\pi$、Gauss–Bonnet 的想法 | 第 53 集 |

---

## 附：本集一句話總結

> **Gauss 把「法向量掃過的弧長除以弧長」推廣成「法向量掃過的立體角除以面積」，得到 Gauss 曲率，於是 $\iint K\,dS$ 就是 Gauss map 的像的面積；但 $K$ 在保距變換下不變（紙怎麼彎都是 0），需要均曲率 $H$ 作伴。同樣的形上觀：淨流量對體積微分是散度，所以散度的體積分還原成淨流量——散度定理。**

---

## ⚠️ 待確認清單

1. 上課日期：逐字稿和講義都沒寫。

---

*筆記依據陳金次教授「高等微積分」單元 50 錄影逐字稿（whisper large-v3-turbo，1:38:16）與講義 `49_講義_曲面面積、形上觀微積分基本定理(1).pdf` 整理。*
