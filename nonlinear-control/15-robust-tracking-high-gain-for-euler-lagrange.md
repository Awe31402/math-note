---
course: 非線性控制系統（陽明交大機械系，程登湖，106 學年度）
episode: 15
lecture: Lec15（第九週 1/3）
date: Week 9 (1/3)
video: https://youtu.be/YNRZadesTKU
notes: 本集以投影片與黑板為主；UUB 定義見課本 `Khalil` 3rd ed. §4.8（p. 169）
---

# 第 15 集 · 第九週 (1/3)：參數未知的追蹤控制——高增益強健控制 [▶ 影片](https://youtu.be/YNRZadesTKU)

← 上一集：[14](14-euler-lagrange-tracking-control-with-exact-model-knowledge.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[16](16-high-frequency-and-adaptive-tracking-for-euler-lagrange.md) →

> **課程**：非線性控制系統（Nonlinear Control Systems），國立陽明交通大學（原交通大學 106 學年度）機械工程學系 — 第 15 集
> **講者**：程登湖教授
> **來源**：YouTube 錄影逐字稿（46:53，whisper large-v3-turbo，英語為主、少量中文）＋ 影片投影片／黑板畫面核對
> **標記說明**：
> - `【口頭】` 講者口頭補充，投影片沒有
> - `【課堂討論】` 老師在課堂上拋出的問題與說明
> - `【課本補充】` 指定課本 Khalil 3rd ed. 有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「Euler–Lagrange」聽成「organising system」，「filtered tracking error」聽成「filter tricking area／trickier layer／private signal」，「$e$（error）」聽成「air／inner」，「open-loop」聽成「open node／battery open-loop」，「Lyapunov function」聽成「labor／default／variable function」，「complete the square」聽成「completely the square」，「ND／NSD」聽成「empty／an S, D」，「UUB」聽成「UB／u, b」，「gains」聽成「GANs」，「scalar」聽成「scatter」。以下正文均已依投影片與黑板還原。

> 系統和上一集一樣是 $m\ddot{q} + mgl\sin\left(q\right) = \tau$，目標一樣是讓 $q$ 跟上 $q_d$，但這次 **$m$ 和 $l$ 未知**，上一集的控制器寫不出來。做法是 $\tau = kr + V_R$：$kr$ 是回授，$V_R = k_3c_1^2r$ 是專門對付不確定性的強健項。經過「展開 → 消交叉項 → 分好壞項 → 取上界 → 配方」，得到 $\dot{V} \le -k_2r^2 - \alpha^3me^2 + \frac{1}{4k_3}$，結論是 **UUB**：誤差不一定到零，但加大 $k_3$ 就能縮小。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 回顧與新問題](#1-回顧與新問題)
- [2. 高增益設計](#2-高增益設計)
  - [2.1 控制器與開迴路誤差動態](#21-控制器與開迴路誤差動態)
  - [2.2 選 Lyapunov 函數](#22-選-lyapunov-函數)
  - [2.3 展開並消掉交叉項](#23-展開並消掉交叉項)
  - [2.4 為什麼不能直接消掉未知項？](#24-為什麼不能直接消掉未知項)
  - [2.5 取上界：絕對值不能忘](#25-取上界絕對值不能忘)
  - [2.6 分好項與壞項](#26-分好項與壞項)
  - [2.7 設計強健項並配方](#27-設計強健項並配方)
- [3. 最終界有多大？](#3-最終界有多大)
- [4. 一頁速查表](#4-一頁速查表)
- [5. 與後續集數的連結](#5-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本 |
|---|---|---|
| 回顧：已知模型的設計 | [▶ 00:38](https://youtu.be/YNRZadesTKU?t=38) | — |
| 新問題：$m$、$l$ 未知 | [▶ 04:42](https://youtu.be/YNRZadesTKU?t=282) | — |
| $V$ 的選擇與展開 | [▶ 07:21](https://youtu.be/YNRZadesTKU?t=441) | — |
| 為什麼不能消掉未知項；取上界 | [▶ 18:26](https://youtu.be/YNRZadesTKU?t=1106) | — |
| 強健項與配方 | [▶ 27:41](https://youtu.be/YNRZadesTKU?t=1661) | — |
| 最終界與物理意義 | [▶ 35:04](https://youtu.be/YNRZadesTKU?t=2104) | `Khalil` Def. 4.6（p. 169，UUB） |

---

## 1. 回顧與新問題

[▶ 00:38](https://youtu.be/YNRZadesTKU?t=38) [第 14 集](14-euler-lagrange-tracking-control-with-exact-model-knowledge.md)假設 $m, l$ 已知，用

$$
\tau = m\left(\ddot{q}_d + gl\sin\left(q\right) + \alpha\dot{e} + kr\right), \qquad e = q_d - q, \quad r = \dot{e} + \alpha e
$$

把所有多餘的項消掉，得到 $r \to 0$，進而 $e \to 0$。

[▶ 04:42](https://youtu.be/YNRZadesTKU?t=282) 現在 **$m$ 和 $l$ 未知**。上面的控制器裡有 $m$ 和 $l$，程式寫不出來，必須重新設計。

- **假設**：$q, \dot{q}$ 可量測；$q_d, \dot{q}_d, \ddot{q}_d$ 已知且有界。
- **目標**：至少讓 $e$ 有界（$e \in L_\infty$），而且夠小；能到零當然更好。

【口頭】追蹤誤差很小但不是零，在實務上也可以接受。

---

## 2. 高增益設計

### 2.1 控制器與開迴路誤差動態

[▶ 08:43](https://youtu.be/YNRZadesTKU?t=523) 控制器分成兩部分：

$$
\tau = \underbrace{kr}_{\text{回授}} + \underbrace{V_R}_{\text{強健項，之後設計}}
$$

因為 $\dot{r} = \ddot{e} + \alpha\dot{e} = \ddot{q}_d - \ddot{q} + \alpha\dot{e}$，兩邊乘 $m$，再代入 $m\ddot{q} = \tau - mgl\sin\left(q\right)$：

$$
\boxed{m\dot{r} = m\ddot{q}_d + mgl\sin\left(q\right) + \alpha m\dot{e} - \tau}
$$

> ⚠️ 黑板更正：黑板把開迴路寫成 $\ddot{q} = -gl\sin\left(q\right) + \tau$，最後一項漏了除以 $m$，應為 $\tau/m$。投影片用 $m\dot{r}$ 的形式，沒有這個問題。

### 2.2 選 Lyapunov 函數

[▶ 09:21](https://youtu.be/YNRZadesTKU?t=561)

$$
V\left(e, r\right) = \frac{1}{2}mr^2 + \frac{1}{2}\alpha^2me^2
$$

- **為什麼放 $e$ 和 $r$，不放 $q$？** 放進 $V$ 的訊號，最後會被證明變小。我們要的是誤差變小，不是 $q$ 變小；放 $q$ 就變成調節問題了。
- **為什麼係數是 $\alpha^2$？** 投影片說明：為了讓後面（步驟 7）的交叉項剛好消掉。

求導：

$$
\dot{V} = rm\dot{r} + \alpha^2me\dot{e}
$$

【口頭】[▶ 11:28](https://youtu.be/YNRZadesTKU?t=688) 表面上看不到 $\ddot{q}$，好像沒辦法代入控制輸入。其實它藏在 $\dot{r}$ 裡：$\dot{r} = \ddot{e} + \alpha\dot{e}$，$\ddot{e}$ 裡有 $\ddot{q}$。**微分過的訊號，就是代入動態的機會。**

### 2.3 展開並消掉交叉項

[▶ 14:30](https://youtu.be/YNRZadesTKU?t=870) 代入 §2.1 的誤差動態：

$$
\dot{V} = r\left[m\ddot{q}_d + mgl\sin\left(q\right) + \alpha m\dot{e} - \tau\right] + \alpha^2me\dot{e}
$$

**關鍵一步**：把 $\dot{e}$ 換成 $r - \alpha e$（由 $r$ 的定義）。這樣所有項都用 $r$ 和 $e$ 表示：

$$
\begin{aligned}
\dot{V} &= r\left[m\ddot{q}_d + mgl\sin\left(q\right) + \alpha m\left(r - \alpha e\right) - \tau\right] + \alpha^2me\left(r - \alpha e\right) \\
&= r\left(m\ddot{q}_d + mgl\sin\left(q\right)\right) + \alpha mr^2 \underbrace{- \alpha^2mer + \alpha^2mer}_{= 0} - r\left(kr + V_R\right) - \alpha^3me^2
\end{aligned}
$$

兩個交叉項 $\alpha^2mer$ 一正一負，剛好消掉。【口頭】不展開 $\dot{e}$，就看不出它們可以互相抵消。

### 2.4 為什麼不能直接消掉未知項？

【課堂討論】[▶ 18:26](https://youtu.be/YNRZadesTKU?t=1106) 老師問：能不能在控制器裡加一項 $m\ddot{q}_d + mgl\sin\left(q\right)$，把它直接消掉？

$\dot{V}$ 看起來會很漂亮，但**不行**。問題不在分析，而在**控制器做不出來**：$m$ 和 $l$ 未知，沒辦法寫進程式。

> **控制器裡的每一項都必須已知或可量測。**

所以改用強健項 $V_R$ 來處理不確定性。

### 2.5 取上界：絕對值不能忘

[▶ 17:11](https://youtu.be/YNRZadesTKU?t=1031) $\ddot{q}_d$ 有界，$\left|\sin\left(q\right)\right| \le 1$，所以存在常數 $c_1 > 0$：

$$
\left|m\ddot{q}_d + mgl\sin\left(q\right)\right| \le c_1
$$

【課堂討論】[▶ 23:20](https://youtu.be/YNRZadesTKU?t=1400) 可以寫 $r\left(m\ddot{q}_d + mgl\sin\left(q\right)\right) \le rc_1$ 嗎？**不行。** 若 $r$ 和括號都是負的，左邊是正的，右邊 $rc_1$ 卻是負的。正確寫法要取絕對值：

$$
r\left(m\ddot{q}_d + mgl\sin\left(q\right)\right) \le c_1\left|r\right|
$$

> 以下**不是逐字稿內容**，是推論的：$c_1$ 要放進控制器，所以必須算得出來。$m, l$ 雖然未知，但要知道它們的上界 $\bar{m}, \bar{l}$，就可以取 $c_1 = \bar{m}\left(\max\left|\ddot{q}_d\right| + g\bar{l}\right)$。

### 2.6 分好項與壞項

[▶ 25:28](https://youtu.be/YNRZadesTKU?t=1528)

$$
\dot{V} \le c_1\left|r\right| - \left(k - \alpha m\right)r^2 - rV_R - \alpha^3me^2
$$

| 項 | 好或壞 |
|---|---|
| $-\alpha^3me^2$ | 好 |
| $-\left(k - \alpha m\right)r^2$ | 只要 $k > \alpha m$ 就是好的 |
| $c_1\left\lvert r \right\rvert$ | 壞，永遠不是負的，要靠 $V_R$ 處理 |

【口頭】[▶ 26:38](https://youtu.be/YNRZadesTKU?t=1598) $m$ 未知，怎麼保證 $k > \alpha m$？通常可以估計大概的質量。例如估計連桿約 10 公斤，就取 $k = 15\alpha$；不行再加到 $20\alpha$。

令 $k_2 = k - \alpha m > 0$。

### 2.7 設計強健項並配方

[▶ 27:41](https://youtu.be/YNRZadesTKU?t=1661)

$$
\boxed{V_R = k_3c_1^2r} \qquad\Longrightarrow\qquad \tau = kr + k_3c_1^2r
$$

$k_3c_1^2$ 是常數，所以 $V_R$ 和回授項 $kr$ 長得一樣，但功能不同：$V_R$ 是用來壓住 $c_1\left|r\right|$ 的。

[▶ 29:15](https://youtu.be/YNRZadesTKU?t=1755) 對 $-k_3c_1^2r^2 + c_1\left|r\right|$ 配方。用公式 $-ay^2 + by = -a\left(y - \frac{b}{2a}\right)^2 + \frac{b^2}{4a}$，取 $a = k_3c_1^2$、$b = c_1$、$y = \left|r\right|$：

$$
-k_3c_1^2r^2 + c_1\left|r\right| = -k_3c_1^2\left(\left|r\right| - \frac{1}{2k_3c_1}\right)^2 + \frac{c_1^2}{4k_3c_1^2} \le \frac{1}{4k_3}
$$

這就是 $V_R$ 要用 $c_1^2$ 的原因：配方後的常數剛好把 $c_1^2$ **約掉**，只剩 $\frac{1}{4k_3}$。於是

$$
\boxed{\dot{V} \le -k_2r^2 - \alpha^3me^2 + \frac{1}{4k_3}}
$$

前兩項是 ND，但多了一個正的常數，所以結論是 **UUB**。

> ⚠️ 黑板更正：黑板（影格 `15/02055.jpg` 前後）的配方寫成 $-\left(y - \frac{b}{2a}\right)^2 + \frac{b^2}{4a}$，平方項前面漏了係數 $a$。這一項最後取上界為零，所以不影響結果。

---

## 3. 最終界有多大？

[▶ 35:04](https://youtu.be/YNRZadesTKU?t=2104) 老師畫出 $q$、$\left|e\right|$、$V$ 對時間的圖：$q$ 從 $q\left(0\right)$ 開始，慢慢靠近 $q_d$，但不一定完全重合；$V$ 從 $V\left(0\right)$ 下降，最後停在一個小範圍內。

要算這個範圍，令 $\dot{V}$ 的上界為零。但有 $r$ 和 $e$ 兩個未知數，只有一條式子，解不出來。所以把它們**合成一個向量**（[▶ 41:29](https://youtu.be/YNRZadesTKU?t=2489)）：

$$
z = \begin{bmatrix} e \\ r \end{bmatrix}, \qquad \left\|z\right\|^2 = e^2 + r^2
$$

兩個係數取較小的那個（因為前面是負號，取小的才是上界）：

$$
\dot{V} \le -\min\left(k_2, \alpha^3m\right)\left\|z\right\|^2 + \frac{1}{4k_3}
$$

令右邊為零：

$$
\boxed{\left\|z\right\| = \sqrt{\frac{1}{4k_3\min\left(k_2, \alpha^3m\right)}}}
$$

**物理意義**（[▶ 44:43](https://youtu.be/YNRZadesTKU?t=2683)）：$k_3$ 越大，這個值越小，$q$ 就越靠近 $q_d$。

> ⚠️ 黑板更正：黑板一度把 $\min\left(\cdot\right)$ 寫在分子（影格 `15/02580.jpg`），之後老師改到分母（影格 `15/02655.jpg`）。以分母為準。

> 以下**不是逐字稿內容**，是推論的：
> 1. **這個值不完全等於最終界**。它是「$\dot{V}$ 開始不能保證為負」的半徑。真正的最終界還要考慮 $V$ 的等高線是橢圓，不是圓。因為
>    $$
>    \frac{m}{2}\min\left(1, \alpha^2\right)\left\|z\right\|^2 \le V \le \frac{m}{2}\max\left(1, \alpha^2\right)\left\|z\right\|^2
>    $$
>    所以最終界要再乘上 $\max\left(\alpha, 1/\alpha\right)$。$\alpha = 1$ 時兩者相同。
> 2. **只加大 $k_3$ 就好嗎？** 控制器的增益是 $k + k_3c_1^2$，$k_3$ 越大，控制量也越大，並會放大量測雜訊。這是精度和控制量的取捨。
> 3. **數值檢查**：$m = 2$、$l = 0.5$、$\alpha = 1$、$k = 15$、$q_d = \sin t$，用上界 $\bar{m} = 3$、$\bar{l} = 0.6$ 得 $c_1 \approx 20.7$。模擬 60 秒，看最後 10 秒：
>
> | $k_3$ | 模擬的最大 $\lVert z \rVert$ | 公式的值 |
> |---|---|---|
> | $0.05$ | $0.189$ | $1.58$ |
> | $0.5$ | $0.032$ | $0.5$ |
>
> 公式是保守的（最壞情況），但趨勢一致：$k_3$ 變大，誤差變小。

> 【課堂討論】[▶ 45:54](https://youtu.be/YNRZadesTKU?t=2754) 如果 $m$ 可以量測呢？那就回到第 14 集精確模型的情況，控制器會簡單得多。

---

## 4. 一頁速查表

| 步驟 | 式子 | 關鍵一步 |
|---|---|---|
| 誤差動態 | $m\dot{r} = m\ddot{q}_d + mgl\sin\left(q\right) + \alpha m\dot{e} - \tau$ | $\dot{r}$ 裡藏著 $\ddot{q}$，可以代入 $\tau$ |
| Lyapunov 函數 | $V = \frac{1}{2}mr^2 + \frac{1}{2}\alpha^2me^2$ | $\alpha^2$ 是為了消交叉項 |
| 展開 | $\dot{e} = r - \alpha e$ | 全部換成 $r$ 和 $e$ |
| 取上界 | $r\left(\cdots\right) \le c_1\lvert r \rvert$ | $r$ 可正可負，一定要加絕對值 |
| 增益條件 | $k > \alpha m$ | 用質量的估計上界來選 $k$ |
| 強健項 | $V_R = k_3c_1^2r$ | 用 $c_1^2$，配方後才會約掉 |
| 結果 | $\dot{V} \le -k_2r^2 - \alpha^3me^2 + \dfrac{1}{4k_3}$ | 多了正的常數 → UUB |
| 半徑 | $\lVert z \rVert = \sqrt{\dfrac{1}{4k_3\min\left(k_2, \alpha^3m\right)}}$ | 合成 $z = \left[e, r\right]^T$，係數取較小者 |

---

## 5. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 同一個系統，$V_R$ 改用 $k_3\operatorname{sgn}\left(r\right)$ | [第 16 集](16-high-frequency-and-adaptive-tracking-for-euler-lagrange.md) §1：高頻控制 |
| 「未知項不能放進控制器」 | [第 16 集](16-high-frequency-and-adaptive-tracking-for-euler-lagrange.md) §2：適應控制改放估計值 |
| 合成向量 $z$、取最小係數 | 之後的 UUB 分析 |

---

## 附：本集一句話總結

> **$m$、$l$ 未知就不能直接消掉，只能取上界 $c_1$，再用 $V_R = k_3c_1^2r$ 壓住；配方後剩下 $\frac{1}{4k_3}$，所以誤差是 UUB，$k_3$ 越大誤差越小。**

---

*筆記依據程登湖教授「非線性控制系統」Lec15 第九週 (1/3) 錄影逐字稿（whisper large-v3-turbo，46:53）與影片投影片／黑板畫面整理。*
