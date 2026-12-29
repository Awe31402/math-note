---
course: 理論力學（一）（中興大學物理系，林立）
episode: 42
lecture: 14-2（哈密頓力學）
date: —
video: https://youtu.be/J8CELt1MYpU
notes: 課本 `Thornton & Marion` Ch. 7 §7.9–§7.11 (pp. 260–261, 265–267, 272–274)
---

# 第 42 集 · 14-2：哈密頓力學 [▶ 影片](https://youtu.be/J8CELt1MYpU)

← 上一集：[第 41 集 · 14-1 拉氏力學例題八九](41-lagrangian-examples-rolling-disk-and-wedge.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[43](43-hamiltonian-vs-newtonian-mechanics.md) →

> **課程**：理論力學（一）（Classical Mechanics I），國立中興大學物理系 — 第 42 集
> **講者**：林立教授
> **來源**：YouTube 錄影逐字稿（53:21，whisper large-v3-turbo）＋ 黑板影格核對 ＋ 課本 `Thornton & Marion`（5th ed.）§7.9–§7.11
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【Q&A】` 學生主動提問與回答
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「拉氏量」聽成「拉式亮／拉施量／拉數量」、「顯函數」聽成「顯寒數／寫盤數／簽名」、「共軛動量」聽成「共惡重量／共和動量／故惡」、「第 $l$ 個」聽成「DL 個」、「量綱」聽成「量剛／量當」、「角動量」聽成「較重量／角度量」、「哈密頓」聽成「哈利頓／哈密陸」、「牛頓第二運動定律」聽成「運動機率／運動進入」、「正則」聽成「政則」、「守恆」聽成「守合／守能」、「啞巴指標」聽成「亞巴照標／角標」、「動能的兩倍」聽成「兩倍的重量／量費的動能」、「變分」聽成「面分」、「$\xi$」聽成「可系／kc／Ce／kasi／cos」、「分部積分」聽成「分布积分」、「表面項」聽成「面積上／面積相」、「呼之欲出」聽成「不是預出」、「習題」聽成「細題」、「載珠弦」聽成「載豬弦」、「EL 方程」聽成「Oil Lagrange」等。31:00–35:21、37:58–41:30、42:01–46:52、50:26–51:38 是寫黑板的空檔，字幕為雜訊，略過。以下正文依黑板影格還原，不再逐處標註。

> 有了拉氏量 $L$，就能建立**哈密頓力學**：先定義共軛動量 $p_l$，再定義哈密頓量 $H$，最後得到哈密頓方程。這集用**兩種方法**推導哈密頓方程，並說明能量何時守恆：$L$ 不顯含時間 $t$，$H$ 就守恆。

---

## 目錄

- [0. 這堂課怎麼進行](#0-這堂課怎麼進行)
- [1. 建立哈密頓力學](#1-建立哈密頓力學)
  - [1.1 前提：先有拉氏量](#11-前提先有拉氏量)
  - [1.2 共軛動量](#12-共軛動量)
  - [1.3 哈密頓量](#13-哈密頓量)
- [2. 第一種推導：比較微分](#2-第一種推導比較微分)
- [3. 哈密頓量何時守恆](#3-哈密頓量何時守恆)
- [4. 課堂問答](#4-課堂問答)
- [5. 第二種推導：變分](#5-第二種推導變分)
- [6. 有限制條件時怎麼辦](#6-有限制條件時怎麼辦)
- [7. 一頁速查表](#7-一頁速查表)
- [8. 與後續集數的連結](#8-與後續集數的連結)

---

## 0. 這堂課怎麼進行

| 步驟 | 影片 | 對應課本（Thornton & Marion 5th ed.） |
|---|---|---|
| 定義共軛動量和哈密頓量 | [▶ 00:00](https://youtu.be/J8CELt1MYpU?t=0) | §7.10, Eqs. (7.151)–(7.156) (pp. 265–266) |
| 第一種推導：比較微分 | [▶ 13:05](https://youtu.be/J8CELt1MYpU?t=785) | Eqs. (7.157)–(7.162) (p. 266) |
| 哈密頓量何時守恆 | [▶ 22:05](https://youtu.be/J8CELt1MYpU?t=1325) | Eq. (7.163) (p. 266) |
| 課堂問答 | [▶ 25:48](https://youtu.be/J8CELt1MYpU?t=1548) | — |
| 第二種推導：變分 | [▶ 35:21](https://youtu.be/J8CELt1MYpU?t=2121) | §7.11, Eqs. (7.185)–(7.189) (p. 273) |
| 有限制條件時怎麼辦 | [▶ 51:38](https://youtu.be/J8CELt1MYpU?t=3098) | 【口頭】 |

黑板右側列了課本第 7 章的習題：7.3、7.4、7.11、7.13、7.14、7.15、7.16（再下面被擋住，看不到）。

---

## 1. 建立哈密頓力學

### 1.1 前提：先有拉氏量

[▶ 00:00](https://youtu.be/J8CELt1MYpU?t=0)

拉氏量有兩種可能：
- **不顯含時間**：$L = L\left(q_l, \dot q_l\right)$
- **顯含時間**：$L = L\left(q_l, \dot q_l; t\right)$

這個區別很重要，第 3 節會用到。老師要大家回去檢查做過的九個例題，看哪些 $L$ 顯含時間。他當場舉了三個：等加速車廂裡的單擺、支點在圓上轉動的單擺、轉動的拋物線載珠弦。

> 以下**不是逐字稿內容**，是依[第 40 集](40-lagrangian-examples-rotating-support-and-parabolic-wire.md)的結果核對的：前兩個確實顯含 $t$，但**第三個其實沒有**。載珠弦的拉氏量是
> $$L = \frac{1}{2}m\left(\dot s^2 + s^2\omega^2 + 4c^2s^2\dot s^2\right) - mgcs^2$$
> 坐標 $x = s\cos\omega t$、$y = s\sin\omega t$ 裡有 $t$，但平方相加後 $t$ 就消掉了。這題的能量問題在第 3 節說明。

### 1.2 共軛動量

[▶ 02:35](https://youtu.be/J8CELt1MYpU?t=155)

**定義**：第 $l$ 個**廣義動量**，又叫第 $l$ 個**共軛動量（conjugate momentum）**，和廣義坐標 $q_l$ 配成一對：

$$
\boxed{p_l \equiv \frac{\partial L}{\partial\dot q_l}}, \qquad q_l \longleftrightarrow p_l
$$

**量綱**：$L$ 的量綱永遠是能量，所以 $p_l$ 的量綱由 $q_l$ 決定：

| $q_l$ 是什麼 | $\dot q_l$ 的量綱 | $p_l$ 的量綱 |
|---|---|---|
| 長度 | 速度 | 質量 × 速度，就是一般的動量 |
| 角度（沒有量綱） | 1 / 時間 | 能量 × 時間，就是**角動量** |

不管哪一種，$q_l$ 的量綱乘上 $p_l$ 的量綱，**永遠是角動量的量綱**。

【口頭】角度也有資格當廣義坐標，因為它能描述系統的位置。例如單擺用一個 $\theta$，球面擺用 $\theta$ 和 $\phi$。

### 1.3 哈密頓量

[▶ 08:27](https://youtu.be/J8CELt1MYpU?t=507)

$p_l$ 的定義式是 $q$ 和 $\dot q$ 的函數。把這些關係**反過來解**，就能用 $q$ 和 $p$ 表示速度：

$$
p_l = p_l\left(q_i, \dot q_i\right) \quad\Longrightarrow\quad \dot q_l = \dot q_l\left(q_i, p_i\right)
$$

（$L$ 顯含時間時，兩邊也可能顯含 $t$。）

**定義哈密頓量（Hamiltonian）**：

$$
\boxed{H \equiv \sum_l\dot q_lp_l - L}
$$

$\dot q_lp_l$ 的量綱是能量，所以可以和 $L$ 相減。

**最重要的規定**：兩種力學選用的獨立變數不同。

| | 獨立變數 | 主角 |
|---|---|---|
| 拉氏力學 | $q_l$、$\dot q_l$ | $L\left(q_l, \dot q_l\right)$ 或 $L\left(q_l, \dot q_l; t\right)$ |
| 哈密頓力學 | $q_l$、$p_l$ | $H\left(q_l, p_l\right)$ 或 $H\left(q_l, p_l; t\right)$ |

所以寫 $H$ 的時候，**一定要把所有的 $\dot q_l$ 換成 $q$ 和 $p$**。簡單的問題換起來不難；像第 11 章的剛體轉動，這一步就很麻煩。

---

## 2. 第一種推導：比較微分

[▶ 13:05](https://youtu.be/J8CELt1MYpU?t=785)

**想法**：用兩種方式寫 $dH$，再比較係數。

**寫法一**：$H$ 是 $q_l$、$p_l$、$t$ 的函數，所以

$$
dH = \underbrace{\sum_l\frac{\partial H}{\partial q_l}dq_l}_{①} + \underbrace{\sum_l\frac{\partial H}{\partial p_l}dp_l}_{②} + \underbrace{\frac{\partial H}{\partial t}dt}_{③}
$$

**寫法二**：從定義 $H = \sum_l\dot q_lp_l - L$ 出發，

$$
dH = \sum_l\dot q_ldp_l + \sum_lp_ld\dot q_l - \sum_l\frac{\partial L}{\partial q_l}dq_l - \sum_l\frac{\partial L}{\partial\dot q_l}d\dot q_l - \frac{\partial L}{\partial t}dt
$$

用兩件事化簡：
- 定義 $\frac{\partial L}{\partial\dot q_l} = p_l$，所以第二項和第四項**抵消**。
- EL 方程 $\frac{\partial L}{\partial q_l} = \frac{d}{dt}\frac{\partial L}{\partial\dot q_l} = \dot p_l$，代進第三項。

結果是

$$
dH = \sum_l\dot q_ldp_l - \sum_l\dot p_ldq_l - \frac{\partial L}{\partial t}dt
$$

**比較係數**：$q_l$、$p_l$、$t$ 是獨立變數，所以 $dq_l$、$dp_l$、$dt$ 的係數要分別相等：

$$
\boxed{\dot q_l = \frac{\partial H}{\partial p_l}, \qquad \dot p_l = -\frac{\partial H}{\partial q_l}}
$$

$$
\boxed{\frac{\partial H}{\partial t} = -\frac{\partial L}{\partial t}}
$$

第一行的兩組方程叫**哈密頓方程**，又叫**正則運動方程（canonical equations of motion）**。它們就是運動方程，應該等價於牛頓第二運動定律。

**注意**：推導時用的 EL 方程裡是 $L$，不是 $\tilde L$。所以這個結果適用於**沒有限制條件**，或**有限制條件但用方法一**。方法二的情況見第 6 節。

> 【課本補充】哈密頓方程是 $2s$ 條**一階**微分方程（$s$ 是自由度數目），取代 $s$ 條**二階**的 EL 方程（p. 267）。

---

## 3. 哈密頓量何時守恆

[▶ 22:05](https://youtu.be/J8CELt1MYpU?t=1325)

**要證明**：$H$ 對時間的**全微分**等於**偏微分**，

$$
\frac{dH}{dt} = \frac{\partial H}{\partial t}
$$

**證明**：用連鎖律展開，再代入哈密頓方程：

$$
\begin{aligned}
\frac{dH}{dt} &= \sum_l\frac{\partial H}{\partial q_l}\dot q_l + \sum_l\frac{\partial H}{\partial p_l}\dot p_l + \frac{\partial H}{\partial t} \\
&= \sum_l\left(-\dot p_l\right)\dot q_l + \sum_l\dot q_l\dot p_l + \frac{\partial H}{\partial t} \\
&= \frac{\partial H}{\partial t} \qquad\blacksquare
\end{aligned}
$$

配合第 2 節的 $\frac{\partial H}{\partial t} = -\frac{\partial L}{\partial t}$，得到

$$
\boxed{\frac{dH}{dt} = \frac{\partial H}{\partial t} = -\frac{\partial L}{\partial t}}
$$

**結論**：
- $L$ **不顯含**時間，則 $\frac{dH}{dt} = 0$，**$H$ 守恆**。
- 對一般的力學系統，$H = KE + U$，就是**總能量**。所以這時總能量守恆。

【口頭】老師說，「奇怪的系統」的 $H$ 不一定等於總能量，這門課不討論。

> 【課本補充】課本 p. 261 說得更精確。$H$ 等於總能量，要滿足兩個條件：
> 1. 直角坐標和廣義坐標之間的轉換**不含時間**。
> 2. 位能和速度無關。
>
> 所以「$H$ 是不是總能量」和「能量守不守恆」是**兩個不同的問題**，要分開檢查。

> 以下**不是逐字稿內容**，是依課本的條件，用第 40 集的載珠弦推論的。這題的轉換 $x = s\cos\omega t$ 含時間，所以 $H$ **不是**總能量：
> $$H = \dot sp_s - L = \frac{1}{2}m\left(1 + 4c^2s^2\right)\dot s^2 - \frac{1}{2}ms^2\omega^2 + mgcs^2$$
> 中間那項是**負號**，而總能量裡是正號，兩者差 $ms^2\omega^2$。
> - $L$ 不顯含時間，所以 $H$ **守恆**。
> - $s$ 改變時，總能量 $= H + ms^2\omega^2$ 跟著改變，所以總能量**不守恆**。外在機具在送能量進出。

---

## 4. 課堂問答

[▶ 25:48](https://youtu.be/J8CELt1MYpU?t=1548)

**【Q&A】** 式子裡的下標 $i$ 和 $l$ 有什麼不同？
> $\sum_l$ 的 $l$ 是**求和**用的啞巴指標。$H\left(q_i, p_i\right)$ 的 $i$ 只是表示「所有的 $q$ 和 $p$」，也就是 $q_1, \dots, q_N, p_1, \dots, p_N$。兩個是不同的事，所以用不同的字母，免得搞混。

**【Q&A】** 定義 $H$ 的時候，$\sum_l\dot q_lp_l$ 是不是動能的兩倍？那 $H$ 就是總能量？
> 對，一般的系統就是這樣：
> $$H = 2KE - \left(KE - U\right) = KE + U$$

**【Q&A】** 為什麼不一開始就教哈密頓力學？
> 因為 $p_l$ 是用 $L$ 定義的。在古典物理裡，邏輯順序是先有拉氏力學，才有哈密頓力學。老師說量子物理的情況又不同，這比較接近哲學問題，以後再談。

---

## 5. 第二種推導：變分

[▶ 35:21](https://youtu.be/J8CELt1MYpU?t=2121)

老師個人比較喜歡這種方法，因為它從變分一路走來，觀念比較清楚。

**第 1 步：從哈密頓原則出發**。由 $H$ 的定義反過來得 $L = \sum_l\dot q_lp_l - H$，代入作用量：

$$
\delta^{\left(1\right)}\int dt\left[\sum_l\dot q_lp_l - H\left(q_i, p_i\right)\right]\Bigg\rvert_{\text{正確的解}} = 0
$$

**第 2 步：做變分**。在哈密頓力學裡，$q_l$ 和 $p_l$ 是**互相獨立**的變數，所以各自有自己的變分函數：

$$
\begin{cases}
q_l\left(t\right) \to q_l\left(t\right) + \alpha\,\eta_l\left(t\right) \\
p_l\left(t\right) \to p_l\left(t\right) + \alpha\,\xi_l\left(t\right)
\end{cases}
\quad\Longrightarrow\quad
\dot q_l\left(t\right) \to \dot q_l\left(t\right) + \alpha\,\dot\eta_l\left(t\right)
$$

作用量變成 $\alpha$ 的函數。讓 $\alpha = 0$ 對應到正確的解，所以 $\frac{dS}{d\alpha}\Big\rvert_{\alpha=0} = 0$。

**第 3 步：對 $\alpha$ 微分**，用連鎖律，再取 $\alpha = 0$：

$$
0 = \int dt\sum_l\left(\dot\eta_lp_l + \xi_l\dot q_l - \eta_l\frac{\partial H}{\partial q_l} - \xi_l\frac{\partial H}{\partial p_l}\right)
$$

**第 4 步：分部積分**。只有 $\dot\eta_lp_l$ 要處理：

$$
\int_{t_1}^{t_2}\dot\eta_lp_l\,dt = \Big[\eta_lp_l\Big]_{t_1}^{t_2} - \int_{t_1}^{t_2}\eta_l\dot p_l\,dt
$$

兩端固定，$\eta_l\left(t_1\right) = \eta_l\left(t_2\right) = 0$，所以邊界項是零。

**第 5 步：整理**，把 $\eta_l$ 和 $\xi_l$ 分別放在一起：

$$
0 = \int dt\left[\sum_l\eta_l\left(-\dot p_l - \frac{\partial H}{\partial q_l}\right) + \sum_l\xi_l\left(\dot q_l - \frac{\partial H}{\partial p_l}\right)\right]
$$

**第 6 步：每個括號都是零**。沒有限制條件，或有限制條件但用方法一時，$N$ 個 $\eta_l$ 和 $N$ 個 $\xi_l$ 全部獨立，所以 $2N$ 個括號各自等於零：

$$
\dot q_l = \frac{\partial H}{\partial p_l}, \qquad \dot p_l = -\frac{\partial H}{\partial q_l}, \qquad l = 1, \dots, N
$$

和第一種方法的結果相同。

> 【課本補充】課本 §7.11 把這個做法稱為**修正的哈密頓原則（modified Hamilton's Principle）**，Eq. (7.186)。

---

## 6. 有限制條件時怎麼辦

[▶ 51:38](https://youtu.be/J8CELt1MYpU?t=3098)

如果有 $M$ 組限制條件，而且用**方法二**，限制條件有兩種：

- **只和坐標有關**：$g_j\left(q_i\right) = 0$。九個例題全是這種，搬到哈密頓力學裡不用改。
- **也和速度有關**：$g_j\left(q_i, \dot q_i\right) = 0$。要先把 $\dot q$ 換成 $q$ 和 $p$，寫成 $g_j\left(q_i, p_i\right) = 0$。

老師說答案已經呼之欲出，留作**習題**。第一種（只和坐標有關）的答案在[第 44 集](44-hamiltonian-mechanics-examples.md#1-有限制條件的哈密頓方程)開頭公布，和下面推論的相同。

> 以下**不是逐字稿內容**，是依第 5 節第 5 步和[第 32 集](32-undetermined-multipliers-and-constraints.md)的不定乘子法推論的。
>
> 正確的解和變分後的解都要滿足 $g_j = 0$，所以把 $g_j\left(q + \alpha\eta, p + \alpha\xi\right) = 0$ 對 $\alpha$ 微分，得到
> $$\sum_l\left(\eta_l\frac{\partial g_j}{\partial q_l} + \xi_l\frac{\partial g_j}{\partial p_l}\right) = 0, \qquad j = 1, \dots, M$$
> 所以 $\eta_l$、$\xi_l$ 不再全部獨立。每一式乘上不定乘子 $\lambda_j\left(t\right)$，加進第 5 步的積分裡，再選 $\lambda_j$ 讓每個括號都是零：
> $$\dot q_l = \frac{\partial H}{\partial p_l} - \sum_{j=1}^{M}\lambda_j\frac{\partial g_j}{\partial p_l}, \qquad \dot p_l = -\frac{\partial H}{\partial q_l} + \sum_{j=1}^{M}\lambda_j\frac{\partial g_j}{\partial q_l}$$
> 再加上 $M$ 組限制條件 $g_j = 0$，剛好解 $2N + M$ 個未知函數。
>
> 如果 $g_j$ 只和坐標有關，$\frac{\partial g_j}{\partial p_l} = 0$，第一組方程就和原來一樣，只有第二組多出**限制力**那一項。

---

## 7. 一頁速查表

| 概念 / 主題 | 核心公式或結論 | 關鍵推導 / 物理意義 |
|---|---|---|
| 共軛動量 | $p_l \equiv \frac{\partial L}{\partial\dot q_l}$ | $q_l$ 是角度時，$p_l$ 是角動量 |
| 量綱 | $q_lp_l$ 的量綱永遠是角動量 | $L$ 的量綱是能量 |
| 哈密頓量 | $H \equiv \sum_l\dot q_lp_l - L$ | 要寫成 $q$、$p$ 的函數，不留 $\dot q$ |
| 哈密頓方程 | $\dot q_l = \frac{\partial H}{\partial p_l}$，$\dot p_l = -\frac{\partial H}{\partial q_l}$ | 比較 $dH$ 的係數，或對 $q$、$p$ 獨立變分 |
| 時間的偏微分 | $\frac{\partial H}{\partial t} = -\frac{\partial L}{\partial t}$ | 比較 $dt$ 的係數 |
| $H$ 守恆 | $\frac{dH}{dt} = \frac{\partial H}{\partial t} = -\frac{\partial L}{\partial t}$ | 代入哈密頓方程，兩項相消 |
| $H$ 是總能量 | $H = 2KE - \left(KE - U\right) = KE + U$ | 坐標轉換不含時間，且 $U$ 和速度無關 |
| 適用範圍 | 沒有限制條件，或用方法一 | 方法二要加上 $\lambda_j$ 的項 |

---

## 8. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 哈密頓方程等價於牛頓第二運動定律 | 第 43 集（14-3）：哈密頓力學和牛頓力學的對比 |
| 從 $L$ 求 $p_l$，再寫出 $H$ | 第 44 集（15-1）：哈密頓力學例題 |
| $L$ 不顯含時間，$H$ 就守恆 | 第 46 集（15-3）：對稱性與守恆律 |

---

## 附：本集一句話總結

> **由 $L$ 定義 $p_l$，再定義 $H$，就得到哈密頓方程；只要 $L$ 不顯含時間，$H$ 就守恆，而一般系統的 $H$ 就是總能量。**

---

*筆記依據林立教授「理論力學（一）」14-2 錄影逐字稿（whisper large-v3-turbo，53:21）、黑板影格與 `Thornton & Marion`（5th ed.）§7.9–§7.11 整理。*
