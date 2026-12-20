---
course: 電磁學（一）（中興大學物理系）
episode: 42
lecture: 電磁學（一）14-3 求解Laplace 方程之例題四五
date: 2020-12-14（YouTube 上傳日）
video: https://youtu.be/7-8679mk4f4
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §3.3.2 Eq. (3.65)、Examples 3.6–3.7（pp. 143–145，Eqs. 3.66–3.73）、Problem 3.17（PDF pp. 162–164）
---

# 第 42 集 · 電磁學（一）14-3：求解 Laplace 方程之例題四五——球內、球外給定表面電位的軸對稱定解 [▶ 影片](https://youtu.be/7-8679mk4f4)

← 上一集：[041（勒讓得多項式）](041-legendre-polynomials.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[043（求解 Laplace 方程之例題六）](043-laplace-equation-example-6.md) →

> **課程**：電磁學（一）（Electromagnetism I），國立中興大學物理學系 — 第 42 集
> **講者**：中興大學物理系教授（姓名待確認，見第 001 集待確認清單）
> **來源**：YouTube 錄影逐字稿（43:11，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §3.3.2（SI 單位制）
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課堂討論】` 講者問、學生答
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：「推導」→ 推道、「$-1$ 到 $+1$」→ -1到-1、「$\ell' \ne \ell$」→ L算不等于L、「正交性」→ 正交信号／证交信／证交性／正糟性／更高性、「完備性」→ 完备信号、「物理數學課」→ 物数课、「Sturm–Liouville」→ Stune-Luvial、「徑向」→ 镜向、「那一項」→ 定向／内向、「勒讓得多項式」→ 热浪的多项是／乐让德多项式／勒讓得多項是／勒让德的多上市、「Rodrigues 公式」→ Rodriguez 生成方程式、「球座標系」→ 只叫做标系（前三個例題是直角座標系）、「例題」→ 理题／第题／立体／例期、「半徑是」→ 半径式、「正圓球」→ 正元球、「靜電荷」→ 静电盒、「靜電位」→ 静电式、「解」→ 减／写／解释、「$\phi$」→ V／F角度／P／fe、「$r$」→ 小2／小尔、「中間值定理」→ 中间直定力、「連續函數」→ 连续横数、「負梯度」→ 负提度、「物理量」→ 物理质量、「靜電場」→ 静电厂、「待解、待求、待計算」→ 为之代解／为之代求／未知代計算、「無窮大」→ 就这么重大／无从多、「費一點力」→ 费一点计、「$\cos\theta$」→ cosc、「正整數」→ 正等数、「數目字」→ 数目次、「Kronecker delta」→ Chronic delta、「表示」→ 核心、「外」→ Y字、「值是」→ 直视、「$V_0\left(\theta\right)$」→ feeling of theta／V0OPSETA、「給定已知」→ 北京一致／给定义居、「球心」→ 球星、「這件事情」→ 最件事情、「擦掉」→ 插掉。`02:36` 的「第十題」與 `21:03` 的「第十七個習題」講的都是代 Rodrigues 公式求 $P_0$–$P_3$ 那一題，即 Griffiths **Problem 3.17**，「第十題」應是「第十七題」聽漏。`18:31–19:31`、`22:55`、`24:25` 句尾–`25:51`、`39:00` 句尾–`39:42` 為停頓與擦黑板空檔的 whisper 靜音幻覺字幕，正文略過。

> 這一集先收尾第 041 集：勒讓得多項式的**正交性**與**完備性**，寫出**有軸對稱**時球座標 Laplace 方程的一般解 $V = \sum_\ell\left(A_\ell r^\ell + B_\ell r^{-\left(\ell + 1\right)}\right)P_\ell\left(\cos\theta\right)$。**例題四**：球面上給定 $V_0\left(\theta\right)$，求**球內**的定解——電位處處連續、不會發散，連原點也不會，所以 $B_\ell$ 全為 0；再用 $P_\ell$ 的正交性和約定 $\int_{-1}^{1}P_\ell^2\,dx = \frac{2}{2\ell + 1}$ 求出 $A_\ell$。**例題五**：同樣的球面電位，求**球外**的定解——區域不含原點，$B_\ell$ 拿不掉；但區域包含「遠在天邊的那一圈」，$V \to 0$ 迫使 $A_\ell$ 全為 0（連 $A_0$ 常數項也不行）。兩題對照：**同一個一般解，區域不同，砍掉的項正好相反**。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 收尾：正交性、完備性、軸對稱一般解](#1-收尾正交性完備性軸對稱一般解)
- [2. 例題四：球內的定解](#2-例題四球內的定解)
  - [2.1 題目與軸對稱](#21-題目與軸對稱)
  - [2.2 連續函數不發散：B 全為 0](#22-連續函數不發散b-全為-0)
  - [2.3 用正交性求 A](#23-用正交性求-a)
- [3. 例題五：球外的定解](#3-例題五球外的定解)
  - [3.1 題目：區域換到球外](#31-題目區域換到球外)
  - [3.2 不能照抄例題四：B 拿不掉](#32-不能照抄例題四b-拿不掉)
  - [3.3 遠在天邊的那一圈：A 全為 0](#33-遠在天邊的那一圈a-全為-0)
  - [3.4 用正交性求 B](#34-用正交性求-b)
- [4. 例題四、五對照與預告](#4-例題四五對照與預告)
- [5. 一頁速查表](#5-一頁速查表)
- [6. 與後續集數的連結](#6-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本（Griffiths 4th Ed.） |
|---|---|---|
| 正交性、完備性、軸對稱一般解 | [▶ 00:00](https://youtu.be/7-8679mk4f4?t=0) | Eq. (3.65)（p. 143） |
| 例題四：球內 | [▶ 03:06](https://youtu.be/7-8679mk4f4?t=186) | Example 3.6（pp. 143–145） |
| $\int P_\ell^2 = \frac{2}{2\ell + 1}$；Problem 3.17 | [▶ 20:01](https://youtu.be/7-8679mk4f4?t=1201) | Eq. (3.68)（p. 144） |
| 例題五：球外 | [▶ 26:21](https://youtu.be/7-8679mk4f4?t=1581) | Example 3.7（p. 145） |
| 對照、預告完備性討論 | [▶ 41:18](https://youtu.be/7-8679mk4f4?t=2478) | — |

---

## 1. 收尾：正交性、完備性、軸對稱一般解

[▶ 00:00](https://youtu.be/7-8679mk4f4?t=0)

**正交性**（第 041 集 §4 推導）：$x$ 來自 $\cos\theta$，所以積分範圍是 $-1$ 到 $+1$：

$$
\int_{-1}^{1}P_{\ell'}\left(x\right)P_\ell\left(x\right)dx = 0,\qquad \ell' \ne \ell
$$

**完備性**（[▶ 00:30](https://youtu.be/7-8679mk4f4?t=30)）：牽涉到**基底**的概念。接下來講例題四到七時，用到會提醒。物數課老師如果講到 Sturm–Liouville 問題，應該會講到；沒有的話先不要管（[▶ 01:00](https://youtu.be/7-8679mk4f4?t=60)）。

**軸對稱的一般解**（[▶ 01:00](https://youtu.be/7-8679mk4f4?t=60)–[▶ 02:04](https://youtu.be/7-8679mk4f4?t=124)）：電磁學（一）討論的是有軸對稱的靜電學問題，$V$ 不是 $\phi$ 的函數。一般解是徑向部分乘上 $\theta$ 部分，對所有可能的 $\ell$ 線性疊加：

$$
V\left(r, \theta\right) = \sum_{\ell=0}^{\infty}\left(A_\ell r^\ell + \frac{B_\ell}{r^{\ell + 1}}\right)P_\ell\left(\cos\theta\right)
$$

- 係數右下角寫 $\ell$，提醒自己這是第 $\ell$ 項的係數。
- 本來還要乘一個 $\phi$ 的部分；軸對稱取 $m = 0$，那是常數函數，常數被 $A_\ell$、$B_\ell$ 吸收掉。

**習題**（[▶ 02:36](https://youtu.be/7-8679mk4f4?t=156)、[▶ 03:06](https://youtu.be/7-8679mk4f4?t=186)）：課本第三章 **Problem 3.17**——勒讓得多項式有一個生成公式，叫 **Rodrigues 公式**，代進去自己算，可以推出 $P_0$、$P_1$、$P_2$、$P_3$（上一節黑板最右邊列的那幾個）。

【課本補充】Griffiths Eq. (3.62)（p. 142）Rodrigues 公式 $P_l\left(x\right) \equiv \dfrac{1}{2^l l!}\left(\dfrac{d}{dx}\right)^l\left(x^2 - 1\right)^l$。Problem 3.17 要求由它推出 $P_3$，驗證 $P_3\left(\cos\theta\right)$ 滿足 $l = 3$ 的角方程，並直接積分驗證 $P_3$ 和 $P_1$ 正交。

---

## 2. 例題四：球內的定解

[▶ 03:06](https://youtu.be/7-8679mk4f4?t=186)

前三個例題是直角座標系；從例題四到例題七是**球座標系**，但具有軸對稱，所以簡化。

### 2.1 題目與軸對稱

[▶ 03:06](https://youtu.be/7-8679mk4f4?t=186)

> **例題四**：考慮半徑為 $R$ 的球形區域（很可能是一個球殼，或一個正圓球）。區域之內處處沒有靜電荷；球面上的靜電位給定為 $V_0\left(\theta\right)$。求這個靜電學問題的定解（[▶ 03:38](https://youtu.be/7-8679mk4f4?t=218)、[▶ 04:09](https://youtu.be/7-8679mk4f4?t=249)）。

$$
\nabla^2 V = 0\quad \text{於 } \Omega = \left\{r < R\right\},\qquad V\left(R, \theta\right) = V_0\left(\theta\right)
$$

**為什麼有軸對稱**（[▶ 04:39](https://youtu.be/7-8679mk4f4?t=279)–[▶ 05:44](https://youtu.be/7-8679mk4f4?t=344)）：座標原點放在球心。給定的邊界條件跟 $\phi$（繞 $z$ 軸轉圈的第二個方位角）無關，繞著 $z$ 軸打轉情況不變。

> **給定的邊界條件很關鍵**：它決定這個問題到底有沒有軸對稱（[▶ 05:44](https://youtu.be/7-8679mk4f4?t=344)）。

所以 $V$ 只跟 $r$、$\theta$ 有關，用球座標寫比較簡單，直接用 §1 的一般解（[▶ 06:14](https://youtu.be/7-8679mk4f4?t=374)）。

### 2.2 連續函數不發散：B 全為 0

[▶ 06:44](https://youtu.be/7-8679mk4f4?t=404)

再次強調第二章講界面連接條件時忘了強調的事（第 038 集 §6）：靜電位、所有靜電勢能、任何保守力的勢能函數，都必須**處處連續**。因為物理量不會發散：靜電場是靜電位的負梯度，$V$ 在某點不連續，取負梯度得到的向量場在那點強度可能發散（[▶ 07:16](https://youtu.be/7-8679mk4f4?t=436)）。

**連續函數的兩個特色**（[▶ 07:48](https://youtu.be/7-8679mk4f4?t=468)）：

1. 滿足**中間值定理**（大一微積分提過，證明起來很困難）。
2. **連續函數不會發散**。

所以 $V$ 不應該發散，**包括在原點也不應該發散**。看 $B_\ell / r^{\ell + 1}$ 這一票子項（$\ell$ 從 0 開始）：$r = 0$ 代進去通通發散，不行。所以（[▶ 08:20](https://youtu.be/7-8679mk4f4?t=500)）：

$$
B_\ell = 0\quad \left(\text{所有 } \ell\right)\qquad \Longrightarrow\qquad V\left(r, \theta\right) = \sum_{\ell=0}^{\infty}A_\ell r^\ell P_\ell\left(\cos\theta\right)
$$

「很快，對不對？因為前面已經花時間講分離變數，又講了軸對稱情況下的勒讓得多項式，所以講快一點。」（[▶ 08:51](https://youtu.be/7-8679mk4f4?t=531)）

### 2.3 用正交性求 A

[▶ 08:51](https://youtu.be/7-8679mk4f4?t=531)

**Step 1：代入邊界條件**（邊界條件好像就那麼一個）：

$$
V_0\left(\theta\right) = \sum_{\ell=0}^{\infty}A_\ell R^\ell P_\ell\left(\cos\theta\right)
$$

$V_0\left(\theta\right)$ 給定已知；可能不等於 0 的那一票子 $A_\ell$ 待解（[▶ 09:25](https://youtu.be/7-8679mk4f4?t=565)）。

**Step 2：兩邊乘 $P_{\ell'}\left(\cos\theta\right)$，對 $\cos\theta$ 從 $-1$ 積到 $+1$**（[▶ 09:56](https://youtu.be/7-8679mk4f4?t=596)）：$\ell'$ 我來決定，「要讓它是 0、是 1、是 10、是 15，隨便」。

$$
\int_{-1}^{1}V_0\left(\theta\right)P_{\ell'}\left(\cos\theta\right)d\left(\cos\theta\right) = \sum_{\ell=0}^{\infty}A_\ell R^\ell\int_{-1}^{1}P_\ell\left(\cos\theta\right)P_{\ell'}\left(\cos\theta\right)d\left(\cos\theta\right)
$$

- **左邊**（[▶ 10:26](https://youtu.be/7-8679mk4f4?t=626)、[▶ 10:57](https://youtu.be/7-8679mk4f4?t=657)）：例如指定 $\ell' = 6$，就要知道 $P_6$ 長什麼樣子——解 $\ell = 6$ 的勒讓得方程，或「不耐煩就去查數學手冊，好一點的數學手冊會把前面一大票子 $P_\ell$ 都給你」。原則上積分可以做，算出來是一個數目字。
- **右邊**：$R^\ell$ 已經不是變數，是常數。條件配合恰好時，求和與積分順序可以顛倒，常數拿出積分外（[▶ 13:01](https://youtu.be/7-8679mk4f4?t=781)、[▶ 13:33](https://youtu.be/7-8679mk4f4?t=813)）。

【課堂討論】老師問板書「有沒有看不清楚的」，學生指出積分變數應該是 $d\left(\cos\theta\right)$。老師：「你講得很對，是 $d\cos\theta$。非常好，很好，有專心聽講，答對。」（[▶ 11:29](https://youtu.be/7-8679mk4f4?t=689)、[▶ 11:59](https://youtu.be/7-8679mk4f4?t=719)）

【口頭】實際操作時可能要費一點力：萬一給的 $V_0\left(\theta\right)$ 不是用 $\cos\theta$ 寫的，要努力把它轉化成 $\cos\theta$ 的函數，「考驗你三角函數的功力，高中就學過，到現在大二」（[▶ 12:31](https://youtu.be/7-8679mk4f4?t=751)）。

**Step 3：正交性**（[▶ 13:33](https://youtu.be/7-8679mk4f4?t=813)–[▶ 15:33](https://youtu.be/7-8679mk4f4?t=933)）：選 $\ell' = 6$，表面上要做無窮多個積分（$P_6P_0$、$P_6P_1$、$P_6P_2$、……），但因為正交性，只有 $\ell = 6$ 那一項存活，變成 $\int\left[P_6\left(\cos\theta\right)\right]^2 d\left(\cos\theta\right)$。一般地，選 $\ell'$，只有 $\ell = \ell'$ 那一項存活：

$$
\int_{-1}^{1}V_0 P_{\ell'}\,d\left(\cos\theta\right) = A_{\ell'}R^{\ell'}\int_{-1}^{1}\left[P_{\ell'}\left(\cos\theta\right)\right]^2 d\left(\cos\theta\right)
$$

右邊的積分查表找出 $P_{\ell'}$ 代進去，原則上也可以算，所以 $A_{\ell'}$ 就是左邊的數目字除以 $R^{\ell'}$ 再除以這個積分（[▶ 15:33](https://youtu.be/7-8679mk4f4?t=933)–[▶ 16:36](https://youtu.be/7-8679mk4f4?t=996)）。$\ell'$ 可以是任何正整數或 0，這一票子 $A_\ell$ 全部解出來。

「正交性很好用吧？」前三個例題見識的是 $\sin\left(m\pi y/a\right)$ 那一系列的兩兩正交；現在是 $P_0, P_1, P_2, \dots$ 那一票子勒讓得多項式的兩兩正交（[▶ 17:06](https://youtu.be/7-8679mk4f4?t=1026)）。

**Step 4：那個積分等於多少**（[▶ 20:01](https://youtu.be/7-8679mk4f4?t=1201)–[▶ 21:34](https://youtu.be/7-8679mk4f4?t=1294)）：在第 041 集講的第二個性質——**約定** $P_\ell\left(1\right) = 1$（前面總有一個非零係數可以乘上去，所以這樣約定）——之下，可以驗證：

$$
\int_{-1}^{1}\left[P_\ell\left(x\right)\right]^2 dx = \frac{2}{2\ell + 1}
$$

驗證交給各位當習題：做 **Problem 3.17** 用 Rodrigues 公式算出 $P_0$ 到 $P_3$ 後，順便驗證至少 $\ell = 0, 1, 2, 3$ 滿足這個式子（[▶ 21:03](https://youtu.be/7-8679mk4f4?t=1263)）。

和正交性合起來，用 **Kronecker delta** 表示（[▶ 21:34](https://youtu.be/7-8679mk4f4?t=1294)、[▶ 22:05](https://youtu.be/7-8679mk4f4?t=1325)）：

$$
\int_{-1}^{1}P_\ell\left(x\right)P_{\ell'}\left(x\right)dx = \frac{2}{2\ell + 1}\delta_{\ell\ell'}
$$

> **例題四的定解**（[▶ 23:25](https://youtu.be/7-8679mk4f4?t=1405)、[▶ 23:55](https://youtu.be/7-8679mk4f4?t=1435)）
> $$
> V\left(r, \theta\right) = \sum_{\ell=0}^{\infty}A_\ell r^\ell P_\ell\left(\cos\theta\right),\qquad A_\ell = \frac{2\ell + 1}{2R^\ell}\int_{-1}^{1}V_0\left(\theta\right)P_\ell\left(\cos\theta\right)d\left(\cos\theta\right)
> $$
> $A_\ell$ 是由代入邊界條件算出來的，所以滿足邊界條件；又滿足 Laplace 方程，所以是定解。

【課本補充】Griffiths Example 3.6（pp. 143–145）同一題，Eq. (3.69) 寫成 $A_l = \dfrac{2l + 1}{2R^l}\displaystyle\int_0^\pi V_0\left(\theta\right)P_l\left(\cos\theta\right)\sin\theta\,d\theta$（$d\left(\cos\theta\right) = -\sin\theta\,d\theta$，上下限對調吸收負號）。課本並算了 $V_0\left(\theta\right) = k\sin^2\left(\theta/2\right)$ 的特例：改寫成 $\frac{k}{2}\left[P_0 - P_1\right]$，得 $V = \frac{k}{2}\left[1 - \frac{r}{R}\cos\theta\right]$（Eqs. (3.70)–(3.71)），示範「能湊成 $P_\ell$ 的組合就不必積分」。

---

## 3. 例題五：球外的定解

[▶ 26:21](https://youtu.be/7-8679mk4f4?t=1581)

「沒有問題，表示這個例題很簡單，大家都懂了，很好。」

### 3.1 題目：區域換到球外

[▶ 26:52](https://youtu.be/7-8679mk4f4?t=1612)

例題五跟例題四密切相關，「我就改一改而已，偷懶」。

> **例題五**：半徑為 $R$ 的球形區域，現在**球外**沒有靜電荷；球面上的靜電位給定 $V_0\left(\theta\right)$；$r \to +\infty$ 時 $V$ 要掉到 0。求**球外**的定解（「外」字用紅筆強調）（[▶ 27:22](https://youtu.be/7-8679mk4f4?t=1642)）。

$$
\nabla^2 V = 0\quad \text{於 } \Omega = \left\{r \ge R\right\},\qquad
\begin{cases}
\text{(1)}\ V\left(R, \theta\right) = V_0\left(\theta\right) \\
\text{(2)}\ V \to 0\ \text{當}\ r \to +\infty
\end{cases}
$$

- $\Omega$ 跟剛才正好相反：剛才是裡面，現在是外面（紅色斜線）（[▶ 27:53](https://youtu.be/7-8679mk4f4?t=1673)）。
- 球外處處無靜電荷，仍然是 Laplace 方程，不是 Poisson 方程（[▶ 28:24](https://youtu.be/7-8679mk4f4?t=1704)）。
- **邊界除了球面，還有遠在天邊的那一圈**，不要忘掉（第 036 集 §4）（[▶ 28:54](https://youtu.be/7-8679mk4f4?t=1734)）。

**仍然有軸對稱**（[▶ 29:25](https://youtu.be/7-8679mk4f4?t=1765)–[▶ 30:25](https://youtu.be/7-8679mk4f4?t=1825)）：邊界條件 (1) 給的時候就跟 $\phi$ 無關；(2) 只要 $r \to \infty$ 就掉到 0，也跟 $\phi$ 無關。原點仍選在球心，繞 $z$ 軸轉圈沒有任何變化，所以適用 §1 的一般解。

### 3.2 不能照抄例題四：B 拿不掉

[▶ 30:56](https://youtu.be/7-8679mk4f4?t=1856)

「我偷懶，凡是跟上一個例題一樣的地方就不改，不一樣的地方才要改。」一般解還是那個，$V$ 也必須處處連續、不發散。**但是**（[▶ 31:26](https://youtu.be/7-8679mk4f4?t=1886)）：

> 「你就不要跟我講說 $V$ 在 $r = 0$ 的地方不能發散。為什麼？因為現在的區域 $\Omega$ **不包含原點** $r = 0$ 那一點。」

- 這個問題裡根本無所謂 $V$ 在 $r = 0$ 怎樣怎樣，沒有這回事。
- 「你不能因為死摳摳地比照上個例題一點都不改，然後說這個東西在原點會發散、它不可以有。」（[▶ 31:56](https://youtu.be/7-8679mk4f4?t=1916)）
- 所以 **$B_\ell / r^{\ell + 1}$ 這一項拿不掉，它應該要存在**。

### 3.3 遠在天邊的那一圈：A 全為 0

[▶ 32:30](https://youtu.be/7-8679mk4f4?t=1950)

反而要注意第二個邊界條件：現在的 $\Omega$ **包含**遠在天邊的那一圈（$r \to +\infty$）。

- $\ell$ 從 0 開始：$A_0 r^0 = A_0$（常數）、$A_1 r$、$A_2 r^2$、……（[▶ 33:01](https://youtu.be/7-8679mk4f4?t=1981)）。
- $\ell \ge 1$ 的項在 $r \to +\infty$ 時都會發散，怎麼可以存在？係數都必須是 0（[▶ 33:31](https://youtu.be/7-8679mk4f4?t=2011)）。
- $\ell = 0$ 是常數項，不會發散。可是第二個邊界條件要求更多：**不只要不發散，還要掉到 0**。所以連常數 $A_0$ 也必須是 0（[▶ 34:01](https://youtu.be/7-8679mk4f4?t=2041)）。

$$
A_\ell = 0\quad \left(\text{所有 } \ell\right)\qquad \Longrightarrow\qquad V\left(r, \theta\right) = \sum_{\ell=0}^{\infty}\frac{B_\ell}{r^{\ell + 1}}P_\ell\left(\cos\theta\right)
$$

「跟剛才的例題正好相反，有沒有？」這樣照顧到了第二個邊界條件；$B_\ell / r^{\ell + 1}$ 本身在 $r \to \infty$ 時就趨近 0（[▶ 34:32](https://youtu.be/7-8679mk4f4?t=2072)）。

**更正**（[▶ 36:18](https://youtu.be/7-8679mk4f4?t=2178)）：老師發現求和下限寫錯：「$B_\ell$ 這邊是**從零開始**，抱歉，我剛才怎麼寫成這個樣子。我在例題四的時候如果這邊寫成是從一開始的話，大家把它改一下。」「有鬼吧，沒關係。」（本筆記兩題都寫 $\ell = 0$ 起。）

### 3.4 用正交性求 B

[▶ 35:48](https://youtu.be/7-8679mk4f4?t=2148)

代入球面上的邊界條件 (1)：

$$
V_0\left(\theta\right) = \sum_{\ell=0}^{\infty}\frac{B_\ell}{R^{\ell + 1}}P_\ell\left(\cos\theta\right)
$$

$B_0, B_1, B_2, \dots$ 待計算，照樣利用 $P_\ell$ 的正交性（[▶ 37:21](https://youtu.be/7-8679mk4f4?t=2241)–[▶ 38:27](https://youtu.be/7-8679mk4f4?t=2307)）：兩邊乘 $P_{\ell'}\left(\cos\theta\right)$ 積分，左邊原則上可以做；右邊條件配合時求和與積分可以顛倒，只有 $\ell = \ell'$ 存活；再用約定下的 $\int_{-1}^{1}P_\ell^2 = \frac{2}{2\ell + 1}$（[▶ 40:12](https://youtu.be/7-8679mk4f4?t=2412)、[▶ 40:46](https://youtu.be/7-8679mk4f4?t=2446)）：

$$
\frac{B_\ell}{R^{\ell + 1}}\cdot\frac{2}{2\ell + 1} = \int_{-1}^{1}V_0 P_\ell\,d\left(\cos\theta\right)
$$

把 $R^{\ell + 1}$ 乘過來：

> **例題五的定解**（[▶ 40:46](https://youtu.be/7-8679mk4f4?t=2446)、[▶ 41:18](https://youtu.be/7-8679mk4f4?t=2478)）
> $$
> V\left(r, \theta\right) = \sum_{\ell=0}^{\infty}\frac{B_\ell}{r^{\ell + 1}}P_\ell\left(\cos\theta\right),\qquad B_\ell = \frac{\left(2\ell + 1\right)R^{\ell + 1}}{2}\int_{-1}^{1}V_0\left(\theta\right)P_\ell\left(\cos\theta\right)d\left(\cos\theta\right)
> $$
> $V_0$ 給定已知，積分原則上可以做，做完是一個數目字，乘上前面的因子還是數目字，就是 $B_\ell$。

【課本補充】Griffiths Example 3.7（p. 145）同一題，Eq. (3.73) 寫成 $B_l = \dfrac{2l + 1}{2}R^{l + 1}\displaystyle\int_0^\pi V_0\left(\theta\right)P_l\left(\cos\theta\right)\sin\theta\,d\theta$。

> 以下**不是逐字稿內容**，是依兩題結果推論的觀察：比較係數得 $B_\ell = R^{2\ell + 1}A_\ell$。所以同一個 $V_0\left(\theta\right)$，球外解可以由球內解的每一項把 $\left(r/R\right)^\ell$ 換成 $\left(R/r\right)^{\ell + 1}$ 得到；兩者在 $r = R$ 吻合（電位連續）。

---

## 4. 例題四、五對照與預告

[▶ 41:18](https://youtu.be/7-8679mk4f4?t=2478)

這兩個例題很值得拿過來互相對照，看看區別在哪裡（[▶ 41:50](https://youtu.be/7-8679mk4f4?t=2510)）：

| | 例題四（球內） | 例題五（球外） |
|---|---|---|
| $\Omega$ | $r < R$，**包含原點** | $r \ge R$，**包含無窮遠** |
| 砍掉的項 | $B_\ell / r^{\ell + 1}$（在原點發散） | $A_\ell r^\ell$（在無窮遠發散或不為 0） |
| 留下 | $\sum A_\ell r^\ell P_\ell$ | $\sum B_\ell r^{-\left(\ell + 1\right)}P_\ell$ |
| 係數 | $A_\ell = \frac{2\ell + 1}{2R^\ell}\int V_0 P_\ell\,d\left(\cos\theta\right)$ | $B_\ell = \frac{\left(2\ell + 1\right)R^{\ell + 1}}{2}\int V_0 P_\ell\,d\left(\cos\theta\right)$ |

兩題都有軸對稱，所以比較簡單；勒讓得多項式的性質多少要知道。

**預告**（[▶ 41:50](https://youtu.be/7-8679mk4f4?t=2510)、[▶ 42:20](https://youtu.be/7-8679mk4f4?t=2540)）：這個禮拜三下午 5:10 到 6:00 的討論課，要跟學生討論**完備性**——「這個很重要，非常重要」。因為接下來講例題六、七時，會利用完備性介紹一些**計算這些積分的小撇步**。

【口頭】「講解的過程中有一點點偷懶，借用例題四把它改一改。本來嘛，就差那麼一點點。」（[▶ 42:51](https://youtu.be/7-8679mk4f4?t=2571)）

---

## 5. 一頁速查表

| 項目 | 公式 | 關鍵一步 |
|---|---|---|
| 軸對稱一般解 | $V = \sum_{\ell\ge 0}\left(A_\ell r^\ell + B_\ell r^{-\left(\ell + 1\right)}\right)P_\ell\left(\cos\theta\right)$ | $m = 0$ 的 $\Phi$ 是常數，被係數吸收 |
| 正交 + 歸一 | $\int_{-1}^{1}P_\ell P_{\ell'}dx = \frac{2}{2\ell + 1}\delta_{\ell\ell'}$ | 約定 $P_\ell\left(1\right) = 1$ 下成立（Prob. 3.17 驗證 $\ell \le 3$） |
| 例題四（球內） | $B_\ell = 0$；$A_\ell = \frac{2\ell + 1}{2R^\ell}\int_{-1}^{1}V_0 P_\ell\,d\left(\cos\theta\right)$ | 連續函數不發散，含原點 |
| 例題五（球外） | $A_\ell = 0$；$B_\ell = \frac{\left(2\ell + 1\right)R^{\ell + 1}}{2}\int_{-1}^{1}V_0 P_\ell\,d\left(\cos\theta\right)$ | 不含原點 → $B_\ell$ 留著；$r\to\infty$ 時 $V\to 0$ → 連 $A_0$ 也砍 |
| 判斷軸對稱 | 邊界條件與 $\phi$ 無關（包括無窮遠那一圈） | 原點放球心 |

---

## 6. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 軸對稱一般解、正交性求係數 | 第 043 集（15-1 求解 Laplace 方程之例題六） |
| 完備性、計算積分的小撇步 | 例題六、七；討論課 |
| 球外解 $\sum B_\ell r^{-\left(\ell + 1\right)}P_\ell$ | 之後的多極展開 |

---

## 附：本集一句話總結

> **軸對稱時球座標的一般解是 $\sum\left(A_\ell r^\ell + B_\ell r^{-\left(\ell + 1\right)}\right)P_\ell\left(\cos\theta\right)$；球內含原點、電位不發散，砍掉 $B_\ell$；球外不含原點但含無窮遠、電位要掉到 0，砍掉全部 $A_\ell$——剩下的係數都靠 $P_\ell$ 的正交性與 $\int P_\ell^2 = \frac{2}{2\ell + 1}$ 算出來。**

---

## ⚠️ 待確認清單

（本集無待確認項。）

---

*筆記依據中興大學物理系「電磁學（一）」14-3 錄影逐字稿（whisper large-v3-turbo，43:11）與課本 Griffiths Introduction to Electrodynamics 4th Ed. §3.3.2 Examples 3.6–3.7 整理。*
