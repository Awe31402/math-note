---
course: 高等微積分（臺大數學系，101 學年度）
episode: 48
lecture: 單元 48
date: 待補
video: https://youtu.be/w6EOeaHsNnE
notes: 講義 `43_講義_再談積分－ Riemann 積分與 Darboux 積分(1).pdf`（第十一章）§11.10 c 工具 3 的說明、Lemma 11-4 的証明、定理 11-17 的証明；保積寫像的例子（講義未收） pp. 44–49
---

# 第 48 集 · 單元 48：$n$ 維座標變換公式的證明、保積寫像 [▶ 影片](https://youtu.be/w6EOeaHsNnE)

← 上一集：[47](47-green-theorem-jacobian.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[49](49-surface-area-metaphysical-ftc.md) →

> **課程**：高等微積分（Advanced Calculus），臺大數學系，NTU OCW 101 學年度 — 第 48 集
> **講者**：陳金次教授
> **來源**：YouTube 錄影逐字稿（1:47:05，whisper large-v3-turbo）＋ 講義 `43_講義_再談積分－ Riemann 積分與 Darboux 積分(1).pdf` pp. 44–49
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【講義補充】` 講義有、課堂沒講
> - `⚠️ 逐字稿缺字` 字幕聽錯；寫出原字幕和修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：「Lemma」聽成「lame／Lema／lama／layma／例碼／类碼／雷馬」，「compact」聽成「Compat／Compag」，「可微分」聽成「可為分」，「$\varepsilon$」聽成「if從／Ipsom／IPSON／一雙／一種」，「趨近」聽成「曲勁／趨勁」，「Cauchy criterion」聽成「Cossey Criterium／corsi criteria」，「均勻收斂」聽成「均勻收念／均勻收錄」，「Jacobian matrix」聽成「Jacobean matrix／Jakuin matrix」，「determinant」聽成「determine」，「cube」聽成「Q／珠方塊」，「Jordan region」聽成「Jordan Regen」，「Lebesgue」聽成「the back」，「均值定理（積分型）」聽成「mean varicium」，「Cooper」聽成「庫珀／coupon／Coubert」，「translation」聽成「穿什麼／串直到一圈」，「linear transformation」聽成「Linear穿索mation／Linear傳承面」，「sup norm」聽成「subnorm／supnome」，「保積寫像（保面積映射）」聽成「寶基寫項／寶機型／保濟形象」，「Riemann sum」聽成「Rimen Sum」，「弧長公式」聽成「服藏公司」。逐字稿中「请不吝点赞…」「优优独播剧场」「字幕志愿者」是字幕雜訊，略去。以下一律用正確的字。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 工具 3：$C^1$ 在 compact 集上 uniform 可微](#1-工具-3c1-在-compact-集上-uniform-可微)
- [2. Lemma 11-4 複習](#2-lemma-11-4-複習)
- [3. 定理 11-17 的證明](#3-定理-11-17-的證明)
- [4. Lemma 11-4 的證明](#4-lemma-11-4-的證明)
- [5. 【口頭】過年與做人的價值](#5-口頭過年與做人的價值)
- [6. 保積寫像：圓盤變方塊](#6-保積寫像圓盤變方塊)
- [7. 一頁速查表](#7-一頁速查表)
- [8. 與後續集數的連結](#8-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 講義 |
|---|---|---|
| uniform 可微 | [▶ 00:00](https://youtu.be/w6EOeaHsNnE?t=0) | 工具 3 |
| Lemma 11-4 複習 | [▶ 18:26](https://youtu.be/w6EOeaHsNnE?t=1106) | Lemma 11-4 |
| 定理 11-17 證明 | [▶ 24:50](https://youtu.be/w6EOeaHsNnE?t=1490) | 定理的証明 |
| Lemma 11-4 證明 | [▶ 58:51](https://youtu.be/w6EOeaHsNnE?t=3531) | Lemma 11-4 的証明 |
| 【口頭】過年 | [▶ 1:17:20](https://youtu.be/w6EOeaHsNnE?t=4640) | — |
| 保積寫像 | [▶ 1:21:13](https://youtu.be/w6EOeaHsNnE?t=4873) | — |

---

## 1. 工具 3：$C^1$ 在 compact 集上 uniform 可微

[▶ 00:00](https://youtu.be/w6EOeaHsNnE?t=0)

**Claim**：$f\in C^1$，$K$ compact。每個 $x\in K$ 都可微：
$$
f(x+\Delta x)=f(x)+f'(x)\Delta x+\varepsilon\,\Delta x,\qquad\varepsilon\to0\ (\Delta x\to0).
$$
一般不同的點趨近速度不同；但 $f\in C^1$、$K$ compact 時，**$\varepsilon\to0$ 對 $x\in K$ uniform**。 [▶ 01:50](https://youtu.be/w6EOeaHsNnE?t=110)

**先回顧 Cauchy criterion** [▶ 02:53](https://youtu.be/w6EOeaHsNnE?t=173)：

- 逐點：$f_n(x)\to f(x)$ ⇔ $\forall\varepsilon\,\exists N$（$N$ 依賴 $x$），$|f_m(x)-f_n(x)|<\varepsilon$，$m,n>N$。
- 均勻：$f_n\to f$ uniformly on $I$ ⇔ $\forall\varepsilon\,\exists N$（**與 $x$ 無關**），$|f_m(x)-f_n(x)|<\varepsilon$ 對所有 $x\in I$。 [▶ 05:03](https://youtu.be/w6EOeaHsNnE?t=303)

**證明**：令 $g_{\Delta x}(x)=f(x+\Delta x)-f(x)-f'(x)\Delta x$（$\Delta x$ 扮演 $n$ 的角色）。 [▶ 06:38](https://youtu.be/w6EOeaHsNnE?t=398)
$$
g_{\Delta x_1}(x)-g_{\Delta x_2}(x)=\left[f(x+\Delta x_1)-f(x+\Delta x_2)\right]-f'(x)(\Delta x_1-\Delta x_2)=\left[f'(\xi)-f'(x)\right](\Delta x_1-\Delta x_2).
$$
[▶ 07:42](https://youtu.be/w6EOeaHsNnE?t=462)

> ⚠️ 逐字稿缺字：[▶ 09:19](https://youtu.be/w6EOeaHsNnE?t=559)–[▶ 10:23](https://youtu.be/w6EOeaHsNnE?t=623) 老師先用「$f'$ 有界 $\le M$」估計成 $2M|\Delta x_1-\Delta x_2|$，之後 [▶ 57:50](https://youtu.be/w6EOeaHsNnE?t=3470) 說「我剛剛那個寫法是錯的」（同學指出：一除就變成要除 $\Delta x$ 的平方）。下面照講義工具 3 的正確寫法。

**正確寫法（講義）**：$f'$ 在 compact $K$ 上均勻連續 ⇒ $\forall\varepsilon\,\exists\delta$（與 $x$ 無關），$|\Delta x|,|\Delta x_1|<\delta$ 時 $|f'(\xi)-f'(x)|<\frac\varepsilon2$，所以
$$
\left|g_{\Delta x}(x)-g_{\Delta x_1}(x)\right|<\frac\varepsilon2|\Delta x-\Delta x_1| .
$$
令 $\Delta x_1\to0$（$g_{\Delta x_1}\to0$）：$|f(x+\Delta x)-f(x)-f'(x)\Delta x|\le\frac\varepsilon2|\Delta x|<\varepsilon|\Delta x|$，$\delta$ 與 $x$ 無關 ⇒ $|\varepsilon(x,\Delta x)|<\varepsilon$ uniform on $K$。

【口頭】[▶ 11:28](https://youtu.be/w6EOeaHsNnE?t=688) 「你們都很聰明，不要把你們看扁。」重點：小 $\varepsilon$ 跟 $x$ 沒有關係，所以是 uniform。$\Delta x$ 換成 $\Delta x_n$ 就變成 sequence 的版本。

結論寫法 [▶ 16:47](https://youtu.be/w6EOeaHsNnE?t=1007)：$E=f(x+\Delta x)-f(x)-f'(x)\Delta x=o(\Delta x)$ uniform，即 $\forall\varepsilon\,\exists\delta$，$|\Delta x|<\delta$ ⇒ $|E|\le\varepsilon|\Delta x|$。

---

## 2. Lemma 11-4 複習

[▶ 18:26](https://youtu.be/w6EOeaHsNnE?t=1106)

$G$ 開集，$g:G\to\mathbb R^n$ 為 $C^1$、一對一；$A=Dg(\mathbf x_0)$（第 $i$ 列放 $\nabla g_i$ 的 Jacobian matrix），$\det A\ne0$。$\forall\varepsilon\,\exists\delta$：以 $\mathbf x_0$ 為心、邊長 $<2\delta$ 的 cube $K\subset G$ 滿足 [▶ 21:39](https://youtu.be/w6EOeaHsNnE?t=1299)
$$
|\det A|(1-\varepsilon)^n\,\mathrm{Vol}(K)\le\mathrm{Vol}(g(K))\le|\det A|(1+\varepsilon)^n\,\mathrm{Vol}(K).
$$
【口頭】[▶ 23:18](https://youtu.be/w6EOeaHsNnE?t=1398) 若 $g$ 是線性的，$\mathrm{Vol}(g(K))$ 就等於 $|\det A|\cdot\mathrm{Vol}(K)$；$g$ 只是 $C^1$ 時，邊長夠小就能擠出 $1\pm\varepsilon$ 把它夾住——這就是 Lemma 的精神。這 Lemma 一出來，變數變換公式就馬上出來了。

---

## 3. 定理 11-17 的證明

[▶ 24:50](https://youtu.be/w6EOeaHsNnE?t=1490)

**定理 11-17**：$g:G\to\mathbb R^n$ 為 $C^1$、一對一、$\det Dg\ne0$；$D\subset G$ compact、Jordan region；$f$ 在 $g(D)$ 上 Riemann 可積 ⇒
$$
\int_{g(D)}f(\mathbf x)\,d\mathbf x=\int_Df(g(\mathbf y))\,|\det Dg(\mathbf y)|\,d\mathbf y .
$$
$\mathbf x=g(\mathbf y)$：原來在 $x$-space 積分，拉到 $y$-space，中間乘上 Jacobian 的絕對值（體元間的放大率）。 [▶ 31:32](https://youtu.be/w6EOeaHsNnE?t=1892)

**Jordan region** [▶ 26:11](https://youtu.be/w6EOeaHsNnE?t=1571)：$\partial D$ 可以用**有限個**小方塊蓋住、總體積 $<\varepsilon$（Lebesgue 是用可數個，這裡是有限個）。【口頭】Riemann 積分：$f\ge0$ 時裡面小方塊的積分取 sup、外面（含邊界）的取 inf，相等才可積；所以邊界要能被體積趨近 0 的小方塊蓋住。

**證明** [▶ 33:21](https://youtu.be/w6EOeaHsNnE?t=2001)：

1. 設 $f\ge0$（一般 $f=f^+-f^-$）。Riemann 積分是對很多方塊積分再取 inf，所以先看 $D=K$ 是一個 cube。
2. 把 $K$ 等分成小 cube $K_1,\dots,K_N$，心在 $\mathbf y_j^*$： [▶ 34:25](https://youtu.be/w6EOeaHsNnE?t=2065)
$$
\int_{g(K)}f\,d\mathbf x=\sum_j\int_{g(K_j)}f\,d\mathbf x=\sum_jf(\mathbf x_j)\,\mathrm{Vol}(g(K_j))=\sum_jf(g(\mathbf y_j))\,\mathrm{Vol}(g(K_j))
$$
   （積分型均值定理，$\mathbf x_j=g(\mathbf y_j)$）。 [▶ 36:04](https://youtu.be/w6EOeaHsNnE?t=2164)
3. 對每個 $K_j$ 用 Lemma。$g\in C^1$、$K$ compact ⇒ 由工具 3，Lemma 的 $\delta$ 與中心無關。 [▶ 40:56](https://youtu.be/w6EOeaHsNnE?t=2456)
$$
(1-\varepsilon)^n\sum_jf(g(\mathbf y_j))|\det Dg(\mathbf y_j^*)|\,\mathrm{Vol}(K_j)\le\int_{g(K)}f\le(1+\varepsilon)^n\sum_jf(g(\mathbf y_j))|\det Dg(\mathbf y_j^*)|\,\mathrm{Vol}(K_j).
$$
   [▶ 49:24](https://youtu.be/w6EOeaHsNnE?t=2964)
4. 兩邊的和取 $\mathbf y_j$ 與 $\mathbf y_j^*$ 兩個不同的點，不是 Riemann sum，但「幾乎是」：上次講過 $\sum\alpha(x_i)\beta(\xi_i)\Delta x_i\to\int\alpha\beta$（弧長公式也用過）。分得很細時兩邊都趨近 $\int_Kf(g(\mathbf y))|\det Dg(\mathbf y)|\,d\mathbf y$。 [▶ 47:52](https://youtu.be/w6EOeaHsNnE?t=2872)
5. $\varepsilon$ 任意 ⇒ 等式成立。 $\square$ [▶ 53:27](https://youtu.be/w6EOeaHsNnE?t=3207)

> ⚠️ 逐字稿缺字：[▶ 43:45](https://youtu.be/w6EOeaHsNnE?t=2625) 老師把 Lemma 裡的心從 $\mathbf x_0$ 改成 $\mathbf y_0$（「因為是 $y$-space 映到 $x$-space」），並向同學致歉。

【口頭】[▶ 37:55](https://youtu.be/w6EOeaHsNnE?t=2275) 二維我們證過了；高維度在高等微積分是浩瀚的工程，有的書用很難的定理去證。老師看了好幾本書，Cooper 的證明簡單、乾淨、俐落；讀了會給它拍手。

【講義補充】講義的證明走「竅門」路線：先對 $f=\chi_{g(K)}$（特徵函數）證，得 $\int\chi_{g(K)}=\int_K|\det Dg|$；再推到 step function、再逼近一般 $f$。另列常見座標：極座標 $r\,dr\,d\theta$、圓柱座標 $r\,dr\,d\theta\,dz$、球座標 $\left|\frac{\partial(x,y,z)}{\partial(r,\theta,\varphi)}\right|=r^2\sin\varphi$。

---

## 4. Lemma 11-4 的證明

[▶ 58:51](https://youtu.be/w6EOeaHsNnE?t=3531)

（照 Cooper 書上的符號，回到 $x$-space。）

1. **平移到原點** [▶ 1:01:28](https://youtu.be/w6EOeaHsNnE?t=3688)：$\tilde g(\mathbf x)=g(\mathbf x+\mathbf x_0)-g(\mathbf x_0)$ ⇒ $\tilde g(0)=0$，$\mathrm{Vol}(g(K))=\mathrm{Vol}(\tilde g(K))$（$K$ 也移到以原點為心）。
2. **在原點正規化（normalization）** [▶ 1:02:34](https://youtu.be/w6EOeaHsNnE?t=3754)：$h(\mathbf x)=A^{-1}\tilde g(\mathbf x)$ ⇒ $Dh(0)=A^{-1}A=I$。
   【口頭】這是它很聰明的地方：很多書直接去估計映過去的區域的體積，會變得很複雜；它先乘上 Jacobian matrix 的反矩陣，Jacobian 變成 identity，問題就變得很簡單。 [▶ 1:03:05](https://youtu.be/w6EOeaHsNnE?t=3785)
3. **線性逼近** [▶ 1:05:47](https://youtu.be/w6EOeaHsNnE?t=3947)：$h\in C^1$、$h(0)=0$、$Dh(0)=I$ ⇒ $h(\mathbf x)=\mathbf x+R(\mathbf x)$，$\|R(\mathbf x)\|\le\varepsilon\|\mathbf x\|$（$\|\mathbf x\|<\delta$）。三角不等式 ⇒ [▶ 1:10:10](https://youtu.be/w6EOeaHsNnE?t=4210)
$$
(1-\varepsilon)\|\mathbf x\|\le\|h(\mathbf x)\|\le(1+\varepsilon)\|\mathbf x\| .
$$
   （用 sup norm，cube 就是 sup norm 的球。）
4. **包含關係** [▶ 1:11:42](https://youtu.be/w6EOeaHsNnE?t=4302)：$K$ 以原點為心、半邊長 $<\delta$ ⇒
$$
(1-\varepsilon)K\subset h(K)\subset(1+\varepsilon)K .
$$
5. **作用 $A$** [▶ 1:12:20](https://youtu.be/w6EOeaHsNnE?t=4340)：$T\mathbf x=A\mathbf x$ 是線性變換，$\tilde g=A\circ h$ ⇒
$$
(1-\varepsilon)T(K)\subset\tilde g(K)\subset(1+\varepsilon)T(K).
$$
6. **取體積** [▶ 1:13:31](https://youtu.be/w6EOeaHsNnE?t=4411)：matrix 作用在 cube 上，體積是 $|\det A|$ 乘 cube 的體積（行／列向量張開的平行多面體）；放大 $(1\pm\varepsilon)$ 倍，$n$ 維體積乘 $(1\pm\varepsilon)^n$。 $\square$

【口頭】[▶ 1:16:16](https://youtu.be/w6EOeaHsNnE?t=4576) 漂亮的地方就是 normalize：normalize 之後函數很好算，用線性函數逼近、得到誤差，作用到 $K$ 上得到包含關係，取體積答案就出來了。「這個工程我們終於結束了。」

> ⚠️ 逐字稿缺字：講義第 3 步寫「$h(0)=I$」，應為 $Dh(0)=I$（逐字稿 [▶ 1:06:21](https://youtu.be/w6EOeaHsNnE?t=3981) 老師也在更正「$Dh(0)$ 是 identity」）。

---

## 5. 【口頭】過年與做人的價值

[▶ 1:17:20](https://youtu.be/w6EOeaHsNnE?t=4640)

【口頭】老師談到現在過年什麼都買得到，回憶小時候在農村自己採野菜、磨米、做年糕、燒煤炭煮飯，以及小學時因家貧冬天赤腳發抖而被老師踢的經驗，說自己不恨那位老師，但從中知道該怎麼當老師、怎麼待人。老師也談到有學生來推銷保健產品，勸同學做事要問價值，賺很多錢不一定幸福，覺得有價值的事好好去做，那種快樂是金錢買不到的。 [▶ 1:30:38](https://youtu.be/w6EOeaHsNnE?t=5438)

---

## 6. 保積寫像：圓盤變方塊

[▶ 1:20:42](https://youtu.be/w6EOeaHsNnE?t=4842)

【口頭】做年糕時搓揉麵糰，任何一塊經過搓揉體積都不變——數學上叫**保積寫像**（area/volume-preserving map）：Jacobian 處處為 1。

**問題** [▶ 1:21:13](https://youtu.be/w6EOeaHsNnE?t=4873)：把單位圓盤保積地變成方塊（面積 $\pi$，邊長 $\sqrt\pi$），寫出映射。

**想法**：把 $u$ 左邊那塊面積 $A(u)$ 打成長方形，鉛直弦等比例拉長。 [▶ 1:31:41](https://youtu.be/w6EOeaHsNnE?t=5501)

1. $A(u)=\int_{-1}^u2\sqrt{1-t^2}\,dt$（$u^2+v^2\le1$ 中 $u$ 左邊的面積）。 [▶ 1:33:54](https://youtu.be/w6EOeaHsNnE?t=5634)
2. 方塊邊長 $\sqrt\pi$：$x\sqrt\pi=A(u)$ ⇒ $x=\frac{A(u)}{\sqrt\pi}$。 [▶ 1:35:33](https://youtu.be/w6EOeaHsNnE?t=5733)
3. 等比例：$\frac{v}{\sqrt{1-u^2}}=\frac{y}{\sqrt\pi/2}$ ⇒ $y=\frac{\sqrt\pi}2\cdot\frac{v}{\sqrt{1-u^2}}$。 [▶ 1:36:33](https://youtu.be/w6EOeaHsNnE?t=5793)
4. Jacobian（$x_v=0$，$y_u$ 不必算）： [▶ 1:38:19](https://youtu.be/w6EOeaHsNnE?t=5899)
$$
\frac{\partial(x,y)}{\partial(u,v)}=x_uy_v=\frac{2\sqrt{1-u^2}}{\sqrt\pi}\cdot\frac{\sqrt\pi}{2\sqrt{1-u^2}}=1 .
$$
   ⇒ 保積寫像。

**美中不足** [▶ 1:39:56](https://youtu.be/w6EOeaHsNnE?t=5996)：$u=\pm1$ 時除以 0，兩端點 $(\pm1,0)$ 被拉成整條邊，沒有一對一地對應——閉區域沒有映到閉區域。

**改進** [▶ 1:41:41](https://youtu.be/w6EOeaHsNnE?t=6101)：不要在 $\pm1$ 拉得太厲害。把圓盤分成 8 個 $45^\circ$ 扇形，每個扇形映到方塊的一個三角形（再旋轉得到其他塊）。用極座標 $(r,\theta)$： [▶ 1:42:57](https://youtu.be/w6EOeaHsNnE?t=6177)
$$
x=ar,\qquad y=\frac{r\theta}a,\qquad\frac{\partial(x,y)}{\partial(r,\theta)}=\begin{vmatrix}a&0\\\theta/a&r/a\end{vmatrix}=r ,
$$
正好是極座標的面元 $r\,dr\,d\theta$ ⇒ 保積。 [▶ 1:45:31](https://youtu.be/w6EOeaHsNnE?t=6331) 請回去自己寫一寫、導一導。

> ⚠️ 待確認：[▶ 1:44:30](https://youtu.be/w6EOeaHsNnE?t=6270) 字幕「A 是等於 2 分之 π 開根號」，可能是 $\sqrt{\pi/2}$ 或 $\frac{\sqrt\pi}2$。以下**不是逐字稿內容**，是依面積推論的：扇形 $0\le\theta\le\frac\pi4$、$0\le r\le1$ 要映到三角形 $\{0\le y\le x\le a\}$（邊長 $\sqrt\pi$ 方塊的八分之一，$a=\frac{\sqrt\pi}2$），$\theta=\frac\pi4$ 時 $y=\frac{r\pi}{4a}$ 要等於 $x=ar$，得 $a^2=\frac\pi4$，即 $a=\frac{\sqrt\pi}2$。

---

## 7. 一頁速查表

- **uniform 可微**：$f\in C^1$、$K$ compact ⇒ $|f(x+\Delta x)-f(x)-f'(x)\Delta x|\le\varepsilon|\Delta x|$，$\delta$ 與 $x$ 無關。關鍵：$g_{\Delta x}-g_{\Delta x_1}=(f'(\xi)-f'(x))(\Delta x-\Delta x_1)$ + $f'$ 均勻連續。
- **Lemma 11-4**：$(1\pm\varepsilon)^n|\det A|\mathrm{Vol}(K)$ 夾住 $\mathrm{Vol}(g(K))$。證：平移 → $h=A^{-1}\tilde g$（$Dh(0)=I$）→ $(1-\varepsilon)K\subset h(K)\subset(1+\varepsilon)K$ → 作用 $A$ → 取體積。
- **定理 11-17**：$\int_{g(D)}f=\int_Df\circ g\,|\det Dg|$。證：切小 cube，$\int_{g(K_j)}f=f(g(\mathbf y_j))\mathrm{Vol}(g(K_j))$，用 Lemma 夾住，兩邊「幾乎是 Riemann sum」。
- **保積寫像**：$x=\frac{A(u)}{\sqrt\pi}$、$y=\frac{\sqrt\pi}2\frac{v}{\sqrt{1-u^2}}$，$J=1$（端點有問題）；扇形版 $x=ar$、$y=\frac{r\theta}a$，$J=r$。

---

## 8. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 曲面面積（§11.11） | 第 49 集 |
| 形上觀的微積分基本定理（Stokes、Divergence） | 第 49–53 集 |
| 反函數定理（$\det Dg\ne0$ 的局部可逆） | 第 62 集起 |

---

## 附：本集一句話總結

> **$C^1$ 在 compact 集上的可微是 uniform 的，所以 Lemma 11-4 的 $\delta$ 與中心無關；Lemma 靠「平移、用 $A^{-1}$ 正規化成 $Dh(0)=I$、線性逼近、取體積」把小 cube 的像夾在 $(1\pm\varepsilon)^n|\det A|$ 倍之間，切細求和就得到 $n$ 維座標變換公式。最後用「搓年糕」介紹 Jacobian 恆為 1 的保積寫像。**

---

## ⚠️ 待確認清單

1. [▶ 1:44:30](https://youtu.be/w6EOeaHsNnE?t=6270) 扇形保積寫像中常數 $a$ 的值（推論為 $\frac{\sqrt\pi}2$）。
2. 上課日期：逐字稿和講義都沒寫。

---

*筆記依據陳金次教授「高等微積分」單元 48 錄影逐字稿（whisper large-v3-turbo，1:47:05）與講義 `43_講義_再談積分－ Riemann 積分與 Darboux 積分(1).pdf` 整理。*
