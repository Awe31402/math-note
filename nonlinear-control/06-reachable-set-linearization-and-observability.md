---
course: 非線性控制系統（陽明交大機械系，程登湖，106 學年度）
episode: 6
lecture: Lec06（第三週 1/2）
date: Week 3
video: https://youtu.be/VAbfXB7Cpls
notes: 課本 `Khalil` 3rd ed. §3.1（pp. 88–91）、§4.1（p. 112）、§4.3（線性化概念）
---

# 第 6 集 · 第三週 (1/2)：可達集、線性化系統可控性與可觀測性 [▶ 影片](https://youtu.be/VAbfXB7Cpls)

← 上一集：[05](05-limit-cycles-lipschitz-existence-uniqueness-and-stability.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[07](07-positive-definite-functions-and-lyapunov-theorem.md) →

> **課程**：非線性控制系統（Nonlinear Control Systems），國立陽明交通大學（原交通大學 106 學年度）機械工程學系 — 第 6 集
> **講者**：程登湖教授
> **來源**：YouTube 錄影逐字稿（28:53，whisper large-v3-turbo，英語為主、少量中文）＋ 影片投影片／黑板畫面核對 ＋ 課本 `Khalil` 3rd ed. §3.1、§4.1
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課本補充】` 指定課本 Khalil 3rd ed. 有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「sliding mode control」聽成「slightly more control」、「$\mathrm{sgn}$ function」聽成「sine function」、「closed-loop dynamics」聽成「cross loop dynamics」、「Lipschitz」聽成「libschew」、「A matrix」聽成「m-mature／Mx」、「equilibrium point」聽成「equivalent point／ground point／green point」、「Laplace transform」聽成「Laparacistum」、「asymptotically stable」聽成「syntactically stable」、「Lyapunov」聽成「variable／above」。以下正文均已依投影片、黑板畫面與控制術語還原。

> 這一集承接第二週的解存在唯一性並進入第三週主題：先以**滑模控制（sliding mode control）**中的不連續符號函數 $\mathrm{sgn}\left(x\right)$ 串聯「數學上不連續導致解的存在性危機」與「實務上高頻切換燒毀馬達」的物理現象；接著定義非線性系統的**可達集（reachable set）** $R^U\left(\bar{x}_0, T\right)$；再以單擺推導**非線性系統於平衡點 $\left(x_0, u_0\right)$ 處的線性化（linearization）**與**局部可控性**限制；最後介紹線性系統的**可觀測性（observability）**矩陣 $O$ 與「為何不能直接數值微分估測速度（高頻雜訊放大）」，並在片尾預告下一集的正定函數與 Lyapunov 定理。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 存在唯一性複習與滑模控制 $\mathrm{sgn}\left(x\right)$ 的實務問題](#1-存在唯一性複習與滑模控制-mathrmsgnleftxright-的實務問題)
- [2. 可達集（Reachable Set）](#2-可達集reachable-set)
- [3. 線性化系統的可控性（Controllability of a Linearized System）](#3-線性化系統的可控性controllability-of-a-linearized-system)
  - [3.1 單擺系統與 Jacobian 線性化推導](#31-單擺系統與-jacobian-線性化推導)
  - [3.2 平衡點約束與線性化的局部性限制](#32-平衡點約束與線性化的局部性限制)
- [4. 線性系統的可觀測性（Observability）與數值微分雜訊問題](#4-線性系統的可觀測性observability與數值微分雜訊問題)
  - [4.1 可觀測性矩陣 $O$ 與 LiDAR 量測範例](#41-可觀測性矩陣-o-與-lidar-量測範例)
  - [4.2 為何不直接對位置做數值微分求速度？](#42-為何不直接對位置做數值微分求速度)
  - [4.3 可控性與可觀測性的對偶直覺](#43-可控性與可觀測性的對偶直覺)
- [5. 穩定性定義回顧與下集預告](#5-穩定性定義回顧與下集預告)
- [6. 一頁速查表](#6-一頁速查表)
- [7. 與後續集數的連結](#7-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應資料 |
|---|---|---|
| 複習存在唯一性與滑模控制 $\mathrm{sgn}\left(x\right)$ 不連續問題 | [▶ 00:00](https://youtu.be/VAbfXB7Cpls?t=0) | 黑板；接續第 05 集 §5 |
| 可達集（Reachable Set）定義與車輛範例 | [▶ 08:50](https://youtu.be/VAbfXB7Cpls?t=530) | 投影片 Reachable Set；黑板 |
| 非線性單擺線性化與局部可控性 | [▶ 13:20](https://youtu.be/VAbfXB7Cpls?t=800) | 投影片 Controllability of a Linearized System；黑板 |
| 線性系統可觀測性、LiDAR 範例與數值微分雜訊 | [▶ 21:30](https://youtu.be/VAbfXB7Cpls?t=1290) | 投影片 Observability of Linear Systems；黑板 |
| 穩定／不穩定／漸近穩定複習與 PD/PSD 預告 | [▶ 27:30](https://youtu.be/VAbfXB7Cpls?t=1650) | 接續第 05 集 §6.2、預告第 07 集 |

---

## 1. 存在唯一性複習與滑模控制 $\mathrm{sgn}\left(x\right)$ 的實務問題

[▶ 00:00](https://youtu.be/VAbfXB7Cpls?t=0)

先回顧[第 05 集](05-limit-cycles-lipschitz-existence-uniqueness-and-stability.md) §5 的存在與唯一性定理：$F\left(x\right)$ 在包含初始條件 $x_0$ 的區域 $R$ 上連續保證解存在；若 $\partial F/\partial x$ 亦連續（或局部 Lipschitz）則解存在且唯一。

- **$\dot{x} = \sqrt{x},\ x\left(0\right) = 0$ 的來源對照**：老師在 [▶ 01:05](https://youtu.be/VAbfXB7Cpls?t=65) 先複述「$\sqrt{x}$ 在 $0$ 沒定義、不連續，所以無解」，緊接著在 [▶ 02:09](https://youtu.be/VAbfXB7Cpls?t=129) 又給出兩個解說明因在 $0$ 非 Lipschitz 而解不唯一。如[第 05 集](05-limit-cycles-lipschitz-existence-uniqueness-and-stability.md) §5.4 所整理，$\sqrt{0} = 0$ 有定義（無定義的是導數 $\frac{1}{2\sqrt{x}}$），故該題實際上是「解存在但不唯一」（以兩解為準）。

### 滑模控制中的不連續回授（黑板 `06/00290.jpg`）[▶ 02:25](https://youtu.be/VAbfXB7Cpls?t=145)

老師以**滑模控制（sliding mode control）**中常見的**符號函數（signum function）** $\mathrm{sgn}\left(x\right)$ 為例，說明存在唯一性與真實工程系統的連結：

- **開迴路動態（open-loop dynamics）**：$\dot{x} = F\left(x\right)$（例如 $\dot{x} = x$，無控時 $x\left(t\right) \to \infty$ 發散）。
- **閉迴路動態（closed-loop dynamics）**：加上外加不連續控制 $u$（黑板寫 $\dot{x} = F\left(x\right) + \mathrm{sgn}\left(x\right)$ 示意加入符號函數回授項）：
  $$
  \mathrm{sgn}\left(x\right) = \begin{cases}
  +1, & x > 0, \\
  0, & x = 0, \\
  -1, & x < 0.
  \end{cases}
  $$
  > 以下**不是逐字稿內容**，是依穩定性符號推論的：若開迴路為 $\dot{x} = x$，實際要拉回原點需採負號回授（例如 $u = -k\,\mathrm{sgn}\left(x\right)$）；黑板寫 $+ \mathrm{sgn}\left(x\right)$ 僅作為閉迴路含 $\mathrm{sgn}$ 項的示意，重點在於其不連續性。

- **數學與物理的雙重問題**（[▶ 05:30](https://youtu.be/VAbfXB7Cpls?t=330)）：
  1. **數學上**：$\mathrm{sgn}\left(x\right)$ 在 $x = 0$ 有跳躍（$-1 \to +1$），**不連續（非 $C^0$）**；即使 $F\left(x\right)$ 連續，總和 $F\left(x\right) + u$ 在 $x = 0$ 依然不連續。老師口頭說這會導致「解不存在」；精確而言（同[第 05 集](05-limit-cycles-lipschitz-existence-uniqueness-and-stability.md) §5.2），存在性定理是**充分條件**，不滿足定理條件只代表**無法用古典定理保證有解**，不等於一定無解（工程上對不連續系統常改採 Filippov 解等廣義解定義）。
  2. **物理與馬達實務上**【口頭】：真實機械系統不可能在 $0^+$ 與 $0^-$ 之間以無限高頻瞬間切換；若將此高頻切換控制施加於馬達，馬達會在原點附近劇烈抖動（chattering），幾乎不做對外機械功，卻持續輸入電流能量——這些淨能量全部轉為**熱能**，最終導致馬達溫度過高而燒毀。

---

## 2. 可達集（Reachable Set）

[▶ 08:50](https://youtu.be/VAbfXB7Cpls?t=530)

對應投影片 `06/00560.jpg` 與黑板 `06/00810.jpg`：

> **定義（可達集 Reachable Set）**：
> 考慮非線性控制系統 $\dot{x} = F\left(x, u\right)$（例如控制仿射形式 $f\left(x\right) + g\left(x\right)u$）。設 $U \subset \mathbb{R}^m$ 為輸入空間的開子集，$\bar{x}_0 \in \mathbb{R}^n$ 為初始狀態，$T > 0$ 為給定時間。則**可達集** $R^U\left(\bar{x}_0, T\right)$ 定義為所有滿足以下條件的終端狀態 $x\left(T\right)$ 所成之集合：
> - $x: \left[0, T\right] \to \mathbb{R}^n$ 與 $u: \left[0, T\right] \to \mathbb{R}^m$ 為 $\dot{x} = F\left(x, u\right)$ 的有界解；
> - 初始條件 $x\left(0\right) = \bar{x}_0$；
> - 對所有 $t \in \left[0, T\right]$，控制輸入皆滿足 $u\left(t\right) \in U$。

- **直覺與車輛範例**（[▶ 11:25](https://youtu.be/VAbfXB7Cpls?t=685)）：
  - 從初始狀態 $\bar{x}_0$ 出發，沿途施加所有允許的控制輸入 $u\left(t\right) \in U$，在時間 $T$ 所能抵達的所有狀態點集合即為 $R^U\left(\bar{x}_0, T\right)$。老師於 [▶ 08:50](https://youtu.be/VAbfXB7Cpls?t=530) 口頭將它類比成「可控集（controllable set）」。
    - 以下**不是逐字稿內容**，是依控制理論術語釐清的：兩者只是直覺相近，嚴格定義一般不同——**可達集（reachable set）**問的是「從指定起點 $\bar{x}_0$ **出發**能抵達哪些終點」，而**可控集（controllable set）**通常指「能**被帶到**某指定目標點（例如原點）的所有起點集合」。
  - 以地面行駛的汽車（狀態為位置與速度，輸入 $u = a$ 為油門加速度）為例：所有能開到的地面位置與速度都在可達集內；但「高度 $z \ne 0$（飛到空中）」的狀態絕不可能由汽車動態到達，故**不在可達集內**。

---

## 3. 線性化系統的可控性（Controllability of a Linearized System）

[▶ 13:20](https://youtu.be/VAbfXB7Cpls?t=800)

前兩集分別介紹了線性系統與非線性系統的可控性。實務上另一條常見途徑，是將非線性系統在某個操作點附近**線性化（linearization）**，再用線性系統工具分析。

### 3.1 單擺系統與 Jacobian 線性化推導

[▶ 13:45](https://youtu.be/VAbfXB7Cpls?t=825)（黑板 `06/00960.jpg`、投影片 `06/01110.jpg`、`06/01230.jpg`）

考慮具外加力矩輸入 $u$、擺長 $l$、質量 $m$、轉動慣量 $I$ 的單擺系統，取狀態 $x = \begin{bmatrix} x_1 \\ x_2 \end{bmatrix} = \begin{bmatrix} \theta \\ \dot{\theta} \end{bmatrix}$：

$$
\begin{cases}
\dot{x}_1 = x_2 \\
\dot{x}_2 = -\dfrac{mgl}{I}\sin x_1 + \dfrac{u}{I}
\end{cases}
\quad\Longrightarrow\quad
\dot{x} = F\left(x, u\right)
$$

因為含有 $\sin x_1$，這是非線性系統。在操作點 $\left(x_0, u_0\right)$ 附近定義微小擾動狀態與輸入：

$$
\delta_x \triangleq x - x_0, \qquad \delta_u \triangleq u - u_0
$$

將 $F\left(x, u\right)$ 對 $x$ 與 $u$ 取一階偏導數（Jacobian 矩陣）並在 $\left(x_0, u_0\right)$ 處求值，得到近似線性系統：

$$
\dot{\delta}_x = A\,\delta_x + B\,\delta_u, \qquad
A \triangleq \left.\frac{\partial F}{\partial x}\right|_{x = x_0,\, u = u_0}, \qquad
B \triangleq \left.\frac{\partial F}{\partial u}\right|_{x = x_0,\, u = u_0}
$$

對上述單擺系統逐項偏微分：

$$
\frac{\partial F}{\partial x} =
\begin{bmatrix}
\dfrac{\partial F_1}{\partial x_1} & \dfrac{\partial F_1}{\partial x_2} \\[8pt]
\dfrac{\partial F_2}{\partial x_1} & \dfrac{\partial F_2}{\partial x_2}
\end{bmatrix}
=
\begin{bmatrix}
0 & 1 \\[6pt]
-\dfrac{mgl}{I}\cos x_1 & 0
\end{bmatrix},
\qquad
\frac{\partial F}{\partial u} =
\begin{bmatrix}
0 \\[6pt]
\dfrac{1}{I}
\end{bmatrix}
$$

### 3.2 平衡點約束與線性化的局部性限制

[▶ 16:38](https://youtu.be/VAbfXB7Cpls?t=998)

1. **必須代入操作點（平衡點）才能得到常數矩陣 $A, B$**：
   - 剛微分完的 $\dfrac{\partial F}{\partial x}$ 仍是狀態 $x_1$ 的函數（含 $\cos x_1$）。必須選定操作點 $\left(x_0, u_0\right)$ 滿足**靜止平衡條件**：
     $$
     F\left(x_0, u_0\right) = 0
     $$
     代入後才會變成 LTI 系統所需的常數矩陣 $A, B$。
   - 例如比較單擺在 $x_{10} = 0$（自然下垂，$\cos 0 = 1$）與 $x_{10} = \dfrac{\pi}{6}$（$30^\circ$，$\cos\dfrac{\pi}{6} = \dfrac{\sqrt{3}}{2}$）：兩處得到的常數矩陣 $A$ 完全不同（以下**不是逐字稿內容**，是依平衡條件補算的：在 $x_{10} = \pi/6$ 須施加常數維持力矩 $u_0 = mgl\sin\left(\pi/6\right) = \dfrac{1}{2}mgl$ 才能滿足 $F\left(x_0, u_0\right) = 0$）。
2. **線性化的一切性質皆為局部（Local）**（[▶ 19:10](https://youtu.be/VAbfXB7Cpls?t=1150)）：
   - 只要線性化後的 $\left(A, B\right)$ 可控（即 $\left[B\ AB\ \cdots\ A^{n-1}B\right]$ 滿秩；註：投影片 `06/01230.jpg` 省略了滿秩這句前提直接寫結論），原非線性系統在 $\left(x_0, u_0\right)$ 附近即具**局部可控性（local controllability）**。
   - 一旦狀態偏離操作點太遠，真實非線性動態與該處線性模型差異過大，依線性模型設計的控制器便不再保證穩定或可控——這正是需要直接設計非線性控制器的核心原因。

---

## 4. 線性系統的可觀測性（Observability）與數值微分雜訊問題

[▶ 21:30](https://youtu.be/VAbfXB7Cpls?t=1290)

### 4.1 可觀測性矩陣 $O$ 與 LiDAR 量測範例

投影片 `06/01300.jpg`、黑板 `06/01540.jpg`：考慮含輸出量測方程的線性系統

$$
\begin{cases}
\dot{x} = Ax + Bu \\
y = Cx
\end{cases}
$$

其中 $y$ 為感測器的**量測輸出（measurement）**，$C$ 為輸出矩陣（單輸出時為列向量）。

> **可觀測性判別準則**：
> 系統為**可觀測（observable）**，若（且唯若）可觀測性矩陣（observability matrix）
> $$
> O \triangleq \begin{bmatrix} C \\ CA \\ \vdots \\ CA^{n-1} \end{bmatrix}
> $$
> 為**滿秩（full rank）**（$\mathrm{rank}\left(O\right) = n$）。
> （註：投影片原文 `The system is observable is O ... is full rank` 第一個 `is` 應為 `if`。）

**物理範例（車頂 LiDAR 測距）**（[▶ 22:55](https://youtu.be/VAbfXB7Cpls?t=1375)）：
- 車輛狀態為位置與速度 $x = \begin{bmatrix} x_1 \\ x_2 \end{bmatrix}$，車頂裝有 LiDAR 測距儀量測與建築物（地標）之間的距離，因此只能直接量到位置 $x_1$、無法直接量到速度 $x_2$：
  $$
  y = \begin{bmatrix} 1 & 0 \end{bmatrix}\begin{bmatrix} x_1 \\ x_2 \end{bmatrix} = x_1
  $$
- **可觀測性的意義**：只靠這組不完整的量測 $y = x_1$，能否透過估測器（observer / estimator）把**所有狀態**（包含量不到的速度 $x_2$）都推算出來？

### 4.2 為何不直接對位置做數值微分求速度？

[▶ 24:30](https://youtu.be/VAbfXB7Cpls?t=1470)（黑板 `06/01540.jpg` 右側）

既然量得到位置 $x_1\left(t\right)$，為何不直接用數值差分估算速度：

$$
x_2\left(t\right) \approx \frac{x_1\left(t + \Delta t\right) - x_1\left(t\right)}{\Delta t}
$$

**原因：微分對高頻雜訊極度敏感！**
- 從拉普拉斯轉換（Laplace transform）來看，時間微分對應乘上複頻率 $s$；代入頻率響應 $s = j\omega$ 後，增益大小為 $\left|j\omega\right| = \omega$。
- 一旦感測器量測值混入**高頻雜訊**（$\omega$ 非常大），經過微分後雜訊振幅會被乘上極大的 $\omega$ 而瞬間放大、徹底淹沒真實速度訊號。因此實務上不建議直接數值微分，而是利用系統動態模型設計狀態觀測器（observer）。

### 4.3 可控性與可觀測性的對偶直覺

[▶ 26:25](https://youtu.be/VAbfXB7Cpls?t=1585)

- **可控性（Controllability）**：從**輸入 $u$** 出發（矩陣 $B$），看系統動態 $A$ 能否把控制影響傳遞到每個狀態 $\implies C_{\text{ctrl}} = \left[B\ AB\ \cdots\ A^{n-1}B\right]$。
- **可觀測性（Observability）**：反方向從**量測輸出 $y$** 回推（輸出矩陣 $C$），看系統動態 $A$ 是否把所有狀態的資訊反映到量測值上 $\implies O = \begin{bmatrix} C \\ CA \\ \vdots \\ CA^{n-1} \end{bmatrix}$。兩者共用同一個負責時間演化的系統矩陣 $A$（註：投影片中可控性矩陣與量測輸出矩陣都習慣記為 $C$，但兩者為不同矩陣，閱讀時請依脈絡區分）。

---

## 5. 穩定性定義回顧與下集預告

[▶ 27:30](https://youtu.be/VAbfXB7Cpls?t=1650)

本集最後展示穩定、不穩定與漸近穩定的投影片（`06/01660.jpg`，內容與[第 05 集](05-limit-cycles-lipschitz-existence-uniqueness-and-stability.md) §6.2 相同，嚴格定義見 `Khalil` Definition 4.1, p. 112），再次強調穩定只需軌跡保持在距離 $\varepsilon$ 內、漸近穩定則額外要求 $t \to \infty$ 收斂至平衡點，並預告下一集（[第 07 集](07-positive-definite-functions-and-lyapunov-theorem.md)）正式進入正定函數（PD / PSD / ND / NSD）與 Lyapunov 定理。

---

## 6. 一頁速查表

| 概念 | 公式／條件 | 關鍵一步／物理意義 |
|---|---|---|
| 不連續控制 $\mathrm{sgn}\left(x\right)$ | $x = 0$ 處由 $-1$ 跳至 $+1$ | 非 $C^0$ 不滿足古典存在定理；實務高頻切換使馬達做零功、能量轉熱燒毀 |
| 可達集 $R^U\left(\bar{x}_0, T\right)$ | 由 $\bar{x}_0$ 出發、$u\left(t\right) \in U$ 於時間 $T$ 可達之 $x\left(T\right)$ 集合 | 相當於系統動態與輸入限制下能抵達的所有狀態（如汽車不能飛離地面 $z \ne 0$） |
| Jacobian 線性化 | $\dot{\delta}_x = A\delta_x + B\delta_u$，$A = \left.\dfrac{\partial F}{\partial x}\right\rvert_{x_0,u_0}$，$B = \left.\dfrac{\partial F}{\partial u}\right\rvert_{x_0,u_0}$ | 須先滿足 $F\left(x_0, u_0\right) = 0$；代入不同平衡點得不同常數矩陣，結論**僅局部有效** |
| 線性可觀測性 | $O = \begin{bmatrix} C \\ CA \\ \vdots \\ CA^{n-1} \end{bmatrix}$ 滿秩 | 判定僅靠輸出 $y = Cx$ 能否估測全部狀態；與可控性對偶（$B \leftrightarrow C$） |
| 數值微分陷阱 | $\dfrac{d}{dt} \leftrightarrow s = j\omega$ | 高頻量測雜訊（$\omega$ 大）會被大幅放大，故不用直接差分而改用觀測器 |

---

## 7. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 穩定／不穩定／漸近穩定複習 | 第 07–08 集（第三至四週）：正定函數、Lyapunov 穩定定理與局部／半全域／全域穩定 |
| 滑模控制 $\mathrm{sgn}\left(x\right)$ 不連續與馬達發熱 | 依課綱預計於第 13 集（高頻控制器）與第 26 集（RISE 控制）進一步討論 |
| 局部線性化限制 | [第 12 集](12-feedback-linearization-and-high-gain-control.md)（第七週）：回授線性化（Feedback Linearization）透過回授抵銷非線性項 |

---

## 附：本集一句話總結

> **不連續的 $\mathrm{sgn}\left(x\right)$ 切換既破壞古典 ODE 存在性又會燒毀真實馬達；面對非線性系統，我們可用可達集刻畫控制能力、或在平衡點做 Jacobian 線性化取得局部可控性，並透過滿秩的可觀測性矩陣 $O$（而非放大高頻雜訊的數值微分）從有限感測器重構完整狀態。**

---

*筆記依據程登湖教授「非線性控制系統」Lec06 第三週 (1/2) 錄影逐字稿（whisper large-v3-turbo，28:53）、影片投影片／黑板畫面與課本 `Khalil` 3rd ed. §3.1、§4.1 整理。*
