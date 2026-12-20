---
course: 電磁學（二）（中興大學物理系）
episode: 89
lecture: 電磁學（二）13-2(前半) 磁輔助場
date: 2021-05-27（YouTube 上傳日）
video: https://youtu.be/zfVv6p53tls
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §6.3.1–§6.3.2（pp. 279–284，Eqs. 6.17–6.23）
---

# 第 89 集 · 電磁學（二）13-2(前半)：引入磁輔助場 $\vec{H}$、改頭換面的安培定律與亥姆霍茲定理警示 [▶ 影片](https://youtu.be/zfVv6p53tls)

← 上一集：[088（回答兩個老問題）](088-answering-two-old-questions.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[090（描述磁性的宏觀參數）](090-macroscopic-magnetic-parameters.md) →

> **課程**：電磁學（二）（Electromagnetism II），國立中興大學物理學系 — 第 89 集
> **講者**：中興大學物理系教授（依第 52 集 `28:20` 與第 65 集 `55:00` 字幕推定為林立教授，待確認，見第 1 集）
> **來源**：YouTube 錄影逐字稿（19:10，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §6.3.1–§6.3.2（SI 單位制）

---

## 本集概要

1. **總電流分解與引入磁輔助場 $\vec{H}$**：將總電流拆為實驗者可控之**傳導電流 $\vec{J}_f$**（自由電荷流動）與被磁化出之**磁化電流 $\vec{J}_M = \nabla\times\vec{M}$**（真空不會被磁化故 $\vec{M}=\vec{0}, \vec{J}_M=\vec{0}$）；為使方程式右側僅留可控項 $\vec{J}_f$，定義**磁輔助場** $\vec{H} \equiv \frac{1}{\mu_0}\vec{B} - \vec{M}$（堅決反對部分教科書將 $\vec{H}$ 譯為「磁場」！），將靜磁安培定律改頭換面為 $\nabla\times\vec{H} = \vec{J}_f$ 與積分形式 $\oint_L \vec{H}\cdot d\vec{\ell} = I_f$。
2. **嚴正警告：$\vec{H}$ 一般不能僅由 $\vec{J}_f$ 決定！（亥姆霍茲定理檢視）**：由純數學亥姆霍茲定理可知，向量場需同時具備旋度與散度資訊；因 $\nabla\cdot\vec{H} = -\nabla\cdot\vec{M}$ 一般**不為零**，$\vec{H}$ 同時受 $\vec{J}_f$ 與 $\nabla\cdot\vec{M}$ 約束（僅當特例 $\nabla\cdot\vec{M} = 0$ 時才單獨由 $\vec{J}_f$ 決定）。
3. **靜磁學理論基礎第二種說法的完整改寫與自洽性**：改寫後的方程組**不可丟掉第二條散度式**，須配對 $\nabla\cdot\vec{B} = 0$ 或 $\nabla\cdot\vec{H} = -\nabla\cdot\vec{M}$（絕不可誤寫為 $\nabla\cdot\vec{H} = 0$！），且 $\nabla\times\vec{H} = \vec{J}_f$ 自洽性要求 $\nabla\cdot\vec{J}_f = 0$（穩恒傳導電流）。

---

## 1. 引入磁輔助場 $\vec{H}$ 與「改頭換面的安培定律」

[▶ 00:00](https://youtu.be/zfVv6p53tls?t=0) 對應 Griffiths §6.3.1 Eqs. (6.17)–(6.20)（pp. 279–280）。

### 1.1 總電流拆解：傳導電流 $\vec{J}_f$ 與磁化電流 $\vec{J}_M$

從靜磁學安培定律出發（講者提醒 $\vec{B} = \vec{B}_{\mathrm{total}} = \vec{B}_{\text{外}} + \vec{B}_M$，且 $\vec{J} = \vec{J}_{\mathrm{total}}$）：
$$\nabla \times \vec{B} = \mu_0 \vec{J}_{\mathrm{total}} = \mu_0\left(\vec{J}_f + \vec{J}_M\right)$$
- **傳導電流（conduction current）$\vec{J}_f$**：角標 $f$ 來自自由電荷（free charge）之流動，但習慣上不稱「自由電流」而稱**傳導電流**——是實驗者事先可直接調控、擺弄與量測的電流。
- **磁化電流 $\vec{J}_M = \nabla\times\vec{M}$**：僅存在於被磁化的介質中（在真空中不會被磁化，處處 $\vec{M} = \vec{0}$、$\vec{J}_M = \vec{0}$，類比真空中 $\vec{P} = \vec{0}$、$\rho_b = 0$），事先無法直接控制。

### 1.2 定義磁輔助場 $\vec{H}$

[▶ 03:08](https://youtu.be/zfVv6p53tls?t=188) 為使偏微分方程式右側只保留實驗者容易調控的 $\vec{J}_f$，代入 $\vec{J}_M = \nabla\times\vec{M}$，將 $\mu_0$ 除至左側並將 $\nabla\times\vec{M}$ 移項合併：
$$\nabla \times \left(\frac{1}{\mu_0}\vec{B} - \vec{M}\right) = \vec{J}_f$$

定義**磁輔助場（auxiliary magnetic field）** $\vec{H}$：
$$\vec{H} \equiv \frac{1}{\mu_0}\vec{B} - \vec{M}$$

> **名詞正名（強烈提醒）** [▶ 04:40](https://youtu.be/zfVv6p53tls?t=280)：某些西方與中文教科書將 $\vec{H}$ 稱為「磁場（magnetic field）」，講者直呼那是「非常可怕的名詞、堅決不用」——真正的磁場永遠是 **$\vec{B}$**，而 **$\vec{H}$** 僅稱為**磁輔助場**！（呼應 Griffiths p. 282 註腳 7 援引 Sommerfeld 之警語。）

於是原本的靜磁安培定律被「改頭換面」寫成（內含物理資訊與原式一模一樣，不多也不少）：
- **微分形式**：$\nabla \times \vec{H} = \vec{J}_f$
- **積分形式**（由純數學的旋度定理／斯托克斯定理直接轉換，無關物理）[▶ 07:51](https://youtu.be/zfVv6p53tls?t=471)：
  $$\oint_L \vec{H}\cdot d\vec{\ell} = \int_S \vec{J}_f\cdot d\vec{a} = I_f$$
  等式右側僅餘可控之傳導線電流 $I_f$，實務操作較為便利。

---

## 2. 嚴正警告：$\vec{H}$ 一般不由 $\vec{J}_f$ 單獨決定！

[▶ 09:26](https://youtu.be/zfVv6p53tls?t=566) 對應 Griffiths §6.3.2（*A Deceptive Parallel*，pp. 283–284）。

### 2.1 以亥姆霍茲定理對比 $\vec{B}$ 與 $\vec{H}$

1. **為何真空中 $\vec{B}$ 由 $\vec{J}$ 單獨決定？**
   不只是因為 $\nabla\times\vec{B} = \mu_0\vec{J}$，更因為同時擁有 **$\nabla\cdot\vec{B} = 0$**，使亥姆霍茲定理中的散度項消失，僅餘旋度項導出畢奧—沙伐定律！
2. **磁輔助場 $\vec{H}$ 的散度一般不為零！** [▶ 12:07](https://youtu.be/zfVv6p53tls?t=727)
   亥姆霍茲定理是純數學定理，只要 $\vec{H}$ 在無窮遠衰減夠快，即便它只是輔助場亦必受其約束。由定義取散度：
   $$\nabla\cdot\vec{H} = \frac{1}{\mu_0}\underbrace{\left(\nabla\cdot\vec{B}\right)}_{0} - \nabla\cdot\vec{M} = -\nabla\cdot\vec{M}$$
   沒有任何道理保證 $\nabla\cdot\vec{M} = 0$！因此亥姆霍茲定理給出（負負得正）：
   $$\vec{H}\left(\vec{r}\right) = \frac{1}{4\pi}\nabla\int \frac{\nabla'\cdot\vec{M}\left(\vec{r}'\right)}{\mathscr{r}}\,d^3 r' + \frac{1}{4\pi}\nabla\times\int \frac{\vec{J}_f\left(\vec{r}'\right)}{\mathscr{r}}\,d^3 r'$$
   - **結論**：$\vec{H}$ 一般同時受 $\vec{J}_f$ 與 $\nabla\cdot\vec{M}$ 約束；唯有在特殊情況滿足 $\nabla\cdot\vec{M} = 0$ 時，才可宣稱 $\vec{H}$ 僅由 $\vec{J}_f$ 決定！（與第四章 $\nabla\times\vec{D} = \nabla\times\vec{P} \neq \vec{0}$ 完全對偶！）

### 2.2 靜磁學理論基礎第二種說法之完整改寫與自洽性

[▶ 15:16](https://youtu.be/zfVv6p53tls?t=916) 引入 $\vec{H}$ 後，靜磁學理論基礎第二種說法**絕不可只寫 $\nabla\times\vec{H} = \vec{J}_f$ 而丟掉第二式**，完整表述有兩種正確寫法（絕不可誤寫成 $\nabla\cdot\vec{H} = 0$！）：
$$\begin{cases} \nabla\times\vec{H} = \vec{J}_f \\ \nabla\cdot\vec{B} = 0 \end{cases} \qquad \text{或} \qquad \begin{cases} \nabla\times\vec{H} = \vec{J}_f \\ \nabla\cdot\vec{H} = -\nabla\cdot\vec{M} \end{cases}$$

- **自洽性條件** [▶ 17:16](https://youtu.be/zfVv6p53tls?t=1036)：對 $\nabla\times\vec{H} = \vec{J}_f$ 兩邊取散度得 $0 = \nabla\cdot\vec{J}_f$，故靜磁學中傳導電流 $\vec{J}_f$ 本身必須是**穩恒電流**（若為非穩恒電流，則須進入時變場並補上馬克士威修正項）。

---

## 本集重點小結

| 主題 | 核心公式 / 結論 | 關鍵要點 |
| :--- | :--- | :--- |
| 磁輔助場定義 | $\vec{H} \equiv \frac{1}{\mu_0}\vec{B} - \vec{M}$ | 堅稱「磁輔助場」（非「磁場」）；$\vec{J}_{\mathrm{total}} = \vec{J}_f + \vec{J}_M$ |
| 改頭換面安培定律 | $\nabla\times\vec{H} = \vec{J}_f$；$\oint_L \vec{H}\cdot d\vec{\ell} = I_f$ | 右側僅餘實驗可控之傳導電流 $\vec{J}_f$，物理資訊與原式等價 |
| 散度與亥姆霍茲警示 | $\nabla\cdot\vec{H} = -\nabla\cdot\vec{M}$（一般 $\neq 0$） | $\vec{H}$ 不僅由 $\vec{J}_f$ 決定，亦受 $\nabla\cdot\vec{M}$ 約束；不可漏寫第二式 |
