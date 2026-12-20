---
course: 電磁學（二）（中興大學物理系）
episode: 99
lecture: 電磁學（二）15-3（前半）進入時變場的情況
date: 2021-06-24（YouTube 上傳日）
video: https://youtu.be/Tnas4JiUyYg
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §7.3.2（pp. 332–335，修正安培定律）、§7.1.3（pp. 305–308，動生電動勢與 snapshot 積分）、§7.2.1（pp. 312–314，法拉第三大類實驗與法拉第定律）（PDF pp. 324–333, 351–354）
---

# 第 99 集 · 電磁學（二）15-3（前半）：進入時變場的情況（安培定律之修正猜測、法拉第三大類實驗、動生電動勢與做功之嚴格區分、法拉第定律與兩類電場）[▶ 影片](https://youtu.be/Tnas4JiUyYg)

← 上一集：[098（靜磁與靜電的對比）](098-magnetostatics-vs-electrostatics.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[100（感應互感與自感）](100-mutual-and-self-inductance.md) →

> **課程**：電磁學（二）（Electromagnetism II），國立中興大學物理學系 — 第 99 集
> **講者**：中興大學物理系教授（依第 52 集 `28:20` 與第 65 集 `55:00` 字幕推定為林立教授，待確認，見第 1 集）
> **來源**：YouTube 錄影逐字稿（1:08:31，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §7.1.3、§7.2.1、§7.3.2（SI 單位制）
> **標記說明**：
> - `【口頭】` 講者口頭補充、自我檢討與物理學史說明
> - `【課本補充】` 課本對應章節與圖號
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；正文已依上下文與物理意義修正

> ⚠️ 逐字稿缺字（整集通用）：「時變場」→ 实变厂／识变／十变／石变、「穩恆電流」→ 稳横／吻恒／稳恒、「推導」→ 推倒／吹倒／吹抖／推道、「真空磁導率 $\mu_0$」→ 真空磁导率、「量綱」→ 量刚、「$\rho = \varepsilon_0\nabla\cdot\vec{E}$」→ Role等于Y0乘上Divergence1、「電荷守恆」→ 电荷手盒／电荷手横、「五十步笑百步」→ 五十步少百步、「電生磁／磁生電」→ 电升磁／磁升电／磁声电、「冷次定律」→ 冷次定律（正確）、「電動勢 $\mathcal{E}$」→ 电动式 Y／IPSLO／epsilon、「磁通量 $\Phi_m$」→ phm／Vm／DPM、「瞬時線積分」→ 顺时的限积分、「歷時性過程」→ 历史性的过程、「靜力平衡」→ 净力平衡／近立平衡、「有源無旋／無源有旋」→ 有缘无选／无源有玄、「法拉第定律」→ 仿道地定律、「邁克生—莫雷實驗」→ Michael S. Morley／麦克尔森摩利、「以太」→ 乙态／以探。

---

## 本集概要

為下學年《電磁學（三）》鋪路，本集正式跨入**時變場（time-varying fields）**領域，核心涵蓋兩大定律：
1. **修正靜磁安培定律（位移電流項 $\mu_0\varepsilon_0\frac{\partial\vec{E}}{\partial t}$）**：強調此過程絕非「推導」，而是要求理論自洽的「合理猜測」（最終判準為實驗）。對照「課本電荷守恆法」與「平行板電容器充電模型」兩種猜測路線，講者坦承兩者皆暗含邏輯圓圈（五十步笑百步），但因同屬猜測而非推導故無傷大雅。
2. **法拉第三大類實驗（1831）與法拉第定律**：先聲明全程以地面／實驗室慣性系立論；詳解**情況一（動生電動勢）**——刻意釐清電動勢定義式 $\mathcal{E} = \oint_L \vec{f}_m\cdot d\vec{r}$ 是**瞬時線積分（snapshot，$dt = 0$）**而非磁力做功，並由**歷時性軌跡（影片）**算出外界拉力對單位電荷所做正功精確等於 $\mathcal{E} = v h B$；再對比**情況二、三**必須依靠法拉第假設「**感應電場（第二類電場）**」才能成立，嚴格指出**情況一不叫做法拉第定律**；最後點出歷史上愛因斯坦正是深思這三大類實驗為何同遵 $\mathcal{E} = -\frac{d\Phi_m}{dt}$ 才創立狹義相對論。

---

## 1. 進入時變場：修正安培定律（合理猜測，絕非推導！）

[▶ 00:00](https://youtu.be/Tnas4JiUyYg?t=0)

### 1.1 靜磁安培定律為何在時變場失效？

- 靜磁學中的安培定律為 $\nabla\times\vec{B} = \mu_0\vec{J}$。兩側同取散度，左側 $\nabla\cdot\left(\nabla\times\vec{B}\right) \equiv 0$ 恆成立，故右側必有 $\nabla\cdot\vec{J} = 0$（穩恆電流）。
- 一旦進入時變場，電流不再穩恆（$\nabla\cdot\vec{J} \neq 0$），靜磁安培定律必然破功，須於等式右側補入一未知修正向量場（刻意提出 $\mu_0$ 使問號向量場與 $\vec{J}$ 同量綱）[▶ 01:32](https://youtu.be/Tnas4JiUyYg?t=92)：
  $$\nabla\times\vec{B} = \mu_0\left(\vec{J} + \vec{?}\right)$$
  要求新右側整體散度為零：$\nabla\cdot\left(\vec{J} + \vec{?}\right) = 0$。
- **重要預防針**：以下兩種方式**都不是數學推導**，而是「要求理論自洽互洽的**合理猜測**」；正確與否的唯一最終判準是**實驗**。

### 1.2 猜測方法一：課本的電荷守恆法（Griffiths §7.3.2）

[▶ 02:04](https://youtu.be/Tnas4JiUyYg?t=124)

要求修正後的方程仍保守電荷守恆（連續性方程 $\nabla\cdot\vec{J} = -\frac{\partial\rho}{\partial t}$），過程中包含**兩步明確的猜測**：
1. **猜測一（時變場仍適用高斯定律）** [▶ 03:05](https://youtu.be/Tnas4JiUyYg?t=185)：依電力線「不斷裂、不憑空多出或消失」的性質，合理猜測高斯定律 $\rho = \varepsilon_0\nabla\cdot\vec{E}$ 於時變場中依然成立，代入連續性方程：
   $$\nabla\cdot\vec{?} = -\nabla\cdot\vec{J} = \frac{\partial\rho}{\partial t} = \frac{\partial}{\partial t}\left(\varepsilon_0\nabla\cdot\vec{E}\right) = \nabla\cdot\left(\varepsilon_0\frac{\partial\vec{E}}{\partial t}\right)$$
   整理得：
   $$\nabla\cdot\left(\vec{?} - \varepsilon_0\frac{\partial\vec{E}}{\partial t}\right) = 0$$
2. **猜測二（令潛在旋度項為零）** [▶ 04:45](https://youtu.be/Tnas4JiUyYg?t=285)：數學上散度為零的向量場未必是零向量，它還可等於任意向量場 $\vec{C}$ 的旋度（$\vec{?} = \varepsilon_0\frac{\partial\vec{E}}{\partial t} + \nabla\times\vec{C}$）；此處大膽猜測該額外旋度項為 $\vec{0}$，得：
   $$\vec{?} = \varepsilon_0\frac{\partial\vec{E}}{\partial t}$$
3. 依物理學家習慣將場量移至等式左側 [▶ 05:51](https://youtu.be/Tnas4JiUyYg?t=351)：
   $$\nabla\times\vec{B} - \mu_0\varepsilon_0\frac{\partial\vec{E}}{\partial t} = \mu_0\vec{J}$$

### 1.3 猜測方法二：平行板電容器充電模型與講者自我檢討

[▶ 06:53](https://youtu.be/Tnas4JiUyYg?t=413)

- **平行板電容器論證**：將一封閉電流迴路切斷並接上平行板電容器，則電流非穩恆。將修正後的安培定律取面積分，因 $\nabla\cdot\left(\vec{J} + \vec{?}\right) = 0$，對共享同一封閉邊界 $L$（環繞導線一圈）的兩個曲面 $S$ 與 $S'$ 積分結果必須相同（見先前習題）：
  - 取**被導線穿過的曲面 $S$**：該處僅有傳導電流，積分得 $\mu_0 I$；
  - 取**穿過兩平行板間隙的曲面 $S'$**：無導線穿過（$\vec{J} = \vec{0}$），僅剩修正項 $\mu_0\int_{S'} \vec{?}\cdot d\vec{a}$。
- 由 $t = 0$（板無電荷、$\vec{E} = \vec{0}$）起通電至 $t = \Delta t$，極板累積電荷 $\Delta Q = I\Delta t$；套用高斯定律積分形式算出板間電場變化 $\Delta E$（方向從正板指向負板），比對兩式同樣讀出 $\vec{?} = \varepsilon_0\frac{\partial\vec{E}}{\partial t}$ [▶ 10:27](https://youtu.be/Tnas4JiUyYg?t=627)。
- 【口頭】**講者的誠實自我檢討（邏輯圓圈／五十步笑百步）** [▶ 12:02](https://youtu.be/Tnas4JiUyYg?t=722)：
  - 講者過去曾批評課本方法一「為了讓麥克斯韋方程組日後能導出電荷守恆，卻在修正中途就先把電荷守恆塞進去」，涉嫌邏輯循環；
  - 但後來反思自己偏愛的方法二，發現寫出 $\Delta Q = I\Delta t$ 其實**也偷偷塞入了電荷守恆**，且計算 $\Delta E$ 時同樣假設**時變場仍適用高斯定律**——承認自己與課本是「五十步笑百步」！
  - 最終釋懷的關鍵在於：**兩者本來就不是推導，全都是合理猜測**；猜測過程出現邏輯圓圈完全無妨，真正的審判者是實驗驗證。

---

## 2. 法拉第定律導論與 1831 年三大類典型實驗

[▶ 16:17](https://youtu.be/Tnas4JiUyYg?t=977)

### 2.1 電生磁、磁生電與「場是真實的存在」

- 修正安培定律展現「**電生磁**」，法拉第定律展現「**磁生電**」；兩者相互激發，這才孕育出**電磁波**。
- **法拉第定律的數學形式**（講者刻意將 $-\frac{\partial\vec{B}}{\partial t}$ 留在右側以凸顯冷次定律的負號）[▶ 17:18](https://youtu.be/Tnas4JiUyYg?t=1038)：
  $$\oint_L \vec{E}\cdot d\vec{r} = -\int_S \frac{\partial\vec{B}}{\partial t}\cdot d\vec{a}, \qquad \nabla\times\vec{E} = -\frac{\partial\vec{B}}{\partial t}$$
- **場的實體性**：後續將看到互感現象（彼此毫無導線連接的線圈竟能互相感應），這正彰顯**場是真實的存在**；物理學史上也正是法拉第率先引入「場」的概念 [▶ 18:20](https://youtu.be/Tnas4JiUyYg?t=1100)。
- 【口頭】**參考系約定** [▶ 20:01](https://youtu.be/Tnas4JiUyYg?t=1201)：《電磁學（一）（二）（三）》全程討論皆相對於**地面／實驗室參考系**（忽略地球自轉與公轉之非慣性效應，視為良好慣性系），絕不做不同慣性系間的座標變換（該議題留待狹義相對論）。

### 2.2 1831 年法拉第三大類典型實驗

[▶ 21:03](https://youtu.be/Tnas4JiUyYg?t=1263)（其他更複雜的情況皆為此三類的組合；**三種情況中的方形封閉迴路均呈電中性且完全不接電源**）：

| 典型情況 | 迴路狀態 | 磁場區域狀態 | 實驗觀測結果 |
|---|---|---|---|
| **情況一** | 受外力 $\vec{F}_{\text{拉}}$ 以等速 $+\vec{v}$ 向右拉動（僅左端寬度 $\ell$ 落於垂直進入黑板的靜磁場中，高度 $h$） | 靜止、靜磁場 $\vec{B}$ | 迴路中出現電動勢 $\mathcal{E} = -\dfrac{d\Phi_m}{dt}$ |
| **情況二** | 靜止不動 | 磁場製造裝置被外力拉動，以 $-\vec{v}$ 向左等速平移 | 迴路中出現電動勢 $\mathcal{E} = -\dfrac{d\Phi_m}{dt}$ |
| **情況三** | 靜止不動 | 區域靜止，但磁場本身隨時間變化（時變磁場） | 迴路中出現電動勢 $\mathcal{E} = -\dfrac{d\Phi_m}{dt}$ |

- **符號與方向約定** [▶ 25:19](https://youtu.be/Tnas4JiUyYg?t=1519)：$\Phi_m = \int_S \vec{B}\cdot d\vec{a}$ 為磁通量；電動勢 $\mathcal{E}$（量綱即電壓＝能量／電荷）具有繞行方向，其正方向與曲面法向量 $d\vec{a}$ 方向由**右手定則**聯繫（大拇指指法向，四指彎曲指 $\mathcal{E}$ 正向）。
- **核心對比** [▶ 27:24](https://youtu.be/Tnas4JiUyYg?t=1644)：三種情況表面上皆無電源、皆電中性、看不見電場，但**只有情況一能完全用磁力與能量守恆解釋並推導出 $\mathcal{E} = -\frac{d\Phi_m}{dt}$**；情況二與三完全無法用磁力解釋，必須動用法拉第假設！

---

## 3. 情況一之嚴格解析：瞬時積分（Snapshot）與外力做功

[▶ 28:33](https://youtu.be/Tnas4JiUyYg?t=1713)

【課本補充】對應 Griffiths 4th Ed. §7.1.3 Motional emf（pp. 305–307，Figs. 7.10–7.12）。講者特別花大量篇幅把以往容易講糊的關鍵細節一次徹底說清。

### 3.1 導電電荷的總速度與單位電荷磁力 $\vec{f}_m$

- 設方形迴路 $L$ 落於磁場區域內的路段依序為 $\bar{A} \to A \to B \to \bar{B}$（其中 $AB$ 為左側垂直邊，長度 $h$；$\bar{A}A$ 與 $B\bar{B}$ 長度均為 $\ell\left(t\right)$）。
- 迴路一開始向右運動，磁力 $q\vec{v}\times\vec{B}$ 向上推動 $AB$ 段的導電電荷，使其沿導線獲得向上的漂移速度 $\vec{u}$；
- 因此，相對於實驗室參考系，該段任一導電電荷的**總速度**為斜向的 $\vec{w} = \vec{u} + \vec{v}$ [▶ 30:46](https://youtu.be/Tnas4JiUyYg?t=1846)。
- 定義**單位電荷所受磁力** $\vec{f}_m \equiv \frac{\vec{F}_m}{q}$：
  $$\vec{f}_m = \left(\vec{u} + \vec{v}\right)\times\vec{B} = \vec{u}\times\vec{B} + \vec{v}\times\vec{B}$$
  - 因 $\vec{f}_m \perp \left(\vec{u} + \vec{v}\right)$ 時時刻刻成立，再次確認**磁力絕不做功**！

### 3.2 關鍵澄清：電動勢 $\mathcal{E}$ 是「瞬時線積分（Snapshot）」，不是做功！

[▶ 33:31](https://youtu.be/Tnas4JiUyYg?t=2011)

- 迴路 $L$ 中由 $\vec{f}_m$ 建立的電動勢定義為：
  $$\mathcal{E} \equiv \oint_L \vec{f}_m\cdot d\vec{r}$$
- **最常見的致命誤解**：若把上式誤當成「磁力繞迴路一圈對單位電荷所做的功」，那必因「磁力不做功」而錯得 $\mathcal{E} = 0$，與實驗矛盾！
- **正確意義（Snapshot 瞬時快照）** [▶ 35:35](https://youtu.be/Tnas4JiUyYg?t=2135)：
  - 此積分是相對於實驗室參考系、在**某一特定時刻 $t$ 的瞬時封閉線積分**（宛如拿照相機咔嚓一拍得到的靜態照片，無 $dt$ 可言，即 $dt = 0$）；
  - 這裡的 $d\vec{r}$ 是該瞬間導線迴路上的幾何切線微元，**絕不具有 $\vec{w}\,dt$（電荷真實移動位移）的意義**！
- **計算結果（順時針方向）** [▶ 39:19](https://youtu.be/Tnas4JiUyYg?t=2359)：
  - 上下兩水平段（$\bar{A}A$ 與 $B\bar{B}$）積分貢獻相消（或垂直無貢獻），僅 $AB$ 垂直段有 $\vec{v}\times\vec{B}$ 沿 $+y$（與順時針 $d\vec{r}$ 同向）貢獻，而 $\vec{u}\times\vec{B}$ 水平向左與 $AB$ 段垂直無貢獻：
    $$\mathcal{E} = \int_A^B \left(\vec{v}\times\vec{B}\right)\cdot d\vec{r} = v h B > 0 \qquad \left(\text{順時針方向}\right)$$
  - 又迴路向右移動使重疊寬度 $\ell\left(t\right)$ 遞減，故 $v = -\frac{d\ell}{dt}$；將常數 $h, B$ 收入時間導數內 [▶ 41:23](https://youtu.be/Tnas4JiUyYg?t=2483)：
    $$\mathcal{E} = -h B\frac{d\ell}{dt} = -\frac{d}{dt}\left[B h\,\ell\left(t\right)\right] = -\frac{d\Phi_m}{dt}$$
    配合右手定則驗證，大小與正負號完全正確！

### 3.3 能量從何而來？——外界拉力的歷時性做功

[▶ 45:01](https://youtu.be/Tnas4JiUyYg?t=2701)

電動勢 $\mathcal{E}$ 的量綱為「能量／電荷」（與靜電勢相同）。既然磁力雖建立了電動勢卻**不做功**，則迴路獲得的能量從何而來？由全宇宙能量守恆，必來自**外界拉力 $\vec{F}_{\text{拉}}$ 所做的正功**！

1. **為何迴路能維持等速平移？** [▶ 46:34](https://youtu.be/Tnas4JiUyYg?t=2794)：
   - 磁力的水平分量 $\vec{u}\times\vec{B}$ 指向**左方**，會拖慢迴路向右運動；
   - 外界必須調整向右拉力，使單位電荷受向右拉力大小恰好平衡該磁阻分量：
     $$f_{\text{拉}} \equiv \frac{F_{\text{拉}}}{q} = u B$$
   - 於是左右方向達淨力平衡，迴路得以等速向右平移。
2. **計算拉力對單位電荷的做功（歷時性過程：影片而非照片）** [▶ 49:10](https://youtu.be/Tnas4JiUyYg?t=2950)：
   - 計算做功涉及有 $\Delta t$ 的真實歷時過程：在實驗室參考系中，一導電電荷由 $A$ 走到 $B$ 時，真實走出的位移 $\Delta\vec{r}_{\text{真}}$ 沿總速度 $\vec{u} + \vec{v}$ 方向**斜向右上方**（設與鉛直方向夾角為 $\theta$，則 $\tan\theta = \frac{v}{u}$），位移長度為 $\frac{h}{\cos\theta}$；
   - 水平向右的 $\vec{f}_{\text{拉}}$ 與該斜向位移夾角為 $\frac{\pi}{2} - \theta$，故單位電荷獲得的拉力功為：
     $$w_{\text{拉}} = \vec{f}_{\text{拉}}\cdot\Delta\vec{r}_{\text{真}} = \left(u B\right)\left(\frac{h}{\cos\theta}\right)\cos\left(\frac{\pi}{2} - \theta\right) = u B h\tan\theta = u B h\left(\frac{v}{u}\right) = v h B = \mathcal{E}$$
   - **完全吻合！** 情況一自始至終沒有電場，是**磁力建立電動勢、外界拉力做功提供能量**，一切完全由磁力與能量守恆解釋，毫無神秘之處。

---

## 4. 情況二、三與法拉第假設、兩類電場及狹義相對論史話

[▶ 53:49](https://youtu.be/Tnas4JiUyYg?t=3229)

### 4.1 情況二與情況三無法用磁力解釋 $\implies$ 法拉第假設

- 在**情況二**（磁場向左平移、迴路靜止）與**情況三**（迴路與磁場區域皆靜止、磁場本身隨時間變化）中：
  1. 迴路無電源、呈電中性（表面上無電場）；
  2. 相對於實驗室參考系，迴路靜止不動，導電電荷初始速度 $\vec{v} = \vec{0}$，**完全不受磁力**！
- 然而實驗上兩者依然在迴路中產生電動勢 $\mathcal{E} = -\frac{d\Phi_m}{dt}$。
- **法拉第的偉大假設** [▶ 56:21](https://youtu.be/Tnas4JiUyYg?t=3381)：磁通量的時間變化會在空間中感應出**感應電場（induced electric field）**，由該感應電場在迴路中建立起**感應電動勢**（經無數實驗千錘百鍊證實）：
  $$\mathcal{E} = \oint_L \vec{E}\cdot d\vec{r} = -\frac{d\Phi_m}{dt} = -\int_S \frac{\partial\vec{B}}{\partial t}\cdot d\vec{a}$$

### 4.2 嚴格區分「通用磁通律」與「法拉第定律」

[▶ 57:56](https://youtu.be/Tnas4JiUyYg?t=3476)（與 Griffiths p. 314 立場完全一致）

- 等式 $\mathcal{E} = -\frac{d\Phi_m}{dt}$ 雖對情況一、二、三全部成立，但**切勿未說明 $\mathcal{E}$ 的內涵就草率稱它為法拉第定律**！
- **情況一不是法拉第定律**：情況一的 $\mathcal{E} = \oint_L \vec{f}_m\cdot d\vec{r}$ 來自磁力，完全沒有感應電場，不須動用法拉第假設；
- **真正的法拉第定律**必須明明白白寫出由**感應電場**建立的環路積分：
  $$\oint_L \vec{E}\cdot d\vec{r} = -\frac{d\Phi_m}{dt} = -\int_S \frac{\partial\vec{B}}{\partial t}\cdot d\vec{a} \quad \Longleftrightarrow \quad \nabla\times\vec{E} = -\frac{\partial\vec{B}}{\partial t}$$

### 4.3 第一類電場與第二類電場

[▶ 1:02:04](https://youtu.be/Tnas4JiUyYg?t=3724)

為了理解與理論分析，人類將電場人為劃分為兩類（老天爺不區分，只看線性疊加後的總電場 $\vec{E} = \vec{E}^{\left(1\right)} + \vec{E}^{\left(2\right)}$）：

| 類型 | 物理來源 | 散度與旋度特徵 | 微分方程 |
|---|---|---|---|
| **第一類電場 $\vec{E}^{\left(1\right)}$** | 電荷（靜電荷／一般電荷分佈） | **有源無旋** | $\nabla\cdot\vec{E}^{\left(1\right)} = \dfrac{\rho}{\varepsilon_0}$，$\nabla\times\vec{E}^{\left(1\right)} = \vec{0}$ |
| **第二類電場 $\vec{E}^{\left(2\right)}$** | 時變磁場感應（磁生電） | **無源有旋** | $\nabla\cdot\vec{E}^{\left(2\right)} = 0$，$\nabla\times\vec{E}^{\left(2\right)} = -\dfrac{\partial\vec{B}}{\partial t}$ |
| **總電場 $\vec{E} = \vec{E}^{\left(1\right)} + \vec{E}^{\left(2\right)}$** | 老天爺看到的完整電場 | 有源且有旋 | $\nabla\cdot\vec{E} = \dfrac{\rho}{\varepsilon_0}$，$\nabla\times\vec{E} = -\dfrac{\partial\vec{B}}{\partial t}$ |

### 4.4 【口頭】愛因斯坦創立狹義相對論的真實歷史脈絡

[▶ 1:04:06](https://youtu.be/Tnas4JiUyYg?t=3846)

- 教科書講狹義相對論時，常依「**物理學內在邏輯理路**」，從邁克生—莫雷實驗（Michelson–Morley experiment）找不到以太、逐一排除補救方案，最後逼出狹義相對論；
- 然而真實的**近代物理學史並非如此**：愛因斯坦 1905 年並不知道邁克生—莫雷實驗！他是深入思考「**法拉第這三大類表面上截然不同的物理機制（情況一純靠磁力無電場，情況二、三卻出現感應電場），為何竟遵守完全一致的 $\mathcal{E} = -\frac{d\Phi_m}{dt}$？**」，從這個深刻的不對稱疑團出發，才想出了狹義相對論。

（預告下段黑板／第 100 集：法拉第定律在封閉電流迴路中的具體呈現——**互感**與**自感**。）

---

## ⚠️ 待確認清單

（本集無待確認項。講者姓名見第 001 集。）

---

*筆記依據中興大學物理系「電磁學（二）」15-3（前半）錄影逐字稿（whisper large-v3-turbo，1:08:31）與課本 Griffiths Introduction to Electrodynamics 4th Ed. §7.1.3、§7.2.1、§7.3.2 整理。*
