---
course: Reinforcement Learning（Stanford CS234, Spring 2024）
episode: 04
lecture: Lecture 4 – Model Free Control and Function Approximation
date: 待補（2024 春季第二週，星期三）
video: https://youtu.be/b_wvosA70f8
notes: 講義 lecture4post.pdf；SB §5.2–5.4（書頁 96–103，PDF 頁 118–125）、§6.4–6.5、§6.7（書頁 129–136，PDF 頁 151–158）、§9.3（書頁 200，PDF 頁 222）、§11.3（書頁 264，PDF 頁 286）
---

# 第 04 集 · Lecture 4：無模型控制與函數近似 [▶ 影片](https://youtu.be/b_wvosA70f8)

← 上一集：[03-model-free-policy-evaluation](03-model-free-policy-evaluation.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[05-policy-gradient-1](05-policy-gradient-1.md) →

> **課程**：CS234 Reinforcement Learning，Stanford，Spring 2024 — 第 04 集
> **講者**：Emma Brunskill
> **來源**：YouTube 錄影逐字稿（1:18:35，人工上傳字幕 `en-US`）＋ 課後講義 `lecture4post.pdf` ＋ SB §5.2–5.4、§6.4–6.5、§6.7、§9.3、§11.3
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義和課本沒有
> - `【Q&A】` 學生主動提問與回答
> - `【課堂討論】` 講者問、學生答
> - `【講義補充】` 講義上有、課堂沒講
> - `【課本補充】` SB 有、課堂沒講
> - `【論文補充】` 講者點名的論文，課堂沒細講
> - `⚠️ 逐字稿缺字` 字幕聽錯、掉字，或講者口誤
> - `⚠️ 待確認` 查不清楚的地方，列在最後的清單

> **注意**：講義封面寫「Winter 2024」，但內容就是本學期（Spring 2024）用的版本。講義註明部分架構取自 David Silver 的 Lecture 5、6；依 BRIEF 不使用。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 開場：DQN 與 L4N1](#1-開場dqn-與-l4n1)
- [2. 廣義策略改進與探索](#2-廣義策略改進與探索)
  - [2.1 無模型策略迭代的問題](#21-無模型策略迭代的問題)
  - [2.2 探索與利用](#22-探索與利用)
  - [2.3 ε-貪婪策略](#23-ε-貪婪策略)
  - [2.4 ε-貪婪的單調改進](#24-ε-貪婪的單調改進)
- [3. 蒙地卡羅控制](#3-蒙地卡羅控制)
  - [3.1 從 MC 評估到 MC 控制](#31-從-mc-評估到-mc-控制)
  - [3.2 L4N2：這樣做為什麼「不該」會成功](#32-l4n2這樣做為什麼不該會成功)
  - [3.3 GLIE](#33-glie)
- [4. TD 控制：SARSA](#4-td-控制sarsa)
- [5. Off-policy 與 Q-learning](#5-off-policy-與-q-learning)
- [6. 價值函數近似（VFA）](#6-價值函數近似vfa)
  - [6.1 為什麼要函數近似](#61-為什麼要函數近似)
  - [6.2 有 oracle 時：隨機梯度下降](#62-有-oracle-時隨機梯度下降)
  - [6.3 無模型 VFA 策略評估：MC 與 TD](#63-無模型-vfa-策略評估mc-與-td)
  - [6.4 用 VFA 做控制](#64-用-vfa-做控制)
  - [6.5 致命三角](#65-致命三角)
- [7. 深度 Q 網路（DQN）](#7-深度-q-網路dqn)
  - [7.1 兩個問題、兩個解法](#71-兩個問題兩個解法)
  - [7.2 經驗回放](#72-經驗回放)
  - [7.3 固定 Q 目標](#73-固定-q-目標)
  - [7.4 演算法](#74-演算法)
  - [7.5 Atari 結果：什麼最重要](#75-atari-結果什麼最重要)
  - [7.6 後續改進](#76-後續改進)
- [8. 總結](#8-總結)
- [9. 選做例子（講義附錄）](#9-選做例子講義附錄)
- [10. 一頁速查表](#10-一頁速查表)
- [11. 與後續集數的連結](#11-與後續集數的連結)

---

## 0. 這堂課要做什麼

上一集：沒有模型時怎麼**評估**策略。這一集：沒有模型時怎麼**控制**（學出好策略），再加上**函數近似**，最後到 DQN。

| 主題 | 時間 | 講義 |
|---|---|---|
| 開場、L4N1 | 00:05–07:39 | L4N1 |
| 廣義策略改進、探索、ε-貪婪 | 07:39–15:53 | 「Model-free Policy Iteration」起 |
| MC 控制、L4N2、GLIE | 15:53–36:13 | 「Monte Carlo Online Control」起 |
| SARSA | 36:13–46:57 | 「Model-free Policy Iteration with TD Methods」起 |
| Q-learning | 46:57–51:58 | 「Q-Learning」起 |
| 價值函數近似、致命三角 | 51:58–65:29 | 「Motivation for Function Approximation」起 |
| DQN | 65:29–77:21 | 「Using these ideas to do Deep RL in Atari」起 |
| 總結 | 77:21–78:35 | 「What You Should Understand」 |

`【口頭】` 今天內容很多，因為下週要開始策略梯度，講者認為那是非常重要的主題。講義最後放了很多 Mars Rover 的選做例子（本筆記第 9 節）。

---

## 1. 開場：DQN 與 L4N1

[▶ 00:05](https://youtu.be/b_wvosA70f8?t=5)

`【口頭】` 今天會講 Q-learning 和**深度 Q-learning**。這個結果大約 2014 年出來，講者記得那是件大事：DeepMind 在 NeurIPS 展示 agent 學會把電玩玩得非常好，而且是**從像素輸入**學的，拿到的輸入和人一樣，透過 RL 學會控制遊戲。影片中 agent 透過直接經驗學會能拿高分的策略，不一定是人會用的策略。這是當時 RL 最亮眼的成功之一。

### L4N1：無模型的廣義策略改進

[▶ 01:32](https://youtu.be/b_wvosA70f8?t=92)

> 考慮策略迭代：重複（策略評估：算 $Q^\pi$；策略改進：$\pi_{i+1}(s)=\arg\max_aQ^{\pi_i}(s,a)$）。
> 1. 這個 $\pi_{i+1}$ 是確定性的還是隨機的？（假設每個狀態 $s$ 的 $\max_aQ^{\pi_i}(s,a)$ 唯一。）
> 2. 回想無模型策略評估是用 $\pi$ 產生新軌跡來估 $V^\pi$。能不能用這個 $\pi_{i+1}$ 產生新軌跡，來算出所有 $s,a$ 的 $Q^{\pi_{i+1}}(s,a)$？

**答案 1：確定性。**（[▶ 03:30](https://youtu.be/b_wvosA70f8?t=210)）幾乎所有人都答對。

⚠️ 逐字稿缺字：[▶ 03:30](https://youtu.be/b_wvosA70f8?t=210) 字幕先說「This policy is stochastic under the assumption…」，接著又說「the new policy will be deterministic」，前半句應是口誤，講義答案是 Deterministic。

**答案 2：不能。**（[▶ 05:22](https://youtu.be/b_wvosA70f8?t=322)）講者的提示：確定性策略在同一個狀態會採取幾個動作？一個。`【課堂討論】` 那能拿到其他動作的資料嗎？不能。確定性策略在狀態 $s$ 只會採取 $\pi_{i+1}(s)$，**完全拿不到在同一狀態採取其他動作的資料**，也就算不出其他動作的 Q 值。

`【口頭】` 如果有動態或獎勵模型，也許還能算這些 Q 值；但只從資料、從直接經驗學的話，確定性策略不給你任何「在同一狀態試別的動作」的資料。這帶來今天要處理的重要挑戰。

---

## 2. 廣義策略改進與探索

### 2.1 無模型策略迭代的問題

[▶ 07:39](https://youtu.be/b_wvosA70f8?t=459)

> **無模型策略迭代**：初始化策略 $\pi$；重複：
> - 策略評估：算 $Q^\pi$（從資料估計）
> - 策略改進：根據 $Q^\pi$ 更新 $\pi$
>
> 可能要修改策略評估：$\pi$ 是確定性時，對 $a\neq\pi(s)$ 算不出 $Q(s,a)$。還有：評估和改進要怎麼交錯？改進現在是用**估計的** $Q$。

想要更好的**覆蓋（coverage）**，就用**隨機策略**：同一個狀態會試多個動作，這些資料就能用來估 Q 函數。仍然是**無模型**：不明確建動態或獎勵模型，直接估 Q 函數，再從中取 arg max 之類的策略。

### 2.2 探索與利用

[▶ 09:10](https://youtu.be/b_wvosA70f8?t=550)（投影片「The Problem of Exploration」）

> - 目標：學會選動作以最大化期望未來總獎勵。
> - 問題：**不試就學不到**那個動作的結果，必須**探索（explore）**。
> - 問題：但試新動作，就花比較少時間採取「過去經驗說會有高獎勵」的動作，也就是**利用（exploit）**對領域的知識。

`【口頭】` 你沒辦法知道現在去 Coupa 喝咖啡，人生會比較好還是比較差，只能從你採取的動作學到東西。永遠隨機行動能學到很多關於世界和 Q 函數的事，但沒有用這些知識去拿高獎勵。

**探索–利用的取捨（exploration–exploitation tradeoff）**：花多少時間探索、蒐集可能很好的新資料，花多少時間根據目前的資料做好的決定？`【口頭】` 背後有很深的問題：怎麼量化對知識的不確定性？怎麼把這個不確定性對後續決策的價值傳遞下去？這仍是非常活躍、**完全沒解決**的研究領域，課程後面（第 11–13 集）會講更多；今天先看簡單方法。

### 2.3 ε-貪婪策略

[▶ 10:34](https://youtu.be/b_wvosA70f8?t=634)

> **ε-貪婪策略（ε-greedy policy）**：令 $|A|$ 為動作數。相對於狀態–動作價值 $Q(s,a)$ 的 ε-貪婪策略是
> $$\pi(a\mid s) = \begin{cases}1-\epsilon+\dfrac{\epsilon}{|A|}, & a = \arg\max_{a'}Q(s,a')\\[2mm] \dfrac{\epsilon}{|A|}, & \text{其他 }a\end{cases}$$
> 白話：機率 $1-\epsilon$ 選 arg max 動作，否則**均勻隨機**選一個動作（可能剛好也是 arg max）。

例如 $\epsilon=0.1$。`【口頭】` 餐廳的例子：承諾每週試一道隨機的菜，其他六天點以前吃過、一直都不錯的。這個策略很簡單，不試圖深入量化不確定性，但**相當有效**，而且可以證明性質。

`【Q&A】`（[▶ 16:35](https://youtu.be/b_wvosA70f8?t=995)）**MC 也可以用 ε-貪婪嗎？** 可以，馬上就會看到。之前把策略想成確定性的比較好理解，現在策略可以是隨機的，例如 ε-貪婪。

### 2.4 ε-貪婪的單調改進

[▶ 12:45](https://youtu.be/b_wvosA70f8?t=765)

第 02 集證過：已知模型時策略迭代保證單調改進，但那個證明假設策略改進輸出**確定性**策略。**同樣的性質對 ε-貪婪策略也成立。**

> **定理**：對任何 ε-貪婪策略 $\pi_i$，相對於 $Q^{\pi_i}$ 的 ε-貪婪策略 $\pi_{i+1}$ 是單調改進：$V^{\pi_{i+1}}\ge V^{\pi_i}$。

講者為了時間沒有在課堂上推完，證明放在講義最後 `【講義補充】`：

$$\begin{aligned}
Q^{\pi_i}(s,\pi_{i+1}(s)) &= \sum_{a\in A}\pi_{i+1}(a\mid s)\,Q^{\pi_i}(s,a) \\
&= \frac{\epsilon}{|A|}\sum_{a\in A}Q^{\pi_i}(s,a) + (1-\epsilon)\max_aQ^{\pi_i}(s,a) \\
&= \frac{\epsilon}{|A|}\sum_{a\in A}Q^{\pi_i}(s,a) + (1-\epsilon)\max_aQ^{\pi_i}(s,a)\sum_{a\in A}\frac{\pi_i(a\mid s)-\frac{\epsilon}{|A|}}{1-\epsilon} \\
&\ge \frac{\epsilon}{|A|}\sum_{a\in A}Q^{\pi_i}(s,a) + (1-\epsilon)\sum_{a\in A}\frac{\pi_i(a\mid s)-\frac{\epsilon}{|A|}}{1-\epsilon}\,Q^{\pi_i}(s,a) \\
&= \sum_{a\in A}\pi_i(a\mid s)\,Q^{\pi_i}(s,a) = V^{\pi_i}(s).
\end{aligned}$$

以下**不是逐字稿內容**，是每一步的說明：

1. 第二行：$\pi_{i+1}$ 給每個動作 $\epsilon/|A|$，再把多出來的 $1-\epsilon$ 給 arg max 動作。
2. 第三行：乘上一個等於 1 的式子。因為 $\pi_i$ 也是 ε-貪婪，$\sum_a\pi_i(a\mid s)=1$，所以 $\sum_a\big(\pi_i(a\mid s)-\frac{\epsilon}{|A|}\big) = 1-\epsilon$。
3. 第四行（關鍵）：權重 $w_a = \frac{\pi_i(a\mid s)-\epsilon/|A|}{1-\epsilon}$ **非負**（ε-貪婪策略每個動作至少有 $\epsilon/|A|$）且加總為 1，所以 $\sum_aw_aQ(s,a)$ 是 $Q$ 的一個加權平均，不會超過 $\max_aQ(s,a)$。
4. 第五行：展開後 $\epsilon/|A|$ 的項相消，剩 $\sum_a\pi_i(a\mid s)Q^{\pi_i}(s,a)$，就是 $V^{\pi_i}(s)$。
5. 得到「這一步用 $\pi_{i+1}$、之後照 $\pi_i$」不比 $V^{\pi_i}$ 差，再用第 02 集 5.4 節的同一套展開論證，得 $V^{\pi_{i+1}}\ge V^{\pi_i}$。

`【口頭】` 重點（[▶ 14:24](https://youtu.be/b_wvosA70f8?t=864)）：用 ε-貪婪也能做策略改進、保有單調改進，而且能拿到其他動作的資料。以 Mars Rover（只有 7 個狀態）為例，跑久了會反覆回到同樣的狀態；ε-貪婪讓你在同一個狀態也可能採取不同動作，久了就有資料估出整個策略的 Q 值。

---

## 3. 蒙地卡羅控制

### 3.1 從 MC 評估到 MC 控制

[▶ 15:53](https://youtu.be/b_wvosA70f8?t=953)

**複習：MC 策略評估，改成估 Q**（投影片）：

> 1. 對所有 $(s,a)$ 初始化 $Q(s,a)=0$、$N(s,a)=0$；$k=1$；輸入 $\pi$。
> 2. 迴圈：
>    - 給定 $\pi$，抽第 $k$ 個回合 $(s_{k,1},a_{k,1},r_{k,1},s_{k,2},\ldots,s_{k,T})$；
>    - 對所有 $t$ 算 $G_{k,t}=r_{k,t}+\gamma r_{k,t+1}+\gamma^2r_{k,t+2}+\cdots+\gamma^{T_i-1}r_{k,T_i}$；
>    - 對 $t=1,\ldots,T$：若是回合 $k$ 中第一次造訪 $(s,a)$：$N(s,a)\leftarrow N(s,a)+1$，$Q(s_t,a_t)\leftarrow Q(s_t,a_t)+\frac{1}{N(s,a)}(G_{k,t}-Q(s_t,a_t))$；
>    - $k\leftarrow k+1$。

$G_{k,t}$ 是**目標**：從這個狀態和動作出發、照策略走到回合結束的回報，是真實期望值的**不偏**樣本。

> **MC 線上控制／on-policy 改進**（[▶ 17:20](https://youtu.be/b_wvosA70f8?t=1040)）
> 1. 初始化 $Q(s,a)=0$、$N(s,a)=0$；$\epsilon=1$；$k=1$。
> 2. $\pi_k=\epsilon\text{-greedy}(Q)$（初始 ε-貪婪策略）。
> 3. 迴圈（對回合 $k$）：
>    - 給定 $\pi_k$ 抽第 $k$ 個回合，算 $G_{k,t}$；
>    - 對每個首次造訪的 $(s,a)$：$N(s,a)\leftarrow N(s,a)+1$，$Q(s_t,a_t)\leftarrow Q(s_t,a_t)+\frac{1}{N(s,a)}(G_{k,t}-Q(s_t,a_t))$；
>    - $k\leftarrow k+1$，$\epsilon\leftarrow 1/k$；
>    - $\pi_k=\epsilon\text{-greedy}(Q)$（**策略改進**）。

最後一行就是：對每個 $s$，$\pi(s)$ 以機率 $1-\epsilon$ 取 $\arg\max_aQ(s,a)$，否則隨機。

`【Q&A】`（[▶ 18:29](https://youtu.be/b_wvosA70f8?t=1109)）**最外層在對什麼迴圈？** 對回合 $k$。例如玩一局 Atari，更新評估，也許改策略，再玩一局。Breakout 可能玩一百萬次以上。

`【Q&A】`（[▶ 19:10](https://youtu.be/b_wvosA70f8?t=1150)）**下一個回合抽樣時用的是更新後的 Q 吧？** 對。一開始 $Q$ 全是 0，所有動作平手，等於隨機行動，像**動作牙牙學語（motor babbling）**：agent 亂按按鈕直到贏或輸，然後更新 Q。下一次就用新的策略行動，希望沒那麼亂，例如「有時碰到某個東西分數會增加，那再試那個動作」。

`【Q&A】`（[▶ 20:37](https://youtu.be/b_wvosA70f8?t=1237)）**策略保證會（收斂）嗎？** 還沒講任何性質。**一定要 on-policy 嗎？能不能先蒐集很多示範再更新？** 可以 off-policy，幾張投影片後就會看到。

`【Q&A】`（[▶ 22:07](https://youtu.be/b_wvosA70f8?t=1327)）**$Q^{\pi_k}$ 是什麼？** 策略 $\pi_k$ 的**真實**狀態–動作價值：從 $s$ 出發、採取 $a$、之後照 $\pi_k$ 的期望折扣回報。

`【Q&A】`（[▶ 22:52](https://youtu.be/b_wvosA70f8?t=1372)）**為什麼要改變 ε？** 講者先說還沒講，發現投影片上已經寫了 $\epsilon=1/k$，說等等會談（見 3.3 節 GLIE）。

`【Q&A】`（[▶ 24:25](https://youtu.be/b_wvosA70f8?t=1465)）**一個回合是什麼？** $k=1$ 就是玩第一局，直到贏、輸或遊戲結束（Breakout 結束、Tetris 輸了）。用它更新 Q 函數，改變策略，再玩一局。早期的回合可能 10 步就輸了，後來可能玩很久；回合長度沒有限制。

### 3.2 L4N2：這樣做為什麼「不該」會成功

[▶ 21:21](https://youtu.be/b_wvosA70f8?t=1281)

> **L4N2**：上面的程序中，$Q$ 是 $Q^{\pi_k}$ 的估計嗎？這個程序什麼時候可能算不出最佳的 $Q^*$？

`【口頭】` 講者的提示（[▶ 25:52](https://youtu.be/b_wvosA70f8?t=1552)）：想像回合非常短，走兩步就做了蠢事失敗了。只看到兩個狀態，Q 會是 $Q^{\pi_k}$ 的好估計嗎？

**講者的解說**（[▶ 30:10](https://youtu.be/b_wvosA70f8?t=1810)）：

`【口頭】` 講者希望大家今天帶走的是：**RL 會成功，其實應該讓人有點震驚**（這門課沒時間講完它為什麼有時會成功的所有深層數學理由）。有幾件事很奇怪：

1. **$Q$ 不是 $Q^{\pi_k}$ 的估計**：它對「每個回合都（可能）在變」的策略取平均。$\epsilon$ 每輪遞減（策略越來越確定），$Q$ 也一直在變。$Q$ 是所有過去資料、所有過去策略的一種**奇怪的加權平均**。
2. **只用一次 rollout 評估一個策略**：就像擲一次硬幣就決定它的偏差。很多遊戲有骰子之類的隨機性，同樣的策略每次結果都不同。講者的例子：開車去舊金山只開一次，剛好沒塞車，就以為走高速公路 20 分鐘就到；常開的人都知道常常塞車，要平均很多次才知道一條路線多好。
3. **$\epsilon$ 一直遞減到 0**：最後會收斂到某個確定性的東西，但它是不是 $Q^*$，現在還不清楚。

`【Q&A】`（[▶ 31:39](https://youtu.be/b_wvosA70f8?t=1899)）**$Q$ 至少是最近 $k$、$k-1$ 那幾個策略的估計吧？** 不完全是。最新那部分來自 $\pi_{k+1}$，但舊的部分是所有其他試過的策略的奇怪加權平均。

### 3.3 GLIE

[▶ 33:06](https://youtu.be/b_wvosA70f8?t=1986)

幸好有一些**充分條件**保證這類方法收斂到 $Q^*$。`【口頭】` 講者說這「其實相當美」。

> **定義（GLIE：無限探索下的極限貪婪，Greedy in the Limit of Infinite Exploration）**
> 1. **所有狀態–動作對都被造訪無限多次**：$\lim_{i\to\infty}N_i(s,a)\to\infty$（對所有 $s,a$）。
> 2. **行為策略收斂到貪婪策略**：$\lim_{i\to\infty}\pi(a\mid s)\to\arg\max_aQ(s,a)$，以機率 1。
>
> 一個簡單的 GLIE 策略：**ε-貪婪，且 $\epsilon_i = 1/i$ 遞減到 0**。

**行為策略（behavior policy）**：實際用來在世界中做決策的策略。之後要和其他策略區分，所以特別取這個名字。

> **定理**：GLIE 蒙地卡羅控制（表格式）收斂到最佳狀態–動作價值函數：$Q(s,a)\to Q^*(s,a)$。

`【口頭】` 只要以這個速率衰減 $\epsilon$：策略越來越確定，同時所有狀態和動作仍被造訪無限多次，這個程序就保證漸近得到最佳 Q 函數。這「應該有點令人驚訝」，也是大家喜歡 ε-貪婪的原因之一：只是在世界中行動、蒐集資料，就能證明得到最佳策略。

以下**不是逐字稿內容**，是補充 $\epsilon_i=1/i$ 為什麼還能保證無限次造訪的直觀：在第 $i$ 回合，每個動作至少有 $\epsilon_i/|A| = \frac{1}{i|A|}$ 的機率被選到，而 $\sum_i\frac{1}{i|A|}=\infty$（調和級數發散），所以（在所有狀態都會被無限次到達的前提下）每個動作也會被選無限多次；同時 $\epsilon_i\to0$，策略趨向貪婪。若 $\epsilon$ 衰減太快（例如 $\epsilon_i=1/i^2$，$\sum$ 收斂），就可能只試有限次。

---

## 4. TD 控制：SARSA

[▶ 36:13](https://youtu.be/b_wvosA70f8?t=2173)

> **用 TD 方法的無模型策略迭代**：
> - 策略評估：用 ε-貪婪策略，以 **TD 更新**計算 $Q^\pi$；
> - 策略改進：和 MC 一樣，令 $\pi=\epsilon\text{-greedy}(Q^\pi)$。

要思考的是：評估和改進各花多少時間？在評估什麼、相對於什麼改進？

**SARSA**（[▶ 36:58](https://youtu.be/b_wvosA70f8?t=2218)）：名字來自更新需要的 tuple：**S**tate、**A**ction、**R**eward、下一個 **S**tate、下一個 **A**ction，$(s,a,r,s',a')$。**On-policy**：估計的是**用來行動的那個策略**的 Q 值。

> **SARSA**
> 1. 設初始 ε-貪婪策略 $\pi$（隨機），$t=0$，初始狀態 $s_t=s_0$。
> 2. 採取 $a_t\sim\pi(s_t)$，觀察 $(r_t,s_{t+1})$。
> 3. 迴圈：
>    - 採取 $a_{t+1}\sim\pi(s_{t+1})$，觀察 $(r_{t+1},s_{t+2})$；
>    - $Q(s_t,a_t)\leftarrow Q(s_t,a_t)+\alpha\big(r_t+\gamma Q(s_{t+1},a_{t+1})-Q(s_t,a_t)\big)$；
>    - 策略改進：$\pi(s_t)=\arg\max_aQ(s_t,a)$ 以機率 $1-\epsilon$，否則隨機；
>    - $t\leftarrow t+1$（並更新 $\epsilon$）。

目標 $r_t+\gamma Q(s_{t+1},a_{t+1})$ 和 TD(0) 很像：即時獎勵加上從下一個狀態開始的期望折扣回報的估計。關鍵是**代入下一個狀態實際採取的動作** $a_{t+1}$，這就是它 on-policy 的原因：它專屬於這個策略實際會採取的動作。

⚠️ 逐字稿缺字：[▶ 40:11](https://youtu.be/b_wvosA70f8?t=2411) 講者說策略改進是「argmax … with probability epsilon」，依講義應為「with probability $1-\epsilon$」。

`【Q&A】`（[▶ 40:54](https://youtu.be/b_wvosA70f8?t=2454)）**$\pi$ 是確定性策略（以某機率是這個、某機率是那個）還是隨機策略？** 是**隨機策略**。一開始完全隨機；之後相對於目前的 Q 值，要嘛貪婪、要嘛隨機選。

`【Q&A】`（[▶ 41:38](https://youtu.be/b_wvosA70f8?t=2498)）**到了終止狀態就結束？** 若 $s_{t+2}$ 是終止狀態，就重置回合，從世界抽一個初始狀態，再重複（像遊戲輸了會重新開始）。所以仍然當成持續的過程處理。

`【Q&A】`（[▶ 42:22](https://youtu.be/b_wvosA70f8?t=2542)）**到了終止狀態那步，第 7 行（更新）還要做嗎，還是跳過？** 終止的話就在那裡停下、重置整個流程，然後要先採取一個動作、觀察下一個狀態，才回到第 5 行。

**性質**（[▶ 43:05](https://youtu.be/b_wvosA70f8?t=2585)）：

- **計算**：每個 tuple 更新一次，只改那一個 $(s,a)$ 的 Q 值，**每次更新的成本和狀態空間大小無關**（不用對所有狀態求和），只是要做非常多次。
- **收斂？** $Q$ 是一個**每一步都可能在變**的策略的表現估計，和 MC 一樣令人擔心。實證上常表現不錯，但 Q-learning 比較受歡迎。

> **SARSA 的收斂**：有限狀態、有限動作的 MDP 中，SARSA 收斂到最佳動作價值 $Q(s,a)\to Q^*(s,a)$，條件是：
> 1. 策略序列 $\pi_t(a\mid s)$ 滿足 **GLIE**；
> 2. 步長 $\alpha_t$ 滿足 **Robbins–Monro** 條件：$\sum_{t=1}^\infty\alpha_t=\infty$，$\sum_{t=1}^\infty\alpha_t^2<\infty$（例如 $\alpha_t=1/t$）。

講義寫成「Robbins-Munro」，正確拼法是 Robbins–Monro。

`【口頭】`（[▶ 44:30](https://youtu.be/b_wvosA70f8?t=2670)）這和**隨機近似（stochastic approximation）**的深厚文獻密切相關。策略在變、估計在變，就像幾個互相混合的過程，怎麼確定它夠穩定，不會永遠擺盪、而是收斂到固定且最佳的東西？這一點也不明顯，要靠隨機近似的結果，並在 1990 年代一系列漂亮的論文（講者提到 1992、1994 年）中推廣到這些情況。講義列的依據：步長以正確速率遞減、Bellman 備份的壓縮性質、獎勵和價值函數有界。

---

## 5. Off-policy 與 Q-learning

[▶ 46:07](https://youtu.be/b_wvosA70f8?t=2767)

> - **On-policy 學習**：直接經驗；用**照某策略走**得到的經驗，學習估計和評估**那個策略**。
> - **Off-policy 學習**：用**照另一個策略走**得到的經驗，學習估計和評估一個策略。

MC 控制和 SARSA 至少試圖近似最近那個策略（或所有策略的平均）的價值；現在要**在每個時刻都明確地估計 $Q^*$**。

**Q-learning**（[▶ 46:57](https://youtu.be/b_wvosA70f8?t=2817)）：直接估計 $\pi^*$（我們不知道它，知道就不用學了）的價值，同時用**另一個行為策略** $\pi_b$ 行動。關鍵想法：維持 Q 估計，並**對最好的未來價值自舉**。

真正想要的是 Bellman 方程裡的 $\sum_{s'}P(s'\mid s,a)V^*(s')$；Q-learning 用 max 來近似它：

$$\text{SARSA：}\ Q(s_t,a_t)\leftarrow Q(s_t,a_t)+\alpha\big((r_t+\gamma Q(s_{t+1},a_{t+1}))-Q(s_t,a_t)\big)$$
$$\text{Q-learning：}\ Q(s_t,a_t)\leftarrow Q(s_t,a_t)+\alpha\big((r_t+\gamma\max_{a'}Q(s_{t+1},a'))-Q(s_t,a_t)\big)$$

`【口頭】` Q-learning 說：我不在乎你實際採取了什麼動作，我在乎的是**那裡你能做的最好的事**，因為 $Q^*$ 是「採取目前動作、之後最佳地行動」的期望回報，這樣給出的估計更好。

> **Q-learning（ε-貪婪探索）**
> 1. 對所有 $s\in S,a\in A$ 初始化 $Q(s,a)$；$t=0$；初始狀態 $s_t=s_0$。
> 2. 設 $\pi_b$ 為相對於 $Q$ 的 ε-貪婪策略。
> 3. 迴圈：
>    - 採取 $a_t\sim\pi_b(s_t)$，觀察 $(r_t,s_{t+1})$；
>    - $Q(s_t,a_t)\leftarrow Q(s_t,a_t)+\alpha\big(r_t+\gamma\max_aQ(s_{t+1},a)-Q(s_t,a_t)\big)$；
>    - $\pi(s_t)=\arg\max_aQ(s_t,a)$ 以機率 $1-\epsilon$，否則隨機；
>    - $t\leftarrow t+1$。

`【口頭】` 不管 MC、SARSA 還是 Q-learning，結構都一樣：用目前的 ε-貪婪策略蒐集資料，再用它更新 Q 值；因為不知道真正的 Q 函數，就在目前估計和剛代入的目標之間做加權。

**收斂條件**（[▶ 49:37](https://youtu.be/b_wvosA70f8?t=2977)，表格式；函數近似時複雜得多）：

> - **Q-learning 收斂到 $Q^*$ 的充分條件**：所有 $(s,a)$ 被造訪無限多次，且步長 $\alpha_t$ 滿足 Robbins–Monro。注意：**不需要 GLIE**（$\epsilon$ 可以一直很大）。
> - **收斂到最佳策略 $\pi^*$ 的條件**：演算法是 GLIE，再加上上面的條件（保證 Q 估計收斂到 $Q^*$）。

`【口頭】` 這和 SARSA 不同：因為目標裡永遠取 max，**就算完全隨機行動**（無限探索、從不貪婪），也能學到 $Q^*$。但要**用**這些資訊在世界中做好的決策，就要隨時間變得貪婪，真的照 Q 函數選最好的動作。ε-貪婪的 Q-learning 通常會讓 $\epsilon$ 隨時間衰減。

⚠️ 逐字稿缺字：[▶ 50:26](https://youtu.be/b_wvosA70f8?t=3026) 字幕是「you normally do k over epsilon over time」，應為「decay epsilon over time」。

`【Q&A】`（[▶ 51:11](https://youtu.be/b_wvosA70f8?t=3071)）**SARSA 或 Q-learning 收斂到隨機策略還是確定性策略？** Q 函數沒有平手（每個狀態有唯一最好的動作）時，收斂到確定性策略。有平手時一般會任意挑，這時最佳策略有無限多個。

---

## 6. 價值函數近似（VFA）

### 6.1 為什麼要函數近似

[▶ 51:58](https://youtu.be/b_wvosA70f8?t=3118)

前面都假設有一張表，每個狀態和動作各寫一個值。現在要在上面加一層函數近似，才能做 Atari 這類問題。

> **動機**：避免對**每一個**狀態和動作明確地儲存或學習：動態或獎勵模型、價值、狀態–動作價值、策略。想要**更緊湊、能在狀態（或狀態和動作）之間泛化**的表示，以：
> - 減少儲存 $(P,R)/V/Q/\pi$ 所需的**記憶體**；
> - 減少計算它們所需的**計算**；
> - 減少找到好的 $(P,R)/V/Q/\pi$ 所需的**經驗**。

`【口頭】` 最後一點特別有意思：agent 玩 Breakout 時，若某些像素稍有不同，大多數時候可能還是做同樣的決定。這樣就不用每個狀態都從頭學，泛化能大幅減少學好決策所需的資料。

### 6.2 有 oracle 時：隨機梯度下降

[▶ 53:29](https://youtu.be/b_wvosA70f8?t=3209)

先假設有一個 **oracle**：查詢任何 $s$、$a$，它就回傳真實的 $Q^\pi(s,a)$。這就像**監督式學習**：給定 $((s,a),Q^\pi(s,a))$ 配對，目標是在某個參數化函數 $\hat Q(s,a;w)$ 裡找出 $Q^\pi$ 的最佳近似。例如連續狀態、只有一個動作時，就是對一堆點做迴歸；可以是參數化函數，也可以是深度神經網路。

> **隨機梯度下降（SGD）**：目標是找參數向量 $w$，最小化真實價值函數 $Q^\pi(s,a)$ 和近似 $\hat Q(s,a;w)$ 之間的損失。通常用均方誤差：
> $$J(w) = \mathbb{E}_\pi\big[(Q^\pi(s,a)-\hat Q(s,a;w))^2\big].$$
> 梯度下降找局部最小值：$\Delta w = -\tfrac12\alpha\nabla_wJ(w)$。
> $$\nabla_wJ(w) = \nabla_w\mathbb{E}_\pi[(Q^\pi(s,a)-\hat Q(s,a;w))^2] = -2\,\mathbb{E}_\pi\big[(Q^\pi(s,a)-\hat Q(s,a;w))\nabla_w\hat Q(s,a;w)\big].$$
> SGD 用有限個（常常一個）樣本算近似梯度；**SGD 的期望等於完整梯度更新**。

`【口頭】` 這門課通常用 SGD 擬合這些函數。對深度網路，$\nabla_w\hat Q$ 就是用 autodiff 對 Q 函數表示求導。

### 6.3 無模型 VFA 策略評估：MC 與 TD

[▶ 56:48](https://youtu.be/b_wvosA70f8?t=3408)

當然沒有 oracle。上一集的無模型策略評估是：照固定策略 $\pi$ 走（或有先前的資料），用**查表**存 $V^\pi$／$Q^\pi$ 的估計，每個回合（MC）或每一步（TD）更新。現在：**更新估計的那一步，加上擬合函數近似器**。

**MC VFA**（[▶ 58:21](https://youtu.be/b_wvosA70f8?t=3501)）：回報 $G_t$ 是真實期望回報 $Q^\pi(s_t,a_t)$ 的**不偏但有雜訊**的樣本。所以 MC VFA 可以化約成對 (狀態, 動作, 回報) 配對做監督式學習：

$$\langle(s_1,a_1),G_1\rangle,\ \langle(s_2,a_2),G_2\rangle,\ \ldots,\ \langle(s_T,a_T),G_T\rangle,$$

擬合時用 $G_t$ 代替真正的 $Q^\pi(s_t,a_t)$。

> **MC VFA 策略評估**
> 1. 初始化 $w$；$k=1$。
> 2. 迴圈：給定 $\pi$ 抽第 $k$ 個回合 $(s_{k,1},a_{k,1},r_{k,1},s_{k,2},\ldots,s_{k,L_k})$；對 $t=1,\ldots,L_k$，若是回合中第一次造訪 $(s,a)$：
>    - $G_t(s,a)=\sum_{j=t}^{L_k}r_{k,j}$（講義這裡沒寫折扣）；
>    - $\nabla_wJ(w) = -2[G_t(s,a)-\hat Q(s_t,a_t;w)]\nabla_w\hat Q(s_t,a_t;w)$；
>    - 更新權重 $\Delta w$。
>    - $k\leftarrow k+1$。

`【口頭】` 這些演算法的結構幾乎都一樣：抽一個回合或一個 tuple；做一步像策略評估的事，更新 Q 函數的估計（可能加上函數擬合）；做控制的話，再用它決定下一步怎麼行動。

**TD(0) VFA**（[▶ 59:58](https://youtu.be/b_wvosA70f8?t=3598)）：查表版的 TD 用 $r+\gamma V^\pi(s')$ 當目標，是真實 $V^\pi(s)$ 的有偏估計。講義註：和 MC 不同，這裡聚焦 $V$ 而不是 $Q$，因為從 Q 值造 TD 目標的方法比較多（SARSA、Q-learning…）。

VFA 下的目標是 $r+\gamma\hat V^\pi(s';w)$，是真實 $V^\pi(s)$ **有偏且近似**的估計。**三種近似**：

1. **抽樣**（近似對下一個狀態的期望）；
2. **自舉**（代入下一個狀態的估計值）；
3. **價值函數近似**（用權重表示價值）。

可化約成對 $\langle s_1,r_1+\gamma\hat V^\pi(s_2;w)\rangle,\langle s_2,r_2+\gamma\hat V(s_3;w)\rangle,\ldots$ 做監督式學習，找權重最小化

$$J(w) = \mathbb{E}_\pi\big[(r_j+\gamma\hat V^\pi(s_{j+1},w)-\hat V(s_j;w))^2\big].$$

> **TD(0) VFA 策略評估**
> 1. 初始化 $w$、$s$。
> 2. 迴圈：給定 $s$，抽 $a\sim\pi(s)$、$r(s,a)$、$s'\sim p(s'\mid s,a)$；
>    - $\nabla_wJ(w) = -2[r+\gamma\hat V(s';w)-\hat V(s;w)]\nabla_w\hat V(s;w)$；
>    - 更新權重 $\Delta w$；
>    - $s'$ 不是終止狀態就令 $s=s'$；否則重新開始回合，抽初始狀態 $s$。

以下**不是逐字稿內容**，是補充一個講義沒點出的細節：上面的梯度只對 $\hat V(s;w)$ 求導，把目標 $r+\gamma\hat V(s';w)$ 當成常數，**沒有**對目標裡的 $w$ 求導。所以它不是 $J(w)$ 的真梯度，SB §9.3（書頁 201–202）稱之為**半梯度（semi-gradient）**方法。這也是第 7.3 節「目標會移動」問題的根源。

### 6.4 用 VFA 做控制

[▶ 61:32](https://youtu.be/b_wvosA70f8?t=3692)

> 用 VFA 表示狀態–動作價值 $\hat Q^\pi(s,a;w)\approx Q^\pi$，交錯進行：
> - 用 VFA 做近似策略評估；
> - 做 ε-貪婪策略改進。
>
> **可能不穩定**，通常牽涉這些因素的交集：函數近似、自舉（、off-policy 學習）。

有 oracle 時：最小化 $J(w)=\mathbb{E}_\pi[(Q^\pi(s,a)-\hat Q^\pi(s,a;w))^2]$，$\nabla_wJ(w) = -2\mathbb{E}[(Q^\pi(s,a)-\hat Q^\pi(s,a;w))\nabla_w\hat Q^\pi(s,a;w)]$，SGD 抽樣梯度。

> **增量式無模型控制**：真實的 $Q(s_t,a_t)$ 未知，用一個**目標**代替：
> $$\Delta w = \alpha\big(Q(s_t,a_t)-\hat Q(s_t,a_t;w)\big)\nabla_w\hat Q(s_t,a_t;w).$$
>
> | 方法 | 代替 $Q(s_t,a_t)$ 的目標 |
> |---|---|
> | MC | 回報 $G_t$ |
> | SARSA | $r+\gamma\hat Q(s',a';w)$（用目前函數近似的值） |
> | Q-learning | $r+\gamma\max_{a'}\hat Q(s',a';w)$ |

課堂上只有一個人實作過深度 Q-learning。函數近似器一般是任何形式，但常常是深度神經網路。

### 6.5 致命三角

[▶ 62:16](https://youtu.be/b_wvosA70f8?t=3736)

> **致命三角（deadly triad）**（Sutton & Barto）：同時有
> 1. **函數近似**（深度網路或線性函數）；
> 2. **自舉**（代入下一個狀態價值的估計）；
> 3. **Off-policy 學習**（行動的方式和學習的對象不同，例如 Q-learning），
>
> 時，可能**根本不收斂**：Q 函數可能擺盪，什麼都收斂不到，當然也不保證收斂到 $Q^*$。

**直觀**（[▶ 63:46](https://youtu.be/b_wvosA70f8?t=3826)）：更新大致是「做一次（近似的）Bellman 備份，再盡力把結果擬合到某個特徵表示」。**Bellman 算子是壓縮**（第 02 集證過，表格式下反覆套用會收斂到不動點），但**價值函數近似的擬合可能是擴張（expansion）**：兩個東西各自去擬合後，距離可能比擬合前**更大**。交替做「保證把你推向不動點的壓縮」和「可能放大差異的擴張」，就不保證收斂到不動點。

`【論文補充】` 講者點名 **Geoff Gordon 1995** 的論文，有一個很漂亮、看得見的例子：兩個函數和一些點，做完價值函數近似後距離反而變大。講義另外指向 SB 的 **Baird 反例**（SB §11.2，書頁 261）。⚠️ 待確認：講者說的 Gordon 1995 論文全名（字幕寫「Jeff Gordon」，應為 Geoffrey J. Gordon）。

`【口頭】` 歷史教訓（[▶ 64:46](https://youtu.be/b_wvosA70f8?t=3886)）：1990 年代很多研究證明這種事會發生，就算是很簡單的線性價值函數近似也會擺盪或不收斂，大家因此對在 RL 用函數近似器非常擔心。後來 DeepMind 證明有辦法處理，而且能做出很驚人的事。教訓是：「可能發生的事（不理想的情況）」和「實務上實際發生的事」有差別，不要讓一些負面例子限制我們去考慮其他情境下可能行得通的方法。

`【課本補充】` SB §11.3（書頁 264）：三者**任兩個**同時存在都不會不穩定，**三個同時**存在才有不穩定的危險；而且不穩定**不是**來自控制或廣義策略迭代，策略評估（預測）就會發生。

---

## 7. 深度 Q 網路（DQN）

### 7.1 兩個問題、兩個解法

[▶ 65:29](https://youtu.be/b_wvosA70f8?t=3929)

DQN 用這些想法玩 Atari：輸入遊戲畫面，用**卷積神經網路（CNN）**這個很大的深度網路表示 Q 函數，做 Q-learning。

> 表格式 Q-learning 收斂到 $Q^*$。VFA 的 Q-learning 用 SGD 最小化 MSE 損失，但用的是**目標 Q 估計**而非真正的 Q，**可能發散**。兩個造成問題的原因：
> 1. **樣本之間的相關性**：資料不是 i.i.d.，而函數近似通常希望 i.i.d.；
> 2. **非平穩的目標（non-stationary targets）**：代入的 $r+\gamma\hat V(s')$ 裡，下一個狀態的價值隨資料增加一直在變。
>
> DQN 的解法：**經驗回放（experience replay）**、**固定 Q 目標（fixed Q-targets）**。

### 7.2 經驗回放

[▶ 66:58](https://youtu.be/b_wvosA70f8?t=4018)

> 為了消除相關性，把先前的經驗存成資料集 $\mathcal D$（**回放緩衝區，replay buffer**）。做經驗回放就重複：
> 1. $(s,a,r,s')\sim\mathcal D$：從資料集抽一個經驗 tuple；
> 2. 對抽到的 $s$ 算目標值 $r+\gamma\max_{a'}\hat Q(s',a';w)$；
> 3. 用 SGD 更新網路權重。

`【口頭】` 相鄰的狀態 Q 函數可能很像，連續做很多更新會破壞函數近似要的 i.i.d.。回放緩衝區的好處有兩個：

- **資料效率**：資料不是用一次就丟，而是留著反覆使用（就像上一集的批次學習），能榨出更多資訊；
- 能從過去歷史中非常不同的地方挑樣本，讓更新**更獨立**。

一般不會永遠保留所有資料，例如只留最近一百萬筆。

### 7.3 固定 Q 目標

[▶ 67:49](https://youtu.be/b_wvosA70f8?t=4069)

問題：目標值本身是權重的函數（下一個狀態的價值也用價值函數近似表示）。這次更新改了權重，下次的目標就跟著變。用監督式學習的話說：**同一個 $x$，它的 $y$ 一直在變**，這也會造成不穩定。

> **固定 Q 目標**：為了提高穩定性，**算目標用的權重固定住**，維持好幾次更新不變。
> - **目標網路（target network）**用另一組權重，和正在更新的權重不同；
> - 令 $w^-$ 為目標用的權重、$w$ 為正在更新的權重；
> - 目標值改成：$r+\gamma\max_{a'}\hat Q(s',a';w^-)$；
> - 更新：$\Delta w = \alpha\big(r+\gamma\max_{a'}\hat Q(s',a';w^-)-\hat Q(s,a;w)\big)\nabla_w\hat Q(s,a;w)$。

`【口頭】` 想像在一堆點上擬合一條線：希望擬合時這些點的 $y$ 不要一直動。目標是權重的函數，會跟著移動、擾動；固定住它們，就能把目標當成一段時間內固定的數字，對 $w$ 做多次更新去擬合。

### 7.4 演算法

[▶ 70:22](https://youtu.be/b_wvosA70f8?t=4222)

> **DQN**
> 1. 輸入 $C$、$\alpha$；$\mathcal D=\{\}$；初始化 $w$，$w^-=w$；$t=0$。
> 2. 取得初始狀態 $s_0$。
> 3. 迴圈：
>    - 依目前 $\hat Q(s_t,a;w)$ 的 ε-貪婪策略抽動作 $a_t$；
>    - 觀察獎勵 $r_t$ 和下一個狀態 $s_{t+1}$；
>    - 把 $(s_t,a_t,r_t,s_{t+1})$ 存進回放緩衝區 $\mathcal D$；
>    - 從 $\mathcal D$ 抽一個隨機 minibatch 的 tuple $(s_i,a_i,r_i,s_{i+1})$；
>    - 對 minibatch 中每個 $j$：回合在 $i+1$ 步終止則 $y_i=r_i$，否則 $y_i=r_i+\gamma\max_{a'}\hat Q(s_{i+1},a';w^-)$；對 $(y_i-\hat Q(s_i,a_i;w))^2$ 做梯度下降：$\Delta w=\alpha(y_i-\hat Q(s_i,a_i;w))\nabla_w\hat Q(s_i,a_i;w)$；
>    - $t\leftarrow t+1$；若 $t \bmod C = 0$，則 $w^-\leftarrow w$。

要做的選擇很多：神經網路架構、學習率、多久更新一次目標網路、回放緩衝區多大（通常固定大小，所以多一個控制大小的參數）、怎麼填入資料。

### L4N3：固定目標

[▶ 71:45](https://youtu.be/b_wvosA70f8?t=4305)

> DQN 用另一組目標權重算抽到的 $(s,a,r,s')$ 的目標值 $r+\gamma\max_{a'}\hat Q(s',a';w^-)$。以下哪些對？
> - 這讓計算時間比沒有另一組權重的方法加倍。
> - 這讓記憶體需求比沒有另一組權重的方法加倍。

**答案**（[▶ 73:30](https://youtu.be/b_wvosA70f8?t=4410)）：幾乎所有人很快答對。**記憶體需求加倍**（多存一組參數，即兩份深度網路，一份舊權重、一份新權重）；**計算時間不變**，相對於它的 Q 更新是一樣的。

### 7.5 Atari 結果：什麼最重要

[▶ 74:16](https://youtu.be/b_wvosA70f8?t=4456)（Mnih et al., Nature 2015）

> **DQN 在 Atari**：從像素 $s$ 端到端學 $Q(s,a)$。
> - 輸入狀態 $s$：**最近 4 幀**原始像素的堆疊；
> - 輸出：18 個搖桿／按鈕位置各自的 $Q(s,a)$；
> - 獎勵：該步的分數變化；
> - 使用 CNN；**所有遊戲用同一個網路架構和超參數**。

`【口頭】` 很了不起的地方：

- 在非常廣的遊戲集合上都拿到極好的表現，不是只挑幾個基準任務；
- 每個遊戲學一個不同的策略，但**同一個網路架構、（講者相信）同一組超參數**。這像是在問：我們做不同任務時不會換腦袋，能不能用同一個學習演算法學會很多種任務？講者說用 CNN 的深度網路以前有人做過，但這是第一個真正的大型例子。

**消融結果**（講義表格，部分遊戲）：

| 遊戲 | 線性 | 深度網路 | DQN＋固定 Q | DQN＋回放 | DQN＋回放＋固定 Q |
|---|---|---|---|---|---|
| Breakout | 3 | 3 | 10 | 241 | 317 |
| Enduro | 62 | 29 | 141 | 831 | 1006 |
| River Raid | 2345 | 1453 | 2868 | 4102 | 7447 |
| Seaquest | 656 | 275 | 1003 | 823 | 2894 |
| Space Invaders | 301 | 302 | 373 | 826 | 1089 |

講者的解讀（[▶ 75:01](https://youtu.be/b_wvosA70f8?t=4501)）：

1. **只用深度網路並沒有比較好**，有時甚至比線性還差。所以不只是因為用了更厲害的函數近似器。
2. **固定 Q** 有幫助：開始超過簡單的函數近似器；保持穩定對擺盪有幫助。
3. **回放有巨大的幫助**：從 3 或 10 到 241，有時約三倍，有時差了好幾個數量級。也許不意外，因為大量重用資料；這很能說明為什麼要思考**樣本效率**和重用資料。
4. 兩者合併效果更大；但只能選一個的話，回放的幫助大得多。

講義的追問：**除了幫助處理樣本間的相關性，回放還做了什麼？**（課堂沒有討論；講者口頭提到的是重用資料、資料效率。）

### 7.6 後續改進

[▶ 76:34](https://youtu.be/b_wvosA70f8?t=4594)

Atari 的成功讓大家對用深度網路做 RL 的價值函數近似非常興奮，接下來一兩年就有一些改進：

- **Double DQN**（van Hasselt et al., AAAI 2016）：`【口頭】` 很簡單的改動，大概一兩行，會增加一些（記憶體）需求，但很有幫助。處理會出現的**最大化偏差（maximization bias）**問題，講者說可以下課再談。
- **Prioritized Replay**（Schaul et al., ICLR 2016）
- **Dueling DQN**（Wang et al., ICML 2016 最佳論文）

`【課本補充】` SB §6.7（書頁 134）說明最大化偏差：用**估計值的最大值**當作**真實值最大值**的估計會有正偏差。例子：所有動作真實價值都是 0，但估計有雜訊、有正有負，取 max 就會得到正值。解法是 **double learning**：用兩組獨立的估計，一組選 arg max 動作 $A^*=\arg\max_aQ_1(a)$，另一組估它的價值 $Q_2(A^*)$，後者是不偏的。Double DQN 就是把這個想法用在 DQN 上（講者沒有細講）。

---

## 8. 總結

[▶ 77:21](https://youtu.be/b_wvosA70f8?t=4641)

**要會的**：

- 實作 TD(0) 和 MC 的 on-policy 評估（上一集）；
- 實作 Q-learning、SARSA、MC 控制演算法（表格式）；
- 列出會造成不穩定的三個問題並定性描述：**函數近似、自舉、off-policy 學習**；
- 知道 DQN 成功的關鍵特色（**經驗回放、固定目標**）。

下週：**策略梯度**，一種很不一樣的做法，直接處理策略。`【口頭】` 也能看出策略迭代有多重要：策略梯度在某些方面類似策略迭代，也類似蒙地卡羅式的策略迭代。

---

## 9. 選做例子（講義附錄）

以下都是講義附錄的內容，課堂沒有講。`【講義補充】`

### MC on-policy 控制

> Mars Rover 新動作：$r(-,a_1)=[1,0,0,0,0,0,+10]$，$r(-,a_2)=[0,0,0,0,0,0,+5]$，$\gamma=1$。目前貪婪策略 $\pi(s)=a_1\ \forall s$，$\epsilon=0.5$，所有 $Q(s,a)=0$。從 ε-貪婪策略抽一條軌跡：
> $$(s_3,a_1,0,\ s_2,a_2,0,\ s_3,a_1,0,\ s_2,a_2,0,\ s_1,a_1,1,\ \text{terminal}).$$
> 每個 $(s,a)$ 的首次造訪 MC 估計？

講義答案：$Q^{\epsilon\text{-}\pi}(-,a_1)=[1,0,1,0,0,0,0]$，$Q^{\epsilon\text{-}\pi}(-,a_2)=[0,1,0,0,0,0,0]$。

以下**不是逐字稿內容**，是講義選擇題的推論（講義文字層只抽出選項，沒有標出哪個對）：

- 只有最後一步有獎勵 1、$\gamma=1$，所以每個首次造訪的 $(s,a)$ 回報都是 1：$(s_3,a_1)$、$(s_2,a_2)$、$(s_1,a_1)$，與上面一致。
- 新的貪婪策略：$s_1$ 選 $a_1$（1 > 0）；$s_2$ 選 $a_2$（1 > 0）；$s_3$ 選 $a_1$；其他狀態兩個動作都是 0，平手。即 $\pi=[1,2,1,\text{tie},\text{tie},\text{tie},\text{tie}]$。
- 若 $\epsilon=1/3$，新的 ε-貪婪策略在 $s_1$ 選 $a_1$ 的機率是 $1-\epsilon+\epsilon/|A| = \frac23+\frac16 = \frac56$。

### SARSA 與 Q-learning

> $\epsilon=1/k$，$k=1$，$\alpha=0.5$，$\gamma=1$；初始化 $Q(-,a_1)=[1,0,0,0,0,0,+10]$，$Q(-,a_2)=[1,0,0,0,0,0,+5]$。起點 $s_6$，抽到 $a_1$。

- **SARSA**，tuple $(s_6,a_1,0,s_7,a_2,5,s_7)$：
$$Q(s_6,a_1) = 0.5\times0 + 0.5\times\big(0+\gamma Q(s_7,a_2)\big) = 0.5\times5 = 2.5.$$
- **Q-learning**，tuple $(s_6,a_1,0,s_7)$：
$$Q(s_6,a_1) = 0+0.5\times\big(0+\gamma\max_{a'}Q(s_7,a')-0\big) = 0.5\times10 = 5.$$
SARSA 用的是在 $s_7$ **實際採取**的 $a_2$，所以是 2.5；Q-learning 用 max，所以是 5。

**SARSA 初始化的觀念題**：Q 怎麼初始化重要嗎（一開始？漸近？）講義答案：**漸近不重要**（在溫和條件下），**一開始重要**。

### Check Your Understanding：SARSA 與 Q-learning

> 1. SARSA 和 Q-learning 都可能在每一步之後更新策略。
> 2. 若所有時間步 $\epsilon=0$、Q 隨機初始化，SARSA 的 Q 狀態更新會和 Q-learning 的一樣。

講義答案：**兩個都對。**以下**不是逐字稿內容**，是第 2 點的理由：$\epsilon=0$ 時 SARSA 的下一個動作 $a_{t+1}=\arg\max_aQ(s_{t+1},a)$，所以 $Q(s_{t+1},a_{t+1})=\max_aQ(s_{t+1},a)$，兩個目標相同。

---

## 10. 一頁速查表

### ε-貪婪

$$\pi(a\mid s)=\begin{cases}1-\epsilon+\epsilon/|A| & a=\arg\max Q(s,\cdot)\\ \epsilon/|A| & \text{其他}\end{cases}$$

**單調改進**：關鍵一步是 $\max_aQ\ge\sum_aw_aQ$，其中 $w_a=\frac{\pi_i(a\mid s)-\epsilon/|A|}{1-\epsilon}\ge0$、$\sum w_a=1$。

### 四個表格式控制演算法

| 演算法 | 更新目標 | On/Off | 收斂到 $Q^*$ 的條件 |
|---|---|---|---|
| MC 控制 | $G_t$ | on | GLIE |
| SARSA | $r+\gamma Q(s',a')$，$a'\sim\pi$ | on | GLIE ＋ Robbins–Monro |
| Q-learning | $r+\gamma\max_{a'}Q(s',a')$ | off | 無限次造訪 ＋ Robbins–Monro（不需 GLIE；要得到 $\pi^*$ 才需 GLIE） |

$$Q(s,a)\leftarrow Q(s,a)+\alpha(\text{目標}-Q(s,a)).$$

**GLIE**：$N(s,a)\to\infty$ 對所有 $(s,a)$；行為策略 → 貪婪。例：$\epsilon_i=1/i$。**Robbins–Monro**：$\sum\alpha_t=\infty$，$\sum\alpha_t^2<\infty$。

### 函數近似

$$\Delta w = \alpha\big(\text{目標}-\hat Q(s,a;w)\big)\nabla_w\hat Q(s,a;w).$$

目標：MC 用 $G_t$；SARSA 用 $r+\gamma\hat Q(s',a';w)$；Q-learning 用 $r+\gamma\max_{a'}\hat Q(s',a';w)$。關鍵一步：$\nabla_w\mathbb{E}[(y-\hat Q)^2]=-2\mathbb{E}[(y-\hat Q)\nabla_w\hat Q]$，目標 $y$ 當常數（半梯度）。

**致命三角**：函數近似 ＋ 自舉 ＋ off-policy → 可能發散。原因：Bellman 備份是壓縮，但擬合可能是擴張。

### DQN

- **經驗回放**：從緩衝區 $\mathcal D$ 隨機抽 minibatch，打破相關性、重用資料（消融實驗中最重要）。
- **固定 Q 目標**：$y=r+\gamma\max_{a'}\hat Q(s',a';w^-)$，每 $C$ 步 $w^-\leftarrow w$；記憶體加倍、計算不變。
- Atari：輸入 4 幀像素，輸出 18 個動作的 Q 值，所有遊戲同一架構。

---

## 11. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 策略迭代的近似、直接處理策略 | 第 05–07 集：策略梯度（REINFORCE、PPO） |
| Off-policy 學習 | 第 06 集：重要性抽樣、PPO 重用資料；第 10 集：離線 RL |
| 經驗回放、資料效率 | 第 10 集：離線 RL；第 11–13 集：高資料效率的 RL |
| 探索–利用、ε-貪婪 | 第 11–13 集：bandit、UCB、Thompson sampling 等更有原則的探索 |
| 最大化偏差、Double Q | 之後的離線 RL（價值高估問題） |
| 致命三角、函數近似 | 第 10 集：離線 RL 的穩定性 |

---

## 附：本集一句話總結

> **確定性策略拿不到其他動作的資料，所以無模型控制要靠 ε-貪婪這類隨機策略探索；滿足 GLIE（無限探索、極限貪婪）與 Robbins–Monro 步長時，MC 控制、SARSA（on-policy）、Q-learning（off-policy，目標取 max）在表格式下都收斂到 $Q^*$。加上函數近似、自舉、off-policy 這「致命三角」可能發散；DQN 用經驗回放和固定 Q 目標讓深度 Q-learning 穩定到能從像素玩 Atari，其中回放貢獻最大。**

---

## ⚠️ 待確認清單

1. [▶ 63:46](https://youtu.be/b_wvosA70f8?t=3826) 講者點名「Jeff Gordon 1995」的函數近似擴張例子，字幕應指 Geoffrey J. Gordon（1995），論文全名待確認（推測是 ICML 1995 的〈Stable Function Approximation in Dynamic Programming〉，未查證）。

---

*筆記依據 Emma Brunskill「CS234 Reinforcement Learning（Stanford, Spring 2024）」Lecture 4 錄影逐字稿（YouTube 人工字幕 `en-US`，1:18:35）與課後講義 `lecture4post.pdf`、Sutton & Barto《Reinforcement Learning: An Introduction》2nd ed. §5.2–5.4、§6.4–6.5、§6.7、§9.3、§11.3 整理。*
