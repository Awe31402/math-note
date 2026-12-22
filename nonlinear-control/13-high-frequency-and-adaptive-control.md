---
course: 非線性控制系統（陽明交大機械系，程登湖，106 學年度）
episode: 13
lecture: Lec13（第八週）
date: Week 8
video: https://youtu.be/Kvqq1pbPUrE
notes: 課本 `Khalil` 3rd ed. §4.8（pp. 168–169）、§8.3（pp. 323–324）
---

# 第 13 集 · 第八週：高增益的最終界、高頻控制器與適應控制 [▶ 影片](https://youtu.be/Kvqq1pbPUrE)

← 上一集：[12](12-feedback-linearization-and-high-gain-control.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[14](14-euler-lagrange-tracking-control-with-exact-model-knowledge.md) →

> **課程**：非線性控制系統（Nonlinear Control Systems），國立陽明交通大學（原交通大學 106 學年度）機械工程學系 — 第 13 集
> **講者**：程登湖教授
> **來源**：YouTube 錄影逐字稿（47:37，whisper large-v3-turbo，英語為主）＋ 影片投影片／黑板畫面核對 ＋ 課本 `Khalil` 3rd ed. §4.8、§8.3
> **標記說明**：
> - `【口頭】` 講者口頭補充，投影片沒有
> - `【課本補充】` 指定課本 Khalil 3rd ed. 有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正
> - `⚠️ 待確認` 無法從影片確定，列在文末清單

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「$\operatorname{sgn}\left(x\right)$」聽成「sin x／sine function」（**本集最容易誤會的一處**，黑板與投影片寫的都是 $\operatorname{sgn}$），「sliding mode」聽成「sliding more／SDMO」，「$\tilde\theta$」聽成「theta theta／c-tilt／c dot tilde」，「$\hat\theta$」聽成「c hat」，「asymptotically stable」聽成「syntactically／synthetic／entirely stable」，「Barbalat's lemma」聽成「Barbara's demise」，「linearly parameterized」聽成「nearly parameterized／parallelizable」，「feedback linearization」聽成「V-bank linearization」，「closed-loop」聽成「cross-loop」，「high frequency control」聽成「hydrogen control」，「complete the square」聽成「completely square」，「Lyapunov function」聽成「neural function／double function」。以下正文均已依投影片與黑板還原。

> 整集只用一個系統 $\dot{x} = \theta\sin^2\left(t\right) + u$，其中 $\theta$ 是**未知常數**。先用**配方法**算出上一集高增益控制器的**最終界**；再把強健項換成 $-k_2\operatorname{sgn}\left(x\right)$，得到能收斂到零的**高頻控制器**，代價是控制訊號高速切換；最後介紹**適應控制**：用估計值 $\hat\theta$ 取代 $\theta$，由 Lyapunov 分析倒推更新律，再用 **Barbalat 引理**證明 $x \to 0$。結尾比較四種控制器。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 高增益控制器的最終界](#1-高增益控制器的最終界)
  - [1.1 回顧與兩個重點](#11-回顧與兩個重點)
  - [1.2 用配方法求最終界](#12-用配方法求最終界)
- [2. 高頻控制器（High Frequency Controller）](#2-高頻控制器high-frequency-controller)
  - [2.1 為什麼叫「高頻」？](#21-為什麼叫高頻)
  - [2.2 閉迴路右邊不連續](#22-閉迴路右邊不連續)
  - [2.3 穩定性分析](#23-穩定性分析)
  - [2.4 和高增益差在哪裡？](#24-和高增益差在哪裡)
- [3. 適應控制（Adaptive Control）](#3-適應控制adaptive-control)
  - [3.1 前提：線性參數化](#31-前提線性參數化)
  - [3.2 控制器與閉迴路](#32-控制器與閉迴路)
  - [3.3 選 Lyapunov 函數、設計更新律](#33-選-lyapunov-函數設計更新律)
  - [3.4 只得到 NSD：能說什麼？](#34-只得到-nsd能說什麼)
  - [3.5 訊號追蹤與 Barbalat 引理](#35-訊號追蹤與-barbalat-引理)
  - [3.6 適應控制的好處](#36-適應控制的好處)
- [4. 四種控制器的比較](#4-四種控制器的比較)
- [5. 一頁速查表](#5-一頁速查表)
- [6. 與後續集數的連結](#6-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本 |
|---|---|---|
| 高增益控制器：用配方法求最終界 | [▶ 00:00](https://youtu.be/Kvqq1pbPUrE?t=0) | `Khalil` §4.8（pp. 168–169，UUB） |
| 高頻控制器 $-k_2\operatorname{sgn}\left(x\right)$ | [▶ 12:37](https://youtu.be/Kvqq1pbPUrE?t=757) | — |
| 線性參數化 | [▶ 23:16](https://youtu.be/Kvqq1pbPUrE?t=1396) | — |
| 適應控制：控制器、更新律 | [▶ 26:04](https://youtu.be/Kvqq1pbPUrE?t=1564) | — |
| 用 Barbalat 引理證明 $x \to 0$ | [▶ 32:40](https://youtu.be/Kvqq1pbPUrE?t=1960) | `Khalil` §8.3 Lemma 8.2（p. 323） |
| 四種控制器比較 | [▶ 44:24](https://youtu.be/Kvqq1pbPUrE?t=2664) | — |

---

## 1. 高增益控制器的最終界

### 1.1 回顧與兩個重點

[▶ 00:35](https://youtu.be/Kvqq1pbPUrE?t=35) 系統與控制器和[第 12 集](12-feedback-linearization-and-high-gain-control.md)相同：

$$
\dot{x} = \theta\sin^2\left(t\right) + u, \qquad \left|\theta\right| < c, \qquad u = -kx + v_R, \qquad v_R = -k_2x
$$

【口頭】其實 $u = -\left(k + k_2\right)x$，可以合成一個增益。拆成兩項，是為了看清楚 $k_2$ 的作用。

取 $V = \frac{1}{2}x^2$，上一集得到

$$
\dot{V} \le -kx^2 - \left(k_2\left|x\right| - c\right)\left|x\right|
$$

所以 $k_2\left|x\right| - c > 0$ 時，$\dot{V} \le -kx^2$。但 $x$ 越來越小，這個條件遲早不成立。

投影片的兩個重點（[▶ 01:47](https://youtu.be/Kvqq1pbPUrE?t=107)）：

- 參數的不確定性越大（$c$ 越大），UUB 誤差越大；
- 加大控制增益，可以縮小 UUB 誤差。

### 1.2 用配方法求最終界

[▶ 04:03](https://youtu.be/Kvqq1pbPUrE?t=243) 這次換一個做法，不取絕對值，改用**配方法**（complete the square）：

$$
-ax^2 + bx = -a\left(x - \frac{b}{2a}\right)^2 + \frac{b^2}{4a}
$$

**第一步**：展開 $\dot{V}$，對後兩項配方（$a = k_2$，$b = \theta\sin^2\left(t\right)$）：

$$
\begin{aligned}
\dot{V} &= x\left(\theta\sin^2\left(t\right) - kx - k_2x\right) \\
&= -kx^2 \underbrace{- k_2x^2 + \theta\sin^2\left(t\right)x}_{\text{配方}} \\
&= -kx^2 - k_2\left(x - \frac{\theta\sin^2\left(t\right)}{2k_2}\right)^2 + \frac{\theta^2\sin^4\left(t\right)}{4k_2}
\end{aligned}
$$

**第二步**（[▶ 05:18](https://youtu.be/Kvqq1pbPUrE?t=318)）：平方項 $\le 0$，直接丟掉；再用 $\sin^4\left(t\right) \le 1$、$\theta^2 \le c^2$：

$$
\dot{V} \le -kx^2 + \frac{\theta^2\sin^4\left(t\right)}{4k_2} \le -kx^2 + \frac{c^2}{4k_2}
$$

**第三步**（[▶ 06:52](https://youtu.be/Kvqq1pbPUrE?t=412)）：令右邊為零，解出 $\left|x\right|$：

$$
-kx^2 + \frac{c^2}{4k_2} = 0 \quad\Longrightarrow\quad \boxed{\left|x\right| = \frac{c}{2}\sqrt{\frac{1}{kk_2}}}
$$

這就是最終界的估計值。$k$ 或 $k_2$ 變大，它就變小，狀態可以任意靠近原點（[▶ 08:04](https://youtu.be/Kvqq1pbPUrE?t=484)）。

> 【口頭】[▶ 11:01](https://youtu.be/Kvqq1pbPUrE?t=661) 等號的地方沒有「最壞情況」；一出現不等號，就代表取了上界，也就是在處理最壞情況。

> 以下**不是逐字稿內容**，是推論的：
> 1. **和上一集的界比較**：上一集得到 $c/\left(k + k_2\right)$。由算幾不等式 $k + k_2 \ge 2\sqrt{kk_2}$，得
>    $$
>    \frac{c}{k + k_2} \le \frac{c}{2\sqrt{kk_2}}
>    $$
>    所以上一集的界更緊（$k = k_2$ 時相等）。兩個都對，只是配方法丟掉了一個負項。配方法的好處是右邊只剩 $x^2$ 和常數，之後處理複雜系統時很方便。
> 2. **「$V$ 會收斂到常數」要小心**（[▶ 03:27](https://youtu.be/Kvqq1pbPUrE?t=207)）：令上界為零，算出的是一個**範圍**的邊界。狀態最後會待在（稍大於）這個範圍內，但仍會隨 $\sin^2\left(t\right)$ 擺動，不一定停在一個常數。
> 3. **數值檢查**：取 $\theta = 2$、$c = 2.5$、$k = 1$、$k_2 = 4$、$x\left(0\right) = 3$ 模擬，$t > 50$ 後 $\left|x\right|$ 最大約 $0.386$，小於兩個界 $0.5$ 與 $0.625$。

---

## 2. 高頻控制器（High Frequency Controller）

[▶ 12:37](https://youtu.be/Kvqq1pbPUrE?t=757) 系統不變，架構也不變，只換強健項 $v_R$：

| 控制器 | $u$ |
|---|---|
| 高增益 | $-kx - k_2x$ |
| 高頻 | $-kx - k_2\operatorname{sgn}\left(x\right)$ |

$$
\operatorname{sgn}\left(x\right) = \begin{cases} 1, & x > 0 \\ 0, & x = 0 \\ -1, & x < 0 \end{cases}
$$

### 2.1 為什麼叫「高頻」？

[▶ 14:33](https://youtu.be/Kvqq1pbPUrE?t=873) 目標是把 $x$ 帶到零。在零附近，$x$ 稍微偏右就是 $1$，稍微偏左就是 $-1$。所以越靠近原點，控制訊號切換得越快。

有名的**滑動模式控制（sliding mode control, SMC）**用的就是類似結構。

- **優點**：能讓 $x$ 收斂到零（漸近穩定）。
- **缺點**：高頻切換會傷害機械系統。

【口頭】[▶ 15:43](https://youtu.be/Kvqq1pbPUrE?t=943) 以馬達為例，輸入是電壓。電壓高速來回切換時，馬達幾乎不動，只在很小的範圍內抖動；能量變成熱散掉，馬達可能因此損壞。滑動模式控制有許多改良版本，就是為了處理這個問題。

### 2.2 閉迴路右邊不連續

[▶ 16:58](https://youtu.be/Kvqq1pbPUrE?t=1018) 代入控制器後：

$$
\dot{x} = \theta\sin^2\left(t\right) - kx - k_2\operatorname{sgn}\left(x\right)
$$

[第 5 集](05-limit-cycles-lipschitz-existence-uniqueness-and-stability.md)的存在性與唯一性定理要求右邊對 $x$ 連續（甚至 Lipschitz），但 $\operatorname{sgn}\left(x\right)$ 在 $x = 0$ 不連續。老師的說法是：數學上這個解有問題；物理上沒有真正的 $\operatorname{sgn}$，因為不可能以無限高的頻率切換。

> 以下**不是逐字稿內容**，是補充的：嚴格說，是「**一般的存在定理用不上**」，不等於「解一定不存在」。常見的處理是採用 **Filippov 解**：在不連續點，允許 $\dot{x}$ 取左右兩側值之間的任何值。這樣 $k_2 \ge c$ 時，$x$ 到零後就能一直留在零。

### 2.3 穩定性分析

[▶ 18:08](https://youtu.be/Kvqq1pbPUrE?t=1088) 一樣取 $V = \frac{1}{2}x^2$。關鍵是

$$
x\operatorname{sgn}\left(x\right) = \left|x\right|
$$

於是

$$
\begin{aligned}
\dot{V} &= x\left(\theta\sin^2\left(t\right) - kx - k_2\operatorname{sgn}\left(x\right)\right) \\
&\le -kx^2 + \left|x\right|\left|\sin^2\left(t\right)\right|\left|\theta\right| - k_2\left|x\right| \\
&\le -kx^2 + c\left|x\right| - k_2\left|x\right| \\
&= -kx^2 - \left(k_2 - c\right)\left|x\right|
\end{aligned}
$$

只要 $k_2 > c$，後面那項就不會是正的，$\dot{V}$ 是 **ND**。投影片結論：**增益大於不確定性的上界，高頻控制器就保證 GAS（或 GES）**。

> 以下**不是逐字稿內容**，是推論的：
> 1. **為什麼可以說 GES**：$\dot{V} \le -kx^2 = -2kV$，所以 $\left|x\left(t\right)\right| \le \left|x\left(t_0\right)\right|e^{-k\left(t - t_0\right)}$。
> 2. **其實有限時間就到零**：$x \ne 0$ 時 $\dfrac{d}{dt}\left|x\right| \le -\left(k_2 - c\right)$，所以最多花 $\left|x\left(t_0\right)\right|/\left(k_2 - c\right)$ 就到零。用 §1.2 的數字模擬，約 $0.59$ 秒到達，小於上限 $2$ 秒。

### 2.4 和高增益差在哪裡？

[▶ 20:33](https://youtu.be/Kvqq1pbPUrE?t=1233)

| | $\dot{V}$ 的上界 | 能不能合併？ |
|---|---|---|
| 高增益 | $-kx^2 - k_2x^2 + c\lvert x \rvert$ | 一個是 $x^2$、一個是 $\lvert x \rvert$，不能直接合併；配方後多出正的常數 → **UUB** |
| 高頻 | $-kx^2 - k_2\lvert x \rvert + c\lvert x \rvert$ | 都是 $\lvert x \rvert$，合併成 $-\left(k_2 - c\right)\lvert x \rvert$，沒有多餘常數 → **GES** |

原因：$\dot{V}$ 的括號外有一個 $x$。$x \cdot x = x^2$，在零附近太小，壓不住 $c\left|x\right|$；$x \cdot \operatorname{sgn}\left(x\right) = \left|x\right|$ 和不確定項同階，就壓得住。

---

## 3. 適應控制（Adaptive Control）

### 3.1 前提：線性參數化

[▶ 23:16](https://youtu.be/Kvqq1pbPUrE?t=1396) 適應控制要求系統是**線性參數化（linearly parameterized, LP）**：未知參數可以線性地提出來，寫成「未知 × 已知」。

| | 系統 | 說明 |
|---|---|---|
| LP | $\dot{x} = \theta\sin^2\left(t\right) + u$ | $\theta$ 未知，$\sin^2\left(t\right)$ 已知，可以分開 |
| 不是 LP | $\dot{x} = \sin^2\left(\theta t\right) + u$ | $\theta$ 包在 $\sin$ 裡，提不出來 |

注意：「線性」是指對**參數** $\theta$ 線性，不是對狀態 $x$ 線性。

### 3.2 控制器與閉迴路

[▶ 24:26](https://youtu.be/Kvqq1pbPUrE?t=1466) 投影片用兩個問題引入：

1. **$\theta$ 已知？** 用回授線性化：$u = -\theta\sin^2\left(t\right) - kx$，得到 $\dot{x} = -kx$。
2. **$\theta$ 未知，又想要漸近穩定，但不想用高頻控制？** 用適應控制器，把 $\theta$ 換成估計值 $\hat\theta$：

$$
u = -\hat\theta\sin^2\left(t\right) - kx
$$

因為未知的東西不能寫進控制器。$\hat\theta$ 會隨時間改變，它的動態（**更新律**）也要自己設計，所以適應控制有兩部分：控制器和參數估計。

定義估計誤差 $\tilde\theta = \theta - \hat\theta$，閉迴路為

$$
\dot{x} = \left(\theta - \hat\theta\right)\sin^2\left(t\right) - kx = \tilde\theta\sin^2\left(t\right) - kx
$$

### 3.3 選 Lyapunov 函數、設計更新律

[▶ 27:05](https://youtu.be/Kvqq1pbPUrE?t=1625) 有兩個選擇：

- 選項 1：$V = \frac{1}{2}x^2$
- 選項 2：$V = \frac{1}{2}x^2 + \frac{1}{2}\tilde\theta^2$ ← **用這個**

> 以下**不是逐字稿內容**，是推論的：選項 1 會得到 $\dot{V} = -kx^2 + \tilde\theta x\sin^2\left(t\right)$。後面那項正負不明，又沒有東西可以消掉它。選項 2 多了 $\tilde\theta\dot{\tilde\theta}$，而 $\dot{\hat\theta}$ 是我們能設計的，剛好拿來消。

因為 $\theta$ 是常數，$\dot\theta = 0$（[▶ 28:13](https://youtu.be/Kvqq1pbPUrE?t=1693)）：

$$
\dot{\tilde\theta} = \dot\theta - \dot{\hat\theta} = -\dot{\hat\theta}
$$

對 $V$ 求導：

$$
\begin{aligned}
\dot{V} &= x\dot{x} + \tilde\theta\dot{\tilde\theta} \\
&= x\left(\tilde\theta\sin^2\left(t\right) - kx\right) - \tilde\theta\dot{\hat\theta} \\
&= -kx^2 + \tilde\theta\left(x\sin^2\left(t\right) - \dot{\hat\theta}\right)
\end{aligned}
$$

要讓括號為零，就選**更新律**（adaptive law，[▶ 29:15](https://youtu.be/Kvqq1pbPUrE?t=1755)）：

$$
\boxed{\dot{\hat\theta} = x\sin^2\left(t\right)} \quad\Longrightarrow\quad \dot{V} = -kx^2
$$

更新律裡只有 $x$ 和 $t$，都是已知的，所以做得出來。**更新律不是猜的，是從 $\dot{V}$ 倒推的。**

### 3.4 只得到 NSD：能說什麼？

[▶ 29:47](https://youtu.be/Kvqq1pbPUrE?t=1787) $V$ 有兩個變數 $x$、$\tilde\theta$，但 $\dot{V} = -kx^2$ 裡沒有 $\tilde\theta$。

- $x = 0$、$\tilde\theta \ne 0$ 時 $\dot{V} = 0$，所以是 **NSD**，不是 ND。
- 目前只能說**全域穩定**（投影片：Globally stable），不能說漸近穩定。
- 閉迴路含有 $\sin^2\left(t\right)$，是**非自治**系統，**不能用 LaSalle**（[第 9 集](09-invariant-set-lasalle-and-radially-unbounded.md)）。

所以改用 **Barbalat 引理**（[第 11 集](11-uub-and-barbalat-lemma.md)）。

### 3.5 訊號追蹤與 Barbalat 引理

投影片把這一步叫 **signal chasing**：從 $V$ 出發，一個一個確認訊號有界。這和第 11 集 §3.3 是同一個例子，這次連控制輸入 $u$ 也一起檢查。

**步驟 1：所有訊號有界**（[▶ 33:13](https://youtu.be/Kvqq1pbPUrE?t=1993)）

$\dot{V} \le 0$，所以 $V\left(t\right) \le V\left(0\right)$，$V \in L_\infty$。接著：

$$
V \in L_\infty \;\Rightarrow\; x,\ \tilde\theta \in L_\infty \;\Rightarrow\; \hat\theta = \theta - \tilde\theta \in L_\infty \;\Rightarrow\; u = -\hat\theta\sin^2\left(t\right) - kx \in L_\infty
$$

【口頭】[▶ 37:41](https://youtu.be/Kvqq1pbPUrE?t=2261) $u$ 有界很重要：只要初始條件有界，不管軌跡怎麼走，控制輸入都不會變成無限大，硬體是安全的。

**步驟 2：$x$ 一致連續**（[▶ 38:14](https://youtu.be/Kvqq1pbPUrE?t=2294)）

$\dot{x} = \tilde\theta\sin^2\left(t\right) - kx$ 的每一項都有界，所以 $\dot{x} \in L_\infty$，因此 $x$ 一致連續（U.C.）。

**步驟 3：$x \in L_2$**（[▶ 39:23](https://youtu.be/Kvqq1pbPUrE?t=2363)）

兩邊積分：

$$
V\left(t\right) - V\left(0\right) = -k\int_0^t x^2\left(\tau\right)d\tau
\quad\Longrightarrow\quad
\int_0^t x^2\left(\tau\right)d\tau = \frac{V\left(0\right) - V\left(t\right)}{k} \le \frac{V\left(0\right)}{k}
$$

右邊有限，所以 $x \in L_2$。

**結論**（[▶ 41:34](https://youtu.be/Kvqq1pbPUrE?t=2494)）：$x \in L_2 \cap L_\infty$ 且 $\dot{x} \in L_\infty$，由 Barbalat 引理得

$$
\lim_{t \to \infty}x\left(t\right) = 0
$$

> ⚠️ 逐字稿缺字：[▶ 41:34](https://youtu.be/Kvqq1pbPUrE?t=2494) 字幕寫「x is uniformly bounded, x is L2」；依投影片步驟 2，應為 uniformly **continuous**。

> 【課本補充】`Khalil` Lemma 8.2（p. 323）的條件是「$\phi$ 一致連續，且 $\int_0^t\phi\,d\tau$ 的極限存在且有限」。這裡取 $\phi = x^2$：$\frac{d}{dt}x^2 = 2x\dot{x}$ 有界，所以 $x^2$ 一致連續；積分遞增又有上界，所以極限存在。

> 以下**不是逐字稿內容**，是推論的：投影片寫「try GAS using Barbalat's lemma」。嚴格說，這個證明只得到 **$x \to 0$**，沒有證明 $\tilde\theta \to 0$，所以還不能說 $\left(x, \tilde\theta\right) = \left(0, 0\right)$ 是 GAS。
> 這個例子裡 $\hat\theta$ 其實也會收斂到 $\theta$，因為 $\sin^2\left(t\right)$ 一直在變動，提供足夠的資訊（稱為**持續激勵**，persistent excitation）；但這要另外證明。模擬（$\theta = 2$、$k = 1$、$\hat\theta\left(0\right) = 0$、$x\left(0\right) = 3$）中，$t = 60$ 時 $\hat\theta \approx 2.000$。

### 3.6 適應控制的好處

[▶ 41:34](https://youtu.be/Kvqq1pbPUrE?t=2494) 投影片結論：

- 所有訊號（狀態、控制輸入、估計誤差）都有界；
- 控制輸入是**連續**的，沒有高頻切換；
- 控制量可以降低。

【口頭】[▶ 42:09](https://youtu.be/Kvqq1pbPUrE?t=2529) 強健控制不知道系統參數，只能用上界 $c$ 處理，$c$ 越大就要用越大的力。適應控制用 $\hat\theta$ 補償；運氣好的話，$\hat\theta$ 會收斂到真值，就像在控制已知的模型，可以省很多能量。

【口頭】[▶ 43:18](https://youtu.be/Kvqq1pbPUrE?t=2598) 老師在黑板畫出控制輸入 $u$ 對時間的示意圖：高增益用的能量大；適應控制較小；高頻的輸入不一定大，但頻率一直很高。模擬會當作業。

---

## 4. 四種控制器的比較

[▶ 44:24](https://youtu.be/Kvqq1pbPUrE?t=2664)

**精確模型（EMK, exact model knowledge）**：可以用回授線性化，控制量小；但不實際。【口頭】參數不一定是常數，例如車子的油會越用越少，質量就會變；風和摩擦等沒放進模型的擾動，也會讓穩定性沒有保證。

**強健控制（高增益／高頻）**（[▶ 45:57](https://youtu.be/Kvqq1pbPUrE?t=2757)）：增益很高或頻率很高，對致動器負擔很大；但不需要精確模型，適用的系統很廣。高增益得到 UUB，高頻得到 GES。

**適應控制**（[▶ 46:28](https://youtu.be/Kvqq1pbPUrE?t=2788)）：不確定性要有結構（線性參數化）；能用連續的控制達到漸近追蹤，能量比一般強健方法少。

投影片總表（影格 `13/02838.jpg`）：

| 控制器 | Robust | Stability | Control uncertainty（原文） |
|---|---|---|---|
| EMK | no | GES | great |
| 適應控制 | yes | GAS | great |
| 高增益 | yes | UUB | good／fair |
| 高頻（SMC） | yes | GES | poor |

【口頭】沒有哪一個永遠最好，要看應用。不過系統能線性參數化時，通常適應控制最好。

> ⚠️ 待確認：最後一欄標題寫「Control uncertainty」，老師沒有解釋。從高頻是 poor、適應控制是 great 來看，可能是指**控制訊號的品質**（連續、不費力）。

> 以下**不是逐字稿內容**，是推論的：
> 1. 表中適應控制的「GAS」，依 §3.5 只證明了 $x \to 0$。
> 2. 表中適應控制的「robust: yes」，本集只證明它能處理**未知的常數參數**。如果還有外部擾動，$\dot{V}$ 會多出正負不明的項，上面的證明就不再成立，需要修改設計。

---

## 5. 一頁速查表

### 三種控制器（系統 $\dot{x} = \theta\sin^2\left(t\right) + u$，$\theta$ 未知）

| | 高增益 | 高頻 | 適應控制 |
|---|---|---|---|
| $u$ | $-kx - k_2x$ | $-kx - k_2\operatorname{sgn}\left(x\right)$ | $-kx - \hat\theta\sin^2\left(t\right)$ |
| 需要 | 上界 $c$（用來算最終界） | 上界 $c$，且 $k_2 > c$ | 線性參數化，$\theta$ 為常數 |
| $V$ | $\frac{1}{2}x^2$ | $\frac{1}{2}x^2$ | $\frac{1}{2}x^2 + \frac{1}{2}\tilde\theta^2$ |
| $\dot{V}$ | $\le -kx^2 + \dfrac{c^2}{4k_2}$ | $\le -kx^2 - \left(k_2 - c\right)\lvert x \rvert$ | $= -kx^2$（NSD） |
| 結果 | UUB | GES | 全域穩定，且 $x \to 0$ |
| 代價 | 控制量大，不到零 | 高頻切換，傷機械 | 要多算一個 $\hat\theta$ |

### 關鍵步驟

| 目的 | 式子 | 關鍵一步 |
|---|---|---|
| 求最終界 | $\lvert x \rvert = \dfrac{c}{2\sqrt{kk_2}}$ | 對 $-k_2x^2 + \theta\sin^2\left(t\right)x$ 配方，丟掉負的平方項 |
| 高頻得到 ND | $x\operatorname{sgn}\left(x\right) = \lvert x \rvert$ | 和 $c\lvert x \rvert$ 同階，可以合併 |
| 設計更新律 | $\dot{\hat\theta} = x\sin^2\left(t\right)$ | 讓 $\tilde\theta\left(x\sin^2\left(t\right) - \dot{\hat\theta}\right) = 0$ |
| 證明 $x \to 0$ | $x \in L_2 \cap L_\infty$，$\dot{x} \in L_\infty$ | $V$ 有界 → 訊號有界 → $\dot{x}$ 有界 → 積分 $\dot{V}$ → Barbalat |

---

## 6. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 適應控制：$V$ 加上 $\tilde\theta$ 項、倒推更新律 | 之後的適應控制設計 |
| signal chasing ＋ Barbalat 引理 | 所有只得到 $\dot{V}$ 為 NSD 的非自治系統 |
| 配方法、最終界 | 之後的強健控制與 UUB 分析 |

---

## 附：本集一句話總結

> **參數未知時有三條路：高增益壓得住但到不了零（UUB）；高頻能到零，但控制訊號高速切換；適應控制邊控制邊估計，用連續的控制就能讓 $x \to 0$，前提是系統能線性參數化。**

---

## ⚠️ 待確認清單

1. §4 總表最後一欄「Control uncertainty」的意思（[▶ 46:58](https://youtu.be/Kvqq1pbPUrE?t=2818)，影格 `13/02838.jpg`）。

---

*筆記依據程登湖教授「非線性控制系統」Lec13 第八週錄影逐字稿（whisper large-v3-turbo，47:37）、影片投影片／黑板畫面與課本 `Khalil` 3rd ed. §4.8、§8.3 整理。*
