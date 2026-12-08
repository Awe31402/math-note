---
course: 高等微積分（臺大數學系，101 學年度）
episode: 36
lecture: 單元 36
date: 待補
video: https://youtu.be/7cdisVRV3e0
notes: 講義 `33_講義_凸函數與不等式(1).pdf`（第九章）§9.5 微擾與極值問題（例 2、Remark、Pappus 定理、Lemma、例 3；例 4、5 與結語課堂未講）pp. 17–23
---

# 第 36 集 · 單元 36：微擾與極值問題 [▶ 影片](https://youtu.be/7cdisVRV3e0)

← 上一集：[35](35-lhospital-infinity-convolution-perturbation.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[37](37-optics-and-extremum-problems.md) →

> **課程**：高等微積分（Advanced Calculus），臺大數學系，NTU OCW 101 學年度 — 第 36 集
> **講者**：陳金次教授
> **來源**：YouTube 錄影逐字稿（1:35:57，whisper large-v3-turbo）＋ 講義 `33_講義_凸函數與不等式(1).pdf` pp. 17–23
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【Q&A】` 學生提問與回答
> - `【講義補充】` 講義有、課堂沒講
> - `⚠️ 逐字稿缺字` 字幕聽錯；寫出原字幕和修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：「微擾」聽成「圍繞／勞動」，「損」聽成「筍／順」，「益」聽成「E／1／意／億」，「損多益少」聽成「順多一少／損多億少／什麼多益少」，「損益平衡」聽成「損利不平衡／損力要平衡」，「極小」聽成「極子／計較／會計值」，「Pappus 定理」聽成「Papers 定義／Pepers 定理」，「拋物面」聽成「泡面／泡物面／power面」，「重心」聽成「縱心」，「弧長」聽成「浮長／補償」，「蹺蹺板」聽成「敲敲板／翹翹板」，「任督二脈」聽成「韌度二脈」，「微積分基本定理」聽成「維基因基本定理」，「compact」聽成「compaq」，「Heine–Borel」聽成「Heinberg」，「metric space」聽成「Magic Space」，「Galois」聽成「Galau」，「靈巧」聽成「寧巧」，「腦筋」聽成「腦鞘」，「guts」聽成「gots」，「剃度」聽成「剃肚」，「僧侶」聽成「生侶」，「平行微擾」照講義。以下一律用正確的字。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 例 2：$\int_0^1|f(x)-ax-b|\,dx$ 最小](#1-例-2int_01fx-ax-bdx-最小)
- [2. 【口頭】課程的脈絡與「數學無定法」](#2-口頭課程的脈絡與數學無定法)
- [3. Pappus 定理與轉動微擾的體積](#3-pappus-定理與轉動微擾的體積)
- [4. 例 3：$\iint_D|x^2+y^2-ax-by-c|$ 最小](#4-例-3iint_dx2y2-ax-by-c-最小)
- [5. 變化題：$D$ 換成四分之一圓盤](#5-變化題d-換成四分之一圓盤)
- [6. 一頁速查表](#6-一頁速查表)
- [7. 與後續集數的連結](#7-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 講義 |
|---|---|---|
| 例 2（凸函數 vs 直線） | [▶ 00:00](https://youtu.be/7cdisVRV3e0?t=0) | 例 2 |
| 課程脈絡、數學無定法 | [▶ 34:15](https://youtu.be/7cdisVRV3e0?t=2055) | 結語 |
| Pappus 定理 | [▶ 46:58](https://youtu.be/7cdisVRV3e0?t=2818) | Pappus、Lemma |
| 例 3（拋物面 vs 平面） | [▶ 55:35](https://youtu.be/7cdisVRV3e0?t=3335) | 例 3 |
| 四分之一圓盤 | [▶ 1:25:07](https://youtu.be/7cdisVRV3e0?t=5107) | — |

---

## 1. 例 2：$\int_0^1|f(x)-ax-b|\,dx$ 最小

[▶ 00:00](https://youtu.be/7cdisVRV3e0?t=0)

**題目**：$f$ 在 $[0,1]$ 上（嚴）凸，求 $a,b$ 使 $\int_0^1|f(x)-ax-b|\,dx$ 最小。

【口頭】[▶ 01:00](https://youtu.be/7cdisVRV3e0?t=60) 很多同學做這類問題（例如 $f=x^2$），就把交點設成 $x_1,x_2$ 分段積分，變成兩變數求極值；可以，但很麻煩。學問很大有時是一個障礙——動不動就要開汽車。用微擾來看就很簡單。

積分 = 曲線 $y=f(x)$ 和直線 $y=ax+b$ 之間**三塊面積**的和。直線被曲線截成三段，自左而右長 $\alpha,\beta,\gamma$。 [▶ 02:18](https://youtu.be/7cdisVRV3e0?t=138)

1. **最小值存在**：積分是 $a,b$ 的連續函數。「你們自己要把它弄清楚。」 [▶ 03:20](https://youtu.be/7cdisVRV3e0?t=200)
2. **平移微擾 ⇒ $\beta=\alpha+\gamma$** [▶ 03:51](https://youtu.be/7cdisVRV3e0?t=231)：
   - 若 $\beta>\alpha+\gamma$：直線往下平移一點點。中間那塊（寬約 $\beta$）是損，兩旁兩塊（寬約 $\alpha,\gamma$）是益——**損多益少**，面積變小，不是極小。 [▶ 06:01](https://youtu.be/7cdisVRV3e0?t=361)
   - 若 $\beta<\alpha+\gamma$：往上平移，同理損多益少。 [▶ 08:36](https://youtu.be/7cdisVRV3e0?t=516)
   - 所以極小時 $\beta=\alpha+\gamma$。 [▶ 12:01](https://youtu.be/7cdisVRV3e0?t=721)

【口頭】[▶ 12:01](https://youtu.be/7cdisVRV3e0?t=721) 有兩個未知數 $a,b$，光這個條件不夠。剛才是平移的擾，現在固定一點，像蹺蹺板一樣來擾。

3. **轉動微擾 ⇒ $\alpha=\gamma$** [▶ 12:47](https://youtu.be/7cdisVRV3e0?t=767)：取 $\beta$ 的中點 $P$，$A,B$ 是直線與 $x=0$、$x=1$ 的交點。要證 $PA=PB$。
   - 若 $PA<PB$（即 $\alpha<\gamma$）：以 $P$ 為心把直線逆時轉一點點 $d\theta$。
   - 中間兩小塊：$P$ 是 $\beta$ 的中點，兩邊等長 ⇒ **損益平衡**（幾乎相等）。 [▶ 19:39](https://youtu.be/7cdisVRV3e0?t=1179)
   - 外側兩塊近似扇形：$\triangle PAA'\approx\frac12PA^2d\theta$，$\triangle PBB'\approx\frac12PB^2d\theta$；$PA<PB$ ⇒ 益的那塊比損的小 ⇒ 損多益少，不是極小。 [▶ 22:57](https://youtu.be/7cdisVRV3e0?t=1377)
   - 若 $PA>PB$：順時轉，同理。 [▶ 28:28](https://youtu.be/7cdisVRV3e0?t=1708)
   - 所以 $\alpha=\gamma$。

【口頭】[▶ 20:12](https://youtu.be/7cdisVRV3e0?t=1212) 「我現在講的是形而上，不可說但又不能不說」：圖畫出來兩塊當然不會恰好相等，但在微擾的觀念下（擾一點點）是損益平衡；嚴格要用不等式處理，寫下來太囉嗦，希望你們能意會。

4. **求 $a,b$** [▶ 30:26](https://youtu.be/7cdisVRV3e0?t=1826)：投影到 $x$ 軸，$\alpha'+\beta'+\gamma'=1$，$\beta'=\alpha'+\gamma'$，$\alpha'=\gamma'$ ⇒ $\alpha'=\gamma'=\frac14$，$\beta'=\frac12$。交點
$$
C=\left(\tfrac14,f\left(\tfrac14\right)\right),\qquad D=\left(\tfrac34,f\left(\tfrac34\right)\right),
$$
$$
a=2\left[f\left(\tfrac34\right)-f\left(\tfrac14\right)\right],\qquad b=\tfrac32f\left(\tfrac14\right)-\tfrac12f\left(\tfrac34\right).
$$
[▶ 33:05](https://youtu.be/7cdisVRV3e0?t=1985)

> ⚠️ 逐字稿缺字：[▶ 33:05](https://youtu.be/7cdisVRV3e0?t=1985) 「A呢應該是等於3分之3減掉1分之4 F…」聽不清，依講義例 2 補成上式。

【講義補充】Remark：上面兩例對極小點**存在**的說明不可省；接下來的分析只說明「如果極小點存在，它應該長什麼樣子」——沒有存在的保證，說得天花亂墜也是白忙一場。

---

## 2. 【口頭】課程的脈絡與「數學無定法」

[▶ 34:15](https://youtu.be/7cdisVRV3e0?t=2055)

【口頭】課程上網後有人一路跟著讀，也有人反應「沒有系統」。老師說脈絡其實很簡單：要打通「任督二脈」——微積分基本定理。從實數的完備性（讓數學兩腳著地）談起，到連續函數的最大最小值、中間值、均勻連續定理；過程中的 Heine–Borel 是 topology 的觀念，推廣到 $\mathbb R^n$、metric space，就是 compact——「compact 一詞，近代數學其當機立斷」；接著是級數。 [▶ 35:21](https://youtu.be/7cdisVRV3e0?t=2121)

【口頭】[▶ 36:23](https://youtu.be/7cdisVRV3e0?t=2183) 讀數學最重要的不是系統，而是開腦筋、讓思想靈活；不要單變數就微分、二變數就用二階判別——那會被系統框住。數學無定法，法是人想出來的；Galois、Abel 名留青史，正是因為跳出框框，從結構（根的置換群）去看五次方程。

【口頭】[▶ 38:26](https://youtu.be/7cdisVRV3e0?t=2306) 老師先請有宗教信仰的同學原諒，談到不要讓任何框框蓋住自己的靈性，並以一位親戚出家後與家人斷絕往來為例，提醒年輕人小心被團體吸收；又談 Abel 19 歲敢挑戰兩百五十年未解的難題，「年輕最可貴的就是那種 guts」；最後說母親照顧發燒孩子徹夜不睡，父母給的不只是肉體。「如果你有很深的信仰，姑且聽之就好。」 [▶ 43:39](https://youtu.be/7cdisVRV3e0?t=2619)

【講義補充】§9.5 結語：有數學家很得意地說自己的書「There is no pictures in any chapter」，老師這一小節連畫了十一個圖。嚴謹有邏輯上的必要，但處處要求嚴謹形式反而成為框框；微積分從 1670 年代到 1860 年才完成嚴謹，中間兩百多年沒有人說那段數學不光彩。「數學無定法，定了法就成一種框框。」

---

## 3. Pappus 定理與轉動微擾的體積

[▶ 46:58](https://youtu.be/7cdisVRV3e0?t=2818)

**輪胎** [▶ 47:29](https://youtu.be/7cdisVRV3e0?t=2849)：半徑 $b$ 的圓盤，圓心到轉軸距離 $a$，繞軸轉一圈，體積
$$
V=2\pi a\cdot\pi b^2 =\text{（重心走的圓周長）}\times\text{（圓盤面積）}.
$$

**Pappus 定理** [▶ 49:19](https://youtu.be/7cdisVRV3e0?t=2959)：有界區域 $\Omega$，重心（形心）到直線 $L$ 的距離 $\rho$，$L\cap\Omega=\emptyset$，繞 $L$ 一圈得旋轉體 $V$：
$$
|V|=2\pi\rho\cdot|\Omega| .
$$

**轉一點點 $\Delta\theta$** [▶ 51:22](https://youtu.be/7cdisVRV3e0?t=3082)：得到一片「西瓜片」，
$$
|\Delta V|=2\pi\rho|\Omega|\cdot\frac{\Delta\theta}{2\pi}=|\Omega|\cdot\rho\Delta\theta,
$$
$\rho\Delta\theta$ 就是重心被擾動的弧長。 [▶ 53:55](https://youtu.be/7cdisVRV3e0?t=3235)

【講義補充】**Lemma**：曲面 $S$ 和平面 $E$ 圍住一區域，$\Omega$ 是截面；在 $\partial\Omega$ 上取兩點連直線 $L$，固定 $L$ 讓 $E$ 以 $L$ 為軸微擾。若體積損益平衡，則 $L$ 必過 $\Omega$ 的重心。理由：$L$ 把 $\Omega$ 分成 $\Omega_1,\Omega_2$，損益平衡 ⇔ $|\Omega_1|\rho_1=|\Omega_2|\rho_2$（對 $L$ 的力矩相等）；而 $|\Omega|\rho=\left||\Omega_1|\rho_1-|\Omega_2|\rho_2\right|=0$ ⇒ $\rho=0$。

---

## 4. 例 3：$\iint_D|x^2+y^2-ax-by-c|$ 最小

[▶ 55:35](https://youtu.be/7cdisVRV3e0?t=3335)

**題目**：$D=[0,1]\times[0,1]$，求 $a,b,c$ 使 $\iint_D|x^2+y^2-ax-by-c|\,dx\,dy$ 最小。

積分 = 拋物面 $S:z=x^2+y^2$ 和平面 $E:z=ax+by+c$ 在方柱 $D$ 上之間所夾的體積。

1. **極小值存在**：讓你們自己回答。 [▶ 55:35](https://youtu.be/7cdisVRV3e0?t=3335)
2. **交線投影是圓** [▶ 56:15](https://youtu.be/7cdisVRV3e0?t=3375)：$x^2+y^2=ax+by+c$ ⇔ $\left(x-\frac a2\right)^2+\left(y-\frac b2\right)^2=c+\frac{a^2+b^2}4$。圓心 $\left(\frac a2,\frac b2\right)$，記投影的圓為 $\Gamma'$。
3. **平移微擾 ⇒ 圓內面積 = 圓外面積** [▶ 1:04:06](https://youtu.be/7cdisVRV3e0?t=3846)：令 $\alpha=$ 圓內（$D$ 裡）面積，$\beta=D$ 裡圓外面積，$\alpha+\beta=1$。和二維的道理一樣（「這裡是一個跳躍，從 2 dimension 跳到 3 dimension，但精神一樣」），上下平移平面 ⇒ 極小時 $\alpha=\beta=\frac12$ ⇒ $\pi r^2=\frac12$，$r^2=\frac1{2\pi}$。 [▶ 1:08:31](https://youtu.be/7cdisVRV3e0?t=4111)
4. **轉動微擾 ⇒ 圓心 = $D$ 的重心** [▶ 1:11:17](https://youtu.be/7cdisVRV3e0?t=4277)：設 $P$ 是圓心，要證 $P$ 是 $D$ 的中點 $\left(\frac12,\frac12\right)$。
   - 若不然，過 $P$ 作直線 $L'$，在曲面交線上對應兩點 $C,D$，連成直線 $L$；讓平面 $E$ 以 $L$ 為軸微擾。 [▶ 1:12:24](https://youtu.be/7cdisVRV3e0?t=4344)
   - 投影到 $xy$ 平面，微擾的體積只差一個常數倍（傾斜角的 cos），所以只要在 $xy$ 平面上看面積 × 重心距離。 [▶ 1:15:14](https://youtu.be/7cdisVRV3e0?t=4514)
   - 圓內部分以 $P$ 為對稱中心，自己損益平衡；整體要平衡就要 $D$ 的重心也落在 $L$ 上。對任意過 $P$ 的直線都成立 ⇒ $P$ = $D$ 的重心。 [▶ 1:23:02](https://youtu.be/7cdisVRV3e0?t=4982)
5. **答案**：$\frac a2=\frac b2=\frac12$ ⇒ $a=b=1$；$c=r^2-\frac{a^2+b^2}4=\frac1{2\pi}-\frac12$。 [▶ 1:23:33](https://youtu.be/7cdisVRV3e0?t=5013)

> ⚠️ 待確認：講義例 3 第 3、6 步寫圓心 $\left(-\frac a2,-\frac b2\right)$、得 $a=b=-\frac12$、$c=\frac1{2\pi}-\frac18$。但由 $x^2+y^2=ax+by+c$ 配方，圓心應為 $\left(\frac a2,\frac b2\right)$，得 $a=b=1$、$c=\frac1{2\pi}-\frac12$（上式）。講義的符號與「$\frac a2=\frac12\Rightarrow a=-\frac12$」都像筆誤；課堂上老師只說「$ABC$ 就可以求出來」，沒有寫出數值。

【Q&A】[▶ 1:21:54](https://youtu.be/7cdisVRV3e0?t=4914) 學生請老師再講一遍。老師：也可以用對稱性——整個形狀對 $y=x$ 對稱；不對稱的話可以微擾它。這裡稍微用到投影的概念，回去做功課。

【口頭】[▶ 1:24:04](https://youtu.be/7cdisVRV3e0?t=5044) 三度空間的圖很難畫，有點凌亂。回去先把二維的拋物線消化，再用一點想像力到三維；微擾的體積投影下來只差傾斜角的 cos，所以就等於在平面上看兩塊面積。

---

## 5. 變化題：$D$ 換成四分之一圓盤

[▶ 1:25:07](https://youtu.be/7cdisVRV3e0?t=5107)

**題目**：$\Omega=\{x^2+y^2\le1,\ x,y\ge0\}$（四分之一圓盤），同樣求 $a,b,c$。

【Q&A】[▶ 1:26:41](https://youtu.be/7cdisVRV3e0?t=5201) 學生確認 $x,y$ 都要大於 0；老師：對對對。

1. 平移微擾：圓內面積 $=$ 圓外面積 $=\frac12|\Omega|=\frac12\cdot\frac\pi4$ ⇒ $\pi r^2=\frac\pi8$，$r^2=\frac18$。 [▶ 1:27:46](https://youtu.be/7cdisVRV3e0?t=5266)
2. 轉動微擾：圓心 $=\Omega$ 的重心。【口頭】對稱性其實也是微擾的結果。 [▶ 1:29:32](https://youtu.be/7cdisVRV3e0?t=5372)
3. 四分之一圓的重心微積分學過；圓心、半徑出來，$a,b,c$ 就出來了。 [▶ 1:33:51](https://youtu.be/7cdisVRV3e0?t=5631)

> 以下**不是逐字稿內容**，是依上面的步驟推論的：四分之一單位圓盤的重心是 $\left(\frac4{3\pi},\frac4{3\pi}\right)$，所以 $a=b=\frac8{3\pi}$，$c=r^2-\frac{a^2+b^2}4=\frac18-\frac{32}{9\pi^2}$。

【Q&A】[▶ 1:30:02](https://youtu.be/7cdisVRV3e0?t=5402) 學生問：圓一定整個落在 $\Omega$ 裡面嗎？會不會只有一部分在裡面？老師：平移、轉動兩個條件是獨立的；平衡點一定是 $\Omega$ 的重心。若 $P$ 跑到外面（例如交出一個大圓），過 $P$ 的直線兩邊面積雖然相等，但一邊離得遠，繞出來的體積比較大，損益不會平衡。「回去 detail 你們自己再想一想。」 [▶ 1:32:06](https://youtu.be/7cdisVRV3e0?t=5526)

【口頭】[▶ 1:34:53](https://youtu.be/7cdisVRV3e0?t=5693) 今天講的是很不正規的數學，但無所謂正不正規——數學無定法。很多突破沒有定法，就像五次方程的解，最後用結構來看，群論就出來了。下次介紹用光學原理探討極值。

【講義補充】例 4（外切於單位圓的多邊形以正多邊形面積最小：沿圓弧微擾一邊，$PA>PB$ ⇒ $\triangle QAA'>\triangle QBB'$，損多益少）、例 5（外切於單位球的四面體以正四面體體積最小：切點必為各面重心 ⇒ 各中線等長）課堂沒講。

---

## 6. 一頁速查表

- **微擾法**：先證極小值**存在**；再擾一點點看損益，損多益少 ⇒ 不是極小。
- **例 2**（$f$ 凸）：平移 ⇒ $\beta=\alpha+\gamma$；以 $\beta$ 中點轉動 ⇒ 外側扇形 $\frac12PA^2d\theta$ vs $\frac12PB^2d\theta$ ⇒ $\alpha=\gamma$。交點在 $x=\frac14,\frac34$：$a=2[f(\frac34)-f(\frac14)]$，$b=\frac32f(\frac14)-\frac12f(\frac34)$。
- **Pappus**：$|V|=2\pi\rho|\Omega|$；轉 $\Delta\theta$：$|\Delta V|=|\Omega|\rho\Delta\theta$。轉動微擾平衡 ⇔ 轉軸過截面重心。
- **例 3**（$D=[0,1]^2$）：交線投影是圓；平移 ⇒ 圓內面積 $=\frac12$，$r^2=\frac1{2\pi}$；轉動 ⇒ 圓心 = $D$ 的重心 $(\frac12,\frac12)$ ⇒ $a=b=1$，$c=\frac1{2\pi}-\frac12$。
- **四分之一圓盤**：$r^2=\frac18$，圓心 = 重心 $(\frac4{3\pi},\frac4{3\pi})$。

---

## 7. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 用光學原理（反射、折射）求極值 | 第 37 集 |
| 重心、Pappus、曲面 | 第 49 集起「曲面面積」 |

---

## 附：本集一句話總結

> **不要動不動就微分：先確定極小值存在，再把直線（平面）平移、轉動「一點點」看損益——平移平衡要中段等於兩旁之和，轉動平衡（用 Pappus 定理算體積）要轉軸過截面重心，兩個條件就把 $|f-ax-b|$、$|x^2+y^2-ax-by-c|$ 的極小點找出來了；數學無定法。**

---

## ⚠️ 待確認清單

1. 例 3 的答案：講義 $a=b=-\frac12$、$c=\frac1{2\pi}-\frac18$ 與配方推得的 $a=b=1$、$c=\frac1{2\pi}-\frac12$ 不一致。
2. 上課日期：逐字稿和講義都沒寫。

---

*筆記依據陳金次教授「高等微積分」單元 36 錄影逐字稿（whisper large-v3-turbo，1:35:57）與講義 `33_講義_凸函數與不等式(1).pdf` 整理。*
