---
course: 高等微積分（臺大數學系，101 學年度）
episode: 28
lecture: 單元 28
date: 待補
video: https://youtu.be/E0tD76BbWKw
notes: 講義 `27_講義_正項級數(1).pdf`（第八章）§8.3.5 根式法（定理 8.6）、定理 8.7 與 Lemma（Root test 優於 Ratio test）、例 1–2；§8.4 交錯級數（Lemma、定理 8.8、例 3–5）；§8.5 絕對收斂與條件收斂、§8.5.1 重排（定理 8.9 敘述）pp. 9–15；`24_講義_連續函數諸性質(1).pdf` §7.6 例 3
---

# 第 28 集 · 單元 28：Root Test 優於 Ratio Test [▶ 影片](https://youtu.be/E0tD76BbWKw)

← 上一集：[27](27-series-of-positive-terms.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[29](29-rearrangement-dirichlet-cauchy-product.md) →

> **課程**：高等微積分（Advanced Calculus），臺大數學系，NTU OCW 101 學年度 — 第 28 集
> **講者**：陳金次教授
> **來源**：YouTube 錄影逐字稿（1:32:00，whisper large-v3-turbo）＋ 講義 `27_講義_正項級數(1).pdf` pp. 9–15
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【Q&A】` 學生提問與回答
> - `【講義補充】` 講義有、課堂沒講
> - `⚠️ 逐字稿缺字` 字幕聽錯；寫出原字幕和修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：「Heine–Borel」聽成「Heinberg」，「compact」聽成「compat／Campage」，「Baire」聽成「Bear／vair／BI」，「complete metric space」聽成「companied／Competence／Company matrix space」，「Picard」聽成「Picca／Pica」，「Peano」聽成「Piano」，「Arzelà–Ascoli」聽成「Archida／Archita Ascoli」，「ratio test」聽成「Ratial／Rachel-Taste／Retal test」，「root test」聽成「Loot test」，「交錯級數」聽成「教授技術／教授極數／交錯極數」，「遞減」聽成「d減／地減」，「Cauchy criterion」聽成「Cocci Criterion」，「重排（rearrangement）」聽成「重牌」，「條件收斂」聽成「條件受念」，「習題」聽成「席題／西地藥」，「收斂／發散」聽成「收念／受念／化散／花扇」。以下一律用正確的字。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 開場：寒梅與讀書；前半學期回顧](#1-開場寒梅與讀書前半學期回顧)
- [2. 更正：$y'=\sqrt y$ 的第二個解；Picard 與 Peano](#2-更正ysqrt-y-的第二個解picard-與-peano)
- [3. 更正：root test 只要看 limsup](#3-更正root-test-只要看-limsup)
- [4. Lemma 與定理 8.7：root test 優於 ratio test](#4-lemma-與定理-87root-test-優於-ratio-test)
- [5. 例子：ratio test 啞口無言](#5-例子ratio-test-啞口無言)
- [6. 正項級數五法總結](#6-正項級數五法總結)
- [7. 交錯級數](#7-交錯級數)
- [8. 三次方還收斂嗎？](#8-三次方還收斂嗎)
- [9. 絕對收斂、條件收斂、重排](#9-絕對收斂條件收斂重排)
- [10. 一頁速查表](#10-一頁速查表)
- [11. 與後續集數的連結](#11-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 講義 |
|---|---|---|
| 開場、回顧 | [▶ 00:00](https://youtu.be/E0tD76BbWKw?t=0) | — |
| 更正 $y'=\sqrt y$、Peano | [▶ 16:19](https://youtu.be/E0tD76BbWKw?t=979) | §7.6 例 3 |
| root test 只看 limsup | [▶ 21:23](https://youtu.be/E0tD76BbWKw?t=1283) | 定理 8.6 |
| Lemma、定理 8.7 | [▶ 26:59](https://youtu.be/E0tD76BbWKw?t=1619) | 定理 8.7 |
| 例子 | [▶ 37:06](https://youtu.be/E0tD76BbWKw?t=2226) | 例 1–2 |
| 五法總結 | [▶ 52:13](https://youtu.be/E0tD76BbWKw?t=3133) | — |
| 交錯級數 | [▶ 59:43](https://youtu.be/E0tD76BbWKw?t=3583) | 定理 8.8 |
| 三次方 | [▶ 1:07:55](https://youtu.be/E0tD76BbWKw?t=4075) | 例 3–5 |
| 絕對／條件收斂、重排 | [▶ 1:21:13](https://youtu.be/E0tD76BbWKw?t=4873) | §8.5 |

---

## 1. 開場：寒梅與讀書；前半學期回顧

[▶ 00:00](https://youtu.be/E0tD76BbWKw?t=0)

【口頭】溫室的花朵禁不起風雨吹打，寒風徹骨的老梅卻能開出撲鼻的異香。讀書也一樣：碰到問題左思右想，有一天靈光一閃解決了，你的 potential 就增加，看問題的深度就不一樣。高微的題目不簡單，做不出來沒關係，一定要想；跟同學討論、靈光一閃，那就是跳躍。

【口頭】[▶ 02:40](https://youtu.be/E0tD76BbWKw?t=160) 從開學到現在，「兩岸猿聲啼不住，輕舟已過萬重山」：從實數的建構到完備性，打通微積分的任督二脈；打通督脈時發現 Heine–Borel 定理，產生 compact 的概念——「微 compact，近代數學其當機矣」不是誇張。覆蓋是 topology 的行為，可以和 $\mathbb R^n$ 的完備性脫鉤，拿到 metric space 看：連續函數保 compact（最大最小值）、保 connected（中間值）。但 metric space 不是 $\mathbb R^n$，Cauchy 收斂不一定成立，再把它加進來就是 complete metric space。

【口頭】[▶ 05:43](https://youtu.be/E0tD76BbWKw?t=343) **Baire 定理的人生版**：complete metric space 是「自我感覺富有」的集合——用自己內在的 topology 看自己，不能寫成可數個 nowhere dense 的聯集。像 $\mathbb R$ 本身是 complete，但從 $\mathbb R^2$ 看它連一個 open set 都不含——不要叫比爾蓋茲、郭台銘來看你。自己覺得富有，就大方、樂於助人；雖然錢沒那麼多，我的善、我的樂跟他沒有差別。

【Q&A】[▶ 07:45](https://youtu.be/E0tD76BbWKw?t=465) 有同學問 complete metric space 是不是「自己感覺富有」。老師答：是，例如 $\mathbb R$ 自己看自己是富有的，不能從 $\mathbb R^2$ 的眼光看。

【口頭】[▶ 09:54](https://youtu.be/E0tD76BbWKw?t=594) 高微到級數之前比較難的是前面這段：抽象，從 $\varepsilon$-$\delta$ 換成「open 拉回是 open」看連續。做學問要懂得抽離，從更寬、更廣的層次看問題，慧眼就會出來。

【口頭】[▶ 12:00](https://youtu.be/E0tD76BbWKw?t=720) 很多病是自己 derive 出來的，例如憂鬱症。Baire 本人發現了「很快樂的 space」，自己卻不快樂：年輕時得了廣場恐懼症，35 歲後向 Dijon 大學請長假，50 歲退休，流浪在法國旅店度過餘生。保持積極快樂，妖魔鬼怪就纏不了身；信教有依靠不是壞事，但不要信到像牛被「穿鼻子」，仍然要活出自己的生命。

---

## 2. 更正：$y'=\sqrt y$ 的第二個解；Picard 與 Peano

[▶ 16:19](https://youtu.be/E0tD76BbWKw?t=979)

$y'=\sqrt y$，$y(0)=0$，$f(x,y)=\sqrt y$ 在 $y=0$ 不滿足 Lipschitz 條件：不存在 $M$ 使 $\sqrt y\le M y$（$y\to0^+$ 時 $\frac{\sqrt y}y\to\infty$，order 不對）。 [▶ 17:38](https://youtu.be/E0tD76BbWKw?t=1058)

兩個解： [▶ 18:50](https://youtu.be/E0tD76BbWKw?t=1130)

- $y\equiv0$；
- 分離變數：$\frac{dy}{\sqrt y}=dx$ ⇒ $2\sqrt y=x$ ⇒ $y=\frac14x^2$。

【口頭】「上次這個解解錯了。」 [▶ 19:20](https://youtu.be/E0tD76BbWKw?t=1160)

【口頭】[▶ 19:51](https://youtu.be/E0tD76BbWKw?t=1191) 解微分方程有兩個不同觀念：

- **Picard method**：用收縮寫像（固定點）定理；$f$ 對 $y$ 滿足 Lipschitz 條件，解就唯一。
- **Peano method**：用 Euler 折線去逼近，再用 **Arzelà–Ascoli 定理**取收斂子函數列；不需要 Lipschitz 條件，只要連續（但不保證唯一）。講 Arzelà–Ascoli 時如果有時間再介紹。 [▶ 20:22](https://youtu.be/E0tD76BbWKw?t=1222)

---

## 3. 更正：root test 只要看 limsup

[▶ 21:23](https://youtu.be/E0tD76BbWKw?t=1283)

【口頭】上次定理寫得太猛：root test 不需要 liminf，只要 limsup。

**定理 8.6（root test）**：$a_n\ge0$，$r=\limsup\sqrt[n]{a_n}$。

- (i) $r<1$ ⇒ 收斂；
- (ii) $r>1$ ⇒ 發散；
- (iii) $r=1$ 不定。

**證明 (ii)** [▶ 22:30](https://youtu.be/E0tD76BbWKw?t=1350)：

1. 取 $\varepsilon$ 夠小使 $\lambda=r-\varepsilon>1$。
2. limsup 左邊一點點有無窮多項 ⇒ 存在無窮多個 $n$，$\sqrt[n]{a_n}>\lambda$ ⇒ $a_n>\lambda^n>1$。 [▶ 23:31](https://youtu.be/E0tD76BbWKw?t=1411)
3. ⇒ $a_n\not\to0$。級數收斂則 $a_n\to0$，所以發散。 $\square$ [▶ 24:56](https://youtu.be/E0tD76BbWKw?t=1496)

【口頭】[▶ 25:28](https://youtu.be/E0tD76BbWKw?t=1528) 注意：root test 純粹看 limsup 就足以斷定——小於 1 收斂、大於 1 發散、等於 1 不定，判定得非常好。ratio test 要看 limsup $<1$ 收斂、liminf $>1$ 發散；liminf $\le1\le$ limsup 時中間有一個空隙，沒辦法判斷。

---

## 4. Lemma 與定理 8.7：root test 優於 ratio test

[▶ 26:59](https://youtu.be/E0tD76BbWKw?t=1619)

**Lemma**：$a_n>0$ ⇒
$$
\liminf\frac{a_{n+1}}{a_n}\le\liminf\sqrt[n]{a_n}\le\limsup\sqrt[n]{a_n}\le\limsup\frac{a_{n+1}}{a_n}.
$$

**證明（右邊不等式）** [▶ 28:29](https://youtu.be/E0tD76BbWKw?t=1709)：

1. 令 $r=\limsup\frac{a_{n+1}}{a_n}$（有限），給定 $\varepsilon>0$，$\lambda=r+\varepsilon$。$r+\varepsilon$ 右邊只有有窮項 ⇒ $\exists N$，$\frac{a_{n+1}}{a_n}<\lambda$（$n\ge N$）。 [▶ 29:03](https://youtu.be/E0tD76BbWKw?t=1743)
2. $a_{N+1}<\lambda a_N$，$a_{N+2}<\lambda^2a_N$，……，$a_{N+k}<\lambda^ka_N$。 [▶ 30:14](https://youtu.be/E0tD76BbWKw?t=1814)
3. 開 $N+k$ 次方： [▶ 31:16](https://youtu.be/E0tD76BbWKw?t=1876)
$$
\sqrt[N+k]{a_{N+k}}<\lambda^{\frac k{N+k}}\cdot a_N^{\frac1{N+k}} .
$$
4. $k\to\infty$：$\lambda^{\frac k{N+k}}\to\lambda$，$a_N^{\frac1{N+k}}\to1$ ⇒ $\limsup\sqrt[n]{a_n}\le\lambda=r+\varepsilon$。 [▶ 31:52](https://youtu.be/E0tD76BbWKw?t=1912)
5. $\varepsilon$ 任意 ⇒ $\limsup\sqrt[n]{a_n}\le r$。 $\square$ [▶ 33:05](https://youtu.be/E0tD76BbWKw?t=1985)

左邊不等式同理；中間 liminf $\le$ limsup 顯然。 [▶ 33:40](https://youtu.be/E0tD76BbWKw?t=2020)

**定理 8.7（root test 優於 ratio test）** [▶ 34:24](https://youtu.be/E0tD76BbWKw?t=2064)：

- ratio test 判斷收斂（$\limsup\frac{a_{n+1}}{a_n}<1$）⇒ $\limsup\sqrt[n]{a_n}<1$，root test 也判斷收斂。
- ratio test 判斷發散（$\liminf\frac{a_{n+1}}{a_n}>1$）⇒ $\limsup\sqrt[n]{a_n}\ge\liminf\sqrt[n]{a_n}>1$，root test 也判斷發散。 [▶ 36:06](https://youtu.be/E0tD76BbWKw?t=2166)

【口頭】「你 ratio test 可以判斷的，我 root test 都辦得到。」 [▶ 37:06](https://youtu.be/E0tD76BbWKw?t=2226)

---

## 5. 例子：ratio test 啞口無言

[▶ 37:06](https://youtu.be/E0tD76BbWKw?t=2226)

**例 1（收斂）**：
$$
\sum a_n=\frac12+\frac13+\frac1{2^2}+\frac1{3^2}+\frac1{2^3}+\frac1{3^3}+\cdots
$$

- **ratio test** [▶ 38:16](https://youtu.be/E0tD76BbWKw?t=2296)：$\frac{a_{n+1}}{a_n}$ 依序是 $\frac23,\frac3{2^2},\frac{2^2}{3^2},\frac{3^2}{2^3},\frac{2^3}{3^3},\frac{3^3}{2^4},\dots$
  - $\limsup=\lim\frac{3^n}{2^{n+1}}=\infty$； [▶ 39:50](https://youtu.be/E0tD76BbWKw?t=2390)
  - $\liminf=\lim\left(\frac23\right)^n=0$。 [▶ 40:20](https://youtu.be/E0tD76BbWKw?t=2420)
  - ratio test 沒辦法說話。
- **root test** [▶ 41:20](https://youtu.be/E0tD76BbWKw?t=2480)：看比較大的那些項 $a_{2n-1}=\frac1{2^n}$（第 1、3、5…項，開 1、3、5…次方）：
$$
\limsup\sqrt[n]{a_n}=\lim_{n\to\infty}\left(\frac1{2^n}\right)^{\frac1{2n-1}}=\frac1{\sqrt2}<1
$$
  ⇒ 收斂。 [▶ 42:50](https://youtu.be/E0tD76BbWKw?t=2570)

**例 2（發散）** [▶ 44:11](https://youtu.be/E0tD76BbWKw?t=2651)：把 2、3 對調，$\sum a_n=3+2+3^2+2^2+3^3+2^3+\cdots$。

- ratio test：比值依序 $\frac23,\frac{3^2}2,\frac{2^2}{3^2},\frac{3^3}{2^2},\dots$，$\limsup=\infty$、$\liminf=0$，「啞口無言」。 [▶ 45:20](https://youtu.be/E0tD76BbWKw?t=2720)
- root test：$\limsup\sqrt[n]{a_n}=\lim(3^n)^{\frac1{2n-1}}=\sqrt3>1$ ⇒ 發散。 [▶ 48:14](https://youtu.be/E0tD76BbWKw?t=2894)

> ⚠️ 逐字稿缺字：[▶ 44:11](https://youtu.be/E0tD76BbWKw?t=2651) 例 2 的級數寫法聽不清（「二的二分之一 三分之一這樣」），依講義例 2 補為 $3+2+3^2+2^2+\cdots$。

【Q&A】[▶ 46:31](https://youtu.be/E0tD76BbWKw?t=2791) 學生指出一個比值寫錯（應為 $\frac{3^3}{2^2}$），老師：「謝謝。」

【口頭】[▶ 50:03](https://youtu.be/E0tD76BbWKw?t=3003) 粗的東西不一定不好：ratio test 粗，但好算——後項比前項，其實就是拿等比級數來比較；root test 精，但開根號不好算。理論上 root test 比較好，實用上常用 ratio test。

---

## 6. 正項級數五法總結

[▶ 52:13](https://youtu.be/E0tD76BbWKw?t=3133)

1. **比較法**：$a_n\le b_n$，$\sum b_n$ 收斂 ⇒ $\sum a_n$ 收斂；$\sum a_n$ 發散 ⇒ $\sum b_n$ 發散。
2. **輩分法**：$\frac{a_n}{b_n}\to\alpha$，$\alpha\ne0,\infty$，同時收斂、同時發散。
3. **積分法**：$a_n=f(n)$，$f$ 一定要**遞減到 0**；積分收斂 ⇔ 級數收斂。主要用在 $p$-series——它常用來當作判斷其他級數的比較級數。 [▶ 53:17](https://youtu.be/E0tD76BbWKw?t=3197)
4. **ratio test**：limsup $<1$ 收斂、liminf $>1$ 發散；liminf $\le1\le$ limsup 是它的盲點。
5. **root test**：只看 $\limsup\sqrt[n]{a_n}$：$<1$ 收斂、$>1$ 發散、$=1$ 不定（$\sum\frac1n$ 發散、$\sum\frac1{n^2}$ 收斂）。 [▶ 53:51](https://youtu.be/E0tD76BbWKw?t=3231)

【口頭】[▶ 55:23](https://youtu.be/E0tD76BbWKw?t=3323) 萬法歸宗只有一個方法——比較法，沒有旁門：輩分法、積分法在比較，ratio test 跟等比級數比較，root test 也在比較。只是常用，就分門別類。

【口頭】[▶ 56:30](https://youtu.be/E0tD76BbWKw?t=3390) 今天 18 號，再過十天發下一份習題，會考慮大家的負擔。題目不容易，就像鑄劍：火裡燒、捶打、再燒、淬火，太剛不行，剛中帶柔才是好劍；高微修得踏實，對數學的感覺和境界就跟初微大不同。這禮拜四中午有興趣可以留下來把習題解決掉。

---

## 7. 交錯級數

[▶ 59:43](https://youtu.be/E0tD76BbWKw?t=3583)

$a_n>0$，$a_1-a_2+a_3-a_4+\cdots=\sum(-1)^{n+1}a_n$。

**定理 8.8**：$a_n\searrow0$ ⇒ 交錯級數收斂。 [▶ 1:00:38](https://youtu.be/E0tD76BbWKw?t=3638)

【口頭】[▶ 1:01:08](https://youtu.be/E0tD76BbWKw?t=3668) 初微的證法：先看偶數項部分和，遞增且有界 ⇒ 收斂，再推到整個級數。初微沒講 Cauchy criterion；有了它，一下就出來。

**證明（Cauchy criterion）** [▶ 1:01:39](https://youtu.be/E0tD76BbWKw?t=3699)：

1. $S_m-S_n=\pm\left(a_{n+1}-a_{n+2}+a_{n+3}-\cdots\pm a_m\right)$。
2. 兩項兩項括起來：$a_{n+1}-(a_{n+2}-a_{n+3})-(a_{n+4}-a_{n+5})-\cdots$，遞減 ⇒ 每個括號 $\ge0$。最後一項可能沒被括到，再補上。所以 [▶ 1:03:15](https://youtu.be/E0tD76BbWKw?t=3795)
$$
|S_m-S_n|\le a_{n+1}\quad(\text{老師簡略寫成}\le2a_{n+1}).
$$
3. $a_n\to0$ ⇒ $\exists N$，$a_n<\frac\varepsilon2$（$n>N$）⇒ $|S_m-S_n|<\varepsilon$，Cauchy ⇒ 收斂。 $\square$ [▶ 1:04:25](https://youtu.be/E0tD76BbWKw?t=3865)

【口頭】[▶ 1:05:41](https://youtu.be/E0tD76BbWKw?t=3941) 前後兩項保留，中間都是負的；寫兩倍第一項很簡略，其實第一項就夠了。

【講義補充】Lemma：$x_i\ge x_{i+1}>0$ ⇒ $|x_1-x_2+x_3-\cdots\pm x_n|\le x_1$。Remark：遞減是關鍵，例：$\frac12-\frac1{2^2}+\frac13-\frac1{3^2}+\cdots$ 發散，雖然 $a_n\to0$。

**例** [▶ 1:06:48](https://youtu.be/E0tD76BbWKw?t=4008)：$1-\frac12+\frac13-\frac14+\cdots$ converges。【口頭】不能寫 $<\infty$——只有正項級數收斂才能寫小於無窮大；其他級數要規規矩矩寫 converges，也許它跳來跳去。

---

## 8. 三次方還收斂嗎？

[▶ 1:07:55](https://youtu.be/E0tD76BbWKw?t=4075)

**例 3（正項）**：$a_n>0$，$\sum a_n<\infty$ ⇒ $\sum a_n^p<\infty$（$p>1$）。

證 [▶ 1:08:31](https://youtu.be/E0tD76BbWKw?t=4111)：$a_n\to0$ ⇒ $\exists N$，$a_n<1$（$n>N$）⇒ $a_n^p<a_n$ ⇒ $\sum_{n>N}a_n^p<\sum_{n>N}a_n<\infty$。

**例 4（非正項，平方）** [▶ 1:10:03](https://youtu.be/E0tD76BbWKw?t=4203)：$a_n$ 不是正項就不成立。$a_n=\frac{(-1)^{n+1}}{\sqrt n}$ 收斂（交錯），但 $\sum a_n^2=\sum\frac1n=\infty$——平方把負號消掉了。

**例 5（三次方保留符號）** [▶ 1:11:46](https://youtu.be/E0tD76BbWKw?t=4306)：$\sum a_n$ 收斂，$\sum a_n^3$ 是否收斂？**不一定。**

- 直接拿 $\frac1{\sqrt[3]1}-\frac1{\sqrt[3]2}+\frac1{\sqrt[3]3}-\cdots$ 三次方，得 $1-\frac12+\frac13-\cdots$ 還是收斂，不是反例。 [▶ 1:12:52](https://youtu.be/E0tD76BbWKw?t=4372)
- **想法** [▶ 1:13:27](https://youtu.be/E0tD76BbWKw?t=4407)：奇數項三次方後 $1+\frac13+\frac15+\cdots$ 發散，保留不動；偶數項要變形，讓它三次方後變成收斂——把一項化成很多微小的項，三次方以後更微小。
- 把 $a_{2k}=\frac1{\sqrt[3]{2k}}$ 等分成 $2k$ 項，每項 $\frac1{2k}\cdot\frac1{\sqrt[3]{2k}}$： [▶ 1:16:33](https://youtu.be/E0tD76BbWKw?t=4593)
$$
\sum a_n=\frac1{\sqrt[3]1}-\underbrace{\left(\frac12\frac1{\sqrt[3]2}+\frac12\frac1{\sqrt[3]2}\right)}_{2\text{ 項}}+\frac1{\sqrt[3]3}-\underbrace{\left(\frac14\frac1{\sqrt[3]4}+\cdots\right)}_{4\text{ 項}}+\frac1{\sqrt[3]5}-\cdots
$$
  仍收斂（和原級數的部分和只差在偶數段內部，那些差 $\to0$）。
- 三次方： [▶ 1:18:35](https://youtu.be/E0tD76BbWKw?t=4715)
$$
\sum a_n^3=1-\frac1{2^3}\cdot\frac12\cdot2+\frac13-\frac1{4^3}\cdot\frac14\cdot4+\frac15-\cdots=1-\frac1{2^3}+\frac13-\frac1{4^3}+\frac15-\cdots
$$
  正項 $1+\frac13+\frac15+\cdots$ 發散，負項 $\sum\frac1{(2k)^3}$ 收斂 ⇒ $\sum a_n^3$ 發散。 [▶ 1:20:13](https://youtu.be/E0tD76BbWKw?t=4813)

> ⚠️ 逐字稿缺字：[▶ 1:17:33](https://youtu.be/E0tD76BbWKw?t=4653)–[▶ 1:19:41](https://youtu.be/E0tD76BbWKw?t=4781) 逐字稿只聽得到「四分之一」「1六分之1」「四的三次方乘上四」，三次根號和等分的項數依講義例 5 補。

【口頭】[▶ 1:20:43](https://youtu.be/E0tD76BbWKw?t=4843) 不要在原來的數列上做，把它化小，化小以後三次方就更小。

【講義補充】你說這不是交錯級數，有點「偷雞摸狗」？例 6：試造一個交錯級數 $a_1-a_2+a_3-\cdots$（$a_n>0$）收斂，但 $a_1^3-a_2^3+a_3^3-\cdots$ 發散。「我已經做夠多了，讓聰明的你來接力吧！」

---

## 9. 絕對收斂、條件收斂、重排

[▶ 1:21:13](https://youtu.be/E0tD76BbWKw?t=4873)

**定義**：$\sum|a_n|$ 收斂 ⇒ 稱 $\sum a_n$ **絕對收斂**（absolutely convergent）。

**定理**：絕對收斂 ⇒ 收斂。 [▶ 1:21:50](https://youtu.be/E0tD76BbWKw?t=4910)

證（Cauchy criterion）[▶ 1:22:30](https://youtu.be/E0tD76BbWKw?t=4950)：$T_n=|a_1|+\cdots+|a_n|$ 收斂 ⇒ Cauchy，$\forall\varepsilon\ \exists N$，$|T_m-T_n|<\varepsilon$。而
$$
|S_m-S_n|=|a_{n+1}+\cdots+a_m|\le|a_{n+1}|+\cdots+|a_m|=T_m-T_n<\varepsilon .
$$
所以 $\{S_n\}$ Cauchy，收斂。 $\square$

**定義** [▶ 1:25:17](https://youtu.be/E0tD76BbWKw?t=5117)：$\sum a_n$ 收斂但 $\sum|a_n|=\infty$，稱**條件收斂**（conditionally convergent）。例：$1-\frac12+\frac13-\cdots$。

**定理 8.9（Riemann，敘述）** [▶ 1:25:55](https://youtu.be/E0tD76BbWKw?t=5155)：$\sum a_n$ 條件收斂，給定 $\alpha\le\beta$，存在重排 $\sum b_n$，其部分和 $B_n$ 滿足
$$
\limsup B_n=\beta,\qquad\liminf B_n=\alpha .
$$
證明下次。

**想法（以 $1-\frac12+\frac13-\cdots$ 為例）** [▶ 1:27:55](https://youtu.be/E0tD76BbWKw?t=5275)：

- 奇數項 $1+\frac13+\frac15+\cdots=\infty$，偶數項 $\frac12+\frac14+\cdots=\infty$。
- 從奇數項選，加加加，第一次超過 $\beta$ 就叫停；回頭用偶數項去拉，減減減，第一次低於 $\alpha$ 就停；再用奇數項拉……兩個數列在**拔河**。 [▶ 1:28:26](https://youtu.be/E0tD76BbWKw?t=5306)
- 超過的量不會超過最後加的那一項，而第 $N$ 項 $\to0$：給定 $\varepsilon$，$N$ 夠大以後超過的部分都落在 $\beta+\varepsilon$ 內，右邊只有有窮項，而 $\beta-\varepsilon$ 附近有無窮多項 ⇒ $\limsup=\beta$；同理 $\liminf=\alpha$。 [▶ 1:29:28](https://youtu.be/E0tD76BbWKw?t=5368)
- $\alpha=\beta$ 時，就可以重排使它收斂到任意一個數——這是 Riemann 的結果。 [▶ 1:31:03](https://youtu.be/E0tD76BbWKw?t=5463)

【講義補充】$1-\frac12+\frac13-\cdots=\ln2$；重排成 $1+\frac13-\frac12+\frac15+\frac17-\frac14+\cdots$，和 $S>1+\frac13-\frac12=0.833\cdots>\ln2$，值變了。

---

## 10. 一頁速查表

- **root test**：只看 $r=\limsup\sqrt[n]{a_n}$：$r<1$ 收斂；$r>1$ 有無窮多 $a_n>\lambda^n>1$，$a_n\not\to0$，發散；$r=1$ 不定。
- **Lemma**：$\liminf\frac{a_{n+1}}{a_n}\le\liminf\sqrt[n]{a_n}\le\limsup\sqrt[n]{a_n}\le\limsup\frac{a_{n+1}}{a_n}$。關鍵：$a_{N+k}<\lambda^ka_N$ ⇒ $\sqrt[N+k]{a_{N+k}}<\lambda^{\frac k{N+k}}a_N^{\frac1{N+k}}\to\lambda$。
- **例**：$\frac12+\frac13+\frac1{2^2}+\frac1{3^2}+\cdots$：ratio 的 limsup $=\infty$、liminf $=0$；root 的 limsup $=\frac1{\sqrt2}$。
- **交錯級數**：$a_n\searrow0$ ⇒ 收斂；$|S_m-S_n|\le a_{n+1}$（兩兩括號非負）。
- **$a_n^p$**：正項 ⇒ 保收斂；非正項平方可壞（$\frac{(-1)^n}{\sqrt n}$）；三次方也可壞（偶數項 $\frac1{\sqrt[3]{2k}}$ 拆成 $2k$ 份）。
- **絕對收斂 ⇒ 收斂**：$|S_m-S_n|\le T_m-T_n$。**條件收斂可重排**成任意 limsup $\beta$、liminf $\alpha$（正負項拔河，超出量 $\le$ 最後一項 $\to0$）。

---

## 11. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 重排定理 8.9 的證明、Dirichlet test、Cauchy product | 第 29 集 |
| root test 與收斂半徑 | 第 30 集 冪級數 |
| Arzelà–Ascoli、Peano method | 函數列章（第 54 集起） |

---

## 附：本集一句話總結

> **root test 只要看 $\limsup\sqrt[n]{a_n}$ 就能判斷，且 ratio test 能判斷的它都能判斷（Lemma 夾住四個極限），反之不然；交錯級數 $a_n\searrow0$ 必收斂；條件收斂的級數重排起來，正負兩隊拔河，可以讓部分和的 limsup、liminf 落在任何指定位置。**

---

## ⚠️ 待確認清單

1. 上課日期：逐字稿和講義都沒寫（課堂提到「今天是 18 號」，月份不明）。

---

*筆記依據陳金次教授「高等微積分」單元 28 錄影逐字稿（whisper large-v3-turbo，1:32:00）與講義 `27_講義_正項級數(1).pdf` 整理。*
