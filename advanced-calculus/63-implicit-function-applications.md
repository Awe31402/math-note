---
course: 高等微積分（臺大數學系，101 學年度）
episode: 63
lecture: 單元 63
date: 待補
video: https://youtu.be/UZySNU_PB68
notes: 講義 `62_講義_隱函數定理(1).pdf`（第十五章）§15.3 例 2（u,v 聯立方程）、例 3（多項式單根隨係數平滑變動）、例 5 Lagrange 乘子法（二變數、三變數單／雙條件）、例 4 包絡線
---

# 第 63 集 · 單元 63：隱函數定理的例子、Lagrange 乘子法、包絡線 [▶ 影片](https://youtu.be/UZySNU_PB68)

← 上一集：[62](62-implicit-function-theorem.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[64](64-implicit-function-exercises-finale.md) →

> **課程**：高等微積分（Advanced Calculus），臺大數學系，NTU OCW 101 學年度 — 第 63 集
> **講者**：陳金次教授
> **來源**：YouTube 錄影逐字稿（1:47:29，whisper large-v3-turbo）＋ 講義 `62_講義_隱函數定理(1).pdf` §15.3
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【Q&A】` 學生提問與回答
> - `【講義補充】` 講義有、課堂沒講
> - `⚠️ 逐字稿缺字` 字幕聽錯；寫出原字幕和修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：「隱函數定理」聽成「隱藍素／引安數／隱南柱／引能數／以難處」，「反函數定理」聽成「反難數」（[1:00:59] 實指隱函數定理），「留數定理」聽成「流數定理／流速定理」，「奇函數」聽成「G函數／積憾數」，「收斂」聽成「受念」，「Jacobian」聽成「Jakobin／折扣編／夾構片／角货变」，「Hessian」聽成「黑讯／黑群／黑玄」，「Cramer's rule」聽成「克拉玛瑠」，「Lagrange 乘子法」聽成「Lagrange承子丸／Lagrangian層子法」，「極值」聽成「機制／機子／極子」，「極小值」聽成「績小／績效值」，「envelope／包絡線（面）」聽成「anvilo／包摩面／暴露面／包落線／包裝面」，「曲率」聽成「趨率」，「$\sqrt2$」聽成「更那2／R2」，「$C^\infty$」聽成「c-infinite／C因運」，「偏導數」聽成「偏老數／偏導術」，「聯立方程」聽成「靈粒換生字」。開頭 [00:00] 的雜字、「感谢观看」「请不吝点赞…」「詞曲 編曲…」「优优独播剧场」是字幕雜訊，略去。以下一律用正確的字。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 【口頭】上次習題：奇函數的積分算不出來](#1-口頭上次習題奇函數的積分算不出來)
- [2. 例 2：聯立方程 x+y+uv=0、uxy+v=0](#2-例-2聯立方程-xyuv0uxyv0)
- [3. 例 3：多項式的單根隨係數平滑變動](#3-例-3多項式的單根隨係數平滑變動)
- [4. 例：極小點隨參數平滑變動](#4-例極小點隨參數平滑變動)
- [5. 例 5：用隱函數定理嚴格推 Lagrange 乘子法](#5-例-5用隱函數定理嚴格推-lagrange-乘子法)
- [6. 例 4：包絡線](#6-例-4包絡線)
- [7. 一頁速查表](#7-一頁速查表)
- [8. 與後續集數的連結](#8-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 講義 |
|---|---|---|
| 奇函數積分 | [▶ 00:00](https://youtu.be/UZySNU_PB68?t=0) | — |
| 例 2 | [▶ 06:29](https://youtu.be/UZySNU_PB68?t=389) | §15.3 例 2 |
| 例 3 | [▶ 31:47](https://youtu.be/UZySNU_PB68?t=1907) | §15.3 例 3 |
| 極小點 | [▶ 41:00](https://youtu.be/UZySNU_PB68?t=2460) | — |
| Lagrange | [▶ 58:30](https://youtu.be/UZySNU_PB68?t=3510) | §15.3 例 5 |
| 包絡線 | [▶ 1:28:14](https://youtu.be/UZySNU_PB68?t=5294) | §15.3 例 4 |

---

## 1. 【口頭】上次習題：奇函數的積分算不出來

[▶ 00:00](https://youtu.be/UZySNU_PB68?t=0)

> ⚠️ 逐字稿缺字：開頭字幕損壞，被積函數沒錄清楚。

【口頭】老師說習題出得太猛：原以為 cos 可以解，sin 也應該可以。但能用留數定理算的要是**偶函數**（如 $\frac{\sin t}t$、$\frac{\sin xt}{t(t^2+1)}$）；碰到奇函數，留數定理用下去左右剛好消掉。老師算了半天、查了很多資料，沒看到有人算過。 [▶ 00:32](https://youtu.be/UZySNU_PB68?t=32)

【口頭】[▶ 02:14](https://youtu.be/UZySNU_PB68?t=134) 能算出值的積分實在少得可憐；大部分只知道它收斂（例如絕對收斂），但收斂到哪個數不知道。

> ⚠️ 待確認：老師說的是哪一題、哪個積分（字幕像是 $\int_0^\infty\frac{\sin xt}{t^2+1}dt$ 一類），逐字稿無法確認。

---

## 2. 例 2：聯立方程 x+y+uv=0、uxy+v=0

[▶ 06:29](https://youtu.be/UZySNU_PB68?t=389)

$$
f(x,y,u,v)=x+y+uv=0,\qquad g(x,y,u,v)=uxy+v=0 .
$$
$f,g\in C^p$ 對所有 $p$。要解 $u,v$，看對 $u,v$ 的 Jacobian： [▶ 08:09](https://youtu.be/UZySNU_PB68?t=489)
$$
J_{u,v}=\begin{vmatrix}f_u&f_v\\g_u&g_v\end{vmatrix}=\begin{vmatrix}v&u\\xy&1\end{vmatrix}=v-uxy .
$$

**(a) 點 $x=y=1$、$u=\sqrt2$、$v=-\sqrt2$**：$1+1+\sqrt2(-\sqrt2)=0$ ✓，$\sqrt2-\sqrt2=0$ ✓。 [▶ 06:29](https://youtu.be/UZySNU_PB68?t=389)
$J=-\sqrt2-\sqrt2=-2\sqrt2\ne0$ ⇒ 存在 $(1,1)$ 的鄰域 $B_\delta(1,1)$，$u=u(x,y)$、$v=v(x,y)$。$f,g\in C^p$ $\forall p$ ⇒ $u,v\in C^\infty$。 [▶ 10:19](https://youtu.be/UZySNU_PB68?t=619)

> ⚠️ 逐字稿缺字：講義寫 $J=v-xy$、在此點 $J=-\sqrt2-1$；課堂算的是 $J=v-uxy=-2\sqrt2$。由 $f_u=v$、$f_v=u$、$g_u=xy$、$g_v=1$，行列式 $=v\cdot1-u\cdot xy$，**課堂的版本正確**，講義少了 $u$。兩者都 $\ne0$，結論相同。

【Q&A】[▶ 12:08](https://youtu.be/UZySNU_PB68?t=728) 學生問：為什麼 $f\in C^p$ 解出來就是 $C^p$？老師：可以直接看——$f(x,y,u(x,y),v(x,y))=0$、$g(\cdots)=0$ 對 $x$ 求導， [▶ 14:25](https://youtu.be/UZySNU_PB68?t=865)
$$
f_x+f_uu_x+f_vv_x=0,\quad g_x+g_uu_x+g_vv_x=0,
$$
用 Cramer's rule：
$$
u_x=\frac{\begin{vmatrix}-f_x&f_v\\-g_x&g_v\end{vmatrix}}{\begin{vmatrix}f_u&f_v\\g_u&g_v\end{vmatrix}} .
$$
[▶ 15:40](https://youtu.be/UZySNU_PB68?t=940) 右邊是 $f,g$ 的一階偏導（$C^{p-1}$）和 $u,v$ 的合成；所以 $u_x\in C^{p-1}$ ⇒ $u\in C^p$。也可以回去看隱函數定理的證明：$C^1$ 證出 $C^1$，再說明 $C^p$ 給 $C^p$。 [▶ 16:47](https://youtu.be/UZySNU_PB68?t=1007)

【Q&A】[▶ 18:27](https://youtu.be/UZySNU_PB68?t=1107) 學生又問 $u_x$ 只是 $C^{p-1}$ 怎麼說 $u$ 是 $C^p$；老師沒完全聽懂問題，請同學回去看隱函數定理的證明。

> ⚠️ 待確認：以下**不是逐字稿內容**，是依推論的：這裡的論證需要歸納——先由定理知 $u,v\in C^1$；若已知 $u,v\in C^k$（$k<p$），則右邊是 $C^{p-1}$ 函數和 $C^k$ 函數的合成，屬於 $C^{\min(p-1,k)}$，所以 $u_x,u_y\in C^{\min(p-1,k)}$ ⇒ $u\in C^{\min(p,k+1)}$；一路推到 $C^p$。

**(b) 點 $x=y=u=v=0$** [▶ 22:49](https://youtu.be/UZySNU_PB68?t=1369)：$J=0$，隱函數定理失敗——但失敗不代表不能解。到底能不能？ [▶ 24:27](https://youtu.be/UZySNU_PB68?t=1467)

消去 $uv$：$u\cdot g-f=u^2xy-(x+y)=0$，所以 $xy\ne0$ 時 [▶ 25:41](https://youtu.be/UZySNU_PB68?t=1541)
$$
u^2=\frac{x+y}{xy}.
$$
左邊 $\ge0$；右邊在原點附近：直線 $x+y=0$ 和兩軸 $xy=0$ 把平面分成六塊，相除後正負交替，**變號六次**。不可能都 $\ge0$ ⇒ 不存在 $\delta>0$ 使 $u=u(x,y)$ 在 $B_\delta(0,0)$ 上。 [▶ 28:47](https://youtu.be/UZySNU_PB68?t=1727)

---

## 3. 例 3：多項式的單根隨係數平滑變動

[▶ 31:47](https://youtu.be/UZySNU_PB68?t=1907)

$$
P(x,t)=a_n(t)x^n+\cdots+a_0(t),\qquad a_i\in C^p .
$$
$t=t_0$ 時 $P(x,t_0)=0$ 有單根 $x_0$。問：係數平滑變化時，根是否也平滑變化？即是否有 $x=x(t)$，$t\in(t_0-\delta,t_0+\delta)$，$P(x(t),t)=0$、$x(t)\in C^p$？ [▶ 32:29](https://youtu.be/UZySNU_PB68?t=1949)

**單根很重要** [▶ 36:01](https://youtu.be/UZySNU_PB68?t=2161)：重根不行——$t$ 動一下，根可能突然不見。

**單根 ⇔ $P_x(x_0,t_0)\ne0$** [▶ 38:43](https://youtu.be/UZySNU_PB68?t=2323)。由隱函數定理，存在 $t_0$ 的鄰域和 $x=x(t)\in C^p$，$x(t_0)=x_0$，$P(x(t),t)=0$。 [▶ 39:19](https://youtu.be/UZySNU_PB68?t=2359)

【講義補充】重根反例：$P(x,t)=x^2+t$，$t=0$ 時 $x=0$ 是重根；$t>0$ 無實根，$t<0$ 有兩個實根——向上微擾根不見了，向下微擾一根變兩根。

---

## 4. 例：極小點隨參數平滑變動

[▶ 41:00](https://youtu.be/UZySNU_PB68?t=2460)

$f(x,y,t)$，$t$ 是參數。$t=t_0$ 時 $f(\cdot,\cdot,t_0)$ 在 $(x_0,y_0)$ 取極小值。$t$ 稍微變動，附近是否還有極小點 $(x(t),y(t))$？ [▶ 41:34](https://youtu.be/UZySNU_PB68?t=2494)

【口頭】原本寫極大，改成極小，免得正負號變來變去。 [▶ 47:43](https://youtu.be/UZySNU_PB68?t=2863)

**條件** [▶ 48:19](https://youtu.be/UZySNU_PB68?t=2899)：$f\in C^2$，
$$
f_x=f_y=0,\quad f_{xx}>0,\quad\begin{vmatrix}f_{xx}&f_{xy}\\f_{yx}&f_{yy}\end{vmatrix}>0\qquad\text{在 }(x_0,y_0,t_0).
$$

**分析**：

1. $f\in C^2$ ⇒ 在 $(x_0,y_0,t_0)$ 的某鄰域 $U$ 上，$f_{xx}>0$、Hessian $>0$ 仍成立。 [▶ 50:08](https://youtu.be/UZySNU_PB68?t=3008)
2. 解方程組 $f_x(x,y,t)=0$、$f_y(x,y,t)=0$ 的 $x,y$：對 $x,y$ 的 Jacobian 就是 Hessian $\ne0$。 [▶ 52:43](https://youtu.be/UZySNU_PB68?t=3163)
3. 隱函數定理 ⇒ 存在 $\delta$，$x=x(t)$、$y=y(t)$，$t\in(t_0-\delta,t_0+\delta)$；$f_x,f_y\in C^1$ ⇒ $x(t),y(t)\in C^1$。 [▶ 54:20](https://youtu.be/UZySNU_PB68?t=3260)
4. 在 $(x(t),y(t),t)$ 處，一階偏導為 0、$f_{xx}>0$、Hessian $>0$ ⇒ 是極小點。

> ⚠️ 逐字稿缺字：[▶ 49:30](https://youtu.be/UZySNU_PB68?t=2970) 學生說「所以 $p$ 要大於 2」；老師後面用 $f\in C^2$。

【口頭】[▶ 55:58](https://youtu.be/UZySNU_PB68?t=3358) 習題 17 老師做了半天沒做出來，函數太複雜，很多同學、助教也都沒做出來，這題不要做；隱函數定理失敗，要突發奇想去解，太複雜了。如果有同學做出來，不但老師、歷屆助教都要給你拍手。 [▶ 57:42](https://youtu.be/UZySNU_PB68?t=3462)

---

## 5. 例 5：用隱函數定理嚴格推 Lagrange 乘子法

[▶ 58:30](https://youtu.be/UZySNU_PB68?t=3510)

【口頭】之前講極值時用幾何直觀導出 Lagrange 乘子法，看法很好，但不夠嚴謹；現在用隱函數定理處理。

### a. 二變數：在 g(x,y)=0 下求 f 的極值

[▶ 59:08](https://youtu.be/UZySNU_PB68?t=3548)

設極值點 $P(x_0,y_0)$，$f,g\in C^1$，$\nabla g(P)\ne0$——$g_x,g_y$ 至少一個不為 0，不妨 $g_y(P)\ne0$。 [▶ 1:00:29](https://youtu.be/UZySNU_PB68?t=3629)

1. 隱函數定理：存在 $y=y(x)\in C^1$，$x\in I_\delta(x_0)$，$g(x,y(x))=0$。 [▶ 1:01:29](https://youtu.be/UZySNU_PB68?t=3689)
2. 對 $x$ 求導：$g_x+g_yy'=0$。 [▶ 1:02:37](https://youtu.be/UZySNU_PB68?t=3757)
3. $f(x,y(x))$ 在 $x_0$ 取極值 ⇒ $f_x+f_yy'=0$ at $P$。
4. 把兩式看成 $(1,y'(x_0))$ 的齊次方程組，有非零解（第一個分量是 1）⇒ [▶ 1:03:56](https://youtu.be/UZySNU_PB68?t=3836)
$$
\begin{vmatrix}f_x&f_y\\g_x&g_y\end{vmatrix}(P)=0
$$
   ⇒ 兩向量線性相依 ⇒ 存在 $\lambda$，$\nabla f(P)=\lambda\nabla g(P)$。 [▶ 1:04:35](https://youtu.be/UZySNU_PB68?t=3875)

### b. 三變數、單一條件 g(x,y,z)=0

[▶ 1:05:52](https://youtu.be/UZySNU_PB68?t=3952)

$\nabla g(P)\ne0$，不妨 $g_z(P)\ne0$ ⇒ $z=z(x,y)$，$g(x,y,z(x,y))=0$。 [▶ 1:06:54](https://youtu.be/UZySNU_PB68?t=4014)

$$
g_x+g_zz_x=0\ (1),\quad g_y+g_zz_y=0\ (1'),\quad f_x+f_zz_x=0\ (2),\quad f_y+f_zz_y=0\ (2').
$$
[▶ 1:09:10](https://youtu.be/UZySNU_PB68?t=4150)

1. (1)(2) 看成 $(1,z_x)$ 的方程組，有非零解 ⇒ $\begin{vmatrix}f_x&f_z\\g_x&g_z\end{vmatrix}=0$ ⇒ 存在 $\lambda$：$(f_x,f_z)=\lambda(g_x,g_z)$ at $P$。(3) [▶ 1:11:42](https://youtu.be/UZySNU_PB68?t=4302)
2. 由 (1')(2')：$(f_y-\lambda g_y)+(f_z-\lambda g_z)z_y=0$，而 $f_z=\lambda g_z$ ⇒ $f_y=\lambda g_y$。(4) [▶ 1:14:23](https://youtu.be/UZySNU_PB68?t=4463)
3. (3)(4) ⇒ $\nabla f(P)=\lambda\nabla g(P)$。 [▶ 1:16:13](https://youtu.be/UZySNU_PB68?t=4573)

【講義補充】講義用 (1')(2') 再得 $\begin{vmatrix}f_y&f_z\\g_y&g_z\end{vmatrix}=0$，兩個行列式合起來推出 $\lambda$。課堂用「先取 $\lambda$ 再代入」的方式，結果相同。

### c. 三變數、雙條件 g=0、h=0

[▶ 1:16:51](https://youtu.be/UZySNU_PB68?t=4611)

$f,g,h\in C^1$，$\nabla g(P)$、$\nabla h(P)$ **線性獨立**（同方向就張不出平面）⇒ 三個 $2\times2$ 子行列式至少一個 $\ne0$，不妨 $\begin{vmatrix}g_y&g_z\\h_y&h_z\end{vmatrix}(P)\ne0$。 [▶ 1:18:30](https://youtu.be/UZySNU_PB68?t=4710)

1. 隱函數定理：$y=y(x)$、$z=z(x)$，$y(x_0)=y_0$、$z(x_0)=z_0$。 [▶ 1:21:01](https://youtu.be/UZySNU_PB68?t=4861)
2. 求導：
$$
g_x+g_yy'+g_zz'=0,\quad h_x+h_yy'+h_zz'=0,\quad f_x+f_yy'+f_zz'=0\ \text{(極值)}.
$$
[▶ 1:23:13](https://youtu.be/UZySNU_PB68?t=4993)
3. 看成 $(1,y',z')$ 的齊次方程組，有非零解 ⇒ [▶ 1:25:44](https://youtu.be/UZySNU_PB68?t=5144)
$$
\begin{vmatrix}f_x&f_y&f_z\\g_x&g_y&g_z\\h_x&h_y&h_z\end{vmatrix}(P)=0
$$
   ⇒ 存在 $\lambda_1,\lambda_2$：$\nabla f=\lambda_1\nabla g+\lambda_2\nabla h$ at $P$。

> ⚠️ 待確認：以下**不是逐字稿內容**，是依線性代數推論的：行列式為 0 ⇒ 三列線性相依；又 $\nabla g,\nabla h$ 獨立，所以 $\nabla f$ 是它們的線性組合。逐字稿直接寫結論。

【口頭】[▶ 1:27:08](https://youtu.be/UZySNU_PB68?t=5228) 四變數 $g(x,y,z,u)=0$、$h=0$ 下求 $f$ 的極值類似；$n$ 個條件、$n$ 個變數也類似。不要做得太多，知道隱函數定理怎麼操作就可以了。 [▶ 1:28:14](https://youtu.be/UZySNU_PB68?t=5294)

---

## 6. 例 4：包絡線

[▶ 1:28:14](https://youtu.be/UZySNU_PB68?t=5294)

**例** [▶ 1:28:47](https://youtu.be/UZySNU_PB68?t=5327)：$C_t:(x-t)^2+y^2=1$，圓心 $(t,0)$、半徑 1。$t$ 變動時掃出兩條直線 $y=\pm1$，叫 envelope（包絡線）。

**例** [▶ 1:29:50](https://youtu.be/UZySNU_PB68?t=5390)：$C_t:(x-2t)^2+y^2=t^2$，圓心 $(2t,0)$、半徑 $|t|$。圓心靠近原點時圓小，越遠越大；包絡線應該是兩條直線，等一下算。

**求法** [▶ 1:31:35](https://youtu.be/UZySNU_PB68?t=5495)：$C_t:f(x,y,t)=0$。包絡線 $\gamma$ 上一點 $P$ 是 $C_t$ 和 $\gamma$ 的切點；$C_t$ 和 $C_{t+\Delta t}$ 交於 $Q$，$\Delta t\to0$ 時 $Q\to P$。 [▶ 1:32:35](https://youtu.be/UZySNU_PB68?t=5555)

$Q$ 滿足 $f(x,y,t)=0$、$f(x,y,t+\Delta t)=0$ ⇒
$$
\frac{f(x,y,t+\Delta t)-f(x,y,t)}{\Delta t}=0\ \xrightarrow{\Delta t\to0}\ f_t(x,y,t)=0 .
$$
所以包絡線滿足 [▶ 1:35:29](https://youtu.be/UZySNU_PB68?t=5729)
$$
f(x,y,t)=0,\qquad f_t(x,y,t)=0 .
$$

**算第二個例子** [▶ 1:36:08](https://youtu.be/UZySNU_PB68?t=5768)：$f=(x-2t)^2+y^2-t^2$，
$$
f_t=-4(x-2t)-2t=-4x+6t=0\ \Rightarrow\ t=\tfrac23x .
$$
代入：$\left(x-\frac43x\right)^2+y^2=\frac49x^2$ ⇒ $\frac19x^2+y^2=\frac49x^2$ ⇒ $y^2=\frac13x^2$，
$$
y=\pm\frac1{\sqrt3}x .
$$
[▶ 1:39:21](https://youtu.be/UZySNU_PB68?t=5961)

> ⚠️ 逐字稿缺字：[▶ 1:36:48](https://youtu.be/UZySNU_PB68?t=5808)–[▶ 1:37:59](https://youtu.be/UZySNU_PB68?t=5879) 求 $f_t$ 時字幕說「$t$ 應該是負的 $\frac23$」，老師隨即更正為 $t=\frac23x$；上面是整理後的計算。

**平滑性** [▶ 1:40:36](https://youtu.be/UZySNU_PB68?t=6036)：要算包絡線的切線、曲率，得知道它多光滑。

- $f\in C^2$ ⇒ $f_t\in C^1$。若 $\begin{vmatrix}f_x&f_y\\f_{tx}&f_{ty}\end{vmatrix}(x_0,y_0,t_0)\ne0$，由隱函數定理，方程組可解出 $x=x(t)$、$y=y(t)\in C^1$。 [▶ 1:42:25](https://youtu.be/UZySNU_PB68?t=6145)
- $C^1$ 還不能算曲率（要二階導數）。$f\in C^p$（$p\ge3$）⇒ $\gamma\in C^{p-1}$，曲率 $\in C^{p-3}$。 [▶ 1:45:17](https://youtu.be/UZySNU_PB68?t=6317)

> ⚠️ 待確認：[▶ 1:46:57](https://youtu.be/UZySNU_PB68?t=6417) 字幕說曲率「要屬於 $C^{p-2}$」「要再降兩個下來」。以下**不是逐字稿內容**，是依推論的：$\gamma\in C^{p-1}$，曲率用到二階導數，所以曲率 $\in C^{p-3}$；若 $p=3$ 則曲率連續。字幕的「$p-2$」可能是指相對於 $f$ 再降兩階前後說法不一，待確認。

【講義補充】講義另有：船在湖面直行造成的漣漪，包絡線外是靜止水面、內是波濤；包絡面（單參數 $f=f_t=0$；雙參數 $f=f_u=f_v=0$），平滑性留作習題。

---

## 7. 一頁速查表

- **例 2**：$J_{u,v}=v-uxy$；在 $(1,1,\sqrt2,-\sqrt2)$ 為 $-2\sqrt2\ne0$ 可解且 $C^\infty$；在原點 $J=0$，消去得 $u^2=\frac{x+y}{xy}$，右邊在原點附近變號六次 ⇒ 不可解。
- **$C^p$ 的理由**：Cramer ⇒ $u_x=-\frac{\partial(f,g)/\partial(x,v)}{\partial(f,g)/\partial(u,v)}$，右邊由 $f,g$ 的一階偏導和 $u,v$ 組成，歸納。
- **單根平滑**：$P_x(x_0,t_0)\ne0$ ⇒ $x(t)\in C^p$；重根反例 $x^2+t$。
- **極小點平滑**：解 $f_x=f_y=0$，Jacobian = Hessian $>0$ ⇒ $(x(t),y(t))\in C^1$。
- **Lagrange**：$\nabla g\ne0$ ⇒ 隱函數解出一個變數，代入求導，與限制式求導聯立；$(1,y')$ 是非零解 ⇒ 行列式為 0 ⇒ $\nabla f=\lambda\nabla g$。雙條件要 $\nabla g,\nabla h$ 獨立，$\nabla f=\lambda_1\nabla g+\lambda_2\nabla h$。
- **包絡線**：$f=0$、$f_t=0$。$(x-2t)^2+y^2=t^2$ ⇒ $y=\pm\frac x{\sqrt3}$。

---

## 8. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 隱函數定理的其他應用、課程總結 | 第 64 集 |

---

## 附：本集一句話總結

> **隱函數定理的實戰：Jacobian 非零就能解、而且一樣光滑；Jacobian 為零時定理失敗，但要另想辦法（如 $u^2=\frac{x+y}{xy}$ 變號六次）才能說不能解。應用包括：多項式單根隨係數平滑變動、極小點隨參數平滑變動、Lagrange 乘子法的嚴格推導（$(1,y',\dots)$ 是非零解 ⇒ 行列式為 0），以及包絡線 $f=f_t=0$。**

---

## ⚠️ 待確認清單

1. [▶ 00:00](https://youtu.be/UZySNU_PB68?t=0) 開場說「算不出來」的是哪個習題、哪個積分。
2. [▶ 18:27](https://youtu.be/UZySNU_PB68?t=1107) $C^p$ 的論證需要歸納（推論），課堂 Q&A 沒有講完。
3. [▶ 1:25:44](https://youtu.be/UZySNU_PB68?t=5144) 由行列式為 0 推到 $\nabla f=\lambda_1\nabla g+\lambda_2\nabla h$ 的線性代數步驟（推論）。
4. [▶ 1:46:57](https://youtu.be/UZySNU_PB68?t=6417) 包絡線曲率的光滑度：字幕「$C^{p-2}$」vs 推論 $C^{p-3}$。
5. 上課日期：逐字稿和講義都沒寫。

---

*筆記依據陳金次教授「高等微積分」單元 63 錄影逐字稿（whisper large-v3-turbo，1:47:29）與講義 `62_講義_隱函數定理(1).pdf` 整理。*
