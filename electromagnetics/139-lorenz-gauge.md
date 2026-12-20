---
course: 電磁學（三）
episode: 139
lecture: 13-3 羅倫茲規範
date: 2022-01-06
video: https://www.youtube.com/watch?v=DxJ4LajS9bg
notes: 139-lorenz-gauge.md
---

← 上一集：[138（電磁勢與規範變換）](138-potentials-and-gauge-transformations.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[140（羅倫茲規範（續））](140-lorenz-gauge-2.md) →

# 第 139 集：13-3 羅倫茲規範

- **影片**：[中興大學物理系 電磁學(三)13-3羅倫茲規範](https://www.youtube.com/watch?v=DxJ4LajS9bg)（片長 `48:07`，上傳日期 `2022-01-06`）
- **講者**：中興大學物理系教授（依第 52 集 `28:20`、第 65 集 `55:00`、第 102 集 `16:06`、第 106 集 `35:25` 與第 112 集 `46:37` 字幕推定為林立教授，待確認，見第 1 集）
- **對應教材**：Griffiths, *Introduction to Electrodynamics*, 4th Ed., §10.1.1–10.1.2（pp. 436–441，電磁勢的運動方程與羅倫茲規範，Eqs. 10.4–10.17）
- **主要內容**：將 $\vec{E} = -\nabla\phi - \partial_t\vec{A}$ 與 $\vec{B} = \nabla\times\vec{A}$ 代入兩條有源馬克士威方程，得到一般耦合的電磁勢運動方程並引入達朗貝爾算符 $\square \equiv \nabla^2 - \frac{1}{c^2}\frac{\partial^2}{\partial t^2}$；正式定義**羅倫茲規範**（Lorenz gauge）$\nabla\cdot\vec{A} + \frac{1}{c^2}\frac{\partial\phi}{\partial t} = 0$，使其化為四條解耦且同形的標準有源波動方程；最後詳析羅倫茲規範的**六大特色**（數學去耦合、同形只解一次、無源區傳播、物理上透過局域電荷守恆仍相連、剩餘規範自由度 $\square\psi = 0$，以及最核心的羅倫茲協變性）。

> [!NOTE]
> **⚠️ 逐字稿缺字／板書靜默說明**：本集有三段抄寫板書與繪圖空檔出現 Whisper 常見靜默幻覺（`19:46–21:46`、`26:39–30:09`、`36:23–39:23` 與 `45:35` 之「中文字幕提供」「請不吝點讚訂閱」「以上で終わりたいと思います」「謝謝觀看」等）。各段推導、達朗貝爾算符定義 $\square = \nabla^2 - \frac{1}{c^2}\partial_t^2$、波動方程右側負號（$-\mu_0\vec{J}$ 與 $-\rho/\varepsilon_0$）及六大特色均由講者完整口述複核，無實質缺漏。

---

## 一、電磁勢的一般運動方程與達朗貝爾算符 $\square$

[▶ 00:00](https://youtu.be/DxJ4LajS9bg?t=0) 第 138 集已由兩條**無源**馬克士威方程（$\nabla\cdot\vec{B} = 0$ 與法拉第定律）引入輔助場 $\vec{A}\left(\vec{r},t\right)$ 與 $\phi\left(\vec{r},t\right)$（$\vec{B} = \nabla\times\vec{A}$、$\vec{E} = -\nabla\phi - \frac{\partial\vec{A}}{\partial t}$）。欲得 $\vec{A}, \phi$ 所滿足的**運動方程**（等式右側必含電荷與電流源），必須代入其餘兩條**有源**馬克士威方程：

1. **高斯定律**（[▶ 02:03](https://youtu.be/DxJ4LajS9bg?t=123)）：將 $\vec{E} = -\nabla\phi - \dfrac{\partial\vec{A}}{\partial t}$ 代入 $\nabla\cdot\vec{E} = \dfrac{\rho}{\varepsilon_0}$：
   $$\nabla^2\phi + \frac{\partial}{\partial t}\left(\nabla\cdot\vec{A}\right) = -\frac{\rho}{\varepsilon_0}$$
2. **安培－馬克士威定律**（[▶ 03:06](https://youtu.be/DxJ4LajS9bg?t=186)）：將 $\vec{B} = \nabla\times\vec{A}$、$\vec{E} = -\nabla\phi - \dfrac{\partial\vec{A}}{\partial t}$ 代入 $\nabla\times\vec{B} = \mu_0\vec{J} + \mu_0\varepsilon_0\dfrac{\partial\vec{E}}{\partial t}$，展開 $\nabla\times\left(\nabla\times\vec{A}\right) = \nabla\left(\nabla\cdot\vec{A}\right) - \nabla^2\vec{A}$ 並代入 $\mu_0\varepsilon_0 = \dfrac{1}{c^2}$：
   $$\left(\nabla^2\vec{A} - \frac{1}{c^2}\frac{\partial^2\vec{A}}{\partial t^2}\right) - \nabla\left(\nabla\cdot\vec{A} + \frac{1}{c^2}\frac{\partial\phi}{\partial t}\right) = -\mu_0\vec{J}$$

[▶ 05:14](https://youtu.be/DxJ4LajS9bg?t=314) 為了準備選取規範，定義電磁波與電磁輻射中最常見的線性偏微分算符「方塊」——**達朗貝爾算符**（d'Alembertian operator，課本 Griffiths 記為 $\square^2$，本課記為 $\square$）：

$$\square \equiv \nabla^2 - \frac{1}{c^2}\frac{\partial^2}{\partial t^2}$$

（講者預告：$\square$ 的真正物理意義將在下學期狹義相對論中顯現——它是一個具有**羅倫茲協變性**的線性算符。）

[▶ 06:45](https://youtu.be/DxJ4LajS9bg?t=405) 對高斯定律式故意「加一項再減一項」$\dfrac{1}{c^2}\dfrac{\partial^2\phi}{\partial t^2}$ 重新配對，兩條一般運動方程便可工整改寫為：

$$\square\vec{A} - \nabla\left(\nabla\cdot\vec{A} + \frac{1}{c^2}\frac{\partial\phi}{\partial t}\right) = -\mu_0\vec{J}$$

$$\square\phi + \frac{\partial}{\partial t}\left(\nabla\cdot\vec{A} + \frac{1}{c^2}\frac{\partial\phi}{\partial t}\right) = -\frac{\rho}{\varepsilon_0}$$

[▶ 07:49](https://youtu.be/DxJ4LajS9bg?t=469) 觀察三維有源波動方程的標準形式為 $\left(\nabla^2 - \frac{1}{v^2}\frac{\partial^2}{\partial t^2}\right)\left(\text{場}\right) = \left(\text{源}\right)$（真空電磁波速 $v = c$）。上述兩式中若括號內的 $\nabla\cdot\vec{A} + \dfrac{1}{c^2}\dfrac{\partial\phi}{\partial t}$ 恆為零，兩式即同時化為標準波動方程！

---

## 二、羅倫茲規範的定義與波動方程

[▶ 09:54](https://youtu.be/DxJ4LajS9bg?t=594) 在對應同一組物理場 $\left(\vec{E},\vec{B}\right)$ 的無窮多組輔助勢 $\left(\vec{A},\phi\right)$ 中，選取滿足以下條件者，稱為**羅倫茲規範**（Lorenz gauge）：

$$\nabla\cdot\vec{A}\left(\vec{r},t\right) + \frac{1}{c^2}\frac{\partial\phi\left(\vec{r},t\right)}{\partial t} = 0 \qquad \left(\forall\,\vec{r},\;\forall\,t\right)$$

[▶ 12:29](https://youtu.be/DxJ4LajS9bg?t=749) 講者特別強調：羅倫茲規範定義的是一個**純量場在整個時空（任意 $\vec{r}$ 與任意 $t$）恆等於常數 $0$**。正因它對所有 $\left(x,y,z,t\right)$ 恆為零，對其取梯度 $\nabla\left(\cdots\right) = \vec{0}$ 以及對時間偏微 $\dfrac{\partial}{\partial t}\left(\cdots\right) = 0$ 亦在全時空恆為零！

[▶ 14:33](https://youtu.be/DxJ4LajS9bg?t=873) 因此，在羅倫茲規範的前提下，兩條一般運動方程立刻大幅簡化為：

$$\square\vec{A} = -\mu_0\vec{J}, \qquad \square\phi = -\frac{\rho}{\varepsilon_0} \qquad \left(\text{前提：}\nabla\cdot\vec{A} + \frac{1}{c^2}\frac{\partial\phi}{\partial t} = 0\right)$$

由於兩式皆為以光速 $c$ 傳播的標準有源波動方程，所解出的 $\vec{A}, \phi$ 必具波動形式，代回 $\vec{E}, \vec{B}$ 自然得出以光速傳播的電磁波解。

---

## 三、羅倫茲規範的六大特色

[▶ 21:46](https://youtu.be/DxJ4LajS9bg?t=1306)–[▶ 47:39](https://youtu.be/DxJ4LajS9bg?t=2859) 本節後半系統性地歸納了羅倫茲規範的六個關鍵性質：

### 特色 1：數學形式上「去耦合」（Decoupling）
[▶ 22:16](https://youtu.be/DxJ4LajS9bg?t=1336) 一般運動方程中 $\vec{A}$ 與 $\phi$ 彼此耦合難以求解；透過規範變換切入羅倫茲規範，在數學上即等價於完成**去耦合**——$\vec{A}$ 的方程中完全不出現 $\phi$，$\phi$ 的方程中完全不出現 $\vec{A}$。

### 特色 2：四條分量方程完全同形，只需學會解一次
[▶ 24:52](https://youtu.be/DxJ4LajS9bg?t=1492) 嚴格展開來，$\phi$ 滿足 1 條、$\vec{A} = \left(A_x, A_y, A_z\right)$ 滿足 3 條，共 4 條偏微分方程；但它們全都是同一種標準有源波動方程：
$$\square f\left(\vec{r},t\right) = g\left(\vec{r},t\right)$$
只要會解其中一條，其餘三條直接套用通解形式即可！

### 特色 3：電磁波可脫離源而在無源區以光速自主傳播
[▶ 30:09](https://youtu.be/DxJ4LajS9bg?t=1809) 當電磁波由時變的源 $\rho, \vec{J}$ 激發並傳播進入無源區（$\rho = 0,\; \vec{J} = \vec{0}$）時，運動方程化為齊次波動方程：
$$\square\vec{A} = \vec{0}, \qquad \square\phi = 0$$
數學上，線性偏微分算符 $\square$ 是**不可逆的**（存在非零核空間），因此齊次波動方程具有非零解——物理上即代表電磁波離開源後，憑藉電場與磁場的相互激盪，得以在真空無源區中繼續以光速 $c$ 傳播。

### 特色 4：物理上並未真正去耦合（源自局域電荷守恆！）
[▶ 32:43](https://youtu.be/DxJ4LajS9bg?t=1963) 講者特別提醒觀念上的陷阱：數學形式上看 $\square\vec{A} = -\mu_0\vec{J}$ 與 $\square\phi = -\rho/\varepsilon_0$ 似乎完全解耦，但**在物理上 $\vec{A}$ 與 $\phi$ 依然相連**！
- 一方面，羅倫茲規範條件 $\nabla\cdot\vec{A} + \dfrac{1}{c^2}\dfrac{\partial\phi}{\partial t} = 0$ 本身就將 $\vec{A}$ 與 $\phi$ 耦合在一起；
- 另一方面，從源的角度看，激發 $\vec{A}$ 的 $\vec{J}$ 與激發 $\phi$ 的 $\rho$ 皆為真實物理量，必須在全時空滿足**局域電荷守恆定律**（連續性方程 $\nabla\cdot\vec{J} + \dfrac{\partial\rho}{\partial t} = 0$），因此 $\vec{A}$ 與 $\phi$ 歸根結底不可能真正獨立。

### 特色 5：剩餘規範自由度——「選定」羅倫茲規範並未唯一決定 $\left(\vec{A},\phi\right)$
[▶ 39:23](https://youtu.be/DxJ4LajS9bg?t=2363) 即使已選定羅倫茲規範，對應同一物理場的 $\left(\vec{A},\phi\right)$ 仍有**無窮多組**！
- 若舊勢 $\left(\vec{A},\phi\right)$ 滿足羅倫茲規範，作規範變換 $\vec{A}' = \vec{A} + \nabla\psi,\; \phi' = \phi - \frac{\partial\psi}{\partial t}$，只要生成函數 $\psi\left(\vec{r},t\right)$ 滿足**齊次波動方程**：
  $$\square\psi = \nabla^2\psi - \frac{1}{c^2}\frac{\partial^2\psi}{\partial t^2} = 0$$
  則新勢 $\left(\vec{A}',\phi'\right)$ 依然滿足羅倫茲規範！

> 以下**不是逐字稿內容**，是依規範變換式與講者於 [▶ 40:56](https://youtu.be/DxJ4LajS9bg?t=2456)–[▶ 42:26](https://youtu.be/DxJ4LajS9bg?t=2546) 留給學生自行驗算之提示補寫的兩行驗證：
> $$\nabla\cdot\vec{A}' + \frac{1}{c^2}\frac{\partial\phi'}{\partial t} = \underbrace{\left(\nabla\cdot\vec{A} + \frac{1}{c^2}\frac{\partial\phi}{\partial t}\right)}_{=\,0} + \left(\nabla^2\psi - \frac{1}{c^2}\frac{\partial^2\psi}{\partial t^2}\right) = \square\psi = 0 \qquad \checkmark$$

- 因為 $\square$ 不可逆，$\square\psi = 0$ 有無窮多個行為良好的非零解，故羅倫茲規範並非從無窮大集合中只挑出「唯一一組」，而是挑出一個**仍含無窮多元素的子集合**（講者舉例：全體整數 $\mathbb{Z}$ 是全體實數 $\mathbb{R}$ 的真子集合，但兩者元素皆為無窮多個）。因此所謂「選定羅倫茲規範」，僅指選定其規範定義式本身。

### 特色 6：數學形式具有羅倫茲協變性（最受歡迎的真正原因）
[▶ 44:58](https://youtu.be/DxJ4LajS9bg?t=2698) 羅倫茲規範定義式 $\nabla\cdot\vec{A} + \dfrac{1}{c^2}\dfrac{\partial\phi}{\partial t} = 0$（與達朗貝爾算符 $\square$）在狹義相對論中具有**羅倫茲協變性**（Lorentz covariance，不同慣性參考系間保持相同形式）。講者預告這才是物理學家最偏愛羅倫茲規範的根本原因，完整闡釋將留待下學期狹義相對論課程（電磁學（四））。

---

## 四、本集重點總整理

| 項目 | 公式與要點 |
| :--- | :--- |
| 達朗貝爾算符 | $\square \equiv \nabla^2 - \dfrac{1}{c^2}\dfrac{\partial^2}{\partial t^2}$ |
| 一般電磁勢運動方程 | $\square\vec{A} - \nabla\left(\nabla\cdot\vec{A} + \dfrac{1}{c^2}\dfrac{\partial\phi}{\partial t}\right) = -\mu_0\vec{J}$；$\square\phi + \dfrac{\partial}{\partial t}\left(\nabla\cdot\vec{A} + \dfrac{1}{c^2}\dfrac{\partial\phi}{\partial t}\right) = -\dfrac{\rho}{\varepsilon_0}$ |
| 羅倫茲規範定義式 | $\nabla\cdot\vec{A}\left(\vec{r},t\right) + \dfrac{1}{c^2}\dfrac{\partial\phi\left(\vec{r},t\right)}{\partial t} = 0$（全時空恆成立） |
| 羅倫茲規範運動方程 | $\square\vec{A} = -\mu_0\vec{J}$、$\square\phi = -\dfrac{\rho}{\varepsilon_0}$（4 條去耦合且同形的有源波動方程） |
| 剩餘規範自由度 | 凡滿足 $\square\psi = 0$ 之生成函數皆保持羅倫茲規範不變（仍為無窮多組之子集合） |
| 物理實質與根本優勢 | 物理上由局域電荷守恆聯繫 $\vec{A},\phi$；根本優勢為狹義相對論下的**羅倫茲協變性** |

---

## 五、待確認事項

無（本集所有公式、符號與六大特色均已依逐字稿與 Griffiths §10.1 核對無誤；待第 140 集完稿後將補齊下一集導覽列連結）。

---

← 上一集：[138（電磁勢與規範變換）](138-potentials-and-gauge-transformations.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[140（羅倫茲規範（續））](140-lorenz-gauge-2.md) →
