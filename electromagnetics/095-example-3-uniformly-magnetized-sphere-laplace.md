---
course: 電磁學（二）（中興大學物理系）
episode: 95
lecture: 電磁學（二）14-3（前半）例題三
date: 2021-06-04（YouTube 上傳日）
video: https://youtu.be/wWtU_H8NNnw
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §6.3.3 Problem 6.15（p. 284，PDF p. 303）與 §3.3.2 球座標分離變數法（Eq. 3.65）
---

# 第 95 集 · 電磁學（二）14-3（前半）：例題三——以磁純量勢 $W$ 與分離變數法重解均勻磁化球 [▶ 影片](https://youtu.be/wWtU_H8NNnw)

← 上一集：[094（例題一和例題二）](094-examples-1-and-2.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[096（例題四）](096-example-4.md) →

> **課程**：電磁學（二）（Electromagnetism II），國立中興大學物理學系 — 第 95 集
> **講者**：中興大學物理系教授（依第 52 集 `28:20` 與第 65 集 `55:00` 字幕推定為林立教授，待確認，見第 1 集）
> **來源**：YouTube 錄影逐字稿（07:12，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §6.3.3 Problem 6.15（SI 單位制）
> **標記說明**：
> - `【口頭】` 講者課堂提問與思考題
> - `【課本補充】` 對應 Griffiths 習題與上學期第三章分離變數法
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；正文已依上下文與物理意義修正

> ⚠️ 逐字稿缺字（整集通用）：「均勻磁化球」→ 均匀词画球、「$\vec{B}_M$」→ B案／Bm、「線性拆解」→ 线性拆解（正確）、「磁化」→ 词画、「$\nabla\times\vec{H}_M$」→ curl m／Crowm Hm、「負梯度」→ 附梯度、「帕松方程」→ 普松方程、「$\phi$」→ P、「勒讓德多項式」→ 勒让德多项式／二让德多像是、「$W$ 本身連續」→ W本身联系、「括號」→ 关号、「例題四」→ 地体室。

---

## 本集概要

本集示範第六章**例題三**（對應課本 Griffiths **Problem 6.15**，p. 284）：回到[第 093 集](093-uniformly-magnetized-sphere.md)的**均勻磁化球**問題，改用「線性拆解 $\to$ 磁純量勢 $W$ $\to$ 球座標分離變數法求解拉普拉斯方程」另一條完全獨立的途徑求 $\vec{B}_M$，驗證「正確答案只有一個」。講者並拋出兩道耐人尋味的思考題：（一）$\vec{H}_M$ 並非真實物理量，為何仍能要求它不可發散、進而推出 $W$ 連續？（二）求解過程僅用了三條邊界條件中的（1）與（3），所得解答是否自動滿足（2）$H_{M,\parallel}$ 連續？

---

## 1. 題設與拉普拉斯方程的建立

[▶ 00:00](https://youtu.be/wWtU_H8NNnw?t=0)

- **問題敘述**：針對半徑為 $R$ 的均勻磁化球，利用分離變數法求解磁純量勢 $W$ 所滿足的**拉普拉斯方程**（Laplace's equation），進而求出球內與球外的磁化靜磁場 $\vec{B}_M$。
- **線性拆解**：題目要求的是磁化部分 $\vec{B}_M$，故須先依[第 093 集 §4](093-uniformly-magnetized-sphere.md)在紙上或腦中作線性拆解，單獨挑出磁化部分（下標 $M$）來分析。
- **座標選取與 $\vec{M}$ 之散度** [▶ 01:02](https://youtu.be/wWtU_H8NNnw?t=62)：
  - 原點取於球心，$+z$ 軸沿常向量 $\vec{M}$ 方向：球內（$r < R$）為常向量 $\vec{M} = M\vec{e}_z$，球外（$r > R$）為真空 $\vec{M} = \vec{0}$。
  - 無論在球內或球外，皆有 $\nabla\cdot\vec{M} = 0$。
- **引入磁純量勢 $W$** [▶ 01:33](https://youtu.be/wWtU_H8NNnw?t=93)：
  - 磁化輔助場恆滿足無旋條件 $\nabla\times\vec{H}_M = \vec{0}$，故必存在磁純量勢 $W\left(\vec{r}\right)$ 使
    $$\vec{H}_M = -\nabla W$$
  - 又因 $\nabla\cdot\vec{H}_M = -\nabla\cdot\vec{M} = 0$（球內與球外均成立），故 $W$ 在球內、球外所滿足的**不是帕松方程，而是拉普拉斯方程**：
    $$\nabla^2 W = 0 \qquad \left(r < R \text{ 與 } r > R\right)$$
  - （講者笑稱：本課程沒教怎麼直接解一般帕松方程，上學期第三章舉了大量例題演練的正是用分離變數法解拉普拉斯方程！）

---

## 2. 軸對稱一般解與界面連接條件

[▶ 02:35](https://youtu.be/wWtU_H8NNnw?t=155)

### 2.1 球座標軸對稱一般解

因系統對 $z$ 軸具軸對稱性，$W\left(r, \theta, \phi\right) = W\left(r, \theta\right)$ 與方位角 $\phi$ 無關。由上學期球座標分離變數法一般解（Griffiths Eq. 3.65），剔除發散項：
- **球內（$r < R$）**：$r = 0$ 處不得發散，故 $B_\ell$ 系列全數為零；
- **球外（$r > R$）**：$r \to \infty$ 處不得發散，故 $A_\ell$ 系列全數為零。

$$W_{\text{內}}\left(r, \theta\right) = \sum_{\ell=0}^\infty A_\ell r^\ell P_\ell\left(\cos\theta\right), \qquad W_{\text{外}}\left(r, \theta\right) = \sum_{\ell=0}^\infty \frac{B_\ell}{r^{\ell+1}} P_\ell\left(\cos\theta\right)$$

### 2.2 球面 $r = R$ 上的三條界面連接條件

[▶ 03:05](https://youtu.be/wWtU_H8NNnw?t=185)

1. **條件一（$W$ 本身連續）**：
   $$W_{\text{內}}\left(R, \theta\right) = W_{\text{外}}\left(R, \theta\right)$$
   - 【口頭】**課堂思考題一** [▶ 03:05](https://youtu.be/wWtU_H8NNnw?t=185)：若照靜電勢的論證說「因 $\vec{H}_M = -\nabla W$ 不能發散，故 $W$ 連續」，講者立刻反問：**慢著！物理量不能發散，但誰說 $\vec{H}_M$ 不能發散？$\vec{H}_M$ 又不是物理量！** 請大家回去思考為何仍能斷言 $\vec{H}_M$ 不得發散。（提示：檢視 $\vec{B}_M = \mu_0\left(\vec{H}_M + \vec{M}\right)$。）
2. **條件二（$\vec{H}_{M,\parallel}$ 連續）**：來自 $\nabla\times\vec{H}_M = \vec{0}$ 之積分形式巧妙應用於界面上。
3. **條件三（$B_{M,\perp}$ 連續）**：即 $H_{M,\perp} + M_\perp$ 跨界面連續 [▶ 03:35](https://youtu.be/wWtU_H8NNnw?t=215)：
   - 球外真空 $\vec{M}_{\text{外}} = \vec{0}$；球內於球面 $r = R$ 處法向分量為 $M_{\text{內},\perp} = \vec{M}\cdot\vec{e}_r = M\cos\theta$。
   - 代入 $H_{M,\perp} = -\frac{\partial W}{\partial r}$，條件三化為（註：講者於[第 096 集](096-example-4.md) `04:08` 特別修正此處板書寫法，提醒務必寫成「先取偏微分、再於界面 $r = R$ 取值」，即下列形式，不可寫得含混）：
     $$-\left.\frac{\partial W_{\text{外}}}{\partial r}\right|_{r=R} + \left.\frac{\partial W_{\text{內}}}{\partial r}\right|_{r=R} = M\cos\theta$$

---

## 3. 係數求解與結果驗證

[▶ 04:36](https://youtu.be/wWtU_H8NNnw?t=276)

- 講者指出，中間展開與比對係數純屬上學期第三章已反覆演練的代數計算（「沒有秘訣，耐著性子做就會做出來」），為節省課堂時間直接說明核心步驟與結果：
  1. 利用**勒讓德多項式（Legendre polynomials）$P_\ell\left(\cos\theta\right)$ 彼此線性獨立**（事實上更強，兩兩正交，但此處僅需用到線性獨立即可），由條件一與條件三逐項比對對應係數；
  2. 特別是將所得關係代回後，連 $A_0$ 也一併解得為零，最後僅剩 $\ell = 1$ 項存活；
  3. 解出 $W_{\text{內}}, W_{\text{外}}$ 後，先取負梯度得 $\vec{H}_M = -\nabla W$，再由關係式求 $\vec{B}_M$：
     - **球外（真空，$\vec{M} = \vec{0}$）**：$\vec{B}_{M,\text{外}} = \mu_0\vec{H}_{M,\text{外}}$；
     - **球內（介質）**：$\vec{B}_{M,\text{內}} = \mu_0\left(\vec{H}_{M,\text{內}} + \vec{M}\right)$。
  4. 所得球內外 $\vec{B}_M$ 與[第 093 集](093-uniformly-magnetized-sphere.md)套用例題十一所得答案完全一致！

> 以下**不是逐字稿內容**，是依逐字稿步驟與課本 Griffiths Problem 6.15 補全的代數推導：
> 1. **由條件一（$r = R$ 處 $W_{\text{內}} = W_{\text{外}}$）**：
>    $$\sum_{\ell=0}^\infty A_\ell R^\ell P_\ell\left(\cos\theta\right) = \sum_{\ell=0}^\infty \frac{B_\ell}{R^{\ell+1}} P_\ell\left(\cos\theta\right) \implies B_\ell = A_\ell R^{2\ell+1} \quad \left(\ell = 0, 1, 2, \dots\right)$$
> 2. **由條件三（法向導數跳變 $= M\cos\theta = M P_1\left(\cos\theta\right)$）**：
>    $$\sum_{\ell=0}^\infty \left[\ell A_\ell R^{\ell-1} + \left(\ell + 1\right)\frac{B_\ell}{R^{\ell+2}}\right] P_\ell\left(\cos\theta\right) = M P_1\left(\cos\theta\right)$$
>    代入 $B_\ell = A_\ell R^{2\ell+1}$，左式係數化簡為 $\left(2\ell + 1\right) A_\ell R^{\ell-1}$：
>    - 對 $\ell = 0$：$1\cdot A_0 R^{-1} = 0 \implies A_0 = 0,\; B_0 = 0$（注意對 $\ell = 0$，球內導數為 $0$，但球外 $-\frac{\partial}{\partial r}\left(\frac{B_0}{r}\right) = \frac{B_0}{R^2}$ 非零，故逼使 $B_0 = 0$、進而 $A_0 = 0$）；
>    - 對 $\ell \ge 2$：$\left(2\ell + 1\right) A_\ell R^{\ell-1} = 0 \implies A_\ell = B_\ell = 0$；
>    - 對 $\ell = 1$：$3 A_1 = M \implies A_1 = \frac{1}{3}M,\; B_1 = \frac{1}{3}M R^3$。
> 3. **磁純量勢 $W$ 與輔助場 $\vec{H}_M$**：
>    $$W_{\text{內}}\left(r, \theta\right) = \frac{1}{3}M r\cos\theta = \frac{1}{3}M z, \qquad W_{\text{外}}\left(r, \theta\right) = \frac{M R^3}{3 r^2}\cos\theta$$
>    $$\vec{H}_{M,\text{內}} = -\nabla W_{\text{內}} = -\frac{1}{3}M\vec{e}_z = -\frac{1}{3}\vec{M}$$
>    $$\vec{H}_{M,\text{外}} = -\nabla W_{\text{外}} = \frac{M R^3}{3 r^3}\left(2\cos\theta\,\vec{e}_r + \sin\theta\,\vec{e}_\theta\right) = \frac{1}{4\pi r^3}\left[3\left(\vec{m}\cdot\vec{e}_r\right)\vec{e}_r - \vec{m}\right]$$
> 4. **磁化靜磁場 $\vec{B}_M$**（其中 $\vec{m} = \frac{4}{3}\pi R^3\vec{M}$）：
>    $$\vec{B}_{M,\text{內}} = \mu_0\left(\vec{H}_{M,\text{內}} + \vec{M}\right) = \mu_0\left(-\frac{1}{3}\vec{M} + \vec{M}\right) = \frac{2}{3}\mu_0\vec{M}$$
>    $$\vec{B}_{M,\text{外}} = \mu_0\vec{H}_{M,\text{外}} = \frac{\mu_0}{4\pi r^3}\left[3\left(\vec{m}\cdot\vec{e}_r\right)\vec{e}_r - \vec{m}\right]$$

- 【口頭】**課堂思考題二（老問題再問一次）** [▶ 06:09](https://youtu.be/wWtU_H8NNnw?t=369)：
  - 黑板上原本列出三條界面連接條件（1. $W$ 連續；2. $\vec{H}_{M,\parallel}$ 連續；3. $B_{M,\perp}$ 連續），求解過程中**根本沒用到條件 2** 就把解求出來了！
  - 請大家回頭驗證：所求出的解到底有沒有滿足條件 2？（以及為什麼條件 1 其實已經蘊含了條件 2！）

---

## ⚠️ 待確認清單

（本集無待確認項。講者姓名見第 001 集。）

---

*筆記依據中興大學物理系「電磁學（二）」14-3（前半）錄影逐字稿（whisper large-v3-turbo，07:12）與課本 Griffiths Introduction to Electrodynamics 4th Ed. §6.3.3 Problem 6.15 整理。*
