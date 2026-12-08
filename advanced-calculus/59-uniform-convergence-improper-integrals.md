---
course: 高等微積分（臺大數學系，101 學年度）
episode: 59
lecture: 單元 59
date: 待補
video: https://youtu.be/7ZohYgClYcE
notes: 講義 `58_講義_微分與積分的變換 (可控型)(1).pdf`（第十四章）§14.2 例 2 的連續性論證複習、§14.3 瑕積分－不可控型（定義 14-3 瑕積分均勻收斂、定理 14-3 及證明、例 1 ∫cos xt/(t²+1)dt）
---

# 第 59 集 · 單元 59：瑕積分的均勻收斂（不可控型） [▶ 影片](https://youtu.be/7ZohYgClYcE)

← 上一集：[58](58-differentiation-under-integral.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[60](60-inverse-function-theorem-intro.md) →

> **課程**：高等微積分（Advanced Calculus），臺大數學系，NTU OCW 101 學年度 — 第 59 集
> **講者**：陳金次教授
> **來源**：YouTube 錄影逐字稿（1:33:48，whisper large-v3-turbo）＋ 講義 `58_講義_微分與積分的變換 (可控型)(1).pdf` §14.2–14.3
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【Q&A】` 學生提問與回答
> - `【講義補充】` 講義有、課堂沒講
> - `⚠️ 逐字稿缺字` 字幕聽錯；寫出原字幕和修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：「瑕積分」聽成「霞積分／假計分／下積溫」，「控制函數」照用，「$L^1$ function」聽成「L1方形」，「integration by parts」照用，「arctan」聽成「Arctanin／Octanin」，「均勻收斂」聽成「均勻收念／靜雲受孽」，「compact」聽成「compat／combat」，「$\xi$」聽成「可惜／Kc」，「dominate」聽成「Dominion」，「微積分基本定理」聽成「微均勻基本力／維京基本領」，「Stone–Weierstrass」聽成「Stone-Wrested-Wrested」，「algebra」聽成「Archivar」，「常數函數」聽成「長函數／長氨函數」，「微分方程」聽成「微音方程／違反方式」，「留數定理」聽成「流速定理」，「複變函數」聽成「互變難處」，「功力」聽成「頂功夫」。逐字稿中「片局長」「2 3 4 3 4 5…」「似乎讲ト 试试 字幕和字幕使用…」「优优独播剧场」是字幕雜訊，略去。以下一律用正確的字。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 複習：∫sin t/t 為什麼不能直接代 0](#1-複習sin-tt-為什麼不能直接代-0)
- [2. 找不到控制函數的例子](#2-找不到控制函數的例子)
- [3. 瑕積分的均勻收斂](#3-瑕積分的均勻收斂)
- [4. 定理 14-3](#4-定理-14-3)
- [5. 為什麼原來的證法行不通](#5-為什麼原來的證法行不通)
- [6. 定理 14-3 的證明：陸路不通走水路](#6-定理-14-3-的證明陸路不通走水路)
- [7. 例 1：∫cos xt/(t²+1) dt 可以微分進去](#7-例-1cos-xtt1-dt-可以微分進去)
- [8. 一頁速查表](#8-一頁速查表)
- [9. 與後續集數的連結](#9-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 講義 |
|---|---|---|
| 可控型複習 | [▶ 00:00](https://youtu.be/7ZohYgClYcE?t=0) | 定理 14-2 |
| $\varphi$ 在 0 連續 | [▶ 03:08](https://youtu.be/7ZohYgClYcE?t=188) | §14.2 例 2 |
| 找不到 $g$ | [▶ 32:07](https://youtu.be/7ZohYgClYcE?t=1927) | §14.3 |
| 均勻收斂定義 | [▶ 37:47](https://youtu.be/7ZohYgClYcE?t=2267) | 定義 14-3 |
| 定理 14-3 | [▶ 42:03](https://youtu.be/7ZohYgClYcE?t=2523) | 定理 14-3 |
| 證明 | [▶ 48:03](https://youtu.be/7ZohYgClYcE?t=2883) | 分析 1–5 |
| 例 1 | [▶ 1:10:01](https://youtu.be/7ZohYgClYcE?t=4201) | 例 1 |

---

## 1. 複習：∫sin t/t 為什麼不能直接代 0

[▶ 00:00](https://youtu.be/7ZohYgClYcE?t=0)

複習：$f,f_x$ 在 $[a,b]\times[c,d]$ 上連續就可以微分進去；瑕積分則要控制函數 $|f_x|\le g(y)$、$\int g<\infty$（$g$ 是 $L^1$ 函數）。 [▶ 02:04](https://youtu.be/7ZohYgClYcE?t=124)

【口頭】[▶ 03:08](https://youtu.be/7ZohYgClYcE?t=188) 上次有同學問為什麼不能把 0 代進去，回去有沒有弄清楚？

**複習** [▶ 03:39](https://youtu.be/7ZohYgClYcE?t=219)：$\varphi(x)=\int_0^\infty e^{-xt}\frac{\sin t}t\,dt$，$|f_x|=|e^{-xt}\sin t|\le e^{-xt}$，$\int_0^\infty e^{-xt}dt=\frac1x$ 只在 $x>0$ 有限。所以只能在 $x\ge a>0$ 上微分進去：$\varphi(x)=\frac\pi2-\tan^{-1}x$，**$x>0$**。 [▶ 07:26](https://youtu.be/7ZohYgClYcE?t=446)

**不能直接令 $x=0$**，必須證明 $\varphi$ 在 0 連續——這逃不了。 [▶ 09:34](https://youtu.be/7ZohYgClYcE?t=574)

【口頭】[▶ 11:39](https://youtu.be/7ZohYgClYcE?t=699) 很多人做到這裡直接代 0，包括有些高等微積分的書，「大概寫到那裡太累了吧」。

**再整理一次脈絡**（因為同學不曉得黑板上為什麼要這樣做）[▶ 21:18](https://youtu.be/7ZohYgClYcE?t=1278)：

1. $a_n=\int_{(n-1)\pi}^{n\pi}\frac{|\sin t|}t\,dt$，$\frac2{n\pi}<a_n<\frac2{(n-1)\pi}$，遞減到 0。 [▶ 14:04](https://youtu.be/7ZohYgClYcE?t=844)
2. $e^{-xt}\frac1t\le\frac1t$，所以 $b_n(x)=\int_{(n-1)\pi}^{n\pi}e^{-xt}\frac{|\sin t|}t\,dt\le a_n$，也遞減到 0。 [▶ 17:34](https://youtu.be/7ZohYgClYcE?t=1054)
3. 尾巴是交錯級數，小於首項： [▶ 19:41](https://youtu.be/7ZohYgClYcE?t=1181)
$$
\left|\int_{N\pi}^\infty e^{-xt}\frac{\sin t}t\,dt\right|\le b_{N+1}(x)\le a_{N+1}<\frac\varepsilon3,\qquad\left|\int_{N\pi}^\infty\frac{\sin t}t\,dt\right|\le a_{N+1}<\frac\varepsilon3 .
$$
   兩個尾巴被控制住，$N$ 與 $x$ 無關。 [▶ 23:26](https://youtu.be/7ZohYgClYcE?t=1406)
4. 前段在 compact 集 $[0,b]\times[0,N\pi]$ 上，$f(x,t)=e^{-xt}\frac{\sin t}t$ 均勻連續：$|x|<\delta$ ⇒ $|f(x,t)-f(0,t)|<\frac\varepsilon{3N\pi}$。 [▶ 26:16](https://youtu.be/7ZohYgClYcE?t=1576)
5. 合起來 $|\varphi(x)-\varphi(0)|<\varepsilon$。 [▶ 30:31](https://youtu.be/7ZohYgClYcE?t=1831)

【口頭】[▶ 25:43](https://youtu.be/7ZohYgClYcE?t=1543) 上學期介紹 compact 時特別強調：沒有 compact，近代數學要「當機」——很多 $\varepsilon$-$\delta$ 沒辦法操作。

【口頭】[▶ 31:01](https://youtu.be/7ZohYgClYcE?t=1861) 這個地方能清晰知道自己在幹什麼，分析學就有火候了；做到那裡就把 0 代進去，還是「霧裡看花」。整個問題最難的就是證 $\varphi$ 在 0 連續，其他用 dominate、pass limit 就出來了。

---

## 2. 找不到控制函數的例子

[▶ 32:07](https://youtu.be/7ZohYgClYcE?t=1927)

$$
\varphi(x)=\int_0^\infty\frac{\cos xt}{t^2+1}\,dt,\qquad x\ge0 .
$$
能不能 $\varphi'(x)=\int_0^\infty\frac{-t\sin xt}{t^2+1}\,dt$？ [▶ 34:36](https://youtu.be/7ZohYgClYcE?t=2076)

$|f_x|=\left|\frac{t\sin xt}{t^2+1}\right|\le\frac t{t^2+1}$，但 [▶ 35:42](https://youtu.be/7ZohYgClYcE?t=2142)
$$
\int_0^\infty\frac t{t^2+1}\,dt=\frac12\log(t^2+1)\Big|_0^\infty=\infty .
$$
控制不住，定理 14-2 失敗了。那到底能不能 pass 進去？引進新觀念。 [▶ 37:14](https://youtu.be/7ZohYgClYcE?t=2234)

---

## 3. 瑕積分的均勻收斂

[▶ 37:47](https://youtu.be/7ZohYgClYcE?t=2267)

$f$ 在 $[a,b]\times[0,\infty)$ 上連續，固定 $x$ 時 $\int_0^\infty f(x,y)\,dy$ 存在：給 $\varepsilon$，存在 $N$（**依賴 $x$**），尾巴 $\left|\int_N^\infty f(x,y)\,dy\right|<\varepsilon$。不同 $x$ 需要的 $N$ 各異。 [▶ 38:57](https://youtu.be/7ZohYgClYcE?t=2337)

**定義 14-3** [▶ 39:57](https://youtu.be/7ZohYgClYcE?t=2397)：若存在與 $x$ 無關的 $N$，使
$$
\left|\int_N^\infty f(x,y)\,dy\right|<\varepsilon\qquad\forall x\in I,
$$
稱瑕積分 $\int_0^\infty f(x,y)\,dy$ 在 $I$ 上**均勻收斂**。（$I$ 不一定要 compact。） [▶ 41:27](https://youtu.be/7ZohYgClYcE?t=2487)

**有控制函數 ⇒ 均勻收斂** [▶ 43:53](https://youtu.be/7ZohYgClYcE?t=2633)：$|f|\le g(y)$、$\int g<\infty$ ⇒ 取 $N$ 使 $\int_N^\infty g<\varepsilon$，則 $\left|\int_N^\infty f\right|\le\int_N^\infty g<\varepsilon$ 對所有 $x$。所以可控型是均勻收斂型的特殊情形。 [▶ 45:27](https://youtu.be/7ZohYgClYcE?t=2727)

---

## 4. 定理 14-3

[▶ 42:03](https://youtu.be/7ZohYgClYcE?t=2523)

【口頭】這一章只有三個定理。前一個是可控（找得到 $L^1$ 函數 $g$ 控制）；現在找不到，但定理還是對。

**定理 14-3** [▶ 42:33](https://youtu.be/7ZohYgClYcE?t=2553)：$f$、$f_x$ 在 $[a,b]\times[0,\infty)$ 上連續，$\int_0^\infty f_x(x,y)\,dy$ 在 $[a,b]$ 上均勻收斂 ⇒
$$
\frac d{dx}\int_0^\infty f(x,y)\,dy=\int_0^\infty f_x(x,y)\,dy\qquad\forall x\in[a,b].
$$

> ⚠️ 逐字稿缺字：[▶ 48:03](https://youtu.be/7ZohYgClYcE?t=2883) 老師更正：定義裡寫成 $\int_0^\infty$ 的地方應為尾巴 $\int_N^\infty$。

---

## 5. 為什麼原來的證法行不通

[▶ 52:11](https://youtu.be/7ZohYgClYcE?t=3131)

定理 14-2 的證明裡：
$$
\frac{\varphi(x+\Delta x)-\varphi(x)}{\Delta x}=\int_0^\infty f_x(\xi(y),y)\,dy,
$$
$\xi$ 隨 $y$ 變。 [▶ 53:19](https://youtu.be/7ZohYgClYcE?t=3199) 控制函數的好處是「不管你在哪裡」都有 $|f_x(\xi(y),y)|\le g(y)$，所以尾巴 $\le\int_N^\infty g$。 [▶ 55:43](https://youtu.be/7ZohYgClYcE?t=3343)

均勻收斂只保證：**固定** $x$，沿著鉛直線 $x=$ 常數積分的尾巴小——「它是直線的，不准你在那邊拐彎抹角、擺盪」。而 $\xi(y)$ 是一條彎來彎去的曲線，所以原來的方法行不通。 [▶ 57:35](https://youtu.be/7ZohYgClYcE?t=3455)

【口頭】[▶ 58:44](https://youtu.be/7ZohYgClYcE?t=3524) 數學家別的能力沒有，拐彎抹角的能力都蠻強的：陸路行不通就走水路，水路行不通還有飛機可以坐。

---

## 6. 定理 14-3 的證明：陸路不通走水路

[▶ 59:49](https://youtu.be/7ZohYgClYcE?t=3589)

令 $\varphi(x)=\int_0^\infty f(x,y)\,dy$，$\psi(x)=\int_0^\infty f_x(x,y)\,dy$，要證 $\varphi'=\psi$。

1. 均勻收斂 ⇔ $\int_0^Nf_x(x,y)\,dy\rightrightarrows\psi(x)$（$N\to\infty$）on $[a,b]$。 [▶ 49:16](https://youtu.be/7ZohYgClYcE?t=2956)
2. 固定 $x_0\in[a,b]$。在閉區間 $[x_0,x]$ 上，均勻收斂的函數列積分可以 pass limit（定理 13-2；如果是 $[0,\infty)$ 就不行）： [▶ 1:00:52](https://youtu.be/7ZohYgClYcE?t=3652)
$$
\lim_{N\to\infty}\int_{x_0}^x\left(\int_0^Nf_x(t,y)\,dy\right)dt=\int_{x_0}^x\psi(t)\,dt .\qquad(*)
$$
3. 看 $(*)$ 左邊的框框：$[x_0,x]\times[0,N]$ 是 compact，由定理 14-1 微分號可以拿出來，再用微積分基本定理： [▶ 1:03:39](https://youtu.be/7ZohYgClYcE?t=3819)
$$
\int_{x_0}^x\frac d{dt}\left(\int_0^Nf(t,y)\,dy\right)dt=\int_0^Nf(x,y)\,dy-\int_0^Nf(x_0,y)\,dy .
$$
4. 令 $N\to\infty$：$\varphi(x)-\varphi(x_0)=\int_{x_0}^x\psi(t)\,dt$。 [▶ 1:07:03](https://youtu.be/7ZohYgClYcE?t=4023)
5. 兩邊對 $x$ 求導（$\psi$ 是連續函數的均勻極限，連續）：$\varphi'(x)=\psi(x)$。 [▶ 1:08:19](https://youtu.be/7ZohYgClYcE?t=4099)

【口頭】[▶ 1:08:53](https://youtu.be/7ZohYgClYcE?t=4133) 這個不同的處理直接用微積分基本定理：關鍵是均勻收斂讓 limit 可以 pass 進來；在 compact 上微分號可以拿出來，碰到積分就抵消，兩邊求導就出來了。

【口頭】[▶ 1:05:22](https://youtu.be/7ZohYgClYcE?t=3922) 學生指出板書的筆誤，老師說看自己教學錄影時發現錯誤很多，「真的是對不起你們」——因為不喜歡拿著紙在那邊抄，基本功還要再加強。

**更正 Stone–Weierstrass 的 algebra 定義** [▶ 46:03](https://youtu.be/7ZohYgClYcE?t=2763)：上次寫 algebra 的條件時漏了「**常數函數 1 要在 $\mathcal A$ 裡**」（連同 $cf\in\mathcal A$，所有常數函數都在裡面）；證明裡需要它包含一切常數函數。（第 56 集筆記依講義已列出這一條。）

---

## 7. 例 1：∫cos xt/(t²+1) dt 可以微分進去

[▶ 1:10:01](https://youtu.be/7ZohYgClYcE?t=4201)

【口頭】控制函數通常比較簡單；找不到時，就要想辦法看它是不是均勻收斂。 [▶ 1:12:56](https://youtu.be/7ZohYgClYcE?t=4376)

設 $x\in[a,b]$，$a>0$。看 $h(x,t)=\frac{t\sin xt}{t^2+1}$。 [▶ 1:13:26](https://youtu.be/7ZohYgClYcE?t=4406)

1. $y=\frac t{t^2+1}$：$y'=\frac{1-t^2}{(t^2+1)^2}$，在 $t=1$ 取最大值 $\frac12$，$t>1$ 遞減到 0。 [▶ 1:14:36](https://youtu.be/7ZohYgClYcE?t=4476)
2. $\sin xt=0$ ⇔ $t=t_n=\frac{n\pi}x$。令 $\alpha_n(x)=\int_{t_{n-1}}^{t_n}\frac t{t^2+1}|\sin xt|\,dt$。 [▶ 1:15:40](https://youtu.be/7ZohYgClYcE?t=4540) 因 $\int_{t_{n-1}}^{t_n}|\sin xt|\,dt=\frac2x$，在遞減段 [▶ 1:19:16](https://youtu.be/7ZohYgClYcE?t=4756)
$$
\frac{t_n}{t_n^2+1}\cdot\frac2x<\alpha_n(x)<\frac{t_{n-1}}{t_{n-1}^2+1}\cdot\frac2x ,
$$
   所以 $\alpha_n(x)$ 遞減到 0（$x$ 固定）。
3. 尾巴是交錯級數： [▶ 1:25:34](https://youtu.be/7ZohYgClYcE?t=5134)
$$
\left|\int_{t_N}^\infty h(x,t)\,dt\right|\le\alpha_{N+1}(x).
$$
4. 要一個與 $x$ 無關的上界，再令它 $\to0$ ⇒ 均勻收斂 ⇒ 由定理 14-3，$\varphi'(x)=-\int_0^\infty\frac{t\sin xt}{t^2+1}\,dt$，$x\in[a,b]$。 [▶ 1:27:53](https://youtu.be/7ZohYgClYcE?t=5273)

> ⚠️ 逐字稿缺字：[▶ 1:16:53](https://youtu.be/7ZohYgClYcE?t=4613) 學生提醒 $y'$ 分子是 $1-t^2$ 不是 $t^2-1$；[▶ 1:22:11](https://youtu.be/7ZohYgClYcE?t=4931) 學生又提醒 $t_n=\frac{n\pi}x$ 而不是 $n\pi x$（老師：「這毛病改不過來」）。

> ⚠️ 待確認：[▶ 1:21:34](https://youtu.be/7ZohYgClYcE?t=4894)–[▶ 1:24:22](https://youtu.be/7ZohYgClYcE?t=5062) 老師（和講義）用 $\frac{2n\pi x}{(n\pi)^2+x^2}<\frac{2n\pi a}{(n\pi)^2+a^2}$（$x\ge a$）得到與 $x$ 無關的上界。以下**不是逐字稿內容**，是依函數單調性推論的：$\frac{2n\pi x}{(n\pi)^2+x^2}$ 在 $0<x<n\pi$ 上是**遞增**的，所以 $x\ge a$ 時它 $\ge$（而非 $\le$）$a$ 處的值；與 $x$ 無關的上界應改用右端點 $b$（$x\le b$ ⇒ 值 $\le\frac{2n\pi b}{(n\pi)^2+b^2}\to0$）。結論（在 $[a,b]$ 上均勻收斂）不變。[▶ 1:30:07](https://youtu.be/7ZohYgClYcE?t=5407) 學生也就這個不等號提出疑問，老師的回答在字幕中不清楚。

**下次** [▶ 1:28:54](https://youtu.be/7ZohYgClYcE?t=5334)：求 $\int_0^\infty\frac{\cos xt}{t^2+1}\,dt$。要微分兩次：第一次 $\frac t{t^2+1}$… 可以用均勻收斂（本例）；化成微分方程，再處理常數、$x\to0$ 的連續性。【口頭】用複變的留數定理比較直接，不需要這樣做。 [▶ 1:32:47](https://youtu.be/7ZohYgClYcE?t=5567)

> ⚠️ 逐字稿缺字：[▶ 1:32:47](https://youtu.be/7ZohYgClYcE?t=5567) 字幕說第一次微分「可以被 $\frac1{t^2+1}$ dominate」，但第一次微分得到的是 $\frac{t\sin xt}{t^2+1}$，正是本例控制不住、需要均勻收斂的情形。逐字稿此處說法前後不一，待下集核對。

---

## 8. 一頁速查表

- **可控型（定理 14-2）**：$|f_x|\le g(y)$、$\int g<\infty$ ⇒ 可微分進去。
- **連續性不可省**：$\varphi(x)=\int e^{-xt}\frac{\sin t}t$ 只在 $x>0$ 有控制；$\varphi(0)$ 要靠交錯級數尾巴（$\le a_{N+1}$，與 $x$ 無關）+ compact 均勻連續。
- **瑕積分均勻收斂（定義 14-3）**：$\left|\int_N^\infty f(x,y)dy\right|<\varepsilon$ $\forall x$，$N$ 與 $x$ 無關。可控 ⇒ 均勻收斂。
- **定理 14-3**：$f,f_x$ 連續，$\int_0^\infty f_x$ 均勻收斂 ⇒ $\varphi'=\int f_x$。關鍵：$\int_{x_0}^x\int_0^Nf_x\,dy\,dt=\int_0^Nf(x,y)dy-\int_0^Nf(x_0,y)dy$，$N\to\infty$ 時左邊 pass limit（均勻收斂、閉區間），再求導。
- **例**：$\int_0^\infty\frac{t}{t^2+1}=\infty$ 控制不住；$\frac{t\sin xt}{t^2+1}$ 以 $t_n=\frac{n\pi}x$ 分段成交錯級數，在 $[a,b]$（$a>0$）上均勻收斂。

---

## 9. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| $\int_0^\infty\frac{\cos xt}{t^2+1}dt$ 的求值（微分兩次、ODE） | 第 60 集 |
| 交換積分順序（瑕積分） | 第 60–61 集 |

---

## 附：本集一句話總結

> **控制函數找不到時（如 $\frac{t\sin xt}{t^2+1}$），改要求 $f_x$ 的瑕積分「均勻收斂」（尾巴的 $N$ 與 $x$ 無關）；原來的均值定理證法因 $\xi(y)$ 會擺盪而失效，改走「水路」：先在 $[x_0,x]$ 上積分、用均勻收斂 pass limit，再用微積分基本定理求導。同時再強調：$\int\frac{\sin t}t=\frac\pi2$ 必須證 $\varphi$ 在 0 連續，不能直接代 0。**

---

## ⚠️ 待確認清單

1. [▶ 1:21:34](https://youtu.be/7ZohYgClYcE?t=4894) 例 1 中與 $x$ 無關的上界：老師與講義用 $a$，依單調性應用 $b$（推論）。
2. [▶ 1:32:47](https://youtu.be/7ZohYgClYcE?t=5567) 「第一次微分可 dominate」的說法與本例矛盾，待第 60 集核對。
3. 上課日期：逐字稿和講義都沒寫。

---

*筆記依據陳金次教授「高等微積分」單元 59 錄影逐字稿（whisper large-v3-turbo，1:33:48）與講義 `58_講義_微分與積分的變換 (可控型)(1).pdf` 整理。*
