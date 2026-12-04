---
course: Reinforcement Learning（Stanford CS234, Spring 2024）
episode: 13
lecture: Lecture 13 – Fast RL Part III（MDP 中的高效探索）
date: 待補（2024 春季第七週，星期三）
video: https://youtu.be/pc7oayCSZmQ
notes: 講義 lecture13post.pdf；課本 BA Ch.19（線性 bandit，講義指定）
---

# 第 13 集 · Lecture 13：快速強化學習 III（MBIE-EB、模擬引理、PSRL、泛化與探索） [▶ 影片](https://youtu.be/pc7oayCSZmQ)

← 上一集：[12-fast-rl-2](12-fast-rl-2.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[14-monte-carlo-tree-search](14-monte-carlo-tree-search.md) →

> **課程**：CS234 Reinforcement Learning，Stanford，Spring 2024 — 第 13 集
> **講者**：Emma Brunskill
> **來源**：YouTube 錄影逐字稿（1:10:21，人工上傳字幕 `en-US`）＋ 課後講義 `lecture13post.pdf` ＋ Lattimore & Szepesvári《Bandit Algorithms》（BA）Ch.19
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義和課本沒有
> - `【Q&A】` 學生主動提問與回答
> - `【課堂討論】` 講者問、學生答
> - `【講義補充】` 講義上有、課堂沒講
> - `【課本補充】` BA 有、課堂沒講
> - `【論文補充】` 講者點名的論文，課堂沒細講
> - `⚠️ 逐字稿缺字` 字幕聽錯、掉字，或講者口誤
> - `⚠️ 待確認` 查不清楚的地方，列在最後的清單

> **注意**：
> - 這堂課教室的投影接頭一直有問題，中間 CYU 的討論有一段字幕標成 `[AUDIO OUT]`，CYU 的解答只有講義上的版本，講者沒有逐題解釋。
> - 講義寫「With a few slides from David Silver」，依 BRIEF 只用講義本身。
> - 模擬引理（Simulation Lemma）的推導是講者在白板上寫的，講義只給出 2023 冬季 problem session 的連結；依 BRIEF 不使用那份外部資料，推導依逐字稿重建。
> - BRIEF 指定本集參考 BA Ch.35「視內容」；本集內容沒有用到 Ch.35，改引講義自己點名的 BA Ch.19（線性情境式 bandit）。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 複習題：Beta 先驗與 Thompson 抽樣](#1-複習題beta-先驗與-thompson-抽樣)
- [2. 應用：用 RL 批改 Breakout 作業](#2-應用用-rl-批改-breakout-作業)
- [3. MDP 中的快速 RL：框架與方法](#3-mdp-中的快速-rl框架與方法)
- [4. MBIE-EB：表格式 MDP 的樂觀](#4-mbie-eb表格式-mdp-的樂觀)
- [5. MDP 的 PAC](#5-mdp-的-pac)
- [6. 模擬引理](#6-模擬引理)
- [7. 貝氏 MDP：PSRL](#7-貝氏-mdppsrl)
  - [7.1 CYU：MDP 中的策略性探索](#71-cyumdp-中的策略性探索)
  - [7.2 為什麼每個 episode 只抽一次：避免反覆橫跳](#72-為什麼每個-episode-只抽一次避免反覆橫跳)
  - [7.3 Seed sampling 與並行 PSRL](#73-seed-sampling-與並行-psrl)
- [8. 泛化與策略性探索](#8-泛化與策略性探索)
  - [8.1 情境式 bandit 與線性模型](#81-情境式-bandit-與線性模型)
  - [8.2 深度 RL 中的樂觀：獎勵項](#82-深度-rl-中的樂觀獎勵項)
  - [8.3 深度 RL 中的 Thompson 抽樣](#83-深度-rl-中的-thompson-抽樣)
- [9. 多任務的元探索：DREAM、DPT](#9-多任務的元探索dreamdpt)
- [10. 總結](#10-總結)
- [11. 一頁速查表](#11-一頁速查表)
- [12. 與後續集數的連結](#12-與後續集數的連結)

---

## 0. 這堂課要做什麼

快速／高效 RL 的最後一堂。前兩集在 bandit 上建立了框架（regret、PAC、Bayesian regret）和方法（樂觀、Thompson 抽樣）；這一集把它們搬到**表格式 MDP**：樂觀的 **MBIE-EB**（以及證明中用到的**模擬引理**）、貝氏的 **PSRL**；再談**大狀態空間**下怎麼結合泛化與探索（線性情境式 bandit、深度 RL 的獎勵項、近似後驗抽樣），最後是**多任務的元探索**。

| 主題 | 時間 | 講義 |
|---|---|---|
| 複習題 | 00:05–04:00 | Refresh Your Knowledge |
| 應用：批改 Breakout 作業 | 04:00–10:06 | — |
| 框架與方法回顧 | 10:06–11:34 | 「Settings, Frameworks & Approaches」「Fast RL in MDPs」 |
| MBIE-EB | 11:34–17:30 | 「Model-Based Interval Estimation with Exploration Bonus」 |
| MDP 的 PAC | 17:30–20:34 | 「Framework: PAC for MDPs」「MBIE-EB is a PAC RL Algorithm」 |
| 模擬引理 | 20:34–33:58 | 「One of the key ideas: Simulation Lemma」 |
| 貝氏 MDP、PSRL、CYU | 33:58–45:44 | 「Refresher: Bayesian Bandits」到 CYU |
| 每個 episode 抽一次、seed sampling | 45:44–54:11 | 「Seed Sampling and Concurrent PSRL」 |
| 泛化：情境式 bandit | 54:11–61:03 | 「Generalization and Strategic Exploration」到「Learning in Linear Contextual MABs」 |
| 深度 RL 的樂觀與 Thompson 抽樣 | 61:03–65:36 | 「Generalization and Optimism」到「…Thompson Sampling」 |
| 元探索、總結 | 65:36–70:21 | 「Meta-Learning for RL Exploration」到「Summary」 |

---

## 1. 複習題：Beta 先驗與 Thompson 抽樣

[▶ 00:05](https://youtu.be/pc7oayCSZmQ?t=5)

> **第一組**：手臂 1 的先驗是 $\text{Beta}(1,2)$（左圖），手臂 2 是 $\text{Beta}(1,1)$（右圖）。選出所有正確的：
> (1) 抽到 3 個參數 0.1、0.5、0.3，它們比較可能來自 $\text{Beta}(1,2)$ 而不是 $\text{Beta}(1,1)$
> (2) 抽到 3 個參數 0.2、0.5、0.8，它們比較可能來自 $\text{Beta}(1,1)$ 而不是 $\text{Beta}(1,2)$
> (3) 如果先驗是 $\text{Beta}(1,1)$，真正的 Bernoulli 參數不可能是 0
> (4) 不確定
>
> **第二組**：同樣的先驗，真實參數是手臂 1 $\theta_1=0.4$、手臂 2 $\theta_2=0.6$。TS = Thompson 抽樣。
> (1) TS 可能抽到 $\theta=0.5$（手臂 1）和 $\theta=0.55$（手臂 2）
> (2) 對抽到的 $(0.5,0.55)$，TS 相對於所有手臂的真實參數都是樂觀的
> (3) 對抽到的 $(0.5,0.55)$，TS 這一回合會選到真正的最佳手臂

**答案：第一組 (1) 對 (2) 對 (3) 錯；第二組 (1) 對 (2) 錯 (3) 對。**（[▶ 02:20](https://youtu.be/pc7oayCSZmQ?t=140)）

- 第一組 (1)：$\text{Beta}(1,2)$ 偏向較常得到 0 的手臂（質量偏向低 $\theta$），比較可能抽到這三個值。(2)：均勻分佈下比較可能抽到散開的值。(3) 錯：$\text{Beta}(1,1)$ 是 0 到 1 之間的均勻分佈，真實參數可以是 0、1 或任何中間值。
- 第二組 (1)：給定這些先驗，兩個值都可能抽到。(2) 錯：手臂 2 抽到 0.55 低於真值 0.6。這題要你反思：**Thompson 抽樣不保證給出上信賴界**，它可能只是抽出一個和先驗一致的參數。(3) 對：0.55 > 0.5，剛好選到真正最佳的手臂 2。

---

## 2. 應用：用 RL 批改 Breakout 作業

[▶ 04:00](https://youtu.be/pc7oayCSZmQ?t=240)

`【口頭】` 和 Chelsea Finn 以及一群研究生合作的應用：

- Stanford（以及 code.org 等很多地方）有一份作業是讓學生**自己寫出 Breakout 遊戲**。和課堂設定相反：不是給定環境訓練 agent，而是學生在寫環境。很吸引人，教很多入門 CS 概念。
- 問題：要讓學生從作業學到東西，需要**回饋**，也就是批改。評分標準有很多項（擋板畫得對嗎？球畫得對嗎？反彈符合預期的轉移動態嗎？）。目前要有人去玩這個遊戲，等於批改者在腦中設計一個**策略**來玩，以揭露遊戲動態是否正確。
- 不能用一般的單元測試，因為要知道遊戲在不同情境下的行為，可能要好幾個動作才到得了那個情境。大約每份 8 分鐘，一門課 300 份、code.org 上更多，非常耗人力，所以有些地方乾脆不批改，學生做了有趣的作業卻沒有回饋。
- 難處：隨機的設定、沒有簡單的啟發式、可能有多個錯誤。
- 講者和學生 Chris（另一位教授）幾年前開始想：能不能設計一個 RL agent 來玩，**探索**遊戲的各個部分，找出程式寫得對不對？之後主要作者 Evan 把它延伸到評分標準項目，把它表述成**元強化學習與探索**：學一個 RL 策略，讓它在新環境中能很快地用行為來批改。這就是高效探索的用武之地：不希望花 20 分鐘才批完一份。
- 一系列 NeurIPS 論文：第一篇證明做得到，第二篇（Evan）做明確的快速探索，之後合作；最近發表的論文顯示和人類結合時能顯著減少批改時間並提高準確度。之後會回到 DREAM 和元探索。

⚠️ 逐字稿缺字：[▶ 07:11](https://youtu.be/pc7oayCSZmQ?t=431) 字幕「Chris Pietsch」，從「另一位教授」的上下文看應是 Stanford 的 Chris Piech；[▶ 08:42](https://youtu.be/pc7oayCSZmQ?t=522) 字幕「NURBS paper」應為 NeurIPS。

---

## 3. MDP 中的快速 RL：框架與方法

[▶ 10:06](https://youtu.be/pc7oayCSZmQ?t=606)

> **設定、框架與方法**（這三堂課）
> - 設定：bandit（單一決策）、MDP
> - 框架：正式評估 RL 演算法品質的標準。目前看過：實驗評估、漸近收斂、regret、PAC
> - 方法：在某個設定下達成特定標準的演算法類別。目前在多臂吃角子老虎機上看過的探索方法：貪婪、ε-貪婪、樂觀、Thompson 抽樣
> - 目標：在大型、複雜領域中快速、高效的 RL

> **MDP 中的快速 RL**：非常相似的框架和方法也適用
> - 框架：regret、Bayesian regret、PAC
> - 方法：面對不確定性時樂觀、機率匹配／Thompson 抽樣

`【口頭】` 刻意先講 bandit，因為樂觀和後驗抽樣的想法可以搬到表格式 MDP，再小心地延伸到函數近似。

---

## 4. MBIE-EB：表格式 MDP 的樂觀

[▶ 11:34](https://youtu.be/pc7oayCSZmQ?t=694)

> **帶探索獎勵項的模型式區間估計（Model-Based Interval Estimation with Exploration Bonus，MBIE-EB）**（Strehl and Littman, *J. of Computer and System Sciences* 2008）
> 1. 給定 $\epsilon,\delta,m$
> 2. $\beta = \frac{1}{1-\gamma}\sqrt{0.5\ln(2|S||A|m/\delta)}$
> 3. $n_{sas}(s,a,s')=0,\ \forall s\in S,a\in A,s'\in S$
> 4. $rc(s,a)=0,\ n_{sa}(s,a)=0,\ \tilde Q(s,a)=\frac{1}{1-\gamma},\ \forall s\in S,a\in A$
> 5. $t=0,\ s_t=s_{init}$
> 6. loop
> 7. 　$a_t=\arg\max_{a\in A}\tilde Q(s_t,a)$
> 8. 　觀察獎勵 $r_t$ 和狀態 $s_{t+1}$
> 9. 　$n_{sa}(s_t,a_t)\mathrel{+}=1$，$n_{sas}(s_t,a_t,s_{t+1})\mathrel{+}=1$
> 10. 　$rc(s_t,a_t)=\frac{rc(s_t,a_t)(n_{sa}(s_t,a_t)-1)+r_t}{n_{sa}(s_t,a_t)}$
> 11. 　$\hat R(s_t,a_t)=rc(s_t,a_t)$，$\hat T(s'\mid s_t,a_t)=\frac{n_{sas}(s_t,a_t,s')}{n_{sa}(s_t,a_t)},\ \forall s'\in S$
> 12. 　while 還沒收斂 do
> 13. 　　$\tilde Q(s,a)=\hat R(s,a)+\gamma\sum_{s'}\hat T(s'\mid s,a)\max_{a'}\tilde Q(s',a')+\frac{\beta}{\sqrt{n_{sa}(s,a)}},\ \forall s\in S,a\in A$
> 14. 　end while
> 15. end loop
>
> （講義的符號在文字層有缺漏，依標準寫法補齊；第 13 行的 $\gamma$ 在文字層缺失。）

`【口頭】`（[▶ 12:22](https://youtu.be/pc7oayCSZmQ?t=742)）
- 不是最早的表格式 MDP 高效探索演算法，但是**最典型**的之一，說明了很多好想法。
- 這是**上信賴界**演算法，要對 **Q 函數**建一個樂觀的上界。它是**模型式**的：建構對獎勵函數和動力學模型的樂觀估計（對動力學「樂觀」是什麼意思不太明顯，等一下說）。
- 維護 $(s,a)$ 和 $(s,a,s')$ 的次數；這和前幾週的**確定性等價（certainty equivalence）**規劃一樣。獎勵用經驗平均，最接近 bandit；動力學也用經驗估計。
- 做 Bellman 備份時，不像確定性等價那樣只用經驗估計，而是**加上獎勵項**，像 Hoeffding 那樣。有很多 MBIE 的變體，這裡挑用獎勵項的版本。
- 某個 $(s,a)$ 很少去過，次數小，獎勵項就很大。和 bandit 的**關鍵差異**是這是 **Bellman 備份**：對所有狀態動作反覆做很多次。
- $\beta$ 裡有 $\frac{1}{1-\gamma}$：獎勵在 0 到 1 之間時，可以想成「時間長度 $H$ × 那個特殊項 ÷ $\sqrt{(s,a)\text{ 的次數}}$」。
- 直觀：假裝從很少去過的 $(s,a)$ 出發的期望折扣回報**高很多**。反覆備份會把這份樂觀**往回傳播**，形成一個把你帶往少去區域的策略。在同一個 MDP 裡跑很多 episode 時，它會驅使你覆蓋狀態動作空間（只要那裡**可能**有好獎勵）。

---

## 5. MDP 的 PAC

[▶ 17:30](https://youtu.be/pc7oayCSZmQ?t=1050)

> **框架：MDP 的 PAC**
> 給定 $\epsilon$ 和 $\delta$，RL 演算法 $\mathcal A$ 是 PAC 的，如果除了 $N$ 步以外，演算法在時間步 $t$ 選的動作 $a_t$ 都是 ε-接近最佳動作的，其中 $N$ 是 $\big(|S|,|A|,\frac{1}{1-\gamma},\frac1\epsilon,\frac1\delta\big)$ 的多項式函數。
> 所有演算法都滿足嗎？

`【口頭】` 不是：例如隨機行動的話會永遠犯錯。MBIE-EB 是 PAC 演算法：令 $\mathcal A_t$ 表示 MBIE-EB 在時間 $t$ 的策略、$s_t$ 是時間 $t$ 的狀態，以高機率，演算法所選動作的價值至少是該狀態最佳動作的價值減 $\epsilon$，除了有限步以外都成立；這個步數是 $|S|$、$|A|$、$\frac1\epsilon$、$\frac{1}{1-\gamma}$ 的多項式。（講義上 MBIE-EB 的 PAC 定理是圖片，文字層只有標題，確切的多項式本筆記不重建。）

**代數字看看**（[▶ 18:58](https://youtu.be/pc7oayCSZmQ?t=1138)）：講者總是鼓勵學生把界代進數字。$|S|=10$、$|A|=10$、$\epsilon=0.1$、$\gamma=0.9$，大約是 $10^3\times10^9=10^{12}$。也就是在這個 10 狀態的 MDP 上，保證只在 $10^{12}$ 個時間步犯錯。

`【口頭】` 希望 10 個狀態的網格世界可以學得快得多。這些界雖然正式地說是 PAC，可能非常**保守**。實務上樂觀演算法常常效果很好；界不是說你會犯這麼多錯，只是上界。代數字有助於判斷它相對實際表現有多緊。

---

## 6. 模擬引理

[▶ 20:34](https://youtu.be/pc7oayCSZmQ?t=1234)

> **關鍵想法之一：模擬引理（Simulation Lemma）**
> 界定**動力學和獎勵模型的誤差**造成的**價值函數誤差**。

`【口頭】` 這是高效探索的核心想法之一：把模型的準確度和學到的 Q 函數的準確度連起來。只要預測模型夠好，就能把預測模型的誤差連回價值函數。

**設定**（表格式；講者的一個證明版本）：固定策略 $\pi$，兩個 MDP（MDP 1、MDP 2），獎勵函數和動力學可能略有不同：

- 獎勵：$\|R_1-R_2\|_\infty\le\alpha$（$\infty$-範數就是有限狀態空間中兩個獎勵函數差最多的地方；例如一個給 1、2、7、3，另一個給 2、6、1、7，找差最多的狀態）；
- 動力學：$|T_1(s'\mid s,a)-T_2(s'\mid s,a)|$ 也有界，界為 $\beta$。

`【口頭】` 為什麼重要：$R_1$ 可以是**經驗估計**的獎勵、$R_2$ 是**真實未知**的獎勵，Hoeffding 給出 $\alpha$ 的上界；動力學誤差也類似。所以問題是：代入經驗估計的獎勵和動力學模型，算出的 Q 函數離真實的能有多遠？

**推導**（[▶ 23:42](https://youtu.be/pc7oayCSZmQ?t=1422)）：用 Q 函數的定義寫出差：

$$Q_1^\pi(s,a)-Q_2^\pi(s,a) = R_1(s,a)+\gamma\sum_{s'}T_1(s'\mid s,a)V_1^\pi(s') - R_2(s,a)-\gamma\sum_{s'}T_2(s'\mid s,a)V_2^\pi(s').$$

三角不等式，獎勵項 $\le\alpha$：

$$|Q_1^\pi(s,a)-Q_2^\pi(s,a)| \le \alpha + \gamma\Big|\sum_{s'}T_1(s')V_1^\pi(s')-\sum_{s'}T_2(s')V_2^\pi(s')\Big|.$$

（$T_i(s')$ 是 $T_i(s'\mid s,a)$ 的簡寫。）**加減同一項** $\sum_{s'}T_1(s')V_2^\pi(s')$，讓每一項只在動力學或只在價值函數上不同：

$$\le \alpha + \gamma\sum_{s'}T_1(s')\big|V_1^\pi(s')-V_2^\pi(s')\big| + \gamma\sum_{s'}\big|T_1(s')-T_2(s')\big|\,V_2^\pi(s').$$

- 第一個和是遞迴項：令 $\Delta$ 是價值函數（等價地 Q 函數）在所有狀態動作上的**最大差**，$\sum_{s'}T_1(s')|V_1^\pi-V_2^\pi|\le\Delta$。
- 第二個和用價值函數有上界：$V^\pi\le V_{max}=\frac{R_{max}}{1-\gamma}$（每步都拿最大獎勵）。把 $V_{max}$ 提出來，剩下動力學模型的差，界為 $\beta$。

因為對所有狀態動作都要成立，左邊取最大值：

$$\Delta \le \alpha + \gamma\Delta + \gamma V_{max}\beta\ \Rightarrow\ (1-\gamma)\Delta \le \alpha+\gamma V_{max}\beta\ \Rightarrow\ \Delta \le \frac{1}{1-\gamma}\big(\alpha+\gamma V_{max}\beta\big).$$

> **結論**：同一個策略在兩個模型下的價值函數的最大誤差，被 $\frac{1}{1-\gamma}\times$（獎勵模型誤差 ＋ $\gamma\times$ 最大價值 × 動力學模型誤差）界住。

`【口頭】`（[▶ 30:38](https://youtu.be/pc7oayCSZmQ?t=1838)）這是模擬引理的一個版本，在很多更進階、更複雜的設定中也會用到。關鍵：能界定動力學模型和獎勵函數的誤差，Q 函數就不會差太多。所以探索、把預測模型學得更好時，價值函數也同時越來越準。PAC 演算法的證明常用它說明：不可能在某些狀態動作上無限地學，價值函數卻不越來越準。

⚠️ 逐字稿缺字：[▶ 29:42](https://youtu.be/pc7oayCSZmQ?t=1782) 字幕最後一步是「delta is less than or equal to 1 over gamma alpha plus …」，從前一行 $(1-\gamma)\Delta\le\dots$ 看應為 $\frac{1}{1-\gamma}$，講者在 [▶ 30:38](https://youtu.be/pc7oayCSZmQ?t=1838) 的總結也說「1 over 1 minus gamma」。

`【Q&A】`（[▶ 31:35](https://youtu.be/pc7oayCSZmQ?t=1895)）**這裡定義 $\Delta$ 是價值函數的差，為什麼也能代表 Q 函數的差？** 因為這是上界，而且要對所有可能到的狀態動作成立；對任何狀態都成立，可以令 $a=\pi(s)$。

`【Q&A】`（[▶ 32:19](https://youtu.be/pc7oayCSZmQ?t=1939)）**要不要乘上狀態數？動力學的界只是對一個狀態，證明卻對很多狀態求和。** 講者：這裡是假設對每一個 $s'$ 都有界。狀態數通常出現在：要多少資料才能達到這個界、而且要對每一個狀態動作對都成立（加上聯集界），才能得到夠小的信賴區間；模擬引理本身沒有狀態空間，它不告訴你需要多少樣本，那是證明的另一部分。可以想像用類似 Hoeffding 的方法，算出動力學模型要多少樣本才能讓誤差夠小；高斯等其他參數模型也可以。

⚠️ 待確認：如果 $\beta$ 是**逐 $s'$** 的界（$|T_1(s'\mid s,a)-T_2(s'\mid s,a)|\le\beta$，講者口述的設定），則 $\sum_{s'}|T_1(s')-T_2(s')|\le|S|\beta$，結論裡應出現 $|S|$；如果 $\beta$ 界的是兩個轉移分佈的 **$L_1$ 距離** $\sum_{s'}|T_1(s'\mid s,a)-T_2(s'\mid s,a)|$，結論就沒有 $|S|$。講者回答學生時沒有區分這兩者；講義指向的 problem session 版本依 BRIEF 未查閱。

---

## 7. 貝氏 MDP：PSRL

[▶ 33:58](https://youtu.be/pc7oayCSZmQ?t=2038)

前面都沒有用到先驗。現在把上一集的貝氏想法搬到 MDP。

> **複習：貝氏 bandit**：利用獎勵的先驗知識 $p[\mathcal R]$；計算獎勵的後驗 $p[\mathcal R\mid h_t]$；用後驗指導探索（貝氏 UCB、Thompson 抽樣）；先驗準確時表現更好。
> **複習：Bernoulli bandit**：Beta 是 Bernoulli 的共軛；先驗 $\text{Beta}(\alpha,\beta)$，觀察到 $r\in\{0,1\}$ 後更新為 $\text{Beta}(r+\alpha,1-r+\beta)$。
> **複習：bandit 的 Thompson 抽樣**（見第 12 集）。

> **貝氏模型式 RL**
> - 維護 **MDP 模型**的後驗分佈；
> - 同時估計轉移和獎勵 $p[P,\mathcal R\mid h_t]$，$h_t=(s_1,a_1,r_1,\dots,s_t)$ 是歷史；
> - 機率匹配（Thompson 抽樣）。

> **Thompson 抽樣：模型式 RL**
> Thompson 抽樣實現機率匹配：
> $$\pi(s,a\mid h_t) = \mathbb P\big[Q(s,a)\ge Q(s,a'),\ \forall a'\neq a\mid h_t\big] = \mathbb E_{P,\mathcal R\mid h_t}\Big[\mathbb 1\big(a=\arg\max_{a\in A}Q(s,a)\big)\Big].$$
> - 用貝氏定理計算後驗 $p[P,\mathcal R\mid h_t]$
> - 從後驗**抽一個 MDP** $P,\mathcal R$
> - 用喜歡的規劃演算法**解這個 MDP**，得到 $Q^*(s,a)$
> - 選抽樣 MDP 的最佳動作 $a_t=\arg\max_{a\in A}Q^*(s_t,a)$

`【口頭】`（[▶ 36:23](https://youtu.be/pc7oayCSZmQ?t=2183)）表格式時，可以對每個狀態動作維護一個獎勵模型、各自抽樣。bandit 抽完參數馬上知道怎麼做（哪個硬幣比較常給 1 就選哪個）；MDP 抽到動力學和獎勵模型後還不知道怎麼做，要**解規劃問題**（例如價值迭代）得到 $Q^*$，計算量比 bandit 多很多。

> **強化學習的後驗抽樣（Posterior Sampling for RL，PSRL）**（Osband, Russo, Van Roy, NeurIPS 2013）
> 1. 對每個 $(s,a)$ 初始化動力學和獎勵模型的先驗 $p(R_{as})$、$p(T(s'\mid s,a))$
> 2. 初始化狀態 $s_0$
> 3. for $k\in1{:}K$（episode 數）do
> 4. 　抽一個 MDP $M$：
> 5. 　for 每個 $(s,a)$ do
> 6. 　　抽一個動力學模型 $T(s'\mid s,a)$
> 7. 　　抽一個獎勵模型 $R(s,a)$
> 8. 　end for
> 9. 　計算 $Q^*_M$，MDP $M$ 的最佳價值
> 10. 　for $t\in1{:}H$ do
> 11. 　　$a_t=\arg\max_{a\in A}Q^*_M(s_t,a)$
> 12. 　　觀察獎勵 $r_t$ 和下一個狀態 $s_{t+1}$
> 13. 　end for
> 14. 　用貝氏定理更新後驗 $p(R_{a_ts_t}\mid r_t)$、$p(T(s'\mid s_t,a_t)\mid s_{t+1})$
> 15. end for

`【口頭】`（[▶ 37:53](https://youtu.be/pc7oayCSZmQ?t=2273)）
- Ian Osband、Dan Russo 和 Stanford 的 Ben Van Roy 在 Stanford 時提出的。
- 每個 episode 開始時，對每個狀態動作對抽動力學模型和獎勵模型，算出這個抽樣 MDP 的 $Q^*$，**整個 episode 都照它做**（假設 episode 有限長 $H$）；episode 結束後用所有資料更新後驗。
- 獎勵模型的更新和上一集一樣（更新次數）。
- 動力學模型：通常用 **Dirichlet** 模型，它是**多項分佈（multinomial）**的共軛先驗。多項分佈表示從目前狀態動作到每個下一狀態的機率（加總為 1），每個 $(s,a)$ 一個；貝氏的部分是不知道這些參數、對它們放先驗。例：在 $s_1$ 採取 $a_1$，觀察到去 $s_3$ 七次、去 $s_7$ 兩次，episode 結束後用這些資料更新 Dirichlet，很像 Beta 的情況。不要求在這門課做（有些人的專題可能會用），重點是它共軛，後驗和先驗同族，可以拿來抽多項分佈，也就是抽動力學模型。
- 和之前相比，關鍵是：**行動前**要抽整個 MDP 並算出最佳價值，這些計算都在 episode 開始前做。

`【Q&A】`（[▶ 41:56](https://youtu.be/pc7oayCSZmQ?t=2516)）**「抽 MDP」和「抽動力學與獎勵模型」那段有點混淆？** 那段只是在解釋：給定已知的狀態動作空間和折扣因子，只要對每個狀態動作對指定動力學模型和獎勵模型，就完全指定了一個 MDP。

### 7.1 CYU：MDP 中的策略性探索

[▶ 42:40](https://youtu.be/pc7oayCSZmQ?t=2560)

`【口頭】` bandit 是每次觀察後都更新後驗；PSRL 只每 $H$ 步更新一次。可能是為了計算，也可能有別的原因，值得想一想。

> **CYU：Fast RL III**
> **MDP 中的策略性探索**（選出所有正確的）：
> (1) 其實不重要，因為資料的分佈和所遵循的策略無關
> (2) 可以對可能的動力學和獎勵模型**都**取樂觀，以算出一個樂觀的 Q 函數
> (3) 如果做出不夠接近最佳的決策的時間步數，保證少於問題參數（狀態空間大小等）的**指數**函數，就稱為 PAC
>
> **在所示的表格式 MDP Thompson 抽樣演算法中**：
> (1) TS 抽樣獎勵模型參數，動力學模型參數用經驗平均也能得到同樣的表現
> (2) 可以在每次後驗更新時做 MDP 規劃
> (3) 每一步的計算成本永遠和 Q-learning 一樣

**講義解答**（課堂上這段音訊中斷，講者沒有逐題解釋）：

- 第一組：(1) 錯 (2) 對 (3) 錯（必須是**多項式**函數）。
- 第二組：(1) 錯 (2) 在所示演算法中對，但可以想像其他做法 (3) 錯：要用抽樣的模型做規劃，同樣可能有其他做法。

### 7.2 為什麼每個 episode 只抽一次：避免反覆橫跳

[▶ 45:44](https://youtu.be/pc7oayCSZmQ?t=2744)

`【口頭】` 如果在一個任務（一個 episode）內頻繁更新先驗，就等於在同一個 episode 裡抽不同的 MDP，行為會完全改變，可能出現**反覆橫跳（thrashing）**。

- 例：**鏈狀 MDP**（典型的困難 MDP，有很多變體），兩端之一有高獎勵。
- 像貝氏 bandit 那樣做的話：先抽到一個「右端最好」的 MDP，規劃後 agent 往右走；觀察到一些 0 獎勵、Thompson 抽樣更新，新抽的 MDP 說「左端最好」，agent 掉頭往左；走著走著又拿到獎勵、更新、再抽……
- 每次抽新的 MDP，agent 就在「自己在哪個 MDP 裡」的想法之間來回切換。
- 所以常會想在整個 episode **承諾（commit）**某個 MDP。不一定總要這樣，但這是原因之一。

`【Q&A】`（[▶ 48:14](https://youtu.be/pc7oayCSZmQ?t=2894)）**2013 年的 PSRL 也有這種承諾嗎？** 對，PSRL 本身就承諾，這是原因之一。

### 7.3 Seed sampling 與並行 PSRL

[▶ 48:57](https://youtu.be/pc7oayCSZmQ?t=2937)

> **Seed Sampling 與並行 PSRL**（Dimakopoulou, Van Roy, ICML 2018）：演算法和 PSRL 相同的部分（抽動力學、抽獎勵、依抽樣 MDP 行動），另附示範影片。

`【口頭】`
- Maria Dimakopoulou 研究**並行（concurrent）RL**（講者的實驗室也研究過）：很多 agent 同時在同一個環境中，是否需要**協調探索**、多常更新。
- 她討論了承諾的重要好處，並思考很多 agent 同時探索時怎麼協調：讓大家承諾去探索空間的不同部分，「你認為最好的獎勵在這裡，你認為在那裡，去探索，之後再合併到後驗裡」。之後她也延伸到深度學習。
- 影片（老鼠找起司）：沒做聰明的事（例如並行 UCRL）效果不好；seed sampling 讓並行的 agent 承諾、又協調，到第 324 步所有 agent 都共享了起司位置的資訊、全部解決。
- **理論和實驗之間有落差**：理論上不需要這種協調，講者 2015 年的論文顯示，不協調探索也足夠，仍可得到幾乎線性的加速。

`【Q&A】`（[▶ 54:11](https://youtu.be/pc7oayCSZmQ?t=3251)）**2013 和 2018 的演算法到底差在哪？** 兩點：PSRL 不考慮並行，假設單一 MDP 裡單一 agent；seed sampling 假設 $m$ 個 agent 在同一個 MDP（不是一隻老鼠，而是一群），並決定每個 agent 認為自己在哪個 MDP，以分散探索。單一 agent 時不需要協調。

---

## 8. 泛化與策略性探索

[▶ 54:11](https://youtu.be/pc7oayCSZmQ?t=3251)

> **泛化與策略性探索**
> - 持續進行中的研究領域：結合泛化與策略性探索
> - 很多方法以這裡講的原則為基礎：樂觀、Thompson 抽樣
> - 這些問題對大的狀態空間和大的動作空間都很重要，bandit 和 MDP 皆然
> - 今天剩下的時間：簡短討論情境式 bandit，然後是 MDP

`【口頭】` 難處：樂觀需要不確定性的概念，用深度神經網路很難表示不確定性；Thompson 抽樣到很複雜的領域時需要很複雜的後驗，計算上很難、也很難近似。

### 8.1 情境式 bandit 與線性模型

[▶ 55:44](https://youtu.be/pc7oayCSZmQ?t=3344)

> **情境式多臂吃角子老虎機**
> - 情境式 bandit：情境／狀態空間 $S$ 和動作空間 $A$
> - $\mathcal R_{a,s}(r)=\mathbb P[r\mid a,s]$ 是特定狀態動作下未知的獎勵分佈
> - 如果狀態及／或動作空間很大，常用一個函數表示輸入狀態動作和輸出獎勵之間的關係

`【口頭】` 介於 MDP 和 bandit 之間：有狀態，但所採取的動作不影響下一個狀態。有些人的專題可能會做這個。

> **泛化的好處：bandit vs 情境式多臂吃角子老虎機**：$k$ 是手臂數，縱軸是 regret（Lattimore and Szepesvári《Bandit Algorithms》Figure 19.1）。
> 常把獎勵建模成輸入特徵 $\phi(s,a)$ 的線性函數：$r=\theta^\top\phi(s,a)+\epsilon$，$\epsilon\sim N(0,\sigma^2)$。

`【口頭】`（[▶ 56:32](https://youtu.be/pc7oayCSZmQ?t=3392)）
- 用 UCB 的話，手臂越多 regret 越大，因為手臂之間**不共享資訊**。
- 用 **LinUCB**，假設手臂用一組特徵表示（例如今天和明天兩支不同的同一候選人競選廣告，至少有共同的特徵），就能利用結構：即使實際手臂數變多，只要參數空間（例如 $\theta\in\mathbb R^d$）不變，regret 不會變很糟。
- 一般要**利用結構**。線性模型可以建在深度網路或大型語言模型之上：用很複雜的表示，最後一層讓獎勵是這些特徵和 $\theta$ 的內積，加上雜訊。特徵可解釋的話，獎勵函數也很可解釋：每個特徵貢獻多少。

`【課本補充】` BA Figure 19.1（書頁 253）的右圖是在動作均勻分佈在球面上、$d=5$、$n=5000$ 的線性 bandit 上比較 UCB 和 LinUCB；左圖是 $k=2$、$n=1000$、不同 gap 的高斯 bandit。BA §19.2（書頁 241）說明 UCB 套用到線性 bandit 有很多名字：LinRel、LinUCB、OFUL（線性 bandit 的面對不確定性時樂觀），BA 統稱為 LinUCB。

> **不相交的線性情境式多臂吃角子老虎機（disjoint linear）**：假設每個手臂 $a$ 有自己的參數 $\theta_a$：$r(s,a)=\theta_a^\top\phi(s)+\epsilon$，$\epsilon\sim N(0,\sigma^2)$。
> CYU：$r=\theta^\top\phi(s,a)+\epsilon$ 能表示不相交的線性模型嗎？（講義有、課堂沒講）`【講義補充】`

`【口頭】`（[▶ 58:46](https://youtu.be/pc7oayCSZmQ?t=3526)）講者畫了三個動作在一維狀態空間上的線性獎勵：取 max 的話，$a_1$ 在某段狀態空間佔優、$a_3$ 在另一段、$a_2$ 在另一段。重點：**獎勵模型是線性的，不代表策略是線性的**；策略是分段（不相交）線性的，相當有彈性。

> **學習線性情境式多臂吃角子老虎機**（[▶ 60:14](https://youtu.be/pc7oayCSZmQ?t=3614)）
> - $r=\theta^\top\phi(s,a)+\epsilon$
> - 之前用 Hoeffding 表示對**純量**獎勵的不確定性
> - 現在想透過對 $\theta$ 的不確定性來表示對 $r$ 的不確定性（CYU：為什麼這就足以捕捉對 $r$ 的不確定性？講義有、課堂沒講）
> - 需要計算向量 $\theta$ 的不確定性集合
> - 可以用計算上可行的方式做到，見〈A Contextual-Bandit Approach to Personalized News Article Recommendation〉（WWW 2010）或 BA Ch.19

`【口頭】` 有很多漂亮的研究量化這種不確定性，例如**橢圓勢引理（elliptical potential lemma）**，基本上給出向量的不確定性集合，進而得到線性模型下獎勵函數的有原則的上信賴界。大約 14 年前在新聞推薦上證明很有用。

⚠️ 逐字稿缺字：[▶ 60:14](https://youtu.be/pc7oayCSZmQ?t=3614) 字幕「elliptical potential lemon」應為 lemma（BA 書頁 243 也用 elliptical potential lemma）。

### 8.2 深度 RL 中的樂觀：獎勵項

[▶ 61:03](https://youtu.be/pc7oayCSZmQ?t=3663)

> **泛化與樂觀**
> - 回想有限狀態動作的 MBIE-EB 演算法
> - 連續或極大的狀態及／或動作空間要改什麼？
> - 估計不確定性：如果預期每個狀態只會遇到一次，$(s,a)$ 和 $(s,a,s')$ 的次數就沒用

`【口頭】` 用深度網路做 Q 函數已經看過，大問題是**基於次數的獎勵項**。Atari 的某個畫面大概一輩子只看到一次，數次數不實際。次數的目的是量化對某個狀態動作的獎勵模型和動力學有多了解，所以要把它提升成更高層的表示。

> **回想：控制的價值函數近似**
> Q-learning 用 TD 目標 $r+\gamma\max_{a'}\hat Q(s',a';\mathbf w)$：
> $$\Delta\mathbf w = \alpha\big(r(s)+\gamma\max_{a'}\hat Q(s',a';\mathbf w)-\hat Q(s,a;\mathbf w)\big)\nabla_{\mathbf w}\hat Q(s,a;\mathbf w).$$
> 改成：
> $$\Delta\mathbf w = \alpha\big(r(s)+r_{bonus}(s,a)+\gamma\max_{a'}\hat Q(s',a';\mathbf w)-\hat Q(s,a;\mathbf w)\big)\nabla_{\mathbf w}\hat Q(s,a;\mathbf w).$$
> - $r_{bonus}(s,a)$ 應反映從 $(s,a)$ 出發的未來獎勵的不確定性；
> - 估計造訪次數／造訪密度的深度 RL 方法：Bellemare et al. NIPS 2016；Ostrovski et al. ICML 2017；Tang et al. NIPS 2017；
> - 註：獎勵項是在造訪時計算的，在 episode 重播（replay）時可能**過時**。

`【口頭】`（[▶ 62:34](https://youtu.be/pc7oayCSZmQ?t=3754)）MBIE-EB 本來就是這樣做，只是之前的獎勵項由次數決定。Marc Bellemare 等人建立狀態動作空間的**偽次數（pseudo-count）**：例如在電玩中某些房間去過很多次，就降低對它們的不確定性。細節很多：MBIE-EB 每回合更新所有次數，但深度 Q-learning 有一個 $(s,a,r,s')$ 的緩衝區，現在要把獎勵項也放進去；獎勵項會變，要多常更新緩衝區？

> **策略性探索的好處：Montezuma's Revenge**（Bellemare et al.〈Unifying Count-Based Exploration and Intrinsic Motivation〉）：比標準 DQN 配 ε-貪婪好得多。

`【口頭】`（[▶ 64:08](https://youtu.be/pc7oayCSZmQ?t=3848)）Montezuma's Revenge 早期被認為是最難的 Atari 遊戲之一（大概現在還是）。標準 DQN 跑 5000 萬幀（很多了）也從沒過第二個房間：ε-貪婪不是策略性的探索。把次數的概念提升到泛化的情況，可以好上非常非常多。

### 8.3 深度 RL 中的 Thompson 抽樣

[▶ 64:54](https://youtu.be/pc7oayCSZmQ?t=3894)

> **泛化與策略性探索：Thompson 抽樣**
> - 貝氏觀點也啟發了一些方法
> - 一個方法：對**表示和參數**做 Thompson 抽樣（Mandel, Liu, Brunskill, Popovic IJCAI 2016）
> - 要擴展到非常大的領域，同樣值得考慮無模型方法
> - 不簡單：想要能從可能的 $Q^*$ 的後驗抽樣
> - **Bootstrapped DQN**（Osband et al. NIPS 2016）
>   - 用 bootstrap 樣本訓練 $C$ 個 DQN agent
>   - 行動時，選 $C$ 個 agent 中任何一個的最高 Q 值的動作
>   - 有一些表現提升，但不如獎勵項方法有效
> - **用貝氏深度 Q 網路高效探索**（Azizzadenesheli, Anandkumar, NeurIPS workshop 2017）
>   - 用深度神經網路
>   - 最後一層用**貝氏線性迴歸**
>   - 對得到的後驗取樂觀
>   - 很簡單，實驗上比最後一層只做線性迴歸或 bootstrapped DQN 好很多，某些情況不如獎勵項

`【口頭】` 提出 PSRL 的 Ian Osband 把它提升到深度 Q-learning，用 bootstrap 樣本當近似，這是對不確定性相當粗糙的近似。另一個簡單得出奇但效果不錯的做法是只在最後一層做貝氏線性迴歸得到不確定性估計，再從中抽樣。

（講義寫 bootstrapped DQN「行動時選任何 agent 中最高 Q 值的動作」，講者沒有展開。）

---

## 9. 多任務的元探索：DREAM、DPT

[▶ 65:36](https://youtu.be/pc7oayCSZmQ?t=3936)

> **RL 探索的元學習**
> - 最終常希望 agent 能在很多任務上學習、表現；
> - 能不能讓 agent **學會探索**？
> - DREAM（Liu et al. NeurIPS 2022）是一個例子；
> - Decision Pretrained Transformer（Lee, Xie, Pacchiano, Chandak, Finn, Nachum and Brunskill NeurIPS 2023）是另一個。

`【口頭】` DREAM 就是開頭批改 Breakout 作業用的：有很多不同的任務，學會在其中高效探索，利用任務之間的結構。

> **Decision-Pretrained Transformer（DPT）用於元 RL**
> - 關鍵想法：訓練它預測 $a^*$，模仿了 Thompson 抽樣，但能捕捉豐富得多的先驗
> - 能學到並利用（未知的）任務結構，顯著加速探索

`【口頭】`（[▶ 66:24](https://youtu.be/pc7oayCSZmQ?t=3984)）
- agent 要做一系列 bandit 或 RL 問題，想學會在其中最佳地探索。
- 用預訓練的 transformer，把 RL 對應到監督式學習，類似行為複製；但不是依賴過去收集的資料，而是如果能算出當時正確的動作，就訓練它**預測最佳動作**。
- 這樣做可以**精確地**對應回等同 Thompson 抽樣，所以在 Thompson 抽樣有理論保證的所有設定中，DPT 都能繼承那些保證。
- 實驗上，它能利用領域中**沒有寫進去**的結構：圖中（橫軸資料量、縱軸累積 regret，越低越好）：
  - 綠線：把線性結構告訴演算法（大部分傳統演算法的做法，例如寫下新聞文章和使用者的 300 個特徵），結構對的話表現不錯；
  - 不利用結構的 Thompson 抽樣：差很多；
  - DPT：如果所有任務真的都有線性結構，即使沒告訴它，它也會學到可以更精簡地編碼這個結構，部署到新任務時表現**幾乎就像給了它那個未知的結構**。
- 機器學習的脆弱之處之一是要事先寫下表示；深度學習的厲害之處是不必那麼依賴特定表示、更接近原始資料。這裡在序列決策和多任務元探索中也能做類似的事：歸納地學到更精簡的表示，在新任務中更有效率地探索。

---

## 10. 總結

[▶ 69:17](https://youtu.be/pc7oayCSZmQ?t=4157)

> **該會的東西**
> - 定義 RL 中**探索與利用**的張力，以及為什麼在監督式或非監督式學習中不會出現
> - 能定義並比較不同的「好」表現的標準（實驗、收斂、漸近、regret、PAC）
> - 能把課堂詳細討論過的演算法對應到它們滿足的表現標準
> - 了解 UCB 的證明概要
> - 做預設專題的人：能為線性情境式 bandit 實作 UCB 和 TS（見 WWW 2010 那篇或 BA Ch.19）

`【口頭】` 「探索」和「利用」不是很好的詞，所以她不太用：探索是花時間了解領域，利用是用這些資訊做好決策。例如要知道貪婪有沒有次線性 regret（沒有）。下週：AlphaGo，怎麼在非常大的遊戲中做聰明的自適應樹搜尋。

---

## 11. 一頁速查表

**複習題**：第一組 (1)(2) 對、(3) 錯；第二組 (1)(3) 對、(2) 錯（TS 抽到的參數不一定是上信賴界）。

**MBIE-EB**（表格式、模型式、樂觀、PAC）：
$$\tilde Q(s,a)=\hat R(s,a)+\gamma\sum_{s'}\hat T(s'\mid s,a)\max_{a'}\tilde Q(s',a')+\frac{\beta}{\sqrt{n_{sa}(s,a)}},\quad \beta=\frac{1}{1-\gamma}\sqrt{0.5\ln\frac{2|S||A|m}{\delta}}.$$
初始化 $\tilde Q=\frac1{1-\gamma}$；反覆 Bellman 備份把樂觀往回傳播，驅使造訪少去的 $(s,a)$。

**MDP 的 PAC**：除了 $\text{poly}(|S|,|A|,\frac1{1-\gamma},\frac1\epsilon,\frac1\delta)$ 步外都選 ε-接近最佳的動作。代數字（$|S|=|A|=10,\epsilon=0.1,\gamma=0.9$）約 $10^{12}$，很保守。

**模擬引理**：$\|R_1-R_2\|_\infty\le\alpha$、動力學差 $\le\beta$ ⇒
$$\max_{s,a}|Q_1^\pi(s,a)-Q_2^\pi(s,a)|\le\frac{1}{1-\gamma}\big(\alpha+\gamma V_{max}\beta\big),\quad V_{max}=\frac{R_{max}}{1-\gamma}.$$
技巧：三角不等式 ＋ 加減 $\sum_{s'}T_1(s')V_2^\pi(s')$ ＋ 遞迴。（$\beta$ 是逐 $s'$ 的界還是 $L_1$ 界，見待確認。）

**PSRL**：每個 episode 開始時，對每個 $(s,a)$ 從後驗抽 $T$（Dirichlet–multinomial）和 $R$（如 Beta–Bernoulli）→ 解抽樣 MDP 得 $Q^*_M$ → 整個 episode 照它貪婪 → episode 結束更新後驗。每個 episode 只抽一次，避免反覆橫跳；並行時用 seed sampling 協調。

**泛化**：
| 設定 | 樂觀 | 後驗抽樣 |
|---|---|---|
| 線性情境式 bandit | LinUCB（$\theta$ 的橢圓不確定性集合） | 線性 TS |
| 深度 RL | 偽次數獎勵項 $r_{bonus}(s,a)$（Bellemare 等；Montezuma） | Bootstrapped DQN；最後一層貝氏線性迴歸 |
| 多任務 | — | DPT（預測 $a^*$ ≈ TS，可學到未知結構）、DREAM |

---

## 12. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 抽樣 MDP 後要做規劃 | 第 14 集：蒙地卡羅樹搜尋（用模型做規劃） |
| UCB 的樂觀 | 第 14 集：UCT（樹中的 UCB） |
| 元探索、DPT | 第 16 集：期末回顧 |
| 用 RL 批改作業（教育應用） | 第 15 集：獎勵與價值對齊 |

---

## 附：本集一句話總結

> **把 bandit 的探索想法搬到表格式 MDP：MBIE-EB 在 Bellman 備份中加入 $\beta/\sqrt{n_{sa}}$ 的獎勵項，讓樂觀往回傳播、驅使造訪少去的狀態動作，是 PAC 演算法（證明的關鍵之一是模擬引理：模型誤差 $\alpha,\beta$ 只會造成 $\frac{1}{1-\gamma}(\alpha+\gamma V_{max}\beta)$ 的價值誤差）；PSRL 每個 episode 從後驗抽一個 MDP、解出最佳策略並整個 episode 遵循它；大狀態空間下則用線性模型的不確定性集合、偽次數獎勵項、近似後驗抽樣，乃至用 DPT 這類元學習方法學會探索。**

---

## ⚠️ 待確認清單

1. [▶ 32:19](https://youtu.be/pc7oayCSZmQ?t=1939) 模擬引理中動力學誤差 $\beta$ 的定義：講者口述為逐 $s'$ 的界 $|T_1(s'\mid s,a)-T_2(s'\mid s,a)|\le\beta$，此時對 $s'$ 求和應得到 $|S|\beta$；若 $\beta$ 界的是 $L_1$ 距離則沒有 $|S|$。學生問到這點，講者的回答沒有區分；講義指向的 problem session 依 BRIEF 未查閱。

---

*筆記依據 Emma Brunskill「CS234 Reinforcement Learning（Stanford, Spring 2024）」Lecture 13 錄影逐字稿（YouTube 人工字幕 `en-US`，1:10:21）、課後講義 `lecture13post.pdf`，並參考 Lattimore & Szepesvári《Bandit Algorithms》Ch.19 整理。*
