---
course: 理論力學（二）（中興大學物理系，林立）
episode: 49
lecture: 1-3（行星運動的等面積定律）
date: —
video: https://youtu.be/dYbh_VOR_ZE
notes: 課本 `Thornton & Marion` Ch. 8 §8.3 (pp. 289–291)
---

# 第 49 集 · 1-3：行星運動的等面積定律 [▶ 影片](https://youtu.be/dYbh_VOR_ZE)

← 上一集：[48](48-reduced-mass.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[50](50-solving-two-body-central-force.md) →

> **課程**：理論力學（二）（Classical Mechanics II），國立中興大學物理系 — 第 49 集
> **講者**：林立教授
> **來源**：YouTube 錄影逐字稿（48:12，whisper large-v3-turbo）＋ 黑板影格核對 ＋ 課本 `Thornton & Marion`（5th ed.）§8.3, pp. 289–291
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「粒子」聽成「例子」、「質心」聽成「直心／執行／直星」、「質心系」聽成「執行系」、「假想力」聽成「加上力」、「$m_1$」聽成「Me」、「克卜勒」聽成「科普勒」、「聯心力」聽成「連心力／联系力」、「位能（勢能）」聽成「蓄能／視能」、「內動能」聽成「內能（局部）」、「角動量」聽成「攪動量／較重量」、「平面極坐標」聽成「平面級坐標／平面起坐標」、「掃過」聽成「少過」、「慣性系」聽成「慣性」、「$\frac{1}{2}$」聽成「1⅔」、「點粒子系統」聽成「點例子系統」、「核融合」聽成「核融合」等。00:15–02:05、10:55–12:10、13:50–15:25、18:10–19:20、27:25–29:35、44:20–46:15 為擦寫黑板空檔，字幕出現雜訊，略過。以下正文依黑板影格還原，不再逐處標註。

> 這一集先釐清「折合質量系」僅適用於二粒子系統的限制，接著將孤立二粒子系統的總動量、總能量與總角動量漂亮地拆成「質心」與「折合質量」兩塊，發現**內能**與**相對角動量 $\mu\vec{r}\times\dot{\vec{r}}$** 各自守恆；最後立即把這兩個守恆量用到行星繞恆星公轉問題，一口氣證明軌道必為**平面運動**並推導出克卜勒第二定律——**等面積定律**。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 折合質量系的適用限制與重要性](#1-折合質量系的適用限制與重要性)
- [2. 孤立二粒子系統的三個守恆量分解](#2-孤立二粒子系統的三個守恆量分解)
  - [2.1 總動量](#21-總動量)
  - [2.2 總能量、三個參考系與內能守恆](#22-總能量三個參考系與內能守恆)
  - [2.3 總角動量與相對角動量守恆](#23-總角動量與相對角動量守恆)
- [3. 應用：行星運動與克卜勒等面積定律](#3-應用行星運動與克卜勒等面積定律)
  - [3.1 行星繞恆星的理想化近似與平面運動](#31-行星繞恆星的理想化近似與平面運動)
  - [3.2 推導克卜勒第二定律（等面積定律）](#32-推導克卜勒第二定律等面積定律)
- [4. 一頁速查表](#4-一頁速查表)
- [5. 與後續集數的連結](#5-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本（Thornton & Marion 5th ed.） |
|---|---|---|
| 折合質量系的限制（僅限 $N = 2$）與為何仍然極重要 | [▶ 00:00](https://youtu.be/dYbh_VOR_ZE?t=0) | 【口頭】 |
| 複習 $N = 2$ 點粒子系統的總動量、總能量（內能）與總角動量分解 | [▶ 09:59](https://youtu.be/dYbh_VOR_ZE?t=599) | §8.3, Eqs. (8.6), (8.13)–(8.14) (pp. 289–291) ＋ 【口頭】 |
| 行星運動的近似、角動量守恆推出平面運動 | [▶ 35:27](https://youtu.be/dYbh_VOR_ZE?t=2127) | §8.3, Fig. 8-2, Eqs. (8.6)–(8.10) (pp. 289–290) |
| 推導克卜勒第二定律（等面積定律） | [▶ 42:51](https://youtu.be/dYbh_VOR_ZE?t=2571) | §8.3, Fig. 8-3, Eqs. (8.11)–(8.12) (p. 290) |

> 符號說明：為避免與[第 48 集](48-reduced-mass.md)第二個虛擬粒子的拉氏量 $\ell$ 混淆，本集將系統總角動量記為 $\vec{L}_{\text{總}}$，將折合質量系中的相對角動量向量記為 $\vec{l} \equiv \mu\vec{r}\times\dot{\vec{r}}$、其垂直於軌道平面的分量記為 $l = \mu r^2\dot\theta$（可正可負，與課本 Eq. (8.10) p. 290 一致）。

---

## 1. 折合質量系的適用限制與重要性

[▶ 00:00](https://youtu.be/dYbh_VOR_ZE?t=0) 【口頭】

回顧[第 48 集](48-reduced-mass.md)：在非慣性系中硬要沿用「$F = ma$」形式有兩種做法——① 在力的那邊加**假想力**，或 ② 只留真力、把質量 $m_1$ 換成**折合質量 $\mu$**（折合質量系）。

- **適用限制**：**折合質量與折合質量系只能針對二粒子系統（$N = 2$）來定義**！相對地，加假想力的方法適用於任意 $N$ 粒子系統（$N = 2, 3, 4, \dots$）。
- **為什麼折合質量仍然極其重要**：雖然限於 $N = 2$，但物理學中大量最核心的問題本質上都是二粒子問題——天體的行星／衛星運動（本章），以及物理學家探索基本粒子與基本交互作用的**二粒子碰撞（散射）實驗**（第九章）。

---

## 2. 孤立二粒子系統的三個守恆量分解

在進入克卜勒定律之前，老師先複習並特化上學期[第 14–15 集](15-systems-of-particles-internal-ke-and-angular-momentum.md)的點粒子系統定理到 **$N = 2$ 的孤立二粒子聯心力系統**。

### 2.1 總動量

[▶ 12:12](https://youtu.be/dYbh_VOR_ZE?t=732)

把反解公式 $\vec{r}_1 = \vec{R}_{\text{CM}} + \dfrac{m_2}{M}\vec{r}$、$\vec{r}_2 = \vec{R}_{\text{CM}} - \dfrac{m_1}{M}\vec{r}$ 代入總動量 $\vec{P} \equiv \vec{p}_1 + \vec{p}_2$，含 $\dot{\vec{r}}$ 的兩項 $\pm\dfrac{m_1 m_2}{M}\dot{\vec{r}}$ 恰好正負抵消：

$$
\vec{P} = m_1\dot{\vec{r}}_1 + m_2\dot{\vec{r}}_2 = \left(m_1 + m_2\right)\dot{\vec{R}}_{\text{CM}} = M\dot{\vec{R}}_{\text{CM}} = \text{常數}
$$

總動量就是把總質量 $M$ 集中在質心那個虛擬粒子的動量；因系統孤立，總動量守恆（質心做等速直線運動）。

---

### 2.2 總能量、三個參考系與內能守恆

[▶ 15:28](https://youtu.be/dYbh_VOR_ZE?t=928)

定義兩粒子相對於**質心**的位置向量：

$$
\vec{r}_1{}' \equiv \vec{r}_1 - \vec{R}_{\text{CM}}, \qquad \vec{r}_2{}' \equiv \vec{r}_2 - \vec{R}_{\text{CM}}
$$

由質心定義直接得 $m_1\vec{r}_1{}' + m_2\vec{r}_2{}' = \vec{0}$，微分一次得 $m_1\dot{\vec{r}}_1{}' + m_2\dot{\vec{r}}_2{}' = \vec{0}$。

**目前出現的三個參考系** [▶ 20:55](https://youtu.be/dYbh_VOR_ZE?t=1255)：
1. **慣性系**（原點固定）；
2. **折合質量系**（原點黏在 $m_2$ 上，因 $m_2$ 受力加速，**非慣性系**）；
3. **質心系（CM frame）**（原點黏在質心 $\vec{R}_{\text{CM}}$ 上；對**孤立系統**而言 $\ddot{\vec{R}}_{\text{CM}} = \vec{0}$，故質心系**也是慣性系**！）。

將 $\dot{\vec{r}}_1 = \dot{\vec{r}}_1{}' + \dot{\vec{R}}_{\text{CM}}$、$\dot{\vec{r}}_2 = \dot{\vec{r}}_2{}' + \dot{\vec{R}}_{\text{CM}}$ 代入總能量 $E = \dfrac{1}{2}m_1\left|\dot{\vec{r}}_1\right|^2 + \dfrac{1}{2}m_2\left|\dot{\vec{r}}_2\right|^2 + U\left(\left|\vec{r}\right|\right)$，展開後交叉項 $\dot{\vec{R}}_{\text{CM}}\cdot\left(m_1\dot{\vec{r}}_1{}' + m_2\dot{\vec{r}}_2{}'\right) = 0$ 消掉，得：

$$
E = \frac{1}{2}M\left|\dot{\vec{R}}_{\text{CM}}\right|^2 + \underbrace{\frac{1}{2}m_1\left|\dot{\vec{r}}_1{}'\right|^2 + \frac{1}{2}m_2\left|\dot{\vec{r}}_2{}'\right|^2}_{KE_{\text{內}}} + U\left(\left|\vec{r}\right|\right)
= \frac{1}{2}M\left|\dot{\vec{R}}_{\text{CM}}\right|^2 + \frac{1}{2}\mu\left|\dot{\vec{r}}\right|^2 + U\left(\left|\vec{r}\right|\right)
$$

（註：上學期對一般 $N$ 粒子系統只能停在中間那步；本集因為 $N = 2$，內動能 $KE_{\text{內}}$ 還能進一步寫成折合質量動能 $\dfrac{1}{2}\mu\left|\dot{\vec{r}}\right|^2$，老師留給大家當習題證明！）

> 以下**不是逐字稿內容**，是老師留的習題證明：由[第 47 集](47-two-body-central-force-problem.md)反解公式，直接看出 $\vec{r}_1{}' = \vec{r}_1 - \vec{R}_{\text{CM}} = \dfrac{m_2}{M}\vec{r}$、$\vec{r}_2{}' = \vec{r}_2 - \vec{R}_{\text{CM}} = -\dfrac{m_1}{M}\vec{r}$，代入內動能：
> $$KE_{\text{內}} = \frac{1}{2}m_1\left(\frac{m_2}{M}\right)^2\left|\dot{\vec{r}}\right|^2 + \frac{1}{2}m_2\left(\frac{m_1}{M}\right)^2\left|\dot{\vec{r}}\right|^2 = \frac{1}{2}\frac{m_1 m_2\left(m_2 + m_1\right)}{M^2}\left|\dot{\vec{r}}\right|^2 = \frac{1}{2}\mu\left|\dot{\vec{r}}\right|^2$$

**內能單獨守恆** [▶ 25:12](https://youtu.be/dYbh_VOR_ZE?t=1512)：
- 孤立系統總能量 $E$ 守恆；
- 自由質心的動能 $\dfrac{1}{2}M\left|\dot{\vec{R}}_{\text{CM}}\right|^2$ 自己就守恆；
- 兩者相減，剩下的**內能**（internal energy，即熱力學裡定義的「總能量減質心動能」）也**單獨守恆**：

$$
\boxed{\frac{1}{2}\mu\left|\dot{\vec{r}}\right|^2 + U\left(\left|\vec{r}\right|\right) = \text{常數}}
$$

---

### 2.3 總角動量與相對角動量守恆

[▶ 29:37](https://youtu.be/dYbh_VOR_ZE?t=1777)

（老師順口提醒：上學期最重要的角動量定理 $\dfrac{d\vec{L}_{\text{cm}}}{dt} = \vec{\tau}_{\text{外}}$ 在質心系中**永遠成立**，即使質心系非慣性系！）

對於 $N = 2$ 系統，相對於慣性系原點的總角動量為：

$$
\vec{L}_{\text{總}} \equiv \vec{L}_1 + \vec{L}_2 = m_1\vec{r}_1\times\dot{\vec{r}}_1 + m_2\vec{r}_2\times\dot{\vec{r}}_2 = M\vec{R}_{\text{CM}}\times\dot{\vec{R}}_{\text{CM}} + \mu\vec{r}\times\dot{\vec{r}}
$$

（最後一個等號老師留作磨練耐心的代數練習，並再次開玩笑提起「磨練耐心的第一名方法：看蔡明亮電影不打瞌睡」。）

> 以下**不是逐字稿內容**，是上述等式的展開驗證：將 $\vec{r}_1 = \vec{R}_{\text{CM}} + \dfrac{m_2}{M}\vec{r}$、$\vec{r}_2 = \vec{R}_{\text{CM}} - \dfrac{m_1}{M}\vec{r}$ 代入：
> $$m_1\vec{r}_1\times\dot{\vec{r}}_1 + m_2\vec{r}_2\times\dot{\vec{r}}_2 = \left(m_1 + m_2\right)\vec{R}_{\text{CM}}\times\dot{\vec{R}}_{\text{CM}} + \frac{m_1 m_2 - m_2 m_1}{M}\left(\vec{R}_{\text{CM}}\times\dot{\vec{r}} + \vec{r}\times\dot{\vec{R}}_{\text{CM}}\right) + \frac{m_1 m_2^2 + m_2 m_1^2}{M^2}\vec{r}\times\dot{\vec{r}}$$
> 交叉項係數 $\dfrac{m_1 m_2 - m_2 m_1}{M} = 0$ 完全消掉，最後一項係數正是 $\mu$，得 $M\vec{R}_{\text{CM}}\times\dot{\vec{R}}_{\text{CM}} + \mu\vec{r}\times\dot{\vec{r}}$！

**相對角動量單獨守恆** [▶ 32:11](https://youtu.be/dYbh_VOR_ZE?t=1931)：
- 孤立系統總角動量 $\vec{L}_{\text{總}}$ 守恆；
- 質心是自由粒子（$\ddot{\vec{R}}_{\text{CM}} = \vec{0}$），故 $\dfrac{d}{dt}\left(M\vec{R}_{\text{CM}}\times\dot{\vec{R}}_{\text{CM}}\right) = M\dot{\vec{R}}_{\text{CM}}\times\dot{\vec{R}}_{\text{CM}} + M\vec{R}_{\text{CM}}\times\ddot{\vec{R}}_{\text{CM}} = \vec{0}$，質心角動量自己守恆；
- 兩者相減，折合質量系中那個質量為 $\mu$ 的虛擬粒子的角動量（相對角動量）也**單獨守恆**：

$$
\boxed{\vec{l} \equiv \mu\vec{r}\times\dot{\vec{r}} = \text{常數向量}}
$$

（雖然折合質量系是非慣性系，但這個量因為來自總角動量減質心角動量，確實嚴格守恆！）

---

## 3. 應用：行星運動與克卜勒等面積定律

### 3.1 行星繞恆星的理想化近似與平面運動

[▶ 35:27](https://youtu.be/dYbh_VOR_ZE?t=2127)

將孤立二粒子聯心力模型應用於**行星繞恆星公轉**（或衛星／人造衛星繞行星公轉），需做以下理想化近似：
1. 忽略所有其他天體的引力 $\implies$ 孤立二粒子系統；
2. 把恆星與行星都視為**點粒子**；
3. 假設兩者質量恆定（忽略恆星核融合反應造成的質量虧損）；
4. 兩者間只考慮萬有引力（標準的**聯心力**）。

在慣性系裡，恆星（質量 $M_{\text{恆}}$）與行星（質量 $m_{\text{行}}$）其實都繞著共同質心轉動。換到**折合質量系**（觀察者黏在恆星上）：
- 恆星固定在原點不動；
- 行星變成質量為折合質量 $\mu = \dfrac{M_{\text{恆}} m_{\text{行}}}{M_{\text{恆}} + m_{\text{行}}}$ 的虛擬粒子（若 $M_{\text{恆}} \gg m_{\text{行}}$，則 $\mu \approx m_{\text{行}}$，僅略小一點）。

**推論一：行星軌道必為平面運動！** [▶ 40:08](https://youtu.be/dYbh_VOR_ZE?t=2408)
- 因為相對角動量向量 $\vec{l} = \mu\vec{r}\times\dot{\vec{r}}$ 是**常數向量**（方向永不改變），而 $\vec{r}$ 與 $\dot{\vec{r}}$ 隨時都必須垂直於 $\vec{l}$，因此整個運動永遠被限制在**通過原點且垂直於 $\vec{l}$ 的固定平面內**！（在折合質量系與慣性系中皆成立。）
- 這太棒了：問題立刻從三維降維成**二維平面問題**！

---

### 3.2 推導克卜勒第二定律（等面積定律）

[▶ 41:19](https://youtu.be/dYbh_VOR_ZE?t=2479)

在這個固定的軌道平面內，因引力是聯心力，選用**平面極坐標 $\left(r, \theta\right)$**（原點放在恆星處）。

在平面極坐標中，$\vec{r} = r\vec{e}_r$、$\dot{\vec{r}} = \dot r\vec{e}_r + r\dot\theta\vec{e}_\theta$，因此相對角動量垂直於軌道平面的分量為（可正可負，分別對應逆時針或順時針繞行）：

$$
l = \mu r^2\dot\theta = \text{常數}
$$

接著計算在極短時間 $\Delta t$ 內，從恆星指向行星的位置向量 $\vec{r}$ 掃過的面積 $\Delta A$ [▶ 46:17](https://youtu.be/dYbh_VOR_ZE?t=2777)：
- 當 $\Delta t$ 很短時，掃過的細窄扇形近似一個三角形：
  - 底邊 $\approx$ 弧長 $r\Delta\theta$；
  - 高 $\approx r$；
  - 面積 $\Delta A \approx \dfrac{1}{2}\cdot\text{底}\cdot\text{高} = \dfrac{1}{2}\left(r\Delta\theta\right)r = \dfrac{1}{2}r^2\Delta\theta$。
- 除以 $\Delta t$ 並取 $\Delta t \to 0$ 的極限，得到**面積速率**（areal velocity，單位時間掃過的面積）：

$$
\boxed{\frac{dA}{dt} \equiv \lim_{\Delta t \to 0}\frac{\Delta A}{\Delta t} = \frac{1}{2}r^2\dot\theta = \frac{l}{2\mu} = \text{常數}}
$$

這就是**克卜勒行星運動第二定律（等面積定律，Kepler's Second Law）**：恆星與行星的連線在相等時間內掃過相等的面積！

> **【課本補充】**（`Thornton & Marion` §8.3, Eqs. (8.11)–(8.12) & 腳註 *, p. 290）：
> 1. 面積速率 $\dfrac{dA}{dt} = \dfrac{l}{2\mu} = \text{常數}$ 的推導完全沒有用到「引力與距離平方成反比」，只用到了角動量守恆——因此**等面積定律對所有聯心力都成立**，不限於萬有引力！
> 2. 克卜勒（Johannes Kepler）於 **1609 年**依據第谷（Tycho Brahe）對火星的精密觀測經驗總結出此定律；至於第一定律（橢圓軌道）與第三定律，將在下週的課程中接續推導。

---

## 4. 一頁速查表

| 物理量 / 定律 | 分解或核心公式 | 關鍵推導 / 意義 |
|---|---|---|
| 折合質量系適用範圍 | 僅限 **$N = 2$ 二粒子系統** | 加假想力的方法則對任意 $N$ 粒子都適用 |
| 總動量 | $\vec{P} = m_1\dot{\vec{r}}_1 + m_2\dot{\vec{r}}_2 = M\dot{\vec{R}}_{\text{CM}}$ | 孤立系統守恆 $\Rightarrow$ 質心等速直線運動（質心系為慣性系） |
| 總能量與內能 | $E = \frac{1}{2}M\lvert\dot{\vec{R}}_{\text{CM}}\rvert^2 + \underbrace{\frac{1}{2}\mu\lvert\dot{\vec{r}}\rvert^2 + U\left(\lvert\vec{r}\rvert\right)}_{\text{內能（單獨守恆）}}$ | 內動能 $\frac{1}{2}m_1\lvert\dot{\vec{r}}_1'\rvert^2 + \frac{1}{2}m_2\lvert\dot{\vec{r}}_2'\rvert^2 = \frac{1}{2}\mu\lvert\dot{\vec{r}}\rvert^2$ |
| 總角動量與相對角動量 | $\vec{L}_{\text{總}} = M\vec{R}_{\text{CM}}\times\dot{\vec{R}}_{\text{CM}} + \underbrace{\mu\vec{r}\times\dot{\vec{r}}}_{\vec{l}\text{（單獨守恆）}}$ | $\vec{l}$ 方向固定 $\Rightarrow$ 軌道必為**平面運動**（3D $\to$ 2D） |
| 平面極坐標角動量 | $l = \mu r^2\dot\theta = \text{常數}$ | $\vec{r} = r\vec{e}_r$、$\dot{\vec{r}} = \dot r\vec{e}_r + r\dot\theta\vec{e}_\theta$ |
| **克卜勒第二定律** | $\dfrac{dA}{dt} = \dfrac{1}{2}r^2\dot\theta = \dfrac{l}{2\mu} = \text{常數}$ | 由 $\Delta A \approx \frac{1}{2}\left(r\Delta\theta\right)r$ 取極限；**對所有聯心力皆成立** |

---

## 5. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 兩個守恆量：內能 $\frac{1}{2}\mu\lvert\dot{\vec{r}}\rvert^2 + U\left(r\right) = E$ 與相對角動量 $l = \mu r^2\dot\theta$ | 第 50–51 集（2-1、2-2）：系統求解一般二粒子聯心力軌道方程 $\theta\left(r\right)$ 與有效位能分析 |
| 等面積定律（克卜勒第二定律） | 第 52–56 集（2-3 ～ 3-3）：代入萬有引力 $U\left(r\right) = -k/r$ 證明克卜勒第一定律（橢圓軌道）與第三定律 |
| 質心系（慣性系）與內動能 $\frac{1}{2}\mu\lvert\dot{\vec{r}}\rvert^2$ | 第 60 集起（Ch. 9）：二粒子彈性碰撞與散射（實驗室系 vs. 質心系轉換） |

---

## 附：本集一句話總結

> **孤立二粒子聯心力系統把總能量與總角動量精確拆成質心與折合質量兩塊：相對角動量 $\vec{l} = \mu\vec{r}\times\dot{\vec{r}}$ 守恆立刻把運動鎖在固定平面內，並以面積速率 $\dfrac{dA}{dt} = \dfrac{1}{2}r^2\dot\theta = \dfrac{l}{2\mu} = \text{常數}$ 一步證明克卜勒等面積定律。**

---

*筆記依據林立教授「理論力學（二）」1-3 錄影逐字稿（whisper large-v3-turbo，48:12）、黑板影格核對與課本 `Thornton & Marion`（5th ed.）§8.3 整理。*
