---
course: 電磁學（一）（中興大學物理系）
episode: 12
lecture: 電磁學（一）4-3 數學工具（偏微分公式續和 Delta 函數）
date: 2020-09-29（YouTube 上傳日）
video: https://youtu.be/vYk2Q1YB6zc
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §1.2.6 product rule (ii)（p. 21）、§1.3.3–1.3.5（pp. 29–36）、§1.5.2（pp. 46–49）（PDF pp. 40, 48–55, 65–68）
---

# 第 12 集 · 電磁學（一）4-3：恆等式 (8)、兩個「與路徑／曲面無關」定理與一維 Dirac Delta 函數 [▶ 影片](https://youtu.be/vYk2Q1YB6zc)

← 上一集：[011（向量微分恆等式）](011-vector-calculus-product-rules.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[013（Delta 函數的性質）](013-dirac-delta-properties.md) →

> **課程**：電磁學（一）（Electromagnetism I），國立中興大學物理學系 — 第 12 集
> **講者**：中興大學物理系教授（姓名待確認，見第 001 集待確認清單）
> **來源**：YouTube 錄影逐字稿（50:59，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §1.2.6、§1.3.3–1.3.5、§1.5.2
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【Q&A】` 學生主動提問與回答
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：「恆等式」→ 橫等式／紅等／橫整式、「投機取巧」→ 投機取校、「推導」→ 推倒、「算符」→ 算幅／串幅／算乎、「腳標」→ 角標／腳標、「擦掉」→ 插掉、「習題」→ 喜題／席題／細題／其題、「直角座標系」→ 指導作標系／只叫做標示、「球座標系」→ 求作標系、「偏微」→ 偏維／片尾、「散度」→ 散步、「線積分」→ 限積分、「旋度」→ 懸渡／旋渡、「梯度定理」→ T度定理／缺度定理、「全微分」→ 完全違分、「物理數學」→ 物書／物數、「上限減下限」→ 上線減下線、「位能函數」→ 是能函数、「始點末點」→ 初十點末尾點、「Dirac」→ D-Rock／D rock／DRAC、「實數」→ 時數／十數線、「ε」→ y／Y、「正無窮大」→ 正乎无限大／正无重大、「積分範圍」→ 积分散为、「可微分」→ 可為分、「電磁學」→ 電子學、「斜率」→ 邪律、「一次微分」→ 意思為分／依次為分、「第 i 個」→ DI個／di、「分母」→ 分路、「找麻煩」→ 找我麻烦。`05:44–07:44`、`12:00–14:00`、`17:44–18:14`、`19:40–21:40`、`27:26–30:17`、`37:30–38:12`、`39:17–44:08` 為板書空檔的 whisper 靜音幻覺字幕（「中文字幕志愿者」「谢谢观看」「以上で終わります」等），正文略過。

> 這一集先用第 011 集的「$\nabla_A + \nabla_B$ 分拆」捷徑證出最後一條恆等式 **(8)** $\nabla\left(\vec{A}\cdot\vec{B}\right)$，並回答學生問題：(9) 裡的 $\vec{A}\left(\nabla\cdot\vec{B}\right)$ 和 $\left(\vec{A}\cdot\nabla\right)\vec{B}$ **不一樣**，不能消掉。接著講兩件事：梯度場的線積分**與路徑無關**、旋度場的面積分**與曲面無關**；課堂用梯度定理、旋度定理證，再各留一題「換個定理證」的習題。最後開始 **Dirac Delta 函數**：用寬 $\varepsilon$、高 $1/\varepsilon$ 的方塊取極限來定義，強調極限的正確意義，列出五個性質（下一集證明）。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 恆等式 (8) 的捷徑推導](#1-恆等式-8-的捷徑推導)
  - [1.1 推導](#11-推導)
  - [1.2 另一種等價寫法（習題）](#12-另一種等價寫法習題)
- [2. 學生提問：(9) 裡兩項為什麼不能消掉](#2-學生提問9-裡兩項為什麼不能消掉)
- [3. 第一件事：梯度場的線積分與路徑無關](#3-第一件事梯度場的線積分與路徑無關)
- [4. 第二件事：旋度場的面積分與曲面無關](#4-第二件事旋度場的面積分與曲面無關)
- [5. Dirac Delta 函數](#5-dirac-delta-函數)
  - [5.1 為什麼要學、歷史](#51-為什麼要學歷史)
  - [5.2 一維 Delta 函數的定義](#52-一維-delta-函數的定義)
  - [5.3 極限的正確觀念](#53-極限的正確觀念)
  - [5.4 五個性質](#54-五個性質)
- [6. 一頁速查表](#6-一頁速查表)
- [7. 與後續集數的連結](#7-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本（Griffiths 4th Ed.） |
|---|---|---|
| 恆等式 (8) $\nabla\left(\vec{A}\cdot\vec{B}\right)$ 捷徑推導 | [▶ 00:00](https://youtu.be/vYk2Q1YB6zc?t=0) | §1.2.6 product rule (ii)（p. 21） |
| Q&A：(9) 裡兩項不能消 | [▶ 05:14](https://youtu.be/vYk2Q1YB6zc?t=314) | Problem 1.22 |
| 梯度場線積分與路徑無關 | [▶ 14:30](https://youtu.be/vYk2Q1YB6zc?t=870) | §1.3.3 Corollary 1–2（p. 30） |
| 旋度場面積分與曲面無關 | [▶ 21:40](https://youtu.be/vYk2Q1YB6zc?t=1300) | §1.3.5 Corollary 1（p. 35） |
| 一維 Dirac Delta 函數：定義與性質 | [▶ 30:47](https://youtu.be/vYk2Q1YB6zc?t=1847) | §1.5.2 Eq. (1.86)–(1.94)（pp. 46–48） |

---

## 1. 恆等式 (8) 的捷徑推導

[▶ 00:00](https://youtu.be/vYk2Q1YB6zc?t=0)

編號沿用第 010–011 集。(8) 是最後一條還沒證的：

$$
\nabla\left(\vec{A}\cdot\vec{B}\right) = \vec{A}\times\left(\nabla\times\vec{B}\right) + \vec{B}\times\left(\nabla\times\vec{A}\right) + \left(\vec{A}\cdot\nabla\right)\vec{B} + \left(\vec{B}\cdot\nabla\right)\vec{A}
$$

方法一樣是「投機取巧、但正確」的捷徑（第 011 集 §2.2）。

### 1.1 推導

**第一步：分拆**（[▶ 00:30](https://youtu.be/vYk2Q1YB6zc?t=30)）。依 $\nabla$ 的第二重身分（三個分量是線性偏微分算子），作用在乘積上要拆成兩項：

$$
\nabla\left(\vec{A}\cdot\vec{B}\right) = \nabla_A\left(\vec{A}\cdot\vec{B}\right) + \nabla_B\left(\vec{A}\cdot\vec{B}\right)
$$

**第二步：找一個普通向量的恆等式來比照**（[▶ 01:00](https://youtu.be/vYk2Q1YB6zc?t=60)）。要的是「某向量乘上一個內積」。對三個普通向量 $\vec{A}, \vec{B}, \vec{C}$，BAC-CAB 給

$$
\vec{A}\times\left(\vec{C}\times\vec{B}\right) = \vec{C}\left(\vec{A}\cdot\vec{B}\right) - \left(\vec{A}\cdot\vec{C}\right)\vec{B}
$$

把減去的那項移過去（「減去的那項會和它消掉」），就得到需要的形式：

$$
\vec{C}\left(\vec{A}\cdot\vec{B}\right) = \vec{A}\times\left(\vec{C}\times\vec{B}\right) + \left(\vec{A}\cdot\vec{C}\right)\vec{B}
$$

**第三步：$\nabla_B$ 那一項**（[▶ 01:32](https://youtu.be/vYk2Q1YB6zc?t=92)、[▶ 02:33](https://youtu.be/vYk2Q1YB6zc?t=153)）。規則：**不被微分的 $\vec{A}$ 擺在 $\nabla$ 左邊，被微分的 $\vec{B}$ 擺在右邊**。上式右邊每一項正好是 $\vec{A}$ 在 $\vec{C}$ 左邊、$\vec{B}$ 在右邊，直接把 $\vec{C}$ 換成 $\nabla_B$：

$$
\nabla_B\left(\vec{A}\cdot\vec{B}\right) = \vec{A}\times\left(\nabla_B\times\vec{B}\right) + \left(\vec{A}\cdot\nabla_B\right)\vec{B}
$$

**第四步：$\nabla_A$ 那一項**（[▶ 01:32](https://youtu.be/vYk2Q1YB6zc?t=92)）。現在要 $\vec{B}$ 在左、$\vec{A}$ 在右。老師先寫錯成 $\vec{A}$ 在左，馬上改：內積是數，$\vec{A}\cdot\vec{B} = \vec{B}\cdot\vec{A}$，所以把 $\vec{A}$、$\vec{B}$ 角色對調再套同一個恆等式（[▶ 02:02](https://youtu.be/vYk2Q1YB6zc?t=122)）：

$$
\vec{C}\left(\vec{B}\cdot\vec{A}\right) = \vec{B}\times\left(\vec{C}\times\vec{A}\right) + \left(\vec{B}\cdot\vec{C}\right)\vec{A}
\;\Longrightarrow\;
\nabla_A\left(\vec{A}\cdot\vec{B}\right) = \vec{B}\times\left(\nabla_A\times\vec{A}\right) + \left(\vec{B}\cdot\nabla_A\right)\vec{A}
$$

**第五步：相加、擦掉腳標**（[▶ 03:06](https://youtu.be/vYk2Q1YB6zc?t=186)）。腳標只是提醒自己；現在每一項中不被微分的向量都在 $\nabla$ 左邊，擦掉也不會有歧義，就得到 (8)。

【課本補充】這就是 Griffiths §1.2.6 的 product rule (ii)（p. 21）。課本 Problem 1.23 要求在直角座標中證明，並標「For masochists only」。

### 1.2 另一種等價寫法（習題）

[▶ 03:37](https://youtu.be/vYk2Q1YB6zc?t=217)

老師說：多想一下會發現 (8) 的右邊**還可以寫成另一個表達式**（[▶ 04:09](https://youtu.be/vYk2Q1YB6zc?t=249)）。同樣滿足「$\nabla_A$ 那項 $\vec{B}$ 在左、$\vec{A}$ 在右；$\nabla_B$ 那項 $\vec{A}$ 在左、$\vec{B}$ 在右」，擦掉腳標即可。黑板空間太小，老師只寫出結果。

- 課本和一般的書都只給 1.1 那個表達式，但另一個**也對**。
- 怎麼知道？在直角座標中規規矩矩算，驗證兩個表達式相等。**習題**（[▶ 04:39](https://youtu.be/vYk2Q1YB6zc?t=279)）。
- 【口頭】「連續假期的第三天，每天都有安排習題給大家做，生活就可以過得很充實。」

`⚠️ 待確認`：逐字稿沒有唸出這個另一個表達式。

> 以下**不是逐字稿內容**，是依第 011 集 (10) 的「點叉互換」思路推論的一種可能寫法。用另一個 BAC-CAB 形式 $\left(\vec{B}\times\vec{C}\right)\times\vec{A} = \vec{C}\left(\vec{B}\cdot\vec{A}\right) - \vec{B}\left(\vec{C}\cdot\vec{A}\right)$，順序也是 $\vec{B}$ 在左、$\vec{A}$ 在右：
> $$
> \nabla_A\left(\vec{A}\cdot\vec{B}\right) = \left(\vec{B}\times\nabla_A\right)\times\vec{A} + \vec{B}\left(\nabla_A\cdot\vec{A}\right)
> $$
> $\nabla_B$ 那項同理。合起來：
> $$
> \nabla\left(\vec{A}\cdot\vec{B}\right) \stackrel{?}{=} \left(\vec{B}\times\nabla\right)\times\vec{A} + \vec{B}\left(\nabla\cdot\vec{A}\right) + \left(\vec{A}\times\nabla\right)\times\vec{B} + \vec{A}\left(\nabla\cdot\vec{B}\right)
> $$
> 這個寫法和 1.1 在直角座標中確實相等（逐分量展開可驗證），但不保證就是老師黑板上的那一個。

---

## 2. 學生提問：(9) 裡兩項為什麼不能消掉

[▶ 05:14](https://youtu.be/vYk2Q1YB6zc?t=314)

到這裡 (7)(8)(9)(10) 都推導完了。

【Q&A】學生問：(9) 的右邊

$$
\nabla\times\left(\vec{A}\times\vec{B}\right) = \left(\vec{B}\cdot\nabla\right)\vec{A} - \vec{B}\left(\nabla\cdot\vec{A}\right) + \vec{A}\left(\nabla\cdot\vec{B}\right) - \left(\vec{A}\cdot\nabla\right)\vec{B}
$$

裡面 $+\vec{A}\left(\nabla\cdot\vec{B}\right)$ 和 $-\left(\vec{A}\cdot\nabla\right)\vec{B}$ 看起來一樣，一正一負，應該消掉吧？（$\vec{B}$、$\vec{A}$ 那兩項同理）

**答案：不一樣，不能消掉**（[▶ 08:14](https://youtu.be/vYk2Q1YB6zc?t=494)）。

先補一個提醒（老師說之前忘了講）：**$\left(\vec{A}\cdot\nabla\right)\vec{B}$ 這種表達式只能用在直角座標系**；在球座標、圓柱座標或其他座標系中，它完全沒有定義（見第 010 集 §4.3）。

**在直角座標中寫開來看**（[▶ 08:44](https://youtu.be/vYk2Q1YB6zc?t=524)）：

$$
\left(\vec{A}\cdot\nabla\right)\vec{B} = \left(A_x\frac{\partial}{\partial x} + A_y\frac{\partial}{\partial y} + A_z\frac{\partial}{\partial z}\right)\left(B_x\vec{e}_x + B_y\vec{e}_y + B_z\vec{e}_z\right)
$$

- 三個偏微分都**向右作用**（[▶ 09:16](https://youtu.be/vYk2Q1YB6zc?t=556)）。只看第一項：$\frac{\partial}{\partial x}$ 分別作用在 $B_x\vec{e}_x$、$B_y\vec{e}_y$、$B_z\vec{e}_z$ 上，三項。三個算符各三項，三三得九。
- 每一項又因乘積律拆成兩項（一項微分量、一項微單位向量），本來 18 項。但直角座標的重大特色是 $\partial\vec{e}_x/\partial x = \vec{0}$ 等，所以只剩 **9 項**（[▶ 09:50](https://youtu.be/vYk2Q1YB6zc?t=590)）。
- 寫開來，裡面有 $\dfrac{\partial B_y}{\partial x}$、$\dfrac{\partial B_z}{\partial x}$ 這種東西（[▶ 10:22](https://youtu.be/vYk2Q1YB6zc?t=622)）。

另一邊 $\vec{A}\left(\nabla\cdot\vec{B}\right)$ 就簡單了：$\nabla\cdot\vec{B} = \dfrac{\partial B_x}{\partial x} + \dfrac{\partial B_y}{\partial y} + \dfrac{\partial B_z}{\partial z}$ 是散度，再乘上 $\vec{A}$。裡面對 $x$ 的偏微**只有** $\dfrac{\partial B_x}{\partial x}$，**不會有** $\dfrac{\partial B_y}{\partial x}$、$\dfrac{\partial B_z}{\partial x}$（[▶ 10:54](https://youtu.be/vYk2Q1YB6zc?t=654)）。

**單憑這一點就知道兩項不一樣。** 差別的本質：

- $\vec{A}\left(\nabla\cdot\vec{B}\right)$：偏微分已經偏微完了，不會再作用到 $\vec{A}$ 身上。
- $\left(\vec{A}\cdot\nabla\right)\vec{B}$：$\vec{A}\cdot\nabla$ 是一個還沒作用的算符，要向右作用在 $\vec{B}$ 上（[▶ 11:28](https://youtu.be/vYk2Q1YB6zc?t=688)）。

> 以下**不是逐字稿內容**，是把老師的論證寫完整的 $x$ 分量：
> $$
> \left[\left(\vec{A}\cdot\nabla\right)\vec{B}\right]_x = A_x\frac{\partial B_x}{\partial x} + A_y\frac{\partial B_x}{\partial y} + A_z\frac{\partial B_x}{\partial z},\qquad
> \left[\vec{A}\left(\nabla\cdot\vec{B}\right)\right]_x = A_x\left(\frac{\partial B_x}{\partial x} + \frac{\partial B_y}{\partial y} + \frac{\partial B_z}{\partial z}\right)
> $$
> 只有 $A_x\,\partial B_x/\partial x$ 一項相同，其餘都不同。

十個恆等式中有八個已證完（1、2 證明從略）。

---

## 3. 第一件事：梯度場的線積分與路徑無關

[▶ 14:30](https://youtu.be/vYk2Q1YB6zc?t=870)

講完恆等式，再講兩件事。線積分的過程中 $t$ 固定不動。

**一般情況**（[▶ 15:06](https://youtu.be/vYk2Q1YB6zc?t=906)）：對任意向量場 $\vec{V}$，線積分 $\int_{\vec{a}}^{\vec{b}}\vec{V}\cdot d\vec{r}$ 的值一般**和路徑有關**。非保守力做的功就是這樣。

**特殊情況**：如果 $\vec{V} = \nabla f$ 剛好是某個純量場的梯度，

$$
\int_{\vec{a}}^{\vec{b}}\left(\nabla f\right)\cdot d\vec{r} = f\left(\vec{b}\right) - f\left(\vec{a}\right)
$$

只和始點、末點有關，**和路徑無關**。這就是保守力做功的特色，難怪保守力可以寫成位能函數的負梯度（[▶ 15:37](https://youtu.be/vYk2Q1YB6zc?t=937)）。

**證明**：超級簡單，就是上次講的**梯度定理**（第 009 集）（[▶ 16:07](https://youtu.be/vYk2Q1YB6zc?t=967)）。

- 梯度定理的證明不一定要在直角座標中做，在任何一般正交座標系中都可以。
- 重點：$\left(\nabla f\right)\cdot d\vec{r} = df$ 是一個**全微分**（物理數學課應該講過），所以積分等於上限減下限（[▶ 16:41](https://youtu.be/vYk2Q1YB6zc?t=1001)）。
- 梯度定理是微積分基本定理的簡單推廣，從單變數推到三變數（[▶ 17:11](https://youtu.be/vYk2Q1YB6zc?t=1031)）。

**習題：從旋度定理的觀點證明**（[▶ 18:44](https://youtu.be/vYk2Q1YB6zc?t=1124)）：當 $\vec{V} = \nabla f$ 時，線積分的值和路徑無關。提示：$\vec{V} = \nabla f$ 時 $\nabla\times\vec{V} = \vec{0}$，這是剛才證過的恆等式 (3)（[▶ 19:15](https://youtu.be/vYk2Q1YB6zc?t=1155)）。

> 以下**不是逐字稿內容**，是依老師提示推論的解法：取兩條從 $\vec{a}$ 到 $\vec{b}$ 的路徑 $L_1$、$L_2$。$L_1$ 走過去、$L_2$ 反著走回來，合成一條封閉曲線 $L$。取一個以 $L$ 為邊界的曲面 $S$，由旋度定理：
> $$
> \int_{L_1}\vec{V}\cdot d\vec{r} - \int_{L_2}\vec{V}\cdot d\vec{r} = \oint_{L}\vec{V}\cdot d\vec{r} = \int_{S}\underbrace{\left(\nabla\times\nabla f\right)}_{\vec{0}}\cdot d\vec{A} = 0
> $$
> 所以兩條路徑的線積分相等。（$f$ 要在 $S$ 上處處行為良好。）

【課本補充】Griffiths §1.3.3（p. 30）由梯度定理得出兩個推論：$\int_{\vec{a}}^{\vec{b}}\left(\nabla T\right)\cdot d\vec{l}$ 與路徑無關，以及 $\oint\left(\nabla T\right)\cdot d\vec{l} = 0$。

---

## 4. 第二件事：旋度場的面積分與曲面無關

[▶ 21:40](https://youtu.be/vYk2Q1YB6zc?t=1300)

考慮任意兩個**有相同邊界**的曲面 $S_1$、$S_2$：它們的邊界是同一條封閉曲線，$\partial S_1 = \partial S_2$（[▶ 22:19](https://youtu.be/vYk2Q1YB6zc?t=1339)）。

**一般情況**：對一般向量場 $\vec{V}$，在 $S_1$ 和 $S_2$ 上的面積分通常不相等，也就是面積分和曲面有關。

**特殊情況**：如果 $\vec{V} = \nabla\times\vec{W}$ 剛好是另一個向量場的旋度（[▶ 22:50](https://youtu.be/vYk2Q1YB6zc?t=1370)），一定有

$$
\int_{S_1}\left(\nabla\times\vec{W}\right)\cdot d\vec{A} = \int_{S_2}\left(\nabla\times\vec{W}\right)\cdot d\vec{A},\qquad \partial S_1 = \partial S_2
$$

**證明**（[▶ 24:00](https://youtu.be/vYk2Q1YB6zc?t=1440)）：從左邊開始，代入旋度定理，得 $\oint_{\partial S_1}\vec{W}\cdot d\vec{r}$；右邊同理得 $\oint_{\partial S_2}\vec{W}\cdot d\vec{r}$。但 $\partial S_1$ 和 $\partial S_2$ 是同一條封閉曲線，都是 $\vec{W}$ 在那條曲線上的線積分，所以當然相同（[▶ 24:32](https://youtu.be/vYk2Q1YB6zc?t=1472)）。

（隱含的前提：兩個曲面的 $d\vec{A}$ 方向要和同一個邊界方向用右手定則連繫。）

**習題：從散度定理的觀點證明**（[▶ 25:03](https://youtu.be/vYk2Q1YB6zc?t=1503)、[▶ 26:55](https://youtu.be/vYk2Q1YB6zc?t=1615)）：當 $\vec{V} = \nabla\times\vec{W}$、且曲面有相同邊界時，面積分和曲面無關。提示：$\vec{V} = \nabla\times\vec{W}$ 時，它的散度等於零，這是恆等式 (4)（[▶ 26:55](https://youtu.be/vYk2Q1YB6zc?t=1615)）。

> 以下**不是逐字稿內容**，是依老師提示推論的解法：$S_1$ 和 $S_2$ 邊界相同，合起來圍成一個封閉曲面 $\partial\Omega$，包住區域 $\Omega$。設兩者的 $d\vec{A}$ 都依右手定則對同一邊界方向取，那麼在 $\partial\Omega$ 上，其中一個（例如 $S_1$）的方向是向外，另一個（$S_2$）是向內。由散度定理：
> $$
> \int_{S_1}\vec{V}\cdot d\vec{A} - \int_{S_2}\vec{V}\cdot d\vec{A} = \oint_{\partial\Omega}\vec{V}\cdot d\vec{A} = \int_{\Omega}\underbrace{\nabla\cdot\left(\nabla\times\vec{W}\right)}_{0}\,d^3 r = 0
> $$
> 所以兩個面積分相等。

【口頭】[▶ 27:26](https://youtu.be/vYk2Q1YB6zc?t=1646)「我很確認，各位的中秋節會過得很充實，也很難忘，一生難忘的中秋節。」

【課本補充】Griffiths §1.3.5（p. 35）的 Corollary 1：$\int\left(\nabla\times\vec{v}\right)\cdot d\vec{a}$ 只和邊界線有關，和選哪個曲面無關；Corollary 2：對任何封閉曲面 $\oint\left(\nabla\times\vec{v}\right)\cdot d\vec{a} = 0$。

---

## 5. Dirac Delta 函數

[▶ 30:47](https://youtu.be/vYk2Q1YB6zc?t=1847)

### 5.1 為什麼要學、歷史

- 名字來自英國非常優秀的理論物理學家 **Dirac**，他引入了這個數學工具（[▶ 30:47](https://youtu.be/vYk2Q1YB6zc?t=1847)）。
- 【口頭】數學家一開始看到非常生氣，氣得暴跳如雷；但經過數學家研究，發現這東西在數學上是可以成立的，就接受了。理論物理學家搞出來的東西被數學界接受，「這種事情好像絕無僅有」（[▶ 31:17](https://youtu.be/vYk2Q1YB6zc?t=1877)）。
- **為什麼電磁學要用**（[▶ 31:49](https://youtu.be/vYk2Q1YB6zc?t=1909)）：至少要能描述**點電荷**的電荷密度空間分佈；還牽涉到高斯定律的問題。在電磁學裡迴避不了。物理數學課也會遇到，但電磁學先要用，被迫先講。
- 真正有用的是**三維** Delta 函數。先講一維，懂了一維就懂三維（[▶ 32:20](https://youtu.be/vYk2Q1YB6zc?t=1940)）。

### 5.2 一維 Delta 函數的定義

[▶ 32:20](https://youtu.be/vYk2Q1YB6zc?t=1940)

符號 $\delta\left(x - x_0\right)$，$x \in \left(-\infty, \infty\right)$。$x_0$ 是某個特定的**有限**實數，正負都可以；$x_0$ 不能是 $\pm\infty$，否則 Delta 函數沒有定義（[▶ 32:52](https://youtu.be/vYk2Q1YB6zc?t=1972)）。

> **定義**（[▶ 33:23](https://youtu.be/vYk2Q1YB6zc?t=2003)）
> $$
> \delta\left(x - x_0\right) \equiv \lim_{\varepsilon\to 0^+}\delta_\varepsilon\left(x - x_0\right),\qquad
> \delta_\varepsilon\left(x - x_0\right) =
> \begin{cases}
> \dfrac{1}{\varepsilon}, & x_0 < x < x_0 + \varepsilon\\[2mm]
> 0, & x < x_0 \text{ 或 } x > x_0 + \varepsilon
> \end{cases}
> $$
> $\delta_\varepsilon$ 是一個**不連續函數**，在 $x$ 軸上有兩個點函數值不連續（$x_0$ 與 $x_0 + \varepsilon$）（[▶ 33:54](https://youtu.be/vYk2Q1YB6zc?t=2034)）。

`⚠️ 待確認`：逐字稿沒唸出兩個不連續點 $x = x_0$、$x = x_0 + \varepsilon$ 上 $\delta_\varepsilon$ 的函數值怎麼定義。

【口頭】「定義要寫三條槓（$\equiv$）。我們不希望這三條槓出現在學生的臉上（指皺眉的抬頭紋）；但如果真的是這樣，我們也沒辦法，努力學習。」

**圖形與極限過程**（[▶ 34:26](https://youtu.be/vYk2Q1YB6zc?t=2066)）：

- $\varepsilon$ 從右邊趨近 0 的過程中，不等於零的區域寬度 $\varepsilon$ 越來越窄，高度 $1/\varepsilon$ 越來越高。
- 在極限下，寬度窄到只包含一個點，那一點的函數值趨近正無窮大（[▶ 34:56](https://youtu.be/vYk2Q1YB6zc?t=2096)）。
- 這個圖不好畫，一般在 $x_0$ 處畫一根**向上的箭頭**，意思是那一點的函數值發散到正無窮大（[▶ 35:27](https://youtu.be/vYk2Q1YB6zc?t=2127)）。
- **面積永遠是 1**：整個極限過程中，曲線下面積 $= \varepsilon\times\dfrac{1}{\varepsilon} = 1$ 不變（[▶ 35:58](https://youtu.be/vYk2Q1YB6zc?t=2158)）。所以 Delta 函數曲線下面積是 1。直接看 $\delta$ 看不出來，就看 $\delta_\varepsilon$，想像 $\varepsilon$ 越來越小（[▶ 36:29](https://youtu.be/vYk2Q1YB6zc?t=2189)）。

【課本補充】Griffiths §1.5.2（p. 46）的 Eq. (1.86)–(1.87)：$\delta\left(x\right) = 0$（$x \neq 0$）、$\delta\left(0\right) = \infty$，且 $\int_{-\infty}^{\infty}\delta\left(x\right)dx = 1$。課本也把 Delta 函數看成「面積為 1、越來越窄越來越高的矩形」序列的極限（Fig. 1.46）。老師的矩形放在 $\left[x_0, x_0 + \varepsilon\right]$ 這一側。

### 5.3 極限的正確觀念

[▶ 36:29](https://youtu.be/vYk2Q1YB6zc?t=2189)

- $\lim_{\varepsilon\to 0}$（沒有「正」字）：$\varepsilon$ 可以大於 0 也可以小於 0，可以從 0 的左邊或右邊逼近 0。
- Dirac Delta 函數用的是 $\lim_{\varepsilon\to 0^+}$：$\varepsilon$ 從右邊逼近 0（[▶ 36:59](https://youtu.be/vYk2Q1YB6zc?t=2219)）。

> **極限的正確意義**（[▶ 38:12](https://youtu.be/vYk2Q1YB6zc?t=2292)）
> - $\lim_{\varepsilon\to 0}$：$\varepsilon$ 可以**任意地靠近** 0，**而且 $\varepsilon \neq 0$**。
> - $\lim_{\varepsilon\to 0^+}$：$\varepsilon$ 可以從實數線上 0 的**右側**任意地靠近 0，**而且 $\varepsilon \neq 0$**（[▶ 38:45](https://youtu.be/vYk2Q1YB6zc?t=2325)）。

【口頭】你們學極限時很可能漏掉「而且不等於 0」這句話；漏掉的話觀念不完整，小心點。

### 5.4 五個性質

[▶ 44:08](https://youtu.be/vYk2Q1YB6zc?t=2648)

有了定義就有一些重要性質。今天先列出來，**下週再證明**（[▶ 50:22](https://youtu.be/vYk2Q1YB6zc?t=3022)）。

**性質 1：函數值**（[▶ 44:08](https://youtu.be/vYk2Q1YB6zc?t=2648)）

$$
\delta\left(x - x_0\right) = 0\quad\left(x \neq x_0\right);\qquad \delta\left(x - x_0\right)\to +\infty\quad\left(x = x_0\right)
$$

**性質 2：積分值**（[▶ 44:39](https://youtu.be/vYk2Q1YB6zc?t=2679)）——告訴你是「什麼樣的」正無窮大：

$$
\int_a^b \delta\left(x - x_0\right)dx =
\begin{cases}
1, & a < x_0 < b\\
0, & x_0 \notin \left[a, b\right]
\end{cases}
$$

就是曲線下面積。積分範圍不包含 $x_0$ 時，被積函數處處是 0，積分當然是 0（[▶ 45:13](https://youtu.be/vYk2Q1YB6zc?t=2713)）。

**性質 3：篩選（sifting）性質**（[▶ 45:13](https://youtu.be/vYk2Q1YB6zc?t=2713)）。設 $f\left(x\right)$ 在 $x = x_0$ 連續：

$$
\int_a^b f\left(x\right)\delta\left(x - x_0\right)dx =
\begin{cases}
f\left(x_0\right), & a < x_0 < b\\
0, & x_0 \notin \left[a, b\right]
\end{cases}
$$

- 物理應用中遇到的函數行為都比較良好，不只連續，還可微分，不必擔心（[▶ 45:45](https://youtu.be/vYk2Q1YB6zc?t=2745)）。
- **性質 2 是性質 3 的特例**：取 $f\left(x\right) = 1$ 就回到性質 2（[▶ 46:15](https://youtu.be/vYk2Q1YB6zc?t=2775)）。

**性質 4：尺度變換**（[▶ 46:45](https://youtu.be/vYk2Q1YB6zc?t=2805)）。$k$ 是不等於 0 的實數：

$$
\delta\left(k\left(x - x_0\right)\right) = \frac{1}{\left|k\right|}\,\delta\left(x - x_0\right)
$$

$k$ 可正可負，所以要取絕對值。

**性質 5：Delta 函數裡放一個函數**（[▶ 46:45](https://youtu.be/vYk2Q1YB6zc?t=2805)、[▶ 47:17](https://youtu.be/vYk2Q1YB6zc?t=2837)）。$f\left(x\right)$ 行為良好（否則等式不成立）：

$$
\delta\left(f\left(x\right)\right) = \sum_i \frac{1}{\left|f'\left(x_i\right)\right|}\,\delta\left(x - x_i\right)
$$

- $x_i$ 是 $f$ 的第 $i$ 個**零點**：$f\left(x_i\right) = 0$（[▶ 47:47](https://youtu.be/vYk2Q1YB6zc?t=2867)）。
- 要求 $f'\left(x_i\right) \neq 0$：斜率不可以等於 0，才能放在分母（[▶ 48:19](https://youtu.be/vYk2Q1YB6zc?t=2899)）。斜率可正可負，所以取絕對值（[▶ 49:19](https://youtu.be/vYk2Q1YB6zc?t=2959)）。
- 對 $f$ 的**所有**零點求和。萬一 $f$ 沒有零點（函數值永遠不等於 0），右邊一項都沒有，$\delta\left(f\left(x\right)\right) = 0$。
- 前面的 $\delta\left(x - x_0\right)$ 是 $f\left(x\right) = x - x_0$ 時的特例（[▶ 47:17](https://youtu.be/vYk2Q1YB6zc?t=2837)）。**性質 4 是性質 5 的特例**：$f\left(x\right) = k\left(x - x_0\right)$ 時，唯一零點 $x_0$、$f' = k$，五就回到四（[▶ 49:51](https://youtu.be/vYk2Q1YB6zc?t=2991)）。

**沒有定義的積分**（[▶ 49:51](https://youtu.be/vYk2Q1YB6zc?t=2991)）：積分區間的某個端點剛好等於 $x_0$，例如

$$
\int_{x_0}^{b}\delta\left(x - x_0\right)dx\quad\text{（暫時沒有定義）}
$$

【口頭】「這個以後不會遇到，除非你故意找我麻煩。」真的要定義可以，要花一點手腳；今天不講（[▶ 50:22](https://youtu.be/vYk2Q1YB6zc?t=3022)）。

【課本補充】Griffiths §1.5.2（pp. 47–48）：Eq. (1.91)–(1.92) $f\left(x\right)\delta\left(x - a\right) = f\left(a\right)\delta\left(x - a\right)$、$\int_{-\infty}^{\infty}f\left(x\right)\delta\left(x - a\right)dx = f\left(a\right)$ 對應性質 3；Example 1.15 的 Eq. (1.94) $\delta\left(kx\right) = \dfrac{1}{\left|k\right|}\delta\left(x\right)$ 對應性質 4，課本並指出特例 $\delta\left(-x\right) = \delta\left(x\right)$。

---

## 6. 一頁速查表

### 恆等式 (8)

| 項目 | 內容 |
|---|---|
| 結果 | $\nabla\left(\vec{A}\cdot\vec{B}\right) = \vec{A}\times\left(\nabla\times\vec{B}\right) + \vec{B}\times\left(\nabla\times\vec{A}\right) + \left(\vec{A}\cdot\nabla\right)\vec{B} + \left(\vec{B}\cdot\nabla\right)\vec{A}$（只能用在直角座標） |
| 關鍵一步 | $\nabla = \nabla_A + \nabla_B$；比照 $\vec{C}\left(\vec{A}\cdot\vec{B}\right) = \vec{A}\times\left(\vec{C}\times\vec{B}\right) + \left(\vec{A}\cdot\vec{C}\right)\vec{B}$；不被微的放 $\nabla$ 左邊 |
| 易錯 | $\vec{A}\left(\nabla\cdot\vec{B}\right) \neq \left(\vec{A}\cdot\nabla\right)\vec{B}$：前者 $x$ 偏微只有 $\partial_x B_x$，後者有 $\partial_x B_y$、$\partial_x B_z$ |

### 與路徑／曲面無關

| 條件 | 結論 | 課堂證法 | 習題證法（提示） |
|---|---|---|---|
| $\vec{V} = \nabla f$ | $\int_{\vec{a}}^{\vec{b}}\vec{V}\cdot d\vec{r} = f\left(\vec{b}\right) - f\left(\vec{a}\right)$，與路徑無關 | 梯度定理（$\nabla f\cdot d\vec{r} = df$ 全微分） | 旋度定理 + (3) $\nabla\times\nabla f = \vec{0}$ |
| $\vec{V} = \nabla\times\vec{W}$，$\partial S_1 = \partial S_2$ | $\int_{S_1}\vec{V}\cdot d\vec{A} = \int_{S_2}\vec{V}\cdot d\vec{A}$，與曲面無關 | 旋度定理：兩邊都是 $\oint\vec{W}\cdot d\vec{r}$ 在同一條邊界上 | 散度定理 + (4) $\nabla\cdot\left(\nabla\times\vec{W}\right) = 0$ |

### 一維 Dirac Delta 函數

| 項目 | 內容 |
|---|---|
| 定義 | $\delta\left(x - x_0\right) \equiv \lim_{\varepsilon\to 0^+}\delta_\varepsilon$，$\delta_\varepsilon$ 在 $\left(x_0, x_0 + \varepsilon\right)$ 為 $1/\varepsilon$、其餘為 0；面積恆為 $\varepsilon\cdot\frac{1}{\varepsilon} = 1$ |
| 極限 | $\varepsilon\to 0^+$：$\varepsilon$ 從右側任意靠近 0，**且 $\varepsilon \neq 0$** |
| 性質 1 | $x \neq x_0$ 時為 0；$x = x_0$ 時發散到 $+\infty$ |
| 性質 2 | $\int_a^b\delta\left(x - x_0\right)dx = 1$（$x_0$ 在區間內）或 0（在區間外） |
| 性質 3 | $\int_a^b f\left(x\right)\delta\left(x - x_0\right)dx = f\left(x_0\right)$ 或 0；$f = 1$ 得性質 2 |
| 性質 4 | $\delta\left(k\left(x - x_0\right)\right) = \delta\left(x - x_0\right)/\left|k\right|$，$k \neq 0$ |
| 性質 5 | $\delta\left(f\left(x\right)\right) = \sum_i \delta\left(x - x_i\right)/\left|f'\left(x_i\right)\right|$，$f\left(x_i\right) = 0$、$f'\left(x_i\right) \neq 0$；$f = k\left(x - x_0\right)$ 得性質 4 |
| 沒有定義 | 積分端點剛好是 $x_0$ |

---

## 7. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| Delta 函數五個性質 | 第 013 集（5-1 Delta 函數的性質：逐條證明） |
| 三維 Delta 函數、$\nabla\cdot\left(\vec{e}_r/r^2\right) = 4\pi\delta^3\left(\vec{r}\right)$ | 第 014 集 |
| 點電荷的電荷密度 $\rho = q\,\delta^3\left(\vec{r} - \vec{r}\,'\right)$ | 第 016 集起（靜電學、高斯定律） |
| 梯度場與路徑無關、$\nabla\times\vec{E} = \vec{0}$ | 靜電場的保守性與電位 $V$（第 019 集起） |
| 旋度場與曲面無關、$\nabla\cdot\vec{B} = 0$ | 磁向量勢 $\vec{B} = \nabla\times\vec{A}$、磁通量只由迴路決定（第 078 集起） |

---

## 附：本集一句話總結

> **用 $\nabla_A + \nabla_B$ 分拆補完恆等式 (8)；梯度場的線積分只看端點、旋度場的面積分只看邊界；Dirac Delta 函數是「寬 $\varepsilon$、高 $1/\varepsilon$、面積永遠是 1」的方塊在 $\varepsilon\to 0^+$ 的極限。**

---

## ⚠️ 待確認清單

1. [▶ 04:09](https://youtu.be/vYk2Q1YB6zc?t=249) 恆等式 (8) 的「另一種等價寫法」逐字稿沒唸出。筆記 §1.2 依 (10) 的點叉互換思路推論一種可能寫法，需看板書確認是否為老師寫的那個。
2. [▶ 33:54](https://youtu.be/vYk2Q1YB6zc?t=2034) $\delta_\varepsilon\left(x - x_0\right)$ 在兩個不連續點 $x_0$、$x_0 + \varepsilon$ 上的函數值，逐字稿沒唸出，需看板書確認。

---

*筆記依據中興大學物理系「電磁學（一）」4-3 錄影逐字稿（whisper large-v3-turbo，50:59）與課本 Griffiths Introduction to Electrodynamics 4th Ed. §1.2.6、§1.3.3–1.3.5、§1.5.2 整理。*
