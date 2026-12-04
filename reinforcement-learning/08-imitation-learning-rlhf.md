---
course: Reinforcement Learning（Stanford CS234, Spring 2024）
episode: 08
lecture: Lecture 8 – Imitation Learning and RLHF
date: 待補（2024 春季第四週，星期三）
video: https://youtu.be/IEbuJtjqtMU
notes: 講義 lecture8post.pdf；SB 無對應章節
---

# 第 08 集 · Lecture 8：最大熵逆向 RL 與 RLHF [▶ 影片](https://youtu.be/IEbuJtjqtMU)

← 上一集：[07-policy-gradient-imitation-learning](07-policy-gradient-imitation-learning.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[09-rlhf-dpo-guest](09-rlhf-dpo-guest.md) →

> **課程**：CS234 Reinforcement Learning，Stanford，Spring 2024 — 第 08 集
> **講者**：Emma Brunskill
> **來源**：YouTube 錄影逐字稿（1:13:59，人工上傳字幕 `en-US`）＋ 課後講義 `lecture8post.pdf`
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義和課本沒有
> - `【Q&A】` 學生主動提問與回答
> - `【課堂討論】` 講者問、學生答
> - `【講義補充】` 講義上有、課堂沒講
> - `【課本補充】` SB 有、課堂沒講
> - `【論文補充】` 講者點名的論文，課堂沒細講
> - `⚠️ 逐字稿缺字` 字幕聽錯、掉字，或講者口誤
> - `⚠️ 待確認` 查不清楚的地方，列在最後的清單

> **注意**：
> - 這支影片的 YouTube 標題寫成「Offline RL 1」，內容其實是 Lecture 8（模仿學習與 RLHF），見 BRIEF 的對照表。
> - 講義註明最大熵逆向 RL 的部分大多依照 Katerina Fragkiadaki〈Deep Reinforcement Learning and Control〉的投影片；「從後空翻到 ChatGPT」那幾張取自 Tatsu Hashimoto 的 CS224N 第 11 講。
> - 最大熵推導那幾張投影片（「From Maximum Entropy to Probability over Trajectories」到「State Densities」）是手寫板書，講義文字層只有標題，式子依講者口述重建。
> - SB 沒有逆向 RL 或 RLHF 的章節。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. L8N1：模仿學習複習](#1-l8n1模仿學習複習)
- [2. 從 LLM 談起](#2-從-llm-談起)
- [3. 回顧：特徵匹配與歧義](#3-回顧特徵匹配與歧義)
- [4. 最大熵逆向 RL](#4-最大熵逆向-rl)
  - [4.1 最大熵原理](#41-最大熵原理)
  - [4.2 用在逆向 RL](#42-用在逆向-rl)
  - [4.3 最大熵分佈是指數族](#43-最大熵分佈是指數族)
  - [4.4 最大概似學獎勵](#44-最大概似學獎勵)
  - [4.5 從軌跡到狀態：狀態造訪頻率](#45-從軌跡到狀態狀態造訪頻率)
  - [4.6 演算法與 L8N2](#46-演算法與-l8n2)
  - [4.7 總結](#47-總結)
- [5. 人類回饋](#5-人類回饋)
  - [5.1 人在迴路中訓練 agent](#51-人在迴路中訓練-agent)
  - [5.2 成對比較：甜蜜點](#52-成對比較甜蜜點)
- [6. Bradley–Terry 模型與偏好學習](#6-bradleyterry-模型與偏好學習)
  - [6.1 模型](#61-模型)
  - [6.2 什麼是「最好的」：Condorcet、Copeland、Borda](#62-什麼是最好的condorcetcopelandborda)
  - [6.3 擬合參數](#63-擬合參數)
  - [6.4 從偏好到 RL 的獎勵模型](#64-從偏好到-rl-的獎勵模型)
- [7. RLHF：從後空翻到 ChatGPT](#7-rlhf從後空翻到-chatgpt)
- [8. 一頁速查表](#8-一頁速查表)
- [9. 與後續集數的連結](#9-與後續集數的連結)

---

## 0. 這堂課要做什麼

模仿學習收尾：用**最大熵**打破獎勵不可辨識的問題。接著開始講**人類回饋**：成對比較、Bradley–Terry 模型、從偏好學獎勵模型，最後是 **RLHF**。下一集是 DPO 作者的客座演講。

| 主題 | 時間 | 講義 |
|---|---|---|
| L8N1 | 00:05–02:53 | L8N1 |
| LLM 的動機、課程安排 | 02:53–05:51 | 「How Can RL Enable This?」「Class Structure」 |
| 回顧模仿學習、特徵匹配 | 05:51–12:49 | 「Learning from Demonstrations」到「Ambiguity」 |
| 最大熵逆向 RL、L8N2 | 12:49–52:46 | 「Max Entropy Inverse RL」到「Imitation learning: What You Should Know」 |
| 人類回饋、成對比較 | 52:46–61:11 | 「Human Input to Train RL Agents」到「Pairwise Comparisons」 |
| Bradley–Terry、偏好學習 | 61:11–69:33 | 「Bradley-Terry Model」到「Preference to Reward Modeling for RL」 |
| RLHF、ChatGPT | 69:33–73:59 | 「Reinforcement Learning from Human Feedback」起 |

---

## 1. L8N1：模仿學習複習

[▶ 01:12](https://youtu.be/IEbuJtjqtMU?t=72)

> 選出所有正確的：
> (a) 最大化新舊策略效能差距的下界，可以確保單調收斂
> (b) 行為複製需要知道動態模型
> (c) DAGGER 使用專家示範，但不需要進一步的互動
> (d) 不確定

**答案：只有 (a) 對。**

- (a)：大家都答對。
- (b)、(c) 有分歧，講者請大家和鄰座討論。
  - (c) **錯**：DAGGER 需要人類一直在旁邊，不斷被問「agent 走的這條路上，這個動作是不是最佳的」。
  - (b) **錯**：行為複製**不需要**動態模型，它把 RL 化約成監督式學習：拿專家示範，學狀態到動作的映射。

---

## 2. 從 LLM 談起

[▶ 02:53](https://youtu.be/IEbuJtjqtMU?t=173)

`【口頭】` 講者備課時請 ChatGPT「寫一個程式示範 RLHF 怎麼運作，解釋簡短一點，然後給我程式碼」。大約五秒就生出一段能跑的小程式。**RLHF（Reinforcement Learning from Human Feedback，從人類回饋的強化學習）**就是訓練 ChatGPT 用到的技術之一。講者從 2017 年開始開這門課，那時這完全不可能，兩年前也還不可能，ChatGPT 之後才做得到。問題是：怎麼做到的？用了哪些 RL 技術？

**課程安排**：今天從模仿學習接到 RLHF；下次是 **DPO（Direct Preference Optimization）**作者之一的客座演講。他是 Stanford 的研究生，DPO 拿到 NeurIPS 最佳論文亞軍，在很多基準上開始取代或超越 RLHF。講者說他下週還有一篇新論文要上 arXiv，會順便講一點。

`【口頭】` 模仿學習是一種**用人類回饋訓練 RL agent** 的形式，很適合銜接到 RLHF；RLHF 則是另一種利用人類專業的方式。

---

## 3. 回顧：特徵匹配與歧義

[▶ 05:51](https://youtu.be/IEbuJtjqtMU?t=351)

**示範的來源**：可以是明確的示範（我示範給機器人看怎麼拿杯子，它記錄我所有動作），也可以是自然產生的軌跡（電子病歷系統裡醫生做的決策，用來達到或超越醫生的表現）。只有狀態和動作的序列，**一般沒有獎勵**。

> **問題設定**（和上一講的差別：轉移模型改成「**有時**」才有）
> - 狀態空間、動作空間；轉移模型 $P(s'\mid s,a)$（有時）；
> - 沒有獎勵函數 $R$；
> - 一個或多個專家示範 $(s_0,a_0,s_1,a_1,\ldots)$，動作取自專家策略 $\pi^*$。
>
> 行為複製：能不能用監督式學習直接學專家的策略？逆向 RL：能不能還原 $R$？透過逆向 RL 的學徒學習：能不能用 $R$ 產生好策略？

`【口頭】` 想模仿專家，等價於**產生和專家相同分佈的軌跡**。策略、軌跡、狀態–動作之間關係很緊密：策略誘導出狀態和動作的分佈；兩個策略若誘導出相同的狀態–動作分佈，就有相同的獎勵（假設獎勵只是狀態和動作的函數）。

`【Q&A】`（[▶ 10:24](https://youtu.be/IEbuJtjqtMU?t=624)）**這些特徵是人每個問題自己想出來的嗎？** 以前是。深度學習的一大改變是盡量靠近感測器：能不能直接用影像，而不是影像上的特徵？但像線上行銷，很多特徵可能是預先定義的：購買紀錄、看過哪些網頁、搜尋過什麼。還是要列出一組特徵來定義獎勵，但越接近蒐集資料的感測器層級，通常越有優勢。

> **回顧：特徵匹配**：若 $\|\mu(\pi)-\mu(\pi^*)\|_1\le\epsilon$，則對所有 $\|w\|_\infty\le1$ 的 $w$，$|w^\top\mu(\pi)-w^\top\mu(\pi^*)|\le\epsilon$。這裡 $\mu$ 表示 $\pi$ 下經歷到的特徵。

> **回顧：歧義**：有無限多個獎勵函數有相同的最佳策略；有無限多個隨機策略能匹配特徵計數。該選哪一個？

`【口頭】` 即使假設觀察到的資料是最佳的，也沒有唯一相容的獎勵函數，例如零獎勵和任何策略都相容。今天花很多時間講**一種打破歧義的選擇**：最大熵逆向 RL。另一個流行的方法 **GAIL** 出自 Stanford 的 Stefano Ermon 團隊；先講最大熵，因為它有很多可用的後續想法。

---

## 4. 最大熵逆向 RL

[▶ 12:49](https://youtu.be/IEbuJtjqtMU?t=769)（Ziebart et al., AAAI 2008）

### 4.1 最大熵原理

> 分佈 $p(s)$ 的**熵**是 $-\sum_{s'}p(s=s')\log p(s=s')$。
>
> **最大熵原理**：在精確陳述的先驗資料所給的約束下，最能代表目前知識狀態的機率分佈，是**熵最大**的那一個。
>
> 直觀：考慮所有和觀察資料一致的機率分佈，選熵最大的那一個。

課堂上舉手聽過的人比講者預期的多。熵衡量分佈有多「分散」。

`【Q&A】`（[▶ 14:34](https://youtu.be/IEbuJtjqtMU?t=874)）**不懂模仿學習的動機：都已經有專家模型了，為什麼還要學另一個？是要蒸餾嗎？** 我們能存取的是**專家的軌跡**，不是專家本身，也沒有它的策略，只有觀察。例如可以看一位專家醫生所有的手術動作，想讓機器人模仿，就要把它蒸餾成一個明確的參數化策略。

`【Q&A】`（[▶ 15:59](https://youtu.be/IEbuJtjqtMU?t=959)）**分佈「一致」是什麼意思？** 講者說下一張投影片會寫成數學形式。

`【口頭】` 這只是**打破平手的一種選擇**：很多獎勵函數、很多方式都和資料相容，就選熵最大的。動機：Brian Ziebart 當時是 CMU 的研究生，想理解**計程車司機的行為**。開計程車要考慮距離、可能的塞車、過路費等等；他們拿匹茲堡街上的行車軌跡，推斷司機用的獎勵函數，並得到一個和好司機一樣好的策略。

### 4.2 用在逆向 RL

[▶ 16:52](https://youtu.be/IEbuJtjqtMU?t=1012)

> **逆向 RL 的最大熵原理**：線性獎勵的情況下，等價於找出權重 $w$，使得到的策略在「匹配特徵期望」的約束下熵最大：
> $$\max_P\ -\sum_\tau P(\tau)\log P(\tau)\quad\text{s.t.}\quad\sum_\tau P(\tau)\mu(\tau) = \frac{1}{|D|}\sum_{i\in D}\mu(\tau_i),\quad\sum_\tau P(\tau)=1,$$
> 其中 $\mu(\tau)$ 是軌跡 $\tau$ 的特徵，$D$ 是觀察到的專家資料。

講義文字層把目標寫成 $\max\sum P\log P$，少了負號；最大化熵應是 $\max-\sum P\log P$。

`【Q&A】`（[▶ 18:33](https://youtu.be/IEbuJtjqtMU?t=1113)）**「軌跡上的分佈」是指產生那些軌跡的策略上的分佈嗎？** 兩者基本上同構：可以直接想成狀態–動作–狀態–動作……上的分佈，也可以想成隱含地透過一個產生它的策略。之後會更清楚策略在哪裡出現。

> **匹配獎勵**：一般而言，想找一個策略 $\pi$，它誘導的軌跡分佈 $p(\tau)$ 在獎勵函數 $r$ 下和專家示範 $\hat P(\tau)$ 有**相同的期望獎勵**：
> $$\max_{p(\tau)}\ -\sum_\tau p(\tau)\log p(\tau)\quad\text{s.t.}\quad\sum_\tau p(\tau)r_\phi(\tau) = \sum_\tau\hat P(\tau)r_\phi(\tau),\quad\sum_\tau p(\tau)=1.$$

`【口頭】` 這和上面幾乎一樣，只是獎勵不必是線性的；$\hat P$ 表示專家。專家是最佳的，所以做到這點就夠了。但我們還不知道 $r$，所以先看這個問題的解長什麼樣子。

> **最後的演算法**會交替進行：算一個獎勵函數 → 用它學最佳策略 → 更新軌跡／狀態頻率，再用來更新獎勵函數。原始論文**假設動態模型已知**。

### 4.3 最大熵分佈是指數族

[▶ 21:40](https://youtu.be/IEbuJtjqtMU?t=1300)

`【口頭】` 講最大熵時，常常直接搬出指數族，大家不一定知道它從哪來；講者想一步步推出來。先假設 $r_\phi$ 已知，看最佳的 $p(\tau)$ 長什麼樣子。

用 **Lagrange 乘數**把約束問題寫成一個式子：
$$\mathcal L(p,\lambda) = -\sum_\tau p(\tau)\log p(\tau) + \lambda_1\Big(\sum_\tau p(\tau)r_\phi(\tau)-\sum_\tau\hat P(\tau)r_\phi(\tau)\Big) + \lambda_0\Big(\sum_\tau p(\tau)-1\Big).$$

對**某一條特定軌跡**的機率 $p(\tau)$ 求導：
$$\frac{\partial\mathcal L}{\partial p(\tau)} = -\log p(\tau) - 1 + \lambda_1r_\phi(\tau) + \lambda_0.$$

- 第一項：$p\log p$ 的導數是 $\log p+p\cdot\frac1p$。
- 專家那一項 $\sum\hat P(\tau)r_\phi(\tau)$ 不含 $p(\tau)$，求導後消失。

`【Q&A】`（[▶ 24:38](https://youtu.be/IEbuJtjqtMU?t=1478)）**其他項消失，是因為我們只對某一條特定軌跡求導？** 對。

令導數為 0，整理後取指數：
$$\log p(\tau) = \lambda_1r_\phi(\tau)+\lambda_0-1\quad\Longrightarrow\quad p(\tau)\propto\exp\big(\lambda_1r_\phi(\tau)\big).$$

`【口頭】`（[▶ 25:24](https://youtu.be/IEbuJtjqtMU?t=1524)）在這些約束下讓熵最大的軌跡分佈，**正比於該軌跡獎勵的指數**：獎勵越高的軌跡，權重呈指數地越大，同時要滿足是機率分佈的約束。這就是**指數族**。這裡只對 $p(\tau)$ 求導，完全沒有對 $\phi$ 求導。

⚠️ 逐字稿缺字：講者板書的符號是 $+\log p(\tau)+1+\lambda_1r_\phi(\tau)$（把目標寫成最小化 $\sum p\log p$ 的慣例）；本筆記改用「最大化 $-\sum p\log p$」的符號，結論相同。$\lambda_1$ 可以併入獎勵的尺度。

### 4.4 最大概似學獎勵

[▶ 27:13](https://youtu.be/IEbuJtjqtMU?t=1633)

> **在軌跡上最大化熵 ≡ 在最大熵（指數族）分佈下最大化觀察資料的概似**（Jaynes 1957）

最大熵的形式是正規化的指數：
$$p(\tau_i\mid\phi) = \frac{1}{Z(\phi)}e^{r_\phi(\tau_i)} = \frac{1}{Z(\phi)}e^{\sum_{s\in\tau_i}r_\phi(s)},\qquad Z(\phi) = \sum_\tau e^{r_\phi(\tau)}.$$
（講者稍微濫用記號：$r_\phi(\tau)$ 是整條軌跡的獎勵，$r_\phi(s)$ 是一個狀態的獎勵。）

**為什麼有用**：我們不知道獎勵函數，但知道最大熵原理下 $p(\tau)$ 的**函數形式**。現在未知數只剩 $\phi$，就可以**調整 $\phi$ 來最大化觀察資料的概似**：變成一個最大概似問題。

`【口頭】` 這個觀察很優雅，早在 Jaynes 1957 年就有：最大化熵（帶約束）可以轉成指數族，不確定性只剩 $\phi$。高層次上，這和下週的 DPO 有關：有時可以**重新參數化**目標函數，消掉一些可以叫「討厭參數（nuisance parameters）」的東西，只留下真正想學的那個參數。

**最大概似**（[▶ 31:31](https://youtu.be/IEbuJtjqtMU?t=1891)）：

$$\begin{aligned}
\max_\phi\ \log\prod_{\tau^*\in D}p(\tau^*\mid\phi) &= \max_\phi\sum_{\tau^*\in D}\log\frac{e^{r_\phi(\tau^*)}}{Z(\phi)} \\
&= \max_\phi\sum_{\tau^*\in D}r_\phi(\tau^*) - \sum_{\tau^*\in D}\log\sum_\tau e^{r_\phi(\tau)} \\
&= \max_\phi\underbrace{\sum_{\tau^*\in D}r_\phi(\tau^*) - |D|\log\sum_\tau e^{r_\phi(\tau)}}_{J(\phi)}.
\end{aligned}$$

- 第一行：log 的乘積等於 log 的和，代入最大熵形式。
- 第二行：log 和 exp 相消，剩下正規化項的 log。
- 第三行：正規化項和 $\tau^*$ 無關，提出來，次數就是資料集大小 $|D|$。

**取梯度**（[▶ 33:48](https://youtu.be/IEbuJtjqtMU?t=2028)）：

$$\begin{aligned}
\nabla_\phi J(\phi) &= \sum_{\tau^*\in D}\nabla_\phi r_\phi(\tau^*) - |D|\frac{1}{\sum_\tau e^{r_\phi(\tau)}}\sum_\tau e^{r_\phi(\tau)}\nabla_\phi r_\phi(\tau) \\
&= \sum_{\tau^*\in D}\nabla_\phi r_\phi(\tau^*) - |D|\sum_\tau p(\tau\mid\phi)\nabla_\phi r_\phi(\tau).
\end{aligned}$$

關鍵一步：$\frac{e^{r_\phi(\tau)}}{\sum_{\tau'}e^{r_\phi(\tau')}}$ 正好就是 $p(\tau\mid\phi)$。白話：專家軌跡上的獎勵梯度，減去「目前獎勵下的最大熵分佈」上的期望獎勵梯度。

### 4.5 從軌跡到狀態：狀態造訪頻率

[▶ 36:57](https://youtu.be/IEbuJtjqtMU?t=2217)

軌跡機率可以拆開：$p(\tau) = p(s_1)\prod_{t=1}^{|\tau|}\pi(a_t\mid s_t)P(s_{t+1}\mid s_t,a_t)$；又 $r_\phi(\tau)=\sum_{s\in\tau}r_\phi(s)$。代進梯度，改成對狀態求和：

$$\nabla_\phi J(\phi) = \sum_{\tau^*\in D}\sum_{s\in\tau^*}\nabla_\phi r_\phi(s) - |D|\sum_sp(s\mid\phi,T)\,\nabla_\phi r_\phi(s).$$

`【口頭】` 這看起來就像在**匹配資料集裡看到的狀態分佈**。

⚠️ 逐字稿缺字：[▶ 37:44](https://youtu.be/IEbuJtjqtMU?t=2264) 講者口述「正比於 $e$ 的負 $r_\phi$」，應是把成本（cost）和獎勵的慣例混用了；用獎勵時是 $e^{+r_\phi}$。

**狀態密度從哪來**（[▶ 38:31](https://youtu.be/IEbuJtjqtMU?t=2311)）：在**表格式、動態已知、策略 $\pi$ 給定**時，可以用**動態規劃**直接算出狀態分佈（時間索引）：

$$\mu_1(s) = p(s_1=s),\qquad \mu_{t+1}(s) = \sum_{s'}\sum_a\mu_t(s')\,\pi(a\mid s')\,P(s\mid s',a),\quad t=1,\ldots,T,$$
$$p(s\mid\phi,T) = \sum_{t=1}^T\mu_t(s).$$

下一個時間步的狀態分佈，取決於前一個時間步的分佈、策略選動作的機率、和動態。對所有時間步加總，得到每個狀態的（平均）密度。

`【口頭】` 高層次：要讓專家的狀態–動作頻率和「我們的獎勵函數誘導出的」頻率匹配。估一個獎勵函數 → 算出它的最佳策略 → 數那個策略下的狀態–動作分佈；和專家一樣就完成，否則繼續改獎勵、策略和狀態分佈，直到匹配。

**線性獎勵時**（[▶ 42:05](https://youtu.be/IEbuJtjqtMU?t=2525)）：若 $r_\phi(s)=\phi^\top x(s)$，則 $\nabla_\phi r_\phi(s)=x(s)$，梯度化簡成

$$\nabla_\phi J(\phi) = \sum_{\tau\in D}\mu(\tau) - |D|\sum_sp(s\mid\phi,T)\,x(s),$$

也就是**資料中的特徵總和**減去**目前策略下的期望特徵**。

### 4.6 演算法與 L8N2

[▶ 42:55](https://youtu.be/IEbuJtjqtMU?t=2575)

> **最大熵逆向 RL**（假設動態模型已知、獎勵為線性）
> 1. 輸入：專家示範 $D$。
> 2. 初始化 $r_\phi$。
> 3. 給定 $r_\phi$，計算最佳策略 $\pi(a\mid s)$（例如用價值迭代）。
> 4. 計算狀態造訪頻率 $p(s\mid\phi,T)$。
> 5. 計算獎勵模型的梯度：$\nabla J(\phi) = \sum_{\tau\in D}\mu(\tau) - |D|\sum_sp(s\mid\phi,T)\,x(s)$。
> 6. 用一步梯度更新 $\phi$。
> 7. 回到第 3 步。

> **L8N2**：上面演算法的哪些步驟依賴知道動態模型？（可複選）
> (1) 計算最佳策略
> (2) 計算狀態造訪頻率
> (3) 計算梯度
> (4) 都不需要
> (5) 不確定

`【口頭】` 答案變異很大，講者請大家和鄰座討論，並提示回想價值迭代，以及剛才算狀態分佈的動態規劃式子。

**答案：(1) 和 (2)。**（[▶ 48:19](https://youtu.be/IEbuJtjqtMU?t=2899)）

- (1)：用價值迭代算最佳策略，需要獎勵模型**和**動態模型。
- (2)：剛才的動態規劃要用動態模型往前推：現在在這個狀態，下一個時間步的狀態分佈是什麼？
- (3)：算完頻率之後，梯度就不需要動態模型了。

`【口頭】` 但動態模型被大量使用，這是很強的假設：人類醫生或外科醫生做決策時的動態模型，我們不太可能知道；MuJoCo 之類的或許知道，一般則不然。

### 4.7 總結

[▶ 49:02](https://youtu.be/IEbuJtjqtMU?t=2942)

> **最大熵 IRL 總結**
> - 最大熵方法影響非常大。
> - 最初的形式（Ziebart et al.）用線性獎勵，並假設動態模型已知。
> - Check your understanding：行為複製需要這個嗎？（不需要，見 L8N1）
> - Finn et al. 2016〈Guided Cost Learning: Deep Inverse Optimal Control via Policy Optimization〉展示了如何使用一般的獎勵／成本函數，並**移除了需要知道動態模型**的限制。

`【口頭】` Chelsea Finn（現在是 Stanford 教授）博士期間證明可以用深度網路這類一般的獎勵和成本函數，在無法用動態規劃列舉狀態分佈的複雜狀態空間中做，而且不需要動態模型。高層次的挑戰是：很多獎勵模型都和人的行為相容，怎麼辦？「選熵最大的那個」提供了一個做法，在很多情況下很有效。Ziebart 他們用它來建模計程車司機，之後也用在很多地方。

> **模仿學習總結**
> - 模仿學習可以**大幅減少**學到好策略所需的資料量。
> - 仍有挑戰；一個令人興奮的方向是結合逆向 RL／從示範學習與線上 RL。
> - 模仿學習與 RL 之間的理論，見 Sun, Venkatraman, Gordon, Boots, Bagnell（ICML 2017）。

`【口頭】` 有很好的理論研究探討：從最佳示範學習，是否可證地比 RL 設定容易（之後的課會看到樣本複雜度的概念）。

> **要會的**
> - 定義行為複製，以及它和 RL 的不同；
> - 理解最大熵原理、它得到的軌跡分佈，以及怎麼用它學獎勵函數並擬合策略。

`【口頭】` 行為複製一定要很熟，因為非常常用。也要注意：他們**並不宣稱**學到的就是人真正用的獎勵模型，而是「和人的示範相容、且讓分佈熵最大」的那一個，不一定精確對應人的偏好。

---

## 5. 人類回饋

### 5.1 人在迴路中訓練 agent

[▶ 52:46](https://youtu.be/IEbuJtjqtMU?t=3166)

> **用人類輸入訓練 RL agent**：人可以用很多方式幫忙訓練 RL agent。如果想要 RL agent 達到人類表現、和／或符合人類價值，這就很相關。

`【口頭】` 兩種層次：人主動幫 agent 做某個任務（例如教機器人用你要的方式清理廚房流理台）；或是讓大型語言模型**對齊**我們的價值和意圖，提供能在很多任務上形塑行為的資訊。

**例：Sophie's Kitchen**（Thomaz & Breazeal, *Artificial Intelligence* 2008）（[▶ 53:32](https://youtu.be/IEbuJtjqtMU?t=3212)）：教自主 agent 在廚房做菜或做基本任務。`【口頭】` 現在看起來很原始，過去 20 年進步了很多。關鍵洞見：與其讓 agent 自己用 ε-貪婪之類的方法探索，人類大多不是這樣學的，我們有學校、監護人、朋友一直給回饋和幫助。機器人同時從**人類**和**環境**得到兩種輸入（例如東西掉了有成本，做對菜時人說「很好」）。這比較像 DAGGER：人在迴路中一直主動幫忙。

**例：TAMER 框架**（Knox & Stone, 2008）（[▶ 55:07](https://youtu.be/IEbuJtjqtMU?t=3307)）：在 Tetris 上，當時有競爭力的演算法（例如某些策略迭代方法）到第三局還一行都消不掉，要很久才學好。TAMER 用人類回饋**明確學一個獎勵模型**，很快就有好得多的表現。`【口頭】` 也可以做無模型的：用人的訊號更新策略，但不建立參數化的獎勵模型。TAMER 是**基於模型**的做法，明確從人類回饋訓練獎勵模型。但和 DAGGER 一樣的問題：人不會陪你玩幾千局，所以如果讓 agent 練更久，不一定能超越。

### 5.2 成對比較：甜蜜點

[▶ 56:35](https://youtu.be/IEbuJtjqtMU?t=3396)

> **訓練與對齊 RL 策略的人類輸入**：人力投入的光譜
>
> DAGGER／持續教學 ←——— **成對標籤（甜蜜點？）** ———→ 只有示範

`【口頭】` 至少有一個維度（實際上大概是多維的）：一端是「只給我本來就會做、或只做一次的示範」，另一端是 DAGGER 那種持續教學（我願意當 agent 的教練，一直坐在旁邊）。中間是什麼？過去 15 年很多人認為**成對比較（pairwise comparisons）**是甜蜜點：不要求持續教學，但要人做一點事：**比較兩種行為，說哪個比較好**。

**例：比較推薦排序系統**（Yisong Yue 的投影片）（[▶ 57:26](https://youtu.be/IEbuJtjqtMU?t=3446)）：Yisong Yue（現為 Caltech 教授）和他的博士指導教授 Thorsten Joachims 等人在 Cornell 的早期研究。同一個查詢，檢索函數 A 和 B 各給一串結果；Google 或 Bing 想知道哪個比較好，就請人比較（第一筆、第二筆或整個排序）。`【口頭】` 要人給一個純量獎勵很難：CS159 出現在你的搜尋結果裡，值 17.3？2006？還是負 70 億？但人大概能比較，說「這個好一點」。

**例：人機互動的主動偏好學習**（Sadigh, Dragan, Sastry, Seshia, RSS 2017）（[▶ 59:04](https://youtu.be/IEbuJtjqtMU?t=3544)）：訓練車子在路上的行為，怎麼從人那裡知道哪些行為可以接受？`【口頭】` 大多數人會比較喜歡沒有車禍的那個。但開車時想要的所有事情很難寫成目標函數（下冰雹、前車突然停下……）。Dorsa Sadigh 和她的實驗室研究了很多**該給人看哪些偏好對**，才能尊重人的力氣、又能快速了解他們的偏好。

> **成對比較**
> - 通常比手寫獎勵函數容易；
> - 通常比提供純量獎勵容易（「你有多喜歡這則廣告？」）。

`【口頭】` 也比 DAGGER 少很多工作：推薦系統裡「這個查詢最完美的回應是什麼」很難寫，但比較很容易。ChatGPT 是另一個例子。

---

## 6. Bradley–Terry 模型與偏好學習

### 6.1 模型

[▶ 61:11](https://youtu.be/IEbuJtjqtMU?t=3671)

`【口頭】` 和建模純量獎勵一樣，讓人比較偏好時，通常仍然想了解一個**潛在的獎勵模型**：假設人腦中有某個難以說出口的獎勵函數，他們產生的偏好對和它相容，但**有雜訊**（我們都會犯錯）。Bradley–Terry 模型把內在偏好和比較結果連起來。

> **Bradley–Terry 模型（1952）**
> - 已經看過：沒有其他假設時，潛在獎勵模型不唯一。現在聚焦一個特定的結構模型。
> - 先考慮較簡單的 **k 臂吃角子老虎機（k-armed bandits）**：$K$ 個動作 $b_1,b_2,\ldots,b_K$，沒有狀態／情境。
> - 假設人做**有雜訊的成對比較**，偏好 $b_i\succ b_j$ 的機率是
> $$P(b_i\succ b_j) = \frac{\exp(r(b_i))}{\exp(r(b_i))+\exp(r(b_j))} = p_{ij}.$$
> - **遞移**：$p_{ik}$ 由 $p_{ij}$ 和 $p_{jk}$ 決定。
>
> 參見 Yue, Broder, Kleinberg, Joachims〈The K-armed Dueling Bandits Problem〉（JCSS 2012）。

bandit 之後的課會詳細講，現在只要知道：只有動作、沒有狀態，每個動作獎勵不同。

`【課堂討論】`（[▶ 62:46](https://youtu.be/IEbuJtjqtMU?t=3766)）如果我對兩樣東西的獎勵其實一樣，偏好其中一個的機率是多少？講者的例子：深盤披薩 vs 薄餅（她說她其實有偏好，但假設沒有），兩個的內在獎勵都是 +20，因為她很愛披薩。學生：50%。講者：對，它自動正規化。如果其中一個喜歡得多（她確實比較喜歡深盤），例如 100 對 10，機率大概就是 0.9 或 0.95 左右。

⚠️ 逐字稿缺字：[▶ 63:29](https://youtu.be/IEbuJtjqtMU?t=3809) 字幕是「Fisher said」，應是學生的名字或聽錯，從上下文看學生回答的是 50%。

以下**不是逐字稿內容**，是補充講者的數字：若 $r$ 直接是 100 和 10，$\frac{e^{100}}{e^{100}+e^{10}}\approx1$；講者說的「0.9 或 0.95」是直觀的示意，不是代入這兩個數字的結果。

`【口頭】` RLHF 論文在這個模型之上，對人怎麼產生偏好對還有額外假設。Bradley–Terry 大約是 70 年前提出的，很受歡迎，很早就用在推薦系統等地方。

### 6.2 什麼是「最好的」：Condorcet、Copeland、Borda

[▶ 64:21](https://youtu.be/IEbuJtjqtMU?t=3861)

只有 $k$ 個動作時，怎麼定義哪個最好？

> - **Condorcet 贏家**：對**每一個**其他項目 $b_j$，$P(b_i\succ b_j)>0.5$。
> - **Copeland 贏家**：對所有其他項目的**成對勝場數最多**。分數 = 贏過的項目數 − 輸給的項目數。
> - **Borda 贏家**：最大化期望分數；對 $b_j$ 的分數：$b_i\succ b_j$（$P(b_i\succ b_j)>0.5$）得 1，$b_i=b_j$ 得 0.5，$b_i\prec b_j$ 得 0。
>
> 過去 k 臂或 dueling（$k=2$）bandit 的演算法多半聚焦在找 **Copeland 贏家**。

`【口頭】` Condorcet 是很高的門檻：機率不必是 1，但要大於 0.5、要**贏過所有**選項（例如所有披薩中我最喜歡深盤）。Copeland 寬鬆一點：平均而言贏過其他的。Borda 是把勝負離散化。講者提這些，是因為後來有討論：最近的 RLHF 研究和**社會選擇理論、計算經濟學**的想法有什麼關係？我們在計算的底層目標是什麼？怎麼區分 LLM 可能給出的不同回應？

### 6.3 擬合參數

[▶ 66:34](https://youtu.be/IEbuJtjqtMU?t=3994)

有了這些有雜訊的成對比較，想抽出底層的獎勵函數：有了獎勵函數就能找出最好的動作；在 RL 中還能針對它最佳化。

> **擬合 Bradley–Terry 模型的參數**：假設有 $N$ 個形如 $(b_i,b_j,\mu)$ 的 tuple，其中人標記 $b_i\succ b_j$ 時 $\mu(1)=1$，標記 $b_i=b_j$ 時 $\mu(1)=0.5$，$b_j\succ b_i$ 時為 0。用**交叉熵**最大化概似：
> $$\text{loss} = -\sum_{(b_i,b_j,\mu)\in D}\mu(1)\log P(b_i\succ b_j)+\mu(2)\log P(b_j\succ b_i).$$

講義寫成 $P(b_j\succ b_j)$，應為 $P(b_j\succ b_i)$；文字層的負號也遺失了。

`【口頭】` 這就像分類任務，很像**邏輯迴歸**。獎勵模型一般會用深度網路或其他複雜函數參數化，也可以是線性的；找讓概似最大的參數，就得到給定偏好對時的獎勵模型。

以下**不是逐字稿內容**，是補充為什麼像邏輯迴歸：$P(b_i\succ b_j) = \frac{1}{1+e^{-(r(b_i)-r(b_j))}} = \sigma(r(b_i)-r(b_j))$，只依賴獎勵差；所以獎勵整體加一個常數不改變任何偏好機率，這也是一種不可辨識性。

### 6.4 從偏好到 RL 的獎勵模型

[▶ 68:07](https://youtu.be/IEbuJtjqtMU?t=4087)

> **偏好到 RL 的獎勵建模**：也可以對**軌跡**做。
> - 考慮兩條軌跡 $\tau^1=(s_0,a_7,s_{14},\ldots)$ 和 $\tau^2=(s_0,a_6,s_{12},\ldots)$。
> - 令 $R^1=\sum_{i=0}^{T-1}r_i^1$ 為軌跡 $\tau^1$ 的（潛在、未觀察到的）獎勵總和，$R^2$ 同理。
> - 定義人偏好 $\tau^1\succ\tau^2$ 的機率：
> $$\hat P[\tau^1\succ\tau^2] = \frac{\exp\sum_{i=0}^{T-1}r_i^1}{\exp\sum_{i=0}^{T-1}r_i^1+\exp\sum_{i=0}^{T-1}r_i^2}.$$
> - **用學到的獎勵模型，再用這個模型跑 PPO。**

`【口頭】` 和最大熵很像：軌跡的獎勵就是加總；獎勵越高就越被偏好，用同一個模型。基本上把它當成 bandit，只是兩個「臂」是兩條軌跡。流程：請人比較軌跡 → 學獎勵模型 → 用學到的獎勵模型做 PPO 之類的策略最佳化。

---

## 7. RLHF：從後空翻到 ChatGPT

[▶ 69:33](https://youtu.be/IEbuJtjqtMU?t=4173)

> **從人類回饋的強化學習**：學後空翻。「需要人類評估者提供 **900 bits** 的回饋才學會後空翻。」
> Christiano et al. 2017〈Deep Reinforcement Learning from Human Preferences〉

`【口頭】` 更精確的名字是「從人類偏好的深度 RL」。給人看兩段小片段：左邊還是右邊比較像在做後空翻？人只是一直點左、右、左、右，不必說後空翻的獎勵函數是什麼，只要說「這個看起來比較接近」。只需要大約 900 個例子就學會後空翻，相當厲害，特別是和深度 Q-learning 學 Atari 要用到的資料量（真的是數百萬）相比。

`【口頭】` **作業 3** 會同時做 RLHF 和 DPO，這是第一次出這個作業，講者很興奮。不用自己標偏好，會給一個資料集。

`【口頭】`（[▶ 71:09](https://youtu.be/IEbuJtjqtMU?t=4269)）那篇 2017 年的論文當時有人注意，但講者覺得很多方面直到最近才有大量相關研究。

> **RLHF 流程的高層實例化**（取自 Tatsu Hashimoto 的 CS224N 第 11 講）
> - 第一步：**指令微調（instruction tuning）**！
> - 第二、三步：**最大化獎勵**（但怎麼做？）

講者說第一天課就給大家看過這張圖：ChatGPT 怎麼用 RLHF？

1. 蒐集**示範資料**做監督式學習。`【口頭】` 這基本上就是我們說的**行為複製**。
2. 蒐集**比較資料**，訓練**獎勵模型**。不一定只比兩個，可以請標註者排序例如四個回應，模型可以推廣到這種情況。
3. 用 **PPO** 更新大型語言模型。

`【口頭】`（[▶ 72:22](https://youtu.be/IEbuJtjqtMU?t=4342)）重要的一點：這其實是一種**元強化學習（meta-RL）**。不像訓練某個東西只做一個任務（例如後空翻），他們想學一個**涵蓋人們可能想用 LLM 做的所有任務**的獎勵函數。這是多任務問題：給一個新的提示（「寫一個關於青蛙的故事」），希望 agent 表現好，而這很可能是資料裡從沒見過的任務。以前會被視為多任務設定的東西，現在被提升成「你的任務就是做人類想用 ChatGPT 做的任何事」。怎麼訓練一個對所有這些都好的獎勵模型？下週繼續（客座演講之前或之後），基本上完全依照剛才的框架。

---

## 8. 一頁速查表

**L8N1**：最大化下界可確保單調改進（對）；行為複製不需要動態模型；DAGGER 需要持續互動。

**最大熵原理**：在和資料一致的分佈中選熵最大的。

**最大熵 IRL**：
$$\max_p-\sum_\tau p(\tau)\log p(\tau)\ \text{s.t.}\ \mathbb{E}_p[r_\phi(\tau)]=\mathbb{E}_{\hat P}[r_\phi(\tau)],\ \sum p=1\ \Longrightarrow\ p(\tau\mid\phi)=\frac{e^{r_\phi(\tau)}}{Z(\phi)}.$$
關鍵一步：Lagrange 乘數，對 $p(\tau)$ 求導、令為 0、取指數。

**最大概似**：$J(\phi)=\sum_{\tau^*\in D}r_\phi(\tau^*)-|D|\log Z(\phi)$，
$$\nabla_\phi J = \sum_{\tau^*\in D}\nabla r_\phi(\tau^*)-|D|\,\mathbb{E}_{p(\tau\mid\phi)}[\nabla r_\phi(\tau)].$$
線性獎勵：資料的特徵總和 − $|D|\sum_sp(s\mid\phi,T)x(s)$。

**狀態頻率（動態規劃）**：$\mu_{t+1}(s)=\sum_{s',a}\mu_t(s')\pi(a\mid s')P(s\mid s',a)$，$p(s\mid\phi,T)=\sum_t\mu_t(s)$。

**演算法**：初始化 $r_\phi$ → 價值迭代求最佳策略 → 算狀態頻率 → 梯度步 → 重複。需要動態模型的步驟：求最佳策略、算狀態頻率（L8N2）。Finn et al. 2016 移除了這個需求。

**人類回饋光譜**：DAGGER（持續教學）↔ 成對比較（甜蜜點）↔ 只有示範。

**Bradley–Terry**：
$$P(b_i\succ b_j)=\frac{e^{r(b_i)}}{e^{r(b_i)}+e^{r(b_j)}}=\sigma(r(b_i)-r(b_j)),$$
遞移；用交叉熵擬合（像邏輯迴歸）。軌跡版：把 $r$ 換成軌跡獎勵總和。

**贏家**：Condorcet（贏過所有）⊂ Copeland（勝場最多）；Borda（期望分數最高）。

**RLHF**：示範 → 監督式微調（行為複製）；比較 → 獎勵模型；PPO 最佳化。後空翻只需約 900 bits 回饋。

---

## 9. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 重新參數化消掉討厭參數（Jaynes 的觀察） | 第 09 集：DPO 把獎勵模型消掉，直接最佳化策略 |
| Bradley–Terry、獎勵模型、PPO | 第 09 集：RLHF 的完整流程、作業 3 |
| k 臂 bandit、dueling bandit | 第 11–13 集：bandit 與高資料效率探索 |
| 從示範／觀察資料學習 | 第 10 集：離線 RL |
| 對齊人類價值、社會選擇 | 第 15 集：獎勵與價值對齊 |

---

## 附：本集一句話總結

> **獎勵從示範中不可辨識，最大熵逆向 RL 選「和專家期望獎勵一致、但熵最大」的軌跡分佈，推導出它是指數族 $p(\tau)\propto e^{r_\phi(\tau)}$，於是學獎勵變成最大概似問題，梯度是專家特徵減去目前策略下的期望特徵（原始版本需要動態模型）。人類回饋中，成對比較介於持續教學和只給示範之間；用 Bradley–Terry 模型從偏好擬合獎勵模型、再用 PPO 最佳化，就是 RLHF，從學後空翻一路到 ChatGPT。**

---

## ⚠️ 待確認清單

無。

---

*筆記依據 Emma Brunskill「CS234 Reinforcement Learning（Stanford, Spring 2024）」Lecture 8 錄影逐字稿（YouTube 人工字幕 `en-US`，1:13:59）與課後講義 `lecture8post.pdf` 整理。*
