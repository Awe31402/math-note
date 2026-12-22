---
course: 非線性控制系統（陽明交大機械系，程登湖，106 學年度）
episode: 21
lecture: Lec21（第十二週）
date: Week 12
video: https://youtu.be/hCHtmjyx9fM
notes: 本集以投影片與黑板為主，結合反步法（Backstepping）與高增益強健控制處理含干擾三階系統（UUB）
---

# 第 21 集 · 第十二週：含干擾系統的反步法——結合高增益強健控制 [▶ 影片](https://youtu.be/hCHtmjyx9fM)

← 上一集：[20](20-backstepping-mechatronic-and-higher-order-systems.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[22](22-adaptive-backstepping.md) →

> **課程**：非線性控制系統（Nonlinear Control Systems），國立陽明交通大學（原交通大學 106 學年度）機械工程學系 — 第 21 集
> **講者**：程登湖教授
> **來源**：YouTube 錄影逐字稿（22:22，whisper large-v3-turbo，英語為主）＋ 影片投影片／黑板畫面核對
> **標記說明**：
> - `【口頭】` 講者口頭補充，投影片沒有
> - `【課堂更正】` 課堂結尾師生發現並補充的投影片漏項
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「backstepping」聽成「backstabbing」，「high gain」聽成「high GAN」，「$\operatorname{sgn}\left(x_1\right)$（sign function）」聽成「sine function」，「time derivative」聽成「time-dirty／type derivative」，「Lyapunov function」聽成「neural／double／variable function」，「open-loop」聽成「open-door」，「closed-loop」聽成「closed-door／cross-through」，「feedforward」聽成「3-4 walls」，「Young's inequality」聽成「Yangtze inequality」，「complete the square」聽成「comparative squares」，「objective」聽成「adjective」，「disturbances」偶聽成「stories」，「System 1」聽成「system warm」。以下正文均已依投影片與黑板還原。

> 之前三集的反步法都假設系統沒有干擾。這一集把未知干擾 $d_1, d_2, d_3$ 加進三階串級系統，用**反步法搭結構、強健控制壓干擾**。第一個關鍵限制是：**虛擬控制器不能用不連續的高頻 $\operatorname{sgn}$ 控制**，因為下一層要對它求時間微分，所以只能用光滑的**高增益強健控制**。第二個核心工具是區分兩類壞項：單一狀態範數（如 $c_1\left\|\eta_1\right\|$）靠**配方法**轉成可調小的常數殘項；兩個狀態範數的乘積（如 $c_2\left\|\eta_1\right\|\left\|x_1\right\|$）靠 **Young 不等式**拆成平方和，交回各層的回授增益吸收，最終得到 **UUB**。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 含干擾的三階串級系統](#1-含干擾的三階串級系統)
- [2. 為什麼虛擬控制器不能用高頻控制（sgn）？](#2-為什麼虛擬控制器不能用高頻控制sgn)
- [3. System 1：高增益虛擬控制與配方法](#3-system-1高增益虛擬控制與配方法)
- [4. System 2：誤差傳遞、配方法與 Young 不等式](#4-system-2誤差傳遞配方法與-young-不等式)
  - [4.1 展開 $\dot{x}_{2d}$ 與重新分組](#41-展開-dotx_2d-與重新分組)
  - [4.2 何時用配方法？何時用 Young 不等式？](#42-何時用配方法何時用-young-不等式)
- [5. System 3 與總 Lyapunov 分析（UUB）](#5-system-3-與總-lyapunov-分析uub)
- [6. 一頁速查表](#6-一頁速查表)
- [7. 與後續集數的連結](#7-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本 |
|---|---|---|
| 含干擾三階串級系統與干擾上界假設 | [▶ 00:00](https://youtu.be/hCHtmjyx9fM?t=0) | — |
| 虛擬控制器為何不能用 $\operatorname{sgn}$ 高頻控制 | [▶ 02:17](https://youtu.be/hCHtmjyx9fM?t=137) | — |
| System 1 強健虛擬控制 $x_{2d}$ 與 $V_1$ 分析 | [▶ 04:58](https://youtu.be/hCHtmjyx9fM?t=298) | — |
| System 2 設計、$\dot{x}_{2d}$ 展開與 Young 不等式 | [▶ 09:53](https://youtu.be/hCHtmjyx9fM?t=593) | — |
| System 3、總 $V$ 的 UUB 結論與漏項補救 | [▶ 19:37](https://youtu.be/hCHtmjyx9fM?t=1177) | `Khalil` §4.8（p. 169，UUB） |

---

## 1. 含干擾的三階串級系統

[▶ 00:00](https://youtu.be/hCHtmjyx9fM?t=0) 考慮每一層都帶有未知干擾 $d_1, d_2, d_3$ 的三階串級系統（影格 `21/00030.jpg`）：

$$
\begin{cases}
\dot{x}_1 = d_1 + x_2 \\
\dot{x}_2 = d_2 + x_3 \\
\dot{x}_3 = d_3 + u
\end{cases}
$$

- **可量測狀態**：$x_1, x_2, x_3 \in \mathbb{R}$ 皆可量測；$u \in \mathbb{R}$ 為實體控制輸入。
- **干擾上界假設**（已知常數 $d_{1a}, d_{1b}, d_{2a}, d_{2b}, D_3 > 0$）：
  $$
  \left\|d_1\right\| \le d_{1a} + d_{1b}\left\|x_1\right\|, \qquad
  \left\|d_2\right\| \le d_{2a} + d_{2b}\left\|x_1\right\|, \qquad
  \left\|d_3\right\| \le D_3
  $$
- **控制目標**：調節問題（regulation），希望 $x_1$ 收斂到零或至少**有界（UUB）**並可藉由調大增益壓小誤差。
- **分工**：**反步法**提供逐層設計的架構，**強健控制**負責壓制未知干擾 $d_1, d_2, d_3$。

> ⚠️ 投影片更正：影格 `21/00030.jpg` 文字寫了「$\theta_1, \theta_2, \theta_3 \in \mathbb{R}$ are unknown parameters」，但這三條方程式裡完全沒有 $\theta_i$（應為複製他頁投影片殘留）；本集真正的未知項是干擾 $d_1, d_2, d_3$。

---

## 2. 為什麼虛擬控制器不能用高頻控制（sgn）？

[▶ 02:17](https://youtu.be/hCHtmjyx9fM?t=137) 之前學過兩種強健控制：高增益（連續）與高頻 $\operatorname{sgn}$ 控制（不連續，可達漸近穩定）。但在 System 1 設計虛擬控制器 $x_{2d}$ 時，投影片把含 $\operatorname{sgn}\left(x_1\right)$ 的選項**直接打紅線劃掉**（影格 `21/00255.jpg`）：

- 到了 System 2，開迴路誤差動態 $\dot{\eta}_1 = \dot{x}_2 - \dot{x}_{2d}$ 需要對第一層虛擬控制器求時間微分 **$\dot{x}_{2d}$**。
- 如果把 $x_{2d}$ 設計成包含 $\operatorname{sgn}\left(x_1\right)$ 的高頻控制，因為 $\operatorname{sgn}\left(x_1\right)$ 在 $x_1 = 0$ 處**不連續**，時間微分 $\dot{x}_{2d}$ **不存在**，後面整個反步流程都會卡死。
- **結論**：在反步法的**虛擬控制器**中，只能選光滑可微的**高增益強健控制**。

> 以下**不是逐字稿內容**，是推論的：這個限制只針對「後面還要被微分」的**虛擬控制器**（$x_{2d}, x_{3d}$）。至於最後一層的**實體控制輸入 $u$**，後面不再需要對 $u$ 求微分，理論上仍可搭配 $\operatorname{sgn}$ 或飽和函數；但只要前幾層已經用了高增益配方法，總 $\dot{V}$ 仍會留下前面各層的 $\frac{1}{4k_{ni}}$ 常數項，因此整體仍是 UUB。

---

## 3. System 1：高增益虛擬控制與配方法

[▶ 04:58](https://youtu.be/hCHtmjyx9fM?t=298) 對 System 1 加減虛擬控制 $x_{2d}$，定義誤差 $\eta_1 \triangleq x_2 - x_{2d}$（影格 `21/00255.jpg`、`21/00555.jpg`）：

$$
\dot{x}_1 = d_1 + \eta_1 + x_{2d}
$$

設計 **Virtual Control 1**（含三個分工明確的線性回授項）：

$$
\boxed{x_{2d} = -kx_1 - k_{n1}d_{1a}^2 x_1 - k_{n2}d_{1b} x_1}
$$

取 $V_1 = \frac{1}{2}x_1^2$，求導並用 $\left|d_1\right| \le d_{1a} + d_{1b}\left|x_1\right|$ 取上界：

$$
\begin{aligned}
\dot{V}_1 &= x_1\left(d_1 + \eta_1 + x_{2d}\right) \\
&\le \left|d_1 x_1\right| + x_1\eta_1 + x_1 x_{2d} \\
&\le d_{1a}\left|x_1\right| + d_{1b}x_1^2 + x_1\eta_1 + x_1\left(-kx_1 - k_{n1}d_{1a}^2 x_1 - k_{n2}d_{1b} x_1\right) \\
&= -kx_1^2 - \left(k_{n2}d_{1b} - d_{1b}\right)x_1^2 + x_1\eta_1 - \underbrace{\left(k_{n1}d_{1a}^2 x_1^2 - d_{1a}\left|x_1\right|\right)}_{\text{配方法}}
\end{aligned}
$$

三個回授項各司其職（[▶ 08:20](https://youtu.be/hCHtmjyx9fM?t=500)）：

| 項 | 功能 | 處理方式 |
|---|---|---|
| $-kx_1^2$ | 主要好項（負定二次項） | 保留（後面還要留額度給 Young 不等式） |
| $-\left(k_{n2}d_{1b} - d_{1b}\right)x_1^2$ | 壓制狀態相關干擾 $d_{1b}x_1^2$ | 只要選 $k_{n2} \ge 1$ 就 $\le 0$，直接丟棄 |
| $-k_{n1}d_{1a}^2 x_1^2$ | 犧牲用來與壞項 $+d_{1a}\lvert x_1 \rvert$ 配方 | $-\left(k_{n1}d_{1a}^2 x_1^2 - d_{1a}\lvert x_1 \rvert\right) \le \dfrac{1}{4k_{n1}}$ |
| $+x_1\eta_1$ | 跨層交叉項 | 保留，留給 System 2 抵消 |

整理得 System 1 的導數上界：

$$
\boxed{\dot{V}_1 \le -kx_1^2 + x_1\eta_1 + \frac{1}{4k_{n1}}}
$$

---

## 4. System 2：誤差傳遞、配方法與 Young 不等式

### 4.1 展開 $\dot{x}_{2d}$ 與重新分組

[▶ 09:53](https://youtu.be/hCHtmjyx9fM?t=593) System 2 的目標是讓 $\eta_1 = x_2 - x_{2d}$ 保持有界。定義第二層誤差 $\eta_2 \triangleq x_3 - x_{3d}$，開迴路動態為（影格 `21/01230.jpg`）：

$$
\dot{\eta}_1 = \dot{x}_2 - \dot{x}_{2d} = d_2 + \eta_2 + x_{3d} - \dot{x}_{2d}
$$

取 $V_2 = \frac{1}{2}\eta_1^2$，代入 $\dot{x}_{2d}$。令常數 $K_1 \triangleq k + k_{n1}d_{1a}^2 + k_{n2}d_{1b} > 0$，則 $x_{2d} = -K_1 x_1$，所以（影格 `21/00780.jpg`、`21/01305.jpg`）：

$$
\dot{x}_{2d} = -K_1\dot{x}_1 = -K_1\left(d_1 + x_2\right)
$$

代入 $\dot{V}_2 = \eta_1\dot{\eta}_1$：

$$
\begin{aligned}
\dot{V}_2 &\le \left\|\eta_1\right\|\left(d_{2a} + d_{2b}\left\|x_1\right\|\right) + \eta_1\left(\eta_2 + x_{3d}\right) - \eta_1\left(-K_1\right)\left(d_1 + x_2\right) \\
&= \left\|\eta_1\right\|\left(d_{2a} + d_{2b}\left\|x_1\right\|\right) + \eta_1\left(\eta_2 + x_{3d}\right) + K_1\eta_1 x_2 + K_1\eta_1 d_1
\end{aligned}
$$

關鍵觀察（[▶ 12:52](https://youtu.be/hCHtmjyx9fM?t=772)）：

- **$K_1\eta_1 x_2$ 完全已知且可量測**：可以留在控制律 $x_{3d}$ 裡直接消去（記為 $-\eta_1\omega_1$，其中 $\omega_1 \triangleq -K_1 x_2$）。
- **$K_1\eta_1 d_1$ 含有未知干擾 $d_1$**：不能寫進控制器，必須再取上界：
  $$
  K_1\eta_1 d_1 \le K_1\left\|\eta_1\right\|\left\|d_1\right\| \le K_1\left\|\eta_1\right\|\left(d_{1a} + d_{1b}\left\|x_1\right\|\right)
  $$

【課堂更正】[▶ 21:12](https://youtu.be/hCHtmjyx9fM?t=1272)（影格 `21/01305.jpg` 紅框處）：投影片在展開 $-\eta_1\left(d_1 + x_2\right)\left(-K_1\right)$ 時，把 $d_1$ 這一項寫成 $+\left\|\eta_1\right\|\left\|d_1\right\|$，**漏乘了括號常數 $K_1 = k + k_{n1}d_{1a}^2 + k_{n2}d_{1b}$**。老師在影片最後特別指出：補回常數 $K_1$ 後，分組結構完全不變，只是把底下合併常數 $c_1, c_2$ 放大成：

$$
c_1 = d_{2a} + K_1 d_{1a}, \qquad c_2 = d_{2b} + K_1 d_{1b}
$$

把同類壞項重新分組（regrouping），得到（影格 `21/00855.jpg`、`21/00970.jpg`）：

$$
\dot{V}_2 \le c_1\left\|\eta_1\right\| + c_2\left\|\eta_1\right\|\left\|x_1\right\| - \eta_1\omega_1 + \eta_1\left(\eta_2 + x_{3d}\right)
$$

設計 **Virtual Control 2**（依修正後結構）：

$$
\boxed{x_{3d} = -k_1\eta_1 - k_{n3}c_1^2\eta_1 - x_1 + \omega_1}, \qquad \omega_1 = -K_1 x_2
$$

| 項 | 功能 |
|---|---|
| $-k_1\eta_1$ | 回授項：產生 $-k_1\eta_1^2$ |
| $-k_{n3}c_1^2\eta_1$ | 高增益強健項：與 $c_1\lVert\eta_1\rVert$ 配方得到 $\dfrac{1}{4k_{n3}}$ |
| $-x_1$ | 交叉項：乘上 $\eta_1$ 後成為 $-\eta_1 x_1$，抵消 $\dot{V}_1$ 中的 $+x_1\eta_1$ |
| $+\omega_1$ | 前饋／已知項補償：抵消 $-\eta_1\omega_1$ |

> ⚠️ **投影片三處筆誤更正**（影格 `21/00970.jpg`、`21/01230.jpg`）：
> 1. **$\omega_1$ 定義（`21/01230.jpg`）**：投影片寫 $\omega_1 = \left(k + k_{n1}d_{1a}^2 + k_{n2}d_{1b}\right)\left(d_{1a} + x_2\right)$。實際上 $d_{1a}$ 已在上界步驟併入 $c_1\left\|\eta_1\right\|$，且由 $-\eta_1\left[-K_1 x_2\right] = +K_1\eta_1 x_2 = -\eta_1\omega_1$ 可知正確應為 $\omega_1 = -K_1 x_2$（無 $d_{1a}$ 且帶負號）。
> 2. **高增益係數（`21/00970.jpg`、`21/01230.jpg`）**：投影片在 $x_{3d}$ 中寫 $-k_{n2}d_{2a}^2\eta_1$，再用它與 $c_1\left\|\eta_1\right\|$ 配方。若照投影片寫法，配方殘項會是 $\dfrac{c_1^2}{4k_{n2}d_{2a}^2}$；要得到最終頁（`21/01265.jpg`）的乾淨常數 $+\dfrac{1}{4k_{n3}}$，該項應改用 $-k_{n3}c_1^2\eta_1$。
> 3. **漏寫配方常數（`21/00970.jpg` 末行）**：投影片最底行配方完後漏寫了正的常數殘項（老師在 [▶ 15:38](https://youtu.be/hCHtmjyx9fM?t=938) 口頭亦有補提）。

### 4.2 何時用配方法？何時用 Young 不等式？

[▶ 16:11](https://youtu.be/hCHtmjyx9fM?t=971) 代入 $x_{3d}$ 並完成第一組配方後，還剩下第二種壞項 $c_2\left\|\eta_1\right\|\left\|x_1\right\|$（影格 `21/00970.jpg`、`21/01005.jpg`）。因為它是**兩個不同系統狀態範數的乘積**，使用 **Young 不等式（Young's inequality）**：

$$
\left\|\eta_1\right\|\left\|x_1\right\| \le \frac{1}{2}\left(\left\|\eta_1\right\|^2 + \left\|x_1\right\|^2\right)
\quad\Longrightarrow\quad
c_2\left\|\eta_1\right\|\left\|x_1\right\| \le \frac{c_2}{2}\eta_1^2 + \frac{c_2}{2}x_1^2
$$

拆出來的兩個平方項可以各自送回對應子系統的回授好項中吸收（$-kx_1^2 + \frac{c_2}{2}x_1^2$ 與 $-k_1\eta_1^2 + \frac{c_2}{2}\eta_1^2$），代價只是要求回授增益夠大（$k > \frac{c_2}{2}$、$k_1 > \frac{c_2}{2}$），**不會產生額外的常數殘項**。

> ⚠️ 黑板更正：黑板（影格 `21/01005.jpg`）與口頭（[▶ 16:54](https://youtu.be/hCHtmjyx9fM?t=1014)）示範時直接套用無係數版寫出 $k_1 > \frac{1}{2}$，漏乘了前方的係數 $c_2$；正確條件應為 $k_1 > \frac{c_2}{2}$（且 $k > \frac{c_2}{2}$）。

| 壞項型態 | 處理工具 | 結果與代價 |
|---|---|---|
| 單一範數（如 $c_1\lVert\eta_1\rVert$） | **配方法**（搭配 $-k_{n3}c_1^2\eta_1^2$） | 無法靠增益完全變負，留下常數殘項 $+\dfrac{1}{4k_{n3}}$ $\Rightarrow$ UUB |
| 兩範數乘積（如 $c_2\lVert\eta_1\rVert\lVert x_1\rVert$） | **Young 不等式** | 拆成 $\dfrac{c_2}{2}\left(\eta_1^2 + x_1^2\right)$，併入各層回授增益（要求增益大於門檻），無常數殘項 |

> 以下**不是逐字稿內容**，是推論的：Young 不等式其實還有帶權重 $\varepsilon > 0$ 的一般版 $ab \le \frac{\varepsilon}{2}a^2 + \frac{1}{2\varepsilon}b^2$，用來更靈活地把負擔分配給較容易調大增益的那一層；本集取最簡的 $\varepsilon = 1$（係數 $\frac{1}{2}$）。

---

## 5. System 3 與總 Lyapunov 分析（UUB）

[▶ 19:37](https://youtu.be/hCHtmjyx9fM?t=1177) 第三層是實體控制輸入 $u$ 所在的子系統（影格 `21/01190.jpg`、`21/01215.jpg`）：

$$
\dot{\eta}_2 = d_3 + u - \dot{x}_{3d}
$$

設計步驟與前兩層完全相同（包含回授項、高增益項 $k_{n4}$、與 System 2 相消的交叉項 $-\eta_1$、以及補償 $\dot{x}_{3d}$ 已知部分的前饋項）。【口頭】[▶ 20:09](https://youtu.be/hCHtmjyx9fM?t=1209) 由於 $x_{3d}$ 本身已經很長，再求一次微分 $\dot{x}_{3d}$ 展開非常龐大，因此老師略過寫出 $u$ 的完整展開式。

將三層合併為**總 Lyapunov 函數**（影格 `21/01265.jpg`、`21/01275.jpg`）：

$$
V = V_1 + V_2 + V_3 = \frac{1}{2}x_1^2 + \frac{1}{2}\eta_1^2 + \frac{1}{2}\eta_2^2
$$

所有相鄰層的交叉項（$\pm x_1\eta_1$ 與 $\pm\eta_1\eta_2$）全數抵消，Young 不等式拆出的平方項被夠大的回授增益吸收後，得：

$$
\boxed{\dot{V} \le -\tilde{k}_1 x_1^2 - \tilde{k}_2\eta_1^2 - \tilde{k}_3\eta_2^2 + \frac{1}{4k_{n1}} + \frac{1}{4k_{n3}} + \frac{1}{4k_{n4}}}
$$

- 結論：**均勻最終有界（UUB）**。
- 調大高增益參數 $k_{n1}, k_{n3}, k_{n4}$，就可以把三個正的常數殘項壓小，縮小最終誤差界。

> ⚠️ 投影片符號說明（影格 `21/01265.jpg`）：
> 1. 投影片把總 Lyapunov 函數也記成 $V_3$（易與第三層分項混淆，本文以 $V$ 表示），且導數式有小筆誤「$+\ +\eta_2\dot{\eta}_2$」與最末行把「$\le$」誤寫成「$=$」。
> 2. 最末行係數統一寫成 $-kx_1^2 - k\eta_1^2 - k\eta_2^2$；實際上扣除 Young 不等式分攤後的各層淨負定係數（本文記為 $\tilde{k}_1, \tilde{k}_2, \tilde{k}_3 > 0$）只要皆為正即可。

---

## 6. 一頁速查表

| 層級／主題 | 關鍵式子或規則 | 重點 |
|---|---|---|
| 系統與干擾 | $\dot{x}_1 = d_1 + x_2$，$\dot{x}_2 = d_2 + x_3$，$\dot{x}_3 = d_3 + u$ | 干擾上界 $\lVert d_i \rVert \le d_{ia} + d_{ib}\lVert x_1 \rVert$（$i=1,2$），$\lVert d_3 \rVert \le D_3$ |
| 虛擬控制禁令 | **不可用 $\operatorname{sgn}$ 高頻控制** | $\operatorname{sgn}$ 不連續，下一層需要 $\dot{x}_{2d}$ 會不存在 |
| System 1 | $x_{2d} = -kx_1 - k_{n1}d_{1a}^2 x_1 - k_{n2}d_{1b}x_1$ | 需 $k_{n2} \ge 1$；配方得 $+\dfrac{1}{4k_{n1}}$，留交叉項 $+x_1\eta_1$ |
| System 2 | $x_{3d} = -k_1\eta_1 - k_{n3}c_1^2\eta_1 - x_1 + \omega_1$ | 展開 $\dot{x}_{2d} = -K_1\left(d_1 + x_2\right)$，$d_1$ 再取上界並重分組 |
| 單一範數壞項 | $c_1\lVert\eta_1\rVert$ | 用**配方法** $\Rightarrow$ 殘留常數 $+\dfrac{1}{4k_{n3}}$ |
| 範數乘積壞項 | $c_2\lVert\eta_1\rVert\lVert x_1\rVert \le \dfrac{c_2}{2}\left(\eta_1^2 + x_1^2\right)$ | 用 **Young 不等式** $\Rightarrow$ 併回各層回授增益（要求增益夠大） |
| 總穩定性 | $\dot{V} \le -\tilde{k}_1 x_1^2 - \tilde{k}_2\eta_1^2 - \tilde{k}_3\eta_2^2 + \dfrac{1}{4k_{n1}} + \dfrac{1}{4k_{n3}} + \dfrac{1}{4k_{n4}}$ | **UUB**；調大 $k_{n1}, k_{n3}, k_{n4}$ 可縮小最終誤差界 |

---

## 7. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 含未知干擾的強健反步法（僅得 UUB） | 第 22 集：當未知的是**常數參數**而非干擾時，改用**適應反步法**（Adaptive Backstepping）達成漸近追蹤 |
| 展開虛擬控制導數時冒出的上層未知項 | 第 22 集：對 $x_{2d}$ 求導會再次帶出上層未知參數，需要二度線性參數化 $Y_2^T\theta_2$ |

---

## 附：本集一句話總結

> **在含干擾的串級系統裡，反步法的虛擬控制器不能用不可微的 $\operatorname{sgn}$ 而必須用高增益；展開前層虛擬控制導數會把前層干擾再帶進來，單一範數靠配方法、雙範數乘積靠 Young 不等式，最後得到可調小的 UUB。**

---

*筆記依據程登湖教授「非線性控制系統」Lec21 第十二週錄影逐字稿（whisper large-v3-turbo，22:22）與影片投影片／黑板畫面整理。*
