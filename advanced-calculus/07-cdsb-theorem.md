---
course: 高等微積分（臺大數學系，101 學年度）
episode: 7
lecture: 單元 7
date: 待補
video: https://youtu.be/HvBmPpvBbdI
notes: 講義 `9_講義_集合論的公理化.pdf`（第三章）§3.4「CDSB（Schröder–Bernstein）定理」pp. 6–10、§3.5 開頭 p. 10
---

# 第 7 集 · 單元 7：CDSB（Schröder–Bernstein）定理 [▶ 影片](https://youtu.be/HvBmPpvBbdI)

← 上一集：[06](06-uncountable-reals.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[08](08-beyond-infinity-axioms-of-set-theory.md) →

> **課程**：高等微積分（Advanced Calculus），臺大數學系，NTU OCW 101 學年度 — 第 7 集
> **講者**：陳金次教授
> **來源**：YouTube 錄影逐字稿（1:33:35，whisper large-v3-turbo）＋ 講義 `9_講義_集合論的公理化.pdf` pp. 6–10
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【講義補充】` 講義有、課堂沒講
> - `⚠️ 逐字稿缺字` 字幕聽錯；寫出原字幕和修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：「1-1 onto」聽成「彎彎凹凸／溫暖濃溶圖／萬物濃溶圖／1,1,2」，「基數」聽成「基礎／技術」，「同基」聽成「統計／同級」，「映（map）」聽成「印／硬／櫻」，「Δ（delta）」聽成「data」，「核」聽成「盒／和」，「溯源」聽成「塑緣／做原」，「源頭不明」聽成「原刀不明」，「Kőnig」聽成「Kennig／Koeniger／Penning／Keynick」，「Schröder」聽成「許厚德／Sherod／Shiroud」，「Bernstein」聽成「Burnstar／Wernstein／文斯坦」，「Hilbert space」聽成「Hear of space／hierb space」，「收斂」聽成「收免／收念」。以下一律用正確的字。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 上一集的補充](#1-上一集的補充)
- [2. 動機：$\ell^2$ 的基數](#2-動機ell2-的基數)
- [3. 歷史與名稱](#3-歷史與名稱)
- [4. Theorem 3.8：剝洋蔥法（Bernstein）](#4-theorem-38剝洋蔥法bernstein)
- [5. Theorem 3.9：CDSB 定理](#5-theorem-39cdsb-定理)
- [6. 溯源法（Kőnig）](#6-溯源法kőnig)
- [7. 兩個證明本質上一樣](#7-兩個證明本質上一樣)
- [8. 下集預告：九霄雲外更有天](#8-下集預告九霄雲外更有天)
- [9. 一頁速查表](#9-一頁速查表)
- [10. 與後續集數的連結](#10-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 講義 |
|---|---|---|
| 補充：$\mathbb R\sim(0,1)$；Thm 3.7 的那一步 | [▶ 00:00](https://youtu.be/HvBmPpvBbdI?t=0) | — |
| $\ell^2$ 與 Hilbert space | [▶ 05:10](https://youtu.be/HvBmPpvBbdI?t=310) | §3.4 p. 6 |
| 歷史 | [▶ 13:02](https://youtu.be/HvBmPpvBbdI?t=782) | p. 7 |
| Thm 3.8 剝洋蔥法 | [▶ 20:48](https://youtu.be/HvBmPpvBbdI?t=1248) | pp. 7–8 |
| Thm 3.9 CDSB 定理 | [▶ 50:31](https://youtu.be/HvBmPpvBbdI?t=3031) | p. 8 |
| Kőnig 溯源法 | [▶ 53:50](https://youtu.be/HvBmPpvBbdI?t=3230) | pp. 9–10 |
| 兩個證明的比較 | [▶ 1:11:25](https://youtu.be/HvBmPpvBbdI?t=4285) | p. 10 |
| §3.5 開頭：Cantor 受到的批判 | [▶ 1:29:29](https://youtu.be/HvBmPpvBbdI?t=5369) | §3.5、§3.6 |

---

## 1. 上一集的補充

**$\mathbb R$ 為什麼不可數** [▶ 00:00](https://youtu.be/HvBmPpvBbdI?t=0)：有同學問「$(0,1)$ 不可數，那怎麼知道 $\mathbb R$ 不可數？」很簡單，$\tan x$ 把 $\left(-\frac\pi2,\frac\pi2\right)$ 1-1 onto 映到整個 $\mathbb R$；再把 $(0,1)$ 平移、壓縮（例如 $x\mapsto\pi x-\frac\pi2$）映到 $\left(-\frac\pi2,\frac\pi2\right)$。「這種函數很多，隨便舉都有。」

$$
(0,1)\xrightarrow{\ x\mapsto \pi x-\frac\pi2\ }\left(-\tfrac\pi2,\tfrac\pi2\right)\xrightarrow{\ \tan\ }\mathbb R .
$$

**Thm 3.7 被跳掉的那一步** [▶ 02:16](https://youtu.be/HvBmPpvBbdI?t=136)：上一集把「$T\to S\times S\times\cdots$」那一步拿掉了。老師說其實放進來也沒關係：$T=\mathbb R\times\mathbb R\times\cdots$ 可以 1-1 onto 映到 $S\times S\times\cdots$，後者可以 1-1 onto 映到自然數無窮方陣，方陣又可以拉直映到 $S$；$S$ 的基數已知和 $\mathbb R$ 相同，所以這些集合的基數都和 $\mathbb R$ 相同。順便也證明了 $S\times S\times\cdots$ 的基數和 $\mathbb R$ 一樣。 [▶ 03:52](https://youtu.be/HvBmPpvBbdI?t=232)

---

## 2. 動機：$\ell^2$ 的基數

[▶ 05:10](https://youtu.be/HvBmPpvBbdI?t=310)

**例**：
$$
\ell^2=\left\{\mathbf x=(x_1,x_2,\dots):\ x_n\in\mathbb R,\ \sum_{n=1}^\infty x_n^2<\infty\right\}.
$$

- **距離**：$\|\mathbf x-\mathbf y\|=\left[\sum_{n=1}^\infty(x_n-y_n)^2\right]^{1/2}$。平方和收斂的條件保證它有限。 [▶ 06:10](https://youtu.be/HvBmPpvBbdI?t=370)
- **內積**：$(\mathbf x,\mathbf y)=\sum_{n=1}^\infty x_ny_n$。有內積就有「垂直」：$(\mathbf x,\mathbf y)=0$。

這是一個無窮維空間，叫 **Hilbert space**。【口頭】[▶ 08:54](https://youtu.be/HvBmPpvBbdI?t=534) 最簡單的例子是有窮維的 $\mathbb R^n$；Hilbert space 把它推廣到無窮維。要算一點到原點的距離，必須要求平方和收斂。以後會常常看到這種空間。

**問：此空間的基數為何？** [▶ 09:54](https://youtu.be/HvBmPpvBbdI?t=594)

1. 取 $E_1=\{(x_1,0,0,\dots): x_1\in\mathbb R\}$。$E_1\subset\ell^2$，且 $E_1$ 和 $\mathbb R$ 無異。
2. $T=\mathbb R\times\mathbb R\times\cdots$ 的元素不必平方和收斂，所以 $\ell^2\subset T$。 [▶ 10:42](https://youtu.be/HvBmPpvBbdI?t=642)
3. 我們有 $\mathbb R\sim E_1\subset\ell^2\subset T$，而 $T$ 和 $\mathbb R$ 有相同基數。「因此」$\ell^2$ 和 $\mathbb R$ 有相同基數？ [▶ 12:00](https://youtu.be/HvBmPpvBbdI?t=720)

這個「因此」在有窮世界是對的；**到了無窮世界，它還成立嗎？** [▶ 12:32](https://youtu.be/HvBmPpvBbdI?t=752)

---

## 3. 歷史與名稱

[▶ 13:02](https://youtu.be/HvBmPpvBbdI?t=782)（講義 p. 7）

- **1883**：Cantor 首先提出這個疑問：$A\supset B\supset C$，$A\sim C$，是否 $A\sim B$？他稍後給予證明，但證明建立在 **Axiom of Choice** 上（下一集介紹），他自己不很滿意。
- **1887**：Dedekind 也證明了，但沒有發表。【口頭】「未發表就沒有 credit，數學上是這樣。」 [▶ 15:25](https://youtu.be/HvBmPpvBbdI?t=925)
- **1895**：Cantor 在 Seminar 中又提出這個問題，Bernstein 是在座的學生之一。
- **1896**：Schröder 提出證明，但被證明有瑕疵。
- **1897**：Bernstein 證明了它，不需用 Axiom of Choice。
- **1898**：E. Borel 在新書中稱它為 **Schröder–Bernstein 定理**，名稱沿用下來。

【口頭】[▶ 19:18](https://youtu.be/HvBmPpvBbdI?t=1158) Cantor 和 Dedekind 都沒被列進去。為了紀念四個人，老師稱它為 **CDSB 定理**（C = Cantor，D = Dedekind，S = Schröder，B = Bernstein）。

**定義**：給定 $A,B$，若 $A,B$ 有相同基數（存在對射 $f:A\to B$），記作 $A\sim B$。

---

## 4. Theorem 3.8：剝洋蔥法（Bernstein）

[▶ 20:48](https://youtu.be/HvBmPpvBbdI?t=1248)

**Theorem 3.8**：$A\supset B\supset C$。若 $A\sim C$，則 $A\sim B\sim C$。

【口頭】[▶ 21:24](https://youtu.be/HvBmPpvBbdI?t=1284) 下面的證明，老師查文獻沒有標明是誰的，猜應該是 Bernstein 的證明。老師稱它為**剝洋蔥法**：一層一層剝下去。

**(i) 內映造蔥** [▶ 22:00](https://youtu.be/HvBmPpvBbdI?t=1320)

1. 設 $f$ 為對射，把 $A$ 映成 $C$。令 $A_1=A$，$A_2=B$，$A_3=C$。（要一直做下去，所以標上 index。）
2. 把 $B$ 向內映：令 $A_4=f(A_2)$。因為 $f$ 把 $A_1$ 對應到 $A_3$，所以 $A_1$ 的子集 $A_2$ 映到 $A_3$ 的子集： [▶ 28:13](https://youtu.be/HvBmPpvBbdI?t=1693)
$$
A_1\supset A_2\supset A_3\supset A_4,\qquad A_1\sim A_3,\quad A_2\sim A_4 .
$$
3. 再把 $A_3$ 向內映，令 $A_5=f(A_3)$；同樣把 $A_4$ 向內映，令 $A_6=f(A_4)$。依此類推以致無窮，得蔥列 [▶ 29:17](https://youtu.be/HvBmPpvBbdI?t=1757)
$$
A_1\supset A_2\supset A_3\supset A_4\supset A_5\supset A_6\supset\cdots
$$
其中 $A_1\sim A_3\sim A_5\sim\cdots$，$A_2\sim A_4\sim A_6\sim\cdots$。

> ⚠️ 逐字稿缺字：[▶ 23:14](https://youtu.be/HvBmPpvBbdI?t=1394) 老師先寫 $A_4=f(A_1)$，[▶ 27:39](https://youtu.be/HvBmPpvBbdI?t=1659) 說「我這個順序稍微修改一下」，改成 $A_4=f(A_2)$、$A_5=f(A_3)$、$A_6=f(A_4)$，與講義一致。

**(ii) 剝蔥** [▶ 31:32](https://youtu.be/HvBmPpvBbdI?t=1892)

4. 令 $\Delta_n=A_n-A_{n+1}$（洋蔥的第 $n$ 層肉），$K=\bigcap_{n=1}^\infty A_n$（想像此洋蔥有核）。
5. $f$ 是對射，把 $A_1$ 映成 $A_3$、把 $A_2$ 映成 $A_4$，所以把差集 $\Delta_1=A_1-A_2$ 映成 $A_3-A_4=\Delta_3$。同理： [▶ 34:54](https://youtu.be/HvBmPpvBbdI?t=2094)
$$
\Delta_1\sim\Delta_3\sim\Delta_5\sim\cdots\ (\text{奇數層基數同}),\qquad \Delta_2\sim\Delta_4\sim\Delta_6\sim\cdots\ (\text{偶數層基數同}).
$$
6. 又 [▶ 38:13](https://youtu.be/HvBmPpvBbdI?t=2293)
$$
\begin{aligned}
A=A_1&=\Delta_1\cup\Delta_2\cup\Delta_3\cup\Delta_4\cup\cdots\cup K\\
B=A_2&=\phantom{\Delta_1\cup{}}\Delta_2\cup\Delta_3\cup\Delta_4\cup\cdots\cup K
\end{aligned}
$$
7. 經過 $f$ 的映射，$A$ 中 $\Delta_1$ 可以對射到 $B$ 中 $\Delta_3$，$\Delta_3$ 對射到 $\Delta_5$……即 $A$ 中 $\Delta_1\cup\Delta_3\cup\Delta_5\cup\cdots$ 可以對射到 $B$ 中 $\Delta_3\cup\Delta_5\cup\Delta_7\cup\cdots$。**偶數層和核不必理它**，用 identity map 映過去。 [▶ 40:22](https://youtu.be/HvBmPpvBbdI?t=2422) 令 [▶ 41:22](https://youtu.be/HvBmPpvBbdI?t=2482)
$$
g(x)=\begin{cases} f(x), & x\in\Delta_1\cup\Delta_3\cup\Delta_5\cup\cdots\\ x, & \text{其他}\end{cases}
$$
則 $g:A\to B$ 為一對一且映成。故定理成立。 $\square$

> 以下**不是逐字稿內容**，是驗證第 7 步：$g$ 把奇數層 $\Delta_{2k-1}$ 1-1 onto 映到 $\Delta_{2k+1}$（$k\ge1$），合起來蓋滿 $\Delta_3\cup\Delta_5\cup\cdots$；偶數層和 $K$ 不動。各層互不相交，所以 $g$ 是 1-1；$B$ 的每一塊都被蓋到，所以 onto。

**Remark（核是不動的）** [▶ 42:46](https://youtu.be/HvBmPpvBbdI?t=2566)：事實上 $f:K\to K$。理由：
$$
x\in K\Rightarrow x\in A_n\ \forall n\Rightarrow f(x)\in A_{n+2}\ \forall n\Rightarrow f(x)\in\bigcap_{n=1}^\infty A_n=K .
$$

【講義補充】上述 $g$ 不能取 $f$（全部都用 $f$），因為這麼一來 $B$ 中的 $\Delta_2$ 就沒人跟它對應了！

---

## 5. Theorem 3.9：CDSB 定理

[▶ 50:31](https://youtu.be/HvBmPpvBbdI?t=3031)

【口頭】剛才 $A\supset B\supset C$ 是同一個集合的子集。一般書上的 Schröder–Bernstein 定理，$A,B$ 兩個集合不一定相同：

**Theorem 3.9（CDSB 定理）**：給定集合 $A,B$。若 $A\sim B^*\subset B$，且 $B\sim A^*\subset A$，則 $A\sim B$。

（換句話說：$A$ 可以 1-1 映進 $B$，$B$ 可以 1-1 映進 $A$，則 $A\sim B$。）

**證明** [▶ 51:33](https://youtu.be/HvBmPpvBbdI?t=3093)：

1. $B^*\subset B$，$B\sim A^*$ ⇒ $B^*$ 映到 $A^*$ 的某個子集 $A^{**}$：$B^*\sim A^{**}\subset A^*$。（把子集再「往內映」。）
2. 假設 $A\sim B^*$，所以 $A\sim A^{**}$。
3. $A\supset A^*\supset A^{**}$ 且 $A\sim A^{**}$，由 Theorem 3.8：$A\sim A^*\sim A^{**}$。
4. 故 $A\sim A^*\sim B$。 $\square$

**回到 $\ell^2$**：$\mathbb R\sim E_1\subset\ell^2$（$\ell^2$ 中有和 $\mathbb R$ 同基數的子集），$\ell^2\subset T\sim\mathbb R$（$\mathbb R$ 中有和 $\ell^2$ 同基數的子集），由 CDSB 定理，$\ell^2\sim\mathbb R$。

> 以上「回到 $\ell^2$」一段**不是逐字稿內容**，是依講義 p. 6 的問題和 Thm 3.9 補上的結論。

---

## 6. 溯源法（Kőnig）

[▶ 45:01](https://youtu.be/HvBmPpvBbdI?t=2701)、[▶ 53:50](https://youtu.be/HvBmPpvBbdI?t=3230)

【口頭】[▶ 45:32](https://youtu.be/HvBmPpvBbdI?t=2732) Kőnig（1849–1913）是匈牙利數學家。上一集「把 $(0,1)$ 中的數和自然數列一一對應」（$0.0\cdots01\,0\cdots01\cdots$）的妙招就是 Kőnig 想出來的；Cantor 原本證明 $(0,1)\times(0,1)\sim(0,1)$ 用的是連分數，Kőnig 的辦法更簡潔，令人拍掌。 [▶ 47:08](https://youtu.be/HvBmPpvBbdI?t=2828)

【口頭】[▶ 47:51](https://youtu.be/HvBmPpvBbdI?t=2871) 老師喜歡把人的生卒年標出來：大概加三十來年就是他的黃金時代——對自己要有所期許。

【口頭】[▶ 48:53](https://youtu.be/HvBmPpvBbdI?t=2933) 講義引「道心惟微」：Kőnig 的方法簡潔有力，但幽隱而不顯，不容易想到。**Bernstein 是外科醫生**，拿解剖刀一層一層剝；**Kőnig 是內科醫生**（或中醫），把把脈、下下藥就解決了。

**設定**：$f:A\to B^*\subset B$，$g:B\to A^*\subset A$，$f,g$ 為對射函數。 [▶ 54:49](https://youtu.be/HvBmPpvBbdI?t=3289)

**溯源**：一代一代向上追尋，看它的源頭在哪裡。 [▶ 55:19](https://youtu.be/HvBmPpvBbdI?t=3319)

- 取 $x\in A$。若 $x\in A^*$，它一定是從 $B$ 中某元素經 $g$ 映過來的，把它拉回去：$g^{-1}(x)\in B$；若 $g^{-1}(x)\in B^*$，再拉回去：$f^{-1}(g^{-1}(x))\in A$；如此一直追溯：
$$
x\to g^{-1}(x)\to f^{-1}\circ g^{-1}(x)\to g^{-1}\circ f^{-1}\circ g^{-1}(x)\to\cdots
$$

三種情形： [▶ 57:41](https://youtu.be/HvBmPpvBbdI?t=3461)

1. **(i)** 上溯到幾代後，在 $A$ 中停止（找到源頭，再也沒有人映過來）：稱 $x$ 的**源頭在 $A$ 中**。
2. **(ii)** 上溯到幾代後，在 $B$ 中停止：稱 $x$ 的**源頭在 $B$ 中**。 [▶ 59:24](https://youtu.be/HvBmPpvBbdI?t=3564)
3. **(iii)** 可以無窮上溯，找不到源頭——「雞生蛋、蛋生雞，搞不清楚」。例：$x\in A$，$y\in B$，$f(x)=y$，$g(y)=x$，映來映去，誰生誰搞不清楚。稱為**源頭不明者**。 [▶ 1:00:54](https://youtu.be/HvBmPpvBbdI?t=3654)

對每個 $x\in A$，三種情形必有一種且只有一種發生（講義：請想一想！）。令 [▶ 1:02:25](https://youtu.be/HvBmPpvBbdI?t=3745)

$$
\begin{aligned}
A_A&=\{x\in A\mid x\text{ 的源頭在 }A\text{ 中}\}\\
A_B&=\{x\in A\mid x\text{ 的源頭在 }B\text{ 中}\}\\
A_\infty&=\{x\in A\mid x\text{ 的源頭不明}\}
\end{aligned}
$$

則 $A=A_A\cup A_B\cup A_\infty$，三者互不相交。同理 $B=B_A\cup B_B\cup B_\infty$（$y\in B$ 依源頭分類），互不相交。 [▶ 1:04:25](https://youtu.be/HvBmPpvBbdI?t=3865)

分類以後，函數就很簡單了。定義 [▶ 1:06:21](https://youtu.be/HvBmPpvBbdI?t=3981)

$$
h(x)=\begin{cases}
f(x), & x\in A_A\\
g^{-1}(x), & x\in A_B\\
f(x)\ (\text{或 }g^{-1}(x)\text{ 皆可}), & x\in A_\infty
\end{cases}
$$

在 $h$ 的映射下 $A_A\to B_A$，$A_B\to B_B$，$A_\infty\to B_\infty$，都是對射，所以 $h:A\to B$ 為對射。 $\square$

【口頭】[▶ 1:08:07](https://youtu.be/HvBmPpvBbdI?t=4087) 源頭在 $A$ 的，**讓它去找兒子**（往下映 $f$）；源頭在 $B$ 的，**讓它去找爸爸**（往上溯 $g^{-1}$）；源頭不明的，用 $f$ 或 $g^{-1}$ 都可以。

> 以下**不是逐字稿內容**，是補兩個細節：
> - $x\in A_B$ 時 $g^{-1}(x)$ 有定義：源頭在 $B$ 表示 $x$ 至少能往上溯一代，即 $x\in A^*$。
> - $f(A_A)=B_A$：$y\in B_A$ 的源頭在 $A$，所以 $y\in B^*$，$f^{-1}(y)$ 存在且源頭也在 $A$；反之 $x\in A_A$ 時 $f(x)$ 的祖先鏈就是 $x$ 的祖先鏈多一代，源頭仍在 $A$。其餘兩類同理。

---

## 7. 兩個證明本質上一樣

[▶ 1:11:25](https://youtu.be/HvBmPpvBbdI?t=4285)

【口頭】Kőnig 好像用「軟功」，直接統籌運用；Bernstein 是一層一層去處理。不過是 different mind，本質上是一樣的。

**用剝洋蔥法的語言改寫 Kőnig 的設定** [▶ 1:13:56](https://youtu.be/HvBmPpvBbdI?t=4436)：

1. 令 $A_1=A$，$B_1=B$，$B_2=f(A_1)$，$A_2=g(B_1)$，$B_3=f(A_2)$，$A_3=g(B_2)$，……，$B_{n+1}=f(A_n)$，$A_{n+1}=g(B_n)$。 [▶ 1:16:40](https://youtu.be/HvBmPpvBbdI?t=4600)
2. 則 $A_1\supset A_2\supset A_3\supset\cdots$，且 $A_1\sim B_2\sim A_3\sim B_4\sim\cdots$，$B_1\sim A_2\sim B_3\sim A_4\sim\cdots$。兩個函數映過去映過來，造成兩顆有核的洋蔥。 [▶ 1:20:47](https://youtu.be/HvBmPpvBbdI?t=4847)
3. 令 $\Delta_n=A_n-A_{n+1}$（$A$ 蔥的第 $n$ 層肉），$K_A=\bigcap A_n$（$A$ 蔥的核）；$\Sigma_n=B_n-B_{n+1}$（$B$ 蔥的第 $n$ 層肉），$K_B=\bigcap B_n$。
4. 則
$$
\Delta_1\sim\Sigma_2\sim\Delta_3\sim\Sigma_4\sim\cdots,\qquad \Sigma_1\sim\Delta_2\sim\Sigma_3\sim\Delta_4\sim\cdots
$$

【講義補充】（逐字稿 [▶ 1:22:17](https://youtu.be/HvBmPpvBbdI?t=4937)–[▶ 1:28:59](https://youtu.be/HvBmPpvBbdI?t=5339) 幾乎聽不清，以下照講義 p. 10）

- Kőnig 溯源法中的 $A_A$ 事實上就是 $\Delta_1\cup\Delta_3\cup\Delta_5\cup\cdots$，$A_B$ 事實上就是 $\Delta_2\cup\Delta_4\cup\Delta_6\cup\cdots$，$A_\infty$ 事實上就是 $K_A$。
- 同理 $B_A=\Sigma_2\cup\Sigma_4\cup\cdots$，$B_B=\Sigma_1\cup\Sigma_3\cup\cdots$，$B_\infty=K_B$。
- 那個 $h$ 函數即：
$$
\left.\begin{aligned}
&\Delta_1\xrightarrow{f}\Sigma_2,\quad \Delta_3\xrightarrow{f}\Sigma_4,\quad \Delta_5\xrightarrow{f}\Sigma_6,\ \cdots\\
&\Delta_2\xrightarrow{g^{-1}}\Sigma_1,\quad \Delta_4\xrightarrow{g^{-1}}\Sigma_3,\quad \Delta_6\xrightarrow{g^{-1}}\Sigma_5,\ \cdots
\end{aligned}\right\}\ \text{肉對肉},\qquad K_A\xrightarrow{f}K_B\ \ \text{核對核}.
$$

> **講義筆誤**（150dpi 確認原文）：講義寫「$B_A$ 事實上就是 $\Sigma_1\cup\Sigma_3\cup\cdots$，$B_B$ 事實上就是 $\Sigma_2\cup\Sigma_4\cup\cdots$」，箭頭也寫成 $\Delta_4\xrightarrow{g^{-1}}\Sigma_2$。
> 以下**不是逐字稿內容**，是依定義推出的修正：$\Sigma_1=B-f(A)$，沒有人從 $A$ 映過來，溯源停在 $B$，所以 $\Sigma_1\subset B_B$；$f(\Delta_1)=f(A_1)-f(A_2)=B_2-B_3=\Sigma_2$，源頭在 $A$。故應為 $B_A=\Sigma_2\cup\Sigma_4\cup\cdots$、$B_B=\Sigma_1\cup\Sigma_3\cup\cdots$，以及 $\Delta_4\xrightarrow{g^{-1}}\Sigma_3$（上式已照修正寫）。

「Bernstein 是外科醫師，Kőnig 是內科醫生。」

---

## 8. 下集預告：九霄雲外更有天

[▶ 1:29:29](https://youtu.be/HvBmPpvBbdI?t=5369)

【口頭】天上面還有天：無窮大之外還有無窮大。Cantor 的集合論對當時的數學界造成很大的衝擊，連他自己寫信給 Dedekind 都覺得驚訝（講義 §3.5：*"Je le vois, mais je ne le crois pas!"* I see it, but I can't believe it!）。深受宗教洗禮的數學家認為他離經叛道——無窮大之外還有無窮大，跟聖經中「絕對無窮大」的觀念抵觸。 [▶ 1:31:20](https://youtu.be/HvBmPpvBbdI?t=5480)

【口頭】[▶ 1:31:50](https://youtu.be/HvBmPpvBbdI?t=5510) Cantor 受到相當的批判，某種程度上造成他的憂鬱；批判還來自他在柏林大學的老師。他任教於 Halle 大學，1870 年代末很想轉到當時的數學中心柏林；Weierstrass 支持他，但 Kronecker 厭惡與他為伍，極力反對，所以他去不成。（講義 §3.6「Cantor 的憂鬱」）

---

## 9. 一頁速查表

- **$\mathbb R\sim(0,1)$**：$\tan$ 搭配平移壓縮。
- **$\ell^2$**：$\sum x_n^2<\infty$；距離 $\left[\sum(x_n-y_n)^2\right]^{1/2}$，內積 $\sum x_ny_n$；Hilbert space。$\mathbb R\sim E_1\subset\ell^2\subset T\sim\mathbb R$。
- **Thm 3.8** $A\supset B\supset C$，$A\sim C$ ⇒ $A\sim B$。**剝洋蔥**：$A_1=A$，$A_2=B$，$A_{n+2}=f(A_n)$；$\Delta_n=A_n-A_{n+1}$，$K=\bigcap A_n$；$f:\Delta_n\to\Delta_{n+2}$。**關鍵一步**：$g=f$ 於奇數層、identity 於偶數層和核。
- **Thm 3.9（CDSB）** $A\sim B^*\subset B$，$B\sim A^*\subset A$ ⇒ $A\sim B$。**關鍵一步**：$B^*\sim A^{**}\subset A^*$，$A\sim A^{**}$，套 Thm 3.8。
- **Kőnig 溯源法**：$x\to g^{-1}(x)\to f^{-1}g^{-1}(x)\to\cdots$；源頭在 $A$ / 在 $B$ / 不明，三分 $A$ 和 $B$；$h=f$ 於 $A_A$（找兒子）、$g^{-1}$ 於 $A_B$（找爸爸）、$f$ 或 $g^{-1}$ 於 $A_\infty$。
- **兩法等價**：$A_A=\bigcup\Delta_{\text{奇}}$，$A_B=\bigcup\Delta_{\text{偶}}$，$A_\infty=K_A$。

---

## 10. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 無窮大之外還有無窮大 | 第 8 集 §3.5 冪集、Cantor 定理 $\#\mathcal P(S)>\#S$ |
| Axiom of Choice | 第 9 集「集合論的公理化」 |
| 用 CDSB 定基數（$\#C[0,1]=c$、$\#\mathcal P(\mathbb N)=c$） | 習題三第 16、17 題；第 8 集 $2^{\aleph_0}=c$ |
| $\ell^2$、距離、內積 | 第 19 集起 Metric Space |

---

## 附：本集一句話總結

> **兩個集合若能互相 1-1 映進對方，它們就一樣大（CDSB 定理）；Bernstein 一層一層剝洋蔥，Kőnig 替每個元素溯源，兩個證明本質上一樣。**

---

## ⚠️ 待確認清單

1. [▶ 1:22:17](https://youtu.be/HvBmPpvBbdI?t=4937)–[▶ 1:28:59](https://youtu.be/HvBmPpvBbdI?t=5339) 「兩個證明本質上一樣」的分析逐字稿幾乎聽不清，依講義 p. 10 重建。
2. 上課日期：逐字稿和講義都沒寫。

---

*筆記依據陳金次教授「高等微積分」單元 7 錄影逐字稿（whisper large-v3-turbo，1:33:35）與講義 `9_講義_集合論的公理化.pdf` 整理。*
