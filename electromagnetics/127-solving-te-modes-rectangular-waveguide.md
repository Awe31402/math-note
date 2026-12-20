---
course: 電磁學（三）（中興大學物理系）
episode: 127
lecture: 電磁學（三）9-3 求解 TE 型行波
date: 2021-12-07（YouTube 上傳日）
video: https://youtu.be/1wBUNwDFdlU
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §9.5.2 TE Waves in a Rectangular Wave Guide（pp. 428–429，Eqs. 9.186–9.190）與 Problem 9.28（p. 430，證明 $\mathrm{TE}_{00}$ 不存在）（PDF pp. 447–449）
---

# 第 127 集 · 電磁學（三）9-3：求解 TE 型行波（長方形波導管 $\mathrm{TE}_{mn}$ 完整場解、駁斥「$0/0$」謬證並依 Griffiths Prob. 9.28 嚴證 $\mathrm{TE}_{00}$ 實為 TEM 而不存於單連通中空管、通解總結與截止頻率引子）[▶ 影片](https://youtu.be/1wBUNwDFdlU)

← 上一集：[126（求解 TM 型行波）](126-solving-tm-modes-rectangular-waveguide.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[128（中空圓柱形波導管）](128-hollow-circular-waveguide.md) →

> **課程**：電磁學（三）（Electromagnetism III），國立中興大學物理學系 — 第 127 集
> **講者**：中興大學物理系教授（依第 52 集 `28:20`、第 65 集 `55:00`、第 102 集 `16:06`、第 106 集 `35:25` 與第 112 集 `46:37` 字幕推定為林立教授，待確認，見第 1 集）
> **來源**：YouTube 錄影逐字稿（44:38，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §9.5.2、Prob. 9.28（SI 單位制）
> **標記說明**：
> - `【口頭】` 講者口頭補充（單連通 vs. 二重連通拓撲對比、複變函數論連結）
> - `⚠️ 逐字稿缺字` 字幕聽錯、掉字或靜音板書時段幻覺字幕；正文已依上下文與物理意義修正

> ⚠️ 逐字稿缺字與靜音幻覺字幕（整集通用）：本集數段安靜板書／學生發問空檔出現 whisper 幻覺字幕（`08:15–10:40`、`14:02–15:00`、`18:20–20:15`、`23:11–23:40`、`35:07–38:30` 出現「中文字幕志愿者 李宗盛／杨栋梁」「中文字幕提供」「谢谢观看」「中文字幕——YK」等），正文略過。其餘聽錯：「TM／TE 型」→ TN形／T1型、「$\mathrm{TE}_{00}$ 模」→ T100模／00膜、「小抄」→ 小超、「$\sin$」→ 3、「外積」→ 外机、「$\vec{e}_z\times\vec{e}_y$」→ EZ cross EY、「旋度定理」→ 旋渡定理／旋柱定理、「同軸電纜」→ 同轴电缆／重轴电缆、「單連通／二重連通」→ 单连通／多重连通／二重联通、「複變函數論」→ 负辩含数论、「截止頻率」→ 解脂频率／截止频率（正確）、「共振腔」→ 共振枪。

---

## 本集概要

1. **長方形中空波導管 $\mathrm{TE}_{mn}$ 場解**：延續[第 126 集](126-solving-tm-modes-rectangular-waveguide.md)由主邊界條件 $\frac{\partial B_z}{\partial n} = 0$ 解得之 $B_z = C_3\cos\left(\frac{m\pi x}{a}\right)\cos\left(\frac{n\pi y}{b}\right)$，回到第二部曲心算出四個橫向分量 $B_x, B_y, E_x, E_y$，並核對其餘邊界條件（留習題驗證散度為零與二維亥姆霍茲方程）。
2. **嚴謹證明 $\mathrm{TE}_{00}$ 模不存在（Griffiths Prob. 9.28）**：
   - 表面上 $m = n = 0$ 使 $B_z = C_3$ 為常數非零，似乎允許 $\mathrm{TE}_{00}$；但此時 $k_T^2 = 0$，置於分母的橫向場公式失效！
   - **駁斥兩次「$0/0$」謬證**：絕不可把 $\nabla_T B_z = \vec{0}$ 代入 $\vec{E}_T, \vec{B}_T$ 公式就一口咬定得零場（實為 $0/0$ 不定型！）。
   - **正確兩步證明**：（一）取法拉第定律 $z$ 分量對整個橫截面作面積分，藉旋度定理化為管壁邊界封閉線積分，因理想導體壁上 $\vec{E}_\parallel = \vec{0}$ 證得 $B_z \equiv 0$；（二）至此既 $E_z \equiv 0$ 又 $B_z \equiv 0$，故 **$\mathrm{TE}_{00}$ 實為 TEM 模**，而後續將證**單連通截面之中空波導管絕不允許 TEM 模**（相對地，**二重連通**截面之同軸電纜才支持 TEM 模！），故 $\mathrm{TE}_{00}$ 不存在！
3. **長方形波導管通解總結與截止頻率引子**：最低 TE 模為 $\mathrm{TE}_{10}$ 與 $\mathrm{TE}_{01}$（最低 TM 模為 $\mathrm{TM}_{11}$），一般單頻解為所有允許 TE、TM 模的線性疊加；由行波條件 $k_z^2 = \omega^2\varepsilon\mu - k_T^2 > 0$ 引出各模態最低可傳播之**截止角頻率（cutoff frequency）**。

---

## 1. 長方形波導管 $\mathrm{TE}_{mn}$ 橫向場求解與邊界驗證

[▶ 00:00](https://youtu.be/1wBUNwDFdlU?t=0)

承[第 126 集](126-solving-tm-modes-rectangular-waveguide.md)，長方形橫截面（邊長 $a \times b$，原點於左下角）由主邊界條件 $\left.\frac{\partial B_z}{\partial n}\right|_{\text{管壁}} = 0$ 解得縱向磁場（兩常數合併記為 $C_3$）：
$$B_z\left(x, y\right) = C_3\cos\left(\frac{m\pi x}{a}\right)\cos\left(\frac{n\pi y}{b}\right), \qquad k_T^2 = \left(\frac{m\pi}{a}\right)^2 + \left(\frac{n\pi}{b}\right)^2$$

回到第二部曲（$E_z \equiv 0$），代入 $\vec{B}_T = \frac{i k_z}{k_T^2}\nabla_T B_z$ 與 $\vec{E}_T = -\frac{i\omega}{k_T^2}\left(\vec{e}_z\times\nabla_T B_z\right)$，逐分量計算（特別留意 $E_x$ 有三個負號仍得負號、$E_y$ 兩負號抵消得正號）[▶ 02:07](https://youtu.be/1wBUNwDFdlU?t=127)：
$$B_x = -\frac{i k_z}{k_T^2}\frac{m\pi}{a}C_3\sin\left(\frac{m\pi x}{a}\right)\cos\left(\frac{n\pi y}{b}\right), \qquad B_y = -\frac{i k_z}{k_T^2}\frac{n\pi}{b}C_3\cos\left(\frac{m\pi x}{a}\right)\sin\left(\frac{n\pi y}{b}\right)$$
$$E_x = -\frac{i\omega}{k_T^2}\frac{n\pi}{b}C_3\cos\left(\frac{m\pi x}{a}\right)\sin\left(\frac{n\pi y}{b}\right), \qquad E_y = +\frac{i\omega}{k_T^2}\frac{m\pi}{a}C_3\sin\left(\frac{m\pi x}{a}\right)\cos\left(\frac{n\pi y}{b}\right)$$

- **其餘邊界條件檢驗** [▶ 05:48](https://youtu.be/1wBUNwDFdlU?t=348)：
  - $E_x = 0$ 於上下管壁（$y = 0, b$），$E_y = 0$ 於左右管壁（$x = 0, a$）$\implies \vec{E}_\parallel = \vec{0}$ 成立；
  - $B_x = 0$ 於左右管壁（$x = 0, a$），$B_y = 0$ 於上下管壁（$y = 0, b$）$\implies B_\perp = 0$ 成立。
- **課後自洽習題** [▶ 10:43](https://youtu.be/1wBUNwDFdlU?t=643)：自行驗證上述解滿足 $\nabla\cdot\vec{E} = 0$、$\nabla\cdot\vec{B} = 0$ 及橫向場二維亥姆霍茲方程。

---

## 2. 嚴謹證明 $\mathrm{TE}_{00}$ 模不存在（Griffiths Prob. 9.28）

[▶ 11:44](https://youtu.be/1wBUNwDFdlU?t=704)

### 2.1 為什麼不能用「$\nabla_T B_z = \vec{0} \implies \vec{E}_T = \vec{B}_T = \vec{0}$」來證明？

- 當 $m = 0,\; n = 0$ 時，$B_z = C_3$ 為常數函數（非零函數），表面看似存在非零解；
- **致命陷阱（謬證一）** [▶ 15:02](https://youtu.be/1wBUNwDFdlU?t=902)：若直接把常數 $B_z$ 代入 $\vec{E}_T, \vec{B}_T$ 公式宣稱 $\nabla_T B_z = \vec{0}$ 故場全為零——**這是錯的！** 因為當 $m = n = 0$ 時，分母 **$k_T^2 = 0$**，代入公式實際上得到的是 **$\frac{0}{0}$ 不定型**，絕不可一口咬定為零！

### 2.2 正確論證兩步驟（依 Griffiths Prob. 9.28）

[▶ 17:38](https://youtu.be/1wBUNwDFdlU?t=1058)–[▶ 34:37](https://youtu.be/1wBUNwDFdlU?t=2077)

1. **第一步：由法拉第定律 $z$ 分量＋旋度定理證得 $B_z \equiv 0$**：
   - 取法拉第定律 $\nabla\times\vec{E} = i\omega\vec{B}$ 的 $z$ 分量，消去兩側共同的 $e^{i\left(k_z z - \omega t\right)}$，得 $\left(\nabla\times\vec{E}\left(x, y\right)\right)_z = i\omega B_z\left(x, y\right)$；
   - 對整個長方形橫截面 $S$（面積 $a b$）作面積分，左側套用**旋度定理（Stokes's theorem）**化為沿橫截面管壁邊界 $\partial S$ 之封閉線積分（方向依右手定則與 $+\vec{e}_z$ 聯繫）：
     $$\oint_{\partial S} \vec{E}\left(x, y\right)\cdot d\vec{l} = \int_S i\omega B_z\,da = i\omega C_3\left(a b\right)$$
   - 因邊界 $\partial S$ 處處落於理想導體管壁上且 $d\vec{l}$ 平行管壁，由理想導體邊界條件 $\vec{E}_\parallel = \vec{0}$ 知左側封閉線積分恆為 **$0$**！
   - 故 $i\omega C_3\left(a b\right) = 0 \implies C_3 = 0 \implies B_z \equiv 0$！
   - （**再次警惕謬證二** [▶ 28:54](https://youtu.be/1wBUNwDFdlU?t=1734)：證得 $B_z \equiv 0$ 後，**仍然不可以**代回分母為 $k_T^2 = 0$ 的 $\vec{E}_T, \vec{B}_T$ 公式宣稱它們是零！）
2. **第二步：歸結為 TEM 模，利用中空管拓撲性質排除**：
   - 既屬 TE 型（$E_z \equiv 0$）又剛證得 $B_z \equiv 0$，意即**$\mathrm{TE}_{00}$ 模實質上是 TEM（Transverse Electromagnetic）模**（電、磁場皆純橫向）！
   - 【口頭】**單連通 vs. 二重連通之關鍵區分** [▶ 30:59](https://youtu.be/1wBUNwDFdlU?t=1859)：
     - **中空波導管**橫截面為**單連通區域（simply connected）**，見[第 134 集](134-tem-waves.md)以反證法與拉普拉斯方程極值性質嚴謹證明單連通波導管**不允許任何 TEM 模存在** $\implies$ 因此 $\mathrm{TE}_{00}$ 模不存在！
     - 反觀**同軸電纜（coaxial cable）**中心貫穿內導體，其通波環形截面為**二重連通區域（doubly connected）**，方能支持 TEM 模（連通性概念對應物理數學（三）複變函數論）。
     - **跨集延伸思考題（見[第 128 集](128-hollow-circular-waveguide.md) 開場）**：上述證明畫的是長方形橫截面，此論證能否直接推廣至任意形狀的單連通中空橫截面（例如正圓形）？

---

## 3. 長方形波導管通解總結與截止頻率引子

[▶ 38:35](https://youtu.be/1wBUNwDFdlU?t=2315)

- **最低階允許模態**：
  - **TE 模**：排除 $\mathrm{TE}_{00}$ 後，最低模為 **$\mathrm{TE}_{10}$**（$m = 1, n = 0$）與 **$\mathrm{TE}_{01}$**（$m = 0, n = 1$），往上為 $\mathrm{TE}_{11}, \dots$；
  - **TM 模**：$m, n$ 皆須為正整數，最低模為 **$\mathrm{TM}_{11}$**（$m = 1, n = 1$）。
- **最一般單頻電磁行波解（線性疊加，最後取實部得物理場）**：
  $$\vec{E}_{\text{物理}}\left(\vec{r}, t\right) = \mathrm{Re}\left[\left(\sum_{\substack{m,n \ge 0 \\ \left(m,n\right)\neq\left(0,0\right)}} \vec{E}^{\mathrm{TE}}_{mn}\left(x, y\right)e^{i k_z^{\mathrm{TE}} z} + \sum_{m,n \ge 1} \vec{E}^{\mathrm{TM}}_{mn}\left(x, y\right)e^{i k_z^{\mathrm{TM}} z}\right)e^{-i\omega t}\right]$$
  （磁場完全比照辦理，其中 $\mathrm{TE}$ 模之 $E_z = 0$、$\mathrm{TM}$ 模允許 $E_z \neq 0$。）
- **引出下週主題——截止頻率（Cutoff Frequency）** [▶ 42:21](https://youtu.be/1wBUNwDFdlU?t=2541)：
  - 由色散關係改寫 $k_z^2$：
    $$k_z^2 = k^2 - k_T^2 = \omega^2\varepsilon\mu - \left[\left(\frac{m\pi}{a}\right)^2 + \left(\frac{n\pi}{b}\right)^2\right]$$
  - 若要作為無衰減行波沿軸線傳播，必須要求 **$k_z^2 > 0$**（否則 $k_z$ 變為純虛數，造成指數衰減而非行波！）；
  - 對選定模態 $\left(m, n\right)$，可自由選頻的外加角頻率 $\omega$ 不得過低，存在一最低門檻，稱為**截止角頻率（簡稱截止頻率）**（詳見第 130 集）。

---

## ⚠️ 待確認清單

（本集無待確認項。講者姓名見第 001 集。）

---

*筆記依據中興大學物理系「電磁學（三）」9-3 錄影逐字稿（whisper large-v3-turbo，44:38）與課本 Griffiths Introduction to Electrodynamics 4th Ed. §9.5.2、Prob. 9.28 整理。*
