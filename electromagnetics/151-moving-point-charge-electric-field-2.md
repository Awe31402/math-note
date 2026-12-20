---
course: 電磁學（三）
episode: 151
lecture: 17-3 運動的點電荷的電場（續）
date: 2022-01-26
video: https://www.youtube.com/watch?v=iOMM1Phm0ik
notes: 151-moving-point-charge-electric-field-2.md
---

← 上一集（待補） ｜ [總目錄](PROGRESS.md) ｜ 下一集（待補） →

# 第 151 集：17-3 運動的點電荷的電場（續）

- **影片**：[中興大學物理系 電磁學(三)17-3運動的點電荷的電場(續)](https://www.youtube.com/watch?v=iOMM1Phm0ik)（片長 `31:15`，上傳日期 `2022-01-26`）
- **講者**：中興大學物理系教授（依第 52 集 `28:20`、第 65 集 `55:00`、第 102 集 `16:06`、第 106 集 `35:25` 與第 112 集 `46:37` 字幕推定為林立教授，待確認，見第 1 集）
- **對應教材**：Griffiths, *Introduction to Electrodynamics*, 4th Ed., §10.3.2（pp. 455–460，推導 $\partial\vec{A}/\partial t$ 並與 $\nabla\phi$ 合併得任意運動點電荷之精確電場，Eqs. 10.67–10.72）
- **主要內容**：接續第 150 集的 $\nabla\phi$（第一項），無任何近似地精確計算 $\partial\vec{A}/\partial t$（第二項），推得關鍵時間偏導 $\partial t_r/\partial t = \left(1 - \vec{e}_{\mathscr{R}}\cdot\vec{v}/c\right)^{-1}$ 並以加零配對技巧湊出共同分母因子；引入輔助向量 $\vec{u} \equiv c\vec{e}_{\mathscr{R}} - \vec{v}$ 將 $-\nabla\phi - \partial_t\vec{A}$ 化為極簡精確電場公式，清楚區分 **$1/\mathscr{R}^2$ 速度場（非輻射）**與 **$1/\mathscr{R}$ 加速度場（輻射場）**，證實**點電荷唯有相對於慣性系具加速度時才會產生電磁輻射**。

> [!NOTE]
> **⚠️ 逐字稿缺字／板書靜默說明**：本集全片 31 分鐘緊湊連貫，幾乎無長段靜默幻覺。因黑板版面精簡，講者省略右側各場源量之 $\left(t_r\right)$ 標註並多次口頭提醒所有 $\vec{w}, \vec{v}, \vec{a}$ 皆於推遲時刻 $t_r$ 取值；所有代數合併步驟（含加零配對、兩項對銷、$\vec{u} = c\vec{e}_{\mathscr{R}} - \vec{v}$ 化簡與向量三重積）均與 Griffiths Eqs. 10.67–10.72 逐符號核對一致。

---

## 一、改寫向量勢並精確計算 $\dfrac{\partial\vec{A}}{\partial t}$

### 1.1 改寫分母與拆解兩項（二之一、二之二）

[▶ 00:00](https://youtu.be/iOMM1Phm0ik?t=0) 承第 149 集李納－維謝爾勢，為方便與第 150 集推得之 $\nabla\phi$（第一項）合併，將 $\mathscr{R}$ 乘入分母並提出 $c$：

$$\phi = \frac{q c}{4\pi\varepsilon_0}\frac{1}{c\mathscr{R} - \vec{\mathscr{R}}\cdot\vec{v}}, \qquad \vec{A} = \frac{\vec{v}}{c^2}\phi = \frac{q}{4\pi\varepsilon_0 c}\frac{\vec{v}}{c\mathscr{R} - \vec{\mathscr{R}}\cdot\vec{v}}$$

（下文中所有 $\vec{w}, \vec{v}, \vec{a}$ 皆於推遲時刻 $t_r$ 取值，且 $\vec{\mathscr{R}} = \vec{r} - \vec{w}\left(t_r\right)$。）對 $\vec{A}$ 取時間偏微分為兩項：

$$\text{（二）} \equiv \frac{\partial\vec{A}}{\partial t} = \frac{q}{4\pi\varepsilon_0 c}\left[\frac{1}{c\mathscr{R} - \vec{\mathscr{R}}\cdot\vec{v}}\underbrace{\frac{\partial\vec{v}}{\partial t}}_{\text{二之一}} + \vec{v}\underbrace{\frac{\partial}{\partial t}\left(\frac{1}{c\mathscr{R} - \vec{\mathscr{R}}\cdot\vec{v}}\right)}_{\text{二之二}}\right]$$

### 1.2 關鍵時間偏導 $\dfrac{\partial t_r}{\partial t}$ 與「二之一」

[▶ 03:03](https://youtu.be/iOMM1Phm0ik?t=183)–[▶ 07:10](https://youtu.be/iOMM1Phm0ik?t=430) 由因果律關係 $c\left(t - t_r\right) = \mathscr{R} = \sqrt{\left(x - w_x\right)^2 + \left(y - w_y\right)^2 + \left(z - w_z\right)^2}$ 等式兩側同時對場點時間 $t$ 偏微（保持場點座標 $\vec{r}$ 固定，$\partial\vec{r}/\partial t = \vec{0}$），並以連鎖律 $\frac{\partial\vec{w}}{\partial t} = \vec{v}\frac{\partial t_r}{\partial t}$：

$$c\left(1 - \frac{\partial t_r}{\partial t}\right) = \frac{\partial\mathscr{R}}{\partial t} = -\frac{\vec{\mathscr{R}}\cdot\vec{v}}{\mathscr{R}}\frac{\partial t_r}{\partial t}$$

移項解出（分母再次出現與第 149 集雅可比行列式完全相同的因子！）：

$$\frac{\partial t_r}{\partial t} = \frac{c\mathscr{R}}{c\mathscr{R} - \vec{\mathscr{R}}\cdot\vec{v}} = \frac{1}{1 - \dfrac{\vec{e}_{\mathscr{R}}\cdot\vec{v}}{c}}$$

由此立刻得「二之一」（其中 $\vec{a}\left(t_r\right) = \dfrac{d\vec{v}}{dt_r}$ 為 $t_r$ 時刻之瞬時加速度）：

$$\text{（二之一）} = \frac{\partial\vec{v}\left(t_r\right)}{\partial t} = \vec{a}\frac{\partial t_r}{\partial t} = \frac{c\mathscr{R}\,\vec{a}}{c\mathscr{R} - \vec{\mathscr{R}}\cdot\vec{v}}$$

### 1.3 「二之二」與加零技巧整理 $\dfrac{\partial\vec{A}}{\partial t}$

[▶ 07:41](https://youtu.be/iOMM1Phm0ik?t=461)–[▶ 10:14](https://youtu.be/iOMM1Phm0ik?t=614) 依連鎖律計算分母的時間偏導：
- $\dfrac{\partial\left(c\mathscr{R}\right)}{\partial t} = -\dfrac{c^2\left(\vec{\mathscr{R}}\cdot\vec{v}\right)}{c\mathscr{R} - \vec{\mathscr{R}}\cdot\vec{v}}$；
- $\dfrac{\partial\left(\vec{\mathscr{R}}\cdot\vec{v}\right)}{\partial t} = \left(-\vec{v}\cdot\vec{v} + \vec{\mathscr{R}}\cdot\vec{a}\right)\dfrac{\partial t_r}{\partial t} = \dfrac{c\mathscr{R}\left(-v^2 + \vec{\mathscr{R}}\cdot\vec{a}\right)}{c\mathscr{R} - \vec{\mathscr{R}}\cdot\vec{v}}$。

代回得「二之二」：

$$\text{（二之二）} = -\frac{1}{\left(c\mathscr{R} - \vec{\mathscr{R}}\cdot\vec{v}\right)^2}\frac{\partial}{\partial t}\left(c\mathscr{R} - \vec{\mathscr{R}}\cdot\vec{v}\right) = \frac{c^2\left(\vec{\mathscr{R}}\cdot\vec{v}\right) - c\mathscr{R}v^2 + c\mathscr{R}\left(\vec{\mathscr{R}}\cdot\vec{a}\right)}{\left(c\mathscr{R} - \vec{\mathscr{R}}\cdot\vec{v}\right)^3}$$

[▶ 12:47](https://youtu.be/iOMM1Phm0ik?t=767)–[▶ 16:50](https://youtu.be/iOMM1Phm0ik?t=1010) 合併「二之一」與「二之二」，刻意提出與第 150 集 $\nabla\phi$ 完全相同的前方因子 $\dfrac{q c}{4\pi\varepsilon_0\left(c\mathscr{R} - \vec{\mathscr{R}}\cdot\vec{v}\right)^3}$，並在括號中施展「加零技巧」（加上再減去 $c\mathscr{R}\vec{v}$）以湊出公因子 $\left(c\mathscr{R} - \vec{\mathscr{R}}\cdot\vec{v}\right)$ 與 $\left(c^2 - v^2 + \vec{\mathscr{R}}\cdot\vec{a}\right)$：

$$\frac{\partial\vec{A}}{\partial t} = \frac{q c}{4\pi\varepsilon_0\left(c\mathscr{R} - \vec{\mathscr{R}}\cdot\vec{v}\right)^3}\left[\frac{\mathscr{R}}{c}\left(c\mathscr{R} - \vec{\mathscr{R}}\cdot\vec{v}\right)\vec{a} - \left(c\mathscr{R} - \vec{\mathscr{R}}\cdot\vec{v}\right)\vec{v} + \frac{\mathscr{R}}{c}\left(c^2 - v^2 + \vec{\mathscr{R}}\cdot\vec{a}\right)\vec{v}\right]$$

---

## 二、合併 $-\nabla\phi - \partial_t\vec{A}$ 與引入輔助向量 $\vec{u}$

[▶ 18:22](https://youtu.be/iOMM1Phm0ik?t=1102) 結合第 150 集算得之第一項：

> 以下**不是逐字稿內容**，是依第 150 集（Griffiths Eq. 10.69）與講者於 [▶ 18:52](https://youtu.be/iOMM1Phm0ik?t=1132)–[▶ 20:00](https://youtu.be/iOMM1Phm0ik?t=1200) 口述對銷與合併項還原的 $\nabla\phi$ 表達式：
> $$\nabla\phi = \frac{q c}{4\pi\varepsilon_0\left(c\mathscr{R} - \vec{\mathscr{R}}\cdot\vec{v}\right)^3}\left[\left(c\mathscr{R} - \vec{\mathscr{R}}\cdot\vec{v}\right)\vec{v} - \left(c^2 - v^2 + \vec{\mathscr{R}}\cdot\vec{a}\right)\vec{\mathscr{R}}\right]$$

兩式相加時，$\pm\left(c\mathscr{R} - \vec{\mathscr{R}}\cdot\vec{v}\right)\vec{v}$ 恰好**正負對銷為零**！其餘項合併後取總負號得：

$$\vec{E} = -\nabla\phi - \frac{\partial\vec{A}}{\partial t} = \frac{q c}{4\pi\varepsilon_0\left(c\mathscr{R} - \vec{\mathscr{R}}\cdot\vec{v}\right)^3}\left[\left(c^2 - v^2 + \vec{\mathscr{R}}\cdot\vec{a}\right)\left(\vec{\mathscr{R}} - \frac{\mathscr{R}}{c}\vec{v}\right) - \frac{\mathscr{R}}{c}\left(c\mathscr{R} - \vec{\mathscr{R}}\cdot\vec{v}\right)\vec{a}\right]$$

[▶ 20:27](https://youtu.be/iOMM1Phm0ik?t=1227)–[▶ 24:03](https://youtu.be/iOMM1Phm0ik?t=1443) 為了讓公式簡潔優雅，引入輔助向量（代號）$\vec{u}$：

$$\vec{u} \equiv c\vec{e}_{\mathscr{R}} - \vec{v}$$

立即看出兩處關鍵改寫：
- $c\mathscr{R} - \vec{\mathscr{R}}\cdot\vec{v} = \vec{\mathscr{R}}\cdot\left(c\vec{e}_{\mathscr{R}} - \vec{v}\right) = \vec{\mathscr{R}}\cdot\vec{u}$；
- $\vec{\mathscr{R}} - \dfrac{\mathscr{R}}{c}\vec{v} = \dfrac{\mathscr{R}}{c}\left(c\vec{e}_{\mathscr{R}} - \vec{v}\right) = \dfrac{\mathscr{R}}{c}\vec{u}$。

提出公因子 $\dfrac{\mathscr{R}}{c}$（消去外頭的 $c$），再利用向量三重積 $\vec{\mathscr{R}}\times\left(\vec{u}\times\vec{a}\right) = \left(\vec{\mathscr{R}}\cdot\vec{a}\right)\vec{u} - \left(\vec{\mathscr{R}}\cdot\vec{u}\right)\vec{a}$ 合併含 $\vec{a}$ 的兩項，終於得到**任意運動點電荷之精確電場公式**（Griffiths Eq. 10.72）：

$$\vec{E}\left(\vec{r},t\right) = \frac{q}{4\pi\varepsilon_0}\frac{\mathscr{R}}{\left(\vec{\mathscr{R}}\cdot\vec{u}\right)^3}\left[\left(c^2 - v^2\right)\vec{u} + \vec{\mathscr{R}}\times\left(\vec{u}\times\vec{a}\right)\right]$$

---

## 三、物理剖析：速度場 vs. 輻射場與因果結構

[▶ 25:36](https://youtu.be/iOMM1Phm0ik?t=1536)–[▶ 30:47](https://youtu.be/iOMM1Phm0ik?t=1847) 精確電場清晰分成兩大貢獻：

1. **第一項——速度場（廣義庫侖場）**：
   $$\vec{E}_v = \frac{q}{4\pi\varepsilon_0}\frac{\mathscr{R}}{\left(\vec{\mathscr{R}}\cdot\vec{u}\right)^3}\left(c^2 - v^2\right)\vec{u}$$
   - 距離標度：分子 $\propto \mathscr{R}^1$、分母 $\propto \mathscr{R}^3$，故總體按 **$1/\mathscr{R}^2$** 衰減；
   - **不貢獻於電磁輻射**！當點電荷相對於慣性系作等速運動（$\vec{a} = \vec{0}$）時，雖會產生與靜電場不同的時變電場，但**不會發出電磁輻射**。
2. **第二項——加速度場（輻射電場）**：
   $$\vec{E}_a = \frac{q}{4\pi\varepsilon_0}\frac{\mathscr{R}}{\left(\vec{\mathscr{R}}\cdot\vec{u}\right)^3}\left[\vec{\mathscr{R}}\times\left(\vec{u}\times\vec{a}\right)\right]$$
   - 距離標度：分子多出一個 $\vec{\mathscr{R}}$（總 $\propto \mathscr{R}^2$）、分母 $\propto \mathscr{R}^3$，故總體按 **$1/\mathscr{R}$** 衰減！
   - **唯有當點電荷相對於慣性系具有非零加速度（$\vec{a} \ne \vec{0}$）時，此項才不為零——加速電荷才會產生電磁輻射！**
3. **因果律結構**（[▶ 28:42](https://youtu.be/iOMM1Phm0ik?t=1722)）：等式左側為場點觀測變數 $\left(\vec{r}, t\right)$，右側所有源端量 $\vec{w}, \vec{v}, \vec{a}$ 皆於推遲時刻 $t_r$ 取值，兩端透過隱式因果方程 $t_r = t - \left|\vec{r} - \vec{w}\left(t_r\right)\right|/c$ 相聯繫，完整體現有限光速之因果律。（磁場推導留待下一集第 152 集。）

---

## 四、本集重點總整理

| 主題 | 核心公式 |
| :--- | :--- |
| 推遲時刻對時間偏導 | $\dfrac{\partial t_r}{\partial t} = \dfrac{c\mathscr{R}}{c\mathscr{R} - \vec{\mathscr{R}}\cdot\vec{v}} = \dfrac{1}{1 - \frac{\vec{e}_{\mathscr{R}}\cdot\vec{v}}{c}}$ |
| 輔助向量定義 | $\vec{u} \equiv c\vec{e}_{\mathscr{R}} - \vec{v}$（故 $c\mathscr{R} - \vec{\mathscr{R}}\cdot\vec{v} = \vec{\mathscr{R}}\cdot\vec{u}$） |
| 運動點電荷精確電場 | $\vec{E}\left(\vec{r},t\right) = \dfrac{q}{4\pi\varepsilon_0}\dfrac{\mathscr{R}}{\left(\vec{\mathscr{R}}\cdot\vec{u}\right)^3}\left[\left(c^2 - v^2\right)\vec{u} + \vec{\mathscr{R}}\times\left(\vec{u}\times\vec{a}\right)\right]$ |
| 物理結論 | 速度場 $\propto 1/\mathscr{R}^2$（不輻射）；加速度場 $\propto 1/\mathscr{R}$（唯有加速點電荷才輻射） |

---

## 五、待確認事項

無（本集所有偏微推導、加零配對、輔助向量 $\vec{u}$ 化簡與物理詮釋均與逐字稿及 Griffiths §10.3.2 Eq. 10.72 完全一致；待第 150 與 152 集完稿後將補齊前後集導覽列連結）。

---

← 上一集（待補） ｜ [總目錄](PROGRESS.md) ｜ 下一集（待補） →
