---
course: 電磁學（二）（中興大學物理系）
episode: 96
lecture: 電磁學（二）14-3（後半）例題四
date: 2021-06-04（YouTube 上傳日）
video: https://youtu.be/8mEYzWz8Yxw
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. Problem 6.18（p. 287）、Example 4.7（pp. 193–194）（PDF pp. 306, 212–213）
---

# 第 96 集 · 電磁學（二）14-3（後半）：例題四——最簡單介質球放在原本均勻的外加靜磁場中：H_total = −∇W、拉普拉斯方程、連接條件、與介電球的數學對照 [▶ 影片](https://youtu.be/8mEYzWz8Yxw)

← 上一集：[095（例題三）](095-example-3-uniformly-magnetized-sphere-laplace.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[097（靜磁學的平等性）](097-equality-in-magnetostatics.md) →

> **課程**：電磁學（二）（Electromagnetism II），國立中興大學物理學系 — 第 96 集
> **講者**：中興大學物理系教授（依第 52 集 `28:20` 與第 65 集 `55:00` 字幕推定為林立教授，待確認，見第 1 集）
> **來源**：YouTube 錄影逐字稿（8:35，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. Prob. 6.18、Ex. 4.7（SI 單位制）
> **標記說明**：
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：「例題四、例題三」→ 理題四／立体三、「半徑是」→ 半徑式、「靜磁場」→ 進磁場／镜子上／禁磁场、「各點」→ 个点、「介質」→ 戒指、「負梯度」→ 附提度／附体度、「旋度」→ 旋渡、「零」→ 雷、「Poisson」→ Poson、「偏微分」→ 偏为分、「取值」→ 取之、「軸對稱」→ 周对称、「外」→ Y（「$W_{\text{外}}$」→ WY）、「$\vec{B}_M$」→ BF（6:11 一處）／Bn（6:41）、「耐著性子」→ 耐着性识／耐着性词、「靜電位」→ 静电式、「$\epsilon_0$」→ YY0、「均勻磁化球」→ 均匀词画球。整集無靜音幻覺字幕。

> **例題四**：半徑 $R$ 的實心最簡單介質球，放在原本均勻的外加靜磁場 $\vec{B}_f = B_0\vec{e}_z$ 中被磁化，求空間各點的 $\vec{B}_{\text{total}}$（總的，不需線性拆解）。產生 $\vec{B}_f$ 的 $\vec{J}_f$「遠在天邊」，所以各點 $\vec{J}_f = \vec{0}$，$\nabla\times\vec{H}_{\text{total}} = \vec{0}$，$\vec{H}_{\text{total}}$ 變得和靜電場一樣，可寫成 $-\nabla W$。預期均勻磁化（「搞了半天又回到均勻磁化球」），內外 $\nabla\cdot\vec{M} = 0$，所以 $W$ 滿足**拉普拉斯方程**而非 Poisson 方程。連接條件：$W$ 連續（但 $\vec{H}$ 不是物理量，為什麼關心它不發散？老問題）；$B_\perp$ 連續：$\mu\left.\frac{\partial W_{\text{內}}}{\partial r}\right|_R = \mu_0\left.\frac{\partial W_{\text{外}}}{\partial r}\right|_R$。順便修正上一個黑板（例題三，第 095 集）一個邊界條件的寫法：偏微分要先取、再在界面上取值。軸對稱 $W\left(r, \theta\right)$，外部多一項 $-\frac{B_0}{\mu_0}r\cos\theta$，因為遠處 $\vec{B}_{\text{total}} \to \vec{B}_f$。求解很機械化，要耐著性子。核對：$\vec{B}_{\text{total}} - \vec{B}_f$ 應回到第 093 集均勻磁化球的 $\vec{B}_M$。另類解法：和介電球放在均勻電場中（Griffiths Ex. 4.7）有一對一的數學對照。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 題目與基本方程](#1-題目與基本方程)
- [2. 連接條件；修正例題三的寫法](#2-連接條件修正例題三的寫法)
- [3. 通解形式與求解](#3-通解形式與求解)
- [4. 另類解法：數學形式的對照](#4-另類解法數學形式的對照)
- [5. 一頁速查表](#5-一頁速查表)
- [6. 與後續集數的連結](#6-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本（Griffiths 4th Ed.） |
|---|---|---|
| 題目、$\vec{H} = -\nabla W$、拉普拉斯方程 | [▶ 00:00](https://youtu.be/8mEYzWz8Yxw?t=0) | Prob. 6.18（p. 287） |
| 連接條件、修正例題三 | [▶ 03:07](https://youtu.be/8mEYzWz8Yxw?t=187) | — |
| 通解、求解 | [▶ 04:38](https://youtu.be/8mEYzWz8Yxw?t=278) | — |
| 數學對照 | [▶ 06:41](https://youtu.be/8mEYzWz8Yxw?t=401) | Ex. 4.7（pp. 193–194） |

---

## 1. 題目與基本方程

[▶ 00:00](https://youtu.be/8mEYzWz8Yxw?t=0)

> **例題四**：半徑 $R$ 的正圓球體形狀的實心最簡單介質（線性、均勻、各向同性），放置在原本是均勻的外加靜磁場中（方向取為 $z$ 方向，外加的所以記為 $\vec{B}_f = B_0\vec{e}_z$）。它會被磁化，請計算被磁化以後空間各點的 $\vec{B}$。（[▶ 00:00](https://youtu.be/8mEYzWz8Yxw?t=0)、[▶ 00:30](https://youtu.be/8mEYzWz8Yxw?t=30)）

先認定要算的是 $\vec{B}_{\text{total}}$，又是總的，不需要線性拆解。介質球放進去被磁化以後，外面的靜磁場也都會改變（[▶ 00:30](https://youtu.be/8mEYzWz8Yxw?t=30)、[▶ 01:03](https://youtu.be/8mEYzWz8Yxw?t=63)）。

**$\vec{J}_f$ 在哪裡？**（[▶ 01:33](https://youtu.be/8mEYzWz8Yxw?t=93)、[▶ 02:03](https://youtu.be/8mEYzWz8Yxw?t=123)）$\vec{B}_f$ 總要被產生，產生它的是 $\vec{J}_f$。這個問題當然不切實際：一開始整個三維空間充滿均勻的外加靜磁場，所以 $\vec{J}_f$ **遠在天邊**。因此在各點上 $\vec{J}_f = \vec{0}$——「好妙」：

$$
\nabla\times\vec{H}_{\text{total}} = \vec{J}_f = \vec{0}\quad\Rightarrow\quad\vec{H}_{\text{total}} = -\nabla W
$$

$\vec{H}_{\text{total}}$ 變得和靜電場一樣，可以寫成某個純量場的負梯度（$W$：磁純量勢，第 093 集）。散度的式子 $\nabla\cdot\vec{H}_{\text{total}} = -\nabla\cdot\vec{M}$ 變成

$$
\nabla^2 W = \nabla\cdot\vec{M}
$$

**$\nabla\cdot\vec{M}$ 是多少？**（[▶ 02:37](https://youtu.be/8mEYzWz8Yxw?t=157)、[▶ 03:07](https://youtu.be/8mEYzWz8Yxw?t=187)）磁化的 $\vec{B}_f$ 是均勻的，介質又是最簡單的，所以**預期是均勻磁化**——「搞了半天又回到均勻磁化球，到時候又要對答案了，正確答案只有一個」。所以 $\vec{M}$ 的散度在內、外都是零（界面上先不管），$W$ 滿足的不是 Poisson 方程而是**拉普拉斯方程**：

$$
\nabla^2 W = 0\qquad\text{（球內、球外）}
$$

求解拉普拉斯方程的所有技巧都可以用上來。

---

## 2. 連接條件；修正例題三的寫法

[▶ 03:07](https://youtu.be/8mEYzWz8Yxw?t=187)

**第一個條件：$W$ 在界面上連續**（[▶ 03:07](https://youtu.be/8mEYzWz8Yxw?t=187)、[▶ 03:38](https://youtu.be/8mEYzWz8Yxw?t=218)）：還是老問題，和例題三一樣。為什麼 $W$ 要連續？$\vec{H}_{\text{total}} = -\nabla W$，$W$ 不連續的話，在不連續點上 $\vec{H}_{\text{total}}$ 會發散。「可是問題是 $\vec{H}_{\text{total}}$ 不是物理量，為什麼我這麼關心 $\vec{H}_{\text{total}}$ 不能發散呢？」

**第二個條件：$B_{\text{total}}$ 的垂直分量在界面上連續**（[▶ 03:38](https://youtu.be/8mEYzWz8Yxw?t=218)）：內部 $\vec{B}_{\text{total}} = \mu\vec{H}_{\text{total}} = -\mu\nabla W_{\text{內}}$，外部 $\vec{B}_{\text{total}} = -\mu_0\nabla W_{\text{外}}$，垂直分量就是 $r$ 分量：

$$
\mu\left.\frac{\partial W_{\text{內}}}{\partial r}\right|_{r = R} = \mu_0\left.\frac{\partial W_{\text{外}}}{\partial r}\right|_{r = R}
$$

> ⚠️ **修正例題三（第 095 集）的寫法**（[▶ 04:08](https://youtu.be/8mEYzWz8Yxw?t=248)、[▶ 04:38](https://youtu.be/8mEYzWz8Yxw?t=278)）：上一個黑板講例題三時，其中一個邊界條件的寫法不夠好、有點含混，要比照上式來辦理——**內部先取偏微分、再在界面上取值；外部先取偏微分、再在界面上取值**，這樣才夠清楚。

---

## 3. 通解形式與求解

[▶ 04:38](https://youtu.be/8mEYzWz8Yxw?t=278)

整個問題有軸對稱，所以 $W = W\left(r, \theta\right)$，內部、外部分別寫通解（[▶ 04:38](https://youtu.be/8mEYzWz8Yxw?t=278)–[▶ 05:40](https://youtu.be/8mEYzWz8Yxw?t=340)）。**外部為什麼多一項？** 遠在天邊的 $\mu_0\vec{H}_{\text{total}}$ 要等於遠在天邊的 $\vec{B}_{\text{total}}$，而遠在天邊的 $\vec{B}_{\text{total}}$ 應該還是原來的 $\vec{B}_f$：被磁化的球產生的 $\vec{B}_M$ 在遠處以夠快的速度掉到零。所以

$$
W_{\text{外}} \xrightarrow{r \to \infty} -\frac{B_0}{\mu_0}r\cos\theta = -\frac{B_0}{\mu_0}z
$$

（$-\nabla\left(-\frac{B_0}{\mu_0}z\right) = \frac{B_0}{\mu_0}\vec{e}_z$。）

**求解**（[▶ 05:40](https://youtu.be/8mEYzWz8Yxw?t=340)–[▶ 06:41](https://youtu.be/8mEYzWz8Yxw?t=401)）：這個例題也只是牽涉觀念，求解過程非常機械化，「要耐著性子一步一步地做，不耐著性子急躁地做容易做錯」。解出 $W_{\text{內}}$、$W_{\text{外}}$ → 取負梯度得 $\vec{H}_{\text{total}}$ 內外 → 內部乘 $\mu$、外部乘 $\mu_0$ 得 $\vec{B}_{\text{total}}$ 內外 → $\vec{B}_{\text{total}} - \vec{B}_f = \vec{B}_M$。**回去核對**：這個 $\vec{B}_M$ 有沒有回到今天第一節課（第 093 集）均勻磁化球的 $\vec{B}_M$。

> 以下**不是逐字稿內容**，是依上面的方程與連接條件推論的求解（字幕沒有念出中間步驟與結果）。令 $H_0 \equiv B_0/\mu_0$、$\mu_r = \mu/\mu_0$。
>
> **Step 1：通解**（Legendre 展開；內部在 $r = 0$ 有限，外部除了均勻場項之外在遠處要趨於零）：
> $$
> W_{\text{內}} = \sum_{l}A_l r^l P_l\left(\cos\theta\right),\qquad
> W_{\text{外}} = -H_0 r\cos\theta + \sum_{l}\frac{B_l}{r^{l+1}}P_l\left(\cos\theta\right)
> $$
>
> **Step 2：連接條件**（$W$ 連續、$\mu\,\partial_r W_{\text{內}} = \mu_0\,\partial_r W_{\text{外}}$ 在 $r = R$）。$l \neq 1$ 的項：$A_l R^l = B_l/R^{l+1}$ 且 $\mu_r l A_l R^{l-1} = -\left(l + 1\right)B_l/R^{l+2}$，只有零解（$l = 0$ 的常數不影響場）。$l = 1$：
> $$
> A_1 R = -H_0 R + \frac{B_1}{R^2},\qquad \mu_r A_1 = -H_0 - \frac{2B_1}{R^3}
> \quad\Rightarrow\quad A_1 = -\frac{3H_0}{\mu_r + 2},\quad B_1 = \frac{\mu_r - 1}{\mu_r + 2}H_0R^3
> $$
>
> **Step 3：場**。球內 $W_{\text{內}} = A_1 z$，
> $$
> \vec{H}_{\text{內}} = \frac{3}{\mu_r + 2}H_0\vec{e}_z,\qquad
> \vec{B}_{\text{內}} = \frac{3\mu_r}{\mu_r + 2}\vec{B}_0,\qquad
> \vec{M} = \chi_M\vec{H}_{\text{內}} = \frac{3\left(\mu_r - 1\right)}{\mu_r + 2}H_0\vec{e}_z
> $$
> 確實是均勻磁化。球外的 $\frac{B_1}{r^2}\cos\theta$ 項是位於球心、$\vec{m} = \frac{4}{3}\pi R^3\vec{M}$ 的磁偶極場。
>
> **Step 4：核對第 093 集**：$\vec{B}_{\text{內}} - \vec{B}_f = \frac{3\mu_r - \mu_r - 2}{\mu_r + 2}\vec{B}_0 = \frac{2\left(\mu_r - 1\right)}{\mu_r + 2}\vec{B}_0 = \frac{2}{3}\mu_0\vec{M}$，正是均勻磁化球內部的 $\vec{B}_M = \frac{2}{3}\mu_0\vec{M}$。

【課本補充】Griffiths Prob. 6.18（p. 287）：線性磁性材料的球放在原本均勻的磁場 $\vec{B}_0$ 中，求球內的新場（提示：見 Prob. 6.15 或 Prob. 4.23）。

---

## 4. 另類解法：數學形式的對照

[▶ 06:41](https://youtu.be/8mEYzWz8Yxw?t=401)

這個例題的數學方程式（包括連接條件在內），和靜電情況中「介電球放在原本均勻的外加靜電場中」那個例題，有數學形式上一對一的對應（[▶ 06:41](https://youtu.be/8mEYzWz8Yxw?t=401)–[▶ 07:42](https://youtu.be/8mEYzWz8Yxw?t=462)）：

| 靜電（介電球） | 靜磁（本例題） |
|---|---|
| 靜電位 $V$ | 磁純量勢 $W$ |
| $\epsilon_0$ | $\mu_0$ |
| $\epsilon$ | $\mu$ |
| 外加均勻靜電場 $E_0$ | $B_0/\mu_0$ |
| $\vec{E}_{\text{total}}$ | $\vec{H}_{\text{total}}$ |

所以把當初那個問題解出來的結果直接套公式套回來，得到 $\vec{H}_{\text{total}}$；內部乘 $\mu$ 得 $\vec{B}_{\text{total}}$ 內部，外部乘 $\mu_0$ 得 $\vec{B}_{\text{total}}$ 外部。正確答案只有一個，走這條路的話，也核對一下最後得出的 $\vec{B}_M$ 有沒有回到第 093 集均勻磁化球的外與內的 $\vec{B}_M$（[▶ 07:42](https://youtu.be/8mEYzWz8Yxw?t=462)、[▶ 08:13](https://youtu.be/8mEYzWz8Yxw?t=493)）。「今天上課上得有點晚，講到這裡。」

【課本補充】Griffiths Ex. 4.7（pp. 193–194）：均勻線性介電球放在原本均勻的電場 $\vec{E}_0$ 中，解拉普拉斯方程得球內 $\vec{E} = \frac{3}{\epsilon_r + 2}\vec{E}_0$（均勻）。依上表對照，正是 §3 推論的 $\vec{H}_{\text{內}} = \frac{3}{\mu_r + 2}\frac{\vec{B}_0}{\mu_0}$。

---

## 5. 一頁速查表

| 項目 | 結果 | 關鍵一步 |
|---|---|---|
| $\vec{J}_f$ | 遠在天邊，各點為零 | $\nabla\times\vec{H}_{\text{total}} = \vec{0}$ ⇒ $\vec{H}_{\text{total}} = -\nabla W$ |
| 方程 | $\nabla^2 W = 0$（內、外） | 預期均勻磁化：$\nabla\cdot\vec{M} = 0$ |
| 連接條件 | $W$ 連續；$\mu\,\partial_r W_{\text{內}}\big|_R = \mu_0\,\partial_r W_{\text{外}}\big|_R$ | 先偏微分、再在界面取值 |
| 遠處 | $W_{\text{外}} \to -\frac{B_0}{\mu_0}r\cos\theta$ | $\vec{B}_M$ 在遠處衰減 |
| 球內（推論） | $\vec{B}_{\text{內}} = \frac{3\mu_r}{\mu_r + 2}\vec{B}_0$，$\vec{M} = \frac{3\left(\mu_r - 1\right)}{\mu_r + 2}\frac{\vec{B}_0}{\mu_0}$ | 只有 $l = 1$ 項 |
| 核對 | $\vec{B}_{\text{total}} - \vec{B}_f$ = 均勻磁化球的 $\vec{B}_M$ | 內部 $\frac{2}{3}\mu_0\vec{M}$ |
| 另類解法 | 對照介電球（Ex. 4.7） | $V \leftrightarrow W$、$\epsilon \leftrightarrow \mu$、$E_0 \leftrightarrow B_0/\mu_0$ |

---

## 6. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 為什麼關心 $\vec{H}$ 不發散（老問題） | 例題三（第 095 集）、後續 |
| 靜電與靜磁的對照 | 第 097 集（靜磁學的平等性） |

---

## 附：本集一句話總結

> **最簡單介質球放在原本均勻的外加靜磁場中：傳導電流遠在天邊，$\vec{H}_{\text{total}} = -\nabla W$，均勻磁化使 $W$ 滿足拉普拉斯方程，配合 $W$ 連續、$\mu\,\partial_r W$ 連續與遠處 $W \to -\frac{B_0}{\mu_0}r\cos\theta$ 機械化求解，結果和介電球在均勻電場中的問題一一對照，$\vec{B}_{\text{total}} - \vec{B}_f$ 回到均勻磁化球的 $\vec{B}_M$。**

---

## ⚠️ 待確認清單

（本集無待確認項。講者姓名見第 001 集。）

---

*筆記依據中興大學物理系「電磁學（二）」14-3（後半）錄影逐字稿（whisper large-v3-turbo，8:35）與課本 Griffiths Introduction to Electrodynamics 4th Ed. Prob. 6.18、Ex. 4.7 整理。*
