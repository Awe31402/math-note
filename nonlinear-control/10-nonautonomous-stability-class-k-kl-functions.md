---
course: 非線性控制系統（陽明交大機械系，程登湖，106 學年度）
episode: 10
lecture: Lec10（第六週 1/2）
date: Week 6
video: https://youtu.be/8vaA8jp8-U0
notes: 課本 `Khalil` 3rd ed. §4.4（pp. 144–146, Def. 4.2–4.3, Ex. 4.16, Lemma 4.3）、§4.5（pp. 149–154, Lemma 4.5, Thm. 4.8–4.9）
---

# 第 10 集 · 第六週 (1/2)：非自治系統函數定性、穩定性總表與 Class $\mathcal{K} / \mathcal{KL}$ 比較函數 [▶ 影片](https://youtu.be/8vaA8jp8-U0)

← 上一集：[09](09-invariant-set-lasalle-and-radially-unbounded.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[11](11-uub-and-barbalat-lemma.md) →

> **課程**：非線性控制系統（Nonlinear Control Systems），國立陽明交通大學（原交通大學 106 學年度）機械工程學系 — 第 10 集
> **講者**：程登湖教授
> **來源**：YouTube 錄影逐字稿（27:37，whisper large-v3-turbo，英語為主）＋ 影片投影片／黑板畫面核對 ＋ 課本 `Khalil` 3rd ed. §4.4–4.5（pp. 144–154）
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課本補充】` 指定課本 Khalil 3rd ed. 有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「decrescent」全部聽成「decreasing」、「radially unbounded」聽成「radiated unbounded／ready-and-bounded／ready-reliate unbounded／already abandoned」、「NSD」於 14:20 聽成「an SD」、「non-autonomous」聽成「non-autonomic／anonymous／non-autama」、「asymptotically stable」聽成「entirely stable／syntactically stable」、「$\tanh$」聽成「10h」、「$\mathrm{sech}^2$」聽成「sec h squared」、「Lemma」聽成「name marks／name」、「Lyapunov function」聽成「variable function／level function／error function／behavior-relatable functions」。以下正文均已依投影片、黑板畫面與控制術語還原。

> 這一集正式建立**非自治系統（non-autonomous systems）**的 Lyapunov 穩定性分析架構：先複習時變純量函數 $W\left(x, t\right)$ 的四大性質——**半正定（PSD）、正定（PD）、Decrescent（具不含 $t$ 之自治正定上界）與徑向無界（Radially Unbounded）**——並透過 **5 道典型例題**演練「狀態項與時間項拆開檢驗」的實戰步驟；接著整理非自治系統穩定性的**五條件總表**（區分 Stable、US、GUS、GUAS，並附註辨析投影片所列 1,4,5 $\to$ GAS 之反例）；最後引入課本 `Khalil` §4.4 的 **Class $\mathcal{K}$、Class $\mathcal{K}_\infty$ 與 Class $\mathcal{KL}$ 比較函數**以及 **Lemma 4.3、Lemma 4.5**，用統一的比較函數不等式刻畫一致漸近穩定。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 複習：非自治系統純量函數的四大性質](#1-複習非自治系統純量函數的四大性質)
- [2. 五道例題演練：兩步拆解法檢驗 PSD / PD / R.U. / Decrescent](#2-五道例題演練兩步拆解法檢驗-psd--pd--ru--decrescent)
  - [2.1 例 1 至例 5 完整判定表與逐題推導](#21-例-1-至例-5-完整判定表與逐題推導)
  - [2.2 概念辨析：PD 與 PSD 的蘊涵關係](#22-概念辨析pd-與-psd-的蘊涵關係)
- [3. 非自治系統穩定性五條件總表](#3-非自治系統穩定性五條件總表)
- [4. 比較函數：Class $\mathcal{K}$、Class $\mathcal{K}_\infty$ 與 Class $\mathcal{KL}$](#4-比較函數class-mathcalkclass-mathcalk_infty-與-class-mathcalkl)
  - [4.1 Class $\mathcal{K}$ 與 Class $\mathcal{K}_\infty$ 函數](#41-class-mathcalk-與-class-mathcalk_infty-函數)
  - [4.2 Class $\mathcal{KL}$ 函數與偏導數檢驗範例](#42-class-mathcalkl-函數與偏導數檢驗範例)
- [5. 課本重要引理：Lemma 4.3 與 Lemma 4.5](#5-課本重要引理lemma-43-與-lemma-45)
- [6. 一頁速查表](#6-一頁速查表)
- [7. 與後續集數的連結](#7-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本 |
|---|---|---|
| 複習非自治函數：PSD、PD、Decrescent、Radially Unbounded | [▶ 00:00](https://youtu.be/8vaA8jp8-U0?t=0) | `Khalil` §4.5（p. 154） |
| 5 道綜合練習：兩步拆解法檢驗四項性質 | [▶ 03:50](https://youtu.be/8vaA8jp8-U0?t=230) | 課堂投影片 Exercise 1–3 |
| 非自治系統穩定性五條件總表（Stable / US / GUS / GAS / GUAS） | [▶ 13:35](https://youtu.be/8vaA8jp8-U0?t=815) | `Khalil` §4.5 Theorem 4.8–4.9（pp. 151–154） |
| Class $\mathcal{K}$、Class $\mathcal{K}_\infty$ 函數定義與範例 | [▶ 19:20](https://youtu.be/8vaA8jp8-U0?t=1160) | `Khalil` §4.4 Definition 4.2, Ex. 4.16（pp. 144–145） |
| Class $\mathcal{KL}$ 函數定義與範例 | [▶ 23:15](https://youtu.be/8vaA8jp8-U0?t=1395) | `Khalil` §4.4 Definition 4.3, Ex. 4.16（pp. 144–145） |
| Lemma 4.3（徑向無界）與 Lemma 4.5（一致漸近穩定） | [▶ 25:25](https://youtu.be/8vaA8jp8-U0?t=1525) | `Khalil` Lemma 4.3（p. 145）、Lemma 4.5（p. 150） |

---

## 1. 複習：非自治系統純量函數的四大性質

[▶ 00:00](https://youtu.be/8vaA8jp8-U0?t=0)

對非自治系統，候選 Lyapunov 函數不僅依賴狀態 $x$，也顯式依賴時間 $t$，記為連續可微純量函數 $W: D \times \mathbb{R}^+ \to \mathbb{R}$。（註：投影片 `10/00040.jpg`、`10/00070.jpg`、`10/00095.jpg` 的對應域誤印為 $\to \mathbb{R}^n$，實際應為純量值 $\to \mathbb{R}$，如 `10/00145.jpg` 所寫。）

1. **半正定（Positive Semi-Definite, PSD）**（投影片 `10/00040.jpg`）：
   - $W\left(0, t\right) = 0,\ \forall t \in \mathbb{R}^+$；
   - $W\left(x, t\right) \ge 0,\ \forall x \in D - \left\{0\right\},\ \forall t \in \mathbb{R}^+$（以常數 $0$ 為下界）。

2. **正定（Positive Definite, PD）**（投影片 `10/00070.jpg`）：
   - $W\left(0, t\right) = 0,\ \forall t \in \mathbb{R}^+$；
   - 存在一個**自治正定函數** $V: D \to \mathbb{R}$，使得：
     $$
     V\left(x\right) \le W\left(x, t\right), \qquad \forall x \in D - \left\{0\right\},\ \forall t \in \mathbb{R}^+
     $$
   - 關鍵意義：下界不能是隨時間衰退到 $0$ 的量，必須被一個**與時間無關**的自治 PD 函數 $V\left(x\right)$ 撐住。

3. **Decrescent（具不含時間之上界，常譯遞減有界）**（投影片 `10/00095.jpg`、`10/00115.jpg`）：
   - 存在一個**自治正定函數** $V: D \to \mathbb{R}$，使得：
     $$
     \left|W\left(x, t\right)\right| \le V\left(x\right), \qquad \forall x \in D,\ \forall t \in \mathbb{R}^+
     $$
   - 關鍵意義：無論時間 $t$ 如何變大，$\left|W\left(x, t\right)\right|$ 都被一個**與時間無關**的自治 PD 函數從上方壓住（不會隨 $t \to \infty$ 爆掉）。注意 decrescent **不代表**函數會隨時間單調遞減（例如後文例 5 的 $1 + \sin^2 t$ 會上下振盪，但仍有不含 $t$ 的上界），只是代表有不含 $t$ 的自治上界。
   - **投影片快速對照**：
     - $W\left(x, t\right) = \left(x_1^2 + x_2^2\right)e^{-\alpha t}\ \left(\alpha > 0\right)$：**是** Decrescent（因為 $e^{-\alpha t} \le 1$，可取上界 $V\left(x\right) = x_1^2 + x_2^2$）。
     - $W\left(x, t\right) = \dfrac{x_1^2 + x_2^2}{x_1^2 + 2}\left(t^2 + 1\right)$：**不是** Decrescent（因為 $t^2 + 1 \to \infty$，找不到不含 $t$ 的自治上界 $V\left(x\right)$）。

4. **徑向無界（Radially Unbounded, R.U.）**（投影片 `10/00145.jpg`、`10/00225.jpg`）：
   $$
   W\left(x, t\right) \to \infty \quad \text{as } \left\|x\right\| \to \infty \quad \text{uniformly on } t
   $$
   （註：投影片誤拼 `if` 為 `id`。）
   - 關鍵意義：當 $\left\|x\right\| \to \infty$ 時，$W\left(x, t\right)$ 必須對所有時間 $t$ **一致地**趨近無窮大——不可因某個時間因子（如 $e^{-t} \to 0$）把整體壓回有限值或 $0$。

---

## 2. 五道例題演練：兩步拆解法檢驗 PSD / PD / R.U. / Decrescent

[▶ 03:50](https://youtu.be/8vaA8jp8-U0?t=230)

老師示範一套極實用的**兩步拆解法**：面對乘積型函數 $W\left(x, t\right) = g\left(x\right) \cdot h\left(t\right)$，先檢查**狀態項 $g\left(x\right)$** 的自治性質（PD、R.U.），再檢查**時間項 $h\left(t\right)$** 在 $t \in \left[0, \infty\right)$ 上的**上下界**（是否會趨近 $0$ 或衝向 $\infty$）。

### 2.1 例 1 至例 5 完整判定表與逐題推導

對應投影片 `10/00225.jpg`、`10/00645.jpg`、`10/00760.jpg`、`10/00795.jpg`、`10/00808.jpg`：

| 題號 | 函數 $W\left(x, t\right)$ | 時間項上下界（$t \ge 0$） | PSD | PD | R.U. | Decrescent |
|---|---|---|---|---|---|---|
| **EX 1** | $\left(x_1^2 + x_2^2\right)e^{-t}$ | $0 < e^{-t} \le 1$（$t \to \infty$ 時 $\to 0$） | **○** | **×** | **×** | **○** |
| **EX 2** | $\dfrac{x_1^2 + x_2^2}{x_1^2 + 2}\left(t^2 + 1\right)$ | $1 \le t^2 + 1 < \infty$（無上界） | **○** | **○** | **×** | **×** |
| **EX 3** | $\left(x_1^2 + x_2^2\right)\left(t^2 + 1\right)$ | $1 \le t^2 + 1 < \infty$（無上界） | **○** | **○** | **○** | **×** |
| **EX 4** | $\dfrac{\left(x_1^2 + x_2^2\right)\left(t^2 + 1\right)}{t^2 + 12}$ | $\dfrac{1}{12} \le \dfrac{t^2 + 1}{t^2 + 12} < 1$ | **○** | **○** | **○** | **○** |
| **EX 5** | $\left(1 + \sin^2 t\right)\left(x_1^2 + x_2^2\right)$ | $1 \le 1 + \sin^2 t \le 2$ | **○** | **○** | **○** | **○** |

逐題判定關鍵步驟：

1. **EX 1：$W\left(x, t\right) = \left(x_1^2 + x_2^2\right)e^{-t}$**（[▶ 03:50](https://youtu.be/8vaA8jp8-U0?t=230)）
   - **PSD（○）**：恆 $\ge 0$，且 $W\left(0, t\right) = 0$。
   - **PD（×）**：當 $t \to \infty$ 時 $e^{-t} \to 0$，無論 $x_1, x_2$ 多大，函數值都會壓向 $0$，找不到非零的自治正定下界 $V\left(x\right) \le W\left(x, t\right)$。
   - **R.U.（×）**：同上，$e^{-t} \to 0$ 會阻止 $W$ 對時間一致地趨近 $\infty$。
   - **Decrescent（○）**：因 $e^{-t} \le 1$，故 $\left|W\left(x, t\right)\right| \le x_1^2 + x_2^2$（自治 PD 上界）。

2. **EX 2：$W\left(x, t\right) = \dfrac{x_1^2 + x_2^2}{x_1^2 + 2}\left(t^2 + 1\right)$**（[▶ 06:55](https://youtu.be/8vaA8jp8-U0?t=415)）
   - **PD（○）與 PSD（○）**：因為 $t^2 + 1 \ge 1$，故 $W\left(x, t\right) \ge \dfrac{x_1^2 + x_2^2}{x_1^2 + 2}$，後者僅在原點為 $0$、其餘皆 $> 0$（為自治 PD 函數）；既是 PD 就必是 PSD。
   - **R.U.（×）**：檢查狀態項反例——令 $x_1 \to \infty$、$x_2 = 0$，則 $\left\|x\right\| \to \infty$，但狀態項 $\dfrac{x_1^2}{x_1^2 + 2} \to 1$（有界，不趨近 $\infty$），故非 R.U.。
   - **Decrescent（×）**：因 $t^2 + 1 \to \infty$，無自治上界（1 節已驗證）。

3. **EX 3：$W\left(x, t\right) = \left(x_1^2 + x_2^2\right)\left(t^2 + 1\right)$**（[▶ 10:30](https://youtu.be/8vaA8jp8-U0?t=630)）
   - **PSD（○）、PD（○）、R.U.（○）**：狀態項 $x_1^2 + x_2^2$ 既為 PD 又為 R.U.，且時間項滿足 $1 \le t^2 + 1 < \infty$（下界為 $1 > 0$，不會歸零），因此下界被 $x_1^2 + x_2^2$ 撐住，PD 與 R.U. 皆成立。
   - **Decrescent（×）**：$t^2 + 1$ 隨 $t \to \infty$ 無上界，找不到不含 $t$ 的 PD 函數 $V\left(x\right)$ 能壓住 $\left(x_1^2 + x_2^2\right)\left(t^2 + 1\right)$。

4. **EX 4：$W\left(x, t\right) = \dfrac{\left(x_1^2 + x_2^2\right)\left(t^2 + 1\right)}{t^2 + 12}$**（[▶ 12:45](https://youtu.be/8vaA8jp8-U0?t=765)）
   - 時間項 $\dfrac{t^2 + 1}{t^2 + 12}$ 在 $t \ge 0$ 時被**兩個正常數**夾住：
     $$
     \frac{1}{12} \le \frac{t^2 + 1}{t^2 + 12} < 1
     $$
   - 因此同時有自治 PD／R.U. 下界 $\dfrac{1}{12}\left(x_1^2 + x_2^2\right)$ 與自治 PD 上界 $x_1^2 + x_2^2$，**四項性質全部滿足**！

5. **EX 5：$W\left(x, t\right) = \left(1 + \sin^2 t\right)\left(x_1^2 + x_2^2\right)$**（[▶ 13:15](https://youtu.be/8vaA8jp8-U0?t=795)）
   - 時間項滿足 $1 \le 1 + \sin^2 t \le 2$（上下界皆為正常數），故同樣**四項性質全部滿足**！

### 2.2 概念辨析：PD 與 PSD 的蘊涵關係

[▶ 09:10](https://youtu.be/8vaA8jp8-U0?t=550)（黑板 `10/00580.jpg`）

- **若 $W$ 為 PD，則 $W$ 必然也是 PSD**（但反之不成立）。
- 直覺：PSD 的條件較寬鬆（允許非零點處 $W = 0$，要求 $W \ge 0$）；只要滿足嚴格 $W > 0$（PD），自然滿足 $W \ge 0$（PSD），就像 $1 > 0 \implies 1 \ge 0$。

---

## 3. 非自治系統穩定性五條件總表

[▶ 13:35](https://youtu.be/8vaA8jp8-U0?t=815)

考慮非自治系統 $\dot{x} = f\left(t, x\right)$（平衡點在原點 $x = 0$），選取時變候選 Lyapunov 函數 $V\left(t, x\right)$，其沿軌跡的時間導數比自治系統**多出對時間的偏微分項 $\dfrac{\partial V}{\partial t}$**：

$$
\dot{V}\left(t, x\right) = \frac{\partial V}{\partial t} + \frac{\partial V}{\partial x} f\left(t, x\right)
$$

投影片（`10/01080.jpg`）列出五個核心檢驗條件（其中 $W_3\left(x\right)$ 為自治正定函數）：

1. $V\left(t, x\right)$ 為 **PD**（正定）
2. $V\left(t, x\right)$ 為 **Decrescent**（遞減有界）
3. $\dot{V}\left(t, x\right)$ 為 **NSD**（半負定，即 $\dot{V} \le 0$）
4. $V\left(t, x\right)$ 為 **R.U.**（徑向無界）
5. $\dfrac{\partial V}{\partial t} + \dfrac{\partial V}{\partial x} f\left(t, x\right) \le -W_3\left(x\right)$（即 $\dot{V}\left(t, x\right)$ 為 **ND**，被自治正定函數的負值壓住）

> **來源對照**：老師在黑板（`10/01340.jpg` 左側）與口頭 [▶ 17:15](https://youtu.be/8vaA8jp8-U0?t=1035) 一時口誤／筆誤把條件 3 寫成「$\dot{V} \in \text{PSD}$」，但投影片總表 `10/01080.jpg` 與前段 [▶ 14:20](https://youtu.be/8vaA8jp8-U0?t=860) 皆明確為 **$\dot{V}\left(t, x\right)$ is N.S.D.**（半負定）。此外，老師口頭沿用自治系統的「不變集（invariant set）」說法解釋穩定性；嚴格而言非自治系統一般沒有固定不變集，`Khalil` §4.5（p. 151）是使用隨時間變動的集合 $\Omega_{t, c}$ 來論證。

### 五種穩定性結論組合（投影片 `10/01080.jpg`）

| 滿足條件組合 | 投影片結論 | 關鍵條件角色（口頭重點 [▶ 18:30](https://youtu.be/8vaA8jp8-U0?t=1110)） |
|---|---|---|
| **1, 3** | **Stable**（穩定） | 最基本：PD + NSD |
| **1, 2, 3** | **US**（Uniformly Stable，一致穩定） | 多了條件 **2（Decrescent）** $\implies$ **Uniformly**（收斂／穩定界不依賴初始時間 $t_0$） |
| **1, 2, 3, 4** | **GUS**（Globally Uniformly Stable，全域一致穩定） | 多了條件 **4（R.U.）** $\implies$ **Globally**（不依賴初始狀態位置） |
| **1, 2, 4, 5** | **GUAS**（Globally Uniformly Asymptotically Stable，全域一致漸近穩定） | 條件 **3 升級為 5（ND）** $\implies$ **Asymptotically Stable**，搭配 2 與 4 達最強結論 |
| **1, 4, 5** | **GAS**（投影片所列，見下方反例更正） | 少了條件 2（Decrescent）；**實際上此結論不成立，僅保證穩定** |

> 以下**不是逐字稿內容**，是依非自治穩定性理論與反例推論的更正：**投影片第 5 條「1, 4, 5 $\implies$ GAS」在數學上不成立**——缺少條件 2（Decrescent）時，即使 $V$ 為 PD 且 R.U.、且 $\dot{V} \le -W_3\left(x\right)$（負定），仍**不保證漸近穩定**（只能保證穩定）。
> - **Massera 型反例**：考慮一維非自治系統 $\dot{x} = \dfrac{\dot{g}\left(t\right)}{g\left(t\right)}x$，其解為 $x\left(t\right) = x\left(t_0\right)\dfrac{g\left(t\right)}{g\left(t_0\right)}$。構造光滑函數 $0 < g\left(t\right) \le 1$，大致如 $e^{-t/2}$ 衰退，但在每個整數時刻 $t = n$ 處有一個高度為 $1$、寬度隨 $n$ 越來越窄的光滑尖峰，使 $\int_0^\infty g\left(\tau\right)^2\,d\tau < 2$。
> - 令 $V\left(t, x\right) = \dfrac{x^2}{g\left(t\right)^2}\left(3 - \int_0^t g\left(\tau\right)^2\,d\tau\right)$。因 $g \le 1$ 且括號內恆大於 $1$，故 $V\left(t, x\right) \ge x^2$（滿足條件 **1：PD** 與 **4：R.U.**，但不滿足 Decrescent）。
> - 沿任意軌跡 $\dfrac{x\left(t\right)}{g\left(t\right)}$ 為常數，故對時間微分得 $\dot{V} = \dfrac{x^2}{g^2}\left(-g^2\right) = -x^2$（滿足條件 **5：ND**）。然而對非零初值，每當 $t = n$ 時 $g\left(n\right) = 1$，狀態 $x\left(n\right)$ 始終回到同一高度，**不會趨近 $0$**！

> 【課本補充】`Khalil` §4.5 Theorem 4.8（p. 151）、Theorem 4.9（p. 152）與 p. 154 總結段只給出 **US（1, 2, 3）**、**UAS（1, 2, 5 於區域 $D$）** 與 **GUAS（1, 2, 4, 5）**，課本**並未**列出「1, 4, 5 $\implies$ GAS」。此外，老師在 [▶ 18:55](https://youtu.be/8vaA8jp8-U0?t=1135) 提醒條件 3 與條件 5 擇一即可（條件 5 已自動蘊涵條件 3）。

---

## 4. 比較函數：Class $\mathcal{K}$、Class $\mathcal{K}_\infty$ 與 Class $\mathcal{KL}$

[▶ 19:20](https://youtu.be/8vaA8jp8-U0?t=1160)

為了用更透明、統一的不等式來刻畫徑向無界與非自治系統的一致漸近穩定，引入課本 `Khalil` §4.4（pp. 144–145）的比較函數（comparison functions）。

### 4.1 Class $\mathcal{K}$ 與 Class $\mathcal{K}_\infty$ 函數

投影片 `10/01185.jpg`、`10/01380.jpg`（對應 `Khalil` Definition 4.2, p. 144）：

> **定義（Class $\mathcal{K}$ 與 Class $\mathcal{K}_\infty$）**：
> 設連續純量函數 $\alpha: \left[0, a\right) \to \left[0, \infty\right)$。
> 1. 若 $\alpha$ **嚴格遞增（strictly increasing）**且 $\alpha\left(0\right) = 0$，則稱 $\alpha$ 屬於 **class $\mathcal{K}$ 函數**。
> 2. 若進一步滿足 $a = \infty$（定義域為整個 $\left[0, \infty\right)$）且當 $r \to \infty$ 時 $\alpha\left(r\right) \to \infty$，則稱 $\alpha$ 屬於 **class $\mathcal{K}_\infty$ 函數**。

- **嚴格遞增的意涵**（[▶ 20:40](https://youtu.be/8vaA8jp8-U0?t=1240)）：曲線途中**不能有任何一段水平平坦段**（必須一路持續上升；註：老師口頭說斜率為 $0$ 就不行，精確而言「一整段斜率為 $0$」不行，但在孤立單一點導數為 $0$ 仍可嚴格遞增，例如 $\alpha\left(r\right) = r^3$ 在 $r = 0$ 處導數為 $0$ 仍屬 class $\mathcal{K}_\infty$）。

#### 範例檢驗（投影片 `10/01390.jpg`、黑板 `10/01340.jpg`）[▶ 22:00](https://youtu.be/8vaA8jp8-U0?t=1320)

1. **$\alpha\left(r\right) = \tanh\left(r\right)$**：
   - $\alpha\left(0\right) = \tanh\left(0\right) = 0$；
   - 導數 $\alpha'\left(r\right) = \mathrm{sech}^2\left(r\right) > 0$，處處嚴格遞增 $\implies$ **屬於 class $\mathcal{K}$**。
   - 但當 $r \to \infty$ 時 $\tanh\left(r\right)$ 被水平漸近線壓住、不會趨近 $\infty$ $\implies$ **不屬於 class $\mathcal{K}_\infty$**。
   - **投影片勘誤**：投影片 `10/01390.jpg` 誤將 $\lim_{r \to \infty}\tanh\left(r\right)$ 印成 $\dfrac{\pi}{2}$（應係改寫 `Khalil` Ex. 4.16 p. 144 的 $\tan^{-1}\left(r\right) \to \dfrac{\pi}{2}$ 時未同步修改），實際上 $\lim_{r \to \infty}\tanh\left(r\right) = 1$（老師於黑板 [▶ 22:25](https://youtu.be/8vaA8jp8-U0?t=1345) 亦口頭確認上下界為 $\pm 1$）。

2. **$\alpha\left(r\right) = r^c$（$c > 0$ 為正實數）**：
   - $\alpha\left(0\right) = 0$，導數 $\alpha'\left(r\right) = c r^{c - 1} > 0$（對 $r > 0$）嚴格遞增，且 $\lim_{r \to \infty} r^c = \infty$ $\implies$ **同時屬於 class $\mathcal{K}$ 與 class $\mathcal{K}_\infty$**。（註：投影片 `10/01390.jpg` 最末行誤複製貼上為 `tanh(r) ∈ class K, class K_∞`，應為 $r^c$。）

### 4.2 Class $\mathcal{KL}$ 函數與偏導數檢驗範例

[▶ 23:15](https://youtu.be/8vaA8jp8-U0?t=1395) 投影片 `10/01410.jpg`（對應 `Khalil` Definition 4.3, p. 144）：

> **定義（Class $\mathcal{KL}$）**：
> 設雙變數連續純量函數 $\beta: \left[0, a\right) \times \left[0, \infty\right) \to \left[0, \infty\right)$，自變數為 $\left(r, s\right)$（在控制應用中，$r$ 通常對應初始狀態範數，$s$ 對應時間）。若同時滿足：
> 1. 對每個固定的 $s$，映射 $r \mapsto \beta\left(r, s\right)$ 屬於 **class $\mathcal{K}$**（對 $r$ 嚴格遞增且 $\beta\left(0, s\right) = 0$）；
> 2. 對每個固定的 $r$，映射 $s \mapsto \beta\left(r, s\right)$ 對 $s$ **遞減（decreasing）**，且當 $s \to \infty$ 時 $\beta\left(r, s\right) \to 0$；
>
> 則稱 $\beta$ 屬於 **class $\mathcal{KL}$ 函數**。

#### 兩道範例（投影片 `10/01500.jpg`，取自 `Khalil` Ex. 4.16 pp. 144–145）[▶ 24:50](https://youtu.be/8vaA8jp8-U0?t=1490)

1. **$\beta\left(r, s\right) = \dfrac{r}{k s r + 1}$（$k > 0$）**：
   - 固定 $s$ 對 $r$ 偏微分（商法則）：
     $$
     \frac{\partial \beta}{\partial r} = \frac{\left(ksr + 1\right) - r\left(ks\right)}{\left(ksr + 1\right)^2} = \frac{1}{\left(ksr + 1\right)^2} > 0
     $$
     且 $\beta\left(0, s\right) = 0$，故對 $r$ 屬 class $\mathcal{K}$。
   - 固定 $r > 0$ 對 $s$ 偏微分：
     $$
     \frac{\partial \beta}{\partial s} = \frac{-k r^2}{\left(ksr + 1\right)^2} < 0
     $$
     嚴格遞減，且 $\lim_{s \to \infty}\dfrac{r}{ksr + 1} = 0$。因此 $\beta\left(r, s\right) \in \text{class }\mathcal{KL}$。

2. **$\beta\left(r, s\right) = r^c e^{-s}$（$c > 0$）**：
   - 固定 $s$：$r^c$ 屬 class $\mathcal{K}$；固定 $r$：$e^{-s}$ 隨 $s$ 遞減至 $0$，故同樣屬於 class $\mathcal{KL}$。

---

## 5. 課本重要引理：Lemma 4.3 與 Lemma 4.5

[▶ 25:25](https://youtu.be/8vaA8jp8-U0?t=1525) 投影片 `10/01555.jpg` 直接引用課本 `Khalil` 兩條重要引理，說明 class $\mathcal{K}_\infty$ 與 class $\mathcal{KL}$ 在穩定性分析中的核心用途：

1. **Lemma 4.3（以 class $\mathcal{K} / \mathcal{K}_\infty$ 夾擠正定與徑向無界函數，`Khalil` p. 145）**：
   $$
   \alpha_1\left(\left\|x\right\|\right) \le V\left(x\right) \le \alpha_2\left(\left\|x\right\|\right)
   $$
   - **兩邊方向對照**：
     - **課本原敘述（`Khalil` p. 145）**：若 $V\left(x\right)$ 為連續正定函數，必存在 class $\mathcal{K}$ 函數 $\alpha_1, \alpha_2$ 滿足上式；且若 $V\left(x\right)$ 為**徑向無界**，則 $\alpha_1, \alpha_2$ **可選為 class $\mathcal{K}_\infty$** 函數。
     - **投影片敘述（`10/01555.jpg`）**：寫反向命題「若 $\alpha_1, \alpha_2 \in \mathcal{K}_\infty$ 滿足夾擠不等式，則 $V\left(x\right)$ 為徑向無界」（此方向亦成立，且其實只需下界 $\alpha_1 \in \mathcal{K}_\infty$ 即可推出 $V\left(x\right) \to \infty$）。
   - 註：投影片 `10/01555.jpg` 另有兩處筆誤（漏寫範數符號而印成 $\alpha_1\left(x\right), \alpha_2\left(x\right)$，以及把 $\alpha_1$ and $\alpha_2$ 誤印為 `α₁ and α₁`），此處已依 `Khalil` p. 145 還原。

2. **Lemma 4.5（以 class $\mathcal{KL}$ 刻畫一致漸近穩定，`Khalil` p. 150）**：
   > 非自治系統 $\dot{x} = f\left(t, x\right)$ 的平衡點 $x = 0$ 為**一致漸近穩定（Uniformly Asymptotically Stable, UAS）**，若且唯若存在一個 class $\mathcal{KL}$ 函數 $\beta$ 與一個不依賴 $t_0$ 的正常數 $c$，使得：
   > $$
   > \left\|x\left(t\right)\right\| \le \beta\left(\left\|x\left(t_0\right)\right\|,\, t - t_0\right), \qquad \forall t \ge t_0 \ge 0,\ \forall \left\|x\left(t_0\right)\right\| < c
   > $$
   - **直覺與動機**（[▶ 26:10](https://youtu.be/8vaA8jp8-U0?t=1570)）：第一個引數固定為初始狀態範數 $\left\|x\left(t_0\right)\right\|$，第二個引數為經過時間 $t - t_0$。隨時間 $t$ 增加，由 class $\mathcal{KL}$ 性質知右端 $\beta \to 0$，進而把左端的 $\left\|x\left(t\right)\right\|$ 夾擠壓向 $0$。
   - **為何實務上仍要靠 Lyapunov 函數？**（[▶ 26:45](https://youtu.be/8vaA8jp8-U0?t=1605)）：Lemma 4.5 直接寫在狀態解 $x\left(t\right)$ 上，但非線性 ODE 往往解不出 $x\left(t\right)$，因此實際分析仍須檢驗 Lyapunov 函數的性質（下一集 Lec11 將進一步介紹無法收斂到零、但可壓進小範圍的 **UUB 一致最終有界**）。

---

## 6. 一頁速查表

### 非自治純量函數 $W\left(x, t\right)$ 四大性質與兩步檢驗法

| 性質 | 定義條件（$x \in D,\ t \in \mathbb{R}^+$） | 兩步拆解（$W = g\left(x\right)h\left(t\right)$）關鍵一步 |
|---|---|---|
| **PSD** | $W\left(0, t\right) = 0$；$W\left(x, t\right) \ge 0$ | 下界 $\ge 0$ 即可（允許 $h\left(t\right) \to 0$，如 $e^{-t}$） |
| **PD** | $W\left(0, t\right) = 0$；$W\left(x, t\right) \ge V\left(x\right)$（自治 PD） | $g\left(x\right)$ 須為 PD，且 $h\left(t\right)$ 須有**正下界** $c_1 > 0$（不可 $\to 0$） |
| **Decrescent** | $\lvert W\left(x, t\right) \rvert \le V\left(x\right)$（自治 PD） | $h\left(t\right)$ 須有**有限上界** $c_2 < \infty$（如 $t^2+1$ 失敗） |
| **R.U.** | $W\left(x, t\right) \to \infty$ as $\lVert x \rVert \to \infty$ uniformly on $t$ | $g\left(x\right)$ 須 R.U.（如 $\frac{x_1^2+x_2^2}{x_1^2+2}$ 失敗），且 $h\left(t\right)$ 不可 $\to 0$ |

### 非自治系統穩定性五條件組合（$\dot{V} = \frac{\partial V}{\partial t} + \frac{\partial V}{\partial x}f\left(t, x\right)$）

| 條件編號 | 對應結論 | 記憶口訣 |
|---|---|---|
| 1（PD）+ 3（NSD） | **Stable** | 基礎穩定 |
| 1 + 2（Decrescent）+ 3 | **US** | 加 **Decrescent** $\to$ **Uniformly**（無關 $t_0$） |
| 1 + 2 + 3 + 4（R.U.） | **GUS** | 加 **R.U.** $\to$ **Globally**（無關初始狀態） |
| 1 + 4 + 5（$\dot{V} \le -W_3\left(x\right)$） | **GAS**（投影片所列，實際不成立） | 缺 Decrescent 僅保證穩定，見 §3 Massera 反例 |
| 1 + 2 + 4 + 5 | **GUAS** | 四者兼備：全域一致漸近穩定（`Khalil` Thm. 4.9） |

### 比較函數與課本引理（`Khalil` §4.4–4.5）

| 名稱 | 核心條件 | 代表範例／用途 |
|---|---|---|
| **Class $\mathcal{K}$** | 連續、$\alpha\left(0\right) = 0$、嚴格遞增 | $\tanh\left(r\right)$（$\alpha' = \mathrm{sech}^2 r > 0$，但上界 $1 \implies \notin \mathcal{K}_\infty$） |
| **Class $\mathcal{K}_\infty$** | Class $\mathcal{K}$、$a = \infty$、$\alpha\left(r\right) \to \infty$ | $r^c\ \left(c > 0\right)$；**Lemma 4.3**：$\alpha_1\left(\lVert x \rVert\right) \le V\left(x\right) \le \alpha_2\left(\lVert x \rVert\right)$ |
| **Class $\mathcal{KL}$** | 固定 $s$ 對 $r$ 屬 $\mathcal{K}$；固定 $r$ 對 $s$ 遞減且 $\to 0$ | $\dfrac{r}{ksr+1}$、$r^c e^{-s}$；**Lemma 4.5**：$\lVert x\left(t\right) \rVert \le \beta\left(\lVert x\left(t_0\right) \rVert, t - t_0\right) \iff \text{UAS}$ |

---

## 7. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| Class $\mathcal{K} / \mathcal{KL}$ 與 Lemma 4.3 / 4.5 | 第 11 集（第六週 2/2）：一致最終有界（UUB, Uniformly Ultimately Bounded）與 Barbalat 引理／非自治穩定性實例 |
| 非自治穩定性五條件（含 $\frac{\partial V}{\partial t}$） | 第 13–17 集（第八至九週）：時變軌跡追蹤（tracking）、強健控制與適應控制之 Lyapunov 證明 |
| 徑向無界與全域一致漸近穩定（GUAS） | 第 18–24 集（第十至十四週）：Backstepping、Adaptive Backstepping 與 DCAL 穩定性證明 |

---

## 附：本集一句話總結

> **從自治跨入非自治系統時，Lyapunov 函數 $V\left(t, x\right)$ 必須用與時間無關的自治正定上下界（PD 與 Decrescent）分別保住不衰退與不爆走，再搭配徑向無界（R.U.）與負定導數即可逐層推得 US、GUS 到 GUAS（缺 Decrescent 時即使 $\dot{V}$ 負定也不保證漸近穩定），而 Class $\mathcal{K}/\mathcal{KL}$ 比較函數則提供了刻畫這些一致穩定性質的標準數學語言。**

---

*筆記依據程登湖教授「非線性控制系統」Lec10 第六週 (1/2) 錄影逐字稿（whisper large-v3-turbo，27:37）、影片投影片／黑板畫面與課本 `Khalil` 3rd ed. §4.4–4.5 整理。*
