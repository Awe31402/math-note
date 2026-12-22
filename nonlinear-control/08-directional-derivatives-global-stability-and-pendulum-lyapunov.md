---
course: 非線性控制系統（陽明交大機械系，程登湖，106 學年度）
episode: 8
lecture: Lec08（第四週）
date: Week 4
video: https://youtu.be/1DFDvKrUGzs
notes: 課本 `Khalil` 3rd ed. §4.1（pp. 114–120, Ex. 4.3–4.4）、§4.2（pp. 126–128, 引出 LaSalle 定理）
---

# 第 8 集 · 第四週：方向導數、全域／半全域／局部穩定與單擺 Lyapunov 分析困境 [▶ 影片](https://youtu.be/1DFDvKrUGzs)

← 上一集：[07](07-positive-definite-functions-and-lyapunov-theorem.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[09](09-invariant-set-lasalle-and-radially-unbounded.md) →

> **課程**：非線性控制系統（Nonlinear Control Systems），國立陽明交通大學（原交通大學 106 學年度）機械工程學系 — 第 8 集
> **講者**：程登湖教授
> **來源**：YouTube 錄影逐字稿（28:23，whisper large-v3-turbo，英語為主、少量中文）＋ 影片投影片／黑板畫面核對 ＋ 課本 `Khalil` 3rd ed. §4.1（pp. 114–120）
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課本補充】` 指定課本 Khalil 3rd ed. 有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「Lyapunov」常聽成「variable／number／level／deal of／real-world／neural ball／ball／default」、「asymptotically stable」聽成「syntactic stable／oscillatory stable」、「gain」於 14:40–16:15 聽成「game／again」、「closed-loop」聽成「cross-through」、「$\theta$」聽成「zeta」、「LaSalle」於 28:00 聽成「the Sata」、片尾出現一段無關幻覺文字（28:09 起，已忽略）。以下正文均已依投影片、黑板畫面與控制術語還原。

> 這一集深化 Lyapunov 理論的幾何理解與實務邊界：先以**方向導數（directional derivative）**與登山下坡類比，展示同一條收斂軌跡在圓形等位面 $V_1 = x_1^2 + x_2^2$ 上單調遞減、卻在橢圓等位面 $V_2 = x_1^2 + 4x_2^2$ 上先降後升，直觀說明 **Lyapunov 定理僅是充分條件（找不到 $V$ 不代表系統不穩定）**；接著定義**全域（Global）、半全域（Semi-Global，透過調整控制增益 $k$ 擴大吸引域）與局部（Local）穩定**；最後以**無摩擦與有摩擦單擺**演練能量型 Lyapunov 函數，帶出「$\dot{V} = -\frac{c}{m}x_2^2$ 不含 $x_1$，僅為 NSD 而非 ND」的經典困境，為下一集的 **LaSalle 不變集定理**鋪路。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 複習：狀態範數 $\left\|x\right\|$ vs. 虛擬函數 $V$ 與穩定性包含關係](#1-複習狀態範數-leftxright-vs-虛擬函數-v-與穩定性包含關係)
- [2. 方向導數（Directional Derivative）與 Lyapunov 充分性](#2-方向導數directional-derivative與-lyapunov-充分性)
  - [2.1 方向導數與登山下坡類比](#21-方向導數與登山下坡類比)
  - [2.2 同一動態、兩種 $V$：為何找不到 $V$ 不代表系統不穩定？](#22-同一動態兩種-v為何找不到-v-不代表系統不穩定)
- [3. 全域、半全域與局部穩定（Global, Semi-Global, Local Stability）](#3-全域半全域與局部穩定global-semi-global-local-stability)
- [4. 單擺的 Lyapunov 穩定性分析與 NSD 困境](#4-單擺的-lyapunov-穩定性分析與-nsd-困境)
  - [4.1 無摩擦單擺：$\dot{V} = 0$（保守振盪、穩定）](#41-無摩擦單擺dotv--0保守振盪穩定)
  - [4.2 有摩擦單擺：$\dot{V} = -\dfrac{c}{m}x_2^2$（僅為 NSD 的困境）](#42-有摩擦單擺dotv---dfraccmx_22僅為-nsd-的困境)
  - [4.3 常見誤區辨析：$\dot{V} = 0$ 不代表 $V = 0$](#43-常見誤區辨析dotv--0-不代表-v--0)
- [5. 一頁速查表](#5-一頁速查表)
- [6. 與後續集數的連結](#6-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本 |
|---|---|---|
| 複習等位面、狀態範數與 AS $\Rightarrow$ Stable | [▶ 00:00](https://youtu.be/1DFDvKrUGzs?t=0) | `Khalil` §4.1（p. 112） |
| 方向導數、登山類比與圓形／橢圓 $V$ 充分性對比 | [▶ 04:55](https://youtu.be/1DFDvKrUGzs?t=295) | 課堂投影片與黑板 |
| 全域、半全域（增益 $k$ 調大吸引域）與局部穩定 | [▶ 14:25](https://youtu.be/1DFDvKrUGzs?t=865) | 投影片 Global, Semiglobal, and Local Stability |
| 無摩擦單擺的能量 Lyapunov 函數分析 | [▶ 18:00](https://youtu.be/1DFDvKrUGzs?t=1080) | `Khalil` §4.1 Example 4.3（pp. 118–119） |
| 有摩擦單擺：$\dot{V}$ 僅為 NSD 與引出 LaSalle 定理 | [▶ 22:50](https://youtu.be/1DFDvKrUGzs?t=1370) | `Khalil` §4.1 Example 4.4（pp. 119–120）、§4.2（p. 126） |

---

## 1. 複習：狀態範數 $\left\|x\right\|$ vs. 虛擬函數 $V$ 與穩定性包含關係

[▶ 00:00](https://youtu.be/1DFDvKrUGzs?t=0)

簡短複習[第 07 集](07-positive-definite-functions-and-lyapunov-theorem.md)的幾個核心觀念：
- 穩定性的嚴格定義永遠是針對真實物理空間中狀態與平衡點的**歐氏距離範數 $\left\|x\right\|$**（出發在半徑 $\delta$ 圓盤內，軌跡永遠留在半徑 $\varepsilon$ 圓盤內），而不是針對虛擬構造的函數 $V$。
- **漸近穩定 $\implies$ 穩定，但反之不成立**（漸近穩定的集合嚴格包含於穩定集合內；穩定系統可能一直在平衡點附近盤繞而不收斂至 $0$）。
- 正因為解不出非線性 ODE 的軌跡 $x\left(t\right)$，我們才借道虛擬函數 $V\left(x\right)$ 並檢驗它沿系統動態的變化率。

---

## 2. 方向導數（Directional Derivative）與 Lyapunov 充分性

[▶ 04:55](https://youtu.be/1DFDvKrUGzs?t=295)

### 2.1 方向導數與登山下坡類比

對應投影片 `08/00315.jpg`：在多變數微積分中，**方向導數（directional derivative）**衡量當底面輸入點沿著某個向量方向 $\vec{v}$ 移動時，上方曲面函數值的變化率。

把它對應到控制系統：
- **底面 $x_1\text{–}x_2$ 平面上的移動方向**：由真實系統動態 $\dot{x} = f\left(x\right)$ 決定（對給定的車輛或機器人，動態固定不變）。
- **上方曲面高度**：由我們自由挑選的虛擬 Lyapunov 函數 $V\left(x_1, x_2\right)$ 決定。
- 透過連鎖律計算的 $\dot{V} = \dfrac{\partial V}{\partial x} \dot{x} = \nabla V \cdot f\left(x\right)$，本質上就是**函數 $V$ 沿著向量場 $\dot{x}$ 方向的方向導數**。

【口頭】**登山下坡類比**（[▶ 10:05](https://youtu.be/1DFDvKrUGzs?t=605)）：把虛擬函數 $V$ 想像成一座只有原點在海平面（高度 $0$）的山形地形，而你的行走方向完全受真實系統動態 $\dot{x}$ 支配。只要能找出一座地形（一個 $V$），使你的行走方向在定義域 $D$ 內處處都是**下坡**（$\dot{V} < 0$）且軌跡不會離開緊集區域（若要全域收斂則需 $V$ 具徑向無界性），即使不知道自己具體繞了什麼路線，最終也必然走回海平面（原點）！

### 2.2 同一動態、兩種 $V$：為何找不到 $V$ 不代表系統不穩定？

[▶ 11:35](https://youtu.be/1DFDvKrUGzs?t=695) 投影片 `08/00745.jpg` 與 `08/00815.jpg` 呈現了完全相同的二維系統動態 $\dot{x} = F\left(x\right)$（黃色螺旋線清晰地收斂回原點），但套上兩個不同的虛擬函數 $V$：

| 候選函數 | 等位集形狀 | 沿同一黃色收斂軌跡的 $V$ 值變化 | 能否用 Lyapunov 定理證出穩定？ |
|---|---|---|---|
| $V_1\left(x_1, x_2\right) = x_1^2 + x_2^2$（`08/00745.jpg`） | 同心圓 | 由外圈往內圈一路單調下降（$V = 3 \to 2 \to 1 \to 0$），處處 $\dot{V}_1 < 0$ | **可以**（好的 Lyapunov 函數） |
| $V_2\left(x_1, x_2\right) = x_1^2 + 4x_2^2$（`08/00815.jpg`） | 扁平橢圓 | 軌跡先切入 $V_2 = 2$ 內部（$V_2 < 2$），繞到上方後卻又穿出 $V_2 = 2$（該段 $\dot{V}_2 > 0$！） | **不行**（不好的 Lyapunov 函數） |

**極為關鍵的結論**：
> **Lyapunov 穩定定理只是充分條件（sufficient condition），不是必要條件（necessary condition）！**
> 換言之，選一個 $V$ 算出來發現 $\dot{V}$ 不滿足負定或半負定，**絕不代表系統不穩定**——可能只是你選的 $V$ 形狀不好（像上面那座橢圓山），只要換一個更合適的 $V$ 即可重新嘗試（線性系統可利用 LMI 系統化求解）。

> ⚠️ 逐字稿缺字：[▶ 11:38](https://youtu.be/1DFDvKrUGzs?t=698) 原字幕掉了一個否定詞而寫成「But you did not find one, that means this system is unstable」，與前後句「sufficient condition, not necessary; you can keep continue finding a new V」意思相反，實際應為「**doesn't** mean this system is unstable」。

---

## 3. 全域、半全域與局部穩定（Global, Semi-Global, Local Stability）

[▶ 14:25](https://youtu.be/1DFDvKrUGzs?t=865)

對應投影片 `08/00890.jpg`、`08/00945.jpg`，依穩定性成立的初始條件範圍與對控制增益的依賴程度，分為三個層次：

| 穩定層次 | 定義（初始條件範圍） | 投影片範例與判定機制 |
|---|---|---|
| **全域穩定（Globally Stable）** | 對狀態空間中**所有**初始條件（$x\left(0\right) \in \mathbb{R}^n$）皆穩定 | 例：$\dot{V} = -x^2$（搭配徑向無界 $V$），無論 $x$ 在何處皆 $\dot{V} < 0$ |
| **半全域穩定（Semi-Globally Stable）** | 對任意給定有界區域內的初始條件皆穩定，**前提是控制增益（gain）須依初始條件適當選取** | 例：$\dot{V} = -x^2\left(1 - \dfrac{x^2}{k}\right)$（$k$ 為可調控制增益）；若初始條件 $x\left(0\right) = 2$（$x^2 = 4$），只要選取 $k > 4$，即可使括號內 $> 0$ 而保證 $\dot{V} < 0$ |
| **局部穩定（Locally Stable）** | 僅對原點附近**某個受限區域（restricted area）**內的初始條件才穩定 | 吸引域大小固定受限，無法靠調大增益涵蓋任意遠的初始狀態；落於區域外即可能發散 |

- **半全域穩定的幾何直覺**（[▶ 16:45](https://youtu.be/1DFDvKrUGzs?t=1005)）：控制增益 $k$ 可以用來**撐大吸引域（domain of attraction）**。若原本 $k = 1$ 的吸引域包不住某個較遠的初始點 $x_0$，只要調大 $k$（例如調成 $k = 2$ 或 $k > x\left(0\right)^2$）就能擴大吸引域把該初始點包進來，使軌跡順利收斂回原點。

> 註：投影片 `08/00890.jpg` 在 Globally stable 寫成 `For all initial conditions x ∈ D, D ⊂ R^n`，嚴格意義上全域穩定是指 $D = \mathbb{R}^n$（且須配合下一集將介紹的徑向無界條件）。

---

## 4. 單擺的 Lyapunov 穩定性分析與 NSD 困境

[▶ 18:00](https://youtu.be/1DFDvKrUGzs?t=1080)

### 4.1 無摩擦單擺：$\dot{V} = 0$（保守振盪、穩定）

投影片 `08/01095.jpg`、`08/01145.jpg`（忽略擺桿質量）：

- **統御方程式（governing equation）**：
  $$
  ml\ddot{\theta} + mg\sin\theta = 0
  $$
- **狀態空間形式**（令 $x_1 = \theta,\ x_2 = \dot{\theta}$）：
  $$
  \begin{cases}
  \dot{x}_1 = x_2 \\
  \dot{x}_2 = -\dfrac{g}{l}\sin x_1
  \end{cases}
  $$
- **選取能量型 Lyapunov 候選函數**（位能與動能之和除以 $m l^2$）：
  $$
  V\left(x_1, x_2\right) = \frac{g}{l}\left(1 - \cos x_1\right) + \frac{1}{2}x_2^2
  $$
  - **全域 PSD vs. 局部 PD 檢驗**（[▶ 18:55](https://youtu.be/1DFDvKrUGzs?t=1135)）：當 $x_1 = 2\pi, -2\pi, \dots$ 且 $x_2 = 0$ 時，$1 - \cos\left(2\pi\right) = 0$，故在整個 $\mathbb{R}^2$ 上 $V$ 並非僅在原點為 $0$（在 $\mathbb{R}^2$ 上只是 PSD）；但在限制區域 $D = \left(-2\pi, 2\pi\right) \times \mathbb{R}$（或單一擺動週期 $\left(-\pi, \pi\right) \times \mathbb{R}$）內，$V$ 為局部 **PD**（對應 `Khalil` Example 4.3, pp. 118–119）。

- **計算 $\dot{V}$**（[▶ 19:50](https://youtu.be/1DFDvKrUGzs?t=1190)）：
  先求梯度列向量：
  $$
  \frac{\partial V}{\partial x} = \begin{bmatrix} \dfrac{\partial V}{\partial x_1} & \dfrac{\partial V}{\partial x_2} \end{bmatrix} = \begin{bmatrix} \dfrac{g}{l}\sin x_1 & x_2 \end{bmatrix}
  $$
  再與系統動態 $\dot{x}$ 相乘：
  $$
  \dot{V} = \frac{\partial V}{\partial x}\dot{x} = \begin{bmatrix} \dfrac{g}{l}\sin x_1 & x_2 \end{bmatrix}
  \begin{bmatrix} x_2 \\ -\dfrac{g}{l}\sin x_1 \end{bmatrix}
  = \frac{g}{l}x_2\sin x_1 - \frac{g}{l}x_2\sin x_1 = 0
  $$
- **結論**：$\dot{V} \equiv 0$（屬於 NSD），表示系統總機械能 $V$ 恆為常數（無摩擦、能量不散失）；在原點附近（能量不足以翻過頂點時）單擺於常數等位集上來回振盪（若初始能量更大則會持續繞圈旋轉），由 Lyapunov 定理得出原點為**穩定（stable）**，而非漸近穩定。

### 4.2 有摩擦單擺：$\dot{V} = -\dfrac{c}{m}x_2^2$（僅為 NSD 的困境）

[▶ 22:50](https://youtu.be/1DFDvKrUGzs?t=1370) 投影片 `08/01375.jpg`、`08/01630.jpg` 加入摩擦阻尼項（註：老師於 [▶ 23:00](https://youtu.be/1DFDvKrUGzs?t=1380) 口誤說成「inverse proportional to the velocity」，實際上由方程式中的 $+c\dot{\theta}$ 與 $-\frac{c}{m}x_2$ 可見阻尼與角速度成**正比**、方向相反）：

- **統御方程式與狀態空間**（投影片 `08/01375.jpg`）：
  $$
  ml\ddot{\theta} + mg\sin\theta + c\dot{\theta} = 0
  \quad\longrightarrow\quad
  \begin{cases}
  \dot{x}_1 = x_2 \\
  \dot{x}_2 = -\dfrac{g}{l}\sin x_1 - \dfrac{c}{m}x_2
  \end{cases}
  $$
  > 以下**不是逐字稿內容**，是核對因次與係數的補充：若從 $ml\ddot{\theta} + mg\sin\theta + c\dot{\theta} = 0$ 直接同除以 $ml$，阻尼係數應為 $-\dfrac{c}{ml}x_2$；若比照課本 `Khalil` §1.2.1 eq. (1.6)（p. 5）將切線摩擦力寫為 $c l \dot{\theta}$（使 $ml\ddot{\theta} + mg\sin\theta + c l \dot{\theta} = 0$），同除以 $ml$ 才會正好得投影片寫的 $-\dfrac{c}{m}x_2$。正負號與穩定性分析完全不受常數 $l$ 影響。

- **沿用同一個能量 Lyapunov 函數** $V = \dfrac{g}{l}\left(1 - \cos x_1\right) + \dfrac{1}{2}x_2^2$，求 $\dot{V}$：
  $$
  \dot{V} = \frac{g}{l}x_2\sin x_1 + x_2\left(-\frac{g}{l}\sin x_1 - \frac{c}{m}x_2\right) = -\frac{c}{m}x_2^2 \le 0
  $$

- **核心困境：$\dot{V} = -\dfrac{c}{m}x_2^2$ 是 ND 還是 NSD？**（[▶ 23:15](https://youtu.be/1DFDvKrUGzs?t=1395)）
  - **僅為 NSD（半負定），不是 ND！**
  - 原因：狀態空間是二維的 $\left(x_1, x_2\right)$，但 $\dot{V} = -\dfrac{c}{m}x_2^2$ **完全不包含 $x_1$**。只要角速度 $x_2 = 0$，不論角度 $x_1$ 是不是 $0$（例如單擺擺到最高點瞬間速度為零時），$\dot{V}$ 都會等於 $0$！
  - 因此單靠基礎 Lyapunov 定理（Theorem 4.1），我們**最多只能證明有摩擦單擺是「穩定」**，卻證不出物理直覺上顯然成立的「漸近穩定（最終停在底部 $\left(0, 0\right)$）」！

### 4.3 常見誤區辨析：$\dot{V} = 0$ 不代表 $V = 0$

[▶ 24:20](https://youtu.be/1DFDvKrUGzs?t=1460)（黑板 `08/01525.jpg`、投影片 `08/01630.jpg`）

老師特別提醒初學者最容易混淆的一步：
- 當 $x_2 = 0$ 時，我們只知道 $\dot{V} = 0$，這只表示**該瞬間 $V$ 的變化率為零（$V$ 不變、為常數）**，**絕對不代表 $V = 0$**！
- 因為 $V = \dfrac{g}{l}\left(1 - \cos x_1\right) + \dfrac{1}{2}x_2^2$ 還含有 $x_1$：只要 $x_1 \ne 0$（且非 $2n\pi$），即使 $x_2 = 0$，$V$ 依然大於 $0$。在整個水平線 $x_2 = 0,\ x_1 \in \mathbb{R}$ 上處處都有 $\dot{V} = 0$，但 $V$ 的數值隨 $x_1$ 不同而異。
- 老師於 [▶ 26:57](https://youtu.be/1DFDvKrUGzs?t=1617) 順口說「$\dot{V} = 0$ 表示 $V$ 的斜率為 $0$」；嚴格而言，$\dot{V}$ 是 $V$ **沿系統軌跡的時間變化率**，並非曲面的空間梯度為零（例如在 $x_2 = 0,\ x_1 \ne n\pi$ 處 $\dot{V} = 0$，但 $\dfrac{\partial V}{\partial x_1} = \dfrac{g}{l}\sin x_1 \ne 0$）。
- 要如何在 **$\dot{V}$ 僅為 NSD** 的情況下，仍進一步嚴格證明系統最終會收斂至原點（排除停在 $x_1 \ne 0,\ x_2 = 0$ 的可能）？這正是下一集（[第 09 集](09-invariant-set-lasalle-and-radially-unbounded.md)）**不變集（Invariant Set）與 LaSalle 不變集定理**要解決的關鍵問題！

---

## 5. 一頁速查表

### 方向導數與穩定性範圍

| 概念 | 公式／條件 | 關鍵一步／幾何意義 |
|---|---|---|
| 方向導數詮釋 | $\dot{V} = \dfrac{\partial V}{\partial x}\dot{x} = \nabla V \cdot f\left(x\right)$ | 系統動態 $f\left(x\right)$ 固定，$V$ 可自由重選；**找不到合適 $V$ 不代表系統不穩定**（充分非必要） |
| **全域穩定** | 對所有 $x\left(0\right) \in \mathbb{R}^n$ 皆成立（如 $\dot{V} = -x^2$） | 與初始狀態無關 |
| **半全域穩定** | 對任意給定有界初始條件，調大控制增益 $k$ 即可穩定 | 例：$\dot{V} = -x^2\left(1 - \dfrac{x^2}{k}\right)$，選 $k > x\left(0\right)^2$ 可擴大吸引域 |
| **局部穩定** | 僅在固定受限區域 $D$ 內穩定 | 無法透過調增益把吸引域無限擴大 |

### 單擺能量 Lyapunov 分析對照（$V = \dfrac{g}{l}\left(1 - \cos x_1\right) + \dfrac{1}{2}x_2^2$）

| 模型 | $\dot{V}$ 結果 | 定性與基礎 Lyapunov 定理結論 | 留待下集的問題 |
|---|---|---|---|
| 無摩擦單擺 | $\dot{V} \equiv 0$ | NSD $\implies$ **穩定**（保守系統永遠在常能量面振盪） | 無阻尼本來就不會漸近穩定 |
| 有摩擦單擺 | $\dot{V} = -\dfrac{c}{m}x_2^2 \le 0$ | **僅 NSD**（因不含 $x_1$，$x_2 = 0$ 整條線皆 $\dot{V} = 0$）$\implies$ 僅得**穩定** | $\dot{V} = 0$ 不代表 $V = 0$；須靠 **LaSalle 不變集定理**才證得出漸近穩定 |

---

## 6. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 有摩擦單擺 $\dot{V} = -\frac{c}{m}x_2^2$（NSD 困境） | 第 09 集（第五週）：**不變集（Invariant Set）與 LaSalle 不變集定理**，正式證明有摩擦單擺為漸近穩定 |
| 全域穩定與 $V = \frac{g}{l}\left(1 - \cos x_1\right) + \frac{1}{2}x_2^2$ 的多重零點 | 第 09 集（第五週）：**徑向無界（Radially Unbounded）**條件與全域漸近穩定（GAS） |
| 半全域穩定（增益 $k$ 依初始條件選取以擴大吸引域） | [第 12 集](12-feedback-linearization-and-high-gain-control.md)（第七週）：高增益控制器中增益選取影響最終有界範圍（GUUB） |

---

## 附：本集一句話總結

> **$\dot{V} = \nabla V \cdot f\left(x\right)$ 是虛擬曲面 $V$ 沿真實系統動態的方向導數，Lyapunov 定理只是充分條件（換一座「山」就可能成敗翻轉）；在區分全域、半全域（靠增益擴大吸引域）與局部穩定後，有摩擦單擺得出 $\dot{V} = -\frac{c}{m}x_2^2$ 僅為 NSD，點出單靠基礎定理不足以證明漸近穩定、必須引入 LaSalle 不變集定理的關鍵動機。**

---

*筆記依據程登湖教授「非線性控制系統」Lec08 第四週錄影逐字稿（whisper large-v3-turbo，28:23）、影片投影片／黑板畫面與課本 `Khalil` 3rd ed. §4.1 整理。*
