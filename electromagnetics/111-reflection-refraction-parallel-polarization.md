---
course: 電磁學（三）（中興大學物理系）
episode: 111
lecture: 電磁學（三）4-2 電磁波在絕緣介質之交界面上的入反折射（再續）
date: 2021-10-22（YouTube 上傳日）
video: https://youtu.be/YDYm4EteKNw
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §9.3.3 Reflection and Transmission at Oblique Incidence（pp. 407–409，Eqs. 9.101–9.110，平行入射平面偏振之菲涅耳方程）與 Problem 9.15 一般斜入射推廣（p. 405）（PDF pp. 426–428, 424）
---

# 第 111 集 · 電磁學（三）4-2：電磁波在絕緣介質之交界面上的入反折射（再續）——$\vec{E} \perp \text{POI}$ 另兩條連接條件互洽檢驗、偏振不混雜一般斜入射證明、$\vec{E} \parallel \text{POI}$ 菲涅耳公式推導 [▶ 影片](https://youtu.be/YDYm4EteKNw)

← 上一集：[110（電磁波在絕緣介質之交界面上的入反折射（續））](110-reflection-refraction-perpendicular-polarization.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[112（電磁波在絕緣介質之交界面上的入反折射（續完））](112-fresnel-equations-brewster-angle-reflection-transmission.md) →

> **課程**：電磁學（三）（Electromagnetism III），國立中興大學物理學系 — 第 111 集
> **講者**：中興大學物理系教授（依第 52 集 `28:20`、第 65 集 `55:00`、第 102 集 `16:06` 與第 106 集 `35:25` 字幕推定為林立教授，待確認，見第 1 集）
> **來源**：YouTube 錄影逐字稿（57:16，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §9.3.3（SI 單位制）
> **標記說明**：
> - `【口頭】` 講者口頭補充與對照提醒
> - `【課本補充】` 與課本 Griffiths 符號約定（Fig. 9.15 正負號與 Prob. 9.15 推廣）對照
> - `⚠️ 逐字稿缺字` 字幕聽錯、掉字或靜音板書時段幻覺字幕；正文已依前後文與物理意義修正

> ⚠️ 逐字稿缺字與靜音幻覺字幕（整集通用）：本集有多段講者安靜板書時段產生 whisper 靜音幻覺字幕（`13:45–14:15`「醬油」、`15:20–19:15`、`24:50–29:23`、`34:37–35:05`、`40:10–41:42`、`44:18–47:40`、`49:30–51:06`、`52:00–54:04` 出現「中文字幕——YK」「中文字幕 李宗盛」「麵包」「鹽」「菜類」等），凡依上下文與課本補全之板書推導均已明確標示為推論。其餘聽錯：「互洽／自洽」→ 互插／互唱／复杂／自查／自殺、「垂直入射」→ 垂直固设、「偏振」→ 偏正／天正／圈证／编证、「額外成分（$\tilde{E}_{\text{反}}$ 戴眉毛）」→ 依凡眉毛／一推投反、「司乃耳定律」→ 思念而定律／Snear定律、「振幅比」→ 正负领／政府比／正伏比、「三角函數」→ 三小弹数、「$\vec{E}_{\text{入}}$」→ 一路／一乳／依入。

---

## 本集概要

1. **回答[第 110 集](110-reflection-refraction-perpendicular-polarization.md)遺留之兩大問題（針對 $\vec{E}_{\text{入}} \perp \text{POI}$）**：
   - **問題一（互洽檢驗）**：先前僅用兩條切向連接條件（$\vec{E}_\parallel, \vec{H}_\parallel$ 連續）即解出振幅比，回頭驗證另兩條法向連接條件（$B_\perp$ 連續與無自由面電荷下 $D_\perp$ 連續）——結果配合司乃耳定律皆自動成立，四條方程完全互洽！
   - **問題二（偏振不混雜之一般斜入射證明，推廣 Griffiths Prob. 9.15）**：不憑假設（「不是我說了算，老天爺說了算」），刻意假設反射波與折射波皆含有額外的平行 POI 偏振成分（記號加眉毛 $\tilde{E}_{\text{反}}, \tilde{E}_{\text{折}}$），算出對應磁場並代入 $\vec{E}_\parallel$ 的 $x$ 分量與 $\vec{H}_\parallel$ 的 $y$ 分量連接條件，聯立證得 $\tilde{E}_{\text{反}} = \tilde{E}_{\text{折}} = 0$！
2. **情況二：$\vec{E}_{\text{入}} \parallel \text{POI}$ 之菲涅耳振幅比公式**：
   - 此時磁場 $\vec{H}_{\text{入}}, \vec{H}_{\text{反}}, \vec{H}_{\text{折}}$ 皆垂直於 POI（沿 $+y$ 方向），**$\vec{E}$ 與 $\vec{H}$ 兩者的數學角色恰與情況一顛倒**！
   - 聯立 $\vec{H}_\parallel$ 連續（化為電場）與 $\vec{E}_\parallel$（$x$ 分量）連續兩式，求得一般情形與非磁性近似（$\mu_1 = \mu_2$）下的反射／折射振幅比（並將互洽檢驗與偏振不混雜證明留作學生習題）。

---

## 1. $\vec{E}_{\text{入}} \perp \text{POI}$ 遺留問題（一）：另兩條法向連接條件之互洽檢驗

[▶ 00:00](https://youtu.be/YDYm4EteKNw?t=0)

先前僅用兩條切向連接條件（$\vec{E}_\parallel$ 連續與 $\vec{H}_\parallel$ 連續）就解出 $\vec{E}_{\text{入}} \perp \text{POI}$ 的反射與折射振幅比；但四條連接條件皆源自麥克斯韋方程組，必須回頭驗證另兩條法向連接條件是否自動成立（互洽）：

1. **檢驗磁高斯法向連續（$B_{2\perp} = B_{1\perp}$）** [▶ 01:31](https://youtu.be/YDYm4EteKNw?t=91)：
   - 由幾何圖得 $B_{2\perp} = B_{\text{折}0}\sin\theta_2$、$B_{1\perp} = \left(B_{\text{入}0} + B_{\text{反}0}\right)\sin\theta_1$；
   - 代入 $B = \sqrt{\varepsilon\mu}\,E = \frac{n}{c}E$，欲檢驗之等式化為：
     $$n_2 E_{\text{折}0}\sin\theta_2 \;\stackrel{?}{=}\; n_1\left(E_{\text{入}0} + E_{\text{反}0}\right)\sin\theta_1$$
   - 由切向電場連續已有 $E_{\text{入}0} + E_{\text{反}0} = E_{\text{折}0}$，再代入司乃耳定律 $n_1\sin\theta_1 = n_2\sin\theta_2$，兩側完全相等——**互洽過關！**
2. **檢驗電高斯法向連續（$D_{2\perp} = D_{1\perp}$，界面無自由面電荷 $\sigma_f = 0$）** [▶ 04:22](https://youtu.be/YDYm4EteKNw?t=262)：
   - 因入射、反射與折射波之電場皆垂直於 POI（純沿 $y$ 軸），完全沒有垂直界面（$z$ 方向）的分量，故 $D_{2\perp} = 0 = D_{1\perp}$，平凡成立——**互洽過關！**

---

## 2. $\vec{E}_{\text{入}} \perp \text{POI}$ 遺留問題（二）：證明反射波與折射波必亦垂直於 POI

[▶ 05:57](https://youtu.be/YDYm4EteKNw?t=357)

【課本補充】Griffiths **Problem 9.15**（p. 405）僅要求證明較簡單的**垂直入射（$\theta_1 = \theta_2 = 0$）**特例；本集講者直接證明**任意斜入射角 $\theta_1$ 的一般情況**！

- **證明策略（假設存在額外平行 POI 偏振成分，證其係數恆為零）** [▶ 07:35](https://youtu.be/YDYm4EteKNw?t=455)：
  - 入射波僅有垂直 POI（$y$ 方向）之線偏振；
  - 假設反射波與折射波除了垂直 POI 成分外，各自還可能帶有落於 POI（$xz$ 平面）內、且仍滿足橫波條件（分別垂直於 $\vec{k}'$ 與 $\vec{k}''$）的額外線偏振振幅，以「加眉毛」記為 $\tilde{E}_{\text{反}}$ 與 $\tilde{E}_{\text{折}}$；
  - 由法拉第定律 $\vec{B}_0 = \frac{1}{\omega}\vec{k}\times\vec{E}_0$ 計算含額外成分後之 $\vec{B}_{\text{反}0}$ 與 $\vec{B}_{\text{折}0}$（推導中利用 $\sin^2\theta_1 + \cos^2\theta_1 = 1$ 簡化額外磁場恰好純沿 $y$ 軸；$\vec{B}_{\text{折}0}$ 留給學生比照計算）[▶ 11:17](https://youtu.be/YDYm4EteKNw?t=677)；
  - 代回兩條切向連接條件（注意界面為 $xy$ 平面，切向包含 **$x$ 分量與 $y$ 分量**！之前只用到 $\vec{E}_\parallel$ 的 $y$ 分量與 $\vec{H}_\parallel$ 的 $x$ 分量，現在檢視另兩個正交分量）[▶ 19:45](https://youtu.be/YDYm4EteKNw?t=1185)：
    - 由 $\vec{E}_\parallel$ 的 **$x$ 分量**連續（得第二式）與 $\vec{H}_\parallel$ 的 **$y$ 分量**連續（得第四式）；
    - 因兩式一正一負且對任意入射／折射角均成立，聯立立得唯一解：
      $$\tilde{E}_{\text{反}} = 0 \quad \text{且} \quad \tilde{E}_{\text{折}} = 0$$

> 以下**不是逐字稿逐字唸出的板書內容**（`15:20–19:15` 靜音板書段無語音字幕），是依逐字稿前後文與幾何向量關係補全之關鍵方程式：
> - 設額外平行 POI 成分使 $\vec{E}_{\text{反}0}^{\text{額外}} = \tilde{E}_{\text{反}}\left(-\cos\theta_1\,\vec{e}_x - \sin\theta_1\,\vec{e}_z\right)$、$\vec{E}_{\text{折}0}^{\text{額外}} = \tilde{E}_{\text{折}}\left(\cos\theta_2\,\vec{e}_x - \sin\theta_2\,\vec{e}_z\right)$，因 $\vec{k}' = k\left(\sin\theta_1\,\vec{e}_x - \cos\theta_1\,\vec{e}_z\right)$ 與 $\vec{k}'' = k''\left(\sin\theta_2\,\vec{e}_x + \cos\theta_2\,\vec{e}_z\right)$，外積後利用 $\sin^2\theta + \cos^2\theta = 1$ 得額外磁場純沿 $\vec{e}_y$：
>   $$\vec{H}_{\text{反}0}^{\text{額外}} = \sqrt{\frac{\varepsilon_1}{\mu_1}}\,\tilde{E}_{\text{反}}\,\vec{e}_y, \qquad \vec{H}_{\text{折}0}^{\text{額外}} = \sqrt{\frac{\varepsilon_2}{\mu_2}}\,\tilde{E}_{\text{折}}\,\vec{e}_y$$
> - 因入射波無 $E_x$ 亦無 $H_y$，代入 $E_{1x} = E_{2x}$（第二式）與 $H_{1y} = H_{2y}$（第四式）得齊次聯立方程：
>   $$\begin{cases} -\tilde{E}_{\text{反}}\cos\theta_1 = \tilde{E}_{\text{折}}\cos\theta_2 \\[6pt] \sqrt{\dfrac{\varepsilon_1}{\mu_1}}\,\tilde{E}_{\text{反}} = \sqrt{\dfrac{\varepsilon_2}{\mu_2}}\,\tilde{E}_{\text{折}} \end{cases}$$
>   因 $\cos\theta_1, \cos\theta_2 > 0$ 且 $\sqrt{\varepsilon/\mu} > 0$，方程係數行列式恆非零（一式異號、一式同號），故必有 $\tilde{E}_{\text{反}} = 0$ 且 $\tilde{E}_{\text{折}} = 0$！

---

## 3. 情況二：$\vec{E}_{\text{入}} \parallel \text{POI}$ 的菲涅耳振幅比公式

[▶ 29:23](https://youtu.be/YDYm4EteKNw?t=1763)

### 3.1 幾何特徵：$\vec{E}$ 與 $\vec{H}$ 角色對調

- 反射定律、司乃耳定律、同頻條件與共平面（POI）皆與偏振方向無關，直接沿用。
- 此時入射波電場 $\vec{E}_{\text{入}}$ 躺於 POI（$xz$ 平面）內且垂直於 $\vec{k}$，由右手系 $\left(\vec{k}, \vec{E}, \vec{H}\right)$ 知**磁輔助場 $\vec{H}_{\text{入}}$ 垂直於 POI（沿 $+y$ 軸指入黑板）**！
- **關鍵對照**：在情況一（$\vec{E} \perp \text{POI}$）中是 $\vec{E}$ 垂直 POI；在情況二（$\vec{E} \parallel \text{POI}$）中則是 $\vec{H}$ 垂直 POI——**數學上 $\vec{E}$ 與 $\vec{H}$ 的角色恰好顛倒！**
- 類比 §2 的證明（留作課後習題），可證反射波與折射波亦只含平行於 POI 之線偏振（若反射波方向與圖示反向，解出振幅比取負號即自動反映 $180^\circ$ 相位差）。

### 3.2 兩條切向連接條件與振幅比求解

[▶ 32:58](https://youtu.be/YDYm4EteKNw?t=1978), [▶ 41:42](https://youtu.be/YDYm4EteKNw?t=2502)

1. **第一式（由 $\vec{H}_\parallel$ 連續，界面無傳導面電流 $\vec{K}_f = \vec{0}$）**：磁場純沿 $+y$ 軸，自動全平行界面，代入 $H = \sqrt{\frac{\varepsilon}{\mu}}E$ 化為電場關係；
2. **第二式（由 $\vec{E}_\parallel$ 的 $x$ 分量連續）**：依圖示將三列波之電場投影至切向 $x$ 軸；
3. 兩式消去 $E_{\text{折}0}$ 先解出反射振幅比 $\frac{E_{\text{反}0}}{E_{\text{入}0}}$，再代回任一式解出折射振幅比 $\frac{E_{\text{折}0}}{E_{\text{入}0}}$；接著配合司乃耳定律變形，最後針對磁性相差不遠之絕緣介質代入 $\mu_1 = \mu_2$ 並運用三角函數化簡 [▶ 47:40](https://youtu.be/YDYm4EteKNw?t=2860)–[▶ 55:05](https://youtu.be/YDYm4EteKNw?t=3305)。

> 以下**不是逐字稿逐字唸出的板書內容**（`40:10–41:42`、`44:18–47:40`、`49:30–51:06`、`52:00–54:04` 靜音板書段無語音字幕），是依逐字稿結構、圖示約定（$\vec{H}_{\text{入}}, \vec{H}_{\text{反}}, \vec{H}_{\text{折}}$ 皆沿 $+y$ 指入黑板）與課本 Griffiths §9.3.3 補全的公式與化簡：
> - **聯立兩條切向方程**：
>   $$\begin{cases} H_{\text{入}0} + H_{\text{反}0} = H_{\text{折}0} \;\Longrightarrow\; \sqrt{\dfrac{\varepsilon_1}{\mu_1}}\left(E_{\text{入}0} + E_{\text{反}0}\right) = \sqrt{\dfrac{\varepsilon_2}{\mu_2}}\,E_{\text{折}0} & \text{（改寫後第一式）} \\[10pt] \left(E_{\text{入}0} - E_{\text{反}0}\right)\cos\theta_1 = E_{\text{折}0}\cos\theta_2 & \text{（第二式）} \end{cases}$$
> - **一般絕緣介質（$\mu_1, \mu_2$ 任意）之菲涅耳振幅比**：
>   $$\frac{E_{\text{反}0}}{E_{\text{入}0}} = \frac{\sqrt{\frac{\varepsilon_2}{\mu_2}}\cos\theta_1 - \sqrt{\frac{\varepsilon_1}{\mu_1}}\cos\theta_2}{\sqrt{\frac{\varepsilon_2}{\mu_2}}\cos\theta_1 + \sqrt{\frac{\varepsilon_1}{\mu_1}}\cos\theta_2} = \frac{\frac{\mu_1}{\mu_2}\sin 2\theta_1 - \sin 2\theta_2}{\frac{\mu_1}{\mu_2}\sin 2\theta_1 + \sin 2\theta_2}$$
>   $$\frac{E_{\text{折}0}}{E_{\text{入}0}} = \frac{2\sqrt{\frac{\varepsilon_1}{\mu_1}}\cos\theta_1}{\sqrt{\frac{\varepsilon_2}{\mu_2}}\cos\theta_1 + \sqrt{\frac{\varepsilon_1}{\mu_1}}\cos\theta_2} = \frac{2\sin\theta_2\cos\theta_1}{\frac{\mu_1}{\mu_2}\sin\theta_1\cos\theta_1 + \sin\theta_2\cos\theta_2}$$
>   （註：Griffiths Fig. 9.15 將 $\vec{E}_R$ 正方向取與此處相反，故課本 Eq. 9.109 的反射比與上式差一整體負號，詳見 Griffiths p. 409 註腳 15。）
> - **非磁性絕緣介質特例（$\mu_1 = \mu_2$，配司乃耳定律與和差化積三角恆等式）**：
>   $$\frac{E_{\text{反}0}}{E_{\text{入}0}} = \frac{\sin 2\theta_1 - \sin 2\theta_2}{\sin 2\theta_1 + \sin 2\theta_2} = \frac{\tan\left(\theta_1 - \theta_2\right)}{\tan\left(\theta_1 + \theta_2\right)}$$
>   $$\frac{E_{\text{折}0}}{E_{\text{入}0}} = \frac{2\sin\theta_2\cos\theta_1}{\sin\left(\theta_1 + \theta_2\right)\cos\left(\theta_1 - \theta_2\right)}$$

- **交給學生的兩項課後作業** [▶ 55:05](https://youtu.be/YDYm4EteKNw?t=3305)：比照情況一（§1 與 §2），自行完成情況二（$\vec{E}_{\text{入}} \parallel \text{POI}$）的（一）另兩條法向連接條件互洽檢驗，以及（二）反射與折射波必無垂直 POI 偏振成分之證明。

---

## ⚠️ 待確認清單

（本集無待確認項。講者姓名見第 001 集。）

---

*筆記依據中興大學物理系「電磁學（三）」4-2 錄影逐字稿（whisper large-v3-turbo，57:16）與課本 Griffiths Introduction to Electrodynamics 4th Ed. §9.3.3 整理。*
