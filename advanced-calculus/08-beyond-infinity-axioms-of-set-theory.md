---
course: 高等微積分（臺大數學系，101 學年度）
episode: 8
lecture: 單元 8
date: 待補
video: https://youtu.be/nRekXmkA13s
notes: 講義 `9_講義_集合論的公理化.pdf`（第三章）§3.5「九霄雲外更有天」p. 11、§3.8「集合論的公理化」pp. 18–20、§3.9「公理系統的不完備性」pp. 21–22
---

# 第 8 集 · 單元 8：九霄雲外更有天（函數集、ZFC 公理、Russell 悖論） [▶ 影片](https://youtu.be/nRekXmkA13s)

← 上一集：[07](07-cdsb-theorem.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[09](09-power-set-cantor-set-algebraic-numbers.md) →

> **課程**：高等微積分（Advanced Calculus），臺大數學系，NTU OCW 101 學年度 — 第 8 集
> **講者**：陳金次教授
> **來源**：YouTube 錄影逐字稿（1:39:45，whisper large-v3-turbo）＋ 講義 `9_講義_集合論的公理化.pdf` pp. 11、18–22
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【Q&A】` 學生提問與回答
> - `【講義補充】` 講義有、課堂沒講
> - `⚠️ 逐字稿缺字` 字幕聽錯；寫出原字幕和修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：「公理（Axiom）」聽成「公社／公里／Action／Axium」，「Zermelo」聽成「Zemelo／Remendo／Zemeno」，「Fraenkel」聽成「Franco」，「von Neumann」聽成「蒙濃門／蒙羅人們／蒙榮人們」，「Gödel」聽成「Göder／Guerrero」，「Continuum Hypothesis」聽成「continent hyposis／container hypothesis」，「宇集」聽成「語極／語跡／羽極」，「空集合」聽成「空極合／空氣核／空極渦」，「悖論（paradox）」聽成「佛論／博論」，「Halmos」聽成「Halmas／Hormos」，「Naive Set Theory」聽成「Naive Satiory」，「Zorn's lemma」聽成「Zoneslema」。以下一律用正確的字。

> **集數順序**：播放清單上本集排第 8，但內容接在第 9 集**之後**：第 9 集講 §3.5 後半–§3.7（函數集、冪集 Thm 3.10、基數表、Cantor set、代數數），本集開頭複習第 9 集的函數集證明，然後講 §3.8–§3.9。建議**先讀 [第 9 集](09-power-set-cantor-set-algebraic-numbers.md)，再讀本集**。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 複習：$[0,1]$ 上一切函數集比 $\mathbb R$ 大](#1-複習01-上一切函數集比-mathbb-r-大)
- [2. 從 Cantor 到 Gödel：一段歷史](#2-從-cantor-到-gödel一段歷史)
- [3. 無定義名詞](#3-無定義名詞)
- [4. ZFC 公理 A1–A5](#4-zfc-公理-a1a5)
- [5. 空集合與 Russell 悖論](#5-空集合與-russell-悖論)
- [6. A6–A8：無窮、選擇、替代](#6-a6a8無窮選擇替代)
- [7. A9：正則公理](#7-a9正則公理)
- [8. 公理系統的不完備性（開頭）](#8-公理系統的不完備性開頭)
- [9. 一頁速查表](#9-一頁速查表)
- [10. 與後續集數的連結](#10-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 講義 |
|---|---|---|
| 函數集比 $\mathbb R$ 大（複習） | [▶ 00:00](https://youtu.be/nRekXmkA13s?t=0) | §3.5 p. 11 |
| 歷史鳥瞰：CH、ZFC、Gödel、Cohen | [▶ 07:56](https://youtu.be/nRekXmkA13s?t=476) | §3.8–3.10 |
| 無定義名詞 | [▶ 14:30](https://youtu.be/nRekXmkA13s?t=870) | §3.8 p. 18 |
| A1–A5 | [▶ 20:08](https://youtu.be/nRekXmkA13s?t=1208) | pp. 18–19 |
| 空集合、Russell 悖論 | [▶ 27:55](https://youtu.be/nRekXmkA13s?t=1675) | pp. 19–20 |
| A6–A8 | [▶ 1:02:11](https://youtu.be/nRekXmkA13s?t=3731) | pp. 19–20 |
| A9 | [▶ 1:20:29](https://youtu.be/nRekXmkA13s?t=4829) | p. 20 |
| 公理系統的不完備性 | [▶ 1:25:58](https://youtu.be/nRekXmkA13s?t=5158) | §3.9 p. 21 |

---

## 1. 複習：$[0,1]$ 上一切函數集比 $\mathbb R$ 大

[▶ 00:00](https://youtu.be/nRekXmkA13s?t=0)

**例**（講義 §3.5）：一切定義於 $[0,1]$ 上的函數集，其基數大於 $\mathbb R$ 的基數。

【口頭】不少同學對這個證明「一頭霧水」，其實它就是**對角線原理**。先回想 Thm 3.2：設 $(0,1)=\{x_1,x_2,\dots\}$，第 $n$ 個數的第 $n$ 位 $\alpha_{nn}$ 被「破壞」成 $\beta_n\ne\alpha_{nn}$（$\beta_n$ 取 5 或 6），得到的 $y=0.\beta_1\beta_2\cdots$ 不在表裡。 [▶ 01:47](https://youtu.be/nRekXmkA13s?t=107)

**證明**：令 $S=\{f\mid f\text{ 為定義於 }[0,1]\text{ 上的函數}\}$。

1. 若 $S\sim\mathbb R\sim[0,1]$，設 $\phi:\alpha\mapsto f_\alpha$ 為 $[0,1]$ 到 $S$ 上的對射函數。 [▶ 04:27](https://youtu.be/nRekXmkA13s?t=267)
2. **在 $x$ 這一點破壞 $f_x$**：定義 [▶ 05:30](https://youtu.be/nRekXmkA13s?t=330)
$$
g(x)=f_x(x)+1,\qquad x\in[0,1].
$$
則 $g$ 是定義於 $[0,1]$ 上的函數，$g\in S$。
3. 所以存在 $\alpha\in[0,1]$ 使 $g=f_\alpha$。兩邊對 $\alpha$ 取值： [▶ 07:07](https://youtu.be/nRekXmkA13s?t=427)
$$
f_\alpha(\alpha)=g(\alpha)=f_\alpha(\alpha)+1,
$$
此為不可能。
4. 而一切常數函數的基數與 $\mathbb R$ 同，但常數函數只是 $S$ 的一個小子集，故 $S$ 的基數要比 $\mathbb R$ 的基數大。 $\square$

【口頭】[▶ 06:01](https://youtu.be/nRekXmkA13s?t=361) 觀念上和 diagonal process 一模一樣，只不過 $[0,1]$ 是實數，沒辦法排成一列寫下來。「學數學要有一點慧眼、一點透視力，精神上是一樣的。」

> 以下**不是逐字稿內容**：第 4 步「$S$ 的基數比 $\mathbb R$ 大」的完整意思是：$\mathbb R$ 可 1-1 映進 $S$（常數函數），但 $S$ 和 $\mathbb R$ 不對射（第 1–3 步）。

---

## 2. 從 Cantor 到 Gödel：一段歷史

[▶ 07:56](https://youtu.be/nRekXmkA13s?t=476)

【口頭】本章要結束了。這段歷史（講義 §3.6–§3.10 的內容，課堂濃縮講一遍）：

- 1860 年代建構實數之後，人們對實數的認知還很少。就像 Liouville 1844 年第一次發現超越數，震動數學界：竟有一個數不能用代數方程式表現出來。 [▶ 08:27](https://youtu.be/nRekXmkA13s?t=507)
- Cantor 用一對一對應的觀點：自然數可列、有理數可列，實數不可列，是另一層的無窮大。**可列和實數之間，有沒有另一種無窮大？** 這就是 **Continuum Hypothesis（連續統假設，CH）**。這個問題影響 Cantor 一生，老師認為他後來精神出狀況也和這個問題有關。Cantor 原想用 Cantor set 造出這樣的集合，結果發現 Cantor set 和實數一樣多，所以他後來主張沒有這種集合。 [▶ 09:32](https://youtu.be/nRekXmkA13s?t=572)
- 19 世紀末到 20 世紀初，集合論公理化系統建立。剛開始毛病百出，慢慢修補；von Neumann 後來加了最後一條，共 9 條公理，系統就完備了，不再出 paradox。這叫 **ZFC 系統**。 [▶ 10:02](https://youtu.be/nRekXmkA13s?t=602)
- 接著人們問：這套公理系統是不是完備，不需再加新公理就能解決所有數學問題？1931 年前約 50 年，很多數學家努力這件事。1931 年 25 歲的 **Gödel** 證明：任何算術公理系統，都存在一個敘述，在系統內不能被證明，也不能被否定。 [▶ 11:08](https://youtu.be/nRekXmkA13s?t=668)
- **CH 在 ZFC 中能不能證明？** 1940 年 Gödel 證明 CH 和 ZFC 相容（consistent，沒有矛盾）；1963 年 29 歲的 **Paul Cohen** 證明 CH 和 ZFC 獨立（independent）。真相大白：CH 在 ZFC 中不能被證明也不能被否定，就像歐氏幾何的平行公理——接受它是歐氏幾何，否定它是非歐幾何。 [▶ 12:09](https://youtu.be/nRekXmkA13s?t=729)
- 【口頭】有沒有「非 CH 數學」？老師請教邏輯專家：非 CH 的數學會做出一些和經驗相悖的怪定理，所以少人問津。我們以後碰到的數學，都是接受 CH 的。 [▶ 12:42](https://youtu.be/nRekXmkA13s?t=762)

**參考書** [▶ 13:12](https://youtu.be/nRekXmkA13s?t=792)：以下依 P. Halmos《Naive Set Theory》。【口頭】一本很薄的小書，不是很 formal，像在跟你聊天，但對 ZFC 的了解這樣已經夠了。「短短薄薄一本書，把 set theory 的精神講出來，這要有功力。」

---

## 3. 無定義名詞

[▶ 14:30](https://youtu.be/nRekXmkA13s?t=870)

集合論濫觴於 1870 年代。前面「證明」了許多定理，論證直覺隨手採擷，毫不懷疑：給定集合 $A_n$，$\bigcup A_n$ 真的是集合嗎？$f$ 為定義在 $[0,1]$ 上的函數，為什麼可以這樣令？（講義 §3.8）

**無定義名詞**（大家公認，不能問）：**集合**（set）、**元素**（element）、**屬於**（belong）。

【口頭】就像歐氏幾何中不能問什麼是點、什麼是直線。「選這門課的同學構成一個集合」是一個概念，你不能問我 set 是什麼；你是數學系的學生，你屬於數學系，你不能問「屬於」是什麼意思。 [▶ 15:00](https://youtu.be/nRekXmkA13s?t=900)

- **1908**：Zermelo 發表了一篇很重要的論文，提出 7 個公理，其中他把空集合的存在列為第二公理。 [▶ 16:44](https://youtu.be/nRekXmkA13s?t=1004)
- **1922**：Fraenkel 對 Zermelo 公理系統提出修補，使能處理更廣的問題，就是今天的 **ZF 公理化系統**。 [▶ 19:08](https://youtu.be/nRekXmkA13s?t=1148)

---

## 4. ZFC 公理 A1–A5

[▶ 20:08](https://youtu.be/nRekXmkA13s?t=1208)

（公理原文照講義引 Halmos；中文說明照課堂。）

**A1. Axiom of Extension**：Two sets are equal if and only if they have the same elements.
【口頭】說穿了沒什麼，就是定義兩個集合什麼時候相等。 [▶ 20:38](https://youtu.be/nRekXmkA13s?t=1238)

**A2. Axiom of Specification**：To every set $A$ and to every condition $S(x)$ there corresponds a set $B$ whose elements are exactly those elements $x$ of $A$ for which $S(x)$ holds.
【口頭】**特殊化**：在給定的集合裡，用一個條件挑出子集合。例：選高微的同學中，電機系的。 [▶ 22:02](https://youtu.be/nRekXmkA13s?t=1322)

**A3. Axiom of Pairing**：For any two sets there exists a set that they both belong to.
【口頭】給定兩個集合 $A,B$，可以把它們「掛起來」，有一個新集合以這兩個集合為元素。 [▶ 56:46](https://youtu.be/nRekXmkA13s?t=3406)

**A4. Axiom of Unions**：For every collection of sets there exists a set that contains all the elements that belong to at least one set of the given collection.
【口頭】給定一堆集合 $A_\lambda$，$\lambda\in\Lambda$（index），可以把它們 union 起來。很直觀，不能問為什麼。 [▶ 52:08](https://youtu.be/nRekXmkA13s?t=3128)

**A5. Axiom of Powers**：For each set there exists a collection of sets that contains among its elements all the subsets of the given set.
【口頭】就是 **power set（冪集）** 的存在。例：$A=\{1,2\}$，$\mathcal P(A)=\{\varnothing,\{1\},\{2\},\{1,2\}\}$；$A=\{1,2,3\}$，$\mathcal P(A)$ 有 $\varnothing$、$\{1\},\{2\},\{3\}$、$\{1,2\},\{1,3\},\{2,3\}$、$\{1,2,3\}$ 共 8 個元素。 [▶ 57:21](https://youtu.be/nRekXmkA13s?t=3441)

> ⚠️ 逐字稿缺字：A3–A5 的講解中段多是雜訊（「請不吝點贊」「詞曲 李宗盛」），公理原文以講義為準。

---

## 5. 空集合與 Russell 悖論

### 5.1 A2 要特別琢磨：任意敘述都可以

[▶ 23:32](https://youtu.be/nRekXmkA13s?t=1412)

依 A2，**不管 $S(x)$ 是如何敘述**，我們承認集合 $B=\{x\in A\mid S(x)\}$ 是存在的。

- **例 1** [▶ 24:04](https://youtu.be/nRekXmkA13s?t=1444)：$A$ 表全國同胞（持中華民國護照者），$S(x)$：$x$ 為女性。$B=\{x\in A\mid x\text{ 是女性}\}$ 這個集合是存在的。
- **例 2** [▶ 25:41](https://youtu.be/nRekXmkA13s?t=1541)：$A$ 表現今活在地球上的所有人類，$S(x)$：$x$ 是從石縫中蹦出來的。這大概是孫悟空，可是孫悟空不是人，是吳承恩編出來的小說人物。生物學家會說根據經驗沒有這種人，這個集合是空的；但**數學家持保留態度**：你文明到的地方知道沒有，文明不到的地方呢？它可能是空的，但是否真空不得而知——雖然不得而知，但承認這個集合存在。 [▶ 26:43](https://youtu.be/nRekXmkA13s?t=1603)

### 5.2 空集合由 A2 導出

[▶ 27:55](https://youtu.be/nRekXmkA13s?t=1675)

Zermelo 把空集合當作一條公理，但事實上它可以由 A2 得到。

- **例 3**：$A$ 如上例，$S(x)$：$x$ 不是 $x$。依 A2，$B=\{x\in A\mid x\text{ 不是 }x\}$ 存在。

【口頭】[▶ 29:37](https://youtu.be/nRekXmkA13s?t=1777) 白居易〈花非花〉：「花非花，霧非霧，夜半來，天明去。來如春夢不多時，去似朝雲無覓處。」（老師驚訝同學們都沒聽過這首「在我們那個時代人人會唱」的歌。）它像花又不是花，像霧又不是霧——這是文學意境的塑造，短短幾句讓人無限惆悵，不同的人用不同的人生經驗去解讀。**數學不是詩**：數學不能說花不是花，$x$ 就是 $x$；「明明是張三，又否定他是張三」，這種陳述如醉漢囈語、自相矛盾，世間沒有這樣的人。 [▶ 32:06](https://youtu.be/nRekXmkA13s?t=1926)

因此 $B$ 中空無一人：**空集合的存在可由 A2 得到**，不必另立公理。 [▶ 34:15](https://youtu.be/nRekXmkA13s?t=2055)

### 5.3 宇集不存在（Russell paradox）

[▶ 35:45](https://youtu.be/nRekXmkA13s?t=2145)

**例**：宇集（universal set）不存在。所謂宇集，是指包含一切集合的集合。這是有名的 **Russell paradox**。

【口頭】[▶ 36:25](https://youtu.be/nRekXmkA13s?t=2185) 兩人比賽吹牛，看誰胃口大。甲：「我能吞山吞海、日月星辰、宇宙萬物，我無所不吞。」大家看乙怎麼吹。乙不慌不忙走到甲身旁：「我胃口不大，可是我可以吞下你。」宇集的不存在差不多是這個意思。又如號稱天下第一的理髮師，可以剃盡天下人的頭，但剃不了自己的頭。 [▶ 37:37](https://youtu.be/nRekXmkA13s?t=2257)

**證明**：設 $U$ 為宇集。 [▶ 38:43](https://youtu.be/nRekXmkA13s?t=2323)

1. 令 $S=\{A\in U\mid A\notin A\}$。根據 A2，$S$ 是存在的。$U$ 為宇集，因此 $S\in U$。
2. 有兩種可能情況：
   - (i) $S\notin S$。但依 $S$ 的定義（自己不屬於自己的集合都被 $S$ 收進來），則 $S\in S$，矛盾。 [▶ 39:52](https://youtu.be/nRekXmkA13s?t=2392)
   - (ii) $S\in S$。但依 $S$ 的定義，則 $S\notin S$，矛盾。 [▶ 40:26](https://youtu.be/nRekXmkA13s?t=2426)
3. 因此，$U$ 不存在！ $\square$

【Q&A】[▶ 40:59](https://youtu.be/nRekXmkA13s?t=2459) 學生問：「$S$ 是空集合吧？集合 $A$ 一定屬於自己？」（例如「1 屬於 1」對不對？）老師：$\{1\}$ 括起來，表示有一個集合以 1 為元素，這是對的；但「$A\in A$」是什麼意思？**「屬於」是無定義名詞**，沒有人能回答這是什麼意思。依 A2，敘述可以千奇百怪，但你要承認那個集合存在。 [▶ 43:10](https://youtu.be/nRekXmkA13s?t=2590)

【口頭】[▶ 43:40](https://youtu.be/nRekXmkA13s?t=2620) 例如「全國同胞中愛台灣的人」——愛不愛誰曉得？這不是你來判斷，要問上帝。就像你親愛的愛不愛你，要蓋棺才論定；現在走進結婚禮堂的年輕人據統計三對有一對離婚。所以不要批判人家愛不愛台灣，那你就變上帝了。

**結論** [▶ 46:50](https://youtu.be/nRekXmkA13s?t=2810)：如果我們接受 A2，就得放棄宇集這個概念。

【口頭】那能不能約束 A2，不讓 $S(x)$ 隨便亂講？誰來斷定哪句話可以講、哪句不可以？「大概是極權國家才這樣。」數學不是極權的：任意敘述，我們都同意滿足它的集合存在。所以接受 A2，就必須放棄宇集。 [▶ 47:24](https://youtu.be/nRekXmkA13s?t=2844)

【Q&A】[▶ 48:29](https://youtu.be/nRekXmkA13s?t=2909) 有同學說：「這個論證如果 $U$ 不是宇集也成立？」老師：不對。$S$ 依 A2 是一個集合，但它是不是你給定那個集合的元素，不知道；**因為 $U$ 是宇集、無所不包，才能說 $S\in U$**——宇集的條件在這裡用到。這不只初學者困擾，當時也困擾很多數學家。

【講義補充】你問得好，不過「$\in$」既然是不可問的（無定義名詞），那麼也沒有人能回答你「$A\notin A$」是什麼意思。naive set theory 會導致「$x\in x\iff x\notin x$」這種讓人眼花撩亂、不知所適從的悖論。

---

## 6. A6–A8：無窮、選擇、替代

**A6. Axiom of Infinity**：There exists a set containing 0 and containing the successor of each of its elements.
【口頭】這是**自然數的存在**。這裡的自然數含 0：有一個集合含 0，還有它的 successor（就是 1），1 的 successor 是 2……。 [▶ 1:02:11](https://youtu.be/nRekXmkA13s?t=3731)

**A7. Axiom of Choice**：The Cartesian product of a nonempty family of nonempty sets is nonempty.

另一種敘述 [▶ 1:04:04](https://youtu.be/nRekXmkA13s?t=3844)：設 $\{S_\lambda\}_{\lambda\in\Lambda}$ 為一組集合族（family of sets），$S_\lambda\ne\varnothing$。則存在函數 $f$ 把 $S_\lambda$ 映入 $S_\lambda$，$\forall\lambda\in\Lambda$；即對每一個 $\lambda\in\Lambda$，存在 $y_\lambda\in S_\lambda$ 使 $f(S_\lambda)=y_\lambda$。

- 在數學上，Axiom of Choice、Well-ordering theorem 和 Zorn's lemma 是等價的，這裡不介紹。 [▶ 1:06:26](https://youtu.be/nRekXmkA13s?t=3986)
- 【口頭】**摸彩**：你可以伸手進箱子摸一張牌，那個「伸手取牌」就是 Axiom of Choice；你可以摸，但不能保證摸到第一特獎。 [▶ 1:07:02](https://youtu.be/nRekXmkA13s?t=4022)
- **Russell 的比喻**：*"The axiom of choice is necessary to select a set from an infinite number of socks, but not an infinite number of shoes."* 無窮多的襪子中，第一次隨便選一隻、第二次又選一隻，兩隻襪子就構成一雙（襪子不分左右）；但無窮多的鞋子中，你可能兩次都選到左腳，無法構成一雙。 [▶ 1:07:36](https://youtu.be/nRekXmkA13s?t=4056)
- 【口頭】[▶ 1:12:12](https://youtu.be/nRekXmkA13s?t=4332) 「存在 $y_\lambda$」——到底是哪一個你不知道。集合是箱子，函數是你那隻手；伸進去拿了一張牌，是什麼你不知道。這是 Axiom of Choice 的精神所在。

【講義補充】對有窮集合族 $S_1,\dots,S_n$，$\prod S_i\ne\varnothing$ 可由 A1–A5 導出（參閱 Halmos pp. 22–24），所以 Axiom of Choice 之所以有其必要，是針對無窮集合族（infinite family of sets）。

**A8. Axiom of Substitution**：If $S(a,b)$ is a sentence such that for each $a$ in a set $A$ the set $\{b\mid S(a,b)\}$ can be formed, then there exists a function $F$ with domain $A$ such that $F(a)=\{b\mid S(a,b)\}$ for each $a$ in $A$.

**例** [▶ 1:15:52](https://youtu.be/nRekXmkA13s?t=4552)：$A$ 表台大學生集，$S(a,b)$：$b$ 和 $a$ 是同一個家庭成員（爸爸、媽媽、兄弟姊妹、爺爺奶奶……）。則存在函數 $F$ 把 $a$ 映至 $S(a,b)$，即把你映到你的家庭；$B=\{S(a,b)\mid a\in A\}$ 表一切台大學生的家庭集，是由 $A$ 衍生出來的新集合。

**對比** [▶ 1:18:22](https://youtu.be/nRekXmkA13s?t=4702)：

- A2（Specification）是在給定的集合裡**特殊化**，找出相應的子集合。
- A8（Substitution）是在給定的集合裡引介（老師說「擴充」不太好，應該說**延伸**），從舊集合衍生出新集合。

---

## 7. A9：正則公理

[▶ 1:20:29](https://youtu.be/nRekXmkA13s?t=4829)

上面的 ZF 系統會產生 Russell 這種悖論，所以 von Neumann 加上第九條：

**A9. Axiom of Regularity**（Axiom of foundation）：Every nonempty set $A$ contains a member $B$ which is disjoint from $A$.

**為什麼能避開 $x\in x$** [▶ 1:23:16](https://youtu.be/nRekXmkA13s?t=4996)：

1. 令 $A=\{x\}$。根據 A9，$A$ 含一個元素和 $A$ disjoint；$A$ 中無別物，只有 $x$，所以 $x$ 和 $\{x\}$ disjoint。
2. 如果 $x\in x$，又 $x\in\{x\}$，則 $x$ 和 $\{x\}$ 就不 disjoint 了。
3. 因此在這個公理下，$x\in x$ 這樣的事情不會發生。 [▶ 1:24:52](https://youtu.be/nRekXmkA13s?t=5092)

【口頭】剛才同學問「$x\in x$ 是什麼意思」的疑慮，A9 出來後就排除了。

【講義補充】在此公理下可以更清楚地宣告宇集不存在：如果存在 $U$ 為宇集，因它無所不包，$U\in U$，這和 A9 相悖。$\square$

以上 A1–A9 就是今天所稱的 **ZFC 公理系統**（Z：Zermelo，F：Fraenkel，C：Axiom of Choice）。 [▶ 1:25:25](https://youtu.be/nRekXmkA13s?t=5125)

> ⚠️ 待確認：老師說 von Neumann 加 A9 是「1925 年」（[▶ 48:29](https://youtu.be/nRekXmkA13s?t=2909)），講義寫 1924 年。

【講義補充】有一個笑話（講義 p. 20）：吹牛比賽的甲乙（同 §5.3）；能剃盡天下人的頭卻剃不了自己的頭的理髮師——宇集的不存在與此有異曲同工之妙。

---

## 8. 公理系統的不完備性（開頭）

[▶ 1:25:58](https://youtu.be/nRekXmkA13s?t=5158)

集合論的公理化既成，人們自然要問：**這套公理完備嗎？**

**完備**：一個合乎常理的數學敘述，這套公理都能判斷其對錯。例：「$1+1=3$」（你不要說「$1+1$ = 太陽」，那不是數學語言）；「$xy>0$ 則 $x>0$ 且 $y>0$」；「$a,b$ 為超越數則 $a^b$ 亦為超越數」。 [▶ 1:28:19](https://youtu.be/nRekXmkA13s?t=5299)

- 約 1928 年，Hilbert 在義大利 Bologna 演講，講題是 *Completeness and Consistence of Mathematical System*。【口頭】Hilbert 補完了歐氏幾何的公理化，花了很多時間做這方面工作。 [▶ 1:28:49](https://youtu.be/nRekXmkA13s?t=5329)
- 他向全世界的數學家下帖：*"We must know. We will know."*（Hilbert 的墓誌銘：*Wir müssen wissen. Wir werden wissen.*） [▶ 1:30:39](https://youtu.be/nRekXmkA13s?t=5439)
- 在座有一位來自維也納的大學生，約 22 歲，深受這個問題吸引，一頭栽進這個領域。三年後，1931 年，他在 Königsberg 的數學會議上提出一篇石破天驚的論文。這個人叫 **Kurt Gödel**。 [▶ 1:31:27](https://youtu.be/nRekXmkA13s?t=5487)

**Gödel 不完備定理**（講義引 Wikipedia） [▶ 1:33:59](https://youtu.be/nRekXmkA13s?t=5639)：

> For any computable axiomatic system that is powerful enough to describe the arithmetic of the natural numbers (e.g. the Peano axioms or the Zermelo–Fraenkel set theory with axiom of Choice) such that:
> 1. If the system is consistent, it cannot be complete.
> 2. The consistency of the axioms cannot be proven within the system.

【口頭】[▶ 1:37:59](https://youtu.be/nRekXmkA13s?t=5879) 結束舊時代、開創新時代。答案是：公理系統如果豐富到足以處理自然數的加減乘除，它本身就不完備——系統內一定存在一個敘述，不能證明它真、也不能證明它假；而且系統沒有辦法斷定自己是不是 consistent。下節課繼續。

> ⚠️ 逐字稿缺字：[▶ 1:32:43](https://youtu.be/nRekXmkA13s?t=5563)–[▶ 1:37:29](https://youtu.be/nRekXmkA13s?t=5849) 寫黑板（Wikipedia 引文）期間逐字稿是雜訊，引文以講義為準。

---

## 9. 一頁速查表

- **$\#\{f:[0,1]\to\mathbb R\}>\#\mathbb R$**：設 $\alpha\mapsto f_\alpha$ 對射。**關鍵一步**：$g(x)=f_x(x)+1$，若 $g=f_\alpha$ 則 $f_\alpha(\alpha)=f_\alpha(\alpha)+1$。
- **CH**：$\aleph_0$ 和 $c$ 之間沒有別的基數。Gödel 1940 相容、Cohen 1963 獨立。
- **無定義名詞**：集合、元素、屬於。
- **ZFC**：A1 外延、A2 特殊化（分離）、A3 配對、A4 聯集、A5 冪集、A6 無窮、A7 選擇、A8 替代、A9 正則。
- **空集合**：A2 取 $S(x)$：「$x$ 不是 $x$」。
- **Russell**：$S=\{A\in U\mid A\notin A\}$，$S\in S\iff S\notin S$ ⇒ 宇集不存在。
- **A9 排除 $x\in x$**：$\{x\}$ 須含與它 disjoint 的元素，只能是 $x$，所以 $x\notin x$。
- **Gödel（1931）**：夠強的算術公理系統若 consistent 則不完備，且無法在系統內證明自身 consistency。

---

## 10. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 公理系統的不完備性（§3.9 後半、§3.10 感言） | [第 10 集](10-epsilon-delta-language.md) 開頭 |
| Axiom of Choice | 第 10 集起序列式極限與連續的等價（選取 $x_n$） |
| 冪集、$\#\mathcal P(S)>\#S$ | 第 9 集 Thm 3.10；習題三第 16 題 $\#\mathcal P(\mathbb N)=c$ |
| 有界集合的上確界（ZF 下的實數） | 第 10 集起 ε–δ 語言 |

---

## 附：本集一句話總結

> **函數集用「在 $x$ 點破壞 $f_x$」的對角線法證明比實數大；為了讓「集合」站得住，數學家立了 ZFC 九條公理——A2 讓空集合存在、讓宇集不存在（Russell 悖論），A9 排除 $x\in x$；而 Gödel 證明這樣的系統永遠不完備。**

---

## ⚠️ 待確認清單

1. [▶ 48:29](https://youtu.be/nRekXmkA13s?t=2909) von Neumann 加 A9 的年份：課堂 1925、講義 1924。
2. [▶ 52:08](https://youtu.be/nRekXmkA13s?t=3128)–[▶ 1:01:41](https://youtu.be/nRekXmkA13s?t=3701) A3–A5 講解段落多為雜訊，只聽得出大意。
3. [▶ 1:32:43](https://youtu.be/nRekXmkA13s?t=5563)–[▶ 1:37:29](https://youtu.be/nRekXmkA13s?t=5849) Gödel 定理引文段落是雜訊，以講義為準。
4. 上課日期：逐字稿和講義都沒寫。

---

*筆記依據陳金次教授「高等微積分」單元 8 錄影逐字稿（whisper large-v3-turbo，1:39:45）與講義 `9_講義_集合論的公理化.pdf` 整理。*
