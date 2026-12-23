---
course: 理論力學（一）（中興大學物理系，林立）
episode: 14
lecture: 5-1（點粒子系統）
date: —
video: https://youtu.be/7BKb5N8JyIk
notes: 課本 `Thornton & Marion` Ch. 9 §§9.1–9.3, 9.5 (pp. 328–333, 339–343)
---

# 第 14 集 · 5-1：點粒子系統的動量與動能 [▶ 影片](https://youtu.be/7BKb5N8JyIk)

← 上一集：[13](13-correct-view-of-potential-energy.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[15](15-systems-of-particles-internal-ke-and-angular-momentum.md) →

> **課程**：理論力學（一）（Classical Mechanics I），國立中興大學物理系 — 第 14 集
> **講者**：林立教授
> **來源**：YouTube 錄影逐字稿（52:56，whisper large-v3-turbo）＋ 黑板影格核對 ＋ 課本 `Thornton & Marion`（5th ed.）§§9.1–9.3, 9.5, pp. 328–333, 339–343
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【Q&A】` 學生主動提問與回答
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「點粒子」聽成「點例子／碘粒子／點率子」、「慣性系」聽成「慣性是／惯性器／冠性性／幻性系／半星系」、「第 $\alpha$ 個」聽成「Dα／dα／金α」、「第 $\beta$ 個」聽成「Dβ／Dbeta」、「質心」聽成「直心／直芯／直星／直吸」、「總動量」聽成「總重量／小動量」、「恆等式」聽成「橫等式」、「常向量」聽成「長項量」、「受力」聽成「受的粒／受例」、「平方項、交叉項」聽成「平方向、交叉向」、「勢能」聽成「適能」、「功動能定理」聽成「功能定義」、「時變率」聽成「識變率／实践率」、「空間平移不變」聽成「空間平易不變」、「熵」聽成「商」、「fixed」聽成「fix的间歇」、「$\vec{F}_{\text{外}}$」聽成「Fy／F1」、「$P_{\text{外}}$」聽成「Y Y」、「正功、負功」聽成「正工、复工」等。33:20–36:54、41:39–47:04 是寫黑板的空檔，字幕為雜訊，略過。以下正文依黑板影格還原，不再逐處標註。

> 牛頓第二定律只能用在一個點粒子上，那一般的物體怎麼辦？辦法是把物體看成一大堆點粒子。這一集討論點粒子系統三個重要物理量中的前兩個：**總動量**和**總動能**。結論是質心可以當成一個質量為 $M$ 的虛擬點粒子，它只受外力影響：$M\ddot{\vec{R}}_{\text{CM}} = \vec{F}_{\text{外}}$。過程中還會看到，牛頓第三定律可以從「空間平移不變」推出來。

---

## 目錄

- [0. 這堂課怎麼進行](#0-這堂課怎麼進行)
- [1. 為什麼要講點粒子系統](#1-為什麼要講點粒子系統)
- [2. 質心與質心系](#2-質心與質心系)
- [3. 總動量](#3-總動量)
  - [3.1 總動量就是質心的動量](#31-總動量就是質心的動量)
  - [3.2 動量的動力學：把力分成外力與內力](#32-動量的動力學把力分成外力與內力)
  - [3.3 內力是保守力的假設](#33-內力是保守力的假設)
  - [3.4 從空間平移不變推出牛頓第三定律](#34-從空間平移不變推出牛頓第三定律)
  - [3.5 結論：質心的運動方程與動量守恆](#35-結論質心的運動方程與動量守恆)
- [4. 總動能](#4-總動能)
  - [4.1 質心動能加內動能](#41-質心動能加內動能)
  - [4.2 動能的動力學](#42-動能的動力學)
- [5. 一頁速查表](#5-一頁速查表)
- [6. 與後續集數的連結](#6-與後續集數的連結)

---

## 0. 這堂課怎麼進行

| 步驟 | 影片 | 對應課本（Thornton & Marion 5th ed.） |
|---|---|---|
| 動機：一般物體的運動方程是什麼 | [▶ 00:00](https://youtu.be/7BKb5N8JyIk?t=0) | §9.1 (p. 328) |
| 質心與質心系 | [▶ 03:41](https://youtu.be/7BKb5N8JyIk?t=221) | Eqs. (9.2), (9.3), (9.19), (9.22) (pp. 329, 336) |
| 總動量與它的動力學 | [▶ 06:49](https://youtu.be/7BKb5N8JyIk?t=409) | Eqs. (9.5)–(9.13) (pp. 331–333) |
| 內力、空間平移不變、牛頓第三定律 | [▶ 18:14](https://youtu.be/7BKb5N8JyIk?t=1094) | 【口頭】（課本直接假設第三定律成立，p. 329） |
| 總動能的內容 | [▶ 36:54](https://youtu.be/7BKb5N8JyIk?t=2214) | Eqs. (9.36)–(9.39) (p. 340) |
| 動能的動力學 | [▶ 47:04](https://youtu.be/7BKb5N8JyIk?t=2824) | Eqs. (9.40)–(9.53) (pp. 341–342) |

---

## 1. 為什麼要講點粒子系統

[▶ 00:00](https://youtu.be/7BKb5N8JyIk?t=0)

牛頓第二定律有兩個限制：只能相對於慣性系，只能用在**一個點粒子**上。但許多力學問題遇到的是物體，不是點粒子。所以有一個重要問題還沒回答：

> 一般物體相對於慣性系的運動方程是什麼？

辦法是把物體在腦中做無限細的分割，每一小塊小到等於一個點。這樣，**任何物體都是一個點粒子系統**，這個概念可以涵蓋所有物體。

系統有 $N$ 個點粒子，$N = 2, 3, 4, \ldots, 10^{23}, \ldots$。第 $\alpha$ 個的質量是 $m_\alpha$，相對於慣性系原點的位置向量是 $\vec{r}_\alpha$。對其中**每一個**點粒子，牛頓第二定律都能用。

---

## 2. 質心與質心系

[▶ 03:41](https://youtu.be/7BKb5N8JyIk?t=221)

**質心（center of mass, CM）** 的位置向量定義為

$$
\vec{R}_{\text{CM}} \equiv \frac{1}{M}\sum_{\alpha=1}^{N} m_\alpha\vec{r}_\alpha, \qquad M \equiv \sum_{\alpha=1}^{N} m_\alpha
$$

第 $\alpha$ 個點粒子**相對於質心**的位置向量記為 $\vec{r}_\alpha{}'$：

$$
\vec{r}_\alpha{}' \equiv \vec{r}_\alpha - \vec{R}_{\text{CM}}, \qquad \text{即}\quad \vec{r}_\alpha = \vec{R}_{\text{CM}} + \vec{r}_\alpha{}'
$$

**質心系**：把參考系的原點黏在質心上，質心走到哪，原點就跟到哪。它有一個重大特色，後面一直會用到：

$$
\boxed{\sum_{\alpha=1}^{N} m_\alpha\vec{r}_\alpha{}' = \vec{0}}
$$

證明只要代入定義：

$$
\sum_\alpha m_\alpha\left(\vec{r}_\alpha - \vec{R}_{\text{CM}}\right) = M\vec{R}_{\text{CM}} - M\vec{R}_{\text{CM}} = \vec{0}
$$

接下來要討論點粒子系統最重要的三個物理量：**動量、動能、角動量**。每一個都先看內容，再看它對時間的變化率。

---

## 3. 總動量

### 3.1 總動量就是質心的動量

[▶ 06:49](https://youtu.be/7BKb5N8JyIk?t=409)

總動量是每個點粒子動量的向量和。因為 $\sum_\alpha m_\alpha\vec{r}_\alpha = M\vec{R}_{\text{CM}}$，兩邊對時間微分就得到

$$
\vec{P}_{\text{tot}} \equiv \sum_{\alpha=1}^{N}\vec{p}_\alpha = \sum_{\alpha=1}^{N} m_\alpha\dot{\vec{r}}_\alpha = M\dot{\vec{R}}_{\text{CM}} \equiv \vec{P}_{\text{CM}}
$$

看起來，質心**似乎**可以當成一個質量為 $M$ 的虛擬點粒子。

【口頭】黑板上還寫了 $\left(\frac{d\vec{r}_\alpha}{dt}\right)_f$。這是課本第十章的符號，下標 $f$ 代表 fixed，指「相對於固定參考系取時間微分」，固定參考系就是慣性系。還沒學到第十章，看不懂沒關係。

### 3.2 動量的動力學：把力分成外力與內力

[▶ 12:03](https://youtu.be/7BKb5N8JyIk?t=723)

總動量再對時間微分一次，並對每個點粒子用牛頓第二定律：

$$
\frac{d\vec{P}_{\text{tot}}}{dt} = \sum_\alpha m_\alpha\ddot{\vec{r}}_\alpha = \sum_\alpha\vec{F}_\alpha
$$

$\vec{F}_\alpha$ 是第 $\alpha$ 個點粒子受到的合力，分成兩種：

$$
\vec{F}_\alpha = \vec{F}_{\alpha,\text{外}} + \sum_{\beta\ne\alpha}\vec{F}_{\alpha\beta}
$$

- **外力** $\vec{F}_{\alpha,\text{外}}$：來自系統外面。
- **內力** $\vec{F}_{\alpha\beta}$：來自系統裡其他 $N - 1$ 個點粒子。下標**從右往左讀**：第 $\beta$ 個施加在第 $\alpha$ 個身上的力。
- $\beta\ne\alpha$，因為點粒子不會對自己施力，沒有 $\vec{F}_{\alpha\alpha}$。

對 $\alpha$ 求和，並把總外力記為 $\vec{F}_{\text{外}} \equiv \sum_\alpha\vec{F}_{\alpha,\text{外}}$：

$$
\frac{d\vec{P}_{\text{tot}}}{dt} = \vec{F}_{\text{外}} + \sum_{\alpha}\sum_{\beta\ne\alpha}\vec{F}_{\alpha\beta}
$$

### 3.3 內力是保守力的假設

[▶ 18:14](https://youtu.be/7BKb5N8JyIk?t=1094)

> **假設**：所有的內力 $\vec{F}_{\alpha\beta}$ 都是保守力。

所以每一對點粒子都有對應的勢能函數：

$$
\vec{F}_{\alpha\beta} = -\vec{\nabla}_\alpha U_{\alpha\beta}
$$

$\vec{\nabla}_\alpha$ 的下標表示對 $\vec{r}_\alpha$ 的三個分量取偏微分。

【口頭】老師老實說他不會證明這個假設，但認為它是對的。這個問題很深，牽涉到能不能從微觀的第一原理推導出熱力學第二定律。波茲曼（Boltzmann）的 **H 定理**就是這方面的嘗試，其中 $H = -S$，$S$ 是熵。這門課不深究。

### 3.4 從空間平移不變推出牛頓第三定律

[▶ 22:58](https://youtu.be/7BKb5N8JyIk?t=1378)

**第一步**：$U_{\alpha\beta} = U_{\beta\alpha}$。勢能是第 $\alpha$ 個和第 $\beta$ 個點粒子**共同擁有**的，誰先講都是同一個東西。

**第二步**：$U_{\alpha\beta}$ 應該是 $\vec{r}_\alpha$ 和 $\vec{r}_\beta$ 的函數。但空間是均勻的，每一點都有同樣的資格當原點（**空間平移不變**），所以兩個位置向量只能以**相減**的形式出現：

$$
U_{\alpha\beta}\left(\vec{r}_\alpha, \vec{r}_\beta\right) = U_{\alpha\beta}\left(\vec{r}_\alpha - \vec{r}_\beta\right)
$$

**第三步**：因為是相減，對 $\vec{r}_\beta$ 微分和對 $\vec{r}_\alpha$ 微分剛好差一個負號，$\vec{\nabla}_\beta U_{\alpha\beta} = -\vec{\nabla}_\alpha U_{\alpha\beta}$。所以

$$
\vec{F}_{\beta\alpha} = -\vec{\nabla}_\beta U_{\beta\alpha} = -\vec{\nabla}_\beta U_{\alpha\beta} = -\left(-\vec{\nabla}_\alpha U_{\alpha\beta}\right) = -\vec{F}_{\alpha\beta}
$$

這就是**牛頓第三定律**！

【口頭】所以第三定律其實沒那麼基本，可以推導出來。第二定律才是非常基本的，在古典力學的範圍內推導不出來。

> 【課本補充】課本 p. 329 把第三定律當成假設，並分成兩種。**弱形式**：兩力大小相等、方向相反。**強形式**：除此之外，力還要沿著兩粒子的連線。這裡推出來的是弱形式，對動量已經夠用。

### 3.5 結論：質心的運動方程與動量守恆

[▶ 27:07](https://youtu.be/7BKb5N8JyIk?t=1627)

有一個 $\vec{F}_{12}$ 就有一個 $\vec{F}_{21}$，有一個 $\vec{F}_{\alpha\beta}$ 就有一個 $\vec{F}_{\beta\alpha}$。所有內力**成對相消**，只剩外力。再用 $\vec{P}_{\text{tot}} = M\dot{\vec{R}}_{\text{CM}}$：

$$
\boxed{\frac{d\vec{P}_{\text{tot}}}{dt} = M\ddot{\vec{R}}_{\text{CM}} = \vec{F}_{\text{外}}} \qquad \text{(i)}
$$

- **質心果然可以當成一個質量為 $M$ 的虛擬點粒子**，只受總外力影響。
- 這是一般物體運動方程的**第一條**。還有第二條，後面才會講。

【Q&A】[▶ 28:11](https://youtu.be/7BKb5N8JyIk?t=1691) 學生問：$\vec{F}_{\alpha\beta}$ 和 $\vec{F}_{\beta\alpha}$ 作用在不同的點粒子上，怎麼可以相消？老師答：
- 現在看的是**整個系統**，不是個別的點粒子。
- 而且推導過程裡從頭到尾沒有出現力的作用點，數學上直接就能相加。
- 系統會不會擴張或縮小沒有關係，點粒子本來就可以各自運動。

**動量守恆**（[▶ 29:45](https://youtu.be/7BKb5N8JyIk?t=1785)）：孤立系統沒有外力，$\vec{F}_{\text{外}} = \vec{0}$，所以總動量守恆。

回頭看推導的起點，其實是

$$
\text{空間平移不變} \;\Longrightarrow\; \text{孤立系統的總動量守恆}
$$

【口頭】老師說之後講分析力學時，時間夠的話會再證明一次。

---

## 4. 總動能

### 4.1 質心動能加內動能

[▶ 36:54](https://youtu.be/7BKb5N8JyIk?t=2214)

把 $\vec{r}_\alpha = \vec{R}_{\text{CM}} + \vec{r}_\alpha{}'$ 對時間微分，得到 $\dot{\vec{r}}_\alpha = \dot{\vec{R}}_{\text{CM}} + \dot{\vec{r}}_\alpha{}'$，代入總動能再展開：

$$
\begin{aligned}
\text{KE}_{\text{tot}} &\equiv \sum_\alpha\frac{1}{2}m_\alpha\left|\dot{\vec{r}}_\alpha\right|^2 = \sum_\alpha\frac{1}{2}m_\alpha\left(\dot{\vec{r}}_\alpha{}' + \dot{\vec{R}}_{\text{CM}}\right)\cdot\left(\dot{\vec{r}}_\alpha{}' + \dot{\vec{R}}_{\text{CM}}\right) \\
&= \sum_\alpha\frac{1}{2}m_\alpha\left|\dot{\vec{R}}_{\text{CM}}\right|^2 + \sum_\alpha\frac{1}{2}m_\alpha\left|\dot{\vec{r}}_\alpha{}'\right|^2 + \left(\sum_\alpha m_\alpha\dot{\vec{r}}_\alpha{}'\right)\cdot\dot{\vec{R}}_{\text{CM}}
\end{aligned}
$$

最後的**交叉項是零**：質心系的特色 $\sum_\alpha m_\alpha\vec{r}_\alpha{}' = \vec{0}$ 永遠成立，微分之後還是零。所以

$$
\boxed{\text{KE}_{\text{tot}} = \underbrace{\frac{1}{2}M\left|\dot{\vec{R}}_{\text{CM}}\right|^2}_{\text{KE}_{\text{CM}}} + \underbrace{\sum_\alpha\frac{1}{2}m_\alpha\left|\dot{\vec{r}}_\alpha{}'\right|^2}_{\text{KE}_{\text{內}}}}
$$

- **質心動能** $\text{KE}_{\text{CM}}$：質量 $M$ 的虛擬點粒子的動能。
- **內動能** $\text{KE}_{\text{內}}$：所有點粒子**相對於質心**運動的動能總和。

### 4.2 動能的動力學

[▶ 47:04](https://youtu.be/7BKb5N8JyIk?t=2824)

對每個點粒子，動能的時變率等於合力對它做功的功率 $\vec{F}_\alpha\cdot\dot{\vec{r}}_\alpha$：

$$
\frac{d}{dt}\text{KE}_{\text{tot}} = \sum_\alpha\vec{F}_\alpha\cdot\dot{\vec{r}}_\alpha = \underbrace{\sum_\alpha\dot{\vec{r}}_\alpha\cdot\vec{F}_{\alpha,\text{外}}}_{P_{\text{外}}} + \sum_{\alpha\ne\beta}\dot{\vec{r}}_\alpha\cdot\vec{F}_{\alpha\beta}
$$

$P_{\text{外}}$ 是外力對系統做功的總**功率**（不是動量）。

**內力那一項**，把 $\alpha\beta$ 和 $\beta\alpha$ 配成一對，改成只對 $\alpha < \beta$ 求和（老師留作習題，建議先用 $N = 2$、$N = 3$ 試試看）：

$$
\sum_{\alpha\ne\beta}\dot{\vec{r}}_\alpha\cdot\vec{F}_{\alpha\beta} = \sum_{\alpha<\beta}\left(\dot{\vec{r}}_\alpha\cdot\vec{F}_{\alpha\beta} + \dot{\vec{r}}_\beta\cdot\vec{F}_{\beta\alpha}\right)
$$

代入 $\vec{F}_{\alpha\beta} = -\vec{\nabla}_\alpha U_{\alpha\beta}$、$\vec{F}_{\beta\alpha} = -\vec{\nabla}_\beta U_{\alpha\beta}$，再用連鎖律：

$$
= -\sum_{\alpha<\beta}\left(\dot{\vec{r}}_\alpha\cdot\vec{\nabla}_\alpha U_{\alpha\beta} + \dot{\vec{r}}_\beta\cdot\vec{\nabla}_\beta U_{\alpha\beta}\right) = -\sum_{\alpha<\beta}\frac{d}{dt}U_{\alpha\beta}\left(\vec{r}_\alpha - \vec{r}_\beta\right) = -\frac{dU}{dt}
$$

其中 $U$ 是**整個系統的勢能**：

$$
U \equiv \sum_{\alpha<\beta}U_{\alpha\beta} = \frac{1}{2}\sum_{\alpha\ne\beta}U_{\alpha\beta}
$$

要寫 $\alpha < \beta$，因為 $U_{12}$ 和 $U_{21}$ 是同一個東西，不能算兩次。如果寫 $\alpha\ne\beta$，每一對都算了兩次，就要除以 2。

把 $\frac{dU}{dt}$ 移到左邊：

$$
\boxed{\frac{d}{dt}\left(\text{KE}_{\text{tot}} + U\right) = \frac{dE}{dt} = P_{\text{外}}}
$$

**意思很合理**：外力對系統做正功，總能量增加；做負功，總能量減少。

> 注意和動量不同：內力對**總動量**沒有影響，但對**總動能**有影響，它會讓動能和勢能互相轉換。課本 p. 341 的註腳也特別提醒，內力做的功一般不會消掉。

> 【課本補充】課本的 $U$ 還包含外力的勢能（Eq. (9.51), p. 342）；課堂的 $U$ 只有內力的部分，課本稱為**內勢能（internal potential energy）**（p. 343）。

老師說這部分還有一點沒講完，下一節繼續。

---

## 5. 一頁速查表

| 概念 / 主題 | 核心公式或結論 | 關鍵推導 / 物理意義 |
|---|---|---|
| 質心 | $\vec{R}_{\text{CM}} = \frac{1}{M}\sum_\alpha m_\alpha\vec{r}_\alpha$ | 用質量加權的平均位置 |
| 質心系的特色 | $\sum_\alpha m_\alpha\vec{r}_\alpha{}' = \vec{0}$ | 代入 $\vec{r}_\alpha{}' = \vec{r}_\alpha - \vec{R}_{\text{CM}}$ |
| 總動量 | $\vec{P}_{\text{tot}} = M\dot{\vec{R}}_{\text{CM}}$ | 質心定義兩邊微分 |
| 牛頓第三定律 | $\vec{F}_{\beta\alpha} = -\vec{F}_{\alpha\beta}$ | 空間平移不變，$U_{\alpha\beta}$ 只看 $\vec{r}_\alpha - \vec{r}_\beta$ |
| 質心的運動方程 | $M\ddot{\vec{R}}_{\text{CM}} = \vec{F}_{\text{外}}$ | 內力成對相消 |
| 動量守恆 | $\vec{F}_{\text{外}} = \vec{0}$ 時 $\vec{P}_{\text{tot}}$ 不變 | 來自空間平移不變 |
| 總動能 | $\text{KE}_{\text{tot}} = \text{KE}_{\text{CM}} + \text{KE}_{\text{內}}$ | 交叉項因質心系的特色而消失 |
| 系統的勢能 | $U = \sum_{\alpha<\beta}U_{\alpha\beta}$ | 每一對只算一次 |
| 能量的變化率 | $\frac{d}{dt}\left(\text{KE}_{\text{tot}} + U\right) = P_{\text{外}}$ | 內力的功率等於 $-\frac{dU}{dt}$ |

---

## 6. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 三個物理量中的第三個：角動量 | 第 15 集（5-2）：點粒子系統（續） |
| 物體的第二條運動方程 | 第 15 集（5-2）：點粒子系統（續） |
| 把質心運動和相對運動分開 | 第 47–48 集（理論力學（二）1-1、1-2）：二粒子聯心力問題與折合質量 |

---

## 附：本集一句話總結

> **任何物體都可以看成點粒子系統；內力因為空間平移不變而成對相消，所以質心就像一個質量 $M$ 的點粒子，只受外力影響；總動能則等於質心動能加上相對於質心的內動能。**

---

*筆記依據林立教授「理論力學（一）」5-1 錄影逐字稿（whisper large-v3-turbo，52:56）、黑板影格與 `Thornton & Marion`（5th ed.）§§9.1–9.3, 9.5 整理。*
