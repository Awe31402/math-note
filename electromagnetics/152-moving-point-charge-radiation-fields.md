---
course: 電磁學（三）（中興大學物理系）
episode: 152
lecture: 電磁學（三）18-1 運動的點電荷的輻射場
date: 2022-01-27（YouTube 上傳日）
video: https://youtu.be/iGKnJDPYflI
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §10.3.2（p. 459，Eq. 10.73）、§11.2.1（pp. 482–486，Eqs. 11.68–11.74）（PDF pp. 478、501–505）
---

# 第 152 集 · 電磁學（三）18-1：運動的點電荷的輻射場——$\vec{B} = \frac{1}{c}\hat{\mathscr{R}}\times\vec{E}$、速度場與輻射場、改寫成 $\vec{\beta}$ 的相對論形式、Poynting 向量、三個兩兩相異的 $dP/d\Omega$（靜止系、發射、接收）、$\Delta t = \left(1 - \hat{\mathscr{R}}\cdot\vec{\beta}\right)\Delta t_r$ 的圖解、發射功率的角分布、立體角積分的技巧、Liénard 公式與 Larmor 公式 [▶ 影片](https://youtu.be/iGKnJDPYflI)

← 上一集：[151（運動的點電荷的電場（續））](151-moving-point-charge-electric-field-2.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[153（點電荷的電磁輻射）](PROGRESS.md) →

> **課程**：電磁學（三）（Electromagnetism III），國立中興大學物理學系 — 第 152 集
> **講者**：中興大學物理系教授（依第 52 集 `28:20`、第 65 集 `55:00`、第 102 集 `16:06`、第 106 集 `35:25` 與第 112 集 `46:37` 字幕推定為林立教授，待確認，見第 1 集）
> **來源**：YouTube 錄影逐字稿（1:05:30，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §10.3.2、§11.2.1（SI 單位制）
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：本集幻覺字幕很少，只有 `24:59` 句尾至 `25:39` 一段靜音（講者在畫圖）。但字幕多半只念「這一項、那一項」，板書公式依推導脈絡與 Griffiths §11.2.1 補出並標明。聽錯的字：「點電荷」→ 点电和／点见和／点进和／点点和；「電場」→ 电厂；「旋度」→ 旋渡／尺旋度；「恆等式」→ 横等式；「負負得正」→ 复复得正／负负得证；「連鎖律」→ 连锁率；「推導」→ 推道／推草；「$t_r$ 時刻」→ TR许可／T20克；「$\nabla\phi$」→ feed the gradient；「負號」→ 复号；「大括號」→ 方瓜糊／刮胡；「草寫的 $\mathscr{R}$」→ 炒写的R／槽写的R／曹写到2；「$\hat{\mathscr{R}}$」→ ER／E2；「相對距離的平方成反比」→ 平方乘反比；「迂迴」→ 迂趋；「Poynting 向量」→ pointing向量；「次光速」→ 次网速；「簡寫」→ 减写；「表達式」→ 表达是；「分母」→ 分明；「速度場」→ 速度长；「貢獻」→ 共性；「球心」→ 求新／球星；「正圓球」→ 正元球；「稍前」→ 烧前／烧钱；「新原點」→ 心圆／新圆点；「球座標系」→ 求做标系；「立體角」→ 立体照／立体脚；「$4\pi$」→ 四拍；「$\varphi$」→ 费／ph／P角度；「量綱」→ 量钢／亮刚；「時間」→ 实践；「仔細」→ 子細；「慣性系」→ 惯性性；「電磁學三」→ 电子学三；「外積」→ 外基；「測量到」→ 测量造；「儀器」→ 一气；「趨近於零」→ 趋近于临正；「可偏微分」→ 可偏尾分；「常出現」→ 长出现；「冪次」→ 密次；「擦掉」→ 插插插掉；「從零積到 $2\pi$」→ 从零击到二攀；「平方項」→ 平方向；「取絕對值」→ 取决对值；「Larmor」→ 拉膜／拉摩。另：「關於 1 的問題，上學期再說」（`38:05`）是講者口誤，指下學期。

> 上週算出運動點電荷的電場；本週（第 18 週，最後一週）先算磁場：$\vec{B} = \nabla\times\vec{A} = \text{③}$，借用上週算好的 $\nabla\phi$ 與 $\nabla\times\vec{v}$，再用「加一個零」的技巧，得到 $\vec{B} = \frac{1}{c}\hat{\mathscr{R}}\times\vec{E}$——確切結果、物理量、任何規範都成立。電場分成**速度場**（$\propto 1/\mathscr{R}^2$，等速運動時只剩它）與**輻射場**（$\propto a/\mathscr{R}$，必須有加速度）；$\vec{E}_{\mathrm{rad}}$、$\vec{B}_{\mathrm{rad}}$、$\vec{S}_{\mathrm{rad}}$ 依序形成右手直角座標系。用 $\vec{\beta} = \vec{v}/c$ 改寫成特殊相對論的樣子，算出 $\vec{S}_{\mathrm{rad}} \propto 1/\mathscr{R}^2$；球面積分的球心要選在**點電荷在 $t_r$ 時刻的位置**。觀念上的重點：點電荷輻射有**三個兩兩相異的 $dP/d\Omega$**——點電荷靜止系中的、實驗室中點電荷的**發射**功率、實驗室中儀器的**接收**功率；本課始終在實驗室參考系，由 $\vec{S}_{\mathrm{rad}}\left(\vec{r}, t\right)$ 算出的是**接收**功率。畫圖說明 $\Delta t = \left(1 - \hat{\mathscr{R}}\cdot\vec{\beta}\right)\Delta t_r$，配合能量守恆得 $\frac{dP^{\text{發}}}{d\Omega} = \left(1 - \hat{\mathscr{R}}\cdot\vec{\beta}\right)\frac{dP^{\text{收}}}{d\Omega}$，分母從六次方變五次方。立體角積分的技巧：$z$ 軸沿 $\vec{v}$、$\vec{a}$ 躺在 $xz$ 平面、$\vec{a} = \vec{a}_\parallel + \vec{a}_\perp$；交叉項只帶一個 $\cos\varphi$，積分為零。結果（積分細節下節課講）：Liénard 公式 $P = \frac{\mu_0q^2}{6\pi c}\left(\gamma^6a_\parallel^2 + \gamma^4a_\perp^2\right)$，低速極限是 Larmor 公式 $P = \frac{\mu_0q^2a^2}{6\pi c}$。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 磁場：B = (1/c) 𝓡̂ × E](#1-磁場b--1c-𝓡--e)
- [2. 速度場與輻射場](#2-速度場與輻射場)
- [3. 改寫成相對論形式與 Poynting 向量](#3-改寫成相對論形式與-poynting-向量)
- [4. 三個兩兩相異的 dP/dΩ](#4-三個兩兩相異的-dpdω)
- [5. 發射功率與接收功率的關係](#5-發射功率與接收功率的關係)
- [6. 立體角積分的技巧與 Liénard 公式](#6-立體角積分的技巧與-liénard-公式)
- [7. 一頁速查表](#7-一頁速查表)
- [8. 與後續集數的連結](#8-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本（Griffiths 4th Ed.） |
|---|---|---|
| 磁場 | [▶ 00:00](https://youtu.be/iGKnJDPYflI?t=0) | Eq. 10.73（p. 459） |
| 速度場、輻射場 | [▶ 07:53](https://youtu.be/iGKnJDPYflI?t=473) | §11.2.1（p. 482） |
| $\vec{\beta}$ 改寫、$\vec{S}_{\mathrm{rad}}$ | [▶ 16:39](https://youtu.be/iGKnJDPYflI?t=999) | Eq. 11.72 前 |
| 三個 $dP/d\Omega$ | [▶ 32:50](https://youtu.be/iGKnJDPYflI?t=1970) | p. 485（子彈比喻、Eq. 11.71） |
| 發射 vs. 接收 | [▶ 38:35](https://youtu.be/iGKnJDPYflI?t=2315) | Eqs. 11.71–11.72（p. 485） |
| 積分技巧、Liénard、Larmor | [▶ 51:30](https://youtu.be/iGKnJDPYflI?t=3090) | Eqs. 11.70、11.73（pp. 484–485） |

---

## 1. 磁場：B = (1/c) 𝓡̂ × E

[▶ 00:00](https://youtu.be/iGKnJDPYflI?t=0)

**Step 1：③ 拆兩項**（[▶ 00:00](https://youtu.be/iGKnJDPYflI?t=0)–[▶ 01:01](https://youtu.be/iGKnJDPYflI?t=61)）：上週第三節課辛辛苦苦把電場算出來了，今天算磁場。$\vec{A} = \frac{\vec{v}}{c^2}\phi$ 代入取旋度，用電磁學（一）數學工具的恆等式：

$$
\text{③} = \nabla\times\vec{A} = \frac{1}{c^2}\left[\phi\,\nabla\times\vec{v} - \vec{v}\times\nabla\phi\right]
$$

前一項叫 ③-1；$\nabla\phi$ 是上週的 ①，「算了好久」。

**Step 2：$\vec{v}\times\nabla\phi$**（[▶ 01:01](https://youtu.be/iGKnJDPYflI?t=61)–[▶ 01:31](https://youtu.be/iGKnJDPYflI?t=91)）：$\nabla\phi$ 有一項正比於 $\vec{v}$，和 $\vec{v}$ 外積為零，所以只有含 $\vec{\mathscr{R}}$ 的那項有貢獻。注意這裡一個負號、那裡又一個負號，負負得正。

**Step 3：③-1**（[▶ 01:31](https://youtu.be/iGKnJDPYflI?t=91)–[▶ 02:04](https://youtu.be/iGKnJDPYflI?t=124)）：$\nabla\times\vec{v}\left(t_r\right)$ 寫開來 $x$、$y$、$z$ 分量，通通用連鎖律（上週遇過好幾次，不再囉嗦），直接套上週的結果 $\nabla\times\vec{v} = -\vec{a}\times\nabla t_r$。

**Step 4：整理**（[▶ 02:04](https://youtu.be/iGKnJDPYflI?t=124)–[▶ 04:15](https://youtu.be/iGKnJDPYflI?t=255)）：省略 $\left(t_r\right)$，都在 $t_r$ 時刻取值。用上次引入的代號 $\vec{u} \equiv c\hat{\mathscr{R}} - \vec{v}$，$\vec{\mathscr{R}}\cdot\vec{u} = \mathscr{R}c - \vec{\mathscr{R}}\cdot\vec{v}$。顛倒外積順序出一個負號，兩項都有「$\vec{\mathscr{R}}$ 從左邊取外積」，提出來。

**Step 5：加一個零**（[▶ 04:15](https://youtu.be/iGKnJDPYflI?t=255)–[▶ 06:21](https://youtu.be/iGKnJDPYflI?t=381)）：小技巧——加入 $\vec{\mathscr{R}}\times\left(c\hat{\mathscr{R}}\right)\times\left(\cdots\right) = 0$，因為 $\vec{\mathscr{R}}$ 與 $\hat{\mathscr{R}}$ 平行，外積為零，乘上那些數字還是零。這樣就湊出 $\vec{u}\left(c^2 - v^2\right)$ 與 $\vec{u}\left(\vec{\mathscr{R}}\cdot\vec{a}\right)$；再把 $\vec{\mathscr{R}}$ 故意寫成 $\mathscr{R}\hat{\mathscr{R}}$。

**Step 6：認出電場**（[▶ 06:21](https://youtu.be/iGKnJDPYflI?t=381)–[▶ 07:23](https://youtu.be/iGKnJDPYflI?t=443)）：仔細一看，紅色括號括起來的就是上週算出來的運動點電荷電場：

$$
\vec{B}\left(\vec{r}, t\right) = \frac{1}{c}\hat{\mathscr{R}}\times\vec{E}\left(\vec{r}, t\right)
$$

磁場好像不是很困難——主要是佔便宜，上週第二、三節課花了不少時間推導，算 $\nabla\times\vec{A}$ 時可以借用。

**提醒**（[▶ 07:23](https://youtu.be/iGKnJDPYflI?t=443)）：雖然在 Lorenz 規範中計算，最後得到的是物理量，不要問是在什麼規範裡，任何規範都要成立。

$$
\vec{E}\left(\vec{r}, t\right) = \frac{q}{4\pi\epsilon_0}\frac{\mathscr{R}}{\left(\vec{\mathscr{R}}\cdot\vec{u}\right)^3}\left[\left(c^2 - v^2\right)\vec{u} + \vec{\mathscr{R}}\times\left(\vec{u}\times\vec{a}\right)\right],\qquad \vec{u} = c\hat{\mathscr{R}} - \vec{v}
$$

> 以下**不是逐字稿內容**：第 1 節各式板書字幕沒有念出，依講者口述與 Griffiths Eqs. 10.72–10.73 補出。

---

## 2. 速度場與輻射場

[▶ 07:53](https://youtu.be/iGKnJDPYflI?t=473)

**兩項**（[▶ 07:53](https://youtu.be/iGKnJDPYflI?t=473)–[▶ 09:56](https://youtu.be/iGKnJDPYflI?t=596)）：
- $\left(c^2 - v^2\right)\vec{u}$ 那項沒有相對距離的因子，乘上前面，與相對距離平方成反比。加速度為零（相對慣性系等速運動）時只剩它，叫**速度電場** $\vec{E}_{\mathrm{vel}}$（velocity）。
- $\vec{\mathscr{R}}\times\left(\vec{u}\times\vec{a}\right)$ 在分子貢獻一個相對距離（方向先別管，很複雜），整項與相對距離的一次方成反比——**輻射電場** $\vec{E}_{\mathrm{rad}}$，來自點電荷相對慣性系的加速度。

磁場取外積後同樣分成速度磁場（$\propto 1/\mathscr{R}^2$）與輻射磁場（$\propto 1/\mathscr{R}$）。

**符號提醒**（[▶ 09:56](https://youtu.be/iGKnJDPYflI?t=596)–[▶ 13:04](https://youtu.be/iGKnJDPYflI?t=784)）：等式右邊隱藏在 $\vec{\mathscr{R}}$ 裡的 $\vec{w}$，以及顯性的 $\vec{v}$、$\vec{a}$，都在 $t_r$ 取值；$v^2 = \left|\vec{v}\right|^2$。$t_r$ 與 $t$ 的關係 $\left|\vec{r} - \vec{w}\left(t_r\right)\right| = c\left(t - t_r\right)$ 高度非線性、搞不好超越，但 $t_r$ 畢竟是 $t$ 的函數。左邊 $\vec{E}\left(\vec{r}, t\right)$：$\vec{r}$ 是做實驗的人擺儀器的場點，$t$ 是測量時刻；右邊透過這個很迂迴的關係式而與 $\vec{r}$、$t$ 有關。

**只看輻射場**（[▶ 13:04](https://youtu.be/iGKnJDPYflI?t=784)–[▶ 14:38](https://youtu.be/iGKnJDPYflI?t=878)）：到此推導是**確切的，沒有任何近似**。接下來做近似：相對距離夠遠，速度場相對於輻射場可忽略，$\vec{E} \approx \vec{E}_{\mathrm{rad}}$、$\vec{B} \approx \vec{B}_{\mathrm{rad}}$。

$$
\vec{E}_{\mathrm{rad}} = \frac{q}{4\pi\epsilon_0}\frac{\mathscr{R}}{\left(\vec{\mathscr{R}}\cdot\vec{u}\right)^3}\vec{\mathscr{R}}\times\left(\vec{u}\times\vec{a}\right),\qquad \vec{B}_{\mathrm{rad}} = \frac{1}{c}\hat{\mathscr{R}}\times\vec{E}_{\mathrm{rad}}
$$

**特色**（[▶ 14:38](https://youtu.be/iGKnJDPYflI?t=878)–[▶ 16:39](https://youtu.be/iGKnJDPYflI?t=999)）：
- **強度**：都正比於 $\frac{a}{\mathscr{R}}$——必須有加速度才有輻射。
- **方向**：$\vec{E}_{\mathrm{rad}}$ 來自 $\vec{\mathscr{R}}\times\left(\cdots\right)$，與 $\vec{\mathscr{R}}$ 垂直；$\vec{E}_{\mathrm{rad}}$、$\vec{B}_{\mathrm{rad}}$、$\hat{\mathscr{R}}$ 依序形成右手直角座標系。$\hat{\mathscr{R}}$ 就是 $\vec{S}_{\mathrm{rad}}$ 的方向，所以 $\vec{E}_{\mathrm{rad}}$、$\vec{B}_{\mathrm{rad}}$、$\vec{S}_{\mathrm{rad}}$ 也是。

---

## 3. 改寫成相對論形式與 Poynting 向量

[▶ 16:39](https://youtu.be/iGKnJDPYflI?t=999)

**Step 1：$\vec{\beta}$**（[▶ 16:39](https://youtu.be/iGKnJDPYflI?t=999)–[▶ 18:14](https://youtu.be/iGKnJDPYflI?t=1094)）：輻射場其實已經算出來了，只是希望改寫成具有 Einstein 特殊相對論的樣子。現在的 $\vec{v}$ 是速度（velocity）不是速率（speed），所以引入向量：

$$
\vec{\beta} \equiv \frac{\vec{v}\left(t_r\right)}{c},\qquad \left|\vec{\beta}\right| < 1
$$

（點電荷時時刻刻次光速。）分母：$\vec{\mathscr{R}}\cdot\vec{u} = \mathscr{R}c\left(1 - \hat{\mathscr{R}}\cdot\vec{\beta}\right)$。

**Step 2：加速度**（[▶ 18:14](https://youtu.be/iGKnJDPYflI?t=1094)–[▶ 18:44](https://youtu.be/iGKnJDPYflI?t=1124)）：$\vec{a} = \frac{d\vec{v}}{dt_r} = c\dot{\vec{\beta}}$。注意：**這裡的點是 $\frac{d}{dt_r}$，不是 $\frac{d}{dt}$**；等式右邊都在 $t_r$ 取值。

**Step 3：$\vec{E}_{\mathrm{rad}}$**（[▶ 18:44](https://youtu.be/iGKnJDPYflI?t=1124)–[▶ 20:19](https://youtu.be/iGKnJDPYflI?t=1219)）：分母三次方出來 $\mathscr{R}^3c^3$；$\vec{u} = c\left(\hat{\mathscr{R}} - \vec{\beta}\right)$：

$$
\vec{E}_{\mathrm{rad}} = \frac{q}{4\pi\epsilon_0c}\frac{\hat{\mathscr{R}}\times\left[\left(\hat{\mathscr{R}} - \vec{\beta}\right)\times\dot{\vec{\beta}}\right]}{\mathscr{R}\left(1 - \hat{\mathscr{R}}\cdot\vec{\beta}\right)^3},\qquad \vec{B}_{\mathrm{rad}} = \frac{1}{c}\hat{\mathscr{R}}\times\vec{E}_{\mathrm{rad}}
$$

**Step 4：Poynting 向量**（[▶ 20:19](https://youtu.be/iGKnJDPYflI?t=1219)–[▶ 22:56](https://youtu.be/iGKnJDPYflI?t=1376)）：$\hat{\mathscr{R}}$ 與 $\vec{E}_{\mathrm{rad}}$ 垂直，展開只剩一項，方向沿 $\hat{\mathscr{R}}$。分母的 $\mu_0$ 和 $c^3$ 「怎麼不見了」——套 $c^2 = \frac{1}{\epsilon_0\mu_0}$ 改寫了係數。（講者途中補上漏寫的 $\hat{\mathscr{R}}$。）

$$
\vec{S}_{\mathrm{rad}} = \frac{1}{\mu_0}\vec{E}_{\mathrm{rad}}\times\vec{B}_{\mathrm{rad}} = \frac{1}{\mu_0c}\left|\vec{E}_{\mathrm{rad}}\right|^2\hat{\mathscr{R}} = \frac{q^2}{16\pi^2\epsilon_0c}\frac{\left|\hat{\mathscr{R}}\times\left[\left(\hat{\mathscr{R}} - \vec{\beta}\right)\times\dot{\vec{\beta}}\right]\right|^2}{\mathscr{R}^2\left(1 - \hat{\mathscr{R}}\cdot\vec{\beta}\right)^6}\hat{\mathscr{R}}
$$

**為什麼是輻射**（[▶ 22:56](https://youtu.be/iGKnJDPYflI?t=1376)–[▶ 23:59](https://youtu.be/iGKnJDPYflI?t=1439)）：$\vec{S}_{\mathrm{rad}} \propto 1/\mathscr{R}^2$，在夠大的球面積分後與距離無關，能量跑得遠。速度場對 $\vec{S}$ 的貢獻最低階是 $1/\mathscr{R}^3$，球面積分後在 $\mathscr{R} \to \infty$ 消失——速度場仍攜帶能量，但跑不遠。

**球心選在哪**（[▶ 23:59](https://youtu.be/iGKnJDPYflI?t=1439)–[▶ 29:13](https://youtu.be/iGKnJDPYflI?t=1753)）：儀器在 $t$ 時刻測到的訊號是點電荷在稍早 $t_r$ 時刻、位置 $\vec{w}\left(t_r\right)$ 發出的；傳到儀器要走 $\mathscr{R}$，正好是球的半徑。所以球面積分的球心**不是原點，而是 $\vec{w}\left(t_r\right)$**——新的原點。接下來的角分布 $\theta$、$\varphi$ 也是以新原點建立球座標來標記方向。$\mathscr{R}$ 要選得夠大，使速度場的貢獻趨近於零。

**Step 5：$dP/d\Omega$**（[▶ 29:13](https://youtu.be/iGKnJDPYflI?t=1753)–[▶ 32:17](https://youtu.be/iGKnJDPYflI?t=1937)）：$d\vec{a} = \mathscr{R}^2d\Omega\,\hat{\mathscr{R}}$，$d\Omega = \sin\theta\,d\theta\,d\varphi$ 是 $\left(\theta, \varphi\right)$ 方向的微分立體角（理論力學（二）講過），對全空間積分得 $4\pi$。這是二重積分，$\mathscr{R}$ 是常數，可以拉進去：

$$
P_{\mathrm{rad}} = \oint\vec{S}_{\mathrm{rad}}\cdot d\vec{a} = \oint\frac{dP_{\mathrm{rad}}}{d\Omega}d\Omega,\qquad \frac{dP_{\mathrm{rad}}}{d\Omega} \equiv \mathscr{R}^2\vec{S}_{\mathrm{rad}}\cdot\hat{\mathscr{R}}
$$

物理意義：單位時段內向 $\left(\theta, \varphi\right)$ 方向的單位立體角傳過去的能量。$d\Omega$ 無量綱，所以 $\frac{dP}{d\Omega}$ 和功率同量綱。這個積分不好做，但只是技術問題，「沒有絕望」。

---

## 4. 三個兩兩相異的 dP/dΩ

[▶ 32:50](https://youtu.be/iGKnJDPYflI?t=1970)

需要嚴加注意的不只是技術問題，還有**觀念上、理論上**的問題：點電荷的電磁輻射有三個兩兩相異的 $\frac{dP}{d\Omega}$（[▶ 32:50](https://youtu.be/iGKnJDPYflI?t=1970)–[▶ 34:28](https://youtu.be/iGKnJDPYflI?t=2068)）：
1. 點電荷本身的**靜止系**中的；
2. 相對實驗室參考系，點電荷的**發射**功率，記 $\frac{dP^{\text{發}}}{d\Omega}$；
3. 相對實驗室參考系，儀器的**接收**功率，記 $\frac{dP^{\text{收}}}{d\Omega}$。

**我們算的是哪一個**（[▶ 34:28](https://youtu.be/iGKnJDPYflI?t=2068)–[▶ 37:34](https://youtu.be/iGKnJDPYflI?t=2254)）：
- 本課從頭到尾都在實驗室參考系講話、推導、計算，**不做參考系變換**，所以不可能是 1。
- 點電荷只要有加速度，它的靜止系就是非慣性系；在非慣性系中怎麼處理，下學期特殊相對論課才講。
- 我們算的是做實驗的人在場點 $\vec{r}$、時刻 $t$ 測到的 $\vec{E}_{\mathrm{rad}}\left(\vec{r}, t\right)$、$\vec{B}_{\mathrm{rad}}\left(\vec{r}, t\right)$，外積除以 $\mu_0$ 得 $\vec{S}_{\mathrm{rad}}$——所以上一節的 $\frac{dP}{d\Omega}$ 是 3，**儀器的接收功率** $\frac{dP^{\text{收}}}{d\Omega}$。

2 與 3 不一樣，而且都不等於 1。

---

## 5. 發射功率與接收功率的關係

[▶ 38:35](https://youtu.be/iGKnJDPYflI?t=2315)

**圖**（[▶ 38:35](https://youtu.be/iGKnJDPYflI?t=2315)–[▶ 41:44](https://youtu.be/iGKnJDPYflI?t=2504)）：一切相對實驗室參考系。儀器擺在場點，在 $t$ 時刻測到的訊號來自點電荷在 $t_r$ 時刻的位置。若在稍後的 $t + \Delta t$ 測量，訊號來自 $t_r + \Delta t_r$ 時刻的位置：

$$
t = t_r + \frac{\mathscr{R}}{c},\qquad t + \Delta t = t_r + \Delta t_r + \frac{\mathscr{R} - d}{c}
$$

圖上（畫得很誇張）後來的距離比 $\mathscr{R}$ 短一個 $d$。兩式相減（講者寫成 $\Delta t_r = \Delta t + \frac{d}{c}$）：只要 $d \neq 0$，$\Delta t_r \neq \Delta t$；再配合能量守恆，發射功率與接收功率就不一樣。

**取極限**（[▶ 41:44](https://youtu.be/iGKnJDPYflI?t=2504)–[▶ 44:17](https://youtu.be/iGKnJDPYflI?t=2657)）：要考慮 $\Delta t \to 0$。$t_r$ 與 $t$ 的函數關係再怎麼複雜、超越，應該是連續、可偏微分的，所以 $\Delta t \to 0$ 時 $\Delta t_r \to 0$，反之亦然。兩點其實非常接近，考慮的就是點電荷在 $t_r$ 那個瞬間、向 $\hat{\mathscr{R}}$ 方向的微分立體角 $d\Omega$——發射與接收是同一個立體角。

**Step 1：求 $d$**（[▶ 44:17](https://youtu.be/iGKnJDPYflI?t=2657)–[▶ 45:51](https://youtu.be/iGKnJDPYflI?t=2751)）：用平行線法：短少的那段 $d$ 是位移 $\left|\vec{v}\right|\Delta t_r$ 乘上夾角的 $\cos$，即

$$
d = \vec{v}\left(t_r\right)\Delta t_r\cdot\hat{\mathscr{R}}\qquad\Longrightarrow\qquad \Delta t = \left(1 - \hat{\mathscr{R}}\cdot\vec{\beta}\right)\Delta t_r
$$

又是那個常見因子 $1 - \hat{\mathscr{R}}\cdot\vec{\beta}$。

【口頭】要用心思考這個因子為什麼這麼常出現、來源是什麼。想通這一點，點電荷的電磁輻射問題至少已經把握住一半。

**Step 2：能量守恆**（[▶ 45:51](https://youtu.be/iGKnJDPYflI?t=2751)–[▶ 47:56](https://youtu.be/iGKnJDPYflI?t=2876)）：點電荷在 $\Delta t_r$ 內發射出去的能量，等於儀器在 $\Delta t$ 內接收到的能量——能量傳遞時不會莫名其妙消失，也不會冒出新的。都記為 $\Delta U_{\mathrm{rad}}$：

$$
\frac{dP^{\text{發}}}{d\Omega} = \frac{\Delta U_{\mathrm{rad}}}{\Delta t_r\,d\Omega} = \frac{\Delta U_{\mathrm{rad}}}{\Delta t\,d\Omega}\frac{\Delta t}{\Delta t_r} = \left(1 - \hat{\mathscr{R}}\cdot\vec{\beta}\right)\frac{dP^{\text{收}}}{d\Omega}
$$

一般來說數值果然不一樣。

**Step 3：發射功率的角分布**（[▶ 47:56](https://youtu.be/iGKnJDPYflI?t=2876)–[▶ 48:57](https://youtu.be/iGKnJDPYflI?t=2937)）：分母從六次方變成五次方：

$$
\frac{dP^{\text{發}}_{\mathrm{rad}}}{d\Omega} = \frac{q^2}{16\pi^2\epsilon_0c}\frac{\left|\hat{\mathscr{R}}\times\left[\left(\hat{\mathscr{R}} - \vec{\beta}\right)\times\dot{\vec{\beta}}\right]\right|^2}{\left(1 - \hat{\mathscr{R}}\cdot\vec{\beta}\right)^5}
$$

少一次方對積分稍微輕鬆一點，但還是很不好做。

【口頭】量綱檢查（[▶ 48:57](https://youtu.be/iGKnJDPYflI?t=2937)–[▶ 50:27](https://youtu.be/iGKnJDPYflI?t=3027)）：$d\Omega$ 無量綱，這個式子應該是功率的量綱。這裡的因子很容易寫錯——講者有一次把 $\pi^2$ 寫漏了一次方。$c$ 的冪次錯了量綱檢查查得出來，**$\pi$ 的冪次錯了查不出來**（$\pi$ 無量綱），要非常提高警覺。

**$1 - \hat{\mathscr{R}}\cdot\vec{\beta}$ 跟方向有關**（[▶ 50:27](https://youtu.be/iGKnJDPYflI?t=3027)–[▶ 51:30](https://youtu.be/iGKnJDPYflI?t=3090)）：不同方向 $\hat{\mathscr{R}}$ 與 $\vec{v}$ 的夾角不同，所以它不是常數，做立體角積分時**不能拿到積分符號外面**。寫成 $P^{\text{發}} = \left(1 - \hat{\mathscr{R}}\cdot\vec{\beta}\right)P^{\text{收}}$ 就荒唐了，「趕快擦擦擦掉」。

【課本補充】Griffiths p. 485 用「從行進的車窗射出子彈」比喻：子彈打到靜止靶的速率 $N_t$ 與離開槍的速率 $N_g$ 不同，$N_g = \left(1 - \frac{\hat{\mathscr{R}}\cdot\vec{v}}{c}\right)N_t$，是純幾何因子（和 Doppler 效應的因子相同）；並由此得 Eq. 11.72。

---

## 6. 立體角積分的技巧與 Liénard 公式

[▶ 51:30](https://youtu.be/iGKnJDPYflI?t=3090)

**目標**（[▶ 51:30](https://youtu.be/iGKnJDPYflI?t=3090)–[▶ 53:36](https://youtu.be/iGKnJDPYflI?t=3216)）：對 $\frac{dP^{\text{發}}}{d\Omega}$ 做立體角積分，得到向四面八方的發射總功率；加總後就看不到角分布了，要看角分布須回到 $\frac{dP}{d\Omega}$。做高能物理實驗的人最關注這個——它直接牽涉到點電荷運動中動能的損失。

**技巧一：選座標**（[▶ 53:36](https://youtu.be/iGKnJDPYflI?t=3216)–[▶ 55:12](https://youtu.be/iGKnJDPYflI?t=3312)）：$z$ 軸選成 $t_r$ 時刻的瞬間速度方向；$\vec{a}$ 與 $\vec{v}$ 兩個向量必定共平面，選 $x$ 軸使 $\vec{a}$ 躺在 $xz$ 平面。**關鍵步驟**：把加速度分解成平行與垂直於瞬間速度的分量：

$$
\vec{a} = \vec{a}_\parallel + \vec{a}_\perp,\qquad \dot{\vec{\beta}} = \dot{\vec{\beta}}_\parallel + \dot{\vec{\beta}}_\perp
$$

**思考問題**（[▶ 55:12](https://youtu.be/iGKnJDPYflI?t=3312)–[▶ 56:15](https://youtu.be/iGKnJDPYflI?t=3375)）：對 $\frac{dP^{\text{收}}}{d\Omega}$（分母六次方）做立體角積分，數學上當然可以，但物理意義不大——不是沒有，但不大。想一想為什麼？

> 以下**不是逐字稿內容**，是依第 5 節推論的一種答案：點電荷損失能量的速率對應的是發射功率；接收功率在各方向的時間尺度被 $1 - \hat{\mathscr{R}}\cdot\vec{\beta}$ 以不同比例壓縮或拉長，把它們加總，得不到「點電荷在 $\Delta t_r$ 內損失多少能量」這種有明確意義的量（Griffiths p. 485 也說 $\vec{S}_{\mathrm{rad}}$ 通過球面的速率不等於能量離開粒子的速率）。

**Step 1：幾何**（[▶ 56:15](https://youtu.be/iGKnJDPYflI?t=3375)–[▶ 56:46](https://youtu.be/iGKnJDPYflI?t=3406)）：積分時 $\hat{\mathscr{R}}$ 隨 $\theta$、$\varphi$ 變：

$$
\hat{\mathscr{R}} = \left(\sin\theta\cos\varphi, \sin\theta\sin\varphi, \cos\theta\right),\quad \hat{\mathscr{R}}\cdot\vec{\beta} = \beta\cos\theta,\quad \hat{\mathscr{R}}\cdot\dot{\vec{\beta}}_\parallel = \dot{\beta}_\parallel\cos\theta,\quad \hat{\mathscr{R}}\cdot\dot{\vec{\beta}}_\perp = \dot{\beta}_\perp\sin\theta\cos\varphi
$$

$\vec{\beta}\times\dot{\vec{\beta}}_\parallel = 0$。

**Step 2：拆分子**（[▶ 56:46](https://youtu.be/iGKnJDPYflI?t=3406)–[▶ 58:16](https://youtu.be/iGKnJDPYflI?t=3496)）：絕對值裡的東西拆成「平行項」（含 $\dot{\vec{\beta}}_\parallel$；$\vec{\beta}\times\dot{\vec{\beta}}_\parallel = 0$，只剩 $\hat{\mathscr{R}}\times\left(\hat{\mathscr{R}}\times\dot{\vec{\beta}}_\parallel\right)$）加上「垂直項」。

**Step 3：平方**（[▶ 58:16](https://youtu.be/iGKnJDPYflI?t=3496)–[▶ 59:47](https://youtu.be/iGKnJDPYflI?t=3587)）：平方開來四項：兩個平方項、兩個一模一樣的交叉項（合併成兩倍）。交叉項看起來很可怕，但「頭腦夠冷靜、眼光夠銳利就不會害怕」。

**Step 4：交叉項積分為零**（[▶ 59:47](https://youtu.be/iGKnJDPYflI?t=3587)–[▶ 1:01:49](https://youtu.be/iGKnJDPYflI?t=3709)）：分母 $\left(1 - \beta\cos\theta\right)^5$ 裡沒有 $\varphi$；交叉項再怎麼複雜，只單單掛一個 $\cos\varphi$ 因子。先做 $\varphi$ 從 0 到 $2\pi$ 的積分就是零——$\theta$ 的部分多複雜都無關緊要。只剩兩個平方項，相對好做。

**Step 5：結果**（[▶ 1:01:49](https://youtu.be/iGKnJDPYflI?t=3709)–[▶ 1:04:27](https://youtu.be/iGKnJDPYflI?t=3867)）：積分怎麼做留到下節課（對應兩種特殊運動：直線加速、回旋加速），先相信結果：平行項給 $\gamma^6a_\parallel^2$、垂直項給 $\gamma^4a_\perp^2$，

$$
\gamma \equiv \frac{1}{\sqrt{1 - \beta^2}} \geq 1
$$

（「誰說它大於零？它大於一。」）故意拿出一個 $\gamma^6$，用 $\frac{1}{\gamma^2} = 1 - \frac{v^2}{c^2}$；$a_\parallel^2 + a_\perp^2 = a^2$；$\vec{v}\times\vec{a}$ 只留 $\vec{a}_\perp$，所以 $v^2a_\perp^2 = \left|\vec{v}\times\vec{a}\right|^2$。改寫成任意方向——**一般情況、沒有做任何近似**、任意加速度的發射功率：

$$
P^{\text{發}}_{\mathrm{rad}} = \frac{\mu_0q^2}{6\pi c}\left(\gamma^6a_\parallel^2 + \gamma^4a_\perp^2\right) = \frac{\mu_0q^2\gamma^6}{6\pi c}\left(a^2 - \left|\frac{\vec{v}\times\vec{a}}{c}\right|^2\right)
$$

**Larmor 公式**（[▶ 1:04:27](https://youtu.be/iGKnJDPYflI?t=3867)–[▶ 1:04:58](https://youtu.be/iGKnJDPYflI?t=3898)）：點電荷相對實驗室的速率遠低於光速時，$\left|\vec{v}\times\vec{a}\right|^2/c^2$ 相對可忽略，$\gamma \approx 1$：

$$
P_{\mathrm{rad}} \approx \frac{\mu_0q^2a^2}{6\pi c}
$$

這叫 Larmor 公式，或 Larmor 輻射。

> 以下**不是逐字稿內容**：第 6 節的板書式子字幕沒有念出，依講者口述與 Griffiths Eqs. 11.70、11.73 補出。

【課本補充】Griffiths Eq. 11.73 稱上式為 **Liénard 對 Larmor 公式的推廣**；$\gamma^6$ 表示粒子速度接近光速時輻射功率急劇增加。Example 11.3（$\vec{v} \parallel \vec{a}$）得 $\frac{dP}{d\Omega} = \frac{\mu_0q^2a^2}{16\pi^2c}\frac{\sin^2\theta}{\left(1 - \beta\cos\theta\right)^5}$（Eq. 11.74）：高速時甜甜圈形的輻射被往前推、集中在前方的窄錐內。

---

## 7. 一頁速查表

| 項目 | 公式 | 關鍵一步 |
|---|---|---|
| 磁場 | $\vec{B} = \frac{1}{c}\hat{\mathscr{R}}\times\vec{E}$ | 借用 $\nabla\phi$、加一個零 |
| 速度場 | $\propto\left(c^2 - v^2\right)\vec{u}$，$1/\mathscr{R}^2$ | 等速運動只剩它 |
| 輻射場 | $\propto\vec{\mathscr{R}}\times\left(\vec{u}\times\vec{a}\right)$，$1/\mathscr{R}$ | 需要加速度 |
| 方向 | $\vec{E}_{\mathrm{rad}}$、$\vec{B}_{\mathrm{rad}}$、$\vec{S}_{\mathrm{rad}}$ 右手系 | $\vec{E}_{\mathrm{rad}} \perp \hat{\mathscr{R}}$ |
| 相對論形式 | $\vec{\mathscr{R}}\cdot\vec{u} = \mathscr{R}c\left(1 - \hat{\mathscr{R}}\cdot\vec{\beta}\right)$，$\vec{a} = c\dot{\vec{\beta}}$ | 點是 $d/dt_r$ |
| 接收 | $\frac{dP^{\text{收}}}{d\Omega} = \mathscr{R}^2\vec{S}_{\mathrm{rad}}\cdot\hat{\mathscr{R}}$，分母 6 次方 | 球心在 $\vec{w}\left(t_r\right)$ |
| 時間關係 | $\Delta t = \left(1 - \hat{\mathscr{R}}\cdot\vec{\beta}\right)\Delta t_r$ | 平行線法求 $d$ |
| 發射 | $\frac{dP^{\text{發}}}{d\Omega} = \left(1 - \hat{\mathscr{R}}\cdot\vec{\beta}\right)\frac{dP^{\text{收}}}{d\Omega}$，分母 5 次方 | 能量守恆 |
| 積分技巧 | $z \parallel \vec{v}$，$\vec{a} = \vec{a}_\parallel + \vec{a}_\perp$ | 交叉項 $\propto\cos\varphi$，積分為零 |
| Liénard | $\frac{\mu_0q^2}{6\pi c}\left(\gamma^6a_\parallel^2 + \gamma^4a_\perp^2\right)$ | 確切，無近似 |
| Larmor | $\frac{\mu_0q^2a^2}{6\pi c}$ | $v \ll c$ |

---

## 8. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 平行項、垂直項的積分 | 第 153 集：直線加速、回旋加速（同步輻射） |
| 靜止系中的 $dP/d\Omega$、參考系變換 | 下學期特殊相對論（第 155–156 集起） |
| 輻射場的右手系 | 第 154 集：天線 |

---

## 附：本集一句話總結

> **運動點電荷的磁場是 $\vec{B} = \frac{1}{c}\hat{\mathscr{R}}\times\vec{E}$，只有加速度產生 $1/\mathscr{R}$ 的輻射場；從 $\vec{S}_{\mathrm{rad}}\left(\vec{r}, t\right)$ 算出的是儀器的接收功率，因 $\Delta t = \left(1 - \hat{\mathscr{R}}\cdot\vec{\beta}\right)\Delta t_r$，點電荷的發射功率要多乘這個因子（分母變五次方）；積分後得 Liénard 公式 $P = \frac{\mu_0q^2}{6\pi c}\left(\gamma^6a_\parallel^2 + \gamma^4a_\perp^2\right)$，低速時即 Larmor 公式。**

---

## ⚠️ 待確認清單

（本集無待確認項。講者姓名見第 001 集。）

---

*筆記依據中興大學物理系「電磁學（三）」18-1 錄影逐字稿（whisper large-v3-turbo，1:05:30）與課本 Griffiths Introduction to Electrodynamics 4th Ed. §10.3.2、§11.2.1 整理。*
