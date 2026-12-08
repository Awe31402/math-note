---
course: 高等微積分（臺大數學系，101 學年度）
episode: 30
lecture: 單元 30
date: 待補
video: https://youtu.be/j4Wi1NxbQV4
notes: 講義 `27_講義_正項級數(1).pdf`（第八章）§8.7 末例（複指數函數、指數律、Remark $e^{i\theta}$）、§8.8 冪級數：8.8.1 收斂性、8.8.2 均勻收斂、8.8.3 冪級數基本定理（定理 8.14，Hadamard 公式）pp. 21–25
---

# 第 30 集 · 單元 30：冪級數（Power Series） [▶ 影片](https://youtu.be/j4Wi1NxbQV4)

← 上一集：[29](29-rearrangement-dirichlet-cauchy-product.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[31](31-complex-exp-log-cesaro-abel-sums.md) →

> **課程**：高等微積分（Advanced Calculus），臺大數學系，NTU OCW 101 學年度 — 第 30 集
> **講者**：陳金次教授
> **來源**：YouTube 錄影逐字稿（1:38:00，whisper large-v3-turbo；錄影從複指數函數講到一半開始）＋ 講義 `27_講義_正項級數(1).pdf` pp. 21–25
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【Q&A】` 學生提問與回答
> - `【講義補充】` 講義有、課堂沒講
> - `⚠️ 逐字稿缺字` 字幕聽錯；寫出原字幕和修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：「複數／複指數／複變函數」聽成「負數／戶指數／負指數／戶變函數／互變函數」，「冪級數」聽成「密集數／密集入」，「ratio test」聽成「Ratial test」，「exponential」聽成「Explanetial」，「Cauchy」聽成「Kauchy／Cossey／Kosh」，「Hadamard」聽成「Hadama」，「均勻收斂」聽成「均靈手臉／俊零修念／均勻受念」，「converges uniformly」聽成「Comburgic Uniform／conversion uniform」，「Galois」聽成「加拉奧／格拉奧／Galau／卡拉拉」，「Abel」聽成「阿伯爾／阿貝爾／阿比爾／阿廟」，「Évariste 的哥哥 Alfred」聽成「afraid」，「Van Gogh（梵谷）」聽成「幻谷」，「Lagrange」照原字，「L'Hôpital」聽成「Lobita」，「逐項」聽成「諸相／直向」。以下一律用正確的字。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 複指數函數與指數律](#1-複指數函數與指數律)
- [2. $e^{iy}=\cos y+i\sin y$；$e^z$ 是多對一](#2-eiycos-yisin-yez-是多對一)
- [3. 嚴謹的訓練；Galois 與 Abel](#3-嚴謹的訓練galois-與-abel)
- [4. Cauchy 與複變函數](#4-cauchy-與複變函數)
- [5. 冪級數基本定理（敘述）](#5-冪級數基本定理敘述)
- [6. 什麼是均勻收斂](#6-什麼是均勻收斂)
- [7. 例：$1+z+z^2+\cdots$](#7-例1zz2cdots)
- [8. 證明 (i)：$|z|\le\rho<R$ 上均勻收斂](#8-證明-izle-rhor-上均勻收斂)
- [9. 證明 (ii)：$|z|>R$ 發散](#9-證明-iizr-發散)
- [10. 證明 (iii)：逐項求導（開頭）](#10-證明-iii逐項求導開頭)
- [11. 一頁速查表](#11-一頁速查表)
- [12. 與後續集數的連結](#12-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 講義 |
|---|---|---|
| 複指數、指數律 | [▶ 00:00](https://youtu.be/j4Wi1NxbQV4?t=0) | §8.7 末例 |
| $e^{iy}$、多對一 | [▶ 05:12](https://youtu.be/j4Wi1NxbQV4?t=312) | Remark |
| Galois、Abel、Cauchy | [▶ 14:41](https://youtu.be/j4Wi1NxbQV4?t=881) | — |
| 冪級數基本定理 | [▶ 26:40](https://youtu.be/j4Wi1NxbQV4?t=1600) | 定理 8.14 |
| 均勻收斂 | [▶ 32:54](https://youtu.be/j4Wi1NxbQV4?t=1974) | §8.8.2 |
| 例 $\frac1{1-z}$ | [▶ 48:21](https://youtu.be/j4Wi1NxbQV4?t=2901) | 例 |
| 證明 (i)(ii) | [▶ 1:00:06](https://youtu.be/j4Wi1NxbQV4?t=3606) | 定理 8.14 |
| 證明 (iii) | [▶ 1:15:47](https://youtu.be/j4Wi1NxbQV4?t=4547) | 定理 8.14 (iii) |

---

## 1. 複指數函數與指數律

[▶ 00:00](https://youtu.be/j4Wi1NxbQV4?t=0)

**定義**：$z\in\mathbb C$，
$$
e^z=1+z+\frac{z^2}{2!}+\frac{z^3}{3!}+\cdots
$$

**絕對收斂（$\forall z$）**：ratio test，$\left|\frac{a_{n+1}}{a_n}\right|=\frac{|z|}{n+1}\to0<1$。【口頭】上次說 root test 優於 ratio test 是理論上；實際上 ratio test 好算，能算的時候先用 ratio test 試試看。 [▶ 00:34](https://youtu.be/j4Wi1NxbQV4?t=34)

**指數律** [▶ 02:22](https://youtu.be/j4Wi1NxbQV4?t=142)：兩個都絕對收斂，依 Cauchy product（定理 8.14）可以交叉相乘：
$$
\begin{aligned}
e^a\cdot e^b&=\left(1+a+\frac{a^2}{2!}+\cdots\right)\left(1+b+\frac{b^2}{2!}+\cdots\right)\\
&=1+(a+b)+\frac1{2!}(a^2+2ab+b^2)+\frac1{3!}(a^3+3a^2b+3ab^2+b^3)+\cdots\\
&=1+(a+b)+\frac{(a+b)^2}{2!}+\frac{(a+b)^3}{3!}+\cdots=e^{a+b}.
\end{aligned}
$$
（$\frac{a^2b}{2!}$ 提出 $\frac1{3!}$ 就跑出 3 倍；一般項用歸納法 / 二項式定理。）【口頭】這樣就把指數函數推廣到複變函數上——**複指數**。 [▶ 04:36](https://youtu.be/j4Wi1NxbQV4?t=276)

---

## 2. $e^{iy}=\cos y+i\sin y$；$e^z$ 是多對一

[▶ 05:12](https://youtu.be/j4Wi1NxbQV4?t=312)

$z=x+iy$，依指數律 $e^z=e^x\cdot e^{iy}$。而 [▶ 05:42](https://youtu.be/j4Wi1NxbQV4?t=342)
$$
e^{iy}=1+iy-\frac{y^2}{2!}-i\frac{y^3}{3!}+\frac{y^4}{4!}+\cdots=\left(1-\frac{y^2}{2!}+\frac{y^4}{4!}-\cdots\right)+i\left(y-\frac{y^3}{3!}+\cdots\right)=\cos y+i\sin y .
$$
絕對收斂的級數次序亂排不改變收斂值，所以可以把實部、虛部分開。 [▶ 06:12](https://youtu.be/j4Wi1NxbQV4?t=372)

【口頭】[▶ 07:18](https://youtu.be/j4Wi1NxbQV4?t=438) 高中有沒有用到 $e^{i\theta}=\cos\theta+i\sin\theta$？物理上應該碰到過。

所以 $e^z=e^x(\cos y+i\sin y)$，且 [▶ 08:20](https://youtu.be/j4Wi1NxbQV4?t=500)
$$
e^{z+2n\pi i}=e^x\left[\cos(y+2n\pi)+i\sin(y+2n\pi)\right]=e^z,\qquad n\in\mathbb Z .
$$

**多對一** [▶ 09:34](https://youtu.be/j4Wi1NxbQV4?t=574)：$z$ 平面上 $z,\ z+2\pi i,\ z+4\pi i,\dots$ 都映到 $w$ 平面上同一點 $w=e^z$。實數的 $e^x$ 導數為正、一對一，複指數卻是多對一。 [▶ 12:28](https://youtu.be/j4Wi1NxbQV4?t=748)

【口頭】[▶ 13:40](https://youtu.be/j4Wi1NxbQV4?t=820) 對數是指數的反函數，多對一的反函數不存在。像三角函數：取一段定義域，反三角函數就存在。這裡取帶狀區域 $0\le\operatorname{Im}z<2\pi$，之後會證明在上面是一對一，就可以談反函數——複對數，講完冪級數再談。

---

## 3. 嚴謹的訓練；Galois 與 Abel

[▶ 14:41](https://youtu.be/j4Wi1NxbQV4?t=881)

【口頭】微積分裡冪級數拿來就用，不嚴謹不能說不好，太嚴謹會處處礙手礙腳。但高微是近代數學的嚴格訓練；嚴謹久了有感覺，再放鬆就沒關係，因為你懂了。不經過這道手續，再有才華也「不登大雅之堂」。

【口頭】[▶ 15:46](https://youtu.be/j4Wi1NxbQV4?t=946) **Galois** 是悲劇的天才：一直考不進巴黎綜合理工學院，論文給 Cauchy、Lagrange 看都沒被接受；為了感情與人決鬥，前夜把東西寫下來，隔天中槍身亡。臨終對哭泣的哥哥說：「Don't cry, I need all my courage to die at the age of twenty.」現在你們都要讀 Galois theory。

【口頭】[▶ 19:39](https://youtu.be/j4Wi1NxbQV4?t=1179) **Abel** 是挪威人，那時挪威是數學的荒郊野外，他卻解決了五次方程式（老師起初也不相信，第一次稿件有錯，後來修正）。到德國、巴黎遊學，得了結核病，29 歲過世。但他死後很光彩：Oslo 有他的雕像，政府發行郵票紀念他——比梵谷好一點，梵谷一輩子潦倒，死後一張畫賣到七千萬美金。

---

## 4. Cauchy 與複變函數

[▶ 21:45](https://youtu.be/j4Wi1NxbQV4?t=1305)

【口頭】Cauchy 活得很光彩。Cauchy product、Cauchy sequence、Cauchy criterion、高中的柯西不等式都是同一個人。大三讀複變函數，天字第一號定理是 **Cauchy 定理**：複變函數在封閉曲線上及內部每一點都可導，則沿這條曲線的線積分為 0；由此展開整個複變理論。

【口頭】[▶ 22:45](https://youtu.be/j4Wi1NxbQV4?t=1365) 實變不可捉摸，複變非常漂亮，漂亮到會讓你嚇一跳——因為複數的代數結構對導數的要求非常強烈：
$$
f'(a)=\lim_{z\to a}\frac{f(z)-f(a)}{z-a}\quad(z\text{ 從所有方向趨近 }a).
$$
實數 $x\to a$ 導數存在，二階導數未必存在、導數未必連續；複變函數一階導數存在，各階導數都存在，還可以寫成冪級數（Taylor 展開）。

【口頭】[▶ 24:32](https://youtu.be/j4Wi1NxbQV4?t=1472) 複變由 Cauchy 而下人才輩出，都是法國人。艾菲爾鐵塔第一層樓板四周刻了 72 位法國賢人（科學家、工程師），Cauchy 的名字就在上面。相對地，Cantor 得了憂鬱症，在精神病院結束人生。

---

## 5. 冪級數基本定理（敘述）

[▶ 26:40](https://youtu.be/j4Wi1NxbQV4?t=1600)

【口頭】實的冪級數和複的冪級數道理一樣，所以用複數寫。

**定理 8.14（冪級數基本定理）** [▶ 27:27](https://youtu.be/j4Wi1NxbQV4?t=1647)：$f(z)=\sum_{n=0}^\infty a_nz^n$，$a_n,z\in\mathbb C$。令
$$
\frac1R=\limsup_{n\to\infty}\sqrt[n]{|a_n|}\qquad(\textbf{Hadamard 公式}).
$$
則

- (i) 在 $|z|<R$ 上收斂（絕對收斂）；在 $|z|\le\rho<R$ 上**均勻收斂**——「進來一點點」就均勻收斂。 [▶ 29:08](https://youtu.be/j4Wi1NxbQV4?t=1748)
- (ii) $|z|>R$ 時 $\sum a_nz^n$ 發散；事實上 $\{a_nz^n\}$ **unbounded**。 [▶ 30:35](https://youtu.be/j4Wi1NxbQV4?t=1835)
- (iii) 可以逐項求導：$f'(z)=\sum_{n=1}^\infty na_nz^{n-1}$，$|z|<R$。導數可以逐項行之，所以積分也可以逐項行之。 [▶ 31:49](https://youtu.be/j4Wi1NxbQV4?t=1909)

$R$ 稱為**收斂半徑**。

---

## 6. 什麼是均勻收斂

[▶ 32:54](https://youtu.be/j4Wi1NxbQV4?t=1974)

**逐點收斂**：在 $z_0$ 收斂到 $f(z_0)$，即 $\forall\varepsilon\ \exists N$，$|S_n(z_0)-f(z_0)|<\varepsilon$（$n>N$），$S_n(z)=\sum_{k=0}^na_kz^k$。等價於 Cauchy criterion：$|S_m(z_0)-S_n(z_0)|<\varepsilon$（$m,n>N$）。這裡的 $N$ **depend on $\varepsilon$ 和 $z_0$**。 [▶ 35:22](https://youtu.be/j4Wi1NxbQV4?t=2122)

**均勻收斂** [▶ 37:28](https://youtu.be/j4Wi1NxbQV4?t=2248)：$N$ 跟 $z_0$ 無關，對空間沒有分別。$\Omega$ 為區域，若 $\forall\varepsilon>0$，$\exists N$（independent of $z$），
$$
|S_n(z)-f(z)|<\varepsilon\qquad\forall z\in\Omega,\ n>N ,
$$
稱 $S_n$ 在 $\Omega$ 上**均勻收斂**到 $f$（converges uniformly）。等價的 Cauchy 形式：$|S_m(z)-S_n(z)|<\varepsilon$，$\forall z\in\Omega$，$m,n>N$。 [▶ 40:06](https://youtu.be/j4Wi1NxbQV4?t=2406)

**尾巴的說法** [▶ 45:11](https://youtu.be/j4Wi1NxbQV4?t=2711)：$f(z)=S_n(z)+T_n(z)$，$T_n(z)=\sum_{k\ge n}a_kz^k$（尾巴）。均勻收斂 ⇔ $\forall\varepsilon\ \exists N$，$|T_n(z)|<\varepsilon$，$\forall z\in\Omega$，$n>N$。【口頭】級數的尾巴要**均勻地小**，跟位置沒有關係。 [▶ 47:36](https://youtu.be/j4Wi1NxbQV4?t=2856)

> ⚠️ 逐字稿缺字：[▶ 43:42](https://youtu.be/j4Wi1NxbQV4?t=2622)–[▶ 44:41](https://youtu.be/j4Wi1NxbQV4?t=2681) 整段亂碼（重複「博兰」），推測是寫 Hadamard 公式和尾巴記號的過程，依講義 §8.8.2 補。

---

## 7. 例：$1+z+z^2+\cdots$

[▶ 48:21](https://youtu.be/j4Wi1NxbQV4?t=2901)

$1+z+z^2+\cdots=\frac1{1-z}$，依 root test 或 ratio test 在 $|z|<1$ 收斂。

**(a) $|z|\le\rho<1$ 上均勻收斂** [▶ 48:55](https://youtu.be/j4Wi1NxbQV4?t=2935)：
$$
|T_n(z)|\le\sum_{k\ge n}\rho^k=\frac{\rho^n}{1-\rho}<\varepsilon\qquad\text{當 }n>\frac{\ln[\varepsilon(1-\rho)]}{\ln\rho}.
$$
$N$ 取這個數的整數部分加 1（未必是整數），與 $z$ 無關。 [▶ 50:02](https://youtu.be/j4Wi1NxbQV4?t=3002)

**(b) $|z|<1$ 上不均勻收斂** [▶ 51:57](https://youtu.be/j4Wi1NxbQV4?t=3117)：取 $z=x\in(0,1)$，
$$
T_n(x)=\sum_{k\ge n}x^k=\frac{x^n}{1-x}<\varepsilon\iff n>\frac{\ln[\varepsilon(1-x)]}{\ln x}.
$$
當 $x\to1^-$：分子 $\ln[\varepsilon(1-x)]\to-\infty$，分母 $\ln x\to0^-$，所以
$$
\frac{\ln[\varepsilon(1-x)]}{\ln x}\to+\infty ,
$$
所需的 $N$ 無界，找不到共同的 $N$。 [▶ 54:46](https://youtu.be/j4Wi1NxbQV4?t=3286)

> ⚠️ 逐字稿缺字：[▶ 54:46](https://youtu.be/j4Wi1NxbQV4?t=3286)–[▶ 55:56](https://youtu.be/j4Wi1NxbQV4?t=3356) L'Hôpital 那段亂碼（「s1-s2 in Thanos」等），只能確定結論「當 $x$ 很接近 1 時，你找不到一個共同的 $N$」。上式為依此結論補的計算。

【口頭】[▶ 58:08](https://youtu.be/j4Wi1NxbQV4?t=3488) 這個級數只在 $|z|<1$ 裡面收斂；均勻收斂要再進來一點點。

---

## 8. 證明 (i)：$|z|\le\rho<R$ 上均勻收斂

[▶ 1:00:06](https://youtu.be/j4Wi1NxbQV4?t=3606)

1. 給定 $\rho<R$，在中間取 $r$：$\rho<r<R$。則 $\frac1r>\frac1R=\limsup\sqrt[n]{|a_n|}$。 [▶ 1:00:36](https://youtu.be/j4Wi1NxbQV4?t=3636)
2. limsup 右邊頂多有窮項 ⇒ $\exists N$，$\sqrt[n]{|a_n|}<\frac1r$，即 $|a_n|<\frac1{r^n}$（$n>N$）。 [▶ 1:01:54](https://youtu.be/j4Wi1NxbQV4?t=3714)
3. 對 $|z|\le\rho$、$n>N$： [▶ 1:03:03](https://youtu.be/j4Wi1NxbQV4?t=3783)
$$
|T_n(z)|\le\sum_{k\ge n}|a_k||z|^k\le\sum_{k\ge n}\left(\frac\rho r\right)^k .
$$
4. $\frac\rho r<1$——這就是為什麼要取 $r$ 比 $\rho$ 大——等比級數的尾巴當然會很小：$<\varepsilon$ 當 $n$ 大於某個與 $z$ 無關的 $N$。 [▶ 1:04:40](https://youtu.be/j4Wi1NxbQV4?t=3880)
5. 所以在 $|z|\le\rho$ 上均勻收斂；$\rho<R$ 任意 ⇒ 在 $|z|<R$ 收斂。 $\square$ [▶ 1:06:17](https://youtu.be/j4Wi1NxbQV4?t=3977)

【口頭】[▶ 1:07:37](https://youtu.be/j4Wi1NxbQV4?t=4057) 進來一點點才均勻收斂；在整個圓盤上不敢說，因為不同半徑需要的 $N$ 不一樣——剛才 $\frac1{1-z}$ 就是例子。

---

## 9. 證明 (ii)：$|z|>R$ 發散

[▶ 1:13:19](https://youtu.be/j4Wi1NxbQV4?t=4399)

1. $|z|>R$，取 $r$：$|z|>r>R$。則 $\frac1r<\frac1R=\limsup\sqrt[n]{|a_n|}$。
2. limsup 左邊一點點有無窮多項 ⇒ 存在無窮多個 $n$，$\sqrt[n]{|a_n|}>\frac1r$，即 $|a_n|>\frac1{r^n}$。 [▶ 1:14:40](https://youtu.be/j4Wi1NxbQV4?t=4480)
3. 對這些 $n$：$|a_nz^n|>\left(\frac{|z|}r\right)^n\to\infty$ ⇒ $\{a_nz^n\}$ unbounded ⇒ 發散。 $\square$

> ⚠️ 逐字稿缺字：[▶ 1:15:17](https://youtu.be/j4Wi1NxbQV4?t=4517) 第 3 步逐字稿只到「那你對這些 n」，結論依講義定理 8.14 (ii) 補。

---

## 10. 證明 (iii)：逐項求導（開頭）

[▶ 1:15:47](https://youtu.be/j4Wi1NxbQV4?t=4547)

【口頭】這是這個定理的核心部分。

1. **$g(z)=\sum na_nz^{n-1}$ 的收斂半徑也是 $R$** [▶ 1:16:47](https://youtu.be/j4Wi1NxbQV4?t=4607)：乘上 $z$ 比較好比較，$zg(z)=\sum na_nz^n$，而 $\lim\sqrt[n]n=1$ ⇒ $\limsup\sqrt[n]{n|a_n|}=\limsup\sqrt[n]{|a_n|}=\frac1R$。 [▶ 1:18:50](https://youtu.be/j4Wi1NxbQV4?t=4730) 所以 $g$ 在 $|z|\le\rho<R$ 上均勻收斂。 [▶ 1:24:35](https://youtu.be/j4Wi1NxbQV4?t=5075)

【Q&A】[▶ 1:19:27](https://youtu.be/j4Wi1NxbQV4?t=4767) 學生指出 $g$ 的係數前面漏了 $n$；老師：「對不起，我漏掉了，謝謝。」

2. **要證 $f'(z_0)=g(z_0)$** [▶ 1:25:08](https://youtu.be/j4Wi1NxbQV4?t=5108)：取 $|z_0|<\rho<R$，在 $|z|\le\rho$ 裡考慮。寫 $f=S_n+T_n$、$g=S_n'+(\text{尾巴})$： [▶ 1:26:14](https://youtu.be/j4Wi1NxbQV4?t=5174)
$$
\frac{f(z)-f(z_0)}{z-z_0}-g(z_0)=\underbrace{\left[\frac{S_n(z)-S_n(z_0)}{z-z_0}-S_n'(z_0)\right]}_{①}+\underbrace{\frac{T_n(z)-T_n(z_0)}{z-z_0}}_{②}-\underbrace{\sum_{k\ge n}ka_kz_0^{k-1}}_{③}.
$$
3. **③** [▶ 1:28:36](https://youtu.be/j4Wi1NxbQV4?t=5316)：收斂級數 $g$ 的尾巴，$<\varepsilon$ 當 $n>N$。
4. **②** [▶ 1:31:08](https://youtu.be/j4Wi1NxbQV4?t=5468)：$\frac{z^k-z_0^k}{z-z_0}=z^{k-1}+z^{k-2}z_0+\cdots+z_0^{k-1}$，每項絕對值 $\le\rho^{k-1}$，共 $k$ 項 ⇒ $|②|\le\sum_{k\ge n}k|a_k|\rho^{k-1}$，也是收斂級數的尾巴，$<\varepsilon$ 當 $n>N$（同一個 $N$）。 [▶ 1:32:08](https://youtu.be/j4Wi1NxbQV4?t=5528)
5. **①** [▶ 1:32:40](https://youtu.be/j4Wi1NxbQV4?t=5560)：$S_n$ 是多項式，$z\to z_0$ 時 ① $\to0$：$\exists\delta$（$B_\delta(z_0)\subset\{|z|<\rho\}$，$\delta$ 不能取到外面），$|z-z_0|<\delta$ ⇒ $|①|<\varepsilon$。 [▶ 1:34:32](https://youtu.be/j4Wi1NxbQV4?t=5672)
6. 合起來 $\left|\frac{f(z)-f(z_0)}{z-z_0}-g(z_0)\right|<3\varepsilon$（$0<|z-z_0|<\delta$）⇒ $f'(z_0)=g(z_0)$，可以逐項求導；所以也可以逐項積分，下次再講。 [▶ 1:36:50](https://youtu.be/j4Wi1NxbQV4?t=5810)

> 以下**不是逐字稿內容**：第 4 步用到 $\sum k|a_k|\rho^{k-1}$ 收斂——因為 $\rho<R$ 且 $g$ 的收斂半徑是 $R$，由 (i) 的絕對收斂得到。

【口頭】[▶ 1:37:58](https://youtu.be/j4Wi1NxbQV4?t=5878) 這個同學常常幫我指正，應該給他拍手。

【口頭】[▶ 1:08:14](https://youtu.be/j4Wi1NxbQV4?t=4094) 下課時有同學問「是不是該決鬥」。老師舉李白「古來聖賢皆寂寞，惟有飲者留其名」、西方父子為情決鬥的電影、Pushkin 為妻子與軍官決鬥身亡為例，勸大家不要做這種事：孔子說「其爭也君子」，應讓對方選擇，而不是殺死情敵。 [▶ 1:12:00](https://youtu.be/j4Wi1NxbQV4?t=4320) 之後又談到一個小時候以跳潭威脅父親的故事（出自毛澤東的自述），對照一位水果攤老闆對同樣的童年舉動感到自責。

---

## 11. 一頁速查表

- **$e^z=\sum\frac{z^n}{n!}$**：處處絕對收斂；Cauchy product ⇒ $e^ae^b=e^{a+b}$；$e^{iy}=\cos y+i\sin y$；$e^{z+2n\pi i}=e^z$（多對一）。
- **Hadamard**：$\frac1R=\limsup\sqrt[n]{|a_n|}$。
- **(i)** $|z|\le\rho<R$ 均勻收斂：取 $\rho<r<R$，$|a_n|<r^{-n}$，$|T_n(z)|\le\sum(\rho/r)^k$。
- **(ii)** $|z|>R$：無窮多個 $|a_n|>r^{-n}$，$|a_nz^n|>(|z|/r)^n\to\infty$。
- **(iii)** $\sum na_nz^{n-1}$ 收斂半徑也是 $R$（$\sqrt[n]n\to1$）；$\frac{f(z)-f(z_0)}{z-z_0}-g(z_0)$ 拆成多項式部分 + 兩個尾巴。
- **均勻收斂**：$N$ 只跟 $\varepsilon$ 有關；⇔ 尾巴均勻地小。$\frac1{1-z}$：$|z|\le\rho<1$ 均勻，$|z|<1$ 不均勻（$x\to1$ 時 $N\to\infty$）。

---

## 12. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 逐項積分、複對數 $\log z$ | 第 31 集 複指數、複對數函數 |
| 在收斂圓邊界上的行為（Abel 定理） | 第 32 集 |
| 冪級數唯一性 | 第 32 集 冪級數唯一定理 |
| 均勻收斂的一般理論 | 第 54 集起 函數列 |

---

## 附：本集一句話總結

> **冪級數 $\sum a_nz^n$ 的收斂半徑由 Hadamard 公式 $\frac1R=\limsup\sqrt[n]{|a_n|}$ 決定：圓內收斂、進來一點點就均勻收斂、圓外連項都無界，而且可以逐項求導；複指數 $e^z$ 由此定義，滿足指數律、$e^{iy}=\cos y+i\sin y$，卻是週期 $2\pi i$ 的多對一函數。**

---

## ⚠️ 待確認清單

1. 上課日期：逐字稿和講義都沒寫。

---

*筆記依據陳金次教授「高等微積分」單元 30 錄影逐字稿（whisper large-v3-turbo，1:38:00）與講義 `27_講義_正項級數(1).pdf` 整理。*
