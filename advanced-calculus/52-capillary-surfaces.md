---
course: 高等微積分（臺大數學系，101 學年度）
episode: 52
lecture: 單元 52
date: 待補
video: https://youtu.be/9Bn-RsWqrZ8
notes: 講義 `49_講義_曲面面積、形上觀微積分基本定理(1).pdf`（第十二章）§12.4 例 4 毛細現象（方程式 (13)–(18)、稜角 a. g = 0 的必要條件 α+γ ≥ π/2、太空中立方體內的液體與等周界問題、b. g ≠ 0 時 u = O(1/r)、Concus–Finn）
---

# 第 52 集 · 單元 52：毛細現象 [▶ 影片](https://youtu.be/9Bn-RsWqrZ8)

← 上一集：[51](51-divergence-theorem.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[53](53-curl-stokes-theorem.md) →

> **課程**：高等微積分（Advanced Calculus），臺大數學系，NTU OCW 101 學年度 — 第 52 集
> **講者**：陳金次教授
> **來源**：YouTube 錄影逐字稿（1:34:27，whisper large-v3-turbo）＋ 講義 `49_講義_曲面面積、形上觀微積分基本定理(1).pdf` §12.4 例 4
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【Q&A】` 學生提問與回答
> - `【講義補充】` 講義有、課堂沒講
> - `⚠️ 逐字稿缺字` 字幕聽錯；寫出原字幕和修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：「毛細現象」聽成「毛戲／毛細線這樣」，「附著力」聽成「互着力／負軸率／負著力」，「地心引力」聽成「地心領域／地心靈力」，「位能」聽成「胃能／慰能」，「Euler–Lagrange 方程」聽成「OIL放成4／德族教放成4」，「Lagrange multiplier」聽成「Lagrange Multipliant」，「均曲率」聽成「長青曲率／均取率／均取氯」，「常均曲率曲面」聽成「Constant Minkovic-Service／Consumine Curve Service」，「mean curvature」聽成「minkoviciu」，「稜角」聽成「零角／靈角／領角／菱角」，「柱壁」聽成「鑄幣／駐臂／鑄筆」，「水銀」聽成「液態的害」，「鏤空」聽成「樓空／攏空」，「等周界不等式」聽成「等周界不等四／等舟界不等次」，「燈籠」照用、「四角燈」聽成「倒阿丁」，「錫紙」聽成「錫子」（照錄，可能是濾紙），「Concus and Finn」聽成「Conquest跟Finn」，「無解」聽成「五解」，「無窮遠」聽成「五重圓」。逐字稿中「音樂流行證」「感谢观看」「请不吝点赞…」「中文字幕志愿者 李宗盛」是字幕雜訊，略去。以下一律用正確的字。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 毛細面的方程式](#1-毛細面的方程式)
- [2. 方程式的解讀：均曲率與接觸角](#2-方程式的解讀均曲率與接觸角)
- [3. 稜角、g = 0：必要條件 α + γ ≥ π/2](#3-稜角g--0必要條件-α--γ--π2)
- [4. 太空中的立方體杯子與等周界問題](#4-太空中的立方體杯子與等周界問題)
- [5. 稜角、g ≠ 0：液面跑到無窮大](#5-稜角g--0液面跑到無窮大)
- [6. u 的行為是 O(1/r)](#6-u-的行為是-o1r)
- [7. 一頁速查表](#7-一頁速查表)
- [8. 與後續集數的連結](#8-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 講義 |
|---|---|---|
| 毛細面方程式 | [▶ 00:00](https://youtu.be/9Bn-RsWqrZ8?t=0) | 例 4 (13)(14) |
| 解讀、g = 0 | [▶ 23:13](https://youtu.be/9Bn-RsWqrZ8?t=1393) | Remark 1–4 |
| 稜角 g = 0 | [▶ 31:48](https://youtu.be/9Bn-RsWqrZ8?t=1908) | a. |
| 太空杯子、等周界 | [▶ 45:40](https://youtu.be/9Bn-RsWqrZ8?t=2740) | a. |
| 稜角 g ≠ 0 | [▶ 1:11:11](https://youtu.be/9Bn-RsWqrZ8?t=4271) | b. |
| $O(1/r)$ | [▶ 1:21:38](https://youtu.be/9Bn-RsWqrZ8?t=4898) | b. |

---

## 1. 毛細面的方程式

[▶ 00:00](https://youtu.be/9Bn-RsWqrZ8?t=0)

鉛直柱狀管 $U$，水平截面 $\Omega$，插進液體。附著力、表面張力、地心引力交互作用，液面在管內形成曲面 $S:z=u(x,y)$，叫**毛細面**（capillary surface）。

**法向量** [▶ 02:18](https://youtu.be/9Bn-RsWqrZ8?t=138)：$S$ 是 $F(x,y,z)=z-u(x,y)$ 的 0 等位面，$\nabla F=(-u_x,-u_y,1)\perp S$，朝上單位法向量
$$
\mathbf N=\frac{(-u_x,-u_y,1)}{\sqrt{1+u_x^2+u_y^2}} .
$$
令
$$
Tu=\frac{\nabla u}{\sqrt{1+|\nabla u|^2}}=\frac{(u_x,u_y)}{\sqrt{1+u_x^2+u_y^2}},
$$
就是朝下法向量 $-\mathbf N$ 的前兩個分量。 [▶ 04:20](https://youtu.be/9Bn-RsWqrZ8?t=260)

**三種力的位能** [▶ 05:34](https://youtu.be/9Bn-RsWqrZ8?t=334)：

1. 表面張力：與曲面面積成正比，$\sigma\iint_\Omega\sqrt{1+u_x^2+u_y^2}\,dx\,dy$（$\sigma$ 常數）。
2. 附著力：與液體和柱壁的接觸面積成正比，$-\beta\oint_{\partial\Omega}u\,ds$（$\beta$ 常數）。 [▶ 06:36](https://youtu.be/9Bn-RsWqrZ8?t=396)
3. 重力：拉上來那一塊液體的體積 × 密度 × $g$，$\rho g\iint_\Omega\frac{u^2}2\,dx\,dy$。 [▶ 08:36](https://youtu.be/9Bn-RsWqrZ8?t=516)

能量 $E(u)$ = 三者之和，在**體積限制** $\iint_\Omega u\,dx\,dy=$ 常數下取最小（像 Lagrange 的限制條件）。 [▶ 09:59](https://youtu.be/9Bn-RsWqrZ8?t=599) 用變分法（細節跳過）得 Euler–Lagrange 方程： [▶ 11:44](https://youtu.be/9Bn-RsWqrZ8?t=704)
$$
\operatorname{div}Tu=\kappa u+H\ \ \text{在 }\Omega\text{ 內},\qquad Tu\cdot\nu=\cos\gamma\ \ \text{在 }\partial\Omega\text{ 上},
$$
其中 $\kappa=\frac{\rho g}\sigma$；$H$ 是體積限制引入的常數（相當於 Lagrange multiplier）；$\nu$ 是 $\partial\Omega$ 上（柱壁）朝外單位法向量。 [▶ 13:15](https://youtu.be/9Bn-RsWqrZ8?t=795)

> ⚠️ 逐字稿缺字：[▶ 24:54](https://youtu.be/9Bn-RsWqrZ8?t=1494) 老師更正：前面寫的「三個力」應是「三個力所引起的**位能**」。上面已照更正寫。重力項與附著力項的確切寫法（係數、正負號）字幕不清楚，上面是依「與面積／接觸面積／體積成正比」整理的形式。

> ⚠️ 待確認：重力位能項逐字稿聽成「$\rho g\iint u\,dx\,dy$」（「這一塊液體的總體積乘上密度乘上 $g$」），但這樣變分出來不會有 $\kappa u$ 項；要得到 $\kappa u$ 應該是 $\rho g\iint\frac{u^2}2$（重心高度 $u/2$）。上面寫 $u^2/2$ 是**推論**，講義沒有寫出能量式。

---

## 2. 方程式的解讀：均曲率與接觸角

[▶ 14:52](https://youtu.be/9Bn-RsWqrZ8?t=892)

**接觸角** [▶ 15:52](https://youtu.be/9Bn-RsWqrZ8?t=952)：$\nu=(\nu_1,\nu_2,0)$ 水平，所以 $-\mathbf N\cdot\nu=Tu\cdot\nu$ = 曲面法向與柱壁法向夾角的 cos，也就是液面與柱壁的**接觸角** $\gamma$ 的 cos。$\beta=\cos\gamma$。

> ⚠️ 逐字稿缺字：[▶ 19:01](https://youtu.be/9Bn-RsWqrZ8?t=1141) 老師先說角是 $\beta$，更正為：附著力常數 $\beta$ 就是 $\cos\gamma$，$\gamma$ 才是接觸角。[▶ 1:11:41](https://youtu.be/9Bn-RsWqrZ8?t=4301) 又更正圖：夾角應看 $-\mathbf N$ 與 $\nu$。

【口頭】[▶ 19:36](https://youtu.be/9Bn-RsWqrZ8?t=1176) 只考慮 $\beta<1$；$\beta>1$ 時附著力太強，液體沿柱壁跑到無窮大，構不成曲面。（老師舉例時說到水銀，⚠️ 見待確認。）

**散度** [▶ 20:40](https://youtu.be/9Bn-RsWqrZ8?t=1240)：回去自己算，
$$
\operatorname{div}Tu=\frac{(1+u_y^2)u_{xx}-2u_xu_yu_{xy}+(1+u_x^2)u_{yy}}{(1+u_x^2+u_y^2)^{3/2}}=2H(x,y),
$$
$H(x,y)$ 是 $S$ 的均曲率。 [▶ 22:33](https://youtu.be/9Bn-RsWqrZ8?t=1353)

**解讀** [▶ 23:13](https://youtu.be/9Bn-RsWqrZ8?t=1393)：三力平衡後，曲面的均曲率和高度成正比再加一個常數（體積限制引起），邊界上和柱壁的接觸角是常數。

**$g\ne0$：去掉體積限制** [▶ 26:08](https://youtu.be/9Bn-RsWqrZ8?t=1568)：令 $v=u+\frac H\kappa$，常數微分後消失，$Tv=Tu$：
$$
\operatorname{div}Tv=\kappa v,\qquad Tv\cdot\nu=\cos\gamma .
$$
這是沒有體積限制的毛細面——把管插進超大容器，讓液體自由上升。（需要 $\kappa\ne0$，即 $g\ne0$。） [▶ 28:04](https://youtu.be/9Bn-RsWqrZ8?t=1684)

**$g=0$（無重力）** [▶ 30:09](https://youtu.be/9Bn-RsWqrZ8?t=1809)：
$$
\operatorname{div}Tu=H\ \text{（常數）},\qquad Tu\cdot\nu=\cos\gamma .
$$
$S$ 是**常均曲率曲面**，與柱壁接觸角為常數 $\gamma$。

【講義補充】兩邊在 $\Omega$ 上積分、用散度定理：$H|\Omega|=\cos\gamma\,|\partial\Omega|$，所以 $H=\frac{|\partial\Omega|}{|\Omega|}\cos\gamma$。

---

## 3. 稜角、g = 0：必要條件 α + γ ≥ π/2

[▶ 31:48](https://youtu.be/9Bn-RsWqrZ8?t=1908)

$O\in\partial\Omega$，$\partial\Omega$ 在 $O$ 附近由兩線段構成，夾角 $2\alpha$（**稜角**）。以分角線為 $x$ 軸，上面取一點、作垂線交兩邊於 $A,B$，令 $\Delta=\triangle OAB$，$a=\overline{OA}$。 [▶ 34:27](https://youtu.be/9Bn-RsWqrZ8?t=2067)

【口頭】[▶ 35:33](https://youtu.be/9Bn-RsWqrZ8?t=2133)–[▶ 36:45](https://youtu.be/9Bn-RsWqrZ8?t=2205) 老師把「稜角」寫錯字，學生提醒後更正（老師開玩笑「讓你肚子餓」）。稜角就是兩條直線交成尖尖的角。

1. $\operatorname{div}Tu=H$ 在 $\Delta$ 上積分，用散度定理： [▶ 37:48](https://youtu.be/9Bn-RsWqrZ8?t=2268)
$$
H|\Delta|=\oint_{\partial\Delta}Tu\cdot\nu\,ds=\int_{OA}+\int_{OB}+\int_{BA}=2a\cos\gamma+\int_{BA}Tu\cdot\nu\,ds .
$$
2. $|Tu|=\frac{|\nabla u|}{\sqrt{1+|\nabla u|^2}}<1$ ⇒ $\int_{BA}\ge-\overline{AB}=-2a\sin\alpha$： [▶ 39:58](https://youtu.be/9Bn-RsWqrZ8?t=2398)
$$
H|\Delta|\ge2a(\cos\gamma-\sin\alpha).
$$
3. $|\Delta|$ 是 $a$ 的二次（$\frac12a^2\sin2\alpha$），右邊是一次。除以 $2a$、令 $a\to0$：$\frac{|\Delta|}{2a}H\to0$。 [▶ 41:43](https://youtu.be/9Bn-RsWqrZ8?t=2503)
4. 所以 $\cos\gamma-\sin\alpha\le0$，即 $\sin\alpha\ge\sin\left(\frac\pi2-\gamma\right)$： [▶ 43:15](https://youtu.be/9Bn-RsWqrZ8?t=2595)
$$
\alpha+\gamma\ge\frac\pi2\qquad(\text{稜角上存在毛細面的必要條件}).
$$

> ⚠️ 逐字稿缺字：[▶ 42:45](https://youtu.be/9Bn-RsWqrZ8?t=2565) 字幕「$\Delta=2a^2\sin2\alpha$」；$\triangle OAB$ 兩邊長 $a$、夾角 $2\alpha$，面積應為 $\frac12a^2\sin2\alpha$。不影響「二次 vs 一次」的論證。

**水與玻璃** [▶ 44:33](https://youtu.be/9Bn-RsWqrZ8?t=2673)：接觸角 $\gamma=0$；稜角 $2\alpha<\pi$ ⇒ $\alpha<\frac\pi2$ ⇒ $\alpha+\gamma<\frac\pi2$。所以水與玻璃的毛細面不能定義在稜角上。

---

## 4. 太空中的立方體杯子與等周界問題

[▶ 45:40](https://youtu.be/9Bn-RsWqrZ8?t=2740)

截面是正方形的玻璃杯裝水，坐太空船到太空（$g=0$）。$2\alpha=\frac\pi2$ ⇒ $\alpha=\frac\pi4$，$\gamma=0$，$\alpha+\gamma<\frac\pi2$ ⇒ 液面不存在。液面會沿角往上跑。液體有限，所以用立方體蓋子蓋起來；太空中沒有上下左右之分。 [▶ 48:23](https://youtu.be/9Bn-RsWqrZ8?t=2903)

【口頭】[▶ 51:35](https://youtu.be/9Bn-RsWqrZ8?t=3095) 圍棋說「金角銀邊草肚皮」：角最容易圍地，其次是邊，中間最難。液體很聰明，先佔角、再沿邊跑，四面八方去佔。

設單位立方體，水量 $W$，內切空氣球體積 $V=\frac43\pi\left(\frac12\right)^3$。 [▶ 53:08](https://youtu.be/9Bn-RsWqrZ8?t=3188)

- $W\ge1-V$：水夠多，包住一個空心的球（球面是常均曲率曲面，就是解）；等號時剛好相切。 [▶ 54:24](https://youtu.be/9Bn-RsWqrZ8?t=3264)
- $W<1-V$：包不住球，在和六個面接觸的地方必須**鏤空**。 [▶ 56:03](https://youtu.be/9Bn-RsWqrZ8?t=3363)

【口頭】[▶ 58:06](https://youtu.be/9Bn-RsWqrZ8?t=3486) 這個空怎麼鏤？老師做了半天沒做出來，這是 **open problem**。

**等周界不等式** [▶ 58:48](https://youtu.be/9Bn-RsWqrZ8?t=3528)：平面上周長 $L$ 圍面積 $A$，
$$
L^2\ge4\pi A,
$$
等號成立是圓。（$2\pi r=L$ ⇒ 圓面積 $A_0=\pi r^2=\frac{L^2}{4\pi}\ge A$。） [▶ 1:00:24](https://youtu.be/9Bn-RsWqrZ8?t=3624)

**方塊內的等周界問題（平面，已知）** [▶ 1:01:24](https://youtu.be/9Bn-RsWqrZ8?t=3684)：給周長，在單位方塊內圍最大面積。設 $L_0$ 是內切圓周長。

- $L<L_0$：圍圓。
- $L\ge L_0$：繩子太長，必須有一部分貼著邊界走；不貼邊的部分（$C_1,\dots,C_4$）是**全等的圓弧**，且和邊界相切。 [▶ 1:04:19](https://youtu.be/9Bn-RsWqrZ8?t=3859)

**空間** [▶ 1:05:38](https://youtu.be/9Bn-RsWqrZ8?t=3938)：表面積 $S$ 圍出體積 $V$，$S^3\ge36\pi V^2$，等號是球。

> ⚠️ 待確認：[▶ 1:06:45](https://youtu.be/9Bn-RsWqrZ8?t=4005) 老師說「這個常數要 check 一下」；空間等周不等式的常數 $36\pi$ 講義此處未寫出，本筆記沿用口述。

**單位立方體內的等周界問題（空間）** [▶ 1:07:21](https://youtu.be/9Bn-RsWqrZ8?t=4041)：平面上曲率恆為常數的曲線一定是圓的一部分（容易證）；空間中曲面要貼著鏤空、圍出區域，是常均曲率曲面。水與玻璃（$\gamma=0$）在太空立方體裡的解，就是這個問題的解——目前是 **open problem**，牽涉 free boundary 問題。 [▶ 1:09:35](https://youtu.be/9Bn-RsWqrZ8?t=4175)

【口頭】[▶ 1:08:29](https://youtu.be/9Bn-RsWqrZ8?t=4109) 老師回憶小時候元宵節自己用竹子、紙做燈籠，有一種四方形、六面都鏤空的燈籠，貼出來的形狀大概就接近這個常均曲率曲面。人外有人、天外有天，將來誰解出來會留名。

---

## 5. 稜角、g ≠ 0：液面跑到無窮大

[▶ 1:11:11](https://youtu.be/9Bn-RsWqrZ8?t=4271)

方程式 $\operatorname{div}Tu=\kappa u$，$Tu\cdot\nu=\cos\gamma$，設 $\alpha+\gamma<\frac\pi2$（太空中液面不存在；在重力場呢？）。 [▶ 1:13:15](https://youtu.be/9Bn-RsWqrZ8?t=4395)

1. 同樣在 $\Delta_a$ 上積分、散度定理；左邊用均值定理： [▶ 1:14:16](https://youtu.be/9Bn-RsWqrZ8?t=4456)
$$
\kappa\,u(P_a)\,|\Delta_a|=\iint_{\Delta_a}\kappa u=2a\cos\gamma+\int_{BA}Tu\cdot\nu\,ds\ge2a(\cos\gamma-\sin\alpha).
$$
2. $\gamma<\frac\pi2-\alpha$ ⇒ $\cos\gamma>\sin\alpha$，右邊為正。$|\Delta_a|\sim a^2$，所以 [▶ 1:16:32](https://youtu.be/9Bn-RsWqrZ8?t=4592)
$$
u(P_a)\ge\frac{C(\cos\gamma-\sin\alpha)}{\kappa\,a}\to\infty\quad(a\to0).
$$
3. $u$ 在稜角附近**無界**。

【口頭】[▶ 1:18:43](https://youtu.be/9Bn-RsWqrZ8?t=4723) 實驗照片：把水染色，在上方放一張紙，紙變紅，表示水沿稜角跑上去。

【Q&A】[▶ 1:19:45](https://youtu.be/9Bn-RsWqrZ8?t=4785) 學生問：跑到無窮大，水量要無窮嗎？老師：不用，$\frac1r$ 的體積分是有限的（極座標會乘上 $r$ 之類的因子）。

---

## 6. u 的行為是 O(1/r)

[▶ 1:21:38](https://youtu.be/9Bn-RsWqrZ8?t=4898)

猜 $u=O(r^\lambda)$（$u\approx Cr^\lambda$），決定 $\lambda$。$\Omega_\delta$ 是稜角附近、長度 $\delta$ 的三角形，$\Omega_A$ 是稍大的區域；$u\to\infty$，不妨設 $u>0$。 [▶ 1:22:08](https://youtu.be/9Bn-RsWqrZ8?t=4928)

1. 下界（用 $Tu\cdot\nu\ge-1$）：$\iint_{\Omega_\delta}\kappa u\ge2\delta\sec\alpha(\cos\gamma-\sin\alpha)$，代入 $u\approx Cr^\lambda$、極座標多乘 $r$：
$$
\frac1\delta\int_0^\delta r^{\lambda+1}\,dr\ge M_1>0 .
$$
2. 上界（用 $Tu\cdot\nu\le1$）：$\iint\kappa u\le2a(\cos\gamma+\sin\alpha)$ ⇒
$$
\frac1a\int_0^ar^{\lambda+1}\,dr\le M_2 .
$$
3. $\frac1\delta\int_0^\delta r^{\lambda+1}dr=\frac{\delta^{\lambda+1}}{\lambda+2}$ 要上下都有界 ⇒ $\lambda+1=0$，$\lambda=-1$： [▶ 1:32:43](https://youtu.be/9Bn-RsWqrZ8?t=5563)
$$
u=O\!\left(\frac1r\right).
$$

【Q&A】[▶ 1:30:04](https://youtu.be/9Bn-RsWqrZ8?t=5404) 學生指出一個不等號方向錯了（應用 $\Omega_\delta$ 比較小）。老師：謝謝提醒，那邊放 $+1$、不等號是「小於」。 [▶ 1:31:39](https://youtu.be/9Bn-RsWqrZ8?t=5499)

> ⚠️ 逐字稿缺字：[▶ 1:26:15](https://youtu.be/9Bn-RsWqrZ8?t=5175)–[▶ 1:29:32](https://youtu.be/9Bn-RsWqrZ8?t=5372) 字幕在 $r^{\lambda-1}$、$r^{\lambda+1}$、$M_1,M_2$ 哪個是上下界之間有混亂，上面依「上下界都有界 ⇒ 指數為 0」的結論整理。

【口頭】[▶ 1:33:55](https://youtu.be/9Bn-RsWqrZ8?t=5635) 用很基礎的數學就能導出有趣的結果。1970 年代 Concus 和 Finn 的著名發現：稜角附近 $g=0$ 時無解；在重力場中跑到無窮遠，行為是 $\frac1r$。

【講義補充】Concus and Finn（1974）證明：存在常數 $A$，使在 $O$ 的某鄰域內
$$
\left|u-\frac{\lambda\cos\theta-\sqrt{1-\lambda^2\sin^2\theta}}{\kappa r}\right|<A,\qquad-\alpha<\theta<\alpha .
$$
講義還提到：百米巨樹如何把水送上樹尖？光靠 $\alpha+\gamma<\frac\pi2$ 的毛細機制似乎力有未逮，有待生物學家回答。

---

## 7. 一頁速查表

- **毛細面**：$\operatorname{div}\frac{\nabla u}{\sqrt{1+|\nabla u|^2}}=\kappa u+H$，$Tu\cdot\nu=\cos\gamma$，$\kappa=\frac{\rho g}\sigma$。$\operatorname{div}Tu=2H_{\text{均曲率}}$。
- **$g=0$**：常均曲率曲面，$H=\frac{|\partial\Omega|}{|\Omega|}\cos\gamma$。
- **稜角必要條件**：在 $\triangle OAB$ 上積分 + 散度定理 + $|Tu|<1$ ⇒ $H|\Delta|\ge2a(\cos\gamma-\sin\alpha)$，$|\Delta|=O(a^2)$ ⇒ $\alpha+\gamma\ge\frac\pi2$。水與玻璃 $\gamma=0$ ⇒ 太空方杯中液面不存在。
- **$g\ne0$、$\alpha+\gamma<\frac\pi2$**：$\kappa u(P_a)|\Delta_a|\ge2a(\cos\gamma-\sin\alpha)$ ⇒ $u\ge\frac{C}{a}\to\infty$；上下界夾出 $u=O(1/r)$（Concus–Finn）。
- **等周界**：$L^2\ge4\pi A$；方塊內 $L\ge L_0$ 時貼邊＋全等圓弧；立方體內的空間版本是 open problem。

---

## 8. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 散度定理在曲面方程上的應用 | 第 53 集（旋度、Stokes 定理） |
| 變分法、Lagrange multiplier | 第 42 集已介紹的限制極值 |

---

## 附：本集一句話總結

> **毛細面滿足「均曲率 = $\kappa u$ + 常數、邊界接觸角固定」；把方程式在稜角的小三角形上積分、用散度定理和 $|Tu|<1$，就得到存在的必要條件 $\alpha+\gamma\ge\frac\pi2$——不滿足時，無重力下液面不存在（太空方杯的水會佔角、沿邊、鏤空，形狀是 open problem），有重力時液面在稜角附近以 $\frac1r$ 衝向無窮大。**

---

## ⚠️ 待確認清單

1. [▶ 08:36](https://youtu.be/9Bn-RsWqrZ8?t=516) 重力位能項的寫法：逐字稿像是 $\rho g\iint u$，要得到 $\kappa u$ 應為 $\rho g\iint\frac{u^2}2$（推論）。
2. [▶ 19:36](https://youtu.be/9Bn-RsWqrZ8?t=1176) 老師舉「水銀放在玻璃瓶裡不會構成曲面、沿柱壁跑到無窮大」作為 $\beta>1$ 的例子；但講義說水銀與玻璃是液面下降。字幕可能有誤，例子待核對。
3. [▶ 1:06:45](https://youtu.be/9Bn-RsWqrZ8?t=4005) 空間等周不等式常數 $36\pi$，老師自己說要 check。
4. 上課日期：逐字稿和講義都沒寫。

---

*筆記依據陳金次教授「高等微積分」單元 52 錄影逐字稿（whisper large-v3-turbo，1:34:27）與講義 `49_講義_曲面面積、形上觀微積分基本定理(1).pdf` 整理。*
