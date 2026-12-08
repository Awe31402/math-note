---
course: 高等微積分（臺大數學系，101 學年度）
episode: 62
lecture: 單元 62
date: 待補
video: https://youtu.be/TsjOqIIQcMM
notes: 講義 `62_講義_隱函數定理(1).pdf`（第十五章）§15.3 隱函數定理：1. 二變數、2. 三變數（單條件、雙條件）、定理 15-3 及證明分析 (a)(b)；§15.2 大域存在定理（本集未講）
---

# 第 62 集 · 單元 62：隱函數定理 [▶ 影片](https://youtu.be/TsjOqIIQcMM)

← 上一集：[61](61-inverse-function-theorem-proof.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[63](63-implicit-function-applications.md) →

> **課程**：高等微積分（Advanced Calculus），臺大數學系，NTU OCW 101 學年度 — 第 62 集
> **講者**：陳金次教授
> **來源**：YouTube 錄影逐字稿（1:41:45，whisper large-v3-turbo）＋ 講義 `62_講義_隱函數定理(1).pdf` §15.3
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【講義補充】` 講義有、課堂沒講
> - `⚠️ 逐字稿缺字` 字幕聽錯；寫出原字幕和修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：「隱函數定理」聽成「隱藍素／銀函數／以難處／引南柱／銀蘭數」，「反函數定理」聽成「緩難數／反軟數／凡藍素／反彈數／環藍術」，「顯函數」聽成「顯然數／函柱」，「Lagrange 乘子法」聽成「Lagrange層次法」，「此方程式」聽成「齒放能力／齒放程式／次放如此」，「鄰域」聽成「凝因率／模拟率／凌方暖」，「Jacobian」聽成「Jakobin／假扣片／甲科片／Covian」，「切平面鉛直」聽成「切平面千字／牽直」，「slope」聽成「stop」，「單位矩陣」聽成「巨震」，「行列式」聽成「航列式」，「Descartes 葉形線」聽成「低卡夜行線」，「mean curvature」聽成「明科比丘／均取率」，「散度定理」照用，「高等微積分」聽成「高等維基因／高等維俊院」，「Apostol」聽成「apostor」，「群、環」聽成「群體環／群體煩」，「迷你裙」聽成「迷女裙」，「假音」聽成「標假音」，「如沐春風」聽成「如暮春風」。開頭「詞文字幕 李宗盛」、[1:34:20] 的雜字、結尾「中文字幕志愿者」是字幕雜訊，略去。以下一律用正確的字。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 隱函數的問題](#1-隱函數的問題)
- [2. 什麼時候解得出來：例子](#2-什麼時候解得出來例子)
- [3. 從求導看出條件](#3-從求導看出條件)
- [4. 定理 15-3 隱函數定理](#4-定理-15-3-隱函數定理)
- [5. 【口頭】課間：均曲率大的曲面不能包含單位圓盤](#5-口頭課間均曲率大的曲面不能包含單位圓盤)
- [6. 證明：三維雙條件](#6-證明三維雙條件)
- [7. 證明：一般情形](#7-證明一般情形)
- [8. 【口頭】數學的品味](#8-口頭數學的品味)
- [9. 例：x³+y³+z³−3xyz=1](#9-例xyz3xyz1)
- [10. 一頁速查表](#10-一頁速查表)
- [11. 與後續集數的連結](#11-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 講義 |
|---|---|---|
| 問題 | [▶ 00:00](https://youtu.be/TsjOqIIQcMM?t=0) | §15.3 |
| 例子 | [▶ 14:51](https://youtu.be/TsjOqIIQcMM?t=891) | §15.3 1–2 |
| 求導看條件 | [▶ 23:56](https://youtu.be/TsjOqIIQcMM?t=1436) | §15.3 1–2 |
| 定理 15-3 | [▶ 37:06](https://youtu.be/TsjOqIIQcMM?t=2226) | 定理 15-3 |
| 證明（三維） | [▶ 50:03](https://youtu.be/TsjOqIIQcMM?t=3003) | 分析 (a) |
| 證明（一般） | [▶ 1:05:40](https://youtu.be/TsjOqIIQcMM?t=3940) | 分析 (b) |
| 例 | [▶ 1:32:34](https://youtu.be/TsjOqIIQcMM?t=5554) | — |

---

## 1. 隱函數的問題

[▶ 00:00](https://youtu.be/TsjOqIIQcMM?t=0)

【口頭】隱函數定理在數學裡應用非常廣，包括 Lagrange 乘子法——比較嚴格的證法要用隱函數定理。先證出來，再回頭看 Lagrange 乘子法。

**兩變數** [▶ 00:30](https://youtu.be/TsjOqIIQcMM?t=30)：$f(x,y)=0$，$(x_0,y_0)$ 滿足此方程式。

1. 在這點附近，$y$ 能不能寫成 $y=y(x)$（顯函數）？
2. 如果 $f\in C^p$，解出來的 $y(x)$ 也 $\in C^p$ 嗎？ [▶ 02:15](https://youtu.be/TsjOqIIQcMM?t=135)

**三變數** [▶ 02:49](https://youtu.be/TsjOqIIQcMM?t=169)：$f(x,y,z)=0$，問 $z=z(x,y)$？
**兩個方程式** [▶ 05:20](https://youtu.be/TsjOqIIQcMM?t=320)：$f(x,y,z)=0$、$g(x,y,z)=0$，問 $y=y(x)$、$z=z(x)$？

**一般** [▶ 07:51](https://youtu.be/TsjOqIIQcMM?t=471)：$n$ 個方程式
$$
f_i(x_1,\dots,x_n,y_1,\dots,y_m)=0,\qquad i=1,\dots,n,
$$
記 $\mathbf x=(x_1,\dots,x_n)$、$\mathbf y=(y_1,\dots,y_m)$、$\mathbf f=(f_1,\dots,f_n)$，寫成 $\mathbf f(\mathbf x,\mathbf y)=\mathbf 0$。$(\mathbf a,\mathbf b)$ 滿足它，問：在附近 $\mathbf x=\mathbf g(\mathbf y)$？$\mathbf g\in C^p$？ [▶ 10:45](https://youtu.be/TsjOqIIQcMM?t=645)

【口頭】[▶ 13:47](https://youtu.be/TsjOqIIQcMM?t=827) 和反函數不同：反函數是 $y_1=\dots$、$y_2=\dots$；隱函數是大家混在一起，用 $n$ 個方程式解 $n$ 個未知數。當然要有條件才能解。

---

## 2. 什麼時候解得出來：例子

[▶ 14:51](https://youtu.be/TsjOqIIQcMM?t=891)

**圓** $x^2+y^2=1$ [▶ 15:21](https://youtu.be/TsjOqIIQcMM?t=921)：上半圓上的點附近 $y=\sqrt{1-x^2}$ 可解。但在 $(\pm1,0)$ 附近，切線鉛直（slope 不是有限），$y$ 不能寫成 $y(x)$。 [▶ 17:20](https://youtu.be/TsjOqIIQcMM?t=1040)

**球面** $x^2+y^2+z^2=1$ [▶ 19:00](https://youtu.be/TsjOqIIQcMM?t=1140)：$P$ 不在赤道上時，附近 $z=\pm\sqrt{1-x^2-y^2}$。在赤道上，切平面鉛直，$z$ 無法寫成 $z(x,y)$。 [▶ 21:44](https://youtu.be/TsjOqIIQcMM?t=1304)

【講義補充】講義另有：Descartes 葉形線 $x^3+y^3-3xy=0$ 在原點自我相交（$\nabla f=0$）、在切線鉛直的點 $A$（$f_y=0$），兩處都不能局部寫成 $y(x)$；圓錐 $x^2+y^2-z^2=0$ 在頂點 $O$ 自我相交，$\nabla f(O)=0$ ⇒ $f_z(O)=0$。

---

## 3. 從求導看出條件

[▶ 23:56](https://youtu.be/TsjOqIIQcMM?t=1436)

**兩變數**：設 $y=y(x)$ 存在，$f(x,y(x))=0$，對 $x$ 求導：
$$
f_x+f_y\,y'=0\ \Rightarrow\ y'=-\frac{f_x}{f_y}.
$$
$f\in C^1$、$f_y(x_0,y_0)\ne0$ ⇒ 附近 $f_y\ne0$，$y'$ 可解，積分就得 $y$。 [▶ 26:21](https://youtu.be/TsjOqIIQcMM?t=1581) 要解 $y$，就看 $f$ 對 $y$ 的偏導數不等於 0。 [▶ 27:57](https://youtu.be/TsjOqIIQcMM?t=1677)

**三變數** [▶ 28:32](https://youtu.be/TsjOqIIQcMM?t=1712)：$f(x,y,z(x,y))=0$ 偏導：
$$
f_x+f_zz_x=0,\quad f_y+f_zz_y=0\ \Rightarrow\ z_x=-\frac{f_x}{f_z},\quad z_y=-\frac{f_y}{f_z}.
$$
$f_z(x_0,y_0,z_0)\ne0$ ⇒ 附近 $\ne0$ ⇒ 可解。 [▶ 30:13](https://youtu.be/TsjOqIIQcMM?t=1813)

> ⚠️ 逐字稿缺字：[▶ 25:50](https://youtu.be/TsjOqIIQcMM?t=1550)、[▶ 30:13](https://youtu.be/TsjOqIIQcMM?t=1813) 字幕說「$y'$ 等於 $f_y$ $f_x$」「$z_y$ 是負的 $f_z$ $f_x$」，依推導應為 $y'=-\frac{f_x}{f_y}$、$z_y=-\frac{f_y}{f_z}$（中文「$f_y$ 分之 $f_x$」的讀法被截斷）。

**兩個方程式** [▶ 32:06](https://youtu.be/TsjOqIIQcMM?t=1926)：$f(x,y(x),z(x))=0$、$g(x,y(x),z(x))=0$ 對 $x$ 求導：
$$
f_x+f_yy'+f_zz'=0,\qquad g_x+g_yy'+g_zz'=0 .
$$
這是 $y',z'$ 的聯立方程組；若 Jacobian [▶ 35:02](https://youtu.be/TsjOqIIQcMM?t=2102)
$$
J=\begin{vmatrix}f_y&f_z\\g_y&g_z\end{vmatrix}(x_0,y_0,z_0)\ne0,
$$
附近 $J\ne0$，$y',z'$ 可解。

【口頭】[▶ 36:35](https://youtu.be/TsjOqIIQcMM?t=2195) 要解哪些變數，就看 $(f,g)$ 對那些變數的 Jacobian：解 $y,z$ 看對 $y,z$；解 $x,y$ 看對 $x,y$，依此類推。

---

## 4. 定理 15-3 隱函數定理

[▶ 37:06](https://youtu.be/TsjOqIIQcMM?t=2226)

**定理 15-3（The Implicit Function Theorem）**：$E\subset\mathbb R^{n+m}$ 開集，$\mathbf f=(f_1,\dots,f_n)\in C^p(E)$（$p\ge1$），$(\mathbf a,\mathbf b)\in E$，$\mathbf f(\mathbf a,\mathbf b)=\mathbf 0$。若對 $\mathbf x$ 的 Jacobian [▶ 39:10](https://youtu.be/TsjOqIIQcMM?t=2350)
$$
J_{\mathbf x}(\mathbf a,\mathbf b)=\begin{vmatrix}\frac{\partial f_1}{\partial x_1}&\cdots&\frac{\partial f_1}{\partial x_n}\\\vdots&&\vdots\\\frac{\partial f_n}{\partial x_1}&\cdots&\frac{\partial f_n}{\partial x_n}\end{vmatrix}(\mathbf a,\mathbf b)\ne0,
$$
則存在 $\mathbf b$ 的鄰域 $B\subset\mathbb R^m$ 及函數 $\mathbf g:B\to\mathbb R^n$，滿足 [▶ 41:27](https://youtu.be/TsjOqIIQcMM?t=2487)
1. $\mathbf g(\mathbf b)=\mathbf a$，$\mathbf f(\mathbf g(\mathbf y),\mathbf y)=\mathbf 0$ $\forall\mathbf y\in B$；
2. $\mathbf g\in C^p(B)$。 [▶ 43:11](https://youtu.be/TsjOqIIQcMM?t=2591)

【口頭】要解 $\mathbf x$ 就看對 $\mathbf x$ 的 Jacobian。一開始就假設 $\mathbf f\in C^p$，否則 Jacobian（牽涉一階導數）就出問題。

【講義補充】講義寫 $f_i\in C^1(E)$、結論 $\mathbf g\in C^1(B)$，並說 $\mathbf g$ 是**唯一**的；課堂版本用 $C^p$。

---

## 5. 【口頭】課間：均曲率大的曲面不能包含單位圓盤

[▶ 44:24](https://youtu.be/TsjOqIIQcMM?t=2664)

> ⚠️ 待確認：這段在「休息一下」之後，像是課間回答某個習題，字幕沒有錄到題目本身。以下依片段整理，**不是完整的逐字稿內容**。

- 設圖形 $u$ 在 $\Omega$ 上的 mean curvature $\ge1$，記 $Tu=\frac{\nabla u}{\sqrt{1+|\nabla u|^2}}$，$|Tu|<1$（在 $\Omega$ 內 gradient 有限）。 [▶ 50:33](https://youtu.be/TsjOqIIQcMM?t=3033)
- 若 $\Omega$ 包含單位圓盤 $B$：散度定理給 $2|B|\le\int_B\operatorname{div}Tu=\oint_{\partial B}Tu\cdot\nu<|\partial B|$，即 $2\pi<2\pi$，矛盾；除非 $\Omega$ 剛好是 $B$，邊界上 gradient 無窮大（下半球面）。 [▶ 44:56](https://youtu.be/TsjOqIIQcMM?t=2696)
- 結論：均曲率 $\ge1$ ⇒ $\Omega$ 不可能包含單位圓盤（在 $\mathbb R^n$ 也對）。和前面一個習題同樣道理：連接 $A,B$ 兩點的曲線，若 $|AB|>2$，則某點曲率 $<1$。 [▶ 46:51](https://youtu.be/TsjOqIIQcMM?t=2811)
- 【口頭】均曲率在某種程度上限制函數的行為：彎得厲害就不可能張得很大；不大彎就可以舒展得很寬。 [▶ 48:57](https://youtu.be/TsjOqIIQcMM?t=2937)

---

## 6. 證明：三維雙條件

[▶ 50:03](https://youtu.be/TsjOqIIQcMM?t=3003)

【口頭】這個會了，隱函數定理自然就推廣過去。 [▶ 51:03](https://youtu.be/TsjOqIIQcMM?t=3063)

$f(x,y,z)=0$、$g(x,y,z)=0$，$(x_0,y_0,z_0)$ 滿足，$\begin{vmatrix}f_y&f_z\\g_y&g_z\end{vmatrix}\ne0$，要把 $y,z$ 解成 $x$ 的函數。幾何上：兩曲面 $S_1:f=0$、$S_2:g=0$ 交成一條曲線。 [▶ 53:49](https://youtu.be/TsjOqIIQcMM?t=3229)

**想法：增加一個座標，變成反函數問題** [▶ 51:36](https://youtu.be/TsjOqIIQcMM?t=3096)：令
$$
u=f(x,y,z),\qquad v=g(x,y,z),\qquad w=x .
$$
$T:(x,y,z)\mapsto(u,v,w)$ 是 $\mathbb R^3\to\mathbb R^3$，$T(x_0,y_0,z_0)=(0,0,x_0)$。 [▶ 56:41](https://youtu.be/TsjOqIIQcMM?t=3401)

**Jacobian** [▶ 59:10](https://youtu.be/TsjOqIIQcMM?t=3550)：
$$
J_T=\begin{vmatrix}f_x&f_y&f_z\\g_x&g_y&g_z\\1&0&0\end{vmatrix}=\begin{vmatrix}f_y&f_z\\g_y&g_z\end{vmatrix}\ne0 .
$$

**用反函數定理** [▶ 1:00:56](https://youtu.be/TsjOqIIQcMM?t=3656)：存在 $(x_0,y_0,z_0)$ 的鄰域 $U$、$(0,0,x_0)$ 的鄰域 $V$，及反函數 $S:V\to U$，$S\in C^p(V)$：
$$
x=x(u,v,w),\quad y=y(u,v,w),\quad z=z(u,v,w).
$$

**壓回 $w$ 軸** [▶ 1:02:36](https://youtu.be/TsjOqIIQcMM?t=3756)：令 $I=V\cap\{u=0,v=0\}$（$w$ 軸上的一段，是 $x_0$ 的鄰域）。在上面 $w=x$，所以
$$
y=y(0,0,x)=:\varphi(x),\qquad z=z(0,0,x)=:\psi(x),\qquad\varphi,\psi\in C^p(I).
$$
[▶ 1:04:30](https://youtu.be/TsjOqIIQcMM?t=3870)

【口頭】[▶ 1:05:06](https://youtu.be/TsjOqIIQcMM?t=3906) 所以隱函數定理其實就是反函數定理：把 dimension 稍微 extend，再壓下來看。精神都在這裡。

---

## 7. 證明：一般情形

[▶ 1:05:40](https://youtu.be/TsjOqIIQcMM?t=3940)

**增加新座標** [▶ 1:06:25](https://youtu.be/TsjOqIIQcMM?t=3985)：
$$
z_i=f_i(\mathbf x,\mathbf y)\ (i=1,\dots,n),\qquad\tilde z_j=y_j\ (j=1,\dots,m),
$$
即 $\mathbf z=\mathbf f(\mathbf x,\mathbf y)$、$\tilde{\mathbf z}=\mathbf y$。$T:(\mathbf x,\mathbf y)\mapsto(\mathbf z,\tilde{\mathbf z})$ 是 $\mathbb R^{n+m}\to\mathbb R^{n+m}$，$T(\mathbf a,\mathbf b)=(\mathbf 0,\mathbf b)$。 [▶ 1:09:00](https://youtu.be/TsjOqIIQcMM?t=4140)

**Jacobian** [▶ 1:10:51](https://youtu.be/TsjOqIIQcMM?t=4251)：
$$
J_T(\mathbf a,\mathbf b)=\begin{vmatrix}\dfrac{\partial\mathbf f}{\partial\mathbf x}&\dfrac{\partial\mathbf f}{\partial\mathbf y}\\0&I_m\end{vmatrix}=J_{\mathbf x}(\mathbf a,\mathbf b)\ne0 .
$$
下半是單位矩陣，依行列式理論展開就等於 $J_{\mathbf x}$。 [▶ 1:13:03](https://youtu.be/TsjOqIIQcMM?t=4383)

**反函數定理** [▶ 1:14:08](https://youtu.be/TsjOqIIQcMM?t=4448)：存在 $(\mathbf 0,\mathbf b)$ 的鄰域 $V$、$(\mathbf a,\mathbf b)$ 的鄰域 $U$，$S:V\to U$，$S\in C^p(V)$，$(\mathbf x,\mathbf y)=S(\mathbf z,\tilde{\mathbf z})$。

**壓下來** [▶ 1:15:52](https://youtu.be/TsjOqIIQcMM?t=4552)：令 $B=\{\tilde{\mathbf z}:(\mathbf 0,\tilde{\mathbf z})\in V\}$（$V\cap\{\mathbf z=\mathbf 0\}$），是 $\mathbf b$ 的鄰域。在上面 $\tilde{\mathbf z}=\mathbf y$，取 $S$ 的 $\mathbf x$ 分量：
$$
\mathbf x=S_{\mathbf x}(\mathbf 0,\mathbf y)=:\mathbf g(\mathbf y),\qquad\mathbf g\in C^p(B),
$$
而且 $\mathbf f(\mathbf g(\mathbf y),\mathbf y)=\mathbf z=\mathbf 0$。 [▶ 1:19:57](https://youtu.be/TsjOqIIQcMM?t=4797)

---

## 8. 【口頭】數學的品味

[▶ 1:20:57](https://youtu.be/TsjOqIIQcMM?t=4857)

【口頭】反函數、隱函數定理是高等微積分的大定理，放在最後講；大部分同學這裡糊里糊塗，包括老師當年默寫 Apostol 半年也不知道在講什麼。 [▶ 1:21:27](https://youtu.be/TsjOqIIQcMM?t=4887)

【口頭】[▶ 1:21:59](https://youtu.be/TsjOqIIQcMM?t=4919) 老師提到台灣曾從傳統數學改成 SMSG「新數學」：1957 年蘇聯太空競賽領先後，美國把抽象數學放進中學，台灣跟進，高中生學集合、群、環；老師認為當時主導者沒有數學品味，美國也有人寫文章批評（老師說篇名是 "Why John Cannot Calculate"）。 [▶ 1:22:29](https://youtu.be/TsjOqIIQcMM?t=4949)

【口頭】[▶ 1:25:40](https://youtu.be/TsjOqIIQcMM?t=5140) 讀書要培養自己的看法和品味，不要隨波逐流（老師舉當年流行迷你裙、現在流行歌飆假音為例）。好的數學有內涵、有認知上的必要，不是形式遊戲；人生要創造價值，不是只收集金錢。 [▶ 1:28:53](https://youtu.be/TsjOqIIQcMM?t=5333)

---

## 9. 例：x³+y³+z³−3xyz=1

[▶ 1:32:34](https://youtu.be/TsjOqIIQcMM?t=5554)

$F(x,y,z)=x^3+y^3+z^3-3xyz-1=0$，點 $(0,0,1)$。

> ⚠️ 逐字稿缺字：[▶ 1:33:08](https://youtu.be/TsjOqIIQcMM?t=5588)–[▶ 1:34:20](https://youtu.be/TsjOqIIQcMM?t=5660) 方程式本身沒錄清楚。以下**不是逐字稿內容**，是依推論的：由 $F_z=3z^2-3xy$、$F_x=3x^2-3yz$，以及「令 $z=1$ 得 $x^3+y^3-3xy=0$」，方程式應為 $x^3+y^3+z^3-3xyz=1$。

**(a) 解 $z$** [▶ 1:34:54](https://youtu.be/TsjOqIIQcMM?t=5694)：$F_z=3z^2-3xy$，$F_z(0,0,1)=3\ne0$ ⇒ 在 $(0,0)$ 附近 $z=z(x,y)$。$F$ 是多項式，$F\in C^p$ ⇒ $z\in C^p$。【口頭】$F$ 是 analytic，解出來的也應該是 analytic，下次再講。 [▶ 1:36:33](https://youtu.be/TsjOqIIQcMM?t=5793)

**(b) 解 $x$** [▶ 1:37:05](https://youtu.be/TsjOqIIQcMM?t=5825)：$F_x=3x^2-3yz$，$F_x(0,0,1)=0$，**隱函數定理失敗**。失敗不代表不能解，只是定理不適用。

**到底能不能解？** [▶ 1:38:06](https://youtu.be/TsjOqIIQcMM?t=5886)：在平面 $z=1$ 上看，得 $x^3+y^3-3xy=0$——Descartes 葉形線（習題做過）。它在原點自我相交，$x$ 不能寫成 $y$ 的函數；在特別的平面上都不行，整個更不可能把 $x$ 寫成 $x(y,z)$。 [▶ 1:39:55](https://youtu.be/TsjOqIIQcMM?t=5995)

---

## 10. 一頁速查表

- **條件從求導來**：$f(x,y(x))=0$ ⇒ $y'=-f_x/f_y$，所以要 $f_y\ne0$；兩方程式 ⇒ 要 $\frac{\partial(f,g)}{\partial(y,z)}\ne0$。
- **定理 15-3**：$\mathbf f\in C^p$，$\mathbf f(\mathbf a,\mathbf b)=\mathbf 0$，$J_{\mathbf x}(\mathbf a,\mathbf b)\ne0$ ⇒ 局部 $\mathbf x=\mathbf g(\mathbf y)$，$\mathbf g\in C^p$。
- **證明關鍵**：$T(\mathbf x,\mathbf y)=(\mathbf f(\mathbf x,\mathbf y),\mathbf y)$，$J_T=\begin{vmatrix}\partial_{\mathbf x}\mathbf f&\partial_{\mathbf y}\mathbf f\\0&I\end{vmatrix}=J_{\mathbf x}\ne0$；用反函數定理得 $S=T^{-1}$，限制在 $\mathbf z=\mathbf 0$ 上取 $\mathbf x$ 分量。
- **定理失敗 ≠ 不能解**：$x^3+y^3+z^3-3xyz=1$ 在 $(0,0,1)$：$F_z=3$ 可解 $z$；$F_x=0$，看 $z=1$ 的切片是葉形線，$x$ 確實解不出。

---

## 11. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 隱函數定理的例子、解析性 | 第 63 集 |
| 用隱函數定理嚴格處理 Lagrange 乘子法 | 第 64 集 |

---

## 附：本集一句話總結

> **隱函數定理：$\mathbf f(\mathbf x,\mathbf y)=\mathbf 0$ 在 $(\mathbf a,\mathbf b)$ 附近能解出 $\mathbf x=\mathbf g(\mathbf y)$（且一樣光滑）的條件是對 $\mathbf x$ 的 Jacobian 不為零——這條件從對方程式求導就看得出來；證明只是把 $\mathbf y$ 也當成新座標，造出 $T(\mathbf x,\mathbf y)=(\mathbf f,\mathbf y)$ 套反函數定理，再壓回 $\mathbf z=\mathbf 0$。**

---

## ⚠️ 待確認清單

1. [▶ 44:24](https://youtu.be/TsjOqIIQcMM?t=2664) 課間均曲率／散度定理那段回答的是哪個題目，字幕沒錄到。
2. 上課日期：逐字稿和講義都沒寫。

---

*筆記依據陳金次教授「高等微積分」單元 62 錄影逐字稿（whisper large-v3-turbo，1:41:45）與講義 `62_講義_隱函數定理(1).pdf` 整理。*
