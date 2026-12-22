---
course: 非線性控制系統（陽明交大機械系，程登湖，106 學年度）
episode: 9
lecture: Lec09（第五週）
date: Week 5
video: https://youtu.be/ERJcIBWkEGo
notes: 課本 `Khalil` 3rd ed. §4.2（pp. 126–129, Thm. 4.4, Cor. 4.1）、§4.1（pp. 123–124, R.U.）、§4.5（pp. 149–154, Thm. 4.8）
---

# 第 9 集 · 第五週：不變集、LaSalle 定理、徑向無界與非自治系統穩定性導入 [▶ 影片](https://youtu.be/ERJcIBWkEGo)

← 上一集：[08](08-directional-derivatives-global-stability-and-pendulum-lyapunov.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[10](10-nonautonomous-stability-class-k-kl-functions.md) →

> **課程**：非線性控制系統（Nonlinear Control Systems），國立陽明交通大學（原交通大學 106 學年度）機械工程學系 — 第 9 集
> **講者**：程登湖教授
> **來源**：YouTube 錄影逐字稿（49:00，whisper large-v3-turbo，英語為主、少量中文）＋ 影片投影片／黑板畫面核對 ＋ 課本 `Khalil` 3rd ed. §4.2、§4.5
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課本補充】` 指定課本 Khalil 3rd ed. 有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「LaSalle's theorem」聽成「The Sass theory／Assault theory」、「Lyapunov」聽成「variable／Deboe／double／Diabolot／labor／level／default／stable」、「equilibrium point」聽成「green point／equivalent point／Equalient point／regular point」、「transient response」聽成「transcendence response」、「asymptotically stable」聽成「syntactically stable／entirely stable／essentially stable」、「radially unbounded」聽成「readily unbounded／relatively unbounded／really unbounded／already unbounded／already abandoned」、「decrescent」聽成「decreasing／equation」、「Euclidean distance」聽成「Kline distance」、「invariant set」於 06:05 聽成「imbaron set」。以下正文均已依投影片、黑板畫面與控制術語還原。

> 這一集補齊**自治系統 Lyapunov 穩定性理論**的最後兩塊拼圖，並正式跨入**非自治系統**：先定義**不變集（invariant set）**與 **LaSalle 不變集定理**（`Khalil` Theorem 4.4 & Corollary 4.1, p. 128），解決上一集有摩擦單擺 $\dot{V} = -\frac{c}{m}x_2^2$ 僅為 NSD 卻能嚴格證明漸近穩定的困境；順帶比較線性控制（暫態響應）與 Lyapunov 理論（收斂保證）的差異，並推導線性系統用 **LMI** 找二次型 $V = x^T P x$ 的由來；接著定義**徑向無界（radially unbounded）**並以 4 道自治例題破除誤區；最後正式定義**非自治系統的一致穩定（uniformly stable）、時變 PSD / PD / Decrescent / R.U.** 與 **Theorem 4.8**，並展示研究論文中的實際時變 Lyapunov 函數範例。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 不變集（Invariant Set）的定義與範例](#1-不變集invariant-set的定義與範例)
- [2. LaSalle 不變集定理與有摩擦單擺完整證明](#2-lasalle-不變集定理與有摩擦單擺完整證明)
  - [2.1 LaSalle 定理（Theorem 4.4）與推論（Corollary 4.1）](#21-lasalle-定理theorem-44與推論corollary-41)
  - [2.2 應用於有摩擦單擺：從直線 $E$ 縮小至點 $M$](#22-應用於有摩擦單擺從直線-e-縮小至點-m)
  - [2.3 補充：Lyapunov 理論與暫態響應、線性系統 LMI 推導](#23-補充lyapunov-理論與暫態響應線性系統-lmi-推導)
- [3. 徑向無界函數（Radially Unbounded Functions，自治系統）](#3-徑向無界函數radially-unbounded-functions自治系統)
- [4. 非自治系統穩定性導入與時變函數四大性質](#4-非自治系統穩定性導入與時變函數四大性質)
  - [4.1 一致穩定與一致收斂的意義](#41-一致穩定與一致收斂的意義)
  - [4.2 時變函數 $W\left(x, t\right)$ 的 PSD、PD、Decrescent 與 R.U.](#42-時變函數-wleftx-tright-的-psdpddecrescent-與-ru)
  - [4.3 非自治穩定定理（Theorem 4.8）與研究論文實例](#43-非自治穩定定理theorem-48與研究論文實例)
- [5. 一頁速查表](#5-一頁速查表)
- [6. 與後續集數的連結](#6-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本 |
|---|---|---|
| 回顧有摩擦單擺困境與不變集定義／三大範例 | [▶ 00:00](https://youtu.be/ERJcIBWkEGo?t=0) | `Khalil` §4.2（pp. 126–128） |
| LaSalle 定理（Thm. 4.4）、Corollary 4.1 與單擺證明 | [▶ 09:20](https://youtu.be/ERJcIBWkEGo?t=560) | `Khalil` §4.2 Thm. 4.4, Cor. 4.1（p. 128） |
| Lyapunov 無法看暫態響應；線性系統 $V = x^T P x$ 與 LMI | [▶ 16:30](https://youtu.be/ERJcIBWkEGo?t=990) | 課堂黑板補充 |
| 自治系統徑向無界函數（R.U.）定義與 4 道例題 | [▶ 26:10](https://youtu.be/ERJcIBWkEGo?t=1570) | `Khalil` §4.1（pp. 123–124） |
| 非自治系統：一致穩定、時變 PSD/PD/Decrescent/R.U. 與 Thm. 4.8 | [▶ 30:15](https://youtu.be/ERJcIBWkEGo?t=1815) | `Khalil` §4.5（pp. 149–154, Thm. 4.8） |

---

## 1. 不變集（Invariant Set）的定義與範例

[▶ 00:00](https://youtu.be/ERJcIBWkEGo?t=0)

承接[第 08 集](08-directional-derivatives-global-stability-and-pendulum-lyapunov.md)結尾的有摩擦單擺：$\dot{x}_1 = x_2,\ \dot{x}_2 = -\dfrac{g}{l}\sin x_1 - \dfrac{c}{m}x_2$，選能量函數 $V = \dfrac{g}{l}\left(1 - \cos x_1\right) + \dfrac{1}{2}x_2^2$ 得 $\dot{V} = -\dfrac{c}{m}x_2^2$（僅為 NSD），單靠基礎 Lyapunov 定理只能證「穩定」而證不出物理上明顯的「漸近穩定」。為彌補這個落差，引入**不變集（invariant set）**。

### 定義（投影片 `09/00260.jpg`）[▶ 04:19](https://youtu.be/ERJcIBWkEGo?t=259)

> **不變集（Invariant Set）**：
> 針對自治系統 $\dot{x} = f\left(x\right)$，若集合 $M$ 滿足：只要初始狀態 $x\left(0\right) \in M$，則對所有時間 $t$，軌跡都滿足 $x\left(t\right) \in M$（永不離開 $M$），則稱 $M$ 為該系統的**不變集**。
> （若限定對所有 $t \ge 0$ 留在集合內，則稱**正不變集 positively invariant set**。）

### 三個典型不變集範例（黑板 `09/00580.jpg`）[▶ 05:55](https://youtu.be/ERJcIBWkEGo?t=355)

1. **平衡點（equilibrium point）**：在 $x_e$ 處 $f\left(x_e\right) = 0$，出發於 $x_e$ 便永遠停在 $x_e$，因此平衡點本身即為不變集。
2. **極限環（limit cycle）**：軌跡一旦落在極限環軌道上，就永遠留在該封閉軌道上繞行。
3. **由 $\dot{V} \le 0$ 構造的水平截集 $\Omega = \left\{x \mid V\left(x\right) \le \bar{V}\right\}$**：
   - 雖然解不出 ODE，但只要 $\dot{V} \le 0$，$V$ 永不增加，故從 $V\left(x\left(0\right)\right) \le \bar{V}$ 出發的軌跡永遠無法穿出 $V = \bar{V}$ 的等位面邊界，該投影區域自動成為一個**正不變集**（註：若要拿來當作下方 LaSalle 定理的緊集 $\Omega$，還必須確認 $\left\{V \le \bar{V}\right\}$ 是**有界**的，詳見 `Khalil` p. 128）。

---

## 2. LaSalle 不變集定理與有摩擦單擺完整證明

### 2.1 LaSalle 定理（Theorem 4.4）與推論（Corollary 4.1）

[▶ 09:20](https://youtu.be/ERJcIBWkEGo?t=560) 對應投影片 `09/00740.jpg`、`09/01175.jpg` 與課本 `Khalil` §4.2（p. 128）：

> **LaSalle 不變集定理（`Khalil` Theorem 4.4, p. 128）**：
> 設 $\Omega \subset D$ 為自治系統 $\dot{x} = f\left(x\right)$ 的一個**緊集（compact set，在 $\mathbb{R}^n$ 中即閉且有界）**且為**正不變集（positively invariant）**。設 $V: D \to \mathbb{R}$ 為連續可微函數且在 $\Omega$ 上滿足 $\dot{V}\left(x\right) \le 0$。令
> $$
> E = \left\{x \in \Omega \mid \dot{V}\left(x\right) = 0\right\}
> $$
> 並令 **$M$ 為包含於 $E$ 中的最大不變集（largest invariant set in $E$）**。則所有從 $\Omega$ 出發的解，當 $t \to \infty$ 時都會趨近於 $M$。

> **推論（`Khalil` Corollary 4.1 / Barbashin–Krasovskii 定理, p. 128）**：
> 設 $x = 0$ 為 $\dot{x} = f\left(x\right)$ 的平衡點，$V: D \to \mathbb{R}$ 在包含原點的定義域 $D$ 上為連續可微**正定（PD）**函數，且滿足 $\dot{V}\left(x\right) \le 0$ in $D$（註：投影片 `09/01175.jpg` 漏印了 $\dot{V}\left(x\right) \le 0\ \text{in } D$ 這句前提，此處依 `Khalil` p. 128 補齊）。令 $S = \left\{x \in D \mid \dot{V}\left(x\right) = 0\right\}$。若**除了平凡解 $x\left(t\right) \equiv 0$ 之外，沒有任何解可以恆停留在 $S$ 中**，則原點 $x = 0$ 為**漸近穩定（asymptotically stable）**。

### 2.2 應用於有摩擦單擺：從直線 $E$ 縮小至點 $M$

[▶ 11:30](https://youtu.be/ERJcIBWkEGo?t=690)（黑板 `09/00895.jpg`）

回到有摩擦單擺 $\dot{x}_1 = x_2,\ \dot{x}_2 = -\dfrac{g}{l}\sin x_1 - \dfrac{c}{m}x_2$ 與 $\dot{V} = -\dfrac{c}{m}x_2^2 \le 0$：

1. **找出集合 $E$（$\dot{V} = 0$ 之處）**：
   $$
   \dot{V} = -\frac{c}{m}x_2^2 = 0 \implies x_2 = 0,\quad x_1 \in \mathbb{R}
   $$
   集合 $E$ 是一整條水平軸（$x_2 = 0$）。單看 $E$ 還不能知道 $x_1$ 是多少。（**來源對照**：老師在 [▶ 13:28](https://youtu.be/ERJcIBWkEGo?t=808) 口頭稱「$x_2 = 0$ 這條線就是不變集」；精確而言這條線是集合 $E$，其上絕大多數點會因重力加速度而立刻離開，真正的不變集是下一步篩出來的 $M$。）
2. **將「恆停留在 $E$」代回系統動態方程式（不求解 ODE！）**（[▶ 14:30](https://youtu.be/ERJcIBWkEGo?t=870)）：
   若一條軌跡永遠停留在 $E$ 裡，意即 $x_2\left(t\right) \equiv 0$（對所有時間恆為 $0$），對時間微分必得 $\dot{x}_2\left(t\right) \equiv 0$！將 $x_2 \equiv 0$ 與 $\dot{x}_2 \equiv 0$ 代回第二條動態方程式：
   $$
   0 = \dot{x}_2 = -\frac{g}{l}\sin x_1 - \frac{c}{m}\left(0\right) \implies \sin x_1 = 0 \implies x_1 = n\pi,\quad n \in \mathbb{Z}
   $$
3. **鎖定最大不變集 $M$ 與結論**：
   - 在原點附近取定義域 $D = \left\{\left(x_1, x_2\right) \mid \left|x_1\right| < \pi\right\}$（與緊正不變集 $\Omega = \left\{V \le c_0\right\} \subset D$），則 $D$ 內滿足 $\sin x_1 = 0$ 的點**唯有原點 $x_1 = 0$**（即 $M = \left\{\left(0, 0\right)\right\}$）！
   - 物理直覺：單擺擺到最高點時雖然瞬間速度 $x_2 = 0$（穿過 $E$），但只要 $x_1 \ne 0$，重力項 $-\frac{g}{l}\sin x_1 \ne 0$ 就會立刻產生加速度 $\dot{x}_2 \ne 0$ 把單擺拉回來，所以它**不可能停留在 $x_2 = 0$ 這條線上**——唯一能永遠停在 $E$ 裡的只有 $\left(0, 0\right)$！
   - 由 LaSalle 定理／Corollary 4.1 證得原點為**漸近穩定**。全程同樣沒有求解非線性 ODE！

### 2.3 補充：Lyapunov 理論與暫態響應、線性系統 LMI 推導

1. **Lyapunov 理論的侷限：看不出暫態響應（transient response）**（[▶ 16:25](https://youtu.be/ERJcIBWkEGo?t=985)）：
   - 【口頭】大學線性控制課（$\ddot{x} + 2\zeta\omega_n\dot{x} + \omega_n^2 x = 0$）能算出上升時間（rise time）、超調量等暫態響應指標，那是因為線性 ODE **解得出來**；在非線性 Lyapunov 分析中，我們通常只知道最終會收斂（$t \to \infty$），無法直接得知中間過程（$0 < t < \infty$）的精確軌跡。
2. **線性系統用 LMI 系統化找 Lyapunov 函數**（[▶ 20:45](https://youtu.be/ERJcIBWkEGo?t=1245)，黑板 `09/01365.jpg`）：
   對線性系統 $\dot{x} = Ax$，取二次型候選函數 $V\left(x\right) = x^T P x$（要求對稱矩陣 $P > 0$ 正定，使 $V$ 為 PD）：
   $$
   \dot{V} = \dot{x}^T P x + x^T P \dot{x} = \left(Ax\right)^T P x + x^T P \left(Ax\right) = x^T \left(A^T P + PA\right) x
   $$
   欲使 $\dot{V}$ 為負定（ND），只需透過 MATLAB 解**線性矩陣不等式（LMI）**尋找未知矩陣 $P$：
   $$
   P > 0, \qquad A^T P + PA < 0
   $$
   > **來源對照**：老師在黑板（`09/01365.jpg`）剛開場舉 LMI 形式時先寫了一條 $A^T P + PA + I > 0$，隨即推導出 $\dot{V} = x^T\left(A^T P + PA\right)x$ 並於 [▶ 23:20](https://youtu.be/ERJcIBWkEGo?t=1400) 明確修正為要求 $A^T P + PA < 0$（負定）且 $P > 0$。
3. **學生提問複習：充分條件**（[▶ 24:28](https://youtu.be/ERJcIBWkEGo?t=1468)）：再次強調若某個 $V$ 算出的 $\dot{V}$ 不是 ND，**絕不能推論系統不穩定**，因為 Lyapunov 定理只是充分條件，換一個 $V$ 可能就成立。

---

## 3. 徑向無界函數（Radially Unbounded Functions，自治系統）

[▶ 26:10](https://youtu.be/ERJcIBWkEGo?t=1570)

對應投影片 `09/01595.jpg` 與黑板 `09/01810.jpg`（用於將局部漸近穩定推廣至全域漸近穩定，`Khalil` §4.1 pp. 123–124，定義與 EX 3 見 p. 123，Theorem 4.2 見 p. 124）：

> **定義（自治系統徑向無界）**：
> 設 $V: \mathbb{R}^n \to \mathbb{R}$ 為連續可微函數。若當歐氏範數 $\left\|x\right\| = \sqrt{x_1^2 + \cdots + x_n^2} \to \infty$ 時，必然有 $V\left(x\right) \to \infty$，則稱 $V\left(x\right)$ 為**徑向無界（radially unbounded, R.U.）**。

### 四道自治例題檢驗（投影片 `09/01595.jpg`）

| 題號 | 函數 $V\left(x_1, x_2\right)$ | 是否 R.U.？ | 反例／判定理由 |
|---|---|---|---|
| **EX 1** | $\dfrac{1}{2}\left(x_1^2 + x_2^2\right)$ | **是（✓）** | 即 $\dfrac{1}{2}\lVert x \rVert^2$，$\lVert x \rVert \to \infty \implies V \to \infty$ |
| **EX 2** | $\dfrac{1}{2}x_1^2 + \cos\left(x_2\right)$ | **否（×）** | 取 $\left(x_1, x_2\right) = \left(0, \infty\right)$：$\lVert x \rVert \to \infty$，但 $\lvert\cos x_2\rvert \le 1$ 有界（註：老師黑板寫 $\to 1$ 實指被 $1$ 壓住不趨近 $\infty$） |
| **EX 3** | $\dfrac{x_1^2}{1 + x_1^2} + x_2^2$ | **否（×）** | 取 $\left(x_1, x_2\right) = \left(\infty, 0\right)$：$\lVert x \rVert \to \infty$，但 $0 \le \dfrac{x_1^2}{1 + x_1^2} < 1$，故 $V \to 1 < \infty$ |
| **EX 4** | $\left(x_1 + x_2\right)^2$ 或 $\left(x_1 - x_2\right)^2$ | **否（×）** | 對 $\left(x_1 - x_2\right)^2$ 取 $x_1 = x_2 \to \infty$：$\lVert x \rVert \to \infty$，但 $V = 0$（對 $\left(x_1 + x_2\right)^2$ 取 $x_1 = -x_2 \to \infty$ 亦為 $0$） |

> 關鍵技巧：要證明某函數**不是**徑向無界，只需找到**任一條**走向無窮遠的方向（讓 $\left\|x\right\| \to \infty$）使得 $V\left(x\right)$ 保持有界即可！

---

## 4. 非自治系統穩定性導入與時變函數四大性質

[▶ 30:15](https://youtu.be/ERJcIBWkEGo?t=1815)

### 4.1 一致穩定與一致收斂的意義

考慮非自治系統 $\dot{x} = f\left(t, x\right)$（$f: \left[0, \infty\right) \times D \to \mathbb{R}^n$ 對 $t$ 分段連續、對 $x$ 局部 Lipschitz，$x_e = 0$ 為平衡點）。對應投影片 `09/01900.jpg`：

- **Uniform（一致）**的意義：**與初始時間 $t_0$ 無關**（獨立於時間）。
- **Global（全域）**的意義：**與初始狀態 $x\left(t_0\right)$ 位置無關**。
- **一致穩定（Uniformly Stable）**：對任意 $\varepsilon > 0$，存在**不依賴 $t_0$ 的** $\delta\left(\varepsilon\right) > 0$，使得 $\left\|x\left(t_0\right)\right\| < \delta\left(\varepsilon\right) \implies \left\|x\left(t\right)\right\| < \varepsilon,\ \forall t \ge t_0$（投影片寫 $\forall t > 0$，依 `Khalil` Def. 4.4 p. 149 應為 $\forall t \ge t_0 \ge 0$）。
- **一致漸近穩定（UAS）**＝一致穩定＋一致收斂（uniformly convergent）；若對任意初始狀態皆成立則為 **GUAS**。
  - **【課本補充】一致收斂的完整條件**：投影片 `09/01900.jpg` 僅寫「$\exists\,\delta_1 > 0$ 使 $\left\|x\left(t_0\right)\right\| < \delta_1 \implies \left\|x\left(t\right)\right\| \to 0$ as $t \to \infty$」，這其實只表示收斂半徑不依賴 $t_0$，還**不足以稱為一致（uniformly）**；依 `Khalil` §4.5 Definition 4.4（p. 150 eq. 4.17），一致收斂還要求收斂速率對 $t_0$ 一致——即對任意 $\eta > 0$，存在**與 $t_0$ 無關**的時間 $T\left(\eta\right) > 0$ 使得 $\left\|x\left(t\right)\right\| < \eta,\ \forall t \ge t_0 + T\left(\eta\right)$。`Khalil` Example 4.18（p. 149）的 $\dot{x} = -\dfrac{x}{1 + t}$ 正是會收斂至 $0$ 但收斂時間依賴 $t_0$（故非一致收斂）的經典反例。

### 4.2 時變函數 $W\left(x, t\right)$ 的 PSD、PD、Decrescent 與 R.U.

[▶ 33:05](https://youtu.be/ERJcIBWkEGo?t=1985)（詳見[第 10 集](10-nonautonomous-stability-class-k-kl-functions.md) §1–§2 的完整複習與五題對照表；本集先首次定義並講解 EX 1–EX 4）：

- **時變 PSD**：$W\left(0, t\right) = 0$ 且 $W\left(x, t\right) \ge 0$。
- **時變 PD**：存在自治 PD 下界 $V_1\left(x\right) \le W\left(x, t\right)$。
- **Decrescent**：存在自治 PD 上界 $\left|W\left(x, t\right)\right| \le V_2\left(x\right)$（[▶ 43:25](https://youtu.be/ERJcIBWkEGo?t=2605)：時變函數 $W\left(x, t\right)$ 雖隨時間上下振盪，但同時被不含時間的 $V_1\left(x\right)$ 與 $V_2\left(x\right)$ 夾在中間！）。
- **時變 R.U.**：$W\left(x, t\right) \to \infty$ as $\left\|x\right\| \to \infty$ uniformly on $t$。
  - **本集額外變形題（黑板 `09/02575.jpg`）[▶ 42:05](https://youtu.be/ERJcIBWkEGo?t=2525)**：將 EX 4 $\dfrac{\left(x_1^2 + x_2^2\right)\left(t^2 + 1\right)}{t^2 + 12}$（是 R.U.）分子的 $t^2$ 降次改為 $t$，變成
    $$
    W\left(x, t\right) = \frac{\left(x_1^2 + x_2^2\right)\left(t + 1\right)}{t^2 + 12}
    $$
    檢驗時間因子 $\dfrac{t + 1}{t^2 + 12}$：在 $t = 0$ 為 $\dfrac{1}{12}$，但當 $t \to \infty$ 時分母次數高於分子故**趨近 $0$**！因此該變形題**不再是徑向無界**。

### 4.3 非自治穩定定理（Theorem 4.8）與研究論文實例

[▶ 44:30](https://youtu.be/ERJcIBWkEGo?t=2670) 對應投影片 `09/02685.jpg`（註：投影片標題誤留用前頁的 `COROLLARY 4.1`，實際內容為課本 `Khalil` §4.5 **Theorem 4.8**, p. 151，第 11 集投影片 `11/00390.jpg` 已更正標題）：

> **Theorem 4.8（非自治一致穩定定理，`Khalil` p. 151）**：
> 設 $x = 0$ 為 $\dot{x} = f\left(t, x\right)$ 的平衡點，$D \subset \mathbb{R}^n$ 包含原點。若存在連續可微函數 $V: \left[0, \infty\right) \times D \to \mathbb{R}$ 與兩個自治連續正定函數 $W_1\left(x\right), W_2\left(x\right)$，使得對所有 $t \ge 0,\ x \in D$ 皆滿足：
> $$
> W_1\left(x\right) \le V\left(t, x\right) \le W_2\left(x\right)
> \quad\text{（即 } V \text{ 為 PD 且 Decrescent）}
> $$
> $$
> \dot{V}\left(t, x\right) = \frac{\partial V}{\partial t} + \frac{\partial V}{\partial x} f\left(t, x\right) \le 0
> \quad\text{（即 } \dot{V} \text{ 為 NSD）}
> $$
> 則平衡點 $x = 0$ 為**一致穩定（uniformly stable）**。

【口頭】**研究論文實例（[▶ 47:45](https://youtu.be/ERJcIBWkEGo?t=2865)，畫面 `09/02875.jpg`）**：老師展示自己關於神經肌肉電刺激（NMES / FES）控制的論文，說明實務研究中的 Lyapunov 函數常含追蹤誤差 $e_1, e_2$、濾波誤差 $r$ 與參數估計誤差（顯式或透過時變參考軌跡依賴時間 $t$），分析第一步正是找出不含時間的上下界 $\beta_1\left\|z\right\|^2 \le V \le \beta_2\left\|z\right\|^2$（即 PD ＋ Decrescent）來套用 Theorem 4.8／4.9。

---

## 5. 一頁速查表

| 概念／定理 | 條件／公式 | 關鍵一步 |
|---|---|---|
| **不變集 $M$** | $x\left(0\right) \in M \implies x\left(t\right) \in M,\ \forall t$ | 平衡點、極限環、$\dot{V} \le 0$ 的緊水平集 $\Omega = \left\{V \le \bar{V}\right\}$ 皆為（正）不變集 |
| **LaSalle 定理**（`Khalil` Thm. 4.4 / Cor. 4.1, p. 128） | $\dot{V} \le 0$ in 緊正不變集 $\Omega$；$E = \left\{\dot{V} = 0\right\}$；$M$ 為 $E$ 中最大不變集 | 解必趨近 $M$；若將 $x\left(t\right) \in E$ 代回系統動態只剩 $x \equiv 0$（如單擺 $x_2 \equiv 0 \Rightarrow \dot{x}_2 \equiv 0 \Rightarrow \sin x_1 = 0$），即證**漸近穩定** |
| **線性系統 LMI** | $V = x^T P x$；$P > 0,\ A^T P + PA < 0$ | 展開 $\dot{V} = x^T\left(A^T P + PA\right)x$，用數值軟體解出正定矩陣 $P$ |
| **徑向無界（R.U.）** | $\lVert x \rVert \to \infty \implies V\left(x\right) \to \infty$（非自治須對 $t$ 一致） | 找反例：只需沿單一無窮遠方向讓 $V$ 保持有界（如 $\frac{x_1^2}{1+x_1^2}+x_2^2$ 取 $x_1\to\infty, x_2=0$） |
| **Theorem 4.8**（`Khalil` p. 151） | $W_1\left(x\right) \le V\left(t, x\right) \le W_2\left(x\right)$ 且 $\frac{\partial V}{\partial t} + \frac{\partial V}{\partial x}f \le 0$ | 上下界不含 $t$（PD ＋ Decrescent）＋ 導數 NSD $\implies$ **一致穩定（US）** |

---

## 6. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 時變函數四大性質與 Theorem 4.8 | [第 10 集](10-nonautonomous-stability-class-k-kl-functions.md)（第六週 1/2）：五道時變例題、五條件總表與 Class $\mathcal{K}/\mathcal{KL}$ 比較函數 |
| LaSalle 不變集定理僅適用自治系統 | [第 11 集](11-uub-and-barbalat-lemma.md)（第六週 2/2）：非自治系統中對應 $\dot{V}$ 僅為 NSD 的替代利器——**Barbalat 引理** |
| 徑向無界（R.U.）與全域穩定 | 第 12–24 集：控制器設計中保證全域漸近穩定（GAS / GUAS）或全域一致最終有界（GUUB）的標準步驟 |

---

## 附：本集一句話總結

> **當自治系統只得到 $\dot{V} \le 0$（NSD）時，LaSalle 不變集定理透過把 $\dot{V} \equiv 0$ 代回原動態方程式鎖定最大不變集 $M$，免求解即補完漸近穩定證明；而進入非自治系統後，則須結合徑向無界與不含時間的上下界 $W_1\left(x\right) \le V\left(t, x\right) \le W_2\left(x\right)$（Theorem 4.8）才能建立一致穩定性。**

---

*筆記依據程登湖教授「非線性控制系統」Lec09 第五週錄影逐字稿（whisper large-v3-turbo，49:00）、影片投影片／黑板畫面與課本 `Khalil` 3rd ed. §4.1–4.2、§4.5 整理。*
