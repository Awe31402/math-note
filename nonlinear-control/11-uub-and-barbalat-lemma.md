---
course: 非線性控制系統（陽明交大機械系，程登湖，106 學年度）
episode: 11
lecture: Lec11（第六週 2/2）
date: Week 6
video: https://youtu.be/7xPcDq8fK_E
notes: 課本 `Khalil` 3rd ed. §4.5（pp. 150–153, Lemma 4.5, Thm. 4.8–4.9）、§4.8（pp. 168–172, Def. 4.6）、§8.3（pp. 323–324, Lemma 8.2）
---

# 第 11 集 · 第六週 (2/2)：非自治定理證明、一致最終有界（UUB）與 Barbalat 引理 [▶ 影片](https://youtu.be/7xPcDq8fK_E)

← 上一集：[10](10-nonautonomous-stability-class-k-kl-functions.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[12](12-feedback-linearization-and-high-gain-control.md) →

> **課程**：非線性控制系統（Nonlinear Control Systems），國立陽明交通大學（原交通大學 106 學年度）機械工程學系 — 第 11 集
> **講者**：程登湖教授
> **來源**：YouTube 錄影逐字稿（43:34，whisper large-v3-turbo，英語為主）＋ 影片投影片／黑板畫面核對 ＋ 課本 `Khalil` 3rd ed. §4.5、§4.8、§8.3
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課本補充】` 指定課本 Khalil 3rd ed. 有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「Khalil」聽成「Collier」、「UUB」聽成「EUB／U of B／UB／U-B」、「Barbalat's lemma」聽成「Barbaras Lehmat／Barbara's lemma／Barbaros-Dema／blah blah's lemma／probabilistic math」、「LaSalle」聽成「Lasalle／the Saas／Dasar」、「Lyapunov」聽成「near-ball／board／a polar／double／default」、「$\tilde{\theta}$」聽成「theta-tiltar／c dot t」、「uniformly bounded」聽成「uniformity bound」、片尾出現雜訊字「JUDY」（已忽略）。以下正文均已依投影片、黑板畫面與控制術語還原。

> 這一集為**穩定性分析篇（Week 3–6）的總結收官**：先以三維曲面圖直觀解說 **Class $\mathcal{KL}$ 與 Lemma 4.5**，並完整梳理 `Khalil` **Theorem 4.8 與 Theorem 4.9**（從 $\dot{V} \le -\alpha\left(V\right)$ 推得狀態被 class $\mathcal{KL}$ 上界壓向零）；接著面對存在外部擾動或未建模動態而無法收斂至零的實務系統，引入**一致最終有界（UUB, Uniformly Ultimately Bounded）**的精確定義、Lyapunov 推導與常見誤區（由 $V$ 推 $\left\|x\right\|$ 界）；最後引入非自治系統用來取代 LaSalle 定理的核心利器——**Barbalat 引理（Barbalat's Lemma）**，破除兩大微積分誤區、介紹 $L_2 / L_\infty$ 訊號空間，並以含未知參數估計誤差的非自治系統完成全步驟實戰證明。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. Class $\mathcal{KL}$ 幾何直覺與 Theorem 4.8 / 4.9 證明](#1-class-mathcalkl-幾何直覺與-theorem-48--49-證明)
  - [1.1 Lemma 4.5 的三維切片視覺化](#11-lemma-45-的三維切片視覺化)
  - [1.2 Theorem 4.8、Theorem 4.9 與比較引理證明思路](#12-theorem-48theorem-49-與比較引理證明思路)
- [2. 一致最終有界（Uniformly Ultimately Bounded, UUB）](#2-一致最終有界uniformly-ultimately-bounded-uub)
  - [2.1 動機例題：$\dot{x} = -x + \delta\sin\left(t\right)$（解析法 vs. Lyapunov 法）](#21-動機例題dotx---x--deltasinlefttright解析法-vs-lyapunov-法)
  - [2.2 由 $V\left(t\right)$ 軌跡反推 $\left\|x\left(t\right)\right\|$ 的常見誤區](#22-由-vlefttright-軌跡反推-leftxlefttrightright-的常見誤區)
  - [2.3 UB 與 UUB 的嚴格定義](#23-ub-與-uub-的嚴格定義)
- [3. Barbalat 引理（Barbalat's Lemma）與 $L_p$ 空間](#3-barbalat-引理barbalats-lemma與-l_p-空間)
  - [3.1 兩大微積分常見誤區（反例）](#31-兩大微積分常見誤區反例)
  - [3.2 Barbalat 引理兩種形式與 $L_2 / L_\infty$ 訊號空間](#32-barbalat-引理兩種形式與-l_2--l_infty-訊號空間)
  - [3.3 實戰範例：非自治適應誤差系統（$\dot{V}$ 僅為 NSD）](#33-實戰範例非自治適應誤差系統dotv-僅為-nsd)
- [4. 一頁速查表](#4-一頁速查表)
- [5. 與後續集數的連結](#5-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本 |
|---|---|---|
| Lemma 4.5 與 Class $\mathcal{KL}$ 三維切片視覺化 | [▶ 00:00](https://youtu.be/7xPcDq8fK_E?t=0) | `Khalil` §4.5 Lemma 4.5（p. 150） |
| Theorem 4.8、Theorem 4.9 與標準證明（投影片 7 步整理為 5 步） | [▶ 06:18](https://youtu.be/7xPcDq8fK_E?t=378) | `Khalil` §4.5 Thm. 4.8–4.9（pp. 151–153） |
| UUB 動機（$\dot{x} = -x + \delta\sin t$）、Lyapunov 分析與定義 | [▶ 17:50](https://youtu.be/7xPcDq8fK_E?t=1070) | `Khalil` §4.8（pp. 168–169, Def. 4.6） |
| Barbalat 引理前的兩大微積分反例 | [▶ 27:52](https://youtu.be/7xPcDq8fK_E?t=1672) | `Khalil` §8.3（p. 323） |
| Barbalat 引理、$L_p$ 空間與非自治 NSD 實戰例題 | [▶ 31:00](https://youtu.be/7xPcDq8fK_E?t=1860) | `Khalil` §8.3 Lemma 8.2, Thm. 8.4（pp. 323–324） |

---

## 1. Class $\mathcal{KL}$ 幾何直覺與 Theorem 4.8 / 4.9 證明

### 1.1 Lemma 4.5 的三維切片視覺化

[▶ 00:00](https://youtu.be/7xPcDq8fK_E?t=0)（黑板 `11/00100.jpg`）

回顧 Lemma 4.5：$\left\|x\left(t\right)\right\| \le \beta\left(\left\|x\left(t_0\right)\right\|, t - t_0\right)$。將雙變數函數 $\beta\left(r, s\right)$ 畫在三維空間（橫軸為初始條件大小 $r = \left\|x\left(t_0\right)\right\|$，另一水平軸為時間 $s = t - t_0$，縱軸為 $\beta$）：
- 沿著 $r$ 方向切面：$\beta$ 隨初始狀態**嚴格遞增**——原因是初始偏離越遠，就需要越高的起點包絡線才能壓住它。
- 固定某個初始條件 $r = \left\|x\left(t_0\right)\right\|$，沿著時間 $t$ 方向切一刀：得到一條隨時間單調遞減至 $0$ 的紅線包絡，而真實狀態範數 $\left\|x\left(t\right)\right\|$ 全程被壓在紅線下方，故必定隨時間趨近 $0$（一致漸近穩定）。

### 1.2 Theorem 4.8、Theorem 4.9 與比較引理證明思路

[▶ 06:18](https://youtu.be/7xPcDq8fK_E?t=378)（投影片 `11/00390.jpg`、`11/00845.jpg`，對應 `Khalil` pp. 151–153）

- **Theorem 4.8（一致穩定 US）**：$W_1\left(x\right) \le V\left(t, x\right) \le W_2\left(x\right)$ 且 $\dot{V} \le 0$（注意標題本集已更正為 `THEOREM 4.8`；另老師在 [▶ 06:40](https://youtu.be/7xPcDq8fK_E?t=400) 再次口誤說 $V$ 連續可微是為了解唯一，同第 07 集說明，解唯一取決於 $f$，$V \in C^1$ 是為了計算 $\dot{V}$）。
- **Theorem 4.9（一致漸近穩定 UAS）**：將導數條件加強為 $\dot{V}\left(t, x\right) \le -W_3\left(x\right)$（$W_3$ 為自治 PD 函數；若全域且 $W_1$ 徑向無界則為 GUAS）。
  - **直覺範例**（[▶ 08:20](https://youtu.be/7xPcDq8fK_E?t=500)）：如 $V\left(t, x\right) = \dfrac{t^2 + 1}{t^2 + 2} x^2$ 隨時間在 $\dfrac{1}{2}x^2$ 與 $x^2$ 兩條不含時間的固定邊界之間波動；由於 $\dot{V} \le -W_3\left(x\right)$ 持續迫使 $V$ 下降，且 $W_3\left(x\right)$ 僅在 $x = 0$ 為零，故 $V$ 被壓向 $0$，進而透過下界 $W_1\left(x\right) \le V$ 迫使 $x \to 0$。

#### Theorem 4.9 的標準證明（投影片 `11/00845.jpg` 列 7 步，此處整理為 5 步；對應 `Khalil` p. 153）

[▶ 13:50](https://youtu.be/7xPcDq8fK_E?t=830)（以下已依 `Khalil` p. 153 補上投影片漏寫的範數符號 $\left\|x\right\|$ 並更正投影片第 7 步筆誤）：

1. 由 Lemma 4.3，存在 class $\mathcal{K}$ 函數 $\alpha_1, \alpha_2, \alpha_3$ 使：
   $$
   \alpha_1\left(\left\|x\right\|\right) \le V\left(t, x\right) \le \alpha_2\left(\left\|x\right\|\right), \qquad \dot{V}\left(t, x\right) \le -W_3\left(x\right) \le -\alpha_3\left(\left\|x\right\|\right)
   $$
2. 由 $V \le \alpha_2\left(\left\|x\right\|\right)$ 取反函數得 $\alpha_2^{-1}\left(V\right) \le \left\|x\right\|$，代入 $\dot{V}$ 不等式得純量微分不等式：
   $$
   \dot{V} \le -\alpha_3\left(\alpha_2^{-1}\left(V\right)\right) \triangleq -\alpha\left(V\right)
   $$
   （其中 $\alpha \triangleq \alpha_3 \circ \alpha_2^{-1} \in \text{class }\mathcal{K}$）。
3. 構造伴隨純量自治 ODE：$\dot{y} = -\alpha\left(y\right),\ y\left(t_0\right) = V\left(t_0, x\left(t_0\right)\right) \ge 0$（【課本補充】`Khalil` p. 153 註 20 補充：套用比較引理時須假設 $\alpha$ 為局部 Lipschitz，不失一般性可另取局部 Lipschitz 的 class $\mathcal{K}$ 函數下界）。
4. 由比較引理（Comparison Lemma 3.4）與 Lemma 4.4，存在 class $\mathcal{KL}$ 函數 $\sigma$ 使：
   $$
   V\left(t, x\left(t\right)\right) \le y\left(t\right) = \sigma\left(V\left(t_0, x\left(t_0\right)\right),\, t - t_0\right)
   $$
5. 再由左界 $\alpha_1\left(\left\|x\right\|\right) \le V$ 反解 $\left\|x\right\| \le \alpha_1^{-1}\left(V\right)$ 並代入 $V\left(t_0, x\left(t_0\right)\right) \le \alpha_2\left(\left\|x\left(t_0\right)\right\|\right)$：
   $$
   \left\|x\left(t\right)\right\| \le \alpha_1^{-1}\left(\sigma\left(\alpha_2\left(\left\|x\left(t_0\right)\right\|\right),\, t - t_0\right)\right) \triangleq \beta\left(\left\|x\left(t_0\right)\right\|,\, t - t_0\right)
   $$
   其中 $\beta$ 屬於 **class $\mathcal{KL}$** 函數（註：投影片第 7 步末誤印為 `class K`，依 `Khalil` p. 153 與 Lemma 4.2 應為 `class KL`），由 Lemma 4.5 立即證得一致漸近穩定！

> **核心精神（黑板 `11/01090.jpg` 右側）**：雖然非線性 ODE 的狀態 $x\left(t\right)$ 解不出來，但透過不等式把 $\dot{V}$ 轉成一個**解得出的純量比較 ODE**（例如 $\dot{V} \le -V \implies V\left(t\right) \le V\left(t_0\right)e^{-\left(t - t_0\right)}$），就能求得狀態範數 $\left\|x\left(t\right)\right\|$ 的指數／$\mathcal{KL}$ 衰減包絡上界！

---

## 2. 一致最終有界（Uniformly Ultimately Bounded, UUB）

[▶ 17:50](https://youtu.be/7xPcDq8fK_E?t=1070)

### 2.1 動機例題：$\dot{x} = -x + \delta\sin\left(t\right)$（解析法 vs. Lyapunov 法）

對應黑板 `11/01090.jpg`、投影片 `11/01210.jpg`、`11/01400.jpg` 與 `Khalil` §4.8（pp. 168–169）：

考慮受持續外部正弦擾動 $\delta\sin\left(t\right)$（$\delta > 0$）的一階系統（注意 $x = 0$ **不再是平衡點**！）：

$$
\dot{x} = -x + \delta\sin\left(t\right), \qquad x\left(t_0\right) = a
$$

1. **解析解觀點（僅線性系統可行，`Khalil` p. 168）**：
   直接求解並取絕對值上界：
   $$
   \left|x\left(t\right)\right| \le \left|a\right| e^{-\left(t - t_0\right)} + \delta\left(1 - e^{-\left(t - t_0\right)}\right)
   $$
   第一項從 $\left|a\right|$ 指數衰減至 $0$，第二項從 $0$ 漸近趨近於常數 $\delta$——因此 $\left|x\left(t\right)\right|$ **不會收斂至 $0$，也不會發散**，而是最終進入並維持在常數界 $\delta$（附近）之內！
   - **來源對照**：老師在 [▶ 19:21](https://youtu.be/7xPcDq8fK_E?t=1161) 口頭說「因為是指數衰減，所以叫 uniformly」；精確而言，**uniformly（一致）**指的是最終界 $b$ 與進入該界所需的有限時間 $T$ 都**不依賴初始時間 $t_0$**（`Khalil` p. 168）。

2. **Lyapunov 觀點（適用無法求解的非線性系統，投影片 `11/01210.jpg`）**：
   選 $V\left(x\right) = \dfrac{1}{2}x^2$，求導得：
   $$
   \dot{V}\left(x\right) = x\left(-x + \delta\sin t\right) = -x^2 + \delta x\sin t \le -x^2 + \delta\left|x\right| = -\left|x\right|\left(\left|x\right| - \delta\right)
   $$
   分三種情況觀察（[▶ 20:25](https://youtu.be/7xPcDq8fK_E?t=1225)）：
   - 當 $\left|x\right| > \delta$：$\dot{V} < 0$，$V$ 與 $\left|x\right|$ 嚴格下降；但因 $\left|x\right| \to \delta$ 時上界趨近 $0$，並**不保證有限時間內剛好進入 $\left|x\right| \le \delta$**。依 `Khalil` §4.8（p. 168），UUB 的最終界須取**稍微大於 $\delta$** 的任意常數 $b$（$\delta < b < a$），如此即可在有限時間 $T = \ln\left(\dfrac{a - \delta}{b - \delta}\right)$ 內保證進入 $\left|x\right| \le b$。
   - 當 $\left|x\right| = \delta$：上界為 $0$（只知 $\dot{V} \le 0$，軌跡不會再跑出該邊界之外）。
   - 當 $\left|x\right| < \delta$：上界 $-\left|x\right|\left(\left|x\right| - \delta\right) > 0$（同[第 12 集](12-feedback-linearization-and-high-gain-control.md) §4.4，老師口頭說 $V$ 會上升到 $\delta$，精確而言是 $\dot{V}$ 的上界變正而不保證下降；但在 $\left|x\right| \ge b > \delta$ 上 $\dot{V} < 0$，故軌跡進入後便**不會再跑出去**）。
   - **實務意義**：外部擾動或未建模動態常在 $\dot{V}$ 裡留下類似 $+\delta\left|x\right|$ 的殘餘正項，使系統無法漸近穩定而呈 **UUB**；實務上可透過**加大控制增益**來縮小最終有界半徑（見[第 12 集](12-feedback-linearization-and-high-gain-control.md) §4）。

### 2.2 由 $V\left(t\right)$ 軌跡反推 $\left\|x\left(t\right)\right\|$ 的常見誤區

[▶ 22:55](https://youtu.be/7xPcDq8fK_E?t=1375)

若透過解 $V$ 的微分不等式得知 $V\left(t\right)$ 的上界曲線，如何推論 $\left\|x\left(t\right)\right\|$？
- 若 $V = x_1^2 + x_2^2 = \left\|x\right\|^2$，則可直接開根號換算 $\left\|x\right\| = \sqrt{V}$。
- **誤區警示**：若 $V = x_1^2 + 2x_2^2$（係數不相等），不能直接把 $V$ 等同於 $\left\|x\right\|^2$！必須利用上下界夾擠：
  $$
  \left\|x\right\|^2 = x_1^2 + x_2^2 \le x_1^2 + 2x_2^2 = V \le 2\left(x_1^2 + x_2^2\right) = 2\left\|x\right\|^2
  $$
  （註：老師於 [▶ 25:15](https://youtu.be/7xPcDq8fK_E?t=1515) 口頭說「把 $V$ 除以 $2$ 當作 $\left\|x\right\|$ 上界」時方向略反——由 $x_1^2 + x_2^2 \le V$ 可知 $\left\|x\right\|^2 \le V$ 才是上界，而 $\frac{1}{2}V \le \left\|x\right\|^2$ 其實是下界！若係數為 $V = 2x_1^2 + 3x_2^2 \ge 2\left\|x\right\|^2$，才可得上界 $\left\|x\right\|^2 \le \frac{1}{2}V$。）此外，知道 $\left\|x\right\|$ 的上界仍只代表整體範數受控，無法得知個別分量 $x_1, x_2$ 的精確值。

### 2.3 UB 與 UUB 的嚴格定義

[▶ 25:45](https://youtu.be/7xPcDq8fK_E?t=1545) 投影片 `11/01560.jpg`（對應 `Khalil` Definition 4.6, p. 169）：

1. **一致有界（Uniformly Bounded, UB）**：存在與 $t_0 \ge 0$ 無關的正常數 $c$，且對任意 $a \in \left(0, c\right)$ 皆存在與 $t_0$ 無關的 $\beta = \beta\left(a\right) > 0$，使得：
   $$
   \left\|x\left(t_0\right)\right\| \le a \implies \left\|x\left(t\right)\right\| \le \beta, \qquad \forall t \ge t_0
   $$
2. **一致最終有界（Uniformly Ultimately Bounded, UUB）**：存在與 $t_0 \ge 0$ 無關的正常數 $b, c$，且對任意 $a \in \left(0, c\right)$ 皆存在與 $t_0$ 無關的有限時間 $T = T\left(a, b\right) \ge 0$，使得：
   $$
   \left\|x\left(t_0\right)\right\| \le a \implies \left\|x\left(t\right)\right\| \le b, \qquad \forall t \ge t_0 + T
   $$
   （註：投影片將 $b$ 誤印成 `b(a)` 且寫成 $\forall t > t_0 + T$，依 `Khalil` Def. 4.6 p. 169 最終界 $b$ 與初始半徑 $a$ 無關，且為 $\forall t \ge t_0 + T$；若對任意大的 $a$ 皆成立則稱 **GUUB**。）
- **兩者差別**：UB 只保證全程不超過某個大界 $\beta$（可能一直反覆上下震盪）；UUB 則保證經過有限時間 $T$ 之後，狀態會永遠收進並停留在更小的**最終界 $b$** 裡面！

---

## 3. Barbalat 引理（Barbalat's Lemma）與 $L_p$ 空間

[▶ 27:52](https://youtu.be/7xPcDq8fK_E?t=1672)

**動機**：LaSalle 不變集定理只適用於**自治系統**；當面對**非自治系統**卻又只得到 $V$ 為 PD、$\dot{V}$ 僅為 **NSD**（例如適應控制中參數估計誤差沒出現在 $\dot{V}$ 裡）時，就必須動用 **Barbalat 引理**！

### 3.1 兩大微積分常見誤區（反例）

1. **誤區一：$\dot{f}\left(t\right) \to 0 \;\not\!\!\implies f\left(t\right)$ 收斂或有極限**（投影片 `11/01730.jpg`）[▶ 28:05](https://youtu.be/7xPcDq8fK_E?t=1685)
   - **反例**：$f\left(t\right) = \sin\left(\ln t\right)$，其導數為：
     $$
     \dot{f}\left(t\right) = \frac{\cos\left(\ln t\right)}{t} \xrightarrow{t \to \infty} 0
     $$
     雖然導數趨近 $0$（振盪頻率越來越慢），但因為 $\ln t \to \infty$，$\sin\left(\ln t\right)$ 永遠在 $\left[-1, 1\right]$ 之間擺盪，**不存在極限**！

2. **誤區二：$f\left(t\right) \to 0 \;\not\!\!\implies \dot{f}\left(t\right) \to 0$**（投影片 `11/01840.jpg`）[▶ 30:20](https://youtu.be/7xPcDq8fK_E?t=1820)
   - **反例**：$f\left(t\right) = e^{-t}\sin\left(e^{2t}\right)$。顯然因 $e^{-t} \to 0$ 而有 $\lim_{t \to \infty} f\left(t\right) = 0$，但求導得：
     $$
     \dot{f}\left(t\right) = -e^{-t}\sin\left(e^{2t}\right) + 2e^{t}\cos\left(e^{2t}\right)
     $$
     第二項振幅以 $2e^t \to \infty$ 發散，導數完全不收斂！（註：投影片 `11/01840.jpg` 末項誤印成 $+2e^t\sin\left(e^{2t}\right)$，對 $\sin\left(e^{2t}\right)$ 微分應為 $\cos\left(e^{2t}\right)$。）

### 3.2 Barbalat 引理兩種形式與 $L_2 / L_\infty$ 訊號空間

[▶ 31:00](https://youtu.be/7xPcDq8fK_E?t=1860) 投影片 `11/01925.jpg`、`11/02030.jpg`（對應 `Khalil` §8.3 Lemma 8.2, p. 323）：

> **Barbalat 引理（Barbalat's Lemma）**：
> - **積分形式（Integral form）**：若 $f\left(t\right)$ **一致連續（uniformly continuous, U.C.）**，且積分極限 $\lim_{t \to \infty}\int_0^t f\left(\tau\right)\,d\tau$ 存在且有限，則：
>   $$
>   \lim_{t \to \infty} f\left(t\right) = 0
>   $$
> - **非積分形式（Non-integral form）**：若 $\dot{f}\left(t\right)$ 一致連續，且 $\lim_{t \to \infty} f\left(t\right)$ 存在且有限，則：
>   $$
>   \lim_{t \to \infty} \dot{f}\left(t\right) = 0
>   $$

#### 常用充分條件與 $L_p$ 空間（[▶ 33:45](https://youtu.be/7xPcDq8fK_E?t=2025)，黑板 `11/02150.jpg`）

1. **如何快速檢查一致連續（U.C.）？**
   若 $\dot{f} \in L_\infty$（即導數有界，斜率不會爆到無窮大），則 $f\left(t\right)$ **必為一致連續**！（註：投影片 `11/02030.jpg` 標記 $\dot{f} \in L_\infty$；老師口頭於 [▶ 33:50](https://youtu.be/7xPcDq8fK_E?t=2030) 一度說成「if and only if」，實際上 $\dot{f} \in L_\infty$ 是 U.C. 的**充分條件**而非必要條件，例如 $\sqrt{t}$ 在 $\left[0, \infty\right)$ 上一致連續但導數在 $0$ 無界。）
2. **$L_p$ 空間定義**：
   - **$f \in L_\infty$**：函數振幅有界（$\sup_{t \ge 0}\left|f\left(t\right)\right| < \infty$）。
   - **$f \in L_p$（$1 \le p < \infty$）**：$\left(\int_0^\infty \left|f\left(\tau\right)\right|^p\,d\tau\right)^{1/p} < \infty$。特別是 **$f \in L_2$** 代表「函數平方曲線下的總面積有限」：$\int_0^\infty f\left(\tau\right)^2\,d\tau < \infty$。
   - **來源對照**：老師在 [▶ 36:25](https://youtu.be/7xPcDq8fK_E?t=2185) 口頭提到「$L_1$ norm is upper bounded by $L_2$ norms until $L_\infty$」；以下**不是逐字稿內容**，是依泛函分析釐清的——在無限區間 $\left[0, \infty\right)$ 上，$L_1, L_2, L_\infty$ 範數彼此**沒有固定大小包含關係**（反例：常數 $1 \in L_\infty$ 但 $\notin L_2$；$1/\left(1+t\right) \in L_2$ 但 $\notin L_1$）。即便在有限區間 $\left[a, b\right]$ 上，$L_1 \le C_1 L_2 \le C_2 L_\infty$ 還需乘上與區間長度相關的常數（而有限維離散向量範數順序則相反：$\lVert x\rVert_\infty \le \lVert x\rVert_2 \le \lVert x\rVert_1$）。
3. **Barbalat 推論（工程實戰最常用版本）**：
   $$
   x \in L_2 \cap L_\infty \quad\text{且}\quad \dot{x} \in L_\infty \quad\Longrightarrow\quad \lim_{t \to \infty} x\left(t\right) = 0
   $$
   - 幾何直覺（[▶ 42:25](https://youtu.be/7xPcDq8fK_E?t=2545)）：既然 $x\left(t\right)$ 的斜率有界（不會出現極細無限高的針尖），且平方曲線下的總面積有限（$L_2$），如果 $x\left(t\right)$ 最後不歸零，總面積就會持續累加到無窮大而矛盾！

### 3.3 實戰範例：非自治適應誤差系統（$\dot{V}$ 僅為 NSD）

[▶ 36:38](https://youtu.be/7xPcDq8fK_E?t=2198) 對應投影片 `11/02195.jpg`、`11/02345.jpg`：

考慮含時變項與未知參數估計誤差 $\tilde{\theta} \triangleq \theta - \hat{\theta}$ 的非自治閉迴路系統：

$$
\dot{x}\left(t, x\right) = \tilde{\theta}\sin^2\left(t\right) - k x \qquad \left(k > 0\right)
$$

設計 Lyapunov 函數：

$$
V\left(t, x\right) = \frac{1}{2}x^2 + \frac{1}{2}\tilde{\theta}^2
$$

代入動態與適應律後得到：

$$
\dot{V}\left(t, x\right) = -k x^2 \le 0 \qquad \text{（僅為 NSD，不含 } \tilde{\theta}\text{！）}
$$

> 以下**不是本集逐字稿內容**，是依 $\dot{V}$ 消去交叉項推論（並於[第 13 集](13-high-frequency-and-adaptive-control.md) §3.3 投影片證實）：對 $V = \frac{1}{2}x^2 + \frac{1}{2}\tilde{\theta}^2$ 求導得 $\dot{V} = x\left(\tilde{\theta}\sin^2 t - kx\right) + \tilde{\theta}\dot{\tilde{\theta}} = -kx^2 + \tilde{\theta}\left(x\sin^2 t + \dot{\tilde{\theta}}\right)$；取估計更新律 $\dot{\hat{\theta}} = x\sin^2\left(t\right)$（因 $\theta$ 為常數，故 $\dot{\tilde{\theta}} = -\dot{\hat{\theta}} = -x\sin^2\left(t\right)$），即可完美消去交叉項而得 $\dot{V} = -kx^2$。

因系統為非自治不能用 LaSalle 定理，改用 **Barbalat 引理三步驟證明 $x\left(t\right) \to 0$**：

1. **Step 1（由 $V$ 推訊號有界 $\in L_\infty$）**：
   $V$ 為 PD 且 $\dot{V} = -k x^2 \le 0$（NSD）$\implies V\left(t\right) \le V\left(0\right)$ 單調不增且下界為 $0$，故 **$V$ 有界** $\implies$ 平方和裡的每一項皆有界：**$x \in L_\infty,\ \tilde{\theta} \in L_\infty$**。
2. **Step 2（由動態推導數有界 $\implies$ 一致連續）**：
   代回閉迴路動態 $\dot{x} = \tilde{\theta}\sin^2\left(t\right) - kx$：因為 $\tilde{\theta}, x \in L_\infty$ 且 $\left|\sin^2 t\right| \le 1$，故 **$\dot{x} \in L_\infty$** $\implies$ **$x\left(t\right)$ 一致連續（U.C.）**。
3. **Step 3（對 $\dot{V}$ 積分推 $x \in L_2$）**（[▶ 39:15](https://youtu.be/7xPcDq8fK_E?t=2355)）：
   將 $\dot{V} = -k x^2$ 兩邊從 $0$ 積分到 $t$：
   $$
   \int_0^t \dot{V}\left(\tau\right)\,d\tau = -k\int_0^t x\left(\tau\right)^2\,d\tau
   \implies k\int_0^t x\left(\tau\right)^2\,d\tau = V\left(0\right) - V\left(t\right) \le V\left(0\right) < \infty
   $$
   取 $t \to \infty$ 可知積分存在且有限，因此 **$x \in L_2$**！
4. **結論**：綜合 $x \in L_\infty \cap L_2$ 且 $\dot{x} \in L_\infty$（註：直接對積分形式套用 $f\left(t\right) = x\left(t\right)^2$ 時，$\frac{d}{dt}\left(x^2\right) = 2x\dot{x} \in L_\infty$ 故 $x^2$ 亦為 U.C.），由 **Barbalat 引理**證得：
   $$
   \lim_{t \to \infty} x\left(t\right) = 0
   $$
   （注意：此處只證明了狀態 $x \to 0$，並**未**保證參數估計誤差 $\tilde{\theta} \to 0$，僅知 $\tilde{\theta}$ 有界。）

---

## 4. 一頁速查表

| 概念／定理 | 條件／公式 | 關鍵一步 |
|---|---|---|
| **Theorem 4.9 證明**（`Khalil` p. 153） | $\alpha_1\left(\lVert x \rVert\right) \le V \le \alpha_2\left(\lVert x \rVert\right)$，$\dot{V} \le -\alpha_3\left(\lVert x \rVert\right)$ | 轉純量不等式 $\dot{V} \le -\alpha_3\left(\alpha_2^{-1}\left(V\right)\right)$，由比較引理得 $\lVert x\left(t\right) \rVert \le \beta\left(\lVert x\left(t_0\right) \rVert, t - t_0\right)$（$\beta \in \mathcal{KL}$） |
| **UUB 定義**（`Khalil` Def. 4.6, p. 169） | $\lVert x\left(t_0\right) \rVert \le a \implies \lVert x\left(t\right) \rVert \le b,\ \forall t \ge t_0 + T\left(a, b\right)$ | 擾動使 $\dot{V} \le -x^2 + \delta\lvert x \rvert$，在 $\lvert x \rvert > \delta$ 外嚴格遞減，最終收進與 $t_0, a$ 無關之界 $b$ |
| **微積分兩大反例** | $\dot{f}\to 0 \not\Rightarrow f$ 收斂；$f\to 0 \not\Rightarrow \dot{f}\to 0$ | 反例分別為 $f = \sin\left(\ln t\right)$ 與 $f = e^{-t}\sin\left(e^{2t}\right)$ |
| **Barbalat 引理**（`Khalil` Lemma 8.2, p. 323） | $f$ 一致連續且 $\lim_{t\to\infty}\int_0^t f\,d\tau$ 有限 $\implies f\left(t\right) \to 0$ | 實戰推論：**$x \in L_2 \cap L_\infty$ 且 $\dot{x} \in L_\infty \implies x \to 0$**（非自治系統取代 LaSalle！） |
| **Barbalat 三步模板** | $V$ PD、$\dot{V} = -k x^2$ NSD | ① $V$ 有界 $\Rightarrow x, \tilde{\theta} \in L_\infty$；② 代動態 $\Rightarrow \dot{x} \in L_\infty$（U.C.）；③ 積分 $\dot{V} \Rightarrow x \in L_2$ $\implies x \to 0$ |

---

## 5. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| UUB 與殘餘擾動項 $+\delta\lvert x \rvert$ | [第 12 集](12-feedback-linearization-and-high-gain-control.md)（第七週）：高增益控制器導出 $\dot{V} \le -\left(k+k_2\right)x^2 + c\lvert x \rvert$ 與 GUUB 最終界 |
| Barbalat 引理三步驟模板（$\dot{V} = -kx^2$、$\tilde{\theta}$ 消失） | [第 13 集](13-high-frequency-and-adaptive-control.md)（第八週）適應控制完整實戰同一例題；後續亦用於其他適應控制器誤差收斂證明 |

---

## 附：本集一句話總結

> **在非自治系統的最終收官中，Theorem 4.9 透過比較引理把 Lyapunov 函數轉為 $\mathcal{KL}$ 收斂包絡；面對持續擾動退而求其次採用一致最終有界（UUB）；而面對非自治系統卻僅得 $\dot{V}$ 半負定（NSD）時，Barbalat 引理以「有界＋一致連續＋$L_2$ 平方可積」三步驟取代 LaSalle 定理，成為後續所有適應與強健控制器穩定性證明的標準引擎。**

---

*筆記依據程登湖教授「非線性控制系統」Lec11 第六週 (2/2) 錄影逐字稿（whisper large-v3-turbo，43:34）、影片投影片／黑板畫面與課本 `Khalil` 3rd ed. §4.5、§4.8、§8.3 整理。*
