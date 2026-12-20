---
course: 電磁學（二）（中興大學物理系）
episode: 65
lecture: 電磁學（二）6-1 點電荷在外加磁場中的運動
date: 2021-04-09（YouTube 上傳日）
video: https://youtu.be/lyhZ5iFxaEc
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §5.1.2 Example 5.1（pp. 212–215）
---

# 第 65 集 · 電磁學（二）6-1：電流勘誤、「外加場」與輻射阻尼近似、均勻靜磁場中之螺旋運動與複數表示法 [▶ 影片](https://youtu.be/lyhZ5iFxaEc)

← 上一集：[064（電流與磁力）](064-currents-and-magnetic-force.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[066（點電荷在外加電磁場中的運動）](066-charged-particle-motion-in-em-fields.md) →

> **課程**：電磁學（二）（Electromagnetism II），國立中興大學物理學系 — 第 65 集
> **講者**：中興大學物理系教授（依第 52 集 `28:20` 與本集 `55:00` 字幕推定為林立教授，待確認，見第 1 集）
> **來源**：YouTube 錄影逐字稿（1:02:36，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §5.1.2（SI 單位制）

---

## 本集概要

1. **勘誤修正（線／面／體電流表達式）**：修正第 63、64 集推導中 $\left|\vec{I}\right| = \lambda\left|\vec{v}\right|$ 等三式未考慮負電荷密度（$\lambda, \sigma, \rho < 0$）之瑕疵，改以沿 $\vec{v}$ 方向之有號分量寫成 $\vec{I} = I_v \vec{e}_v$（其中 $I_v = \lambda\left|\vec{v}\right|$），同理修正 $\vec{K}$ 與 $\vec{J}$。
2. **「外加場（external）」的物理含義**：闡明「外加」意指**忽略回饋效應（feedback）**——把龐大源系統視為固定不受小試探電荷反作用影響；並以高中「粒子撞牆／地球」為例說明為何忽略回饋此一近似會造成表面上的動量不守恆。
3. **運動方程式、磁力不做功與輻射阻尼近似**：證明對任意磁場（含時變場）磁力皆不做功而使動能守恆；同時嚴格檢討加速電荷必生電磁輻射而損耗動能，指出 $m\ddot{\vec{r}} = q\left(\dot{\vec{r}}\times\vec{B}\right)$ 係在低速近似（$\left|\dot{\vec{r}}\right| \ll c$）下**忽略輻射阻尼力**之結果。
4. **均勻外加靜磁場中的解析求解**：沿 $\vec{B} = B\vec{e}_z$ 方向作等速直線運動；於 $xy$ 平面透過再次對時間微分完成耦合常微分方程的**去耦合**，完整解出速度與位置定積分（提醒不可漏掉下限 $\cos 0 = 1$），消去時間得等速率圓周運動軌跡與迴旋半徑 $R = \frac{m v_{\perp 0}}{\left|q\right| B}$，合成等螺距螺旋線運動。
5. **磁力線捕捉圖像與轉向判定（右手定則 vs. 複數表示法）**：從 $R$ 與 $B, \left|q\right|, m v_{\perp 0}$ 的相依性詮釋磁場對帶電粒子的橫向捕捉；先以高中右手定則判斷轉向，再示範大學物理之**複數平面表示法** $\eta\left(t\right) = \bar{x}\left(t\right) + i\,\bar{y}\left(t\right) = \eta\left(0\right) e^{-i\omega t}$，一眼讀出 $q > 0$ 順時針、$q < 0$ 反時針轉動。

---

## 1. 勘誤修正：線、面、體電流之符號處理

[▶ 00:00](https://youtu.be/lyhZ5iFxaEc?t=0) 講者自行檢討第 63、64 集（課程編號 5-2、5-3）推導線電流 $\vec{I}$、面電流 $\vec{K}$、體電流 $\vec{J}$ 時，曾寫下 $\left|\vec{I}\right| = \lambda\left|\vec{v}\right|$、$\left|\vec{K}\right| = \sigma\left|\vec{v}\right|$、$\left|\vec{J}\right| = \rho\left|\vec{v}\right|$。

- **問題所在**：等式左側向量絕對值必 $\ge 0$，右側 $\left|\vec{v}\right| \ge 0$，但若電荷密度 $\lambda, \sigma, \rho < 0$（例如負電荷流動），等式左右符號將出現矛盾！
- **嚴謹修正**：引入速度方向單位向量 $\vec{e}_v \equiv \frac{\vec{v}}{\left|\vec{v}\right|}$，將電流寫成「沿 $\vec{e}_v$ 之有號純量分量」乘上 $\vec{e}_v$，使電荷密度可正可負皆無誤：
  $$\vec{I} = I_v \vec{e}_v, \quad I_v = \lambda \left|\vec{v}\right| \implies \vec{I} = \lambda \vec{v}$$
  $$\vec{K} = K_v \vec{e}_v, \quad K_v = \sigma \left|\vec{v}\right| \implies \vec{K} = \sigma \vec{v}$$
  $$\vec{J} = J_v \vec{e}_v, \quad J_v = \rho \left|\vec{v}\right| \implies \vec{J} = \rho \vec{v}$$

---

## 2. 「外加場（External）」的物理含義：忽略回饋與動量守恆

[▶ 03:08](https://youtu.be/lyhZ5iFxaEc?t=188) 在物理學中，稱某磁場為**外加（external）**靜磁場，其深層含義是**忽略回饋效應（neglecting feedback）**：

1. **為何原本存在回饋？**
   外加靜磁場是由一大群流動電荷組成的**穩恒電流**（流動同時不改變空間電荷密度分布）所產生。當單一點電荷 $q$ 在其中運動時，$q$ 本身也會產生電場與磁場，嚴格而言會反過來影響產生外加磁場的源電荷與源電流分布，進而微調該外加磁場。
2. **「外加」即近似忽略回饋**：
   因源系統是「大塊頭」，單一點電荷是「小傢伙」，其回饋影響極為微弱，故近似將外加磁場視為給定不變。
3. **近似的代價：表面上的動量不守恆** [▶ 06:43](https://youtu.be/lyhZ5iFxaEc?t=403)：
   - 孤立系統的動量守恆定律直接來自**空間平移不變性**，絕不會真正失效。
   - 然而一旦忽略回饋（把外加場或固定牆壁視為不可動），動量看起來便不再守恆。
   - **力學類比**：粒子撞擊固定於地面（地球）的牆壁（反彈或嵌入）。若將牆壁近似為「固定不動的外加邊界」，前後動量不守恆；實際上是粒子與整個地球碰撞，因地球質量遠大於粒子質量，忽略地球極微小的反衝速度才導致表面上動量不守恆。

---

## 3. 運動方程式、磁力不做功與輻射阻尼近似

[▶ 11:53](https://youtu.be/lyhZ5iFxaEc?t=713) 考慮質量 $m$、帶電量 $q$ 的點電荷在外加磁場 $\vec{B}$ 中的運動（暫無外加電場）。在忽略相對論效應（$\left|\dot{\vec{r}}\right| \ll c$）下，由牛頓第二運動定律與羅倫茲磁力（電磁學理論基礎第五條公式，對時變場亦成立）寫出：

$$m \ddot{\vec{r}} = q \left(\dot{\vec{r}} \times \vec{B}\right)$$

其中單點 $\dot{\vec{r}} = \frac{d\vec{r}}{dt}$、雙點 $\ddot{\vec{r}} = \frac{d^2\vec{r}}{dt^2}$ 表對時間的全微分。

### 3.1 磁力不做功與動能守恆（對時變磁場亦成立）

[▶ 13:57](https://youtu.be/lyhZ5iFxaEc?t=837) 將上式兩邊同時與瞬時速度 $\dot{\vec{r}}$ 取內積：

$$m \ddot{\vec{r}} \cdot \dot{\vec{r}} = q \left(\dot{\vec{r}} \times \vec{B}\right) \cdot \dot{\vec{r}} = 0$$

因 $\dot{\vec{r}} \times \vec{B}$ 時時刻刻垂直於 $\dot{\vec{r}}$，磁力瞬時功率恆為零，故磁力不做功；左側即為動能對時間的全微分：

$$\frac{d}{dt}\left(\frac{1}{2} m \left|\dot{\vec{r}}\right|^2\right) = 0 \implies \frac{1}{2} m \left|\dot{\vec{r}}\right|^2 = \text{常數}$$

### 3.2 關鍵物理檢討：忽略輻射阻尼效應

[▶ 15:58](https://youtu.be/lyhZ5iFxaEc?t=958) 講者反問：**點電荷在磁場中的動能真的可能守恆嗎？**

- 除了「均勻磁場中初速度恰好與 $\vec{B}$ 平行」此一特例外，點電荷在磁場中運動必具有相對於慣性系的**加速度**。
- 加速運動的點電荷必然發射**電磁輻射**，能量隨輻射流向四面八方，故點電荷動能實際上應隨時間遞減！
- 因此，嚴格而言 $m\ddot{\vec{r}} = q\left(\dot{\vec{r}}\times\vec{B}\right)$ 漏掉了反映輻射能量損耗的**輻射阻尼力（radiation damping force）**項（「阻尼的本質是輻射」）。
- **近似條件**：當點電荷運動速率遠小於光速（$\left|\dot{\vec{r}}\right| \ll c$）時，電磁輻射造成的能量損耗極微，**忽略輻射阻尼效應**為良好近似；本集與下一集（例題二）皆在此近似下進行。

---

## 4. 均勻外加靜磁場中的完整解析求解

[▶ 21:25](https://youtu.be/lyhZ5iFxaEc?t=1285) 對應 Griffiths Example 5.1（pp. 212–213，Figs. 5.5–5.6）。

### 4.1 座標設定與分量運動方程式

選取三維直角座標系使 $+z$ 軸沿均勻外加靜磁場方向，即 $\vec{B} = B \vec{e}_z$（$B > 0$ 為常數）。定義有號之**迴旋角速度（cyclotron angular velocity）**：

$$\omega \equiv \frac{q B}{m}$$

（量綱為 $\mathrm{T}^{-1}$；$\left|\omega\right|$ 為角速率／迴旋角頻率，$\omega$ 本身可正可負，正負號區分順時針或反時針轉動。）

運動方程式 $\ddot{\vec{r}} = \omega \left(\dot{\vec{r}} \times \vec{e}_z\right)$ 展開為三個直角分量：

$$\begin{cases} \ddot{x} = \omega \dot{y} \\ \ddot{y} = -\omega \dot{x} \\ \ddot{z} = 0 \end{cases}$$

- **沿 $\vec{B}$ 方向（$z$ 方向）** [▶ 24:36](https://youtu.be/lyhZ5iFxaEc?t=1476)：
  $$\ddot{z} = 0 \implies \dot{z}\left(t\right) = \dot{z}\left(0\right) = \text{常數}, \qquad z\left(t\right) = z\left(0\right) + \dot{z}\left(0\right) t$$
  為單純的**等速直線運動**，因此 $z$ 方向動能與 $xy$ 平面動能**各自獨立守恆**。以下專注討論垂直於 $\vec{B}$ 的 $xy$ 平面運動。

### 4.2 去耦合（Decoupling）與速度解

[▶ 26:07](https://youtu.be/lyhZ5iFxaEc?t=1567) 前兩式為聯立且**耦合（coupled）**的常微分方程（一般去耦合需做變數變換、對應矩陣對角化，此處直接多微分一次即可輕鬆去耦合）：

將 $\ddot{x} = \omega \dot{y}$ 與 $\ddot{y} = -\omega \dot{x}$ 兩邊分別對時間 $t$ 再全微分一次（$\omega$ 為常數）：

$$\dddot{x} = \omega \ddot{y} = -\omega^2 \dot{x}, \qquad \dddot{y} = -\omega \ddot{x} = -\omega^2 \dot{y}$$

（註：$\dddot{x}$ 為加加速度。）暫將速度分量 $\dot{x}\left(t\right)$ 與 $\dot{y}\left(t\right)$ 視為未知應變數，則兩者皆滿足已去耦合的簡諧振盪二階線性常微分方程：

$$\frac{d^2}{dt^2}\left(\dot{x}\right) = -\omega^2 \dot{x}, \qquad \frac{d^2}{dt^2}\left(\dot{y}\right) = -\omega^2 \dot{y}$$

其一般解為（含四個待定常數 $A, C, D, G$）：
$$\dot{x}\left(t\right) = A\cos\left(\omega t\right) + C\sin\left(\omega t\right), \qquad \dot{y}\left(t\right) = D\cos\left(\omega t\right) + G\sin\left(\omega t\right)$$

1. **代回原方程式消去多餘常數** [▶ 33:18](https://youtu.be/lyhZ5iFxaEc?t=1998)：
   代入 $\ddot{x} = \omega \dot{y}$：
   $$-A\omega\sin\left(\omega t\right) + C\omega\cos\left(\omega t\right) = D\omega\cos\left(\omega t\right) + G\omega\sin\left(\omega t\right)$$
   因上式對任意時刻 $t$ 恆成立，且 $\cos\left(\omega t\right)$ 與 $\sin\left(\omega t\right)$ 線性獨立，比較係數得 $D = C$、$G = -A$（四個常數中僅兩個獨立）。
2. **代入 $t = 0$ 初始速度條件** [▶ 35:59](https://youtu.be/lyhZ5iFxaEc?t=2159)：
   令 $t = 0$ 得 $A = \dot{x}\left(0\right)$、$C = \dot{y}\left(0\right)$，故速度解為：
   $$\dot{x}\left(t\right) = \dot{x}\left(0\right)\cos\left(\omega t\right) + \dot{y}\left(0\right)\sin\left(\omega t\right)$$
   $$\dot{y}\left(t\right) = \dot{y}\left(0\right)\cos\left(\omega t\right) - \dot{x}\left(0\right)\sin\left(\omega t\right)$$
   直接平方相加驗證：$\dot{x}\left(t\right)^2 + \dot{y}\left(t\right)^2 = \dot{x}\left(0\right)^2 + \dot{y}\left(0\right)^2 \equiv v_{\perp 0}^2 = \text{常數}$，確認 $xy$ 平面內為**等速率運動**。

### 4.3 定積分求位置與圓周軌跡（螺線運動）

[▶ 38:15](https://youtu.be/lyhZ5iFxaEc?t=2295) 對速度解由 $t' = 0$ 積分至 $t$（講者特別提醒 $\int_0^t \sin\left(\omega t'\right) dt' = -\frac{1}{\omega}\left[\cos\left(\omega t\right) - 1\right]$，下限 $\cos 0 = 1$ 的「$-1$」**絕不可遺漏**！）：

$$x\left(t\right) - x\left(0\right) = \frac{\dot{x}\left(0\right)}{\omega}\sin\left(\omega t\right) - \frac{\dot{y}\left(0\right)}{\omega}\left[\cos\left(\omega t\right) - 1\right]$$
$$y\left(t\right) - y\left(0\right) = \frac{\dot{y}\left(0\right)}{\omega}\sin\left(\omega t\right) + \frac{\dot{x}\left(0\right)}{\omega}\left[\cos\left(\omega t\right) - 1\right]$$

將常數項全部移至左側，右側只留隨時間簡諧振盪的項目 [▶ 42:49](https://youtu.be/lyhZ5iFxaEc?t=2569)：

$$x\left(t\right) - \left[x\left(0\right) + \frac{\dot{y}\left(0\right)}{\omega}\right] = \frac{\dot{x}\left(0\right)}{\omega}\sin\left(\omega t\right) - \frac{\dot{y}\left(0\right)}{\omega}\cos\left(\omega t\right)$$
$$y\left(t\right) - \left[y\left(0\right) - \frac{\dot{x}\left(0\right)}{\omega}\right] = \frac{\dot{y}\left(0\right)}{\omega}\sin\left(\omega t\right) + \frac{\dot{x}\left(0\right)}{\omega}\cos\left(\omega t\right)$$

兩式平方相加消去時間 $t$（正負交叉項恰好消去，且 $\sin^2\left(\omega t\right) + \cos^2\left(\omega t\right) = 1$）：

$$\left\{x\left(t\right) - \left[x\left(0\right) + \frac{\dot{y}\left(0\right)}{\omega}\right]\right\}^2 + \left\{y\left(t\right) - \left[y\left(0\right) - \frac{\dot{x}\left(0\right)}{\omega}\right]\right\}^2 = \frac{\dot{x}\left(0\right)^2 + \dot{y}\left(0\right)^2}{\omega^2} = \frac{v_{\perp 0}^2}{\omega^2}$$

由此得出完整的運動軌跡：
- **$xy$ 平面投影**：以 $\left(x\left(0\right) + \frac{\dot{y}\left(0\right)}{\omega},\; y\left(0\right) - \frac{\dot{x}\left(0\right)}{\omega}\right)$ 為圓心（注意圓心**並非**初始位置！）的**等速率圓周運動**，迴旋半徑（cyclotron radius）為：
  $$R = \frac{v_{\perp 0}}{\left|\omega\right|} = \frac{m v_{\perp 0}}{\left|q\right| B}$$
- **三維空間合成軌跡**：結合沿 $z$ 軸的等速直線運動，形成**等螺距的螺旋線運動（helical motion）**。

---

## 5. 物理圖像與轉向判定（右手定則 vs. 複數表示法）

### 5.1 磁力線的橫向捕捉直觀

[▶ 50:42](https://youtu.be/lyhZ5iFxaEc?t=3042) 帶電粒子遇到外加磁場時，沿磁力線方向雖不受束縛，但垂直於磁力線的方向會被**磁力線捕捉**、繞其打圈。由 $R = \frac{m v_{\perp 0}}{\left|q\right| B}$ 可直觀檢驗其物理合理性：
- 外加磁場 $B$ 越強、或電量絕對值 $\left|q\right|$ 越大 $\implies$ 磁力捕捉越緊 $\implies$ 迴旋半徑 $R$ 越小；
- 橫向初始動量 $m v_{\perp 0}$ 越大 $\implies$ 粒子運動衝勁越強、越難被束縛 $\implies$ 迴旋半徑 $R$ 越大；
- $R$ 與 $q$ 的**正負號無關**（取了絕對值），但打圈**方向**取決於 $q$ 的正負號。

### 5.2 轉向判定（從 $+z$ 朝 $-z$ 看 $xy$ 平面，即 $\vec{B}$ 垂直黑板射出）

1. **方法一（高中右手定則）** [▶ 53:15](https://youtu.be/lyhZ5iFxaEc?t=3195)：
   直接用 $\vec{F} = q\left(\vec{v} \times \vec{B}\right)$ 判斷向心力偏向：
   - $q > 0$：**順時針**打圈；
   - $q < 0$：**反時針**打圈。

2. **方法二（大學物理：複數平面表示法）** [▶ 55:00](https://youtu.be/lyhZ5iFxaEc?t=3300)：
   - **第一步（座標原點平移至圓心）**：定義相對於圓心的座標
     $$\bar{x}\left(t\right) \equiv x\left(t\right) - \left[x\left(0\right) + \frac{\dot{y}\left(0\right)}{\omega}\right] = \frac{\dot{x}\left(0\right)}{\omega}\sin\left(\omega t\right) - \frac{\dot{y}\left(0\right)}{\omega}\cos\left(\omega t\right)$$
     $$\bar{y}\left(t\right) \equiv y\left(t\right) - \left[y\left(0\right) - \frac{\dot{x}\left(0\right)}{\omega}\right] = \frac{\dot{y}\left(0\right)}{\omega}\sin\left(\omega t\right) + \frac{\dot{x}\left(0\right)}{\omega}\cos\left(\omega t\right)$$
   - **第二步（構造複數位置 $\eta\left(t\right) \equiv \bar{x}\left(t\right) + i\,\bar{y}\left(t\right)$）** [▶ 57:41](https://youtu.be/lyhZ5iFxaEc?t=3461)：
     將實軸對應 $\bar{x}$、虛軸對應 $\bar{y}$，代入整理並提出因子 $i$：
     $$\begin{aligned} \eta\left(t\right) &= \frac{\dot{x}\left(0\right)}{\omega}\left[\sin\left(\omega t\right) + i\cos\left(\omega t\right)\right] - \frac{\dot{y}\left(0\right)}{\omega}\left[\cos\left(\omega t\right) - i\sin\left(\omega t\right)\right] \\ &= \frac{i\,\dot{x}\left(0\right)}{\omega}\left[\cos\left(\omega t\right) - i\sin\left(\omega t\right)\right] - \frac{\dot{y}\left(0\right)}{\omega}\left[\cos\left(\omega t\right) - i\sin\left(\omega t\right)\right] \\ &= \left[\frac{i\,\dot{x}\left(0\right) - \dot{y}\left(0\right)}{\omega}\right] e^{-i\omega t} = \eta\left(0\right) e^{-i\omega t} \end{aligned}$$
   - **直接由指數幅角讀出轉向** [▶ 1:01:26](https://youtu.be/lyhZ5iFxaEc?t=3686)：
     隨時間 $t$ 增加，$\eta\left(t\right)$ 的幅角變化量為 $-\omega t$：
     - 當 $q > 0$ 時，$\omega = \frac{qB}{m} > 0 \implies -\omega t$ 遞減 $\implies$ **順時針**旋轉；
     - 當 $q < 0$ 時，$\omega < 0 \implies -\omega t$ 遞增 $\implies$ **反時針**旋轉。
   - （講者補充：在此題用複數表示法看似「殺雞用牛刀」，但在後續更複雜的電磁問題中將發揮極大威力。）

---

## 本集重點小結

| 主題 | 核心公式 / 結論 | 關鍵要點 |
| :--- | :--- | :--- |
| 電流表達式修正 | $\vec{I} = I_v \vec{e}_v$（$I_v = \lambda\left|\vec{v}\right|$）；同理 $\vec{K}, \vec{J}$ | 避免電荷密度為負時出現向量絕對值等於負數之矛盾 |
| 「外加場」與近似 | 忽略回饋效應；低速忽略輻射阻尼力 | 忽略回饋導致表面動量不守恆；加速電荷嚴格上因電磁輻射會損失動能 |
| 均勻靜磁場運動解 | 沿 $\vec{B}$ 等速；垂直 $\vec{B}$ 等速率圓周，半徑 $R = \frac{m v_{\perp 0}}{\left|q\right| B}$ | 透過 $\dddot{x} = -\omega^2\dot{x}$ 去耦合；定積分下限 $\cos 0 = 1$ 不可漏 |
| 複數表示法判轉向 | $\eta\left(t\right) = \bar{x}\left(t\right) + i\,\bar{y}\left(t\right) = \eta\left(0\right) e^{-i\omega t}$（$\omega = \frac{qB}{m}$） | 俯視 $\vec{B}$ 射出平面：$q > 0$ 順時針、$q < 0$ 反時針 |
