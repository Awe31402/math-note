# 數學與工程隨堂筆記

一部影片 = 一份 Markdown 筆記，繁體中文，術語首次出現附英文。
這頁只講「先讀哪個、再讀哪個」。每門課的集數與連結看各資料夾的 README。

## 一張圖看懂

```mermaid
graph LR
  NT[數論] --> AA1[抽象代數 I]
  AA1 --> AA2[抽象代數 II]
  AA1 --> CR[密碼學]
  NT --> CR
  AA2 --> ACR[進階密碼學]
  CR --> ACR

  ST[統計學] --> SP[隨機過程]
  ST --> AST[高等統計學]
  SP --> IT[消息理論]
  IT --> DC[資料壓縮]

  HS[Hilbert 空間] --> CO[凸最佳化]
  CO --> OC[最佳控制]

  AA1 --> LG[矩陣李群]
  LG --> MVG[多視角幾何]
  ST --> MSR[行動感測與機器人]
  MVG --> MSR
  OC --> RA[機器人自主]
  MSR --> RA

  SP --> RL[強化學習]
  OC -.-> RL

  EL[電子學 一～四]
```

## 第 0 步：先備知識

這些筆記假設你已經會：

- 微積分（極限、多變數微分、積分）
- 線性代數（矩陣、特徵值、內積）
- 一點程式（密碼學、壓縮、機器人、強化學習那幾門會用到）

## 第 1 層：地基（先讀）

兩條地基可以平行讀，互不依賴。

| 順序 | 課 | 為什麼先讀 |
|---|---|---|
| 1a | [數論](number-theory/) | 整除、輾轉相除、同餘。最好入門，也是密碼學的底 |
| 1b | [抽象代數 I](abstract-algebra/) | 群、子群、循環群、同態。後面密碼學和李群都靠它 |
| 2a | [統計學](statistic/)（basic） | 隨機變數、分配、估計。所有機率類課的底 |

## 第 2 層：五條主線（挑一條走到底）

### 主線 A：代數 → 密碼學

1. [數論](number-theory/)
2. [抽象代數 I](abstract-algebra/)（AA1）
3. [密碼學 Understanding Cryptography](cryptography-notes/)：DES、AES、RSA、橢圓曲線。有程式實作可對照（`cryptography-notes/code-implement/`）
4. [抽象代數 II](abstract-algebra/)（AA2）：環、體、多項式。讀 AES 的 $GF(2^8)$ 時會很有感
5. [進階密碼學 MIT 6.5630](advance-cryptography/)：互動式證明、sum-check、GKR、PCP。最難，放最後

### 主線 B：機率 → 資訊

1. [統計學](statistic/)（basic）
2. [隨機過程](stochastic-process/)：隨機過程、平穩性、Poisson、Markov
3. [消息理論](information-theory/)：熵、互資訊、Shannon 編碼定理
4. [資料壓縮 EE274](data-compression/)：Huffman、算術編碼、ANS。偏實作，是消息理論的應用篇
5. 旁支：[高等統計學](statistic/)（advanced），想深入推論再讀

> 只想動手做壓縮？可以讀完統計學就直接跳 EE274，它會自己補熵的基礎。

### 主線 C：分析 → 最佳化 → 控制

1. [Hilbert 空間](hilbert-space/)：賦範空間、Banach、內積、投影。給最佳化打數學底
2. [凸最佳化 EE364A](convex-optimization/)：凸集、凸函數、對偶
3. [最佳控制 AA203](optimal-control/)：變分法、動態規劃、LQR、MPC

> Hilbert 空間偏純數學。趕時間可以跳過，直接從凸最佳化開始。

### 主線 D：幾何 → 視覺 → 機器人

1. [矩陣李群](lie-groups/)：四元數、SO(3)、SU(2)。旋轉的數學
2. [多視角幾何（NUS 3D 電腦視覺）](multiple-view-geometry/)：射影幾何、單應性、相機模型
3. [行動感測與機器人（Bonn 1、2）](mobile-sensing-robotics/)：貝氏濾波、Kalman、SLAM、ICP。需要統計學
4. [機器人自主 AA274A](robot-autonomy/)：軌跡最佳化、路徑規劃、ROS。讀過主線 C 的最佳控制會更順

### 主線 E：機率 → 強化學習

1. [統計學](statistic/)（basic）
2. [隨機過程](stochastic-process/)：Markov 鏈是 MDP 的底
3. [強化學習 CS234](reinforcement-learning/)：MDP 規劃、TD／Q-learning、策略梯度與 PPO、模仿學習、RLHF／DPO、離線 RL、bandit 與探索、MCTS／AlphaZero，最後談價值對齊。集數與待確認項目看 `reinforcement-learning/PROGRESS.md`

> 讀過主線 C 的最佳控制會更順：動態規劃和 Bellman 方程兩邊都有。CS234 的 bandit 理論那幾集（第 11–13 集）會用到集中不等式。

## 獨立一條：電子學

[電子學（一）～（四）](electronics/) 跟上面都不太相依，任何時候都能讀。
照 E1 → E2 → E3 → E4 的順序就好。

## 如果只有三個月

挑一條最想做的主線，每週約 5–6 集：

| 目標 | 建議 |
|---|---|
| 想懂密碼學 | 數論 → 抽象代數 I → 密碼學 |
| 想做機器人 / SLAM | 統計學 → 李群（前半） → 行動感測與機器人 |
| 想做資料 / 通訊 | 統計學 → 隨機過程 → 消息理論 |
| 想做最佳化 / 控制 | 凸最佳化 → 最佳控制 |
| 想做強化學習 | 統計學 → 隨機過程（Markov 部分） → 強化學習 CS234 |
