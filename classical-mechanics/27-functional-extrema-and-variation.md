---
course: 理論力學（一）（中興大學物理系，林立）
episode: 27
lecture: 9-2（泛函的求極值（變分））
date: —
video: https://youtu.be/ICU8ga984Iw
notes: 課本 `Thornton & Marion` Ch. 6 §§6.2–6.3 (pp. 208–211)
---

# 第 27 集 · 9-2：泛函的求極值（變分） [▶ 影片](https://youtu.be/ICU8ga984Iw)

← 上一集：[26](26-concept-of-functional.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[28](28-euler-equation-applications.md) →

> **課程**：理論力學（一）（Classical Mechanics I），國立中興大學物理系 — 第 27 集
> **講者**：林立教授
> **來源**：YouTube 錄影逐字稿（50:55，whisper large-v3-turbo）＋ 黑板影格核對 ＋ 課本 `Thornton & Marion`（5th ed.）§§6.2–6.3, pp. 208–211
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【Q&A】` 學生提問與講者回答
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「泛函」聽成「泛韓／範函／范涵／氾函／散函／泛談」、「$N$ 元函數」聽成「恩人函數／N人函數」、「$N \to +\infty$」聽成「N區比于重／N趨近於眾物層大／公居近於政府重大」、「極值（點）」聽成「其值／極止／極致／極直／疾之」、「泰勒展開式」聽成「態勒展開／態度展開」、「$\eta$」聽成「ε／data／ETA」、「$\alpha$」聽成「安法／阿法」、「一次可微／可導」聽成「一次格導／一次可倒／一切可導」、「變分」聽成「片分／辯分」、「分部積分」聽成「分布積分」、「邊界項」聽成「面積項」、「連鎖律」聽成「連鎖率」、「分析力學」聽成「分析歷史」、「$t = t_1$」聽成「7等於T1／7等於7E」、「$\delta^{(1)} F$」聽成「Tiflin／delta f」、「$0^+$」聽成「零正」、「Euler」聽成「Oiler」等。09:00–14:55、27:25–28:25、32:15–33:25、34:30–35:45、45:40–47:20 為擦寫黑板空檔，字幕出現「中文字幕志愿者 杨栋梁」「詞曲 李宗盛」等幻覺雜訊，略過。以下正文依黑板影格還原，不再逐處標註。

> 這一集處理變分法最核心的數學問題：**給定一個積分型泛函，輸入什麼樣的函數 $y\left(x\right)$ 才會讓泛函取極值？** 我們先複習 $N$ 元函數用參數化推導極值條件的手法，再把完全相同的步驟搬到 $N \to +\infty$ 的泛函上，引入「變分」與端點固定條件，最終一步一步推出 **Euler 方程**。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 問題敘述與複習多元函數求極值](#1-問題敘述與複習多元函數求極值)
  - [1.1 泛函求極值問題的敘述](#11-泛函求極值問題的敘述)
  - [1.2 複習多元函數極值條件的參數化推導](#12-複習多元函數極值條件的參數化推導)
- [2. 泛函的變分與端點固定條件](#2-泛函的變分與端點固定條件)
  - [2.1 以極值函數為中心展開與變分的定義](#21-以極值函數為中心展開與變分的定義)
  - [2.2 把函數參數化連結回多元函數](#22-把函數參數化連結回多元函數)
  - [2.3 為什麼只考慮端點不變的變分](#23-為什麼只考慮端點不變的變分)
- [3. 化約成單變數函數的極值問題](#3-化約成單變數函數的極值問題)
- [4. 推導 Euler 方程](#4-推導-euler-方程)
  - [4.1 微分拉進積分號與連鎖律](#41-微分拉進積分號與連鎖律)
  - [4.2 先微分再令參數為零](#42-先微分再令參數為零)
  - [4.3 分部積分與消去邊界項](#43-分部積分與消去邊界項)
  - [4.4 利用任意性得到 Euler 方程](#44-利用任意性得到-euler-方程)
  - [4.5 課末學生提問與細節核對](#45-課末學生提問與細節核對)
- [5. 一頁速查表](#5-一頁速查表)
- [6. 與後續集數的連結](#6-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本（Thornton & Marion 5th ed.） |
|---|---|---|
| 問題敘述與 $N$ 元函數求極值的參數化複習 | [▶ 00:00](https://youtu.be/ICU8ga984Iw?t=0) | 【口頭】 |
| 泛函的泰勒展開、變分定義與端點固定條件 | [▶ 14:55](https://youtu.be/ICU8ga984Iw?t=895) | §6.2, Fig. 6-1, Eq. (6.2) (p. 208) |
| 把泛函化約為單變數函數 $F\left(\alpha\right)$ | [▶ 28:25](https://youtu.be/ICU8ga984Iw?t=1705) | §6.2, Eqs. (6.3)–(6.4) (pp. 208–209) |
| 連鎖律、分部積分與推導 Euler 方程 | [▶ 35:39](https://youtu.be/ICU8ga984Iw?t=2139) | §6.3, Eqs. (6.11)–(6.18) (pp. 210–211) |
| 課末 Q&A（取 $\alpha=0$ 的順序與分部積分） | [▶ 48:21](https://youtu.be/ICU8ga984Iw?t=2901) | 【Q&A】 |

> 符號對照：課堂延續第 26 集，將積分型泛函寫作 $F\left[y\left(x\right)\right] \equiv \int_a^b dx\,f\left(y\left(x\right), y'\left(x\right)\right)$，並對單變數參數 $\alpha$ 寫全微分 $\left.\dfrac{dF\left(\alpha\right)}{d\alpha}\right|_{\alpha=0} = 0$；課本則將泛函記為 $J\left(\alpha\right) = \int_{x_1}^{x_2} f\left\{y\left(\alpha, x\right), y'\left(\alpha, x\right); x\right\}\,dx$，並將極值條件寫成 $\left.\dfrac{\partial J}{\partial \alpha}\right|_{\alpha=0} = 0$。

---

## 1. 問題敘述與複習多元函數求極值

### 1.1 泛函求極值問題的敘述

[▶ 00:00](https://youtu.be/ICU8ga984Iw?t=0)

在給定一個泛函（functional）$F\left[y\left(x\right)\right]$ 的情況下，**泛函求極值問題**問的是：

> 輸入的函數 $y\left(x\right)$ 要長成什麼樣子，泛函這個「黑盒子」吐出來的數值才會是一個**極值**（extremum，統稱極大值或極小值；至於如何區分極大與極小涉及二階變分，目前先不討論）？

[第 26 集](26-concept-of-functional.md)已經說明：**泛函就是 $N$ 元函數取 $N \to +\infty$ 的極限**。因此，想知道怎麼解泛函的極值問題，最直接的辦法就是先複習 $N$ 元函數求極值條件是怎麼推導出來的，然後「依樣畫葫蘆」。

---

### 1.2 複習多元函數極值條件的參數化推導

[▶ 01:01](https://youtu.be/ICU8ga984Iw?t=61) 【口頭】

設有一個 $N$ 元函數 $f\left(x_1, x_2, \dots, x_N\right)$。若點 $\left(x_1, x_2, \dots, x_N\right)$ 是 $f$ 的極值點，我們熟知的（必要）極值條件是所有一階偏導數同時為零：

$$
\frac{\partial f}{\partial x_1} = 0,\quad \frac{\partial f}{\partial x_2} = 0,\quad \dots,\quad \frac{\partial f}{\partial x_N} = 0
$$

這個條件是怎麼來的？老師特別用「泰勒展開＋參數化」重新推一遍，因為等一下對泛函會用**完全一模一樣**的手法：

**Step 1：在極值點鄰近做泰勒展開** [▶ 02:05](https://youtu.be/ICU8ga984Iw?t=125)

讓每個自變數偏離極值點一個微小變化量 $\delta x_1, \delta x_2, \dots, \delta x_N$（絕對值皆微小，也可以全為 $0$ 回到極值點本身）。以極值點 $\left(x_1, \dots, x_N\right)$ 為中心做多元泰勒展開（Taylor expansion）：

$$
f\left(x_1 + \delta x_1, \dots, x_N + \delta x_N\right)
= \underbrace{f\left(x_1, \dots, x_N\right)}_{f_0}
+ \underbrace{\sum_{i=1}^{N} \frac{\partial f}{\partial x_i}\,\delta x_i}_{\delta^{\left(1\right)} f}
+ \underbrace{\text{二階}}_{\delta^{\left(2\right)} f}
+ \text{高階}
$$

記號說明：
- $f_0$：第 $0$ 階（也是展開中心點的值）。
- $\delta^{\left(1\right)} f$：函數 $f$ 的第 $1$ 階微小變化量（一階變分）。
- $\delta^{\left(2\right)} f$：第 $2$ 階微小變化量，以此類推。

因為展開中心是極值點，在該點的一階變化率必為零，故：

$$
\delta^{\left(1\right)} f = \sum_{i=1}^{N} \frac{\partial f}{\partial x_i}\,\delta x_i = 0
$$

**Step 2：參數化微小變化量** [▶ 05:11](https://youtu.be/ICU8ga984Iw?t=311)

由於 $x_1, \dots, x_N$ 是彼此獨立的自變數，它們的微小偏離量 $\delta x_1, \dots, \delta x_N$ 也可以**相互獨立地任意取值**。我們刻意抽出一個共同的可調實數參數 $\alpha$，把它們參數化（parameterize）成：

$$
\begin{cases}
\delta x_1 = \alpha \cdot \eta_1 \\
\delta x_2 = \alpha \cdot \eta_2 \\
\vdots \\
\delta x_N = \alpha \cdot \eta_N
\end{cases}
\qquad \text{其中 } -\infty < \alpha < +\infty\ \text{（}\alpha\text{ 為可調參數），}\eta_1, \eta_2, \dots, \eta_N\text{ 任意}
$$

（註：在泰勒展開的鄰近脈絡中，$\alpha$ 足夠小使 $\delta x_i$ 微小；參數化時先寫 $-\infty < \alpha < +\infty$ 標示 $\alpha$ 可自由調節。）

**Step 3：利用任意性逐一抽出偏導數為零** [▶ 06:42](https://youtu.be/ICU8ga984Iw?t=402)

把 $\delta x_i = \alpha \eta_i$ 代入 $\delta^{\left(1\right)} f = 0$，把公因數 $\alpha$ 提出求和號：

$$
\delta^{\left(1\right)} f = \alpha \sum_{i=1}^{N} \frac{\partial f}{\partial x_i}\,\eta_i = \alpha \left(\frac{\partial f}{\partial x_1}\eta_1 + \frac{\partial f}{\partial x_2}\eta_2 + \dots + \frac{\partial f}{\partial x_N}\eta_N\right) = 0
$$

因為 $\alpha$ 可任意調節（不一定為 $0$），括號內必為 $0$：

$$
\frac{\partial f}{\partial x_1}\eta_1 + \frac{\partial f}{\partial x_2}\eta_2 + \dots + \frac{\partial f}{\partial x_N}\eta_N = 0
$$

又因 $\eta_1, \dots, \eta_N$ 相互獨立且任意：
- 令 $\eta_1 = 1$，其餘 $\eta_2 = \dots = \eta_N = 0$ $\implies \dfrac{\partial f}{\partial x_1} = 0$；
- 令 $\eta_2 = 1$，其餘全為 $0$ $\implies \dfrac{\partial f}{\partial x_2} = 0$；
- ……
- 令 $\eta_N = 1$，其餘全為 $0$ $\implies \dfrac{\partial f}{\partial x_N} = 0$。

這就完整回顧了 $N$ 元函數極值條件的來源。

---

## 2. 泛函的變分與端點固定條件

### 2.1 以極值函數為中心展開與變分的定義

[▶ 14:55](https://youtu.be/ICU8ga984Iw?t=895)

現在回到泛函 $F\left[y\left(x\right)\right]$。為了符號簡潔，不失一般性直接令 **$y\left(x\right)$ 本身就是那個使泛函 $F$ 取極值的極值函數**（extremum function）。

依樣畫葫蘆，在極值函數 $y\left(x\right)$ 的「鄰近」考慮一個稍微變動過的新函數 $y\left(x\right) + \delta y\left(x\right)$：

$$
y\left(x\right) \xrightarrow{\text{變分}} y\left(x\right) + \delta y\left(x\right)
$$

把泛函 $F\left[y\left(x\right) + \delta y\left(x\right)\right]$ 以極值函數 $y\left(x\right)$ 為中心做泰勒展開：

$$
F\left[y\left(x\right) + \delta y\left(x\right)\right] = \underbrace{F\left[y\left(x\right)\right]}_{F_0} + \delta^{\left(1\right)} F + \text{二階} + \text{高階}
$$

因為 $y\left(x\right)$ 是極值函數，一階變化量（一階變分，first variation）必須為零：

$$
\delta^{\left(1\right)} F = 0
$$

> **什麼叫「變分」（variation）？** [▶ 22:01](https://youtu.be/ICU8ga984Iw?t=1321)
> 在這門課中，**變分**指的就是把函數 $y\left(x\right)$ 稍微改變成另一個鄰近函數 $y\left(x\right) + \delta y\left(x\right)$ 的這個動作。

---

### 2.2 把函數參數化連結回多元函數

[▶ 17:46](https://youtu.be/ICU8ga984Iw?t=1066)

怎麼對函數的微小改變量 $\delta y\left(x\right)$ 做參數化？照搬第 1.2 節的寫法：

$$
\delta y\left(x\right) = \alpha\,\eta\left(x\right)
$$

其中：
- $-\infty < \alpha < +\infty$，$\alpha$ 是共同的可調參數；
- $\eta\left(x\right)$ 是**任意的一次可微函數**（continuously differentiable once，因為積分裡的被積函數會出現導數 $y'\left(x\right) + \alpha\eta'\left(x\right)$，需要 $\eta'\left(x\right)$ 存在）。

為什麼 $\delta y\left(x\right) = \alpha\eta\left(x\right)$ 跟前面 $\delta x_i = \alpha\eta_i$ 其實是同一件事？[▶ 18:19](https://youtu.be/ICU8ga984Iw?t=1099) 【口頭】

把第 1.2 節黑板上的變數符號 $x$ 全部改成 $y$（符號可以隨意換，解放思想）：

$$
\delta y_1 = \alpha \eta_1,\quad \delta y_2 = \alpha \eta_2,\quad \dots,\quad \delta y_N = \alpha \eta_N
$$

回想[第 26 集](26-concept-of-functional.md)的核心洞見：**把函數的自變數 $x$ 看成連續取值的「角標」**，即把 $\delta y\left(x\right) = \alpha\eta\left(x\right)$ 寫成角標形式 $\delta y_x = \alpha\eta_x$。角標 $x$ 從 $a$ 開始，依序取 $a,\, a + 0^+,\, a + 2\cdot 0^+,\, \dots,\, b - 0^+,\, b$，寫開來就是：

$$
\delta y_a = \alpha\eta_a,\quad \delta y_{a+0^+} = \alpha\eta_{a+0^+},\quad \dots,\quad \delta y_b = \alpha\eta_b
$$

這和無窮多元函數的參數化完全對上線！差別只在角標 $x$ 是連續的，所以原本各自獨立的數列 $\eta_1, \dots, \eta_N$ 變成了一個函數 $\eta\left(x\right)$，並需要「一次可微」的光滑條件。

---

### 2.3 為什麼只考慮端點不變的變分

[▶ 21:28](https://youtu.be/ICU8ga984Iw?t=1288)

我們學第六章變分法，是為了第七章的**分析力學**（analytical mechanics）準備數學工具。針對分析力學的需要，我們**只考慮在積分區間兩端點 $x = a$ 與 $x = b$ 處不做變化的變分**：

$$
\delta y\left(a\right) = \delta y\left(b\right) = 0 \quad \Longleftrightarrow \quad \eta\left(a\right) = \eta\left(b\right) = 0
$$

因此，往後我們討論的 $\eta\left(x\right)$ 是指「**滿足一次可微，且在兩端點 $\eta\left(a\right) = \eta\left(b\right) = 0$ 的前提下的任意函數**」。

**物理理由（後見之明）** [▶ 22:32](https://youtu.be/ICU8ga984Iw?t=1352) 【口頭】：
- 在第七章的分析力學（Hamilton 原理）中，積分 $\int_a^b dx$ 的物理意義是對時間的積分 $\int_{t_1}^{t_2} dt$，從初始時刻 $t_1$ 積到末尾時刻 $t_2$；函數 $y\left(x\right)$ 對應質點的位置軌道 $q\left(t\right)$。
- 一個二階力學問題需要兩個初始條件：原本是初始時刻 $t = t_1$ 的**初始位置**與**初始速度**；在分析力學中，這等價於給定 $t = t_1$ 的**初始位置**與 $t = t_2$ 的**末尾位置**。
- 既然初始位置與末尾位置已被題目條件固定下來，變分比較各種候選路徑時，兩端點的位置自然不能動，也就是 $\delta y\left(a\right) = \delta y\left(b\right) = 0$。

> **【Q&A】這樣是不是就變成邊界值問題？** [▶ 24:34](https://youtu.be/ICU8ga984Iw?t=1474)
> - **同學問**：原本給初始位置與初始速度，現在改固定初始位置與末尾位置，這樣是不是就變成邊界值問題（boundary value problem）？
> - **老師答**：同意，可以這樣講！只不過這裡的「邊界」是**數學意義上的邊界**，指的是時間區間 $\left[t_1, t_2\right]$ 的兩個端點（積分下限與上限），不是物理系平常一聽到「邊界」就馬上聯想到的空間邊界。

> **【課本補充】**（`Thornton & Marion` §6.2, Fig. 6-1, Eq. (6.2), p. 208）：
> 課本把鄰近的變分路徑記作 $y\left(\alpha, x\right) = y\left(0, x\right) + \alpha\eta\left(x\right)$，其中 $y\left(0, x\right) = y\left(x\right)$ 是極值路徑，$\eta\left(x\right)$ 具有連續一階導數且滿足端點條件 $\eta\left(x_1\right) = \eta\left(x_2\right) = 0$（Fig. 6-1 畫出所有變分路徑都在 $x_1$ 與 $x_2$ 兩點交會於同一端點）。課本也在 p. 208 腳註 † 說明：積分上下限不一定必須固定，若連端點 $x_1, x_2$ 也允許變動，就屬於更一般的變端點變分問題。

---

## 3. 化約成單變數函數的極值問題

[▶ 28:25](https://youtu.be/ICU8ga984Iw?t=1705)

把積分型泛函寫開（這堂課黑板上寫成 $F\left[y\left(x\right)\right] = \int_a^b dx\,f\left(y\left(x\right), y'\left(x\right)\right)$），並把變分後的函數 $y\left(x\right) + \alpha\eta\left(x\right)$ 及其導數 $y'\left(x\right) + \alpha\eta'\left(x\right)$ 代進去：

$$
\begin{aligned}
F\left[y\left(x\right) + \delta y\left(x\right)\right]
&= F\left[y\left(x\right) + \alpha\eta\left(x\right)\right] \\
&= \int_a^b dx\,f\left(y\left(x\right) + \alpha\eta\left(x\right),\, y'\left(x\right) + \alpha\eta'\left(x\right)\right) \\
&= F\left(\alpha\right)
\end{aligned}
$$

為什麼積分做完後，結果就只剩下一個單變數函數 $F\left(\alpha\right)$？[▶ 29:30](https://youtu.be/ICU8ga984Iw?t=1770)
- $x$ 是積分啞變數（dummy variable），積分從 $a$ 到 $b$ 做完就被積掉了，結果不會是 $x$ 的函數；
- 積分上下限 $a, b$ 固定；
- 一旦選定某個（合法的）$\eta\left(x\right)$，它也會隨 $x$ 一起被積分積掉；
- 因此，整個泛函吐出來的數字**只依賴單一可調參數 $\alpha$**，變成了普通的一元函數 $F\left(\alpha\right)$！

又因為先前已約定 $y\left(x\right)$ 是極值函數，而當 $\alpha = 0$ 時輸入的正是 $y\left(x\right) + 0\cdot\eta\left(x\right) = y\left(x\right)$，所以：

$$
F\left(\alpha = 0\right) = \text{極值}
$$

現在只要對這個普通的**一元函數** $F\left(\alpha\right)$ 以極值點 $\alpha = 0$ 為中心做一元泰勒展開 [▶ 33:11](https://youtu.be/ICU8ga984Iw?t=1991)：

$$
F\left(\alpha\right) = \underbrace{F\left(0\right)}_{F_0} + \underbrace{\left.\frac{dF\left(\alpha\right)}{d\alpha}\right|_{\alpha=0}\,\alpha}_{\delta^{\left(1\right)} F} + \underbrace{\text{二階}}_{\delta^{\left(2\right)} F} + \text{高階}
$$

因為 $\alpha = 0$ 是 $F\left(\alpha\right)$ 的極值點，一階導數在 $\alpha = 0$ 處必為零（亦即 $\delta^{\left(1\right)} F = 0$）：

$$
\left.\frac{dF\left(\alpha\right)}{d\alpha}\right|_{\alpha=0} = 0
$$

這一步非常巧妙：**透過參數化，無窮維的泛函求極值問題，立刻化約成了大一微積分的一元函數極值條件** $\left.\dfrac{dF}{d\alpha}\right|_{\alpha=0} = 0$！

> **【課本補充】**（`Thornton & Marion` §6.2, Eq. (6.4) & Example 6.1, pp. 209–210）：
> 1. 課本 Eq. (6.4) 將上述條件寫為 $\left.\dfrac{\partial J}{\partial \alpha}\right|_{\alpha=0} = 0$（並強調這是**必要條件**而非充分條件；滿足此式表示泛函有**駐值** stationary value，未必區分極大、極小或鞍點）。
> 2. **Example 6.1**（pp. 209–210，Eqs. (6.5)–(6.10)，Fig. 6-2）給了一個具體檢驗：取 $f = \left(dy/dx\right)^2$、區間 $\left[0, 2\pi\right]$、極值路徑 $y\left(x\right) = x$，加上正弦變分 $\alpha\eta\left(x\right) = \alpha\sin x$（顯然滿足 $\eta\left(0\right) = \eta\left(2\pi\right) = 0$），則 $y'\left(\alpha, x\right) = 1 + \alpha\cos x$，直接積分得：
>    $$J\left(\alpha\right) = \int_0^{2\pi} \left(1 + 2\alpha\cos x + \alpha^2\cos^2 x\right)dx = 2\pi + \alpha^2\pi$$
>    對任意非零 $\alpha$ 皆有 $J\left(\alpha\right) > J\left(0\right) = 2\pi$，且 $\left.\dfrac{\partial J}{\partial \alpha}\right|_{\alpha=0} = \left.2\alpha\pi\right|_{\alpha=0} = 0$。

---

## 4. 推導 Euler 方程

接下來把 $\left.\dfrac{dF\left(\alpha\right)}{d\alpha}\right|_{\alpha=0}$ 具體算出來，再令它等於 $0$。

### 4.1 微分拉進積分號與連鎖律

[▶ 35:39](https://youtu.be/ICU8ga984Iw?t=2139)

先把 $F\left(\alpha\right)$ 的積分式代進來：

$$
\left.\frac{dF\left(\alpha\right)}{d\alpha}\right|_{\alpha=0}
= \left.\frac{d}{d\alpha}\left(\int_a^b dx\,f\left(y\left(x\right) + \alpha\eta\left(x\right),\, y'\left(x\right) + \alpha\eta'\left(x\right)\right)\right)\right|_{\alpha=0}
$$

因為積分是對 $x$ 做、微分是對 $\alpha$ 做，兩者作用的對象不同（且積分上下限 $a, b$ 與 $\alpha$ 無關），可以把 $\dfrac{d}{d\alpha}$ 拉進積分號內：

$$
= \left.\int_a^b dx\,\frac{d}{d\alpha}\,f\left(y\left(x\right) + \alpha\eta\left(x\right),\, y'\left(x\right) + \alpha\eta'\left(x\right)\right)\right|_{\alpha=0}
$$

接著問：被積函數 $f$ 為什麼會跟 $\alpha$ 有關？它透過第一個槽位 $y\left(x\right) + \alpha\eta\left(x\right)$ 以及第二個槽位 $y'\left(x\right) + \alpha\eta'\left(x\right)$ 跟 $\alpha$ 有關。因此由多元微分的**連鎖律**（chain rule）[▶ 37:16](https://youtu.be/ICU8ga984Iw?t=2236)：

$$
= \left.\int_a^b dx\left\{\frac{\partial f}{\partial\left(y\left(x\right) + \alpha\eta\left(x\right)\right)}\cdot\frac{d}{d\alpha}\left(y\left(x\right) + \alpha\eta\left(x\right)\right) + \frac{\partial f}{\partial\left(y'\left(x\right) + \alpha\eta'\left(x\right)\right)}\cdot\frac{d}{d\alpha}\left(y'\left(x\right) + \alpha\eta'\left(x\right)\right)\right\}\right|_{\alpha=0}
$$

計算裡面的兩個對 $\alpha$ 微分 [▶ 38:33](https://youtu.be/ICU8ga984Iw?t=2313)：
- $\dfrac{d}{d\alpha}\left(y\left(x\right) + \alpha\eta\left(x\right)\right) = \eta\left(x\right)$
- $\dfrac{d}{d\alpha}\left(y'\left(x\right) + \alpha\eta'\left(x\right)\right) = \eta'\left(x\right) = \dfrac{d\eta\left(x\right)}{dx}$

代回去得到：

$$
= \left.\int_a^b dx\left\{\frac{\partial f}{\partial\left(y\left(x\right) + \alpha\eta\left(x\right)\right)}\,\eta\left(x\right) + \frac{\partial f}{\partial\left(y'\left(x\right) + \alpha\eta'\left(x\right)\right)}\,\frac{d\eta\left(x\right)}{dx}\right\}\right|_{\alpha=0}
$$

> **【課本補充】**（`Thornton & Marion` §6.3, Eqs. (6.11)–(6.14), p. 210）：
> 若被積函數還顯含 $x$，即 $f\left(y\left(\alpha, x\right), y'\left(\alpha, x\right); x\right)$，在對 $\alpha$ 微分時因為 $x$ 與 $\alpha$ 無關（$\dfrac{\partial x}{\partial \alpha} = 0$），連鎖律不會多出額外一項，因此以下所有步驟與最終的 Euler 方程形式**完全不變**。

---

### 4.2 先微分再令參數為零

[▶ 39:57](https://youtu.be/ICU8ga984Iw?t=2397)

到此為止，所有對 $\alpha$ 的微分都已經做完了，所以這一步**可以安全地取 $\alpha = 0$ 代入**！代入後 $y\left(x\right) + \alpha\eta\left(x\right) \to y\left(x\right)$、$y'\left(x\right) + \alpha\eta'\left(x\right) \to y'\left(x\right)$，式子簡化成：

$$
\left.\frac{dF\left(\alpha\right)}{d\alpha}\right|_{\alpha=0} = \int_a^b dx\left\{\frac{\partial f}{\partial y\left(x\right)}\,\eta\left(x\right) + \frac{\partial f}{\partial y'\left(x\right)}\,\frac{d\eta\left(x\right)}{dx}\right\}
$$

---

### 4.3 分部積分與消去邊界項

[▶ 41:13](https://youtu.be/ICU8ga984Iw?t=2473)

觀察被積函數裡的兩項：
- **第一項** $\dfrac{\partial f}{\partial y\left(x\right)}\,\eta\left(x\right)$ 已經直接乘上 $\eta\left(x\right)$，夠簡潔了，**擺著不動**；
- **第二項** $\dfrac{\partial f}{\partial y'\left(x\right)}\,\dfrac{d\eta\left(x\right)}{dx}$ 乘的是 $\eta\left(x\right)$ 的導數 $\dfrac{d\eta}{dx}$，我們想把導數從 $\eta$ 身上「移走」，以便提出共同因數 $\eta\left(x\right)$。工具正是**分部積分**（integration by parts，$\int_a^b u\,dv = \left.uv\right|_a^b - \int_a^b v\,du$）：

取 $u = \dfrac{\partial f}{\partial y'\left(x\right)}$、$dv = \dfrac{d\eta\left(x\right)}{dx}\,dx = d\eta\left(x\right)$，則：

$$
\int_a^b dx\,\frac{\partial f}{\partial y'\left(x\right)}\,\frac{d\eta\left(x\right)}{dx}
= \left.\frac{\partial f}{\partial y'\left(x\right)}\,\eta\left(x\right)\right|_a^b
- \int_a^b dx\,\frac{d}{dx}\left(\frac{\partial f}{\partial y'\left(x\right)}\right)\eta\left(x\right)
$$

代回原式：

$$
\left.\frac{dF\left(\alpha\right)}{d\alpha}\right|_{\alpha=0}
= \int_a^b dx\,\frac{\partial f}{\partial y\left(x\right)}\,\eta\left(x\right)
+ \underbrace{\left.\frac{\partial f}{\partial y'\left(x\right)}\,\eta\left(x\right)\right|_a^b}_{=\,0}
- \int_a^b dx\,\frac{d}{dx}\left(\frac{\partial f}{\partial y'\left(x\right)}\right)\eta\left(x\right)
$$

其中中間那項**邊界項**（`⚠️ 逐字稿缺字`：whisper 聽成「面積項」）為：

$$
\left.\frac{\partial f}{\partial y'\left(x\right)}\,\eta\left(x\right)\right|_a^b
= \left.\frac{\partial f}{\partial y'\left(x\right)}\right|_{x=b}\eta\left(b\right) - \left.\frac{\partial f}{\partial y'\left(x\right)}\right|_{x=a}\eta\left(a\right) = 0
$$

因為前面有言在先，針對分析力學我們只考慮端點固定的變分 $\eta\left(a\right) = \eta\left(b\right) = 0$（且 $\dfrac{\partial f}{\partial y'}$ 在兩端點不發散），所以邊界項直接歸零！

把剩下的兩個積分合併，並提出共同的 $\eta\left(x\right)$ [▶ 43:17](https://youtu.be/ICU8ga984Iw?t=2597)：

$$
\left.\frac{dF\left(\alpha\right)}{d\alpha}\right|_{\alpha=0}
= \int_a^b dx\left\{\frac{\partial f}{\partial y\left(x\right)} - \frac{d}{dx}\left(\frac{\partial f}{\partial y'\left(x\right)}\right)\right\}\eta\left(x\right)
$$

---

### 4.4 利用任意性得到 Euler 方程

[▶ 43:48](https://youtu.be/ICU8ga984Iw?t=2628)

因為 $y\left(x\right)$ 是極值函數，必須滿足 $\left.\dfrac{dF\left(\alpha\right)}{d\alpha}\right|_{\alpha=0} = 0$，即：

$$
\int_a^b dx\left\{\frac{\partial f}{\partial y\left(x\right)} - \frac{d}{dx}\left(\frac{\partial f}{\partial y'\left(x\right)}\right)\right\}\eta\left(x\right) = 0
$$

現在回憶 $\eta\left(x\right)$ 的性質：除了要求一次可微以及兩端點 $\eta\left(a\right) = \eta\left(b\right) = 0$ 之外，$\eta\left(x\right)$ 在區間內部是**完全任意的**。一個固定函數乘上任意測試函數 $\eta\left(x\right)$ 後從 $a$ 積到 $b$ 恆為零，唯一的可能就是大括號裡面的東西在區間內處處為零！

因此，使積分型泛函 $F \equiv \int_a^b dx\,f\left(y\left(x\right), y'\left(x\right)\right)$ 取極值的函數 $y\left(x\right)$，必須滿足如下的微分方程（黑板上將 $y'\left(x\right)$ 寫開成 $\dfrac{dy\left(x\right)}{dx}$）[▶ 47:10](https://youtu.be/ICU8ga984Iw?t=2830)：

$$
\boxed{\frac{\partial f}{\partial y\left(x\right)} - \frac{d}{dx}\left(\frac{\partial f}{\partial\left(\dfrac{dy\left(x\right)}{dx}\right)}\right) = 0,\qquad \forall\, a \le x \le b}
$$

簡記為：

$$
\frac{\partial f}{\partial y} - \frac{d}{dx}\left(\frac{\partial f}{\partial y'}\right) = 0
$$

老師稱此為 **Euler 公式**（課本稱 **Euler's equation**，中譯**歐拉方程**）。

> **【課本補充】**（`Thornton & Marion` §6.3, Eq. (6.18) & 腳註 *, p. 211）：
> 1. Euler 方程最早由 **Leonhard Euler 在 1744 年**推導出來；當應用到力學系統時（以時間 $t$ 代 $x$、廣義座標 $q$ 代 $y$、Lagrangian $L$ 代 $f$），就稱為 **Euler–Lagrange 方程**（Euler–Lagrange equation）。
> 2. **為什麼積分對任意 $\eta\left(x\right)$ 為零就能推出括號處處為零？**（以下**不是逐字稿內容**，是依數學分析「變分法基本引理（Fundamental Lemma of the Calculus of Variations）」推論的）：記 $g\left(x\right) \equiv \dfrac{\partial f}{\partial y} - \dfrac{d}{dx}\left(\dfrac{\partial f}{\partial y'}\right)$ 並假設 $g\left(x\right)$ 在 $\left[a, b\right]$ 上連續。用反證法：若存在某點 $x_0 \in \left(a, b\right)$ 使 $g\left(x_0\right) > 0$（小於 $0$ 同理），由連續性必存在小區間 $\left[x_0 - \varepsilon, x_0 + \varepsilon\right] \subset \left(a, b\right)$ 上恆有 $g\left(x\right) > 0$。此時可構造一個一次可微（甚至無窮次可微）的「局部隆起」函數 $\eta\left(x\right)$，在此小區間內嚴格大於 $0$、在區間外全為 $0$（自然滿足 $\eta\left(a\right) = \eta\left(b\right) = 0$）。代入積分得 $\int_a^b g\left(x\right)\eta\left(x\right)\,dx = \int_{x_0-\varepsilon}^{x_0+\varepsilon} g\left(x\right)\eta\left(x\right)\,dx > 0$，與積分為 $0$ 矛盾！故對所有 $x \in \left(a, b\right)$ 必有 $g\left(x\right) = 0$，再由連續性延拓至端點 $a \le x \le b$。
> 3. **與第 1.2 節的對應**：在 $N$ 元函數裡，我們取「只在第 $k$ 個分量為 $1$、其餘為 $0$」的 $\eta$ 來抽出 $\partial f/\partial x_k = 0$；在泛函裡，上述「只在 $x_0$ 附近隆起的 $\eta\left(x\right)$」就是它的連續版本！

---

### 4.5 課末學生提問與細節核對

[▶ 48:21](https://youtu.be/ICU8ga984Iw?t=2901) 【Q&A】

推導完 Euler 方程後，老師停下來讓同學針對較長的推導過程發問，澄清了三個容易混淆的細節：

1. **取 $\alpha = 0$ 與對 $\alpha$ 微分的先後順序** [▶ 48:59](https://youtu.be/ICU8ga984Iw?t=2939)：
   - 必須**先把對 $\alpha$ 的微分全部做完**，才可以把 $\alpha = 0$ 代進去；若先令 $\alpha = 0$ 再微分就全部變成常數 $0$ 了，順序絕不能弄錯。
   - 一旦對 $\alpha$ 微分做完，再取 $\alpha = 0$，就只是把 $y\left(x\right) + \alpha\eta\left(x\right)$ 還原成 $y\left(x\right)$、$y'\left(x\right) + \alpha\eta'\left(x\right)$ 還原成 $y'\left(x\right)$。
2. **分部積分與第一項為什麼不動** [▶ 49:30](https://youtu.be/ICU8ga984Iw?t=2970)：
   - 第一項 $\int_a^b dx\,\dfrac{\partial f}{\partial y\left(x\right)}\,\eta\left(x\right)$ 已經是最簡形式（直接是某函數乘上 $\eta\left(x\right)$），不需要動；
   - 只對第二項 $\int_a^b dx\,\dfrac{\partial f}{\partial y'\left(x\right)}\,\dfrac{d\eta\left(x\right)}{dx}$ 做分部積分，得到邊界項 $\left.\dfrac{\partial f}{\partial y'\left(x\right)}\,\eta\left(x\right)\right|_a^b$ **減去** $\int_a^b dx\,\dfrac{d}{dx}\left(\dfrac{\partial f}{\partial y'\left(x\right)}\right)\eta\left(x\right)$（注意前面是**減號**）。
3. **邊界項為什麼等於零** [▶ 50:15](https://youtu.be/ICU8ga984Iw?t=3015)：
   - 因為前面已限定變分在兩端點不動，即 $\eta\left(a\right) = 0$ 且 $\eta\left(b\right) = 0$，代入上限減下限就是 $0 - 0 = 0$。

---

## 5. 一頁速查表

### 多元函數 vs. 泛函求極值的平行對照

| 步驟 | $N$ 元函數 $f\left(x_1, \dots, x_N\right)$ | 積分型泛函 $F\left[y\left(x\right)\right] = \int_a^b dx\,f\left(y, y'; x\right)$ |
|---|---|---|
| 極值對象 | 極值點 $\left(x_1, \dots, x_N\right)$ | 極值函數 $y\left(x\right)$ |
| 鄰近擾動（變分） | $x_i \to x_i + \delta x_i$ | $y\left(x\right) \to y\left(x\right) + \delta y\left(x\right)$ |
| 參數化 | $\delta x_i = \alpha\,\eta_i$（$\eta_i$ 獨立任意） | $\delta y\left(x\right) = \alpha\,\eta\left(x\right)$（$\eta$ 一次可微、任意，且 $\eta\left(a\right)=\eta\left(b\right)=0$） |
| 泰勒展開一階條件 | $\delta^{\left(1\right)} f = \alpha\sum_{i=1}^N \dfrac{\partial f}{\partial x_i}\eta_i = 0$ | $\delta^{\left(1\right)} F = \left.\dfrac{dF\left(\alpha\right)}{d\alpha}\right\rvert_{\alpha=0}\,\alpha = 0$ |
| 關鍵化簡步驟 | 令單一 $\eta_k = 1$、其餘為 $0$ | 微分拉進積分 $\to$ 連鎖律 $\to$ 取 $\alpha=0$ $\to$ **分部積分**（端點項消去）$\to$ 提出 $\eta\left(x\right)$ |
| 極值必要條件 | $\dfrac{\partial f}{\partial x_i} = 0\ \left(i = 1, \dots, N\right)$ | **Euler 方程**：$\dfrac{\partial f}{\partial y} - \dfrac{d}{dx}\left(\dfrac{\partial f}{\partial y'}\right) = 0\ \left(\forall\,a \le x \le b\right)$ |

### 推導 Euler 方程的關鍵五步

1. **參數化**：$y\left(x\right) \to y\left(x\right) + \alpha\eta\left(x\right)$，要求 $\eta \in C^1$ 且 $\eta\left(a\right) = \eta\left(b\right) = 0$，把泛函化成單變數函數 $F\left(\alpha\right)$。
2. **一階極值條件**：$\left.\dfrac{dF\left(\alpha\right)}{d\alpha}\right|_{\alpha=0} = 0$（必要條件）。
3. **微分進積分＋連鎖律**：$\dfrac{d}{d\alpha}f = \dfrac{\partial f}{\partial\left(y+\alpha\eta\right)}\eta + \dfrac{\partial f}{\partial\left(y'+\alpha\eta'\right)}\dfrac{d\eta}{dx}$，**做完微分後**再令 $\alpha = 0$。
4. **分部積分**：把 $\dfrac{d}{dx}$ 從 $\eta$ 移到 $\dfrac{\partial f}{\partial y'}$ 上，邊界項 $\left.\dfrac{\partial f}{\partial y'}\eta\right|_a^b$ 因 $\eta\left(a\right)=\eta\left(b\right)=0$ 而消失，並出現**負號**。
5. **任意性（變分法基本引理）**：$\int_a^b dx\left\{\dfrac{\partial f}{\partial y} - \dfrac{d}{dx}\left(\dfrac{\partial f}{\partial y'}\right)\right\}\eta\left(x\right) = 0$ 對所有合法 $\eta\left(x\right)$ 成立 $\implies$ 括號在 $\left[a, b\right]$ 上處處為零。

---

## 6. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| Euler 方程 $\dfrac{\partial f}{\partial y} - \dfrac{d}{dx}\left(\dfrac{\partial f}{\partial y'}\right) = 0$ | 第 28 集（9-3）立即用來求解例題一（$F = \int_0^1 dx\left[\frac{1}{2}y'^2 - \frac{3}{2}y^2\right]$）與例題二（最小旋轉曲面面積），並推導 $f$ 不顯含 $x$ 時的 Euler 方程第二種形式 |
| 變分法應用於幾何與物理最速問題 | 第 29 集（10-1）求解最速降線（擺線）與曲面測地線 |
| 單一函數 $y\left(x\right)$ 的變分推導 | 第 30 集（10-2）推廣到多函數 $y_1\left(x\right), \dots, y_n\left(x\right)$ 的多元泛函求極值，得到一組聯立 Euler 方程 |
| 端點固定變分 $\delta y\left(a\right) = \delta y\left(b\right) = 0$ | 第 34 集起（Ch. 7 分析力學）的 Hamilton 最小作用量原理：$\delta S = \delta\int_{t_1}^{t_2} L\left(q, \dot{q}, t\right)\,dt = 0$（固定起點與終點時間的座標），直接產出 Euler–Lagrange 運動方程 |

---

## 附：本集一句話總結

> **把函數變分參數化為 $y\left(x\right) + \alpha\eta\left(x\right)$（固定端點 $\eta\left(a\right) = \eta\left(b\right) = 0$），透過 $\left.\dfrac{dF}{d\alpha}\right|_{\alpha=0} = 0$ 與分部積分，就把無窮維的泛函求極值問題化約為求解微分方程——Euler 方程 $\dfrac{\partial f}{\partial y} - \dfrac{d}{dx}\left(\dfrac{\partial f}{\partial y'}\right) = 0$。**

---

*筆記依據林立教授「理論力學（一）」9-2 錄影逐字稿（whisper large-v3-turbo，50:55）、黑板影格核對與課本 `Thornton & Marion`（5th ed.）§§6.2–6.3 整理。*
