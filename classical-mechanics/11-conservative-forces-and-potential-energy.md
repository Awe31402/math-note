---
course: 理論力學（一）（中興大學物理系，林立）
episode: 11
lecture: 4-1（保守力與勢能）
date: —
video: https://youtu.be/1LuIUw0HqZo
notes: 課本 `Thornton & Marion` Ch. 2 §§2.5–2.6 (pp. 78–83)；非保守力為何無勢能、負號的虛擬外力推導與一維必保守討論為課堂核心展開
---

# 第 11 集 · 4-1：保守力定義、勢能函數負號的由來與一維保守力 [▶ 影片](https://youtu.be/1LuIUw0HqZo)

← 上一集：[10 點電荷在均勻靜磁場中的運動](10-charged-particle-in-uniform-magnetic-field.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[12](12-one-dimensional-conservative-force-and-equilibrium.md) →

> **課程**：理論力學（一）（Classical Mechanics I），國立中興大學物理系 — 第 11 集
> **講者**：林立教授
> **來源**：YouTube 錄影逐字稿（55:30，whisper large-v3-turbo）＋ 黑板影格核對 ＋ 課本 `Thornton & Marion`（5th ed.）§§2.5–2.6, pp. 78–83
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課堂討論】` 講者問、學生答
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「勢能」聽成「適能／蓄能／是能」、「若且唯若」聽成「弱且微弱／弱且为弱」、「當且僅當」聽成「当且紧当」、「顯函數」聽成「显函数」、「旋度定理」聽成「旋渡定理」、「負梯度」聽成「復提度／复提度」、「算符」聽成「算幅」、「線積分」聽成「限积分」、「做功／正功／負功」聽成「做工／正宫／正攻／复工」、「焦耳」聽成「胶耳」、「$\vec{F}_{\text{外}}$」聽成「Fy／F1」、「$\mathrm{KE}_{\text{系}}$」聽成「K1系统」、「功動能定理」聽成「功能定理」、「$\vec{r}_0$」聽成「20／R0」、「路徑」聽成「入境」、「常微分方程」聽成「长微分方程／常为分方程」、「連鎖律」聽成「连锁绿」、「全微分」聽成「权为分」、「質點」聽成「值点／指点」。以下正文皆已依黑板影格還原，不再逐處標註。另外 `38:37–41:06` 與 `46:29–48:28` 為擦黑板與停頓空檔，字幕出現雜訊幻覺，略過。

> 這一集深入重構大一普物學過的「保守力與勢能」觀念：首先嚴格給出**保守力**的定義（特別強調「非時間顯函數」與「線積分路徑無關」兩條件缺一不可）以及封閉路徑積分為零、旋度為零（$\vec{\nabla}\times\vec{F} = \vec{0}$）的等價判準；接著定義勢能函數 $U\left(\vec{r}\right)$ 並與三元微積分基本定理 $\vec{F} = -\vec{\nabla}U$ 對應，再用反證視角徹底回答兩個根本問題——**為何只有保守力能定義勢能（而非保守力不能）**、以及**定義式裡的負號究竟從何而來**（透過系統＋外界與虛擬準靜外力 $\vec{F}_{\text{外}} = -\vec{F}$ 推導）；最後指出一維空間中只要 $F = F\left(x\right)$ 就必為保守力，並用「同乘 $\dot{x}$」推出一般一維保守力問題的能量守恆。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 保守力的嚴格定義與等價判準](#1-保守力的嚴格定義與等價判準)
  - [1.1 保守力定義（兩項條件缺一不可）](#11-保守力定義兩項條件缺一不可)
  - [1.2 封閉路徑積分為零與旋度為零](#12-封閉路徑積分為零與旋度為零)
- [2. 勢能函數的定義與負梯度關係](#2-勢能函數的定義與負梯度關係)
  - [2.1 基準點、變化量與無絕對意義](#21-基準點變化量與無絕對意義)
  - [2.2 負梯度與三元微積分基本定理](#22-負梯度與三元微積分基本定理)
- [3. 兩個根本問題：存在性與負號的物理根源](#3-兩個根本問題存在性與負號的物理根源)
  - [3.1 為何保守力可以定義勢能，而非保守力不能？](#31-為何保守力可以定義勢能而非保守力不能)
  - [3.2 定義式裡的負號從哪裡來？（虛擬外力推導）](#32-定義式裡的負號從哪裡來虛擬外力推導)
- [4. 一維空間的特殊性與一般一維保守力運動方程](#4-一維空間的特殊性與一般一維保守力運動方程)
  - [4.1 為何一維位置力必為保守力？](#41-為何一維位置力必為保守力)
  - [4.2 同乘 $\dot{x}$ 求得能量守恆（下集續解）](#42-同乘-dotx-求得能量守恆下集續解)
- [5. 一頁速查表](#5-一頁速查表)
- [6. 與後續集數的連結](#6-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本（Thornton & Marion 5th ed.） |
|---|---|---|
| 保守力的嚴格定義與 $\oint d\vec{r}\cdot\vec{F}=0 \iff \vec{\nabla}\times\vec{F}=\vec{0}$ | [▶ 00:00](https://youtu.be/1LuIUw0HqZo?t=0) | §2.5 (pp. 78–79) |
| 勢能函數 $U\left(\vec{r}\right)$ 定義與 $\vec{F} = -\vec{\nabla}U$ | [▶ 09:13](https://youtu.be/1LuIUw0HqZo?t=553) | §2.5 Eqs. (2.87)–(2.89) (pp. 78–79) |
| 為什麼非保守力沒有勢能函數（過程量） | [▶ 17:09](https://youtu.be/1LuIUw0HqZo?t=1029) | 課堂深入補充 |
| 為什麼勢能定義有負號（系統＋外界虛擬外力論證） | [▶ 25:25](https://youtu.be/1LuIUw0HqZo?t=1525) | 課堂深入補充 |
| 一維空間記號與 $F = F\left(x\right)$ 必為保守力 | [▶ 41:07](https://youtu.be/1LuIUw0HqZo?t=2467) | §2.6 (p. 83) |
| 一般一維保守力例題：同乘 $\dot{x}$ 導出總能量守恆 | [▶ 48:29](https://youtu.be/1LuIUw0HqZo?t=2909) | §2.6 Eq. (2.96) (p. 83) |

---

## 1. 保守力的嚴格定義與等價判準

[▶ 00:00](https://youtu.be/1LuIUw0HqZo?t=0)

### 1.1 保守力定義（兩項條件缺一不可）

【口頭】因為是定義，邏輯上永遠是**若且唯若**（台灣教科書用語；大陸簡體字教科書稱**當且僅當**）：

> 一個力 $\vec{F}$ 稱為**保守力（conservative force）**，若且唯若同時滿足以下兩條條件：
> 1. $\vec{F} = \vec{F}\left(\vec{r}\right)$，僅為空間位置 $\left(x, y, z\right)$ 的函數——**不可為時間 $t$ 的顯函數**；
> 2. **且**對任意起始點 $\vec{r}_i$ 與末尾點 $\vec{r}_f$，線積分
>    $$
>    \int_{\vec{r}_i}^{\vec{r}_f} d\vec{r}' \cdot \vec{F}\left(\vec{r}'\right)
>    $$
>    的數值只與 $\vec{r}_i, \vec{r}_f$ 有關，與從 $\vec{r}_i$ 走到 $\vec{r}_f$ 所取的**路徑無關**。

**特別強調第一條件**（[▶ 01:31](https://youtu.be/1LuIUw0HqZo?t=91)）：大一普物常把保守力簡化成「做功與路徑無關的力」，但很多人會漏掉「非時間顯函數」的限制。即使存在某個顯含時間的力 $\vec{F}\left(\vec{r}, t\right)$ 在每一固定時刻 $t$ 做功都與路徑無關，只要它顯含時間 $t$，在我們的定義下就**立刻排除在保守力之外**（這與後續機械能是否守恆密切相關；對照 `Thornton & Marion` §2.5 Eq. (2.95), p. 81：當 $\frac{\partial U}{\partial t} \ne 0$ 時 $\frac{dE}{dt} = \frac{\partial U}{\partial t} \ne 0$，能量不守恆）。

### 1.2 封閉路徑積分為零與旋度為零

[▶ 03:35](https://youtu.be/1LuIUw0HqZo?t=215)

在實際問題中，直接用定義驗證「對無窮多組端點與無窮多條路徑都路徑無關」幾乎不可能。為此，從定義出發可證明以下雙向等價鏈：

$$
\vec{F} = \vec{F}\left(\vec{r}\right) \text{ 為保守力}
\;\Longleftrightarrow\;
\oint_L d\vec{r} \cdot \vec{F}\left(\vec{r}\right) = 0 \text{（對任意封閉路徑 } L\text{）}
\;\Longleftrightarrow\;
\vec{\nabla} \times \vec{F}\left(\vec{r}\right) = \vec{0} \text{（對任意 } \vec{r}\text{）}
$$

- **第一個 $\Longleftrightarrow$ 的圖解證明**（[▶ 05:37](https://youtu.be/1LuIUw0HqZo?t=337)）：
  - （$\Longrightarrow$）設路徑無關，任取從 $\vec{r}_i$ 到 $\vec{r}_f$ 的兩條路徑 $C_1, C_2$，有 $\int_{C_1} d\vec{r}\cdot\vec{F} = \int_{C_2} d\vec{r}\cdot\vec{F}$。將 $C_2$ 反向記為 $-C_2$（積分多一負號）並移到左邊，即得沿封閉迴路 $C_1 \cup \left(-C_2\right)$ 的積分 $\oint d\vec{r}\cdot\vec{F} = 0$。
  - （$\Longleftarrow$）任取封閉路徑 $L$ 且 $\oint_L d\vec{r}\cdot\vec{F} = 0$，在 $L$ 上任選兩點 $\vec{r}_i, \vec{r}_f$ 把迴路拆成從 $\vec{r}_i \to \vec{r}_f$ 的 $C_1$ 與從 $\vec{r}_f \to \vec{r}_i$ 的 $-C_2$，移項並將負號吸收為路徑反向，立得 $\int_{C_1} d\vec{r}\cdot\vec{F} = \int_{C_2} d\vec{r}\cdot\vec{F}$。
- **第二個 $\Longleftrightarrow$**：直接由電磁學已學過的**旋度定理（Stokes' theorem）** $\oint_{\partial S} d\vec{r}\cdot\vec{F} = \iint_S d\vec{a}\cdot\left(\vec{\nabla}\times\vec{F}\right)$ 證得（註：嚴格上須在單連通區域內成立）。

在實務上，要檢驗一個 $\vec{F}\left(x, y, z\right)$ 是否為保守力，直接計算 **$\vec{\nabla} \times \vec{F} = \vec{0}$** 是最方便的方法。

---

## 2. 勢能函數的定義與負梯度關係

[▶ 09:13](https://youtu.be/1LuIUw0HqZo?t=553)

### 2.1 基準點、變化量與無絕對意義

已知 $\vec{F} = \vec{F}\left(\vec{r}\right)$ 為保守力，任選空間中一個**基準點（參考點）** $\vec{r}_0$（可以是原點，也可以不是），定義其對應的**勢能函數（potential energy function）** $U\left(\vec{r}\right)$ 為：

$$
U\left(\vec{r}\right) \equiv -\int_{\vec{r}_0}^{\vec{r}} d\vec{r}' \cdot \vec{F}\left(\vec{r}'\right) + C = -\int_{\vec{r}_0}^{\vec{r}} d\vec{r}' \cdot \vec{F}\left(\vec{r}'\right) + U\left(\vec{r}_0\right)
$$

（註：[▶ 10:14](https://youtu.be/1LuIUw0HqZo?t=614) 老師寫黑板時短暫漏寫括號內的負號，隨即當場補上。）

將 $U\left(\vec{r}_0\right)$ 移到左邊，改寫成勢能變化量的形式：

$$
\Delta U \equiv U\left(\vec{r}\right) - U\left(\vec{r}_0\right) = -\int_{\vec{r}_0}^{\vec{r}} d\vec{r}' \cdot \vec{F}\left(\vec{r}'\right)
$$

此式清楚凸顯一個經典結論：**勢能函數的絕對數值沒有物理意義，只有它的變化量 $\Delta U$ 才有物理意義**——因為基準點 $\vec{r}_0$ 上的數值 $C = U\left(\vec{r}_0\right)$ 完全可以任意指定（取 $0$、$+1$、$-100$ 皆可）。

### 2.2 負梯度與三元微積分基本定理

[▶ 13:29](https://youtu.be/1LuIUw0HqZo?t=809)

由上述定義式可雙向等價地推導出「已知勢能求保守力」的公式——**保守力等於勢能函數的負梯度（negative gradient）**：

$$
U\left(\vec{r}\right) = U\left(\vec{r}_0\right) - \int_{\vec{r}_0}^{\vec{r}} d\vec{r}' \cdot \vec{F}\left(\vec{r}'\right)
\;\Longleftrightarrow\;
\vec{F}\left(\vec{r}\right) = -\vec{\nabla} U\left(\vec{r}\right)
$$

- 在右式中，因為梯度算符 $\vec{\nabla}$ 作用在任意常數 $C = U\left(\vec{r}_0\right)$ 上恆為 $\vec{0}$，因此任意常數自動消失，對應的保守力唯一不變。
- **數學本質對比**（[▶ 15:02](https://youtu.be/1LuIUw0HqZo?t=902)）：這條雙向關係在微積分上無非是**三元函數的微積分基本定理**（微分與積分互為反運算），正好對應大一學過的單元函數版本：

$$
U\left(x\right) = U\left(x_0\right) - \int_{x_0}^{x} dx'\,F\left(x'\right)
\;\Longleftrightarrow\;
F\left(x\right) = -\frac{d}{dx} U\left(x\right)
$$

---

## 3. 兩個根本問題：存在性與負號的物理根源

### 3.1 為何保守力可以定義勢能，而非保守力不能？

[▶ 17:09](https://youtu.be/1LuIUw0HqZo?t=1029)

老師先區分兩個層次的問題：
- **物理上為何要定義勢能？** 答案很直白：因為勢能在物理學中極為有用（能量守恆、分析力學的核心）。
- **數學上為何針對保守力「做得到」定義勢能函數？** 反過來檢視**非保守力**就一目了然：

設 $\vec{F}$ 為非保守力，固定起點 $\vec{r}_i$ 與終點 $\vec{r}_f$。因為做功與路徑有關，積分

$$
-\int_{\vec{r}_i}^{\vec{r}_f} d\vec{r} \cdot \vec{F}\left(\vec{r}\right)
$$

是一個**過程量（process-dependent quantity）**（【口頭】與平衡態熱力學第一定律中「做功量是過程量」完全同義）。

若誤把非保守力當成保守力、任意指定 $U\left(\vec{r}_i\right) = 0$ 後試圖定出 $U\left(\vec{r}_f\right)$：沿不同路徑從 $\vec{r}_i$ 走到 $\vec{r}_f$ 會算得無窮多個不同的數值！既然勢能函數必須是只依賴空間座標 $\left(x, y, z\right)$ 的單值函數，這些互相打架的數值便意味著**對非保守力而言，勢能函數 $U\left(\vec{r}\right)$ 根本不存在**。

反之，對於保守力，一旦基準點數值 $U\left(\vec{r}_0\right)$ 選定，因積分與路徑無關，空間中每一點的 $U\left(\vec{r}\right)$ 都被**唯一決定**，勢能函數因此在數學上良定義（well-defined）。

### 3.2 定義式裡的負號從哪裡來？（虛擬外力推導）

[▶ 25:25](https://youtu.be/1LuIUw0HqZo?t=1525)

正因為定義式 $U\left(\vec{r}\right) = -\int_{\vec{r}_0}^{\vec{r}} d\vec{r}' \cdot \vec{F}\left(\vec{r}'\right) + U\left(\vec{r}_0\right)$ 前面有一個**負號**，才導致 $\vec{F} = -\vec{\nabla}U$——也就是**保守力的方向永遠從勢能高處指向勢能低處**。為什麼一定要放這個負號？老師用一套「系統＋外界＋虛擬外力」的思維實驗給出根源解釋：

1. **界定系統與外界**（[▶ 26:59](https://youtu.be/1LuIUw0HqZo?t=1619)）：
   - 考慮質量為 $m$ 的質點受到某保守力 $\vec{F}$ 作用；事出必有因，必有發出這個力的來源（另一物體，設質量為 $M$）。
   - 將「質點 $m$ ＋ 施力源 $M$」一起圈起來視為一個**系統**，圈外稱為**外界（環境）**；此時保守力 $\vec{F}$ 成為系統的**內力**。
   - 「系統＋外界＝全宇宙（孤立系統）」，由深信不疑的全宇宙能量守恆定律：
     $$
     \Delta E_{\text{系}} = W_{\text{外}}
     $$
     （外界對系統做正功，外界消耗的能量流入系統使系統總能增加；做負功則系統能量流向外界。）
   - 系統總能量由動能與勢能組成：$\Delta E_{\text{系}} = \Delta\left(\mathrm{KE}_{\text{系}} + U\right)$。一般情況下，若不知外界做功的細節（例如做了 $10\text{ J}$ 正功），無法分辨這 $10\text{ J}$ 究竟分配給動能還是勢能。

2. **虛擬一個準靜外力做功過程（三條設定）**（[▶ 32:43](https://youtu.be/1LuIUw0HqZo?t=1963)）：
   - **設定一**：讓外力 $\vec{F}_{\text{外}}$ 只作用在質點 $m$ 上；
   - **設定二**：另用方法把大物體 $M$ 固定不動（或維持等速），使 $M$ 的動能全程不變；
   - **設定三**：在移動質點 $m$ 的整個過程中，時時刻刻保持外力與內力（保守力）大小相等、方向相反：
     $$
     \vec{F}_{\text{外}} = -\vec{F}
     $$

3. **結論推導**（[▶ 35:51](https://youtu.be/1LuIUw0HqZo?t=2151)）：
   - 對質點 $m$ 而言，全程合力 $\vec{F} + \vec{F}_{\text{外}} = \vec{0}$，由功動能定理知 $m$ 的動能不變；加上 $M$ 的動能也不變，因此整個系統的動能變化為零（$\Delta \mathrm{KE}_{\text{系}} = 0$），能量平衡式簡化為：
     $$
     \Delta U = \Delta E_{\text{系}} = W_{\text{外}}
     $$
   - 計算外力做功並代入 $\vec{F}_{\text{外}} = -\vec{F}$：
     $$
     \Delta U = W_{\text{外}} = \int_{\vec{r}_i}^{\vec{r}_f} d\vec{r} \cdot \vec{F}_{\text{外}} = \int_{\vec{r}_i}^{\vec{r}_f} d\vec{r} \cdot \left(-\vec{F}\right) = -\int_{\vec{r}_i}^{\vec{r}_f} d\vec{r} \cdot \vec{F}
     $$

這個負號的物理意義由此徹底明朗：**外力對抗保守力（$\vec{F}_{\text{外}} = -\vec{F}$）把系統能量存進勢能裡，所以勢能增量等於保守力所做功的負值**。

---

## 4. 一維空間的特殊性與一般一維保守力運動方程

[▶ 41:07](https://youtu.be/1LuIUw0HqZo?t=2467)

### 4.1 為何一維位置力必為保守力？

先再次重申一維記號習慣（以後不再贅述）：三維向量寫作 $\vec{F} = F_x\vec{e}_x + F_y\vec{e}_y + F_z\vec{e}_z$，不可拿掉基底；但一維向量永遠只有單一方向 $\vec{F} = F\vec{e}_x$，拿掉 $\vec{e}_x$ 後僅用純量數值 $F$ 的正負號表示方向並無歧義。

【課堂討論】[▶ 44:20](https://youtu.be/1LuIUw0HqZo?t=2660) 老師提問：對一維力 $F = F\left(x\right)$（已排除顯含時間 $t$），它和三維空間相比有何特殊之處？同學回答：「沒有路徑問題。」老師大讚觀念非常清楚（給 98 分）——

> **在一維空間中，只要力僅為位置函數 $F = F\left(x\right)$（不是時間 $t$ 的顯函數），就必定是保守力**，不須再額外檢驗路徑無關性（三維空間的 $\vec{F}\left(\vec{r}\right)$ 則未必是保守力，仍須檢查 $\vec{\nabla}\times\vec{F} = \vec{0}$）。

（註：老師將「為何沒有路徑問題說得更嚴密」留給未聽懂的同學自己思考；直覺上在一維直線上從 $x_i$ 到 $x_f$ 若有折返，來回重疊的區段 $\int_{a}^{b} F\left(x\right)dx + \int_{b}^{a} F\left(x\right)dx = 0$ 自動抵消，線積分恆等於單變數定積分 $\int_{x_i}^{x_f} F\left(x\right)dx$。）

### 4.2 同乘 $\dot{x}$ 求得能量守恆（下集續解）

[▶ 48:29](https://youtu.be/1LuIUw0HqZo?t=2909)

考慮一個高度一般性的例題：一維空間（$x$ 軸）中，質量為 $m$ 的質點在某未知具體形式的保守力 $F = F\left(x\right) = -\frac{d}{dx} U\left(x\right)$ 作用下運動。相對於慣性系（例如忽略地球自轉公轉的地面參考系），運動方程為：

$$
m\ddot{x} = F\left(x\right) = -\frac{d}{dx} U\left(x\right)
$$

若 $F\left(x\right)$ 形式複雜，硬對時間 $t$ 積分兩次會直接撞牆；因此第三度使出「**同乘 $\dot{x}$**」的小撇步（[▶ 52:39](https://youtu.be/1LuIUw0HqZo?t=3159)）：

$$
m\dot{x}\ddot{x} = -\dot{x}\frac{d}{dx} U\left(x\right)
$$

兩邊分別認出對時間的全微分（右邊用連鎖律 $\frac{dU}{dt} = \frac{dU}{dx}\dot{x}$）：

$$
\frac{d}{dt}\left(\frac{1}{2}m\dot{x}^2\right) = -\frac{d}{dt} U\left(x\right) \quad\Longrightarrow\quad \frac{d}{dt}\left(\frac{1}{2}m\dot{x}^2 + U\left(x\right)\right) = 0
$$

括號內的量不隨時間改變，即得本問題唯一的守恆量——**總能量 $E$**：

$$
\frac{1}{2}m\dot{x}^2 + U\left(x\right) = E = \text{常數}
$$

其中常數 $E$ 的數值無法從微分方程本身解出，而必須由**初始條件**（$t = 0$ 時的初始位置 $x\left(0\right)$ 與初始速度 $\dot{x}\left(0\right)$）代入決定。下一集（4-2）將接著示範如何利用這個守恆量 $E$ 求解 $x\left(t\right)$ 與分析運動行為。

---

## 5. 一頁速查表

| 概念 / 公式 | 表達式 | 關鍵推導 / 物理意義 |
|---|---|---|
| 保守力定義 | $\vec{F} = \vec{F}\left(\vec{r}\right)$（非 $t$ 顯函數）**且** $\int_{\vec{r}_i}^{\vec{r}_f} d\vec{r}'\cdot\vec{F}$ 與路徑無關 | 兩條件缺一不可；顯含時間 $t$ 的力一律先排除 |
| 保守力等價判準 | $\oint_L d\vec{r}\cdot\vec{F} = 0 \iff \vec{\nabla}\times\vec{F} = \vec{0}$ | 拆閉合路徑為兩條路徑；第二箭頭用旋度定理（實作最簡便判準） |
| 勢能定義與負梯度 | $U\left(\vec{r}\right) = U\left(\vec{r}_0\right) - \int_{\vec{r}_0}^{\vec{r}} d\vec{r}'\cdot\vec{F}\left(\vec{r}'\right) \iff \vec{F} = -\vec{\nabla}U$ | 三元微積分基本定理；僅 $\Delta U$ 有物理意義，基準值 $U\left(\vec{r}_0\right)$ 任意 |
| 非保守力無勢能 | $-\int_{\vec{r}_i}^{\vec{r}_f} d\vec{r}\cdot\vec{F}$ 為過程量 | 隨路徑給出無窮多個值，無法定義單值座標函數 $U\left(\vec{r}\right)$ |
| 負號物理來源 | 系統（$m+M$）中 $\vec{F}_{\text{外}} = -\vec{F}$ 保持 $\Delta \mathrm{KE}_{\text{系}} = 0$ | $\Delta U = W_{\text{外}} = \int d\vec{r}\cdot\left(-\vec{F}\right) = -\int d\vec{r}\cdot\vec{F}$ |
| 一維保守力 | 僅需 $F = F\left(x\right)$（非 $t$ 顯函數）即保證保守 | 一維無路徑分歧問題；同乘 $\dot{x}$ 得 $\frac{1}{2}m\dot{x}^2 + U\left(x\right) = E$ |

---

## 6. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 一般一維保守力與總能量守恆 $E = \frac{1}{2}m\dot{x}^2 + U\left(x\right)$ | 第 12 集（4-2）：具體一維保守力例題的求解與勢能曲線分析 |
| 系統（$m + M$）與施力來源、「勢能屬於整個系統」的伏筆 | 第 13 集（4-3）：如何正確地看待勢能（本學期重點！） |
| $\vec{F} = -\vec{\nabla}U$ 與勢能差之物理意義 | 第 34–46 集（拉氏與哈密頓力學）：以 $L = T - U$ 與 $H = T + U$ 建立運動方程 |

---

## 附：本集一句話總結

> **保守力必須同時滿足「非時間顯函數」與「線積分路徑無關」（等價於 $\vec{\nabla}\times\vec{F}=\vec{0}$），才存在單值勢能函數 $U\left(\vec{r}\right)$；而定義式與 $\vec{F}=-\vec{\nabla}U$ 中的負號，根源於全宇宙能量守恆下外力以 $\vec{F}_{\text{外}}=-\vec{F}$ 準靜移動系統所做的功 $\Delta U = W_{\text{外}} = -\int d\vec{r}\cdot\vec{F}$。**

---

*筆記依據林立教授「理論力學（一）」4-1 錄影逐字稿（whisper large-v3-turbo，55:30）、黑板影格與 `Thornton & Marion`（5th ed.）§§2.5–2.6 整理。*
