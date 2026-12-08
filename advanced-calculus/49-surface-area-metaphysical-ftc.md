---
course: 高等微積分（臺大數學系，101 學年度）
episode: 49
lecture: 單元 49
date: 待補
video: https://youtu.be/f4ZzO6JjCIc
notes: 講義 `43_講義_再談積分－ Riemann 積分與 Darboux 積分(1).pdf`（第十一章）工具 3 再說明、§11.11 曲面面積（Schwarz 反例、沿切平面逼近、面元）；`49_講義_曲面面積、形上觀微積分基本定理(1).pdf`（第十二章）§12.1 引言、§12.2 曲線曲率（函數型）、定理 12-1 的敘述 pp. 1–5
---

# 第 49 集 · 單元 49：曲面面積與形上觀微積分基本定理 [▶ 影片](https://youtu.be/f4ZzO6JjCIc)

← 上一集：[48](48-change-of-variables-area-preserving.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[50](50-gauss-curvature-mean-curvature.md) →

> **課程**：高等微積分（Advanced Calculus），臺大數學系，NTU OCW 101 學年度 — 第 49 集
> **講者**：陳金次教授
> **來源**：YouTube 錄影逐字稿（1:50:43，whisper large-v3-turbo）＋ 講義 `43_…(1).pdf` §11.11、`49_講義_曲面面積、形上觀微積分基本定理(1).pdf` pp. 1–5
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【講義補充】` 講義有、課堂沒講
> - `⚠️ 逐字稿缺字` 字幕聽錯；寫出原字幕和修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：「uniform」聽成「UNIOM」，「$\xi$」聽成「可惜／Kc」，「保積寫像」聽成「寶基血醬／寶基血像」，「Jacobian」聽成「Giacobin」，「習題」聽成「集體／CT」，「Fubini」聽成「伏秘尼／Fumini／ファミリー」，「Lebesgue」聽成「the back／Lebecq／Debeck／The Bay／Rabelle」，「measure」聽成「major／mature」，「improper integral」聽成「improper indigo」，「有理點」聽成「有利點／游理點」，「Riemann 積分」聽成「例文季婚／Liemen gifun／離婚結婚」，「曲面面積」聽成「區域面積」，「三角形」聽成「長方形／長王型／彈簧形」，「弧長」聽成「浮腸／戶藏／鬍腸／乎長」，「面元」聽成「面緣」，「線元」聽成「線圓」，「形上觀微積分基本定理」聽成「行政官維基雲基本定理／形象觀維俊基本定語／形象光維基因基本定理」，「Bourbaki」聽成「無把器」，「曲率」聽成「驅律」，「斜率」聽成「斜律」，「arctan」聽成「Octane」，「Green 定理」聽成「善渡定理」。逐字稿中「字幕 李宗盛…」「感谢观看」是字幕雜訊，略去。以下一律用正確的字。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. uniform 可微：更正上次的證明](#1-uniform-可微更正上次的證明)
- [2. 保積寫像的 open problem 與習題](#2-保積寫像的-open-problem-與習題)
- [3. Lebesgue 積分的 Fubini 定理（引述）](#3-lebesgue-積分的-fubini-定理引述)
- [4. 【口頭】賭局、做人與師生](#4-口頭賭局做人與師生)
- [5. 曲面面積：為什麼不能用內接三角形](#5-曲面面積為什麼不能用內接三角形)
- [6. 面元：沿切平面逼近](#6-面元沿切平面逼近)
- [7. 形上觀微積分基本定理](#7-形上觀微積分基本定理)
- [8. 曲率與定理 12-1](#8-曲率與定理-12-1)
- [9. 一頁速查表](#9-一頁速查表)
- [10. 與後續集數的連結](#10-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 講義 |
|---|---|---|
| uniform 可微更正 | [▶ 00:00](https://youtu.be/f4ZzO6JjCIc?t=0) | 工具 3 |
| 保積寫像 open problem | [▶ 09:41](https://youtu.be/f4ZzO6JjCIc?t=581) | — |
| Lebesgue Fubini | [▶ 17:05](https://youtu.be/f4ZzO6JjCIc?t=1025) | 定理 11-12 |
| 【口頭】 | [▶ 38:01](https://youtu.be/f4ZzO6JjCIc?t=2281) | — |
| 曲面面積 | [▶ 52:51](https://youtu.be/f4ZzO6JjCIc?t=3171) | §11.11 |
| 形上觀 FTC | [▶ 1:34:58](https://youtu.be/f4ZzO6JjCIc?t=5698) | §12.1 |
| 曲率 | [▶ 1:40:44](https://youtu.be/f4ZzO6JjCIc?t=6044) | §12.2 |

---

## 1. uniform 可微：更正上次的證明

[▶ 00:00](https://youtu.be/f4ZzO6JjCIc?t=0)

【口頭】上次處理中間過程稍微不謹慎，再講一次。

$f\in C^1$、$K$ compact，$f(x+\Delta x)=f(x)+f'(x)\Delta x+E\,\Delta x$，要證 $E\to0$ uniform。

1. 對 $\Delta x$、$\Delta x_1$ 各寫一次，相減： [▶ 02:43](https://youtu.be/f4ZzO6JjCIc?t=163)
$$
f(x+\Delta x)-f(x+\Delta x_1)=f'(x)(\Delta x-\Delta x_1)+\left[E\Delta x-E_1\Delta x_1\right].
$$
2. 左邊 $=f'(\xi)(\Delta x-\Delta x_1)$，$\xi$ 介於 $x+\Delta x$、$x+\Delta x_1$。 [▶ 04:03](https://youtu.be/f4ZzO6JjCIc?t=243)
3. $f'$ 在 compact 集上均勻連續：$|\xi-x|<\delta$ ⇒ $|f'(\xi)-f'(x)|<\varepsilon$。 [▶ 05:09](https://youtu.be/f4ZzO6JjCIc?t=309) 所以
$$
\left|E\Delta x-E_1\Delta x_1\right|<\varepsilon|\Delta x-\Delta x_1| .
$$
4. 令 $\Delta x_1\to0$：$|E\Delta x|\le\varepsilon|\Delta x|$，即 $|E|\le\varepsilon$，$\delta$ 與 $x$ 無關。 [▶ 07:53](https://youtu.be/f4ZzO6JjCIc?t=473)

【口頭】[▶ 08:23](https://youtu.be/f4ZzO6JjCIc?t=503) 上次把 $f'(\xi)$、$f'(x)$ 分別用上界 $M$ 估計，這樣 $\varepsilon$ 就看不出來；要兩個相減，相減很小，$\varepsilon$ 才出來。

---

## 2. 保積寫像的 open problem 與習題

[▶ 09:41](https://youtu.be/f4ZzO6JjCIc?t=581)

上次把圓盤保積地映到正方形，做了三種（第一種有點迷失、轉一下就不迷失、或用極座標）——保積寫像很多。

**Open problem**（老師想了好幾年）[▶ 10:15](https://youtu.be/f4ZzO6JjCIc?t=615)：就像班上開同樂會把桌椅排成圓形，結束後要回復原狀，怎麼搬最省力？在保積條件 $|J_T|=1$（$T:D\to\Omega$）下，
$$
\text{minimize}\quad\int_D|T(\mathbf x)-\mathbf x|^2\,d\mathbf x
$$
（絕對值不好算，通常用平方——最小平方差）。【口頭】也許你們中間將來出現很了不起的數學家，誰解決這個問題，老師一定鼓掌叫好。 [▶ 13:45](https://youtu.be/f4ZzO6JjCIc?t=825)

以下**不是逐字稿內容**，只是背景說明：這類「保測度、使搬運成本最小」的問題，在數學上屬於最佳傳輸（optimal transport）的範疇。逐字稿裡老師稱它是 open problem，這裡照錄，不判斷其現況。

**習題** [▶ 14:41](https://youtu.be/f4ZzO6JjCIc?t=881)：

1. 仿照二維，找一個把單位球映到方體的保積寫像；
2. 把上半單位球面映到平面上的方塊（保面積）。

> ⚠️ 待確認：[▶ 16:35](https://youtu.be/f4ZzO6JjCIc?t=995) 字幕「CT14 裡面的兩個問題」，是哪一份習題（習題十一？）的第幾題，逐字稿聽不清楚。

---

## 3. Lebesgue 積分的 Fubini 定理（引述）

[▶ 17:05](https://youtu.be/f4ZzO6JjCIc?t=1025)

Riemann 積分的 Fubini：要假設 $\int f\,dx$、$\int f\,dy$ 這些都存在，不然積分沒意思。而且 Riemann 積分要求函數有界、領域有界。 [▶ 18:24](https://youtu.be/f4ZzO6JjCIc?t=1104)

【口頭】[▶ 18:55](https://youtu.be/f4ZzO6JjCIc?t=1135) Lebesgue 積分對 range 做分割，Riemann 對 domain 做分割，觀點不同，處理的函數就不同。Lebesgue 允許領域、函數無界，只看 measure；很多課本談 Riemann 積分的 improper integral，用 Lebesgue 的眼光看都不需要談。所以高維的瑕積分不詳細談，直接引 Lebesgue 版的 Fubini——把 Lebesgue 積分當作 Riemann 積分的推廣：領域有界、$f$ 有界時兩者相同。 [▶ 22:22](https://youtu.be/f4ZzO6JjCIc?t=1342)

**Lebesgue 積分的 Fubini 定理** [▶ 24:18](https://youtu.be/f4ZzO6JjCIc?t=1458)：$A,B\subset\mathbb R$（可以是 $[0,\infty)$、$(-\infty,\infty)$、$[0,1]$ 等任意組合），$f$ 在 $A\times B$ 上 Lebesgue 可積 ⇒ $\int_Af(x,y)\,dx$ 幾乎處處存在，
$$
I=\iint_{A\times B}f=\int_B\!\int_Af\,dx\,dy=\int_A\!\int_Bf\,dy\,dx .
$$
這就涵蓋了「瑕積分的 Fubini」。 [▶ 27:27](https://youtu.be/f4ZzO6JjCIc?t=1647)

【口頭】[▶ 28:36](https://youtu.be/f4ZzO6JjCIc?t=1716) 談 $\mathbb R^n$ 上的瑕積分，談來談去「也跳不出如來佛的掌心」，何必花時間。

**$f$ 可積 ⇔ $|f|$ 可積（Lebesgue）** [▶ 29:06](https://youtu.be/f4ZzO6JjCIc?t=1746)：$f=f^+-f^-$。

- $f$ 可積 ⇒ $f^\pm$ 可積 ⇒ $|f|=f^++f^-$ 可積；
- $|f|$ 可積 ⇒ $f^\pm\le|f|$，積分有限 ⇒ $f^\pm$ 可積 ⇒ $f$ 可積。 [▶ 31:07](https://youtu.be/f4ZzO6JjCIc?t=1867)

【口頭】[▶ 32:58](https://youtu.be/f4ZzO6JjCIc?t=1978) 這在 Riemann 積分裡是不可思議的事。例：在 $[0,1]^2$ 上，有理點取 $1$、其他取 $-1$。每個小方塊 sup 都是 $1$、inf 都是 $-1$，upper sum 永遠 $1$、lower sum 永遠 $-1$，Riemann 不可積；但 $|f|\equiv1$ 可積。Lebesgue 看 range：取到 $1$ 的是有理點，measure 0；取到 $-1$ 的 measure 1，所以可積，積分值 $-1$。 [▶ 36:28](https://youtu.be/f4ZzO6JjCIc?t=2188)

> ⚠️ 逐字稿缺字：[▶ 36:28](https://youtu.be/f4ZzO6JjCIc?t=2188) 字幕「它的積分值是 1」。依例子的定義（無理點取 $-1$、measure 1），積分值應為 $-1$；$|f|$ 的積分才是 1。

---

## 4. 【口頭】賭局、做人與師生

[▶ 38:01](https://youtu.be/f4ZzO6JjCIc?t=2281)

【口頭】老師用「針扎到有理點得錢、扎到無理點付錢」的賭局說明：得錢的機率是 0，獎金再大期望值都是虧損，並提醒有賭性無妨，但要有很強的智慧、不要沉迷，舉了親戚一夜賭光家產等例子。接著談做事要問本質：當老師為了傳道授業解惑，當醫生為了救人，不要被直銷牽著走；人生要包容、讓一步、懂得感恩。老師也對比了小學時被老師體罰的經驗，以及在美國求學時房東教授與指導教授溫暖待人的經驗，說自己今天站在這裡是用祝福的心跟同學講話。 [▶ 52:51](https://youtu.be/f4ZzO6JjCIc?t=3171)

---

## 5. 曲面面積：為什麼不能用內接三角形

[▶ 53:24](https://youtu.be/f4ZzO6JjCIc?t=3204)

【口頭】曲面面積相當複雜，Darboux 研究曲面積分寫了很厚一本書。這裡只談 smooth 的曲面：函數型 $z=f(x,y)$、參數型 $(x(u,v),y(u,v),z(u,v))$，$C^1$。 [▶ 54:31](https://youtu.be/f4ZzO6JjCIc?t=3271)

**曲線的定義回顧** [▶ 55:40](https://youtu.be/f4ZzO6JjCIc?t=3340)：曲線切得很細，折線長 $L_n\to|\gamma|$。能不能仿照：在曲面上取點、相鄰三點定一三角形、三角形面積和取 sup？**不行。**

**反例：圓柱面** [▶ 58:15](https://youtu.be/f4ZzO6JjCIc?t=3495)：半徑 1、高 1，面積 $2\pi$。

1. 圓周 $n$ 等分、高 $m$ 等分；第 1、3、5… 環的分點對齊，第 2、4、6… 環對齊，奇偶環互相對稱錯開。 [▶ 59:17](https://youtu.be/f4ZzO6JjCIc?t=3557)
2. 相鄰三點定一三角形，全部全等，面積記 $\Delta$；每環 $2n$ 個，共 $m$ 環：$S_{m,n}=2mn\Delta$。 [▶ 1:01:26](https://youtu.be/f4ZzO6JjCIc?t=3686)
3. $\Delta=\frac12\overline{CD}\cdot\overline{AB}$。圓心角 $\theta=\frac\pi n$：$\overline{AB}=2\sin\frac\pi n$，$\overline{DE}=1-\cos\frac\pi n$，$\overline{CD}=\sqrt{\frac1{m^2}+\left(1-\cos\frac\pi n\right)^2}$。 [▶ 1:05:56](https://youtu.be/f4ZzO6JjCIc?t=3956)
4. $$S_{m,n}=mn\sin\frac\pi n\sqrt{\frac1{m^2}+\left(1-\cos\frac\pi n\right)^2}=n\sin\frac\pi n\sqrt{1+\left[m\left(1-\cos\frac\pi n\right)\right]^2}.$$ [▶ 1:10:40](https://youtu.be/f4ZzO6JjCIc?t=4240)
5. $n\sin\frac\pi n\to\pi$，$n^2(1-\cos\frac\pi n)\to\frac{\pi^2}2$（$\frac{\sin x}x\to1$、$\frac{1-\cos x}{x^2}\to\frac12$）。取 $m=n^3$：$m(1-\cos\frac\pi n)\sim\frac{\pi^2}2n\to\infty$ ⇒ $S_{m,n}\to\infty$。 [▶ 1:12:29](https://youtu.be/f4ZzO6JjCIc?t=4349)

> ⚠️ 待確認：老師口頭把這個例子歸給「Cosin／科學」[▶ 57:31](https://youtu.be/f4ZzO6JjCIc?t=3451)、「Cosche 的例子」[▶ 1:18:06](https://youtu.be/f4ZzO6JjCIc?t=4686)（可能是 Cauchy），講義寫 H. Schwartz（1843–1921，德國數學家）。兩邊不同，照錄。

**為什麼差這麼多** [▶ 1:13:31](https://youtu.be/f4ZzO6JjCIc?t=4411)：

- 曲線：$\overline{A_{i-1}A_i}=\sqrt{1+f'(\xi_i)^2}\,\Delta x_i$，弧元 $ds=\sqrt{1+f'^2}\,dx$ 自然沿**切方向**測量，和曲線很貼切。 [▶ 1:15:18](https://youtu.be/f4ZzO6JjCIc?t=4518)
- 曲面：圓周做 10 等分、高做 1000 等分（或 100 對 $100^3$）時，三角形還沒跟圓接近，就被拉成幾乎垂直於柱面的「手風琴」，沒有沿切平面走。 [▶ 1:19:18](https://youtu.be/f4ZzO6JjCIc?t=4758)

---

## 6. 面元：沿切平面逼近

[▶ 1:20:54](https://youtu.be/f4ZzO6JjCIc?t=4854)

【口頭】所以不去用內接三角形定義，直接用放大率的觀點。

$S=\{\mathbf x(u,v)=(x,y,z)(u,v)\mid(u,v)\in D\}$。

1. 固定 $v$、讓 $u$ 變：得一條曲線，切向量 $\mathbf x_u$；$u$ 增加 $du$，切方向增量 $\mathbf a=\mathbf x_u\,du$。 [▶ 1:22:00](https://youtu.be/f4ZzO6JjCIc?t=4920)
2. 固定 $u$、讓 $v$ 變：$\mathbf b=\mathbf x_v\,dv$。 [▶ 1:23:10](https://youtu.be/f4ZzO6JjCIc?t=4990)
3. $\mathbf a,\mathbf b$ 張出沿切方向的平行四邊形，面積 $|\mathbf a\times\mathbf b|$ ⇒ **面元** [▶ 1:24:12](https://youtu.be/f4ZzO6JjCIc?t=5052)
$$
dS=|\mathbf x_u\times\mathbf x_v|\,du\,dv,\qquad|\mathbf x_u\times\mathbf x_v|=\sqrt{\begin{vmatrix}y_u&y_v\\z_u&z_v\end{vmatrix}^2+\begin{vmatrix}z_u&z_v\\x_u&x_v\end{vmatrix}^2+\begin{vmatrix}x_u&x_v\\y_u&y_v\end{vmatrix}^2}.
$$
4. **曲面面積**：$|S|=\iint_D|\mathbf x_u\times\mathbf x_v|\,du\,dv$。 [▶ 1:27:03](https://youtu.be/f4ZzO6JjCIc?t=5223)

**幾何說明** [▶ 1:27:46](https://youtu.be/f4ZzO6JjCIc?t=5266)：平面上一塊面積 $A$，單位法向量 $\mathbf n=(\cos\alpha,\cos\beta,\cos\gamma)$，$\cos^2\alpha+\cos^2\beta+\cos^2\gamma=1$。投影到三個座標平面：$A_{xy}=A\cos\gamma$、$A_{yz}=A\cos\alpha$、$A_{zx}=A\cos\beta$ ⇒
$$
A=\sqrt{A_{xy}^2+A_{yz}^2+A_{zx}^2} .
$$
公式裡三個 $2\times2$ 行列式，正是切平面上的面元投影到 $yz$、$zx$、$xy$ 平面時「二維到二維」的面元放大率；三個平方和開根號就是 $dS$ 的放大率。 [▶ 1:31:22](https://youtu.be/f4ZzO6JjCIc?t=5482) 例如 $dS\cos\gamma=\left|\frac{\partial(x,y)}{\partial(u,v)}\right|du\,dv$。

> ⚠️ 逐字稿缺字：[▶ 1:30:06](https://youtu.be/f4ZzO6JjCIc?t=5406) 字幕把 $A_{yz}$、$A_{zx}$ 對應的角說成 $\beta$、$\gamma$，有點亂；上面依法向量與座標軸的夾角整理。

---

## 7. 形上觀微積分基本定理

[▶ 1:34:58](https://youtu.be/f4ZzO6JjCIc?t=5698)

【口頭】接下來談的不是邏輯上的證明，而是對數學的觀察與感覺。有的數學家喜歡很 formal 的東西，像法國的 Bourbaki 把數學弄得像機器一樣，老師不喜歡，但也不反對。任何事情感覺一定在邏輯之先：船頭做成尖的才能破浪；對學問有感覺，看事情就有切入點，這比邏輯證明更先、也更重要。 [▶ 1:35:58](https://youtu.be/f4ZzO6JjCIc?t=5758)

【口頭】[▶ 1:37:04](https://youtu.be/f4ZzO6JjCIc?t=5824) 你們學過 Green 定理等等，用微積分基本定理來看，這些都是微積分基本定理；碰到問題時，根據形上觀 FTC 自然知道該有什麼關係。

**模式** [▶ 1:37:50](https://youtu.be/f4ZzO6JjCIc?t=5870)：位移 $S$ 對時間微分得速度 $v=\frac{dS}{dt}$；速度在 $[a,b]$ 上積分要還原成位移。抽象化：
$$
\frac{d(\text{石頭})}{dt}=\text{泥沙}\quad\Rightarrow\quad\int\text{泥沙}\,dt=\text{石頭};\qquad\frac{dQ}{dP}=R\ \Rightarrow\ \int R\,dP=Q .
$$
石頭經過歲月風化成泥沙，泥沙積分還原成石頭——借來形容。 [▶ 1:39:36](https://youtu.be/f4ZzO6JjCIc?t=5976)

【講義補充】密度的例子：$\lim_{V\to P}\frac{M(V)}{V}=\rho(P)$，$\int_V\rho\,dV=M(V)$。

---

## 8. 曲率與定理 12-1

[▶ 1:40:44](https://youtu.be/f4ZzO6JjCIc?t=6044)

**曲率** [▶ 1:41:18](https://youtu.be/f4ZzO6JjCIc?t=6078)：速率是位移除以時間取極限；曲率是彎曲的程度。開車上烏來、陽明山的山路，走一點點距離角度就改變很大，就覺得很彎：
$$
\kappa(P)=\lim_{\Delta s\to0}\frac{\Delta\theta}{\Delta s}=\frac{d\theta}{ds}
$$
（切方向或法方向的角度都可以）。 [▶ 1:41:50](https://youtu.be/f4ZzO6JjCIc?t=6110)

**函數型** $y=f(x)$ [▶ 1:43:34](https://youtu.be/f4ZzO6JjCIc?t=6214)：$\theta=\tan^{-1}f'(x)$，
$$
\frac{d\theta}{dx}=\frac{f''}{1+f'^2},\qquad\frac{ds}{dx}=\sqrt{1+f'^2}\quad\Rightarrow\quad\kappa=\frac{d\theta/dx}{ds/dx}=\frac{f''(x)}{\left(1+f'(x)^2\right)^{3/2}} .
$$
[▶ 1:45:49](https://youtu.be/f4ZzO6JjCIc?t=6349)

**形上觀 FTC 的第一個例子** [▶ 1:46:52](https://youtu.be/f4ZzO6JjCIc?t=6412)：角度對弧長微分得曲率；曲率乘弧元、沿曲線積分要還原成角度的變化：

**定理 12-1**：$\gamma$ 為平面上曲線，從 $A$ 到 $B$，$\theta$ 為切向角，則 [▶ 1:47:57](https://youtu.be/f4ZzO6JjCIc?t=6477)
$$
\int_\gamma\kappa\,ds=\theta(B)-\theta(A).
$$
證明下次再講（不難）。 [▶ 1:50:43](https://youtu.be/f4ZzO6JjCIc?t=6643)

【講義補充】講義用法向量平移到單位圓心、掃出的弧長來定義 $\Delta\theta$；並有參數型曲率公式。

---

## 9. 一頁速查表

- **uniform 可微**：相減 $E\Delta x-E_1\Delta x_1=(f'(\xi)-f'(x))(\Delta x-\Delta x_1)$，$f'$ 均勻連續，令 $\Delta x_1\to0$。
- **Lebesgue Fubini**：$f\in L^1(A\times B)$ ⇒ 累次積分相等（含無界領域、無界函數）；Lebesgue 下 $f$ 可積 ⇔ $|f|$ 可積。
- **Schwarz 反例**：$S_{m,n}=n\sin\frac\pi n\sqrt{1+[m(1-\cos\frac\pi n)]^2}$，$m=n^3$ ⇒ $\to\infty$；三角形沒有沿切平面。
- **面元**：$dS=|\mathbf x_u\times\mathbf x_v|du\,dv$ = 三個投影 Jacobian 的平方和開根號。
- **形上觀 FTC**：$\frac{dQ}{dP}=R$ ⇒ $\int R\,dP=Q$。
- **曲率**：$\kappa=\frac{d\theta}{ds}=\frac{f''}{(1+f'^2)^{3/2}}$；$\int_\gamma\kappa\,ds=\theta(B)-\theta(A)$。

---

## 10. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 定理 12-1 的證明、封閉曲線 $\oint\kappa\,ds=2\pi$ | 第 50 集 |
| 散度定理、Stokes 定理（形上觀 FTC） | 第 50–53 集 |
| 曲面積分 $\iint\mathbf F\cdot\mathbf n\,dS$ | 第 50 集起 |

---

## 附：本集一句話總結

> **Lebesgue 的眼光讓瑕積分與 Fubini 一次解決；曲面面積不能用內接三角形取 sup（圓柱面的反例會趨於無窮），要沿切平面用 $|\mathbf x_u\times\mathbf x_v|$ 當面元。最後提出「形上觀微積分基本定理」：對某量微分得到另一量，積分就還原——曲率對弧長積分還原成切向角的變化。**

---

## ⚠️ 待確認清單

1. [▶ 16:35](https://youtu.be/f4ZzO6JjCIc?t=995) 保積寫像兩道習題的出處題號。
2. 圓柱面反例的歸屬：老師口頭像是「Cauchy」，講義寫 H. Schwartz。
3. 上課日期：逐字稿和講義都沒寫。

---

*筆記依據陳金次教授「高等微積分」單元 49 錄影逐字稿（whisper large-v3-turbo，1:50:43）與講義 `43_…(1).pdf`、`49_講義_曲面面積、形上觀微積分基本定理(1).pdf` 整理。*
