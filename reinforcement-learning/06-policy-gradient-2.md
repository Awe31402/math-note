---
course: Reinforcement Learning（Stanford CS234, Spring 2024）
episode: 06
lecture: Lecture 6 – Policy Gradient II
date: 待補（2024 春季第三週，星期三）
video: https://youtu.be/8PwvNQ5WS-o
notes: 講義 lecture6post.pdf；SB §13.4–13.5（書頁 329–333，PDF 頁 351–355）、§7.1（書頁 142，PDF 頁 164）
---

# 第 06 集 · Lecture 6：策略梯度（二）：baseline、actor-critic 與 PPO [▶ 影片](https://youtu.be/8PwvNQ5WS-o)

← 上一集：[05-policy-gradient-1](05-policy-gradient-1.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[07-policy-gradient-imitation-learning](07-policy-gradient-imitation-learning.md) →

> **課程**：CS234 Reinforcement Learning，Stanford，Spring 2024 — 第 06 集
> **講者**：Emma Brunskill
> **來源**：YouTube 錄影逐字稿（1:19:24，人工上傳字幕 `en-US`）＋ 課後講義 `lecture6post.pdf` ＋ SB §13.4–13.5、§7.1
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義和課本沒有
> - `【Q&A】` 學生主動提問與回答
> - `【課堂討論】` 講者問、學生答
> - `【講義補充】` 講義上有、課堂沒講
> - `【課本補充】` SB 有、課堂沒講
> - `【論文補充】` 講者點名的論文，課堂沒細講
> - `⚠️ 逐字稿缺字` 字幕聽錯、掉字，或講者口誤
> - `⚠️ 待確認` 查不清楚的地方，列在最後的清單

> **注意**：講義標題註明「進階策略梯度」那一節的投影片取自 Joshua Achiam（OpenAI）的投影片並稍作修改。講義 PDF 文字層的希臘字母大多亂碼，本筆記的式子依講者口述重建。**效能差異引理（performance difference lemma）是作業 2 要證明的**，依 BRIEF 本筆記只記錄課堂上陳述的內容，不給證明。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. L6N1：策略梯度複習](#1-l6n1策略梯度複習)
- [2. Baseline](#2-baseline)
  - [2.1 為什麼 baseline 不引入偏差](#21-為什麼-baseline-不引入偏差)
  - [2.2 「陽春」策略梯度演算法](#22-陽春策略梯度演算法)
- [3. 換掉 MC 回報：actor-critic](#3-換掉-mc-回報actor-critic)
  - [3.1 用價值函數當目標和 baseline](#31-用價值函數當目標和-baseline)
  - [3.2 Actor-critic 與優勢函數](#32-actor-critic-與優勢函數)
  - [3.3 n 步估計量與 L6N2](#33-n-步估計量與-l6n2)
- [4. 策略梯度的問題](#4-策略梯度的問題)
  - [4.1 樣本效率差](#41-樣本效率差)
  - [4.2 步長難選](#42-步長難選)
  - [4.3 參數空間的距離 ≠ 策略空間的距離](#43-參數空間的距離--策略空間的距離)
- [5. 策略效能界](#5-策略效能界)
  - [5.1 效能差異引理](#51-效能差異引理)
  - [5.2 重要性抽樣與狀態分佈問題](#52-重要性抽樣與狀態分佈問題)
  - [5.3 近似與 KL 界](#53-近似與-kl-界)
- [6. PPO](#6-ppo)
  - [6.1 自適應 KL 懲罰](#61-自適應-kl-懲罰)
  - [6.2 裁剪目標](#62-裁剪目標)
  - [6.3 L6N3：裁剪目標的圖形](#63-l6n3裁剪目標的圖形)
  - [6.4 實證表現與實作細節](#64-實證表現與實作細節)
- [7. 一頁速查表](#7-一頁速查表)
- [8. 與後續集數的連結](#8-與後續集數的連結)

---

## 0. 這堂課要做什麼

收尾基本的策略梯度：證明 **baseline 不引入偏差**，再用價值函數換掉 MC 回報，得到 **actor-critic**。接著講基本策略梯度的問題，以及作業 2 要實作的 **PPO**。`【口頭】` 講完這堂，作業 2 應該能有重大進展；理論的部分下週會再多講。

| 主題 | 時間 | 講義 |
|---|---|---|
| L6N1 | 00:05–02:34 | L6N1 |
| Baseline 不偏的證明、陽春策略梯度 | 02:34–14:20 | 「Policy Gradient: Introduce Baseline」到「"Vanilla" Policy Gradient」 |
| 用價值函數換目標、actor-critic、n 步估計量、L6N2 | 14:20–31:12 | 「Choosing the Baseline」到 L6N2 |
| 策略梯度的問題 | 31:12–43:21 | 「Policy Gradients Review」到「The Problem is More Than Step Size」 |
| 效能差異引理、KL 界 | 43:21–62:40 | 「Relative Performance of Two Policies」到「Recommended Reading」 |
| PPO、L6N3、實證結果 | 62:40–79:24 | 「Proximal Policy Optimization」起 |

---

## 1. L6N1：策略梯度複習

[▶ 00:05](https://youtu.be/8PwvNQ5WS-o?t=5)

> 關於策略梯度，選出所有正確的：
> 1. $\nabla_\theta V(\theta) = \mathbb{E}_{\pi_\theta}[\nabla_\theta\log\pi_\theta(s,a)Q^{\pi_\theta}(s,a)]$
> 2. $\theta$ **總是**往 $\nabla_\theta\ln\pi(S_t,A_t,\theta)$ 的方向增加。
> 3. 估計 Q 值較高的狀態–動作對，平均而言機率會增加。
> 4. 保證收斂到策略類別的全域最佳。
> 5. 不確定

**答案：1 和 3 對。**（[▶ 01:02](https://youtu.be/8PwvNQ5WS-o?t=62)）

- 4：大家都答錯（正確），只保證到**局部**最佳。
- 1：對，寫法有很多種，但都是往「log 策略的梯度 × 它的價值（回報）」的方向走。
- 2：錯，這題有些分歧。方向是 log 策略的梯度，但**被回報或 Q 函數加權**；推高還是壓低，取決於往那個方向走拿到的獎勵高不高。
- 3：對。我們在找的策略，會造訪估計 Q 函數或估計獎勵較高的狀態和動作。

---

## 2. Baseline

[▶ 05:02](https://youtu.be/8PwvNQ5WS-o?t=302)

> **引入 baseline $b(s)$ 以降低變異數**：
> $$\nabla_\theta\mathbb{E}_\tau[R] = \mathbb{E}_\tau\Big[\sum_{t=0}^{T-1}\nabla_\theta\log\pi(a_t\mid s_t;\theta)\Big(\sum_{t'=t}^{T-1}r_{t'} - b(s_t)\Big)\Big].$$
> - 對**任何** $b$，梯度估計量都**不偏**。
> - 接近最佳的選擇是期望回報：$b(s_t)\approx\mathbb{E}[r_t+r_{t+1}+\cdots+r_{T-1}]$。
> - 解釋：依回報 $\sum_{t'=t}^{T-1}r_{t'}$ **比預期好多少**，按比例提高動作 $a_t$ 的 log 機率。

`【口頭】` 想的不只是拿到多少獎勵，而是**相對於其他可能的做法**拿到多少。$b$ **只是狀態的函數**，不是 $\theta$ 或 $a$ 的函數。講者提到包括她實驗室在內，有研究在想 baseline 能不能依賴狀態以外的東西，但今天只假設它依賴狀態。

### 2.1 為什麼 baseline 不引入偏差

[▶ 05:48](https://youtu.be/8PwvNQ5WS-o?t=348)

第一項是梯度的不偏估計；要證明減掉的那一項期望為 0：

$$\begin{aligned}
&\mathbb{E}_\tau[\nabla_\theta\log\pi(a_t\mid s_t;\theta)\,b(s_t)] \\
&= \mathbb{E}_{s_{0:t},a_{0:(t-1)}}\Big[\mathbb{E}_{s_{(t+1):T},a_{t:(T-1)}}[\nabla_\theta\log\pi(a_t\mid s_t;\theta)\,b(s_t)]\Big] && \text{(拆開期望)} \\
&= \mathbb{E}_{s_{0:t},a_{0:(t-1)}}\Big[b(s_t)\,\mathbb{E}_{s_{(t+1):T},a_{t:(T-1)}}[\nabla_\theta\log\pi(a_t\mid s_t;\theta)]\Big] && \text{(把 baseline 提出來)} \\
&= \mathbb{E}_{s_{0:t},a_{0:(t-1)}}\Big[b(s_t)\,\mathbb{E}_{a_t}[\nabla_\theta\log\pi(a_t\mid s_t;\theta)]\Big] && \text{(去掉無關變數)} \\
&= \mathbb{E}_{s_{0:t},a_{0:(t-1)}}\Big[b(s_t)\sum_a\pi_\theta(a_t\mid s_t)\frac{\nabla_\theta\pi(a_t\mid s_t;\theta)}{\pi_\theta(a_t\mid s_t)}\Big] && \text{(似然比)} \\
&= \mathbb{E}_{s_{0:t},a_{0:(t-1)}}\Big[b(s_t)\sum_a\nabla_\theta\pi(a_t\mid s_t;\theta)\Big] \\
&= \mathbb{E}_{s_{0:t},a_{0:(t-1)}}\Big[b(s_t)\,\nabla_\theta\sum_a\pi(a_t\mid s_t;\theta)\Big] \\
&= \mathbb{E}_{s_{0:t},a_{0:(t-1)}}[b(s_t)\,\nabla_\theta1] = \mathbb{E}_{s_{0:t},a_{0:(t-1)}}[b(s_t)\cdot0] = 0.
\end{aligned}$$

逐步說明（講者口述）：

1. 軌跡 $\tau$ 拆成「到時間 $t$ 為止」（$s_{0:t}$、$a_{0:t-1}$）和「之後」兩段。
2. $b(s_t)$ 只依賴目前狀態，不依賴未來的狀態和動作，可以提出內層期望。
3. $\nabla_\theta\log\pi(a_t\mid s_t;\theta)$ 只依賴 $a_t$ 和 $s_t$，內層期望化簡成只對 $a_t$。
4. 對 $a_t$ 的期望就是照**目前的策略**選動作，寫成 $\sum_a\pi_\theta(a\mid s_t)(\cdot)$；log 的導數是 $\nabla\pi/\pi$，和前面的 $\pi$ 相消。
5. 交換導數和求和；任何策略對所有動作的機率加總都是 1，常數的導數是 0。

`【口頭】` 證明的兩個關鍵：(1) 把對整條軌跡的期望拆成 $s_t$ 之前和之後；(2) 化簡成只對 $a_t$ 的期望後，交換導數和求和，得到常數 1 的導數。

### 2.2 「陽春」策略梯度演算法

[▶ 12:04](https://youtu.be/8PwvNQ5WS-o?t=724)

> **"Vanilla" 策略梯度**（結合時間結構和 baseline）：
> 1. 初始化策略參數 $\theta$、baseline $b$。
> 2. 對迭代 $1,2,\ldots$：
>    - 執行目前的策略，蒐集一組軌跡；
>    - 對每條軌跡 $\tau^i$ 的每個時間步 $t$，算**回報** $G_t^i=\sum_{t'=t}^{T-1}r_{t'}^i$ 和**優勢估計** $\hat A_t^i = G_t^i - b(s_t^i)$；
>    - **重新擬合 baseline**：最小化 $\sum_i\sum_t|b(s_t^i)-G_t^i|^2$；
>    - 用策略梯度估計 $\hat g$ 更新策略，$\hat g$ 是 $\nabla_\theta\log\pi(a_t\mid s_t,\theta)\hat A_t$ 這些項的和（把 $\hat g$ 丟進 SGD 或 Adam）。

`【口頭】` 上次有人問：一般每次都會重新擬合 baseline。選什麼 baseline 都不偏，但有好壞之分；baseline 是 0 就完全沒差。目標是 baseline 有資訊量、接近策略的價值。

`【Q&A】`（[▶ 13:38](https://youtu.be/8PwvNQ5WS-o?t=818)）**回報裡沒有折扣因子，是故意的嗎？** 對，目前假設完全回合式，不需要折扣；想加也可以。

`【課本補充】` SB §13.4（書頁 329–330）的 REINFORCE with Baseline 用一個學出來的狀態價值 $\hat v(S_t,w)$ 當 baseline，並用 $\delta = G-\hat v(S_t,w)$ 同時更新 $w$ 和 $\theta$；SB 圖 13.2 顯示在短走廊例子上，加了 baseline 學得快很多。

---

## 3. 換掉 MC 回報：actor-critic

### 3.1 用價值函數當目標和 baseline

[▶ 14:20](https://youtu.be/8PwvNQ5WS-o?t=860)

$G_t$ 是 MC 式的回報，估計很雜訊。有兩個地方可以換：「從這個動作到回合結束的回報」和「這個狀態的一般表現估計」。

> **用價值函數選 baseline**：回想
> $$Q^\pi(s,a) = \mathbb{E}_\pi[r_0+\gamma r_1+\gamma^2r_2+\cdots\mid s_0=s,a_0=a].$$
> **狀態價值函數是很好的 baseline**：
> $$V^\pi(s) = \mathbb{E}_\pi[r_0+\gamma r_1+\gamma^2r_2+\cdots\mid s_0=s] = \mathbb{E}_{a\sim\pi}[Q^\pi(s,a)].$$

可以把 $G$ 想成像 Q 函數，把 $V$ 想成價值函數。回合式時 $\gamma$ 可以設為 1。

> **選目標**：$G_t^i$ 是用**一次 rollout** 對 $s_t$ 價值的估計，**不偏但變異數高**。可以用**自舉和函數近似**引入偏差來降低變異數，就像 TD vs MC、價值函數近似。

### 3.2 Actor-critic 與優勢函數

[▶ 16:35](https://youtu.be/8PwvNQ5WS-o?t=995)

> **Actor-critic 方法**：$V$／$Q$ 的估計由 **critic** 負責。Actor-critic 方法同時維持策略和價值函數的明確表示，兩者都更新。**A3C**（Mnih et al., ICML 2016）是很受歡迎的 actor-critic 方法。

- **Actor（演員）**：策略，通常用 $\theta$ 參數化；它做決策。
- **Critic（評論家）**：價值函數或狀態–動作價值函數 $V$／$Q$；它評估策略表現，告訴 actor「剛才那樣有多好」。

`【口頭】` 一般用策略蒐集資料，再用資料擬合 critic。很多 RL 演算法本質上都是 actor-critic。可以有一個深度網路表示策略、另一個表示價值函數（可以共享參數，但不一定要）。

**策略梯度改寫成價值函數形式**（[▶ 18:11](https://youtu.be/8PwvNQ5WS-o?t=1091)）：用參數化的 Q 函數 $Q(s_t,a_t;w)$ 代替回報 $G$：
$$\nabla_\theta\mathbb{E}_\tau[R]\approx\mathbb{E}_\tau\Big[\sum_{t=0}^{T-1}\nabla_\theta\log\pi(a_t\mid s_t;\theta)\big(Q(s_t,a_t;w)-b(s_t)\big)\Big].$$
現在有兩組參數：$\theta$ 給策略、$w$ 給價值函數。令 baseline 為 $V$ 的估計，就能用**狀態–動作優勢函數**表示梯度：
$$\nabla_\theta\mathbb{E}_\tau[R]\approx\mathbb{E}_\tau\Big[\sum_{t=0}^{T-1}\nabla_\theta\log\pi(a_t\mid s_t;\theta)\hat A^\pi(s_t,a_t)\Big],\qquad A^\pi(s,a)=Q^\pi(s,a)-V^\pi(s).$$

`【口頭】` 講者提到，深度 Q-learning 剛出來後，有一個想法是針對優勢做最大化，拿了 2016 年左右的最佳論文。（本筆記推測是第 04 集提過的 Dueling DQN，ICML 2016 最佳論文；講者沒有點名。）這裡則是在策略梯度裡用優勢。

### 3.3 n 步估計量與 L6N2

[▶ 19:49](https://youtu.be/8PwvNQ5WS-o?t=1189)

兩個極端：MC 回報（跑到回合結束）和直接代入 Q 函數。中間可以混合，叫 **n 步估計量（n-step estimators）**。critic 可以選 TD 和 MC 之間的任何混合，當作真正狀態–動作價值的替代品：

$$\nabla_\theta V(\theta)\approx\frac1m\sum_{i=1}^m\sum_{t=0}^{T-1}R_t^i\,\nabla_\theta\log\pi_\theta(a_t^{(i)}\mid s_t^{(i)}).$$

$$\begin{aligned}
\hat R_t^{(1)} &= r_t+\gamma V(s_{t+1}) \\
\hat R_t^{(2)} &= r_t+\gamma r_{t+1}+\gamma^2V(s_{t+2}) \\
&\ \ \vdots \\
\hat R_t^{(\infty)} &= r_t+\gamma r_{t+1}+\gamma^2r_{t+2}+\cdots
\end{aligned}$$

$n$ 是自舉之前走的步數。$\hat R^{(1)}$ 就是 TD(0)：看一步實際的獎勵就代入估計（想想樹狀圖）；$\hat R^{(\infty)}$ 是普通的 MC 回報，完全不自舉。減掉 baseline 就得到優勢估計量：

$$\hat A_t^{(1)} = r_t+\gamma V(s_{t+1})-V(s_t),\qquad \hat A_t^{(\infty)} = r_t+\gamma r_{t+1}+\gamma^2r_{t+2}+\cdots-V(s_t).$$

⚠️ 逐字稿缺字：講義投影片上 $\hat A_t^{(\infty)}$ 的第三項寫成 $\gamma^2r_{t+1}$，應為 $\gamma^2r_{t+2}$。

> **L6N2：混合的優勢估計量**。選出所有正確的：
> - $\hat A_t^{(1)}$ 低變異數、低偏差。
> - $\hat A_t^{(1)}$ 高變異數、低偏差。
> - $\hat A_t^{(\infty)}$ 低變異數、高偏差。
> - $\hat A_t^{(\infty)}$ 高變異數、低偏差。
> - 不確定

**答案**（講義）：**$\hat A_t^{(1)}$ 低變異數、高偏差；$\hat A_t^{(\infty)}$ 高變異數、低偏差。**

`【課堂討論】`（[▶ 24:25](https://youtu.be/8PwvNQ5WS-o?t=1465)）講者在學生討論時提示：先忽略減掉的 $V$，兩個式子的偏差一樣嗎？第一個像 TD，第二個像 MC；而且這些 $V$ 都只是**估計**，還沒收斂。學生答對了第一個偏差較高，但以為它的變異數也較高；講者糾正：一般來說變異數**較低**。

**講者的解說**（[▶ 26:42](https://youtu.be/8PwvNQ5WS-o?t=1602)）：

- `【口頭】` 最容易的看法是**不管減掉的 $V$**，因為兩個式子減的都一樣，只看前面那部分，就會想起 MC vs TD。
- 學生（[▶ 27:25](https://youtu.be/8PwvNQ5WS-o?t=1645)）：用實際的 $r_{t+1}$ 等等比較準，太早自舉就比較像估計、比較不準。講者：完全正確。
- **$\hat A^{(1)}$**：$V$ 只是有限資料、有限次備份下的近似，一般**不是不偏**的。只用真實策略的一個 $r$ 就立刻自舉，所以**偏差較高**；但只有一個隨機的東西（$r_t$），另一個（$V$）可能是錯的但**固定**，所以**變異數低**。
- **$\hat A^{(\infty)}$**：所有獎勵都從隨機過程抽出，**變異數高**。講者的例子：機器人在策略下可以走到房間任何地方，但實際只跑一條軌跡就只拿到其中一條，變異數可能非常大，即使平均軌跡長得像某一條。它是你執行的策略的真實回報，期望值就等於策略的價值，所以**偏差低或為 0**。
- 低變異數和低偏差通常要取捨。若要最小化均方誤差，常會走**幾步再自舉**，取得不錯的平衡（下週會再談）。

`【課本補充】` n 步回報的一般理論在 SB Ch.7（§7.1 n 步 TD 預測，書頁 142）；SB §13.5（書頁 331）的單步 actor-critic 就是用 $\hat A^{(1)}$ 這種 TD 誤差 $\delta = R+\gamma\hat v(S',w)-\hat v(S,w)$ 同時更新 critic 和 actor。

---

## 4. 策略梯度的問題

[▶ 31:12](https://youtu.be/8PwvNQ5WS-o?t=1872)

前面是基本方法，是現在所有演算法的骨幹；接下來是怎麼讓它們擴展、變得更好。

> **策略梯度複習**：策略梯度演算法要解
> $$\max_\theta J(\pi_\theta) \doteq \mathbb{E}_{\tau\sim\pi_\theta}\Big[\sum_{t=0}^\infty\gamma^tr_t\Big],$$
> 方法是對策略參數 $\theta$ 做隨機梯度上升，策略梯度為
> $$g = \nabla_\theta J(\pi_\theta) = \mathbb{E}_{\tau\sim\pi_\theta}\Big[\sum_{t=0}^\infty\gamma^t\nabla_\theta\log\pi_\theta(a_t\mid s_t)A^{\pi_\theta}(s_t,a_t)\Big].$$
>
> **限制**：
> - **樣本效率差**；
> - **參數空間的距離 ≠ 策略空間的距離！** 什麼是策略空間？表格式下是一組矩陣
> $$\Pi = \Big\{\pi:\pi\in\mathbb{R}^{|S|\times|A|},\ \sum_a\pi_{sa}=1,\ \pi_{sa}\ge0\Big\}.$$
> 策略梯度是在參數空間走步，所以步長很難選對。

### 4.1 樣本效率差

[▶ 33:32](https://youtu.be/8PwvNQ5WS-o?t=2012)

> - 陽春策略梯度方法的樣本效率很差：**每批資料只走一步梯度就丟掉**。
> - 為什麼？策略梯度是 **on-policy 的期望**。
> - 得到策略梯度不偏估計的兩種主要方法：從策略蒐集樣本軌跡再估計（較穩定）；用其他策略的軌跡（較不穩定）。
> - **機會**：用舊資料走**多步梯度**，再用得到的新策略去蒐集更多資料。
> - **挑戰**：就算能用舊資料估計多個梯度，該走幾步？

`【口頭】`（[▶ 34:15](https://youtu.be/8PwvNQ5WS-o?t=2055)）講者在圖上畫：在 $\theta$ 用 $\theta$ 產生的軌跡估梯度，走一步到 $\theta'$。想在拿新資料前再走一步，但手上只有 $\theta$ 的資料，**沒有 $\theta'$ 的資料**，先驗上不清楚能不能再走。目前的策略梯度和 SARSA 一樣是 on-policy。用舊資料估別的 $\theta$ 的梯度是 **off-policy 估計**，通常不太穩定，但我們很想要，因為能大幅減少需要蒐集資料的次數。

### 4.2 步長難選

[▶ 36:35](https://youtu.be/8PwvNQ5WS-o?t=2195)

> 策略梯度是隨機梯度上升：$\theta_{k+1}=\theta_k+\alpha_k\hat g_k$，步長 $\Delta_k=\alpha_k\hat g_k$。
> - 步太大：**可能效能崩潰**（為什麼？）
> - 步太小：進展慢得無法接受。
> - 「對的」步長隨 $\theta$ 變化。
> - 自動調整學習率（優勢正規化、Adam 類的最佳化器）有幫助，但能解決問題嗎？

`【口頭】` 之前在表格式下，學習率只要滿足相當寬鬆的條件就保證收斂；策略梯度不同，**步長真的很重要**。

`【課堂討論】`（[▶ 37:24](https://youtu.be/8PwvNQ5WS-o?t=2244)）為什麼會突然崩潰？學生（部分聽不清）大意是會越過最佳目標。講者：很好。**資料是從策略來的**：步太大，可能跑到很糟的策略區域，價值函數很差、軌跡造訪的狀態和動作獎勵都很差，就**很難估出好的梯度**告訴你往哪走；可能在很長的高原上，梯度非常接近平的。另一方面步太小也不好，因為步長決定拿新資料前策略改變多少。我們只拿得到策略造訪的狀態和動作的資訊，可能跑到幾乎沒有資訊可估梯度的區域。

### 4.3 參數空間的距離 ≠ 策略空間的距離

[▶ 39:39](https://youtu.be/8PwvNQ5WS-o?t=2379)

> **問題不只是步長**：考慮參數化
> $$\pi_\theta(a) = \begin{cases}\sigma(\theta) & a=1\\ 1-\sigma(\theta) & a=2\end{cases}$$
> 參數的小變化可能意外地造成策略的大變化。
>
> **大問題**：怎麼設計一個更新規則，讓策略的改變**永遠不會超過我們想要的**？

這裡 $\sigma(\theta) = \frac{1}{1+e^{-\theta}}$ 是 logistic 函數。`【口頭】` $\theta=0$ 時兩個動作各 50%；$\theta=2$ 時 $a_2$ 的機率少很多；$\theta=4$ 時幾乎不選 $a_2$。$\theta$ 從 0 到 2 到 4 不算大的改變（又不是改成一百萬），機率質量卻劇烈移到 $a_1$，策略接近確定性；而確定性策略就學不到其他動作。講者的誇張例子：機器人本來用某種方式拿東西，$\theta$ 稍微一改，突然開下懸崖。

`【口頭】`（[▶ 41:50](https://youtu.be/8PwvNQ5WS-o?t=2510)）理想上還希望**單調改進**：已知模型的表格式策略改進，每次更新策略不是變好就是已經完成。現在是連續參數化、不保證到最佳，但如果能保證到局部最佳之前都單調改進就很棒。目前的方法沒有這個性質：可能一直進步、然後越過頭崩潰、再來回擺盪。在醫療之類的真實應用中，你會很希望單調改進，而不是效能突然崩潰。

---

## 5. 策略效能界

### 5.1 效能差異引理

[▶ 43:21](https://youtu.be/8PwvNQ5WS-o?t=2601)

> **兩個策略的相對表現**：我們想要的更新步驟：
> - 盡可能有效地使用**最新策略**蒐集的 rollout；
> - 走的步**尊重策略空間的距離**，而不是參數空間的距離。
>
> 要找出對的更新規則，就要利用**兩個策略表現之間的關係**。

`【口頭】` 手上有策略一的資料，正考慮換到新策略：策略一的資料能告訴我們策略二有多好嗎？理想上，它能告訴我們下一步該移到哪個策略。

> **效能差異引理（performance difference lemma）**（作業 2 要證明）：對任何策略 $\pi,\pi'$，
> $$J(\pi')-J(\pi) = \mathbb{E}_{\tau\sim\pi'}\Big[\sum_{t=0}^\infty\gamma^tA^\pi(s_t,a_t)\Big] \tag{1}$$
> $$= \frac{1}{1-\gamma}\,\mathbb{E}_{s\sim d^{\pi'},\,a\sim\pi'}[A^\pi(s,a)] \tag{2}$$
> 其中**折扣未來狀態分佈**
> $$d^\pi(s) = (1-\gamma)\sum_{t=0}^\infty\gamma^tP(s_t=s\mid\pi).$$

**怎麼讀**（講者口述，[▶ 44:48](https://youtu.be/8PwvNQ5WS-o?t=2688)）：

- $J$ 就是價值 $V$。期望是對**照 $\pi'$ 走**得到的軌跡分佈，加總**在 $\pi$ 下**的優勢。
- 想成確定性策略：「先照 $\pi'$ 採取一個動作、之後照 $\pi$ 走」的 Q 值，減去「一直照 $\pi$ 走」。把兩個策略的價值差拆成一連串小差異：在這個狀態如果採取 $\pi'$ 的動作而不是原本的動作，會多得多少。`【口頭】`「每天我都比較快樂，因為我來了 Stanford 而不是 Harvard。把這些全部加起來，就知道整個職涯我（假設上）會多快樂多少。」
- 式 (2)：把同一個狀態的優勢聚在一起，從「對軌跡、對時間步加權」改成「對狀態和動作的分佈加權」。例如一半時間在狀態 1，萬分之一的時間在狀態 7。
- $d^\pi(s)$：在時間 1 在狀態 $s$ 的機率、時間 2 的、時間 3 的……全部加起來。無限時域下可能發散，**折扣因子讓它成為分佈**（前面的 $1-\gamma$ 讓它正規化）。

> **有什麼用？** 能不能用來做策略改進，$\pi'$ 是新策略、$\pi$ 是舊的？
> $$\max_{\pi'}J(\pi') = \max_{\pi'}\big(J(\pi')-J(\pi)\big) = \max_{\pi'}\mathbb{E}_{\tau\sim\pi'}\Big[\sum_{t=0}^\infty\gamma^tA^\pi(s_t,a_t)\Big].$$
> 有啟發性，但還沒用。好處：用 **$\pi$ 的優勢**定義 $\pi'$ 的表現。問題：**仍然需要從 $\pi'$ 抽的軌跡**。

`【口頭】` 目標：**只用 $\pi$ 的資料**估計 $J(\pi')$。

### 5.2 重要性抽樣與狀態分佈問題

[▶ 49:39](https://youtu.be/8PwvNQ5WS-o?t=2979)

$$\begin{aligned}
J(\pi')-J(\pi) &= \frac{1}{1-\gamma}\mathbb{E}_{s\sim d^{\pi'},\,a\sim\pi'}[A^\pi(s,a)] \\
&= \frac{1}{1-\gamma}\mathbb{E}_{s\sim d^{\pi'}}\Big[\sum_a\pi'(a\mid s)A^\pi(s,a)\Big] \\
&= \frac{1}{1-\gamma}\mathbb{E}_{s\sim d^{\pi'}}\Big[\sum_a\pi(a\mid s)\frac{\pi'(a\mid s)}{\pi(a\mid s)}A^\pi(s,a)\Big] \\
&= \frac{1}{1-\gamma}\mathbb{E}_{s\sim d^{\pi'},\,a\sim\pi}\Big[\frac{\pi'(a\mid s)}{\pi(a\mid s)}A^\pi(s,a)\Big].
\end{aligned}$$

- 第二行：把對 $a\sim\pi'$ 的期望寫開。
- 第三行：乘除同一個東西 $\pi(a\mid s)$。`【口頭】` 為什麼？因為**我有從 $\pi$ 來的樣本**，就是舊資料、之前實際採取的策略。
- 第四行：現在動作是**照 $\pi$ 抽**的，用新舊策略選這個動作的機率比**重新加權**優勢。可以這樣做，因為我們有新策略的參數化：給我一個狀態和動作，就能算新策略選它的機率。

這是**重要性抽樣（importance sampling）**的一個例子，之後會看到更多。

**問題**：狀態仍然是 $s\sim d^{\pi'}$，我們沒有 $\pi'$ 的狀態資料。

### 5.3 近似與 KL 界

[▶ 55:13](https://youtu.be/8PwvNQ5WS-o?t=3313)

`【口頭】`「那就忽略它。這永遠是一個選項。」

> **一個有用的近似**：如果直接說 $d^{\pi'}\approx d^\pi$、不管它呢？
> $$J(\pi')-J(\pi)\approx\frac{1}{1-\gamma}\mathbb{E}_{s\sim d^\pi,\,a\sim\pi}\Big[\frac{\pi'(a\mid s)}{\pi(a\mid s)}A^\pi(s,a)\Big] \doteq \mathcal L_\pi(\pi').$$
> 結果：當 $\pi'$ 和 $\pi$ **接近**時，這個近似相當好！但為什麼？要多接近？
>
> **相對策略表現界**（Achiam, Held, Tamar, Abbeel, 2017）：
> $$\big|J(\pi')-\big(J(\pi)+\mathcal L_\pi(\pi')\big)\big|\le C\sqrt{\mathbb{E}_{s\sim d^\pi}\big[D_{KL}(\pi'\|\pi)[s]\big]}.$$
> 若兩個策略在 KL 散度下接近，近似就好！

`【口頭】`（[▶ 55:58](https://youtu.be/8PwvNQ5WS-o?t=3358)）什麼時候這樣做很糟？兩個策略造訪狀態空間**完全不同的部分**時。講者在圖上畫：舊策略走過房間這一片，新策略也走過大部分、多走了一點，重疊很多，就還好；新策略走到完全不重疊的地方，就很糟。

- 近似完美時，$J(\pi')-J(\pi)-\mathcal L_\pi(\pi')=0$。誤差取決於策略之間的 **KL 散度**，而且是對**照 $d^\pi$ 抽的狀態**取期望。$d^\pi$ 是目前策略實際造訪的狀態分佈，**我們有它的資料**。
- `【口頭】` 講者說她的實驗室總是試著把理論界實際代數字算出來，看它是 $10^{10}$ 還是 0.5，很有啟發性。很多漂亮的定理依賴未知常數，根本沒辦法檢查有多大；這個界（至少 KL 那部分）**可以檢查**：用目前策略的實際軌跡，對一個新策略 $\pi'$ 就能算出 KL 散度。
- 兩個策略相同時這個界是 tight 的：差為 0，界也告訴你 0。

`【Q&A】`（[▶ 58:11](https://youtu.be/8PwvNQ5WS-o?t=3491)）**$C$ 是什麼？有它的值嗎？** 是一個常數，現在不需要；論文裡有它的確切形式。

> **KL 散度**：離散隨機變數上的機率分佈 $P$、$Q$，
> $$D_{KL}(P\|Q) = \sum_xP(x)\log\frac{P(x)}{Q(x)}.$$
> 性質：$D_{KL}(P\|P)=0$；$D_{KL}(P\|Q)\ge0$；$D_{KL}(P\|Q)\neq D_{KL}(Q\|P)$，**不對稱**！
>
> 策略之間的 KL 散度：
> $$D_{KL}(\pi'\|\pi)[s] = \sum_{a\in A}\pi'(a\mid s)\log\frac{\pi'(a\mid s)}{\pi(a\mid s)}.$$

`【口頭】`（[▶ 60:20](https://youtu.be/8PwvNQ5WS-o?t=3620)）這個界很優雅：兩個策略的差**不只是參數空間有多近**，而是**在目前狀態分佈會到的所有狀態上，做的決策有多不同**。在已經會到的狀態都做一樣的決定，價值就會很接近；做很不同的決定，就可能跑去探索狀態空間很不同的部分。

> **這個近似讓我們得到什麼？**
> $$J(\pi')-J(\pi)\approx\mathcal L_\pi(\pi'),\qquad \mathcal L_\pi(\pi') = \frac{1}{1-\gamma}\mathbb{E}_{s\sim d^\pi,\,a\sim\pi}\Big[\frac{\pi'(a\mid s)}{\pi(a\mid s)}A^\pi(s,a)\Big] = \mathbb{E}_{\tau\sim\pi}\Big[\sum_{t=0}^\infty\gamma^t\frac{\pi'(a_t\mid s_t)}{\pi(a_t\mid s_t)}A^\pi(s_t,a_t)\Big].$$
> 這是**能用舊策略 $\pi$ 抽的軌跡最佳化**的東西！和重要性抽樣類似，但因為權重只依賴目前時間步（不依賴之前的歷史），**不會消失或爆炸**。

`【口頭】` 可以用它對很多不同的 $\pi'$ 算，不一定只是一步梯度的那個 $\pi'$；即使不是策略梯度方法，也能用這個式子評估換到 $\pi'$ 相對目前表現的價值。它和過去 20 年關於策略梯度與策略搜尋的**單調策略改進**文獻，以及**信賴域（trust region）**的概念有關：改變策略時，能走多遠還能信任它的表現、信任會改進。

`【論文補充】` 講義推薦閱讀：Kakade & Langford 2002〈Approximately Optimal Approximate Reinforcement Learning〉；Schulman et al. 2015〈Trust Region Policy Optimization〉；Achiam et al. 2017〈Constrained Policy Optimization〉。

---

## 6. PPO

[▶ 62:40](https://youtu.be/8PwvNQ5WS-o?t=3760)

**近端策略最佳化（Proximal Policy Optimization, PPO）**受上面這些啟發：想走**多步梯度**、又**不越過頭**，聚焦於實際做的決策。是一族**近似地懲罰策略在步與步之間改變太多**的方法，有兩個變體。

### 6.1 自適應 KL 懲罰

> **自適應 KL 懲罰（Adaptive KL Penalty）**：策略更新解一個**無約束**最佳化問題
> $$\theta_{k+1} = \arg\max_\theta\ \mathcal L_{\theta_k}(\theta) - \beta_k\bar D_{KL}(\theta\|\theta_k),\qquad \bar D_{KL}(\theta\|\theta_k) = \mathbb{E}_{s\sim d^{\pi_k}}D_{KL}(\pi_{\theta_k}(\cdot\mid s),\pi_\theta(\cdot\mid s)).$$
> 懲罰係數 $\beta_k$ 在迭代之間調整，以**近似地**滿足 KL 散度約束。

`【口頭】` 這直接把上面的界放進來：近似 $\mathcal L$ 隨 KL 變大而變差，估計可能差到 $\sqrt{KL}$ 的程度，所以要同時考慮兩者。KL 是針對單一狀態定義的，有很多狀態，就對造訪的狀態取 KL 的期望（這也是理論界的一部分）。**大多數人不是這樣做 PPO**，但它是個好基線。不保證單調改進，但朝那個方向。

> **演算法：自適應 KL 懲罰的 PPO**
> 1. 輸入：初始策略參數 $\theta_0$、初始 KL 懲罰 $\beta_0$、目標 KL 散度 $\delta$。
> 2. 對 $k=0,1,2,\ldots$：
>    - 用 $\pi_k=\pi(\theta_k)$ 蒐集一組部分軌跡 $\mathcal D_k$；
>    - 用**任何優勢估計演算法**估計優勢 $\hat A_t^{\pi_k}$；
>    - 計算策略更新 $\theta_{k+1}=\arg\max_\theta\mathcal L_{\theta_k}(\theta)-\beta_k\bar D_{KL}(\theta\|\theta_k)$，方法是做 **$K$ 步 minibatch SGD（用 Adam）**；
>    - 若 $\bar D_{KL}(\theta_{k+1}\|\theta_k)\ge1.5\delta$，則 $\beta_{k+1}=2\beta_k$；
>    - 否則若 $\bar D_{KL}(\theta_{k+1}\|\theta_k)\le\delta/1.5$，則 $\beta_{k+1}=\beta_k/2$。
>
> - 初始 KL 懲罰不太重要，會很快調整。
> - 有些迭代可能違反 KL 約束，但大部分不會。

`【口頭】` 好處是**可以用舊資料走多步梯度**。KL 太大就加重懲罰，太小就減輕，在「多在意 KL 約束」和「不在意」之間取捨。講者特別強調：走多步而不只一步，是一大好處。

### 6.2 裁剪目標

[▶ 66:24](https://youtu.be/8PwvNQ5WS-o?t=3984)

`【口頭】` 這門課不講**自然梯度（natural gradient）**；PPO 不需要算自然梯度就能近似地滿足 KL 約束。

> **裁剪目標（Clipped Objective）**：令機率比 $r_t(\theta)=\pi_\theta(a_t\mid s_t)/\pi_{\theta_k}(a_t\mid s_t)$，新目標函數為
> $$\mathcal L^{CLIP}_{\theta_k}(\theta) = \mathbb{E}_{\tau\sim\pi_k}\Big[\sum_{t=0}^T\min\Big(r_t(\theta)\hat A_t^{\pi_k},\ \mathrm{clip}(r_t(\theta),1-\epsilon,1+\epsilon)\hat A_t^{\pi_k}\Big)\Big],$$
> $\epsilon$ 是超參數（也許 $\epsilon=0.2$）。策略更新為 $\theta_{k+1}=\arg\max_\theta\mathcal L^{CLIP}_{\theta_k}(\theta)$。

**為什麼要裁剪**（[▶ 67:05](https://youtu.be/8PwvNQ5WS-o?t=4025)）：

- 新舊策略差很多時，比值 $r$ 可能變得非常小或非常大。新策略對舊策略很常選的動作給很低機率，$r\to0$；舊策略給很低機率、新策略給 1，$r$ 可能大到 $10^6$。優勢就會被縮到 0 或放大 $10^6$ 倍。
- 策略梯度裡我們不喜歡會爆炸或消失的項，這也是 KL 約束要讓策略保持接近的原因。
- 裁剪受同一個想法啟發：比值太極端就裁掉，不讓它小於 $1-\epsilon$ 或大於 $1+\epsilon$。策略可能改變得比這更多，但**那對目標函數沒有好處**。仍然聚焦在：在這些狀態採取的動作是否和平常相似，不管 $\theta$ 改了多少。

### 6.3 L6N3：裁剪目標的圖形

[▶ 69:25](https://youtu.be/8PwvNQ5WS-o?t=4165)

> 考慮 PPO 論文（Schulman, Wolski, Dhariwal, Radford, Klimov, 2017）的圖：兩張圖，橫軸是 $r$，縱軸是**單一項**的 $\mathcal L^{CLIP}$。$\epsilon\in(0,1)$。選出所有正確的：
> 1. 左圖是優勢 $A>0$ 時的 $\mathcal L^{CLIP}$，右圖是 $A<0$ 時。
> 2. 右圖是 $A>0$ 時，左圖是 $A<0$ 時。
> 3. 取決於 $\epsilon$ 的值。
> 4. 不確定

`【口頭】` 沒有人選「取決於 $\epsilon$」，這是對的，答案不取決於 $\epsilon$。講者請大家和鄰座討論，討論後多數人收斂。

**答案：1。** 左圖是 $A>0$，右圖是 $A<0$。（[▶ 74:30](https://youtu.be/8PwvNQ5WS-o?t=4470)）

學生的解釋：係數就是優勢，$A$ 為正時斜率為正，為負時斜率為負。講者補充：

- **$A>0$**：$r$ 越來越大，$\mathcal L^{CLIP}$ 線性上升（$r$ 不會是負的）。到了 $1+\epsilon$ 被裁掉，再也升不上去。我們總是在**最大化** $\mathcal L^{CLIP}$。
- **$A<0$**：優勢為負，就想減少放在那個動作的機率質量，往反方向改策略；很想把 $r$ 一路推到 0（「我再也不要做那個動作」）。但那可能劇烈改變策略，所以到了 $1-\epsilon$ 就封頂，不能再縮向 0。

> **裁剪怎麼讓策略保持接近？** 讓目標對**遠離 $\theta_k$ 的表現盡可能悲觀**。（講義圖：PPO-Clip 更新一次後，各種目標隨 $\theta_{k+1}$ 與 $\theta_k$ 之間的內插係數 $\alpha$ 的變化。）

> **演算法：裁剪目標的 PPO**
> 1. 輸入：初始策略參數 $\theta_0$、裁剪門檻 $\epsilon$。
> 2. 對 $k=0,1,2,\ldots$：
>    - 用 $\pi_k=\pi(\theta_k)$ 蒐集一組部分軌跡 $\mathcal D_k$；
>    - 用任何優勢估計演算法估計優勢 $\hat A_t^{\pi_k}$；
>    - 計算 $\theta_{k+1}=\arg\max_\theta\mathcal L^{CLIP}_{\theta_k}(\theta)$，做 $K$ 步 minibatch SGD（用 Adam）。
>
> - 裁剪讓策略沒有誘因走離 $\theta_k$ 太遠。
> - 裁剪的效果似乎至少和 KL 懲罰版一樣好，但**更容易實作**。

講義寫「沒有誘因走離 $\theta_{k+1}$」，依上下文應為 $\theta_k$。

`【口頭】`（[▶ 76:10](https://youtu.be/8PwvNQ5WS-o?t=4570)）下次會討論優勢估計的選擇：就像今天看到的 n 步估計量，還有所謂的**廣義優勢估計（generalized advantage estimation, GAE）**。今天不需要。

### 6.4 實證表現與實作細節

[▶ 76:59](https://youtu.be/8PwvNQ5WS-o?t=4619)

> **PPO 的實證表現**：在一組 MuJoCo 任務上，PPO（裁剪目標）和其他各種深度 RL 方法比較。**極受歡迎，ChatGPT 的關鍵元件。**

`【口頭】` 當時已經有 TRPO 等演算法。TRPO 有信賴域的想法，某些方面和 PPO 類似，但複雜得多。圖中淺紫色的 PPO（橫軸是步數）一般比其他方法好很多。他們不是宣稱能到更好的最佳解，而是**用少得多的資料、快得多地到達**；有些任務在同樣資料量下有巨大的效能提升。簡單好實作、表現又極好，這是它爆紅的原因之一。作業會用類似的 MuJoCo 領域。

`【論文補充】` Schulman et al. 2017〈Proximal Policy Optimization Algorithms〉；OpenAI 2017 年的 PPO 部落格文章。

**實作細節很重要**（[▶ 78:28](https://youtu.be/8PwvNQ5WS-o?t=4708)）：Engstrom, Ilyas, Santurkar, Tsipras, Janoos, Rudolph, Madry〈Implementation Matters in Deep RL: A Case Study on PPO and TRPO〉（ICLR 2020）：**獎勵縮放、學習率退火等等**可以造成顯著差異。`【口頭】` 這是 MIT 的同事做的後續研究（選讀）：演算法之外還有超參數、架構選擇等等，要分清楚改進來自演算法本身，還是來自沒被當成演算法一部分、但對實際表現很重要的東西。

下次：PPO 續（理論和更多討論）。

---

## 7. 一頁速查表

**Baseline 不偏**：
$$\mathbb{E}[\nabla_\theta\log\pi(a_t\mid s_t)b(s_t)] = \mathbb{E}\Big[b(s_t)\nabla_\theta\sum_a\pi(a\mid s_t)\Big] = \mathbb{E}[b(s_t)\nabla_\theta1] = 0.$$
關鍵：只對 $a_t$ 取期望，交換導數和求和，機率加總為 1。

**陽春策略梯度**：$\hat A_t=G_t-b(s_t)$；每輪重新擬合 $b$ 最小化 $\sum|b(s_t)-G_t|^2$；$\hat g=\sum\nabla_\theta\log\pi(a_t\mid s_t)\hat A_t$。

**Actor-critic**：actor $\pi_\theta$、critic $V_w$／$Q_w$；$A^\pi(s,a)=Q^\pi(s,a)-V^\pi(s)$。

**n 步優勢**：
| 估計量 | 偏差 | 變異數 |
|---|---|---|
| $\hat A^{(1)}=r_t+\gamma V(s_{t+1})-V(s_t)$ | 高（$V$ 是估計） | 低 |
| $\hat A^{(\infty)}=\sum_k\gamma^kr_{t+k}-V(s_t)$ | 低／0 | 高 |

**策略梯度的問題**：樣本效率差（每批只走一步）；步長難選（太大會崩潰）；參數空間距離 ≠ 策略空間距離。

**效能差異引理**：
$$J(\pi')-J(\pi) = \frac{1}{1-\gamma}\mathbb{E}_{s\sim d^{\pi'},a\sim\pi'}[A^\pi(s,a)],\qquad d^\pi(s)=(1-\gamma)\sum_t\gamma^tP(s_t=s\mid\pi).$$

**替代目標**（動作用重要性抽樣、狀態分佈用 $d^\pi$ 近似）：
$$\mathcal L_\pi(\pi') = \frac{1}{1-\gamma}\mathbb{E}_{s\sim d^\pi,a\sim\pi}\Big[\frac{\pi'(a\mid s)}{\pi(a\mid s)}A^\pi(s,a)\Big],$$
誤差 $\le C\sqrt{\mathbb{E}_{s\sim d^\pi}[D_{KL}(\pi'\|\pi)[s]]}$。

**PPO**：
- KL 懲罰：$\max_\theta\mathcal L_{\theta_k}(\theta)-\beta_k\bar D_{KL}$；KL $\ge1.5\delta$ 則 $\beta$ 加倍，$\le\delta/1.5$ 則減半。
- 裁剪：$\mathcal L^{CLIP} = \mathbb{E}[\sum_t\min(r_t\hat A_t,\mathrm{clip}(r_t,1-\epsilon,1+\epsilon)\hat A_t)]$，$\epsilon\approx0.2$。$A>0$ 時 $r$ 封頂在 $1+\epsilon$；$A<0$ 時封底在 $1-\epsilon$。
- 兩者都用舊資料做 $K$ 步 minibatch SGD。

---

## 8. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| PPO 理論、GAE | 第 07 集：PPO 續、廣義優勢估計 |
| 重要性抽樣 | 第 07、10 集：off-policy 評估、離線 RL |
| KL 約束、讓新策略接近參考策略 | 第 08–09 集：RLHF 的 KL 正則化、DPO |
| PPO 是 ChatGPT 的關鍵元件 | 第 08–09 集：RLHF |
| Actor-critic | 第 14 集：AlphaGo／AlphaZero 的策略與價值網路 |

---

## 附：本集一句話總結

> **減掉只依賴狀態的 baseline 不引入偏差（只對 $a_t$ 取期望後是常數 1 的導數）；用價值函數當 critic、以優勢 $Q-V$ 加權，就是 actor-critic，n 步估計量在偏差與變異數之間取捨。基本策略梯度樣本效率差、步長難選、參數距離不等於策略距離；效能差異引理加上重要性抽樣和 $d^{\pi'}\approx d^\pi$ 的近似，得到能用舊資料最佳化的替代目標，誤差受 KL 散度控制。PPO 用 KL 懲罰或裁剪機率比，讓同一批資料能安全地走多步梯度。**

---

## ⚠️ 待確認清單

無。

---

*筆記依據 Emma Brunskill「CS234 Reinforcement Learning（Stanford, Spring 2024）」Lecture 6 錄影逐字稿（YouTube 人工字幕 `en-US`，1:19:24）與課後講義 `lecture6post.pdf`、Sutton & Barto《Reinforcement Learning: An Introduction》2nd ed. §7.1、§13.4–13.5 整理。*
