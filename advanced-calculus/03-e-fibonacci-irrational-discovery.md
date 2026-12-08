---
course: 高等微積分（臺大數學系，101 學年度）
episode: 3
lecture: 單元 3
date: 待補
video: https://youtu.be/-N1AvAO3lPA
notes: 講義 `1_講義_數學的本質.pdf` §8「實數完備性與極限」pp. 18–20、「第一章 範例與習題」pp. 23–25；`4_講義_實數的建構.pdf` §2.1「無理數的發現」pp. 1–3
---

# 第 3 集 · 單元 3：完備性與極限（$e$、黃金分割）、無理數的發現 [▶ 影片](https://youtu.be/-N1AvAO3lPA)

← 上一集：[02](02-nested-intervals-ivt-bolzano-weierstrass.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[04](04-construction-of-reals.md) →

> **課程**：高等微積分（Advanced Calculus），臺大數學系，NTU OCW 101 學年度 — 第 3 集
> **講者**：陳金次教授
> **來源**：YouTube 錄影逐字稿（1:31:50，whisper large-v3-turbo）＋ 講義 `1_講義_數學的本質.pdf` pp. 18–25、`4_講義_實數的建構.pdf` pp. 1–3
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【講義補充】` 講義有、課堂沒講
> - `⚠️ 逐字稿缺字` 字幕聽錯；寫出原字幕和修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：「$e$」常被聽成「1」或「E」（例：「這個 1 是怎麼來的」「1 是等於 Limit」都是 $e$），「實數」聽成「時數／十字／實質／尺數」，「遞增」聽成「地增／逆增」，「黃金分割」聽成「黃金鳳哥／黃金昏歌／黃俊鋒歌」，「Fibonacci」聽成「Hibonacci／科夫納奇」，「共度」聽成「共渡」，「量盡」聽成「涼鏡／量緊／量解」，「習題」聽成「CD／C題」。以下一律用正確的字。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 開場：習慣會蒙蔽人](#1-開場習慣會蒙蔽人)
- [2. $e$ 的誕生](#2-e-的誕生)
  - [2.1 從 $f'=f$ 到 $\lim_{h\to0}(1+h)^{1/h}$](#21-從-ff-到-lim_h01h1h)
  - [2.2 $\left(1+\frac1n\right)^n$ 遞增、有界](#22-left1frac1nrightn-遞增有界)
  - [2.3 從自然數到實數（習題）](#23-從自然數到實數習題)
  - [2.4 $e=\sum_{k=0}^{\infty}\frac{1}{k!}$](#24-esum_k0inftyfrac1k)
- [3. Fibonacci 數列與黃金分割](#3-fibonacci-數列與黃金分割)
- [4. 第一章的收尾](#4-第一章的收尾)
- [5. 第二章開始：長方形面積公式](#5-第二章開始長方形面積公式)
- [6. Pythagoras 學派與共度](#6-pythagoras-學派與共度)
- [7. 正五邊形：邊長和對角線不能共度](#7-正五邊形邊長和對角線不能共度)
- [8. 一頁速查表](#8-一頁速查表)
- [9. 與後續集數的連結](#9-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 講義 |
|---|---|---|
| 開場：虛數、習慣 | [▶ 00:00](https://youtu.be/-N1AvAO3lPA?t=0) | — |
| $e$ 的誕生、$e=\sum\frac1{k!}$ | [▶ 06:45](https://youtu.be/-N1AvAO3lPA?t=405) | 第一章 §8 pp. 18–20；範例 1 p. 23 |
| Fibonacci 與黃金分割 | [▶ 40:26](https://youtu.be/-N1AvAO3lPA?t=2426) | 範例 2 pp. 24–25 |
| 第二章：長方形面積、Pythagoras、無理數的發現 | [▶ 1:04:43](https://youtu.be/-N1AvAO3lPA?t=3883) | 第二章 §2.1 pp. 1–3 |

前半是第一章的收尾：再舉兩個「靠**實數完備性**才能確定極限存在」的例子。後半進入第二章「實數的建構」，從無理數的發現講起。

---

## 1. 開場：習慣會蒙蔽人

[▶ 00:00](https://youtu.be/-N1AvAO3lPA?t=0)

【口頭】（濃縮）上次講虛數，還是有同學覺得「$i$ 很不實在」。老師說那是太習慣看得到的世界。

- 老師四歲多第一次在中山北路看到洋人騎馬，以為是「大猴子騎在馬上」，後來才發現對方舉止和我們一樣。
- 一篇古文：讀書人的書房泥土地中間踩出一塊凸起，他把它剷平後，每次走到那裡反而覺得「陷下去」。其實那裡是平的。

重點：**習慣會蒙蔽人**。數學在理性世界裡運作；定義了圓、$\sqrt2$、$i$ 之後，現實世界裡就沒有它們了，但透過它們可以落實到現實（機翼設計、極小曲面：把線圈從肥皂水裡拿出來形成的曲面）。

---

## 2. $e$ 的誕生

### 2.1 從 $f'=f$ 到 $\lim_{h\to0}(1+h)^{1/h}$

[▶ 07:17](https://youtu.be/-N1AvAO3lPA?t=437)

自然界很多量的**變化率和現有量成正比**：細菌的成長、放射性元素的衰變、複利。 [▶ 08:27](https://youtu.be/-N1AvAO3lPA?t=507) 以 $x$ 表時間、$f(x)$ 表現有量，則 [▶ 10:30](https://youtu.be/-N1AvAO3lPA?t=630)

$$
f'(x)\propto f(x),\quad\text{即}\quad f'(x)=k\,f(x),\ k\text{ 為常數}.
$$

先看最簡單的 $k=1$：$f'(x)=f(x)$。多項式、三角函數或它們的組合都不可能滿足。 [▶ 11:35](https://youtu.be/-N1AvAO3lPA?t=695)

**試 $f(x)=a^x$** [▶ 12:05](https://youtu.be/-N1AvAO3lPA?t=725)：代入 $\lim_{h\to0}\frac{f(x+h)-f(x)}{h}=f(x)$，

$$
\lim_{h\to0}\frac{a^{x+h}-a^x}{h}=a^x
\quad\Longleftrightarrow\quad
\lim_{h\to0}\frac{a^h-1}{h}=1 .
$$

**這樣的 $a$ 存在嗎？** 如果存在，$h$ 很小時 $\frac{a^h-1}{h}\approx 1$，也就是 $a^h\approx 1+h$，

$$
a\approx(1+h)^{1/h}\quad(h\text{ 很小}).
$$

所以問題變成：$\lim_{h\to0}(1+h)^{1/h}$ 存在嗎？ [▶ 14:25](https://youtu.be/-N1AvAO3lPA?t=865) 這不容易回答，先問簡單一點的：取 $h=\frac1n$，

$$
\lim_{n\to\infty}\left(1+\frac1n\right)^n\ \text{存在嗎？}
$$

### 2.2 $\left(1+\frac1n\right)^n$ 遞增、有界

[▶ 16:05](https://youtu.be/-N1AvAO3lPA?t=965)

令 $a_n=\left(1+\frac1n\right)^n$。【口頭】要證明一個數列的極限存在，（在這裡）唯一的辦法就是證明它**遞增且上方有界**，再由實數的完備性保證極限存在。

**二項式展開** [▶ 17:12](https://youtu.be/-N1AvAO3lPA?t=1032)：

$$
\begin{aligned}
a_n&=1+\binom{n}{1}\frac1n+\binom{n}{2}\frac1{n^2}+\binom{n}{3}\frac1{n^3}+\cdots+\binom{n}{n}\frac1{n^n}\\
&=1+1+\frac{1}{2!}\left(1-\frac1n\right)+\frac1{3!}\left(1-\frac1n\right)\left(1-\frac2n\right)+\cdots+\frac1{n!}\left(1-\frac1n\right)\cdots\left(1-\frac{n-1}n\right).
\end{aligned}
\tag{$*$}
$$

（第 $k$ 項：$\binom nk\frac1{n^k}=\frac{1}{k!}\cdot\frac{n(n-1)\cdots(n-k+1)}{n^k}=\frac1{k!}\left(1-\frac1n\right)\cdots\left(1-\frac{k-1}n\right)$。）

老師把 $(*)$ 叫做「**十大式**」。 [▶ 21:34](https://youtu.be/-N1AvAO3lPA?t=1294)

> ⚠️ 待確認：「十大式」是逐字稿的字，可能是老師給這個式子取的代號（例如「(*) 式」「星號式」被聽錯），無法確認。

**遞增** [▶ 19:22](https://youtu.be/-N1AvAO3lPA?t=1162)：$a_{n+1}$ 的展開有 $n+2$ 項，

$$
a_{n+1}=1+1+\frac1{2!}\left(1-\frac1{n+1}\right)+\frac1{3!}\left(1-\frac1{n+1}\right)\left(1-\frac2{n+1}\right)+\cdots .
$$

比較對應項：$\frac{i}{n+1}<\frac in$，所以 $1-\frac{i}{n+1}>1-\frac in$，$a_{n+1}$ 的每一項都比 $a_n$ 的對應項大，而且 $a_{n+1}$ 還多一項（正的）。故 $a_n<a_{n+1}$。

**上方有界** [▶ 22:04](https://youtu.be/-N1AvAO3lPA?t=1324)：$(*)$ 每個括號都小於 1，換成 1；再把 $k!$ 換成 $2^{k-1}$（因為 $k!\ge 2^{k-1}$），「不會加的換成等比級數就會加」：

$$
a_n<1+1+\frac1{2!}+\frac1{3!}+\cdots+\frac1{n!}
<1+1+\frac12+\frac1{2^2}+\cdots+\frac1{2^{n-1}}
<1+\sum_{k=0}^{\infty}\frac1{2^k}=3 .
$$

所以 $\{a_n\}$ 遞增、上方有界，由**實數的完備性**，極限存在，記作 [▶ 23:53](https://youtu.be/-N1AvAO3lPA?t=1433)

$$
e=\lim_{n\to\infty}\left(1+\frac1n\right)^n .
$$

### 2.3 從自然數到實數（習題）

[▶ 24:51](https://youtu.be/-N1AvAO3lPA?t=1491)

上面只有 $h=\frac1n$ 在自然數上跳。$h$ 在實數上跑時有沒有極限，留作習題（講義習題一第 17 題）：

(a) 由 $\lim_{n\to\infty}\left(1+\frac1n\right)^n=e$ 導出 $\lim_{x\to\infty}\left(1+\frac1x\right)^x=e$（$x$ 為實數），從而 $\lim_{h\to0^+}(1+h)^{1/h}=e$。

**老師的提示** [▶ 26:26](https://youtu.be/-N1AvAO3lPA?t=1586)：找最接近 $x$ 的自然數 $n$，使 $n\le x<n+1$，把 $x$ **夾住**：

$$
\left(1+\frac1{n+1}\right)^{n}<\left(1+\frac1x\right)^x<\left(1+\frac1n\right)^{n+1}.
$$

- 右邊：$\left(1+\frac1n\right)^{n+1}=\left(1+\frac1n\right)^n\left(1+\frac1n\right)\to e\cdot1=e$。 [▶ 27:32](https://youtu.be/-N1AvAO3lPA?t=1652)
- 左邊：$\left(1+\frac1{n+1}\right)^{n}=\dfrac{\left(1+\frac1{n+1}\right)^{n+1}}{1+\frac1{n+1}}\to\dfrac{e}{1}=e$。 [▶ 28:02](https://youtu.be/-N1AvAO3lPA?t=1682)

兩邊都趨近 $e$，就把極限「逼」出來了。【口頭】「你要會操作這個不等式。」

> 以下**不是逐字稿內容**，是補上不等式的理由：$1+\frac1x$ 在 $(1,2]$ 中，底數 $>1$ 時指數越大值越大、底數越大值越大。$x<n+1$ ⇒ $\frac1x>\frac1{n+1}$；$x\ge n$ ⇒ $\left(1+\frac1x\right)^x\ge\left(1+\frac1x\right)^n>\left(1+\frac1{n+1}\right)^n$。右邊同理。

(b) [▶ 29:26](https://youtu.be/-N1AvAO3lPA?t=1766) 證 $\lim_{n\to-\infty}\left(1+\frac1n\right)^n=e$ 仍成立，導出 $\lim_{x\to-\infty}\left(1+\frac1x\right)^x=e$，從而 $\lim_{h\to0^-}(1+h)^{1/h}=e$。

由 (a)(b)：$\lim_{h\to0}(1+h)^{1/h}=e$。取 $f(x)=e^x$，就有 $f'(x)=f(x)$；這要等講指數、對數函數時再談。 [▶ 31:05](https://youtu.be/-N1AvAO3lPA?t=1865)

**$e$ 是無理數**（留作習題）。近似值 [▶ 32:29](https://youtu.be/-N1AvAO3lPA?t=1949)：

$$
e=2.71828\ 18284\ 59045\ 23536\ 02874\ 71352\cdots
$$

【口頭】這些數字 0–9 怎麼分布，是數論的課題。（講義 p. 20 寫到前 50 位。）

### 2.4 $e=\sum_{k=0}^{\infty}\frac{1}{k!}$

[▶ 33:05](https://youtu.be/-N1AvAO3lPA?t=1985)

大一微積分用 $e^x$ 的 Taylor 展開、令 $x=1$ 得到這個公式。這裡直接從 $e$ 的**定義**把它逼出來（講義範例 1，p. 23）。

**證明**：

1. **$\le$**：由 $(*)$，每個括號 $<1$， [▶ 35:21](https://youtu.be/-N1AvAO3lPA?t=2121)
$$
a_n<1+1+\frac1{2!}+\cdots+\frac1{n!}<\sum_{k=0}^{\infty}\frac1{k!}.
$$
（右邊的級數收斂：它的部分和遞增、而且由 §2.2 小於 3。）令 $n\to\infty$：
$$
e=\lim_{n\to\infty}a_n\le\sum_{k=0}^{\infty}\frac1{k!}.\tag{1}
$$
2. **$\ge$**：**固定** $k<n$，把 $(*)$ 在第 $k$ 項之後的項全部丟掉（都是正的）： [▶ 36:58](https://youtu.be/-N1AvAO3lPA?t=2218)
$$
a_n>1+1+\frac1{2!}\left(1-\frac1n\right)+\cdots+\frac1{k!}\left(1-\frac1n\right)\cdots\left(1-\frac{k-1}n\right).
$$
右邊只有**固定的** $k+1$ 項。令 $n\to\infty$，每個括號 $\to1$： [▶ 37:34](https://youtu.be/-N1AvAO3lPA?t=2254)
$$
e\ge 1+1+\frac1{2!}+\cdots+\frac1{k!}.
$$
這對所有 $k$ 成立，令 $k\to\infty$：
$$
e\ge\sum_{k=0}^{\infty}\frac1{k!}.\tag{2}
$$
3. 由 (1)(2)，$e=\sum_{k=0}^{\infty}\frac1{k!}$。 $\square$

> 關鍵：第 2 步要先**固定** $k$ 再讓 $n\to\infty$。如果直接對整個 $(*)$ 取極限，項數也跟著 $n$ 變，不能逐項取極限。

---

## 3. Fibonacci 數列與黃金分割

[▶ 40:26](https://youtu.be/-N1AvAO3lPA?t=2426)

**黃金分割**（golden ratio）：【口頭】希臘人要問「什麼樣的長方形最美」。結論是：線段分成大段 $a$、小段 $b$，當 [▶ 42:26](https://youtu.be/-N1AvAO3lPA?t=2546)

$$
\frac{a+b}{a}=\frac{a}{b}
$$

（全段比大段 = 大段比小段）時最美。這個比值是 $\frac{1+\sqrt5}{2}$。【口頭】老師評論：美是很形而上的東西，包括思想、談吐、生活習慣，希臘人在這裡「很著相」。

**Fibonacci 數列** [▶ 44:39](https://youtu.be/-N1AvAO3lPA?t=2679)：$a_1=a_2=1$，$a_{n+1}=a_n+a_{n-1}$：

$$
1,1,2,3,5,8,13,21,34,55,89,\dots
$$

在生物、幾何、財經上都有它的痕跡。

**問題**：令 $x_n=\frac{a_{n+1}}{a_n}$（後項比前項）， [▶ 45:41](https://youtu.be/-N1AvAO3lPA?t=2741)

$$
\{x_n\}=\left\{1,\ 2,\ \tfrac32,\ \tfrac53,\ \tfrac85,\ \tfrac{13}8,\ \tfrac{21}{13},\dots\right\}.
$$

$\lim x_n$ 存在嗎？若存在，求其值。

**困難** [▶ 47:15](https://youtu.be/-N1AvAO3lPA?t=2835)：$1\to2$ 增加、$2\to\frac32$ 減少、$\frac32\to\frac53$ 又增加……**跳來跳去，不是單調**（monotone），完備性不能直接用。【口頭】「可是不要投降，再仔細看看。」

**觀察** [▶ 49:00](https://youtu.be/-N1AvAO3lPA?t=2940)：奇數項 $1,\frac32,\frac85,\frac{21}{13},\dots$ 似乎遞增（例：$\frac85$ vs $\frac{21}{13}$：$8\cdot13=104<105=5\cdot21$）；偶數項 $2,\frac53,\frac{13}8,\dots$ 似乎遞減。

**解**：

1. **遞迴式** [▶ 52:36](https://youtu.be/-N1AvAO3lPA?t=3156)：
$$
x_n=\frac{a_{n+1}}{a_n}=\frac{a_n+a_{n-1}}{a_n}=1+\frac{a_{n-1}}{a_n}=1+\frac1{x_{n-1}}.
$$
2. **奇數項遞增、偶數項遞減** [▶ 53:44](https://youtu.be/-N1AvAO3lPA?t=3224)：$x_1=1$，$x_2=2$，$x_3=\frac32>x_1$，$x_4=\frac53<x_2$。因為 $t\mapsto1+\frac1t$ 是**遞減**的，不等號每做一次就反向：
$$
\begin{aligned}
x_5&=1+\frac1{x_4}>1+\frac1{x_2}=x_3,\\
x_6&=1+\frac1{x_5}<1+\frac1{x_3}=x_4,\\
x_7&=1+\frac1{x_6}>1+\frac1{x_4}=x_5,\ \dots
\end{aligned}
$$
依此類推：$x_1<x_3<x_5<x_7<\cdots$，$x_2>x_4>x_6>\cdots$。 [▶ 55:24](https://youtu.be/-N1AvAO3lPA?t=3324)
3. **有界** [▶ 57:07](https://youtu.be/-N1AvAO3lPA?t=3427)：$0<x_n\le2$。（講義：$a_n\le a_{n+1}$，所以 $x_n=\frac{a_n+a_{n-1}}{a_n}\le\frac{a_n+a_n}{a_n}=2$。）
4. 由實數的完備性，$\lim x_{2n+1}=\alpha$、$\lim x_{2n}=\beta$ 都存在。 [▶ 57:50](https://youtu.be/-N1AvAO3lPA?t=3470)
5. **$\alpha=\beta$？** [▶ 58:22](https://youtu.be/-N1AvAO3lPA?t=3502) 在 $x_{2n+1}=1+\frac1{x_{2n}}$ 和 $x_{2n}=1+\frac1{x_{2n-1}}$ 中令 $n\to\infty$：
$$
\alpha=1+\frac1\beta,\qquad\beta=1+\frac1\alpha
\quad\Longleftrightarrow\quad
\alpha\beta=\beta+1,\qquad\alpha\beta=\alpha+1 .
$$
兩式相減得 $\alpha=\beta$。所以 $\lim x_n$ 存在，等於 $\alpha$。
6. **$\alpha=?$** [▶ 1:00:58](https://youtu.be/-N1AvAO3lPA?t=3658) 代回：$\alpha^2=\alpha+1$，$\alpha=\frac{1\pm\sqrt5}2$。$\alpha>0$，故
$$
\lim_{n\to\infty}\frac{a_{n+1}}{a_n}=\frac{1+\sqrt5}{2}.
$$

這正是**黃金分割**。【口頭】希臘人很高興：黃金分割不是憑空捏出來的，Fibonacci 後項比前項最後會趨近同一個數，「造化之美」。其實兩者滿足同樣的二次方程式。 [▶ 1:02:05](https://youtu.be/-N1AvAO3lPA?t=3725)

> 以下**不是逐字稿內容**：第 5 步用到「奇子列、偶子列收斂到同一個極限 ⇒ 整個數列收斂」，以及第 4 步要求 $\alpha,\beta>0$（$x_n\ge1$）才能除。課堂直接用。

【講義補充】（p. 25）Fibonacci 數列中的質數 $2,3,5,13,89,\dots$ 到底有窮或無窮，至今未知。

---

## 4. 第一章的收尾

[▶ 1:02:38](https://youtu.be/-N1AvAO3lPA?t=3758)

【口頭】導論裡很多東西是「很自然拿出來用」的。例如剛才用了 $a^x$，可是指數函數是什麼還沒談；$2^{\sqrt2}$ 是什麼意思，其實大家都接受了，但沒弄清楚。同學不要太挑剔，否則很多直覺上的東西都「寸步難行」。導論只是要告訴你脈絡；**指數函數會另闢一章詳細談**，現在先用過去學的數學來理解。

【講義補充】講義 §9（pp. 20–22）談「電腦的出現」（四色問題、Riemann zeta 猜想、Millennium Prize Problems、Perelman 解決 Poincaré 猜想），課堂沒講。

---

## 5. 第二章開始：長方形面積公式

[▶ 1:04:43](https://youtu.be/-N1AvAO3lPA?t=3883)

**為什麼第一章先講那麼多？** 【口頭】實數的建構很不自然，「他建構的實數跟你心裡面的實數有很大的距離」，本來好好的，被一建構反而搞糊塗了。第一章是要讓你了解數學的本質，並把微積分的任脈一路貫通到實數的完備性：

完備性 ⇒ 區間套、B–W ⇒ 連續函數兩定理 ⇒ 均值定理 ⇒ 微積分基本定理。

【口頭】「這個脈要理清楚，數學才有思想、才活潑、才有深度。」做任何學問都一樣。

**§2.1 無理數的發現** [▶ 1:08:01](https://youtu.be/-N1AvAO3lPA?t=4081)

**長方形面積公式**：定義邊長 1 單位的正方形面積為 1 平方單位，則長、寬分別為 $a$、$b$ 單位的長方形面積為 $ab$ 平方單位。

**你問過為什麼嗎？** [▶ 1:09:47](https://youtu.be/-N1AvAO3lPA?t=4187) 【口頭】「盡信書不如無書，書都如此，何況是老師。」小學課本只舉幾個整數例子（$3\times2=6$、$4\times5=20$，數格子），然後就讓你照算；學到分數照算，到國中碰到無理數、實數也照算。「算久了就不知道懷疑了。」

這個公式的證明隱含人類文明的滄桑，一直到人類把「什麼是實數」弄清楚，它才有最嚴格的證明。 [▶ 1:12:03](https://youtu.be/-N1AvAO3lPA?t=4323)

---

## 6. Pythagoras 學派與共度

[▶ 1:12:36](https://youtu.be/-N1AvAO3lPA?t=4356)

第一個提出長方形面積公式證明的是 **Pythagoras（畢達哥拉斯）學派**。

【口頭】（濃縮）希臘早期的學派近乎宗教。他們認為「4」代表天理：天有四時、地有四方、人有四肢、動物四條腿、桌子四條腿才穩、門窗是四個角的長方形。他們特別崇敬**正五邊形**，認為它聖潔純美。 [▶ 1:13:50](https://youtu.be/-N1AvAO3lPA?t=4430)

**基本信條**：宇宙是和諧的（例如和諧的音程頻率都成簡單整數比）。具體來說： [▶ 1:16:05](https://youtu.be/-N1AvAO3lPA?t=4565)

> 給定任意兩線段 $a$、$b$，恆可找到一夠小的線段 $l$，**同時量盡** $a$ 和 $b$：存在自然數 $m,n$ 使 $a=ml$，$b=nl$。

這時稱 $a,b$ **可以共度**（commensurable），$l$ 共度它們。根據這個信條，他們就能漂亮地證明長方形面積公式（講義 p. 2）。

> 以下**不是逐字稿內容**：信條等於說 $\frac ab=\frac mn$ 永遠是有理數（講義 §2.1.4）。若 $a=ml$、$b=nl$，長方形可以切成 $mn$ 個邊長 $l$ 的小正方形；再用同樣方法比較單位正方形，就得到面積 $=ab$。

---

## 7. 正五邊形：邊長和對角線不能共度

[▶ 1:17:33](https://youtu.be/-N1AvAO3lPA?t=4653)

有一天，一位用功的學生回家畫正五邊形，連對角線、對角線又圍出一個小正五邊形……畫著畫著他「目瞪口呆」：**正五邊形的邊長和對角線不能共度**，基本信條出問題了。

【講義補充】（p. 2）這位學生相傳是 **Hippasus**。老師在課堂上沒說名字。

**設定**（講義 p. 3 圖）：正五邊形 $\Omega$，頂點 $A$（上）、$B$（左）、$E$（右）……邊長 $a=\overline{AB}$，對角線 $b=\overline{BE}$。五條對角線在中央圍成小正五邊形 $\Omega'$，它的邊長 $a'=\overline{CD}$，對角線 $b'=\overline{CF}$。（$C,D$ 在對角線 $BE$ 上，$B,C,D,E$ 依序排列。）

**證明**（反證）：假設 $a,b$ 可被線段 $l$ 共度。 [▶ 1:22:26](https://youtu.be/-N1AvAO3lPA?t=4946)

1. $\overline{BD}=\overline{AB}=a$，可被 $l$ 量盡。 [▶ 1:22:56](https://youtu.be/-N1AvAO3lPA?t=4976)
2. $\overline{BE}=b$ 可被 $l$ 量盡，所以 $\overline{DE}=\overline{BE}-\overline{BD}$ 可被 $l$ 量盡。（兩個都是 $l$ 的整數倍，相減還是。） [▶ 1:23:38](https://youtu.be/-N1AvAO3lPA?t=5018)
3. 同理 $\overline{BC}=\overline{DE}$ 可被 $l$ 量盡，故 $a'=\overline{CD}=\overline{BE}-\overline{BC}-\overline{DE}$ 可被 $l$ 量盡。 [▶ 1:24:54](https://youtu.be/-N1AvAO3lPA?t=5094)
4. 又 $\angle1=\angle2$（都是 $36^\circ$），所以 $b'=\overline{CF}=\overline{AC}=\overline{BC}$ 可被 $l$ 量盡。 [▶ 1:27:08](https://youtu.be/-N1AvAO3lPA?t=5228)

**結論** [▶ 1:29:06](https://youtu.be/-N1AvAO3lPA?t=5346)：小正五邊形的邊長 $a'$ 和對角線 $b'$ 也可以被 $l$ 量盡。對 $\Omega'$ 重複上述論證，依此類推以致無窮，五邊形越來越小，總有一天正五邊形的邊長會小於 $l$——但它又要是 $l$ 的整數倍（至少等於 $l$），**矛盾**。 [▶ 1:30:37](https://youtu.be/-N1AvAO3lPA?t=5437)

> ⚠️ 待確認：第 1、4 步的幾何等式（$\overline{BD}=\overline{AB}$、$\overline{CF}=\overline{AC}=\overline{BC}$）課堂和講義都只說「這兩段相等」「$\angle1=\angle2$」，沒有寫出完整的等腰三角形論證。以下**不是逐字稿內容**：正五邊形內角 $108^\circ$，每條對角線和邊的夾角是 $36^\circ$；$\triangle ABD$ 中 $\angle BAD=\angle BDA=72^\circ$，所以 $\overline{BD}=\overline{AB}$；$\triangle ABC$ 中 $\angle CAB=\angle CBA=36^\circ$，所以 $\overline{AC}=\overline{BC}$。

**故事** [▶ 1:30:37](https://youtu.be/-N1AvAO3lPA?t=5437)：學生去找教主，教主聽完臉色鐵青，交代下來：「保守秘密，不要告訴任何人。」他也謹遵教誨。接下來的故事下一集再講。

---

## 8. 一頁速查表

- **$e$ 的動機**：$f'=f$，試 $f=a^x$ ⇒ $\lim_{h\to0}\frac{a^h-1}h=1$ ⇒ $a\approx(1+h)^{1/h}$。
- **$a_n=\left(1+\frac1n\right)^n$ 收斂**：二項展開 $a_n=\sum_{k=0}^n\frac1{k!}\prod_{i=1}^{k-1}\left(1-\frac in\right)$。**遞增**：$1-\frac i{n+1}>1-\frac in$，且多一項。**有界**：括號 $\to1$、$k!\ge2^{k-1}$ ⇒ $a_n<3$。完備性 ⇒ $e=\lim a_n$。
- **實數版**：$n\le x<n+1$ ⇒ $\left(1+\frac1{n+1}\right)^n<\left(1+\frac1x\right)^x<\left(1+\frac1n\right)^{n+1}$，兩邊 $\to e$。
- **$e=\sum\frac1{k!}$**：$\le$：括號 $<1$。$\ge$：**固定 $k$**，丟掉後面的項，$n\to\infty$，再 $k\to\infty$。
- **Fibonacci**：$x_n=\frac{a_{n+1}}{a_n}=1+\frac1{x_{n-1}}$。$t\mapsto1+\frac1t$ 遞減 ⇒ 奇數項遞增、偶數項遞減；$x_n\le2$。$\alpha=1+\frac1\beta$、$\beta=1+\frac1\alpha$ ⇒ $\alpha=\beta$；$\alpha^2=\alpha+1$ ⇒ $\frac{1+\sqrt5}2$（黃金分割 $\frac{a+b}a=\frac ab$）。
- **共度**：$a=ml$，$b=nl$（$m,n\in\mathbb N$）⇔ $\frac ab\in\mathbb Q$。
- **正五邊形**：若 $l$ 共度邊長 $a$ 與對角線 $b$，則也共度小五邊形的 $a'=b-2(b-a)$、$b'=b-a$；無窮遞降，邊長終將 $<l$，矛盾。

> 速查表中 $a'=b-2(b-a)=2a-b$、$b'=b-a$ 這兩個式子**不是逐字稿內容**，是由 §7 第 1–4 步整理的（$\overline{DE}=\overline{BC}=b-a$）。

---

## 9. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| Hippasus 的故事、第一個無理數 $\sqrt2$ | 第 4 集「實數的建構」（講義 §2.1.3–2.1.4） |
| Dedekind cut、用有理遞增數列建構實數 | 第 4–5 集（講義 §2.2–2.3） |
| 長方形面積公式的嚴格證明 | 第 4–5 集（實數建好之後） |
| 子數列、夾擠、極限的四則 | 第 10–11 集「極限的 ε–δ 語言」「極限的幾個基本性質」 |
| $e^x$、指數對數函數 | 第 30–31 集冪級數、複指數 |
| $\sum\frac1{k!}$、正項級數 | 第 27 集「正項級數」 |

---

## 附：本集一句話總結

> **$\left(1+\frac1n\right)^n$ 遞增有界、Fibonacci 比值的奇偶子列各自單調有界——兩個極限的存在都靠實數的完備性；而 Pythagoras 學派「任兩線段可共度」的信條，被正五邊形的無窮遞降打破，無理數於是誕生。**

---

## ⚠️ 待確認清單

1. [▶ 21:34](https://youtu.be/-N1AvAO3lPA?t=1294) 二項展開式被老師稱為「十大式」，可能是聽錯的代號。
2. [▶ 1:22:56](https://youtu.be/-N1AvAO3lPA?t=4976) 正五邊形證明中的線段相等，課堂與講義只說角相等，筆記自行補上等腰三角形論證。
3. 上課日期：逐字稿和講義都沒寫。

---

*筆記依據陳金次教授「高等微積分」單元 3 錄影逐字稿（whisper large-v3-turbo，1:31:50）與講義 `1_講義_數學的本質.pdf`、`4_講義_實數的建構.pdf` 整理。*
