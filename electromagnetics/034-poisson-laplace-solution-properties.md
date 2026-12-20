---
course: 電磁學（一）（中興大學物理系）
episode: 34
lecture: 電磁學（一）12-1 Poisson方程與Laplace方程的解的性質
date: 2020-12-01（YouTube 上傳日）
video: https://youtu.be/OGtPMCC8_HA
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. Fig. 2.35（p. 88）、§3.1.1–3.1.4（pp. 113–118）、Problem 1.61(c)(d)（p. 57）（PDF pp. 107, 132–137, 76）
---

# 第 34 集 · 電磁學（一）12-1：Poisson 方程與 Laplace 方程的解的性質——靜電學鐵三角、表述六、三類邊界條件、極值只在邊界、格林公式 [▶ 影片](https://youtu.be/OGtPMCC8_HA)

← 上一集：[033（作用在導體表面上的靜電力）](033-electrostatic-force-on-conductor-surface.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[035（Poisson 含 Laplace 方程的定解唯一性定理）](035-poisson-laplace-uniqueness-theorems.md) →

> **課程**：電磁學（一）（Electromagnetism I），國立中興大學物理學系 — 第 34 集
> **講者**：中興大學物理系教授（姓名待確認，見第 001 集待確認清單）
> **來源**：YouTube 錄影逐字稿（55:22，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §2.3.5 Fig. 2.35、§3.1（SI 單位制）
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：「源跟場」→ 圆跟场、「靜電荷」→ 静电课／静电盒、「靜電場」→ 静电厂／进电场、「靜電位」→ 静电式／静电室／进电式／静见式、「旋度」→ 旋渡／全度、「附加常數」→ 复加常数、「理論基礎」→ 理论基辅、「積分」→ 气氛、「掛」→ 刮、「靜電學」→ 静见学／静电水、「Laplace 算符」→ Laplace算负、「$\epsilon_0$」→ Y0／一次了零、「Poisson 方程」→ Person方程／破颂方程／Poson方程／剖颂方程／Bossom方程／普送方程／PoSong方程、「恆等於」→ 横等于、「三重連通區域」→ 三重连通区域、「Dirichlet」→ Directly／Dirichlitz、「待解」→ 代解、「內法線」→ 内发线／内发现、「外法線」→ 外发线、「梯度」→ 七度／尺踢度、「Neumann 型」→ Neumann星、「挑我毛病」→ 敲我毛病／挑我毛衣、「Laplace」→ 拉克拉斯／答plus／La Classe／卡比达斯、「非齊次」→ 非其次、「可線性疊加」→ 可线性别加、「解」→ 减、「$\psi$」→ PuC／普斯里／PoC、「二次微分」→ 乘为分、「斜率」→ 斜律、「反證法」→ 反正法、「零正」→ 临正、「$\Omega^\varepsilon$」→ Omega Y／OmEY、「$\varepsilon$」→ Y、「$\vec{r}_0$」→ 二零、「正圓球」→ 正元球、「實數」→ 时数、「常向量場」→ 长向量长、「直觀」→ 器官、「習題」→ 洗涕／其題、「極小值」→ 极脚值、「格林」→ 革零、「可偏導」→ 可偏倒、「$n$」→ anta。`39:34–41:04`、`42:05` 句尾、`43:59–46:54`、`49:15–50:15` 為板書空檔的 whisper 靜音幻覺字幕（「謝謝大家」「請不吝點贊 訂閱 轉發」「OK」「嗯」等），正文略過。

> 這一集先介紹課本的**靜電學鐵三角**：$\rho$、$\vec{E}$、$V$ 三個量之間六條路，分別對應表述二、四、五、六等。表述五（先算純量的 $V$）通常比表述二方便，但遇到**導體**時，$\rho$ 事先不知道，積分做不下去。辦法是把導體表面當成**邊界**（$V$ 在上面是常數），改走**表述六**：Poisson 方程 $\nabla^2 V = -\rho/\epsilon_0$（$\rho = 0$ 時是 Laplace 方程）加**邊界條件**，求**定解**。邊界條件分三類：Dirichlet（給值）、Neumann（給法向導數）、混合型。接著把方程寫成純數學形式 $\nabla^2\psi = h$，證明 **Laplace 方程的解的極大值和極小值只能出現在邊界上**（一維直接看、三維用反證法 + 散度定理），並指出一個常見的「直觀證明」用了 Helmholtz 定理，**在有限區域不成立**。留一個習題（$h > 0$ 時呢？）後，證明**格林第一、第二公式**，為下一集的唯一性定理做準備。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 靜電學鐵三角](#1-靜電學鐵三角)
- [2. 為什麼需要表述六](#2-為什麼需要表述六)
- [3. Poisson 方程與 Laplace 方程](#3-poisson-方程與-laplace-方程)
- [4. 三類邊界條件](#4-三類邊界條件)
- [5. Laplace 方程的解：極值只出現在邊界上](#5-laplace-方程的解極值只出現在邊界上)
  - [5.1 一維情況](#51-一維情況)
  - [5.2 三維：反證法](#52-三維反證法)
  - [5.3 一個不能用的「直觀證明」](#53-一個不能用的直觀證明)
  - [5.4 習題：Poisson 方程的解呢](#54-習題poisson-方程的解呢)
- [6. 格林第一、第二公式](#6-格林第一第二公式)
- [7. 一頁速查表](#7-一頁速查表)
- [8. 與後續集數的連結](#8-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本（Griffiths 4th Ed.） |
|---|---|---|
| 靜電學鐵三角 | [▶ 00:00](https://youtu.be/OGtPMCC8_HA?t=0) | Fig. 2.35（p. 88） |
| 導體 → $\rho$ 未知 → 表述六；Poisson／Laplace 方程 | [▶ 06:42](https://youtu.be/OGtPMCC8_HA?t=402) | §3.1.1 Eq. (3.3)–(3.4)（p. 113） |
| 三類邊界條件 | [▶ 16:08](https://youtu.be/OGtPMCC8_HA?t=968) | §3.1.5（p. 119） |
| Laplace 方程的解：極值只在邊界 | [▶ 21:52](https://youtu.be/OGtPMCC8_HA?t=1312) | §3.1.2–3.1.4（pp. 114–118） |
| 習題：$h > 0$ 的 Poisson 方程 | [▶ 41:04](https://youtu.be/OGtPMCC8_HA?t=2464) | — |
| 格林第一、第二公式 | [▶ 43:26](https://youtu.be/OGtPMCC8_HA?t=2606) | Problem 1.61(c)(d)（p. 57） |

**記號**（與第 [035](035-poisson-laplace-uniqueness-theorems.md) 集一致）：待解函數 $\psi\left(\vec{r}\right)$，Poisson 方程右邊 $h\left(\vec{r}\right)$，Dirichlet 邊界值 $f$、Neumann 邊界值 $g$，格林公式用 $u$、$v$。

---

## 1. 靜電學鐵三角

[▶ 00:00](https://youtu.be/OGtPMCC8_HA?t=0)

課本第 88 頁有一張圖：**靜電學的鐵三角**——靜電學中扮演最主要角色的三個量。

- 原本只有兩個：**源**（靜電荷的空間分佈 $\rho$）和**場**（靜電場 $\vec{E}$）（[▶ 00:30](https://youtu.be/OGtPMCC8_HA?t=30)）。
- 靜電場有重大特色：旋度為 0，因此可以引入**靜電位** $V$，出現第三個主角。「鐵二角」變成「鐵三角」。
- 掌握三者之間怎麼從一個量走到另一個量，「對靜電學理論的把握就差不多到家了」（[▶ 01:00](https://youtu.be/OGtPMCC8_HA?t=60)）。

| 從 → 到 | 公式 | 對應 |
|---|---|---|
| $\rho\to\vec{E}$ | $\vec{E} = \dfrac{1}{4\pi\epsilon_0}\displaystyle\iiint\rho\left(\vec{r}\,'\right)\frac{\vec{e}_{\mathscr{r}}}{\mathscr{r}^2}d^3 r'$ | 表述二 |
| $\vec{E}\to\rho$ | $\rho = \epsilon_0\nabla\cdot\vec{E}$ | 表述四（高斯定律微分形式）（[▶ 01:30](https://youtu.be/OGtPMCC8_HA?t=90)） |
| $V\to\vec{E}$ | $\vec{E} = -\nabla V$ | （[▶ 02:02](https://youtu.be/OGtPMCC8_HA?t=122)） |
| $\vec{E}\to V$ | $V\left(\vec{r}\right) = -\displaystyle\int_{\mathcal{O}}^{\vec{r}}\vec{E}\cdot d\vec{r} + C$ | 嚴格說得到的是 $V - C$，$C$ 是基準點上的值（[▶ 02:32](https://youtu.be/OGtPMCC8_HA?t=152)） |
| $\rho\to V$ | $V = \dfrac{1}{4\pi\epsilon_0}\displaystyle\iiint\frac{\rho\left(\vec{r}\,'\right)}{\mathscr{r}}d^3 r' + C$ | 表述五（[▶ 04:06](https://youtu.be/OGtPMCC8_HA?t=246)） |
| $V\to\rho$ | $\rho = -\epsilon_0\nabla^2 V$ | 表述六（[▶ 06:10](https://youtu.be/OGtPMCC8_HA?t=370)） |

- 靜電位、靜電勢能以及所有勢能都有一個共同特色：**絕對數值沒有物理意義，只有變化量才有**，所以基準點上的值可以任意選定（[▶ 02:32](https://youtu.be/OGtPMCC8_HA?t=152)）。
- **引入 $V$ 的好處**：$\vec{E}$ 是向量場，三個分量，先天上比較麻烦；$V$ 是純量場，就它一個，處理起來容易（[▶ 03:04](https://youtu.be/OGtPMCC8_HA?t=184)）。講靜電勢能時也提過，靜電位本身也有物理意義（[▶ 03:35](https://youtu.be/OGtPMCC8_HA?t=215)）。
- 表述二的積分要處理向量，向量在積分過程中通常會改變，「一不小心會漏掉一個什麼 $\cos$ 因子，我以前就犯過這個錯誤」（第 022 集）（[▶ 04:36](https://youtu.be/OGtPMCC8_HA?t=276)）。所以從 $\rho$ 到 $\vec{E}$，可以**迂迴前進**：先做比較容易的純量積分得 $V$，再取負梯度得 $\vec{E}$（[▶ 05:08](https://youtu.be/OGtPMCC8_HA?t=308)、[▶ 05:40](https://youtu.be/OGtPMCC8_HA?t=340)；第 024 集）。
- 表述一超級簡單，是高中程度的物理，不談（[▶ 05:40](https://youtu.be/OGtPMCC8_HA?t=340)）。

【課本補充】Griffiths Fig. 2.35（p. 88）就是這張 $\rho$、$\vec{E}$、$V$ 的三角關係圖，六條箭頭標上對應公式。

---

## 2. 為什麼需要表述六

[▶ 06:42](https://youtu.be/OGtPMCC8_HA?t=402)

靜電學理論基礎講到現在，只欠表述六還沒講（第 021 集只列出）。為什麼需要它？

- 引入中介（中轉站）$V$ 後，從 $\rho$ 到 $\vec{E}$ 可以迂迴前進。但偶爾表述五的積分式還會製造麻煩：**事先不知道 $\rho\left(\vec{r}\right)$ 長什麼樣子**。比較少見，但會有（[▶ 07:14](https://youtu.be/OGtPMCC8_HA?t=434)）。
- **什麼情況？導體上的靜電荷密度分佈**（[▶ 07:45](https://youtu.be/OGtPMCC8_HA?t=465)）：把電荷放在導體上，它們可以自由流動，流到最後達到靜電平衡。除非導體形狀非常規則，能用幾何形狀判斷最後的分佈，否則形狀稍微不規則，就不知道達到靜電平衡後 $\rho$ 長什麼樣子（[▶ 08:16](https://youtu.be/OGtPMCC8_HA?t=496)）。$\rho$ 不知道，積分算不出來，第一步就過不來。

**辦法**（[▶ 08:47](https://youtu.be/OGtPMCC8_HA?t=527)）：把**導體的表面當成邊界**——有興趣的空間區域的邊界包含那些導體表面，用這種方法暫時迴避 $\rho$ 事先不知道的問題。

**例子**（[▶ 12:27](https://youtu.be/OGtPMCC8_HA?t=747)–[▶ 15:37](https://youtu.be/OGtPMCC8_HA?t=937)）：

- 綠色圈圈裡的空間範圍內，有兩個形狀不規則的導體，上面有靜電荷，達到靜電平衡。電荷在表面上怎麼分佈，事先無法判斷，表述五的積分不會做（[▶ 13:00](https://youtu.be/OGtPMCC8_HA?t=780)）。
- **重新認定有興趣的空間範圍 $\Omega$**：原來的區域，把兩個導體所在的地方想像挖掉。這在幾何學上叫**三重連通區域**（[▶ 13:33](https://youtu.be/OGtPMCC8_HA?t=813)）。$\Omega$ 是做理論分析的人可以主觀認定的。
- 新 $\Omega$ 的邊界：外面那一圈，**加上兩個導體的表面**（[▶ 14:05](https://youtu.be/OGtPMCC8_HA?t=845)）。
- 除了導體上，其他地方沒有靜電荷，所以 $\Omega$ 內 $\rho = 0$，走 **Laplace 方程**這條路（[▶ 14:36](https://youtu.be/OGtPMCC8_HA?t=876)）。
- 導體表面上的 $\rho$ 不知道，但知道導體達到靜電平衡後**整個導體是等靜電位**（第 029 集性質四）：兩個導體上的 $V$ 各是常數（[▶ 15:07](https://youtu.be/OGtPMCC8_HA?t=907)、[▶ 15:37](https://youtu.be/OGtPMCC8_HA?t=937)）。

> 把原來「不知道 $\rho$ 長什麼樣子」的問題，弄成**邊界條件**。在前面的方法都失效時，表述六會發揮作用。

---

## 3. Poisson 方程與 Laplace 方程

[▶ 09:21](https://youtu.be/OGtPMCC8_HA?t=561)

靜電學理論基礎的表述六，也就是一般所說的**靜電學基本方程**。由 $\nabla\cdot\vec{E} = \rho/\epsilon_0$ 代入 $\vec{E} = -\nabla V$，負號拿過去（[▶ 09:51](https://youtu.be/OGtPMCC8_HA?t=591)）：

> **Poisson 方程**
> $$
> \nabla^2 V\left(\vec{r}\right) = -\frac{\rho\left(\vec{r}\right)}{\epsilon_0}
> $$
> **Laplace 方程**（特例：有興趣的空間範圍內每一點 $\rho = 0$，右邊退化為零函數）（[▶ 10:25](https://youtu.be/OGtPMCC8_HA?t=625)）
> $$
> \nabla^2 V\left(\vec{r}\right) = 0
> $$

- Laplace 就是 Laplace 變換的那個 Laplace，同一個人。
- 等號右邊恆等於 0 是等號右邊等於 $-\rho/\epsilon_0$ 的特例，所以 **Laplace 方程是 Poisson 方程的特例**（[▶ 10:55](https://youtu.be/OGtPMCC8_HA?t=655)）。下一節（第 035 集）證明 Poisson 方程的定解唯一存在，Laplace 方程的定解唯一也就跟著證明了（[▶ 11:26](https://youtu.be/OGtPMCC8_HA?t=686)）。
- 方程的適用區域 $\Omega$ 是可以**主觀認定**的（[▶ 11:57](https://youtu.be/OGtPMCC8_HA?t=717)）。

**要找的是定解**（[▶ 16:08](https://youtu.be/OGtPMCC8_HA?t=968)）：$\Omega$ 內有靜電荷就用 Poisson 方程，否則用 Laplace 方程，**再加上邊界條件**。一方面滿足靜電學基本方程、另一方面又滿足邊界條件的解，就是**定解**。

【課本補充】Griffiths §3.1.1（p. 113）Eq. (3.3)–(3.4) 也是從「$\rho$ 不知道，例如導體上的感應電荷」講起，說明為什麼要改解微分方程加邊界條件。

---

## 4. 三類邊界條件

[▶ 16:40](https://youtu.be/OGtPMCC8_HA?t=1000)

不只是靜電學，數學形式相同的問題，邊界條件可以分成三大類：

| 類別 | 名稱 | 給定的是 |
|---|---|---|
| 第一類 | **Dirichlet 型** | 未知待解函數（靜電學中是 $V$）在邊界 $\partial\Omega$ 上每一點的**數值**：$\psi\big|_{\partial\Omega} = f$（[▶ 17:10](https://youtu.be/OGtPMCC8_HA?t=1030)） |
| 第二類 | **Neumann 型** | 邊界上每一點的**法向導數** $\dfrac{\partial\psi}{\partial n}\Big|_{\partial\Omega} = g$（[▶ 17:42](https://youtu.be/OGtPMCC8_HA?t=1062)） |
| 第三類 | **混合型** | 邊界的某些部分給 Dirichlet 型，另一部分給 Neumann 型（[▶ 19:15](https://youtu.be/OGtPMCC8_HA?t=1155)） |

- $\dfrac{\partial}{\partial n} \equiv \vec{n}\cdot\nabla$：梯度沿法線方向的分量（[▶ 18:12](https://youtu.be/OGtPMCC8_HA?t=1092)、[▶ 19:51](https://youtu.be/OGtPMCC8_HA?t=1191)）。老師這裡把 $\vec{n}$ 取成**內法線**方向的單位向量：「你要改成外法線的話，只差一個負號而已，沒什麼了不起。」（格林公式裡則用外法線，見 §6。）
- 邊界條件要**事先給定**；Poisson 方程的右邊也是給定已知。**$V\left(\vec{r}\right)$ 是未知待解**（[▶ 18:44](https://youtu.be/OGtPMCC8_HA?t=1124)）。
- 邊界上的符號板書寫成 $\partial\Omega$（老師一度寫錯又改正）（[▶ 17:42](https://youtu.be/OGtPMCC8_HA?t=1062)）。

【口頭】$\vec{n}$ 的箭頭長度畫得不一致：「$\vec{n}$ 的大小是 1，照道理紅色箭頭和黃色箭頭應該畫得一樣長，你們不要挑我毛病。」（[▶ 20:51](https://youtu.be/OGtPMCC8_HA?t=1251)）

如何求解 Poisson 方程、Laplace 方程，交給物理數學的老師去講。講求解之前，先把這些方程的一些性質介紹給大家（[▶ 21:21](https://youtu.be/OGtPMCC8_HA?t=1281)）。

---

## 5. Laplace 方程的解：極值只出現在邊界上

[▶ 21:52](https://youtu.be/OGtPMCC8_HA?t=1312)

**改寫成純數學形式**：物理學中會遇到 Poisson 方程的場合絕對不只靜電學——其他問題的狀態方程也可能是 Poisson 方程。所以故意不寫 $V$、不寫 $-\rho/\epsilon_0$，免得大家以為只適用於靜電學（[▶ 22:23](https://youtu.be/OGtPMCC8_HA?t=1343)）：

$$
\nabla^2\psi\left(\vec{r}\right) = h\left(\vec{r}\right)\ \text{（Poisson）},\qquad \nabla^2\psi\left(\vec{r}\right) = 0\ \text{（Laplace）},\qquad \vec{r}\in\Omega
$$

- Poisson 方程是**非齊次線性**方程，它的解（特解）可線性疊加（[▶ 22:53](https://youtu.be/OGtPMCC8_HA?t=1373)）。
- Laplace 方程是**齊次線性**方程，特解一樣可線性疊加（[▶ 23:26](https://youtu.be/OGtPMCC8_HA?t=1406)；第 016 集講過）。證明很簡單：代回原方程，三兩下就證完。

> 以下**不是逐字稿內容**，是依線性推論的補充：Laplace 方程：$\nabla^2\psi_1 = \nabla^2\psi_2 = 0$ ⇒ $\nabla^2\left(a\psi_1 + b\psi_2\right) = 0$。Poisson 方程的「可線性疊加」指的是：若 $\nabla^2\psi_1 = h_1$、$\nabla^2\psi_2 = h_2$，則 $\nabla^2\left(\psi_1 + \psi_2\right) = h_1 + h_2$——源疊加，解也疊加。

> **Laplace 方程的解的重大特色**（只適用於 Laplace 方程，不適用於 Poisson 方程）（[▶ 23:58](https://youtu.be/OGtPMCC8_HA?t=1438)、[▶ 24:28](https://youtu.be/OGtPMCC8_HA?t=1468)）：
> Laplace 方程的解的**極大值和極小值，一定都出現在邊界 $\partial\Omega$ 上**。

### 5.1 一維情況

[▶ 24:28](https://youtu.be/OGtPMCC8_HA?t=1468)

先看特例：一維空間，Laplace 算符退化成對 $x$ 取兩次導數（偏微分變常微分）（[▶ 25:02](https://youtu.be/OGtPMCC8_HA?t=1502)）：

$$
\frac{d^2\psi}{dx^2} = 0,\qquad x\in\Omega = \left[a, b\right],\qquad \partial\Omega = \left\{a, b\right\}
$$

$\Omega$ 是一條線段，邊界是左右兩個端點（[▶ 25:32](https://youtu.be/OGtPMCC8_HA?t=1532)）。解是

$$
\psi\left(x\right) = cx + d
$$

$c$、$d$ 是待定常數（[▶ 25:32](https://youtu.be/OGtPMCC8_HA?t=1532)、[▶ 26:04](https://youtu.be/OGtPMCC8_HA?t=1564)）：

- $c > 0$：斜率正的直線；$c < 0$：斜率負的直線。不管哪一種，極大值、極小值通通出現在端點。
- $c = 0$：水平線 $\psi = d$，無所謂極大極小，或者說每一點都是——一樣在邊界上（[▶ 26:35](https://youtu.be/OGtPMCC8_HA?t=1595)）。

【課本補充】Griffiths §3.1.2（pp. 114–115）也從一維 $V = mx + b$ 看出兩個性質：(1) $V\left(x\right)$ 是 $V\left(x + a\right)$ 和 $V\left(x - a\right)$ 的平均；(2) 沒有局部極大極小，極值出現在端點。

### 5.2 三維：反證法

[▶ 27:08](https://youtu.be/OGtPMCC8_HA?t=1628)

三維沒辦法這麼簡單地畫圖看，用**反證法**證明。老師示範極大值，極小值請大家「舉一反二」（[▶ 27:38](https://youtu.be/OGtPMCC8_HA?t=1658)）。

**Step 1：假設**（[▶ 28:09](https://youtu.be/OGtPMCC8_HA?t=1689)）：Laplace 方程的解 $\psi$ 的極大值出現在 $\Omega$ **內部**某一點 $\vec{r}_0$。

【口頭】「你就不要再問我為什麼原點一定要放在外面，我沒有說原點一定要放在外面，放在裡面也可以，好不好，這個就不要再問了。」（第 020 集 §2.2）

**Step 2：取小球**（[▶ 28:41](https://youtu.be/OGtPMCC8_HA?t=1721)）：以 $\vec{r}_0$ 為中心、趨近於 $0^+$ 的實數 $\varepsilon$ 為半徑，做一個正圓球區域 $\Omega^\varepsilon$；表面是半徑 $\varepsilon$ 的球面 $S^\varepsilon$（[▶ 29:14](https://youtu.be/OGtPMCC8_HA?t=1754)）。

**Step 3：積分 + 散度定理**（[▶ 29:14](https://youtu.be/OGtPMCC8_HA?t=1754)、[▶ 29:48](https://youtu.be/OGtPMCC8_HA?t=1788)）：Laplace 方程兩邊在 $\Omega^\varepsilon$ 中做體積分，右邊還是 0。Laplace 算符是先取梯度再取散度，所以左邊是向量場 $\nabla\psi$ 的散度，用散度定理換成面積分：

$$
0 = \iiint_{\Omega^\varepsilon}\nabla^2\psi\,d^3 r = \iiint_{\Omega^\varepsilon}\nabla\cdot\left(\nabla\psi\right)d^3 r = \oiint_{S^\varepsilon}\nabla\psi\cdot d\vec{A}
$$

$d\vec{A}$ 是外法線方向（黃色箭頭）（[▶ 30:19](https://youtu.be/OGtPMCC8_HA?t=1819)–[▶ 31:19](https://youtu.be/OGtPMCC8_HA?t=1879)）。

**Step 4：矛盾**（[▶ 31:19](https://youtu.be/OGtPMCC8_HA?t=1879)）：

- 假設極大值在 $\vec{r}_0$，所以繞著它、無限靠近的那一圈 $S^\varepsilon$ 上，$\psi$ 都比極大值小。
- 梯度指向 $\psi$ 增加的方向，所以 $S^\varepsilon$ 上的 $\nabla\psi$ 都指向中心（紅色箭頭）（[▶ 31:50](https://youtu.be/OGtPMCC8_HA?t=1910)）。
- 和外法線的 $d\vec{A}$ 夾角都是 $180^\circ$，內積都是負值。積分就是求和，一大堆負值加起來得到一個**負實數**（[▶ 32:20](https://youtu.be/OGtPMCC8_HA?t=1940)）。
- 等號右邊是 0。負實數怎麼會等於 0？**矛盾**。

**Step 5：結論**（[▶ 32:51](https://youtu.be/OGtPMCC8_HA?t=1971)）：一開始的假設不對。$\vec{r}_0$ 可以是 $\Omega$ 中任何一點，所以排除了極大值出現在 $\Omega$ 內任何一點的可能性。極大值**只能出現在邊界上**（[▶ 33:22](https://youtu.be/OGtPMCC8_HA?t=2002)）。

**極小值**（[▶ 33:52](https://youtu.be/OGtPMCC8_HA?t=2032)）：一樣用反證法，把「大」改成「小」。紅色箭頭反方向，積分出現正值，正數不等於 0，矛盾（[▶ 34:24](https://youtu.be/OGtPMCC8_HA?t=2064)）。

> 以下**不是逐字稿內容**，是補充說明：「$S^\varepsilon$ 上 $\nabla\psi$ 都指向中心」要求 $\vec{r}_0$ 是**嚴格**極大（周圍都比它小）。若 $\psi$ 在一整片區域都等於最大值（例如常數解），積分會是 0 而不矛盾——這時最大值同時也出現在邊界上，結論仍成立。

【課本補充】Griffiths §3.1.4（pp. 116–118）用的是另一條路：先證**平均值性質**（$V\left(\vec{r}\right)$ 等於以 $\vec{r}$ 為球心任一球面上 $V$ 的平均），再推出「沒有局部極大極小」——若 $\vec{r}$ 是極大，就找得到一個球面，上面每一點都比它小，平均值不可能等於它。

### 5.3 一個不能用的「直觀證明」

[▶ 34:55](https://youtu.be/OGtPMCC8_HA?t=2095)

可能有人覺得反證法不直觀，你們可能會聽到一個「更直觀」的證明（[▶ 35:26](https://youtu.be/OGtPMCC8_HA?t=2126)）：

1. 看向量場 $\nabla\psi$：旋度當然是 0（證明過）；滿足 Laplace 方程，所以散度也是 0（[▶ 35:58](https://youtu.be/OGtPMCC8_HA?t=2158)）。
2. 不假思索地想到 Helmholtz 定理：旋度、散度都是 0，只能是**常向量場**（邊界值是 0 的話就是零向量場）。
3. 常向量場沿某方向（紅色箭頭），$\psi$ 就沿那個方向增加；等值面是和它垂直的白色線，所以極小值、極大值都在邊界（[▶ 36:30](https://youtu.be/OGtPMCC8_HA?t=2190)、[▶ 37:02](https://youtu.be/OGtPMCC8_HA?t=2222)）。

> **這個方法不能用。** $\Omega$ 是**有限**區域時，這個方法不對。「我在這邊特別錄影存證，這個方法不能用，只能用反證法。」（[▶ 37:02](https://youtu.be/OGtPMCC8_HA?t=2222)、[▶ 37:32](https://youtu.be/OGtPMCC8_HA?t=2252)）

**原因**：又是 Helmholtz 定理的前提問題（第 [015](015-helmholtz-theorem.md)、[024](024-electrostatics-examples-6-7-8-9.md) 集）。

- 要把握證明 Helmholtz 定理的**整個過程**，不能只看最後的式子——那是一般電磁學教科書引用的式子（[▶ 38:03](https://youtu.be/OGtPMCC8_HA?t=2283)）。要回頭看倒數第二個、倒數第三個、第四個式子。
- 只看最後的式子很容易犯錯（[▶ 38:33](https://youtu.be/OGtPMCC8_HA?t=2313)）。這個「證明」表面上很直觀，但用到 Helmholtz 定理；$\Omega$ 有限時不對。

> 以下**不是逐字稿內容**，是依 Helmholtz 定理的前提推論的反例：Helmholtz 定理的結論（旋度、散度都為 0 ⇒ 場為 0）需要場定義在**全空間**、且在無窮遠處夠快衰減到 0。在有限 $\Omega$ 裡，旋度、散度都為 0 的場很多，不必是常向量場。例如 $\psi = x^2 - y^2$ 滿足 $\nabla^2\psi = 2 - 2 = 0$，但 $\nabla\psi = \left(2x, -2y, 0\right)$ 不是常向量場。

### 5.4 習題：Poisson 方程的解呢

[▶ 41:04](https://youtu.be/OGtPMCC8_HA?t=2464)

Poisson 方程右邊不等於 0，解有沒有類似的特色？老師說「不是我們來看，我要做成一個習題給大家回去做」（[▶ 39:03](https://youtu.be/OGtPMCC8_HA?t=2343)）。

> **習題**（[▶ 41:04](https://youtu.be/OGtPMCC8_HA?t=2464)、[▶ 41:35](https://youtu.be/OGtPMCC8_HA?t=2495)）：已知 $\psi\left(\vec{r}\right)$ 在 $\Omega$ 中滿足 Poisson 方程 $\nabla^2\psi = h$，而且在 $\Omega$ 中每一點 $h\left(\vec{r}\right) > 0$。$\psi$ 的極大值、極小值是否必定出現在邊界 $\partial\Omega$ 上？
> 懂得剛才 Laplace 方程的特色和證明過程的話，這個應該沒有問題（[▶ 42:05](https://youtu.be/OGtPMCC8_HA?t=2525)）。

> 以下**不是逐字稿內容**，是依 §5.2 的論證推論的答案：
> - **極大值必定在邊界上。** 假設內部 $\vec{r}_0$ 是極大，$S^\varepsilon$ 上 $\nabla\psi\cdot d\vec{A} < 0$，面積分為負；但它等於 $\iiint_{\Omega^\varepsilon}h\,d^3 r > 0$。矛盾。
> - **極小值不一定在邊界上。** 極小時面積分為正，和 $\iiint h > 0$ 不矛盾。反例：$\psi = \frac{1}{6}\left|\vec{r}\right|^2$，$\nabla^2\psi = 1 > 0$，在以原點為中心的球內，極小值出現在球心（內部）。
> - 靜電學意義：$h = -\rho/\epsilon_0 > 0$ 即 $\rho < 0$；負電荷所在處，$V$ 可以有內部極小，但不能有內部極大。

---

## 6. 格林第一、第二公式

[▶ 43:26](https://youtu.be/OGtPMCC8_HA?t=2606)

接下來要講另一個重要性質：Poisson 方程（包含 Laplace 方程）的**定解是唯一的**（[▶ 43:26](https://youtu.be/OGtPMCC8_HA?t=2606)、[▶ 43:59](https://youtu.be/OGtPMCC8_HA?t=2639)）。為了講起來方便，先講預備知識：**格林公式**。

> **前提**（[▶ 46:54](https://youtu.be/OGtPMCC8_HA?t=2814)）：$u\left(\vec{r}\right)$、$v\left(\vec{r}\right)$ 是兩個純量場，在區域 $\Omega$ 中均至少**二次可偏導**（行為還不錯）。$\dfrac{\partial}{\partial n} \equiv \vec{n}\cdot\nabla$，$\vec{n}$ 是 $\partial\Omega$ 的**外法線**單位向量。
>
> **格林第一公式**
> $$
> \iiint_\Omega\left(u\nabla^2 v + \nabla u\cdot\nabla v\right)d^3 r = \oiint_{\partial\Omega}u\frac{\partial v}{\partial n}dA
> $$
> **格林第二公式**
> $$
> \iiint_\Omega\left(u\nabla^2 v - v\nabla^2 u\right)d^3 r = \oiint_{\partial\Omega}\left(u\frac{\partial v}{\partial n} - v\frac{\partial u}{\partial n}\right)dA
> $$

老師一時搞混 $\vec{n}$ 是外法線還是內法線，說「在證明過程中就會知道」（[▶ 48:39](https://youtu.be/OGtPMCC8_HA?t=2919)）——證明後確定是**外法線**。

### 證明第一公式

[▶ 50:15](https://youtu.be/OGtPMCC8_HA?t=3015)

考慮向量場 $u\nabla v$（$v$ 取梯度得向量場，再乘純量場 $u$，還是向量場）的散度在 $\Omega$ 中的體積分（[▶ 50:47](https://youtu.be/OGtPMCC8_HA?t=3047)）：

- **一方面**，直接把 $\nabla\cdot$ 往右作用（第 010 集恆等式 5）：$\nabla\cdot\left(u\nabla v\right) = \nabla u\cdot\nabla v + u\nabla^2 v$，體積分得第一公式的左邊。
- **另一方面**，用散度定理化為面積分：$\oiint_{\partial\Omega}u\nabla v\cdot\vec{n}\,dA = \oiint_{\partial\Omega}u\dfrac{\partial v}{\partial n}dA$，其中 $\vec{n}$ 是外法線單位向量（[▶ 51:18](https://youtu.be/OGtPMCC8_HA?t=3078)）。

「夠簡單了吧。」（[▶ 52:08](https://youtu.be/OGtPMCC8_HA?t=3128)）

### 從第一公式得第二公式

[▶ 52:39](https://youtu.be/OGtPMCC8_HA?t=3159)

- 第一公式裡，$u$、$v$ 除了行為夠良好之外沒有別的要求，**誰叫 $u$、誰叫 $v$ 是主觀認定的**（[▶ 53:11](https://youtu.be/OGtPMCC8_HA?t=3191)）。
- 把 $u$、$v$ 換一個位置，得到另一個也是第一公式的式子：$\iiint\left(v\nabla^2 u + \nabla v\cdot\nabla u\right) = \oiint v\dfrac{\partial u}{\partial n}dA$（[▶ 53:41](https://youtu.be/OGtPMCC8_HA?t=3221)）。
- 兩式相減：兩個向量場的內積順序可以顛倒，$\nabla u\cdot\nabla v$ 消掉，就得到第二公式（[▶ 54:11](https://youtu.be/OGtPMCC8_HA?t=3251)）。

【口頭】「哇，真的是有點白痴等式，對不對。」（[▶ 54:11](https://youtu.be/OGtPMCC8_HA?t=3251)）

下節課開始探討 Poisson 方程（包含 Laplace 方程）的定解是唯一的，有時需要用到這兩個格林公式（[▶ 54:42](https://youtu.be/OGtPMCC8_HA?t=3282)）。

【課本補充】Griffiths Problem 1.61(c)(d)（p. 57）就是這兩個公式（課本稱 (c) 為 Green's identity、(d) 為 Green's second identity），提示同樣是在散度定理中令 $\vec{v} = T\nabla U$。

---

## 7. 一頁速查表

### 靜電學鐵三角

$\rho \xrightarrow{\text{表述二}} \vec{E}$，$\vec{E} \xrightarrow{\epsilon_0\nabla\cdot} \rho$；$V \xrightarrow{-\nabla} \vec{E}$，$\vec{E} \xrightarrow{-\int\cdot\,d\vec{r} + C} V$；$\rho \xrightarrow{\text{表述五}} V$，$V \xrightarrow{-\epsilon_0\nabla^2} \rho$。

### 表述六與邊界條件

| 項目 | 內容 |
|---|---|
| Poisson 方程 | $\nabla^2 V = -\rho/\epsilon_0$（數學形式 $\nabla^2\psi = h$，非齊次線性） |
| Laplace 方程 | $\nabla^2 V = 0$（齊次線性，Poisson 的特例） |
| 為什麼需要 | 導體上的 $\rho$ 事先不知道 → 挖掉導體，表面當邊界（$V$ = 常數） |
| Dirichlet | 給 $\psi\big|_{\partial\Omega} = f$ |
| Neumann | 給 $\partial\psi/\partial n\big|_{\partial\Omega} = g$ |
| 混合型 | 部分邊界 Dirichlet、部分 Neumann |

### 解的性質

| 性質 | 關鍵一步 |
|---|---|
| Laplace 方程的解：極大、極小只在邊界 | 反證：內部極大 → 小球面上 $\nabla\psi$ 指向球心 → $\oiint\nabla\psi\cdot d\vec{A} < 0$，但 $= \iiint\nabla^2\psi = 0$ |
| 「$\nabla\psi$ 旋度、散度都 0 ⇒ 常向量場」的證明 | **不能用**：有限 $\Omega$ 不滿足 Helmholtz 定理的前提 |
| $h > 0$ 的 Poisson 方程（習題） | 極大值必在邊界；極小值不一定（推論） |

### 格林公式（$\vec{n}$ 外法線）

| 公式 | 關鍵一步 |
|---|---|
| 第一：$\iiint\left(u\nabla^2 v + \nabla u\cdot\nabla v\right) = \oiint u\,\partial_n v\,dA$ | 對 $\nabla\cdot\left(u\nabla v\right)$ 用乘積法則與散度定理 |
| 第二：$\iiint\left(u\nabla^2 v - v\nabla^2 u\right) = \oiint\left(u\,\partial_n v - v\,\partial_n u\right)dA$ | 第一公式 $u\leftrightarrow v$ 後相減 |

---

## 8. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 格林公式；邊界條件 | 第 035 集（12-2 Poisson 含 Laplace 方程的定解唯一性定理） |
| 表述六、Laplace 方程的求解 | 第三章：鏡像法、分離變數法 |
| 空腔導體外部場（第 030 集） | 第 035 集用唯一性定理證明 |

---

## 附：本集一句話總結

> **導體上的 $\rho$ 事先不知道，所以把導體表面當邊界、改解 Poisson／Laplace 方程加邊界條件（表述六）；Laplace 方程的解極值只能在邊界（用反證法，不能用在有限區域失效的 Helmholtz 定理），格林兩個公式則是證明定解唯一的工具。**

---

## ⚠️ 待確認清單

1. [▶ 21:52](https://youtu.be/OGtPMCC8_HA?t=1312) 起改寫成純數學形式時，板書的函數符號逐字稿沒有完整唸出：待解函數聽起來是 $\psi$（「PuC」「普斯里」），Poisson 方程右邊的符號沒唸；[▶ 20:21](https://youtu.be/OGtPMCC8_HA?t=1221) 混合型例子的兩個邊界值，一個聽得出是 $f$，另一個逐字稿作「T of R」。本筆記依第 035 集統一寫成 $\psi$、$h$、$f$、$g$。

---

*筆記依據中興大學物理系「電磁學（一）」12-1 錄影逐字稿（whisper large-v3-turbo，55:22）與課本 Griffiths Introduction to Electrodynamics 4th Ed. Fig. 2.35、§3.1、Problem 1.61 整理。*
