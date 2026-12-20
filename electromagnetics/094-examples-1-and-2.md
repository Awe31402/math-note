---
course: 電磁學（二）（中興大學物理系）
episode: 94
lecture: 電磁學（二）14-2 例題一和例題二
date: 2021-06-04（YouTube 上傳日）
video: https://youtu.be/mEE_lA-14xs
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. Example 6.2（pp. 280–281）、Example 6.3（p. 286）、§6.4.1；指定習題 Probs. 6.7–6.10、6.12、6.13、6.21、6.25、6.27（PDF pp. 299–300, 305）
---

# 第 94 集 · 電磁學（二）14-2：例題一和例題二——最簡單介質中先解 H_total：實心圓柱導線、填充介質的無限長螺線管，指定第六章習題 [▶ 影片](https://youtu.be/mEE_lA-14xs)

← 上一集：[093（均勻磁化球）](093-uniformly-magnetized-sphere.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[095（例題三）](095-example-3-uniformly-magnetized-sphere-laplace.md) →

> **課程**：電磁學（二）（Electromagnetism II），國立中興大學物理學系 — 第 94 集
> **講者**：中興大學物理系教授（依第 52 集 `28:20` 與第 65 集 `55:00` 字幕推定為林立教授，待確認，見第 1 集）
> **來源**：YouTube 錄影逐字稿（11:38，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §6.3–6.4（SI 單位制）
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：「半徑是」→ 半徑式、「無限長」→ 無線／无线长、「實心」→ 十心／实行、「改稱」→ 去称、「電流強度」→ 电流长度、「軸對稱」→ 援助对称、「絕緣介質」→ 觉院界值、「$\epsilon$」→ Y（「$\epsilon$ 會有虛部」→ Y会有虚部）、「靜磁學的一個例題」→ 进词学的一个立体、「傳導電流」→ 反导电流／三道电流、「畢奧—沙伐定律」→ BioSava、「磁化強度向量」→ 词画强度向量、「所滿足」→ 缩满足、「順磁、反磁」→ 顺词、反词、「各向同性」→ 各项通性／各相同性、「穩恆」→ 稳横、「外」→ Y（「$\vec{H}_{\text{外}}$」→ Htotal内跟Y）、「體電流」→ 起电流、「自洽性」→ 自下性、「太丟臉」→ 太丢了、「靜磁場」→ 进词上、「$\vec{B}_{\text{total}}$」→ B抽抽、「frozen in」→ Flozen in、「Due to M」→ Due to air（10:19 一處）。整集無靜音幻覺字幕。

> 兩個簡單例題，都是**最簡單的介質**（線性、均勻、各向同性），題目要的都是 $\vec{B}_{\text{total}}$，所以不需要線性拆解（第 093 集）。關鍵：最簡單介質內外 $\nabla\cdot\vec{H}_{\text{total}} = 0$、$\nabla\times\vec{H}_{\text{total}} = \vec{J}_f$，散度確定了，**$\vec{H}_{\text{total}}$ 只由傳導電流決定**，求解過程完全比照求靜磁場：對稱性＋畢奧—沙伐定律判斷函數形式與方向，再代 $\oint\vec{H}\cdot d\vec{l} = I_f$。**例題一**：半徑 $R$ 的無限長實心圓柱導線，均勻帶傳導電流 $I$——導線是導體也可以，因為只影響電的部分。**例題二**：無限長理想螺線管填充最簡單的介質；外部 $\vec{M} = \vec{0}$ 是起碼的自洽檢驗；內部沒有磁化體電流、只有磁化面電流，反磁時 $\vec{K}_M$ 與 $I_f$ 反向。兩題都留習題：檢查界面連接條件。最後指定第六章習題，並強調先分辨題目要 $\vec{B}_{\text{total}}$ 還是 $\vec{B}_M$——Probs. 6.7、6.8 說「due to $\vec{M}$」，比課本別處的「frozen-in」好太多。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 例題一：實心圓柱導線](#1-例題一實心圓柱導線)
- [2. 例題二：填充介質的無限長螺線管](#2-例題二填充介質的無限長螺線管)
- [3. 指定習題：先分辨 B_total 還是 B_M](#3-指定習題先分辨-b_total-還是-b_m)
- [4. 一頁速查表](#4-一頁速查表)
- [5. 與後續集數的連結](#5-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本（Griffiths 4th Ed.） |
|---|---|---|
| 例題一：實心圓柱導線 | [▶ 00:00](https://youtu.be/mEE_lA-14xs?t=0) | Ex. 6.2（pp. 280–281） |
| 例題二：填充介質的螺線管 | [▶ 05:43](https://youtu.be/mEE_lA-14xs?t=343) | Ex. 6.3（p. 286） |
| 指定習題 | [▶ 08:48](https://youtu.be/mEE_lA-14xs?t=528) | Probs. 6.7–6.27 |

---

## 1. 例題一：實心圓柱導線

[▶ 00:00](https://youtu.be/mEE_lA-14xs?t=0)

> **例題一**：橫截面是半徑 $R$ 的正圓的無限長圓柱形實心導線，沿軸線方向（以後稱為 $z$ 軸）均勻帶有傳導電流，電流強度 $I$（當然是 $I_f$）。假設導線是最簡單的介質（線性、均勻、各向同性），計算導線內外的靜磁場。（[▶ 00:00](https://youtu.be/mEE_lA-14xs?t=0)、[▶ 00:30](https://youtu.be/mEE_lA-14xs?t=30)）

**先確認要算什麼**（[▶ 01:02](https://youtu.be/mEE_lA-14xs?t=62)）：是 $\vec{B}_{\text{total}}$，總的部分，所以**不需要做線性拆解**。整個問題有軸對稱，又是最簡單的介質：

$$
\vec{B}_{\text{total}} = \begin{cases}\mu\vec{H}_{\text{total}}, & \text{導線內部}\\ \mu_0\vec{H}_{\text{total}}, & \text{外部（真空）}\end{cases}
$$

【口頭】**導體也可以**（[▶ 01:32](https://youtu.be/mEE_lA-14xs?t=92)、[▶ 02:02](https://youtu.be/mEE_lA-14xs?t=122)）：前面強調過我們講的是**絕緣**介質。現在這是導體——實心導線裡通穩恆電流，那是做實驗的人加上去的，還是 $I_f$。導體會有什麼問題？$\epsilon$ 會有虛部，不過那是電的部分。現在講的是靜磁學的例題，磁的部分沒受影響，所以磁的部分允許這個介質是導體，但假設是最簡單的介質。

**$\vec{H}_{\text{total}}$ 的散度與旋度**（[▶ 02:35](https://youtu.be/mEE_lA-14xs?t=155)–[▶ 03:36](https://youtu.be/mEE_lA-14xs?t=216)）：

$$
\nabla\cdot\vec{H}_{\text{total}} = 0\ \ \text{（內、外）},\qquad \nabla\times\vec{H}_{\text{total}} = \vec{J}_f
$$

「在界面上會怎麼樣？$\vec{H}_{\text{total}}$ 在界面上的散度也等於零嗎？想想看。」散度確定了，所以可以放心大膽地講：先解 $\vec{H}_{\text{total}}$，它**只由傳導電流 $\vec{J}_f$ 決定**，求解過程完全比照求靜磁場來辦理。

> 以下**不是逐字稿內容**，是依第 090 集推論的：最簡單介質內部 $\vec{B}_{\text{total}} = \mu\vec{H}_{\text{total}}$，$\mu$ 是常數，所以 $\nabla\cdot\vec{H}_{\text{total}} = \frac{1}{\mu}\nabla\cdot\vec{B}_{\text{total}} = 0$；外部是真空，$\vec{M} = \vec{0}$，同理。界面上 $\mu$ 從 $\mu$ 跳到 $\mu_0$，$H_\perp$ 一般不連續（第 092 集：$H_\perp + M_\perp$ 連續），所以界面上 $\nabla\cdot\vec{H}_{\text{total}}$ 一般不為零（有面散度）——這正是老師「想想看」的問題。

**求解**（[▶ 03:36](https://youtu.be/mEE_lA-14xs?t=216)–[▶ 04:38](https://youtu.be/mEE_lA-14xs?t=278)）：先用對稱性和畢奧—沙伐定律判斷 $\vec{H}$ 的函數形式與方向（$\vec{H}_{\text{total}} = H\left(s\right)\vec{e}_\phi$，散度為零沒問題），再代 $\vec{H}_{\text{total}}$ 滿足的方程的積分形式

$$
\oint_L\vec{H}_{\text{total}}\cdot d\vec{l} = I_{f,\text{enc}}
$$

數學形式和靜磁學安培定律的積分形式幾乎一樣，只差一個 $\mu_0$，而且右邊不是 $I_{\text{total}}$ 而是 $I_f$。解出 $\vec{H}_{\text{total}}$ 內與外，$\vec{B}_{\text{total}}$ 就出來了。

> 以下**不是逐字稿內容**，是依上述步驟推論的結果（板書結果字幕未念出；與 Griffiths Ex. 6.2 一致）：取半徑 $s$ 的圓形迴路，
> $$
> \vec{H}_{\text{total}} = \begin{cases}\dfrac{Is}{2\pi R^2}\vec{e}_\phi, & s < R\\[2mm] \dfrac{I}{2\pi s}\vec{e}_\phi, & s > R\end{cases}\qquad
> \vec{B}_{\text{total}} = \begin{cases}\dfrac{\mu Is}{2\pi R^2}\vec{e}_\phi, & s < R\\[2mm] \dfrac{\mu_0 I}{2\pi s}\vec{e}_\phi, & s > R\end{cases}
> $$

**磁化強度**（[▶ 04:38](https://youtu.be/mEE_lA-14xs?t=278)）：代 $\vec{B}_{\text{total}} = \mu_0\left(\vec{H}_{\text{total}} + \vec{M}\right)$，$\vec{B}$、$\vec{H}$ 都有了就能找出 $\vec{M}$；看一下順磁、反磁時 $\vec{M}$ 的方向會怎樣。

> 以下**不是逐字稿內容**，是推論的：內部 $\vec{M} = \chi_M\vec{H}_{\text{total}} = \frac{\chi_M Is}{2\pi R^2}\vec{e}_\phi$，外部 $\vec{M} = \vec{0}$。順磁（$\chi_M > 0$）$\vec{M}$ 沿 $+\vec{e}_\phi$，反磁沿 $-\vec{e}_\phi$。

**習題**（[▶ 05:08](https://youtu.be/mEE_lA-14xs?t=308)）：留一個小尾巴——檢查得到的 $\vec{B}$ 與 $\vec{H}$ 在界面上有沒有滿足應該滿足的連接條件（第 092 集）。

【課本補充】Griffiths Ex. 6.2（pp. 280–281）：銅是弱反磁性，磁偶極會排成和場相反，導致導線內有和 $I$ 反平行的束縛電流、表面有和 $I$ 平行的束縛電流（Fig. 6.20）；但不必知道它們多大，用 $\oint\vec{H}\cdot d\vec{l} = I_{f,\text{enc}}$ 就能直接求 $\vec{H}$。

---

## 2. 例題二：填充介質的無限長螺線管

[▶ 05:43](https://youtu.be/mEE_lA-14xs?t=343)

> **例題二**：無限長理想螺線管，管內填充最簡單的介質（線性、均勻、各向同性）。線圈通穩恆電流 $I$（又是 $I_f$，做實驗的人通的），每單位長度繞 $n$ 圈。計算管內的 $\vec{B}_{\text{total}}$（其實也可以把管外一起算）。（[▶ 05:43](https://youtu.be/mEE_lA-14xs?t=343)、[▶ 06:13](https://youtu.be/mEE_lA-14xs?t=373)）

又是總的，不需要線性拆解。整個問題有圓柱對稱，取圓柱座標；最簡單介質，$\vec{B}_{\text{total}}$ 與 $\vec{H}_{\text{total}}$ 成比例，$\vec{H}_{\text{total}}$ 散度為零。「我們就不囉嗦了」，馬上得出 $\vec{H}_{\text{total}}$ 內與外，代入得 $\vec{B}_{\text{total}}$ 內與外（[▶ 06:47](https://youtu.be/mEE_lA-14xs?t=407)）。

> 以下**不是逐字稿內容**，是依第 075 集螺線管的解法推論的結果（與 Griffiths Ex. 6.3 一致）：
> $$
> \vec{H}_{\text{total}} = \begin{cases}nI\vec{e}_z, & \text{管內}\\ \vec{0}, & \text{管外}\end{cases}\qquad
> \vec{B}_{\text{total}} = \begin{cases}\mu nI\vec{e}_z = \mu_0\left(1 + \chi_M\right)nI\vec{e}_z, & \text{管內}\\ \vec{0}, & \text{管外}\end{cases}
> $$

**解出 $\vec{M}$ 與自洽檢驗**（[▶ 07:17](https://youtu.be/mEE_lA-14xs?t=437)）：代 $\vec{M} = \frac{\vec{B}_{\text{total}}}{\mu_0} - \vec{H}_{\text{total}}$。外部是真空，如果算出外部 $\vec{M} \neq \vec{0}$，一定什麼地方搞錯。算出來是零，很合理——「最起碼的自洽性檢驗，這個弄錯就太丟臉了」。

**磁化電流**（[▶ 07:47](https://youtu.be/mEE_lA-14xs?t=467)）：內部 $\vec{M}$ 均勻，所以**沒有磁化體電流，只有磁化面電流** $\vec{K}_M$。如果填充的介質是反磁，$\vec{K}_M$ 是負的，方向和 $I_f$ 反向。

> 以下**不是逐字稿內容**，是推論的：管內 $\vec{M} = \chi_M nI\vec{e}_z$，$\vec{J}_M = \nabla\times\vec{M} = \vec{0}$；表面（$\vec{n} = \vec{e}_s$）$\vec{K}_M = \vec{M}\times\vec{e}_s = \chi_M nI\vec{e}_\phi$，和線圈電流同向繞（順磁）或反向繞（反磁，$\chi_M < 0$）。

**習題**（[▶ 08:18](https://youtu.be/mEE_lA-14xs?t=498)）：「地方不夠了，所以那句話沒有寫」——一樣留給大家：檢查算出來的 $\vec{B}_{\text{total}}$、$\vec{H}_{\text{total}}$ 的垂直分量、平行分量，有沒有滿足界面上的連接條件。

---

## 3. 指定習題：先分辨 B_total 還是 B_M

[▶ 08:48](https://youtu.be/mEE_lA-14xs?t=528)

**課本第六章習題**：第 7、8、9、10、12、13、21、25、27 題（[▶ 08:48](https://youtu.be/mEE_lA-14xs?t=528)）。

**做第 7 到 13 題時**（[▶ 08:48](https://youtu.be/mEE_lA-14xs?t=528)–[▶ 10:51](https://youtu.be/mEE_lA-14xs?t=651)）：一開始要懂得分辨，題目要你算的 $\vec{B}$ 到底是 $\vec{B}_{\text{total}}$ 還是 $\vec{B}_M$——先在觀念上分辨清楚，才能做計算。

- 例：第 7、8 題的敘述都很清楚，要你算 magnetic field **due to $\vec{M}$**（由 $\vec{M}$ 產生的靜磁場），顯然是 $\vec{B}_M$、不是 $\vec{B}_{\text{total}}$。所以要做線性拆解，看被磁化的那一部分。第 9、10、12、13 題大家自己去分辨。
- 【口頭】「課本這樣的敘述就是一個正確的敘述，比課本在其他地方講 **frozen-in** 要好太多。」due to $\vec{M}$ 並沒有說磁化被凍結住，只是要你在 $\vec{B}_{\text{total}}$ 裡找出 due to $\vec{M}$ 的那一部分，就是 $\vec{B}_M$（對 frozen-in 的批評見第 093 集 §4.1）。

【課本補充】Griffiths Prob. 6.7：無限長圓柱帶平行軸的均勻磁化 $\vec{M}$，求圓柱內外的磁場（due to $\vec{M}$）；Prob. 6.8：$\vec{M} = ks^2\vec{e}_\phi$，求 due to $\vec{M}$ 的磁場。Prob. 6.9、6.12 則用「frozen-in」磁化的說法。

**為什麼簡單**（[▶ 10:51](https://youtu.be/mEE_lA-14xs?t=651)、[▶ 11:21](https://youtu.be/mEE_lA-14xs?t=681)）：遇到的介質即便是導體，也都是最簡單的介質，所以 $\vec{H}_{\text{total}}$ 散度為零，求解 $\vec{H}_{\text{total}}$ 非常方便容易。

---

## 4. 一頁速查表

| 項目 | 結果 | 關鍵一步 |
|---|---|---|
| 策略 | 先解 $\vec{H}_{\text{total}}$，再 $\vec{B} = \mu\vec{H}$（內）、$\mu_0\vec{H}$（外） | 最簡單介質：$\nabla\cdot\vec{H} = 0$、$\nabla\times\vec{H} = \vec{J}_f$ |
| 例題一 | $H = \frac{Is}{2\pi R^2}$（內）、$\frac{I}{2\pi s}$（外），沿 $\vec{e}_\phi$（推論） | $\oint\vec{H}\cdot d\vec{l} = I_{f,\text{enc}}$ |
| 導體 | 磁的部分可以 | 導體只影響電的部分（$\epsilon$ 有虛部） |
| 例題二 | 管內 $\vec{H} = nI\vec{e}_z$、$\vec{B} = \mu nI\vec{e}_z$；管外 $\vec{0}$（推論） | 外部 $\vec{M} = \vec{0}$ 是自洽檢驗 |
| 磁化電流 | 只有 $\vec{K}_M$；反磁時與 $I_f$ 反向 | $\vec{M}$ 均勻 ⇒ $\vec{J}_M = \vec{0}$ |
| 習題 | Ch. 6：7、8、9、10、12、13、21、25、27 | 先分辨 $\vec{B}_{\text{total}}$ 還是 $\vec{B}_M$ |

---

## 5. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 例題三（磁純量勢 $W$） | 第 095 集 |
| 例題四（介質球放在均勻外場中） | 第 096 集 |

---

## 附：本集一句話總結

> **最簡單介質中 $\nabla\cdot\vec{H}_{\text{total}} = 0$、$\nabla\times\vec{H}_{\text{total}} = \vec{J}_f$，所以 $\vec{H}_{\text{total}}$ 只由傳導電流決定，可比照靜磁場用對稱性與 $\oint\vec{H}\cdot d\vec{l} = I_f$ 求出，再乘 $\mu$ 或 $\mu_0$ 得 $\vec{B}_{\text{total}}$；做題前先分辨題目要的是 $\vec{B}_{\text{total}}$ 還是 $\vec{B}_M$。**

---

## ⚠️ 待確認清單

（本集無待確認項。講者姓名見第 001 集。）

---

*筆記依據中興大學物理系「電磁學（二）」14-2 錄影逐字稿（whisper large-v3-turbo，11:38）與課本 Griffiths Introduction to Electrodynamics 4th Ed. §6.3–6.4 整理。*
