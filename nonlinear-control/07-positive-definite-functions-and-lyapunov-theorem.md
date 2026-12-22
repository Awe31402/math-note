---
course: 非線性控制系統（陽明交大機械系，程登湖，106 學年度）
episode: 7
lecture: Lec07（第三週 2/2）
date: Week 3
video: https://youtu.be/CzfXNn5eN2I
notes: 課本 `Khalil` 3rd ed. §4.1（pp. 111–115, Definition 4.1, Theorem 4.1）
---

# 第 7 集 · 第三週 (2/2)：正定函數、等位面直覺與李雅普諾夫穩定定理 [▶ 影片](https://youtu.be/CzfXNn5eN2I)

← 上一集：[06](06-reachable-set-linearization-and-observability.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[08](08-directional-derivatives-global-stability-and-pendulum-lyapunov.md) →

> **課程**：非線性控制系統（Nonlinear Control Systems），國立陽明交通大學（原交通大學 106 學年度）機械工程學系 — 第 7 集
> **講者**：程登湖教授
> **來源**：YouTube 錄影逐字稿（57:43，whisper large-v3-turbo，英語為主、穿插中文）＋ 影片投影片／黑板畫面核對 ＋ 課本 `Khalil` 3rd ed. §4.1（pp. 111–115）
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課本補充】` 指定課本 Khalil 3rd ed. 有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「asymptotically stable」常聽成「syntactically stable／syntactical stability」、「Lyapunov」聽成「labor／double／Aborard／upper normal／Diabolov／default／theobor／devolve」、「equilibrium point」聽成「green point／equivalent point／occurring point」、「level set / level surface」聽成「label set／label surface」、「chain rule」聽成「trend rules／change rule／strange rule／train rule」、「Lie derivative」於 43:25 聽成「the derivative」。以下正文均已依投影片、黑板畫面與控制術語還原。

> 這一集完整建構**李雅普諾夫（Lyapunov）第二法**的核心理論與幾何直覺：先複習穩定、不穩定與漸近穩定；再嚴格定義純量函數的**正定（PD）、半正定（PSD）、負定（ND）與半負定（NSD）**性質；透過 $V\left(x_1, x_2\right) = x_1^2 + 4x_2^2$ 的**等位集（level set）**破除「$V$ 值越大代表離原點越遠」的常見誤解；接著由連鎖律引出沿系統軌跡的**李導數（Lie derivative）** $\dot{V} = \nabla V \cdot f\left(x\right)$，正式敘述 **Lyapunov 穩定定理**（`Khalil` Theorem 4.1, p. 114）並透過梯度內積幾何與 2D 非線性實例演練；最後提醒挑選 Lyapunov 函數時應避開具有額外局部極小值的 PD 函數。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 複習：穩定、不穩定與漸近穩定](#1-複習穩定不穩定與漸近穩定)
- [2. 純量函數與正定／半正定／負定／半負定（PD, PSD, ND, NSD）](#2-純量函數與正定半正定負定半負定pd-psd-nd-nsd)
  - [2.1 純量函數 vs. 向量函數](#21-純量函數-vs-向量函數)
  - [2.2 PD、PSD、ND、NSD 定義與範例](#22-pdpsdndnsd-定義與範例)
- [3. 理解正定函數：等位面（Level Set）與四大思考題](#3-理解正定函數等位面level-set與四大思考題)
  - [3.1 圓形 vs. 橢圓等位集與關鍵迷思破除](#31-圓形-vs-橢圓等位集與關鍵迷思破除)
  - [3.2 從二次型四問銜接至連鎖律 $\dot{V}$](#32-從二次型四問銜接至連鎖律-dotv)
- [4. 李雅普諾夫穩定定理（Lyapunov Theorem）](#4-李雅普諾夫穩定定理lyapunov-theorem)
  - [4.1 定理敘述與 $C^1$ 條件](#41-定理敘述與-c1-條件)
  - [4.2 幾何直覺：為何 $\dot{V} \le 0$ 只保證穩定，而 $\dot{V} < 0$ 才漸近穩定？](#42-幾何直覺為何-dotv-le-0-只保證穩定而-dotv--0-才漸近穩定)
- [5. 李導數（Lie Derivative）與梯度內積視覺化](#5-李導數lie-derivative與梯度內積視覺化)
- [6. 二維非線性系統實例演練與「不好的 PD 函數」](#6-二維非線性系統實例演練與不好的-pd-函數)
  - [6.1 例題：$\dot{x}_1 = x_2 - x_1\left(x_1^2 + x_2^2\right),\ \dot{x}_2 = -x_1 - x_2\left(x_1^2 + x_2^2\right)$](#61-例題dotx_1--x_2---x_1leftx_12--x_22right-dotx_2---x_1---x_2leftx_12--x_22right)
  - [6.2 思考題：為何應避免具多個局部極小值的 PD 函數？](#62-思考題為何應避免具多個局部極小值的-pd-函數)
- [7. 一頁速查表](#7-一頁速查表)
- [8. 與後續集數的連結](#8-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本 |
|---|---|---|
| 複習：穩定、不穩定、漸近穩定 | [▶ 00:00](https://youtu.be/CzfXNn5eN2I?t=0) | `Khalil` §4.1 Definition 4.1（p. 112） |
| 純量／向量函數與 PD、PSD、ND、NSD 定義 | [▶ 02:57](https://youtu.be/CzfXNn5eN2I?t=177) | `Khalil` §4.1（p. 114） |
| 等位面（Level Set）與「$V$ 越大是否 $\lVert x \rVert$ 越大」迷思 | [▶ 08:45](https://youtu.be/CzfXNn5eN2I?t=525) | 課堂投影片與黑板 |
| 二次型四問與連鎖律推導 $\dot{V} = \nabla V \cdot f\left(x\right)$ | [▶ 21:15](https://youtu.be/CzfXNn5eN2I?t=1275) | `Khalil` §4.1（p. 114） |
| Lyapunov 穩定定理敘述與等位面幾何詮釋 | [▶ 29:15](https://youtu.be/CzfXNn5eN2I?t=1755) | `Khalil` §4.1 Theorem 4.1（pp. 114–115） |
| 李導數（Lie Derivative）與 $\nabla V \cdot \dot{x} < 0$ 視覺化 | [▶ 43:25](https://youtu.be/CzfXNn5eN2I?t=2605) | 課堂投影片 |
| 二維非線性例題演練、LMI 提示與多局部極小值陷阱 | [▶ 50:25](https://youtu.be/CzfXNn5eN2I?t=3025) | 課堂投影片與黑板 |

---

## 1. 複習：穩定、不穩定與漸近穩定

[▶ 00:00](https://youtu.be/CzfXNn5eN2I?t=0)

承接上一集結尾，對系統 $\dot{x} = f\left(x\right)$ 的平衡點 $x_e = 0$（狀態演化由向量場 $f\left(x\right)$ 驅動）：

1. **穩定（Stable）**：老師口頭概括為初始條件 $x\left(0\right)$ 離平衡點夠近時，對所有 $t \ge 0$ 狀態與平衡點的距離始終**有界（bounded）**（不必收斂回平衡點）。嚴格而言，穩定比單純有界更強，要求對**每一個** $\varepsilon > 0$ 都找得到 $\delta\left(\varepsilon\right) > 0$（詳見[第 05 集](05-limit-cycles-lipschitz-existence-uniqueness-and-stability.md) §6.2 與 `Khalil` §4.1 Definition 4.1, p. 112）。
2. **不穩定（Unstable）**：老師口頭說「距離不受界約束（not bounded）而發散」。
   - **來源對照**：以下**不是逐字稿內容**，是依嚴格定義更正的——「不穩定」的定義是「**不是穩定**」，不一定發散到無窮遠。例如 Van der Pol 振盪器的原點是不穩定平衡點，但軌跡全部有界（參見[第 05 集](05-limit-cycles-lipschitz-existence-uniqueness-and-stability.md) §2.2、§6.2）。
3. **漸近穩定（Asymptotically Stable, A.S.）**：除了穩定之外，從平衡點附近出發的軌跡在 $t \to \infty$ 時還會**收斂回平衡點**（$\lim_{t \to \infty} x\left(t\right) = x_e = 0$）。

---

## 2. 純量函數與正定／半正定／負定／半負定（PD, PSD, ND, NSD）

[▶ 02:57](https://youtu.be/CzfXNn5eN2I?t=177)

### 2.1 純量函數 vs. 向量函數

在定義 Lyapunov 函數之前，先區分輸出維度（黑板 `07/00480.jpg` 左側）：設 $x_1, x_2 \in \mathbb{R}^2$ 為行向量，

- **純量函數（scalar function）**：輸出為一維實數 $\in \mathbb{R}$，例如 $V\left(x_1, x_2\right) = x_1^T x_1 + x_2^T x_2 \in \mathbb{R}$。**Lyapunov 函數一定是純量函數**。
- **向量函數（vector function）**：輸出為向量 $\in \mathbb{R}^2$，例如 $g\left(x_1, x_2\right) = x_1 + x_2 \in \mathbb{R}^2$。

### 2.2 PD、PSD、ND、NSD 定義與範例

[▶ 04:55](https://youtu.be/CzfXNn5eN2I?t=295) 投影片（`07/00300.jpg`、`07/00380.jpg`）對純量函數 $V\left(x\right)$ 定義四種定性（其中 $x = \left[x_1, x_2\right]^T \in \mathbb{R}^2$ 或一般 $x \in \mathbb{R}^n$）：

1. **正定函數（Positive Definite, PD）**：
   $$
   V\left(0\right) = 0 \quad\text{且}\quad V\left(x\right) > 0 \quad \forall x \ne 0
   $$
   - 關鍵特性：**唯有在原點 $x = 0$ 處函數值才為 $0$**，其餘任意非零點皆嚴格為正。
   - **投影片範例**：$V\left(x\right) = x^2$、$V\left(x_1, x_2\right) = x_1^2 + 2x_2^2$。

2. **半正定函數（Positive Semi-Definite, PSD）**：
   $$
   V\left(0\right) = 0 \quad\text{且}\quad V\left(x\right) \ge 0 \quad \forall x \ne 0
   $$
   - 關鍵特性：**在原點以外的地方也允許函數值等於 $0$**。
   - **投影片範例**：
     - 例 1：$V\left(x_1, x_2\right) = x_1^2$（當 $x_1 = 0,\ x_2 \ne 0$ 時，$x \ne 0$ 但 $V = 0$）。
     - 例 2：投影片（`07/00300.jpg`、`07/00380.jpg`）為 $V\left(x_1, x_2\right) = \left(x_1^2 - 4x_2^2\right)^2$（只要 $x_1 = \pm 2x_2$，即使 $x \ne 0$ 仍滿足 $V = 0$）。
       - **來源對照**：黑板（`07/00480.jpg`）手寫成 $V\left(x\right) = x_1^2 - 4x_2^2$（漏了外層平方；照字面看在 $x_1^2 < 4x_2^2$ 時會變負，並非 PSD），同時老師口頭與黑板下方寫「$x_2 = x_1$ 時 $V = 0$」，也與係數 $4$ 不符。應以投影片的 $\left(x_1^2 - 4x_2^2\right)^2$（零點在 $x_1 = \pm 2x_2$）為準。

3. **負定函數（Negative Definite, ND）**（[▶ 07:40](https://youtu.be/CzfXNn5eN2I?t=460)）：
   $$
   V\left(0\right) = 0 \quad\text{且}\quad V\left(x\right) < 0 \quad \forall x \ne 0
   $$
   - 將 PD 函數加上負號即得 ND（如 $-x^2$、$-\left(x_1^2 + 2x_2^2\right)$）。

4. **半負定函數（Negative Semi-Definite, NSD）**：
   $$
   V\left(0\right) = 0 \quad\text{且}\quad V\left(x\right) \le 0 \quad \forall x \ne 0
   $$
   - 允許在非零點處亦等於 $0$（將 PSD 加負號即得 NSD）。

> 註：投影片 `07/00380.jpg` 標題為 `POSITIVE SEMI-DEFINITE`，但內文誤印少打 `semi` 字樣（寫成 `called positive definite if V(0)=0, V(x) >= 0`），實際由前一頁 `07/00300.jpg` 與口頭講解皆確認為 **positive semidefinite**。

---

## 3. 理解正定函數：等位面（Level Set）與四大思考題

[▶ 08:45](https://youtu.be/CzfXNn5eN2I?t=525)

### 3.1 圓形 vs. 橢圓等位集與關鍵迷思破除

考慮正定函數在三維空間的碗狀曲面（底面為 $x_1\text{–}x_2$ 平面、縱軸為 $V\left(x_1, x_2\right)$），在固定高度 $V = c$ 水平切一刀所投影下來的等高線稱為**等位集（level set）**或**等位面（level surface）**：

$$
S_c = \left\{\left(x_1, x_2\right) \in \mathbb{R}^2 \mid V\left(x_1, x_2\right) = c\right\}
$$

- **例 1（對稱圓形，投影片 `07/00540.jpg`）**：$V\left(x_1, x_2\right) = x_1^2 + x_2^2$，各高度 $c = 1, 2, 3$ 的等位集是一系列同心圓（半徑分別為 $1, \sqrt{2}, \sqrt{3}$）。
- **例 2（非對稱橢圓，投影片 `07/00740.jpg`）**：$V\left(x_1, x_2\right) = x_1^2 + 4x_2^2$，依然是 PD 函數，但等位集 $S_1 = \left\{x_1^2 + 4x_2^2 = 1\right\}$ 與 $S_2 = \left\{x_1^2 + 4x_2^2 = 2\right\}$ 變成**同心橢圓**（長軸沿 $x_1$、短軸沿 $x_2$）。

#### 關鍵思考題（黑板 `07/01080.jpg`）[▶ 14:15](https://youtu.be/CzfXNn5eN2I?t=855)

對 $V\left(x_1, x_2\right) = x_1^2 + 4x_2^2$，任取 $y = \left(y_1, y_2\right) \in \bar{S}_1$（故 $V\left(y\right) = 1$）與 $z = \left(z_1, z_2\right) \in \bar{S}_2$（故 $V\left(z\right) = 2$）。雖然 $V\left(z\right) > V\left(y\right)$，是否一定保證 $\lVert z \rVert^2 > \lVert y \rVert^2$（即 $z$ 離原點的歐氏距離必大於 $y$）？

**答案：不一定！（False）**

- **反例構造**（[▶ 18:35](https://youtu.be/CzfXNn5eN2I?t=1115)）：
  - 在內層橢圓 $\bar{S}_1$ 上取長軸端點 $y = \left(1, 0\right)$：此時 $V\left(y\right) = 1$，離原點距離 $\lVert y \rVert = 1$。
  - 在外層橢圓 $\bar{S}_2$ 上取短軸端點 $z = \left(0, \dfrac{1}{\sqrt{2}}\right)$：此時 $V\left(z\right) = 4 \cdot \dfrac{1}{2} = 2 > 1$，但離原點距離 $\lVert z \rVert = \dfrac{1}{\sqrt{2}} \approx 0.707 < 1 = \lVert y \rVert$！
- **核心啟示**（[▶ 20:10](https://youtu.be/CzfXNn5eN2I?t=1210)）：非線性系統解不出 $x\left(t\right)$ 時，Lyapunov 方法是透過追蹤純量 $V\left(x\right)$ 來間接推論 $x$ 的行為；務必牢記 **$V$ 值較大不代表狀態範數 $\lVert x \rVert$ 一定較大**，唯一能精準鎖定原點位置的是「$V\left(x\right) = 0 \iff x = 0$」。

### 3.2 從二次型四問銜接至連鎖律 $\dot{V}$

[▶ 21:15](https://youtu.be/CzfXNn5eN2I?t=1275) 投影片（`07/01755.jpg`）對一般二次型正定函數 $z\left(x_1, x_2\right) = c_1 x_1^2 + c_2 x_2^2$（$c_1, c_2 > 0$）提出四個問題，逐步導出 Lyapunov 方法的核心邏輯：

1. **若 $z$ 為 PD，當 $z = 0$ 時，$x_1, x_2$ 必為 $0$ 嗎？** → **是**（PD 定義保證原點為唯一零點）。
2. **若 $z\left(x_1, x_2\right) = c$，$x_1, x_2$ 在哪裡？** → 落在高度 $c$ 對應的**整個等位集軌道**上，無法鎖定單一點。
3. **若 $z\left(x_1, x_2\right) > z\left(y_1, y_2\right)$，是否代表 $\lVert \left[x_1, x_2\right]^T \rVert > \lVert \left[y_1, y_2\right]^T \rVert$？** → **否**（見 3.1 節橢圓反例）。
4. **已知系統動態 $\dot{x} = f\left(x\right)$（但不知道解析解 $x\left(t\right)$），如何得知 $V\left(x\right)$ 隨時間的變化量？**（[▶ 22:50](https://youtu.be/CzfXNn5eN2I?t=1370)）
   - 使用**連鎖律（chain rule）**求 $V$ 對時間的全導數（黑板 `07/01550.jpg`、`07/01780.jpg`）：
     $$
     \dot{V}\left(x\right) \triangleq \frac{dV}{dt} = \frac{\partial V}{\partial x}\frac{dx}{dt} = \frac{\partial V}{\partial x} f\left(x\right)
     $$
   - 其中 $\dfrac{\partial V}{\partial x}$ 是 $V$ 對狀態的梯度（例如對 $V = x_1^2 + x_2^2$ 偏微分得 $2x_1, 2x_2$；註：老師於 [▶ 27:11](https://youtu.be/CzfXNn5eN2I?t=1631) 黑板 `07/01780.jpg` 先將梯度寫成直的行向量，隨後於 [▶ 53:21](https://youtu.be/CzfXNn5eN2I?t=3201) 明確修正為列向量，因為 $\dfrac{\partial V}{\partial x} f\left(x\right)$ 相乘時 $\dfrac{\partial V}{\partial x}$ 應為列向量），一旦我們選好 $V$ 就完全已知；而 $\dfrac{dx}{dt} = f\left(x\right)$ 就是給定的系統動態，也完全已知！
   - **Lyapunov 方法的靈魂**：**完全不必解出 ODE 的解析解 $x\left(t\right)$**，只要直接計算 $\dot{V} = \dfrac{\partial V}{\partial x} f\left(x\right)$ 並驗證：
     1. $V\left(x\right)$ 為 PD（只有原點處 $V = 0$）；
     2. $\dot{V}\left(x\right)$ 為 ND（原點以外處處嚴格遞減）。
     就能直接推得 $t \to \infty$ 時 $V\left(x\left(t\right)\right) \to 0$，進而由 PD 性保證 $x\left(t\right) \to 0$（漸近穩定）！

---

## 4. 李雅普諾夫穩定定理（Lyapunov Theorem）

[▶ 29:15](https://youtu.be/CzfXNn5eN2I?t=1755)

### 4.1 定理敘述與 $C^1$ 條件

對應投影片 `07/02050.jpg` 與課本 `Khalil` §4.1 Theorem 4.1（p. 114）：

> **Lyapunov 穩定定理（Theorem 4.1）**：
> 設 $x = 0$ 為自治系統 $\dot{x} = f\left(x\right)$ 的平衡點，$D \subset \mathbb{R}^n$ 為包含原點 $x = 0$ 的定義域（domain）。若存在一個**連續可微（continuously differentiable, $C^1$）**的純量函數 $V: D \to \mathbb{R}$ 滿足：
> 1. $V\left(0\right) = 0$ 且對所有 $x \in D - \left\{0\right\}$ 有 $V\left(x\right) > 0$（即 $V$ 在 $D$ 上為 **PD**）；
> 2. 對所有 $x \in D$ 有 $\dot{V}\left(x\right) \le 0$（即 $\dot{V}$ 在 $D$ 上為 **NSD**）；
>
> 則平衡點 $x = 0$ 為**穩定（stable）**。
>
> 此外，若將條件 2 加強為：
> 3. 對所有 $x \in D - \left\{0\right\}$ 有 $\dot{V}\left(x\right) < 0$（即 $\dot{V}$ 在 $D$ 上為 **ND**）；
>
> 則平衡點 $x = 0$ 為**漸近穩定（asymptotically stable）**。

> 註：投影片初始畫面（`07/01830.jpg`）在條件 2 誤印為 $\dot{V}\left(x\right) < 0\ \text{in } D$，老師在課堂中 [▶ 33:45](https://youtu.be/CzfXNn5eN2I?t=2025) 立即修正為 $\dot{V}\left(x\right) \le 0\ \text{in } D$（見 `07/02050.jpg`）。

- **映射觀念**（[▶ 31:00](https://youtu.be/CzfXNn5eN2I?t=1860)）：$V: D \to \mathbb{R}$ 就像一台販賣機，把 $n$ 維狀態輸入 $x \in D \subset \mathbb{R}^n$ 映射成一維純量輸出 $V\left(x\right) \in \mathbb{R}$。
- **為何要求 $V$ 連續可微（$C^1$）？**：老師於 [▶ 32:41](https://youtu.be/CzfXNn5eN2I?t=1961) 口頭說「$V$ 必須是 $C^1$，否則解不唯一（$C^0$ 只保證存在）」。
  - **來源對照**：以下**不是逐字稿內容**，是依定理條件釐清的——ODE 解的存在與唯一性取決於**系統動態 $f\left(x\right)$**（見[第 05 集](05-limit-cycles-lipschitz-existence-uniqueness-and-stability.md) §5）；此處要求**Lyapunov 函數 $V\left(x\right)$** 為 $C^1$，是為了保證偏導數 $\dfrac{\partial V}{\partial x}$ 存在且連續，使 $\dot{V} = \dfrac{\partial V}{\partial x} f\left(x\right)$ 有定義且連續。

### 4.2 幾何直覺：為何 $\dot{V} \le 0$ 只保證穩定，而 $\dot{V} < 0$ 才漸近穩定？

[▶ 34:10](https://youtu.be/CzfXNn5eN2I?t=2050)（黑板 `07/02180.jpg`）

物理上真正存在的是底面 $x_1\text{–}x_2$ 平面上的系統動態 $\dot{x} = f\left(x\right)$ 與軌跡；縱軸上的碗狀曲面 $V\left(x_1, x_2\right)$ 是我們**虛擬構造（virtual function）**出來的分析工具。將平面上的每一個狀態點投影到碗面上對應高度 $V$：

1. **當 $\dot{V}\left(x\right) \le 0$（NSD）時 → 只保證穩定**：
   - 老師口頭說明：因為允許在原點以外的某處出現 $\dot{V} = 0$，此時 $V$ 可能停止下降而停留在常數 $c > 0$ 的等位集軌道上，雖不會發散到無窮遠，卻也未必能繼續往下掉到原點 $0$——這正是**穩定（stable）**。
   - 以下**不是逐字稿內容**，是依課本 `Khalil` p. 115–116 補充釐清的：嚴格而言，$\dot{V}\left(x\right) = 0$ 在單一點成立只代表**那一瞬間** $V$ 不下降，軌跡穿過該點後仍可能繼續下降（這正是第 08–09 集 LaSalle 不變集定理要處理的情形）。$\dot{V} \le 0$ 真正保證的是 $V\left(x\left(t\right)\right) \le V\left(x\left(0\right)\right)$，因此軌跡永遠出不了緊集 $\left\{x \mid V\left(x\right) \le c\right\}$。
2. **當 $\dot{V}\left(x\right) < 0$（ND，$x \ne 0$）時 → 漸近穩定**：
   - 老師口頭說明：除了原點以外，碗面上任何位置都不允許 $\dot{V} = 0$，因此 $V$ 持續嚴格下降至碗底 $V = 0$，由 PD 性推得 $x \to 0$。
   - 【課本補充】嚴格數學上，單純「嚴格遞減」本身仍可能趨近某個正下界 $c > 0$；`Khalil` §4.1（p. 116）利用緊環域上 $\dot{V} \le -\gamma < 0$ 的反證法，才嚴格排除 $V\left(x\left(t\right)\right)$ 停在 $c > 0$ 的可能，證得 $V\left(x\left(t\right)\right) \to 0$。

> 【課本補充】`Khalil` §4.1（p. 115, Fig. 4.1）利用緊集 $\Omega_\beta = \left\{x \in B_r \mid V\left(x\right) \le \beta\right\}$ 嚴格證明了 Theorem 4.1 的 $\varepsilon\text{–}\delta$ 穩定性（找 $B_\delta \subset \Omega_\beta \subset B_r \subset B_\varepsilon$）；本集著重等位面幾何直覺，未展開完整 $\varepsilon\text{–}\delta$ 形式證明。

---

## 5. 李導數（Lie Derivative）與梯度內積視覺化

[▶ 43:25](https://youtu.be/CzfXNn5eN2I?t=2605)

在控制理論中，純量函數 $V\left(x\right)$ 沿著動態系統 $\dot{x} = f\left(x\right)$ 的時間導數 $\dot{V} = \dfrac{\partial V}{\partial x} f\left(x\right)$ 常稱為**李導數（Lie derivative）**（投影片 `07/02610.jpg`）。

### 一維檢驗：$\dot{x} = -x$ 與 $V\left(x\right) = \dfrac{1}{2}x^2$

[▶ 43:35](https://youtu.be/CzfXNn5eN2I?t=2615)

1. 選取 PD 函數 $V\left(x\right) = \dfrac{1}{2}x^2$，求其沿系統軌跡的導數：
   $$
   \dot{V} = \frac{\partial V}{\partial x}\frac{dx}{dt} = x \cdot \left(-x\right) = -x^2 < 0 \qquad \forall x \ne 0
   $$
2. **幾何意義對照**（在 $x = 1$ 處）：
   - 虛擬函數值 $V\left(1\right) = \dfrac{1}{2}$，其斜率（梯度）為 $\left.\dfrac{\partial V}{\partial x}\right|_{x=1} = +1 > 0$（往右爬坡）。
   - 實際系統速度為 $\dot{x} = -1 < 0$（往左移動），因此狀態往左走會使 $V$ 往坡下掉（例如掉到 $0.25$），代數算出 $\dot{V}\left(1\right) = -1 < 0$ 與幾何觀察完全吻合。
   - **為何 ND 條件必須排除原點 $D - \left\{0\right\}$？**（[▶ 46:16](https://youtu.be/CzfXNn5eN2I?t=2776)）：因為 $V\left(x\right)$ 在原點 $x = 0$ 是全域極小值，極小值處的梯度斜率必為 $0$（$\left.\dfrac{\partial V}{\partial x}\right|_{0} = 0$），所以 $\dot{V}\left(0\right)$ 必然等於 $0$，不可能小於 $0$。

### 二維內積視覺化（投影片 `07/02910.jpg`）

[▶ 48:25](https://youtu.be/CzfXNn5eN2I?t=2905)

在二維或高維空間中，$\dot{V}$ 就是**梯度向量 $\nabla V$** 與**系統速度向量 $\dot{x} = f\left(x\right)$** 的**內積（dot product）**：

$$
\dot{V} = \nabla V \cdot \dot{x} = \lVert \nabla V \rVert \, \lVert \dot{x} \rVert \cos\varphi
$$

- 對本例這種單調上升的碗狀 PD 函數 $V\left(x_1, x_2\right)$（例如 $x_1^2 + x_2^2$），梯度 $\nabla V$ 指向函數上升最快的方向，也就是處處**從原點向外指（pointing outwards）**（註：一般非單調的 PD 函數不一定處處向外，例如下方 6.2 節的 EX 2）。
- 要讓 $\dot{V} < 0$，兩個向量的夾角 $\varphi$ 必須大於 $90^\circ$（$\varphi > 90^\circ$，方向大致相反），亦即真實系統的速度向量 $\dot{x}$ 必須**指向等位面內側（pointing inwards）**——這意味著軌跡不斷穿越更低高度的等位面往原點收斂！

---

## 6. 二維非線性系統實例演練與「不好的 PD 函數」

### 6.1 例題：$\dot{x}_1 = x_2 - x_1\left(x_1^2 + x_2^2\right),\ \dot{x}_2 = -x_1 - x_2\left(x_1^2 + x_2^2\right)$

[▶ 50:25](https://youtu.be/CzfXNn5eN2I?t=3025)（投影片 `07/03050.jpg`、黑板 `07/03260.jpg`）

考慮二維非線性自治系統：

$$
\begin{cases}
\dot{x}_1 = x_2 - x_1\left(x_1^2 + x_2^2\right) \\
\dot{x}_2 = -x_1 - x_2\left(x_1^2 + x_2^2\right)
\end{cases}
$$

**問題**：(Q1) 平衡點在哪？(Q2) 平衡點是穩定還是漸近穩定？

- **Step 1：求平衡點**
  令 $\dot{x}_1 = 0,\ \dot{x}_2 = 0$，得平衡點 $\left(x_1, x_2\right) = \left(0, 0\right)$。
  > 以下**不是逐字稿內容**，是依方程式驗證無其他實數平衡點的推論：將第一式乘 $x_1$、第二式乘 $x_2$ 後相加，得 $-\left(x_1^2 + x_2^2\right)^2 = 0 \implies x_1^2 + x_2^2 = 0 \implies \left(x_1, x_2\right) = \left(0, 0\right)$ 確實是唯一實數平衡點。

- **Step 2：選擇 Lyapunov 候選函數**
  【口頭】[▶ 51:42](https://youtu.be/CzfXNn5eN2I?t=3102) 對一般非線性系統**沒有系統化的萬用公式**能直接算出 Lyapunov 函數，通常靠經驗試選（若這組失敗就換另一組）；但若是**線性系統**，可用**線性矩陣不等式（Linear Matrix Inequality, LMI）**系統化求得。

  此題嘗試最簡單的二次型函數：
  $$
  V\left(x_1, x_2\right) = \frac{1}{2}\left(x_1^2 + x_2^2\right)
  $$
  顯然 $V\left(0, 0\right) = 0$ 且對所有 $\left(x_1, x_2\right) \ne \left(0, 0\right)$ 皆有 $V > 0$，故 **$V$ 為 PD**。

- **Step 3：計算 $\dot{V}$**
  注意 $\dfrac{\partial V}{\partial x}$ 為列向量（row vector）：
  $$
  \frac{\partial V}{\partial x} = \begin{bmatrix} \dfrac{\partial V}{\partial x_1} & \dfrac{\partial V}{\partial x_2} \end{bmatrix} = \begin{bmatrix} x_1 & x_2 \end{bmatrix}
  $$
  代入 $\dot{V} = \dfrac{\partial V}{\partial x} \dot{x}$ 並展開（黑板 `07/03260.jpg` 漏抄第二式 $-x_1$ 前的負號，但口頭 [▶ 54:34](https://youtu.be/CzfXNn5eN2I?t=3274) 立即補回負號並對照投影片 `07/03050.jpg` 確認）：
  $$
  \begin{aligned}
  \dot{V}\left(x\right) &= \begin{bmatrix} x_1 & x_2 \end{bmatrix}
  \begin{bmatrix} x_2 - x_1\left(x_1^2 + x_2^2\right) \\ -x_1 - x_2\left(x_1^2 + x_2^2\right) \end{bmatrix} \\
  &= x_1 x_2 - x_1^2\left(x_1^2 + x_2^2\right) - x_2 x_1 - x_2^2\left(x_1^2 + x_2^2\right) \\
  &= -\left(x_1^2 + x_2^2\right)^2
  \end{aligned}
  $$
  交互項 $+x_1 x_2$ 與 $-x_2 x_1$ 完美抵銷，結果對所有 $\left(x_1, x_2\right) \ne \left(0, 0\right)$ 皆嚴格小於 $0$，故 **$\dot{V}$ 為 ND**。

- **Step 4：結論**
  由 Lyapunov 穩定定理（$V$ 為 PD 且 $\dot{V}$ 為 ND），**不必求出此非線性 ODE 的解析解**，即可確定原點 $\left(0, 0\right)$ 為**漸近穩定（Asymptotically Stable）**。老師於 [▶ 54:34](https://youtu.be/CzfXNn5eN2I?t=3274) 補充「no matter where you started」——嚴格來說，Theorem 4.1 本身只給**局部**漸近穩定；本例之所以能對任意初始條件皆收斂（全域漸近穩定），是因為 $V\left(x\right) = \dfrac{1}{2}\left(x_1^2 + x_2^2\right)$ 在整個 $\mathbb{R}^2$ 滿足且具**徑向無界（radially unbounded）**性質（將於第 08–09 集正式討論）。

### 6.2 思考題：為何應避免具多個局部極小值的 PD 函數？

[▶ 56:20](https://youtu.be/CzfXNn5eN2I?t=3380) 投影片（`07/03400.jpg`）並排兩個一維正定函數：
- **EX 1**：光滑單谷碗狀曲線（僅在原點有唯一極小值）。
- **EX 2**：在原點為 $0$、其餘處皆嚴格 $> 0$（故定義上**仍然是 PD 函數**！），但在左右兩側各多出一個凹谷（共有 $3$ 個局部極小值）。

**為何 EX 2 是不好的 Lyapunov 候選函數？**
因為在原點以外的局部極小值（與局部極大值）處，函數斜率 $\dfrac{\partial V}{\partial x} = 0$，導致 $\dot{V} = \dfrac{\partial V}{\partial x} f\left(x\right)$ 在這些非零點上必然等於 $0$——如此一來就**不可能驗證 $\dot{V}$ 為負定（ND）**，無法用定理證明漸近穩定。因此挑選 Lyapunov 函數時，應盡量選沒有額外局部極小值的單調遞增碗狀函數。

---

## 7. 一頁速查表

### 函數定性與等位面關鍵觀念

| 概念 | 條件（純量函數 $V: D \to \mathbb{R}$） | 關鍵一步／常見陷阱 |
|---|---|---|
| PD（正定） | $V\left(0\right) = 0$；$V\left(x\right) > 0,\ \forall x \in D - \left\{0\right\}$ | **唯一零點在原點**；$V\left(x\right) = 0 \iff x = 0$ |
| PSD（半正定） | $V\left(0\right) = 0$；$V\left(x\right) \ge 0,\ \forall x \in D - \left\{0\right\}$ | 非零點亦允許為 $0$（如 $x_1^2$ 或 $\left(x_1^2 - 4x_2^2\right)^2$） |
| ND / NSD | $-V$ 為 PD / PSD | 決定 $\dot{V}$ 是漸近穩定（ND）或僅穩定（NSD） |
| 等位集（Level Set） | $S_c = \left\{x \mid V\left(x\right) = c\right\}$ | **$V\left(z\right) > V\left(y\right)$ 不代表 $\lVert z \rVert > \lVert y \rVert$**（橢圓 $x_1^2 + 4x_2^2$ 長短軸反例） |

### Lyapunov 穩定定理（`Khalil` Theorem 4.1, p. 114）

| 結論 | 條件（自治系統 $\dot{x} = f\left(x\right)$，$x_e = 0$，$V \in C^1$） | 幾何關鍵一步 |
|---|---|---|
| **穩定（Stable）** | $V$ 為 PD，$\dot{V} = \dfrac{\partial V}{\partial x} f\left(x\right) \le 0$（NSD）in $D$ | 保證 $V\left(x\left(t\right)\right) \le V\left(x\left(0\right)\right)$，軌跡不出緊等位集 $\left\{V \le c\right\}$（單點 $\dot{V}=0$ 僅代表該瞬間不下降） |
| **漸近穩定（A.S.）** | $V$ 為 PD，$\dot{V} = \dfrac{\partial V}{\partial x} f\left(x\right) < 0$（ND）in $D - \left\{0\right\}$ | 處處 $\nabla V \cdot \dot{x} < 0$（夾角 $> 90^\circ$），被迫持續下降至 $V = 0 \implies x \to 0$ |
| 選 $V$ 原則 | 避免額外局部極小值 | 額外極小值處 $\dfrac{\partial V}{\partial x} = 0 \implies \dot{V} = 0$，破壞 ND 條件 |

---

## 8. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| $\dot{V} = \nabla V \cdot f\left(x\right)$ 與方向導數（Directional Derivative） | 第 08 集（第四週）：方向導數、局部／半全域／全域穩定與 LaSalle 不變集定理（處理 $\dot{V}$ 僅為 NSD 卻仍漸近穩定的情形） |
| 徑向無界（Radially Unbounded）與全域穩定 | 第 08–09 集（第四至五週）：由局部漸近穩定推廣至全域漸近穩定（GAS） |
| 自治系統 Lyapunov 定理 | 第 09–11 集（第五至六週）：推廣至非自治系統 $V\left(t, x\right)$（須加 Decrescent、Class $\mathcal{K}/\mathcal{KL}$ 與 UUB） |
| Lyapunov 函數設計控制器 | 第 12–27 集（第七至十六週）：Backstepping、Adaptive、Robust、RISE、Switched Systems 全程以構造 $V$ 使 $\dot{V} < 0$ 為核心 |

---

## 附：本集一句話總結

> **Lyapunov 第二法把「解不出非線性 ODE」的難題，轉化為構造一個僅在原點為零的虛擬碗狀函數 $V\left(x\right)$，並透過連鎖律檢驗 $\dot{V} = \nabla V \cdot f\left(x\right)$ 的正負號：$\dot{V} \le 0$ 把軌跡關在等位面內保證穩定，$\dot{V} < 0$ 則迫使能量持續滑落至碗底 $V = 0$ 而保證漸近穩定。**

---

*筆記依據程登湖教授「非線性控制系統」Lec07 第三週 (2/2) 錄影逐字稿（whisper large-v3-turbo，57:43）、影片投影片／黑板畫面與課本 `Khalil` 3rd ed. §4.1 整理。*
