---
course: 非線性控制系統（陽明交大機械系，程登湖，106 學年度）
episode: 3
lecture: Lec03（第一週 2/2）
date: Week 1
video: https://youtu.be/UHkg4Jo_9H8
notes: 課本 `Khalil` 3rd ed. §1.1（pp. 3–4）、§2.1（pp. 37–44）
---

# 第 3 集 · 第一週 (2/2)：平衡點穩定性、二階線性相平面分類與可控性導論 [▶ 影片](https://youtu.be/UHkg4Jo_9H8)

← 上一集：[02](02-linear-review-phase-portraits-and-autonomous-systems.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[04](04-nonlinear-controllability-and-lie-brackets.md) →

> **課程**：非線性控制系統（Nonlinear Control Systems），國立陽明交通大學（原交通大學 106 學年度）機械工程學系 — 第 3 集
> **講者**：程登湖教授
> **來源**：YouTube 錄影逐字稿（42:54，whisper large-v3-turbo，英語為主、36:50 後穿插中文）＋ 影片投影片／黑板畫面核對 ＋ 課本 `Khalil` 3rd ed. §1.1（pp. 3–4）、§2.1（pp. 37–44）
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課本補充】` 指定課本 Khalil 3rd ed. 有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「equilibrium point」常聽成「equivalent point／ecclain point／equine point／Green point」、「phase portrait」聽成「fast portrait／face post rate／fast pulse rate」、「arrow / magnitude」於 05:55 聽成「error / magnetic」、「A matrix」聽成「Air Matrix」、「influence」於 36:30–39:40 聽成「inference」、「controllability」於 00:05 聽成「possibilities」、「TurtleBot」於 41:30 聽成「turtle bar」。以下正文均已依投影片、黑板畫面與控制術語還原。

> 這一集完成第一週後半（2/2）的理論基礎並銜接第二週可控性主題：先嚴格定義**平衡點**（$f\left(x_e\right) = 0$）並推導一維系統的**偏導數穩定判別法**（$\left.\partial f/\partial x\right|_{x_e} \lessgtr 0$）；接著系統分類二階線性系統 $\dot{x} = Ax$ 的**四大類特徵值與對應相平面圖**；再以具體數值相平面對比**自治與非自治系統**隨時間的演變差異；最後從物理時間步進（$t_0 \to t_1 \to t_2$）剖析線性系統**可控性矩陣** $C = \left[B\ AB\ \cdots\right]$ 為何能判別可控性，並引出非線性控制仿射系統 $\dot{x} = f\left(x\right) + g\left(x\right)u$ 的車輛可控性問題。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 平衡點的定義與求解](#1-平衡點的定義與求解)
- [2. 一維系統平衡點的穩定性判別（偏導數法）](#2-一維系統平衡點的穩定性判別偏導數法)
  - [2.1 由向量場與微小擾動推導 $\partial f/\partial x$ 判據](#21-由向量場與微小擾動推導-partial-fpartial-x-判據)
  - [2.2 三個例題的平衡點穩定性檢驗](#22-三個例題的平衡點穩定性檢驗)
- [3. 二階線性系統 $\dot{x} = Ax$ 的相平面圖分類](#3-二階線性系統-dotx--ax-的相平面圖分類)
  - [3.1 一階與二階線性系統的矩陣表示與特徵值類比](#31-一階與二階線性系統的矩陣表示與特徵值類比)
  - [3.2 四大類特徵值的相平面分類](#32-四大類特徵值的相平面分類)
- [4. 自治與非自治系統相平面圖的時間演變對比](#4-自治與非自治系統相平面圖的時間演變對比)
- [5. 線性系統的可控性（Controllability）與物理意義](#5-線性系統的可控性controllability與物理意義)
  - [5.1 可控性判別準則與雙積分器範例](#51-可控性判別準則與雙積分器範例)
  - [5.2 由時間步進 $t_0 \to t_1 \to t_2$ 理解 $B$ 與 $AB$ 的物理意義](#52-由時間步進-t_0-to-t_1-to-t_2-理解-b-與-ab-的物理意義)
  - [5.3 不可控反例：對調 $B$ 的元素](#53-不可控反例對調-b-的元素)
- [6. 非線性系統可控性導論與輪式車輛範例](#6-非線性系統可控性導論與輪式車輛範例)
- [7. 一頁速查表](#7-一頁速查表)
- [8. 與後續集數的連結](#8-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本 |
|---|---|---|
| 平衡點定義與三道一維求解例題 | [▶ 00:00](https://youtu.be/UHkg4Jo_9H8?t=0) | `Khalil` §1.1（p. 3） |
| 一維平衡點穩定性：向量場與偏導數 $\partial f/\partial x$ 判別 | [▶ 04:45](https://youtu.be/UHkg4Jo_9H8?t=285) | `Khalil` §1.1 延伸（一維線性化） |
| 二階線性系統 $\dot{x} = Ax$ 與四大類特徵值相平面 | [▶ 12:00](https://youtu.be/UHkg4Jo_9H8?t=720) | `Khalil` §2.1（pp. 37–44） |
| 自治 vs. 非自治系統於 $t = 0, 1, 2$ 的相平面飄移對比 | [▶ 25:45](https://youtu.be/UHkg4Jo_9H8?t=1545) | `Khalil` §1.1（pp. 2–3） |
| 線性非時變系統可控性與 $C = \left[B\ AB\ \cdots\right]$ 物理解釋 | [▶ 27:25](https://youtu.be/UHkg4Jo_9H8?t=1645) | 線性系統理論回顧 |
| 非線性系統可控性導論與車輛（有無轉向）模型 | [▶ 40:40](https://youtu.be/UHkg4Jo_9H8?t=2440) | 銜接第二週（Lec04–05） |

---

## 1. 平衡點的定義與求解

[▶ 00:00](https://youtu.be/UHkg4Jo_9H8?t=0)

承接上一集，線性系統通常只有單一平衡點，非線性系統則可能有多個平衡點且穩定性各異。在討論穩定性之前，必須先找出系統所有的平衡點。

### 平衡點（Equilibrium Point）定義

[▶ 01:02](https://youtu.be/UHkg4Jo_9H8?t=62) 對自治系統 $\dot{x} = f\left(x\right)$：

> **定義**：若系統從某一點 $x_e$ 出發後，在所有時間 $t$ 都會停留在 $x_e$ 不動（stays at $x_e,\ \forall t$），則稱 $x_e$ 為此系統的**平衡點（equilibrium point）**。

**物理意義與求解條件**：因為 $\dot{x}$ 代表狀態的變化速率（速度），要使狀態永遠不動，必滿足 $\dot{x} = 0$，亦即：

$$
f\left(x_e\right) = 0
$$

（對應 `Khalil` §1.1, p. 3，課本記平衡點為 $x^*$。）

### 三道求解範例（投影片 `03/00080.jpg`）

[▶ 01:25](https://youtu.be/UHkg4Jo_9H8?t=85)

1. **例 1（線性 ODE）**：$\dot{x} = -x$，即 $f\left(x\right) = -x$。
   $$
   f\left(x_e\right) = -x_e = 0 \implies x_e = 0
   $$
   僅有**唯一一個**平衡點。

2. **例 2（非線性 ODE）**：$\dot{x} = -\cos\left(x\right)$，即 $f\left(x\right) = -\cos\left(x\right)$。
   $$
   f\left(x_e\right) = -\cos\left(x_e\right) = 0 \implies x_e = \frac{2n + 1}{2}\pi, \qquad n \in \mathbb{Z}
   $$
   存在**無窮多個**平衡點（$\pm\dfrac{\pi}{2}, \pm\dfrac{3\pi}{2}, \dots$）。

3. **例 3（非線性 ODE）**：$\dot{x} = -x + x^2$，即 $f\left(x\right) = -x + x^2$（含二次項 $x^2$ 故為非線性）。
   $$
   f\left(x_e\right) = -x_e + x_e^2 = x_e\left(x_e - 1\right) = 0 \implies x_e = 0,\ 1
   $$
   共有**兩個**平衡點。

---

## 2. 一維系統平衡點的穩定性判別（偏導數法）

[▶ 04:45](https://youtu.be/UHkg4Jo_9H8?t=285)

找出平衡點後，如何判斷每一個平衡點是穩定或不穩定？針對一維自治系統 $\dot{x} = f\left(x\right)$，投影片（`03/00300.jpg`）給出**偏導數判別準則**：

$$
\begin{cases}
\left.\dfrac{\partial f}{\partial x}\right|_{x_e} < 0 & \Longrightarrow \quad \text{穩定（Stable）}, \\[8pt]
\left.\dfrac{\partial f}{\partial x}\right|_{x_e} = 0 & \Longrightarrow \quad \text{無法直接判定，須看更高階項（Need higher order）}, \\[8pt]
\left.\dfrac{\partial f}{\partial x}\right|_{x_e} > 0 & \Longrightarrow \quad \text{不穩定（Unstable）}.
\end{cases}
$$

### 2.1 由向量場與微小擾動推導 $\partial f/\partial x$ 判據

[▶ 05:25](https://youtu.be/UHkg4Jo_9H8?t=325)

1. **相平面圖與零向量判讀**：
   - 相平面圖上的每個箭頭代表該點的速度向量（箭頭方向為速度方向，長度代表大小）。
   - 在平衡點處速度為 $0$，沒有箭頭（靜止不動）。
   - 若兩側箭頭皆指向平衡點（inwards）則為穩定；皆背離平衡點向外（outwards）則為不穩定。

2. **一維向量場實作（以 $\dot{x} = -x$ 為例）**（[▶ 07:45](https://youtu.be/UHkg4Jo_9H8?t=465)）：
   - 在 $x = -1$ 處：$\dot{x} = -\left(-1\right) = +1$（向右，大小 $1$）。
   - 在 $x = 1$ 處：$\dot{x} = -1$（向左，大小 $1$）。
   - 在 $x = 0$ 處：$\dot{x} = 0$（平衡點，速度為 $0$）。
   - 兩側箭頭都指向 $0$，故 $x_e = 0$ 穩定。

3. **為什麼要看 $\left.\dfrac{\partial f}{\partial x}\right|_{x_e}$ 的正負號？**（[▶ 09:30](https://youtu.be/UHkg4Jo_9H8?t=570)）：
   - 在平衡點 $x_e = 0$ 本身處速度 $f\left(0\right) = 0$，看不出往哪動。我們給它一個極小的正向擾動 $\Delta x$（使狀態移到 $x_e + \Delta x$），觀察速度的變化量 $\Delta f = f\left(x_e + \Delta x\right) - f\left(x_e\right)$：
     $$
     \left.\frac{\partial f}{\partial x}\right|_{x_e} \approx \frac{\Delta f}{\Delta x} = \frac{f\left(\Delta x\right) - f\left(0\right)}{\Delta x} = \frac{-\Delta x - 0}{\Delta x} = -1 < 0
     $$
   - **物理意義**：偏導數為負代表當你往正方向推一點（$\Delta x > 0$），速度變化 $\Delta f < 0$ 會產生**反方向的回復速度**把狀態拉回原點，就像碗底的小球（a ball in a bowl）受擾後會自動滾回碗底；反之若偏導數為正，擾動後速度方向與位移同向，狀態會越跑越遠（不穩定）。

### 2.2 三個例題的平衡點穩定性檢驗

[▶ 11:20](https://youtu.be/UHkg4Jo_9H8?t=680) 承第 1 節三個例題（投影片 `03/00690.jpg`）：

| 例題 | 系統 $\dot{x} = f\left(x\right)$ | 偏導數 $\dfrac{\partial f}{\partial x}$ | 平衡點 $x_e$ | 代入結果與穩定性 |
|---|---|---|---|---|
| 例 1 | $\dot{x} = -x$ | $-1$ | $x_e = 0$ | $\left.\dfrac{\partial f}{\partial x}\right\rvert_{0} = -1 < 0$ → **穩定** |
| 例 2 | $\dot{x} = -\cos\left(x\right)$ | $\sin\left(x\right)$ | $x_e = \dfrac{2n+1}{2}\pi$ | $\sin\!\left(\dfrac{2n+1}{2}\pi\right) = \begin{cases} +1 & \left(n \text{ 為偶數，不穩定}\right) \\ -1 & \left(n \text{ 為奇數，穩定}\right) \end{cases}$ |
| 例 3 | $\dot{x} = -x + x^2$ | $-1 + 2x$ | $x_e = 0,\ 1$ | 在 $x_e = 0$ 為 $-1 < 0$（**穩定**）；在 $x_e = 1$ 為 $+1 > 0$（**不穩定**） |

---

## 3. 二階線性系統 $\dot{x} = Ax$ 的相平面圖分類

[▶ 12:00](https://youtu.be/UHkg4Jo_9H8?t=720)

考慮二階線性自治系統：

$$
\dot{x} = A x, \qquad x = \begin{bmatrix} x_1 \\ x_2 \end{bmatrix} \in \mathbb{R}^2, \quad A \in \mathbb{R}^{2 \times 2}
$$

因為 $A$ 是 $2 \times 2$ 實矩陣，必然具有**兩個特徵值（eigenvalues）** $\lambda_1, \lambda_2$。

### 3.1 一階與二階線性系統的矩陣表示與特徵值類比

[▶ 12:22](https://youtu.be/UHkg4Jo_9H8?t=742) 老師在黑板（`03/00890.jpg`）演示如何把二階聯立線性 ODE 整理成矩陣形式（並以汽車位置 $x_1$、速度 $x_2 = \dot{x}_1$ 說明狀態向量意義，接著另寫一組係數示例示範矩陣抽離）：

$$
\begin{cases}
\dot{x}_1 = -x_1 - x_2 \\
\dot{x}_2 = -x_1
\end{cases}
\quad\Longrightarrow\quad
\frac{d}{dt}\begin{bmatrix} x_1 \\ x_2 \end{bmatrix} = \begin{bmatrix} -1 & -1 \\ -1 & 0 \end{bmatrix}\begin{bmatrix} x_1 \\ x_2 \end{bmatrix}
\quad\Longrightarrow\quad
\dot{x} = A x
$$

（註：黑板左側同時寫了 $x_2 = \dot{x}_1$ 以舉例物理狀態，右側矩陣 $\begin{bmatrix} -1 & -1 \\ -1 & 0 \end{bmatrix}$ 則只是隨手挑選的係數矩陣用來示範把時間微分 $\frac{d}{dt}$ 提出來寫成 $\dot{x} = Ax$。）

**一階 vs. 二階穩定性類比**（[▶ 15:25](https://youtu.be/UHkg4Jo_9H8?t=925)）：
- **一階線性系統** $\dot{x} = a x$：解析解為 $x\left(t\right) = c e^{at}$。係數 $a < 0$（如 $a = -1$）時 $e^{-t} \to 0$ 系統穩定；$a > 0$（如 $a = +1$）時 $e^{+t} \to \infty$ 系統不穩定。
- **二階線性系統** $\dot{x} = A x$：係數從純量 $a$ 升級為 $2 \times 2$ 矩陣 $A$，決定穩定性的角色就由**特徵值 $\lambda_1, \lambda_2$** 接替——兩特徵值實部皆負則穩定；任一特徵值實部為正則不穩定。同樣地，若無控系統不穩定，可在右端加上控制輸入 $\dot{x} = Ax + Bu$（單輸入時 $B \in \mathbb{R}^{2 \times 1}$）來改變動態與相平面。

### 3.2 四大類特徵值的相平面分類

[▶ 18:40](https://youtu.be/UHkg4Jo_9H8?t=1120) 對應投影片 `03/00735.jpg` 與課本 `Khalil` §2.1（pp. 37–44），依 $A$ 的兩個特徵值型態分為四大類：

#### Case 1：兩個特徵值皆為實數（$\lambda_1, \lambda_2 \in \mathbb{R}$，相異非零）

[▶ 18:40](https://youtu.be/UHkg4Jo_9H8?t=1120)（黑板 `03/01140.jpg`、`03/01200.jpg`、`03/01300.jpg`；對應 `Khalil` §2.1 Case 1, pp. 38–40）：

1. **穩定節點（Stable Node，黑板寫 Stable Mode）**：$\lambda_1 < 0,\ \lambda_2 < 0$。
   - 向量場從各個方向一致匯聚回原點（沿慢特徵向量切入原點）。物理比喻：置於碗底的小球。
2. **不穩定節點（Unstable Node，黑板寫 Unstable Mode）**：$\lambda_1 > 0,\ \lambda_2 > 0$。
   - 向量場從原點向各個方向發散出去。物理比喻：置於倒扣碗頂的小球。
3. **鞍點（Saddle Point）**：$\lambda_1 \lambda_2 < 0$（一正一負，different signs）。
   - 介於穩定與不穩定之間：沿負特徵值對應的特徵向量方向會收斂回原點，但沿正特徵值方向會向外發散；一般初始點會先朝原點靠近再轉向發散（雙曲線狀軌跡）。
   - 老師在黑板畫出馬鞍面（一個方向像碗底、垂直方向像山頂），對應 `Khalil` p. 39 文字與 p. 40 Fig. 2.5。

#### Case 2：共軛複數特徵值（$\lambda_{1,2} = \alpha \pm \beta i,\ \beta \ne 0$）

[▶ 21:40](https://youtu.be/UHkg4Jo_9H8?t=1300)（黑板 `03/01360.jpg`；對應 `Khalil` §2.1 Case 2, pp. 40–41, Fig. 2.6–2.7）：

與實數特徵值最大的差別在於虛部 $\beta$ 造成**旋轉／螺旋（spiral）**現象，而穩定性由實部 $\alpha$ 決定：

1. **$\alpha < 0$（穩定焦點 Stable Focus）**：軌跡以螺旋狀向內盤旋收斂至原點。
2. **$\alpha > 0$（不穩定焦點 Unstable Focus）**：軌跡以螺旋狀向外發散遠離原點。
3. **$\alpha = 0$（純虛特徵值 $\pm \beta i$）**：軌跡為一系列同心閉合圓環／橢圓，既不收斂也不發散，停留在由初始條件決定的閉合軌道上持續振盪。
   - **來源對照**：老師於 [▶ 22:44](https://youtu.be/UHkg4Jo_9H8?t=1364) 口頭稱此振盪為「limit cycle oscillation」，並指出軌道大小取決於初始條件；依課本 `Khalil` §1.1（p. 4）與 §2.1（p. 40），線性純虛特徵值的閉合軌道因振幅**依賴初始條件**，正式名稱為**中心點（center）**，而**極限環（limit cycle）**專指非線性系統中振幅與頻率**獨立於初始條件**的孤立週期振盪。

#### Case 3：非零重根特徵值（Nonzero Multiple Eigenvalues，$\lambda_1 = \lambda_2 = \lambda \ne 0$）

[▶ 23:10](https://youtu.be/UHkg4Jo_9H8?t=1390)（黑板 `03/01435.jpg`；對應 `Khalil` §2.1 Case 3, pp. 41–42）：

1. **$\lambda_1 = \lambda_2 < 0$**：各方向呈直線射線狀徑向收斂回原點（穩定節點）。
2. **$\lambda_1 = \lambda_2 > 0$**：各方向呈直線射線狀徑向發散離開原點（不穩定節點）。

> 【課本補充】黑板畫的放射狀直線對應 `Khalil` p. 42 Fig. 2.8（實 Jordan 型非對角項 $k = 0$，具兩個線性獨立特徵向量）；`Khalil` p. 42 Fig. 2.9 另繪出 $k = 1$（僅一個特徵向量，軌跡呈扭曲節點狀）的情形，本集黑板未畫。

#### Case 4：一個或兩個特徵值為零（One or Both Eigenvalues Are Zero）

[▶ 24:05](https://youtu.be/UHkg4Jo_9H8?t=1445)（黑板 `03/01465.jpg`、`03/01515.jpg`；對應 `Khalil` §2.1 Case 4, pp. 42–44, Fig. 2.10–2.11）：

當 $A$ 有零特徵值時，平衡點不再是單一孤立點，而是一整條**平衡直線（equilibrium subspace，即 $A$ 的零空間）**，方向由 $\lambda = 0$ 的特徵向量決定：

1. **$\lambda_1 = 0,\ \lambda_2 < 0$**：所有軌跡沿著 $\lambda_2$ 對應特徵向量的單一方向，平行移動並**收斂**回該平衡直線。
2. **$\lambda_1 = 0,\ \lambda_2 > 0$**：所有軌跡沿著 $\lambda_2$ 對應特徵向量的方向，平行**向外發散**離開該平衡直線（不穩定）。（註：黑板一開始在 B 項誤寫成 $\lambda_2 < 0$，隨即改回 $\lambda_2 > 0$。）
3. **$\lambda_1 = \lambda_2 = 0$**（非零矩陣、重零特徵值）：
   - 落在特徵向量所張的平衡直線上的點滿足 $\dot{x} = 0$，會永遠停在原處不動。
   - 不在該直線上的點，則沿著**平行於平衡直線**的方向運動（直線兩側方向相反，一邊朝右上、一邊朝左下，越跑越遠，屬於不穩定；對應 `Khalil` p. 43–44 $\dot{z}_1 = z_2,\ \dot{z}_2 = 0 \implies z_1\left(t\right) = z_{10} + z_{20} t$ 與 Fig. 2.11）。

---

## 4. 自治與非自治系統相平面圖的時間演變對比

[▶ 25:45](https://youtu.be/UHkg4Jo_9H8?t=1545)

投影片（`03/01580.jpg`、`03/01625.jpg`）複習自治與非自治系統定義，並以具體二階系統對比兩者在 $t = 0, 1, 2$ 時相平面圖的變化：

| 比較項目 | 自治系統（Autonomous） | 非自治系統（Non-Autonomous） |
|---|---|---|
| 系統方程式 | $\begin{cases} \dot{x}_1 = -x_2 - x_1 \\ \dot{x}_2 = x_1 \end{cases}$ | $\begin{cases} \dot{x}_1 = -x_2 - x_1 \\ \dot{x}_2 = x_1 + t \end{cases}$ |
| $t = 0$ 時相平面 | 螺旋收斂至 $\left(0, 0\right)$ | 與左側**完全相同**（因 $+t = 0$） |
| $t = 1$ 時相平面 | **維持不變**（動態不隨時間變） | 收斂中心向**左上方移動** |
| $t = 2$ 時相平面 | **維持不變** | 收斂中心**繼續向左上方移動** |

> 以下**不是逐字稿內容**，是依右側非自治方程式推論的：將瞬時時間 $t$ 凍結並令 $\dot{x}_1 = \dot{x}_2 = 0$，可得瞬時靜止點滿足 $x_1 = -t,\ x_2 = -x_1 = t$，即 $\left(-t, t\right)$——這正解釋了為何在 $t = 0, 1, 2$ 時，投影片 `03/01625.jpg` 中的螺旋中心依序位於 $\left(0, 0\right) \to \left(-1, 1\right) \to \left(-2, 2\right)$，不斷往左上方飄移。

因此，非自治系統因向量場本身隨時間變動，控制器設計遠比自治系統棘手。

---

## 5. 線性系統的可控性（Controllability）與物理意義

[▶ 27:25](https://youtu.be/UHkg4Jo_9H8?t=1645)

### 5.1 可控性判別準則與雙積分器範例

考慮線性非時變（LTI）系統 $\dot{x} = Ax + Bu$（$x \in \mathbb{R}^n$，$A, B$ 為常數矩陣；單輸入時 $B$ 為行向量、$u$ 為純量，多輸入如雙關節機械手臂時 $B$ 為矩陣、$u$ 為向量）：

> **可控性引理（Controllability Lemma）**（投影片 `03/01655.jpg`）：
> 系統 $\dot{x} = Ax + Bu$ 為**可控（controllable）**，若且唯若（註：投影片簡寫為 `Controllable if C is full rank`，線性系統理論上為充要條件）可控性矩陣（controllability matrix）
> $$
> C \triangleq \begin{bmatrix} B & AB & A^2 B & \cdots & A^{n-1}B \end{bmatrix}
> $$
> 為**滿秩（full rank）**（即 $\mathrm{rank}\left(C\right) = n$）。

【口頭】大學線性控制常只背公式檢驗滿秩，本節深入解釋**為什麼 $C = \left[B\ AB\ \cdots\right]$ 滿秩就能代表所有狀態都可控**。

考慮二階雙積分器系統（如以油門控制加速度的汽車，或單關節機械手臂）：狀態為位置 $x$ 與速度 $\dot{x}$，

$$
\frac{d}{dt}\begin{bmatrix} x \\ \dot{x} \end{bmatrix} = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}\begin{bmatrix} x \\ \dot{x} \end{bmatrix} + \begin{bmatrix} 0 \\ 1 \end{bmatrix} u
\quad\Longleftrightarrow\quad
\begin{cases}
\dot{x} = \dot{x} \\
\ddot{x} = u
\end{cases}
$$

**目標**：單從方程式只看得出輸入 $u$ 直接決定加速度 $\ddot{x}$；我們想知道隨著時間推移，$u$ 能否同時操縱（steer / affect）**位置 $x$ 與速度 $\dot{x}$ 兩個狀態**。

### 5.2 由時間步進 $t_0 \to t_1 \to t_2$ 理解 $B$ 與 $AB$ 的物理意義

[▶ 31:15](https://youtu.be/UHkg4Jo_9H8?t=1875) 老師在黑板與投影片（`03/02160.jpg`、`03/02200.jpg`）分三個時間步驟推演：

1. **Step 1（$t = t_0$）**：
   $$
   \ddot{x}\left(t_0\right) = u
   $$
   輸入 $u$ 透過 $B = \begin{bmatrix} 0 \\ 1 \end{bmatrix}$ 進入第二式，直接控制加速度 $\ddot{x}$。

2. **Step 2（$t_1 = t_0 + \Delta t$）**：對加速度積分一小段時間 $\Delta t$，
   $$
   \dot{x}\left(t_1\right) \approx \dot{x}\left(t_0\right) + \ddot{x}\left(t_0\right)\Delta t
   $$
   只要 $u \ne 0$，加速度 $\ddot{x}\left(t_0\right) \ne 0$ 就會造成 $\dot{x}\left(t_1\right) \ne \dot{x}\left(t_0\right)$。因此 **$u$ 可以控制第二個狀態（速度 $\dot{x}$）**。
   - **對應矩陣第一行 $B$**：$B = \begin{bmatrix} 0 \\ 1 \end{bmatrix}$ 的第二個元素為 $1$，正表示輸入 $u$ 直接影響第二個狀態 $\dot{x}$。

3. **Step 3（$t_2 = t_1 + \Delta t$）**：再對速度積分一小段時間 $\Delta t$，
   $$
   x\left(t_2\right) \approx x\left(t_1\right) + \dot{x}\left(t_1\right)\Delta t
   $$
   因為前一步 $\dot{x}\left(t_1\right)$ 已受 $u$ 控制，只要 $\dot{x}\left(t_1\right) \ne 0$ 就能改變位移 $x\left(t_2\right)$。因此 **$u$ 也能間接控制第一個狀態（位置 $x$）**。
   - **對應矩陣第二行 $AB$**（[▶ 36:10](https://youtu.be/UHkg4Jo_9H8?t=2170)）：
     $$
     AB = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}\begin{bmatrix} 0 \\ 1 \end{bmatrix} = \begin{bmatrix} 1 \\ 0 \end{bmatrix}
     $$
     **核心直覺**：第二個狀態（已被 $u$ 影響）會不會進一步傳遞影響到第一個狀態，完全取決於系統矩陣 $A$ 的耦合結構！這裡 $A$ 右上角元素為 $1$，把 $B$ 第二列的影響搬移到了第一列，因此 $AB = \begin{bmatrix} 1 \\ 0 \end{bmatrix}$。

合併兩行得可控性矩陣：

$$
C = \begin{bmatrix} B & AB \end{bmatrix} = \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}
$$

其秩為 $2$（**滿秩 full rank**），表示控制輸入的影響力能覆蓋整個二維狀態空間，系統可控。（若為三維系統，則需要多看一個時間步 $A^2 B$ 來追蹤影響力是否傳遞到第三個獨立方向。）

### 5.3 不可控反例：對調 $B$ 的元素

[▶ 38:05](https://youtu.be/UHkg4Jo_9H8?t=2285)（黑板 `03/02320.jpg`）若保持 $A = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}$ 不變，但把 $B = \begin{bmatrix} 0 \\ 1 \end{bmatrix}$ 對調改為 $B = \begin{bmatrix} 1 \\ 0 \end{bmatrix}$：

1. **可控性矩陣檢驗**：
   $$
   AB = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}\begin{bmatrix} 1 \\ 0 \end{bmatrix} = \begin{bmatrix} 0 \\ 0 \end{bmatrix}
   \quad\Longrightarrow\quad
   C = \begin{bmatrix} B & AB \end{bmatrix} = \begin{bmatrix} 1 & 0 \\ 0 & 0 \end{bmatrix}
   $$
   $\mathrm{rank}\left(C\right) = 1 < 2$（**非滿秩**），系統**不可控**。

2. **物理解釋**：
   - 現在 $u$ 直接進入第一個方程式（改變第一個狀態），但檢查 $A \cdot B = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}\begin{bmatrix} 1 \\ 0 \end{bmatrix} = \begin{bmatrix} 0 \\ 0 \end{bmatrix}$ 可見，第一個狀態的變化**完全不會耦合到第二個方程式**，第二個狀態始終不受 $u$ 影響。
   - 除非把 $A$ 改成左下角為 $1$（讓第一個狀態能傳遞影響到第二個狀態），否則系統無法可控。

---

## 6. 非線性系統可控性導論與輪式車輛範例

[▶ 40:40](https://youtu.be/UHkg4Jo_9H8?t=2440)

### 為什麼線性可控性矩陣不再適用？

投影片（`03/02450.jpg`）寫出標準控制仿射（control-affine）非線性系統形式：

$$
\dot{x} = f\left(x\right) + g\left(x\right) u
$$

與線性系統 $\dot{x} = Ax + Bu$ 中常數矩陣 $B$ 不同，非線性系統的輸入增益 $g\left(x\right)$ 是狀態 $x$ 的函數（**$x$ 與 $u$ 彼此耦合 coupled**，例如 $\dot{x} = x^2 + x u$）。只要狀態 $x$ 一變動，輸入矩陣就跟著改變，因此無法直接套用常數矩陣的 $C = \left[B\ AB\ \cdots\right]$ 判據，必須發展非線性可控性工具。

### 輪式車輛（TurtleBot）兩道引導範例

[▶ 41:30](https://youtu.be/UHkg4Jo_9H8?t=2490) 投影片（`03/02520.jpg`）以平面上的輪式移動載具為例，其中 $\left(x, y\right)$ 為全域座標位置，$\theta$ 為車身朝向角（體座標相對於全域 $X$ 軸夾角）：

1. **範例一（僅單一輸入 $u_1$，無轉向控制）**：
   $$
   \begin{cases}
   \dot{x} = u_1 \cos\theta \\
   \dot{y} = u_1 \sin\theta \\
   \dot{\theta} = 0
   \end{cases}
   $$
   - $u_1$ 為車身前進的線速度（linear velocity），角速度 $\dot{\theta} = 0$（不可轉向，no steering）。

2. **範例二（雙輸入 $u_1, u_2$，具前進與轉向控制）**：
   $$
   \begin{cases}
   \dot{x} = u_1 \cos\theta \\
   \dot{y} = u_1 \sin\theta \\
   \dot{\theta} = u_2
   \end{cases}
   $$
   - $u_1$ 為線速度，$u_2$ 為車身轉向角速度（angular velocity of steering）。

這兩個明顯是非線性系統（含 $\cos\theta, \sin\theta$ 且與輸入 $u_1$ 相乘）；如何系統化判定哪一個可控、哪一個不可控，將於下一集（第二週 Lec04）正式展開。

---

## 7. 一頁速查表

### 平衡點與一維穩定性判據

| 概念 | 公式／條件 | 關鍵一步／物理意義 |
|---|---|---|
| 平衡點（`Khalil` p. 3） | $f\left(x_e\right) = 0$ | 令速度 $\dot{x} = 0$ 反解 $x_e$；線性常僅 1 個，非線性常有多個 |
| 一維穩定判別法 | $\left.\dfrac{\partial f}{\partial x}\right\rvert_{x_e} < 0$（穩）；$> 0$（不穩）；$= 0$（看高階） | $\dfrac{\Delta f}{\Delta x} < 0 \implies$ 給小擾動 $\Delta x$ 會產生反向回復速度拉回 $x_e$ |

### 二階線性系統 $\dot{x} = Ax$ 四大類特徵值相平面（`Khalil` §2.1, pp. 37–44）

| 類別 | 特徵值條件 | 相平面特徵與穩定性 |
|---|---|---|
| Case 1：相異實根 | $\lambda_1, \lambda_2 < 0$ / $> 0$ / $\lambda_1\lambda_2 < 0$ | 穩定節點（全向內）／不穩定節點（全向外）／鞍點（一方向收斂、一方向發散，不穩） |
| Case 2：共軛複根 $\alpha \pm \beta i$ | $\alpha < 0$ / $\alpha > 0$ / $\alpha = 0$ | 向內螺旋（穩定焦點）／向外螺旋（不穩定焦點）／閉合圓環（中心點 center，課堂口頭稱 limit cycle） |
| Case 3：非零重根 | $\lambda_1 = \lambda_2 < 0$ / $> 0$ | 放射狀直線向內收斂（穩）／向外發散（不穩） |
| Case 4：含零特徵值 | $\lambda_1 = 0,\ \lambda_2 \lessgtr 0$；或 $\lambda_1 = \lambda_2 = 0$ | 存在平衡直線；$\lambda_2 < 0$ 平行收斂回直線，$\lambda_2 > 0$ 平行發散；重零根時線外軌跡平行於平衡直線雙向遠離（不穩） |

### 可控性判別與物理機制

| 系統類型 | 數學形式與判據 | 關鍵一步／物理意義 |
|---|---|---|
| 線性非時變（LTI） | $\dot{x} = Ax + Bu$；$C = \left[B\ AB\ \cdots\ A^{n-1}B\right]$ 滿秩 | $B$ 表輸入直接影響之狀態，$AB, A^2B, \dots$ 追蹤 $A$ 在後續時間步將影響力傳遞到其他狀態的能力 |
| 非線性控制仿射 | $\dot{x} = f\left(x\right) + g\left(x\right)u$ | $g\left(x\right)$ 隨狀態 $x$ 變動（$x, u$ 耦合），線性常矩陣判據失效，須改用非線性可控性方法 |

---

## 8. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 輪式車輛非線性可控性範例（$\dot{x}=u_1\cos\theta,\ \dot{y}=u_1\sin\theta,\ \dot{\theta}=0\text{ vs. }u_2$） | 第 04–05 集（第二週）：非線性可控性、李括號（Lie Bracket）與線性化可控性判定 |
| 平衡點一維偏導數判別與二階特徵值分類 | 第 06–07 集（第三週）：Lyapunov 第一法（線性化穩定性）與 Lyapunov 第二法 |
| 非自治系統相平面隨時間飄移（$\dot{x}_2 = x_1 + t$） | 第 09–11 集（第五至六週）：非自治系統穩定性與一致最終有界（UUB） |

---

## 附：本集一句話總結

> **解 $f\left(x_e\right)=0$ 找平衡點後，一維系統靠 $\partial f/\partial x$ 判回復力、二階線性系統靠矩陣 $A$ 的四類特徵值定性相平面，而線性可控性矩陣 $C=\left[B\ AB\ \cdots\right]$ 的本質是檢驗控制輸入的影響力能否經由 $A$ 隨時間步進傳遞至所有狀態——當進入非線性系統 $\dot{x}=f\left(x\right)+g\left(x\right)u$ 時，狀態與輸入耦合使線性判據失效，正式開啟非線性可控性的探討。**

---

*筆記依據程登湖教授「非線性控制系統」Lec03 第一週 (2/2) 錄影逐字稿（whisper large-v3-turbo，42:54）、影片投影片／黑板畫面與課本 `Khalil` 3rd ed. §1.1、§2.1 整理。*
