---
course: 電磁學（三）（中興大學物理系）
episode: 150
lecture: 電磁學（三）17-2 運動的點電荷的電場
date: 2022-01-24（YouTube 上傳日）
video: https://youtu.be/5qdUFTuaFH0
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §10.3.2（pp. 456–459，Eqs. 10.53–10.69）（PDF pp. 475–478）
---

# 第 150 集 · 電磁學（三）17-2：運動的點電荷的電場——Liénard–Wiechert 勢的簡寫、$\vec{E} = -\left(\text{①} + \text{②}\right)$ 的分工、$\nabla\left(\vec{\mathscr{R}}\cdot\vec{v}\right)$ 的四項與連鎖律、$\nabla t_r$ 的恆等式、純量勢的梯度；量綱分析抓出漏掉的 $c$ [▶ 影片](https://youtu.be/5qdUFTuaFH0)

← 上一集：[149（運動的點電荷的電磁勢）](149-moving-point-charge-potentials.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[151（運動的點電荷的電場（續））](151-moving-point-charge-electric-field-2.md) →

> **課程**：電磁學（三）（Electromagnetism III），國立中興大學物理學系 — 第 150 集
> **講者**：中興大學物理系教授（依第 52 集 `28:20`、第 65 集 `55:00`、第 102 集 `16:06`、第 106 集 `35:25` 與第 112 集 `46:37` 字幕推定為林立教授，待確認，見第 1 集）
> **來源**：YouTube 錄影逐字稿（50:17，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §10.3.2（SI 單位制）
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：**本集大半是板書推導，靜音時段很多**——`03:37` 句尾至 `05:08`、`06:10` 句尾至 `07:36`、`08:06` 句尾至 `10:02`、`11:05` 句尾至 `13:27`（「はい／这一复」）、`14:59` 句尾至 `16:24`、`21:29` 句尾至 `23:47`、`24:18` 句尾至 `25:42`、`26:43` 句尾至 `28:08`、`28:38` 句尾至 `31:07`（「以上で終わります／不舒服」）、`32:07` 句尾至 `34:07`、`39:44` 句尾至 `41:39`（「三分钟」）、`42:09` 句尾至 `43:54`（「只是优秀 有点发展 看看 金光 加油…」）、`44:26` 句尾至 `48:35`（「厨房／就可以了一下」）。字幕只念出「這一項、那一項」，板書公式依推導脈絡與 Griffiths §10.3.2（講者的推導與課本逐步相同）補出並標明。其餘：「三維」→ 三位；「變數變換」→ 变数变幻；「Jacobian」→ Yakobin；「純量勢」→ 纯量式／纯亮式；「向量勢」→ 向亮式／向量是；「草寫的 $\mathscr{R}$」→ 曹写的R／操写的r／朝写的R；「推導」→ 吹道；「梯度」→ 提度／T度／踢住／17度／梯住；「$\nabla t_r$」→ gradient tr／TR17度／T2持T度；「電磁學一」→ 电词学1；「$\vec{\mathscr{R}}\cdot\nabla$」→ R dot 道三角算符；「向右作用」→ 项右作用；「向量」→ 项量／相量；「連鎖律」→ 连锁率；「點電荷」→ 点电盒；「旋度」→ 旋渡／齿旋度；「亦然」→ 依然；「外積」→ 外积分序（「外積順序」）；「量綱」→ 量刚；「大括號」→ 大瓜号／花瓜虎；「恆等式」→ 横等式；「一番處理」→ 一分处理；「這一票」→ 这一票子；「表達式」→ 表达是；「電場」→ 电厂；「負號」→ 符号／复号；「偏微」→ 偏尾；「微分」→ 为分；「平方」→ P方。另：`16:24` 字幕出現攝影同學的名字，依規定不寫入筆記。

> 上一集（第 149 集）用 Jacobian 做完 δ 函數積分，得到 Lorenz 規範中運動點電荷的 Liénard–Wiechert 勢。本集先簡寫：$\phi = \frac{qc}{4\pi\epsilon_0\left(\mathscr{R}c - \vec{\mathscr{R}}\cdot\vec{v}\right)}$，$\vec{A} = \frac{\vec{v}}{c^2}\phi$（「聰明一點」）。然後確切計算電場：$\vec{E} = -\left(\text{①} + \text{②}\right)$，① $= \nabla\phi$、② $= \partial_t\vec{A}$；磁場記為 ③。① 分子分母各乘 $c$ 後只需 $\nabla\left(\mathscr{R}c - \vec{\mathscr{R}}\cdot\vec{v}\right)$：①-1 $= \nabla\left(\mathscr{R}c\right) = -c^2\nabla t_r$；①-2 $= \nabla\left(\vec{\mathscr{R}}\cdot\vec{v}\right)$ 用電磁學（一）的乘積公式拆成四項，每項都是**連鎖律**——場點座標只藏在 $t_r$ 裡——合起來 $= \vec{v} + \left(\vec{\mathscr{R}}\cdot\vec{a} - v^2\right)\nabla t_r$（講者途中自我更正一處 $\vec{\mathscr{R}}$ 應為 $\vec{v}$，「在學生抓包之前發現了」；又用**量綱分析**發現 ①-1 漏了一個 $c$）。①-3 $= \nabla t_r$ 由 $-c\nabla t_r = \nabla\mathscr{R}$ 的恆等式解出：$\nabla t_r = -\frac{\vec{\mathscr{R}}}{\mathscr{R}c - \vec{\mathscr{R}}\cdot\vec{v}}$。於是純量勢的梯度出來了，「表達式死長」。最後開始 ②：$\partial_t\vec{A}$ 拆成 ②-1、②-2，提醒 $\frac{d\vec{v}\left(t_r\right)}{dt}$ 是對 $t$ 不是對 $t_r$ 微分——下節課接著算。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 勢的簡寫與分工](#1-勢的簡寫與分工)
- [2. ①-1：∇(𝓡c)](#2-1𝓡c)
- [3. ①-2：∇(𝓡·v) 的四項](#3-2𝓡v-的四項)
- [4. ①-3：∇tᵣ](#4-3tᵣ)
- [5. 純量勢的梯度](#5-純量勢的梯度)
- [6. ②：∂A/∂t 的開頭](#6-at-的開頭)
- [7. 一頁速查表](#7-一頁速查表)
- [8. 與後續集數的連結](#8-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本（Griffiths 4th Ed.） |
|---|---|---|
| 簡寫、分工 | [▶ 00:00](https://youtu.be/5qdUFTuaFH0?t=0) | Eqs. 10.53–10.56（p. 456） |
| ①-1、①-2 | [▶ 01:32](https://youtu.be/5qdUFTuaFH0?t=92) | Eqs. 10.57–10.65（pp. 456–457） |
| 量綱抓錯 | [▶ 25:42](https://youtu.be/5qdUFTuaFH0?t=1542) | — |
| ①-3：$\nabla t_r$ | [▶ 28:08](https://youtu.be/5qdUFTuaFH0?t=1688) | Eqs. 10.67–10.68（p. 458） |
| $\nabla\phi$ | [▶ 41:39](https://youtu.be/5qdUFTuaFH0?t=2499) | Eq. 10.69（p. 458） |
| ② 開頭 | [▶ 48:35](https://youtu.be/5qdUFTuaFH0?t=2915) | Eq. 10.70 前（p. 458） |

---

## 1. 勢的簡寫與分工

[▶ 00:00](https://youtu.be/5qdUFTuaFH0?t=0)

**簡寫**（[▶ 00:00](https://youtu.be/5qdUFTuaFH0?t=0)–[▶ 01:01](https://youtu.be/5qdUFTuaFH0?t=61)）：上節課把三維 δ 函數變數變換的 Jacobian 因子算出來，得到 Lorenz 規範中三維運動點電荷的純量勢與向量勢。純量勢那樣寫有點麻煩，以後用草寫的 $\mathscr{R}$ 簡寫——沒做任何改變，只是簡寫：

$$
\vec{\mathscr{R}} = \vec{r} - \vec{w}\left(t_r\right),\qquad \vec{v} = \dot{\vec{w}}\left(t_r\right),\qquad \left|\vec{r} - \vec{w}\left(t_r\right)\right| = c\left(t - t_r\right)
$$

$$
\phi\left(\vec{r}, t\right) = \frac{1}{4\pi\epsilon_0}\frac{qc}{\mathscr{R}c - \vec{\mathscr{R}}\cdot\vec{v}},\qquad \vec{A}\left(\vec{r}, t\right) = \frac{\vec{v}}{c^2}\phi\left(\vec{r}, t\right)
$$

向量勢「聰明一點」，直接寫成 $\phi$ 的倍數。

**分工**（[▶ 01:01](https://youtu.be/5qdUFTuaFH0?t=61)–[▶ 01:32](https://youtu.be/5qdUFTuaFH0?t=92)）：推導過程冗長，先編號：

$$
\vec{E} = -\nabla\phi - \frac{\partial\vec{A}}{\partial t} \equiv -\left(\text{①} + \text{②}\right),\qquad \vec{B} = \nabla\times\vec{A} \equiv \text{③}
$$

---

## 2. ①-1：∇(𝓡c)

[▶ 01:32](https://youtu.be/5qdUFTuaFH0?t=92)

**Step 1：乘 $c$**（[▶ 01:32](https://youtu.be/5qdUFTuaFH0?t=92)–[▶ 02:35](https://youtu.be/5qdUFTuaFH0?t=155)）：分子分母各乘 $c$（上面的簡寫已乘過），把 $c$ 乘進 $\mathscr{R}$。取梯度，先得 $-\frac{1}{\left(\cdots\right)^2}$，再對分母取梯度：

$$
\text{①} = \nabla\phi = \frac{qc}{4\pi\epsilon_0}\frac{-1}{\left(\mathscr{R}c - \vec{\mathscr{R}}\cdot\vec{v}\right)^2}\left[\nabla\left(\mathscr{R}c\right) - \nabla\left(\vec{\mathscr{R}}\cdot\vec{v}\right)\right]
$$

前一項叫 ①-1、後一項叫 ①-2。

**Step 2：①-1**（[▶ 02:35](https://youtu.be/5qdUFTuaFH0?t=155)–[▶ 03:07](https://youtu.be/5qdUFTuaFH0?t=187)）：代 $\mathscr{R} = c\left(t - t_r\right)$——草寫的 $\mathscr{R}$ 裡有 $t_r$：

$$
\nabla\mathscr{R} = -c\nabla t_r\qquad\Longrightarrow\qquad \text{①-1} = \nabla\left(\mathscr{R}c\right) = -c^2\nabla t_r
$$

（講者提醒直接寫 $\nabla t_r$，不要加括號，加了反而讓學生搞混。）

**量綱抓錯**（[▶ 25:42](https://youtu.be/5qdUFTuaFH0?t=1542)–[▶ 26:43](https://youtu.be/5qdUFTuaFH0?t=1603)）：後來整理時，講者發現自己寫 ①-1 時只寫了 $-c\nabla t_r$，漏了一個 $c$——「我剛才覺得這個地方量綱不對，所以一定有什麼地方有錯」。

【口頭】再次提醒：計算過程複雜時，至少先用量綱的觀念做一個初步檢查。

---

## 3. ①-2：∇(𝓡·v) 的四項

[▶ 03:07](https://youtu.be/5qdUFTuaFH0?t=187)

電磁學（一）一開始講數學工具時的乘積公式，得到四項，所以 ①-2 比較討厭：

$$
\nabla\left(\vec{\mathscr{R}}\cdot\vec{v}\right) = \left(\vec{\mathscr{R}}\cdot\nabla\right)\vec{v} + \left(\vec{v}\cdot\nabla\right)\vec{\mathscr{R}} + \vec{\mathscr{R}}\times\left(\nabla\times\vec{v}\right) + \vec{v}\times\left(\nabla\times\vec{\mathscr{R}}\right)
$$

**共同技巧**：場點座標 $x, y, z$ 只透過 $t_r$ 進入 $\vec{v}\left(t_r\right)$、$\vec{w}\left(t_r\right)$，所以一律用連鎖律 $\frac{\partial}{\partial x} = \frac{\partial t_r}{\partial x}\frac{d}{dt_r}$。$\nabla t_r$ 先擺著，最後再算（①-3）。

**第一項**（[▶ 05:08](https://youtu.be/5qdUFTuaFH0?t=308)–[▶ 06:10](https://youtu.be/5qdUFTuaFH0?t=370)）：把 $\vec{\mathscr{R}}\cdot\nabla$ 寫開，作用在 $\vec{v}$ 上，連鎖律：

$$
\left(\vec{\mathscr{R}}\cdot\nabla\right)\vec{v} = \left(\vec{\mathscr{R}}\cdot\nabla t_r\right)\frac{d\vec{v}}{dt_r} = \vec{a}\left(\vec{\mathscr{R}}\cdot\nabla t_r\right)
$$

$\vec{v}$ 再對時間微分一次就是加速度 $\vec{a}$——點電荷可能相對慣性系做加速運動。

**第二項**（[▶ 07:36](https://youtu.be/5qdUFTuaFH0?t=456)–[▶ 08:06](https://youtu.be/5qdUFTuaFH0?t=486)）：$\vec{v}\cdot\nabla$ 向右作用在 $\vec{\mathscr{R}} = \vec{r} - \vec{w}\left(t_r\right)$ 上，先作用在 $\vec{r}$、再減掉作用在 $\vec{w}$（連鎖律）：

$$
\left(\vec{v}\cdot\nabla\right)\vec{\mathscr{R}} = \vec{v} - \vec{v}\left(\vec{v}\cdot\nabla t_r\right)
$$

**自我更正**（[▶ 16:24](https://youtu.be/5qdUFTuaFH0?t=984)–[▶ 17:25](https://youtu.be/5qdUFTuaFH0?t=1045)）：講者請攝影同學把鏡頭移過來：第二項用連鎖律時，「這個怎麼會是草寫的 $\mathscr{R}$ 呢？應該是 $\vec{v}$ 嘛」，用紅筆重寫。「還好，我又先發現，在學生抓包之前發現了。」上式是更正後的版本。

**第三項**（[▶ 10:02](https://youtu.be/5qdUFTuaFH0?t=602)–[▶ 11:05](https://youtu.be/5qdUFTuaFH0?t=665)）：先看 $\nabla\times\vec{v}$，示範 $x$ 分量（$y$、$z$ 依然）：

$$
\left(\nabla\times\vec{v}\right)_x = \frac{\partial v_z}{\partial y} - \frac{\partial v_y}{\partial z} = \frac{\partial t_r}{\partial y}a_z - \frac{\partial t_r}{\partial z}a_y
\quad\Longrightarrow\quad \nabla\times\vec{v} = \nabla t_r\times\vec{a} = -\vec{a}\times\nabla t_r
$$

**第四項**（[▶ 13:27](https://youtu.be/5qdUFTuaFH0?t=807)–[▶ 14:29](https://youtu.be/5qdUFTuaFH0?t=869)）：$\nabla\times\vec{\mathscr{R}} = \nabla\times\vec{r} - \nabla\times\vec{w}$，而 $\nabla\times\vec{r} = 0$。剩下的同樣示範 $x$ 分量（講者先把 $w_z$、$w_y$ 寫反，當場更正）：

$$
\nabla\times\vec{w} = \nabla t_r\times\vec{v} = -\vec{v}\times\nabla t_r\qquad\Longrightarrow\qquad \nabla\times\vec{\mathscr{R}} = \vec{v}\times\nabla t_r
$$

**合併**（[▶ 17:56](https://youtu.be/5qdUFTuaFH0?t=1076)–[▶ 21:29](https://youtu.be/5qdUFTuaFH0?t=1289)）：把第四項的外積順序顛倒、消掉負號；第三、四項用 BAC-CAB 寫開（$\vec{v}\cdot\vec{v} = v^2$）：

$$
\vec{\mathscr{R}}\times\left(-\vec{a}\times\nabla t_r\right) = -\vec{a}\left(\vec{\mathscr{R}}\cdot\nabla t_r\right) + \nabla t_r\left(\vec{\mathscr{R}}\cdot\vec{a}\right)
$$

$$
\vec{v}\times\left(\vec{v}\times\nabla t_r\right) = \vec{v}\left(\vec{v}\cdot\nabla t_r\right) - v^2\nabla t_r
$$

仔細看：$\vec{a}\left(\vec{\mathscr{R}}\cdot\nabla t_r\right)$ 與第一項消掉；$\vec{v}\left(\vec{v}\cdot\nabla t_r\right)$ 與第二項的負項消掉。剩下 $\vec{v}$，其餘有共同因子 $\nabla t_r$，拉到最右邊：

$$
\text{①-2} = \nabla\left(\vec{\mathscr{R}}\cdot\vec{v}\right) = \vec{v} + \left(\vec{\mathscr{R}}\cdot\vec{a} - v^2\right)\nabla t_r
$$

「為什麼說暫時這個樣子？因為 $\nabla t_r$ 是誰，待會還要處理。」

> 以下**不是逐字稿內容**：第 3 節各式板書字幕都沒有念出，依講者口述的每一步與 Griffiths Eqs. 10.58–10.65 補出。

---

## 4. ①-3：∇tᵣ

[▶ 28:08](https://youtu.be/5qdUFTuaFH0?t=1688)

**先合併 ①**（[▶ 23:47](https://youtu.be/5qdUFTuaFH0?t=1427)–[▶ 28:08](https://youtu.be/5qdUFTuaFH0?t=1688)）：① 的大括號是 ①-1 減 ①-2，兩個負號；含 $\nabla t_r$ 的項合併（已補回漏掉的 $c$）：

$$
\text{①} = \frac{qc}{4\pi\epsilon_0}\frac{1}{\left(\mathscr{R}c - \vec{\mathscr{R}}\cdot\vec{v}\right)^2}\left[\vec{v} + \left(c^2 - v^2 + \vec{\mathscr{R}}\cdot\vec{a}\right)\nabla t_r\right]
$$

但還沒處理完——$\nabla t_r$ 叫做 ①-3，要把它找出來。

**Step 1：恆等式的左邊**（[▶ 31:07](https://youtu.be/5qdUFTuaFH0?t=1867)–[▶ 32:07](https://youtu.be/5qdUFTuaFH0?t=1927)）：由 $\mathscr{R} = c\left(t - t_r\right)$ 知 $-c\nabla t_r = \nabla\mathscr{R}$。而 $\mathscr{R} = \left(\vec{\mathscr{R}}\cdot\vec{\mathscr{R}}\right)^{1/2}$，取梯度先微下來 $\frac{1}{2\mathscr{R}}$，再套乘積公式（現在兩個向量都是 $\vec{\mathscr{R}}$，得兩倍）：

$$
-c\nabla t_r = \nabla\mathscr{R} = \frac{1}{2\mathscr{R}}\nabla\left(\vec{\mathscr{R}}\cdot\vec{\mathscr{R}}\right) = \frac{1}{\mathscr{R}}\left[\left(\vec{\mathscr{R}}\cdot\nabla\right)\vec{\mathscr{R}} + \vec{\mathscr{R}}\times\left(\nabla\times\vec{\mathscr{R}}\right)\right]
$$

**Step 2：兩項**（[▶ 34:07](https://youtu.be/5qdUFTuaFH0?t=2047)–[▶ 36:40](https://youtu.be/5qdUFTuaFH0?t=2200)）：$\vec{r}$ 的旋度為零；兩項都用連鎖律（講者在板上再示範一次 $x$ 分量）：

$$
\left(\vec{\mathscr{R}}\cdot\nabla\right)\vec{\mathscr{R}} = \vec{\mathscr{R}} - \vec{v}\left(\vec{\mathscr{R}}\cdot\nabla t_r\right),\qquad
\vec{\mathscr{R}}\times\left(\nabla\times\vec{\mathscr{R}}\right) = \vec{\mathscr{R}}\times\left(\vec{v}\times\nabla t_r\right) = \vec{v}\left(\vec{\mathscr{R}}\cdot\nabla t_r\right) - \left(\vec{\mathscr{R}}\cdot\vec{v}\right)\nabla t_r
$$

**Step 3：消項、得恆等式**（[▶ 36:40](https://youtu.be/5qdUFTuaFH0?t=2200)–[▶ 38:43](https://youtu.be/5qdUFTuaFH0?t=2323)）：負負得正，$\vec{v}\left(\vec{\mathscr{R}}\cdot\nabla t_r\right)$ 兩項消掉：

$$
-c\nabla t_r = \frac{1}{\mathscr{R}}\left[\vec{\mathscr{R}} - \left(\vec{\mathscr{R}}\cdot\vec{v}\right)\nabla t_r\right]
$$

這是一個恆等式，等號兩邊都有 $\nabla t_r$。

**Step 4：解出**（[▶ 38:43](https://youtu.be/5qdUFTuaFH0?t=2323)–[▶ 39:44](https://youtu.be/5qdUFTuaFH0?t=2384)）：兩項湊在一起：

$$
\text{①-3} = \nabla t_r = -\frac{\vec{\mathscr{R}}}{\mathscr{R}c - \vec{\mathscr{R}}\cdot\vec{v}}
$$

---

## 5. 純量勢的梯度

[▶ 41:39](https://youtu.be/5qdUFTuaFH0?t=2499)

把 ①-3 代入 ①：負號搬過來，第二項的分母通分後拿出去，分母變三次方（[▶ 41:39](https://youtu.be/5qdUFTuaFH0?t=2499)–[▶ 43:54](https://youtu.be/5qdUFTuaFH0?t=2634)）：

$$
\nabla\phi = \frac{qc}{4\pi\epsilon_0}\frac{1}{\left(\mathscr{R}c - \vec{\mathscr{R}}\cdot\vec{v}\right)^3}\left[\left(\mathscr{R}c - \vec{\mathscr{R}}\cdot\vec{v}\right)\vec{v} - \left(c^2 - v^2 + \vec{\mathscr{R}}\cdot\vec{a}\right)\vec{\mathscr{R}}\right]
$$

「哇，表達式死長的是不是。」提醒（[▶ 43:54](https://youtu.be/5qdUFTuaFH0?t=2634)–[▶ 44:26](https://youtu.be/5qdUFTuaFH0?t=2666)）：$t_r$ 是誰、$\mathscr{R}$ 是誰、$\vec{\mathscr{R}}$ 是誰；$\vec{v}\left(t_r\right)$ 是 $t_r$ 時刻的瞬間速度，$\vec{a}\left(t_r\right)$ 是 $t_r$ 時刻的瞬間加速度。

> 以下**不是逐字稿內容**：結果字幕沒有念出，依第 4 節代入整理，與 Griffiths Eq. 10.69 一致。

---

## 6. ②：∂A/∂t 的開頭

[▶ 48:35](https://youtu.be/5qdUFTuaFH0?t=2915)

電場的第二項（不含負號）是向量勢對 $t$ 的偏微。$\vec{A} = \frac{\vec{v}}{c^2}\phi$，$\frac{1}{c^2} = \mu_0\epsilon_0$，$q$ 是常數拿出來（[▶ 48:35](https://youtu.be/5qdUFTuaFH0?t=2915)–[▶ 49:37](https://youtu.be/5qdUFTuaFH0?t=2977)）：

$$
\text{②} = \frac{\partial\vec{A}}{\partial t} = \frac{\mu_0qc}{4\pi}\frac{\partial}{\partial t}\left[\frac{\vec{v}}{\mathscr{R}c - \vec{\mathscr{R}}\cdot\vec{v}}\right]
$$

一偏微兩項，②-1（打到 $\vec{v}$）與 ②-2（打到分母）。

**提醒**（[▶ 49:37](https://youtu.be/5qdUFTuaFH0?t=2977)–[▶ 50:08](https://youtu.be/5qdUFTuaFH0?t=3008)）：②-1 裡是 $\frac{d\vec{v}\left(t_r\right)}{dt}$——**對 $t$ 微分，不是對 $t_r$ 微分**，搞錯就完了。下節課一開始算 ②-1，再算 ②-2。

> 以下**不是逐字稿內容**，是依第 4 節同樣手法推論的預告（Griffiths Eq. 10.70 前）：需要 $\frac{\partial t_r}{\partial t}$。對 $\mathscr{R} = c\left(t - t_r\right)$ 取 $\partial_t$ 可得 $\frac{\partial t_r}{\partial t} = \frac{\mathscr{R}c}{\mathscr{R}c - \vec{\mathscr{R}}\cdot\vec{v}}$，所以 $\frac{d\vec{v}}{dt} = \vec{a}\frac{\partial t_r}{\partial t}$。

---

## 7. 一頁速查表

| 項目 | 公式 | 關鍵一步 |
|---|---|---|
| L–W 勢 | $\phi = \frac{qc}{4\pi\epsilon_0\left(\mathscr{R}c - \vec{\mathscr{R}}\cdot\vec{v}\right)}$，$\vec{A} = \frac{\vec{v}}{c^2}\phi$ | 上一集 Jacobian |
| 分工 | $\vec{E} = -\left(\text{①} + \text{②}\right)$，$\vec{B} = \text{③}$ | ① $= \nabla\phi$，② $= \partial_t\vec{A}$ |
| ①-1 | $\nabla\left(\mathscr{R}c\right) = -c^2\nabla t_r$ | $\mathscr{R} = c\left(t - t_r\right)$；量綱抓到漏 $c$ |
| 連鎖律 | $\partial_x = \left(\partial_xt_r\right)\frac{d}{dt_r}$ | 場點只藏在 $t_r$ |
| $\nabla\times\vec{v}$ | $-\vec{a}\times\nabla t_r$ | $x$ 分量示範 |
| $\nabla\times\vec{\mathscr{R}}$ | $\vec{v}\times\nabla t_r$ | $\nabla\times\vec{r} = 0$ |
| ①-2 | $\nabla\left(\vec{\mathscr{R}}\cdot\vec{v}\right) = \vec{v} + \left(\vec{\mathscr{R}}\cdot\vec{a} - v^2\right)\nabla t_r$ | 四項中兩對相消 |
| ①-3 | $\nabla t_r = -\frac{\vec{\mathscr{R}}}{\mathscr{R}c - \vec{\mathscr{R}}\cdot\vec{v}}$ | $-c\nabla t_r = \nabla\mathscr{R}$ 恆等式 |
| $\nabla\phi$ | $\frac{qc}{4\pi\epsilon_0\left(\cdots\right)^3}\left[\left(\mathscr{R}c - \vec{\mathscr{R}}\cdot\vec{v}\right)\vec{v} - \left(c^2 - v^2 + \vec{\mathscr{R}}\cdot\vec{a}\right)\vec{\mathscr{R}}\right]$ | 通分、分母三次方 |
| ② | $\partial_t\vec{A}$ | $\frac{d\vec{v}\left(t_r\right)}{dt} \neq \frac{d\vec{v}}{dt_r}$ |

---

## 8. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| ②-1、②-2、③ | 第 151 集：電場（續）、磁場 $\vec{B} = \frac{1}{c}\hat{\mathscr{R}}\times\vec{E}$ |
| $\vec{E}$ 中含 $\vec{a}$ 的項 | 第 152 集：輻射場 |
| $\nabla t_r$、$\partial_tt_r$ | 第 152–153 集：Larmor 公式 |

---

## 附：本集一句話總結

> **從 Liénard–Wiechert 勢算電場，關鍵是場點座標只透過 $t_r$ 進入 $\vec{w}$、$\vec{v}$，所以處處用連鎖律：$\nabla\left(\vec{\mathscr{R}}\cdot\vec{v}\right) = \vec{v} + \left(\vec{\mathscr{R}}\cdot\vec{a} - v^2\right)\nabla t_r$，再由 $-c\nabla t_r = \nabla\mathscr{R}$ 解出 $\nabla t_r = -\vec{\mathscr{R}}/\left(\mathscr{R}c - \vec{\mathscr{R}}\cdot\vec{v}\right)$，得到純量勢的梯度；複雜推導中用量綱分析可以先抓錯。**

---

## ⚠️ 待確認清單

（本集無待確認項。講者姓名見第 001 集。）

---

*筆記依據中興大學物理系「電磁學（三）」17-2 錄影逐字稿（whisper large-v3-turbo，50:17）與課本 Griffiths Introduction to Electrodynamics 4th Ed. §10.3.2 整理。*
