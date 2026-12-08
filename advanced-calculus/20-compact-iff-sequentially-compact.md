---
course: 高等微積分（臺大數學系，101 學年度）
episode: 20
lecture: 單元 20
date: 待補
video: https://youtu.be/LPElsTaMJyo
notes: 講義 `19_講義_Metric Space(1).pdf`（第六章）§6.3「Compact ⇒ Sequentially compact」、「Sequentially compact ⇒ Compact」、引理 6.3.1、6.3.2、Lebesgue number、超大集、定理 6.3.3（緊緻集套定理）pp. 7–11
---

# 第 20 集 · 單元 20：Compact ⇔ Sequentially Compact [▶ 影片](https://youtu.be/LPElsTaMJyo)

← 上一集：[19](19-metric-space.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[21](21-connected-sets.md) →

> **課程**：高等微積分（Advanced Calculus），臺大數學系，NTU OCW 101 學年度 — 第 20 集
> **講者**：陳金次教授
> **來源**：YouTube 錄影逐字稿（1:37:00，whisper large-v3-turbo）＋ 講義 `19_講義_Metric Space(1).pdf` pp. 7–11
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【課堂討論】` 講者問、學生答
> - `【講義補充】` 講義有、課堂沒講
> - `⚠️ 逐字稿缺字` 字幕聽錯；寫出原字幕和修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：「compact」聽成「Compat／康培／看配」，「sequentially compact」聽成「奇君子的看配」，「open covering」聽成「open carbon／open copy」，「finite subcovering」聽成「finite subcarb」，「ε-ball」聽成「IPSONBO／Ibsen-Bosch／一棟某」，「Lebesgue number」聽成「the big number／the back number／第二個 Number」，「big set」聽成「big say／Vixen」，「diameter」聽成「Diamate」，「metric space」聽成「Megospace」，「finite intersection property」聽成「Final Initiation Cooperative／final interesting property」，「Riemann」聽成「Riemen／Rumann／Ryman」，「Perelman」聽成「Priamon」。以下一律用正確的字。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. Compact ⇒ sequentially compact（完成）](#1-compact--sequentially-compact完成)
- [2. 微 compact，近代數學其當機矣](#2-微-compact近代數學其當機矣)
- [3. 引理 6.3.1：ε-ball covering 有有窮子覆蓋](#3-引理-631ε-ball-covering-有有窮子覆蓋)
- [4. 超大集與 Lebesgue number](#4-超大集與-lebesgue-number)
- [5. 有 Lebesgue number 就完成了](#5-有-lebesgue-number-就完成了)
- [6. 引理 6.3.2：sequentially compact ⇒ Lebesgue number 存在](#6-引理-632sequentially-compact--lebesgue-number-存在)
- [7. Riemann hypothesis 與數學家的精神](#7-riemann-hypothesis-與數學家的精神)
- [8. 補充：$\ell^2$ 閉單位球、緊緻集套、finite intersection property](#8-補充ell2-閉單位球緊緻集套finite-intersection-property)
- [9. 一頁速查表](#9-一頁速查表)
- [10. 與後續集數的連結](#10-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 講義 |
|---|---|---|
| compact ⇒ seq. compact | [▶ 00:00](https://youtu.be/LPElsTaMJyo?t=0) | p. 9 |
| ε-ball covering | [▶ 16:19](https://youtu.be/LPElsTaMJyo?t=979) | 引理 6.3.1 |
| 超大集、Lebesgue number | [▶ 24:37](https://youtu.be/LPElsTaMJyo?t=1477) | 定義 6.3.2–6.3.4 |
| 用 Lebesgue number 完成證明 | [▶ 45:09](https://youtu.be/LPElsTaMJyo?t=2709) | 定理 6.3.4 |
| Lebesgue number 存在 | [▶ 50:07](https://youtu.be/LPElsTaMJyo?t=3007) | 引理 6.3.2 |
| Riemann hypothesis（插話） | [▶ 1:07:11](https://youtu.be/LPElsTaMJyo?t=4031) | — |
| 緊緻集套、FIP | [▶ 1:23:31](https://youtu.be/LPElsTaMJyo?t=5011) | 定理 6.3.3 |

---

## 1. Compact ⇒ sequentially compact（完成）

[▶ 00:00](https://youtu.be/LPElsTaMJyo?t=0)

**定理**：$(X,d)$ metric space，$A\subset X$ compact ⇒ $A$ sequentially compact。

**證明**：設 $\{x_n\}\subset A$，要找 $x_0\in A$ 和子點列 $x_{n_k}\to x_0$。令 $S=\{x_n:n=1,2,\dots\}$。 [▶ 00:30](https://youtu.be/LPElsTaMJyo?t=30)

1. **$S$ 有窮**：$S$ 中至少有一點在點列中出現無窮多次，取這個重複點列，即收斂子點列。 [▶ 01:43](https://youtu.be/LPElsTaMJyo?t=103)
2. **$S$ 無窮**（反證） [▶ 03:23](https://youtu.be/LPElsTaMJyo?t=203)：若 $\{x_n\}$ 沒有收斂到 $A$ 中某點的子點列，則 $\forall x\in A$，$x$ 不是 $S$ 的 limit point ⇒ $\exists\delta_x>0$，$B_{\delta_x}(x)$ 頂多含 $S$ 中有窮多點。 [▶ 04:54](https://youtu.be/LPElsTaMJyo?t=294)
3. $\mathcal F=\{B_{\delta_x}(x):x\in A\}$ 為 $A$ 上的 open covering。$A$ compact ⇒ 存在 finite subcovering $B_{\delta_1}(x_1),\dots,B_{\delta_k}(x_k)$，$\delta_j=\delta_{x_j}$。 [▶ 07:00](https://youtu.be/LPElsTaMJyo?t=420)
4. $S\subset A$ ⇒ 這 $k$ 個球蓋住 $S$，而每個球頂多含 $S$ 中有窮多點 ⇒ $S$ 有窮。與假設矛盾。 $\square$ [▶ 09:16](https://youtu.be/LPElsTaMJyo?t=556)

> ⚠️ 逐字稿缺字：[▶ 08:44](https://youtu.be/LPElsTaMJyo?t=524) 老師先寫「頂多含 $A$ 中有窮點」，改口「不是 $A$，應該含 $S$」。

【口頭】[▶ 10:02](https://youtu.be/LPElsTaMJyo?t=602) metric space 中 compact ⇒ sequentially compact 不難。反過來，$\mathbb R^n$ 中間有一座橋（bounded and closed），現在橋沒有了。這是高等微積分講到這裡比較難的一部分，「希望同學去體會那些人怎麼得到這個結果，那是非常好的巧思。」

---

## 2. 微 compact，近代數學其當機矣

[▶ 11:40](https://youtu.be/LPElsTaMJyo?t=700)

【口頭】孔子說「微管仲，吾其被髮左衽矣」；借用孔子的話：「微 compact，近代數學其當機矣」——不要說老師誇張，慢慢就會體會。compact 變成 finite，就可以取最大最小，從心所欲不踰矩。無窮集也可以取 inf、sup，但一堆正數取 inf 可能變 0、取 sup 可能變無窮大；compact 時 inf 還是正數、sup 還是有限數，就好操作。compact 學好，數學很多領域都可以駕輕就熟。 [▶ 12:41](https://youtu.be/LPElsTaMJyo?t=761)

---

## 3. 引理 6.3.1：ε-ball covering 有有窮子覆蓋

[▶ 14:29](https://youtu.be/LPElsTaMJyo?t=869)

**目標**：$A$ sequentially compact，給定 open covering $\mathcal F$，是否存在 finite subcovering？

【口頭】[▶ 16:19](https://youtu.be/LPElsTaMJyo?t=979) 這是前人努力的結果，很多人這樣做做不出來。一般的 open covering 不好處理、不易下手——**先看簡單的**：用同樣半徑 $\varepsilon$ 的球去蓋。

【講義補充】數學上有一個竅門：困難的問題不妨把它簡單化。簡單的情形對了，一方面增加對問題認識的深度，一方面也常會對問題的解決看到一線曙光。

**引理 6.3.1**：$A$ sequentially compact，$\mathcal G=\{B_\varepsilon(x):x\in A\}$（半徑都是 $\varepsilon$）蓋住 $A$，則存在有窮個 $B_\varepsilon(x_1),\dots,B_\varepsilon(x_n)$ 蓋住 $A$。 [▶ 17:35](https://youtu.be/LPElsTaMJyo?t=1055)

**證明**（反證） [▶ 18:43](https://youtu.be/LPElsTaMJyo?t=1123)：

1. 任取 $B_\varepsilon(x_1)$，它不能蓋住 $A$ ⇒ $\exists x_2\in A-B_\varepsilon(x_1)$。
2. $B_\varepsilon(x_1)\cup B_\varepsilon(x_2)$ 不能蓋住 $A$ ⇒ $\exists x_3\in A-\bigcup_{i=1}^2B_\varepsilon(x_i)$。 [▶ 21:49](https://youtu.be/LPElsTaMJyo?t=1309)
3. 依此類推以致無窮，得點列 $\{x_n\}\subset A$，$d(x_i,x_j)\ge\varepsilon$（$i\ne j$）。 [▶ 22:55](https://youtu.be/LPElsTaMJyo?t=1375)
4. 這樣的點列不可能有收斂子點列，與 sequentially compact 矛盾。 $\square$ [▶ 23:27](https://youtu.be/LPElsTaMJyo?t=1407)

【口頭】[▶ 20:41](https://youtu.be/LPElsTaMJyo?t=1241) 畫圖：取 $x_1$ 畫 $\varepsilon$ 球蓋不住，就在外面取 $x_2$ 再畫，還蓋不住再取 $x_3$……這些點彼此距離都大於 $\varepsilon$，它要收斂卻收斂不了。

> 以下**不是逐字稿內容**：$x_{n+1}\notin B_\varepsilon(x_i)$ 即 $d(x_{n+1},x_i)\ge\varepsilon$（講義寫 $>\varepsilon$，課堂說「大於 $\varepsilon$」；用 $\ge$ 才精確）。若有子點列收斂，它是 Cauchy，最後兩項距離 $<\varepsilon$，矛盾。

---

## 4. 超大集與 Lebesgue number

[▶ 24:37](https://youtu.be/LPElsTaMJyo?t=1477)

【課堂討論】[▶ 25:11](https://youtu.be/LPElsTaMJyo?t=1511) 老師手上拿幾樣東西問同學「一口吞得下嗎？」小的吞得下，對你沒障礙；有的「如果你不怕死還是吞得了」；有的你吞不下，但世界上有人吞得下，就不算 big set；嘴巴張再大也吞不下的，就是你的 big set。

【口頭】[▶ 26:16](https://youtu.be/LPElsTaMJyo?t=1576) 也可以把「地球上的蛇類」當一族：一隻雞，小草蛇吞不了，但南美洲的大蟒蛇（綠森蚺）可以，所以雞對蛇族不是 big set；水豚那麼大的動物牠也吞得掉；但大象，蟒蛇再大也吞不了——大象對蛇族是 big set。

**定義 6.3.3（直徑）** [▶ 50:40](https://youtu.be/LPElsTaMJyo?t=3040)：$S\subset X$，$\operatorname{diam}S=\sup_{x,y\in S}d(x,y)$。

**定義 6.3.4（超大集，big set）** [▶ 28:42](https://youtu.be/LPElsTaMJyo?t=1722)：給定 open covering $\mathcal F$，若 $S\not\subset V$，$\forall V\in\mathcal F$（$\mathcal F$ 中沒有人能吞下 $S$），稱 $S$ 對 $\mathcal F$ 為一**超大集**。

**定義 6.3.2（Lebesgue number）** [▶ 30:24](https://youtu.be/LPElsTaMJyo?t=1824)：$\mathcal F$ 為 $A$ 上的 open covering。稱 $\lambda>0$ 為 $\mathcal F$ 的一個 **Lebesgue number**，若 $\forall x\in A$，$0<\delta<\lambda$，存在 $V\in\mathcal F$ 使 $B_\delta(x)\subset V$。

【口頭】比 $\lambda$ 小的一團球，就有人可以吃掉它；球不能太大，但 $\lambda$ 一定要 $>0$。 [▶ 32:08](https://youtu.be/LPElsTaMJyo?t=1928)

【講義補充】打個比方：$\mathcal F$ 為台大學生，$\lambda=1$ cm，菓球直徑不超過 2 cm，人人都能吞之。$\lambda=2$ cm，櫻桃小口吞不下，但台大學生中仍有不少 big mouth 可以吞下，所以也是 Lebesgue number——不要每個人都吞得下，只要有人吞得下就好。$\lambda=10$ cm 就不是了。

**例：Lebesgue number 不一定存在** [▶ 32:51](https://youtu.be/LPElsTaMJyo?t=1971)：$A=(0,1)$，$I_n=\left(\frac1n,\frac2n\right)$，$\mathcal F=\{I_n\}$ 蓋住 $A$。

- 給定任意 $\delta>0$，取 $x_n=\frac1n$，考慮 $B_\delta(x_n)$：半徑固定為 $\delta$，但 $|I_n|=\frac1n\to0$。 [▶ 33:56](https://youtu.be/LPElsTaMJyo?t=2036)
- $x_n=\frac1n\notin I_j$（$j\le n$）（$I_j$ 的左端點是 $\frac1j\ge\frac1n$）；能蓋住 $x_n$ 的只有 $j>n$ 的 $I_j$，長度 $<\frac1n$。$n$ 夠大時 $\frac1n<2\delta$，沒有任何 $I_k$ 包含 $B_\delta(x_n)$。所以不存在 Lebesgue number。 [▶ 36:25](https://youtu.be/LPElsTaMJyo?t=2185)

【口頭】[▶ 39:41](https://youtu.be/LPElsTaMJyo?t=2381) $x_n$ 很接近 0 時，區間越來越小，每一個都蓋不住那顆球。

**例：compact 時有 Lebesgue number** [▶ 40:13](https://youtu.be/LPElsTaMJyo?t=2413)：$A=[0,1]$ 被兩個開區間 $I_1,I_2$ 蓋住，取重疊部分長度的一半當 $\lambda$：$\delta<\lambda$ ⇒ $B_\delta(x)\subset I_1$ 或 $B_\delta(x)\subset I_2$。$n$ 個時取各重疊部分最小的那個距離的一半。 [▶ 42:20](https://youtu.be/LPElsTaMJyo?t=2540)

【口頭】[▶ 43:27](https://youtu.be/LPElsTaMJyo?t=2607) Lebesgue number 不是隨便給集合都存在，要看集合好不好：$(0,1)$ 沒有，$[0,1]$ 有——因為 compact（reduce 到 finite 就辦得到）。問題是：sequentially compact 能不能找到 Lebesgue number？

> ⚠️ 逐字稿缺字：[▶ 40:52](https://youtu.be/LPElsTaMJyo?t=2452) 有一段亂碼，以上依前後文整理。

---

## 5. 有 Lebesgue number 就完成了

[▶ 45:09](https://youtu.be/LPElsTaMJyo?t=2709)

**定理 6.3.4**：$A\subset X$ sequentially compact ⇒ $A$ compact。

**證明**（先假設引理 6.3.2：sequentially compact ⇒ Lebesgue number 存在）：

1. 設 $\mathcal F$ 為 $A$ 上的 open covering。依引理 6.3.2，$\mathcal F$ 有 Lebesgue number $\lambda$。 [▶ 46:09](https://youtu.be/LPElsTaMJyo?t=2769)
2. 取 $0<\delta<\lambda$，則 $\forall x$，$\exists V\in\mathcal F$，$B_\delta(x)\subset V$。 [▶ 46:44](https://youtu.be/LPElsTaMJyo?t=2804)
3. $\mathcal G=\{B_\delta(x):x\in A\}$ 蓋住 $A$（半徑都一樣）。依引理 6.3.1，存在 $B_\delta(x_1),\dots,B_\delta(x_n)$ 蓋住 $A$。 [▶ 47:52](https://youtu.be/LPElsTaMJyo?t=2872)
4. 每個 $B_\delta(x_i)$ 都被某個 $V_i\in\mathcal F$ 吞下：$B_\delta(x_i)\subset V_i$。所以 $V_1,\dots,V_n$ 蓋住 $A$。 $\square$ [▶ 48:34](https://youtu.be/LPElsTaMJyo?t=2914)

【口頭】[▶ 49:35](https://youtu.be/LPElsTaMJyo?t=2975) 你會看出它是用另外一種 mind 來處理這個問題，很巧思，這個彎轉得不容易。

---

## 6. 引理 6.3.2：sequentially compact ⇒ Lebesgue number 存在

[▶ 50:07](https://youtu.be/LPElsTaMJyo?t=3007)

**引理 6.3.2**：$A$ sequentially compact，$\mathcal F$ 為 $A$ 上的 open covering，則 $\mathcal F$ 的 Lebesgue number 存在。

**證明**：

1. 令 [▶ 52:55](https://youtu.be/LPElsTaMJyo?t=3175)
$$
\rho=\inf\{\operatorname{diam}S:S\subset A\text{ 對 }\mathcal F\text{ 是超大集}\}.
$$
2. **Claim：$\rho>0$。** 如能證明，則 $\lambda=\frac\rho2$ 就是 Lebesgue number：$\delta<\lambda$ ⇒ $\operatorname{diam}B_\delta(x)\le2\delta<\rho$ ⇒ $B_\delta(x)$ 不是超大集 ⇒ 有人可以吃它，$\exists V\in\mathcal F$，$B_\delta(x)\subset V$。 [▶ 54:06](https://youtu.be/LPElsTaMJyo?t=3246)
3. 若 $\rho=0$：$\forall n$，存在超大集 $S_n$，$\operatorname{diam}S_n<\frac1n$。$S_n\ne\emptyset$（空集合誰都吞得下），任取 $x_n\in S_n$。 [▶ 54:38](https://youtu.be/LPElsTaMJyo?t=3278)
4. $\{x_n\}\subset A$，$A$ sequentially compact ⇒ 收斂子點列 $x_{n_k}\to x_0\in A$。 [▶ 55:42](https://youtu.be/LPElsTaMJyo?t=3342)
5. $\mathcal F$ 蓋住 $A$ ⇒ $\exists V\in\mathcal F$，$x_0\in V$；$V$ open ⇒ $\exists\delta>0$，$B_\delta(x_0)\subset V$。 [▶ 57:55](https://youtu.be/LPElsTaMJyo?t=3475)
6. 取一半： [▶ 58:26](https://youtu.be/LPElsTaMJyo?t=3506)
   - $x_{n_k}\to x_0$ ⇒ $\exists N_1$，$x_{n_k}\in B_{\delta/2}(x_0)$ 當 $k>N_1$；
   - $\operatorname{diam}S_{n_k}<\frac1{n_k}\to0$ ⇒ $\exists N_2$，$\operatorname{diam}S_{n_k}<\frac\delta2$ 當 $k>N_2$。
7. 取 $N=\max\{N_1,N_2\}$，$k>N$ ⇒ $S_{n_k}\subset B_\delta(x_0)\subset V$：$S_{n_k}$ 被 $V$ 吃掉了，怎麼能叫超大？矛盾。所以 $\rho>0$。 $\square$ [▶ 1:03:35](https://youtu.be/LPElsTaMJyo?t=3815)

> 以下**不是逐字稿內容**：第 7 步的包含：$y\in S_{n_k}$ ⇒ $d(y,x_0)\le d(y,x_{n_k})+d(x_{n_k},x_0)<\frac\delta2+\frac\delta2=\delta$。另外，若根本沒有超大集，$\rho=\inf\emptyset=+\infty$，任何 $\lambda>0$ 都是 Lebesgue number。

【口頭】[▶ 1:00:39](https://youtu.be/LPElsTaMJyo?t=3639) $x_{n_k}$ 是在 $S_{n_k}$ 裡選的，$S_{n_k}$ 直徑越來越小；這一點進了小圈圈，整個 $S_{n_k}$ 就跟著進來，被 $V$ 吃掉——矛盾。

【口頭】[▶ 1:06:36](https://youtu.be/LPElsTaMJyo?t=3996) 這個證明不容易想，可以看到前人的努力：橋沒有了，還是要渡過去。那個努力、那個精神值得學習。

【講義補充】Figure 6.6：$S_{n_k}$ 落在 $B_\delta(x)$ 裡。例：$\ell^2$ 中閉單位球非 compact（非 sequentially compact）；$C[0,1]$ 中閉單位球非 compact（習題）；$\ell^2$ 中 Hilbert cube $E=\{|x_n|\le\frac1n\}$ 為 sequentially compact（逐座標用 B–W「前進尋點」、再「後退覓列」），故為 compact。

---

## 7. Riemann hypothesis 與數學家的精神

[▶ 1:07:11](https://youtu.be/LPElsTaMJyo?t=4031)

【口頭】
- $\zeta(z)=\sum_{n=1}^\infty\frac1{n^z}$ 在 $\operatorname{Re}z\ge\alpha>1$ 上均勻收斂，是解析函數；解析延拓到整個複數平面扣掉 $z=1$（延拓後的面貌已經不是這個級數）。$z=-2n$ 是零點；Riemann 算了兩三個其他的根，實部都是 $\frac12$，就猜所有（非平凡）根都落在 $\operatorname{Re}z=\frac12$ 上。Hilbert 在巴黎國際數學家大會提出 23 個問題，這是第 8 問，至今未解。 [▶ 1:08:13](https://youtu.be/LPElsTaMJyo?t=4093)
- 計算機出現前，1936 年一位英國數學家**徒手**驗算到一千多個根（⚠️ 待確認：確切數字老師忘了）；現在高速電腦已跑到前 $10^{13}$ 個根都對，還在跑，一旦發現反例就停。Clay 研究所 1998 年懸賞七大問題各一百萬美金，這是其中之一。 [▶ 1:12:49](https://youtu.be/LPElsTaMJyo?t=4369)
- Poincaré conjecture 2006 年被聖彼得堡的 Perelman 解決，他不去領獎、也不要獎金：「I'm not interested in money or fame. I don't like to be displayed like an animal in the zoo.」老師說他可能和 Riemann 一樣很害羞；陳省身說數學界若是佛界，Riemann 是其中一尊佛。做學問做得好，就是下功夫、整個投進去、樂在其中。 [▶ 1:20:50](https://youtu.be/LPElsTaMJyo?t=4850)

> ⚠️ 逐字稿缺字：[▶ 1:19:15](https://youtu.be/LPElsTaMJyo?t=4755) Clay 研究所成立年份逐字稿為 1998，依原話記錄（⚠️ 待確認）。

---

## 8. 補充：$\ell^2$ 閉單位球、緊緻集套、finite intersection property

[▶ 1:14:39](https://youtu.be/LPElsTaMJyo?t=4479)

**$\ell^2$ 閉單位球 $B$ 非 compact**：metric space 中 compact ⇔ sequentially compact，所以只需驗證它不是 sequentially compact——$\mathbf e_n$ 兩兩距離 $\sqrt2$，沒有收斂子點列。「這一點簡單。」 [▶ 1:15:09](https://youtu.be/LPElsTaMJyo?t=4509)

**定理 6.3.3（緊緻集套定理）** [▶ 1:23:31](https://youtu.be/LPElsTaMJyo?t=5011)：$K_n\ne\emptyset$ compact，$K_1\supset K_2\supset\cdots$ ⇒ $\bigcap_{n=1}^\infty K_n\ne\emptyset$。

**證明** [▶ 1:24:39](https://youtu.be/LPElsTaMJyo?t=5079)：若 $\bigcap K_n=\emptyset$，用 $K_1$ 去減：$V_n=K_1-K_n$。因為交集是空的，$\{V_n\}$ 蓋住 $K_1$，是 $K_1$ 上的 open covering（在 $(K_1,d)$ 中 $K_n$ 的補集是 open）。$V_1\subset V_2\subset\cdots$，有窮個的聯集就是最後那個 $V_N=K_1-K_N$，少掉中間的 $K_N\ne\emptyset$，蓋不住 $K_1$。沒有 finite subcovering，與 $K_1$ compact 矛盾。 $\square$

> 以下**不是逐字稿內容**：$K_n$ compact ⇒ closed，所以 $K_1-K_n=K_1\cap K_n^c$ 在 $K_1$ 中是 open（講義：考慮 $(K_1,d)$ 為一新的 metric space）。

**Finite intersection property（FIP）** [▶ 1:28:11](https://youtu.be/LPElsTaMJyo?t=5291)：$\{F_\lambda\}_{\lambda\in\Lambda}$ 為一族 closed set。若任意有窮個的交集 $F_{\lambda_1}\cap\cdots\cap F_{\lambda_n}\ne\emptyset$ 都蘊含整個交集 $\bigcap_{\lambda\in\Lambda}F_\lambda\ne\emptyset$，稱為 finite intersection property。

**定理** [▶ 1:30:33](https://youtu.be/LPElsTaMJyo?t=5433)：$A$ compact ⇔ $A$ 上（的閉子集族）具有 finite intersection property：若 $A$ 中一族閉集任意有窮個的交集都不空，則整個交集不空。

【口頭】[▶ 1:31:37](https://youtu.be/LPElsTaMJyo?t=5497) 這只是把 compact 的定義倒過來，邏輯的轉換，沒有什麼新鮮內容：compact 說「任何 open covering 都有有窮個蓋住 $A$」；換言之「若任何有窮個 $V_\lambda$ 都蓋不住 $A$，則整族也蓋不住 $A$」。取補集 $F_\lambda=A-V_\lambda$（$V_\lambda^c$），「蓋不住」變成「交集不空」，就得 FIP。以前放在習題，自己去 check。這個性質在 compact set 的論證上也經常用到。 [▶ 1:34:42](https://youtu.be/LPElsTaMJyo?t=5682)

> ⚠️ 待確認：[▶ 1:28:41](https://youtu.be/LPElsTaMJyo?t=5321)–[▶ 1:31:03](https://youtu.be/LPElsTaMJyo?t=5463) FIP 的定義和定理敘述逐字稿零碎，上面依老師口述的「取補集」說明整理。

---

## 9. 一頁速查表

- **compact ⇒ seq. compact**：$S$ 無窮且無收斂子點列 ⇒ 每點 $x$ 有 $B_{\delta_x}(x)$ 只含 $S$ 有窮點 ⇒ 有窮個球蓋住 $S$ ⇒ $S$ 有窮，矛盾。
- **引理 6.3.1（ε-ball）**：seq. compact ⇒ 等半徑球有有窮子覆蓋。關鍵：否則可取 $d(x_i,x_j)\ge\varepsilon$ 的點列，無收斂子點列。
- **超大集**：$\mathcal F$ 中沒人吞得下。**Lebesgue number** $\lambda$：$\delta<\lambda$ ⇒ $B_\delta(x)$ 被某個 $V$ 吞下。$(0,1)$ 配 $\{(\frac1n,\frac2n)\}$ 沒有。
- **引理 6.3.2**：$\rho=\inf\{\operatorname{diam}S:S\text{ 超大}\}>0$，$\lambda=\frac\rho2$。關鍵：$\rho=0$ ⇒ 超大集 $S_n$ 直徑 $<\frac1n$，取點收斂到 $x_0\in V$，$S_{n_k}\subset B_\delta(x_0)\subset V$，矛盾。
- **seq. compact ⇒ compact**：Lebesgue number $\lambda$ → 取 $\delta<\lambda$ 的 $\delta$-ball 有窮個蓋住 → 每個被一個 $V_i$ 吞下。
- **metric space：compact ⇔ sequentially compact**（不經過 bounded + closed）。
- **緊緻集套**：非空 compact 遞減 ⇒ 交集不空（$K_1-K_n$ 遞增蓋不住 $K_1$）。**FIP**：compact ⇔ 閉集族有窮交不空 ⇒ 全交不空（取補集）。

---

## 10. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 分離集、連通集 | 第 21 集 Connected Sets |
| 緊緻集套、complete | 第 22 集 Baire's Category Theorem |
| 連續函數在 compact 上的性質、均勻連續 | 第 24 集起 連續函數諸性質 |
| $\zeta$ 函數、均勻收斂 | 第 54 集起 函數列 |

---

## 附：本集一句話總結

> **metric space 中 compact ⇔ sequentially compact：「⇒」用有窮覆蓋逼出矛盾；「⇐」先處理等半徑 ε-ball，再用「超大集的直徑下確界 > 0」造出 Lebesgue number，讓每顆小球都有人吞得下——橋不見了，照樣渡過去。**

---

## ⚠️ 待確認清單

1. [▶ 1:12:49](https://youtu.be/LPElsTaMJyo?t=4369) 1936 年徒手驗算 $\zeta$ 零點的數目（老師說「一千多個」，記不清）與數學家名字。
2. [▶ 1:19:15](https://youtu.be/LPElsTaMJyo?t=4755) Clay 研究所懸賞的年份（逐字稿 1998）。
3. [▶ 1:28:41](https://youtu.be/LPElsTaMJyo?t=5321) FIP 定義與定理敘述逐字稿零碎，依口述整理。
4. 上課日期：逐字稿和講義都沒寫。

---

*筆記依據陳金次教授「高等微積分」單元 20 錄影逐字稿（whisper large-v3-turbo，1:37:00）與講義 `19_講義_Metric Space(1).pdf` 整理。*
