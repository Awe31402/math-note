---
course: 高等微積分（臺大數學系，101 學年度）
episode: 12
lecture: 單元 12
date: 待補
video: https://youtu.be/5C1qNDwfITw
notes: 講義 `10_講義_極限的 ε－δ 語言(1).pdf`（第四章）定理 4.2(c) pp. 8–9；§4.4.1「連續」pp. 9–10；§4.4.2「均勻連續」pp. 10–11；§4.4.3「Heine-Borel 定理」pp. 11–12
---

# 第 12 集 · 單元 12：連續函數、均勻連續的定義、Heine–Borel 定理 [▶ 影片](https://youtu.be/5C1qNDwfITw)

← 上一集：[11](11-basic-properties-of-limits.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[13](13-uniform-continuity-cauchy-criterion.md) →

> **課程**：高等微積分（Advanced Calculus），臺大數學系，NTU OCW 101 學年度 — 第 12 集
> **講者**：陳金次教授
> **來源**：YouTube 錄影逐字稿（1:36:42，whisper large-v3-turbo）＋ 講義 `10_講義_極限的 ε－δ 語言(1).pdf` pp. 8–12
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【Q&A】` 學生提問與回答
> - `【講義補充】` 講義有、課堂沒講
> - `⚠️ 逐字稿缺字` 字幕聽錯；寫出原字幕和修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：「ε」聽成「一種／一順／yps／Ipsom」，「δ」聽成「data／データ」，「引理」聽成「雷馬／Lima／例碼」，「Weierstrass」聽成「維爾斯多斯／威斯沙／Westfoss／Vetras」，「Heine–Borel」聽成「Heinberg」，「compact」聽成「combat／compat」，「Banach space」聽成「Balancher space／Banard space」，「Brouwer」聽成「Brower」，「閉區間」聽成「B區間／BG進／畢區間」，「均勻連續」聽成「經營連續／均零逼近（均勻逼近）」，「督脈」聽成「都脈」，「收斂」聽成「受念」，「不可導」聽成「不可倒／不可擋」。以下一律用正確的字。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 定理 4.2(c)：商的極限](#1-定理-42c商的極限)
- [2. Weierstrass：近代分析學之父](#2-weierstrass近代分析學之父)
- [3. 連續函數與兩個基本定理](#3-連續函數與兩個基本定理)
- [4. 固定點定理](#4-固定點定理)
- [5. 均勻連續的定義](#5-均勻連續的定義)
- [6. 定理 4.11：導數有界 ⇒ 均勻連續](#6-定理-411導數有界--均勻連續)
- [7. Heine–Borel 定理](#7-heineborel-定理)
- [8. 一頁速查表](#8-一頁速查表)
- [9. 與後續集數的連結](#9-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 講義 |
|---|---|---|
| $\lim\frac1{\phi}=\frac1l$、商的極限 | [▶ 00:00](https://youtu.be/5C1qNDwfITw?t=0) | 定理 4.2(c) |
| Cauchy、Weierstrass 的歷史 | [▶ 13:13](https://youtu.be/5C1qNDwfITw?t=793) | — |
| 連續、中間值、最大最小值 | [▶ 29:37](https://youtu.be/5C1qNDwfITw?t=1777) | §4.4.1 定理 4.7–4.8 |
| 固定點定理、Brouwer | [▶ 33:29](https://youtu.be/5C1qNDwfITw?t=2009) | 定理 4.9 |
| 均勻連續的定義、$\frac1x$ | [▶ 49:00](https://youtu.be/5C1qNDwfITw?t=2940) | §4.4.2 |
| 導數有界 ⇒ 均勻連續 | [▶ 1:04:35](https://youtu.be/5C1qNDwfITw?t=3875) | 定理 4.11 |
| Heine–Borel 定理 | [▶ 1:08:21](https://youtu.be/5C1qNDwfITw?t=4101) | §4.4.3 定理 4.12 |

---

## 1. 定理 4.2(c)：商的極限

[▶ 00:00](https://youtu.be/5C1qNDwfITw?t=0)

$\frac{f(x)}{g(x)}=f(x)\cdot\frac1{g(x)}$。若能證明

$$
\lim_{x\to a}\phi(x)=l,\ l\ne0\ \Rightarrow\ \lim_{x\to a}\frac1{\phi(x)}=\frac1l, \tag{18}
$$

則根據 (b)，$\lim\frac{f}{g}=\lim f\cdot\lim\frac1g=\frac{l_1}{l_2}$。

**分析** [▶ 01:43](https://youtu.be/5C1qNDwfITw?t=103)：
$$
\left|\frac1{\phi(x)}-\frac1l\right|=\frac{|\phi(x)-l|}{|l\,\phi(x)|}. \tag{19}
$$
分子會很小；$|l|$ 是常數沒問題；但分母裡的 $\phi(x)$ 必須控制住——**要讓分母離開 0**。

**證明**：不妨設 $l>0$。 [▶ 03:19](https://youtu.be/5C1qNDwfITw?t=199)

1. **(i) 控制分母使它離開 0**：對 $\varepsilon=\frac l2$，存在 $\delta_1$ 使 $|\phi(x)-l|<\frac l2$ 當 $0<|x-a|<\delta_1$，即 [▶ 04:25](https://youtu.be/5C1qNDwfITw?t=265)
$$
\frac l2<\phi(x)<\frac{3l}2 . \tag{21}
$$
代入 (19)：
$$
\left|\frac1{\phi(x)}-\frac1l\right|<\frac2{l^2}|\phi(x)-l|\qquad\text{當 }0<|x-a|<\delta_1 .
$$
2. **(ii) $\left|\frac1{\phi(x)}-\frac1l\right|$ 的估計**：給定 $\varepsilon>0$，存在 $\delta_2$ 使 $|\phi(x)-l|<\frac{l^2}2\varepsilon$ 當 $0<|x-a|<\delta_2$。 [▶ 06:38](https://youtu.be/5C1qNDwfITw?t=398)
3. 取 $\delta=\min\{\delta_1,\delta_2\}$，則當 $0<|x-a|<\delta$： [▶ 08:17](https://youtu.be/5C1qNDwfITw?t=497)
$$
\left|\frac1{\phi(x)}-\frac1l\right|<\frac2{l^2}\cdot\frac{l^2}2\varepsilon=\varepsilon .\qquad\square
$$

【口頭】[▶ 09:21](https://youtu.be/5C1qNDwfITw?t=561) 第一個限制條件去控制 $\phi$，讓分母不要太小；之後分子可以很小，兩個相乘就等於 $\varepsilon$。

【口頭】[▶ 13:13](https://youtu.be/5C1qNDwfITw?t=793) 到現在，微積分裡很自然在用的那些極限定理，在邏輯上就有立足點了。

---

## 2. Weierstrass：近代分析學之父

[▶ 13:43](https://youtu.be/5C1qNDwfITw?t=823)

【口頭】

- 微積分誕生於 1670 年代。1820 年左右 Cauchy 在巴黎大學上課時提出 ε–δ 的概念，但沒有很嚴格地寫出來，對連續和均勻連續也沒有弄得很清楚。又過了 40 年，到 1860 年代，**Weierstrass** 在柏林大學開分析導論、積分等課，嚴格地用 ε–δ 語言處理數學問題，被尊稱為**近代分析學之父**。 [▶ 14:16](https://youtu.be/5C1qNDwfITw?t=856)
- **生平** [▶ 15:53](https://youtu.be/5C1qNDwfITw?t=953)：少年時很不得志。父親是普魯士的公務員，希望他也當公務員，把他送去大學讀法律、經濟；他自己喜歡數學，暗地去聽數學課，又因家裡壓力開始放縱自己，學擊劍、喝酒喝得醉醺醺，結果兩頭空，大學沒畢業。父親想辦法讓他去中學教書，地理、物理、生物、甚至體育都教。但他有志向，當中學老師時仍注意數學發展、讀論文，**41 歲**才發表一篇關於 Abel 函數的論文，引起德國數學界重視，之後連續幾篇好論文，終於拿到柏林大學教席，和 Kronecker、Kummer 共事，把柏林大學辦得非常好。他欣賞 Cantor，Kronecker 厭惡 Cantor，Cantor 最終沒能進柏林，這件事也造成 Weierstrass 和 Kronecker 不睦。 [▶ 19:34](https://youtu.be/5C1qNDwfITw?t=1174)
- **Weierstrass 逼近定理** [▶ 21:44](https://youtu.be/5C1qNDwfITw?t=1304)：$f$ 在 $[a,b]$ 上連續，則 $\forall\varepsilon>0$，存在多項式 $p(x)$ 使 $|f(x)-p(x)|<\varepsilon$，$\forall x\in[a,b]$。任何連續函數都可以用多項式**均勻逼近**（圖形夾在 $f\pm\varepsilon$ 之間）。
- **處處不可導的連續函數** [▶ 23:55](https://youtu.be/5C1qNDwfITw?t=1435)：我們畫的連續函數都很「慈祥」，但大部分的連續函數處處不可導。造法的想法並不難：把 $\sin x$（或 $\cos x$）週期壓縮 $2^n$ 倍，讓它震盪得更厲害，再除以一個很大的量（如 $2^n$）讓級數收斂，然後相加——每一項都是「毛茸茸」的小震盪，加起來處處毛茸茸，就不可導了。收斂性後面會談；不可導的證明可以看 Rudin（用的是另一個函數，但想法一樣）。 [▶ 27:33](https://youtu.be/5C1qNDwfITw?t=1653)

---

## 3. 連續函數與兩個基本定理

[▶ 29:37](https://youtu.be/5C1qNDwfITw?t=1777)

設 $I\subset\mathbb R$，$f$ 為定義在 $I$ 上的實函數，$x_0\in I$。稱 $f$ 在 $x_0$ **連續**，若 $\lim_{x\to x_0}f(x)=f(x_0)$，即 $\forall\varepsilon>0$，$\exists\delta=\delta(\varepsilon)>0$ 使
$$
|f(x)-f(x_0)|<\varepsilon\qquad\text{當 }x\in(x_0-\delta,x_0+\delta)\cap I .
$$
若 $f$ 在 $I$ 上每一點都連續，稱 $f$ 在 $I$ 上連續。

【講義補充】Remark：連續時 $l=f(x_0)$，$|f(x)-l|<\varepsilon$ 對 $x=x_0$ 也成立，所以極限定義中的 $0<|x-x_0|$ 可以寫成 $|x-x_0|<\delta$。

特別當 $I=[a,b]$ 時，$f$ 具有兩個基本定理（第二章已談過）： [▶ 31:51](https://youtu.be/5C1qNDwfITw?t=1911)

- **定理 4.7（中間值定理）**：$f$ 在 $[a,b]$ 上連續，$f(a)f(b)<0$，則存在 $c\in(a,b)$ 使 $f(c)=0$。
- **定理 4.8（最大最小值定理）**：$f$ 在 $[a,b]$ 上連續，則存在 $x_1,x_2\in[a,b]$ 使 $f(x_1)\le f(x)\le f(x_2)$，$\forall x\in[a,b]$。
- **系**：$M,m$ 分別表 $f$ 在 $[a,b]$ 上的最大、最小值，則 $\forall y\in[m,M]$ 存在 $x\in[a,b]$ 使 $f(x)=y$。

【口頭】今天要再加一個：**閉區間上的連續函數一定均勻連續**（定理 4.13）。積分的存在定理就是從這裡導出來的。 [▶ 32:22](https://youtu.be/5C1qNDwfITw?t=1942)

---

## 4. 固定點定理

[▶ 33:29](https://youtu.be/5C1qNDwfITw?t=2009)

**定理 4.9（固定點定理）**：設 $f$ 在 $[a,b]$ 上連續，且 $f$ 把 $[a,b]$ 映入 $[a,b]$（$f([a,b])\subset[a,b]$），則存在 $c\in[a,b]$ 使 $f(c)=c$。

【口頭】[▶ 34:02](https://youtu.be/5C1qNDwfITw?t=2042) 一條橡皮筋，拉緊以後放鬆，放到它自己原來的範圍裡面去，裡面一定有一點不動。

**證明** [▶ 36:23](https://youtu.be/5C1qNDwfITw?t=2183)：

1. 若 $f(a)=a$ 或 $f(b)=b$，端點即為固定點。
2. 否則，令 $g(x)=f(x)-x$。$f(a)\in[a,b]$ 且 $\ne a$，所以 $g(a)=f(a)-a>0$；同理 $g(b)=f(b)-b<0$。 [▶ 36:56](https://youtu.be/5C1qNDwfITw?t=2216)
3. $g$ 在 $[a,b]$ 連續，根據中間值定理，存在 $c\in(a,b)$ 使 $g(c)=0$，即 $f(c)=c$。 $\square$ [▶ 38:31](https://youtu.be/5C1qNDwfITw?t=2311)

【口頭】[▶ 39:41](https://youtu.be/5C1qNDwfITw?t=2381) 「映到它裡面去」這個條件不能少：你把橡皮筋移到別的地方，就沒有固定點了。

【講義補充】直覺：點 $A(a,f(a))$ 在直線 $y=x$ 的上方，$B(b,f(b))$ 在下方，連接 $A,B$ 的連續曲線必與 $y=x$ 相交，交點即為固定點。直覺上這樣了解很好，不過我們還是利用中間值定理證明比較有說服力。

**推廣（聽故事就好）**：

- **Brouwer fixed point theorem** [▶ 40:11](https://youtu.be/5C1qNDwfITw?t=2411)：$B=\{\mathbf x\in\mathbb R^n:\|\mathbf x\|\le1\}$（單位閉球），$f$ 在 $B$ 上連續並且把 $B$ 映入 $B$，則存在 $\mathbf x_0\in B$ 使 $f(\mathbf x_0)=\mathbf x_0$。【口頭】手上有一個海綿球，壓到它裡面去，裡面有固定點。證明不是兩三句話。
- **Banach space** [▶ 43:25](https://youtu.be/5C1qNDwfITw?t=2605)：$\ell^2$ 有內積（有垂直的觀念）。像 $C[0,1]$ 上定義 $\|f\|=\max|f(x)|$，這是一種 **norm**：不只是距離，還滿足「向量放大幾倍，norm 就放大倍數的絕對值」。這種 vector space 若其中的 Cauchy sequence 都收斂，就叫 Banach space；它沒有內積、沒有垂直，但有 norm。這種空間裡也有固定點定理。源頭都在 $\mathbb R^n$，再推廣到更廣的空間處理不同問題。 [▶ 45:01](https://youtu.be/5C1qNDwfITw?t=2701)

【講義補充】注意你不可以把海綿球換成輪胎：以中心軸為轉軸把輪胎旋轉任意角，這是連續的且把輪胎映入輪胎，但沒有固定點。

---

## 5. 均勻連續的定義

[▶ 49:00](https://youtu.be/5C1qNDwfITw?t=2940)

【口頭】[▶ 48:26](https://youtu.be/5C1qNDwfITw?t=2906) 考試範圍：三次習題和相關上課內容，到 ε–δ 為止；今天的內容不在範圍內。

$f$ 在 $x_0$ 點連續：給定 $\varepsilon>0$，$\exists\delta$ 使 $|f(x)-f(x_0)|<\varepsilon$ 當 $|x-x_0|<\delta$。**注意**：$\varepsilon$ 給定，$\delta$ 與 $x_0$ 有關，不同的 $x_0$ 所需的 $\delta$ 各異。能否找到一個**共同的** $\delta$ 使 [▶ 50:24](https://youtu.be/5C1qNDwfITw?t=3024)
$$
|f(x)-f(x_0)|<\varepsilon\quad\text{當 }|x-x_0|<\delta,\ \forall x_0\in I\ ?
$$

**例** [▶ 52:35](https://youtu.be/5C1qNDwfITw?t=3155)：$f(x)=\frac1x$，$0<x<1$。

- 畫圖看：在 $x$ 點畫 $f(x)\pm\varepsilon$ 兩條水平線，對應的對稱區間 $(x-\delta_x,x+\delta_x)$。$x$ 往原點移動時，曲線越來越陡，區間越來越小：$\delta_x\to0$ 當 $x\to0$。找不到共同的 $\delta$。 [▶ 54:57](https://youtu.be/5C1qNDwfITw?t=3297)

**定義 4.4（均勻連續，uniform continuity）** [▶ 56:02](https://youtu.be/5C1qNDwfITw?t=3362)：$I\subset\mathbb R$，$f$ 為定義於 $I$ 上的連續函數。若對任意 $\varepsilon>0$，$\exists\delta$ **只跟 $\varepsilon$ 有關、與 $x$ 無關**，使
$$
|f(x)-f(y)|<\varepsilon\qquad\text{當 }|x-y|<\delta,\ \forall x,y\in I,
$$
我們稱 $f$ 在 $I$ 上均勻連續。

**否定命題** [▶ 57:50](https://youtu.be/5C1qNDwfITw?t=3470)：$f$ 在 $I$ 上**非**均勻連續 ⇔ $\exists\varepsilon>0$，$\forall\delta>0$，$\exists x,y\in I$，$|x-y|<\delta$，但 $|f(x)-f(y)|\ge\varepsilon$。

【口頭】直覺看出來不夠，分析學上還是要用 ε–δ 來處理。

**用 ε–δ 證明 $\frac1x$ 在 $(0,1)$ 上非均勻連續** [▶ 58:51](https://youtu.be/5C1qNDwfITw?t=3531)：

1. 取 $\varepsilon=1$（隨便給都沒關係）。
2. 任給 $\delta>0$；不妨考慮 $\delta<1$。
3. 取 $x\in\left(0,\frac\delta2\right)$，$y=x+\frac\delta2$。則 $x,y\in(0,1)$，$|x-y|=\frac\delta2<\delta$。 [▶ 1:00:52](https://youtu.be/5C1qNDwfITw?t=3652)
4. 但 [▶ 1:01:26](https://youtu.be/5C1qNDwfITw?t=3686)
$$
\left|\frac1x-\frac1y\right|=\frac{|x-y|}{xy}=\frac{\delta/2}{xy}>\frac{\delta/2}{\frac\delta2\cdot\delta}=\frac1\delta>1 .
$$
（$x<\frac\delta2$，$y=x+\frac\delta2<\delta$。）
5. 所以 $f(x)=\frac1x$ 在 $(0,1)$ 上非均勻連續。 $\square$

【講義補充】講義取 $x=\frac\delta2$、$y=\frac\delta3$：$|x-y|=\frac\delta6<\delta$，但 $\left|\frac1x-\frac1y\right|=\frac1\delta>1$。

---

## 6. 定理 4.11：導數有界 ⇒ 均勻連續

[▶ 1:04:35](https://youtu.be/5C1qNDwfITw?t=3875)

**定理 4.11**：$I\subset\mathbb R$，$|f'(x)|\le M$，$\forall x\in I$，則 $f$ 在 $I$ 上均勻連續。其中 $I$ 滿足 $x_1,x_2\in I\Rightarrow[x_1,x_2]\subset I$（區間，可以是 $[a,b]$、$(a,b)$、$(a,\infty)$……，不一定要是閉區間）。

**證明**（均值定理） [▶ 1:05:21](https://youtu.be/5C1qNDwfITw?t=3921)：
$$
|f(x)-f(y)|=|f'(z)|\,|x-y|\le M|x-y|<\varepsilon\qquad\text{只要 }|x-y|<\frac\varepsilon M .
$$
給定 $\varepsilon>0$，取 $\delta=\frac\varepsilon M$ 得證。 $\square$

【講義補充】例 1：$f(x)=\frac1x$ 在 $[a,\infty)$ 上均勻連續（$a>0$）：$|f'(x)|=\frac1{x^2}\le\frac1{a^2}$。例 2：$f(x)=e^{-1/x^2}$（$x\ne0$），$f(0)=0$，在 $\mathbb R$ 上均勻連續：$|f'(x)|<2$ 當 $|x|>1$，$f'$ 在 $[-1,1]$ 上連續所以有界。

---

## 7. Heine–Borel 定理

[▶ 1:08:21](https://youtu.be/5C1qNDwfITw?t=4101)

【口頭】[▶ 1:08:51](https://youtu.be/5C1qNDwfITw?t=4131) 老師講這個定理一直有點心理障礙：系上王老師開玩笑說「你那個高微班學生太多，趕快講 Heine–Borel 定理，講完以後很多人就會退選。」表示這個定理給學生帶來很多困擾。但不講不行：要證明**均勻連續定理**就必須用 Heine–Borel 定理。我們慢慢要把微積分的「督脈」打通——連續函數一定可積分——一關一關要出來了，這地方要稍微用點心。 [▶ 1:09:25](https://youtu.be/5C1qNDwfITw?t=4165)

**定義 4.4（開覆蓋族，family of open covering）** [▶ 1:09:55](https://youtu.be/5C1qNDwfITw?t=4195)：設 $A\subset\mathbb R$，$\mathcal F$ 為由 $\mathbb R$ 中某些開區間所成之集合（$\mathcal F=\{I_\lambda\mid I_\lambda=(a_\lambda,b_\lambda)\}$）。我們稱 $A$ 被 $\mathcal F$ 覆蓋，若 $\forall x\in A$，$\exists I\in\mathcal F$ 使 $x\in I$。稱 $\mathcal F$ 為 $A$ 上一族開覆蓋（open covering）。

【口頭】[▶ 1:11:49](https://youtu.be/5C1qNDwfITw?t=4309) $A$ 也許很凌亂；$A$ 裡任何一個元素，都可以在 $\mathcal F$ 中找一個開區間把它包住，就說 $\mathcal F$ covers $A$。

**定理 4.12（Heine–Borel 定理）** [▶ 1:13:10](https://youtu.be/5C1qNDwfITw?t=4390)：設 $\mathcal F$ 為 $[a,b]$ 上的一族 open covering，則在 $\mathcal F$ 中一定有有窮個子開區間族已覆蓋 $[a,b]$：存在 $I_1,I_2,\dots,I_n\in\mathcal F$ 使 $[a,b]\subset\bigcup_{k=1}^nI_k$（finite subcovering）。

【口頭】[▶ 1:14:17](https://youtu.be/5C1qNDwfITw?t=4457) 這是在玩遊戲嗎？不是。**有窮就好處多多**：有窮你就可以操作它，可以取最大、取最小；無窮的話你沒辦法。

**閉區間不能改成開區間** [▶ 1:15:37](https://youtu.be/5C1qNDwfITw?t=4537)：例（重建）$I_n=\left(\frac1{n+1},\frac1{n-1}\right)$，$n=2,3,\dots$（$I_2=\left(\frac13,1\right)$，$I_3=\left(\frac14,\frac12\right)$，……）。這些開區間蓋住 $(0,1)$，但少掉任何一個就蓋不住了，**不存在 finite subcovering**。 [▶ 1:18:46](https://youtu.be/5C1qNDwfITw?t=4726)

> ⚠️ 逐字稿缺字：[▶ 1:16:14](https://youtu.be/5C1qNDwfITw?t=4574)–[▶ 1:18:16](https://youtu.be/5C1qNDwfITw?t=4696) 例子的區間寫法聽不清（「N分之1、N分之2、從2開始、二分之一、1、3分之1、3分之2」），依片段與講義例 3 重建。

【講義補充】例 1：$\mathcal F=\{(\frac1n,2)\mid n\in\mathbb N\}$ 為 $(0,1]$ 上的 open covering，但非 $[0,1]$ 上的。例 2：$\{r_n\}$ 為 $[0,1]$ 中一切有理點，$I_\varepsilon(r_n)=\left(r_n-\frac\varepsilon{2^n},r_n+\frac\varepsilon{2^n}\right)$，總長 $\sum\frac{2\varepsilon}{2^n}=2\varepsilon<1$ 當 $\varepsilon<\frac12$，所以它不是 $[0,1]$ 上的 open covering。例 3：$\mathcal F_1=\{(\frac1{n+1},\frac1{n-1})\mid n\ge2\}$ 非 $[0,\frac12]$ 上的 open covering；$\mathcal F_2=(-\delta,\delta)\cup\mathcal F_1$ 是，且存在 $N$ 使 $\frac1N<\delta$，$(-\delta,\delta)\cup\{(\frac1{n+1},\frac1{n-1})\mid 2\le n\le N\}$ 即覆蓋 $[0,\frac12]$。

【口頭】[▶ 1:19:16](https://youtu.be/5C1qNDwfITw?t=4756) 老師第一次學這個定理也很納悶：怎麼開一個、閉一個差別那麼大？慢慢去感覺「閉」的好處。Heine–Borel 定理引出 **compact** 的概念，在近代數學相當重要。

【Q&A】[▶ 1:22:00](https://youtu.be/5C1qNDwfITw?t=4920) 學生問：「那我挑一個比 $[0,1]$ 還大的開區間（例如 $(-5,12)$）不就蓋住了？」老師：covering 是**別人給你的**，不一定那麼好；你只能從給定的 $\mathcal F$ 裡挑有窮個，不能自己另外造一個開區間來蓋。

**證明的想法** [▶ 1:20:24](https://youtu.be/5C1qNDwfITw?t=4824)：若不能被有窮個蓋住，二等分，一定有一段不能被有窮個蓋住；再二等分……得到區間套，每一個都不能被有窮個蓋住；但區間套逼出一點，這一點被某一個開區間蓋住，那個開區間就把夠小的區間整個蓋住了，矛盾。

**證明** [▶ 1:25:56](https://youtu.be/5C1qNDwfITw?t=5156)：

1. 若不然，$[a,b]$ 不能被任意 $\mathcal F$ 中有窮個開區間所覆蓋。
2. 將 $[a,b]$ 二等分，其中必有一等分（取閉區間）不能被 $\mathcal F$ 中有窮個開集蓋住，令其為 $I_1=[a_1,b_1]$，$|I_1|=b_1-a_1=\frac{b-a}2$。 [▶ 1:26:30](https://youtu.be/5C1qNDwfITw?t=5190)
3. 再將 $I_1$ 二等分，其中必有一等分不能被 $\mathcal F$ 中有窮個開集蓋住，令其為 $I_2=[a_2,b_2]$，$|I_2|=\frac{b-a}{2^2}$。 [▶ 1:27:42](https://youtu.be/5C1qNDwfITw?t=5262)
4. 依此類推以致無窮，得區間套 $I_1\supset I_2\supset\cdots$，$I_n$ 不能被 $\mathcal F$ 中有窮個區間蓋住，$|I_n|=\frac{b-a}{2^n}\to0$。由區間套定理，$\exists x_0\in\mathbb R$ 使 $\bigcap I_n=\{x_0\}$。 [▶ 1:29:15](https://youtu.be/5C1qNDwfITw?t=5355)
5. $x_0\in I_n\subset[a,b]$，$\mathcal F$ 覆蓋 $[a,b]$，因此 $\exists I\in\mathcal F$ 使 $x_0\in I$。 [▶ 1:31:58](https://youtu.be/5C1qNDwfITw?t=5518)
6. 設 $I=(\alpha,\beta)$。$\lim a_n=\lim b_n=x_0$，故 $I_n=[a_n,b_n]\subset(\alpha,\beta)=I$ 當 $n$ 夠大。 [▶ 1:32:30](https://youtu.be/5C1qNDwfITw?t=5550)
7. 方才不是說 $I_n$ 不能被 $\mathcal F$ 中有窮個開區間蓋住嗎？怎麼現在竟然被一個 $I\in\mathcal F$ 蓋住了？矛盾。 $\square$ [▶ 1:33:35](https://youtu.be/5C1qNDwfITw?t=5615)

【口頭】[▶ 1:35:14](https://youtu.be/5C1qNDwfITw?t=5714) 給定一個 open covering 蓋住一個集合，如果總能 reduce 到 finite subcovering，就稱這個集合是 **compact**。從無窮降成有窮，有窮你就可以操作它，取最大最小，好處多多。這是近代數學很重要的引子，觀念清楚，將來數學學起來就輕鬆愉快。

【口頭】[▶ 1:24:22](https://youtu.be/5C1qNDwfITw?t=5062) 這門課叫「高等微積分」，名字取得不是很好：容易讓人以為就是大一微積分那些算算微分積分、求最大最小值。其實內容很不一樣，它要訓練你近代數學的觀念、技巧和方法；突然要你一五一十、規規矩矩，不能蒙混過關，很多同學一下子適應不來。要調適：多用功、多花時間，慢慢就會適應，不要一天到晚打電腦。

【講義補充】老師第一次讀 Heine–Borel 定理是 Johnson 1964 年版的微積分課本，「感到無限納悶，差那麼一點面目全非，好像在變把戲，弄出個有窮子覆蓋，有那麼重要嗎？」這個定理是近代數學 compact 概念的搖籃。無窮化有窮，有窮則可隨心所欲，可以取最大、可以取最小；最大的不會是無限大，最小不是 0，一切都在控制之中——「可以用它來伐南山之木，可以用它來採東海之珠，妙處無窮！」

---

## 8. 一頁速查表

- **商**：$\left|\frac1\phi-\frac1l\right|=\frac{|\phi-l|}{|l\phi|}$。**關鍵一步**：先令 $\frac l2<\phi<\frac{3l}2$（分母離開 0），得 $<\frac2{l^2}|\phi-l|$；再取 $|\phi-l|<\frac{l^2}2\varepsilon$。
- **連續**：$\lim_{x\to x_0}f=f(x_0)$。閉區間上：中間值、最大最小值、（下一集）均勻連續。
- **固定點**：$f([a,b])\subset[a,b]$ ⇒ $g=f-x$ 用中間值定理。推廣：Brouwer（單位球，輪胎不行）。
- **均勻連續**：$\delta$ 只與 $\varepsilon$ 有關、與點無關。否定：$\exists\varepsilon\ \forall\delta\ \exists x,y$，$|x-y|<\delta$ 但 $|f(x)-f(y)|\ge\varepsilon$。
- **$\frac1x$ 在 $(0,1)$ 非均勻連續**：$\varepsilon=1$，$x<\frac\delta2$，$y=x+\frac\delta2$，差 $>\frac1\delta>1$。
- **定理 4.11**：$|f'|\le M$ ⇒ $\delta=\frac\varepsilon M$。
- **Heine–Borel**：$[a,b]$ 的任一 open covering 有 finite subcovering。**關鍵一步**：二分不能有窮覆蓋的那半 → 區間套 → $x_0\in I\in\mathcal F$ → $I_n\subset I$，矛盾。開區間不行：$\{(\frac1{n+1},\frac1{n-1})\}$ 蓋 $(0,1)$。

---

## 9. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| Heine–Borel ⇒ 閉區間上連續函數均勻連續（定理 4.13） | 第 13 集 |
| 均勻連續 ⇒ 積分存在 | 第 14 集「打通督脈」 |
| compact | 第 15 集起 $\mathbb R^n$ 的 Topology、第 19 集起 Metric Space |
| Banach space、固定點 | 第 26 集收縮映射定理 |
| Weierstrass 逼近定理 | 後面章節（均勻收斂） |

---

## 附：本集一句話總結

> **商的極限要先讓分母離開 0；均勻連續要求一個「對所有點都夠用」的 $\delta$（$\frac1x$ 在 $(0,1)$ 做不到）；Heine–Borel 定理說閉區間的任何開覆蓋都能化成有窮個——這是 compact 概念的搖籃，也是打通督脈的關鍵。**

---

## ⚠️ 待確認清單

1. [▶ 15:20](https://youtu.be/5C1qNDwfITw?t=920) Weierstrass 生卒年「1815–1893」與「41 歲」發表論文，是老師口述，講義沒寫。
2. [▶ 1:16:14](https://youtu.be/5C1qNDwfITw?t=4574) 「開區間不行」的例子區間寫法聽不清，依講義例 3 重建。
3. [▶ 27:33](https://youtu.be/5C1qNDwfITw?t=1653) 處處不可導函數的確切寫法聽不清，筆記只寫想法。
4. 上課日期：逐字稿和講義都沒寫。

---

*筆記依據陳金次教授「高等微積分」單元 12 錄影逐字稿（whisper large-v3-turbo，1:36:42）與講義 `10_講義_極限的 ε－δ 語言(1).pdf` 整理。*
