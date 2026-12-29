---
course: 理論力學（一）（中興大學物理系，林立）
episode: 13
lecture: 4-3（看待勢能的正確觀點）
date: —
video: https://youtu.be/LwyoELSGcjI
notes: 課本 `Thornton & Marion` Ch. 2 §2.5 (pp. 78–81) 與 Ch. 9 §9.5 (pp. 339–343)；本集為林立教授紅筆強調之核心觀念專講
---

# 第 13 集 · 4-3：如何正確看待勢能——系統共同擁有、牛頓第三律與嚴格能量守恆 [▶ 影片](https://youtu.be/LwyoELSGcjI)

← 上一集：[12 一維保守力、折返點與平衡點](12-one-dimensional-conservative-force-and-equilibrium.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[14](14-systems-of-particles-momentum-and-kinetic-energy.md) →

> **課程**：理論力學（一）（Classical Mechanics I），國立中興大學物理系 — 第 13 集
> **講者**：林立教授
> **來源**：YouTube 錄影逐字稿（45:59，whisper large-v3-turbo）＋ 黑板影格核對 ＋ 課本 `Thornton & Marion`（5th ed.）§§2.5, 9.5
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課堂討論】` 講者問、學生答
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「勢能」聽成「適能／是能／性能／弒能」、「施力者」聽成「失利者」、「受力者」聽成「受利者」、「鉛直」聽成「牽直」、「質點」聽成「指點／值點」、「$\mathrm{KE}$」聽成「K1」、「連鎖律」聽成「連鎖率」、「梯度／負梯度」聽成「提度／T度／附體度」、「算符」聽成「算幅」、「功動能定理」聽成「功能定理／功能定律」、「時變率」聽成「實變率」、「聞一知十（顏淵）」聽成「文藝之實（言淵）」、「爾雅《釋詁》」聽成「爾雅的事故」、「《江南逢李龜年》／岐王／崔九」聽成「江南馮李歸年／齊王／催酒」。以下正文皆已依黑板影格還原，不再逐處標註。另外 `15:00–15:52` 為麥克風短暫無聲後重講段落，`35:36–36:05` 為擦黑板空檔雜訊，略過。

> 這一集是老師在開學海報上以紅筆特別圈出的核心觀念課：**勢能絕不能看成單單屬於受保守力作用的單一粒子，而必須視為「受力者與施力者」所組成之系統「共同擁有、不可拆分」的能量**。老師以地表自由落體（粒子 $m$＋地球 $M$）出發，先透過動量守恆解釋為何中學把地球動能忽略掉的 $\frac{1}{2}m\left|\vec{v}\right|^2 + mgh = \text{常數}$ 只是「誤差極小的近似」；接著從多變數連鎖律嚴格展開 $\frac{d}{dt}U_{mM}\left(\vec{r}, \vec{R}\right)$，展示如何從**空間平移不變性**推導出牛頓第三運動定律（解釋為何老師不強調牛三律）並由兩物體各自的功動能定理完成嚴格的總能量守恆證明；最後回頭揪出上一集一維單粒子推導中「漏掉施力者座標 $X$」的隱蔽疏忽並重新修正。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 核心底牌：勢能屬於整個系統共同擁有](#1-核心底牌勢能屬於整個系統共同擁有)
- [2. 地表自由落體剖析：為何高中公式只是「近似正確」？](#2-地表自由落體剖析為何高中公式只是近似正確)
  - [2.1 真正守恆的系統總能量](#21-真正守恆的系統總能量)
  - [2.2 由動量守恆解釋地球動能為何可忽略](#22-由動量守恆解釋地球動能為何可忽略)
- [3. 二體系統的嚴格推導：連鎖律、空間平移不變與牛頓第三律](#3-二體系統的嚴格推導連鎖律空間平移不變與牛頓第三律)
  - [3.1 勢能全微分與雙梯度記號](#31-勢能全微分與雙梯度記號)
  - [3.2 空間平移不變性推導牛頓第三運動定律](#32-空間平移不變性推導牛頓第三運動定律)
  - [3.3 結合功動能定理證得總能量守恆](#33-結合功動能定理證得總能量守恆)
- [4. 回顧修正：上一集一維單粒子推導漏掉了什麼？](#4-回顧修正上一集一維單粒子推導漏掉了什麼)
- [5. 課末閒談：「落花時節又逢君」的「落」字考據](#5-課末閒談落花時節又逢君的落字考據)
- [6. 一頁速查表](#6-一頁速查表)
- [7. 與後續集數的連結](#7-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本（Thornton & Marion 5th ed.） |
|---|---|---|
| 亮出核心結論：勢能為系統共同擁有、不可拆分 | [▶ 00:00](https://youtu.be/LwyoELSGcjI?t=0) | 【口頭】核心觀念專講 |
| 地表自由落體：$m$＋地球 $M$ 與地球動能可忽略之證明 | [▶ 03:06](https://youtu.be/LwyoELSGcjI?t=186) | 課堂系統論證 |
| $\frac{d}{dt}U_{mM}\left(\vec{r}, \vec{R}\right)$ 連鎖律展開與 $\vec{F}_{mM}, \vec{F}_{Mm}$ | [▶ 15:53](https://youtu.be/LwyoELSGcjI?t=953) | §9.5 Eqs. (9.44)–(9.47) (pp. 341–342) 兩體特例 |
| 空間平移不變 $\Rightarrow U\left(\vec{r} - \vec{R}\right) \Rightarrow$ 牛頓第三律 | [▶ 23:34](https://youtu.be/LwyoELSGcjI?t=1414) | 【口頭】對稱性觀點 |
| 嚴格能量守恆與回頭修正第 11–12 集一維推導 | [▶ 27:41](https://youtu.be/LwyoELSGcjI?t=1661) | 承接第 11–12 集（4-1、4-2） |
| 課末國文小插曲：杜甫「落花時節又逢君」 | [▶ 41:55](https://youtu.be/LwyoELSGcjI?t=2515) | 【口頭】課堂餘興 |

---

## 1. 核心底牌：勢能屬於整個系統共同擁有

[▶ 00:00](https://youtu.be/LwyoELSGcjI?t=0)

老師一開場直接亮出正確觀念的底牌：

> 1. 保守力所對應的勢能，**絕對不可以**看成單單屬於受到保守力作用的那個粒子的能量。
> 2. 正確觀念是：勢能屬於「**受到保守力作用的粒子**」與「**發出該保守力的施力者**」合組成之**系統所共同擁有**的能量。
> 3. 「共同擁有」意味著**不可拆開**——既不能一人分一半，也不能按質量比例瓜分（老師戲稱「不准離婚」）。

進一步反思「施力者」與「受力者」的稱呼（[▶ 02:04](https://youtu.be/LwyoELSGcjI?t=124)）：依作用力與反作用力，施力者對粒子施予保守力時，粒子同時也對施力者施予大小相等、方向相反的保守力——因此兩者**互為施力者與受力者**，嚴格來講連區分誰是受力者、誰是施力者都不夠對稱。

---

## 2. 地表自由落體剖析：為何高中公式只是「近似正確」？

[▶ 03:06](https://youtu.be/LwyoELSGcjI?t=186)

### 2.1 真正守恆的系統總能量

高中物理處理地表附近自由落體、上拋、斜拋（忽略空氣阻力）或光滑固定斜面滑落時，大家習慣寫下：

$$
\frac{1}{2}m\left|\vec{v}\right|^2 + mgh = \text{守恆量}
$$

這很容易讓人誤以為 $mgh$ 是單獨屬於質量 $m$ 的粒子的能量。然而，重力的來源是地球與質點之間的萬有引力（相互吸引）；當質點鉛直落下時，地球同時也受到質點向上的萬有引力，會微微向上移動一點點！

因此，嚴格來說應把「**質點 $m$ ＋ 地球 $M$**」視為一個近似孤立的兩體系統，其真正守恆的總能量包含**三項**（[▶ 08:16](https://youtu.be/LwyoELSGcjI?t=496)）：

$$
\mathrm{KE}_m + \mathrm{KE}_{\text{地}} + U_{mM} = \frac{1}{2}m\left|\dot{\vec{r}}\right|^2 + \frac{1}{2}M\left|\dot{\vec{R}}\right|^2 + U_{mM} = \text{守恆量}
$$

其中 $U_{mM}$ 是質點與地球共同擁有的萬有引力勢能。

### 2.2 由動量守恆解釋地球動能為何可忽略

[▶ 10:28](https://youtu.be/LwyoELSGcjI?t=628)

既然高中公式嚴格上少了地球動能項 $\frac{1}{2}M\left|\dot{\vec{R}}\right|^2$，為何高中算出來的答案幾乎完全符合實驗觀測？

將「質點 $m$ ＋ 地球 $M$」視為孤立系統，則同時滿足**總動量守恆**。設初始總動量為 $\vec{0}$：

$$
\vec{p}_m + \vec{p}_M = \vec{0} \quad\Longrightarrow\quad \vec{p}_M = -\vec{p}_m \quad\Longrightarrow\quad \left|\vec{p}_M\right| = \left|\vec{p}_m\right|
$$

由動能與動量關係 $\mathrm{KE} = \frac{\left|\vec{p}\right|^2}{2\text{質量}}$，兩者動量大小相等，因此動能與質量成反比：

$$
\frac{\mathrm{KE}_{\text{地}}}{\mathrm{KE}_m} = \frac{\left|\vec{p}_M\right|^2 / \left(2M\right)}{\left|\vec{p}_m\right|^2 / \left(2m\right)} = \frac{m}{M} \ll 1
$$

因為地球質量 $M \gg m$，地球動能 $\mathrm{KE}_{\text{地}}$ 時時刻刻都極端微小，其變化量亦小到完全可忽略！於是嚴格守恆式退化為誤差可忽略的近似式：

$$
\frac{1}{2}m\left|\dot{\vec{r}}\right|^2 + U_{mM} \approx \text{守恆量} \quad\text{（近地表近似為 } \frac{1}{2}m\left|\vec{v}\right|^2 + mgh\text{）}
$$

【口頭】掌握正確觀念後，計算時照樣放心使用近似公式，但心裡絕不會再被誤導以為 $mgh$ 是質點 $m$ 獨自擁有的能量。

---

## 3. 二體系統的嚴格推導：連鎖律、空間平移不變與牛頓第三律

[▶ 15:53](https://youtu.be/LwyoELSGcjI?t=953)

### 3.1 勢能全微分與雙梯度記號

設質點 $m$ 的位置向量為 $\vec{r}\left(t\right) = \left(x, y, z\right)$，地球 $M$ 的位置向量為 $\vec{R}\left(t\right) = \left(X, Y, Z\right)$。兩者共同擁有的保守勢能函數同時依賴兩者的位置（且不顯含時間 $t$）：

$$
U_{mM} = U_{mM}\left(\vec{r}, \vec{R}\right) = U_{mM}\left(x, y, z, X, Y, Z\right)
$$

對時間 $t$ 取全微分，依六元函數的連鎖律（[▶ 17:55](https://youtu.be/LwyoELSGcjI?t=1075)）：

$$
\begin{aligned}
\frac{dU_{mM}}{dt}
&= \left(\dot{x}\frac{\partial U}{\partial x} + \dot{y}\frac{\partial U}{\partial y} + \dot{z}\frac{\partial U}{\partial z}\right) + \left(\dot{X}\frac{\partial U}{\partial X} + \dot{Y}\frac{\partial U}{\partial Y} + \dot{Z}\frac{\partial U}{\partial Z}\right) \\
&= \dot{\vec{r}} \cdot \vec{\nabla}_{\vec{r}} U + \dot{\vec{R}} \cdot \vec{\nabla}_{\vec{R}} U
\end{aligned}
$$

其中：
- $\vec{\nabla}_{\vec{r}} \equiv \vec{e}_x\frac{\partial}{\partial x} + \vec{e}_y\frac{\partial}{\partial y} + \vec{e}_z\frac{\partial}{\partial z}$：對**質點 $m$ 的座標**取梯度；
- $\vec{\nabla}_{\vec{R}} \equiv \vec{e}_x\frac{\partial}{\partial X} + \vec{e}_y\frac{\partial}{\partial Y} + \vec{e}_z\frac{\partial}{\partial Z}$：對**地球 $M$ 的座標**取梯度。

**力與負梯度的對應法則**（[▶ 20:27](https://youtu.be/LwyoELSGcjI?t=1227)，足標約定由右往左讀）：
> 要求某個受力者所受到的保守力，就是把系統共同勢能 $U_{mM}$ **針對該受力者自身的位置座標**取負梯度！

$$
\vec{F}_{mM} = -\vec{\nabla}_{\vec{r}} U_{mM} \quad\text{（}M\text{ 作用在 }m\text{ 上）}, \qquad
\vec{F}_{Mm} = -\vec{\nabla}_{\vec{R}} U_{mM} \quad\text{（}m\text{ 作用在 }M\text{ 上）}
$$

代入連鎖律展開式，立即化簡為：

$$
\frac{dU_{mM}}{dt} = -\dot{\vec{r}} \cdot \vec{F}_{mM} - \dot{\vec{R}} \cdot \vec{F}_{Mm}
$$

### 3.2 空間平移不變性推導牛頓第三運動定律

[▶ 23:34](https://youtu.be/LwyoELSGcjI?t=1414)

我們怎麼從勢能出發證明 $\vec{F}_{mM}$ 與 $\vec{F}_{Mm}$ 大小相等、方向相反？

運用第 08 集提過的**空間平移不變性（空間均勻性）**：若把整個系統（$m$ 與 $M$）同時平移同一向量 $\vec{a}$，相互作用勢能不應改變，即 $U_{mM}\left(\vec{r} + \vec{a}, \vec{R} + \vec{a}\right) = U_{mM}\left(\vec{r}, \vec{R}\right)$。這意味著 $\vec{r}$ 與 $\vec{R}$ **只能以相減的相對位置 $\vec{r} - \vec{R}$ 形式出現**：

$$
U_{mM}\left(\vec{r}, \vec{R}\right) = U_{mM}\left(\vec{r} - \vec{R}\right)
$$

令 $\vec{u} \equiv \vec{r} - \vec{R}$，依連鎖律 $\vec{\nabla}_{\vec{r}} U = +\vec{\nabla}_{\vec{u}} U$、$\vec{\nabla}_{\vec{R}} U = -\vec{\nabla}_{\vec{u}} U$，立刻推得：

$$
\vec{F}_{Mm} = -\vec{\nabla}_{\vec{R}} U_{mM}\left(\vec{r} - \vec{R}\right) = +\vec{\nabla}_{\vec{r}} U_{mM}\left(\vec{r} - \vec{R}\right) = -\vec{F}_{mM}
$$

這正是本系統的**牛頓第三運動定律**（作用力與反作用力大小相等、方向相反）！

> 【口頭】**為何老師開章講牛頓力學時跳過了第三定律？**（[▶ 25:06](https://youtu.be/LwyoELSGcjI?t=1506)）從邏輯基礎來看，層級順序是：
> $$\text{空間平移不變性（最基本）} \;\Longrightarrow\; \text{孤立系統動量守恆} \;\Longrightarrow\; \text{牛頓第三運動定律}$$
> 牛三律是可以被更基本的空間平移對稱性推導出來的次級結論，因此物理系學生應直接抓住最根本的對稱性原理。

### 3.3 結合功動能定理證得總能量守恆

[▶ 27:41](https://youtu.be/LwyoELSGcjI?t=1661)

將 $\frac{dU_{mM}}{dt} = -\dot{\vec{r}}\cdot\vec{F}_{mM} - \dot{\vec{R}}\cdot\vec{F}_{Mm}$ 代入系統總能量的時間微分：

$$
\frac{d}{dt}\left(\mathrm{KE}_m + \mathrm{KE}_{\text{地}} + U_{mM}\right)
= \underbrace{\left(\frac{d\mathrm{KE}_m}{dt} - \dot{\vec{r}}\cdot\vec{F}_{mM}\right)}_{= 0}
+ \underbrace{\left(\frac{d\mathrm{KE}_{\text{地}}}{dt} - \dot{\vec{R}}\cdot\vec{F}_{Mm}\right)}_{= 0}
= 0
$$

- 第一組括號為零：質點 $m$ 的功動能定理（動能時變率 $=$ 所受保守力的功率 $\dot{\vec{r}}\cdot\vec{F}_{mM}$）；
- 第二組括號為零：地球 $M$ 的功動能定理（動能時變率 $=$ 所受保守力的功率 $\dot{\vec{R}}\cdot\vec{F}_{Mm}$）。

兩組各自為零，總和嚴格等於零，完整證實了孤立二體系統的能量守恆。

---

## 4. 回顧修正：上一集一維單粒子推導漏掉了什麼？

[▶ 30:53](https://youtu.be/LwyoELSGcjI?t=1853)

有了正確觀念後，回頭檢視第 11–12 集對一維保守力 $m\ddot{x} = -\frac{d}{dx}U\left(x\right)$ 同乘 $\dot{x}$ 推出 $\frac{d}{dt}\left(\frac{1}{2}m\dot{x}^2 + U\left(x\right)\right) = 0$ 的過程——**當初在哪一步犯了隱蔽的疏忽？**

**疏忽所在**（[▶ 36:06](https://youtu.be/LwyoELSGcjI?t=2166)）：
- 勢能並非只有質點 $m$ 的單變數函數 $U\left(x\right)$，而是同時依賴施力者（質量 $M$，座標 $X$）的雙變數函數 $U_{mM}\left(x, X\right)$（依空間平移不變性更具體為 $U_{mM}\left(x - X\right)$）；
- 因此對質點 $m$ 寫下的牛頓第二定律應為偏微分 $m\ddot{x} = -\frac{\partial}{\partial x}U\left(x, X\right)$，兩邊同乘 $\dot{x}$ 得：

$$
\frac{d}{dt}\left(\frac{1}{2}m\dot{x}^2\right) = m\dot{x}\ddot{x} = -\dot{x}\frac{\partial}{\partial x}U\left(x, X\right)
$$

此時 $-\dot{x}\frac{\partial U}{\partial x}$ **並不等於** $-\frac{dU}{dt}$！正確的二元連鎖律為：

$$
\frac{d}{dt}U\left(x, X\right) = \dot{x}\frac{\partial U}{\partial x} + \dot{X}\frac{\partial U}{\partial X}
\quad\Longrightarrow\quad
-\dot{x}\frac{\partial U}{\partial x} = -\frac{d}{dt}U\left(x, X\right) + \dot{X}\frac{\partial U}{\partial X}
$$

認出第二項裡 $\frac{\partial U}{\partial X} = -F_{Mm}$（質點 $m$ 作用在施力者 $M$ 上的保守力，差一負號），再代入施力者 $M$ 的功動能定理 $\dot{X} F_{Mm} = \frac{d}{dt}\left(\frac{1}{2}M\dot{X}^2\right)$（[▶ 38:13](https://youtu.be/LwyoELSGcjI?t=2293)）：

$$
\begin{aligned}
\frac{d}{dt}\left(\frac{1}{2}m\dot{x}^2\right)
&= -\frac{d}{dt}U\left(x, X\right) - \dot{X} F_{Mm} \\
&= -\frac{d}{dt}U\left(x, X\right) - \frac{d}{dt}\left(\frac{1}{2}M\dot{X}^2\right)
\end{aligned}
$$

把右邊兩項移到左邊合併，立即復原**完全嚴格的兩體總能量守恆定律**：

$$
\frac{d}{dt}\left(\frac{1}{2}m\dot{x}^2 + \frac{1}{2}M\dot{X}^2 + U_{mM}\right) = 0
$$

唯有當 $M \to \infty$（施力者固定不動，$\dot{X} = 0$）時，才退化回上一集的單粒子近似式。

> 【課本補充】`Thornton & Marion` §9.5 Eqs. (9.44)–(9.51) (pp. 341–343) 在多粒子系統能量守恆推導中，將每對粒子的內力勢能 $\bar{U}_{\alpha\beta}$ 寫成兩粒子距離（共六個座標）的函數，以全微分展開為兩組梯度（Eq. (9.45)），並將總和 $\sum_{\alpha < \beta} \bar{U}_{\alpha\beta}$ 稱為系統的**內勢能（internal potential energy）**（p. 343）；這些細節將於下一集（[14](14-systems-of-particles-momentum-and-kinetic-energy.md)，5-1 點粒子系統）推廣至任意 $N$ 粒子系統。

---

## 5. 課末閒談：「落花時節又逢君」的「落」字考據

[▶ 41:55](https://youtu.be/LwyoELSGcjI?t=2515)

【口頭】【課堂討論】因距離下課只剩數分鐘、不便開啟「點粒子系統」新章，老師由本集談到的「自由落體」聯想到杜甫《江南逢李龜年》末句「**正是江南好風景，落花時節又逢君**」：
- 詢問同學「落花」之意，一般教科書皆釋為「凋落的花朵」；
- 老師分享另一派語文學考據：杜甫異地重逢摯友心情極佳，若寫凋謝落花與心境稍嫌不搭；按《爾雅・釋詁》，「落」字古有「**開始**」之意（至今仍見於成語「新居**落成**」——意為剛開始建成，非房子從天上掉下來），故此處「落花時節」或可解為初春花朵「剛開始綻放」的時節。

---

## 6. 一頁速查表

| 概念 / 公式 | 表達式或結論 | 關鍵推導 / 物理意義 |
|---|---|---|
| 勢能的正確歸屬 | $U_{mM}\left(\vec{r}, \vec{R}\right)$ 為兩者組成之系統**共同擁有** | 不可拆分、不可按質量比例瓜分；兩體互為施力與受力者 |
| 地球動能為何可略 | $\mathrm{KE}_{\text{地}} / \mathrm{KE}_m = m / M \ll 1$ | 孤立系統總動量 $\vec{p}_M = -\vec{p}_m$，動能 $\left\lvert\vec{p}\right\rvert^2/\left(2m\right)$ 與質量成反比 |
| 雙體負梯度公式 | $\vec{F}_{mM} = -\vec{\nabla}_{\vec{r}}U_{mM}$，$\vec{F}_{Mm} = -\vec{\nabla}_{\vec{R}}U_{mM}$ | 求誰的受力，就對**該受力者自身的座標**取負梯度 |
| 空間平移不變 $\Rightarrow$ 牛三律 | $U_{mM}\left(\vec{r},\vec{R}\right) = U_{mM}\left(\vec{r}-\vec{R}\right) \Rightarrow \vec{F}_{Mm} = -\vec{F}_{mM}$ | 空間平移對稱性比牛頓第三定律更基本 |
| 嚴格二體能量守恆 | $\frac{d}{dt}\left(\mathrm{KE}_m + \mathrm{KE}_M + U_{mM}\right) = 0$ | 由六元連鎖律展開 $\frac{dU}{dt}$ 並代入兩物體各自功動能定理 |
| 一維推導修正 | $-\dot{x}\frac{\partial U}{\partial x} = -\frac{dU}{dt} + \dot{X}\frac{\partial U}{\partial X} = -\frac{dU}{dt} - \frac{d}{dt}\left(\frac{1}{2}M\dot{X}^2\right)$ | 補回施力者座標 $X$ 後還原兩體總能量守恆 |

---

## 7. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 二體系統的總動量、總能量與內力配對抵消 | 第 14–16 集（5-1 ~ 5-3）：推廣至任意 $N$ 個粒子的**點粒子系統** |
| 勢能僅依賴相對位置 $U\left(\vec{r} - \vec{R}\right)$ | 第 47–48 集（理論力學二 1-1、1-2）：二粒子聯心力與折合質量系 |
| 對稱性（空間平移不變）推導守恆律 | 第 46 集（15-3）：分析力學中的對稱性與守恆律（Noether 觀點） |

---

## 附：本集一句話總結

> **勢能永遠屬於交互作用各方所組成的系統共同擁有（不可拆分），求任一物體所受保守力須對該物體自身座標取負梯度；結合空間平移不變性 $U\left(\vec{r}-\vec{R}\right)$ 不僅能推導出牛頓第三律，也能透過完整連鎖律還原嚴格的多體總能量守恆。**

---

*筆記依據林立教授「理論力學（一）」4-3 錄影逐字稿（whisper large-v3-turbo，45:59）、黑板影格與 `Thornton & Marion`（5th ed.）§§2.5, 9.5 整理。*
