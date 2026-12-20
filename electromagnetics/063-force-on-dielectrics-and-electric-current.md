---
course: 電磁學（二）（中興大學物理系）
episode: 63
lecture: 電磁學（二）5-2 介質的受力
date: 2021-03-25（YouTube 上傳日）
video: https://youtu.be/4_cwVGTE0zs
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §4.4.3–§4.4.4（pp. 199–204）、§5.1.1 & §5.1.3（pp. 210–213, 217–221）
---

# 第 63 集 · 電磁學（二）5-2：靜電勢能差彈簧模型、介質受力（第四章收尾）與第五章靜磁學電流引入 [▶ 影片](https://youtu.be/4_cwVGTE0zs)

← 上一集：[062（有介質存在時的靜電勢能）](062-electrostatic-energy-in-dielectrics.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[064（電流與磁力）](064-currents-and-magnetic-force.md) →

> **課程**：電磁學（二）（Electromagnetism II），國立中興大學物理學系 — 第 63 集
> **講者**：中興大學物理系教授（依第 52 集 `28:20` 字幕推定為林立教授，待確認，見第 1 集）
> **來源**：YouTube 錄影逐字稿（53:58，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §4.4.3–§5.1.3（SI 單位制）

---

## 本集概要

1. **有介質時靜電勢能 $U_2$ 與 $U_1$ 之差異與簡諧振子模型**：跳過課本冗長的例題 4.9，直接代入 $\vec{D} = \epsilon_0 \vec{E} + \vec{P}$ 得出 $U_2 - U_1 = \frac{1}{2}\int \vec{P}\cdot\vec{E}\,d\tau > 0$，並以一維簡諧振子（虎克彈簧）模型直觀證實該差值正是搬運自由電荷過程中順帶極化介質、拉開束縛正負電荷所儲存的彈性位能。
2. **介質的受力（平行板電容器範例，第四章收尾）**：指出平行板拉入絕緣介質板的水平吸引力**物理根源必為邊緣效應（fringing field）**；改採「全宇宙能量守恆＋準靜態虛擬做功」法，分別在**斷路（$Q$ 固定）**與**接電源（$\Delta V$ 固定，須計入電源做功 $\Delta V\,dQ$）**兩種虛擬過程下推得完全一致的吸引力 $F = \frac{1}{2}\left(\Delta V\right)^2 \frac{dC}{dx} = \frac{\epsilon_0 w}{2d}\left(1 - \epsilon_r\right)\left(\Delta V\right)^2 < 0$。
3. **進入第五章（真空背景靜磁學）總覽與大綱**：回顧電磁現象的經驗定律基礎、慣性參考系（實驗室／地面參考系）約定、靜電與靜磁之表面解耦與思考題，並揭示第五章教學藍圖（電流與受力 $\to$ 靜磁學五種理論說法與向量勢 $\vec{A}$ $\to$ 經典例題 $\to$ 連接條件與向量勢多極展開）。
4. **電流的三種幾何形態**：由電荷密度的維度擠壓類比引入**線電流 $\vec{I} = \lambda\vec{v}$** 與**面電流密度 $\vec{K} = \sigma\vec{v}$**（詳述為何須取垂直於 $\vec{v}$ 的無窮短線段 $\Delta\ell_\perp$ 定義強度，並提醒因電荷可正可負，電流與 $\vec{v}$ 為「平行」而非必為「正平行」），預告體電流密度 $\vec{J}$。

---

## 1. 靜電勢能 $U_2$ 與 $U_1$ 的差異：直接證明與彈簧模型

[▶ 00:00](https://youtu.be/4_cwVGTE0zs?t=0) 承接第 62 集推得的兩個靜電勢能表達式（對應 Griffiths §4.4.3，pp. 198–201）：
- $U_1 = \frac{\epsilon_0}{2}\int E^2\,d\tau$（**老天爺觀點**：不分自由電荷或束縛電荷，將全部電荷徹底打散後由無窮遠搬運組裝所需之功）；
- $U_2 = \frac{1}{2}\int \vec{D}\cdot\vec{E}\,d\tau$（**人類觀點**：未極化的絕緣介質已在定位，外界只搬運自由電荷 $\rho_f$ 所需之功）。

### 1.1 直接代數比較（免去課本 Example 4.9 冗長計算）

[▶ 01:34](https://youtu.be/4_cwVGTE0zs?t=94) 講者指出不需像課本 Example 4.9 那樣做繁雜積分，直接將定義式 $\vec{D} = \epsilon_0\vec{E} + \vec{P}$ 代入 $U_2$ 即可一目了然：

$$U_2 = \frac{1}{2}\int \left(\epsilon_0\vec{E} + \vec{P}\right)\cdot\vec{E}\,d\tau = \underbrace{\frac{\epsilon_0}{2}\int E^2\,d\tau}_{U_1} + \frac{1}{2}\int \vec{P}\cdot\vec{E}\,d\tau$$

- 在各向同性介質中，$\vec{P}$ 與 $\vec{E}_{\mathrm{total}}$ 同向（正平行）；在各向異性介質中兩者雖未必同向，但絕大多數情形夾角仍為銳角（$\vec{P}\cdot\vec{E} > 0$）。
- 因此差值項恆為正，一般而言 $U_2 > U_1$。

### 1.2 一維簡諧振子模型的物理解釋

[▶ 03:05](https://youtu.be/4_cwVGTE0zs?t=185) 為何 $U_2$ 比 $U_1$ 多出 $\frac{1}{2}\int \vec{P}\cdot\vec{E}\,d\tau$？因為搬運自由電荷的過程中，順帶將介質極化、把原本重合的正負束縛電荷拉開，也做了功：

1. 將每個分子模擬為一維簡諧振子：正負電荷 $+q$、$-q$ 之間由一遵循虎克定律、彈性係數為 $k$、原長為 $0$ 的彈簧相連。
2. 在外加電場 $E$ 作用下，正負電荷被拉開距離 $\ell$ 達到靜力平衡：
   $$k\ell = q E$$
3. 此時儲存在單一彈簧中的彈性勢能為：
   $$u_{\text{彈}} = \frac{1}{2}k\ell^2 = \frac{1}{2}\left(k\ell\right)\ell = \frac{1}{2}\left(q E\right)\ell = \frac{1}{2}\left(q\ell\right) E = \frac{1}{2} p E$$
   其中 $p = q\ell$ 為感應電偶極矩大小。
4. 由於 $\vec{P}$ 是單位體積內的電偶極矩總和，空間中各點單位體積儲存的極化彈性能即為 $\frac{1}{2}\vec{P}\cdot\vec{E}$，全空間積分即得：
   $$U_2 - U_1 = \frac{1}{2}\int \vec{P}\cdot\vec{E}\,d\tau$$
   完美驗證了課本「$U_2$ 包含拉開介質分子彈簧之極化功，而 $U_1$ 未包含」的物理詮釋。

---

## 2. 介質的受力：平行板電容器範例

[▶ 05:39](https://youtu.be/4_cwVGTE0zs?t=339) 對應 Griffiths §4.4.4（pp. 202–204，Figs. 4.30–4.31）。

### 2.1 幾何設定與邊緣效應的關鍵角色

- 平行板電容器：極板寬度 $w$、長度 $\ell$（面積 $w\ell$）、板間距 $d$，且滿足 $\sqrt{w\ell} \gg d$；上板帶自由電荷 $+Q$，下板帶 $-Q$。
- 一塊尺寸為 $w \times \ell \times d$、相對電容率為 $\epsilon_r$ 的**線性、均勻、各向同性**絕緣介質板，部分插入電容器內（設向右為 $+x$ 軸，介質板露出板外之長度為 $x$，板內重疊長度為 $\ell - x$）。
- **物理起源辨析** [▶ 07:14](https://youtu.be/4_cwVGTE0zs?t=434)：
  - 極板上的自由電荷 $\pm Q$ 將介質板上表面極化出負束縛電荷、下表面極化出正束縛電荷。
  - 若**完全忽略邊緣效應（fringing field）**，板間電場處處嚴格垂直於極板，作用在束縛電荷上的靜電力只有垂直分量、**完全沒有水平分量**！
  - 然而實驗明確觀察到介質板受到水平拉力被吸進電容器。這說明水平吸引力的**真正物理來源必為邊緣效應**！
  - 由於直接計算邊緣電場過於困難，我們改採**全宇宙能量守恆定律**間接求力：當介質板仍相當深入板間且 $\sqrt{w\ell} \gg d$ 時，可忽略邊緣效應來計算總電容 $C\left(x\right)$（邊緣區場能於微位移 $dx$ 中幾乎不變）。

### 2.2 部分插入介質時之電容 $C\left(x\right)$

[▶ 12:59](https://youtu.be/4_cwVGTE0zs?t=779) 將板間區域視為「長度 $x$ 的真空電容器」與「長度 $\ell - x$ 的介質電容器」兩者**並聯**，總電容為兩者之和：

$$C\left(x\right) = \frac{\epsilon_0 w x}{d} + \frac{\epsilon_0 \epsilon_r w \left(\ell - x\right)}{d} = \frac{\epsilon_0 w}{d}\left[\epsilon_r \ell + \left(1 - \epsilon_r\right) x\right]$$

對 $x$ 微分得：
$$\frac{dC}{dx} = \frac{\epsilon_0 w}{d}\left(1 - \epsilon_r\right) = -\frac{\epsilon_0 \chi_e w}{d} < 0$$

### 2.3 虛擬做功法（一）：斷路情形（$Q$ 固定）

[▶ 10:53](https://youtu.be/4_cwVGTE0zs?t=653) [▶ 14:00](https://youtu.be/4_cwVGTE0zs?t=840)

1. **界定系統與外界**：
   - **系統** $=$ 上下平行板 $+$ 板上的自由電荷 $\pm Q$ $+$ 介質板及其束縛電荷。
   - **外界** $=$ 向 $+x$ 方向緩慢拉動介質板的人手，施力 $F_{\text{外}}$。
2. **準靜態虛擬過程**：令 $F_{\text{外}} = -F$（其中 $F$ 為系統內靜電力作用於介質板之水平分量），使移動過程動能變化 $\Delta K = 0$。由全宇宙能量守恆，外界微功等於系統勢能增量：
   $$dW_{\text{外}} = F_{\text{外}}\,dx = dU \implies F = -F_{\text{外}} = -\frac{dU}{dx}$$
3. **以常數 $Q$ 表示勢能並微分**：
   斷路時極板電量 $Q$ 保持常數，故應將 $U = \frac{1}{2}C\left(\Delta V\right)^2$ 改寫為 $U = \frac{Q^2}{2 C\left(x\right)}$ 再對 $x$ 微分：
   $$F = -\frac{d}{dx}\left(\frac{Q^2}{2 C\left(x\right)}\right) = +\frac{Q^2}{2 C^2}\frac{dC}{dx} = \frac{1}{2}\left(\Delta V\right)^2 \frac{dC}{dx}$$
   代入 $\frac{dC}{dx}$ 得：
   $$F = \frac{\epsilon_0 w}{2d}\left(1 - \epsilon_r\right)\left(\Delta V\right)^2 < 0$$
   因 $\epsilon_r > 1$，故 $1 - \epsilon_r < 0 \implies F < 0$（指向 $-x$ 方向），證實電容器確實將絕緣介質**往內吸引**。

### 2.4 虛擬做功法（二）：接上電源情形（$\Delta V$ 固定）

[▶ 18:15](https://youtu.be/4_cwVGTE0zs?t=1095) 若將上下平行板接於恆壓電源（維持電壓 $\Delta V$ 不變）：

1. **界定外界**：此時**人手**與**電源**皆屬外界！拉動介質板微位移 $dx$ 時，電容變化導致電量變化 $dQ$，電源對系統做功 $\Delta V\,dQ$，不可遺漏。
2. **全宇宙能量守恆**：
   $$dW_{\text{外}} = F_{\text{外}}\,dx + \Delta V\,dQ = dU \implies F_{\text{外}} = \frac{dU}{dx} - \Delta V\frac{dQ}{dx}$$
3. **利用 $Q = C\Delta V$（$\Delta V$ 為常數）計算**：
   （「電容器是電桶，如同水桶裝水，裝電量 $Q$ 等於底面積 $C$ 乘以高度 $\Delta V$」）
   $$U = \frac{1}{2}C\left(\Delta V\right)^2 \implies \frac{dU}{dx} = \frac{1}{2}\left(\Delta V\right)^2 \frac{dC}{dx}, \qquad \frac{dQ}{dx} = \Delta V \frac{dC}{dx}$$
   代入得：
   $$F_{\text{外}} = \frac{1}{2}\left(\Delta V\right)^2 \frac{dC}{dx} - \left(\Delta V\right)^2 \frac{dC}{dx} = -\frac{1}{2}\left(\Delta V\right)^2 \frac{dC}{dx}$$
   因此介質所受靜電力為：
   $$F = -F_{\text{外}} = +\frac{1}{2}\left(\Delta V\right)^2 \frac{dC}{dx} = \frac{\epsilon_0 w}{2d}\left(1 - \epsilon_r\right)\left(\Delta V\right)^2 < 0$$
- **結論**：兩種不同虛擬過程算出的受力大小與方向**完全一致**——這也是物理一致性所必然要求的結果（介質當下所受之力只取決於該瞬間的電荷與場分布，與外界採用何種虛擬拉動方式無關）。

至此，課本**第四章（物質中的電場／介質靜電學）全部結束**。

---

## 3. 第五章導論：真空背景下的靜磁學

[▶ 22:28](https://youtu.be/4_cwVGTE0zs?t=1348) 正式進入課本第五章（真空背景靜磁學，第六章再討論物質中的磁場）。

### 3.1 電磁現象的經驗基礎與源—場關係

[▶ 23:57](https://youtu.be/4_cwVGTE0zs?t=1437) 電磁現象歸根結柢是兩件事：（1）**源如何產生場**（由四條馬克士威方程式描述）；（2）**場如何施力於源**並改變源的分布。這一切皆為**實驗表明的經驗定律**，非純理論推導所能憑空得出。

相對於某個選定的**慣性參考系（inertial reference frame）**：

| 點電荷運動狀態（相對慣性系） | 產生的場 | 感受到的力 |
| :--- | :--- | :--- |
| **相對靜止** | 僅產生靜電場 $\vec{E}$ | 僅受靜電力 |
| **相對等速運動**（無電磁輻射） | 同時產生電場 $\vec{E}$ 與磁場 $\vec{B}$ | 同時受電力與磁力（因電荷流動即構成**電流**） |
| **相對加速運動**（有電磁輻射） | 同時產生電場 $\vec{E}$ 與磁場 $\vec{B}$ | 同時受電力與磁力 |

- **靜電與靜磁之表面解耦與思考題** [▶ 26:30](https://youtu.be/4_cwVGTE0zs?t=1590)：靜電學與靜磁學皆為馬克士威方程式的特例。從法拉第定律可知，靜電與靜磁情況「要麼同時存在，要麼同時不存在」。表面上看，在靜場下電與磁一刀切開、各不相干——講者留給學生深思：**在靜場情況下，電與磁果真完全斷開、毫無關聯嗎？**
- **參考系約定** [▶ 29:05](https://youtu.be/4_cwVGTE0zs?t=1745)：本系列課程（電磁學一、二、三）始終停留在**單一固定的慣性參考系**中討論問題，不涉及慣性系之間的座標變換（留待狹義相對論課程）。通常取**地面參考系／實驗室參考系**（在局部電磁實驗尺度下，地球自轉與公轉造成的非慣性效應可忽略）。

### 3.2 第五章教學內容大綱

[▶ 32:12](https://youtu.be/4_cwVGTE0zs?t=1932)

1. **電流與磁力**：三種電流（線、面、體）及其受力、兩個重要例題、以及「磁力不做功，那究竟是誰在做功？」之探討。
2. **靜磁學的理論基礎（五種說法）**：類比靜電學（整個電磁理論皆具線性，可線性疊加），一口氣講完五種等價表述；其中第四、五種說法引入輔助場——**磁向量勢（vector potential）** $\vec{A}$。因 $\vec{A}$ 是向量場而非純量場，且頻繁出現向量外積，靜磁學數學結構比靜電學更繁複。
3. **經典例題**：含三個計算較繁重的經典題——甜甜圈形狀螺線管（toroidal solenoid）、平面封閉迴路電流於任意點之磁場、均勻帶電正圓球殼繞對稱軸等速轉動所產生之靜磁場。
4. **交界面連接條件與多極展開**：靜磁場在界面上的連接條件，以及輔助場向量勢 $\vec{A}$ 的多極展開式。

---

## 4. 電流的三種幾何形態：線電流與面電流

[▶ 38:22](https://youtu.be/4_cwVGTE0zs?t=2302) 對應 Griffiths §5.1.3（pp. 217–221）。

### 4.1 由電荷密度維度擠壓類比三種電流

回顧靜電學的三種電荷密度（體 $\rho$、面 $\sigma$、線 $\lambda$）：將微小長方體沿高度方向壓縮至 $0^+$（保持電荷不外漏）得無體積的曲面（$\rho$ 發散，改用 $\sigma$）；再沿另一邊壓縮至 $0^+$ 得無面積的線段（$\rho, \sigma$ 皆發散，改用 $\lambda$）。

當上述電荷相對於慣性系開始流動（瞬時速度 $\vec{v}$），依幾何形態對應出三種電流：
- **線電流（line current）** $\vec{I}$：電荷沿某曲線流動；
- **面電流（surface current）** $\vec{K}$：電荷沿某曲面流動；
- **體電流（volume current）** $\vec{J}$：電荷在某三維區域中流動。

### 4.2 線電流 $\vec{I}$

[▶ 42:08](https://youtu.be/4_cwVGTE0zs?t=2528)

- **方向**：嚴格而言電流是**向量**，其方向與流動電荷之瞬時速度 $\vec{v}$ **平行**（正電荷流動同向，負電荷流動反向；講者於 [▶ 47:15](https://youtu.be/4_cwVGTE0zs?t=2835) 特別更正先前口誤的「正平行」，因 $\lambda$、$\sigma$ 可能為負）。
- **強度定義**：每單位時段內，沿 $\vec{v}$ 方向通過曲線上某特定點的總淨電量。
- **推導** [▶ 44:38](https://youtu.be/4_cwVGTE0zs?t=2678)：
  在極短時段 $\Delta t$ 內，長度為 $\left|\vec{v}\right|\Delta t$ 區段內的電荷皆會通過該點，總電量為 $\Delta q = \lambda \left|\vec{v}\right|\Delta t$。除以 $\Delta t$ 得強度 $\left|\vec{I}\right| = \left|\lambda\right|\left|\vec{v}\right|$，合併方向即得：
  $$\vec{I} = \lambda \vec{v}$$

### 4.3 面電流密度 $\vec{K}$

[▶ 46:15](https://youtu.be/4_cwVGTE0zs?t=2775)

- **方向**：與該處面電荷瞬時流動速度 $\vec{v}$ 平行（$\sigma > 0$ 同向，$\sigma < 0$ 反向）。
- **強度定義** [▶ 49:25](https://youtu.be/4_cwVGTE0zs?t=2965)：
  每單位時段內、沿 $\vec{v}$ 方向通過一段**與 $\vec{v}$ 垂直且長度無窮短的線段 $\Delta\ell_\perp$** 之「每單位線段長度」的總淨電量。
  - **為何線段必須無窮短？** 因為曲面上不同位置的電荷流動方向 $\vec{v}$ 可以處處不同；一條有限長的直線段無法處處與 $\vec{v}$ 垂直，唯有沿正交曲線在每一點取無窮短線段 $\Delta\ell_\perp$ 才能與該處的 $\vec{v}$ 嚴格垂直。
- **推導** [▶ 51:59](https://youtu.be/4_cwVGTE0zs?t=3119)：
  在時段 $\Delta t$ 內，流過寬度為 $\Delta\ell_\perp$ 之線段的電荷來自面積為 $\left(\left|\vec{v}\right|\Delta t\right)\Delta\ell_\perp$ 的微面元，總淨電量為：
  $$\Delta q = \sigma \left(\left|\vec{v}\right|\Delta t\right)\Delta\ell_\perp$$
  除以 $\Delta t$ 與 $\Delta\ell_\perp$，並納入方向即得：
  $$\vec{K} = \sigma \vec{v}$$

### 4.4 體電流密度 $\vec{J}$（預告）

[▶ 53:32](https://youtu.be/4_cwVGTE0zs?t=3212) 講者請學生「舉二反一」類推體電流密度 $\vec{J}$ 的定義與表達式（將於第 64 集繼續講解）。

> 以下**不是逐字稿內容**，是依 Griffiths §5.1.3 Eq. (5.25)（p. 220）補記的對應形式：$\vec{J} = \rho\vec{v}$（每單位時間通過與 $\vec{v}$ 垂直之單位截面積的淨電量）。

---

## 本集重點小結

| 主題 | 核心公式 / 結論 | 關鍵要點 |
| :--- | :--- | :--- |
| 靜電勢能差 | $U_2 - U_1 = \frac{1}{2}\int \vec{P}\cdot\vec{E}\,d\tau > 0$ | 一維彈簧模型 $\frac{1}{2}k\ell^2 = \frac{1}{2}p E$ 驗證為極化介質之彈性能 |
| 介質板受力 | $F = \frac{1}{2}\left(\Delta V\right)^2 \frac{dC}{dx} = \frac{\epsilon_0 w}{2d}\left(1 - \epsilon_r\right)\left(\Delta V\right)^2 < 0$ | 物理根源為邊緣效應；斷路（固定 $Q$）與接電源（固定 $\Delta V$，含 $\Delta V\,dQ$）結果完全相同 |
| 第五章靜磁學 | 單一慣性系（地面／實驗室系）；經驗定律 | 靜止電荷僅產／受電場；運動電荷（電流）同時產／受電場與磁場 |
| 線電流與面電流 | $\vec{I} = \lambda\vec{v}$，$\vec{K} = \sigma\vec{v}$ | 方向與 $\vec{v}$ 平行（負電荷反向）；$\vec{K}$ 須以垂直 $\vec{v}$ 的無窮短線段 $\Delta\ell_\perp$ 定義 |
