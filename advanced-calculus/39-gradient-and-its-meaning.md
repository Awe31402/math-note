---
course: 高等微積分（臺大數學系，101 學年度）
episode: 39
lecture: 單元 39
date: 待補
video: https://youtu.be/WV5l7Ni013Q
notes: 講義 `38_講義_再談導數(1).pdf`（第十章）§10.4 C 梯度向量（螞蟻登頂例、Remark）、D 例 1–4、定理 10-5；§10.5 定理 10-6（均值定理）；§10.6 高階偏導數、定理 10-7 pp. 5–14
---

# 第 39 集 · 單元 39：梯度及其意義 [▶ 影片](https://youtu.be/WV5l7Ni013Q)

← 上一集：[38](38-derivatives-revisited-chain-rule.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[40](40-differentiable-functions-taylor.md) →

> **課程**：高等微積分（Advanced Calculus），臺大數學系，NTU OCW 101 學年度 — 第 39 集
> **講者**：陳金次教授
> **來源**：YouTube 錄影逐字稿（1:32:06，whisper large-v3-turbo）＋ 講義 `38_講義_再談導數(1).pdf` pp. 5–14
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【Q&A】` 學生提問與回答
> - `【講義補充】` 講義有、課堂沒講
> - `⚠️ 逐字稿缺字` 字幕聽錯；寫出原字幕和修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：「梯度向量」聽成「體度相那樣」，「chain rule」聽成「遷入／嵌入／千度」，「偏導數」聽成「拼導數／偏倒數／篇老數」，「等高線」照用，「切平面」照用，「切線向量」聽成「切項」，「螞蟻」聽成「馬尹」，「拋物面」聽成「泡麵」，「捷徑（最陡的路）」照用，「均值定理」聽成「均質定理／Mean value 適合」，「極座標」聽成「幾座標」，「$\arctan$」聽成「Octanin／Octane」，「$\theta$」聽成「系塔／C號／細大」，「$\xi,\eta$」聽成「可惜／可C／ED／EDA」，「微分方程」聽成「文方程」，「偏微分方程」聽成「偏圓方程」，「習題」聽成「七題／CD／CT」。以下一律用正確的字。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 方向導數 $=\nabla f\cdot u$：幾何推導](#1-方向導數-nabla-fcdot-u幾何推導)
- [2. 用 chain rule 再證一次](#2-用-chain-rule-再證一次)
- [3. 梯度指向最陡峭的方向](#3-梯度指向最陡峭的方向)
- [4. 梯度垂直等高線](#4-梯度垂直等高線)
- [5. 例：螞蟻登頂](#5-例螞蟻登頂)
- [6. 例：$f_x+f_y=0$ 與極座標下的 $|\nabla f|^2$](#6-例f_xf_y0-與極座標下的-nabla-f2)
- [7. 二維均值定理](#7-二維均值定理)
- [8. 高階偏導數：$f_{xy}=f_{yx}$](#8-高階偏導數f_xyf_yx)
- [9. 一頁速查表](#9-一頁速查表)
- [10. 與後續集數的連結](#10-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 講義 |
|---|---|---|
| $D_uf=\nabla f\cdot u$ | [▶ 00:00](https://youtu.be/WV5l7Ni013Q?t=0) | §10.4 C、例 3 |
| 最陡峭方向 | [▶ 17:13](https://youtu.be/WV5l7Ni013Q?t=1033) | §10.4 C |
| 垂直等高線 | [▶ 22:19](https://youtu.be/WV5l7Ni013Q?t=1339) | 例 4 |
| 螞蟻登頂 | [▶ 32:10](https://youtu.be/WV5l7Ni013Q?t=1930) | §10.4 C 例 |
| $f_x+f_y=0$、極座標 | [▶ 47:55](https://youtu.be/WV5l7Ni013Q?t=2875) | 例 1、2 |
| 二維均值定理 | [▶ 1:03:22](https://youtu.be/WV5l7Ni013Q?t=3802) | 定理 10-6 |
| $f_{xy}=f_{yx}$ | [▶ 1:12:42](https://youtu.be/WV5l7Ni013Q?t=4362) | 定理 10-7 |

---

## 1. 方向導數 $=\nabla f\cdot u$：幾何推導

[▶ 00:00](https://youtu.be/WV5l7Ni013Q?t=0)

複習：過 $\mathbf x_0$ 沿 $u$ 方向畫直線 $l_u$，對應到曲面上一條曲線，過 $P$ 的切線 $L_u$，其斜率就是方向導數 $D_uf(\mathbf x_0)$。 [▶ 00:30](https://youtu.be/WV5l7Ni013Q?t=30)

**設定** [▶ 02:49](https://youtu.be/WV5l7Ni013Q?t=169)：$e_1=(1,0)$，$e_2=(0,1)$，$u=(u_1,u_2)=u_1e_1+u_2e_2$，$|u|=1$。曲面 $S:z=f(x,y)$，$f\in C^1(\Omega)$，$\Omega$ 為開領域。$T$ 是 $S$ 在 $P$ 的切平面。

**切平面上的三個向量** [▶ 04:19](https://youtu.be/WV5l7Ni013Q?t=259)：$e_{1,T},e_{2,T},u_T\in T$，在 $xy$ 平面上的投影分別是 $e_1,e_2,u$。水平長度是 1，所以第三個分量就是那個方向的切線斜率： [▶ 07:39](https://youtu.be/WV5l7Ni013Q?t=459)
$$
e_{1,T}=(1,0,f_x(\mathbf x_0)),\qquad e_{2,T}=(0,1,f_y(\mathbf x_0)),\qquad u_T=(u_1,u_2,D_uf(\mathbf x_0)).
$$

$u=u_1e_1+u_2e_2$，切平面是線性的 ⇒ $u_T=u_1e_{1,T}+u_2e_{2,T}$，第三分量也要滿足： [▶ 09:17](https://youtu.be/WV5l7Ni013Q?t=557)
$$
D_uf(\mathbf x_0)=u_1f_x(\mathbf x_0)+u_2f_y(\mathbf x_0)=\nabla f(\mathbf x_0)\cdot u,
$$
其中 $\nabla f(\mathbf x_0)=(f_x(\mathbf x_0),f_y(\mathbf x_0))$ 稱為**梯度向量**（gradient）。 [▶ 10:22](https://youtu.be/WV5l7Ni013Q?t=622)

---

## 2. 用 chain rule 再證一次

[▶ 11:52](https://youtu.be/WV5l7Ni013Q?t=712)

【口頭】剛才純粹用幾何觀點；也可以用 chain rule 導，不難。

$l_u:\mathbf x=\mathbf x_0+t\mathbf u$，$|u|=1$ 所以 $t$ 是距離。令 $g(t)=f(x_0+tu_1,y_0+tu_2)$（$f$ 限定在 $l_u$ 上的行為），則 $D_uf(\mathbf x_0)=g'(0)$。 [▶ 13:53](https://youtu.be/WV5l7Ni013Q?t=833)

chain rule：$g'(t)=f_x\cdot x'(t)+f_y\cdot y'(t)$，$x'(t)=u_1$，$y'(t)=u_2$ ⇒ [▶ 15:27](https://youtu.be/WV5l7Ni013Q?t=927)
$$
D_uf(\mathbf x_0)=g'(0)=f_x(x_0,y_0)u_1+f_y(x_0,y_0)u_2=\nabla f(\mathbf x_0)\cdot u .
$$
這式子在 $n$ 維也成立。

【講義補充】**定理 10-5**：$f$ 在 $\mathbf x$ 附近一階偏導數連續，$u$ 為單位向量 ⇒ $D_uf(\mathbf x)=\nabla f(\mathbf x)\cdot u$。

---

## 3. 梯度指向最陡峭的方向

[▶ 17:13](https://youtu.be/WV5l7Ni013Q?t=1033)

$$
D_uf(\mathbf x)=\nabla f(\mathbf x)\cdot u=|\nabla f(\mathbf x)|\,|u|\cos\theta=|\nabla f(\mathbf x)|\cos\theta\le|\nabla f(\mathbf x)| .
$$
等號 ⇔ $\theta=0$，即 $u$ 和 $\nabla f$ 同向（$\nabla f\ne0$）。 [▶ 18:26](https://youtu.be/WV5l7Ni013Q?t=1106)

所以任何方向的方向導數都不超過 $|\nabla f|$；沿 $\nabla f$ 方向時 $D_uf$ 達到最大。**$\nabla f(\mathbf x)$ 恆指向方向導數最大的方向**，也就是曲面 $S$ 最陡峭的方向。 [▶ 19:45](https://youtu.be/WV5l7Ni013Q?t=1185)

---

## 4. 梯度垂直等高線

[▶ 22:19](https://youtu.be/WV5l7Ni013Q?t=1339)

**等高線** [▶ 22:49](https://youtu.be/WV5l7Ni013Q?t=1369)：$f\in C^1(\Omega)$（一階偏導數連續），給定 $k$，
$$
\Gamma_k=\{(x,y)\in\Omega:f(x,y)=k\}
$$
稱為 $f$ 的 $k$ 等高線。

**性質：$\nabla f\perp\Gamma_k$** [▶ 24:55](https://youtu.be/WV5l7Ni013Q?t=1495)，意思是 $\nabla f(P)$ 和 $\Gamma_k$ 在 $P$ 的切線垂直。

證 [▶ 26:48](https://youtu.be/WV5l7Ni013Q?t=1608)：$P\in\Gamma_k$，在 $P$ 附近把 $\Gamma_k$ 用參數表示 $(x(t),y(t))$。$f(x(t),y(t))=k$，兩邊對 $t$ 求導（chain rule）：
$$
f_x x'(t)+f_y y'(t)=0\ \Leftrightarrow\ \nabla f(x(t),y(t))\cdot(x'(t),y'(t))=0 .
$$
$(x',y')$ 是 $\Gamma_k$ 的切向量 ⇒ $\nabla f\perp\Gamma_k$。 $\square$ [▶ 28:52](https://youtu.be/WV5l7Ni013Q?t=1732)

【口頭】[▶ 29:24](https://youtu.be/WV5l7Ni013Q?t=1764) 很多人數學系畢業了，問他 gradient 是什麼，他很有信心：「$\nabla f=(f_x,f_y)$，完了。」沒錯，但這是書呆子讀數學，一輩子讀不開竅。要記住兩點：

1. $\nabla f(P)$ 恆指向 $f$ 在 $P$ 方向導數最大的方向；
2. $\nabla f(P)$ 恆垂直過 $P$ 的等高線。

【講義補充】$\Gamma_k$ 在 $P$ 附近能用 $C^1$ 參數表示，嚴格說要用隱函數定理（第十五章），這裡先接受。兩點都可推廣到 $n$ 變數（等高線換成等溫面、等值集）。

---

## 5. 例：螞蟻登頂

[▶ 32:10](https://youtu.be/WV5l7Ni013Q?t=1930)

【口頭】習題有一題：上半橢球邊界上有一隻螞蟻要登頂，請你指點迷津。那題留給你們，這裡做一個扁的拋物面。

**題目** [▶ 33:12](https://youtu.be/WV5l7Ni013Q?t=1992)：$z=101-x^2-4y^2$，$z\ge0$（「101 大樓」）。邊界上 $(1,5,0)$ 有一隻小蟲要登頂，處處選最陡峭的方向，求路徑。

1. 只要求出路徑在 $xy$ 平面上的投影 $\Gamma:(x(t),y(t))$。 [▶ 36:03](https://youtu.be/WV5l7Ni013Q?t=2163)
2. 處處取梯度方向：$\nabla z=(-2x,-8y)$， [▶ 38:49](https://youtu.be/WV5l7Ni013Q?t=2329)
$$
(x',y')=k(-2x,-8y)\ \Rightarrow\ x'=-2kx,\quad y'=-8ky .
$$
3. 相除：$\frac{y'}{x'}=\frac{4y}x$，即 $\frac{y'}y=\frac4x x'$；積分 $\ln y=4\ln x+C$。 [▶ 40:33](https://youtu.be/WV5l7Ni013Q?t=2433)
4. 過 $(1,5)$ ⇒ $C=\ln5$ ⇒ $y=5x^4$。 [▶ 41:45](https://youtu.be/WV5l7Ni013Q?t=2505)

【Q&A】[▶ 42:18](https://youtu.be/WV5l7Ni013Q?t=2538) 學生問：這樣算出來的路線不一定最短吧？一條直線、一條一開始斜率高後來低；會不會先走比較緩的、後面再陡上去反而比較快？

【口頭】[▶ 46:22](https://youtu.be/WV5l7Ni013Q?t=2782) 老師的回答：看局部，從一條等高線到下一條等高線，沿梯度方向（最陡）的那一段一定比斜著走短，處處都這樣——就像爬山，走最陡的比較辛苦但路徑短。曲面是 smooth（$f\in C^1$），梯度連續，不會突然變。

> ⚠️ 待確認：[▶ 42:49](https://youtu.be/WV5l7Ni013Q?t=2569)–[▶ 45:52](https://youtu.be/WV5l7Ni013Q?t=2752) 學生問題與討論字幕斷斷續續，老師是否認為「處處最陡 = 最短」不清楚。講義 Remark 明確說**處處取最陡方向未必是最短距離**：沿 $y=5x^4$ 對應的空間路徑長 $\approx101.5109$，沿 $y=5x$ 的只有 $\approx101.31357$。

【講義補充】Remark 1：上半圓柱面上，螞蟻處處走最陡方向會先爬到頂線 $C$ 再走向 $B$，而把柱面攤平後的直線才是最短。「汲汲營營的人生，只看到眼前的利益，終究未必占到便宜。」Remark 2：「螞蟻啊，螞蟻！你枉費心思了！」

---

## 6. 例：$f_x+f_y=0$ 與極座標下的 $|\nabla f|^2$

[▶ 47:55](https://youtu.be/WV5l7Ni013Q?t=2875)

**例 1**：$f\in C^1(\mathbb R^2)$ 滿足偏微分方程 $f_x+f_y=0$ ⇒ $f(x,y)=g(x-y)$（單變數函數）。

證 [▶ 48:32](https://youtu.be/WV5l7Ni013Q?t=2912)：座標變換 $u=x-y$，$v=x+y$，$x=\frac{u+v}2$，$y=\frac{-u+v}2$。
$$
f_v=f_x x_v+f_y y_v=\frac12f_x+\frac12f_y=0
$$
⇒ $f$ 和 $v$ 無關 ⇒ $f=g(u)=g(x-y)$。 $\square$ [▶ 49:41](https://youtu.be/WV5l7Ni013Q?t=2981)

**例 2：$|\nabla f|^2$ 換成極座標** [▶ 50:33](https://youtu.be/WV5l7Ni013Q?t=3033)：$r=\sqrt{x^2+y^2}$，$\theta=\arctan\frac yx+C$，$f=f(r(x,y),\theta(x,y))$。

1. $f_x=f_rr_x+f_\theta\theta_x$，$f_y=f_rr_y+f_\theta\theta_y$，所以 [▶ 52:12](https://youtu.be/WV5l7Ni013Q?t=3132)
$$
|\nabla f|^2=f_r^2(r_x^2+r_y^2)+2f_rf_\theta(r_x\theta_x+r_y\theta_y)+f_\theta^2(\theta_x^2+\theta_y^2).
$$
2. $r_x=\frac xr$，$r_y=\frac yr$；$\theta_x=\frac{-y}{r^2}$，$\theta_y=\frac x{r^2}$。 [▶ 53:45](https://youtu.be/WV5l7Ni013Q?t=3225)
3. $r_x^2+r_y^2=1$，$r_x\theta_x+r_y\theta_y=\frac{-xy+xy}{r^3}=0$，$\theta_x^2+\theta_y^2=\frac1{r^2}$。 [▶ 55:44](https://youtu.be/WV5l7Ni013Q?t=3344)
$$
|\nabla f|^2=f_r^2+\frac1{r^2}f_\theta^2 .
$$

**直接看出答案** [▶ 56:56](https://youtu.be/WV5l7Ni013Q?t=3416)：$|\nabla f|^2$ 是 $f$ 內蘊的幾何量，和直角座標的選取無關。在點 $(r,\theta)$ 把 $r$ 方向取作新軸 $x'$、$\theta$ 方向取作 $y'$（新的直角座標），則 $|\nabla f|^2=f_{x'}^2+f_{y'}^2$；$\Delta x'=\Delta r$，$\Delta y'=r\Delta\theta$ ⇒ [▶ 59:23](https://youtu.be/WV5l7Ni013Q?t=3563)
$$
f_{x'}=f_r,\qquad f_{y'}=\lim\frac{\Delta f}{r\Delta\theta}=\frac1rf_\theta\ \Rightarrow\ |\nabla f|^2=f_r^2+\frac1{r^2}f_\theta^2 .
$$

> ⚠️ 逐字稿缺字：[▶ 56:20](https://youtu.be/WV5l7Ni013Q?t=3380) 「gradient f 應該是 fr 計它 一個 R 平方分之一吧」→ $|\nabla f|^2=f_r^2+\frac1{r^2}f_\theta^2$。

---

## 7. 二維均值定理

[▶ 1:03:22](https://youtu.be/WV5l7Ni013Q?t=3802)

一維：$f(b)-f(a)=f'(c)(b-a)$，$c\in(a,b)$。

**定理 10-6** [▶ 1:04:51](https://youtu.be/WV5l7Ni013Q?t=3891)：$\Omega\subset\mathbb R^2$ 為開**凸**領域，$f\in C^1(\Omega)$，$\mathbf x_1,\mathbf x_2\in\Omega$，則
$$
f(\mathbf x_2)-f(\mathbf x_1)=\nabla f(\mathbf x)\cdot(\mathbf x_2-\mathbf x_1),
$$
$\mathbf x$ 是 $\mathbf x_1,\mathbf x_2$ 連線段上的某點。

【口頭】[▶ 1:06:34](https://youtu.be/WV5l7Ni013Q?t=3994) $\Omega$ 要凸：不凸的話連線不一定在裡面，定理就出問題，這條件不能省。

**證明** [▶ 1:07:06](https://youtu.be/WV5l7Ni013Q?t=4026)：

1. 直線 $L:\mathbf x=\mathbf x_1+t(\mathbf x_2-\mathbf x_1)$，$0\le t\le1$；$g(t)=f(\mathbf x_1+t(\mathbf x_2-\mathbf x_1))$（$f$ 限定在 $L$ 上）。
2. $g$ 在 $[0,1]$ 連續、可導；一維均值定理：$f(\mathbf x_2)-f(\mathbf x_1)=g(1)-g(0)=g'(t)(1-0)$，$0<t<1$。 [▶ 1:10:27](https://youtu.be/WV5l7Ni013Q?t=4227)
3. chain rule：$g'(t)=f_x\cdot(x_2-x_1)+f_y\cdot(y_2-y_1)=\nabla f(\mathbf x)\cdot(\mathbf x_2-\mathbf x_1)$，$\mathbf x=\mathbf x_1+t(\mathbf x_2-\mathbf x_1)$。 $\square$ [▶ 1:11:32](https://youtu.be/WV5l7Ni013Q?t=4292)

【口頭】這其實就是把一維均值定理透過 chain rule 用在二維；這式子經常用，所以列成定理。

【講義補充】Remark：$\Omega$ 不凸時定理不成立。想像一根很長的鋼筋，一端燒紅，捲成環狀、首尾不相接；$f$ 是溫度，在極熱、極冷附近各取一點，連線段（穿過缺口外）上找不到滿足等式的 $\mathbf z$。

---

## 8. 高階偏導數：$f_{xy}=f_{yx}$

[▶ 1:12:42](https://youtu.be/WV5l7Ni013Q?t=4362)

一階偏導 $f_x,f_y$ 再偏導：$f_x\to f_{xx},f_{xy}$；$f_y\to f_{yx},f_{yy}$（$f_{xy}=(f_x)_y$）。

**隨手寫一個例子** [▶ 1:14:22](https://youtu.be/WV5l7Ni013Q?t=4462)：$f=x^2y+xy^3$。

- $f_x=2xy+y^3$，$f_{xy}=2x+3y^2$；
- $f_y=x^2+3xy^2$，$f_{yx}=2x+3y^2$。

$f_{xy}=f_{yx}$！【口頭】我信手寫的，沒有特別製造。你隨便寫一個都會這樣——因為你寫出來的函數都很好。 [▶ 1:16:52](https://youtu.be/WV5l7Ni013Q?t=4612)

> ⚠️ 逐字稿缺字：[▶ 1:15:06](https://youtu.be/WV5l7Ni013Q?t=4506) 老師先把 $f_x$ 寫成 $2xy+3y^3$、$f_{xy}=2x+9y^2$，隨即更正：「沒有 3，所以 $3y^2$」。

**定理 10-7** [▶ 1:18:00](https://youtu.be/WV5l7Ni013Q?t=4680)：$f_x,f_y,f_{xy}$ 在 $(x,y)$ 附近連續 ⇒ $f_{yx}(x,y)$ 存在且 $f_{yx}(x,y)=f_{xy}(x,y)$。

**證明** [▶ 1:19:57](https://youtu.be/WV5l7Ni013Q?t=4797)：

1. 按定義把兩次偏導都化成 $f$： [▶ 1:20:41](https://youtu.be/WV5l7Ni013Q?t=4841)
$$
f_{yx}(x,y)=\lim_{h\to0}\lim_{k\to0}\frac1{hk}\Big\{\left[f(x+h,y+k)-f(x+h,y)\right]-\left[f(x,y+k)-f(x,y)\right]\Big\}.
$$
   這是先對 $y$ 再對 $x$；要把順序調過來。
2. 把 $y+k$、$y$ 固定，令 $\varphi(t)=f(t,y+k)-f(t,y)$，大括號 $=\varphi(x+h)-\varphi(x)$。 [▶ 1:24:15](https://youtu.be/WV5l7Ni013Q?t=5055)
3. 均值定理：$=\varphi'(\xi)h=\left[f_x(\xi,y+k)-f_x(\xi,y)\right]h$，$\xi$ 介於 $x,x+h$。 [▶ 1:25:48](https://youtu.be/WV5l7Ni013Q?t=5148)
4. 再用均值定理：$=f_{xy}(\xi,\eta)\,hk$，$\eta$ 介於 $y,y+k$。代回，$hk$ 消掉。 [▶ 1:26:59](https://youtu.be/WV5l7Ni013Q?t=5219)
5. $h,k\to0$ 時 $(\xi,\eta)\to(x,y)$，$f_{xy}$ 連續 ⇒ $f_{xy}(\xi,\eta)\to f_{xy}(x,y)$ ⇒ $f_{yx}(x,y)=f_{xy}(x,y)$。 $\square$ [▶ 1:28:05](https://youtu.be/WV5l7Ni013Q?t=5285)

> ⚠️ 逐字稿缺字：講義定義 $\varphi(t)=f(t,y+h)-f(t,h)$，應為 $f(t,y+k)-f(t,y)$（老師口述正確）。

【口頭】[▶ 1:29:50](https://youtu.be/WV5l7Ni013Q?t=5390) 要造 $f_{xy}\ne f_{yx}$ 的函數很困難：你寫出來的多半是初等函數——多項式、指數、對數、三角函數——太好了，一定滿足 $f_{xy}=f_{yx}$。

【講義補充】小評：「函數 $\varphi$ 的引入，真是有慧眼啊！」

**典型反例（下次證明）** [▶ 1:30:21](https://youtu.be/WV5l7Ni013Q?t=5421)：
$$
f(x,y)=\begin{cases}\dfrac{xy(x^2-y^2)}{x^2+y^2},&(x,y)\ne(0,0)\\0,&(x,y)=(0,0)\end{cases}
$$
【口頭】隨便打開任何一本高微課本，要舉 $f_{xy}\ne f_{yx}$ 的例子，千篇一律都是這個。到哪裡都會看到，要記住。

---

## 9. 一頁速查表

- **$D_uf=\nabla f\cdot u$**：切平面上 $u_T=u_1e_{1,T}+u_2e_{2,T}$，第三分量 $D_uf=u_1f_x+u_2f_y$；或 $g(t)=f(\mathbf x_0+t\mathbf u)$，$g'(0)$ 用 chain rule。
- **最陡**：$D_uf=|\nabla f|\cos\theta\le|\nabla f|$，等號 ⇔ $u\parallel\nabla f$。
- **垂直等高線**：$f(x(t),y(t))=k$ 對 $t$ 求導 ⇒ $\nabla f\cdot(x',y')=0$。
- **螞蟻**：$(x',y')=k\nabla z$ ⇒ 微分方程；$z=101-x^2-4y^2$ 從 $(1,5)$ 出發 ⇒ $y=5x^4$（講義：不是最短）。
- **$f_x+f_y=0$** ⇒ $u=x-y,v=x+y$，$f_v=0$ ⇒ $f=g(x-y)$。
- **極座標**：$|\nabla f|^2=f_r^2+\frac1{r^2}f_\theta^2$（$\Delta y'=r\Delta\theta$）。
- **均值定理（凸域）**：$f(\mathbf x_2)-f(\mathbf x_1)=\nabla f(\mathbf x)\cdot(\mathbf x_2-\mathbf x_1)$，$g(t)=f(\mathbf x_1+t(\mathbf x_2-\mathbf x_1))$。
- **$f_{xy}=f_{yx}$**（$f_x,f_y,f_{xy}$ 連續）：$\varphi(t)=f(t,y+k)-f(t,y)$，均值定理兩次得 $f_{xy}(\xi,\eta)hk$。

---

## 10. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 反例 $\frac{xy(x^2-y^2)}{x^2+y^2}$ 的證明 | 第 40 集 |
| 多變數可微分、Taylor 展式 | 第 40 集 |
| 梯度與等高線 ⇒ Lagrange 乘子法 | 第 42 集 |
| 隱函數定理（等高線可參數化的根據） | 第 62 集起 |

---

## 附：本集一句話總結

> **梯度 $\nabla f=(f_x,f_y)$ 不只是符號：$D_uf=\nabla f\cdot u$ 告訴你它指向最陡峭的方向，對等高線 $f=k$ 求導告訴你它垂直等高線；用 chain rule 把一維均值定理搬到凸領域上，再用兩次均值定理證明偏導數連續時 $f_{xy}=f_{yx}$。**

---

## ⚠️ 待確認清單

1. [▶ 42:49](https://youtu.be/WV5l7Ni013Q?t=2569) 螞蟻例的課堂討論：老師是否主張最陡路徑最短（講義說不是）。
2. 上課日期：逐字稿和講義都沒寫。

---

*筆記依據陳金次教授「高等微積分」單元 39 錄影逐字稿（whisper large-v3-turbo，1:32:06）與講義 `38_講義_再談導數(1).pdf` 整理。*
