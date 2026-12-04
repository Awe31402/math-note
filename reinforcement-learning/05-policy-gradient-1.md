---
course: Reinforcement Learning（Stanford CS234, Spring 2024）
episode: 05
lecture: Lecture 5 – Policy Gradient I
date: 待補（2024 春季第三週，星期一）
video: https://youtu.be/L6OVEmV3NcE
notes: 講義 lecture5post.pdf；SB Ch.13 §13.1–13.4（書頁 321–331，PDF 頁 343–353）
---

# 第 05 集 · Lecture 5：策略梯度（一） [▶ 影片](https://youtu.be/L6OVEmV3NcE)

← 上一集：[04-model-free-control-function-approximation](04-model-free-control-function-approximation.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[06-policy-gradient-2](06-policy-gradient-2.md) →

> **課程**：CS234 Reinforcement Learning，Stanford，Spring 2024 — 第 05 集
> **講者**：Emma Brunskill
> **來源**：YouTube 錄影逐字稿（1:08:28，人工上傳字幕 `en-US`）＋ 課後講義 `lecture5post.pdf` ＋ SB §13.1–13.4
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義和課本沒有
> - `【Q&A】` 學生主動提問與回答
> - `【課堂討論】` 講者問、學生答
> - `【講義補充】` 講義上有、課堂沒講
> - `【課本補充】` SB 有、課堂沒講
> - `【論文補充】` 講者點名的論文，課堂沒細講
> - `⚠️ 逐字稿缺字` 字幕聽錯、掉字，或講者口誤
> - `⚠️ 待確認` 查不清楚的地方，列在最後的清單

> **注意**：講義註明許多投影片取自或改編自 David Silver、John Schulman、Pieter Abbeel 的教材；依 BRIEF 只用本課講義本身。講義 PDF 的文字層希臘字母和分式大多亂碼，本筆記的式子依講者口述與 SB Ch.13 重建。課後講義停在「baseline 不引入偏差」推導的第一行，推導本身在下一集。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. L5N1：經驗回放複習](#1-l5n1經驗回放複習)
- [2. 從價值到策略](#2-從價值到策略)
  - [2.1 為什麼要直接搜尋策略](#21-為什麼要直接搜尋策略)
  - [2.2 價值式、策略式、actor-critic](#22-價值式策略式actor-critic)
  - [2.3 為什麼要隨機策略：兩個例子](#23-為什麼要隨機策略兩個例子)
- [3. 策略搜尋是最佳化問題](#3-策略搜尋是最佳化問題)
  - [3.1 目標函數](#31-目標函數)
  - [3.2 無梯度最佳化](#32-無梯度最佳化)
  - [3.3 策略梯度與有限差分](#33-策略梯度與有限差分)
  - [3.4 策略式 RL 的優缺點](#34-策略式-rl-的優缺點)
- [4. 似然比／score function 策略梯度](#4-似然比score-function-策略梯度)
  - [4.1 可微的策略類別](#41-可微的策略類別)
  - [4.2 用軌跡寫策略價值](#42-用軌跡寫策略價值)
  - [4.3 似然比技巧](#43-似然比技巧)
  - [4.4 把軌跡拆成狀態和動作：不需要動態模型](#44-把軌跡拆成狀態和動作不需要動態模型)
  - [4.5 Score function：softmax 與高斯策略](#45-score-functionsoftmax-與高斯策略)
  - [4.6 L5N2](#46-l5n2)
  - [4.7 直觀與策略梯度定理](#47-直觀與策略梯度定理)
- [5. 降低變異數：時間結構與 REINFORCE](#5-降低變異數時間結構與-reinforce)
  - [5.1 利用時間結構](#51-利用時間結構)
  - [5.2 REINFORCE](#52-reinforce)
- [6. 預告：baseline](#6-預告baseline)
- [7. 一頁速查表](#7-一頁速查表)
- [8. 與後續集數的連結](#8-與後續集數的連結)

---

## 0. 這堂課要做什麼

到目前為止都是**價值函數式**的方法：明確表示價值或 Q 函數，再從中導出策略。這一集開始**策略搜尋**：直接參數化策略，用梯度上升找好的策略，推出 score function 策略梯度和 REINFORCE。

| 主題 | 時間 | 講義 |
|---|---|---|
| L5N1 | 00:05–03:50 | L5N1 |
| 動機、價值式與策略式、隨機策略的例子 | 03:50–17:18 | 「Class Structure」到「Aliased Gridworld (3)」 |
| 策略搜尋是最佳化問題、無梯度方法、有限差分 | 17:18–29:34 | 「Policy Objective Functions」到「Summary of Benefits」 |
| Score function 策略梯度 | 29:34–58:20 | 「Computing the gradient analytically」到「Policy Gradient Theorem」 |
| 時間結構、REINFORCE | 58:20–64:43 | 「Policy Gradient: Use Temporal Structure」、「REINFORCE」 |
| Baseline 預告 | 64:43–68:28 | 「Policy Gradient: Introduce Baseline」 |

---

## 1. L5N1：經驗回放複習

[▶ 00:05](https://youtu.be/L6OVEmV3NcE?t=5)

> 對一個有限但極大的 $(s,a,r,s')$ tuple 集合做經驗回放。Q-learning 初始化為 0，所有獎勵為正。選出所有正確的：
> 1. 假設所有 tuple 都由一個固定的確定性策略 $\pi$ 蒐集。表格式下，每次隨機抽一個 tuple 做 Q-learning 更新、重複無限多次，則存在某個學習率排程，使估計收斂到真正的 $Q^\pi$。
> 2. 在情況 (1) 中，得到的 Q 估計會和「從這些 tuple 用最大概似估計動態與獎勵模型，再用估計的模型做策略評估」完全相同。
> 3. 若用 DQN 產生經驗回放的 tuple 集合，則用 DQN 做經驗回放**總是**保證收斂到最佳 Q 函數。
> 4. 不確定

**答案**（講者宣布）：

1. **對。** 表格式、沒有函數近似，只要學習率以正確的速率衰減，就會收斂到真正的 Q 值。
2. **對。** 第 03 集講過：批次地反覆跑 TD 更新，等價於**確定性等價（certainty equivalence）**模型：從現有資料估計動態和獎勵模型，再做動態規劃。
3. **錯。**

⚠️ 待確認：第 1 點題目問的是「收斂到 $Q^\pi$」，但用的是 Q-learning（目標取 max）。資料只來自確定性策略 $\pi$ 時，每個狀態只有 $\pi(s)$ 那個動作的資料；講者的解說只談「表格式、學習率排程」，沒有說明這裡 max 和 $Q^\pi$ 的關係。

`【課堂討論】`（[▶ 02:18](https://youtu.be/L6OVEmV3NcE?t=138)）為什麼第 3 點錯？學生：要有足夠多的迭代次數才有機會收斂。講者：對，但**就算迭代無限多次**也不保證收斂。理由之一是**可實現性（realizability）**：我們不知道 Q 的函數形式。想像狀態空間是一維的（實際上是高維向量或影像），若用錯了近似器，例如用直線去近似一個高次多項式，那**不管有多少資料**都收斂不到最佳 Q 函數，因為根本表示不出來。另外還有各種不穩定的問題。不保證收斂，但**實證上常常表現得相當好**。

---

## 2. 從價值到策略

### 2.1 為什麼要直接搜尋策略

[▶ 03:50](https://youtu.be/L6OVEmV3NcE?t=230)

策略是狀態到動作的映射，或狀態–動作到 0～1 之間的數（每個狀態加總為 1，因為每個狀態一定要做某個動作）。現在**不一定要明確表示價值函數**。

RL 演算法牽涉四件事：**最佳化、延遲後果、探索、泛化**（第 01 集）。`【口頭】` 電腦科學常用的招數是把問題**化約（reduce）**成另一個問題。能不能把 RL 當成**線上最佳化**，直接搜尋好的策略？策略梯度在高層次上和這個想法有關，雖然它不是化約式的方法。

**策略梯度方法在過去 5～10 年非常有影響力**：

- NLP：用 RNN 做序列層級的訓練，基於今天要講的 **REINFORCE**；
- 機器人：端到端訓練深度視覺運動策略（[arXiv:1504.00702](https://arxiv.org/abs/1504.00702)）。`【口頭】` 這是 Chelsea Finn 教授博士論文的一部分，和 Sergey Levine 等人在 Berkeley 完成，是最早直接從影像學機器人該做什麼的例子之一，影片展示了大網路從像素直接輸出動作；
- 作業 2 要實作 **PPO（Proximal Policy Optimization）**，它建立在今天的方法上，**被用在訓練 ChatGPT**。

`【口頭】` 這些演算法影響力大，部分是因為它們能很好地擴展到極複雜的輸入：影像、高維機器人任務、甚至自然語言。常和狀態–動作價值一起用（之後會講），但不一定要。

> **策略式 RL**：上一講用參數 $w$ 近似價值或動作價值函數，$V_w(s)\approx V^\pi(s)$、$Q_w(s,a)\approx Q^\pi(s,a)$，策略直接從價值函數產生（例如 ε-貪婪）。這一講**直接參數化策略**，用 $\theta$ 表示參數：
> $$\pi_\theta(s,a) = \mathbb{P}[a\mid s;\theta].$$
> 目標是找價值函數 $V^\pi$ 最高的策略 $\pi$。仍然聚焦**無模型** RL。

`【口頭】` 講者會小心用 $\theta$（策略參數）和上一講的 $w$（價值參數）區分。可以把 $\pi_\theta$ 想成深度 CNN，最後輸出一個動作，或在動作也是輸入時輸出一個機率。

`【Q&A】`（[▶ 19:28](https://youtu.be/L6OVEmV3NcE?t=1168)，部分字幕缺失）學生問（內容聽不清，從回答推斷是：網路輸出一個值的話，怎麼得到隨機策略？）。回答：可以讓它輸出動作上的分佈，例如把動作當輸入、輸出 0～1 之間的數；對所有動作算一遍，再抽一個隨機數來選動作。

### 2.2 價值式、策略式、actor-critic

[▶ 09:38](https://youtu.be/L6OVEmV3NcE?t=578)

| | 價值式（value based） | 策略式（policy based） | Actor-critic |
|---|---|---|---|
| 價值函數 | 學出來 | 沒有 | 學出來 |
| 策略 | 隱含（例如 ε-貪婪） | 學出來 | 學出來 |

`【口頭】` 這張圖來自 David Silver（AlphaGo 的主要負責人之一）。兩者交集的方法叫 **actor-critic**，結合兩者的好處，非常受歡迎；例如 AlphaGo 同時有明確的策略表示和價值函數，在這個意義上是 actor-critic。課堂上部分人聽過或實作過。今天聚焦策略式。

### 2.3 為什麼要隨機策略：兩個例子

[▶ 10:22](https://youtu.be/L6OVEmV3NcE?t=622)

至今考慮的多是確定性或 ε-貪婪策略；直接策略搜尋會大量使用**隨機策略**。上一集看到，確定性策略很難學到沒試過的動作；隨機策略能拿到許多不同動作的資訊。

**例一：剪刀石頭布**（[▶ 11:09](https://youtu.be/L6OVEmV3NcE?t=669)）

> 雙人剪刀石頭布：剪刀勝布、石頭勝剪刀、布勝石頭。令狀態為先前動作的歷史及輸贏。確定性策略是最佳的嗎？

`【課堂討論】` 講者請大家舉手，再請選「隨機」的人解釋。學生：關係是循環的，沒有哪個策略勝過所有其他策略。講者補充：而且如果你是確定性的，例如「我永遠出布」，對手就會永遠出剪刀。**重複玩時，任何確定性策略都會被對手利用。**

> 講義答案：確定性策略很容易被對手利用。這個系統**不是 Markov**。**均勻隨機策略是最佳的（Nash 均衡）。**

`【口頭】` 對手不是像擲硬幣那樣的隨機環境，他會針對你目前的行為反應，所以不是 Markov。固定的隨機策略就是最佳的，但很難寫成 Q 函數再取 arg max，因為這個環境**沒有最佳的確定性策略**。

**例二：混疊的網格世界（aliased gridworld）**（[▶ 13:34](https://youtu.be/L6OVEmV3NcE?t=814)）

> 機器人只能感測四個方向有沒有牆，特徵形如 $\phi(s,a)=\mathbb 1(\text{北邊有牆}, a=\text{往東})$。兩個灰色格子在這種特徵下**看起來完全一樣**。
> - 價值式 RL：$Q_\theta(s,a)=f(\phi(s,a);\theta)$；
> - 策略式 RL：$\pi_\theta(s,a)=g(\phi(s,a);\theta)$。

- **混疊下的最佳確定性策略**：兩個灰格子都往西，或都往東。不管哪個，都可能卡住、永遠拿不到錢。價值式 RL 學到近乎確定性的策略（貪婪或 ε-貪婪），會在走廊來回很久。
- `【課堂討論】` 如果能用隨機策略，灰格子該怎麼做？學生：以某個機率往東或往西。講者：對。**最佳隨機策略**在灰格子以各 0.5 的機率往東或往西：$\pi_\theta(\text{南北都有牆},\text{往東})=0.5$、$\pi_\theta(\text{南北都有牆},\text{往西})=0.5$，高機率幾步內就到目標。**策略式 RL 能學到最佳隨機策略。**

`【口頭】` 這也不是 Markov 系統（狀態特徵混疊，系統部分可觀測）。一種處理方式是把它當成**部分可觀測 MDP（POMDP）**；另一種是用隨機策略。這兩個例子都是策略梯度或隨機策略容易處理、但之前的方法難處理的情況。

`【課本補充】` SB Example 13.1（書頁 323）有個類似的「動作反轉的短走廊」：三個非終止狀態在特徵下看起來都一樣，每步獎勵 −1。ε-貪婪（$\epsilon=0.1$）只能在「高機率全往右」和「高機率全往左」之間選，起點價值分別低於約 −44 和 −82；學出「以約 0.59 的機率往右」的隨機策略，價值約 −11.6。SB §13.1 也指出，softmax 的動作偏好**可以趨近確定性策略**（ε-貪婪永遠保留 ε 的隨機性），也能選出任意機率的動作。

---

## 3. 策略搜尋是最佳化問題

### 3.1 目標函數

[▶ 17:18](https://youtu.be/L6OVEmV3NcE?t=1038)

> **策略目標函數**：給定參數為 $\theta$ 的策略 $\pi_\theta(s,a)$，找最好的 $\theta$。怎麼衡量策略的好壞？
> - 回合式環境可以用**起始狀態的策略價值** $V(s_0,\theta)$。
> - 今天主要談回合式，但可以輕易推廣到持續／無限時域。

> **策略最佳化**：策略式 RL 是最佳化問題：找出最大化 $V(s_0,\theta)$ 的參數 $\theta$。

`【口頭】`（[▶ 18:01](https://youtu.be/L6OVEmV3NcE?t=1081)）講者畫了一維的 $\theta$ 對 $V(s_0,\theta)$ 的曲線（實際上 $\theta$ 可能是深度網路的所有參數）。難處在於**我們沒有這個函數**，只能從資料估計：一開始完全不知道 $\theta$ 怎麼對應到 $V$，要隨時間學。

### 3.2 無梯度最佳化

[▶ 18:47](https://youtu.be/L6OVEmV3NcE?t=1127)

完全忽略序列結構、甚至不用梯度的方法也可以：

> - 爬山法（hill climbing）
> - Simplex／amoeba／Nelder–Mead
> - 遺傳演算法
> - 交叉熵法（Cross-Entropy Method, CEM）
> - 共變異數矩陣自適應（CMA）

**例子：人在迴路中的外骨骼最佳化**（Zhang et al., *Science* 2017）（[▶ 20:10](https://youtu.be/L6OVEmV3NcE?t=1210)）

`【口頭】` 講者的同事、機械系的 Steven Collins 做外骨骼研究。外骨骼對行動障礙者很有幫助，但必須真的幫到每個人：每個人的身體構造不同（講者說自己很高），而且不能花兩年才調好，沒人會等那麼久。他們用**策略搜尋**快速個人化外骨骼的參數：用 **CMA-ES**（不是梯度法），讓人在幾組不同控制參數下走路，看哪些最有效（減少走路所需的力氣），再帶著一些隨機性把要試的策略往那個方向移。大約兩三個小時就找到好得多的策略，講者印象中代謝效率提升了 20%～30%，發表在 *Science*（約七八年前）。

`【Q&A】`（[▶ 21:42](https://youtu.be/L6OVEmV3NcE?t=1302)）**是不是從一個預設策略開始，再去改進它？** 對。所有這些方法都要先以某種方式初始化策略參數，就像之前把價值函數初始化為 0，或 DQN 用的初始網路參數。

> **無梯度策略最佳化**：常常好用得讓人尷尬。OpenAI 的部落格：「發現演化策略（ES），一種已知數十年的最佳化技術，在現代 RL 基準（如 Atari、MuJoCo）上能和標準 RL 技術匹敵。」**常常是很好的簡單基線。**
> - 優點：適用於**任何**策略參數化，包括不可微的；通常非常容易**平行化**。
> - 缺點：通常**樣本效率較差**，因為忽略了時間結構。

`【口頭】` CMA-ES 會平行嘗試一批策略，用結果更新、移到另一批策略。很多問題本來就能平行化：有很多顧客、很多機器手臂。

用梯度通常效率更高：梯度下降、共軛梯度、擬牛頓法。**這門課聚焦梯度下降**（可以做很多延伸），以及**利用序列結構**的方法：策略用深度網路參數化時，可以反向傳播更新參數。

### 3.3 策略梯度與有限差分

[▶ 24:03](https://youtu.be/L6OVEmV3NcE?t=1443)

> **策略梯度**：定義 $V(\theta)=V(s_0,\theta)$，明確表示價值依賴策略參數（不要和**價值函數近似**的參數化價值函數混淆）。假設回合式 MDP（容易推廣到平均獎勵等目標）。
>
> 策略梯度演算法沿著策略價值對參數 $\theta$ 的梯度**上升**，尋找 $V(s_0,\theta)$ 的**局部最大值**：
> $$\Delta\theta = \alpha\nabla_\theta V(s_0,\theta),\qquad \nabla_\theta V(s_0,\theta) = \begin{pmatrix}\frac{\partial V(s_0,\theta)}{\partial\theta_1}\\ \vdots\\ \frac{\partial V(s_0,\theta)}{\partial\theta_n}\end{pmatrix},$$
> 其中 $\nabla_\theta V(s_0,\theta)$ 是**策略梯度**，$\alpha$ 是步長。

`【口頭】` 一般**不假設凸性**，所以頂多到局部最大值；這和之前表格式下保證收斂到最佳 Q、最佳價值函數形成強烈對比。現在的保證是**針對這個策略類別**、而且只是**局部**最佳。

**例子：用有限差分策略梯度訓練 AIBO 走路**（Kohl & Stone, ICRA 2004）（[▶ 25:40](https://youtu.be/L6OVEmV3NcE?t=1540)）

> 目標：讓 AIBO 走得快（對 RoboCup 有用）。用有限差分策略梯度調整步態參數，以穿越場地的時間評估策略表現。

`【口頭】` 現在大家看到梯度就想到 autodiff 和反向傳播，但這些方法開始流行時還沒有 autodiff。Peter Stone 的團隊（約 20 年前）研究 RoboCup 的四足機器人，RoboCup 的目標是在 2030 或 2050 年（講者記不清）讓機器人能和人類球員比賽。一開始的挑戰就只是走得夠快。他們把腳移動的曲線參數化，讓機器人來回走很多次，量走多快，用**有限差分**稍微改參數再重複。大約四個小時就學到快很多的步態，只是中間要換幾次電池。

`【口頭】` 這說明即使在很基本的設定、你對世界的模型很差時，這些方法也能直接靠資料運作。機器人走路難在牽涉很多接觸力、要在特定地面上學，而且商用硬體不一定知道設計者設的所有參數；與其用物理模擬器，不如直接用資料。

### 3.4 策略式 RL 的優缺點

[▶ 28:42](https://youtu.be/L6OVEmV3NcE?t=1722)

> **優點**：
> - 收斂性質較好（常能保證到局部最佳；深度 Q-learning 沒有這種保證）；
> - 在高維或連續動作空間很有效；
> - 能學隨機策略。
>
> **缺點**：
> - 通常收斂到局部而非全域最佳；
> - 評估策略通常沒效率、變異數高（等一下會看到改善這點的想法）。

---

## 4. 似然比／score function 策略梯度

### 4.1 可微的策略類別

[▶ 29:34](https://youtu.be/L6OVEmV3NcE?t=1774)

希望**解析地**算出策略梯度，不用有限差分。假設策略 $\pi_\theta$ 在非零處可微，而且能解析地算出 $\nabla_\theta\pi_\theta(s,a)$。常見的可微策略類別：**softmax、高斯、神經網路**。

**策略類別**指的是用什麼函數形式給出「給定狀態下動作的機率」。`【口頭】` 高斯的例子：機器人要決定施加多少速度，策略可以是以 0.5 為中心、有某個標準差的高斯分佈。平均速度 0.5，但有變化：有時很慢，有時很快，有時甚至往反方向。

### 4.2 用軌跡寫策略價值

[▶ 31:11](https://youtu.be/L6OVEmV3NcE?t=1871)

知道 $\nabla_\theta\pi_\theta$ 還不夠，要的是**價值函數**對策略參數的導數。回合式、有限長度，所以今天大部分**不用折扣**。

策略價值有多種寫法：

$$V(s_0,\theta) = \mathbb{E}_{\pi_\theta}\Big[\sum_{t=0}^{T}R(s_t,a_t);\pi_\theta,s_0\Big]$$

1. 用 Q：$V(s_0,\theta) = \sum_a\pi_\theta(a\mid s_0)\,Q(s_0,a,\theta)$；
2. 用**軌跡**：$V(s_0,\theta) = \sum_\tau P(\tau;\theta)R(\tau)$，

其中 $\tau=(s_0,a_0,r_0,\ldots,s_{T-1},a_{T-1},r_{T-1},s_T)$ 是一條狀態–動作軌跡，$P(\tau;\theta)$ 是從 $s_0$ 執行 $\pi_\theta$ 時軌跡的機率，$R(\tau)=\sum_{t=0}^TR(s_t,a_t)$ 是軌跡的獎勵總和（之前叫 $G$）。

`【口頭】` 對所有可能的軌跡求和，一般來說**無法計算**（軌跡很長、狀態空間很大），但數學上定義清楚，就是對軌跡獎勵的期望；看到期望就知道可以用有限樣本近似，就像蒙地卡羅方法。

這門課用第二種定義；SB §13.1–13.3 從第一種定義出發，也有很好的推導。

### 4.3 似然比技巧

[▶ 35:58](https://youtu.be/L6OVEmV3NcE?t=2158)

目標：
$$\arg\max_\theta V(\theta) = \arg\max_\theta\sum_\tau P(\tau;\theta)R(\tau).$$
也就是要讓策略誘導出**高獎勵的軌跡**。對 $\theta$ 取梯度：

$$\begin{aligned}
\nabla_\theta V(\theta) &= \nabla_\theta\sum_\tau P(\tau;\theta)R(\tau) \\
&= \sum_\tau\nabla_\theta P(\tau;\theta)\,R(\tau) \\
&= \sum_\tau\frac{P(\tau;\theta)}{P(\tau;\theta)}\nabla_\theta P(\tau;\theta)\,R(\tau) \\
&= \sum_\tau P(\tau;\theta)R(\tau)\underbrace{\frac{\nabla_\theta P(\tau;\theta)}{P(\tau;\theta)}}_{\text{似然比}} \\
&= \sum_\tau P(\tau;\theta)R(\tau)\nabla_\theta\log P(\tau;\theta).
\end{aligned}$$

逐步說明（講者口述）：

1. 第二行：把梯度推進求和裡。$R(\tau)$ 不依賴策略參數，給定軌跡後獎勵就定了，只有 $P(\tau;\theta)$ 依賴 $\theta$。
2. 第三行：上下同乘 $P(\tau;\theta)$。`【口頭】`「看起來沒什麼幫助，等一下就知道為什麼。」
3. 第五行：因為 $\nabla_\theta\log P = \frac{1}{P}\nabla_\theta P$（log 的導數是 1 除以裡面的值，乘上裡面的導數）。

**為什麼要這樣做**（[▶ 39:11](https://youtu.be/L6OVEmV3NcE?t=2351)）：要把導數穿過一個期望不好處理；我們想得到**能用樣本算**的東西，而樣本很容易拿：在環境中跑策略就有了。現在右邊又是一個**對軌跡的期望**：軌跡獎勵乘上軌跡 log 機率的梯度，可以抽幾百條軌跡近似。

用 $m$ 條照 $\pi_\theta$ 抽的軌跡做經驗估計：
$$\nabla_\theta V(\theta)\approx\hat g = \frac1m\sum_{i=1}^mR(\tau^{(i)})\nabla_\theta\log P(\tau^{(i)};\theta).$$

`【Q&A】`（[▶ 41:30](https://youtu.be/L6OVEmV3NcE?t=2490)）**這裡是假設（或近似）每條軌跡的機率都是 $1/m$ 嗎？** 對，用蒙地卡羅估計，每條權重 $1/m$；但比較可能出現的軌跡會在這 $m$ 條裡出現得比較多。

### 4.4 把軌跡拆成狀態和動作：不需要動態模型

[▶ 42:18](https://youtu.be/L6OVEmV3NcE?t=2538)

還剩 $\nabla_\theta\log P(\tau;\theta)$ 要算。把軌跡機率寫開（講者先假設獎勵是確定性的，要的話也可以加一個獎勵項）：

$$\begin{aligned}
\nabla_\theta\log P(\tau^{(i)};\theta) &= \nabla_\theta\log\Big[\underbrace{\mu(s_0)}_{\text{初始狀態分佈}}\prod_{t=0}^{T-1}\underbrace{\pi_\theta(a_t\mid s_t)}_{\text{策略}}\ \underbrace{P(s_{t+1}\mid s_{0:t},a_{0:t})}_{\text{動態模型}}\Big] \\
&= \nabla_\theta\Big[\log\mu(s_0) + \sum_{t=0}^{T-1}\log\pi_\theta(a_t\mid s_t) + \sum_{t=0}^{T-1}\log P(s_{t+1}\mid s_{0:t},a_{0:t})\Big] \\
&= \sum_{t=0}^{T-1}\underbrace{\nabla_\theta\log\pi_\theta(a_t\mid s_t)}_{\text{score function}}.
\end{aligned}$$

- 第二行：$\log(ab)=\log a+\log b$。
- 第三行：$\mu(s_0)$ 和動態模型都**不是 $\theta$ 的函數**，求導後消失。只剩策略那項。

**不需要動態模型！** `【口頭】`「這很美。」

`【Q&A】`（[▶ 46:21](https://youtu.be/L6OVEmV3NcE?t=2781)）**動態模型的條件為什麼寫整段歷史，不是只寫前一個狀態和動作？** 講者故意寫成最一般的形式，**沒有做 Markov 假設**：動態模型和策略無關，求導時整個消失，不管它是不是 Markov 都一樣。講者唯一做了 Markov 假設的地方是**策略**：假設策略只依賴目前狀態。但策略也可以依賴歷史，例如用 RNN，那這裡就改成依賴歷史即可。

⚠️ 逐字稿缺字：講義投影片上的動態模型寫成 $P(s_{t+1}\mid s_t,a_t)$（Markov 形式），講者板書和口述是 $P(s_{t+1}\mid s_{0:t},a_{0:t})$；兩者不影響結論。

### 4.5 Score function：softmax 與高斯策略

[▶ 47:50](https://youtu.be/L6OVEmV3NcE?t=2870)

> **Score function**：參數化機率（概似）的 **log 的導數**。例如 $\pi(s;\theta)$ 是參數 $\theta$ 下狀態 $s$ 的機率，score function 就是 $\nabla_\theta\log\pi(s;\theta)$。對很多策略類別，score function 不難算。

**Softmax 策略**（[▶ 48:39](https://youtu.be/L6OVEmV3NcE?t=2919)）：用特徵的線性組合 $\phi(s,a)^\top\theta$ 給動作加權，動作機率正比於加權的指數：
$$\pi_\theta(s,a) = \frac{e^{\phi(s,a)^\top\theta}}{\sum_{a'}e^{\phi(s,a')^\top\theta}}.$$
（也可以加溫度參數。）它的 score function：

$$\begin{aligned}
\nabla_\theta\log\pi_\theta(s,a) &= \nabla_\theta\Big[\phi(s,a)^\top\theta - \log\sum_{a'}e^{\phi(s,a')^\top\theta}\Big] \\
&= \phi(s,a) - \frac{\sum_{a'}\phi(s,a')e^{\phi(s,a')^\top\theta}}{\sum_{a''}e^{\phi(s,a'')^\top\theta}} \\
&= \phi(s,a) - \sum_{a'}\pi_\theta(s,a')\phi(s,a') = \phi(s,a) - \mathbb{E}_{\pi_\theta}[\phi(s,\cdot)].
\end{aligned}$$

關鍵一步：第二行分式裡的權重 $\frac{e^{\phi(s,a')^\top\theta}}{\sum e^{\cdots}}$ 正好就是 $\pi_\theta(s,a')$。白話：這個動作的特徵減去策略下特徵的平均。

`【Q&A】`（[▶ 51:28](https://youtu.be/L6OVEmV3NcE?t=3088)）**$\phi$ 通常是什麼？** 例如大型神經網路的倒數第二層表示，再和 $\theta$ 做線性內積；或者顧客的話，可以是一堆不同的特徵。

**高斯策略**（[▶ 52:12](https://youtu.be/L6OVEmV3NcE?t=3132)）：連續動作空間（機器人的連續力矩、加速度）很自然。平均是狀態特徵的線性組合 $\mu(s)=\phi(s)^\top\theta$，變異數 $\sigma^2$ 可固定或也參數化，策略 $a\sim\mathcal N(\mu(s),\sigma^2)$。score function：
$$\nabla_\theta\log\pi_\theta(s,a) = \frac{(a-\mu(s))\,\phi(s)}{\sigma^2}.$$

以下**不是逐字稿內容**，是推導：$\log\pi_\theta(s,a) = -\frac{(a-\phi(s)^\top\theta)^2}{2\sigma^2}+\text{常數}$，對 $\theta$ 求導得 $\frac{(a-\phi(s)^\top\theta)\phi(s)}{\sigma^2}$。

`【口頭】` 一般會用深度神經網路，直接用 autodiff 算；這些只是說明很多函數形式都能解析地算。

**合起來**（講義「Likelihood Ratio / Score Function Policy Gradient」）：
$$\nabla_\theta V(\theta)\approx\hat g = \frac1m\sum_{i=1}^mR(\tau^{(i)})\sum_{t=0}^{T-1}\nabla_\theta\log\pi_\theta(a_t^{(i)}\mid s_t^{(i)}).$$
**不需要知道動態模型。**

### 4.6 L5N2

[▶ 53:00](https://youtu.be/L6OVEmV3NcE?t=3180)

> 似然比／score function 策略梯度（選一個）：
> (a) 需要可微的獎勵函數
> (b) 只能用在 MDP
> (c) 主要對無限時域任務有用
> (d) (a) 和 (b)
> (e) a、b 和 c
> (f) 以上皆非
> (g) 不確定

`【口頭】` 投票意見分歧很大，講者請大家和鄰座討論。講者說這題有點刁鑽：她把題目給一位助教看時忘了放「以上皆非」，助教的反應是「等一下，搞什麼」。

**答案：以上皆非**（[▶ 54:33](https://youtu.be/L6OVEmV3NcE?t=3273)）。

- (a) 錯：這正是策略梯度**優雅**的地方。策略要可微，**獎勵函數不用**；照上面的寫法，獎勵不是策略的函數。這讓獎勵函數非常複雜的各種領域都對 REINFORCE 有興趣。
- (b) 錯：不用是 Markov，動態模型求導後根本不出現。
- (c) 錯：這裡假設有限時域（回合式），才能拿到 $m>1$ 條軌跡；如果是無限時域，只會有 $m=1$。

### 4.7 直觀與策略梯度定理

[▶ 55:16](https://youtu.be/L6OVEmV3NcE?t=3316)

> **Score function 梯度估計的直觀**：考慮一般形式 $\hat g_i = f(x_i)\nabla_\theta\log p(x_i\mid\theta)$。
> - $f(x)$ 衡量樣本 $x$ 有多好；
> - 沿 $\hat g_i$ 的方向移動，會**依樣本好的程度，推高它的 log 機率**；
> - 就算 $f(x)$ 不連續、未知，或樣本空間是離散集合，也成立。

`【口頭】` 我們想要的策略，會去造訪拿到高獎勵的狀態和動作空間。$f$ 不用可微，只要能從中取樣就行，所以對獎勵或目標函數非常有彈性。講者說這幾張直觀投影片原本應該來自 John Schulman。

> **策略梯度定理**：推廣似然比方法。對任何可微策略 $\pi_\theta(s,a)$，以及下列任一策略目標函數：$J=J_1$（回合式獎勵）、$J_{avR}$（每步平均獎勵）、$\frac{1}{1-\gamma}J_{avV}$（平均價值），策略梯度都是
> $$\nabla_\theta J(\theta) = \mathbb{E}_{\pi_\theta}\big[\nabla_\theta\log\pi_\theta(s,a)\,Q^{\pi_\theta}(s,a)\big].$$
> SB §13.2 對回合式任務、離散狀態有很好的推導。

`【口頭】` 重點是：可以超越「用回報樣本」的寫法，改用 Q 函數。

`【課本補充】` SB §13.2（書頁 324–325）的回合式版本寫成 $\nabla J(\theta)\propto\sum_s\mu(s)\sum_aq_\pi(s,a)\nabla\pi(a\mid s,\theta)$，其中 $\mu$ 是 on-policy 狀態分佈。定理的價值在於：梯度**不涉及狀態分佈對 $\theta$ 的導數**，而策略改變如何影響狀態分佈正是依賴環境、通常未知的部分。

---

## 5. 降低變異數：時間結構與 REINFORCE

[▶ 58:20](https://youtu.be/L6OVEmV3NcE?t=3500)

上面的梯度估計**不偏但雜訊非常大**（用 $m$ 個樣本的蒙地卡羅估計，不偏但變異數可能很高）。我們最終要用它更新權重，所以希望用更少資料得到更好的梯度估計。讓它實用的修正：

1. **時間結構**
2. **Baseline**
3. **用 MC 回報以外的目標**（下一集）

> **策略梯度演算法的理想性質**：目標是**盡快收斂到局部最佳**。執行策略時就會累積獎勵／成本，所以希望到達好策略所需的迭代次數或時間步越少越好。

### 5.1 利用時間結構

[▶ 59:03](https://youtu.be/L6OVEmV3NcE?t=3543)

之前：把整條軌跡的獎勵總和，乘上整條軌跡 score function 的總和：
$$\nabla_\theta\mathbb{E}_\tau[R] = \mathbb{E}_\tau\Big[\Big(\sum_{t=0}^{T-1}r_t\Big)\Big(\sum_{t=0}^{T-1}\nabla_\theta\log\pi_\theta(a_t\mid s_t)\Big)\Big].$$

**單一獎勵項**：用同樣的論證，對時間 $t'$ 的單一獎勵 $r_{t'}$，只看到那一刻為止的部分軌跡：
$$\nabla_\theta\mathbb{E}[r_{t'}] = \mathbb{E}\Big[r_{t'}\sum_{t=0}^{t'}\nabla_\theta\log\pi_\theta(a_t\mid s_t)\Big].$$

對 $t'$ 求和，再交換求和順序：

$$\begin{aligned}
\nabla_\theta V(\theta) = \nabla_\theta\mathbb{E}[R] &= \mathbb{E}\Big[\sum_{t'=0}^{T-1}r_{t'}\sum_{t=0}^{t'}\nabla_\theta\log\pi_\theta(a_t\mid s_t)\Big] \\
&= \mathbb{E}\Big[\sum_{t=0}^{T-1}\nabla_\theta\log\pi_\theta(a_t\mid s_t)\sum_{t'=t}^{T-1}r_{t'}\Big].
\end{aligned}$$

**交換順序的直觀**（[▶ 60:39](https://youtu.be/L6OVEmV3NcE?t=3639)）：講者畫了時間軸 0、1、2、3。時間 0 的 score function 會和 $r_0,r_1,r_2,r_3,\ldots$ 都配對；時間 1 的 score function 影響 $r_1$ 到回合結束；時間 2 的影響 $r_2$ 到結束。

`【口頭】`「我在時間 3 的獎勵不可能被時間 4 的決策影響。**時間只往一個方向流。**」改變參數使未來的決策改變，不會影響更早的獎勵。

**為什麼重要**：原本每個 score function 都乘上**所有**獎勵；現在只乘上**它能影響的**獎勵，一般少很多。**降低估計量的變異數，又不引入偏差。**

以下**不是逐字稿內容**，是補充為什麼刪掉過去的獎勵不引入偏差：對 $t'<t$，$\mathbb{E}[r_{t'}\nabla_\theta\log\pi_\theta(a_t\mid s_t)]$ 中，先對 $a_t\sim\pi_\theta(\cdot\mid s_t)$ 取條件期望，$\mathbb{E}_{a_t}[\nabla_\theta\log\pi_\theta(a_t\mid s_t)] = \sum_a\nabla_\theta\pi_\theta(a\mid s_t) = \nabla_\theta1 = 0$，而 $r_{t'}$ 在給定 $s_t$ 前的歷史後已經確定，所以整項為 0。同一個論證就是下一集證明 baseline 不偏的關鍵。

$\sum_{t'=t}^{T-1}r_{t'}^{(i)}$ 就是軌跡 $\tau^{(i)}$ 在時間 $t$ 的**回報** $G_t^{(i)}$，所以：
$$\nabla_\theta\mathbb{E}[R]\approx\frac1m\sum_{i=1}^m\sum_{t=0}^{T-1}\nabla_\theta\log\pi_\theta(a_t\mid s_t)\,G_t^{(i)}.$$

### 5.2 REINFORCE

[▶ 63:01](https://youtu.be/L6OVEmV3NcE?t=3781)

> **蒙地卡羅策略梯度（REINFORCE）**：利用似然比／score function 和時間結構，
> $$\Delta\theta_t = \alpha\nabla_\theta\log\pi_\theta(s_t,a_t)\,G_t.$$
>
> **REINFORCE**：
> 1. 任意初始化策略參數 $\theta$。
> 2. 對每個回合 $\{s_1,a_1,r_2,\ldots,s_{T-1},a_{T-1},r_T\}\sim\pi_\theta$：
>    - 對 $t=1$ 到 $T-1$：$\theta\leftarrow\theta+\alpha\nabla_\theta\log\pi_\theta(s_t,a_t)\,G_t$。
> 3. 回傳 $\theta$。

`【口頭】` 參數的改變量就是學習率 × score function × 從那一步到回合結束的回報。**還是要等回合結束才能更新**：用目前的策略跑完一整個回合，再對每個時間步更新一次，得到 $T$ 次更新，然後一再重複。保證最終會落在這個策略參數化下價值函數的**局部最佳**。REINFORCE 大約是 1992 年的（約 30 年前），在 NLP、機器人等許多領域影響很大，非常多策略梯度演算法都建立在它上面。

⚠️ 逐字稿缺字：[▶ 63:49](https://youtu.be/L6OVEmV3NcE?t=3829) 字幕是「score function for that time step plus the return」，依講義應為「times the return」。

`【課本補充】` SB §13.3（書頁 326–328）的 REINFORCE 有折扣時，更新式多一個 $\gamma^t$：$\theta\leftarrow\theta+\alpha\gamma^tG\nabla\ln\pi(A_t\mid S_t,\theta)$；講義是無折扣的回合式版本，所以沒有這一項。SB 也指出 REINFORCE 作為隨機梯度法有良好的理論收斂性質，但因為是蒙地卡羅方法，變異數可能很高、學得慢。

---

## 6. 預告：baseline

[▶ 64:43](https://youtu.be/L6OVEmV3NcE?t=3883)

$G_t$ 直接對樣本回報取平均，變異數可能很高。下一步（星期三）：**baseline**，以及**用 MC 回報以外的目標**。目標是降低梯度估計的變異數，盡快收斂到局部最佳。

> **引入 baseline $b(s)$ 以降低變異數**：
> $$\nabla_\theta\mathbb{E}_\tau[R] = \mathbb{E}_\tau\Big[\sum_{t=0}^{T-1}\nabla_\theta\log\pi(a_t\mid s_t;\theta)\Big(\sum_{t'=t}^{T-1}r_{t'} - b(s_t)\Big)\Big].$$
> - **任何** $b$ 都讓梯度估計量保持**不偏**。
> - 接近最佳的選擇是期望回報：$b(s_t)\approx\mathbb{E}[r_t+r_{t+1}+\cdots+r_{T-1}]$。
> - 解釋：依動作 $a_t$ 的回報 $\sum_{t'=t}^{T-1}r_{t'}$ **比預期好多少**，按比例提高它的 log 機率。

`【口頭】` $b$ **只依賴狀態**，不是策略的函數。任何只依賴狀態的東西減掉都不改變估計量的偏差，「這很瘋狂」，下次證明。直觀：你不只在乎梯度是正是負、回報好不好，更在乎**比其他可能的做法好多少**。例如策略 A 給 100、策略 B 給 90，兩者都是正的，但你真正想要的是 100 那個；所以想把參數往「比其他選擇更好」的方向移。也許你知道這個狀態平均大概總能拿到 90，那這個策略在這個狀態比平均好多少？

下次還會開始講作業 2 的 **PPO**。

---

## 7. 一頁速查表

**策略式 RL**：$\pi_\theta(s,a)=\mathbb{P}[a\mid s;\theta]$；目標 $\max_\theta V(s_0,\theta)$；梯度上升 $\Delta\theta=\alpha\nabla_\theta V(s_0,\theta)$，只保證局部最佳。

**為什麼要隨機策略**：對手會利用你（剪刀石頭布，Nash 均衡是均勻隨機）；狀態混疊／部分可觀測（灰格子各 0.5）。

**似然比技巧**：
$$\nabla_\theta\sum_\tau P(\tau;\theta)R(\tau) = \sum_\tau P(\tau;\theta)R(\tau)\nabla_\theta\log P(\tau;\theta).$$
關鍵一步：$\nabla P = P\,\nabla\log P$，梯度變回對軌跡的期望，可以抽樣。

**不需要動態模型**：
$$\nabla_\theta\log P(\tau;\theta) = \sum_t\nabla_\theta\log\pi_\theta(a_t\mid s_t).$$
初始分佈和動態不依賴 $\theta$，求導消失；動態也不必是 Markov。

**Score function**：
- softmax：$\nabla_\theta\log\pi_\theta(s,a) = \phi(s,a)-\mathbb{E}_{\pi_\theta}[\phi(s,\cdot)]$；
- 高斯：$\nabla_\theta\log\pi_\theta(s,a) = (a-\mu(s))\phi(s)/\sigma^2$。

**L5N2**：獎勵不必可微、不必 Markov、不是為無限時域設計，答案是以上皆非。

**策略梯度定理**：$\nabla_\theta J(\theta) = \mathbb{E}_{\pi_\theta}[\nabla_\theta\log\pi_\theta(s,a)Q^{\pi_\theta}(s,a)]$。

**時間結構**：未來的決策不影響過去的獎勵，每個 score function 只乘以之後的回報 $G_t$。

**REINFORCE**：$\theta\leftarrow\theta+\alpha\nabla_\theta\log\pi_\theta(s_t,a_t)G_t$，跑完回合後對每一步更新。

**Baseline**：減去只依賴狀態的 $b(s_t)$，不偏、可降低變異數；好的選擇是 $b(s_t)\approx\mathbb{E}[G_t]$。

---

## 8. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| Baseline 不偏的證明、MC 回報以外的目標 | 第 06 集：baseline 推導、actor-critic、優勢函數 |
| 策略梯度、作業 2 | 第 06–07 集：PPO、GAE |
| REINFORCE 用在 NLP | 第 08–09 集：RLHF、DPO |
| Actor-critic、AlphaGo | 第 14 集：蒙地卡羅樹搜尋與 AlphaGo |
| 只到局部最佳、樣本效率 | 第 11–13 集：高資料效率的 RL |

---

## 附：本集一句話總結

> **策略梯度直接參數化隨機策略 $\pi_\theta$，用梯度上升找局部最佳；似然比技巧把 $\nabla_\theta V$ 變成「軌跡回報 × score function」的期望，動態模型求導後消失，所以獎勵不必可微、環境不必 Markov。再利用時間只往前流，讓每個 score function 只乘以之後的回報，就得到 REINFORCE：$\theta\leftarrow\theta+\alpha\nabla_\theta\log\pi_\theta(s_t,a_t)G_t$；它不偏但變異數高，下一步要靠 baseline。**

---

## ⚠️ 待確認清單

1. [▶ 00:49](https://youtu.be/L6OVEmV3NcE?t=49) L5N1 第 1 點：題目要求收斂到 $Q^\pi$，但更新用的是 Q-learning（取 max）；資料只來自確定性策略時，每個狀態只有一個動作的資料。講者宣布「對」，但沒有說明 max 目標和 $Q^\pi$ 的關係。

---

*筆記依據 Emma Brunskill「CS234 Reinforcement Learning（Stanford, Spring 2024）」Lecture 5 錄影逐字稿（YouTube 人工字幕 `en-US`，1:08:28）與課後講義 `lecture5post.pdf`、Sutton & Barto《Reinforcement Learning: An Introduction》2nd ed. §13.1–13.4 整理。*
