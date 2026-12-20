---
course: 電磁學（二）（中興大學物理系）
episode: 69
lecture: 電磁學（二）7-2 靜磁學的理論基礎(再續)
date: 2021-04-15（YouTube 上傳日）
video: https://youtu.be/1IJpcEr7qmk
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §5.3.3 Problem 5.19（p. 240）、§5.4.1（pp. 243–245）
---

# 第 69 集 · 電磁學（二）7-2：無散場同邊界曲面積分定理、第四種說法（磁向量勢 $\vec{A}$）、規範自由度與 $\nabla\cdot\vec{A}=0$ 簡化 [▶ 影片](https://youtu.be/1IJpcEr7qmk)

← 上一集：[068（靜磁學的理論基礎(續)）](068-foundations-of-magnetostatics-2.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[070（靜磁學的理論基礎(完續)）](070-foundations-of-magnetostatics-4.md) →

> **課程**：電磁學（二）（Electromagnetism II），國立中興大學物理學系 — 第 69 集
> **講者**：中興大學物理系教授（依第 52 集 `28:20` 與第 65 集 `55:00` 字幕推定為林立教授，待確認，見第 1 集）
> **來源**：YouTube 錄影逐字稿（51:00，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §5.3.3–§5.4.1（SI 單位制）

---

## 本集概要

1. **第三種說法收尾與無散場曲面積分不變定理**：補充第一式須對封閉曲面、第二式 $S$ 不必封閉，以及積分線性性隱含疊加原理；提出純數學定理——任意無散向量場（$\nabla\cdot\vec{V} = 0$）在共享同一封閉邊界 $L$ 的不同曲面上之面積分相等（要求想出兩種證法！），並立即應用於**安培定律總電流 $I_S$（回應 Griffiths Problem 5.19）**與**磁通量 $\Phi_m$** 之曲面無關性。
2. **第四種說法：引入輔助場——磁向量勢（Vector Potential）$\vec{A}\left(\vec{r}\right)$**：由 $\nabla\cdot\vec{B} = 0$ 引入 $\vec{B} = \nabla\times\vec{A}$（預告存在性證明留待第 70 集，並一併補足靜電勢存在性證明），代入靜磁安培定律得出第四種說法 $\nabla\left(\nabla\cdot\vec{A}\right) - \nabla^2\vec{A} = \mu_0\vec{J}$ 與 $\vec{B} = \nabla\times\vec{A}$。
3. **磁向量勢的不唯一性與 $\nabla\cdot\vec{A} = 0$ 之簡化**：闡明 $\vec{A}$ 的唯一任務是旋度等於 $\vec{B}$，散度完全自由，故加進任意梯度 $\vec{A}' = \vec{A} + \nabla\chi$ 皆不改 $\vec{B}$；藉解泊松型方程 $\nabla^2\chi = -\nabla\cdot\vec{A}$（與靜電泊松方程同構，必有解！）必可將第四種說法簡化為 $\nabla^2\vec{A} = -\mu_0\vec{J}$ 配 $\nabla\cdot\vec{A} = 0$。
4. **關鍵提醒：即使要求 $\nabla\cdot\vec{A} = 0$，$\vec{A}$ 依然不唯一**：因拉普拉斯方程式 $\nabla^2\chi = 0$ 存在無窮多非無聊解，加上其梯度仍同時保持旋度為 $\vec{B}$ 且散度為零！

---

## 1. 第三種說法收尾與無散場面積分定理

[▶ 00:00](https://youtu.be/1IJpcEr7qmk?t=0) 補充第 68 集結尾之靜磁學第三種說法：
$$\oint_{\partial\Omega} \vec{B}\cdot d\vec{a} = 0, \qquad \oint_L \vec{B}\cdot d\vec{\ell} = \mu_0 I_S = \mu_0 \int_S \vec{J}\cdot d\vec{a} \quad \left(L = \partial S\right)$$

- **曲面性質區分**：第一式的積分曲面 $\partial\Omega$ 必須是**封閉曲面**（且對時變磁場亦成立）；第二式的曲面 $S$ 不必封閉，其邊界為封閉曲線 $L$，且 $S$ 上微面元法向量 $d\vec{a}$ 與 $L$ 繞行方向依右手定則聯繫。
- **線性性**：因線積分、面積分、體積分皆為線性運算，故靜磁學理論的線性疊加性質亦已完整隱含於第三種說法中。

### 1.1 純數學定理：無散向量場的同邊界曲面積分不變性

[▶ 06:18](https://youtu.be/1IJpcEr7qmk?t=378) 對應 Griffiths Problem 5.19（p. 240）：

> **定理**：對任意至少一次可偏微且散度恆為零之向量場 $\vec{V}\left(\vec{r}\right)$（$\nabla\cdot\vec{V} = 0$），若兩個（或任意多個）曲面 $S, S', S''$ 共享同一條封閉邊界曲線 $L$（$\partial S = \partial S' = \partial S'' = L$），且各曲面的法向量選取方向一致，則其面積分完全相等：
> $$\int_S \vec{V}\cdot d\vec{a} = \int_{S'} \vec{V}\cdot d\vec{a} = \int_{S''} \vec{V}\cdot d\vec{a}$$

- **課堂習題** [▶ 09:00](https://youtu.be/1IJpcEr7qmk?t=540)：請學生想出**兩種不同**的證明方法！（下週一討論課檢討。）
  > 以下**不是逐字稿內容**，是依向量微積分補記的兩種常見證法思路：（一）將 $S$ 與反定向的 $S'$ 拼成封閉曲面 $\partial\Omega$，套用散度定理 $\oint_{\partial\Omega}\vec{V}\cdot d\vec{a} = \int_\Omega \left(\nabla\cdot\vec{V}\right) d\tau = 0$；（二）由 $\nabla\cdot\vec{V} = 0 \implies \vec{V} = \nabla\times\vec{W}$，套用斯托克斯定理知各面積分皆等於同一條邊界線積分 $\oint_L \vec{W}\cdot d\vec{\ell}$。

### 1.2 在電磁學中的直接應用

[▶ 11:05](https://youtu.be/1IJpcEr7qmk?t=665) 哪些電磁向量場滿足散度為零？包括靜磁場 $\vec{B}$、時變磁場 $\vec{B}\left(\vec{r}, t\right)$、旋度場 $\nabla\times\vec{B}$、以及穩恒電流 $\vec{J}$！直接推論：
1. **安培定律之 $I_S$ 與曲面選擇無關**：對穩恒電流（$\nabla\cdot\vec{J} = 0$），計算穿過安培迴路 $L$ 的電流 $I_S = \int_S \vec{J}\cdot d\vec{a}$ 時，只要曲面以 $L$ 為邊界，任選哪一張曲面算出的 $I_S$ 完全一樣！
2. **磁通量 $\Phi_m$ 與曲面選擇無關**：不論靜磁場或時變磁場（$\nabla\cdot\vec{B} = 0$），通過以封閉迴路 $L$ 為邊界的任一曲面之磁通量 $\Phi_m = \int_S \vec{B}\cdot d\vec{a}$ 皆相等！

---

## 2. 第四種說法：引入磁向量勢（Magnetic Vector Potential）$\vec{A}$

[▶ 14:11](https://youtu.be/1IJpcEr7qmk?t=851) 對應 Griffiths §5.4.1（pp. 243–245）。類比靜電學由 $\nabla\times\vec{E} = \vec{0}$ 引入輔助純量場——靜電勢 $V$（$\vec{E} = -\nabla V$）；在靜磁學中，由 $\nabla\cdot\vec{B} = 0$ 可證明必定存在一個輔助向量場——**磁向量勢（vector potential，簡稱向量勢，因電勢為純量故省「磁」字亦不混淆）** $\vec{A}\left(\vec{r}\right)$，使得：

$$\vec{B}\left(\vec{r}\right) = \nabla \times \vec{A}\left(\vec{r}\right)$$

- **時變場亦成立**：因時變磁場仍滿足 $\nabla\cdot\vec{B}\left(\vec{r}, t\right) = 0$，故 $\vec{B}\left(\vec{r}, t\right) = \nabla\times\vec{A}\left(\vec{r}, t\right)$ 在時變場中依然成立（留待電磁學（三）探討）。
- **存在性證明預告** [▶ 18:14](https://youtu.be/1IJpcEr7qmk?t=1094)：為何「$\nabla\cdot\vec{B} = 0 \implies \exists\vec{A}$ 使 $\vec{B}=\nabla\times\vec{A}$」以及上學期尚未詳證的「$\nabla\times\vec{E} = \vec{0} \implies \exists V$ 使 $\vec{E} = -\nabla V$」，講者將於第 70 集一併嚴格證明；本集先承認此存在性。

### 2.1 第四種說法之偏微分方程式

[▶ 22:28](https://youtu.be/1IJpcEr7qmk?t=1348)
- $\vec{B} = \nabla\times\vec{A}$ 自動保證 $\nabla\cdot\vec{B} = \nabla\cdot\left(\nabla\times\vec{A}\right) = 0$。
- 將 $\vec{B} = \nabla\times\vec{A}$ 代入靜磁安培定律微分形式 $\nabla\times\vec{B} = \mu_0\vec{J}$：
  $$\nabla\times\left(\nabla\times\vec{A}\right) = \nabla\left(\nabla\cdot\vec{A}\right) - \nabla^2\vec{A} = \mu_0\vec{J}$$
- **靜磁學理論基礎第四種說法**（以 $\vec{A}\left(\vec{r}\right)$ 為未知待解場，求得 $\vec{A}$ 後取旋度得 $\vec{B}$）：
  $$\begin{cases} \nabla\left(\nabla\cdot\vec{A}\right) - \nabla^2\vec{A} = \mu_0\vec{J} \\ \vec{B} = \nabla\times\vec{A} \end{cases}$$
  - **注意**：第一式僅限靜磁情況（時變場須補馬克士威修正項），且 $\nabla^2\vec{A}$ 如前所述僅可直接套用於直角座標系；微分算符之線性性同樣隱含靜磁學疊加原理。

---

## 3. 磁向量勢的不唯一性與 $\nabla\cdot\vec{A} = 0$ 簡化

### 3.1 規範自由度（不唯一存在性）

[▶ 28:48](https://youtu.be/1IJpcEr7qmk?t=1728) 引入磁向量勢 $\vec{A}$ 的**唯一任務**是滿足 $\nabla\times\vec{A} = \vec{B}$——其**旋度**被給定的物理場 $\vec{B}$ 鎖定，但**散度**完全自由！

因此，將任一滿足任務的 $\vec{A}\left(\vec{r}\right)$ 加上任意行為良好純量場 $\chi\left(\vec{r}\right)$ 的梯度，定義新的函數形式 $\vec{A}'\left(\vec{r}\right)$（註：此處撇號代表函數形式改變，非微分！）：

$$\vec{A}'\left(\vec{r}\right) = \vec{A}\left(\vec{r}\right) + \nabla\chi\left(\vec{r}\right)$$

- **旋度不變**：因 $\nabla\times\left(\nabla\chi\right) \equiv \vec{0}$，故 $\nabla\times\vec{A}' = \nabla\times\vec{A} = \vec{B}$，依然圓滿完成任務；
- **散度改變**：$\nabla\cdot\vec{A}' = \nabla\cdot\vec{A} + \nabla^2\chi$。
- 由於可構造無窮多個行為良好的 $\chi\left(\vec{r}\right)$（不只是加常向量場那種無聊改變），對應同一磁場 $\vec{B}$ 的磁向量勢存在**無窮多個**！

### 3.2 善用不唯一性：強迫 $\nabla\cdot\vec{A}' = 0$ 簡化方程式

[▶ 34:23](https://youtu.be/1IJpcEr7qmk?t=2063) 若能挑選出一個散度為零的磁向量勢，第四種說法中繁雜的 $\nabla\left(\nabla\cdot\vec{A}\right)$ 項立即消失，方程式大幅簡化為：

$$\nabla^2\vec{A} = -\mu_0\vec{J}$$

**如何保證必能找到散度為零的 $\vec{A}'$？** [▶ 37:52](https://youtu.be/1IJpcEr7qmk?t=2272)
- 若一開始找到的 $\vec{A}$ 已經滿足 $\nabla\cdot\vec{A} = 0$，直接採用即可；
- 若一開始的 $\nabla\cdot\vec{A} \neq 0$，只需令 $\vec{A}' = \vec{A} + \nabla\chi$ 並要求 $\nabla\cdot\vec{A}' = \nabla\cdot\vec{A} + \nabla^2\chi = 0$，亦即尋找滿足下列方程式的純量場 $\chi\left(\vec{r}\right)$：
  $$\nabla^2\chi\left(\vec{r}\right) = -\nabla\cdot\vec{A}\left(\vec{r}\right)$$
- **解的存在性保證（與靜電泊松方程同構）** [▶ 41:57](https://youtu.be/1IJpcEr7qmk?t=2517)：
  上式在數學形式上與靜電學泊松方程式 $\nabla^2 V = -\frac{\rho}{\epsilon_0}$ 完全一模一樣（$\chi \leftrightarrow V$，$\nabla\cdot\vec{A} \leftrightarrow \frac{\rho}{\epsilon_0}$）！既已能由給定電荷密度解出靜電勢 $V$，同理必可由已知函數 $\nabla\cdot\vec{A}$ 解出 $\chi\left(\vec{r}\right)$，從而必能將任意 $\vec{A}$ 轉換為滿足 $\nabla\cdot\vec{A}' = 0$ 的新向量勢！

因此，**簡化後的靜磁學理論基礎第四種說法**為：
$$\nabla^2\vec{A} = -\mu_0\vec{J}, \qquad \nabla\cdot\vec{A} = 0, \qquad \vec{B} = \nabla\times\vec{A}$$

### 3.3 關鍵提醒：散度為零的 $\vec{A}$ 依然有「無窮多個」！

[▶ 48:24](https://youtu.be/1IJpcEr7qmk?t=2904) 即便已附加了 $\nabla\cdot\vec{A} = 0$ 條件，磁向量勢**依然不是唯一的**：
- 只要再疊加一個 $\nabla\chi$，而該純量場 $\chi\left(\vec{r}\right)$ 滿足**拉普拉斯方程式** $\nabla^2\chi = 0$（拉普拉斯方程式存在無窮多個非無聊解，使 $\nabla\chi$ 亦為非無聊的非常數向量場！），則新的 $\vec{A}' = \vec{A} + \nabla\chi$ 依然同時滿足：
  $$\nabla\times\vec{A}' = \vec{B} \quad \text{且} \quad \nabla\cdot\vec{A}' = \nabla\cdot\vec{A} + \nabla^2\chi = 0 + 0 = 0$$
- 故同時滿足 $\nabla\times\vec{A} = \vec{B}$ 與 $\nabla\cdot\vec{A} = 0$ 的磁向量勢仍有**無窮多個**！

---

## 本集重點小結

| 主題 | 核心公式 / 結論 | 關鍵要點 |
| :--- | :--- | :--- |
| 無散場曲面積分定理 | $\nabla\cdot\vec{V} = 0 \implies \int_S \vec{V}\cdot d\vec{a} = \int_{S'} \vec{V}\cdot d\vec{a}$（同邊界 $L$） | 安培定律之 $I_S$ 與磁通量 $\Phi_m$ 皆與曲面選取無關 |
| 說法四：磁向量勢 | $\vec{B} = \nabla\times\vec{A}$；$\nabla\left(\nabla\cdot\vec{A}\right) - \nabla^2\vec{A} = \mu_0\vec{J}$ | $\vec{B} = \nabla\times\vec{A}$ 在時變場亦成立；存在性證明見第 70 集 |
| 簡化為 $\nabla\cdot\vec{A} = 0$ | 解 $\nabla^2\chi = -\nabla\cdot\vec{A}$ 令 $\vec{A}' = \vec{A} + \nabla\chi \implies \nabla^2\vec{A}' = -\mu_0\vec{J}$ | 與靜電泊松方程同構故必有解；但加 $\nabla^2\chi = 0$ 解後仍有無窮多個！ |
