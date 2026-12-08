---
course: 高等微積分（臺大數學系，101 學年度）
episode: 31
lecture: 單元 31
date: 待補
video: https://youtu.be/30QPyUTJ7Jg
notes: 講義 `27_講義_正項級數(1).pdf`（第八章）§8.8.3 Remark（逐項積分、Maclaurin 級數、例 $\ln(1+x)$）、§8.9 Césaro 和與 Abel 和（8.9.1、8.9.2 例 1–6）、§8.9.3 加權平均（定理 8.15 諸權凋萎定理、定理 8.17、8.18 Abel limit theorem）、§8.10 附錄：複對數、§8.11 附錄：群論的誕生 pp. 25–33
---

# 第 31 集 · 單元 31：複指數、複對數函數；Cesàro 求和與 Abel 求和 [▶ 影片](https://youtu.be/30QPyUTJ7Jg)

← 上一集：[30](30-power-series.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[32](32-weighted-average-abel-theorem-uniqueness.md) →

> **課程**：高等微積分（Advanced Calculus），臺大數學系，NTU OCW 101 學年度 — 第 31 集
> **講者**：陳金次教授
> **來源**：YouTube 錄影逐字稿（1:53:00，whisper large-v3-turbo；開頭約 2 分半無講課內容）＋ 講義 `27_講義_正項級數(1).pdf` pp. 25–33
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【Q&A】` 學生提問與回答
> - `【講義補充】` 講義有、課堂沒講
> - `⚠️ 逐字稿缺字` 字幕聽錯；寫出原字幕和修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：「冪級數」聽成「密集數」，「Maclaurin series」聽成「馬卡拉林／麥克羅尼奇數／Mark Laurin／マーカーラン系列」，「Taylor series」聽成「開热系列」，「Abel」聽成「阿比爾／阿伯爾／阿肥爾／阿比歐／阿廟」，「Abel limit theorem」聽成「阿比爾的 Limiting」，「Cesàro」聽成「希薩羅／希萨罗／洗澡的／謝沙／奇薩洛」，「Galois」聽成「Galao／格拉奧」，「Galois theory」聽成「Galassieri／Galassia」，「Van Gogh」聽成「范古」，「École Polytechnique」聽成「Echo Polytech」，「交錯級數」聽成「教授極數」，「範圍（分寸）」：老師用「逾越了分寸」，字幕作「預約了分寸／超越了分寸」，「加權平均」聽成「家群平均／加全」，「諸權凋萎」聽成「珠泉雕尾／書全雕尾／諸權雕尾」，「複對數」聽成「互對數」，「principal value」照原字。以下一律用正確的字。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 逐項積分](#1-逐項積分)
- [2. 冪級數就是 Maclaurin 級數](#2-冪級數就是-maclaurin-級數)
- [3. $\ln2=1-\frac12+\frac13-\cdots$：逾越了分寸？](#3-ln21-frac12frac13-cdots逾越了分寸)
- [4. $\frac\pi4=1-\frac13+\frac15-\cdots$](#4-fracpi41-frac13frac15-cdots)
- [5. 故事：Abel 與 Galois](#5-故事abel-與-galois)
- [6. 複三角函數](#6-複三角函數)
- [7. 複對數](#7-複對數)
- [8. Cesàro 和](#8-cesàro-和)
- [9. Abel 和](#9-abel-和)
- [10. 加權平均與諸權凋萎定理](#10-加權平均與諸權凋萎定理)
- [11. 古典和 ⇒ Cesàro 和；古典和 ⇒ Abel 和](#11-古典和--cesàro-和古典和--abel-和)
- [12. 一頁速查表](#12-一頁速查表)
- [13. 與後續集數的連結](#13-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 講義 |
|---|---|---|
| 逐項積分、Maclaurin | [▶ 02:30](https://youtu.be/30QPyUTJ7Jg?t=150) | §8.8.3 Remark |
| $\ln2$、$\frac\pi4$ | [▶ 11:49](https://youtu.be/30QPyUTJ7Jg?t=709) | 例 1 |
| Abel、Galois 的故事 | [▶ 25:15](https://youtu.be/30QPyUTJ7Jg?t=1515) | §8.11 |
| 複三角、複對數 | [▶ 35:46](https://youtu.be/30QPyUTJ7Jg?t=2146) | §8.10 |
| Cesàro 和 | [▶ 57:30](https://youtu.be/30QPyUTJ7Jg?t=3450) | §8.9.1 |
| Abel 和 | [▶ 1:05:18](https://youtu.be/30QPyUTJ7Jg?t=3918) | §8.9.2 |
| 諸權凋萎定理 | [▶ 1:23:49](https://youtu.be/30QPyUTJ7Jg?t=5029) | §8.9.3 |
| 古典 ⇒ Cesàro、Abel | [▶ 1:34:52](https://youtu.be/30QPyUTJ7Jg?t=5692) | 定理 8.17、8.18 |

---

## 1. 逐項積分

[▶ 02:30](https://youtu.be/30QPyUTJ7Jg?t=150)

複習冪級數基本定理：係數開根號用 root test 得收斂半徑 $R$；圓內收斂，進來一點點均勻收斂，圓外發散（項無界），導數可以逐項求之。

**逐項積分** [▶ 03:43](https://youtu.be/30QPyUTJ7Jg?t=223)：$f(x)=\sum a_nx^n$，$|x|<R$，則
$$
\int_0^xf(t)\,dt=\sum_{n=0}^\infty\frac{a_n}{n+1}x^{n+1}.
$$
【口頭】複數的積分牽涉到 line integral，沒講，所以這裡用實數。

證明 [▶ 04:13](https://youtu.be/30QPyUTJ7Jg?t=253)：令 $g(x)=\sum\frac{a_n}{n+1}x^{n+1}$，收斂半徑和 $f$ 一樣是 $R$。逐項求導 $g'(x)=\sum a_nx^n=f(x)$（$|x|<R$）。微積分基本定理：$\int_0^xf(t)dt=g(x)-g(0)=g(x)$。 $\square$ [▶ 06:23](https://youtu.be/30QPyUTJ7Jg?t=383)

---

## 2. 冪級數就是 Maclaurin 級數

[▶ 06:56](https://youtu.be/30QPyUTJ7Jg?t=416)

$f(z)=a_0+a_1z+a_2z^2+\cdots$，收斂半徑 $R$。一直求導，收斂半徑不變：
$$
f'(z)=a_1+2a_2z+3a_3z^2+\cdots,\quad f''(z)=2!a_2+3\cdot2a_3z+4\cdot3a_4z^2+\cdots,\quad f^{(k)}(z)=k!a_k+\cdots
$$
令 $z=0$：$a_k=\frac{f^{(k)}(0)}{k!}$。代回去： [▶ 09:06](https://youtu.be/30QPyUTJ7Jg?t=546)
$$
f(z)=f(0)+f'(0)z+\frac{f''(0)}{2!}z^2+\cdots+\frac{f^{(k)}(0)}{k!}z^k+\cdots
$$
換句話說，任何函數如果能表成冪級數，這個冪級數本身就是它的 **Maclaurin 級數**（在 0 的 Taylor 級數）。 [▶ 10:24](https://youtu.be/30QPyUTJ7Jg?t=624)

【口頭】[▶ 12:19](https://youtu.be/30QPyUTJ7Jg?t=739) Mac 是「子孫」的意思：Maclaurin 是 Laurin 的子孫，MacArthur 是 Arthur 的子孫。

---

## 3. $\ln2=1-\frac12+\frac13-\cdots$：逾越了分寸？

[▶ 11:49](https://youtu.be/30QPyUTJ7Jg?t=709)

**例**：求 $\frac1{1+x}$ 的 Maclaurin 級數。不用去算 $f(0),f'(0),\dots$，直接用幾何級數展開： [▶ 12:49](https://youtu.be/30QPyUTJ7Jg?t=769)
$$
\frac1{1+x}=1-x+x^2-x^3+\cdots,\qquad|x|<1 .
$$
逐項積分 $0$ 到 $x$： [▶ 14:24](https://youtu.be/30QPyUTJ7Jg?t=864)
$$
\ln(1+x)=x-\frac{x^2}2+\frac{x^3}3-\frac{x^4}4+\cdots,\qquad|x|<1.\qquad(\star)
$$

**大膽令 $x=1$** [▶ 15:38](https://youtu.be/30QPyUTJ7Jg?t=938)：
$$
\ln2=1-\frac12+\frac13-\frac14+\cdots
$$
右邊是交錯級數，收斂；微積分裡都這樣做。【口頭】可是 $(\star)$ 只在 $|x|<1$ 成立，帶 $x=1$ 是**逾越了分寸**，這樣做法很危險。 [▶ 16:08](https://youtu.be/30QPyUTJ7Jg?t=968)

【口頭】[▶ 17:35](https://youtu.be/30QPyUTJ7Jg?t=1055) 雖然逾越了分寸，但離分寸不太遠，在分寸的邊緣——還好你沒把 $x=2$ 帶進去。在邊緣有一個 **Abel 定理**：如果 $x=1$ 帶進去級數收斂，且函數在 $x=1$ 連續，那就對了。這裡 $1-\frac12+\frac13-\cdots$ 收斂、$\ln(1+x)$ 在 $x=1$ 連續 ⇒ OK。

【口頭】[▶ 19:21](https://youtu.be/30QPyUTJ7Jg?t=1161) 微積分那是「瞎帶」。知道自己逾越了分寸，帶沒有關係；但要知道。

**Abel limit theorem（預告）** [▶ 20:47](https://youtu.be/30QPyUTJ7Jg?t=1247)：$f(x)=\sum a_nx^n$，收斂半徑 1。若 $\sum a_n$ 收斂，則 $\lim_{x\to1^-}f(x)=\sum a_n$。

---

## 4. $\frac\pi4=1-\frac13+\frac15-\cdots$

[▶ 22:14](https://youtu.be/30QPyUTJ7Jg?t=1334)

$$
\frac1{1+x^2}=1-x^2+x^4-x^6+\cdots,\qquad|x|<1 .
$$
兩邊積分 $0$ 到 $x$（收斂半徑不變）：
$$
\arctan x=x-\frac{x^3}3+\frac{x^5}5-\cdots
$$
$x=1$：右邊 $1-\frac13+\frac15-\frac17+\cdots$ 是遞減到 0 的交錯級數，收斂；左邊 $\arctan$ 連續。依 Abel 定理左右相等： [▶ 23:45](https://youtu.be/30QPyUTJ7Jg?t=1425)
$$
\frac\pi4=\arctan1=1-\frac13+\frac15-\frac17+\cdots
$$

> ⚠️ 逐字稿缺字：[▶ 22:45](https://youtu.be/30QPyUTJ7Jg?t=1365) 「這次等於e減x平方」→「$=1-x^2$」（「一」聽成「e」）。

---

## 5. 故事：Abel 與 Galois

[▶ 25:15](https://youtu.be/30QPyUTJ7Jg?t=1515)

【口頭】Abel 是挪威的國寶，19 世紀初的人，29 歲過世。19 歲寫論文證明五次方程式不能用公式解——二次、三次、四次都有公式，五次困擾了好幾百年。論文粗糙有瑕疵，但受到重視，熱心的教授送他去德國（柏林）、巴黎遊學；他沒去找當時的超級數學家 Gauss，回挪威時也沒帶回什麼豐盛成果，「就像國科會給你的評分不高」。在巴黎得了結核病，回去沒多久就過世。現在 Oslo 有他的雕像、故鄉有博物館，死後風光。 [▶ 26:51](https://youtu.be/30QPyUTJ7Jg?t=1611)

【口頭】[▶ 29:29](https://youtu.be/30QPyUTJ7Jg?t=1769) Galois 是悲劇的天才、不是體制內的天才：高中老師的推薦函說他把 energy 浪費在 negative 的事情上；考 École Polytechnique 沒考上，只好讀次一等的學校。法國大革命時代參加革命被抓，關了好幾個月；學校把他開除。論文寄給 Cauchy、Lagrange 都沒被接受（「東拉西扯，不是起承轉合」）。為一個女孩子和人決鬥，中槍身亡，臨終對哥哥說：「Don't cry, I need all my courage to die at the age of twenty.」墓碑也不見了。Galois theory 解決了三等分角、倍立方等困擾人類幾千年的古典幾何作圖問題。 [▶ 34:11](https://youtu.be/30QPyUTJ7Jg?t=2051)

> ⚠️ 待確認：[▶ 33:05](https://youtu.be/30QPyUTJ7Jg?t=1985) 逐字稿說「阿伯爾現在在瑞典是國寶，瑞典還發紙幣」，但前文與上一集都說 Abel 是挪威人；應為「挪威」口誤或字幕錯。

【講義補充】§8.11「附錄：群論的誕生」有 Galois 與 Abel 的完整介紹。

---

## 6. 複三角函數

[▶ 35:46](https://youtu.be/30QPyUTJ7Jg?t=2146)

**$e^z$ 的收斂半徑（root test 做一次）** [▶ 36:21](https://youtu.be/30QPyUTJ7Jg?t=2181)：$a_n=\frac1{n!}$。
$$
(n!)^2=(1\cdot n)(2\cdot(n-1))\cdots(n\cdot1)\ge n^n
$$
（每對相加都是 $n+1$；和固定時，兩數越偏離乘積越小，最小是 $1\cdot n$）⇒ $\sqrt[n]{n!}\ge\sqrt n\to\infty$ ⇒ $\frac1R=\lim\frac1{\sqrt[n]{n!}}=0$，$R=\infty$。所以 $e^z$ 處處收斂。 [▶ 39:11](https://youtu.be/30QPyUTJ7Jg?t=2351)

**定義** [▶ 39:51](https://youtu.be/30QPyUTJ7Jg?t=2391)：
$$
\cos z=1-\frac{z^2}{2!}+\frac{z^4}{4!}-\cdots,\qquad\sin z=z-\frac{z^3}{3!}+\frac{z^5}{5!}-\cdots
$$

【口頭】[▶ 41:15](https://youtu.be/30QPyUTJ7Jg?t=2475) 看 $\cos(iy)=1+\frac{y^2}{2!}+\frac{y^4}{4!}+\cdots\to\infty$（$y\to\infty$）：實的三角函數有界於 1，複的三角函數已經沒有這個性質。

【Q&A】[▶ 42:39](https://youtu.be/30QPyUTJ7Jg?t=2559) 學生指正 $\cos z$ 的項應該是 $z^2$、$z^4$（平方、四次方）；老師：「對，謝謝。」

逐項求導：$(\cos z)'=-\sin z$；可以 check $\sin(a+b)=\sin a\cos b+\cos a\sin b$ 對任何複數 $a,b$ 都成立。 [▶ 43:18](https://youtu.be/30QPyUTJ7Jg?t=2598)

---

## 7. 複對數

[▶ 44:35](https://youtu.be/30QPyUTJ7Jg?t=2675)

$e^z=e^{x+iy}=e^x(\cos y+i\sin y)$，$e^{z+2n\pi i}=e^z$：多對一，反函數不存在。 [▶ 45:11](https://youtu.be/30QPyUTJ7Jg?t=2711)

**限制定義域** [▶ 46:35](https://youtu.be/30QPyUTJ7Jg?t=2795)：$D=\{x+iy:-\pi<y<\pi\}$（開帶狀區域）。看 $w=e^z$ 怎麼映：

- **固定 $x$**：$L_x=\{x+iy:-\pi<y<\pi\}$（兩端點去掉）映到半徑 $e^x$ 的圓（扣掉負實軸上那一點）。 [▶ 48:09](https://youtu.be/30QPyUTJ7Jg?t=2889)
- **固定 $y$**：$L_y=\{x+iy:x\in\mathbb R\}$。$x\to-\infty$ 時 $e^x\to0$，$x\to\infty$ 時 $\to\infty$；映到幅角固定為 $y$ 的射線（原點拿掉）。 [▶ 49:12](https://youtu.be/30QPyUTJ7Jg?t=2952)

所以 $w=e^z$ 把 $D$ **一對一、onto** 映到 $\mathbb C-(-\infty,0]$（複數平面扣掉負實軸和原點），反函數存在。 [▶ 52:08](https://youtu.be/30QPyUTJ7Jg?t=3128)

**複對數** [▶ 53:08](https://youtu.be/30QPyUTJ7Jg?t=3188)：$z=\log w=x+iy$。由 $w=e^z$，$|w|=e^x$ ⇒ $x=\ln|w|$；$y=\arg w$。
$$
\log w=\ln|w|+i\arg w,\qquad-\pi<\arg w<\pi .
$$
這是**主值**（principal value）——就像三角函數，取一段才有反函數。 [▶ 55:16](https://youtu.be/30QPyUTJ7Jg?t=3316)

**例** [▶ 55:55](https://youtu.be/30QPyUTJ7Jg?t=3355)：$\log i=\ln1+i\frac\pi2=\frac{\pi i}2$；$i^i=e^{i\log i}=e^{-\pi/2}$。

【Q&A】[▶ 55:55](https://youtu.be/30QPyUTJ7Jg?t=3355) 有同學問 log 的底。老師：高中有以 10 為底的對數；進了大學的數學，凡是 log 都是自然對數，$\log$、$\ln$ 不再分別。

【講義補充】主值下有對數律 $\ln(w_1w_2)=\ln w_1+\ln w_2$（在 $-\pi<\arg<\pi$ 範圍內）；把值域平移可以得到另一分支（branch）。

---

## 8. Cesàro 和

[▶ 57:30](https://youtu.be/30QPyUTJ7Jg?t=3450)

觀察兩個發散級數：

- $1-1+1-1+\cdots$：部分和 $S_n=1,0,1,0,\dots$ 在 0、1 之間震盪——「蠻溫馴的」。 [▶ 58:00](https://youtu.be/30QPyUTJ7Jg?t=3480)
- $1-2+3-4+\cdots$：$S_n=1,-1,2,-2,3,-3,\dots$——「有點猛」。 [▶ 58:30](https://youtu.be/30QPyUTJ7Jg?t=3510)

【口頭】[▶ 59:42](https://youtu.be/30QPyUTJ7Jg?t=3582) 這兩個應該有所差別；早期很多數學家認為第一個應該收斂到 $\frac12$。要想一個辦法來分辨它們。

**定義（Cesàro 和）** [▶ 1:00:24](https://youtu.be/30QPyUTJ7Jg?t=3624)：令 $C_n=\frac{S_1+S_2+\cdots+S_n}n$（部分和的平均）。若 $\lim C_n=C$，稱級數在 Cesàro 意義下收斂到 $C$。

**例 1** [▶ 1:01:35](https://youtu.be/30QPyUTJ7Jg?t=3695)：$1-1+1-\cdots$，$S_n=1,0,1,0,\dots$，$C_n\to\frac12$ ⇒ Cesàro 和為 $\frac12$。

**例 2** [▶ 1:02:54](https://youtu.be/30QPyUTJ7Jg?t=3774)：$1-2+3-4+\cdots$，$C_{2n}=0$，$C_{2n+1}=\frac{n+1}{2n+1}\to\frac12$ ⇒ $\lim C_n$ 不存在，**Cesàro 不可求和**。

---

## 9. Abel 和

[▶ 1:05:18](https://youtu.be/30QPyUTJ7Jg?t=3918)

**定義（Abel 和）**：給定 $\sum a_n$，考慮 $f(x)=a_0+a_1x+a_2x^2+\cdots$（$|x|<1$）。若 $\lim_{x\to1^-}f(x)=A$ 存在，稱級數在 Abel 意義下收斂到 $A$。 [▶ 1:05:49](https://youtu.be/30QPyUTJ7Jg?t=3949)

**例 1** [▶ 1:08:02](https://youtu.be/30QPyUTJ7Jg?t=4082)：$1-1+1-\cdots$：$f(x)=1-x+x^2-\cdots=\frac1{1+x}\to\frac12$。

**例 2** [▶ 1:09:02](https://youtu.be/30QPyUTJ7Jg?t=4142)：$1-2+3-4+\cdots$（Cesàro 不可求和，古典也不可求和，第 $n$ 項不趨近 0）：$f(x)=1-2x+3x^2-\cdots$。積分 $\int_0^xf=x-x^2+x^3-\cdots=\frac x{1+x}$，求導：
$$
f(x)=\left(\frac x{1+x}\right)'=\frac1{(1+x)^2}\to\frac14 .
$$
Abel 和為 $\frac14$。 [▶ 1:11:12](https://youtu.be/30QPyUTJ7Jg?t=4272)

【Q&A】[▶ 1:10:35](https://youtu.be/30QPyUTJ7Jg?t=4235) 學生指出分母應是 $1+x$；老師：「對，$1+x$。」

**例 3（更壞的）** [▶ 1:11:45](https://youtu.be/30QPyUTJ7Jg?t=4305)：$1^2-2^2+3^2-4^2+\cdots$：$f(x)=1-2^2x+3^2x^2-\cdots$。$\int_0^xf=x-2x^2+3x^3-\cdots=x(1-2x+3x^2-\cdots)=\frac x{(1+x)^2}$，求導：
$$
f(x)=\frac1{(1+x)^2}-\frac{2x}{(1+x)^3}=\frac{1-x}{(1+x)^3}\to0 .
$$
Abel 和為 0。 [▶ 1:15:08](https://youtu.be/30QPyUTJ7Jg?t=4508)

【口頭】[▶ 1:15:39](https://youtu.be/30QPyUTJ7Jg?t=4539) 你說 Abel 太寬鬆，這種級數都讓它收斂？不過它們正負項的擺盪相當平均。讓它不平均試試看。

**例 6（不平均）** [▶ 1:19:07](https://youtu.be/30QPyUTJ7Jg?t=4747)：$1+1-1+1+1-1+\cdots$（兩個正號一個負號）。$|x|<1$ 時絕對收斂，次序怎麼擾亂都一樣，分組：
$$
f(x)=(1+x^3+x^6+\cdots)+(x+x^4+x^7+\cdots)-(x^2+x^5+x^8+\cdots)=\frac{1+x-x^2}{1-x^3}\to\infty .
$$
發散了。 [▶ 1:21:19](https://youtu.be/30QPyUTJ7Jg?t=4879)

【口頭】[▶ 1:21:50](https://youtu.be/30QPyUTJ7Jg?t=4910) $1^2-2^2+3^2-\cdots$ 項雖然很大，但部分和一下在上一下在下，拉扯很平均；一不平均，Abel 就不收斂了。

**結論預告** [▶ 1:22:21](https://youtu.be/30QPyUTJ7Jg?t=4941)：古典可求和 ⇒ Cesàro 可求和（值相同）⇒ Abel 可求和（值相同）。Abel 的概念最寬。

---

## 10. 加權平均與諸權凋萎定理

[▶ 1:23:49](https://youtu.be/30QPyUTJ7Jg?t=5029)

**平均**：$\frac{a_1+\cdots+a_n}n=\frac1na_1+\cdots+\frac1na_n$，大家的權重都一樣是 $\frac1n$。 [▶ 1:24:44](https://youtu.be/30QPyUTJ7Jg?t=5084)

**加權平均** [▶ 1:26:14](https://youtu.be/30QPyUTJ7Jg?t=5174)：$\alpha_i\ge0$，$\sum\alpha_i=1$，$\sum\alpha_ia_i$。

**權在變** [▶ 1:27:55](https://youtu.be/30QPyUTJ7Jg?t=5275)：$\alpha_i=\alpha_i(t)$，$\varphi(t)=\sum_{i=1}^n\alpha_i(t)a_i$。若 $\lim_{t\to t_0}\alpha_i(t)=0$（$i\ne k$），則 $\alpha_k(t)\to1$，$\lim_{t\to t_0}\varphi(t)=a_k$。【口頭】讀〈長恨歌〉：「三千寵愛在一身」——其他都打入冷宮，寵愛集中在第 $k$ 個，極限當然是 $a_k$。

**推廣到無窮（定理 8.15 諸權凋萎定理）** [▶ 1:30:07](https://youtu.be/30QPyUTJ7Jg?t=5407)：$\alpha_n(t)\ge0$，$t$ 在某區間（可以到無窮大），

- $\sum_{n=1}^\infty\alpha_n(t)=1$；
- 固定 $n$，$\lim_{t\to t_0}\alpha_n(t)=0$（**諸權凋萎**）；
- $\lim_{n\to\infty}a_n=a$，

則
$$
\lim_{t\to t_0}\sum_{n=1}^\infty\alpha_n(t)a_n=a .
$$

【口頭】[▶ 1:31:43](https://youtu.be/30QPyUTJ7Jg?t=5503) 固定 $n$ 每個權都凋萎，加起來卻是 1——權重匯到哪裡？**匯到無窮遠**。唐明皇的寵愛跑到天上的楊貴妃那裡，「他愛的是無窮遠那個地方」。所以答案是 $a$。證明下次。

> 以下**不是逐字稿內容**：證明想法：$\left|\sum\alpha_n(t)a_n-a\right|=\left|\sum\alpha_n(t)(a_n-a)\right|\le\sum_{n\le N}\alpha_n(t)|a_n-a|+\varepsilon$；固定 $N$，$t\to t_0$ 時前面有窮項 $\to0$。

---

## 11. 古典和 ⇒ Cesàro 和；古典和 ⇒ Abel 和

[▶ 1:34:52](https://youtu.be/30QPyUTJ7Jg?t=5692)

【口頭】講諸權凋萎就是要把剛才的結論推出來：這些求和其實都是一種加權平均。

**定理 8.17（古典和 ⇒ Cesàro 和）** [▶ 1:36:15](https://youtu.be/30QPyUTJ7Jg?t=5775)：$S_n\to S$ ⇒ $C_n\to S$。

$C_n=\frac1nS_1+\cdots+\frac1nS_n=\sum_k\alpha_k(n)S_k$，
$$
\alpha_k(n)=\begin{cases}\frac1n,&k\le n\\0,&k>n\end{cases}.
$$
$\sum_k\alpha_k(n)=1$；固定 $k$，$n\to\infty$ 時 $\alpha_k(n)\to0$（諸權凋萎）；$S_k\to S$（古典和）。依諸權凋萎定理 $\lim C_n=S$。【口頭】定理寫的是區間，離散情形也一樣——權重匯入無窮大。 [▶ 1:39:30](https://youtu.be/30QPyUTJ7Jg?t=5970)

**定理 8.18（Abel limit theorem：古典和 ⇒ Abel 和）** [▶ 1:40:49](https://youtu.be/30QPyUTJ7Jg?t=6049)：$\sum a_n=S$ ⇒ $\lim_{x\to1^-}\sum a_nx^n=S$。

**證明**：令 $S_0=a_0$，$S_n=a_0+\cdots+a_n$（index 整理過後的寫法）。 [▶ 1:45:52](https://youtu.be/30QPyUTJ7Jg?t=6352)

1. $a_n=S_n-S_{n-1}$ 代入： [▶ 1:46:22](https://youtu.be/30QPyUTJ7Jg?t=6382)
$$
f(x)=S_0+(S_1-S_0)x+(S_2-S_1)x^2+\cdots=(1-x)S_0+(x-x^2)S_1+(x^2-x^3)S_2+\cdots=\sum_{k=0}^\infty(1-x)x^kS_k .
$$
2. 令 $\alpha_k(x)=(1-x)x^k\ge0$： [▶ 1:49:00](https://youtu.be/30QPyUTJ7Jg?t=6540)
   - $\sum_k\alpha_k(x)=(1-x)\cdot\frac1{1-x}=1$；
   - 固定 $k$，$x\to1^-$ 時 $\alpha_k(x)\to0$（諸權凋萎）；
   - $S_k\to S$（古典和）。
3. 依諸權凋萎定理 $\lim_{x\to1^-}f(x)=S$。 $\square$ [▶ 1:51:19](https://youtu.be/30QPyUTJ7Jg?t=6679)

【口頭】[▶ 1:51:49](https://youtu.be/30QPyUTJ7Jg?t=6709) 剛才把 $x=1$ 帶進 $\ln(1+x)$ 的 Maclaurin 級數，需要一個保證——保證就是 Abel limit theorem：古典和 ⇒ Abel 和。下次再操作一次得 Cesàro 和 ⇒ Abel 和。

> ⚠️ 逐字稿缺字：[▶ 1:41:30](https://youtu.be/30QPyUTJ7Jg?t=6090)–[▶ 1:46:22](https://youtu.be/30QPyUTJ7Jg?t=6382) 老師對 $S_n$、$C_n$ 的下標從 0 還是 1 開始反覆修改（「這符號問題」「改一下 $N+1$」），以上採 $S_n=a_0+\cdots+a_n$ 的寫法。

---

## 12. 一頁速查表

- **逐項積分**：$\int_0^x\sum a_nt^n\,dt=\sum\frac{a_n}{n+1}x^{n+1}$（$g'=f$）。
- **冪級數 = Maclaurin**：$a_k=\frac{f^{(k)}(0)}{k!}$。$\ln(1+x)=x-\frac{x^2}2+\cdots$；$\arctan x=x-\frac{x^3}3+\cdots$。
- **Abel 定理** 讓 $x=1$ 合法：$\ln2=1-\frac12+\frac13-\cdots$，$\frac\pi4=1-\frac13+\frac15-\cdots$。
- **$e^z$ 處處收斂**：$(n!)^2\ge n^n$ ⇒ $\sqrt[n]{n!}\ge\sqrt n$。$\cos(iy)$ 無界。
- **複對數主值**：$e^z$ 把 $\{-\pi<\operatorname{Im}z<\pi\}$ 一對一映到 $\mathbb C-(-\infty,0]$，$\log w=\ln|w|+i\arg w$；$i^i=e^{-\pi/2}$。
- **Cesàro**：$C_n=\frac{S_1+\cdots+S_n}n$。$1-1+1-\cdots\to\frac12$；$1-2+3-\cdots$ 不可求和。
- **Abel**：$\lim_{x\to1^-}\sum a_nx^n$。$1-2+3-\cdots=\frac14$；$1^2-2^2+3^2-\cdots=0$；$1+1-1+1+1-1+\cdots$ 發散（不平均）。
- **諸權凋萎**：$\sum\alpha_n(t)=1$、每個 $\alpha_n(t)\to0$、$a_n\to a$ ⇒ $\sum\alpha_n(t)a_n\to a$。
- **古典 ⇒ Cesàro**：$\alpha_k(n)=\frac1n\mathbf 1_{k\le n}$。**古典 ⇒ Abel**：$f(x)=\sum(1-x)x^kS_k$。

---

## 13. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 諸權凋萎定理的證明、Cesàro ⇒ Abel | 第 32 集 |
| Abel 定理證 Cauchy product 定理 8.15（三個都收斂） | 第 32 集 |
| 冪級數唯一定理（解析函數） | 第 32 集 |
| 複變函數、Cauchy 定理 | 大三複變（課外） |

---

## 附：本集一句話總結

> **冪級數可以逐項積分，且就是它的 Maclaurin 級數；把 $x=1$ 帶進 $\ln(1+x)$、$\arctan x$ 的展開式是「逾越分寸」，要靠 Abel 定理背書；而古典和、Cesàro 和、Abel 和其實都是部分和的加權平均——只要「諸權凋萎、權匯無窮」，極限就留在原來的和上，所以三者一個比一個寬。**

---

## ⚠️ 待確認清單

1. [▶ 33:05](https://youtu.be/30QPyUTJ7Jg?t=1985) 「Abel 在瑞典是國寶、瑞典發行紙幣」——應為挪威？
2. 上課日期：逐字稿和講義都沒寫。

---

*筆記依據陳金次教授「高等微積分」單元 31 錄影逐字稿（whisper large-v3-turbo，1:53:00）與講義 `27_講義_正項級數(1).pdf` 整理。*
