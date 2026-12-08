---
course: 高等微積分（臺大數學系，101 學年度）
episode: 10
lecture: 單元 10
date: 待補
video: https://youtu.be/gfDVpd3iAoQ
notes: 講義 `9_講義_集合論的公理化.pdf` §3.9–3.10 pp. 22–23；`10_講義_極限的 ε－δ 語言(1).pdf`（第四章 極限、連續與督脈的貫通）§4.1「極限」pp. 1–4
---

# 第 10 集 · 單元 10：極限的 ε–δ 語言 [▶ 影片](https://youtu.be/gfDVpd3iAoQ)

← 上一集：[09](09-power-set-cantor-set-algebraic-numbers.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[11](11-basic-properties-of-limits.md) →

> **課程**：高等微積分（Advanced Calculus），臺大數學系，NTU OCW 101 學年度 — 第 10 集
> **講者**：陳金次教授
> **來源**：YouTube 錄影逐字稿（1:34:31，whisper large-v3-turbo）＋ 講義 `9_講義` pp. 22–23、`10_講義_極限的 ε－δ 語言(1).pdf` pp. 1–4
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【課堂討論】` 講者問、學生答
> - `【講義補充】` 講義有、課堂沒講
> - `⚠️ 逐字稿缺字` 字幕聽錯；寫出原字幕和修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：「ε（epsilon）」聽成「一重／一種／1分／IPSON／ipStone」，「δ（delta）」聽成「data／データ／一種data」，「Gödel」聽成「Gordier／Godea／Rodea／Gordia」，「Continuum Hypothesis」聽成「continual hypothesis／Condrior Hypothesis」，「Weierstrass」聽成「where trust」，「Bolzano」聽成「Bossano」，「Cauchy」聽成「Coshi」，「先天設定」聽成「心靈設定／限定設定」，「分母」聽成「婚姆／孔母／父母」，「相容（consistent）」聽成「香榮／康西斯頓」。以下一律用正確的字。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 第三章收尾：Gödel 與 Cohen](#1-第三章收尾gödel-與-cohen)
- [2. 極限講不清楚的兩百年](#2-極限講不清楚的兩百年)
- [3. 定義 4.1：ε–δ 語言](#3-定義-41εδ-語言)
- [4. 例 1：$\lim_{x\to2}x^2=4$（兩種解法）](#4-例-1lim_x2x24兩種解法)
- [5. 例 2：$\lim_{x\to1}\frac{x}{x^2+1}=\frac12$](#5-例-2lim_x1fracxx21frac12)
- [6. 例 3：$\lim_{x\to3}\frac{x}{\sqrt{x^2-x-5}}=3$](#6-例-3lim_x3fracxsqrtx2-x-53)
- [7. 一頁速查表](#7-一頁速查表)
- [8. 與後續集數的連結](#8-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 講義 |
|---|---|---|
| Gödel、CH、Cohen；兩人的晚年 | [▶ 00:00](https://youtu.be/gfDVpd3iAoQ?t=0) | `9_講義` §3.9–3.10 |
| 極限的歷史、主從顛倒 | [▶ 27:37](https://youtu.be/gfDVpd3iAoQ?t=1657) | §4.1 pp. 1–2 |
| 定義 4.1 | [▶ 42:09](https://youtu.be/gfDVpd3iAoQ?t=2529) | p. 2 |
| 例 1 看圖說故事／不等式 | [▶ 45:29](https://youtu.be/gfDVpd3iAoQ?t=2729) | pp. 2–3 |
| 例 2 | [▶ 1:05:44](https://youtu.be/gfDVpd3iAoQ?t=3944) | p. 4 |
| 例 3（開根號） | [▶ 1:11:09](https://youtu.be/gfDVpd3iAoQ?t=4269) | p. 4 |

---

## 1. 第三章收尾：Gödel 與 Cohen

[▶ 00:00](https://youtu.be/gfDVpd3iAoQ?t=0)

**Gödel 不完備定理的範圍** [▶ 02:12](https://youtu.be/gfDVpd3iAoQ?t=132)：1931 年 Gödel 的論文震驚了那個時代——當時包括 Hilbert 在內很多人都在做「完備」的工作，想建立一套包羅萬象的邏輯系統。但要注意：

- 不完備定理是針對**算術系統**（含自然數的加法、乘法運算）：任何涵蓋它的公理系統都不完備。
- **平面幾何的公理系統是完備的**：歐幾里得的五大公設不夠，後來 Hilbert 整理出比較完整的公理化系統，那是完備的。 [▶ 02:45](https://youtu.be/gfDVpd3iAoQ?t=165)

講義（§3.9）簡言之：

> Arithmetic system is incomplete.
> Elementary geometric system is complete.

**CH 的結局** [▶ 04:18](https://youtu.be/gfDVpd3iAoQ?t=258)：ZFC 是不完備的。1940 年 Gödel 證明 CH 與 ZFC **相容**（consistent，沒有矛盾）；1963 年 Paul Cohen 證明 CH 與 ZFC **獨立**（independent，不能被證明）。所以 CH 在這個系統下不能被證明、也不能被否定，跟歐氏幾何的平行公理一樣。我們現有的數學接受 CH：可列的無窮大（自然數）之後就是實數的無窮大，中間沒有另一層。 [▶ 07:44](https://youtu.be/gfDVpd3iAoQ?t=464)

【口頭】[▶ 08:26](https://youtu.be/gfDVpd3iAoQ?t=506) Cohen 是老師在 Stanford 讀書時的老師，非常聰明。據說他做 Continuum Hypothesis 時廢寢忘食、一頭散髮、滿臉鬍子，做學問做到忘我。

**von Neumann 的評語** [▶ 13:06](https://youtu.be/gfDVpd3iAoQ?t=786)：Gödel 在 Königsberg 演講時，在座大概只有 von Neumann 能了解他在講什麼，他非常欣賞 Gödel 的才華（講義 §3.10）：

> "Kurt Gödel's achievement in modern logic is singular and monumental; indeed, it is more than a monument, it is a landmark which will remain visible far in space and time."

【口頭】「像一座燈塔，在可見的未來你都還看得到它。」普林斯頓高等研究院有人說，他到研究院主要就是為了下班時能和 Gödel 一起散步回家、邊走邊聊（⚠️ 待確認：逐字稿說是「一位很出名的經濟學家臨終時告訴愛因斯坦」，聽不清是誰說的）。 [▶ 13:40](https://youtu.be/gfDVpd3iAoQ?t=820)

**兩位大師的晚年**（講義 §3.10） [▶ 14:41](https://youtu.be/gfDVpd3iAoQ?t=881)：Gödel 晚年深受精神疾病所苦，懷疑有人要在食物中下毒害他，除了太太外不吃任何人提供的食物。1977 年冬，太太因病住院，他不再進食，餓到體重只剩 65 磅（約 29 公斤），就這樣結束了光彩的一生。集合論的兩位大師都以悲劇結束人生，想來令人惋惜。

【口頭】（濃縮）

- **屈原與漁父** [▶ 15:41](https://youtu.be/gfDVpd3iAoQ?t=941)：《楚辭·漁父》中屈原「顏色憔悴，形容枯槁」，以現代醫學語言說應是嚴重的憂鬱症。漁父勸他「聖人不凝滯於物，而能與世推移」，屈原不聽；漁父唱「滄浪之水清兮，可以濯吾纓；滄浪之水濁兮，可以濯吾足」而去。漁父是得道高人，告訴他生命不必這麼執著——「退一步，海闊天空」，可是當局者迷，這一步真不容易。
- **學會收放** [▶ 18:55](https://youtu.be/gfDVpd3iAoQ?t=1135)：功課壓力太大就少選一門課，別人四年畢業，「我了不起六年畢業，有什麼關係」；感情上，真心愛人，但人家不愛你時要反過來祝福他也祝福自己，絕不可以傷害對方。老師舉了幾個學生和社會上因感情或壓力走上絕路、甚至傷人的例子，感嘆生命不該這樣走。
- **做學問不要燃燒生命** [▶ 22:04](https://youtu.be/gfDVpd3iAoQ?t=1324)：Cantor 和 Gödel 做學問做到拔不出來。做不出來就放開它，出去走走、曬曬陽光，說不定靈光一閃就解決了。依道家的觀點人不需要燃燒生命，但像屈原那樣燃燒也可歌可泣，對錯難論。
- **苦難不是壞事** [▶ 23:42](https://youtu.be/gfDVpd3iAoQ?t=1422)：沒有經歷顛沛流離，杜甫寫不出那些感人的詩篇。周文王被紂王囚於羑里，史書說他「幽而演易」：幽而不昏，所以度過難關、成就大業。
- **Cohen 的結局** [▶ 25:47](https://youtu.be/gfDVpd3iAoQ?t=1547)：Cohen 活得滿健康的，七十幾歲時爬上屋頂修漏水，不小心摔下來過世。「人老了最好不要爬上爬下。」

---

## 2. 極限講不清楚的兩百年

[▶ 27:37](https://youtu.be/gfDVpd3iAoQ?t=1657)

微積分誕生於 1670 年代（Newton 與 Leibniz），不論微分或積分都牽涉到極限。就微分來說，一開始就碰到導數：

$$
f'(a)=\lim_{x\to a}\frac{f(x)-f(a)}{x-a}.
$$

當時的數學家憑直覺做數學，邏輯上無法把極限講清楚，受到很大的批評。 [▶ 29:15](https://youtu.be/gfDVpd3iAoQ?t=1755)

【課堂討論】[▶ 30:20](https://youtu.be/gfDVpd3iAoQ?t=1820) 老師找沒學過 ε–δ 的同學：

- 「$\lim_{x\to2}x^2$ 等於多少？」「4。」「你怎麼知道？」「把 2 代進去。」
- 「$\lim_{x\to0}\frac{\sin x}{x}$ 呢？」「1，用羅必達。」「你怎麼不把 0 代進去？」
- 老師：你的意思是 $x$ 是 $1.9$ 時，$1.9^2$ 大概很接近 4，對吧？但**你不能把 2 代進去**。 [▶ 32:20](https://youtu.be/gfDVpd3iAoQ?t=1940)

**為什麼不能代進去** [▶ 32:50](https://youtu.be/gfDVpd3iAoQ?t=1970)：極限是研究函數**在 $a$ 點附近的行為**，不是把 $a$ 代進去。例：
$$
f(x)=\begin{cases}1, & x=0\\ 0, & x\ne0\end{cases}
$$
$\lim_{x\to0}f(x)=0$（左右兩邊過來都是 0），但 $f(0)=1$。$x^2$ 剛好連續，代進去答案碰巧對。 [▶ 34:30](https://youtu.be/gfDVpd3iAoQ?t=2070)

【講義補充】$\frac{\sin x}{x}$ 的數值表：$x=1$：$0.84147\ldots$；$0.5$：$0.95885\ldots$；$0.1$：$0.99833\ldots$；$0.05$：$0.9995833\ldots$；$0.01$：$0.9998333\ldots$；$0.005$：$0.9999583\ldots$；$0.0001$：$0.9999999\ldots$。可見 $x$ 很接近 0 時，$\frac{\sin x}x$ 會很接近 1。

**主從顛倒** [▶ 35:32](https://youtu.be/gfDVpd3iAoQ?t=2132)：

- 直覺說法：「$x$ 很接近 $a$ 的時候，$f(x)$ 會隨著接近 $l$。」好像 $x$ 是引擎，$f(x)$ 是被帶著跑的車子：**$x$ 是主，$f(x)$ 是從**。這種想法之下，極限永遠講不清楚。
- 到 1820 年代，Bolzano、Cauchy 等人提出新觀點，有了 ε–δ 語言的出現，**把主從反過來看**；1860 年 Weierstrass 才嚴格地用今日的 ε–δ 語言處理極限問題。 [▶ 37:00](https://youtu.be/gfDVpd3iAoQ?t=2220)
- 反過來說：「$f(x)$ 可以任意地接近 $l$，只要 $x$ 夠接近 $a$。」即「$|f(x)-l|$ 可以任意地小，只要 $|x-a|$ 夠小。」 [▶ 39:44](https://youtu.be/gfDVpd3iAoQ?t=2384)

講義的比喻：$f(x)-l$ 是我們的公主，$x-a$ 是僕人；公主想休息（$|f(x)-l|<\varepsilon$），僕人必須鋪好床（找出 $\delta$ 來）。 [▶ 41:39](https://youtu.be/gfDVpd3iAoQ?t=2499)

【口頭】[▶ 44:28](https://youtu.be/gfDVpd3iAoQ?t=2668) 從 1670 年代到 1820 年才講清楚，中間 150 年（講義：「這個彎，轉了將近 200 年」）。文明的腳步有時很慢：集合論一下子出了很多人才，但「誰主誰從」這一步像蝸牛一樣。

講義：ε–δ 語言是現代數學分析必備的工具，是基本功。拳要打的好，馬步要立得穩；希望同學在進入近代分析學之前務必把這馬步給蹲好。

---

## 3. 定義 4.1：ε–δ 語言

[▶ 42:09](https://youtu.be/gfDVpd3iAoQ?t=2529)

**定義 4.1**：設 $f(x)$ 為定義在 $a$ 點附近的實函數。我們說 $\lim_{x\to a}f(x)=l$，若給定任意正數 $\varepsilon>0$，恆可找到 $\delta>0$ 使

$$
|f(x)-l|<\varepsilon\qquad\text{當 }0<|x-a|<\delta .
$$

- **$\delta$ 隨 $\varepsilon$ 而變**，也和 $a$ 有關：$\delta=\delta(\varepsilon,a)$。不同的 $\varepsilon$ 所需的 $\delta$ 不同。 [▶ 43:25](https://youtu.be/gfDVpd3iAoQ?t=2605)
- **$0<|x-a|$ 不能省**：研究 $x\to a$ 時 $x$ 不能等於 $a$（上面 $f(0)=1$ 的例子：對 $\varepsilon=\frac12$，$x=0$ 這一點必須排除，否則 $|f(0)-0|=1\not<\frac12$）。 [▶ 42:09](https://youtu.be/gfDVpd3iAoQ?t=2529)

**圖示** [▶ 46:02](https://youtu.be/gfDVpd3iAoQ?t=2762)：$|f(x)-l|<\varepsilon$ 就是 $l-\varepsilon<f(x)<l+\varepsilon$；條件是 $a-\delta<x<a+\delta$，$x\ne a$。在 $y=l\pm\varepsilon$ 兩條水平線之間，函數圖形對應到 $x$ 軸上一段區間（黃色區間）；但定義要的是**以 $a$ 為中心的對稱區間**，所以取 $\delta$ 不超過 $a$ 到該區間兩端距離中較小的那個。 [▶ 47:47](https://youtu.be/gfDVpd3iAoQ?t=2867)

【口頭】[▶ 49:20](https://youtu.be/gfDVpd3iAoQ?t=2960) 有同學 email 問習題有沒有解答。今年習題重編，助教也是研究生，短時間寫不出全部解答；老師今天中午和下週四中午留下來回答習題問題。「主要是一個觀念，觀念打通，問題就解了。」

---

## 4. 例 1：$\lim_{x\to2}x^2=4$（兩種解法）

### 解 1：看圖說故事

[▶ 52:02](https://youtu.be/gfDVpd3iAoQ?t=3122)

給定 $\varepsilon>0$，水平線 $y=4-\varepsilon$、$y=4+\varepsilon$ 與拋物線 $y=x^2$ 分別相交於 $P_1(x_1,4-\varepsilon)$、$P_2(x_2,4+\varepsilon)$，$x_1=\sqrt{4-\varepsilon}$，$x_2=\sqrt{4+\varepsilon}$（設 $\varepsilon<4$）。

令 $\delta=\min\{x_2-2,\ 2-x_1\}=x_2-2$。則當 $|x-2|<\delta$，$x\ne2$ ⇒ $x\in(x_1,x_2)$，有 $-\varepsilon<x^2-4<\varepsilon$，即 $|x^2-4|<\varepsilon$。 $\square$ [▶ 54:51](https://youtu.be/gfDVpd3iAoQ?t=3291)

【口頭】[▶ 56:40](https://youtu.be/gfDVpd3iAoQ?t=3400) 看圖說故事很直接，**但不是好方法**：每個函數都要做圖，有些函數不知道圖怎麼畫，等你畫完十分鐘已經過去了，考試時十分鐘很珍貴。

### 解 2：利用不等式（正規做法）

[▶ 57:51](https://youtu.be/gfDVpd3iAoQ?t=3471)

**分析**：給定 $\varepsilon$，要找 $\delta$ 使 $|x^2-4|<\varepsilon$ 當 $0<|x-2|<\delta$。

$$
|x^2-4|=|x-2|\,|x+2| .
$$

$|x-2|$ 是你要控制的東西；$|x+2|$「很討厭，在這邊作怪」，要把它收掉。怎麼收？**限制 $x$ 在 2 附近**——研究極限不必考慮所有實數。 [▶ 59:03](https://youtu.be/gfDVpd3iAoQ?t=3543)

1. **先天設定**：$|x-2|<1$，即 $x\in(1,3)$。 (1) [▶ 1:01:18](https://youtu.be/gfDVpd3iAoQ?t=3678)
2. 由 (1)，$|x+2|<5$，所以 [▶ 1:02:00](https://youtu.be/gfDVpd3iAoQ?t=3720)
$$
|x^2-4|=|x+2|\,|x-2|<5|x-2| . \tag{2}
$$
3. 給定 $\varepsilon>0$，欲找 $\delta>0$ 使 $|x^2-4|<\varepsilon$。根據 (2)，只要 $5|x-2|<\varepsilon$，即只要
$$
|x-2|<\frac\varepsilon5 . \tag{3}
$$
4. 「啊哈！給定 $\varepsilon>0$，只要取 $\delta=\varepsilon/5$ 就可以滿足所需了」——**不要高興太早**。(3) 之所以成立是因為有 (1)，飲水要思源。例如 $\varepsilon=10$，$\delta=\varepsilon/5=2$ 已經越過了 (1) 的範圍，此時 (3) 不再成立！ [▶ 1:03:32](https://youtu.be/gfDVpd3iAoQ?t=3812)
5. 怎麼辦？「吃果子拜樹頭」，從 (1) 出發：取 [▶ 1:04:05](https://youtu.be/gfDVpd3iAoQ?t=3845)
$$
\delta=\min\left\{1,\frac\varepsilon5\right\}.
$$
則 $0<|x-2|<\delta$ ⇒ (1) 成立 ⇒ (2)(3) 的估計成立 ⇒ $|x^2-4|<\varepsilon$。一切稱心如意，可以「啊哈」了。 $\square$

【口頭】[▶ 1:05:13](https://youtu.be/gfDVpd3iAoQ?t=3913) $\varepsilon$ 通常很小，但它是任意給的；$\varepsilon$ 若是 10，$\delta$ 就變 2，不在先天設定底下，下面的估計就出問題，所以要再取一次 minimum。

**Remark**（講義）：解 1 利用圖形找 $\delta$，看似簡單清晰，但不同函數不同圖形，並無規則可循，稍微複雜的函數要畫出圖形並不容易。解 2 利用不等式的估計找 $\delta$，不用畫圖，是處理 ε–δ 問題的正道。

---

## 5. 例 2：$\lim_{x\to1}\frac{x}{x^2+1}=\frac12$

[▶ 1:05:44](https://youtu.be/gfDVpd3iAoQ?t=3944)

1. （先天設定 $|x-1|<1$，即 $0<x<2$。）
2. 通分：[▶ 1:07:37](https://youtu.be/gfDVpd3iAoQ?t=4057)
$$
\left|\frac{x}{x^2+1}-\frac12\right|=\left|\frac{2x-x^2-1}{2(x^2+1)}\right|=\frac{(x-1)^2}{2(x^2+1)}<\frac{(x-1)^2}{2}.
$$
（分母的 $x^2$ 丟掉，分母變小，分數變大。）
3. 這個估計和 (1) 無關——這題很巧，只有 $(x-1)$ 跑出來，**先天設定是多餘的**。 [▶ 1:08:49](https://youtu.be/gfDVpd3iAoQ?t=4129)
4. 若 $\frac{(x-1)^2}2<\varepsilon$，即 $|x-1|<\sqrt{2\varepsilon}$，則 $\left|\frac x{x^2+1}-\frac12\right|<\varepsilon$。因此給定 $\varepsilon>0$，取 $\delta=\sqrt{2\varepsilon}$ 即為所求。 $\square$ [▶ 1:09:26](https://youtu.be/gfDVpd3iAoQ?t=4166)

---

## 6. 例 3：$\lim_{x\to3}\frac{x}{\sqrt{x^2-x-5}}=3$

[▶ 1:11:09](https://youtu.be/gfDVpd3iAoQ?t=4269)

【口頭】你不要再去做圖了，做圖會耗盡你很多時間，就規規矩矩來。 [▶ 1:12:57](https://youtu.be/gfDVpd3iAoQ?t=4377)

**分子有理化** [▶ 1:14:01](https://youtu.be/gfDVpd3iAoQ?t=4441)：

$$
\left|\frac{x}{\sqrt{x^2-x-5}}-3\right|=\left|\frac{x-3\sqrt{x^2-x-5}}{\sqrt{x^2-x-5}}\right|=\left|\frac{x^2-9(x^2-x-5)}{\sqrt{x^2-x-5}\left(x+3\sqrt{x^2-x-5}\right)}\right|
$$

分子 [▶ 1:16:16](https://youtu.be/gfDVpd3iAoQ?t=4576)：$|x^2-9(x^2-x-5)|=|8x^2-9x-45|=|x-3|\,|8x+15|$。

**先天設定要避開分母的零點** [▶ 1:25:36](https://youtu.be/gfDVpd3iAoQ?t=5136)：

- 老師先設 $|x-3|<1$（$2<x<4$），估計分子 $<47|x-3|$，分母 $>1$，得 $\delta=\min\{1,\frac\varepsilon{47}\}$。 [▶ 1:21:36](https://youtu.be/gfDVpd3iAoQ?t=4896)
- 【課堂討論】學生指出：$x^2-x-5$ 在 $x=2$ 是負的、在 $x=4$ 是正的，所以 $(2,4)$ 中有一個根，分母會變 0！老師：「這個先天設定需要修正一下，謝謝那個同學。」用計算機算出根約 $2.79$，所以先天設定要縮小，避開零點，改成 $|x-3|<\frac15$（$2.8<x<3.2$）。 [▶ 1:26:40](https://youtu.be/gfDVpd3iAoQ?t=5200)
- 老師接著要找分母在這個範圍的最小值 $m$，請同學用計算機算；下課前沒有算完。 [▶ 1:30:41](https://youtu.be/gfDVpd3iAoQ?t=5441)

【講義補充】講義的完整做法（先天設定取 $\frac1{10}$）：

1. $x^2-x-5=0$ 有正根 $x\approx2.7913$。考慮先天設定：$|x-3|<\frac1{10}$，即 $2.9<x<3.1$，以避開此根。
2. 分子：$|8x^2-9x-45|=|(x-3)(8x+15)|<|x-3|(8\cdot3.1+15)=39.8|x-3|<40|x-3|$。
   分母：$\sqrt{x^2-x-5}\left(x+3\sqrt{x^2-x-5}\right)>3(x^2-x-5)>x^2-x-5>(2.9)^2-(2.9)-5=0.51>0.5$。
   故
$$
\left|\frac{x}{\sqrt{x^2-x-5}}-3\right|<80|x-3|<\varepsilon\qquad\text{當 }|x-3|<\frac\varepsilon{80}.
$$
3. 給定 $\varepsilon>0$，取 $\delta=\min\left\{\frac1{10},\frac\varepsilon{80}\right\}$，則 $0<|x-3|<\delta$ ⇒ 先天設定成立 ⇒ 分子、分母估計成立 ⇒ $\left|\frac{x}{\sqrt{x^2-x-5}}-3\right|<80|x-3|<\varepsilon$。 $\square$

> 以下**不是逐字稿內容**：講義分母估計那一步，$x+3\sqrt{x^2-x-5}>3\sqrt{x^2-x-5}$，所以分母 $>3(x^2-x-5)$；又 $x^2-x-5$ 在 $x>\frac12$ 遞增，在 $(2.9,3.1)$ 上 $>(2.9)^2-2.9-5=0.51$。

---

## 7. 一頁速查表

- **$\lim_{x\to a}f(x)=l$**：$\forall\varepsilon>0\ \exists\delta>0$，$0<|x-a|<\delta\Rightarrow|f(x)-l|<\varepsilon$。$\delta=\delta(\varepsilon,a)$；$0<|x-a|$ 不可省。
- **主從顛倒**：$f(x)-l$ 是公主（主），$x-a$ 是僕人（從）。
- **標準流程**：(1) 先天設定 $|x-a|<r$，把作怪的因子控制住；(2) 估計 $|f(x)-l|<K|x-a|$；(3) **$\delta=\min\{r,\varepsilon/K\}$**（飲水思源，不可只取 $\varepsilon/K$）。
- **例 1**：$|x^2-4|<5|x-2|$（$|x-2|<1$），$\delta=\min\{1,\varepsilon/5\}$。
- **例 2**：$\left|\frac x{x^2+1}-\frac12\right|<\frac{(x-1)^2}2$，$\delta=\sqrt{2\varepsilon}$。
- **例 3**：先天設定須**避開分母零點**（根 $\approx2.79$）；講義 $\delta=\min\{\frac1{10},\frac\varepsilon{80}\}$。
- **Gödel**：算術系統不完備，初等幾何系統完備。CH：Gödel 1940 相容、Cohen 1963 獨立。

---

## 8. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| ε–δ 語言、ε–N 語言 | 第 11 集：$x\to\infty$、數列極限、Cauchy 準則、夾擠定理、極限四則 |
| 先天設定（控制分母離開 0） | 第 11 集定理 4.2(c) $\lim\frac1{\phi(x)}=\frac1l$ |
| $\delta$ 和 $a$ 有關 | 第 13 集均勻連續：能否找到和 $x_0$ 無關的 $\delta$ |
| 極限 ⇔ 數列極限 | 習題四第 4 題 |

---

## 附：本集一句話總結

> **極限講不清楚了將近兩百年，直到把主從倒過來——「$|f(x)-l|$ 要多小都行，只要 $|x-a|$ 夠小」；做 ε–δ 題目的正道是先天設定、不等式估計、最後 $\delta$ 取 min。**

---

## ⚠️ 待確認清單

1. [▶ 00:30](https://youtu.be/gfDVpd3iAoQ?t=30) 老師把 1931 年會議地點描述成萊茵河畔、波昂對面（羅蕾萊傳說）；講義寫 Königsberg。兩者是否同一地待確認。
2. [▶ 13:40](https://youtu.be/gfDVpd3iAoQ?t=820) 「為了和 Gödel 散步回家才到研究院」這句話是誰說的，逐字稿不清。
3. [▶ 1:30:41](https://youtu.be/gfDVpd3iAoQ?t=5441) 例 3 課堂版（先天設定 $\frac15$）沒有算完，筆記補上講義版。
4. 上課日期：逐字稿和講義都沒寫。

---

*筆記依據陳金次教授「高等微積分」單元 10 錄影逐字稿（whisper large-v3-turbo，1:34:31）與講義 `9_講義_集合論的公理化.pdf`、`10_講義_極限的 ε－δ 語言(1).pdf` 整理。*
