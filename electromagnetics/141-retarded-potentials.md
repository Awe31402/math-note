---
course: 電磁學（三）
episode: 141
lecture: 14-2 電磁勢的推遲解
date: 2022-01-06
video: https://www.youtube.com/watch?v=7wqpN2m5AqI
notes: 141-retarded-potentials.md
---

← 上一集：[140（羅倫茲規範（續））](140-lorenz-gauge-2.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[142（輻射場的表示式與電偶極輻射）](142-radiation-fields-and-electric-dipole.md) →

# 第 141 集：14-2 電磁勢的推遲解

- **影片**：[中興大學物理系 電磁學(三)14-2電磁勢的推遲解](https://www.youtube.com/watch?v=7wqpN2m5AqI)（片長 `54:10`，上傳日期 `2022-01-06`）
- **講者**：中興大學物理系教授（依第 52 集 `28:20`、第 65 集 `55:00`、第 102 集 `16:06`、第 106 集 `35:25` 與第 112 集 `46:37` 字幕推定為林立教授，待確認，見第 1 集）
- **對應教材**：Griffiths, *Introduction to Electrodynamics*, 4th Ed., §10.2.1–10.2.2（pp. 444–449，推遲勢 Eqs. 10.26 與推導傑菲緬科方程前段；格林函數法則為物理數學延伸）
- **主要內容**：先訂正第 140 集不定偏積分啞變數 $t'$ 的小筆誤，隨即以**格林函數法**（Green's function method）求解羅倫茲規範下達朗貝爾算符 $\square$ 的有源波動方程，直接導出純量勢 $\phi$ 與向量勢 $\vec{A}$ 的**推遲解**（retarded potentials），深入闡釋**推遲時刻** $t_r = t - \left|\vec{r}-\vec{r}'\right|/c$ 與因果律、有限光速的物理關聯（並對照庫侖規範）；後半堂展開由推遲勢求物理場 $\vec{E}, \vec{B}$ 的三項運算：$\nabla\phi$（透過 $t_r$ 套用連鎖律）、$\partial_t\vec{A}$ 以及 $\nabla\times\vec{A}$ 的乘積律展開。

> [!NOTE]
> **⚠️ 逐字稿缺字／板書靜默說明**：本集有多段安靜書寫板書空檔出現 Whisper 靜默幻覺（如 `13:27–13:57`、`22:03–23:33`、`27:23`、`37:28–38:58`、`47:09`、`48:39`、`51:34–52:34` 之「中文字幕提供」「請不吝點讚訂閱」「謝謝觀看」「Thank you」等）。各段推導細節（包括格林函數係數 $\frac{c}{4\pi}$ 與 $\delta$ 函數提出 $\frac{1}{c}$ 約分、$t'$ 積分上限與 $t_r < t$ 檢驗、$\nabla\rho\left(\vec{r}',t_r\right)$ 連鎖律 $x$ 分量示範及 $\nabla\times\vec{A}$ 展開）皆由講者詳細口述，無實質缺漏。

---

## 一、前集筆誤訂正與格林函數法簡介

### 1.1 第 140 集不定偏積分啞變數訂正

[▶ 00:00](https://youtu.be/7wqpN2m5AqI?t=0) 開場先更正上一節（第 140 集）討論無源區羅倫茲規範進一步簡化時，對生成函數 $\chi\left(\vec{r},t\right)$ 作不定偏積分（將 $x, y, z$ 凍結為旁觀者、僅對時間積分）的一處筆誤：積分號內的啞變數應寫作 $t'$ 而非 $t$（已被學生當場抓包更正）。

### 1.2 達朗貝爾算符的格林函數

[▶ 02:03](https://youtu.be/7wqpN2m5AqI?t=123) 正式進入**電磁輻射**專題（再次提醒：自第 138 集起已恢復**實數表示法**，並全程採用**羅倫茲規範**）。四條同形有源波動方程（$\phi$ 一條、$\vec{A}$ 三分量各一條）統寫為：

$$\square\psi\left(\vec{r},t\right) = -f\left(\vec{r},t\right), \qquad \square \equiv \nabla^2 - \frac{1}{c^2}\frac{\partial^2}{\partial t^2}$$

其中對 $\psi = \phi$ 取 $f = \rho/\varepsilon_0$；對 $\psi = A_i$ 取 $f = \mu_0 J_i$。

[▶ 04:05](https://youtu.be/7wqpN2m5AqI?t=245) 講者不走課本較冗長的路徑，改以**格林函數法**（Green's function method，細節見講者「物理數學（二）」課程後半段）一次求解。由於古典電磁學是線性理論，非齊次線性偏微分方程的解可由**單位強度時空點源所產生的場**（即格林函數 $G$）疊加而成：

$$\square G\left(\vec{r},t;\,\vec{r}',t'\right) = -\delta^{(3)}\left(\vec{r} - \vec{r}'\right)\delta\left(t - t'\right)$$

一旦已知 $G$，原方程之解立刻寫作四維時空積分：

$$\psi\left(\vec{r},t\right) = \int d^3r'\int_{-\infty}^{\infty} dt'\,G\left(\vec{r},t;\,\vec{r}',t'\right)f\left(\vec{r}',t'\right)$$

[▶ 08:13](https://youtu.be/7wqpN2m5AqI?t=493) **直接代回驗證**：在場與源行為良好的前提下，$\square$（僅對場點座標 $\vec{r}, t$ 偏微）可移入積分號內直接作用於 $G$，帶出 $-\delta^{(3)}\left(\vec{r}-\vec{r}'\right)\delta\left(t-t'\right)$，積分後立刻還原 $-f\left(\vec{r},t\right)$。

[▶ 10:55](https://youtu.be/7wqpN2m5AqI?t=655) 利用傅立葉變換與複變函數之留數定理（見物理數學（二）），求得達朗貝爾算符的**推遲格林函數**為：

> 以下**不是逐字稿內容**，是依物理數學標準推遲格林函數與講者於 [▶ 15:33](https://youtu.be/7wqpN2m5AqI?t=933)–[▶ 21:28](https://youtu.be/7wqpN2m5AqI?t=1288) 逐項操作係數 $\frac{c}{4\pi}$、階躍條件 $t > t'$ 與 $\delta\left(\left|\vec{r}-\vec{r}'\right| - c\left(t-t'\right)\right)$ 還原的板書式：

$$G\left(\vec{r},t;\,\vec{r}',t'\right) = \begin{cases} \dfrac{c}{4\pi\left|\vec{r} - \vec{r}'\right|}\,\delta\left(\left|\vec{r} - \vec{r}'\right| - c\left(t - t'\right)\right), & t > t' \\ 0, & t < t' \end{cases}$$

此格林函數本身即刻畫了雙重**因果律**（causality）：
1. 當 $t < t'$ 時 $G \equiv 0$：在源起作用之前，不可能先出現場（果不可先於因）；
2. 當 $t > t'$ 時仍須滿足 $\delta$ 函數條件 $\left|\vec{r}-\vec{r}'\right| = c\left(t - t'\right)$：即使在源起作用之後，影響也必須以有限速率（真空光速 $c$）傳播過距離 $\left|\vec{r}-\vec{r}'\right|$ 後，場點才會感受到。

---

## 二、電磁勢的推遲解（Retarded Potentials）

### 2.1 代入格林函數完成時間積分

[▶ 14:27](https://youtu.be/7wqpN2m5AqI?t=867) 以純量勢 $\phi\left(\vec{r},t\right)$ 為例（向量勢 $\vec{A}$ 三分量完全比照辦理）：
1. 因 $t' > t$ 區間內 $G \equiv 0$，對 $t'$ 的積分上限由 $+\infty$ 縮減為 $t$：
   $$\phi\left(\vec{r},t\right) = \frac{c}{4\pi\varepsilon_0}\int d^3r'\frac{1}{\left|\vec{r} - \vec{r}'\right|}\int_{-\infty}^{t} dt'\,\rho\left(\vec{r}',t'\right)\delta\left(\left|\vec{r} - \vec{r}'\right| - c\left(t - t'\right)\right)$$
2. [▶ 19:54](https://youtu.be/7wqpN2m5AqI?t=1194) 整理 $\delta$ 函數對積分變數 $t'$ 的寫法（利用 $\delta\left(a x\right) = \frac{1}{\left|a\right|}\delta\left(x\right)$ 且光速 $c > 0$）：
   $$\delta\left(c t' - c t + \left|\vec{r} - \vec{r}'\right|\right) = \frac{1}{c}\delta\left(t' - \left(t - \frac{\left|\vec{r} - \vec{r}'\right|}{c}\right)\right)$$
   提出的 $\frac{1}{c}$ 恰與分子的 $c$ 約分消去！
3. [▶ 24:35](https://youtu.be/7wqpN2m5AqI?t=1475) 檢驗 $\delta$ 函數奇點是否落在積分區間 $\left(-\infty, t\right]$ 內：因為 $\dfrac{\left|\vec{r}-\vec{r}'\right|}{c} \ge 0$，故 $t' = t - \dfrac{\left|\vec{r}-\vec{r}'\right|}{c} \le t$ 確實落於積分範圍內！完成 $t'$ 積分即得羅倫茲規範下電磁勢的**推遲解**（Griffiths Eqs. 10.26）：

$$\phi\left(\vec{r},t\right) = \frac{1}{4\pi\varepsilon_0}\int \frac{\rho\left(\vec{r}',\,t_r\right)}{\left|\vec{r} - \vec{r}'\right|}\,d^3r', \qquad \vec{A}\left(\vec{r},t\right) = \frac{\mu_0}{4\pi}\int \frac{\vec{J}\left(\vec{r}',\,t_r\right)}{\left|\vec{r} - \vec{r}'\right|}\,d^3r'$$

其中 $t_r$ 定義為**推遲時刻**（retarded time；下標 $r$ 代表 retardation / retarded，講者偏好記為 $t_r$ 以免與積分啞變數 $t'$ 混淆）：

$$t_r \equiv t - \frac{\left|\vec{r} - \vec{r}'\right|}{c}$$

### 2.2 物理詮釋：為何稱為「推遲」？與庫侖規範之對比

[▶ 29:26](https://youtu.be/7wqpN2m5AqI?t=1766)–[▶ 36:34](https://youtu.be/7wqpN2m5AqI?t=2194) 解讀上述公式應「由右往左」：
- 在源點 $\vec{r}'$ 於時刻 $t'$ 出現的電荷／電流源（因），將影響以真空光速 $c$ 向四面八方傳出，傳抵場點 $\vec{r}$ 產生場（果）的時刻必為稍後的 $t = t' + \dfrac{\left|\vec{r}-\vec{r}'\right|}{c}$——**場點感受到影響的時刻相對於源點時刻被推遲了 $\dfrac{\left|\vec{r}-\vec{r}'\right|}{c}$**；
- 反過來看，在場點 $\vec{r}$ 於觀測時刻 $t$ 量得的勢，是由所有源點 $\vec{r}'$ 在各自較早的時刻 $t_r = t - \dfrac{\left|\vec{r}-\vec{r}'\right|}{c}$ 的狀態線性疊加而成。若假想光速無窮大，則推遲量為零（$t_r = t$），退回靜電／靜磁的瞬時感覺。

[▶ 38:58](https://youtu.be/7wqpN2m5AqI?t=2338) **與庫侖規範對照**：上一集庫侖規範下的純量勢解中完全看不見推遲時刻 $t_r$，表面上看似瞬時傳遞、違反因果律（因 $\phi, \vec{A}$ 僅為輔助場，只要最終合成的物理場 $\vec{E}, \vec{B}$ 遵守因果律即可）。但在羅倫茲規範中，從頭到尾連輔助場層級都清楚呈現因果律，這也是物理學家偏愛羅倫茲規範的重要原因之一。

---

## 三、由推遲勢計算物理場 $\vec{E}, \vec{B}$ 的偏微分運算

[▶ 41:04](https://youtu.be/7wqpN2m5AqI?t=2464) 接下來準備將推遲勢代回 $\vec{E} = -\nabla\phi - \dfrac{\partial\vec{A}}{\partial t}$ 與 $\vec{B} = \nabla\times\vec{A}$，需分別計算 $\nabla\phi$、$\dfrac{\partial\vec{A}}{\partial t}$ 與 $\nabla\times\vec{A}$。

### 3.1 計算 $\nabla\phi\left(\vec{r},t\right)$：對隱藏於 $t_r$ 的場點座標用連鎖律

[▶ 41:34](https://youtu.be/7wqpN2m5AqI?t=2494) 梯度算符 $\nabla$ 僅對**場點座標** $\vec{r} = \left(x,y,z\right)$ 偏微，移入積分號內後依乘積律分為兩項：

$$\nabla\phi\left(\vec{r},t\right) = \frac{1}{4\pi\varepsilon_0}\int \left[\rho\left(\vec{r}',t_r\right)\nabla\left(\frac{1}{\left|\vec{r} - \vec{r}'\right|}\right) + \frac{1}{\left|\vec{r} - \vec{r}'\right|}\nabla\rho\left(\vec{r}',t_r\right)\right]\,d^3r'$$

1. **第一項**：靜電學熟知公式 $\nabla\left(\dfrac{1}{\left|\vec{r}-\vec{r}'\right|}\right) = -\dfrac{\vec{r}-\vec{r}'}{\left|\vec{r}-\vec{r}'\right|^3}$。
2. **第二項（關鍵細節）**：[▶ 42:34](https://youtu.be/7wqpN2m5AqI?t=2554) 切勿以為 $\rho\left(\vec{r}',t_r\right)$ 不含 $\vec{r}$！**場點座標 $\vec{r}$ 隱藏在推遲時刻 $t_r = t - \dfrac{\left|\vec{r}-\vec{r}'\right|}{c}$ 之內！** 以 $x$ 分量示範連鎖律（並注意因 $t_r = t - \text{常數}(\vec{r},\vec{r}')$，故 $\dfrac{\partial}{\partial t_r} = \dfrac{\partial}{\partial t}$）：
   $$\frac{\partial}{\partial x}\rho\left(\vec{r}',t_r\right) = \frac{\partial\rho}{\partial t_r}\frac{\partial t_r}{\partial x} = \frac{\partial\rho}{\partial t}\left(-\frac{1}{c}\frac{x - x'}{\left|\vec{r} - \vec{r}'\right|}\right)$$
   $y, z$ 分量比照辦理，合成向量式：
   $$\nabla\rho\left(\vec{r}',t_r\right) = -\frac{1}{c}\frac{\partial\rho\left(\vec{r}',t_r\right)}{\partial t}\,\frac{\vec{r} - \vec{r}'}{\left|\vec{r} - \vec{r}'\right|}$$

合併兩項得 $\nabla\phi\left(\vec{r},t\right)$：

$$\nabla\phi\left(\vec{r},t\right) = -\frac{1}{4\pi\varepsilon_0}\int \left[\frac{\rho\left(\vec{r}',t_r\right)}{\left|\vec{r} - \vec{r}'\right|^2} + \frac{1}{c\left|\vec{r} - \vec{r}'\right|}\frac{\partial\rho\left(\vec{r}',t_r\right)}{\partial t}\right]\frac{\vec{r} - \vec{r}'}{\left|\vec{r} - \vec{r}'\right|}\,d^3r'$$

> **【跨集板書勘誤附註，見[第 142 集](142-radiation-fields-and-electric-dipole.md) `21:26–25:29`】**：講者於次堂透過量綱分析發現，本集尾段抄寫 $\nabla\phi$ 第二項時在黑板上漏寫了一個 $\frac{1}{c}$ 與分母的一次方（以向量 $\vec{\mathscr{R}} = \vec{r}-\vec{r}'$ 書寫時應為 $\frac{\dot{\rho}\vec{\mathscr{R}}}{c\mathscr{R}^2} = \frac{\dot{\rho}\hat{\mathscr{R}}}{c\mathscr{R}}$）；本筆記上式已直接給出量綱正確之完整表達式。

### 3.2 計算 $\dfrac{\partial\vec{A}\left(\vec{r},t\right)}{\partial t}$

[▶ 48:39](https://youtu.be/7wqpN2m5AqI?t=2919) 此項最為直接：被積函數中唯有 $t_r$ 含時間 $t$，且 $\dfrac{\partial}{\partial t} = \dfrac{\partial}{\partial t_r}$，故：

$$\frac{\partial\vec{A}\left(\vec{r},t\right)}{\partial t} = \frac{\mu_0}{4\pi}\int \frac{1}{\left|\vec{r} - \vec{r}'\right|}\frac{\partial\vec{J}\left(\vec{r}',t_r\right)}{\partial t}\,d^3r' = \frac{\mu_0}{4\pi}\int \frac{1}{\left|\vec{r} - \vec{r}'\right|}\frac{\partial\vec{J}\left(\vec{r}',t_r\right)}{\partial t_r}\,d^3r'$$

（將 $-\nabla\phi$ 與 $-\dfrac{\partial\vec{A}}{\partial t}$ 相加，即將於下集給出電場的傑菲緬科方程。）

### 3.3 開始計算 $\vec{B} = \nabla\times\vec{A}$

[▶ 51:04](https://youtu.be/7wqpN2m5AqI?t=3064) 將旋度移入積分號內，套用電磁學（一）向量微積分乘積律 $\nabla\times\left(f\vec{v}\right) = \left(\nabla f\right)\times\vec{v} + f\left(\nabla\times\vec{v}\right)$：

$$\vec{B}\left(\vec{r},t\right) = \frac{\mu_0}{4\pi}\int \left[\nabla\left(\frac{1}{\left|\vec{r} - \vec{r}'\right|}\right)\times\vec{J}\left(\vec{r}',t_r\right) + \frac{1}{\left|\vec{r} - \vec{r}'\right|}\nabla\times\vec{J}\left(\vec{r}',t_r\right)\right]\,d^3r'$$

第一項代入 $\nabla\left(\dfrac{1}{\left|\vec{r}-\vec{r}'\right|}\right) = -\dfrac{\vec{r}-\vec{r}'}{\left|\vec{r}-\vec{r}'\right|^3}$；第二項 $\nabla\times\vec{J}\left(\vec{r}',t_r\right)$ 之連鎖律計算留待下一集（第 142 集）接續完成。

---

## 四、本集重點總整理

| 主題 | 公式與重點 |
| :--- | :--- |
| 達朗貝爾推遲格林函數 | $G\left(\vec{r},t;\vec{r}',t'\right) = \dfrac{c}{4\pi\left|\vec{r}-\vec{r}'\right|}\delta\left(\left|\vec{r}-\vec{r}'\right| - c\left(t-t'\right)\right)$（$t > t'$），$0$（$t < t'$） |
| 推遲勢（羅倫茲規範） | $\phi\left(\vec{r},t\right) = \dfrac{1}{4\pi\varepsilon_0}\displaystyle\int\dfrac{\rho\left(\vec{r}',t_r\right)}{\left|\vec{r}-\vec{r}'\right|}d^3r'$；$\vec{A}\left(\vec{r},t\right) = \dfrac{\mu_0}{4\pi}\displaystyle\int\dfrac{\vec{J}\left(\vec{r}',t_r\right)}{\left|\vec{r}-\vec{r}'\right|}d^3r'$，$t_r = t - \dfrac{\left|\vec{r}-\vec{r}'\right|}{c}$ |
| 推遲梯度關鍵公式 | $\nabla\rho\left(\vec{r}',t_r\right) = -\dfrac{1}{c}\dfrac{\partial\rho\left(\vec{r}',t_r\right)}{\partial t}\dfrac{\vec{r}-\vec{r}'}{\left|\vec{r}-\vec{r}'\right|}$（場點 $\vec{r}$ 藏在 $t_r$ 中！） |
| $\nabla\phi$ 與 $\partial_t\vec{A}$ | 完整推得，下集接續算完 $\nabla\times\vec{J}\left(\vec{r}',t_r\right)$ 即得傑菲緬科方程與輻射場 |

---

## 五、待確認事項

無（本集開場對第 140 集積分啞變數 $t'$ 之訂正已同步附註於 [第 140 集](140-lorenz-gauge-2.md)；待第 142 集完稿後將補齊下一集導覽列連結）。

---

← 上一集：[140（羅倫茲規範（續））](140-lorenz-gauge-2.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[142（輻射場的表示式與電偶極輻射）](142-radiation-fields-and-electric-dipole.md) →
