---
course: 電磁學（二）（中興大學物理系）
episode: 66
lecture: 電磁學（二）6-2 點電荷在外加電磁場中的運動
date: 2021-04-09（YouTube 上傳日）
video: https://youtu.be/tosLaTGtEUI
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §5.1.2 Example 5.2（pp. 213–215）、§5.1.3 Example 5.3（pp. 217–219）
---

# 第 66 集 · 電磁學（二）6-2：正交均勻電磁場中之 $\vec{E}\times\vec{B}$ 漂移與「磁力不做功，究竟是誰在做功？」[▶ 影片](https://youtu.be/tosLaTGtEUI)

← 上一集：[065（點電荷在外加磁場中的運動）](065-charged-particle-motion-in-magnetic-field.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[067（靜磁學的理論基礎）](067-foundations-of-magnetostatics.md) →

> **課程**：電磁學（二）（Electromagnetism II），國立中興大學物理學系 — 第 66 集
> **講者**：中興大學物理系教授（依第 52 集 `28:20` 與第 65 集 `55:00` 字幕推定為林立教授，待確認，見第 1 集）
> **來源**：YouTube 錄影逐字稿（51:20，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §5.1.2–§5.1.3（SI 單位制）

---

## 本集概要

1. **點電荷在正交均勻外加靜電場與靜磁場中的運動（$\vec{E}\times\vec{B}$ 漂移）**：對應 Griffiths Example 5.2。設 $\vec{B} = B\vec{e}_x$、$\vec{E} = E\vec{e}_z$，證明 $E/B$ 在 SI 制下具速度量綱；透過再微分一次去耦合解出速度場為「等速率圓周運動」與「沿 $+y$ 方向等速 $\frac{E}{B}$ 平移」的疊加，引入 **$\vec{E}\times\vec{B}$ 漂移**，並提出三種定性軌跡形狀條件及兩大物理直觀謎題（為何垂直 $\vec{E}$ 漂移？為何漂移方向與 $q$ 正負無關？）。
2. **「磁力不做功，究竟是誰在做功？」（載流矩形線圈吊掛重物）**：對應 Griffiths Example 5.3。剖析線圈以等速 $\vec{u}$ 向上提升重物時重力勢能增加之謎——於固定的地面／實驗室慣性系中，總速度 $\vec{v} + \vec{u}$ 產生水平向左的磁阻尼分量 $q\left(\vec{u}\times\vec{B}\right)$，磁力依然與總速度垂直而不做功；真正做功的是**電源（電池）**，其為維持電流 $I$ 所做之功 $\Delta W_{\text{電源}} = \left(\lambda\ell u B\right)\left(v\Delta t\right) = mg\,\Delta h$ 在定性與定量上皆完美符合能量守恆！

---

## 1. 點電荷在正交均勻外加電磁場中的運動

[▶ 00:00](https://youtu.be/tosLaTGtEUI?t=0) 對應 Griffiths 4th Ed. **Example 5.2**（pp. 213–215，Fig. 5.7）。

### 1.1 座標設定與分量運動方程式

同時存在外加均勻靜磁場與外加均勻靜電場（皆為「外加」，忽略回饋效應與輻射阻尼），特取兩者**互相垂直**：
$$\vec{B} = B \vec{e}_x \quad \left(B > 0\right), \qquad \vec{E} = E \vec{e}_z \quad \left(E > 0\right)$$

帶電量 $q$（可正可負）、質量 $m > 0$ 之點電荷受完整羅倫茲力（提醒學生檢核此時動能是否守恆——因外加電場會做功，動能一般不再守恆）：
$$m \ddot{\vec{r}} = q \left(\vec{E} + \dot{\vec{r}} \times \vec{B}\right) \implies \ddot{\vec{r}} = \frac{q E}{m}\vec{e}_z + \frac{q B}{m}\left(\dot{\vec{r}} \times \vec{e}_x\right)$$

沿用第 65 集記號 $\omega \equiv \frac{q B}{m}$（有號迴旋角速度），寫開三個直角分量：
$$\begin{cases} \ddot{x} = 0 \\ \ddot{y} = \omega \dot{z} \\ \ddot{z} = \dfrac{q E}{m} - \omega \dot{y} = \omega\left(\dfrac{E}{B} - \dot{y}\right) \end{cases}$$

- **沿 $\vec{B}$ 方向（$x$ 軸）**：$\ddot{x} = 0$，依然為無趣的等速直線運動；以下專注於垂直 $\vec{B}$ 的 **$yz$ 平面**。
- **量綱提醒（SI 單位制）** [▶ 04:09](https://youtu.be/tosLaTGtEUI?t=249)：由 $\ddot{z} = \omega\left(\frac{E}{B} - \dot{y}\right)$（或羅倫茲力 $\vec{E} + \vec{v}\times\vec{B}$）可知，電場與磁場之比值 $\frac{E}{B}$ 恰好具有**速度的量綱**！

### 1.2 去耦合與速度解

[▶ 04:39](https://youtu.be/tosLaTGtEUI?t=279) 對 $y$、$z$ 兩式各對時間 $t$ 再全微分一次完成去耦合：

1. **$\dot{y}\left(t\right)$ 方程**：
   $$\dddot{y} = \omega \ddot{z} = \omega^2\left(\frac{E}{B} - \dot{y}\right) = -\omega^2\left(\dot{y} - \frac{E}{B}\right)$$
   因常數 $\frac{E}{B}$ 兩次微分為零，故意將左側改寫為 $\frac{d^2}{dt^2}\left(\dot{y} - \frac{E}{B}\right) = -\omega^2\left(\dot{y} - \frac{E}{B}\right)$，立刻解得：
   $$\dot{y}\left(t\right) = \frac{E}{B} + A\cos\left(\omega t\right) + C\sin\left(\omega t\right)$$
2. **$\dot{z}\left(t\right)$ 方程**：
   $$\dddot{z} = -\omega\ddot{y} = -\omega^2\dot{z} \implies \dot{z}\left(t\right) = D\cos\left(\omega t\right) + G\sin\left(\omega t\right)$$

（後續由 $\ddot{y} = \omega\dot{z}$ 消去四常數中的兩個相依常數、代入初始速度、再積分求 $y\left(t\right), z\left(t\right)$ 之步驟與第 65 集完全相同，留給學生自行練習，課堂重心轉向物理圖像。）

### 1.3 物理圖像：$\vec{E}\times\vec{B}$ 漂移與兩大思考謎題

[▶ 10:51](https://youtu.be/tosLaTGtEUI?t=651) 觀察 $yz$ 平面內的速度表達式：

$$\dot{y}\left(t\right) = \underbrace{\frac{E}{B}}_{\text{沿 }+y\text{ 等速平移}} + \underbrace{A\cos\left(\omega t\right) + C\sin\left(\omega t\right)}_{\text{等速率圓周運動分量}}, \qquad \dot{z}\left(t\right) = \underbrace{D\cos\left(\omega t\right) + G\sin\left(\omega t\right)}_{\text{等速率圓周運動分量}}$$

點電荷在 $yz$ 平面中的運動，正是「**沿 $+y$ 方向的等速平移（速度 $\frac{E}{B}$）**」與「**等速率圓周運動**（俯視 $+x$ 射出黑板：$q > 0$ 順時針、$q < 0$ 反時針）」兩者之疊加！

- **$\vec{E}\times\vec{B}$ 漂移（$\vec{E}\times\vec{B}$ drift）** [▶ 20:14](https://youtu.be/tosLaTGtEUI?t=1214)：因 $\vec{E} = E\vec{e}_z$、$\vec{B} = B\vec{e}_x$，外積 $\vec{E}\times\vec{B} = EB\vec{e}_y$ 恰好指向漂移方向 $+y$（漂移速度 $\vec{v}_d = \frac{\vec{E}\times\vec{B}}{B^2}$），故得名。
- **課堂思考題一（三種定性軌跡形狀）** [▶ 15:30](https://youtu.be/tosLaTGtEUI?t=930)：不論 $q > 0$ 或 $q < 0$，平移與打圈疊加在定性上可能出現三種不同形狀的擺線類軌跡（打結自交型、尖點標準擺線型、平緩波浪型）。請問在什麼初始條件下會分別出現這三種形狀？
- **課堂思考題二（兩個違反直觀的物理謎題，留待學生自行思索）** [▶ 18:10](https://youtu.be/tosLaTGtEUI?t=1090)：
  1. 靜電力 $\vec{F}_e = q\vec{E}$ 指向 $\pm z$ 方向，為何點電荷不是沿 $z$ 方向等加速前進，反而垂直於 $\vec{E}$ 沿 $+y$（$\vec{E}\times\vec{B}$）方向漂移？
  2. 靜電力 $\vec{F}_e = q\vec{E}$ 隨 $q$ 正負反號，為何漂移速度 $\frac{E}{B}\vec{e}_y$ 竟**與電荷 $q$ 的正負號完全無關**（正負電荷朝同一方向漂移）？

> 以下**不是逐字稿內容**，是依教材物理圖像推論的直觀提示：（1）對 $q > 0$，朝 $+z$ 加速使上方半圈速率較大、迴旋半徑 $R = \frac{mv_\perp}{\left|q\right|B}$ 較大，下方半圈被電場減速、迴旋半徑較小，順時針打圈時「大弧向右、小弧向左」，淨效果即向右（$+y$）漂移；（2）若改為 $q < 0$，電場反向使**下方**半圈速率較大、半徑較大，同時轉向反轉為**反時針**，於是「下方大弧同樣向右、上方小弧向左」，兩個反號互相抵消，漂移方向依然是 $+y$！

---

## 2. 磁力不做功，那究竟是誰在做功？（Griffiths Example 5.3）

[▶ 28:03](https://youtu.be/tosLaTGtEUI?t=1683) 對應 Griffiths 4th Ed. **Example 5.3**（pp. 217–219，Figs. 5.10–5.11）。

### 2.1 裝置設定與表面悖論

- 於鉛垂面（黑板面，重力加速度 $g$ 向下）中，僅在上方某區域布滿均勻外加靜磁場 $\vec{B}$（其餘區域 $\vec{B} = \vec{0}$）。
- 一長方形載流導線迴路（頂邊長 $\ell$ 處於磁場區內）通有順時針穩恒電流 $I$（為簡明計假設為正電荷以速率 $v$ 向右流動，均勻線電荷密度 $\lambda$，故 $I = \lambda v$），下端懸掛質量 $m$ 之重物（若計入迴路自身質量，併入 $m$ 即可）。
- **靜力平衡** [▶ 31:41](https://youtu.be/tosLaTGtEUI?t=1901)：僅頂邊受磁力，總電荷 $Q = \lambda\ell$，向上磁力大小：
  $$F_m = Q v B = \left(\lambda\ell\right) v B = I\ell B = mg$$
- **表面悖論** [▶ 34:19](https://youtu.be/tosLaTGtEUI?t=2059)：
  令整個裝置於 $t = 0$ 時具有一向上的初速度 $\vec{u}$，並維持 $I\ell B = mg$。此時鉛垂淨力為零，裝置以等速 $u$ 向上升起：動能不變（$\Delta K = 0$），但**重力勢能增加**（$\Delta U_g = mg\Delta h > 0$）！乍看之下似乎是磁力做正功將重物吊高，但羅倫茲磁力時時刻刻垂直於速度，**絕不做功**！究竟是誰在做功？

### 2.2 在地面（實驗室）慣性系中的嚴格解謎

[▶ 38:56](https://youtu.be/tosLaTGtEUI?t=2336) 堅守本課程原則——停留在**單一地面／實驗室慣性系**中分析頂邊導線內每一個流動的正電荷 $q$：

1. **真實總速度傾斜**：頂邊內每個正電荷既有沿導線向右的流動速度 $\vec{v}$，又隨整個導線架以速度 $\vec{u}$ 向上移動，故相對於實驗室慣性系的總速度為 $\vec{v}_{\mathrm{tot}} = \vec{v} + \vec{u}$（斜向右上方）。
2. **總磁力分解為兩分量** [▶ 41:08](https://youtu.be/tosLaTGtEUI?t=2468)：
   $$\vec{f}_m = q\left(\vec{v} + \vec{u}\right) \times \vec{B} = \underbrace{q\left(\vec{v} \times \vec{B}\right)}_{\text{鉛垂向上，平衡 }mg} + \underbrace{q\left(\vec{u} \times \vec{B}\right)}_{\text{水平向左，阻礙電流！}}$$
   - 總磁力 $\vec{f}_m$ 依然嚴格垂直於總速度 $\vec{v} + \vec{u}$，故**磁力所做總功嚴格為零**！
   - 新出現的水平向左分量 $q\left(\vec{u}\times\vec{B}\right)$ 反向阻礙向右流動的正電荷，若無外力抗衡將使電流 $I$ 衰減，破壞鉛垂平衡而無法等速上升。
3. **揭曉省略的主詞——電源（電池）！** [▶ 44:20](https://youtu.be/tosLaTGtEUI?t=2660)
   要維持電流強度 $I$ 不墜以保持等速上升，必須有外力對頂邊正電荷額外施加一個**水平向右的力**來抵消向左的 $q\left(\vec{u}\times\vec{B}\right)$。這股力量的提供者，正是原本被刻意藏在迴路圖裡沒畫出來的**電源（電池）**！（「誠實的畫法應該把電源畫出來，畫出來答案就出來了！」）

### 2.3 定量驗證能量守恆

[▶ 48:06](https://youtu.be/tosLaTGtEUI?t=2886)

- 電源對頂邊全段正電荷（總電量 $Q = \lambda\ell$）所須額外施加的水平向右總力大小為：
  $$F_{\text{電源}} = Q u B = \lambda \ell u B$$
- 在極短時段 $\Delta t$ 內，正電荷在導線中向右前進之水平位移為 $\Delta x = v \Delta t$，因此電源所做的正功為：
  $$\Delta W_{\text{電源}} = F_{\text{電源}} \left(v \Delta t\right) = \left(\lambda \ell u B\right)\left(v \Delta t\right) = \underbrace{\left(\lambda v\right)}_{I}\ell B \underbrace{\left(u \Delta t\right)}_{\Delta h} = \left(I\ell B\right)\Delta h = mg\,\Delta h$$
- 電源所做之功在**定性與定量上皆與裝置重力勢能增量 $mg\,\Delta h$ 完全相等**！磁力始終不做功，只是扮演將電源的水平推力轉向為鉛垂托舉力的中介角色。

---

## 本集重點小結

| 主題 | 核心公式 / 結論 | 關鍵要點 |
| :--- | :--- | :--- |
| 正交電磁場運動 | $\dot{y} = \frac{E}{B} + A\cos\left(\omega t\right) + C\sin\left(\omega t\right)$ | SI 制下 $\left[E/B\right] = \text{速度}$；運動為等速率圓周＋等速 $\vec{E}\times\vec{B}$ 漂移 |
| $\vec{E}\times\vec{B}$ 漂移特徵 | 沿 $\vec{E}\times\vec{B}$ 方向（垂直 $\vec{E}$ 且垂直 $\vec{B}$） | 漂移方向與 $q$ 的正負號無關；三種定性擺線軌跡條件留待討論 |
| 磁力不做功之謎 | $\vec{f}_m = q\left(\vec{v}\times\vec{B}\right) + q\left(\vec{u}\times\vec{B}\right)$ | 磁力仍垂直總速度 $\vec{v}+\vec{u}$ 而不做功；真正做功者為**電源**，$\Delta W_{\text{電源}} = mg\,\Delta h$ |
