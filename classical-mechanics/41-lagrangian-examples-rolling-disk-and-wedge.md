---
course: 理論力學（一）（中興大學物理系，林立）
episode: 41
lecture: 14-1（拉氏力學例題八九）
date: —
video: https://youtu.be/rPdIAM4oTE4
notes: 課本 `Thornton & Marion` Ch. 7 §7.5 Example 7.9 (pp. 250–252)
---

# 第 41 集 · 14-1：拉氏力學例題八九（斜面與可動楔形物上的純滾動） [▶ 影片](https://youtu.be/rPdIAM4oTE4)

← 上一集：[40](40-lagrangian-examples-rotating-support-and-parabolic-wire.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[42](42-hamiltonian-mechanics.md) →

> **課程**：理論力學（一）（Classical Mechanics I），國立中興大學物理系 — 第 41 集
> **講者**：林立教授
> **來源**：YouTube 錄影逐字稿（55:22，whisper large-v3-turbo）＋ 黑板影格核對 ＋ 課本 `Thornton & Marion`（5th ed.）§7.5 Example 7.9, pp. 250–252
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課堂討論】` 講者提問、學生回答或指正
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「載珠弦」聽成「載豬弦」、「貫性系／慣性系」聽成「貫心系／萬幸系／冠形性／斷性系／外性系」、「質心」聽成「直心／提心／直行」、「內動能」聽成「重能」、「轉動慣量」聽成「轉動貫量」、「靜摩擦力」聽成「近摩擦力／禁鎖藏力／鏡摩擦力」、「不做功／做負功」聽成「不做工／做復工／做副工」、「力矩」聽成「理據」、「力臂」聽成「力B」、「$\tilde L$（L tilde）」聽成「L 追頭／L 推特／L 推頭」、「$\beta$」聽成「編長／data」、「不定乘子」聽成「不定層子／不定成子」、「$\frac{d\vec{L}}{dt} = \vec{\tau}_{\text{外}}$」聽成「DLT等於TauY」、「楔形物」聽成「謝行物／線形物／洩行物／現行部／卸行物／謝星部」、「動量守恆」聽成「動量受騰／動量受盡」、「圓盤／圓柱／圓環／圓球」聽成「人函／原安／原住／原牌／圓潭」、「拉氏量」聽成「拉勢量／拉射量」、「EL 方程」聽成「Soiler-Lagrange／Hoyle-Lagrange／OELEGraph／Oriolaburant」等。32:30–36:20、39:25–41:15、48:00–52:15 為擦寫黑板空檔，字幕出現雜訊，略過。以下正文依黑板影格還原，不再逐處標註。

> 這一集是拉氏力學的壓軸兩道剛體純滾動例題：**固定斜面上的純滾動圓盤（例題八）**與**光滑地面上可動楔形物上的純滾動圓盤（例題九）**。藉由例題八，我們對先前的說法做出重要修正：非保守力必須分成**做功（耗散）**與**不做功（如純滾動靜摩擦力）**兩類，處理方式完全不同；而例題九則再次檢驗在非慣性系（滑動的楔形物）裡，如何正確把速度轉換回**地面慣性系**寫出動能。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 更正第 40 集例題七的板書](#1-更正第-40-集例題七的板書)
- [2. 例題八：固定斜面上的純滾動圓盤](#2-例題八固定斜面上的純滾動圓盤)
  - [2.1 一般轉動慣量、拉氏量與方法二列式](#21-一般轉動慣量拉氏量與方法二列式)
  - [2.2 求解靜摩擦力與加速度](#22-求解靜摩擦力與加速度)
  - [2.3 哪裡用到了「質量均勻分布」](#23-哪裡用到了質量均勻分布)
- [3. 重要修正：兩類非保守力的不同處理方式](#3-重要修正兩類非保守力的不同處理方式)
- [4. 例題九：可動楔形物上的純滾動圓盤](#4-例題九可動楔形物上的純滾動圓盤)
  - [4.1 慣性系速度轉換與動能項](#41-慣性系速度轉換與動能項)
  - [4.2 方法二列式與求解加速度](#42-方法二列式與求解加速度)
- [5. 一頁速查表](#5-一頁速查表)
- [6. 與後續集數的連結](#6-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本（Thornton & Marion 5th ed.） |
|---|---|---|
| 更正第 40 集例題七（旋轉拋物線載珠弦）板書 | [▶ 00:00](https://youtu.be/rPdIAM4oTE4?t=0) | §7.4 Example 7.7, Eq. (7.49) (p. 246) |
| 例題八：固定斜面上的純滾動（方法二求靜摩擦力與加速度） | [▶ 01:03](https://youtu.be/rPdIAM4oTE4?t=63) | §7.5 Example 7.9, Eqs. (7.67)–(7.79) (pp. 250–252) |
| 重要修正：做功 vs. 不做功非保守力的處理差異 | [▶ 22:20](https://youtu.be/rPdIAM4oTE4?t=1340) | 【口頭】 |
| 例題九：光滑地面上可動楔形物上的純滾動（慣性系轉換） | [▶ 32:12](https://youtu.be/rPdIAM4oTE4?t=1932) | 【口頭】 |

> 符號對照：例題八中，課堂將斜面位移記為 $x$、總質量記為 $M$、並把轉動慣量推廣為 $I = \beta MR^2$（$0 < \beta \le 1$）；課本 Example 7.9（pp. 250–252）則將斜面位移記為 $y$、專取均勻圓盤 $I = \dfrac{1}{2}MR^2$（即 $\beta = \dfrac{1}{2}$）。

---

## 1. 更正第 40 集例題七的板書

[▶ 00:00](https://youtu.be/rPdIAM4oTE4?t=0)

老師更正[第 40 集](40-lagrangian-examples-rotating-support-and-parabolic-wire.md#23-運動方程)最後整理「轉動的拋物線載珠弦」運動方程時的板書筆誤：已搬到左邊併入 $\left(1 + 4c^2s^2\right)\ddot s$ 的那一項不該再留在右邊，正確的運動方程為：

$$
\left(1 + 4c^2s^2\right)\ddot s = s\left(\omega^2 - 2gc\right) - 4c^2s\dot s^2
$$

（第 40 集筆記已先更正為此正確式。）

---

## 2. 例題八：固定斜面上的純滾動圓盤

### 2.1 一般轉動慣量、拉氏量與方法二列式

[▶ 01:03](https://youtu.be/rPdIAM4oTE4?t=63)

**題目**：一個質量均勻分布的圓盤（或圓柱、圓球、圓殼、圓環），總質量 $M$、半徑 $R$，沿著固定在地面、傾角為 $\alpha$ 的斜面向下做**純滾動（rolling without slipping）**。求其加速度與靜摩擦力。

- **慣性系與坐標**：取地面慣性系；沿斜面向下取質心位置坐標 $x$，剛體順時針滾轉的角度為 $\theta$。
- **純滾動限制條件**（對所有時刻 $t$ 成立，屬**一組**限制條件，故配一組不定乘子 $\lambda\left(t\right)$）：
  $$
  g\left(x, \theta\right) = x - R\theta = 0, \qquad \forall\,t
  $$
- **動能與位能** [▶ 03:37](https://youtu.be/rPdIAM4oTE4?t=217)：剛體總動能 $=$ 質心平動動能 $+$ 相對於質心的轉動內動能（見[第 15 集](15-systems-of-particles-internal-ke-and-angular-momentum.md)）：
  $$
  KE = KE_{\text{cm}} + KE_{\text{內}} = \frac{1}{2}M\dot x^2 + \frac{1}{2}I\dot\theta^2 = \frac{1}{2}M\dot x^2 + \frac{1}{2}\beta MR^2\dot\theta^2
  $$
  其中 $I \equiv \beta MR^2$，無量綱因子 $\beta \in \left(0, 1\right]$ 隨形狀而定（均勻圓盤／圓柱 $\beta = \dfrac{1}{2}$、圓環 $\beta = 1$、實心均勻球 $\beta = \dfrac{2}{5}$）。
  取 $x = 0$ 處為重力位能零點：
  $$
  U = -Mgx\sin\alpha
  $$
- **輔助拉氏量（方法二）**：
  $$
  \tilde L \equiv L + \lambda\left(t\right)g\left(x, \theta\right) = \frac{1}{2}M\left(\dot x^2 + \beta R^2\dot\theta^2\right) + Mgx\sin\alpha + \lambda\left(t\right)\left(x - R\theta\right)
  $$
- **三條聯立方程式**（解 $x\left(t\right), \theta\left(t\right), \lambda\left(t\right)$）[▶ 07:19](https://youtu.be/rPdIAM4oTE4?t=439)：
  $$
  \begin{cases}
  M\ddot x - Mg\sin\alpha - \lambda = 0 & \left(1\right) \\
  \beta MR^2\ddot\theta + \lambda R = 0 & \left(2\right) \\
  x = R\theta & \left(3\right)
  \end{cases}
  $$

---

### 2.2 求解靜摩擦力與加速度

[▶ 07:49](https://youtu.be/rPdIAM4oTE4?t=469)

由第 (3) 式對時間微分兩次得 $\ddot x = R\ddot\theta$。
1. 代入第 (2) 式：
   $$
   \lambda = -\beta MR\ddot\theta = -\beta M\ddot x
   $$
2. 由第 (1) 式：$M\ddot x = \lambda + Mg\sin\alpha$，代回上式：
   $$
   \lambda = -\beta\left(\lambda + Mg\sin\alpha\right) \quad\Longrightarrow\quad \left(1 + \beta\right)\lambda = -\beta Mg\sin\alpha
   $$
   解出靜摩擦力 $\lambda$、角加速度 $\ddot\theta$ 與質心加速度 $\ddot x$ [▶ 18:12](https://youtu.be/rPdIAM4oTE4?t=1092)：

$$
\boxed{\lambda = -\frac{\beta}{1 + \beta}\,Mg\sin\alpha, \qquad \ddot\theta = \frac{g\sin\alpha}{\left(1 + \beta\right)R}, \qquad \ddot x = \frac{g\sin\alpha}{1 + \beta} < g\sin\alpha}
$$

**辨認 $\lambda$ 的物理意義** [▶ 09:20](https://youtu.be/rPdIAM4oTE4?t=560)：
- 看第 (2) 式：$\beta MR^2\ddot\theta = I\ddot\theta = -\lambda R$，正是質心系的轉動方程 $\dfrac{d\vec{L}_{\text{cm}}}{dt} = \vec{\tau}_{\text{外}}$！重力與斜面正向力皆通過質心、力矩為零，唯一能對質心提供力矩（力臂為 $R$）的力正是**靜摩擦力**！
- 看第 (1) 式：$M\ddot x = Mg\sin\alpha + \lambda$，正是沿斜面的質心平動方程，其中 $\lambda < 0$ 表示靜摩擦力沿**斜面向上**（與 $+x$ 相反）。
- **物理意義**：要達成純滾動，斜面不但必須有靜摩擦，靜摩擦力的大小還必須**剛好配合到** $\dfrac{\beta}{1+\beta}Mg\sin\alpha$（若最大靜摩擦力不足，就會發生滑動兼滾動，$x = R\theta$ 不再成立）。
- **能量仍守恆** [▶ 11:52](https://youtu.be/rPdIAM4oTE4?t=712)：純滾動時每一瞬間接觸點與斜面之間沒有相對位移，因此**靜摩擦力不做功**，機械能依然守恆！

> **【課本補充】**（`Thornton & Marion` §7.5 Example 7.9, Eqs. (7.75)–(7.79), pp. 251–252）：
> 代入均勻圓盤 $\beta = \dfrac{1}{2}$，立刻得到課本的結果：$\ddot y = \dfrac{2}{3}g\sin\alpha$（Eq. (7.75)）、$\lambda = -\dfrac{1}{3}Mg\sin\alpha$（Eq. (7.76)）、$\ddot\theta = \dfrac{2g\sin\alpha}{3R}$（Eq. (7.77)），以及廣義限制力 $Q_y = \lambda = -\dfrac{1}{3}Mg\sin\alpha$（沿斜面向上的靜摩擦力）與 $Q_\theta = -\lambda R = +\dfrac{1}{3}MgR\sin\alpha$（驅動滾轉的力矩）。課本 Eq. (7.78)–(7.79) 也示範方法一：直接代入 $\dot\theta = \dot y/R$ 得 $L = \dfrac{3}{4}M\dot y^2 + Mg\left(y - l\right)\sin\alpha$，一步得到同樣的 $\ddot y = \dfrac{2}{3}g\sin\alpha$，但看不到靜摩擦力。

---

### 2.3 哪裡用到了「質量均勻分布」

[▶ 20:10](https://youtu.be/rPdIAM4oTE4?t=1210) 【課堂討論】

- **老師問**：題目開頭說「質量均勻分布」，推導過程哪裡真的用到了這個條件？提示：**不是為了寫 $I = \beta MR^2$**（就算質量不均勻，轉動慣量仍然可以寫成某個 $\beta MR^2$）。
- **同學答**：質心的位置！
- **老師肯定並補充**：完全正確！必須靠質量均勻分布，**質心才會剛好落在圓心（幾何中心）**；再加上地表附近均勻重力場使**重心與質心重合**，才保證重力位能單純等於 $-Mgx\sin\alpha$（不隨轉角 $\theta$ 上下起伏），而且重力通過質心不產生力矩、靜摩擦力的力臂固定為 $R$。

---

## 3. 重要修正：兩類非保守力的不同處理方式

[▶ 22:20](https://youtu.be/rPdIAM4oTE4?t=1340) 【口頭】

老師藉例題八正式修正[第 35 集](35-analytical-vs-newtonian-mechanics.md)對「非保守力」的說法：非保守力不能一概而論，必須分成**兩類**：

| 非保守力類別 | 例子 | 拉氏力學中的處理方式 | 能量是否守恆 |
|---|---|---|---|
| **會做功的非保守力**（多半做負功，即耗散力） | 動摩擦力、空氣阻力、阻尼力 | 先只管保守力寫出 EL 方程，再以**人為「動手術」**方式加到力的那一側 | 不守恆（能量耗散） |
| **不做功的非保守力** | 純滾動的靜摩擦力 | **不必動手術！** 用方法二時會自動出現在**不定乘子 $\lambda$** 中；用方法一時則完全不出現 | 守恆（不做功） |

**為什麼做功的非保守力一定要用「動手術」加進去，而不做功的不會？** [▶ 29:06](https://youtu.be/rPdIAM4oTE4?t=1746)

看一維單質點 $L = \dfrac{1}{2}m\dot x^2 - U\left(x\right)$（`【課堂討論】`[▶ 31:40](https://youtu.be/rPdIAM4oTE4?t=1900)：老師板書一時把減號寫成加號，被同學當場指正），在 EL 方程右邊加入做功的非保守力 $F$：

$$
m\ddot x = -\frac{\partial U}{\partial x} + F
$$

兩邊同乘 $\dot x$ 並整理成全微分：

$$
\frac{d}{dt}\left(\frac{1}{2}m\dot x^2 + U\left(x\right)\right) = F\cdot\dot x
$$

若 $F$ 是耗散力（如阻尼力，方向與 $\dot x$ 相反），則 $F\cdot\dot x < 0$，總機械能隨時間流失；反過來說，如果一個非保守力根本不做功（$F\cdot\dot x = 0$），它就不會出現在這樣的耗散項裡。

> **【口頭】深層物理意義（銜接量子力學）** [▶ 25:54](https://youtu.be/rPdIAM4oTE4?t=1554)：
> 不做功的靜摩擦力在牛頓力學的 $F = ma$ 裡絕不能漏掉，在拉氏力學的方法一裡卻能從頭到尾消失無蹤，這再次凸顯兩套力學的核心差異：
> - **牛頓力學的核心觀念**：慣性質量、力、加速度；
> - **分析力學（拉氏與哈密頓）的核心觀念**：**能量**（動能與位能），「力」已退居次要地位。這件事對現代物理有重大影響——要把古典系統**量子化（quantization）**成量子力學系統時，靠的正是以能量為核心的分析力學（特別是下集的哈密頓力學）！

---

## 4. 例題九：可動楔形物上的純滾動圓盤

### 4.1 慣性系速度轉換與動能項

[▶ 32:12](https://youtu.be/rPdIAM4oTE4?t=1932)

**題目**：把例題八的固定斜面改成一個質量為 $M$、傾角為 $\alpha$ 的**三角形楔形物**，放置在**光滑水平地面**上（可自由水平滑動）。質量為 $m$、半徑為 $R$、轉動慣量 $I = \beta mR^2$ 的均勻圓盤（或圓柱等）沿楔形物的斜面做**純滾動**滾下。用方法二列式並求解。

**坐標選取** [▶ 41:16](https://youtu.be/rPdIAM4oTE4?t=2476)：
- $x$：楔形物相對於地面**向左**的水平位移（因系統水平方向不受外力、由靜止出發，水平總動量守恆為 $0$，圓盤向右下滾時楔形物自然**向左**退！）；
- $s$：圓盤質心**沿著楔形物斜面向下**的相對位移；
- $\theta$：圓盤的滾轉角度。
- 純滾動條件（對所有 $t$ 成立）：$s = R\theta$。

**最關鍵一步：將圓盤質心速度轉換到地面慣性系！** [▶ 44:31](https://youtu.be/rPdIAM4oTE4?t=2671)
楔形物在水平方向加速滑動，**不是慣性系**！我們先寫圓盤質心相對於楔形物的速度分量，再轉換到地面慣性系：
- 相對於楔形物：水平向右 $\dot s\cos\alpha$，鉛直向下 $\dot s\sin\alpha$；
- 楔形物相對於地面：水平向左 $\dot x$（即向右為 $-\dot x$），鉛直方向速度為 $0$；
- 因此，圓盤質心**相對於地面慣性系**的速度分量為：
  $$
  v_x = \dot s\cos\alpha - \dot x, \qquad v_y = -\dot s\sin\alpha
  $$
  （老師特別強調減號：因為 $s$ 往右下為正、$x$ 往左為正，水平方向相反！）

於是整個系統（圓盤質心平動 $+$ 圓盤轉動內動能 $+$ 楔形物平動）的總動能與位能為：

$$
\begin{aligned}
KE &= KE_{\text{cm, 盤}} + KE_{\text{內, 盤}} + KE_{\text{楔}} \\
   &= \frac{1}{2}m\left[\left(\dot s\cos\alpha - \dot x\right)^2 + \dot s^2\sin^2\alpha\right] + \frac{1}{2}\beta mR^2\dot\theta^2 + \frac{1}{2}M\dot x^2 \\
   &= \frac{1}{2}m\left(\dot s^2 + \dot x^2 - 2\dot s\dot x\cos\alpha\right) + \frac{1}{2}\beta mR^2\dot\theta^2 + \frac{1}{2}M\dot x^2
\end{aligned}
$$

$$
U = -mgs\sin\alpha
$$

（楔形物只在水平面滑動，高度不變，故無重力位能變化。）

---

### 4.2 方法二列式與求解加速度

[▶ 52:19](https://youtu.be/rPdIAM4oTE4?t=3139)

將輔助拉氏量寫為 $\tilde L = L + \lambda\left(t\right)\left(R\theta - s\right)$（註：黑板前段在 [▶ 45:50](https://youtu.be/rPdIAM4oTE4?t=2750) 曾寫 $g = s - R\theta$，後段在 [▶ 53:20](https://youtu.be/rPdIAM4oTE4?t=3200) 列方程時取相反符號的 $\lambda$——相當於 $g = R\theta - s$——使 $\lambda > 0$ 直接對應靜摩擦力大小，不影響加速度結果）。

對 $x, s, \theta$ 三個坐標分別寫出 EL 方程，加上限制條件，得四條方程：

$$
\begin{cases}
\left(m + M\right)\ddot x = m\ddot s\cos\alpha & \text{(i)（水平方向動量守恆！）} \\
m\ddot s - m\ddot x\cos\alpha = mg\sin\alpha - \lambda & \text{(ii)} \\
\beta mR^2\ddot\theta = \lambda R & \text{(iii)} \\
s = R\theta & \text{(iv)}
\end{cases}
$$

（【口頭】第 (iii) 式同樣是圓盤質心系的 $\dfrac{d\vec{L}_{\text{cm}}}{dt} = \vec{\tau}_{\text{外}}$：老師提醒，雖然圓盤質心正在加速、不是慣性系，但先前已證明 $\dfrac{d\vec{L}_{\text{cm}}}{dt} = \vec{\tau}_{\text{外}}$ 在質心系**永遠成立**，見[第 15 集](15-systems-of-particles-internal-ke-and-angular-momentum.md)！）

**求解步驟** [▶ 53:53](https://youtu.be/rPdIAM4oTE4?t=3233)：
1. 由 (iv) 得 $\ddot\theta = \ddot s/R$，代入 (iii) 得 $\lambda = \beta m\ddot s$，再代入 (ii)：
   $$
   m\left(1 + \beta\right)\ddot s = m\ddot x\cos\alpha + mg\sin\alpha
   $$
2. 由 (i) 解出 $\ddot x = \dfrac{m}{m + M}\ddot s\cos\alpha$ 代入上式，整理即得圓盤沿斜面的相對加速度 $\ddot s$：

$$
\boxed{\ddot s = \frac{g\sin\alpha}{1 + \beta - \dfrac{m}{m + M}\cos^2\alpha}}
$$

再將 $\ddot s$ 代回 (i) 與 (iii) 即可立即得到楔形物加速度 $\ddot x$ 與靜摩擦力 $\lambda$。

> 以下**不是逐字稿內容**，是依上式代回與取極限檢驗推論的：
> - 楔形物加速度與靜摩擦力大小：
>   $$\ddot x = \frac{m\cos\alpha}{m + M}\,\ddot s, \qquad \lambda = \beta m\ddot s$$
> - **極限檢驗**：令楔形物質量 $M \to +\infty$（固定不動的斜面），則 $\dfrac{m}{m + M}\cos^2\alpha \to 0$，$\ddot x \to 0$，且 $\ddot s \to \dfrac{g\sin\alpha}{1 + \beta}$，完美退回例題八！而且因為分母減去正項 $\dfrac{m}{m + M}\cos^2\alpha$，可動楔形物上的相對加速度 $\ddot s$ 嚴格大於固定斜面上的加速度。

---

## 5. 一頁速查表

| 例題 / 觀念 | 核心公式 / 結論 | 關鍵要點 |
|---|---|---|
| **例題八：固定斜面純滾動** | $\ddot x = \dfrac{g\sin\alpha}{1 + \beta}$，$\lambda = -\dfrac{\beta}{1 + \beta}Mg\sin\alpha$ | $I = \beta MR^2$（圓盤 $\frac{1}{2}$、圓環 $1$、實心球 $\frac{2}{5}$）；$\lambda$ 即沿斜面向上且不做功的靜摩擦力 |
| 質量均勻分布的作用 | 使質心與幾何中心（及重心）重合 | 不只是為了寫出 $I = \beta MR^2$ |
| **做功的非保守力**（耗散） | $m\ddot x = -\dfrac{\partial U}{\partial x} + F \Rightarrow \dfrac{dE}{dt} = F\cdot\dot x$ | 必須在 EL 方程出來後以**人為動手術**加入 |
| **不做功的非保守力**（靜摩擦） | 方法二出現在 $\lambda$ 中；方法一不出現 | 機械能守恆；凸顯分析力學以**能量**為核心 |
| **例題九：可動楔形物純滾動** | $KE_{\text{cm, 盤}} = \frac{1}{2}m\left[\left(\dot s\cos\alpha - \dot x\right)^2 + \dot s^2\sin^2\alpha\right]$ | 楔形物是非慣性系，必須轉換回**地面慣性系**寫動能 |
| 例題九加速度 | $\ddot s = \dfrac{g\sin\alpha}{1 + \beta - \dfrac{m}{m + M}\cos^2\alpha}$ | $x$ 方程直接體現水平動量守恆 $\left(m+M\right)\ddot x = m\ddot s\cos\alpha$；$M \to \infty$ 退回例題八 |

---

## 6. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 分析力學以「能量」為核心，為量子化鋪路 | 第 42 集（14-2）正式進入分析力學第二套理論——**哈密頓力學**（定義廣義動量、哈密頓量 $H$ 與正則運動方程） |
| 剛體轉動慣量 $I = \beta MR^2$ 與 $\dfrac{d\vec{L}_{\text{cm}}}{dt} = \vec{\tau}_{\text{外}}$ | 理論力學（二）第十一章剛體動力學將系統推導一般轉動慣量張量與剛體運動方程 |

---

## 附：本集一句話總結

> **純滾動靜摩擦力不做功，在方法二自動現身於不定乘子 $\lambda$、在方法一完全隱形（與須動手術加入的耗散力截然不同）；處理可動楔形物時，關鍵是把相對速度正確轉回地面慣性系寫動能，即可順利解出加速度與水平動量守恆。**

---

*筆記依據林立教授「理論力學（一）」14-1 錄影逐字稿（whisper large-v3-turbo，55:22）、黑板影格核對與課本 `Thornton & Marion`（5th ed.）§7.5 Example 7.9 整理。*
